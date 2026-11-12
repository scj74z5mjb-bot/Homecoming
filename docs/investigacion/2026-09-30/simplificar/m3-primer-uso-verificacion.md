# Verificación independiente de M3 · primer uso (v7.50)

Verificado el 2026-09-30. Repetí el recorrido (b), el de la tester, con mi propio script. Chromium a 320×568, reloj fijo 2026-09-30, tema claro, teléfono en `en-US`, se pasa a español. Toqué la pantalla con toques reales en el centro de cada botón (no con clics por código). Mismos datos que el medidor, para poder comparar: nombre «Rosa», debe ₡80 000, paga ₡20 000, le llegan ₡250 000; en «Armá tu plan», «Préstamo de doña Marta», ₡80 000, «No la sé», cuota ₡20 000, día 15, «Nada por ahora», ahorro 0.

**Cómo conté distinto al medidor.** Él cuenta palabras por bloque de texto. Yo mido cada palabra con su propio rectángulo en pantalla, y descarto lo que el navegador no pinta (por ejemplo, lo de adentro de un desplegable cerrado). Además comparé cada total con el texto que el navegador dice que se ve (`innerText`). No cuento como palabra un símbolo solo, como «(₡)».

Mis archivos, en `simplificar/v3-verif-m3/`: `verificar.py` y `extra.py` (los scripts), `resultados.json`, `extra.json`, `mediciones-crudas.json` (texto y botones de cada pantalla) y `capturas/` (58). Consola: 0 errores. El repo quedó sin tocar.

## Veredicto

**Confiable, con correcciones.** Los hechos grandes se sostienen: el idioma, el recorrido, tocar Hoy, lo que queda cortado en Hoy, las cajas de «Armá tu plan», elegir camino y la tabla de Progreso. Encontré un error de conteo que infla varios totales y seis datos puntuales que están mal o a medias. Ninguno cambia lo que la sesión de la tester muestra.

## Paso por paso, recorrido (b) a 320×568

| # | Pantalla | Medidor: palabras total / sin desplazar | Yo | Decisiones (medidor / yo) | ¿Coincide? |
|---|---|---|---|---|---|
| 1 | Bienvenida en inglés | 57 / 33 | 57 / 33 | 1 / 1 | sí |
| 2 | Bienvenida | 56 / 33 | 56 / 33 | 1 / 1 | sí |
| 3 | Tu nombre | 21 / 21 | 21 / 21 | 1 / 1 | sí |
| 4 | Pregunta 1 | 26 / 26 | 25 / 25 | 1 / 1 | sí (él cuenta «(₡)») |
| 5 | Pregunta 2 | 35 / 35 | 34 / 34 | 1 / 1 | sí (ídem) |
| 6 | Pregunta 3 | 67 / 64 | 66 / 63 | 1 / 1 | sí (ídem) |
| 7 | Tus horas | 65 / 43 | 65 / 46 | 0 / 0 | sí |
| 8–11 | Recorrido de Hoy, 4 tarjetas | 27 + 23 + 24 + 26 = 100 | 27 + 23 + 24 + 26 = 100 | 0 / 0 | sí |
| 12 | Hoy | 172 / 31 | 172 / 31 | 1 / 1 | sí |
| 13 | Armá tu plan · portada | 51 / 48 | 51 / 48 | 1 / 1 | sí |
| 14 | Paso 1, vacío | **111** / 38 | **89** / 38 (tarjeta) · 103 / 38 (préstamo) | 7 / 7 | **no** |
| 15 | Paso 1, préstamo lleno (no suma) | **154** / 38 | **132** / 38 | — | **no** |
| 16 | Paso 2 | 58 / 54 | 57 / 53 | 1 / 1 | sí |
| 17 | Paso 3 | 58 / 57 | 57 / 56 | 1 / 1 | sí |
| 18 | Resultado | 53 / 23 | 53 / 23 | 0 / 0 | sí |
| 19–20 | Consejos de Deudas | 20 y 25 | 20 y 25 | 0 / 0 | sí |
| 21 | Deudas | 109 / 30 | 109 / 30 | 0 / 0 | sí |
| 22 | Hoy con plan | 177 / 32 | 177 / 32 | 1 / 1 | sí |
| 23 | Hoja «Ya pagué» | 52 / 43 | 52 / 42 | 4 / 4 | sí |
| | **Total (22 pantallas)** | **1313 / 756** | **1286 / 753** | **22 / 22** | casi |

