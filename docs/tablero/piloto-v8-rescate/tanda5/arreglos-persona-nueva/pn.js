/* Capa de maqueta «arreglos-persona-nueva» (tanda 5). NO es código de la app: retoca la pantalla ya pintada para la captura.
   <html data-pn="a1|a2|b1|b2"> elige la propuesta. Todo texto sale de t() (diccionario de la v8); toda cifra, de un nodo que la app ya pintó. */
(function () {
  const P = () => document.documentElement.getAttribute('data-pn') || '';
  const onbSola = () => typeof S !== 'undefined' && S && S.onboarded && Array.isArray(S.debts) && S.debts.some(isOnbDebt) && needsPlan();
  // ---------- (a) Hoy y Deudas antes de armar el plan
  function a1() {
    if (!onbSola()) return;
    const v = document.getElementById('view');
    const l = v.querySelector('.pila .linea');
    if (l && !l.dataset.pn) { // se queda el nombre; se va «Toca pagar el {date}.» (focus_body)
      l.dataset.pn = '1'; const br = l.querySelector('br'); if (br) { while (br.nextSibling) br.nextSibling.remove(); br.remove(); }
    }
    const d = v.querySelector('.pila .door'); if (d) d.classList.add('pn-fuera'); // «Recordármelo en el calendario» escribiría el 15 en el calendario del teléfono
    // Deudas: la fila de la deuda de la bienvenida pierde « · toca pagar el 15» (due_day)
    const dia = t('due_day', { day: ordDay(dueThisMonth(S.debts.find(isOnbDebt))) });
    v.querySelectorAll('.row-btn small').forEach(s => { if (s.dataset.pn) return; const pt = [...s.querySelectorAll('.pt')], u = pt[pt.length - 1]; if (!u || u.textContent.trim() !== dia) return; s.dataset.pn = '1'; u.remove(); const a = pt[pt.length - 2]; if (a) a.textContent = a.textContent.replace(/[\s\u00a0]*·[\s\u00a0]*$/, ''); s.removeAttribute('data-pt'); });
    v.querySelectorAll('.dcar-sub').forEach(s => { if (!s.dataset.pn && s.textContent.trim() === dia) { s.dataset.pn = '1'; s.textContent = ''; } });
  }
  function a2() {
    if (!onbSola() || typeof tab === 'undefined' || tab !== 'today') return;
    const v = document.getElementById('view'), b = v.querySelector('.pila .pila-body') || v.querySelector('.pila .fr-body'), hc = document.getElementById('hoursCard');
    if (!b || !hc || b.dataset.pn) return; b.dataset.pn = '1'; b.classList.add('pn-a2');
    const num = hc.querySelector('.num').innerText.replace(/\s+/g, ' ').trim(), sub = hc.querySelector('.sub').innerText.trim(), eb = hc.querySelector('.eyebrow').textContent;
    const big = b.querySelector('.big'), eye = b.querySelector('.eyebrow'), lin = b.querySelector('.linea'), btn = b.querySelector('.btn'), door = b.querySelector('.door');
    // el número grande: las horas (el mismo nodo de la cajita «Tu deuda, en horas de trabajo»); tocarlo abre la misma hoja
    big.innerHTML = '<button class="pn-horas" type="button">' + num + '</button>'; big.querySelector('button').addEventListener('click', () => hc.click());
    eye.textContent = eb; lin.textContent = sub;
    // el único botón: «Armá tu plan» (st_plan_t); toca el paso 01, que sigue en la página
    const nb = btn.cloneNode(false); nb.removeAttribute('data-id'); nb.removeAttribute('data-amount'); nb.setAttribute('data-action', 'wiz-open'); nb.textContent = t('st_plan_t'); btn.replaceWith(nb);
    if (door) { const p = document.createElement('p'); p.className = 'pn-a2-b'; p.textContent = t('st_plan_b'); door.replaceWith(p); }
    hc.classList.add('pn-fuera');
    const s1 = v.querySelector('#stepsCard .step-row'); if (s1 && s1.innerText.indexOf(t('st_plan_t')) >= 0) s1.classList.add('pn-fuera'); // el paso 01 subió a la franja
  }
  // ---------- (b) el símbolo de la moneda dentro de cada campo de monto
  function b(puerta) {
    document.querySelectorAll('input[data-amt]').forEach(i => {
      if (i.closest('.pn-amt') || i.closest('.yp-amt') || i.classList.contains('rc-in')) return;
      const cs = getComputedStyle(i), w = document.createElement('div'); w.className = 'pn-amt';
      w.style.cssText = `height:${i.offsetHeight || 56}px;border:${cs.borderTopWidth} solid ${cs.borderTopColor};border-radius:${cs.borderRadius};background:${cs.backgroundColor}`;
      const enBienvenida = !!i.closest('.onb') && i.id === 'onbIn';
      const s = document.createElement(puerta && enBienvenida ? 'button' : 'span'); s.className = 'pn-sym' + (puerta && enBienvenida ? ' pn-puerta' : '');
      s.textContent = (S && S.cur) || '₡';
      s.style.fontSize = cs.fontSize; s.style.fontWeight = cs.fontWeight;
      if (puerta && enBienvenida) { s.type = 'button'; s.setAttribute('aria-label', t('set_currency')); s.insertAdjacentHTML('beforeend', '<svg viewBox="0 0 12 8" width="12" height="8" aria-hidden="true"><path d="M1.5 1.5 6 6l4.5-4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'); s.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); shCurrency(); }); }
      else s.setAttribute('aria-hidden', 'true');
      i.parentNode.insertBefore(w, i); w.appendChild(s); w.appendChild(i);
      // el rótulo ya no repite «(₡)»: queda «Monto» (ob_amount)
      const l = document.querySelector('label[for="' + i.id + '"]'); if (l && / \([^)]{1,4}\)$/.test(l.textContent) && l.textContent.indexOf(t('ob_amount')) === 0) l.textContent = t('ob_amount');
    });
  }
  let ocupado = false;
  function aplica() { if (ocupado) return; ocupado = true; try { const p = P(); if (p === 'a1') a1(); if (p === 'a2') a2(); if (p === 'b1') b(false); if (p === 'b2') b(true); } catch (e) { console.error('pn', e); } ocupado = false; }
  new MutationObserver(aplica).observe(document.body, { childList: true, subtree: true });
  window.pnAplica = aplica; aplica();
})();
