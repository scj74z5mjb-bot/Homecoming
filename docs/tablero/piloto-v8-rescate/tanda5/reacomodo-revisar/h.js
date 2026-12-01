// Arnés de la maqueta de «Revisar mi plan paso a paso» (tanda 5). Copia de ../reacomodo-tu-plata/h.js con dos puertos propios: 8191 = v8 de hoy (wv8/app), 8192 = 7.114 (w114/app).
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTOS = { v8: 8191, a114: 8192 };
const CARPETA = { v8: S0 + '/wv8/app', a114: S0 + '/w114/app' };
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname;
let srv = [];
async function servir() {
  const http0 = require('http');
  for (const k of Object.keys(PUERTOS)) {
    // si el puerto ya sirve (otra prueba mía corriendo), se usa ese servidor y no se lanza otro
    const ya = await new Promise(r => http0.get('http://127.0.0.1:' + PUERTOS[k] + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
    if (ya) continue;
    const p = spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTOS[k]), '--bind', '127.0.0.1'], { cwd: CARPETA[k], stdio: 'ignore' });
    srv.push(p);
  }
  const http = require('http');
  for (const k of Object.keys(PUERTOS)) for (let i = 0; i < 60; i++) {
    const ok = await new Promise(r => http.get('http://127.0.0.1:' + PUERTOS[k] + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
    if (ok) break; await new Promise(r => setTimeout(r, 200));
  }
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
async function nuevo(br, w, h, cual, extra) { // extra: opciones del contexto (ver.js pide hasTouch para tocar de verdad, sin el borde de foco del teclado)
  const ctx = await br.newContext({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', ...(extra || {}) });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PUERTOS[cual || 'v8'] + '/index.html'); await pg.waitForTimeout(2200);
  return [ctx, pg];
}
// Grupos del PRO: los 5 de fábrica, lo básico del ejemplo repartido (la suma tiene que ser igual a lo básico, bgState().ok)
const PRO_JS = (e, gastos) => {
  const ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
  let a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
  return a;
};
// Estados (encargo): base · gastos (sin PRO, anotado en Comida) · pro · pro-gastos (anotado en dos grupos, Gustitos se pasa) · sin-anual · cero · negativo ·
// sin-ahorro · sin-deudas (se quitan con «Quitar», el camino real) · largo (₡11,162,200 y nombres largos; con PRO: pro-largo)
const ESTADOS = ['base', 'gastos', 'pro', 'pro-gastos', 'sin-anual', 'cero', 'negativo', 'sin-ahorro', 'sin-deudas', 'largo', 'pro-largo'];
async function estado(pg, st, th) {
  await pg.evaluate(cfg => {
    const { st, th } = cfg;
    loadDemo('base'); S.theme = th; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2;
    // loadDemo() conserva el PRO y sus grupos de antes: sin PRO se apaga y se borran (si no, un estado arrastra al siguiente)
    if (!/^pro/.test(st)) S.pro = { on: false, g: [], q: { on: false, a: 0 } };
    if (/^pro/.test(st)) {
      const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
      const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
      if (st === 'pro-largo') { S.pro.grp[2].n = 'Pasajes, gasolina y parqueo'; S.pro.grp[3].n = 'Familia, salud y medicinas'; }
    }
    if (st === 'sin-anual') S.yearly = [];
    if (st === 'sin-ahorro') S.fund.monthly = 0;
    if (/largo/.test(st)) { S.salary = 11162200; S.yearly.forEach((y, i) => { if (i === 0) y.name = 'Marchamo y revisión técnica del carro'; }); }
    save(true); applyTheme(); tab = 'savings'; render();
    // gastos con la función de la app que los anota (la misma de «Anotar en {grupo}»: proAdd)
    if (st === 'gastos') proAdd(45000, 'comida', '', 'mano');
    if (st === 'pro-gastos' || st === 'pro-largo') { proAdd(45000, 'comida', '', 'mano'); proAdd(92000, 'gustos', '', 'mano'); }
    if (st === 'cero') { S.salary = S.salary - leftNow(); }
    if (st === 'negativo') { S.salary = S.salary - leftNow() - 50000; }
    save(true); render();
  }, { st, th });
  if (st === 'sin-deudas') {
    // el camino real: «Quitar» cada deuda y confirmar
    for (let i = 0; i < 6; i++) {
      const id = await pg.evaluate(() => (S.debts.find(d => d.balance > 0.005) || {}).id); if (!id) break;
      await pg.evaluate(id => { debtRemove(id); }, id); await pg.waitForTimeout(500); // sin esperar la promesa: debtRemove espera la confirmación
      await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => x.innerText.trim() === 'Quitar'); if (c) c.click(); });
      await pg.waitForTimeout(700);
    }
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(); tab = 'savings'; render(); });
  }
  await pg.waitForTimeout(500);
}
async function capa(pg, prop) {
  await pg.addStyleTag({ content: CAPTURA_CSS });
  if (!prop) return;
  await pg.evaluate(p => document.documentElement.setAttribute('data-reac', p), prop);
  await pg.addStyleTag({ content: fs.readFileSync(path.join(AQUI, 'reac.css'), 'utf8') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(AQUI, 'reac.js'), 'utf8') });
  await pg.evaluate(() => { render(); });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(800);
}
module.exports = { ESTADOS, servir, cerrar, nuevo, estado, capa, PUERTOS, CAPTURA_CSS };
