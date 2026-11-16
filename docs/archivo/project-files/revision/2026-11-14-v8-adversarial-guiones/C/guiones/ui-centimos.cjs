// C1/C2 · ¿una persona puede escribir céntimos desde la pantalla? Escribe «620000.60» en Saldo de la Tarjeta (Cambiar) y «0.60» en Ahorro › Agregué,
// con teclado (fill + tocar Guardar), y lee lo que quedó guardado y lo que se ve. Uso: NODE_PATH=$(npm root -g) node ui-centimos.cjs
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.goto('file://' + APP); await listo(); await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(500);
  await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500);
  await pg.evaluate(() => shDebt('d1')); await pg.waitForTimeout(600);
  await pg.fill('#dBal', ''); await pg.type('#dBal', '620000.60'); const visto = await pg.inputValue('#dBal');
  await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(900);
  const saldo = await pg.evaluate(() => S.debts.find(d => d.id === 'd1').balance);
  await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} });
  await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(500);
  const f0 = await pg.evaluate(() => S.fund.balance);
  await pg.evaluate(() => shFund('add')); await pg.waitForTimeout(500); await pg.type('#fAmt', '0.60'); await pg.click('#sheet [data-action=fund-save]'); await pg.waitForTimeout(900);
  const f1 = await pg.evaluate(() => S.fund.balance);
  await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} });
  await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(700);
  const deudas = await pg.evaluate(() => ({ total: document.querySelector('#totalCard .big').textContent.trim(), filas: [...document.querySelectorAll('#dList .rc-parada')].map(f => [f.querySelector('.rc-nombre').textContent.trim(), f.querySelector('.amt').textContent.trim()]) }));
  console.log(JSON.stringify({ campoSaldoMuestra: visto, saldoGuardado: saldo, ahorroAntes: f0, ahorroDespues: f1, deudas, errores: errs }, null, 1));
  await br.close();
})();