- **Número de pasos:** 22 pantallas hasta el primer pago, igual que él. Decisiones: 22, igual, con su misma regla (cada campo o elección cuenta una).
- **La diferencia de 27 palabras** sale de dos cosas. 5 son de criterio: él cuenta «(₡)» como palabra y yo no. **22 son un error:** ver abajo.
- Pantallas donde el botón para seguir no está entero a la vista: 11 de 21, igual que él. Ojo: con ese criterio, «Empezar» cuenta como «no visible», pero a 320×568 se ve y se lee; solo le faltan 7 px de abajo (y = 525 a 575, la pantalla termina en 568). «Ver mis horas» sí queda cortado por la mitad (y = 542).
- Letra de 12 px: en 20 de 22 pantallas, igual que él. De 4 a 9 tamaños de letra por pantalla: igual.

## Lo que está mal en el informe del medidor

1. **Paso 1 de «Armá tu plan»: contó 22 palabras que no se ven.** Contó el texto de adentro del desplegable «¿Dónde la encuentro?», que está cerrado: «En el estado de cuenta dice «tasa de interés anual» o «tasa corriente». Si solo ves una tasa mensual, multiplicala por 12.» Son 22 palabras que la persona solo ve si lo abre. Su propia captura `B-15-…-completa` muestra el desplegable cerrado. Cambia:
   - Paso 1: **111 → 89** (tarjeta) y **154 → 132** (préstamo lleno). El préstamo vacío mide 103. Con el desplegable abierto, sí son 111 y 154.
   - Paso 1 con una deuda ya anotada: **122 → 100**.
   - Total de A: **1252 → 1230**. Total de B: **1313 → 1291** con su forma de contar (1286 con la mía).
   - Su nota «con 154, B suma 1356» pasa a **1334** (1329 con la mía).
   - Palabras en letra de menos de 14 px: A **399 → 377**, B **408 → 386** (las 22 están en letra de 13 px; mi conteo da 386 exacto). Sigue siendo casi un tercio: 31 % en A y 30 % en B.
   - Nota: su fila «Paso 1 vacío» de B es el formulario de **tarjeta**. Su captura `B-14` muestra «Tarjeta» elegida. Ella tiene un préstamo, así que lo primero que tiene que hacer es cambiar a «Préstamo».

2. **El español a 390×844 sí se ve sin desplazar.** Él escribió: «a 390×844, en y = 778, o sea debajo del borde (844)». Pero 778 está **arriba** de 844. El botón «Español» va de y = 781 a 824 y la pantalla mide 844. Su propia captura `R-bienvenida-ingles-390x844.png` lo muestra entero abajo (la mía, `40-bienvenida-ingles-390x844.png`, igual). A 320×568 y a 375×667 no se ve, eso sí es cierto. Duda que no se puede cerrar con Chromium: en Safari de iPhone, la barra del navegador le quita alto a la pantalla, y ahí probablemente no se vea. No lo medí.

3. **«Hay que bajar 1,4 pantallas» para ver el español a 320×568 es incorrecto.** 1,37 es *dónde está* el botón (776 ÷ 568), no cuánto hay que desplazar. Para que se vea entero basta bajar **251 px, o sea 0,44 de pantalla** (el botón termina en 819; 819 − 568 = 251). La página entera mide 1019 px y lo más que se puede bajar son 451 px. El hecho de fondo se mantiene: sin desplazar no se ve.

