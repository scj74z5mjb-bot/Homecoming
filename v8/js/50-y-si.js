/* spec 6v8.1 fila 33 (PASE fila 33, P045) · «¿Y si…?», «Deslizar y ver». Port de la maqueta aprobada (tanda5/reacomodo-y-si/reac.js,
   la propuesta «respuesta-arriba»; sin data-reac: va siempre). No escribe cifras ni frases: acomoda las cajitas que shWhatIf ya pintó
   (una respuesta grande y las demás en filas, con mxRun de la app) y pone un deslizador que escribe en el mismo campo #wAmt, como si se
   escribiera; la respuesta la sigue calculando la app. Las cajitas de la app quedan en #wRes, escondidas (.ys-fuera), para las pruebas.
   · la grande: «Terminás antes» (wi_sooner) o «Terminás después» (wi_later) si sale; si no, la primera cajita;
   · «Sin ingreso» (wi_job) no lleva campo ni deslizador;
   · el monto va abajo solo si cabe sin deslizar la hoja con cualquier monto del deslizador (punto 4, decide());
   · el deslizador dice su nombre (el rótulo del campo) y su valor (aria-valuetext, el texto del campo);
   · al abrir la hoja y al cambiar de pregunta la respuesta entra con un fundido; al mover el monto, sin fundido; con «Reducir movimiento», quieta. */
