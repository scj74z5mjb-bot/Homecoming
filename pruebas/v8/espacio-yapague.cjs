// «Ya pagué»: espacio entre la tinta del título y el cuadrito de color, y entre el cuadrito y lo que sigue (Wil, 13 nov 03:30Z:
// «el cuadrito está pegando con el texto de arriba… siempre un pequeñito espacio»). Mínimo 8 px, 9 anchos, día y noche.
// Sale de espacio.js del hilo de diseño (tanda1/hojas-con-campos), contra la app armada. Uso (desde pruebas/): node v8/espacio-yapague.cjs (APP= otra versión)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const MIN = 8;
const ANCHOS = [[320, 568], [360, 780], [375, 667], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const mal = []; let n = 0;
  for (const [w, h] of ANCHOS) for (const th of ['light', 'dark']) {
    const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(th => { loadDemo('base'); S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.theme = th; save(true); applyTheme(); tab = 'today'; render(); }, th); await pg.waitForTimeout(600);
    await pg.click('#view [data-action=pay]'); await pg.waitForTimeout(1500);
    const m = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const h = s.querySelector('h3'); const f = s.querySelector('.cr-ficha') || s.querySelector('.yp-n'); const nn = s.querySelector('.yp-n');
      const hr = h.getBoundingClientRect(); const cs = getComputedStyle(h); const cv = document.createElement('canvas').getContext('2d'); cv.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; const tm = cv.measureText(h.textContent);
      const lh = parseFloat(cs.lineHeight); const baseline = hr.bottom - (lh - (tm.fontBoundingBoxAscent + tm.fontBoundingBoxDescent)) / 2 - tm.fontBoundingBoxDescent; const tintaAbajo = baseline + tm.actualBoundingBoxDescent;
      const fr = f.getBoundingClientRect(); const sig = nn.nextElementSibling || nn.parentElement.nextElementSibling; let e = sig, sr = sig.getBoundingClientRect(); while (sr.height === 0 && e.nextElementSibling) { e = e.nextElementSibling; sr = e.getBoundingClientRect(); }
      return { tinta: +(fr.top - tintaAbajo).toFixed(1), abajo: +(sr.top - fr.bottom).toFixed(1) }; });
    n++; if (m.tinta < MIN) mal.push(`${w} ${th}: título a ${m.tinta} px del cuadrito`); if (m.abajo < MIN) mal.push(`${w} ${th}: cuadrito a ${m.abajo} px de lo que sigue`);
    await ctx.close(); }
  await br.close(); console.log(`${n - new Set(mal.map(x => x.split(':')[0])).size} de ${n} bien`); mal.forEach(x => console.log('FALLA ' + x)); process.exit(mal.length ? 1 : 0); })();
