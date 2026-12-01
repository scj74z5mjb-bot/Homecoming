/* Tanda 5 · reacomodo de «Ajustes» · maqueta (14 nov 2026). Se inyecta encima de la v8 real, después de v8/js/12-ajustes-grupos.js.
   No escribe cifras: los datos son los nodos .val que la app pintó con setVal(k) (money(), hoursW(), el día de pago, el nombre con esc()).
   Frases: todas del diccionario. t('aj_num'), t('aj_app'), t('set_data'), t('aj_help'), t('ob_back') y t('demo_'+S.demo) (el nombre del ejemplo cargado,
   el mismo que la hoja «Datos de ejemplo» marca con ✓). Ninguna frase nueva.
   <html data-reac="ajustes-una-vez">    «Cada cosa una vez»: los cuatro grupos de la fila 22, cada fila con su dato, filas parejas, y sale «Ver el recorrido otra vez».
   <html data-reac="numeros-a-la-vista"> «Tus números a la vista»: arriba el bloque con los seis datos; debajo tres filas que abren la pantalla de su grupo.
   Sin data-reac no hace nada. No reescribe funciones de la app: las filas son los botones de la app (mismo data-action, mismo manejador).
   La pantalla de un grupo se abre con openSheet() de la app y el nombre de pantalla «settings», que ya está en PANT (pantalla completa con «‹ Atrás»);
   su contenido es una copia de los nodos que 12-ajustes-grupos.js ya armó (quedan escondidos en Ajustes).
   Variante <html data-reac="numeros-a-la-vista" data-reac-pref="vista"> (pedida por el hilo de diseño, 14 nov 09:38Z): «Preferencias» no es pantalla;
   Idioma, Tema y Moneda quedan en Ajustes con su dato, debajo del bloque, y abren su hoja de hoy; quedan dos puertas («Tus datos» y «Ayuda»),
   sus pantallas llevan un solo «Atrás» (el de arriba), y bajo 360 px las cinco casillas chicas del bloque van todas con el dato debajo. */
