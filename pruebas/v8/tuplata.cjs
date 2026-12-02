// spec 6v8.1 fila 35 (PASE fila 35, P045) · Tu plata, «Barritas con porcentaje». Prueba independiente: la escribió quien no construye,
// desde la fila 35 y la prueba de la maqueta (tanda5/pagina-tu-plata/probar-barritas.js), sin leer v8/js/52-tu-plata.js ni v8/css/52-tu-plata.css.
// Sale con 1 si algo falla. Imprime «X de Y» (casos que pasan de los que corrieron).
//
// Qué mide (cada regla, en cada estado, a 440, 390 y 320, de día y de noche):
//  A. La base «Una sola cuenta»: #bgCard, #mnTot y #yearlyCard (con gastos del año) fuera de la pantalla; #yearlyCard se queda sin gastos;
//     la nota del ✓ (#pfOkHint) se queda; en Tu plata solo la franja, «Tu mes» (y «Gastos del año» sin gastos) como bloques.
//  B. El porcentaje de cada fila con OTRA cuenta (BigInt: cociente y resto, la mitad hacia arriba), «Te llega al mes» «100 %», «<1 %» con plata
//     y entero 0, «0 %» solo sin plata, sin tope en 100. El monto de cada fila sale de los DATOS (no del texto pintado): S.salary,
//     monthParts().ess/.debt/.fund/.yr, bgState().G, mpSplit(monthPayments()).paid para «Pagado ✓», y lo apartado lo suma la prueba de
//     S.fund.log (positivos desde paydays().last) para «Apartado ✓», redondeado como dice la spec. Además el monto pintado tiene que ser ese.
//  C. La barrita: riel = fila − 52 px (±1), 6 px de alto, empieza en cero, ancho = mín(1, monto ÷ ingreso) × riel (±1), mínimo 4 px con plata;
//     sin plata, nada; aria-hidden. Con la frase de lo básico, la barrita entre el nombre y la frase.
//  D. Lo que te llega menos las filas = leftNow() = el número pintado en la franja (sin signo).
//  E. El porcentaje: 13/18, peso 600, color de --muted, cifras tabulares, a la derecha de la barrita a 8 px o más, sin tocar otro texto,
//     dentro de la pantalla, contraste ≥ 4,5:1 (compone los fondos con transparencia), un renglón; en el DOM después del monto y antes de la frase.
//  F. La frase de «Lo básico»: «Te quedan ₡X de ₡Y» (bg_left_of) solo con algo anotado (X ≠ Y); pasado, «−₡X» y «te pasaste de ₡Y».
//  G. Ingreso 0: ninguna barrita. Si lo que te llega menos las filas no da leftNow() (se le suma 7 a leftNow en la página): ninguna barrita y un error en la consola.
//  H. Toques: «Gastos del año» abre «Gastos del año» con la cajita «Apartá al mes» arriba y «+ Agregar un gasto del año» al final, que abre el
//     formulario; sin grupos, «Lo básico» trae «Lo gastado ›» solo si hay algo anotado y abre la lista «Lo básico» (6v8.61 punto 6; antes
//     «Lo que anotaste ›»; la regla «abre shEss» es VIEJA por 6v8.45, pieza C del LEEME); con el PRO,
//     «Lo básico», «Otros y lo que te pasaste» y un toque `bg-go` desde Hoy abren la hoja de grupos (montos de bgState, «de ₡X» solo si es
//     distinto), un grupo abre su hoja, «Cambiar montos…» y «Lo que anotaste» abren lo mismo que los originales; todo dentro de la pantalla.
//  I. Los cuatro votos de Wil del 14 nov (spec fila 35, punto 4; los agregó quien construye, el 16 nov):
//     a) el rótulo «% de lo que te llega» / «% of your income» (letra por letra de la tarjeta), hermano del título «Tu mes» (no dentro), en su
//        renglón (±2 px), con su letra, y su borde derecho en la columna de porcentajes (±1 px); sin barritas no sale;
//     b) una fila sin monto: sin barrita, sin porcentaje y sin el hueco de la barrita (del último texto al borde de abajo de la fila, 2 px o menos);
//     c) cuando no alcanza, «No alcanza por» arriba del número y el renglón de debajo no se ve; cuando alcanza, la frase de arriba no es esa.
//        La distancia del número al consejo se mide y se informa (la maqueta: 15 px a 440, de una captura).
//  J. Inglés: el porcentaje sin espacio («36%», «<1%»); claves tp_pct y tp_pct_lt1 en ES («{pct} %», «<1 %») y EN («{pct}%», «<1%»).
//  S. SABOTAJE=1..10 rompe la página a propósito (después de cada render); cada uno tiene que hacer fallar su regla (lista abajo).
//  K. Movimiento: al entrar a la pestaña crecen desde cero, en cascada, y terminan antes de 0,9 s; con «Reducir movimiento», ya puestas.
//  L. Sin errores de consola (salvo el error que pide G).
// Pagos reales: «Tus deudas» › «Pagos de este mes» › «Ya pagué» › «Anotar el pago» (con monto entero, a medias con «No», o todas) y
// Progreso › «Agregué» › Guardar (también con céntimos), con los clics de la app, no con payCommit.
//
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome node v8/tuplata.cjs
//   APP=carpeta (o su index.html) prueba otra app · ANCHOS=440,320 · TEMAS=light · ESTADOS=base,gastos · DETALLES=1 imprime todas las fallas
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'), net = require('net'), { spawn } = require('child_process');
let APPDIR = path.resolve(process.env.APP || path.join(__dirname, '..', '..', 'app')); if (/\.html$/.test(APPDIR)) APPDIR = path.dirname(APPDIR);
if (!fs.existsSync(path.join(APPDIR, 'index.html'))) { console.log('no hay index.html en ' + APPDIR); process.exit(1); }
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const DET = +(process.env.DETALLES || 3);
const res = {}; const ok = (k, c, d) => { const r = res[k] = res[k] || { bien: 0, de: 0, fallas: [] }; r.de++; if (c) r.bien++; else if (r.fallas.length < DET) r.fallas.push(JSON.stringify(d).slice(0, 420)); };
const nota = []; const NOTA = s => { if (!nota.includes(s)) nota.push(s); };
// ---------- S. sabotajes (después de cada render); cada uno tiene que hacer fallar la regla que dice ----------
const SAB = +(process.env.SABOTAJE || 0);
const SABOTAJES = {
  1: ["B cada fila con monto lleva un porcentaje", "const b = [...document.querySelectorAll('#payOrder > .row-btn')].filter(x => x.querySelector('.tp-pct'))[1]; if (b) b.querySelectorAll('.tp-pct,.tp-q').forEach(e => e.remove());"],
  2: ["I a el rótulo … con la frase votada", "I18N.es.tp_rot = '% de lo que llega'; I18N.en.tp_rot = '% of what you get';"],
  3: ["E el porcentaje no toca otro texto", "const p = document.querySelectorAll('#payOrder .tp-pct')[1], b = p && p.closest('.row-btn'), a = b && b.querySelector('.amt'); if (a) p.style.bottom = (b.offsetHeight - a.offsetTop - a.offsetHeight) + 'px';"],
  4: ["C la barrita empieza en cero", "document.querySelectorAll('#payOrder .tp-q-r').forEach(r => { r.style.marginLeft = '12px'; });"],
  5: ["D … = el número pintado en la franja", "const g = document.querySelector('#moneyCard .big'); if (g && !g.dataset.sab) { g.dataset.sab = 1; g.textContent = g.textContent.replace(/(\\d)(\\D*)$/, (m, d, x) => ((+d + 1) % 10) + x); }"],
  6: ["I a el rótulo es hermano del título", "const r = document.querySelector('#payOrder > .tp-rot'), e = document.querySelector('#payOrder > .eyebrow'); if (r && e) e.appendChild(r);"],
  7: ["I a el rótulo alineado con la columna", "const r = document.querySelector('#payOrder > .tp-rot'); if (r) r.style.right = '24px';"],
  8: ["I b fila sin monto … sin el hueco", "document.querySelectorAll('#payOrder > .row-btn.tp-q-nada').forEach(b => { b.style.paddingBottom = '14px'; });"],
  9: ["I c no alcanza: el renglón de debajo", "document.querySelectorAll('.cr-franja #moneyCard .eyebrow.tp-oculto').forEach(e => e.classList.remove('tp-oculto'));"],
  10: ["J … sin espacio", "I18N.en.tp_pct = '{pct} %'; I18N.en.tp_pct_lt1 = '<1 %';"] };
if (SAB && !SABOTAJES[SAB]) { console.log('SABOTAJE=1..10'); process.exit(2); }

// ---------- servidor propio, puerto libre (nunca 8765, 8791 ni 8792), se mata por su PID ----------
const libre = () => new Promise((r, j) => { const s = net.createServer(); s.unref(); s.on('error', j); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => r(p)); }); });
let SRV = null, PORT = 0;
const matar = () => { if (SRV && SRV.pid) { try { process.kill(SRV.pid); } catch (e) {} SRV = null; } };
process.on('exit', matar); process.on('SIGINT', () => { matar(); process.exit(1); });
async function servir() { do { PORT = await libre(); } while ([8765, 8791, 8792].includes(PORT));
  SRV = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], { cwd: APPDIR, stdio: 'ignore' });
  const http = require('http'); for (let i = 0; i < 100; i++) { const bien = await new Promise(r => http.get(`http://127.0.0.1:${PORT}/index.html`, s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false))); if (bien) return; await new Promise(r => setTimeout(r, 150)); }
  throw new Error('el servidor no arrancó'); }

// ---------- la cuenta del porcentaje, aparte (BigInt: cociente y resto; la mitad sube) ----------
function pctEsp(m, inc) { m = Math.round(m || 0); inc = Math.round(inc); if (inc <= 0) return null;
  const M = BigInt(m) * 100n, I = BigInt(inc), q = M / I, r = M % I; const n = Number(q + (2n * r >= I ? 1n : 0n));
  if (m > 0 && n === 0) return '<1 %'; return n + ' %'; }
