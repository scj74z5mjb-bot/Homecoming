/* mutantes.js · un error a propósito por caso de arreglos.py (window.__MUT = 'b1' … 'd5'). Va en una COPIA de la app (mutantes.sh), antes del
   código de la app y antes de la maqueta, y vuelve a hacer lo que 6ah arregla, mirando solo lo que se ve (eventos, campos, S, save, render).
   Con una v7.90 buena (o la v7.89 con maqueta.js), cada mutante tiene que hacer FALLAR su caso; si su caso pasa, la prueba no mide eso. */
(() => {
  const M = String(window.__MUT || '');
  if (!M) return;
  const sheet = () => document.getElementById('sheet');
  const cerrar = () => { try { closeSheet(true); } catch (_) {} };
  const insertar = (c, v) => { c.value = ''; document.execCommand('insertText', false, v); };
  let y0 = null, yl = null, dedos = 0, adentro = false;
  window.addEventListener('touchstart', e => {
    dedos = Math.max(dedos, e.touches.length);
    if (e.touches.length === 1) { y0 = e.touches[0].clientY; yl = y0; dedos = 1; adentro = !!(e.target.closest && e.target.closest('#pfTxt')); }
  }, { capture: true, passive: true });
  window.addEventListener('touchmove', e => { dedos = Math.max(dedos, e.touches.length); yl = e.touches[0].clientY; }, { capture: true, passive: true });
  window.addEventListener('touchend', e => {
    if (e.touches.length) return;
    const dy = (yl || 0) - (y0 || 0);
    if (M === 'b1' && adentro && dy > 90) cerrar();               // b1: deslizar dentro del cuadro cierra la hoja
    if (M === 'b2' && dedos >= 2 && dy > 90) cerrar();             // b2: dos dedos que bajan cierran la hoja
  }, { capture: true, passive: true });

  if (M === 'b3' || M === 'b4') {
    let otra = false, vioColor = false;
    new MutationObserver(() => {
      const b = document.getElementById('sheetBody'); if (!b) return;
      if (M === 'b3') {                                             // b3: al volver a la hoja de Casa, el campo vuelve vacío
        if (!b.querySelector('#bgAmt')) otra = true;
        else if (otra) { otra = false; setTimeout(() => { const c = document.getElementById('bgAmt'); if (c) c.value = ''; }, 150); }
      } else {                                                      // b4: al volver del color, la pantalla sube y el foco va a Casa
        if (b.querySelector('[data-action=bg-c-ok]')) vioColor = true;
        else if (vioColor && document.getElementById('bgA_casa')) {
          vioColor = false;
          setTimeout(() => { const s = sheet(); if (s) s.scrollTop = 0; const c = document.getElementById('bgA_casa'); if (c) c.focus(); }, 600);
        }
      }
    }).observe(document.documentElement || document, { childList: true, subtree: true });
  }

  if (M === 'b5') {                                                 // b5: el cambio de tema del teléfono borra lo escrito
    const mq = matchMedia('(prefers-color-scheme: dark)');
    mq.onchange = () => setTimeout(() => ['view', 'sheetBody'].forEach(id => { const r = document.getElementById(id); if (r) r.querySelectorAll('input[id]').forEach(c => { if (c.type !== 'hidden') c.value = ''; }); }), 200);
  }

  if (M === 'd1' || M === 'd2') {
    window.addEventListener('paste', e => {
      const c = e.target; if (!c || !c.matches || !c.matches('input[data-amt]')) return;
      const s = (e.clipboardData && e.clipboardData.getData('text/plain')) || '';
      if (M === 'd1' && /[.,]\s*$/.test(s)) {                       // d1: el punto del final se lee como decimal (₡350.000. → 350)
        e.preventDefault(); e.stopImmediatePropagation(); insertar(c, (s.match(/\d+/) || ['0'])[0]);
      }
      if (M === 'd2' && /[A-Za-z:]/.test(s)) {                      // d2: con letras, la coma decimal se toma como de miles
        e.preventDefault(); e.stopImmediatePropagation(); insertar(c, s.replace(/\D/g, ''));
      }
    }, true);
  }

  if (M === 'd3') document.addEventListener('click', e => {         // d3: el espacio fino corta el número
    if (e.target.closest && e.target.closest('[data-action=pf-paste-add]')) { const t = document.getElementById('pfTxt'); if (t) t.value = t.value.replace(/\u2009/g, '\n'); }
  }, true);

  if (M === 'd4') document.addEventListener('click', e => {         // d4: el segundo gasto se queda con el id del primero
    if (e.target.id !== 'confirmYes') return;
    const t0 = Date.now(), iv = setInterval(() => {
      if (Date.now() - t0 > 6000) return clearInterval(iv);
      try {
        const g = S.pro.g, a = g.find(x => x.m === 'PRIMERO'), b = g.find(x => x.m === 'SEGUNDO');
        if (a && b && a.id !== b.id) { b.id = a.id; save(true); }
      } catch (_) {}
    }, 40);
  }, true);

  if (M === 'd5') {                                                 // d5: un nombre de puros invisibles se guarda tal cual
    const INV = /[\s\u200b-\u200f\u2060-\u2064\u3164\ufeff]/g;
    document.addEventListener('click', e => {
      if (!e.target.closest) return;
      if (e.target.closest('[data-action=bg-save]')) {
        const c = document.getElementById('bgN_casa'), v = c && c.value;
        if (v && !v.replace(INV, '')) setTimeout(() => { try { S.pro.grp.find(g => g.id === 'casa').n = v; save(true); render(true); } catch (_) {} }, 300);
      }
      if (e.target.closest('[data-action=debt-save]')) {
        const c = document.getElementById('dName'), v = c && c.value;
        if (v && !v.replace(INV, '') && /[\u2060\u3164]/.test(v)) setTimeout(() => { try { S.debts[0].name = v; save(true); render(true); } catch (_) {} }, 300);
      }
      if (e.target.id === 'confirmYes') {
        const t0 = Date.now(), iv = setInterval(() => {
          if (Date.now() - t0 > 6000) return clearInterval(iv);
          try { const g = S.pro.grp.find(x => x.id === 'casa'); if (g && g.n === '') { g.n = '\u2060'; save(true); render(true); } } catch (_) {}
        }, 40);
      }
    }, true);
  }
})();
