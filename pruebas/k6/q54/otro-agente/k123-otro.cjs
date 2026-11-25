// K123 · spec 6v8.54 «El saldo baja dos veces»: al tocar «Empezar mi plan», la hoja «¿Ya pagaste alguna de estas este mes?».
// Prueba de otro agente (regla 12): escrita desde el spec (6v8.54, 6v8.19, la fila 22 y lo que citan), sin ver el código del arreglo.
// La hoja se busca por su título (q54_t, texto del punto 7), las casillas por getByRole('checkbox') dentro de la hoja y «Guardar» por su
// texto. Armá tu plan se maneja por los toques con reloj fijo. Lo esperado sale de modelos escritos aparte, desde el spec: la referencia de
// Revisión (ref_q54.py) para el pago, las filas, P1 y el mes 1, y mesesref.py para «Terminás». La cuenta de esta prueba (pagoEsperado) es
// una segunda opinión del mismo autor que la hoja de mentira: se compara con la referencia aparte, como [ref].
// Uso (desde la carpeta de la prueba; en el repo, pruebas/k6/q54/otro-agente/):
//   NODE_PATH=$(npm root -g) CHROME=/ruta/al/chrome BASE=/ruta/a/la/app/sin/K123 node k123-otro.cjs
//   APP=      la app que se prueba: su index.html o su carpeta (por defecto ../../../../app/index.html, la app del repo)
//   BASE=     OBLIGATORIO: la app sin K123 (index.html o carpeta), para «como hoy». Sin BASE la prueba sale con 2.
//   GALERIA=  la carpeta galeria-v8, con datos/ adentro (por defecto ../../../galeria-v8)
//   REF=      la carpeta de ref_q54.py (por defecto ..)
//   MESES=    la carpeta de mesesref.py y fechaquieta_ref.py (por defecto ../../..)
//   SOLO=1,4  corre esos casos (1 a 12); 2a y 2b corren cada mitad de la rejilla del caso 2 (días 1 a 12 y 16 a 28)
//   RAPIDO=1  la rejilla del caso 2 con 20 de las 56 combinaciones
//   INIT=archivo.js  mete ese script en cada página de APP, nunca en BASE: la hoja de mentira, para probar la prueba
//   MUTANTE=N  solo con INIT: pone window.__falsoMut = N antes del script (los mutantes de la hoja de mentira, tabla en el LEEME)
//   FORMA=rol|dialogo  solo con INIT: pone window.__falsoForma (la hoja de mentira con role=checkbox, o en un <dialog> propio)
//   SAB=recarga  sabotaje del arnés, para ver que la prueba lo nota: borra el localStorage justo antes de recargar en 12a y 12b (H5)
//   JUNTAR=a.txt,b.txt  no abre el navegador: junta las cuentas de varias salidas (una corrida por partes) y arma la primera línea con las
//              de las partes. Sale con 1 si algo falla, si una parte está cortada (sin su línea final «X de Y» o con la lista «Fallan:»
//              que no cuadra, o con un caso que empezó y no terminó), si un caso está en dos partes, si falta alguno de los 12, o si las
//              partes no son de la misma app, BASE, prueba, referencia, hoja de mentira, mutante, forma y sabotaje.
// Las salidas no llevan rutas de esta máquina: un archivo del repo sale con su ruta relativa al repo y uno de afuera con su nombre (H3).
// Sale con 0 si todo pasa, con 1 si algo falla y con 2 si falta BASE o un archivo.
// Tipos: [K123] lo que 6v8.54 pide y la base no hace (en la base falla) · [guarda] lo que 6v8.54 pide y la base ya hace (en la base pasa;
// está para que el arreglo no lo rompa; también lo que tiene que dar igual con y sin K123) · [control] mide la prueba misma (que los datos
// entraron como se escribieron, que la prueba ve el aviso que busca, la consola; recargar a mitad de Armá tu plan es guarda) · [ref] no toca la app:
// compara los modelos entre sí; se cuenta aparte. · [error] el caso se cortó (también si el arnés perdió el localStorage al recargar).
// INFO «no medible»: una comprobación que en esta corrida no pudo medir lo que busca (el 2.º toque no cayó donde podía hacer el daño); no
// cuenta en ningún total, y el resumen dice cuántas hubo. Lo que da mal sale FALLA igual.
'use strict';
const path = require('path'), fs = require('fs'), os = require('os'), crypto = require('crypto'), { execFileSync } = require('child_process');

const AQUI = __dirname;
const salir2 = m => { console.error('k123-otro: ' + m); process.exit(2); };
const TIPOS = ['K123', 'guarda', 'control', 'ref', 'error'];
const cuenta = (R, tp) => { const L = R.filter(r => r.tipo === tp); return `${L.filter(r => r.ok).length} de ${L.length}`; };
// nm: las comprobaciones que no se pudieron medir en esta corrida (INFO «no medible», H1): no cuentan en ningún total
function resumen0(R, nm = 0) {
  const app = R.filter(r => r.tipo !== 'ref'), er = R.filter(r => r.tipo === 'error');
  return `${app.filter(r => r.ok).length} de ${app.length} · K123 ${cuenta(R, 'K123')} · guarda ${cuenta(R, 'guarda')} · controles ${cuenta(R, 'control')}${er.length ? ` · casos cortados ${er.length}` : ''} · aparte, la referencia (no toca la app): ${cuenta(R, 'ref')}${nm ? ` · no medibles (INFO, no cuentan): ${nm}` : ''}`;
}

// ---------- JUNTAR: las cuentas de varias salidas ----------
// Revisión 3, H2: cada parte tiene que estar entera: cada «=== caso k ===» con su «(caso k: N s)», y al final su línea «X de Y» y su lista
// «Fallan:» iguales a las que salen de contar sus líneas OK, FALLA e INFO «no medible». Ningún caso puede estar en dos partes. Se dice qué
// casos faltan contra los 12 (el 2 son 2a y 2b). Las partes tienen que ser de la misma app, BASE, prueba, referencia, hoja de mentira,
// mutante, forma y sabotaje. Cualquiera de esas cosas es FALLA: una parte cortada no se junta como pasada.
if (process.env.JUNTAR) {
  const R = [], PARTES = process.env.JUNTAR.split(',').map(s => s.trim()).filter(Boolean), cab = [], mal = [], dueno = {}, vistas = {};
  const UNIDADES = ['1', '2a', '2b', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'], TODOS = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'];
  let NMt = 0;
  for (const f of PARTES) {
    if (!fs.existsSync(f)) salir2('JUNTAR: no encuentro ' + f);
    const L = fs.readFileSync(f, 'utf8').split('\n'), l1 = L[0] || '', l2 = L[1] || '', m1 = l1.match(/^md5 (\w{8}) · app (\S+) · la corrió otro agente/), g = re => (l2.match(re) || [])[1] || '';
    const c = { f: path.basename(f), app: m1 ? m1[1] : '?', ruta: m1 ? m1[2] : '?', base: g(/BASE para «como hoy»: md5 (\w{8})/), prueba: g(/k123-otro\.cjs md5 (\w{8})/), ref: g(/(ref_q54\.py md5 \w{8})/), init: g(/INIT=(\S+ md5 \w{8})/), mut: g(/MUTANTE=(\d+)/), forma: g(/FORMA=(\w+)/), sab: g(/SAB=(\w+)/), solo: g(/SOLO=([\w,]+)/), rapido: / · RAPIDO/.test(l2) };
    cab.push(c);
    if (!m1) mal.push(`${c.f}: la primera línea no es la de una corrida de esta prueba`);
    const Rp = [], casos = [], abiertos = []; let nm = 0;
    for (const l of L) {
      const m = l.match(/^(OK|FALLA)\s+\[([^\]]+?) · (\w+)\] (.*?) · esperado: /);
      if (m && TIPOS.includes(m[3])) Rp.push({ ok: m[1] === 'OK', caso: m[2], tipo: m[3], nombre: m[4] });
      if (/^INFO  \[[^\]]+\] no medible: /.test(l)) nm++;
      const a = l.match(/^=== caso (\w+) ===$/); if (a) { casos.push(a[1]); abiertos.push(a[1]); }
      const z = l.match(/^\(caso (\w+): \d+ s\)$/);
      if (z) { if (abiertos[abiertos.length - 1] === z[1]) abiertos.pop(); else mal.push(`${c.f}: «(caso ${z[1]}: … s)» sin su «=== caso ${z[1]} ===»`); }
    }
    if (abiertos.length) mal.push(`${c.f}: el caso ${abiertos.join(', ')} empezó y no terminó: la parte está cortada`);
    const fin = resumen0(Rp, nm), i = L.lastIndexOf(fin), Fp = Rp.filter(r => !r.ok).map(r => `  [${r.caso} · ${r.tipo}] ${r.nombre}`);
    if (i < 0) mal.push(`${c.f}: no tiene su línea final «X de Y», o no cuadra con sus líneas (contadas: ${fin}): la parte está cortada o tocada`);
    else {
      const cola = L.slice(i + 1); while (cola.length && !cola[cola.length - 1].trim()) cola.pop();
      const esp = Fp.length ? ['Fallan:', ...Fp] : [];
      if (JSON.stringify(cola) !== JSON.stringify(esp)) mal.push(`${c.f}: después de «X de Y», la lista «Fallan:» no cuadra con sus FALLA (${cola.length} líneas, se esperaban ${esp.length}): la parte está cortada o tocada`);
    }
    const pedidos = c.solo ? c.solo.split(',') : TODOS;
    if (JSON.stringify([...casos].sort()) !== JSON.stringify([...pedidos].sort())) mal.push(`${c.f}: pidió ${c.solo ? 'SOLO=' + c.solo : 'todos los casos'} y corrió ${casos.join(',') || 'ninguno'}`);
    const clave = [c.solo || 'todo', c.mut, c.forma].join('|');
    if (vistas[clave]) mal.push(`${c.f}: parte repetida (mismo SOLO, mutante y forma que ${vistas[clave]})`); else vistas[clave] = c.f;
    for (const k of casos) for (const u of (k === '2' ? ['2a', '2b'] : [k])) { if (dueno[u] && dueno[u] !== c.f) mal.push(`el caso ${u} está en dos partes: ${dueno[u]} y ${c.f}`); else dueno[u] = c.f; }
    R.push(...Rp); NMt += nm;
  }
  const faltan = UNIDADES.filter(u => !dueno[u]);
  if (faltan.length) mal.push(`faltan los casos ${faltan.join(', ')} (contra los 12; el 2 son 2a y 2b): estas partes no son la prueba entera`);
  if (cab.some(c => c.rapido)) mal.push('una parte corrió con RAPIDO: la rejilla del caso 2 no está entera');
  const c0 = cab[0], igual = k => cab.every(c => c[k] === c0[k]), hora = new Date().toLocaleString('es-CR', { timeZone: 'America/Costa_Rica', dateStyle: 'long', timeStyle: 'short' });
  const yo = crypto.createHash('md5').update(fs.readFileSync(__filename)).digest('hex').slice(0, 8);
  const dist = ['app', 'base', 'prueba', 'ref', 'init', 'mut', 'forma', 'sab'].filter(k => !igual(k));
  if (dist.length) mal.push('las partes no son de la misma corrida: cambian ' + dist.join(', ') + ' · ' + JSON.stringify(cab.map(c => { const o = { f: c.f }; dist.forEach(k => { o[k] = c[k]; }); return o; })));
  console.log(`md5 ${c0.app} · app ${c0.ruta} · la corrió otro agente · ${hora} (hora de Costa Rica, UTC−6) · ${cab.length} partes juntadas con JUNTAR (k123-otro.cjs md5 ${yo}; la hora de cada parte está en su primera línea)`);
  console.log(`K123 (spec 6v8.54) · BASE md5 ${c0.base} · la prueba: k123-otro.cjs md5 ${c0.prueba}${c0.ref ? ' · ' + c0.ref : ''}${c0.init ? ' · INIT=' + c0.init : ''}${c0.mut ? ' · MUTANTE=' + c0.mut : ''}${c0.forma ? ' · FORMA=' + c0.forma : ''}${c0.sab ? ' · SAB=' + c0.sab : ''} · partes: ${cab.map(c => 'SOLO=' + (c.solo || 'todo')).join(' · ')}`);
  for (const m of mal) console.log('FALLA JUNTAR: ' + m);
  console.log(`\n=== todas las partes juntas (${cab.length} salidas) ===\n${resumen0(R, NMt)}${mal.length ? ` · JUNTAR: ${mal.length} problemas (arriba)` : ''}`);
  const dobles = mal.some(m => /dos partes|parte repetida/.test(m));
  console.log(`casos: ${faltan.length ? 'faltan ' + faltan.join(', ') : 'están los 12 (el 2 en 2a y 2b)'}${dobles ? '; alguno está en dos partes (arriba)' : faltan.length ? '' : ', cada uno en una sola parte'}`);
  const F = R.filter(r => !r.ok); if (F.length) { console.log('Fallan:'); F.forEach(r => console.log(`  [${r.caso} · ${r.tipo}] ${r.nombre}`)); }
  process.exit(F.length || mal.length ? 1 : 0);
}

const { chromium } = require('playwright');
const rutaHtml = v => { const p = path.resolve(v); return /\.html?$/i.test(p) ? p : path.join(p, 'index.html'); };
if (!process.env.BASE) salir2('falta BASE=: la app sin K123 (su index.html o su carpeta). Sin ella, los controles «igual que la base» compararían la app consigo misma.');
const APP = rutaHtml(process.env.APP || path.join(AQUI, '..', '..', '..', '..', 'app', 'index.html'));
const BASE_APP = rutaHtml(process.env.BASE);
const GALERIA = path.resolve(process.env.GALERIA || path.join(AQUI, '..', '..', '..', 'galeria-v8'));
const REF = path.resolve(process.env.REF || path.join(AQUI, '..'));
const MESES = path.resolve(process.env.MESES || path.join(AQUI, '..', '..', '..'));
for (const [n, f] of [['APP', APP], ['BASE', BASE_APP], ['GALERIA', path.join(GALERIA, 'datos', 'sin-datos.json')], ['GALERIA', path.join(GALERIA, 'datos', 'faltan-de-anotar.json')],
  ['REF', path.join(REF, 'ref_q54.py')], ['MESES', path.join(MESES, 'mesesref.py')], ['MESES', path.join(MESES, 'fechaquieta_ref.py')], ['la prueba', path.join(AQUI, 'ref_puente.py')]])
  if (!fs.existsSync(f)) salir2(`${n}: no encuentro ${f}`);
const CHROME = process.env.CHROME || undefined;
const KEY = 'homecoming.v7.proto';
const SOLO = process.env.SOLO ? process.env.SOLO.split(',').map(s => s.trim()) : null;
const RAPIDO = !!process.env.RAPIDO;
const INIT = process.env.INIT ? path.resolve(process.env.INIT) : null;   // un script que se mete en cada página de APP (no en BASE): la hoja de mentira
const MUT = process.env.MUTANTE ? +process.env.MUTANTE : 0;
if (INIT && !fs.existsSync(INIT)) salir2('INIT: no encuentro ' + INIT);
if (MUT && !INIT) salir2('MUTANTE= solo vale con INIT= (es un error metido en la hoja de mentira)');
const FORMA = process.env.FORMA || '';
if (FORMA && !INIT) salir2('FORMA= solo vale con INIT= (es una forma de la hoja de mentira)');
if (FORMA && !['rol', 'dialogo'].includes(FORMA)) salir2('FORMA= es rol o dialogo');
const SAB = process.env.SAB || '';   // un sabotaje del arnés, para ver que la prueba lo nota (H5): recarga = borra el localStorage antes de recargar
if (SAB && SAB !== 'recarga') salir2('SAB= es recarga');
// H3 (revisión 3): las salidas no llevan rutas de esta máquina. Un archivo dentro del repo sale con su ruta relativa al repo; uno de afuera,
// con su nombre (el md5 dice cuál es). Todo lo que la prueba imprime pasa por limpia(): cada carpeta conocida se cambia por su nombre corto.
const REPO = path.resolve(AQUI, '..', '..', '..', '..');
const ES_REPO = fs.existsSync(path.join(REPO, 'docs', 'HOMECOMING-v7-SPEC.md')) && fs.existsSync(path.join(REPO, 'pruebas'));
const nombre = f => { const r = path.relative(REPO, f); return ES_REPO && r && !r.startsWith('..') && !path.isAbsolute(r) ? r : path.basename(f); };
const RUTAS = [[path.dirname(APP), '<APP>'], [path.dirname(BASE_APP), '<BASE>'], [AQUI, '<prueba>'], [REF, '<REF>'], [MESES, '<MESES>'], [GALERIA, '<GALERIA>'],
  ...(INIT ? [[path.dirname(INIT), '<INIT>']] : []), ...(ES_REPO ? [[REPO, '<repo>']] : []), [os.tmpdir(), '<TMP>'], [os.homedir(), '<HOME>']]
  .filter(([d]) => d && d.length > 1).sort((a, b) => b[0].length - a[0].length);
const limpia = t => { let x = String(t); for (const [d, e] of RUTAS) x = x.split(d).join(e); return x; };
const urlCorta = u => { try { const x = new URL(u); return path.basename(decodeURIComponent(x.pathname)) + x.search.slice(0, 20) + x.hash; } catch (e) { return String(u).split('/').pop().slice(0, 40); } };
const RELOJ = '2026-11-20T10:00:00-06:00';   // el caso de Revisión: se arma el plan el 20 nov
const SIN_DATOS = JSON.parse(fs.readFileSync(path.join(GALERIA, 'datos', 'sin-datos.json'), 'utf8')).S;
const FALTAN = JSON.parse(fs.readFileSync(path.join(GALERIA, 'datos', 'faltan-de-anotar.json'), 'utf8')).S;

// ---------- textos (spec 6v8.54 punto 7; focus_body_late, date_dm, plan_end_*, plan_split_h ya existen) ----------
const MES_ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',');
const MES_EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',');
const ord = n => n + (['th', 'st', 'nd', 'rd'][((n % 100) > 20 || (n % 100) < 10) ? (n % 10 < 4 ? n % 10 : 0) : 0]);
const TX = {
  es: { t: '¿Ya pagaste alguna de estas este mes?', lead: 'Tocaba pagarlas antes de hoy. Marcá las que ya pagaste y no te las vuelvo a pedir. El saldo que escribiste no cambia.', save: 'Guardar',
    late: (d, m) => `Tocaba pagar el ${d} de ${MES_ES[m]}.`, paid: d => `pagado el ${d}`, due: d => `toca pagar el ${d}`,
    payToast: /^Pago anotado/, achNew: /^Logro nuevo:/, hDown: /(\d[\d,]*) h menos desde que empezaste/, hist: 'Historial de pagos',
    fin: n => n === 0 ? 'Terminás todo este mes.' : n === 1 ? 'Terminás todo en 1 mes.' : `Terminás todo en unos ${n} meses.`, split: 'Cuánto va a cada deuda este mes', esteMes: 'Este mes' },
  en: { t: 'Did you already pay any of these this month?', lead: "They were due before today. Check the ones you already paid and I won't ask for them again. The balance you entered stays the same.", save: 'Save',
    late: (d, m) => `It was due on ${MES_EN[m]} ${ord(d)}.`, paid: d => `paid on the ${ord(d)}`, due: d => `due on the ${ord(d)}`,
    payToast: /^Payment saved/, achNew: /^New achievement:/, hDown: /(\d[\d,]*) h down since you started/, hist: 'Payment history' },
};
const TITULOS = [TX.es.t, TX.en.t];
const tocaba = v => (v.match(/To(ca|caba) pagar el [^.]*\./) || ['sin «Tocaba pagar»'])[0];

