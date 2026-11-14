/* seguridad.js · casos dirigidos contra HCStore (tiendas/guardado/PLAN.md, puntos 2, 3 y 6; reglas v2).
   La escribió quien no construye HCStore, desde las reglas del PLAN. Node 22, sin paquetes.
   Ronda 1 (reglas v1): 46 de 64. Ronda 2: ajustada a la v2 (c08 se retira por la regla 2;
   «~danado» se abre con _abre(s, k + '~danado'); tope de 1.000.000 en el sobre; reglas 7 y 8).

   Uso:  node seguridad.js
         SOLO=c03,d02 node seguridad.js     (solo esos casos)
         HCSTORE=/tmp/mutante.js node seguridad.js
         SEMILLA=7 node seguridad.js        (las fallas pasajeras de e03 usan esta semilla)
         VERBOSO=1 node seguridad.js        (detalle también de los casos que pasan)

   Qué mira:
   - a: caracteres raros. Cada texto que HCStore escribe en el localStorage o en la copia nativa
     no lleva caracteres que XML 1.0 no admite (los que rompen SharedPreferences), y el valor
     vuelve exacto: con las dos copias, solo con la nativa y solo con la del WebView.
   - b: tamaños (5 MB, cerca de 8 MB, más de 8 MB).
   - c: sobres manipulados: n falso con suma mala, n cambiado con la suma intacta, n enorme,
     texto sin sobre en la copia nativa, valor viejo sin sobre en el WebView.
   - d: lo dañado va a «~danado» y un segundo daño no lo pisa.
   - e: «Borrar todo» no deja datos del usuario, ni «~abrir» ni «~danado».
   - f: claves de afuera de «homecoming.» no se tocan.
   - g: la cola nativa y espera() (regla 5 y 7).
   - h: un error al leer la copia nativa al abrir no hace perder ni pisar los datos (regla 8).
   - i: regla 7 (cuándo falla guardar, alFallar).
   - j: «~abrir» y lápidas. */
'use strict';
const path = require('path');
const RUTA = process.env.HCSTORE ? path.resolve(process.env.HCSTORE) : path.join(__dirname, '..', 'hcstore.js');
const SOLO = process.env.SOLO ? process.env.SOLO.split(',') : null;
const SEMILLA = parseInt(process.env.SEMILLA || '20261114', 10) >>> 0;
const VERBOSO = process.env.VERBOSO === '1'; /* también el detalle de los casos que pasan */

/* ---------- reloj virtual (las esperas de 4 s no tardan) ---------- */
const realSetImmediate = setImmediate;
let ahora = 0, tid = 0, timers = [];
globalThis.setTimeout = function (fn, ms) { const t = { at: ahora + Math.max(0, +ms || 0), id: ++tid, fn: fn }; timers.push(t); return t.id; };
globalThis.clearTimeout = function (id) { timers = timers.filter(t => t.id !== id); };
function vacia() { return new Promise(r => realSetImmediate(r)); }
async function avanza(ms) {
  const meta = ahora + ms; await vacia();
  for (;;) {
    let mi = -1;
    for (let i = 0; i < timers.length; i++) if (timers[i].at <= meta && (mi < 0 || timers[i].at < timers[mi].at || (timers[i].at === timers[mi].at && timers[i].id < timers[mi].id))) mi = i;
    if (mi < 0) break;
    const t = timers.splice(mi, 1)[0]; ahora = t.at; t.fn(); await vacia();
  }
  ahora = meta;
}
async function hasta(p, tope) {
  let hecho = false, val, err = null;
  p.then(v => { hecho = true; val = v; }, e => { hecho = true; err = e || new Error('rechazo'); });
  let pasado = 0; tope = tope || 120000;
  while (!hecho && pasado < tope) { await avanza(20); pasado += 20; }
  return { hecho, val, err };
}
function mulberry(a) { return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

const lib = require(RUTA);
const { crea } = lib;

/* ---------- XML 1.0 ---------- */
function xmlMalo(s) {
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c === 9 || c === 10 || c === 13) continue;
    if (c < 32 || c === 0xfffe || c === 0xffff) return i;
    if (c >= 0xd800 && c <= 0xdbff) { const d = s.charCodeAt(i + 1); if (d >= 0xdc00 && d <= 0xdfff) { i++; continue; } return i; }
    if (c >= 0xdc00 && c <= 0xdfff) return i;
  }
  return -1;
}
let xmlFallas = []; /* toda escritura de HCStore pasa por aquí */
function vigila(donde, k, s) { const i = xmlMalo(s); if (i >= 0) xmlFallas.push(donde + '[' + k + '] U+' + s.charCodeAt(i).toString(16).padStart(4, '0') + ' en ' + i); }

/* ---------- copias simuladas ---------- */
class LS {
  constructor(o) { o = o || {}; this.mem = new Map(); this.quota = o.quota || Infinity; this.siempreFalla = !!o.siempreFalla; }
  get length() { return this.mem.size; }
  key(i) { const ks = Array.from(this.mem.keys()); return i >= 0 && i < ks.length ? ks[i] : null; }
  getItem(k) { k = String(k); return this.mem.has(k) ? this.mem.get(k) : null; }
  setItem(k, v) {
    k = String(k); v = String(v); vigila('ls', k, v);
    let b = 0; for (const [kk, vv] of this.mem) if (kk !== k) b += (kk.length + vv.length) * 2;
    if (this.siempreFalla || b + (k.length + v.length) * 2 > this.quota) { const e = new Error('QuotaExceededError'); e.name = 'QuotaExceededError'; throw e; }
    this.mem.set(k, v);
  }
  removeItem(k) { this.mem.delete(String(k)); }
}
class Nat {
  constructor(o) { o = o || {}; this.mem = new Map(); this.fallaKeys = o.fallaKeys || 0; this.fallaGet = o.fallaGet || {}; this.r = mulberry(SEMILLA); this.pFalla = o.pFalla || 0; this.caida = false; this.epoca = 0; this.llamadasSet = 0; this.escrituras = 0; this.cuelga = false; }
  mano() {
    const self = this, ep = this.epoca;
    const llama = (falla, fn) => new Promise((res, rej) => setTimeout(() => {
      if (self.epoca !== ep || self.cuelga) return; /* la app murió, o el puente nativo no contesta nunca */
      if (falla()) return rej(new Error('Preferences: falla simulada'));
      try { res(fn()); } catch (e) { rej(e); }
    }, 1));
    const escribeFalla = () => self.caida || self.r() < self.pFalla;
    return {
      get: o => llama(() => { if (self.fallaGet[o.key] > 0) { self.fallaGet[o.key]--; return true; } return false; }, () => ({ value: self.mem.has(o.key) ? self.mem.get(o.key) : null })),
      set: o => { const k = String(o.key), v = String(o.value); vigila('nat', k, v); self.llamadasSet++; self.escrituras++; return llama(escribeFalla, () => { self.mem.set(k, v); }); },
      remove: o => { self.escrituras++; return llama(escribeFalla, () => { self.mem.delete(String(o.key)); }); },
      keys: () => llama(() => { if (self.fallaKeys > 0) { self.fallaKeys--; return true; } return false; }, () => ({ keys: Array.from(self.mem.keys()) }))
    };
  }
}
async function abre(ls, nat, extra) {
  if (nat) nat.epoca++;
  const st = crea(Object.assign({ ls: ls, nativo: nat ? nat.mano() : null }, extra || {}));
  const x = await hasta(st.arranca());
  if (!x.hecho) throw new Error('arranca() no terminó');
  if (x.err) throw x.err;
  return st;
}
async function cierra(st) { const x = await hasta(st.espera(), 600000); if (!x.hecho) throw new Error('espera() no terminó'); }

