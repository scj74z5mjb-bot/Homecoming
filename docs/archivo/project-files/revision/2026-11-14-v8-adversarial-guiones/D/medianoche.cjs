// D · la app abierta mientras cruza la medianoche / fin de mes / fin de año. Compara Hoy (y la hoja de Deudas) justo después del cruce
// con lo que muestra la misma app recargada en el mismo instante. Si difiere, algo quedó con el día viejo hasta recargar.
const { abrir } = require('./lib.cjs');
const CASOS = (process.env.CASOS || '2026-10-31,2026-11-30,2026-12-20,2026-12-31,2028-02-28,2028-02-29').split(',');
const MODOS = (process.env.MODOS || 'hoy,deudas,hoja,progreso').split(',');
const DEMO = process.env.DEMO || 'base';
const LEE = () => { const v = document.querySelector('#view'); const t = v ? v.innerText : ''; return { tab, txt: t.replace(/\s+\n/g, '\n'), hoy: localISO(), pasos: stepsList().map(s => s.k).join(','), filas: monthPayments().map(x => x.d.name + ':' + (x.paid ? 'pagado ' + x.paid.date : 'pend ' + x.amount)).join(' | ') }; };
const dif = (a, b) => { const A = a.split('\n'), B = b.split('\n'); const sa = new Set(A), sb = new Set(B); return { soloAntes: A.filter(x => !sb.has(x)).slice(0, 8), soloRecarga: B.filter(x => !sa.has(x)).slice(0, 8) }; };
(async () => { const out = []; let malos = 0;
  for (const dia of CASOS) for (const modo of MODOS) {
    const t0 = new Date(dia + 'T23:59:20-06:00');
    const { br, pg, errores, listo } = await abrir({ install: true, time: t0.toISOString() });
    await pg.goto(require('./lib.cjs').URL0); await listo();
    await pg.evaluate(k => { loadDemo(k); S.toured = true; save(true); }, DEMO);
    await pg.reload(); await listo(); await pg.clock.runFor(2500);
    if (process.env.PAGAR) { await pg.click('#view .pila [data-action=pay] >> nth=0'); await pg.clock.runFor(800); await pg.click('#sheet [data-action=pay-confirm]'); await pg.clock.runFor(3000); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.clock.runFor(800); }
    const tb = modo === 'deudas' ? 'debts' : modo === 'progreso' ? 'progress' : 'today';
    await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); }, tb); await pg.clock.runFor(2000);
    if (modo === 'hoja') { await pg.evaluate(() => { const b = document.querySelector('#view .pila [data-action=pay]') || document.querySelector('#view [data-action=pay]'); if (b) b.click(); }); await pg.clock.runFor(800); }
    const antes = await pg.evaluate(LEE);
    await pg.clock.fastForward(60000); await pg.clock.runFor(3000);
    if (modo === 'hoja') { await pg.evaluate(() => closeSheet(true)); await pg.clock.runFor(32000); }
    const despues = await pg.evaluate(LEE); const SN = await pg.evaluate(() => localStorage.getItem(KEY));
    await pg.reload(); await listo(); await pg.clock.runFor(2500);
    await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); }, tb); await pg.clock.runFor(2500);
    const fresca = await pg.evaluate(LEE);
    const d = dif(despues.txt, fresca.txt); const igual = !d.soloAntes.length && !d.soloRecarga.length && despues.pasos === fresca.pasos && despues.filas === fresca.filas;
    const r = { dia, modo, demo: DEMO, hoyAntes: antes.hoy, hoyDespues: despues.hoy, pasos: [antes.pasos, despues.pasos, fresca.pasos], filas: [antes.filas, despues.filas, fresca.filas], igual, dif: d, err: errores.slice(), cambioPorCruce: antes.txt !== despues.txt };
    if (!igual || errores.length) malos++; out.push(r);
    console.log(dia, modo, antes.hoy, '→', despues.hoy, igual ? 'IGUAL a recargar' : 'DISTINTO de recargar', '| cambió al cruzar:', r.cambioPorCruce, errores.length ? '| errores ' + errores.join(' ; ') : '');
    if (!igual) console.log('   pasos', JSON.stringify(r.pasos), '\n   filas', JSON.stringify(r.filas), '\n   dif', JSON.stringify(d));
    await br.close(); }
  require('fs').writeFileSync(__dirname + '/medianoche-' + DEMO + (process.env.PAGAR ? '-pagado' : '') + '.json', JSON.stringify(out, null, 1)); console.log('casos', out.length, 'distintos o con error', malos); })();