(function () {
  const H = document.documentElement, P = () => H.dataset.reac;
  const q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const ROT = { num: 'aj_num', app: 'aj_app', datos: 'set_data', ayuda: 'aj_help' };
  const PV = () => H.dataset.reacPref === 'vista';
  if (typeof openSheet !== 'function' || typeof t !== 'function') return;

  // ---------------------------------------------------------------- «Cada cosa una vez»
  function unaVez(scr) {
    // «Datos de ejemplo» enseña cuál está cargado (t('demo_'+S.demo)); con datos propios no enseña nada
    const ej = q('.aj-filas > .door[data-action="more"]', scr); if (!ej) return;
    const txt = S.demo && typeof DEMOS !== 'undefined' && DEMOS.includes(S.demo) ? t('demo_' + S.demo) : '';
    let v = q('.val', ej);
    if (txt) { if (!v) { v = document.createElement('span'); v.className = 'val reac-val'; ej.insertBefore(v, q('.chev', ej)); ej.classList.add('wrapv'); } if (v.textContent !== txt) v.textContent = txt; }
    else if (v) v.remove();
  }

  // ---------------------------------------------------------------- «Tus números a la vista»
  // orden del bloque: la plata (lo que llega; lo básico y el ahorro), el tiempo (horas), y vos (día de pago y nombre)
  const ORDEN = [['sal', 'ancho'], ['ess', 'izq'], ['fund', 'der'], ['hrs', 'ancho'], ['pay', 'izq'], ['name', 'der']];
  function htmlGrupo(key) {
    const c = q('#view #ajCuerpo-' + key); if (!c) return '';
    const d = c.cloneNode(true); d.hidden = false; d.removeAttribute('id'); d.className = 'aj-cuerpo reac-pant'; d.dataset.g = key;
    return '<h3>' + esc(t(ROT[key])) + '</h3>' + d.outerHTML + (PV() ? '' : '<div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">' + t('ob_back') + '</button></div>');
  }
  function abrirGrupo(key) { const h = htmlGrupo(key); if (h) openSheet(h, { k: 'settings:' + key, f: () => abrirGrupo(key) }); }
  function aLaVista(scr) {
    const gNum = q('.aj-grupo[data-g="num"]', scr), fNum = gNum && q('.aj-filas', gNum); if (!fNum) return;
    if (!scr.dataset.reacV) {
      scr.dataset.reacV = '1';
      ORDEN.forEach(([k, lado], i) => { const b = q('.door[data-action="set-f"][data-k="' + k + '"]', scr); if (!b) return;
        b.classList.add('reac-dato', 'reac-' + lado); if (i >= ORDEN.length - 2) b.classList.add('reac-fin'); if (i === ORDEN.length - 1) b.classList.add('reac-ultima'); fNum.appendChild(b); });
      // «Tus números»: rótulo, no botón (el botón de la v8 queda en la página, escondido)
      const h = q('.aj-rot', gNum), b = q('.aj-cab', h); if (b) { b.hidden = true; const s = document.createElement('span'); s.className = 'reac-rot'; s.textContent = b.textContent; h.appendChild(s); }
      const c = q('.aj-cuerpo', gNum); if (c) c.hidden = false;
      // los otros tres: el botón del grupo pasa a abrir su pantalla (copia sin el manejador de abrir y cerrar)
      qa('.aj-grupo:not([data-g="num"])', scr).forEach(g => { const b0 = q('.aj-cab', g); if (!b0) return;
        if (PV() && g.dataset.g === 'app') { b0.hidden = true; const c = q('.aj-cuerpo', g); if (c) c.hidden = false; g.classList.add('reac-pref'); return; } // variante: las tres filas de «Preferencias» quedan a la vista (el botón del grupo, escondido)
        const b1 = b0.cloneNode(true);
        b1.removeAttribute('aria-expanded'); b1.removeAttribute('aria-controls'); b1.classList.add('reac-ir'); b1.addEventListener('click', () => abrirGrupo(g.dataset.g)); b0.replaceWith(b1); });
    }
    medir(scr);
  }
  // «lo que te llega» encoge hasta caber en un renglón; un dato que no cabe en media columna hace que la pareja se apile
  // (desde 360 px: dos columnas; bajo 360 px: filas de un renglón, ver reac.css)
  function medir(scr) {
    const f = q('.aj-grupo[data-g="num"] .aj-filas', scr); if (!f) return;
    const sal = q('.door[data-k="sal"]', f);
    if (sal) { const v = q('.val', sal); sal.classList.remove('reac-chico'); v.style.fontSize = ''; const cabe = () => v.scrollWidth <= v.clientWidth + 0.5; let fs = parseFloat(getComputedStyle(v).fontSize) || 68; // 68, o 36 bajo 360 px (reac.css)
      while (fs > 36 && !cabe()) { fs -= 2; v.style.fontSize = fs + 'px'; }                       // la regla del dato grande: de 2 en 2 hasta 36
      if (!cabe()) { v.style.fontSize = '28px'; if (!cabe()) { v.style.fontSize = ''; sal.classList.add('reac-chico'); } } }
    const cinco = ['ess', 'fund', 'hrs', 'pay', 'name'].map(k => q('.door[data-k="' + k + '"]', f)).filter(Boolean);
    cinco.forEach(e => e.classList.remove('reac-larga', 'reac-apilada'));
    if (matchMedia('(max-width:359px)').matches && PV()) return; // variante: bajo 360 px las cinco van con el dato debajo (reac.css), sin excepciones
    if (matchMedia('(max-width:359px)').matches) { // filas de un renglón: la que no cabe (el rótulo se parte o el dato no entra) baja el dato
      cinco.forEach(e => { const v = q('.val', e), d = q('.dl', e); if (d.getBoundingClientRect().height > 22 || v.getBoundingClientRect().height > 30 || d.getBoundingClientRect().width < 8) e.classList.add('reac-larga'); }); return; }
    [['ess', 'fund'], ['pay', 'name']].forEach(par => { const [a, b] = par.map(k => q('.door[data-k="' + k + '"]', f)); if (!a || !b) return;
      a.classList.remove('reac-apilada'); b.classList.remove('reac-apilada');
      const largo = e => { const v = q('.val', e), d = q('.dl', e); return v.getBoundingClientRect().height > 30 || v.scrollWidth > v.clientWidth + 1 || d.getBoundingClientRect().height > 22; };
      if (largo(a) || largo(b)) { a.classList.add('reac-apilada'); b.classList.add('reac-apilada'); } });
  }

  let lock = false;
  function correr() {
    if (lock) return; const p = P(); if (!p) return;
    const scr = q('#view .set-scr[data-aj]'); if (!scr || !q('.aj-grupo[data-pleg]', scr)) return;
    lock = true; try { if (p === 'ajustes-una-vez') unaVez(scr); else if (p === 'numeros-a-la-vista') aLaVista(scr); } finally { lock = false; }
  }
  (window.__v8runs = window.__v8runs || []).push(correr);
  new MutationObserver(() => { if (!lock) correr(); }).observe(document.querySelector('#view'), { childList: true, subtree: true });
  addEventListener('resize', () => { const s = q('#view .set-scr[data-reac-v]'); if (s && P() === 'numeros-a-la-vista') { lock = true; try { medir(s); } finally { lock = false; } } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(correr);
  correr();
})();
