// Prueba de la maqueta de «Revisar mi plan paso a paso». Compara cada propuesta con la v8 SIN capa, en páginas separadas.
// Uso (desde /home/user, con ruta completa): node probar.js   Sale con 1 si algo falla.
// ANCHOS=440 y ESTADOS=base acortan la corrida. PAR=3: cuántos casos (estado · ancho) corren a la vez, cada uno con sus cuatro páginas.
// FALLA=n: un sabotaje a propósito (tabla SAB). Al final dice si SU regla falló. Los sabotajes se corren con todos los estados, a 440 y 320 (tanda.sh).
// BLOQUES=deudas,plan,corr,primera,raros (todos si no se dice): qué partes corren. deudas = «Tus deudas primero»; plan = «El plan primero», las reglas de antes;
// corr = «El plan primero», las reglas de la corrección del 14 nov; primera = la primera vez; raros = plan que no termina, deudas en cero, «¿A qué deuda fue?» y «bajo», el pago guardado por debajo de los pagos del mes (estados puestos a mano).
// tanda.sh corre cada sabotaje solo con el bloque donde vive su regla (node probar.js --bloques los lista).
// Servidor propio: h.js de esta carpeta (puertos 8191 y 8192).
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, 'h'));
let CSS = fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8'), JS = fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8');

// ---------- nombres de las reglas (el orden en que se imprimen)
const R = {
  corre: 'la prueba corre entera en cada caso',
  dAbre: '«Tus deudas primero» abre en la misma pantalla que hoy',
  dNada: 'la lista no pinta nada que la v8 no pinte',
  dTit: 'el título cuenta las deudas de la lista',
  dTodas: 'todas las deudas de la v8 están en la lista',
  fuera: 'nada fuera de la pantalla',
  toques: 'toques de 44 o más',
  dToca: 'tocar una deuda abre lo mismo que hoy',
  agrega: '«+ Agregar una deuda» abre el formulario de hoy',
  dYa: '«Ya anoté todas» lleva al mismo paso de hoy',
  pAbre: '«El plan primero» abre en el resumen',
  pIgual: 'el resumen trae lo mismo que el paso 5 de la v8',
  pFila0: 'sin ahorro, la fila «Ahorro al mes» sale en ₡0 con su «Cambiar»',
  pAh: '«Cambiar» del ahorro abre el paso del ahorro',
  pVolver: 'en el ahorro el botón dice «Volver a tu plan»',
  pAhVuelve: 'del ahorro se vuelve al resumen, igual',
  pAhAtras: '«‹ Atrás» en el ahorro vuelve al resumen',
  pDos: '«Cambiar» de «Empezás por» sale solo si hay dos caminos',
  pOtro: 'elegir el otro camino da el mismo resumen que en la v8',
  pTuyo: 'volver a elegir el tuyo deja el resumen igual',
  pOrden: '«Cambiar» de «Empezás por» abre el paso del orden',
  pOrdenVuelve: 'del orden se vuelve al resumen, igual',
  pFormVuelve: 'del formulario se vuelve al resumen, igual',
  pAtras: '«‹ Atrás» del resumen sale y no cambia nada',
  pPreg: 'con un cambio sin guardar, «‹ Atrás» pregunta «¿Salir sin guardar?»',
  pSeguir: '«Seguir aquí» deja el resumen con el cambio',
  pSalir: '«Salir» sale y no guarda nada',
  pAhGuarda: '«‹ Atrás» en el ahorro guarda lo escrito, como hoy',
  pAhPreg: 'con el ahorro cambiado con «‹ Atrás», el resumen pregunta al salir',
  pMas: 'con «Lo de más» cambiado y el campo abierto, «‹ Atrás» pregunta',
  pDeudaPreg: 'con una deuda editada, «‹ Atrás» pregunta',
  pListo: 'sin cambios, el botón dice «Listo» y sale sin guardar',
  pListoV8: 'sin cambios, «Listo» deja guardado lo mismo que «Empezar mi plan» de la v8 (sin contar campos vacíos)',
  pGuardar: 'con un cambio, «Guardar cambios» guarda lo mismo que la v8 con ese cambio',
  // reglas de la corrección del 14 nov 08:00Z (segunda revisión)
  nSinTocar: 'abrir una deuda y cerrarla sin tocar nada deja «Listo» y «‹ Atrás» no pregunta',
  nCambio: 'un cambio de verdad en una deuda (nombre, saldo, tasa, pago, «No la sé» quitado) deja «Guardar cambios»',
  nBotonRev: 'al revisar, el botón del formulario de la deuda dice «Volver a tu plan»',
  nNivel: 'abrir el resumen desde el botón de Deudas sube el historial UN nivel, como la v8',
  nEntrada: 'abrir el resumen deja UNA entrada en el historial (la consulta de los dos caminos no deja ninguna)',
  nSale: 'el gesto de atrás en el resumen sin cambios sale en un gesto y no cambia nada',
  nMas: 'lo que se abre desde el resumen es UN nivel más',
  nAhGesto: 'el gesto de atrás en la pregunta del ahorro vuelve al resumen con lo escrito',
  nPreg: 'el gesto de atrás en el resumen con un cambio pregunta «¿Salir sin guardar?»',
  nSeguir: 'con la pregunta abierta, otro gesto de atrás la cierra y deja el cambio; «Salir» sale sin guardar',
  nCamino: 'el gesto de atrás en elegir camino vuelve al resumen, igual',
  nForm: 'el gesto de atrás en una deuda o en el formulario vuelve al resumen, igual',
  nForzado: 'si agregar una deuda hace aparecer la elección, «‹ Atrás» y el gesto vuelven al resumen',
  nRecarga: 'recargar con un cambio vuelve al resumen y mantiene «Guardar cambios»',
  nRecargaGesto: 'después de recargar con un cambio, el gesto de atrás pregunta «¿Salir sin guardar?»',
  nSeguirPant: 'con «Lo de más» abierto, después de «Seguir aquí» el resumen queda al día: «Guardar cambios», el campo cerrado y el monto nuevo; y guarda lo mismo que la v8',
  nDoble: 'dos click() seguidos a «Listo» o a «‹ Atrás» del resumen no dan error',
  nPaso: 'lo que se abre desde el resumen no dice «Paso N de 4»',
  nPick: 'después de elegir el otro camino, «Cambiar» de «Empezás por» abre la pantalla con el camino elegido',
  nLleva: '«Listo» sale a Deudas sin aviso; «Guardar cambios» va a Deudas y sale el aviso «Tu plan está listo.»',
  nNoActua: 'con un plan que no termina o con todas las deudas en cero, «Revisar» abre el recorrido de hoy',
  nAqueAdd: 'la pantalla «¿A qué deuda fue?» sale igual que en la v8, sin «+ Agregar una deuda»',
  nAque: 'después de contestar «¿A qué deuda fue?», el botón dice «Guardar cambios» y guarda la respuesta como la v8',
  primera: 'la primera vez, Armá tu plan queda como hoy',
  nBotonPrim: 'la primera vez, el botón del formulario de la deuda dice «Guardar cambios»',
  nNivelPrim: 'la primera vez, el historial cuenta los pasos como hoy',
  nBajoAbre: 'con el pago guardado por debajo de los pagos del mes, el plan enseña el mismo «Al mes» que la v8, el botón dice «Guardar cambios» y «‹ Atrás» pregunta',
  nBajoGuarda: 'con el pago guardado por debajo de los pagos del mes, «Guardar cambios» deja guardado lo mismo que «Empezar mi plan» de la v8 y Deudas enseña lo mismo',
};

