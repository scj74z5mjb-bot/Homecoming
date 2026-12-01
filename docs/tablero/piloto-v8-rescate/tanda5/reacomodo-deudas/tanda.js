// varias capturas en una pasada: node tanda.js reac ancho tema estado1,estado2…  → tmp-<estado>-<ancho>-<tema>-<reac>.png
const { chromium } = require('playwright'); const L = require('./lib'); const E = require('./estados');
(async () => { await L.servir(); const br = await chromium.launch(); const [r, w, th, sts] = [process.argv[2], +process.argv[3], process.argv[4], process.argv[5].split(',')];
 for (const st of sts) { const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg);
  if (st === 'vacio') await E.vacio(pg, th); else await E.poner(pg, st, th);
  await E.deudas(pg, r === 'v8' ? null : r); await pg.waitForTimeout(700);
  const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(300);
  await pg.screenshot({ path: `tmp-${st}-${w}-${th}-${r}.png` }); console.log(st, h, pg._err.join('|')); await ctx.close(); }
 await br.close(); L.cerrar(); })();
