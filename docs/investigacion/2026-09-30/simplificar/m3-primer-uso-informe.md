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

### Persona A — salario ₡600 000 y una tarjeta de ₡450 000 (teléfono en español)

| # | Pantalla | Palabras total / 1.ª vista | Decisión (n.º) | Términos | Botón que necesita | ¿Visible sin desplazar a 320×568? | Alto en pantallas | Captura |
|---|---|---|---|---|---|---|---|---|
| 1 | Bienvenida | 56 / 33 | Empezar, ver ejemplo o conectar otro teléfono (1) | plan | «Empezar» | **no** (y=525 px) | 1.72 | A-01-bienvenida.png |
| 2 | Tu nombre | 21 / 21 | Escribir nombre o saltar (1) | — | «Siguiente» | sí (y=367 px) | 1.1 | A-02-tu-nombre.png |
| 3 | Pregunta 1 de 3: deuda total | 26 / 26 | Sumar todo lo que debe (1) | — | «Siguiente» | sí (y=408 px) | 1.06 | A-03-pregunta-1-de-3-deuda-total.png |
| 4 | Pregunta 2 de 3: pago al mes | 35 / 35 | Sumar lo que paga al mes (1) | plan | «Siguiente» | sí (y=443 px) | 1.12 | A-04-pregunta-2-de-3-pago-al-mes.png |
| 5 | Pregunta 3 de 3: lo que le llega | 67 / 64 | Decidir qué número es «lo que me llega» (1) | salario neto / cargas sociales, quincena, horas (de vida / de trabajo / a casa) | «Ver mis horas» | **no** (y=542 px) | 1.3 | A-05-pregunta-3-de-3-lo-que-le-llega.png |
| 6 | Tus horas | 65 / 43 | Ninguna: tocar Entrar (0) | tasa de interés, saldo, gastos básicos, horas (de vida / de trabajo / a casa), registrar | «Entrar» | **no** (y=647 px) | 1.48 | A-06-tus-horas.png |
| 7 | Recorrido de Hoy 1 de 4 · Tu deuda, en horas | 27 / 27 | Leer y tocar Siguiente (o Saltar) (0) | horas (de vida / de trabajo / a casa) | «Siguiente» | sí (y=251 px) | 1.0 | A-07-recorrido-de-hoy-1-de-4-tu-deuda-en-hora.png |
| 8 | Recorrido de Hoy 2 de 4 · Cuando pagués, tocá aquí | 23 / 23 | Leer y tocar Siguiente (o Saltar) (0) | — | «Siguiente» | sí (y=322 px) | 1.0 | A-08-recorrido-de-hoy-2-de-4-cuando-pagu-s-to.png |
| 9 | Recorrido de Hoy 3 de 4 · Hasta que te paguen | 24 / 24 | Leer y tocar Siguiente (o Saltar) (0) | gastos básicos, día de pago / vence | «Siguiente» | sí (y=277 px) | 1.0 | A-09-recorrido-de-hoy-3-de-4-hasta-que-te-pag.png |
| 10 | Recorrido de Hoy 4 de 4 · Tu plan está en Deudas | 26 / 26 | Leer y tocar Siguiente (o Saltar) (0) | plan | «Listo» | sí (y=277 px) | 1.0 | A-10-recorrido-de-hoy-4-de-4-tu-plan-est-en-d.png |
| 11 | Hoy (después del recorrido) | 172 / 31 | Qué hacer primero: Ya pagué, Armá tu plan, gastos básicos… (1) | plan, gastos básicos, horas (de vida / de trabajo / a casa), día de pago / vence | «01 Armá tu plan» (en «Tus próximos pasos») | **no** (y=845 px) | 4.29 | A-11-hoy-despu-s-del-recorrido.png |
| 12 | Armá tu plan · portada | 51 / 48 | Empezar o Ahora no (1) | plan | «Empezar» | **no** (y=557 px) | 1.43 | A-12-arm-tu-plan-portada.png |
| 13 | Armá tu plan · paso 1 (deuda, vacío) | 111 / 38 | Tipo, nombre, saldo, tasa, pago mínimo, día de pago (6) | mínimo / pago mínimo, tasa de interés, intereses, saldo, cuota, estado de cuenta, día de pago / vence | «Ya anoté todas» | **no** (y=1062 px) | 2.22 | A-13-arm-tu-plan-paso-1-deuda-vac-o.png |
| 14 | Armá tu plan · paso 1 (lleno) (no suma) | 111 / 38 | Revisar y tocar Ya anoté todas (1) | mínimo / pago mínimo, tasa de interés, intereses, saldo, cuota, estado de cuenta, día de pago / vence | «Ya anoté todas» | **no** (y=1062 px) | 2.22 | A-14-arm-tu-plan-paso-1-lleno.png |
| 15 | Armá tu plan · paso 2 (cuánto más) | 58 / 54 | Cuánto más puede pagar, además del mínimo (1) | plan | «Siguiente» | **no** (y=623 px) | 1.44 | A-15-arm-tu-plan-paso-2-cu-nto-m-s.png |
| 16 | Armá tu plan · paso 2 (con respuesta) (no suma) | 71 / 54 | Leer lo que calcula y seguir (0) | plan | «Siguiente» | **no** (y=745 px) | 1.65 | A-16-arm-tu-plan-paso-2-con-respuesta.png |
| 17 | Armá tu plan · paso 3 (ahorro) | 58 / 57 | Cuánto apartar para imprevistos (1) | ahorro de emergencia / imprevistos, gastos básicos | «Siguiente» | **no** (y=575 px) | 1.36 | A-17-arm-tu-plan-paso-3-ahorro.png |
| 18 | Armá tu plan · resultado | 58 / 19 | Ninguna: guardar (0) | mínimo / pago mínimo, plan, cuota, ahorro de emergencia / imprevistos | «Empezar mi plan» | **no** (y=828 px) | 1.8 | A-18-arm-tu-plan-resultado.png |
| 19 | Consejo de Deudas 1 de 2 · Tu plan | 20 / 20 | Leer y tocar Siguiente (0) | plan | «Siguiente» | sí (y=228 px) | 1.0 | A-19-consejo-de-deudas-1-de-2-tu-plan.png |
| 20 | Consejo de Deudas 2 de 2 · Probá sin miedo | 25 / 25 | Leer y tocar Siguiente (0) | — | «Listo» | sí (y=251 px) | 1.0 | A-20-consejo-de-deudas-2-de-2-prob-sin-miedo.png |
| 21 | Deudas (después de armar el plan) | 109 / 30 | Ninguna: volver a Hoy (0) | mínimo / pago mínimo, plan, horas (de vida / de trabajo / a casa), bola de nieve, avalancha, la más cara / la más pequeña | — | — | 3.2 | A-21-deudas-despu-s-de-armar-el-plan.png |
| 22 | Hoy (con plan) | 174 / 34 | Encontrar «Ya pagué» (1) | gastos básicos, horas (de vida / de trabajo / a casa), día de pago / vence | «Ya pagué» | sí (y=390 px) | 4.26 | A-22-hoy-con-plan.png |
| 23 | Hoja «Registrar el pago» | 46 / 37 | Monto, intereses, pólizas, fecha (3) | intereses, horas (de vida / de trabajo / a casa), comprobante, registrar | «Confirmar pago» | **no** (y=607 px) | 1.22 | A-23-hoja-registrar-el-pago.png |
| 24 | Hoy después del primer pago (no suma) | 258 / 107 | Ninguna (0) | gastos básicos, horas (de vida / de trabajo / a casa) | — | — | 3.68 | A-24-hoy-despu-s-del-primer-pago.png |

