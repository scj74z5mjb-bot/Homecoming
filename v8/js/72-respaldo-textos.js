/* Textos del respaldo de un solo teléfono (spec 6v8.49 punto 4; Wil 20 nov 06:47:52Z, «Sí, como están»; la línea «El servidor está en
   Estados Unidos.» de sy_off_hint, Wil 07:23Z por el hilo de términos). Reemplazan los de 6j que hablaban de dos teléfonos, códigos y pareja.
   Solo se ven con el respaldo encendido (SW_RESPALDO); mientras siga escondido no cambia nada a la vista.
   window.__v8Textos49 = false deja los de antes (solo pruebas). */
(function () {
  if (window.__v8Textos49 === false || typeof I18N !== 'object') return;
  Object.assign(I18N.es, {
    sy_off_hint: 'Tus números se guardan cerrados en nuestro servidor, con una llave que solo tiene tu teléfono. Nosotros no la podemos abrir. Sirve si perdés o cambiás el teléfono. El servidor está en Estados Unidos.',
    sy_join_btn: 'Tengo una clave de rescate',
    sy_join_l: 'Clave de rescate',
    sy_err_fmt: 'Eso no parece una clave. La clave tiene 32 caracteres.',
    sy_rot_btn: 'Crear una clave nueva',
    sy_rot_confirm: 'Se crea una clave nueva. Si tu respaldo está abierto en otro teléfono (por ejemplo, uno que perdiste), ese deja de recibir cambios. Lo que ya tiene se queda en ese teléfono.',
    sy_del_confirm: 'Se borra la copia cerrada del servidor y se apaga el respaldo. Tus datos siguen en este teléfono.',
    sy_key_b: 'Anotala en papel o guardala fuera de este teléfono. Es la única forma de recuperar tus datos si perdés este teléfono. Nosotros no la tenemos y no la podemos recuperar.',
  });
  Object.assign(I18N.en, {
    sy_off_hint: 'Your numbers are stored locked on our server, with a key that only your phone has. We cannot open it. It helps if you lose or change your phone. The server is in the United States.',
    sy_join_btn: 'I have a rescue key',
    sy_join_l: 'Rescue key',
    sy_err_fmt: 'That does not look like a key. The key has 32 characters.',
    sy_rot_btn: 'Create a new key',
    sy_rot_confirm: 'A new key is created. If your backup is open on another phone (for example, one you lost), that phone stops getting changes. What it already has stays on that phone.',
    sy_del_confirm: 'The locked copy is deleted from the server and backup is turned off. Your data stays on this phone.',
    sy_key_b: 'Write it on paper or keep it somewhere other than this phone. It is the only way to get your data back if you lose this phone. We do not have it and cannot recover it.',
  });
})();
