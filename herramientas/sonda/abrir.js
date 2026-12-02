/* K349 · la sonda de K265 abre cada estado como la app al abrir, no solo con lo de load().
   Lo que hace la app al abrir (app/index.html, la línea que empieza con «load();»), en ese orden:
     1. load(): cleanPays, normPlan, restIn, cleanNudge; ceroFix; fixCols; aguiYear (v7.51 R2-08). Un dato con forma rota (badShape) no se abre:
        la app guarda la copia dañada y abre el ejemplo (6cc); la sonda lo dice como «forma».
     2. bgBoot() (6u B3), capTexts() (6l N), dropOnb() si S.onboarded (6l K), k287Paso() (6v8.129, K287: el cierre del mes).
     3. S.achWait limpio (6bx.5 c) y, con los logros apagados (capa 99f, 6v8.85; window.__v8Logros !== true), vacío.
     4. La capa 69 (6v8.45): después del primer render(), S.pro.on = true y, si estaba apagado, S.proTour = 1 (con window.__v8ProBeta === false, no).
     5. Cada save() de la app corre fixCols y k287Paso otra vez: se corren una vez más al final.
   Usa las funciones de la app (no copias). No toca el S de la página ni guarda nada: cambia S por la copia mientras corre y lo devuelve.
   SONDA_SIN=paso apaga un paso (solo para ver fallar pruebas/v8/sonda_abrir.py): load, bg, cap, drop, k287, ach, p69.
   window.__sondaViejo(o) es la sonda de K265 tal como era (solo lo de load() sin aguiYear de más): para contar cuántos estados cambian. */
(function () {
  var SIN = (window.__SONDA_SIN || '').split(',');
  var sin = function (p) { return SIN.indexOf(p) >= 0; };
  window.__sondaViejo = function (o) {
    var s = JSON.parse(JSON.stringify(o)); s = cleanNudge(restIn(normPlan(cleanPays(s)))); ceroFix(s); fixCols(s);
    if (s && s.aguinaldo > 0 && s.aguiYear == null) s.aguiYear = today().getFullYear(); return s;
  };
  window.__sondaAbrir = function (o) {
    if (badShape(o)) return { __forma: true };
    var keep = S, s = JSON.parse(JSON.stringify(o));
    if (!sin('load')) { s = cleanNudge(restIn(normPlan(cleanPays(s)))); ceroFix(s); fixCols(s); if (s && s.aguinaldo > 0 && s.aguiYear == null) s.aguiYear = today().getFullYear(); }
    S = s;
    try {
      if (!sin('bg')) bgBoot();
      if (!sin('cap')) capTexts();
      if (!sin('drop') && S.onboarded) dropOnb();
      if (!sin('k287')) k287Paso();
      if (!sin('ach')) {
        var ids = new Set(achievements().map(function (a) { return a.id; })), er = new Set(S.earned || []), w = Array.isArray(S.achWait) ? S.achWait : [];
        var ok = Array.from(new Set(w.filter(function (x) { return typeof x === 'string' && ids.has(x) && er.has(x); })));
        if (S.achWait !== undefined) S.achWait = ok;
        if (window.__v8Logros !== true && Array.isArray(S.achWait) && S.achWait.length) S.achWait = [];
      }
      if (!sin('p69') && window.__v8ProBeta !== false && !proOn()) { var P = proS(), was = P.on === true; P.on = true; if (!was && S.proTour !== 1) S.proTour = 1; }
      if (!sin('k287')) { fixCols(S); k287Paso(); }
      return S;
    } finally { S = keep; }
  };
})();
