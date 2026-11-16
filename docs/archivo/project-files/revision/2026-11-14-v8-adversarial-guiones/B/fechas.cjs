// Cómo se ve un pago con fecha imposible después de restaurar (hoja «Tus pagos», Hoy y Progreso)
const L = require('./lib.cjs'); const W = __dirname;
(async () => { const br = await L.chromium.launch(); const { ctx, pg, errs } = await L.nuevo(br); await L.sembrar(pg, 'cards');
  const SNAP = await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
  for (const k of ['v8_base', 'fecha_mes13', 'fecha_99999', 'fecha_barras', 'fecha_vacia', 'fecha_ceros', 'fecha_futura', 'fecha_31feb_todos']) {
    await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, SNAP); await L.recargar(pg);
    const f = k === 'v8_base' ? W + '/f/v8_base.json' : W + '/f/raros/' + k + '.json';
    const r = await L.restaurar(pg, f, true); await L.recargar(pg);
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(300);
    const prog = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 260));
    await pg.evaluate(() => { closeSheet(true); shPays(); }); await pg.waitForTimeout(500);
    const hoja = await pg.evaluate(() => { const e = document.querySelector('#paysList'); return e ? [...e.children].map(x => x.innerText.replace(/\s+/g, ' ').trim()).slice(0, 6) : 'sin lista'; });
    const p0 = await pg.evaluate(() => S.payments.find(p => p.id === 'p1'));
    console.log('==', k, r.toast, '| p1.date=', p0 && p0.date, '\n  pagos:', JSON.stringify(hoja), '\n  progreso:', prog, '\n  errores:', JSON.stringify(errs.splice(0)));
  }
  await ctx.close(); await br.close(); })();
