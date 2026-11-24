// spec 6v8.74 (P200 punto 3; Wil 24 nov 17:10:20Z, «Como en Armá tu plan»): la hoja de una deuda («Nueva deuda» y «Cambiar») usa los nombres de
// Armá tu plan: wz_bal_l, wz_rate_l, wz_min_card_l / wz_min_loan_l en lugar de f_balance, f_apr, f_min_card / f_min_loan, y «Tipo» va antes de «Nombre».
// Mide, por los toques (Deudas › «+ Agregar una deuda»; Deudas › la parada › «Cambiar»): cada rótulo letra por letra; al tocar Préstamo, Tarjeta y
// Compra a cuotas el rótulo del pago sigue la regla (la compra a cuotas con wz_cuo_l, como antes); «Tipo» arriba de «Nombre»; los mismos campos con los
// mismos valores que con la capa 98 apagada (window.__v8RotulosDeuda = false); en cada fila de dos campos, los dos campos abajo a la misma altura (±1 px);
// nada fuera de la pantalla; «Guardar» sin tocar no cambia lo guardado. Controles: con la capa apagada salen f_balance, f_apr, f_min_*; «Sus datos»
// (dv_*) igual. Datos: falta204/pro.json. 440/390/320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/rotulos200.cjs   (APP=otra/index.html). MUTANTE=1 la capa apagada: tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang, off }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(({ v, off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (off) window.__v8RotulosDeuda = false; },
    { v: JSON.stringify(d), off });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.locator('nav [data-action=tab][data-tab=debts]').first().click(); await pg.waitForTimeout(800);
  return pg;
}
const LEER = () => { const own = l => { if (!l) return null; const tn = [...l.childNodes].find(n => n.nodeType === 3 && n.nodeValue.trim()); return tn ? tn.nodeValue.trim() : l.textContent.trim(); };
  const vis = e => e && e.offsetParent !== null; const B = document.getElementById('sheetBody'); if (!B) return null;
  const lab = id => own(id === 'dMin' ? document.getElementById('dMinL') : B.querySelector(`label[for="${id}"]`));
  const R = e => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom }; };
  const filas = [...B.querySelectorAll('.two')].filter(vis).map(f => [...f.querySelectorAll('input')].filter(vis).map(i => Math.round(R(i).b)));
  const campos = [...B.querySelectorAll('input')].map(i => [i.id, i.value, vis(i)]);
  const tipoTop = document.getElementById('dType') ? R(document.getElementById('dType')).t : null, nomTop = document.getElementById('dName') ? R(document.getElementById('dName')).t : null;
  const fuera = [...B.querySelectorAll('label,input,button,.seg,p')].filter(vis).some(e => { const r = R(e); return r.l < -0.5 || r.r > innerWidth + 0.5; });
  return { bal: lab('dBal'), apr: lab('dApr'), min: lab('dMin'), tipoArriba: tipoTop !== null && nomTop !== null && tipoTop < nomTop, filas, campos, fuera, sw: document.documentElement.scrollWidth, vw: innerWidth }; };
