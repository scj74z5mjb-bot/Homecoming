const { chromium } = require('playwright'); const C = require('../comun'); const path = require('path');
const css = process.env.BV_CSS ? 'viejo' : 'nuevo';
(async () => { const br = await chromium.launch();
  for (const [v, cam] of [['antes', ''], ['despues', ''], ['despues', 'casa-sobre-crema']]) for (const [w, h] of (process.env.TAM ? [JSON.parse(process.env.TAM)] : [[320, 568], [375, 667]])) for (const en of [true, false]) {
    const [ctx, pg] = await C.nuevo(br, w, h, 'light', en); await C.maqueta(pg, v, [], cam); await pg.waitForTimeout(1800);
    const r = await pg.evaluate(() => { const s = document.querySelector('#view .onb-barrio'), b = s.querySelector('[data-action=onb-next]').getBoundingClientRect(), c = s.querySelector('.bz-calle').getBoundingClientRect();
      const lines = []; for (const el of s.querySelectorAll('.bz-texto h1,.bz-texto p')) { const rg = document.createRange(); rg.selectNodeContents(el); for (const q of rg.getClientRects()) if (q.width > 2) lines.push([el.className || el.tagName, Math.round(q.top), Math.round(q.bottom)]); }
      return { cls: ['bz-apretado', 'bz-pegado'].filter(k => s.classList.contains(k)).join('+'), empezar: [Math.round(b.top), Math.round(b.bottom)], calleAbajo: Math.round(c.bottom), lines: lines.filter(l => l[2] > b.top - 48 && l[1] < b.bottom + 12) }; });
    const n = `pega-${css}-${v}${cam ? '-crema' : ''}-${w}-${en ? 'con' : 'sin'}`; await pg.screenshot({ path: path.join(__dirname, n + '.png') }); console.log(n, JSON.stringify(r)); await ctx.close(); }
  await br.close(); })();
