// medir.js · prueba de Ajustes «Tus números a la vista» (spec 6v8.40, PASE fila 45). Copia de la prueba de la maqueta de Diseño
// (semana-16nov/ajustes/maqueta/medir.js) que dio 1204 de 1204 con EXTRA=parejo; cambios del constructor (17 nov): mide la capa construida
// (v8/js/67-ajustes-vista.js) en vez de inyectar la maqueta; la «v8 de hoy» es la fila 24 (window.__v8AjVista=false en la misma app);
// PROPS=numeros-a-la-vista y EXTRA=parejo por omisión; Chromium de CHROME; tandas y fotos en HC_SCRATCH (o el temporal). Sale con 1 si algo falla.
// Uso: ANCHO=440 node medir.js (una tanda: guarda datos/tandas/medir-440.json) · node medir.js --resumen (junta las 9 tandas y mide el contraste)
//      FALLA=<regla> ANCHO=440 node medir.js  (sabotaje; reglas abajo en SABOTAJE) · ESTADOS=base,en · PROPS=ajustes-una-vez
// Anchos 320…440 · día y noche · estados de h.ESTADOS · las dos propuestas. Compara contra la v8 de hoy (mismo ancho, tema y estado).
// Vistas: «Cada cosa una vez»: entrada (solo «Tus números» abierto) y abiertos (los cuatro). «Tus números a la vista»: raiz y las pantallas app, datos y ayuda.
const { chromium } = require('playwright'); const h = require('./h.cjs'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TODOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
const RESUMEN = process.argv.includes('--resumen');
const ANCHOS = process.env.ANCHO ? process.env.ANCHO.split(',').map(Number) : TODOS;
const TEMAS = process.env.TEMAS ? process.env.TEMAS.split(',') : ['light', 'dark'], PROPS = process.env.PROPS ? process.env.PROPS.split(',') : ['numeros-a-la-vista'];
const ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const FALLA = process.env.FALLA || '';
const ALTO = w => w <= 320 ? 568 : w <= 375 ? 667 : w <= 393 ? 844 : w <= 414 ? 896 : 956;
const { pegados } = require('./espacio-lib.cjs');
const VAR = PROPS.length === 1 && PROPS[0].includes('@') ? '-' + PROPS[0].split('@')[1] : ''; // PROPS=numeros-a-la-vista@vista: la variante, con sus propias tandas (datos/tandas-vista) y su resumen (datos/medir-vista.json)
const ES_VAR = p => p.includes('@');
const EXTRA = (process.env.EXTRA ?? 'parejo').split(',').filter(Boolean), MIO = EXTRA.includes('mio'); // 17 nov: EXTRA=parejo (sin número grande) y EXTRA=parejo,mio (además vuelve el rótulo «Preferencias»); tandas y resumen aparte
const SUF = VAR + (EXTRA.length ? '-' + EXTRA.join('-') : '') + (FALLA ? '-falla-' + FALLA : '');
const BASE = path.join(process.env.HC_SCRATCH || require('os').tmpdir(), 'ajustes45'), TMP = path.join(BASE, 'contraste' + SUF); // fotos del contraste: en el disco local (son muchas)
const TANDAS = path.join(BASE, 'tandas' + SUF); fs.mkdirSync(TANDAS, { recursive: true });

// ---------------------------------------------------------------- «no se pierde nada»: lista EXACTA de lo que sale y de lo que entra, con su porqué
// Se compara el texto visible de Ajustes en la v8 de hoy con los cuatro grupos abiertos (todo lo que Ajustes tiene) contra la propuesta.
const SALEN = {
  'ajustes-una-vez': [
    { t: /^(Ver el recorrido otra vez|See the tour again)$/, n: 1, porque: 'la fila sale de Ajustes: el «?» de la barra de arriba abre el mismo recorrido a 1 toque (voto de Wil)' },
    { t: /^(¿Algo no se entiende\? Escribinos\.|Something unclear\? Write to us\.)$/, n: 1, porque: 'segunda línea de «Contanos»: sale de la vista para que todas las filas midan igual (queda como nombre accesible del botón); la hoja «Contanos» abre con su pregunta (voto de Wil)' },
  ],
  'numeros-a-la-vista': [],
  'numeros-a-la-vista@vista': [{ t: /^(Preferencias|Preferences)$/, n: 1, porque: 'el rótulo del grupo: sus tres filas quedan a la vista en la lista de Ajustes y ya no hay nada que abrir con ese nombre (sigue en la página, escondido)' }],
};
const ENTRAN = {
  'ajustes-una-vez': [{ t: 'DEMO', n: 1, porque: 'el dato de la fila «Datos de ejemplo»: el nombre del ejemplo cargado, t("demo_"+S.demo); solo con datos de ejemplo' }],
  'numeros-a-la-vista@vista': [], // un solo «Atrás» por pantalla (el de arriba, que ya es de la app): no entra nada
  'numeros-a-la-vista': [{ t: /^(Atrás|Back)$/, n: 3, porque: 'el «Atrás» de abajo de cada una de las tres pantallas (t("ob_back"), el mismo botón sheet-back de «Moneda» y «Datos de ejemplo»)' }],
};
const TEXTOS = sel => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const out = []; const root = document.querySelector(sel); if (!root) return out;
  for (const e of root.querySelectorAll('*')) { if (!e.checkVisibility() || e.closest('[aria-hidden="true"]')) continue; const cs = getComputedStyle(e); if (cs.position === 'absolute' && parseFloat(cs.width) <= 1) continue; // escondido a la vista (solo lector de pantalla)
    const own = [...e.childNodes].some(n => n.nodeType === 3 && N(n.nodeValue)); if (!own) continue; const t = N([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join(' ')); if (t && t !== '›') out.push(t); }
  return out; };
function multiset(a) { const m = new Map(); a.forEach(x => m.set(x, (m.get(x) || 0) + 1)); return m; }
function resta(a, b) { const A = multiset(a), B = multiset(b), o = []; for (const [k, n] of A) { const d = n - (B.get(k) || 0); for (let i = 0; i < d; i++) o.push(k); } return o; }
// hallazgo 16 de Revisión (18 nov): cinco reglas del 6v8.40 que la prueba no vigilaba. Escritas por el constructor desde el spec, sin copiar las sondas de Revisión.
// 6v8.40 punto 1: «Tus números» es un rótulo, no un botón
const ROTULO = () => { const g = document.querySelector('#view .aj-grupo[data-g="num"]'); if (!g) return { error: 'sin el grupo num' };
  const vis = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().height > 1;
  const r = g.querySelector('.aj-rot'), rots = r ? [...r.querySelectorAll('*'), r].filter(e => vis(e) && [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) : [];
  const botones = r ? [...r.querySelectorAll('button,[role=button],[data-action],a[href]')].filter(vis).length : -1;
  return { texto: rots.map(e => e.textContent.trim()).join('|'), botones, enBoton: rots.some(e => !!e.closest('button,[role=button],[data-action]')), esperado: t('aj_num') }; };
// 6v8.40 punto 2: los seis datos con la misma letra (20/26, peso 500)
// 6v8.52 g punto 3 («Nunca cortada», Wil 21 nov 16:54:20Z): al llegar, el renglón de donar se ve entero y termina a 16 px o más del área segura
// de abajo, o empieza en el borde de abajo o más abajo. El área se mide aparte con env(), no con el relleno de la línea. Reemplaza «una-pantalla-440x956».
const DONAR = () => { const p = document.querySelector('#view .dn-pie'); if (!p) return { ok: false, error: 'sin la línea de donar' };
  const d = document.createElement('div'); d.style.cssText = 'position:fixed;bottom:0;width:1px;height:env(safe-area-inset-bottom,0px)'; document.body.appendChild(d); const area = d.getBoundingClientRect().height; d.remove();
  const r = p.querySelector('.dn-amor').getBoundingClientRect(), ini = r.top + scrollY, fin = r.bottom + scrollY, aire = Math.round((innerHeight - area - fin) * 10) / 10;
  return { ok: p.parentElement.lastElementChild === p && scrollY === 0 && (aire >= 15.5 || ini >= innerHeight - 0.5), lugar: ini >= innerHeight - 0.5 ? 'debajo' : 'a la vista', ini, fin, aire, area, vh: innerHeight, sy: scrollY }; };
const LETRA = () => [...document.querySelectorAll('#view .aj-grupo[data-g="num"] .reac-dato')].filter(e => e.checkVisibility()).map(e => { const v = e.querySelector('.val'), c = v && getComputedStyle(v);
  return { k: e.dataset.k, f: c ? c.fontSize + '/' + c.lineHeight + ' ' + c.fontWeight : 'sin .val' }; });
// 6v8.40 punto 3: una pareja en dos columnas tiene su rótulo y su dato en un renglón cada uno, sin salirse; si no cabe, va apilada
const PAREJAS = () => { const d = k => document.querySelector(`#view .aj-grupo[data-g="num"] .reac-dato[data-k="${k}"]`), out = [];
  const renglones = e => { const c = getComputedStyle(e); return Math.round(e.getBoundingClientRect().height / parseFloat(c.lineHeight)); };
  for (const [a, b] of [['ess', 'fund'], ['pay', 'name']]) { const A = d(a), B = d(b); if (!A || !B) { out.push(a + '/' + b + ': falta'); continue; }
    const ra = A.getBoundingClientRect(), rb = B.getBoundingClientRect(), juntas = Math.abs(ra.top - rb.top) < 1 && ra.right <= rb.left + 1;
    if (!juntas) continue; // apilada: una casilla por renglón
    for (const e of [A, B]) for (const p of ['.dl', '.val']) { const x = e.querySelector(p); if (!x) { out.push(e.dataset.k + p + ': falta'); continue; }
      const n = renglones(x), sale = x.scrollWidth > x.clientWidth + 1; if (n > 1 || sale) out.push(`${e.dataset.k}${p} «${x.textContent.trim().slice(0, 24)}» ${n} renglones${sale ? ', se sale' : ''}`); } }
  return out; };
// 6v8.40 punto 4: «Borrar todo y empezar de cero» en rojo en «Tus datos». El color se lee de la regla del CSS de la capa (no se escribe en la prueba)
// y tiene que ser un rojo (el canal rojo 60 o más por encima de los otros dos) y distinto del de las otras filas
const BORRAR = () => { const b = document.querySelector('#sheet.open .reac-pant > .aj-borrar'); if (!b || !b.checkVisibility()) return { error: 'sin «Borrar todo» a la vista' };
  const cx = document.createElement('canvas').getContext('2d'); const rgb = c => { cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); return [...cx.getImageData(0, 0, 1, 1).data].slice(0, 3); };
  let regla = null; for (const ss of document.styleSheets) { let rs; try { rs = ss.cssRules; } catch (e) { continue; } for (const r of rs) if (r.selectorText && /\.reac-pant\s*>\s*\.aj-borrar$/.test(r.selectorText.split(',').pop().trim()) && r.style.color) regla = r.style.color; }
  const otra = document.querySelector('#sheet.open .reac-pant .aj-filas > .door .dl, #sheet.open .reac-pant .aj-filas > .door');
  const c = rgb(getComputedStyle(b).color), o = otra ? rgb(getComputedStyle(otra).color) : null;
  return { color: c, regla, reglaRgb: regla ? rgb(regla) : null, otra: o }; };
const fallas = [], cuenta = {}; const ok = (regla, bien, que) => { cuenta[regla] = cuenta[regla] || { si: 0, total: 0 }; cuenta[regla].total++; if (bien) cuenta[regla].si++; else fallas.push(regla + ' · ' + que); };

// ---------------------------------------------------------------- sabotajes: uno por regla (CSS, o JS con «js:»)
const SABOTAJE = {
  fuera: 'body.set-mode #view .aj-filas>.door .val{margin-right:-90px!important} #sheet .reac-pant .aj-filas>.door .val{margin-right:-90px!important}',
  // espacio-lib mide «cosas» (con fondo o cuatro bordes) contra textos y otras cosas que no estén una dentro de otra; no mide rellenos ni rayas de un solo borde.
  // En Ajustes las cosas son el bloque de «Tus números a la vista» y el «Atrás» de abajo de sus pantallas. El sabotaje pega el rótulo «Tus números» al bloque (2 px).
  // (El primer sabotaje que escribí, relleno de 3 px en el bloque y la frase a 2 px de la raya, NO hizo fallar la regla: la librería no mide eso. Ver MEDIDAS.)
  espacio: 'html[data-reac="numeros-a-la-vista"] body.set-mode #view .aj-grupo[data-g="num"] .aj-rot{margin-bottom:2px!important}',
  signo: 'body.set-mode #view .aj-filas>.door>.chev,#sheet .reac-pant .aj-filas>.door>.chev{color:#3A4256!important}',
  toque: 'body.set-mode #view .aj-filas>.door,body.set-mode #view .aj-filas>.door.reac-dato{min-height:30px!important;padding:3px 0!important}',
  contraste: 'body.set-mode #view .aj-filas>.door .dl{color:#5B6477!important}',
  perdido: 'body.set-mode #view .aj-filas>[data-action=csv],#sheet .reac-pant .aj-filas>[data-action=csv]{display:none!important}',
  alto: 'body.set-mode #view .aj-filas>.door[data-k=lang]{padding:22px 0!important}',
  pantalla: 'html[data-reac="numeros-a-la-vista"] body.set-mode #view .aj-grupo[data-g=num] .aj-filas>.door.reac-dato{min-height:150px!important}',
  error: 'js:window.__v8runs.push(()=>{if(typeof setScr!=="undefined"&&setScr)console.error("sabotaje")})',
  fila22: 'js:window.AJ_ABIERTOS=["num","app"]',
  sinatras: '#sheet #sheetBody .btnrow.set-back{display:none!important}', // 17 nov, variante «mio»: se quita el «Atrás» de abajo de las pantallas
  forma6: '@media (max-width:359px){html[data-reac-sal="parejo"][data-reac="numeros-a-la-vista"] body.set-mode #view .aj-grupo[data-g="num"] .aj-filas>.door.reac-dato[data-k="hrs"]{grid-template-columns:minmax(0,1fr) auto auto!important;grid-template-areas:"dl val chev"!important}}', // 17 nov, «Tus números a la vista» sin número grande: una casilla vuelve a la forma de renglón
  sinrotulo: 'html[data-reac-mio][data-reac="numeros-a-la-vista"][data-reac-pref="vista"] body.set-mode #view .aj-grupo.reac-pref .aj-rot.aj-rot{display:none!important}', // 17 nov, variante «mio»: se esconde el rótulo «Preferencias» que la variante devuelve
  atras: 'js:document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest("#fullBar button"))setTimeout(()=>{if(typeof setScr!=="undefined"&&setScr)setClose()},120)},true)', // «‹ Atrás» te saca de Ajustes
  forma: '@media (max-width:359px){html[data-reac-pref="vista"] body.set-mode #view .aj-grupo[data-g="num"] .aj-filas>.door.reac-dato[data-k="hrs"]{grid-template-columns:minmax(0,1fr) auto auto!important;grid-template-areas:"dl val chev"!important}}', // una casilla vuelve a llevar el dato a la derecha
  pref: 'html[data-reac-pref="vista"] body.set-mode #view .aj-grupo.reac-pref .aj-filas>.door[data-k="theme"] .val{display:none!important}', // «Tema» deja de enseñar su dato
  prefalto: 'html[data-reac-pref="vista"] body.set-mode #view .aj-grupo.reac-pref .aj-filas>.door[data-k="theme"]{padding:23px 0!important}', // la fila «Tema» crece 18 px (el sabotaje «pref» lo atrapó no-se-pierde y no esta regla: la regla lee el dato aunque esté escondido)
  dosatras: 'js:(()=>{const o=window.openSheet;window.openSheet=function(h,re,fo,nm){if(re&&/^settings:/.test(re.k||""))h+=\'<div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">\'+t("ob_back")+"</button></div>";return o.call(this,h,re,fo,nm)}})()', // vuelve el «Atrás» de abajo
  abre: 'js:document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".reac-ir"))setTimeout(()=>closeSheet(),50)},true)',
};

// ---------------------------------------------------------------- medidas en la página
const FUERA = sel => { const W = innerWidth, o = [], root = document.querySelector(sel); if (!root) return ['no hay ' + sel];
  for (const e of root.querySelectorAll('*')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; const cs = getComputedStyle(e); if (cs.position === 'absolute' && r.width <= 1.5) continue;
    if (r.right > W + 0.5 || r.left < -0.5) o.push('fuera ' + (e.id || e.className || e.tagName) + ' ' + r.left.toFixed(0) + '→' + r.right.toFixed(0));
    if ((cs.overflow === 'hidden' || cs.textOverflow === 'ellipsis') && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) o.push('cortado ' + e.textContent.trim().slice(0, 20));
    // un dato que se sale de su fila o de su casilla
    if (e.classList.contains('val') || e.classList.contains('dl')) { const p = e.closest('button'); if (p) { const q = p.getBoundingClientRect(); if (r.right > q.right + 0.5 || r.left < q.left - 0.5 || r.bottom > q.bottom + 0.5 || r.top < q.top - 0.5 || e.scrollWidth > e.clientWidth + 1) o.push('se sale de su fila «' + e.textContent.trim().slice(0, 20) + '»'); } } }
  return o; };
const TOQUES = sel => { const o = [], root = document.querySelector(sel); for (const e of root.querySelectorAll('button, [data-action]')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1) continue; if (r.width < 43.5 || r.height < 43.5) o.push((e.className || e.tagName) + (e.dataset.k ? '[' + e.dataset.k + ']' : '') + ' ' + r.width.toFixed(1) + '×' + r.height.toFixed(1)); } return o; };
const ALTOS = () => { const o = []; for (const e of document.querySelectorAll('#view .aj-cuerpo:not([hidden]) .aj-filas > *, #view .aj-cuerpo:not([hidden]) > .aj-borrar')) { if (!e.checkVisibility()) continue; const d = e.querySelector('.dl') || e, v = e.querySelector('.val'); const rg = document.createRange(); rg.selectNodeContents(d); const lineas = Math.round(rg.getBoundingClientRect().height / 24), lv = v ? Math.round(v.getBoundingClientRect().height / 24) : 1; const a = Math.round(e.getBoundingClientRect().height); const forma = getComputedStyle(e).font + '|' + getComputedStyle(e).padding;
    o.push({ t: e.textContent.trim().slice(0, 24), a, lineas: Math.max(lineas, lv), forma }); } return o; };
