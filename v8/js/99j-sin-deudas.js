/* spec 6v8.93 (B011, K157; Wil 29 nov 05:55:34Z, «Dejar solo «¿Y si…?»»; afina 8d.5 solo sin ninguna deuda):
   sin ninguna deuda anotada, la tarjeta «Tu plan» de Deudas pierde el título, el monto, la frase (#planHead), la línea del orden y «Cambiar mi pago»;
   queda «¿Y si…?». Con deudas en ₡0 no cambia nada. S.budget no se toca. Sin texto nuevo.
   El recorrido de Deudas sin deudas pierde el paso «Tu plan» (lo que iluminaba ya no está; lectura del Constructor, 6v8.93 punto 4).
   window.__v8SinDeudas = false lo apaga. Prueba: pruebas/v8/k157.cjs (sección sd) */
(function () {
  if (typeof render !== 'function') return;
  const on = () => window.__v8SinDeudas !== false && typeof S === 'object' && Array.isArray(S.debts) && S.debts.length === 0;
  function run() {
    if (!on()) return;
    const c = document.querySelector('#view #planCard'); if (!c) return;
    c.querySelectorAll('#planHead, #planOrder, #planEnd, [data-action=budget]').forEach(e => e.remove());
    c.classList.add('sd-solo-ysi');
  }
  (window.__v8runs = window.__v8runs || []).push(run);
  if (typeof TIPS === 'object' && typeof TIPS.debts === 'function') {
    const orig = TIPS.debts;
    TIPS.debts = function () { const L = orig.apply(this, arguments); return on() ? L.filter(x => !(x && x.sel === '#planHead')) : L; };
  }
})();
