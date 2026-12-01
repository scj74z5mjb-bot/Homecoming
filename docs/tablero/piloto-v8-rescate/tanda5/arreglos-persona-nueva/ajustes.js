// «Como está» de la moneda: la fila «Moneda» de Ajustes y su hoja, en inglés, por el camino real (engranaje → Currency).
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956, { locale: 'en-US' });
  await C.bienvenida(pg, { lang: 'en', name: 'Jordan', debt: 5632000, pay: 190000, sal: 1428000, day: 1, hw: 40 }); await C.saltarRecorrido(pg);
  const eng = await pg.evaluate(() => [...document.querySelectorAll('header [data-action], .top [data-action], [data-action="settings"]')].map(b => b.dataset.action));
  await pg.click('[data-action="settings"]'); await pg.waitForTimeout(1200);
  const fila = await pg.evaluate(() => { const d = [...document.querySelectorAll('[data-action="cur-sheet"], .door')].find(x => /Currency/.test(x.innerText)); if (!d) return null; d.scrollIntoView({ block: 'center' }); return [d.dataset.action, d.innerText.replace(/\s+/g, ' ')]; });
  await pg.waitForTimeout(400); await pg.screenshot({ path: 'capturas/c-b-en-ajustes.png' });
  await pg.evaluate(() => [...document.querySelectorAll('.door')].find(x => /Currency/.test(x.innerText)).click()); await pg.waitForTimeout(1000);
  const hoja = await pg.evaluate(() => [...document.querySelectorAll('.cur-chips')].map(x => x.closest('div[class*=sheet],section,div').parentElement.innerText.replace(/\s+/g, ' ').slice(0, 200)));
  await pg.screenshot({ path: 'capturas/c-b-en-ajustes-moneda.png' });
  // qué cambia de verdad al tocar «$»: el símbolo y el tope de tasa supuesta (se lee, no se guarda en la captura)
  const antes = await pg.evaluate(() => [S.cur, money(S.debts[0].balance), capRate()]);
  await pg.click('[data-action="currency"][data-c="$"]'); await pg.waitForTimeout(600);
  const despues = await pg.evaluate(() => [S.cur, money(S.debts[0].balance), capRate(), S.debts[0].balance]);
  console.log(JSON.stringify({ eng, fila, hoja, antes, despues, err: pg._err }));
  await br.close(); H.cerrar();
})();
