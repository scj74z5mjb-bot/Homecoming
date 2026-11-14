/* spec 6v8.22 (Wil, tarjeta F, 14 nov 16:38:41Z, «Sí, así»): en «Contanos» la línea técnica (versión, pantalla, día o noche) va
   siempre con el mensaje. Se quita el botón «Quitar esta línea» (fb_auto_off) y fbOffNow() ya no hace nada. El aviso
   «Con tu mensaje va esta línea:» (fb_auto) queda igual. La política de privacidad dice lo mismo (app/privacidad.html).
   Sin texto nuevo; ninguna cifra cambia. window.__v8LineaFija = false lo apaga (MUTANTE de la prueba). */
(function () {
  if (typeof shFb !== 'function' || typeof fbOffNow !== 'function') return;
  window.__v8LineaFija = true;
  const shOrig = shFb, offOrig = fbOffNow;
  shFb = function () {
    const r = shOrig.apply(this, arguments);
    if (window.__v8LineaFija) { const b = document.querySelector('#fbAuto [data-action="fb-off"]'); if (b) b.remove(); }
    return r;
  };
  fbOffNow = function () { if (window.__v8LineaFija) { fbOff = false; return; } return offOrig.apply(this, arguments); };
})();
