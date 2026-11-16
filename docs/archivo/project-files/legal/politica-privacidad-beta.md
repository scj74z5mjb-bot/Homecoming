# Borrador: política de privacidad de la beta

> **Borrador para revisar con el abogado. No reemplaza su revisión.** Lo que va entre corchetes lo completa Wilmer. Escrito para la beta (PWA, 5 a 8 personas). Para la app nativa hay que reescribirlo.
>
> Cómo se cumple cada punto del art. 5.1 de la Ley 8968: (a) existencia de la base y (e) tratamiento → «Qué guarda la app»; (b) fines y (c) destinatarios → «Lo que sí nos llega»; (d) y (f) carácter facultativo → «¿Tenés que dar estos datos?»; (g) derechos → «Tus derechos»; (h) responsable → «Quién es responsable».

---

## Homecoming · Política de privacidad (beta)

Última actualización: [fecha].

### En corto
- Tus números se quedan en tu teléfono. No nos llegan.
- No hay cuentas, anuncios ni rastreo.
- Lo único que nos llega es lo que vos nos mandás por WhatsApp.

### Quién es responsable
Wilmer Blandón Cabrera, persona física, Costa Rica.
Contacto: wblandon@outlook.com, o por el mismo WhatsApp de la beta.
Dirección: San José, Costa Rica. [El abogado dice si alcanza o si hace falta cantón y distrito.]

### Qué guarda la app y dónde
La app guarda en tu teléfono, dentro del navegador, lo que vos escribís:
- tu nombre (si lo ponés);
- tu salario, tus gastos básicos y tu día de pago;
- tus deudas: nombre, saldo, tasa, pago mínimo, día de pago y póliza;
- tus pagos, tu ahorro, tus gastos del año y tu aguinaldo;
- tus preferencias: idioma y tema.

Todo eso se queda en tu teléfono. No lo mandamos a ningún servidor. Nosotros no lo podemos ver.

[Solo si el respaldo automático está encendido en la beta: «Si encendés "Tu respaldo", una copia de tus números se guarda en un servidor de Netlify, cerrada con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. «Borrar todo» no borra esa copia: para borrarla, usá «Borrar mi copia del servidor» en "Tu respaldo".»]

### Lo que sale de tu teléfono solo si vos lo hacés
- **Archivo de respaldo, archivo de pagos y recordatorios del calendario.** Son archivos que bajás vos. **No van cerrados con clave:** quien tenga el archivo puede leer tus números y los nombres de tus deudas. Guardalos donde solo vos los veás.
- **La encuesta [y «Contanos», cuando exista].** Abre WhatsApp con el mensaje ya escrito. Vos lo revisás y lo mandás. No hace falta poner montos.
- **Capturas de pantalla.** Si nos mandás una, usá los datos de ejemplo o tapá los montos.

### Lo que sí nos llega, y para qué
Si nos escribís por WhatsApp, vemos tu nombre, tu número y lo que escribás o mandés (por ejemplo, capturas de pantalla).
- Lo usamos solo para mejorar la app y para contestarte.
- No lo vendemos ni lo compartimos con nadie.
- Lo borramos [a más tardar 30 días después de terminar la beta], o antes si nos lo pedís.

WhatsApp es un servicio de Meta, que usa servidores fuera de Costa Rica. Lo que mandés por ahí también sigue las reglas de privacidad de WhatsApp.

### El sitio donde vive la app
La app se publica en Netlify, una empresa de Estados Unidos. Como cualquier página web, Netlify anota datos técnicos de cada visita: dirección IP, tipo de navegador y hora. Nosotros no usamos esos datos para conocerte.

### ¿Tenés que dar estos datos?
No. Podés probar la app con números inventados o con los datos de ejemplo. Si no ponés tus números reales, el plan no va a reflejar tu situación, pero nada más pasa.

### Tus derechos
Podés pedirnos, gratis:
- saber qué datos tuyos tenemos (solo los mensajes de WhatsApp);
- corregirlos;
- borrarlos;
- retirar tu permiso.

Escribinos a wblandon@outlook.com o por WhatsApp. Te contestamos en un plazo máximo de 5 días hábiles.
Si creés que no cumplimos, podés acudir a la Agencia de Protección de Datos de los Habitantes (PRODHAB).

### Cómo borrar tus datos de la app
En Ajustes, tocá «Borrar todo». Se borra todo lo que la app guardó en tu teléfono.
Si borrás los datos del navegador, también se borran tus números. Por eso conviene bajar un respaldo de vez en cuando.

### Cuidá tu teléfono
La app no tiene clave propia. Quien use tu teléfono desbloqueado puede ver tus números. Usá el bloqueo de pantalla.

### Personas menores de edad
La app es para personas mayores de 18 años.

### Cambios
Si cambiamos esta política, te avisamos por WhatsApp antes de que el cambio aplique.

---

## Mensaje de invitación (para mandar antes de la beta)

> Texto para WhatsApp. La persona contesta «Acepto». Esa respuesta es el consentimiento escrito (art. 5.2 de la ley; reglamento art. 6).

Hola, [nombre]. Gracias por probar Homecoming.

Antes de empezar, tres cosas:
1. Tus números se quedan en tu teléfono. Yo no los veo.
2. Si me escribís o me mandás capturas, uso eso solo para mejorar la app. No lo comparto con nadie y lo borro [a más tardar 30 días después de terminar la beta]. Para las capturas, usá los datos de ejemplo o tapá los montos.
3. La app es una prueba: puede fallar. Los números son estimados y no son asesoría financiera.

La política completa está aquí: [enlace].
Si estás de acuerdo, contestá «Acepto». Si en algún momento querés que borre lo que me mandaste, decímelo y lo borro.

---

## Cómo llegué a este borrador
- Los datos y las salidas salen del código de `beta-prueba` (v7.60.2) y del spec de App. No hay analítica ni llamadas externas en el código.
- Supuse que Wilmer es el responsable como persona física. Si forma una sociedad, cambia el responsable.
- Supuse que el respaldo automático va escondido en la beta (spec U1). Si no, se usa el párrafo entre corchetes.
- El plazo de 30 días para borrar los comentarios es una propuesta mía, sin fuente. Lo decide Wilmer.
- La política habla en «nosotros» y la invitación en «yo», porque la invitación es un mensaje personal de Wilmer. Si se prefiere, se unifica.
- En v7.60.2 la fila «Tu respaldo» se ve en Ajustes (lo comprobó el revisor en el código: la fila no tiene condición). Si la beta sale antes de la v7.62, el párrafo entre corchetes va sí o sí.
- No comprobé si quitar el ícono de la pantalla de inicio en iPhone borra los datos. Por eso la política solo promete «Borrar todo».
