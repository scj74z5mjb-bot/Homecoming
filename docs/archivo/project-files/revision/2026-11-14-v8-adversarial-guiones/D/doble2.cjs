// D · D1: doble clic (ratón) y Enter dos veces (teclado) en «Anotar el pago». Muestra lo guardado: dos pagos iguales y el saldo bajado dos veces.
const { abrir } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async () => { await pg.evaluate(sn => localStorage.setItem(KEY, sn), SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(700); };
  const VER = () => { const g = JSON.parse(localStorage.getItem(KEY)); return { pagos: g.payments.length, ult: g.payments.slice(-2).map(p => p.debt + ' ' + p.date + ' ₡' + p.total), saldos: g.debts.map(d => d.name + ' ' + d.balance) }; };
  for (const modo of ['dblclick', 'enter2', 'espacio2']) {
    await base(); const a = await pg.evaluate(VER);
    await pg.click('#view .pila [data-action=pay]'); await pg.waitForTimeout(800);
    const nombre = await pg.evaluate(() => document.querySelector('#sheet.open h3').textContent);
    if (modo === 'dblclick') await pg.dblclick('#sheet [data-action=pay-confirm]');
    else { await pg.focus('#sheet [data-action=pay-confirm]'); const k = modo === 'enter2' ? 'Enter' : ' '; await pg.keyboard.press(k); await pg.waitForTimeout(120); await pg.keyboard.press(k); }
    await pg.waitForTimeout(1200); const b = await pg.evaluate(VER);
    const toast = await pg.evaluate(() => (document.querySelector('#toast') || {}).innerText || '');
    console.log('\n' + modo + ' en «' + nombre + '»: pagos ' + a.pagos + ' → ' + b.pagos + '\n  saldos antes ' + JSON.stringify(a.saldos) + '\n  saldos después ' + JSON.stringify(b.saldos) + '\n  últimos pagos ' + JSON.stringify(b.ult) + '\n  aviso: ' + toast.replace(/\s+/g, ' '));
  }
  console.log('errores', errores); await br.close(); })();
