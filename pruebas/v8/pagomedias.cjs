// spec 6v8.19 b (Revisión 16 nov, Wil «A» 06:18Z): el seguro del doble clic también frena la respuesta a «¿Pagaste todo lo de … este mes?»
// (data-action=pay-all) que aparece en el mismo lugar del botón «Anotar el pago» (pay-confirm). Antes, el 2.º clic de un doble clic
// contestaba solo «No, me falta pagar» y la persona no veía la pregunta. Basada en el guion medias.cjs de Revisión.
// Casos (demo «base», 2026-11-14, una deuda con plan mayor que su mínimo, se anota el mínimo = pago a medias), a 320, 390 y 440:
//   un_clic (control): 0 pagos y la pregunta abierta
//   dblclick y dos toques a 100 ms: 0 pagos y la pregunta abierta (falla sin el arreglo)
//   control: contestar a propósito después de 900 ms SÍ entra (1 pago y la pregunta cerrada)
// MUTANTE=1 apaga solo la regla nueva (window.__v8DobleClicResp = false): dblclick y dos toques tienen que fallar.
// Uso: cd pruebas && NODE_PATH=$(npm root -g) CHROME=... node v8/pagomedias.cjs
'use strict';
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
let bien = 0, total = 0; const fallas = [];
const ver = (n, ok, d) => { total++; if (ok) bien++; else fallas.push(n); console.log((ok ? '✓ ' : '✗ ') + n + ' · ' + JSON.stringify(d)); };
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [320, 390, 440]) for (const modo of ['un_clic', 'dblclick', 'dos_toques_100ms', 'contestar_despues']) {
    const c = await b.newContext({ viewport: { width: W, height: 844 }, serviceWorkers: 'block' });
    if (process.env.MUTANTE === '1') await c.addInitScript(() => Object.defineProperty(window, '__v8DobleClicResp', { get: () => false, set: () => {} }));
    const p = await c.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); await p.goto(APP); await p.waitForFunction(() => typeof loadDemo === 'function');
    await p.evaluate(() => { loadDemo('base'); S.toured = true; save(); render(); }); await p.waitForTimeout(300);
    const el = await p.evaluate(() => { const ym = localISO().slice(0, 7); const r = monthPayments().find(x => !x.paid && !x.d.gone && Math.round(x.plan || 0) - Math.ceil(dueMin(monthBase([x.d], ym)[0])) >= 2); if (!r) return null; return { id: r.d.id, monto: Math.ceil(dueMin(monthBase([r.d], ym)[0])), plan: Math.round(r.plan) }; });
    if (!el) { ver(`${W} ${modo}: hay una deuda con pago a medias en el demo`, false, null); await c.close(); continue; }
    await p.evaluate(id => shPay(id), el.id); await p.waitForTimeout(700);
    const campo = await p.evaluate(() => { const e = document.querySelector('#sheet input[inputmode=decimal], #sheet input[data-amt]'); return e ? e.id : null; });
    await p.fill('#' + campo, String(el.monto)); await p.waitForTimeout(200);
    const n0 = await p.evaluate(() => S.payments.length);
    const bt = p.locator('#sheet [data-action=pay-confirm]');
    if (modo === 'dblclick') await bt.dblclick();
    else if (modo === 'dos_toques_100ms') { const r = await bt.boundingBox(); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); await p.waitForTimeout(100); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); }
    else await bt.click();
    await p.waitForTimeout(900);
    let r = await p.evaluate(n0 => ({ pagos_nuevos: S.payments.length - n0, pregunta_abierta: !!document.querySelector('#sheet.open [data-action=pay-all]') }), n0);
    if (modo === 'contestar_despues') {
      const pre = r; await p.locator('#sheet [data-action=pay-all]').last().click(); await p.waitForTimeout(900);
      r = await p.evaluate(n0 => ({ pagos_nuevos: S.payments.length - n0, pregunta_abierta: !!document.querySelector('#sheet.open [data-action=pay-all]') }), n0);
      ver(`${W} control: contestar a propósito a los 900 ms entra`, pre.pregunta_abierta && r.pagos_nuevos === 1 && !r.pregunta_abierta, { pre, r });
    } else ver(`${W} ${modo}: 0 pagos y la pregunta a la vista`, r.pagos_nuevos === 0 && r.pregunta_abierta, { el, ...r });
    ver(`${W} ${modo}: sin errores`, !err.length, err.slice(0, 2));
    await c.close();
  }
  await b.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · el doble clic no contesta «¿Pagaste todo?» (spec 6v8.19 b)`);
  process.exit(fallas.length ? 1 : 0);
})();
