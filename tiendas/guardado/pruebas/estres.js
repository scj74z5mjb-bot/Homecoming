/* estres.js · prueba de estrés de HCStore contra un modelo (tiendas/guardado/PLAN.md, puntos 2, 3 y 6;
   reglas de la versión 2). La escribió quien no construye HCStore, desde las reglas del PLAN. Node 22, sin paquetes.
   Ronda 1 (v1 de las reglas): 1579 de 3000. Ronda 2: ajustada a la v2 (reglas 2, 7 y 8).

   Uso:  node estres.js
         SEMILLA=123 N=500 node estres.js
         SEMILLA=123 SOLO=17 node estres.js        (repite una tanda y muestra sus pasos)
         HCSTORE=/tmp/mutante.js node estres.js     (prueba otra copia de hcstore.js)
         CORRUPCION=trunc,flip,basura,vacio,cruzada,nativo_vacio   (cuáles daños se usan; «ninguna» apaga)
         FALLA_LECTURA=0   (keys() y get() nativos no fallan nunca; solo fallan las escrituras)
         VERBOSO=1         (todos los pasos de la primera tanda que falla)
         IGNORA=tipo1,tipo2 (fallas ya conocidas: se cuentan aparte y no paran la tanda; para buscar otras)

   Teléfono simulado:
   - FakeLS: Map síncrono con length/key/getItem/setItem/removeItem. Cuota en bytes (lanza
     QuotaExceededError). Modo «perezoso» (WebKit): lo escrito llega al disco tarde; al matar
     la app se pierde lo que no llegó (siempre un sufijo: el disco queda como estaba tras un
     prefijo de escrituras).
   - FakeNative: forma de Capacitor Preferences, asíncrono, con demora al azar, fallas
     pasajeras (rechazos) y caídas largas. Al matar la app, las llamadas en camino se pierden.
     Modo Android: un set confirmado (apply) puede no estar en el disco; al matar se pierde
     el sufijo no escrito. Modo iPhone: lo confirmado queda.
   - Entre una vida y otra: el sistema puede borrar todo el localStorage del WebView, y el
     archivo nativo puede quedar ilegible (se carga vacío, como SharedPreferences con un XML roto).
   - Reloj virtual: setTimeout se reemplaza, así las esperas de 4 s no tardan. La hora del
     teléfono (crea({reloj})) sigue ese reloj y entre una vida y otra puede saltar días hacia
     atrás o hacia adelante (alguien cambia la hora).

   Oráculo (definición exacta). Cada setItem/removeItem que no lanza es una «operación» con
   número de orden propio (seq). Cada texto que HCStore escribe en una copia se etiqueta con la
   operación en curso (por clave). Al abrir después de matar la app:
   - una copia está «sana» si su texto es exactamente uno que HCStore escribió para esa clave;
   - E = la operación más nueva entre las copias principales sanas (localStorage[k], nativa[k]);
     si ninguna principal está sana, la de nativa[k~abrir] si está sana (PLAN: «se usa solo si
     las otras dos salen dañadas»); si no hay ninguna, no hay dato;
   - getItem(k) tiene que ser exactamente el valor de E (null si E es un borrado o no hay E).
   Así: nunca basura, nunca el valor de otra clave, nunca más viejo que lo más nuevo que quedó
   sano en una copia, y un borrado que llegó a una copia no se deshace.
   Sin matar la app (cierre ordenado: espera() terminó) y sin daños, getItem(k) = la última
   escritura, aunque el sistema borre el WebView entre una vida y otra.
   Regla 7 (v2): con copia nativa, setItem y removeItem no lanzan (salvo en solo lectura).
   alFallar(): si la nativa lleva 3 rechazos seguidos y hay un cambio cuya escritura en el
   WebView falló y que la nativa no confirmó, alFallar tiene que llegar (se da un margen de 5 s,
   la espera máxima entre intentos más la demora); nunca dos veces sin un éxito en medio, y
   nunca sin un cambio en riesgo. Un borrado en riesgo se cuenta aparte (alFallar_no_llamado_borrado).
   Regla 8 (v2): si al abrir estado().natLeido === false, la sesión es de solo lectura:
   getItem(k) = lo que dice la copia sana del WebView (o null), setItem y removeItem lanzan,
   y la sesión no llama set ni remove de la nativa. No cuenta como «perdido» ni «mas_viejo»:
   la vida siguiente con la nativa legible se juzga con el oráculo de siempre. */
'use strict';
const path = require('path');

