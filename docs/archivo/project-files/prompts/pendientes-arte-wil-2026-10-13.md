# Lo que falta pasar por ChatGPT y Astra · en orden (13 oct 2026)

Armado por Diseño a partir de `prompts/chatgpt-arte-2026-10-13.md` (Tablero). Cada prompt de abajo es copia exacta del archivo de su rama en git (comprobado por script el 13 oct); las únicas cosas nuevas son las marcadas «alternativa» (no probadas). Las imágenes a adjuntar están en `prompts/adjuntos-diseno/` (una carpeta y un zip por pieza); salen de `arte/` del repo, con el mismo nombre.

| Orden | Pieza | Herramienta | Adjuntos | Qué depende de qué |
|---|---|---|---|---|
| 1 | ~~A1 Sello «PRO»~~ | descartado | — | Wil lo descartó el 13 oct, 8:43 p. m.: el sello es una etiqueta en código (ya está en la maqueta Q). No hay nada que generar |
| 2 | A4 Ventana con luna | ChatGPT | 2 PNG | No bloquea nada. Paso 19 del mapa: la noche de la tarjeta de pago en Hoy |
| 3 | A5 Chorreador (o balanza) | ChatGPT | 3 PNG (4 con la balanza) | No bloquea nada. Paso 19 del mapa |
| 4 | A2 Stickers 09, 13, 15, 16 | Astra | 25 (zip) o 10 (alternativa) | Estos stickers **son** el paso 20 del mapa (logros de la beta); no bloquean ninguna otra cosa |
| 5 | A3 Casa viva con calle | ChatGPT | 3 a 5 PNG por chat | Es el paso 18 del mapa. Depende del paso 17 (las 6 preguntas T1b) y de la revisión independiente de los prompts, hecha cuatro veces (ver abajo) |

Si una herramienta devuelve la imagen con fondo opaco cuando se pidió transparente, cada pieza trae una **alternativa de fondo verde** para pegar como segundo mensaje: se recorta después.


## 1 · A1 Sello «PRO» — DESCARTADO (13 oct, 8:43 p. m. CR)

> **Este prompt queda descartado. No se usa.** Wil lo probó en ChatGPT y salió un sello genérico, tipo etiqueta de oferta («Se ve de la mierda»); eligió la opción 1: «Si intenta la opción 1», o sea el sello «PRO» como etiqueta hecha en código, sin imagen (la hizo Diseño en la maqueta Q: rectángulo redondeado albaricoque con la letra de tinta). Se deja el texto de abajo solo como historia.

- Adjuntar (carpeta `adjuntos-diseno/A1-sello-pro/`, o `A1-sello-pro.zip`): `house-day.png`, `key-day.png`, `piggy-day.png`, `stk-01.png`, `stk-04.png`.
- Devolver: 4 PNG de 1024×1024, fondo transparente, `sello-pro-1.png` a `sello-pro-4.png`.
- Bloquea: nada.
- No comprobado: que la herramienta entregue transparencia real y acepte 5 adjuntos.

```
Make ONE small badge for Homecoming, a personal finance app from Costa Rica. It marks the premium "PRO" mode. It must match the attached Homecoming art and stickers.

ATTACHED REFERENCES
- Homecoming art (house-day, key-day, piggy-day): take the drawing language: ink outline #252B3A and flat fills, no gradients.
- Stickers stk-01 and stk-04: take only the hand-cut, hand-lettered attitude. Do NOT copy their glossy vinyl shine: this badge is flat.

THE BADGE
- An original hand-drawn seal: a round rosette with a slightly wavy, hand-cut edge, like a wax seal or a medal without ribbons. Not geometric, not a perfect circle. Original shape: do not imitate any brand's label or badge.
- A bold ink outline #252B3A all around the outside of the seal, about 1.5% of the badge width.
- Inside: the word PRO in hand-lettered bold caps, in ink #252B3A. PRO is at least 55-60% of the badge width. The letter strokes are at least 12% of the letter height.
- Colours: muted gold #D4A63F for the seal, and one lighter inner ring in #F2D38A (a flat tonal band, not a reflection). No metallic gradient, no shine, no glitter, no shadows inside.
- Nothing else inside: no stars, no crown, no words other than PRO, no number, no emoji, no face, no extra detail. It must read "PRO" at 44 x 44 pixels on a phone.

FORMAT
- 1024x1024 PNG, transparent background, badge centered and filling about 85%, never cropped. No shadow outside the badge.
- Make 4 variations as separate images with the same rules, so I can choose one. File names: sello-pro-1.png to sello-pro-4.png.
```

Alternativa si vuelve con fondo opaco (no probada; segundo mensaje en el mismo chat):

```
Same image, but on one flat solid green #00FF00 background, edge to edge, no shadow outside it and no green anywhere inside the drawing. It is only for cutting out.
```

## 2 · A4 Ventana con luna (T2; va en español)

- Adjuntar (carpeta `A4-ventana-luna/`): `sunrise-day.png`, `sunrise-night.png`.
- Devolver: 1 PNG 4:3 horizontal (ideal 1448×1086), transparente fuera de la ventana.
- Bloquea: nada.
- Si la querés creciente: cambiá «luna llena» por «luna creciente» y quitá el punto 3.

