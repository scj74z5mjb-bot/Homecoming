// 116-Q54 en la v8 de Homecoming: fotos a 440×956 de Hoy antes y de Deudas después de «Ya pagué» (no es código de Kimi).
const { chromium } = require('playwright');
(async () => {
  const [APP, OUT] = process.argv.slice(2);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 2, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); await pg.clock.install({ time: new Date('2026-11-20T10:00:00-06:00') });
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.evaluate(() => {
    loadDemo('base'); delete S.demo; delete S.demoSig; S.theme = 'light'; S.lang = 'es';
    S.debts = [{ id: 'd1', name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5, ins: 0, color: 0 }];
    S.payments = []; S.budget = 46000; S.toured = true; save(true); closeSheet(true); tab = 'today'; render();
  });
  await pg.waitForTimeout(1500);
  await pg.screenshot({ path: OUT + '/hoy-antes.png' });
  const b0 = await pg.evaluate(() => S.debts[0].balance);
  await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(1500);
  await pg.screenshot({ path: OUT + '/deudas-antes.png' });
  await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(1200);
  await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].find(x => /Ya pagué/.test(x.innerText)).click());
  await pg.waitForTimeout(900); await pg.screenshot({ path: OUT + '/hoja.png' });
  await pg.evaluate(() => document.querySelector('[data-action=pay-confirm]').click()); await pg.waitForTimeout(1200);
  const preg = await pg.evaluate(() => !!document.querySelector('[data-action=pay-all]'));
  await pg.screenshot({ path: OUT + '/tras-confirmar.png' });
  await pg.evaluate(() => { closeSheet(true); tab = 'debts'; render(); }); await pg.waitForTimeout(1500);
  await pg.screenshot({ path: OUT + '/deudas-despues.png' });
  const b1 = await pg.evaluate(() => S.debts[0].balance);
  console.log(JSON.stringify({ antes: b0, despues: b1, preguntaPagoTodo: preg }));
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
