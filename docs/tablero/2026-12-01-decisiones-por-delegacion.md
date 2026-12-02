# Decisiones de la directora por delegación de Wil (desde 1 dic 16:34:05Z)

Wil, 1 dic 16:34:05Z (10:34 a. m. CR): «Voy a dormir, toma decisiones por mi tienes el permiso». Vale hasta que Wil vuelva a escribir.

Lectura de la directora (16:35Z, ya dicha a Wil): decide lo que frena a un hilo (formas de arreglo, choques entre reglas, orden), con sus votos y su criterio de «la mate cierra». **No cubre:** subir a beta-prueba o main, mandar algo a «después de la beta», reabrir un voto, borrar lo que no tiene copia, ni gastar la API. Texto nuevo: uno provisional, marcado «por confirmar con Wil».

Cada fila dice «decisión de la directora por delegación de Wil (1 dic 16:34:05Z)», nunca «voto de Wil». Wil ve esta lista al volver.

## Decisiones
(ninguna todavía, 17:46Z)

## Lo que la directora no decidió por delegación y dejó a Wil
- K274 (17:01Z): «¿Borro las tandas 1, 2, 3 y 5 del piloto?». Borrar sin copia no lo cubre la delegación.
- K280, K281 y K282 (tarjeta de 17:47Z): toca la tabla de U2 (6 oct) y 8e.1 B (15 oct).

## Segunda delegación (1 dic 22:36:03Z a 2 dic 00:50:08Z)

Wil, 1 dic 22:36:03Z (4:36 p. m. CR): «Ahorita voy a salir, entonces toma las decisiones por mí, tomando en cuenta lo que yo te digo. Quiero que la matemática siempre quede impecable y si se atrasa, tiene que atrasarse. [...] buscar un equilibrio entre que tengamos algo bien hecho a que futuras y grandes mejoras puedan ir entrando pronto, pero no tienen que entrar ya». Vale hasta que Wil vuelva a escribir.

Criterio: la matemática impecable aunque atrase; lo demás, equilibrio; las mejoras grandes pueden entrar después. Cada fila: decisión, razón y cómo se deshace. No es voto de Wil.

### Decisiones
1. **1 dic 22:38Z, K292 (texto de la fila del historial de K287).** Provisional: «Intereses de {month} que el pago no cubrió» / «{Month} interest your payment didn't cover»; con póliza: «Intereses y póliza de {month} que el pago no cubrió» / «{Month} interest and insurance your payment didn't cover». Candidatas que no eligió: «Intereses que faltaron en {month}» y «Subió: intereses de {month} sin cubrir». Razón: dice la causa con palabras que la app ya usa. Se deshace: cambiando dos claves de texto. Por confirmar con Wil.
2. **1 dic 22:42Z, K287 (referencia independiente).** La escribe el hilo «Escribir la referencia de las horas», solo desde el spec 6v8.129 en lni42k 5d303471, sin ver el código. Razón: es la regla de matemática nueva del 13 oct y ese hilo ya hizo la de las horas. Se deshace: se le pasa la referencia a otro hilo antes de que la entregue. Después, revisión xhigh de la Revisión de matemática.
3. **1 dic 22:44Z, K287 (convenciones del punto 8 del spec 6v8.129, lni42k ace78de2).** Aceptadas: (a) solo se cierran los meses desde el primer mes en que la app se abre con la regla, no hacia atrás; (b) «Faltan de anotar» no se cierra; (c) las notas viajan con las deudas; (d) un pago de un mes cerrado que se agrega o se deshace rehace la cuenta por diferencia; (e) la fila lleva el monto con «+» y sin horas. Razón: salen de reglas que ya existen y no cambian lo que Wil votó. Se deshace: cambiando el spec antes de la revisión xhigh. La referencia independiente usa ace78de2.
4. **1 dic 22:55Z, K294 (K287 H2).** El Constructor (22:53Z): fue descuido suyo; ninguna regla votada cubre la fila sin pagar el día 1. Decisión: el día 1 se suma el interés y la póliza que faltaron a toda deuda con al menos un pago normal en el mes, con la fila pagada o no; «No, me falta pagar» da ₡359,129.72, igual que «Sí». Razón: es lo que cobra el banco y Wil pidió cubrir todos los escenarios. Se deshace: con una condición en el spec y el código, antes de la xhigh. Por confirmar con Wil.
5. **1 dic 22:55Z, K287 (hallazgos de la referencia).** H7: al agregar o deshacer un pago de un mes cerrado se rehace ese mes y los cerrados después, en orden. H3, H5, H6 y H8: aclaraciones del spec. H1: de la referencia. H4: fila aparte (K295; viene de F1; no frena K287). Se deshace: cambiando el spec antes de la xhigh.

### Para Wil al volver (no decidido por delegación)
- K296: ¿una deuda sin ningún pago anotado en el mes suma el interés el día 1? Hoy no suma; la app no distingue «no pagó» de «no anotó». No está mandada a «después de la beta».

