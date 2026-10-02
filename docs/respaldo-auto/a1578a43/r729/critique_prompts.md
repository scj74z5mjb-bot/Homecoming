# Ítems 7, 10 y 16: prompts para arte nuevo (versión revisada)

No toqué nada del repo. Revisé el borrador contra el código y el spec. Corregí cuatro datos que estaban mal y cambié un concepto. También agregué dos riesgos que el borrador no veía. Los cambios están marcados con **[corregido]**.

Los prompts van en inglés porque así está el que ya existe (`arte/prompts/stickers-astra.md`). Son para ChatGPT: Astra es solo para los stickers.

## Qué medí

- **Tamaño [corregido]:**
  - Las 11 piezas nuevas miden 1448×1086 PNG RGBA (4:3).
  - Las 9 de v6 no miden todas 1200×900. `chair` mide 1152×768 y `window` 1536×1024, las dos en 3:2.
  - En la app (`const WEBP=`, línea 354) casi todas están a 1200×900 webp. `chair` y `window` conservan su tamaño.
  - El spec 6c dice «800×600 webp», así que el spec está atrasado.
- **Tamaño en pantalla [corregido]:** el CSS pone `.card-art` a **96×72** siempre. El spec dice 88×66, y 72×54 en teléfonos angostos, pero no hay ninguna regla que lo achique. La revisión hay que hacerla a 96×72 y también a 72×54, por si el spec se aplica algún día.
- **Fondo:** transparente de verdad (esquinas con alfa 0). No hay papel de fondo. Contando los píxeles opacos, el dibujo empieza entre el 17 % y el 25 % de la altura.
- **Estilo:** miré `hourglass`, `piggy` y `scale`.
  - Las nuevas: línea de tinta pareja y limpia, rellenos planos, vista 3/4 desde un poco arriba, una masa índigo grande y una sombra albaricoque en el piso.
  - `scale` (v6): línea gruesa y temblorosa, con sombra beige.
  - Pido el estilo de las nuevas. Ojo: el spec 6c dice «en el lenguaje de la ventana y la silla de v6». Las 11 aprobadas ya se apartaron de eso y vos las aprobaste, pero el spec no lo dice.
- **Colores reales:** el arte aprobado no calza exacto con la paleta. El índigo de la cómoda sí es #304DB5. El cuerpo del chanchito es ~#FCD7BB y la moneda ~#FFBC85. No importa para el prompt, pero no esperés hex exactos del modelo.
- **Claves de `WEBP`** (leídas con Python, sin imprimir valores):
  - 20 piezas: chair, clock, envelope, mug, plant, receipt, scale, window, cards, door, calendar, sunrise, umbrella, wallet, wings, piggy, hourglass, key, lamp, house.
  - 8 stickers: stk_plan, stk_ess, stk_pay1 y stk_ontime1, 2, 3, 6 y 12.
  - Cada pieza tiene `day` y `night`. Los stickers solo tienen `day`.

## Qué reemplaza cada pieza

| Pieza | Dónde está hoy (verificado) | Propuesta |
|---|---|---|
| 1. Deuda por deuda | `hourglass` en la tarjeta «Debés en total» (1264) y en su hoja (1315) | Clave **nueva** `tendedero`, solo en la hoja (1315). `hourglass` se queda: la usan la tarjeta, los 7 stickers de horas en `STK_ART` (1620) y el prompt de Astra como referencia. |
| 2. Bola de nieve | `scale` en la hoja «¿Qué es?» (1529). Las dos opciones usan la misma imagen. | Clave **nueva** `domino` |
| 3. Avalancha | la misma línea 1529 | Clave **nueva** `gotera`. La línea quedaría `art(av?'gotera':'domino')`. `scale` sigue en la tarjeta del plan (1265), el recorrido (1379) y el paso 5 (1564). |
| 4. Chanchito con perezoso | `piggy` en la tarjeta de Ahorro (1329) y en «Entradas y salidas» (1320) | **Reemplaza** `piggy`. **[agregado]** También cambia el dibujo de respaldo de 4 stickers (`fund0`–`fund3` en `STK_ART`) mientras no lleguen los de Astra. Y `piggy-day.png` es una de las 5 referencias del prompt de Astra. Si cambia antes de generar los stickers, el perezoso puede aparecer en ellos. Conviene seguir mandando a Astra el chanchito viejo. |