// ---------- registro ----------
const R = [];
const corto = v => { const s = typeof v === 'string' ? v : JSON.stringify(v); return s === undefined ? 'undefined' : s.length > 420 ? s.slice(0, 420) + '…' : s; };
function ver(caso, tipo, nombre, ok, esperado, leido) {
  R.push({ caso, tipo, nombre, ok: !!ok });
  console.log(`${ok ? 'OK   ' : 'FALLA'} [${caso} · ${tipo}] ${nombre} · esperado: ${corto(esperado)} · leído: ${corto(leido)}`);
}
// las comprobaciones que dependen de la hoja, cuando la hoja no salió: fallan todas, con la razón
function sinHoja(caso, nombres, pantalla, tipo = 'K123') { for (const n of nombres) ver(caso, tipo, n, false, 'que salga la hoja primero', 'no salió la hoja' + (pantalla ? ' · ' + pantalla : '')); }
const info = (caso, s) => console.log(`INFO  [${caso}] ${s}`);
// H1 (revisión 3): una comprobación que en esta corrida no puede medir lo que busca (el 2.º toque no cayó donde podía hacer el daño) sale
// como INFO «no medible», con lo leído, y no cuenta en ningún total (ni OK ni FALLA). El resumen dice cuántas hubo.
const NM = [];
const noMedible = (caso, nombre, porque, leido) => { NM.push({ caso, nombre }); console.log(`INFO  [${caso}] no medible: ${nombre} · ${porque} · leído: ${corto(leido)} (no cuenta)`); };
const cerca = (a, b) => typeof a === 'number' && typeof b === 'number' && Math.abs(a - b) < 0.005;

// ---------- la cuenta del punto 3 (y el punto 9), escrita aquí desde el spec: segunda opinión, se compara con la referencia como [ref] ----------
const cents = n => Math.round((Number(n) + Number.EPSILON) * 100) / 100;   // C3: al céntimo, mitades arriba
const isoMes = (iso) => iso.slice(0, 7);
function diaEsteMes(due, hoyISO) { const [y, m] = hoyISO.split('-').map(Number); return Math.min(due, new Date(y, m, 0).getDate()); }
function pagoEsperado(d, hoyISO, cur) {
  // d: la deuda como quedó guardada (balance = B, el saldo escrito)
  const C = d.type === 'cuotas', L = d.type === 'loan';
  const total = C ? cents(d.min) : Math.ceil(cents(d.min) - 0.005);          // punto 3 + P3 + P15/P16
  const ins = L ? (+d.ins || 0) : 0;                                           // punto 3: la póliza en un préstamo
  let interest = 0;
  if (!C) {
    const apr = +d.apr || 0, S0 = (d.balance + total - ins) / (1 + apr / 1200);  // punto 3: S0 = (B + total − ins) ÷ (1 + apr ÷ 1200)
    const x = S0 * apr / 1200; interest = cur === '₡' ? Math.round(x) : cents(x);   // estInterest: colones al colón, otras al céntimo
    const disp = cents(total - ins);                                             // P2 / U2 regla 3; P17: tal cual
    if (!(disp > 0.005)) interest = 0; else if (interest >= disp - 1e-9) interest = disp;
  }
  const dia = diaEsteMes(d.due, hoyISO);
  return { debt: d.id, date: `${isoMes(hoyISO)}-${String(dia).padStart(2, '0')}`, total, interest, ins, antes: 1 };
}
function ref(pedidos) {
  // un pedido con una deuda que no está (null) no va a la referencia: vuelve como falla, para que la comprobación falle sin cortar el caso
  const malo = p => p.deuda === null || (Array.isArray(p.deudas) && p.deudas.includes(null)), buenos = pedidos.filter(p => !malo(p));
  const r = buenos.length ? JSON.parse(execFileSync('python3', ['-I', '-B', path.join(AQUI, 'ref_puente.py')], { input: JSON.stringify({ pedidos: buenos }), encoding: 'utf8', env: { ...process.env, K123_REF: REF, K123_MESES: MESES } })).r : [];
  let j = 0; return pedidos.map(p => malo(p) ? { ok: false, error: 'la deuda no está en S.debts' } : r[j++]);
}
const deudaRef = d => !d ? null : ({ id: d.id, type: d.type, balance: d.balance, apr: d.apr || 0, min: d.min, ins: d.type === 'loan' ? (d.ins || 0) : 0, due: d.due, onb: !!d.onb });
function mismoPago(a, b) { return !!a && !!b && a.debt === b.debt && a.date === b.date && cerca(+a.total, +b.total) && cerca(+a.interest, +b.interest) && cerca(+a.ins, +b.ins) && a.antes === 1 && b.antes === 1; }
const resumen = p => p && { debt: p.debt, date: p.date, total: p.total, interest: p.interest, ins: p.ins, antes: p.antes, extra: p.extra };

// ---------- estados ----------
function estadoNuevo({ lang = 'es', cur = '₡' } = {}) {
  const S = JSON.parse(JSON.stringify(SIN_DATOS));
  Object.assign(S, { lang, cur, hours: 173, toured: true, tips: { today: 1, debts: 1, savings: 1, progress: 1 } });
  if (cur !== '₡') { S.salary = 2900; S.budget = 0; }
  delete S.startAt; return S;
}
const conPlan = () => { const S = estadoNuevo(); Object.assign(S, { planDone: true, startAt: '2026-11-02', earned: ['plan'], budget: 15000, debts: [{ id: 'vieja1', onb: false, name: 'Vieja', type: 'card', balance: 300000, apr: 36, aprUnknown: false, min: 15000, due: 5, ins: 0, b0: 300000, color: 0 }] }); return S; };

// ---------- la página ----------
async function nuevaPagina(br, { ancho = 440, alto = 956, tema = 'light', motion = 'reduce', touch = false, app = APP } = {}) {
  const esBase = app === 'BASE'; if (esBase) app = BASE_APP;
  const ctx = await br.newContext({ viewport: { width: ancho, height: alto }, colorScheme: tema, reducedMotion: motion, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: touch, isMobile: touch, deviceScaleFactor: 1, acceptDownloads: false });
  await ctx.addInitScript(({ key, titulos }) => {
    // El estado de la prueba llega en la dirección (?k123p=…&k123pId=…), no por sessionStorage: así no hay carrera entre la página vieja y la
    // nueva. Se siembra una sola vez por id (la guarda va en sessionStorage): si al recargar la dirección todavía trajera ?k123p=, no se vuelve
    // a sembrar (eso borraría el borrador de Armá tu plan) y queda anotado. Antes de sembrar se lee si estaban la marca que deja recargar()
    // (k123p.marca) y el borrador (KEY + '.wiz'): así una falla al recargar dice si fue el arnés o la app.
    const I = window.__k123pInicio = { doc: 0, dir: '', conSemilla: false, sembro: false, claves: null, marca: null, borrador: null, pageshow: [], err: null };
    addEventListener('pageshow', e => I.pageshow.push(e.persisted ? 'de la caché' : 'nueva'));
    try {
      I.doc = +(sessionStorage.getItem('k123p.docs') || 0) + 1; sessionStorage.setItem('k123p.docs', String(I.doc));   // qué documento es (cuenta en la pestaña)
      I.dir = location.search.slice(0, 40); I.marca = localStorage.getItem('k123p.marca');
      I.claves = { n: localStorage.length, estado: localStorage.getItem(key) !== null };
      const w = localStorage.getItem(key + '.wiz'); if (w !== null) { try { I.borrador = { paso: JSON.parse(w).step }; } catch (e) { I.borrador = 'raro'; } }
      const q = new URLSearchParams(location.search), n = q.get('k123p'), id = String(q.get('k123pId'));
      if (n !== null) {
        I.conSemilla = true;
        if (sessionStorage.getItem('k123p.sembrado') !== id) { localStorage.clear(); localStorage.setItem(key, n); sessionStorage.setItem('k123p.sembrado', id); I.sembro = true; }
        history.replaceState(null, '', location.pathname);
      }
    } catch (e) { I.err = String(e).slice(0, 120); }
    window.__k123pToasts = []; window.__k123pToques = []; window.__k123pV = null;
    const desc = el => !el ? null : (el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.getAttribute && el.getAttribute('data-action') ? '[data-action=' + el.getAttribute('data-action') + ']' : '') + ' «' + String(el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40) + '»');
    window.__k123pDesc = desc;
    // cada toque: dónde cayó (el, accion); blanco: dentro de lo que la prueba marcó con data-k123p-blanco (caso 9: «Guardar»); boton: el texto
    // del botón que lo recibe; casilla: cae en algo que marca una casilla (la casilla misma, su label, o una fila con data-action o un botón
    // con una sola casilla adentro y sin el título). Con eso 9 y 12c saben si el 2.º toque cayó donde podía hacer el daño (revisión 3, H1).
    const CBS = 'input[type=checkbox],[role=checkbox]', nt = s => String(s || '').replace(/’/g, "'").replace(/\s+/g, ' ').trim(), TT = titulos.map(nt);
    addEventListener('pointerdown', e => {
      const el = document.elementFromPoint(e.clientX, e.clientY), cl = q => el && el.closest ? el.closest(q) : null, a = cl('[data-action],button,a,label,input');
      const bl = cl('[data-k123p-blanco]'), bt = cl('button,[role=button],input[type=button],input[type=submit],[data-action]'), ca = cl(CBS + ',label,[data-action],button');
      const casilla = !!ca && (ca.matches(CBS) || (ca.querySelectorAll(CBS).length === 1 && !TT.some(t => nt(ca.textContent).includes(t))));
      window.__k123pToques.push({ x: Math.round(e.clientX), y: Math.round(e.clientY), tipo: e.pointerType, el: desc(el), accion: desc(a), blanco: bl ? bl.getAttribute('data-k123p-blanco') : null, boton: bt ? nt(bt.innerText || bt.value || bt.textContent).slice(0, 40) : null, casilla });
    }, true);
    const ob = () => { const t = document.getElementById('toast'); if (!t) return setTimeout(ob, 50); const f = () => { const s = String(t.textContent || '').replace(/\s+/g, ' ').trim(); const L = window.__k123pToasts; if (s && L[L.length - 1] !== s) L.push(s); }; new MutationObserver(f).observe(t, { childList: true, subtree: true, characterData: true }); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ob); else ob();
    // caso 12: ¿la hoja salió? Busca un elemento cuyo texto es justo el título (como BUSCAR), fuera de <script>, <style>, <template> y
    // <noscript>: en esta app el diccionario I18N es un <script> dentro de <body>, y su texto no cuenta. enPagina: ese elemento estuvo en la
    // página; vio: además se vio (checkVisibility con opacidad y visibilidad, y una caja de más de 0 px dentro de la pantalla). Mira en cada
    // cambio de la página (MutationObserver) y en cada requestAnimationFrame (con el reloj fijo de Playwright, un temporizador de ~16 ms), por 15 s.
    window.__k123pVigilar = () => {
      const V = window.__k123pV = { vio: false, enPagina: false, cuadros: 0, cuadroVio: null };
      const norm = s => String(s || '').replace(/’/g, "'").replace(/\s+/g, ' ').trim(), T = titulos.map(norm), cab = T.map(x => x.slice(0, 10));
      const vis = e => { if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth; };
      const filtro = { acceptNode: n => n.nodeType === 1 ? (/^(SCRIPT|STYLE|TEMPLATE|NOSCRIPT)$/.test(n.tagName) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_SKIP) : NodeFilter.FILTER_ACCEPT };
      const mira = () => {
        if (V.vio || !document.body) return;
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, filtro); let n;
        while ((n = w.nextNode())) {
          const s = norm(n.nodeValue); if (s.length < 2 || !cab.some(c => s.includes(c) || c.includes(s))) continue;
          for (let e = n.parentElement, k = 0; e && e !== document.body && k < 4; e = e.parentElement, k++) {
            if (!T.includes(norm(e.textContent))) continue;
            V.enPagina = true; if (vis(e)) { V.vio = true; V.cuadroVio = V.cuadros; return; }
          }
        }
      };
      let fin = false; const cuadro = () => { if (fin || V.vio) return; V.cuadros++; mira(); requestAnimationFrame(cuadro); };
      mira(); requestAnimationFrame(cuadro);
      const ob = new MutationObserver(() => { mira(); if (V.vio) ob.disconnect(); });
      ob.observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true });
      setTimeout(() => { fin = true; ob.disconnect(); }, 15000);
    };
  }, { key: KEY, titulos: TITULOS });
  if (INIT && !esBase) {   // solo para probar la prueba (la hoja de mentira y sus mutantes); nunca en la app de BASE
    if (MUT) await ctx.addInitScript({ content: `window.__falsoMut = ${MUT};` });
    if (FORMA) await ctx.addInitScript({ content: `window.__falsoForma = ${JSON.stringify(FORMA)};` });
    await ctx.addInitScript({ path: INIT });
  }
  const pg = await ctx.newPage(); pg._err = []; pg._dialogs = []; pg._app = app;
  pg.on('pageerror', e => pg._err.push(String(e.message).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push('console: ' + m.text().slice(0, 200)); });
  pg.on('dialog', d => { pg._dialogs.push(d.message()); d.dismiss().catch(() => {}); });
  await pg.clock.setFixedTime(new Date(RELOJ));
  await pg.goto('file://' + app); await esperarApp(pg);
  return pg;
}
async function esperarApp(pg) {
  await pg.waitForFunction(() => typeof render === 'function' && document.getElementById('view') && document.getElementById('view').children.length > 0, null, { timeout: 60000 });
  await quieto(pg, 500, 3000);
}
// espera a que no cambie nada de lo que la prueba lee (avisos, logros, pagos, hojas, pestaña, Armá tu plan) durante «estable» ms, con un tope.
// Una comprobación de «no pasa X» necesita una ventana: es esta, y se mide desde el último cambio, no desde el toque.
async function quieto(pg, estable = 1200, tope = 8000) {
  const firma = () => pg.evaluate(() => { try { return JSON.stringify([(window.__k123pToasts || []).length, typeof S !== 'undefined' ? [(S.earned || []).length, (S.payments || []).length, (S.debts || []).map(d => d.balance).join()] : 0, !!document.querySelector('#sheet.open'), !!document.querySelector('#confirm.open'), typeof tab !== 'undefined' ? tab : '', (typeof wiz !== 'undefined') && !!wiz, ((document.getElementById('toast') || {}).textContent || '')]); } catch (e) { return 'x'; } }).catch(() => 'x');
  const t0 = Date.now(); let f = await firma(), desde = Date.now();
  while (Date.now() - t0 < tope) { await pg.waitForTimeout(150); const g = await firma(); if (g !== f) { f = g; desde = Date.now(); } else if (Date.now() - desde >= estable) return true; }
  return false;
}
// pone el estado S y abre la app otra vez. La página vieja no escribe más (su guardado al salir podía pisar el estado nuevo) y el estado
// va en la dirección; se comprueba que la app arrancó con ese estado y si no, se vuelve a intentar, con un aviso INFO cada vez.
let semillas = 0;
async function cargar(pg, S, reloj = RELOJ) {
  const firma = x => JSON.stringify({ o: !!x.onboarded, l: x.lang, c: x.cur, d: (x.debts || []).map(d => d.id), p: (x.payments || []).length, pd: !!x.planDone });
  for (let i = 0; ; i++) {
    await pg.clock.setFixedTime(new Date(reloj));
    await pg.evaluate(() => { const n = function () {}; Storage.prototype.setItem = n; Storage.prototype.removeItem = n; Storage.prototype.clear = n; }).catch(() => {});
    await pg.goto('file://' + pg._app + '?k123p=' + encodeURIComponent(JSON.stringify(S)) + '&k123pId=' + process.pid + '-' + (++semillas)); await esperarApp(pg);
    const f = await pg.evaluate(() => JSON.parse(JSON.stringify(S)));
    if (firma(f) === firma(S)) break;
    if (i >= 2) throw new Error('la app no arrancó con el estado de la prueba: ' + firma(f) + ' en vez de ' + firma(S));
    console.log(`INFO  (otra vez) la app arrancó con otro estado (${firma(f)}); se carga de nuevo, intento ${i + 2} de 3`);
  }
  await pg.evaluate(() => { window.__k123pMarca = 1; });
}
const leerS = pg => pg.evaluate(() => JSON.parse(JSON.stringify(S)));
const leerGuardado = pg => pg.evaluate(k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, KEY);
const vista = async pg => (await pg.evaluate(() => (document.getElementById('view') || {}).innerText || '')).replace(/\s+/g, ' ').trim();
async function irA(pg, tb) {
  const n = pg.locator(`nav [data-action=tab][data-tab=${tb}]`).filter({ visible: true });
  // sin la barra a la vista (por ejemplo, Armá tu plan sigue abierto encima) se cambia de pestaña por código, para leer y no cortar el caso
  if (await n.count()) { await n.first().click(); } else await pg.evaluate(tb => { tab = tb; render(); }, tb);
  await pg.waitForFunction(tb => typeof tab !== 'undefined' && tab === tb, tb, { timeout: 4000 }).catch(() => {});
  await quieto(pg, 400, 3000); await pg.evaluate(() => scrollTo(0, 0));
}
const abiertoAlgo = pg => pg.evaluate(() => ({ hoja: !!document.querySelector('#sheet.open'), confirm: !!document.querySelector('#confirm.open'), wiz: (typeof wiz !== 'undefined') && !!wiz, tab: typeof tab !== 'undefined' ? tab : null }));

