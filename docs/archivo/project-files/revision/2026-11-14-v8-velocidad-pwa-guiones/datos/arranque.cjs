// Cuánto del arranque es el arte en base64: index.html vs index-sinwebp.html (WEBP={}) vs index-sinarte.html (WEBP={} y __V8_FLOTA_ARTE={}), copias locales.
// Uso: node arranque.cjs [reps=5] [cpu=4]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const REPS = +(process.argv[2] || 5), CPU = +(process.argv[3] || 4);
(async () => {
  const b = await L.launch(); const out = { cpu: CPU, loadavg: [L.loadavg()], r: {} };
  for (const file of ['index.html', 'index-sinwebp.html', 'index-sinarte.html']) for (const set of ['vacio', 'pesado']) {
    const k = file + ' · ' + set, R = out.r[k] = [];
    for (let i = 0; i < REPS; i++) {
      const { page, cdp, ctx } = await L.newPage(b); await L.seed(page, set); await cdp.send('Emulation.setCPUThrottlingRate', { rate: CPU });
      const st = await L.openApp(page, file); await page.waitForTimeout(1500 * CPU);
      const lt = await page.evaluate(() => __lt.map(e => e.d)); R.push({ listo: set === 'vacio' ? st.onb : st.hoyPaint, dcl: st.dcl, lt: lt.reduce((a, x) => a + x, 0), ltMax: Math.max(0, ...lt) });
      await ctx.close();
    }
    out.loadavg.push(L.loadavg());
    console.log(k, '| listo', JSON.stringify(L.stat(R.map(x => x.listo))), '| DCL', JSON.stringify(L.stat(R.map(x => x.dcl))), '| tareas largas', JSON.stringify(L.stat(R.map(x => x.lt))), '| mayor', JSON.stringify(L.stat(R.map(x => x.ltMax))));
  }
  fs.writeFileSync(path.join(L.DIR, 'resultados', `arranque-${CPU}x.json`), JSON.stringify(out, null, 1)); console.log('loadavg', out.loadavg.join(' / '));
  await b.close();
})();
