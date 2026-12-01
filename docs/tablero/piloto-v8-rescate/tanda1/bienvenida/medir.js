// Bienvenida v8 · PRUEBA. Sale con código 1 si algo falla, en los 9 anchos (alto del teléfono real de cada ancho), de día y de noche,
// en cada estado del recorrido (comun.js: normal, enfocado, vacío tocado, monto con error, montos largos ₡1,116,220,000, nombre de
// 30 letras, día mal, aviso de pago, horas sin elegir, «Otro número» mal, elegida; y la bienvenida sin el enlace del respaldo):
//   1. no se pierde nada: textos-lib.js, la 7.114 contra la maqueta en el mismo estado (lista de permitidos: vacía);
//   2. nada fuera de la pantalla ni scroll de lado; nada cortado (texto o campo cuyo contenido no cabe); nada encimado;
//   3. zonas de toque de 44 × 44 o más (todo lo que se toca, también la barra de arriba);
//   4. contraste con contraste8.py: el peor píxel de cada texto (4,5:1; 3:1 si es grande) y, para lo que no es texto,
//      el borde de cada campo, el aro de cada opción y el punto de la elegida contra lo que los rodea (3:1);
//   5. 0 errores de consola; y como máximo 3 capas con desenfoque a la vez.
//   6. (ronda 3) en la bienvenida, ningún renglón tapado en parte por «Empezar» pegado, su halo o su desvanecido («enParte»).
//   7. (ronda 4) en la bienvenida, ningún rectángulo ni escalón de color alrededor de las piezas de la escena («escalón»).
//   Medir 0 estados es falla (código 1).
// Además anota (no cuenta para la salida): si el botón albaricoque se ve sin bajar, el contraste del albaricoque contra lo que
// tiene detrás, y la primera pantalla a 375 × 667 con detalle (escena, «Empezar», texto).
// Uso: cd /mnt/project-files/diseno/v8-piloto/ && HC_PUERTO=8121 bash ./con-servidor-p.sh node tanda1/bienvenida/medir.js
//   FALLA=1 … → carga también falla.css en la maqueta (para ver fallar cada prueba). SOLO=390 mide un ancho; SOLO=320,440 mide varios. CAMINO=casa-sobre-crema mide la otra bienvenida.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execSync } = require('child_process');
const C = require('./comun'); const T = require(path.join(C.D, 'textos-lib'));
const FALLA = !!process.env.FALLA, SOLO = process.env.SOLO, CAMINO = process.env.CAMINO || '';
const PERMITIDO = []; // renglones que sí pueden faltar o sobrar; cada uno con su porqué en MEDIDAS-bienvenida.md. Empieza vacía.
const TMP = path.join(C.B, 'datos', FALLA ? 'tmp-contraste-falla' : CAMINO ? 'tmp-contraste-' + CAMINO : 'tmp-contraste');
fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const EXTRA = FALLA ? [path.join(C.B, 'falla.css')] : [];