const RUTA = process.env.HCSTORE ? path.resolve(process.env.HCSTORE) : path.join(__dirname, '..', 'hcstore.js');
const SEMILLA = parseInt(process.env.SEMILLA || '20261114', 10) >>> 0;
const N = parseInt(process.env.N || '3000', 10);
const SOLO = process.env.SOLO !== undefined && process.env.SOLO !== '' ? parseInt(process.env.SOLO, 10) : null;
const CORR = (process.env.CORRUPCION || 'trunc,flip,basura,vacio,cruzada,nativo_vacio').split(',').filter(x => x && x !== 'ninguna');
const FALLA_LECTURA = process.env.FALLA_LECTURA !== '0';
const VERBOSO = process.env.VERBOSO === '1';
const DEPURA = process.env.DEPURA === '1';
const IGNORA = (process.env.IGNORA || '').split(',').filter(Boolean); /* tipos de falla ya conocidos: se cuentan aparte y la tanda sigue */ /* anota en los pasos cada llamada nativa que llega */

/* ---------- reloj virtual ---------- */
const realSetImmediate = setImmediate;
let ahora = 0, tid = 0, timers = [];
globalThis.setTimeout = function (fn, ms) { const t = { at: ahora + Math.max(0, +ms || 0), id: ++tid, fn: fn }; timers.push(t); return t.id; };
globalThis.clearTimeout = function (id) { timers = timers.filter(t => t.id !== id); };
function vacia() { return new Promise(r => realSetImmediate(r)); }
async function avanza(ms) {
  const meta = ahora + ms;
  await vacia();
  for (;;) {
    let mi = -1;
    for (let i = 0; i < timers.length; i++) if (timers[i].at <= meta && (mi < 0 || timers[i].at < timers[mi].at || (timers[i].at === timers[mi].at && timers[i].id < timers[mi].id))) mi = i;
    if (mi < 0) break;
    const t = timers.splice(mi, 1)[0]; ahora = t.at; t.fn(); await vacia();
  }
  ahora = meta;
}
async function hasta(p, tope) { /* avanza el reloj hasta que la promesa termine */
  let hecho = false, val, err = null;
  p.then(v => { hecho = true; val = v; }, e => { hecho = true; err = e || new Error('rechazo'); });
  let pasado = 0;
  while (!hecho && pasado < tope) { await avanza(50); pasado += 50; }
  return { hecho: hecho, val: val, err: err };
}

const { crea } = require(RUTA);

/* ---------- azar con semilla ---------- */
function mulberry(a) { return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function semillaDe(s, i) { let h = (s ^ 0x9e3779b9) >>> 0; h = Math.imul(h ^ (i + 0x85ebca6b), 0xc2b2ae35) >>> 0; h ^= h >>> 13; return h >>> 0; }

/* ---------- XML 1.0 ---------- */
function xmlMalo(s) { /* índice del primer carácter que XML 1.0 no admite, o -1 */
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c === 9 || c === 10 || c === 13) continue;
    if (c < 32 || c === 0xfffe || c === 0xffff) return i;
    if (c >= 0xd800 && c <= 0xdbff) { const d = s.charCodeAt(i + 1); if (d >= 0xdc00 && d <= 0xdfff) { i++; continue; } return i; }
    if (c >= 0xdc00 && c <= 0xdfff) return i;
  }
  return -1;
}

/* ---------- persistencia con prefijo (para el modo perezoso y Android) ---------- */
function aplica(m, op) { if (op[0] === 'set') m.set(op[1], op[2]); else m.delete(op[1]); }
class Disco {
  constructor(r, perezoso, demoraMax) { this.r = r; this.perezoso = perezoso; this.demoraMax = demoraMax; this.disco = new Map(); this.log = []; this.hechos = 0; }
  registra(op) {
    if (!this.perezoso) { aplica(this.disco, op); return; }
    const j = this.log.length; this.log.push(op);
    setTimeout(() => { if (j < this.hechos || this.log[j] !== op) return; for (let i = this.hechos; i <= j; i++) aplica(this.disco, this.log[i]); this.hechos = j + 1; }, 1 + Math.floor(this.r() * this.demoraMax));
  }
  mata() { const perdidas = this.log.length - this.hechos; this.log = []; this.hechos = 0; return { mem: new Map(this.disco), perdidas: perdidas }; }
  todo(mem) { this.disco = new Map(mem); this.log = []; this.hechos = 0; }
}

