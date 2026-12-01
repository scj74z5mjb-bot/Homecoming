/* spec 6v8.111 (K229; Wil 30 nov 21:10:58Z, «Agregar la frase antes de la beta», tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGK1gBSVSFetd2kuPjweES5e):
   en la hoja «Lo que te llega al mes», debajo de «Si te pagan por quincena, sumá las dos.» (ing_quin), una línea más con la misma forma:
   «Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.» (ing_planilla). Siempre, también con la quincena anotada,
   donde ing_quin no sale: entonces va debajo de las filas (Wil 21:37:18Z, «Sí, que salga siempre»). Inglés con «paycheck» (21:37:23Z).
   En la bienvenida, paso «¿Cuánto te llega al mes?», debajo de ob_h3note (21:37:06Z, «Sí, prenderla en la bienvenida»); solo ahí, nunca
   debajo de ob_h_note en el paso de las horas, que usa la misma clase .onb-note3.
   No toca la matemática. Interruptores (solo pruebas): window.__v8Planilla = false apaga todo; __v8PlanillaBienvenida = false la quita de la
   bienvenida; __v8PlanillaSiempre = false la deja solo junto a ing_quin (como la primera versión). */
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
    const sh = document.getElementById('sheet');
    if (sh && !sh.querySelector('.ing-plan')) {
      const q = sh.querySelector('.ing-q'), filas = sh.querySelector('#ingRows');
      if (q) q.after(linea('hint ing-q ing-plan'));
      else if (filas && window.__v8PlanillaSiempre !== false) filas.after(linea('hint ing-q ing-plan'));   // con la quincena anotada
    }
    return r;
  };
  function bienvenida() {
    if (window.__v8PlanillaBienvenida === false) return;
    // solo la nota del paso del monto (ob_h3note); el paso de las horas usa la misma clase para ob_h_note y ahí no va (revisión 30 nov 23:24Z)
    const nota = t('ob_h3note');
    document.querySelectorAll('#view .onb .onb-note3:not(.onb-plan)').forEach(q => {
      if (q.textContent !== nota) return;
      const n = q.nextElementSibling; if (!(n && n.classList.contains('onb-plan'))) q.after(linea('onb-note3 onb-plan'));
    });
  }
  (window.__v8runs = window.__v8runs || []).push(bienvenida);
  bienvenida();   // también al cargar: recargar en el paso del monto dibuja la bienvenida antes de esta capa (Revisión 3, 30 nov 23:55Z)
})();
