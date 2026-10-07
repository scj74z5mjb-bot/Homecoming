# J · Hojas de deudas y pagos: notas de la maqueta

Copia: `scratchpad/maq-J/app/index.html` (sale de `maq-v757`, la v7.57 de `proto/l-cambiar` @ 10ded26; `app/` del repo no se tocó). Parche contra `maq-v757/index.sinwebp.html`: `index.html.patch` (`patch --dry-run` sin avisos; aplicado a la base da la copia exacta, `cmp` sin diferencias). Capturas: `scratchpad/maq-J/capturas/` (23 PNG a 390 × 844, 2x, reloj fijo 2026-10-05T15:00, `loadDemo('base')`). Imágenes comparativas: `imagenes/j-*.jpg` (7). Guiones de captura y medidas: `scratchpad/maq-J/guiones/` (no están en el repo).

## 1. Qué es (solo lo pedido)
Seis hojas: «Ya pagué» (`shPay`), «Pagos de este mes» (`shMonth`), editar una deuda (`shDebt`), su historial (`shHist`), «Me cayó plata extra» (`shExtra`) y el historial de pagos (`shPays`). Lo que está siempre puesto y lo que se prende con una clase en `<body>`:

**Siempre puesto**
- **Flechitas en la línea de 347 px** (a 390). En «Pagos de este mes» la fila pasó a dos líneas: arriba el nombre y la flechita (a 347), abajo «toca pagar el 5», el monto y la pastilla. La flechita ya no está pegada al nombre y no tapa la pastilla (la pastilla ocupa la segunda línea). El botón del nombre sigue abarcando toda la fila (cuadrícula secundaria): tocar el nombre, el día, el monto o la flechita abre la deuda; tocar la pastilla abre «Ya pagué» (probado con toques reales). En `shPays` las flechitas ya estaban a la derecha: se metieron 20 px. A menos de 390 px la fila va en tres líneas (nombre y flechita, día, monto y pastilla), como la regla de antes.
- **Cajitas 2 × 2** (el componente de H2: `.e1-duo` y `.mini`, mismo CSS, sin flechita porque no se tocan) en el historial de una deuda: «Pagaste en total», «Bajó la deuda», «Intereses» (o «Intereses y pólizas»), «Horas a casa» (en verde, como antes). «Pagos anotados» quedó como línea. «Sus datos» sigue como lista con «Cambiar». Fondo azul claro de la hoja (el mismo del recuadro de antes), no el blanco de las tarjetas de Hoy: sobre el papel de la hoja el blanco no se distinguía. Debajo de 360 px van en columna (la regla de H2).
- **«Cambiar» de «Sus datos»** medía 26 px de alto desde antes (el encargo pide botones de 44). Se llevó el toque a 44 px con margen negativo, sin mover nada. No lo pidieron; va aparte por si lo quieren afuera.

**Variantes (clase en `<body>`)**
- `hoja-franja`: el mismo dibujo de cada hoja, recortado en franja de 96 px arriba y con el borde de abajo que se desvanece. Solo las tres hojas que ya tienen dibujo: «Pagos de este mes» (calendario), historial de una deuda (sobre) y «Me cayó plata extra» (avioncito). «Ya pagué», editar y el historial de pagos no tienen dibujo y no se les puso.
- `menos-texto`: 17 textos más cortos (clave `px_`), en español y en inglés; ver la tabla. De 185 palabras a 133 en español (−28 %). La función `px(clave)` usa `px_<clave>` si la clase está puesta y existe; si no, el texto de siempre.
- `yp-alba`: las pastillas «Ya pagué» de «Pagos de este mes» en albaricoque (`--apricot` con `--on-apricot`, los mismos tokens del botón de Hoy).

No se tocó: `:root` (0 líneas con variables), el logo, la barra de pestañas, la matemática. Sin `(?<`. La línea `const WEBP=` es idéntica (md5). `esc()` sigue en todo lo que escribe la persona (probado con un nombre `<img onerror>` en las seis hojas: 0 elementos inyectados, 0 ejecuciones).

