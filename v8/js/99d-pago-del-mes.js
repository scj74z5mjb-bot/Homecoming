/* spec 6v8.78 (P210, v2.1 APROBADA por Wil el 24 nov 22:04:57Z «Así, con los intereses primero»; punto 9 «Guardar lo que alcanza» 22:12:21Z; «Decidido: la pregunta»,
   «Aviso debajo de la pregunta» 22:02:13Z; textos de 4 d «Decir los intereses» 25 nov 00:57:41Z). «Anotar un pago extra» pregunta «¿De dónde salió esta plata?».
   · Nada viene marcado. Sin contestar, el botón no guarda: «Elegí de dónde salió esta plata.» 8 px debajo de la pregunta y filo rojo por dentro de la caja.
   · «De otro lado»: todo como hoy (shExtra, extraParts, extraConfirm sin cambio; pago `extra`).
   · «De lo que me llega al mes»: se guarda como «Ya pagué» sin tocar los campos: póliza que falta (insLeft), interés que falta (payInt) y payRec (puntos 1, 9 y 10).
     Cada deuda necesita saldo + interés que falta + póliza que falta (una compra a cuotas, su saldo). Se pasa como «Ya pagué»: tarjeta o préstamo con ₡1 o más de lo
     que necesita; compra a cuotas con más que cuoTop (4 a). Reparto en el orden de hoy, cada una hasta lo que necesita (4 b); se pasa de todo con más que la suma
     + ₡0,50 (4 c). Un solo pago: «¿Pagaste todo?» (6t.4) como «Ya pagué» (punto 3); con reparto no (4 e). Cajitas con el capital, como «Ya pagué» (2, 4 f).
   · El botón: «Anotar y pasar lo que sobra» si pasa; si no, confirm_extra solo con «De otro lado»; sin contestar o con «del mes», confirm_pay.
   window.__v8PagoDelMes = false la apaga (solo pruebas). */
