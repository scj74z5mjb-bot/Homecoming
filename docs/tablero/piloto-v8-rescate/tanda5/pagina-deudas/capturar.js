// Capturas para la página de Deudas (alto completo, 2x): v8 sin reacomodo, «Una lista, un plan» y «El camino a casa» en los estados que la página muestra.
// «ocho-real»: las ocho deudas de ../reacomodo-deudas/estados.js con la primera en un monto creíble (₡11,620,000, cuota ₡148,000); el ejemplo «ocho» de las pruebas
// lleva ₡1,116,220,000 a propósito, para probar montos largos, y no se le muestra a Wil. Imprime el alto de cada captura en px de CSS.
// Uso: node capturar.js   Salida: cap/<propuesta>-<estado>-<ancho>-<tema>.png y cap/altos.json
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const R = path.join(__dirname, '..', 'reacomodo-deudas'); const L = require(R + '/lib'), E = require(R + '/estados'); const D = path.join(__dirname, 'cap'); fs.mkdirSync(D, { recursive: true });
const CASOS = [['base', 440, 'light'], ['base', 440, 'dark'], ['base', 320, 'light'], ['una', 440, 'light'], ['pagada', 440, 'light'], ['no-termina', 440, 'light'], ['ocho-real', 440, 'light'], ['ocho-real', 320, 'dark']];
const N = { null: 'v8', orden: 'orden', camino: 'camino' }, T = { light: 'dia', dark: 'noche' };
(async () => { await L.servir(); const br = await chromium.launch(); const altos = {};
  for (const [st, w, th] of CASOS) { const [ctx, pg] = await L.nuevo(br, w, 956); await E.capa(pg);
    await E.poner(pg, st === 'ocho-real' ? 'ocho' : st, th);
    if (st === 'ocho-real') await pg.evaluate(() => { const d = S.debts[0]; d.balance = 11620000; d.min = 148000; S.budget = S.debts.reduce((a, x) => a + x.min, 0) + 84500; save(true); render(); });
    for (const r of [null, 'orden', 'camino']) { await E.deudas(pg, r); await pg.waitForTimeout(r === 'camino' ? 900 : 400);
      const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(350);
      const f = `${N[r]}-${st}-${w}-${T[th]}.png`; await pg.screenshot({ path: path.join(D, f) }); altos[f] = h; await pg.setViewportSize({ width: w, height: 956 }); await pg.waitForTimeout(150);
      if (st === 'base' && w === 440 && th === 'light' && r === 'orden') { await pg.locator('#view #planCard [data-action=month]').click(); await pg.waitForTimeout(1300); await pg.screenshot({ path: path.join(D, 'orden-hoja-440-dia.png') }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); } }
    if (pg._err.length) console.log('ERRORES', st, w, th, pg._err); await ctx.close(); }
  await br.close(); L.cerrar(); fs.writeFileSync(path.join(D, 'altos.json'), JSON.stringify(altos, null, 1)); console.log(JSON.stringify(altos, null, 1)); })();