// ---------- Armá tu plan, por los toques ----------
const paso = pg => pg.evaluate(() => (typeof wiz !== 'undefined' && wiz) ? wiz.step : -1);
async function esperarPaso(pg, de, ms = 4000) {
  await pg.waitForFunction(a => ((typeof wiz !== 'undefined' && wiz) ? wiz.step : -1) !== a, de, { timeout: ms }).catch(() => {});
  await pg.waitForTimeout(120);
}
// 6v8.19: la misma acción no se acepta otra vez antes de 700 ms; una persona no toca tan rápido, así que se espera 800 ms entre dos iguales
async function tocarWiz(pg, accion, extra = '') {
  pg._ult = pg._ult || {}; const dt = Date.now() - (pg._ult[accion] || 0); if (dt < 800) await pg.waitForTimeout(800 - dt);
  const b = pg.locator(`#view [data-action=${accion}]${extra}`).filter({ visible: true }).first(); await b.click(); pg._ult[accion] = Date.now();
}
async function abrirArma(pg) {
  for (const tb of ['today', 'debts']) {
    await irA(pg, tb);
    const b = pg.locator('#view [data-action=wiz-open]').filter({ visible: true });
    await b.first().waitFor({ state: 'visible', timeout: tb === 'today' ? 6000 : 3000 }).catch(() => {});
    if (await b.count()) { await b.first().click(); await pg.waitForFunction(() => typeof wiz !== 'undefined' && wiz && wiz.step === 0, null, { timeout: 5000 }); return; }
  }
  throw new Error('no encontré el botón que abre Armá tu plan · ' + JSON.stringify(await abiertoAlgo(pg)) + ' · ' + (await vista(pg)).slice(0, 220));
}
async function anotarDeuda(pg, d) {
  const n0 = await pg.evaluate(() => wiz.debts.length);
  await pg.locator(`#wType [data-v=${d.type}]`).click();
  await pg.fill('#wName', d.name);
  if (d.type !== 'cuotas') {
    await pg.fill('#wBal', String(d.balance));
    if (d.unk) {
      await pg.locator('#wUnk').check();
      // desde 6v8.81 (capa 99e-paso1-fila.js), un toque real en «No la sé» abre una hoja con «Entendido» (data-action=close) que tapa
      // «Agregar»: si sale, se cierra con ese botón y se espera a que se vaya. En la base 2d0bcecf esa hoja no existe y no se toca nada.
      const t0 = Date.now(); while (!(await pg.locator('#sheet.open').count()) && Date.now() - t0 < 1000) await pg.waitForTimeout(50);
      if (await pg.locator('#sheet.open').count()) {
        await pg.locator('#sheet.open [data-action=close]').filter({ visible: true }).first().click();
        await pg.waitForFunction(() => !document.querySelector('#sheet.open'), null, { timeout: 4000 }).catch(() => {});
        await quieto(pg, 300, 2000);
      }
    } else await pg.fill('#wApr', String(d.apr));
  }
  await pg.fill('#wMin', String(d.min));
  if (d.type === 'cuotas') await pg.fill('#wLeft', String(d.left));
  const tag = await pg.evaluate(() => document.getElementById('wDue').tagName);
  if (tag === 'SELECT') await pg.selectOption('#wDue', String(d.due)); else await pg.fill('#wDue', String(d.due));
  if (d.type === 'loan' && d.ins) await pg.fill('#wIns', String(d.ins));
  await tocarWiz(pg, 'wiz-add');
  await pg.waitForFunction(n => wiz && wiz.debts.length > n, n0, { timeout: 4000 }).catch(() => {});
  const r = await pg.evaluate(n => ({ n: wiz.debts.length, d: wiz.debts[wiz.debts.length - 1], err: (document.getElementById('wErr') || {}).textContent }), n0);
  if (r.n <= n0) throw new Error('el paso 1 no guardó «' + d.name + '»: ' + r.err);
  return r.d;
}
// recargar a mitad de Armá tu plan (caso 12): la app tiene que volver al mismo paso (regla del proyecto: recargar nunca saca del armado del plan).
// Antes de recargar deja la clave k123p.marca en localStorage; después dice si la marca siguió, qué dirección tenía la página al abrir, si el
// guion de inicio volvió a sembrar, si el borrador (KEY + '.wiz') estaba al abrir y qué tipo de navegación hubo. Espera hasta 8 s el paso.
async function recargar(pg) {
  const a = await paso(pg);
  const antes = await pg.evaluate(k => { localStorage.setItem('k123p.marca', '1'); const w = localStorage.getItem(k + '.wiz'); let b = null; if (w !== null) { try { b = { paso: JSON.parse(w).step }; } catch (e) { b = 'raro'; } } return { doc: (window.__k123pInicio || {}).doc, claves: localStorage.length, borrador: b, dir: location.search.slice(0, 40), historial: history.length }; }, KEY);
  if (SAB === 'recarga') await pg.evaluate(() => localStorage.clear());   // sabotaje (H5): el arnés pierde el localStorage justo antes de recargar
  let errApp = null;
  await pg.reload(); try { await esperarApp(pg); } catch (e) { errApp = String(e && e.message || e).split('\n')[0].slice(0, 120); }
  const t0 = Date.now();
  await pg.waitForFunction(a => typeof wiz !== 'undefined' && wiz && wiz.step === a, a, { timeout: 8000 }).catch(() => {});
  const ms = Date.now() - t0, despues = await paso(pg);
  const al = await pg.evaluate(() => { const I = window.__k123pInicio || {}; let tipo = null; try { tipo = performance.getEntriesByType('navigation')[0].type; } catch (e) {}
    const r = { doc: I.doc, pageshow: I.pageshow, clavesAlAbrir: I.claves, marcaAlAbrir: I.marca, marcaAhora: localStorage.getItem('k123p.marca'), dirAlAbrir: I.dir, dirAhora: location.search.slice(0, 40), conSemilla: I.conSemilla, sembro: I.sembro, borradorAlAbrir: I.borrador, onboarded: typeof S !== 'undefined' ? !!S.onboarded : null, navegacion: tipo, historial: history.length, err: I.err };
    localStorage.removeItem('k123p.marca'); return r; });
  pg._recargo = { antes: a, despues, ms, deudas: await pg.evaluate(() => (typeof wiz !== 'undefined' && wiz) ? wiz.debts.map(d => d.name) : null).catch(() => null), antesDeRecargar: antes, alAbrir: al, errApp };
  console.log(`INFO  recargar en el paso ${a}: ${despues === a ? `Armá tu plan volvió al paso ${a} (${ms} ms después de que la app arrancó)` : `Armá tu plan NO volvió (quedó en ${despues}, se esperó ${ms} ms)`} · antes de recargar ${JSON.stringify(antes)} · al abrir ${JSON.stringify(al)}${errApp ? ' · la app no arrancó: ' + errApp : ''}${SAB === 'recarga' ? ' · SAB=recarga: el localStorage se borró antes de recargar' : ''}`);
}
async function armar(pg, deudas, opc = {}) { await abrirArma(pg); return seguirArma(pg, deudas, opc); }
// sigue Armá tu plan desde el paso en que esté hasta el paso 5; mas = lo de más del paso 2; recargarEn = 1 o 5: recarga la página en ese paso
async function seguirArma(pg, deudas, { mas = 0, metodo = 'snowball', antesDeEmpezar, recargarEn } = {}) {
  if (await paso(pg) === 0) { await tocarWiz(pg, 'wiz-next'); await esperarPaso(pg, 0); }                        // «Empezar»
  const g = [];
  if (await paso(pg) === 1) {
    for (const d of deudas) g.push(await anotarDeuda(pg, d));
    if (recargarEn === 1) { await recargar(pg); if (pg._recargo.despues !== 1) throw new Error(`al recargar en el paso 1, Armá tu plan no volvió (quedó en ${pg._recargo.despues})`); }
    await tocarWiz(pg, 'wiz-next'); await esperarPaso(pg, 1);                                                   // «Ya anoté todas»
  }
  if (await paso(pg) === 2) {
    await pg.fill('#wBudget', String(mas));
    await tocarWiz(pg, 'wiz-next'); await esperarPaso(pg, 2, 1500);
    if (await paso(pg) === 2) {                                                     // 12.1: con poco no avanza; se toca «Usar»
      const u = pg.locator('#view [data-action=wiz-use-need]').filter({ visible: true });
      if (await u.count()) { await u.first().click(); await pg.waitForFunction(() => wiz && wiz.step === 2, null, { timeout: 2000 }).catch(() => {}); }
      await tocarWiz(pg, 'wiz-next'); await esperarPaso(pg, 2);
    }
  }
  if (await paso(pg) === 3) { await tocarWiz(pg, 'wiz-next'); await esperarPaso(pg, 3); }
  if (await paso(pg) === 4) {
    const c = pg.locator(`#view [data-action=wiz-choose][data-m=${metodo}]`).filter({ visible: true });
    if (await c.count()) await c.first().click(); else await tocarWiz(pg, 'wiz-choose');
    await esperarPaso(pg, 4);
  }
  if (recargarEn === 5) { await recargar(pg); if (pg._recargo.despues !== 5) throw new Error(`al recargar en el paso 5, Armá tu plan no volvió (quedó en ${pg._recargo.despues})`); }
  const s = await paso(pg); if (s !== 5) throw new Error('Armá tu plan no llegó al paso 5 (quedó en ' + s + ')');
  if (antesDeEmpezar) await antesDeEmpezar(g);
  return g;
}
// toca «Empezar mi plan» y espera a que pase algo: Armá tu plan se cierra o sale la hoja (punto 1: la hoja sale «antes de cerrar»)
async function empezar(pg) {
  await pg.evaluate(() => { window.__k123pToasts = []; }); await tocarWiz(pg, 'wiz-finish');
  const t0 = Date.now();
  for (;;) {
    await pg.waitForTimeout(100);
    const r = { wiz: await pg.evaluate(() => (typeof wiz !== 'undefined') && !!wiz).catch(() => true), hoja: !!(await pg.evaluate(BUSCAR, TITULOS).catch(() => null)) };
    if (!r.wiz || r.hoja) break;
    if (Date.now() - t0 > 5000) throw new Error('«Empezar mi plan» no cerró Armá tu plan ni sacó una hoja en 5 s');
  }
  return t0;
}

// ---------- la hoja nueva: por su título ----------
// El título tiene que ser un elemento cuyo texto es exactamente q54_t (nada más adentro). Las casillas, input[type=checkbox] o role=checkbox.
function BUSCAR(titulos) {
  const norm = s => String(s || '').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
  const vis = e => { if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth; };
  document.querySelectorAll('[data-k123p]').forEach(e => e.removeAttribute('data-k123p'));
  const tit = [...document.querySelectorAll('body *')].filter(e => titulos.includes(norm(e.textContent)) && vis(e));
  const t = tit.find(e => !tit.some(o => o !== e && e.contains(o)));
  if (!t) return null;
  const CB = 'input[type=checkbox],[role=checkbox]';
  let c = t.closest('[role=dialog],[role=alertdialog],dialog,#sheet,#confirm');
  if (!c || !c.querySelector(CB)) { let a = t.parentElement; while (a && a !== document.body && !a.querySelector(CB)) a = a.parentElement; if (a && a !== document.body) c = a; }
  if (!c) c = t.parentElement;
  c.setAttribute('data-k123p', 'hoja'); t.setAttribute('data-k123p', 'titulo');
  const r = c.getBoundingClientRect();
  return { titulo: norm(t.textContent), texto: norm(c.innerText), rect: { x: r.x, y: r.y, w: r.width, h: r.height }, enSheet: !!t.closest('#sheet'), wiz: (typeof wiz !== 'undefined') && !!wiz };
}
// ¿no queda la hoja ni Armá tu plan? (lo que espera guardar)
function SIN_HOJA(titulos) {
  const norm = s => String(s || '').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
  const hay = [...document.querySelectorAll('body *')].some(e => titulos.includes(norm(e.textContent)) && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }));
  return !hay && !((typeof wiz !== 'undefined') && wiz);
}
async function buscarHoja(pg, ms = 3500) {
  const t0 = Date.now();
  for (;;) { const h = await pg.evaluate(BUSCAR, TITULOS); if (h || Date.now() - t0 > ms) return h; await pg.waitForTimeout(150); }
}
const hojaLoc = pg => pg.locator('[data-k123p=hoja]');
// las filas: una por casilla (getByRole), con el texto de la fila (lo más grande alrededor de la casilla que no tiene otra casilla)
async function filas(pg) {
  const cbs = hojaLoc(pg).getByRole('checkbox'); const n = await cbs.count(), out = [];
  for (let i = 0; i < n; i++) {
    const el = cbs.nth(i);
    const f = await el.evaluate(e => { const c = document.querySelector('[data-k123p=hoja]'), CB = 'input[type=checkbox],[role=checkbox]'; let r = e;
      while (r.parentElement && r.parentElement !== c && r.parentElement.querySelectorAll(CB).length === 1) r = r.parentElement;
      const b = r.getBoundingClientRect(); return { texto: String(r.innerText || '').replace(/\s+/g, ' ').trim(), caja: { x: b.x, y: b.y, w: b.width, h: b.height } }; });
    f.marcada = await el.isChecked().catch(() => null); out.push(f);
  }
  return out;
}
async function tocarCasilla(pg, i) {
  const el = hojaLoc(pg).getByRole('checkbox').nth(i);
  const antes = await el.isChecked().catch(() => null);
  try { await el.click({ timeout: 2500 }); } catch (e) {
    const b = await el.evaluate(e => { const c = document.querySelector('[data-k123p=hoja]'), CB = 'input[type=checkbox],[role=checkbox]'; let r = e; while (r.parentElement && r.parentElement !== c && r.parentElement.querySelectorAll(CB).length === 1) r = r.parentElement; r.scrollIntoView({ block: 'center' }); const q = r.getBoundingClientRect(); return { x: q.x + q.width / 2, y: q.y + q.height / 2 }; });
    await pg.mouse.click(b.x, b.y);
  }
  await el.evaluate((e, a) => new Promise(ok => { const t0 = Date.now(); const f = () => { const v = e.matches('input') ? e.checked : e.getAttribute('aria-checked') === 'true'; if (v !== a || Date.now() - t0 > 1000) ok(); else setTimeout(f, 30); }; f(); }), antes).catch(() => {});
  return { antes, despues: await el.isChecked().catch(() => null) };
}
// espera (hasta ms) a que la casilla quede en v; devuelve lo que quedó
async function hastaMarca(pg, el, v, ms) { const t0 = Date.now(); for (;;) { const x = await el.isChecked().catch(() => null); if (x === v || Date.now() - t0 > ms) return x === v; await pg.waitForTimeout(50); } }
// marca las filas cuyo texto tiene esos nombres; vuelve a buscar la hoja por si se redibujó
async function marcar(pg, nombres) {
  for (const nm of nombres) {
    await pg.evaluate(BUSCAR, TITULOS);
    const F = await filas(pg); const i = F.findIndex(f => f.texto.includes(nm));
    if (i < 0) throw new Error('no hay fila con «' + nm + '»');
    if (F[i].marcada === true) continue;   // ya estaba marcada (eso lo cuenta «empiezan sin marcar»): no se toca, para no desmarcarla
    const r = await tocarCasilla(pg, i); if (r.despues !== true) throw new Error('la casilla de «' + nm + '» no quedó marcada (antes: ' + r.antes + ')');
  }
}
function botonGuardar(pg, lang) { return hojaLoc(pg).getByRole('button', { name: TX[lang].save, exact: true }).filter({ visible: true }).first(); }
// toca «Guardar» y espera la condición: la hoja se fue y Armá tu plan quedó cerrado; después, que la pantalla quede quieta
async function guardar(pg, lang) {
  await pg.evaluate(BUSCAR, TITULOS);
  const b = botonGuardar(pg, lang); await b.scrollIntoViewIfNeeded(); await b.click();
  await pg.waitForFunction(SIN_HOJA, TITULOS, { timeout: 6000 }).catch(() => {});
  await quieto(pg, 600, 5000);
}
async function cerrarAfuera(pg) {
  const h = await pg.evaluate(BUSCAR, TITULOS); if (!h) return 'no estaba';
  let como;
  if (h.rect.y > 40) { await pg.mouse.click(Math.round((await pg.viewportSize()).width / 2), Math.round(h.rect.y / 2)); como = 'tocar afuera, arriba de la hoja'; }
  else { await pg.keyboard.press('Escape'); como = 'Escape (la hoja llega arriba)'; }
  await pg.waitForFunction(SIN_HOJA, TITULOS, { timeout: 4000 }).catch(() => {}); await quieto(pg, 600, 4000);
  return como;
}

// ---------- lecturas de pantalla ----------
async function hoyTexto(pg) { await irA(pg, 'today'); return vista(pg); }
// en Deudas, los elementos más chicos que tienen el nombre de la deuda y «toca pagar el …» o «pagado el …»
async function filasDeudas(pg, nombre) {
  await irA(pg, 'debts');
  return pg.evaluate(nm => { const v = document.getElementById('view'), re = /(toca pagar el|pagado el|due on the|paid on )/i;
    const C = [...v.querySelectorAll('*')].filter(e => e.checkVisibility() && (e.innerText || '').includes(nm) && re.test(e.innerText || ''));
    return C.filter(e => !C.some(o => o !== e && e.contains(o))).map(e => e.innerText.replace(/\s+/g, ' ').trim()); }, nombre);
}
async function focoHoy(pg) { await irA(pg, 'today'); return pg.evaluate(() => { const f = document.querySelector('#view .focus-card'); return f ? f.innerText.replace(/\s+/g, ' ').trim() : ''; }); }
const pagosAntes = S => (S.payments || []).filter(p => p.antes === 1);
const logros = pg => pg.evaluate(() => ({ earned: [...(S.earned || [])].sort(), ok: achievements().filter(a => a.ok).map(a => a.id).sort(), done: ACH.filter(a => { try { return !!a.done(); } catch (e) { return false; } }).map(a => a.id).sort() }));
const toasts = pg => pg.evaluate(() => window.__k123pToasts.slice());
const planGuardado = (G, nombres) => !!G && G.planDone === true && nombres.every(n => (G.debts || []).some(d => d.name === n));
// Deudas › Tu plan (punto 4): la frase con «Terminás», la parada de cada deuda en el camino («Este mes ₡… · …», a la vista) y la fila de
// «Cuánto va a cada deuda este mes» (en la v8 ese bloque sigue en la página, escondido por el camino: se lee su texto); y el saldo de inicio
// del mes de la app (monthStart, una función de la base).
async function leerPlan(pg, nombres) {
  await irA(pg, 'debts');
  return pg.evaluate(({ nombres, split, esteMes }) => {
    const v = document.getElementById('view'), norm = s => String(s || '').replace(/\s+/g, ' ').trim(), all = [...v.querySelectorAll('*')];
    const menor = L => L.filter(e => !L.some(o => o !== e && e.contains(o)));
    const T = menor(all.filter(e => /Terminás todo|Everything is paid/.test(e.textContent || '') && e.checkVisibility()));
    const monto = s => { const m = String(s).match(/₡\s?([\d,]+(?:\.\d+)?)(?!.*₡)/); return m ? +m[1].replace(/,/g, '') : null; };
    const parada = {}, fila = {};
    for (const nm of nombres) {
      const P = menor(all.filter(e => e.checkVisibility() && norm(e.innerText).includes(nm) && norm(e.innerText).includes(esteMes + ' ₡')));
      const t = P.length ? norm(P[0].innerText) : null, m = t && t.match(new RegExp(esteMes + ' ₡([\\d,]+)'));
      parada[nm] = t ? { texto: t, monto: m ? +m[1].replace(/,/g, '') : null } : null;
    }
    const h = all.find(e => norm(e.textContent) === split);
    let box = h; while (box && box !== v && !/Suman /.test(box.textContent || '')) box = box.parentElement;
    if (box && box !== v) for (const nm of nombres) {
      const F = menor([...box.querySelectorAll('*')].filter(e => norm(e.textContent).includes(nm) && /₡[\d,]+/.test(e.textContent || '')));
      fila[nm] = F.length ? { texto: norm(F[0].textContent), monto: monto(F[0].textContent) } : null;
    }
    return { terminas: T.length ? norm(T[0].textContent) : null, parada, fila, bloque: !!(box && box !== v),
      inicio: typeof monthStart === 'function' ? Object.fromEntries(monthStart().map(d => [d.id, d.balance])) : null };
  }, { nombres, split: TX.es.split, esteMes: TX.es.esteMes });
}

