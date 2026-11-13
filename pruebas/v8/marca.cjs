// Marca de la barra en la bienvenida (el nombre y las 4 preguntas; la casa queda fuera hasta que Wilmer diga qué cambia):
// distancia entre la marca y el área de toque del botón del tema. Regla del hilo de diseño (13 nov 02:06Z y 02:09Z):
//   español: 8 px o más en los 9 anchos; inglés (el botón dice «Español»): 8 px o más desde 340 px y nunca encimado (> 0) bajo 340.
// También: nada más ancho que la pantalla y el botón del idioma con zona de toque de 44 × 44 o más.
// Uso (desde pruebas/): node v8/marca.cjs   (APP=ruta/index.html para otra versión; sale con 1 si algo falla)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ANCHOS = [[320, 568], [340, 640], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let n = 0;
  for (const [w, h] of ANCHOS) for (const th of ['light', 'dark']) {
    const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block' }); const pg = await ctx.newPage();
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(800);
    for (const lang of ['es', 'en']) for (let paso = 1; paso <= 5; paso++) {
      const r = await pg.evaluate(([p, l, th]) => { S.theme = th; applyTheme(); S.lang = l; onbStep = p; render();
        const b = document.querySelector('.brand').getBoundingClientRect(), t = document.querySelector('header [data-action=theme]').getBoundingClientRect(), pl = document.getElementById('langPill').getBoundingClientRect();
        return { gap: t.left - b.right, pill: [pl.width, pl.height], ancho: document.documentElement.scrollWidth <= innerWidth, onb: document.body.classList.contains('onb-first') && !document.body.classList.contains('onb-barrio') }; }, [paso, lang, th]);
      n++; const min = lang === 'es' || w >= 340 ? 8 : 0.001; const k = `${w} ${th} ${lang} paso ${paso}`;
      if (!r.onb) fallas.push(`${k}: no está en la bienvenida`);
      if (r.gap < min) fallas.push(`${k}: marca a ${r.gap.toFixed(1)} px del tema (mínimo ${lang === 'es' || w >= 340 ? 8 : 'más de 0'})`);
      if (r.pill[0] < 44 || r.pill[1] < 44) fallas.push(`${k}: botón del idioma ${r.pill.map(Math.round).join(' × ')}`);
      if (!r.ancho) fallas.push(`${k}: la página es más ancha que la pantalla`);
    }
    await ctx.close(); }
  await br.close();
  console.log(`${n - new Set(fallas.map(f => f.split(':')[0])).size} de ${n} pantallas bien`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0); })();