const K = 'homecoming.v7.proto', KW = K + '.wiz', KS = K + '.sync';
const MAXS = 1000000; /* regla 9: largo máximo del sobre */
/* regla 3 (v2): «~danado» va en su propio sobre, atado a la clave k~danado; rescatar = abrirlo */
function rescata(s, k) { if (typeof s !== 'string') return undefined; const o = lib._abre(s, k + '~danado'); return o ? o.v : undefined; }
const HORA = 1794700000000; /* reloj fijo para los casos de tamaño: n tiene siempre 13 cifras */
const LAPIDA = /^hc1\|[0-9]{1,15}\|[0-9a-f]{8}\|x\|$/;
const corta = s => s === null || s === undefined ? s : (s.length > 60 ? JSON.stringify(s.slice(0, 60)) + '…(' + s.length + ')' : JSON.stringify(s));

/* ---------- casos ---------- */
const casos = [];
const caso = (id, nombre, fn) => casos.push({ id, nombre, fn });

const RAROS = {
  nulo: '\u0000', nulo_medio: 'a\u0000b', control_todos: Array.from({ length: 32 }, (_, i) => String.fromCharCode(i)).join(''),
  sustituto_alto_solo: 'x\ud800y', sustituto_bajo_solo: 'x\udc00y', alto_al_final: 'fin\udbff', bajo_al_inicio: '\udfffinicio', par_al_reves: '\udc00\ud800',
  fffe_ffff: '\ufffe\uffff', barra: '\\', barras: '\\\\\\', barra_u_texto: '\\u0041 y \\u00e9', barra_u_con_nulo: '\\u0041\u0000\\u00zz\\', barra_u_mayus: '\\u00E9\u0001',
  barra_al_final_con_nulo: '\u0000\\', emoji: '😀👨‍👩‍👧‍👦🇨🇷', emoji_con_nulo: '😀\u0000😀', parece_sobre: 'hc1|5|deadbeef|v|x', parece_lapida: 'hc1|9|811c9dc5|x|',
  barras_verticales: '|||', vacio: '', tilde: '~abrir', lineas: 'a\r\nb\rc\nd\te', separadores: '\u2028\u2029', c1: '\u007f\u0085\u009f',
  json: JSON.stringify({ d: [{ n: 'Tarjeta \u0000 <b>&amp;</b>', s: 1e21, x: '\ud83d' }], nombre: 'Wíl\u0007' })
};
Object.keys(RAROS).forEach((nombre, i) => {
  caso('a' + String(i + 1).padStart(2, '0'), 'carácter raro «' + nombre + '»: copias sin caracteres que rompen XML 1.0 y el valor vuelve exacto', async () => {
    const v = RAROS[nombre], ls = new LS(), nat = new Nat();
    let st = await abre(ls, nat); st.setItem(K, v); await cierra(st);
    const malos = xmlFallas.slice();
    const r = [];
    st = await abre(ls, nat); r.push(['dos copias', st.getItem(K)]); await cierra(st);
    const ls2 = new LS(); st = await abre(ls2, nat); r.push(['solo nativa', st.getItem(K)]); await cierra(st);
    const nat2 = new Nat(); st = await abre(ls, nat2); r.push(['solo WebView', st.getItem(K)]); await cierra(st);
    const st3 = await abre(ls, null); r.push(['WebView sin nativa', st3.getItem(K)]);
    const mal = r.filter(x => x[1] !== v);
    return { ok: !malos.length && !mal.length && !xmlFallas.length, detalle: (malos.length || xmlFallas.length ? 'XML inválido: ' + xmlFallas.slice(0, 3).join('; ') + '. ' : '') + (mal.length ? 'no vuelve igual: ' + mal.map(x => x[0] + '=' + corta(x[1])).join(', ') : '') };
  });
});