// el camino de siempre hasta la hoja: devuelve {g (las deudas guardadas en el paso 1), h (la hoja o null), ms (cuánto tardó en salir)}.
// Si el camino se traba, lo intenta otra vez (INFO); con reintento: false (12a y 12b) no: el primer intento es el que cuenta y el error sube.
async function hastaLaHoja(pg, S, reloj, deudas, opc = {}) {
  let g, t0;
  for (let i = 0; ; i++) {
    try { await cargar(pg, S, reloj); g = await armar(pg, deudas, opc); t0 = await empezar(pg); break; }
    catch (e) { if (i >= 1 || opc.reintento === false) throw e; console.log('INFO  (otra vez) el camino hasta «Empezar mi plan» se trabó: ' + String(e.message).slice(0, 200)); }
  }
  const h = await buscarHoja(pg, opc.espera || 3500);
  return { g, h, ms: h ? Date.now() - t0 : null };
}
async function erroresConsola(caso, pg, que) { ver(caso, 'control', 'sin errores de consola' + (que ? ' (' + que + ')' : ''), !pg._err.length, '[]', pg._err.slice(0, 3)); pg._err.length = 0; }

// =====================================================================================================================
// Caso 1 · el de Revisión (spec 6v8.54, «El error» y puntos 1 a 4; la tabla de medidas de Revisión, que no está en el repo): 20 nov, tarjeta del 5, ₡440,000, mínimo ₡46,000, 36 %
// =====================================================================================================================
async function caso1(br) {
  const C = '1', hoy = RELOJ.slice(0, 10), pg = await nuevaPagina(br);
  const D = { name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 };
  // 1a · marcar y Guardar
  let { g, h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [D]);
  ver(C, 'control', 'el paso 1 guardó la tarjeta como se escribió', g[0].balance === 440000 && g[0].min === 46000 && g[0].due === 5 && g[0].apr === 36, 'B ₡440,000, mínimo ₡46,000, día 5, 36 %', { balance: g[0].balance, min: g[0].min, due: g[0].due, apr: g[0].apr });
  // la referencia contra la cuenta de esta prueba (no toca la app)
  const [rf0] = ref([{ tipo: 'pago', hoy, moneda: '₡', deuda: deudaRef(g[0]) }]), mio0 = pagoEsperado(g[0], hoy, '₡');
  ver(C, 'ref', '1 · la cuenta de esta prueba y la referencia de Revisión dicen lo mismo (₡46,000, 2026-11-05, interest ₡14,155)', rf0.ok && mismoPago(rf0.pago, mio0) && rf0.pago.interest === 14155, resumen(mio0), rf0.ok ? rf0.pago : rf0.error);
  ver(C, 'K123', '1a · al tocar «Empezar mi plan» sale la hoja con el título q54_t (punto 1)', !!h, TX.es.t, h ? h.titulo : 'no salió');
  const N1a = ['1a · cuando sale la hoja, Armá tu plan sigue abierto debajo (punto 1: «antes de cerrar Armá tu plan»)', '1a · una sola fila, la de «Tarjeta» (punto 2)', '1a · el saldo sigue en ₡440,000 (punto 3, «saldo: no se toca»)',
    '1a · un pago antes: 1 igual al de la referencia (total, fecha, ins e interest del punto 3)', '1a · Hoy no dice «Tocaba pagar el 5 de noviembre.» (punto 4)', '1a · en Deudas la fila de la tarjeta dice «pagado el 5» (punto 4, 6bz)',
    '1a · el plan quedó guardado (planDone y la deuda, también en localStorage)', '1a · al recargar sigue el saldo, el pago y Hoy sin «Tocaba pagar»'];
  if (!h) {
    const v = await hoyTexto(pg); sinHoja(C, N1a, 'Hoy: ' + tocaba(v));
    // la razón, como la midió Revisión: sin la hoja, «Ya pagué» baja el saldo otra vez
    const b = pg.locator('#view .focus-card [data-action=pay]').filter({ visible: true });
    if (await b.count()) { await b.first().click(); await pg.locator('#sheet.open [data-action=pay-confirm]').first().waitFor({ timeout: 4000 }).catch(() => {}); await pg.locator('#sheet [data-action=pay-confirm]').first().click(); await quieto(pg, 600, 4000);
      const pa = pg.locator('#sheet.open [data-action=pay-all]'); if (await pa.count()) { await pg.waitForTimeout(750); await pa.first().click(); await quieto(pg, 600, 4000); }
      const s = await leerS(pg); info(C, `sin la hoja, Hoy pide «Ya pagué» y al tocarlo la tarjeta queda en ₡${s.debts[0]?.balance?.toLocaleString('en-US')} (Revisión midió ₡407,200)`); }
  } else {
    ver(C, 'K123', N1a[0], h.wiz === true, 'Armá tu plan abierto (wiz) al salir la hoja', { wiz: h.wiz });
    const F = await filas(pg);
    ver(C, 'K123', N1a[1], F.length === 1 && F[0].texto.includes('Tarjeta'), '1 fila con «Tarjeta»', F.map(f => f.texto));
    await marcar(pg, ['Tarjeta']); await guardar(pg, 'es');
    const s = await leerS(pg), A = pagosAntes(s), d = s.debts.find(x => x.name === 'Tarjeta');
    ver(C, 'K123', N1a[2], d && d.balance === 440000, 440000, d && d.balance);
    const [rf] = ref([{ tipo: 'pago', hoy, moneda: '₡', deuda: deudaRef(d) }]);
    ver(C, 'K123', N1a[3], A.length === 1 && s.payments.length === 1 && rf.ok && mismoPago(resumen(A[0]), rf.pago) && !A[0].extra, rf.ok ? { ...rf.pago, S0: Math.round(rf.S0 * 100) / 100 } : rf.error, A.map(resumen));
    const v = await hoyTexto(pg);
    ver(C, 'K123', N1a[4], !v.includes(TX.es.late(5, 10)), 'sin ' + TX.es.late(5, 10), tocaba(v));
    const fd = await filasDeudas(pg, 'Tarjeta');
    ver(C, 'K123', N1a[5], fd.length > 0 && fd.every(x => x.includes(TX.es.paid(5)) && !x.includes(TX.es.due(5))), 'pagado el 5', fd);
    const G = await leerGuardado(pg), ab = await abiertoAlgo(pg);
    ver(C, 'K123', N1a[6], planGuardado(G, ['Tarjeta']) && !ab.wiz && pagosAntes(G).length === 1, 'planDone, «Tarjeta» y el pago en localStorage; Armá tu plan cerrado', { planDone: G && G.planDone, deudas: G && G.debts.map(x => x.name), antes: G && pagosAntes(G).length, wiz: ab.wiz });
    await pg.reload(); await esperarApp(pg);
    const s2 = await leerS(pg), v2 = await hoyTexto(pg);
    ver(C, 'K123', N1a[7], s2.debts[0]?.balance === 440000 && pagosAntes(s2).length === 1 && !v2.includes(TX.es.late(5, 10)), 'saldo ₡440,000, 1 pago antes, sin «Tocaba pagar»', { saldo: s2.debts[0]?.balance, antes: pagosAntes(s2).length, hoy: tocaba(v2) });
  }
  // 1b · sin marcar: Guardar sin nada
  ({ g, h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [D]));
  ver(C, 'K123', '1b · sale la hoja (otra vez, para no marcar nada)', !!h, TX.es.t, h ? h.titulo : 'no salió');
  if (h) await guardar(pg, 'es');
  const s = await leerS(pg), v = await hoyTexto(pg), G = await leerGuardado(pg);
  ver(C, 'guarda', '1b · sin marcar no se guarda ningún pago y el saldo sigue en ₡440,000', s.payments.length === 0 && s.debts[0]?.balance === 440000, '0 pagos, ₡440,000', { pagos: s.payments.length, saldo: s.debts[0]?.balance });
  ver(C, 'control', '1b · sin marcar Hoy sigue con «Tocaba pagar el 5 de noviembre.»', v.includes(TX.es.late(5, 10)), TX.es.late(5, 10), tocaba(v));
  ver(C, 'guarda', '1b · sin marcar el plan quedó guardado', planGuardado(G, ['Tarjeta']), 'planDone y «Tarjeta»', G && { planDone: G.planDone, deudas: G.debts.map(x => x.name) });
  await erroresConsola(C, pg);
  await pg.context().close();
  // 1c · lo mismo que 1a sin reducir movimiento (la hoja sube con su animación)
  const pc = await nuevaPagina(br, { motion: 'no-preference' });
  const r = await hastaLaHoja(pc, estadoNuevo(), RELOJ, [D]);
  const n1c = '1c · sin reducir movimiento: sale la hoja, se marca, se guarda: saldo ₡440,000, un pago antes igual al de la referencia, Hoy sin «Tocaba pagar»';
  if (!r.h) sinHoja(C, [n1c]);
  else {
    await marcar(pc, ['Tarjeta']); await guardar(pc, 'es');
    const s3 = await leerS(pc), A3 = pagosAntes(s3), v3 = await hoyTexto(pc);
    const [rf3] = ref([{ tipo: 'pago', hoy, moneda: '₡', deuda: deudaRef(s3.debts[0]) }]);   // la deuda nueva tiene otro id
    ver(C, 'K123', n1c, rf3.ok && s3.debts[0]?.balance === 440000 && A3.length === 1 && s3.payments.length === 1 && mismoPago(resumen(A3[0]), rf3.pago) && !v3.includes(TX.es.late(5, 10)), { saldo: 440000, pago: rf3.ok ? rf3.pago : rf3.error, hoy: 'sin «Tocaba pagar»' }, { saldo: s3.debts[0]?.balance, pagos: s3.payments.map(resumen), hoy: tocaba(v3) });
  }
  await erroresConsola(C, pc, 'sin reducir movimiento');
  await pc.context().close();
}

// =====================================================================================================================
// Caso 2 · las 56 combinaciones de la tabla de medidas de Revisión (no está en el repo): día en que se arma el plan × día de la deuda, noviembre; 2a y 2b: cada mitad
// =====================================================================================================================
async function caso2(br, parte) {
  const C = '2' + (parte || ''), pg = await nuevaPagina(br);
  let DIAS = [1, 4, 8, 12, 16, 20, 24, 28], DUES = [1, 5, 10, 15, 20, 25, 28];
  if (RAPIDO) { DIAS = [1, 12, 20, 28]; DUES = [1, 5, 15, 20, 28]; }
  if (parte === 'a') DIAS = DIAS.filter(d => d <= 12); else if (parte === 'b') DIAS = DIAS.filter(d => d > 12);
  let nComb = 0, hojaBien = 0, tocabaMarcado = 0, tocabaSin = 0, conHoja = 0, refBien = 0, msMax = 0; const malHoja = [], malMarc = [], malSin = [], malRef = [];
  for (const dia of DIAS) for (const due of DUES) {
    nComb++;
    const reloj = `2026-11-${String(dia).padStart(2, '0')}T10:00:00-06:00`, hoy = reloj.slice(0, 10), D = { name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due };
    const espera = due < dia;                                          // punto 1: dueThisMonth(d) < hoy
    const [rf] = ref([{ tipo: 'filas', hoy, deudas: [deudaRef({ ...D, id: 'x' })] }]);
    if (rf.ok && (rf.filas.length === 1) === espera) refBien++; else malRef.push(`${dia}/${due}: ${rf.ok ? rf.filas.length + ' filas' : rf.error}`);
    // la misma ventana con hoja y sin hoja: 3,5 s desde que Armá tu plan se cerró o salió algo (una hoja que llega tarde también se ve)
    const { h, ms } = await hastaLaHoja(pg, estadoNuevo(), reloj, [D], { espera: 3500 });
    if (ms) msMax = Math.max(msMax, ms);
    let F = [];
    if (h) F = await filas(pg);
    const bien = espera ? (!!h && F.length === 1 && F[0].texto.includes('Tarjeta')) : !h;
    if (bien) hojaBien++; else malHoja.push(`${dia}/${due}: ${espera ? 'esperaba la hoja con «Tarjeta»' : 'no esperaba hoja'}, salió ${h ? F.length + ' filas' : 'ninguna'}`);
    if (h) { conHoja++; try { await marcar(pg, F.map(() => 'Tarjeta').slice(0, 1)); } catch (e) {} await guardar(pg, 'es'); }
    let v = await hoyTexto(pg); const late = TX.es.late(diaEsteMes(due, hoy), 10);
    if (v.includes(late)) { tocabaMarcado++; malMarc.push(`${dia}/${due}`); }
    // sin marcar (solo donde la hoja tiene que salir; en las otras, lo de arriba ya es «sin marcar»)
    if (espera) {
      const r2 = await hastaLaHoja(pg, estadoNuevo(), reloj, [D]);
      if (r2.h) await guardar(pg, 'es');
      v = await hoyTexto(pg); const s = await leerS(pg);
      if (v.includes(late) && s.payments.length === 0) tocabaSin++; else malSin.push(`${dia}/${due}`);
    }
  }
  const nEsp = DIAS.reduce((a, dia) => a + DUES.filter(due => due < dia).length, 0);
  ver(C, 'ref', `la referencia de Revisión pone la hoja justo cuando el día de la deuda ya pasó (${nEsp} de ${nComb})`, refBien === nComb, `${nComb} de ${nComb}`, `${refBien} de ${nComb}` + (malRef.length ? ' · ' + malRef.slice(0, 6).join(' | ') : ''));
  ver(C, 'K123', `la hoja lista justo las deudas del punto 1 (${nEsp} con hoja, ${nComb - nEsp} sin hoja)`, hojaBien === nComb, `${nComb} de ${nComb}`, `${hojaBien} de ${nComb}` + (malHoja.length ? ' · ' + malHoja.slice(0, 6).join(' | ') : ''));
  ver(C, 'K123', 'con todo marcado, Hoy no pide «Tocaba pagar» por la tarjeta en ninguna combinación', tocabaMarcado === 0, `0 de ${nComb}`, `${tocabaMarcado} de ${nComb}` + (malMarc.length ? ' · día/día de la deuda: ' + malMarc.slice(0, 30).join(' ') : ''));
  ver(C, 'control', 'sin marcar, Hoy pide «Tocaba pagar» en las de hoy (el día de la deuda ya pasó)', tocabaSin === nEsp, `${nEsp} de ${nEsp}${RAPIDO || parte ? '' : ' (Revisión: 25 de 56)'}`, `${tocabaSin} de ${nEsp}` + (malSin.length ? ' · ' + malSin.join(' ') : ''));
  info(C, `salió la hoja en ${conHoja} de ${nComb} combinaciones (marcadas)` + (conHoja ? `; lo más que tardó en salir: ${msMax} ms desde el toque (la prueba espera 3500 ms)` : '; se esperó 3500 ms en cada una'));
  await erroresConsola(C, pg);
  await pg.context().close();
}

// =====================================================================================================================
// Caso 3 · el punto 1, una condición por vez
// =====================================================================================================================
async function caso3(br) {
  const C = '3', hoy = RELOJ.slice(0, 10), pg = await nuevaPagina(br);
  const card = (name, due, extra = {}) => ({ name, type: 'card', balance: 300000, apr: 36, min: 15000, due, ...extra });
  // 3a · saldo ₡0 (el paso 1 no deja escribir ₡0 en una deuda nueva: se pone en el borrador por código antes de «Empezar mi plan»)
  {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [card('Saldo cero', 5)], { antesDeEmpezar: async () => { await pg.evaluate(() => { wiz.debts[0].balance = 0; }); } });
    ver(C, 'guarda', '3a · una deuda nueva en ₡0 con el día pasado: no sale la hoja', !h, 'sin hoja', h ? h.texto.slice(0, 120) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  // 3b · un pago regular ya anotado este mes (llega por código, como de otro teléfono, con Armá tu plan abierto)
  for (const [extra] of [[false], [true]]) {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [card('Con pago', 5), card('Otra futura', 25)], {
      antesDeEmpezar: async (g) => { await pg.evaluate(([id, ex]) => { S.payments.push({ id: 'k123pp', debt: id, date: '2026-11-03', total: 15000, interest: 9000, ins: 0, ...(ex ? { extra: true } : {}) }); save(true); }, [g[0].id, extra]); } });
    const F = h ? await filas(pg) : [];
    if (extra) ver(C, 'K123', '3b · con un pago «extra» este mes la deuda sí sale (el extra no cuenta)', !!h && F.length === 1 && F[0].texto.includes('Con pago'), '1 fila «Con pago»', h ? F.map(f => f.texto) : 'sin hoja');
    else ver(C, 'guarda', '3b · con un pago regular anotado este mes no sale (y la otra es futura: no hay hoja)', !h, 'sin hoja', h ? F.map(f => f.texto) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  // 3c · la deuda que ya estaba en S.debts al abrir («Revisar mi plan paso a paso»)
  {
    const { h } = await hastaLaHoja(pg, conPlan(), RELOJ, []);
    ver(C, 'guarda', '3c · «Revisar mi plan» sin deudas nuevas: la que ya estaba (día 5) no sale', !h, 'sin hoja', h ? h.texto.slice(0, 120) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  {
    const { h } = await hastaLaHoja(pg, conPlan(), RELOJ, [card('Nueva', 3)]);
    const F = h ? await filas(pg) : [];
    ver(C, 'K123', '3c · «Revisar mi plan» con una nueva del día 3: sale solo la nueva', !!h && F.length === 1 && F[0].texto.includes('Nueva') && !F.some(f => f.texto.includes('Vieja')), '1 fila «Nueva»', h ? F.map(f => f.texto) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  // 3d · «Faltan de anotar» (la de la bienvenida, día 15, ya pasado) no cuenta
  const faltan = () => { const S = JSON.parse(JSON.stringify(FALTAN)); Object.assign(S, { hours: 173, toured: true, tips: { today: 1, debts: 1, savings: 1, progress: 1 } }); delete S.startAt; return S; };
  {
    const { h } = await hastaLaHoja(pg, faltan(), RELOJ, [card('Nueva', 25)]);
    ver(C, 'guarda', '3d · con «Faltan de anotar» del día 15 y una nueva del 25: no sale la hoja', !h, 'sin hoja', h ? h.texto.slice(0, 160) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  {
    const { h } = await hastaLaHoja(pg, faltan(), RELOJ, [card('Nueva', 5)]);
    const F = h ? await filas(pg) : [];
    ver(C, 'K123', '3d · con «Faltan de anotar» y una nueva del 5: sale solo la nueva', !!h && F.length === 1 && F[0].texto.includes('Nueva') && !/Todas mis deudas|Faltan de anotar/.test(h.texto), '1 fila «Nueva», sin «Faltan de anotar»', h ? F.map(f => f.texto) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  // 3e · el día de hoy, uno futuro, y el 31 en un mes de 30 (dueThisMonth = 30 = hoy)
  for (const [reloj, due, nom] of [[RELOJ, 20, 'el día de hoy (20)'], [RELOJ, 25, 'un día futuro (25)'], ['2026-11-30T10:00:00-06:00', 31, 'el día 31, con el reloj en el 30 de noviembre (queda en 30 = hoy)']]) {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), reloj, [card('Tarjeta', due)]);
    ver(C, 'guarda', `3e · ${nom}: no sale la hoja`, !h, 'sin hoja', h ? h.texto.slice(0, 120) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  // 3f · la referencia dice lo mismo en estos casos (no toca la app)
  const rr = ref([
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 5), id: 'a', balance: 0 })] },
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 5), id: 'a' })], pagos: [{ debt: 'a', date: '2026-11-03', total: 1, interest: 0, ins: 0 }] },
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 5), id: 'a' })], pagos: [{ debt: 'a', date: '2026-11-03', total: 1, interest: 0, ins: 0, extra: true }] },
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 5), id: 'a' })], ids_al_abrir: ['a'] },
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 15), id: 'a', onb: true })] },
    { tipo: 'filas', hoy, deudas: [deudaRef({ ...card('a', 20), id: 'a' })] },
    { tipo: 'filas', hoy: '2026-11-30', deudas: [deudaRef({ ...card('a', 31), id: 'a' })] },
  ]);
  ver(C, 'ref', '3f · la referencia de Revisión dice lo mismo: 0, 0, 1, 0, 0, 0, 0 filas', rr.map(x => x.ok ? x.filas.length : 'e').join(',') === '0,0,1,0,0,0,0', '0,0,1,0,0,0,0', rr.map(x => x.ok ? x.filas.length : x.error).join(','));
  // 3g · dos nuevas: una del 5 (pasado) y una del 25: sale solo la del 5
  {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [card('Pasada', 5), card('Futura', 25)]);
    const F = h ? await filas(pg) : [];
    ver(C, 'K123', '3g · una del 5 y una del 25: sale solo la del 5', !!h && F.length === 1 && F[0].texto.includes('Pasada'), '1 fila «Pasada»', h ? F.map(f => f.texto) : 'sin hoja');
    if (h) await guardar(pg, 'es');
  }
  await erroresConsola(C, pg);
  await pg.context().close();
}

