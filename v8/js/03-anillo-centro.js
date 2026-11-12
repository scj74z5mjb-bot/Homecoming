/* Ronda 10 · el centro del anillo («Lo que debés, deuda por deuda»). Maqueta: solo mueve y ajusta los <text> que dibuja ringCenter; no escribe texto.
   1. Acomodo: el rótulo («Debés en total» o «35% de lo que debés») arriba, el monto en la línea del medio del hueco (la cuerda más ancha), las horas debajo.
      El orden de los nodos se cambia igual, para que el lector de pantalla lea lo mismo que se ve.
   2. Tamaño del monto: el más grande del sistema (68, 28, 20, 17, 15) con el que TODOS los renglones quedan a 8 px o más del borde de adentro del aro.
      Se mide con la caja real de cada renglón (no con una cuenta por ancho de pantalla) y se vuelve a medir cada vez que cambia el centro (tocar un pedazo, volver).
      Ronda 10 (b): para el renglón del MONTO cuenta la tinta de los caracteres (canvas measureText, actualBoundingBox*, con la misma letra, peso, tamaño y letter-spacing);
      los renglones de 13 px siguen con su caja. El acomodo (dónde va cada renglón) se arma igual que antes, con las cajas: solo cambia qué se compara contra el aro.
      window.__centroMedida = 'caja' vuelve a medir el monto con su caja (para comparar).
      Con un pedazo tocado, el monto nunca queda más grande que el del total (window.__centroTope = false lo apaga, para comparar).
   REGLA PARA CONSTRUIR: «el monto del centro usa el tamaño más grande del sistema con el que cada renglón del centro queda a ≥ 8 px del aro (el monto medido por la tinta de sus caracteres, los demás renglones por su caja); se vuelve a medir cada vez que el centro cambia, y el de un pedazo no pasa del tamaño del total».
   Con window.__centroAcomodo = 'arriba' se deja el orden de la app (monto arriba) y solo se elige el tamaño: sirve para comparar los dos acomodos. */
