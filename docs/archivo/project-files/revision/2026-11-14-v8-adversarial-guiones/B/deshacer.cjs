// Punto 5: después de restaurar un respaldo raro, ¿se puede volver atrás? «Quitar» con ids repetidos, «Deshacer el último pago», «Borrar todo», y el ida y vuelta del respaldo real.
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname; const out = {};
(async () => { const br = await L.chromium.launch(); const { ctx, pg, errs } = await L.nuevo(br); await L.sembrar(pg, 'cards');
  const SNAP = await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
  const reset = async () => { await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, SNAP); await L.recargar(pg); };
  // a) ids repetidos: quitar la segunda deuda
  await reset(); await L.restaurar(pg, W + '/f/raros/ids_repetidos.json'); await L.recargar(pg);
  out.a_antes = await pg.evaluate(() => S.debts.map(d => d.id + ':' + d.name));
  await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(400);
  const nombre2 = await pg.evaluate(() => S.debts[1].name);
  await pg.evaluate(() => { closeSheet(true); shDebt(S.debts[1].id); }); await pg.waitForTimeout(500);
  out.a_hojaAbreLaQueToque = await pg.evaluate(n => (document.querySelector('#dName') || {}).value === n, nombre2);
  out.a_hojaMuestra = await pg.evaluate(() => (document.querySelector('#dName') || {}).value);
  await pg.click('#sheet.open [data-action=debt-remove]'); await pg.waitForTimeout(400); out.a_pregunta = await pg.evaluate(() => document.getElementById('confirmText').textContent); await pg.click('#confirmYes'); await pg.waitForTimeout(700);
  out.a_despues = await pg.evaluate(() => S.debts.map(d => d.id + ':' + d.name)); await L.recargar(pg); out.a_alRecargar = await pg.evaluate(() => S.debts.length);
  // b) restaurar no tiene «Deshacer»: buscar un botón así en el aviso y en Ajustes
  await reset(); await L.restaurar(pg, W + '/f/raros/pagos_huerfanos.json');
  out.b_avisoTieneBoton = await pg.evaluate(() => !!document.querySelector('#toast button,#toast [data-action]'));
  out.b_haciaAtrasPosible = await pg.evaluate(() => [...document.querySelectorAll('[data-action]')].map(e => e.dataset.action).filter(a => /undo|restore-back|deshacer/.test(a)));
  // «Deshacer el último pago» deshace un pago del archivo, no algo tuyo
  out.b_ultimoPagoDelArchivo = await pg.evaluate(() => JSON.stringify(S.payments[S.payments.length - 1]).slice(0, 120));
  // c) Borrar todo después del archivo raro
  await pg.locator('[data-action=settings]:visible').first().click(); await pg.waitForTimeout(500);
  await pg.locator('.aj-grupo[data-g=datos] .aj-rot').first().click().catch(() => {}); await pg.waitForTimeout(300);
  await pg.locator('[data-action=reset]').first().click(); await pg.waitForTimeout(400); out.c_pregunta = await pg.evaluate(() => document.getElementById('confirmText').textContent);
  await pg.click('#confirmYes'); await pg.waitForTimeout(800); await L.recargar(pg);
  out.c_alRecargar = await pg.evaluate(() => ({ onb: onb(), debts: S.debts.length, payments: S.payments.length, guardado: localStorage.getItem('homecoming.v7.proto') }));
  // d) ida y vuelta del respaldo real (cuotas): restaurar y volver a descargar
  for (const f of ['v8_cuotas', 'v8_cards', 'old_1d030a22_cuotas', 'old_ccc7fa15__init']) {
    await reset(); await L.restaurar(pg, W + '/f/' + f + '.json'); await L.recargar(pg);
    const [dl] = await Promise.all([pg.waitForEvent('download'), pg.evaluate(() => bkDownload())]); const fn = W + '/f/vuelta_' + f + '.json'; await dl.saveAs(fn);
    const A = JSON.parse(fs.readFileSync(W + '/f/' + f + '.json', 'utf8')), B = JSON.parse(fs.readFileSync(fn, 'utf8'));
    const dif = []; const cmp = (a, b, p) => { if (JSON.stringify(a) === JSON.stringify(b)) return; if (a && b && typeof a === 'object' && typeof b === 'object') { for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) cmp(a[k], b[k], p + '.' + k); } else dif.push(p + ': ' + JSON.stringify(a) + ' → ' + JSON.stringify(b)); };
    for (const k of new Set([...Object.keys(A), ...Object.keys(B)])) if (!['bkAt', 'nudge', 'demoSig'].includes(k)) cmp(A[k], B[k], k);
    out['d_' + f] = dif.slice(0, 12); out['d_' + f + '_n'] = dif.length; }
  out.errores = errs;
  console.log(JSON.stringify(out, null, 1)); fs.writeFileSync(W + '/deshacer.json', JSON.stringify(out, null, 1)); await ctx.close(); await br.close(); })();
