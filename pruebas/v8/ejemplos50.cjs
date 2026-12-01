// spec 6v8.50 (Wil 20 nov 06:48:46Z y 06:50:34Z): «Datos de ejemplo» solo donde prueba Wil. La escribió quien construye.
// Qué mide, a 440 y 320, de día y de noche, en siete lugares (beta-prueba, el proto de Wil, otra rama de Netlify, beta, producción, localhost y file:):
//  A · la bienvenida trae «Ver con datos de ejemplo» (onb-demo) solo en beta-prueba, proto-v8-wil (6v8.50 punto 6), localhost y file:; «Empezar» (onb-next) siempre (control).
//  B · Ajustes trae la fila «Datos de ejemplo» (more) solo en esos tres; «Ver el recorrido otra vez» (tour) siempre (control).
//  C · en la beta y en producción, un toque a un botón demo-load que aparezca igual no carga el ejemplo.
//  D · nada se sale a lo ancho y la página no tira errores.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/ejemplos50.cjs · APP= otra index.html
//   MUTANTE=1 apaga la capa (window.__v8Ejemplos = false): tiene que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const LUGARES = [
  ['beta-prueba', 'beta-prueba--nacatamal.netlify.app', true],
  ['proto de Wil', 'proto-v8-wil--nacatamal.netlify.app', true],   // 6v8.50 punto 6 (Wil 1 dic 21:25:21Z)
  ['otra rama', 'proto-otra--nacatamal.netlify.app', false],          // control: solo el proto de Wil
  ['beta', 'beta--nacatamal.netlify.app', false],
  ['producción', 'nacatamal.netlify.app', false],
  ['localhost', 'localhost', true],
  ['file', null, true],
];
const visibles = (pg, sel) => pg.evaluate(s => [...document.querySelectorAll(s)].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).length, sel);

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const [nombre, host, sale] of LUGARES) for (const W of [440, 320]) for (const tema of ['light', 'dark']) {
    const id = `${nombre} ${W} ${tema}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    if (host) await pg.addInitScript(h => { window.__v8EjHost = h; }, host);
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Ejemplos = false; });
    await pg.clock.setFixedTime(new Date('2026-11-20T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof shSettings === 'function');
    await pg.evaluate(t => { S.theme = t; render(); }, tema);
    // A · la bienvenida
    await pg.waitForSelector('[data-action="onb-next"]');
    ok('A control', (await visibles(pg, '[data-action="onb-next"]')) === 1, id + ': no está «Empezar»');
    const nA = await pg.evaluate(() => document.querySelectorAll('[data-action="onb-demo"]').length);
    ok('A bienvenida', sale ? (await visibles(pg, '[data-action="onb-demo"]')) === 1 : nA === 0, `${id}: onb-demo ${nA}, se esperaba ${sale ? 1 : 0}`);
    ok('D ancho', await pg.evaluate(w => document.documentElement.scrollWidth <= w, W), id + ': bienvenida más ancha que la pantalla');
    // B · Ajustes, con datos propios (no de ejemplo)
    await pg.evaluate(t => { loadDemo('base'); S.demo = null; S.onboarded = true; S.toured = true; S.swHint = true; S.theme = t;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; save(true); render(); shSettings(); render(); }, tema);
    await pg.waitForTimeout(400);
    const nB = await pg.evaluate(() => document.querySelectorAll('[data-action="more"]').length);
    const nT = await pg.evaluate(() => document.querySelectorAll('[data-action="tour"]').length);
    ok('B control', nT >= 1, id + ': Ajustes sin «Ver el recorrido otra vez»');
    ok('B Ajustes', sale ? nB === 1 : nB === 0, `${id}: more ${nB}, se esperaba ${sale ? 1 : 0}`);
    ok('D ancho', await pg.evaluate(w => document.documentElement.scrollWidth <= w, W), id + ': Ajustes más ancho que la pantalla');
    // C · el toque no carga el ejemplo (solo donde no salen)
    if (!sale) {
      const r = await pg.evaluate(() => { const b = document.createElement('button'); b.dataset.action = 'demo-load'; b.dataset.k = 'base';
        b.textContent = 'x'; document.body.appendChild(b); const antes = S.demo; b.click(); return { antes, despues: S.demo, sigue: document.body.contains(b) }; });
      await pg.waitForTimeout(200);
      const d = await pg.evaluate(() => S.demo);
      ok('C toque', r.despues === r.antes && d == null && !r.sigue, `${id}: ${JSON.stringify(r)} demo=${d}`);
    }
    ok('D errores', err.length === 0, id + ': ' + err.join(' | '));
    await ctx.close();
  }
  await br.close();
  const res = Object.fromEntries(Object.entries(cuenta).map(([k, [a, b]]) => [k, `${a} de ${b}`]));
  console.log(JSON.stringify({ total: `${casos - fallas.length} de ${casos}`, reglas: res, fallas: fallas.slice(0, 30), mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
