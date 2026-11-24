/* spec 6v8.76 (frases, tercera tanda de Diseño; Wil 24 nov 19:00:47Z, «Los tres cambios», decisión cmsg_0133ZathTTJuAGqCPyYETvPGPkMUWLRqZQfoFM7B69Gw2e;
   página https://claude.ai/artifact/CuCePG8TA7QYXmjGCd6ZNT; textos de /mnt/project-files/diseno/v8-piloto/semana-16nov/frases/tanda3/maqueta3/,
   prop.json con "cambia": true y monto-banco.json con "propuesta": true más wz3_gap_tight, wi_job_t y wi_job_zero): 24 claves.
   14 del paso 4 sin «Empezar por»; 7 avisos de Tu plan sin el monto repetido; «quien te prestó» en vez de «el banco».
   plan_budget_min y plan_budget_min_cuo no se tocan. window.__v8Frases3 = false la apaga. */
(function () {
  if (window.__v8Frases3 === false || typeof I18N !== 'object') return;
  try {
    Object.assign(I18N.es, {
      wz4_why_snow_cuo: "Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.",
      wz4_why_snow_costs_cuo: "Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.",
      wz4_why_snow_cheaper_cuo: "Sin contar las compras a cuotas, es la más pequeña y además te ahorra {amount} de intereses frente a la más cara.",
      wz4_why_first_cuo: "Sin contar las compras a cuotas, es la más pequeña y la que cobra más intereses.",
      wz4_why_snow_onb: "Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.",
      wz4_why_snow_costs_onb: "Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.",
      wz4_why_snow_cheaper_onb: "Es la más pequeña de las que anotaste y además te ahorra {amount} de intereses frente a la más cara.",
      wz4_why_first_onb: "De las que anotaste, es la más pequeña y la que cobra más intereses.",
      wz4_why_aval_onb: "Es la que cobra más intereses de las que anotaste ({apr}% al año). Ahorrás {amount} de intereses frente a empezar por la más pequeña.",
      wz4_why_aval_costs_onb: "Es la que cobra más intereses de las que anotaste ({apr}% al año), pero empezar por la más pequeña te ahorraría {amount} de intereses.",
      wz4_why_snow_cuo_onb: "Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.",
      wz4_why_snow_costs_cuo_onb: "Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.",
      wz4_why_snow_cheaper_cuo_onb: "De las que anotaste y sin contar las compras a cuotas, es la más pequeña y además te ahorra {amount} de intereses frente a la más cara.",
      wz4_why_first_cuo_onb: "De las que anotaste y sin contar las compras a cuotas, es la más pequeña y la que cobra más intereses.",
      plan_under: "Los intereses (unos <strong>{interest}</strong> al mes) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con quien te prestó cambia eso.",
      plan_under_ins: "Los intereses y las pólizas (unos <strong>{interest}</strong> al mes) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con quien te prestó cambia eso.",
      plan_eq: "Los intereses (unos <strong>{interest}</strong> al mes) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con quien te prestó cambia eso.",
      plan_eq_ins: "Los intereses y las pólizas (unos <strong>{interest}</strong> al mes) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con quien te prestó cambia eso.",
      plan_budget_short: "Tus pagos suman <strong>{mins}</strong>. <span class=warn>Faltan {gap}</span> para cubrirlos. Tocá «Cambiar mi pago», o hablá con quien te prestó antes de atrasarte.",
      plan_budget_short_one_card: "Tu mínimo es <strong>{mins}</strong>. <span class=warn>Faltan {gap}</span> para cubrirlo. Tocá «Cambiar mi pago», o hablá con quien te prestó antes de atrasarte.",
      plan_budget_short_one_loan: "Tu cuota es <strong>{mins}</strong>. <span class=warn>Faltan {gap}</span> para cubrirla. Tocá «Cambiar mi pago», o hablá con quien te prestó antes de atrasarte.",
      wz3_gap_tight: "Aun sin poner nada de más ni ahorrar, lo que te llega no alcanza por {gap}. Revisá lo básico, y hablá con quien te prestó antes de atrasarte: casi siempre quedan más opciones.",
      wi_job_t: "Pagás solo lo básico y tus pagos, sin nada de más. Hablá con quien te prestó antes de fallar un pago: casi siempre quedan más opciones.",
      wi_job_zero: "Sin ingreso y sin ahorro, cada mes necesitaría otro apoyo. Hablá con quien te prestó antes de fallar un pago: casi siempre quedan más opciones. Y el primer mes de ahorro es la prioridad cuando vuelva el ingreso." });
    Object.assign(I18N.en, {
      wz4_why_snow_cuo: "It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.",
      wz4_why_snow_costs_cuo: "It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.",
      wz4_why_snow_cheaper_cuo: "Not counting installment purchases, it is the smallest and it also saves you {amount} in interest compared with the most expensive.",
      wz4_why_first_cuo: "Not counting installment purchases, it is the smallest and the one that charges the most interest.",
      wz4_why_snow_onb: "It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.",
      wz4_why_snow_costs_onb: "It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest.",
      wz4_why_snow_cheaper_onb: "It is the smallest of the ones you logged and it also saves you {amount} in interest compared with the most expensive.",
      wz4_why_first_onb: "Of the ones you logged, it is the smallest and the one that charges the most interest.",
      wz4_why_aval_onb: "It charges the most interest of the ones you logged ({apr}% a year). You save {amount} in interest compared with starting with the smallest.",
      wz4_why_aval_costs_onb: "It charges the most interest of the ones you logged ({apr}% a year), but starting with the smallest would save you {amount} in interest.",
      wz4_why_snow_cuo_onb: "It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.",
      wz4_why_snow_costs_cuo_onb: "It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.",
      wz4_why_snow_cheaper_cuo_onb: "Of the ones you logged, not counting installment purchases, it is the smallest and it also saves you {amount} in interest compared with the most expensive.",
      wz4_why_first_cuo_onb: "Of the ones you logged, not counting installment purchases, it is the smallest and the one that charges the most interest.",
      plan_under: "The interest (about <strong>{interest}</strong> a month) is more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to whoever lent you the money changes that.",
      plan_under_ins: "The interest and insurance (about <strong>{interest}</strong> a month) are more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to whoever lent you the money changes that.",
      plan_eq: "The interest (about <strong>{interest}</strong> a month) takes all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to whoever lent you the money changes that.",
      plan_eq_ins: "The interest and insurance (about <strong>{interest}</strong> a month) take all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to whoever lent you the money changes that.",
      plan_budget_short: "Your payments add up to <strong>{mins}</strong>. You are <span class=warn>{gap} short</span> of covering them. Tap “Change my payment”, or talk to whoever lent you the money before you fall behind.",
      plan_budget_short_one_card: "Your minimum payment is <strong>{mins}</strong>. You are <span class=warn>{gap} short</span> of covering it. Tap “Change my payment”, or talk to whoever lent you the money before you fall behind.",
      plan_budget_short_one_loan: "Your installment is <strong>{mins}</strong>. You are <span class=warn>{gap} short</span> of covering it. Tap “Change my payment”, or talk to whoever lent you the money before you fall behind.",
      wz3_gap_tight: "Even with nothing on top and no savings, what comes in falls {gap} short. Check your essentials, and talk to whoever lent you the money before you fall behind: there are almost always more options.",
      wi_job_t: "You pay only essentials and your payments, nothing extra. Talk to whoever lent you the money before you miss a payment: there are almost always more options.",
      wi_job_zero: "With no income and no savings, every month would need other support. Talk to whoever lent you the money before missing a payment: there are almost always more options. And one month of savings is the first priority when income returns." });
  } catch (e) {}
})();
