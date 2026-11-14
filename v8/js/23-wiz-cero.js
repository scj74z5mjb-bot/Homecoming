/* spec 6v8.13 (hallado por la galería de estados, 14 nov) · Armá tu plan con todas las deudas en ₡0: el paso 5 dice «Tus deudas ya están en cero:
   no hay plan que armar.» (wz_nothing, v7.25) y se quedaba sin botón para seguir; solo «‹ Atrás». Pasa igual en la 7.114. Ahora lleva el botón
   que cierra Armá tu plan y guarda lo anotado (wizFinish, el mismo de «Empezar mi plan»), con la frase que ya existe «Listo» (tour_done).
   Ninguna frase nueva; ninguna cifra cambia. Las pruebas lo apagan con window.__v8WizCero = false. */
(function () {
  if (typeof renderWiz !== 'function' || typeof wizAll !== 'function' || typeof liveName !== 'function') return;
  const antes = renderWiz;
  window.__v8WizCero = true;
  renderWiz = function () {
    const r = antes.apply(this, arguments);
    try {
      if (window.__v8WizCero && wiz && wiz.step >= 4 && !wizAll().some(liveName)) {
        const s = document.querySelector('#view > section.onb.wiz');
        if (s && !s.querySelector('[data-action=wiz-finish],[data-action=wiz-next]')) s.insertAdjacentHTML('beforeend', `<button class="btn wide" data-action="wiz-finish">${t('tour_done')}</button>`);
      }
    } catch (e) {}
    return r;
  };
})();