const fmtL = (e, lang) => e === null ? null : lang === 'en' ? e.replace(' %', '%') : e;   // voto d: en inglés sin espacio
const norm = s => (s || '').replace(/[   ]/g, ' ').replace(/\s+/g, ' ').trim();
// control de la cuenta de la prueba (si esto falla, la prueba está mal, no la app)
for (const [m, i, e] of [[145000, 1000000, '15 %'], [144999, 1000000, '14 %'], [800000, 400000, '200 %'], [4999, 1000000, '<1 %'], [5000, 1000000, '1 %'], [0, 1000, '0 %'], [155000, 2000000, '8 %'], [1035000, 2000000, '52 %'], [800000, 80000, '1000 %'], [575000, 1000000, '58 %']])
  if (pctEsp(m, i) !== e) { console.log('la cuenta de la prueba está mal', m, i, pctEsp(m, i), e); process.exit(1); }

// ---------- estados (como h.js de la maqueta, más los de la fila 35) ----------
const BASE = (st, th, lang) => { loadDemo('base'); S.theme = th; S.lang = lang || 'es'; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; S.swHint = true; S.proBeta = 1;
  if (!/^pro/.test(st)) S.pro = { on: false, g: [], q: { on: false, a: 0 } };
  if (/^pro/.test(st)) { const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
    const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
    S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
    if (st === 'pro-largo') { S.pro.grp[2].n = 'Pasajes, gasolina y parqueo'; S.pro.grp[3].n = 'Familia, salud y medicinas'; } }
  if (st === 'sin-anual') S.yearly = [];
  if (st === 'sin-ahorro') S.fund.monthly = 0;
  if (/largo/.test(st)) { S.salary = 11162200; S.yearly.forEach((y, i) => { if (i === 0) y.name = 'Marchamo y revisión técnica del carro'; }); }
  if (st === 'pasado') S.salary = 400000;
  if (st === 'ingreso-bajo') { S.salary = 380000; S.essentials = 250000; }
  if (st === 'ingreso-alto') S.salary = 87654321;
  if (st === 'mil-por-ciento') S.salary = 80000;
  if (st === 'mitad-14-5') { S.salary = 1000000; S.essentials = 145000; }
  if (st === 'mitad-57-5') { S.salary = 1000000; S.essentials = 575000; }
  if (st === 'dos-millones') { S.salary = 2000000; S.essentials = 1035000; S.fund.monthly = 155000; }
  if (st === 'ahorro-chico') S.fund.monthly = 3000;
  if (st === 'ui-apartado-borde') S.salary = 1000000;
  if (st === 'ingreso-cero') S.salary = 0;
  if (st === 'sin-basico') S.essentials = 0;
  save(true); applyTheme(); tab = 'savings'; render();
  if (st === 'gastos' || st === 'ui-gastos-pago') proAdd(45000, 'comida', '', 'mano');
  if (st === 'bg-pasado') proAdd(900000, 'comida', '', 'mano');
  if (st === 'otros-sin-pro') proAdd(30000, 'otros', '', 'mano');
  if (st === 'pro-gastos' || st === 'pro-largo' || st === 'ui-pro-pago-apartado') { proAdd(45000, 'comida', '', 'mano'); proAdd(92000, 'gustos', '', 'mano'); }
  if (st === 'pro-pasado') { proAdd(45000, 'comida', '', 'mano'); proAdd(870000, 'gustos', '', 'mano'); }
  if (st === 'cero') S.salary = S.salary - leftNow();
  if (st === 'negativo') S.salary = S.salary - leftNow() - 50000;
  save(true); render(); };
const ESTADOS0 = ['base', 'gastos', 'pro', 'pro-gastos', 'pro-pasado', 'sin-anual', 'cero', 'negativo', 'sin-ahorro', 'sin-deudas', 'largo', 'pro-largo', 'pasado', 'bg-pasado',
  'ingreso-bajo', 'ingreso-alto', 'mil-por-ciento', 'mitad-14-5', 'mitad-57-5', 'dos-millones', 'ahorro-chico', 'sin-basico',
  'anual-pagado', 'otros-sin-pro', 'ui-pago', 'ui-pago-parcial', 'ui-apartado', 'ui-apartado-centimos', 'ui-apartado-borde', 'ui-todo', 'ui-pro-pago-apartado', 'ui-gastos-pago'];
const ESTADOS = process.env.ESTADOS ? ESTADOS0.filter(s => process.env.ESTADOS.split(',').includes(s)) : ESTADOS0;

const espera = ms => new Promise(r => setTimeout(r, ms));
const cerrarHojas = async pg => { for (let i = 0; i < 4; i++) { const ab = await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen()); if (!ab) break; await pg.evaluate(() => closeSheet(true)); await espera(250); } };
const aTab = async (pg, t) => { await pg.evaluate(t => { const b = document.querySelector(`nav [data-action=tab][data-tab=${t}]`); if (b) b.click(); else { tab = t; render(); } }, t); };
// el camino real de un pago: «Tus deudas» › «Pagos de este mes» › «Ya pagué» › (monto) › «Anotar el pago» (› «No» si pregunta)
async function pagarUI(pg, monto, resp) { await cerrarHojas(pg); await aTab(pg, 'savings'); await espera(500);
  const fila = pg.locator('#payOrder > button.row-btn[data-action="month"]').last(); await fila.click(); await espera(500);
  await pg.locator('#mpPay').click(); await espera(500);
  if (monto != null) { await pg.locator('#pTotal').fill(String(monto)); await pg.locator('#pTotal').blur(); await espera(150); }
  await pg.locator('#sheet [data-action="pay-confirm"]').click(); await espera(800);
  for (let i = 0; i < 3; i++) { const b = await pg.evaluate(r => { const bs = [...document.querySelectorAll('#sheet button')].filter(b => b.checkVisibility());
      const q = bs.find(b => norm0(b.textContent) === r); return q ? (q.click(), true) : false;
      function norm0(s) { return (s || '').replace(/\s+/g, ' ').trim(); } }, resp || 'No'); if (!b) break; await espera(700); }
  await cerrarHojas(pg); }
// el camino real del ahorro: Progreso › «Agregué» › monto › Guardar
async function apartarUI(pg, monto) { await cerrarHojas(pg); await aTab(pg, 'progress'); await espera(600);
  await pg.evaluate(() => { const b = [...document.querySelectorAll('#view button')].find(b => /Agregué|I added/.test(b.textContent) && b.checkVisibility()); b.scrollIntoView(); });
  await pg.locator('#view button', { hasText: /^\s*(Agregué|I added)/ }).first().click(); await espera(500);
  await pg.locator('#fAmt').fill(String(monto)); await espera(100); await pg.locator('#sheet [data-action="fund-save"]').click(); await espera(800); await cerrarHojas(pg); }
// el camino real: «Gastos del año» de «Tu mes» › cada gasto › «Ya lo pagué», hasta que la fila se va
async function anualesUI(pg) { for (let i = 0; i < 6; i++) { await cerrarHojas(pg); await aTab(pg, 'savings'); await espera(450);
    const fila = pg.locator('#payOrder > button.row-btn[data-scroll="yearlyCard"]'); if (!(await fila.count())) break; await fila.first().click(); await espera(500);
    const n = await pg.locator('#sheet .yr-rows button.row-btn').count(); let hecho = false;
    for (let j = 0; j < n && !hecho; j++) { if (j) { await cerrarHojas(pg); await aTab(pg, 'savings'); await espera(400); await pg.locator('#payOrder > button.row-btn[data-scroll="yearlyCard"]').first().click(); await espera(450); }
      await pg.locator('#sheet .yr-rows button.row-btn').nth(j).click(); await espera(450);
      const ya = pg.locator('#sheet [data-action="yearly-paid"]'); if (await ya.count()) { await ya.first().click(); await espera(500); hecho = true; } }
    if (!hecho) break; } await cerrarHojas(pg); }
async function estado(pg, st, th, lang) {
  await pg.evaluate(([st, th, lang, f]) => { (new Function('st', 'th', 'lang', 'return (' + f + ')(st, th, lang)'))(st, th, lang); }, [st, th, lang || 'es', BASE.toString()]);
  await espera(150); await cerrarHojas(pg);
  if (st === 'sin-deudas') for (let i = 0; i < 6; i++) { const id = await pg.evaluate(() => (S.debts.find(d => d.balance > 0.005) || {}).id); if (!id) break;
    await pg.evaluate(id => { debtRemove(id); }, id); await espera(450);
    await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => /Quitar|Remove/.test(x.innerText)); if (c) c.click(); }); await espera(600); await cerrarHojas(pg); }
  if (st === 'ui-pago' || st === 'ui-pro-pago-apartado' || st === 'ui-gastos-pago') await pagarUI(pg, null);
  if (st === 'ui-pago-parcial') await pagarUI(pg, 100000, 'No');
  if (st === 'anual-pagado') await anualesUI(pg);
  if (st === 'ui-apartado') await apartarUI(pg, 25000);
  if (st === 'ui-pro-pago-apartado') await apartarUI(pg, 30000);
  if (st === 'ui-apartado-centimos') await apartarUI(pg, '12345.6');
  if (st === 'ui-apartado-borde') await apartarUI(pg, '4999.5');
  if (st === 'ui-todo') { for (let i = 0; i < 4; i++) { const hay = await pg.evaluate(() => monthPayments().some(x => !x.paid)); if (!hay) break; await pagarUI(pg, null, 'Sí, era todo'); } await apartarUI(pg, 60000); }
  await cerrarHojas(pg); await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0 && typeof endTour === 'function') endTour(); tab = 'today'; render(); });
  await espera(200); await aTab(pg, 'savings'); await pg.evaluate(() => scrollTo(0, 0)); await espera(1150); }

