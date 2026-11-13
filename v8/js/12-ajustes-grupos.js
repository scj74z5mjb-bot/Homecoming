/* Ajustes agrupado, con grupos que se abren y se cierran (spec 6v8.1 filas 24 y 25; Wil 13 nov 01:45:08Z, tarjetas 01:57:40Z,
   01:57:44Z, 01:59:11Z y 01:45:37Z). Copia de la maqueta probada del hilo de diseño (tanda2/ajustes/ajustes-agrupado.js y
   plegable.js, MEDIDAS-ajustes.md «Grupos que se abren»), con los rótulos en el diccionario (regla 7).
   Reacomoda los nodos reales de la app; cada botón conserva su data-action y lo atiende el mismo manejador:
    · las filas de Ajustes (vSettings) se reparten en cuatro grupos;
    · lo de «Tus datos» y «Ver el recorrido otra vez» sale del HTML que pinta shMore(), sin abrir la hoja;
    · la fila «Más» queda en «Ayuda» con el nombre «Datos de ejemplo» (set_demo_h) y abre solo los ejemplos y «Atrás»;
    · el rótulo de cada grupo es un botón dentro del h2 (aria-expanded, aria-controls); al entrar, solo «Tus números» abierto;
      mientras dura la visita (el mismo objeto setScr de la app) lo abierto se respeta. */