class FakeLS {
  constructor(r, o) { this.r = r; this.mem = new Map(); this.quota = o.quota || Infinity; this.d = new Disco(r, !!o.perezoso, 60); this.ultimaFallo = false; this.oyente = null; }
  get length() { return this.mem.size; }
  key(i) { const ks = Array.from(this.mem.keys()); return i >= 0 && i < ks.length ? ks[i] : null; }
  getItem(k) { k = String(k); return this.mem.has(k) ? this.mem.get(k) : null; }
  bytes() { let b = 0; for (const [k, v] of this.mem) b += (k.length + v.length) * 2; return b; }
  setItem(k, v) {
    k = String(k); v = String(v); this.ultimaFallo = false;
    if (this.oyente) this.oyente('ls', k, v);
    const antes = this.mem.has(k) ? (k.length + this.mem.get(k).length) * 2 : 0;
    if (this.bytes() - antes + (k.length + v.length) * 2 > this.quota) {
      this.ultimaFallo = true; const e = new Error("Failed to execute 'setItem' on 'Storage': exceeded the quota."); e.name = 'QuotaExceededError'; e.code = 22; throw e;
    }
    this.mem.set(k, v); this.d.registra(['set', k, v]);
  }
  removeItem(k) { k = String(k); if (!this.mem.has(k)) return; this.mem.delete(k); this.d.registra(['del', k]); }
  mata() { const x = this.d.mata(); this.mem = x.mem; return x.perdidas; }
  cierra() { this.d.todo(this.mem); }
  borraSistema() { this.mem = new Map(); this.d.todo(this.mem); }
}

class FakeNative {
  constructor(r, o) { this.r = r; this.mem = new Map(); this.d = new Disco(r, !!o.android, 80); this.lat = o.lat; this.pFalla = o.pFalla; this.pFallaHecha = o.pFallaHecha || 0; this.caida = false; this.epoca = 0; this.oyente = null; this.llamadas = 0;
    this.escrituras = 0; this.seguidas = 0; this.confirmado = new Map(); this.alExito = null; }
  mano() {
    const self = this, ep = this.epoca;
    function llama(escribe, fn, etiqueta, clave, valor) {
      self.llamadas++; if (escribe) self.escrituras++;
      return new Promise(function (res, rej) {
        setTimeout(function () {
          if (self.epoca !== ep) return; /* la app murió: la llamada no llega ni vuelve */
          const falla = (escribe || FALLA_LECTURA) && (self.caida || self.r() < self.pFalla);
          if (DEPURA && self.depura) self.depura((falla ? 'nativa RECHAZA ' : 'nativa hace ') + etiqueta);
          if (falla) {
            if (escribe && !self.caida && self.r() < self.pFallaHecha) { try { fn(); } catch (e) {} } /* se escribió pero avisó error */
            if (escribe) self.seguidas++;
            rej(new Error('Preferences: falla simulada')); return;
          }
          let out; try { out = fn(); } catch (e) { rej(e); return; }
          if (escribe) { self.seguidas = 0; self.confirmado.set(clave, valor); if (self.alExito) self.alExito(); }
          res(out);
        }, Math.floor(self.r() * self.lat));
      });
    }
    return {
      get: function (o) { const key = o.key; return llama(false, () => ({ value: self.mem.has(key) ? self.mem.get(key) : null })); },
      set: function (o) { const key = String(o.key), value = String(o.value); if (self.oyente) self.oyente('nat', key, value); return llama(true, () => { self.mem.set(key, value); self.d.registra(['set', key, value]); }, 'set ' + key + ' ' + value.slice(0, 22), key, value); },
      remove: function (o) { const key = String(o.key); return llama(true, () => { self.mem.delete(key); self.d.registra(['del', key]); }, 'remove ' + key, key, null); },
      keys: function () { return llama(false, () => ({ keys: Array.from(self.mem.keys()) })); }
    };
  }
  nuevaVida() { this.escrituras = 0; this.seguidas = 0; this.confirmado = new Map(); }
  mata() { this.epoca++; this.nuevaVida(); const x = this.d.mata(); this.mem = x.mem; return x.perdidas; }
  cierra() { this.epoca++; this.nuevaVida(); this.d.todo(this.mem); }
  borraSistema() { this.mem = new Map(); this.d.todo(this.mem); }
}

/* ---------- una tanda ---------- */
const BASE = 'homecoming.v7.proto';
const TODAS = [BASE, BASE + '.wiz', BASE + '.wizPausa', BASE + '.onb', BASE + '.cal', BASE + '.fb', BASE + '.sync'];
const RAROS = ['\u0000', '\u0001', '\u001f', '\ud800', '\udfff', '￾', '￿', '\\', '\\u0000', '\\uzz', '😀', '|', 'hc1|', '\r\n', '\t', 'ñ', '₡'];

function texto(r, largo) { let s = ''; const abc = 'abcdefghijklmnopqrstuvwxyz0123456789{}":,[] '; for (let i = 0; i < largo; i++) s += abc[Math.floor(r() * abc.length)]; return s; }

