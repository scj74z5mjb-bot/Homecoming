// Hojas con campos · competencia (a tamaños, b rellenos, c negrita o acento, d acciones, e dato ÷ lo que le sigue) a 440 y 320, de día, como abren,
// en la 7.114, la maqueta de hoy («Sin dibujo»), y las dos opciones con la regla de la familia. Además: el color del texto de ejemplo (placeholder),
// que estas dos hojas no traen: se le pone «0» al campo del monto SOLO para medir (no es parte de la maqueta).
// Las capturas de cada estado (antes y después, 9 anchos, día y noche) las saca medir.js con CAPTURAS=1 (mismo recorrido; así no se corre dos veces).
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/armar.js   → datos/armar.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const R = require('./recorrido'); const C = R.C;
const VS = ['app', 'sin-dibujo', 'al-lado', 'arriba'];
const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
(async () => { const br = await chromium.launch(); const res = {};
  for (const v of VS) for (const h of ['extra', 'pago']) for (const w of [440, 320]) {
    const [ctx, pg] = await C.abrir(br, v, h, 'abre', w, 'light'); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(300);
    const k = `${v}-${h}-${w}-dia`; res[k] = await pg.evaluate(R.competencia);
    const c = res[k]; console.log(k.padEnd(28), JSON.stringify({ a: c.a_tamanos, tam: c.tamanos, b: c.b_rellenos, c: c.c_negritaOAcento, d: c.d_acciones, e: [c.e_cifra, c.e_siguiente, c.e_razon, c.e_cifraTexto, c.e_siguienteTexto] }));
    await ctx.close(); }
  // texto de ejemplo: color del ::placeholder contra el relleno del campo que se ve (foto), de día y de noche
  for (const v of ['app', 'al-lado']) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, v, 'extra', 'abre', 390, th); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(300);
    const info = await pg.evaluate(() => { const e = document.querySelector('#sheet.open #xAmt'); e.setAttribute('placeholder', '0'); const r = e.getBoundingClientRect(); return { color: getComputedStyle(e, '::placeholder').color, caja: { x: r.right - 60, y: r.top + 8, width: 40, height: r.height - 16 } }; });
    const buf = await pg.screenshot({ clip: info.caja }); const px = await pg.evaluate(async src => { const im = new Image(); im.src = src; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); const d = x.getImageData(Math.floor(im.width / 2), Math.floor(im.height / 2), 1, 1).data; return [d[0], d[1], d[2]]; }, 'data:image/png;base64,' + buf.toString('base64'));
    const col = (info.color.match(/[\d.]+/g) || []).map(Number); const a = col[3] === undefined ? 1 : col[3]; const vis = [0, 1, 2].map(i => col[i] * a + px[i] * (1 - a));
    const k = `placeholder-${v}-390-${R.tn(th)}`; res[k] = { color: info.color, relleno: px, ratio: Math.round(ratio(vis, px) * 100) / 100 }; console.log(k, JSON.stringify(res[k])); await ctx.close(); }
  fs.writeFileSync(path.join(C.B, 'datos', 'armar.json'), JSON.stringify(res, null, 1)); await br.close(); })();