// =====================================================================================================================
// Caso 4 · la hoja: orden, esc(), focus_body_late debajo y en chico, «Guardar» abajo, sin campos, sin marcar, cerrar y atrás = ninguna
// (también con una casilla marcada), textos ES y EN (puntos 2, 3 y 7)
// =====================================================================================================================
async function caso4(br) {
  const C = '4';
  const HTML = '<img src=x onerror="window.k1=1">Banco';
  const DS = [{ name: 'Préstamo casa', type: 'loan', balance: 1500000, apr: 18, min: 60000, due: 12 }, { name: HTML, type: 'card', balance: 200000, apr: 36, min: 10000, due: 3 }, { name: 'Tarjeta azul', type: 'card', balance: 100000, apr: 36, min: 5000, due: 8 }];
  for (const lang of ['es', 'en']) {
    const pg = await nuevaPagina(br);
    const { h } = await hastaLaHoja(pg, estadoNuevo({ lang }), RELOJ, DS);
    const T = TX[lang];
    const N = [`4 ${lang} · el título dice exactamente q54_t`, `4 ${lang} · debajo, la frase q54_lead exacta`, `4 ${lang} · tres filas, en el orden de su día (3, 8, 12)`,
      `4 ${lang} · cada fila tiene el nombre tal cual y focus_body_late con la fecha de este mes`, `4 ${lang} · el nombre con HTML sale como texto (esc): sin <img>, sin script`,
      `4 ${lang} · las casillas empiezan sin marcar`, `4 ${lang} · el botón dice «${T.save}» (clave save)`,
      `4 ${lang} · en cada fila, focus_body_late va debajo del nombre y en letra más chica (punto 2: «debajo, en chico»)`, `4 ${lang} · «${T.save}» va abajo, después de la última fila (punto 2: «Abajo va save»)`,
      `4 ${lang} · no se pregunta el monto: la hoja no tiene campos para escribir (punto 3)`];
    if (!h) sinHoja(C, N);
    else {
      ver(C, 'K123', N[0], h.titulo === T.t, T.t, h.titulo);
      const lead = await pg.evaluate(L => { const c = document.querySelector('[data-k123p=hoja]'), norm = s => String(s || '').replace(/’/g, "'").replace(/\s+/g, ' ').trim(); const e = [...c.querySelectorAll('*')].find(x => norm(x.textContent) === L); if (!e) return null; const t = c.querySelector('[data-k123p=titulo]'); return { abajo: !!(t.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_FOLLOWING) && e.getBoundingClientRect().top >= t.getBoundingClientRect().bottom - 1, txt: norm(e.textContent) }; }, T.lead);
      ver(C, 'K123', N[1], !!lead && lead.abajo, T.lead, lead || h.texto.slice(0, 200));
      const F = await filas(pg);
      const orden = F.map(f => f.texto.includes(HTML) ? 3 : f.texto.includes('Tarjeta azul') ? 8 : f.texto.includes('Préstamo casa') ? 12 : '?');
      ver(C, 'K123', N[2], orden.join(',') === '3,8,12', '3,8,12', orden.join(',') + ' · ' + corto(F.map(f => f.texto)));
      const nombres = { 3: HTML, 8: 'Tarjeta azul', 12: 'Préstamo casa' };
      const bienF = F.length === 3 && F.every((f, i) => f.texto.includes(nombres[[3, 8, 12][i]]) && f.texto.includes(T.late([3, 8, 12][i], 10)));
      ver(C, 'K123', N[3], bienF, [3, 8, 12].map(d => nombres[d] + ' · ' + T.late(d, 10)), F.map(f => f.texto));
      const xss = await pg.evaluate(() => ({ img: !!document.querySelector('[data-k123p=hoja] img[src="x"]'), k1: typeof window.k1 !== 'undefined' }));
      ver(C, 'K123', N[4], !xss.img && !xss.k1 && !pg._dialogs.length && F.some(f => f.texto.includes(HTML)), 'el texto «' + HTML + '», sin img ni k1', { ...xss, dialogos: pg._dialogs });
      ver(C, 'K123', N[5], F.length > 0 && F.every(f => f.marcada === false), 'todas sin marcar', F.map(f => f.marcada));
      const nb = await botonGuardar(pg, lang).count();
      ver(C, 'K123', N[6], nb === 1, `un botón «${T.save}»`, nb);
      // «debajo, en chico»: el renglón de la fecha empieza donde termina el del nombre o más abajo, con letra de menos px (por el texto, no por la caja)
      const geo = await pg.evaluate(({ nombres, lates, save }) => {
        const c = document.querySelector('[data-k123p=hoja]'), CB = 'input[type=checkbox],[role=checkbox]', norm = s => String(s || '').replace(/\s+/g, ' ').trim();
        const caja = (raiz, txt) => { const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (norm(n.nodeValue).includes(txt)) { const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); return { top: q.top, bottom: q.bottom, px: parseFloat(getComputedStyle(n.parentElement).fontSize) }; } return null; };
        const out = [], cajas = [];
        for (const cb of c.querySelectorAll(CB)) {
          let r = cb; while (r.parentElement && r.parentElement !== c && r.parentElement.querySelectorAll(CB).length === 1) r = r.parentElement;
          cajas.push(r.getBoundingClientRect().bottom);
          const t = norm(r.textContent), nm = nombres.find(x => t.includes(x)), lt = lates.find(x => t.includes(x));
          const a = nm ? caja(r, nm) : null, b = lt ? caja(r, lt) : null;
          out.push(!a || !b ? { falta: !a ? 'nombre' : 'fecha' } : { debajo: b.top >= a.bottom - 1, chico: b.px < a.px, px: [a.px, b.px] });
        }
        const btn = [...c.querySelectorAll('button,[role=button]')].find(e => norm(e.textContent) === save);
        const campos = [...c.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=hidden]),select,textarea,[contenteditable=""],[contenteditable=true]')].filter(e => e.checkVisibility()).map(e => e.outerHTML.slice(0, 80));
        return { filas: out, abajo: btn ? btn.getBoundingClientRect().top >= Math.max(...cajas) - 1 : null, campos };
      }, { nombres: Object.values(nombres), lates: [3, 8, 12].map(d => T.late(d, 10)), save: T.save });
      ver(C, 'K123', N[7], geo.filas.length === 3 && geo.filas.every(f => f.debajo && f.chico), 'las 3: debajo y más chica', geo.filas);
      ver(C, 'K123', N[8], geo.abajo === true, `«${T.save}» debajo de la última fila`, geo.abajo);
      ver(C, 'K123', N[9], !geo.campos.length, 'ningún campo para escribir', geo.campos);
    }
    // cerrar tocando afuera = ninguna, aunque haya una casilla marcada; el plan queda guardado y no vuelve al recargar
    const N2 = [`4 ${lang} · cerrar la hoja tocando afuera: la hoja se va`, `4 ${lang} · cerrar = ninguna, con «Tarjeta azul» marcada: 0 pagos, saldos como se escribieron, plan guardado`, `4 ${lang} · después de cerrar, recargar no vuelve a sacar la hoja ni Armá tu plan`];
    if (!h) sinHoja(C, N2);
    else {
      await marcar(pg, ['Tarjeta azul']);
      const como = await cerrarAfuera(pg); const h2 = await buscarHoja(pg, 400), s = await leerS(pg), G = await leerGuardado(pg), ab = await abiertoAlgo(pg);
      ver(C, 'K123', N2[0] + ' (' + como + ')', !h2, 'sin hoja', h2 ? 'sigue abierta' : 'cerrada');
      ver(C, 'K123', N2[1], s.payments.length === 0 && s.debts.every(d => DS.some(x => x.name === d.name && x.balance === d.balance)) && planGuardado(G, DS.map(x => x.name)) && !ab.wiz, '0 pagos, saldos de lo escrito, planDone', { pagos: s.payments.length, saldos: s.debts.map(d => d.balance), planDone: G && G.planDone, wiz: ab.wiz });
      await pg.reload(); await esperarApp(pg); const h3 = await buscarHoja(pg, 1500), ab3 = await abiertoAlgo(pg);
      ver(C, 'K123', N2[2], !h3 && !ab3.wiz, 'sin hoja y sin Armá tu plan', { hoja: !!h3, wiz: ab3.wiz });
    }
    // atrás = ninguna, también con la casilla marcada
    const r = await hastaLaHoja(pg, estadoNuevo({ lang }), RELOJ, [DS[1]]);
    const N3 = [`4 ${lang} · atrás (el del navegador) cierra la hoja y sigue en la app`, `4 ${lang} · atrás = ninguna, con la casilla marcada: 0 pagos y el plan guardado, sin volver a Armá tu plan`];
    if (!r.h) sinHoja(C, N3);
    else {
      await tocarCasilla(pg, 0);
      await pg.goBack({ timeout: 5000 }).catch(() => {});
      const sigue = await pg.evaluate(() => window.__k123pMarca === 1).catch(() => false);
      if (sigue) { await pg.waitForFunction(SIN_HOJA, TITULOS, { timeout: 4000 }).catch(() => {}); await quieto(pg, 600, 4000); }
      const h2 = sigue ? await buscarHoja(pg, 400) : null, ab = sigue ? await abiertoAlgo(pg) : null;
      ver(C, 'K123', N3[0], sigue && !h2, 'misma página, sin la hoja', { misma: sigue, url: urlCorta(pg.url()), hoja: !!h2 });
      if (!sigue) { await pg.goto('file://' + pg._app); await esperarApp(pg); }
      const s = await leerS(pg), G = await leerGuardado(pg);
      ver(C, 'K123', N3[1], s.payments.length === 0 && planGuardado(G, [DS[1].name]) && !(ab && ab.wiz), '0 pagos, planDone, sin Armá tu plan', { pagos: s.payments.length, planDone: G && G.planDone, wiz: ab && ab.wiz });
    }
    await erroresConsola(C, pg, lang);
    await pg.context().close();
  }
}

// =====================================================================================================================
// Caso 5 · lo que guarda cada tipo (punto 3 y punto 9: cuotas, préstamo con póliza, P2, P3, P15/P16, «No la sé», P17, dólares), contra la referencia
// =====================================================================================================================
async function caso5(br) {
  const C = '5', hoy = RELOJ.slice(0, 10);
  const CR = [
    { name: 'Celular cuotas', type: 'cuotas', min: '33333.33', left: 12, due: 3, por: 'compra a cuotas con céntimos: total = la cuota, interest 0' },
    { name: 'Préstamo póliza', type: 'loan', balance: 2000000, apr: 18, min: 75000, ins: 5000, due: 8, por: 'préstamo: total = d.min con la póliza adentro, ins = póliza' },
    { name: 'Tarjeta P2', type: 'card', balance: 1000000, apr: 36, min: 20000, due: 10, por: 'P2: la cuota no cubre el interés: interest = total − ins' },
    { name: 'Préstamo P17', type: 'loan', balance: 3000000, apr: 24, min: 50000, ins: '10517.33', due: 14, por: 'P2 + P17 en préstamo: interest = total − ins con céntimos' },
    { name: 'Tarjeta P3', type: 'card', balance: 10000, apr: 36, min: 46000, due: 12, por: 'P3: B menor que el mínimo: total = d.min (₡46,000; S0 ₡54,369)' },
    { name: 'Tarjeta P15', type: 'card', balance: 500000, apr: 24, min: '46000.40', due: 15, por: 'P15: mínimo con céntimos, B mayor: ₡46,001' },
    { name: 'Tarjeta P16', type: 'card', balance: 20000, apr: 24, min: '46000.40', due: 16, por: 'P16: mínimo con céntimos, B menor: ₡46,001' },
    { name: 'Tarjeta sin tasa', type: 'card', balance: 300000, unk: true, min: 15000, due: 2, por: '«No la sé»: la tasa guardada (36.48)' },
  ];
  const USD = [
    { name: 'Card USD', type: 'card', balance: 2000, apr: 24, min: '73.52', due: 5, por: 'dólares, mínimo con céntimos: $74; interest al céntimo' },
    { name: 'Loan USD', type: 'loan', balance: 5000, apr: 12, min: 150, ins: '12.35', due: 7, por: 'dólares, préstamo con póliza con céntimos' },
    { name: 'Cuotas USD', type: 'cuotas', min: '45.50', left: 10, due: 9, por: 'dólares, compra a cuotas' },
  ];
  for (const [cur, DS] of [['₡', CR], ['$', USD]]) {
    const pg = await nuevaPagina(br);
    const { g, h } = await hastaLaHoja(pg, estadoNuevo({ cur }), RELOJ, DS);
    // «No la sé»: que la tasa guardada sea 36.48 (el tope de colones hasta el 31 dic 2026), no solo que lo diga el rótulo
    DS.forEach((d0, i) => { if (d0.unk) ver(C, 'control', `5 ${cur} · ${d0.name}: el paso 1 guardó «No la sé» con d.apr = 36.48 y aprUnknown`, !!g[i] && g[i].apr === 36.48 && g[i].aprUnknown === true, { apr: 36.48, aprUnknown: true }, g[i] ? { apr: g[i].apr, aprUnknown: g[i].aprUnknown } : 'sin la deuda'); });
    // la referencia contra la cuenta de esta prueba, con las deudas como las guardó el paso 1 (no toca la app)
    const RF = ref(g.map(d => ({ tipo: 'pago', hoy, moneda: cur, deuda: deudaRef(d) })));
    DS.forEach((d0, i) => { const mio = pagoEsperado(g[i], hoy, cur); ver(C, 'ref', `5 ${cur} · ${d0.name}: la cuenta de esta prueba y la referencia dicen lo mismo`, RF[i].ok && mismoPago(RF[i].pago, mio), resumen(mio), RF[i].ok ? RF[i].pago : RF[i].error); });
    const N = DS.map(d => `5 ${cur} · ${d.name}: ${d.por} (igual a la referencia)`);
    if (!h) { sinHoja(C, N.concat([`5 ${cur} · los saldos no cambian`, `5 ${cur} · un pago por casilla y ninguno más`])); await pg.context().close(); continue; }
    const F = await filas(pg);
    await marcar(pg, DS.map(d => d.name)); await guardar(pg, 'es');
    const s = await leerS(pg), A = pagosAntes(s);
    DS.forEach((d0, i) => {
      const d = s.debts.find(x => x.name === d0.name) || g[i], app = A.find(p => p.debt === d.id), rf = RF[i];
      ver(C, 'K123', N[i], !!app && rf.ok && mismoPago(resumen(app), rf.pago) && !app.extra, rf.ok ? rf.pago : rf.error, resumen(app) || 'sin pago');
    });
    ver(C, 'K123', `5 ${cur} · los saldos no cambian`, g.every(d => { const x = s.debts.find(y => y.id === d.id); return x && cerca(x.balance, d.balance); }), g.map(d => d.balance), s.debts.map(d => d.balance));
    ver(C, 'K123', `5 ${cur} · un pago por casilla y ninguno más`, A.length === DS.length && s.payments.length === DS.length, DS.length, { antes: A.length, pagos: s.payments.length, filas: F.length });
    await erroresConsola(C, pg, cur);
    await pg.context().close();
  }
}

