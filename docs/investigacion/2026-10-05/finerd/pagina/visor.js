(function () {
  var box = document.getElementById('visor');
  var big = null;
  var btn = document.getElementById('visor-cerrar');
  var root = document.documentElement;
  var last = null;
  function abrir(img, trigger) {
    big = document.createElement('img');
    big.className = (img.naturalWidth / img.naturalHeight > 1.2) ? 'land' : '';
    big.alt = img.alt;
    big.src = img.src;
    box.appendChild(big);
    last = trigger;
    box.hidden = false;
    box.scrollTop = 0;
    box.scrollLeft = 0;
    root.classList.add('visor-abierto');
    btn.focus();
  }
  function cerrar() {
    box.hidden = true;
    if (big && big.parentNode) { big.parentNode.removeChild(big); }
    big = null;
    root.classList.remove('visor-abierto');
    if (last && last.focus) { last.focus(); }
  }
  var zs = document.querySelectorAll('.zoom');
  for (var i = 0; i < zs.length; i++) {
    (function (b) {
      b.addEventListener('click', function () {
        var im = b.querySelector('img');
        if (im) { abrir(im, b); }
      });
    })(zs[i]);
  }
  box.addEventListener('click', cerrar);
  document.addEventListener('keydown', function (e) {
    if (box.hidden) { return; }
    if (e.key === 'Escape' || e.key === 'Esc') { e.preventDefault(); cerrar(); }
    else if (e.key === 'Tab') { e.preventDefault(); btn.focus(); }
  });
  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (err) {}
  var links = document.querySelectorAll('.indice a');
  for (var j = 0; j < links.length; j++) {
    (function (a) {
      a.addEventListener('click', function (e) {
        var t = document.getElementById(a.getAttribute('href').slice(1));
        if (t && t.scrollIntoView) {
          e.preventDefault();
          t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
        }
      });
    })(links[j]);
  }
})();
