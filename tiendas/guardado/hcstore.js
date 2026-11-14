/* HCStore · prototipo del guardado de la app de tienda (tiendas/guardado/PLAN.md).
   No está en app/index.html. Lo integra el hilo de App, con el spec primero.

   Qué hace:
   - getItem, setItem y removeItem síncronos, como localStorage, así la app cambia
     «localStorage.» por «HCStore.» y nada más (26 llamadas).
   - Dos copias de cada dato: la del WebView (localStorage, se escribe al instante)
     y la nativa (Capacitor Preferences: UserDefaults en iPhone, SharedPreferences
     en Android). Si el sistema borra una, queda la otra.
   - Cada copia va en un sobre: «hc1|n|suma|tipo|valor». n crece con cada cambio y
     nunca es menor que la hora en milisegundos; al abrir gana la copia sana con el n
     más alto. La suma (FNV-1a de 32 bits) cubre la clave, n, el tipo y el valor:
     descubre una copia cortada, cambiada o de otra clave. No es seguridad: es para no
     cargar basura. Un texto sin sobre nunca vale (la primera versión de tienda ya trae
     HCStore; los datos de la PWA pasan con el archivo de respaldo).
   - Al abrir se guarda una tercera copia nativa, «~abrir»: los datos tal como
     estaban al abrir la app. Compite con las otras dos por el n más alto: sirve si
     el WebView perdió lo último y la nativa salió dañada.
   - Lo que no se puede leer nunca se pisa: va a «~danado» (en su propio sobre, escapado)
     para poder rescatarlo.
   - Si la copia nativa no se puede leer al abrir (tres intentos), esta sesión no
     escribe en ella: así no pisa datos buenos que no pudo ver. estado().natLeido lo dice.
   - Borrar deja una lápida (un sobre sin datos) para que una copia vieja no vuelva.
   - El valor se escribe sin caracteres que rompen el XML de SharedPreferences
     (\u0000 y otros de control, sustitutos sueltos, U+FFFE y U+FFFF): se escapan.
   Sin expresiones con lookbehind (regla 5). */
