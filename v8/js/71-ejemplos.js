/* «Datos de ejemplo» solo donde prueba Wil (spec 6v8.50; Wil 20 nov 06:48:46Z y 06:50:34Z: «salen de la beta publica, en la que yo voy a
   tener, siempre van a vivir, pero esa la mandamos a otro link dentro del servidor»).
   1. Las dos entradas («Ver con datos de ejemplo» de la bienvenida, onb-demo, y la fila «Datos de ejemplo» de Ajustes, more) salen solo en
      beta-prueba (host beta-prueba--…), localhost y file: (las pruebas). En la beta (beta--…) y en producción se quitan después de cada
      render() y, por si acaso, un toque a onb-demo, more o demo-load no hace nada.
   2. El código de los ejemplos se queda (loadDemo, S.demo, DEMOS): lo usan las pruebas y la galería.
   window.__v8EjHost = 'beta--x.netlify.app' hace como si la app corriera en ese host; window.__v8Ejemplos = false apaga la capa
   (las dos, solo pruebas). */
(function () {
  const apagada = () => window.__v8Ejemplos === false;
  const ACCIONES = ['onb-demo', 'more', 'demo-load'];
  function aqui() {
    if (apagada()) return true;
    const h = String(window.__v8EjHost != null ? window.__v8EjHost : location.hostname || '').toLowerCase();
    const proto = window.__v8EjHost != null ? '' : location.protocol;   // con el host de prueba, nunca file:
    if (proto === 'file:' || h === '' || h === 'localhost' || h === '127.0.0.1') return true;
    return h.indexOf('beta-prueba--') === 0 || h.indexOf('proto-v8-wil--') === 0;   // 6v8.50 punto 6 (Wil 1 dic 21:25:21Z): también el proto de Wil
  }
  window.__v8EjemplosAqui = aqui;   // para las pruebas

  function quitar() {
    if (aqui()) return;
    document.querySelectorAll(ACCIONES.map(a => `[data-action="${a}"]`).join(',')).forEach(b => b.remove());
  }
  (window.__v8runs = window.__v8runs || []).push(quitar);   // 06-render-al-momento.js lo corre al terminar render()

  document.addEventListener('click', e => {
    if (aqui()) return;
    const b = e.target && e.target.closest && e.target.closest('[data-action]');
    if (b && ACCIONES.indexOf(b.dataset.action) >= 0) { e.preventDefault(); e.stopImmediatePropagation(); b.remove(); }
  }, true);

  quitar();
})();
