# Ley 8968 y la beta de Homecoming

> **Esto no es asesoría legal.** Es trabajo previo para que la consulta con el abogado sea corta. Las conclusiones son mi lectura del texto; el abogado las confirma o las corrige.

Fecha: 15 oct 2026. Textos leídos completos en el SCIJ (Procuraduría), versión vigente:
- Ley 8968, versión 1 de 1 («Usted está en la última versión de la norma»). Copia: [fuentes/ley-8968-texto-scij-2026-10-15.txt](fuentes/ley-8968-texto-scij-2026-10-15.txt)
- Reglamento, Decreto 37554-JP, versión 3 de 3 (21 feb 2019; incluye la reforma del Decreto 40008-JP de 2016). Copia: [fuentes/reglamento-37554-texto-scij-2026-10-15.txt](fuentes/reglamento-37554-texto-scij-2026-10-15.txt)

## 1. Qué datos toca la beta (comprobado en el código)

Revisé `app/index.html` de la rama `beta-prueba` (v7.60.2) y de la rama App.

| Dato | Dónde vive | ¿Le llega a Wilmer? |
|---|---|---|
| Nombre de pila, salario, horas, gastos básicos, día de pago, monto para deudas | `localStorage` del teléfono | No |
| Deudas (nombre, tipo, saldo, tasa, mínimo, día, póliza), pagos, ahorro, gastos del año, aguinaldo | `localStorage` del teléfono | No |
| Archivo de respaldo (`.json`), pagos (`.csv`), recordatorios (`.ics`) | Archivo que baja la persona. Texto legible, sin cifrar | Solo si la persona lo manda |
| La encuesta (`encuesta.html`) | Abre WhatsApp con las respuestas escritas; la persona las manda | **Sí:** nombre, número de WhatsApp y respuestas |
| «Contanos» | **No está en v7.60.2.** Está planeado en el spec (U4): abrirá WhatsApp igual que la encuesta | Sí, cuando exista |
| Capturas de pantalla que la persona mande | WhatsApp | **Sí, y pueden mostrar salario, deudas y horas** |
| Datos técnicos de la conexión (IP, navegador, hora) | Registros de Netlify (EE. UU.) | No los mira, pero existen |
| Respaldo automático cifrado | Netlify Blobs, cerrado con una llave que solo tienen los teléfonos | No puede abrirlo |

- El código no tiene analítica, anuncios, fuentes externas ni llamadas a terceros. La única dirección externa en `index.html` es `http://www.w3.org/2000/svg` (no es una conexión).
- **Ojo:** el plan de la beta esconde el respaldo automático (spec U1, interruptor `SW_RESPALDO`). En v7.60.2 ese interruptor todavía no existe, el texto «Tu respaldo» está en el código y `https://beta-prueba--nacatamal.netlify.app/api/sync/x` responde con `x-hc-boveda: boveda-prueba` (medido hoy). No comprobé si la fila se ve en pantalla.

## 2. Lo que dice la ley, artículo por artículo

### ¿Aplica la ley a la beta?
- **Art. 2 (ley):** «El régimen de protección [...] no será de aplicación a las bases de datos mantenidas por personas físicas o jurídicas con fines exclusivamente internos, personales o domésticos, siempre y cuando estas no sean vendidas o de cualquier otra manera comercializadas.»
- **Art. 2.c (reglamento):** base «personal o doméstica» = «cualquier archivo, fichero, registro u otro conjunto estructurado de datos personales **restringidos o de acceso irrestricto**, mantenidos por personas físicas, siempre y cuando las bases de datos o su contenido no sea comercializado, distribuido o difundido». La definición no menciona los datos sensibles. Eso puede debilitar la excepción si las finanzas cuentan como dato sensible.
- **Art. 3.h (ley):** «Responsable de la base de datos» es quien decide la finalidad, qué datos se registran y cómo se tratan.

