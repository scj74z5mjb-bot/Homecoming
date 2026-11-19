/* spec 6v8.35 (PASE fila 44; Wil 17 nov, tarjeta de 13:42:21Z): el título de la tarea única de la tasa. Cuenta las deudas con «No la sé» y
   saldo (las mismas de 6v8.26): con una, «No has puesto la tasa de una deuda» (st_rate_t1) y la frase de siempre (st_rate_b, con el nombre y
   la tasa); con dos o más, «No has puesto la tasa de tus deudas» (st_rate_tn) y la frase sin nombre (st_rate_bn). El toque no cambia: abre la
   primera de esas deudas en el campo de la tasa (capa 55). «Recordame la otra semana» (capa 62) sigue debajo.
   El inglés de los tres textos es el de 6v8.44 (Wil 19 nov 17:57:49Z, «Solo los tres de la tasa»).
   window.__v8TasaTitulo = false la apaga (solo pruebas: pruebas/v8/tasatitulo.cjs con MUTANTE=1). */
(function () {
  if (typeof stepsList !== 'function' || typeof t !== 'function') return;
  const NUEVAS = {
    es: { st_rate_t1: 'No has puesto la tasa de una deuda', st_rate_tn: 'No has puesto la tasa de tus deudas',
          st_rate_bn: 'Usan el máximo legal porque no sabías la tasa. Con la real, tu plan es más exacto.' },
    en: { st_rate_t1: "You haven't entered a rate for one debt", st_rate_tn: "You haven't entered rates for your debts",
          st_rate_bn: 'They use the legal maximum because you did not know the rate. With the real ones, your plan is more accurate.' }
  };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  const base = stepsList;
  stepsList = function () {
    const L = base.apply(this, arguments);
    if (window.__v8TasaTitulo === false || !Array.isArray(L)) return L;
    const i = L.findIndex(x => x && x.k === 'rate'); if (i < 0) return L;
    const n = S.debts.filter(d => d.aprUnknown && d.balance > .005).length;
    if (n >= 2) L[i] = Object.assign({}, L[i], { t: t('st_rate_tn'), b: t('st_rate_bn') });
    else if (n === 1) L[i] = Object.assign({}, L[i], { t: t('st_rate_t1') });
    return L;
  };
  window.__v8TasaTituloInfo = { NUEVAS };
})();
