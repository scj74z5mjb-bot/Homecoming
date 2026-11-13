/* v8 (rama de construcción) · spec 6v8.2 y fila 1: en Tu plata «Lo que te queda» y su monto pasan de #mnTop a la franja.
   El paso del recorrido «Lo que te queda» (ct_mn1) iluminaba #mnTop, que ya no los tiene. Ese paso ilumina la franja
   (#mnTop queda de respaldo, como alt, si no hay franja). No cambia textos, orden ni cuántos pasos hay. Lo mide pruebas/v8/recorrido.cjs
   (lo iluminado en cada paso trae lo que traía en la 7.114). */
(function(){
  if (typeof TIPS !== 'object' || typeof TIPS.savings !== 'function') return;
  const orig = TIPS.savings;
  TIPS.savings = function(){
    const L = orig.apply(this, arguments);
    // startTour vuelve a pintar la pestaña antes de leer los pasos: la franja todavía no está; #mnTop sirve de alt mientras tanto
    return L.map(x => x && x.t === 'ct_mn1_t' && x.sel === '#mnTop' ? Object.assign({}, x, { sel: '#view .cr-franja', alt: '#mnTop' }) : x);
  };
})();
