// Bienvenida: escribe cada carga en cada campo (nombre, deuda, pago, salario, día, horas «Otro número») tocando los botones reales.
// Un campo rechazado se rellena con un valor bueno y se sigue. Al final: revelación, Entrar, barrido de las 4 pestañas, recarga y comparación con S.
const L = require('./lib.cjs'); const C = require('./cargas.cjs');
const BUENO = { name: 'Ana', debt: '500000', pay: '50000', sal: '400000', day: '15', hw: '40' };
const W = +(process.env.W || 440), ALTO = { 320: 568, 440: 956, 390: 844 };
async function paso(pg) { return await pg.evaluate(() => onbStep); }
async function siguiente(pg) { await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=onb-next]')].find(b => b.checkVisibility()); b.click(); }); await pg.waitForTimeout(350); }
async function err(pg) { return await pg.evaluate(() => ($('onbErr') || {}).textContent || ''); }
async function correr(pg, campo, carga) {
  await pg.goto('file://' + L.APP); await pg.evaluate(() => localStorage.clear()); await pg.goto('about:blank'); await pg.goto('file://' + L.APP); await L.listo(pg); await pg.waitForTimeout(600);
  await pg.evaluate(() => { window.__x = 0; });
  const v = Object.assign({}, BUENO, { [campo]: carga }), nota = [];
  await siguiente(pg); // Empezar
  await pg.fill('#onbName', v.name).catch(e => nota.push('fill nombre: ' + e.message.slice(0, 60)));
  await siguiente(pg); if (await paso(pg) === 1) { nota.push('nombre rechazado'); await pg.fill('#onbName', 'Ana'); await siguiente(pg); }
  for (const k of ['debt', 'pay', 'sal']) {
    await pg.fill('#onbIn', v[k]); const visto = await pg.inputValue('#onbIn');
    if (k === 'sal') await pg.fill('#onbDay', v.day);
    const p0 = await paso(pg); await siguiente(pg);
    let e = ''; if (await paso(pg) === p0) { e = await err(pg); await siguiente(pg); } // avisos que se pasan con un segundo toque
    if (await paso(pg) === p0) { nota.push(k + ' rechazado «' + (await err(pg)).slice(0, 50) + '» campo=' + visto.slice(0, 30)); await pg.fill('#onbIn', BUENO[k]); if (k === 'sal') await pg.fill('#onbDay', BUENO.day); await siguiente(pg); if (await paso(pg) === p0) await siguiente(pg); }
    else if (e) nota.push(k + ' aviso «' + e.slice(0, 60) + '»');
    if (campo === k) nota.push('campo mostraba «' + visto.slice(0, 40) + '»');
  }
  // horas
  if (campo === 'hw') { await pg.evaluate(() => document.querySelector('[data-action=onb-hw-other]').click()); await pg.waitForTimeout(300); await pg.fill('#onbIn', v.hw); }
  else await pg.evaluate(() => document.querySelector('[data-action=onb-hw][data-h="40"]').click());
  await pg.waitForTimeout(200); await siguiente(pg);
  if (await paso(pg) === 5) { const e = await err(pg); await siguiente(pg); if (await paso(pg) === 5) { nota.push('horas rechazado «' + e.slice(0, 50) + '»'); await pg.evaluate(() => document.querySelector('[data-action=onb-hw][data-h="40"]').click()); await pg.waitForTimeout(200); await siguiente(pg); if (await paso(pg) === 5) await siguiente(pg); } else nota.push('horas aviso «' + e.slice(0, 60) + '»'); }
  await pg.waitForTimeout(2200);
  const rev = await pg.evaluate(() => ({ n: ($('revealNum') || {}).textContent, big: (document.querySelector('.onb-reveal .big') || {}).textContent, lead: ((document.querySelector('.onb-reveal .lead') || {}).textContent || '').slice(0, 120) }));
  let mal = await L.barrer(pg, campo + '=' + carga.slice(0, 12) + '/revelación', campo === 'name' ? v.name : '');
  await pg.evaluate(() => { const s = document.querySelector('[data-action=th-sig]'); if (s) s.click(); }); await pg.waitForTimeout(1300);
  mal = mal.concat(await L.barrer(pg, campo + '/revelación p2', campo === 'name' ? v.name : ''));
  await pg.evaluate(() => { const s = document.querySelector('[data-action=onb-finish]'); if (s) s.click(); }); await pg.waitForTimeout(1500);
  const S1 = await pg.evaluate(() => { const d = S.debts[0] || {}; return { name: S.name, salary: S.salary, hours: S.hours, payday: S.payday, budget: S.budget, bal: d.balance, min: d.min, onb: S.onboarded }; });
  mal = mal.concat(await L.barrerTodo(pg, campo + '=' + carga.slice(0, 12), campo === 'name' ? S1.name : ''));
  await pg.reload(); await L.listo(pg); await pg.waitForTimeout(700);
  const S2 = await pg.evaluate(() => { const d = S.debts[0] || {}; return { name: S.name, salary: S.salary, hours: S.hours, payday: S.payday, budget: S.budget, bal: d.balance, min: d.min, onb: S.onboarded }; });
  if (JSON.stringify(S1) !== JSON.stringify(S2)) mal.push('distinto tras recargar: ' + JSON.stringify(S1) + ' → ' + JSON.stringify(S2));
  return { campo, carga: carga.slice(0, 20), nota, rev, S: S1, mal, err: pg._err.splice(0) };
}
(async () => { const br = await L.chromium.launch(); const casos = [];
  const campos = (process.env.CAMPOS || 'debt,pay,sal,day,hw').split(',');
  for (const campo of campos) { const lista = campo === 'name' ? C.TXT : C.NUM.concat(campo === 'day' ? [['32', '32'], ['31', '31'], ['007', '07']] : campo === 'hw' ? [['113', '113'], ['112', '112'], ['0.5', '0.5'], ['1', '1']] : []);
    for (const [et, c] of lista) { if (process.env.SOLO && !process.env.SOLO.split(',').includes(et)) continue; casos.push({ campo, et, c }); } }
  const log = (r, k) => { const flag = (r.mal && r.mal.length) || (r.err && r.err.length) || r.excepcion; console.log((flag ? '!! ' : '   ') + k.campo + ' ' + k.et + ' ' + JSON.stringify({ nota: r.nota, rev: r.rev && r.rev.big, S: r.S, mal: r.mal, err: r.err, ex: r.excepcion }).slice(0, 900)); };
  const res = await L.pool(br, { w: W, h: ALTO[W] || 900, log }, casos, (pg, k) => correr(pg, k.campo, k.c).then(r => Object.assign(r, { et: k.et })));
  require('fs').writeFileSync(__dirname + '/bienvenida-' + W + '.json', JSON.stringify(res, null, 1)); await br.close(); })();
