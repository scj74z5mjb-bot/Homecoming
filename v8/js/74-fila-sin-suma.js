/* spec 6v8.80 (punto 5 de la revisión de la v8; Wil 24 nov 22:04Z «4 5 6 propuestas me gustaron» y 22:25:18Z «tomemos el riesgo, démosle antes de la beta»).
   La regla de la maqueta de Diseño (puntos-456/maqueta2/m5.cjs):
   · en Deudas, «El camino a casa», la línea chica de cada parada pierde solo el pedazo de payWord() (la suma «mínimo ₡X + ₡Y», «cuota …», «… + …» o la
     palabra sola «mínimo», «cuota»); «Este mes ₡X», «con esto queda en cero», «pagado el …» y el día se quedan. El «·» de «Este mes» no queda suelto;
   · la hoja de la deuda (shHist), solo si su fila traía la suma: debajo de «Sus datos», «Este mes» con el monto y dos filas: el rótulo del pago de «Sus datos»
     con dueMin(d) y «Lo de más» con el resto. Las mismas cifras que tenía la fila. Sin texto nuevo.
   window.__v8FilaSinSuma = false la apaga (solo pruebas). */
(function(){
  if (typeof render !== 'function' || typeof payWord !== 'function' || typeof monthPayments !== 'function') return;
  window.__v8FilaSinSuma = window.__v8FilaSinSuma !== false;
  const q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const limpio = s => String(s).replace(/[ \s]*·\s*$/, '').replace(/\s+/g, ' ').trim();
  // las filas de «Cuánto va a cada deuda este mes», con la misma condición que vDebts(): plan que termina, no debajo de los intereses, más de una con saldo
  function filasMes(){
    const live = S.debts.filter(d => d.balance > .005); if (live.length < 2) return [];
    try { if (!plan().ok) return []; if (S.budget <= monthCost()) return []; return monthPayments(); } catch (e) { return []; }
  }
  // la suma de una deuda: { mes, min, mas } o null (sin suma en su fila: pagada, queda en cero, o solo el mínimo)
  function sumaDe(d, L){ const x = (L || filasMes()).find(y => y.d === d || (y.d && y.d.id === d.id)); if (!x || x.paid || x.clears) return null;
    const mn = dueMin(d); return x.amount > mn ? { mes: x.amount, min: mn, mas: x.amount - mn } : null; }

  function quitar(){
    if (!window.__v8FilaSinSuma) return;
    const lineas = qa('#view .rc-ruta [data-action=dhist] small.rc-linea-chica:not([data-fs])'); if (!lineas.length) return;
    const L = filasMes();
    lineas.forEach(sm => {
      sm.dataset.fs = '1';
      const b = sm.closest('[data-action=dhist]'), d = b && S.debts.find(z => z.id === b.dataset.id); if (!d) return;
      const x = L.find(y => y.d === d); if (!x || x.paid || x.clears) return;
      const w = limpio(payWord(d, x.amount)); if (!w) return;
      // en pedazos (span.pt de 13-partes-enteras.js) o, sin día, un texto suelto después de «Este mes»
      const pt = qa(':scope > span.pt:not(.rc-este-mes)', sm).find(p => limpio(p.textContent) === w);
      const tn = !pt && [...sm.childNodes].find(n => n.nodeType === 3 && limpio(n.nodeValue) === w);
      const quita = pt || tn; if (!quita) return;
      let sig = quita.nextSibling; quita.remove(); if (sig && sig.nodeType === 3 && !sig.nodeValue.trim()) sig.remove();
      // lo que sigue a «Este mes ₡X»: si no queda nada, sin «·» (6v8.71); si queda, el último pedazo pierde su «·» si era el de la suma el que seguía
      const resto = [...sm.childNodes].filter(n => !(n.nodeType === 1 && n.classList.contains('rc-este-mes')) && (n.nodeType === 1 || n.nodeValue.trim()));
      if (!resto.length) { const p = q('.rc-este-mes .rc-pt', sm); if (p) p.remove(); [...sm.childNodes].forEach(n => { if (n.nodeType === 3 && !n.nodeValue.trim()) n.remove(); }); }
      else { const ult = resto[resto.length - 1]; if (ult.nodeType === 1 && ult.matches('span.pt')) { const s = q('.rc-sep', ult); if (s) s.remove(); else { const t2 = [...ult.childNodes].reverse().find(n => n.nodeType === 3 && n.nodeValue.trim()); if (t2) t2.nodeValue = t2.nodeValue.replace(/[ \s]*·\s*$/, ''); } } }
      sm.classList.remove('rc-dos'); if (q('.rc-este-mes', sm) && sm.getBoundingClientRect().height > 18 + 1) sm.classList.add('rc-dos');
    });
  }
  new MutationObserver(() => { if (q('#view .rc-ruta small.rc-linea-chica:not([data-fs])')) quitar(); }).observe(document.body, { childList: true, subtree: true });
  (window.__v8runs = window.__v8runs || []).push(quitar);

  const shOrig = shHist;
  shHist = function(id){
    const r = shOrig.apply(this, arguments);
    if (!window.__v8FilaSinSuma) return r;
    try {
      const d = S.debts.find(z => z.id === id), dv = q('#sheetBody .dv'); if (!d || !dv || !(d.balance > .005) || q('#dvMes')) return r;
      const o = sumaDe(d); if (!o) return r;
      const [a] = t('rc_month_amt', { amt: '\u0001' }).split('\u0001');
      const rot = t(isOnbDebt(d) ? 'dv_min_onb' : payKey('dv_min', d));
      dv.insertAdjacentHTML('afterend', `<div class="mx-sec" id="dvMesT"><strong>${esc((a || '').trim())}</strong><strong class="dvmes-amt">${money(o.mes)}</strong></div>`
        + `<div class="dv" id="dvMesW"><div class="mx-runs" id="dvMes">${mxRun(rot, money(o.min))}${mxRun(t('row_more'), money(o.mas))}</div></div>`);
    } catch (e) {}
    return r;
  };
})();
