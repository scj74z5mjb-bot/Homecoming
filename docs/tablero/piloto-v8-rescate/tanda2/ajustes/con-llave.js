// Hilo de diseño, 13 nov: «Vidrio, agrupado» con el dibujo de las llaves (para que Wil vea las dos). Solo captura.
// Uso: HC_PUERTO=8127 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/ajustes/con-llave.js
const { chromium } = require('playwright'); const path = require('path'); const C = require('./comun');
(async () => { const br = await chromium.launch();
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) { const [ctx, pg] = await C.abrir(br, w, h, th, 'agrupado', 'normal');
    await pg.addStyleTag({ content: 'html[data-ajustes="agrupado"] body.set-mode #view .set-scr>.card-art{display:block!important}' }); await pg.waitForTimeout(400);
    const alto = await C.altoCompleto(pg, 'view'); await pg.setViewportSize({ width: w, height: alto }); await pg.waitForTimeout(500);
    const r = await pg.evaluate(() => { const a = document.querySelector('#view .set-scr>.card-art'), t = document.querySelector('#view .set-scr>h1'); const b = a && a.getBoundingClientRect(), c = t && t.getBoundingClientRect(); return { dibujo: b && [b.left, b.top, b.width, b.height].map(Math.round), titulo: c && [c.left, c.top, c.width, c.height].map(Math.round), sw: document.documentElement.scrollWidth }; });
    await pg.screenshot({ path: path.join(process.env.SALIDA, `agrupado-llave-${w}-${th === 'light' ? 'dia' : 'noche'}.png`) }); console.log(w, th, alto, JSON.stringify(r), pg._err); await ctx.close(); }
  await br.close(); })();
