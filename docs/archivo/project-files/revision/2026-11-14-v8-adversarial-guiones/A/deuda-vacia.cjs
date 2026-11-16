// Deudas → «+ Agregar» → Guardar sin escribir nada (y con nombre pero sin saldo). Spec §2: «Una deuda con saldo 0 y nombre por defecto no se crea.
// El formulario no guarda hasta que hay nombre y saldo.» Armá tu plan sí lo cumple (wz_err_bal). ¿La hoja de Deudas?
const L = require('./lib.cjs');
(async () => { const br = await L.chromium.launch(); const pg = await L.abrir(br, { w: 390, h: 844 });
  const snap = await L.sembrar(pg, process.env.EST || 'base'); const out = [];
  for (const [etq, nombre, saldo, minimo] of [['todo vacío', '', '', ''], ['nombre, sin saldo', 'BAC', '', ''], ['nombre y mínimo, sin saldo', 'BAC', '', '15000'], ['saldo 0 escrito', '', '0', ''], ['sin tasa (no la sé)', 'BAC', '300000', '15000']]) {
    await L.restaurar(pg, snap);
    const antes = await pg.evaluate(() => ({ n: S.debts.length, earned: (S.earned || []).slice(), bud: S.budget }));
    await L.irTab(pg, 'debts');
    await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=edit]')].find(e => !e.dataset.id && e.checkVisibility()).click()); await pg.waitForTimeout(600);
    if (nombre) await pg.fill('#dName', nombre); if (saldo) await pg.fill('#dBal', saldo); if (minimo) await pg.fill('#dMin', minimo);
    await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1500);
    const d = await pg.evaluate(() => ({ abierta: !!document.querySelector('#sheet.open'), err: (($('dErr') || {}).textContent || ''), n: S.debts.length, nueva: S.debts[S.debts.length - 1], earned: (S.earned || []).slice(), bud: S.budget, toast: $('toast').classList.contains('on') ? $('toast').textContent : '', plan: (() => { const r = simulate(S.debts, S.budget, S.method); return { meses: r.months, intereses: Math.round(r.interest) }; })(), planTope: (() => { const D = S.debts.map((x, i) => i === S.debts.length - 1 ? Object.assign({}, x, { apr: capRate() }) : x); const r = simulate(D, S.budget, S.method); return { meses: r.months, intereses: Math.round(r.interest), tope: capRate() }; })() }));
    const fila = await pg.evaluate(nm => { const r = [...document.querySelectorAll('#view #dList > *')].map(e => e.innerText.replace(/\s+/g, ' ').trim()); return r.filter(x => x.includes(nm)).slice(0, 2); }, d.nueva && d.nueva.name || '###');
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600); const tras = await pg.evaluate(() => S.debts.length);
    out.push({ caso: etq, seGuardo: d.n > antes.n, hojaAbierta: d.abierta, error: d.err, nueva: d.n > antes.n ? d.nueva : null, filaEnDeudas: fila, plan: d.plan, planSiFueraNoLaSe: d.planTope, logrosNuevos: d.earned.filter(x => !antes.earned.includes(x)), pagoAlMes: antes.bud + ' → ' + d.bud, aviso: d.toast, deudasTrasRecargar: tras });
  }
  console.log(JSON.stringify(out, null, 1)); console.log('errores', pg._err); await br.close(); })();
