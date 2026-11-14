/* spec 6v8.19 (pruebas adversariales de la v8, H3): un doble clic (o dos toques rápidos) no guarda dos veces.
   Antes, con ratón o trackpad, dos clics en «Anotar el pago», «Agregar deuda», un gasto del año, «Anotar a mano», etc. guardaban
   dos veces: closeSheet() deja el botón vivo 400 ms mientras la hoja baja. Dos reglas, antes del despachador de la app
   (window, captura):
   1. un toque dentro de una hoja que ya se está cerrando (#sheet sin .open) no hace nada;
   2. el mismo botón de guardar (misma data-action) no se acepta otra vez antes de 700 ms.
   Sin texto nuevo; ninguna cifra cambia. window.__v8DobleClic = false lo apaga (MUTANTE de la prueba). */
(function () {
  const GUARDA = new Set(['pay-confirm', 'debt-save', 'yearly-save', 'pf-hand-add', 'pf-paste-add', 'extra-confirm', 'fund-save', 'fund-log',
    'fund-undo', 'ess-save', 'budget-save', 'bg-save', 'ing-save', 'set-save', 'bk-save', 'wiz-add', 'sync-confirm']);
  window.__v8DobleClic = true;
  let ultimo = '', cuando = -1e9;
  addEventListener('click', e => {
    if (!window.__v8DobleClic) return;
    const b = e.target && e.target.closest && e.target.closest('[data-action]'); if (!b) return;
    const sh = document.getElementById('sheet'), a = b.dataset.action, ahora = performance.now();
    const cerrando = sh && sh.contains(b) && !sh.classList.contains('open');
    const repetido = GUARDA.has(a) && a === ultimo && ahora - cuando < 700;
    if (cerrando || repetido) { e.preventDefault(); e.stopImmediatePropagation(); return; }
    if (GUARDA.has(a)) { ultimo = a; cuando = ahora; }
  }, true);
})();
