// Ajustes · «Vidrio, agrupado» (tanda 2, 12 nov). Se carga después de la maqueta final y de ajustes-estilo.css + ajustes-agrupado.css.
// Reacomoda NODOS REALES de la app; no cambia lo que hace cada cosa:
//  · las filas de Ajustes (button.door que pinta vSettings) se reparten en cuatro grupos;
//  · lo de «Tus datos» y «Ver el recorrido otra vez» sale del HTML que pinta shMore() (la app lo pinta; se toma sin abrir la hoja);
//    los botones conservan su data-action y los atiende el mismo manejador de la app (backup, csv, restore, tour, reset, cal-off);
//  · la fila «Más» (data-action=more) queda en «Ayuda» con el nombre «Datos de ejemplo» (el título que ya existe, t('set_demo_h'))
//    y abre la misma hoja de shMore() con solo el párrafo y los 7 ejemplos: sin el título «Más» y sin «Tus datos» (el «Atrás» de abajo se queda, 13 nov);
//  · el dibujo de las llaves se esconde (ajustes-agrupado.css).
// Textos nuevos: SOLO «Tus números», «La app» y «Ayuda» (Wil los vota uno por uno). En inglés no existen todavía: con la app en inglés
// quedan en español (en la app irían al diccionario I18N en los dos idiomas, regla 7).
(() => {
  const NUEVO = { num: 'Tus números', app: 'La app', ayuda: 'Ayuda' };
  const shMoreApp = shMore;
  // el HTML de «Más» que pinta la app en este momento (con S.demo, SY y CAL de ahora), sin abrir nada
  function htmlMas() { const o = openSheet; let h = ''; openSheet = html => { h = html; }; try { shMoreApp(); } finally { openSheet = o; } return h; }
  const parse = h => { const tp = document.createElement('template'); tp.innerHTML = h; return tp.content; };
  // «Datos de ejemplo»: la hoja de shMore() con solo el título de los ejemplos, su párrafo y la lista
  function soloEjemplos(h) {
    const c = parse(h); const h3s = [...c.querySelectorAll('h3')];
    h3s[0].remove();                                            // «Más»
    const dh = h3s[1]; dh.removeAttribute('style');             // «Datos de ejemplo» (sin el margin-top de en medio de la hoja)
    const lista = c.querySelector('.demo-list'); let n = lista.nextSibling;
    while (n) { const s = n.nextSibling; if (!(n.classList && n.classList.contains('set-back'))) n.remove(); n = s; }   // fuera «Tus datos», sus botones, el recorrido y «Borrar todo» (subieron a Ajustes). El «Atrás» de abajo SE QUEDA (hilo de diseño, 13 nov: las hojas de Ajustes lo llevan al final, spec 6l T4b)
    const d = document.createElement('div'); d.appendChild(c); return d.innerHTML;
  }
  shMore = function () {
    const o = openSheet;
    openSheet = function (html, re, fo, nm) { openSheet = o; return o.call(this, soloEjemplos(html), { k: 'more', f: shMore }, fo, nm); };
    try { shMoreApp(); } finally { openSheet = o; }
  };
  const rotulo = txt => { const h = document.createElement('h2'); h.className = 'aj-rot'; h.textContent = txt; return h; };
  const grupo = (g, rot) => { const s = document.createElement('section'); s.className = 'aj-grupo'; s.dataset.g = g; s.appendChild(rot); const f = document.createElement('div'); f.className = 'aj-filas'; s.appendChild(f); return [s, f]; };
  function agrupar() {
    const scr = document.querySelector('#view .set-scr'); if (!scr || scr.dataset.aj) return; scr.dataset.aj = '1';
    const filas = scr.querySelector('.doors.set-rows'); if (!filas) return;
    const k = x => filas.querySelector(`.door[data-action=set-f][data-k="${x}"]`), a = x => filas.querySelector(`.door[data-action="${x}"]`);
    const mas = parse(htmlMas());
    const datosH = [...mas.querySelectorAll('h3')][2];          // «Tus datos»
    const datosP = datosH.nextElementSibling;                   // su frase
    const btn = x => mas.querySelector(`[data-action="${x}"]`);
    const accion = b => { if (!b) return null; b.classList.add('aj-accion'); return b; };
    const [gNum, fNum] = grupo('num', rotulo(NUEVO.num));
    [k('sal'), k('pay'), k('hrs'), k('ess'), k('fund')].forEach(x => x && fNum.appendChild(x));
    const [gApp, fApp] = grupo('app', rotulo(NUEVO.app));
    [k('name'), k('lang'), k('theme'), a('cur-sheet')].forEach(x => x && fApp.appendChild(x));
    const rotDatos = rotulo(datosH.textContent); const [gDat, fDat] = grupo('datos', rotDatos);
    datosP.classList.add('aj-frase'); gDat.insertBefore(datosP, fDat);
    [a('sync-sheet'), accion(btn('backup')), accion(btn('csv')), accion(btn('restore')), accion(btn('cal-off'))].forEach(x => x && fDat.appendChild(x));
    const borrar = btn('reset'); if (borrar) { borrar.classList.add('aj-borrar'); gDat.appendChild(borrar); }
    const [gAy, fAy] = grupo('ayuda', rotulo(NUEVO.ayuda));
    const ej = a('more'); if (ej) { const dl = ej.querySelector('.dl'); dl.textContent = t('set_demo_h'); }
    [accion(btn('tour')), ej, a('fb-sheet')].forEach(x => x && fAy.appendChild(x));
    [...filas.children].forEach(x => fApp.appendChild(x));    // si la app pinta una fila que no está en la lista, no se pierde: va al final de «La app»
    filas.replaceWith(gNum, gApp, gDat, gAy);
    document.documentElement.dataset.ajustes = 'agrupado';
  }
  agrupar();
  new MutationObserver(agrupar).observe(document.querySelector('#view'), { childList: true, subtree: true });
})();