**Corrección, 1 dic 22:55Z:** las decisiones 4 y 5 no valen por delegación. El sistema bloqueó al Constructor el cambio del spec porque lo pidió la directora y no Wil. Quedan como propuestas de la directora; las destraba Wil escribiendo la aprobación en el hilo del Constructor (la directora se lo pidió en el chat a las 22:56Z). Regla: un cambio de spec de matemática no se hace por delegación; necesita las palabras de Wil en el hilo.

**Terminada: 2 dic 00:50:08Z** (6:50 p. m. del 1 dic CR), cuando Wil votó la tarjeta de K296. Lectura de la directora: Wil no lo dijo con palabras. Desde ahí la directora no decide por él.


## Después de la delegación

- 2 dic 03:42:14Z: Wil aprobó por escrito H2 y H7 (decisiones 4 y 5) en el hilo del Constructor (cmsg_0133ZathTTJuAGqCPyYETvPGMjYT2tE4QBrQWcJXipwYnt). Ya son voto.
- 2 dic 03:42:35Z: Wil votó «1. Dejarlo así» al texto de la decisión 1 (K292, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGCg7ibkGifMHqcMSLX9Z3mK). Ya es voto. La variante con póliza no estaba en la tarjeta.
- 2 dic 03:45:32Z: Wil votó «1. Sí, los dos» al inglés y a la variante con póliza de K292 (tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG3yVxqWAY5p9urWLnwauj2P). La decisión 1 queda entera con voto. La decisión 3 (las cinco reglas chicas) sigue sin respuesta de Wil; las puede cambiar antes de la xhigh.
- 2 dic 05:39Z: decisión de orden de la directora (no es voto de Wil, no es delegación) para los tres puntos de K310 (H3) que el voto de 05:35:50Z no nombra, con el criterio «el voto cambia solo el mismo día; lo demás queda como hoy»: (a') la hora solo desempata cuando el saldo se escribió el mismo día que la fecha del último pago; (b) datos sin hora siguen con la regla del día; (c) la nota de la suma sigue con el día. Spec en 6v8.129 punto 3 (56bcb3ab). Cómo se deshace: volver a la regla del día. Ojo: la corrección del 1 dic 22:55Z dice que un cambio de matemática no vale por delegación; (b) y (c) dejan la regla de hoy, y (a') acota el voto al mismo día.
- 2 dic 05:42Z, corrección: la directora retiró (a') como decisión de orden. (a') espera las palabras de Wil en el hilo del Constructor (pedidas a las 05:42Z); (b) y (c) dejan la regla de hoy.
- 2 dic 06:30:34Z: Wil aprobó (a') por escrito en el hilo del Constructor: «Apruebo para H3 de K287, spec 6v8.129 punto 3 en la rama claude/project-thread-lni42k: la hora solo desempata cuando el saldo se escribió el mismo día que la fecha del último pago. Si el saldo se escribió un día posterior a esa fecha, gana lo escrito, como hoy.» Ya es voto.

## Tercera delegación

- TERCERA DELEGACIÓN (Wil 2 dic 06:30:55Z, «Voy a dormir, toma el timón, adiós», cmsg_0133ZathTTJuAGqCPyYETvPGSyCefLGwb5SFsAYNTciFRz). Vale hasta que Wil vuelva a escribir. Lectura de la directora, dicha a Wil: decide el orden del trabajo, qué hilo revisa qué, y arreglos de error que una regla votada ya cubre (con cruce de Tablero). NO decide reglas de cálculo, textos nuevos, «después de la beta», ni subir a beta-prueba o main. Si un voto no nombra un caso, no se llena con lectura: lo mide Revisión y va a Wil en UNA tanda de tarjetas al volver.
- 2 dic 06:59Z (12:59 a. m. CR), decisión de orden de la directora por la tercera delegación: K287 (con K310) pasa a la Revisión de matemática en xhigh, con la referencia v3 bro5m1 c48d82c8 contra la app en bad67a81 (225 de 226). Cómo se deshace: se detiene ese hilo; no cambia código.
- 2 dic 07:02Z (1:02 a. m. CR), decisión de orden de la directora por la tercera delegación: K322 lo mide por pantalla Revisión 3 cuando termine la quinta vuelta de P194 (la Revisión de matemática dijo que no lo tenía asignado). Cómo se deshace: se le quita a Revisión 3; no cambia código.
- 2 dic 07:08Z (1:08 a. m. CR), decisión de orden de la directora por la tercera delegación: K332 (la receta de medianoche de P194, herramienta de subida, sin cálculo ni texto de la app) la hace el Constructor después de K329. Cómo se deshace: cambiar el orden.
- 2 dic 07:13Z (1:13 a. m. CR), decisión de orden de la directora por la tercera delegación: K334 (la tarjeta «última cuota este mes» de Hoy) la mide por pantalla Revisión 3, después de K322. Cómo se deshace: se le quita a Revisión 3.
- 2 dic 07:15Z (1:15 a. m. CR), decisión de orden de la directora por la tercera delegación (recomendación de Tablero): el Constructor hace K265 (destraba la corrida de cierre), después K240 Q4 y K304 al final. Cómo se deshace: cambiar el orden; no cambia código. Y K322 no pasa a K169 por lectura: Revisión 3 lo confirma por pantalla.
- 2 dic 08:06Z (2:06 a. m. CR), decisión de orden de la directora por la tercera delegación: K336 (P194, H1 y H4 de la séptima vuelta) la hace el Constructor después de K265 y antes de K240 Q4. Cómo se deshace: cambiar el orden.
- 2 dic 08:39Z (2:39 a. m. CR), decisión de orden de la directora por la tercera delegación, con la xhigh final de K287 (226 de 226): K287 pasa a la galería con K280, K281 y K282; K292, K310 y K329 quedan hechas y lo que se ve va en la galería con K287. Cómo se deshace: volver las filas a «abierto» en la sección 1; no cambia código.
- 2 dic 08:39Z (2:39 a. m. CR), decisión de orden de la directora por la tercera delegación (cruce de Tablero): 3 a (hueco de prueba) y 3 d (texto del spec «Detalles de construcción (no son votos)») van al Constructor sin tarjeta, en K338, por regla 8: no cambian cifras ni textos. Cómo se deshace: sacar K338 de la cola del Constructor.
- 2 dic 08:39Z (2:39 a. m. CR), decisión de orden de la directora por la tercera delegación (cruce de Tablero, ningún voto lo cubre a la letra): una sola tarjeta «el mes que nombra el paso 2 con todo en ₡0» en K331, con K277 (H-A) unida; K330 y K331 pasan a frenar, en la tanda de Wil. No decide la regla: la decide Wil. Cómo se deshace: separar K277 de K331 y volver K330 y K331 a «sin aclarar».
- 2 dic 09:09Z (3:09 a. m. CR), decisión de orden de la directora por la tercera delegación: K338 la hace el Constructor después de K265 y K240 Q4, antes de K304; K315 pasa a la Revisión de matemática. Cómo se deshace: cambiar el orden.
- 2 dic 09:21Z (3:21 a. m. CR), decisión de orden de la directora por la tercera delegación: K265 la revisa Revisión 3 después de K233 y K336, y mide las 18 de 50 pruebas que salen con código 1. Cómo se deshace: se le quita a Revisión 3.
- 2 dic 09:27Z (3:27 a. m. CR), decisión de orden de la directora por la tercera delegación: K339 (P194 octava, el caché puede salir viejo) la hace el Constructor después del hueco de K334 (en K233) y K338, antes de K304. Tablero la pone en «frenan» por la lista (regla 3: un caché viejo deja la app anterior). Cómo se deshace: cambiar el orden.
- 2 dic 09:54Z (3:54 a. m. CR), decisión de orden de la directora por la tercera delegación: K340 (v7109 punto 5) la hace el Constructor después de K338 y antes de K304; K264 pasa a la xhigh de la Revisión de matemática sobre el código de hoy. Cómo se deshace: cambiar el orden; se detiene ese hilo, no cambia código.
- 2 dic 09:54Z (3:54 a. m. CR): la directora no da lectura sobre la tasa con un plan que no termina (fila 31). Abre K341 con dueño Wil, como candidata a la lista «después de la beta» (regla 8), que entra solo con las palabras de Wil. No es decisión por delegación.
- 2 dic 10:27Z (4:27 a. m. CR), decisión de orden de la directora por la tercera delegación (propuesta de Tablero): el Constructor hace K346, K342, K345 y K344, en ese orden, antes de K304; K343 la mide Revisión 3 después de K339 y K240 Q4. Cómo se deshace: cambiar el orden.
- 2 dic 11:21Z (5:21 a. m. CR), decisión de la directora por la tercera delegación, con base en el cruce de Tablero (`docs/tablero/2026-12-02-k344-relleno-teclado-cruce.md`, fe99c1ff): K344 parte 2 va por la lectura (a): con el teclado abierto, el relleno de 6be.1 toma el fondo de la hoja oscura de la v8. Base: «Mira como se parte» (6 nov 04:05:05Z), «Se sigue partiendo» (7 nov 02:18:30Z) y «hojas oscuras» (12 nov 03:54:05Z). Límite: Wil no votó el color del relleno con esas palabras. La captura de Wil en el iPhone queda pendiente en P190. La directora se lo avisa a Wil en una línea al volver. Cómo se deshace: volver el relleno a `--card` (CSS, sin texto ni cifras).
- 2 dic 13:03Z (7:03 a. m. CR), CORRECCIÓN de la directora a su decisión de las 11:21Z (K344 parte 2, lectura (a) con el token de la hoja): con el revisor de Revisión 3 (high escrito; `revision/2026-12-02-k344/INFORME.md`), la lectura (a) con el token dejó la noche un poco peor (13 de 20 hojas; «Ya pagué» de ΔE2000 5,3 a 8,4); de día mejora. K344 vuelve al Constructor: el relleno calza con lo que se ve abajo de cada hoja, de noche no queda peor que antes, y la prueba mide el peor punto. Si hace falta elegir un color sin token votado, para y va a Wil (no se decide por delegación).
