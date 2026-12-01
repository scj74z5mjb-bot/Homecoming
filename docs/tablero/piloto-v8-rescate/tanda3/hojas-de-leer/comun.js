// Hojas de leer (tanda 3) · piezas comunes de explorar.js, medir.js y armar.js. Usa el arnés (lib.js) sin cambiarlo.
// Base = la maqueta «final» de Vidrio con la regla «una sola hoja» (misma lista que tanda2/hojas-sobre-hojas/motor.js) + leer.css (lo de esta familia).
const fs = require('fs'), path = require('path');
const D = '/mnt/project-files/diseno/v8-piloto'; const L = require(D + '/lib'); const B = __dirname;
const ANCHOS = [[320, 568], [360, 780], [375, 667], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const ALTO = Object.fromEntries(ANCHOS);
const CSS = ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-titulo-gasto.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css', 'vidrio-hoja-cajas.css', 'vidrio-aviso.css'];
const SUMAR = ['yv', 'ahorrar', 'bg']; // fila 18: una sola hoja abierta a la vez
// versiones: app = 7.114 sin v8 · base = Vidrio de hoy sin lo de esta carpeta (referencia) · leer = Vidrio + leer.css (el «después»)
const V = { app: null, base: [], leer: ['leer.css'], deuda2: ['leer.css', 'leer-deuda.css', 'leer-quincena.css', 'leer-deuda.js'] }; // deuda2 = tanda 3b (la deuda con «saldo arriba» y «Por quincena» sin cajas); «leer» queda como «después viejo»
// datos de prueba (no son textos de la app: son lo que una persona podría anotar). Sin marcas (Wil, P130).
const NOMBRE_LARGO = 'Tarjeta de crédito de la tienda';
const PRO = path.join(D, 'tanda2/hojas-sobre-hojas/datos/estado-pro.json'); // estado con el PRO prendido (solo se lee)
const DATOS = {
  base: null,
  cuotas: null, // loadDemo('cuotas'): «Compras a cuotas», trae «Tus cuotas»
  // el nombre de la primera deuda con saldo (la que sale primero en cada hoja) pasa a uno de 31 letras; también el primer gasto del año
  largo: n => { const d = S.debts.find(x => x.balance > 0.005) || S.debts[0]; d.name = n; if (S.yearly && S.yearly[0]) S.yearly[0].name = n; save(true); render(true); },
  // muchos renglones: 40 pagos más (copias de los que hay, con fechas hacia atrás), 30 movimientos del ahorro, 12 gastos del año, 6 deudas
  muchos: () => { const P = S.payments.slice(); const day = (i) => { const d = new Date(2026, 10, 10 - i * 6); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
    for (let i = 0; i < 40; i++) { const o = JSON.parse(JSON.stringify(P[i % P.length])); o.date = day(i + 3); if (o.id) o.id = 'm' + i; delete o.grp; S.payments.push(o); }
    const F = (S.fund.log || []).slice(); for (let i = 0; i < 30; i++) S.fund.log.push({ id: 'f' + i, date: day(i + 1), amount: (i % 4 === 3 ? -1 : 1) * (5000 + 1000 * (i % 7)) });
    const Y = S.yearly.slice(); for (let i = 0; S.yearly.length < 12; i++) { const c = JSON.parse(JSON.stringify(Y[i % Y.length])); c.id = 'yy' + i; c.name = c.name + ' ' + (i + 2); S.yearly.push(c); }
    const base = S.debts.slice(); let i = 0; while (S.debts.length < 6) { const o = base[i % base.length]; const c = JSON.parse(JSON.stringify(o)); c.id = 'x' + (S.debts.length + 1); c.name = o.name + ' ' + (S.debts.length + 1); c.balance = Math.round(o.balance * (0.4 + 0.1 * i)); S.debts.push(c); i++; }
    if (typeof fixCols === 'function') fixCols(S); save(true); render(true); },
  // vacía: sin pagos, sin movimientos del ahorro, sin gastos del año (las deudas siguen)
  vacia: () => { S.payments = []; S.fund.log = []; S.fund.balance = 0; S.yearly = []; save(true); render(true); },
  // con el PRO (estado de la tanda 2) y la quincena prendida: lo que llega del 1 al 15 es una parte del salario
  pro: s => { S = JSON.parse(s); S.pro.q = { on: true, a: Math.round(monthParts().inc * 0.45) }; save(true); render(true); },
};
async function nuevo(br, w, th, datos) {
  const [ctx, pg] = await L.nuevo(br, w, ALTO[w] || 844); await L.estado(pg, datos === 'cuotas' ? 'cuotas' : 'base', th);
  if (datos === 'pro') await pg.evaluate(DATOS.pro, fs.readFileSync(PRO, 'utf8'));
  else if (DATOS[datos]) await pg.evaluate(DATOS[datos], NOMBRE_LARGO);
  await pg.evaluate(th => { S.theme = th; S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; save(true); applyTheme(); render(true); }, th);
  await pg.waitForTimeout(500); return [ctx, pg];
}
async function maqueta(pg, v) {
  if (V[v] === null) { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; r.anillo = 'colores-de-noche'; });
  await L.maqueta(pg, { css: path.join(D, 'corredor.css'), js: path.join(D, 'corredor.js'), extra: CSS.map(x => path.join(D, x)).concat(V[v].filter(x => x.endsWith('.css')).map(x => path.join(B, x))).concat(process.env.FALLA ? [path.join(B, process.env.FALLA_CSS || 'falla.css')] : []) });
  for (const j of ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js']) await pg.addScriptTag({ content: fs.readFileSync(path.join(D, j), 'utf8') });
  await pg.evaluate(a => { a.forEach(x => { if (!PANT.includes(x)) PANT.push(x); }); }, SUMAR);
  if (process.env.SIN_PARTES) await pg.evaluate(() => { window.SIN_PARTES = true; }); // para ver fallar partes.js
  for (const j of V[v].filter(x => x.endsWith('.js'))) await pg.addScriptTag({ content: fs.readFileSync(path.join(B, j), 'utf8') });
  if (V[v].length && fs.existsSync(path.join(B, 'leer.js'))) await pg.addScriptTag({ content: fs.readFileSync(path.join(B, 'leer.js'), 'utf8') });
  await pg.waitForTimeout(800);
}
const clic = async (pg, sel) => { await pg.locator(sel).first().click({ timeout: 5000 }); };
const tab = async (pg, t) => { await clic(pg, `nav [data-action=tab][data-tab=${t}]`); await pg.waitForTimeout(700); };
// «vacía» no existe en «Historial de pagos», «Entradas y salidas» ni «Gastos del año»: sin pagos, movimientos o gastos la 7.114 no muestra el acceso
// (medido: el toque espera 5 s y no encuentra el botón; datos/medir-leer-prueba-1.json). Se miden vacías: la deuda, «Tus intereses» y «Cuánto del camino llevás».
// cada hoja: cómo se abre por el camino real (toques), en qué grupos de datos se mira
const HOJAS = {
  deuda: { nombre: 'La hoja de una deuda', camino: 'Deudas › la fila de la deuda', grupos: ['base', 'largo', 'muchos', 'vacia'], abrir: async pg => { await tab(pg, 'debts'); await pg.evaluate(() => { const d = S.debts.find(x => x.balance > 0.005); const b = [...document.querySelectorAll('#view [data-action=dhist]')].find(e => e.dataset.id === d.id); b.click(); }); } },
  mes: { nombre: 'Pagos de este mes', camino: 'Hoy › «Ver los 3 pagos del mes»', grupos: ['base', 'largo', 'muchos'], abrir: async pg => { await tab(pg, 'today'); await clic(pg, '#view [data-action=month]'); } },
  historial: { nombre: 'Historial de pagos', camino: 'Progreso › «Historial de pagos»', grupos: ['base', 'largo', 'muchos'], abrir: async pg => { await tab(pg, 'progress'); await clic(pg, '#view [data-action=pays]'); } },
  intereses: { nombre: 'Tus intereses', camino: 'Progreso › «Tus intereses»', grupos: ['base', 'vacia'], abrir: async pg => { await tab(pg, 'progress'); await clic(pg, '#view [data-action=intereses]'); } },
  cuotas: { nombre: 'Tus cuotas', camino: 'Deudas › «Tus cuotas»', grupos: ['cuotas'], abrir: async pg => { await tab(pg, 'debts'); await clic(pg, '#view [data-action=cuotas]'); } },
  dia: { nombre: 'Por día', camino: 'Tu plata › «Por día»', grupos: ['base'], abrir: async pg => { await tab(pg, 'savings'); await clic(pg, '#view [data-action=perday]'); } },
  quincena: { nombre: 'Por quincena', camino: 'Tu plata (con el PRO y quincena) › «Por quincena»', grupos: ['pro'], abrir: async pg => { await tab(pg, 'savings'); await clic(pg, '[data-action=pf-quin]'); } },
  hasta: { nombre: 'Pagos hasta el {date}', camino: 'Hoy › tarjeta «¿Ya te pagaron?» › «Sí» (con datos de ejemplo la tarjeta no sale: se llama shYp())', grupos: ['base', 'largo'], abrir: async pg => { await tab(pg, 'today'); await pg.evaluate(() => shYp()); } },
  ahorro: { nombre: 'Entradas y salidas', camino: 'Progreso › «Entradas y salidas»', grupos: ['base', 'muchos'], abrir: async pg => { await tab(pg, 'progress'); await clic(pg, '#view [data-action=fund-log]'); } },
  camino: { nombre: 'Cuánto del camino llevás', camino: 'Progreso › «Cuánto del camino llevás»', grupos: ['base', 'vacia'], abrir: async pg => { await tab(pg, 'progress'); await clic(pg, '#view [data-action=way]'); } },
  gastos: { nombre: 'Gastos del año', camino: 'Tu plata › «Gastos del año»', grupos: ['base', 'largo', 'muchos'], abrir: async pg => { await tab(pg, 'savings'); await clic(pg, '#view [data-action=yr-list]'); } },
};
async function abrirHoja(pg, h) {
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(); }); await pg.waitForTimeout(500);
  await HOJAS[h].abrir(pg); await pg.waitForTimeout(1500);
  await pg.waitForFunction(() => !document.querySelector('.reel'), null, { timeout: 4000 }).catch(() => {}); await pg.waitForTimeout(200);
  return pg.evaluate(() => !!document.querySelector('#sheet.open'));
}
const bajar = pg => pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const a = s.scrollTop; s.scrollTop = s.scrollHeight; return s.scrollTop !== a; });
const tn = th => th === 'light' ? 'dia' : 'noche';
module.exports = { D, B, L, ANCHOS, ALTO, V, HOJAS, DATOS, NOMBRE_LARGO, nuevo, maqueta, abrirHoja, bajar, tn, clic, tab };