```
Te adjunto dos imágenes del mismo dibujo: una ventana abierta, de día y de noche. Quiero la versión de noche otra vez, pero con una luna en vez del sol.

Mantené el dibujo igual que en la imagen de noche: el mismo encuadre y la misma proporción (4:3, horizontal). Mantené también los mismos objetos en el mismo lugar: la ventana, los postigos, la cortina índigo, las montañas, los árboles, el lago, el alféizar y la taza. Usá el mismo estilo plano, con las líneas color crema y los mismos colores.

Cambiá solo esto:
1. En vez del sol con rayos, poné una luna llena, sin rayos, en el mismo lugar donde está el sol: un poco a la derecha del centro, asomando sobre las montañas igual que el sol. Del mismo tamaño que el disco del sol y del mismo color crema.
2. Cuatro o cinco estrellas pequeñas y simples, cerca de la luna, más o menos a la altura donde ahora están los rayos del sol. Que no toquen la luna ni las montañas.
3. En el lago, el reflejo de la luna, en el mismo lugar del reflejo del sol.

No agregues texto, letras, números ni marcas. El fondo de afuera de la ventana debe quedar transparente, como en las imágenes que te adjunto.
```

Alternativa si vuelve con fondo opaco (no probada):

```
Lo mismo, pero con el fondo de afuera de la ventana en un verde plano #00FF00, de borde a borde, sin sombra y sin verde dentro del dibujo. Es solo para recortar.
```

## 3 · A5 Chorreador de café (recomendado) o balanza redibujada (T3; va en inglés)

- Adjuntar (carpeta `A5-balanza/`): `hourglass-day.png`, `tendedero-day.png`, `calc-day.png`; para la balanza redibujada también `scale-day.png`.
- Devolver: 1 PNG de 1448×1086 (4:3), fondo transparente con alfa real. Elegís cuál queda.
- Bloquea: nada.
- Cada versión es un solo mensaje: el bloque común ya está pegado y el chorreador ya lleva «balance scale» en AVOID.

### Chorreador

```
STYLE — match the attached references (hourglass-day.png, tendedero-day.png, calc-day.png) exactly, not the older scale-day.png:
- Clean hand-drawn line illustration. One uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or wobbly lines, no double lines, no hatching, no texture, no grain.
- Flat fills only, no gradients, no inner shading. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white paper #F6F1E7, plus the ink #252B3A for lines. No brown, green, grey or black fills.
- Simple 3/4 view from slightly above, like a small still life. One flat apricot shadow shape on the floor under the main group, as in the references.
- At least one large indigo #304DB5 mass.
- It must read at 96×72 px: few, big shapes. Leave out any detail smaller than 3% of the image width.

FORMAT
- Landscape 4:3, 1448×1086 px, PNG, TRANSPARENT background with real alpha. No paper rectangle, no frame, no border, no floor plane beyond the shadow.
- Group centred horizontally, about 80% of the width, in the lower part of the image; top 18% empty. Nothing cropped.
- Day version only.

AVOID
- Any text, letters, numbers, currency symbols (₡ $), logos or brand marks.
- Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker.
- Objects that belong to other illustrations: window with curtain, round table, plant pot, armchair, books, shelf, candle, door, coffee mug, key, bag, hourglass, wallet, credit cards, piggy bank, calculator, clothesline, laundry basket, domino tiles, glass jar, umbrella, lamp, calendar, envelope, receipt, clock, balance scale.

SUBJECT: a traditional Costa Rican coffee "chorreador": a simple wooden-style stand made as an indigo #304DB5 frame (two legs and a ring on top), holding a cloth coffee filter bag ("bolsita de tela") in off-white #F6F1E7 with a light-blue #DBE5F1 rim.
- Under the filter, a round enamel coffee pot ("olla") in indigo #304DB5 with an off-white rim and a small handle — the large indigo mass.
- Three or four big round apricot #F2A97E drops falling in a straight line from the filter into the pot, evenly spaced: steady, one at a time.
- Inside the pot, the top of the coffee shows as a peach #F8DCC8 ellipse, about two thirds full.
- Next to the pot, small: a closed indigo coffee tin with a peach lid, no label.
- Flat apricot shadow under the stand and the pot.
Feeling: calm, patient, homemade; slow and steady wins. No steam swirls, no hands, no table, no mug, no kitchen behind.
```

### Balanza redibujada

