const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
(async () => {
  await H.servir(); const br = await chromium.launch();
  for (const th of ['light', 'dark']) {
    const [ctx, pg] = await H.nuevo(br, 440, 956, { th });
    await C.bienvenida(pg, { lang: 'es', name: 'Dani', debt: 2480000 }, 'q1-escrito'); await pg.waitForTimeout(400);
    const f = () => pg.evaluate(() => { const i = document.querySelector('#onbIn') || document.querySelector('#wBal'), c = getComputedStyle(i); return { dark: isDark(), border: c.border, shadow: c.boxShadow, outline: c.outline, font: c.fontSize + ' ' + c.fontWeight + ' ' + c.fontFamily.slice(0, 20), color: c.color, bg: c.backgroundColor, celeste: getComputedStyle(document.documentElement).getPropertyValue('--cr-celeste'), indigo: getComputedStyle(document.documentElement).getPropertyValue('--cr-indigo'), muted: getComputedStyle(document.documentElement).getPropertyValue('--cr-muted'), hair: getComputedStyle(document.documentElement).getPropertyValue('--cr-hair') }; });
    console.log(th, 'foco', JSON.stringify(await f()));
    await pg.evaluate(() => document.activeElement.blur()); await pg.waitForTimeout(300);
    console.log(th, 'sin foco', JSON.stringify(await f()));
    await ctx.close();
  }
  await br.close(); H.cerrar();
})();
