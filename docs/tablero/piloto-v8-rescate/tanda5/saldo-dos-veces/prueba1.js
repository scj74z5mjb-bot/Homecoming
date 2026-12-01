// Primera pasada de la capa: ordenada (paso de la pregunta con tres deudas, «sí» a dos) y cómo quedan Hoy y Deudas.
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const DANI = { lang: 'es', name: 'Dani', debt: 2680000, pay: 121000, sal: 520000, day: 30, hw: 40 };
const TRES = [{ t: 'loan', n: 'Préstamo personal', bal: 1800000, unk: true, min: 62000, due: 5 }, { t: 'card', n: 'Tarjeta', bal: 680000, unk: true, min: 34000, due: 20 }, { t: 'cuotas', n: 'Refri', min: 25000, left: 8, due: 10 }];
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956);
  await C.bienvenida(pg, DANI); await C.saltarRecorrido(pg); await H.capa(pg, process.argv[2] || 'o');
  await C.plan(pg, TRES, { hasta: 'paso5', antes: async (pg, i) => { if (process.argv[2] === 'r') { await pg.waitForTimeout(300); if (await pg.isVisible('#sdYa')) await pg.click('#sdYa'); await pg.waitForTimeout(300); await pg.screenshot({ path: `capturas/x-r-form-${i}.png`, fullPage: true }); } } });
  if ((process.argv[2] || 'o') === 'o') {
    await pg.screenshot({ path: 'capturas/x-o-paso.png', fullPage: true });
    await pg.click('.sd-fila[data-n="Préstamo personal"]'); await pg.click('.sd-fila[data-n="Refri"]'); await pg.waitForTimeout(300);
    await pg.screenshot({ path: 'capturas/x-o-paso-marcado.png', fullPage: true });
    await pg.click('.sd-sig'); await pg.waitForTimeout(1200);
  }
  await pg.screenshot({ path: 'capturas/x-paso5.png', fullPage: true });
  await pg.click('#view [data-action="wiz-finish"]'); await pg.waitForTimeout(2500); await C.saltarRecorrido(pg);
  console.log(JSON.stringify(await pg.evaluate(() => ({ E: sdE, debts: S.debts.map(d => [d.name, d.balance, d.type]), pays: S.payments, d1: d1State(S.debts, S.budget).mode, mp: monthPayments().map(x => [x.d.name, x.amount, !!x.paid]) }))));
  await C.irA(pg, 'today'); console.log('HOY', await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 400))); await pg.screenshot({ path: 'capturas/x-hoy.png' });
  await C.irA(pg, 'debts'); console.log('DEUDAS', await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 900))); await pg.screenshot({ path: 'capturas/x-deudas.png', fullPage: true });
  console.log('err', pg._err);
  await br.close(); H.cerrar();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
