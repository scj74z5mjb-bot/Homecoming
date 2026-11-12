# M3 · Mapa del primer uso (v7.50)

Medido el 2026-09-30 con reloj fijo, a 320×568, tema claro, español. Clics reales con Playwright (Chromium, no iPhone). Recorrí dos veces desde abrir la app hasta guardar el primer pago con «Ya pagué»:

- **A:** salario de ₡600 000 y una tarjeta de ₡450 000 (tasa 34 %, mínimo ₡30 000). Teléfono en español.
- **B, como la tester:** sin salario, renta de ₡250 000, préstamo informal de ₡80 000 («Préstamo de doña Marta», cuota ₡20 000, tasa «No la sé»), mayor de 60. Teléfono en inglés (`en-US`).

Camino que medí: bienvenida → nombre → 3 preguntas → tus horas → recorrido de Hoy → Hoy → «Armá tu plan» (desde «Tus próximos pasos») → consejos de Deudas → Hoy → «Ya pagué» → «Confirmar pago». Además medí el camino corto: tocar «Ya pagué» apenas termina el recorrido, sin armar el plan.

Archivos al lado: `secuencia.json` (la secuencia pedida: paso, pantalla, palabras, decisión, términos, botón visible), `secuencia-completa.json` (más datos por paso, con todos los botones y su posición), `experimentos.json`, `totales.json`, `fin-recorrido.json`, `capturas/` (106 capturas numeradas), `recorrido.py` y `fin_recorrido.py` (los scripts). Consola: 0 errores.

**Cómo conté.** *Palabras*: todo el texto visible de la pantalla (o de la hoja, o de la tarjeta del recorrido), con botones incluidos. «1.ª vista» = las que se ven sin desplazar. *Decisiones*: cada campo que hay que llenar o cada elección entre dos o más caminos. *Términos*: palabras de finanzas que hay que entender para decidir (lista fija en el script, buscada en el texto). *Botón visible*: el que hace falta para seguir, completo dentro de la pantalla, sin tapar por el encabezado ni las pestañas.

## Lo principal, en números

| | Persona A | Persona B (tester) |
|---|---|---|
| Pantallas hasta el primer pago (camino con «Armá tu plan») | 21 | 22 |
| Palabras en esas pantallas | **1252** | **1313** |
| Palabras que se ven sin desplazar | 715 | 756 |
| Decisiones | **19** | **22** |
| Pantallas donde el botón para seguir **no** se ve sin desplazar | **10 de 20** | **11 de 21** |
| Términos distintos | 18 | 19 |
| Palabras en letra de menos de 14 px | 399 (32 %) | 408 (31 %) |
| Camino corto (sin «Armá tu plan»): pantallas / palabras / decisiones | 12 / 588 / 9 | 13 / 651 / 11 |

Los 19 términos de B: mínimo, plan, tasa de interés, intereses, saldo, cuota, póliza o cargos, salario neto o cargas sociales, quincena, ahorro de emergencia o imprevistos, gastos básicos, horas (de vida, de trabajo, a casa), bola de nieve, avalancha, «la más cara / la más pequeña», estado de cuenta, máximo legal, día de pago o «vence», comprobante. A no ve «póliza» ni «máximo legal».

Nota: en B, el paso 1 de «Armá tu plan» ya lleno sube de 111 a **154 palabras** (salen la nota de «No la sé» y el campo de pólizas del préstamo). En los totales dejé 111; con 154, B suma 1356.

## Lo que pidió medir, punto por punto

### 1. La bienvenida en inglés (lo que le pasó a la tester)

