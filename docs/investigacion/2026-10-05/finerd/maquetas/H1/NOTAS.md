# H1 · G1 con cuatro cajitas, Deudas en carrusel y la dona más grande: notas de la maqueta

Copia: `scratchpad/maq-H1/app/` (sale de `maq-G1/app`, que sale de la v7.55; `app/` del repo no se tocó). Solo cambió `index.html`; `sw.js` y los demás archivos quedaron iguales (`verificar-maq.py H1`: tokens de `:root` iguales a la base, 0 nuevos; `I18N` 866 = 866 sin claves nuevas; sin `(?<`; la línea `const WEBP=` con el mismo md5). Capturas: `scratchpad/maq-H1/capturas/` (más `capturas-webkit/`). Parche contra la v7.55 sin la línea `const WEBP=`: `index.html.patch` (comprobado con `patch --dry-run`; aplicado a la base da exactamente la maqueta, `cmp` sin diferencias). Guiones y salidas: `scratchpad/maq-H1/guiones/` (`h-todo.sh` rehace y mide todo; no están en el repo).

## 1. Qué es (solo lo pedido)
Tres cosas, nada más. Los textos son los que ya existían (cero claves nuevas, 866 y 866).

**a) Hoy: cuatro cajitas en 2 × 2** en vez de las dos de G1, en este orden: `eb_hours`, `eb_until`, `eb_fund`, `eb_way`.

| Cajita | id | Número y línea de abajo | Al tocarla | `aria-label` |
|---|---|---|---|---|
| 1 | `hoursCard` | 1,935 h | `data-action="total"` (lo de «Ver deuda por deuda») | «Ver deuda por deuda» (`hours_open`) |
| 2 | `untilCard` | ₡41,292 · «Te quedan hasta el 24» | `data-action="until"` (lo de «Ver de dónde sale») | «Ver de dónde sale» (`until_open`) |
| 3 | `fundMini` | ₡1,800,000 · «2.2 meses de lo básico» (lo mismo que `#fundCard` en Tu plata) | `data-action="fund-log"` (la misma de esa fila) | «Ahorro de emergencia ₡1,800,000» |
| 4 | `wayMini` | 3 % (el `way_pct` de Progreso) | `data-action="way"` (el «door» de Progreso: hoja «Cuánto del camino llevás») | «Cuánto del camino llevás 3%» |

- Cada cajita es un `<button class="card mini">` entero con `aria-label`. Se quitaron «Ver deuda por deuda» y «Ver de dónde sale» de la vista. No se repite `fundCard`.
- **La flecha «›»** es el mismo carácter, tamaño (1,375 rem), color (`--accent`) y opacidad (.75) que `.door .chev`. La puse **arriba a la derecha, dentro del relleno de la cajita**. Por qué: (1) no le quita ancho al número ni al rótulo: a 360 px el número de ₡1,800,000 mide 109 px de los 112 útiles de la cajita, y con la flecha al lado (7 px más el aire) no cabría; (2) queda en la misma esquina en las cuatro, así que se lee como «toda la cajita es una puerta»; (3) es el lugar donde el ojo ya la busca en las filas (a la derecha). Al lado del número la habría tenido que mover cuando el número es largo o no existe (cajita 2 sin lo básico).
- **Normal** = las cajitas de G1 sin el enlace: relleno 20, espacio entre cajitas 12, número 22 px. **Compacta** (`body.h-compacta`): relleno 14 × 16, espacio 8, número 20 px, rótulo con interlineado 1,35 y 8 px de aire a la derecha para que no toque la flecha. Ninguna letra baja de 14 px y ningún botón de 44 px. La copia queda en normal.
- Casos de borde (probados): sin lo básico, la cajita 2 hace `ess` y dice «Anotá lo básico para ver cuánto te queda.»; con la deuda en ₡0, la cajita 1 deja de ser botón (antes tampoco traía enlace); con ahorro ₡0, la cajita 3 muestra ₡0 sin línea (ver §4); un ahorro de 11 o más caracteres baja el número a 18 px (13 o más, a 16 px) para que no se salga.

**b) Deudas arranca en carrusel** (`let dList=false`). El cambio a lista sigue igual («Ver todas en lista» y «Ver de a una»); recargar vuelve al carrusel.

**c) La dona de «Debés en total», más grande**, con dos variantes de etiquetas (`body.dona-adentro`). Aro de 280 px de diámetro a 390 (antes 150), trazo de 41 sobre un radio de afuera de 140 (29 %; antes 22 de 75, 29 %). Total del centro de 26 px (30 px con 9 caracteres o menos; antes 14 y 16); el mismo límite de 9 caracteres. % de 18 px (antes 14). Se mantienen los colores `--ring-*` sin cambiar, «Otras N», la regla del 8 %, la animación, «reducir movimiento», la tabla y el `aria-label`.