async function tanda(idx) {
  const r = mulberry(semillaDe(SEMILLA, idx));
  const pasos = [];
  const paso = s => { pasos.push('[t=' + ahora + '] ' + s); };
  ahora = 0; timers = [];
  const cfg = {
    claves: TODAS.slice(0, 2 + Math.floor(r() * 4)),
    perezoso: r() < 0.6,
    android: r() < 0.5,
    quota: r() < 0.3 ? 4000 + Math.floor(r() * 60000) : 0,
    pFalla: r() < 0.3 ? 0 : r() * 0.35,
    pFallaHecha: r() * 0.5,
    lat: 1 + Math.floor(r() * 25),
    ops: 30 + Math.floor(r() * 90),
    pMata: 0.03 + r() * 0.08
  };
  paso('config ' + JSON.stringify(cfg));
  const ls = new FakeLS(r, cfg), nat = new FakeNative(r, cfg);
  const etiquetas = new Map(); TODAS.forEach(k => etiquetas.set(k, new Map()));
  const ops = [];          /* seq → {k, v} (v null = borrado) */
  let opActual = null, cortada = false;
  const fallos = [];
  const cuenta = { ops: 0, sets: 0, borrados: 0, lanzo: 0, muertes: 0, cierres: 0, danos: 0, borradoWebView: 0, nativoIlegible: 0, perdidasLs: 0, perdidasNat: 0, sesionesSoloLectura: 0, lanzoSoloLectura: 0, avisosAlFallar: 0, saltosDeHora: 0, info_abrirMasNuevoIgnorado: 0, info_rescatadoDeAbrir: 0, info_valorDeCopiaDanada: 0, tandasCortadas: 0 };
  const falla = (cat, msg) => { /* devuelve true si cuenta como falla; las de IGNORA solo se cuentan aparte */
    if (IGNORA.indexOf(cat) >= 0) { cuenta['ignorada_' + cat] = (cuenta['ignorada_' + cat] || 0) + 1; paso('(ignorada) ' + cat + ': ' + msg); return false; }
    fallos.push({ cat: cat, msg: msg }); paso('FALLA ' + cat + ': ' + msg); return true;
  };

  const oyente = function (donde, k, s) {
    const i = xmlMalo(s);
    if (i >= 0 && (donde === 'nat')) falla('xml_invalido_nativo', 'clave ' + k + ' carácter U+' + s.charCodeAt(i).toString(16).padStart(4, '0') + ' en la posición ' + i + ' (largo ' + s.length + ')');
    if (opActual && etiquetas.has(k)) { etiquetas.get(k).set(s, opActual.seq); if (donde === 'ls') opActual.s = s; }
  };
  ls.oyente = oyente; nat.oyente = oyente; nat.depura = paso;

  const modelo = {}; /* clave → valor que la app tiene que ver ahora (null = no hay) */
  cfg.claves.forEach(k => { modelo[k] = null; });

  /* hora del teléfono: sigue el reloj virtual, desde el 14 nov 2026, con saltos entre vidas */
  let salto = 0; const HORA0 = 1794700000000;
  /* regla 7: cambios de esta vida cuya escritura en el WebView falló (clave → {seq, s, borrado}) */
  let ultimo = {}, avisosDesdeExito = 0, riesgoDesde = null, soloLectura = false;
  function enRiesgo(soloSets) {
    return Object.keys(ultimo).filter(k => { const u = ultimo[k]; return u.lsFallo && (!soloSets || !u.borrado) && nat.confirmado.get(k) !== u.s; });
  }
  nat.alExito = () => { avisosDesdeExito = 0; };
  async function abre(nombre) {
    ultimo = {}; avisosDesdeExito = 0; riesgoDesde = null;
    const st = crea({ ls: ls, nativo: nat.mano(), reloj: () => HORA0 + salto + ahora, alFallar: () => {
      cuenta.avisosAlFallar++; avisosDesdeExito++;
      const r1 = enRiesgo(false);
      paso('alFallar() · en riesgo: ' + JSON.stringify(r1));
      if (!r1.length) falla('alFallar_sin_riesgo', 'alFallar llegó sin ningún cambio que solo viva en la cola (rechazos seguidos=' + nat.seguidas + ')');
      if (avisosDesdeExito > 1) falla('alFallar_repetido', 'alFallar llegó ' + avisosDesdeExito + ' veces sin un éxito en medio');
    } });
    const x = await hasta(st.arranca(), 600000);
    if (!x.hecho) { falla('arranca_no_termina', nombre); return null; }
    if (x.err) { falla('arranca_lanza', String(x.err && x.err.message)); return null; }
    soloLectura = st.estado().natLeido === false;
    if (soloLectura) { cuenta.sesionesSoloLectura++; paso('la nativa no se pudo leer: SOLO LECTURA'); }
    return st;
  }
  function revisaSoloLectura(motivo) {
    if (soloLectura && nat.escrituras > 0) falla('escribe_en_solo_lectura', motivo + ': la sesión de solo lectura llamó ' + nat.escrituras + ' veces set/remove de la nativa');
  }
  function revisaAviso() { /* regla 7 */
    if (soloLectura) return;
    const rs = enRiesgo(true), rb = enRiesgo(false);
    const debe = nat.seguidas >= 3 && rb.length > 0 && avisosDesdeExito === 0;
    if (!debe) { riesgoDesde = null; return; }
    if (riesgoDesde === null) { riesgoDesde = ahora; return; }
    if (ahora - riesgoDesde > 5000) {
      if (rs.length) falla('alFallar_no_llamado', 'la nativa lleva ' + nat.seguidas + ' rechazos seguidos desde hace ' + (ahora - riesgoDesde) + ' ms y ' + JSON.stringify(rs) + ' solo vive en la cola; alFallar no llegó');
      else falla('alFallar_no_llamado_borrado', 'la nativa lleva ' + nat.seguidas + ' rechazos seguidos desde hace ' + (ahora - riesgoDesde) + ' ms y el BORRADO de ' + JSON.stringify(rb) + ' solo vive en la cola (el WebView no guardó la lápida); alFallar no llegó');
      riesgoDesde = Infinity;
    }
  }
  /* regla 8: en solo lectura getItem da la copia sana del WebView */
  function oraculoSoloLectura(st, motivo, snap) {
    for (const k of cfg.claves) {
      const sl = snap.ls.has(k) ? snap.ls.get(k) : null, a = idDe(k, sl);
      const esperado = a === null || a < 0 ? null : ops[a].v, got = st.getItem(k);
      if (got !== esperado) { falla('solo_lectura_no_da_webview', motivo + ': clave ' + k + ' da ' + JSON.stringify(got === null ? null : got.slice(0, 40)) + ', el WebView tiene ' + describe(a)); return false; }
      modelo[k] = got;
    }
    return true;
  }

  function idDe(k, s) { if (s === null || s === undefined) return null; const m = etiquetas.get(k); return m.has(s) ? m.get(s) : -1; }
  function describe(seq) { if (seq === null) return 'nada'; if (seq < 0) return 'dañada'; const o = ops[seq]; return '#' + seq + (o.v === null ? ' (borrado)' : ' (' + o.v.slice(0, 24) + '…)'); }
  /* Qué operación de esta clave representa el valor que devolvió HCStore: seq, o -1 si no es ninguna */
  function seqDeValor(k, got) { for (let s = ops.length - 1; s >= 0; s--) if (ops[s].k === k && !ops[s].lanzo && ops[s].v === got) return s; return -1; }
  function deOtraClave(k, got) { for (let s = 0; s < ops.length; s++) if (ops[s].k !== k && ops[s].v === got) return true; return false; }
  const LAPIDA = /^hc1\|[0-9]{1,15}\|[0-9a-f]{8}\|x\|$/; /* formato de la lápida según el PLAN (regla 1 y 3) */

  /* snap: las copias tal como quedaron al matar la app (después de los daños), ANTES de arranca(),
     porque arranca() repara las copias y borraría la evidencia. */
  function oraculo(st, motivo, snap) {
    for (const k of cfg.claves) {
      const sl = snap.ls.has(k) ? snap.ls.get(k) : null, sn = snap.nat.has(k) ? snap.nat.get(k) : null, sa = snap.nat.has(k + '~abrir') ? snap.nat.get(k + '~abrir') : null;
      const a = idDe(k, sl), b = idDe(k, sn), c = idDe(k, sa);
      const prin = [a, b].filter(x => x !== null && x >= 0);
      let e = null;
      if (prin.length) e = Math.max.apply(null, prin); else if (c !== null && c >= 0) e = c;
      const eSeq = e === null ? -1 : e, esperado = e === null ? null : ops[e].v;
      const got = st.getItem(k);
      let ok, cat = '';
      if (got === null) {
        /* null vale si no hay dato, si lo más nuevo sano es un borrado, o si una copia dañada trae una lápida de un borrado más nuevo */
        const lapidaNueva = [sl, sn].some(x => x !== null && LAPIDA.test(x)) && ops.some((o, s) => s > eSeq && o.k === k && o.v === null);
        ok = esperado === null || lapidaNueva; if (!ok) cat = 'perdido';
      } else {
        const s = seqDeValor(k, got);
        if (s < 0) { cat = deOtraClave(k, got) ? 'otra_clave' : ((sl === got && !/^hc1\|/.test(got)) ? 'basura_aceptada_como_viejo' : 'basura'); ok = false; }
        else if (s < eSeq) { cat = 'mas_viejo'; ok = false; }
        else if (e === null) { ok = true; cuenta.info_valorDeCopiaDanada++; } /* valor real, sacado de una copia que el oráculo ve dañada (p. ej. n cambiado): se acepta */
        else ok = true;
        if (ok && s > eSeq && e !== null) cuenta.info_valorDeCopiaDanada++;
      }
      if (!ok) {
        const crudo = m => m === null ? null : JSON.stringify(m.slice(0, 48));
        if (falla(cat, motivo + ': clave ' + k + ' da ' + JSON.stringify(got === null ? null : got.slice(0, 40)) + ', se esperaba ' + describe(e) + ' (ls=' + describe(a) + ' ' + crudo(sl) + ', nat=' + describe(b) + ' ' + crudo(sn) + ', abrir=' + describe(c) + ' ' + crudo(sa) + ', origen=' + st.estado().origen[k] + ')')) return false;
        cortada = true; cuenta.tandasCortadas++; return false; /* el oráculo ya no sabe qué copias son sanas: la tanda termina sin contar como falla */
      }
      if (prin.length && c !== null && c > e) cuenta.info_abrirMasNuevoIgnorado++;
      if (!prin.length && c !== null && c >= 0) cuenta.info_rescatadoDeAbrir++;
      modelo[k] = got;
    }
    return true;
  }
  function revisaSesion(st, motivo) {
    for (const k of cfg.claves) if (st.getItem(k) !== modelo[k]) { falla('sesion', motivo + ': clave ' + k + ' da ' + JSON.stringify((st.getItem(k) || '').slice(0, 30)) + ' y la última escritura fue ' + JSON.stringify((modelo[k] || '').slice(0, 30))); return false; }
    return true;
  }

  function dana(s, tipo, k, enLs) {
    switch (tipo) {
      case 'trunc': return s.slice(0, Math.floor(r() * s.length));
      case 'flip': {
        if (!s.length) return 'x';
        const i = Math.floor(r() * Math.min(s.length, r() < 0.5 ? 20 : s.length)), c = s[i];
        let n; do { n = /[0-9]/.test(c) && r() < 0.7 ? String(Math.floor(r() * 10)) : String.fromCharCode(33 + Math.floor(r() * 90)); } while (n === c);
        return s.slice(0, i) + n + s.slice(i + 1);
      }
      case 'basura': { let g = (r() < 0.5 ? 'hc1|' : '') + texto(r, Math.floor(r() * 30)); if (r() < 0.4) g += '\u0000' + RAROS[Math.floor(r() * RAROS.length)]; return g; }
      case 'vacio': return '';
      case 'cruzada': {
        const m = enLs ? ls.mem : nat.mem; const otras = cfg.claves.filter(x => x !== k && m.has(x));
        return otras.length ? m.get(otras[Math.floor(r() * otras.length)]) : null;
      }
    }
    return null;
  }
  function danaUna(k, donde) {
    const tipos = CORR.filter(t => t !== 'nativo_vacio'); if (!tipos.length) return;
    const m = donde === 'ls' ? ls.mem : nat.mem, kk = donde === 'abrir' ? k + '~abrir' : k;
    if (!m.has(kk)) return;
    const t = tipos[Math.floor(r() * tipos.length)], nuevo = dana(m.get(kk), t, k, donde === 'ls');
    if (nuevo === null || nuevo === m.get(kk)) return;
    m.set(kk, nuevo); cuenta.danos++;
    paso('daño ' + t + ' en ' + donde + '[' + k + '] → ' + JSON.stringify(nuevo.slice(0, 50)));
  }

  let st = await abre('primera vida');
  if (!st) return { cfg, cuenta, fallos, pasos };

  for (let i = 0; i < cfg.ops && !fallos.length && !cortada; i++) {
    revisaAviso();
    const x = r();
    if (x < 0.62) {
      const k = cfg.claves[Math.floor(r() * cfg.claves.length)], seq = ops.length;
      let v = k.slice(BASE.length) + '#' + seq + '#';
      const largo = r() < 0.08 ? 2000 + Math.floor(r() * 20000) : Math.floor(r() * 120);
      v += texto(r, largo);
      if (r() < 0.25) { const n = 1 + Math.floor(r() * 4); for (let j = 0; j < n; j++) { const p = Math.floor(r() * v.length); v = v.slice(0, p) + RAROS[Math.floor(r() * RAROS.length)] + v.slice(p); } }
      opActual = { seq: seq }; let lanzo = null; const opActual0 = opActual; ls.ultimaFallo = false;
      try { st.setItem(k, v); } catch (e) { lanzo = e; }
      opActual = null; cuenta.ops++;
      if (lanzo) {
        cuenta.lanzo++;
        paso('set ' + k + ' #' + seq + ' (largo ' + v.length + ') LANZA: ' + lanzo.message + ' [ls falló=' + ls.ultimaFallo + ', nativa caída=' + nat.caida + ', solo lectura=' + soloLectura + ']');
        if (soloLectura) cuenta.lanzoSoloLectura++;
        else falla('lanza_con_nativa', 'set ' + k + ' #' + seq + ' lanzó «' + lanzo.message + '» con copia nativa y sin solo lectura (regla 7 v2: no lanza); ls falló=' + ls.ultimaFallo + ', nativa caída=' + nat.caida);
        ops.push({ k: k, v: v, lanzo: true });
      } else {
        if (soloLectura) falla('solo_lectura_acepta', 'set ' + k + ' #' + seq + ' no lanzó en una sesión de solo lectura (regla 8)');
        cuenta.sets++; ops.push({ k: k, v: v }); modelo[k] = v;
        ultimo[k] = { seq: seq, s: opActual0.s, lsFallo: ls.ultimaFallo, borrado: false };
        paso('set ' + k + ' #' + seq + ' (largo ' + v.length + ')' + (ls.ultimaFallo ? ' [ls lleno]' : ''));
      }
      revisaSesion(st, 'después de set #' + seq);
    } else if (x < 0.80) {
      const k = cfg.claves[Math.floor(r() * cfg.claves.length)], seq = ops.length;
      opActual = { seq: seq }; let lanzo = null; const opActual0 = opActual; ls.ultimaFallo = false;
      ops.push({ k: k, v: null });
      try { st.removeItem(k); } catch (e) { lanzo = e; }
      opActual = null; cuenta.ops++; cuenta.borrados++;
      paso('remove ' + k + ' #' + seq + (lanzo ? ' LANZA ' + lanzo.message : '') + (ls.ultimaFallo ? ' [ls no guardó la lápida]' : ''));
      if (lanzo) { ops[seq].lanzo = true; if (soloLectura) cuenta.lanzoSoloLectura++; else falla('remove_lanza', String(lanzo.message)); }
      else {
        if (opActual0.s !== undefined) ultimo[k] = { seq: seq, s: opActual0.s, lsFallo: ls.ultimaFallo, borrado: true };
        modelo[k] = null;
      }
      revisaSesion(st, 'después de remove #' + seq);
    } else if (x < 0.86) {
      const ms = r() < 0.15 ? 1000 + Math.floor(r() * 6000) : Math.floor(r() * 40); paso('avanza ' + ms + ' ms'); await avanza(ms);
    } else if (x < 0.89) {
      nat.caida = !nat.caida; paso(nat.caida ? 'la nativa se cae' : 'la nativa vuelve');
    } else if (x < 0.91) {
      paso('segundo plano: espera()'); const y = await hasta(st.espera(), nat.caida ? 3000 : 600000);
      if (!nat.caida && !y.hecho) falla('espera_no_termina', 'con la nativa sana');
    } else if (x < 0.91 + cfg.pMata) {
      /* matar la app a medio guardar */
      const ms = r() < 0.3 ? 0 : Math.floor(r() * 30); await avanza(ms);
      revisaAviso(); revisaSoloLectura('al matar');
      const pl = ls.mata(), pn = nat.mata(); timers = [];
      cuenta.muertes++; cuenta.perdidasLs += pl; cuenta.perdidasNat += pn;
      paso('MATA la app tras ' + ms + ' ms (localStorage pierde ' + pl + ' escrituras sin llegar al disco, nativa pierde ' + pn + ')');
      if (r() < 0.12) { ls.borraSistema(); cuenta.borradoWebView++; paso('el sistema borra el localStorage del WebView'); }
      if (CORR.indexOf('nativo_vacio') >= 0 && r() < 0.03) { nat.borraSistema(); cuenta.nativoIlegible++; paso('el archivo nativo queda ilegible: se carga vacío'); }
      if (CORR.length && r() < 0.35) {
        const k = cfg.claves[Math.floor(r() * cfg.claves.length)], y = r();
        if (y < 0.08) { danaUna(k, 'ls'); danaUna(k, 'nat'); }
        else danaUna(k, y < 0.5 ? 'ls' : (y < 0.9 ? 'nat' : 'abrir'));
      }
      ls.d.todo(ls.mem); nat.d.todo(nat.mem); /* los daños quedan en el disco, no solo en memoria */
      if (r() < 0.1) { const d = Math.floor((r() * 6 - 3) * 86400000); salto += d; cuenta.saltosDeHora++; paso('la hora del teléfono salta ' + Math.round(d / 3600000) + ' h'); }
      if (r() < 0.5) nat.caida = false;
      const snap = { ls: new Map(ls.mem), nat: new Map(nat.mem) };
      st = await abre('después de matar'); if (!st) break;
      paso('abre: ' + JSON.stringify(st.estado().origen));
      if (soloLectura) oraculoSoloLectura(st, 'al abrir en solo lectura después de matar', snap);
      else oraculo(st, 'al abrir después de matar', snap);
    } else {
      /* cierre ordenado: segundo plano, espera() termina, la app se cierra sin perder nada */
      nat.caida = false;
      const y = await hasta(st.espera(), 600000);
      revisaSoloLectura('al cerrar');
      const veniaDeSoloLectura = soloLectura;
      if (!y.hecho) { falla('espera_no_termina', 'cierre ordenado'); break; }
      ls.cierra(); nat.cierra(); timers = []; cuenta.cierres++;
      const borra = r() < 0.3; if (borra) { ls.borraSistema(); cuenta.borradoWebView++; }
      paso('cierre ordenado (espera terminó)' + (borra ? ' y el sistema borra el localStorage del WebView' : ''));
      const snapC = { ls: new Map(ls.mem), nat: new Map(nat.mem) };
      st = await abre('después de cierre ordenado'); if (!st) break;
      if (soloLectura) { oraculoSoloLectura(st, 'al abrir en solo lectura después de un cierre ordenado', snapC); continue; }
      if (veniaDeSoloLectura) { oraculo(st, 'al abrir después de una vida de solo lectura', snapC); continue; }
      for (const k of cfg.claves) if (st.getItem(k) !== modelo[k]) {
        const got = st.getItem(k);
        if (falla('perdida_silenciosa', 'clave ' + k + ' da ' + JSON.stringify(got === null ? null : got.slice(0, 30)) + ' y la última escritura aceptada fue ' + JSON.stringify(modelo[k] === null ? null : modelo[k].slice(0, 30)) + ' (al cerrar: ls=' + JSON.stringify((snapC.ls.get(k) || null) && snapC.ls.get(k).slice(0, 40)) + ', nat=' + JSON.stringify((snapC.nat.get(k) || null) && snapC.nat.get(k).slice(0, 40)) + ', origen=' + st.estado().origen[k] + ')')) break;
        modelo[k] = got;
      }
    }
  }
  return { cfg, cuenta, fallos, pasos };
}

