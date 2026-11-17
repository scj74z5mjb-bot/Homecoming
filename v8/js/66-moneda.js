/* spec 6v8.38 (PASE fila 47; Wil 17 nov, tarjeta de 13:46:32Z, «El símbolo y una línea»):
   1. Cada campo de monto (input[data-amt]) lleva el símbolo de la moneda (S.cur, ₡ en la beta) adentro, a la izquierda, en gris y con la letra
      del campo, como el campo grande de «Ya pagué» (.yp-amt, que no se toca). El campo no cambia de caja: se envuelve en un .mn-amt sin borde y
      el símbolo va encima; el número empieza después (padding-left). Bajo 360 px, en las filas de dos campos (.two), el margen de adentro es 8.
      Si el campo tenía el foco al envolverlo, lo recupera con la misma selección (al moverlo, el navegador lo suelta).
   2. mn_linea, texto aprobado, debajo de la fila del saldo de la deuda (dBal en la hoja de una deuda, wBal en el paso 1 de Armá tu plan),
      solo con la app en colones, una vez por pantalla.
   No cambia lo que se guarda ni cómo se escribe (6l M). Los rótulos «Monto (₡)» no se tocan (sin decidir).
   window.__v8Moneda = false la apaga (solo pruebas: pruebas/v8/moneda.cjs con MUTANTE=1). */
