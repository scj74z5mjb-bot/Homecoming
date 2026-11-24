/* spec 6v8.66 (P199; Wil 24 nov 04:14Z, «Sí, así», hallazgo 2 parte A de Diseño): el error debajo de su campo.
   1. Armá tu plan, pasos 1 y 2: si el aviso de #wErr es de un campo (failAt con ERR_AT[id] === 'wErr', o wizErr(m, f)), #wErr pasa debajo
      del campo (o de su fila de dos, .two) y el campo lleva el borde rojo (.p199-err). Un aviso sin campo devuelve #wErr a su lugar.
      Al borrarse el aviso (la persona escribe) se quita el borde y #wErr vuelve. Si la pantalla se dibuja otra vez, se pone de nuevo.
   2. «Anotar un pago extra»: #xPrev con .warn (pasarse de todas las deudas) va debajo de «Monto»; con .hint (la sugerencia, 6aa.1) vuelve.
   Sin texto nuevo. window.__v8ErrCampo = false la apaga (MUTANTE=1 de pruebas/v8/errcampo.cjs). */
(function () {
  if (typeof failAt !== 'function' || typeof wizErr !== 'function' || typeof ERR_AT !== 'object') return;
  const off = () => window.__v8ErrCampo === false;
  const $i = id => document.getElementById(id);
  const fila = i => i.closest('.two') || i.closest('.mn-amt') || i;
  const enPaso = () => typeof wiz === 'object' && wiz && (wiz.step === 1 || wiz.step === 2) && !!document.querySelector('#view > section.wiz');
  const conTexto = e => !!e && !!e.textContent.trim() && !e.querySelector('.sr');
  let campo = null, marca = null;

  function soltar() {
    const e = $i('wErr');
    document.querySelectorAll('.p199-err').forEach(x => x.classList.remove('p199-err'));
    if (e && marca && marca.isConnected) marca.replaceWith(e); else if (marca && marca.isConnected) marca.remove();
    if (e) e.classList.remove('p199-bajo');
    marca = null; campo = null;
  }
  function poner(id, mirar) {
    const e = $i('wErr'), i = id && $i(id);
    if (off() || !e || !i || !enPaso() || !conTexto(e)) return;
    // 6v8.66 punto 8 (hallazgo 1 de Revisión, 24 nov): con el campo escondido (en «compra a cuotas» no se ven el saldo, la tasa ni la póliza),
    // el aviso se queda donde estaba antes de P199, sin borde
    if (window.__v8ErrCampoMal !== 'escondido' && !i.getClientRects().length) { if (campo) soltar(); return; }   // __v8ErrCampoMal: solo la prueba (MUTANTE=2)
    document.querySelectorAll('.p199-err').forEach(x => { if (x !== i) x.classList.remove('p199-err'); });
    if (!marca || !marca.isConnected) { marca = document.createComment('p199'); e.before(marca); }
    fila(i).after(e); e.classList.add('p199-bajo'); i.classList.add('p199-err'); campo = id;
    if (mirar) e.scrollIntoView({ block: 'center' });
  }

  const baseFail = failAt;
  failAt = function (id) {
    const r = baseFail.apply(this, arguments);
    if (!off() && ERR_AT[id] === 'wErr') poner(id, true);
    return r;
  };
  // los avisos viejos del paso 1 no traen campo (wizRead da f = ''): el campo sale de la clave del texto. Sin cambiar el foco.
  const DE = { wz_err_bal: 'wBal', wz_err_rate: 'wApr', wz_err_min: 'wMin', wz_err_due: 'wDue', wz_err_left: 'wLeft' };
  const deTexto = m => { if (typeof t !== 'function') return ''; const k = Object.keys(DE).find(k => t(k) === m); return k ? DE[k] : ''; };
  const baseWiz = wizErr;
  wizErr = function (m, f) {
    const id = off() ? '' : (f || deTexto(m));
    if (!off() && !id && campo) soltar();
    const r = baseWiz.apply(this, arguments);
    if (id) poner(id, true);
    return r;
  };

  // el aviso se borra (la persona escribe) o la pantalla se dibuja otra vez
  new MutationObserver(() => {
    if (!campo) return;
    const e = $i('wErr');
    if (!conTexto(e) || !enPaso()) { soltar(); return; }
    if (!$i(campo) || !e.classList.contains('p199-bajo')) poner(campo, false);
  }).observe(document.documentElement, { childList: true, subtree: true, characterData: true });

  // 6v8.66 punto 8: al cambiar el tipo con el aviso abierto, si su campo se esconde, el aviso vuelve a su lugar
  if (typeof wizTypeUI === 'function') { const baseT = wizTypeUI; wizTypeUI = function () { const r = baseT.apply(this, arguments); const i = campo && $i(campo); if (window.__v8ErrCampoMal !== 'escondido' && i && !i.getClientRects().length) soltar(); return r; }; }

  // 2. «Anotar un pago extra»
  function extra() {
    const p = $i('xPrev'), i = $i('xAmt'), w = $i('xRestW'); if (!p || !i) return;
    const abajo = !off() && p.classList.contains('warn') && p.textContent.trim() !== '';
    if (abajo) { if (!p.classList.contains('p199-bajo')) { fila(i).after(p); p.classList.add('p199-bajo'); } }
    else if (p.classList.contains('p199-bajo')) { p.classList.remove('p199-bajo'); if (w) w.before(p); }
  }
  if (typeof shExtra === 'function') {
    const baseX = shExtra;
    shExtra = function () {
      const r = baseX.apply(this, arguments);
      const p = $i('xPrev'); if (p) new MutationObserver(extra).observe(p, { attributes: true, attributeFilter: ['class'], childList: true, subtree: true, characterData: true });
      return r;
    };
  }
})();