## 2. Archivo y líneas tocadas
Solo `app/index.html` de la copia. Líneas de la copia **sin** la línea `const WEBP=` (las del parche).
- **CSS de la dona:** 309 (`.ring-wrap` nuevo; `.ring` de 366 de ancho con `overflow:visible`; mostrar u ocultar `.ring-i` y `.ring-o.has-in` según `body.dona-adentro`), 311 (`@keyframes ringDraw`, de `0 420` a `0 800`: el aro ahora mide 751 de largo y con 420 el barrido dibujaba un pedazo de más; ver §3), 404 (`.ring-pct` a 18 px, `.ring-sub` a 17,5 px).
- **CSS de las cajitas:** 497–503 (reglas de G1 editadas en su lugar: `grid-row:span 3` en vez de 4, `position:relative`, `display:block` en rótulo, número y línea, `.mini .chev`, la variante `body.h-compacta`). Se quitó `.mini .door`, que ya no se usa.
- **`let dList=false`:** 1623.
- **`hoyCajitas(free,th,hasDebt)`:** 1627–1637 (función nueva antes de `vToday()`).
- **`vToday()`:** 1638; la llamada `hoyCajitas(...)` reemplaza el marcado de las dos cajitas, en 1654.
- **`shTotal()`:** 1740; el bloque del aro, de `let ring=''…` a `ring=\`<div class="ring-wrap"…`, en 1747–1757. El contraste se calcula ahí con los tokens del tema vigente (texto candidato: `--text`, `--ink`, `--card`, `--paper`, `--on-cta`, `--on-apricot`, `--on-green`; adentro solo si llega a 4,5:1).
- Sin cambios en la matemática, los datos, `sw.js` ni `:root`. Sin `(?<`. `esc()`: las cajitas no llevan texto del usuario; el `aria-label` va con `esc()`.

## 3. Medidas con números (Chromium; ninguna prueba del repo corrió)

**Los números del encargo, confirmados o corregidos** (G1, 390 × 844): `#untilCard` 475–709 (234 px), `.sub` termina en 613, barra en 764: **igual**. Sin el enlace cada cajita mide **159** px (158 + 1 de borde), no 158. Con el espacio de 12, las dos filas terminan en **805**, o sea **41 px** bajo la barra (el encargo decía 39). En G2 las cajitas empiezan en 630 (a 375 × 667, en 623): **igual**.

**Cajitas enteras sobre la barra** (criterio de `g-sinbajar.py`: el rectángulo entero queda por encima de `nav.tabs`; día y noche dan lo mismo; con G1 de referencia, que tiene 2)

| Variante | 390 × 844 (barra 764) | 390 × 664 (barra 584) | 375 × 667 (barra 587) |
|---|---|---|---|
| G1 (2 cajitas) | 2 de 2 | 0 de 2 | 0 de 2 |
| **H1 normal** | **2 de 4** (la fila de abajo asoma: 646–805) | 0 de 4 | 0 de 4 |
| **H1 compacta** | **4 de 4** (la fila de abajo, 614–746, termina 18 px sobre la barra) | 0 de 4 | 0 de 4 |

En las pantallas bajas se ve la fila de arriba cortada: 109 px (390 × 664) y 112 px (375 × 667) de los 159 (normal) o 131 (compacta); se ven el rótulo y el número, no la línea de abajo.

**El pago y «Ya pagué» siguen enteros sin bajar** en las tres pantallas, en las dos variantes, de día y de noche (36 de 36 combinaciones medidas: G1, G2 y las cuatro variantes × tres pantallas × día y noche; en H1 la cifra del pago va de 200 a 225 y «Ya pagué» de 260 a 312; en H2, «Ya pagué» de 430 a 482).

**La medición puede fallar:** con `--romper` (60 px de margen bajo cada rótulo) G1 pasa de 2 de 2 a 0 de 2 y H1 compacta de 4 de 4 a 2 de 4.

