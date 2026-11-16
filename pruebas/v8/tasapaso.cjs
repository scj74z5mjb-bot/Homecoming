// spec 6v8.26 (16 nov): «Revisá una tasa» toma la primera deuda con «No la sé» y saldo; con ninguna, el paso no sale.
//  a) solo la Tarjeta con «No la sé», en ₡0 → sin paso; b) la Tarjeta en ₡0 y el Préstamo con saldo, los dos con «No la sé» → nombra el Préstamo
//     y abre el Préstamo en el campo de la tasa; c) control: la Tarjeta con saldo → nombra la Tarjeta. Español e inglés.
// Escrita antes de la capa 55: con la app de antes falla. Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasapaso.cjs · APP= · MUTANTE=1 tiene que fallar
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const [k, tarjeta, prestamo, quiero] of [['a_tarjeta_en_cero', 0, null, null], ['b_prestamo_con_saldo', 0, 'unk', 'p'], ['c_control_tarjeta_con_saldo', 620000, null, 't']]) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8TasaPaso = false; });
    await pg.clock.setFixedTime(new Date('2026-11-25T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    const L = await pg.evaluate(([l, tb, pr]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
      S.debts.forEach(d => { d.aprUnknown = false; }); const T = S.debts[0], P = S.debts.find(d => d.type === 'loan' && d !== T);
      T.aprUnknown = true; T.apr = capRate(); T.balance = tb; if (pr) { P.aprUnknown = true; P.apr = capRate(); }
      save(true); tab = 'today'; render();
      const r = stepsList().find(x => x.k === 'rate');
      return { r: r ? { b: r.b, a: r.a } : null, t: { id: T.id, name: T.name }, p: { id: P.id, name: P.name }, prestamoB: t('st_rate_b', { name: esc(P.name), rate: esc(P.apr) }), tarjetaB: t('st_rate_b', { name: esc(T.name), rate: esc(T.apr) }) }; }, [lang, tarjeta, prestamo]);
    const et = `${lang}_${k}`; R[et] = L;
    if (!quiero) ok(L.r === null, `${et}: con la deuda en ₡0 sale el paso «${L.r && L.r.b}»`);
    else { const D = quiero === 'p' ? L.p : L.t, B = quiero === 'p' ? L.prestamoB : L.tarjetaB;
      ok(L.r && L.r.b === B, `${et}: el paso dice «${L.r && L.r.b}», quiero «${B}»`);
      ok(L.r && L.r.a.includes(`data-id="${D.id}"`) && L.r.a.includes('data-f="dApr"'), `${et}: el paso no abre ${D.name} en la tasa (${L.r && L.r.a})`); }
    ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
  }
  await br.close(); if (process.env.VER) console.log(JSON.stringify(R, null, 1));
  console.log(`tasapaso: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0);
})();
