// spec 6v8.78 (P210, v2.1 APROBADA por Wil el 24 nov 22:04:57Z «Así, con los intereses primero»; punto 9 «Guardar lo que alcanza» 22:12:21Z; «Aviso debajo
// de la pregunta» 22:02:13Z; textos de 4 d «Decir los intereses» 25 nov 00:57:41Z). «Anotar un pago extra» pregunta «¿De dónde salió esta plata?».
// Capa v8/js/99d-pago-del-mes.js. Cómo mide:
//  · La hoja se abre por los toques: «Anotar» en la barra de abajo › «Anotar un pago extra». Se elige la deuda, se escribe el monto y la fecha, se toca
//    «De lo que me llega al mes» o «De otro lado», se elige «¿A dónde va lo que sobra?» si sale, y se toca el botón. Si sale «¿Pagaste todo lo de…?», se
//    contesta como dice el caso.
//  · Lo guardado se compara con la referencia de Revisión (v8/p210/p210_ref.py v5, copia exacta de /mnt/project-files/revision/2026-11-24-p210-ref/,
//    escrita desde el spec sin ver el código), campo por campo: deuda, total, interés, póliza, red, cero, fecha, sin `mes`, `extra` solo con «De otro
//    lado», `grp` igual en todas las partes solo si hay reparto; los saldos; «Bajó la deuda»; si sale la pregunta; «Deshacer» (por los toques: Progreso ›
//    «Historial de pagos» › «Deshacer el último pago» › «Sí») deja saldos y pagos como antes. La referencia recibe como dato lo que no modela: el orden
//    de wiOrder() (las deudas con saldo de la cola de la hoja), la deuda del campo y la parte del plan del mes (monthPayments).
//  · Con un solo pago «del mes» (el punto 1 y el «Cómo se prueba»): lo mismo con «Ya pagué» con el mismo monto y la misma fecha (la hoja se abre con
//    shPay(id), la función de cada botón «Ya pagué», porque no todas las deudas tienen ese botón por los toques en cada estado): el pago guardado igual
//    campo por campo (sin id, gave ni grp), los saldos, y el texto de Hoy, de Tu plata y de «Pagos de este mes» iguales.
//  · Con «De otro lado»: lo guardado igual a la app con la capa apagada (window.__v8PagoDelMes = false, la hoja de hoy sin la pregunta).
//  · El texto del aviso (4 d): la clave que toca según lo que falta (póliza → «y pólizas», interés → «Con intereses», nada → la de hoy) y con la cifra
//    de la referencia (lo que necesita, o el tope). El botón: «Anotar y pasar lo que sobra» si se pasa; si no, «Anotar el pago» con «del mes» y sin
//    contestar, y el rótulo de hoy con «De otro lado».
//  · La pregunta sin contestar: con monto, el botón no guarda; sale «Elegí de dónde salió esta plata.» a 8 px (±1) debajo de la pregunta, con filo
//    rojo por dentro de la caja; elegir una opción lo quita. Sin monto, nada.
//  · Punto 7: el botón se alcanza deslizando la hoja a 320, 360 y 390, día y noche, ES y EN; la pregunta y sus dos botones caben sin salirse.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=… node v8/pago-del-mes.cjs   (SOLO=D1,G9 · N=40 casos al azar, 0 sin ellos · SEMILLA=210 ·
//   RAPIDO=1 sin la parte de medidas · APP=otra/index.html · MUTANTE=1…15 cambia la app en una copia y tiene que fallar). Sale con 1 si algo falla.
const path = require('path'), fs = require('fs'), os = require('os'), { execFileSync } = require('child_process');
const MUT = process.env.MUTANTE ? +process.env.MUTANTE : 0;
// ---- mutantes: cambian una cosa en una copia de la app (cada texto aparece una sola vez) ----
const MUTANTES = {
  1: ['guardarlo como extra', "if (m === 'otro') return confOrig.apply(this, arguments);", 'if (m) return confOrig.apply(this, arguments);'],
  2: ['interés 0', 'return { i: payInt(d, tot, pp, ym).field, ins: pp }; }', 'return { i: 0, ins: pp }; }'],
  3: ['sin la pregunta', 'const A = payAsk(d, x.tot, pr, dt, null);', 'const A = null;'],
  4: ['reparto sin el interés', 'function necesita(d, ym){ const [ip, pp] = falta(d, ym); return cents(d.balance + ip + pp); }', 'function necesita(d, ym){ return cents(d.balance); }'],
  5: ['«se pasa» con el saldo', 'if (!sePasa(d, v, nd)) return', 'if (!sePasa(d, v, cents(d.balance))) return'],
  6: ['«se pasa» con ₡0,50', 'function sePasa(d, v, nec){ return esCuo(d) ? v > cuoTop(d) : v - nec >= DEUDA_EN_CERO - 1e-9; }', 'function sePasa(d, v, nec){ return v > nec + .5 + 1e-9; }'],
  7: ['tope de «se pasa de todo» con los saldos', 'top = cents(N.reduce((a, x) => a + x, 0));', 'top = cents(L.reduce((a, x) => a + x.balance, 0));'],
  8: ['la parte corta bloqueada (pay_bad)', 'if (tot < pp - .005) return { i: 0, ins: cents(tot) };', 'if (tot < pp - .005) return { i: 0, ins: pp };'],
  9: ['los céntimos de más fuera de red', 'cu=pr-k>.005&&(debtType(d)===\'cuotas\'||pr-k<1-1e-9)', 'cu=pr-k>.005&&debtType(d)===\'cuotas\''],
  10: ['la forma del texto siempre «Con intereses»', "return F.some(f => f[1] > .005) ? base + '_ip' : F.some(f => f[0] > .005) ? base + '_i' : base; }", "return base + '_i'; }"],
  11: ['sin contestar guarda como «del mes»', "const m = modo();\n    if (!m) {", "const m = modo() || 'mes';\n    if (!m) {"],
  14: ['cifras antes de contestar', "setN('xB', '—'); setN('xH', '—'); const pv", "const pv"],
  15: ['el aviso antes de contestar', "const pv = $q('xPrev'); if (pv) { pv.innerHTML = ''; pv.classList.remove('warn', 'hint'); }\n      const rw = $q('xRestW'); if (rw) rw.style.display = 'none'; btn.textContent = t('confirm_pay'); return; }", "}"],
  13: ['el doble clic contesta la pregunta', "(ultimo === 'pay-confirm' || ultimo === 'extra-confirm')", "ultimo === 'pay-confirm'"],
  12: ['la capa apagada', 'window.__v8PagoDelMes = window.__v8PagoDelMes !== false;', 'window.__v8PagoDelMes = false;'],
};
if (MUT) {
  const M = MUTANTES[MUT]; if (!M) { console.error('MUTANTE ' + MUT + ' no existe (1 a ' + Object.keys(MUTANTES).length + ')'); process.exit(2); }
  const src = path.join(__dirname, '..', '..', 'app', 'index.html'), txt = fs.readFileSync(src, 'utf8'), n = txt.split(M[1]).length - 1;
  if (n !== 1) { console.error('MUTANTE ' + MUT + ': el texto aparece ' + n + ' veces'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'p210mut')); for (const f of fs.readdirSync(path.dirname(src))) if (f !== 'index.html') try { fs.symlinkSync(path.join(path.dirname(src), f), path.join(dir, f)); } catch (e) {}
  fs.writeFileSync(path.join(dir, 'index.html'), txt.replace(M[1], M[2])); process.env.APP = path.join(dir, 'index.html');
  console.log('MUTANTE ' + MUT + ': ' + M[0]);
}
const { chromium } = require('playwright');
const C = require(path.join(__dirname, '..', 'galeria-v8', 'comun.cjs'));
const SOLO = process.env.SOLO ? process.env.SOLO.split(',') : null, NAZAR = process.env.N != null ? +process.env.N : 40, RAPIDO = !!process.env.RAPIDO;
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'galeria-v8', 'datos', 'base.json'), 'utf8')).S;
let fallas = 0, total = 0; const FALLAS = [];
const ok = (c, m) => { total++; if (!c) { fallas++; FALLAS.push(m); if (FALLAS.length <= 60) console.log('FALLA ' + m); } };

