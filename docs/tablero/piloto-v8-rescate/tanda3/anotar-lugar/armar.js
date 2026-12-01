// «Dónde vive Anotar» · capturas en capturas/<version>-<pantalla>-<ancho>-<dia|noche>[-en].png (pantallas con el alto completo de la página).
//  · las tres versiones: hoy, deudas, tu-plata, progreso y la hoja «¿Qué querés anotar?» (abierta con un toque real), a 440, 390 y 320, día y noche (estado normal)
//  · la hoja con los dos juegos de nombres a 440 y 320: barra-hoja-nombres-hoy-… y barra-hoja-nombres-propuestos-…
//  · Hoy con la alternativa de fila: barra-hoy-fila-…   · el estado vacío a 440: <version>-vacio-<pantalla>-440-…
//  · la barra en inglés (solo la medida de la barra): barra-hoy-320-dia-en.png, barra-hoy-440-dia-en.png
// Sale con 1 si hay errores de consola. Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/armar.js   (SOLO=390 un ancho)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const O = path.join(__dirname, 'capturas'); fs.mkdirSync(O, { recursive: true }); const SOLO = process.env.SOLO; const err = []; let n = 0;
const TN = th => th === 'light' ? 'dia' : 'noche';
async function hoja(pg, v, nombre) { await C.pestana(pg, 'today'); await C.abrirHoja(pg, v); await pg.screenshot({ path: path.join(O, nombre) }); n++; await pg.evaluate(() => { let i = 0; while (sheetOpen() && i++ < 4) closeSheet(true); }); await pg.waitForTimeout(500); }
// alto completo: la ventana se estira al alto de la página (con fullPage la barra fija quedaba a media página y el resplandor cortado), y vuelve
async function entera(pg, archivo) { const vp = pg.viewportSize(); const H = await pg.evaluate(() => document.documentElement.scrollHeight);
  if (H > vp.height) { await pg.setViewportSize({ width: vp.width, height: Math.min(H, 8000) }); await pg.evaluate(() => dispatchEvent(new Event('resize'))); await pg.waitForTimeout(500);
    const H2 = await pg.evaluate(() => document.documentElement.scrollHeight); if (H2 > Math.min(H, 8000)) { await pg.setViewportSize({ width: vp.width, height: Math.min(H2, 8000) }); await pg.waitForTimeout(400); } }
  await pg.screenshot({ path: path.join(O, archivo) }); n++; await pg.setViewportSize(vp); await pg.waitForTimeout(300); }
async function pantallas(pg, pre, suf, tabs) { for (const tb of tabs || C.PESTANAS) { await C.pestana(pg, tb); await entera(pg, `${pre}-${C.PNOM[tb]}-${suf}.png`); } }
(async () => { const br = await chromium.launch();
  const ANCHOS = [[440, 956], [390, 844], [320, 568]].filter(([w]) => !SOLO || String(w) === SOLO);
  for (const v of C.VERSIONES) for (const th of ['light', 'dark']) for (const [w, h] of ANCHOS) {
    const [ctx, pg] = await C.abrir(br, w, h, th, v, 'normal'); const suf = `${w}-${TN(th)}`;
    await pantallas(pg, v, suf); await hoja(pg, v, `${v}-hoja-${suf}.png`);
    if (v === 'barra') {
      if (w !== 390) for (const nm of ['hoy', 'propuestos']) { await pg.evaluate(nm => document.documentElement.dataset.lugarNombres = nm, nm); await hoja(pg, v, `barra-hoja-nombres-${nm}-${suf}.png`); }
      await pg.evaluate(() => { document.documentElement.dataset.lugarNombres = 'hoy'; document.documentElement.dataset.lugarHoy = 'fila'; render(); }); await pg.waitForTimeout(700);
      await C.pestana(pg, 'today'); await entera(pg, `barra-hoy-fila-${suf}.png`);
      if (th === 'light' && w !== 390) { await pg.evaluate(() => { document.documentElement.dataset.lugarHoy = 'circulo'; render(); }); await C.idioma(pg, 'en'); await C.pestana(pg, 'today'); await entera(pg, `barra-hoy-${suf}-en.png`); }
    }
    if (pg._err.length) err.push(`${v}-${suf}: ${JSON.stringify(pg._err)}`); await ctx.close(); }
  if (!SOLO || SOLO === '440') for (const v of C.VERSIONES) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, 440, 956, th, v, 'vacio'); const suf = `440-${TN(th)}`;
    await pantallas(pg, `${v}-vacio`, suf); if (v !== 'solo-hoy') await hoja(pg, v, `${v}-vacio-hoja-${suf}.png`);
    if (pg._err.length) err.push(`${v}-vacio-${suf}: ${JSON.stringify(pg._err)}`); await ctx.close(); }
  await br.close(); console.log(`${n} capturas en ${O}`); if (err.length) { console.log('ERRORES:\n' + err.join('\n')); process.exit(1); } console.log('0 errores de consola');
})();