const INFO = sel => { const e = document.querySelector(sel); const R = e.getBoundingClientRect(); const items = [];
  const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
  const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s) continue; const p = n.parentElement; if (!p.checkVisibility()) continue; const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); if (q.width < 1.5 || q.height < 2) continue; const cs = getComputedStyle(p); if (cs.position === 'absolute' && parseFloat(cs.width) <= 1) continue;
    items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); }
  return { w: R.width, h: R.height, items }; };

(async () => {
  if (RESUMEN) return resumen();
  if (fs.existsSync(TMP) && FALLA) fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
  await h.servir(); const br = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const sabotear = async pg => { const s = SABOTAJE[FALLA]; if (!s) return; if (s.startsWith('js:')) await pg.addScriptTag({ content: s.slice(3) }); else await pg.addStyleTag({ content: s }); };
  const abrir = async (w, k, resp) => { const [ctx, pg] = await h.nuevo(br, w, ALTO(w), 'v8', { respaldo: resp, reduce: true, vieja: k === 'v8' }); await h.estado(pg, resp ? 'respaldo' : 'base', 'light'); if (resp) await h.activar(pg);
    await h.capa(pg, k === 'v8' ? null : k); if (k !== 'v8' && FALLA) await sabotear(pg); return pg; };
  const abrirTodos = pg => pg.evaluate(() => { document.querySelectorAll('#view .aj-cab').forEach(b => { if (b.getAttribute('aria-expanded') === 'false') b.click(); }); });
  const foto = async (pg, sel, nombre, w) => { // foto de la raíz para el contraste (peor píxel)
    const info = await pg.evaluate(INFO, sel); if (!info.items.length) return;
    const f = `${TMP}/c-${nombre}.png`; await pg.locator(sel).first().screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items })); };
  for (const w of ANCHOS) {
    for (const resp of [false, true]) {
      const estados = ESTADOS.filter(s => (s === 'respaldo') === resp); if (!estados.length) continue;
      // la v8 de hoy: el texto de Ajustes al entrar y con todo abierto, por tema y estado
      const V = {}; { const v8 = await abrir(w, 'v8', resp); for (const th of TEMAS) for (const st of estados) { await h.estado(v8, st, th); await h.entrar(v8); const entrada = await v8.evaluate(TEXTOS, '#view'); await abrirTodos(v8); await v8.waitForTimeout(120); V[th + st] = { entrada, todo: await v8.evaluate(TEXTOS, '#view'), demo: await v8.evaluate(() => S.demo ? t('demo_' + S.demo) : '') }; } await v8.context().close(); }
      for (const prop of PROPS) {
        const pg = await abrir(w, prop, resp);
        for (const th of TEMAS) for (const st of estados) {
          const id0 = `${prop}·${st}·${th}·${w}`, ref = V[th + st]; await h.estado(pg, st, th); await h.entrar(pg); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(120);
          const vistas = prop === 'ajustes-una-vez' ? ['entrada', 'abiertos'] : ES_VAR(prop) ? ['raiz', 'datos', 'ayuda'] : ['raiz', 'app', 'datos', 'ayuda'];
          const textosDespues = [];
          for (const vista of vistas) {
            const id = id0 + '·' + vista; let raiz = '#view';
            if (prop === 'ajustes-una-vez') {
              if (vista === 'entrada') { // fila 22: al entrar, solo «Tus números» abierto; los cuatro grupos con su nombre
                const f22 = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-grupo')].map(g => g.dataset.g + ':' + g.querySelector('.aj-cab').getAttribute('aria-expanded')).join(' '));
                ok('fila-22-entrada', f22 === 'num:true app:false datos:false ayuda:false', id + ' ' + f22);
              } else { await abrirTodos(pg); await pg.waitForTimeout(120); }
            } else if (vista !== 'raiz') {
              raiz = '#sheet';
              await pg.click(`#view .aj-grupo[data-g="${vista}"] .aj-cab`); await pg.waitForTimeout(350);
              const p = await pg.evaluate(() => ({ abierta: sheetOpen(), k: SHCUR ? SHCUR.k : '', full: document.getElementById('sheet').classList.contains('full'), titulos: [document.getElementById('fullT'), document.querySelector('#sheetBody h3')].filter(e => e && e.checkVisibility() && getComputedStyle(e).visibility !== 'hidden' && e.getBoundingClientRect().height > 1).map(e => e.textContent.trim()), atras: !!document.querySelector('#fullBar button') && document.querySelector('#fullBar button').checkVisibility() }));
              const rot = await pg.evaluate(g => t({ app: 'aj_app', datos: 'set_data', ayuda: 'aj_help' }[g]), vista);
              ok('abre-su-pantalla', p.abierta && p.full && p.k === 'settings:' + vista && p.titulos.length === 1 && p.titulos[0] === rot && p.atras, id + ' ' + JSON.stringify(p));
              if (ES_VAR(prop)) { await pg.evaluate(m => { window.__MIO = m; }, MIO); const ua = await pg.evaluate(() => ({ abajo: (window.__MIO ? [...document.querySelectorAll('#sheetBody button[data-action=sheet-back]')] : [...document.querySelectorAll('#sheetBody [data-action=sheet-back], #sheetBody .set-back')]).filter(e => e.checkVisibility()).length, arriba: [...document.querySelectorAll('#fullBar button')].filter(e => e.checkVisibility()).length }));
                ok('un-solo-atras', ua.abajo === (MIO ? 1 : 0) && ua.arriba === 1, // con «mio» vuelve el «Atrás» de abajo, como en «Moneda» y «Datos de ejemplo»
                   id + ' ' + JSON.stringify(ua)); }
              if (!(await pg.evaluate(() => sheetOpen()))) continue; // la pantalla no quedó abierta: ya se anotó la falla; lo demás de esta vista no se puede medir
            }
            // 1 · nada fuera de pantalla, cortado ni salido de su fila
            const r1 = await pg.evaluate(FUERA, raiz); ok('fuera-cortado', !r1.length, id + ' ' + r1.slice(0, 3).join(' | '));
            // 2 · encimado y «todo con su espacio» (8 px; 4 dentro de un mismo control)
            const r2 = await pg.evaluate(pegados, { raiz: raiz === '#view' ? '#view .set-scr' : '#sheet.open', min: 8 });
            const pares = r2.pares.map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`); ok('espacio-8px', !pares.length, id + ' ' + pares.slice(0, 3).join(' | '));
            // 3 · toques de 44 × 44
            const r3 = await pg.evaluate(TOQUES, raiz); ok('toques-44', !r3.length, id + ' ' + r3.slice(0, 4).join(' | '));
            // 4 · contraste (fotos; se mide en --resumen)
            if (raiz === '#view') { const fin = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(ALTO(w), fin) }); await pg.waitForTimeout(60); await foto(pg, '#view .set-scr', id.replace(/·/g, '-'), w); await pg.setViewportSize({ width: w, height: ALTO(w) }); }
            else await foto(pg, '#sheet', id.replace(/·/g, '-'), w);
            // 5 · propios de cada vista
            if (prop === 'ajustes-una-vez') {
              const al = await pg.evaluate(ALTOS); const mal = al.filter(x => x.lineas <= 1 && (x.a < 52 || x.a > 53)), formas = new Set(al.map(x => x.forma));
              ok('filas-mismo-alto', !mal.length && formas.size === 1 && al.length > 0, id + ' ' + mal.map(x => x.t + '=' + x.a).join(' | ') + ' formas:' + formas.size);
              const d = await pg.evaluate(TEXTOS, '#view');
              if (vista === 'entrada') { const p = resta(ref.entrada, d), n = resta(d, ref.entrada); ok('no-se-pierde', !p.length && !n.length, id + ' sale: ' + JSON.stringify(p) + ' entra: ' + JSON.stringify(n)); }
              else textosDespues.push(...d);
            } else {
              if (vista === 'raiz') { const m = await pg.evaluate(() => ({ alto: document.documentElement.scrollHeight, vh: innerHeight, datos: [...document.querySelectorAll('#view .reac-dato')].filter(e => e.checkVisibility()).map(e => e.dataset.k).join(','), grupos: [...document.querySelectorAll('#view .aj-cab.reac-ir')].filter(e => e.checkVisibility()).length }));
                if (!ES_VAR(prop)) ok('seis-datos-y-tres-filas', m.datos === 'sal,ess,fund,hrs,pay,name' && m.grupos === 3, id + ' ' + JSON.stringify(m));
                if (!ES_VAR(prop)) { // hallazgo 16 (Revisión, 18 nov): puntos 1, 2 y 3 del 6v8.40
                  const ro = await pg.evaluate(ROTULO); ok('rotulo-no-es-boton', !ro.error && ro.texto === ro.esperado && ro.botones === 0 && !ro.enBoton, id + ' ' + JSON.stringify(ro));
                  if (EXTRA.includes('parejo')) { const le = await pg.evaluate(LETRA); ok('seis-datos-20-26-500', le.length === 6 && le.every(x => x.f === '20px/26px 500'), id + ' ' + JSON.stringify(le)); }
                  const pa = await pg.evaluate(PAREJAS); ok('pareja-sin-partir', !pa.length, id + ' ' + pa.join(' | ')); }
                else { // variante: seis datos, las tres preferencias a la vista con su dato y del alto de fila (52 o 53), dos puertas del mismo alto
                  const pv = await pg.evaluate(() => { const fila = e => ({ k: e.dataset.k || e.dataset.action, val: (e.querySelector('.val') || { textContent: '' }).textContent.trim(), a: Math.round(e.getBoundingClientRect().height), ve: e.checkVisibility(), lineas: Math.round(e.getBoundingClientRect().height / 26) });
                    return { pref: [...document.querySelectorAll('#view .aj-grupo[data-g="app"] .aj-filas > .door')].map(fila), puertas: [...document.querySelectorAll('#view .aj-cab.reac-ir')].filter(e => e.checkVisibility()).map(e => ({ g: e.closest('.aj-grupo').dataset.g, a: Math.round(e.getBoundingClientRect().height) })), rot: [...document.querySelectorAll('#view .aj-grupo[data-g="app"] .aj-rot, #view .aj-grupo[data-g="app"] .aj-cab')].filter(e => e.checkVisibility()).length }; });
                  const bien = pv.pref.map(x => x.k).join(',') === 'lang,theme,cur-sheet' && pv.pref.every(x => x.ve && x.val && x.a >= 52 && x.a <= 53) && pv.puertas.map(x => x.g).join(',') === 'datos,ayuda' && pv.puertas.every(x => x.a >= 52 && x.a <= 53) && pv.rot === (MIO ? 1 : 0);
                  ok('preferencias-a-la-vista', m.datos === 'sal,ess,fund,hrs,pay,name' && bien, id + ' ' + JSON.stringify(pv) + ' datos:' + m.datos);
                  if (w < 360) { const fo = await pg.evaluate(() => [...document.querySelectorAll('#view .reac-dato:not([data-k="sal"])')].map(e => { const d = e.querySelector('.dl').getBoundingClientRect(), v = e.querySelector('.val').getBoundingClientRect(), r = e.getBoundingClientRect(); return { k: e.dataset.k, debajo: v.top >= d.bottom - 0.5, izq: Math.abs(v.left - d.left) < 0.6, x: Math.round(r.left), w: Math.round(r.width), areas: getComputedStyle(e).gridTemplateAreas }; }));
                    const una = new Set(fo.map(x => [x.debajo, x.izq, x.x, x.w, x.areas].join('|'))); ok('misma-forma-bajo-360', fo.length === 5 && una.size === 1 && fo.every(x => x.debajo && x.izq), id + ' ' + JSON.stringify(fo.map(x => [x.k, x.debajo, x.izq, x.w, x.areas]))); } }
                if (!ES_VAR(prop) && EXTRA.includes('parejo') && w < 360) { // 17 nov: sin número grande, las SEIS casillas con la misma forma bajo 360
                  const fo = await pg.evaluate(() => [...document.querySelectorAll('#view .reac-dato')].map(e => { const d = e.querySelector('.dl').getBoundingClientRect(), v = e.querySelector('.val').getBoundingClientRect(), r = e.getBoundingClientRect(); return { k: e.dataset.k, debajo: v.top >= d.bottom - 0.5, izq: Math.abs(v.left - d.left) < 0.6, x: Math.round(r.left), w: Math.round(r.width) }; }));
                  const una = new Set(fo.map(x => [x.debajo, x.izq, x.x, x.w].join('|'))); ok('misma-forma-bajo-360', fo.length === 6 && una.size === 1 && fo.every(x => x.debajo && x.izq), id + ' ' + JSON.stringify(fo.map(x => [x.k, x.debajo, x.izq, x.x, x.w]))); }
                if (!ES_VAR(prop)) { const dn = await pg.evaluate(DONAR); ok('donar-nunca-cortada', dn.ok, id + ' ' + JSON.stringify(dn)); } // antes «una-pantalla-440x956» (6v8.40), medida desde el 21 nov
                if (ES_VAR(prop) && w === 390) ok('una-pantalla-390x844', m.alto <= m.vh, id + ` alto ${m.alto} > ${m.vh}`);
                textosDespues.push(...await pg.evaluate(TEXTOS, '#view')); }
              else {
                if (vista === 'datos') { const bo = await pg.evaluate(BORRAR); const rojo = c => !!c && c[0] - Math.max(c[1], c[2]) >= 60;
                  ok('borrar-en-rojo', !bo.error && !!bo.regla && bo.color.join() === bo.reglaRgb.join() && rojo(bo.color) && (!bo.otra || bo.otra.join() !== bo.color.join()), id + ' ' + JSON.stringify(bo)); }
                if (vista === 'app') { // al volver de la hoja chica de Tema o de Idioma, «Preferencias» dice lo nuevo; después se deja como estaba
                  const sombra = async () => { await pg.click('#shade', { position: { x: Math.round(w / 2), y: 8 } }); await pg.waitForTimeout(450); };
                  const leer = () => pg.evaluate(() => ({ k: SHCUR ? SHCUR.k : '', tema: ((document.querySelector('#sheet.open .reac-pant .door[data-k="theme"] .val') || {}).textContent || '').trim(), idioma: ((document.querySelector('#sheet.open .reac-pant .door[data-k="lang"] .val') || {}).textContent || '').trim(), titulo: ((document.querySelector('#sheet.open #sheetBody h3') || {}).textContent || '').trim(), th: S.theme, lang: S.lang, aj_app: t('aj_app') }));
                  const elegir = async (fila, sel) => { await pg.click(`#sheet.open .reac-pant .door[data-k="${fila}"]`); await pg.waitForTimeout(450); await pg.click(`#sheet.open ${sel}`); await pg.waitForTimeout(300); await sombra(); return leer(); };
                  const th0 = await pg.evaluate(() => S.theme), th1 = th0 === 'dark' ? 'light' : 'dark';
                  const a = await elegir('theme', `[data-action="theme-set"][data-t="${th1}"]`), aEsp = await pg.evaluate(x => t('th_' + x), th1);
                  ok('vuelve-con-lo-nuevo', a.k === 'settings:app' && a.th === th1 && a.tema === aEsp, id + ' Tema ' + JSON.stringify(a) + ' espera «' + aEsp + '»');
                  const a2 = await elegir('theme', `[data-action="theme-set"][data-t="${th0}"]`), a2Esp = await pg.evaluate(x => t('th_' + x), th0);
                  ok('vuelve-con-lo-nuevo', a2.k === 'settings:app' && a2.tema === a2Esp, id + ' Tema de vuelta ' + JSON.stringify(a2));
                  const l0 = await pg.evaluate(() => S.lang), l1 = l0 === 'en' ? 'es' : 'en', nombre = { es: 'Español', en: 'English' };
                  const b = await elegir('lang', `[data-action="lang"][data-l="${l1}"]`);
                  ok('vuelve-con-lo-nuevo', b.k === 'settings:app' && b.lang === l1 && b.idioma === nombre[l1] && b.titulo === b.aj_app, id + ' Idioma ' + JSON.stringify(b));
                  const b2 = await elegir('lang', `[data-action="lang"][data-l="${l0}"]`);
                  ok('vuelve-con-lo-nuevo', b2.k === 'settings:app' && b2.idioma === nombre[l0] && b2.titulo === b2.aj_app, id + ' Idioma de vuelta ' + JSON.stringify(b2));
                  if (!(await pg.evaluate(() => sheetOpen() && SHCUR && SHCUR.k === 'settings:app'))) { await h.entrar(pg); await pg.waitForTimeout(120); await pg.click('#view .aj-grupo[data-g="app"] .aj-cab'); await pg.waitForTimeout(350); } }
                textosDespues.push(...(await pg.evaluate(TEXTOS, '#sheetBody')).filter((t, i) => !(i === 0 && /^(Preferencias|Tus datos|Ayuda|Preferences|Your data|Help)$/.test(t)))); // el título de la pantalla (ya contado en la fila de la raíz) se comprueba en «abre-su-pantalla»
                await pg.click('#fullBar button'); await pg.waitForTimeout(300);
                const v = await pg.evaluate(() => ({ hoja: sheetOpen(), aj: !!setScr, datos: document.querySelectorAll('#view .reac-dato').length })); ok('atras-vuelve-a-ajustes', !v.hoja && v.aj && v.datos === 6, id + ' ' + JSON.stringify(v));
                if (!v.aj) { await h.entrar(pg); await pg.waitForTimeout(120); } } // si «atrás» sacó de Ajustes (falla ya anotada), se vuelve a entrar para medir lo que sigue
            }
            // 6 · consola sin errores
            ok('consola', !pg._err.length, id + ' ' + pg._err.slice(0, 2).join(' | ')); pg._err.length = 0;
          }
          // no se pierde nada: todo lo de Ajustes (v8 de hoy, los cuatro abiertos) contra todo lo de la propuesta
          const perd = resta(ref.todo, textosDespues), nuevos = resta(textosDespues, ref.todo);
          const esperadoSale = [], esperadoEntra = [];
          for (const p of (MIO && ES_VAR(prop) ? [] : SALEN[prop])) { const c = ref.todo.filter(x => p.t.test(x)); if (c.length !== p.n) esperadoSale.push('LA LISTA DICE ' + p.n + ' Y HAY ' + c.length + ': ' + p.t); c.forEach(x => esperadoSale.push(x)); }
          for (const p of (MIO && ES_VAR(prop) ? [{ t: /^(Atrás|Back)$/, n: 2, porque: 'el «Atrás» de abajo de las dos pantallas («Tus datos» y «Ayuda»), el mismo de «Moneda»' }] : ENTRAN[prop])) { if (p.t === 'DEMO') { if (ref.demo) esperadoEntra.push(ref.demo); } else { const c = textosDespues.filter(x => p.t.test(x)), antes = ref.todo.filter(x => p.t.test(x)).length; for (let i = 0; i < p.n; i++) esperadoEntra.push(c[0] || String(p.t)); } }
          const a = resta(perd, esperadoSale), b = resta(esperadoSale, perd), c = resta(nuevos, esperadoEntra), d = resta(esperadoEntra, nuevos);
          ok('no-se-pierde', !a.length && !b.length && !c.length && !d.length, id0 + ' sale sin permiso: ' + JSON.stringify(a) + ' · la lista dice que sale y no salió: ' + JSON.stringify(b) + ' · entra sin permiso: ' + JSON.stringify(c) + ' · la lista dice que entra y no entró: ' + JSON.stringify(d));
        }
        await pg.context().close();
      }
    }
    if ((w === 440 || w === 390) && !PROPS.some(ES_VAR)) { // 6v8.52 g: lo mismo con el área segura del iPhone simulada (62 arriba, 34 abajo)
      const [ctx, pg] = await h.nuevo(br, w, ALTO(w), 'v8', { reduce: true, area: true }); await h.estado(pg, 'base', 'light'); await h.capa(pg, PROPS[0]); if (FALLA) await sabotear(pg);
      for (const th of TEMAS) for (const st of ESTADOS.filter(s => s !== 'respaldo')) { await h.estado(pg, st, th); await h.entrar(pg); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(120);
        const dn = await pg.evaluate(DONAR); ok('donar-nunca-cortada-con-area', dn.ok && dn.area === 34, `${st}·${th}·${w}·área ` + JSON.stringify(dn)); }
      ok('consola', !pg._err.length, `área ${w}: ` + pg._err.slice(0, 2).join(' | '));
      await ctx.close(); }
    process.stderr.write(`ancho ${w} listo\n`);
    fs.writeFileSync(path.join(TANDAS, `medir-${w}.json`), JSON.stringify({ cuenta, fallas }));
  }
  await br.close(); h.cerrar();
  if (ANCHOS.length === 1 && !FALLA) { console.log(`tanda ${ANCHOS[0]}: ${fallas.length} fallas`); fallas.slice(0, 12).forEach(x => console.log('  ' + x.slice(0, 420))); process.exit(fallas.length ? 1 : 0); } // constructor, 17 nov: una tanda sola también sale con 1 si falla
  return resumen(true);
})();
function resumen(enLinea) {
  if (!enLinea) { const fs0 = (process.env.RES_ANCHOS ? process.env.RES_ANCHOS.split(',').map(Number) : TODOS).map(w => path.join(TANDAS, `medir-${w}.json`)); // RES_ANCHOS=440,390,320: resumen de una corrida corta (17 nov) const no = fs0.filter(f => !fs.existsSync(f)); if (no.length) { console.log('faltan tandas: ' + no.join(', ')); process.exit(1); }
    for (const f of fs0) { const d = JSON.parse(fs.readFileSync(f, 'utf8')); for (const [k, v] of Object.entries(d.cuenta)) { cuenta[k] = cuenta[k] || { si: 0, total: 0 }; cuenta[k].si += v.si; cuenta[k].total += v.total; } fallas.push(...d.fallas); } }
  execFileSync('python3', [path.join(__dirname, 'contraste-aj.py'), TMP], { encoding: 'utf8', maxBuffer: 1 << 28 });
  const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8')); let peor = null;
  for (const [k, v] of Object.entries(C.texto)) { ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.slice(0, 3).map(m => `«${m.t}» ${m.ratio} (${m.texto} sobre ${m.fondo})`).join('; ')); if (v.peor && (!peor || v.peor.ratio / v.peor.minimo < peor.ratio / peor.minimo)) peor = { ...v.peor, caso: k }; }
  console.log('== resultado' + (FALLA ? ' (sabotaje: ' + FALLA + ')' : ''));
  let si = 0, tot = 0; for (const [k, v] of Object.entries(cuenta)) { console.log(`${k.padEnd(26)} ${v.si} de ${v.total}`); si += v.si; tot += v.total; }
  console.log(`${'TOTAL'.padEnd(26)} ${si} de ${tot}`); if (peor) console.log('contraste, el peor texto: ' + JSON.stringify(peor));
  const porRegla = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (porRegla[r] = porRegla[r] || []).push(f); });
  for (const [r, l] of Object.entries(porRegla)) { console.log(`\n-- ${r}: ${l.length} fallas; las primeras:`); l.slice(0, 5).forEach(x => console.log('  ' + x.slice(0, 420))); }
  fs.writeFileSync(path.join(BASE, 'medir' + SUF + '.json'), JSON.stringify({ cuenta, fallas, total: [si, tot], peorContraste: peor }, null, 1));
  process.exit(fallas.length ? 1 : 0);
}
