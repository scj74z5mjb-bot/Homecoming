// Maqueta «Confirmación dentro de la hoja» (tanda 2, hojas sobre hojas). Solo MUEVE el nodo #confirm que ya existe:
// cuando la app pregunta (ask) con una hoja o pantalla abierta, el mismo #confirm (mismo texto, mismos dos botones) se coloca dentro de la hoja,
// en el lugar del botón que la abrió (el botón se esconde mientras se pregunta). Al contestar, vuelve a su lugar en <body> y el botón reaparece.
// No cambia qué hace ninguna cosa: ask(), answer() y los botones confirm-yes / confirm-no son los de la app.
(() => {
  if (window.__hsDentro) return; window.__hsDentro = true;
  const st = document.createElement('style');
  st.textContent = '#sheetBody>.confirm.hs-dentro,#sheetBody .confirm.hs-dentro{position:static!important;left:auto!important;right:auto!important;bottom:auto!important;transform:none!important;transition:none!important;margin:16px 0 0!important;max-width:none!important;z-index:auto!important;visibility:visible!important;box-shadow:none!important}'
    + '#sheetBody .confirm.hs-dentro .sheet-handle{display:none!important}.hs-escondido{display:none!important}';
  document.head.appendChild(st);
  const conf = $('confirm'), casa = conf.parentNode, sig = conf.nextSibling; let esc = null;
  const o = ask;
  window.ask = function () {
    const boton = (typeof SHTAP !== 'undefined' && SHTAP && SHTAP.isConnected && $('sheetBody').contains(SHTAP)) ? SHTAP : null;
    const p = o.apply(this, arguments);
    if (sheetOpen() && boton) {
      // la «fila» es el bloque de primer nivel de la hoja que contiene el botón (.btnrow, .doors, .pf-two…): la confirmación va debajo de ese bloque, nunca dentro de una fila o grilla
      let fila = boton; while (fila.parentElement && fila.parentElement !== $('sheetBody')) fila = fila.parentElement; if (fila === boton) fila = null;
      const otros = fila ? [...fila.children].filter(x => x !== boton && x.getBoundingClientRect().width > 0) : [];
      // si el botón comparte fila con otros («Quitar» al lado de «Listo»), la confirmación va debajo de esa fila y solo se esconde el botón; si está solo, toma el lugar de su fila
      esc = fila && !otros.length ? fila : boton;
      (fila || boton).after(conf); esc.classList.add('hs-escondido'); conf.classList.add('hs-dentro');
      // la hoja no queda tapada ni inerte: la pregunta es parte de ella
      document.body.classList.remove('asking');
      try { if (Array.isArray(ASKI)) { ASKI = ASKI.filter(x => x !== $('sheet')); } } catch (e) {}
      $('sheet').inert = false;
    } else if (sheetOpen() && window.__hsDentroAlFinal) { // solo para la lámina de las tres opciones: una pregunta abierta desde el código (sin botón que la abra) va al final de la hoja
      esc = null; $('sheetBody').appendChild(conf); conf.classList.add('hs-dentro'); document.body.classList.remove('asking');
      try { if (Array.isArray(ASKI)) { ASKI = ASKI.filter(x => x !== $('sheet')); } } catch (e) {}
      $('sheet').inert = false;
    }
    if (conf.classList.contains('hs-dentro')) {
      conf.scrollIntoView({ block: 'nearest' });
      setTimeout(() => { if (conf.classList.contains('hs-dentro')) $('confirmNo').focus({ preventScroll: true }); }, 60);
    }
    return p;
  };
  const a = answer;
  window.answer = function () {
    if (conf.classList.contains('hs-dentro')) { conf.classList.remove('hs-dentro'); casa.insertBefore(conf, sig); if (esc) esc.classList.remove('hs-escondido'); esc = null; }
    return a.apply(this, arguments);
  };
})();
