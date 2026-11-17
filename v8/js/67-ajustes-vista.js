/* Ajustes «Tus números a la vista» (spec 6v8.40, PASE fila 45; Wil 17 nov, tarjeta de 13:45:12Z y «hazlo de una vez», 22:32:07Z).
   Copia de la maqueta probada de Diseño (semana-16nov/ajustes/maqueta/reac.js, rama «numeros-a-la-vista», con «parejo»:
   lo que te llega al mes del mismo tamaño que los otros datos). Corre después de 12-ajustes-grupos.js, sobre los grupos que esa capa armó.
   No escribe cifras: los datos son los nodos .val que la app pintó (setVal). Frases: t('aj_num'), t('aj_app'), t('set_data'), t('aj_help'),
   t('ob_back'); ninguna nueva. No reescribe funciones de la app: cada dato y cada fila son los botones de la app (mismo data-action y manejador).
   La pantalla de un grupo se abre con openSheet() y el nombre «settings:<grupo>» (pantalla completa con «‹ Atrás», como «Moneda»).
   window.__v8AjVista = false la apaga (solo para pruebas: la Ajustes de la fila 24). */
(function () {
  const H = document.documentElement;
  const q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const ROT = { num: 'aj_num', app: 'aj_app', datos: 'set_data', ayuda: 'aj_help' };
  if (typeof openSheet !== 'function' || typeof t !== 'function') return;
  const prendida = () => window.__v8AjVista !== false;
  function marcar() { if (prendida()) { H.dataset.reac = 'numeros-a-la-vista'; H.dataset.reacSal = 'parejo'; } else { delete H.dataset.reac; delete H.dataset.reacSal; } }

  // orden del bloque: la plata (lo que llega; lo básico y el ahorro), el tiempo (horas), y vos (día de pago y nombre)
  const ORDEN = [['sal', 'ancho'], ['ess', 'izq'], ['fund', 'der'], ['hrs', 'ancho'], ['pay', 'izq'], ['name', 'der']];
  function htmlGrupo(key) {
    const c = q('#view #ajCuerpo-' + key); if (!c) return '';
    const d = c.cloneNode(true); d.hidden = false; d.removeAttribute('id'); d.className = 'aj-cuerpo reac-pant'; d.dataset.g = key;
    return '<h3>' + esc(t(ROT[key])) + '</h3>' + d.outerHTML + '<div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">' + esc(t('ob_back')) + '</button></div>';
  }
  function abrirGrupo(key) { const h = htmlGrupo(key); if (h) openSheet(h, { k: 'settings:' + key, f: () => abrirGrupo(key) }); }
  function aLaVista(scr) {
    const gNum = q('.aj-grupo[data-g="num"]', scr), fNum = gNum && q('.aj-filas', gNum); if (!fNum) return;
    if (!scr.dataset.reacV) {
      scr.dataset.reacV = '1';
      ORDEN.forEach(([k, lado], i) => { const b = q('.door[data-action="set-f"][data-k="' + k + '"]', scr); if (!b) return;
        b.classList.add('reac-dato', 'reac-' + lado); if (i >= ORDEN.length - 2) b.classList.add('reac-fin'); if (i === ORDEN.length - 1) b.classList.add('reac-ultima'); fNum.appendChild(b); });
      // «Tus números»: rótulo, no botón (el botón de la fila 24 queda en la página, escondido)
      const h = q('.aj-rot', gNum), b = h && q('.aj-cab', h); if (b) { b.hidden = true; const s = document.createElement('span'); s.className = 'reac-rot'; s.textContent = b.textContent; h.appendChild(s); }
      const c = q('.aj-cuerpo', gNum); if (c) c.hidden = false;
      // los otros tres: el botón del grupo pasa a abrir su pantalla (copia sin el manejador de abrir y cerrar)
      qa('.aj-grupo:not([data-g="num"])', scr).forEach(g => { const b0 = q('.aj-cab', g); if (!b0) return;
        const b1 = b0.cloneNode(true);
        b1.removeAttribute('aria-expanded'); b1.removeAttribute('aria-controls'); b1.classList.add('reac-ir'); b1.addEventListener('click', () => abrirGrupo(g.dataset.g)); b0.replaceWith(b1); });
    }
    medir(scr);
  }
  // un dato que no cabe en media columna hace que la pareja se apile (desde 360 px: dos columnas; bajo 360 px: una casilla por renglón, ver el CSS)
  function medir(scr) {
    const f = q('.aj-grupo[data-g="num"] .aj-filas', scr); if (!f) return;
    const cinco = ['ess', 'fund', 'hrs', 'pay', 'name'].map(k => q('.door[data-k="' + k + '"]', f)).filter(Boolean);
    cinco.forEach(e => e.classList.remove('reac-larga', 'reac-apilada'));
    if (matchMedia('(max-width:359px)').matches) return; // bajo 360 px las seis van con el dato debajo del rótulo (CSS), sin excepciones
    [['ess', 'fund'], ['pay', 'name']].forEach(par => { const [a, b] = par.map(k => q('.door[data-k="' + k + '"]', f)); if (!a || !b) return;
      const largo = e => { const v = q('.val', e), d = q('.dl', e); return !!v && !!d && (v.getBoundingClientRect().height > 30 || v.scrollWidth > v.clientWidth + 1 || d.getBoundingClientRect().height > 22); };
      if (largo(a) || largo(b)) { a.classList.add('reac-apilada'); b.classList.add('reac-apilada'); } });
  }

  let lock = false;
  function correr() {
    if (lock) return; marcar(); if (!prendida()) return;
    const scr = q('#view .set-scr[data-aj]'); if (!scr || !q('.aj-grupo[data-pleg]', scr)) return;
    lock = true; try { aLaVista(scr); } finally { lock = false; }
  }
  (window.__v8runs = window.__v8runs || []).push(correr);
  new MutationObserver(() => { if (!lock) correr(); }).observe(document.querySelector('#view'), { childList: true, subtree: true });
  addEventListener('resize', () => { const s = q('#view .set-scr[data-reac-v]'); if (s && prendida()) { lock = true; try { medir(s); } finally { lock = false; } } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(correr);
  correr();
})();
