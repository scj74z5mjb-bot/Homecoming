/* spec 6v8.19 (pruebas adversariales de la v8, H3): un doble clic (o dos toques rápidos) no guarda dos veces.
   Antes, con ratón o trackpad, dos clics en «Anotar el pago», «Agregar deuda», un gasto del año, «Anotar a mano», etc. guardaban
   dos veces: closeSheet() deja el botón vivo 400 ms mientras la hoja baja. Dos reglas, antes del despachador de la app
   (window, captura):
   1. un toque dentro de una hoja que ya se está cerrando (#sheet sin .open) no hace nada;
   2. el mismo botón de guardar (misma data-action) no se acepta otra vez antes de 700 ms.
   3. (6v8.19 b) la respuesta «pay-all» no se acepta antes de 700 ms después de «Anotar el pago» (pay-confirm, y desde 6v8.78 también extra-confirm).
   Sin texto nuevo; ninguna cifra cambia. window.__v8DobleClic = false lo apaga (MUTANTE de la prueba); window.__v8DobleClicResp = false apaga solo la 3. */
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
    // 6v8.19 b (Revisión 16 nov, Wil «A»): la respuesta a «¿Pagaste todo?» sale donde estaba «Anotar el pago»; el 2.º clic no la contesta
    const respuesta = window.__v8DobleClicResp !== false && a === 'pay-all' && (ultimo === 'pay-confirm' || ultimo === 'extra-confirm') && ahora - cuando < 700; // 6v8.78 punto 3: con «De lo que me llega al mes», «Anotar el pago» de la hoja del pago extra trae la misma pregunta
    if (cerrando || repetido || respuesta) { e.preventDefault(); e.stopImmediatePropagation(); return; }
    if (GUARDA.has(a)) { ultimo = a; cuando = ahora; }
  }, true);
})();