- Con el teléfono en `en-US`, la app arranca en inglés: `S.lang = /^en/i.test(navigator.language) ? 'en' : 'es'`. Reproducido (captura `B-01`).
- El cambio a español es un par de botones «Español | English» **al final** de la bienvenida: empieza en **y = 776 px** en una página de 1019 px. A 320×568 hay que desplazar **1,4 pantallas** para verlo. **No se ve sin desplazar en ningún tamaño que medí:** a 375×667 queda en y = 775; a 390×844, en y = 778, o sea debajo del borde (844) (capturas `R-bienvenida-ingles-*`).
- El botón «Español» mide 136×43 px, letra de 15 px, gris (#53596A) y sin negrita. «English», el elegido, va en azul y negrita. No tiene título ni ícono de idioma. En toda esa pantalla, «Español» es la **única palabra en español**.
- Antes de llegar al cambio, la persona tiene que pasar por 57 palabras en inglés y por tres botones en inglés («Begin», «Explore with sample data», «I already use Homecoming on another phone»).
- En español, «Empezar» tampoco se ve sin desplazar a 320×568: queda en y = 525, alto 50, y termina en 575 (`A-01`).

### 2. El recorrido de Hoy: «Saltar», «Siguiente» y la pestaña Hoy

- **Dónde están.** La tarjeta del recorrido va **arriba**: empieza en y = 8 px y tapa el logo y el saludo. A 320 px, «Saltar» y «Siguiente» van uno encima del otro, a todo lo ancho (246 × 52 y 246 × 50 px, letra de 16 px), en y = 188 y 251 (paso 1). A 375 y 390 px van lado a lado, de 52 px de alto, en y = 188. **En Chromium los dos botones se ven y se pueden tocar en los 4 pasos, a 320, 375 y 390** (capturas `B-08` a `B-11`, `G-*-recorrido-*`).
- **Lo que se ilumina queda abajo, lejos de los botones.** En el paso 1 a 320×568, la ventana iluminada (la tarjeta de horas) queda entre y = 407 y 490 y **las pestañas cortan el número «55 h» por la mitad** (`B-08`). A 390×844, debajo de la ventana se leen, atenuados, «Tus próximos pasos», «0 de 4 listos» y «01 Armá tu plan…» (`G-390x844-recorrido-1`). Eso calza con lo que contó Wilmer: leyó el primer paso y después se puso a leer lo de abajo. La medición no dice *por qué* no vio los botones: son grandes y están arriba. Mi lectura, sin probarla: la vista se va a lo iluminado, que está abajo, y los botones quedan en la otra punta.
- **Al tocar «Listo» no vuelve arriba.** Termina con la página desplazada **830 px** (320×568) o 792 px (390×844). Lo primero que ve es «Tus próximos pasos» y «Hasta que te paguen», no el saludo ni «Ya pagué» (`X4-*-al-tocar-listo`).
- **Tocar la pestaña Hoy en medio del recorrido** (probado en el paso 1): la pestaña recibe el toque (la capa oscura no lo bloquea). El recorrido **se cierra sin aviso**, queda como visto (`S.toured = true`), la página sube arriba (de 140 px a 0) y **no vuelve al recargar**. A la persona le parece que «volvió a la misma pantalla», como contó Wilmer (`X1-antes…`, `X1-despues…`). Para verlo otra vez está el enlace «¿Cómo funciona esta pantalla?»: 15 px de letra, 23 px de alto, en y = 178. Efecto de lado: se activan los consejos de las otras 3 pestañas.
- Palabras del recorrido de Hoy: 27 + 23 + 24 + 26 = **100** en 4 tarjetas. El conteo «1 de 4» va en 12 px.

### 3. ¿Se nota que la pantalla sigue hacia abajo?

- Hoy mide **4,29 pantallas** a 320×568 (2104 px, con 490 px útiles entre el encabezado y las pestañas). Sin desplazar se ven **31 de 172 palabras** (18 %).
- La única señal es lo que queda cortado en el borde de abajo. A 320: la tarjeta «Lo que sigue», cortada a la mitad del botón «Me cayó plata extra» (`B-12`). A 375: «Tu deuda en horas de tu vida». A **390×844: «Tus próximos pasos», cortado justo debajo del título** (`G-390x844-hoy`), que es lo que le pasó a la tester. No hay barra de desplazamiento fija: en iPhone solo aparece mientras se mueve la pantalla.
- Hoy repite cosas que se ven como opciones: «Ya pagué» sale **2 veces** (y = 418 y y = 1655), y «Pagos de este mes» sale como paso 02 y como tarjeta propia.
- El botón que abre «Armá tu plan» está en y = 845: hay que desplazar más de una pantalla para llegar a él.

### 4. Armá tu plan: cuántas «cajas» hay por paso

Cuento como caja cada campo, casilla, selector, desplegable y tarjeta de resultado.

| Paso | Campos | Otras cajas | Total de cajas | Palabras (total / 1.ª vista) | Alto | «Siguiente» visible |
|---|---|---|---|---|---|---|
| Portada | 0 | 0 | 0 | 51 / 48 | 1,43 | no (y = 557) |
| 1 · Tus deudas, tarjeta | 5 (nombre, saldo, tasa, mínimo, día) | selector Tipo, casilla «No la sé», desplegable «¿Dónde la encuentro?» | **8** | 111 / 38 | 2,22 | no (y = 1062) |
| 1 · Tus deudas, préstamo (B) | 6 (+ pólizas) | las mismas 3 | **9** | 154 / 38 | 2,58 | no (y = 1269) |
| 1 · con una deuda ya anotada | 5 | + lista «Ya anotaste» | 10 | 122 / 46 | 2,44 | no (y = 1191) |
| 2 · Cuánto más | 1 | botón «Nada por ahora», caja de resultado | 3 | 58–71 / 54 | 1,44–1,65 | no (y = 623–745) |
| 3 · Ahorro | 1 | caja de resultado | 2 | 58 / 57 | 1,36 | no (y = 575) |
| 4 · Elegir camino (solo con 2 deudas o más) | 0 | 2 tarjetas de opción + texto de sugerencia | 3 | 160–186 / 75–90 | 2,33–2,6 | no (y = 1108–1257) |
| Resultado | 0 | 1 | 1 | 53–58 / 19–23 | 1,66–1,8 | no (y = 751–828) |

- **En ningún paso de «Armá tu plan» se ve el botón para seguir sin desplazar a 320×568.** En este modo no hay pestañas: la pantalla útil es de 568 px.
- **La deuda se anota dos veces.** La pregunta 1 crea «Todas mis deudas» (tasa supuesta de 20 %). «Armá tu plan» la esconde y el paso 1 arranca vacío («Deuda 1»): saldo y pago se vuelven a escribir.
- El paso 1 lleva **7 términos**: saldo, tasa, intereses, mínimo, cuota, estado de cuenta y día de pago (más pólizas y «máximo legal» si es préstamo con «No la sé»). Para B (préstamo con una persona): no hay estado de cuenta ni «saldo actual», y la nota de «No la sé» dice «Usamos 36.48 %, el máximo que permite la ley» (con punto decimal).

### 5. Elegir camino (paso 4)

Solo sale con 2 deudas o más. Con la de la tester (una sola) no sale. La medí con los datos de ejemplo y con una tarjeta cara grande más un préstamo barato pequeño (`E-01`, `E-05`).

- **160 a 186 palabras** en la pantalla (75 a 90 sin desplazar). Mide 2,3 a 2,6 pantallas. El botón «Seguir con «La más pequeña primero»» queda en y = 1108–1257.
- Cada tarjeta de opción tiene **38 a 46 palabras** y mide **266 a 323 px**: casi media pantalla cada una. Adentro: nombre simple, nombre técnico, «¿Qué es?», beneficio, «Primera en caer», «Terminás todo en», intereses en colones y en horas.
- **Términos (6):** mínimo, intereses, horas de trabajo, «bola de nieve», «avalancha», «la más cara / la más pequeña». Además, frases de mecánica: «Los otros ₡10,000 de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente».
- El mismo número aparece dos veces en una tarjeta («₡374,530, unas 108 horas»). Hay letra de **11,1 px** (la etiqueta «Sugerido»).
- **Lo que confunde en la variante que medí:** en la opción «La más cara primero», la «Primera en caer» es el préstamo **barato** («Préstamo de la cooperativa, en 17 meses»), porque su cuota lo termina antes. El título dice una cosa y el dato de abajo parece decir la contraria. No es error de la matemática, es de lectura.
- Con los datos de ejemplo, las dos tarjetas dicen exactamente lo mismo (mismos meses, mismos intereses) y arriba sale «Con tus deudas, los dos caminos dan lo mismo… Elegí cualquiera». Se le pide una decisión que no cambia nada.
- Cada hoja «¿Qué es?» suma **130 palabras** (bola de nieve) o **129** (avalancha), con «Entendido» fuera de la vista (y = 651). Si abre las dos, ese paso llega a **~420 palabras**.

### 6. Progreso con los datos de ejemplo

| Ejemplo | Pagos | Alto de Progreso | Alto de la tabla «Historial de pagos» | Desplazar hasta la tabla | Desplazar hasta el final | Palabras de la pantalla |
|---|---|---|---|---|---|---|
| «Ver con datos de ejemplo» (base) | 5 | 2290 px = **4,67 pantallas** | 506 px = 1,03 | 3 | 4 | 472 |
| Tarjetas | 18 | 3351 px = 6,84 | 1568 px = 3,2 | 3 | 6 | 568 |
| Pequeña | 20 | 3475 px = **7,09** | 1691 px = **3,45** | 3 | **7** | 584 |
| Casa | 20 | 3408 px = 6,96 | 1601 px = 3,27 | 3 | 6 | 560 |
| Apretado / dividido | 13 | 2874 px = 5,87 | 1090 px = 2,22 | 3 | 5 | 524–529 |

- Con el ejemplo de la bienvenida (5 pagos), la tabla mide una pantalla, pero **empieza en y = 1654**: antes están el tarrito (451 px), «Cuánto del camino llevás» (286 px) y los logros (621 px). Con los ejemplos de Ajustes, la tabla sola mide **2,2 a 3,5 pantallas**. No sé cuál ejemplo vio la tester; si fue uno de Ajustes, «desplazarse muchísimo» son 6 o 7 desplazamientos de pantalla completa.
- Cada fila de la tabla trae nombre, fecha en formato `2026-09-15`, monto y horas: unas 8 palabras por fila, 44 px de alto.
- Los 2 consejos de Progreso suman 34 palabras (20 + 14).

### 7. La hoja «Ya pagué» (el primer pago)

- **A (tarjeta):** 46 palabras, 3 campos (monto, intereses, fecha). **B (préstamo):** 52 palabras, 4 campos (monto, intereses, pólizas, fecha).
- **«Confirmar pago» no se ve sin desplazar la hoja** a 320×568: y = 607 (A) y 651 (B), con la hoja visible hasta 568.
- Pide «Intereses incluidos» y «Pólizas y cargos incluidos», y dice «Tu comprobante los muestra». En un préstamo informal no hay comprobante.
- El camino corto sí funciona: «Ya pagué» está en la primera vista de Hoy (y = 418, alto 44, letra de 15 px). Pero en el recorrido de Hoy es el paso 2 de 4, y al terminar el recorrido la página queda 830 px más abajo, donde no se ve.

## Lo que se ve en todo el recorrido

- **Botones fuera de la vista.** En la mitad de las pantallas del camino (10 de 20 en A, 11 de 21 en B), el botón para seguir queda debajo del borde a 320×568. El teclado no está contado: en iPhone ocupa unos 260 px (es un estimado, no lo medí). Con el teclado abierto, hasta el «Siguiente» de las preguntas 1 y 2 (y = 408–493) quedaría tapado.
- **Letra pequeña.** Aparece letra de 12 px en 19 de 21 pantallas (A) y en 20 de 22 (B). Casi un tercio de las palabras del camino va en menos de 14 px (399 de 1252).
- **Texto que compite.** Cada pantalla mezcla 4 a 9 tamaños de letra distintos (Hoy: 12, 13, 15, 16, 17, 20,8, 21,6, 33,6 y 34,4 px).

## Qué es del caso de la tester y qué no

| Lo que le pasó | ¿Es de su caso o le pasa a cualquiera? | Por qué, con el dato |
|---|---|---|
| Bienvenida en inglés, no encontró el español | **A cualquiera con el teléfono en inglés** | El cambio no se ve sin desplazar en 320, 375 ni 390 px |
| La pregunta del salario no le calzaba | **De su caso**, a medias | La pregunta 3 dice «Tu salario neto… cargas sociales». La ayuda «Si tenés negocio…» cubre algo, pero no la renta ni la pensión. Son 67 palabras, 34 de ellas en menos de 14 px |
| No entendió «los mínimos» ni «el plan» | **A cualquiera** | «plan» aparece en 9 a 10 pantallas del camino y nunca se dice qué es; la pregunta 2 ya dice «Tu plan empieza con este número». «mínimo» aparece en 3 pantallas (paso 1, resultado de Armá tu plan, Deudas) y solo se explica con un hint de 12 px («Lo menos que el banco te pide pagar este mes»). En v7.50 las 3 preguntas ya no dicen «mínimos»; la tester usó v7.4x, así que pudo haber visto otro texto |
| No vio «Saltar» ni «Siguiente» | No se puede separar con esta medición | Los botones son grandes y visibles en Chromium. Lo iluminado queda abajo y cortado por las pestañas a 320 |
| Tocó Hoy y «volvió a la misma pantalla» | **A cualquiera** | El recorrido se cierra sin aviso y no vuelve |
| No sabía que se podía desplazar | **A cualquiera** | Hoy mide 2,4 a 4,3 pantallas; la única pista es una tarjeta cortada |
| «Muchas cajas» en Armá tu plan | **A cualquiera**; más para ella | 8 cajas en el paso 1 (9 para un préstamo) y la deuda se escribe dos veces. Sus datos no están en un estado de cuenta |
| Elegir camino abrumador | **A cualquiera con 2 deudas o más** | 160–186 palabras, 6 términos, hasta ~420 con las hojas «¿Qué es?». Con su única deuda, el paso no sale |
| Tabla de Progreso enorme | **A cualquiera que use los datos de ejemplo** | 4,7 a 7,1 pantallas; la tabla de 1 a 3,5 pantallas |
| Letra pequeña que compite | Más fuerte para ella (anteojos), pero existe para todos | Un tercio de las palabras en menos de 14 px; 4 a 9 tamaños por pantalla |

## Tablas paso a paso

Cada fila tiene su captura en `capturas/`. «(no suma)» = la misma pantalla ya contada (llena o con aviso), o una variante que no está en el camino.
