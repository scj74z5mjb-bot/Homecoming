/* window.claude falso para las pruebas del tablero. Sigue claude.d.ts, db.d.ts y user.d.ts (contrato 0.2.75).
 * Parte del falso de la página «Tu turno» de App; agrega consultas y suscripciones (onSnapshot).
 *
 * Estricto a propósito: si la página llama algo que el verdadero no tiene, aquí también falla.
 *  - window.claude solo trae `use`, congelado.
 *  - use("db") y use("user") dan un espacio de nombres congelado; cualquier otro nombre da null.
 *  - Leer un miembro que no existe en un espacio de nombres, una referencia, una consulta o una
 *    instantánea anota una violación (window.__fake.log.violaciones). La prueba exige que estén vacías.
 *  - doc() y collection() lanzan TypeError con rutas mal armadas (número de partes, caracteres).
 *  - limit() fuera de 1..1000, onSnapshot sin función de error o más de 64 suscripciones: violación.
 *  - set() exige un objeto plano, JSON puro (sin undefined), menos de 256 KiB.
 *  - Dos escrituras al mismo documento a la vez: violación.
 *  - Las instantáneas y su data() vienen congeladas; docs es una lista congelada.
 *  - Los rechazos son objetos {code, message}, no Error.
 *
 * La base vive en el servidor de la prueba (/__db/*): sobrevive a recargas y Python la cambia en vivo.
 * Las suscripciones preguntan al servidor cada `poll` ms y entregan solo cuando algo cambió.
 *
 * Configuración, antes de la página:  window.__CFG = {modo, codigo, can, portapapeles, ls, snap, get, poll}
 *  modo:  ok | nulo | falla | lectura | lento | sinclaude
 *  codigo (modo falla): code con que rechaza set(); por omisión "unavailable"
 *  can: true | false | null | "cuelga"  (respuesta de user.can("data.write")); lectura implica false; cuelga: can() nunca contesta
 *  portapapeles: ok | rechaza | ausente
 *  ls: "lanza" hace que localStorage lance SecurityError
 *  snap: ok | error (cada suscripción muere con «revoked») | mudo (nunca entrega) | cache-vacio
 *        (la primera entrega de una colección llega vacía y con fromCache: true)
 *  get: ok | rechaza | cuelga  (la lectura de la colección de respuestas)
 *  set: ok | cuelga  (cuelga: set() nunca contesta, como un visor que se quedó pegado)
 */
