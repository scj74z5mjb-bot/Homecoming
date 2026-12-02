// Uso: node toques_h8.cjs ruta/a/app/index.html  (D2 del LEEME)
// H8 por toques: pago por «Ya pagué», cierre del 1 dic, saldo escrito en la hoja el 5 dic, «Deshacer» el 6 dic.
const {chromium} = require('playwright');
const APP = 'file://' + process.argv[2];
(async () => {
  const b = await chromium.launch({executablePath: '/opt/pw-browsers/chromium'});
  const ctx = await b.newContext({viewport: {width: 440, height: 956}, serviceWorkers: 'block', reducedMotion: 'reduce', timezoneId: 'America/Costa_Rica'});
  const pg = await ctx.newPage();
  const acts = sel => pg.evaluate(s => [...document.querySelectorAll(s)].map(e => (e.dataset.action || '') + '|' + JSON.stringify(e.dataset) + '|' + e.textContent.trim().slice(0, 40)), sel);
  async function abrir(f, h = '06:00') { await pg.clock.setFixedTime(f + 'T' + h + ':00-06:00'); await pg.goto(APP); await pg.waitForFunction("typeof loadDemo==='function'"); await pg.waitForTimeout(200); }
  const estado = () => pg.evaluate(() => JSON.stringify({d: S.debts[0], p: S.payments, n: (S.k287 || {}).n}));
  await abrir('2026-11-01');
  await pg.evaluate(() => { loadDemo('base'); S.demo = false; S.cur = '₡'; S.debts = [{id: 't', name: 'Tarjeta', type: 'card', balance: 353524, apr: 36, min: 5000, due: 15, ins: 0, color: 0, b0: 353524}]; S.payments = []; S.onboarded = true; S.planDone = true; S.toured = true; S.nameAsked = true; S.tips = {today: true, debts: true, money: true, progress: true}; S.budget = 25000; save(true); });
  await abrir('2026-11-13', '15:00');
  await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(300);
  await pg.click('#view [data-action=pay]'); await pg.waitForTimeout(600);
  await pg.fill('#pTotal', '5000');
  await pg.evaluate(() => { const i = document.querySelector('#pInt'); i.value = '0'; i.dispatchEvent(new Event('input', {bubbles: true})); });
  await pg.click('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(800);
  await pg.click('.open [data-action=pay-all][data-v="1"]'); await pg.waitForTimeout(800);
  console.log('13 nov', await estado());
  await abrir('2026-12-01');
  console.log('1 dic', await estado());
  await abrir('2026-12-05', '10:00');
  await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(300);
  await pg.click('#view [data-action=dhist][data-id=t]'); await pg.waitForTimeout(500);
  const ed = await pg.$('#sheet [data-action=edit], #sheet [data-action=dedit]');
  if (ed) { await ed.click(); await pg.waitForTimeout(500); }
  await pg.fill('#dBal', '360000'); await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(600);
  console.log('5 dic', await estado());
  await abrir('2026-12-06', '10:00');
  await pg.evaluate(() => { tab = 'progress'; render(); }); await pg.waitForTimeout(400);
  console.log('PROGRESO', (await acts('#view [data-action]')).filter(x => /undo|desh|hist|pay/i.test(x)).join('\n'));
  await pg.click('#view [data-action=pays]'); await pg.waitForTimeout(600);
  console.log('HISTORIAL', (await acts('.open [data-action]')).join('\n'));
  const u = await pg.$('.open [data-action*=undo], .open [data-action*=desh], .open [data-action*=del]');
  if (u) {
    await u.evaluate(n => n.click()); await pg.waitForTimeout(600);
    console.log('TRAS TOCAR', (await acts('.open [data-action]')).join('\n'));
    const y = await pg.$('.open [data-action=confirm-yes]');
    if (y) { await y.evaluate(n => n.click()); await pg.waitForTimeout(600); }
  }
  console.log('6 dic', await estado());
  await abrir('2026-12-06', '11:00');
  console.log('6 dic recarga', await estado());
  await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(300);
  await pg.click('#view [data-action=dhist][data-id=t]'); await pg.waitForTimeout(500);
  console.log('HOJA\n' + await pg.evaluate(() => (document.querySelector('#sheet.open') || {}).innerText));
  await b.close();
})();
