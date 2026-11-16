// Para los archivos raros que SÍ entran: restaurar por el input real y mirar más hondo que las pestañas:
// la hoja de pagos («Tus pagos»), la hoja de cada deuda, el plan, y el tiempo que tarda cada toque.
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname;
const casos = (process.argv[2] || 'fecha_mes13,fecha_ceros,fecha_99999,fecha_barras,fecha_vacia,fecha_futura,fecha_31feb_todos,yearly_paid_roto,start_roto,pagos_huerfanos,pago_total_1e999,balance_1e15,apr_999_min_0,apr_null,dias_fuera,cur_btc,method_loco,version_futura,ids_repetidos,diez_mil_deudas').split(',');
const rarS = sel => () => { const e = document.querySelector('#sheet.open'); if (!e) return 'sin hoja'; const t = e.innerText; const m = t.match(/NaN|undefined|Infinity|Invalid Date|\[object Object\]|null/g); return m ? [...new Set(m)].join(',') + ' «' + t.replace(/\s+/g, ' ').slice(Math.max(0, t.search(/NaN|undefined|Infinity|Invalid Date|null/) - 60), t.search(/NaN|undefined|Infinity|Invalid Date|null/) + 40) + '»' : 'ok'; };
(async () => { const br = await L.chromium.launch(); const out = {};
  const { ctx, pg, errs } = await L.nuevo(br); await L.sembrar(pg, 'cards');
  const SNAP = await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
  for (const k of casos) {
    await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, SNAP); await L.recargar(pg); errs.length = 0;
    const r = await L.restaurar(pg, W + '/f/raros/' + k + '.json', true);
    await L.recargar(pg);
    const o = { aviso: r.toast, tiempos: {} };
    for (const tb of ['today', 'debts', 'savings', 'progress']) { const t0 = Date.now(); await pg.click('nav [data-action=tab][data-tab=' + tb + ']'); await pg.waitForTimeout(50); await pg.evaluate(() => new Promise(r => requestAnimationFrame(() => r()))); o.tiempos[tb] = Date.now() - t0; o[tb] = (await L.rarezas(pg)).join(',') || 'ok'; }
    // hoja de pagos
    o.hojaPagos = await pg.evaluate(() => { try { closeSheet(true); shPays(); return 1; } catch (e) { return 'error ' + e.message; } }); await pg.waitForTimeout(500); o.hojaPagos = o.hojaPagos === 1 ? await pg.evaluate(rarS()) : o.hojaPagos;
    // hoja de cada deuda (hasta 5)
    o.hojasDeuda = await pg.evaluate(async () => { const r = []; for (const d of S.debts.slice(0, 5)) { try { closeSheet(true); shDebt(d.id); } catch (e) { r.push(d.id + ': error ' + e.message); continue; } await new Promise(z => setTimeout(z, 250)); const e = document.querySelector('#sheet.open'); const t = e ? e.innerText : ''; const m = t.match(/NaN|undefined|Infinity|Invalid Date/g); r.push(d.id + ': ' + (m ? [...new Set(m)].join(',') : 'ok')); } closeSheet(true); return r; });
    // el plan del motor
    o.plan = await pg.evaluate(() => { try { const p = simulate(S.debts, S.budget, S.method); return { ok: p.ok, months: p.months, interest: Math.round(p.interest || p.totalInterest || 0) }; } catch (e) { return 'error ' + e.message; } });
    const t0 = Date.now(); await L.cambiarTema(pg); await pg.evaluate(() => new Promise(r => requestAnimationFrame(() => r()))); o.tiempos.tema = Date.now() - t0;
    o.errores = errs.slice(0, 5);
    out[k] = o; console.log(k, JSON.stringify(o));
  }
  fs.writeFileSync(W + '/profundo.json', JSON.stringify(out, null, 1)); await ctx.close(); await br.close(); })();