```
STYLE — match the attached references (hourglass-day.png, tendedero-day.png, calc-day.png) exactly, not the older scale-day.png:
- Clean hand-drawn line illustration. One uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or wobbly lines, no double lines, no hatching, no texture, no grain.
- Flat fills only, no gradients, no inner shading. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white paper #F6F1E7, plus the ink #252B3A for lines. No brown, green, grey or black fills.
- Simple 3/4 view from slightly above, like a small still life. One flat apricot shadow shape on the floor under the main group, as in the references.
- At least one large indigo #304DB5 mass.
- It must read at 96×72 px: few, big shapes. Leave out any detail smaller than 3% of the image width.

FORMAT
- Landscape 4:3, 1448×1086 px, PNG, TRANSPARENT background with real alpha. No paper rectangle, no frame, no border, no floor plane beyond the shadow.
- Group centred horizontally, about 80% of the width, in the lower part of the image; top 18% empty. Nothing cropped.
- Day version only.

AVOID
- Any text, letters, numbers, currency symbols (₡ $), logos or brand marks.
- Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker.
- Objects that belong to other illustrations: window with curtain, round table, plant pot, armchair, books, shelf, candle, door, coffee mug, key, bag, hourglass, wallet, credit cards, piggy bank, calculator, clothesline, laundry basket, domino tiles, glass jar, umbrella, lamp, calendar, envelope, receipt, clock.

SUBJECT: redraw the attached scale-day.png in the new style of the other references. Same idea, new drawing.
- A classic balance scale seen in 3/4 view from slightly above, so the base and the pans have visible depth.
- A sturdy indigo #304DB5 base: a wide, low, rounded block with real thickness (not a flat bar) — the large indigo mass. A thick indigo post rises from it with an apricot #F2A97E round knob on top.
- A thick off-white #F6F1E7 beam with ink outline, tilted slightly: LEFT side a little lower.
- Two pans hanging from short ink chains or rods: shallow bowls with real depth, light-blue #DBE5F1 inside, indigo #304DB5 outside.
- LEFT pan: a small neat stack of three thick apricot #F2A97E coins (plain faces, no symbols).
- RIGHT pan: one plain light-blue card shape lying flat, slightly raised by the pan's tilt, no chip, no numbers, no logo.
- Flat apricot shadow on the floor under the base, as in the references.
Same thick clean line as hourglass-day.png and calc-day.png; nothing thin or sketchy.
```

Alternativa si vuelve con fondo opaco (no probada; segundo mensaje):

```
Same image, but on one flat solid green #00FF00 background, edge to edge, no shadow outside it and no green anywhere inside the drawing. It is only for cutting out.
```

## 4 · A2 Stickers 09, 13, 15 y 16 (Astra; va en inglés)

- Adjuntar, versión completa: `A2-stickers-astra-25-adjuntos.zip` (descomprimido): 11 fotos Frutopia, 5 de arte Homecoming, la hoja de formas y `stk-01.png` a `stk-08.png`. **No comprobado que Astra acepte 25 adjuntos en un mensaje.**
- Alternativa de 10 adjuntos (`A2-stickers-astra-10-adjuntos.zip`): `stk-01.png` a `stk-08.png`, `hourglass-day.png` y `formas-seis-stickers.png`. Usá el prompt de «versión de 10» más abajo. Es una variante nueva, **sin probar**: pierde las 11 fotos Frutopia y 4 de las 5 imágenes de arte, y la actitud de sticker la tienen que dar los 8 stickers que ya existen.
- Devolver: 4 PNG 1024×1024, fondo transparente, `stk-09.png`, `stk-13.png`, `stk-15.png`, `stk-16.png`. El chat de App los integra; la ortografía se revisa mirando cada sticker.
- Es el paso 20 del mapa (no bloquea otra cosa).

### Versión completa (25 adjuntos)

```
You are adding 4 stickers to a collectible sticker set for Homecoming, a personal finance app from Costa Rica. Stickers 01 to 08 already exist and are attached (stk-01 to stk-08): the new ones must look like part of the same set — same border, same gloss, same light, same scale. They must look like REAL die-cut vinyl stickers under soft light, not flat icons.

ATTACHED REFERENCES — how to use each group
1. Frutopia photos (Frutopia_IG-01, Frutopia_IG-02_copy, Frutopia_IG-05, IMG_9550_copy, Ilustracio_n_sin_ti_tulo_4, AD-BuisinessCards, Free_Postcards_in_Hand_Mockup, postss, Unmark_Magazine, web-36, Frutopiaaa): take the STICKER ATTITUDE only — hand-cut irregular shapes, bold hand-lettered words, playful and slightly imperfect, how a real sticker catches light. Do NOT copy their fruits, characters, brand name or colours.
2. Homecoming art (hourglass-day, piggy-day, house-day, wings-day, key-day): take the ILLUSTRATION LANGUAGE — fine ink line #252B3A, flat fills in indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8 and off-white #F6F1E7. No gradients inside the drawing, no other colours.
3. formas-seis-stickers: take ONLY the hand-drawn style of its outlines. Ignore its flat rendering and its text.
4. stk-01 to stk-08: the stickers already made. Match their border, gloss, light direction, lettering and scale exactly.

SHAPES — each sticker may have its own shape, like the attached stk-01 to stk-08 (rounded square, circle, star, oval, hexagon). Use the shape given for each sticker below as a guide; the shape sheet shows the hand-drawn style.

WHAT MAKES IT LOOK REAL (most important)
- Thick off-white (#F6F1E7) die-cut border around the whole shape, about 3% of the sticker width, slightly uneven like a real cut.
- Glossy vinyl: soft light reflection from the top-left, one thin diagonal specular streak, slight darkening toward the bottom-right. Text and illustration sit UNDER the gloss.
- Wear, as listed per sticker: "shiny" = pristine; "crease" = one or two faint creases; "lifted" = one corner slightly peeled up, showing the white paper backing with a small shadow under the fold.
- Transparent background. No table, no surface, no shadow outside the sticker (the app adds it). A hint of sticker thickness on the edge is welcome.

INSIDE EACH STICKER
- Top: the Spanish text given below, hand-lettered bold caps in the Frutopia spirit, 1–2 short lines, spelled exactly as written, with the accents.
- Middle: ONE object in Homecoming style, large, filling the middle of the shape.
- Bottom: the word "homecoming" small, in a bookish serif, and "No. XX" tiny below it. XX is the number at the start of each line in the list below: 09, 13, 15 or 16.
- Nothing else. No extra words, no emoji, no fruit, no faces.

FORMAT
- One sticker per image. 1024×1024 PNG, transparent background, sticker centered and filling about 85%, never cropped. Separate files, not a sheet.
- Same border thickness, same light direction and same scale as stk-01 to stk-08.
- File name: stk-XX.png.
- Generate the 4 as separate images, in number order. Before showing them, compare with stk-01 to stk-08 and keep the style identical.

THE 4 (number · shape · sticker colour / text colour · text · object · wear)
09 · pill · light blue / ink · PRIMER AHORRO · a small glass jar with three coins · lifted
13 · blob · indigo / off-white · PLATA EXTRA · one coin coming down on a small parachute · shiny
15 · star · apricot / ink · 8 HORAS · the attached hourglass (hourglass-day), sand 5% in the bottom bulb · shiny
16 · star · apricot / ink · 1 SEMANA · same hourglass, 15% · shiny

Before showing each image, check: real vinyl look with gloss, the shape given for it in the list, Spanish text exactly as written with accents, one object, transparent background, nothing cropped, no shadow outside the sticker.
```

