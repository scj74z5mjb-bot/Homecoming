/* spec 6v8.81 (punto 6 de la revisión de la v8; Wil 25 nov 01:18:51Z «el 390 me parece bien» y toque «Dos hojas» 02:36:51Z). Paso 1 de Armá tu plan:
   · El saldo (#wBalWrap) y la tasa (#wAprWrap) van juntos en #v8Par; lo que va debajo de cada campo pasa a un .v8-pie de su columna. El CSS de 99e los pone
     en una fila desde 390 px (rótulos, campos, el aviso de 6v8.66 a 8 px de su campo y, debajo, el pie). Con menos de 390, o con una compra a cuotas, igual que antes.
   · La pista de «No la sé» (#wUnkH) no sale en la pantalla. Marcar la casilla con un toque de la persona (isTrusted) abre la hoja «No la sé» con esa frase;
     tocar «¿Dónde la encuentro?» abre la hoja con la ayuda y el texto ya no se abre en la pantalla. Botón «Entendido» (sheet_ok). Sin texto nuevo.
   window.__v8Paso1 = false la apaga (solo pruebas): deshace la fila y no abre hojas. */
(function () {
  if (typeof openSheet !== 'function' || typeof t !== 'function') return;
  window.__v8Paso1 = window.__v8Paso1 !== false;
  const on = () => window.__v8Paso1 !== false;
  const $i = id => document.getElementById(id);
  function poner() {
    const bal = $i('wBalWrap'), apr = $i('wAprWrap'); if (!bal || !apr) return;
    let par = $i('v8Par');
    if (!par) { par = document.createElement('div'); par.id = 'v8Par'; bal.before(par); par.append(bal, apr); }
    for (const w of [bal, apr]) {
      let pie = w.querySelector(':scope > .v8-pie');
      if (!pie) { pie = document.createElement('div'); pie.className = 'v8-pie'; w.append(pie); }
      // todo lo que va después del campo, menos el aviso de 6v8.66 (va entre el campo y el pie) y el pie mismo
      const kids = [...w.children], i = kids.findIndex(k => k.matches('input, .mn-amt'));
      kids.slice(i + 1).forEach(k => { if (k !== pie && !k.classList.contains('p199-bajo')) pie.append(k); });
      // sin aviso en esta columna, su pie sube junto al aviso de la otra: el aviso de una columna no mueve la otra
      const arriba = !w.querySelector(':scope > .p199-bajo'); if (w.classList.contains('v8-pie-arriba') !== arriba) w.classList.toggle('v8-pie-arriba', arriba);
    }
  }
  function quitar() {
    const par = $i('v8Par'); if (!par) return;
    for (const w of [...par.children]) { w.classList.remove('v8-pie-arriba'); const pie = w.querySelector(':scope > .v8-pie'); if (pie) { while (pie.firstChild) w.append(pie.firstChild); pie.remove(); } }
    while (par.firstChild) par.before(par.firstChild); par.remove();
  }
  function aplicar() {
    const r = document.documentElement;
    if (on()) { if (r.hasAttribute('data-paso1-no')) r.removeAttribute('data-paso1-no'); poner(); }
    else { if (!r.hasAttribute('data-paso1-no')) r.setAttribute('data-paso1-no', ''); quitar(); }
  }
  const hoja = (k, p) => openSheet(`<h3>${t(k)}</h3><p class="body">${p}</p><div class="btnrow"><button class="btn wide" data-action="close">${t('sheet_ok')}</button></div>`);
  // «No la sé»: solo con el toque de la persona y al marcar (la app manda su propio change al dibujar el paso otra vez)
  document.addEventListener('change', e => {
    const u = e.target; if (!on() || !u || u.id !== 'wUnk' || !u.checked || !e.isTrusted) return;
    hoja('wz_rate_unknown', esc(t('wz_rate_unknown_h', { rate: String(typeof wizUnkRate === 'function' ? wizUnkRate() : '') })));
  });
  // «¿Dónde la encuentro?»: la hoja en vez del texto en la pantalla
  document.addEventListener('click', e => {
    if (!on()) return; const s = e.target && e.target.closest && e.target.closest('#view details.wz-help > summary'); if (!s) return;
    e.preventDefault(); hoja('wz_rate_where', esc(t('wz_rate_help')));
  }, true);
  (window.__v8runs = window.__v8runs || []).push(aplicar);
  let pend = false; new MutationObserver(() => { if (pend) return; pend = true; requestAnimationFrame(() => { pend = false; aplicar(); }); }).observe(document.body, { childList: true, subtree: true });
  aplicar();
  window.__v8Paso1Aplicar = aplicar; // para las pruebas: prender y apagar en la misma página
})();
