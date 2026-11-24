/* spec 6v8.75 (P205, punto 8; Wil 24 nov 17:10:47Z «Dice qué pasa y qué hacer» y 18:46:49Z «La caja se queda»): cuando el teléfono no pudo guardar,
   el aviso es una caja roja que se queda: save_fail, la línea save_fail_l2, la «×» y «Descargar respaldo» (bkDownload). Después de bajar un archivo,
   la segunda línea dice el aviso de la descarga (backup_done); con otra falla vuelve save_fail_l2. Se va con la «×» o cuando un guardado funciona.
   Al abrir una hoja se esconde y vuelve igual (6bq.3). window.__v8CajaGuardar = false la apaga. */
(function () {
  if (window.__v8CajaGuardar === false || typeof toast !== 'function' || typeof save !== 'function' || typeof saveFail !== 'function') return;
  try { I18N.es.save_fail_l2 = 'Si cerrás la app ahora, lo que acabás de hacer se pierde.';
        I18N.en.save_fail_l2 = "If you close the app now, you'll lose what you just did."; } catch (e) {}
  const E = () => document.getElementById('toast');
  let activa = false, L2 = null, nueva = false, enDescarga = false;
  function clases(on) { const e = E(); if (e) ['cg-caja'].forEach(c => e.classList.toggle(c, on)); }
  function pintar() {
    const e = E(); if (!e) return;
    e.textContent = ''; clases(true); e.classList.remove('ach'); e._ach = null; e._stick = null;
    const tx = document.createElement('span'); tx.className = 'cg-t'; tx.append(t('save_fail'));
    const l = document.createElement('span'); l.className = 'cg-2'; l.textContent = L2 || t('save_fail_l2'); tx.appendChild(l); e.appendChild(tx);
    const x = document.createElement('button'); x.type = 'button'; x.className = 'cg-x'; x.setAttribute('aria-label', t('ach_zoom_close')); x.textContent = '×';
    x.addEventListener('click', ev => { ev.stopPropagation(); activa = false; clearTimeout(e._t); e.classList.remove('on'); });
    const b = document.createElement('button'); b.type = 'button'; b.className = 'cg-b'; b.textContent = t('backup');
    b.addEventListener('click', ev => { ev.stopPropagation(); bkDownload(); });
    e.append(x, b);
    e._at = Date.now(); clearTimeout(e._t); e.classList.add('on'); activa = true;
  }
  function quitar() { const e = E(); if (!e) return; clases(false); clearTimeout(e._t); e.classList.remove('on'); activa = false; L2 = null; }

  const baseToast = toast;
  toast = function (m, ach) {
    if (!ach && m === t('save_fail')) {
      const r = baseToast.apply(this, arguments); const e = E();
      if (e && e.classList.contains('on') && e.textContent === t('save_fail')) { if (nueva || !L2) L2 = t('save_fail_l2'); pintar(); }
      return r;
    }
    if (activa) {
      if (enDescarga && !ach) { L2 = m; pintar(); return; } // 6v8.75 punto 2: la descarga con la caja a la vista
      if (!ach) return;                                     // punto 4: la caja no la reemplaza un aviso que no viene de guardar
    }
    clases(false);
    return baseToast.apply(this, arguments);
  };
  const baseFail = saveFail;
  saveFail = function () { nueva = true; try { return baseFail.apply(this, arguments); } finally { nueva = false; } };
  const baseSave = save;
  save = function () { const ok = baseSave.apply(this, arguments); if (ok && activa) quitar(); return ok; };  // punto 4: el teléfono volvió a guardar
  if (typeof downloadFile === 'function') { const baseDl = downloadFile;
    downloadFile = function () { enDescarga = true; try { return baseDl.apply(this, arguments); } finally { enDescarga = false; } }; }
  if (typeof toastAway === 'function') { const baseAway = toastAway;
    toastAway = function () { const e = E(); if (activa && e && e.classList.contains('cg-caja')) { if (e.classList.contains('on')) { clearTimeout(e._t); e.classList.remove('on'); SFBACK = true; } return; } return baseAway.apply(this, arguments); }; }
})();
