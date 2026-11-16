// ¿La «fuga» de nodos sobrevive a una recolección completa? 10× (ir a Hoy, volver a Progreso, abrir Historial de pagos, cerrar);
// cuenta nodos (Memory.getDOMCounters) tras HeapProfiler.collectGarbage, después de una foto del montón (que fuerza GC completo de V8+Blink),
// y después de esperar 10 s más. Uso: node fuga2.cjs [espera tras cerrar, ms=400]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b); await cdp.send('HeapProfiler.enable');
  await L.seed(page, 'pesado'); await L.openApp(page); await page.waitForTimeout(2000);
  const c = async () => { await cdp.send('HeapProfiler.collectGarbage'); const d = await cdp.send('Memory.getDOMCounters'); return d.nodes; };
  const ESP = +(process.argv[2] || 400); const out = { esperaTrasCerrar: ESP, inicio: await c() };
  for (let i = 0; i < 10; i++) { await page.click('nav .tab[data-tab=today]'); await page.waitForTimeout(300); await page.click('nav .tab[data-tab=progress]'); await page.waitForTimeout(300);
    await page.click('#view [data-action=pays]'); await page.waitForTimeout(450); await page.evaluate(() => closeSheet(true)); await page.waitForTimeout(ESP); }
  out.trasGC = await c(); out.copias = await page.evaluate(() => [...document.querySelectorAll('.scr-copy')].map(h => h.dataset.w + ':' + h.shadowRoot.querySelectorAll('*').length + ' nodos, ' + (h.isConnected ? 'conectada' : 'suelta')));
  await cdp.send('Memory.forciblyPurgeJavaScriptMemory').catch(() => {}); out.trasPurga = await c();
  let n = 0; cdp.on('HeapProfiler.addHeapSnapshotChunk', e => { n += e.chunk.length; }); await cdp.send('HeapProfiler.takeHeapSnapshot', { reportProgress: false });
  out.trasFoto = (await cdp.send('Memory.getDOMCounters')).nodes; await page.waitForTimeout(10000); out.tras10s = await c();
  console.log(JSON.stringify(out)); fs.writeFileSync(path.join(L.DIR, 'resultados', 'fuga2-' + ESP + '.json'), JSON.stringify(out, null, 1));
  await ctx.close(); await b.close();
})();