### Versión de 10 adjuntos (alternativa)

Igual que la completa, solo cambia el bloque «ATTACHED REFERENCES»:

```
You are adding 4 stickers to a collectible sticker set for Homecoming, a personal finance app from Costa Rica. Stickers 01 to 08 already exist and are attached (stk-01 to stk-08): the new ones must look like part of the same set — same border, same gloss, same light, same scale. They must look like REAL die-cut vinyl stickers under soft light, not flat icons.

ATTACHED REFERENCES — only 10 files this time, how to use each
1. Homecoming art (hourglass-day): take the ILLUSTRATION LANGUAGE — fine ink line #252B3A, flat fills in indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8 and off-white #F6F1E7. No gradients inside the drawing, no other colours.
2. formas-seis-stickers: take ONLY the hand-drawn style of its outlines. Ignore its flat rendering and its text.
3. stk-01 to stk-08: the stickers already made. They also carry the STICKER ATTITUDE — hand-cut irregular shapes, bold hand-lettered words, playful and slightly imperfect, how a real sticker catches light. Match their border, gloss, light direction, lettering and scale exactly. Do NOT copy any fruit, character or brand from anywhere.

SHAPES — each sticker may have its own shape, like the attached stk-01 to stk-08 (rounded square, circle, star, oval, hexagon). Use the shape given for each sticker below as a guide; the shape sheet shows the hand-drawn style.

WHAT MAKES IT LOOK REAL (most important)
- Thick off-white (#F6F1E7) die-cut border around the whole shape, about 3% of the sticker width, slightly uneven like a real cut.
- Glossy vinyl: soft light reflection from the top-left, one thin diagonal specular streak, slight darkening toward the bottom-right. Text and illustration sit UNDER the gloss.
- Wear, as listed per sticker: "shiny" = pristine; "crease" = one or two faint creases; "lifted" = one corner slightly peeled up, showing the white paper backing with a small shadow under the fold.
- Transparent background. No table, no surface, no shadow outside the sticker (the app adds it). A hint of sticker thickness on the edge is welcome.

INSIDE EACH STICKER
- Top: the Spanish text given below, hand-lettered bold caps in the Frutopia spirit, 1–2 short lines, spelled exactly as written, with the accents.
- Middle: ONE object in Homecoming style, large, filling the middle of the shape.
- Bottom: the word "homecoming" small, in a bookish serif, and "No. XX" tiny below it. XX is the number at the start of each line in the list below: 09, 13, 15 or 16.
- Nothing else. No extra words, no emoji, no fruit, no faces.

FORMAT
- One sticker per image. 1024×1024 PNG, transparent background, sticker centered and filling about 85%, never cropped. Separate files, not a sheet.
- Same border thickness, same light direction and same scale as stk-01 to stk-08.
- File name: stk-XX.png.
- Generate the 4 as separate images, in number order. Before showing them, compare with stk-01 to stk-08 and keep the style identical.

THE 4 (number · shape · sticker colour / text colour · text · object · wear)
09 · pill · light blue / ink · PRIMER AHORRO · a small glass jar with three coins · lifted
13 · blob · indigo / off-white · PLATA EXTRA · one coin coming down on a small parachute · shiny
15 · star · apricot / ink · 8 HORAS · the attached hourglass (hourglass-day), sand 5% in the bottom bulb · shiny
16 · star · apricot / ink · 1 SEMANA · same hourglass, 15% · shiny

Before showing each image, check: real vinyl look with gloss, the shape given for it in the list, Spanish text exactly as written with accents, one object, transparent background, nothing cropped, no shadow outside the sticker.
```

Alternativa si los stickers vuelven con fondo opaco (no probada; segundo mensaje):

```
Same image, but on one flat solid green #00FF00 background, edge to edge, no shadow outside it and no green anywhere inside the drawing. It is only for cutting out. Keep the white die-cut border of the sticker; only the outside of it is green.
```

## 5 · A3 La casa viva con calle (P0 a P12; va en inglés)