// 2 · fuera, cortado, encimado (como revisar5.js, sobre toda la pantalla: la barra de arriba y el paso; la escena se deja fuera
// porque su cámara es más ancha que la pantalla a propósito y la recorta su propio cuadro)
const revisar = () => {
  const W = innerWidth, R = document.querySelector('.app');
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('.bz-escena .bz-cuadro'); };
  const todos = [...R.querySelectorAll('*')].filter(vis);
  const nom = el => (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.split(' ')[0] : '') + (el.id || el.className ? '' : el.tagName);
  const fuera = todos.filter(el => { const r = el.getBoundingClientRect(); return r.right > W + 0.5 || r.left < -0.5; }).map(el => nom(el) + ' ' + Math.round(el.getBoundingClientRect().left) + '→' + Math.round(el.getBoundingClientRect().right));
  if (document.documentElement.scrollWidth > W + 0.5) fuera.push('la página se desliza de lado: ' + document.documentElement.scrollWidth + ' > ' + W);
  const textos = todos.filter(el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || el.tagName === 'INPUT');
  const cortado = textos.filter(el => (el.tagName === 'INPUT' ? el.scrollWidth > el.clientWidth + 1 : el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0 && getComputedStyle(el).overflowX !== 'visible'))
    .map(el => nom(el) + ' «' + (el.value || el.textContent).trim().slice(0, 20) + '» ' + el.scrollWidth + '>' + el.clientWidth);
  // «Empezar» pegado abajo en una pantalla bajita (bz-pegado, de la 7.114): lo que pasa por debajo queda tapado a propósito
  const peg = document.querySelector('#view .onb-barrio.bz-pegado [data-action=onb-next]');
  const rects = textos.map(el => { const rg = document.createRange(); rg.selectNodeContents(el); return { el, rs: el.tagName === 'INPUT' ? [el.getBoundingClientRect()] : [...rg.getClientRects()].filter(r => r.width > 1 && r.height > 1) }; });
  const encima = [], tapado = [];
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
    const a = rects[i], b = rects[j]; if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    for (const ra of a.rs) for (const rb of b.rs) { const x = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), y = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (x > 2 && y > 2) { const t = (a.el.value || a.el.textContent).trim().slice(0, 25) + ' ✕ ' + (b.el.value || b.el.textContent).trim().slice(0, 25); if (peg && (peg.contains(a.el) || peg.contains(b.el))) tapado.push(t); else encima.push(t); } }
  }
  // ronda 3 · renglón cortado por «Empezar» pegado: se arma cuánto tapa cada altura y (cob: 1 en el botón y su halo liso, de 0 a 1
  // en el desvanecido de encima, 0 en lo demás, también en un hueco entre el desvanecido y el botón). Falla si dentro de un renglón de texto
  // la cobertura salta 0,5 o más en 2 px: es un borde duro que corta letras (media letra a la vista, media tapada). Lo que queda
  // entero detrás, o bajo un desvanecido parejo, no cuenta.
  const enParte = [];
  const bt = document.querySelector('#view .onb-barrio .bz-texto [data-action=onb-next]');
  if (bt && getComputedStyle(bt).position === 'sticky') {
    const b = bt.getBoundingClientRect(), sh = Math.max(0, ...[...getComputedStyle(bt).boxShadow.matchAll(/-?\d+(?:\.\d+)?px 0px 0px (\d+(?:\.\d+)?)px/g)].map(m => +m[1])); // el halo liso más grande (spread), con o sin corrimiento de lado
    const oTop = b.top - sh, oBot = b.bottom + sh;
    const bf = getComputedStyle(bt, '::before'); let fTop = null, fBot = null;
    if (bf.content !== 'none' && bf.display !== 'none' && parseFloat(bf.height) > 0) { fBot = b.bottom - parseFloat(bf.bottom); fTop = fBot - parseFloat(bf.height); }
    const cob = y => (y >= oTop && y <= oBot) ? 1 : (fTop != null && y >= fTop && y <= fBot) ? (y - fTop) / (fBot - fTop) : 0;
    const cal = bt.closest('.bz-calle').getBoundingClientRect();
    for (const el of document.querySelectorAll('#view .onb-barrio .bz-texto *')) { if (bt.contains(el) || !vis(el)) continue;
      for (const n of [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim())) { const rg = document.createRange(); rg.selectNodeContents(n);
        for (const q of rg.getClientRects()) { if (q.width < 2) continue; const t0 = Math.max(q.top, cal.top), t1 = Math.min(q.bottom, cal.bottom); if (t1 - t0 < 1) continue;
          for (let y = t0; y + 2 <= t1; y += 0.5) if (Math.abs(cob(y + 2) - cob(y)) >= 0.5) { enParte.push(n.textContent.trim().slice(0, 30) + ` (${Math.round(q.top)}–${Math.round(q.bottom)}) cortado en ${Math.round(y + 1)} [botón ${Math.round(b.top)}, halo ${sh}, desvanecido ${fTop == null ? '-' : Math.round(fTop) + '–' + Math.round(fBot)}]`); break; } } } }
  }
  return { fuera, cortado, encima: [...new Set(encima)], tapado: [...new Set(tapado)], enParte: [...new Set(enParte)] };
};
// 3 · zonas de toque
const toque = () => {
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('.bz-escena'); };
  return [...document.querySelectorAll('.app button, .app a[href], .app input, .app [data-action], .app [role=button]')].filter(vis).filter(el => !el.parentElement.closest('button'))
    .map(el => { const r = el.getBoundingClientRect(); return { n: (el.getAttribute('aria-label') || el.innerText || el.id || el.dataset.action || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 30), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; })
    .filter(x => x.w < 44 || x.h < 44);
};
// 4 · lo que contraste8.py mide: cada texto visible (como prueba9.js) y lo gráfico de los campos y las opciones
const items = () => {
  const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number); const H = innerHeight;
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]'); };
  for (const el of document.querySelectorAll('.app *')) { if (!vis(el)) continue; const s = getComputedStyle(el);
    if (el.tagName === 'INPUT' && el.value) { const r = el.getBoundingClientRect(), m = col(s.color); if (r.bottom > 0 && r.top < H) out.push({ t: 'campo: ' + el.value, c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left + 4, y: r.top + 4, w: r.width - 8, h: r.height - 8 }); continue; }
    const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue;
    const m = col(s.color); if (m.length < 3) continue;
    // lo que pasa por debajo del borde de arriba de la calle cuando se desliza (pantalla bajita) queda recortado por la calle: solo se mide la parte que se ve
    const cl = el.closest('.bz-calle'), cb = cl ? cl.getBoundingClientRect() : null;
    const recorta = r => { if (!cb) return r; const top = Math.max(r.top, cb.top), bottom = Math.min(r.bottom, cb.bottom); return { left: r.left, width: r.width, top, bottom, height: bottom - top }; };
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].map(recorta).filter(r => r.width > 2 && r.height > 2 && r.bottom > 0 && r.top < H).forEach(r => out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height })); }); }
  return out;
};
const graficos = () => {
  const out = []; const H = innerHeight; const en = y => y > 2 && y < H - 2;
  for (const i of document.querySelectorAll('#view input')) { const r = i.getBoundingClientRect(); if (!r.width || !en(r.top + r.height / 2)) continue; const y = r.top + r.height / 2;
    out.push({ que: 'borde del campo ' + (i.id || ''), pts: [{ trazo: [r.left + 0.7, y], afuera: [r.left - 4, y], hueco: [r.left + 8, y] }] }); }
  for (const c of document.querySelectorAll('#view .bv-bloque .hw-grid .chip')) { const r = c.getBoundingClientRect(), a = getComputedStyle(c, '::after'); if (a.content === 'none' || !r.width) continue;
    const y = r.top + parseFloat(getComputedStyle(c).paddingTop) / 2 + r.height / 2 - parseFloat(getComputedStyle(c).paddingTop) / 2; // centro del aro (top 50%, margin-top −10 → centro en el medio del botón)
    const cy = r.top + r.height / 2 + parseFloat(a.marginTop) + 10, cx = r.right - 10; if (!en(cy)) continue;
    out.push({ que: 'aro de «' + c.innerText.replace(/\s+/g, ' ').trim().slice(0, 12) + '»', pts: [{ trazo: [r.right - 1, cy], afuera: [r.right + 4, cy], hueco: [cx, cy - 7] }] });
    if (c.classList.contains('on')) out.push({ que: 'punto de la elegida', pts: [{ trazo: [cx, cy], afuera: [cx, cy - 7], hueco: [cx + 7, cy] }] }); }
  return out;
};
// solo como dato: el albaricoque contra lo que tiene alrededor, el botón a la vista, capas con desenfoque
const dato = () => { const b = [...document.querySelectorAll('#view .btn.wide:not(.onb-2nd)')].find(x => x.getBoundingClientRect().height);
  const r = b && b.getBoundingClientRect(); const capas = [...document.querySelectorAll('*')].filter(el => { const s = getComputedStyle(el), q = el.getBoundingClientRect(); const f = s.backdropFilter || s.webkitBackdropFilter; return f && f !== 'none' && q.width > 0 && q.bottom > 0 && q.top < innerHeight && s.display !== 'none' && s.visibility !== 'hidden'; }).length;
  return { boton: b ? b.innerText.trim() : null, botonVisible: r ? r.bottom <= innerHeight + 0.5 && r.top >= 0 : null, botonArriba: r ? Math.round(r.top) : null, botonAbajo: r ? Math.round(r.bottom) : null, pts: r ? { dentro: [r.left + r.width / 2, r.top + 3], fuera: [r.left + r.width / 2, r.top - 5] } : null, capas, scroll: document.documentElement.scrollHeight > innerHeight + 4 }; };
