// Arnés de la maqueta «Hoy» (tanda 5). Copia de ../reacomodo-tu-plata/h.js con dos puertos propios: 8151 = v8 de hoy (wv8/app), 8152 = 7.114 (w114/app).
// Reloj fijo en 2026-11-11T10:00:00-06:00. No cambia nada dentro de wv8/ ni de w114/.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTOS = { v8: 8151, a114: 8152 };
const CARPETA = { v8: S0 + '/wv8/app', a114: S0 + '/w114/app' };
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname;
let srv = [];
async function servir() {
  const http = require('http');
  const vivo = k => new Promise(r => http.get('http://127.0.0.1:' + PUERTOS[k] + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
  for (const k of Object.keys(PUERTOS)) {
    if (await vivo(k)) continue; // otra prueba mía ya lo sirve
    srv.push(spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTOS[k]), '--bind', '127.0.0.1'], { cwd: CARPETA[k], stdio: 'ignore' }));
  }
  for (const k of Object.keys(PUERTOS)) { let ok = false; for (let i = 0; i < 60 && !ok; i++) { ok = await vivo(k); if (!ok) await new Promise(r => setTimeout(r, 200)); } if (!ok) throw new Error('no sirve el puerto ' + PUERTOS[k]); }
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
async function nuevo(br, w, h, cual, opt) {
  const ctx = await br.newContext(Object.assign({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' }, opt || {}));
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PUERTOS[cual || 'v8'] + '/index.html'); await pg.waitForTimeout(2200);
  return [ctx, pg];
}
// Estados del encargo. Cada uno sale de un ejemplo de la app (loadDemo) y, donde hay un camino real, se llega con clics («Ya pagué», «Quitar»).
//  base          los 3 pagos sin pagar; el primero atrasado (hoy es 11 y la Tarjeta tocaba el 5)
//  uno-pagado    «Ya pagué» de la franja y «Anotar el pago»: la Tarjeta queda pagada
//  todos-pagados los tres pagos anotados
//  sin-deudas    las tres deudas quitadas con «Quitar» (el camino real)
//  una-deuda     queda solo la Tarjeta (la app no pone «Ver los N pagos del mes»: pone «Recordármelo en el calendario»)
//  cuotas        el ejemplo «cuotas» de la app (una tarjeta y cuatro compras a cuotas)
//  siete         el ejemplo «small» (5 deudas, 3 ya pagadas este mes) más tres deudas sin marca: 7 pagos en el mes (2 ya pagados)
//  dia-pago-hoy  el día de pago es hoy (11)
//  sin-dia-pago  día de pago sin confirmar (30, S.diaOk apagado) con PRO: sale la tarjeta «¿Te pagan el 30?»
//  sin-basico    sin lo básico anotado: la fila dice «Anotá lo básico para ver cuánto te queda.»
//  no-alcanza    lo que te queda es negativo: «No alcanza por ₡…»
//  largo         nombres largos y montos de ₡1,116,220,000
//  pro           PRO encendido con sus cinco grupos
//  quincena      el ejemplo «cards» de la app: el día de pago (15) cae ANTES de dos pagos del mes (22 y 27)
const ESTADOS = ['base', 'uno-pagado', 'todos-pagados', 'sin-deudas', 'una-deuda', 'cuotas', 'siete', 'dia-pago-hoy', 'sin-dia-pago', 'sin-basico', 'no-alcanza', 'largo', 'pro', 'quincena'];
const SIN_MARCA = () => { // nombres sin marca en las capturas (los ejemplos de la app traen tres con marca: se renombran solo aquí)
  const M = { 'Préstamo Popular': 'Préstamo personal', 'Tarjeta Credix': 'Tarjeta', 'Celular en Gollo': 'Celular' };
  S.debts.forEach(d => { if (M[d.name]) d.name = M[d.name]; });
};
async function pagar(pg) { // el camino real: «Ya pagué» de la franja y «Anotar el pago» de la hoja
  await pg.evaluate(() => { const b = document.querySelector('#view .pila [data-action=pay]'); if (!b) throw new Error('no hay «Ya pagué»'); b.click(); });
  await pg.waitForTimeout(700);
  await pg.evaluate(() => { const b = document.querySelector('#sheet [data-action=pay-confirm]'); if (!b) throw new Error('no hay «Anotar el pago»'); b.click(); });
  await pg.waitForTimeout(1500);
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); });
  await pg.waitForTimeout(400);
}
async function quitar(pg, quedan) { // el camino real: «Quitar» y confirmar
  for (let i = 0; i < 8; i++) {
    const id = await pg.evaluate(q => { const L = S.debts.filter(d => d.balance > 0.005); return L.length > q ? L[L.length - 1].id : null; }, quedan); if (!id) break;
    await pg.evaluate(id => { debtRemove(id); }, id); await pg.waitForTimeout(500);
    await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => x.innerText.trim() === 'Quitar'); if (c) c.click(); });
    await pg.waitForTimeout(700);
  }
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); });
}
// Para medir rápido: la primera vez se llega al estado por su camino real (clics); el S que queda se guarda y las demás veces se repone tal cual
// (mismo dato, sin repetir los clics). MEMO=0 lo apaga.
const MEMO = new Map();
async function estado(pg, st, th, opt) {
  opt = opt || {};
  const llave = new URL(pg.url()).port + '-' + st + (opt.en ? '-en' : '') + (opt.marca ? '-marca' : ''); // por servidor: lo de la 7.114 no se repone en la v8
  if (opt.memo && MEMO.has(llave) && process.env.MEMO !== '0') {
    await pg.evaluate(c => { S = JSON.parse(c.json); S.theme = c.th; save(true); applyTheme(); try { justPaid = false; } catch (e) {} if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); tab = 'debts'; render(); tab = 'today'; render(); scrollTo(0, 0); }, { json: MEMO.get(llave), th });
    await pg.waitForTimeout(120); return;
  }
  await pg.evaluate(cfg => {
    const { st, th } = cfg;
    loadDemo(st === 'cuotas' ? 'cuotas' : st === 'siete' ? 'small' : st === 'quincena' ? 'cards' : 'base'); S.theme = th; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; S.swHint = true;
    S.name = ''; // loadDemo() conserva el nombre de antes: se borra para que el nombre largo de «largo» no pase a los demás estados
    if (cfg.en) S.lang = 'en';
    S.pro = { on: false, g: [], q: { on: false, a: 0 } }; // loadDemo() conserva el PRO de antes: se apaga para que un estado no arrastre al siguiente
    if (st === 'pro' || st === 'sin-dia-pago') {
      const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
      const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
    }
    if (st === 'siete') { // tres deudas más, sin marca, con su mínimo sumado al pago del mes
      S.debts.push({ id: 'x6', name: 'Tarjeta oro', type: 'card', balance: 300000, apr: 30, min: 15000, due: 12, ins: 0 }, { id: 'x7', name: 'Préstamo de la moto', type: 'loan', balance: 800000, apr: 22, min: 35000, due: 21, ins: 0 }, { id: 'x8', name: 'Préstamo de estudio', type: 'loan', balance: 950000, apr: 9, min: 30000, due: 27, ins: 0 });
      S.budget += 80000; S.salary += 80000;
    }
    if (st === 'dia-pago-hoy') { S.payday = today().getDate(); S.diaOk = true; }
    if (st === 'sin-dia-pago') { S.payday = 30; delete S.diaOk; S.demo = false; }
    if (st === 'sin-basico') S.essentials = 0;
    if (st === 'largo') { S.salary = 1116220000; S.budget = 111622000; S.debts[0].name = 'Tarjeta de crédito de la tienda de electrodomésticos'; S.debts[0].balance = 1116220000; S.debts[0].min = 11162200; S.debts[1].name = 'Préstamo de la cooperativa de ahorro y crédito'; S.debts[1].balance = 1116220000; S.debts[1].min = 11162200; S.name = 'María Fernanda de los Ángeles'; }
    if (cfg.marca !== true) { const M = { 'Préstamo Popular': 'Préstamo personal', 'Tarjeta Credix': 'Tarjeta', 'Celular en Gollo': 'Celular' }; S.debts.forEach(d => { if (M[d.name]) d.name = M[d.name]; }); }
    save(true); applyTheme(); tab = 'today'; render();
    if (st === 'no-alcanza') { S.salary = S.salary - leftNow() - 50000; save(true); render(); }
  }, { st, th, en: !!opt.en, marca: !!opt.marca });
  await pg.waitForTimeout(300);
  if (st === 'uno-pagado') await pagar(pg);
  if (st === 'todos-pagados') { for (let i = 0; i < 3; i++) await pagar(pg); }
  if (st === 'sin-deudas') await quitar(pg, 0);
  if (st === 'una-deuda') await quitar(pg, 1);
  // el aviso «recién pagaste» (justPaid) y el recorrido no son parte del estado: la pantalla se pinta de nuevo como al volver a entrar
  await pg.evaluate(() => { try { justPaid = false; } catch (e) {} if (typeof tourI === 'number' && tourI >= 0) endTour(); S.toured = true; save(true); tab = 'today'; render(); scrollTo(0, 0); });
  await pg.waitForTimeout(500);
  MEMO.set(llave, await pg.evaluate(() => JSON.stringify(S)));
}
async function capa(pg, prop, opt) {
  opt = opt || {};
  await pg.addStyleTag({ content: CAPTURA_CSS });
  if (!prop) return;
  await pg.evaluate(p => document.documentElement.setAttribute('data-reac', p), prop);
  if (opt.plegar) await pg.evaluate(() => document.documentElement.setAttribute('data-reac-plegar', '1'));
  if (opt.todas) await pg.evaluate(() => document.documentElement.setAttribute('data-reac-paradas', 'todas'));
  await pg.addStyleTag({ content: fs.readFileSync(path.join(AQUI, 'reac.css'), 'utf8') + (opt.css || '') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(AQUI, 'reac.js'), 'utf8') });
  await pg.evaluate(() => { render(); });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(900);
}
const PROPS = ['hoy-ordenado', 'mes-en-el-camino'];
module.exports = { ESTADOS, PROPS, servir, cerrar, nuevo, estado, capa, pagar, quitar, PUERTOS, CAPTURA_CSS, AQUI };