Por la regla 1, esto entra primero al spec 6c: claves nuevas, excepción a la regla de repetición y el tamaño real. Después se sube el caché. Lo decidís vos.

## Dos riesgos que el borrador no veía [agregado]

1. **No hay en el repo un script que haga la noche de una pieza nueva.**
   - `herramientas/noche_chanchito.py` y `noche_papel.py` no convierten desde cero. Parten de la noche que ya existe (`2-nuevas-11-noche/*-night.png`) y solo corrigen partes.
   - La «conversión automática v2» del spec 6c no está en el repo.
   - Para `tendedero`, `domino` y `gotera` hay que escribir primero ese conversor y proponerlo. Con el `piggy` nuevo pasa lo mismo: la noche vieja ya no calza con el dibujo redibujado, aunque las medidas coincidan.
   - «La noche la hace el código» es cierto como regla, pero hoy falta esa herramienta.
2. **Ojos del perezoso de noche.** `noche_chanchito.py` busca el durazno del cuerpo (253, 216, 186, tolerancia 45) y lo que está pegado a él. Un perezoso colgado aparte queda fuera de esa máscara, y sus ojos se perderían igual que se perdían los del chanchito. Hay que ampliar la máscara y revisar mirando.

## Límite del modelo [agregado, sin verificar]

Por lo que sé de la herramienta de imágenes de ChatGPT, no entrega 1448×1086 exacto. Da cuadrado, 3:2 horizontal o 3:2 vertical. Eso explica por qué `window` mide 1536×1024. En el prompt pido 4:3 y lienzo transparente. Si sale en 3:2, lo recorta el script de integración. No pude confirmarlo con una fuente, porque la red bloqueó las páginas.

## Bloque común (va dentro de cada prompt)

```
STYLE — match the attached references (hourglass-day.png, piggy-day.png, wallet-day.png):
- Clean hand-drawn line illustration. One uniform ink outline #252B3A, same weight as the references, rounded ends. No sketchy double lines, no hatching, no texture, no grain.
- Flat fills only, no gradients, no inner shading. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white paper #F6F1E7, plus the ink #252B3A for lines. No brown, green, grey or black fills.
- Simple 3/4 view from slightly above, like a small still life. One flat apricot shadow shape on the floor under the main group, as in piggy-day.png.
- At least one large indigo #304DB5 mass.
- It must read at 96×72 px: few, big shapes. Leave out any detail smaller than 3% of the image width.

FORMAT
- Landscape 4:3 (for example 1448×1086 px), PNG, TRANSPARENT background with real alpha. No paper rectangle, no frame, no border, no floor plane beyond the shadow.
- Group centred horizontally, about 80% of the width, in the lower part of the image; top 18% empty. Nothing cropped.
- Day version only.

AVOID
- Any text, letters, numbers, currency symbols (₡ $), logos or brand marks.
- Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker.
- Snow, ice, mountains.
- Objects that belong to other illustrations: window with curtain, round peach table, plant pot, armchair, books, shelf, candle, door, mug, key, bag, hourglass, scale, wallet, credit cards, piggy bank.
```

## 1. «Lo que debés, deuda por deuda» (hoja de «Debés en total»)

- **Opción A: tendedero de patio con ropa de distintos tamaños.** **[cambiado]** El borrador colgaba papeles. Papeles en un tendedero no es algo que se vea en una casa. Además, de noche se pondrían azules y habría que pasarlos por `noche_papel.py`. Con ropa es una escena real de cualquier patio tico. Cada prenda es una deuda de distinto tamaño, una al lado de la otra.
- **Opción B: clavo de facturas.** Se parece demasiado a `receipt`.

**Elijo la A.** Duda: sin el texto al lado, la ropa no dice «deuda». Pero la hoja ya tiene título y el anillo con la tabla, así que el dibujo no tiene que explicar solo.

```
[paste the COMMON BLOCK above first]

SUBJECT: a small backyard clothesline, the kind every Costa Rican house has.
- Two short indigo #304DB5 metal posts, left and right, with one taut ink line between them.
- Hanging from the line with apricot #F2A97E clothespins: FOUR pieces of clothing of clearly different sizes, from small to big: a small sock, a child's t-shirt, an adult t-shirt, a big towel. Plain flat fills in off-white #F6F1E7, light blue #DBE5F1, peach #F8DCC8 and one indigo #304DB5. No prints, no stripes, no logos.
- At the foot of the left post, a low indigo plastic laundry basket, empty, as a second indigo mass.
- Flat apricot shadow under the posts and the basket.
Calm and tidy, one next to the other. No people, no sky, no grass, no house.
```

