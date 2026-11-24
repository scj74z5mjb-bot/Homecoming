/* spec 6v8.67 (P208, Wil 24 nov 06:20:31Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGAq11imgXbLy7wDT4ZR2onC, «Números a 36»):
   1. En la bienvenida el número de #onbIn va en 36/700 y el campo mide 64 px (v8/css/67-numeros36.css, con html[data-numeros36="si"]).
   2. El símbolo de la moneda (capa 66) toma la letra del número; el número empieza después con la cuenta de la capa 66: margen + símbolo + 6.
   3. Si el número no cabe, la letra baja de 4 en 4 hasta caber; si a 20 tampoco cabe, 17, como ya hacía la capa 07 (que le pasa #onbIn a esta).
      Se mide al escribir, al dibujar otra vez y al girar.
   Sin texto nuevo; ninguna cifra cambia. window.__v8Numeros36 = false la apaga (MUTANTE=1 de pruebas/v8/numeros36.cjs). */
(function () {
  const on = () => window.__v8Numeros36 !== false;
  const TAM = [36, 32, 28, 24, 20, 17];   // 17: lo último que ya hacía la capa 07 cuando a 20 no cabía
  function marca() { const h = document.documentElement; if (on()) { if (h.dataset.numeros36 !== 'si') h.dataset.numeros36 = 'si'; } else if (h.dataset.numeros36) delete h.dataset.numeros36; }
  // la misma cuenta de acomodar() de la capa 66, con la letra f
  function pon(i, f) {
    i.style.setProperty('font-size', f + 'px', 'important'); i.style.setProperty('line-height', (f + 8) + 'px', 'important');
    const w = i.parentElement, s = w && w.classList.contains('mn-amt') ? w.querySelector(':scope>.mn-sym') : null; if (!s) return;
    if (window.__v8Numeros36Mal === 'simbolo') return;   // solo la prueba (MUTANTE=3): el símbolo no crece
    s.style.fontSize = f + 'px'; i.style.removeProperty('padding-left');
    const cs = getComputedStyle(i), base = parseFloat(cs.paddingLeft) || 0, bl = parseFloat(cs.borderLeftWidth) || 0;
    const pad = innerWidth < 360 && !!i.closest('.two') ? Math.min(base, 8) : base;
    s.style.left = (bl + pad) + 'px';
    const ancho = s.getBoundingClientRect().width;
    i.style.setProperty('padding-left', (pad + (ancho > 0 ? ancho : f * 0.6) + 6) + 'px', 'important');
  }
  let ocupado = false;
  function ajustar() {
    if (ocupado) return; marca();
    const i = document.getElementById('onbIn');
    if (!i || !document.body.classList.contains('onb-first') || !i.closest('.bv-bloque')) return;
    if (!on()) { if (i.dataset.n36) { delete i.dataset.n36; i.style.removeProperty('font-size'); i.style.removeProperty('line-height'); } return; }
    if (!i.offsetParent) return;
    ocupado = true;
    try {
      let k = 0, f = TAM[0]; pon(i, f);
      while (window.__v8Numeros36Mal !== 'nobaja' && i.scrollWidth > i.clientWidth + 0.5 && k < TAM.length - 1) { f = TAM[++k]; pon(i, f); }   // __v8Numeros36Mal: solo la prueba (MUTANTE=2)
      i.dataset.n36 = String(f);
    } catch (e) { console.error('numeros36', e); }
    ocupado = false;
  }
  // al dibujar otra vez, y en el cuadro siguiente: «English» y el tema ponen otra vez lo escrito después de dibujar (onb-lang, keepView)
  (window.__v8runs = window.__v8runs || []).push(() => { ajustar(); requestAnimationFrame(ajustar); });
  document.addEventListener('input', e => { if (e.target && e.target.id === 'onbIn') ajustar(); });
  // después de la capa 66: al envolver el campo o al girar, ella pone la letra del campo en el símbolo; aquí se vuelve a medir
  new MutationObserver(() => { const i = document.getElementById('onbIn'); if (i && on() && (!i.dataset.n36 || i.style.fontSize !== i.dataset.n36 + 'px' || (i.parentElement && i.parentElement.classList.contains('mn-amt') && i.parentElement.querySelector('.mn-sym') && i.parentElement.querySelector('.mn-sym').style.fontSize !== i.dataset.n36 + 'px'))) ajustar(); }).observe(document.documentElement, { childList: true, subtree: true });
  addEventListener('resize', () => requestAnimationFrame(ajustar));
  window.__v8Numeros36Info = { ajustar };
  ajustar();
})();
