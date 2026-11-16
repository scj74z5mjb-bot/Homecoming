// P: costo de instalar el SW. ¿fetch('./') vuelve a bajar los 13 MB o recibe 304? ¿Qué guarda?
const C = require('./comun.cjs');
(async () => {
  await C.publicar('A');
  const b = await C.lanzar(); const res = [];
  for (let i = 0; i < 3; i++) {
    const ctx = await C.contexto(b); const p = await ctx.newPage(); const err = []; C.vigilar(p, 't2', err);
    await C.log(true);
    const t0 = Date.now();
    await p.goto(C.BASE, { waitUntil: 'load', timeout: 120000 });
    const tLoad = Date.now() - t0;
    const sw = await C.esperarSW(p, 120000);
    const tSW = Date.now() - t0;
    await C.dormir(1500);
    const L = await C.log();
    const raiz = L.filter(e => e.url === '/' || e.url === '/index.html');
    const total = L.reduce((s, e) => s + e.bytes, 0);
    const ci = await C.cachesInfo(p);
    res.push({ i, tLoad, tSW, sw, pedidos: L.length, bytes_total: total, pedidos_raiz: raiz.map(e => ({ url: e.url, status: e.status, bytes: e.bytes, condicional: e.inm, sw: e.sw, modo: e.mode })), caches: ci, consola: err });
    await ctx.close();
  }
  console.log(JSON.stringify({ corridas: res, mediana_tSW_ms: C.mediana(res.map(r => r.tSW)), mediana_tLoad_ms: C.mediana(res.map(r => r.tLoad)) }, null, 1));
  await b.close();
})();