## 2. «Bola de nieve / La más pequeña primero»

**Opciones que pesé:**

- (a) Una pelota que rueda y crece. Es la misma idea de la nieve, pero una pelota no crece.
- (b) Un ovillo de cabuya. No se entiende sin explicación.
- (c) **Fichas de dominó de tamaños crecientes. La elijo.** La ficha pequeña cae y empuja una más grande, que empuja otra más grande. Es el método: lo que liberás al cerrar una deuda empuja la siguiente.

**[corregido]** Saqué el argumento de física (Whitehead 1983) de la justificación. No pude abrir ninguna fuente, y a alguien sin educación financiera no le importa.

**[agregado]** En español, «efecto dominó» casi siempre suena a algo malo: quiebras o crisis en cadena. Por eso la primera ficha va en albaricoque, el color cálido de las cosas buenas en el set, y el tono es tranquilo. Probalo con 5 personas y preguntá qué ven. Si dicen «todo se cae», se cambia.

Tampoco sé si el dominó es algo muy tico. Se entiende en cualquier lado.

```
[paste the COMMON BLOCK above first]

SUBJECT: four standing domino tiles in a straight row on the floor, growing clearly in size from left to right (the last one about three times the height of the first).
- The FIRST, smallest tile is apricot #F2A97E and is caught mid-fall, leaning, just touching the second tile.
- The other three tiles are indigo #304DB5 with a few big off-white #F6F1E7 round pips (one to three per half), still upright. Pips are simple dots, never numbers.
- A thin off-white dividing line across each tile face.
- 3/4 view so the row goes slightly into depth. Flat apricot shadow under the row.
Feeling: calm, a small push that starts something bigger. No table, no hand, no motion lines except one short curved ink stroke behind the falling tile.
```

## 3. «Avalancha / La más cara primero»

**Opciones que pesé:**

- (a) Un fuego grande y otros pequeños. Da miedo.
- (b) Llaves de agua goteando. Choca con `key`.
- (c) **Goteras en un aguacero. La elijo.** La deuda más cara es la gotera que más se lleva cada mes, y esa se atiende primero. No se parece a la balanza.

**[corregido]**

- Las dos gotas pequeñas del borrador se pierden a 96×72, contra su propia regla del 3 %. Ahora son chorritos visibles.
- El agua celeste casi desaparece sobre una tarjeta clara, así que lleva contorno de tinta y la masa principal es el balde índigo.
- Una franja de zinc flotando sin nada a los lados se ve rara a ese tamaño. La cambié por un pedazo de techo con su canoa.
- Ojo: `house` ya tiene techo de zinc. El spec no lo prohíbe, pero decidí vos si cuenta como repetición.

```
[paste the COMMON BLOCK above first]

SUBJECT: roof leaks during a rainy-season downpour, seen from inside.
- Across the upper part (below the empty top 18%), a short piece of corrugated zinc roof seen from below, in light blue #DBE5F1 with bold ink corrugation lines. Only that piece, no walls, no house.
- Under it, THREE leaks: one BIG steady stream of water on the right, and two thin short streams on the left. Water in light blue #DBE5F1 with a clear ink outline, big enough to read at small size.
- Under the big stream, a sturdy indigo #304DB5 bucket catching it, light blue water inside, a small splash.
- Under the two thin streams, two small light blue puddles with ink outline.
- Flat apricot shadow under the bucket.
Feeling: calm and practical, you take care of the biggest leak first. No people, no background rain, no clouds, no lightning.
```

## 4. Chanchito con un perezoso pequeño

Es una **edición**: se adjunta `arte/aprobadas/1-nuevas-11-dia/piggy-day.png`.

- ChatGPT casi siempre redibuja toda la imagen. Antes de aprobar, poné la nueva encima de la vieja y compará. Si cambió la cómoda o el chanchito, se repite.
- **[agregado]** El índigo plano de la cómoda se arregló a mano en código (spec 6c). Si el modelo le mete sombras, hay que volver a aplanarla.
- **[corregido]** El borrador colgaba al perezoso de la esquina derecha del marco. Ahí casi no hay espacio (unos 30 px entre el marco y el hocico) y lo tapaba. Lo cuelgo del lado izquierdo, que está vacío.
- **Tamaño:** a 96×72 un perezoso muy pequeño queda como una mancha. Por eso le pido un 40 % de la altura del chanchito.

