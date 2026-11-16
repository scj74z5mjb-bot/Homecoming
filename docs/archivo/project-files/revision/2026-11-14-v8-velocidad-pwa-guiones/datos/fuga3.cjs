// La misma vuelta de memoria.cjs, 5 veces, con una variante para ver qué hace que los nodos se queden.
// Uso: node fuga3.cjs <variante>   base (suelta la manija de Playwright después de cada toque) · conManija (no la suelta: así medía memoria.cjs la primera vez) · sinVT · quieto
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const V = process.argv[2] || 'base';
async function vuelta(page) {
  for (const tb of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(350); }
  for (const [tb, sel] of [['progress', '#view [data-action=pays]'], ['progress', '#view [data-action=album]'], ['savings', '#view [data-action=bg-list][data-l=all]'], ['debts', '#view [data-action=whatif]'], ['debts', '#view [data-action=dhist]']]) {
    await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(250); const h = await page.$(sel); if (h) { await h.click(); if (V !== 'conManija') await h.dispose(); await page.waitForTimeout(450); }
    await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(250); }
}
(async () => {
  const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b); await cdp.send('HeapProfiler.enable');
  if (V === 'quieto') await page.emulateMedia({ reducedMotion: 'reduce' });
  if (V === 'sinVT') await page.addInitScript(() => { try { delete Document.prototype.startViewTransition; } catch (e) {} });
  await L.seed(page, 'pesado'); await L.openApp(page); await page.waitForTimeout(2000);
  const c = async () => { await cdp.send('HeapProfiler.collectGarbage'); return (await cdp.send('Memory.getDOMCounters')).nodes; };
  const s = [await c()]; for (let i = 0; i < 5; i++) { await vuelta(page); s.push(await c()); }
  const vt = await page.evaluate(() => typeof document.startViewTransition);
  console.log(V, 'startViewTransition:', vt, 'nodos por vuelta:', s.join(' → ')); fs.writeFileSync(path.join(L.DIR, 'resultados', 'fuga3-' + V + '.json'), JSON.stringify({ V, s }));
  await ctx.close(); await b.close();
})();