(async function () {
  const t0 = Date.now();
  const desde = SOLO === null ? 0 : SOLO, hastaN = SOLO === null ? N : SOLO + 1;
  const total = {}, porCat = {}, ejemplo = {};
  let ok = 0, hechas = 0, primera = null;
  for (let i = desde; i < hastaN; i++) {
    const t = await tanda(i);
    hechas++;
    for (const c in t.cuenta) total[c] = (total[c] || 0) + t.cuenta[c];
    if (!t.fallos.length) ok++;
    else {
      const c = t.fallos[0].cat; porCat[c] = (porCat[c] || 0) + 1;
      if (!ejemplo[c]) ejemplo[c] = { tanda: i, falla: t.fallos[0].msg, repetir: 'SEMILLA=' + SEMILLA + ' SOLO=' + i + ' node estres.js', pasos: t.pasos.slice(-18) };
      if (!primera) primera = { i, t };
    }
    if (SOLO !== null) { console.log(t.pasos.join('\n')); }
  }
  if (VERBOSO && primera) console.log('--- pasos de la tanda ' + primera.i + ' ---\n' + primera.t.pasos.join('\n'));
  const res = { prueba: 'estres.js', hcstore: RUTA, semilla: SEMILLA, ignora: IGNORA, tandas: hechas, sinFalla: ok, corrupcion: CORR, fallaLectura: FALLA_LECTURA, segundos: (Date.now() - t0) / 1000, conteo: total, fallasPorTipo: porCat, ejemplos: ejemplo };
  console.log(JSON.stringify(res, null, 1));
  console.log('RESULTADO: ' + ok + ' de ' + hechas);
  process.exit(ok === hechas ? 0 : 1);
})().catch(e => { console.error(e); console.log('RESULTADO: 0 de 1'); process.exit(1); });