### Persona B — como la tester: renta ₡250 000, préstamo informal de ₡80 000, teléfono en inglés

| # | Pantalla | Palabras total / 1.ª vista | Decisión (n.º) | Términos | Botón que necesita | ¿Visible sin desplazar a 320×568? | Alto en pantallas | Captura |
|---|---|---|---|---|---|---|---|---|
| 1 | Bienvenida (sale en inglés) | 57 / 33 | Encontrar cómo pasar a español (1) | plan | «Español» | **no** (y=776 px) | 1.79 | B-01-bienvenida-sale-en-ingl-s.png |
| 2 | Bienvenida | 56 / 33 | Empezar, ver ejemplo o conectar otro teléfono (1) | plan | «Empezar» | **no** (y=525 px) | 1.72 | B-02-bienvenida.png |
| 3 | Tu nombre | 21 / 21 | Escribir nombre o saltar (1) | — | «Siguiente» | sí (y=367 px) | 1.1 | B-03-tu-nombre.png |
| 4 | Pregunta 1 de 3: deuda total | 26 / 26 | Sumar todo lo que debe (1) | — | «Siguiente» | sí (y=408 px) | 1.06 | B-04-pregunta-1-de-3-deuda-total.png |
| 5 | Pregunta 2 de 3: pago al mes | 35 / 35 | Sumar lo que paga al mes (1) | plan | «Siguiente» | sí (y=443 px) | 1.12 | B-05-pregunta-2-de-3-pago-al-mes.png |
| 6 | Pregunta 3 de 3: lo que le llega | 67 / 64 | Decidir qué número es «lo que me llega» (1) | salario neto / cargas sociales, quincena, horas (de vida / de trabajo / a casa) | «Ver mis horas» | **no** (y=542 px) | 1.3 | B-06-pregunta-3-de-3-lo-que-le-llega.png |
| 7 | Tus horas | 65 / 43 | Ninguna: tocar Entrar (0) | tasa de interés, saldo, gastos básicos, horas (de vida / de trabajo / a casa), registrar | «Entrar» | **no** (y=647 px) | 1.48 | B-07-tus-horas.png |
| 8 | Recorrido de Hoy 1 de 4 · Tu deuda, en horas | 27 / 27 | Leer y tocar Siguiente (o Saltar) (0) | horas (de vida / de trabajo / a casa) | «Siguiente» | sí (y=251 px) | 1.0 | B-08-recorrido-de-hoy-1-de-4-tu-deuda-en-hora.png |
| 9 | Recorrido de Hoy 2 de 4 · Cuando pagués, tocá aquí | 23 / 23 | Leer y tocar Siguiente (o Saltar) (0) | — | «Siguiente» | sí (y=322 px) | 1.0 | B-09-recorrido-de-hoy-2-de-4-cuando-pagu-s-to.png |
| 10 | Recorrido de Hoy 3 de 4 · Hasta que te paguen | 24 / 24 | Leer y tocar Siguiente (o Saltar) (0) | gastos básicos, día de pago / vence | «Siguiente» | sí (y=277 px) | 1.0 | B-10-recorrido-de-hoy-3-de-4-hasta-que-te-pag.png |
| 11 | Recorrido de Hoy 4 de 4 · Tu plan está en Deudas | 26 / 26 | Leer y tocar Siguiente (o Saltar) (0) | plan | «Listo» | sí (y=277 px) | 1.0 | B-11-recorrido-de-hoy-4-de-4-tu-plan-est-en-d.png |
| 12 | Hoy (después del recorrido) | 172 / 31 | Qué hacer primero: Ya pagué, Armá tu plan, gastos básicos… (1) | plan, gastos básicos, horas (de vida / de trabajo / a casa), día de pago / vence | «01 Armá tu plan» (en «Tus próximos pasos») | **no** (y=845 px) | 4.29 | B-12-hoy-despu-s-del-recorrido.png |
| 13 | Armá tu plan · portada | 51 / 48 | Empezar o Ahora no (1) | plan | «Empezar» | **no** (y=557 px) | 1.43 | B-13-arm-tu-plan-portada.png |
| 14 | Armá tu plan · paso 1 (deuda, vacío) | 111 / 38 | Tipo (préstamo), nombre, saldo, tasa («No la sé»), cuota, día de pago, pólizas (opcional) (7) | mínimo / pago mínimo, tasa de interés, intereses, saldo, cuota, estado de cuenta, día de pago / vence | «Ya anoté todas» | **no** (y=1062 px) | 2.22 | B-14-arm-tu-plan-paso-1-deuda-vac-o.png |
| 15 | Armá tu plan · paso 1 (lleno) (no suma) | 154 / 38 | Revisar y tocar Ya anoté todas (1) | mínimo / pago mínimo, plan, tasa de interés, intereses, saldo, cuota, póliza / cargos, estado de cuenta, máximo legal, día de pago / vence | «Ya anoté todas» | **no** (y=1269 px) | 2.58 | B-15-arm-tu-plan-paso-1-lleno.png |
| 16 | Armá tu plan · paso 2 (cuánto más) | 58 / 54 | Cuánto más puede pagar, además del mínimo (1) | plan | «Siguiente» | **no** (y=623 px) | 1.44 | B-16-arm-tu-plan-paso-2-cu-nto-m-s.png |
| 17 | Armá tu plan · paso 2 (con respuesta) (no suma) | 69 / 57 | Leer lo que calcula y seguir (0) | plan | «Siguiente» | **no** (y=722 px) | 1.61 | B-17-arm-tu-plan-paso-2-con-respuesta.png |
| 18 | Armá tu plan · paso 3 (ahorro) | 58 / 57 | Cuánto apartar para imprevistos (1) | ahorro de emergencia / imprevistos, gastos básicos | «Siguiente» | **no** (y=575 px) | 1.36 | B-18-arm-tu-plan-paso-3-ahorro.png |
| 19 | Armá tu plan · resultado | 53 / 23 | Ninguna: guardar (0) | mínimo / pago mínimo, plan, cuota | «Empezar mi plan» | **no** (y=751 px) | 1.66 | B-19-arm-tu-plan-resultado.png |
| 20 | Consejo de Deudas 1 de 2 · Tu plan | 20 / 20 | Leer y tocar Siguiente (0) | plan | «Siguiente» | sí (y=228 px) | 1.0 | B-20-consejo-de-deudas-1-de-2-tu-plan.png |
| 21 | Consejo de Deudas 2 de 2 · Probá sin miedo | 25 / 25 | Leer y tocar Siguiente (0) | — | «Listo» | sí (y=251 px) | 1.0 | B-21-consejo-de-deudas-2-de-2-prob-sin-miedo.png |
| 22 | Deudas (después de armar el plan) | 109 / 30 | Ninguna: volver a Hoy (0) | mínimo / pago mínimo, plan, horas (de vida / de trabajo / a casa), bola de nieve, avalancha, la más cara / la más pequeña | — | — | 3.2 | B-22-deudas-despu-s-de-armar-el-plan.png |
| 23 | Hoy (con plan) | 177 / 32 | Encontrar «Ya pagué» (1) | ahorro de emergencia / imprevistos, gastos básicos, horas (de vida / de trabajo / a casa), día de pago / vence | «Ya pagué» | sí (y=418 px) | 4.34 | B-23-hoy-con-plan.png |
| 24 | Hoja «Registrar el pago» | 52 / 43 | Monto, intereses, pólizas, fecha (4) | intereses, póliza / cargos, horas (de vida / de trabajo / a casa), comprobante, registrar | «Confirmar pago» | **no** (y=651 px) | 1.3 | B-24-hoja-registrar-el-pago.png |
| 25 | Hoy después del primer pago (no suma) | 265 / 99 | Ninguna (0) | plan, tasa de interés, ahorro de emergencia / imprevistos, gastos básicos, horas (de vida / de trabajo / a casa), máximo legal | — | — | 4.03 | B-25-hoy-despu-s-del-primer-pago.png |

