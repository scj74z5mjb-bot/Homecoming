// Exploración: el caso de Dani por el camino real, imprimiendo cada paso de Armá tu plan.
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const ver = async (pg, n) => console.log(n, await pg.evaluate(() => JSON.stringify({ st: typeof wiz !== 'undefined' && wiz ? wiz.step : null, txt: document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 700), acts: [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action + ':' + b.innerText.trim().replace(/\s+/g, ' ').slice(0, 26)), ins: [...document.querySelectorAll('#view input')].filter(b => b.offsetParent).map(i => i.id + '=' + i.value) })));
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956);
  await C.bienvenida(pg, { lang: 'es', name: 'Dani', debt: 1800000, pay: 62000, sal: 520000, day: 30, hw: 40 }); await C.saltarRecorrido(pg);
  console.log('hoy0', await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' ')));
  await pg.click('#stepsCard .step'); await pg.waitForTimeout(1500); await ver(pg, 'w0');
  await pg.click('[data-action="wiz-next"]'); await pg.waitForTimeout(1200);
  await pg.click('[data-action="wiz-type"][data-v="loan"]'); await pg.waitForTimeout(300);
  await pg.click('#wName'); await pg.keyboard.type('Préstamo personal');
  await pg.click('#wBal'); await pg.keyboard.type('1800000');
  await pg.click('#wUnk'); await pg.waitForTimeout(200);
  await pg.click('#wMin'); await pg.keyboard.type('62000');
  await pg.click('#wDue'); await pg.keyboard.type('5'); await ver(pg, 'w1');
  await pg.click('[data-action="wiz-next"]'); await pg.waitForTimeout(1200); await ver(pg, 'w2');
  for (let i = 0; i < 6; i++) {
    const a = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action); return b; });
    const nx = a.includes('wiz-finish') ? 'wiz-finish' : a.includes('wiz-next') ? 'wiz-next' : a.includes('wiz-skip') ? 'wiz-skip' : null; if (!nx) break;
    await pg.click(`#view [data-action="${nx}"]`); await pg.waitForTimeout(1300); await ver(pg, 'w' + (3 + i) + ' tras ' + nx);
    if (nx === 'wiz-finish') break;
  }
  await pg.waitForTimeout(1500);
  console.log('fin', await pg.evaluate(() => JSON.stringify({ tab, wiz: typeof wiz !== 'undefined' && !!wiz, debts: S.debts.map(d => [d.name, d.balance, d.apr, d.min, d.due, d.b0]), pays: S.payments, budget: S.budget, nudge: S.nudge, body: document.body.innerText.replace(/\s+/g, ' ').slice(0, 500) })));
  await pg.screenshot({ path: 'capturas/x-fin.png' });
  console.log('err', pg._err);
  await br.close(); H.cerrar();
})();
