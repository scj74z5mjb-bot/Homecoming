// D · Armá tu plan: en cada paso, tema (botón real), recarga, atrás del navegador y doble clic en «Siguiente»/«Listo».
// Mide: sigue en Armá tu plan, mismo paso, lo escrito sigue, datos guardados no cambian a medias, errores.
const { abrir } = require('./lib.cjs');
const ST = () => { let w = null; try { w = wiz ? { step: wiz.step, n: wiz.debts.length, budget: wiz.budget, fund: wiz.fund } : null; } catch (e) {}
  const v = id => (document.getElementById(id) || {}).value; const g = JSON.parse(localStorage.getItem(KEY) || '{}');
  return { wiz: w, campos: { wName: v('wName'), wBal: v('wBal'), wBudget: v('wBudget'), wFund: v('wFund') }, guardado: { deudas: (g.debts || []).length, budget: g.budget, fondo: g.fund && g.fund.monthly, planDone: g.planDone, metodo: g.method }, theme: document.documentElement.classList.contains('light') ? 'light' : 'dark', tab: window.tab, vacia: !(document.querySelector('#view') || {}).innerText }; };
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view'));
  const hasta = async (s) => { await pg.evaluate(sn => { localStorage.clear(); localStorage.setItem(KEY, sn); }, SNAP); await pg.reload(); await listo(); await pg.waitForTimeout(600);
    await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(600);
    for (let i = 0; i < 12; i++) { const st = await pg.evaluate(() => wiz && wiz.step); if (st === s || st == null) break;
      if (st === 4) { await pg.click('#view [data-action=wiz-choose] >> nth=0'); } else await pg.click('#view [data-action=wiz-next]'); await pg.waitForTimeout(700); }
    return pg.evaluate(() => wiz && wiz.step); };
  const ESCRIBE = { 1: [['#wName', 'Tarjeta nueva D'], ['#wBal', '333000']], 2: [['#wBudget', '444000']], 3: [['#wFund', '22000']] };
  const out = []; let malos = 0;
  for (const s of [0, 1, 2, 3, 4, 5]) for (const p of ['tema', 'recarga', 'atras', 'dobleSig']) {
    const real = await hasta(s); if (real !== s) { console.log('no llegué al paso', s, '(quedé en', real, ')'); continue; }
    for (const [sel, v] of (ESCRIBE[s] || [])) if (await pg.locator(sel).count()) await pg.fill(sel, v);
    const a = await pg.evaluate(ST); const e0 = errores.length;
    if (p === 'tema') await pg.click('[data-action=theme]');
    if (p === 'recarga') { await pg.reload(); await listo(); }
    if (p === 'atras') await pg.evaluate(() => history.back());
    if (p === 'dobleSig') { const sel = s === 4 ? '#view [data-action=wiz-choose] >> nth=0' : s === 5 ? '#view [data-action=wiz-finish]' : '#view [data-action=wiz-next]'; if (await pg.locator(sel).count()) await pg.dblclick(sel); else a.nota = 'sin botón ' + sel; }
    await pg.waitForTimeout(1300);
    const b = await pg.evaluate(ST); const mal = [];
    if ((p === 'tema' || p === 'recarga') && (!b.wiz || b.wiz.step !== a.wiz.step)) mal.push('salió o cambió de paso: ' + JSON.stringify(a.wiz) + ' → ' + JSON.stringify(b.wiz));
    if (p === 'tema' || p === 'recarga') for (const k in a.campos) if (a.campos[k] != null && a.campos[k] !== '' && a.campos[k] !== b.campos[k]) mal.push('campo ' + k + ': «' + a.campos[k] + '» → «' + b.campos[k] + '»');
    if (p === 'atras' && b.wiz && a.wiz && b.wiz.step >= a.wiz.step) mal.push('atrás no retrocedió: ' + a.wiz.step + ' → ' + b.wiz.step);
    if (p === 'dobleSig' && b.wiz && a.wiz && b.wiz.step - a.wiz.step > 1 && s !== 3) mal.push('doble clic saltó ' + (b.wiz.step - a.wiz.step) + ' pasos');
    if (p !== 'dobleSig' && JSON.stringify(a.guardado) !== JSON.stringify(b.guardado)) mal.push('cambió lo guardado: ' + JSON.stringify(a.guardado) + ' → ' + JSON.stringify(b.guardado));
    if (b.vacia) mal.push('pantalla vacía'); if (errores.length > e0) mal.push('errores: ' + errores.slice(e0).join(' | '));
    out.push({ s, p, a, b, mal }); if (mal.length) malos++;
    console.log('paso', s, p, '|', JSON.stringify(a.wiz), '→', JSON.stringify(b.wiz), b.tab, mal.length ? '  <<< ' + mal.join('; ') : '');
    if (p === 'dobleSig' && s === 5) console.log('   guardado tras doble Listo:', JSON.stringify(b.guardado));
  }
  require('fs').writeFileSync(__dirname + '/wiz.json', JSON.stringify(out, null, 1)); console.log('casos', out.length, 'con algo', malos, 'errores', errores.length);
  await br.close(); })();
