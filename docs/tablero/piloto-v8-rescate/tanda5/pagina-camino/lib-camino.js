// Estados para las dos preguntas del camino (orden de las paradas y plegado). Datos inventados, sin marcas, montos creíbles.
const path = require('path'); const R = path.join(__dirname, '..', 'reacomodo-deudas'); const L = require(R + '/lib'), E = require(R + '/estados');
// «dos-ordenes»: tres deudas, «la más cara primero». Lo de más va a la tarjeta (36 %), pero el préstamo de la asociación termina antes con su propia cuota.
const TRES = [['Tarjeta', 'card', 2100000, 36, 84000, 5], ['Préstamo de la asociación', 'loan', 1800000, 9, 163000, 15], ['Carro', 'loan', 6400000, 12, 190000, 22]];
async function dosOrdenes(pg, th) {
  await E.poner(pg, 'base', th);
  await pg.evaluate(TRES => { S.debts = TRES.map((o, i) => ({ id: 'q' + (i + 1), name: o[0], type: o[1], balance: o[2], apr: o[3], min: o[4], due: o[5], ins: 0 })); S.payments = []; S.method = 'avalanche'; S.budget = TRES.reduce((a, o) => a + o[4], 0) + 40000; fixCols(S); save(true); tab = 'today'; render(); }, TRES);
  await pg.waitForTimeout(300);
}
async function ochoReal(pg, th) { // las ocho de estados.js con la primera en un monto creíble (como pagina-deudas/capturar.js)
  await E.poner(pg, 'ocho', th);
  await pg.evaluate(() => { const d = S.debts[0]; d.balance = 11620000; d.min = 148000; S.budget = S.debts.reduce((a, x) => a + x.min, 0) + 84500; save(true); render(); });
  await pg.waitForTimeout(300);
}
// ir a Deudas con el camino y las variantes: orden 'lista' | null, plegar true | false
async function camino(pg, orden, plegar) {
  await pg.evaluate(([o, p]) => { const H = document.documentElement; H.dataset.reac = 'camino'; if (o) H.dataset.reacOrden = o; else delete H.dataset.reacOrden; if (p) H.dataset.reacPlegar = '1'; else delete H.dataset.reacPlegar; tab = 'today'; render(); }, [orden, plegar]);
  await pg.waitForTimeout(150);
  await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click()); await pg.waitForTimeout(900);
}
const paradas = pg => pg.evaluate(() => [...document.querySelectorAll('#view .rc-ruta .rc-parada:not(.rc-pliegue)')].map(f => { const id = f.dataset.id || (f.querySelector('[data-id]') || { dataset: {} }).dataset.id, d = S.debts.find(z => z.id === id); return { id, n: d && d.name, visible: f.getBoundingClientRect().height > 0, va: !!f.querySelector('.rc-va') || f.classList.contains('rc-va') }; }));
module.exports = { L, E, dosOrdenes, ochoReal, camino, paradas, TRES };
