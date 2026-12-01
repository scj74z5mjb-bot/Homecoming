const { chromium } = require('playwright'); const C = require('../comun');
(async () => { const br = await chromium.launch();
  for (const [w,h] of C.ANCHOS) { const out=[];
    for (const [v,cam] of [['antes',''],['despues',''],['despues','casa-sobre-crema']]) for (const th of ['light']) { const [ctx, pg] = await C.nuevo(br, w, h, th); await C.maqueta(pg, v, [], cam); await pg.waitForTimeout(1800);
      out.push(await pg.evaluate(() => { const s = document.querySelector('#view .onb-barrio'), c=s.querySelector('.bz-calle'), t=s.querySelector('.bz-texto'), cs=getComputedStyle(c); const g=['bz-cielo','bz-techo','bz-antepecho','bz-kb','bz-arriba'].filter(k=>s.classList.contains(k)).join('+');
        return `E=${s.style.getPropertyValue('--bz-alto')} f=${s.style.getPropertyValue('--bz-f')} ${g} texto=${Math.round(t.getBoundingClientRect().height+parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom))}`; })); await ctx.close(); }
    console.log(w+'x'+h, out.join(' | ')); }
  await br.close(); })();
