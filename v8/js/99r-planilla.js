/* spec 6v8.111 (K229; Wil 30 nov 21:10:58Z, «Agregar la frase antes de la beta», tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGK1gBSVSFetd2kuPjweES5e):
   en la hoja «Lo que te llega al mes», debajo de «Si te pagan por quincena, sumá las dos.» (ing_quin), una línea más con la misma forma:
   «Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.» (ing_planilla). Sale donde sale ing_quin y solo ahí.
   No toca la matemática. El inglés es la propuesta del Constructor, sin voto todavía (6v8.111 punto 3).
   En la bienvenida (paso «¿Cuánto te llega al mes?», debajo de ob_h3note) la misma línea queda construida pero APAGADA: Wil no votó ese lugar;
   window.__v8PlanillaBienvenida = true la prende (para fotos y para cuando Wil decida). window.__v8Planilla = false apaga las dos. */
(function () {
  if (window.__v8Planilla === false || typeof I18N !== 'object' || typeof shIng !== 'function') return;
  try {
    I18N.es.ing_planilla = 'Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.';
    I18N.en.ing_planilla = 'If a loan is taken out of your paycheck, add it here and log it as a debt.';
  } catch (e) {}
  const linea = (cls) => { const p = document.createElement('p'); p.className = cls; p.textContent = t('ing_planilla'); return p; };
  const baseIng = shIng;
  shIng = function () {
    const r = baseIng.apply(this, arguments);
    document.querySelectorAll('#sheet .ing-q:not(.ing-plan)').forEach(q => {
      const n = q.nextElementSibling; if (!(n && n.classList.contains('ing-plan'))) q.after(linea('hint ing-q ing-plan'));
    });
    return r;
  };
  function bienvenida() {
    if (window.__v8PlanillaBienvenida !== true) return;
    document.querySelectorAll('#view .onb .onb-note3:not(.onb-plan)').forEach(q => {
      const n = q.nextElementSibling; if (!(n && n.classList.contains('onb-plan'))) q.after(linea('onb-note3 onb-plan'));
    });
  }
  (window.__v8runs = window.__v8runs || []).push(bienvenida);
})();