/* regla 9: el sobre entero (con el valor ya escapado) puede tener hasta 1.000.000 de caracteres */
async function cabecera(ls, nat) { /* largo del sobre sin el valor, para tipo v, con el reloj fijo */
  const st = await abre(ls, nat, { reloj: () => HORA }); st.setItem(KS, 'x'); return ls.mem.get(KS).length - 1;
}
async function tamano(v, opc) {
  opc = opc || {};
  const ls = new LS(opc.ls), nat = opc.sinNat ? null : new Nat();
  let st = await abre(ls, nat, { reloj: () => HORA }); st.setItem(K, 'ANTES'); if (nat) await cierra(st);
  let lanzo = null; try { st.setItem(K, v); } catch (e) { lanzo = e.message; }
  const mem = st.getItem(K); if (nat) await cierra(st);
  const r = { lanzo, mem, sobreLs: (ls.mem.get(K) || '').length, sobreNat: nat ? (nat.mem.get(K) || '').length : 0 };
  st = await abre(ls, nat, { reloj: () => HORA }); r.dos = st.getItem(K);
  if (nat) { await cierra(st); st = await abre(new LS(), nat, { reloj: () => HORA }); r.soloNat = st.getItem(K); }
  return r;
}
caso('b01', 'sobre de exactamente 1.000.000 de caracteres (texto común): se acepta y vuelve exacto (dos copias y solo nativa)', async () => {
  const h = await cabecera(new LS(), new Nat()), v = 'a'.repeat(MAXS - h), r = await tamano(v);
  return { ok: !r.lanzo && r.dos === v && r.soloNat === v, detalle: 'cabecera ' + h + ', lanzó: ' + r.lanzo + ', sobre ' + r.sobreLs + ', vuelve: ' + (r.dos === v) + '/' + (r.soloNat === v) };
});
caso('b02', 'sobre de 1.000.001 caracteres: setItem lanza y queda el valor anterior (en memoria y al abrir)', async () => {
  const h = await cabecera(new LS(), new Nat()), r = await tamano('a'.repeat(MAXS - h + 1));
  return { ok: !!r.lanzo && r.mem === 'ANTES' && r.dos === 'ANTES' && r.soloNat === 'ANTES', detalle: 'lanzó: ' + r.lanzo + ', memoria ' + corta(r.mem) + ', al abrir ' + corta(r.dos) + ', solo nativa ' + corta(r.soloNat) };
});
caso('b03', '800.001 caracteres (la mitad barras) con un \\u0000: el valor cabe, el sobre escapado no (1.200.006): lanza y queda el anterior', async () => {
  const v = '\\a'.repeat(400000) + '\u0000', r = await tamano(v);
  return { ok: !!r.lanzo && r.mem === 'ANTES' && r.dos === 'ANTES', detalle: 'largo del valor ' + v.length + ', lanzó: ' + r.lanzo + ', memoria ' + corta(r.mem) + ', al abrir ' + corta(r.dos) };
});
caso('b04', '170.000 × \\u0001 (cada uno se escapa a 6 caracteres: 1.020.000): lanza y queda el anterior', async () => {
  const r = await tamano('\u0001'.repeat(170000));
  return { ok: !!r.lanzo && r.mem === 'ANTES' && r.dos === 'ANTES', detalle: 'lanzó: ' + r.lanzo + ', memoria ' + corta(r.mem) + ', al abrir ' + corta(r.dos) };
});
caso('b05', 'valor con caracteres de control cuyo sobre escapado mide justo 1.000.000: se acepta y vuelve exacto', async () => {
  const h = await cabecera(new LS(), new Nat());
  /* tipo e: cada \u0001 ocupa 6; se completa con letras hasta el tope exacto */
  const nCtl = 100000, resto = MAXS - h - nCtl * 6, v = '\u0001'.repeat(nCtl) + 'b'.repeat(resto);
  const r = await tamano(v);
  return { ok: !r.lanzo && r.sobreLs === MAXS && r.dos === v && r.soloNat === v, detalle: 'lanzó: ' + r.lanzo + ', sobre ' + r.sobreLs + ', vuelve: ' + (r.dos === v) + '/' + (r.soloNat === v) };
});
caso('b06', 'sobre de 900.000 caracteres con el WebView lleno (cuota de 1 MB): no lanza (regla 7) y vuelve desde la nativa', async () => {
  const v = 'c'.repeat(900000), r = await tamano(v, { ls: { quota: 1024 * 1024 } });
  return { ok: !r.lanzo && r.soloNat === v && r.dos === v, detalle: 'lanzó: ' + r.lanzo + ', WebView ' + r.sobreLs + ' caracteres, vuelve: ' + (r.dos === v) + '/' + (r.soloNat === v) };
});
caso('b07', 'sin copia nativa, sobre de 1.000.001: lanza y queda el anterior', async () => {
  const h = await cabecera(new LS(), null), r = await tamano('a'.repeat(MAXS - h + 1), { sinNat: true });
  return { ok: !!r.lanzo && r.mem === 'ANTES' && r.dos === 'ANTES', detalle: 'lanzó: ' + r.lanzo + ', al abrir ' + corta(r.dos) };
});

