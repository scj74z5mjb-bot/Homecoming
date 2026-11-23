/* Respaldo de un solo teléfono, lado del teléfono (spec 6v8.49 puntos 2 b y 2 c). El servidor ya los cumple (servidor/boveda.mjs).
   2 b · cada subida lleva un id al azar (w). Antes de mandarla, el teléfono guarda en SY.pend lo que sube (w, base y el plan). Si la respuesta
         no llega, la vuelta siguiente manda otra vez esa misma subida con el mismo w antes de leer: si ya había entrado, el servidor contesta
         la misma versión sin escribir y el teléfono sabe cuál es la copia común. Antes, un «Deshacer» hecho después de una subida sin
         respuesta se revertía solo (syn-02, hallazgo 8).
   2 c · el teléfono no acepta una versión más vieja que la última que vio (cri-04, hallazgo 10): un GET con ver menor que SY.ver cuenta
         como error y no se aplica.
   Todo esto corre solo con el respaldo encendido (SW_RESPALDO); con el respaldo escondido no hay SY y nada cambia.
   window.__v8Resp49 = false deja la base como estaba (solo pruebas). */
(function () {
  if (window.__v8Resp49 === false || typeof syncNow !== 'function') return;
  const VID = /^\/v\/[0-9a-f]{32}$/;
  const wid = () => hex(rnd(16));
  let sellado = null;   // el último plan que se cerró para subir (lo pone seal; lo toma syncReq en el PUT que sigue)

  const seal0 = seal;
  seal = async function (key, obj, aad) { const p = await seal0.apply(this, arguments); sellado = { aad: aad, plan: SJ(obj) }; return p; };

  const req0 = syncReq;
  syncReq = async function (m, path, body, tok) {
    const sy = SY, esV = VID.test(path || '');
    if (m === 'PUT' && esV && body && typeof body.ct === 'string') {
      body = Object.assign({}, body);
      if (!body.w) body.w = wid();
      if (sy && sellado && sellado.aad === path.slice(3)) { sy.pend = { w: body.w, base: body.base == null ? null : body.base, plan: sellado.plan }; syncSave(); }
      sellado = null;
      const r = await req0.call(this, m, path, body, tok);
      if (sy && sy.pend && sy.pend.w === body.w && r.s < 500) { sy.pend = null; syncSave(); }   // 200: entró; 409/404/401: no entró. 5xx o sin respuesta: queda para repetir
      return r;
    }
    const r = await req0.apply(this, arguments);
    if (m === 'GET' && esV && sy && r.s === 200 && r.d && sy.ver != null && !(Number(r.d.ver) >= sy.ver)) return { s: 0, d: null };   // 2 c
    return r;
  };

  // 2 b · antes de la vuelta normal, la subida que quedó sin respuesta se manda otra vez con el mismo w.
  const now0 = syncNow;
  syncNow = async function () {
    const sy = SY;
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
    return now0.apply(this, arguments);
  };
})();