## 2. Líneas tocadas
Líneas de la copia sin la línea `const WEBP=` (las del parche; 74 líneas cambiadas en total).
- **CSS:** 443–472 (bloque nuevo que reemplaza la regla vieja de `#payList` a menos de 389 px): flechitas (20 px de relleno derecho en `#paysList` y `#payList`), fila de dos líneas `.mrow`, `yp-alba`, `hoja-franja`, `.e1-duo` y `.mini`, `.sh-duo`, `.dvh` y «Cambiar».
- **Diccionario:** 543–548 (español) y 947–952 (inglés): un comentario y 17 claves `px_` en cada uno.
- **`px()`:** 1351, antes de `t()`.
- **`shMonth()`:** 1645 (una sola línea): marcado de la fila (`mrow`, `nm`, `chev` en vez de `chev-in`), `class="card-art fr"`, `px('rem_hint')`.
- **`shPay()`:** 2129–2130 y 2133 (cuatro textos con `px()`). **`shExtra()`:** 2146–2147 y 2150 (dibujo con `fr`, tres textos con `px()`).
- **`shHist()`:** 2158 (filas), 2160–2162 (la caja de datos con la tasa supuesta, el título y la línea del saldo) y 2164 (totales): dibujo con `fr` y recorte propio (`--fy:36%`), sin «Tu deuda» ni el saldo con `px()`, cajitas en lugar del recuadro de totales, textos de las filas y de la tasa supuesta.
- **`shDebt()`:** 2560 y 2562 (tres textos). Manejador `dtype`: 2899 (la etiqueta del día cambia igual al elegir otro tipo).
- `shPays()` no cambió de código: solo el CSS de la flechita. Sin cambios en datos, `sw.js` ni `:root`.

## 3. Medidas (Chromium; ninguna prueba del repo corrió)
1. **Sin desborde horizontal:** 6 hojas × (390 y 320) × variantes apagadas y las tres prendidas × español, más inglés a 320, más un caso de estrés a 320 (nombre de 40 letras y montos de 12 cifras): **0 fallas** en 36 casos de la tabla y 6 de estrés. **La medida puede fallar:** con `--romper` (cada fila y campo con 480 px de ancho mínimo) da **36 casos con desborde**.
2. **Flechitas a 390 (donde termina la flecha dibujada, medida con un rango sobre el texto, no solo la caja):** «Pagos de este mes» 347 / 347 / 347; historial de pagos 347 × 5. En «Pagos de este mes», a 360 y 320, la misma distancia al borde (317 y 277). **Falla en la base:** `maq-v757` da 124,1 / 28,7 / 75,9 en «Pagos de este mes» y 367 × 5 en el historial de pagos. Ojo: una primera versión mía medía la caja y daba 347 con la flecha dibujada a la izquierda de la caja; se corrigió con `justify-self:end` y la medida pasó a mirar la flecha dibujada.
3. **Consola:** 0 errores en todas las corridas.
4. **Diccionario:** 17 claves `px_` en español y 17 en inglés, mismos marcadores (`{principal}`, `{name}`, `{hours}`, `{rate}`, `{cost}`), todas con su clave de hoy. **La medida puede fallar:** con una clave quitada del inglés, una solo en español y un marcador cambiado, avisa de las tres.
5. **Letra y botones** (no estaba en la lista, pero es del encargo): ninguna letra bajo 14 px; ningún botón bajo 44 px en las seis hojas, a 390 y 320, con y sin variantes. En la base: «Cambiar» a 26 px (arreglado).
6. **Altura de la hoja** (alto del contenido, 390 × 844; la hoja se corta a 90 % y se baja): 

   | Hoja | antes | después | franja | menos texto | todo |
   |---|---|---|---|---|---|
   | Ya pagué | 663 | 663 | 663 | 638 | 638 |
   | Pagos de este mes | 556 | 566 | 633 | 541 | 607 |
   | Editar deuda | 661 | 661 | 661 | 636 | 636 |
   | Historial de una deuda | 757 | 786 | 890 | 750 | 829 |
   | Me cayó plata extra | 586 | 586 | 690 | 561 | 639 |
   | Historial de pagos | 472 | 472 | 472 | 472 | 472 |

   La franja suma entre 67 y 104 px: empuja los campos hacia abajo (lo que ya decía la recomendación del inventario). Las cajitas suman 29 px al historial; `menos-texto` lo baja.