**Desbordes, letra y botones** (`h-desbordes.py`; 144 casos entre H1 y H2: 320, 360 y 390 × día y noche × español e inglés × Hoy normal y compacta, Deudas, Tu plata y la hoja de la dona afuera y adentro): **0 fallas**, 0 errores de consola. Letra más chica en las cajitas: 14 px; en la dona, con la escala del dibujo: 14,06 px (a 320). Cada cajita mide al menos 44 px de alto (131 la más baja). Con `--romper` (número de 70 px en las cajitas y dibujo de 520 px) da **48 fallas**. Los números largos (ahorros de ₡1,800,000 a ₡1,234,567,890) caben en 320, 360 y 390, en las dos variantes (`h-numeros.py`, 0 de 48 mal). El guion compartido `medir-maq.py H1` (18 casos): 0 desbordes y 0 errores; marca 6 «cortados» y es a propósito: son las tarjetas 2 y 3 del carrusel de Deudas, que están a la derecha dentro del contenedor que se desliza (igual que en E3 y G2). Con `--romper` da 8 fallas.

**Toques reales** (`h-acciones.py`, con `assert`): cada cajita abre exactamente la misma hoja que la función de su fila (el texto de la hoja es igual); Enter en una cajita enfocada la abre; el número y la línea de las cajitas 3 y 4 son los de Tu plata y Progreso; en inglés los rótulos y los `aria-label` salen bien; Deudas arranca en carrusel, un toque pasa a lista y otro vuelve, y recargar vuelve al carrusel.

**Dona: tamaño** (Chromium; el dibujo mide 364 px de ancho a 390 por la raya de 1 px de la hoja):

| Pantalla | Aro | Hueco | Total | % | Rótulo del centro |
|---|---|---|---|---|---|
| 390 | 278 px | 197 | 25,9 | 17,9 | 17,4 |
| 360 | 256 px | 181 | 23,7 | 16,4 | 16 |
| 320 | 225 px | 159 | 20,9 | 14,5 | 14,1 |

El mayor total que maneja el código (15 caracteres, «₡24,503,300,727») mide 192 de los 198 del hueco, la misma proporción que antes (103 de 106); en inglés con el rótulo en dos líneas, la esquina de la caja del rótulo roza el aro en 2 unidades, la tinta no. Visto en captura.

**Dona: contraste de cada pedazo** (relación de luminancia de WCAG; el mejor texto entre los tokens que ya existen; `h-contraste-calc2.py`, y la página decide igual, comprobado con los colores que el navegador pintó):

| Pedazo | Día: color | mejor texto | contraste | Noche: color | mejor texto | contraste |
|---|---|---|---|---|---|---|
| 1 `--ring-1` | #304DB5 | `--card` | **6,94** | #4F72E8 | `--text` | 3,80 |
| 2 `--ring-2` | #DC6E36 | `--text` | 4,26 | #D66A33 | `--ink` | 4,35 |
| 3 `--ring-3` | #0E9A7C | `--text` | 3,99 | #16997B | `--ink` | 4,28 |
| 4 `--ring-4` | #9B4F96 | `--card` | **5,01** | #B25CA8 | `--text` | 3,74 |
| 5 `--ring-5` | #B98510 | `--text` | 4,33 | #BA870F | `--ink` | **4,78** |
| 6 `--ring-6` | #C2578F | `--card` | 3,92 | #C95C94 | `--ink` | 3,97 |
| Otras (`--line`) | #9D9FAD | `--text` | **5,38** | #657084 | `--text` | 4,44 |

En negrita, los que llegan a 4,5:1 y por eso van **adentro**. Los demás van **afuera**. Con las 3 deudas del ejemplo: de día solo el 57 % (azul) queda adentro; de noche, ninguno (3,80, 4,35 y 4,28). Los 27 tokens de color juntos dan el mismo mejor texto que esos siete.

**Dona: geometría** (`h-dona.py`; 160 dibujos al azar de 2 a 9 deudas, día y noche, afuera y adentro, medidos con las cajas del dibujo): 0 etiquetas que choquen entre sí, 0 afuera que pisen el aro, 0 adentro que se salgan de su pedazo o del aro, 0 fuera del dibujo. **Pero el margen mínimo de un % adentro es de 1,1 unidades** (el aro mide 41 de grueso y «57%» mide 36): entra, pegado. Con `--romper` (% de 40 px y un gris fijo) da **164 fallas**, y el contraste cae a 1,1–2,1.

**Dona: animación.** Con «reducir movimiento»: 0 animaciones y los % salen enteros (opacidad 1). Sin él: 7 animaciones. El arreglo de `ringDraw` hacía falta: a media animación, con `0 420` el trazo queda `254,3 364,2`, que suma 618 y es menos que el aro (751), así que el patrón se repite y sale un pedazo azul de más (captura `guiones/barrido-viejo.png`); con `0 800` suma 770 y no se repite.

