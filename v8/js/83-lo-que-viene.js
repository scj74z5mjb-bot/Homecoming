/* spec 6v8.48 · «Lo que viene» al pie de Ajustes. */
(function () {
  if (typeof t !== 'function' || typeof esc !== 'function') return;
  const q = (s, r) => (r || document).querySelector(s);
  const CLAVES = ['pp_v_resp', 'pp_v_tel', 'pp_v_par'];
  function reacomodar() { dispatchEvent(new Event('resize')); }
  function correr() {
    const scr = q('#view .set-scr[data-aj]');
    if (!scr || q('#viene48', scr)) return;
    const ayuda = q('.aj-grupo[data-g="ayuda"]', scr);
    if (!ayuda) return;
    const caja = document.createElement('section'); caja.id = 'viene48'; caja.className = 'viene48';
    caja.innerHTML = `<button type="button" class="viene48-b" aria-expanded="false" aria-controls="viene48-list"><span>${esc(t('pp_next_t'))}</span><span class="viene48-f" aria-hidden="true">›</span></button><ul class="viene48-l" id="viene48-list" hidden>${CLAVES.map(k => `<li data-k="${k}">${esc(t(k))}</li>`).join('')}</ul>`;
    ayuda.after(caja);
    const boton = q('.viene48-b', caja), lista = q('.viene48-l', caja);
    boton.addEventListener('click', () => {
      const abierto = boton.getAttribute('aria-expanded') !== 'true';
      boton.setAttribute('aria-expanded', String(abierto)); lista.hidden = !abierto; reacomodar();
    });
    reacomodar();
  }
  (window.__v8runs = window.__v8runs || []).push(correr);
  new MutationObserver(correr).observe(document.getElementById('view'), { childList: true, subtree: true });
  correr();
})();