// ---------- lo que se lee en la página ----------
const LEER = () => { const W = innerWidth, po = document.getElementById('payOrder'); const vis = e => !!e && e.checkVisibility({ visibilityProperty: true, opacityProperty: true }) && e.getBoundingClientRect().height > 0;
  const dig = s => { const d = (s || '').replace(/[^\d]/g, ''); return d ? +d : null; };
  const parse = c => { const m = (c.match(/[\d.]+/g) || [0, 0, 0]).map(Number); return { rgb: m.slice(0, 3), a: m.length > 3 ? m[3] : 1 }; };
  const lumi = rgb => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2]); };
  // fondo efectivo: compone de la raíz hacia el elemento los fondos con transparencia (no ve imágenes ni degradados)
  const fondo = e => { const ch = []; for (let x = e; x; x = x.parentElement) ch.push(x); let c = parse(getComputedStyle(document.body).backgroundColor); if (c.a < 1) c = { rgb: [255, 255, 255], a: 1 };
    const htmlBg = parse(getComputedStyle(document.documentElement).backgroundColor); if (htmlBg.a > 0) c = { rgb: c.rgb.map((v, k) => htmlBg.rgb[k] * htmlBg.a + v * (1 - htmlBg.a)), a: 1 };
    for (let i = ch.length - 1; i >= 0; i--) { if (ch[i] === document.documentElement) continue; const b = parse(getComputedStyle(ch[i]).backgroundColor); if (b.a > 0) c = { rgb: c.rgb.map((v, k) => b.rgb[k] * b.a + v * (1 - b.a)), a: 1 }; }
    return c.rgb; };
  const probe = document.createElement('span'); probe.style.color = 'var(--muted)'; (po || document.body).appendChild(probe); const MUTED = getComputedStyle(probe).color; probe.remove();
  const p = monthParts(), B = bgState(), inc = Math.round(S.salary) || 0, since = localISO(paydays().last);
  const fA = (S.fund.log || []).filter(x => x.amount > 0 && x.date >= since).reduce((a, x) => a + x.amount, 0), fm = p.fund, fRa = Math.round(Math.min(fA, fm));
  const split = p.live ? mpSplit(monthPayments()) : { paid: 0, left: 0 };
  const T = k => t(k);
  const filas = po ? [...po.querySelectorAll('button.row-btn')].filter(vis).map(b => {
    const d = b.dataset, nm = b.querySelector('.name'), small = nm && nm.querySelector('small'), sub = small ? small.textContent.trim() : '';
    let key = '?', dato = null;
    if (d.action === 'settings' && d.f === 'sSal') { key = 'llega'; dato = inc; }
    else if (d.action === 'ess') { key = 'ess'; dato = p.ess > 0 ? p.ess : 0; }
    else if (['month', 'budget', 'pays'].includes(d.action)) { if (sub === T('yv_row_paid')) { key = 'deudas-pagado'; dato = split.paid; } else if (sub === T('mp_to_pay') && po.querySelector('button.row-btn[data-action="month"] small') && [...po.querySelectorAll('button.row-btn[data-action="month"] small')].some(s => s.textContent.trim() === T('yv_row_paid'))) { key = 'deudas-porpagar'; dato = p.debt - split.paid; } else { key = 'deudas'; dato = p.debt; } }
    else if (d.tab === 'progress' && d.scroll === 'fundProg') { const two = [...po.querySelectorAll('button.row-btn[data-scroll="fundProg"]')].filter(vis).length === 2;
      if (two && sub === T('mn_o_fund_done')) { key = 'ahorro-apartado'; dato = fRa; } else if (two) { key = 'ahorro-porapartar'; dato = fm - fRa; } else { key = 'ahorro'; dato = fm; } }
    else if (d.scroll === 'yearlyCard') { key = 'anual'; dato = p.yr; }
    else if (d.scroll === 'bgCard' || b.id === 'bgMore') { key = 'otros'; dato = B.G; }
    const amtEl = b.querySelector(':scope > .amt'), amtTx = amtEl ? amtEl.textContent : '';
    const pcs = [...b.querySelectorAll('*')].filter(e => vis(e) && /^\s*(<\s*1|\d+)\s*%\s*$/.test(e.textContent) && ![...e.children].some(c => /%/.test(c.textContent)));
    const pc = pcs[0] || null; let pctR = null, toca = [], gap = 99, gapTx = '', cerca = null, contraste = null, est = null, orden = null, frase = null;
    // el riel y la barrita: el elemento de 6 px de alto que no es texto, y su hijo que empieza en el borde izquierdo
    const rieles = [...b.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.height <= 8 && r.width > 40 && !e.textContent.trim(); });
    const riel = rieles.find(e => e.children.length) || rieles[0] || null; const R = riel ? riel.getBoundingClientRect() : null;
    const llen = riel ? [...riel.children][0] : null; const L = llen ? llen.getBoundingClientRect() : null;
    let ariaH = false; for (let x = riel; x && x !== b; x = x.parentElement) if (x.getAttribute('aria-hidden') === 'true') ariaH = true;
    if (pc) { const rg = document.createRange(); rg.selectNodeContents(pc); const P = rg.getBoundingClientRect(); const rects = [...rg.getClientRects()]; pctR = { l: P.left, r: P.right, t: P.top, b: P.bottom, h: P.height, lineas: new Set(rects.map(r => Math.round(r.top))).size };
      const cs = getComputedStyle(pc); { const cv = (window.__tpCv = window.__tpCv || document.createElement('canvas')).getContext('2d'); cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; pctR.natW = cv.measureText(pc.textContent).width; } est = { fs: cs.fontSize, lh: cs.lineHeight, fw: cs.fontWeight, color: cs.color, muted: MUTED, num: cs.fontVariantNumeric, op: +cs.opacity };
      const fg = parse(cs.color), bg = fondo(pc); let op = 1; for (let x = pc; x; x = x.parentElement) op *= +getComputedStyle(x).opacity;
      const mez = fg.rgb.map((v, k) => v * op * fg.a + bg[k] * (1 - op * fg.a)); const l1 = lumi(mez), l2 = lumi(bg); contraste = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      const tw = document.createTreeWalker(po, NodeFilter.SHOW_TEXT); let n;
      while ((n = tw.nextNode())) { if (pc.contains(n) || !n.textContent.trim() || !vis(n.parentElement)) continue; const r2 = document.createRange(); r2.selectNodeContents(n);
        for (const c of r2.getClientRects()) { if (c.width < 1) continue; const dx = Math.max(0, c.left - P.right, P.left - c.right), dy = Math.max(0, c.top - P.bottom, P.top - c.bottom); const g = Math.hypot(dx, dy); if (g < gap) { gap = g; gapTx = n.textContent.trim().slice(0, 24) + (dx === 0 ? ' (arriba o abajo)' : ' (al lado)'); } if (dx === 0 && dy === 0) toca.push(n.textContent.trim().slice(0, 24)); } }
      if (R) cerca = P.left - R.right;
      orden = { trasMonto: amtEl ? !!(amtEl.compareDocumentPosition(pc) & Node.DOCUMENT_POSITION_FOLLOWING) : null }; }
    // la frase de lo básico (la de la app: bg_left_of / bg_over_of), dónde está y en qué orden
    if (key === 'ess') { const tw = document.createTreeWalker(b, NodeFilter.SHOW_TEXT); let n, fr = null; const ox = B.X < 0 ? T('bg_over_of').split('{amount}')[0].trim() : T('bg_left_of').split('{left}')[0].trim();
      while ((n = tw.nextNode())) if (ox && n.textContent.includes(ox) && vis(n.parentElement)) { fr = n; break; }
      if (fr) { const el = fr.parentElement, F = el.getBoundingClientRect(), Nm = nm.getBoundingClientRect(); frase = { tx: (el.closest('small,span,p,div') || el).textContent.replace(/\s+/g, ' ').trim(), rowTx: b.textContent.replace(/\s+/g, ' '), top: F.top, nameBottom: Nm.bottom, antesPct: pc ? !!(pc.compareDocumentPosition(fr) & Node.DOCUMENT_POSITION_FOLLOWING) : null }; } }
    const BR = b.getBoundingClientRect(), dentro = [...b.querySelectorAll('*')].filter(vis).every(e => { const r = e.getBoundingClientRect(); return r.left >= -0.5 && r.right <= W + 0.5; });
    const dentroFila = [...b.querySelectorAll('*')].filter(vis).every(e => { const r = e.getBoundingClientRect(); return r.left >= BR.left - 0.5 && r.right <= BR.right + 0.5; });
    const abajo = (() => { let mx = -1e9; const tw2 = document.createTreeWalker(b, NodeFilter.SHOW_TEXT); let n2; while ((n2 = tw2.nextNode())) { if (!n2.textContent.trim() || !vis(n2.parentElement)) continue; const r3 = document.createRange(); r3.selectNodeContents(n2); for (const c of r3.getClientRects()) if (c.width >= 1) mx = Math.max(mx, c.bottom); } return BR.bottom - mx; })();
    return { abajo, sinMontoPintado: !/\d/.test(amtTx), dentroFila, key, sub, dato, amtTx: amtTx.replace(/\s+/g, ' ').trim(), amt: dig(amtTx), pct: pc ? pc.textContent : null, npct: pcs.length, fila: { l: BR.left, w: BR.width, t: BR.top, b: BR.bottom },
      riel: R ? { l: R.left, r: R.right, w: R.width, h: R.height, t: R.top, b: R.bottom } : null, llena: L ? { l: L.left, w: L.width, h: L.height } : null, ariaH,
      pctR, toca, gap: gap === 99 ? null : gap, gapTx, cerca, contraste, est, orden, frase, dentro }; }) : [];
  const big = document.querySelector('#moneyCard .big');
  const vista = s => vis(document.querySelector(s));
  const cards = [...document.querySelectorAll('#view section.card, #view .card')].filter(vis).map(e => e.id || e.className.split(' ').slice(0, 3).join('.'));
  const txt = document.getElementById('view').innerText;
  return { filas, inc, LN: leftNow(), arriba: big && vis(big) ? dig(big.textContent) : null, p, B: { X: B.X, M: B.M, G: B.G, card: B.card, ok: B.ok }, yearly: S.yearly.length,
    anotado: typeof bgList === 'function' ? bgList('all').length : 0, scroll: document.documentElement.scrollWidth - W, W,
    vis: { bgCard: vista('#bgCard'), mnTot: vista('#mnTot'), yearlyCard: vista('#yearlyCard'), pfOkHint: vista('#pfOkHint'), hayHint: !!document.getElementById('pfOkHint'), hayBg: !!document.getElementById('bgCard'), paste: vista('#view .pf-paste') },
    cards, rotulo: /% de lo que te llega|% of your income/.test(txt), lang: S.lang,
    rot: (() => { if (!po) return null; const eb = po.querySelector(':scope > .eyebrow'); const cand = [...po.querySelectorAll('*')].filter(e => vis(e) && /^\s*(% de lo que te llega|% of your income)\s*$/.test(e.textContent) && ![...e.children].some(c => /%/.test(c.textContent)));
      const rt = cand[0]; if (!rt) return { n: 0 }; const R2 = rt.getBoundingClientRect(), E = eb ? eb.getBoundingClientRect() : null, ce = eb ? getComputedStyle(eb) : null, cr = getComputedStyle(rt);
      const pc0 = [...po.querySelectorAll('button.row-btn *')].find(e => vis(e) && /^\s*(<\s*1|\d+)\s*%\s*$/.test(e.textContent) && !e.children.length);
      return { n: cand.length, tx: rt.textContent.trim(), dentroDelTitulo: !!(eb && eb.contains(rt)), hermano: rt.parentElement === po && rt.previousElementSibling === eb, dy: E ? Math.abs(R2.top - E.top) : null,
        letra: ce ? ['fontSize', 'fontWeight', 'letterSpacing', 'textTransform', 'color'].every(k => ce[k] === cr[k]) : false, der: R2.right, pctDer: pc0 ? pc0.getBoundingClientRect().right : null, choca: eb ? (() => { const rg = document.createRange(); rg.selectNodeContents(eb); const T = rg.getBoundingClientRect(); return +Math.max(0, T.right - R2.left).toFixed(1); })() : null }; })(),
    franja: (() => { const fj = document.querySelector('.cr-franja'), ld = fj && fj.querySelector(':scope > p.lead'), bg = document.querySelector('#moneyCard .big');
      const ebs = [...document.querySelectorAll('#moneyCard .eyebrow')].filter(vis).map(e => e.textContent.trim()); const nx = bg ? [...document.querySelectorAll('#moneyCard *')].filter(e => vis(e) && e !== bg && !bg.contains(e) && e.textContent.trim() && (bg.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_FOLLOWING)).map(e => e.getBoundingClientRect().top)[0] : null;
      return { lead: ld ? ld.textContent.trim() : null, ebs, corto: t('mn_short'), aConsejo: bg && nx != null ? +(nx - bg.getBoundingClientRect().bottom).toFixed(1) : null }; })(),
    money: { X: money(Math.abs(B.X)), M: money(B.M) } }; };