**Estado: lista para usar, con una salvedad.** Pasó cuatro revisiones independientes (13 oct); los arreglos de la cuarta son de texto (la tapa de medidor se probó y se descartó; capas para las dos vistas; chat B con la escena de frente) y no tuvieron quinta pasada. Los 20 bloques son idénticos al archivo fuente (`docs/investigacion/2026-10-12/prompts-casa.md`). Lo que nadie puede comprobar de antemano es cómo responde ChatGPT.

Las 6 preguntas (paso 17, fila T1b del libro) ya están contestadas por Wil (abajo). Lo que devuelve Wil: PNG de 1536×1024 en horizontal, de borde a borde; las piezas sueltas sobre verde #00FF00 para recortar. Se sube todo a `arte/pendientes/casa-calle/` diciendo cuál imagen es cuál.

### Respuestas de Wil a las 6 preguntas (13 oct, 4:30 p. m. hora de Costa Rica) y lo que cambió en los prompts

Sus palabras: «1. El mismo, puede ser en bucle, que pase cada cierto tiempo · 2. De diferentes colores que combinen no? · 3. hagamos las dos, estoy de acuerdo · 4. convertirla · 5. si · 6. si de fijo que sí · 7. ponele unos stickers o grafittis al poste».

| # | Respuesta | Cambio en los prompts |
|---|---|---|
| 1 | El mismo carrito, que pase en bucle cada cierto tiempo | Ninguno. El bucle lo hace la animación, no el dibujo |
| 2 | Vecinos de colores diferentes que combinen | P1: «light-blue walls» → el vecino IZQUIERDO con paredes celestes #DBE5F1 y el DERECHO con paredes crema #F6F1E7, los dos con techo de zinc índigo. P2 los conserva. Elegí esos dos porque nuestra casa es durazno/albaricoque: un vecino albaricoque se confundiría con ella. **Ojo, de noche:** el celeste se oscurece, pero el crema no (queda claro, como una casa con las luces prendidas). **Wil (13 oct, 5:53 p. m.): «si»**, le sirve el crema que de noche no se oscurece |
| 3 | Hacer las dos vistas | P1 (de lado) y P2 (de frente), como estaban. **Wil (13 oct, 5:53 p. m.): «las dos vistas»; las capas P4–P6 se hacen para cada una** |
| 4 | Convertir la noche | No se usa P3 |
| 5 | Sí: la luz pasa igual de día y de noche | Ninguno |
| 6 | Sí, de fijo | Aplicado: P1 y P2 con un transformador índigo en un poste y un rollo de cable en el otro; en P1 el hueco con agua de lluvia índigo con una línea celeste (el celeste solo no se vería sobre la calle celeste); el segundo P11 con dos salpicaduras celestes. **La rejilla (tragante) no entra**: a 340 px no se ve; si la querés igual, decime. **Tampoco entra la tapa de medidor del AyA** que Wil propuso con «tal vez?» (5:53 p. m.): a 340 px mediría unos 8 a 13 px de ancho y 4 a 6 de alto, y el durazno contra la acera celeste da 1,03:1; no se leería. Estimado con las medidas de `house-day.png`, confianza media. Tampoco se pudo ver cómo es una tapa real (la red de este contenedor bloquea los buscadores y la búsqueda web no devolvió descripción). Si querés una, mandame una foto |
| 7 | Stickers o grafitis en el poste | **Retirado por Wil (13 oct, 5:13 p. m. CR): «sin letras ni grafitis entonces».** Los postes quedan lisos; P1 y P2 no piden marcas ni letras en postes ni en paredes |

Después de estos cambios, los bloques P1, P2 y el segundo P11 de abajo son los nuevos. Las preguntas originales quedan más abajo, como historia.

Las preguntas originales y sus recomendaciones quedan en `docs/investigacion/2026-10-12/prompts-casa.md` («Preguntas para vos», historia). Sus cambios **ya están aplicados** en los bloques de abajo: no los repitas.

### Qué adjuntar

| Chat | Prompt | Adjuntos, en este orden |
|---|---|---|
| A | P0 + P1 | `house-day.png` (Imagen 1), `hourglass-day.png`, `tendedero-day.png` |
| A | P2 | la escena del P1 que elegiste (el prompt la llama «the attached scene»); el chat ya tiene las tres de arriba |
| A | P4, P5, P6 | la escena de cada vista con todas sus piezas: un juego con la elegida del P1 (de lado) y otro con la elegida del P2 (de frente) |
| A | Plan B (solo si hace falta) | la escena elegida |
| B | P0 + P10a | la escena elegida **del P2 (de frente), con todas sus piezas** (no la del P4) como Imagen 1, `hourglass-day.png`, `tendedero-day.png` |
| B | P10c | la imagen del zaguate de la manera que ganó (una pose de la prueba) |
| B | los demás | nada |

Carpeta `A3-casa-viva/` (y `A3-casa-viva.zip`): `house-day.png`, `hourglass-day.png`, `tendedero-day.png` (`door-day.png` y `door-night.png` solo servían para el P3, que no se usa).

### Pasos en ChatGPT

