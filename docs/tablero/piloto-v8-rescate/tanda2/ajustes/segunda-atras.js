// Hilo de diseño, 13 nov: «Datos de ejemplo» de «Vidrio, agrupado» con el «Atrás» de abajo conservado. Solo captura.
// Uso: HC_PUERTO=8120 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/ajustes/segunda-atras.js
const { chromium } = require('playwright'); const path = require('path'); const C = require('./comun');
(async () => { const br = await chromium.launch();
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) { const [ctx, pg] = await C.abrir(br, w, h, th, 'agrupado', 'normal'); await C.segunda(pg);
    const alto = Math.max(h, await C.altoCompleto(pg, 'sheet')); await pg.setViewportSize({ width: w, height: alto }); await pg.waitForTimeout(600);
    const r = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open button')].filter(b => /Atrás/.test(b.textContent) && b.getBoundingClientRect().width > 0).map(b => ({ t: b.textContent.trim(), y: Math.round(b.getBoundingClientRect().top), h: Math.round(b.getBoundingClientRect().height) })));
    await pg.screenshot({ path: path.join(process.env.SALIDA, `agrupado-segunda-atras-${w}-${th === 'light' ? 'dia' : 'noche'}.png`) }); console.log(w, th, alto, JSON.stringify(r), pg._err); await ctx.close(); }
  await br.close(); })();