// ---------- revisar lo leído contra la spec ----------
function revisar(r, id, opt = {}) {
  const F = r.filas, inc = r.inc;
  // A. la base «Una sola cuenta»
  if (r.vis.hayBg) ok('A #bgCard (lo básico) fuera de la pantalla', !r.vis.bgCard, { id });
  ok('A el botón de pegar de lo básico fuera de la pantalla', !r.vis.paste, { id });
  ok('A «Lo que te queda» (#mnTot) fuera de «Tu mes»', !r.vis.mnTot, { id });
  ok('A (a) #yearlyCard fuera solo si «Tu mes» trae la fila «Gastos del año»; sin la fila se ve', r.vis.yearlyCard === !F.some(f => f.key === 'anual'), { id, yearly: r.yearly, fila: F.some(f => f.key === 'anual'), visible: r.vis.yearlyCard });
  if (r.vis.hayHint) ok('A la nota del ✓ (#pfOkHint) se queda', r.vis.pfOkHint, { id });
  const extra = r.cards.filter(c => !/moneyCard|payOrder|yearlyCard|mnTop|cr-vid/.test(c));
  ok('A Tu plata: franja, «Tu mes» y nada más como bloque (y «Gastos del año» sin gastos)', extra.length === 0, { id, extra });
  ok('E nada fuera de la pantalla (sin scroll de lado)', r.scroll <= 0 && F.every(f => f.dentro), { id, scroll: r.scroll, fuera: F.filter(f => !f.dentro).map(f => f.key) });
  ok('B cada fila de «Tu mes» es una fila conocida', F.every(f => f.key !== '?'), { id, raras: F.filter(f => f.key === '?').map(f => f.amtTx) });
  if (inc <= 0) { ok('G ingreso 0: ninguna barrita ni porcentaje', F.every(f => !f.pct && !(f.llena && f.llena.w > 0.5)), { id, F: F.map(f => [f.key, f.pct]) }); return; }
  // I a. el rótulo de la columna (voto de Wil, 14 nov 09:05:20Z)
  { const ROT = r.lang === 'en' ? '% of your income' : '% de lo que te llega', o = r.rot || { n: 0 };
    ok('I a el rótulo de la columna, una vez, con la frase votada', o.n === 1 && o.tx === ROT, { id, o });
    if (o.n) { ok('I a el rótulo es hermano del título «Tu mes», no está dentro', o.hermano && !o.dentroDelTitulo, { id, o });
      ok('I a el rótulo va en el renglón del título (±2 px) y con su letra', o.dy !== null && o.dy <= 2 && o.letra, { id, dy: o.dy, letra: o.letra });
      ok('I a el rótulo alineado con la columna de porcentajes (borde derecho ±1 px) y sin tocar el título', o.pctDer !== null && Math.abs(o.der - o.pctDer) <= 1 && o.choca === 0, { id, der: o.der, pct: o.pctDer, choca: o.choca }); } }
  // I c. la franja cuando no alcanza (voto de Wil, 14 nov 09:08:48Z)
  { const fr = r.franja || {};
    if (r.LN < 0) { ok('I c no alcanza: «No alcanza por» arriba del número', fr.lead === fr.corto, { id, fr });
      ok('I c no alcanza: el renglón de debajo del número no se ve', !fr.ebs.includes(fr.corto), { id, fr });
      if (fr.aConsejo !== null) NOTA(`no alcanza: del número al consejo ${fr.aConsejo} px (${id}; la maqueta: 15 a 440, de una captura)`); }
    else ok('I c alcanza: la franja no cambia (arriba no dice «No alcanza por»)', fr.lead !== fr.corto, { id, lead: fr.lead }); }
  // I b. una fila sin monto: sin barrita, sin porcentaje y sin el hueco (voto de Wil, 14 nov 09:06:10Z)
  for (const f of F.filter(f => f.sinMontoPintado && f.key !== 'llega')) ok('I b fila sin monto: sin barrita, sin porcentaje y sin el hueco de la barrita (2 px o menos abajo)', f.npct === 0 && !f.riel && f.abajo <= 2, { id, fila: f.key, npct: f.npct, riel: !!f.riel, abajo: f.abajo && +f.abajo.toFixed(1) });
  const Fm = F.filter(f => !f.sinMontoPintado || f.key === 'llega');
  // B. cada fila: monto de los datos, monto pintado, porcentaje con la otra cuenta
  ok('B cada fila con monto lleva un porcentaje (uno solo)', Fm.length > 0 && Fm.every(f => f.npct === 1), { id, sin: Fm.filter(f => f.npct !== 1).map(f => [f.key, f.npct]) });
  const llega = F.find(f => f.key === 'llega'); ok('B «Te llega al mes» es la primera fila', F[0] && F[0].key === 'llega', { id });
  if (llega) ok('B «Te llega al mes» dice «100 %» y va llena', norm(llega.pct) === fmtL('100 %', r.lang) && llega.llena && llega.riel && Math.abs(llega.llena.w - llega.riel.w) <= 1, { id, pct: llega.pct, llena: llega.llena, riel: llega.riel });
  let q = 0; const conPlata = F.filter(f => f.key !== 'llega' && f.dato > 0);
  for (const f of F) { if (f.key === 'llega' || f.key === '?') continue; const m = Math.round(f.dato || 0); q += m; if (f.sinMontoPintado) continue;
    ok('B el monto pintado de la fila es el de los datos', (f.amt || 0) === m, { id, fila: f.key, sub: f.sub, pintado: f.amtTx, datos: m });
    const esp = fmtL(pctEsp(m, inc), r.lang); ok('B el porcentaje sale del monto de su fila (de los datos) y de lo que te llega', norm(f.pct) === esp, { id, fila: f.key, sub: f.sub, monto: m, inc, dice: f.pct, espera: esp });
    if (m > 0 && esp === fmtL('<1 %', r.lang)) ok('B «<1 %» en una fila con plata que redondea a 0', norm(f.pct) === esp, { id, fila: f.key, dice: f.pct });
    if (norm(f.pct) === fmtL('0 %', r.lang)) ok('B «0 %» solo en una fila sin plata', m === 0, { id, fila: f.key, monto: m });
    if (m > inc) ok('B más de 100 %: el porcentaje real, sin tope', parseInt(norm(f.pct), 10) > 100 && norm(f.pct) === esp, { id, fila: f.key, dice: f.pct, espera: esp });
    if (/^ahorro|^deudas-/.test(f.key)) ok('B filas partidas: el monto de cada mitad', norm(f.pct) === esp && (f.amt || 0) === m, { id, fila: f.key, monto: m, pintado: f.amtTx, dice: f.pct });
    // C. la barrita
    if (!f.riel) { ok('C cada fila con su riel (barrita)', false, { id, fila: f.key }); continue; }
    ok('C el riel mide lo de la fila menos 52 px (±1)', parseInt(norm(f.pct), 10) >= 1000 ? f.riel.w <= f.fila.w - 52 + 1 : Math.abs(f.riel.w - (f.fila.w - 52)) <= 1, { id, fila: f.key, riel: f.riel.w, fila_w: f.fila.w });
    ok('C la barrita mide 6 px de alto', Math.abs(f.riel.h - 6) <= 0.5 && (!f.llena || f.llena.w < 0.5 || Math.abs(f.llena.h - 6) <= 0.5), { id, fila: f.key, riel: f.riel.h, llena: f.llena && f.llena.h });
    ok('C la barrita es aria-hidden', f.ariaH, { id, fila: f.key });
    const anchoEsp = m > 0 ? Math.max(4, Math.min(1, m / inc) * f.riel.w) : 0, w = f.llena ? f.llena.w : 0;
    ok('C el ancho de la barrita = monto ÷ lo que te llega, topado en el riel, mínimo 4 px con plata (±1)', Math.abs(w - anchoEsp) <= 1, { id, fila: f.key, monto: m, inc, ancho: +w.toFixed(2), espera: +anchoEsp.toFixed(2), riel: f.riel.w });
    if (m > 0) ok('C la barrita empieza en cero (borde izquierdo del riel)', f.llena && Math.abs(f.llena.l - f.riel.l) <= 1, { id, fila: f.key, llena: f.llena, riel: f.riel });
    // E. el porcentaje en la pantalla
    if (f.pctR) {
      ok('E el porcentaje a la derecha de su barrita, a 8 px o más', f.cerca !== null && f.cerca >= 7.5, { id, fila: f.key, cerca: f.cerca });
      ok('E el porcentaje no toca otro texto', f.toca.length === 0, { id, fila: f.key, toca: f.toca });
      if (f.pctR.natW > 44.5) ok('E riel corto: con un porcentaje de más de 44,5 px (medido en una línea), 8 px o más entre la barrita y el número, en un renglón', f.pctR.lineas === 1 && f.cerca !== null && f.cerca >= 7.5 && f.riel.r <= f.pctR.l - 7.5, { id, fila: f.key, pct: f.pct, natW: +f.pctR.natW.toFixed(1), lineas: f.pctR.lineas, cerca: f.cerca });
      ok('E el porcentaje dentro de la pantalla', f.pctR.l >= -0.5 && f.pctR.r <= r.W + 0.5, { id, fila: f.key, pct: f.pctR });
      ok('E el porcentaje en un solo renglón', f.pctR.lineas === 1 && f.pctR.h <= 20, { id, fila: f.key, pct: f.pct, alto: f.pctR.h });
      ok('E contraste del porcentaje ≥ 4,5:1', f.contraste >= 4.5, { id, fila: f.key, contraste: f.contraste && +f.contraste.toFixed(2) });
      const e = f.est; ok('E 13/18, peso 600, --muted, cifras tabulares', e && e.fs === '13px' && e.lh === '18px' && +e.fw === 600 && e.color === e.muted && /tabular-nums/.test(e.num), { id, fila: f.key, est: e });
      ok('E en el DOM el porcentaje va después del monto', f.orden && f.orden.trasMonto === true, { id, fila: f.key });
      if (f.gap !== null) opt.gaps && opt.gaps.push({ g: f.gap, tx: f.gapTx, fila: f.key, pct: f.pct, id });
    }
  }
  if (conPlata.length) { const chica = conPlata.reduce((a, f) => f.dato < a.dato ? f : a); ok('C la más chica con plata mide 4 px o más', chica.llena && chica.llena.w >= 3.5, { id, fila: chica.key, w: chica.llena && chica.llena.w }); }
  // D. la cuenta
  ok('D lo que te llega menos las filas = leftNow()', inc - q === Math.round(r.LN), { id, inc, filas: q, leftNow: r.LN });
  if (r.arriba === null && !(r.p.ess > 0)) NOTA('sin lo básico la franja no pinta número: no se compara con las filas (' + id.split('·')[0] + ')');
  else ok('D … = el número pintado en la franja', r.arriba !== null && Math.abs(inc - q) === r.arriba, { id, inc, filas: q, arriba: r.arriba });
  // F. la frase de «Lo básico»
  const ess = F.find(f => f.key === 'ess');
  if (ess && r.B.card) { const con = Math.round(r.B.X) !== Math.round(r.B.M);
    ok('F la frase de lo básico solo con algo anotado', !!ess.frase === con, { id, X: r.B.X, M: r.B.M, frase: ess.frase && ess.frase.tx });
    if (con && ess.frase) {
      if (r.B.X >= 0) ok('F «Te quedan ₡X de ₡Y» con la frase entera de la app', ess.frase.rowTx.includes(r.T_left), { id, fila: ess.frase.rowTx, espera: r.T_left });
      else ok('F pasado: «−₡X» y «te pasaste de ₡Y»', ess.frase.rowTx.includes('−' + r.money.X) && ess.frase.rowTx.includes(r.T_over), { id, fila: ess.frase.rowTx, X: r.money.X, over: r.T_over });
      ok('F la barrita entre el nombre y la frase', ess.riel && ess.riel.t >= ess.frase.nameBottom - 0.5 && ess.riel.b <= ess.frase.top + 0.5, { id, riel: ess.riel, nombre: ess.frase.nameBottom, frase: ess.frase.top });
      ok('F en el DOM el porcentaje va antes de la frase', ess.frase.antesPct === true, { id }); } }
  const sinMonto = F.find(f => f.key === 'ahorro' && r.p.fund === 0);
  if (sinMonto) ok('I b control: con el ahorro al mes en 0 la fila del ahorro no pinta monto', sinMonto.sinMontoPintado, { id, amt: sinMonto.amtTx });
}
let t_es; // se define con los textos de la página

