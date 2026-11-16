// Revisor A · A2: «Agregué a mi ahorro» con N cifras (pegadas). ¿Desde cuántas cifras se pierde el ahorro al recargar?
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
(async () => { const br = await chromium.launch(); try {
  for (const n of [20, 100, 306, 307, 308]) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    const ready = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
    await pg.goto(APP); await ready(); await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await pg.reload(); await ready(); await pg.waitForTimeout(600);
    const antes = await pg.evaluate(() => S.fund.balance);
    await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=progress]').click()); await pg.waitForTimeout(500);
    const abrio = await pg.evaluate(() => { const b = [...document.querySelectorAll('[data-action=fund][data-k=add]')].find(e => e.checkVisibility()); if (b) b.click(); return !!b; }); await pg.waitForTimeout(500);
    await pg.fill('#fAmt', '9'.repeat(n)); const campo = (await pg.inputValue('#fAmt')).length;
    await pg.evaluate(() => [...document.querySelectorAll('#sheet [data-action=fund-save]')].find(e => e.checkVisibility()).click()); await pg.waitForTimeout(800);
    const tras = await pg.evaluate(() => ({ bal: S.fund.balance, toast: (document.querySelector('.toast,#toast') || {}).textContent }));
    await pg.reload(); await ready(); await pg.waitForTimeout(500);
    const rec = await pg.evaluate(() => ({ bal: S.fund.balance, ls: (localStorage.getItem(Object.keys(localStorage).find(k => /homecoming|hc/i.test(k)) || '') || '').match(/"fund":\{"balance":[^,]*/)?.[0] }));
    console.log(JSON.stringify({ cifras: n, abrio, campoLetras: campo, antes, tras, recargado: rec }).slice(0, 400)); await ctx.close();
  }
} finally { await br.close(); } })();
