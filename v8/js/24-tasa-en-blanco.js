/* spec 6v8.14 (pruebas adversariales de la v8, H1, 14 nov) · en la hoja de una deuda (agregar o cambiar), la tasa en blanco se guardaba como 0 %:
   el plan salía más corto, con ₡0 de intereses, y se iba el aviso de tasa supuesta. Ahora la tasa en blanco es una tasa que la persona no dio:
   se guarda como el «No la sé» de Armá tu plan (wizRead: apr = capRate(), aprUnknown = true), con los mismos avisos que ya existen
   (st_rate_t en Hoy, dv_apr_guess en la hoja, tot_row_guess). Un «0» escrito sigue siendo 0 %. Las compras a cuotas no tienen tasa (0, F1).
   Ninguna frase nueva; ninguna regla de cálculo nueva (la del tope de «No la sé» ya está aprobada). Las pruebas lo apagan con window.__v8TasaBlanco = false. */
(function () {
  if (typeof debtSave !== 'function' || typeof capRate !== 'function' || typeof save !== 'function') return;
  const original = debtSave;
  window.__v8TasaBlanco = true;
  debtSave = function (id) {
    const f = document.getElementById('dApr'), tipo = (document.querySelector('#dType .on') || { dataset: { v: 'loan' } }).dataset.v;
    if (!window.__v8TasaBlanco || !f || f.disabled || tipo === 'cuotas' || f.value.trim() !== '') return original.apply(this, arguments);
    const r0 = capRate(), antes = new Set(S.debts.map(d => d.id)), guardar = save;
    f.value = String(r0);   // la cuenta de la hoja (budgetAfterAdd, «Tu pago al mes pasa a») usa la misma tasa que quedará guardada
    let marcada = false;
    save = function () {   // se marca justo antes del primer guardado de la hoja, para que lo que se dibuja después ya la tenga como supuesta
      if (!marcada) { marcada = true; const d = id ? S.debts.find(x => x.id === id) : S.debts.find(x => !antes.has(x.id));
        if (d && d.type !== 'cuotas' && d.apr === r0) { d.aprUnknown = true; d.aprAssumed = false; } }
      return guardar.apply(this, arguments);
    };
    try { return original.apply(this, arguments); }
    finally { save = guardar; if (f.isConnected && !marcada) f.value = ''; }   // si la hoja no guardó (un error), el campo vuelve a quedar en blanco
  };
})();