1. **Chat A:** mandá el P0 y el P1 en un mensaje, con los adjuntos de la tabla.
2. **Pedí 2 o 3 versiones del P1 (regenerá la respuesta, o escribí «make 2 more variations of this»; quedate en un solo chat) y elegí la que conserva la casa:** techo, ventana cálida, puerta, mecedora, arbusto y agave, con la puerta despejada y sin texto, logos, personas, nubes ni sol. Si trae letras, números o marcas pintadas en los postes o en las paredes, pedí otra o decile «remove all marks, writing and letters from the poles and walls». Después mandá el P2, con la escena del P1 elegida adjunta, y elegí igual. Si en tres intentos la casa sigue cambiando, pasá al Plan B.
3. **Con cada una de las dos vistas (Wil, 13 oct, 5:53 p. m.: «las dos vistas»), en el chat A:** el P4, los dos P5 y el P6 si hace falta, cada uno con la escena de esa vista adjunta (primero todo con la del P1, después todo con la del P2). Si se movió algo más que lo pedido, repetilo.
4. **Chat B (empezalo solo después de elegir la escena del P2, la de frente: sus piezas se dibujan de perfil y calzan con la calle recta; el código las inclina si hace falta para la de lado):** el P0 y el P10a, y después el P10b. Quedate con la manera en que las 4 poses calzan.
5. **En el chat B, uno por mensaje:** el P7, el P8, el P10c (con la imagen del zaguate adjunta) y los dos P11. El segundo P11 y el P9 sin pared van inmediatamente después de su primer mensaje. El P9 y el P12 solo si hacen falta. Revisá que el verde sea parejo, que no haya verde en el dibujo, que tamaño y línea sean como en la escena y que el carro no tenga logo.
6. **Subí todo a `arte/pendientes/casa-calle/`** con nombres así: `P1-v1.png`, `P1-v2.png`, `P2-v1.png`, `P4-lado.png`, `P5-abierta-lado.png`, `P5-cerrada-lado.png`, `P6-lado.png` (si hace falta), `P4-frente.png`, `P5-abierta-frente.png`, `P5-cerrada-frente.png`, `P6-frente.png` (si hace falta), `P7.png`, `P8.png`, `P10a.png`, `P10b-1.png` a `P10b-4.png`, `P10c.png`, `P11-pasa.png`, `P11-hueco.png`, y si se usan `P1-v3.png`, `P2-v2.png`, `P9.png`, `P12.png`, `PlanB.png`; y avisá cuál es cuál.

**P10a y P10b son una prueba de dos maneras** de sacar las poses del zaguate: A, las 4 poses en una imagen; B, una pose por mensaje. Probás las dos y te quedás con la que calce mejor.

### Los prompts (copiados tal cual del archivo)


#### P0 Estilo (primero en cada chat)

```
STYLE for every image in this chat. Match the attached Homecoming art exactly:
- Clean hand-drawn illustration with one uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or double lines, no hatching, no texture, no grain.
- Flat fills only: no gradients, no shading, no cast shadows. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7, plus the ink. No brown, grey or black fills; plants are flat indigo. No green inside the drawing; the plain green background is only for the cut-out pieces.
- Flat, few colours, printed look, with our own shapes. AVOID: label or sticker outlines, oval badges, any oval blue-and-yellow banana sticker.
- No text, letters, numbers, logos, brands or licence-plate characters anywhere. No people.
- Day version only.
```

#### P1 Casa de lado, con vecinos

```
Style as above. No text, no brands, no people.
Keep the house in Image 1 EXACTLY: same 3/4 view, roof, walls, barred windows (the big one glowing warm apricot), door, rocking chair, bush and agave. Only change: move the potted plant aside so the front door is completely clear.
FORMAT: 1536×1024 PNG, edge to edge. House centred, about 60% of the width.
ADD a Costa Rican street, in the same 3/4 view: light-blue sky, no clouds, no sun; a simpler neighbour house each side, cut by the image edge, each with a different wall colour: the LEFT one light-blue #DBE5F1 walls, the RIGHT one off-white #F6F1E7 walls, both with an indigo zinc roof; curb, then a plain light-blue street, edge to edge, with one pothole right of centre holding flat indigo #304DB5 rainwater with one light-blue ripple line; two off-white concrete power poles, an indigo transformer on one pole, a coil of spare cable on the other, sagging ink cables with three clear stretches for birds; no marks or writing on either pole; an old bakery bicycle leaning still on the left neighbour's wall.
No cars, no animals, no birds.
```

#### P2 La misma escena, de frente (después de elegir el mejor P1)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Now the SAME scene seen straight from the front: no 3/4 view, camera a little above the street, so sidewalk and street are horizontal bands. Our house from Image 1 of my first message faces us flat, front door exactly in the centre and completely clear (plant moved aside), no side wall visible. Keep every detail: roof, walls, barred windows (the big one glowing warm apricot), door, columns, plant pot, rocking chair, bush and agave.
Everything else from the attached scene, seen from the front: neighbours (keep their two different wall colours), curb, street with the pothole holding its indigo rainwater, poles (an indigo transformer on one pole, a coil of spare cable on the other, no marks or writing on either pole), cables with three clear stretches, bicycle. Flat light-blue sky, no clouds, no sun.
FORMAT: 1536×1024 landscape PNG, edge to edge. House about 60% of the width.
```

#### P3 Noche generada (NO SE USA: Wil eligió convertirla; si algún día se usa, corregir: el marco crema de door-day también pasa a pizarra en door-night, y el prompt dice lo contrario)

```
Style as in my first message, but this one is the NIGHT version. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the colours, the same way the attached door-day.png becomes door-night.png: ink lines become off-white; light blue (sky, glass, sidewalk, street, neighbour walls) becomes dark slate blue #31405E; indigo, apricot, peach and off-white stay as they are. No moon, no stars, no new lights, no glow. Nothing else changes.
```

#### P4 La escena sin piezas (para recortar)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Remove only these, and continue what is behind them as if they were never there: the rocking chair, the bush, the agave, the bakery bicycle, and the pothole (plain street there). Also turn OFF the warm glow of the big window left of the door: its glass flat light blue like the other windows, bars unchanged. Nothing else changes. Nothing added.
```

