// spec 6v8.119 (P219; Wil 1 dic 07:42:15Z «está muy pegado», 07:43:28Z «solo hacé el espacio», 07:44:05Z «dale aprobado»): en Hoy, «Tus próximos
//  pasos», la fila de la barra «{done} de {total} listos» deja 12 px hasta la primera tarjeta de la lista (antes 4 px), el mismo aire que hay entre
//  tarjeta y tarjeta (12 px). Primera tarjeta «Tu aguinaldo» (13 nov) y «Lo básico» (10 feb 2027), para ver que vale para cualquiera.
//  Control: entre la primera y la segunda tarjeta, 12 px como antes (con dos pasos o más en la lista, si los hay); la barra de «Tus logros»
//  (.ach .steps-count) no cambia: su margen de abajo sigue siendo el de antes (4 px). 440/390/320, día y noche, ES y EN; consola sin errores.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/p219.cjs · APP= · MUTANTE=1 (el margen de 4 px de vuelta) tiene que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const [quien, reloj] of [['aguinaldo', '2026-11-13T10:00:00-06:00'], ['basico', '2027-02-10T10:00:00-06:00']]) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = '#view #stepsCard .steps-count{margin-bottom:4px!important}'; document.head.appendChild(s); }); });
    await pg.clock.setFixedTime(new Date(reloj));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof S === 'object');
    const L = await pg.evaluate(([l, th]) => {
      S.debts = [{ id: 'a', name: 'Tarjeta', type: 'card', balance: 500000, apr: 36, min: 25000, due: 20, ins: 0 }]; S.budget = 40000; S.salary = 600000; S.essentials = 0;
      S.fund = { balance: 0, monthly: 0, log: [] }; S.onboarded = true; S.planDone = true; S.toured = true; S.lang = l; S.theme = th;
      S.tips = { today: true, debts: true, money: true, savings: true, progress: true }; save(true); tab = 'today'; render();
      const c = document.querySelector('#view #stepsCard'); if (!c) return { sin: 'stepsCard' };
      const sc = c.querySelector('.steps-count'), rows = [...c.querySelectorAll('.step-row')];
      if (!sc || !rows.length) return { sin: !sc ? 'steps-count' : 'step-row' };
      const b = sc.getBoundingClientRect(), r0 = rows[0].getBoundingClientRect(), r1 = rows[1] && rows[1].getBoundingClientRect();
      return { gap: Math.round((r0.top - b.bottom) * 10) / 10, entre: r1 ? Math.round((r1.top - r0.bottom) * 10) / 10 : null, primera: (rows[0].innerText || '').split('\n')[1] || '', cuenta: sc.innerText.replace(/\s+/g, ' ') };
    }, [lang, tema]);
    const et = `${W}_${tema}_${lang}_${quien}`; R[et] = L;
    ok(!L.sin, `${et}: no hay ${L.sin}`);
    if (!L.sin) {
      ok(Math.abs(L.gap - 12) <= 0.5, `${et}: entre «${L.cuenta}» y «${L.primera}» hay ${L.gap} px, quiero 12`);
      if (L.entre !== null) ok(Math.abs(L.entre - 12) <= 0.5, `${et}: entre la primera y la segunda tarjeta hay ${L.entre} px, quiero 12 como antes`);
    }
    if (W === 440 && quien === 'aguinaldo') {
      const A = await pg.evaluate(() => { const d = document.createElement('div'); d.className = 'ach'; d.innerHTML = '<div class="steps-count"><span>x</span><div class="bar"><i></i></div></div>'; document.body.appendChild(d); const m = getComputedStyle(d.querySelector('.steps-count')).marginBottom; d.remove(); return m; });
      ok(A === '4px', `${et}: la barra de «Tus logros» cambió el margen de abajo a ${A}`);
    }
    ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
  }
  await br.close(); if (process.env.VER) console.log(JSON.stringify(R, null, 1));
  console.log(`p219: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0);
})();