/* sobres */
async function dosVersiones() { /* escribe VIEJO y NUEVO; devuelve los sobres que HCStore dejó */
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'VIEJO'); await cierra(st);
  const viejo = nat.mem.get(K);
  st.setItem(K, 'NUEVO'); await cierra(st);
  return { ls, nat, viejo, nuevo: nat.mem.get(K) };
}
caso('c01', 'sobre falso con n más alto y suma mala en la nativa: pierde, y queda en «~danado»', async () => {
  const { ls, nat } = await dosVersiones();
  const falso = 'hc1|99|deadbeef|v|FALSO'; nat.mem.set(K, falso);
  const st = await abre(ls, nat); await cierra(st);
  return { ok: st.getItem(K) === 'NUEVO' && rescata(nat.mem.get(K + '~danado'), K) === falso, detalle: 'da ' + corta(st.getItem(K)) + ', ~danado abierto=' + corta(rescata(nat.mem.get(K + '~danado'), K)) };
});
caso('c02', 'copia vieja con el n cambiado a uno más alto (la suma no se tocó): «una copia cambiada» no debe ganar (regla 1)', async () => {
  const { ls, nat, viejo } = await dosVersiones();
  const p = viejo.split('|'); p[1] = '99'; const cambiado = p.join('|');
  nat.mem.set(K, cambiado);
  const st = await abre(ls, nat);
  return { ok: st.getItem(K) === 'NUEVO', detalle: 'nativa = ' + corta(cambiado) + ' → da ' + corta(st.getItem(K)) + ' (la suma no cubre n: un dígito cambiado en n no se descubre)' };
});
caso('c03', 'lápida con el n subido (la suma no se tocó): no debe borrar un dato más nuevo', async () => {
  const { ls, nat } = await dosVersiones();
  nat.mem.set(K, 'hc1|98|811c9dc5|x|'); /* en la v1 una lápida valía para cualquier clave y cualquier n */
  const st = await abre(ls, nat);
  return { ok: st.getItem(K) === 'NUEVO', detalle: 'da ' + corta(st.getItem(K)) };
});
caso('c04', 'sobre válido de OTRA clave copiado encima (la suma no cubre la clave): no debe dar el valor de otra clave', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); st.setItem(KW, 'ASISTENTE'); await cierra(st);
  ls.mem.set(K, ls.mem.get(KW)); /* el sobre de .wiz tiene n más alto */
  st = await abre(ls, nat);
  return { ok: st.getItem(K) === 'PLAN', detalle: 'da ' + corta(st.getItem(K)) };
});
caso('c05', 'sobre con suma correcta y n = 9×10^15 (el más alto que vale, regla 1): lo que se guarda después tiene que volver', async () => {
  /* solo se logra rehaciendo la suma (quien escribe en la caja de la app); el PLAN dice que la suma no es seguridad */
  const ls = new LS(), nat = new Nat();
  nat.mem.set(K, lib._sobre(K, 9000000000000000, 'X'));
  let st = await abre(ls, nat);
  const leido = st.getItem(K);
  let lanzo = null; try { st.setItem(K, 'DESPUES'); st.setItem(KW, 'OTRA'); } catch (e) { lanzo = e.message; }
  await cierra(st);
  const sobreNuevo = nat.mem.get(KW);
  st = await abre(ls, nat);
  const a = st.getItem(K), b = st.getItem(KW);
  return { ok: a === 'DESPUES' && b === 'OTRA', detalle: 'al abrir da ' + corta(leido) + '; setItem lanzó: ' + lanzo + '; sobre siguiente ' + corta(sobreNuevo) + '; al volver a abrir: ' + K + '=' + corta(a) + ', ' + KW + '=' + corta(b) + ', dañadas ' + JSON.stringify(st.estado().danados) };
});
caso('c06', 'texto sin sobre en la copia nativa, WebView vacío: no se acepta y queda en «~danado»', async () => {
  const ls = new LS(), nat = new Nat(); nat.mem.set(K, '{"deudas":[{"n":"FALSA"}]}');
  const st = await abre(ls, nat); await cierra(st);
  return { ok: st.getItem(K) === null && rescata(nat.mem.get(K + '~danado'), K) === '{"deudas":[{"n":"FALSA"}]}', detalle: 'da ' + corta(st.getItem(K)) + ', ~danado abierto=' + corta(rescata(nat.mem.get(K + '~danado'), K)) };
});
caso('c07', 'texto sin sobre en la nativa y sobre bueno en el WebView: gana el del WebView', async () => {
  const { ls, nat } = await dosVersiones(); nat.mem.set(K, '{"x":1}');
  const st = await abre(ls, nat);
  return { ok: st.getItem(K) === 'NUEVO', detalle: 'da ' + corta(st.getItem(K)) };
});
caso('c08', 'regla 2 (v2): valor sin sobre en el WebView (de una versión anterior) NO se carga, y queda rescatable en «~danado» sin romper el XML', async () => {
  const ls = new LS(), nat = new Nat(), v = '{"plan":1,"n":"Ñandú \u0000"}'; ls.mem.set(K, v);
  const st = await abre(ls, nat); const a = st.getItem(K); await cierra(st);
  const res = rescata(nat.mem.get(K + '~danado'), K);
  return { ok: a === null && res === v && !xmlFallas.length, detalle: 'da ' + corta(a) + ', ~danado abierto ' + (res === v ? 'exacto' : corta(res)) + (xmlFallas.length ? ', XML: ' + xmlFallas[0] : '') };
});
caso('c09', 'WebView con texto vacío o cortado sin «hc1|» y nativa principal dañada: se usa «~abrir», no la basura', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'BUENO'); await cierra(st);
  st = await abre(ls, nat); await cierra(st); /* al abrir se guarda «~abrir» con BUENO */
  const r = [];
  for (const basura of ['', 'h', 'hc', 'hc1', 'hB1|3|00000000|v|BUENO']) {
    const l2 = new LS(), n2 = new Nat(); n2.mem = new Map(nat.mem);
    l2.mem.set(K, basura); n2.mem.set(K, 'hc1|7|0000'); /* nativa principal cortada */
    const s2 = await abre(l2, n2); r.push([basura, s2.getItem(K)]);
  }
  const mal = r.filter(x => x[1] !== 'BUENO');
  return { ok: !mal.length, detalle: mal.length ? mal.map(x => 'WebView ' + JSON.stringify(x[0]) + ' → da ' + corta(x[1])).join('; ') : 'bien' };
});
caso('c10', 'WebView con texto vacío (copia cortada a cero) y sin copia nativa todavía: no debe salir el texto vacío como dato', async () => {
  const ls = new LS(), nat = new Nat(); ls.mem.set(K, '');
  const st = await abre(ls, nat);
  return { ok: st.getItem(K) === null, detalle: 'da ' + corta(st.getItem(K)) + ' (un texto vacío o cortado sin «hc1|» pasa como valor de una versión anterior)' };
});

caso('c11', 'la hora del teléfono va un año para atrás entre una vida y otra: lo nuevo sigue ganando a lo viejo', async () => {
  const ls = new LS(), nat = new Nat(); let hora = HORA;
  let st = await abre(ls, nat, { reloj: () => hora }); st.setItem(K, 'VIEJO'); await cierra(st);
  hora = HORA - 365 * 86400000;
  st = await abre(ls, nat, { reloj: () => hora }); st.setItem(K, 'NUEVO'); await cierra(st);
  const vieja = (await (async () => { const l = new LS(), n2 = new Nat(); const s2 = await abre(l, n2, { reloj: () => HORA }); s2.setItem(K, 'VIEJO'); await cierra(s2); return n2.mem.get(K); })());
  nat.mem.set(K, vieja); /* la nativa se quedó con la copia de antes del cambio de hora */
  hora = HORA - 400 * 86400000;
  st = await abre(ls, nat, { reloj: () => hora });
  return { ok: st.getItem(K) === 'NUEVO', detalle: 'da ' + corta(st.getItem(K)) + ' (WebView ' + corta(ls.mem.get(K)) + ', nativa ' + corta(vieja) + ')' };
});