**WebKit** (Playwright, Linux, `capturas-webkit/`; el motor de Safari, no un iPhone): el botón con subcuadrícula se arma igual, las filas de las cajitas quedan alineadas, la flecha en su esquina, 0 errores propios (2 de CORS por abrir con `file://`, que G1 también da). Con la letra ancha de ese Linux, el rótulo 1 cae en tres líneas y el «57%» de adentro se sale por la orilla de adentro del aro y casi toca la otra: la letra del iPhone es más angosta, pero confirma que adentro va justo.

## 4. Lo que no cabe o no se pudo
- **Las cuatro enteras sin bajar:** solo la compacta a 390 × 844 (H1). La normal deja la fila de abajo cortada (41 px bajo la barra) y en 390 × 664 y 375 × 667 ninguna variante las muestra enteras.
- **Menos de 360 px:** las cajitas van en columna, como en G1 y E1 (a 320 serían de 94 px de ancho útil y el número de ₡1,8 millones no cabe). Son cuatro cajitas una debajo de otra; no probé un 2 × 2 a 320.
- **Línea de la cajita 3 sin ahorro:** la que la app muestra en Tu plata («Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.») no cabe en una cajita; con ₡0 la cajita queda con el número y sin línea. No inventé otra.
- **Línea de la cajita 4:** Progreso no muestra línea de abajo, así que no hay; queda aire bajo el «3%».
- **Dona adentro:** casi todos los % quedan afuera por el contraste (ver tabla); la variante «adentro» es, con los colores actuales, un híbrido. Los que sí van adentro entran apretados (1,1 unidades de margen mínimo).
- **Dona más grande dentro de la hoja:** la hoja deja 346 px útiles a 390 y el dibujo mide 366 (el aro de 280 más sitio para el «57%» a los lados). Lo resolví dejando que el dibujo se salga 10 px a cada lado dentro del relleno de la hoja (22 px); los % de los costados llegan a 13 px de la orilla de la pantalla.
- **Pruebas del repo, no corridas, que se tocan:** `achtest`, `hoytest`, `v725test`, `v727test`, `v729test`, `v734test` y `v751/r7-08` usan `#hoursCard` o `#untilCard` (ahora son botones, ya no `<section>` con puerta); `v727test` y `v729test` usan el anillo (tamaño, `.ring-pct`).
- `sw.js` no se subió (es una maqueta).

## 5. Preguntas para Wilmer
1. **Dona adentro:** con los colores `--ring-*` actuales, 9 de los 14 casos (7 pedazos × día y noche) no llegan a 4,5:1. ¿Lo dejamos como híbrido (los que llegan, adentro; los demás, afuera)? ¿O querés (a) todo afuera, (b) aceptar 3:1 para el % en negrita (todos pasan; el más bajo es 3,74), aunque WCAG lo permite solo desde 18,66 px en negrita y el nuestro mide 18 (14,5 a 320), o (c) tocar los `--ring-*` (no se tocaron: pediste que no)?
2. **Dona adentro, grosor:** el aro mide 41 y el «57%» 36. ¿Querés un aro más grueso para esa variante? El de finerd es mucho más grueso: medido a ojo en su captura inclinada, la banda ocupa cerca de la mitad del radio (unos 48 %); el encargo pidió 30 %.
3. **Tamaño del aro:** elegí 280 px (72 % de 390). Finerd ocupa 75–80 % (unos 293–312 px). Con los % afuera no cabe más sin achicar la letra. ¿Está bien 280?
4. **Lector de pantalla:** como pidió el encargo, las cajitas 1 y 2 dicen solo el enlace («Ver deuda por deuda»), sin el rótulo ni el número. ¿Lo dejamos así o «rótulo + número»?
5. **A menos de 360 px:** ¿cuatro cajitas en columna está bien, o querés 2 × 2 también ahí (rótulos de tres líneas)?
6. **Cajita 3 sin ahorro** (₡0 sin línea) y **cajita 4** (sin línea): ¿está bien así o querés una línea corta nueva (sería texto nuevo y hay que aprobarlo)?
7. **Normal o compacta:** lo que veo es que la compacta es la única que muestra las cuatro enteras (H1, 390 × 844) y la normal respira más. La decisión es tuya.

## 6. No comprobado en iPhone ni en Safari real
Todo se midió en Chromium (y una captura de control en WebKit de Playwright para Linux, que no es Safari ni usa la letra del iPhone). No comprobado en iPhone: la letra de San Francisco (más angosta que la de acá: cambia dónde se parten los rótulos y cuánto sobra en el aro), el botón con subcuadrícula en iOS 16, `overflow:visible` en el dibujo, `getComputedStyle` de las variables para el contraste y el toque con el dedo. «Ya probado» no significa «probado en el teléfono de Wilmer».
