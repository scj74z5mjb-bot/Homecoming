/* v8 · spec 6v8.65 (Wil 24 nov 02:38:39Z, «1. Si» al hallazgo 1 de Diseño): el botón «Borrar» de «¿Borrar todo?» va en el rojo de «Quitar»
   (.btn.danger). Pasa el tercer dato de ask() solo para reset_confirm y reset_confirm_sync; ningún texto cambia.
   window.__v8BorrarRojo === false la apaga (MUTANTE=1 de pruebas/v8/borrarrojo.cjs). */
(function () {
  if (typeof ask !== 'function' || typeof t !== 'function') return;
  const base = ask;
  ask = function (msg, ok, danger, no) {
    if (window.__v8BorrarRojo !== false && !danger && (msg === t('reset_confirm') || msg === t('reset_confirm_sync'))) danger = true;
    return base.call(this, msg, ok, danger, no);
  };
})();
