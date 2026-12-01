// Arma una vez el estado del ejemplo C (PRO prendido, 5 grupos de ₡50,000, 3 gastos de Casa anotados a mano por el camino real) y lo guarda en datos/estado-pro.json.
// Así las dos columnas parten de los mismos datos exactos (los ids de los gastos salen al azar en la app).
// Uso: HC_PUERTO=8125 bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/estado-pro.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('/mnt/project-files/diseno/v8-piloto/lib');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light');
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; save(true); pfToggle(); }); await pg.waitForTimeout(900);
  for (const i of await pg.$$('#sheet.open input[id^=bgA_]')) await i.fill('50000'); await pg.click('#sheet [data-action=bg-save]'); await pg.waitForTimeout(1000);
  await pg.evaluate(() => { if (tourI >= 0) endTour(); closeSheet(true); }); await pg.waitForTimeout(400);
  for (let n = 0; n < 3; n++) { await pg.evaluate(() => shHand()); await pg.waitForTimeout(700); await pg.fill('#pfAmt', String(12000 + n * 1000)); await pg.locator('#sheet [data-action=pf-hk]').first().click(); await pg.waitForTimeout(200);
    await pg.click('#sheet [data-action=pf-hand-add]'); await pg.waitForTimeout(900); await pg.evaluate(() => { if (tourI >= 0) endTour(); closeSheet(true); }); await pg.waitForTimeout(400); }
  const s = await pg.evaluate(() => { S.proTour = 0; S.toured = true; return JSON.stringify(S); });
  const ok = await pg.evaluate(() => ({ grupos: bgState().ok, gastos: S.pro.g.length, err: 0 }));
  fs.writeFileSync(path.join(__dirname, 'datos', 'estado-pro.json'), s); console.log(ok, pg._err); await br.close(); })();
