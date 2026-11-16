// Perfil de CPU (CDP Profiler) con un conjunto de datos: arranque y recorrido (4 pestañas + hojas pesadas). Atribuye tiempo propio e incluido por función, con línea de app/index.html
// y, para la capa v8, el archivo v8/js/NN-x.js:línea. Uso: node perfil.cjs [set=pesado] [cpu=4] [vueltas=3]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const SET = process.argv[2] || 'pesado', CPU = +(process.argv[3] || 4), VUELTAS = +(process.argv[4] || 3);
const SRC = fs.readFileSync(path.join(L.DIR, 'app', 'index.html'), 'utf8').split('\n');
const HDR = []; SRC.forEach((l, i) => { const m = /^\/\* v8 · (v8\/js\/[^ ]+) \*\/$/.exec(l); if (m) HDR.push([i + 1, m[1]]); });
const V8END = SRC.findIndex(l => l.startsWith('/*v8:js:fin*/')) + 1;
const where = (url, line0) => { const ln = line0 + 1; if (!/index\.html/.test(url)) return (url || '(nativo)') + ':' + ln;
  if (ln > HDR[0][0] && ln < V8END) { let h = HDR[0]; for (const x of HDR) if (x[0] <= ln) h = x; return `${h[1]}:${ln - h[0]} (index.html:${ln})`; }
  return 'app/index.html:' + ln; };
function agg(prof) {
  const byId = new Map(prof.nodes.map(n => [n.id, n])), parent = new Map(); prof.nodes.forEach(n => (n.children || []).forEach(c => parent.set(c, n.id)));
  const key = n => { const f = n.callFrame; return (f.functionName || '(anónima)') + ' @ ' + where(f.url, f.lineNumber); };
  const self = new Map(), incl = new Map(); let total = 0;
  prof.samples.forEach((s, i) => { const d = (prof.timeDeltas[i + 1] !== undefined ? prof.timeDeltas[i + 1] : 0) / 1000; total += d; let n = byId.get(s);
    self.set(key(n), (self.get(key(n)) || 0) + d); const seen = new Set(); for (let id = s; id != null; id = parent.get(id)) { const k = key(byId.get(id)); if (seen.has(k)) continue; seen.add(k); incl.set(k, (incl.get(k) || 0) + d); } });
  const top = (m, n) => [...m.entries()].filter(([k]) => !/^\((idle|program|root)\)/.test(k)).sort((a, b) => b[1] - a[1]).slice(0, n).map(([k, v]) => ({ f: k, ms: +v.toFixed(1), pct: +(v / total * 100).toFixed(1) }));
  const idle = self.get([...self.keys()].find(k => k.startsWith('(idle)')) || '') || 0;
  return { totalMs: +total.toFixed(0), idleMs: +idle.toFixed(0), gcMs: +(self.get([...self.keys()].find(k => k.startsWith('(garbage collector)')) || '') || 0).toFixed(0), self: top(self, 30), incl: top(incl, 40) };
}
(async () => {
  const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b);
  await L.seed(page, SET); await cdp.send('Emulation.setCPUThrottlingRate', { rate: CPU });
  await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 200 });
  await cdp.send('Profiler.start'); await L.openApp(page); await page.waitForTimeout(3000);
  const p1 = (await cdp.send('Profiler.stop')).profile;
  await cdp.send('Profiler.start');
  for (let v = 0; v < VUELTAS; v++) {
    for (const tb of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(600); }
    for (const [tb, sel] of [['progress', '#view [data-action=pays]'], ['progress', '#view [data-action=album]'], ['savings', '#view [data-action=bg-list][data-l=all]'], ['debts', '#view [data-action=whatif]']]) {
      await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(500); const h = await page.$(sel); if (h) { await h.click(); await page.waitForTimeout(800); }
      await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(300); }
  }
  const p2 = (await cdp.send('Profiler.stop')).profile;
  const res = { set: SET, cpu: CPU, vueltas: VUELTAS, loadavg: L.loadavg(), arranque: agg(p1), recorrido: agg(p2) };
  fs.mkdirSync(path.join(L.DIR, 'resultados'), { recursive: true });
  fs.writeFileSync(path.join(L.DIR, 'resultados', `perfil-${SET}-${CPU}x.json`), JSON.stringify(res, null, 1));
  fs.writeFileSync(path.join(L.DIR, 'resultados', `perfil-${SET}-${CPU}x-recorrido.cpuprofile`), JSON.stringify(p2));
  for (const k of ['arranque', 'recorrido']) { const r = res[k]; console.log(`\n== ${k}: total ${r.totalMs} ms, inactivo ${r.idleMs} ms, GC ${r.gcMs} ms`);
    console.log('-- propio'); r.self.slice(0, 22).forEach(x => console.log(x.ms.toFixed(1).padStart(8), (x.pct + '%').padStart(6), x.f));
    console.log('-- incluido'); r.incl.slice(0, 30).forEach(x => console.log(x.ms.toFixed(1).padStart(8), (x.pct + '%').padStart(6), x.f)); }
  await ctx.close(); await b.close();
})();