#### P5 Cortina abierta (con adjunta la escena de la vista que estás haciendo)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: a simple peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, OPEN, gathered in two soft panels at the sides, most of the glass still showing. The bars stay in front of it. Nothing else changes.
```

#### P5 Cortina cerrada (otro mensaje, con la escena original adjunta)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the original scene, not the curtain image). Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: the same peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, now CLOSED, covering the whole glass, with a few straight vertical ink folds. The bars stay in front of it. Nothing else changes.
```

#### P6 Luz de ventana (solo si la ventana grande salió celeste)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the big window to the LEFT of the door: a lamp is ON inside, so its glass is filled with flat warm apricot #F2A97E behind the bars, as in Image 1 of my first message. No glow outside the window, no rays, no light on the wall. Nothing else changes.
```

#### P7 Yigüirro: posado y volando

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same small bird three times, side by side, well apart, same size: a clay-coloured thrush (yigüirro, Costa Rica's national bird), few big shapes. Back, head and wings apricot #F2A97E, belly peach #F8DCC8, beak apricot, eye and legs ink.
1) perched in profile facing left, wings folded, toes curled as if holding a thin cable (no cable drawn);
2) flying, wings up;
3) flying, wings down.
Scale: as on a cable in Image 1, a bit bigger than life: about a third as long as the front door is wide. No shadow. FORMAT: 1536×1024 PNG.
```

#### P8 Nube

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One simple cloud, centred: off-white #F6F1E7 fill with the ink outline, three soft rounded bumps on top, flat bottom. No shading, no shadow, no other clouds, nothing else in the image.
Scale: as it would float in the sky of Image 1, about a quarter of the image width. FORMAT: 1536×1024 PNG.
```

#### P9 Bici del panadero (reserva): apoyada

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The old bakery bicycle from Image 1, seen from the side, leaning still against a short piece of plain light-blue wall: sturdy indigo #304DB5 frame, big apricot #F2A97E basket on the front with a peach cloth over the bread, a small off-white box on the rear rack, ink tyres with off-white rims. No rider, no writing on the box.
Scale: about as long as the front door in Image 1 is tall. No shadow. FORMAT: 1536×1024 PNG.
```

#### P9 Bici: la misma sin pared (otro mensaje)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the bicycle image you just made. Redraw it EXACTLY identical, same canvas and same position of every line, with the piece of wall removed: plain green #00FF00 where the wall was. The bicycle keeps exactly the same lean, size and shapes; the basket, the cloth, the box and both wheels stay complete. Nothing else changes, nothing added.
```

#### P10a Zaguate: las 4 poses en una imagen (prueba A)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A walk cycle of one dog: FOUR poses in a row, identical size, colours and line, all walking in profile to the LEFT, paws on one ground line:
1) left front and right back legs forward; 2) legs passing under the body; 3) right front and left back legs forward; 4) legs passing again.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a quarter of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

#### P10b Zaguate: una pose (prueba B, una vez)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
ONE dog, centred, walking in profile to the LEFT: left front and right back legs forward.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a quarter of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

#### P10b Zaguate: la pose siguiente (tres veces seguidas)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the dog image you just made. Same dog, EXACTLY the same size, colours, line and place on the canvas, same green background. Only the legs move to the NEXT step of the walk, in this order: (2) legs passing under the body; (3) right front and left back legs forward; (4) legs passing again. Draw only the next step after the last image. Nothing else changes.
```

#### P10c Zaguate: sentado y oliendo

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same dog as in the attached image, EXACTLY the same size, colours and line, in two more poses side by side, well apart:
1) sitting, body in 3/4 view, head turned to us;
2) standing in profile facing LEFT, head down, sniffing the ground.
No collar, no leash. No shadow. FORMAT: 1536×1024 PNG.
```

#### P11 Carrito: pasa de largo

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A small boxy three-door hatchback from the early 1990s, generic: no real make or model, no emblem, blank plate. Side view, front to the RIGHT, wheels perfectly round, ink tyres. Body indigo #304DB5; windows and bumpers light blue; ink rubber side strip; off-white headlight; apricot rear light; plain off-white hubcaps. Old but well kept.
Side by side, same scale: (A) the complete car; (B) the same car with both wheels removed, empty wheel arches; (C) its two wheels alone.
Scale: on the street of Image 1, about 40% as long as the house front. No shadow. FORMAT: 1536×1024 PNG.
```

