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

  /* Filtro de escenarios: Todos, Recomendados, iPhone, Android. Sin guardar estado. */
  var botones = document.querySelectorAll('.filtro button');
  var estado = document.getElementById('filtro-estado');
  function coincide(c, f) {
    if (f === 'rec') { return c.getAttribute('data-rec') !== 'no'; }
    if (f === 'iphone') { return c.getAttribute('data-iphone') === '1'; }
    if (f === 'android') { return c.getAttribute('data-android') === '1'; }
    return true;
  }
  function filtrar(f) {
    var cards = document.querySelectorAll('.esc');
    var n = 0;
    for (var k = 0; k < cards.length; k++) {
      var ok = coincide(cards[k], f);
      cards[k].hidden = !ok;
      if (ok) { n++; }
    }
    var grupos = document.querySelectorAll('.grupo-fase');
    for (var g = 0; g < grupos.length; g++) {
      grupos[g].hidden = grupos[g].querySelectorAll('.esc:not([hidden])').length === 0;
    }
    for (var b = 0; b < botones.length; b++) {
      botones[b].setAttribute('aria-pressed', botones[b].getAttribute('data-filtro') === f ? 'true' : 'false');
    }
    if (estado) {
      estado.textContent = 'Mostrando ' + n + ' de ' + cards.length + ' escenarios.';
    }
  }
  for (var m = 0; m < botones.length; m++) {
    (function (bt) {
      bt.addEventListener('click', function () { filtrar(bt.getAttribute('data-filtro')); });
    })(botones[m]);
  }
})();
