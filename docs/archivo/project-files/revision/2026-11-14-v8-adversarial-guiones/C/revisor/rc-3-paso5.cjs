// C3 con datos propios: ejemplo «cuotas», «Ya pagué» a medias en Lentes (₡10,000 de ₡25,000) por la interfaz, respuesta «No» a «¿Pagaste todo?».
// Después Deudas › Revisar mi plan › Siguiente ×3 › mismo orden › paso 5. Lee lo que se VE (innerText, sin movimiento reducido, tras 2.5 s).
const { abrir, recargar, m } = require('./rc-lib.cjs');
const ID = process.env.ID || 'k5', MONTO = process.env.MONTO || '10000';
(async () => {
  const { br, pg, errs, listo } = await abrir(); const log = [];
  try {
    await pg.evaluate(() => { loadDemo('cuotas'); S.toured = true; save(true); }); await recargar(pg, listo);
    const cerrar = async () => { for (let k = 0; k < 3; k++) { const c = pg.locator('#sheet [data-action=close]:visible, #sheet [data-action=full-back]:visible'); if (!(await c.count())) break; await c.first().click(); await pg.waitForTimeout(800); } };
    const pagar = async (id, monto, resp) => { await pg.click('nav [data-action=tab][data-tab=today]').catch(() => {}); await pg.waitForTimeout(700);
      await pg.click('#view [data-action=month]'); await pg.waitForTimeout(900);
      await pg.click(`#payList .mp-row[data-id="${id}"] [data-action=mp-pick]`); await pg.waitForTimeout(500);
      await pg.locator('#sheet [data-action=pay]:visible').first().click(); await pg.waitForTimeout(1000);
      await pg.fill('#pTotal', ''); await pg.type('#pTotal', monto); await pg.waitForTimeout(300);
      await pg.click('#sheet [data-action=pay-confirm]'); await pg.waitForTimeout(1000);
      if (await pg.locator(`#sheet [data-action=pay-all][data-v="${resp}"]`).count()) { await pg.click(`#sheet [data-action=pay-all][data-v="${resp}"]`); log.push(id + ' ¿Pagaste todo? → ' + resp); } else log.push(id + ' no preguntó');
      await pg.waitForTimeout(1200); await cerrar(); };
    if (process.env.ANTES) { const [i2, m2] = process.env.ANTES.split(':'); await pagar(i2, m2, '1'); }
    await pagar(ID, MONTO, '0');
    // Pagos de este mes: la fila
    await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(900);
    await pg.click('#view [data-action=month]'); await pg.waitForTimeout(2500);
    const mes = await pg.evaluate(id => { const T = e => e ? e.innerText.replace(/\s+/g, ' ').trim() : null; const r = document.querySelector(`#payList .mp-row[data-id="${id}"]`);
      return { hero: T(document.querySelector('#mpHero')), fila: T(r) }; }, ID);
    await cerrar();
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(900);
    await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(900);
    for (let i = 0; i < 6; i++) { const st = await pg.evaluate(() => wiz && wiz.step); if (st >= 4) break; await pg.locator('#view [data-action=wiz-next]:visible').first().click(); await pg.waitForTimeout(700); }
    const met = await pg.evaluate(() => S.method);
    if ((await pg.evaluate(() => wiz && wiz.step)) === 4) { await pg.locator(`#view [data-action=wiz-choose][data-m=${met}]`).first().click(); await pg.waitForTimeout(2500); }
    const p5 = await pg.evaluate(() => { const T = e => e ? e.innerText.replace(/\s+/g, ' ').trim() : null;
      return { paso: wiz && wiz.step, stats: [...document.querySelectorAll('#view .wz-stat')].map(T), head: T((document.querySelector('#view .wz-rows') || {}).previousElementSibling), filas: [...document.querySelectorAll('#view .wz-rows .wz-row')].map(T) }; });
    await pg.screenshot({ path: 'rc-3-paso5.png', fullPage: true });
    const sumF = p5.filas.reduce((a, f) => a + (m(f) || 0), 0);
    console.log(JSON.stringify({ log, pagosDeEsteMes: mes, paso5: p5, cuenta: { encabezado: m(p5.head), sumaFilas: sumF }, guardado: await pg.evaluate(id => S.payments.filter(p => p.debt === id).slice(-1), ID), errores: errs }, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
