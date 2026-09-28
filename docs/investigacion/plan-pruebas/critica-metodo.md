# Crítica del plan de pruebas · lente: método, ética y privacidad

2026-09-28 · sobre `plan-pruebas/borrador.md`

**Grave** = invalida una decisión de la sección 10 o expone datos de alguien. Cada punto trae el arreglo más chico que encontré.

## En una línea

El plan va bien encaminado: mide conducta, escribe los criterios antes, no guarda montos y saca las muestras del repo. Pero tiene fallas en tres partes. (1) La pantalla más importante, el paso 2, se mide de una forma que esconde el error que busca. (2) Un criterio se aparta del spec sin decirlo. (3) Tres frases de privacidad prometen más de lo que se cumple.

---

## Graves

### G1. El paso 2 se mide leyendo en voz alta y preguntando antes de escribir
**Qué pasa.** El bloque 3 pide «Leé esta pantalla en voz alta» y después «¿Qué tenés que escribir aquí?», las dos **antes** de que la persona escriba. Así la obliga a leer cada palabra y a pensar la respuesta. Justo el error que buscamos (escribir el total sin leer «además») sale de leer por encima. Tres consecuencias:
- El conteo de 10.1 («2 o más escriben el total») sale más bajo de lo real. Eso empuja a «se queda como está».
- «Tocó "Nada por ahora" antes de terminar de leer» (criterio de 3 o más) **no se puede observar**: ya le pediste que lea todo.
- El tiempo del paso 2 (umbral de 60 s) mide leer en voz alta, no usar la pantalla.

**Arreglo.** Quitá el paso 3 («Leé esta pantalla en voz alta»). Dejá solo pensar en voz alta, como en el resto de la sesión. Pasá la pregunta 4 («¿Qué tenés que escribir aquí?») a **después** de que toque «Siguiente», junto con la 6, la 7 y la 8. Así el número escrito es la conducta y las preguntas son la explicación.

### G2. El criterio del paso 2 dice que sigue al spec, pero lo afloja
**Qué pasa.** El spec 6e9 A dice: «Si **alguien** escribe el total, se cambia la pregunta». El plan dice «**2 o más** … (regla que ya pone el spec 6e9 A)» y agrega «1 escribe el total y el aviso lo atrapa → se queda». Es un cambio de regla presentado como si fuera la misma. El cambio de «dicen» a «hacen» (10.3) sí se declara. Este no. Rompe la regla 1: el spec va antes.

**Arreglo.** Una de dos, y escrita en el spec antes de la primera sesión:
- Seguir el spec: «1 o más escriben el total, un total menor o lo de una quincena **y siguen con ese número** → se cambia la pregunta. Si el aviso lo corrige, se anota; si pasa con 2 o más, se cambia.»
- O proponer el «2 o más» como cambio al spec, con la razón, igual que «dicen → hacen».

### G3. Tres frases de privacidad no son ciertas
**Qué pasa.**
- La sección 4 promete «**Nada tuyo va a internet** ni a un archivo público». No es cierto. WhatsApp va por internet, aunque vaya cifrado. La carpeta de iCloud Drive está en los servidores de Apple. Y «pegás las muestras en la sesión con Claude» las manda a los servidores de Anthropic.
- El mensaje para pedir mensajes del banco (sección 8) es lo único que lee quien no hace sesión. **No dice que se usan con una IA.** Solo lo dice la sección 4, que esa gente nunca ve.
- «Si te arrepentís, decime y lo borro» no se puede cumplir una vez que la muestra se pegó en Claude: vos no podés borrar esa conversación de sus servidores.

**Arreglo.** Cambiar tres frases.
- Sección 4: «Nada tuyo va a internet» → «Lo que me mandés pasa por WhatsApp y lo guardo en una carpeta privada de mi iCloud. Ya tapado, lo uso con Claude, una inteligencia artificial que corre en internet. Nada va a un archivo público.»
- Sección 8, al final del mensaje, agregar: «Ya tapados, se los paso a Claude, una inteligencia artificial, para escribir el código. Si te arrepentís antes de eso, lo borro. Después, lo que ya pasé no lo puedo borrar de allá.»
- Y avisar en qué momento se pasan (por ejemplo: «cuando junte los 15, no antes»).

### G4. Vos ves los números de la persona, y la frase de consentimiento no lo dice
**Qué pasa.** Estás en la sala (o viendo la pantalla compartida) mientras la persona anota su salario y sus deudas. La frase de consentimiento dice «no anoto tus montos», pero no dice «**los voy a ver**». La guía que ya existe (`app/guia.html`) promete «nadie más los ve». Son conocidos de conocidos, en un círculo chico. Hay dos pasos más que muestran datos sin necesidad:
- Llamada de cierre, pregunta 5: «¿Me mostrás el historial de pagos? Solo miro las fechas». El historial muestra montos y nombres de deudas.
- Criterio 10.3: «en la siguiente ronda se revisa **con el respaldo**». El respaldo trae todo: deudas, salario, historial. Mandarlo rompe «tus datos se quedan en tu teléfono».

