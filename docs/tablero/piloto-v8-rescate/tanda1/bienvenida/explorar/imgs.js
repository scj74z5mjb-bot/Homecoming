const { chromium } = require('playwright'); const C = require('../comun');
(async () => { const br = await chromium.launch();
  for (const v of ['antes', 'despues']) { const [ctx, pg] = await C.nuevo(br, 390, 844, 'light'); await C.maqueta(pg, v); await pg.waitForTimeout(1800);
    const r = await pg.evaluate(() => { const s = document.querySelector('#view .onb-barrio'); return { cls: s.className, alto: s.style.getPropertyValue('--bz-alto'), f: s.style.getPropertyValue('--bz-f'),
      imgs: [...s.querySelectorAll('img')].filter(i => { const c = getComputedStyle(i); return c.display !== 'none' && c.visibility !== 'hidden' && i.getBoundingClientRect().width > 0; }).map(i => i.getAttribute('src').replace('stk/barrio-', '')).join(' ') }; });
    console.log(v, JSON.stringify(r)); await ctx.close(); }
  await br.close(); })();
