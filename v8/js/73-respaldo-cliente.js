/* Respaldo de un solo teléfono, lado del teléfono (spec 6v8.49 puntos 2 b, 2 c, 2 f y 2 g). El servidor ya los cumple (servidor/boveda.mjs).
   2 b · cada subida lleva un id al azar (w). Antes de mandarla, el teléfono guarda en SY.pend lo que sube (w, base y el plan). Si la respuesta
         no llega, la vuelta siguiente manda otra vez esa misma subida con el mismo w antes de leer: si ya había entrado, el servidor contesta
         la misma versión sin escribir y el teléfono sabe cuál es la copia común. Antes, un «Deshacer» hecho después de una subida sin
         respuesta se revertía solo (syn-02, hallazgo 8).
   2 c · el teléfono no acepta una versión más vieja que la última que vio (cri-04, hallazgo 10): un GET con ver menor que SY.ver cuenta
         como error y no se aplica.
   2 f · «Crear una clave nueva» borra la bóveda vieja de verdad (cri-07, hallazgo 11): antes de mandar el DELETE el teléfono guarda la
         bóveda vieja (vid y permiso, no la clave) en SY.del, y lo repite al empezar cada respaldo hasta que el servidor conteste 204 o 404.
   2 g · «Borrar todo» con el respaldo encendido, en este orden (Revisión 20 nov, tercer seguimiento): (1) espera la vuelta que esté en
         camino, 10 s como mucho; (2) cancela las vueltas programadas y guarda en el teléfono que el respaldo está apagado y que hay un
         «borrado pendiente»; (3) manda el POST que marca la copia para borrarse en 8 días, con la clave que tiene en memoria, 10 s como mucho;
         (4) borra el teléfono como siempre. Si la app se cierra entre (2) y (4), al abrir termina el (4) antes de mostrar nada.
         Traerla con la clave de rescate la sube otra vez tal cual (R1), y una vuelta cuyo GET contesta b la sube una vez aunque no haya
         cambios (H8, «El otro teléfono la salva solo»): las dos quitan la marca.
   Todo esto corre solo con el respaldo encendido (SW_RESPALDO); con el respaldo escondido no hay SY y nada cambia.
   window.__v8Resp49 = false deja la base como estaba (solo pruebas). */
