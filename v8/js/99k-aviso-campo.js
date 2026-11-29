/* spec 6bu.15 punto 28 b (29 nov, error; Revisión 2): el aviso que se queda (116-Q17) no tapa su campo ni la fila de botones.
   toastLift() lo sube encima de la hoja; en la v8 las hojas llegan casi arriba y a 320 px el aviso todavía cruza el campo.
   Si cruza: 12 px debajo del campo; si ahí cruza algo o se sale (16 px de cada lado), 12 px encima; si no, queda como estaba.
   No escribe ningún texto. window.__v8AvisoCampo = false la apaga (solo pruebas). */
(function () {
  'use strict';
  var base = window.toastLift;
  if (typeof base !== 'function') return;
  window.toastLift = function (e, id) {
    var r = base.apply(this, arguments);
    if (window.__v8AvisoCampo === false || !e) return r;
    var campo = id ? document.getElementById(id) : null;
    if (!campo) return r;
    var R = function (x) { return x.getBoundingClientRect(); };
    var cruza = function (a, b) { return a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom; };
    var sh = document.getElementById('sheet'), abierta = !!(sh && typeof sheetOpen === 'function' && sheetOpen());
    var L = [campo].concat(abierta ? Array.prototype.slice.call(sh.querySelectorAll('.btnrow')) : []);
    var tb = R(e);
    var choca = function (c) { return L.some(function (x) { return cruza(c, R(x)); }); };
    if (!choca(tb)) return r;
    var fr = R(campo), h = tb.height;
    var lugares = [fr.bottom + 12, fr.top - h - 12];
    for (var i = 0; i < lugares.length; i++) {
      var top = lugares[i];
      if (top < 16 || top + h > innerHeight - 16) continue;
      if (choca({ left: tb.left, right: tb.right, top: top, bottom: top + h })) continue;
      e.style.bottom = 'auto'; e.style.top = top + 'px';
      return r;
    }
    return r;
  };
})();