**Arreglo.**
- Frase de consentimiento: agregar «Voy a ver tu pantalla, con los números que escribás. Si preferís, poné números inventados o redondos: para la prueba da igual.» Y en el bloque 2, que sea la opción que se ofrece primero.
- Cierre, pregunta 5: que la persona mire y conteste: «¿Tenés algún pago anotado entre el {3 días antes} y el {3 días después} de tu día de pago?». Vos no mirás la pantalla.
- 10.3: «se revisa con el respaldo o en persona» → «la persona lee el número en su pantalla y te lo dice». Nunca pedir el respaldo.

### G5. Las instrucciones para tapar los mensajes del banco dejan pasar datos
**Qué pasa.**
- **El detalle o motivo del SINPE** no aparece en ninguna regla. Lo escribe quien manda la plata, y a veces trae nombres o cosas delicadas («alquiler», «medicina de mamá», «préstamo Juan»). Es un dato de un tercero que no dio permiso. Tampoco está en tu lista de revisión.
- **Direcciones de correo** (en los avisos por correo): no tienen regla.
- **El monto real se deja por defecto** («dejalo, o cambialo»). Junto con la fecha, la hora y el banco, un SINPE recibido a fin de mes te dice el salario de alguien que conocés.

**Arreglo.** En el mensaje de la sección 8 y en la lista «Qué revisás vos»:
- «El detalle o motivo que escribió la otra persona → escribí **DETALLE**.»
- «Correos → **correo@correo.com**.»
- Monto: «Cambialo siempre por otro con la misma forma» (en vez de «dejalo, o…»). La forma es lo único que la lectura necesita.
- Revisión: agregar «no queda detalle ni correo».

### G6. El mensaje de reclutamiento le pide a otros que te digan quién tiene deudas
**Qué pasa.** «¿Me pasás el contacto de 2 o 3 personas que tengan tarjetas o préstamos…?». Quien te presenta te da el número de alguien **y** te cuenta que esa persona tiene deudas, sin que esa persona lo sepa ni lo haya aceptado.

**Arreglo.** Invertir quién da el primer paso: «¿Le podés reenviar este mensaje a 2 o 3 personas que creás que les puede servir? Si les interesa, que me escriban.» Mandale a quien presenta un texto listo para reenviar (el mismo del filtro, sin su nombre). Así cada persona decide si te escribe, y quien presenta no te cuenta nada de nadie.

### G7. «Por semana» se decide con ejemplos imaginados y con números que quizás no son reales
**Qué pasa.**
- 10.2 quita «Por semana» si 2 o más dan «un ejemplo concreto de gastar más… **en la sesión** o en la prueba». En la sesión nadie ha usado el número todavía. Lo que sale ahí es la respuesta a una pregunta imaginada («Imaginá que es sábado…», «¿A vos qué creés que te pasaría?»). Eso es opinión, no un hecho, y aun así puede quitar una función.
- Las filas de la prueba de dos semanas («nadie miró "Por semana"» → se quita) dan por hecho que en la app están los números reales de la persona. Pero en la sesión la dejaste poner «unos parecidos» (y G4 recomienda ofrecer inventados). Con números inventados, nadie va a mirar «Por semana» en su casa, y la función cae por la razón equivocada.

**Arreglo.**
- 10.2: quitar «en la sesión o». Solo cuentan los episodios reales de las dos semanas (pregunta 3 del cierre). Lo que se diga en la sesión va a la fila 4.5, como opinión.
- Bloque 9: agregar «Si querés, en tu casa cambiá los números por los tuyos. Yo no los veo.» En el cierre: «¿Los números de la app son los tuyos, más o menos?» (sí / no). En 10.2, las filas de la prueba solo cuentan a quien contestó que sí.

### G8. El tiempo de «anotar un gasto» mide otra tarea
**Qué pasa.** El bloque 7 pide anotar en Notas «como lo harías **para acordarte**». Eso invita a escribir el lugar, la fecha o una frase. La meta de la fase 3 es otra: un solo campo de monto. 10.4 usa esa mediana para decidir si «Pegar» pasa a ser el camino principal (más de 20 s). Una nota de texto libre puede pasar de 20 s aunque el campo de monto tarde 5 s, y la decisión sale al revés.