(function () {
  var cfg = window.__CFG || {};
  var modo = cfg.modo || 'ok';
  var snapModo = cfg.snap || 'ok';
  var getModo = cfg.get || 'ok';
  var POLL = cfg.poll || 120;
  var log = { usos: [], lecturas: [], intentos: [], escrituras: [], violaciones: [], portapapeles: [], subs: [], entregas: 0, entregasPor: {} };
  var enVuelo = {};
  var activas = 0;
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

  /* Un objeto del contrato solo tiene los miembros declarados en los .d.ts. */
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

  function metadata(cache) { return estricto('SnapshotMetadata', { fromCache: !!cache, hasPendingWrites: false }); }

  function instantanea(id, existe, datos, cache) {
    return estricto('DocumentSnapshot', {
      id: id,
      exists: existe,
      data: function () { return existe ? congelar(clonar(datos)) : undefined; },
      metadata: metadata(cache)
    });
  }

  function instantaneaConsulta(lista, previo, cache) {
    var docs = Object.freeze(lista.map(function (d) { return instantanea(d.id, true, d.data, cache); }));
    var antes = previo || {};
    var cambios = [];
    lista.forEach(function (d, i) {
      var j = JSON.stringify(d.data);
      if (!(d.id in antes)) { cambios.push({ type: 'added', doc: docs[i], oldIndex: -1, newIndex: i }); }
      else if (antes[d.id] !== j) { cambios.push({ type: 'modified', doc: docs[i], oldIndex: i, newIndex: i }); }
    });
    return estricto('QuerySnapshot', {
      docs: docs, size: docs.length, empty: docs.length === 0,
      docChanges: function () { return cambios.map(function (c) { return estricto('DocumentChange', c); }); },
      metadata: metadata(cache)
    });
  }

  function servidor(ruta, opciones) {
    return fetch(ruta, opciones).then(function (r) { return r.json(); });
  }
  function listar(col, lim) {
    return servidor('/__db/list?col=' + encodeURIComponent(col)).then(function (r) { return lim ? r.docs.slice(0, lim) : r.docs; });
  }
  function leer(path) {
    return servidor('/__db/get?path=' + encodeURIComponent(path));
  }

  /* Una suscripción: entrega pronto la primera vez y después solo cuando algo cambió. */
  function suscribir(tipo, path, lim, next, error) {
    log.subs.push(path);
    activas++;
    if (activas > 64) { violacion('más de 64 suscripciones a la vez (la 65 rechaza resource_exhausted)'); }
    if (typeof next !== 'function') { violacion('onSnapshot sin función next en ' + path); }
    if (typeof error !== 'function') { violacion('onSnapshot sin función de error en ' + path + ' (db.d.ts: «Pass it»)'); }
    var vivo = true, firma = null, previo = null, primera = true;
    var segs = path.split('/');
    function entregar(s) {
      log.entregas++;
      log.entregasPor[path] = (log.entregasPor[path] || 0) + 1;
      try { next(s); } catch (e) { setTimeout(function () { throw e; }, 0); }
    }
    function tick() {
      if (!vivo || snapModo === 'mudo') { return; }
      if (snapModo === 'error') {
        vivo = false; activas--;
        if (typeof error === 'function') { error(errDb(cfg.snapCodigo || 'revoked')); }
        return;
      }
      var p = tipo === 'q' ? listar(path, lim) : leer(path);
      p.then(function (r) {
        if (!vivo) { return; }
        if (primera && tipo === 'q' && snapModo === 'cache-vacio') {
          primera = false;
          entregar(instantaneaConsulta([], null, true));
          setTimeout(tick, cfg.cacheMs || 600);
          return;
        }
        primera = false;
        var f = JSON.stringify(r);
        if (f !== firma) {
          firma = f;
          if (tipo === 'q') {
            var s = instantaneaConsulta(r, previo, false);
            previo = {};
            r.forEach(function (d) { previo[d.id] = JSON.stringify(d.data); });
            entregar(s);
          } else {
            entregar(instantanea(segs[segs.length - 1], r.exists, r.data, false));
          }
        }
        setTimeout(tick, POLL);
      });
    }
    setTimeout(tick, cfg.snapMs || 20);
    return function () { if (vivo) { vivo = false; activas--; } };
  }

  function consulta(nombre, path, lim) {
    return {
      where: function () { return estricto('Query', consulta('Query', path, lim)); },
      orderBy: function () { return estricto('Query', consulta('Query', path, lim)); },
      limit: function (n) {
        if (typeof n !== 'number' || n < 1 || n > 1000) { violacion('limit(' + n + ') fuera de 1..1000'); }
        return estricto('Query', consulta('Query', path, n));
      },
      get: function () {
        log.lecturas.push(path);
        if (getModo === 'rechaza') { return esperar(10).then(function () { throw errDb('unavailable'); }); }
        if (getModo === 'cuelga') { return new Promise(function () {}); }
        return esperar(10).then(function () { return listar(path, lim); }).then(function (r) { return instantaneaConsulta(r, null, false); });
      },
      onSnapshot: function (next, error) { return suscribir('q', path, lim, next, error); }
    };
  }

  function coleccion(path) {
    validarRuta(path, false);
    var c = consulta('CollectionReference', path, 0);
    c.path = path;
    c.doc = function (id) { return referencia(path + '/' + (id || ('auto' + Math.random().toString(36).slice(2, 12)))); };
    c.add = function (data) { var r = referencia(path + '/auto' + Math.random().toString(36).slice(2, 12)); return r.set(data).then(function () { return r; }); };
    return estricto('CollectionReference', c);
  }

  function referencia(path) {
    validarRuta(path, true);
    var segs = path.split('/');
    var ref = {
      id: segs[segs.length - 1],
      path: path,
      get: function () {
        log.lecturas.push(path);
        return esperar(10).then(function () { return leer(path); })
          .then(function (r) { return instantanea(segs[segs.length - 1], r.exists, r.data, false); });
      },
      set: function (data) {
        return Promise.resolve().then(function () {
          validarCuerpo(data);
          if (enVuelo[path]) { violacion('dos escrituras a la vez en ' + path); }
          enVuelo[path] = true;
          log.intentos.push({ path: path, data: clonar(data) });
          if (cfg.set === 'cuelga') { return new Promise(function () {}); }
          return esperar(30).then(function () {
            if (modo === 'falla') { throw errDb(cfg.codigo || 'unavailable'); }
            if (modo === 'lectura') { throw errDb('invalid_argument'); }
            return servidor('/__db/set', { method: 'POST', body: JSON.stringify({ path: path, data: data }) });
          }).then(function () {
            log.escrituras.push({ path: path, data: clonar(data) });
          });
        }).then(function (v) { enVuelo[path] = false; return v; }, function (e) { enVuelo[path] = false; throw e; });
      },
      update: function () { violacion('update() en ' + path + ': la página no debería usarlo'); return Promise.reject(errDb('invalid_argument')); },
      delete: function () { violacion('delete() en ' + path + ': la página no borra'); return Promise.resolve(); },
      acquire: function () { return Promise.resolve({ acquired: true }); },
      onSnapshot: function (next, error) { return suscribir('d', path, 0, next, error); },
      collection: function (p) { return coleccion(path + '/' + p); }
    };
    return estricto('DocumentReference', ref);
  }

  var DB = estricto('db', {
    doc: function (p) { return referencia(p); },
    collection: function (p) { return coleccion(p); }
  });

  var USER = estricto('user', {
    isOwner: function () { return Promise.resolve(true); },
    canEdit: function () { return Promise.resolve(true); },
    can: function (nombre) {
      if (typeof nombre !== 'string') { return Promise.resolve(false); }
      if (cfg.can === 'cuelga') { return new Promise(function () {}); }
      if (modo === 'lectura' || cfg.can === false) { return Promise.resolve(false); }
      if (cfg.can === null) { return Promise.resolve(null); }
      return Promise.resolve(true);
    },
    me: function () {
      return Promise.resolve({ id: 'u_prueba', name: '', avatarUrl: 'data:,', color: '#304DB5', email: null, isOwner: true, canEdit: true });
    },
    id: function () { return Promise.resolve('u_prueba'); },
    profiles: function () { return Promise.resolve({}); },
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

  /* Portapapeles falso: anota qué texto y si se pidió dentro de la tarea del clic (Safari lo exige). */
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
          log.portapapeles.push({ texto: String(t), enClic: window.__enClic === true });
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

  window.__fake = { log: log, soltar: function () { if (soltar) { soltar(); } }, modo: modo, activas: function () { return activas; } };
})();
