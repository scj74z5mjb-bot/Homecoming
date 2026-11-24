// spec 6v8.65 (Wil 24 nov 02:38:39Z, «1. Si» al hallazgo 1 de Diseño con Mobbin): en «¿Borrar todo?» el botón «Borrar» va en el rojo de
// «Quitar» (.btn.danger, --red). Llega por el camino de la persona: Ajustes › «Tus datos» › «Borrar todo». Mide: la pregunta y los dos
// botones dicen lo mismo que antes (reset_confirm, erase, cancel); «Borrar» tiene .danger y el mismo fondo y letra que «Quitar» de la
// pregunta de quitar una deuda (remove_confirm, remove_short); el contraste de «Borrar» con su letra es de 4,5:1 o más (WCAG 1.4.3, letra
// normal), de día y de noche; «Cancelar» no borra nada (S y localStorage iguales) y la pregunta se cierra; reset_confirm_sync (respaldo
// encendido) también va en rojo; control: otra pregunta sin danger sigue sin rojo. 440 y 320, día y noche, ES y EN; consola sin errores.
// MUTANTE=1 (window.__v8BorrarRojo = false) tiene que fallar. Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/borrarrojo.cjs
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
const fallas = []; const cuenta = {}; let casos = 0; const contrastes = {};
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const lum = rgb => { const [r, g, b] = rgb.match(/[\d.]+/g).slice(0, 3).map(Number).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const contraste = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const lang of ['es', 'en']) for (const W of [440, 320]) for (const tema of ['light', 'dark']) {
    const tag = `${lang}-${W}-${tema}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8BorrarRojo = false; });
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof shSettings === 'function');
    await pg.evaluate(([l, th]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2; save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); }, [lang, tema]);
    await pg.waitForTimeout(400);
    // la referencia: «Quitar» de la pregunta de quitar una deuda
    const ref = await pg.evaluate(async () => { const p = ask(t('remove_confirm', { name: S.debts[0].name }), t('remove_short'), true); await new Promise(r => setTimeout(r, 300));
      const y = document.getElementById('confirmYes'), cs = getComputedStyle(y), o = { bg: cs.backgroundColor, fg: cs.color, danger: y.classList.contains('danger') };
      document.getElementById('confirmNo').click(); await p; return o; });
    await pg.waitForTimeout(400);
    // el camino de la persona
    await pg.evaluate(() => shSettings()); await pg.waitForTimeout(500);
    const g = await pg.$('#view [data-g="datos"] .reac-ir'); ok('camino', !!g, tag + ' no está «Tus datos» en Ajustes');
    if (g) { await g.click(); await pg.waitForTimeout(500); }
    const rb = await pg.$('[data-action="reset"]:visible'); ok('camino', !!rb, tag + ' no está «Borrar todo» en «Tus datos»');
    const antes = await pg.evaluate(() => ({ s: JSON.stringify(S), ls: JSON.stringify(Object.assign({}, localStorage)) }));
    if (rb) { await rb.scrollIntoViewIfNeeded(); await rb.click(); await pg.waitForTimeout(500); }
    const q = await pg.evaluate(() => { const y = document.getElementById('confirmYes'), n = document.getElementById('confirmNo'), cs = getComputedStyle(y);
      return { open: document.getElementById('confirm').classList.contains('open'), msg: document.getElementById('confirmText').textContent, espMsg: t('reset_confirm'),
        yes: y.textContent, espYes: t('erase'), no: n.textContent, espNo: t('cancel'), danger: y.classList.contains('danger'), bg: cs.backgroundColor, fg: cs.color }; });
    ok('pregunta', q.open && q.msg === q.espMsg, `${tag} la pregunta: ${q.open} «${q.msg}»`);
    ok('textos', q.yes === q.espYes && q.no === q.espNo, `${tag} botones «${q.yes}» / «${q.no}»`);
    ok('rojo', q.danger, tag + ' «Borrar» sin .danger');
    ok('igual-quitar', ref.danger && q.bg === ref.bg && q.fg === ref.fg, `${tag} «Borrar» ${q.bg}/${q.fg} y «Quitar» ${ref.bg}/${ref.fg}`);
    const c = contraste(q.bg, q.fg); contrastes[tema] = Math.min(contrastes[tema] || 99, c);
    ok('contraste', c >= 4.5, `${tag} contraste de «Borrar» ${c.toFixed(2)}:1 (${q.bg} con ${q.fg})`);
    await pg.click('#confirmNo'); await pg.waitForTimeout(500);
    const desp = await pg.evaluate(() => ({ s: JSON.stringify(S), ls: JSON.stringify(Object.assign({}, localStorage)), open: document.getElementById('confirm').classList.contains('open') }));
    ok('cancelar', !desp.open && desp.s === antes.s && desp.ls === antes.ls, `${tag} «Cancelar»: abierta ${desp.open}, S igual ${desp.s === antes.s}, localStorage igual ${desp.ls === antes.ls}`);
    // con el respaldo encendido la pregunta es reset_confirm_sync (la capa 91 la mira por su texto)
    const sy = await pg.evaluate(async () => { const p = ask(t('reset_confirm_sync'), t('erase')); await new Promise(r => setTimeout(r, 300));
      const d = document.getElementById('confirmYes').classList.contains('danger'); document.getElementById('confirmNo').click(); await p;
      const p2 = ask(t('demo_confirm', { name: 'x' }).slice(0, 5) + ' control', t('save')); await new Promise(r => setTimeout(r, 300));
      const d2 = document.getElementById('confirmYes').classList.contains('danger'); document.getElementById('confirmNo').click(); await p2; return { d, d2 }; });
    ok('rojo-sync', sy.d, tag + ' reset_confirm_sync sin rojo');
    ok('control', !sy.d2, tag + ' una pregunta sin danger salió en rojo');
    ok('consola', err.length === 0, tag + ' consola: ' + err.slice(0, 2).join(' / '));
    await ctx.close();
  }
  await br.close();
  const res = Object.entries(cuenta).map(([k, v]) => `${k} ${v[0]} de ${v[1]}`).join(' · ');
  fallas.slice(0, 20).forEach(f => console.log('  ✗ ' + f)); if (fallas.length > 20) console.log(`  … y ${fallas.length - 20} más`);
  console.log('contraste más bajo: ' + Object.entries(contrastes).map(([k, v]) => `${k} ${v.toFixed(2)}:1`).join(' · '));
  console.log('\nborrarrojo: ' + res); console.log(`${casos - fallas.length} de ${casos}`); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