/* dañados */
caso('d01', 'copia del WebView dañada: el texto dañado queda exacto en «~danado» y el dato sigue', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'A'); await cierra(st);
  const dan = 'hc1|1|zzzz|v|A-cortado'; ls.mem.set(K, dan);
  st = await abre(ls, nat); await cierra(st);
  return { ok: st.getItem(K) === 'A' && rescata(nat.mem.get(K + '~danado'), K) === dan, detalle: 'da ' + corta(st.getItem(K)) + ', ~danado abierto=' + corta(rescata(nat.mem.get(K + '~danado'), K)) };
});
caso('d02', 'un segundo daño no pisa el primero en «~danado»', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'A'); await cierra(st);
  const d1 = 'hc1|1|zzzz|v|PRIMERO', d2 = 'hc1|1|yyyy|v|SEGUNDO';
  ls.mem.set(K, d1); st = await abre(ls, nat); await cierra(st);
  ls.mem.set(K, d2); st = await abre(ls, nat); await cierra(st);
  nat.mem.set(K, 'hc1|1|xxxx|v|TERCERO'); st = await abre(ls, nat); await cierra(st);
  return { ok: rescata(nat.mem.get(K + '~danado'), K) === d1, detalle: '~danado abierto=' + corta(rescata(nat.mem.get(K + '~danado'), K)) };
});
caso('d03', 'texto dañado con \\u0000 en el WebView: al pasar a «~danado» nativo no rompe el XML y se puede rescatar', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'A'); await cierra(st);
  const dan = 'hc1|1|zzzz|v|{"n":"a\u0000b"}'; ls.mem.set(K, dan); xmlFallas = [];
  st = await abre(ls, nat); await cierra(st);
  const guardado = rescata(nat.mem.get(K + '~danado'), K);
  return { ok: !xmlFallas.length && guardado === dan, detalle: 'XML: ' + (xmlFallas.join('; ') || 'bien') + ', ~danado abierto ' + (guardado === dan ? 'exacto' : corta(guardado)) };
});
caso('d04', 'las dos copias dañadas y sin «~abrir»: no hay dato, lo dañado queda, y el primer guardado (el ejemplo) no lo pisa', async () => {
  const ls = new LS(), nat = new Nat();
  ls.mem.set(K, 'hc1|4|zzzz|v|WEB'); nat.mem.set(K, 'hc1|4|yyyy|v|NAT');
  let st = await abre(ls, nat); const a = st.getItem(K);
  st.setItem(K, 'EJEMPLO'); await cierra(st);
  const d = rescata(nat.mem.get(K + '~danado'), K);
  st = await abre(ls, nat); await cierra(st);
  const d2 = rescata(nat.mem.get(K + '~danado'), K);
  return { ok: a === null && (d === 'hc1|4|zzzz|v|WEB' || d === 'hc1|4|yyyy|v|NAT') && d2 === d, detalle: 'da ' + corta(a) + ', ~danado=' + corta(d) + ', después ' + corta(d2) + ' (solo se guarda una de las dos copias dañadas)' };
});
caso('d05', 'sin copia nativa: lo dañado va a «~danado» del WebView y un segundo daño no lo pisa', async () => {
  const ls = new LS();
  let st = await abre(ls, null); st.setItem(K, 'A');
  ls.mem.set(K, 'hc1|1|zzzz|v|UNO'); st = await abre(ls, null);
  ls.mem.set(K, 'hc1|1|zzzz|v|DOS'); st = await abre(ls, null);
  return { ok: rescata(ls.mem.get(K + '~danado'), K) === 'hc1|1|zzzz|v|UNO', detalle: '~danado abierto=' + corta(rescata(ls.mem.get(K + '~danado'), K)) };
});
caso('d06', 'copia sana de 700.000 caracteres (la mitad barras, sin escapar) que se daña en un carácter (\\u0000): «~danado» se puede abrir y da el texto exacto', async () => {
  /* el sobre original cabe (tipo v, 700.000); el texto dañado, al escaparse para «~danado», dobla las 350.000 barras */
  const ls = new LS(), nat = new Nat(), v = '\\a'.repeat(350000);
  let st = await abre(ls, nat); st.setItem(K, v); await cierra(st);
  const s0 = ls.mem.get(K), i = s0.length - 10, dan = s0.slice(0, i) + ' ' + s0.slice(i + 1);
  ls.mem.set(K, dan); xmlFallas = [];
  st = await abre(ls, nat); await cierra(st);
  const crudo = nat.mem.get(K + '~danado'), res = rescata(crudo, K);
  return { ok: st.getItem(K) === v && res === dan, detalle: 'el dato sigue: ' + (st.getItem(K) === v) + '; ~danado mide ' + (crudo ? crudo.length : null) + ' caracteres y al abrirlo da ' + (res === dan ? 'el texto exacto' : (res === undefined ? 'nada (no abre: pasa del tope de 1.000.000)' : 'otro texto de ' + res.length)) };
});
caso('d07', 'copia de 999.990 caracteres (cerca del tope) con un carácter cambiado: «~danado» da el texto dañado completo', async () => {
  const ls = new LS(), nat = new Nat();
  const h = await cabecera(new LS(), new Nat()), v = 'z'.repeat(999990 - h);
  let st = await abre(ls, nat, { reloj: () => HORA }); st.setItem(K, v); await cierra(st);
  const s0 = ls.mem.get(K), dan = s0.slice(0, 50) + 'Q' + s0.slice(51);
  ls.mem.set(K, dan);
  st = await abre(ls, nat); await cierra(st);
  const res = rescata(nat.mem.get(K + '~danado'), K);
  return { ok: res === dan, detalle: 'dañado de ' + dan.length + '; al abrir «~danado» da ' + (res === dan ? 'el texto exacto' : (res === undefined ? 'nada' : res.length + ' caracteres (se cortó)')) };
});

