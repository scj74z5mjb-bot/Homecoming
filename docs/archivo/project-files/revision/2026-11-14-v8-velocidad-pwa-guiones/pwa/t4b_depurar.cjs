// Depura t4: qué pedidos llegan al servidor en el caso «baja lento», y si el HTML nuevo llega en la recarga.
const C = require('./comun.cjs');
(async () => {
  await C.publicar('A'); const b = await C.lanzar(); const ctx = await C.contexto(b); const p = await ctx.newPage();
  await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); await p.click('[data-action=onb-demo]'); await C.dormir(800);
  await C.log(true); await C.ctl('rate=150000'); const t0 = Date.now();
  p.reload({ waitUntil: 'commit' }).catch(() => {});
  let r = 'dibujó'; try { await p.waitForFunction(() => { const v = document.getElementById('view'); return v && v.innerText.length > 50 && typeof S !== 'undefined'; }, null, { timeout: 25000, polling: 100 }); } catch (e) { r = 'no dibujó'; }
  console.log(r, Date.now() - t0, 'url', p.url(), JSON.stringify((await C.log()).map(e => [e.url, e.status, e.inm, e.mode, e.bytes])));
  await C.ctl('rate=0'); await b.close();
})();