// =====================================================================================================================
// Caso 6 · lo de más (punto 4: la que recibe lo de más queda a medias y pide solo lo que falta; 6l S, pago a medias)
// =====================================================================================================================
async function caso6(br) {
  const C = '6', pg = await nuevaPagina(br);
  // 6a · una tarjeta, lo de más ₡30,000: el plan del mes es ₡76,000; con el pago antes de ₡46,000 falta ₡30,000
  {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [{ name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 }], { mas: 30000 });
    const N = ['6a · el pago antes es el mínimo (₡46,000), no el plan del mes (₡76,000)', '6a · Hoy pide solo lo que falta: ₡30,000 por «Tarjeta»', '6a · la fila de Deudas queda a medias: sigue «toca pagar el 5» (6bz.2)', '6a · el saldo sigue en ₡440,000'];
    if (!h) sinHoja(C, N);
    else {
      await marcar(pg, ['Tarjeta']); await guardar(pg, 'es');
      const s = await leerS(pg), A = pagosAntes(s), f = await focoHoy(pg), fd = await filasDeudas(pg, 'Tarjeta');
      ver(C, 'K123', N[0], A.length === 1 && A[0].total === 46000, 46000, A.map(p => p.total));
      ver(C, 'K123', N[1], f.includes('₡30,000') && f.includes('Tarjeta') && !f.includes('₡76,000'), '₡30,000 · Tarjeta', f);
      ver(C, 'K123', N[2], fd.length > 0 && fd.every(x => x.includes(TX.es.due(5)) && !x.includes(TX.es.paid(5))), 'toca pagar el 5', fd);
      ver(C, 'K123', N[3], s.debts[0]?.balance === 440000, 440000, s.debts[0]?.balance);
    }
  }
  // 6b · dos tarjetas, bola de nieve: lo de más (₡20,000) va a la más pequeña («Otra», día 3); las dos marcadas
  {
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, [{ name: 'Grande', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 }, { name: 'Otra', type: 'card', balance: 200000, apr: 36, min: 10000, due: 3 }], { mas: 20000 });
    const N = ['6b · la que no recibe lo de más («Grande») queda pagada: «pagado el 5»', '6b · la que recibe lo de más («Otra») queda a medias: Hoy pide ₡20,000 por ella', '6b · dos pagos antes: ₡46,000 y ₡10,000'];
    if (!h) sinHoja(C, N);
    else {
      await marcar(pg, ['Grande', 'Otra']); await guardar(pg, 'es');
      const s = await leerS(pg), A = pagosAntes(s), fd = await filasDeudas(pg, 'Grande'), f = await focoHoy(pg);
      ver(C, 'K123', N[0], fd.length > 0 && fd.every(x => x.includes(TX.es.paid(5))), 'pagado el 5', fd);
      ver(C, 'K123', N[1], f.includes('₡20,000') && f.includes('Otra'), '₡20,000 · Otra', f);
      const tot = A.map(p => p.total).sort((a, b) => a - b);
      ver(C, 'K123', N[2], tot.join(',') === '10000,46000', '10000,46000', tot.join(','));
    }
  }
  await erroresConsola(C, pg);
  await pg.context().close();
}

// =====================================================================================================================
// Caso 7 · punto 5: sin logros ni aviso de las horas; Deshacer no sube el saldo; historial, CSV y horas como un pago más (P12)
// =====================================================================================================================
async function caso7(br) {
  const C = '7';
  // 7a · por la hoja, en diciembre: una tarjeta del 3 (daría s_early, s_dec, pay1, ontime1) y un préstamo grande (daría h8)
  {
    const reloj = '2026-12-20T10:00:00-06:00';
    const DS = [{ name: 'Tarjeta tres', type: 'card', balance: 300000, apr: 36, min: 15000, due: 3 }, { name: 'Carro', type: 'loan', balance: 9200000, apr: 11.5, min: 215000, ins: 18000, due: 10 }];
    const pg = await nuevaPagina(br);
    // sin marcar (lo que se compara)
    const r0 = await hastaLaHoja(pg, estadoNuevo(), reloj, DS);
    if (r0.h) await guardar(pg, 'es');
    await quieto(pg, 1500, 8000); await irA(pg, 'progress'); await irA(pg, 'today'); await quieto(pg, 1200, 6000);
    const L0 = await logros(pg), T0 = (await toasts(pg)).filter(x => TX.es.achNew.test(x));
    // marcando las dos
    const r1 = await hastaLaHoja(pg, estadoNuevo(), reloj, DS);
    const N = ['7a · después de Guardar no sale el aviso de las horas («Pago anotado…»)', '7a · después de Guardar no sale ningún «Logro nuevo» que no salga sin marcar', '7a · lo ganado (S.earned) es igual que sin marcar', '7a · ningún logro de la app queda cumplido por los pagos antes (achievements, uno por uno)', '7a · al recargar, los 2 pagos siguen y los logros son los mismos que sin marcar'];
    if (!r1.h) sinHoja(C, N);
    else {
      await marcar(pg, DS.map(d => d.name)); await pg.evaluate(() => { window.__k123pToasts = []; }); await guardar(pg, 'es');
      await quieto(pg, 1500, 8000); await irA(pg, 'progress'); await irA(pg, 'today'); await quieto(pg, 1200, 6000);
      const s = await leerS(pg), L1 = await logros(pg), T = await toasts(pg);
      info(C, `7a · pagos antes: ${pagosAntes(s).length}; sin marcar ganó ${JSON.stringify(L0.ok)}; marcando ${JSON.stringify(L1.ok)}`);
      ver(C, 'K123', N[0], pagosAntes(s).length === 2 && !T.some(x => TX.es.payToast.test(x)), 'ningún «Pago anotado…»', T);
      const T1 = T.filter(x => TX.es.achNew.test(x));
      ver(C, 'K123', N[1], pagosAntes(s).length === 2 && T1.every(x => T0.includes(x)), T0, T1);
      ver(C, 'K123', N[2], pagosAntes(s).length === 2 && JSON.stringify(L1.earned) === JSON.stringify(L0.earned), L0.earned, L1.earned);
      const dif = [...new Set([...L0.ok, ...L1.ok])].filter(id => L0.ok.includes(id) !== L1.ok.includes(id));
      ver(C, 'K123', N[3], pagosAntes(s).length === 2 && !dif.length, 'mismos logros que sin marcar', dif.length ? 'distintos: ' + dif.join(', ') : 'iguales');
      await pg.reload(); await esperarApp(pg); await quieto(pg, 1200, 6000); const L2 = await logros(pg), s2 = await leerS(pg);
      ver(C, 'K123', N[4], pagosAntes(s2).length === 2 && JSON.stringify(L2.ok) === JSON.stringify(L0.ok) && JSON.stringify(L2.earned) === JSON.stringify(L0.earned), { ...L0, antes: 2 }, { ...L2, antes: pagosAntes(s2).length, url: urlCorta(pg.url()) });
    }
    await erroresConsola(C, pg, '7a');
    await pg.context().close();
  }
  // 7b · después de un pago antes, un «Ya pagué» normal da los logros que da en la base. El «Ya pagué» de «Tarjeta B» se abre por código
  //      (shPay): es la hoja de siempre, no la parte nueva; sin marcar, Hoy muestra primero la de «Tarjeta A» y no hay un toque directo a la B.
  {
    const DS = [{ name: 'Tarjeta A', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 }, { name: 'Tarjeta B', type: 'card', balance: 200000, apr: 36, min: 10000, due: 25 }];
    const yaPague = async (pg, nombre) => {
      const s = await leerS(pg), d = s.debts.find(x => x.name === nombre), e0 = [...(s.earned || [])];
      await pg.evaluate(() => { window.__k123pToasts = []; });
      await pg.evaluate(id => shPay(id), d.id); await pg.locator('#sheet.open [data-action=pay-confirm]').first().waitFor({ timeout: 4000 }).catch(() => {});
      const campo = pg.locator('#sheet.open #pTotal');                                        // sin monto puesto: se escribe la cuota, como una persona
      if (await campo.count() && !(await campo.inputValue()).replace(/[^\d]/g, '')) { await campo.click(); await campo.fill(String(d.min)); }
      await pg.locator('#sheet [data-action=pay-confirm]').first().click(); await quieto(pg, 800, 5000);
      const pa = pg.locator('#sheet.open [data-action=pay-all]').filter({ visible: true }); if (await pa.count()) { await pa.first().click(); }
      await quieto(pg, 1500, 8000);
      const s2 = await leerS(pg); return { nuevos: (s2.earned || []).filter(x => !e0.includes(x)).sort(), toasts: await toasts(pg), saldo: s2.debts.find(x => x.name === nombre).balance };
    };
    const camino = async (app, marcarA) => {
      const pg = await nuevaPagina(br, { app }); const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, DS);
      if (h) { if (marcarA) await marcar(pg, ['Tarjeta A']); await guardar(pg, 'es'); }
      await quieto(pg, 1500, 8000); await irA(pg, 'today');
      const r = await yaPague(pg, 'Tarjeta B'); r.h = !!h; r.err = pg._err.slice(); await pg.context().close(); return r;
    };
    const base = await camino('BASE', false), sin = await camino(APP, false), con = await camino(APP, true);
    ver(C, 'guarda', '7b · sin marcar, el «Ya pagué» de «Tarjeta B» da lo mismo que en la base (sin K123)', JSON.stringify(sin.nuevos) === JSON.stringify(base.nuevos), base.nuevos, sin.nuevos);
    ver(C, 'control', '7b · la prueba ve los avisos: el «Ya pagué» normal saca «Pago anotado…» y el logro de su primer pago', sin.toasts.some(x => TX.es.payToast.test(x)) && sin.nuevos.includes('pay1'), '«Pago anotado…» y pay1', { toasts: sin.toasts, nuevos: sin.nuevos });
    const sinOnt = a => a.filter(x => !/^ontime/.test(x));
    ver(C, 'K123', '7b · con «Tarjeta A» marcada, el «Ya pagué» normal da los mismos logros (ontime aparte: ver LEEME)', con.h && JSON.stringify(sinOnt(con.nuevos)) === JSON.stringify(sinOnt(base.nuevos)) && con.nuevos.includes('pay1') && con.toasts.some(x => TX.es.payToast.test(x)), base.nuevos, con.h ? { nuevos: con.nuevos, toasts: con.toasts } : 'no salió la hoja');
    if (con.h) info(C, `7b · ontime: sin marcar ${JSON.stringify(base.nuevos.filter(x => /^ontime/.test(x)))}, marcando ${JSON.stringify(con.nuevos.filter(x => /^ontime/.test(x)))}`);
    ver(C, 'control', '7b · sin errores de consola', !base.err.length && !sin.err.length && !con.err.length, '[]', [...base.err, ...sin.err, ...con.err].slice(0, 3));
  }
  // 7c · el pago antes ya guardado (como queda después de Guardar o al restaurar): sin logros al abrir, Deshacer no sube el saldo,
  //      y en el historial, el CSV y las horas cuenta como un pago más (lo mismo que dibuja la base con los mismos datos)
  {
    const S = estadoNuevo(); Object.assign(S, { planDone: true, startAt: '2026-11-20', earned: ['plan'], budget: 46000,
      debts: [{ id: 'd1', onb: false, name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, aprUnknown: false, min: 46000, due: 5, ins: 0, b0: 440000, color: 0 }],
      payments: [{ id: 'pa1', debt: 'd1', date: '2026-11-05', total: 46000, interest: 14155, ins: 0, antes: 1 }] });
    const mirar = async (app) => {
      const pg = await nuevaPagina(br, { app }); await cargar(pg, S, RELOJ); await quieto(pg, 1500, 8000);
      await irA(pg, 'progress'); await irA(pg, 'today'); await quieto(pg, 1200, 6000);
      const L = await logros(pg), T = await toasts(pg), hoy = await vista(pg), csv = await pg.evaluate(() => csv());
      await irA(pg, 'progress');
      const hb = pg.locator('#view').getByRole('button', { name: new RegExp(TX.es.hist) }).filter({ visible: true });
      let hist = null; if (await hb.count()) { await hb.first().click(); await pg.locator('#sheet.open').waitFor({ timeout: 4000 }).catch(() => {}); await quieto(pg, 500, 3000); hist = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? s.innerText.replace(/\s+/g, ' ').trim() : null; }); }
      // Deshacer el último pago, por los toques
      let des = null;
      const ub = pg.locator('#sheet.open [data-action=undo-pay]').filter({ visible: true });
      if (await ub.count()) { await ub.first().click(); const y = pg.locator('#confirm.open #confirmYes'); await y.waitFor({ timeout: 3000 }).catch(() => {}); if (await y.count()) { await y.click(); await quieto(pg, 800, 5000); } const s2 = await leerS(pg); des = { saldo: s2.debts[0].balance, pagos: s2.payments.length, earned: s2.earned }; }
      const r = { L, T, hoy, csv, hist, des, err: pg._err.slice() }; await pg.context().close(); return r;
    };
    const a = await mirar(APP), b = await mirar('BASE');
    ver(C, 'K123', '7c · con el pago antes guardado, al abrir no gana logros (solo «plan»)', JSON.stringify(a.L.ok) === '["plan"]' && JSON.stringify(a.L.earned) === '["plan"]', ['plan'], { ok: a.L.ok, earned: a.L.earned });
    ver(C, 'K123', '7c · y no sale «Logro nuevo»', !a.T.some(x => TX.es.achNew.test(x)), 'ningún «Logro nuevo»', a.T);
    ver(C, 'K123', '7c · «Deshacer el último pago» (Progreso › Historial › Sí): el saldo no sube y el pago se va', !!a.des && a.des.saldo === 440000 && a.des.pagos === 0, 'saldo ₡440,000 y 0 pagos (base: ₡471,845)', a.des || 'no se pudo deshacer');
    if (b.des) info(C, `7c · en la app de BASE, Deshacer deja el saldo en ₡${b.des.saldo.toLocaleString('en-US')}`);
    const hd = s => (s.match(TX.es.hDown) || [null])[0];
    ver(C, 'guarda', '7c · las horas cuentan su capital (P12): Hoy dice «… h menos desde que empezaste», igual que la base con los mismos datos', !!hd(a.hoy) && hd(a.hoy) === hd(b.hoy), hd(b.hoy), hd(a.hoy));
    ver(C, 'guarda', '7c · el historial lo muestra como un pago más (igual que la base)', !!a.hist && a.hist === b.hist, b.hist, a.hist);
    ver(C, 'guarda', '7c · el CSV lo trae como un pago más (igual que la base)', a.csv === b.csv && /2026-11-05|05\/11\/2026|Nov/.test(a.csv), b.csv.split('\n').slice(0, 3).join(' / '), a.csv.split('\n').slice(0, 3).join(' / '));
    ver(C, 'control', '7c · sin errores de consola', !a.err.length && !b.err.length, '[]', [...a.err, ...b.err].slice(0, 3));
  }
}