**Arreglo (el más chico).** Cambiar la instrucción: «Cuando te diga "ya", abrí Notas desde la pantalla de inicio y escribí solo el número 3500. Decí "listo".» Anotá aparte si quiso agregar el lugar: eso también es un dato. Si aprobás la página de prueba de 1 hora, usá esa y esto queda de respaldo.

---

## No graves (conviene arreglar)

### N1. La tabla para 6 a 8 personas redondea al revés de lo que dice
Dice «redondeando a favor de cambiar», pero redondea hacia arriba: 2 de 5 con 6 personas da 3 (2,4 → 3), y 3 de 5 con 7 personas da 5 (4,2 → 5). Así, cuando el criterio es para cambiar algo, cuesta **más** cambiarlo. Además, «Si un resultado queda justo en el borde, se decide con las palabras exactas» abre la puerta a acomodar el resultado después, que es justo lo que el plan quiere evitar.
**Arreglo.** Para los criterios de problema («2 o más confunden…»), contar personas y no proporción: 2 personas es un problema, sean 5 u 8. Para los de «se queda» («3 o más explican bien»), redondear hacia arriba. En el borde, la regla escrita desde antes: «se cambia el texto y se prueba con 2 personas más».

### N2. La prueba de la fase 2 infla las respuestas por cómo se arma
El plan ya dice que contestarte a vos por WhatsApp es más fácil que abrir la app. Hay dos cosas más que empujan hacia arriba y no se mencionan. (a) Pedir la predicción («¿cuántas veces creés que lo contestarías?») hace que la gente cumpla más: se sabe que preguntar a alguien si va a hacer algo sube la probabilidad de que lo haga. (b) Elegir juntos el día y crear juntos el evento es un compromiso con vos que la app no va a tener. Las dos empujan hacia «se construye».
**Arreglo.** Quitar la predicción de la sesión: solo sirve para comparar «dijo o hizo», no decide nada. Que la persona cree sola el evento con un texto que le mandás (como hará la app con su archivo de calendario), y vos solo confirmás que quedó.

### N3. Se piden montos que ningún criterio usa
En el WhatsApp del día 0: «Si te pasaste y querés, agregá como cuánto (por ejemplo, "Me pasé, como 10 mil")». Nada en la sección 10 usa ese monto, y deja en tu chat cuánto gastó de más alguien que conocés.
**Arreglo.** Quitar esa línea y la columna «¿Monto?» de la hoja.

### N4. La barra del salario se «acierta» mirándola
En el paso 3 del bloque 6 volvés a mostrar la barra y preguntás «¿Cuánto te queda?» con la barra a la vista: casi todos van a acertar. El criterio de 10.6 («3 o más aciertan… después de verla») queda casi seguro a favor.
**Arreglo.** Las preguntas «¿Cuánto te queda?» y «¿En qué se va más plata?» van **justo después de tapar la barra** (paso 2). El criterio cuenta esas respuestas. «¿Qué te dice esto?», con la barra a la vista, queda como nota.

### N5. La encuesta: no es anónima, dice la respuesta y puede perder las preguntas nuevas
- Se manda por WhatsApp a tu número, así que sabés quién contestó qué (préstamo por planilla, banco). Está bien si se dice. Hoy dice «las respuestas se mandan solas», y no es así: se abre WhatsApp y la persona manda. Proponé: «Las respuestas me llegan por WhatsApp, con tu nombre. Si preferís que no, tocá "Copiar" y mandalas desde otro lado, o no contestés esas.»
- La 7 y la 8 muestran la respuesta correcta entre las opciones («La que cobra más intereses», «Lo del mes para lo que no es básico»). Eso mide si la reconocen, no si la entienden, y va a salir mejor de lo real. En la nota de lectura, agregalas a las que pesan menos.
- La 12 es la pregunta de «¿usarías…?» que el plan quiere evitar. La decisión ya sale de la prueba de dos semanas: quitala.
- Técnica (para el código): `collect()` en `app/encuesta.html` solo manda las claves que están en `LABELS`. Si una pregunta nueva no entra ahí, **se pierde sin avisar**. Agregalo a la lista del código y probalo mandando la encuesta completa a tu número.

### N6. Dos semanas con números reales en una beta que tiene un error de datos conocido
El LEEME (A1, fila 3) dice que «Ya pagué» con intereses en 0 hace bajar la deuda más de lo real. Si alguien usa la app en serio esas dos semanas, puede ver un saldo que no es.
**Arreglo.** Una frase en el WhatsApp del día 0: «Es una prueba: si un número no te cuadra con el banco, creele al banco y contámelo.» O arreglar A1-3 antes del día 0.