```
EDIT the attached image piggy-day.png. Keep EVERYTHING that is already there identical: the flat indigo dresser, the drawers and knobs, the picture frame, the piggy bank, the coin in the slot, the two coins, the apricot floor shadow, line weight, colours, positions, sizes, and the transparent background.

ADD ONE THING: a small, cute three-toed sloth hanging by its two long front arms from the TOP-LEFT corner of the picture frame, its body dangling in the empty space to the LEFT of the frame, head turned toward the piggy bank as if keeping it company.
- Size: about 40% of the piggy bank's height. Simple, round silhouette, readable at 96×72 px.
- Colours only from the palette: body apricot #F2A97E, face peach #F8DCC8, the two eye-mask stripes and the small nose in ink #252B3A, three simple ink claws on each hand. No brown, no grey, no fur texture: flat fills with the same clean ink outline as the piggy.
- Calm, sleepy smile. It does not cover the piggy, the coins or the frame's picture area.

AVOID: any text, letters, numbers, logos; changing anything else; leaves, branches or plants; a second animal. Day version only, transparent background.
```

## Fuentes

- **Whitehead, L. A. (1983). «Domino "chain reaction"». *American Journal of Physics* 51(2), 182–183. AIP.** https://pubs.aip.org/aapt/ajp/article-abstract/51/2/182/1052109
  - **No lo leí.** El proxy bloqueó AIP, Futility Closet, la Universidad de Toronto y arXiv.
  - Solo vi el resumen del buscador: una ficha tumba otra ~1,5 veces más grande. Coincide con lo que recuerdo.
  - Es una revista con revisión por pares, pero en inglés y de EE. UU.
  - **Ya no sostiene nada del documento.** Queda solo como dato curioso.
- **Quité** las tres fuentes sobre el dominó en Costa Rica (Primera Hora 2011, ESPN Costa Rica, Radio Nacional de Colombia). Solo había visto títulos o resúmenes, y ninguna probaba lo que importaba.
- Sobre goteras, tendederos, zinc, perezosos y el sentido negativo de «efecto dominó» no consulté nada. Es conocimiento general y hay que validarlo con ojo tico.
- **Código y repo (lo verifiqué yo):**
  - Medidas de los PNG en `arte/aprobadas/` y del mapa `WEBP` (línea 354).
  - Usos en las líneas 1264, 1265, 1315, 1320, 1329, 1379, 1529, 1564 y 1620 (`STK_ART`).
  - `.card-art` a 96×72 (línea 53).
  - `herramientas/noche_*.py` y `arte/prompts/stickers-astra.md`.
  - Spec 6c.

## Cómo llegué aquí

- **Qué supuse:**
  - Que el problema del ítem 7 es ver el reloj de arena dos veces seguidas (tarjeta y hoja), y no el reloj en sí.
  - Que las dos opciones de camino necesitan dibujos distintos.
  - Que vale el estilo de las 11 nuevas, aunque el spec diga «v6».
  - Que ChatGPT no entrega 4:3 exacto. Es memoria, no lo verifiqué.
- **Qué pesé más:**
  - Que cada dibujo se lea a 96×72, el tamaño real del código y no el del spec.
  - Que ningún cambio rompa algo que no se ve a primera vista: stickers de respaldo, referencia de Astra, noche.
  - Cortar lo que no ayuda: la física del dominó y las fuentes que no probaban nada.
- **Dónde tengo dudas:**
  - Si el dominó se lee como «algo bueno empieza» o como «todo se cae».
  - Si la gotera se entiende como «la más cara».
  - Si la ropa del tendedero dice «deudas» sin el texto al lado.
  - Si el perezoso se lee a ese tamaño y si ChatGPT respeta la edición.
  - Miré 3 de las 20 piezas con los ojos. Las medidas las saqué de todas.
- **Sesgos:**
  - El buscador es de EE. UU. y casi todo sale en inglés.
  - Como revisor escéptico tiendo a cambiar cosas. El tendedero con ropa y el perezoso a la izquierda son criterio mío, no errores comprobados del borrador. Si preferís lo original, está bien.
  - Nada de esto está probado con personas: probá las tres metáforas con 5 antes de pedir el arte final.