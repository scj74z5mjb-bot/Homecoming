/* v8 · spec 6v8.57 (P141, revisión de seguridad y accesibilidad A3; WCAG 2.2.2): la franja de dibujos de la bienvenida
   («Objetos flotando», fila 28) se mueve 5 s y queda quieta. En el último medio segundo se frena (playbackRate baja a 0)
   y a los 5 s cada animación sin fin de la franja queda en pausa donde está, sin salto. La salida («Empezar», las cortinas)
   usa animaciones con fin: no se tocan. Si la app vuelve a armar la franja (Atrás, girar, tema, idioma), son animaciones
   nuevas y cuentan otros 5 s. Con «Reducir movimiento» la franja ya no se mueve: no hay nada que parar.
   window.__v8Franja5 === false apaga la capa (así se mide contra la franja de antes). */
(function () {
  var MUEVE = 5000, FRENA = 500, visto = new WeakMap();
  function sinFin(a) { var e = a.effect; return e && e.getTiming && e.getTiming().iterations === Infinity; }
  function mirar() {
    if (window.__v8Franja5 === false) return;
    var cielos = document.querySelectorAll('.fl-cielo');
    if (!cielos.length) return;
    var ahora = performance.now();
    [].forEach.call(cielos, function (c) {
      if (!c.getAnimations) return;
      c.getAnimations({ subtree: true }).forEach(function (a) {
        if (!sinFin(a) || a.playState === 'paused') return;
        if (!visto.has(a)) visto.set(a, ahora);
        var t = ahora - visto.get(a);
        if (t >= MUEVE) { a.pause(); a.playbackRate = 1; return; }
        if (t >= MUEVE - FRENA) a.playbackRate = Math.max(0.05, (MUEVE - t) / FRENA);
      });
    });
  }
  setInterval(mirar, 50);
  window.__v8Franja5Mirar = mirar;
})();