### Variantes: elegir camino (paso 4) y hojas «¿Qué es?»

| # | Pantalla | Palabras total / 1.ª vista | Decisión (n.º) | Términos | Botón que necesita | ¿Visible sin desplazar a 320×568? | Alto en pantallas | Captura |
|---|---|---|---|---|---|---|---|---|
| 1 | Elegir camino con los datos de ejemplo (no suma) | 160 / 75 | Elegir camino (1) | mínimo / pago mínimo, intereses, horas (de vida / de trabajo / a casa), bola de nieve, avalancha, la más cara / la más pequeña | «Seguir con «La más pequeña primero»» | **no** (y=1108 px) | 2.33 | E-01-elegir-camino-con-los-datos-de-ejemplo.png |
| 2 | ¿Qué es? (bola de nieve) (no suma) | 130 / 98 | Ninguna: Entendido (0) | mínimo / pago mínimo, intereses, horas (de vida / de trabajo / a casa), bola de nieve, la más cara / la más pequeña | «Entendido» | **no** (y=651 px) | 1.3 | E-02-qu-es-bola-de-nieve.png |
| 3 | ¿Qué es? (avalancha) (no suma) | 129 / 97 | Ninguna (0) | mínimo / pago mínimo, tasa de interés, intereses, horas (de vida / de trabajo / a casa), avalancha, la más cara / la más pequeña | «Entendido» | **no** (y=651 px) | 1.3 | E-03-qu-es-avalancha.png |
| 4 | Paso 1 con una deuda ya anotada (no suma) | 122 / 46 | Anotar la segunda (7) | mínimo / pago mínimo, tasa de interés, intereses, saldo, cuota, estado de cuenta, día de pago / vence | «Ya anoté todas» | **no** (y=1191 px) | 2.44 | E-04-paso-1-con-una-deuda-ya-anotada.png |
| 5 | Elegir camino: tarjeta cara grande + préstamo barato pequeño (no suma) | 186 / 90 | Elegir camino (1) | mínimo / pago mínimo, intereses, horas (de vida / de trabajo / a casa), bola de nieve, avalancha, la más cara / la más pequeña | «Seguir con «La más pequeña primero»» | **no** (y=1257 px) | 2.6 | E-05-elegir-camino-tarjeta-cara-grande-pr-sta.png |

