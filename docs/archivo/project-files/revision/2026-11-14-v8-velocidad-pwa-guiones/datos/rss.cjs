// ¿El RSS que sube con las vueltas es fuga o caché? 30 vueltas (como memoria.cjs, soltando manijas), RSS y montón cada 5;
// al final, aviso de presión de memoria «critical» (CDP Memory.simulatePressureNotification) y RSS otra vez. Uso: node rss.cjs [vueltas=30]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const NV = +(process.argv[2] || 30);
async function vuelta(page) {
  for (const tb of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(350); }
  for (const [tb, sel] of [['progress', '#view [data-action=pays]'], ['progress', '#view [data-action=album]'], ['savings', '#view [data-action=bg-list][data-l=all]'], ['debts', '#view [data-action=whatif]'], ['debts', '#view [data-action=dhist]']]) {
    await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(250); const h = await page.$(sel); if (h) { await h.click(); await h.dispose(); await page.waitForTimeout(450); }
    await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(250); }
}
(async () => {
  const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b); await cdp.send('HeapProfiler.enable');
  await L.seed(page, 'pesado'); await L.openApp(page); await page.waitForTimeout(2000);
  const m = async (k) => { await cdp.send('HeapProfiler.collectGarbage'); const r = (await L.rendererRSS(b)).find(x => x.type === 'renderer'); const met = await L.metrics(cdp); const d = await cdp.send('Memory.getDOMCounters');
    return { k, rssMB: r && r.rssMB, heapMB: +(met.JSHeapUsedSize / 1048576).toFixed(1), heapTotalMB: +(met.JSHeapTotalSize / 1048576).toFixed(1), nodes: d.nodes }; };
  const s = [await m('v0')];
  for (let i = 1; i <= NV; i++) { await vuelta(page); if (i % 5 === 0) { s.push(await m('v' + i)); console.error(JSON.stringify(s[s.length - 1])); } }
  await page.waitForTimeout(15000); s.push(await m('15 s quieto'));
  await cdp.send('Memory.simulatePressureNotification', { level: 'critical' }); await page.waitForTimeout(3000); s.push(await m('presión crítica'));
  console.log(JSON.stringify(s)); fs.writeFileSync(path.join(L.DIR, 'resultados', 'rss.json'), JSON.stringify({ loadavg: L.loadavg(), s }, null, 1));
  await ctx.close(); await b.close();
})();
