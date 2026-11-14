/* spec 6v8.11 a y b · siete textos en inglés más cortos (Wil, tarjeta 1, 14 nov 08:54:45Z, «S: los 7 más cortos») y el precio del PRO
   en español con punto decimal, como manda la sección M (montos al estilo de EE. UU. en los dos idiomas; con coma se leía 499).
   Solo cambian valores de claves que ya existen: la paridad ES/EN no cambia. El español de las siete queda igual. */
(function () {
  if (typeof I18N !== 'object' || !I18N.en || !I18N.es) return;
  Object.assign(I18N.en, {
    due_on: 'due the {day}', due_day: 'due the {day}',
    focus_list: 'This month’s {n} payments',
    f_salary: 'Money in each month',
    f_min_card: 'Monthly minimum',
    wz3_h: 'How much do you set aside monthly for emergencies?',
    pa_q: 'Is that all for {name} this month?',
    yv_which_prev: 'The last one'
  });
  if (I18N.es.pp_off_price === 'US$4,99 al mes o US$29,99 al año. En la beta es gratis.') I18N.es.pp_off_price = 'US$4.99 al mes o US$29.99 al año. En la beta es gratis.';
})();
