/* v8 · spec 6v8.61 (P196, Wil 24 nov 01:32:39Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGFVzbQFVDFGCcd7LWiReXRH, «La cuenta a la vista»): en la hoja
   «Lo básico hasta tu día de pago» sin grupos (k:'tpbg'): «Te quedan» encima del número (40 px), «{n} días · hasta el {payday}» debajo, la barra
   llena con lo que queda, los renglones «Lo básico {M}» y «Lo gastado −{Sg}», y «Otros» aparte bajo «Fuera de lo básico», sin línea chica.
   Reemplaza las dos filas de 6v8.60 (puntos 1, 2 y 4); siguen sus puntos 5 y 6 (las filas se arman dentro de hojaBasico, 52-tu-plata.js).
   Ninguna cifra cambia: todo sale de bgState(). window.__v8Cuenta196 === false apaga la capa (MUTANTE=1 de pruebas/v8/cuenta196.cjs). */
(function () {
  if (typeof bgState !== 'function' || typeof bgList !== 'function' || typeof shBgList !== 'function') return;
  Object.assign(I18N.es, { bg_days_left: '{n} días · hasta el {payday}', bg_day1_left: '1 día · hasta el {payday}', bg_outside: 'Fuera de lo básico', bg_basics_line: 'Lo básico: {amount}' /* spec 6v8.83 */ });
  Object.assign(I18N.en, { bg_days_left: '{n} days · until the {payday}', bg_day1_left: '1 day · until the {payday}', bg_outside: 'Outside the basics', bg_basics_line: 'Basics: {amount}' /* spec 6v8.83 */ });
  const apagada = () => window.__v8Cuenta196 === false;

  // la lista de lo anotado que no es de «Otros» (las claves de BG_IDS, las que suman Sg), con el título «Lo básico»
  const listaBase = bgList;
  bgList = function (k) { return k === 'basico' ? listaBase('all').filter(x => BG_IDS.includes(x.k)) : listaBase(k); };
  const nombreBase = bgKName;
  bgKName = function (k) { return k === 'basico' ? t('mn_o_ess') : nombreBase(k); };
  const hojaBase = shBgList;
  shBgList = function (k) {
    if (k !== 'basico') return hojaBase(k);
    // la hoja de la app solo acepta las claves de PF_K o 'all': 'basico' entra solo mientras se arma
    PF_K.push('basico');
    try { return hojaBase(k); } finally { const i = PF_K.indexOf('basico'); if (i >= 0) PF_K.splice(i, 1); }
  };

  const fila = (l, nombre, monto, cls) => `<button class="row-btn p196 ${cls || ''}" data-action="bg-list" data-l="${l}"><div class="name">${nombre}</div><div class="amt">${monto}</div><span class="chev">›</span></button>`;
  // Revisión 24 nov, punto 4: la fila sin toque no es un botón apagado (el lector de pantalla decía «botón, no disponible» y Tab la saltaba); se ve igual
  const fija = (nombre, monto, cls) => `<div class="row-btn p196 p196-fija ${cls || ''}"><div class="name">${nombre}</div><div class="amt">${monto}</div><span class="chev" aria-hidden="true">›</span></div>`;

  // 5 a 8: los renglones; van dentro del armado de la hoja (hojaBasico) para que closeSheet() devuelva el foco a la fila que abrió la lista
  window.__v8Otros178Filas = function () {
    if (apagada()) return null;
    const B = bgState(); if (B.ok || !(B.Sg + B.O > 0)) return null;
    let h = fija(t('mn_o_ess'), money(B.M));
    h += B.Sg > 0 ? fila('basico', t('pp_spent_k'), '−' + money(B.Sg), 'p196-gas') : fija(t('pp_spent_k'), money(0), 'p196-gas p196-cero');
    if (B.O > 0) h += `</div><div class="tp-rows p196-fuera"><p class="eyebrow p196-eye">${t('bg_outside')}</p>` + fila('otros', t('bg_other'), money(B.O));
    return h;
  };

  // 1 a 4: arriba; la capa 69 la llama después de poner el número de P178 (enHoja)
  window.__v8P196Arriba = function (w) {
    if (apagada() || !w || w.querySelector('.p196-rot')) return;
    const B = bgState(); if (B.ok) return;
    const big = w.querySelector('.big'), pm = w.querySelector('p.money'), bar = w.querySelector('.bar i');
    if (!big) return;
    const rot = document.createElement('p'); rot.className = 'p196-rot'; rot.textContent = t(B.X < 0 ? 'bg_over_row' : 'wi_left'); w.insertBefore(rot, big);
    // spec 6v8.83 (Wil 25 nov 14:50:03Z, «El número grande es lo que falta»): cuando Tu plata dice «No alcanza por», arriba va eso, con la cifra de la franja
    const LN = window.__v8T8NoAlcanza !== false && S.essentials > 0 ? leftNow() : 0;
    if (LN < 0) { rot.textContent = t('mn_short'); big.textContent = money(-LN); w.classList.add('p196-falta'); }
    big.removeAttribute('data-fit'); w.classList.add('p196');
    for (const px of [40, 32, 28]) { big.style.setProperty('font-size', px + 'px', 'important'); big.style.setProperty('line-height', (px + 4) + 'px', 'important'); if (big.scrollWidth <= big.clientWidth + 0.5) break; }
    if (pm) { const n = daysToPayday(); pm.textContent = t(n === 1 ? 'bg_day1_left' : 'bg_days_left', { n, payday: ordDay(paydays().next.getDate()) });
      if (LN < 0) { const l = document.createElement('p'); l.className = 'p196-bas'; l.textContent = t('bg_basics_line', { amount: money(B.M) }); pm.after(l); } }
    if (bar) bar.style.width = (B.M > 0 ? Math.max(0, Math.min(100, B.X / B.M * 100)) : 0).toFixed(1) + '%';
  };
})();
