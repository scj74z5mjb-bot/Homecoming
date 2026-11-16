// D · reloj del teléfono adelantado (o viaje que cruza la línea de cambio de fecha hacia atrás): se anota «Ya pagué» con el reloj en 1 dic,
// después el reloj vuelve a 14 nov. ¿Qué muestra Hoy? ¿Algo raro? ¿El pago queda «en el futuro»?
const { abrir, URL0 } = require('./lib.cjs');
(async () => { const { br, pg, errores, listo } = await abrir({ time: '2026-12-01T10:00:00-06:00' });
  await pg.goto(URL0); await listo(); await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await pg.reload(); await listo(); await pg.waitForTimeout(800);
  const VER = () => ({ hoy: localISO(), filas: monthPayments().map(x => x.d.name + ' ' + (x.paid ? 'pagado ' + x.paid.date : 'toca ₡' + x.amount)), saldo: S.debts.map(d => d.name + ' ' + d.balance), ult: S.payments.slice(-1).map(p => p.date + ' ₡' + p.total), pila: ((document.querySelector('#view .pila') || {}).innerText || '').replace(/\s+/g, ' ').slice(0, 300) });
  console.log('1 dic, antes:', JSON.stringify(await pg.evaluate(VER)));
  await pg.click('#view .pila [data-action=pay] >> nth=0'); await pg.waitForTimeout(700); await pg.click('#sheet [data-action=pay-confirm]'); await pg.waitForTimeout(1500);
  console.log('1 dic, pagado:', JSON.stringify(await pg.evaluate(VER)));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); await pg.reload(); await listo(); await pg.waitForTimeout(1200);
  const v = await pg.evaluate(VER); console.log('14 nov, recargada:', JSON.stringify(v));
  for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.evaluate(tb => document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(), tb); await pg.waitForTimeout(700);
    const tx = await pg.evaluate(() => document.querySelector('#view').innerText); const m = tx.match(/NaN|undefined|Invalid|Infinity|−\s?\d/); console.log(tb, m ? '<<< «' + tx.slice(Math.max(0, m.index - 50), m.index + 30).replace(/\s+/g, ' ') + '»' : 'sin cifras raras'); }
  await pg.evaluate(() => document.querySelector('#view [data-action=dhist]') && 0); await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click()); await pg.waitForTimeout(500);
  await pg.click('#view [data-action=dhist] >> nth=0'); await pg.waitForTimeout(800); console.log('hoja de la Tarjeta:', (await pg.evaluate(() => document.querySelector('#sheet.open').innerText)).replace(/\s+/g, ' ').slice(0, 500));
  console.log('errores', errores); await br.close(); })();
