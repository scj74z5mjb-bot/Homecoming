// Capa de maqueta para el reacomodo de «¿Y si…?» (hoja shWhatIf de la v8). No cambia ninguna cuenta ni ninguna frase:
// lee las cajitas que la app ya pintó y las acomoda. `data-reac` en <html> elige la propuesta:
//   respuesta-grande  las cuatro preguntas en 2 × 2, una respuesta grande y el resto en filas (el orden de hoy: pregunta, monto, respuesta)
//   respuesta-arriba  lo mismo, con la respuesta arriba y los controles abajo, al alcance del pulgar, con un deslizador que mueve el monto
// Las cajitas originales quedan en la hoja, escondidas (clase ys-fuera): la prueba compara contra ellas.
(() => {
  const H = document.documentElement, P = () => H.getAttribute('data-reac'), ACT = () => P() === 'respuesta-grande' || P() === 'respuesta-arriba';
  const QUIETO = () => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hoja = () => { const s = document.getElementById('sheet'); return s && s.dataset.n === 'whatif' && s.classList.contains('open') ? s : null; };
  let yo = false, kAntes = null;
  const txt = e => e ? e.innerHTML.trim() : '';
  // la respuesta: de las cajitas, una grande (la que dice cuánto antes o después terminás; si no hay, la primera) y las demás en filas
  function respuesta(wr) {
    const cj = wr.querySelector('.cajitas'), firma = cj ? cj.innerHTML : '', hay = wr.querySelector('.ys-res');
    if (hay && hay.dataset.firma === firma && cj.classList.contains('ys-fuera')) return false; // ya está acomodada: no tocar nada (el observador no entra en ciclo)
    wr.querySelectorAll('.ys-res').forEach(x => x.remove());
    if (!cj) return false;
    const ds = [...cj.querySelectorAll('.cajita')].map(c => ({ lab: txt(c.querySelector('.eyebrow')), num: txt(c.querySelector('.num')), sub: txt(c.querySelector('.sub')) }));
    if (!ds.length) return false;
    let i = ds.findIndex(d => d.lab === t('wi_sooner') || d.lab === t('wi_later')); if (i < 0) i = 0;
    const g = ds[i], L = g.num.replace(/<[^>]*>/g, '').length;
    const box = document.createElement('div'); box.className = 'ys-res';
    box.innerHTML = `<div class="ys-g"><span class="eyebrow">${g.lab}</span><span class="ys-n${L >= 13 ? ' xl' : L >= 9 ? ' lg' : ''}">${g.num}</span>${g.sub ? `<span class="ys-s">${g.sub}</span>` : ''}</div>` +
      (ds.length > 1 ? `<div class="mx-runs ys-f">${ds.filter((d, j) => j !== i).map(d => mxRun(d.lab, d.num, d.sub)).join('')}</div>` : '');
    box.dataset.firma = firma; cj.classList.add('ys-fuera'); cj.parentNode.insertBefore(box, cj); return true;
  }
  // el deslizador (solo «respuesta-arriba»): mueve el mismo campo de la app; el campo sigue ahí para escribir un monto exacto
  function tope(k) {
    if (k === 'raise') return { max: 30, paso: 1 };
    const sal = +S.salary || 0, debe = S.debts.filter(liveName).reduce((a, d) => a + (+d.balance || 0), 0);
    let max = k === 'extra' ? Math.min(debe || sal * 2, sal * 2 || debe) : sal * 2; if (!(max > 0)) max = 1000000;
    const paso = max >= 2000000 ? 10000 : max >= 400000 ? 5000 : max >= 40000 ? 1000 : 100;
    return { max: Math.floor(max / paso) * paso || paso, paso }; // hacia abajo: el deslizador nunca pasa de lo que se debe
  }
  function deslizador(sb, k) {
    const inp = document.getElementById('wAmt'); if (!inp || sb.querySelector('.ys-rango')) return;
    const T = tope(k), r = document.createElement('input'); r.type = 'range'; r.className = 'ys-rango'; r.min = 0; r.max = T.max; r.step = T.paso;
    const lab = sb.querySelector('label[for=wAmt]'); r.setAttribute('aria-label', lab ? lab.textContent : '');
    const pinta = () => { const v = Math.min(T.max, Math.max(0, num('wAmt') || 0)); r.value = v; r.style.setProperty('--ys-p', (T.max ? v / T.max * 100 : 0).toFixed(2) + '%'); };
    r.addEventListener('input', () => { inp.value = k === 'raise' ? String(r.value) : amtIn(+r.value); inp.dispatchEvent(new Event('input', { bubbles: true })); pinta(); });
    inp.addEventListener('input', pinta);
    inp.parentNode.appendChild(r); pinta();
  }
  function acomoda() {
    const s = hoja(); if (!s || !ACT() || yo) return; yo = true;
    try {
      const sb = document.getElementById('sheetBody'), wr = document.getElementById('wRes'), ch = sb.querySelector('.chips'); if (!wr || !ch) return;
      const k = (ch.querySelector('.chip.on') || {}).dataset ? ch.querySelector('.chip.on').dataset.k : '';
      const campo = document.getElementById('wAmt'), pon = (e, c, si = true) => { if (e.classList.contains(c) !== si) e.classList.toggle(c, si); };
      pon(sb, 'ys'); pon(ch, 'ys-preg'); if (campo) pon(campo.parentNode, 'ys-campo'); pon(sb, 'ys-sin-campo', !campo);
      if (P() === 'respuesta-arriba') deslizador(sb, k);
      const nueva = k !== kAntes; kAntes = k;
      const hecha = respuesta(wr), res = wr.querySelector('.ys-res');
      if (hecha && res && nueva && !QUIETO()) { res.classList.add('ys-entra'); requestAnimationFrame(() => requestAnimationFrame(() => res.classList.remove('ys-entra'))); }
    } finally { yo = false; }
  }
  new MutationObserver(() => { if (!yo) acomoda(); }).observe(document.body, { childList: true, subtree: true });
  acomoda();
})();
