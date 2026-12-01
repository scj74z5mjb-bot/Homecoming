// «Todo con su espacio» (Wil, 13 nov 2026: «Quiero que todo tenga siempre su espacio, por más pequeño que sean los píxeles»).
// Comprobación general, para cualquier hoja o pantalla de la maqueta. No cambia nada: solo mide.
// Uso desde una prueba:  const { pegados } = require('<ruta>/espacio-lib');  const r = await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 });
// Devuelve { cosas, textos, pares: [{ a, b, px, eje, clase }] } con cada par a menos de `min` px.
//   «cosa» = lo que tiene fondo, los cuatro bordes, o es dibujo, campo o lista (img, svg, canvas, input, select, textarea).
//   «texto» = cada renglón de texto, medido en su TINTA (con canvas), no en su caja de línea.
//   Un par se mide solo si las dos partes NO están una dentro de la otra y están una encima de la otra (eje «v») o lado a lado (eje «h»).
//   clase: «pegado» (0 a min) o «encimado» (se pisan). Los pares en diagonal no se miden.
//   Dos partes del MISMO control (el dibujo y el rótulo de un botón) son una unidad: su mínimo es `minUnidad` (4 px por omisión).
// Límites: no mide el espacio de un texto contra el borde de su propia caja (relleno), ni las rayas de un solo borde entre filas.
function pegados({ raiz, min, minUnidad }) {
  // dentro de un mismo control (un botón con su dibujo y su rótulo) las partes son una unidad: su mínimo es `minUnidad` (4 px si no se pasa)
  const MU = minUnidad == null ? 4 : minUnidad; const control = el => el && el.closest ? el.closest('button,a,summary,label,[role=button],[data-action]') : null;
  const root = document.querySelector(raiz); if (!root) throw new Error('espacio-lib: no existe ' + raiz);
  const vw = innerWidth; const cv = document.createElement('canvas').getContext('2d');
  const alfa = c => { const m = String(c).match(/rgba?\(([^)]+)\)/); if (!m) return 0; const p = m[1].split(/[,\/ ]+/).filter(Boolean).map(Number); return p.length > 3 ? p[3] : 1; };
  // dentro de un <details> cerrado (salvo su <summary>) no se ve nada, aunque el navegador le dé medidas
  const seVe = el => { if (el.checkVisibility && !el.checkVisibility()) return false; const d = el.closest('details:not([open])'); if (d && !(el.closest('summary') && el.closest('summary').parentElement === d) && el !== d) return false; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || cs.visibility === 'collapse' || +cs.opacity < 0.05) return false; } return true; };
  // lo que un antepasado recorta (panel cerrado, hoja que se desliza) no se ve: se mide solo la parte que queda a la vista
  const recorte = (el, r) => { let q = { left: r.left, right: r.right, top: r.top, bottom: r.bottom }; for (let e = el.parentElement; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.overflowX === 'visible' && cs.overflowY === 'visible') continue; const c = e.getBoundingClientRect(); if (cs.overflowX !== 'visible') { q.left = Math.max(q.left, c.left); q.right = Math.min(q.right, c.right); } if (cs.overflowY !== 'visible') { q.top = Math.max(q.top, c.top); q.bottom = Math.min(q.bottom, c.bottom); } } return (q.right - q.left < 1 || q.bottom - q.top < 1) ? null : q; };
  const nombre = el => { const t = (el.getAttribute && (el.getAttribute('aria-label') || '')) || (el.textContent || '').trim().replace(/\s+/g, ' '); return el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + (t ? ' «' + t.slice(0, 24) + '»' : ''); };
  const cosas = [], textos = [];
  for (const el of root.querySelectorAll('*')) {
    const r0 = el.getBoundingClientRect(); if (r0.width < 4 || r0.height < 4 || r0.right <= 0 || r0.left >= vw) continue; if (!seVe(el)) continue; const r = recorte(el, r0); if (!r) continue;
    const cs = getComputedStyle(el); const tag = el.tagName.toLowerCase(); let tipo = null;
    if (/^(img|svg|canvas|input|select|textarea)$/.test(tag)) tipo = tag;
    else if (el.closest('svg')) continue;
    else { const fondo = alfa(cs.backgroundColor) > 0.05 || cs.backgroundImage !== 'none';
      const b4 = ['Top', 'Right', 'Bottom', 'Left'].every(s => parseFloat(cs['border' + s + 'Width']) > 0 && cs['border' + s + 'Style'] !== 'none' && alfa(cs['border' + s + 'Color']) > 0.05);
      if (fondo) tipo = 'fondo'; else if (b4) tipo = 'borde'; }
    if (tipo) cosas.push({ el, r, tipo, n: nombre(el) });
  }
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const s = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!s) continue; const p = n.parentElement; if (!p || p.closest('svg') || !seVe(p)) continue;
    const cs = getComputedStyle(p); cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; const txt = cs.textTransform === 'uppercase' ? s.toUpperCase() : s; const tm = cv.measureText(txt);
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const q of rg.getClientRects()) { if (q.width < 1 || q.height < 1 || q.right <= 0 || q.left >= vw) continue;
      // caja de contenido del renglón → tinta: se quita lo que sobra arriba y abajo de las letras
      const sobra = q.height - (tm.fontBoundingBoxAscent + tm.fontBoundingBoxDescent); const base = q.top + sobra / 2 + tm.fontBoundingBoxAscent;
      const r = recorte(p, { left: q.left, right: q.right, top: base - tm.actualBoundingBoxAscent, bottom: base + tm.actualBoundingBoxDescent }); if (!r) continue;
      textos.push({ el: p, nodo: n, r, n: '«' + s.slice(0, 28) + '»' }); }
  }
  const pares = [];
  const medir = (A, B, bEsTexto) => {
    const hx = Math.min(A.r.right, B.r.right) - Math.max(A.r.left, B.r.left), vy = Math.min(A.r.bottom, B.r.bottom) - Math.max(A.r.top, B.r.top);
    let px, eje, clase = 'pegado';
    if (hx > 1 && vy > 1) { px = -Math.min(hx, vy); eje = hx < vy ? 'h' : 'v'; clase = 'encimado'; }
    else if (hx > 1) { px = -vy; eje = 'v'; } else if (vy > 1) { px = -hx; eje = 'h'; } else return;
    const ca = control(A.el), cb = control(B.el); const unidad = ca && ca === cb; if (px >= (unidad ? MU : min)) return;
    pares.push({ a: A.n, b: B.n, px: +px.toFixed(1), eje, clase, tipo: A.tipo + (bEsTexto ? '·texto' : '·' + B.tipo), y: Math.round(Math.min(A.r.top, B.r.top)) });
  };
  for (let i = 0; i < cosas.length; i++) {
    const A = cosas[i];
    for (let j = i + 1; j < cosas.length; j++) { const B = cosas[j]; if (A.el.contains(B.el) || B.el.contains(A.el)) continue; medir(A, B, false); }
    for (const T of textos) { if (A.el.contains(T.nodo)) continue; medir(A, T, true); }
  }
  pares.sort((x, y) => x.px - y.px);
  return { cosas: cosas.length, textos: textos.length, pares };
}
module.exports = { pegados };
