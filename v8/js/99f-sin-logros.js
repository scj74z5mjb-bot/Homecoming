/* spec 6v8.85 (P148, K148; Wil 25 nov, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGWnFkJh6ked124rZYuyaH8o, 14:50:17Z, «Quitarlos de la beta»):
   los logros fuera de la beta. Sin la fila «Tus logros» de Progreso, sin álbum ni hoja de sticker, sin «Logro nuevo» y sin el paso «Tu álbum»
   del recorrido de Progreso; el paso 1 de ese recorrido pierde «Cada logro trae un sticker.» (lectura de la directora, 14:56Z).
   Los logros se siguen contando (S.earned, en silencio) y S.achWait queda vacío. Nada se borra: window.__v8Logros = true lo vuelve todo como antes
   (las pruebas que miden la fila, el álbum o el aviso lo prenden). */
(function(){
  if (typeof render !== 'function') return;
  if (window.__v8Logros !== true) window.__v8Logros = false;
  const off = () => window.__v8Logros !== true, H = document.documentElement, q = (s, r) => (r || document).querySelector(s);
  try {
    Object.assign(I18N.es, { ct_prog1s_b: 'Las horas que traés de vuelta a casa.' });
    Object.assign(I18N.en, { ct_prog1s_b: 'The hours you bring back home.' });
  } catch (e) {}
  // 1 · la fila «Tus logros»: la tarjeta de 6v8.31 queda con «Historial de pagos»; sin pagos, no sale
  function correr(){
    H.classList.toggle('v8-sinlogros', off());
    if (!off()) return;
    document.querySelectorAll('#view .door[data-action=album]').forEach(d => {
      const sc = d.closest('#stkCard'); d.remove();
      if (sc && !q('#paysRow', sc)) sc.remove();
    });
  }
  (window.__v8runs = window.__v8runs || []).push(correr);
  new MutationObserver(() => { if (off() && q('#view .door[data-action=album]')) correr(); }).observe(document.body, { childList: true, subtree: true });
  // 2 · el álbum y la hoja de cada sticker no se abren; «Logro nuevo» no sale
  for (const n of ['shAlbum', 'shStk', 'achToast']) {
    const f = window[n]; if (typeof f !== 'function') continue;
    window[n] = function () { if (off()) return; return f.apply(this, arguments); };
  }
  const T = window.toast;
  if (typeof T === 'function') window.toast = function (m, ach) { if (ach && off()) return; return T.apply(this, arguments); };
  // los logros se cuentan igual; la fila de espera queda vacía, así al prenderlos no sale una fila de avisos viejos
  const C = window.checkAchievements;
  if (typeof C === 'function') window.checkAchievements = function () { const r = C.apply(this, arguments); if (off() && S && Array.isArray(S.achWait) && S.achWait.length) S.achWait = []; return r; };
  try { if (off() && S && Array.isArray(S.achWait) && S.achWait.length) { S.achWait = []; save(); } } catch (e) {}
  try { const e = document.getElementById('toast'); if (off() && e && e._ach && e.classList.contains('on')) e.classList.remove('on'); } catch (e) {}
  // 3 · el recorrido de Progreso: sin el paso «Tu álbum»; el paso 1 sin la frase del sticker
  if (typeof TIPS === 'object' && typeof TIPS.progress === 'function') {
    const P = TIPS.progress;
    TIPS.progress = function () { const L = P.apply(this, arguments); if (!off()) return L;
      return L.filter(x => !(x && x.sel === '#stkCard')).map(x => x && x.b === 'ct_prog1_b' ? Object.assign({}, x, { b: 'ct_prog1s_b' }) : x); };
  }
  correr();
})();
