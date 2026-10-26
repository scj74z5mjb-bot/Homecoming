# Prompt para Astra — stickers de logro (26)

Copiado tal cual del chat del 2026-09-26 («Dame el prompt actualizado entonces»).

**Al día el 15 oct 2026 (spec 6i, «09 a 26»):** los stickers 09 a 26 no se hicieron en Astra. Los generó el chat de Diseño con el modelo de imagen de Weave, uno por uno, con prompts propios que copian el estilo de 01 a 08; esos prompts están en `docs/investigacion/2026-10-15/weave/NOTAS.md` (rama de Diseño). La lista de abajo se puso al día con lo que Wilmer aprobó: gallo en vez del reloj de arena en 15 a 21 (con sol en 15 y 16, y lunas en 17 a 21; media luna en el 20), chorreador en el 24, hoja del tamal índigo en el 26 y la forma del 09 en 09 a 12. El resto del prompt es el de Astra, sin cambios.

Adjuntá en el mismo mensaje todo lo que hay en el zip de referencias: las 11 imágenes de `1-frutopia-stickers`, las 5 de `2-homecoming-arte` y la hoja de `3-formas`.

```
You are making a collectible sticker set for Homecoming, a personal finance app from Costa Rica. 26 stickers. They must look like REAL die-cut vinyl stickers under soft light, not flat icons.

ATTACHED REFERENCES — how to use each group
1. Frutopia photos (Frutopia_IG-01, Frutopia_IG-02_copy, Frutopia_IG-05, IMG_9550_copy, Ilustracio_n_sin_ti_tulo_4, AD-BuisinessCards, Free_Postcards_in_Hand_Mockup, postss, Unmark_Magazine, web-36, Frutopiaaa): take the STICKER ATTITUDE only — hand-cut irregular shapes, bold hand-lettered words, playful and slightly imperfect, how a real sticker catches light. Do NOT copy their fruits, characters, brand name or colours.
2. Homecoming art (hourglass-day, piggy-day, house-day, wings-day, key-day): take the ILLUSTRATION LANGUAGE — fine ink line #252B3A, flat fills in indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8 and off-white #F6F1E7. No gradients inside the drawing, no other colours.
3. formas-seis-stickers: take ONLY the six outlines. Ignore its flat rendering and its text.

SHAPES — only these six, from the shape sheet: A pointed star (irregular burst), B oval, C pill, D blob, E label/tag, F big star. Hand-drawn, never geometric.

WHAT MAKES IT LOOK REAL (most important)
- Thick off-white (#F6F1E7) die-cut border around the whole shape, about 3% of the sticker width, slightly uneven like a real cut.
- Glossy vinyl: soft light reflection from the top-left, one thin diagonal specular streak, slight darkening toward the bottom-right. Text and illustration sit UNDER the gloss.
- Wear, as listed per sticker: "shiny" = pristine; "crease" = one or two faint creases; "lifted" = one corner slightly peeled up, showing the white paper backing with a small shadow under the fold.
- Transparent background. No table, no surface, no shadow outside the sticker (the app adds it). A hint of sticker thickness on the edge is welcome.

INSIDE EACH STICKER
- Top: the Spanish text given below, hand-lettered bold caps in the Frutopia spirit, 1–2 short lines, spelled exactly as written, with the accents.
- Middle: ONE object in Homecoming style, large, filling the middle of the shape.
- Bottom: the word "homecoming" small, in a bookish serif, and "No. XX" tiny below it.
- Nothing else. No extra words, no emoji, no fruit, no faces.

FORMAT
- One sticker per image. 1024×1024 PNG, transparent background, sticker centered and filling about 85%, never cropped. Separate files, not a sheet.
- Same border thickness, same light direction and same scale across all 26, so they read as one collection.
- File name: stk-XX.png.
- Generate them in batches of 4 as separate images, in number order. Before each batch, compare with the previous batch and keep the style identical.

THE 26 (number · shape · sticker colour / text colour · text · object · wear)
01 · E label · apricot / ink · MI PLAN · a folded paper map with a route drawn on it · shiny
02 · E label · apricot / ink · LO BÁSICO · a grocery bag with bread and a paper receipt · crease
03 · E label · apricot / ink · PRIMER PAGO · a hand placing one coin on a counter · lifted
04 · B oval · indigo / off-white · 1 MES AL DÍA · one calendar page · shiny
05 · B oval · indigo / off-white · 2 MESES · two calendar pages fanned · crease
06 · B oval · indigo / off-white · 3 MESES · three calendar pages fanned · lifted
07 · B oval · indigo / off-white · 6 MESES · six calendar pages fanned · shiny
08 · B oval · indigo / off-white · 52 SEMANAS · a wall calendar with twelve torn pages beside it · crease
09 · scalloped badge (8 soft bumps) · light blue / ink · PRIMER AHORRO · a small glass jar with three coins · lifted
10 · same scalloped badge as 09 · light blue / ink · 1 MES · one bed mattress · shiny
11 · same scalloped badge as 09 · light blue / ink · 2 MESES · two bed mattresses stacked · crease
12 · same scalloped badge as 09 · light blue / ink · 3 MESES · three bed mattresses stacked · lifted
13 · D blob · indigo / off-white · PLATA EXTRA · one coin coming down on a small parachute · shiny
14 · D blob · indigo / off-white · 5 EXTRAS · five coins on parachutes · crease
15 · A star · apricot / ink · 8 HORAS · a rooster crowing on a fence post, a half sun rising behind it · shiny
16 · A star · apricot / ink · 1 SEMANA · the same rooster, a full sun higher in the sky · shiny
17 · A star · apricot / ink · 1 MES · the same rooster, one full moon · crease
18 · A star · apricot / ink · 2 MESES · the same rooster, two full moons · shiny
19 · A star · apricot / ink · 3 MESES · the same rooster, three full moons · crease
20 · A star · apricot / ink · MEDIO AÑO · the same rooster, one half moon · shiny
21 · F big star · apricot / ink · UN AÑO · the same rooster, twelve tiny full moons in an arc (the approved image also has two hollow rings at the ends) · shiny
22 · D blob · indigo / off-white · UNA MENOS · one broken chain link · lifted
23 · F big star · indigo / off-white · EN CASA · the attached Costa Rican house with a lit window · shiny
24 · D blob · ink #252B3A / off-white · MADRUGADOR · a Costa Rican chorreador dripping coffee into a cup · shiny
25 · D blob · ink / off-white · DOS DE UNO · two pay envelopes, one on top of the other · crease
26 · D blob · ink / off-white · DICIEMBRE · a tamal wrapped in an indigo banana leaf · lifted

Before showing each image, check: real vinyl look with gloss, one of the six shapes, Spanish text exactly as written with accents, one object, transparent background, nothing cropped, no shadow outside the sticker.
Start with batch 1: stickers 01 to 04.
```
