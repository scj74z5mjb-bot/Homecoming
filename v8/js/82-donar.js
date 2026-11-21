/* Forma de donar: la línea «Hecho con amor · Comprame un cafecito» al pie de Ajustes y la hoja que abre (spec 6v8.52).
   Wil, 18 nov (UTC): tarjeta «Al pie de Ajustes» (03:57:36Z); mensaje de las 04:41:03Z: «quitemos el sinpe, la verdad voy a poner ko-fi y listo»;
   tarjeta de los textos, «Con la frase» (04:41:25Z); tarjeta «En el código» (05:41:49Z); tarjeta «Aprobar, con dar las gracias» (05:41:57Z),
   que aprueba «Abrir Ko-fi» / «Open Ko-fi». El enlace es el que Wil mandó a las 05:04:29Z: la página pública de Ko-fi de la app.
   · El enlace va escrito aquí, por el voto «En el código». No hay marcador ni paso al publicar.
   · Aquí no entra nada que escriba el usuario; el enlace pasa por esc() igual (regla 6). La capa no guarda nada.
   · Frases ES/EN (regla 7): dn_love, dn_link, dn_hint, dn_kofi. «Atrás» (ob_back) ya existe. La línea son dos frases enteras y un punto
     de adorno; no se arma una frase por pedazos.
   · No reescribe funciones de la app.
   · La capa 82 va después de 67-ajustes-vista.js. */
(function () {
  if (typeof openSheet !== 'function' || typeof t !== 'function' || typeof esc !== 'function') return;
  const KOFI = 'https://ko-fi.com/homecomingcr';
  const PIE = 31;   // px: del borde de abajo de la pantalla a la CAJA de la línea, cuando Ajustes no la llena. La caja lleva 13 px de relleno abajo, así que el texto queda a 44 px (el CSS le suma el área segura del iPhone)
  try {
    Object.assign(I18N.es, { dn_love: 'Hecho con amor', dn_link: 'Comprame un cafecito', dn_hint: 'Solo si querés y podés.', dn_kofi: 'Abrir Ko-fi' });
    Object.assign(I18N.en, { dn_love: 'Made with love', dn_link: 'Buy me a cafecito', dn_hint: 'Only if you want to and can afford it.', dn_kofi: 'Open Ko-fi' });
  } catch (e) {}

  const q = (s, r) => (r || document).querySelector(s);
  // la línea: última cosa de Ajustes. Si Ajustes no llena la pantalla, baja hasta PIE px del borde; si la llena, queda con el margen de arriba del CSS debajo de «Ayuda».
  // 6v8.52 g punto 3 («Nunca cortada», Wil 21 nov 16:54:20Z): al llegar (la página arriba), el renglón se ve entero y termina AIRE px o más
  // por encima del área segura; si no, la línea baja hasta que su caja empieza en el borde de abajo. El área segura sale del relleno de abajo
  // de la línea (13 px + el área, 70-donar.css), sin meter nada en la página.
  const AIRE = 16;
  function colocar(p) {
    p.style.marginTop = '';
    const falta = innerHeight - PIE - (p.getBoundingClientRect().bottom + scrollY);
    if (falta > 0.5) p.style.marginTop = ((parseFloat(getComputedStyle(p).marginTop) || 0) + falta) + 'px';
    const a = q('.dn-amor', p); if (!a) return;
    const area = Math.max(0, (parseFloat(getComputedStyle(p).paddingBottom) || 0) - 13), ra = a.getBoundingClientRect();
    const ini = ra.top + scrollY, fin = ra.bottom + scrollY, top = p.getBoundingClientRect().top + scrollY;
    if (ini < innerHeight && fin > innerHeight - area - AIRE) p.style.marginTop = ((parseFloat(getComputedStyle(p).marginTop) || 0) + (innerHeight - top)) + 'px';
  }
  function linea() {
    const scr = q('#view .set-scr[data-aj]'); if (!scr) return;
    let p = q('.dn-pie', scr);
    if (!p) { p = document.createElement('p'); p.className = 'dn-pie';
      p.innerHTML = '<span class="dn-amor"></span><span aria-hidden="true"> · </span><button type="button" class="dn-link" data-action="dn-open"></button>'; }
    if (scr.lastElementChild !== p) scr.appendChild(p);
    const a = q('.dn-amor', p), b = q('.dn-link', p);
    if (a.textContent !== t('dn_love')) a.textContent = t('dn_love');
    if (b.textContent !== t('dn_link')) b.textContent = t('dn_link');
    colocar(p);
  }

  function hoja() {
    openSheet(`<h3>${esc(t('dn_link'))}</h3><p class="hint dn-frase">${esc(t('dn_hint'))}</p>
      <div class="dn-filas"><a class="dn-fila" href="${esc(KOFI)}" target="_blank" rel="noopener noreferrer"><span class="dn-acc">${esc(t('dn_kofi'))}</span><span class="dn-chev" aria-hidden="true">›</span></a></div>
      <div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">${esc(t('ob_back'))}</button></div>`, { k: 'donar', f: hoja });
  }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-action="dn-open"]'); if (b) hoja(); });

  let lock = false;
  const correr = () => { if (lock) return; lock = true; try { linea(); } catch (e) { setTimeout(() => { throw e; }); } finally { lock = false; } };
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
  new MutationObserver(() => { const scr = q('#view .set-scr[data-aj]'); if (scr && (scr.lastElementChild === null || !scr.lastElementChild.classList.contains('dn-pie'))) correr(); })
    .observe(document.body, { childList: true, subtree: true });
  // 6v8.52 g punto 4: un cambio de solo el alto (la barra de Safari al deslizar) no mueve la línea; un cambio de ancho, o un resize sin cambio
  // (el que manda la capa de «Lo que viene» para pedir que se coloque otra vez, 6v8.48 punto 5), sí.
  let vw = innerWidth, vh = innerHeight;
  addEventListener('resize', () => { const soloAlto = innerWidth === vw && innerHeight !== vh; vw = innerWidth; vh = innerHeight; if (!soloAlto) correr(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(correr);
  correr();
})();
