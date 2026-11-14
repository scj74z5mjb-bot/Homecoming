/* spec 6v8.1 fila 29 (PASE fila 28) · «Tus horas» en dos páginas, «La h es la puerta». Port de la maqueta aprobada
   (tanda4/revelacion/opciones.html?o=dos&arte=h), con los defectos que anotó Diseño resueltos como dice el spec.
   No escribe frases ni cifras: mueve los nodos que la app pinta (número, rótulo, monto, frase, nota, «Atrás», «Entrar») y agrega
   «Siguiente» con el texto del diccionario (ob_next). La cuenta y «Entrar» son los de la app: al final de la salida se toca el botón real.
   · página uno: el número (112, o 96 con 720 px de alto o menos, baja de 2 en 2 hasta caber), el rótulo y el monto; «Siguiente»;
     un toque mientras el número rueda solo lo deja en su cifra; el siguiente pasa a la página dos;
   · página dos (1050 ms): lo de la página uno se funde en 200 ms; la «h» viaja (100–700 ms) y se cruza con la marca solo en los
     últimos 150 ms, cuando ya calzan; el bloque llega a los 650 ms; el botón se queda y su texto cambia (500–700 ms);
   · «‹ Atrás» en la página dos vuelve a la uno (el mismo camino al revés); en la uno, lo de la app (la pregunta de la semana);
   · «Entrar»: lo demás se funde en 220 ms; la marca crece desde el centro de su bloque albaricoque hasta cubrir la pantalla
     (× 1,08, 650 ms); el plano albaricoque se funde de 500 a 650 ms; a los 650 ms la app entra a Hoy y el plano se va en 250 ms,
     rápido al principio; un segundo toque no hace nada;
   · reducir movimiento: sin viaje ni crecimiento, las páginas cambian de golpe y «Entrar» entra como hoy;
   · tema e idioma vuelven a pintar la pantalla y la página se queda donde estaba. */
