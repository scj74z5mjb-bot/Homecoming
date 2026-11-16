// Deudas → «+ Agregar»: tarjeta de ₡2,000,000 con mínimo ₡80,000 y la tasa en blanco (la persona no la sabe). ¿Qué plan muestra?
// Compara con lo mismo hecho en Armá tu plan marcando «No la sé» (tope legal). Todo tocando y escribiendo.
const L = require('./lib.cjs');
(async () => { const br = await L.chromium.launch(); const pg = await L.abrir(br, { w: 390, h: 844 });
  // estado de partida: la bienvenida hecha con ₡100 de deuda ya pagada no sirve; se usa el ejemplo «base» sin deudas (Quitar no hace falta: se arma vacío)
  const snap = await L.sembrar(pg, 'base', "S.debts=[];S.payments=[];S.budget=0;S.planDone=true;");
  const leer = () => pg.evaluate(() => { const d = S.debts[S.debts.length - 1]; const r = simulate(S.debts, S.budget, S.method);
    return { apr: d && d.apr, aprUnknown: d && d.aprUnknown, presupuesto: S.budget, meses: r.months, intereses: Math.round(r.interest),
      deudas: document.querySelector('#view') && (document.querySelector('#view').innerText.match(/Terminás[^\n]*/) || [''])[0], nota: (document.querySelector('#view').innerText.match(/Supuse[^\n]*/) || [''])[0] }; });
  const out = {};
  // 1 · hoja de Deudas, tasa en blanco
  await L.restaurar(pg, snap); await L.irTab(pg, 'debts');
  await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=edit]')].find(e => !e.dataset.id && e.checkVisibility()).click()); await pg.waitForTimeout(600);
  await pg.click('#sheet [data-action=dtype][data-v=card]'); await pg.fill('#dName', 'BAC'); await pg.fill('#dBal', '2000000'); await pg.fill('#dMin', '80000'); await pg.fill('#dDue', '10');
  await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(1200); await L.irTab(pg, 'debts'); out.hojaDeudas = await leer();
  // 2 · Armá tu plan con «No la sé»
  await L.restaurar(pg, snap); await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(500);
  const toca = s => pg.evaluate(s => { const e = [...document.querySelectorAll(s)].find(e => e.checkVisibility()); if (e) e.click(); return !!e; }, s);
  if (await pg.evaluate(() => wiz.step === 0)) { await toca('[data-action=wiz-pre],[data-action=wiz-next]'); await pg.waitForTimeout(500); }
  await toca('#wType [data-v=card]'); await pg.fill('#wName', 'BAC'); await pg.fill('#wBal', '2000000'); await pg.check('#wUnk'); await pg.fill('#wMin', '80000'); await pg.fill('#wDue', '10');
  await toca('[data-action=wiz-next]'); await pg.waitForTimeout(500); if (await pg.$('#wBudget:visible')) { await pg.fill('#wBudget', '0'); await toca('[data-action=wiz-next]'); await pg.waitForTimeout(500); }
  if (await pg.$('#wFund:visible')) { await toca('[data-action=wiz-next]'); await pg.waitForTimeout(500); }
  if (await pg.evaluate(() => wiz && wiz.step === 4)) { await toca('[data-action=wiz-choose]'); await pg.waitForTimeout(500); }
  out.pasoFinal = await pg.evaluate(() => wiz && wiz.step); await toca('[data-action=wiz-finish]'); await pg.waitForTimeout(1200); await L.irTab(pg, 'debts'); out.armaNoLaSe = await leer();
  console.log(JSON.stringify(out, null, 1)); console.log('errores', pg._err); await br.close(); })();
