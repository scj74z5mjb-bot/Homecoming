/* Sonda del revisor: un K165 de mentira, escrito desde el spec 6v8.98, para ver qué atrapa la comparación. No es el código del Constructor. */
/* Revisión agregó dos errores que se pueden plantar, para la segunda revisión: avisoDoble (el aviso se pide dos veces) y avisoEscondido (el aviso se apaga a los 50 ms). Sin ellos hace lo mismo que antes. */
(function(){
  const MUT = __MUT__;
  const has = m => MUT.indexOf(m) >= 0;
  const origSave = window.debtSave, origNote = window.debtBudNote;
  const c123 = () => window.__v8PreguntaPago !== false && !S.debts.some(d => d.balance > .005) && S.budget > .005;
  const esNueva = () => { const bt = document.querySelector('#sheet [data-action=debt-save]'); return !(bt && bt.dataset.id); };
  window.debtBudNote = function(){
    origNote.apply(this, arguments);
    const el = document.getElementById('dBudNote'); if (!el) return;
    const sube = el.style.display !== 'none';
    if (esNueva() && ((c123() && sube && !has('lineaQueda')) || has('lineaNunca'))) el.style.display = 'none';
  };
  let abierta = false;
  const avisar = m => { toast(m); if (has('avisoDoble')) toast(m); if (has('avisoEscondido')) setTimeout(() => { const e = document.getElementById('toast'); if (e) e.classList.remove('on'); }, 50); };
  window.debtSave = function(id){
    if (id) return origSave(id);
    if (abierta) return;
    origNote();
    const el = document.getElementById('dBudNote');
    const sube = !!el && el.style.display !== 'none';
    window.debtBudNote();
    if (!(c123() && sube)) {
      const B0 = S.budget; const r = origSave(id);
      if (has('avisoD8') && !document.querySelector('#sheet.open') && S.budget > B0 + .005) toast(t('sh_debt_budget_up', {amount: money(S.budget)}));
      return r;
    }
    const B = S.budget;
    const es = has('siempreEs') ? true : S.lang !== 'en';
    const q = (es ? 'Anotaste que pagás {b} al mes a tus deudas. ¿Eso ya incluye esta deuda?' : 'You wrote down that you pay {b} a month toward your debts. Does that already include this debt?').replace('{b}', money(B));
    abierta = true;
    ask(q, es ? 'Sí, la incluye' : 'Yes, it does', has('rojo'), es ? 'No, es aparte' : "No, it's extra").then(y => {
      abierta = false;
      if (!y && has('noNoGuarda')) return;
      origSave(id);
      if (document.querySelector('#sheet.open')) return; /* no se guardó: error en la hoja u otra pregunta */
      if (y) {
        if (has('doble')) { const d = S.debts[S.debts.length - 1]; S.debts.push(Object.assign({}, d, {id: d.id + 'x'})); }
        S.budget = has('siDejaB') ? B : Math.max(B, mins());
        if (has('marca')) S.addFirst = 'si';
        save(); render(true);
        if (S.budget > B + .005) avisar(t('sh_debt_budget_up', {amount: money(S.budget)}));
      } else {
        avisar(has('avisoRaro') ? 'Tu pago al mes pasa a ' + money(S.budget) + ' (más o menos), ojo.' : has('avisoOtroIdioma') ? I18N[S.lang === 'en' ? 'es' : 'en'].sh_debt_budget_up.replace('{amount}', money(S.budget)) : t('sh_debt_budget_up', {amount: money(S.budget)}));
      }
    });
  };
})();
