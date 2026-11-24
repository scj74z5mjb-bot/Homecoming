/* v8 · spec 6v8.1 fila 16: copia de tanda1/bienvenida/bienvenida.js; sin el resplandor de la primera pantalla (no se construye todavía). */
/* Homecoming v8 · tanda 1 · bienvenida y preguntas de entrada · marcado mínimo de la maqueta.
   No escribe frases ni cifras y no cambia qué hace nada: después de que la app pinta un paso de la bienvenida, agrupa nodos
   que ya existen en dos cajas (.bv-franja arriba, .bv-bloque debajo), pone la altura del resplandor (--cr-glow-h, igual que
   corredor.js en las pestañas) y ajusta el tamaño del número de «Tus horas» y de los montos que se escriben para que quepan.
   No toca la escena de la bienvenida (la calle): ahí solo pone la altura del resplandor. */
(function(){
  const FRANJA = '.onb-back,.onb-art,.eyebrow,h1,.lead,.big';
  const BLOQUE = 'label,input,.two,.hw-grid,.onb-note3,.onb-err,p.body,.onb-note';
  const camino = () => document.documentElement.dataset.bienvenida === 'casa-sobre-crema' ? 'crema' : 'indigo';
  function agrupar(s){
    if (s.querySelector(':scope>.bv-franja')) return;
    const kids = [...s.children];
    const fr = kids.filter(el => el.matches(FRANJA));
    const bl = kids.filter(el => el.matches(BLOQUE));
    if (!fr.length) return;
    const F = document.createElement('div'); F.className = 'bv-franja';
    fr[0].before(F); fr.forEach(n => F.appendChild(n));
    if (bl.length) { const B = document.createElement('div'); B.className = 'bv-bloque'; F.after(B); bl.forEach(n => B.appendChild(n)); }
  }
  // el número de «Tus horas»: 68 si cabe el texto final (el que deja el carrete), si no baja de 2 en 2 hasta 36 (como el dato de las pestañas)
  const cv = document.createElement('canvas').getContext('2d');
  function ajustarHoras(s){
    const big = s.querySelector('.big'), rv = s.querySelector('#revealNum'); if (!big || !rv || big.dataset.fit) return;
    const fin = (typeof hrs === 'function' ? hrs(+rv.dataset.roll) : rv.textContent) + ' h';
    const cs = getComputedStyle(big), w = big.clientWidth - 2; let px = 68;
    const mide = p => { cv.font = cs.fontWeight + ' ' + p + 'px ' + cs.fontFamily; return cv.measureText(fin).width * 1.03 + p * 0.1; };
    while (px > 36 && mide(px) > w) px -= 2;
    big.style.fontSize = px + 'px'; big.style.lineHeight = (px + 4) + 'px'; big.dataset.fit = px;
  }
  // lo que se escribe: un monto en 20 si cabe, si no 17; el nombre en 17 si cabe, si no 15, si no 13 (30 letras sin espacio a 320; tamaños del sistema)
  function ajustarCampo(inp){
    if (!inp || !inp.closest('.bv-bloque')) return;
    // spec 6v8.67 (P208): el número de #onbIn lo ajusta la capa 93 (36, 32, 28, 24, 20 y 17), salvo con la capa apagada
    if (inp.id === 'onbIn' && window.__v8Numeros36 !== false && window.__v8Numeros36Info) { window.__v8Numeros36Info.ajustar(); return; }
    const tam = inp.id === 'onbName' ? [17, 15, 13] : [20, 17];
    inp.style.fontSize = ''; const cs = getComputedStyle(inp);
    const libre = inp.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 2;
    let px = tam[0]; for (const t of tam) { px = t; cv.font = cs.fontWeight + ' ' + t + 'px ' + cs.fontFamily; if (cv.measureText(inp.value || '').width <= libre) break; }
    inp.style.fontSize = px + 'px'; inp.dataset.fit = px;
  }
  // contra el borde de arriba de .app, no con scrollY: con el candado de las hojas (body fijo con top:−Y) scrollY vale 0 (como 01-corredor.js)
  function top0(){ return (document.querySelector('.app')||document.body).getBoundingClientRect().top; }
  function brillo(){
    if (!document.body.classList.contains('onb-first')) return;
    const r = document.documentElement; let h = null;
    const F = document.querySelector('#view .bv-franja');
    if (F) h = F.getBoundingClientRect().bottom - top0();
    // la primera pantalla (la casa) no se construye todavía (Wilmer, «Cambiar algo», 13 nov 01:42:15Z): ahí no se pone el resplandor
    if (h != null) r.style.setProperty('--cr-glow-h', Math.round(h) + 'px');
  }
  let lock = false;
  function run(){
    if (lock) return; lock = true;
    try {
      if (document.body.classList.contains('onb-first')) {
        const s = document.querySelector('#view>section.onb:not(.onb-barrio)');
        if (s) { agrupar(s); ajustarHoras(s); s.querySelectorAll('.bv-bloque input').forEach(ajustarCampo); }
        brillo();
      }
    } finally { lock = false; }
  }
  addEventListener('resize', () => { const s = document.querySelector('#view .onb-reveal .big'); if (s) { delete s.dataset.fit; } run(); });
  addEventListener('input', e => { if (e.target && e.target.closest && e.target.closest('.bv-bloque')) ajustarCampo(e.target); });
  new MutationObserver(() => { if (!lock) requestAnimationFrame(run); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  (window.__v8runs = window.__v8runs || []).push(run); // 06-render-al-momento.js lo corre al terminar render()
  if (window.ResizeObserver) new ResizeObserver(() => brillo()).observe(document.getElementById('view'));
  run();
})();