(function(){
  if (typeof vSettings !== 'function' || typeof shMore !== 'function') return;
  Object.assign(I18N.es, { aj_num:'Tus números', aj_app:'Preferencias', aj_help:'Ayuda',
    set_demo_hint_own:'Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», en Ajustes. Con «Restaurar un respaldo» volvés a lo tuyo.' });
  Object.assign(I18N.en, { aj_num:'Your numbers', aj_app:'Preferences', aj_help:'Help',
    set_demo_hint_own:'Loading a sample replaces your data: first tap “Download backup”, in Settings. With “Restore a backup” you get yours back.' });
  const ROT = { num:'aj_num', app:'aj_app', datos:'set_data', ayuda:'aj_help' };

  const shMoreApp = shMore;
  // el HTML de «Más» que pinta la app en este momento, sin abrir nada
  function htmlMas(){ const o = openSheet; let h = ''; openSheet = html => { h = html; }; try { shMoreApp(); } finally { openSheet = o; } return h; }
  const parse = h => { const tp = document.createElement('template'); tp.innerHTML = h; return tp.content; };
  // «Datos de ejemplo»: la hoja de shMore() con su título, su frase, los ejemplos y el «Atrás» de abajo
  function soloEjemplos(h){
    const c = parse(h), h3s = [...c.querySelectorAll('h3')];
    h3s[0].remove(); h3s[1].removeAttribute('style');
    let n = c.querySelector('.demo-list').nextSibling;
    while (n) { const s = n.nextSibling; if (!(n.classList && n.classList.contains('set-back'))) n.remove(); n = s; }
    const d = document.createElement('div'); d.appendChild(c); return d.innerHTML;
  }
  shMore = function(){
    let enPantalla = false; try { enPantalla = !!setScr; } catch (e) {}
    if (!enPantalla) return shMoreApp();   // Ajustes como hoja (bienvenida, Armá tu plan): no se alcanza en la 7.114; queda como estaba
    const o = openSheet;
    openSheet = function(html, re, fo, nm){ openSheet = o; return o.call(this, soloEjemplos(html), { k:'more', f:shMore }, fo, nm); };
    try { shMoreApp(); } finally { openSheet = o; }
  };

  const rotulo = k => { const h = document.createElement('h2'); h.className = 'aj-rot'; h.textContent = t(ROT[k]); return h; };
  const grupo = k => { const s = document.createElement('section'); s.className = 'aj-grupo'; s.dataset.g = k; s.appendChild(rotulo(k)); const f = document.createElement('div'); f.className = 'aj-filas'; s.appendChild(f); return [s, f]; };
  function agrupar(){
    const scr = document.querySelector('#view .set-scr'); if (!scr || scr.dataset.aj) return;
    const filas = scr.querySelector('.doors.set-rows'); if (!filas) return; scr.dataset.aj = '1';
    const k = x => filas.querySelector(`.door[data-action=set-f][data-k="${x}"]`), a = x => filas.querySelector(`.door[data-action="${x}"]`);
    const mas = parse(htmlMas());
    const datosP = [...mas.querySelectorAll('h3')][2].nextElementSibling;   // la frase de «Tus datos»
    const btn = x => mas.querySelector(`[data-action="${x}"]`);
    const accion = b => { if (!b) return null; b.classList.add('aj-accion'); return b; };
    const [gNum, fNum] = grupo('num');
    [k('sal'), k('pay'), k('hrs'), k('ess'), k('fund')].forEach(x => x && fNum.appendChild(x));
    const [gApp, fApp] = grupo('app');
    [k('name'), k('lang'), k('theme'), a('cur-sheet')].forEach(x => x && fApp.appendChild(x));
    const [gDat, fDat] = grupo('datos');
    datosP.classList.add('aj-frase'); gDat.insertBefore(datosP, fDat);
    [a('sync-sheet'), accion(btn('backup')), accion(btn('csv')), accion(btn('restore')), accion(btn('cal-off'))].forEach(x => x && fDat.appendChild(x));
    const borrar = btn('reset'); if (borrar) { borrar.classList.add('aj-borrar'); gDat.appendChild(borrar); }
    const [gAy, fAy] = grupo('ayuda');
    const ej = a('more'); if (ej) ej.querySelector('.dl').textContent = t('set_demo_h');
    [accion(btn('tour')), ej, a('fb-sheet')].forEach(x => x && fAy.appendChild(x));
    [...filas.children].forEach(x => fApp.appendChild(x));   // una fila que la app pinte y no esté en la lista no se pierde: va al final de «Preferencias»
    filas.replaceWith(gNum, gApp, gDat, gAy);
    document.documentElement.dataset.ajustes = 'agrupado';
  }

  const ENTRADA = () => window.AJ_ABIERTOS || ['num'];   // AJ_ABIERTOS: solo para pruebas y capturas
  let abiertos = new Set(ENTRADA()), visita = null;
  const visitaActual = () => { try { return setScr; } catch (e) { return null; } };
  function plegar(){
    const v = visitaActual();
    if (v !== visita) { visita = v; if (v) abiertos = new Set(ENTRADA()); }   // visita nueva: vuelve a la forma de entrada
    document.querySelectorAll('#view .aj-grupo').forEach(g => {
      const key = g.dataset.g, h = g.querySelector('.aj-rot'), r = t(ROT[key]);
      if (g.dataset.pleg) { const b = h.querySelector('.aj-cab'); if (b && b.textContent !== r) b.textContent = r; return; }
      g.dataset.pleg = '1';
      const b = document.createElement('button'); b.type = 'button'; b.className = 'aj-cab'; b.id = 'ajCab-' + key;
      b.textContent = r; h.textContent = ''; h.appendChild(b);
      const c = document.createElement('div'); c.className = 'aj-cuerpo'; c.id = 'ajCuerpo-' + key;
      [...g.children].forEach(x => { if (x !== h) c.appendChild(x); }); g.appendChild(c);
      b.setAttribute('aria-controls', c.id);
      const pon = on => { b.setAttribute('aria-expanded', on ? 'true' : 'false'); c.hidden = !on; };
      pon(abiertos.has(key));
      b.addEventListener('click', () => { const abrir = c.hidden; abiertos[abrir ? 'add' : 'delete'](key); if (!abrir) sostener(); pon(abrir); relajar(); });
    });
    document.documentElement.dataset.ajustesPlegable = '1';
  }
  // Cerrar un grupo con la página deslizada hasta abajo la achica y todo saltaría: antes de cerrar, la pantalla guarda su alto
  // (min-height) y lo suelta a medida que la persona desliza hacia arriba. Cuando la app vuelve a pintar Ajustes, desaparece.
  const scr = () => document.querySelector('#view .set-scr');
  function sostener(){ const s = scr(); if (s && !s.style.minHeight) s.style.minHeight = s.getBoundingClientRect().height + 'px'; }
  function relajar(){ const s = scr(); if (!s || !s.style.minHeight) return; const sobra = document.documentElement.scrollHeight - (scrollY + innerHeight); if (sobra <= 0) return;
    const m = parseFloat(s.style.minHeight) - sobra; s.style.minHeight = ''; const nat = s.getBoundingClientRect().height; if (m > nat + 0.5) s.style.minHeight = m + 'px'; }
  addEventListener('scroll', relajar, { passive:true });

  const correr = () => { agrupar(); plegar(); };
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
  new MutationObserver(correr).observe(document.querySelector('#view'), { childList:true, subtree:true });
  correr();
})();
