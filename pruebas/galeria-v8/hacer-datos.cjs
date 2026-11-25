// Galería de estados de la v8 · hace los datos fijos de cada estado (datos/<id>.json) UNA vez, desde la app, con el reloj fijo.
// Después quedan quietos en git: la galería siempre usa los mismos números aunque los ejemplos de la app cambien.
// Volver a correrlo solo si cambia la forma de los datos de la app (y revisar el diff de datos/ antes de subir).
// Uso (desde pruebas/galeria-v8/): NODE_PATH=$(npm root -g) node hacer-datos.cjs   (SOLO=base,pro para algunos)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const { abrir, KEY, RELOJ } = require('./comun.cjs'); const { ESTADOS } = require('./catalogo.cjs');
const SALIDA = path.join(__dirname, 'datos');
const SOLO = (process.env.SOLO || '').split(',').filter(Boolean);

// sin marcas (P130): los nombres de los ejemplos de la app que son marcas se cambian por nombres comunes
const SIN_MARCA = { 'Préstamo Popular': 'Préstamo personal', 'Tarjeta Credix': 'Tarjeta', 'Celular en Gollo': 'Celular a cuotas', 'Riteve': 'Revisión técnica' }; // Riteve es una empresa, no el trámite (revisión 14 nov)
// gastos de los grupos en noviembre 2026 (el reloj es el 11 nov), comercios sin marca
const GASTOS = [['x1', '2026-11-02', 20000, 'comida', 'SUPER'], ['x2', '2026-11-04', 35000, 'comida', 'FERIA'], ['x3', '2026-11-06', 12000, 'comida', ''],
  ['x4', '2026-11-01', 150000, 'casa', 'ALQUILER'], ['x5', '2026-11-03', 9000, 'pasajes', ''], ['x6', '2026-11-05', 8000, 'familia', ''],
  ['x7', '2026-11-07', 25000, 'gustos', 'CINE'], ['x8', '2026-11-08', 15000, 'otros', 'CAFE'], ['x9', '2026-11-09', 5000, 'otros', ''],
  ['x10', '2026-11-10', 7000, 'otros', 'ZAPATERIA'], ['x11', '2026-11-10', 18000, 'comida', 'PULPERIA']]
  .map(([id, d, a, k, m]) => ({ id, d, a, k, m, src: 'mano' }));
const GRUPOS = [['casa', 300000, 'dorado'], ['comida', 250000, 'verde'], ['pasajes', 100000, 'celeste'], ['familia', 60000, 'rosado'], ['gustos', 90000, 'violeta']]
  .map(([id, a, c]) => ({ id, n: '', a, c }));

const limpiar = S => { S = JSON.parse(JSON.stringify(S)); delete S.theme; S.toured = true; delete S.demo; delete S.demoSig;
  (S.debts || []).concat(S.yearly || []).forEach(d => { if (SIN_MARCA[d.name]) d.name = SIN_MARCA[d.name]; }); return S; };
const dividir = (S, k) => { const r = x => Math.round(x / k * 100) / 100; S = JSON.parse(JSON.stringify(S)); S.cur = '$';
  for (const c of ['salary', 'essentials', 'budget']) S[c] = r(S[c]);
  S.debts.forEach(d => { d.balance = r(d.balance); d.min = r(d.min); d.ins = r(d.ins || 0); });
  S.payments.forEach(p => { p.total = r(p.total); p.interest = r(p.interest); p.ins = r(p.ins || 0); });
  S.fund.balance = r(S.fund.balance); S.fund.monthly = r(S.fund.monthly); (S.fund.log || []).forEach(l => { l.amount = r(l.amount); });
  S.yearly.forEach(y => { y.amount = r(y.amount); }); return S; };

