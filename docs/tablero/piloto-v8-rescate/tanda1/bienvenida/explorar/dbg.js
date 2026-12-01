const { chromium } = require('playwright'); const C = require('../comun'); const path=require('path');
(async () => { const br = await chromium.launch();
  for (const v of ['antes','despues']) { const [ctx, pg] = await C.nuevo(br, 320, 568, 'light'); await C.maqueta(pg, v); await pg.waitForTimeout(1800);
    await pg.screenshot({ path: path.join(__dirname, `dbg-${v}-arriba.png`) });
    const r = await pg.evaluate(() => { const c = document.querySelector('#view .bz-calle'); const a=[scrollY,c.scrollTop,c.scrollHeight,c.clientHeight,document.documentElement.scrollHeight]; scrollTo(0,1e6); c.scrollTop=1e6; return a.concat([scrollY,c.scrollTop, document.querySelector('#view .onb-barrio').className]); });
    await pg.waitForTimeout(500); await pg.screenshot({ path: path.join(__dirname, `dbg-${v}-abajo.png`) }); console.log(v, JSON.stringify(r)); await ctx.close(); }
  for (const v of ['antes','despues']) { const [ctx, pg] = await C.nuevo(br, 360, 780, 'light'); await C.maqueta(pg, v); await pg.waitForTimeout(1800);
    const r = await pg.evaluate(() => { const s = document.querySelector('#view .onb-barrio'); return [s.className, s.style.getPropertyValue('--bz-alto'), s.style.getPropertyValue('--bz-f'), [...s.querySelectorAll('img')].filter(i=>{const c=getComputedStyle(i);return c.display!=='none'&&i.getBoundingClientRect().width>0&&!i.closest('.bz-noche')}).map(i=>i.getAttribute('src').replace('stk/barrio-','')).filter(x=>/yig/.test(x)).join(' ')]; }); console.log(v, JSON.stringify(r)); await ctx.close(); }
  await br.close(); })();