4. **La tarjeta del recorrido no «tapa» el logo y el saludo: los saca de la pantalla.** En los pasos 1, 3 y 4, la app baja la página (140, 830 y 830 px) y el logo y «Hola, Rosa» quedan arriba, fuera de la vista (y = −128 y −49 en el paso 1). Solo en el paso 2 la tarjeta empieza debajo del encabezado (y = 76): ahí el logo se ve y la tarjeta sí tapa el saludo. Para la persona el efecto es el mismo: no ve el saludo. Pero el mecanismo es otro.

5. **Camino corto: la hoja «Ya pagué» no es la de tarjeta.** Sin «Armá tu plan», la única deuda es «Todas mis deudas», y la app la guarda como préstamo. La hoja trae **4 campos** (monto, intereses, pólizas y fecha) y **51 palabras**, no 3 y 46. Su propio `experimentos.json` (camino corto) ya dice 4 campos y 51 palabras, pero el total del informe usó la hoja de tarjeta. Cambia:
   - A: **588 palabras y 9 decisiones → 593 y 10**.
   - B: **651 → 650** (la hoja dice «de Todas mis deudas» en vez de «de Préstamo de doña Marta»); decisiones: 11, igual.
   - Además, su `totales.json` dice 562 y 625 porque dejó fuera la 4.ª tarjeta del recorrido. El informe lo corrigió a mano (+26); el archivo quedó viejo.

6. **Tabla de Progreso: cada fila mide 72 a 96 px, no 44.** Con el ejemplo de la bienvenida, las 5 filas miden 73, 73, 73, 73 y 72 px. Con «Pequeña», las 20 filas miden 73 px, y 96 cuando el nombre es largo. Cada fila tiene **5 a 8 palabras**, no «unas 8» (ejemplo: «Préstamo Popular 2026-09-15 ₡165,000 8 h»). Los altos totales que midió sí están bien (ver abajo).

7. **Detalles menores de elegir camino.**
   - Sin desplazar se ven 75 a **95** palabras, no 75 a 90. Con dos deudas propias yo mido 95; es diferencia de método, porque yo cuento palabra por palabra.
   - Cada opción tiene 37 a 45 palabras. Él dice 38 a 46 porque cuenta el «·» como palabra.
   - Con las dos hojas «¿Qué es?» abiertas, el paso llega a **419 palabras con los datos de ejemplo y a 445 con dos deudas propias**. Él dice «~420».
   - La letra de 11,1 px es «¿Qué es?». «Sugerido» mide 11 px. Él dijo que los 11,1 px eran de «Sugerido». Las dos están por debajo de 12.

8. **Al tocar «Listo», a 390×844 sí se ve un «Ya pagué».** La página queda bajada 792 px y se ve la tarjeta «Pagos de este mes» con su botón «Ya pagué» (su propia captura `X4-390x844-al-tocar-listo.png`). La frase «no el saludo ni «Ya pagué»» solo vale a 320×568.

## Lo que confirmé, con mis números al lado