// la bienvenida de verdad, con los toques de una persona (como vacio() de v8/sinperdidas.cjs)
async function bienvenida(br) {
  const pg = await abrir(br, { datos: null, tema: 'light' });
  const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 5000 });
  const L = m => process.env.DEBUG && console.log('bienvenida:', m);
  L('abierta'); await b('Empezar'); await pg.waitForTimeout(500); L('empezar'); await b('Saltar'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '500000'); await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '1450000'); await pg.selectOption('#onbDay', '24'); await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.click('[data-action=onb-hw] >> nth=0'); await b('Ver mis horas'); await pg.waitForTimeout(2500);
  await pg.click('[data-action=th-sig]'); await pg.waitForTimeout(2500);
  L('horas'); await pg.click('[data-action=onb-finish]'); await pg.waitForTimeout(2500); L('entró');
  await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0) endTour(); }); await pg.waitForTimeout(400);
  const faltan = await pg.evaluate(() => JSON.parse(JSON.stringify(S)));
  await pg.evaluate(() => { debtRemove(S.debts[0].id); }); await pg.waitForTimeout(500); // debtRemove devuelve la promesa de la confirmación: no se espera
  await pg.evaluate(() => { const c = document.querySelector('#confirm.open [data-action=confirm-yes]'); if (c) c.click(); }); await pg.waitForTimeout(900);
  const sin = await pg.evaluate(() => JSON.parse(JSON.stringify(S)));
  if (pg._err.length) throw new Error('errores en la bienvenida: ' + pg._err.join(' | '));
  await pg.context().close();
  if (faltan.debts.length !== 1 || sin.debts.length !== 0) throw new Error('la bienvenida no dejó lo esperado');
  return { faltan, sin };
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const pg = await abrir(br, { datos: null, tema: 'light' });
  const demo = async k => pg.evaluate(k => JSON.parse(JSON.stringify(demoData(k))), k);
  const base = limpiar(await demo('base'));
  const pro = Object.assign(JSON.parse(JSON.stringify(base)), { pro: { on: true, g: GASTOS, q: { on: true, a: 725000 }, grp: GRUPOS } /* q: cobra por quincena (₡725,000 la primera), para que salga la hoja de la quincena */ });
  const v = await bienvenida(br);
  const tarde = JSON.parse(fs.readFileSync(path.join(__dirname, '../k6/h9dolar/casos.json'), 'utf8')).spec_ejemplos.find(c => c.nombre === 'mas_tarde_colones').entrada;
  const D = {
    'faltan-de-anotar': limpiar(v.faltan),
    'sin-datos': limpiar(v.sin),
    base,
    pro,
    // sin los pagos de base: eran de las deudas d1 a d3, que aquí no están, y salían como «Deuda que quitaste» (Revisión, 25 nov, G3)
    'mas-tarde': limpiar(Object.assign(JSON.parse(JSON.stringify(base)), { salary: tarde.salary, budget: tarde.budget, debts: tarde.debts, payments: [] })),
    'pro-apagado': Object.assign(JSON.parse(JSON.stringify(pro)), { pro: Object.assign({}, pro.pro, { on: false }) }),
    'no-alcanza': limpiar(await demo('tight')),
    cuotas: limpiar(await demo('cuotas')),
    'ahorro-0': Object.assign(JSON.parse(JSON.stringify(base)), { fund: { balance: 0, monthly: 0, log: [] } }),
    'fila-mayor': Object.assign(JSON.parse(JSON.stringify(base)), { essentials: 1600000 }),
    terminadas: (() => { const s = JSON.parse(JSON.stringify(base)); s.debts.forEach(d => { d.balance = 0; }); return s; })(),
    ingles: Object.assign(JSON.parse(JSON.stringify(base)), { lang: 'en' }),
    dolares: dividir(base, 500),
    hipoteca: limpiar(await demo('house')),
    'muchas-deudas': limpiar(await demo('small')),
    'cuatro-deudas': limpiar(await demo('cards')),
    'dos-caminos': limpiar(await demo('split')),
    'error-no-guarda': base,
  };
  await pg.context().close(); await br.close();
  fs.mkdirSync(SALIDA, { recursive: true });
  for (const e of ESTADOS) {
    if (SOLO.length && !SOLO.includes(e.id)) continue;
    let o;
    if (e.id === 'primer-uso') o = { id: e.id, nada: true };
    else if (e.id === 'error-datos-rotos') o = { id: e.id, crudo: '{"lang":"es","debts":[{"id":"d1","name":"Tarjeta","balance":6200' };
    else if (D[e.id]) o = { id: e.id, S: D[e.id] };
    else throw new Error('falta cómo hacer los datos de ' + e.id);
    o.reloj = RELOJ; o.llave = KEY;
    fs.writeFileSync(path.join(SALIDA, e.id + '.json'), JSON.stringify(o, null, 1) + '\n');
    console.log('datos/' + e.id + '.json');
  }
})().catch(e => { console.error(e); process.exit(1); });
