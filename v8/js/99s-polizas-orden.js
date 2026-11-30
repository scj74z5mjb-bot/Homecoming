/* spec 6v8.112 (K228; Wil 30 nov 21:12:02Z «quiero que se arregle antes de la beta»; textos: tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG1MRRvnG12hBtadWg2WcH5R,
   21:36:46Z, «Sí, «de intereses y pólizas»»): al comparar bola de nieve y avalancha, el costo de cada orden es intereses + pólizas (el cambio de la
   cuenta está en el paso 4 de Armá tu plan y en la línea de Tu plan, con window.__v8K228). Cuando las pólizas de los dos órdenes no redondean igual,
   las 31 frases que dicen el monto usan su variante «_ins»: «de intereses y pólizas» / «in interest and insurance». Textos copiados tal cual de
   /mnt/project-files/constructor/2026-11-30-k228/frases.md. Sin pólizas, o con pólizas iguales, todo queda como hoy.
   Tu plan elige la clave «_ins» en el mismo lugar de la cuenta; el paso 4 pone window.__k228ins mientras llama a wizWhy, y aquí wizWhy usa la «_ins»
   de cada clave que la tiene. window.__v8K228 = false apaga las dos cosas (solo pruebas: pruebas/v8/k228.py con K228=0). */
(function () {
  if (typeof I18N === 'undefined' || typeof wizWhy !== 'function') return;
  const T = {
   es: {
    wz4_why_aval_ins: "Cobra más intereses ({apr}% al año). Ahorrás {amount} de intereses y pólizas frente a empezar por la más pequeña.",
    wz4_why_aval_costs_ins: "Cobra más intereses ({apr}% al año), pero empezar por la más pequeña te ahorraría {amount} de intereses y pólizas.",
    wz4_why_aval_vago_ins: "Te ahorra {amount} de intereses y pólizas frente a empezar por la más pequeña.",
    wz4_why_aval_vago_costs_ins: "Empezar por la más pequeña te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_ins: "Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_snow_costs_ins: "Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_cheaper_ins: "Es la más pequeña y además te ahorra {amount} de intereses y pólizas frente a la más cara.",
    wz4_why_snow_cuo_ins: "Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_snow_costs_cuo_ins: "Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_cheaper_cuo_ins: "Sin contar las compras a cuotas, es la más pequeña y además te ahorra {amount} de intereses y pólizas frente a la más cara.",
    wz4_why_snow_onb_ins: "Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_snow_costs_onb_ins: "Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_cheaper_onb_ins: "Es la más pequeña de las que anotaste y además te ahorra {amount} de intereses y pólizas frente a la más cara.",
    wz4_why_aval_onb_ins: "Es la que cobra más intereses de las que anotaste ({apr}% al año). Ahorrás {amount} de intereses y pólizas frente a empezar por la más pequeña.",
    wz4_why_aval_costs_onb_ins: "Es la que cobra más intereses de las que anotaste ({apr}% al año), pero empezar por la más pequeña te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_cuo_onb_ins: "Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_snow_costs_cuo_onb_ins: "Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_snow_cheaper_cuo_onb_ins: "De las que anotaste y sin contar las compras a cuotas, es la más pequeña y además te ahorra {amount} de intereses y pólizas frente a la más cara.",
    wz4_why_then_aval_ins: "Después de {prev}, seguir por {next} te ahorra {amount} de intereses y pólizas frente a seguir por la más pequeña.",
    wz4_why_then_aval_costs_ins: "Después de {prev}, seguir por la más pequeña te ahorraría {amount} de intereses y pólizas.",
    wz4_why_then_snow_ins: "Después de {prev}, seguir por la más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_then_snow_costs_ins: "Después de {prev}, seguir por la más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_then_snow_cheaper_ins: "Después de {prev}, seguir por {next} te ahorra {amount} de intereses y pólizas frente a seguir por la más cara.",
    wz4_why_gen_aval_ins: "Con los meses otra queda más pequeña, pero seguir siempre por la más cara te ahorra {amount} de intereses y pólizas frente a pasarte a la más pequeña.",
    wz4_why_gen_aval_costs_ins: "Con los meses otra queda más pequeña: pasarte a ella te ahorraría {amount} de intereses y pólizas.",
    wz4_why_gen_snow_ins: "Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría {amount} de intereses y pólizas, menos de una semana de tu trabajo.",
    wz4_why_gen_snow_costs_ins: "Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría {amount} de intereses y pólizas.",
    wz4_why_gen_snow_cheaper_ins: "Con los meses otra queda más pequeña y te pasás a ella. Eso te ahorra {amount} de intereses y pólizas frente a seguir siempre por la más cara.",
    cmp_aval_saves_ins: "Si pagás primero la más cara, pagás <strong>{diff}</strong> menos de intereses y pólizas en total.",
    cmp_snow_saves_ins: "Si pagás primero la más pequeña, pagás <strong>{diff}</strong> menos de intereses y pólizas en total.",
    cmp_same_ins: "Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses y pólizas."
   },
   en: {
    wz4_why_aval_ins: "It charges the most interest ({apr}% a year). You save {amount} in interest and insurance compared with starting with the smallest.",
    wz4_why_aval_costs_ins: "It charges the most interest ({apr}% a year), but starting with the smallest would save you {amount} in interest and insurance.",
    wz4_why_aval_vago_ins: "It saves you {amount} in interest and insurance compared with starting with the smallest.",
    wz4_why_aval_vago_costs_ins: "Starting with the smallest would save you {amount} in interest and insurance.",
    wz4_why_snow_ins: "It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_snow_costs_ins: "It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance.",
    wz4_why_snow_cheaper_ins: "It is the smallest and it also saves you {amount} in interest and insurance compared with the most expensive.",
    wz4_why_snow_cuo_ins: "It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_snow_costs_cuo_ins: "It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance.",
    wz4_why_snow_cheaper_cuo_ins: "Not counting installment purchases, it is the smallest and it also saves you {amount} in interest and insurance compared with the most expensive.",
    wz4_why_snow_onb_ins: "It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_snow_costs_onb_ins: "It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance.",
    wz4_why_snow_cheaper_onb_ins: "It is the smallest of the ones you logged and it also saves you {amount} in interest and insurance compared with the most expensive.",
    wz4_why_aval_onb_ins: "It charges the most interest of the ones you logged ({apr}% a year). You save {amount} in interest and insurance compared with starting with the smallest.",
    wz4_why_aval_costs_onb_ins: "It charges the most interest of the ones you logged ({apr}% a year), but starting with the smallest would save you {amount} in interest and insurance.",
    wz4_why_snow_cuo_onb_ins: "It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_snow_costs_cuo_onb_ins: "It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest and insurance.",
    wz4_why_snow_cheaper_cuo_onb_ins: "Of the ones you logged, not counting installment purchases, it is the smallest and it also saves you {amount} in interest and insurance compared with the most expensive.",
    wz4_why_then_aval_ins: "After {prev}, continuing with {next} saves you {amount} in interest and insurance compared with continuing with the smallest.",
    wz4_why_then_aval_costs_ins: "After {prev}, continuing with the smallest would save you {amount} in interest and insurance.",
    wz4_why_then_snow_ins: "After {prev}, continuing with the most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_then_snow_costs_ins: "After {prev}, continuing with the most expensive would save you {amount} in interest and insurance.",
    wz4_why_then_snow_cheaper_ins: "After {prev}, continuing with {next} saves you {amount} in interest and insurance compared with continuing with the most expensive.",
    wz4_why_gen_aval_ins: "Over the months another one gets smaller, but always continuing with the most expensive saves you {amount} in interest and insurance compared with switching to the smallest.",
    wz4_why_gen_aval_costs_ins: "Over the months another one gets smaller: switching to it would save you {amount} in interest and insurance.",
    wz4_why_gen_snow_ins: "Over the months another one gets smaller and you switch to it. Always continuing with the most expensive would save you {amount} in interest and insurance, less than a week of your work.",
    wz4_why_gen_snow_costs_ins: "Over the months another one gets smaller and you switch to it. Always continuing with the most expensive would save you {amount} in interest and insurance.",
    wz4_why_gen_snow_cheaper_ins: "Over the months another one gets smaller and you switch to it. That saves you {amount} in interest and insurance compared with always continuing with the most expensive.",
    cmp_aval_saves_ins: "If you pay the most expensive first, you pay <strong>{diff}</strong> less in interest and insurance in total.",
    cmp_snow_saves_ins: "If you pay the smallest first, you pay <strong>{diff}</strong> less in interest and insurance in total.",
    cmp_same_ins: "With your debts, both orders cost about the same in interest and insurance."
   }
  };
  for (const l of ['es', 'en']) if (I18N[l]) Object.assign(I18N[l], T[l]);
  const base = wizWhy;
  wizWhy = function () {
    if (!window.__k228ins) return base.apply(this, arguments);
    const t0 = t;
    t = function (k, v) { return t0(I18N[S.lang] && I18N[S.lang][k + '_ins'] != null ? k + '_ins' : k, v); };
    try { return base.apply(this, arguments); } finally { t = t0; }
  };
})();
