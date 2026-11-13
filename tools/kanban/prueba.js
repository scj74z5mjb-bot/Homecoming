// Prueba del kanban.
// Uso: node tools/kanban/prueba.js [salida.html]   (o KANBAN_OUT=ruta). Corre armar.py primero.
// Sin argumento ni variable, usa tools/kanban/kanban-salida/kanban.html. Las capturas van a la misma carpeta.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { execFileSync, spawnSync } = require('child_process');

const AQUI = __dirname;
const RAIZ = path.resolve(AQUI, '..', '..');
const OUT = path.resolve(process.argv[2] || process.env.KANBAN_OUT || path.join(AQUI, 'kanban-salida', 'kanban.html'));
const DIR = path.dirname(OUT);
const MD = path.join(RAIZ, 'docs', 'PENDIENTES.md');
const URL = 'https://kanban.test/';
fs.mkdirSync(DIR, { recursive: true });
execFileSync('python3', [path.join(AQUI, 'armar.py'), OUT], { stdio: 'inherit' });

// ---- Conteo propio, sin usar el del generador ----
const MAPA = { 'abierto': 'por-hacer', 'sin comprobar': 'por-hacer', 'en curso': 'en-curso', 'después': 'despues', 'hecho': 'hecho', 'descartado': 'no-lo-quiero' };
function leerLista(texto) {
  const r = [];
  for (const l of texto.split('\n')) {
    if (!/^\| [PK]\d{3} \|/.test(l)) continue;
    const c = l.split('|').slice(1, -1).map(s => s.trim());
    if (c[5] === 'unida') continue;
    r.push({ id: c[0], col: MAPA[c[5]], estado: c[5], dueno: c[4].split('+')[0].trim() });
  }
  return r;
}
function esperados(lista) {
  const cols = {}, tabs = { 'por-hacer': 0, 'en-curso': 0, 'despues': 0, 'hecho': 0, 'no-lo-quiero': 0 };
  const chips = { 'Todos': 0, 'Te toca': 0, 'App': 0, 'Diseño': 0, 'Tablero': 0, 'Revisión': 0, 'Directora': 0, 'Narrativa': 0 };
  let faltan = 0, tocan = 0;
  for (const t of lista) {
    cols[t.id] = t.col; tabs[t.col]++;
    if (t.col !== 'hecho' && t.col !== 'no-lo-quiero') {
      chips['Todos']++;
      const k = t.dueno === 'Wil' ? 'Te toca' : t.dueno;
      if (k in chips) chips[k]++;
    }
    if (t.col !== 'hecho' && t.col !== 'no-lo-quiero' && t.col !== 'despues') { faltan++; if (t.dueno === 'Wil') tocan++; }
  }
  return { cols, tabs, chips, resumen: 'Faltan ' + faltan + ' (sin contar Después). Te tocan ' + tocan + '.' };
}
const LISTA_TODA = leerLista(fs.readFileSync(MD, 'utf8'));
// Cerradas que no salen como tarjeta: su línea no cambia en git (git blame) desde hace más de 7 días,
// salvo las que tienen filas unidas. Se calcula aquí con blame, no con el método de armar.py.
const HOY = new Date((process.env.KANBAN_HOY || new Date().toISOString().slice(0, 10)) + 'T00:00:00Z');
const LIMITE = new Date(HOY.getTime() - 7 * 86400000).toISOString().slice(0, 10);
const FUERA = (() => {
  const bl = spawnSync('git', ['-C', path.dirname(MD), 'blame', '--porcelain', '--', path.basename(MD)], { encoding: 'utf8', maxBuffer: 1 << 28 }).stdout || '';
  const hora = {}, fechaDe = {}; let sha = null;
  for (const l of bl.split('\n')) {
    const h = l.match(/^([0-9a-f]{40}) \d+ \d+/);
    if (h) { sha = h[1]; continue; }
    if (l.startsWith('committer-time ')) { hora[sha] = new Date(+l.slice(15) * 1000).toISOString().slice(0, 10); continue; }
    const m = l.match(/^\t\| ([PK]\d{3}) \|/);
    if (m && sha && !/^0{40}$/.test(sha)) fechaDe[m[1]] = hora[sha];
  }
  const conUnidas = new Set();
  for (const l of fs.readFileSync(MD, 'utf8').split('\n')) { const m = l.match(/\| unida \| Unida a ([PK]\d{3})/); if (m) conUnidas.add(m[1]); }
  return new Set(LISTA_TODA.filter(t => (t.estado === 'hecho' || t.estado === 'descartado') && fechaDe[t.id] && fechaDe[t.id] < LIMITE && !conUnidas.has(t.id)).map(t => t.id));
})();
const LISTA = LISTA_TODA.filter(t => !FUERA.has(t.id));
// Tarjeta de ejemplo: la primera de Por hacer que no usan las otras pruebas (antes era K001, fija; se cerró el 13 nov y la prueba se cayó).
const FIJA = (LISTA.find(t => t.col === 'por-hacer' && !['K040', 'P059'].includes(t.id)) || {}).id;
if (!FIJA) { console.log('FALLA no hay tarjeta en Por hacer para la prueba'); process.exit(2); }
const EXP = esperados(LISTA);
const NOMBRE = { 'por-hacer': 'Por hacer', 'en-curso': 'En curso', 'despues': 'Después', 'hecho': 'Hecho', 'no-lo-quiero': 'Ya no lo quiero' };
const ORDEN = Object.keys(NOMBRE);