(function () {
  if (window.__v8Resp49 === false || typeof syncNow !== 'function') return;
  const VID = /^\/v\/[0-9a-f]{32}$/;
  const wid = () => hex(rnd(16));
  let sellado = null;   // el último plan que se cerró para subir (lo pone seal; lo toma syncReq en el PUT que sigue)

  const seal0 = seal;
  seal = async function (key, obj, aad) { const p = await seal0.apply(this, arguments); sellado = { aad: aad, plan: SJ(obj) }; return p; };

  // 2 g · el aviso de «Borrar todo» con el respaldo encendido: la última frase pasa a sy_reset_note (aprobado por Wil 20 nov 08:00:04Z, «Sí, como está»)
  if (typeof I18N === 'object') {
    I18N.es.reset_confirm_sync = '¿Borrar todo? Tus datos se borran de este celular y volvés a la bienvenida. También se borra la copia cerrada del servidor dentro de 8 días. Mientras tanto la podés recuperar con tu clave de rescate.';
    I18N.en.reset_confirm_sync = 'Erase everything? Your data is removed from this phone and you go back to the welcome screen. The locked copy on the server is also deleted in 8 days. Until then you can get it back with your rescue key.';
  }

  // 2 f · la bóveda vieja que está borrando «Crear una clave nueva» (la pone syncConfirm; la toma el DELETE de abajo)
  let rotando = null;
  const conf0 = syncConfirm;
  syncConfirm = async function () {
    const p = syncPend, o = SY;
    if (p && p.old) { try { const K = await syncKeys(p.old); rotando = { vid: K.vid, tok: K.tok, del: o && Array.isArray(o.del) ? o.del : [] }; } catch (e) {} }
    try { return await conf0.apply(this, arguments); } finally { rotando = null; }
  };
  const borrar = (sy, vid) => { if (sy && Array.isArray(sy.del)) { sy.del = sy.del.filter(x => x.vid !== vid); if (!sy.del.length) delete sy.del; syncSave(); } };

  let vioB = null, borrando = false;
  const req0 = syncReq;
  syncReq = async function (m, path, body, tok) {
    const sy = SY, esV = VID.test(path || '');
    if (m === 'DELETE' && esV && rotando && path.slice(3) === rotando.vid && sy) {   // 2 f
      const q = rotando; rotando = null;
      sy.del = q.del.filter(x => x.vid !== q.vid).concat([{ vid: q.vid, tok: q.tok }]); syncSave();
      const r = await req0.apply(this, arguments);
      if (r.s === 204 || r.s === 404) borrar(sy, q.vid);
      return r;
    }
    if (m === 'PUT' && esV && body && typeof body.ct === 'string') {
      body = Object.assign({}, body);
      if (!body.w) body.w = wid();
      if (sy && sellado && sellado.aad === path.slice(3)) { sy.pend = { w: body.w, base: body.base == null ? null : body.base, plan: sellado.plan }; syncSave(); }
      sellado = null;
      const r = await req0.call(this, m, path, body, tok);
      if (r.s === 200 && vioB === sy) vioB = null;   // un PUT que entró escribe la copia sin b
      if (sy && sy.pend && sy.pend.w === body.w && r.s < 500) { sy.pend = null; syncSave(); }   // 200: entró; 409/404/401: no entró. 5xx o sin respuesta: queda para repetir
      return r;
    }
    const r = await req0.apply(this, arguments);
    if (m === 'GET' && esV && sy && r.s === 200 && r.d && sy.ver != null && !(Number(r.d.ver) >= sy.ver)) return { s: 0, d: null };   // 2 c
    if (m === 'GET' && esV && sy && r.s === 200 && r.d) vioB = r.d.b ? sy : (vioB === sy ? null : vioB);   // 2 g (H8): esta vuelta vio la marca
    return r;
  };

  // 2 b · antes de la vuelta normal, la subida que quedó sin respuesta se manda otra vez con el mismo w.
  const now0 = syncNow;
  syncNow = async function () {
    if (borrando) return;   // 2 g: mientras «Borrar todo» espera, no empieza otra vuelta
    const sy = SY;
    if (sy && Array.isArray(sy.del) && /^https?:/.test(API)) for (const x of sy.del.slice()) {   // 2 f · otra vez el borrado de la bóveda vieja
      try { const r = await req0('DELETE', '/v/' + x.vid, null, x.tok); if (r.s === 204 || r.s === 404) borrar(sy, x.vid); } catch (e) {}
      if (SY !== sy) return;
    }
    if (sy && sy.pend && !syncBusy && /^https?:/.test(API) && !hasBadCopy()) {
      syncBusy = true;
      try {
        const K = await syncKeys(sy.r), q = sy.pend, plan = JSON.parse(q.plan);
        const p = await req0('PUT', '/v/' + K.vid, Object.assign({ base: q.base, w: q.w }, await seal0(K.key, plan, K.vid)), K.tok);
        if (SY === sy && sy.pend === q) {
          if (p.s === 200 && p.d && Number(p.d.ver) >= 1) { sy.ver = Number(p.d.ver); sy.base = q.plan; sy.pend = null; }
          else if (p.s < 500) sy.pend = null;   // no entró: la vuelta normal junta lo de aquí con lo del servidor
        }
      } catch (e) {}
      finally { syncBusy = false; syncSave(); }
      if (SY === sy && sy.pend) { syncMsg = navigator.onLine === false ? 'off' : 'err'; syncShow(); syncSoon(30000); return; }
      if (SY !== sy) return;
    }
    const r = await now0.apply(this, arguments);
    if (vioB === sy && SY === sy && !borrando) await subirIgual(sy);   // 2 g (H8)
    return r;
  };

  // 2 g · sube la copia tal cual (lo último juntado), con un w nuevo: quita la marca b. Si no sale, la vuelta siguiente lo intenta otra vez.
  async function subirIgual(sy) {
    const t0 = Date.now(); while (syncBusy && Date.now() - t0 < 10000) await new Promise(r => setTimeout(r, 50));
    // Revisión 23 nov (A): con una subida pendiente no sube la copia; si no, su PUT pisa sy.pend y el 409 lo borra (vuelve syn-02 y el saldo
    // cuenta un pago dos veces). La vuelta siguiente manda primero la pendiente. Con una copia dañada (6cc.2.3) no sube nada.
    if (SY !== sy || syncBusy || borrando || sy.ver == null || !sy.base || sy.pend || hasBadCopy()) return;
    syncBusy = true;
    try {
      const K = await syncKeys(sy.r), plan = JSON.parse(sy.base);
      const p = await syncReq('PUT', '/v/' + K.vid, Object.assign({ base: sy.ver }, await seal(K.key, plan, K.vid)), K.tok);
      if (SY === sy && p.s === 200 && p.d && Number(p.d.ver) >= 1) { sy.ver = Number(p.d.ver); sy.at = Date.now(); if (vioB === sy) vioB = null; }
    } catch (e) {}
    finally { syncBusy = false; syncSave(); }
  }

  // 2 g (R1) · después de traer la copia con la clave de rescate, se sube una vez aunque no haya cambios.
  const join0 = syncJoin;
  syncJoin = async function () {
    const antes = SY, r = await join0.apply(this, arguments);
    if (SY && SY !== antes && !borrando) await subirIgual(SY);
    return r;
  };

  // 2 g · «Borrar todo»: los pasos 1 a 3 corren entre el «Borrar» de la confirmación y el borrado de la base (paso 4).
  const MARCA = KEY + '.borrar';
  const tope = (p, ms) => Promise.race([p, new Promise(r => setTimeout(r, ms))]);
  async function marcar() {
    const sy = SY; if (!sy) return;
    borrando = true;
    const t0 = Date.now(); while (syncBusy && Date.now() - t0 < 10000) await new Promise(r => setTimeout(r, 50));   // (1)
    clearTimeout(syncT); syncAgain = false; SY = null; SYK = null; syncPend = null; syncSave();                       // (2)
    try { localStorage.setItem(MARCA, '1'); } catch (e) {}
    if (!/^https?:/.test(API)) return;
    try {                                                                                                              // (3)
      const K = await syncKeys(sy.r), c = typeof AbortController === 'function' ? new AbortController() : null;
      await tope(fetch(API + '/v/' + K.vid, { method: 'POST', cache: 'no-store', headers: { authorization: 'Bearer ' + K.tok }, signal: c ? c.signal : undefined }).catch(() => {}), 10000);
      if (c) c.abort();
    } catch (e) {}
  }
  let siSolo = false;
  const ask0 = ask;
  ask = function (msg) {
    if (siSolo) { siSolo = false; return Promise.resolve(true); }
    const pr = ask0.apply(this, arguments);
    if (!SY || msg !== t('reset_confirm_sync')) return pr;
    return pr.then(async y => { if (y && SY) await marcar(); if (y) setTimeout(() => { try { localStorage.removeItem(MARCA); } catch (e) {} borrando = false; }, 0); return y; });
  };
  // Se cerró entre (2) y (4): termina el borrado ahora, con el mismo «Borrar todo» de la base, sin preguntar otra vez.
  let pendiente = false; try { pendiente = localStorage.getItem(MARCA) === '1'; } catch (e) {}
  if (pendiente) {
    const b = document.createElement('button'); b.dataset.action = 'reset'; b.hidden = true; document.body.appendChild(b);
    siSolo = true; b.click(); b.remove();
    setTimeout(() => { try { localStorage.removeItem(MARCA); } catch (e) {} siSolo = false; }, 0);
  }
})();
