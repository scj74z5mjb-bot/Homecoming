/* spec 6v8.77 (frases, cuarta tanda de Diseño; Wil 24 nov 19:00:52Z, «Mismas frases, otro orden», decisión cmsg_0133ZathTTJuAGqCPyYETvPGTbV9HAVEnNXg2UXiEb9Sz7;
   página https://claude.ai/artifact/9qWdqmbssCDmTYFaWDZv4D): cal_ask con las mismas cuatro frases y la de los montos al final.
   window.__v8CalOrden = false la apaga. */
(function () {
  if (window.__v8CalOrden === false || typeof I18N !== 'object') return;
  try {
    I18N.es.cal_ask = 'Para que tu calendario se actualice solo, guardamos en nuestro servidor el nombre de cada deuda y el día que vence. Quien tenga el enlace puede verlos. «Borrar todo» los borra. Los montos no salen de tu teléfono.';
    I18N.en.cal_ask = 'So your calendar updates by itself, we keep the name of each debt and its due day on our server. Anyone with the link can see them. “Erase everything” removes them. Amounts never leave your phone.';
  } catch (e) {}
})();
