/* spec 6v8.68 (P204, Wil 24 nov 07:25:57Z, «Te falta repartir» en la tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGMy9pKjvGnXsgBjRWr7Asuj del hilo de Diseño):
   en «Cuánto va a cada grupo» (shBgSplit) no hay fila «Lo básico al mes» abajo (.bg-sum). La frase de arriba (p.bg-now) sale siempre y lleva la cuenta:
   lo básico (bgState().M al abrir) menos la suma de lo escrito, con el monto de la cuenta en negrita. Si la diferencia es 0 o más, bg_falta; si la suma
   se pasa, bg_mas, sin rojo. Al bajar la lista, la frase queda pegada debajo de la barra de «‹ Atrás», de lado a lado, con el fondo de la hoja, y el
   desvanecido de 14 px de la barra pasa a la frase. Ninguna regla de guardar cambia (6u B8). El lector de pantalla no anuncia cada cambio (68-Q1).
   window.__v8FaltaRepartir = false la apaga (MUTANTE=1 de pruebas/v8/falta204.cjs). */
(function () {
  if (typeof shBgSplit !== 'function' || typeof t !== 'function') return;
  const NUEVAS = {
    es: { bg_falta: 'Te falta repartir {x} de {total}.', bg_mas: 'Son {x} más que lo básico.' },
    en: { bg_falta: '{x} of {total} left to split.', bg_mas: '{x} over your basics.' } };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  const on = () => window.__v8FaltaRepartir !== false;
  let total = 0;
  function cuenta() {
    const p = document.querySelector('#sheetBody p.bg-now.n204'); if (!p || !on()) return;
    const d = total - (window.__v8FaltaMal === 'suma' ? 0 : bgDraftSum());   // __v8FaltaMal: solo la prueba (MUTANTE=2)
    const x = `<strong class="n204-x">${money(Math.abs(d))}</strong>`;
    const h = d >= 0 ? t('bg_falta', { x, total: money(total) }) : t('bg_mas', { x });
    if (p.innerHTML !== h) p.innerHTML = h;
  }
  function pegar() {
    const p = document.querySelector('#sheetBody p.bg-now.n204'), sh = document.getElementById('sheet'), bar = sh && sh.querySelector('.full-bar');
    if (!p || !sh) return;
    const tope = sh.getBoundingClientRect().top + sh.clientTop;
    const abajo = bar && bar.getClientRects().length ? bar.getBoundingClientRect().bottom : tope;
    sh.style.setProperty('--n204-top', Math.max(0, Math.round(abajo - tope)) + 'px');
    sh.style.setProperty('--n204-y', Math.max(0, Math.round(p.getBoundingClientRect().top - tope)) + 'px');
    // con el teclado, el campo con el foco se corre hasta debajo de la frase y no debajo de la barra (hallazgo H1 de Revisión, 24 nov; 6v8.68 punto 9)
    if (window.__v8FaltaFoco === false) sh.style.removeProperty('--n204-foco');   // solo la prueba (MUTANTE=1 de falta204-foco.cjs)
    else sh.style.setProperty('--n204-foco', Math.round(Math.max(0, abajo - tope) + p.getBoundingClientRect().height + 16) + 'px');
    p.classList.toggle('n204-pegada', sh.scrollTop > 0 && p.getBoundingClientRect().top <= abajo + 0.5);
  }
  const base = shBgSplit;
  shBgSplit = function () {
    const r = base.apply(this, arguments);
    if (!on()) return r;
    const body = document.getElementById('sheetBody'); if (!body) return r;
    const s = body.querySelector('.bg-sum'); if (s) s.remove();
    let p = body.querySelector('p.bg-now');
    if (!p) { p = document.createElement('p'); p.className = 'body bg-now'; const h = body.querySelector('p.hint'); if (h) h.insertAdjacentElement('afterend', p); else body.prepend(p); }
    p.classList.add('n204');
    try { total = bgState().M; } catch (e) { total = 0; }
    cuenta(); requestAnimationFrame(pegar);
    return r;
  };
  // después del manejador de la app que pone g.v (registrado antes): la cuenta con lo que se acaba de escribir
  document.addEventListener('input', e => { if (e.target && /^bgA_/.test(e.target.id || '')) { cuenta(); pegar(); } });   // pegar: la frase puede pasar a dos renglones
  document.addEventListener('scroll', () => pegar(), true);
  addEventListener('resize', () => requestAnimationFrame(pegar));
  window.__v8FaltaInfo = { NUEVAS, cuenta, pegar };
})();
