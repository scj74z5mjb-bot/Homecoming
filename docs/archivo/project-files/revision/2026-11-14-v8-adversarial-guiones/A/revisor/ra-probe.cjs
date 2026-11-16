const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
(async () => { const br = await chromium.launch(); try {
  const pg = await (await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' })).newPage();
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const ready = () => pg.waitForFunction(() => typeof render === 'function' && typeof onbStep !== 'undefined', null, { timeout: 30000 });
  await pg.goto(APP); await ready(); await pg.waitForTimeout(600);
  const tap = async sel => { const ok = await pg.evaluate(s => { const b = [...document.querySelectorAll(s)].find(b => b.checkVisibility()); if (b) b.click(); return !!b; }, sel); await pg.waitForTimeout(400); return ok; };
  const st = async l => console.log(l, await pg.evaluate(() => ({ step: onbStep, onb: S.onboarded, err: ($('onbErr')||{}).textContent, acts: [...new Set([...document.querySelectorAll('[data-action]')].filter(e=>e.checkVisibility()).map(e=>e.dataset.action))].join(',') })));
  await st('0'); await tap('[data-action=onb-next]'); await st('1'); await pg.fill('#onbName', 'Prueba'); await tap('[data-action=onb-next]'); await st('2');
  await pg.fill('#onbIn', '2000000'); await tap('[data-action=onb-next]'); await st('3');
  await pg.fill('#onbIn', '80000'); await tap('[data-action=onb-next]'); await st('4');
  await pg.fill('#onbIn', '500000'); await pg.fill('#onbDay', '15'); await tap('[data-action=onb-next]'); await st('5');
  await tap('[data-action=onb-hw][data-h="40"]'); await tap('[data-action=onb-next]'); await pg.waitForTimeout(2500); await st('6');
  await tap('[data-action=th-sig]'); await pg.waitForTimeout(1300); await st('7'); await tap('[data-action=onb-finish]'); await pg.waitForTimeout(1500); await st('8');
  await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click()); await pg.waitForTimeout(600);
  console.log(await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(e => e.checkVisibility()).map(e => e.dataset.action + '|' + (e.dataset.id||'') + '|' + e.textContent.trim().slice(0, 40)).join('\n')));
} finally { await br.close(); } })();