// ---- los estados ----
const dd = (id, name, type, balance, apr, min, ins = 0, due = 15) => ({ id, name, type, balance, apr, min, due, ins: type === 'loan' ? ins : 0, color: 0 });
function estado({ debts, payments = [], cur = '₡', lang = 'es', budget }) {
  const S = JSON.parse(JSON.stringify(BASE));
  S.debts = debts.map((d, i) => ({ ...d, color: i })); S.payments = payments.map((p, i) => ({ id: 'q' + i, ins: 0, ...p }));
  S.cur = cur; S.lang = lang; S.startAt = '2026-08-01'; S.yearly = []; S.method = 'snowball';
  S.budget = budget != null ? budget : Math.round(debts.reduce((a, d) => a + (d.balance > 0 ? d.min : 0), 0) + (cur === '₡' ? 60000 : 120));
  if (cur !== '₡') { S.salary = 2900; S.essentials = 1600; }
  return S;
}
// las tres de D (casos.py de Revisión): tarjeta ₡100,000 al 36 %, préstamo ₡200,000 al 24 % con póliza ₡3,000, compra a cuotas ₡90,000
const D3 = () => [dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5), dd('B', 'Préstamo B', 'loan', 200000, 24, 15000, 3000, 15), dd('C', 'Cuotas C', 'cuotas', 90000, 0, 30000, 0, 25)];
const X = (o) => o; // un caso: {n, S, elegida, monto, modo, campo?, fecha?, resp?, yp?, otroIgual?}
const CASOS = [
  // sin pago del mes, un pago (con pregunta «Sí» y «No» y sin ella)
  X({ n: 'A1-no', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 620000, 36, 31000, 0, 20), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 0, 25)] }), elegida: 'x', monto: '60000', modo: 'mes', resp: 'no' }),
  X({ n: 'A1-si', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 620000, 36, 31000, 0, 20), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 0, 25)] }), elegida: 'x', monto: '60000', modo: 'mes', resp: 'si' }),
  // con el pago del mes ya anotado
  X({ n: 'A2', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 578600, 36, 31000, 0, 5), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 0, 25)], payments: [{ debt: 'x', date: '2026-11-05', total: 60000, interest: 18600 }] }), elegida: 'x', monto: '20000', modo: 'mes' }),
  // menos del mínimo
  X({ n: 'A3', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 620000, 36, 31000, 0, 20), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 0, 25)] }), elegida: 'x', monto: '10000', modo: 'mes' }),
  // reparto (D de casos.py)
  X({ n: 'D1', S: estado({ debts: D3() }), elegida: 'A', monto: '150000', modo: 'mes', campo: 'B' }),
  X({ n: 'D1-otro', S: estado({ debts: D3() }), elegida: 'A', monto: '150000', modo: 'otro', campo: 'B' }),
  X({ n: 'D2', S: estado({ debts: D3() }), elegida: 'A', monto: '103000.40', modo: 'mes' }),
  X({ n: 'D3', S: estado({ debts: D3() }), elegida: 'A', monto: '500000', modo: 'mes' }),
  X({ n: 'D4', S: estado({ debts: D3() }), elegida: 'A', monto: '400000', modo: 'mes', campo: 'B' }),
  X({ n: 'D5', S: estado({ debts: D3() }), elegida: 'A', monto: '400000.70', modo: 'mes' }),
  X({ n: 'D6', S: estado({ debts: D3() }), elegida: 'A', monto: '103000.30', modo: 'mes' }),
  X({ n: 'D7', S: estado({ debts: D3() }), elegida: 'A', monto: '105000', modo: 'mes', campo: 'B' }),
  X({ n: 'D9', S: estado({ debts: D3() }), elegida: 'A', monto: '203000', modo: 'mes', campo: 'C' }),
  X({ n: 'D10', S: estado({ debts: D3() }), elegida: 'A', monto: '400000.50', modo: 'mes', campo: 'B' }),
  X({ n: 'D11', S: estado({ debts: D3() }), elegida: 'A', monto: '103000.50', modo: 'mes' }),
  X({ n: 'D3-otro', S: estado({ debts: D3() }), elegida: 'A', monto: '500000', modo: 'otro' }),
  // una sola deuda que se pasa de todo
  X({ n: 'D-una', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'A', monto: '104000', modo: 'mes' }),
  // póliza: un pago menor que la póliza que falta (punto 9)
  X({ n: 'G2', S: estado({ debts: [dd('L', 'Préstamo L', 'loan', 200000, 24, 15000, 3000, 20), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'L', monto: '1500', modo: 'mes' }),
  X({ n: 'G2b', S: estado({ debts: [dd('L', 'Préstamo L', 'loan', 200000, 24, 15000, 3000, 20), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)], payments: [{ debt: 'L', date: '2026-11-03', total: 1500, interest: 0, ins: 1500 }] }), elegida: 'L', monto: '10000', modo: 'mes' }),
  // compras a cuotas (G4, G8)
  X({ n: 'G4', S: estado({ debts: D3() }), elegida: 'C', monto: '30000', modo: 'mes' }),
  X({ n: 'G4b', S: estado({ debts: D3() }), elegida: 'C', monto: '93000.60', modo: 'mes', campo: 'A' }),
  X({ n: 'G8', S: estado({ debts: [dd('Q', 'Cuotas Q', 'cuotas', 5072.38, 0, 5072.38, 0, 25), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'Q', monto: '5073', modo: 'mes' }),
  X({ n: 'G8b', S: estado({ debts: [dd('Q', 'Cuotas Q', 'cuotas', 5072.38, 0, 5072.38, 0, 25), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'Q', monto: '5073.01', modo: 'mes' }),
  X({ n: 'G8c', S: estado({ debts: [dd('Q', 'Cuotas Q', 'cuotas', 5072.70, 0, 5072.70, 0, 25), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'Q', monto: '5073.20', modo: 'mes' }),
  X({ n: 'G8c2', S: estado({ debts: [dd('Q', 'Cuotas Q', 'cuotas', 5072.70, 0, 5072.70, 0, 25), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'Q', monto: '5073.21', modo: 'mes' }),
  X({ n: 'G8d', S: estado({ debts: [dd('Q', 'Cuotas Q', 'cuotas', 90000, 0, 30000, 0, 25), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'Q', monto: '90000.40', modo: 'mes' }),
  // tarjeta y préstamo al borde de ₡1 (G9)
  X({ n: 'G9', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 100000.30, 36, 5000, 0, 5), dd('B', 'Tarjeta B', 'card', 100000, 36, 5000, 0, 10)] }), elegida: 'A', monto: '103001', modo: 'mes' }),
  X({ n: 'G9b', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 100000.30, 36, 5000, 0, 5), dd('B', 'Tarjeta B', 'card', 100000, 36, 5000, 0, 10)] }), elegida: 'A', monto: '103001.20', modo: 'mes' }),
  X({ n: 'G9b2', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 100000.30, 36, 5000, 0, 5), dd('B', 'Tarjeta B', 'card', 100000, 36, 5000, 0, 10)] }), elegida: 'A', monto: '103001.30', modo: 'mes' }),
  X({ n: 'G9c', S: estado({ debts: [dd('L', 'Préstamo L', 'loan', 200000.30, 24, 15000, 3000, 20), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'L', monto: '207001.20', modo: 'mes' }),
  X({ n: 'G9c2', S: estado({ debts: [dd('L', 'Préstamo L', 'loan', 200000.30, 24, 15000, 3000, 20), dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'L', monto: '207001.30', modo: 'mes' }),
  // «De otro lado» por menos de ₡0,50 (G3) y con ₡0,70 (G3b)
  X({ n: 'G3', S: estado({ debts: D3() }), elegida: 'A', monto: '100000.40', modo: 'otro' }),
  X({ n: 'G3b', S: estado({ debts: D3() }), elegida: 'A', monto: '100000.70', modo: 'otro' }),
  // sin interés ni póliza (la forma de hoy) y que se pasa
  X({ n: 'G5', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 50000, 0, 5000, 0, 5), dd('B', 'Tarjeta B', 'card', 80000, 0, 5000, 0, 10)] }), elegida: 'A', monto: '70000', modo: 'mes' }),
  X({ n: 'G5-todo', S: estado({ debts: [dd('A', 'Tarjeta A', 'card', 50000, 0, 5000, 0, 5), dd('B', 'Tarjeta B', 'card', 80000, 0, 5000, 0, 10)] }), elegida: 'A', monto: '140000', modo: 'mes' }),
  // dólares (G6, G6b, G6c)
  X({ n: 'G6', S: estado({ cur: '$', debts: [dd('A', 'Tarjeta A', 'card', 1000, 24, 50, 0, 5), dd('B', 'Préstamo B', 'loan', 500, 12, 60, 5, 15)] }), elegida: 'A', monto: '1100', modo: 'mes', campo: 'B' }),
  X({ n: 'G6b', S: estado({ cur: '$', debts: [dd('A', 'Tarjeta A', 'card', 1000, 24, 50, 0, 5), dd('B', 'Préstamo B', 'loan', 500, 12, 60, 5, 15)] }), elegida: 'A', monto: '1530.60', modo: 'mes' }),
  X({ n: 'G6c', S: estado({ cur: '$', debts: [dd('A', 'Tarjeta A', 'card', 1000.30, 24, 50, 0, 5), dd('B', 'Tarjeta B', 'card', 500, 12, 25, 0, 15)] }), elegida: 'A', monto: '1021.11', modo: 'mes' }),
  X({ n: 'G6c2', S: estado({ cur: '$', debts: [dd('A', 'Tarjeta A', 'card', 1000.30, 24, 50, 0, 5), dd('B', 'Tarjeta B', 'card', 500, 12, 25, 0, 15)] }), elegida: 'A', monto: '1021.31', modo: 'mes' }),
  // fechas: del mes pasado y del siguiente (U2 regla 1: futura = hoy)
  X({ n: 'F-pasado', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 620000, 36, 31000, 0, 20), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 6000, 25)] }), elegida: 'y', monto: '60000', modo: 'mes', fecha: '2026-10-20' }),
  X({ n: 'F-pasado-se-pasa', S: estado({ debts: [dd('x', 'Tarjeta', 'card', 50000, 36, 5000, 0, 20), dd('y', 'Préstamo', 'loan', 900000, 18, 40000, 6000, 25)] }), elegida: 'x', monto: '60000', modo: 'mes', fecha: '2026-10-20' }),
  // inglés (los textos en inglés y las cifras)
  X({ n: 'E-pass', S: estado({ lang: 'en', debts: D3() }), elegida: 'A', monto: '150000', modo: 'mes', campo: 'B' }),
  X({ n: 'E-todo', S: estado({ lang: 'en', debts: D3() }), elegida: 'A', monto: '500000', modo: 'mes' }),
  X({ n: 'E-uno', S: estado({ lang: 'en', debts: [dd('A', 'Tarjeta A', 'card', 100000, 36, 5000, 0, 5)] }), elegida: 'A', monto: '104000', modo: 'mes' }),
];
// ---- al azar ----
function rng(s) { return () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
const R = rng(+(process.env.SEMILLA || 210)), pick = a => a[Math.floor(R() * a.length)], ce = x => Math.round(x * 100) / 100;
for (let k = 0; k < NAZAR; k++) {
  const cur = R() < .25 ? '$' : '₡', esc = cur === '₡' ? 1 : 1 / 500, n = 2 + Math.floor(R() * 2), debts = [], payments = [];
  for (let j = 0; j < n; j++) {
    const ty = pick(['card', 'card', 'loan', 'cuotas']), bal = ce((20000 + R() * 600000) * esc * (R() < .5 ? 1 : 1) + (R() < .4 ? Math.floor(R() * 100) / 100 : 0));
    const apr = ty === 'cuotas' ? 0 : pick([0, 12, 18, 24, 36, 36]), ins = ty === 'loan' && R() < .7 ? Math.round((1000 + R() * 9000) * esc * 100) / 100 : 0;
    const min = Math.max(cur === '₡' ? 1000 : 2, Math.round(bal * (ty === 'cuotas' ? .3 : .06)));
    debts.push(dd('r' + j, ['Tarjeta', 'Préstamo', 'Celular', 'Moto'][j] + ' ' + (k + 1), ty, bal, apr, min, ins, 3 + j * 8));
    if (R() < .35) { const im = cur === '₡' ? Math.round(bal * apr / 1200) : ce(bal * apr / 1200), tot = Math.round(min * (.3 + R())), ii = ty === 'cuotas' ? 0 : Math.min(tot, R() < .5 ? im : Math.round(im / 2)), pi = ty === 'loan' ? Math.min(ins, Math.max(0, tot - ii)) : 0;
      payments.push({ debt: 'r' + j, date: '2026-11-0' + (1 + Math.floor(R() * 9)), total: tot, interest: ii, ins: pi }); debts[j].balance = ce(Math.max(1, bal - Math.max(0, tot - ii - pi))); }
  }
  const e = pick(debts), im = e.balance * e.apr / 1200, need = e.balance + im + e.ins, tot = debts.reduce((a, d) => a + d.balance + d.balance * d.apr / 1200 + d.ins, 0);
  const m = pick([need * (.05 + R() * .5), need + (R() - .5) * 2, need + R() * (tot - need), tot + (R() - .5), e.ins * R(), need - R() * 3]);
  CASOS.push({ n: 'azar' + (k + 1), S: estado({ cur, debts, payments }), elegida: e.id, monto: String(Math.max(1, ce(m))) /* menos de ₡1 (o $1) no se anota (6bu.17), regla que la referencia no modela */, modo: R() < .75 ? 'mes' : 'otro', fecha: R() < .2 ? '2026-10-1' + Math.floor(R() * 9) : null, resp: R() < .5 ? 'si' : 'no', azar: true });
}

// ---- en la página ----
async function ponerEstado(pg, S) { await pg.evaluate(s => { window.__SNAP = s; }, JSON.stringify(S)); await C.reiniciar(pg, 'today'); }
async function abrirHoja(pg) {
  await pg.click('nav [data-lg-anotar]'); await pg.waitForSelector('#sheet.open .an-fila[data-an=extra]', { timeout: 4000 });
  await pg.click('#sheet .an-fila[data-an=extra]'); await pg.waitForSelector('#sheet.open #xAmt', { timeout: 4000 }); await pg.waitForTimeout(350);
}
const LEER_S = () => ({ pagos: S.payments.map(p => ({ ...p })), saldos: Object.fromEntries(S.debts.map(d => [d.id, d.balance])) });
const LEER_HOJA = () => {
  const $ = id => document.getElementById(id), v = e => e && e.querySelector('.num') ? e.querySelector('.num').textContent : null;
  const seg = $('xFromSeg'), rw = $('xRestW');
  return { prev: $('xPrev').innerHTML, prevWarn: $('xPrev').classList.contains('warn'), prevHint: $('xPrev').classList.contains('hint'), restVisible: !!rw && rw.style.display !== 'none',
    campo: $('xRest') ? $('xRest').value : '', B: v($('xB')), H: v($('xH')), btn: $('xBtn').textContent, seg: !!seg, amt: num('xAmt'), fecha: $('xDate').value };
};
// los datos que la referencia recibe (lo que no modela, como dato)
const DATOS_REF = (el) => {
  const d0 = S.debts.find(x => x.id === el), R = extraRest(d0).map(x => x.id), mp = monthPayments().find(r => r.d.id === el && !r.d.gone);
  return { deudas: S.debts.map(d => ({ id: d.id, type: debtType(d), balance: d.balance, apr: +d.apr || 0, ins: +d.ins || 0, min: d.min })),
    pagos: S.payments.map(p => { const o = { debt: p.debt, date: p.date, total: p.total, interest: +p.interest || 0, ins: +p.ins || 0 }; for (const k of ['mes', 'extra', 'red', 'cero']) if (p[k] != null) o[k] = p[k]; return o; }),
    orden: R, hoy: localISO(), mon: S.cur || '₡', parte_plan: mp ? Math.round(mp.plan || 0) : 0 };
};
async function textosPantallas(pg) {
  const out = {}; await pg.waitForTimeout(400);
  for (const tb of ['today', 'savings']) { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(250); await pg.click('nav [data-action=tab][data-tab=' + tb + ']'); await pg.waitForTimeout(C.ESPERA || 450); out[tb] = await pg.evaluate(() => document.getElementById('view').innerText); }
  // «Pagos de este mes», desde Hoy por los toques si está; si no, sin ella
  await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(250); await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(300);
  const hay = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=month]')].find(x => x.checkVisibility()); if (!b) return false; b.click(); return true; });
  if (hay) { await pg.waitForTimeout(500); out.mes = await pg.evaluate(() => (document.querySelector('#sheet.open') || {}).innerText || ''); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300); }
  return out;
}
async function anotarExtra(pg, c, { tocarModo = true } = {}) {
  await abrirHoja(pg);
  await pg.selectOption('#xDebt', c.elegida); await pg.fill('#xAmt', c.monto);
  if (c.fecha) await pg.fill('#xDate', c.fecha);
  const seg = await pg.$('#xFromSeg');
  if (seg && tocarModo) await pg.click('#xFromSeg button[data-v=' + c.modo + ']');
  await pg.waitForTimeout(150);
  if (c.campo && await pg.evaluate(() => document.getElementById('xRestW').style.display !== 'none')) { await pg.selectOption('#xRest', c.campo); await pg.waitForTimeout(150); }
  return seg;
}
async function tocarBoton(pg, resp) {
  const n0 = await pg.evaluate(() => S.payments.length);
  await pg.click('#sheet.open #xBtn, #sheet.open [data-action=pay-confirm]');
  // espera a que pase algo: la pregunta, un pago guardado o nada (un aviso) después de 1,5 s
  await pg.waitForFunction(n0 => !!document.querySelector('#sheet.open [data-action=pay-all]') || S.payments.length > n0, n0, { timeout: 1500 }).catch(() => {});
  await pg.waitForTimeout(200);
  const preg = await pg.evaluate(() => !!document.querySelector('#sheet.open [data-action=pay-all]'));
  if (preg) { await pg.waitForTimeout(600); /* una persona: la respuesta no se acepta antes de 700 ms (6v8.19 b) */ await pg.click('#sheet.open [data-action=pay-all][data-v="' + (resp === 'si' ? 1 : 0) + '"]'); await pg.waitForTimeout(450); }
  await pg.waitForTimeout(400); return preg;
}
async function deshacer(pg) {
  await pg.waitForTimeout(300); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(250); await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(450);
  await pg.evaluate(() => { const r = document.querySelector('#paysRow'); (r.matches('[data-action]') ? r : r.querySelector('[data-action]')).click(); }); await pg.waitForTimeout(500);
  await pg.click('#sheet.open #undoPay'); await pg.waitForSelector('#confirm.open #confirmYes', { timeout: 3000 }); await pg.click('#confirmYes'); await pg.waitForTimeout(600);
}
const limpio = p => { const o = { ...p }; for (const k of ['id', 'gave', 'grp']) delete o[k]; return o; };
const igual = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const cerca = (a, b) => a != null && b != null && Math.abs(a - b) < .0051;

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const pg = await C.abrir(br, { datos: CASOS[0].S, tema: 'light' });
  const L = await pg.evaluate(() => ({ es: I18N.es, en: I18N.en }));
  const lista = CASOS.filter(c => !SOLO || SOLO.includes(c.n));
  // 1 · la app: lo que se ve y lo que se guarda en cada caso
  const res = [];
  for (const c of lista) {
    await ponerEstado(pg, c.S);
    const ref = await pg.evaluate(DATOS_REF, c.elegida);
    const seg = await anotarExtra(pg, c);
    ok(!!seg, c.n + ': la hoja trae «¿De dónde salió esta plata?»');
    const hoja = await pg.evaluate(LEER_HOJA), antes = await pg.evaluate(LEER_S);
    const preg = await tocarBoton(pg, c.resp);
    const despues = await pg.evaluate(LEER_S), abierta = await pg.evaluate(() => !!document.querySelector('#sheet.open #xAmt'));
    const money = await pg.evaluate(() => 0);
    let undo = null;
    if (despues.pagos.length > antes.pagos.length) { await deshacer(pg); undo = await pg.evaluate(LEER_S); }
    res.push({ c, ref: { n: c.n, ...ref, elegida: c.elegida, campo: hoja.campo || null, monto: +c.monto, fecha: c.fecha || '', modo: c.modo }, hoja, antes, despues, preg, abierta, undo });
  }
  // 2 · la referencia
  const esp = JSON.parse(execFileSync('python3', [path.join(__dirname, 'p210', 'calcula.py')], { input: JSON.stringify(res.map(r => r.ref)), maxBuffer: 1 << 26 }).toString());
  // 3 · comparar
  for (let k = 0; k < res.length; k++) {
    const { c, ref, hoja, antes, despues, preg, abierta, undo } = res[k], e = esp[k], n = c.n, lang = c.S.lang, I = L[lang];
    ok(cerca(hoja.amt, +c.monto), `${n}: el campo lee ${hoja.amt}, se escribió ${c.monto}`);
    const nuevos = despues.pagos.slice(antes.pagos.length);
    await pg.evaluate(s => { window.__mon = s; }, c.S.cur);
    const mon = async x => pg.evaluate(([x, cur]) => { const c0 = S.cur; S.cur = cur; const r = money(x); S.cur = c0; return r; }, [x, c.S.cur]);
    if (!e.guarda) {
      ok(nuevos.length === 0, `${n}: la referencia no lo anota (se pasa de todo) y la app guardó ${nuevos.length}`);
      ok(abierta, `${n}: la hoja sigue abierta`);
      ok(hoja.prevWarn, `${n}: el aviso va en rojo (.warn)`);
      ok(hoja.B === '—', `${n}: «Bajó la deuda» con «—», dice ${hoja.B}`);
      // el texto: over_all con dos o más deudas con saldo, over_one con una; la forma según lo que falta
      const vivas = ref.deudas.filter(d => d.balance >= 1), uno = vivas.length <= 1, base = c.modo === 'otro' ? (uno ? 'extra_over_one' : 'extra_over_all') : (uno ? 'extra_over_one' : 'extra_over_all');
      const ids = uno ? [c.elegida] : vivas.map(d => d.id), forma = c.modo === 'otro' ? base : ids.some(i => e.pend[i][1] > .005) ? base + '_ip' : ids.some(i => e.pend[i][0] > .005) ? base + '_i' : base;
      const re = new RegExp('^' + I[forma].replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\\\{[a-z]+\\\}/g, '.+') + '$');
      ok(re.test(hoja.prev), `${n}: el aviso es ${forma}: «${hoja.prev}»`);
      if (c.modo === 'mes') { const cifra = await mon(uno ? e.nec[c.elegida] : e.tope); ok(hoja.prev.includes(cifra), `${n}: el aviso dice ${cifra} (referencia): «${hoja.prev}»`); }
      continue;
    }
    ok(!abierta, `${n}: la hoja se cerró al anotar`);
    ok(nuevos.length === e.partes.length, `${n}: ${nuevos.length} pagos guardados, la referencia ${e.partes.length}`);
    e.partes.forEach((p, i) => {
      const a = nuevos[i] || {};
      ok(a.debt === p.deuda, `${n} parte ${i + 1}: deuda ${a.debt}, referencia ${p.deuda}`);
      ok(cerca(a.total, p.total), `${n} parte ${i + 1}: total ${a.total}, referencia ${p.total}`);
      ok(cerca(+a.interest || 0, p.interest), `${n} parte ${i + 1}: interés ${a.interest}, referencia ${p.interest}`);
      ok(cerca(+a.ins || 0, p.ins), `${n} parte ${i + 1}: póliza ${a.ins}, referencia ${p.ins}`);
      ok(cerca(a.red || 0, p.red || 0) && (a.red == null) === (p.red == null), `${n} parte ${i + 1}: red ${a.red}, referencia ${p.red}`);
      ok(cerca(a.cero || 0, p.cero || 0) && (a.cero == null) === (p.cero == null), `${n} parte ${i + 1}: cero ${a.cero}, referencia ${p.cero}`);
      ok(a.date === e.fecha, `${n} parte ${i + 1}: fecha ${a.date}, referencia ${e.fecha}`);
      ok(!('mes' in a), `${n} parte ${i + 1}: sin \`mes\``);
      ok(!!a.extra === (c.modo === 'otro'), `${n} parte ${i + 1}: extra ${a.extra} con «${c.modo}»`);
      ok(cerca(despues.saldos[p.deuda], p.saldo), `${n} parte ${i + 1}: saldo de ${p.deuda} ${despues.saldos[p.deuda]}, referencia ${p.saldo}`);
    });
    const G = new Set(nuevos.map(p => p.grp));
    ok(e.partes.length > 1 ? G.size === 1 && !G.has(undefined) : !nuevos.some(p => p.grp), `${n}: grp ${[...G]} con ${e.partes.length} partes`);
    if (nuevos.length === 1 && c.modo === 'mes') ok(!!nuevos[0].all === (preg && c.resp === 'si'), `${n}: all ${nuevos[0].all} (pregunta ${preg}, respuesta ${c.resp})`);
    // las otras deudas no cambian
    for (const id in antes.saldos) if (!e.partes.some(p => p.deuda === id)) ok(despues.saldos[id] === antes.saldos[id], `${n}: ${id} no recibió nada y cambió de ${antes.saldos[id]} a ${despues.saldos[id]}`);
    ok(preg === e.pregunta, `${n}: «¿Pagaste todo?» ${preg ? 'salió' : 'no salió'}; la referencia dice ${e.pregunta}`);
    ok(hoja.B === await mon(e.baja), `${n}: «Bajó la deuda» ${hoja.B}, referencia ${await mon(e.baja)}`);
    // el botón y el aviso
    const pasa = e.partes.length > 1;
    ok(hoja.btn === I[pasa ? 'confirm_extra_pass' : c.modo === 'mes' ? 'confirm_pay' : 'confirm_extra'], `${n}: el botón dice «${hoja.btn}»`);
    ok(hoja.restVisible === pasa, `${n}: «¿A dónde va lo que sobra?» ${hoja.restVisible ? 'sale' : 'no sale'} con ${e.partes.length} partes`);
    if (c.modo === 'mes') {
      if (pasa) {
        const forma = (e.pend[c.elegida][1] > .005 ? '_ip' : e.pend[c.elegida][0] > .005 ? '_i' : ''), key = (e.partes.length === 2 ? 'extra_pass' : 'extra_pass_n') + forma;
        const re = new RegExp('^' + I[key].replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\\\{[a-z]+\\\}/g, '.+') + '$');
        ok(re.test(hoja.prev), `${n}: el aviso es ${key}: «${hoja.prev}»`);
        if (forma) { const cifra = await mon(e.nec[c.elegida]); ok(hoja.prev.includes(cifra), `${n}: el aviso dice lo que necesita, ${cifra}: «${hoja.prev}»`); }
        ok(hoja.prevHint && !hoja.prevWarn, `${n}: la sugerencia sin rojo`);
      } else ok(hoja.prev === '', `${n}: sin aviso con un solo pago, dice «${hoja.prev}»`);
    }
    // «Deshacer»
    ok(undo && igual(undo.saldos, antes.saldos) && igual(undo.pagos, antes.pagos), `${n}: «Deshacer» deja todo como antes (${undo && JSON.stringify(undo.saldos)} vs ${JSON.stringify(antes.saldos)})`);
    for (const id in e.deshacer) ok(cerca(e.deshacer[id], antes.saldos[id]), `${n}: la referencia también vuelve a ${antes.saldos[id]} en ${id} (${e.deshacer[id]})`);
  }
  // 4 · un solo pago «del mes» = «Ya pagué» con el mismo monto y la misma fecha; «De otro lado» = la app con la capa apagada
  for (let k = 0; k < res.length; k++) {
    const { c, despues, antes, preg } = res[k], e = esp[k], n = c.n; if (!e.guarda) continue;
    if (c.modo === 'mes' && e.partes.length === 1) {
      // del mes otra vez, para leer las pantallas
      await ponerEstado(pg, c.S); await anotarExtra(pg, c); await tocarBoton(pg, c.resp); const A = await pg.evaluate(LEER_S), TA = await textosPantallas(pg);
      await ponerEstado(pg, c.S);
      await pg.evaluate(id => shPay(id), c.elegida); await pg.waitForSelector('#sheet.open #pTotal'); await pg.fill('#pTotal', c.monto);
      const corta = e.partes[0].ins > 0 && e.partes[0].ins >= e.partes[0].total - .005 && e.pend[c.elegida][1] > e.partes[0].total + .005;
      if (c.fecha || corta) await pg.evaluate(() => { const d = document.querySelector('#sheet details.yp-more'); if (d) d.open = true; });
      if (c.fecha) await pg.fill('#pDate', c.fecha);
      if (corta) { await pg.fill('#pIns', c.monto); await pg.fill('#pInt', '0'); } /* punto 9 («Guardar lo que alcanza»): «Ya pagué» con lo que se escribiría a mano */
      await pg.waitForTimeout(150); if (process.env.DEPURAR) console.log('YP antes', await pg.evaluate(() => ({ n: S.payments.length, sh: (document.querySelector('#sheet.open') || {}).innerText }))); const pY = await tocarBoton(pg, c.resp); if (process.env.DEPURAR) console.log('YP después', await pg.evaluate(() => ({ n: S.payments.length, sh: (document.querySelector('#sheet.open') || {}).innerText }))); const Y = await pg.evaluate(LEER_S), TY = await textosPantallas(pg);
      ok(pY === preg, `${n}: «Ya pagué» ${pY ? 'pregunta' : 'no pregunta'} y «del mes» ${preg ? 'sí' : 'no'}`);
      ok(igual(Y.pagos.slice(antes.pagos.length).map(limpio), A.pagos.slice(antes.pagos.length).map(limpio)), `${n}: el pago de «Ya pagué» ${JSON.stringify(Y.pagos.slice(antes.pagos.length).map(limpio))} y el de «del mes» ${JSON.stringify(A.pagos.slice(antes.pagos.length).map(limpio))}`);
      ok(igual(Y.saldos, A.saldos), `${n}: saldos iguales a «Ya pagué»`);
      for (const k2 of ['today', 'savings', 'mes']) ok(TY[k2] === TA[k2], `${n}: ${k2 === 'today' ? 'Hoy' : k2 === 'savings' ? 'Tu plata' : '«Pagos de este mes»'} igual a «Ya pagué»` + (TY[k2] !== TA[k2] ? ` (difiere: ${difiere(TY[k2], TA[k2])})` : ''));
    }
    if (c.modo === 'otro') {
      await ponerEstado(pg, c.S); await pg.evaluate(() => { window.__v8PagoDelMes = false; });
      const seg = await anotarExtra(pg, c); ok(!seg, `${n}: con la capa apagada la hoja no trae la pregunta`);
      await tocarBoton(pg, c.resp); const H = await pg.evaluate(LEER_S); await pg.evaluate(() => { window.__v8PagoDelMes = true; });
      ok(igual(H.pagos.slice(antes.pagos.length).map(limpio), despues.pagos.slice(antes.pagos.length).map(limpio)) && igual(H.saldos, despues.saldos), `${n}: «De otro lado» igual a la app de hoy`);
    }
  }
  // 5 · sin contestar
  if (!SOLO || SOLO.includes('sin')) for (const lang of ['es', 'en']) {
    const c = { elegida: 'A', monto: '', modo: null }, S0 = estado({ lang, debts: D3() });
    await ponerEstado(pg, S0); await anotarExtra(pg, c, { tocarModo: false });
    const btn0 = await pg.evaluate(() => document.getElementById('xBtn').textContent), on0 = await pg.evaluate(() => document.querySelectorAll('#xFromSeg button.on, #xFromSeg [aria-pressed=true]').length);
    ok(on0 === 0, `sin-${lang}: nada viene marcado (${on0})`); ok(btn0 === L[lang].confirm_pay, `sin-${lang}: el botón dice «${btn0}» sin contestar`);
    await pg.click('#xBtn'); await pg.waitForTimeout(250);
    ok(!(await pg.$('#xFromErr')), `sin-${lang}: sin monto no sale el aviso de la pregunta`);
    await pg.fill('#xAmt', '30000'); await pg.waitForTimeout(750);
    const r0 = await pg.evaluate(LEER_HOJA); ok(r0.B === '—' && r0.H === '—', `sin-${lang}: con monto y sin contestar las cajitas dicen «—» (${r0.B}, ${r0.H}; Wil 25 nov «Raya hasta contestar»)`); /* el mismo botón antes de 700 ms no cuenta (6v8.19) */ const a0 = await pg.evaluate(LEER_S); await pg.click('#xBtn'); await pg.waitForTimeout(350);
    const m = await pg.evaluate(() => { const e = document.getElementById('xFromErr'), s = document.getElementById('xFromSeg'); if (!e) return null; const a = s.getBoundingClientRect(), b = e.getBoundingClientRect();
      return { txt: e.textContent, gap: b.top - a.bottom, sombra: getComputedStyle(s).boxShadow, color: getComputedStyle(e).color, rojo: getComputedStyle(document.documentElement).getPropertyValue('--red-text') }; });
    const a1 = await pg.evaluate(LEER_S);
    ok(igual(a0, a1), `sin-${lang}: con monto y sin contestar no se guarda nada`);
    ok(m && m.txt === L[lang].xfrom_err, `sin-${lang}: sale «${m && m.txt}»`);
    ok(m && Math.abs(m.gap - 8) <= 1, `sin-${lang}: el aviso a ${m && m.gap} px debajo de la pregunta (8)`);
    ok(m && /inset/.test(m.sombra) && m.sombra !== 'none', `sin-${lang}: filo rojo por dentro de la caja (${m && m.sombra})`);
    ok(await pg.evaluate(() => !!document.querySelector('#sheet.open #xAmt')), `sin-${lang}: la hoja sigue abierta`);
    await pg.click('#xFromSeg button[data-v=mes]'); await pg.waitForTimeout(150);
    const r1 = await pg.evaluate(LEER_HOJA); ok(r1.B === await pg.evaluate(() => money(27000)), `sin-${lang}: al contestar «del mes» la cajita dice ${r1.B} (₡27,000: ₡30,000 menos ₡3,000 de interés)`);
    ok(!(await pg.$('#xFromErr')) && !(await pg.evaluate(() => document.getElementById('xFromSeg').classList.contains('xfrom-mal'))), `sin-${lang}: elegir una opción quita el aviso y el filo`);
    ok(await pg.evaluate(() => document.querySelector('#xFromSeg button[data-v=mes]').getAttribute('aria-pressed') === 'true' && document.querySelector('#xFromSeg button[data-v=otro]').getAttribute('aria-pressed') === 'false'), `sin-${lang}: aria-pressed sigue a la opción`);
    // cambiar de «del mes» a «De otro lado»: el botón y el aviso se rehacen
    await pg.fill('#xAmt', '150000'); await pg.waitForTimeout(100); const b1 = await pg.evaluate(LEER_HOJA);
    await pg.click('#xFromSeg button[data-v=otro]'); await pg.waitForTimeout(150); const b2 = await pg.evaluate(LEER_HOJA);
    ok(b1.B !== b2.B && b2.B === await pg.evaluate(() => money(150000)), `sin-${lang}: al cambiar a «De otro lado» las cajitas pasan de ${b1.B} a ${b2.B} (₡150,000)`);
    ok(b2.btn === L[lang].confirm_extra_pass, `sin-${lang}: con «De otro lado» y ₡150,000 el botón es «${b2.btn}»`);
    // el aviso antes de contestar (Wil 25 nov 04:44:44Z, «Aviso hasta contestar»): con un monto que se pasa (₡150,000) o que se pasa de todo (₡500,000)
    // el token --red-text se lee en el mismo campo (dentro de #sheet vale otro que en :root; Revisión, anexo 8e563835, punto 1)
    const BORDE_ROJO = () => { const e = document.getElementById('xAmt'), r = getComputedStyle(e).getPropertyValue('--red-text').trim(); const c = document.createElement('i'); c.style.color = r; e.parentNode.append(c); const rc = getComputedStyle(c).color; c.remove(); return getComputedStyle(e).borderTopColor === rc; };
    let rojosVistos = 0;
    for (const monto of ['150000', '500000']) {
      await ponerEstado(pg, S0); await anotarExtra(pg, { elegida: 'A', monto: '', modo: null }, { tocarModo: false });
      await pg.fill('#xAmt', monto); await pg.waitForTimeout(200); await pg.selectOption('#xDebt', 'A'); await pg.waitForTimeout(200);
      const h = await pg.evaluate(LEER_HOJA), rojo = await pg.evaluate(BORDE_ROJO);
      const e2 = `sin-${lang} ${monto}`;
      ok(h.prev === '' && !h.prevWarn && !h.prevHint, `${e2}: sin contestar no sale el aviso (${JSON.stringify(h.prev)})`);
      ok(!h.restVisible, `${e2}: sin contestar no sale «¿A dónde va lo que sobra?»`);
      ok(h.btn === L[lang].confirm_pay, `${e2}: sin contestar el botón dice «${h.btn}»`);
      ok(!rojo, `${e2}: sin contestar el monto no tiene el borde rojo`);
      ok(h.B === '—' && h.H === '—', `${e2}: sin contestar las cajitas dicen «—» (${h.B}, ${h.H})`);
      await pg.click('#xFromSeg button[data-v=otro]'); await pg.waitForTimeout(200); const o = await pg.evaluate(LEER_HOJA);
      ok(o.prev !== '', `${e2}: con «De otro lado» sale el aviso de la app`);
      if (monto === '150000') ok(o.restVisible && o.btn === L[lang].confirm_extra_pass, `${e2}: con «De otro lado» sale «¿A dónde va lo que sobra?» y «${o.btn}»`);
      await pg.click('#xFromSeg button[data-v=mes]'); await pg.waitForTimeout(200); const q = await pg.evaluate(LEER_HOJA);
      ok(q.prev !== '' && q.prev !== o.prev, `${e2}: con «del mes» sale el aviso de 4 d, otro que el de «De otro lado»`);
      if (q.prevWarn) { rojosVistos++; ok(await pg.evaluate(BORDE_ROJO), `${e2}: control, con el aviso en rojo el monto sí tiene el borde rojo`); }
    }
    ok(rojosVistos > 0, `sin-${lang}: hubo al menos un control del borde rojo (${rojosVistos})`);
  }
  // 5 b · un doble clic en «Anotar el pago» con «del mes» no contesta «¿Pagaste todo?» (6v8.19 b con el punto 3)
  if (!SOLO || SOLO.includes('doble')) {
    const c = CASOS.find(x => x.n === 'A1-no'); await ponerEstado(pg, c.S); await anotarExtra(pg, c); const a0 = await pg.evaluate(LEER_S);
    await pg.dblclick('#sheet.open #xBtn'); await pg.waitForTimeout(900);
    const r = await pg.evaluate(() => ({ preg: !!document.querySelector('#sheet.open [data-action=pay-all]'), n: S.payments.length }));
    ok(r.preg && r.n === a0.pagos.length, `doble: con un doble clic la pregunta queda sin contestar (${r.preg ? 'sale' : 'no sale'}, ${r.n - a0.pagos.length} pagos nuevos)`);
  }
  await pg.context().close();
  // 6 · punto 7: el botón se alcanza deslizando; la pregunta cabe
  if (!RAPIDO && (!SOLO || SOLO.includes('medidas'))) for (const w of [320, 360, 390]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const S0 = estado({ lang, debts: D3() }); S0.theme = tema;
    const ctx = await br.newContext({ viewport: { width: w, height: w === 320 ? 568 : w === 360 ? 740 : 844 }, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
    await ctx.addInitScript(({ key, val }) => { if (sessionStorage.getItem('__gal')) return; sessionStorage.setItem('__gal', '1'); localStorage.clear(); localStorage.setItem(key, val); }, { key: 'homecoming.v7.proto', val: JSON.stringify(S0) });
    const p = await ctx.newPage(); const err = []; p.on('pageerror', x => err.push(String(x))); p.on('console', m => { if (m.type() === 'error') err.push(m.text()); });
    await p.clock.setFixedTime(new Date(C.RELOJ)); await p.goto('file://' + (process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'))); await p.waitForTimeout(1300);
    await p.addStyleTag({ content: '#toast{display:none!important}' }); await p.evaluate(th => { S.theme = th; applyTheme(); render(); }, tema); await p.waitForTimeout(300);
    const et = `${w} ${tema} ${lang}`;
    await abrirHoja(p); await p.selectOption('#xDebt', 'A'); await p.fill('#xAmt', '150000'); await p.click('#xFromSeg button[data-v=mes]'); await p.waitForTimeout(200);
    const m = await p.evaluate(() => { const W = innerWidth, s = document.getElementById('xFromSeg'), r = s.getBoundingClientRect(), bs = [...s.querySelectorAll('button')].map(b => { const q = b.getBoundingClientRect(); return { l: q.left, r: q.right, h: q.height, corta: b.scrollWidth > b.clientWidth + 1 }; });
      return { fuera: r.left < -.5 || r.right > W + .5 || bs.some(b => b.l < -.5 || b.r > W + .5), corta: bs.some(b => b.corta), alto: Math.min(...bs.map(b => b.h)) }; });
    ok(!m.fuera, `medidas ${et}: la pregunta y sus botones dentro de la pantalla`); ok(!m.corta, `medidas ${et}: ningún botón de la pregunta cortado`); ok(m.alto >= 44, `medidas ${et}: los botones de la pregunta miden ${m.alto} px (44)`);
    await p.evaluate(() => { const b = document.getElementById('xBtn'); let e = b.parentElement; while (e && e !== document.body) { if (e.scrollHeight > e.clientHeight + 1 && /(auto|scroll)/.test(getComputedStyle(e).overflowY)) { e.scrollTop = e.scrollHeight; } e = e.parentElement; } });
    await p.waitForTimeout(250);
    const v = await p.evaluate(() => { const b = document.getElementById('xBtn').getBoundingClientRect(), H = innerHeight, x = b.left + b.width / 2, y = b.top + b.height / 2, top = document.elementFromPoint(x, y);
      return { dentro: b.top >= 0 && b.bottom <= H + .5, encima: !!top && (top.id === 'xBtn' || !!top.closest('#xBtn')), bottom: Math.round(b.bottom), H }; });
    ok(v.dentro && v.encima, `medidas ${et}: deslizando la hoja, «${await p.evaluate(() => document.getElementById('xBtn').textContent)}» queda a la vista y se toca (abajo ${v.bottom} de ${v.H})`);
    ok(err.length === 0, `medidas ${et}: sin errores de consola (${err.slice(0, 2).join(' | ')})`);
    await ctx.close();
  }
  ok(pg._err.length === 0, `sin errores de consola en los casos (${pg._err.slice(0, 3).join(' | ')})`);
  await br.close();
  const cubre = k => esp.some(k);
  console.log(`casos: ${res.length} (${res.filter(r => r.c.azar).length} al azar) · con reparto ${esp.filter(e => e.guarda && e.partes.length > 1).length} · no se anota ${esp.filter(e => !e.guarda).length} · con pregunta ${res.filter(r => r.preg).length} · con red ${esp.filter(e => e.guarda && e.partes.some(p => p.red != null)).length} · con cero ${esp.filter(e => e.guarda && e.partes.some(p => p.cero != null)).length}`);
  console.log(`${total - fallas} de ${total}` + (fallas ? ` · ${fallas} fallas` : ''));
  process.exit(fallas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
function difiere(a, b) { a = String(a || ''); b = String(b || ''); let i = 0; while (i < a.length && a[i] === b[i]) i++; return JSON.stringify(a.slice(Math.max(0, i - 30), i + 40)) + ' / ' + JSON.stringify(b.slice(Math.max(0, i - 30), i + 40)); }
