/* Hoy, cajita «Tu deuda, en horas de trabajo»: «unos {m} meses de trabajo» con el salario de la persona (spec 6v8.39, PASE fila 48 a;
   Wil 17 nov, tarjeta de 14:43:18Z «Sí, deuda ÷ salario en todos», y «1. Dale» de 22:32:07Z a qué deudas cuentan).
   Antes (6al.4): {m} = round(horas de la cajita ÷ 173). Ahora: {m} = round(deuda de la cajita ÷ S.salary), con los montos al céntimo:
   se cuenta en céntimos enteros para que un empate en x,5 suba siempre (Revisión, hallazgo 10, 18 nov: con coma flotante 1,5 daba 1,4999…).
   La deuda de la cajita es la misma que usa vToday para las horas (6l D2 y D9): si hay al menos una deuda con saldo y tasa mayor que 0,
   todas menos las compras a cuotas; si no hay ninguna, todas. Sale solo sin «{n} h menos» (hoursFloor() < 1), con salario y con {m} ≥ 2.
   Sin texto nuevo: h_months. No toca las horas de la cajita, «{n} h menos», el tarrito, las metas de 173 h ni el motor.
   Corre después de render() (__v8runs) y solo cambia la línea de abajo de #hoursCard. */
(function () {
  if (typeof hourly !== 'function' || typeof hoursFloor !== 'function' || typeof t !== 'function') return;
  function deudaCajita() {
    const hot = S.debts.some(d => d.balance > .005 && d.apr > 0);
    return S.debts.reduce((s, d) => s + (hot && d.type === 'cuotas' ? 0 : Math.round(d.balance * 100)), 0);   // en céntimos enteros (6v8.39: los montos cuentan al céntimo)
  }
  function meses() {
    const hc = document.querySelector('#view #hoursCard'); if (!hc) return;
    if (!(hourly() > 0) || hoursFloor() >= 1) return;   // sin salario no hay línea; con pagos manda «{n} h menos» (la app ya la pinta)
    const D = deudaCajita(), Sc = Math.round(S.salary * 100), m = Sc > 0 ? Math.floor((2 * D + Sc) / (2 * Sc)) : 0;   // round(D ÷ Sc) exacto con enteros; salario < ½ céntimo: sin línea
    let sub = hc.querySelector(':scope > .sub');
    if (m >= 2) {
      const txt = t('h_months', { m });
      if (!sub) { sub = document.createElement('span'); sub.className = 'sub'; hc.insertBefore(sub, hc.querySelector(':scope > .chev')); }   // en su lugar: después del número, antes de «›»
      if (sub.textContent !== txt) sub.textContent = txt;
    } else if (sub) sub.remove();
  }
  (window.__v8runs = window.__v8runs || []).push(meses);
  meses();
})();