### N7. Las sesiones sin vos en la sala
Otra persona (tu pareja, un amigo) ve la pantalla y sabe quién participó. Tiene que decir la misma frase de consentimiento, seguir las mismas reglas (código, nada de montos) y la persona tiene que saber quién va a estar. Además, 1 o 2 sesiones contra 4 a 6 no alcanzan para concluir que «con vos se cuidan de criticar». Sirven como pista.

### N8. Dónde quedan las cosas, además de las muestras
- Las notas de voz del iPhone se copian a iCloud si está activado. Borralas también de «Eliminadas recientemente». No pasés el audio ni su transcripción a la IA.
- Al terminar, borrá también los chats de la prueba de dos semanas y de la encuesta, no solo los de las muestras. Si WhatsApp respalda en iCloud, el respaldo guarda los chats aunque los borrés después. Activá el respaldo cifrado de WhatsApp antes de empezar.
- Si alguien manda un mensaje sin tapar, además de «Eliminar para todos», borralo de tu teléfono. El límite de «Eliminar para todos» es de un par de días, no de unas horas.

### N9. Las hojas no van al repo
El spec ya dice que este plan va a vivir en `docs/investigacion/PLAN-PRUEBAS-BETA.md`. La hoja de cada persona y el resumen P1–P8 tienen edad, zona, banco, cada cuánto le pagan, planilla y cuántas tarjetas. En un círculo chico, esa mezcla puede decir quién es quién, aunque no tenga nombre. Agregá a «Dónde se guardan»: «Al repo solo van los conteos (por ejemplo, "2 de 5") y las frases exactas, sin el perfil de nadie. Las hojas se quedan con vos y se borran con la lista de códigos.»

### N10. El bloque 1 contamina el paso 4
Después de discutir «la más cara» en la tarjetita, la fila 3.8 («confundió cara con grande» en el paso 4) ya no es independiente. Usá solo la 1.1 para el criterio de 10.6. La 3.8 queda como nota.

### N11. La búsqueda de facturas puede contar de menos, y la persona muestra su correo
Muchas llegan como «Comprobante electrónico» o «Tiquete electrónico», no como «factura electrónica». Pedí que busque las dos palabras («factura» y «comprobante») y que ponga el teléfono de espaldas a vos mientras busca.

---

## Lo que está bien y no hay que tocar
- «Hacen» en vez de «dicen» para la fase 2, declarado como cambio al spec.
- Criterios escritos antes, con lo que quita cada cosa, no solo lo que la deja.
- Nada de montos ni fotos en las notas; código P1, P2…; ninguna muestra real en el repo, ni tapada.
- Las preguntas de conducta («mostrame qué harías», «¿qué escribiste?», «contame la última vez») y las frases prohibidas.
- La rotación de los dibujos y la tarjetita que separa «cara» de «grande».
- Decir de frente que 5 a 8 personas no son una encuesta.

---

## Cómo llegué aquí
- **Qué supuse.** Que la sección 10 va al spec tal cual (por eso pesa tanto que un criterio se aparte del spec sin decirlo). Que las sesiones son con conocidos de conocidos, en un círculo chico donde un perfil sin nombre se puede reconocer. Que «pegar en la sesión con Claude» es Claude Code en la web, que guarda la conversación en la nube.
- **Qué pesé más.** Si cada medida puede cambiar la decisión que dice tomar (G1, G7, G8) y si cada promesa de privacidad es literalmente cierta (G3, G4). Una promesa que no se cumple le quita valor a «tus datos se quedan en tu teléfono», que es la promesa del producto.
- **Qué leí.** El borrador completo; la sección 6e9 del spec; el LEEME; los veredictos 1 (captura), 2 (métodos) y 5 (paso 2); las dos críticas; `app/encuesta.html` y `app/guia.html`; y el git log (la fase 1 de «Tu plata» ya está en un commit de v7.34, aunque `sw.js` todavía dice v7.33). No consulté fuentes externas.
- **Dónde tengo dudas.** Que preguntar la predicción suba la conducta y que el compromiso con otra persona también la suba son efectos conocidos en la literatura, pero no volví a buscar las fuentes ni sé cuánto pesan con 5 personas. El límite de «Eliminar para todos» en WhatsApp lo cité de memoria (un par de días). No verifiqué si Live Text funciona dentro del visor de fotos de WhatsApp: si no funciona, el bloque 7 cuenta como «no supo» a gente que sí sabría desde Fotos. Probalo en tu iPhone antes (30 segundos).
- **Sesgos posibles.** Como crítico tiendo a marcar grave de más. G6 y G8 son los más discutibles: G6 porque tener tarjeta es común, y G8 porque el plan ya dice que Notas no es Homecoming. Los dejé graves porque el arreglo es de una línea y el daño, si pasa, es real.
