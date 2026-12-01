// Exploración 6: «Ya anotaste…» con un pago del cobro anterior (dato puesto en S) y qué trae cada gasto del ejemplo.
const { chromium } = require('playwright'); const L = require('../../lib'); const dib = require('./dib');
const tq = (pg, s) => pg.click(s, { timeout: 4000 });
(async () => { const br = await chromium.launch(); let [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light');
  console.log(await pg.evaluate(() => JSON.stringify(S.yearly)));
  await pg.evaluate(() => { const y = S.yearly.find(x => x.id === 'y1'); y.paid = '2025-12-10'; delete y.next; save(true); render(); });
  await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(1200); await tq(pg, '#view [data-action=yr-list]'); await pg.waitForTimeout(1300); await tq(pg, '#sheet [data-action=yearly-view][data-id=y1]'); await pg.waitForTimeout(1500);
  console.log('vista', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 160)));
  await tq(pg, '#sheet [data-action=yearly-paid]'); await pg.waitForTimeout(1500); console.log('tras «Ya lo pagué»', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 260)), JSON.stringify(await dib(pg, '#sheet.open')));
  await ctx.close(); await br.close(); })();
