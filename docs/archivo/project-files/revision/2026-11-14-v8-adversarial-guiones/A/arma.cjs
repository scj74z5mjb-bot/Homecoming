// Armá tu plan de punta a punta, escribiendo en los campos: una carga en UN campo, lo demás bueno. Paso 1 (tarjeta, préstamo con póliza, a cuotas),
// paso 2 (wBudget), paso 3 (wFund), paso 5 (wMore5). Revisa errores, texto malo, desbordes, y lo guardado al terminar y tras recargar.
const L = require('./lib.cjs'); const C = require('./cargas.cjs'); const fs = require('fs');
const W = +(process.env.W || 440), ALTO = { 320: 568, 440: 956, 390: 844, 360: 780 };
const BUENO = { card: { wName: 'Tarjeta Q', wBal: '300000', wApr: '40', wMin: '20000', wDue: '12' }, loan: { wName: 'Prestamo Q', wBal: '2000000', wApr: '18', wMin: '60000', wDue: '12', wIns: '3000' }, cuotas: { wName: 'Tele Q', wMin: '20000', wLeft: '6', wDue: '12' } };
const vis = sel => `(()=>{const e=[...document.querySelectorAll(${JSON.stringify(sel)})].find(e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&e.getBoundingClientRect().width>0);return e||null;})()`;
const tocar = async (pg, sel) => pg.evaluate(`(()=>{const e=${vis(sel)};if(!e)return false;e.click();return true;})()`);
const tabla = 'JSON.stringify({debts:S.debts.map(d=>[d.name,d.type,d.balance,d.apr,d.min,d.due,d.ins]),bud:S.budget,fund:S.fund.monthly,m:S.method,done:S.planDone})';
async function correr(pg, snap, ty, campo, carga) {
  await L.restaurar(pg, snap); await pg.evaluate(() => { window.__x = 0; }); pg._err.length = 0; const nota = []; let mal = [];
  await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(500);
  if (await pg.evaluate(() => wiz && wiz.step === 0)) { await tocar(pg, '[data-action=wiz-pre],[data-action=wiz-next]'); await pg.waitForTimeout(500); }
  // paso 1
  if (!(await pg.evaluate(() => wiz && wiz.step === 1))) return { error: 'no llegué al paso 1: ' + (await pg.evaluate(() => wiz && wiz.step)) };
  await tocar(pg, `#wType [data-v=${ty}]`); await pg.waitForTimeout(250);
  const f = Object.assign({}, BUENO[ty]); if (campo in f || /^w(Name|Bal|Apr|Min|Due|Ins|Left)$/.test(campo)) f[campo] = carga;
  for (const [k, v] of Object.entries(f)) { if (!(await pg.$('#' + k))) { if (k === campo) return { error: 'no hay ' + k }; continue; } try { await pg.fill('#' + k, v); } catch (x) { nota.push('fill ' + k + ': ' + x.message.slice(0, 50)); } }
  const visto = /^w(Name|Bal|Apr|Min|Due|Ins|Left)$/.test(campo) ? await pg.inputValue('#' + campo) : null;
  mal = mal.concat(await L.barrer(pg, 'paso1 escrito', campo === 'wName' ? carga : ''));
  await tocar(pg, '[data-action=wiz-next]'); await pg.waitForTimeout(600);
  let st = await pg.evaluate(() => wiz && wiz.step);
  if (st === 1) { const e = await pg.evaluate(() => [...document.querySelectorAll('#wErr,.onb-err,[role=alert]')].map(x => x.textContent.trim()).filter(Boolean).join('|')); nota.push('paso1 rechazado «' + e.slice(0, 60) + '»'); return { visto, nota, mal, err: pg._err.slice(0, 4), x: await pg.evaluate(() => window.__x) }; }
  if (st === 2) { await pg.fill('#wBudget', campo === 'wBudget' ? carga : '30000'); await tocar(pg, '[data-action=wiz-next]'); await pg.waitForTimeout(600); st = await pg.evaluate(() => wiz && wiz.step);
    if (st === 2) { const e = await pg.evaluate(() => (($('wBudgetR') || {}).textContent || '') + '|' + (($('wErr') || {}).textContent || '')); nota.push('paso2 rechazado «' + e.slice(0, 80) + '»'); mal = mal.concat(await L.barrer(pg, 'paso2')); await pg.fill('#wBudget', '30000'); await tocar(pg, '[data-action=wiz-next]'); await pg.waitForTimeout(600); st = await pg.evaluate(() => wiz && wiz.step); } }
  if (st === 3) { await pg.fill('#wFund', campo === 'wFund' ? carga : '10000'); mal = mal.concat(await L.barrer(pg, 'paso3')); await tocar(pg, '[data-action=wiz-next]'); await pg.waitForTimeout(600); st = await pg.evaluate(() => wiz && wiz.step); }
  if (st === 4) { mal = mal.concat(await L.barrer(pg, 'paso4')); await tocar(pg, '[data-action=wiz-choose]'); await pg.waitForTimeout(600); st = await pg.evaluate(() => wiz && wiz.step); }
  if (st !== 5) return { visto, nota: nota.concat('no llegué al 5: ' + st), mal, err: pg._err.slice(0, 4) };
  await pg.waitForTimeout(1500);
  mal = mal.concat(await L.barrer(pg, 'paso5', campo === 'wName' ? carga : ''));
  if (campo === 'wMore5') { if (await tocar(pg, '[data-action=wiz-more5]')) { await pg.waitForTimeout(400); if (await pg.$('#wMore5')) await pg.fill('#wMore5', carga); else nota.push('sin #wMore5'); } else nota.push('sin wiz-more5'); }
  await tocar(pg, '[data-action=wiz-finish]'); await pg.waitForTimeout(1200);
  if (await pg.evaluate(() => !!wiz)) { nota.push('Terminar no cerró: paso ' + (await pg.evaluate(() => wiz.step))); mal = mal.concat(await L.barrer(pg, 'tras terminar')); }
  const S1 = await pg.evaluate(tabla);
  mal = mal.concat(await L.barrerTodo(pg, 'pestañas', campo === 'wName' ? carga : ''));
  await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600); const S2 = await pg.evaluate(tabla);
  if (S1 !== S2) mal.push('cambió al recargar');
  return { visto, nota, S: S1.slice(0, 700), mal, err: pg._err.slice(0, 4), x: await pg.evaluate(() => window.__x) };
}
(async () => { const br = await L.chromium.launch(); const p0 = await L.abrir(br, { w: W, h: ALTO[W] || 900 });
  const snap = await L.sembrar(p0, process.env.EST || 'base', process.env.EXTRA); await p0._ctx.close(); const casos = []; const solo = (process.env.SOLO || '').split(',').filter(Boolean);
  const CAMPOS = (process.env.CAMPOS || 'card:wName,card:wBal,card:wApr,card:wMin,card:wDue,loan:wIns,cuotas:wMin,cuotas:wLeft,cuotas:wDue,card:wBudget,card:wFund,card:wMore5').split(',');
  for (const cc of CAMPOS) { const [ty, campo] = cc.split(':'); const lista = campo === 'wName' ? C.TXTH : C[process.env.LISTA || 'NUMH'].concat(/Due/.test(campo) ? [['0d', '0'], ['32', '32'], ['31', '31']] : /Left/.test(campo) ? [['10000', '10000'], ['1', '1']] : /Apr/.test(campo) ? [['200', '200'], ['1000', '1000'], ['0', '0']] : []);
    for (const [et, c] of lista) { if (solo.length && !solo.includes(et)) continue; casos.push({ ty, campo, et, c }); } }
  const log = (r, k) => { const flag = (r.mal && r.mal.length) || (r.err && r.err.length) || r.excepcion || r.x || r.error; console.log((flag ? '!! ' : '   ') + k.ty + ':' + k.campo + ' ' + k.et + ' ' + JSON.stringify({ v: r.visto && r.visto.slice(0, 30), nota: r.nota, S: r.S && r.S.slice(0, 400), mal: r.mal, err: r.err, ex: r.excepcion || r.error }).slice(0, 1300)); };
  const res = await L.pool(br, { w: W, h: ALTO[W] || 900, log }, casos, (pg, k) => correr(pg, snap, k.ty, k.campo, k.c).then(r => Object.assign(r, k, { c: undefined })));
  fs.writeFileSync(__dirname + '/arma-' + (process.env.ETQ || W) + '.json', JSON.stringify(res, null, 1)); await br.close(); })();