#### P11 Carrito: cae en el hueco (otro mensaje)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Same green #00FF00 background. The same car as (A) in the image you just made, EXACTLY the same size, colours and line: it has just dropped its FRONT wheel into a pothole. Nose tipped down about 10 degrees, front wheel lower than the rear wheel, body jolted. Two small light-blue splashes of rainwater jump from the front wheel. Do NOT draw the pothole, the road or any shadow: only the car and the two splashes. FORMAT: 1536×1024 PNG.
```

#### P12 Hueco de la calle (reserva)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One pothole in a small patch of the light-blue #DBE5F1 street, seen from the same angle as the street in Image 1: an irregular flattened oval with a broken ink edge and a darker indigo #304DB5 inside. Only a thin rim of street around it, nothing else.
Scale: about half as long as the car. No shadow. FORMAT: 1536×1024 PNG.
```

#### Plan B: la escena sin la casa (si la casa de lado cambia en todas las versiones; no probado)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the one I chose). Redraw it EXACTLY identical: same canvas, same position of every line, but with our house removed: leave its lot empty, with only flat ground and the sidewalk continued. Neighbours, street, poles, cables and everything else unchanged.
```


## Resultado de la segunda revisión de A3 (13 oct)

Revisor independiente: modelo grande (`opus`), esfuerzo `high`; lanzada 22:28 UTC y terminada 22:33 UTC; tool_use id `toolu_01N2GAr2JpEojZAyernjw1LF`. Veredicto: «no se entrega todavía»; 5 hallazgos de texto y varios menores. Arreglado en el mismo turno: el segundo P11 ya no se contradice («only the car and the two splashes»); se borraron las instrucciones de cambiar texto que ya estaban aplicadas; (el grafiti en el poste que arregló esta revisión se quitó después por decisión de Wil, 5:13 p. m.); el transformador y el agua tienen color; el P2 usa «the attached scene» y se adjunta la escena elegida; el P10c usa «the attached image» y lleva el zaguate adjunto; la escena del chat B es la que trae todas sus piezas; el Plan B lleva estilo y «EDIT the attached scene»; las llantas del carro son de tinta; escalas: carro a 40 % del frente de la casa, zaguate a un cuarto de la puerta, yigüirro a un tercio del ancho de la puerta (medidas sobre `house-day.png`, sin probar en ChatGPT); nombres de archivo y qué hacer si la casa cambia. No arreglado: el vecino izquierdo celeste sobre cielo celeste se separa solo por la línea de tinta (dudoso, se ve al generar); la prueba B del zaguate no es independiente de la A porque corren en el mismo chat. Sin revisar: cómo responde ChatGPT y si ve los nombres de los adjuntos. La tercera revisión está abajo.

## Resultado de la tercera revisión de A3 (13 oct, tras quitar el grafiti)

Revisor independiente: modelo grande (`opus`), esfuerzo `high`; lanzada 23:18 UTC y terminada 23:21 UTC; tool_use id `toolu_01HK4pC4jPPV93An8MV2w22f`. Veredicto: «no se entrega todavía», solo por notas, no por los prompts. Comprobó que los 20 bloques son idénticos en los dos archivos (con un script que vio fallar con un cambio de una letra), que los adjuntos de la tabla existen con los mismos píxeles que en el repo, que solo quedan las seis tintas de la paleta, el verde de recorte y la pizarra de la noche, y que ningún prompt pide marcas ni letras en postes o paredes. Hallazgos y arreglo, en el mismo turno: una nota del paquete daba el grafiti por aplicado (corregida); el paquete y el libro se contradecían sobre el estado de las revisiones (puestos al día); un nombre de modelo en `docs/DECISIONES.md` (cambiado a «modelo grande»); la tabla y el paso 5 de la fuente no decían que el P2 lleva la escena adjunta ni que el P10c lleva el zaguate (agregado); dudoso, «Image 1» en el P2 (ahora «Image 1 of my first message», igual que el P6); dudoso, «both poles plain» podía leerse como postes sin transformador (ahora «no marks or writing on either pole»); menores (punto que faltaba, aviso del P3, nombres de archivo de las variantes). No arreglado: el vecino celeste sobre cielo celeste (se ve al generar). Sin revisar: cómo responde ChatGPT ni cómo numera «Image 1» entre mensajes.

## Resultado de la cuarta revisión de A3 (13 oct, tapa de medidor y capas para las dos vistas)

Revisor independiente: modelo grande (`opus`), esfuerzo `high`; lanzada 23:55 UTC y terminada 23:59 UTC; tool_use id `toolu_01HZvUwnqZWLV7sf89fGPMc9`. Veredicto: los prompts se pueden copiar, con tres notas por arreglar. Hallazgo principal: la tapa de medidor casi no se lee. Con las medidas de `house-day.png` (puerta de 105 px, acera de unos 30 px de alto), en la caja de 340 px mediría unos 8 a 13 px de ancho y 4 a 6 de alto, y el durazno contra la acera celeste da 1,03:1 de día (de noche contrasta 7,9:1 y sería la mancha más clara del suelo). Confianza media: depende de cuán grande la dibuje ChatGPT. Por eso se quitó de P1 y P2 (instrucción de Wil: si no se lee, se deja fuera). Tampoco se pudo ver cómo es una tapa real: la red bloquea los buscadores y la búsqueda no devolvió descripción. Arreglado en el mismo turno: el estado del paquete y de la fuente; las filas 2 y 6 de la tabla de respuestas; el chat B ahora usa la escena de frente (P2) como Imagen 1, porque las piezas se dibujan de perfil y la acera del P1 baja unos 3 a 4 grados; los encabezados del P5; los nombres `-lado` y `-frente` también en la fuente. Sin revisar: cómo responde ChatGPT.