const primera = () => { const s = document.querySelector('#view .onb-barrio'); if (!s) return null; const e = s.querySelector('.bz-escena').getBoundingClientRect(), t = s.querySelector('.bz-texto'), h1 = t.querySelector('h1').getBoundingClientRect(), b = t.querySelector('[data-action=onb-next]').getBoundingClientRect(), pr = t.querySelector('.onb-priv').getBoundingClientRect();
  return { escenaAlto: Math.round(e.height), escenaArriba: Math.round(e.top), tituloArriba: Math.round(h1.top), empezarArriba: Math.round(b.top), empezarAbajo: Math.round(b.bottom), empezarAlaVista: b.top >= 0 && b.bottom <= innerHeight, privAbajo: Math.round(pr.bottom), todoAlaVista: pr.bottom <= innerHeight, apretado: s.classList.contains('bz-apretado'), pegado: s.classList.contains('bz-pegado'), alto: innerHeight }; };
// antes de listar lo visible (en la 7.114 y en la maqueta por igual): las animaciones que se repiten (el aleteo del yigüirro, las nubes)
// se dejan quietas en su primer cuadro, y las de una sola vez (la entrada) se terminan. Si no, qué cuadro del aleteo se ve depende
// del milisegundo de la foto y la lista cambia entre dos fotos de la misma pantalla. Después siguen andando.
const quieto = pg => pg.evaluate(() => { const rep = []; for (const a of document.getAnimations()) { const t = a.effect && a.effect.getComputedTiming(); if (t && t.iterations === Infinity) { a.pause(); a.currentTime = 0; rep.push(a); } else { try { a.finish(); } catch (e) {} } } window.__mqRep = rep; });
const suelta = pg => pg.evaluate(() => { (window.__mqRep || []).forEach(a => a.play()); window.__mqRep = []; });
// Ronda 4 · «escalón»: un rectángulo alrededor de una pieza de la escena (charco, yigüirros, nubes, carro…: todo <img> de .bz-escena
// menos .bz-fondo, que es la escena entera) sale cuando la pieza trae pintado hasta el borde de su caja un color que ya no es el de lo que
// tiene detrás. Para cada borde de cada caja: el color 2 px afuera y 2 px adentro, un punto cada 4 px, solo donde los dos caen dentro de
// la escena y de la pantalla. Se toma la mediana (por canal) de afuera − adentro. Solo cuentan los bordes que la pieza pinta: 80 % o más de
// los puntos de adentro con la pieza opaca (alfa > 230 en su propio dibujo; con la copia en espejo, el dibujo se lee al revés). Un borde
// transparente no puede dejar rectángulo, y un borde donde el dibujo toca la caja solo a ratos (el perro, la cola) es dibujo, no caja.
// Un borde pintado puede ser de dos clases, y la 7.114 dice cuál es cada uno (mismo ancho o no, cualquier tema o estado de esta corrida):
//   · «costura»: el dibujo llega hasta la caja con el mismo color de lo que tiene detrás, para no verse (el charco es un pedazo de calle
//     pintado encima de la calle). En la 7.114 su escalón es ≤ ESCALON (mediana de las fotos donde sale pintado). Es lo único que puede
//     dejar un rectángulo: si el fondo de atrás cambia, la caja aparece. La prueba falla si una costura pasa de ESCALON en la maqueta.
//   · borde dibujado: la base plana de una nube, el perro o la cola tocando la caja. En la 7.114 ya tiene un escalón grande (22 a 39) que
//     cambia con lo que pasa por detrás (el cable); es dibujo, no caja, y no se cuenta.
// Un borde transparente no puede dejar rectángulo. ESCALON se eligió con lo medido (ver MEDIDAS, ronda 4): el charco da 0–2 en la 7.114;
// el rectángulo de la ronda 4 daba 8 (índigo, canal azul) y 20–23 (crema).
// Se mide con las animaciones quietas (quieto).
const ESCALON = 5;
async function escalones(pg) {
  const buf = await pg.screenshot();
  return pg.evaluate(async src => { const e = document.querySelector('#view .bz-escena'); if (!e) return null; const er = e.getBoundingClientRect();
    const ve = el => { for (let n = el; n && n !== e; n = n.parentElement) { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.5) return false; } return true; };
    const espejo = el => { let f = false; for (let n = el; n && n !== e; n = n.parentElement) { const t = getComputedStyle(n).transform; if (t && t.startsWith('matrix(') && parseFloat(t.slice(7)) < 0) f = !f; } return f; };
    const im = new Image(); im.src = src; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); const sc = im.width / innerWidth;
    const d = x.getImageData(0, 0, c.width, c.height).data; const px = (X, Y) => { const i = (Math.round(Y * sc) * c.width + Math.round(X * sc)) * 4; return [d[i], d[i + 1], d[i + 2]]; };
    const den = (X, Y) => X > er.left + 1 && X < er.right - 1 && Y > er.top + 1 && Y < er.bottom - 1 && X > 0 && X < innerWidth - 1 && Y > 0 && Y < innerHeight - 1;
    const med = a => { const s = a.slice().sort((u, v) => u - v); return s[s.length >> 1]; };
    const out = [];
    for (const img of [...e.querySelectorAll('img')].filter(i => !i.classList.contains('bz-fondo') && ve(i) && i.naturalWidth)) {
      const r0 = img.getBoundingClientRect(), [l, t, r, b] = [r0.left, r0.top, r0.right, r0.bottom]; if (r - l < 8 || b - t < 8) continue;
      const nw = img.naturalWidth, nh = img.naturalHeight, ca = document.createElement('canvas'); ca.width = nw; ca.height = nh; const xa = ca.getContext('2d'); xa.drawImage(img, 0, 0);
      let al; try { al = xa.getImageData(0, 0, nw, nh).data; } catch (err) { out.push({ pieza: img.getAttribute('src'), error: 'no se pudo leer el alfa' }); continue; }
      const fl = espejo(img), alfa = (X, Y) => { let u = Math.floor((X - l) / (r - l) * nw); if (fl) u = nw - 1 - u; const v = Math.floor((Y - t) / (b - t) * nh); return al[(Math.min(nh - 1, Math.max(0, v)) * nw + Math.min(nw - 1, Math.max(0, u))) * 4 + 3]; };
      const bordes = { arriba: [], abajo: [], izquierda: [], derecha: [] };
      for (let X = l + 2; X < r - 2; X += 4) { bordes.arriba.push([X, t - 2, X, t + 2]); bordes.abajo.push([X, b + 2, X, b - 2]); }
      for (let Y = t + 2; Y < b - 2; Y += 4) { bordes.izquierda.push([l - 2, Y, l + 2, Y]); bordes.derecha.push([r + 2, Y, r - 2, Y]); }
      for (const [lado, pts] of Object.entries(bordes)) { const ok = pts.filter(([a, bb, cc, dd]) => den(a, bb) && den(cc, dd)); if (ok.length < 6) continue;
        const op = Math.round(ok.filter(([, , cc, dd]) => alfa(cc, dd) > 230).length / ok.length * 100) / 100;
        const dif = [0, 1, 2].map(k => med(ok.map(([a, bb, cc, dd]) => px(a, bb)[k] - px(cc, dd)[k]))); const m = ok[ok.length >> 1];
        out.push({ pieza: (img.getAttribute('src') || '').split('/').pop(), lado, puntos: ok.length, opaco: op, dif, max: Math.max(...dif.map(Math.abs)), afuera: px(m[0], m[1]), adentro: px(m[2], m[3]) }); } }
    return out; }, 'data:image/png;base64,' + buf.toString('base64')); }