// =====================================================================================================================
// Caso 8 · el respaldo y el archivo (okShared, okFile; punto 5 y P1): aceptan antes: 1 con la fecha de P1, rechazan otro mes, hoy o futuro,
// y un antes que no es el número 1 (la lectura 11 de la referencia, que el punto 9 deja en pie)
// =====================================================================================================================
async function caso8(br) {
  const C = '8', hoy = RELOJ.slice(0, 10);
  const base = (startAt, pagos) => { const S = estadoNuevo(); Object.assign(S, { planDone: true, earned: ['plan'], budget: 46000,
    debts: [{ id: 'd1', onb: false, name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, aprUnknown: false, min: 46000, due: 5, ins: 0, b0: 440000, color: 0 }], payments: pagos });
    if (startAt) S.startAt = startAt; else delete S.startAt; return S; };
  const pa = (date, extra = {}) => ({ id: 'pa', debt: 'd1', date, total: 46000, interest: 14155, ins: 0, antes: 1, ...extra });
  const V = [
    ['V1 antes del 5 nov, startAt 20 nov (antes de S.startAt, mismo mes)', base('2026-11-20', [pa('2026-11-05')]), true],
    ['V2 antes del 5 nov, startAt 2 nov', base('2026-11-02', [pa('2026-11-05')]), true],
    ['V3 antes del 5 oct, startAt 15 oct (respaldo de un plan de octubre, abierto en noviembre)', base('2026-10-15', [pa('2026-10-05')]), true],
    ['V4 antes del 9 nov con la deuda del 5 (P10: no se exige el día)', base('2026-11-20', [pa('2026-11-09')]), true],
    ['V5 sin startAt, un pago regular del 10 set y uno antes del 5 oct', base(null, [{ id: 'r1', debt: 'd1', date: '2026-09-10', total: 46000, interest: 13000, ins: 0 }, pa('2026-10-05')]), true],
    ['V6 antes del 5 oct con startAt 20 nov (mes anterior al del inicio)', base('2026-11-20', [pa('2026-10-05')]), false],
    ['V7 antes con fecha de hoy (20 nov)', base('2026-11-20', [pa('2026-11-20')]), false],
    ['V8 antes con fecha futura (25 nov)', base('2026-11-20', [pa('2026-11-25')]), false],
    ['V9 antes: true (no el número 1)', base('2026-11-20', [pa('2026-11-05', { antes: true })]), false],
    ['V10 antes: "1" (texto)', base('2026-11-20', [pa('2026-11-05', { antes: '1' })]), false],
    ['V11 antes: 2', base('2026-11-20', [pa('2026-11-05', { antes: 2 })]), false],
    ['V12 antes: 1 con extra', base('2026-11-20', [pa('2026-11-05', { extra: true })]), false],
  ];
  // la referencia, pago por pago
  const RF = ref(V.map(([, S]) => ({ tipo: 'acepta', hoy, pago: S.payments.find(p => p.id === 'pa'), start_at: S.startAt || null, pagos: S.payments })));
  // el veredicto en tres: «acepta» (la función da verdadero y el pago sigue con antes === 1), «rechaza» (la función da falso, o el pago ya
  // no está en ninguna forma) u «otro» (el pago se queda sin la marca o con otra: después Deshacer subiría el saldo)
  const veredicto = async (pg, S) => pg.evaluate(S0 => {
    const c = () => JSON.parse(JSON.stringify(S0));
    const juzga = (ok, o) => { const p = ((o && o.payments) || []).find(x => x && x.id === 'pa'); return !ok || !p ? 'rechaza' : p.antes === 1 ? 'acepta' : 'otro'; };
    const o1 = c(), sh = okShared(cleanPays(cleanPro(o1)));
    const o2 = c(), fi = okFile(o2);
    return { shared: juzga(sh, o1), file: juzga(fi, o2) };
  }, S);
  const pg = await nuevaPagina(br), pgB = await nuevaPagina(br, { app: 'BASE' });
  await cargar(pg, base('2026-11-20', []), RELOJ); await cargar(pgB, base('2026-11-20', []), RELOJ);
  for (let i = 0; i < V.length; i++) {
    const [nom, S, quiere] = V[i], v = await veredicto(pg, S), rf = RF[i], q = quiere ? 'acepta' : 'rechaza';
    ver(C, quiere ? 'guarda' : 'K123', `8 · ${nom}: ${quiere ? 'se acepta, con antes: 1 (la base también lo acepta)' : 'se rechaza: la función da falso o el pago no queda'}`,
      v.shared === q && v.file === q && rf.ok && rf.acepta === quiere, { okShared: q, okFile: q, referencia: quiere }, { okShared: v.shared, okFile: v.file, referencia: rf.ok ? rf.acepta + ' (' + rf.motivo + ')' : rf.error });
  }
  // P2, última frase: okShared y okFile tratan el interest de un pago antes igual que el de cualquier pago regular → el mismo veredicto
  // que la base da al mismo pago sin la marca (la referencia no juzga el interest)
  const deB = async (S) => pgB.evaluate(S0 => { const o1 = JSON.parse(JSON.stringify(S0)), o2 = JSON.parse(JSON.stringify(S0)); const sh = !!okShared(cleanPays(cleanPro(o1))) && o1.payments.some(p => p.id === 'pa'); const fi = !!okFile(o2) && o2.payments.some(p => p.id === 'pa'); return { sh, fi }; }, S);
  const deA = async (S) => pg.evaluate(S0 => { const o1 = JSON.parse(JSON.stringify(S0)), o2 = JSON.parse(JSON.stringify(S0)); const sh = !!okShared(cleanPays(cleanPro(o1))) && o1.payments.some(p => p.id === 'pa'); const fi = !!okFile(o2) && o2.payments.some(p => p.id === 'pa'); return { sh, fi }; }, S);
  const sinMarca = s => { const o = JSON.parse(JSON.stringify(s)); o.payments.forEach(p => { delete p.antes; }); return o; };
  {
    const S = base('2026-11-20', [pa('2026-11-05', { interest: 50000 })]);   // interest > total − ins
    const a = await deA(S), b = await deB(sinMarca(S));
    ver(C, 'guarda', '8 · V13 antes del 5 nov con interest ₡50,000 > total − ins: el mismo veredicto que la base da al mismo pago sin antes (P2)', a.sh === b.sh && a.fi === b.fi, b, a);
  }
  // controles de 6bu.18: un pago que no es antes se juzga como hoy (igual que la app sin K123)
  const CT = [
    ['C1 un pago regular del 5 oct con startAt 20 nov', base('2026-11-20', [{ id: 'pa', debt: 'd1', date: '2026-10-05', total: 46000, interest: 14155, ins: 0 }])],
    ['C2 un pago regular de hoy', base('2026-11-20', [{ id: 'pa', debt: 'd1', date: '2026-11-20', total: 46000, interest: 14155, ins: 0 }])],
    ['C3 un pago regular del 15 ago sin startAt', base(null, [{ id: 'pa', debt: 'd1', date: '2026-08-15', total: 46000, interest: 14155, ins: 0 }])],
  ];
  for (const [nom, S] of CT) {
    const a = await deA(S), b = await deB(S);
    ver(C, 'guarda', `8 · ${nom}: el mismo veredicto que la app sin K123 (6bu.18 sigue igual para lo que no es antes)`, a.sh === b.sh && a.fi === b.fi, b, a);
  }
  // restaurar un archivo con setInputFiles sobre #restoreFile (el selector de archivos del sistema no se puede tocar; lo demás es la app)
  const restaurar = async (S) => {
    await cargar(pg, base('2026-11-20', []), RELOJ); await pg.evaluate(() => { window.__k123pToasts = []; });
    await pg.setInputFiles('#restoreFile', { name: 'respaldo.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(S)) });
    const y = pg.locator('#confirm.open #confirmYes'); await y.waitFor({ timeout: 2500 }).catch(() => {});
    const pregunto = await y.count() > 0; if (pregunto) { await y.click(); }
    await quieto(pg, 800, 5000);
    const s = await leerS(pg); return { pregunto, antes: pagosAntes(s).map(resumen), pagos: (s.payments || []).map(resumen), saldo: s.debts.length ? s.debts[0].balance : null, toasts: await toasts(pg) };
  };
  const r1 = await restaurar(V[0][1]);
  ver(C, 'guarda', '8 · restaurar un archivo con el pago antes del 5 nov: entra con antes: 1 y el saldo sigue en ₡440,000 (la base también)', r1.pregunto && r1.antes.length === 1 && r1.antes[0].date === '2026-11-05' && r1.saldo === 440000, '1 pago antes, ₡440,000', r1);
  const r2 = await restaurar(V[5][1]);
  ver(C, 'K123', '8 · restaurar un archivo con un pago antes de octubre (startAt 20 nov): no entra, ni como pago antes ni como pago normal', !r2.pagos.some(p => p.date === '2026-10-05'), 'ningún pago del 5 oct', r2);
  await erroresConsola(C, pg); await pg.context().close(); await pgB.context().close();
}

// =====================================================================================================================
// Caso 9 · 6v8.19 en el «Guardar» de la hoja nueva: doble clic, dos clics y dos toques a 50 y 100 ms, con y sin reducir movimiento
// =====================================================================================================================
async function caso9(br) {
  const C = '9';
  const DS = [{ name: 'Tarjeta uno', type: 'card', balance: 300000, apr: 36, min: 15000, due: 3 }, { name: 'Tarjeta dos', type: 'card', balance: 200000, apr: 36, min: 10000, due: 8 }];
  const FIN = () => { const N = {}; S.debts.forEach(d => { N[d.id] = d.name; });
    const s = JSON.parse(JSON.stringify(S)); s.debts.forEach(d => { d.id = N[d.id] || d.id; }); s.payments.forEach(p => { delete p.id; if (N[p.debt]) p.debt = N[p.debt]; if (p.to && N[p.to]) p.to = N[p.to]; });
    const ord = o => Array.isArray(o) ? o.map(ord) : o && typeof o === 'object' ? Object.keys(o).sort().reduce((a, k) => { a[k] = ord(o[k]); return a; }, {}) : o;
    s.payments.sort((a, b) => (a.debt + a.date).localeCompare(b.debt + b.date));
    return { S: JSON.stringify(ord(s)), antes: S.payments.filter(p => p.antes === 1).length, pagos: S.payments.length, tab, wiz: !!wiz, hoja: !!document.querySelector('#sheet.open'), sheetH: (document.querySelector('#sheet.open h3') || {}).textContent || '', confirm: !!document.querySelector('#confirm.open'), toques: window.__k123pToques.slice() }; };
  for (const motion of ['reduce', 'no-preference']) {
    const pg = await nuevaPagina(br, { touch: true, motion });
    const runs = {};
    for (const modo of ['uno', 'dblclick', 'clic2-50', 'clic2-100', 'toque2-50', 'toque2-100']) {
      const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, DS);
      if (!h) { runs[modo] = null; continue; }
      await marcar(pg, DS.map(d => d.name)); await pg.evaluate(BUSCAR, TITULOS);
      const b = botonGuardar(pg, 'es'); await b.scrollIntoViewIfNeeded(); const bb = await b.boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
      await b.evaluate(e => e.setAttribute('data-k123p-blanco', 'guardar')).catch(() => {});   // H1: para saber si el 2.º toque cayó en «Guardar»
      await pg.evaluate(() => { window.__k123pToques = []; });
      const ms = /-(\d+)$/.test(modo) ? +modo.split('-')[1] : 0;
      if (modo === 'uno') await pg.mouse.click(x, y);
      else if (modo === 'dblclick') await pg.mouse.dblclick(x, y);
      else if (modo.startsWith('clic2')) { await pg.mouse.click(x, y); await pg.waitForTimeout(ms); await pg.mouse.click(x, y); }
      else { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(ms); await pg.touchscreen.tap(x, y); }
      // la condición (la hoja se fue y Armá tu plan se cerró) y después una ventana quieta de 900 ms, más que los 700 ms de 6v8.19
      await pg.waitForFunction(SIN_HOJA, TITULOS, { timeout: 5000 }).catch(() => {}); await quieto(pg, 900, 5000);
      runs[modo] = await pg.evaluate(FIN);
    }
    const u = runs.uno, M = motion === 'reduce' ? 'con reducir movimiento' : 'sin reducir movimiento';
    ver(C, 'K123', `9 ${M} · un toque en «Guardar» guarda un pago antes por casilla marcada (2)`, !!u && u.antes === 2 && u.pagos === 2, 2, u ? { antes: u.antes, pagos: u.pagos, tab: u.tab, hoja: u.hoja } : 'no salió la hoja');
    for (const modo of ['dblclick', 'clic2-50', 'clic2-100', 'toque2-50', 'toque2-100']) {
      const r = runs[modo], t2 = r && r.toques[1], donde = t2 ? (t2.accion || t2.el) : 'nada (sin 2.º pointerdown)';
      const n1 = `9 ${M} · ${modo}: exactamente 2 pagos antes`, n2 = `9 ${M} · ${modo}: el 2.º toque no guarda ni cambia nada (S entero igual que con un toque, Armá tu plan cerrado)`;
      // 6v8.19 pide que no se guarde dos veces: se exige S entero igual y Armá tu plan cerrado. Un OK solo dice algo si el 2.º toque cayó en
      // «Guardar» (H1, revisión 3). Si cayó en otra cosa (con reducir movimiento la hoja se va enseguida y el 2.º toque cae en lo de abajo),
      // lo que daría OK sale como INFO «no medible» y no cuenta. Lo que da mal sale FALLA igual, caiga donde caiga; sin la hoja, FALLA.
      const medible = !r || (!!t2 && (t2.blanco === 'guardar' || t2.boton === TX.es.save)), porque = `el 2.º toque no cayó en «Guardar» sino en ${donde}`;
      const ok1 = !!r && r.antes === 2 && r.pagos === 2, ok2 = !!r && !!u && r.S === u.S && r.wiz === u.wiz && !r.wiz;
      const lei1 = r ? { antes: r.antes, pagos: r.pagos, bajo_el_2do: donde } : 'no salió la hoja', lei2 = r ? { S_igual: !!u && r.S === u.S, wiz: r.wiz, bajo_el_2do: donde } : 'no salió la hoja';
      if (!medible && ok1) noMedible(C, n1, porque, lei1); else ver(C, 'K123', n1, ok1, 2, lei1);
      if (!medible && ok2) noMedible(C, n2, porque, lei2); else ver(C, 'K123', n2, ok2, u ? { S: 'el de un toque', wiz: u.wiz } : 'un toque no salió', lei2);
      if (r && u && (r.tab !== u.tab || r.hoja !== u.hoja || r.confirm !== u.confirm)) info(C, `9 ${M} · ${modo}: el 2.º toque cayó en ${t2 ? (t2.accion || t2.el) : 'nada (sin 2.º pointerdown)'} y dejó ${JSON.stringify({ tab: r.tab, hoja: r.sheetH || r.hoja, confirm: r.confirm })} (con un toque: ${JSON.stringify({ tab: u.tab, hoja: u.sheetH || u.hoja, confirm: u.confirm })}); no se exige (ver LEEME)`);
    }
    await erroresConsola(C, pg, motion);
    await pg.context().close();
  }
}

// =====================================================================================================================
// Caso 10 · medidas de la hoja a 320, 390 y 440, de día y de noche (punto 2: «las de las hojas con campos de la v8», fila 22 y fila 15)
// =====================================================================================================================
async function caso10(br) {
  const C = '10';
  const largo = 'Tarjeta de crédito del Banco Nacional CR'.slice(0, 40);
  const DS = [{ name: largo, type: 'card', balance: 300000, apr: 36, min: 15000, due: 3 }, { name: 'Préstamo', type: 'loan', balance: 1500000, apr: 18, min: 60000, due: 8 }, { name: 'Celular', type: 'cuotas', min: 20000, left: 6, due: 12 }];
  const MED = (save) => {
    const c = document.querySelector('[data-k123p=hoja]'), W = innerWidth, r = c.getBoundingClientRect(), norm = s => String(s || '').replace(/\s+/g, ' ').trim();
    const d = e => window.__k123pDesc(e), out = { W, ancho: Math.round(r.width), dentro: r.left >= -0.5 && r.right <= W + 0.5, fuera: [], cortado: [], cajas: [], dibujos: [] };
    for (const e of c.querySelectorAll('*')) {
      if (!e.checkVisibility()) continue; const q = e.getBoundingClientRect(); if (!q.width || !q.height) continue;
      if (q.left < -0.5 || q.right > W + 0.5) out.fuera.push(d(e));
      const cs = getComputedStyle(e), txt = [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      if (txt && ((e.scrollWidth > e.clientWidth + 1 && cs.overflowX !== 'visible') || (e.scrollHeight > e.clientHeight + 1 && cs.overflowY === 'hidden') || cs.textOverflow === 'ellipsis' && e.scrollWidth > e.clientWidth)) out.cortado.push(d(e));
      // fila 15 y fila 22: sin dibujo (imágenes, lienzos, o un fondo con una imagen de mapa de bits; un ícono en SVG no cuenta)
      if (/^(IMG|CANVAS|PICTURE|VIDEO)$/.test(e.tagName) || /url\(["']?data:image\/(webp|png|jpe?g|gif)/i.test(cs.backgroundImage) || (/url\(/.test(cs.backgroundImage) && !/svg/i.test(cs.backgroundImage))) out.dibujos.push(d(e));
    }
    for (const cb of c.querySelectorAll('input[type=checkbox],[role=checkbox]')) {
      const b = cb.getBoundingClientRect(), lab = cb.closest('label'), l = lab && c.contains(lab) ? lab.getBoundingClientRect() : null;
      out.cajas.push({ caja: [Math.round(b.width), Math.round(b.height)], label: l ? [Math.round(l.width), Math.round(l.height)] : null });
    }
    // los botones de la hoja y su color de fondo (para «un solo botón albaricoque»)
    out.botones = [...c.querySelectorAll('button,[role=button],a[href]')].filter(e => e.checkVisibility()).map(e => ({ t: norm(e.textContent).slice(0, 30), bg: getComputedStyle(e).backgroundColor, h: Math.round(e.getBoundingClientRect().height * 10) / 10 }));
    const g = out.botones.find(b => b.t === save); out.guardar = g || null;
    return out;
  };
  const combos = [];
  for (const [w, h] of [[320, 568], [390, 844], [440, 956]]) for (const tema of ['light', 'dark']) combos.push({ w, h, tema, lang: 'es' });
  combos.push({ w: 320, h: 568, tema: 'dark', lang: 'en' });
  for (const k of combos) {
    const nom = `10 · ${k.w}×${k.h} ${k.tema === 'light' ? 'día' : 'noche'} ${k.lang}`, T = TX[k.lang];
    const pg = await nuevaPagina(br, { ancho: k.w, alto: k.h, tema: k.tema });
    const { h, g } = await hastaLaHoja(pg, estadoNuevo({ lang: k.lang }), RELOJ, DS);
    const N = [`${nom}: la hoja dentro de la pantalla, nada afuera`, `${nom}: nada cortado`, `${nom}: cada casilla se toca en 44 px o más`, `${nom}: «${T.save}» a la vista, de 56 px de alto (fila 22)`,
      `${nom}: «${T.save}» con el albaricoque de «Anotar el pago» de «Ya pagué» (fila 22)`, `${nom}: un solo botón albaricoque en la hoja (fila 22)`, `${nom}: sin dibujo (filas 15 y 22)`];
    if (!h) { sinHoja(C, N); await pg.context().close(); continue; }
    const m = await pg.evaluate(MED, T.save);
    ver(C, 'K123', N[0], m.dentro && !m.fuera.length, 'dentro, 0 afuera', { ancho: m.ancho, W: m.W, fuera: m.fuera.slice(0, 4) });
    ver(C, 'K123', N[1], !m.cortado.length, '0 cortados', m.cortado.slice(0, 4));
    // el blanco de cada casilla: ella misma, su label, o la fila si tocarla la marca
    const F = await filas(pg); const malas = [];
    for (let i = 0; i < m.cajas.length; i++) {
      const c = m.cajas[i]; if (c.caja[0] >= 44 && c.caja[1] >= 44) continue; if (c.label && c.label[0] >= 44 && c.label[1] >= 44) continue;
      const f = F[i]; if (f && f.caja.w >= 44 && f.caja.h >= 44) {
        const r1 = await (async () => { await pg.mouse.click(f.caja.x + Math.min(f.caja.w - 4, Math.max(4, f.caja.w * 0.6)), f.caja.y + f.caja.h / 2); return 1; })();
        const el = hojaLoc(pg).getByRole('checkbox').nth(i), b = await hastaMarca(pg, el, true, 1500);
        if (r1 && b) { await pg.mouse.click(f.caja.x + Math.min(f.caja.w - 4, Math.max(4, f.caja.w * 0.6)), f.caja.y + f.caja.h / 2); await hastaMarca(pg, el, false, 1500); continue; }
      }
      malas.push({ fila: i, caja: c.caja, label: c.label, fila_px: f ? [Math.round(f.caja.w), Math.round(f.caja.h)] : null });
    }
    ver(C, 'K123', N[2], m.cajas.length === 3 && !malas.length, '3 casillas, todas ≥ 44 px', malas.length ? malas : m.cajas);
    await pg.evaluate(BUSCAR, TITULOS);
    const b = botonGuardar(pg, k.lang); let bb = null;
    if (await b.count()) { await b.scrollIntoViewIfNeeded(); bb = await b.boundingBox(); }
    ver(C, 'K123', N[3], !!bb && Math.abs(bb.height - 56) <= 1 && bb.x >= 0 && bb.x + bb.width <= k.w + 0.5 && bb.y >= 0 && bb.y + bb.height <= k.h + 0.5, '56 px (± 1), dentro', bb && { w: Math.round(bb.width), h: Math.round(bb.height * 10) / 10, x: Math.round(bb.x), y: Math.round(bb.y) });
    // el albaricoque de referencia: el botón «Anotar el pago» de «Ya pagué» en la misma app y el mismo tema (después de cerrar esta hoja sin marcar)
    await guardar(pg, k.lang);
    const id = (await leerS(pg)).debts.find(d => d.name === largo);
    let ya = null;
    if (id) { await pg.evaluate(x => shPay(x), id.id).catch(() => {}); const pc = pg.locator('#sheet.open [data-action=pay-confirm]').first(); await pc.waitFor({ timeout: 4000 }).catch(() => {}); if (await pc.count()) ya = await pc.evaluate(e => ({ bg: getComputedStyle(e).backgroundColor, h: Math.round(e.getBoundingClientRect().height * 10) / 10 })); }
    ver(C, 'K123', N[4], !!ya && !!m.guardar && m.guardar.bg === ya.bg && Math.abs(m.guardar.h - ya.h) <= 1, ya || 'no se abrió «Ya pagué»', m.guardar);
    const apri = ya ? m.botones.filter(x => x.bg === ya.bg) : null;
    ver(C, 'K123', N[5], !!apri && apri.length === 1 && apri[0].t === T.save, `solo «${T.save}»`, apri || m.botones);
    ver(C, 'K123', N[6], !m.dibujos.length, 'ningún dibujo', m.dibujos.slice(0, 4));
    await erroresConsola(C, pg, nom);
    await pg.context().close();
  }
}

// =====================================================================================================================
// Caso 11 · punto 4: «Terminás» y «Cuánto va a cada deuda» después de marcar salen del motor de siempre, con el saldo de inicio = B + el capital
// del pago. Se compara con la referencia (saldo_inicio_mes, parte_mes1, faltan_fila), con mesesref.py (los meses de «Terminás», escrito aparte)
// y con la base abierta con los mismos datos (el motor de siempre, que trata el pago antes como un pago más)
// =====================================================================================================================
async function caso11(br) {
  const C = '11', hoy = RELOJ.slice(0, 10);
  const ESC = [
    // con una sola deuda la base no dibuja «El camino a casa» ni «Cuánto va a cada deuda este mes» (solo la fila, que mide el caso 1): 11a mide el inicio del mes y «Terminás»
    { k: '11a', nom: 'una tarjeta de ₡440,000 sin lo de más (el caso de Revisión)', DS: [{ name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 }], mas: 0, marcar: ['Tarjeta'], filas: false },
    { k: '11b', nom: 'una tarjeta de ₡50,000 que recibe lo de más (₡30,000) y otra del 25', DS: [{ name: 'Tarjeta', type: 'card', balance: 50000, apr: 36, min: 46000, due: 5 }, { name: 'Otra', type: 'card', balance: 300000, apr: 30, min: 15000, due: 25 }], mas: 30000, marcar: ['Tarjeta'], filas: true },
  ];
  for (const E of ESC) {
    const pg = await nuevaPagina(br);
    const { h } = await hastaLaHoja(pg, estadoNuevo(), RELOJ, E.DS, { mas: E.mas });
    const nombres = E.DS.map(d => d.name);
    const N = [`${E.k} · ${E.nom}: el saldo de inicio del mes (monthStart) es B + el capital del pago (saldo_inicio_mes de la referencia)`,
      `${E.k} · «Terminás» dice los meses de mesesref.py con los datos guardados`,
      `${E.k} · lo que pide cada deuda este mes, a la vista en Deudas («${TX.es.esteMes} ₡…»), es lo de la referencia (parte_mes1 y faltan_fila)`,
      `${E.k} · «${TX.es.split}»: cada fila con su monto de la referencia y «pagado el N» si queda pagada`,
      `${E.k} · la frase de «Terminás», las paradas y las filas son las mismas que dibuja la base con los mismos datos`];
    if (!E.filas) N.splice(2, 2);
    if (!h) { sinHoja(C, N); await erroresConsola(C, pg, E.k); await pg.context().close(); continue; }
    await marcar(pg, E.marcar); await guardar(pg, 'es');
    const s = await leerS(pg), a = await leerPlan(pg, nombres);
    const pagos = (s.payments || []).map(p => ({ debt: p.debt, date: p.date, total: p.total, interest: p.interest, ins: p.ins, ...(p.extra ? { extra: true } : {}), ...(p.antes !== undefined ? { antes: p.antes } : {}) }));
    const [m1, ms] = ref([{ tipo: 'mes1', hoy, deudas: s.debts.map(deudaRef), pagos, presupuesto: s.budget, camino: s.method === 'avalanche' ? 'avalancha' : 'bola' },
      { tipo: 'meses', hoy, deudas: s.debts.map(d => ({ id: d.id, balance: d.balance, apr: d.apr || 0, min: d.min, ins: d.ins || 0, type: d.type, due: d.due })), pagos, presupuesto: s.budget, metodo: s.method || 'snowball' }]);
    const porId = m1.ok ? Object.fromEntries(m1.filas.map(f => [f.id, f])) : {};
    const ini = s.debts.map(d => ({ n: d.name, app: a.inicio ? a.inicio[d.id] : null, ref: porId[d.id] ? porId[d.id].inicio : null }));
    ver(C, 'K123', N[0], m1.ok && ini.every(x => cerca(x.app, x.ref)), ini.map(x => `${x.n} ${x.ref}`), a.inicio ? ini.map(x => `${x.n} ${x.app}`) : 'la app no tiene monthStart');
    const fin = ms.ok ? TX.es.fin(ms.meses) : null;
    ver(C, 'K123', N[1], !!fin && !!a.terminas && a.terminas.includes(fin), fin || ms.error, a.terminas);
    // lo que pide cada fila: la que queda pagada, lo pagado; la otra, lo que falta
    const quiere = s.debts.map(d => { const f = porId[d.id]; if (!f || f.parte_mostrada === null) return { n: d.name, fuera: true }; return { n: d.name, monto: f.pagada ? Math.round(f.pagado) : f.faltan, pagada: f.pagada, dia: diaEsteMes(d.due, hoy) }; });
    if (E.filas) {
      const par = quiere.map(q => ({ n: q.n, quiere: q.monto, lee: a.parada[q.n] && a.parada[q.n].monto, texto: a.parada[q.n] && a.parada[q.n].texto }));
      ver(C, 'K123', N[2], m1.ok && !quiere.some(q => q.fuera) && par.every(x => x.lee === x.quiere), par.map(x => `${x.n} ₡${x.quiere}`), par.map(x => `${x.n}: ${x.texto}`));
      const fil = quiere.map(q => { const f = a.fila[q.n]; return { n: q.n, ok: !!f && f.monto === q.monto && (q.pagada ? f.texto.includes(TX.es.paid(q.dia)) : f.texto.includes(TX.es.due(q.dia))), texto: f && f.texto }; });
      ver(C, 'K123', N[3], m1.ok && a.bloque && fil.every(x => x.ok), quiere.map(q => `${q.n} ₡${q.monto}${q.pagada ? ' pagado el ' + q.dia : ''}`), a.bloque ? fil.map(x => x.texto) : 'no encontré el bloque');
    }
    // la base con los mismos datos
    const pb = await nuevaPagina(br, { app: 'BASE' }); await cargar(pb, s, RELOJ); const b = await leerPlan(pb, nombres); await pb.context().close();
    const igual = a.terminas === b.terminas && JSON.stringify(a.parada) === JSON.stringify(b.parada) && JSON.stringify(a.fila) === JSON.stringify(b.fila);
    ver(C, 'K123', N[N.length - 1], igual, { terminas: b.terminas, paradas: Object.values(b.parada).map(x => x && x.texto) }, { terminas: a.terminas, paradas: Object.values(a.parada).map(x => x && x.texto), filas_iguales: JSON.stringify(a.fila) === JSON.stringify(b.fila) });
    info(C, `${E.k} · la referencia: ${m1.ok ? JSON.stringify(m1.filas.map(f => ({ inicio: f.inicio, c: f.c, parte: f.parte_mostrada, faltan: f.faltan, pagada: f.pagada }))) : m1.error}; mesesref: ${ms.ok ? ms.meses : ms.error}`);
    await erroresConsola(C, pg, E.k);
    await pg.context().close();
  }
}

// =====================================================================================================================
// Caso 12 · caminos del punto 1: recargar a mitad de Armá tu plan (la app guarda el borrador en KEY+'.wiz'), con plan nuevo y con «Revisar mi plan»;
// y un doble toque en «Empezar mi plan» (6v8.19 regla 2 nombra «Armá tu plan»)
// =====================================================================================================================
async function caso12(br) {
  const C = '12', D = { name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5 };
  // un camino con recargar, sin reintento (revisión 2, punto 2): el primer intento es el que cuenta. Devuelve {h, err, rc}
  const camino = async (pg, S, deudas, recargarEn) => {
    pg._recargo = null; let r = null, err = null;
    try { r = await hastaLaHoja(pg, S, RELOJ, deudas, { recargarEn, reintento: false }); } catch (e) { err = String(e && e.message || e).split('\n')[0].slice(0, 220); }
    return { h: r ? r.h : null, err, rc: pg._recargo };
  };
  const leidoRc = (rc, err) => rc ? { paso: rc.despues, deudas: rc.deudas, ms: rc.ms, alAbrir: rc.alAbrir, ...(rc.errApp ? { errApp: rc.errApp } : {}), ...(err ? { error: err } : {}) } : { error: err || 'no se llegó a recargar' };
  // H5 (revisión 3): si al abrir la página recargada no estaba la marca que recargar() deja en localStorage, se perdió el localStorage
  // entero antes de que corriera la app de esa página (pasó una vez con un borrador de esta prueba: ver el LEEME). Eso es del arnés: cuenta como caso cortado (tipo error)
  // y lo demás de ese camino no se mide (no sale como FALLA de la guarda ni como «el camino se cortó»). Una app que borrara el localStorage
  // al salir de la página también caería aquí: la línea INFO de recargar trae lo que había antes y al abrir.
  const arnes = (q, rc, err, nombres) => {
    if (!(rc && rc.alAbrir && rc.alAbrir.marcaAlAbrir == null)) return false;
    ver(C, 'error', `${q} · el arnés perdió el localStorage al recargar (al abrir no estaba la marca k123p.marca): caso cortado`, false, 'la marca al abrir', leidoRc(rc, err));
    for (const n of nombres) info(C, `no medido (el arnés perdió el localStorage): ${n}`);
    return true;
  };
  // 12a · plan nuevo, recargar en el paso 1 con la tarjeta del 5 ya anotada
  {
    const pg = await nuevaPagina(br);
    const { h, err, rc } = await camino(pg, estadoNuevo(), [D], 1);
    const G = '12a · recargar en el paso 1 (primer intento, sin reintento): Armá tu plan sigue en el paso 1 con «Tarjeta» anotada';
    const N = ['12a · recargando a mitad de Armá tu plan, al tocar «Empezar mi plan» sale la hoja con «Tarjeta» y Armá tu plan abierto debajo', '12a · se marca y se guarda: saldo ₡440,000 y un pago antes'];
    const corta = arnes('12a', rc, err, [G, ...N]);
    if (!corta) ver(C, 'guarda', G, !!rc && rc.antes === 1 && rc.despues === 1 && Array.isArray(rc.deudas) && rc.deudas.includes('Tarjeta'), { paso: 1, deudas: ['Tarjeta'] }, leidoRc(rc, err));
    if (!corta && !h) sinHoja(C, N, err ? 'el camino se cortó: ' + err : '');
    else if (!corta) {
      const F = await filas(pg);
      ver(C, 'K123', N[0], F.length === 1 && F[0].texto.includes('Tarjeta') && h.wiz === true, '1 fila «Tarjeta», wiz abierto', { filas: F.map(f => f.texto), wiz: h.wiz });
      await marcar(pg, ['Tarjeta']); await guardar(pg, 'es');
      const s = await leerS(pg);
      ver(C, 'K123', N[1], s.debts.length === 1 && s.debts[0].balance === 440000 && pagosAntes(s).length === 1 && s.payments.length === 1, '₡440,000 y 1 pago antes', { saldos: s.debts.map(d => d.balance), pagos: s.payments.map(resumen) });
    }
    await erroresConsola(C, pg, '12a'); await pg.context().close();
  }
  // 12b · «Revisar mi plan» con «Vieja» (día 5) ya guardada y «Nueva» (día 3) anotada; recargar en el paso 5
  {
    const pg = await nuevaPagina(br);
    const { h, err, rc } = await camino(pg, conPlan(), [{ name: 'Nueva', type: 'card', balance: 300000, apr: 36, min: 15000, due: 3 }], 5);
    const G = '12b · recargar en el paso 5 (primer intento, sin reintento): Armá tu plan sigue en el paso 5 con «Vieja» y «Nueva»';
    const n = '12b · recargando en el paso 5, la hoja trae solo «Nueva» (la que no estaba al abrir), no «Vieja»';
    const corta = arnes('12b', rc, err, [G, n]);
    if (!corta) ver(C, 'guarda', G, !!rc && rc.antes === 5 && rc.despues === 5 && Array.isArray(rc.deudas) && rc.deudas.includes('Vieja') && rc.deudas.includes('Nueva'), { paso: 5, deudas: ['Vieja', 'Nueva'] }, leidoRc(rc, err));
    if (!corta && !h) sinHoja(C, [n], err ? 'el camino se cortó: ' + err : '');
    else if (!corta) { const F = await filas(pg); ver(C, 'K123', n, F.length === 1 && F[0].texto.includes('Nueva') && !F.some(f => f.texto.includes('Vieja')), '1 fila «Nueva»', F.map(f => f.texto)); await guardar(pg, 'es'); }
    await erroresConsola(C, pg, '12b'); await pg.context().close();
  }
  // 12c · doble toque en «Empezar mi plan». Con reducir movimiento se exige que la hoja se vea (__k123pVigilar: un elemento visible con el
  // título exacto, fuera del diccionario). Sin reducir movimiento el spec no dice nada (el 2.º toque puede cerrarla antes de que se vea: hueco
  // para Wil en el LEEME): se exige que la hoja se abra (su título llega a la página, fuera del diccionario) y lo de verse sale como INFO.
  for (const [modo, motion, touch] of [['dblclick', 'reduce', false], ['clic2-100', 'reduce', false], ['toque2-100', 'reduce', true], ['dblclick', 'no-preference', false]]) {
    const lento = motion !== 'reduce', nom = `12c · ${modo}${lento ? ' sin reducir movimiento' : ''} en «Empezar mi plan»`;
    const pg = await nuevaPagina(br, { motion, touch });
    for (let i = 0; ; i++) { try { await cargar(pg, estadoNuevo(), RELOJ); await armar(pg, [D]); break; } catch (e) { if (i >= 1) throw e; info(C, '(otra vez) ' + String(e.message).slice(0, 160)); } }
    const bf = pg.locator('#view [data-action=wiz-finish]').filter({ visible: true }).first(); await bf.scrollIntoViewIfNeeded(); const bb = await bf.boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    await pg.waitForTimeout(800);   // lejos del último toque de Armá tu plan (6v8.19)
    await pg.evaluate(() => { window.__k123pToques = []; window.__k123pVigilar(); });
    if (modo === 'dblclick') await pg.mouse.dblclick(x, y);
    else if (modo === 'clic2-100') { await pg.mouse.click(x, y); await pg.waitForTimeout(100); await pg.mouse.click(x, y); }
    else { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(100); await pg.touchscreen.tap(x, y); }
    await quieto(pg, 1200, 6000);
    const V = await pg.evaluate(() => window.__k123pV), h = await buscarHoja(pg, 300), s = await leerS(pg), t2 = await pg.evaluate(() => window.__k123pToques[1] || null);
    const F = h ? await filas(pg) : [];
    const vioTxt = (V.vio ? `se vio (en la vuelta ${V.cuadroVio} de requestAnimationFrame)` : 'no se vio') + ' · ' + (V.enPagina ? 'su título estuvo en la página' : 'su título nunca estuvo en la página fuera del diccionario');
    if (!lento) ver(C, 'K123', `${nom}: la hoja sale y se ve (un elemento visible con el título exacto, fuera del diccionario)`, V.vio === true, 'se vio', vioTxt);
    else { ver(C, 'K123', `${nom}: la hoja se abre (un elemento con el título exacto llega a la página, fuera del diccionario); que se vea no se exige (hueco del spec)`, V.enPagina === true, 'su título en la página', vioTxt); info(C, `${nom}: ${vioTxt}`); }
    const salio = lento ? V.enPagina : V.vio, n2 = `${nom}: el 2.º toque no marcó nada (punto 2: empiezan sin marcar): abierta, su fila sin marcar; ya cerrada, ningún pago`;
    const lei2 = !salio ? 'no salió la hoja' : h ? { abierta: true, marcadas: F.map(f => f.marcada) } : { abierta: false, pagos: s.payments.length };
    // H1 (revisión 3): un OK solo dice algo si el 2.º toque cayó en una casilla. Si cayó en otra cosa no pudo marcar nada, y lo que daría
    // OK sale como INFO «no medible» y no cuenta. Lo que da mal (una fila marcada o un pago) sale FALLA igual; sin la hoja, FALLA.
    const ok2 = salio === true && (h ? F.length === 1 && F[0].marcada === false : s.payments.length === 0);
    if (ok2 && !(t2 && t2.casilla === true)) noMedible(C, n2, `el 2.º toque no cayó en una casilla sino en ${t2 ? (t2.accion || t2.el) : 'nada (sin 2.º pointerdown)'}`, lei2);
    else ver(C, 'K123', n2, ok2, 'salió; abierta con 1 fila sin marcar, o cerrada y 0 pagos', lei2);
    info(C, `${nom}: la hoja ${h ? 'sigue abierta' : salio ? 'salió y ya no está (el 2.º toque la cerró: vale como «ninguna»)' : 'no salió'}; el 2.º toque cayó en ${t2 ? (t2.accion || t2.el) : 'nada (sin 2.º pointerdown)'}`);
    if (h) await guardar(pg, 'es');   // Guardar sin marcar: así Armá tu plan termina también cuando la hoja quedó abierta
    const s2 = await leerS(pg), nombres = s2.debts.map(d => d.name);
    ver(C, 'guarda', `${nom}: después de cerrar la hoja, el plan quedó guardado una vez («Tarjeta» una sola vez, planDone) y sin ningún pago`, s2.planDone === true && nombres.filter(n => n === 'Tarjeta').length === 1 && s2.debts.length === 1 && s2.payments.length === 0, { deudas: ['Tarjeta'], pagos: 0 }, { deudas: nombres, pagos: s2.payments.length, planDone: s2.planDone });
    await erroresConsola(C, pg, nom); await pg.context().close();
  }
}

// =====================================================================================================================
(async () => {
  const md5 = f => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex').slice(0, 8);
  const hora = new Date().toLocaleString('es-CR', { timeZone: 'America/Costa_Rica', dateStyle: 'long', timeStyle: 'short' });
  const log0 = console.log; console.log = (...a) => log0(...a.map(x => typeof x === 'string' ? limpia(x) : x));   // H3: sin rutas de esta máquina
  console.log(`md5 ${md5(APP)} · app ${nombre(APP)} · la corrió otro agente · ${hora} (hora de Costa Rica, UTC−6)`);
  console.log(`K123 (spec 6v8.54) · BASE para «como hoy»: md5 ${md5(BASE_APP)} ${nombre(BASE_APP)} · la prueba: k123-otro.cjs md5 ${md5(__filename)} · ref_q54.py md5 ${md5(path.join(REF, 'ref_q54.py'))} · mesesref.py md5 ${md5(path.join(MESES, 'mesesref.py'))}${SAB ? ' · SAB=' + SAB + ' (sabotaje del arnés: NO es una corrida de verdad)' : ''}${RAPIDO ? ' · RAPIDO' : ''}${SOLO ? ' · SOLO=' + SOLO.join(',') : ''}${INIT ? ' · INIT=' + path.basename(INIT) + ' md5 ' + md5(INIT) + ' (NO es la app: es la hoja de mentira, para probar la prueba)' : ''}${MUT ? ' · MUTANTE=' + MUT : ''}${FORMA ? ' · FORMA=' + FORMA : ''}`);
  if (path.resolve(APP) === path.resolve(BASE_APP) && !INIT) console.log('INFO  APP y BASE son el mismo archivo: lo que se compara «con la base» no distingue en esta corrida');
  const br = await chromium.launch({ executablePath: CHROME });
  const CASOS = { 1: caso1, 2: b => caso2(b), '2a': b => caso2(b, 'a'), '2b': b => caso2(b, 'b'), 3: caso3, 4: caso4, 5: caso5, 6: caso6, 7: caso7, 8: caso8, 9: caso9, 10: caso10, 11: caso11, 12: caso12 };
  for (const [k, f] of Object.entries(CASOS)) {
    if (SOLO ? !SOLO.includes(k) : (k === '2a' || k === '2b')) continue;
    console.log(`\n=== caso ${k} ===`); const t0 = Date.now();
    try { await f(br); } catch (e) { ver(k, 'error', `el caso ${k} se cortó`, false, 'que termine', String(e && e.stack || e).split('\n').slice(0, 3).join(' | ')); }
    console.log(`(caso ${k}: ${Math.round((Date.now() - t0) / 1000)} s)`);
  }
  await br.close();
  console.log(`\n${resumen0(R, NM.length)}`);
  const F = R.filter(r => !r.ok); if (F.length) { console.log('Fallan:'); F.forEach(r => console.log(`  [${r.caso} · ${r.tipo}] ${r.nombre}`)); }
  process.exit(F.length ? 1 : 0);
})();
