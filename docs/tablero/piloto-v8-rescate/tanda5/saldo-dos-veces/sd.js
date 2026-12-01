/* Capa de maqueta «saldo-dos-veces» (tanda 5). NO es código de la app: dibuja la pregunta encima de la v8 real para la captura.
   <html data-sd="o|r"> elige la propuesta: o = ordenada (un paso antes de «Así arrancás» y una hoja al guardar una deuda nueva); r = arriesgada (una casilla junto al día, solo si ese día ya pasó).
   TEXTO NUEVO, SIN APROBAR: las tres frases de SD. Todo lo demás sale de t() (diccionario de la v8). Las cifras salen de los nodos y de monthPayments() de la app. */
(function () {
  const P = () => document.documentElement.getAttribute('data-sd') || '';
  const SD = {
    es: { q: '¿Ya pagaste algo de esto este mes?', nota: 'Lo que ya pagaste queda pagado este mes. Tu saldo no cambia.', ya: m => 'Ya pagué lo de ' + m },
    en: { q: 'Did you already pay any of this this month?', nota: 'What you already paid is marked paid for this month. Your balance stays the same.', ya: m => 'I already paid for ' + m }
  };
  const L = () => SD[S.lang === 'en' ? 'en' : 'es'], mes = () => monthName(today().getMonth());
  const E = window.sdE = window.sdE || { nombres: [], hecho: false, aplicado: false };
  /* «Sí»: el mes queda pagado sin bajar el saldo. En la maqueta se guarda como el pago «de antes del plan» de D1 (pre:1 + to: cuenta como pago de esa deuda este mes y no toca su saldo).
     D1 no cubre compras a cuotas (P1 c): para ellas se guarda un pago del mes sin tocar las cuotas que faltan. Qué se guarda de verdad lo decide el hilo de la app. */
  function marcar(ids) {
    const mp = monthPayments(), n = today();
    ids.forEach(id => {
      const d = S.debts.find(x => x.id === id), x = mp.find(r => r.d.id === id); if (!d || !x || x.paid) return;
      const dia = Math.min(dueThisMonth(d), n.getDate()), f = localISO(new Date(n.getFullYear(), n.getMonth(), dia)), tot = Math.round(x.amount);
      if (d.type === 'cuotas') S.payments.push({ id: uid(), debt: id, date: f, total: tot, interest: tot, ins: 0, sd: 1 }); // capital 0: no suma «horas a casa»
      else S.payments.push({ id: uid(), debt: 'sd' + id, date: f, total: tot, interest: tot, ins: 0, pre: 1, to: id, sd: 1 });
    });
    save(true); render();
  }
  window.sdMarcar = marcar;
  const porNombre = ns => S.debts.filter(d => ns.includes(d.name)).map(d => d.id);
  // ---------- ORDENADA · un paso antes de «Así arrancás», con la casilla que Armá tu plan ya usa («No la sé»)
  function pasoPregunta() {
    if (typeof wiz === 'undefined' || !wiz || wiz.step !== 5 || E.hecho) return;
    const s = document.querySelector('#view section.wiz'); if (!s || s.dataset.sd) return; s.dataset.sd = '1'; s.classList.add('sd-paso');
    const h = s.querySelector('h1.onb-q'); h.textContent = L().q;
    const p = document.createElement('p'); p.className = 'lead sd-nota'; p.textContent = L().nota; h.after(p);
    s.querySelectorAll('.wz-top,.wz-starts,.wz-lbl,.wz-zero,section.wiz>p.hint').forEach(e => e.classList.add('sd-fuera'));
    const sum = s.querySelector('#wSum'); if (sum) sum.closest('.wz-card').classList.add('sd-fuera');
    const W = wizAll(), filas = s.querySelector('.wz-rows');
    filas.querySelectorAll('.wz-row').forEach(b => {
      const sp = b.querySelector('span'), nombre = sp.childNodes[0].textContent.trim(), sm = sp.querySelector('small'), d = W.find(x => x.name === nombre);
      const l = document.createElement('label'); l.className = 'wz-check sd-fila'; l.dataset.n = nombre;
      l.innerHTML = '<input type="checkbox"><span class="sd-n"></span><strong></strong>';
      l.querySelector('.sd-n').append(nombre); const sm2 = document.createElement('small'); sm2.className = 'hint';
      sm2.textContent = sm.textContent + (d ? ' · ' + t('due_day', { day: ordDay(Math.min(d.due, daysIn(today().getFullYear(), today().getMonth()))) }) : ''); l.querySelector('.sd-n').append(sm2);
      l.querySelector('strong').textContent = b.querySelector('strong').textContent; b.replaceWith(l);
    });
    const fin = s.querySelector('[data-action="wiz-finish"]'), sig = fin.cloneNode(false); sig.removeAttribute('data-action'); sig.textContent = t('ob_next'); sig.className = fin.className + ' sd-sig'; fin.replaceWith(sig);
    sig.addEventListener('click', () => { E.nombres = [...s.querySelectorAll('.sd-fila')].filter(l => l.querySelector('input').checked).map(l => l.dataset.n); E.hecho = true; render(); });
  }
  // al terminar Armá tu plan: lo marcado queda pagado este mes
  function alTerminar() {
    if (E.aplicado || typeof wiz === 'undefined' || wiz || !S || S.planDone !== true) return; if (P() === 'o' && !E.hecho) return;
    E.aplicado = true; if (E.nombres.length) marcar(porNombre(E.nombres));
  }
  // ---------- ORDENADA · al guardar una deuda nueva en Deudas: la hoja de dos botones que la app ya usa («¿Pagaste todo lo de {name} este mes?»)
  function hojaPregunta(d) {
    const x = monthPayments().find(r => r.d.id === d.id); if (!x || x.paid) return;
    const w = payWord(d, x.amount);
    openSheet(`<h3>${L().q}</h3><div class="cajitas uno" id="sdCaj">${cajita('', '', '', esc(d.name) + (w ? ' · ' + w : '') + ' · ' + t('due_day', { day: ordDay(dueThisMonth(d)) }), money(x.amount), '')}</div><div class="btnrow pa-btns"><button class="btn wide apricot" id="sdSi">${t('yp_yes')}</button><button class="btn wide soft" id="sdNo">${t('yp_still')}</button></div><p class="hint" id="sdNota">${L().nota}</p>`);
    document.getElementById('sdSi').addEventListener('click', () => { closeSheet(true); marcar([d.id]); });
    document.getElementById('sdNo').addEventListener('click', () => closeSheet(true));
  }
  // ---------- ARRIESGADA · una casilla junto al día, solo cuando ese día ya pasó este mes
  function casilla() {
    const due = document.getElementById('wDue') || document.getElementById('dDue'); if (!due) return;
    const fila = due.closest('.two'), v = +due.value, pasa = /^\d{1,2}$/.test(due.value.trim()) && v >= 1 && v <= today().getDate();
    let w = document.getElementById('sdYaWrap');
    if (!w) { w = document.createElement('div'); w.id = 'sdYaWrap'; w.innerHTML = `<label class="wz-check sd-ya"><input type="checkbox" id="sdYa"><span></span></label><p class="hint" id="sdYaH"></p>`; w.querySelector('span').textContent = L().ya(mes()); w.querySelector('#sdYaH').textContent = L().nota;
      const ancla = document.getElementById('wCuoR') || document.getElementById('dCuoR') || fila; ancla.after(w);
      w.querySelector('#sdYa').addEventListener('change', () => { w.classList.toggle('sd-on', w.querySelector('#sdYa').checked); cuotas(); const r = document.getElementById('wCuoR'); if (r) delete r.dataset.sd; if (w.querySelector('#sdYa').checked) cuoLinea(); else { const i = document.getElementById('wLeft'); if (i) i.dispatchEvent(new Event('input', { bubbles: true })); } }); }
    w.style.display = pasa ? '' : 'none'; if (!pasa) { w.querySelector('#sdYa').checked = false; w.classList.remove('sd-on'); } cuotas();
    cuoLinea();
  }
  // compra a cuotas con la casilla marcada: «Termina en» corre un mes, con la misma cuenta que usa Deudas cuando el mes ya está pagado (cuoEnd con paid = true)
  function cuoLinea() {
    const r = document.getElementById('wCuoR'), c = document.getElementById('sdYa'), on = document.querySelector('#wType .on'); if (!r || !c || !on || on.dataset.v !== 'cuotas' || !c.checked) return;
    const q = num('wMin'), n = Math.round(num('wLeft')), due = Math.round(num('wDue')); if (!(q > 0) || !(n >= 1)) return;
    const e = cuoEnd(due, n, true), h = t('wz_cuo_calc', { amount: money(q * n), month: monthName(e.m), year: e.y }); if (r.dataset.sd !== h) { r.dataset.sd = h; r.innerHTML = h; }
  }
  // compra a cuotas: con la casilla marcada, la pregunta ya no dice «contando la de este mes» (las dos frases existen: wz_cuo_left_now_l y wz_cuo_left_l)
  function cuotas() { const l = document.getElementById('wLeftL') || document.querySelector('label[for="dLeft"]'), c = document.getElementById('sdYa'); if (!l || !l.offsetParent) return; const tx = t(c && c.checked ? 'wz_cuo_left_l' : 'wz_cuo_left_now_l'); if (l.textContent !== tx) l.textContent = tx; } // solo si cambia: escribir siempre dispara al observador sin fin
  document.addEventListener('input', e => { if (P() === 'r' && e.target && (e.target.id === 'wDue' || e.target.id === 'dDue')) casilla(); }, true);
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('[data-action]'); if (!b) return; const a = b.dataset.action;
    if (P() === 'r' && (a === 'wiz-add' || a === 'wiz-next')) { const c = document.getElementById('sdYa'), n = document.getElementById('wName'); if (c && c.checked && n && n.value.trim()) E.nombres.push(n.value.trim()); }
    if (a === 'debt-save' && !b.dataset.id) { const antes = S.debts.map(d => d.id), c = document.getElementById('sdYa'), ya = !!(c && c.checked);
      setTimeout(() => { const nu = S.debts.find(d => !antes.includes(d.id)); if (!nu) return; if (P() === 'o') hojaPregunta(nu); else if (ya) marcar([nu.id]); }, 900); }
  }, true);
  let ocupado = false;
  function aplica() { if (ocupado) return; ocupado = true; try { const p = P(); if (p === 'o') pasoPregunta(); if (p === 'r') casilla(); if (p) alTerminar(); } catch (e) { console.error('sd', e); } ocupado = false; }
  new MutationObserver(aplica).observe(document.body, { childList: true, subtree: true });
  window.sdAplica = aplica; aplica();
})();