(function(){
  if (typeof render !== 'function') return;
  const RM = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
  const clamp = v => v < 0 ? 0 : v > 1 ? 1 : v;
  const sFin = p => 1 - Math.pow(1 - p, 3);
  const sAmb = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
  const mezcla = (a, b, p) => a + (b - a) * p;
  const D = 1050;
  let pag = 1, desde = -1e9, raf = 0, visto = false, saliendo = false, M = null;
  const sec = () => document.querySelector('#view>section.onb-reveal');
  const el = (tag, cls) => { const e = document.createElement(tag); e.className = cls; return e; };
  // progreso hacia la página dos, de 0 a 1
  function prog(){ const raw = RM() ? 1 : clamp((performance.now() - desde) / D); return pag === 2 ? raw : 1 - raw; }
  window.__v8Th = () => ({ pag, prog: prog(), saliendo });

  function armar(s){
    if (s.dataset.th) return true;
    const back = s.querySelector('.onb-back'), art = s.querySelector('.onb-art'), big = s.querySelector('.big'), eb = s.querySelector('.eyebrow'),
      lead = s.querySelector('.lead'), frase = s.querySelector('p.body'), nota = s.querySelector('.onb-note'), fin = s.querySelector('[data-action=onb-finish]');
    if (!big || !fin) return false;
    s.dataset.th = '1'; s.classList.add('th');
    // la «h» de « h» en su propio span (el texto no cambia)
    const tn = [...big.childNodes].reverse().find(n => n.nodeType === 3 && n.data.includes('h'));
    if (tn) { const i = tn.data.lastIndexOf('h'), sp = el('span', 'th-h'), resto = tn.data.slice(i + 1); sp.textContent = 'h'; tn.data = tn.data.slice(0, i); tn.after(sp); if (resto) sp.after(document.createTextNode(resto)); }
    const esc = el('div', 'th-escena'), p1 = el('div', 'th-p1'), p2 = el('div', 'th-p2'), zona = el('div', 'th-arte'), marca = el('span', 'th-marca'),
      bloque = el('div', 'th-bloque'), pie = el('div', 'th-pie'), sig = el('button', 'btn wide th-sig'), mk = el('div', 'bv-franja th-marcador');
    marca.setAttribute('aria-hidden', 'true'); marca.append(el('i', 'th-palo'), el('i', 'th-pta'));
    sig.type = 'button'; sig.dataset.action = 'th-sig'; const stx = el('span', 'th-tx'); stx.textContent = t('ob_next'); sig.appendChild(stx);
    if (!fin.querySelector('.th-tx')) { const ftx = el('span', 'th-tx'); ftx.textContent = fin.textContent; fin.textContent = ''; fin.appendChild(ftx); }
    mk.hidden = true; // 07-bienvenida.js no vuelve a agrupar si ya hay una .bv-franja
    [eb, big, lead].forEach(n => n && p1.appendChild(n)); // en el código, el orden de la app (lo que lee el lector de pantalla); en pantalla, el número primero (order en el CSS)
    zona.appendChild(marca); p2.append(zona, bloque); [frase, nota].forEach(n => n && bloque.appendChild(n));
    esc.append(p1, p2); pie.append(sig, fin);
    const viejos = [...s.children].filter(n => n.matches('.bv-franja,.bv-bloque'));
    if (back) s.prepend(back);
    s.append(mk); if (art) s.append(art); s.append(esc, pie);
    viejos.forEach(n => { if (!n.children.length) n.remove(); else { while (n.firstChild) s.insertBefore(n.firstChild, esc); n.remove(); } });
    return true;
  }

  const cv = document.createElement('canvas').getContext('2d');
  function medir(s){
    const big = s.querySelector('.th-p1 .big'), rv = s.querySelector('#revealNum'), p1 = s.querySelector('.th-p1'), h = s.querySelector('.th-h'),
      marca = s.querySelector('.th-marca'), zona = s.querySelector('.th-arte');
    if (!big || !rv || !h || !marca) return;
    // alto de la pantalla: la sección llena lo que queda debajo de la barra de arriba
    const top = s.getBoundingClientRect().top + (document.body.style.position === 'fixed' ? 0 : scrollY);
    s.style.height = Math.max(420, Math.round(innerHeight - top)) + 'px';
    // el número
    const fin = (typeof hrs === 'function' ? hrs(+rv.dataset.roll) : rv.textContent) + ' h', cs = getComputedStyle(big), w = p1.clientWidth - 2;
    let px = innerHeight <= 720 ? 96 : 112;
    // spec 6v8.18 (H6): se mide en el DOM, con un clon del número (misma clase, misma letra, tabular-nums y letter-spacing del CSS);
    // la medida en canvas no tomaba en cuenta tabular-nums y la cifra se cortaba a la derecha en ~1 de cada 4 casos a 390 px
    let ancho;
    if (window.__v8ThDom !== false) {
      const m = big.cloneNode(false); m.removeAttribute('id'); m.setAttribute('aria-hidden', 'true');
      m.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden;white-space:nowrap;width:auto;max-width:none;transform:none';
      const hh = el('span', 'th-h'); hh.textContent = 'h'; m.append(document.createTextNode(fin.slice(0, -1)), hh);
      p1.appendChild(m);
      ancho = p => { m.style.fontSize = p + 'px'; const r = document.createRange(); r.selectNodeContents(m); return r.getBoundingClientRect().width; };
      while (px > 36 && ancho(px) > w) px -= 2;
      m.remove();
    } else {
      ancho = p => { cv.font = cs.fontWeight + ' ' + p + 'px ' + cs.fontFamily; return cv.measureText(fin).width * 1.02 - fin.length * .035 * p; };
      while (px > 36 && ancho(px) > w) px -= 2;
    }
    big.style.fontSize = px + 'px'; big.style.lineHeight = Math.round(px * 1.06) + 'px'; big.dataset.fit = px;
    // la marca: 165 px de alto, o lo que deje su zona (8 px de aire arriba y abajo); a menos de 375 de ancho, 120 como máximo
    const mh = parseFloat(getComputedStyle(marca).getPropertyValue('--lg-h')) || 30;
    const k = Math.max(2, Math.min(innerWidth < 375 ? 120 : 165, zona.clientHeight - 16) / mh);
    marca.style.setProperty('--k', k.toFixed(3));
    // centros sin transformaciones: la tinta de la «h» (no su caja de línea) y la marca
    const trH = h.style.transform, trM = marca.style.transform; h.style.transform = ''; marca.style.transform = '';
    const hr = h.getBoundingClientRect(), mr = marca.getBoundingClientRect(), fs = parseFloat(getComputedStyle(h).fontSize);
    cv.font = cs.fontWeight + ' ' + fs + 'px ' + cs.fontFamily;
    const mt = cv.measureText('h'), alto = mt.actualBoundingBoxAscent || .74 * fs, fa = mt.fontBoundingBoxAscent || .95 * fs, fd = mt.fontBoundingBoxDescent || .25 * fs;
    const lh = parseFloat(getComputedStyle(h).lineHeight) || hr.height, base = hr.top + (lh - (fa + fd)) / 2 + fa;
    const izq = hr.left - (mt.actualBoundingBoxLeft || 0), der = hr.left + (mt.actualBoundingBoxRight || hr.width);
    M = { h: { cx: (izq + der) / 2, cy: base - alto / 2, alto, ox: (izq + der) / 2 - hr.left, oy: base - alto / 2 - hr.top }, marca: { cx: mr.left + mr.width / 2, cy: mr.top + mr.height / 2, alto: mr.height } };
    h.style.transform = trH; marca.style.transform = trM;
  }

  function ver(e, p, dy){ if (!e) return; e.style.opacity = p >= 1 ? '' : p.toFixed(3); e.style.transform = p >= 1 || p <= 0 || !dy ? '' : 'translateY(' + ((1 - p) * dy).toFixed(2) + 'px)'; e.classList.toggle('th-oculto', p <= 0); }
  function pintar(s, m){
    const q = c => s.querySelector(c), h = q('.th-h'), marca = q('.th-marca'), sig = q('.th-sig'), fin = q('.th-pie [data-action=onb-finish]');
    if (!h || !marca || !sig || !fin) return;
    const f1 = 1 - clamp(m / 200);
    [q('#revealNum'), q('.th-p1 .eyebrow'), q('.th-p1 .lead')].forEach(e => { if (!e) return; e.style.opacity = f1 >= 1 ? '' : f1.toFixed(3); e.classList.toggle('th-oculto', f1 <= 0); });
    if (m <= 0 || !M) { h.style.transform = ''; h.style.opacity = ''; h.classList.remove('th-oculto'); marca.style.transform = ''; marca.style.opacity = '0'; marca.classList.add('th-oculto'); }
    else {
      const e = sAmb(clamp((m - 100) / 600)), dx = M.marca.cx - M.h.cx, dy = M.marca.cy - M.h.cy, sH = M.marca.alto / M.h.alto;
      h.style.transformOrigin = M.h.ox.toFixed(2) + 'px ' + M.h.oy.toFixed(2) + 'px';
      h.style.transform = 'translate(' + (dx * e).toFixed(2) + 'px,' + (dy * e).toFixed(2) + 'px) scale(' + mezcla(1, sH, e).toFixed(4) + ')';
      // la «h» y la marca se cruzan solo al final del viaje, cuando ya calzan (la maqueta las encimaba 0,2 s)
      const x = clamp((m - 550) / 150);
      h.style.opacity = x <= 0 ? '' : (1 - x).toFixed(3); h.classList.toggle('th-oculto', x >= 1);
      marca.style.opacity = x >= 1 ? '' : x.toFixed(3); marca.classList.toggle('th-oculto', x <= 0);
      marca.style.transform = e >= 1 ? '' : 'translate(' + (-dx * (1 - e)).toFixed(2) + 'px,' + (-dy * (1 - e)).toFixed(2) + 'px) scale(' + mezcla(1 / sH, 1, e).toFixed(4) + ')';
    }
    ver(q('.th-bloque'), sFin(clamp((m - 650) / 300)), 16);
    // el botón no se va: el texto de «Siguiente» se funde (500–600) y llega el de «Entrar» (600–700), en el mismo lugar
    const so = 1 - clamp((m - 500) / 100), fo = clamp((m - 600) / 100);
    sig.firstChild.style.opacity = so >= 1 ? '' : so.toFixed(3); sig.classList.toggle('th-oculto', m >= 700);
    fin.firstChild.style.opacity = fo >= 1 ? '' : fo.toFixed(3); fin.classList.toggle('th-oculto', m < 600);
    s.classList.toggle('th-dos', m >= D);
    const a = document.activeElement;
    if (m >= D && a === sig) fin.focus({ preventScroll: true });
    if (m <= 0 && a === fin) sig.focus({ preventScroll: true });
  }
  function bucle(){
    if (raf) return;
    const paso = () => { raf = 0; const s = sec(); if (!s || !s.dataset.th) return; const p = prog(); pintar(s, p * D); if ((pag === 2 && p < 1) || (pag === 1 && p > 0)) raf = requestAnimationFrame(paso); };
    raf = requestAnimationFrame(paso);
  }
  function ir(n){ const c = prog(); pag = n; desde = RM() ? -1e9 : performance.now() - (n === 2 ? c : 1 - c) * D; const s = sec(); if (s) pintar(s, prog() * D); bucle(); }

  function pasar(fin){ fin.__v8pasa = true; try { fin.click(); } finally { fin.__v8pasa = false; } }
  function salir(s, fin){
    saliendo = true;
    if (RM()) { setTimeout(() => { pasar(fin); saliendo = false; }, 0); return; } // fuera del toque: un click() dentro del click() del mismo botón no hace nada
    s.classList.add('th-saliendo');
    const marca = s.querySelector('.th-marca'), pta = marca.querySelector('.th-pta'), bar = document.querySelector('.brand-bar');
    marca.style.transform = ''; marca.style.transformOrigin = '';
    const r0 = marca.getBoundingClientRect(), hr = pta.getBoundingClientRect(), cx = (hr.left + hr.right) / 2, cy = (hr.top + hr.bottom) / 2;
    const sMax = Math.max(innerWidth / hr.width, innerHeight / hr.height) * 1.08;
    const panel = el('div', 'th-panel'); panel.setAttribute('aria-hidden', 'true'); document.body.appendChild(panel);
    const fundir = [s.querySelector('.onb-back'), s.querySelector('.th-bloque'), s.querySelector('.th-pie'), bar];
    const t0 = performance.now(); let t1 = 0;
    const paso = () => {
      const u = performance.now() - t0;
      if (!t1) {
        fundir.forEach(e => e && (e.style.opacity = (1 - clamp(u / 220)).toFixed(3)));
        const e = sAmb(clamp(u / 650)), sc = 1 + (sMax - 1) * e;
        marca.style.transformOrigin = (cx - r0.left).toFixed(2) + 'px ' + (cy - r0.top).toFixed(2) + 'px';
        marca.style.transform = 'translate(' + ((innerWidth / 2 - cx) * e).toFixed(2) + 'px,' + ((innerHeight / 2 - cy) * e).toFixed(2) + 'px) scale(' + sc.toFixed(4) + ')';
        panel.style.opacity = clamp((u - 500) / 150).toFixed(3);
        if (u >= 650) { panel.style.opacity = '1'; if (bar) bar.style.opacity = ''; pag = 1; desde = -1e9; pasar(fin); t1 = performance.now(); }
        requestAnimationFrame(paso); return;
      }
      // Hoy ya está debajo: el plano se va en 250 ms, rápido al principio (la maqueta dejaba Hoy teñido 0,3 s)
      const v = clamp((performance.now() - t1) / 250); panel.style.opacity = (1 - sFin(v)).toFixed(3);
      if (v < 1) requestAnimationFrame(paso); else { panel.remove(); saliendo = false; }
    };
    requestAnimationFrame(paso);
  }

  document.addEventListener('click', e => {
    const b = e.target && e.target.closest ? e.target.closest('#view section.th [data-action]') : null; if (!b || b.__v8pasa) return;
    const a = b.dataset.action;
    if (saliendo) { e.preventDefault(); e.stopImmediatePropagation(); return; } // un segundo toque no hace nada
    if (a === 'th-sig') {
      e.preventDefault(); e.stopImmediatePropagation();
      if (pag === 2) return;
      const rv = document.getElementById('revealNum');
      if (rv && rv.querySelector('.reel') && !RM()) { rv._rid = (rv._rid || 0) + 1; rv.textContent = typeof hrs === 'function' ? hrs(+rv.dataset.roll) : rv.textContent; return; } // solo lo deja en su cifra
      ir(2); return;
    }
    if (a === 'onb-back' && pag === 2) { e.preventDefault(); e.stopImmediatePropagation(); ir(1); return; }
    if (a === 'onb-finish') { e.preventDefault(); e.stopImmediatePropagation(); if (pag === 2 && prog() * D >= 600) salir(b.closest('section.th'), b); }
  }, true);

  function run(){
    const s = sec();
    document.body.classList.toggle('th-on', !!s);
    if (!s) { if (visto && !saliendo) { pag = 1; desde = -1e9; } visto = false; M = null; return; }
    if (!visto) { pag = 1; desde = -1e9; } // se llega desde la pregunta de la semana: página uno
    visto = true;
    if (!armar(s)) return;
    medir(s);
    pintar(s, prog() * D);
    if ((pag === 2 && prog() < 1) || (pag === 1 && prog() > 0)) bucle();
  }
  (window.__v8runs = window.__v8runs || []).push(run); // 06-render-al-momento.js lo corre al terminar render()
  new MutationObserver(() => { const s = sec(); if ((s && !s.dataset.th) || (!s && document.body.classList.contains('th-on'))) requestAnimationFrame(run); }).observe(document.body, { childList: true, subtree: true });
  addEventListener('resize', () => { const s = sec(); if (s && s.dataset.th) { medir(s); pintar(s, prog() * D); } });
  run();
})();
