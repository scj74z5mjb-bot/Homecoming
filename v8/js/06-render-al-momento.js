/* v8 (rama de construcción) · la capa v8 acomoda la pantalla (franja, hoja, accesos, el «?») cuando el DOM cambia, en el
   cuadro siguiente. El recorrido llama a render() y en el mismo momento mide dónde está lo que ilumina (tourFit): medía la
   pantalla de la 7.114, antes del acomodo, y después la página quedaba corrida (tourtest, «Tu plan» a 430 × 751: el marco
   salía 1 px por arriba de la pantalla). Aquí, al terminar render(), la capa acomoda en el acto. No cambia qué se dibuja. */
(function(){
  if (typeof render !== 'function') return;
  const orig = render;
  window.render = function(){
    const r = orig.apply(this, arguments);
    for (const f of (window.__v8runs || [])) { try { f(); } catch (e) { setTimeout(() => { throw e; }); } }
    return r;
  };
})();
