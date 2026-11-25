/* spec 6v8.54 · Al terminar Armá tu plan, pagos anteriores ya anotados. */
(function () {
  if (typeof wizFinish !== 'function' || typeof openSheet !== 'function') return;
  Object.assign(I18N.es, {
    q54_t: '¿Ya pagaste alguna de estas este mes?',
    q54_lead: 'Tocaba pagarlas antes de hoy. Marcá las que ya pagaste y no te las vuelvo a pedir. El saldo que escribiste no cambia.'
  });
  Object.assign(I18N.en, {
    q54_t: 'Did you already pay any of these this month?',
    q54_lead: "They were due before today. Check the ones you already paid and I won't ask for them again. The balance you entered stays the same."
  });
  const fechaDe = d => {
    const n = today();
    return localISO(new Date(n.getFullYear(), n.getMonth(), dueThisMonth(d)));
  };
  const candidatas = (deudas, idsNuevas) => {
    const ids = new Set(idsNuevas), ym = localISO().slice(0, 7), dia = today().getDate();
    return deudas.filter(d => ids.has(d.id) && d.balance > 0 && !isOnbDebt(d) && dueThisMonth(d) < dia && !monthRegular(d, ym).length)
      .sort((a, b) => dueThisMonth(a) - dueThisMonth(b));
  };
  const pagoAntes = d => {
    const cuotas = debtType(d) === 'cuotas', total = cuotas ? cents(d.min) : Math.ceil(d.min - .005), ins = debtType(d) === 'loan' ? (+d.ins || 0) : 0;
    const B = +d.balance || 0, apr = +d.apr || 0, S0 = (B + total - ins) / (1 + apr / 1200);
    let interest = cuotas ? 0 : estInterest(S0, apr, S.cur);
    if (!cuotas) {
      const disponible = total - ins;
      interest = disponible <= 0 ? 0 : interest >= disponible ? disponible : interest;
    }
    return { id: uid(), debt: d.id, date: fechaDe(d), total, interest, ins, antes: 1 };
  };
  function hoja(deudas) {
    const n = today();
    const filas = deudas.map(d => {
      const dia = dueThisMonth(d), fecha = t('date_dm', { day: ordDay(dia), month: monthName(n.getMonth()) });
      return `<label class="q54-fila"><input type="checkbox" data-q54="${esc(d.id)}"><span>${esc(d.name)}<small>${t('focus_body_late', { date: fecha })}</small></span></label>`;
    }).join('');
    openSheet(`<h3>${t('q54_t')}</h3><p class="body">${t('q54_lead')}</p><div class="q54-filas">${filas}</div><div class="btnrow"><button class="btn wide" id="q54Save">${t('save')}</button></div>`, { k: 'q54', f: () => hoja(deudas) });
    let guardado = false; // 6v8.19 (Revisión, informe de las tandas 6 a 9): un doble clic no guarda dos veces; el botón no tiene data-action, así que la capa 26 no lo ve
    document.getElementById('q54Save').addEventListener('click', () => {
      if (guardado) return; guardado = true;
      const marcadas = new Set([...document.querySelectorAll('[data-q54]:checked')].map(x => x.dataset.q54));
      deudas.filter(d => marcadas.has(d.id)).forEach(d => S.payments.push(pagoAntes(d)));
      save(true); closeSheet(true); render(true);
    });
  }
  // 6v8.54 punto 5 y P12: un pago de antes (antes: 1) no da logros. Ningún logro lo ve: ni al ganarse (checkAchievements, el álbum),
  // ni al deshacer, ni los de horas, ni en «gave» de un pago de verdad después (K123; voto de Wil «El Constructor, al unir», 25 nov).
  if (typeof ACH !== 'undefined' && Array.isArray(ACH)) ACH.forEach(a => {
    const f = a.done; if (typeof f !== 'function' || f.__sinAntes) return;
    a.done = function () {
      const P = S && Array.isArray(S.payments) ? S.payments : null;
      if (!P || !P.some(p => p && p.antes)) return f.apply(this, arguments);
      S.payments = P.filter(p => !(p && p.antes));
      try { return f.apply(this, arguments); } finally { S.payments = P; }
    };
    a.done.__sinAntes = true;
  });
  const terminar = wizFinish;
  wizFinish = function () {
    if (!wiz || !Array.isArray(wiz.debts)) return terminar.apply(this, arguments);
    const viejas = new Set(((wiz.base && wiz.base.debts) || []).map(d => d.id));
    const nuevas = wiz.debts.filter(d => !viejas.has(d.id) && !isOnbDebt(d)).map(d => d.id);
    const resultado = terminar.apply(this, arguments), deudas = candidatas(S.debts, nuevas);
    if (deudas.length) hoja(deudas);
    return resultado;
  };
  window.__q54Pago = pagoAntes;
  window.__q54Candidatas = candidatas;
})();
