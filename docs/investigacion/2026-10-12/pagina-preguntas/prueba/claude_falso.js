/* window.claude falso para las pruebas. Sigue claude.d.ts, db.d.ts y user.d.ts (contrato 0.2.75).
 *
 * Estricto a propósito: si la página llama algo que el verdadero no tiene, aquí también falla.
 *  - window.claude solo trae `use`, congelado.
 *  - use("db") y use("user") dan un espacio de nombres congelado; cualquier otro nombre da null.
 *  - Leer un miembro que no existe en un espacio de nombres, una referencia o una foto
 *    anota una violación (window.__fake.log.violaciones). La prueba exige que estén vacías.
 *  - doc() y collection() lanzan TypeError con rutas mal armadas (número de partes, caracteres).
 *  - set() exige un objeto plano, JSON puro (sin undefined), menos de 256 KiB.
 *  - Dos escrituras al mismo documento a la vez: violación.
 *  - Los rechazos son objetos {code, message}, no Error.
 *
 * La base vive en el servidor de la prueba (/__db/*), así sobrevive a recargas y se puede ver desde Python.
 *
 * Configuración, antes de la página:  window.__CFG = {modo, codigo, can, portapapeles, ls}
 *  modo:  ok | nulo | falla | lectura | lento | sinclaude
 *  codigo (modo falla): code con que rechaza set(); por omisión "unavailable"
 *  can: true | false | null  (respuesta de user.can("data.write")); lectura implica false
 *  portapapeles: ok | rechaza | ausente
 *  ls: "lanza" hace que localStorage lance SecurityError
 */
