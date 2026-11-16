// Memoria: montón de JS (CDP Performance.getMetrics, tras GC), nodos del DOM, oyentes, documentos (Memory.getDOMCounters), RSS del renderizador (/proc/<pid>/status),
// imágenes decodificadas (estimación: ancho natural × alto × 4 de cada <img> cargada). Un navegador nuevo por medición para que el RSS sea de una sola página.
// Uso: node memoria.cjs [reps=3]   (SOLO=vueltas: solo los escenarios cuyo nombre contiene eso)   -> resultados/memoria.json
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const REPS = +(process.argv[2] || 3);
const ESC = [ // [nombre, archivo, datos, ciclos de fuga]
  ['bienvenida (vacío)', 'index.html', 'vacio', 0], ['normal', 'index.html', 'normal', 0], ['pesado', 'index.html', 'pesado', 0], ['pesado + 20 vueltas', 'index.html', 'pesado', 20],
  ['bienvenida sin WEBP', 'index-sinwebp.html', 'vacio', 0], ['pesado sin WEBP', 'index-sinwebp.html', 'pesado', 0],
  ['bienvenida sin WEBP ni FLOTA', 'index-sinarte.html', 'vacio', 0], ['pesado sin WEBP ni FLOTA', 'index-sinarte.html', 'pesado', 0],
];
const IMG = () => { const im = [...document.images].filter(i => i.complete && i.naturalWidth); const all = [...document.querySelectorAll('*')];
  let bg = 0; for (const e of all) { const s = getComputedStyle(e).backgroundImage; if (s && s.includes('url(')) bg++; }
  return { srcTipos: [...new Set(im.map(i => i.src.slice(0, 15)))].join(' '), imgs: im.length, dataImgs: im.filter(i => i.src.startsWith('data:')).length, decodedMB: +(im.reduce((s, i) => s + i.naturalWidth * i.naturalHeight * 4, 0) / 1048576).toFixed(1),
    mayor: im.map(i => i.naturalWidth + '×' + i.naturalHeight).sort((a, b) => (+b.split('×')[0] * +b.split('×')[1]) - (+a.split('×')[0] * +a.split('×')[1])).slice(0, 3), cssBg: bg,
    webpChars: typeof WEBP === 'object' ? Object.values(WEBP).reduce((s, v) => s + (v.day || '').length + (v.night || '').length, 0) : null,
    flotaChars: window.__V8_FLOTA_ARTE ? Object.values(window.__V8_FLOTA_ARTE).reduce((s, v) => s + v.length, 0) : null };
};
async function sample(b, cdp, page) {
  await cdp.send('HeapProfiler.enable'); await cdp.send('HeapProfiler.collectGarbage'); await page.waitForTimeout(300); await cdp.send('HeapProfiler.collectGarbage');
  const m = await L.metrics(cdp), dc = await cdp.send('Memory.getDOMCounters'), rss = await L.rendererRSS(b), img = await page.evaluate(IMG), ren = rss.filter(x => x.type === 'renderer'), gpu = rss.filter(x => x.type === 'GPU');
  return { heapUsedMB: +(m.JSHeapUsedSize / 1048576).toFixed(1), heapTotalMB: +(m.JSHeapTotalSize / 1048576).toFixed(1), nodes: dc.nodes, listeners: dc.jsEventListeners, documents: dc.documents,
    layoutObjects: m.LayoutObjects, rssMB: ren.length ? Math.max(...ren.map(x => x.rssMB)) : null, renderers: ren.length, gpuMB: gpu.length ? gpu[0].rssMB : null, ...img };
}
async function vuelta(page) {
  for (const tb of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(350); }
  for (const [tb, sel] of [['progress', '#view [data-action=pays]'], ['progress', '#view [data-action=album]'], ['savings', '#view [data-action=bg-list][data-l=all]'], ['debts', '#view [data-action=whatif]'], ['debts', '#view [data-action=dhist]']]) {
    await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(250); const h = await page.$(sel); if (h) { await h.click(); await h.dispose(); await page.waitForTimeout(450); } // dispose: una manija de Playwright sin soltar retiene la vista vieja (falsa fuga, ver fuga3.cjs conManija)
    await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(250); }
}
(async () => {
  const out = { loadavg: [L.loadavg()], esc: {} };
  for (const [nom, file, set, ciclos] of ESC.filter(e => !process.env.SOLO || e[0].includes(process.env.SOLO))) {
    out.esc[nom] = [];
    for (let r = 0; r < REPS; r++) {
      const b = await L.launch(); const { page, cdp, ctx, errs } = await L.newPage(b);
      await L.seed(page, set); await L.openApp(page, file); await page.waitForTimeout(3000);
      const s0 = await sample(b, cdp, page); const serie = [s0];
      for (let c = 1; c <= ciclos; c++) { await vuelta(page); if (c % 5 === 0) serie.push({ vuelta: c, ...(await sample(b, cdp, page)) }); }
      out.esc[nom].push({ serie, errs });
      console.error(nom, r, JSON.stringify(serie[serie.length - 1]), L.loadavg());
      await ctx.close(); await b.close();
    }
  }
  fs.mkdirSync(path.join(L.DIR, 'resultados'), { recursive: true }); fs.writeFileSync(path.join(L.DIR, 'resultados', 'memoria.json'), JSON.stringify(out, null, 1));
  for (const [nom, R] of Object.entries(out.esc)) { const last = R.map(x => x.serie[x.serie.length - 1]), first = R.map(x => x.serie[0]);
    const f = k => { const v = last.map(x => x[k]).filter(x => typeof x === 'number'); return v.length ? JSON.stringify(L.stat(v)) : '—'; };
    console.log(nom, '| heap', f('heapUsedMB'), '| nodos', f('nodes'), '| oyentes', f('listeners'), '| RSS', f('rssMB'), '| GPU', f('gpuMB'), '| img', f('imgs'), '| decod MB', f('decodedMB'));
    if (R[0].serie.length > 1) R.forEach((x, i) => console.log('  serie', i, x.serie.map(s => `v${s.vuelta || 0}: heap ${s.heapUsedMB} nodos ${s.nodes} oyentes ${s.listeners} docs ${s.documents} RSS ${s.rssMB}`).join(' · ')));
  }
})();
