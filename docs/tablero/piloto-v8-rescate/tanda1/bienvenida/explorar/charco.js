// Ronda 4: mide el borde de la caja de cada pieza de la escena (dentro vs fuera) en la captura. Uso: node explorar/charco.js
const { chromium } = require('playwright'); const C = require('../comun'); const path = require('path');
(async () => { const br = await chromium.launch();
  for (const [v, cam] of [['antes', ''], ['despues', ''], ['despues', 'casa-sobre-crema']]) for (const th of ['dark', 'light']) {
    const [ctx, pg] = await C.nuevo(br, 440, 956, th, true); await C.maqueta(pg, v, [], cam); await pg.waitForTimeout(2500);
    const info = await pg.evaluate(() => { const e = document.querySelector('#view .bz-escena'), er = e.getBoundingClientRect();
      const vis = c => getComputedStyle(c).visibility !== 'hidden' && getComputedStyle(c).display !== 'none';
      const p = [...e.querySelectorAll('img')].filter(i => vis(i) && !i.closest('.bz-capa[style*="opacity: 0"]')).map(i => { const r = i.getBoundingClientRect(); return { c: i.className, src: i.getAttribute('src').split('/').pop(), x: r.left, y: r.top, w: r.width, h: r.height, op: getComputedStyle(i.closest('.bz-capa')).opacity }; });
      return { escena: [er.top, er.bottom], bg: getComputedStyle(e).backgroundColor, calle: getComputedStyle(document.body).getPropertyValue('--calle'), p }; });
    const n = path.join(__dirname, `charco-${v}${cam ? '-crema' : ''}-${th}.png`); await pg.screenshot({ path: n });
    console.log(n.split('/').pop(), info.escena, info.bg, info.calle); for (const q of info.p.filter(q => /parche/.test(q.c))) console.log('  ', JSON.stringify(q));
    await ctx.close(); }
  await br.close(); })();
