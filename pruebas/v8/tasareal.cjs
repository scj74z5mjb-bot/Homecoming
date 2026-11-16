// spec 6v8.27 (16 nov; Wil 22:40:21Z, «Como en Armá tu plan»): en la hoja de una deuda con «No la sé», la tasa sale vacía; lo que se escriba,
// aunque sea el máximo legal, queda como tasa real; vacía sigue «No la sé»; sin tocar no cambia nada.
//  a) abre vacía; b) escribir 36.48 → real (aprUnknown false, apr 36.48, sin «Revisá una tasa»); c) escribir 24 → real 24;
//  d) control: guardar sin tocar → sigue «No la sé» con 36.48; e) control: una deuda con tasa conocida (24) abre con «24».
//  Español e inglés, 390 y 320. Escrita antes de la capa 56: con la app de antes falla. Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasareal.cjs · APP= · MUTANTE=1 tiene que fallar
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const CASOS = [['a_abre_vacia', true, null], ['b_escribe_el_maximo', true, '36.48'], ['c_escribe_24', true, '24'], ['d_control_sin_tocar', true, 'guardar'], ['e_control_tasa_conocida', false, null]];
(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const W of [390, 320]) for (const [k, unk, accion] of CASOS) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 844 } }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8TasaReal = false; });
    await pg.clock.setFixedTime(new Date('2026-11-25T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    const id = await pg.evaluate(([l, unk]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
      S.debts.forEach(d => { d.aprUnknown = false; }); const d = S.debts.find(x => x.type === 'card') || S.debts[0];
      if (unk) { d.aprUnknown = true; d.apr = capRate(); } else d.apr = 24; save(true); tab = 'debts'; render(); return d.id; }, [lang, unk]);
    await pg.waitForTimeout(400);
    await pg.evaluate(id => shDebt(id, 'dApr'), id); await pg.waitForTimeout(700);
    const campo = await pg.evaluate(() => { const f = document.getElementById('dApr'); return f ? { v: f.value, vis: f.checkVisibility() } : null; });
    const et = `${lang}_${W}_${k}`;
    if (k === 'e_control_tasa_conocida') ok(campo && campo.v === '24', `${et}: control: la tasa conocida abre con «${campo && campo.v}»`);
    else if (k === 'a_abre_vacia') ok(campo && campo.vis && campo.v === '', `${et}: con «No la sé» la tasa abre con «${campo && campo.v}», quiero vacía`);
    if (accion) {
      if (accion !== 'guardar') { await pg.fill('#dApr', ''); await pg.type('#dApr', accion); await pg.waitForTimeout(200); }
      await pg.evaluate(() => { const b = document.querySelector('#sheet.open [data-action="debt-save"]') || [...document.querySelectorAll('#sheet.open button')].find(x => /^(Guardar|Save)$/.test(x.textContent.trim())); b.click(); });
      await pg.waitForTimeout(900);
      const D = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return { apr: d.apr, unk: !!d.aprUnknown, sheet: !!document.querySelector('#sheet.open'), paso: stepsList().some(x => x.k === 'rate') }; }, id);
      R[et] = D;
      if (accion === 'guardar') ok(D.unk && D.apr === 36.48, `${et}: control: guardar sin tocar cambió la deuda ${JSON.stringify(D)}`);
      else ok(!D.unk && D.apr === +accion && !D.paso && !D.sheet, `${et}: escribir ${accion} no la deja como tasa real ${JSON.stringify(D)}`);
    }
    ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
  }
  await br.close(); if (process.env.VER) console.log(JSON.stringify(R, null, 1));
  console.log(`tasareal: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0);
})();