(function () {
  if (typeof t !== 'function') return;
  const NUEVAS = { es: { mn_linea: 'Montos en colones. Si debés en dólares, pasalo a colones.' }, en: { mn_linea: 'Amounts in colones. If you owe in dollars, convert it first.' } };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  const on = () => window.__v8Moneda !== false;
  const sym = () => String((typeof S === 'object' && S && S.cur) || '₡');

  function acomodar(w) {
    const i = w.querySelector(':scope>input'), s = w.querySelector(':scope>.mn-sym'); if (!i || !s) return;
    i.style.removeProperty('padding-left'); i.style.removeProperty('padding-right');
    const cs = getComputedStyle(i), base = parseFloat(cs.paddingLeft) || 0, bl = parseFloat(cs.borderLeftWidth) || 0;
    const chico = innerWidth < 360 && !!i.closest('.two'), pad = chico ? Math.min(base, 8) : base;
    if (chico && parseFloat(cs.paddingRight) > 8) i.style.setProperty('padding-right', '8px', 'important');
    s.style.top = i.offsetTop + 'px'; s.style.height = i.offsetHeight + 'px'; s.style.bottom = 'auto';   // la caja del campo, aunque sus márgenes no colapsen
    if (s.textContent !== sym()) s.textContent = sym();
    s.style.fontSize = cs.fontSize; s.style.fontWeight = cs.fontWeight; s.style.fontFamily = cs.fontFamily; s.style.left = (bl + pad) + 'px';
    let ancho = s.getBoundingClientRect().width; if (!(ancho > 0)) { ancho = (parseFloat(cs.fontSize) || 17) * 0.6; w.dataset.mnOtra = '1'; } else delete w.dataset.mnOtra;   // escondido: se mide otra vez después
    i.style.setProperty('padding-left', (window.__v8MonedaMal === 'pisa' ? pad : pad + ancho + 6) + 'px', 'important');   // __v8MonedaMal: solo la prueba (MUTANTE=2)
  }
  // el ancho del campo sin la envoltura: con la envoltura en display:contents el campo se acomoda como antes, en su padre.
  // Si al envolverlo cambia (era un hijo estirado de una fila flex, o un campo al 100 % y la envoltura se encoge), el campo va al 100 % de la
  // envoltura y la envoltura toma ese ancho en % del padre, no en px, para que siga al padre al girar (hallazgo de Revisión, 17 nov, giro.cjs).
  // En una rejilla, px. Devuelve false si el campo está escondido.
  function anchoIgual(w) {
    const i = w.querySelector(':scope>input'), p = w.parentElement; if (!i || !p) return true;
    w.style.width = ''; i.style.width = '';
    const d = w.style.display; w.style.display = 'contents'; const antes = i.getBoundingClientRect().width; w.style.display = d;
    if (!(antes > 0)) return false;
    if (window.__v8MonedaMal === 'ancho') return true;
    if (Math.abs(i.getBoundingClientRect().width - antes) > 0.5) { i.style.width = '100%';
      if (Math.abs(i.getBoundingClientRect().width - antes) > 0.5) {
        const pc = getComputedStyle(p), dentro = p.clientWidth - (parseFloat(pc.paddingLeft) || 0) - (parseFloat(pc.paddingRight) || 0);
        w.style.width = (!/grid/.test(pc.display) && dentro > 0) ? (Math.abs(antes - dentro) <= 0.5 ? '100%' : +(antes / dentro * 100).toFixed(4) + '%') : antes + 'px'; } }
    return true;
  }
  // cuando un campo escondido aparece (pasa de 0 a su ancho), se mide y se acomoda antes de pintarse
  const ro = typeof ResizeObserver === 'function' ? new ResizeObserver(es => es.forEach(e => {
    const i = e.target, w = i.parentElement;
    if (!w || !w.classList.contains('mn-amt') || !w.dataset.mnOculto) { ro.unobserve(i); return; }
    if (e.contentRect.width > 0 && anchoIgual(w)) { delete w.dataset.mnOculto; ro.unobserve(i); acomodar(w); }
  })) : null;
  function envolver() {
    document.querySelectorAll('input[data-amt]').forEach(i => {
      if (i.type === 'hidden' || i.closest('.yp-amt')) return;
      const p = i.parentElement; if (!p) return;
      if (p.classList.contains('mn-amt')) { if (!i.style.paddingLeft || (p.dataset.mnOtra && i.offsetParent)) acomodar(p); return; }
      // un campo con el foco no se mueve: moverlo lo suelta y la app guarda al salir del campo (wizMore5). Se envuelve en el próximo render.
      if (document.activeElement === i) return;
      const cs = getComputedStyle(i), w = document.createElement('span'); w.className = 'mn-amt';
      if (cs.display !== 'block') w.style.display = cs.display === 'inline-block' || cs.display === 'inline' ? 'inline-block' : 'block';
      if (cs.flexGrow !== '0' || cs.flexShrink !== '1' || cs.flexBasis !== 'auto') w.style.flex = cs.flex;
      if (cs.alignSelf !== 'auto') w.style.alignSelf = cs.alignSelf;
      const s = document.createElement('span'); s.className = 'mn-sym'; s.setAttribute('aria-hidden', 'true'); s.textContent = sym();
      p.insertBefore(w, i); w.appendChild(i); w.appendChild(s);
      // la caja del campo no cambia (anchoIgual). Un campo escondido (la póliza antes de elegir «Préstamo», la primera quincena) no se puede medir:
      // se mide cuando aparece (hallazgo de Revisión, 17 nov, ocultos.cjs)
      if (!anchoIgual(w)) { w.dataset.mnOculto = '1'; if (ro) ro.observe(i); }
      acomodar(w);
    });
  }
  function linea() {
    const quiere = sym() === '₡';
    document.querySelectorAll('.mn-linea').forEach(x => { if (!quiere || !x.isConnected) x.remove(); });
    if (!quiere) return;
    ['dBal', 'wBal'].forEach(id => {
      const i = document.getElementById(id); if (!i) return;
      const fila = i.closest('.two') || i.closest('.mn-amt') || i;
      const scr = fila.closest('#sheetBody, section, #view') || document.body;
      if (scr.querySelector('.mn-linea')) return;
      const q = document.createElement('p'); q.className = 'hint mn-linea'; q.textContent = t('mn_linea'); fila.insertAdjacentElement('afterend', q);
    });
  }
  let ocupado = false;
  function aplica() { if (ocupado || !on()) return; ocupado = true; try { envolver(); linea(); } catch (e) { console.error('moneda', e); } ocupado = false; }
  // en el mismo render y al abrir una hoja, antes de que la app ponga el foco en un campo; y por si algo pinta campos por otro lado
  (window.__v8runs = window.__v8runs || []).push(aplica);
  if (typeof openSheet === 'function') { const os = openSheet; openSheet = function () { const r = os.apply(this, arguments); aplica(); return r; }; }
  new MutationObserver(aplica).observe(document.documentElement, { childList: true, subtree: true });
  addEventListener('resize', () => { if (on()) document.querySelectorAll('.mn-amt').forEach(acomodar); });
  window.__v8MonedaInfo = { NUEVAS, aplica };
  aplica();
})();
