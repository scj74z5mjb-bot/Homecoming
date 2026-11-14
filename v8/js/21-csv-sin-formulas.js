/* spec 6v8.11 h (S3 de la revisión de seguridad, 14 nov) · en el CSV, un nombre de deuda que empieza con = + - @, tabulador o
   retorno lleva delante un apóstrofo, para que Excel y Sheets no lo tomen como fórmula. Solo el nombre: csv() de la app lo pasa
   por cleanName(); mientras csv() corre, cleanName() devuelve el nombre ya neutralizado. Los montos siguen siendo números. */
(function () {
  if (typeof csv !== 'function' || typeof cleanName !== 'function') return;
  const neutro = s => (typeof s === 'string' && /^[=+\-@\t\r]/.test(s)) ? "'" + s : s;
  window.__v8CsvNeutro = true;   // las pruebas lo apagan con MUTANTE
  const csvApp = csv;
  csv = function () {
    if (!window.__v8CsvNeutro) return csvApp.apply(this, arguments);
    const cn = cleanName;
    cleanName = function () { return neutro(cn.apply(this, arguments)); };
    try { return csvApp.apply(this, arguments); } finally { cleanName = cn; }
  };
})();