/* Borrar todo */
function restos(ls, nat) { /* lo que queda del usuario: claves «homecoming.» que no son lápida */
  const r = [];
  for (const [k, v] of ls.mem) if (k.indexOf('homecoming.') === 0 && !LAPIDA.test(v)) r.push('ls[' + k + ']=' + corta(v));
  if (nat) for (const [k, v] of nat.mem) if (k.indexOf('homecoming.') === 0 && !LAPIDA.test(v)) r.push('nat[' + k + ']=' + corta(v));
  if (nat) for (const k of nat.mem.keys()) if (/~(abrir|danado)$/.test(k) && r.indexOf(k) < 0 && !r.some(x => x.indexOf('[' + k + ']') >= 0)) r.push('clave ' + k);
  return r;
}
caso('e01', '«Borrar todo» con datos, «~abrir» y «~danado»: no queda nada del usuario', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); st.setItem(KW, 'ASIS'); st.setItem(KS, 'SYNC'); await cierra(st);
  ls.mem.set(KW, 'hc1|2|zzzz|v|ASIS-dañado');
  st = await abre(ls, nat); await cierra(st);
  const antes = Array.from(nat.mem.keys()).filter(k => k.indexOf('~') >= 0);
  const x = await hasta(st.borraTodo(), 600000);
  const r = restos(ls, nat);
  const st2 = await abre(ls, nat); const vals = [K, KW, KS].map(k => st2.getItem(k));
  return { ok: x.hecho && !r.length && vals.every(v => v === null), detalle: 'antes había ' + antes.join(', ') + '; restos: ' + (r.join('; ') || 'ninguno') + '; al abrir ' + JSON.stringify(vals) };
});
caso('e02', '«Borrar todo» con una clave que salió dañada en las dos copias (no se cargó): su «~danado» también se va', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); await cierra(st);
  ls.mem.set(KW, 'hc1|4|zzzz|v|{"paso":2,"deuda":"Tarjeta BAC"}'); nat.mem.set(KW, 'hc1|4|yyyy|v|{"paso":2,"deuda":"Tarjeta BAC"}');
  st = await abre(ls, nat); await cierra(st);
  await hasta(st.borraTodo(), 600000);
  const r = restos(ls, nat);
  return { ok: !r.length, detalle: 'restos: ' + (r.join('; ') || 'ninguno') };
});
caso('e03', '«Borrar todo» con fallas pasajeras de la nativa (40 %): termina y no queda nada', async () => {
  const ls = new LS(), nat = new Nat({ pFalla: 0.4 });
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); st.setItem(KW, 'ASIS'); await cierra(st);
  st = await abre(ls, nat); await cierra(st);
  const x = await hasta(st.borraTodo(), 600000);
  const r = restos(ls, nat);
  return { ok: x.hecho && !r.length, detalle: 'terminó ' + x.hecho + '; restos: ' + (r.join('; ') || 'ninguno') };
});
caso('e04', '«Borrar todo» después de irse a segundo plano sin nada pendiente (regla 7): no queda nada en la nativa', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); await cierra(st);
  st = await abre(ls, nat); await cierra(st);
  await cierra(st); /* la app se va a segundo plano otra vez, sin cambios */
  await hasta(st.borraTodo(), 600000);
  const r = restos(ls, nat);
  return { ok: !r.length, detalle: 'restos: ' + (r.join('; ') || 'ninguno') };
});
caso('e05', '«Borrar todo» sin copia nativa: no queda nada en el WebView, ni «~danado»', async () => {
  const ls = new LS();
  let st = await abre(ls, null); st.setItem(K, 'PLAN'); st.setItem(KW, 'ASIS');
  ls.mem.set(KW, 'hc1|2|zzzz|v|ASIS-dañado'); st = await abre(ls, null);
  await hasta(st.borraTodo(), 1000);
  const r = restos(ls, null).concat(Array.from(ls.mem.keys()).filter(k => k.indexOf('~') >= 0));
  return { ok: !r.length, detalle: 'restos: ' + (r.join('; ') || 'ninguno') };
});

caso('e06', '«Borrar todo» en una sesión de solo lectura (regla 8): o avisa con un error, o no deja nada; y no escribe en la nativa sin haberla leído', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); await cierra(st);
  nat.fallaKeys = 3; st = await abre(ls, nat); nat.escrituras = 0;
  let error = null; try { const x = await hasta(st.borraTodo(), 600000); if (x.err) error = x.err.message; } catch (e) { error = e.message; }
  const r = restos(ls, nat);
  return { ok: (!!error || !r.length) && nat.escrituras === 0, detalle: 'natLeido=' + st.estado().natLeido + ', error: ' + error + ', escrituras nativas ' + nat.escrituras + ', restos: ' + (r.join('; ') || 'ninguno') };
});

/* claves de afuera */
caso('f01', 'claves fuera de «homecoming.» no se tocan (abrir, guardar, borrar, «Borrar todo»)', async () => {
  const ls = new LS(), nat = new Nat();
  const fuera = { 'otra.app': 'x', 'homecomingX': 'y', 'Homecoming.v7': 'z', 'homecoming': 'w', 'hc1|': 'v' };
  for (const k in fuera) { ls.mem.set(k, fuera[k]); nat.mem.set(k, 'N' + fuera[k]); }
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); st.removeItem(K); st.setItem(KW, 'A'); await cierra(st);
  st = await abre(ls, nat); await hasta(st.borraTodo(), 600000);
  const mal = [];
  for (const k in fuera) { if (ls.mem.get(k) !== fuera[k]) mal.push('ls[' + k + ']=' + corta(ls.mem.get(k))); if (nat.mem.get(k) !== 'N' + fuera[k]) mal.push('nat[' + k + ']=' + corta(nat.mem.get(k))); }
  const extra = Array.from(nat.mem.keys()).filter(k => !(k in fuera) && k.indexOf('homecoming.') !== 0);
  return { ok: !mal.length && !extra.length, detalle: (mal.join('; ') || 'intactas') + (extra.length ? '; claves nuevas: ' + extra.join(', ') : '') };
});