// ---------- sabotajes: [qué se rompe, la regla que tiene que fallar, 'js' o 'css', ancla, reemplazo]
const FIN = "  run();\n  try { if (enRev()) navSync(); } catch (e) {}";
const SAB = {
  1: ['la lista bota la última deuda', R.dTodas, 'js', "sig.classList.add('rv-principal');", "sig.classList.add('rv-principal'); const u = qa('.wz-item', wl).pop(); if (u) u.remove();"],
  2: ['al abrir en el resumen se pierde «lo de más»', R.pIgual, 'js', "try { wiz.step = 5; wizDir = 'none'; render();", "try { wiz.more = 0; wiz.budget = wizMins(); wiz.step = 5; wizDir = 'none'; render();"],
  3: ['«‹ Atrás» del resumen no sale', R.pAtras, 'js', "atras(sec, salir);", ""],
  4: ['«+ Agregar una deuda» de 36 px de alto', R.toques, 'css', 'min-height:52px;margin:8px 0 0;padding:0 20px', 'min-height:36px;margin:8px 0 0;padding:0 20px'],
  5: ['la capa también salta al resumen la primera vez', R.primera, 'js', "typeof S !== 'undefined' && S.planDone === true", "typeof S !== 'undefined'"],
  6: ['el título de la lista cuenta una deuda de más', R.dTit, 'js', "t('wz5_k_debts', { n: nd })", "t('wz5_k_debts', { n: nd + 1 })"],
  7: ['«Cambiar» de «Empezás por» sale aunque haya un solo camino', R.pDos, 'js', "if (em && dos) {", "if (em && wizChoice()) {"],
  8: ['«‹ Atrás» sale sin preguntar aunque haya cambios', R.pPreg, 'js', "if (!wiz._rvF || wiz._rvF === foto()) { ir(); return; }", "ir(); return;"],
  9: ['el botón sin cambios dice «Empezar mi plan», no «Listo»', R.pListo, 'js', "boton('btn wide rv-listo', t('tour_done'), salir)", "boton('btn wide rv-listo', t('wz_finish'), salir)"],
  10: ['sin ahorro no se pinta la fila «Ahorro al mes ₡0»', R.pFila0, 'js', "if (!fu && pista) {", "if (false) {"],
  11: ['en la pregunta del ahorro el botón sigue diciendo «Siguiente»', R.pVolver, 'js', "if (sg && sg.textContent !== vp) sg.textContent = vp;", ""],
  12: ['«‹ Atrás» del ahorro bota lo escrito', R.pAhGuarda, 'js', "if (wiz.step === 3 && f && String(f.value).trim() !== '') wiz.fund = numK('wFund');", ""],
  13: ['la comparación vuelve a contar los campos vacíos que agrega el formulario', R.nSinTocar, 'js', "JSON.stringify(limpio([wiz.debts", "JSON.stringify(([wiz.debts"],
  14: ['la comparación no ve «No la sé» de marcado a sin marcar', R.nCambio, 'js', "const vacio = v => v === false ||", "const vacio = v => v === false || v === true ||"],
  15: ['al revisar, el botón del formulario de la deuda sigue diciendo «Guardar cambios»', R.nBotonRev, 'js', "if (ga && ga.textContent !== vp) ga.textContent = vp;", ""],
  16: ['la primera vez, el botón del formulario de la deuda también dice «Volver a tu plan»', R.nBotonPrim, 'js', "if (wiz._rv0 && st === 1 && wiz.ret === 5 && wiz.edit != null)", "if (st === 1 && wiz.ret === 5 && wiz.edit != null)"],
  17: ['el historial vuelve a contar un nivel por paso (el resumen queda 6 niveles adentro)', R.nNivel, 'js', "window.navLevels = function () {", "window.__sinUso = function () {"],
  18: ['la consulta de los dos caminos deja una entrada en el historial', R.nEntrada, 'js', "const enResumen = !!wiz._rvP || (wiz.step === 5", "const enResumen = (wiz.step === 5"],
  19: ['el gesto de atrás en el resumen no hace nada', R.nSale, 'js', "if (wiz.step === 5) { salir(); return askOpen() ? false : undefined; }", "if (wiz.step === 5) { return false; }"],
  20: ['el gesto de atrás pregunta pero no corta el ciclo de popstate', R.nPreg, 'js', "if (wiz.step === 5) { salir(); return askOpen() ? false : undefined; }", "if (wiz.step === 5) { salir(); return; }"],
  21: ['el gesto de atrás en el ahorro y en elegir camino hace lo de la v8 (paso anterior)', R.nAhGesto, 'js', "if (wiz.step === 4 || (wiz.step === 3 && wiz._rv3)) { alResumen(); return; }", ""],
  22: ['al recargar, la capa olvida cómo estaba el plan al abrir', R.nRecarga, 'js', FIN, "  if (hayWiz()) delete wiz._rvF;\n" + FIN],
  23: ['lo que se abre desde el resumen cuenta el mismo nivel que el resumen', R.nMas, 'js', "return n + (enResumen ? 1 : 2);", "return n + 1;"],
  24: ['«Listo» guarda algo', R.pListoV8, 'js', "boton('btn wide rv-listo', t('tour_done'), salir)", "boton('btn wide rv-listo', t('tour_done'), () => { S.fund.monthly = (S.fund.monthly || 0) + 1; save(true); salir(); })"],
  25: ['con la pregunta abierta, el gesto de atrás vuelve a preguntar en vez de cerrarla', R.nSeguir, 'js', "if (!enRev() || askOpen() || sheetOpen()", "if (!enRev() || sheetOpen()"],
  26: ['cuando la elección aparece sola, «‹ Atrás» va al paso anterior de la v8', R.nForzado, 'js', "if (wiz._rv3) { alResumen(); return; } atras(sec, alResumen); }", "if (wiz._rv3) { alResumen(); return; } if (wiz._rv4) atras(sec, alResumen); }"],
  27: ['después de recargar, el historial queda con los niveles de la v8', R.nRecargaGesto, 'js', FIN, "  run();"],
  28: ['la primera vez, el historial también cuenta el resumen como un nivel', R.nNivelPrim, 'js', "hayWiz() && !!wiz._rv0 && !onb();", "hayWiz() && !onb();"],
  29: ['«Listo» también saca el aviso «Tu plan está listo.»', R.nLleva, 'js', "boton('btn wide rv-listo', t('tour_done'), salir)", "boton('btn wide rv-listo', t('tour_done'), () => { salir(); toast(t('wz_toast')); })"],
  30: ['la comparación no cuenta la respuesta a «¿A qué deuda fue?»', R.nAque, 'js', "wiz.fund, wiz.method, wiz.preTo]));", "wiz.fund, wiz.method]));"],
  31: ['«+ Agregar una deuda» se cuelga en «¿A qué deuda fue?»', R.nAqueAdd, 'js', "if (rows && !q('[data-action=wiz-pre]', sec)) rows.after(", "if (rows) rows.after("],
  32: ['la capa salta al resumen aunque la app no vaya a pintar «Empezar mi plan»', R.nNoActua, 'js', "if (!hay) { wiz = JSON.parse(como); wiz._rvX = 1; }", ""],
  33: ['con «Seguir aquí» el resumen no se vuelve a dibujar', R.nSeguirPant, 'js', "else if (wiz) { const y0 = pgY(); wizDir = 'none'; render(); pgTo(y0); }", ""],
  34: ['salir no mira si Armá tu plan sigue abierto', R.nDoble, 'js', "const salir = () => { if (!wiz) return;", "const salir = () => {"],
  35: ['lo abierto desde el resumen sigue diciendo «Paso N de 4»', R.nPaso, 'js', "if (eb) eb.classList.add('rv-fuera');", ""],
  36: ['elegir camino arranca con el camino guardado, no con el del borrador', R.nPick, 'js', "wiz.picked = 1; wiz.pick = wiz.method;", ""],
  // tercera revisión (14 nov 10:40Z): el ejemplo «bajo» y un sabotaje para cada regla que nunca se había visto fallar
  37: ['la foto se toma después de que la app sube el pago: con el pago por debajo de los pagos, el plan abre con «Listo»', R.nBajoAbre, 'js', "wiz._rvP = 1; wiz._rvF = foto();", "wiz._rvP = 1;"],
  38: ['«Tus deudas primero» se salta «Vamos paso a paso»', R.dAbre, 'js', "if (!revisa() || wiz.step !== 1 || wiz.edit != null || wiz.ret === 5 || sec.dataset.rv) return;", "if (revisa() && wiz.step === 0 && !wiz._rvS) { wiz._rvS = 1; wiz.step = 1; render(); return; } if (!revisa() || wiz.step !== 1 || wiz.edit != null || wiz.ret === 5 || sec.dataset.rv) return;"],
  39: ['«+ Agregar una deuda» corrido 70 px: se sale de la pantalla', R.fuera, 'css', 'min-height:52px;margin:8px 0 0;padding:0 20px', 'min-height:52px;margin:8px 0 0 70px;padding:0 20px'],
  40: ['«Ya anoté todas» de la lista salta al resumen', R.dYa, 'js', "sig.classList.remove('soft', 'onb-2nd');", "sig.classList.remove('soft', 'onb-2nd'); sig.addEventListener('click', () => setTimeout(() => { if (wiz) { wiz.step = 5; render(); } }, 0));"],
  41: ['«El plan primero» se queda en «Vamos paso a paso»', R.pAbre, 'js', "wizDir = 'fade'; render(); return; }", "wiz.step = 0; wizDir = 'fade'; render(); return; }"],
  42: ['«Cambiar» del ahorro abre la pregunta del pago', R.pAh, 'js', "wiz._rv3 = 1; wiz.step = 3; wizDir = 'back'; render();", "wiz._rv3 = 1; wiz.step = 2; wizDir = 'back'; render();"],
  43: ['«Volver a tu plan» del ahorro suma ₡1,000 al ahorro', R.pAhVuelve, 'js', "if (st === 4) { if (wiz._rv3) {", "if (st === 4) { if (wiz._rv3) { wiz.fund = (wiz.fund || 0) + 1000;"],
  44: ['«‹ Atrás» del ahorro hace lo de la v8 (va al paso anterior)', R.pAhAtras, 'js', "if (st === 3 && wiz._rv3) { atras(sec, alResumen);", "if (st === 3 && wiz._rv3) {"],
  45: ['cada «Cambiar» de «Empezás por» suma ₡500 al ahorro', R.pTuyo, 'js', "wiz._rv4 = 1; wiz.step = 4; wizDir = 'back'; render();", "wiz._rv4 = 1; wiz.fund = (wiz.fund || 0) + 500; wiz.step = 4; wizDir = 'back'; render();"],
  46: ['«Cambiar» de «Empezás por» abre la pregunta del pago', R.pOrden, 'js', "wiz._rv4 = 1; wiz.step = 4; wizDir = 'back'; render();", "wiz._rv4 = 1; wiz.step = 2; wizDir = 'back'; render();"],
  47: ['«‹ Atrás» de elegir camino cambia el camino', R.pOrdenVuelve, 'js', "alResumen(); return; } atras(sec, alResumen); }", "alResumen(); return; } atras(sec, () => { wiz.method = wiz.method === 'snowball' ? 'avalanche' : 'snowball'; alResumen(); }); }"],
  48: ['«+ Agregar una deuda» del resumen suma ₡500 al ahorro', R.pFormVuelve, 'js', "wiz.ret = 5; wiz.ch0 = wizChoice(); wiz.step = 1; wiz.edit = null;", "wiz.fund = (wiz.fund || 0) + 500; wiz.ret = 5; wiz.ch0 = wizChoice(); wiz.step = 1; wiz.edit = null;"],
  49: ['«Seguir aquí» bota el ahorro', R.pSeguir, 'js', "else if (wiz) { const y0 = pgY();", "else if (wiz) { wiz.fund = wiz.fund ? 0 : 7000; const y0 = pgY();"],
};
// el bloque donde vive la regla de cada sabotaje (para tanda.sh): node probar.js --bloques
const BLOQUE_DE = { deudas: [1, 6, 38, 40], 'deudas,plan': [4, 39], plan: [2, 3, 7, 8, 9, 10, 11, 12, 24, 29, 36, 41, 42, 43, 44, 45, 46, 47, 48, 49], corr: [13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 33, 34, 35], primera: [5, 16, 28], raros: [30, 31, 32, 37] };
if (process.argv.includes('--bloques')) { for (const b in BLOQUE_DE) for (const n of BLOQUE_DE[b]) console.log(n + ' ' + b); process.exit(0); }
const F = process.env.FALLA || '';
if (F) { const s = SAB[F]; if (!s) throw new Error('no hay sabotaje ' + F); const src = s[2] === 'css' ? CSS : JS;
  if (src.split(s[3]).length !== 2) throw new Error('sabotaje ' + F + ': el ancla no aparece una sola vez: ' + s[3]);
  if (s[2] === 'css') CSS = CSS.replace(s[3], () => s[4]); else JS = JS.replace(s[3], () => s[4]); }

