// Revisión de entrega, punto 6 (después): el resplandor de la bienvenida y de Armá tu plan no cambia de alto al abrir una hoja
// con la página deslizada. El candado de las hojas fija el body con top:−Y y scrollY vale 0; medir con scrollY encogía el
// resplandor Y px (a 320, deslizado 90 px: de 196 a 106) y el título quedaba blanco sobre crema detrás del oscurecido.
// La bienvenida usa el mismo arreglo, pero ahí la página no se desliza (se desliza la sección), así que no hay caso que medir.
// Desde el 1 dic (K233) mide en el paso 1 de Armá tu plan: el paso 0 se acortó y la página ya no se deslizaba («el caso no prueba nada»).
// Uso (desde pruebas/): node v8/brillo-candado.cjs   (APP=ruta). Sale con 1 si algo falla.
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const SALIDA = "typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')";
const glow = pg => pg.evaluate(() => parseFloat(document.documentElement.style.getPropertyValue('--cr-glow-h')));
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  for (const [W, H] of [[320, 568], [390, 664]]) for (const th of ['light', 'dark']) for (const donde of ['arma']) {
    casos++; const k = `${donde} ${W}×${H} ${th}`;
    const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function');
    if (donde === 'arma') { await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await pg.reload(); await pg.waitForFunction(() => typeof wizOpen === 'function'); }
    await pg.evaluate(th => { S.theme = th; applyTheme(); render(); }, th);
    if (donde === 'bienvenida') { await pg.click('#view [data-action=onb-next]'); await pg.waitForFunction(SALIDA); await pg.evaluate(() => { onbStep = 4; render(); }); } // la pregunta de lo que te llega (con el día de pago): la más larga
    else { await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(500); await pg.click('.wiz [data-action=wiz-next]'); } // K233 (1 dic): el paso 0 ya no se desliza a 320 ni a 390×664 (366 px de alto); el paso 1, con «Siguiente», sí
    await pg.waitForTimeout(500);
    const alto = await pg.evaluate(() => document.scrollingElement.scrollHeight - innerHeight);
    const Y = Math.min(90, alto); await pg.evaluate(y => scrollTo(0, y), Y); await pg.waitForTimeout(300);
    const antes = await glow(pg);
    await pg.evaluate(() => openSheet('<h2>x</h2><p>prueba</p>')); await pg.waitForTimeout(600);
    const cand = await pg.evaluate(() => ({ top: document.body.style.top, sy: scrollY }));
    const durante = await glow(pg);
    if (!(antes > 0)) fallas.push(`${k}: sin resplandor medido (${antes})`);
    else if (Y < 20) fallas.push(`${k}: la página no se desliza (${alto} px), el caso no prueba nada`);
    else if (Math.abs(durante - antes) > 1) fallas.push(`${k}: el resplandor pasa de ${antes} a ${durante} px con la hoja abierta (deslizado ${Y}, body top ${cand.top}, scrollY ${cand.sy})`);
    await ctx.close(); }
  await br.close(); console.log(`${casos} casos · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