7. **Casos de borde del historial** (390, 360 y 320; 12 casos): con pólizas (la etiqueta «Intereses y pólizas» da dos líneas a 360 y las cajitas quedan parejas), sin salario («— h»), deuda sin pagos (sin cajitas, el texto de siempre) y deuda en cero. 0 desbordes, 0 errores.
8. **Pastilla que se toca:** en el centro de la pastilla, `elementFromPoint` da la pastilla (no el botón del nombre) y el toque abre «Ya pagué».

## 4. Tabla de textos (`menos-texto`; cada uno con clave `px_` en español e inglés)

| Pantalla | Texto de hoy | Propuesto (es) | (en) | Por qué |
|---|---|---|---|---|
| Ya pagué | Anotá lo que ya pagaste. Homecoming nunca mueve plata. | Homecoming nunca mueve plata, solo anota. | Homecoming never moves money, it only records. | El título ya dice «Ya pagué». Se queda lo que la persona necesita saber: que no mueve plata. |
| Ya pagué | Monto total pagado | Total pagado | Total paid | «Monto» sobra. |
| Ya pagué (tarjeta, préstamo) | Tu comprobante los muestra. Solo el resto baja la deuda y trae horas a casa. | Están en tu comprobante. Solo el resto baja la deuda. | They're on your receipt. Only the rest lowers the debt. | «Trae horas a casa» ya lo dice el recuadro azul de abajo, con el número. Se queda dónde mirar los intereses y que no bajan la deuda. |
| Ya pagué (cuotas) | Una compra a cuotas no cobra intereses: todo lo que pagás baja lo que debés. | Sin intereses: todo lo que pagás baja la deuda. | No interest: everything you pay lowers the debt. | Mismo mensaje, 9 palabras en vez de 15. |
| Ya pagué y plata extra (recuadro) | Bajan ₡140,000 de Tarjeta BAC. Eso son 17 horas a casa. | Bajan ₡140,000 de Tarjeta BAC: 17 h a casa. | ₡140,000 comes off Tarjeta BAC: 17 h home. | «Eso son» y «horas» sobran; el número lleva «h». |
| Pagos de este mes | Agrega a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses) y otro el día que te pagan. Si cambiás tus deudas, tocalo otra vez. | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día que te pagan. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. | El botón de arriba ya dice «Recordármelos en el calendario». Se acorta, no se borra: dice qué agrega y que hay que repetirlo si cambian las deudas. |
| Me cayó plata extra | Para un pago extra que ya hiciste. Guardar plata para lo básico también es una decisión válida. | Pago extra que ya hiciste. Guardar para lo básico también vale. | Extra payment you already made. Keeping it for essentials is fine too. | Se queda que es para algo ya hecho y que guardar también está bien (la postura de la app). |
| Me cayó plata extra | Tu plan sugiere Tarjeta BAC: con esa terminás antes. | Te sugiero Tarjeta BAC: terminás antes. | I suggest Tarjeta BAC: you finish sooner. | Usa «Te sugiero», como decidió v7.35. |
| Historial de una deuda | TU DEUDA (rótulo arriba del nombre) | *(quitado)* | *(quitado)* | El nombre ya es el título y la hoja se abre desde esa deuda. Sin reemplazo. |
| Historial de una deuda | Hoy todavía debés ₡620,000. | *(quitado)* | *(quitado)* | «Saldo ₡620,000» está dos líneas más abajo en «Sus datos». Solo cuando hay saldo: «Esta deuda ya está en cero» y «Ya la quitaste de tu plan…» se quedan. |
| Historial de una deuda (solo si la tasa es supuesta) | Supuse un 36 % de interés al año. Si sabés tu tasa, cambiala en Deudas. | Supuse 36 % al año. Si sabés tu tasa, tocá «Cambiar». | I assumed 36% a year. If you know your rate, tap "Change". | El botón «Cambiar» está en la caja de arriba. La tasa supuesta se sigue diciendo. |
| Historial de una deuda (filas) | A la deuda ₡123,000 · intereses ₡17,000 (y «… intereses y pólizas …») | Bajó ₡123,000 · intereses ₡17,000 (y «… intereses y pólizas …») | Lowered ₡123,000 · interest ₡17,000 (and "… interest and insurance …") | Dos palabras menos por fila; dice qué pasó con la deuda. |
| Historial de una deuda (fila de pago extra) | Pago extra: todo fue a la deuda | Pago extra: todo a la deuda | Extra payment: all to the debt | Una palabra menos. |
| Editar una deuda | Día que toca pagar (1–31) | Día que toca pagar | Day the payment is due | Cabe en una línea: antes se partía en dos y descuadraba la fila de abajo. El rango se quita porque el campo ya lo corrige a 1–31. No se cambió a «día de pago»: se confunde con el día que te pagan. |
| Editar una deuda (cuotas) | Pagás lo mismo cada mes hasta que se acaba. Si cobra intereses, es Préstamo. | Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo. | You pay the same each month until it ends. With interest, it's a Loan. | Una palabra menos; la regla de qué tipo elegir se queda. |
| Editar una deuda (cuotas) | Anotala acá solo si no viene en el pago de tu tarjeta. | Anotala solo si no viene en el pago de tu tarjeta. | Add it only if it's not in your card payment. | Evita contarla dos veces: se queda. Solo sale «acá». |
| Historial de pagos | (sin texto: título y filas) | *(sin cambios)* | — | No hay nada que quitar: título, fecha, monto y horas por fila. Solo cambia la flechita. |

