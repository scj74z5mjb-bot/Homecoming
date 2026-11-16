// Par pedido: la cuota de una compra a cuotas en «Tus cuotas» vs «Pagos de este mes», la hoja de la deuda, Deudas, Hoy y el .ics, con una cuota del banco con céntimos.
// Ejemplo «cuotas»; Lentes › Cambiar: cuota «33333.33», cuotas que faltan «4» (por la interfaz).
const { abrir, recargar, m } = require('./rc-lib.cjs'); const fs = require('fs');
(async () => {
  const { br, pg, errs, listo } = await abrir(); const o = {};
  try {
    await pg.evaluate(() => { loadDemo('cuotas'); S.toured = true; save(true); }); await recargar(pg, listo);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(1200);
    await pg.locator('#view [data-action=cuotas]:visible').first().click(); await pg.waitForTimeout(1200);
    await pg.locator('#cuoList .row-btn[data-id="k5"]').click(); await pg.waitForTimeout(1300);
    await pg.locator('#sheet [data-action=edit]:visible').first().click(); await pg.waitForTimeout(1000);
    await pg.fill('#dMin', ''); await pg.type('#dMin', '33333.33'); await pg.fill('#dLeft', ''); await pg.type('#dLeft', '4');
    await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1500);
    o.guardado = await pg.evaluate(() => { const d = S.debts.find(x => x.id === 'k5'); return { min: d.min, balance: d.balance }; });
    await recargar(pg, listo);
    const T = s => pg.evaluate(s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\s+/g, ' ').trim() : null; }, s);
    await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(2500); o.hoy = await T('#view');
    await pg.click('#view [data-action=month]'); await pg.waitForTimeout(2500); o.pagosDelMes = await T('#payList .mp-row[data-id="k5"]'); o.pagosHero = await T('#mpHero');
    const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 15000 }), pg.locator('#sheet [data-action=reminders]:visible').first().click()]);
    await dl.saveAs('rc-10.ics'); o.ics = fs.readFileSync('rc-10.ics', 'utf8').split('BEGIN:VEVENT').filter(b => b.includes('homecoming-k5')).map(b => (b.match(/DESCRIPTION:([^\r\n]*)/) || [])[1]);
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(600);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(2500); o.bloque = await T('#view .cuo-blk');
    await pg.locator('#view [data-action=cuotas]:visible').first().click(); await pg.waitForTimeout(2500); o.tusCuotas = await T('#cuoList .row-btn[data-id="k5"]'); o.alMes = await T('#cuoMes');
    await pg.locator('#cuoList .row-btn[data-id="k5"]').click(); await pg.waitForTimeout(2500); o.hoja = (await T('#sheetBody')).slice(0, 200);
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(600);
    await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(2500); o.tuPlata = await T('#payOrder');
    o.hoyLinea = (o.hoy || '').match(/Lentes[^₡]*₡[\d,]+/g); o.errores = errs; console.log(JSON.stringify(o, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
