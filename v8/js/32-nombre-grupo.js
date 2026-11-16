/* Arreglo de un error (16 nov; lo halló Diseño): en «Cuánto va a cada grupo» (la hoja que abre «Activar el PRO») los nombres salían cortados
   («C», «C…», «Gu…»). bgNameFit (spec 6aw.2 d) ajusta el campo al texto + 2 px, pensado para un campo sin relleno ni borde; la hoja de la v8
   le pone relleno y borde (box-sizing: border-box). Aquí se suma lo que la caja ocupa. Sin texto nuevo ni cifras. Prueba v8/nombre-grupo.cjs.
   window.__v8NombreGrupo = false lo apaga (MUTANTE de la prueba). */
(function(){
  if (typeof bgNameFit !== 'function') return;
  const fit = bgNameFit;
  bgNameFit = function(el){
    const r = fit.apply(this, arguments);
    if (window.__v8NombreGrupo === false || !el || !el.style.width || document.activeElement === el) return r;
    const c = getComputedStyle(el); if (c.boxSizing !== 'border-box') return r;
    const caja = (parseFloat(c.paddingLeft) || 0) + (parseFloat(c.paddingRight) || 0) + (parseFloat(c.borderLeftWidth) || 0) + (parseFloat(c.borderRightWidth) || 0);
    if (caja > 0) el.style.width = Math.ceil(parseFloat(el.style.width) + caja) + 'px';
    return r;
  };
})();