/* cola y espera */
caso('g01', 'espera() con la cola vacía (la app va a segundo plano sin cambios) y después un cambio: el cambio llega a la nativa', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); await cierra(st);
  await cierra(st);
  st.setItem(K, 'DESPUES'); await avanza(10000); await cierra(st);
  const enNat = nat.mem.get(K) || null;
  const st2 = await abre(new LS(), nat); /* el sistema borró el WebView */
  return { ok: st2.getItem(K) === 'DESPUES', detalle: 'nativa=' + corta(enNat) + ', al abrir sin WebView da ' + corta(st2.getItem(K)) + ', pendientes=' + st.estado().pendientes };
});
caso('g02', 'muchos cambios seguidos a la misma clave: la nativa termina con el último (lo último gana)', async () => {
  const ls = new LS(), nat = new Nat();
  const st = await abre(ls, nat);
  for (let i = 0; i < 200; i++) { st.setItem(K, 'v' + i); if (i % 7 === 0) await avanza(1); }
  await cierra(st);
  const st2 = await abre(new LS(), nat);
  return { ok: st2.getItem(K) === 'v199', detalle: 'da ' + corta(st2.getItem(K)) + ', llamadas set=' + nat.llamadasSet };
});
caso('g03', 'la nativa cae 30 s y vuelve: lo guardado mientras tanto llega (reintentos hasta 4 s)', async () => {
  const ls = new LS(), nat = new Nat();
  const st = await abre(ls, nat); nat.caida = true;
  st.setItem(K, 'EN-LA-CAIDA'); await avanza(30000); nat.caida = false; await avanza(5000);
  const x = await hasta(st.espera(), 600000);
  const st2 = await abre(new LS(), nat);
  return { ok: x.hecho && st2.getItem(K) === 'EN-LA-CAIDA', detalle: 'da ' + corta(st2.getItem(K)) };
});

/* error al leer al abrir */
caso('h01', 'keys() de la nativa falla UNA vez al abrir y el sistema ya borró el WebView: con el reintento no se pierde el plan', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); await cierra(st);
  nat.fallaKeys = 1;
  st = await abre(new LS(), nat);
  return { ok: st.getItem(K) === 'PLAN' && st.estado().natLeido !== false, detalle: 'da ' + corta(st.getItem(K)) + ', natLeido=' + st.estado().natLeido };
});
caso('h02', 'get() de una clave falla dos veces al abrir, el WebView tiene una copia más vieja: gana la nueva', async () => {
  const { ls, nat } = await dosVersiones();
  const viejaLs = (await (async () => { const l = new LS(), n = new Nat(); let s = await abre(l, n); s.setItem(K, 'VIEJO'); await cierra(s); return l.mem.get(K); })());
  ls.mem.set(K, viejaLs); nat.fallaGet[K] = 2;
  let st = await abre(ls, nat); const a = st.getItem(K); await cierra(st);
  const st2 = await abre(new LS(), nat);
  return { ok: a === 'NUEVO' && st2.getItem(K) === 'NUEVO', detalle: 'al abrir da ' + corta(a) + '; sin WebView da ' + corta(st2.getItem(K)) };
});
caso('h03', 'keys() falla 3 veces (regla 8): solo lectura, getItem da el WebView, setItem y removeItem lanzan, la nativa no se toca, y la vez siguiente sale lo nuevo', async () => {
  const { ls, nat } = await dosVersiones();
  const viejaLs = (await (async () => { const l = new LS(), n = new Nat(); let s = await abre(l, n); s.setItem(K, 'VIEJO'); await cierra(s); return l.mem.get(K); })());
  ls.mem.set(K, viejaLs); const natAntes = JSON.stringify(Array.from(nat.mem));
  nat.fallaKeys = 3; let st = await abre(ls, nat); nat.escrituras = 0;
  const e = st.estado(), a = st.getItem(K);
  let l1 = null, l2 = null; try { st.setItem(K, 'EJEMPLO'); } catch (x) { l1 = x.message; } try { st.removeItem(K); } catch (x) { l2 = x.message; }
  await cierra(st); await avanza(10000);
  const intacta = JSON.stringify(Array.from(nat.mem)) === natAntes, escr = nat.escrituras;
  const st2 = await abre(ls, nat);
  return { ok: e.natLeido === false && a === 'VIEJO' && !!l1 && !!l2 && intacta && escr === 0 && st2.getItem(K) === 'NUEVO', detalle: 'natLeido=' + e.natLeido + ', da ' + corta(a) + ', setItem lanzó: ' + !!l1 + ', removeItem lanzó: ' + !!l2 + ', nativa intacta: ' + intacta + ' (escrituras ' + escr + '), la vez siguiente ' + corta(st2.getItem(K)) };
});
caso('h04', 'el puente nativo no contesta nunca al abrir (ni éxito ni error): arranca() tiene que terminar (solo lectura o error), no dejar la app colgada', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'PLAN'); await cierra(st);
  nat.cuelga = true; nat.epoca++;
  const st2 = crea({ ls: ls, nativo: nat.mano() });
  const x = await hasta(st2.arranca(), 120000);
  return { ok: x.hecho, detalle: x.hecho ? 'terminó: ' + JSON.stringify({ natLeido: st2.estado().natLeido }) : 'arranca() sigue esperando después de 120 s: la app no abre (la regla 8 solo cubre «falla», no «no contesta»)' };
});

