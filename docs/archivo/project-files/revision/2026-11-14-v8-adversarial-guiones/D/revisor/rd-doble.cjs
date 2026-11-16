// Revisor D · ¿qué otros botones de guardar duplican con doble clic? (amplía D1 a deuda nueva, gasto anual nuevo, PRO a mano)
const { abrir, CUENTA } = require('./rd-lib.cjs');
(async () => { const { br, pg, err, base } = await abrir();
  const CASOS = [
    { n: 'Agregar deuda nueva', tab: 'debts', abrir: () => pg.evaluate(() => shDebt('')), llenar: async () => { await pg.fill('#dName', 'Prueba RD'); if (await pg.locator('#dBal').count()) await pg.fill('#dBal', '100000'); if (await pg.locator('#dApr').count()) await pg.fill('#dApr', '30'); await pg.fill('#dMin', '10000'); }, btn: '#sheet [data-action=debt-save]', k: 'deudas' },
    { n: 'Gasto anual nuevo', tab: 'savings', abrir: () => pg.evaluate(() => shYearly('')), llenar: async () => { await pg.fill('#yName', 'Marchamo RD'); await pg.fill('#yAmt', '120000'); }, btn: '#sheet [data-action=yearly-save]', k: 'anual' },
    { n: 'PRO anotar a mano', tab: 'savings', abrir: () => pg.evaluate(() => shHand()), llenar: async () => { await pg.fill('#pfAmt', '5000'); }, btn: '#sheet [data-action=pf-hand-add]', k: 'pro' },
    { n: 'Ya pagué (control)', tab: 'today', abrir: () => pg.click('#view .pila [data-action=pay]'), llenar: null, btn: '#sheet [data-action=pay-confirm]', k: 'pagos' },
  ];
  for (const c of CASOS) for (const modo of ['dblclick', 'tap2-100']) {
    await base(c.tab); const e0 = err.length;
    try { await c.abrir(); await pg.waitForTimeout(700); if (c.llenar) await c.llenar(); } catch (e) { console.log(c.n, 'NO SE PUDO ABRIR', String(e.message).slice(0, 120)); continue; }
    const a = await pg.evaluate(CUENTA); const bb = await pg.locator(c.btn).boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    if (modo === 'dblclick') await pg.mouse.dblclick(x, y); else { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(100); await pg.touchscreen.tap(x, y); }
    await pg.waitForTimeout(1500); const b = await pg.evaluate(CUENTA);
    const d = b[c.k] - a[c.k];
    console.log(c.n, '|', modo, '|', c.k, a[c.k], '→', b[c.k], d > 1 ? '<<< DOBLE' : '', err.length > e0 ? 'errores: ' + err.slice(e0).join(' | ') : '');
  }
  await br.close(); })();
