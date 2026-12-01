// Arnés de la maqueta «Progreso» (tanda 5). Copia de ../reacomodo-tu-plata/h.js con puertos propios: 8161 = v8 de hoy (wv8/app), 8162 = 7.114 (w114/app).
// Reloj fijo en 2026-11-11T10:00:00-06:00, service worker bloqueado, ejemplo «base». No escribe nada en wv8/ ni en w114/.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTOS = { v8: 8161, a114: 8162 };
const CARPETA = { v8: S0 + '/wv8/app', a114: S0 + '/w114/app' };
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname;
let srv = [];
async function servir() {
  const http = require('http');
  const vivo = k => new Promise(r => http.get('http://127.0.0.1:' + PUERTOS[k] + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
  for (const k of Object.keys(PUERTOS)) {
    if (await vivo(k)) continue; // ya sirve (otra corrida mía): se usa ese
    srv.push(spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTOS[k]), '--bind', '127.0.0.1'], { cwd: CARPETA[k], stdio: 'ignore' }));
  }
  for (const k of Object.keys(PUERTOS)) { let ok = false; for (let i = 0; i < 60 && !ok; i++) { ok = await vivo(k); if (!ok) await new Promise(r => setTimeout(r, 200)); } if (!ok) throw new Error('no sirve el puerto ' + PUERTOS[k]); }
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
async function nuevo(br, w, h, cual, extra) {
  const ctx = await br.newContext({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', ...(extra || {}) });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PUERTOS[cual || 'v8'] + '/index.html'); await pg.waitForTimeout(2200);
  return [ctx, pg];
}
// Estados del encargo:
//  base       · el ejemplo «base» (con «Préstamo Popular» renombrado a «Préstamo personal»: sin marcas en las capturas)
//  nueva      · persona nueva: ningún pago anotado, ahorro en ₡0 sin entradas ni salidas; los logros que quedan son los que la app da sola por tener plan y lo básico
//  muchos     · más de 20 pagos: el ejemplo «small» de la app («Muchas deudas pequeñas», 5 deudas y 20 pagos) más dos pagos extra anotados por el camino real: 22
//  sin-ahorro · ahorro en ₡0, sin entradas ni salidas y sin ahorro al mes
//  ahorro-3m  · los 3 meses completos: se agrega lo que falta con «Agregué» (el camino real: queda anotado con fecha de hoy y con el sticker que trajo)
//  sin-deudas · se quitan con «Quitar» y su confirmación (el camino real)
//  pagadas    · todas las deudas pagadas: «Anotar un pago extra» por el saldo de cada deuda (el camino real: cada pago guarda el sticker que trajo)
//  largo      · nombres y montos largos (₡1,116,220,000 y ₡11,162,200)
//  pro        · PRO encendido con los 5 grupos de fábrica
const ESTADOS = ['base', 'nueva', 'muchos', 'sin-ahorro', 'ahorro-3m', 'sin-deudas', 'pagadas', 'largo', 'pro'];
async function estado(pg, st, th, tabQ) {
  await pg.evaluate(cfg => {
    const { st, th } = cfg;
    if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true);
    loadDemo(st === 'muchos' ? 'small' : 'base'); S.theme = th; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; S.swHint = true;
    S.pro = { on: false, g: [], q: { on: false, a: 0 } };
    S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); // sin marcas en las capturas
    if (st === 'pro') {
      const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
      const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
    }
    if (st === 'nueva') { S.payments = []; S.fund.balance = 0; S.fund.log = []; S.earned = []; }
    if (st === 'sin-ahorro') { S.fund.balance = 0; S.fund.log = []; S.fund.monthly = 0; S.earned = (S.earned || []).filter(x => !/^fund/.test(x)); }
    if (st === 'largo') {
      S.salary = 11162200; S.essentials = 4200000;
      S.debts[0].name = 'Tarjeta de crédito de la tienda de electrodomésticos'; S.debts[1].name = 'Préstamo personal para la remodelación de la casa';
      S.debts[2].balance = 1116220000; S.debts[2].min = 21500000; S.budget = 21500000 + 165000 + 140000;
      S.payments[3].total = 11162200; S.payments[3].interest = 9702000;
      S.fund.balance = 1116220000; S.fund.log[3].amount = 11162200;
    }
    save(true); applyTheme(); tab = cfg.tabQ || 'progress'; render();
  }, { st, th, tabQ });
  await pg.waitForTimeout(250);
  if (st === 'ahorro-3m') {
    // el camino real: «Agregué», el monto que falta para 3 × lo básico, guardar
    await pg.evaluate(() => { tab = 'progress'; render(); const b = document.querySelector('#view [data-action=fund][data-k=add]'); b.click(); });
    await pg.waitForTimeout(500);
    await pg.evaluate(() => { const i = document.querySelector('#sheetBody input'); const v = 3 * S.essentials - S.fund.balance; i.value = String(v); i.dispatchEvent(new Event('input', { bubbles: true })); });
    await pg.evaluate(() => { const b = document.querySelector('#sheetBody [data-action=fund-save]') || [...document.querySelectorAll('#sheetBody button')].find(x => /Guardar|Agregar|Listo/.test(x.innerText)); b.click(); });
    await pg.waitForTimeout(700);
  }
  // un pago extra por el camino real: la hoja «Anotar un pago extra», deuda, monto, «Anotar el pago extra»
  const extra = async (id, monto) => {
    await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); tab = 'today'; render(); document.querySelector('#view [data-action=extra]').click(); });
    await pg.waitForTimeout(450);
    await pg.evaluate(a => { const s = document.getElementById('xDebt'); s.value = a.id; s.dispatchEvent(new Event('change', { bubbles: true })); const i = document.getElementById('xAmt'); i.value = String(a.monto); i.dispatchEvent(new Event('input', { bubbles: true })); }, { id, monto });
    await pg.waitForTimeout(250);
    await pg.evaluate(() => document.getElementById('xBtn').click());
    await pg.waitForTimeout(700);
    await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); const tt = document.getElementById('toast'); if (tt) tt.classList.remove('on'); });
    await pg.waitForTimeout(200);
  };
  if (st === 'muchos') { // «small» trae 20 pagos: dos pagos extra de ₡10,000 por el camino real y quedan 22
    const id = await pg.evaluate(() => S.debts.filter(d => d.balance > 50000)[0].id);
    await extra(id, 10000); await extra(id, 10000);
  }
  if (st === 'pagadas') { // todas pagadas: un pago extra por el saldo de cada deuda, por el camino real
    const L = await pg.evaluate(() => S.debts.filter(d => d.balance > 0.005).map(d => ({ id: d.id, b: d.balance })));
    for (const x of L) await extra(x.id, x.b);
  }
  if (st === 'sin-deudas') {
    for (let i = 0; i < 6; i++) {
      const id = await pg.evaluate(() => (S.debts.find(d => d.balance > 0.005) || {}).id); if (!id) break;
      await pg.evaluate(id => { debtRemove(id); }, id); await pg.waitForTimeout(500);
      await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => x.innerText.trim() === 'Quitar'); if (c) c.click(); });
      await pg.waitForTimeout(700);
    }
  }
  await pg.evaluate(tq => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(); const tt = document.getElementById('toast'); if (tt) tt.classList.remove('on'); tab = tq || 'progress'; render(); scrollTo(0, 0); }, tabQ);
  await pg.waitForTimeout(500);
}
// la capa: data-reac en <html>, reac.css y reac.js. extra = atributos de variante (por ejemplo { reacResto: 'otras' })
async function capa(pg, prop, extra) {
  await pg.addStyleTag({ content: CAPTURA_CSS });
  if (!prop) return;
  await pg.evaluate(a => { document.documentElement.setAttribute('data-reac', a.p); for (const [k, v] of Object.entries(a.x || {})) document.documentElement.dataset[k] = v; }, { p: prop, x: extra });
  await pg.addStyleTag({ content: fs.readFileSync(path.join(AQUI, 'reac.css'), 'utf8') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(AQUI, 'reac.js'), 'utf8') });
  await pg.evaluate(() => { render(); });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(700);
}
// Los estados se arman UNA vez por los caminos reales (estado) y se guardan como datos (JSON de S); después se reponen tal cual en cualquier
// página, ancho y tema. Reponer no inventa nada: son los mismos datos que dejó la app.
async function guardarEstados(pg, lista) { const C = {}; for (const st of (lista || ESTADOS)) { await estado(pg, st, 'light'); C[st] = await pg.evaluate(() => JSON.stringify(S)); } return C; }
async function reponer(pg, json, th, tabQ) {
  await pg.evaluate(a => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(); S = JSON.parse(a.json); S.theme = a.th; save(true); applyTheme();
    const tt = document.getElementById('toast'); if (tt) tt.classList.remove('on'); tab = 'debts'; render(); tab = a.tabQ || 'progress'; render(); scrollTo(0, 0); }, { json, th, tabQ });
  await pg.waitForTimeout(250);
}
const PROPS = ['lo-que-llevas', 'camino-recorrido'];
module.exports = { ESTADOS, PROPS, guardarEstados, reponer, servir, cerrar, nuevo, estado, capa, PUERTOS, CAPTURA_CSS, S0 };