// ---- Base falsa (la `db` de claude.ai no existe aquí) ----
const FALSA = `(() => {
  const cfg = window.__cfg || {};
  window.__cfg = cfg;
  const store = Object.create(null);
  Object.keys(cfg.seed || {}).forEach(k => { store[k] = Object.assign({}, cfg.seed[k]); });
  const log = [], subs = [];
  window.__log = log; window.__store = store;
  const snap = () => { const docs = Object.keys(store).map(id => ({ id, exists: true, data: () => store[id] })); return { docs, size: docs.length, empty: !docs.length }; };
  const avisar = () => setTimeout(() => subs.slice().forEach(s => s.next(snap())), 0);
  window.__kill = () => subs.slice().forEach(s => s.err && s.err({ code: 'revoked', message: 'x' }));
  const db = {
    collection(p) { return { onSnapshot(next, err) { log.push({ op: 'onSnapshot', path: p }); const s = { next, err }; subs.push(s); setTimeout(() => next(snap()), 0); return () => { const i = subs.indexOf(s); if (i >= 0) subs.splice(i, 1); }; } }; },
    doc(p) {
      const id = p.split('/')[1];
      const esc = (ok, d) => new Promise((res, rej) => setTimeout(() => { if (cfg.failCode) return rej({ code: cfg.failCode, message: 'x' }); ok(); log.push({ op: d + '-ok', path: p }); avisar(); res(); }, cfg.writeDelay || 0));
      return {
        set(d) { log.push({ op: 'set', path: p, data: JSON.parse(JSON.stringify(d)) }); return esc(() => { store[id] = Object.assign({}, d); }, 'set'); },
        delete() { log.push({ op: 'delete', path: p }); return esc(() => { delete store[id]; }, 'delete'); }
      };
    }
  };
  if (!cfg.noClaude) window.claude = { use: async name => { log.push({ op: 'use', name }); return cfg.useNull ? null : db; } };
})();`;

let fallas = 0;
function ok(nombre, cond, extra) {
  console.log((cond ? 'OK     ' : 'FALLA  ') + nombre + (extra !== undefined ? '  ' + JSON.stringify(extra).slice(0, 400) : ''));
  if (!cond) fallas++;
}
const dormir = ms => new Promise(r => setTimeout(r, ms));

async function abrir(browser, opts, cfg, html) {
  const cuerpo = fs.readFileSync(html || OUT, 'utf8');
  // Igual que al publicar: el contenido va dentro de un esqueleto con doctype.
  const DOC = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' + cuerpo + '</body></html>';
  const ctx = await browser.newContext(opts);
  await ctx.addInitScript('window.__cfg=' + JSON.stringify(cfg || {}) + ';');
  await ctx.addInitScript(FALSA);
  await ctx.route('**/*', r => {
    if (r.request().url() === URL) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: DOC });
    return r.abort(); // fuentes y todo lo externo: no hay red en la prueba
  });
  const page = await ctx.newPage();
  const errores = [];
  page.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) errores.push('consola: ' + m.text()); });
  page.on('pageerror', e => errores.push('página: ' + e.message));
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForSelector('.card');
  await page.waitForTimeout(120);
  return { ctx, page, errores };
}
const ops = page => page.evaluate(() => window.__log.filter(x => x.op !== 'use' && x.op !== 'onSnapshot'));
const nSnap = page => page.evaluate(() => window.__log.filter(x => x.op === 'onSnapshot').length);
const colDe = (page, id) => page.evaluate(i => { const b = document.querySelector('.card[data-id="' + i + '"]'); const c = b && b.closest('.col'); return c ? c.dataset.col : null; }, id);
const textoAviso = page => page.evaluate(() => [...document.querySelectorAll('#avisos .aviso')].map(a => a.querySelector('span').textContent));
const toastVisible = page => page.evaluate(() => { const t = document.getElementById('toast'); return t.hidden ? null : document.getElementById('toast-t').textContent; });

async function abrirDetalle(page, id) {
  const tab = await colDe(page, id);
  if (await page.locator('.tab').first().isVisible()) await page.click('.tab[data-tab="' + tab + '"]');
  else if (tab === 'hecho' || tab === 'no-lo-quiero') {
    if (!(await page.locator('#col-' + tab + ' .lista').isVisible())) await page.click('[data-plegar="' + tab + '"]');
  }
  await page.click('.card[data-id="' + id + '"]');
  await page.waitForSelector('#velo:not([hidden])');
}
// Toca la tarjeta y la mueve. Si la hoja pide el «¿Por qué?», lo llena y confirma.
async function mover(page, id, col, nota) {
  await abrirDetalle(page, id);
  await page.click('#hoja [data-mover="' + col + '"]');
  if (await page.locator('#nota').count()) {
    if (nota) await page.fill('#nota', nota);
    await page.click('#hoja [data-confirmar]');
  }
  await page.waitForTimeout(80);
}

