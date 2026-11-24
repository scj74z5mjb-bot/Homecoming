/* spec 6v8.69 (frases, tanda 1 de Diseño; Wil 24 nov 07:55:34Z, «Lo que te llega, menos lo que sale» en la tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG6QnVj2a2EHufF73MJzJ4Vm):
   el primer paso del recorrido de Tu plata con salario y lo básico (pp_ct_mn1_b) dice «Es lo que te llega, menos lo que sale.» y sigue la oración del ahorro (6z.3).
   Solo esa clave: ct_mn1_b y ct_mn1n_b no están votadas; sh_extra_sub se queda «Como está» (07:55:45Z). window.__v8FraseMn1 = false la apaga. */
(function () {
  if (window.__v8FraseMn1 === false || typeof I18N !== 'object') return;
  try {
    I18N.es.pp_ct_mn1_b = 'Es lo que te llega, menos lo que sale. Tu ahorro de emergencia está en Progreso.';
    I18N.en.pp_ct_mn1_b = 'It is what comes in, minus what goes out. Your emergency savings are in Progress.';
  } catch (e) {}
})();
