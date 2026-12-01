// Hilo de diseño, 13 nov: «¿Querés ahorrar? Acá te ayudo» como pantalla, sin su botón «Atrás» de abajo (queda el «‹ Atrás» de la barra). Solo captura.
// Uso: HC_PUERTO=8125 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/un-atras.js
const { chromium } = require('playwright'); const path = require('path'); const M = require('./motor');
(async () => { const br = await chromium.launch();
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await M.abrir(br, w, h, th, 'sin'); for (const P of M.EJ.D.pasos.slice(0, 2)) { await P.hacer(pg); await M.quieto(pg); }
    await pg.addStyleTag({ content: '#sheet .cah-pie [data-action=close]{display:none}' }); await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => { const b = document.querySelector('#sheet .cah-pie [data-action=fund]').getBoundingClientRect(); return { izq: b.left, der: innerWidth - b.right, alto: b.height, errores: 0 }; });
    await pg.screenshot({ path: path.join(process.env.SALIDA, `ahorrar-un-atras-${w}-${th === 'light' ? 'dia' : 'noche'}.png`) }); console.log(w, th, JSON.stringify(r), pg._err); await ctx.close(); }
  await br.close(); })();
