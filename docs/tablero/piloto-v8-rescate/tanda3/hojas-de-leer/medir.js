// Hojas de leer · PRUEBA. Sale con código 1 si algo falla. Cada hoja (comun.js HOJAS), cada estado de datos, 9 anchos, día y noche,
// arriba y deslizada hasta abajo. Cada estado se pone igual en la 7.114 («antes») y en Vidrio + leer.css («después») y se comparan.
// Qué prueba (en el «después»):
//   1. nada fuera de pantalla, cortado ni encimado (revisar5.js), arriba y abajo; 0 errores de consola; una sola hoja abierta (SH vacío)
//   2. zonas de toque de 44 × 44 o más en lo que se toca
//   3. título en una línea, 22/600 desde 390 y 17/600 más angosto
//   4. un solo botón albaricoque o ninguno
//   5. el dato que manda es el texto más grande de la hoja (hojas sin dato: lista o barra, manda el título); un solo texto de ese tamaño
//   6. letra del sistema: tamaños 68 28 22 20 17 15 13 12 y pesos 400 500 600 700
//   7. margen de hoja 24 (20 bajo 360)
//   8. cifras de las filas: números tabulares y a la derecha de su fila
//   9. contraste del texto en el peor píxel (contraste8.py, 4,5:1; 3:1 si es grande); lo que no es texto 3:1 (bordes de botón y de la fila elegida, relleno de las barras contra su riel)
//  11. todo con su espacio: (a) espacio-lib.js común (cosas con fondo, cuatro bordes, dibujo o campo contra la tinta de cada renglón);
//      (b) además, la de esta carpeta (`espacio`), que cubre lo que espacio-lib dice que no mide: rayas de un solo borde entre filas y el relleno
//      entre un texto y el borde de su propia caja. Las dos con 8 px: 8 px o más entre cada cosa con fondo, borde o dibujo y un texto (su tinta) u otra cosa (Wil, 13 nov)
//  10. «no se pierde nada» (textos-lib.js), lista de permitidos vacía; el dibujo que la 7.114 traía se cuenta aparte («dibujo que Wil aprobó quitar», fila 14)
// Uso: HC_PUERTO=8129 bash ./con-servidor-p.sh node tanda3/hojas-de-leer/medir.js
//   VER=leer|base · FALLA=1 carga falla.css · CAPTURAS=1 guarda capturas de antes y después · SOLO=<texto> · ANCHOS=320,390 · TEMAS=dia · N=2 · SUFIJO=<nombre>
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const C = require('./comun'); const T = require(C.D + '/textos-lib'); const { pegados } = require(C.D + '/espacio-lib'); /* la comprobación común de «todo con su espacio» (no se cambia) */ const revisar = require(C.D + '/revisar5.js');
const PERMITIDO_ESPACIO = [ // expresiones sobre «a | b», cada una con su razón (también en MEDIDAS)
  /^i \| i$/,                 // los dos pedazos de la barra de proporción de «Pagaste en total» (.mx-split): un solo dibujo; su raya de 2 px viene de la 7.114
];
// solo con la hoja deslizada: la barra de arriba de una pantalla completa (con «‹ Atrás») es opaca y se queda pegada; lo de abajo pasa por debajo
// a propósito (revisar5.js tampoco lo cuenta). Arriba, sin deslizar, NO se permite.
const PERMITIDO_BAJADA = [/div#fullBar\.full-bar /, /«‹ Atrás»/];
const VER = process.env.VER || 'leer', FALLA = !!process.env.FALLA, CAPTURAS = !!process.env.CAPTURAS, SOLO = process.env.SOLO || '';
const ANCHOS = C.ANCHOS.filter(([w]) => !process.env.ANCHOS || process.env.ANCHOS.split(',').includes(String(w)));
const TEMAS = ['light', 'dark'].filter(t => !process.env.TEMAS || process.env.TEMAS.split(',').includes(C.tn(t)));
const PERMITIDO = []; // vacía
const nombre = VER + (FALLA ? '-falla' : '') + (process.env.SUFIJO ? '-' + process.env.SUFIJO : '');
let TMP, CAP; /* se crean al empezar principal(): así un require no borra nada */ const DAT = path.join(C.B, 'datos'); fs.mkdirSync(DAT, { recursive: true });
// el dato que manda de cada hoja (selector; null = hoja de lista o de barra: manda el título)
const DATO = { deuda: VER === 'deuda2' ? '#dvRows .runway:first-child strong' : '.mx-hero .big', mes: '#mpHero .big', hasta: '#mpHero .big', historial: '#paysHero .big', intereses: '.mx-hero .big', cuotas: '#cuoMes .num', dia: '.mx-day', ahorro: '.cajitas>.cajita:last-child .num', quincena: null, camino: null, gastos: null };
const geo = (datoSel) => { const S0 = document.querySelector('#sheet.open'); const B0 = S0.querySelector('#sheetBody'); const W = innerWidth;
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('details:not([open]) > :not(summary)'); };
  const caja = el => { const r = el.getBoundingClientRect(); return { id: el.dataset.action || el.id || (typeof el.className === 'string' ? el.className.split(' ')[0] : '') || el.tagName.toLowerCase(), w: +r.width.toFixed(1), h: +r.height.toFixed(1) }; };
  const toques = [...S0.querySelectorAll('button,summary,a[href],[role=button],[data-action]')].filter(vis).filter(e => !e.parentElement.closest('button,[data-action]')).map(caja);
  const rgb = s => (s.match(/[\d.]+/g) || []).map(Number);
  const apri = [...S0.querySelectorAll('button,.btn')].filter(vis).filter(e => { const c = rgb(getComputedStyle(e).backgroundColor); return c[0] === 241 && c[1] === 179 && c[2] === 140 && (c[3] === undefined || c[3] > .5); }).map(e => e.innerText.trim());
  const h = B0.querySelector(':scope>h3') || B0.querySelector('h3'); const lin = e => { const rg = document.createRange(); rg.selectNodeContents(e); return new Set([...rg.getClientRects()].filter(x => x.width > 1).map(x => Math.round(x.top))).size; };
  const textos = [...S0.querySelectorAll('*')].filter(vis).filter(el => !el.closest('.full-bar') && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
  const letra = textos.map(el => { const s = getComputedStyle(el); return { t: el.textContent.trim().replace(/\s+/g, ' ').slice(0, 30), fs: parseFloat(s.fontSize), fw: s.fontWeight }; });
  const SIS = [68, 28, 22, 20, 17, 15, 13, 12], PES = ['400', '500', '600', '700'];
  const fueraSistema = letra.filter(x => !SIS.includes(Math.round(x.fs * 100) / 100) || !PES.includes(x.fw)).map(x => `${x.fs}/${x.fw} «${x.t}»`);
  const letraT = letra.filter(x => /[\p{L}\p{N}₡]/u.test(x.t)); // «›» y «·» son signos, no texto que compita
  const max = Math.max(...letraT.map(x => x.fs)); const deMax = letraT.filter(x => x.fs === max).map(x => x.t);
  const dEl = datoSel ? S0.querySelector(datoSel) : null; const dato = dEl && vis(dEl) ? { t: dEl.textContent.trim().slice(0, 30), fs: parseFloat(getComputedStyle(dEl).fontSize) } : null;
  // margen: el cuerpo de la hoja contra el borde de la pantalla
  const bb = B0.getBoundingClientRect(); const margen = [+bb.left.toFixed(1), +(W - bb.right).toFixed(1)];
  // cifras de filas: el texto es solo una cifra, no está en el dato ni dentro de una frase
  const fila = el => el.closest('.runway,.mp-row,.row-btn,.dh-row,[data-action=dhist],[data-action=yearly-view],.mx-run,.pf-qbox>div,li') || el.parentElement;
  const cifras = textos.filter(el => /^[+−-]?₡[\d,.]+$/.test([...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim()) && !el.closest('.mx-hero,.cajita:last-child,#cuoMes,p,h3') && el !== dEl).map(el => { const r = el.getBoundingClientRect(), f = fila(el).getBoundingClientRect(), s = getComputedStyle(el);
    // a la derecha: el borde derecho de la cifra a ≤ 44 px del de su fila (deja lugar a la «›», que tiene zona de 44)
    return { t: el.textContent.trim().slice(0, 16), tab: s.fontVariantNumeric.includes('tabular-nums'), der: +(f.right - r.right).toFixed(1), ok: s.fontVariantNumeric.includes('tabular-nums') && f.right - r.right <= 44 && r.left > f.left + f.width * 0.35 }; });
  // lo que no es texto (colores declarados, mezclados sobre el color sólido de la hoja): bordes de botones suaves y de la fila elegida; relleno de barras contra su riel
  const solido = rgb(getComputedStyle(document.documentElement).getPropertyValue('--vd-sheet-solid') || '') ;
  const fondo = solido.length >= 3 ? solido.slice(0, 3) : rgb(getComputedStyle(S0).backgroundColor).slice(0, 3);
  const mez = (c, b) => { const a = c[3] === undefined ? 1 : c[3]; return [0, 1, 2].map(i => c[i] * a + b[i] * (1 - a)); };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return +((Math.max(x, y) + .05) / (Math.min(x, y) + .05)).toFixed(2); };
  const noTexto = [];
  for (const e of [...S0.querySelectorAll('.btn:not(.apricot),.mp-row.sel')].filter(vis)) { const s = getComputedStyle(e); if (parseFloat(s.borderLeftWidth) < 1) { noTexto.push({ que: 'borde ' + (e.innerText || '').trim().slice(0, 20), ratio: 0, nota: 'sin borde' }); continue; } const bg = mez(rgb(s.backgroundColor), fondo); noTexto.push({ que: 'borde ' + (e.innerText || '').trim().slice(0, 20), ratio: Math.min(cr(mez(rgb(s.borderLeftColor), fondo), fondo), cr(mez(rgb(s.borderLeftColor), bg), bg)) }); }
  for (const i of [...S0.querySelectorAll('.bar i,.bg-b i')].filter(vis)) { const tr = i.parentElement; const t0 = mez(rgb(getComputedStyle(tr).backgroundColor), fondo); const fi = rgb(getComputedStyle(i).backgroundColor); if (fi.length < 3) continue; noTexto.push({ que: 'barra ' + (tr.className || ''), ratio: cr(mez(fi, t0), t0) }); }
  // regla 4 (tanda 3b): cajas = lo que tiene fondo, ocupa la mitad del ancho o más y 40 px de alto o más, y no es botón ni fila elegida
  const bw = B0.getBoundingClientRect().width; const cajas = [...S0.querySelectorAll('#sheetBody *')].filter(vis).filter(e => { const r = e.getBoundingClientRect(); const c = rgb(getComputedStyle(e).backgroundColor); return c.length >= 3 && (c[3] === undefined || c[3] > .02) && r.width >= bw * .5 && r.height >= 40 && !e.matches('button,.btn,.mp-row'); }).map(e => (e.id || e.className || e.tagName) + ' «' + e.textContent.trim().slice(0, 20) + '»');
  // «Por quincena»: peso de las filas «Queda» y espacio entre los dos grupos
  const q1 = S0.querySelector('#pfQB1'), q2 = S0.querySelector('#pfQB2'); const quin = q1 && q2 ? { queda: [...S0.querySelectorAll('.pf-qbox .runway:last-child span, .pf-qbox .runway:last-child strong')].map(e => getComputedStyle(e).fontWeight + '/' + getComputedStyle(e).fontSize), gap: +(q2.getBoundingClientRect().top - q1.getBoundingClientRect().bottom).toFixed(1) } : null;
  const alto = B0.scrollHeight;
  const SH0 = typeof SH !== 'undefined' ? SH.length : -1;
  return { pantalla: [W, innerHeight], full: S0.classList.contains('full'), titulo: h ? { texto: h.textContent.trim(), letra: getComputedStyle(h).fontSize + '/' + getComputedStyle(h).fontWeight, lineas: lin(h), fs: parseFloat(getComputedStyle(h).fontSize) } : null,
    toques, apri, fueraSistema, max, deMax, dato, margen, cifras, noTexto, cajas, quin, alto, hojasDebajo: SH0, desliza: S0.scrollHeight > S0.clientHeight + 2 };
};
// «Todo con su espacio» (Wil, 13 nov; LEEME-AGENTES): ninguna cosa con fondo, borde o dibujo queda a menos de 8 px de un texto o de otra cosa
// distinta, arriba, abajo ni a los lados. La TINTA del texto: línea base con las medidas de la fuente (canvas) y lo que sube y baja cada texto.
// Cosa = elemento visible con fondo no transparente, borde visible, <img> o <svg> (no la hoja, ni la barra de arriba que se pega al deslizar).
// Texto dentro de una cosa: de su tinta al borde de la cosa (solo los lados con fondo o borde). Cosa contra cosa: solo si ninguna contiene a la otra.
// Las piezas de un mismo dibujo (la barra de dos colores, sus pedazos) cuentan como una sola cosa (su contenedor). Una cosa con solo borde se mide por sus rayas.
const espacio = (MIN) => { const S0 = document.querySelector('#sheet.open'); const fb = S0.querySelector('.full-bar');
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('details:not([open]) > :not(summary)'); };
  const rgb = s => (s.match(/[\d.]+/g) || []).map(Number); const op = c => c.length >= 3 && (c[3] === undefined || c[3] > .02);
  const nom = el => (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\s+/).join('.') : '') || el.tagName.toLowerCase();
  const pieza = el => el.closest('.bg-b,.bar,.mx-split'); // un dibujo hecho de pedazos (barra de dos colores): cuenta su contenedor
  // cada cosa se mide por lo que se pinta: con fondo o dibujo, su caja; con solo borde, cada línea de borde (una fila con raya arriba es una raya, no una caja)
  const cosas = []; for (const el of S0.querySelectorAll('*')) { if (el === S0 || (fb && fb.contains(el)) || !vis(el) || (el.closest('svg') && el.tagName.toLowerCase() !== 'svg')) continue; const p = pieza(el); if (p && p !== el) continue; const s = getComputedStyle(el); const R = el.getBoundingClientRect();
    const bg = op(rgb(s.backgroundColor)) || /url|gradient/.test(s.backgroundImage) || ['IMG', 'svg'].includes(el.tagName) || el === p; const lados = {}, partes = [];
    for (const L of ['Top', 'Right', 'Bottom', 'Left']) { const bw = parseFloat(s['border' + L + 'Width']); lados[L] = bg || (bw >= .5 && s['border' + L + 'Style'] !== 'none' && op(rgb(s['border' + L + 'Color'])));
      if (!bg && lados[L]) partes.push(L === 'Top' ? { top: R.top, bottom: R.top + bw, left: R.left, right: R.right } : L === 'Bottom' ? { top: R.bottom - bw, bottom: R.bottom, left: R.left, right: R.right } : L === 'Left' ? { top: R.top, bottom: R.bottom, left: R.left, right: R.left + bw } : { top: R.top, bottom: R.bottom, left: R.right - bw, right: R.right }); }
    if (bg) partes.push({ top: R.top, bottom: R.bottom, left: R.left, right: R.right }); if (!partes.length) continue; cosas.push({ el, r: R, lados, partes }); }
  const cv = document.createElement('canvas').getContext('2d'); const tintas = [];
  const tw = document.createTreeWalker(S0, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { const t = n.textContent; if (!t.trim()) continue; const p = n.parentElement; if (!p || (fb && fb.contains(p)) || !vis(p) || p.closest('svg')) continue;
    const s = getComputedStyle(p); cv.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) { if (r.width < 1 || r.height < 1) continue; const tm = cv.measureText(t.trim()); const base = r.top + (r.height - (tm.fontBoundingBoxAscent + tm.fontBoundingBoxDescent)) / 2 + tm.fontBoundingBoxAscent;
      tintas.push({ p, t: t.trim().slice(0, 24), top: base - tm.actualBoundingBoxAscent, bottom: base + tm.actualBoundingBoxDescent, left: r.left, right: r.right }); } }
  const mal = []; const hueco = (a, b) => ({ x: Math.max(a.left - b.right, b.left - a.right), y: Math.max(a.top - b.bottom, b.top - a.bottom) });
  const chequear = (a, b, que) => { const h = hueco(a, b); if (h.x < -.5 && h.y < -.5) mal.push(que + ' encima'); else if (h.x < 0 && h.y < MIN - .5) mal.push(`${que} a ${h.y.toFixed(1)} px (arriba/abajo)`); else if (h.y < 0 && h.x < MIN - .5) mal.push(`${que} a ${h.x.toFixed(1)} px (al lado)`); };
  for (const c of cosas) { const R = c.r;
    for (const k of tintas) { if (c.el.contains(k.p)) { const d = { Top: k.top - R.top, Bottom: R.bottom - k.bottom, Left: k.left - R.left, Right: R.right - k.right }; for (const L in d) if (c.lados[L] && d[L] < MIN - .5 && d[L] > -50) mal.push(`«${k.t}» a ${d[L].toFixed(1)} px del borde ${L.toLowerCase()} de ${nom(c.el)}`); continue; }
      for (const q of c.partes) chequear(k, q, `«${k.t}» / ${nom(c.el)}`); }
    for (const o of cosas) { if (cosas.indexOf(o) <= cosas.indexOf(c) || c.el.contains(o.el) || o.el.contains(c.el)) continue; for (const a of c.partes) for (const b of o.partes) chequear(a, b, `${nom(c.el)} / ${nom(o.el)}`); } }
  return [...new Set(mal)]; };
