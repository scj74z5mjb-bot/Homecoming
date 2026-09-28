# Prompts de arte nuevo (v7.29, spec 6e8 B, puntos 7, 10 y 16)

Para ChatGPT (no para Astra). Van en inglés, como `stickers-astra.md`. Se pega primero el bloque común y después el de cada pieza.

Qué reemplaza cada una:
- `tendedero` (nueva): solo en la hoja «Lo que debés, deuda por deuda». `hourglass` se queda en la tarjeta y en los stickers de horas.
- `domino` (nueva): hoja de «Bola de nieve / La más pequeña primero».
- `gotera` (nueva): hoja de «Avalancha / La más cara primero». `scale` sigue en Tu plan y en el paso 5.
- `piggy` (reemplaza): chanchito con un perezoso pequeño. Seguir mandando a Astra el chanchito viejo como referencia de stickers.

Antes de integrar: mirarlas a 96×72 (tamaño real de `.card-art`) y probar las tres metáforas con 5 personas. Falta una herramienta que haga la versión de noche de una pieza nueva desde cero, y los ojos del perezoso de noche necesitan revisión (la máscara de `noche_chanchito.py` no lo cubre).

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