const T = (pg, k) => pg.evaluate(k => t(k), k);
async function tipo(pg, v) { await pg.locator(`#sheetBody [data-action=dtype][data-v=${v}]`).click(); await pg.waitForTimeout(300); }

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k0 = `${W} ${tema} ${lang}`;
    const ref = await abrir(br, { W, tema, lang, off: true }), pg = await abrir(br, { W, tema, lang, off: MUT === '1' });
    const K = {}; for (const x of ['wz_bal_l', 'wz_rate_l', 'wz_min_card_l', 'wz_min_loan_l', 'wz_cuo_l', 'f_balance', 'f_apr', 'f_min_card', 'f_min_loan']) K[x] = await T(pg, x);
    // 1 · «+ Agregar una deuda»: tarjeta, préstamo, compra a cuotas y de vuelta a tarjeta
    for (const p of [ref, pg]) { await p.locator('#view button.add[data-action=edit]').click(); await p.waitForTimeout(700); }
    for (const v of ['card', 'loan', 'cuotas', 'card']) {
      const k = `${k0} nueva ${v}`; if (v !== 'card' || true) { await tipo(ref, v); await tipo(pg, v); }
      const a = await ref.evaluate(LEER), b = await pg.evaluate(LEER);
      ok(!!a && !!b, `${k}: no se abrió la hoja`); if (!a || !b) continue;
      if (v !== 'cuotas') {
        ok(b.bal === K.wz_bal_l && b.apr === K.wz_rate_l, `${k}: saldo «${b.bal}», tasa «${b.apr}»`);
        ok(b.min === (v === 'card' ? K.wz_min_card_l : K.wz_min_loan_l), `${k}: el pago dice «${b.min}»`);
        ok(a.bal === K.f_balance && a.apr === K.f_apr && a.min === (v === 'card' ? K.f_min_card : K.f_min_loan), `${k}: control, con la capa apagada «${a.bal}» / «${a.apr}» / «${a.min}»`);
      } else ok(b.min === K.wz_cuo_l && a.min === K.wz_cuo_l, `${k}: compra a cuotas «${b.min}» / «${a.min}»`);
      ok(b.tipoArriba && !a.tipoArriba, `${k}: «Tipo» arriba de «Nombre»: ${b.tipoArriba} (apagada ${a.tipoArriba})`);
      ok(JSON.stringify(b.campos) === JSON.stringify(a.campos), `${k}: los campos cambiaron`);
      ok(b.filas.every(f => f.length < 2 || Math.max(...f) - Math.min(...f) <= 1), `${k}: una fila de dos campos no está pareja abajo ${JSON.stringify(b.filas)}`);
      ok(!b.fuera && b.sw <= b.vw, `${k}: algo se sale de la pantalla`);
    }
    await ref.close(); await pg.close();
    // 2 · «Cambiar» de una tarjeta y de un préstamo: la parada › su hoja › «Cambiar»; «Guardar» sin tocar no cambia nada
    for (const [id, v] of [['d1', 'card'], ['d2', 'loan']]) {
      const k = `${k0} cambiar ${id}`;
      const r2 = await abrir(br, { W, tema, lang, off: true }), p2 = await abrir(br, { W, tema, lang, off: MUT === '1' });
      for (const p of [r2, p2]) { const fila = p.locator(`#view .rc-ruta .row-btn[data-id=${id}]`).first(); await fila.scrollIntoViewIfNeeded(); await fila.click(); await p.waitForTimeout(800);
        p._dv = await p.evaluate(() => { const r = document.getElementById('dvRows'); return r ? r.innerText.replace(/\s+/g, ' ').trim() : null; });
        await p.locator('#sheet .rc-edit[data-action=edit]').first().click(); await p.waitForTimeout(800); }
      ok(p2._dv !== null && p2._dv === r2._dv, `${k}: «Sus datos» cambió: «${p2._dv}» contra «${r2._dv}»`);
      const a = await r2.evaluate(LEER), b = await p2.evaluate(LEER);
      ok(!!a && !!b && b.bal === K.wz_bal_l && b.apr === K.wz_rate_l && b.min === (v === 'card' ? K.wz_min_card_l : K.wz_min_loan_l), `${k}: «${b && b.bal}» / «${b && b.apr}» / «${b && b.min}»`);
      ok(!!a && !!b && b.tipoArriba && JSON.stringify(b.campos) === JSON.stringify(a.campos), `${k}: orden o campos`);
      const antes = await p2.evaluate(() => localStorage.getItem('homecoming.v7.proto'));
      await p2.locator('#sheetBody [data-action=debt-save]').click(); await p2.waitForTimeout(900);
      const despues = await p2.evaluate(() => JSON.stringify(JSON.parse(localStorage.getItem('homecoming.v7.proto')).debts));
      ok(despues === JSON.stringify(JSON.parse(antes).debts), `${k}: «Guardar» sin tocar cambió las deudas`);
      ok(p2._err.length === 0 && r2._err.length === 0, `${k}: consola ${p2._err.concat(r2._err).slice(0, 2).join(' / ')}`);
      await r2.context().close(); await p2.context().close();
    }
    ok(pg._err.length === 0 && ref._err.length === 0, `${k0}: consola ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
