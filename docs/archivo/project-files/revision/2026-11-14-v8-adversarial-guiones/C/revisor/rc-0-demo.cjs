const { chromium } = require('playwright');
(async () => {
  const br = await chromium.launch();
  try {
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage();
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  await pg.goto('file:///home/user/Homecoming/app/index.html');
  await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  const r = await pg.evaluate((process_demo) => { loadDemo(process_demo); return { debts: S.debts.map(d => ({ id: d.id, name: d.name, type: d.type, bal: d.balance, apr: d.apr, min: d.min, ins: d.ins, due: d.due })), pays: S.payments.length, payments: S.payments.slice(-4), fund: S.fund.balance, salary: S.salary, budget: S.budget, cur: S.cur, mp: monthPayments().map(r => ({ id: r.d && r.d.id, plan: r.plan, amount: r.amount, part: r.part, paid: r.paid })) }; }, process.env.DEMO || 'base');
  console.log(JSON.stringify(r));
  } finally { await br.close(); }
})();