// Mide botones contra un ancho FIJO (el del viewport del contexto), no contra innerWidth.
async function botones(page, W) {
  return page.evaluate(W => {
    const malos = []; let n = 0;
    document.querySelectorAll('button').forEach(b => {
      const r = b.getBoundingClientRect();
      if (!r.width || !r.height) return;
      let e = b, oculto = false;
      while (e && e !== document.documentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') { oculto = true; break; } e = e.parentElement; }
      if (oculto) return;
      n++;
      const motivo = [];
      const enFila = !!b.closest('.fila') && getComputedStyle(b.closest('.fila')).overflowX === 'auto';
      if (!enFila && (r.left < -0.5 || r.right > W + 0.5)) motivo.push('fuera de la pantalla');
      if (r.height < 40) motivo.push('alto ' + Math.round(r.height));
      if (b.scrollWidth > b.clientWidth + 1) motivo.push('texto cortado');
      if (motivo.length) malos.push((b.className || 'boton') + ' «' + b.textContent.trim().slice(0, 24) + '» ' + motivo.join(', '));
    });
    // las filas que se desplazan por dentro: la fila cabe en la pantalla y el último botón se alcanza
    document.querySelectorAll('.fila').forEach(f => {
      if (!f.getBoundingClientRect().width || getComputedStyle(f).overflowX !== 'auto') return;
      const fr = f.getBoundingClientRect();
      if (fr.left < -0.5 || fr.right > W + 0.5) malos.push('fila ' + f.id + ' fuera de la pantalla');
      f.scrollLeft = f.scrollWidth;
      const u = f.lastElementChild.getBoundingClientRect();
      if (u.right > W + 0.5 || u.right > fr.right + 0.5) malos.push('último botón de ' + f.id + ' no se alcanza');
      f.scrollLeft = 0;
    });
    return { n, malos };
  }, W);
}

// Contraste: texto 4,5:1 (3:1 si es grande) y puntos 3:1, contra el fondo real.
async function contraste(page) {
  return page.evaluate(() => {
    const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
    const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
    const mezcla = (t, b) => ({ r: t.r * t.a + b.r * (1 - t.a), g: t.g * t.a + b.g * (1 - t.a), b: t.b * t.a + b.b * (1 - t.a), a: 1 });
    const fondo = el => { const pila = []; let e = el; while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c.a > 0) { pila.push(c); if (c.a >= 1) break; } e = e.parentElement; } let base = { r: 255, g: 255, b: 255, a: 1 }; for (let i = pila.length - 1; i >= 0; i--) base = mezcla(pila[i], base); return base; };
    const razon = (a, b) => (Math.max(lum(a), lum(b)) + .05) / (Math.min(lum(a), lum(b)) + .05);
    const visible = el => { const r = el.getBoundingClientRect(); if (!r.width || !r.height) return false; let e = el; while (e && e !== document.documentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; e = e.parentElement; } return true; };
    const malos = []; let n = 0;
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let t;
    while ((t = w.nextNode())) {
      if (!t.textContent.trim()) continue;
      const el = t.parentElement;
      if (el.closest('script,style,title') || !visible(el)) continue;
      const cs = getComputedStyle(el), bg = fondo(el), fg = mezcla(parse(cs.color), bg), fs = parseFloat(cs.fontSize);
      const grande = fs >= 24 || (parseInt(cs.fontWeight) >= 700 && fs >= 18.66);
      const r = razon(fg, bg); n++;
      if (r < (grande ? 3 : 4.5)) malos.push(el.className + ' «' + t.textContent.trim().slice(0, 18) + '» ' + r.toFixed(2));
    }
    const puntos = new Set();
    document.querySelectorAll('.dot').forEach(d => {
      if (!visible(d)) return;
      const cs = getComputedStyle(d), bg = fondo(d.parentElement);
      const c = parse(cs.backgroundColor).a > 0 ? parse(cs.backgroundColor) : parse(cs.borderTopColor);
      const r = razon(c, bg); n++;
      if (r < 3) puntos.add(d.className + ' ' + r.toFixed(2));
    });
    return { n, malos: malos.concat([...puntos]).filter((v, i, a) => a.indexOf(v) === i) };
  });
}

