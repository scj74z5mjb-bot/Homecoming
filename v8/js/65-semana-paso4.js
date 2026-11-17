/* spec 6v8.37 (PASE fila 48 b; Wil 17 nov, tarjeta de 13:46:45Z): en el paso 4 de Armá tu plan, «menos de una semana de tu trabajo» se compara con
   la semana de la persona y no con 40 h fijas. Es lo mismo que cambiar, en wizWhy, las tres veces H&&dh<40 por H&&dh<Math.min(40,hoursW()||40):
   cuando el ahorro en horas (dh) pasa de su semana pero no llega a 40, se le pasa 40 y sale la frase «…_costs», que ya existe. dh solo se usa en
   esas tres comparaciones y en tiny (|dh|<1), que con dh ≥ la semana (≥ 1 h) ya es falso. No toca recA ni la matemática.
   window.__v8SemanaPaso4 = false la apaga (solo pruebas: pruebas/v8/semana-paso4.cjs con MUTANTE=1). */
(function () {
  if (typeof wizWhy !== 'function' || typeof hoursW !== 'function' || typeof hourly !== 'function') return;
  const base = wizWhy;
  wizWhy = function (pick, me, R, diff, dh) {
    const a = [...arguments];
    if (window.__v8SemanaPaso4 !== false && hourly() > 0) { const w = Math.min(40, hoursW() || 40); if (dh >= w && dh < 40) a[4] = 40; }
    return base.apply(this, a);
  };
  window.__v8WizWhyBase = base;
})();