(() => {
  const TAMANOS = [68, 28, 20, 17, 15], LIBRE = 8, GAP_MONTO = 4, GAP_SUB = 0;
  const lienzo = document.createElement('canvas').getContext('2d');
  // tinta del monto respecto de su punto de anclaje (centro, línea de base): mitad del ancho (el lado más largo), lo que sube y lo que baja
  const tinta = t => { const s = getComputedStyle(t); lienzo.font = `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; lienzo.textAlign = 'center'; lienzo.textBaseline = 'alphabetic';
    if ('letterSpacing' in lienzo) lienzo.letterSpacing = s.letterSpacing; // sin letterSpacing (navegador viejo) la tinta sale más ancha: la medida queda del lado seguro
    const m = lienzo.measureText(t.textContent); return { medio: Math.max(m.actualBoundingBoxLeft, m.actualBoundingBoxRight), sube: m.actualBoundingBoxAscent, baja: m.actualBoundingBoxDescent }; };
  const firma = g => [...g.querySelectorAll('text')].map(t => t.textContent).join('|') + '|' + (window.__centroAcomodo || 'medio') + (window.__centroMedida || 'tinta');
  // qué renglones son el rótulo: los primeros .ring-sub cuyo texto junto arma o.pct (lo que la app partió en dos con sp())
  const partir = (g, subs) => {
    let pct = null; try { if (typeof RING !== 'undefined' && RING) { const o = RING.sel >= 0 ? RING.parts[RING.sel] : RING.all; pct = o && o.pct; } } catch (e) {}
    const plano = s => String(s).replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
    let n = 1; if (pct) { const p = plano(pct); let acc = ''; n = 0; for (const s of subs) { const x = acc ? acc + ' ' + s.textContent.trim() : s.textContent.trim(); if (p.startsWith(x)) { acc = x; n++; if (acc === p) break; } else break; } if (!n) n = 1; }
    return [subs.slice(0, n), subs.slice(n)];
  };
  function acomodar(g) {
    const svg = g.closest('svg'), c = svg && svg.querySelector('.ring-seg'); if (!c) return;
    const R = +c.getAttribute('r'), SW = +c.getAttribute('stroke-width'), rh = R - SW / 2, cx = +g.dataset.cx, cy = +g.dataset.cy;
    const tot = g.querySelector('.ring-tot'); if (!tot) return; const subs = [...g.querySelectorAll('.ring-sub')];
    const [rot, hrs] = partir(g, subs); const medio = (window.__centroAcomodo || 'medio') === 'medio';
    const orden = medio ? [...rot, tot, ...hrs] : [tot, ...rot, ...hrs];
    orden.forEach(t => g.appendChild(t)); // mismo orden en el DOM que en la pantalla
    // con un pedazo tocado, el monto no pasa del tamaño que tuvo el total (si no, la parte se vería más grande que el todo; a 375–390 pasaba de 20 a 28)
    let sel = -1; try { sel = typeof RING !== 'undefined' && RING ? RING.sel : -1; } catch (e) {}
    const tope = sel >= 0 && window.__centroTope !== false && +g.dataset.montoTotal ? +g.dataset.montoTotal : Infinity;
    let mejor = null;
    for (const f of TAMANOS.filter(x => x <= tope)) {
      tot.style.setProperty('font-size', f + 'px', 'important');
      // caja de cada renglón con la línea de base en 0 (escala 1: un px del dibujo es un px de pantalla)
      const conTinta = window.__centroMedida !== 'caja';
      const cajas = orden.map(t => { t.setAttribute('y', 0); const b = t.getBBox(); return { t, w: b.width, top: b.y, h: b.height, ink: conTinta && t === tot ? tinta(t) : null }; });
      // se apilan de arriba abajo; después se busca el corrimiento vertical que deja más espacio libre al peor renglón
      let y = 0; const pos = cajas.map((k, i) => { if (i) y += (k.t === tot || cajas[i - 1].t === tot) ? GAP_MONTO : GAP_SUB; const p = { k, arriba: y }; y += k.h; return p; });
      const alto = y; let best = -1e9, dy = 0;
      for (let s = -alto; s <= alto; s += 0.5) { let peor = 1e9; for (const p of pos) { let t0 = p.arriba - alto / 2 + s, t1 = t0 + p.k.h, mw = p.k.w / 2;
        if (p.k.ink) { const base = t0 - p.k.top; t0 = base - p.k.ink.sube; t1 = base + p.k.ink.baja; mw = p.k.ink.medio; } // el monto: su tinta
        const d = Math.hypot(mw, Math.max(Math.abs(t0), Math.abs(t1))); peor = Math.min(peor, rh - d); } if (peor > best) { best = peor; dy = s; } }
      const r = { f, libre: best, pos, alto, dy }; if (!mejor || best > mejor.libre) mejor = r;
      if (best >= LIBRE) { mejor = r; break; }
    }
    tot.style.setProperty('font-size', mejor.f + 'px', 'important');
    for (const p of mejor.pos) p.k.t.setAttribute('y', (cy + p.arriba - mejor.alto / 2 + mejor.dy - p.k.top).toFixed(1));
    g.dataset.centro = mejor.libre >= LIBRE ? 'cabe' : 'no-cabe'; g.dataset.monto = mejor.f; g.dataset.libre = Math.floor(mejor.libre); if (sel < 0) g.dataset.montoTotal = mejor.f;
    g.dataset.firma = firma(g);
  }
  const revisar = () => { const g = document.querySelector('#sheet #ringC'); if (g && g.dataset.firma !== firma(g)) acomodar(g); };
  new MutationObserver(revisar).observe(document.body, { childList: true, subtree: true, characterData: true });
  addEventListener('resize', () => { const g = document.querySelector('#sheet #ringC'); if (g) { delete g.dataset.firma; revisar(); } });
  window.__centroRevisar = () => { const g = document.querySelector('#sheet #ringC'); if (g) { delete g.dataset.firma; acomodar(g); } };
  if (document.fonts) document.fonts.ready.then(() => window.__centroRevisar());
  revisar();
})();
