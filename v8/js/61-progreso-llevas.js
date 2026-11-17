/* spec 6v8.31 (fila 41, P045 y P127; Wil 17 nov, tarjeta de 04:29:42Z): Progreso, «Lo que llevás, sin stickers».
   Sale de la maqueta de Diseño (semana-16nov/progreso/maqueta/reac.js, ordenada(), con data-reac-stk="sin"): las dos filas sueltas del final,
   «Tus logros» (#stkCard) e «Historial de pagos» (#paysRow), suben juntas en una tarjeta, arriba de todo en la hoja de Progreso. No pinta nada
   nuevo: mueve los nodos que la app ya dibujó (mismo texto, mismos data-action, mismo id: el recorrido sigue iluminando #stkCard). Sin tira de
   stickers (6w.1 y 6w.8 siguen). La forma está en v8/css/57-progreso-llevas.css, que solo vale con la clase html.v8-fila41 que pone esta capa.
   Las pruebas la apagan con window.__v8Llevas41 = false (pruebas/v8/llevas41.cjs: la pantalla de antes, y MUTANTE=1). */
(function(){
  if (typeof render !== 'function') return;
  const H = document.documentElement, q = (s, r) => (r || document).querySelector(s);
  function correr(){
    if (window.__v8Llevas41 === false) { H.classList.remove('v8-fila41'); return; }
    H.classList.add('v8-fila41');
    const hoja = q('#view .cr-hoja'), t0 = typeof tab !== 'undefined' ? tab : null;
    if (!hoja || t0 !== 'progress' || !q('#view #jarHero') || hoja.dataset.llevas) return;
    hoja.dataset.llevas = '1';
    const sc = q('#stkCard', hoja); if (!sc || !q('.door[data-action=album]', sc)) return;
    sc.classList.add('card', 'v8-logros'); hoja.prepend(sc);                    // 1 · «Tus logros», arriba de todo, como tarjeta
    const pr = q('#paysRow', hoja); if (pr) { pr.classList.add('v8-hist'); sc.appendChild(pr); }   // 2 · «Historial de pagos», segunda fila de la tarjeta
  }
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
  // por si la pestaña se arma sin pasar por render() (como en la maqueta)
  new MutationObserver(() => { const h = q('#view .cr-hoja'); if (h && !h.dataset.llevas && window.__v8Llevas41 !== false) correr(); }).observe(document.body, { childList: true, subtree: true });
  correr();
})();