| Hecho del medidor | Mío | ¿Coincide? |
|---|---|---|
| Con el teléfono en inglés, la app arranca en inglés | `S.lang = 'en'` | sí |
| «Español»: y = 776, página de 1019 px, 136 × 43 px, letra de 15 px, gris (#53596A), sin negrita; «English» azul y en negrita | 776 a 819, 1019, 136 × 43, 15 px, rgb(83, 89, 106), peso 400; «English» peso 600 y azul | sí |
| No se ve sin desplazar a 320×568 ni a 375×667 | 320: termina en 819 (> 568). 375: 778 a 820 (> 667) | sí |
| «Español» es la única palabra en español de la pantalla | La única con tilde o eñe es «Español»; los otros botones: «Begin», «Explore with sample data», «I already use Homecoming on another phone» | sí |
| Tarjeta del recorrido arriba, en y = 8 (pasos 1, 3 y 4) | 8, 76 (paso 2), 8, 8 | sí |
| «Saltar» y «Siguiente»: 246 × 52 y 246 × 50 px, letra de 16 px | 246 × 52 y 246 × 50, 16 px, negrita (600), y = 188 y 251 en el paso 1 | sí |
| A 320 px, uno encima del otro; a 375 y 390, lado a lado | 375: 147 y 145 px de ancho, lado a lado. 390: 154 y 152 px | sí |
| Los dos se ven y se pueden tocar en los 4 pasos | Tocables en los 4 pasos a 320 (comprobado con el elemento que recibe el toque) | sí |
| Paso 1 a 320: lo iluminado entre y = 407 y 490; las pestañas cortan «55 h» | Ventana 407 a 490; «55 h» va de 468 a 508 y las pestañas empiezan en 490: se ven 22 de 40 px | sí |
| A 390, bajo la ventana se lee «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan» | Mi captura `41-recorrido-390x844-1.png` muestra lo mismo | sí |
| Recorrido: 100 palabras en 4 tarjetas; «1 de 4» en 12 px | 27 + 23 + 24 + 26 = 100; 12 px | sí |
| Tocar Hoy en medio del recorrido lo cierra sin aviso, lo marca como visto, sube la página (140 → 0) y no vuelve al recargar | Probado en los pasos 1, 2 y 3. Paso 1: 140 → 0. Paso 2: 1 → 0. Paso 3: 830 → 0. Sin aviso en pantalla. `S.toured` pasa a `true`. Al recargar no sale. El toque llega a la pestaña: la capa oscura no lo bloquea. En el código: `case 'tab': if(tourI>=0) endTour();` | sí |
| Efecto de lado: se activan los consejos de las otras pestañas | Después, al abrir Deudas sale el consejo «Tu plan» | sí |
| «¿Cómo funciona esta pantalla?»: 15 px de letra, 23 px de alto, y = 178 | 15 px, 23 px de alto (208 de ancho), y = 178 | sí |
| Al tocar «Listo»: 830 px (320) y 792 px (390), sobre «Tus próximos pasos» y «Hasta que te paguen» | 830 y 792; a 320 se ven esas dos tarjetas | sí (ver el punto 8 para 390) |
| Hoy: 4,29 pantallas a 320×568, 31 de 172 palabras sin desplazar | 2104 ÷ 490 = 4,29; 31 de 172 | sí |
| A 320, lo cortado es «Lo que sigue», a la mitad de «Me cayó plata extra» | Última palabra entera a la vista: «Ya pagué». «Me cayó plata extra» queda cortado por las pestañas (captura `13-hoy.png`) | sí |
| A 375, lo cortado es «Tu deuda en horas de tu vida»; a 390, «Tus próximos pasos» justo debajo del título | 375: se corta después de «55 h». 390: se ven «Tus próximos pasos» y «0 de 4 listos», y ahí se corta | sí |
| Hoy mide 2,4 a 4,3 pantallas según el teléfono | 390: 2,36. 375: 3,15. 320: 4,29 | sí |
| «Ya pagué» sale 2 veces en Hoy (y = 418 y 1655) | 418 y 1655 (con plan: 418 y 1678) | sí |
| El botón de «Armá tu plan» está en y = 845 | 845 (135 px de alto) | sí |
| Paso 1: 8 cajas para tarjeta, 9 para préstamo | Tarjeta: Tipo, Nombre, «¿Cuánto debés hoy?», Tasa, casilla «No la sé», «¿Dónde la encuentro?», «Pago mínimo del mes», Día = **8**. Préstamo: «Cuota del mes» en vez de mínimo, más «Pólizas al mes (opcional)» = **9** | sí |
| Paso 1 mide 2,2 a 2,6 pantallas; «Ya anoté todas» en y = 1062 a 1269 | 2,22 (tarjeta), 2,43 (préstamo vacío), 2,58 (préstamo lleno); 1062, 1183 y 1269 | sí |
| 7 términos en el paso 1 | Los 7 están en texto visible: «saldo actual», «Tasa de interés», «pago mínimo», «cuota fija», «estado de cuenta», «Día de pago». El de «intereses» sale de «Tasa de interés». Con «No la sé»: «Usamos 36.48 %, el máximo que permite la ley» (con punto) | sí |
| La deuda de la pregunta 1 no aparece en «Armá tu plan» | Ningún campo viene lleno y «Todas mis deudas» no sale en ningún paso. En el código, `wizOpen()` la filtra con `!isOnbDebt(d)` | sí |
| En ningún paso se ve el botón para seguir sin desplazar | Portada 557, paso 1 1062 a 1269, paso 2 623, paso 3 575, resultado 751. Todos pasan de 568 | sí |
| Elegir camino: 160 a 186 palabras; 2,3 a 2,6 pantallas; opciones de 266 a 323 px | 160 y 186; 2,33 y 2,6; 266, 266, 323 y 290 px | sí |
| Hojas «¿Qué es?»: 130 y 129 palabras; «Entendido» en y = 651 | 130 y 129; 651 (la hoja se ve hasta 568) | sí |
| Con dos deudas propias, «La más cara primero» dice «Primera en caer: Préstamo de la cooperativa» | Textual: «Primera en caer: Préstamo de la cooperativa, en 17 meses (enero de 2028).» La tarjeta al 34 % no es la primera en caer | sí |
| Con los datos de ejemplo, las dos opciones dan lo mismo | Las dos: «Tarjeta BAC, en 5 meses», «41 meses», «₡4,125,247, unas 492 horas». Arriba: «Con tus deudas, los dos caminos dan lo mismo… Elegí cualquiera.» | sí |
| Progreso con el ejemplo de la bienvenida: 4,67 pantallas; la tabla empieza en y = 1654 y mide 506 px | 2290 px = 4,67; tabla en 1654, 506 px | sí |
| Con los ejemplos de Ajustes: 5,9 a 7,1 pantallas y la tabla sola de 2,2 a 3,5 | «Tarjetas» 6,84 / 3,2. «Pequeña» 7,09 / 3,45. «Casa» 6,96 / 3,27. «Apretado» y «dividido» 5,87 / 2,22 | sí |
| Hoja «Ya pagué»: tarjeta con 46 palabras y 3 campos; préstamo con 52 y 4; «Confirmar pago» en y = 607 a 651 | Tarjeta (A con plan): 46, 3 campos, 607. Préstamo (B): 52, 4 campos, 651 | sí |
| Dice «Tu comprobante los muestra» | Textual: «Intereses incluidos · Pólizas y cargos incluidos · Tu comprobante los muestra.» | sí |
| Pregunta 3: «salario neto… cargas sociales», 67 palabras, 34 en menos de 14 px; no habla de renta ni de pensión | 66 (sin «(₡)»), 34 en menos de 14 px. El texto no dice «renta» ni «pensión»; lo más cercano es «Si tenés negocio, poné lo que sacás para la casa.» | sí |
| En v7.50 las 3 preguntas ya no dicen «mínimos» | Correcto en las 3 preguntas. Ojo: el resultado de «Armá tu plan» sí dice «Mínimos y cuotas», aunque ella tenga un solo préstamo | sí |

## Lo que vi y el medidor no dice

- **Paso 3 del recorrido a 320×568: lo iluminado casi no se ve.** La ventana mide 57 px (de y = 433 a 490). Solo muestra el rótulo «HASTA QUE TE PAGUEN», y cortado; el resto de la tarjeta queda debajo de las pestañas. Entre la tarjeta del recorrido y la ventana se lee, atenuado, «sabemos cuánto te queda.» (captura `10-recorrido-3.png`).
- **En el paso 1 del recorrido, entre la tarjeta y lo iluminado se ve el botón «Me cayó plata extra»**, atenuado pero legible (y = 322 a 407).
- **En el paso 1 de «Armá tu plan», el botón fuerte es «Guardar y agregar otra».** Va en azul oscuro. «Ya anoté todas», el que necesita quien tiene una sola deuda, es el claro de abajo (captura `17-wiz-paso1-lleno-completa.png`).
- **Tocar cualquier pestaña cierra el recorrido, no solo Hoy.** Es la misma línea de código. Solo probé Hoy con toques.

## Las capturas del medidor contra su texto

Miré `B-08`, `B-12`, `B-14`, `E-05`, `X1-despues…`, `X4-390x844…`, `R-bienvenida-ingles-390x844` y `G-390x844-*`. Corresponden a lo que describe, con tres excepciones:

- `R-bienvenida-ingles-390x844.png` contradice el texto: el botón «Español» se ve entero (punto 2).
- `B-08` muestra el logo y el saludo fuera de la pantalla, no debajo de la tarjeta (punto 4).
- `X4-390x844-al-tocar-listo.png` muestra un «Ya pagué» a la vista (punto 8).

También noté que `B-14` («paso 1 vacío» de la tester) muestra el formulario de tarjeta, no el de préstamo.

## Contra la sesión de la tester

- **«No vio el botón de saltar ni el de siguiente arriba».** Coincido con el medidor: en Chromium son grandes (246 × 50–52 px) y se pueden tocar. La medición no explica por qué no los vio. Lo que sí está medido: lo iluminado queda abajo y cortado por las pestañas en los pasos 1 y 3 a 320, y entre la tarjeta y la ventana hay otro botón legible.
- **«Tocó la pestaña Hoy y volvió a la misma pantalla».** Reproducido 3 de 3 veces. La pantalla queda igual que Hoy sin recorrido y el recorrido no vuelve.
- **«No sabía que se podía desplazar hasta que vio que «próximos pasos» estaba cortado».** Ese corte exacto sale a 390×844, no a 320 ni a 375. Su teléfono probablemente mide unos 390 px de ancho. Es una inferencia, no un dato.
- **«Bienvenida en inglés».** Si su teléfono es de 390×844, en Chromium «Español» se ve abajo sin desplazar. En Safari, con la barra del navegador, probablemente no. Esto no está medido; es lo que más cambia la lectura del medidor.
- **«Muchas cajas».** 9 cajas para su préstamo, en 2,4 a 2,6 pantallas, y lo primero que ve es el formulario de tarjeta.
- **Elegir camino.** Con su única deuda, ese paso no sale. Lo que ella vio tuvo que ser con datos de ejemplo o con otra persona. Wilmer lo sabrá.

## Cómo llegué aquí

- **Qué supuse.** Que el recorrido (b) es el del medidor (tester con renta, préstamo informal y teléfono en inglés), con sus mismos datos, para poder comparar número por número. Que tocar con toques reales en el centro de cada botón se parece más a un dedo que un clic por código. Que una palabra «se ve» solo si el navegador la pinta; por eso descarté el desplegable cerrado.
- **Qué pesé más.** Los hechos concretos que pidió la tarea (botones del recorrido, tocar Hoy, lo cortado, cajas, elegir camino, tabla) y los números que el medidor usa para sus totales. Pesé menos las diferencias de una palabra por el símbolo «(₡)»: es criterio, no error. A la persona A no la repetí entera; solo medí su paso 1 (es el mismo formulario de tarjeta) y sus dos hojas «Ya pagué». Los totales de A corregidos salen de restar lo medido, no de un recorrido completo.
- **Dónde tengo dudas.** Todo es Chromium en Linux, no Safari en iPhone. La duda más grande es el idioma a 390×844: en Chromium se ve, en Safari probablemente no, y no lo pude medir. Tampoco medí el teclado. Las decisiones siguen siendo un conteo con criterio (coincido con el suyo, pero otra persona podría contar la elección entre «Saltar» y «Siguiente» o entre «Guardar y agregar otra» y «Ya anoté todas»). No recalculé la lista de 19 términos; solo verifiqué los del paso 1 y los de elegir camino.
- **Sesgos posibles.** Entré a buscar errores, y eso empuja a darles más peso del que tienen. Por eso separé los errores que mueven números (el desplegable, el camino corto, el alto de las filas, el idioma a 390) de los de redacción (tapar contra sacar de pantalla, 11 contra 11,1 px). Usé los mismos datos inventados del medidor: si él eligió mal a la tester, yo heredé ese error.
