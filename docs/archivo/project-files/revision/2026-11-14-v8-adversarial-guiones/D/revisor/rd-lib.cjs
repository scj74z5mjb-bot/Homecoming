const { chromium } = require('playwright');
const URL0 = 'file:///home/user/Homecoming/app/index.html';
async function abrir() {
  const br = await chromium.launch();
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text().slice(0, 160)); });
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  await pg.goto(URL0); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function' && document.querySelector('#view'), null, { timeout: 60000 });
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async (tb) => { await pg.evaluate(sn => localStorage.setItem(KEY, sn), SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(700);
    await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); }, tb); await pg.waitForTimeout(600); };
  return { br, ctx, pg, err, base };
}
const CUENTA = () => ({ pagos: S.payments.length, fl: fundLog().length, deudas: S.debts.length, anual: (S.yearly || []).length, pro: ((S.pro && S.pro.g) || []).length, saldo: Math.round(S.debts.reduce((a, d) => a + d.balance, 0)) });
module.exports = { abrir, CUENTA };
