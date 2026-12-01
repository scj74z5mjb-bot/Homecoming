// Estados de la maqueta de Deudas. Cada uno parte de un ejemplo de la app (loadDemo) y, si hace falta, cambia datos en S (nunca el código).
// Nombres inventados sin marcas (P130). Los ejemplos que ya trae la app no se tocan.
const fs = require('fs'), path = require('path');
const CSS = fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8'), JS = fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8');
const ESTADOS = ['base', 'una', 'ocho', 'pagada', 'no-termina', 'vacio', 'poliza', 'nieve', 'avalancha'];
const OCHO = [
  ['Préstamo para la remodelación de la casa de mi mamá', 'loan', 1116220000, 9, 9800000, 3],
  ['Tarjeta de crédito de la tienda de electrodomésticos', 'card', 845000, 36, 42000, 5],
  ['Préstamo del carro que usamos para trabajar', 'loan', 7400000, 12, 190000, 8],
  ['Tarjeta oro', 'card', 2150000, 34, 98000, 12],
  ['Préstamo personal con la cooperativa del trabajo', 'loan', 3100000, 19, 88000, 15],
  ['Crédito de la mueblería para la sala y el comedor', 'loan', 640000, 30, 36000, 18],
  ['Préstamo de mi hermana', 'loan', 450000, 0, 25000, 22],
  ['Tarjeta', 'card', 1300000, 36, 61000, 27]];
async function poner(pg, st, th) {
  await pg.evaluate(([st, th, OCHO]) => {
    const k = { poliza: 'house', nieve: 'split', avalancha: 'split' }[st] || 'base';
    loadDemo(k); S.theme = th; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true;
    if (st === 'una') { S.debts = S.debts.slice(0, 1); S.payments = S.payments.filter(p => p.debt === S.debts[0].id); }
    if (st === 'ocho') { S.debts = OCHO.map((o, i) => ({ id: 'o' + (i + 1), name: o[0], type: o[1], balance: o[2], apr: o[3], min: o[4], due: o[5], ins: 0 })); S.payments = []; S.budget = OCHO.reduce((a, o) => a + o[4], 0) + 84500; fixCols(S); }
    if (st === 'no-termina') { S.debts[0].balance = 12000000; } // los intereses (unos ₡544,000) pasan el pago de ₡520,000: plan_under
    if (st === 'nieve') S.method = 'snowball';
    if (st === 'avalancha') S.method = 'avalanche';
    save(true); applyTheme(); tab = 'today'; render();
  }, [st, th, OCHO]);
  if (st === 'pagada') { // «Ya pagué» de Tarjeta por el camino real: la hoja, el monto que propone y «Anotar»
    await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(400);
    await pg.evaluate(() => document.querySelector('#view .sw-pay[data-id=d1]').click()); await pg.waitForTimeout(900);
    await pg.evaluate(() => { const b = document.querySelector('#sheet.open [data-action=pay-confirm]'); b.click(); }); await pg.waitForTimeout(1200);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); tab = 'today'; render(); });
  }
  await pg.waitForTimeout(300);
}
async function vacio(pg, th) { // como lib.js: bienvenida completa y «Quitar» la única deuda
  await pg.evaluate(th => { S.theme = th; applyTheme(); }, th);
  const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 4000 });
  await b('Empezar'); await pg.waitForTimeout(700); await b('Saltar'); await pg.waitForTimeout(700);
  await pg.fill('#onbIn', '500000'); await b('Siguiente'); await pg.waitForTimeout(700);
  await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(700);
  await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '24'); await b('Siguiente'); await pg.waitForTimeout(700);
  await pg.click('[data-action=onb-hw] >> nth=0'); await b('Ver mis horas'); await pg.waitForTimeout(2500);
  await b('Entrar'); await pg.waitForTimeout(1500);
  if (await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0)) await pg.evaluate(() => endTour());
  await pg.evaluate(() => { debtRemove(S.debts[0].id); }); await pg.waitForTimeout(600);
  await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => x.innerText.trim() === 'Quitar'); c.click(); });
  await pg.waitForTimeout(1200);
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); });
  if (await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0)) await pg.evaluate(() => endTour());
  await pg.evaluate(() => { S.tips = { today: true, debts: true, savings: true, progress: true }; S.toured = true; save(true); tab = 'today'; render(); });
  await pg.waitForTimeout(600);
}
async function capa(pg) { // la maqueta: siempre cargada; data-reac elige
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
}
// ir a Deudas con la propuesta puesta (null = v8 de hoy), por el botón de la pestaña
async function deudas(pg, reac) {
  await pg.evaluate(r => { if (r) document.documentElement.dataset.reac = r; else delete document.documentElement.dataset.reac; tab = 'today'; render(); }, reac);
  await pg.waitForTimeout(150);
  await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click());
  await pg.waitForTimeout(900);
  await pg.evaluate(() => scrollTo(0, 0));
}
module.exports = { ESTADOS, poner, vacio, capa, deudas };