const res = {}; for (const k in R) res[R[k]] = { bien: 0, de: 0, fallas: [] };
const ok = (k, c, d) => { if (!res[k]) throw new Error('regla sin nombre: ' + k); res[k].de++; if (c) res[k].bien++; else if (res[k].fallas.length < 3) res[k].fallas.push(d); };
const ALTO = w => w <= 320 ? 568 : w <= 390 ? 844 : 956;
// lo que se ve en Armá tu plan: textos, lo que queda fuera de pantalla, toques chicos
const leer = () => { const sec = document.querySelector('#view>section.wiz'); if (!sec) return { paso: null, textos: [], fuera: [], toques: [] };
  const vis = e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden' && e.getClientRects().length > 0 && e.checkVisibility(); };
  const textos = []; const w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const s = n.textContent.replace(/\s+/g, ' ').trim(); if (s && n.parentElement && vis(n.parentElement)) textos.push(s); }
  const W = innerWidth, fuera = [...sec.querySelectorAll('*')].filter(vis).map(e => [e, e.getBoundingClientRect()]).filter(([e, b]) => b.width > 0 && (b.left < -0.5 || b.right > W + 0.5)).map(([e]) => e.className || e.tagName).slice(0, 3);
  const toques = [...sec.querySelectorAll('button, input, summary')].filter(vis).map(e => { const b = e.getBoundingClientRect(); return [(e.className || e.id || e.tagName) + ':' + (e.innerText || '').trim().slice(0, 18), Math.round(b.width), Math.round(b.height)]; }).filter(x => x[2] < 44 && !/checkbox/.test(x[0]) && !/^wUnk/.test(x[0]));
  return { paso: wiz ? wiz.step : null, edit: wiz ? wiz.edit : null, textos, fuera, toques }; };
const L = pg => pg.evaluate('(' + leer.toString() + ')()');
const guardado = pg => pg.evaluate(() => JSON.stringify({ debts: S.debts, budget: S.budget, fund: S.fund.monthly, method: S.method, planDone: S.planDone }));
// lo guardado sin los campos vacíos (false, null, '' o que faltan) y con las llaves ordenadas: la misma idea que foto() de la capa, escrita aparte
const norm = s => { const vacio = v => v === false || v == null || v === ''; const lim = o => Array.isArray(o) ? o.map(lim) : o && typeof o === 'object' ? Object.keys(o).sort().reduce((r, k) => { if (!vacio(o[k])) r[k] = lim(o[k]); return r; }, {}) : o; return JSON.stringify(lim(JSON.parse(s))); };
const restaurar = async (pg, g) => { await pg.evaluate(a => { const o = JSON.parse(a); S.debts = o.debts; S.budget = o.budget; S.fund.monthly = o.fund; S.method = o.method; S.planDone = o.planDone; save(true); tab = 'debts'; render(); }, g); await pg.waitForTimeout(200); };
const aviso = pg => pg.evaluate(() => { const e = document.getElementById('toast'); return { tab, on: !!e && e.classList.contains('on'), txt: e ? e.textContent : '' }; });
const abrir = async pg => { await pg.evaluate(() => { tab = 'debts'; render(); wizOpen(); }); await pg.waitForTimeout(500); };
const toca = async (pg, sel) => { const hay = await pg.evaluate(s => { const b = document.querySelector(s); if (!b) return false; b.click(); return true; }, sel); await pg.waitForTimeout(450); return hay; };
const tocaDeuda = async (pg, id) => { const hay = await pg.evaluate(id => { const b = [...document.querySelectorAll('#view .wz-rows [data-action=wiz-edit5]')].find(x => x.dataset.id === id); if (!b) return false; b.click(); return true; }, id); await pg.waitForTimeout(450); return hay; };
const cerrar = async pg => { await pg.evaluate(() => { if (askOpen()) answer(false); wiz = null; try { localStorage.removeItem(KEY + '.wiz'); localStorage.removeItem(KEY + '.wizPausa'); } catch (e) {} tab = 'debts'; render(); }); await pg.waitForTimeout(250); };
const quita = (a, b) => { const r = [...a]; for (const x of b) { const i = r.indexOf(x); if (i >= 0) r.splice(i, 1); } return r; };  // a menos b, contando repeticiones
const igual = (x, y) => JSON.stringify([...x].sort()) === JSON.stringify([...y].sort());
const botones = pg => pg.evaluate(() => { const vis = e => !!e && getComputedStyle(e).display !== 'none'; const l = document.querySelector('#view .rv-listo'), f = document.querySelector('#view [data-action=wiz-finish]'); return { listo: vis(l) ? l.textContent : null, fin: vis(f) ? f.textContent : null }; });
const pregunta = pg => pg.evaluate(() => ({ wiz: !!wiz, paso: wiz ? wiz.step : null, abierta: document.getElementById('confirm').classList.contains('open'), txt: document.getElementById('confirmText').textContent, si: document.getElementById('confirmYes').textContent, no: document.getElementById('confirmNo').textContent, f: [t('set_leave_q'), t('set_leave'), t('set_stay')] }));
const esLaPregunta = q => q.wiz && q.paso === 5 && q.abierta && q.txt === q.f[0] && q.si === q.f[1] && q.no === q.f[2];
// el historial: el nivel de la entrada en que está la app (history.state.h), lo que la app dice que hay abierto (navLevels) y cuántas entradas se han creado (pushState contado)
const nivel = pg => pg.evaluate(() => ({ h: history.state && history.state.hc ? history.state.h : 0, niv: navLevels(), push: window.__push || 0 }));
const quieto = async pg => { for (let i = 0; i < 30; i++) { if (await pg.evaluate(() => typeof NAV === 'undefined' || (NAV.quiet === 0 && !NAV.pop))) return; await pg.waitForTimeout(100); } };
const contarPush = pg => pg.evaluate(() => { if (history.__cuenta) return; history.__cuenta = 1; window.__push = 0; const o = history.pushState; history.pushState = function () { window.__push++; return o.apply(history, arguments); }; });
// el botón real de Deudas («Revisar mi plan paso a paso»)
const abrirBoton = async pg => { await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(300); await quieto(pg); const n0 = await nivel(pg);
  const hay = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].filter(x => x.getClientRects().length).pop(); if (!b) return false; b.click(); return true; });
  await pg.waitForTimeout(600); await quieto(pg); return { hay, n0, n1: await nivel(pg), paso: await pg.evaluate(() => wiz ? wiz.step : null) }; };
