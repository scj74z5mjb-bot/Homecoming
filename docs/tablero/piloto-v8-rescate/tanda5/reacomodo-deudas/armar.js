// armar.js — capturas de alto completo en capturas/: antes-7114, v8-hoy, cada propuesta en cada estado (440, 390 y 320; día y noche),
// y la hoja que abre «Cuánto va a cada deuda este mes» en «Una lista, un plan» (y la misma hoja desde Hoy en la v8 de hoy, para comparar).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('./lib'), E = require('./estados'); const D = path.join(__dirname, 'capturas'); fs.mkdirSync(D, { recursive: true });
const TEMA = { light: 'dia', dark: 'noche' };
const cola = []; for (const w of [440, 390, 320]) for (const th of ['light', 'dark']) { cola.push([w, th, 'antes']); for (const st of E.ESTADOS) cola.push([w, th, st]); }
async function completa(pg, w, f) { const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(350); await pg.screenshot({ path: path.join(D, f) }); await pg.setViewportSize({ width: w, height: 900 }); await pg.waitForTimeout(150); }
(async () => { await L.servir(); const br = await chromium.launch();
  async function hilo() { while (cola.length) { const [w, th, st] = cola.shift(); const T = TEMA[th];
    if (st === 'antes') { const [ctx, pg] = await L.nuevo(br, w, 900, 'v114'); await pg.addStyleTag({ content: '#toast{display:none!important}' });
      await pg.evaluate(th => { loadDemo('base'); S.theme = th; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); tab = 'debts'; render(); }, th); await pg.waitForTimeout(900);
      await completa(pg, w, `antes-7114-base-${w}-${T}.png`); await ctx.close(); continue; }
    const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg); if (st === 'vacio') await E.vacio(pg, th); else await E.poner(pg, st, th);
    for (const r of [null, 'orden', 'camino']) { await E.deudas(pg, r); await pg.waitForTimeout(r === 'camino' ? 800 : 300);
      await completa(pg, w, `${r ? { orden: 'una-lista-un-plan', camino: 'el-camino-a-casa' }[r] : 'v8-hoy'}-${st}-${w}-${T}.png`);
      if (st === 'base' && r === 'orden') { await pg.locator('#view #planCard [data-action=month]').click(); await pg.waitForTimeout(1300); await pg.screenshot({ path: path.join(D, `una-lista-un-plan-hoja-cuanto-va-${w}-${T}.png`) }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); }
      if (st === 'base' && !r) { await pg.locator('nav [data-action=tab][data-tab=today]').click(); await pg.waitForTimeout(900); await pg.locator('#view [data-action=month]').first().click(); await pg.waitForTimeout(1300); await pg.screenshot({ path: path.join(D, `v8-hoy-hoja-ver-los-3-pagos-desde-hoy-${w}-${T}.png`) }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); } }
    await ctx.close(); process.stdout.write('.'); } }
  await Promise.all([hilo(), hilo(), hilo(), hilo()]); await br.close(); L.cerrar(); console.log('\nlisto', fs.readdirSync(D).filter(f => f.endsWith('.png')).length, 'capturas');
})();
