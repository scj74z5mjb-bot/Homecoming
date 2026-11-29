/* spec 6v8.89 (A8 de la galería del 25 nov, K149; foto t4): el paso 1 del recorrido de Tu plata, cuando la franja dice «No alcanza por»
   (lo básico anotado y leftNow() < 0, la condición de moneyTop()), dice «Lo que te falta» y no «Lo que te queda».
   Español: Wil 25 nov, «Texto propio». Inglés: Wil 29 nov 03:08:43Z, «Más llano». Con o sin el PRO, el mismo texto.
   Cuando sí alcanza, el paso no cambia. window.__v8T4Falta = false lo apaga. Prueba: pruebas/v8/t4falta.cjs */
(function () {
  if (typeof I18N !== 'object' || typeof TIPS !== 'object' || typeof TIPS.savings !== 'function') return;
  try {
    I18N.es.ct_mn1f_t = 'Lo que te falta';
    I18N.es.ct_mn1f_b = 'Es lo que sale de más: lo que te llega no alcanza.';
    I18N.en.ct_mn1f_t = "What you're short";
    I18N.en.ct_mn1f_b = 'More goes out than comes in.';
  } catch (e) {}
  const orig = TIPS.savings;
  TIPS.savings = function () {
    const L = orig.apply(this, arguments);
    if (window.__v8T4Falta === false) return L;
    let falta = false;
    try { falta = S.essentials > 0 && leftNow() < 0; } catch (e) {}
    if (!falta) return L;
    return L.map(x => x && x.t === 'ct_mn1_t' ? Object.assign({}, x, { t: 'ct_mn1f_t', b: 'ct_mn1f_b' }) : x);
  };
})();
