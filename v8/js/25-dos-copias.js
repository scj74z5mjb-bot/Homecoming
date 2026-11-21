/* spec 6v8.15 (pruebas adversariales de la v8, H2, 14 nov) · con la app abierta en dos lugares (dos pestañas; en Android, la app instalada y Chrome),
   la copia vieja guardaba su S entero y borraba lo que había guardado la otra; «Borrar todo» se deshacía solo. Ahora cada copia, cuando lo guardado
   cambia por fuera (evento storage; y al volver a la pantalla, por si Safari no avisó a una pestaña dormida), lo vuelve a leer (load) y se redibuja
   (render(true): una hoja abierta sigue abierta). Lo que guarda la propia copia no la hace leer otra vez. Sin texto nuevo; ninguna cifra cambia.
   Las pruebas lo apagan con window.__v8DosCopias = false. */
(function () {
  if (typeof load !== 'function' || typeof save !== 'function' || typeof render !== 'function' || typeof KEY === 'undefined') return;
  window.__v8DosCopias = true;
  const leer = () => { try { return localStorage.getItem(KEY); } catch (e) { return undefined; } };
  let ultimo = leer();
  const enBienvenida = () => { try { return typeof onb === 'function' && onb(); } catch (e) { return false; } };
  let onbAntes = enBienvenida();
  const guardar = save;
  save = function (q, nf) {
    const ahora = enBienvenida(), repara = nf === 1 || (onbAntes && !ahora);
    onbAntes = ahora;
    const texto = leer();
    if (texto && !repara) {
      let danado = false;
      try { danado = typeof badShape === 'function' && badShape(JSON.parse(texto)); } catch (e) { danado = true; }
      if (danado) { keepBad(texto); return; }
    }
    const r = guardar.apply(this, arguments); ultimo = leer(); return r;
  };
  let dentro = false;
  function alDia() {
    if (!window.__v8DosCopias || dentro) return;
    const ahora = leer(); if (ahora === undefined || ahora === ultimo) return;
    dentro = true;
    try { ultimo = ahora; load(); ultimo = leer(); onbAntes = enBienvenida(); render(true); } finally { dentro = false; }
  }
  addEventListener('storage', e => { if ((!e.storageArea || e.storageArea === localStorage) && (e.key === KEY || e.key === null)) alDia(); });
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') alDia(); });
  addEventListener('pageshow', alDia);
  addEventListener('focus', alDia);
})();
