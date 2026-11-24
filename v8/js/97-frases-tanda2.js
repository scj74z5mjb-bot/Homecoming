/* spec 6v8.73 (frases, tanda 2 de Diseño; Wil 24 nov 17:12:30Z, «Cambiar cuatro», decisión cmsg_0133ZathTTJuAGqCPyYETvPG2oTBor9Rfvk4G2RbQgNwmp;
   página https://claude.ai/artifact/FaZWk2MBJf3Vn9LnY4yBmp, maqueta en /mnt/project-files/diseno/v8-piloto/semana-16nov/frases/tanda2/):
   cuatro consejos de los recorridos, más cortos. Hoy paso 3 (ct_today3_b) y paso 5 (ct_today4_b); Tu plata paso 1 sin lo que te llega (ct_mn1_b)
   y sin lo básico (ct_mn1n_b). Solo esas cuatro: ct_prog1_b, ct_debts1_b y ct_today2_b quedan como están. window.__v8Frases2 = false la apaga. */
(function () {
  if (window.__v8Frases2 === false || typeof I18N !== 'object') return;
  try {
    Object.assign(I18N.es, {
      ct_today3_b: 'Es un cálculo: lo que te llega, menos lo que sale.',
      ct_today4_b: 'En «Deudas» ves a cuál le toca primero y cuándo terminás.',
      ct_mn1_b: 'Es lo que te llega, menos lo que sale. Tu ahorro de emergencia está en Progreso.',
      ct_mn1n_b: 'Anotá lo básico y te decimos cuánto te queda. Tu ahorro de emergencia está en Progreso.' });
    Object.assign(I18N.en, {
      ct_today3_b: 'It is an estimate: what comes in, minus what goes out.',
      ct_today4_b: 'In “Debts” you see which debt goes first and when you finish.',
      ct_mn1_b: 'It is what comes in, minus what goes out. Your emergency savings are in Progress.',
      ct_mn1n_b: 'Add your essentials and we will tell you what is left. Your emergency savings are in Progress.' });
  } catch (e) {}
})();
