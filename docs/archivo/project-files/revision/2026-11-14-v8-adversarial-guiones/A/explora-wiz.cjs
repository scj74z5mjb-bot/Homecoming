const L = require('./lib.cjs');
(async () => { const br = await L.chromium.launch(); const pg = await L.abrir(br);
  const snap = await L.sembrar(pg, 'base'); await L.restaurar(pg, snap);
  const dump = async l => console.log('==', l, JSON.stringify(await pg.evaluate(() => { const v = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0;
    return { step: typeof wiz !== 'undefined' && wiz ? wiz.step : null, in: [...document.querySelectorAll('input,select,textarea')].filter(v).map(e => e.id + '=' + e.value), b: [...document.querySelectorAll('[data-action]')].filter(v).map(e => e.dataset.action + '|' + e.textContent.trim().slice(0, 25)), err: (document.querySelector('#wErr,.onb-err') || {}).textContent }; })));
  const acc = await pg.evaluate(() => [...document.querySelectorAll('[data-action=wiz-open]')].map(e => e.outerHTML.slice(0, 120)));
  console.log('wiz-open', acc);
  for (const tb of ['today', 'debts', 'savings', 'progress']) { await L.irTab(pg, tb); console.log(tb, await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=wiz-open]')].length)); }
  await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(800); await dump('abierto');
  for (let i = 0; i < 9; i++) {
    const vals = { wName: 'Tarjeta Q', wBal: '300000', wApr: '40', wMin: '20000', wDue: '12', wBudget: '50000', wFund: '10000' };
    for (const [k, v] of Object.entries(vals)) { if (await pg.$('#' + k + ':visible')) await pg.fill('#' + k, v).catch(() => {}); }
    const a = await pg.evaluate(() => { const v = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0; const b = [...document.querySelectorAll('[data-action=wiz-next],[data-action=wiz-pre],[data-action=wiz-choose],[data-action=wiz-finish]')].filter(v)[0]; if (b) { b.click(); return b.dataset.action + (b.dataset.m ? b.dataset.m : ''); } return null; });
    await pg.waitForTimeout(900); await dump('tras ' + a);
  }
  console.log(pg._err); await br.close(); })();
