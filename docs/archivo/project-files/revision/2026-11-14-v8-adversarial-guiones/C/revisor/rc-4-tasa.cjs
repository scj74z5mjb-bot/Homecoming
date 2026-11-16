// A3 visto desde «ningún número difiere entre pantallas»: una tarjeta agregada con la tasa en blanco (guarda 0 %).
// ¿Las pantallas dicen lo mismo con ESE estado guardado? Deudas «Terminás todo», Progreso «Tu lista» y «Tus intereses», y Armá tu plan (Revisar mi plan) paso 5 sin tocar nada.
const { abrir, recargar, m } = require('./rc-lib.cjs');
(async () => {
  const { br, pg, errs, listo } = await abrir(); const out = {};
  try {
    await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await recargar(pg, listo);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(900);
    await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=edit]')].find(e => !e.dataset.id && e.checkVisibility()).click()); await pg.waitForTimeout(900);
    const card = pg.locator('#dType [data-v=card]'); if (await card.count()) { await card.click(); await pg.waitForTimeout(300); }
    await pg.fill('#dName', 'BAC'); await pg.fill('#dBal', '2000000'); await pg.fill('#dMin', '80000');
    if (await pg.locator('#dDue').count()) await pg.fill('#dDue', '10');
    await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1500);
    out.guardada = await pg.evaluate(() => { const d = S.debts[S.debts.length - 1]; return { name: d.name, type: d.type, apr: d.apr, aprUnknown: d.aprUnknown, bal: d.balance, min: d.min, budget: S.budget }; });
    await recargar(pg, listo);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(2500);
    out.deudas = await pg.evaluate(() => { const po = document.querySelector('#planOrder'); return po ? po.innerText.replace(/\s+/g, ' ').trim() : null; });
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(2500);
    out.progreso = await pg.evaluate(() => ({ lista: [...document.querySelectorAll('#tuLista .tl-row')].map(r => r.innerText.replace(/\s+/g, ' ').trim()), int: (document.querySelector('#intCard') || {}).innerText }));
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(900);
    await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(900);
    out.paso1 = await pg.evaluate(() => (document.querySelector('#view') || {}).innerText.replace(/\s+/g, ' ').slice(0, 700));
    for (let i = 0; i < 6; i++) { const st = await pg.evaluate(() => wiz && wiz.step); if (st >= 4) break; await pg.locator('#view [data-action=wiz-next]:visible').first().click(); await pg.waitForTimeout(700); }
    const met = await pg.evaluate(() => S.method);
    if ((await pg.evaluate(() => wiz && wiz.step)) === 4) { await pg.locator(`#view [data-action=wiz-choose][data-m=${met}]`).first().click(); await pg.waitForTimeout(2500); }
    out.paso5 = await pg.evaluate(() => ({ paso: wiz && wiz.step, stats: [...document.querySelectorAll('#view .wz-stat')].map(e => e.innerText.replace(/\s+/g, ' ').trim()), wizApr: wiz && wiz.debts && wiz.debts.map(d => [d.name, d.apr, d.aprUnknown]) }));
    out.errores = errs;
    console.log(JSON.stringify(out, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
