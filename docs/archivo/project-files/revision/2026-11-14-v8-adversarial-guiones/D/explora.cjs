const { abrir, ESTADO, TEXTO } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir } = await abrir();
  await ir(); console.log(JSON.stringify(await pg.evaluate(ESTADO)));
  const acc = await pg.evaluate(() => [...document.querySelectorAll('[data-action]')].filter(e => e.checkVisibility()).map(e => e.dataset.action + (e.dataset.l ? ':' + e.dataset.l : '') + ' «' + e.textContent.trim().slice(0, 30) + '»'));
  console.log(acc.join('\n'));
  console.log(await pg.evaluate(() => JSON.stringify({ k: Object.keys(localStorage), onbStep, S: Object.keys(S) })));
  console.log('err', errores); await br.close(); })();
