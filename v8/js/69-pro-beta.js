/* La beta con el PRO prendido desde el inicio (spec 6v8.41, P176; Wil 17 nov 23:43:17Z y 18 nov 00:09:23Z).
   1. Sin la marca S.proBeta, el PRO se prende como con «Activar el PRO» (pfToggle): S.pro.on = true y su recorrido queda pendiente
      (S.proTour = 1). No abre hojas ni cambia de pestaña. Se mira después de cada render(): primera vez, quien ya usaba la app y «Borrar todo».
   2. Con la marca, nunca más: si la persona lo apaga, queda apagado. La marca va con los datos (también en el archivo), no en SH_KEYS: «Borrar todo», datos de ejemplo o un archivo de antes la quitan y el PRO se prende otra vez.
   3. Arriba de la hoja «Lo básico» con el PRO (k 'tpbg', capa 52), debajo del título: «Gratis durante la beta» (pro_beta_free) en letra de ayuda.
   window.__v8ProBeta = false la apaga (solo pruebas). */
(function () {
  if (typeof proS !== 'function' || typeof proOn !== 'function' || typeof t !== 'function') return;
  Object.assign(I18N.es, { pro_beta_free: 'Gratis durante la beta' });
  Object.assign(I18N.en, { pro_beta_free: 'Free during the beta' });
  const apagada = () => window.__v8ProBeta === false;

  function prender() {
    if (apagada() || !S || S.proBeta === 1) return false;
    const P = proS(), was = P.on === true;
    P.on = true; S.proBeta = 1;
    if (!was && S.proTour !== 1) S.proTour = 1;   // como pfToggle: el recorrido del PRO pendiente hasta verse
    save(); return !was;
  }

  function linea() {
    if (apagada() || !proOn()) return;
    const body = document.getElementById('sheetBody'), sh = document.getElementById('sheet');
    if (!body || !sh || !sh.classList.contains('open')) return;
    const k = typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null;
    if (k !== 'tpbg' || body.querySelector('.pro-beta')) return;
    const h3 = body.querySelector('h3'); if (!h3) return;
    const p = document.createElement('p'); p.className = 'hint pro-beta'; p.dataset.k = 'pro_beta_free'; p.textContent = t('pro_beta_free');
    h3.after(p);
  }

  let pintando = false;
  (window.__v8runs = window.__v8runs || []).push(() => {
    if (pintando) return;
    if (prender()) { pintando = true; try { render(); } finally { pintando = false; } }
  });
  const mo = new MutationObserver(() => { try { linea(); } catch (e) { setTimeout(() => { throw e; }); } });
  const arrancar = () => { const b = document.getElementById('sheetBody'); if (b) mo.observe(b, { childList: true }); else setTimeout(arrancar, 200); };
  arrancar();
  if (prender() && typeof render === 'function') render();
})();