## Límites de esta medición

- Chromium en Linux, no Safari en iPhone. Las posiciones pueden cambiar unos píxeles; el teclado de iPhone no está simulado.
- La tester usó v7.4x; medí v7.50. Algunos textos pudieron cambiar entre versiones.
- Las decisiones las conté yo por pantalla (el criterio está arriba). Otra persona podría contar distinto «Hoy: qué hacer primero» o la fecha del pago.
- La lista de términos es mía. Los cuenta por aparición, no por dificultad.

## Cómo llegué aquí

- **Qué supuse.** Que la tester entró por «Empezar» (no por los datos de ejemplo), que puso su renta como «lo que te llega» y que llegó a «Armá tu plan» desde «Tus próximos pasos». Supuse una persona que lee todo lo que hay en pantalla: por eso los totales son un techo. La 1.ª vista es el piso. Supuse 320×568 como pedía la tarea, aunque el corte de «Tus próximos pasos» que ella describió aparece a 390×844, así que probablemente tenía un teléfono más grande.
- **Qué pesé más.** Lo que se puede reproducir con clics reales y comparar con la sesión: el idioma, el recorrido, tocar Hoy, lo que se corta en el borde, la tabla de Progreso. Pesé menos la cuenta exacta de palabras de cada pantalla (depende de si se cuentan botones y rótulos; aquí van incluidos).
- **Dónde tengo dudas.** Por qué no vio «Saltar» y «Siguiente»: en la medición son grandes y visibles. Mi explicación (lo iluminado queda abajo y la vista se va ahí) es una hipótesis, no un dato. Tampoco sé cuál ejemplo cargó en Progreso: por eso medí los seis.
- **Sesgos posibles.** Leí la sesión de la tester antes de medir y busqué confirmarla; lo compensé separando en la tabla lo que es de su caso y lo que no, y anotando dónde la medición *no* la confirma (los botones del recorrido, las preguntas que ya no dicen «mínimos»). Las personas A y B las inventé yo, con montos redondos. Con deudas más grandes o varias deudas, los números de «Armá tu plan» suben.
