// Aisla la fuga de nodos: abre y cierra UNA hoja (o cambia UNA pestaña) 10 veces y mira nodos/oyentes tras GC (Memory.getDOMCounters).
// Uso: node fuga.cjs [set=pesado] [veces=10] [ida=0]  (ida=1: antes de cada apertura va a otra pestaña y vuelve, como en memoria.cjs)
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const SET = process.argv[2] || 'pesado', N = +(process.argv[3] || 10), IDA = process.argv[4] === '1';
const CASOS = [
  ['pestañas (4 cambios)', null, null],
  ['Historial de pagos', 'progress', '#view [data-action=pays]'],
  ['Tus logros', 'progress', '#view [data-action=album]'],
  ['Lo que anotaste', 'savings', '#view [data-action=bg-list][data-l=all]'],
  ['¿Y si pago más?', 'debts', '#view [data-action=whatif]'],
  ['historial de una deuda', 'debts', '#view [data-action=dhist]'],
  ['Anotar (barra)', 'today', '[data-lg-anotar]'],
];
const cnt = async (cdp, page) => { await cdp.send('HeapProfiler.collectGarbage'); await page.waitForTimeout(200); await cdp.send('HeapProfiler.collectGarbage'); const d = await cdp.send('Memory.getDOMCounters'); const live = await page.evaluate(() => document.getElementsByTagName('*').length); return { nodes: d.nodes, listeners: d.jsEventListeners, enDocumento: live }; };
(async () => {
  const out = { set: SET, N, loadavg: L.loadavg(), casos: {} };
  for (const [nom, tb, sel] of CASOS) {
    const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b); await cdp.send('HeapProfiler.enable');
    await L.seed(page, SET); await L.openApp(page); await page.waitForTimeout(2000);
    if (tb) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(500); }
    const a = await cnt(cdp, page);
    for (let i = 0; i < N; i++) {
      if (!tb) { for (const t of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${t}]`); await page.waitForTimeout(300); } continue; }
      if (IDA) { await page.click(`nav .tab[data-tab=${tb === 'today' ? 'debts' : 'today'}]`); await page.waitForTimeout(300); await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(300); }
      const h = await page.$(sel); if (!h) break; await h.click(); await page.waitForTimeout(450); await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(300);
    }
    const z = await cnt(cdp, page);
    out.casos[nom] = { antes: a, despues: z, nodosPorVez: +((z.nodes - a.nodes) / N).toFixed(0), oyentesPorVez: +((z.listeners - a.listeners) / N).toFixed(1) };
    console.log(nom, JSON.stringify(out.casos[nom]));
    await ctx.close(); await b.close();
  }
  fs.writeFileSync(path.join(L.DIR, 'resultados', `fuga-${SET}${IDA ? '-ida' : ''}.json`), JSON.stringify(out, null, 1));
})();