**Lo que se dejó como está y por qué:** los botones («Anotar el pago», «Anotar el pago extra», «Guardar», «Quitar de mi plan», «Recordármelos en el calendario»), las etiquetas de los campos, los mensajes de error y de pago mayor que el saldo, y los títulos de las hojas.

## 5. Lo que no se pudo / límites
- **El recorte en franja funciona con los dibujos de paisaje y a medias con los de objetos.** Las hojas usan un calendario, un sobre y un avioncito sobre libros: el calendario con la ventana y el avioncito se ven bien; el sobre queda cortado por la mitad (estrella, tapa y sello; el resto no entra en 96 px). Se eligió el recorte a ojo (`--fy:36%` para el sobre, 35 % para los otros). Un dibujo de paisaje se recorta mejor que un objeto.
- **«Ya pagué» casi no ahorra texto:** es sobre todo campos. De 4 bloques de texto se acortan 4, pero la hoja baja 25 px (una línea). No se le agregó ninguna cajita al recuadro «Bajan ₡140,000…»: no estaba pedido (va como pregunta).
- **El historial de pagos no tiene qué cortar** (ver la tabla).
- **Cajitas a menos de 360 px:** van en columna (4 apiladas, unos 340 px). Probado a 320 y 360 sin desborde; no probé un 2 × 2 a 320.
- **Pruebas del repo no corridas.** Tocan lo que cambia (marcado o textos con `menos-texto`): `v725test` (`#payList .row-btn`, `.amt`), `v751/r2-04` (`#payList .row-btn .name small`; sigue existiendo dentro del botón del nombre), `hoytest`, `journey`, `nametest`, `v729test`, `v734test`, `v751/en-03-t1`, `v751/r10-08`. La mayoría busca textos que solo cambian con `menos-texto`; con todo apagado el marcado cambia en «Pagos de este mes» (`.chev-in` → `.chev`, `.nm`) y en el recuadro de totales del historial.
- **`sw.js` no se subió** (es una maqueta).
- Las flechitas de las filas en las hojas quedaron con el estilo de hoy (gris, chicas). No se les dio el estilo de las puertas (azul, más grandes): no estaba pedido.