(function(){
  if (typeof shExtra !== 'function' || typeof extraConfirm !== 'function' || typeof payRec !== 'function' || typeof payInt !== 'function') return;
  window.__v8PagoDelMes = window.__v8PagoDelMes !== false;
  try {
    Object.assign(I18N.es, {
      xfrom_q: '¿De dónde salió esta plata?', xfrom_mes: 'De lo que me llega al mes', xfrom_otro: 'De otro lado', xfrom_err: 'Elegí de dónde salió esta plata.',
      extra_pass_i: 'Con intereses, {name} debe {need}. Te sugiero pasar los otros {rest} a {next}.',
      extra_pass_ip: 'Con intereses y pólizas, {name} debe {need}. Te sugiero pasar los otros {rest} a {next}.',
      extra_pass_n_i: 'Con intereses, {name} debe {need}. Te sugiero repartir los otros {rest} así: {parts}.',
      extra_pass_n_ip: 'Con intereses y pólizas, {name} debe {need}. Te sugiero repartir los otros {rest} así: {parts}.',
      extra_over_all_i: 'Con intereses, tus deudas suman {total}. Anotá hasta esa cantidad.',
      extra_over_all_ip: 'Con intereses y pólizas, tus deudas suman {total}. Anotá hasta esa cantidad.',
      extra_over_one_i: 'Con intereses, {name} debe {need}.',
      extra_over_one_ip: 'Con intereses y pólizas, {name} debe {need}.' });
    Object.assign(I18N.en, {
      xfrom_q: 'Where did this money come from?', xfrom_mes: 'From what comes in each month', xfrom_otro: 'From somewhere else', xfrom_err: 'Choose where this money came from.',
      extra_pass_i: 'With interest, {name} owes {need}. I suggest moving the other {rest} to {next}.',
      extra_pass_ip: 'With interest and insurance, {name} owes {need}. I suggest moving the other {rest} to {next}.',
      extra_pass_n_i: 'With interest, {name} owes {need}. I suggest splitting the other {rest} like this: {parts}.',
      extra_pass_n_ip: 'With interest and insurance, {name} owes {need}. I suggest splitting the other {rest} like this: {parts}.',
      extra_over_all_i: 'With interest, your debts add up to {total}. Log up to that amount.',
      extra_over_all_ip: 'With interest and insurance, your debts add up to {total}. Log up to that amount.',
      extra_over_one_i: 'With interest, {name} owes {need}.',
      extra_over_one_ip: 'With interest and insurance, {name} owes {need}.' });
  } catch (e) {}
  const $q = id => document.getElementById(id);
  const esPrest = d => debtType(d) === 'loan', esCuo = d => debtType(d) === 'cuotas';
  // lo que trae «Ya pagué» sin tocar: [interés que falta, póliza que falta] en el mes ym
  function falta(d, ym){ if (esCuo(d)) return [0, 0]; const pp = esPrest(d) ? insLeft(d, ym) : 0; return [payInt(d, 0, 0, ym).pend, pp]; }
  // lo que necesita para quedar en cero este mes (punto 4)
  function necesita(d, ym){ const [ip, pp] = falta(d, ym); return cents(d.balance + ip + pp); }
  // un pago «del mes» de tot a d: {i, ins} como «Ya pagué» con los campos sin tocar; menos que la póliza que falta: todo es póliza (punto 9)
  function campos(d, tot, ym){ if (esCuo(d)) return { i: 0, ins: 0 }; const pp = esPrest(d) ? insLeft(d, ym) : 0;
    if (tot < pp - .005) return { i: 0, ins: cents(tot) }; return { i: payInt(d, tot, pp, ym).field, ins: pp }; }
  // ¿se pasa? (4 a, como «Ya pagué»)
  function sePasa(d, v, nec){ return esCuo(d) ? v > cuoTop(d) : v - nec >= DEUDA_EN_CERO - 1e-9; }
  // las partes con «del mes»: [{d, tot, i, ins}] o null si se pasa de todo (4 c)
  function partes(d, v, rid, ym){
    v = cents(v); const nd = necesita(d, ym);
    if (!sePasa(d, v, nd)) return [Object.assign({ d, tot: v }, campos(d, v, ym))];
    const R = extraRest(d), r = R.find(x => x.id === rid) || R[0], L = [d, ...(r ? [r] : []), ...R.filter(x => x !== r)];
    const N = L.map(x => necesita(x, ym)), top = cents(N.reduce((a, x) => a + x, 0)); if (v > top + .5 + 1e-9) return null;
    const P = []; let rem = v;
    L.forEach((x, j) => { if (!(rem > .005)) return; const k = cents(Math.min(rem, N[j])); if (!(k > .005)) return; P.push(Object.assign({ d: x, tot: k }, campos(x, k, ym))); rem = cents(rem - k); });
    return P;
  }
  // lo que baja la deuda, como la cajita de «Ya pagué» (con el redondeo de 6bh.3 b)
  function baja(x){ const pr = cents(x.tot - x.i - x.ins), k = Math.min(pr, x.d.balance); return pr - k > .005 && (esCuo(x.d) || pr - k < 1 - 1e-9) ? pr : Math.max(0, k); }
  // la forma del texto (4 d): con póliza pendiente «y pólizas», con interés pendiente «Con intereses», si no la de hoy
  function forma(base, L, ym){ const F = L.map(x => falta(x, ym)); return F.some(f => f[1] > .005) ? base + '_ip' : F.some(f => f[0] > .005) ? base + '_i' : base; }
  function aviso(d, v, rid, ym){
    const R = extraRest(d), P = partes(d, v, rid || (R[0] && R[0].id), ym);
    if (P && P.length > 1) { const nd = necesita(d, ym), rest = cents(P.slice(1).reduce((a, x) => a + x.tot, 0)), o = { name: esc(d.name), balance: money(d.balance), need: money(nd), rest: money(rest) };
      if (P.length === 2) return t(forma('extra_pass', [d], ym), { ...o, next: esc(P[1].d.name) });
      const F = fitRound(P.slice(1).map(x => x.tot), Math.round(rest));
      return t(forma('extra_pass_n', [d], ym), { ...o, parts: andList(P.slice(1).map((x, i) => t('wi_part', { amount: money(F[i]), name: esc(x.d.name) }))) }); }
    if (P) return '';
    if (R.length) { const L = [d, ...R]; return t(forma('extra_over_all', L, ym), { total: money(cents(L.reduce((a, x) => a + necesita(x, ym), 0))) }); }
    // spec 6v8.84 punto 3: la deuda de la bienvenida sola dice «En total debés …», con la cifra que diría la frase de siempre (con intereses, lo que necesita)
    if (typeof onbSolo === 'function' && onbSolo(d)) return t('extra_over_onb', { balance: money(forma('extra_over_one', [d], ym) === 'extra_over_one' ? d.balance : necesita(d, ym)) });
    return t(forma('extra_over_one', [d], ym), { name: esc(d.name), balance: money(d.balance), need: money(necesita(d, ym)) });
  }
  const modo = () => { const s = $q('xFromSeg'); if (!s) return null; const b = s.querySelector('button.on'); return b ? b.dataset.v : null; };
  const ymDe = () => okDate(($q('xDate') || {}).value || '').slice(0, 7);
  const setN = (i, x) => { const e = $q(i) && $q(i).querySelector('.num'); if (!e) return; e.textContent = x; e.className = 'num' + (x.length >= 13 ? ' xl' : x.length >= 11 ? ' lg' : ''); };
  function quitarAviso(){ const e = $q('xFromErr'); if (e) e.remove(); const s = $q('xFromSeg'); if (s) s.classList.remove('xfrom-mal'); }
  // después del upd() de la app: con «del mes» se rehace lo que depende de la regla; siempre, el rótulo del botón
  function upd2(){
    if (!$q('xFromSeg')) return; const m = modo(), btn = $q('xBtn');
    if (m === 'mes') {
      const v = num('xAmt'), d0 = S.debts.find(x => x.id === $q('xDebt').value), d = d0 && d0.balance > .005 ? d0 : null, sel = $q('xRest'), ym = ymDe();
      const P = v > 0 && d ? partes(d, v, sel.value, ym) : null, pass = !!(P && P.length > 1), over = v > 0 && d && !P;
      $q('xRestW').style.display = pass ? '' : 'none';
      const w = d && v > 0 ? aviso(d, v, sel.value, ym) : ''; $q('xPrev').innerHTML = w; $q('xPrev').classList.toggle('warn', !!over); $q('xPrev').classList.toggle('hint', !over && !!w);
      const K = P ? cents(P.reduce((a, x) => a + baja(x), 0)) : null, dt = okDate($q('xDate').value);
      setN('xB', K == null ? '—' : money(K)); setN('xH', K == null ? '—' : hrs(hoursNew(K, dt)) + ' h');
      btn.textContent = t(pass ? 'confirm_extra_pass' : 'confirm_pay'); return;
    }
    if (!m) { // sin contestar: «—» en las dos (Wil 25 nov 02:32:33Z, «Raya hasta contestar»), sin aviso ni «¿A dónde va lo que sobra?» y «Anotar el pago» (04:44:44Z, «Aviso hasta contestar»)
      setN('xB', '—'); setN('xH', '—'); const pv = $q('xPrev'); if (pv) { pv.innerHTML = ''; pv.classList.remove('warn', 'hint'); }
      const rw = $q('xRestW'); if (rw) rw.style.display = 'none'; btn.textContent = t('confirm_pay'); return; }
    if (btn.textContent !== t('confirm_extra_pass')) btn.textContent = t(m === 'otro' ? 'confirm_extra' : 'confirm_pay');
  }

  const shOrig = shExtra;
  shExtra = function(){
    const r = shOrig.apply(this, arguments);
    if (!window.__v8PagoDelMes) return r;
    try {
      const f = $q('xDate'), sel = $q('xDebt'); if (!f || !sel || $q('xFrom')) return r;
      let caja = f; while (caja.parentElement && !caja.parentElement.contains(sel)) caja = caja.parentElement;
      const w = document.createElement('div'); w.id = 'xFrom';
      w.innerHTML = `<label id="xFromL">${t('xfrom_q')}</label><div class="seg" id="xFromSeg" role="group" aria-labelledby="xFromL"><button type="button" data-v="mes" aria-pressed="false">${t('xfrom_mes')}</button><button type="button" data-v="otro" aria-pressed="false">${t('xfrom_otro')}</button></div>`;
      caja.parentElement.insertBefore(w, caja);
      w.querySelectorAll('#xFromSeg button').forEach(b => b.addEventListener('click', () => {
        w.querySelectorAll('#xFromSeg button').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        quitarAviso(); const a = $q('xAmt'); if (a) a.dispatchEvent(new Event('input')); upd2(); }));
      ['xAmt', 'xDebt', 'xRest', 'xDate'].forEach(id => { const e = $q(id); if (e) { e.addEventListener('input', upd2); e.addEventListener('change', upd2); } });
      upd2();
    } catch (e) {}
    return r;
  };

  const confOrig = extraConfirm;
  extraConfirm = function(){
    if (!window.__v8PagoDelMes || !$q('xFromSeg')) return confOrig.apply(this, arguments);
    const m = modo();
    if (!m) { const v = num('xAmt'); if (!(v > 0)) return; // monto vacío: como hoy, nada
      quitarAviso(); const s = $q('xFromSeg'), p = document.createElement('p'); p.id = 'xFromErr'; p.className = 'warn yp-warn'; p.setAttribute('role', 'alert'); p.textContent = t('xfrom_err');
      s.after(p); s.classList.add('xfrom-mal'); try { p.scrollIntoView({ block: 'center' }); } catch (e) {} return; }
    if (m === 'otro') return confOrig.apply(this, arguments);
    // «De lo que me llega al mes»: las mismas paradas que extraConfirm
    const v = num('xAmt'), d = S.debts.find(x => x.id === $q('xDebt').value);
    if (!d || !(d.balance > .005)) { closeSheet(true); render(true); return; }
    if (!(v > 0) || !isFinite(cents(v))) return;
    if (v < 1 && Math.abs(v - d.balance) >= .005) { toast(t('ob_err')); if ($q('xAmt')) $q('xAmt').focus(); return; }
    if (dateEarly('xDate')) return;
    const dt = okDate($q('xDate').value), ym = dt.slice(0, 7), rid = $q('xRest') ? $q('xRest').value : '', P = partes(d, v, rid, ym), reup = () => $q('xAmt').dispatchEvent(new Event('input'));
    if (!P) { reup(); return; }
    if (P.length > 1 && rid && !extraRest(d).some(x => x.id === rid)) { reup(); return; }
    if (P.length === 1) { // un solo pago: como «Anotar el pago» de «Ya pagué», con su pregunta (punto 3)
      const x = P[0], pr = cents(x.tot - x.i - x.ins); if (pr < 0) return;
      const A = payAsk(d, x.tot, pr, dt, null); if (A) { payPend = { id: d.id, tot: x.tot, i: x.i, ins: x.ins, date: dt, mes: null }; shPayAll(d, A); return; }
      payCommit(d.id, x.tot, x.i, x.ins, dt, false, null); return; }
    // reparto: cada parte un pago del mes de su deuda, con el mismo grp (4 e); sin la pregunta
    const gid = uid() + uid(), h0 = hoursFloor(), R = [];
    for (const x of P) { const PR = payRec(x.d, x.d.id, x.tot, x.i, x.ins, dt, false, uid()); if (!PR) { reup(); return; } R.push([x.d, PR]); }
    R.forEach(([dd, PR]) => { PR.rec.grp = gid; S.payments.push(PR.rec); dd.balance = PR.nb; });
    dropOnb(); markGave(); const ph = hoursFloor() - h0; rollNext = true; save(); closeSheet();
    setTimeout(() => { transition(() => render(true)); toast(t('pay_toast_n', { n: P.length, hours: hrs(ph) })); }, 260);
  };
  window.__v8PagoDelMesRef = { necesita, partes, campos, sePasa, falta }; // para las pruebas
})();
