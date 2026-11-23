/* v8 · spec 6v8.57 (P141, WCAG 2.2.2; Wil 23 nov 20:26:27Z «Sí, así», tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG7JchXnqWFAh5qXENnrXqiy):
   la franja de dibujos de la bienvenida («Objetos flotando», fila 28) se mueve hasta que la persona toca la pausa: un botón
   redondo chico, fijo abajo a la derecha (forma en v8/css/64-franja-pausa.css), ⏸ mientras se mueve y ▶ en pausa, sin texto a la
   vista; el lector dice fl_pause / fl_play. Pausa = cada animación sin fin de la franja en pausa donde está, sin salto. La pausa
   dura mientras la app esté abierta: si la franja se arma otra vez (Atrás, girar, tema, idioma) sigue en pausa; al recargar vuelve
   a moverse; no se guarda nada. Con «Reducir movimiento» no hay botón. La salida de «Empezar» usa animaciones con fin: no se tocan.
   window.__v8FranjaPausa === false apaga la capa (MUTANTE=1 de pruebas/v8/franja-pausa.cjs). Reemplaza la parada sola a los 5 s. */
(function () {
  try {
    Object.assign(I18N.es, { fl_pause: 'Pausar', fl_play: 'Seguir' });
    Object.assign(I18N.en, { fl_pause: 'Pause', fl_play: 'Play' });
  } catch (e) {}
  let pausada = false;
  const quieto = () => { try { return matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return false; } };
  const sinFin = a => { const e = a.effect; return !!(e && e.getTiming && e.getTiming().iterations === Infinity); };
  function aplicar(c) {
    if (!c || !c.getAnimations) return;
    c.getAnimations({ subtree: true }).forEach(a => { if (!sinFin(a)) return; if (pausada && a.playState !== 'paused') a.pause(); else if (!pausada && a.playState === 'paused') a.play(); });
  }
  function pintar(b) {
    const k = pausada ? 'fl_play' : 'fl_pause';
    b.setAttribute('aria-label', t(k)); b.setAttribute('aria-pressed', pausada ? 'true' : 'false');
    b.classList.toggle('fl-pausa-on', pausada);
  }
  function mirar() {
    if (window.__v8FranjaPausa === false) return;
    const sec = document.querySelector('#view section.onb-barrio'), c = sec && sec.querySelector(':scope>.fl-cielo');
    let b = document.querySelector('#view .fl-pausa');
    if (!sec || !c || quieto()) { if (b) b.remove(); return; }
    if (!b || b.parentNode !== sec) {
      if (b) b.remove();
      b = document.createElement('button'); b.type = 'button'; b.className = 'fl-pausa';
      b.innerHTML = '<i aria-hidden="true"></i>';
      b.addEventListener('click', ev => { ev.preventDefault(); ev.stopPropagation(); pausada = !pausada; pintar(b); aplicar(document.querySelector('#view .fl-cielo')); });
      sec.appendChild(b);
    }
    pintar(b);
    if (sec.querySelector('.fl-obj[data-salida]')) return;   // saliendo con «Empezar»: no se toca nada
    aplicar(c);
  }
  window.__v8FranjaPausaMirar = mirar;
  (window.__v8runs = window.__v8runs || []).push(mirar);   // 06-render-al-momento.js lo corre al terminar render()
  const arrancar = () => { const v = document.getElementById('view'); if (v) new MutationObserver(mirar).observe(v, { childList: true, subtree: true }); mirar(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrancar); else arrancar();
})();