(function (g) {
  'use strict';
  var V = 'hc1|', MAX = 1000000, NMAX = 9000000000000000, FUTURO = 100 * 365.25 * 864e5, MAX_DAN = 6 * MAX + 200; /* MAX_DAN: lo dañado se guarda escapado y cada carácter puede volverse 6 */ /* MAX: largo del sobre (1 millón de caracteres, menos de 3 MB en UTF-8; UserDefaults avisa desde 4 MB). El plan de un usuario grande ronda 200 KB */
  var SUF_ABRIR = '~abrir', SUF_DANADO = '~danado';
  var NS = 'homecoming.'; /* solo estas claves; el resto del localStorage no se toca */

  function suma(s) { /* FNV-1a 32 sobre unidades UTF-16 */
    var h = 0x811c9dc5;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    return ('0000000' + h.toString(16)).slice(-8);
  }
  function malo(c, s, i) { /* carácter que no entra en XML 1.0 */
    if (c === 9 || c === 10 || c === 13) return false;
    if (c < 32 || c === 0xfffe || c === 0xffff) return true;
    if (c >= 0xd800 && c <= 0xdbff) { var d = s.charCodeAt(i + 1); return !(d >= 0xdc00 && d <= 0xdfff); }
    if (c >= 0xdc00 && c <= 0xdfff) { var b = s.charCodeAt(i - 1); return !(b >= 0xd800 && b <= 0xdbff); }
    return false;
  }
  function escapa(s) {
    var o = '', hay = false;
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i);
      if (c === 92) { o += '\\\\'; continue; }
      if (malo(c, s, i)) { hay = true; o += '\\u' + ('000' + c.toString(16)).slice(-4); continue; }
      o += s[i];
    }
    return hay ? o : null;
  }
  function desescapa(s) {
    var o = '';
    for (var i = 0; i < s.length; i++) {
      if (s[i] === '\\' && s[i + 1] === '\\') { o += '\\'; i++; continue; }
      if (s[i] === '\\' && s[i + 1] === 'u') {
        var h = s.substr(i + 2, 4);
        if (!/^[0-9a-f]{4}$/.test(h)) return null;
        o += String.fromCharCode(parseInt(h, 16)); i += 5; continue;
      }
      if (s[i] === '\\') return null;
      o += s[i];
    }
    return o;
  }
  /* tipo: v = valor tal cual, e = valor escapado, x = borrado (lápida). La suma ata la clave. */
  function sobre(k, n, v) {
    if (v === null) return V + n + '|' + suma(k + '|' + n + '|x|') + '|x|';
    var e = escapa(v), t = e === null ? 'v' : 'e', w = e === null ? v : e;
    return V + n + '|' + suma(k + '|' + n + '|' + t + '|' + w) + '|' + t + '|' + w;
  }
  /* devuelve {n, v} (v null = lápida) o null si está dañado o no es de esta clave */
  function abre(s, k, ahora) {
    var tope = typeof k === 'string' && k.slice(-SUF_DANADO.length) === SUF_DANADO ? MAX_DAN : MAX;
    if (typeof s !== 'string' || s.length > tope || s.indexOf(V) !== 0) return null;
    var a = s.indexOf('|', 4), b = a < 0 ? -1 : s.indexOf('|', a + 1), c = b < 0 ? -1 : s.indexOf('|', b + 1);
    if (c < 0) return null;
    var n = s.slice(4, a), h = s.slice(a + 1, b), t = s.slice(b + 1, c), w = s.slice(c + 1);
    if (!/^[1-9][0-9]{0,15}$/.test(n) || +n > NMAX || (typeof ahora === 'number' && +n > ahora + FUTURO) || !/^[0-9a-f]{8}$/.test(h)) return null; /* un n de más de 100 años adelante de la hora del teléfono no es de verdad */
    if (t !== 'v' && t !== 'e' && t !== 'x') return null;
    if (t === 'x' && w !== '') return null;
    if (suma(k + '|' + n + '|' + t + '|' + w) !== h) return null;
    if (t === 'x') return { n: +n, v: null };
    var v = t === 'e' ? desescapa(w) : w;
    return v === null ? null : { n: +n, v: v };
  }

  function crea(opc) {
    opc = opc || {};
    var ls = opc.ls !== undefined ? opc.ls : (function () { try { return g.localStorage; } catch (e) { return null; } })();
    var nat = opc.nativo || null; /* forma de Capacitor Preferences: get({key}) → {value}, set({key,value}), remove({key}), keys() → {keys} */
    var alFallar = typeof opc.alFallar === 'function' ? opc.alFallar : null; /* la app muestra save_fail */
    var reloj = typeof opc.reloj === 'function' ? opc.reloj : function () { return Date.now(); };
    var cache = {}, sobres = {}, vistas = {}, n = 0, listo = false, cola = [], enCola = {}, corriendo = null;
    var bloqueado = false, soloNat = {}, avisado = false;
    var estado = { lsOk: true, natOk: !!nat, natLeido: !!nat, fallosNat: 0, danados: [], origen: {} };

    function lsLee(k) { try { return ls ? ls.getItem(k) : null; } catch (e) { return null; } }
    function lsEscribe(k, s) { try { if (!ls) return false; ls.setItem(k, s); return true; } catch (e) { return false; } }
    function lsQuita(k) { try { if (ls) ls.removeItem(k); } catch (e) {} }
    function nuestra(k) { return typeof k === 'string' && k.indexOf(NS) === 0 && k.indexOf('~') < 0; }
    function siguiente() { n = Math.max(n + 1, Math.floor(reloj())); return n; }
    function usaNat() { return !!nat && !bloqueado; }

    function encola(k, s) { /* lo último gana; la que ya va camino al teléfono no se cambia: va otra detrás */
      if (!usaNat()) return;
      if (enCola[k] && !enCola[k].va) { enCola[k].s = s; return; }
      var it = { k: k, s: s }; enCola[k] = it; cola.push(it); corre();
    }
    function corre() {
      if (corriendo) return corriendo;
      if (!cola.length) return Promise.resolve(); /* sin nada pendiente no se arma nada: la próxima escritura arranca la cola */
      corriendo = (function paso() {
        if (!cola.length) { corriendo = null; return Promise.resolve(); }
        var it = cola[0]; it.va = true;
        var p;
        try { p = it.s === undefined ? nat.remove({ key: it.k }) : nat.set({ key: it.k, value: it.s }); } catch (e) { p = Promise.reject(e); }
        return Promise.resolve(p).then(function () {
          cola.shift(); if (enCola[it.k] === it) delete enCola[it.k];
          var otra = cola.filter(function (x) { return x.k === it.k; }); if (otra.length) enCola[it.k] = otra[otra.length - 1];
          if (soloNat[it.k] && (!enCola[it.k])) delete soloNat[it.k];
          estado.fallosNat = 0; estado.natOk = true; avisado = false; return paso();
        }, function () {
          estado.fallosNat++; estado.natOk = false; it.va = false;
          /* regla 6: el WebView no guardó y la nativa lleva 3 fallas seguidas: se avisa una vez */
          if (estado.fallosNat >= 3 && !avisado && Object.keys(soloNat).length && alFallar) { avisado = true; try { alFallar(); } catch (e) {} }
          var espera = Math.min(4000, 100 * Math.pow(2, Math.min(estado.fallosNat, 6)));
          return new Promise(function (r) { setTimeout(r, espera); }).then(paso);
        });
      })();
      return corriendo;
    }

    function aTiempo(f, ms) { /* una llamada al puente que no contesta cuenta como falla */
      return new Promise(function (ok, mal) {
        var fin = false, t = setTimeout(function () { if (!fin) { fin = true; mal(new Error('sin respuesta')); } }, ms);
        Promise.resolve().then(f).then(function (v) { if (!fin) { fin = true; clearTimeout(t); ok(v); } }, function (e) { if (!fin) { fin = true; clearTimeout(t); mal(e); } });
      });
    }
    function conIntentos(f, veces) { /* 3 intentos, con 50 y 200 ms entre ellos; cada uno con tope de 2 s */
      return aTiempo(f, 2000).then(null, function (e) {
        if (veces <= 1) throw e;
        return new Promise(function (r) { setTimeout(r, 50 * Math.pow(4, 3 - veces)); }).then(function () { return conIntentos(f, veces - 1); });
      });
    }
    function leeNativo() { /* cada lectura con sus propios intentos; si una falla las 3 veces, no se pudo leer */
      return conIntentos(function () { return nat.keys(); }, 3).then(function (r) {
        var ks = (r && Array.isArray(r.keys)) ? r.keys : null;
        if (!ks) throw new Error('keys');
        var mio = ks.filter(function (k) { return typeof k === 'string' && nuestra(k.split('~')[0]); });
        return Promise.all(mio.map(function (k) {
          return conIntentos(function () { return nat.get({ key: k }); }, 3).then(function (r) { return [k, r && typeof r.value === 'string' ? r.value : null]; });
        }));
      }).then(function (pares) { var o = {}; pares.forEach(function (p) { o[p[0]] = p[1]; }); return o; });
    }

    var api = {
      /* antes de load(): lee las dos copias, elige, repara y guarda la copia «~abrir» */
      arranca: function () {
        var lect = nat ? leeNativo().then(null, function () { bloqueado = true; estado.natLeido = false; estado.natOk = false; return {}; }) : Promise.resolve({});
        return lect.then(function (N) {
          var claves = {};
          try { for (var i = 0; ls && i < ls.length; i++) { var k0 = ls.key(i); if (typeof k0 === 'string' && k0.indexOf(NS) === 0) { var b0 = k0.split('~')[0]; if (nuestra(b0)) claves[b0] = 1; } } } catch (e) {}
          Object.keys(N).forEach(function (k) { claves[k.split('~')[0]] = 1; });
          var abrirSet = [];
          Object.keys(claves).forEach(function (k) {
            vistas[k] = 1;
            var rl = lsLee(k), rn = N[k] === undefined ? null : N[k], ra = N[k + SUF_ABRIR] === undefined ? null : N[k + SUF_ABRIR];
            var hayDan = (N[k + SUF_DANADO] != null) || lsLee(k + SUF_DANADO) !== null;
            var cand = [];
            [['ls', rl], ['nat', rn], ['abrir', ra]].forEach(function (c) {
              if (c[1] === null || c[1] === undefined) return;
              var o = abre(c[1], k, reloj());
              if (o) { o.de = c[0]; o.s = c[1]; cand.push(o); }
              else estado.danados.push({ clave: k, copia: c[0], crudo: c[1] });
            });
            /* gana la sana con n más alto, «~abrir» incluida (todo cambio después de abrir tiene n más alto que ella); empate: nativa, después WebView */
            var rango = { nat: 3, ls: 2, abrir: 1 }, gana = null;
            cand.forEach(function (o) {
              if (!gana || o.n > gana.n || (o.n === gana.n && rango[o.de] > rango[gana.de])) gana = o;
            });
            cand.forEach(function (o) { n = Math.max(n, o.n); });
            if (gana) {
              estado.origen[k] = gana.de;
              if (gana.v !== null) { cache[k] = gana.v; abrirSet.push(k); }
              sobres[k] = gana.s;
            }
            /* lo dañado se guarda una sola vez en «~danado», en su sobre (escapado: no rompe el XML) */
            var dan = estado.danados.filter(function (d) { return d.clave === k; })[0];
            if (dan && !hayDan) {
              var sd = sobre(k + SUF_DANADO, siguiente(), dan.crudo.length > MAX ? dan.crudo.slice(0, MAX) : dan.crudo); /* exacto hasta MAX; más largo no se pudo haber guardado con HCStore y se guarda su comienzo */
              if (usaNat()) encola(k + SUF_DANADO, sd); else lsEscribe(k + SUF_DANADO, sd);
            }
          });
          /* reparar: las dos copias quedan iguales a la ganadora */
          Object.keys(sobres).forEach(function (k) {
            var s = sobres[k];
            if (lsLee(k) !== s && !lsEscribe(k, s)) estado.lsOk = false;
            if (usaNat() && N[k] !== s) encola(k, s);
          });
          abrirSet.forEach(function (k) { if (usaNat() && N[k + SUF_ABRIR] !== sobres[k]) encola(k + SUF_ABRIR, sobres[k]); });
          listo = true;
          return api.estado();
        });
      },
      getItem: function (k) { k = String(k); return Object.prototype.hasOwnProperty.call(cache, k) ? cache[k] : null; },
      setItem: function (k, v) {
        k = String(k); v = String(v);
        var m = Math.max(n + 1, Math.floor(reloj())), s = sobre(k, m, v);
        if (s.length > MAX) throw new Error('HCStore: valor demasiado grande');
        /* sin poder leer la nativa al abrir: solo lectura. No se guarda nada que después pise datos que no se vieron */
        if (bloqueado) throw new Error('HCStore: solo lectura (no se pudo leer la copia nativa)');
        var okLs = lsEscribe(k, s); estado.lsOk = okLs;
        /* regla 6: lanza solo si el WebView no guardó y no hay copia nativa. Con nativa, la falla se sabe después: alFallar */
        if (!okLs && !usaNat()) throw new Error('HCStore: no se pudo guardar');
        n = m; cache[k] = v; sobres[k] = s; vistas[k] = 1;
        if (okLs) delete soloNat[k]; else soloNat[k] = 1;
        encola(k, s);
      },
      removeItem: function (k) {
        k = String(k);
        if (!Object.prototype.hasOwnProperty.call(cache, k) && !sobres[k] && !vistas[k]) return;
        if (bloqueado) throw new Error('HCStore: solo lectura (no se pudo leer la copia nativa)');
        var m = Math.max(n + 1, Math.floor(reloj())), s = sobre(k, m, null);
        var okLs = lsEscribe(k, s); estado.lsOk = okLs;
        if (!okLs && !usaNat()) throw new Error('HCStore: no se pudo borrar'); /* sin nativa, como setItem: nada cambia */
        n = m; delete cache[k]; sobres[k] = s;
        if (okLs) delete soloNat[k]; else soloNat[k] = 1; /* un borrado que solo vive en la cola también cuenta para alFallar */
        lsQuita(k + SUF_DANADO); lsQuita(k + SUF_ABRIR);
        encola(k, s); encola(k + SUF_ABRIR, undefined); encola(k + SUF_DANADO, undefined);
      },
      /* «Borrar todo»: ninguna copia queda con datos (las lápidas no llevan datos), tampoco las dañadas */
      borraTodo: function () {
        var ks = {}; [cache, sobres, vistas].forEach(function (o) { Object.keys(o).forEach(function (k) { ks[k] = 1; }); });
        Object.keys(ks).forEach(function (k) { vistas[k] = 1; api.removeItem(k); });
        return api.espera();
      },
      espera: function () { return corre(); }, /* se llama al irse a segundo plano (pause / visibilitychange) */
      estado: function () { return { listo: listo, lsOk: estado.lsOk, natOk: estado.natOk, natLeido: estado.natLeido, fallosNat: estado.fallosNat, pendientes: cola.length, enRiesgo: Object.keys(soloNat).length, danados: estado.danados.map(function (d) { return { clave: d.clave, copia: d.copia }; }), origen: estado.origen }; }
    };
    return api;
  }

  var exp = { crea: crea, _sobre: sobre, _abre: abre, _suma: suma };
  if (typeof module !== 'undefined' && module.exports) module.exports = exp; else g.HCStoreLib = exp;
})(typeof globalThis !== 'undefined' ? globalThis : this);