(function(){
  if (typeof shWhatIf !== 'function') return;

  /* ---- TOPE Y SALTO DEL DESLIZADOR (spec 6v8.1 fila 33, punto 5) ----
     Tope: «Dos veces lo que te llega al mes» (Wil, tarjeta 14 nov 07:25:51Z). Salto: la regla de la maqueta que mostró la página del
     tope (₡10,000 en su ejemplo); falta que Diseño la confirme en PASE-V8.md. Para cambiar cualquiera de los dos, solo esto:
       veces       el tope es «veces» × lo que te llega al mes (S.salary); en «Pongo un pago extra», lo que se debe si es menos
       sinSalario  el tope cuando no hay salario anotado
       raise       «Me entra más»: de 0 a max %, de paso en paso
       saltos      [desde, salto]: con tope ≥ desde, salta de «salto» (el primero que calce, de mayor a menor)
     El tope se redondea hacia abajo al salto: en «extra» nunca pasa de lo que se debe. */
  const YS_TOPE = { veces: 2, sinSalario: 1000000, raise: { max: 30, paso: 1 }, saltos: [[2000000, 10000], [400000, 5000], [40000, 1000], [0, 100]] };
  window.YS_TOPE = YS_TOPE; // lo leen las pruebas

  function tope(k){
    if (k === 'raise') return { max: YS_TOPE.raise.max, paso: YS_TOPE.raise.paso };
    const sal = +S.salary || 0, debe = S.debts.filter(liveName).reduce((a, d) => a + (+d.balance || 0), 0), dos = sal * YS_TOPE.veces;
    let max = k === 'extra' ? Math.min(debe || dos, dos || debe) : dos; if (!(max > 0)) max = YS_TOPE.sinSalario;
    const paso = (YS_TOPE.saltos.find(s => max >= s[0]) || [0, 100])[1];
    return { max: Math.floor(max / paso) * paso || paso, paso };
  }

  const QUIETO = () => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hoja = () => { const s = document.getElementById('sheet'); return s && s.dataset.n === 'whatif' && s.classList.contains('open') ? s : null; };
  const pon = (e, c, si = true) => { if (e && e.classList.contains(c) !== si) e.classList.toggle(c, si); };
  const txt = e => e ? e.innerHTML.trim() : '';
  let yo = false, kAntes = null, midiendo = false, abriendo = false, pend = false;

  // la respuesta: de las cajitas, una grande y las demás en filas (mxRun, el mismo renglón de las hojas de la app)
  function respuesta(wr){
    const cj = wr.querySelector('.cajitas'), firma = cj ? cj.innerHTML : '', hay = wr.querySelector('.ys-res');
    if (hay && cj && hay.dataset.firma === firma && cj.classList.contains('ys-fuera')) return false; // ya está acomodada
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

  // la caja del campo: su padre, o el de la envoltura del símbolo de la moneda (capa 66, 6v8.38: el campo va dentro de .mn-amt)
  const caja = i => { const p = i.parentNode; return p && p.classList && p.classList.contains('mn-amt') ? p.parentNode : p; };
  // el deslizador: mueve el mismo campo de la app; el campo sigue ahí para escribir un monto exacto
  function deslizador(k){
    const inp = document.getElementById('wAmt'); if (!inp || caja(inp).querySelector('.ys-rango')) return;
    const T = tope(k), r = document.createElement('input'); r.type = 'range'; r.className = 'ys-rango'; r.min = 0; r.max = T.max; r.step = T.paso;
    const lab = caja(inp).querySelector('label[for=wAmt]') || document.querySelector('#sheet label[for=wAmt]');
    r.setAttribute('aria-label', lab ? lab.textContent.trim() : '');
    const pinta = () => { const v = Math.min(T.max, Math.max(0, num('wAmt') || 0)); r.value = v; r.style.setProperty('--ys-p', (T.max ? v / T.max * 100 : 0).toFixed(2) + '%'); r.setAttribute('aria-valuetext', inp.value || '0'); };
    r.addEventListener('input', () => { inp.value = k === 'raise' ? String(r.value) : amtIn(+r.value); inp.dispatchEvent(new Event('input', { bubbles: true })); pinta(); });
    inp.addEventListener('input', pinta);
    inp.parentNode.appendChild(r); pinta(); // hermano del campo, como pide la fila 33 (dentro de la envoltura del símbolo si la hay); la caja .ys-campo es la de afuera
  }

  function acomoda(){
    const s = hoja(); if (!s || yo) return; yo = true;
    try {
      const sb = document.getElementById('sheetBody'), wr = document.getElementById('wRes'), ch = sb && sb.querySelector('.chips'); if (!wr || !ch) return;
      const on = ch.querySelector('.chip.on'), k = on ? on.dataset.k : '', campo = document.getElementById('wAmt');
      pon(sb, 'ys'); pon(ch, 'ys-preg'); if (campo) pon(caja(campo), 'ys-campo'); pon(sb, 'ys-sin-campo', !campo);
      deslizador(k);
      const nueva = k !== kAntes; kAntes = k;
      const hecha = respuesta(wr), res = wr.querySelector('.ys-res');
      if (nueva) pend = true; // el fundido se pone cuando decide() terminó de probar montos (si no, se pierde al volver a pintar)
      if (hecha && !midiendo && !abriendo) fundido();
    } finally { yo = false; }
  }

  // el fundido de la respuesta al abrir la hoja y al cambiar de pregunta (no al mover el monto)
  function fundido(){
    const res = document.querySelector('#wRes .ys-res'); if (!pend || !res) return; pend = false; if (QUIETO()) return;
    res.classList.add('ys-entra'); requestAnimationFrame(() => requestAnimationFrame(() => res.classList.remove('ys-entra')));
  }

  // punto 4: el monto va abajo (clase ys-arriba en #sheet) solo si, con ese orden, la hoja no se desliza con ningún monto del deslizador:
  // se prueban el monto de ahora, 0, el tope y tres en medio, y se deja el de ahora. Todo en el mismo momento (no se pinta en medio).
  // Se decide al abrir cada pregunta y al cambiar el tamaño de la pantalla; mientras se arrastra no cambia (nada salta bajo el dedo).
  // Con menos de 620 px de alto, nunca (el CSS además lo pide con @media).
  function decide(){
    const s = hoja(); if (!s) return;
    if (!(innerHeight >= 620)) { pon(s, 'ys-arriba', false); return; }
    pon(s, 'ys-arriba', true);
    const inp = document.getElementById('wAmt'), r = s.querySelector('.ys-rango'); if (!inp || !r) return;
    const k = (s.querySelector('.chips .chip.on') || { dataset: {} }).dataset.k, antes = inp.value, max = +r.max, paso = +r.step || 1;
    const cabe = () => s.scrollHeight <= s.clientHeight + 1;
    const escribe = v => { inp.value = k === 'raise' ? String(v) : amtIn(v); inp.dispatchEvent(new Event('input', { bubbles: true })); };
    let ok = cabe(), toco = false; midiendo = true;
    try { for (const f of [0, 1, .25, .5, .75]) { if (!ok) break; toco = true; escribe(Math.round(max * f / paso) * paso); ok = cabe(); } }
    finally { if (toco) { inp.value = antes; inp.dispatchEvent(new Event('input', { bubbles: true })); } midiendo = false; }
    if (!ok) pon(s, 'ys-arriba', false);
  }

  // al abrir la hoja o cambiar de pregunta (shWhatIf): en el acto, sin esperar un cuadro
  const orig = shWhatIf;
  shWhatIf = function(){ abriendo = true; let r; try { r = orig.apply(this, arguments); acomoda(); } catch (e) { setTimeout(() => { throw e; }); }
    const inp = document.getElementById('wAmt'); if (inp) { inp.addEventListener('input', acomoda); // después del de la app: la respuesta ya está pintada
      inp.addEventListener('input', e => { if (e.isTrusted) escrito = true; }); inp.addEventListener('blur', () => { escrito = false; }); }
    try { decide(); } catch (e) { setTimeout(() => { throw e; }); } finally { abriendo = false; }
    fundido();
    return r; };
  // al cambiar el tamaño de la pantalla se decide otra vez, pero no mientras se escribe en el campo: en el iPhone abrir el teclado o esconder
  // la barra de Safari cambian el alto, y volver a poner el monto movería el cursor. Se decide al salir del campo. Solo si la persona ya
  // escribió: la hoja abre con el foco en el campo, y sin esto un cambio de alto antes de escribir dejaba el deslizador fuera de la pantalla.
  let rz = 0, deber = false, escrito = false;
  addEventListener('resize', () => { cancelAnimationFrame(rz); rz = requestAnimationFrame(() => { if (!hoja()) return; const inp = document.getElementById('wAmt');
    if (inp && document.activeElement === inp && escrito) { if (!deber) { deber = true; inp.addEventListener('blur', () => { deber = false; if (hoja()) decide(); }, { once: true }); } return; } decide(); }); });
  // al cerrar, la próxima vez que se abra la respuesta entra con su fundido
  new MutationObserver(() => { if (yo) return; if (!hoja()) { kAntes = null; const s = document.getElementById('sheet'); if (s) pon(s, 'ys-arriba', false); return; } acomoda(); }).observe(document.body, { childList: true, subtree: true });
})();