// para contraste8.py: cada pedazo de texto visible con su color, dentro de lo que se ve de la hoja (como tanda1/hojas-con-campos)
const items = () => { const S0 = document.querySelector('#sheet.open'); const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number); const r0 = S0.getBoundingClientRect(); const top = Math.max(0, r0.top), bot = Math.min(innerHeight, r0.bottom);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]'); };
  const fb = S0.querySelector('.full-bar'); const fbB = fb ? fb.getBoundingClientRect().bottom : -1;
  for (const el of S0.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el); const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.top >= top - 1 && r.bottom <= bot + 1 && (!fb || fb.contains(el) || r.top >= fbB)).forEach(r => out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height })); }); }
  return out; };
async function fotoContraste(pg, k) { const it = await pg.evaluate(items); const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' });
  await pg.waitForTimeout(150); const f = path.join(TMP, `c-${k}.png`); await pg.screenshot({ path: f }); fs.writeFileSync(f + '.json', JSON.stringify({ w: await pg.evaluate(() => innerWidth), items: it })); await st.evaluate(n => n.remove()); await pg.waitForTimeout(80); }
// una página por (versión, ancho, tema, grupo de datos); dentro, cada hoja de ese grupo
async function correr(br, v, w, th, g, cb) {
  const [ctx, pg] = await C.nuevo(br, w, th, g); await C.maqueta(pg, v);
  try { for (const [h, H] of Object.entries(C.HOJAS)) { if (!H.grupos.includes(g)) continue; const k = `${h}-${g}-${w}-${C.tn(th)}`; if (SOLO && !SOLO.split('|').some(x => k.includes(x))) continue;
      let ok = false, fallo = null; try { ok = await C.abrirHoja(pg, h); } catch (e) { fallo = String(e).slice(0, 160); }
      await cb(pg, { h, k, ok, fallo }); } } finally { await ctx.close(); }
}
async function pool(tr, n) { let i = 0; const uno = async () => { while (i < tr.length) await tr[i++](); }; await Promise.all(Array.from({ length: n }, uno)); }
async function principal() {
  TMP = path.join(process.env.HC_SCRATCH, 'leer-tmp', 'medir-' + nombre); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true }); CAP = path.join(process.env.HC_SCRATCH, 'leer-tmp', 'capturas');
  const br = await chromium.launch(); const fallas = [], res = {}, dibujos = []; const t0 = Date.now(); const falla = (k, m) => fallas.push(`${k}: ${m}`);
  const grupos = [...new Set(Object.values(C.HOJAS).flatMap(H => H.grupos))]; const trabajos = [];
  for (const [w] of ANCHOS) for (const th of TEMAS) for (const g of grupos) trabajos.push(async () => {
    const antes = {}, despues = {};
    await correr(br, 'app', w, th, g, async (pg, c) => { if (!c.ok) { antes[c.k] = { fallo: c.fallo || 'no abrió' }; return; } antes[c.k] = { textos: await T.visibles(pg, '#sheet.open') };
      if (CAPTURAS) { const d = path.join(CAP, c.h); fs.mkdirSync(d, { recursive: true }); await pg.screenshot({ path: path.join(d, `antes-${c.k}.png`) }); if (await C.bajar(pg)) { await pg.waitForTimeout(400); await pg.screenshot({ path: path.join(d, `antes-${c.k}-bajada.png`) }); } } });
    await correr(br, VER, w, th, g, async (pg, c) => { if (!c.ok) { despues[c.k] = { fallo: c.fallo || 'no abrió', errores: [] }; return; }
      const m = await pg.evaluate(geo, DATO[c.h]); m.espacio = await pg.evaluate(espacio, 8); m.pegados = (await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 })).pares; m.revision = await pg.evaluate(revisar); m.textos = await T.visibles(pg, '#sheet.open'); await fotoContraste(pg, c.k);
      if (CAPTURAS) { const d = path.join(CAP, c.h); fs.mkdirSync(d, { recursive: true }); await pg.screenshot({ path: path.join(d, `despues-${c.k}.png`) }); }
      if (await C.bajar(pg)) { await pg.waitForTimeout(400); m.revisionBajada = await pg.evaluate(revisar); m.espacioBajada = await pg.evaluate(espacio, 8); m.pegadosBajada = (await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 })).pares; m.geoBajada = await pg.evaluate(geo, DATO[c.h]); await fotoContraste(pg, c.k + '-bajada'); if (CAPTURAS) await pg.screenshot({ path: path.join(CAP, c.h, `despues-${c.k}-bajada.png`) }); }
      m.errores = pg._err.splice(0); despues[c.k] = m; });
    for (const [k, m] of Object.entries(despues)) { const a = antes[k] || {}; const w0 = +k.split('-').slice(-2)[0];
      if (m.fallo) { falla(k, 'la hoja no abrió: ' + m.fallo); continue; }
      [m.revision, m.revisionBajada].forEach((x, i) => { if (x && x.fuera.length + x.cortado.length + x.encima.length) falla(k + (i ? ' bajada' : ''), 'revisión ' + JSON.stringify({ fuera: x.fuera, cortado: x.cortado, encima: x.encima })); });
      { const e = [...new Set([...(m.espacio || []), ...(m.espacioBajada || [])])]; if (e.length) falla(k, 'sin su espacio (< 8 px) ' + JSON.stringify(e.slice(0, 10)) + (e.length > 10 ? ' y ' + (e.length - 10) + ' más' : '')); }
      { const pp = [...(m.pegados || []).filter(p => !PERMITIDO_ESPACIO.some(re => re.test(p.a + ' | ' + p.b))), ...(m.pegadosBajada || []).filter(p => !PERMITIDO_ESPACIO.concat(PERMITIDO_BAJADA).some(re => re.test(p.a + ' | ' + p.b)))]; if (pp.length) falla(k, 'espacio-lib: ' + JSON.stringify([...new Set(pp.map(p => `${p.a} | ${p.b} ${p.px} px ${p.eje} ${p.clase}`))].slice(0, 8))); }
      if (VER === 'deuda2' && /^(deuda|quincena)-/.test(k)) { const lim = k.startsWith('deuda') ? 1 : 0; if (m.cajas.length > lim) falla(k, `regla 4: ${m.cajas.length} cajas (máx ${lim}) ${JSON.stringify(m.cajas)}`);
        if (m.quin) { if (m.quin.queda.some(x => !x.startsWith('700/17'))) falla(k, '«Queda» no va en 17/700 ' + JSON.stringify(m.quin.queda)); if (Math.abs(m.quin.gap - 24) > .6) falla(k, `entre las dos quincenas ${m.quin.gap} px (debe 24)`); } }
      if (m.errores.length) falla(k, 'errores de consola ' + m.errores.join(' | ').slice(0, 300));
      if (m.hojasDebajo !== 0) falla(k, 'hay hojas debajo (SH) ' + m.hojasDebajo);
      for (const G of [m, m.geoBajada].filter(Boolean)) { const chicos = G.toques.filter(t => t.w < 43.5 || t.h < 43.5); if (chicos.length) falla(k, 'zonas de toque chicas ' + JSON.stringify([...new Set(chicos.map(t => `${t.id} ${t.w}×${t.h}`))])); }
      if (!m.titulo || m.titulo.lineas !== 1) falla(k, 'título en ' + (m.titulo && m.titulo.lineas) + ' líneas');
      if (m.titulo && m.titulo.letra !== (w0 >= 390 ? '22px/600' : '17px/600')) falla(k, 'título en ' + m.titulo.letra);
      if (m.apri.length > 1) falla(k, `botones albaricoque: ${m.apri.length}`);
      if (m.dato) { if (!(m.dato.fs === m.max && m.deMax.length === 1)) falla(k, `el dato «${m.dato.t}» (${m.dato.fs}) no es el único más grande (máx ${m.max}: ${JSON.stringify(m.deMax)})`); }
      else if (!m.titulo || m.max > m.titulo.fs) falla(k, `sin dato: el título no es lo más grande (máx ${m.max}: ${JSON.stringify(m.deMax)})`);
      const fsis = [...new Set([...(m.fueraSistema || []), ...((m.geoBajada || {}).fueraSistema || [])])]; if (fsis.length) falla(k, 'letra fuera del sistema ' + JSON.stringify(fsis.slice(0, 8)));
      const mg = w0 < 360 ? 20 : 24; if (Math.abs(m.margen[0] - mg) > .6 || Math.abs(m.margen[1] - mg) > .6) falla(k, `margen ${m.margen.join('/')} (debe ${mg})`);
      const cmal = [...m.cifras, ...((m.geoBajada || {}).cifras || [])].filter(x => !x.ok); if (cmal.length) falla(k, 'cifras de fila sin tabular o no a la derecha ' + JSON.stringify([...new Set(cmal.map(x => `${x.t} tab:${x.tab} der:${x.der}`))].slice(0, 6)));
      const nt = [...m.noTexto, ...((m.geoBajada || {}).noTexto || [])].filter(x => x.ratio < 3); if (nt.length) falla(k, 'no-texto bajo 3:1 ' + JSON.stringify([...new Set(nt.map(x => `${x.que} ${x.ratio}`))]));
      if (a.textos) { const d = T.comparar(a.textos, m.textos, PERMITIDO); const dib = d.faltan.filter(x => x.startsWith('dibujo:')); if (dib.length) dibujos.push(k + ' ' + dib.join(', ')); const fl = d.faltan.filter(x => !x.startsWith('dibujo:'));
        m.comparacion = d; if (fl.length || d.sobran.length) falla(k, 'NO IGUAL A LA 7.114: faltan ' + JSON.stringify(fl) + ' sobran ' + JSON.stringify(d.sobran)); } else falla(k, 'sin la 7.114 para comparar ' + (a.fallo || ''));
      delete m.textos; res[k] = m; }
    console.log(`${w} ${C.tn(th)} ${g}: ${Object.keys(despues).length} hojas · ${fallas.length} fallas hasta ahora · ${Math.round((Date.now() - t0) / 1000)} s`);
  });
  await pool(trabajos, +(process.env.N || 2)); await br.close();
  execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { stdio: ['ignore', 'ignore', 'inherit'] }); const c8 = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8'));
  let peor = null; for (const [k, v] of Object.entries(c8.texto)) { if (v.peor && (!peor || v.peor.ratio / v.peor.minimo < peor.ratio / peor.minimo)) peor = Object.assign({ k }, v.peor); if (v.noPasan.length) falla('contraste ' + k, v.noPasan.map(x => `«${x.t}» ${x.ratio} (${x.texto}/${x.fondo})`).join('; ')); }
  let peorNT = null; for (const [k, m] of Object.entries(res)) for (const x of [...m.noTexto, ...((m.geoBajada || {}).noTexto || [])]) if (!peorNT || x.ratio < peorNT.ratio) peorNT = Object.assign({ k }, x);
  const casos = Object.keys(res).length, conFalla = new Set(fallas.map(f => f.split(':')[0].replace(/^contraste /, '').replace(/-bajada$/, '').replace(/ bajada$/, ''))).size;
  fs.writeFileSync(path.join(DAT, `medir-${nombre}.json`), JSON.stringify({ casos, conFalla, fallas, dibujos, peorTexto: peor, peorNoTexto: peorNT, contrasteTexto: c8.texto, res }, null, 1));
  console.log(`\npeor texto: ${JSON.stringify(peor)}\npeor no-texto: ${JSON.stringify(peorNT)}\ndibujo que Wil aprobó quitar: ${dibujos.length} casos`);
  if (fallas.length) { console.log(`\nFALLA (${nombre}): ${fallas.length} fallas en ${conFalla} de ${casos} casos\n` + fallas.slice(0, 150).join('\n')); process.exitCode = 1; } else console.log(`\nPASA (${nombre}): ${casos} de ${casos} casos`);
}
if (require.main === module) principal().catch(e => { console.error(e); process.exit(1); });
module.exports = { principal };
