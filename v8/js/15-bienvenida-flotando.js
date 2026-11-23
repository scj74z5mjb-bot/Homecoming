/* spec 6v8.1 fila 28 (PASE fila 29) · la primera pantalla de la bienvenida: «Objetos flotando» en una sola línea.
   Port de la maqueta aprobada (tanda4/bienvenida-v2/opciones.html, forma «linea», novena pasada): mismas medidas, mismo orden
   al azar, misma salida. La línea vive en un .fl-cielo que es hermano de la escena de la casa (escondida) y NO va dentro de
   .bz-calle: bzPon() vuelve a pintar .bz-calle al cambiar tema o idioma y así la línea no se rehace ni cambia de orden.
   El arte (33 íconos de Weave; sin colchón ni dominó) viene de 14-flotando-arte.js. No escribe ningún texto. */
(function () {
  'use strict';
  var NAT = window.__V8_FLOTA_NAT || {}, ARTE = window.__V8_FLOTA_ARTE || {};
  var PRIORIDAD = ['cuadro', 'perrita'];                       /* entre los puestos 2 y 6, nunca seguidos */
  var PUESTO = { g: { s: 140, w: 175, h: 150 }, m: { s: 104, w: 140, h: 118 }, c: { s: 74, w: 115, h: 90 } };
  var PATRON = ['g', 'm', 'c', 'm', 'c'];
  var DY_LINEA = [30, 28, 32, 30, 26, 34];
  var HUECO_LINEA = 18, VELOCIDAD = 18.1, GIRO_SALIDA = 12, SALIDA_MS = 520;
  var reducir = function () { return !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches); };
  function azar(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  /* el orden: el resto barajado; el cuadro y la perrita en dos puestos al azar entre el 2 y el 6, nunca seguidos */
  function ordenLinea(s) {
    var r = azar(s), resto = Object.keys(NAT).sort().filter(function (p) { return PRIORIDAD.indexOf(p) < 0; });
    for (var i = resto.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), x = resto[i]; resto[i] = resto[j]; resto[j] = x; }
    var lugares = [1, 2, 3, 4, 5], vez = 0;
    do { for (var a = lugares.length - 1; a > 0; a--) { var b = Math.floor(r() * (a + 1)), y = lugares[a]; lugares[a] = lugares[b]; lugares[b] = y; } }
    while (Math.abs(lugares[0] - lugares[1]) === 1 && ++vez < 50);
    if (Math.abs(lugares[0] - lugares[1]) === 1) { lugares[0] = 1; lugares[1] = 5; }
    var orden = new Array(resto.length + PRIORIDAD.length), k = 0;
    PRIORIDAD.forEach(function (p, i) { orden[lugares[i]] = p; });
    for (var n = 0; n < orden.length; n++) if (!orden[n]) orden[n] = resto[k++];
    return orden;
  }
  function vaivenDe(p) {
    var h = 0; for (var i = 0; i < p.length; i++) h = (h * 31 + p.charCodeAt(i)) | 0;
    var r = azar(h);
    return { b: 7 + Math.round(r() * 2), g: 3 + Math.round(r() * 2), d: +(4.6 + r() * 2.6).toFixed(1), dl: -+(r() * 5).toFixed(1) };
  }
  function cajaGirada(w, h, g) { var r = g * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); return [w * c + h * s, w * s + h * c]; }
  function medidaEnPuesto(p, t, k) {
    var n = NAT[p], P = PUESTO[t], r = n[1] / n[0];
    var w = Math.sqrt(P.s * P.s / r) * k;
    w = Math.min(w, P.w * k, P.h * k / r, n[0] / 3);
    return [w, w * r];
  }
  /* «reducir movimiento»: el primer corrimiento en que ninguna grande sale partida por un borde y se ven tres o más */
  function componer(pos, largo, W) {
    for (var o = 0; o < largo; o += 2) {
      var ok = true, vistas = 0;
      for (var c = 0; c < 3 && ok; c++) Object.keys(pos).forEach(function (p) {
        var q = pos[p], l = q.l + c * largo - o, r = l + q.w;
        if (r <= 0 || l >= W) return;
        if ((Math.min(W, r) - Math.max(0, l)) / q.w >= .5) vistas++;
        if (q.grande && (l < 0 || r > W)) ok = false;
      });
      if (ok && vistas >= 3) return o;
    }
    return 0;
  }
  /* una vez por carga de la página: el orden no cambia al cambiar tema o idioma */
  var semilla = typeof window.__v8FlotaSemilla === 'number' ? window.__v8FlotaSemilla : Math.floor(Math.random() * 2147483647);
  var ORDEN = null, saliendo = false, kf = null;
  function orden() { if (!ORDEN) ORDEN = ordenLinea(semilla); return ORDEN; }
  function img(p) {
    var im = document.createElement('img'); im.alt = ''; im.decoding = 'async'; im.draggable = false;
    im.src = 'data:image/webp;base64,' + ARTE[p]; im.setAttribute('data-arte', p);
    var v = vaivenDe(p); im.style.setProperty('--d', v.d + 's'); im.style.setProperty('--dl', v.dl + 's'); im.style.setProperty('--g', v.g + 'deg');
    return im;
  }
  function pieza(p, i) { var o = document.createElement('div'); o.className = 'fl-obj'; var im = img(p); im.setAttribute('data-puesto', i); o.appendChild(im); return o; }
  function montar(s) {
    var cielo = s.querySelector(':scope>.fl-cielo');
    if (cielo) return cielo;
    cielo = document.createElement('div'); cielo.className = 'fl-cielo'; cielo.setAttribute('aria-hidden', 'true');
    var capa = document.createElement('div'); capa.className = 'fl-capa';
    var pista = document.createElement('div'); pista.className = 'fl-pista';
    var cp = document.createElement('div'); cp.className = 'fl-copia';
    orden().forEach(function (p, i) { cp.appendChild(pieza(p, i)); });
    var cola = document.createElement('div'); cola.className = 'fl-copia fl-cola';
    pista.appendChild(cp); pista.appendChild(cola); capa.appendChild(pista); cielo.appendChild(capa);
    s.appendChild(cielo);
    if (window.ResizeObserver) { var rq = 0; new ResizeObserver(function () { cancelAnimationFrame(rq); rq = requestAnimationFrame(function () { flotar(cielo); }); }).observe(cielo); }
    return cielo;
  }
  function ponerCola(cielo, n) {
    var cola = cielo.querySelector('.fl-cola'), cp = cola && cola.previousElementSibling;
    if (!cola || cola.children.length === n) return;
    cola.innerHTML = '';
    for (var i = 0; i < n; i++) { var o = cp.children[i].cloneNode(true); o.firstChild.setAttribute('data-cola', '1'); cola.appendChild(o); }
  }
  function flotar(cielo) {
    if (!cielo || !cielo.isConnected || saliendo) return;
    var W = cielo.clientWidth, H = cielo.clientHeight; if (!W || !H) return;
    cielo.__flW = W; cielo.__flH = H;
    var uno = H < 150, pos = {}, ORD = orden();
    var sube = 0, baja = 0, dyMax = Math.max.apply(null, DY_LINEA);
    Object.keys(PUESTO).forEach(function (t) { var c = cajaGirada(PUESTO[t].w, PUESTO[t].h, 5)[1] / 2 + 9 + dyMax; sube = Math.max(sube, c); baja = Math.max(baja, c); });
    var k = uno ? Math.min(1, W / 440, (H / 2 - 1) / (sube - dyMax)) : Math.min(1, W / 440, (.42 * H - 2) / sube, (.58 * H - 2) / baja);
    var centro = uno ? H / 2 : .42 * H, xx = 0, hueco = Math.max(12, HUECO_LINEA * k);
    ORD.forEach(function (p, i) {
      var v = vaivenDe(p), t = PATRON[i % PATRON.length], m = medidaEnPuesto(p, t, k), c = cajaGirada(m[0], m[1], v.g);
      var lado = uno ? 0 : i % 2 ? 1 : -1, dy = DY_LINEA[i % DY_LINEA.length] * k, cx = xx + c[0] / 2;
      pos[p] = { l: cx - m[0] / 2, t: centro + lado * dy - m[1] / 2, w: m[0], h: m[1], b: v.b * k, tam: t, grande: t === 'g' };
      xx += c[0] + hueco;
    });
    var largo = xx, n = 0;
    while (n < ORD.length && pos[ORD[n]].l < W + 2) n++;
    ponerCola(cielo, n);
    var dur = largo / (VELOCIDAD * k), pista = cielo.querySelector('.fl-pista');
    if (!kf) { kf = document.createElement('style'); kf.id = 'v8FlotaKf'; document.head.appendChild(kf); }
    var regla = '@keyframes fl-desliza{from{transform:translateX(0)}to{transform:translateX(' + (-largo).toFixed(2) + 'px)}}';
    if (kf.textContent !== regla) kf.textContent = regla;
    pista.style.animation = 'fl-desliza ' + dur.toFixed(2) + 's linear infinite';
    pista.style.transform = 'translateX(' + (-componer(pos, largo, W)) + 'px)';
    [].forEach.call(pista.children, function (cp) {
      cp.style.width = largo + 'px';
      [].forEach.call(cp.children, function (obj) {
        var im = obj.firstChild, q = pos[im.getAttribute('data-arte')];
        obj.style.left = q.l + 'px'; obj.style.top = q.t + 'px'; obj.style.width = q.w + 'px'; obj.style.height = q.h + 'px';
        im.style.setProperty('--b', q.b + 'px'); im.setAttribute('data-tam', q.tam);
        if (q.grande) im.setAttribute('data-grande', '1'); else im.removeAttribute('data-grande');
      });
    });
    window.__v8Flota = { semilla: semilla, orden: ORD.slice(), vuelta: { largo: largo, segundos: dur, k: k }, uno: uno, cola: n };
  }
  /* la salida: dos cortinas (maqueta, novena pasada). Cada pieza recorre además lo que se ensanchan ella y las que tiene
     hacia el centro con el giro, así dos vecinas nunca se acercan; el vertical se limita para no salirse del cielo. */
  function ensanche(w, h, g) {
    var A = function (a) { a = Math.abs(a) * Math.PI / 180; return w * Math.cos(a) + h * Math.sin(a); }, peor = 0;
    for (var f = -g; f <= g + 1e-9; f += g / 4 || 1) peor = Math.max(peor, A(f + GIRO_SALIDA) - A(f), A(f - GIRO_SALIDA) - A(f));
    return peor / 2;
  }
  function salir(cielo) {
    var vw = innerWidth, cr = cielo.getBoundingClientRect(), medioY = (cr.top + cr.bottom) / 2;
    var objs = [].slice.call(cielo.querySelectorAll('.fl-obj'));
    var ps = objs.map(function (o) {
      o.style.transition = 'none'; o.style.transform = '';
      var r = o.getBoundingClientRect(), cs = getComputedStyle(o.firstChild);
      var g = parseFloat(cs.getPropertyValue('--g')) || 0, b = parseFloat(cs.getPropertyValue('--b')) || 0, cx = (r.left + r.right) / 2;
      return { o: o, r: r, cx: cx, cy: (r.top + r.bottom) / 2, g: g, b: b, lado: cx < vw / 2 ? -1 : 1, e: ensanche(r.width, r.height, g), margen: .25 * Math.max(r.width, r.height) + 40 };
    });
    [-1, 1].forEach(function (lado) {
      var grupo = ps.filter(function (p) { return p.lado === lado; }).sort(function (p, q) { return lado * (p.cx - q.cx); });
      var extra = 0;
      grupo.forEach(function (p, i) { if (i) extra += grupo[i - 1].e + p.e + 1.5; p.extra = extra; p.falta = lado < 0 ? p.r.right + p.margen : vw - p.r.left + p.margen; });
      var D = Math.max.apply(null, grupo.map(function (p) { return p.falta - p.extra; }).concat([0]));
      grupo.forEach(function (p) { p.dx = lado * (D + p.extra); });
    });
    ps.forEach(function (p) {
      var r = p.r, cy = p.cy;
      var dy = (cy < medioY ? -1 : 1) * Math.min(.5, .25 + .25 * Math.abs(cy - medioY) / Math.max(1, cr.height / 2)) * Math.abs(p.dx);
      var gr = (GIRO_SALIDA + p.g) * Math.PI / 180, medio = (r.width * Math.sin(gr) + r.height * Math.cos(gr)) / 2 + p.b + 1;
      var bajo = cr.top - cy + medio, alto = cr.bottom - cy - medio;
      dy = bajo <= alto ? Math.max(bajo, Math.min(alto, dy)) : (bajo + alto) / 2;
      p.o.setAttribute('data-salida', p.lado < 0 ? 'izquierda' : 'derecha');
      p.o.style.setProperty('--sx', p.dx + 'px'); p.o.style.setProperty('--sy', dy + 'px'); p.o.style.setProperty('--sg', (p.lado * GIRO_SALIDA) + 'deg');
    });
    void cielo.offsetWidth;
    objs.forEach(function (o) { o.style.transition = 'transform ' + SALIDA_MS + 'ms cubic-bezier(.55,0,1,.45)'; o.style.transform = 'translate(var(--sx), var(--sy)) rotate(var(--sg))'; });
  }
  /* «Empezar»: primero la salida (520 ms), después lo de siempre (la pantalla del nombre). Un segundo toque no hace nada. */
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest && e.target.closest('#view section.onb-barrio [data-action=onb-next]');
    if (!b || b.__v8pasa) return;
    var cielo = document.querySelector('#view section.onb-barrio>.fl-cielo');
    if (!cielo) return;
    if (saliendo) { e.preventDefault(); e.stopImmediatePropagation(); return; }
    if (reducir()) return;
    e.preventDefault(); e.stopImmediatePropagation();
    saliendo = true; window.__v8FlotaSaliendo = true;
    salir(cielo);
    setTimeout(function () {
      var x = b.isConnected ? b : document.querySelector('#view section.onb-barrio [data-action=onb-next]');
      saliendo = false; window.__v8FlotaSaliendo = false;
      if (!x) return;
      x.__v8pasa = true; try { x.click(); } finally { x.__v8pasa = false; }
    }, SALIDA_MS);
  }, true);
  function correr() {
    var s = document.querySelector('#view>section.onb-barrio');
    if (!s || !Object.keys(ARTE).length) return;
    var cielo = montar(s);
    flotar(cielo);
    /* render() puede cambiar el alto del cielo dos veces en la misma tarea (otras capas agregan líneas después): el ResizeObserver no ve
       cambio neto y los dibujos quedaban acomodados a un alto que ya no es (a 320 × 568, cortados abajo). Un cuadro después se mira otra vez. window.__v8FlotaReAlto = false lo apaga (solo pruebas). */
    requestAnimationFrame(function () { if (window.__v8FlotaReAlto !== false && cielo.isConnected && (cielo.clientWidth !== cielo.__flW || cielo.clientHeight !== cielo.__flH)) flotar(cielo); });
  }
  (window.__v8runs = window.__v8runs || []).push(correr);
  correr();
})();
