/* v8 (rama de construcción) · PASE-V8.md, nota 3: al pasar de una hoja a otra la app copia la hoja de abajo en un shadow root
   (scrCopy). Ahí las reglas que empiezan con html.light no llegan y los colores saltaban al tono de día. La copia lleva la
   clase v8-luz de día, y el CSS usa :host(.v8-luz) (css/09 y css/12). No cambia qué se copia ni cuándo. */
(function(){
  if (typeof scrCopy !== 'function') return;
  const orig = scrCopy;
  window.scrCopy = function(){
    const c = orig.apply(this, arguments);
    try { const h = c && c.getRootNode && c.getRootNode().host; if (h) h.classList.toggle('v8-luz', document.documentElement.classList.contains('light')); } catch (e) {}
    return c;
  };
})();
