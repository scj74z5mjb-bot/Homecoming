/* spec 6v8.36 (PASE fila 46; Wil 17 nov, tarjeta de 13:46:03Z): en Tu plata, la línea chica de la cajita «Por día» (day_sub) dice
   «repartido en todo el mes» / «spread over the whole month». Antes «del mes, parejo» / «of the month, evenly» (8f 14 A). Solo esa línea. */
(function () {
  try { I18N.es.day_sub = 'repartido en todo el mes'; I18N.en.day_sub = 'spread over the whole month'; } catch (e) {}
})();
