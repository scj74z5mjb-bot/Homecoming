// v8 · prueba «sin pérdidas» (pedido de Wil, 12 nov 2026 20:11:45Z: «que se pierdan cosas, qué tanto riesgo»).
// Recorre la app v7 y la v8 a la vez, con los mismos toques, y compara lo que SE VE: textos, cifras, campos, botones y dibujos.
// Falla (código 1) si algo visible en la v7 no se ve en la v8 en esa misma pantalla, o si un toque de la v7 no existe en la v8.
// Lo que sobra en la v8 (iconos, barritas) no cuenta, salvo una cifra nueva.
// Junta las reglas de «visible» de textos-lib.js del hilo de diseño (caja del nodo de texto, opacidad acumulada ≤ 0,05). Un texto que la v8 movió fuera de la hoja cuenta como «movido», no como pérdida.
// Uso (desde pruebas/):  node v8/sinperdidas.cjs
//   V7=ruta/index.html de la v7.114 (obligatorio)   V8=ruta/index.html (por defecto ../app/index.html, la v8 construida)
//   CAPA=carpeta: además inyecta esa maqueta en la v8 (CAPA=../v8/maqueta V8=$V7 prueba la maqueta sola)
//   MODO=igual CAPA7=../v8/maqueta V8=../app/index.html V7=<v7.114>: la v8 construida tiene que verse IGUAL que la v7.114 con la maqueta
//     (cada elemento visible: caja, letra, colores, bordes, radios, sombra, opacidad). Sirve al traducir la maqueta a la app.
//   CONF=440-light,440-dark,320-light   ESTADOS=base,vacio,...   PROF=2   SALIDA=archivo.json (por defecto sinperdidas.json en la carpeta temporal, K346)   SOLO=texto (filtra rutas)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const AQUI = __dirname, APP = path.join(AQUI, '..', '..', 'app', 'index.html');
// V7: la v7.114 (beta-prueba b7c29897). Sacarla con:  git worktree add /tmp/w114 b7c29897   → V7=/tmp/w114/app/index.html
const V7 = process.env.V7 || '', V8 = process.env.V8 || APP, CAPA = process.env.CAPA || '';
if (!V7 || !fs.existsSync(V7)) { console.error('Falta V7=<ruta al index.html de la v7.114> (git worktree add /tmp/w114 b7c29897)'); process.exit(2); }
if (path.resolve(V7) === path.resolve(V8) && !CAPA) { console.error('V7 y V8 son el mismo archivo y no hay CAPA: no se compara nada'); process.exit(2); }
const CONF = (process.env.CONF || '440-light').split(',').map(s => { const [w, th] = s.split('-'); return { w: +w, th }; });
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ESTADOS = (process.env.ESTADOS || 'vacio,base,cards,small,house,tight,split,cuotas,pro').split(',');
// hojas que el recorrido no alcanza tocando: se abren llamando su función, desde Hoy (solo en «base» y «pro»)
const DIRECTAS = ['shCal()', 'shInst()', 'shCurrency()', 'shMore()', 'shFb()', 'shYearlyWhich(S.yearly[0].id)', 'shYearlyAgain(S.yearly[0].id)', 'shYp()', 'shQuin()', 'shPaste()',
  'shBgGroup((bgState().grp[0] || {}).id)', 'shBgList("all")', 'bgDraft = JSON.parse(JSON.stringify(bgState().grp)); shBgColor(bgDraft[0].id)', 'shGasto(((S.pro && S.pro.g) || [])[0] && S.pro.g[0].id)',
  'shPayAll(S.debts[0], { plan: S.debts[0].min, paid: 0 })', 'shDCol(S.debts[0].id)'];
const MODO = process.env.MODO || 'perdidas', CAPA7 = process.env.CAPA7 || '';
const PROF = +(process.env.PROF || 2), PROF_OTROS = +(process.env.PROF_OTROS || 1), SOLO = process.env.SOLO || '';
// toques que no se siguen: bajan archivos, abren otra app o la red (el respaldo está apagado en la beta), o cierran lo abierto
const SALTAR = new Set(['csv', 'backup', 'fb-wa', 'fb-copy', 'sync-copy', 'sync-on', 'sync-pair', 'sync-join', 'sync-join-go', 'sync-rot', 'sync-stop', 'sync-del', 'sync-confirm', 'sync-show', 'restore', 'close', 'sheet-back', 'full-back', 'set-close', 'set-back', 'ing-back', 'confirm-no', 'tab', 'home', 'tour-skip', 'lang']);
const CAPA_CSS = ['corredor.css', 'vidrio.css', 'vidrio-accesos.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-gasto-estados.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-titulo-hojas.css'];
const CAPA_JS = ['corredor.js', 'hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'];
const TOAST = '#toast{display:none!important}'; // «Logro nuevo» sale al azar en el tiempo: se esconde en las dos

