# Cola de Revisión, fila por fila · 30 nov 2026, 2:55 p. m. CR

**Al día a las 4:40 p. m.:** K229 (559464d5), K228 (5434c1c3) y K235 (20f66bb4) quedaron construidas y pasan a Revisión: K229 y K235 a Revisión 3, K228 a Revisión 2 en high. Se abre K236, el hallazgo H1 de Revisión 2, que frena. Antes, a las 3:52 p. m.: K235 pasa a frenar (decisión de la directora por K063) y espera el arreglo del Constructor. Antes, a las 3:51 p. m.: K206 quedó hecha con el informe de Revisión 3 y sale de la tabla; su hueco va a K235. Antes, a las 3:38 p. m.: P177 quedó hecha con el informe de la Revisión de siempre y sale de la tabla; sus detalles van a K234, que no frena. Antes, a las 3:37 p. m.: Wil votó las tres tarjetas de K229 y la de K228; las dos vuelven al Constructor. Antes, a las 3:33 p. m.: K203 quedó hecha con el informe de Revisión 3 y sale de la tabla; sus dos detalles van a K231. Antes, a las 3:28 p. m.: K233 pasa a ser la lista entera de pruebas viejas del 29 nov. Antes, a las 3:23 p. m.: K229 quedó construida (b8f33dcb) y espera tres tarjetas de Wil antes de ir a Revisión. Se abre K233, que frena la corrida y espera el arreglo del Constructor. Antes, a las 3:17 p. m.: K211 quedó hecha con el informe de Revisión 3 y sale de la tabla. Sus huecos de prueba van a K232, que no frena. Antes, a las 3:14 p. m.: K213 quedó hecha con el informe de Revisión 3 y sale de la tabla. Sus cuatro detalles van a K231, que no frena y no espera Revisión. Antes, a las 3:12 p. m.: se suma K230 (bf8201f4), que va con P205. Antes, a las 3:08 p. m.: P177 y P205 ya estaban construidas, en 9027bdda y 321ceefe, y las toma la Revisión de siempre. Antes, a las 3:04 p. m.: K227 (2:59 p. m.) y K221 (3:00 p. m.) quedaron hechas. K228 y K229 ya se midieron y pasaron a tarjeta de Wil (3:03 p. m.). Las cuatro salen de la tabla. Antes, a las 2:56 p. m.: la directora abrió Revisión 3 con K213, K206, K211, P206, P207 y K203, y le pidió al Constructor que construya P177 y P205 antes de la corrida si nada las frena.

Sale de `docs/PENDIENTES.md` (rama claude/tablero, commit 7c872402) y de `2026-11-30-bloquean-beta-prueba.md`. Hay 36 filas que esperan un informe de Revisión, de 55 abiertas. K216 sale nombrada en la cola, pero es de Kimi y no cuenta.

Columnas:
- **¿Frena?** Sale del archivo de lo que frena.
- **¿Matemática?** Dice «xhigh» o «high» solo donde la fila o la directora lo pide. «Toca cifras» es lectura de Tablero.
- **¿Quién la revisa hoy?** El hilo que nombra la fila. «Ninguno» quiere decir que la fila dice «Revisión» sin nombrar hilo, o «el revisor».
- **¿Construida?** «Sí» lleva el commit que nombra la nota. «Espera» quiere decir que todavía falta construirla, o que falta otro paso antes.

## Frenan la subida (29)

### Construidas y listas para revisar (5)

| Fila | Qué es | ¿Matemática? | ¿Quién la revisa hoy? | ¿Construida? |
|---|---|---|---|---|
| K207 | Con dos o más deudas y sin respuesta, el paso 2 no avisa hasta saber; incluye owedAll | Sí, xhigh con referencia aparte | Revisión 2 (empezó a las 2:37 p. m.) | Sí, ccc89828 |
| P196 | La hoja «Lo básico», para que se entienda cuánto queda | Sí, high (con el sí de Wil) | Revisión 2 | Sí, 6ae8ce60 |
| K175 | Pruebas que contestan «De otro lado» antes del pago extra, y la cuenta de ysi_azar contra modelo.py | Sí, high | Revisión 2 | Sí, 759e9486 |
| P206 | «Lo que te queda» con texto sencillo, partes (1) y (2) | No | Revisión 3 (desde las 2:55 p. m.) | Sí, 0eb8a11f, 725b26bb y 03f2a6b5 |
| P207 | Frases que no se entienden a la primera, parte (1) y dos commits | No | Revisión 3 (desde las 2:55 p. m.) | Sí, 027156df y cabad6cd |

### Esperan construcción (3)

