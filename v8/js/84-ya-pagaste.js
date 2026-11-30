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
    return deudas.filter(d => ids.has(d.id) && d.balance > 0 && !isOnbDebt(d) && dueThisMonth(d) < dia && !(typeof monthRegK === 'function' ? monthRegK(d, ym) : monthRegular(d, ym)).length) /* 6v8.108 convención 7 (K179): con un pago de la bienvenida que cuenta para d, no pregunta por d */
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
    openSheet(`<h3>${t('q54_t')}</h3><p class="body">${t('q54_lead')}</p><div class="q54-filas">${filas}</div><div class="btnrow"><button class="btn wide apricot" id="q54Save">${t('save')}</button></div>`, { k: 'q54', f: () => hoja(deudas) });
    let guardado = false; // 6v8.19 (Revisión, informe de las tandas 6 a 9): un doble clic no guarda dos veces; el botón no tiene data-action, así que la capa 26 no lo ve
    document.getElementById('q54Save').addEventListener('click', () => {
      if (guardado) return; guardado = true;
      const marcadas = new Set([...document.querySelectorAll('[data-q54]:checked')].map(x => x.dataset.q54));
      deudas.filter(d => marcadas.has(d.id)).forEach(d => S.payments.push(pagoAntes(d)));
      save(true); closeSheet(true); render(true);
    });
  }
  // 6v8.54 punto 5 y P12: los logros sin los pagos de antes van en la base, junto a achievements(), para que valga desde el primer render() del arranque.
  const terminar = wizFinish;
  wizFinish = function () {
    if (!wiz || !Array.isArray(wiz.debts)) return terminar.apply(this, arguments);
    const viejas = new Set(((wiz.base && wiz.base.debts) || []).map(d => d.id));
    const nuevas = wiz.debts.filter(d => !viejas.has(d.id) && !isOnbDebt(d)).map(d => d.id);
    const resultado = terminar.apply(this, arguments), deudas = candidatas(S.debts, nuevas);
    if (deudas.length) {
      // punto 10 (Wil, 25 nov 14:32:48Z, «Al cerrar la hoja»): el aviso que dejó Armá tu plan («Tu plan está listo.», o el del pago que subió)
      // no sale encima de la hoja: se guarda y sale cuando la hoja se cierra, con «Guardar» o de cualquier otra forma. window.__v8Q54Aviso = false lo apaga.
      const e = document.getElementById('toast'), m = window.__v8Q54Aviso !== false && e && e.classList.contains('on') && !e._ach ? e.textContent : '';
      if (m) { clearTimeout(e._t); e.classList.remove('on'); }
      hoja(deudas);
      const sh = document.getElementById('sheet');
      if (m && sh) { const o = new MutationObserver(() => { if (sh.classList.contains('open')) return; o.disconnect(); toast(m); }); o.observe(sh, { attributes: true, attributeFilter: ['class'] }); }
    }
    return resultado;
  };
  window.__q54Pago = pagoAntes;
  window.__q54Candidatas = candidatas;
})();