const pintado = q => q.opaco >= 0.8;
async function pixeles(pg, pts) { const buf = await pg.screenshot(); return pg.evaluate(async ([src, pts]) => { const im = new Image(); im.src = src; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); const sc = im.width / innerWidth;
  const lum = ([r, g, b]) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const p = q => [...x.getImageData(Math.round(q[0] * sc), Math.max(0, Math.round(q[1] * sc)), 1, 1).data].slice(0, 3); const a = p(pts.dentro), b = p(pts.fuera); const l1 = lum(a), l2 = lum(b);
  return { dentro: a, fuera: b, razon: Math.round((Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05) * 100) / 100 }; }, ['data:image/png;base64,' + buf.toString('base64'), pts]); }

(async () => {
  const br = await chromium.launch(); const fallas = []; const res = {}; const base = {};
  // SOLO acepta un ancho o una lista separada por comas (SOLO=320,440); un ancho que no está en la lista es un error
  const pedidos = SOLO ? SOLO.split(',').map(s => s.trim()).filter(Boolean) : [];
  const raros = pedidos.filter(s => !C.ANCHOS.some(([w]) => String(w) === s));
  if (raros.length) { console.log(`FALLA: SOLO pide anchos que no están en la lista (${raros.join(', ')}); los anchos son ${C.ANCHOS.map(([w]) => w).join(', ')}`); process.exit(1); }
  const anchos = C.ANCHOS.filter(([w]) => !pedidos.length || pedidos.includes(String(w)));
  const tareas = [];
  for (const [w, h] of anchos) for (const th of ['light', 'dark']) tareas.push(async () => {
    const tag = `${w}-${th === 'light' ? 'dia' : 'noche'}`; const antes = {}; const r = res[tag] = {};
    // con CAMINO: la bienvenida con el enlace y (ronda 3) sin el enlace, como en la beta
    for (const camino of CAMINO ? ['bienvenida', 'bienvenida-sin'] : ['largo', 'corto']) {
      const correr = (pg, cb) => camino === 'largo' ? C.recorrer(pg, cb) : camino === 'corto' ? C.corto(pg, cb) : camino === 'bienvenida-sin' ? (async () => { await pg.waitForTimeout(1600); await cb(0, 'sin-enlace'); })() : C.recorrer(pg, cb, { soloBienvenida: true });
      // la 7.114, sin nada
      let [ctx, pg] = await C.nuevo(br, w, h, th, camino !== 'corto' && camino !== 'bienvenida-sin'); await C.maqueta(pg, 'antes');
      await correr(pg, async (p, e) => { await quieto(pg); antes[`${p}-${e}`] = await T.visibles(pg, '.app'); if (p === 0) base[`${C.NOMBRE[p]}-${e}-${tag}`] = await escalones(pg); await suelta(pg); }); await ctx.close();
      // la maqueta
      [ctx, pg] = await C.nuevo(br, w, h, th, camino !== 'corto' && camino !== 'bienvenida-sin'); await C.maqueta(pg, 'despues', EXTRA, CAMINO);
      await correr(pg, async (p, e) => {
        const k = `${p}-${e}`, n = `${C.NOMBRE[p]}-${e}-${tag}`, m = r[k] = {};
        await quieto(pg); const vd = await T.visibles(pg, '.app');
        if (p === 0) { m.escalon = (await escalones(pg)) || []; m.escalonCaso = n; if (!m.escalon.length) fallas.push(`${n}: escalón: no encontró piezas de la escena para medir`); }
        await suelta(pg); const d = T.comparar(antes[k] || [], vd, PERMITIDO); m.textos = { antes: d.antes, despues: d.despues, faltan: d.faltan, sobran: d.sobran };
        if (d.faltan.length || d.sobran.length) fallas.push(`${n}: no se pierde nada → faltan ${JSON.stringify(d.faltan)} sobran ${JSON.stringify(d.sobran)}`);
        m.revision = await pg.evaluate(revisar); for (const q of ['fuera', 'cortado', 'encima', 'enParte']) if (m.revision[q].length) fallas.push(`${n}: ${q} ${JSON.stringify(m.revision[q])}`);
        m.toque = await pg.evaluate(toque); if (m.toque.length) fallas.push(`${n}: toque < 44 ${JSON.stringify(m.toque)}`);
        m.dato = await pg.evaluate(dato); if (m.dato.capas > 3) fallas.push(`${n}: ${m.dato.capas} capas con desenfoque`);
        if (m.dato.pts) m.dato.albaricoque = await pixeles(pg, m.dato.pts);
        if (p === 0) m.primera = await pg.evaluate(primera);
        // fotos para contraste8.py: arriba y, si la página o la calle se deslizan, también abajo
        for (const baja of [0, 1]) {
          if (baja) { const pudo = await pg.evaluate(() => { const c = document.querySelector('#view .bz-calle'); const a = scrollY, b = c ? c.scrollTop : 0; scrollTo(0, 1e6); if (c) c.scrollTop = 1e6; return scrollY !== a || (c && c.scrollTop !== b); }); if (!pudo) break; await pg.waitForTimeout(400);
            const rv = await pg.evaluate(revisar); for (const q of ['fuera', 'cortado', 'encima']) if (rv[q].length) fallas.push(`${n} (abajo): ${q} ${JSON.stringify(rv[q])}`); }
          const f = `${n}${baja ? '-abajo' : ''}`;
          const g = await pg.evaluate(graficos); if (g.length) { await pg.screenshot({ path: path.join(TMP, `g-${f}.png`) }); fs.writeFileSync(path.join(TMP, `g-${f}.png.json`), JSON.stringify({ w, graficos: g })); }
          const it = await pg.evaluate(items);
          const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important;text-decoration-color:transparent!important}' }); await pg.waitForTimeout(150);
          await pg.screenshot({ path: path.join(TMP, `c-${f}.png`) }); fs.writeFileSync(path.join(TMP, `c-${f}.png.json`), JSON.stringify({ w, items: it })); await st.evaluate(x => x.remove());
          if (baja) { await pg.evaluate(() => { scrollTo(0, 0); const c = document.querySelector('#view .bz-calle'); if (c) c.scrollTop = 0; }); await pg.waitForTimeout(300); }
        }
      });
      if (pg._err.length) fallas.push(`${tag} ${camino}: errores de consola ${JSON.stringify(pg._err)}`);
      await ctx.close();
    }
    console.log(tag, 'listo:', Object.keys(r).length, 'estados');
  });
  await C.enParalelo(tareas, +process.env.N || 4); await br.close();
  // contraste: contraste8.py sobre las fotos
  let cj = null; try { execSync(`python3 ${path.join(C.D, 'contraste8.py')} ${TMP}`, { stdio: 'pipe' }); cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')); } catch (e) { fallas.push('contraste8.py no corrió: ' + e.message.split('\n')[0]); }
  let peorTexto = null, peorGraf = null, nTexto = 0, nGraf = 0;
  if (cj) {
    for (const [k, v] of Object.entries(cj.texto)) { nTexto++; if (v.peor && (!peorTexto || v.peor.ratio / v.peor.minimo < peorTexto.ratio / peorTexto.minimo)) peorTexto = { caso: k, ...v.peor }; if (v.noPasan.length) fallas.push(`contraste ${k}: ${v.noPasan.map(m => `«${m.t}» ${m.ratio} (mín ${m.minimo}) ${m.texto}/${m.fondo}`).join('; ')}`); }
    for (const [k, v] of Object.entries(cj.graficos)) for (const g of v) { if (g.ratio == null) continue; nGraf++; if (!peorGraf || g.ratio < peorGraf.ratio) peorGraf = { caso: k, ...g }; if (!g.pasa) fallas.push(`contraste no-texto ${k}: ${g.que} ${g.ratio} ${g.color}/${g.fondo}`); }
  }
  const sal = path.join(C.B, 'datos', (process.env.BV_CSS ? 'viejo-' : '') + (FALLA ? 'medir-falla.json' : CAMINO ? `medir-${CAMINO}.json` : 'medir.json'));
  const casos = Object.values(res).reduce((s, r) => s + Object.keys(r).length, 0);
  if (!casos) fallas.push('se midieron 0 estados: no hay nada que dé por bueno');
  // escalón: qué bordes son costura sale de la 7.114 (todas las fotos de esta corrida)
  const vistos = {}; for (const v of Object.values(base)) for (const q of v || []) if (pintado(q)) (vistos[q.pieza + '|' + q.lado] = vistos[q.pieza + '|' + q.lado] || []).push(q.max);
  const costura = k => { const v = (vistos[k] || []).slice().sort((a, b) => a - b); return v.length > 0 && v[v.length >> 1] <= ESCALON; };
  for (const r of Object.values(res)) for (const m of Object.values(r)) if (m.escalon) { for (const q of m.escalon) q.costura = costura(q.pieza + '|' + q.lado);
    const malos = m.escalon.filter(q => q.error || (pintado(q) && q.costura && q.max > ESCALON));
    if (malos.length) fallas.push(`${m.escalonCaso}: escalón ${JSON.stringify(malos.map(q => `${q.pieza} ${q.lado}: afuera ${q.afuera} adentro ${q.adentro} (mediana ${q.dif}, tope ${ESCALON}; ${Math.round(q.opaco * 100)} % pintado; ${q.puntos} puntos)${q.error || ''}`))}`); }
  // el escalón de la 7.114 (la base del umbral) y el peor de la maqueta
  const peorDe = (o, f = q => q.max) => Object.entries(o).flatMap(([k, v]) => (v || []).filter(pintado).map(q => ({ caso: k, ...q }))).sort((a, b) => f(b) - f(a))[0] || null;
  const escalonAntes = peorDe(Object.fromEntries(Object.entries(base).map(([k, v]) => [k, (v || []).filter(q => costura(q.pieza + '|' + q.lado))]))), escalonDespues = peorDe(Object.fromEntries(Object.entries(res).flatMap(([t, r]) => Object.entries(r).filter(([, m]) => m.escalon).map(([k, m]) => [`${k}-${t}`, m.escalon.filter(q => q.costura)]))));
  fs.writeFileSync(sal, JSON.stringify({ casos, fotosTexto: nTexto, graficos: nGraf, peorTexto, peorGraf, escalon: { umbral: ESCALON, costuras: Object.keys(vistos).filter(costura), peorAntes: escalonAntes, peorDespues: escalonDespues }, fallas, res, base }, null, 1));
  console.log('escalón (umbral', ESCALON + '; costuras', Object.keys(vistos).filter(costura).join(' ') + '): peor 7.114', JSON.stringify(escalonAntes), '· peor maqueta', JSON.stringify(escalonDespues));
  console.log(`\n${casos} estados medidos (${anchos.length} anchos × día y noche); ${nTexto} fotos de contraste de texto, ${nGraf} medidas de lo que no es texto`);
  console.log('peor texto:', JSON.stringify(peorTexto)); console.log('peor no-texto:', JSON.stringify(peorGraf));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 80).join('\n') + (fallas.length > 80 ? `\n… y ${fallas.length - 80} más (ver ${sal})` : '')); process.exit(1); }
  console.log(`\nPASA (${casos} estados): no se pierde nada, 0 fuera/cortado/encimado/en parte, sin escalones alrededor de las piezas de la escena, toques de 44 o más, contraste 4,5:1 (texto) y 3:1 (no texto), 0 errores, ≤ 3 capas`);
})();
