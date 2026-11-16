// P: igual que t2 pero con perfil en disco (caché HTTP en disco, como un teléfono), 3 perfiles nuevos.
const C = require('./comun.cjs'); const fs = require('fs');
(async () => {
  await C.publicar('A'); const res = [];
  for (let i = 0; i < 3; i++) {
    const dir = C.W + '/perfiles/t2b-' + i; fs.rmSync(dir, { recursive: true, force: true });
    const ctx = await C.chromium.launchPersistentContext(dir, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] });
    const p = ctx.pages()[0] || await ctx.newPage(); const err = []; C.vigilar(p, 't2b', err);
    await C.log(true); const t0 = Date.now();
    await p.goto(C.BASE, { waitUntil: 'load', timeout: 120000 }); const tLoad = Date.now() - t0;
    const sw = await C.esperarSW(p, 120000); const tSW = Date.now() - t0; await C.dormir(1500);
    const L = await C.log();
    const porUrl = {}; L.forEach(e => { (porUrl[e.url] = porUrl[e.url] || []).push(e.status + (e.inm ? 'c' : '') + ':' + e.mode); });
    const dobles = Object.entries(porUrl).filter(([u, v]) => v.length > 1);
    res.push({ i, tLoad, tSW, pedidos: L.length, bytes_total: L.reduce((s, e) => s + e.bytes, 0), raiz: porUrl['/'], dobles_n: dobles.length, dobles_muestra: dobles.slice(0, 4), caches: await C.cachesInfo(p), consola: err });
    // segunda apertura (recarga normal): ¿qué baja?
    await C.log(true); await p.reload({ waitUntil: 'load' }); await C.dormir(1500);
    const L2 = await C.log(); res[res.length - 1].recarga = { pedidos: L2.length, bytes: L2.reduce((s, e) => s + e.bytes, 0), raiz: L2.filter(e => e.url === '/').map(e => e.status + (e.inm ? 'c' : '') + ':' + e.mode + ':sw=' + e.sw) };
    await ctx.close();
  }
  console.log(JSON.stringify({ corridas: res, mediana_tSW_ms: C.mediana(res.map(r => r.tSW)) }, null, 1));
})();
