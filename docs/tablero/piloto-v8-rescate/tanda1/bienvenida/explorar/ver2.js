const { chromium } = require('playwright'); const path = require('path'); const C = require('../comun');
const v = process.argv[2] || 'pestanas'; const pasos = (process.argv[3] || '0,1,2,5,6').split(',').map(Number); const anchos = (process.argv[4] || '390').split(',').map(Number); const temas = (process.argv[5] || 'light').split(',');
(async () => { const br = await chromium.launch();
  for (const w of anchos) for (const th of temas) { const h = C.ANCHOS.find(x => x[0] === w)[1];
    const [ctx, pg] = await C.nuevo(br, w, h, th); await C.maqueta(pg, v); await pg.waitForTimeout(1500);
    let cur = 0;
    for (const p of pasos) { if (p === 0) { await pg.screenshot({ path: path.join(__dirname, `${process.env.PRE||v}-${w}-${th}-0.png`) }); continue; }
      const nav = { 1: async () => { await C.boton(pg, 'Empezar'); }, 2: async () => { await C.boton(pg, 'Saltar'); }, 3: async () => { await pg.fill('#onbIn', '500000'); await C.boton(pg, 'Siguiente'); }, 4: async () => { await pg.fill('#onbIn', '50000'); await C.boton(pg, 'Siguiente'); }, 5: async () => { await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '24'); await C.boton(pg, 'Siguiente'); }, 6: async () => { await pg.click('[data-action=onb-hw] >> nth=0'); await C.boton(pg, 'Ver mis horas'); await pg.waitForTimeout(2000); } };
      while (cur < p) { cur++; await nav[cur](); await pg.waitForTimeout(800); }
      await pg.evaluate(() => document.activeElement && document.activeElement.blur && document.activeElement.blur());
      await pg.screenshot({ path: path.join(__dirname, `${process.env.PRE||v}-${w}-${th}-${p}.png`) }); }
    console.log(w, th, pg._err); await ctx.close(); }
  await br.close(); })();