**Mi lectura:** las finanzas de cada persona viven en su teléfono y no le llegan a Wilmer. Es razonable sostener que Wilmer no es responsable de esa «base»: la persona guarda sus propios datos para sí misma. Lo que **sí** recibe Wilmer (nombre, número y comentarios por WhatsApp, capturas que le manden) sí es recolección. No está claro si un proyecto con fines de negocio cuenta como base «personal o doméstica». Por eso recomiendo cumplir con lo básico aunque la excepción aplique: cuesta poco.

### Dato sensible: el punto más delicado
- **Art. 3.e (ley):** «Datos sensibles: información relativa al fuero íntimo de la persona, como por ejemplo los que revelen origen racial, opiniones políticas, convicciones religiosas o espirituales, **condición socioeconómica**, información biomédica o genética, vida y orientación sexual, entre otros.»
- **Art. 9.1 (ley):** «Ninguna persona estará obligada a suministrar datos sensibles. Se prohíbe el tratamiento de datos [...] que revelen el origen racial o étnico, opiniones políticas, convicciones religiosas, espirituales o filosóficas, así como los relativos a la salud, la vida y la orientación sexual, entre otros.» La lista del art. 9 no repite «condición socioeconómica», pero termina en «entre otros».
- **Art. 31.a (ley):** falta **gravísima**: «Recolectar, almacenar, transmitir o de cualquier otra forma emplear, por parte de personas físicas o jurídicas privadas, datos sensibles».
- **Art. 28.c:** multa de 15 a 30 salarios base del auxiliar judicial I, y suspensión del fichero de 1 a 6 meses.

**Lo más importante de este archivo:** las excepciones del art. 9.1 son cuatro: (a) interés vital de alguien que no puede consentir, (b) fundaciones o asociaciones con sus miembros, (c) datos que la persona hizo públicos o defensa en juicio, (d) fines médicos. **El consentimiento de la persona no está en la lista.** En Europa sí lo está (GDPR art. 9.2.a). La primera frase del 9.1 («Ninguna persona estará obligada a suministrar datos sensibles») sugiere que darlos por voluntad propia sí vale, pero el texto no lo dice. Esta lectura la señaló la segunda opinión (Fable) y la comprobé en el texto oficial.

**Mi lectura:** salario, deudas y pagos pueden leerse como «condición socioeconómica». La app no se los manda a Wilmer. **Pero una captura de pantalla sí puede mostrarlos**, y eso pasa ya en la beta. Medida simple: pedir en el mensaje de invitación que las capturas se hagan con los datos de ejemplo o con los montos tapados, y borrar las que lleguen con montos reales al terminar la beta. El riesgo crece si algún día un servidor guarda finanzas que Wilmer pueda leer (PRO ligado a la persona, lectura de correos del banco). El respaldo cifrado de punta a punta está pensado justo para eso, pero si guardar un paquete cerrado cuenta como «almacenar» lo decide el abogado. **Es la pregunta número 1.**

### Informar y pedir consentimiento (para lo que sí recibe Wilmer)
- **Art. 5.1:** antes de pedir datos hay que informar «de modo expreso, preciso e inequívoco»: (a) que existe la base, (b) para qué, (c) quién la ve, (d) si responder es obligatorio, (e) qué se hace con los datos, (f) qué pasa si no los da, (g) sus derechos, (h) **identidad y dirección del responsable**.
- **Art. 5.2:** consentimiento expreso, por escrito, en documento físico o electrónico; se puede revocar.
- **Reglamento art. 4:** libre, específico, informado, inequívoco e individualizado.
- **Reglamento art. 6:** la carga de la prueba del consentimiento es del responsable.

**Propuesta práctica:** antes de la beta, Wilmer manda a cada persona el aviso corto (ver [politica-privacidad-beta.md](politica-privacidad-beta.md), sección «Mensaje de invitación») y le pide que conteste «Acepto» por WhatsApp. Esa respuesta queda escrita, es individual y se puede mostrar.

### Derechos de la persona
- **Art. 7:** acceso, rectificación y supresión, gratis, en **5 días hábiles**.
- **Reglamento arts. 7 a 9:** revocar el consentimiento con un medio «expedito, sencillo y gratuito»; confirmar el cese en 3 días hábiles.

