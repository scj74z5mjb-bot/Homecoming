# M1 · Inventario de texto por pantalla (Homecoming v7.50, `app/index.html`)

Medido el 2026-09-30 (reloj fijo), tema claro, español. Dos personas: **«base»** (el botón «Ver con datos de ejemplo») y **«nueva»** (bienvenida → 3 preguntas → Hoy, con ₡350.000 de deuda, ₡40.000 al mes y ₡500.000 de salario, sin nombre). Dos tamaños: 390×844 (iPhone 13/14) y 320×568 (iPhone SE 1). 206 pantallas medidas, 8.054 textos, cero errores de consola. Esta ronda solo mide; no propone cómo reescribir.

Se compara todo contra la única observación real: `docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`.

## 1. Qué mide cada número

- **Palabras:** pedazos separados por espacio en los textos que están en pantalla (títulos, párrafos, botones, filas, etiquetas). Un número («₡40,000») cuenta 1; «‹ Atrás» cuenta 2. No cuenta lo que está en imágenes (stickers) ni lo escondido (`display:none`).
- **Visibles sin desplazar:** las palabras cuya línea cae dentro de la pantalla al abrir (sin bajar, sin teclado). En las hojas, dentro de la parte de la hoja que se ve. Las palabras que están en cajas con su propio desplazamiento (la lista de logros) se cuentan visibles solo si están dentro de la caja.
- **Pantallas de alto:** alto total de la página ÷ alto de la pantalla. En las hojas, alto del contenido de la hoja ÷ alto de la pantalla.
- **Palabras por pantalla (densidad):** palabras ÷ pantallas de alto.
- **Bloques:** párrafos (`p`, `h1`–`h4`, `label`, eyebrow) + tarjetas (`.card`, `.focus-card`, `.wz-opt`, `.result`, `.brk`…) + filas (`.row-btn`, `.wz-row`, `.runway`, `.step`, `.ach-row`…). Se dan los tres sumandos.
- **Botones:** `button`, `.btn`, `[role=button]`, enlaces y `summary` visibles. No cuenta los 3 del encabezado ni las 4 pestañas (están en todas las pantallas). Las dos tarjetas de «elegir camino» se tocan pero son `role=radio`: no están contadas.
- **Campos:** cajas de escribir (`input`, `select`), sin casillas.
- **px:** `getComputedStyle(...).fontSize` real de cada texto. «<14 px» y «<16 px»: palabras en textos de ese tamaño.
- **Gris:** letra oscura sobre fondo claro, sin color (saturación < 0,25) y con menos contraste que el texto principal (#252B3A) sobre ese mismo fondo. En la práctica es el token `--muted` (#53596A): 6,6:1 contra 13,3:1 del texto principal. Los botones azules y los enlaces azules no cuentan como gris. Todo pasa el 4,5:1 de AA; ninguna palabra medida quedó por debajo.
- **Recorrido:** se mide la tarjeta (`#tour`) y, aparte, la pantalla que queda detrás, oscurecida pero legible («detrás»).

## 2. Resumen en números

1. **Primer uso, persona nueva (390 px):** las 6 pantallas de la bienvenida suman **276 palabras y 16 botones**; al entrar, Hoy trae **177 palabras** más las **100** de las 4 tarjetas del recorrido: **553 palabras antes de hacer nada**. Los 6 consejos de las otras tres pestañas suman 143 más.
2. **Las 4 pestañas juntas:** 975 palabras (persona nueva) y 1.092 (datos de ejemplo). Ninguna cabe en una pantalla: Hoy ocupa 2,1 pantallas a 390 y **3,7 a 320**; Tu plata 2,4 / 4,2; Progreso 2,2 / 3,4.
3. **Tamaño de letra:** de 6.191 palabras medidas en las 52 pantallas de «base» (390 px), **49 % está por debajo de 14 px y 93 % por debajo de 16 px**. Solo títulos, números grandes y botones llegan a 16 px o más. El tamaño más usado es **13 px (37 % de las palabras)**: `.hint`, `small`, los subtítulos de las filas. Le sigue 15 px (32 %): `.body`, `.lead`. Hay 196 palabras a **11 px** (las cajitas «homecoming No. NN» del álbum) y 543 a 12 px (eyebrows, «Falta…» de los logros).
4. **Color:** **62 % de las palabras son grises** (#53596A). El texto principal (#252B3A) es solo el 25 %. En Hoy con datos de ejemplo, 105 de 159 palabras son grises y 57 miden menos de 14 px.
5. **Progreso es la pantalla más pesada de la app:** 453 palabras y 33 botones con los datos de ejemplo (4 pantallas de alto a 320, y solo 15 palabras visibles al abrir porque el tarrito ocupa la primera pantalla). Con los otros escenarios de ejemplo sube a **514–566 palabras, 41–48 botones y 5,1–6,1 pantallas a 320** (13–20 filas de historial). Aun para la persona nueva sin un solo pago: **467 palabras**, la pantalla más densa de todas (212 palabras por pantalla de alto), 324 de ellas a menos de 14 px; el álbum de 26 cajitas aporta 158.
6. **Elegir camino (paso 4 de Armá tu plan, datos de ejemplo):** 164 palabras en 1,4 pantallas (2,3 a 320), 120 grises (73 %). Con los datos «base», **las dos tarjetas dicen exactamente lo mismo** («Primera en caer: Tarjeta BAC, en 5 meses…», «Terminás todo en 41 meses…», «Intereses: ₡4,125,247, unas 492 horas…»: 27 palabras repetidas) y el cuadro azul dice «Con tus deudas, los dos caminos dan lo mismo… Elegí cualquiera.» La hoja «¿Qué es?» de cada camino agrega **130–131 palabras** y es la hoja más densa de la app (191–200 palabras por pantalla), con un párrafo de 46 palabras a 13 px («Cómo sugiero: …»). Una persona con una sola deuda (como la beta tester) **nunca ve este paso**: el asistente lo salta.
7. **Armá tu plan (datos de ejemplo), pantalla por pantalla:** 51 → 135 → 84 → 57 → 164 → 88 palabras. La pantalla 2 («Tus deudas») tiene **5 campos, 1 casilla, 12 botones y 19 bloques**, 76 de sus 135 palabras a 13 px (cinco pistas de ayuda de 10 a 22 palabras). Es la de «muchas cajas».
8. **Recorrido de Hoy a 320 px:** la tarjeta mide 314–340 px de los 568 de alto (**55–60 % de la pantalla**), lo iluminado queda abajo y cortado («121 h» se ve a la mitad) y detrás siguen legibles 35–63 palabras oscurecidas. Los botones «Saltar» y «Siguiente» están dentro de la tarjeta, a mitad de pantalla, no arriba.
9. **Bienvenida:** 56 palabras y 5 botones. A 320×568 **el selector «Español | English» no se ve sin desplazar** (queda a 748 px de alto; tampoco «Ver con datos de ejemplo» ni la frase de privacidad). A 390×844 sí se ve, pero es lo último, a 15 px, debajo de dos botones. Con el teléfono en inglés la app arranca en inglés (`navigator.language`).
10. **Las 3 preguntas:** 27, 36 y 68 palabras. La tercera («¿Cuánto te llega al mes?») duplica a las otras: 34 de sus 68 palabras están en una pista de 13 px («Si te pagan por quincena, sumá las dos…»). La palabra «mínimos» **no aparece en ninguna de las 3 preguntas**; «plan» aparece antes de que exista plan: en la bienvenida («Tu ritmo. Tu plan.») y en la pista de la pregunta 2 («Tu plan empieza con este número.»).
11. **Repetición:** 64 frases de 4+ palabras salen en más de una pantalla. «¿Cómo funciona esta pantalla?» está en 9; los nombres y pistas de los 26 logros salen 6–7 veces cada uno (Progreso más las hojas del sticker).
12. **Ajustes:** 316 palabras, 24 botones, 6 campos, 2,8 pantallas (4,5 a 320). **«Hasta que te paguen»:** 115 palabras en 0,6 pantallas, la hoja más densa después de las de camino (183 por pantalla).
13. **Marco fijo en cada pestaña:** encabezado (1 palabra, 3 botones) y pestañas (5 palabras a 13 px, 4 botones).

## 3. Las pantallas que la beta tester señaló (★), una por una

Para cada una: qué midió, qué dijo ella, y si lo que pasó es de su caso (sin salario, renta, deuda informal, +60 años, anteojos) o general.

### ★ Bienvenida en inglés
- 56 palabras (33 visibles a 320), 5 botones: «Empezar», «Ver con datos de ejemplo», «Ya uso Homecoming en otro teléfono», «Español», «English». El idioma sale del idioma del teléfono.
- El selector de idioma es lo último de la página: a 320×568 está fuera de la pantalla (748 px); a 390×844 está a 747 px de 844, debajo de dos botones, a 15 px.
- **General**, no de su caso: cualquier teléfono en inglés arranca igual, y el selector está donde nadie mira primero. Ella no leyó la pantalla; esto no lo mide el inventario.

### ★ Las 3 preguntas
- Pregunta 1: 27 palabras (título 29,6 px + pista de 15 px de 17 palabras + «Monto (₡)» + «Siguiente»). Pregunta 2: 36. Pregunta 3: 68 (más la pista de quincena a 13 px, 30 palabras; con el aviso de error, 74).
- Los textos exactos: «¿Cuánto debés en total?» / «Sumá tarjetas, préstamos, todo. Un número aproximado sirve; después lo podés separar por deuda.»; «¿Cuánto pagás al mes, en total, a tus deudas?» / «Sumá lo que pagás de tarjetas y préstamos en un mes normal. Tu plan empieza con este número.»; «¿Cuánto te llega al mes?» / «Tu salario neto: lo que te depositan después de las cargas sociales. Con esto sabemos cuánto vale una hora de tu trabajo.» + «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»
- Ella no entendió «los mínimos» ni «el plan». Dato: «mínimos» no está en las 3 preguntas (aparece por primera vez en Deudas y en Armá tu plan); «plan» sí, dos veces antes de que exista. La confusión con los mínimos tuvo que venir de una pantalla posterior o de la explicación en voz.
- **De su caso:** la pregunta 3 habla de «salario neto», «cargas sociales», «quincena», «negocio»; no menciona renta ni pensión. **General:** la pregunta 3 tiene el doble de palabras que las otras dos y la mitad a 13 px gris.

### ★ Hoy con el recorrido
- Hoy (persona nueva): 177 palabras, 21 bloques, 10 botones, 2,1 pantallas (3,7 a 320). Visibles al abrir: 82 a 390, **35 a 320** (solo «Hola», la fecha, «¿Cómo funciona esta pantalla?» y la tarjeta «Lo que sigue»). Lo que no se ve: «Tu deuda en horas de tu vida», «Tus próximos pasos» (3 pasos, 47 palabras), «Hasta que te paguen», «Pagos de este mes» y su pista de 33 palabras a 13 px.
- Las 4 tarjetas del recorrido: 27, 23, 24, 26 palabras; 2 botones cada una. A 320 la tarjeta tapa 55–60 % de la pantalla; lo iluminado queda abajo y cortado.
- Ella leyó el primer paso y luego lo de abajo; no vio «Saltar» ni «Siguiente»; no sabía que se podía desplazar. Dato: los dos botones están dentro de la tarjeta, arriba; detrás de la tarjeta quedan 35–63 palabras legibles aunque oscurecidas, y la tarjeta iluminada aparece cortada abajo. Eso da qué leer fuera de la tarjeta y no muestra que haya más abajo.
- **General.** No depende de su perfil.

### ★ Los consejos de cada pestaña
- Deudas: 2 tarjetas (20 y 29 palabras con datos de ejemplo; 20 y 25 con una sola deuda: «Tu plan» y «Probá sin miedo»). Tu plata: 35 y 23 (30 y 23). Progreso: 25 y 19 («Tu tarrito», «Si te equivocaste»; para la persona nueva, «Tu álbum», 20).
- Detrás de cada tarjeta, la pestaña completa: 129–467 palabras según la pestaña. En Progreso, la primera tarjeta ilumina el tarrito y detrás se ven solo 13 palabras a 320.
- Ella no los entendió. El inventario dice que cada tarjeta es corta (19–35 palabras) pero llega encima de una pantalla de 129 a 467 palabras que todavía no se leyó. **General.**

### ★ Armá tu plan («muchas cajas»)
- Pantalla 1: 51 palabras, 2 botones. Pantalla 2 (datos de ejemplo, «Deuda 4»): 135 palabras, 5 campos, 1 casilla, 12 botones, 19 bloques, 1,7 pantallas (2,6 a 320), 76 palabras a 13 px. Para la persona nueva sin deudas anotadas: 114 palabras, 6 botones, 5 campos. Pantalla 3: 84 (60 nueva). Pantalla 4: 57 (60). Pantalla 5 (camino): 164; la persona con una deuda no la ve. Resultado: 88 (49 con una deuda).
- «Muchas cajas» es medible: 5 campos + 1 casilla + un selector de 2 + «¿Dónde la encuentro?» desplegable + la lista de deudas ya anotadas con «Quitar» en cada una, en una sola pantalla. **General.**

### ★ Elegir camino
- 164 palabras, 12 bloques, 4 botones (+2 tarjetas tocables), 1,4 pantallas; 120 grises. A 320: 81 visibles de 164, 2,3 pantallas.
- Con los datos de ejemplo las dos opciones muestran las mismas tres líneas (27 palabras duplicadas) y la app dice «Elegí cualquiera». Las hojas «¿Qué es?» suman 130–131 palabras cada una, con un párrafo de 46 palabras a 13 px.
- **General** en cuanto al volumen. **Ojo:** la beta tester, con una deuda, no habría llegado a este paso desde sus propios datos; lo vio con los datos ficticios que Wilmer cargó.

### ★ Progreso (la tabla de pagos)
- Datos de ejemplo «base»: 453 palabras, 46 bloques, 33 botones, 2,6 pantallas (4,0 a 320), 5 filas de historial. Al abrir se ven 55 palabras (15 a 320). 292 palabras a menos de 14 px (64 %).
- Con «cards», «small», «house», «tight» o «split»: 514–566 palabras, 41–48 botones, 13–20 filas, 5,1–6,1 pantallas a 320. Cada fila del historial es un botón con 3 textos (nombre, fecha a 13 px, horas a 13 px).
- «Tuvo que desplazarse muchísimo»: medido, 4 a 6 pantallas de alto a 320. **General**, y más grave con los ejemplos que no son «base».

## 4. Lo que el inventario sí dice y lo que no

- **Sí dice** dónde está el volumen: Progreso (453–566), Ajustes (316), Tu plata (202–259), Deudas (129–221), Hoy (159–177), elegir camino (149–164), las hojas de camino (121–131) y «Hasta que te paguen» (115). Y que la letra chica (13 px) y el gris (#53596A) cargan con la mitad y casi dos tercios de las palabras.
- **Sí dice** que a 320 px casi nada cabe: Hoy muestra 35 de 177 palabras al abrir; Progreso 15 de 453.
- **No dice** cuánto de ese texto sobra ni cuál confunde: eso es de la siguiente ronda. Tampoco mide lo que la persona no leyó.
- **No mide** iPhone real: es Chromium con los mismos px de CSS. Safari puede partir líneas distinto (cambia «pantallas de alto» unas décimas, no las palabras). El tamaño de letra del sistema (Dynamic Type) no se aplicó.

## 5. Tablas

Debajo, las tablas completas: por persona ordenadas de más a menos palabras, las 10 más densas a 390 y a 320, el recorrido paso por paso, Progreso por escenario, tamaños de letra, colores y frases repetidas.


### Datos de ejemplo «base» · ordenada de más a menos palabras (390×844; entre paréntesis, 320×568)

| ★ | Pantalla | Palabras | Visibles sin desplazar 390 (320) | Pantallas de alto 390 (320) | Palabras por pantalla | Bloques (párr.+tarj.+filas) | Botones | Campos | <14 px | <16 px | Gris |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ★ | Progreso con el ejemplo «small» (20 pagos) | 566 | 59 (21) | 3.9 (6.1) | 144 | 61 (9+4+48) | 48 | 0 | 332 | 559 | 316 |
| ★ | Progreso con el ejemplo «cards» (18 pagos) | 559 | 59 (24) | 3.8 (5.9) | 148 | 59 (9+4+46) | 46 | 0 | 331 | 552 | 315 |
| ★ | Progreso con el ejemplo «house» (20 pagos) | 543 | 60 (21) | 3.9 (6.0) | 138 | 61 (9+4+48) | 48 | 0 | 332 | 536 | 316 |
| ★ | Progreso con el ejemplo «tight» (13 pagos) | 520 | 60 (19) | 3.3 (5.1) | 156 | 54 (9+4+41) | 41 | 0 | 317 | 513 | 301 |
| ★ | Progreso con el ejemplo «split» (13 pagos) | 514 | 58 (21) | 3.3 (5.1) | 154 | 54 (9+4+41) | 41 | 0 | 316 | 507 | 300 |
| ★ | Progreso · recorrido 1 de 2 · Tu tarrito | 478 (25 tarjeta + 453 detrás) | 68 (38) | 2.8 (4.3) | 172 | 2 (solo tarjeta) | 35 | 0 | 295 | — | 297 |
| ★ | Progreso · recorrido 2 de 2 · Si te equivocaste | 472 (19 tarjeta + 453 detrás) | 88 (64) | 2.6 (4.0) | 179 | 2 (solo tarjeta) | 35 | 0 | 295 | — | 290 |
| ★ | Progreso | 453 | 55 (15) | 2.6 (4.0) | 172 | 46 (9+4+33) | 33 | 0 | 292 | 446 | 276 |
|  | Ajustes (engranaje) («Ajustes») | 316 | 64 (22) | 2.8 (4.5) | 112 | 26 (20+0+6) | 24 | 6 | 214 | 275 | 221 |
|  | Tu plata · recorrido 1 de 2 · Lo que te queda | 294 (35 tarjeta + 259 detrás) | 120 (75) | 3.0 (5.3) | 97 | 2 (solo tarjeta) | 15 | 0 | 76 | — | 212 |
|  | Tu plata · recorrido 2 de 2 · Cuando te pagan | 282 (23 tarjeta + 259 detrás) | 137 (88) | 3.0 (5.0) | 95 | 2 (solo tarjeta) | 15 | 0 | 76 | — | 201 |
|  | Tu plata | 259 | 97 (54) | 3.0 (5.0) | 88 | 37 (22+6+9) | 13 | 1 | 73 | 239 | 183 |
|  | Deudas · recorrido 2 de 2 · A cuál le toca primero | 250 (29 tarjeta + 221 detrás) | 153 (96) | 2.3 (4.0) | 107 | 2 (solo tarjeta) | 18 | 0 | 101 | — | 180 |
|  | Deudas · recorrido 1 de 2 · Tu plan | 241 (20 tarjeta + 221 detrás) | 137 (74) | 2.3 (4.0) | 103 | 2 (solo tarjeta) | 18 | 0 | 101 | — | 174 |
|  | Deudas | 221 | 92 (35) | 2.3 (4.0) | 94 | 24 (14+4+6) | 16 | 0 | 98 | 191 | 158 |
| ★ | Hoy · recorrido 3 de 4 · Hasta que te paguen | 189 (30 tarjeta + 159 detrás) | 109 (77) | 2.0 (3.4) | 95 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 129 |
| ★ | Hoy · recorrido 1 de 4 · Tu deuda, en horas | 186 (27 tarjeta + 159 detrás) | 102 (82) | 2.0 (3.4) | 93 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 126 |
| ★ | Hoy · recorrido 4 de 4 · Tu plan está en Deudas | 185 (26 tarjeta + 159 detrás) | 105 (73) | 2.0 (3.4) | 93 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 124 |
| ★ | Hoy · recorrido 2 de 4 · Cuando pagués, tocá aquí | 182 (23 tarjeta + 159 detrás) | 97 (56) | 2.0 (3.4) | 91 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 122 |
| ★ | Armá tu plan · pantalla 5 («Paso 4 de 4 · Cómo pagar · ¿Cuál deuda querés terminar primero?») | 164 | 137 (81) | 1.4 (2.3) | 116 | 12 (9+3+0) | 4 | 0 | 26 | 145 | 120 |
| ★ | Hoy | 159 | 70 (40) | 2.0 (3.4) | 80 | 21 (11+5+5) | 10 | 0 | 57 | 130 | 105 |
| ★ | Armá tu plan · pantalla 2 («Paso 1 de 4 · Tus deudas · Deuda 4») | 135 | 76 (42) | 1.7 (2.6) | 79 | 19 (15+1+3) | 12 | 5 | 76 | 126 | 84 |
| ★ | Elegir camino → ¿Qué es? Avalancha («La más cara primero») | 131 | 131 (107) | 0.7 (1.2) | 193 | 7 (7+0+0) | 1 | 0 | 47 | 126 | 117 |
| ★ | Elegir camino → ¿Qué es? Bola de nieve («La más pequeña primero») | 130 | 130 (106) | 0.7 (1.2) | 191 | 7 (7+0+0) | 1 | 0 | 49 | 125 | 116 |
|  | Hoy → Hasta que te paguen («Te quedan ₡41,292») | 115 | 115 (66) | 0.6 (1.2) | 183 | 13 (6+1+6) | 5 | 0 | 60 | 112 | 77 |
|  | Deudas → Debés en total («Lo que debés, deuda por deuda») | 90 | 90 (39) | 0.8 (1.4) | 107 | 7 (4+0+3) | 3 | 0 | 56 | 77 | 66 |
| ★ | Armá tu plan · pantalla 6 («Tu plan · Así arrancás») | 88 | 62 (25) | 1.4 (2.2) | 65 | 15 (7+2+6) | 3 | 0 | 18 | 83 | 56 |
| ★ | Armá tu plan · pantalla 3 («Paso 2 de 4 · Tu pago al mes · ¿Cuánto más podés pagar cada mes, además de esos ₡435,500?») | 84 | 84 (70) | 1.1 (1.6) | 80 | 7 (6+1+0) | 3 | 1 | 36 | 73 | 53 |
|  | Gastos básicos («Tus gastos básicos») | 79 | 79 (79) | 0.5 (0.9) | 149 | 5 (5+0+0) | 1 | 1 | 60 | 75 | 71 |
|  | Deudas → una deuda (datos + historial) («Tarjeta BAC») | 77 | 77 (44) | 0.8 (1.4) | 92 | 17 (4+2+11) | 1 | 0 | 30 | 75 | 29 |
|  | ¿Y si…? (sin trabajo) («¿Y si…?») | 67 | 67 (67) | 0.6 (0.9) | 110 | 3 (2+1+0) | 4 | 0 | 7 | 65 | 18 |
|  | Tu plata → movimientos del ahorro («Entradas y salidas») | 59 | 59 (53) | 0.7 (1.1) | 82 | 8 (2+0+6) | 1 | 0 | 37 | 53 | 37 |
| ★ | Armá tu plan · pantalla 4 («Paso 3 de 4 · Tu ahorro · ¿Cuánto apartás al mes para imprevistos?») | 57 | 57 (56) | 1.0 (1.3) | 57 | 6 (5+1+0) | 2 | 1 | 7 | 50 | 37 |
|  | ¿Y si…? (aumento) («¿Y si…?») | 51 | 51 (51) | 0.6 (0.9) | 80 | 4 (3+1+0) | 4 | 1 | 7 | 49 | 17 |
| ★ | Armá tu plan · pantalla 1 («Armá tu plan · Vamos paso a paso») | 51 | 51 (48) | 1.0 (1.4) | 51 | 5 (5+0+0) | 2 | 0 | 12 | 44 | 44 |
|  | Hoy → Ya pagué («Registrar el pago») | 46 | 46 (44) | 0.7 (1.1) | 62 | 7 (6+1+0) | 1 | 3 | 24 | 41 | 24 |
|  | Deudas → ¿Y si…? (plata extra) («¿Y si…?») | 46 | 46 (46) | 0.6 (0.9) | 72 | 4 (3+1+0) | 4 | 1 | 7 | 44 | 16 |
|  | ¿Y si…? (gasto sorpresa) («¿Y si…?») | 45 | 45 (45) | 0.6 (0.9) | 70 | 4 (3+1+0) | 4 | 1 | 7 | 43 | 19 |
|  | Hoy → Me cayó plata extra («Registrar un pago extra») | 42 | 42 (39) | 0.6 (1.0) | 66 | 6 (6+0+0) | 1 | 3 | 29 | 35 | 29 |
|  | Tu plata → un gasto del año («Marchamo») | 40 | 40 (40) | 0.5 (0.8) | 77 | 9 (4+1+4) | 2 | 0 | 11 | 36 | 21 |
|  | Ajustes → clave de rescate («Tu clave de rescate») | 40 | 40 (40) | 0.5 (0.8) | 77 | 3 (3+0+0) | 2 | 0 | 0 | 31 | 31 |
|  | Deudas → Cambiar mi pago («Cuánto pago al mes») | 29 | 29 (29) | 0.4 (0.6) | 76 | 4 (4+0+0) | 1 | 1 | 15 | 19 | 15 |
|  | Deuda → Cambiar («Deuda») | 23 | 23 (19) | 0.7 (1.1) | 33 | 7 (7+0+0) | 4 | 5 | 0 | 17 | 1 |
|  | Progreso → cajita vacía («Un año al día») | 23 | 23 (23) | 0.5 (0.7) | 43 | 5 (4+1+0) | 1 | 0 | 11 | 15 | 18 |
|  | Gasto del año → editar («Gasto anual») | 21 | 21 (21) | 0.6 (0.9) | 36 | 5 (5+0+0) | 4 | 3 | 0 | 14 | 3 |
|  | Deudas → + Agregar deuda («Nueva deuda») | 20 | 20 (20) | 0.6 (1.0) | 32 | 7 (7+0+0) | 3 | 5 | 0 | 17 | 1 |
|  | Tu plata → + Agregar gasto del año («Gasto anual») | 17 | 17 (17) | 0.5 (0.8) | 33 | 5 (5+0+0) | 3 | 3 | 0 | 14 | 3 |
|  | Ajustes → confirmar clave («Confirmá tu clave») | 14 | 14 (14) | 0.3 (0.5) | 44 | 2 (2+0+0) | 1 | 1 | 0 | 10 | 10 |
|  | Progreso → sticker ganado («Primer pago anotado») | 13 | 13 (13) | 0.6 (0.9) | 21 | 4 (3+1+0) | 1 | 0 | 9 | 9 | 9 |
|  | Tu plata → Usar el ahorro («Usé mi ahorro») | 12 | 12 (12) | 0.3 (0.5) | 34 | 3 (3+0+0) | 1 | 1 | 7 | 8 | 7 |
|  | Bienvenida/Ajustes → Conectar otro teléfono («Traer tus datos») | 9 | 9 (9) | 0.3 (0.5) | 28 | 2 (2+0+0) | 1 | 1 | 0 | 5 | 0 |
|  | Tu plata → Agregar al ahorro («Agregué a mi ahorro») | 6 | 6 (6) | 0.3 (0.5) | 19 | 2 (2+0+0) | 1 | 1 | 0 | 1 | 0 |

### Persona recién llegada · ordenada de más a menos palabras (390×844; entre paréntesis, 320×568)

| ★ | Pantalla | Palabras | Visibles sin desplazar 390 (320) | Pantallas de alto 390 (320) | Palabras por pantalla | Bloques (párr.+tarj.+filas) | Botones | Campos | <14 px | <16 px | Gris |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ★ | Progreso · recorrido 1 de 2 · Tu tarrito (persona nueva) | 492 (25 tarjeta + 467 detrás) | 66 (38) | 2.3 (3.7) | 210 | 2 (solo tarjeta) | 29 | 0 | 327 | — | 316 |
| ★ | Progreso · recorrido 2 de 2 · Tu álbum (persona nueva) | 487 (20 tarjeta + 467 detrás) | 121 (85) | 2.2 (3.4) | 221 | 2 (solo tarjeta) | 29 | 0 | 327 | — | 311 |
| ★ | Progreso (persona nueva) | 467 | 53 (15) | 2.2 (3.4) | 212 | 42 (10+4+28) | 27 | 0 | 324 | 460 | 295 |
|  | Ajustes (engranaje) («Ajustes») (persona nueva) | 314 | 64 (22) | 2.8 (4.5) | 113 | 26 (20+0+6) | 24 | 6 | 212 | 273 | 219 |
|  | Tu plata · recorrido 1 de 2 · Lo que te queda (persona nueva) | 232 (30 tarjeta + 202 detrás) | 113 (61) | 2.6 (4.5) | 90 | 2 (solo tarjeta) | 11 | 0 | 56 | — | 179 |
|  | Tu plata · recorrido 2 de 2 · Cuando te pagan (persona nueva) | 225 (23 tarjeta + 202 detrás) | 126 (81) | 2.4 (4.2) | 93 | 2 (solo tarjeta) | 11 | 0 | 56 | — | 173 |
| ★ | Hoy · recorrido 1 de 4 · Tu deuda, en horas (persona nueva) | 204 (27 tarjeta + 177 detrás) | 121 (83) | 2.1 (3.7) | 95 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 137 |
| ★ | Hoy · recorrido 4 de 4 · Tu plan está en Deudas (persona nueva) | 203 (26 tarjeta + 177 detrás) | 131 (89) | 2.1 (3.7) | 95 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 135 |
|  | Tu plata (persona nueva) | 202 | 95 (48) | 2.4 (4.2) | 83 | 28 (19+6+3) | 9 | 1 | 53 | 174 | 155 |
| ★ | Hoy · recorrido 3 de 4 · Hasta que te paguen (persona nueva) | 201 (24 tarjeta + 177 detrás) | 129 (87) | 2.1 (3.7) | 94 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 134 |
| ★ | Hoy · recorrido 2 de 4 · Cuando pagués, tocá aquí (persona nueva) | 200 (23 tarjeta + 177 detrás) | 109 (58) | 2.1 (3.7) | 93 | 2 (solo tarjeta) | 12 | 0 | 60 | — | 133 |
| ★ | Hoy (persona nueva) | 177 | 82 (35) | 2.1 (3.7) | 83 | 21 (11+5+5) | 10 | 0 | 57 | 139 | 116 |
|  | Deudas · recorrido 2 de 2 · Probá sin miedo (persona nueva) | 154 (25 tarjeta + 129 detrás) | 102 (83) | 1.8 (3.0) | 84 | 2 (solo tarjeta) | 13 | 0 | 32 | — | 106 |
|  | Deudas · recorrido 1 de 2 · Tu plan (persona nueva) | 149 (20 tarjeta + 129 detrás) | 97 (72) | 1.8 (3.0) | 81 | 2 (solo tarjeta) | 13 | 0 | 32 | — | 102 |
| ★ | Armá tu plan · elegir camino (variante con 2 deudas) («Paso 4 de 4 · Cómo pagar · ¿Cuál deuda querés terminar primero?») (persona nueva) | 149 | 127 (80) | 1.4 (2.2) | 108 | 12 (9+3+0) | 4 | 0 | 26 | 130 | 105 |
|  | Deudas (persona nueva) | 129 | 82 (39) | 1.8 (3.0) | 70 | 18 (13+4+1) | 11 | 0 | 29 | 108 | 86 |
| ★ | Armá tu plan · pantalla 2 con una deuda anotada («Paso 1 de 4 · Tus deudas · Deuda 2») (persona nueva) | 125 | 72 (48) | 1.6 (2.4) | 79 | 17 (15+1+1) | 8 | 5 | 76 | 116 | 84 |
| ★ | Deudas → ¿Qué es? Avalancha («La más cara primero») (persona nueva) | 122 | 122 (121) | 0.6 (1.1) | 200 | 6 (6+0+0) | 1 | 0 | 47 | 117 | 117 |
| ★ | Deudas → ¿Qué es? Bola de nieve («La más pequeña primero») (persona nueva) | 121 | 121 (120) | 0.6 (1.1) | 198 | 6 (6+0+0) | 1 | 0 | 49 | 116 | 116 |
| ★ | Armá tu plan · pantalla 2 (sin deudas anotadas) («Paso 1 de 4 · Tus deudas · Deuda 1») (persona nueva) | 114 | 97 (40) | 1.4 (2.2) | 79 | 14 (14+0+0) | 6 | 5 | 69 | 105 | 77 |
|  | Hoy → Anotar gastos básicos («Tus gastos básicos») (persona nueva) | 79 | 79 (79) | 0.5 (0.9) | 149 | 5 (5+0+0) | 1 | 1 | 60 | 75 | 71 |
| ★ | Pregunta 3 de 3 con el aviso de error | 74 | 74 (74) | 1.0 (1.3) | 74 | 6 (6+0+0) | 2 | 1 | 34 | 66 | 56 |
| ★ | Armá tu plan · pantalla 3 después de escribir («Paso 2 de 4 · Tu pago al mes · ¿Cuánto más podés pagar cada mes, además de esos ₡40,000?») (persona nueva) | 73 | 73 (59) | 1.0 (1.6) | 72 | 7 (6+1+0) | 3 | 1 | 29 | 62 | 42 |
| ★ | Armá tu plan · resultado (variante con 2 deudas) («Tu plan · Así arrancás») (persona nueva) | 70 | 67 (25) | 1.2 (1.9) | 56 | 13 (6+2+5) | 3 | 0 | 13 | 65 | 43 |
| ★ | Pregunta 3 de 3 (salario) | 68 | 68 (68) | 1.0 (1.3) | 68 | 5 (5+0+0) | 2 | 1 | 34 | 60 | 56 |
| ★ | Tus horas (antes de entrar) | 67 | 67 (52) | 1.0 (1.5) | 67 | 4 (4+0+0) | 2 | 0 | 36 | 64 | 62 |
| ★ | Armá tu plan · pantalla 3 («Paso 2 de 4 · Tu pago al mes · ¿Cuánto más podés pagar cada mes, además de esos ₡40,000?») (persona nueva) | 60 | 60 (59) | 1.0 (1.4) | 60 | 5 (5+0+0) | 3 | 1 | 29 | 49 | 42 |
| ★ | Armá tu plan · pantalla 4 («Paso 3 de 4 · Tu ahorro · ¿Cuánto apartás al mes para imprevistos?») (persona nueva) | 60 | 60 (59) | 1.0 (1.4) | 60 | 5 (4+1+0) | 2 | 1 | 7 | 53 | 37 |
| ★ | Armá tu plan · pantalla 4 después de escribir («Paso 3 de 4 · Tu ahorro · ¿Cuánto apartás al mes para imprevistos?») (persona nueva) | 60 | 60 (59) | 1.0 (1.4) | 60 | 5 (4+1+0) | 2 | 1 | 7 | 53 | 37 |
| ★ | Bienvenida | 56 | 56 (33) | 1.2 (1.7) | 48 | 5 (5+0+0) | 5 | 0 | 13 | 40 | 39 |
|  | Hoy → Ya pagué («Registrar el pago») (persona nueva) | 51 | 51 (42) | 0.8 (1.1) | 67 | 8 (7+1+0) | 1 | 4 | 24 | 46 | 24 |
|  | ¿Y si…? (aumento) («¿Y si…?») (persona nueva) | 51 | 51 (51) | 0.6 (0.9) | 80 | 4 (3+1+0) | 4 | 1 | 7 | 49 | 17 |
| ★ | Armá tu plan · pantalla 1 («Armá tu plan · Vamos paso a paso») (persona nueva) | 51 | 51 (48) | 1.0 (1.4) | 51 | 5 (5+0+0) | 2 | 0 | 12 | 44 | 44 |
|  | ¿Y si…? (gasto sorpresa) («¿Y si…?») (persona nueva) | 50 | 50 (50) | 0.6 (0.9) | 78 | 4 (3+1+0) | 4 | 1 | 7 | 48 | 19 |
| ★ | Armá tu plan · resultado (una deuda: salta el camino) («Tu plan · Así arrancás») (persona nueva) | 49 | 49 (25) | 1.1 (1.7) | 45 | 11 (5+2+4) | 3 | 0 | 12 | 44 | 25 |
|  | Deudas → ¿Y si…? (plata extra) («¿Y si…?») (persona nueva) | 47 | 47 (47) | 0.6 (0.9) | 73 | 4 (3+1+0) | 4 | 1 | 7 | 45 | 16 |
|  | Deudas → Debés en total («Lo que debés, deuda por deuda») (persona nueva) | 44 | 44 (44) | 0.4 (0.6) | 122 | 4 (3+0+1) | 1 | 0 | 26 | 31 | 26 |
|  | Hoy → Me cayó plata extra («Registrar un pago extra») (persona nueva) | 43 | 43 (40) | 0.6 (1.0) | 67 | 6 (6+0+0) | 1 | 3 | 30 | 36 | 30 |
|  | Deudas → la deuda (datos + historial) («Todas mis deudas») (persona nueva) | 42 | 42 (42) | 0.5 (0.8) | 82 | 11 (5+1+5) | 1 | 0 | 12 | 39 | 19 |
| ★ | Pregunta 2 de 3 (pago) | 36 | 36 (36) | 1.0 (1.1) | 36 | 4 (4+0+0) | 2 | 1 | 4 | 26 | 22 |
|  | ¿Y si…? (sin trabajo) («¿Y si…?») (persona nueva) | 32 | 32 (32) | 0.5 (0.7) | 64 | 3 (2+1+0) | 4 | 0 | 7 | 30 | 18 |
|  | Deudas → Cambiar mi pago («Cuánto pago al mes») (persona nueva) | 29 | 29 (29) | 0.4 (0.6) | 76 | 4 (4+0+0) | 1 | 1 | 15 | 19 | 15 |
| ★ | Pregunta 1 de 3 (deuda) | 27 | 27 (27) | 1.0 (1.1) | 27 | 4 (4+0+0) | 2 | 1 | 4 | 22 | 18 |
|  | Deuda → Cambiar («Deuda») (persona nueva) | 27 | 27 (22) | 0.8 (1.2) | 33 | 8 (8+0+0) | 4 | 6 | 0 | 21 | 1 |
| ★ | Bienvenida · tu nombre | 22 | 22 (22) | 1.0 (1.1) | 22 | 3 (3+0+0) | 3 | 1 | 0 | 14 | 9 |
|  | Deudas → + Agregar deuda («Nueva deuda») (persona nueva) | 20 | 20 (20) | 0.6 (1.0) | 32 | 7 (7+0+0) | 3 | 5 | 0 | 17 | 1 |
|  | Tu plata → + Agregar gasto del año («Gasto anual») (persona nueva) | 17 | 17 (17) | 0.5 (0.8) | 33 | 5 (5+0+0) | 3 | 3 | 0 | 14 | 3 |
|  | Progreso → cajita vacía («Tu plan armado») (persona nueva) | 16 | 16 (16) | 0.5 (0.7) | 31 | 4 (3+1+0) | 1 | 0 | 9 | 9 | 12 |
|  | Tu plata → Usar el ahorro («Usé mi ahorro») (persona nueva) | 12 | 12 (12) | 0.3 (0.5) | 34 | 3 (3+0+0) | 1 | 1 | 7 | 8 | 7 |
|  | Bienvenida → Conectar otro teléfono («Traer tus datos») | 9 | 9 (9) | 0.3 (0.5) | 28 | 2 (2+0+0) | 1 | 1 | 0 | 5 | 0 |
|  | Tu plata → Agregar al ahorro («Agregué a mi ahorro») (persona nueva) | 6 | 6 (6) | 0.3 (0.5) | 19 | 2 (2+0+0) | 1 | 1 | 0 | 1 | 0 |

### Las 10 pantallas más densas (palabras por pantalla de alto, 390×844; sin los pasos del recorrido, que se miden aparte)

| # | ★ | Pantalla | Persona | Palabras | Pantallas de alto | Palabras por pantalla | Visibles sin desplazar |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | ★ | Progreso | nueva | 467 | 2.20 | 212 | 53 |
| 2 | ★ | Deudas → ¿Qué es? Avalancha («La más cara primero») | nueva | 122 | 0.61 | 200 | 122 |
| 3 | ★ | Deudas → ¿Qué es? Bola de nieve («La más pequeña primero») | nueva | 121 | 0.61 | 198 | 121 |
| 4 | ★ | Elegir camino → ¿Qué es? Avalancha («La más cara primero») | base | 131 | 0.68 | 193 | 131 |
| 5 | ★ | Elegir camino → ¿Qué es? Bola de nieve («La más pequeña primero») | base | 130 | 0.68 | 191 | 130 |
| 6 |  | Hoy → Hasta que te paguen («Te quedan ₡41,292») | base | 115 | 0.63 | 182 | 115 |
| 7 | ★ | Progreso | base | 453 | 2.64 | 172 | 55 |
| 8 | ★ | Progreso con el ejemplo «tight» (13 pagos) | base | 520 | 3.33 | 156 | 60 |
| 9 | ★ | Progreso con el ejemplo «split» (13 pagos) | base | 514 | 3.33 | 154 | 58 |
| 10 |  | Gastos básicos («Tus gastos básicos») | base | 79 | 0.53 | 149 | 79 |

### Las 10 pantallas más densas a 320×568

| # | ★ | Pantalla | Persona | Palabras | Pantallas de alto | Palabras por pantalla | Visibles sin desplazar |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | ★ | Progreso | nueva | 467 | 3.42 | 136 | 15 |
| 2 | ★ | Deudas → ¿Qué es? Avalancha («La más cara primero») | nueva | 122 | 1.07 | 114 | 121 |
| 3 | ★ | Deudas → ¿Qué es? Bola de nieve («La más pequeña primero») | nueva | 121 | 1.07 | 113 | 120 |
| 4 | ★ | Progreso | base | 453 | 4.03 | 112 | 15 |
| 5 | ★ | Elegir camino → ¿Qué es? Avalancha («La más cara primero») | base | 131 | 1.17 | 112 | 107 |
| 6 | ★ | Elegir camino → ¿Qué es? Bola de nieve («La más pequeña primero») | base | 130 | 1.17 | 111 | 106 |
| 7 | ★ | Progreso con el ejemplo «tight» (13 pagos) | base | 519 | 5.06 | 103 | 19 |
| 8 | ★ | Progreso con el ejemplo «split» (13 pagos) | base | 517 | 5.06 | 102 | 21 |
| 9 | ★ | Progreso con el ejemplo «cards» (18 pagos) | base | 564 | 5.90 | 96 | 24 |
| 10 | ★ | Progreso con el ejemplo «small» (20 pagos) | base | 568 | 6.12 | 93 | 21 |

### El recorrido y los consejos, paso por paso (390×844; 320 entre paréntesis)

| Persona | Paso | Título de la tarjeta | Palabras en la tarjeta | Palabras de la pantalla detrás (visibles sin desplazar) | Botones de la tarjeta | Alto de la página en pantallas |
|---|---|---|---:|---:|---:|---:|
| base | 1 de 4 | «Tu deuda, en horas» | 27 (27) | 159 (75; a 320: 55) | 2 | 2.0 (3.35) |
| base | 2 de 4 | «Cuando pagués, tocá aquí» | 23 (23) | 159 (74; a 320: 33) | 2 | 2.0 (3.4) |
| base | 3 de 4 | «Hasta que te paguen» | 30 (30) | 159 (79; a 320: 47) | 2 | 2.0 (3.35) |
| base | 4 de 4 | «Tu plan está en Deudas» | 26 (26) | 159 (79; a 320: 47) | 2 | 2.0 (3.35) |
| base | 1 de 2 | «Tu plan» | 20 (20) | 221 (117; a 320: 54) | 2 | 2.3 (4.05) |
| base | 2 de 2 | «A cuál le toca primero» | 29 (29) | 221 (124; a 320: 67) | 2 | 2.3 (4.05) |
| base | 1 de 2 | «Lo que te queda» | 35 (35) | 259 (85; a 320: 40) | 2 | 3.0 (5.31) |
| base | 2 de 2 | «Cuando te pagan» | 23 (23) | 259 (114; a 320: 65) | 2 | 3.0 (5.05) |
| base | 1 de 2 | «Tu tarrito» | 25 (25) | 453 (43; a 320: 13) | 2 | 2.8 (4.31) |
| base | 2 de 2 | «Si te equivocaste» | 19 (19) | 453 (69; a 320: 45) | 2 | 2.6 (4.03) |
| nueva | 1 de 4 | «Tu deuda, en horas» | 27 (27) | 177 (94; a 320: 56) | 2 | 2.1 (3.7) |
| nueva | 2 de 4 | «Cuando pagués, tocá aquí» | 23 (23) | 177 (86; a 320: 35) | 2 | 2.1 (3.7) |
| nueva | 3 de 4 | «Hasta que te paguen» | 24 (24) | 177 (105; a 320: 63) | 2 | 2.1 (3.7) |
| nueva | 4 de 4 | «Tu plan está en Deudas» | 26 (26) | 177 (105; a 320: 63) | 2 | 2.1 (3.7) |
| nueva | 1 de 2 | «Tu plan» | 20 (20) | 129 (77; a 320: 52) | 2 | 1.8 (2.99) |
| nueva | 2 de 2 | «Probá sin miedo» | 25 (25) | 129 (77; a 320: 58) | 2 | 1.8 (2.99) |
| nueva | 1 de 2 | «Lo que te queda» | 30 (30) | 202 (83; a 320: 31) | 2 | 2.6 (4.54) |
| nueva | 2 de 2 | «Cuando te pagan» | 23 (23) | 202 (103; a 320: 58) | 2 | 2.4 (4.19) |
| nueva | 1 de 2 | «Tu tarrito» | 25 (25) | 467 (41; a 320: 13) | 2 | 2.3 (3.69) |
| nueva | 2 de 2 | «Tu álbum» | 20 (20) | 467 (101; a 320: 65) | 2 | 2.2 (3.42) |

### Progreso según el escenario de ejemplo cargado (390×844; 320 entre paréntesis)

| Escenario | Pagos anotados | Palabras | Visibles sin desplazar | Pantallas de alto | Filas | Botones |
|---|---:|---:|---:|---:|---:|---:|
| base (el de «Ver con datos de ejemplo») | 5 | 453 (453) | 55 (15) | 2.6 (4.03) | 33 | 33 |
| cards | 18 | 559 (564) | 59 (24) | 3.8 (5.9) | 46 | 46 |
| small | 20 | 566 (568) | 59 (21) | 3.9 (6.12) | 48 | 48 |
| house | 20 | 543 (544) | 60 (21) | 3.9 (6.0) | 48 | 48 |
| tight | 13 | 520 (519) | 60 (19) | 3.3 (5.06) | 41 | 41 |
| split | 13 | 514 (517) | 58 (21) | 3.3 (5.06) | 41 | 41 |

### Tamaños de letra reales (todas las pantallas medidas, datos «base», 390 px; palabras por tamaño)

| Tamaño | Palabras | % | Dónde sale más (elemento.clase) |
|---:|---:|---:|---|
| 11 px | 196 | 3 % | span.slot-no (196) |
| 11.1 px | 4 | 0 % | span.term-q (4) |
| 12 px | 543 | 9 % | em (276), div.eyebrow (128), div.ach-g (84) |
| 13 px | 2297 | 37 % | p.hint (834), span (813), small (497) |
| 14 px | 245 | 4 % | label (137), button.chip (50), b (21) |
| 14.4 px | 43 | 1 % | span (34), strong (9) |
| 15 px | 1978 | 32 % | p.body (587), div.name (245), p.lead (191) |
| 15.2 px | 480 | 8 % | strong (480) |
| 16 px | 164 | 3 % | button.btn.soft (69), button.btn.wide (43), p.money (23) |
| 17 px | 4 | 0 % | strong (4) |
| 18.4 px | 8 | 0 % | div.wz-opt-t (8) |
| 19 px | 1 | 0 % | p.sync-key (1) |
| 20.8 px | 39 | 1 % | h3 (36), div.focus-title (3) |
| 21.6 px | 42 | 1 % | h2 (42) |
| 24 px | 88 | 1 % | h3 (81), h3.stk-zoom-t (7) |
| 25.6 px | 1 | 0 % | span.slot-wm (1) |
| 29.6 px | 25 | 0 % | h1.onb-q (25) |
| 33.6 px | 19 | 0 % | span (7), div.big (6), div.big.green (6) |
| 34.4 px | 14 | 0 % | h1 (14) |

Total: 6191 palabras en 52 pantallas medidas (una misma frase cuenta en cada pantalla donde aparece). Menores de 14 px: 3040 (49 %). Menores de 16 px: 5786 (93 %).

### Colores de la letra (datos «base», 390 px)

| Letra | Fondo | Contraste | ¿Gris? | Palabras | % | Dónde |
|---|---|---:|---|---:|---:|---|
| #53596A | #FBF8F1 | 6.6:1 | sí | 3338 | 54 % | span (821), p.hint (728) |
| #252B3A | #FBF8F1 | 13.3:1 | no | 1404 | 23 % | strong (556), div.name (242) |
| #53596A | #F6F1E7 | 6.2:1 | sí | 385 | 6 % | p.lead (191), p.hint (106) |
| #304DB5 | #FBF8F1 | 6.9:1 | no | 317 | 5 % | em (276), span.card-link (10) |
| #252B3A | #DBE5F1 | 11.1:1 | no | 208 | 3 % | div.result (122), strong (34) |
| #304DB5 | #DBE5F1 | 5.8:1 | no | 123 | 2 % | button.btn.soft (93), button.chip.on (19) |
| #53596A | #ECE7DD | 5.7:1 | sí | 108 | 2 % | p.body (78), div.body (18) |
| #252B3A | #F6F1E7 | 12.6:1 | no | 81 | 1 % | h1.onb-q (25), label (23) |
| #252B3A | #ECE7DD | 11.5:1 | no | 69 | 1 % | strong (48), b (21) |
| #F6F1E7 | #304DB5 | 6.5:1 | no | 57 | 1 % | button.btn.wide (43), button.btn (12) |
| #304DB5 | #F6F1E7 | 6.5:1 | no | 49 | 1 % | button.how (36), button.onb-back (10) |
| #285F55 | #FBF8F1 | 6.9:1 | no | 17 | 0 % | span.on (4), span.ok (3) |

### Frases que se repiten en varias pantallas (datos «base», 390 px; textos de 4 palabras o más)

| Pantallas | Frase |
|---:|---|
| 9 | «¿Cómo funciona esta pantalla?» |
| 7 | «Un año al día» |
| 7 | «Registraste tu primer pago.» |
| 7 | «Doce meses seguidos con todo pagado.» |
| 6 | «Una semana de trabajo» |
| 6 | «Una deuda llegó a cero.» |
| 6 | «Un pago extra a tus deudas.» |
| 6 | «Un mes de tu vida» |
| 6 | «Un mes de colchón» |
| 6 | «Un mes al día» |
| 6 | «Tus gastos en orden» |
| 6 | «Tu tarrito hacia Un mes de tu vida» |
| 6 | «Tu ahorro cubre un mes de lo básico.» |
| 6 | «Tres meses de colchón» |
| 6 | «Tres meses al día» |
| 6 | «Todas tus deudas pagadas en un mes.» |
| 6 | «Todas tus deudas en cero.» |
| 6 | «Terminaste Armá tu plan.» |
| 6 | «Se revela cuando pasa.» |
| 6 | «Pusiste tus gastos básicos.» |
| 6 | «Medio año al día» |
| 6 | «La meta: tres meses cubiertos.» |
| 6 | «Guardaste tu primer ahorro de emergencia.» |
| 6 | «Dos meses seguidos con todo pagado.» |
| 6 | «Dos meses de colchón» |

64 frases de 4+ palabras salen en más de una pantalla.


## 6. Archivos (todo en esta carpeta)

- `pantallas.json` — una fila por pantalla y ancho: `persona`, `ancho`, `clave`, `nombre`, `marca` (★), `palabras`, `palabras_visibles`, `pantallas_alto`, `densidad`, `parrafos`/`tarjetas`/`filas`/`bloques`, `botones` y `botones_txt`, `campos`, `casillas`, `pal_menor14`, `pal_menor16`, `pal_gris`, `px_min`/`px_max`, `alto_px`, `captura`; en los pasos del recorrido, además `detras_*`.
- `textos.json` — una fila por texto (8.054): `persona`, `ancho`, `pantalla` (la clave; con `/detras` para lo que hay detrás del recorrido), `texto`, `palabras`, `px`, `color`, `fondo`, `contraste`, `gris`, `aa`, `peso`, `visible`, `vis_frac`, `pal_vis`, `top`, `el` (elemento.clase#id), `boton`.
- `tablas.md` — las tablas de arriba, generadas por `tablas.py`.
- `caps/` — 138 capturas a 320×568 (`persona-320-clave.png`; las de página completa terminan en `-full.png`). En las de página completa la barra de pestañas sale pintada a la altura de la primera pantalla: es un efecto de la captura larga, no de la app.
- `medir.py` — el script (Playwright; levanta `http.server` en un puerto al azar y lo apaga). `medir_extra.py` — corrige la pantalla 6 de Armá tu plan con datos de ejemplo (la primera pasada no elegía camino). `medir.log`, `errores-consola.json` (vacío en las cuatro corridas).

## Cómo llegué aquí

- **Supuse** que «pantalla» es lo que se ve al abrir cada vista, hoja o paso, con el desplazamiento en cero y sin teclado; que una palabra es lo que separa un espacio; y que la persona nueva tiene ₡350.000 de deuda, paga ₡40.000 y le llegan ₡500.000 (números redondos, parecidos al perfil de deuda pequeña; no es su caso exacto). Sin nombre, para no sumar una palabra a «Hola».
- **Pesé más** lo que se ve sin desplazar y la densidad por pantalla de alto, porque las tres quejas (mucho texto, letra pequeña, desplazarse muchísimo) son de eso. Y separé la tarjeta del recorrido de lo que queda detrás, porque ella leyó lo de detrás.
- **Dudas:** (1) «Gris» es una regla mía (letra sin color con menos contraste que la principal); otra regla daría otro número, por eso está la fórmula y los colores crudos. (2) Los bloques dependen de qué clases conté; los tres sumandos están para revisar. (3) Las palabras «visibles» a 320 dependen de cómo parte líneas Chromium; en Safari pueden moverse unas pocas. (4) La confusión con «los mínimos» no la explica ninguna de las 3 preguntas; puede venir de Deudas, de Armá tu plan o de la conversación con Wilmer: no lo sé. (5) Medí «base» y una persona nueva; los otros escenarios solo en Progreso.
- **Sesgos:** conté con el mismo peso una palabra de botón que una de párrafo; un inventario premia lo largo y castiga listas útiles (el historial, el álbum). Que Progreso salga primero no dice que sobre; dice que es lo que más hay que leer. Y elegí las pantallas que la sesión señaló para mirarlas más de cerca: las demás están en las tablas, no en el relato.
