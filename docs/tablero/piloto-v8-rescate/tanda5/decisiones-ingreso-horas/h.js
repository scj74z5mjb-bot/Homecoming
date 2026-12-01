// Arnés de «decisiones-ingreso-horas» (tanda 5, 14 nov 2026). Copia recortada de reacomodo-tu-plata/h.js. Un solo puerto propio: 8203 = v8 de hoy (wv8/app).
// No toca la app: todo lo que cambia va en capa.css y capa.js, inyectados con Playwright. Reloj fijo: 11 nov 2026, 10:00, hora de Costa Rica.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process'), http = require('http');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTO = 8203, CARPETA = S0 + '/wv8/app', AQUI = __dirname;
const DEUDAS = path.join(AQUI, '..', 'reacomodo-deudas'); // la capa votada «El camino a casa» (solo se lee)
let srv = [];
const ping = () => new Promise(r => http.get('http://127.0.0.1:' + PUERTO + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
async function servir() {
  if (await ping()) return;
  const p = spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTO), '--bind', '127.0.0.1'], { cwd: CARPETA, stdio: 'ignore' }); srv.push(p);
  for (let i = 0; i < 60 && !(await ping()); i++) await new Promise(r => setTimeout(r, 200));
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
async function nuevo(br, w, h) {
  const ctx = await br.newContext({ viewport: { width: w, height: h || 956 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PUERTO + '/index.html'); await pg.waitForTimeout(2200);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  return [ctx, pg];
}
// la capa de esta carpeta (los retoques de la propuesta) y, si se pide, la de «El camino a casa»
async function capa(pg, camino) {
  if (camino) { await pg.addStyleTag({ content: fs.readFileSync(path.join(DEUDAS, 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(path.join(DEUDAS, 'reac.js'), 'utf8') }); }
  await pg.addStyleTag({ content: fs.readFileSync(path.join(AQUI, 'capa.css'), 'utf8') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(AQUI, 'capa.js'), 'utf8') });
}
// Datos de las dos personas del informe (sin marcas). Se escriben en S; ninguna cuenta de la app cambia.
//  rafa-hoy: como le quedó a Don Rafa hoy (inventó ₡300,000 al mes y el día 14; 48 h a la semana = 208 h al mes; al vecino le inventó ₡10,000 y el día 30).
//    La refri va como «Préstamo» al 0 %, ₡420,000, ₡50,000 al mes (₡25,000 × 2 quincenas), el 15. No va como «Compra a cuotas» porque ese formulario no acepta ₡420,000
//    y porque la capa de «El camino a casa» parte el nombre de una compra a cuotas (capturas/hallazgo-camino-compra-a-cuotas-nombre-partido.png).
//  rafa-prop: lo mismo, pero el vecino con min 0 (sin cuota) y esos ₡10,000 como «lo de más» (el pago del mes es el mismo: ₡60,000). El día 30 se queda guardado
//    para que la app de hoy no la dé por atrasada; el retoque lo quita de la vista (con día 0 la app dice «Toca pagar el 0 de noviembre»: capturas/hallazgo-hoy-toca-pagar-el-0.png).
//  rafa-prop0: como rafa-prop, sin nada de más (₡50,000 al mes).
//  marce: 48 h a la semana (S.hours = round(48 × 52 ÷ 12) = 208), ₡950,000 al mes; carro ₡7,500,000 al 11 % (₡210,000, el 15) y tarjeta ₡450,000 al 36.48 % (₡40,000, el 20).
async function estado(pg, st, th) {
  await pg.evaluate(([st, th]) => {
    loadDemo('base'); const rafa = /^rafa/.test(st), prop = /^rafa-prop/.test(st);
    S.demo = null; S.demoSig = null; S.theme = th || 'light'; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; S.swHint = true;
    S.pro = { on: false, g: [], q: { on: false, a: 0 } }; S.yearly = []; S.fund = { balance: 0, monthly: 0, log: [] }; S.earned = []; S.essentials = 0; S.aguinaldo = 0; S.planDone = true; S.method = 'snowball';
    if (rafa) {
      S.name = 'Rafa'; S.salary = 300000; S.hours = 208; S.payday = 14;
      S.debts = [
        { id: 'r1', name: 'Refri', type: 'loan', balance: 420000, apr: 0, min: 50000, due: 15, ins: 0 },
        { id: 'r2', name: 'Vecino', type: 'loan', balance: 150000, apr: 0, min: prop ? 0 : 10000, due: 30, ins: 0 }];
      S.payments = []; S.budget = st === 'rafa-prop0' ? 50000 : 60000;
    } else if (st === 'orden' || st === 'filo') {
      // orden: persona de ejemplo (no es del informe): mismo ingreso y horas que Marce, otras deudas, para que el orden recomendado cambie entre 40 y 48 h
      // filo: Marce con el carro en ₡6,268,510 para que la deuda sean 1,471 h: 1,471 ÷ 173 = 8.50 → 9 y 1,471 ÷ 174 = 8.45 → 8 (el sabotaje de la prueba se nota)
      S.name = ''; S.salary = 950000; S.hours = 208; S.payday = 30;
      S.debts = st === 'orden' ? [
        { id: 'o1', name: 'Tarjeta', type: 'card', balance: 2000000, apr: 36.48, aprUnknown: true, min: 80000, due: 20, ins: 0 },
        { id: 'o2', name: 'Préstamo', type: 'loan', balance: 1000000, apr: 15, min: 40000, due: 15, ins: 0 }] : [
        { id: 'm1', name: 'Carro', type: 'loan', balance: 6268510, apr: 11, min: 210000, due: 15, ins: 0 },
        { id: 'm2', name: 'Tarjeta', type: 'card', balance: 450000, apr: 36.48, aprUnknown: true, min: 40000, due: 20, ins: 0 }];
      S.payments = []; S.budget = st === 'orden' ? 150000 : 250000; if (st === 'orden') S.planDone = false;
    } else {
      S.name = 'Marce'; S.salary = 950000; S.hours = 208; S.payday = 30;
      S.debts = [
        { id: 'm1', name: 'Carro', type: 'loan', balance: 7500000, apr: 11, min: 210000, due: 15, ins: 0 },
        { id: 'm2', name: 'Tarjeta', type: 'card', balance: 450000, apr: 36.48, aprUnknown: true, min: 40000, due: 20, ins: 0 }];
      S.payments = []; S.budget = 250000;
    }
    fixCols(S); save(true); applyTheme(); tab = 'today'; render();
  }, [st, th]);
  await pg.waitForTimeout(400);
}
async function ir(pg, t) { await pg.evaluate(t => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); tab = t; render(); window.scrollTo(0, 0); }, t); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(900); }
module.exports = { servir, cerrar, nuevo, capa, estado, ir, PUERTO, AQUI };