### Seguridad
- **Art. 10:** medidas técnicas y de organización para evitar pérdida o acceso indebido.
- **Reglamento arts. 38 y 39:** si hay una brecha, avisar al titular en 5 días hábiles, y también a la Agencia (PRODHAB), con la información mínima del art. 39.
- Para la beta: los mensajes de WhatsApp con comentarios son lo único que Wilmer guarda. Medida simple: un chat o etiqueta solo para la beta, borrar al terminar, no reenviar capturas.

### Transferencia y proveedores
- **Art. 14:** transferir datos exige autorización expresa.
- **Art. 31.f:** falta gravísima: transferir a bases de terceros países sin consentimiento.
- **Reglamento art. 40:** «No se considera trasferencia el traslado de datos personales del responsable de una base de datos a un encargado, proveedor de servicios o intermediario tecnológico».
- **Reglamento art. 29:** quien contrata al proveedor sigue siendo responsable y debe verificar que cumpla medidas mínimas de seguridad.

**Mi lectura:** Netlify (EE. UU.) y WhatsApp (Meta) son proveedores, no receptores de una transferencia. Igual se nombran en la política.

### Inscripción en la PRODHAB
- **Art. 21:** se inscribe toda base «administrada con fines de distribución, difusión o comercialización». Canon de US$200 al año (art. 33).
- **Reglamento art. 2.e:** «Comercializar: vender, transar, intercambiar [...] con fines de lucro a favor de un tercero [...] datos personales».
- **Reglamento art. 44, último párrafo:** «No serán sujetas de inscripción ante la Agencia, las bases de datos personales, internas o domésticas.»

**Mi lectura:** en la beta no hay que inscribir nada. Cobrar el PRO no es «comercializar» datos, porque no se venden datos. Confirmar con el abogado.

## 3. Lo que pide la ley para la beta, en una lista

1. Una política de privacidad corta, con quién es el responsable y cómo contactarlo (art. 5.1.h). Borrador listo.
2. El «Acepto» por WhatsApp de cada persona antes de que empiece (art. 5.2; reglamento art. 6), con el pedido de mandar capturas sin montos reales.
2b. Que la encuesta muestre el aviso del art. 5.1 o enlace la política: el último párrafo del art. 5.1 lo pide para todo «cuestionario». Hoy solo dice «No se guarda nada en ningún servidor». Es cambio de App.
3. Un medio para pedir acceso, corrección o borrado, y responder en 5 días hábiles (art. 7). El mismo WhatsApp alcanza.
4. Guardar los comentarios con cuidado y borrarlos al terminar (art. 10).
5. No inscribir nada en la PRODHAB (art. 21; reglamento art. 44).
6. Que la versión que reciben las personas tenga el respaldo automático escondido **y que el servidor de la beta no acepte paquetes**, o que la política lo explique. Esconder el botón no alcanza: el spec U1 ya pide apagar el motor, y en v7.60.2 el servidor responde.

## 4. Cambios en camino

El proyecto de ley 23.097 reemplazaría la 8968 por una ley más estricta, al estilo europeo. Según la prensa, en octubre 2024 volvió a primer debate y en abril 2025 la Corte Plena lo revisó. No encontré que se haya aprobado. **No verificado en el sitio de la Asamblea.** Si se aprueba antes de la app nativa, todo esto se revisa.

## Fuentes

- SCIJ, Ley 8968, texto completo vigente: https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=70975 (redirige a sinalevi.go.cr). Fuente primaria oficial.
- SCIJ, Decreto 37554-JP, texto completo vigente: https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=74352&param2=115361&param3=2. Fuente primaria oficial.
- Proyecto 23.097: dictámenes en https://proyectos.conare.ac.cr/asamblea/23097%20DICTAMEN%20AFIRMATIVO%20MAYORIA.pdf ; noticias en crhoy.com, observador.cr y dplnews.com. Prensa y documentos de comisión, no el expediente oficial; sirven para saber que sigue en trámite, no para su texto final.