// el gesto de atrás del teléfono (en Chromium: atrás del navegador)
const atrasTel = async pg => { const h0 = await pg.evaluate(() => (history.state && history.state.hc ? history.state.h : 0)); if (!h0) return false; /* en la base de la app un atrás más saldría de la página: no se da y la regla falla con sus datos */ await pg.goBack().catch(() => {}); await pg.waitForTimeout(550); await quieto(pg); return true; };
// escribir en un campo solo si está: si un sabotaje lo quitó, la regla falla con sus datos y la prueba sigue
const llena = async (pg, sel, v) => { if (!(await pg.evaluate(s => !!document.querySelector(s), sel))) return false; await pg.fill(sel, v); return true; };
// la v8 sin capa hasta un paso, con «Siguiente» de la app
const sigue = async (pg, paso) => { for (let i = 0; i < 8; i++) { const st = await pg.evaluate(() => wiz ? wiz.step : null); if (st === paso || st == null) break;
    await pg.evaluate(() => { const c = document.querySelector('.wiz [data-action=wiz-choose]'); if (wiz.step === 4 && c) c.click(); else wizNext(); }); await pg.waitForTimeout(450); } return L(pg); };
const v8Hasta = async (pg, paso) => { await abrir(pg); return sigue(pg, paso); };
const poner = async (p, prop) => { await h.capa(p, null); await contarPush(p);
  if (prop !== 'sin') { await p.evaluate(x => document.documentElement.setAttribute('data-reac', x), prop); await p.addStyleTag({ content: CSS }); await p.addScriptTag({ content: JS }); } };
// cuatro páginas por caso: la v8 sin capa, «Tus deudas primero» y dos de «El plan primero» (una para las reglas de siempre y otra para las de la corrección). Así los tres bloques corren a la vez
const PROPS = ['sin', 'deudas-primero', 'plan-primero', 'plan-primero-2'];
const BLOQUES = (process.env.BLOQUES || 'deudas,plan,corr,primera,raros').split(','), con = b => BLOQUES.includes(b);
const PAGS = ['sin'].concat(con('deudas') ? ['deudas-primero'] : [], con('plan') ? ['plan-primero'] : [], con('corr') ? ['plan-primero-2'] : []);
// la app pesa 5 MB: se cargan pocas páginas a la vez (CARGAS, 2 si no se dice), aunque haya más casos corriendo
const CARGAS = +(process.env.CARGAS || 2); let cargando = 0; const cola = [];
const turno = () => new Promise(r => { if (cargando < CARGAS) { cargando++; r(); } else cola.push(r); }), suelta = () => { const r = cola.shift(); if (r) r(); else cargando--; };
const paginas = async (br, w, cuales) => { const pags = {}; await Promise.all(cuales.map(async prop => { await turno(); let p; try { [, p] = await h.nuevo(br, w, ALTO(w), 'v8'); } finally { suelta(); } pags[prop] = p; await poner(p, prop.replace(/-2$/, '')); })); return pags; };