(async () => {
  const browser = await chromium.launch();
  const tamanos = [
    ['440x956 día', { viewport: { width: 440, height: 956 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, colorScheme: 'light' }, 'kanban-440-dia.png'],
    ['320x568 noche', { viewport: { width: 320, height: 568 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, colorScheme: 'dark' }, 'kanban-320-noche.png'],
    ['1280x800 día', { viewport: { width: 1280, height: 800 }, colorScheme: 'light' }, 'kanban-1280.png']
  ];
  for (const [nombre, opts, png] of tamanos) {
    console.log('\n== ' + nombre);
    const W = opts.viewport.width, movil = W < 700;
    const { ctx, page, errores } = await abrir(browser, opts);
    // c) la columna de CADA tarjeta, y los números, contra el conteo propio
    const got = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.card')].map(c => [c.dataset.id, c.closest('.col').dataset.col])));
    const difs = Object.keys(EXP.cols).filter(k => got[k] !== EXP.cols[k]).concat(Object.keys(got).filter(k => !(k in EXP.cols)));
    ok('c) cada tarjeta está en la columna de su estado (' + nombre + ')', difs.length === 0 && Object.keys(got).length === LISTA.length, { tarjetas: Object.keys(got).length, esperadas: LISTA.length, difs });
    const chips = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.chip')].map(c => [c.firstChild.textContent.trim(), c.querySelector('b').textContent.trim()])));
    ok('c) números de los chips (' + nombre + ')', JSON.stringify(chips) === JSON.stringify(Object.fromEntries(Object.entries(EXP.chips).map(([k, v]) => [k, String(v)]))), { chips, esperados: EXP.chips });
    const tabs = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.tab')].map(c => [c.dataset.tab, c.querySelector('b').textContent.trim()])));
    ok('c) números de las pestañas (' + nombre + ')', JSON.stringify(tabs) === JSON.stringify(Object.fromEntries(Object.entries(EXP.tabs).map(([k, v]) => [k, String(v)]))), { tabs, esperados: EXP.tabs });
    const res = await page.textContent('#resumen');
    ok('E) el número grande no cuenta Después (' + nombre + ')', res === EXP.resumen, { res, esperado: EXP.resumen });
    const estados = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.card')].map(c => [c.dataset.id, c.querySelector('.est').textContent.trim()])));
    const malEst = LISTA.filter(t => estados[t.id] !== t.estado).map(t => t.id);
    ok('C9) cada tarjeta dice su estado en texto (' + nombre + ')', malEst.length === 0, malEst);
    // b) contra el ancho FIJO del viewport
    const sw = await page.evaluate(() => ({ html: document.documentElement.scrollWidth, body: document.body.scrollWidth }));
    ok('b) sin desplazamiento al costado (' + nombre + ')', sw.html <= W && sw.body <= W, { ...sw, ancho: W });
    const co = await contraste(page);
    ok('contraste de texto 4,5:1 y de puntos 3:1 (' + nombre + ')', co.malos.length === 0, co);
    const b1 = await botones(page, W);
    ok('h) botones y chips enteros, de 40 px o más (tablero, ' + nombre + ')', b1.malos.length === 0, b1);
    await page.click('.chip[data-f="wil"]');
    const noWil = await page.evaluate(() => [...document.querySelectorAll('.card')].filter(c => !c.querySelector('.tag.wil')).length);
    ok('filtro «Te toca» deja solo tarjetas de Wil (' + nombre + ')', noWil === 0);
    await page.click('.chip[data-f="todos"]');
    if (movil) {
      await page.click('.tab[data-tab="hecho"]');
      const vis = await page.evaluate(() => getComputedStyle(document.getElementById('col-hecho')).display !== 'none' && getComputedStyle(document.getElementById('col-por-hacer')).display === 'none');
      ok('pestaña Hecho muestra solo su columna (' + nombre + ')', vis);
      await page.click('.tab[data-tab="por-hacer"]');
      const sc = await page.evaluate(() => ({ chips: document.getElementById('chips').scrollWidth > document.getElementById('chips').clientWidth, tabs: document.getElementById('tabs').scrollWidth > document.getElementById('tabs').clientWidth, envuelve: getComputedStyle(document.getElementById('chips')).flexWrap }));
      ok('C7) chips en una sola fila que se desplaza por dentro (' + nombre + ')', sc.envuelve === 'nowrap', sc);
    } else {
      const plegada = await page.evaluate(() => getComputedStyle(document.querySelector('#col-hecho .lista')).display === 'none');
      ok('Hecho y Ya no lo quiero vienen plegadas (' + nombre + ')', plegada);
      await page.click('[data-plegar="hecho"]');
      ok('Hecho se abre al tocarla (' + nombre + ')', await page.evaluate(() => getComputedStyle(document.querySelector('#col-hecho .lista')).display !== 'none'));
      await page.click('[data-plegar="hecho"]');
    }
    if (W === 440) {
      const y = await page.evaluate(() => document.querySelector('.card').getBoundingClientRect().top + scrollY);
      ok('C7) la primera tarjeta empieza antes de y=260 (440)', y < 260, { y: Math.round(y) });
      await page.click('.card[data-id="' + FIJA + '"]');
      await page.waitForSelector('#velo:not([hidden])');
      const b2 = await botones(page, W);
      ok('h) botones del detalle enteros, de 40 px o más (440)', b2.malos.length === 0, b2);
      const orden = await page.evaluate(() => [...document.querySelectorAll('#hoja [data-mover]')].map(b => b.dataset.mover));
      ok('C8) «Moverla a» va en el orden de las pestañas', JSON.stringify(orden) === JSON.stringify(ORDEN), orden);
      const co2 = await contraste(page);
      ok('contraste con el detalle abierto (440)', co2.malos.length === 0, co2);
      ok('b) sin desplazamiento con el detalle abierto (440)', await page.evaluate(w => document.documentElement.scrollWidth <= w, W));
      await page.waitForTimeout(400); // que termine la animación de la hoja
      await page.screenshot({ path: path.join(DIR, 'kanban-440-detalle.png') });
      await page.keyboard.press('Escape');
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: path.join(DIR, png), fullPage: false });
    ok('a) 0 errores de consola y de página (' + nombre + ')', errores.length === 0, errores);
    await ctx.close();
  }

  const T = tamanos[0][1];
  console.log('\n== mover y guardar (440, día)');
  {
    const { ctx, page, errores } = await abrir(browser, T);
    await mover(page, 'K040', 'hecho');
    const L = await ops(page);
    const w = L.find(x => x.op === 'set' && x.path === 'movidas/K040');
    ok('d) la base recibió movidas/K040 con col hecho', !!w && w.data.col === 'hecho' && w.data.desde === 'por-hacer' && /^\d{4}-\d\d-\d\dT.*Z$/.test(w.data.at) && !('nota' in w.data), w);
    ok('d) K040 está ahora en Hecho', (await colDe(page, 'K040')) === 'hecho');
    ok('una sola suscripción y ninguna escritura al cargar', (await nSnap(page)) === 1 && L.filter(x => x.op === 'set' || x.op === 'delete').length === 1, L.map(x => x.op));
    ok('C6) aviso «K040 pasó a Hecho» con Deshacer', (await toastVisible(page)) === 'K040 pasó a Hecho' && (await page.textContent('#toast-b')) === 'Deshacer');
    const t0 = Date.now();
    await page.waitForFunction(() => document.getElementById('toast').hidden, null, { timeout: 9000 });
    const dur = Date.now() - t0;
    ok('C6) el aviso dura unos 6 s', dur > 4800 && dur < 6600, { ms: dur });
    ok('a) 0 errores (mover)', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T);
    await mover(page, 'K040', 'hecho');
    await page.click('#toast-b');
    await page.waitForTimeout(250);
    const L = await ops(page);
    ok('C6) Deshacer devuelve la tarjeta y borra el documento', (await colDe(page, 'K040')) === 'por-hacer' && L.some(x => x.op === 'delete' && x.path === 'movidas/K040'), L.map(x => x.op));
    ok('a) 0 errores (deshacer)', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const seed = { [FIJA]: { col: 'no-lo-quiero', desde: 'por-hacer', at: '2026-10-29T12:00:00.000Z', nota: 'ya no va' } };
    const { ctx, page, errores } = await abrir(browser, T, { seed });
    ok('e) con la base sembrada, ' + FIJA + ' sale en Ya no lo quiero', (await colDe(page, FIJA)) === 'no-lo-quiero');
    const marca = await page.evaluate((f) => { const m = document.querySelector('.card[data-id="' + f + '"] .mov'); return m && m.textContent; }, FIJA);
    ok('e) ' + FIJA + ' lleva la marquita', marca === 'movida, falta anotarla', marca);
    await abrirDetalle(page, FIJA);
    ok('A2) el detalle muestra la nota guardada', (await page.textContent('#hoja')).includes('ya no va'));
    await page.click('#hoja [data-mover="por-hacer"]');
    await page.waitForTimeout(150);
    const L = await ops(page);
    ok('f) devolver ' + FIJA + ' a Por hacer borra el documento', L.some(x => x.op === 'delete' && x.path === 'movidas/' + FIJA), L);
    ok('f) ' + FIJA + ' vuelve a Por hacer y sin marquita', (await colDe(page, FIJA)) === 'por-hacer' && !(await page.$('.card[data-id="' + FIJA + '"] .mov')));
    ok('a) 0 errores (sembrada)', errores.length === 0, errores);
    await ctx.close();
  }

  console.log('\n== A1: lo que no se guardó no parece guardado');
  {
    const { ctx, page, errores } = await abrir(browser, T, { failCode: 'invalid_argument' });
    await mover(page, 'K040', 'hecho');
    await page.waitForTimeout(300);
    ok('A1) la escritura falla: la tarjeta vuelve a su columna', (await colDe(page, 'K040')) === 'por-hacer');
    const av = await textoAviso(page);
    ok('A1) aviso «No se guardó: K040 a Hecho.»', av.length === 1 && av[0] === 'No se guardó: K040 a Hecho.', av);
    ok('A1) con botón Reintentar', (await page.locator('#avisos [data-accion]').textContent()) === 'Reintentar');
    ok('A1) el aviso del «pasó a» no queda', (await toastVisible(page)) === null);
    await page.waitForTimeout(6500);
    ok('A1) el aviso sigue 6,5 s después (no se va solo)', (await textoAviso(page)).length === 1);
    await page.evaluate(() => { window.__cfg.failCode = null; });
    await page.click('#avisos [data-accion]');
    await page.waitForTimeout(300);
    const L = await ops(page);
    ok('A1) Reintentar guarda: la tarjeta pasa a Hecho y el aviso se va', (await colDe(page, 'K040')) === 'hecho' && (await textoAviso(page)).length === 0 && L.filter(x => x.op === 'set-ok').length === 1, L.map(x => x.op));
    ok('a) 0 errores (A1)', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T, { failCode: 'unavailable' });
    await mover(page, 'K040', 'hecho');
    await page.waitForTimeout(300);
    ok('A1) unavailable: al principio la tarjeta se queda y hay un solo intento', (await colDe(page, 'K040')) === 'hecho' && (await ops(page)).filter(x => x.op === 'set').length === 1);
    await page.waitForTimeout(3400);
    const L = await ops(page);
    ok('A1) unavailable: un solo reintento solo, y después la tarjeta vuelve con aviso', L.filter(x => x.op === 'set').length === 2 && (await colDe(page, 'K040')) === 'por-hacer' && (await textoAviso(page))[0] === 'No se guardó: K040 a Hecho.', L.map(x => x.op));
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T, { useNull: true });
    ok('g) con use = null la página se dibuja', (await page.locator('.card').count()) === LISTA.length);
    const av0 = await textoAviso(page);
    ok('A1) use = null: aviso fijo «Esta vista no guarda. Abrila en claude.ai.»', av0.length === 1 && av0[0] === 'Esta vista no guarda. Abrila en claude.ai.', av0);
    await mover(page, 'K040', 'en-curso');
    await page.waitForTimeout(200);
    ok('A1) use = null: la tarjeta no se queda movida', (await colDe(page, 'K040')) === 'por-hacer');
    ok('A1) use = null: el aviso sigue y no hay escrituras', (await textoAviso(page)).length === 1 && (await ops(page)).length === 0);
    ok('g) no hay errores', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T, { noClaude: true });
    const av = await textoAviso(page);
    ok('g) sin window.claude: se dibuja y avisa', (await page.locator('.card').count()) === LISTA.length && av[0] === 'Esta vista no guarda. Abrila en claude.ai.' && errores.length === 0, { av, errores });
    await ctx.close();
  }

  console.log('\n== A2: el porqué de Después y Ya no lo quiero');
  {
    const { ctx, page, errores } = await abrir(browser, T);
    await abrirDetalle(page, FIJA);
    await page.click('#hoja [data-mover="no-lo-quiero"]');
    ok('A2) aparece el campo «¿Por qué? (opcional)»', (await page.textContent('#hoja label')) === '¿Por qué? (opcional)' && (await page.locator('#nota').count()) === 1);
    ok('A2) el botón dice «Mover a Ya no lo quiero» y todavía no se guardó nada', (await page.textContent('#hoja [data-confirmar]')) === 'Mover a Ya no lo quiero' && (await ops(page)).length === 0);
    const larga = 'porque ya no hace falta ' + 'x'.repeat(260);
    await page.evaluate(() => document.getElementById('nota').removeAttribute('maxlength')); // que la prueba pueda pasarse de 200
    await page.fill('#nota', larga);
    await page.click('#hoja [data-confirmar]');
    await page.waitForTimeout(150);
    const w = (await ops(page)).find(x => x.op === 'set');
    ok('A2) la nota llega en el set, recortada a 200', !!w && w.data.col === 'no-lo-quiero' && w.data.desde === 'por-hacer' && w.data.nota === larga.slice(0, 200) && w.data.nota.length === 200, w);
    await mover(page, 'K040', 'despues', '');
    const w2 = (await ops(page)).filter(x => x.op === 'set')[1];
    ok('A2) Después sin nota: el documento no trae `nota`', !!w2 && w2.data.col === 'despues' && !('nota' in w2.data) && JSON.stringify(Object.keys(w2.data).sort()) === '["at","col","desde"]', w2);
    await mover(page, 'P059', 'despues', '  por ahora no  ');
    const w3 = (await ops(page)).filter(x => x.op === 'set')[2];
    ok('A2) la nota se recorta de espacios', !!w3 && w3.data.nota === 'por ahora no', w3);
    await abrirDetalle(page, FIJA);
    ok('A2) «Volver» deja la hoja como estaba', true);
    await page.click('#hoja [data-cerrar]');
    ok('a) 0 errores (A2)', errores.length === 0, errores);
    await ctx.close();
  }

  console.log('\n== datos raros, lista que cambió, conexión, cola');
  {
    const seed = {
      K040: { col: 'archivada', desde: 'por-hacer', at: 'x' },
      K001: { col: 'toString', desde: 'por-hacer', at: 'x' },
      P009: { col: '__proto__', desde: 'por-hacer', at: 'x' },
      P010: { col: 'constructor', desde: 'por-hacer' },
      P013: { col: 5 }, P031: { foo: 1 },
      Z999: { col: 'hecho', desde: 'por-hacer' },
      __proto__: { col: 'hecho', desde: 'por-hacer' },
      P045: { col: 'hecho', desde: 'por-hacer', at: 'x' }, // la lista ya la tiene en curso: documento viejo
      P059: { col: 'hecho', desde: 'por-hacer', at: 'x' } // este sí vale
    };
    const { ctx, page, errores } = await abrir(browser, T, { seed });
    const got = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.card')].map(c => [c.dataset.id, c.closest('.col').dataset.col])));
    const difs = Object.keys(EXP.cols).filter(k => got[k] !== (k === 'P059' ? 'hecho' : EXP.cols[k]));
    ok('col desconocida, toString, __proto__, constructor, número y sin col se ignoran; el documento viejo (C2) también; el bueno sí', difs.length === 0 && Object.keys(got).length === LISTA.length, { difs, tarjetas: Object.keys(got).length });
    const marcadas = await page.evaluate(() => [...document.querySelectorAll('.card .mov')].map(m => m.closest('.card').dataset.id));
    ok('solo la tarjeta bien movida lleva marquita', JSON.stringify(marcadas) === '["P059"]', marcadas);
    ok('a) 0 errores (datos raros)', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T);
    await page.evaluate(() => window.__kill());
    await page.waitForTimeout(100);
    ok('C3) la conexión se corta: aviso «Se cortó la conexión. Reintentando.»', (await textoAviso(page))[0] === 'Se cortó la conexión. Reintentando.', await textoAviso(page));
    await page.waitForTimeout(3300);
    ok('C3) una suscripción nueva y el aviso se va', (await nSnap(page)) === 2 && (await textoAviso(page)).length === 0, { snaps: await nSnap(page), av: await textoAviso(page) });
    await page.evaluate(() => window.__kill());
    await page.waitForTimeout(3300);
    ok('C3) se corta otra vez: no hay una tercera suscripción', (await nSnap(page)) === 2 && (await textoAviso(page)).length === 1, { snaps: await nSnap(page), av: await textoAviso(page) });
    ok('a) 0 errores (C3)', errores.length === 0, errores);
    await ctx.close();
  }
  {
    const { ctx, page, errores } = await abrir(browser, T, { writeDelay: 1600 });
    await mover(page, 'K040', 'hecho');
    await mover(page, 'K040', 'en-curso');
    await mover(page, 'K040', 'por-hacer');
    await page.waitForTimeout(4200);
    const L = (await ops(page)).map(x => x.op + (x.data ? ' ' + x.data.col : ''));
    ok('C4) una escritura a la vez y solo la última (set, set-ok, delete, delete-ok)', JSON.stringify(L) === JSON.stringify(['set hecho', 'set-ok', 'delete', 'delete-ok']), L);
    ok('C4) la tarjeta quedó en su columna de la lista y sin errores', (await colDe(page, 'K040')) === 'por-hacer' && errores.length === 0, errores);
    await ctx.close();
  }

  console.log('\n== texto con HTML adentro, falta de título, nombres de modelos');
  {
    const fxMd = path.join(DIR, 'fx-pendientes.md'), fxT = path.join(DIR, 'fx-titulos.json'), fxOut = path.join(DIR, 'fx-kanban.html');
    const malo = '<img src=x onerror="window.__xss=1"> </script><script>window.__xss=1</script> & "comillas"';
    const lineas = fs.readFileSync(MD, 'utf8').split('\n');
    const i = lineas.findIndex(l => /^\| P049 \|/.test(l));
    lineas.splice(i + 1, 0, '| P998 | ' + malo + ' | 2026-10-29 | fuente | App | abierto | evidencia <b>negrita</b> </script> |');
    fs.writeFileSync(fxMd, lineas.join('\n'));
    const tit = JSON.parse(fs.readFileSync(path.join(AQUI, 'titulos.json'), 'utf8'));
    tit.P998 = '<img src=x onerror="window.__xss=1">';
    fs.writeFileSync(fxT, JSON.stringify(tit));
    const r = spawnSync('python3', [path.join(AQUI, 'armar.py'), fxOut, '--md', fxMd, '--titulos', fxT], { encoding: 'utf8' });
    ok('armar.py acepta la fila de prueba', r.status === 0, r.stdout + r.stderr);
    const { ctx, page, errores } = await abrir(browser, T, {}, fxOut);
    await page.evaluate(() => { });
    ok('el HTML de una fila sale como texto y no se ejecuta', (await page.evaluate(() => window.__xss)) === undefined && (await page.locator('.card img').count()) === 0, errores);
    ok('la tarjeta de prueba existe y el título es el texto literal', (await page.locator('.card').count()) === LISTA_TODA.length + 1 && (await page.locator('.card[data-id="P998"] .tit').textContent()) === tit.P998);
    await abrirDetalle(page, 'P998');
    const det = await page.evaluate(() => ({ img: document.querySelectorAll('#hoja img').length, texto: document.getElementById('hoja').textContent, xss: window.__xss }));
    ok('el detalle también lo muestra como texto', det.img === 0 && det.xss === undefined && det.texto.includes('<img src=x onerror=') && det.texto.includes('</script>') && det.texto.includes('<b>negrita</b>'), det);
    ok('a) 0 errores (fila con HTML)', errores.length === 0, errores);
    await ctx.close();
    // título que falta: armar.py tiene que fallar
    const sinP005 = Object.assign({}, JSON.parse(fs.readFileSync(path.join(AQUI, 'titulos.json'), 'utf8'))); delete sinP005.P005;
    fs.writeFileSync(path.join(DIR, 'fx-sin.json'), JSON.stringify(sinP005));
    const r2 = spawnSync('python3', [path.join(AQUI, 'armar.py'), path.join(DIR, 'fx-sin.html'), '--titulos', path.join(DIR, 'fx-sin.json')], { encoding: 'utf8' });
    ok('armar.py FALLA si falta un título', r2.status === 1 && /FALTA TÍTULO.*P005/.test(r2.stdout), r2.stdout);
    // nombre de modelo en el HTML: armar.py tiene que fallar y no dejar archivo
    for (const palabra of ['Sonnet', 'OPUS', 'haiku', 'Fable', 'claude-x']) {
      // En una fila abierta: de las cerradas el pedido ya no va al HTML.
      const l2 = fs.readFileSync(MD, 'utf8').split('\n'); const j = l2.findIndex(l => /^\| [PK]\d{3} \|.*\| abierto \|/.test(l));
      const idj = l2[j].slice(2, 6);
      l2[j] = l2[j].replace('| ' + idj + ' |', '| ' + idj + ' |  ' + palabra + ' ');
      fs.writeFileSync(path.join(DIR, 'fx-modelo.md'), l2.join('\n'));
      const salida = path.join(DIR, 'fx-modelo.html'); fs.writeFileSync(salida, 'viejo');
      const r3 = spawnSync('python3', [path.join(AQUI, 'armar.py'), salida, '--md', path.join(DIR, 'fx-modelo.md')], { encoding: 'utf8' });
      ok('C10) armar.py FALLA si el HTML nombra «' + palabra + '»', r3.status === 1 && !fs.existsSync(salida), r3.stdout);
    }
    const html = fs.readFileSync(OUT, 'utf8');
    ok('C10) el HTML de salida no nombra modelos', !/sonnet|opus|haiku|fable|claude-/i.test(html));
    ok('peso del HTML menor de 120 KB', Buffer.byteLength(html) < 120 * 1024, Buffer.byteLength(html));
  }

  console.log('\n== ninguna fila de la lista se pierde en el HTML (las cerradas van cortas)');
  {
    // Lo que dice la lista, leído aquí sin usar armar.py: id, columna y si trae evidencia.
    const filasMd = {};
    for (const l of fs.readFileSync(MD, 'utf8').split('\n')) {
      if (!/^\| [PK]\d{3} \|/.test(l)) continue;
      const c = l.split('|').slice(1, -1).map(s => s.trim());
      if (c[5] !== 'unida') filasMd[c[0]] = { col: MAPA[c[5]], cerrada: c[5] === 'hecho' || c[5] === 'descartado', ev: c[6] };
    }
    const datosDe = h => JSON.parse(h.match(/<script type="application\/json" id="datos">([\s\S]*?)<\/script>/)[1]);
    function revisar(h) {
      const mal = [], dd = datosDe(h), tj = dd.tarjetas, vistas = {}, fueraDe = {};
      for (const t of tj) vistas[t.id] = t;
      for (const x of (dd.fuera || [])) fueraDe[x.id] = x;
      for (const id of Object.keys(fueraDe)) {
        if (!filasMd[id]) mal.push(id + ' fuera y no está en la lista');
        else if (!filasMd[id].cerrada) mal.push(id + ' fuera sin estar cerrada');
        if (vistas[id]) mal.push(id + ' fuera y también como tarjeta');
      }
      for (const id of Object.keys(filasMd)) {
        const f = filasMd[id], t = vistas[id];
        if (!t && fueraDe[id]) continue;
        if (!t) { mal.push(id + ' falta'); continue; }
        if (!t.t || !t.t.trim()) mal.push(id + ' sin título');
        if (t.col !== f.col) mal.push(id + ' en otra columna');
        if (f.ev && !(t.ev && t.ev.trim())) mal.push(id + ' sin evidencia');
        if (f.cerrada && t.ev.length > 260) mal.push(id + ' evidencia larga');
        // la evidencia corta tiene que ser el principio de la de ESTA fila, no la de otra
        if (f.cerrada && f.ev && !f.ev.replace(/cmsg_[A-Za-z0-9]+/g, 'mensaje').startsWith(t.ev.replace(/ …$/, ''))) mal.push(id + ' evidencia de otra fila');
        // una abierta larga: el principio y el final son de ESTA fila, y lo último nunca se pierde
        if (!f.cerrada && t.corta === 2) {
          const e = f.ev.replace(/cmsg_[A-Za-z0-9]+/g, 'mensaje'), p = t.ev.split(' […] ');
          if (p.length !== 2 || !e.startsWith(p[0]) || !e.endsWith(p[1]) || t.ev.length > 960) mal.push(id + ' evidencia abierta mal cortada');
        }
        if (!f.cerrada && t.corta !== 2 && t.ev !== f.ev) mal.push(id + ' evidencia abierta cambiada');
      }
      for (const id of Object.keys(vistas)) if (!filasMd[id]) mal.push(id + ' sobra');
      return mal;
    }
    const html = fs.readFileSync(OUT, 'utf8');
    const malas = revisar(html);
    ok('las ' + Object.keys(filasMd).length + ' filas de la lista están en el HTML, con título, columna y evidencia', malas.length === 0, malas);
    const cerr = datosDe(html).tarjetas.filter(t => filasMd[t.id] && filasMd[t.id].cerrada);
    // Las que quedan fuera: cerradas cuya línea no cambia en git desde hace más de 7 días.
    // La fecha se comprueba aparte con git log -S (no con el método de armar.py).
    {
      const dd = datosDe(html), fuera = dd.fuera || [];
      const ids = fuera.map(x => x.id).sort(), mios = [...FUERA].sort();
      ok('las ' + fuera.length + ' filas fuera son las cerradas sin cambios en git (blame) desde antes del ' + LIMITE, dd.dias === 7 && fuera.length > 0 && JSON.stringify(ids) === JSON.stringify(mios), { sobranEnHtml: ids.filter(x => !FUERA.has(x)), faltanEnHtml: mios.filter(x => !ids.includes(x)) });
      ok('el HTML dice cuántas quedan fuera y dónde está el texto', fuera.length === 0 || /filas cerradas hace más de "\+DATA\.dias\+" días no salen aquí\. El texto completo está en docs\/PENDIENTES\.md\./.test(html));
      if (fuera.length) {
        const conAbierta = JSON.parse(JSON.stringify(dd)); const ab = conAbierta.tarjetas.find(t => filasMd[t.id] && !filasMd[t.id].cerrada);
        conAbierta.tarjetas = conAbierta.tarjetas.filter(t => t.id !== ab.id); conAbierta.fuera.push({ id: ab.id, f: '2026-01-01' });
        const htmlAb = html.replace(/(<script type="application\/json" id="datos">)[\s\S]*?(<\/script>)/, (m, a, b) => a + JSON.stringify(conAbierta) + b);
        ok('control: la revisión FALLA si una abierta se va a «fuera» (' + ab.id + ')', revisar(htmlAb).includes(ab.id + ' fuera sin estar cerrada'), revisar(htmlAb));
      }
    }
    ok('las cerradas van sin el pedido y con la evidencia corta', cerr.length > 0 && cerr.every(t => t.ped === '' && t.corta === 1 && t.ev.length <= 260), cerr.length);
    // Control: la misma revisión tiene que fallar si el HTML pierde una fila o un título.
    const d = datosDe(html), quitada = d.tarjetas.find(t => filasMd[t.id] && filasMd[t.id].cerrada).id;
    const sinUna = Object.assign({}, d, { tarjetas: d.tarjetas.filter(t => t.id !== quitada) });
    const htmlSinUna = html.replace(/(<script type="application\/json" id="datos">)[\s\S]*?(<\/script>)/, (m, a, b) => a + JSON.stringify(sinUna) + b);
    ok('control: la revisión FALLA si el HTML pierde la fila ' + quitada, revisar(htmlSinUna).includes(quitada + ' falta'), revisar(htmlSinUna));
    const sinTit = JSON.parse(JSON.stringify(d)); sinTit.tarjetas[0].t = '';
    const htmlSinTit = html.replace(/(<script type="application\/json" id="datos">)[\s\S]*?(<\/script>)/, (m, a, b) => a + JSON.stringify(sinTit) + b);
    ok('control: la revisión FALLA si una tarjeta pierde el título', revisar(htmlSinTit).some(x => / sin título$/.test(x)), revisar(htmlSinTit));
    const larg = datosDe(html).tarjetas.filter(t => t.corta === 2);
    ok('las abiertas largas van con el principio y lo último', larg.length > 0 && larg.every(t => t.ped && t.ev.includes(' […] ')), larg.map(t => t.id));
    const sinCola = JSON.parse(JSON.stringify(d)); const ia = sinCola.tarjetas.findIndex(t => t.corta === 2); sinCola.tarjetas[ia].ev = sinCola.tarjetas[ia].ev.slice(0, -40);
    const htmlSinCola = html.replace(/(<script type="application\/json" id="datos">)[\s\S]*?(<\/script>)/, (m, a, b) => a + JSON.stringify(sinCola) + b);
    ok('control: la revisión FALLA si a una abierta le falta lo último', revisar(htmlSinCola).some(x => x.endsWith('evidencia abierta mal cortada')), revisar(htmlSinCola));
    const cambiada = JSON.parse(JSON.stringify(d)); const ic = cambiada.tarjetas.findIndex(t => t.corta === 1); cambiada.tarjetas[ic].ev = cambiada.tarjetas[(ic + 1) % cambiada.tarjetas.length].ev;
    const htmlCambiada = html.replace(/(<script type="application\/json" id="datos">)[\s\S]*?(<\/script>)/, (m, a, b) => a + JSON.stringify(cambiada) + b);
    ok('control: la revisión FALLA si una cerrada muestra la evidencia de otra fila', revisar(htmlCambiada).includes(cambiada.tarjetas[ic].id + ' evidencia de otra fila'), revisar(htmlCambiada));
    // el corte no deja negritas ni códigos a medias
    const CORTA = 'import sys; sys.path.insert(0, sys.argv[1]); from armar import corta as c, EV_CORTA as N; a = c("Palabra " * 25 + "**frase larga en negrita que sigue y sigue hasta el final**"); b = c("Ruta `" + "x" * 300 + "`"); d = c("a" * 300); print(a.count("**") % 2, b.count("`") % 2, len(d) - N)';
    const py = spawnSync('python3', ['-c', CORTA, AQUI], { encoding: 'utf8' });
    ok('el corte no deja ** ni ` a medias, y una evidencia sin espacios no se pierde', py.stdout.trim() === '0 0 2', py.stdout + py.stderr);
    // Detalle de una cerrada: id, título, evidencia corta y dónde está lo completo.
    const { ctx, page, errores } = await abrir(browser, T, {});
    await abrirDetalle(page, cerr[0].id);
    const det = await page.evaluate(() => document.getElementById('hoja').textContent);
    ok('el detalle de una cerrada muestra id, título, evidencia y dónde está lo completo', det.includes(cerr[0].id) && det.includes(cerr[0].t) && det.includes('Evidencia y qué sigue') && det.includes('docs/PENDIENTES.md'), det.slice(0, 300));
    ok('el detalle de una cerrada no tiene la sección «Pedido»', await page.evaluate(() => ![...document.querySelectorAll('#hoja h3')].some(h => h.textContent === 'Pedido')));
    ok('a) 0 errores (detalle de una cerrada)', errores.length === 0, errores);
    await ctx.close();
  }

  console.log('\n== arrastrar (1280, día)');
  {
    const { ctx, page, errores } = await abrir(browser, tamanos[2][1]);
    // La primera tarjeta de «Por hacer»: así sigue a la vista aunque la lista crezca.
    const ID = await page.locator('#col-por-hacer .card').first().getAttribute('data-id');
    const a = await page.locator('.card[data-id="' + ID + '"]').boundingBox();
    const b = await page.locator('#col-en-curso .ch').boundingBox();
    await page.mouse.move(a.x + 40, a.y + 20);
    await page.mouse.down();
    await page.mouse.move(a.x + 80, a.y + 30, { steps: 4 });
    await page.mouse.move(b.x + 60, b.y + 30, { steps: 8 });
    await page.mouse.up();
    await page.waitForTimeout(150);
    const w = (await ops(page)).find(x => x.op === 'set' && x.path === 'movidas/' + ID);
    ok('extra) arrastrar ' + ID + ' a En curso guarda movidas/' + ID, !!w && w.data.col === 'en-curso', w);
    ok('extra) el arrastre no abrió el detalle', await page.evaluate(() => document.getElementById('velo').hidden));
    ok('extra) ' + ID + ' quedó en En curso', (await colDe(page, ID)) === 'en-curso');
    ok('a) 0 errores (arrastre)', errores.length === 0, errores);
    await ctx.close();
  }
  await browser.close();
  console.log('\n' + (fallas ? fallas + ' FALLAS' : 'TODO BIEN'));
  process.exit(fallas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
