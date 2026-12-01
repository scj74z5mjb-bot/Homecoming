// Exploración 5: cómo se llega a «Ya anotaste…» y qué dibujo tiene Ajustes.
const { chromium } = require('playwright'); const L = require('../../lib'); const dib = require('./dib');
const tq = (pg, s) => pg.click(s, { timeout: 4000 });
(async () => { const br = await chromium.launch(); let [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light');
  await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(1200); await tq(pg, '#view [data-action=yr-list]'); await pg.waitForTimeout(1300); await tq(pg, '#sheet [data-action=yearly-view][data-id=y1]'); await pg.waitForTimeout(1500);
  await tq(pg, '#sheet [data-action=yearly][data-id=y1]'); await pg.waitForTimeout(1200); await pg.selectOption('#yMon', '10'); await tq(pg, '#sheet [data-action=yearly-save]'); await pg.waitForTimeout(1500);
  await tq(pg, '#sheet [data-action=yearly-paid]'); await pg.waitForTimeout(1500); console.log('1', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 200)));
  await tq(pg, '#sheet [data-action=yearly-which]'); await pg.waitForTimeout(3500); console.log('2', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 200)));
  const acts = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open [data-action]')].map(e => e.dataset.action + '«' + e.innerText.trim() + '»')); console.log(acts);
  await tq(pg, '#sheet [data-action=yearly-unpaid]').catch(() => console.log('sin unpaid')); await pg.waitForTimeout(1500); console.log('3', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 200)));
  await tq(pg, '#sheet [data-action=yearly-paid]').catch(() => console.log('sin paid')); await pg.waitForTimeout(1500); console.log('4', await pg.evaluate(() => document.querySelector('#sheet.open #sheetBody').innerText.slice(0, 200)), JSON.stringify(await dib(pg, '#sheet.open')));
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await tq(pg, '[data-action=settings]'); await pg.waitForTimeout(1500);
  console.log('Ajustes', await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? s.className : document.querySelector('#view').firstElementChild.className; }), JSON.stringify(await dib(pg)));
  await ctx.close(); await br.close(); })();
