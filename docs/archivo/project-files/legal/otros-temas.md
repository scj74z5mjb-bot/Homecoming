# Otros temas legales y de tiendas que encontré

> Lo «extra» que pidió Wilmer. Ordenado por urgencia. No reemplaza al abogado.

## Antes de la beta (urgente)

**1. El respaldo automático sigue vivo en la versión de prueba.**
En `beta-prueba` (v7.60.2) la fila «Tu respaldo» se dibuja siempre en Ajustes (no tiene condición en el código; lo comprobó el revisor) y el servidor responde (`x-hc-boveda: boveda-prueba`, medido hoy). Además, con el respaldo encendido, «Borrar todo» no borra la copia del servidor. El spec U1 ya pide esconderlo y apagar el motor con `SW_RESPALDO=false`, pero eso llega con la v7.62. Si la beta arranca antes, alguien podría subir sus finanzas cifradas a Netlify (EE. UU.). **Dueño: App.** Recomendación: que la versión que reciben las personas tenga el interruptor, y que el servidor de la beta no acepte paquetes.

**2. La encuesta promete cosas que no están decididas.**
`app/encuesta.html` dice: «PRO va a agregar un asistente el día de pago y el registro automático de tus correos del banco. ¿Pagarías US$2.99 al mes por eso?». El precio candidato es US$4,99 al mes (Wilmer, 14 oct 21:16Z, en Tablero; informe `/mnt/project-files/tablero/cobro-pro-2026-10-14.md`; lo tomé de la memoria del project, no del repo) y la lectura de correos no está aprobada. Una promesa en un texto público puede leerse como oferta. **Dueño: App.** Recomendación: preguntar sin prometer, con las 3 preguntas de pago que Wilmer cerró el 14 oct a las 21:42Z (si pagaría, cuánto al año, cómo; misma fuente).

**2b. La encuesta no trae el aviso que pide la ley.** El último párrafo del art. 5.1 de la Ley 8968 dice: «Cuando se utilicen cuestionarios u otros medios para la recolección de datos personales figurarán estas advertencias en forma claramente legible». La encuesta solo dice «No se guarda nada en ningún servidor». Falta decir quién es el responsable, para qué se usan las respuestas y enlazar la política. **Dueño: App, spec primero.**

**3. La app necesita un enlace a la política de privacidad.**
Apple (5.1.1(i)) y Google Play lo piden dentro de la app, no solo en la ficha. Para la beta alcanza con mandarla por WhatsApp; para la nativa hace falta una fila en Ajustes y una página pública. Es un cambio de pantalla: va al spec y Wilmer lo aprueba (regla 1). También necesita versión en inglés, como todo texto de la app.

**4. Los archivos que baja la persona no están cerrados con clave.**
El respaldo (`.json`), los pagos (`.csv`) y los recordatorios (`.ics`) son texto legible. Ya lo dice el borrador de la política. Más adelante se podría avisar en la app al bajarlos.

## Antes de la app nativa

**5. Apple podría pedir una sociedad.** Regla 5.1.1(ix): apps de «banca y servicios financieros» o que piden información sensible «should be submitted by a legal entity». Regla 3.2.1(viii): apps de «money management» deberían enviarlas instituciones financieras con licencia. Hay muchas apps de presupuesto de personas individuales, así que no es seguro que aplique. Una S.R.L. trae costos fijos (impuesto a personas jurídicas, beneficiarios finales, contabilidad). Pregunta 3 del abogado.

**6. Google Play pide tres formularios para toda app**, incluso en prueba cerrada: política de privacidad, «Data safety» y «Financial features declaration». Lo que solo se procesa en el teléfono no se declara como recolectado. En la declaración financiera no hay categoría de deudas o presupuesto; la más cercana es «Financial advice» u «Other». Elegir mal puede frenar la revisión.

**7. Cifrado y Apple.** El respaldo usa cifrado estándar del teléfono (WebCrypto). Apple pregunta por cifrado al subir cada versión (exportación). Suele ser exento, pero hay que contestarlo. No verificado hoy.

**8. El dato sensible decide el diseño del PRO.** Si el abogado dice que salario y deudas son dato sensible y que el consentimiento no basta, un servidor que sepa «quién debe cuánto» queda fuera. El cifrado de punta a punta sería el camino. Ver pregunta 1.

**9. Leer correos del banco tiene una barrera técnica, además de la legal.** Según la segunda opinión (Fable), leer Gmail exige permisos «restringidos» de Google con una auditoría de seguridad pagada cada año. **No lo verifiqué.** Si se confirma, la función cuesta más de lo que el PRO puede pagar con la meta de Wilmer.

## Cuando haya cobro

**10. Ley del consumidor (7472).** Precio claro, renovación y cancelación en español, retracto. Las tiendas cubren una parte. Pregunta 7.

**11. Hacienda y CCSS.** Inscribirse como actividad lucrativa, renta, CCSS como independiente, IVA de servicios digitales. Para el contador.

**12. Edad.** Fijar 18+ en las fichas de las tiendas. Los términos ya lo dicen.

## Cosas que ya están bien
- El código no tiene analítica, anuncios ni llamadas a terceros.
- No hay cuentas, así que Apple no exige borrar cuenta (5.1.1(v)).
- La beta lleva `x-robots-tag: noindex` (medido hoy).
- El tope de tasa de «No la sé» sale del comunicado del BCCR; recordar actualizarlo en enero 2027 (ya está en `CLAUDE.md`).

## Fuentes
- Apple, App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/ . Primaria.
- Google Play, Financial features declaration: https://support.google.com/googleplay/android-developer/answer/13849271 . Primaria.
- Google Play, Data safety: https://support.google.com/googleplay/android-developer/answer/10787469 . Primaria.
- Código de las ramas `beta-prueba` y App del repo, leído hoy.
- Segunda opinión de un agente Fable sobre un resumen escrito (sin ver código). Útil para detectar huecos; sus datos de memoria (costos, auditoría de Gmail) no están verificados.
