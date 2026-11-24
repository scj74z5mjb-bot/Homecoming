/* spec 6v8.70 (arreglo de error, hallazgo de Diseño del 24 nov): con el teléfono sin poder guardar, «Descargar respaldo» decía
   «No se pudo guardar en este teléfono.» encima de «Archivo listo. Guardalo donde lo encontrés.»: downloadFile pone backup_done y
   después bkDownload guarda la fecha de la copia (save(true)), que falla y pone save_fail. Ahora ese guardado dice su propio aviso
   (nf, como restaurar): queda «Archivo listo…». El archivo ya llevaba todo, también lo no guardado. Ningún texto nuevo.
   window.__v8DescargaAviso = false la apaga. */
(function () {
  if (typeof bkDownload !== 'function' || typeof save !== 'function') return;
  let enDescarga = false;
  const baseSave = save, baseBk = bkDownload;
  save = function (q, nf) { return baseSave.call(this, q, nf || (enDescarga && window.__v8DescargaAviso !== false)); };
  bkDownload = function () { enDescarga = true; try { return baseBk.apply(this, arguments); } finally { enDescarga = false; } };
})();
