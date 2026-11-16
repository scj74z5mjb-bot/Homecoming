// D · cambios a mitad de mes: con el pago de la Tarjeta ya anotado este mes, (A) subir el saldo, (B) cambiar la tasa, (C) quitarla;
// (D) el 30 de noviembre agregar una deuda que se paga el 15 y otra el 31. Muestra las filas del mes, la tarjeta de pagos de Hoy y busca cifras raras.
const { abrir, URL0 } = require('./lib.cjs');
const FILAS = () => monthPayments().map(x => ({ n: x.d.name, paid: x.paid ? x.paid.date : null, amount: x.amount, part: x.part, plan: x.plan, gone: !!x.d.gone }));
const HOY = () => { const p = document.querySelector('#view .pila'); return (p ? p.innerText : document.querySelector('#view').innerText).replace(/\s+/g, ' ').slice(0, 400); };
const MALO = /NaN|undefined|Invalid|Infinity|−₡|-₡/;
(async () => { const { br, pg, errores, listo } = await abrir({ time: process.env.T || '2026-11-14T10:00:00-06:00' });
  await pg.goto(URL0); await listo(); await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async () => { await pg.evaluate(sn => { localStorage.clear(); localStorage.setItem(KEY, sn); }, SNAP); await pg.reload(); await listo(); await pg.waitForTimeout(800); };
  const pagar = async () => { await pg.click('#view .pila [data-action=pay] >> nth=0'); await pg.waitForTimeout(700); const n = await pg.evaluate(() => document.querySelector('#sheet.open h3').textContent); await pg.click('#sheet [data-action=pay-confirm]'); await pg.waitForTimeout(1200); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); return n; };
  const editar = async (cambios) => { await pg.evaluate(() => shDebt(S.debts.find(d => d.name === 'Tarjeta').id)); await pg.waitForTimeout(700); for (const [s, v] of cambios) await pg.fill(s, v); await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1200); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); };
  const mira = async (et) => { await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=today]').click()); await pg.waitForTimeout(900);
    const f = await pg.evaluate(FILAS), h = await pg.evaluate(HOY), tx = await pg.evaluate(() => document.querySelector('#view').innerText); const m = tx.match(MALO);
    console.log('  ' + et + '\n    filas ' + JSON.stringify(f) + '\n    Hoy: ' + h + (m ? '\n    <<< raro: «' + tx.slice(Math.max(0, m.index - 40), m.index + 30).replace(/\s+/g, ' ') + '»' : '')); return { f, h }; };
  console.log('A · pagar y subir el saldo'); await base(); console.log('  pagué «' + await pagar() + '»'); await mira('después del pago'); await editar([['#dBal', '900000']]); const a1 = await mira('después de subir el saldo a ₡900.000');
  await pg.reload(); await listo(); await pg.waitForTimeout(800); const a2 = await mira('recargada'); if (JSON.stringify(a1.f) !== JSON.stringify(a2.f)) console.log('  <<< las filas cambian al recargar');
  console.log('B · pagar y cambiar la tasa'); await base(); await pagar(); await editar([['#dApr', '52']]); await mira('después de la tasa 52 %');
  console.log('C · pagar y quitar la deuda'); await base(); await pagar(); await pg.evaluate(() => { debtRemove(S.debts.find(d => d.name === 'Tarjeta').id); }); await pg.waitForTimeout(500); await pg.click('#confirm.open [data-action=confirm-yes]'); await pg.waitForTimeout(1200); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); });
  await mira('después de quitarla'); console.log('    pagos guardados', await pg.evaluate(() => S.payments.length), 'deudas', await pg.evaluate(() => S.debts.map(d => d.name).join(',')));
  console.log('D · agregar deudas nuevas (hoy ' + await pg.evaluate(() => localISO()) + ')'); await base();
  for (const [nom, dia] of [['Nueva15', '15'], ['Nueva31', '31']]) { await pg.evaluate(() => shDebt('')); await pg.waitForTimeout(700);
    const ids = await pg.evaluate(() => [...document.querySelectorAll('#sheet input')].map(i => i.id).join(',')); 
    await pg.fill('#dName', nom); if (await pg.locator('#dBal').count()) await pg.fill('#dBal', '200000'); if (await pg.locator('#dApr').count()) await pg.fill('#dApr', '30'); await pg.fill('#dMin', '20000'); if (await pg.locator('#dDue').count()) await pg.fill('#dDue', dia);
    await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1200); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); if (typeof wiz !== 'undefined' && wiz) { wiz = null; render(); } }); console.log('  campos de la hoja: ' + ids); }
  await mira('con Nueva15 y Nueva31');
  const icsN = await pg.evaluate(() => (remindersICS(false) || '').split('BEGIN:VEVENT').slice(1).filter(e => /Nueva/.test(e)).map(e => (e.match(/DTSTART[^:]*:(\d{8})/) || [])[1] + ' ' + (e.match(/RRULE:([^\r\n]*)/) || [])[1]));
  console.log('  ics de las nuevas:', JSON.stringify(icsN));
  console.log('errores', errores); await br.close(); })();
