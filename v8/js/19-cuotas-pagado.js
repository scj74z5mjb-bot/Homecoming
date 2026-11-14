/* spec 6v8.1 fila 32 (PASE fila 32, Wil 14 nov 07:05:16Z: «Una parada y la hoja dice pagado») · en la hoja «Tus cuotas», la fila de una compra
   cuya cuota de este mes ya está anotada dice «pagado el N» (paid_on, con el día del pago anotado; de otro mes, «pagado el N mes.», 6bt.1) en vez de «toca pagar el N». Sin pagar, como
   antes (cuoRow de la app). Lo pagado sale de monthPayments() (paid), igual que Hoy y el paso 5. Ninguna frase nueva para Wil (paid_on_m es la de 6bt.1, ya aprobada); ninguna cifra cambia. */
(function () {
  if (typeof shCuotas !== 'function' || typeof monthPayments !== 'function') return;
  // la regla 6bt.1 de la v7.115 (Wil, 12 nov 18:56:09Z): un pago de otro mes dice el mes («pagado el 15 nov.» / «paid on Nov 15»).
  // Con la v7.115 unida se usa su paidOn(); mientras tanto, la misma regla y la misma clave paid_on_m, para que la hoja diga lo mismo que las otras listas
  if (!I18N.es.paid_on_m) { Object.assign(I18N.es, { paid_on_m: 'pagado el {day} {month}' }); Object.assign(I18N.en, { paid_on_m: 'paid on {month} {day}' }); }
  const pagoDe = iso => { if (typeof paidOn === 'function') return paidOn(iso); const d = new Date(iso + 'T12:00'), n = today();
    return d.getMonth() === n.getMonth() && d.getFullYear() === n.getFullYear() ? t('paid_on', { day: ordDay(d.getDate()) }) : t('paid_on_m', { day: d.getDate(), month: t('months_abbr').split(',')[d.getMonth()] }); };
  window.__v8PagoDe = pagoDe;
  const antes = shCuotas;
  window.__v8CuoPagado = true; // las pruebas lo apagan con MUTANTE
  shCuotas = function () {
    const r = antes.apply(this, arguments);
    if (!window.__v8CuoPagado) return r;
    const lista = document.querySelector('#sheet #cuoList'); if (!lista) return r;
    const mp = monthPayments();
    lista.querySelectorAll('[data-action=dhist][data-id]').forEach(b => {
      const d = S.debts.find(x => x.id === b.dataset.id), x = mp.find(y => y.d && y.d.id === b.dataset.id), sm = b.querySelector('.name>small');
      if (!d || !x || !x.paid || !x.paid.date || !sm || !(d.balance > .005)) return;
      sm.innerHTML = `${t('cuo_row', { cuota: money(minUp(d)), n: cuoLeft(d) })} · ${pagoDe(x.paid.date)}`;
    });
    return r;
  };
})();