async function abrir(br, url, w, th, capa) {
  const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 900 }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce', acceptDownloads: false });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); }); pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => p.close().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + url); await pg.waitForTimeout(1200);
  await pg.addStyleTag({ content: TOAST });
  if (capa) {
    await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
    const leer = c => c === 'corredor.css' && !fs.existsSync(path.join(capa, c)) ? fs.readFileSync(path.join(capa, 'fuente', 'corredor.fuente.css'), 'utf8').replace('/*FUENTES:PJS*/', () => fs.readFileSync(path.join(capa, 'fuente', 'fuentes-pjs.css'), 'utf8')).replace('/*FUENTES:BRI*/', () => fs.readFileSync(path.join(capa, 'fuente', 'fuentes-bri.css'), 'utf8')) : fs.readFileSync(path.join(capa, c), 'utf8');
    for (const c of CAPA_CSS) await pg.addStyleTag({ content: leer(c) });
    for (const j of CAPA_JS) await pg.addScriptTag({ content: fs.readFileSync(path.join(capa, j), 'utf8') });
    await pg.evaluate(() => document.fonts.ready);
  }
  await pg.evaluate(th => { S.theme = th; applyTheme(); }, th);
  return pg;
}
// estado vacío por el camino real (como lib.js de las maquetas): bienvenida completa y «Quitar» la única deuda
async function vacio(pg) {
  const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 5000 });
  await b('Empezar'); await pg.waitForTimeout(500); await b('Saltar'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '500000'); await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.fill('#onbIn', '1450000'); if (await pg.evaluate(() => document.querySelector('#onbDay').tagName) === 'SELECT') await pg.selectOption('#onbDay', '24'); else await pg.fill('#onbDay', '24'); /* 6v8.23: en la v8 es una lista */ await b('Siguiente'); await pg.waitForTimeout(500);
  await pg.click('[data-action=onb-hw] >> nth=0'); await b('Ver mis horas'); await pg.waitForTimeout(2000);
  await pg.evaluate("(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"); await pg.waitForTimeout(1200); // v8 · «Tus horas» en dos páginas (fila 29): «Siguiente» dos veces, «Entrar» y la salida; en la v7, el clic de siempre
  await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0) endTour(); debtRemove(S.debts[0].id); }); await pg.waitForTimeout(500);
  await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => x.innerText.trim() === 'Quitar'); c.click(); });
  await pg.waitForTimeout(900);
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(); });
}
async function preparar(pg, est) {
  if (est === 'vacio') { if (pg.__usado) throw new Error('«vacio» tiene que ser el primer estado (necesita la bienvenida)'); await vacio(pg); }
  else if (est === 'pro') { await pg.evaluate(() => { loadDemo('base'); S.pro = { on: true, g: [], q: { on: false, a: 0 } }; save(true); render(); }); await pg.waitForTimeout(400); }
  else {
    await pg.evaluate(k => { loadDemo(k); }, est); await pg.waitForTimeout(400);
    // cargar un ejemplo sobre datos cambiados pregunta antes (v7.28): se dice que sí
    await pg.evaluate(() => { const y = document.querySelector('#confirm.open [data-action=confirm-yes]'); if (y) y.click(); }); await pg.waitForTimeout(400);
    const ok = await pg.evaluate(k => S.demo === k || (S.demo && S.demo.k === k) || JSON.stringify(S.debts.map(d => d.name)) === JSON.stringify(demoData(k).debts.map(d => d.name)), est);
    if (!ok) throw new Error('no se cargó el ejemplo ' + est);
  }
  pg.__usado = true;
  await pg.evaluate(() => { S.toured = true; save(true); window.__SNAP = JSON.stringify(S); });
}
// vuelve al estado guardado sin recargar (cada ruta empieza igual)
async function reiniciar(pg, tab) {
  await pg.evaluate(tab => {
    try { if (typeof tourI === 'number' && tourI >= 0) endTour(); } catch (e) {}
    try { const c = document.querySelector('#confirm.open'); if (c && typeof confirmResolve === 'function') { confirmResolve(false); } } catch (e) {}
    try { closeSheet(true); } catch (e) {}
    try { wiz = null; } catch (e) {} try { setScr = null; } catch (e) {} // Armá tu plan y Ajustes son pantallas, no hojas
    const th = S.theme; S = JSON.parse(window.__SNAP); S.theme = th; save(true); applyTheme();
    const n = document.querySelector('nav [data-action=tab][data-tab=' + tab + ']');
    if (n) n.click(); else { window.tab = tab; render(); }
    scrollTo(0, 0);
  }, tab);
  await pg.waitForTimeout(450);
}
// lo que se ve. Alcance: la hoja abierta (o la confirmación), si no la pantalla entera.
const LEER = () => {
  const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open');
  const raiz = conf || sh || document.body, donde = conf ? 'confirmacion' : sh ? 'hoja' : 'pantalla';
  const ocultoPor = el => { // escondido por CSS, sin tamaño, transparente o recortado por un padre que no deja ver
    if (!el.isConnected) return 'fuera';
    if (el.closest('#toast')) return 'toast';
    if (!el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return 'css';
    { let op = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { op *= parseFloat(getComputedStyle(e).opacity); if (op <= 0.05) return 'casi-transparente'; } } // de textos-lib.js (hilo de diseño)
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return 'sin-tamano';
    const s = getComputedStyle(el); if (parseFloat(s.fontSize) < 5) return 'letra-0';
    for (let a = el.parentElement; a && a !== document.documentElement; a = a.parentElement) {
      const sa = getComputedStyle(a);
      if (/(hidden|clip)/.test(sa.overflowX + sa.overflowY) && !/(auto|scroll)/.test(sa.overflowX + sa.overflowY)) {
        const q = a.getBoundingClientRect();
        if (r.right <= q.left + 1 || r.left >= q.right - 1 || r.bottom <= q.top + 1 || r.top >= q.bottom - 1) return 'recortado';
      }
      if (sa.clipPath && sa.clipPath !== 'none' && /inset\(50%|circle\(0/.test(sa.clipPath)) return 'recortado';
    }
    return '';
  };
  const opAcum = el => { let op = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity); return op; };
  const alfaColor = c => { c = c || ''; if (c === 'transparent') return 0; const k = c.match(/\/\s*([\d.e-]+)\s*\)$/); if (k) return parseFloat(k[1]); const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return 1; const p = m[1].split(/[ ,/]+/).filter(Boolean); return p.length > 3 ? parseFloat(p[3]) : 1; };
  // casi invisible (pedido del hilo de diseño, 12 nov): letra con alfa efectivo < 0,25 cuenta como escondida, igual que la transparente
  const colorInvisible = el => alfaColor(getComputedStyle(el).color) * opAcum(el) < 0.25;
  const T = [], C = [], D = [], ocultos = [];
  // 6v8.1 fila 31 («El camino a casa»): lo que el camino quita a propósito queda en la página con .rc-fuera. Cuenta como quitado a propósito
  // solo si no es de una fila de deuda, o si esa deuda sigue a la vista como parada del camino (si no, su pérdida sigue contando)
  const rcHay = !!document.querySelector('#view .rc-ruta'), rcVivas = new Set([...document.querySelectorAll('#view .rc-ruta [data-action=dhist][data-id]')].filter(e => e.checkVisibility()).map(e => e.dataset.id));
  // fila 32: las compras a cuotas van en UNA parada («Tus cuotas»); cada compra sigue a la vista si esa parada está
  { const cg = [...document.querySelectorAll('#view .rc-ruta [data-action=cuotas]')].some(e => e.checkVisibility()); if (cg && window.S) S.debts.filter(d => d.type === 'cuotas').forEach(d => rcVivas.add(d.id)); }
  const rcOk = el => { if (!rcHay || !el.closest('#view .rc-fuera')) return false; const f = el.closest('[data-action=dhist][data-id]'); return !f || rcVivas.has(f.dataset.id); };
  const rcSale = [];
  // 6v8.1 fila 35 (Tu plata, «Una sola cuenta»): #bgCard (con el pegar de abajo), #yearlyCard y #mnTot quedan en la página con .tp-fuera.
  // Cuenta como quitado a propósito solo si su fila de «Tu mes» está a la vista: «Lo básico» (data-action=ess) para #bgCard, «Gastos del año»
  // (data-scroll=yearlyCard) para #yearlyCard, y la franja con #mnTot (el número de «Lo que te queda» ya está arriba). Lo de adentro sigue a 2 toques:
  // las hojas que abren esas filas se comparan en sus propias rutas.
  const tpVe = q => [...document.querySelectorAll(q)].some(e => e.checkVisibility());
  const tpFila = { bgCard: tpVe('#payOrder > .row-btn[data-action=ess]'), yearlyCard: tpVe('#payOrder > .row-btn[data-scroll=yearlyCard]'), mnTot: tpVe('#payOrder > .row-btn') };
  const tpOk = el => { const f = el.closest('#view .tp-fuera'); if (!f) return false; const b = f.id || (f.previousElementSibling && f.previousElementSibling.id) || ''; return !!tpFila[b]; };
  const tpSale = [], enBg = [];
  const tpOrig = e => e.dataset && e.dataset.tpSrc ? document.querySelector(e.dataset.tpSrc) : null, tpAccion = a => a.dataset.action || ((tpOrig(a) || { dataset: {} }).dataset.action) || '';
  const tw = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) {
    let t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || el.closest('script,style,noscript,template,title,desc')) continue;
    if (el.classList.contains('rc-sep')) continue; // K101 (fila 31): el «·» del final de un pedazo va en su span; cuenta con el pedazo
    if (n.nextSibling && n.nextSibling.nodeType === 1 && n.nextSibling.classList.contains('rc-sep')) t += ' ·';
    const ac = el.closest('[data-action],[data-tp-src]'), tk = ac ? t + '  ⟨' + tpAccion(ac) + '⟩' : t; // el texto con el toque al que pertenece (fila 35: una copia lleva el toque de su original)
    if (tpOk(el)) tpSale.push(tk); if (el.closest('#bgCard')) enBg.push(tk);
    if (rcOk(el)) { rcSale.push(tk); const dp = el.closest('[data-pt]'); if (dp) { const w = dp.dataset.pt.replace(/\s+/g, ' ').trim(); rcSale.push(ac ? w + '  ⟨' + ac.dataset.action + '⟩' : w); } } // la línea entera, como la tiene la v7 antes de partirla
    { const rg = document.createRange(); rg.selectNodeContents(n); const rr = rg.getBoundingClientRect(); if (rr.width < 0.5 || rr.height < 0.5) { if (!ocultoPor(el)) ocultos.push([tk, 'texto-sin-caja']); continue; } } // la caja del texto mismo (textos-lib.js)
    if (el.closest('svg') && !el.closest('svg text')) continue;
    const o = ocultoPor(el) || (colorInvisible(el) ? 'color-transparente' : '');
    if (o === 'toast') continue;
    if (o) { ocultos.push([tk, o]); continue; }
    T.push(tk);
  }
  // texto que pone el CSS (content: en ::before / ::after): cuenta como texto, con «::» delante (pedido del hilo de diseño, 12 nov)
  const textoCss = (e, ps) => { const cs = getComputedStyle(e, ps), c = cs.content; if (!c || c === 'none' || c === 'normal') return null;
    let out = ''; const re = /"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)'|attr\(\s*([\w-]+)\s*\)/g; let m;
    while ((m = re.exec(c))) out += m[3] ? (e.getAttribute(m[3]) || '') : (m[1] ?? m[2]).replace(/\\([0-9a-fA-F]{1,6}) ?/g, (_, h) => String.fromCodePoint(parseInt(h, 16))).replace(/\\(.)/g, '$1');
    out = out.replace(/\s+/g, ' ').trim(); return out ? { t: out, cs } : null; };
  for (const e of [raiz, ...raiz.querySelectorAll('*')]) {
    if (e.closest('script,style,#toast')) continue;
    for (const ps of ['::before', '::after']) { const x = textoCss(e, ps); if (!x) continue;
      const ac = e.closest('[data-action],[data-tp-src]'), tk = '::' + x.t + (ac ? '  ⟨' + tpAccion(ac) + '⟩' : '');
      const o = ocultoPor(e) || (x.cs.display === 'none' ? 'css' : '') || (x.cs.visibility === 'hidden' ? 'css' : '') || (parseFloat(x.cs.fontSize) < 5 ? 'letra-0' : '')
        || (alfaColor(x.cs.color) * opAcum(e) * parseFloat(x.cs.opacity) < 0.25 ? 'casi-invisible' : '');
      if (o) ocultos.push([tk, o]); else T.push(tk); } }
  const clave = e => tpOrig(e) ? clave0(tpOrig(e)) : clave0(e); // fila 35: la copia de la hoja cuenta como el botón original que toca
  const clave0 = e => [e.tagName.toLowerCase(), e.type || '', e.id || '', ...[...e.attributes].filter(a => a.name.startsWith('data-') && !/^data-(fit|cr|firma|monto|libre|centro)/.test(a.name)).map(a => a.name + '=' + a.value).sort(), e.getAttribute('aria-label') || ''].join('|');
  raiz.querySelectorAll('button,a[href],input,select,textarea,[data-action],[role=button],[role=switch],[role=tab]').forEach(e => {
    if (e.closest('#toast')) return; const o = ocultoPor(e);
    const pe = getComputedStyle(e).pointerEvents === 'none' && e.matches('button,[data-action]');
    if (e.closest('#bgCard')) enBg.push(clave(e)); if (o || pe) { ocultos.push([clave(e), o || 'sin-toque']); if (rcOk(e)) rcSale.push(clave(e)); if (tpOk(e)) tpSale.push(clave(e)); return; } C.push(clave(e));
  });
  raiz.querySelectorAll('img,canvas,svg,[style*="background-image"]').forEach(e => {
    if (e.closest('#toast') || (e.tagName === 'svg' && e.parentElement.closest('svg'))) return;
    if (e.tagName === 'svg' && e.closest('.cr-ico,.cr-q')) return; // iconos que agrega la v8
    const src = e.currentSrc || e.getAttribute('href') || (e.getAttribute('style') || '').slice(0, 0) || '';
    const k = [e.tagName.toLowerCase(), e.id || '', (e.getAttribute('class') || '').split(/\s+/).filter(c => !/^cr-/.test(c)).sort().join('.'), e.getAttribute('alt') || '', src.slice(0, 40), src.length].join('|');
    const o = ocultoPor(e); if (o) { ocultos.push([k, o]); return; } D.push(k);
  });
  // todo el texto visible de la página, para saber si lo que falta en la hoja se movió afuera
  const todo = []; const tw2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw2.nextNode());) { const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (t && n.parentElement && !ocultoPor(n.parentElement)) todo.push(t); }
  // contraste: letra contra el fondo que tiene detrás (se juntan los fondos con alfa hasta uno opaco; si en el camino hay
  // una imagen o un degradado, no se mide: «sin medir»). Norma WCAG AA: 4,5 (3 si la letra mide 24 px o más, o 18,66 en negrita).
  // cualquier color de CSS (rgb, color(srgb …) de color-mix, oklch…) se lee pintándolo en un lienzo de 1×1
  const cx = (window.__CX = window.__CX || Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true })), cache = (window.__CXC = window.__CXC || new Map());
  const rgba = c => { if (!c) return null; if (cache.has(c)) return cache.get(c); let v = null;
    const m = c.match(/^rgba?\(([^)]+)\)$/); if (m) { const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); v = [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    else { const k = c.match(/^color\(srgb ([\d.e-]+) ([\d.e-]+) ([\d.e-]+)(?: \/ ([\d.e-]+))?\)$/); if (k) v = [k[1] * 255, k[2] * 255, k[3] * 255, k[4] === undefined ? 1 : +k[4]];
      else { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data; v = d[3] ? [d[0] * 255 / d[3], d[1] * 255 / d[3], d[2] * 255 / d[3], d[3] / 255] : [0, 0, 0, 0]; } }
    cache.set(c, v); return v; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const sobre = (acc, b) => { if (!acc) return b; const a = acc[3]; return [acc[0] * a + b[0] * (1 - a), acc[1] * a + b[1] * (1 - a), acc[2] * a + b[2] * (1 - a), a + b[3] * (1 - a)]; };
  // devuelve los fondos posibles (uno, o uno por cada color de un degradado); null si hay una imagen (se mide en píxeles)
  const fondos = el => { let accs = [null]; for (let e = el; e; e = e.parentElement) { const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') { if (/url\(/.test(s.backgroundImage)) return null; // la imagen va encima de su color de fondo
        const st = (s.backgroundImage.match(/(rgba?|color|oklch|oklab|lab|lch|hsla?)\([^()]*(\([^()]*\)[^()]*)*\)/g) || []).map(rgba).filter(Boolean); if (!st.length) return null;
        accs = accs.flatMap(a => st.map(c => sobre(a, c))); }
      const b = rgba(s.backgroundColor); if (b && b[3] > 0) accs = accs.map(a => sobre(a, b));
      if (accs.every(a => a && a[3] >= 0.99)) return accs; } return null; };
  // lo que está a la vista se mide en la captura (un fondo puede venir de un ::before, de un hermano o de una capa fija, no solo de los padres);
  // lo que está fuera de la vista, por los fondos de los padres, y si detrás hay una imagen, en una captura aparte
  const bajo = [], sinMedir = [], vista = []; window.__MID = []; window.__VIS = [];
  { const tw3 = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
    for (let n; (n = tw3.nextNode());) { const t = n.nodeValue.replace(/\s+/g, ' ').trim(); const el = n.parentElement; if (!t || !el || el.closest('script,style,svg,#toast') || ocultoPor(el)) continue;
      const s = getComputedStyle(el), c = rgba(s.color); if (!c) continue; c[3] *= opAcum(el);
      const fs = parseFloat(s.fontSize), grande = fs >= 24 || (fs >= 18.66 && parseInt(s.fontWeight) >= 700);
      { const rg = document.createRange(); rg.selectNodeContents(n); const b = rg.getBoundingClientRect();
        if (b.top >= 0 && b.bottom <= innerHeight && b.left >= 0 && b.right <= innerWidth && b.width >= 2 && b.height >= 2) { window.__VIS.push(n); vista.push({ t: t.slice(0, 40), c, grande }); continue; } }
      // fuera de la vista también se mide en la captura (los fondos de los padres no ven el vidrio ni lo que hay detrás de una hoja translúcida)
      if (sinMedir.length < 400) { window.__MID.push(n); sinMedir.push({ i: window.__MID.length - 1, t: t.slice(0, 40), c, grande }); } else ocultos.push([t.slice(0, 40), 'contraste-sin-medir']); } }
  const abierto = { pantalla: (typeof setScr !== 'undefined' && !!setScr) || (typeof wiz !== 'undefined' && !!wiz), hoja: !!sh, conf: !!conf, sheetHash: sh ? (document.getElementById('sheetBody') || sh).innerText.length : 0 };
  return { donde, T, C, D, ocultos, todo, abierto, tab: window.tab, bajo, sinMedir, vista, rcSale, tpSale, enBg, tpPct: [...document.querySelectorAll('#payOrder .tp-pct')].filter(e => e.checkVisibility()).map(e => e.textContent.replace(/\s+/g, ' ').trim()), tpYr: [...document.querySelectorAll('#sheetBody .tp-yr')].map(e => e.textContent.replace(/\s+/g, ' ').trim()).join(' '), tpEss: ((document.querySelector('#payOrder > .row-btn[data-action=ess]') || {}).textContent || '').replace(/\s+/g, ' '), tpHoja: typeof sheetOpen === 'function' && sheetOpen() && typeof SHCUR !== 'undefined' && !!SHCUR && SHCUR.k === 'tpbg' };
};
const { PNG } = require(require.resolve('playwright-core/lib/utilsBundle', { paths: [require.resolve('playwright')] }));
async function medirPixeles(pg, l) {
  if (!l) return;
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  l.medidosEnPixeles = 0;
  const razon = (png, ox, oy, x) => { const tc = x.c, cuenta = new Map(); const x0 = Math.max(0, Math.floor(x.r.x - ox)), y0 = Math.max(0, Math.floor(x.r.y - oy)), x1 = Math.min(png.width, Math.ceil(x.r.x + x.r.w - ox)), y1 = Math.min(png.height, Math.ceil(x.r.y + x.r.h - oy));
    for (let yy = y0; yy < y1; yy++) for (let xx = x0; xx < x1; xx++) { const k = (yy * png.width + xx) * 4, p = [png.data[k], png.data[k + 1], png.data[k + 2]];
      if (Math.hypot(p[0] - tc[0], p[1] - tc[1], p[2] - tc[2]) < 60) continue; const q = (p[0] >> 4) + ',' + (p[1] >> 4) + ',' + (p[2] >> 4);
      const o = cuenta.get(q) || [0, 0, 0, 0]; o[0]++; o[1] += p[0]; o[2] += p[1]; o[3] += p[2]; cuenta.set(q, o); }
    let mejor = null; for (const o of cuenta.values()) if (!mejor || o[0] > mejor[0]) mejor = o;
    const b = mejor ? [mejor[1] / mejor[0], mejor[2] / mejor[0], mejor[3] / mejor[0]] : tc;
    const cc = [tc[0] * tc[3] + b[0] * (1 - tc[3]), tc[1] * tc[3] + b[1] * (1 - tc[3]), tc[2] * tc[3] + b[2] * (1 - tc[3])];
    const L1 = lum(cc), L2 = lum(b); return (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05); };
  if (l.vista && l.vista.length) {
    // la captura vale solo si nada se mueve: se espera a que terminen las animaciones y se leen las cajas antes y después de capturar
    // la caja y el color de la letra se leen otra vez junto a la captura: un color que todavía cambiaba (transición) al leer la hoja no cuenta
    const cajas = () => pg.evaluate(() => { const cx = (window.__CX2 = window.__CX2 || Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true }));
      const col = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data; return d[3] ? [d[0] * 255 / d[3], d[1] * 255 / d[3], d[2] * 255 / d[3], d[3] / 255] : [0, 0, 0, 0]; };
      return (window.__VIS || []).map(n => { if (!n.isConnected) return null; const rg = document.createRange(); rg.selectNodeContents(n); const b = rg.getBoundingClientRect();
        let op = 1; for (let e = n.parentElement; e && e.nodeType === 1; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity);
        const hx = b.left + b.width / 2, hy = b.top + b.height / 2, hit = (hx >= 0 && hy >= 0 && hx < innerWidth && hy < innerHeight) ? document.elementFromPoint(hx, hy) : null, el0 = n.parentElement, tapado = !hit || !(hit === el0 || el0.contains(hit) || hit.contains(el0)); const c = col(getComputedStyle(n.parentElement).color); c[3] *= op; return { x: b.left, y: b.top, w: b.width, h: b.height, c, tapado }; }); });
    const quieto = () => pg.evaluate(() => document.getAnimations().filter(a => { if (a.playState !== 'running') return false; try { return isFinite(a.effect.getComputedTiming().endTime); } catch (e) { return false; } }).length === 0);
    let png = null, r1 = null, r2 = null;
    // el recorrido se mueve con requestAnimationFrame (no sale en getAnimations): con el recorrido abierto se espera a que termine el viaje
    if (await pg.evaluate(() => { try { return typeof tourI === 'number' && tourI >= 0; } catch (e) { return false; } })) await pg.waitForTimeout(1500);
    for (let intento = 0; intento < 4 && !png; intento++) {
      for (let k = 0; k < 20 && !(await quieto()); k++) await pg.waitForTimeout(100);
      r1 = await cajas();
      try { png = PNG.sync.read(await pg.screenshot({ scale: 'css', timeout: 8000 })); } catch (e) { png = null; }
      r2 = await cajas();
      const movio = r1.some((a, i) => a && r2[i] && (Math.abs(a.x - r2[i].x) > 1 || Math.abs(a.y - r2[i].y) > 1 || a.c.some((v, j) => Math.abs(v - r2[i].c[j]) > (j < 3 ? 2 : 0.02))));
      if (movio) { png = null; await pg.waitForTimeout(300); }
    }
    if (!png) l.noMedidos = l.vista.map(x => x.t + '  (se movía o no hubo captura)');
    else l.vista.forEach((x, i) => { const r = r2[i]; if (!r || r.w < 2 || r.h < 2 || r.y < 0 || r.y + r.h > png.height) { (l.noMedidos = l.noMedidos || []).push(x.t + '  (fuera)'); return; }
      if (r.tapado) { (l.tapados = l.tapados || []).push(x.t); return; } // tapado por la barra, las pestañas o la máscara del recorrido: no se mide
      const ra = razon(png, 0, 0, { ...x, c: r.c, r }); l.medidosEnPixeles++; if (process.env.DBGPX && ra < 1.5) (l.dbg = l.dbg || []).push({ t: x.t, metodo: 'vista', r, ra }); if (ra < (x.grande ? 3 : 4.5)) l.bajo.push(x.t + '  ' + ra.toFixed(2) + ':1'); });
  }
  if (!l.sinMedir || !l.sinMedir.length) return;
  // por páginas: se lleva al medio de la vista el primero que falta (desplazamiento instantáneo), se espera a que nada se mueva, una captura,
  // y se miden todos los que quedaron enteros a la vista; hasta 30 páginas
  const pend = new Set(l.sinMedir.map((x, k) => k));
  const cajasM = () => pg.evaluate(ids => { const cx = (window.__CX2 = window.__CX2 || Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true }));
    const col = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data; return d[3] ? [d[0] * 255 / d[3], d[1] * 255 / d[3], d[2] * 255 / d[3], d[3] / 255] : [0, 0, 0, 0]; };
    return ids.map(i => { const n = window.__MID[i]; if (!n || !n.isConnected) return null; const rg = document.createRange(); rg.selectNodeContents(n); const b = rg.getBoundingClientRect();
      let op = 1; for (let e = n.parentElement; e && e.nodeType === 1; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity);
      const hx = b.left + b.width / 2, hy = b.top + b.height / 2, hit = (hx >= 0 && hy >= 0 && hx < innerWidth && hy < innerHeight) ? document.elementFromPoint(hx, hy) : null, el0 = n.parentElement, tapado = !hit || !(hit === el0 || el0.contains(hit) || hit.contains(el0)); const c = col(getComputedStyle(n.parentElement).color); c[3] *= op; return { x: b.left, y: b.top, w: b.width, h: b.height, c, vh: innerHeight, vw: innerWidth, tapado }; }); }, l.sinMedir.map(x => x.i));
  for (let pag = 0; pag < 30 && pend.size; pag++) {
    const k0 = pend.values().next().value;
    const ok = await pg.evaluate(i => { const n = window.__MID[i]; if (!n || !n.isConnected) return false; n.parentElement.scrollIntoView({ block: 'center', behavior: 'instant' }); return true; }, l.sinMedir[k0].i);
    if (!ok) { pend.delete(k0); (l.noMedidos = l.noMedidos || []).push(l.sinMedir[k0].t + '  (ya no está)'); continue; }
    let a = await cajasM(), png = null, b = null;
    for (let intento = 0; intento < 12; intento++) { await pg.waitForTimeout(90); b = await cajasM();
      const quieto = a.every((q, j) => !q || !b[j] || (Math.abs(q.x - b[j].x) < 0.5 && Math.abs(q.y - b[j].y) < 0.5 && q.c.every((v, m) => Math.abs(v - b[j].c[m]) < (m < 3 ? 2 : 0.02))));
      a = b; if (quieto) break; }
    try { png = PNG.sync.read(await pg.screenshot({ scale: 'css', timeout: 8000 })); } catch (e) { png = null; }
    const c2 = await cajasM();
    const enVista = j => { const r = c2[j]; return r && !r.tapado && r.w >= 2 && r.h >= 2 && r.y >= 0 && r.x >= 0 && r.y + r.h <= Math.min(r.vh, png ? png.height : 0) && r.x + r.w <= r.vw; };
    let medidos = 0;
    for (const k of [...pend]) { if (!png || !enVista(k)) continue; const r = c2[k], q = b && b[k];
      if (q && (Math.abs(q.x - r.x) > 1 || Math.abs(q.y - r.y) > 1)) continue; // se movió durante la captura: otra página
      const x = l.sinMedir[k]; const ra = razon(png, 0, 0, { ...x, c: r.c, r });
      if (process.env.DBGPX && ra < 1.5) (l.dbg = l.dbg || []).push({ t: x.t, metodo: 'pagina', r, ra });
      l.medidosEnPixeles++; if (ra < (x.grande ? 3 : 4.5)) l.bajo.push(x.t + '  ' + ra.toFixed(2) + ':1'); pend.delete(k); medidos++; }
    if (!medidos) { pend.delete(k0); (l.noMedidos = l.noMedidos || []).push(l.sinMedir[k0].t + '  (no quedó entero a la vista)'); }
  }
  for (const k of pend) (l.noMedidos = l.noMedidos || []).push(l.sinMedir[k].t + '  (más de 30 páginas)');
}
const ESTILO = () => {
  const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open');
  const raiz = conf || sh || document.body; const out = [];
  const P = ['display', 'position', 'color', 'backgroundColor', 'backgroundImage', 'fontFamily', 'fontSize', 'fontWeight', 'lineHeight', 'letterSpacing', 'textTransform', 'borderTopWidth', 'borderTopColor', 'borderBottomWidth', 'borderRadius', 'boxShadow', 'opacity', 'backdropFilter', 'fill', 'stroke'];
  for (const e of [raiz, ...raiz.querySelectorAll('*')]) {
    if (e.closest('#toast,script,style')) continue;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue;
    const c = getComputedStyle(e); const txt = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue.trim()).join(' ').slice(0, 30);
    out.push([e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '.' + [...e.classList].sort().join('.') + (txt ? ' «' + txt + '»' : ''), Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height), ...P.map(k => c[k])].join(' | '));
  }
  return out;
};
const ACCIONES = (saltar) => {
  const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open');
  const raiz = conf || sh || document.body; const out = []; const vistos = {};
  raiz.querySelectorAll('[data-action]').forEach(e => {
    const a = e.dataset.action; if (saltar.includes(a)) return;
    if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
    const attrs = [...e.attributes].filter(x => x.name.startsWith('data-') && !/^data-(fit|cr|tt|firma)/.test(x.name)).map(x => `[${x.name}="${CSS.escape(x.value)}"]`).join('');
    const sel = (sh && !conf ? '#sheet ' : conf ? '#confirm ' : '') + e.tagName.toLowerCase() + attrs;
    vistos[sel] = (vistos[sel] || 0) + 1; out.push({ sel, i: vistos[sel] - 1, a, txt: (e.innerText || e.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 40) });
  });
  return out;
};
// fila 45 (6v8.40, «Tus números a la vista»): en la v8, Ajustes muestra arriba sus seis datos y lleva «Preferencias», «Tus datos» y «Ayuda» a una
// pantalla cada una. Cuando una ruta termina en Ajustes, se tocan esas tres filas como una persona, se lee cada pantalla y se vuelve con su «Atrás»
// de abajo. Lo que la v7 tenía en Ajustes y está en una de esas pantallas se anota en «permitido» con el nombre de la pantalla, no como pérdida.
// Si una fila no abre su pantalla o el «Atrás» no vuelve a Ajustes, es pérdida («pant45»).
// FALLA45=1 esconde «Idioma» en «Preferencias»; FALLA45=2 esconde las tres filas que abren las pantallas. Las dos tienen que fallar.
const FALLA45 = process.env.FALLA45 || '', PANT45 = { app: 'Preferencias', datos: 'Tus datos', ayuda: 'Ayuda' };
async function leerPant45(pg) {
  const hay = await pg.evaluate(() => document.documentElement.dataset.reac === 'numeros-a-la-vista' && !document.querySelector('#sheet.open,#confirm.open') && !!document.querySelector('#view .aj-grupo .reac-ir'));
  if (!hay) return null;
  if (FALLA45 === '1') await pg.addStyleTag({ content: '#sheet .reac-pant .door[data-k=lang]{display:none!important}' });
  if (FALLA45 === '2') await pg.addStyleTag({ content: '#view .reac-ir{display:none!important}' });
  const out = { g: {}, mal: [] };
  for (const g of Object.keys(PANT45)) {
    const ok = await pg.evaluate(g => { const b = document.querySelector('#view .aj-grupo[data-g=' + g + '] .reac-ir'); if (!b || !b.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; b.click(); return true; }, g);
    if (!ok) { out.mal.push(`«${PANT45[g]}»: no se ve la fila que abre su pantalla`); continue; }
    await pg.waitForTimeout(500);
    if (!await pg.evaluate(g => !!document.querySelector('#sheet.open .reac-pant[data-g=' + g + ']'), g)) { out.mal.push(`«${PANT45[g]}»: la fila no abre su pantalla`); await pg.evaluate(() => { try { closeSheet(); } catch (e) {} }); await pg.waitForTimeout(400); continue; }
    const l = await pg.evaluate(LEER);
    out.g[g] = { T: cuenta(l.T), C: cuenta(l.C), D: cuenta(l.D) };
    const atras = await pg.evaluate(() => { const b = document.querySelector('#sheet.open .set-back [data-action=sheet-back]'); if (!b) return false; b.click(); return true; });
    await pg.waitForTimeout(500);
    if (!atras || !await pg.evaluate(() => !document.querySelector('#sheet.open') && !!document.querySelector('#view .aj-grupo .reac-ir'))) { out.mal.push(`«${PANT45[g]}»: el «Atrás» de abajo no vuelve a Ajustes`); break; }
  }
  return out;
}
async function tocar(pg, paso) {
  if (paso.js) return pg.evaluate(js => { try { (0, eval)(js); return true; } catch (e) { return false; } }, paso.js);
  return pg.evaluate(p => { const l = document.querySelectorAll(p.sel); const e = l[p.i]; if (!e) return false;
    if (p.vaciar) document.querySelectorAll('#sheet.open input:not([type=checkbox]):not([type=radio]):not([type=hidden]):not([type=file])').forEach(i => { i.value = ''; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); });
    e.click(); return true; }, paso);
}
// spec 6v8.6 · lo que se deja de ver a propósito (lista cerrada). Clave: texto exacto con su ⟨toque⟩.
const PERMITIDO = new Map([
  ['¿Cómo funciona esta pantalla?  ⟨tour⟩', '6v8.2: pasa al «?» de arriba y queda como nombre accesible'],
  ['›  ⟨tour⟩', '6v8.2: la fila de ayuda pasa al «?»'],
  ['›  ⟨month⟩', '6v8.6: sin «›» dentro del acceso redondo (fila 4)'],
  ['›  ⟨extra⟩', '6v8.6: sin «›» dentro del acceso redondo (fila 4)'],
  ['+  ⟨extra⟩', '6v8.6: sin «+» dentro del acceso redondo (fila 4)'],
  // fila 26: el acceso «Anotar un pago extra» de Hoy y «Anotar a mano» de Tu plata salen de la vista (siguen en la página); se llega por «Anotar» de la barra
  ['Anotar un pago extra  ⟨extra⟩', '6v8.6, fila 26: se llega por «Anotar» de la barra'], ['Log an extra payment  ⟨extra⟩', '6v8.6, fila 26: se llega por «Anotar» de la barra'],
  ['Anotar a mano  ⟨pf-hand⟩', '6v8.6, fila 26: se llega por «Anotar» de la barra («Anotar un gasto»)'], ['Log it by hand  ⟨pf-hand⟩', '6v8.6, fila 26: se llega por «Anotar» de la barra («Log an expense»)'],
  ['›  ⟨pf-hand⟩', '6v8.6, fila 26: la fila «Anotar a mano» sale de la vista'],
]);
const CONTROL_PERMITIDO = /\|data-action=(extra|pf-hand)(\||$)/;   // 6v8.6, fila 26: el botón sigue en la página, escondido
// fila 15: sin dibujo en las hojas que suben desde abajo (11 hojas; spec 6v8.1). Solo cuenta si la v8 lo esconde con CSS ([css]).
const HOJAS_SIN_DIBUJO = new Set(['shExtra', 'shPerDay', 'shMove', 'shAhorrar', 'shSavNext', 'shWay', 'shEss', 'shYearlyWhich', 'shYearlyAgain', 'shYearlyView', 'shWhich', 'shCmp']);
// fila 24: lo que la hoja «Más» de la 7.114 traía y ahora vive en los grupos de Ajustes («Tus datos», «Ayuda»); la hoja trae solo los ejemplos
const MAS_A_AJUSTES = /^(Más|More|Ejemplos, archivos y recorrido|Examples, files and tour|Se guardan solo en este celular\. Descargá un respaldo de vez en cuando\.|Descargar respaldo|Exportar pagos \(CSV\)|Restaurar un respaldo|Ver el recorrido otra vez|Borrar todo y empezar de cero)$/;
const MAS_CONTROLES = /\|data-action=(backup|csv|restore|tour|reset)\|/;
// 6v8.9: la línea técnica de «Contanos» dice la versión
const VERSION = /^Homecoming (7\.114|8\.0-vista[12]) · /;
const sinNbsp = t => t.replace(/\u00a0/g, ' ');
const sinCtx = t => t.replace(/ ×\d+$/, '').replace(/  ⟨[^⟩]*⟩$/, '');
function cuenta(a) { const m = new Map(); for (const x of a) m.set(x, (m.get(x) || 0) + 1); return m; }
function comparar(a, b) { // lo que está en a (v7) y falta en b (v8), respetando cuántas veces
  const mb = cuenta(b), falta = [];
  for (const [k, n] of cuenta(a)) { const d = n - (mb.get(k) || 0); if (d > 0) falta.push(d > 1 ? `${k} ×${d}` : k); }
  return falta;
}
(async () => {
  const br = await chromium.launch(); const informe = { v7: V7, v8: V8 || ('capa ' + CAPA), conf: [], rutas: 0, conPerdida: 0, hojas: {}, perdidas: [] };
  // cuáles funciones de hoja se alcanzaron (inventario: las sh* de la v7)
  const src = fs.readFileSync(V7, 'utf8'); const SH = [...new Set((src.match(/function (sh[A-Z][A-Za-z0-9_]*)\(/g) || []).map(s => s.slice(9, -1)))].filter(n => !/^(shDirty|shOpener|shKb|shTyped|shRetype|shName)$/.test(n)) // ayudantes, no hojas
    .filter(n => !/^shSync/.test(n)); // el respaldo está apagado en la beta (spec U1, window.HC_RESPALDO): sus hojas no se pueden abrir
  const alcanzadas = new Set();
  for (const cf of CONF) {
    const p7 = await abrir(br, V7, cf.w, cf.th, CAPA7), p8 = await abrir(br, V8 || V7, cf.w, cf.th, CAPA);
    for (const p of [p7]) await p.evaluate(SH => { window.__SHV = []; window.__STK = [];
      for (const n of SH) { const f = window[n]; if (typeof f === 'function') window[n] = function () { (window.__LLAM = window.__LLAM || new Set()).add(n); window.__STK.push(n); try { return f.apply(this, arguments); } finally { window.__STK.pop(); } }; }
      const o = window.openSheet; window.openSheet = function () { window.__SHV.push(window.__STK[window.__STK.length - 1] || 'openSheet'); return o.apply(this, arguments); }; }, SH);
    const t0 = Date.now(); let rutasConf = 0;
    for (const est of ESTADOS) {
      await preparar(p7, est); await preparar(p8, est);
      const prof = est === 'base' ? PROF : PROF_OTROS;
      for (const tab of ['today', 'debts', 'savings', 'progress']) {
        // cola de rutas: cada ruta es una lista de pasos desde la pestaña recién abierta
        const cola = [[]];
        if (tab === 'today' && (est === 'base' || est === 'pro')) for (const js of DIRECTAS) cola.push([{ js, a: 'js:' + js.replace(/\(.*$/, '').replace(/^.*; /, ''), txt: '' }]);
        while (cola.length) {
          const ruta = cola.shift(); const nombre = `${cf.w}-${cf.th} ${est} ${tab}` + ruta.map(p => ' › ' + p.a + (p.txt ? '«' + p.txt + '»' : '')).join('');
          if (SOLO && !nombre.includes(SOLO) && ruta.length) continue;
          await Promise.all([reiniciar(p7, tab), reiniciar(p8, tab)]);
          let ok = true, faltaToque = null;
          for (const paso of ruta) {
            const [a, b] = await Promise.all([tocar(p7, paso), tocar(p8, paso)]);
            if (a && !b) { faltaToque = paso; ok = false; break; }
            if (!a) { ok = false; break; }
            await p7.waitForTimeout(550);
          }
          if (!ok && !faltaToque) continue;
          const shv = await p7.evaluate(() => window.__SHV.splice(0)); shv.forEach(n => alcanzadas.add(n));
          (await p7.evaluate(() => [...(window.__LLAM || [])])).forEach(n => alcanzadas.add(n));
          if (!faltaToque) await p8.evaluate(() => { const g = [...document.querySelectorAll('.aj-grupo button[aria-expanded="false"]')]; g.forEach(b => b.click()); return g.length; }).then(n => n && p8.waitForTimeout(150)); // fila 24: los grupos cerrados de Ajustes se abren para leer lo de adentro
          const [l7, l8] = await Promise.all([p7.evaluate(LEER), faltaToque ? null : p8.evaluate(LEER)]);
          if (MODO === 'igual' && !faltaToque) { const [e7, e8] = await Promise.all([p7.evaluate(ESTILO), p8.evaluate(ESTILO)]); const a = comparar(e7, e8), b = comparar(e8, e7); if (a.length || b.length) { l8.__estilo = { soloMaqueta: a.slice(0, 15), soloApp: b.slice(0, 15), n: [a.length, b.length] }; } }
          await Promise.all([medirPixeles(p7, l7), faltaToque ? null : medirPixeles(p8, l8)]); // después de leer el estilo: medir mueve el scroll
          const pant45 = faltaToque ? null : await leerPant45(p8); // fila 45: las tres pantallas de Ajustes (después de medir: abrirlas mueve la página)
          if (process.env.DBG) console.log(nombre, JSON.stringify(l7.abierto), shv.join(','), await p7.evaluate(() => [tab, sheetOpen(), document.querySelectorAll('#view [data-action]').length]));
          rutasConf++; informe.rutas++;
          const hojaN = shv.length ? shv[shv.length - 1] : (l7.abierto.hoja ? '?' : 'pantalla:' + tab);
          const H = informe.hojas[hojaN] = informe.hojas[hojaN] || { rutas: 0, conPerdida: 0 }; H.rutas++;
          const P = { ruta: nombre, hoja: hojaN };
          if (faltaToque && faltaToque.a === 'fb-off') P.permitido = ['⟨fb-off⟩ «' + faltaToque.txt + '»  → 6v8.22 («Contanos» sin «Quitar esta línea»: la línea va siempre)'];   // solo ese toque; cualquier otro sigue siendo pérdida
          else if (faltaToque) P.toqueQueFalta = faltaToque;
          else {
            if (l7.donde !== l8.donde) P.seAbre = `v7 ${l7.donde} · v8 ${l8.donde}`;
            const ft = comparar(l7.T, l8.T); const todo8 = cuenta(l8.todo);
            const perm = ft.filter(t => PERMITIDO.has(t.replace(/ ×\d+$/, ''))); if (perm.length) P.permitido = perm;
            const ft2 = ft.filter(t => !PERMITIDO.has(t.replace(/ ×\d+$/, '')));
            // un texto que la v7 corta con «…» y la v8 muestra más largo (mismo comienzo, mismo toque) no se perdió: «cortados»
            const ctxDe = t => (t.replace(/ ×\d+$/, '').match(/  ⟨[^⟩]*⟩$/) || [''])[0];
            const cortados = ft2.filter(t => { const s7 = sinCtx(t); if (!/…$/.test(s7) || s7.length < 3) return false; const pre = s7.slice(0, -1);
              return l8.T.some(u => ctxDe(u) === ctxDe(t) && sinCtx(u).length > pre.length && sinCtx(u).startsWith(pre)); });
            if (cortados.length) P.cortados = cortados;
            const movidos = ft2.filter(t => !cortados.includes(t) && sinCtx(t).length >= 4 && todo8.has(sinCtx(t))), textos = ft2.filter(t => !movidos.includes(t) && !cortados.includes(t));
            const cifras = textos.filter(t => /\d/.test(sinCtx(t)));
            if (textos.length) P.textos = textos.filter(t => !/\d/.test(sinCtx(t))); if (cifras.length) P.cifras = cifras;
            if (movidos.length) P.movidos = movidos;
            const fc0 = comparar(l7.C, l8.C).filter(k => !/data-id=[a-z0-9]{7}\|/.test(k)); const fcp = fc0.filter(k => CONTROL_PERMITIDO.test(k.replace(/ ×\d+$/, ''))); if (fcp.length) P.permitido = (P.permitido || []).concat(fcp); const fc = fc0.filter(k => !fcp.includes(k)); if (fc.length) P.controles = fc; // ids al azar de una deuda recién creada en la ruta
            const sinNum = x => x.replace(/  [\d.]+:1$/, ''), b7 = new Set(l7.bajo.map(sinNum)); const bc = l8.bajo.filter(x => !b7.has(sinNum(x))); if (bc.length) P.contraste = bc;
            // una cifra que la v8 muestra y la v7 no: la matemática no cambia con el reskin (spec 6v8.5)
            const nuevas = comparar(l8.T.filter(t => /\d/.test(sinCtx(t))).map(sinCtx), l7.T.filter(t => /\d/.test(sinCtx(t))).map(sinCtx)); if (nuevas.length) P.cifrasNuevas = nuevas;
            const fd = comparar(l7.D, l8.D); if (fd.length) P.dibujos = fd;
            if (P.textos && !P.textos.length) delete P.textos;
            const porque = {}; for (const [k, o] of l8.ocultos) porque[k] = o;
            for (const lst of ['textos', 'cifras', 'controles', 'dibujos']) if (P[lst]) P[lst] = P[lst].map(k => porque[k.replace(/ ×\d+$/, '')] ? `${k}  [${porque[k.replace(/ ×\d+$/, '')]}]` : k);
          }
          if (!faltaToque) { // permisos con regla (spec 6v8.6 y 6v8.8): se anotan en «permitido» y no cuentan como pérdida
            const ult = ruta.length ? ruta[ruta.length - 1].a : '', perm = P.permitido = P.permitido || [];
            const quita = (lst, f, why) => { if (!P[lst]) return; const q = P[lst].filter(f); if (q.length) { perm.push(...q.map(x => x + '  → ' + why)); P[lst] = P[lst].filter(x => !q.includes(x)); if (!P[lst].length) delete P[lst]; } };
            quita('cifras', x => VERSION.test(sinCtx(x)), '6v8.9 (versión)'); quita('cifrasNuevas', x => VERSION.test(sinCtx(x)), '6v8.9 (versión)');
            // 6v8.8 diferencia 9: «a · b · c» se parte en «a ·», «b ·», «c»; vale si la v8 muestra todas las partes
            if (P.cifras) { const todas8 = cuenta(l8.T.map(t => sinNbsp(sinCtx(t)))), usadas = [];
              quita('cifras', x => { const p = sinNbsp(sinCtx(x)).split(' · '); if (p.length < 2) return false; const partes = p.map((q, i) => i < p.length - 1 ? q + ' ·' : q); if (!partes.every(q => todas8.has(q))) return false; usadas.push(...partes); return true; }, '6v8.8 diferencia 9 (partes con «·»)');
              if (P.cifrasNuevas && usadas.length) { const u = cuenta(usadas), resto = [];
                for (const x of P.cifrasNuevas) { const m = x.match(/^(.*?)(?: ×(\d+))?$/); let n = +(m[2] || 1); const k = sinNbsp(m[1]); const quitar = Math.min(n, u.get(k) || 0); if (quitar) { u.set(k, u.get(k) - quitar); n -= quitar; perm.push(k + (quitar > 1 ? ' ×' + quitar : '') + '  → 6v8.8 diferencia 9 (parte)'); } if (n > 0) resto.push(n > 1 ? `${m[1]} ×${n}` : m[1]); }
                if (resto.length) P.cifrasNuevas = resto; else delete P.cifrasNuevas; } }
            if (l8.rcSale && l8.rcSale.length) { const rs = new Set(l8.rcSale), base = x => x.replace(/  \[[^\]]*\]$/, '').replace(/ ×\d+$/, '');
              for (const lst of ['textos', 'cifras', 'controles']) quita(lst, x => rs.has(base(x)), 'fila 31 (el camino lo quita a propósito)');
              // «Terminás…» es el mismo #planOrder sin su primera frase (fila 31): la v7 lo tiene en un pedazo que empieza con «. »
              quita('cifras', x => { const m = sinCtx(base(x)).match(/^\. (.+)$/); return !!m && l8.T.some(u => sinCtx(u) === m[1]); }, 'fila 31 (#planOrder sin «Lo de más va a…»)');
              quita('cifrasNuevas', x => l7.T.some(u => sinCtx(u) === '. ' + x), 'fila 31 (#planOrder sin «Lo de más va a…»)'); }
            if (l8.tpSale && l8.tpSale.length) { const ts = new Set(l8.tpSale), base = x => x.replace(/  \[[^\]]*\]$/, '').replace(/ ×\d+$/, '');
              for (const lst of ['textos', 'cifras', 'controles']) quita(lst, x => ts.has(base(x)), 'fila 35 (Tu plata: el bloque pasa a su fila de «Tu mes» y a su hoja)'); }
            if (l8.tpPct && l8.tpPct.length) { const tp = new Set(l8.tpPct.map(sinNbsp)); quita('cifrasNuevas', x => tp.has(sinNbsp(x.replace(/ ×\d+$/, ''))), 'fila 35 (el porcentaje de cada barrita, cifra nueva votada)'); }
            if (l8.tpYr) quita('cifrasNuevas', x => sinNbsp(l8.tpYr).includes(sinNbsp(x.replace(/ ×\d+$/, ''))), 'fila 35 (la cajita «Apartá al mes» de «Gastos del año» pasa a su hoja)');
            // fila 35: con el PRO listo, «Lo básico» abre la hoja «Lo básico hasta tu día de pago» (antes bajaba a #bgCard en la pantalla). Lo que la
            // v7 tenía en #bgCard tiene que estar en la hoja; lo demás de la pantalla queda detrás de la hoja
            if (P.seAbre && l8.tpHoja && l7.donde !== l8.donde && /^(ess|bg-go)$/.test(ult) && l7.enBg) { const eb = new Set(l7.enBg), base = x => x.replace(/  \[[^\]]*\]$/, '').replace(/ ×\d+$/, '');
              perm.push('v7 pantalla · v8 hoja  → fila 35 («Lo básico» abre su hoja)'); delete P.seAbre;
              for (const lst of ['textos', 'cifras', 'controles', 'dibujos']) quita(lst, x => !eb.has(base(x)), 'fila 35 (queda detrás de la hoja de «Lo básico»)');
              // el número grande de #bgCard («₡X», «te quedan de ₡Y») no va en la hoja: va en la fila «Lo básico» de «Tu mes» (la frase, solo con un gasto anotado)
              const fe = sinNbsp(l8.tpEss || ''); quita('cifras', x => { const m = sinNbsp(base(x)).match(/[₡$][\d,.]+/g); return !!m && m.every(v => fe.includes(v)); }, 'fila 35 (el monto de lo básico va en su fila de «Tu mes»)'); }
            if (HOJAS_SIN_DIBUJO.has(hojaN)) quita('dibujos', x => /\[css\]$/.test(x), 'fila 15 (hoja sin dibujo)');
            if (ult === 'settings') quita('dibujos', x => /\[css\]$/.test(x), 'fila 24 (Ajustes sin la llave)');
            if (ult === 'settings') quita('textos', x => /^(Más|More|Ejemplos, archivos y recorrido|Examples, files and tour)  ⟨more⟩$/.test(x.replace(/ ×\d+$/, '')), 'fila 24 (la fila «Más» pasa a «Datos de ejemplo», mismo toque)');
            // 6v8.8 diferencia 1: la ventana del recorrido de Tu plata va de borde a borde (0 a W); las piezas de los costados quedan fuera de la pantalla porque no hay costado que tapar
            if (ruta.some(p => p.a === 'tour')) quita('controles', x => /^div\|\|tourB[23]\|data-action=tour-nudge\|  \[recortado\]$/.test(x.replace(/ ×\d+$/, '')), '6v8.8 diferencia 1 (ventana de borde a borde)');
            if (pant45) { // fila 45: lo que está en una de las tres pantallas de Ajustes, con la misma cantidad
              if (pant45.mal.length) P.pant45 = pant45.mal;
              const base = x => x.replace(/  \[[^\]]*\]$/, '').replace(/ ×\d+$/, ''), veces = x => +((x.replace(/  \[[^\]]*\]$/, '').match(/ ×(\d+)$/) || [0, 1])[1]);
              for (const [g, m] of Object.entries(pant45.g)) for (const [lst, k] of [['textos', 'T'], ['cifras', 'T'], ['movidos', 'T'], ['controles', 'C'], ['dibujos', 'D']])
                quita(lst, x => (m[k].get(base(x)) || 0) >= veces(x), `fila 45 (en la pantalla «${PANT45[g]}» de Ajustes)`); }
            if (hojaN === 'shMore') { quita('textos', x => MAS_A_AJUSTES.test(sinCtx(x).trim()), 'fila 24 (en los grupos de Ajustes)'); quita('movidos', x => MAS_A_AJUSTES.test(sinCtx(x).trim()), 'fila 24 (en los grupos de Ajustes)'); quita('controles', x => MAS_CONTROLES.test(x), 'fila 24 (en los grupos de Ajustes)'); }
            // 6v8.22: «Contanos» sin «Quitar esta línea» (la línea técnica va siempre en el mensaje). Solo en su hoja y solo ese texto y ese toque
            if (hojaN === 'shFb') { quita('textos', x => /^(Quitar esta línea|Remove this line)  ⟨fb-off⟩$/.test(x.replace(/ ×\d+$/, '')), '6v8.22 («Contanos» sin «Quitar esta línea»)');
              quita('controles', x => /\|data-action=fb-off\|/.test(x), '6v8.22 («Contanos» sin «Quitar esta línea»)'); }
            // 6v8.23: el día del mes pasa de campo de texto a lista nativa (rueda del iPhone). Vale solo si la v8 tiene, en esa misma pantalla, la lista con el mismo id
            { const sel8 = new Set(l8.C.filter(k => /^select\|/.test(k)).map(k => k.split('|')[2]));
              quita('controles', x => { const m = x.match(/^input\|text\|(sPay|onbDay|wDue|dDue)\|/); return !!m && sel8.has(m[1]); }, '6v8.23 (el día con la lista nativa, mismo id)'); }
            // 6v8.11 b: el precio del PRO en español con punto («US$4.99»); vale solo si la v8 muestra la frase nueva exacta
            { const PV = 'US$4,99 al mes o US$29,99 al año. En la beta es gratis.', PN = 'US$4.99 al mes o US$29.99 al año. En la beta es gratis.', hayN = l8.T.some(u => sinNbsp(sinCtx(u)) === PN);
              quita('cifras', x => hayN && sinNbsp(sinCtx(x.replace(/ ×\d+$/, ''))) === PV, '6v8.11 b (precio del PRO con punto)');
              quita('cifrasNuevas', x => l7.T.some(u => sinNbsp(sinCtx(u)) === PV) && sinNbsp(x.replace(/ ×\d+$/, '')) === PN, '6v8.11 b (precio del PRO con punto)'); }
            // 6v8.23: en Ajustes la lista del día no tiene fila vacía, así que «vaciar y Guardar» no la deja en blanco (la v7 guardaba el día 1).
            // Solo en esa ruta (día de pago vaciado y guardado) y solo la cajita «Hasta tu día de pago» («N días», «hasta el N»)
            if (/^vacío\+/.test(ult) && ruta.some(p => p.a === 'set-f' && /d[ií]a de pago|payday/i.test(p.txt || ''))) {
              const dia = x => /^(\d+ d[ií]as?|hasta el \d+|\d+ days?|until the \d+(st|nd|rd|th)?)$/.test(sinNbsp(sinCtx(x.replace(/  \[[^\]]*\]$/, '').replace(/ ×\d+$/, ''))));
              quita('cifras', dia, '6v8.23 (la lista del día no se deja vacía)'); quita('cifrasNuevas', dia, '6v8.23 (la lista del día no se deja vacía)'); }
            if (!perm.length) delete P.permitido;
          }
          if (l8 && l8.__estilo) P.estilo = l8.__estilo;
          const perdida = P.contraste || P.estilo || P.toqueQueFalta || P.seAbre || P.pant45 || P.textos || P.cifras || P.cifrasNuevas || P.controles || P.dibujos;
          if (process.env.DBGPX && l8 && l8.dbg) console.log(nombre, JSON.stringify(l8.dbg.filter(d => d.ra < 1.5)).slice(0, 600));
          if (perdida) { informe.conPerdida++; H.conPerdida++; informe.perdidas.push(P); }
          else if (P.movidos) informe.perdidas.push(P);
          // hijos: si este paso abrió algo nuevo (hoja, confirmación) o cambió de pantalla, se recorren sus toques
          if (ruta.length < prof && !faltaToque) {
            const acc = await p7.evaluate(ACCIONES, [...SALTAR]);
            const abiertoAlgo = ruta.length === 0 || l7.abierto.hoja || l7.abierto.conf || l7.abierto.pantalla;
            if (abiertoAlgo) for (const x of acc) cola.push(ruta.concat([x]));
            if (l7.abierto.hoja && ruta.length && ruta.length < prof + 1 && !ruta.some(p => p.vaciar) && await p7.evaluate(() => !!document.querySelector('#sheet.open input:not([type=checkbox]):not([type=radio]):not([type=hidden])')))
              for (const x of acc.filter(x => /save|confirm|ok|next|go/.test(x.a))) cola.push(ruta.concat([{ ...x, vaciar: true, a: 'vacío+' + x.a }]));
          }
        }
      }
    }
    const e7 = p7._err.filter(x => !/favicon/.test(x)), e8 = p8._err.filter(x => !/favicon/.test(x));
    informe.conf.push({ ...cf, rutas: rutasConf, segundos: Math.round((Date.now() - t0) / 1000), erroresConsola: { v7: e7.slice(0, 10), v8: e8.slice(0, 10) } });
    await p7.context().close(); await p8.context().close();
  }
  for (const p of []) {} // (las llamadas se juntan abajo)
  informe.inventario = { funciones: SH.length, alcanzadas: [...alcanzadas].sort(), noAlcanzadas: SH.filter(n => !alcanzadas.has(n)) };
  const hojas = Object.entries(informe.hojas); const sinP = hojas.filter(([, h]) => !h.conPerdida).length;
  informe.resumen = `${sinP} de ${hojas.length} hojas y pantallas sin pérdidas · ${informe.rutas - informe.conPerdida} de ${informe.rutas} rutas · funciones de hoja alcanzadas ${alcanzadas.size} de ${SH.length}`;
  const sal = process.env.SALIDA || path.join(require('os').tmpdir(), 'sinperdidas.json') /* K346: fuera del repo, así git status queda vacío para el último paso */; fs.writeFileSync(sal, JSON.stringify(informe, null, 1));
  console.log(informe.resumen); console.log('detalle:', sal);
  await br.close(); process.exit(informe.conPerdida ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