(function () {
  var cfg = window.__CFG || {};
  var modo = cfg.modo || 'ok';
  var log = { usos: [], lecturas: [], intentos: [], escrituras: [], violaciones: [], portapapeles: [] };
  var enVuelo = {};
  var soltar = null;
  var espera = modo === 'lento' ? new Promise(function (r) { soltar = r; }) : Promise.resolve();

  function violacion(m) { log.violaciones.push(m); }
  function errDb(code) { return { code: code, message: code + ' (falso)' }; }
  function esperar(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function clonar(x) { return JSON.parse(JSON.stringify(x)); }
  function congelar(o) {
    if (o && typeof o === 'object') { Object.keys(o).forEach(function (k) { congelar(o[k]); }); Object.freeze(o); }
    return o;
  }

  /* Un espacio de nombres solo tiene los miembros declarados en los .d.ts. */
  function estricto(nombre, obj) {
    Object.freeze(obj);
    return new Proxy(obj, {
      get: function (t, k) {
        if (typeof k === 'symbol' || k === 'then' || k === 'toJSON') { return undefined; }
        if (!(k in t)) { violacion(nombre + '.' + String(k) + ' no existe en el contrato'); return undefined; }
        return t[k];
      },
      set: function (t, k) { violacion('asignación a ' + nombre + '.' + String(k) + ' (está congelado)'); return false; },
      defineProperty: function (t, k) { violacion('defineProperty en ' + nombre + '.' + String(k)); return false; },
      deleteProperty: function (t, k) { violacion('delete en ' + nombre + '.' + String(k)); return false; }
    });
  }

  function validarRuta(path, esDoc) {
    if (typeof path !== 'string') { throw new TypeError('la ruta tiene que ser texto'); }
    var segs = path.split('/');
    if (segs.length > 16 || path.length > 1000) { throw new TypeError('ruta demasiado larga'); }
    segs.forEach(function (s) {
      if (!/^[A-Za-z0-9_\-.~:@+]+$/.test(s) || s === '.' || s === '..' || s.length > 200) {
        throw new TypeError('segmento inválido: «' + s + '»');
      }
    });
    if (esDoc && segs.length % 2 !== 0) { throw new TypeError('un documento tiene número par de partes: ' + path); }
    if (!esDoc && segs.length % 2 !== 1) { throw new TypeError('una colección tiene número impar de partes: ' + path); }
  }

  function validarCuerpo(data) {
    if (data === null || typeof data !== 'object' || Array.isArray(data)) { throw errDb('invalid_argument'); }
    var p = Object.getPrototypeOf(data);
    if (p !== Object.prototype && p !== null) { throw errDb('invalid_argument'); }
    (function revisar(x, hondo) {
      if (hondo > 32) { throw errDb('invalid_argument'); }
      if (x === undefined || typeof x === 'function' || typeof x === 'symbol') { throw errDb('invalid_argument'); }
      if (x && typeof x === 'object') { Object.keys(x).forEach(function (k) { revisar(x[k], hondo + 1); }); }
    })(data, 0);
    if (JSON.stringify(data).length > 256 * 1024) { throw errDb('invalid_argument'); }
  }

  function instantanea(id, existe, datos) {
    return congelar({
      id: id,
      exists: existe,
      data: function () { return existe ? congelar(clonar(datos)) : undefined; },
      metadata: { fromCache: false, hasPendingWrites: false }
    });
  }

  function servidor(ruta, opciones) {
    return fetch(ruta, opciones).then(function (r) { return r.json(); });
  }

  function referencia(path) {
    validarRuta(path, true);
    var segs = path.split('/');
    var ref = {
      id: segs[segs.length - 1],
      path: path,
      get: function () {
        log.lecturas.push(path);
        return esperar(10).then(function () {
          return servidor('/__db/get?path=' + encodeURIComponent(path));
        }).then(function (r) { return instantanea(segs[segs.length - 1], r.exists, r.data); });
      },
      set: function (data) {
        return Promise.resolve().then(function () {
          validarCuerpo(data);
          if (enVuelo[path]) { violacion('dos escrituras a la vez en ' + path); }
          enVuelo[path] = true;
          log.intentos.push({ path: path, data: clonar(data) });
          return esperar(30).then(function () {
            if (modo === 'falla') { throw errDb(cfg.codigo || 'unavailable'); }
            if (modo === 'lectura') { throw errDb('invalid_argument'); }
            return servidor('/__db/set', { method: 'POST', body: JSON.stringify({ path: path, data: data }) });
          }).then(function () {
            log.escrituras.push({ path: path, data: clonar(data) });
          });
        }).then(function (v) { enVuelo[path] = false; return v; }, function (e) { enVuelo[path] = false; throw e; });
      },
      update: function () { return Promise.reject(errDb('invalid_argument')); },
      delete: function () { return Promise.resolve(); },
      acquire: function () { return Promise.resolve({ acquired: true }); },
      onSnapshot: function () { return function () {}; },
      collection: function (p) { validarRuta(path + '/' + p, false); return estricto('CollectionReference', { path: path + '/' + p }); }
    };
    return estricto('DocumentReference', ref);
  }

  var DB = estricto('db', {
    doc: function (p) { return referencia(p); },
    collection: function (p) { validarRuta(p, false); return estricto('CollectionReference', { path: p }); }
  });

  var USER = estricto('user', {
    isOwner: function () { return Promise.resolve(true); },
    canEdit: function () { return Promise.resolve(true); },
    can: function (nombre) {
      if (typeof nombre !== 'string') { return Promise.resolve(false); }
      if (modo === 'lectura' || cfg.can === false) { return Promise.resolve(false); }
      if (cfg.can === null) { return Promise.resolve(null); }
      return Promise.resolve(true);
    },
    me: function () {
      return Promise.resolve({ id: 'u_prueba', name: '', avatarUrl: 'data:,', color: '#304DB5', email: null, isOwner: true, canEdit: true });
    },
    id: function () { return Promise.resolve('u_prueba'); },
    profiles: function (ids) { return Promise.resolve({}); },
    name: function () { return Promise.resolve(''); },
    avatarUrl: function () { return Promise.resolve('data:,'); },
    search: function () { return Promise.resolve([]); },
    email: function () { return Promise.resolve(null); }
  });

  var memo = {};
  var CLAUDE = estricto('window.claude', {
    use: function (nombre) {
      log.usos.push(nombre);
      if (typeof nombre !== 'string') { return Promise.reject(new TypeError('use() pide un nombre')); }
      if (nombre !== 'db' && nombre !== 'user') { return Promise.resolve(null); }
      if (!memo[nombre]) {
        memo[nombre] = espera.then(function () {
          if (modo === 'nulo') { return null; }
          return nombre === 'db' ? DB : USER;
        });
      }
      return memo[nombre];
    }
  });

  if (modo !== 'sinclaude') {
    Object.defineProperty(window, 'claude', { value: CLAUDE, writable: false, configurable: false });
  }

  /* Portapapeles falso: anota qué texto y desde qué pila. */
  /* Marca «estamos dentro de la tarea del clic»: se apaga en cuanto termina esa tarea (un setTimeout, un fetch
     o cualquier espera real la rompe). Safari exige que writeText corra ahí. */
  window.__enClic = false;
  window.addEventListener('click', function () {
    window.__enClic = true;
    setTimeout(function () { window.__enClic = false; }, 0);
  }, true);

  var cb = cfg.portapapeles || 'ok';
  if (cb === 'ausente') {
    Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true });
  } else {
    Object.defineProperty(navigator, 'clipboard', {
      configurable: true,
      value: {
        writeText: function (t) {
          log.portapapeles.push({ texto: String(t), enClic: window.__enClic === true, pila: new Error().stack });
          return cb === 'rechaza' ? Promise.reject(new DOMException('no se puede', 'NotAllowedError')) : Promise.resolve();
        }
      }
    });
  }

  /* localStorage que lanza, como en una ventana privada o con datos del sitio bloqueados. */
  if (cfg.ls === 'lanza') {
    Object.defineProperty(window, 'localStorage', {
      configurable: true,
      get: function () { throw new DOMException('acceso denegado', 'SecurityError'); }
    });
  }

  window.__fake = { log: log, soltar: function () { if (soltar) { soltar(); } }, modo: modo };
})();
