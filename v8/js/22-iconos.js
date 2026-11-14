/* spec 6v8.12 · íconos del juego por lugar (PASE fila 27; votos de Wil 14 nov 08:36:54Z a 08:38:05Z, VOTOS.md).
   1 · la tarjeta «Armá tu plan» de Deudas lleva el mapa (82 px de ancho en su caja de 96 × 72);
   4 · el aviso «Logro nuevo» lleva el tarrito del juego, quieto (26 × 36, contain; ya no se llena según las horas).
   2 y 3 (sin dibujo) van en 37-iconos.css. Los íconos son los de la bienvenida (__V8_FLOTA_ARTE); ninguno pasa de un tercio
   de su ancho natural. Un observador los pone cada vez que la app vuelve a pintar esos lugares. */
(function () {
  const ARTE = window.__V8_FLOTA_ARTE || {}, NAT = window.__V8_FLOTA_NAT || {};
  if (!ARTE.mapa || !ARTE.tarrito) return;
  window.__v8Iconos = true;   // las pruebas lo apagan con MUTANTE
  const src = k => 'data:image/webp;base64,' + ARTE[k];
  function poner() {
    if (!window.__v8Iconos) return;
    const b = document.querySelector('#wizBanner .card-art');
    if (b && b.dataset.v8ico !== 'mapa') {
      const w = Math.min(82, Math.floor(NAT.mapa[0] / 3)), h = Math.round(w * NAT.mapa[1] / NAT.mapa[0]);
      b.innerHTML = `<img class="v8-ico" alt="" width="${w}" height="${h}" src="${src('mapa')}">`; b.dataset.v8ico = 'mapa';
    }
    const j = document.querySelector('#toast .ach-jar');
    if (j && j.dataset.v8ico !== 'tarrito') { j.innerHTML = `<img class="v8-ico" alt="" src="${src('tarrito')}">`; j.dataset.v8ico = 'tarrito'; }
  }
  window.__v8IconosPoner = poner;
  const mirar = () => {
    const ob = new MutationObserver(() => poner());
    ['view', 'toast'].forEach(id => { const e = document.getElementById(id); if (e) ob.observe(e, { childList: true, subtree: true }); });
    poner();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mirar); else mirar();
})();