## 6. Preguntas para Wilmer
1. **¿Las flechitas de las filas de las hojas, como las de las puertas?** Hoy son un «›» gris y chico; ahora están a la derecha, pero se ven poco. Las de las puertas y cajitas de Hoy son azules y más grandes («para que el usuario lo tome»). Recomiendo igualarlas.
2. **«Pagos de este mes» en dos líneas:** ¿sirve? Cuesta unos 10 px de alto en total y deja nombre y flechita en una línea y el pago en otra. La otra forma sería una línea con la flechita entre el monto y la pastilla, pero ahí no queda en 347.
3. **Franja en las hojas:** el calendario y el avioncito se ven bien; el sobre no. Suma entre 67 y 104 px y empuja los campos. Recomiendo dejar el dibujo chico, que es lo que ya recomendaba el inventario, salvo que quieras la franja solo en «Pagos de este mes», donde se ve mejor.
4. **¿Se quitan «TU DEUDA» y «Hoy todavía debés…» del historial de una deuda?** Con `menos-texto` salen porque el nombre es el título y el saldo está en «Sus datos». Si la hoja de una deuda quitada o en cero se abre desde Progreso, «TU DEUDA» sí daba contexto.
5. **¿Se quita «(1–31)» de «Día que toca pagar»?** Cabe en una línea y se alinean los dos campos.
6. **«Cambiar» a 44 px de alto:** incluido sin que lo pidieran, porque el encargo exige botones de 44. ¿Lo dejamos?
7. **Cajita en el recuadro de «Ya pagué»** («Baja la deuda ₡140,000 | Horas a casa 17 h»): no se hizo porque no estaba en el encargo de J. ¿La probamos?

## 7. No comprobado en iPhone ni en Safari real
Todo se midió en Chromium (Playwright de Python, `/opt/pw-browsers/chromium-1194`); sin WebKit. No comprobado en iPhone ni en Safari real: la cuadrícula secundaria (`subgrid`) de la fila de «Pagos de este mes» y de las cajitas (Safari 16 en adelante; en iOS 15 la fila y las cajitas se desarmarían), el recorte y el desvanecido con `mask-image` (se usan las dos formas, con y sin prefijo), `object-fit:cover` en el dibujo, la letra de San Francisco (más angosta: cambia dónde se parten los textos), el toque con el dedo en la pastilla sobre el botón del nombre, y que la franja se vea igual con el dibujo de noche en el teléfono (de noche se miró una captura en Chromium).

## Revisión independiente (7 oct)
Revisor: `revisor-entrega`, dentro del workflow wf_39ad580a-62c; guiones en `scratchpad/rev-J/`. **No bloquea nada.** Midió con su propio guion: flechitas, desbordes, letra, botones, `esc()` y el parche, y coincide. Lo que hay que decir o arreglar:
- **`subgrid` sin respaldo.** Sin `subgrid` (Safari 15), la flechita de «Pagos de este mes» queda tapada por la pastilla y «Préstamo Popular» toca el monto. Antes de pasar a `app/` hay que poner un `@supports not (grid-template-rows:subgrid)`.
- **Las cajitas no son idénticas a las de Hoy.** Llevan fondo `--accent-soft`, relleno de 14 × 16 y `span 2`. Hoy las tiene blancas, con relleno de 20. **Pregunta para Wilmer:** ¿iguales a Hoy?
- **La tasa supuesta pierde «de interés»** en `menos-texto`: queda «Supuse 36 % al año». En inglés, «17 h home» suena raro. **Pregunta para Wilmer.**
- **Faltaba decir:** no comprobado en el visor de claude.ai. Skills: ninguno aplicaba (HTML en una copia).