| Fila | Qué es | ¿Matemática? | ¿Quién la revisa hoy? | ¿Construida? |
|---|---|---|---|---|
| P205 | La caja de «No se pudo guardar», con sus dos textos | No | Revisión de siempre (desde las 3:07 p. m.) | Sí, 321ceefe (la fila estaba vieja) |
| K230 | descargaaviso.cjs lee las dos líneas de la caja de P205 | No | Revisión de siempre, con P205 | Sí, bf8201f4 |
| K233 | Las pruebas viejas de la corrida del 29 nov, la lista entera (35 filas; empezó con cuatro pruebas Python rojas) | No | Ninguno todavía | Espera el arreglo del Constructor |
| K235 | La cajita «Apartá al mes» de la hoja «Gastos del año», sin prueba (hueco de K206) | Toca cifras (es una prueba) | Revisión 3 | Sí, 20f66bb4 |
| K229 | La frase de la planilla, con el ajuste de los tres votos de Wil | No | Revisión 3 | Sí, 559464d5 |
| K228 | Pólizas al comparar órdenes («de intereses y pólizas») | Sí, high con referencia aparte | Revisión 2 | Sí, 5434c1c3 |
| K236 | H1: «Terminás todo este mes.» con una fila que no termina la deuda | Toca cifras | Revisión 2, después tarjeta | No hace falta construir todavía |
| P194 | La fecha al pie de la política, que se pone el día que salga la beta | No | Ninguno | Espera la fecha de la beta |

### Esperan la corrida de cierre (11)

Las 11 tienen commits viejos. La nota dice que, después de la corrida, cada fila pasa por Revisión 2, por Wil si hay voto y por Kimi si hay un arreglo.

| Fila | Qué es | ¿Matemática? |
|---|---|---|
| K123 | «El saldo baja dos veces» | Toca cifras |
| K147 | «En 5 deudas» cuenta una deuda en ₡0 | Toca cifras |
| K148 | Una cajita vacía del álbum dice «Terminaste» | No |
| K149 | El paso 1 del recorrido de Tu plata, con «No alcanza» | No |
| K150 | «Cuando pagués, tocá aquí» cuando todo ya está pagado | No |
| K151 | «Toca pagar el 5» cuando el 5 ya pasó | No |
| K152 | «Todas mis deudas» queda a media frase | No |
| K153 | «¿Y si…?» en dólares arranca con montos en colones | Toca cifras |
| K154 | En el ejemplo «cuotas», «Entradas y salidas» no suma | Toca cifras |
| K155 | «Te quedan ₡1,600,000» contra «No alcanza» | Toca cifras |
| K157 | Los bajos de la galería que no fueron a la lista «después» | No |

### Esperan otro paso antes, sin revisor nombrado (2)

| Fila | Qué es | ¿Quién la revisa hoy? | Antes falta |
|---|---|---|---|
| K204 | La galería entera a 440 px, de día y de noche, antes de Fable | Ninguno («el revisor») | La corrida de cierre |
| K156 | Subir el caché de sw.js justo antes de publicar | Ninguno | Todo lo demás |

## No frenan la subida (7)

| Fila | Qué es | ¿Quién la revisa hoy? | ¿Construida? |
|---|---|---|---|
| K209 | color.py con dcol_t_onb | Revisión 2 | Sí, cb789d84 |
| K210 | Las claves viejas de k5-extra | Revisión 2 | Sí, 71978d7d |
| K212 | El arnés de v782 al día | Revisión 2 | Sí, 4c416f78 |
| K222 | Menores de K179 manera 1. Revisar conv4 después de la corrida; el `to` espera a la directora | Revisión 2 | Espera |
| K217 | Huecos de la prueba de K188 | Revisión de siempre | No hace falta construir: es revisar |
| K223 | v782 con los logros encendidos (tanda 13). Puede no hacer falta, porque al unir se queda la versión del Constructor | Revisión de siempre, al final | No hace falta construir |
| K226 | t70-c01 y mutantes.py de v770 | Revisión de siempre, al final | Sí, fed152d3 |

## Los tres números

1. **Frenan y no tienen revisor asignado: 5.** Son P177, P205, P194, K204 y K156. A las 11 de la corrida no las cuento aquí, porque su nota ya nombra a Revisión 2 para después de la corrida.
2. **De esas 5, son matemática: 0.**
3. **Podría tomarlas hoy un tercer hilo sin pisar a los otros dos: 6 que frenan, u 8 si también toma matemática en high.** Esto es lectura de Tablero. Ninguna de las 5 sin revisor se puede revisar hoy, porque esperan construcción, la corrida o el final. Lo que sí está construido y espera turno, sin tocar lo que cada hilo tiene en la mano, es esto:
   - De la cola de Revisión 2, que hoy está con K207 y después K227: K213, K206 y K211. Si un tercero también toma matemática en high, se suman P196 y K175.
   - De la cola de la Revisión de siempre, que hoy sigue con K221 y después hace K228 y K229 en xhigh: P206, P207 y K203.
   - Fuera de la cuenta, porque no frenan: K209, K210, K212, K217, K223 y K226 también están listas para un tercero.

Lo que no sé: si dos revisores pueden ver P196 y P206 por separado. Las dos tocan la hoja de lo básico, así que pueden pisarse en la misma pantalla. Si la directora las quiere en un solo hilo, el número 3 baja a 5 (o a 7 con matemática).