// ---------- un caso: un estado a un ancho, con sus cuatro páginas
async function caso(pags, w, st) {
  await Promise.all(Object.keys(pags).map(async k => { await h.estado(pags[k], st === 'una' || st === 'dos' ? 'base' : st, 'light');
    if (st === 'dos') await pags[k].evaluate(() => { loadDemo('split'); S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); }); // «Dos caminos distintos», ejemplo de la app: el paso 4 trae dos botones
    if (st === 'una') await pags[k].evaluate(() => { S.debts = S.debts.slice(0, 1); S.payments = S.payments.filter(p => p.debt === S.debts[0].id); save(true); });
    await pags[k].evaluate(() => { tab = 'debts'; render(); }); await pags[k].waitForTimeout(250); }));
  const id = `${st}·${w}`, p0 = pags.sin;
  const FR = await p0.evaluate(() => ({ tus: t('your_debts'), add: '+ ' + t('add_debt'), cambiar: t('r_change'), ya: t('wz_list_h'), cambio: t('wz5_change'), fin: t('wz_finish'), listo: t('tour_done'), guardar: t('wz_save_edit'), volver: t('wz_back_plan'), cancelar: t('cancel'), ahorro: t('f_fundm'), cero: money(0), m234: money(23456), m123: money(12345), m990: money(99000), toast: t('wz_toast'), eb: [t('wz1_eb'), t('wz2_eb'), t('wz3_eb'), t('wz4_eb')] }));
  const hecho = await p0.evaluate(() => S.planDone === true && S.debts.some(d => !isOnbDebt(d)));
  const A1 = await v8Hasta(p0, 1); await cerrar(p0); const A2 = await v8Hasta(p0, 2); await cerrar(p0); let N4 = 0, A5b = null; await abrir(p0); const ch = await p0.evaluate(() => wizChoice()); await cerrar(p0);
  if (ch) { await v8Hasta(p0, 4); N4 = await p0.evaluate(() => wiz && wiz.step === 4 ? document.querySelectorAll('#view [data-action=wiz-choose]').length : 0);
    if (N4 > 1) { await p0.evaluate(() => document.querySelectorAll('#view [data-action=wiz-choose]')[1].click()); await p0.waitForTimeout(450); A5b = await L(p0); } await cerrar(p0); }
  // el historial de la v8 sin capa al tocar el botón de Deudas (un nivel: «Vamos paso a paso») y lo guardado antes y después de «Empezar mi plan» sin cambiar nada
  const o0 = await abrirBoton(p0); await cerrar(p0);
  const A5 = await v8Hasta(p0, 5); const G0 = await guardado(p0);
  await p0.evaluate(() => wizFinish()); await p0.waitForTimeout(500); const GV8 = await guardado(p0);
  // tocar una deuda en el paso 1 de la v8, y lo que guarda la v8 con el ahorro cambiado a 12,345 (para comparar con las capas)
  await p0.evaluate(() => { tab = 'debts'; render(); wizOpen(); wizNext(); }); await p0.waitForTimeout(400); await toca(p0, '#view .wz-ed'); const E0 = await L(p0); await cerrar(p0);
  await abrir(p0); await sigue(p0, 3); const en3 = await p0.evaluate(() => !!wiz && wiz.step === 3 && !!document.getElementById('wFund')); if (en3) { await llena(p0, '#wFund', '12345'); await sigue(p0, 5); await p0.evaluate(() => wizFinish()); await p0.waitForTimeout(400); } const GV8b = await guardado(p0); if (await p0.evaluate(() => !!wiz)) await cerrar(p0);
  await restaurar(p0, G0); await abrir(p0); await sigue(p0, 5); let GV8m = null; if (await toca(p0, '#view [data-action=wiz-more5]') && await p0.evaluate(() => !!document.getElementById('wMore5'))) { await llena(p0, '#wMore5', '99000'); await p0.evaluate(() => wizFinish()); await p0.waitForTimeout(400); GV8m = await guardado(p0); } if (await p0.evaluate(() => !!wiz)) await cerrar(p0);
  if (!hecho) return; /* los seis ejemplos traen plan hecho; «la primera vez» tiene su bloque */
  // ---------- «Tus deudas primero»
  const bloqueDeudas = async () => { const p = pags['deudas-primero']; await abrir(p); const B0 = await L(p); ok(R.dAbre, B0.paso === 0, { id, paso: B0.paso });
    await p.evaluate(() => wizNext()); await p.waitForTimeout(450); const B = await L(p);
    const deudas = A1.textos.filter(x => / · \D?[\d.,\s]+$/.test(x)); const tit = await p0.evaluate(n => n === 1 ? t('wz5_k_debt_one') : t('wz5_k_debts', { n }), deudas.length);
    const nuevos = quita(B.textos, A1.textos.concat([tit, FR.add])).filter(x => !A1.textos.some(y => y.includes(x))); ok(R.dNada, nuevos.length === 0, { id, nuevos: nuevos.slice(0, 5) });
    const h1 = await p.evaluate(() => document.querySelector('#view>section.wiz h1').textContent.trim()); ok(R.dTit, h1 === tit && deudas.length > 0, { id, h1, tit });
    ok(R.dTodas, deudas.length > 0 && deudas.every(d => { const i = d.lastIndexOf(' · '); return B.textos.includes(d.slice(0, i)) && B.textos.includes(d.slice(i + 3)); }), { id, deudas, lista: B.textos.slice(0, 14) });
    ok(R.fuera, B.fuera.length === 0, { id, donde: 'lista', fuera: B.fuera }); ok(R.toques, B.toques.length === 0, { id, donde: 'lista', toques: B.toques });
    await toca(p, '#view .wz-ed'); const E = await L(p);
    ok(R.dToca, E.edit === 0 && JSON.stringify(E.textos) === JSON.stringify(E0.textos), { id, capa: E.textos.slice(0, 6), v8: E0.textos.slice(0, 6) });
    await toca(p, '#view [data-action=wiz-cancel-edit]'); const hay = await toca(p, '#view .rv-add'); const Fm = await L(p);
    ok(R.agrega, hay && JSON.stringify(Fm.textos) === JSON.stringify(A1.textos), { id, hay, capa: Fm.textos.slice(0, 8), v8: A1.textos.slice(0, 8) });
    ok(R.fuera, Fm.fuera.length === 0, { id, donde: 'formulario', fuera: Fm.fuera });
    await cerrar(p); await abrir(p); await p.evaluate(() => wizNext()); await p.waitForTimeout(400); await toca(p, '#view [data-action=wiz-next]'); const S2 = await L(p);
    ok(R.dYa, S2.paso === A2.paso && JSON.stringify(S2.textos) === JSON.stringify(A2.textos), { id, paso: S2.paso, v8: A2.paso }); await cerrar(p); };
  // ---------- «El plan primero»: las reglas de siempre
  const sinAh = !A5.textos.includes(FR.ahorro);
  const bloquePlan = async () => { const p = pags['plan-primero']; const antes = await guardado(p); await abrir(p); const B = await L(p);
    ok(R.pAbre, B.paso === 5, { id, paso: B.paso });
    // lo único que la capa agrega y quita en el resumen, contado: un «Cambiar» del ahorro, otro si hay dos caminos, «+ Agregar una deuda», «Listo»; sin ahorro, la fila «Ahorro al mes ₡0». Salen «Podés cambiarlo en Deudas.» y «Empezar mi plan»
    const mas = (sinAh ? [FR.ahorro, FR.cero] : []).concat([FR.cambiar, FR.add], N4 > 1 ? [FR.cambiar] : []);
    const sobran = quita(B.textos, A5.textos), faltan = quita(A5.textos, B.textos);
    ok(R.pIgual, igual(sobran, mas.concat([FR.listo])) && igual(faltan, [FR.cambio, FR.fin]), { id, sobran: sobran.slice(0, 6), faltan: faltan.slice(0, 6) });
    ok(R.fuera, B.fuera.length === 0, { id, donde: 'resumen', fuera: B.fuera }); ok(R.toques, B.toques.length === 0, { id, donde: 'resumen', toques: B.toques });
    if (sinAh) { const fila = await p.evaluate(() => { const f = document.querySelector('#view .wz-fund'); if (!f) return null; const x = s => (f.querySelector(s) || { textContent: '' }).textContent.trim(); return { k: x('.wz-k'), v: x('.wz-v'), c: x('.rv-cambiar') }; });
      ok(R.pFila0, !!fila && fila.k === FR.ahorro && fila.v === FR.cero && fila.c === FR.cambiar, { id, fila }); }
    const T5 = JSON.stringify(B.textos);
    if (await toca(p, '#view .wz-fund .rv-cambiar')) { const a = await L(p); ok(R.pAh, a.paso === 3, { id, paso: a.paso }); ok(R.pVolver, a.textos.includes(FR.volver), { id, t: a.textos.slice(-4) }); await toca(p, '#view [data-action=wiz-next]'); const b = await L(p); ok(R.pAhVuelve, b.paso === 5 && JSON.stringify(b.textos) === T5, { id, paso: b.paso });
      await toca(p, '#view .wz-fund .rv-cambiar'); await toca(p, '#view .onb-back'); const c = await L(p); ok(R.pAhAtras, c.paso === 5 && JSON.stringify(c.textos) === T5, { id, paso: c.paso }); }
    const hayC = await p.evaluate(() => !!document.querySelector('#view .wz-starts .rv-cambiar')); ok(R.pDos, hayC === (N4 > 1), { id, hayC, N4 });
    if (hayC && A5b) { await toca(p, '#view .wz-starts .rv-cambiar'); await p.evaluate(() => document.querySelectorAll('#view [data-action=wiz-choose]')[1].click()); await p.waitForTimeout(450); const o = await L(p);
      const so = quita(o.textos, A5b.textos), fa = quita(A5b.textos, o.textos);
      ok(R.pOtro, o.paso === 5 && igual(so, mas.concat([FR.guardar])) && igual(fa, [FR.cambio, FR.fin]), { id, paso: o.paso, sobran: so.slice(0, 6), faltan: fa.slice(0, 6) });
      await toca(p, '#view .wz-starts .rv-cambiar'); const pk = await p.evaluate(() => { const sec = document.querySelector('#view>section.wiz'), b = document.querySelector('#view [data-action=wiz-choose]'); return { paso: wiz.step, pick: sec.dataset.pick, m0: b ? b.dataset.m : null, borrador: wiz.method, guardado: S.method }; });
      ok(R.nPick, pk.paso === 4 && pk.pick === pk.borrador && pk.m0 === pk.borrador && pk.borrador !== pk.guardado, { id, pk });
      await p.evaluate(() => [...document.querySelectorAll('#view [data-action=wiz-choose]')].find(b => b.dataset.m === S.method).click()); await p.waitForTimeout(450); const v = await L(p);
      ok(R.pTuyo, v.paso === 5 && JSON.stringify(v.textos) === T5, { id, paso: v.paso }); }
    if (await toca(p, '#view .wz-starts .rv-cambiar')) { const a = await L(p); ok(R.pOrden, a.paso === 4, { id, paso: a.paso }); await toca(p, '#view .onb-back'); const b = await L(p); ok(R.pOrdenVuelve, b.paso === 5 && JSON.stringify(b.textos) === T5, { id, paso: b.paso }); }
    { const hay = await toca(p, '#view .wz-rows + .rv-add'); const a = await L(p); ok(R.agrega, hay && a.paso === 1 && JSON.stringify(a.textos) === JSON.stringify(quita(A1.textos, [FR.eb[0]])) && A1.textos.includes(FR.eb[0]), { id, hay, paso: a.paso, capa: a.textos.slice(0, 6) }); // el formulario de hoy, sin el renglón «Paso 1 de 4 · Tus deudas»
      await toca(p, '#view [data-action=wiz-next]'); const b = await L(p); ok(R.pFormVuelve, b.paso === 5 && JSON.stringify(b.textos) === T5, { id, paso: b.paso }); }
    await toca(p, '#view .onb-back'); const fin = await p.evaluate(() => wiz === null); const despues = await guardado(p); ok(R.pAtras, fin && despues === antes, { id, fin, igual: despues === antes });
    if (!fin) await cerrar(p);
    // con un cambio sin guardar, «‹ Atrás» pregunta antes de salir (la pregunta de Ajustes)
    await abrir(p); if (await toca(p, '#view .wz-fund .rv-cambiar')) { await llena(p, '#wFund', '12345'); await toca(p, '#view [data-action=wiz-next]'); const r0 = await L(p); await toca(p, '#view .onb-back');
      const q1 = await pregunta(p);
      ok(R.pPreg, r0.paso === 5 && esLaPregunta(q1), { id, paso: r0.paso, q1 });
      if (q1.abierta) { await toca(p, '#confirmNo'); const r1 = await L(p); ok(R.pSeguir, r1.paso === 5 && JSON.stringify(r1.textos) === JSON.stringify(r0.textos), { id, paso: r1.paso });
        await toca(p, '#view .onb-back'); await toca(p, '#confirmYes'); }
      const f2 = await p.evaluate(() => wiz === null), g2 = await guardado(p); ok(R.pSalir, f2 && g2 === antes, { id, f2, igual: g2 === antes }); }
    if (await p.evaluate(() => !!wiz)) await cerrar(p);
    const preg = async () => { await toca(p, '#view .onb-back'); const r = await p.evaluate(() => !!wiz && document.getElementById('confirm').classList.contains('open')); if (r) await toca(p, '#confirmYes'); const f = await p.evaluate(() => wiz === null); if (!f) await cerrar(p); return r && f && (await guardado(p)) === antes; };
    // «‹ Atrás» en el ahorro guarda lo escrito, como hoy; después el resumen pregunta
    await abrir(p); await toca(p, '#view .wz-fund .rv-cambiar'); await llena(p, '#wFund', '23456'); await toca(p, '#view .onb-back'); { const r = await L(p); ok(R.pAhGuarda, r.paso === 5 && r.textos.includes(FR.m234), { id, paso: r.paso }); ok(R.pAhPreg, await preg(), { id }); }
    // «Lo de más» escrito en el mismo lugar, con el campo todavía abierto
    await abrir(p); if (await toca(p, '#view [data-action=wiz-more5]')) { const hayF = await p.evaluate(() => !!document.getElementById('wMore5')); if (hayF) { await llena(p, '#wMore5', '99000'); ok(R.pMas, await preg(), { id }); } else await cerrar(p); } else await cerrar(p);
    // una deuda editada desde el resumen
    await abrir(p); if (await toca(p, '#view .wz-rows [data-action=wiz-edit5]')) { await llena(p, '#wName', 'Otra'); await toca(p, '#view [data-action=wiz-add]'); const r = await L(p); if (r.paso === 4) await p.evaluate(() => document.querySelector('#view [data-action=wiz-choose]').click()), await p.waitForTimeout(450); ok(R.pDeudaPreg, await preg(), { id, paso: r.paso }); } else await cerrar(p);
    // el botón de abajo: «Listo» sin cambios, «Guardar cambios» con un cambio
    await abrir(p); const bt = await botones(p);
    await toca(p, '#view .rv-listo'); const fl = await p.evaluate(() => wiz === null), gl = await guardado(p), avL = await aviso(p); ok(R.pListo, bt.listo === FR.listo && !bt.fin && fl && gl === antes, { id, bt, fl, igual: gl === antes }); if (!fl) await cerrar(p);
    // «Listo» no guarda. La v8, con «Empezar mi plan» sin cambiar nada, guarda lo mismo salvo campos vacíos (onb:false). G0: lo guardado en la v8 antes de terminar; GV8: después
    ok(R.pListoV8, fl && G0 === antes && norm(gl) === norm(GV8), { id, fl, parten: G0 === antes, capa: norm(gl).slice(0, 200), v8: norm(GV8).slice(0, 200) });
    await abrir(p); await toca(p, '#view .wz-fund .rv-cambiar'); await llena(p, '#wFund', '12345'); await toca(p, '#view [data-action=wiz-next]'); const bg = await botones(p);
    await toca(p, '#view [data-action=wiz-finish]'); await p.waitForTimeout(300); const GC = await guardado(p), avG = await aviso(p);
    ok(R.nLleva, fl && avL.tab === 'debts' && !(avL.on && avL.txt === FR.toast) && avG.tab === 'debts' && avG.on && avG.txt === FR.toast, { id, listo: avL, guardar: avG });
    ok(R.pGuardar, en3 && bg.fin === FR.guardar && !bg.listo && GC === GV8b && GC !== antes, { id, en3, bg, capa: GC.slice(0, 160), v8: GV8b.slice(0, 160) }); if (await p.evaluate(() => !!wiz)) await cerrar(p);
  };
  // ---------- «El plan primero»: las reglas de la corrección del 14 nov 08:00Z, en su propia página
  const bloqueCorreccion = async () => { const p = pags['plan-primero-2']; const antes2 = await guardado(p);
    await abrir(p); const T5 = JSON.stringify((await L(p)).textos), hayC = await p.evaluate(() => !!document.querySelector('#view .wz-starts .rv-cambiar')); await cerrar(p);
    // (2) abrir cada deuda y cerrarla con el botón del formulario, sin tocar nada: sigue «Listo» y «‹ Atrás» no pregunta. (3) Ese botón dice «Volver a tu plan»
    { await abrir(p); const ids = await p.evaluate(() => [...document.querySelectorAll('#view .wz-rows [data-action=wiz-edit5]')].map(b => b.dataset.id)); let bien = ids.length > 0; const det = [];
      for (const d of ids) { await tocaDeuda(p, d); const bf = await p.evaluate(() => { const x = s => (document.querySelector(s) || { textContent: '' }).textContent.trim(); return { a: x('#view [data-action=wiz-add]'), c: x('#view [data-action=wiz-cancel-edit]'), paso: wiz ? wiz.step : null }; });
        ok(R.nBotonRev, bf.paso === 1 && bf.a === FR.volver && bf.c === FR.cancelar, { id, deuda: d, bf });
        await toca(p, '#view [data-action=wiz-add]'); const r = await L(p), b = await botones(p); if (!(r.paso === 5 && b.listo === FR.listo && !b.fin && JSON.stringify(r.textos) === T5)) { bien = false; det.push({ deuda: d, paso: r.paso, b }); } }
      await toca(p, '#view .onb-back'); const q = await p.evaluate(() => ({ fuera: wiz === null, abierta: askOpen() })); if (!q.fuera) await cerrar(p);
      ok(R.nSinTocar, bien && q.fuera && !q.abierta && (await guardado(p)) === antes2, { id, deudas: ids.length, det: det.slice(0, 2), q }); }
    // (1) el historial. Desde el botón real de Deudas: un nivel y una entrada, como la v8 (que abre «Vamos paso a paso»); el gesto de atrás sale
    { const o1 = await abrirBoton(p);
      ok(R.nNivel, o1.hay && o1.paso === 5 && o1.n1.h - o1.n0.h === 1 && o1.n1.niv - o1.n0.niv === 1 && o0.hay && o0.n1.h - o0.n0.h === 1, { id, capa: o1, v8: o0 });
      ok(R.nEntrada, o1.hay && o1.n1.push - o1.n0.push === 1 && o0.n1.push - o0.n0.push === 1, { id, capa: o1.n1.push - o1.n0.push, v8: o0.n1.push - o0.n0.push, dosCaminos: N4 > 1 });
      await atrasTel(p); const s = await p.evaluate(() => ({ fuera: wiz === null, tab, abierta: askOpen() })), n = await nivel(p);
      ok(R.nSale, s.fuera && s.tab === 'debts' && !s.abierta && n.h === o1.n0.h && (await guardado(p)) === antes2, { id, s, h: n.h, h0: o1.n0.h }); if (!s.fuera) await cerrar(p); }
    // lo que se abre desde el resumen es un nivel más, y el gesto de atrás hace lo mismo que su «‹ Atrás»
    { const o = await abrirBoton(p), b0 = o.n1, sub = {};
      const conPaso = async () => { const r = await L(p); return r.textos.some(x => FR.eb.includes(x)) || !r.textos.length; }, pasos = {};
      if (await toca(p, '#view .wz-fund .rv-cambiar')) { sub.ahorro = (await nivel(p)).h - b0.h; pasos.ahorro = await conPaso(); await llena(p, '#wFund', '23456'); await atrasTel(p); const r = await L(p), n = await nivel(p);
        ok(R.nAhGesto, r.paso === 5 && r.textos.includes(FR.m234) && n.h === b0.h, { id, paso: r.paso, h: n.h, h0: b0.h });
        const r0 = await L(p); await atrasTel(p); const q1 = await pregunta(p);
        ok(R.nPreg, r0.paso === 5 && esLaPregunta(q1), { id, paso: r0.paso, q1 });
        await atrasTel(p); const q2 = await pregunta(p), r1 = await L(p); await atrasTel(p); const q3 = await pregunta(p); if (q3.abierta) await toca(p, '#confirmYes'); await quieto(p);
        const f = await p.evaluate(() => wiz === null), n3 = await nivel(p);
        ok(R.nSeguir, esLaPregunta(q1) && !q2.abierta && q2.paso === 5 && JSON.stringify(r1.textos) === JSON.stringify(r0.textos) && esLaPregunta(q3) && f && n3.h === o.n0.h && (await guardado(p)) === antes2, { id, q2: { abierta: q2.abierta, paso: q2.paso }, q3: { abierta: q3.abierta }, f, h: n3.h, h0: o.n0.h });
        if (!f) await cerrar(p); } else await cerrar(p);
      await abrir(p); await quieto(p); const b1 = await nivel(p);
      if (await toca(p, '#view .wz-starts .rv-cambiar')) { sub.camino = (await nivel(p)).h - b1.h; pasos.camino = await conPaso(); await atrasTel(p); const r = await L(p), n = await nivel(p); ok(R.nCamino, r.paso === 5 && JSON.stringify(r.textos) === T5 && n.h === b1.h, { id, paso: r.paso, h: n.h, h0: b1.h }); }
      const d0 = await p.evaluate(() => (document.querySelector('#view .wz-rows [data-action=wiz-edit5]') || { dataset: {} }).dataset.id || null); let bienF = true; const detF = {};
      if (d0 && await tocaDeuda(p, d0)) { sub.deuda = (await nivel(p)).h - b1.h; pasos.deuda = await conPaso(); await atrasTel(p); const r = await L(p), n = await nivel(p); detF.deuda = { paso: r.paso, h: n.h }; if (!(r.paso === 5 && JSON.stringify(r.textos) === T5 && n.h === b1.h)) bienF = false; } else bienF = false;
      if (await toca(p, '#view .wz-rows + .rv-add')) { sub.agregar = (await nivel(p)).h - b1.h; pasos.agregar = await conPaso(); await atrasTel(p); const r = await L(p), n = await nivel(p); detF.agregar = { paso: r.paso, h: n.h }; if (!(r.paso === 5 && JSON.stringify(r.textos) === T5 && n.h === b1.h)) bienF = false; } else bienF = false;
      ok(R.nForm, bienF, { id, detF, h0: b1.h });
      ok(R.nMas, sub.ahorro === 1 && sub.deuda === 1 && sub.agregar === 1 && (sub.camino === undefined ? !hayC : sub.camino === 1), { id, sub, hayC });
      ok(R.nPaso, pasos.ahorro === false && pasos.deuda === false && pasos.agregar === false && (pasos.camino === undefined ? !hayC : pasos.camino === false) && JSON.parse(T5).length > 0, { id, pasos, hayC });
      await cerrar(p); }
    // «Lo de más» con el campo abierto: el botón de abajo (todavía «Listo») o «‹ Atrás» preguntan; con «Seguir aquí» el resumen se dibuja otra vez
    { const tras = async sel => { await abrir(p); let hayF = false; if (await toca(p, '#view [data-action=wiz-more5]')) hayF = await p.evaluate(() => !!document.getElementById('wMore5')); if (!hayF) return null; await llena(p, '#wMore5', '99000'); await toca(p, sel);
        const q = await pregunta(p); if (q.abierta) await toca(p, '#confirmNo'); const r = await L(p), b = await botones(p), x = await p.evaluate(() => ({ campo: !!document.getElementById('wMore5'), alMes: wiz ? money(wiz.budget) : null, bien: !!wiz && Math.abs(wiz.budget - (wizMins() + 99000)) < .005 }));
        return { q: esLaPregunta(q), paso: r.paso, b, campo: x.campo, bien: x.bien, sale: r.textos.includes(x.alMes) && r.textos.includes(FR.m990) }; };
      const bueno = v => !!v && v.q && v.paso === 5 && v.b.fin === FR.guardar && !v.b.listo && !v.campo && v.bien && v.sale;
      const v1 = await tras('#view .rv-listo'); let GCm = null; if (v1) { await toca(p, '#view [data-action=wiz-finish]'); await p.waitForTimeout(300); GCm = await guardado(p); } if (await p.evaluate(() => !!wiz)) await cerrar(p); await restaurar(p, antes2);
      const v2 = await tras('#view .onb-back'); await cerrar(p);
      ok(R.nSeguirPant, bueno(v1) && bueno(v2) && !!GV8m && GCm === GV8m && GCm !== antes2, { id, listo: v1, atras: v2, guarda: GCm === GV8m, capa: (GCm || '').slice(-90), v8: (GV8m || '').slice(-90) }); }
    // dos click() seguidos al mismo botón (no dos toques: el segundo cae cuando Armá tu plan ya se cerró)
    { const e0 = p._err.length; let f = true; for (const sel of ['#view .rv-listo', '#view .onb-back']) { await abrir(p); await p.evaluate(s => { const b = document.querySelector(s); b.click(); b.click(); }, sel); await p.waitForTimeout(350); if (!(await p.evaluate(() => wiz === null))) { f = false; await cerrar(p); } }
      ok(R.nDoble, f && p._err.length === e0, { id, f, errores: p._err.slice(e0, e0 + 2) }); }
    // un cambio de verdad en una deuda sí cuenta: el botón de abajo pasa a «Guardar cambios»
    { await abrir(p); const info = await p.evaluate(() => { const d = wiz.debts.find(d => debtType(d) !== 'cuotas' && d.balance > 0 && !d.aprUnknown && [...document.querySelectorAll('#view .wz-rows [data-action=wiz-edit5]')].some(b => b.dataset.id === d.id)); return d ? { id: d.id, bal: d.balance, apr: d.apr, min: d.min } : null; }); await cerrar(p);
      const cambia = async (que, fn) => { await abrir(p); const hay = await tocaDeuda(p, info.id); if (hay) await fn(); await toca(p, '#view [data-action=wiz-add]'); let r = await L(p); const err = await p.evaluate(() => (document.getElementById('wErr') || { textContent: '' }).textContent);
        if (r.paso === 4) { await p.evaluate(() => document.querySelector('#view [data-action=wiz-choose]').click()); await p.waitForTimeout(450); r = await L(p); }
        const b = await botones(p); ok(R.nCambio, hay && r.paso === 5 && b.fin === FR.guardar && !b.listo, { id, cambio: que, hay, paso: r.paso, b, err }); await cerrar(p); };
      if (info) { await cambia('nombre', () => llena(p, '#wName', 'Otra')); await cambia('saldo', () => llena(p, '#wBal', String(Math.round(info.bal) + 1000)));
        await cambia('tasa', () => llena(p, '#wApr', String(Math.round(info.apr) + 1))); await cambia('pago', () => llena(p, '#wMin', String(Math.round(info.min) + 1000)));
        // «No la sé» de marcado a sin marcar, con la misma tasa: lo único que cambia es aprUnknown de true a false
        await p.evaluate(i => { S.debts.find(d => d.id === i).aprUnknown = true; save(true); }, info.id);
        await cambia('«No la sé» quitado', async () => { await p.evaluate(() => { const u = document.getElementById('wUnk'); if (u.checked) u.click(); }); await llena(p, '#wApr', String(info.apr)); });
        await p.evaluate(a => { S.debts = JSON.parse(a).debts; save(true); tab = 'debts'; render(); }, antes2); await p.waitForTimeout(200);
      } else ok(R.nCambio, false, { id, info: 'no hay una deuda con tasa en la lista' }); }
    // sin dos deudas con interés no hay elección; agregar una segunda la hace aparecer sola. «‹ Atrás» y el gesto vuelven al resumen (antes iban a los pasos de la v8)
    if (!ch) { const forzar = async () => { await abrir(p); await toca(p, '#view .wz-rows + .rv-add'); await llena(p, '#wName', 'Tarjeta dos'); await llena(p, '#wBal', '500000'); await llena(p, '#wApr', '30'); await llena(p, '#wMin', '25000'); await llena(p, '#wDue', '15'); await toca(p, '#view [data-action=wiz-next]'); return L(p); };
      const f1 = await forzar(); await toca(p, '#view .onb-back'); const r1 = await L(p), b1 = await botones(p); await cerrar(p);
      const f2 = await forzar(); await atrasTel(p); const r2 = await L(p), b2 = await botones(p); await cerrar(p);
      ok(R.nForzado, f1.paso === 4 && r1.paso === 5 && b1.fin === FR.guardar && f2.paso === 4 && r2.paso === 5 && b2.fin === FR.guardar, { id, boton: [f1.paso, r1.paso, b1.fin], gesto: [f2.paso, r2.paso, b2.fin] }); }
    // recargar con un cambio sin guardar (al final: la página se carga otra vez y la capa se inyecta otra vez, como hace el arnés al abrir)
    { await abrir(p); await toca(p, '#view .wz-fund .rv-cambiar'); await llena(p, '#wFund', '12345'); await toca(p, '#view [data-action=wiz-next]'); const a0 = await botones(p);
      await p.reload(); await p.waitForTimeout(2200); await poner(p, 'plan-primero'); await p.waitForTimeout(600); await quieto(p);
      const r = await L(p), b = await botones(p), at = await p.evaluate(() => { const x = document.querySelector('#view .onb-back'); return x ? { rv: x.dataset.rv || null, act: x.getAttribute('data-action') } : null; });
      ok(R.nRecarga, a0.fin === FR.guardar && r.paso === 5 && b.fin === FR.guardar && !b.listo && r.textos.includes(FR.m123) && !!at && at.rv === '1' && !at.act, { id, antes: a0, paso: r.paso, b, at });
      await atrasTel(p); const q = await pregunta(p); ok(R.nRecargaGesto, esLaPregunta(q), { id, q: { wiz: q.wiz, paso: q.paso, abierta: q.abierta, txt: q.txt } });
      await cerrar(p); }
  };
  await Promise.all([con('deudas') ? bloqueDeudas() : null, con('plan') ? bloquePlan() : null, con('corr') ? bloqueCorreccion() : null]);
}
// ---------- estados raros, puestos a mano sobre el ejemplo base (los de la prueba adversarial del recorrido)
async function raros(pags, w) {
  const p0 = pags.sin, p = pags['plan-primero'];
  const poner2 = async (fn) => { for (const x of [p0, p]) { await h.estado(x, 'base', 'light'); await x.evaluate(fn); await x.evaluate(() => { save(true); tab = 'debts'; render(); }); await x.waitForTimeout(250); } };
  const FR = await p0.evaluate(() => ({ add: '+ ' + t('add_debt'), guardar: t('wz_save_edit') }));
  const capa = pg => pg.evaluate(() => ({ listo: !!document.querySelector('#view .rv-listo'), add: !!document.querySelector('#view .rv-add'), cambiar: !!document.querySelector('#view .rv-cambiar') }));
  // plan que no termina (la tarjeta en ₡9,000,000 al 48 % y el pago en los mínimos) y todas las deudas en ₡0: la app no pinta «Empezar mi plan» en el resumen, así que la capa no actúa
  for (const [st, fn, pasos] of [['no termina', () => { const d = S.debts[0]; d.balance = 9000000; d.apr = 48; S.budget = S.debts.reduce((a, x) => a + dueMin(x), 0); }, 3], ['en cero', () => { S.debts.forEach(d => { d.balance = 0; }); }, 1]]) {
    await poner2(fn); const sec = async pg => { const o = await abrirBoton(pg), T = [await L(pg)]; for (let i = 0; i < pasos; i++) { await pg.evaluate(() => wizNext()); await pg.waitForTimeout(450); T.push(await L(pg)); } return { o, T, c: await capa(pg) }; };
    const A = await sec(p0), B = await sec(p); await cerrar(p0); await cerrar(p);
    ok(R.nNoActua, A.o.hay && B.o.hay && A.T[0].paso === 0 && JSON.stringify(B.T.map(x => [x.paso, x.textos])) === JSON.stringify(A.T.map(x => [x.paso, x.textos])) && B.o.n1.h - B.o.n0.h === A.o.n1.h - A.o.n0.h && !B.c.listo && !B.c.add && !B.c.cambiar,
      { id: `${st}·${w}`, v8: A.T.map(x => x.paso), capa: B.T.map(x => x.paso), c: B.c, t: B.T[0].textos.slice(0, 4) }); }
  // «¿A qué deuda fue?»: un pago de este mes, de antes del plan, a una deuda que ya no está
  { await poner2(() => { S.payments.push({ id: 'pX', debt: 'onbvieja', name: 'Todas mis deudas', date: '2026-11-03', total: 150000, interest: 0, ins: 0, pre: 1 }); });
    const G = pg => pg.evaluate(() => JSON.stringify({ debts: S.debts, budget: S.budget, fund: S.fund.monthly, method: S.method, to: S.payments.map(x => x.to || null) }));
    const pre = pg => pg.evaluate(() => document.querySelectorAll('#view [data-action=wiz-pre]').length);
    const antes = await G(p); await abrir(p0); const Aq = await sigue(p0, 5), n0 = await pre(p0); await toca(p0, '#view [data-action=wiz-pre]'); await p0.evaluate(() => wizFinish()); await p0.waitForTimeout(400); const G0 = await G(p0);
    await abrir(p); const Bq = await L(p), n1 = await pre(p), c = await capa(p);
    ok(R.nAqueAdd, n0 > 1 && n1 === n0 && Bq.paso === 5 && !c.add && JSON.stringify(Bq.textos) === JSON.stringify(Aq.textos), { id: `¿a qué deuda fue?·${w}`, v8: n0, capa: n1, c, t: Bq.textos.slice(0, 8) });
    await toca(p, '#view [data-action=wiz-pre]'); const r = await L(p), b = await botones(p); await toca(p, '#view [data-action=wiz-finish]'); await p.waitForTimeout(300); const G1 = await G(p);
    ok(R.nAque, r.paso === 5 && b.fin === FR.guardar && !b.listo && G1 === G0 && G1 !== antes && /"to":\[.*"d/.test(G1), { id: `¿a qué deuda fue?·${w}`, paso: r.paso, b, igual: G1 === G0, to: G1.slice(-60), v8: G0.slice(-60) });
    if (await p.evaluate(() => !!wiz)) await cerrar(p); }
  // «bajo»: el pago guardado quedó por debajo de los pagos del mes (se llega con acciones de la app: plata extra, «Cambiar mi pago» con lo de más en 0 y «Deshacer el último pago»).
  // Al dibujar el resumen la app sube «Al mes» a los pagos. Ningún número puede diferir entre pantallas: el plan abre con «Guardar cambios» y guarda lo que enseña, como «Empezar mi plan» de la v8.
  { await poner2(() => { S.budget = S.debts.reduce((a, x) => a + dueMin(x), 0) - 40000; });
    const nums = await p.evaluate(() => ({ bajo: money(S.budget), mins: money(S.debts.reduce((a, x) => a + dueMin(x), 0)) }));
    const vista = pg => pg.evaluate(() => document.getElementById('view').innerText);
    const antes = await guardado(p);
    await abrir(p0); const A5 = await sigue(p0, 5); await p0.evaluate(() => wizFinish()); await p0.waitForTimeout(400); const G0 = await guardado(p0), DV = await vista(p0);
    await abrir(p); const B5 = await L(p), b = await botones(p); await toca(p, '#view .onb-back'); const q1 = await pregunta(p); if (q1.abierta) await toca(p, '#confirmNo');
    ok(R.nBajoAbre, B5.paso === 5 && B5.textos.includes(nums.mins) && A5.textos.includes(nums.mins) && !B5.textos.includes(nums.bajo) && b.fin === FR.guardar && !b.listo && esLaPregunta(q1), { id: `bajo·${w}`, paso: B5.paso, nums, b, preg: q1.abierta });
    await toca(p, '#view [data-action=wiz-finish]'); await p.waitForTimeout(400); const G1 = await guardado(p), DC = await vista(p);
    ok(R.nBajoGuarda, G1 === G0 && G1 !== antes && DC === DV && DC.includes(nums.mins) && !DC.includes(nums.bajo), { id: `bajo·${w}`, igual: G1 === G0, cambio: G1 !== antes, deudasIgual: DC === DV, enDeudas: [DC.includes(nums.mins), DC.includes(nums.bajo)] });
    if (await p.evaluate(() => !!wiz)) await cerrar(p); }
}
// ---------- la primera vez (sin plan hecho): las dos propuestas dejan Armá tu plan como hoy
async function primera(pags, w) {
  const p0 = pags.sin, ini = async p => { await h.estado(p, 'base', 'light'); await p.evaluate(() => { S.planDone = false; save(true); tab = 'debts'; render(); }); await p.waitForTimeout(250); };
  // en el paso 5, tocar una deuda: qué dice el botón del formulario y en qué nivel del historial está el resumen
  const hasta5 = async p => { const n0 = await nivel(p); await sigue(p, 5); const n5 = await nivel(p), paso = await p.evaluate(() => wiz ? wiz.step : null); await toca(p, '#view .wz-rows [data-action=wiz-edit5]');
    const bf = await p.evaluate(() => (document.querySelector('#view [data-action=wiz-add]') || { textContent: '' }).textContent.trim()); return { paso, sube: n5.h - n0.h, bf }; };
  await ini(p0); const FR = await p0.evaluate(() => ({ guardar: t('wz_save_edit') })); await abrir(p0); const A0 = await L(p0); await p0.evaluate(() => wizNext()); await p0.waitForTimeout(400); const A1 = await L(p0); const V = await hasta5(p0); await cerrar(p0);
  for (const prop of ['deudas-primero', 'plan-primero']) { const p = pags[prop]; await ini(p); await abrir(p); const B0 = await L(p); await p.evaluate(() => wizNext()); await p.waitForTimeout(400); const B1 = await L(p);
    ok(R.primera, B0.paso === 0 && JSON.stringify(B0.textos) === JSON.stringify(A0.textos) && JSON.stringify(B1.textos) === JSON.stringify(A1.textos), { w, prop, paso: B0.paso, t: B1.textos.slice(0, 5) });
    const C = await hasta5(p);
    ok(R.nBotonPrim, V.paso === 5 && V.bf === FR.guardar && C.bf === FR.guardar, { w, prop, capa: C.bf, v8: V.bf });
    ok(R.nNivelPrim, V.paso === 5 && C.paso === 5 && C.sube === V.sube && V.sube > 1, { w, prop, capa: C.sube, v8: V.sube });
    await cerrar(p); }
}

(async () => { await h.servir(); const br = await chromium.launch(); let errores = 0;
  const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), ESTADOS = (process.env.ESTADOS || 'base,sin-ahorro,largo,negativo,una,dos').split(','), PAR = +(process.env.PAR || 3);
  const casos = []; for (const w of ANCHOS) { if (PAGS.length > 1) for (const st of ESTADOS) casos.push({ w, st }); if (con('primera')) casos.push({ w, st: null, tipo: 'primera vez' }); if (con('raros')) casos.push({ w, st: null, tipo: 'raros' }); }
  let i = 0; const obrero = async () => { while (i < casos.length) { const c = casos[i++], id = `${c.st || c.tipo}·${c.w}`; let pags = {};
      try { pags = await paginas(br, c.w, c.st ? PAGS : c.tipo === 'raros' ? ['sin', 'plan-primero'] : PROPS.slice(0, 3)); if (c.st) await caso(pags, c.w, c.st); else if (c.tipo === 'raros') await raros(pags, c.w); else await primera(pags, c.w); ok(R.corre, true); }
      catch (e) { ok(R.corre, false, { id, error: String(e && e.stack || e).slice(0, 400) }); }
      for (const k in pags) { errores += pags[k]._err.length; if (pags[k]._err.length) console.log('ERRORES', id, k, JSON.stringify(pags[k]._err.slice(0, 2)).slice(0, 400)); await pags[k].context().close().catch(() => {}); } } };
  await Promise.all(Array.from({ length: Math.max(1, PAR) }, obrero));
  await br.close();
  let mal = 0, reglas = 0, sinCorrer = 0; console.log(`anchos ${ANCHOS.join(', ')} · estados ${ESTADOS.join(', ')} · bloques ${BLOQUES.join(', ')} · ${casos.length} casos${F ? ' · FALLA=' + F : ''}`);
  for (const k in res) { const x = res[k]; if (!x.de) { sinCorrer++; console.log('--    ' + k + ': no corrió en esta corrida'); continue; } reglas++; if (x.bien !== x.de) mal++;
    console.log((x.bien === x.de ? 'OK   ' : 'FALLA') + ' ' + k + ': ' + x.bien + ' de ' + x.de + (x.fallas.length ? ' ' + JSON.stringify(x.fallas).slice(0, 700) : '')); }
  console.log(`reglas: ${reglas - mal} de ${reglas} en verde` + (sinCorrer ? ` · ${sinCorrer} sin correr` : '')); console.log('errores de consola: ' + errores);
  if (F) { const s = SAB[F], x = res[s[1]]; console.log(`SABOTAJE ${F} (${s[0]}) · su regla: «${s[1]}» · ` + (x.de && x.bien < x.de ? `FALLÓ: ${x.bien} de ${x.de}` : x.de ? `NO FALLÓ: ${x.bien} de ${x.de}` : 'NO CORRIÓ')); }
  process.exit(mal || errores ? 1 : 0); })();
