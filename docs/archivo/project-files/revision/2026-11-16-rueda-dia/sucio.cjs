// ¿«¿Salir sin guardar?» ya contaba el día tocado antes del arreglo? Toque real: foco en la lista y otro día. Uso: node sucio.cjs <árbol>
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(process.argv[2], 'app/index.html');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME }); const out = {};
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const p = await c.newPage();
  await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); await p.goto(APP); await p.waitForFunction(() => typeof loadDemo === 'function');
  await p.evaluate(() => { loadDemo('base'); S.toured = true; save(); render(); }); await p.waitForTimeout(300);
  for (const [k, go, id] of [['ajustes', "shSetField('pay')", 'sPay'], ['deuda', 'shDebt(S.debts[0].id)', 'dDue']]) {
    await p.evaluate(g => { closeSheet(true); eval(g); }, go); await p.waitForTimeout(600);
    const sinTocar = await p.evaluate(() => shDirty());
    const v = await p.evaluate(id => document.getElementById(id).value, id);
    await p.click('#' + id).catch(() => {}); await p.selectOption('#' + id, v === '7' ? '8' : '7');
    out[k] = { tag: await p.evaluate(id => document.getElementById(id).tagName, id), sin_tocar: sinTocar, tocado: await p.evaluate(() => shDirty()) };
  }
  await b.close(); console.log(JSON.stringify(out));
})();
