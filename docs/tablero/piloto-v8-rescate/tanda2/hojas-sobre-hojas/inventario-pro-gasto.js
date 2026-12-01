// Inventario, parte PRO con gastos anotados: anota 3 gastos con «Anotar a mano» (camino real) y sigue los caminos de un grupo: grupo › gasto › Quitar, y grupo › Ver todos › gasto › Quitar.
// Uso: HC_PUERTO=8125 bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/inventario-pro-gasto.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('/mnt/project-files/diseno/v8-piloto/lib');
const cad = pg => pg.evaluate(() => ({ capas: sheetOpen() ? [...SH.map(r => shName(r)), $('sheet').dataset.n || ''] : [], full: sheetOpen() && $('sheet').classList.contains('full'), tit: sheetOpen() ? (($('sheetBody').querySelector('h3') || {}).textContent || '').trim() : '', conf: askOpen() ? $('confirmText').textContent : null }));
(async () => { const br = await chromium.launch(); const [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); const out = [];
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; save(true); pfToggle(); }); await pg.waitForTimeout(900);
  for (const i of await pg.$$('#sheet.open input[id^=bgA_]')) await i.fill('50000'); await pg.click('#sheet [data-action=bg-save]'); await pg.waitForTimeout(1000);
  await pg.evaluate(() => { if (tourI >= 0) endTour(); closeSheet(true); S.proTour = 0; save(true); render(true); }); await pg.waitForTimeout(500);
  for (let n = 0; n < 3; n++) { await pg.evaluate(() => shHand()); await pg.waitForTimeout(700); await pg.fill('#pfAmt', String(12000 + n * 1000)); await pg.locator('#sheet [data-action=pf-hk]').first().click(); await pg.waitForTimeout(200);
    await pg.click('#sheet [data-action=pf-hand-add]'); await pg.waitForTimeout(900); out.push({ paso: 'anotar ' + n, ...(await cad(pg)) }); await pg.evaluate(() => { if (tourI >= 0) endTour(); closeSheet(true); }); await pg.waitForTimeout(400); }
  await pg.evaluate(() => { document.querySelector('nav [data-action=tab][data-tab=savings]').click(); }); await pg.waitForTimeout(1200);
  const g = await pg.evaluate(() => (S.pro.g[0] || {}).k); out.push({ paso: 'grupo del primer gasto', g });
  await pg.click(`#view [data-action=bg-g][data-g="${g}"]`); await pg.waitForTimeout(1200); out.push({ paso: 'Tu plata › grupo', ...(await cad(pg)), acciones: await pg.evaluate(() => [...document.querySelectorAll('#sheetBody [data-action]')].map(e => e.dataset.action).join(' ')) });
  await pg.locator('#sheet.open [data-action=pf-g]').first().click(); await pg.waitForTimeout(1200); out.push({ paso: 'Tu plata › grupo › gasto', ...(await cad(pg)), acciones: await pg.evaluate(() => [...document.querySelectorAll('#sheetBody [data-action]')].map(e => e.dataset.action + ':' + e.innerText.trim()).join(' | ')) });
  const q = pg.locator('#sheet.open [data-action=pf-rm], #sheet.open [data-action=pf-remove]'); if (await q.count()) { await q.first().click(); await pg.waitForTimeout(900); out.push({ paso: 'Tu plata › grupo › gasto › Quitar', ...(await cad(pg)) }); await pg.click('#confirmNo'); await pg.waitForTimeout(600); }
  else out.push({ paso: 'sin botón de quitar con pf-rm/pf-remove' });
  await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); await pg.click(`#view [data-action=bg-g][data-g="${g}"]`); await pg.waitForTimeout(1200);
  const v = pg.locator('#sheet.open [data-action=bg-list]'); if (await v.count()) { await v.first().click(); await pg.waitForTimeout(1200); out.push({ paso: 'Tu plata › grupo › Ver todos', ...(await cad(pg)) });
    await pg.locator('#sheet.open [data-action=pf-g]').first().click(); await pg.waitForTimeout(1200); out.push({ paso: 'Tu plata › grupo › Ver todos › gasto', ...(await cad(pg)) }); }
  else out.push({ paso: 'el grupo no tiene «Ver todos» con 3 gastos' });
  out.push({ errores: pg._err });
  fs.writeFileSync(path.join(__dirname, 'datos', 'inventario-pro-gasto.json'), JSON.stringify(out, null, 1)); console.log(JSON.stringify(out, null, 1)); await br.close(); })();
