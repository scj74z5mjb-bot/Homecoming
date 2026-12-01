// Hojas con campos · antes (7.114) y después (maqueta recomendada) de cada cambio, con LA MISMA caja de recorte (unión de la zona en las dos),
// en lado/<cambio>-antes.png, lado/<cambio>-despues.png y lado/<cambio>.json (caja en px de CSS y las cajas de cada pieza). 390 × 844.
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/lado.js      (VER=arriba para la otra opción)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const R = require('./recorrido'); const C = R.C;
const VER = process.env.VER || 'al-lado'; const OUT = path.join(C.B, 'lado'); fs.mkdirSync(OUT, { recursive: true });
// [cambio, hoja, estado, tema, selectores que forman la zona]
const CAMBIOS = [
  ['extra-encabezado-y-dibujo', 'extra', 'abre', 'light', ['#sheetBody>h3', '#sheetBody>h3+p.hint', '#sheetBody>.card-art']],
  ['extra-monto', 'extra', 'largo', 'light', ['label[for=xAmt]', '#xAmt']],
  ['extra-rotulos-y-campos', 'extra', 'abre', 'light', ['label[for=xDebt]', '#xDebt', 'label[for=xDate]', '#xDate']],
  ['extra-cuenta-en-filas', 'extra', 'largo', 'light', ['#xCajitas']],
  ['extra-boton', 'extra', 'abre', 'light', ['#xBtn']],
  ['extra-error', 'extra', 'largo', 'light', ['#xAmt', '#xPrev']],
  ['extra-foco-fecha', 'extra', 'enfocado', 'light', ['#xDate']],
  ['extra-encabezado-noche', 'extra', 'abre', 'dark', ['#sheetBody>h3', '#sheetBody>h3+p.hint', '#sheetBody>.card-art']],
  ['pago-encabezado', 'pago', 'abre', 'light', ['#sheetBody>h3', '.yp-n', '.yp-hero label']],
  ['pago-dos-campos', 'pago', 'prestamo', 'light', ['.yp-in .two', '#pHint']],
  ['pago-error', 'pago', 'error', 'light', ['.yp-amt', '#pWarn']],
];
const cajas = sels => { const S0 = document.querySelector('#sheet.open'); const o = {}; for (const s of sels) { const e = S0.querySelector(s); if (!e) { o[s] = null; continue; } const r = e.getBoundingClientRect(); if (!r.width) { o[s] = null; continue; } o[s] = [r.left, r.top, r.width, r.height].map(x => Math.round(x)); } return o; };
async function abrir(br, v, h, e, w, th) { const [ctx, pg] = await C.nuevo(br, w, th, 'base'); await C.maqueta(pg, v); await C.HOJAS[h](pg); await R.PASOS[e](pg, h); await pg.waitForTimeout(1500); return [ctx, pg]; }
(async () => { const br = await chromium.launch();
  for (const [n, h, e, th, sels] of CAMBIOS) { if (process.env.SOLO && !n.includes(process.env.SOLO)) continue;
    const pa = await abrir(br, 'app', h, e, 390, th), pd = await abrir(br, VER, h, e, 390, th);
    for (const [, pg] of [pa, pd]) { await pg.evaluate(() => { const a = document.activeElement; if (a && a.id !== 'xDate' && a.id !== 'pInt') a.blur(); }); if (e === 'enfocado') await pg.focus('#sheet.open ' + (h === 'extra' ? '#xDate' : '#pInt')); await pg.waitForTimeout(300); }
    const ca = await pa[1].evaluate(cajas, sels), cd = await pd[1].evaluate(cajas, sels);
    const todas = [...Object.values(ca), ...Object.values(cd)].filter(Boolean); const W = 390, H = 844;
    const x0 = 0, x1 = W, y0 = Math.max(0, Math.min(...todas.map(b => b[1])) - 12), y1 = Math.min(H, Math.max(...todas.map(b => b[1] + b[3])) + 12);
    const clip = { x: x0, y: y0, width: x1 - x0, height: y1 - y0 };
    await C.recorte(pa[1], path.join(OUT, `${n}-antes.png`), clip); await C.recorte(pd[1], path.join(OUT, `${n}-despues.png`), clip);
    fs.writeFileSync(path.join(OUT, `${n}.json`), JSON.stringify({ caja: clip, antes: ca, despues: cd, version: VER, tema: R.tn(th), estado: e }, null, 1)); console.log(n, JSON.stringify(clip));
    await pa[0].close(); await pd[0].close(); }
  await br.close(); })();