(async () => { await servir(); const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const errores = []; let pantallas = 0;
  const nueva = async (w, th, reduce) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 900 }, deviceScaleFactor: 1, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', reducedMotion: reduce ? 'reduce' : 'no-preference' });
    const pg = await ctx.newPage(); pg.__err = []; pg.__esperado = 0;
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 200)); });
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto(`http://127.0.0.1:${PORT}/index.html`); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 }); await espera(1200);
    await pg.addStyleTag({ content: '#toast{display:none!important}' });
    if (SAB) await pg.evaluate(src => { try { (0, eval)(src); } catch (e) {} (window.__v8runs = window.__v8runs || []).push(() => { try { (0, eval)(src); } catch (e) {} }); }, SABOTAJES[SAB][1]);
    return [ctx, pg]; };
  const leer = async pg => { const r = await pg.evaluate('(' + LEER.toString() + ')()'); const tx = await pg.evaluate(() => ({ left: t('bg_left_of', { left: money(Math.max(0, bgState().X)), amount: money(bgState().M) }), over: t('bg_over_of', { amount: money(bgState().M) }) })); r.T_left = tx.left; r.T_over = tx.over; return r; };
  t_es = (k, r) => r.T_left;
  const tituloHoja = pg => pg.evaluate(() => { const h = document.querySelector('#sheet #sheetT'); return typeof sheetOpen === 'function' && sheetOpen() && h ? h.textContent.trim() : null; });
  const oraculo = async (pg, js) => { await cerrarHojas(pg); await pg.evaluate(js); await espera(450); const tt = await tituloHoja(pg); await cerrarHojas(pg); return tt; };
  const dentroHoja = pg => pg.evaluate(() => { const W = innerWidth; return [...document.querySelectorAll('#sheet *')].filter(e => e.checkVisibility() && e.getBoundingClientRect().width > 0).every(e => { const r = e.getBoundingClientRect(); return r.left >= -0.5 && r.right <= W + 0.5; }); });

  for (const w of ANCHOS) for (const th of TEMAS) { const [ctx, pg] = await nueva(w, th); const dn = th === 'light' ? 'día' : 'noche'; const gaps = [];
    for (const st of ESTADOS) { const id = `${st}·${w}·${dn}`; try {
      await estado(pg, st, th); const r = await leer(pg); pantallas++; revisar(r, id, { gaps });
      if (st === 'ui-pago') { const ks = r.filas.map(f => f.key); ok('B pago real: «Tus deudas» partida en «Pagado ✓» y «Por pagar»', ks.includes('deudas-pagado') && ks.includes('deudas-porpagar'), { id, ks }); }
      if (st === 'ui-pago-parcial') { const ks = r.filas.map(f => f.key); ok('B pago real a medias: «Pagado ✓» con lo pagado (mpSplit)', ks.includes('deudas-pagado') && r.filas.find(f => f.key === 'deudas-pagado').dato === 100000, { id, ks }); }
      if (st === 'ui-apartado-borde') { const a = r.filas.find(f => f.key === 'ahorro-apartado'); ok('B ahorro real en el borde: ₡4,999.5 apartados de ₡1,000,000 dicen «1 %» (redondeo, no corte)', a && a.dato === 5000 && norm(a.pct) === '1 %', { id, a: a && [a.dato, a.amtTx, a.pct] }); }
      if (st === 'ui-apartado' || st === 'ui-apartado-centimos') { const a = r.filas.find(f => f.key === 'ahorro-apartado'), b = r.filas.find(f => f.key === 'ahorro-porapartar');
        const esp = st === 'ui-apartado' ? 25000 : 12346; ok('B ahorro real: «Apartado ✓» redondeado y «Por apartar» el resto', a && b && a.dato === esp && b.dato === r.p.fund - esp && a.amt === esp, { id, a: a && [a.dato, a.amtTx], b: b && b.dato }); }
      if (st === 'ui-todo') { const ks = r.filas.map(f => f.key); ok('B todo pagado y apartado: una fila cada uno', ks.includes('deudas') && ks.includes('ahorro') && !ks.some(k => /-/.test(k)), { id, ks }); }
      if (st === 'anual-pagado') ok('(a) con todos los gastos del año pagados este mes: sin la fila «Gastos del año» y el bloque se ve', r.yearly > 0 && r.p.yr === 0 && !r.filas.some(f => f.key === 'anual') && r.vis.yearlyCard, { id, yr: r.p.yr, filas: r.filas.map(f => f.key), bloque: r.vis.yearlyCard });
      if (st === 'mil-por-ciento') ok('B mil por ciento: «Lo básico» dice «1000 %»', norm((r.filas.find(f => f.key === 'ess') || {}).pct) === '1000 %', { id });
      if (st === 'ingreso-alto') ok('B ingreso alto: hay filas con «<1 %»', r.filas.filter(f => norm(f.pct) === '<1 %').length >= 2, { id });
      if (st === 'mitad-14-5') ok('B ₡145,000 de ₡1,000,000 dice «15 %»', norm((r.filas.find(f => f.key === 'ess') || {}).pct) === '15 %', { id });
      if (st === 'pasado') ok('B lo básico ₡800,000 con ₡400,000 dice «200 %»', norm((r.filas.find(f => f.key === 'ess') || {}).pct) === '200 %', { id });
      if (st === 'pro-pasado' || st === 'bg-pasado') ok('B la fila «Otros y lo que te pasaste» está, con bgState().G', r.filas.some(f => f.key === 'otros' && f.dato > 0), { id, G: r.B.G });
    } catch (e) { ok('estado que no se pudo armar o leer', false, { id, e: String(e.message).slice(0, 200) }); } }
    if (gaps.length) { const mn = gaps.reduce((a, x) => x.g < a.g ? x : a); const lt8 = gaps.filter(x => x.g < 7.5).length; NOTA(`porcentaje a menos de 8 px de otro texto (${w}, ${dn}): ${lt8} de ${gaps.length}; el más cerca ${mn.g.toFixed(1)} px de «${mn.tx}» (${mn.fila} ${mn.pct}, ${mn.id})`); }

    // ---------- G. ingreso 0 y la cuenta que no cuadra ----------
    { const id = `guardas·${w}·${dn}`; await estado(pg, 'ingreso-cero', th); const r0 = await leer(pg); revisar(r0, 'ingreso-cero·' + w + '·' + dn);
      await estado(pg, 'base', th); const n0 = pg.__err.length;
      await pg.evaluate(() => { window.__ln0 = leftNow; leftNow = function () { return window.__ln0() + 7; }; tab = 'today'; render(); }); await espera(150); await aTab(pg, 'savings'); await espera(1100);
      const sinB = await pg.evaluate(() => [...document.querySelectorAll('#payOrder button.row-btn')].filter(b => b.checkVisibility()).every(b => !/%/.test(b.textContent) && ![...b.querySelectorAll('*')].some(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.height <= 8 && r.width > 40 && !e.textContent.trim(); })));
      const nuevos = pg.__err.length - n0; ok('G si las filas no dan leftNow(): ninguna barrita y un error en la consola', sinB && nuevos >= 1, { id, sinBarritas: sinB, errores: nuevos });
      pg.__err.splice(n0, nuevos); await pg.evaluate(() => { leftNow = window.__ln0; render(); }); }

    // ---------- J. inglés ----------
    for (const st of ['base', 'ingreso-alto', 'mitad-14-5', 'pasado']) { const id = `en-${st}·${w}·${dn}`;
      await estado(pg, st, th, 'es'); const es = (await leer(pg)).filas.map(f => norm(f.pct));
      await estado(pg, st, th, 'en'); const r = await leer(pg); revisar(r, id, {}); const en = r.filas.map(f => norm(f.pct));
      ok('J en inglés, el porcentaje sin espacio («36%», «<1%»); en español con espacio', en.length > 0 && es.map(x => x.replace(' %', '%')).join('|') === en.join('|') && es.every(x => !x || / %$/.test(x)) && en.every(x => !x || /\d%$|<1%$/.test(x)), { id, es, en }); }
    { const k = await pg.evaluate(() => ({ es: [I18N.es && I18N.es.tp_pct, I18N.es && I18N.es.tp_pct_lt1], en: [I18N.en && I18N.en.tp_pct, I18N.en && I18N.en.tp_pct_lt1] }));
      ok('J claves tp_pct y tp_pct_lt1: ES «{pct} %» y «<1 %», EN «{pct}%» y «<1%»', k.es[0] === '{pct} %' && k.es[1] === '<1 %' && k.en[0] === '{pct}%' && k.en[1] === '<1%', k); }

    // ---------- H. toques ----------
    try { const id = `toques·${w}·${dn}`;
      // «Gastos del año» › su pantalla, cajita arriba, «+ Agregar» al final › el formulario
      await estado(pg, 'base', th); const tYr = await oraculo(pg, 'shYrList()'), tForm = await oraculo(pg, "shYearly('')");
      await pg.locator('#payOrder > button.row-btn[data-scroll="yearlyCard"]').click(); await espera(600);
      const h = await pg.evaluate(() => { const sb = document.querySelector('#sheet #sheetBody'); if (!sb) return null; const all = [...sb.querySelectorAll('*')].filter(e => e.checkVisibility());
        const caj = all.find(e => e.classList.contains('cajita') && /Apartá al mes|Set aside each month/i.test(e.textContent)); const rows = sb.querySelector('.yr-rows');
        const btns = [...sb.querySelectorAll('button')].filter(e => e.checkVisibility()); const add = btns[btns.length - 1];
        return { caj: caj ? caj.textContent.replace(/\s+/g, ' ') : null, cajArriba: caj && rows ? !!(caj.compareDocumentPosition(rows) & Node.DOCUMENT_POSITION_FOLLOWING) : !!caj, add: add ? add.textContent.trim() : null, yr: money(yearlyMonthly()), addTx: '+ ' + t('add_yearly') }; });
      ok('H «Gastos del año» abre su pantalla (shYrList)', (await tituloHoja(pg)) === tYr, { id, titulo: await tituloHoja(pg), espera: tYr });
      ok('H la pantalla lleva arriba la cajita «Apartá al mes» con lo del mes', h && h.caj && h.cajArriba && h.caj.includes(h.yr), { id, h });
      ok('H y al final «+ Agregar un gasto del año»', h && h.add === h.addTx, { id, h });
      ok('H la pantalla de gastos del año dentro de la pantalla', await dentroHoja(pg), { id });
      await pg.evaluate(() => { const bs = [...document.querySelectorAll('#sheet #sheetBody button')].filter(e => e.checkVisibility()); bs[bs.length - 1].click(); }); await espera(600);
      ok('H «+ Agregar» abre el formulario del gasto del año', (await tituloHoja(pg)) === tForm && !!(await pg.$('#sheet #yAmt')), { id, titulo: await tituloHoja(pg), espera: tForm });
      await cerrarHojas(pg);
      // sin gastos del año: el bloque se queda y su «+ Agregar» funciona
      await estado(pg, 'sin-anual', th); await pg.locator('#yearlyCard button.add').click(); await espera(600);
      ok('H sin gastos del año, «+ Agregar» del bloque abre el formulario', (await tituloHoja(pg)) === tForm, { id, titulo: await tituloHoja(pg) }); await cerrarHojas(pg);
      // sin PRO: «Lo básico» abre la hoja de la app; «Lo que anotaste ›» solo con algo anotado
      for (const st of ['base', 'gastos']) { await estado(pg, st, th); const tEss = await oraculo(pg, 'shEss()'), tAll = st === 'gastos' ? await oraculo(pg, "shBgList('all')") : null;
        await pg.locator('#payOrder > button.row-btn[data-action="ess"]').click(); await espera(600);
        const tt = await tituloHoja(pg); ok('H sin PRO, «Lo básico» abre la hoja de la app (shEss)', tt === tEss, { id: id + st, tt, tEss });
        // K344 (2 dic): desde 6v8.61 punto 6 (P196, Wil 24 nov 01:32:39Z, «La cuenta a la vista») la hoja trae «Lo gastado −{Sg}» debajo del renglón
        // «Lo básico {M}», y al tocarlo abre la lista de lo anotado con el título «Lo básico» (mn_o_ess); antes pedía «Lo que anotaste ›» debajo de su frase
        const la = await pg.evaluate(() => { const sb = document.querySelector('#sheet #sheetBody'); const vis = [...sb.querySelectorAll('button, .row-btn')].filter(e => e.checkVisibility());
          const nom = e => ((e.querySelector('.name') || {}).textContent || '').trim(); const b = vis.find(e => e.tagName === 'BUTTON' && nom(e) === t('pp_spent_k'));
          const ess = vis.find(e => nom(e) === t('mn_o_ess')); const Sg = bgList('basico').reduce((a, x) => a + x.a, 0);
          return { hay: !!b, tx: b ? b.textContent.replace(/\s+/g, ' ').trim() : null, debajo: b && ess ? !!(ess.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING) : null, monto: '−' + money(Sg) }; });
        ok('H «Lo gastado ›» en la hoja de lo básico solo con algo anotado, debajo de «Lo básico» (6v8.61 punto 6)', st === 'gastos' ? la.hay && la.debajo && la.tx.includes(la.monto) : !la.hay, { id: id + st, la });
        if (st === 'gastos' && la.hay) { await pg.evaluate(() => { const b = [...document.querySelectorAll('#sheet #sheetBody button')].filter(e => e.checkVisibility()).find(e => ((e.querySelector('.name') || {}).textContent || '').trim() === t('pp_spent_k')); b.click(); }); await espera(600);
          const tBas = await pg.evaluate(() => t('mn_o_ess'));
          ok('H «Lo gastado» abre la lista de lo anotado con el título «Lo básico» (6v8.61 punto 6)', (await tituloHoja(pg)) === tBas, { id, tt: await tituloHoja(pg), tBas }); }
        await cerrarHojas(pg); }
      // con el PRO: la hoja de grupos desde la fila, «Otros…», bg-go desde Hoy
      await estado(pg, 'pro-pasado', th); const B = await pg.evaluate(() => { const B = bgState(); return { grp: B.grp.map(g => ({ id: g.id, r: g.r, a: g.a, rM: (g.r < 0 ? '−' : '') + money(Math.abs(g.r)), aM: money(g.a), n: typeof bgGNameOf === 'function' ? bgGNameOf(g) : null })), G: B.G, title: t('bg_title') }; });
      const tGrp = await oraculo(pg, "document.querySelector('#bgC_comida') && document.querySelector('#bgC_comida').click()");
      const tEdit = await oraculo(pg, "document.querySelector('#bgEdit') && document.querySelector('#bgEdit').click()");
      const tAllP = await oraculo(pg, "shBgList('all')");
      const hojaPro = async () => pg.evaluate(() => { const sb = document.querySelector('#sheet #sheetBody'); if (!sb) return null; const rows = [...sb.querySelectorAll('button')].filter(e => e.checkVisibility());
        return { titulo: (sb.querySelector('#sheetT') || {}).textContent, rows: rows.map(b => ({ tx: b.textContent.replace(/\s+/g, ' ').trim(), amt: (b.querySelector('.amt') || {}).textContent || '' })) }; });
      const revHoja = async (de) => { const hp = await hojaPro(); ok('H con el PRO, ' + de + ' abre «Lo básico hasta tu día de pago»', hp && hp.titulo === B.title, { id, de, titulo: hp && hp.titulo });
        if (!hp) return; for (const g of B.grp) { const f = hp.rows.find(x => x.amt.replace(/\s/g, '') === g.rM.replace(/\s/g, '') && !/^(Lo que anotaste|Otros)/.test(x.tx));
          ok('H cada grupo es una fila con lo que le queda (bgState)', !!f, { id, de, g: g.id, rM: g.rM, rows: hp.rows.map(x => x.amt) });
          if (f) ok('H «de ₡X» solo cuando es distinto de lo que le queda', f.tx.includes('de ' + g.aM) === (g.r >= 0 && g.r !== g.a), { id, g: g.id, tx: f.tx, r: g.r, a: g.a }); }
        ok('H la hoja de grupos dentro de la pantalla', await dentroHoja(pg), { id, de }); };
      await pg.locator('#payOrder > button.row-btn[data-action="ess"]').click(); await espera(650); await revHoja('la fila «Lo básico»');
      // un grupo › su hoja; «Cambiar montos…» y «Lo que anotaste» › lo mismo que los originales
      const tocar = async re => { const hecho = await pg.evaluate(re => { const b = [...document.querySelectorAll('#sheet #sheetBody button')].filter(e => e.checkVisibility()).find(e => new RegExp(re).test(e.textContent.replace(/\s+/g, ' '))); if (b) b.click(); return !!b; }, re); await espera(650); return hecho; };
      ok('H un grupo (Comida) abre su hoja', (await tocar('^\\s*Comida')) && (await tituloHoja(pg)) === tGrp && !!tGrp, { id, tt: await tituloHoja(pg), tGrp }); await cerrarHojas(pg);
      await pg.locator('#payOrder > button.row-btn[data-action="ess"]').click(); await espera(650);
      ok('H «Cambiar montos, colores y emojis» abre lo mismo que el original', (await tocar('Cambiar montos')) && (await tituloHoja(pg)) === tEdit && !!tEdit, { id, tt: await tituloHoja(pg), tEdit }); await cerrarHojas(pg);
      await pg.locator('#payOrder > button.row-btn[data-action="ess"]').click(); await espera(650);
      ok('H «Lo que anotaste» de la hoja de grupos abre la lista', (await tocar('^\\s*Lo que anotaste')) && (await tituloHoja(pg)) === tAllP, { id, tt: await tituloHoja(pg), tAllP }); await cerrarHojas(pg);
      const otros = pg.locator('#payOrder > button.row-btn[data-scroll="bgCard"], #payOrder > #bgMore');
      if (await otros.count()) { await otros.first().click(); await espera(650); await revHoja('«Otros y lo que te pasaste»'); await cerrarHojas(pg); } else ok('H la fila «Otros y lo que te pasaste» está con G > 0', false, { id, G: B.G });
      // `bg-go` desde Hoy (un botón con data-action="bg-go" puesto en Hoy: así llama la app a bgGo) y «Lo básico» de Hoy si lo hay
      await pg.evaluate(() => { tab = 'today'; render(); }); await espera(400);
      const enHoy = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action="ess"], #view [data-action="bg-go"]')].filter(e => e.checkVisibility()).length);
      if (enHoy) { await pg.locator('#view [data-action="ess"], #view [data-action="bg-go"]').first().click(); await espera(650); await revHoja('«Lo básico» de Hoy'); await cerrarHojas(pg); }
      else NOTA('Hoy no muestra «Lo básico» (data-action ess o bg-go) en el estado pro-pasado: se prueba bg-go con un botón puesto en Hoy');
      await pg.evaluate(() => { const b = document.createElement('button'); b.setAttribute('data-action', 'bg-go'); b.id = 'tpPruebaBgGo'; b.textContent = 'bg-go'; document.getElementById('view').prepend(b); }); await pg.locator('#tpPruebaBgGo').click(); await espera(700);
      await revHoja('`bg-go` desde Hoy'); await cerrarHojas(pg);
    } catch (e) { ok('toques que no se pudieron hacer', false, { w, th, e: String(e.message).slice(0, 300) }); await cerrarHojas(pg).catch(() => {}); }

    // ---------- (b) «Otros» y «Lo que te pasaste» abren «Lo básico hasta tu día de pago» con los renglones de 6v8.61 (K344; antes: sin el PRO listo, shEss con «Lo que anotaste ›») ----------
    for (const st of ['otros-sin-pro', 'bg-pasado']) { const id = `b-${st}·${w}·${dn}`; try {
      await estado(pg, st, th); const tBg = await pg.evaluate(() => t('bg_title'));
      const fila = pg.locator('#payOrder > button.row-btn#bgMore, #payOrder > button.row-btn[data-scroll="bgCard"]');
      if (!(await fila.count())) { ok('(b) sin PRO: la fila «Otros» / «Lo que te pasaste» está', false, { id }); continue; }
      await fila.first().click(); await espera(650);
      // K344 (2 dic): en la beta el PRO va siempre prendido (6v8.45, «Sin PRO», Wil 20 nov 06:39:47Z) y «sin el PRO listo» no existe; la fila abre
      // «Lo básico hasta tu día de pago» y, sin grupos, la hoja trae los renglones de 6v8.61 (Wil 24 nov 01:32:39Z): «Lo gastado −{Sg}» (o «₡0» sin
      // toque, 6v8.61 punto 7) y, con «Otros», «Otros {O}» aparte. Antes pedía shEss con «Lo que anotaste ›»
      const h = await pg.evaluate(() => { const sb = document.querySelector('#sheet #sheetBody'); if (!sb) return null; const B = bgState();
        const vis = [...sb.querySelectorAll('button, .row-btn')].filter(e => e.checkVisibility()); const nom = e => ((e.querySelector('.name') || {}).textContent || '').trim(); const am = e => ((e.querySelector('.amt') || {}).textContent || '').replace(/\s+/g, '');
        const gas = vis.find(e => nom(e) === t('pp_spent_k')), otr = vis.find(e => e.tagName === 'BUTTON' && nom(e) === t('bg_other'));
        const gasOk = !!gas && (B.Sg > 0 ? gas.tagName === 'BUTTON' && am(gas) === ('−' + money(B.Sg)).replace(/\s+/g, '') : gas.tagName !== 'BUTTON' && am(gas) === money(0).replace(/\s+/g, ''));
        const otrOk = B.O > 0 ? !!otr && am(otr) === money(B.O).replace(/\s+/g, '') : !otr;
        return { ok: !B.ok && gasOk && otrOk, gruposOk: B.ok, Sg: B.Sg, O: B.O, gastado: gas && am(gas), otros: otr && am(otr) }; });
      ok('(b) «Otros» o «Lo que te pasaste» abre «Lo básico hasta tu día de pago» con «Lo gastado» y, si hay, «Otros» (6v8.45 y 6v8.61)', (await tituloHoja(pg)) === tBg && h && h.ok, { id, titulo: await tituloHoja(pg), tBg, h });
      await cerrarHojas(pg); } catch (e) { ok('(b) sin PRO: no se pudo tocar la fila', false, { id, e: String(e.message).slice(0, 200) }); await cerrarHojas(pg).catch(() => {}); } }

    // ---------- (c) el recorrido del PRO: un paso en la fila «Lo básico», #bgCard no se destapa (6v8.29); al terminar las barritas siguen ----------
    try { const id = `c-recorrido·${w}·${dn}`; await estado(pg, 'pro', th);
      await pg.evaluate(() => startTour('pro')); await espera(1500);
      // K344 (2 dic): desde la fila 39 (spec 6v8.29, Wil 16 nov 23:06:29Z a 23:08:07Z) el recorrido del PRO es UN paso en la fila «Lo básico» y
      // #bgCard ya no se destapa (v8/js/58-recorrido-pasos.js). Antes: #bgCard se veía y el hueco la rodeaba, a 390 como la v7.114, y cada paso
      // siguiente iluminaba algo de #bgCard. Las tres reglas miden ahora lo votado
      const c = await pg.evaluate(() => { const R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return { l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; };
        const bc = document.getElementById('bgCard'), ho = document.getElementById('tourHole'), fe = document.querySelector('#payOrder > button.row-btn[data-action="ess"]');
        // la tinta de la fila: sus renglones de texto y sus barritas (regla 3 de la capa 59: una fila del medio se ilumina por su tinta, a 9 px)
        const tinta = e => { if (!e) return null; let l = 1e9, t = 1e9, r = -1e9, b = -1e9, n = 0; const m = q => { if (q.width > 1 && q.height > 1) { l = Math.min(l, q.left); t = Math.min(t, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom); n++; } };
          const tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); for (let x = tw.nextNode(); x; x = tw.nextNode()) { if (!x.nodeValue.trim() || !x.parentElement.checkVisibility()) continue; const g = document.createRange(); g.selectNodeContents(x); [...g.getClientRects()].forEach(m); }
          e.querySelectorAll('img,svg,canvas,.bar,[class*=riel],[class*=bar]').forEach(x => { if (x.checkVisibility()) m(x.getBoundingClientRect()); }); return n ? { l, t, r, b, w: r - l, h: b - t } : null; };
        return { vis: !!bc && bc.checkVisibility() && bc.getBoundingClientRect().height > 0, fila: fe && fe.checkVisibility() ? R(fe) : null, tinta: fe && fe.checkVisibility() ? tinta(fe) : null, hole: ho && ho.checkVisibility() ? R(ho) : null, H: innerHeight }; });
      const hb = c.hole, bb = c.tinta; const rodea = !!(hb && bb && hb.l <= bb.l + 0.5 && bb.l - hb.l <= 16 && hb.r >= bb.r - 0.5 && hb.r - bb.r <= 16 && hb.t <= bb.t + 0.5 && bb.t - hb.t <= 16 && hb.b >= bb.b - 0.5 && hb.b - bb.b <= 16);
      ok('(c) durante el recorrido del PRO el hueco rodea la tinta de la fila «Lo básico» (6v8.29; regla 3 de la capa 59)', rodea, { id, fila: c.fila && [c.fila.l, c.fila.t, c.fila.w, c.fila.h].map(Math.round), tinta: bb && [bb.l, bb.t, bb.w, bb.h].map(Math.round), hueco: hb && [hb.l, hb.t, hb.w, hb.h].map(Math.round) });
      ok('(c) durante el recorrido del PRO #bgCard no se destapa (6v8.29)', !c.vis, { id, visible: c.vis });
      // los pasos siguientes con «Siguiente», como la persona, hasta que termina
      let pasos = 1, malos = [];
      for (let i = 0; i < 8; i++) { const sig = pg.locator('#tourNext'); if (!(await sig.count()) || !(await sig.first().isVisible())) break; await sig.first().click(); await espera(1100);
        const s = await pg.evaluate(() => { const ho = document.getElementById('tourHole'), tl = typeof tourI === 'number' ? tourI : -1; if (tl < 0 || !ho || !ho.checkVisibility()) return null; const r = ho.getBoundingClientRect(), bc = document.getElementById('bgCard'), B = bc && bc.checkVisibility() ? bc.getBoundingClientRect() : null; return { tl, w: r.width, h: r.height, t: r.top, b: r.bottom, H: innerHeight, bg: !!B && B.height > 0 && r.left < B.right && r.right > B.left && r.top < B.bottom && r.bottom > B.top }; });
        if (!s) break; pasos++; if (!(s.w >= 40 && s.h >= 30 && s.b > 0 && s.t < s.H && s.bg)) malos.push(s); }
      ok('(c) el recorrido del PRO tiene un solo paso (6v8.29)', pasos === 1, { id, pasos, malos });
      await espera(600); const fin = await pg.evaluate(() => typeof tourI === 'number' ? tourI : -1);
      if (fin >= 0) { await pg.evaluate(() => endTour()); await espera(600); }
      const d = await pg.evaluate(() => { const bc = document.getElementById('bgCard'); const filas = [...document.querySelectorAll('#payOrder > button.row-btn')].filter(b => b.checkVisibility());
        return { visBg: !!bc && bc.checkVisibility() && bc.getBoundingClientRect().height > 0, filas: filas.length, conPct: filas.filter(b => [...b.querySelectorAll('*')].some(e => /^\s*(<\s*1|\d+)\s*%\s*$/.test(e.textContent) && e.checkVisibility())).length }; });
      ok('(c) al terminar el recorrido #bgCard se esconde otra vez y las barritas siguen', !d.visBg && d.filas > 0 && d.conPct === d.filas, { id, d, terminoSolo: fin < 0 });
      const r = await leer(pg); revisar(r, id + '·después');
    } catch (e) { ok('(c) el recorrido del PRO no se pudo correr', false, { w, th, e: String(e.message).slice(0, 200) }); await pg.evaluate(() => { try { endTour(); } catch (e) {} }).catch(() => {}); }

    // ---------- (d) cambiar el ancho sin render (440 → 320): todo se mide otra vez ----------
    if (w === 440) for (const st of ['gastos', 'pro-gastos', 'bg-pasado', 'mil-por-ciento', 'largo']) { const id = `d-${st}·440→320·${dn}`; try {
      await estado(pg, st, th); await pg.setViewportSize({ width: 320, height: 568 }); await espera(700);
      const r = await leer(pg); const F = r.filas.filter(f => f.key !== '?');
      ok('(d) al pasar de 440 a 320 sin render, la frase de lo básico y los porcentajes quedan dentro de su fila', F.length > 0 && F.every(f => f.dentroFila && f.dentro), { id, fuera: F.filter(f => !f.dentroFila || !f.dentro).map(f => f.key) });
      ok('(d) … y no hay scroll de lado', r.scroll <= 0 && r.W === 320, { id, scroll: r.scroll, W: r.W });
      ok('(d) … y las barritas se miden otra vez (ancho = monto ÷ lo que te llega × riel, riel = fila − 52 px o más corto con cuatro cifras)', F.filter(f => f.key !== 'llega' && f.riel).every(f => { const m = Math.round(f.dato || 0), a = m > 0 ? Math.max(4, Math.min(1, m / r.inc) * f.riel.w) : 0; const rielOk = parseInt(norm(f.pct), 10) >= 1000 ? f.riel.w <= f.fila.w - 52 + 1 : Math.abs(f.riel.w - (f.fila.w - 52)) <= 1; return rielOk && Math.abs((f.llena ? f.llena.w : 0) - a) <= 1; }), { id, filas: F.map(f => [f.key, f.riel && Math.round(f.riel.w), Math.round(f.fila.w), f.llena && Math.round(f.llena.w)]) });
      const ess = F.find(f => f.key === 'ess'); if (ess && ess.frase) ok('(d) … la barrita de lo básico sigue entre el nombre y la frase', ess.riel && ess.riel.t >= ess.frase.nameBottom - 0.5 && ess.riel.b <= ess.frase.top + 0.5, { id, riel: ess.riel, frase: ess.frase.top });
      ok('(d) … el porcentaje a 8 px o más de su barrita', F.every(f => !f.pctR || (f.cerca !== null && f.cerca >= 7.5)), { id, cerca: F.map(f => [f.key, f.cerca && +f.cerca.toFixed(1)]) });
    } catch (e) { ok('(d) no se pudo cambiar el ancho', false, { id, e: String(e.message).slice(0, 200) }); } finally { await pg.setViewportSize({ width: 440, height: ALTO[440] }); await espera(200); } }

    // ---------- K. movimiento al entrar a la pestaña ----------
    try { const id = `mov·${w}·${dn}`; await estado(pg, 'base', th); await pg.evaluate(() => { tab = 'today'; render(); }); await espera(400);
      const m = await pg.evaluate(async () => { const fills = () => [...document.querySelectorAll('#payOrder button.row-btn')].map(b => { const rr = [...b.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.height <= 8 && r.width > 40 && !e.textContent.trim(); }); const riel = rr.find(e => e.children.length) || rr[0]; return riel && riel.children[0] ? riel.children[0] : null; }).filter(Boolean);
        const nav = document.querySelector('nav [data-action=tab][data-tab=savings]'); if (nav) nav.click(); else { tab = 'savings'; render(); }
        await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); const F = fills(); const w0 = F.map(e => e.getBoundingClientRect().width);
        const an = F.map(e => e.getAnimations().map(a => { const tm = a.effect.getComputedTiming(); return { del: +a.effect.getTiming().delay || 0, fin: tm.endTime }; }));
        const t0 = performance.now(); await new Promise(r => setTimeout(r, 900)); const w9 = F.map(e => e.getBoundingClientRect().width); return { w0, w9, an, dt: performance.now() - t0 }; });
      await espera(500); const fin = await pg.evaluate(() => 1); void fin;
      const final = (await leer(pg)).filas.filter(f => f.key !== '?').map(f => f.llena ? f.llena.w : 0);
      ok('K al entrar, las barritas empiezan en cero', m.w0.length > 0 && m.w0.every((x, i) => x <= Math.max(1, 0.25 * (final[i] || 0))), { id, w0: m.w0.map(x => +x.toFixed(1)), final });
      ok('K terminan antes de 0,9 s', m.w9.length === final.length && m.w9.every((x, i) => Math.abs(x - final[i]) <= 1) && m.an.every(a => a.every(x => x.fin <= 900)), { id, w9: m.w9.map(x => +x.toFixed(1)), final, fin: m.an.map(a => a.map(x => x.fin)) });
      const dels = m.an.map(a => a.length ? Math.min(...a.map(x => x.del)) : null);
      ok('K en cascada (cada barrita sale después de la anterior)', dels.every(x => x !== null) && dels.every((x, i) => i === 0 || x >= dels[i - 1]) && dels[dels.length - 1] > dels[0], { id, dels });
    } catch (e) { ok('movimiento que no se pudo medir', false, { w, th, e: String(e.message).slice(0, 200) }); }
    errores.push(...pg.__err.map(e => `${w}·${dn}: ${e}`)); await ctx.close(); }

  // ---------- K. reducir movimiento: ya puestas ----------
  for (const w of [ANCHOS[0]]) { const [ctx, pg] = await nueva(w, 'light', true); await estado(pg, 'base', 'light'); await pg.evaluate(() => { tab = 'today'; render(); }); await espera(300);
    const m = await pg.evaluate(async () => { const nav = document.querySelector('nav [data-action=tab][data-tab=savings]'); if (nav) nav.click(); else { tab = 'savings'; render(); }
      await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      return [...document.querySelectorAll('#payOrder button.row-btn')].map(b => { const rr = [...b.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.height <= 8 && r.width > 40 && !e.textContent.trim(); }); const riel = rr.find(e => e.children.length) || rr[0]; const f = riel && riel.children[0]; return f ? { w: f.getBoundingClientRect().width, an: f.getAnimations().filter(a => a.playState === 'running').length } : null; }).filter(Boolean); });
    await espera(1100); const final = (await leer(pg)).filas.filter(f => f.key !== '?').map(f => f.llena ? f.llena.w : 0);
    ok('K con «Reducir movimiento», las barritas ya puestas al entrar', m.length > 0 && m.length === final.length && m.every((x, i) => Math.abs(x.w - final[i]) <= 1 && x.an === 0), { w, m, final });
    errores.push(...pg.__err.map(e => `reducir·${w}: ${e}`)); await ctx.close(); }

  await br.close(); matar();
  ok('L sin errores de consola', errores.length === 0, { errores: errores.slice(0, 5) });
  let bien = 0, de = 0, mal = 0; for (const k of Object.keys(res).sort()) { const x = res[k]; bien += x.bien; de += x.de; if (x.bien !== x.de) mal++;
    console.log((x.bien === x.de ? 'OK    ' : 'FALLA ') + k + ': ' + x.bien + ' de ' + x.de + (x.fallas.length ? '\n        ' + x.fallas.join('\n        ') : '')); }
  for (const n of nota) console.log('NOTA  ' + n);
  console.log(`pantallas: ${pantallas} · app: ${APPDIR}`);
  console.log(`${bien} de ${de}` + (mal ? ` · ${mal} reglas con fallas` : ' · todo pasa'));
  process.exit(mal ? 1 : 0); })().catch(e => { console.log('ERROR de la prueba', e); matar(); process.exit(1); });