/* regla 7 */
caso('i01', 'WebView siempre lleno y nativa sana: setItem no lanza y el dato vuelve desde la nativa', async () => {
  const ls = new LS({ siempreFalla: true }), nat = new Nat();
  const st = await abre(ls, nat); const errs = [];
  for (let i = 0; i < 20; i++) { try { st.setItem(K, 'v' + i); } catch (e) { errs.push(i); } await avanza(3); }
  await cierra(st); const st2 = await abre(ls, nat);
  return { ok: !errs.length && st2.getItem(K) === 'v19', detalle: 'lanzó en ' + JSON.stringify(errs) + ', da ' + corta(st2.getItem(K)) };
});
caso('i02', 'WebView lleno y la nativa tuvo UNA falla pasajera: setItem no lanza y el último valor llega', async () => {
  const ls = new LS({ siempreFalla: true }), nat = new Nat();
  const st = await abre(ls, nat);
  nat.pFalla = 1; st.setItem(K, 'uno'); await avanza(2); nat.pFalla = 0;
  let lanzo = null; try { st.setItem(K, 'dos'); } catch (e) { lanzo = e.message; }
  await cierra(st); const st2 = await abre(ls, nat);
  return { ok: !lanzo && st2.getItem(K) === 'dos', detalle: 'lanzó: ' + lanzo + ', al abrir ' + corta(st2.getItem(K)) };
});
caso('i03', 'WebView lleno y nativa caída: setItem no lanza, alFallar llega UNA vez, y cuando la nativa vuelve el valor llega', async () => {
  const ls = new LS(), nat = new Nat(); let avisos = 0, avisoEn = null;
  const st = await abre(ls, nat, { alFallar: () => { avisos++; if (avisoEn === null) avisoEn = ahora; } });
  st.setItem(K, 'ANTES'); await cierra(st);
  ls.siempreFalla = true; nat.caida = true; const t0 = ahora;
  let lanzo = null; try { st.setItem(K, 'SOLO-EN-COLA'); } catch (e) { lanzo = e.message; }
  await avanza(60000);
  const avisos60 = avisos;
  nat.caida = false; const x = await hasta(st.espera(), 600000);
  const st2 = await abre(new LS(), nat);
  return { ok: !lanzo && avisos60 === 1 && x.hecho && st2.getItem(K) === 'SOLO-EN-COLA', detalle: 'lanzó: ' + lanzo + ', alFallar ' + avisos60 + ' vez/veces en 60 s' + (avisoEn !== null ? ' (a los ' + (avisoEn - t0) + ' ms)' : '') + ', al volver la nativa da ' + corta(st2.getItem(K)) };
});
caso('i04', 'sin copia nativa y el WebView lleno: setItem lanza (regla 7, primer caso) y queda el anterior', async () => {
  const ls = new LS(); const st = await abre(ls, null); st.setItem(K, 'ANTES');
  ls.siempreFalla = true; let lanzo = null; try { st.setItem(K, 'NO'); } catch (e) { lanzo = e.message; }
  return { ok: !!lanzo && st.getItem(K) === 'ANTES', detalle: 'lanzó: ' + lanzo + ', en memoria ' + corta(st.getItem(K)) };
});
caso('i05', 'el WebView guarda bien y la nativa está caída: alFallar NO llega (nada vive solo en la cola)', async () => {
  const ls = new LS(), nat = new Nat(); let avisos = 0;
  const st = await abre(ls, nat, { alFallar: () => { avisos++; } });
  nat.caida = true; st.setItem(K, 'EN-WEBVIEW'); await avanza(60000);
  return { ok: avisos === 0, detalle: 'alFallar ' + avisos + ' veces' };
});
caso('i06', 'borrar con el WebView sin poder guardar la lápida y la nativa caída: alFallar avisa, o el borrado no se deshace al matar la app', async () => {
  /* regla 7 dice «un dato»; un borrado que solo vive en la cola también se pierde: la deuda borrada vuelve sin aviso */
  const ls = new LS(), nat = new Nat(); let avisos = 0;
  let st = await abre(ls, nat, { alFallar: () => { avisos++; } });
  st.setItem(K, 'DEUDA'); await cierra(st);
  ls.siempreFalla = true; nat.caida = true;
  st.removeItem(K); await avanza(60000);
  nat.caida = false; ls.siempreFalla = false; nat.epoca++; /* la app muere */
  st = await abre(ls, nat);
  const vuelve = st.getItem(K);
  return { ok: avisos > 0 || vuelve === null, detalle: 'alFallar ' + avisos + ' veces; al abrir da ' + corta(vuelve) };
});

/* «~abrir» y lápidas */
caso('j01', 'las dos copias principales dañadas: sale el dato de «~abrir»', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'AL-ABRIR'); await cierra(st);
  st = await abre(ls, nat); await cierra(st);
  ls.mem.set(K, 'hc1|9|zzzz|v|x'); nat.mem.set(K, 'hc1|9|yyyy|v|y');
  st = await abre(ls, nat);
  return { ok: st.getItem(K) === 'AL-ABRIR', detalle: 'da ' + corta(st.getItem(K)) };
});
caso('j02', 'borrado con lápida y una copia vieja que vuelve al WebView (p. ej. restaurada): sigue borrado', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'VIEJO'); await cierra(st);
  const vieja = ls.mem.get(K);
  st.removeItem(K); await cierra(st);
  ls.mem.set(K, vieja);
  st = await abre(ls, nat); const a = st.getItem(K);
  ls.mem.delete(K); nat.mem.set(K, vieja); st = await abre(ls, nat); const b = st.getItem(K);
  return { ok: a === null, detalle: 'copia vieja en el WebView → ' + corta(a) + ' (info: si la vieja vuelve a la nativa y el WebView está vacío → ' + corta(b) + '; ahí no hay lápida en ninguna copia)' };
});
caso('j03', 'borrar sin cierre ordenado: lápida en el WebView, la nativa todavía con el dato y la app muere: sigue borrado', async () => {
  const ls = new LS(), nat = new Nat();
  let st = await abre(ls, nat); st.setItem(K, 'DATO'); await cierra(st);
  st.removeItem(K); nat.epoca++; /* muere antes de que la lápida llegue a la nativa */
  st = await abre(ls, nat);
  return { ok: st.getItem(K) === null, detalle: 'da ' + corta(st.getItem(K)) };
});

(async function () {
  const res = [];
  for (const c of casos) {
    if (SOLO && SOLO.indexOf(c.id) < 0) continue;
    xmlFallas = []; ahora = 0; timers = [];
    let r;
    try { r = await c.fn(); } catch (e) { r = { ok: false, detalle: 'lanzó: ' + (e && e.stack ? e.stack.split('\n').slice(0, 2).join(' ') : e) }; }
    if (r.ok && xmlFallas.length && c.id[0] !== 'a' && c.id !== 'd03') r = { ok: false, detalle: r.detalle + ' · XML inválido escrito: ' + xmlFallas.slice(0, 3).join('; ') };
    res.push({ id: c.id, ok: !!r.ok, caso: c.nombre, detalle: r.detalle, repetir: 'SOLO=' + c.id + ' node seguridad.js' });
    console.error((r.ok ? 'ok    ' : 'FALLA ') + c.id + ' ' + c.nombre + (r.ok && !VERBOSO ? '' : '\n       ' + r.detalle));
  }
  const ok = res.filter(x => x.ok).length;
  console.log(JSON.stringify({ prueba: 'seguridad.js', hcstore: RUTA, casos: res.length, bien: ok, fallas: res.filter(x => !x.ok) }, null, 1));
  console.log('RESULTADO: ' + ok + ' de ' + res.length);
  process.exit(ok === res.length ? 0 : 1);
})().catch(e => { console.error(e); console.log('RESULTADO: 0 de 1'); process.exit(1); });
