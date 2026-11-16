// Hojas con campos: para cada escenario abre la hoja tocando la app, escribe la carga en UN campo (los demás con un valor bueno),
// toca Guardar y revisa: ¿la hoja se cerró (guardó) o no?, texto malo en las 4 pestañas, desbordes, errores, código ejecutado,
// y que lo guardado sea igual después de recargar. Además reabre la hoja y lee el campo (lo que se ve contra S).
const L = require('./lib.cjs'); const C = require('./cargas.cjs'); const fs = require('fs');
const click = sel => `(()=>{const e=[...document.querySelectorAll(${JSON.stringify(sel)})].find(e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true}));if(!e)throw new Error('no hay '+${JSON.stringify(sel)});e.click();})()`;
const tabla = 'JSON.stringify({debts:S.debts.map(d=>[d.name,d.type,d.balance,d.apr,d.min,d.due,d.ins]),pays:S.payments.map(p=>[p.debt,p.date,p.total,p.interest,p.ins]),sal:S.salary,hrs:S.hours,pd:S.payday,ag:S.aguinaldo,bud:S.budget,ess:S.essentials,fund:S.fund,yr:S.yearly.map(y=>[y.name,y.amount,y.month]),name:S.name,pro:S.pro&&{g:(S.pro.g||[]).map(g=>[g.d,g.a,g.k]),grp:(S.pro.grp||[]).map(g=>[g.n,g.a,g.e])}})';
const E = [
  { n: 'deuda-tarjeta', est: 'base', tab: 'debts', abrir: [click('#view [data-action=edit]:not([data-id]),#view [data-action=edit][data-id=""]'), click('#sheet [data-action=dtype][data-v=card]')], f: { dName: 'Tarjeta Z', dBal: '300000', dApr: '45', dMin: '15000', dDue: '10' }, g: '#sheet [data-action=debt-save]' },
  { n: 'deuda-prestamo', est: 'base', tab: 'debts', abrir: [click('#view [data-action=edit]:not([data-id]),#view [data-action=edit][data-id=""]'), click('#sheet [data-action=dtype][data-v=loan]')], f: { dName: 'Prestamo Z', dBal: '2000000', dApr: '18', dMin: '60000', dDue: '10', dIns: '3000' }, g: '#sheet [data-action=debt-save]' },
  { n: 'deuda-cuotas', est: 'base', tab: 'debts', abrir: [click('#view [data-action=edit]:not([data-id]),#view [data-action=edit][data-id=""]'), click('#sheet [data-action=dtype][data-v=cuotas]')], f: { dName: 'Tele', dMin: '20000', dLeft: '6', dDue: '10' }, g: '#sheet [data-action=debt-save]' },
  { n: 'deuda-editar', est: 'base', tab: 'debts', abrir: ['shDebt(S.debts.find(d=>d.type==="loan").id)'], f: { dName: null, dBal: null, dApr: null, dMin: null, dDue: null, dIns: null }, g: '#sheet [data-action=debt-save]' },
  { n: 'ya-pague', est: 'base', tab: 'today', abrir: [click('#view .pila [data-action=pay]'), "document.querySelectorAll('#sheet details').forEach(d=>d.open=true)"], f: { pTotal: null, pInt: null, pIns: null, pDate: null }, g: '#sheet [data-action=pay-confirm]' },
  { n: 'extra', est: 'base', tab: 'today', abrir: [click('[data-lg-anotar]'), 'new Promise(r=>setTimeout(r,500))', click('#sheet .an-fila[data-an=extra]'), 'new Promise(r=>setTimeout(r,900))'], f: { xAmt: '50000', xDate: null }, g: '#sheet [data-action=extra-confirm]' },
  { n: 'pago-al-mes', est: 'base', tab: 'debts', abrir: [click('#view [data-action=budget]')], f: { bAmt: null }, g: '#sheet [data-action=budget-save]' },
  { n: 'ingresos', est: 'base', tab: 'today', abrir: [click('#view [data-action=agui-step]')], f: { sSal: null, sPay: null, sAgui: null }, g: '#sheet [data-action=ing-save]' },
  { n: 'lo-basico', est: 'base', tab: 'savings', abrir: [click('#view [data-action=ess]')], f: { eEss: null }, g: '#sheet [data-action=ess-save]' },
  { n: 'gasto-del-año', est: 'base', tab: 'savings', abrir: [click('#view [data-action=yearly]')], f: { yName: 'Marchamo', yAmt: '150000' }, g: '#sheet [data-action=yearly-save]' },
  { n: 'agregue', est: 'base', tab: 'progress', abrir: [click('#view [data-action=fund][data-k=add]')], f: { fAmt: '20000' }, g: '#sheet [data-action=fund-save]' },
  { n: 'use', est: 'base', tab: 'progress', abrir: [click('#view [data-action=fund][data-k=use]')], f: { fAmt: '1000' }, g: '#sheet [data-action=fund-save]' },
  { n: 'y-si', est: 'base', tab: 'debts', abrir: [click('#view [data-action=whatif]')], f: { wAmt: null }, g: null },
  { n: 'aj-nombre', est: 'base', tab: 'today', abrir: ['shSetField("name")'], f: { sName: null }, g: '#sheet [data-action=set-save]' },
  { n: 'aj-horas', est: 'base', tab: 'today', abrir: ['shSetField("hrs")'], f: { sHrs: null }, g: '#sheet [data-action=set-save]' },
  { n: 'aj-dia', est: 'base', tab: 'today', abrir: ['shSetField("pay")'], f: { sPay: null }, g: '#sheet [data-action=set-save]' },
  { n: 'aj-ahorro-mes', est: 'base', tab: 'today', abrir: ['shSetField("fund")'], f: { sFund: null }, g: '#sheet [data-action=set-save]' },
  { n: 'aj-basico', est: 'base', tab: 'today', abrir: ['shSetField("ess")'], f: { sEss: null }, g: '#sheet [data-action=set-save]' },
  { n: 'pro-mano', est: 'pro', tab: 'savings', abrir: ['shHand()'], f: { pfAmt: '5000' }, g: '#sheet [data-action=pf-hand-add]' },
  { n: 'pro-grupo', est: 'pro', tab: 'savings', abrir: ['shBgGroup(bgState().grp[0].id)'], f: { bgAmt: '5000' }, g: '#sheet [data-action=bg-log]' },
  { n: 'pro-pegar', est: 'pro', tab: 'savings', abrir: ['shPaste()'], f: { pfTxt: 'Compra por 5,000.00 en Super' }, g: '#sheet [data-action=pf-paste-add]' },
];
const W = +(process.env.W || 440), ALTO = { 320: 568, 440: 956, 390: 844 };
async function abrirHoja(pg, e) { await L.irTab(pg, e.tab); for (const a of e.abrir) { await pg.evaluate(a); await pg.waitForTimeout(350); } await pg.waitForTimeout(300); }
async function caso(pg, snap, e, campo, carga) {
  pg._n = (pg._n || 0) + 1;
  if (pg._n % 12 === 1) await L.restaurar(pg, snap);
  else await pg.evaluate(sn => { try { closeSheet(true); } catch (e) {} localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); load(); try { setScr = null; } catch (e) {} try { wiz = null; } catch (e) {} tab = 'today'; render(true); scrollTo(0, 0); }, snap);
  await pg.waitForTimeout(150); await pg.evaluate(() => { window.__x = 0; }); pg._err.length = 0;
  const S0 = await pg.evaluate(tabla); await abrirHoja(pg, e);
  for (const [k, v] of Object.entries(e.f)) { const val = k === campo ? carga : v; if (val == null) continue;
    if (!(await pg.$('#' + k))) return { error: 'no hay campo ' + k };
    try { await pg.fill('#' + k, val); } catch (x) { if (k === campo) return { fill: 'no se pudo escribir: ' + x.message.split('\n')[0].slice(0, 80) }; } }
  const visto = await pg.inputValue('#' + campo).catch(() => '?');
  let mal = await L.barrer(pg, 'hoja escrita', e.f[campo] === undefined ? '' : carga);
  if (e.g) { await pg.evaluate(click(e.g)).catch(x => mal.push('no pude tocar guardar: ' + x.message.slice(0, 60))); await pg.waitForTimeout(700); }
  const abierta = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? { t: ((s.querySelector('h3') || {}).textContent || '').trim().slice(0, 30), err: [...s.querySelectorAll('.onb-err,.warn,.pf-warn,[role=alert]')].map(x => x.textContent.trim()).filter(Boolean).join(' | ').slice(0, 120), shake: !!s.querySelector('.shake') } : null; });
  const S1 = await pg.evaluate(tabla);
  if (abierta) mal = mal.concat(await L.barrer(pg, 'hoja tras guardar', /Name|yName|sName|pfTxt/.test(campo) ? carga : ''));
  const guardo = S1 !== S0;
  if (guardo || !abierta) { await pg.evaluate(() => { try { closeSheet(true); } catch (x) {} }); mal = mal.concat(await L.barrerTodo(pg, 'pestañas', /Name|yName|sName|pfTxt/.test(campo) ? carga : '')); }
  if (guardo) { await pg.reload(); await L.listo(pg); await pg.waitForTimeout(500);
  const S2 = await pg.evaluate(tabla);
  if (S2 !== S1) mal.push('cambió al recargar'); }
  const dif = []; const a = JSON.parse(S0), b = JSON.parse(S1); for (const k of Object.keys(b)) if (JSON.stringify(a[k]) !== JSON.stringify(b[k])) dif.push(k + ': ' + JSON.stringify(b[k]).slice(0, 260));
  return { visto: visto.slice(0, 40), abierta, guardo, dif, mal, err: pg._err.slice(0, 5), x: await pg.evaluate(() => window.__x) };
}
(async () => { const br = await L.chromium.launch(); const snaps = {}; const casos = [];
  const sel = (process.env.ESC || '').split(',').filter(Boolean); const solo = (process.env.SOLO || '').split(',').filter(Boolean);
  const p0 = await L.abrir(br, { w: W, h: ALTO[W] || 900 });
  for (const e of E) { if (sel.length && !sel.includes(e.n)) continue;
    if (!snaps[e.est]) snaps[e.est] = await L.sembrar(p0, e.est);
    for (const campo of Object.keys(e.f)) { if (process.env.CAMPO && campo !== process.env.CAMPO) continue;
      const lista = campo === 'pDate' || campo === 'xDate' ? C.FECHA : /Name$|^yName$|^pfTxt$/.test(campo) ? C[process.env.LISTAT || 'TXTH'] : C[process.env.LISTA || 'NUMH'];
      for (const [et, c] of lista) { if (solo.length && !solo.includes(et)) continue; casos.push({ e, campo, et, c }); } } }
  await p0._ctx.close();
  const log = (r, k) => { const flag = (r.mal && r.mal.length) || (r.err && r.err.length) || r.excepcion || r.x || r.error || r.fill;
    console.log((flag ? '!! ' : '   ') + k.e.n + ' ' + k.campo + ' ' + k.et + ' ' + JSON.stringify({ v: r.visto, ab: r.abierta, dif: r.dif, mal: r.mal, err: r.err, ex: r.excepcion || r.error || r.fill }).slice(0, 1200)); };
  const res = await L.pool(br, { w: W, h: ALTO[W] || 900, log }, casos, (pg, k) => caso(pg, snaps[k.e.est], k.e, k.campo, k.c).then(r => Object.assign(r, { esc: k.e.n, campo: k.campo, et: k.et })));
  fs.writeFileSync(__dirname + '/hojas-' + (process.env.ETQ || W) + '.json', JSON.stringify(res, null, 1)); await br.close(); })();
