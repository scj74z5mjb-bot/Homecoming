# Prompts de arte para ChatGPT y Astra (13 oct 2026)

Lista de los prompts que Wil tiene que pegar en ChatGPT o Astra. Cada prompt está copiado tal cual de su archivo en git (rama y commit indicados). Para pegar, copiá el bloque de código entero.

Ramas consultadas: `claude/investigacion-finerd` (head 516a5fd, 13 oct 08:32 UTC) y `claude/tablero` (head 86c94f7, 13 oct 08:48 UTC). Ningún prompt aparece solo en el transcript: el del sello que Diseño dio en el chat (13 oct, 07:13 UTC) es idéntico al del archivo.

| | Pieza | Herramienta | Revisión | Bloqueado |
|---|---|---|---|---|
| A1 | Sello «PRO» dorado | ChatGPT o Astra | Pasó (74c5ab3) | No |
| A2 | Stickers 09, 13, 15, 16 | Astra | Pasó (97c4a5b; ajuste menor 3f55877) | No |
| A3 | Casa viva con calle (P0–P12) | ChatGPT | Una pasada; falta otra de `revisor-entrega` | Sí: las 6 preguntas de T1b |
| A4 | Ventana con luna (T2) | ChatGPT | Sin registro de revisión | No |
| A5 | Chorreador o balanza (T3) | ChatGPT | Sin registro de revisión | No |
| A6 | Fotos de O10 | — | No hay prompt | — |

---

## A1. Sello «PRO» dorado (pf1b A)

- **Para qué sirve:** es el sello del PRO. Va en la fila de Tu plata a 44 px y arriba de la hoja del PRO a 72 px. En la maqueta Q hay por ahora una caja punteada que dice «Sello PRO · arte por llegar».
- **Dónde está:** `docs/investigacion/2026-10-13/sello-pro/prompt.md`, en la rama `claude/investigacion-finerd`. Borrador en 54fc706 y versión final en **74c5ab3** (13 oct, 07:13 UTC).
- **Revisión:** sí pasó. El revisor (`revisor-entrega`) dijo «arreglar antes de entregar» y encontró 5 problemas. Se arreglaron en 74c5ab3: la cita quedó solo con lo que dijo Wil, el sello va plano a propósito, hay cifras para que se lea a 44 px, lleva contorno de tinta y bajan a 5 adjuntos en PNG. Nadie revisó la versión arreglada por segunda vez. El 13 oct a las 07:13 UTC se le entregó a Wil en el chat de Diseño.
- **Adjuntar 5 archivos:** `arte/aprobadas/1-nuevas-11-dia/house-day.png`, `arte/aprobadas/1-nuevas-11-dia/key-day.png`, `arte/aprobadas/1-nuevas-11-dia/piggy-day.png`, `arte/stickers/stk-01.png` y `arte/stickers/stk-04.png`.
- **Qué devuelve Wil:** 4 variantes en PNG de 1024×1024 con fondo transparente, llamadas `sello-pro-1.png` a `sello-pro-4.png`. Diseño las reduce a 44 y 72 px, las mira de día y de noche y mide los colores reales.
- **No comprobado:** si ChatGPT o Astra entregan la transparencia y cuántos adjuntos aceptan.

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

---

## A2. Stickers 09, 13, 15 y 16 (Astra)

- **Para qué sirven:** son 4 stickers de logros para la beta (paso 20 del mapa): 09 = primer ahorro; 13 = primer pago extra; 15 = 8 horas a casa; 16 = 40 horas a casa.
- **Dónde está:** `docs/tablero/prompts/stickers-09-13-15-16.md`, **solo en la rama `claude/tablero`**. Borrador en 7c5ec9a. **97c4a5b** (12 oct, 18:18 UTC) dice «con los arreglos de la revisión». Último cambio en **3f55877** (12 oct, 21:02 UTC), que quitó las letras A, C y D de las formas.
- **Revisión:** sí pasó la revisión independiente (97c4a5b). El arreglo posterior de 3f55877 no tiene una revisión registrada; es un cambio chico.
- **Adjuntar, en el mismo mensaje:**
  - las 11 imágenes de `arte/referencias-stickers/1-frutopia-stickers/`;
  - las 5 de `arte/referencias-stickers/2-homecoming-arte/`;
  - la hoja de `arte/referencias-stickers/3-formas/`;
  - los 8 stickers que ya existen, `arte/stickers/stk-01.png` a `stk-08.png`.

  El archivo dice que son 25 adjuntos y que no se sabe si Astra acepta tantos en un mensaje.
- **Estado en el kanban:** la tarjeta `tab-stickers-astra` sigue en «te-toca». La nota de Wil dice: «Esperemos a la noche y yo te pido los prompts».
- **Qué devuelve Wil:** 4 PNG de 1024×1024 con fondo transparente, uno por sticker, llamados `stk-09.png`, `stk-13.png`, `stk-15.png` y `stk-16.png`. Van a `arte/stickers/` y el chat de App los integra con `python herramientas/integrar_stickers.py`. La ortografía se revisa mirando cada sticker: el script no la verifica.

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

---

## A3. La «casa viva»: casa con calle y vecinos (P0 a P12)

- **Para qué sirve:** la Bienvenida viva de la v7.72. Paso 18 del mapa, que **depende del paso 17 (T1b)**.
- **Dónde está:** `docs/investigacion/2026-10-12/prompts-casa.md`, igual en las dos ramas. Borrador en 0f43cc1 y versión final en **1cb1dd8** (12 oct, 14:16 UTC, «arreglos de la revisión»). Este archivo reemplaza a `prompt-t1-como-esta.md` y `prompt-t1-de-frente.md` (`docs/investigacion/2026-10-10/lo-que-preguntaste/`). Esos dos no se usan.
- **Revisión:** pasó una vez, pero **no está lista para entregar**. El archivo dice «Falta otra pasada de `revisor-entrega`».
- **Bloqueado:** siguen abiertas 6 preguntas a Wil (fila T1b del libro):
  1. ¿El carro del hueco es el mismo carrito?
  2. ¿Vecinos en el mismo estilo o más sencillos?
  3. ¿De frente o de lado?
  4. ¿La noche se convierte o se genera?
  5. ¿Cómo se combinan la luz de ventana y 3b?
  6. ¿Van los extras: transformador, rollo, tragante y agua?

  Si Wil contesta alguna de otra forma, el texto de P1, P2 o P11 cambia. Los cambios exactos están en la sección «Preguntas para vos» del archivo.
- **Qué devuelve Wil:** PNG de 1536×1024 en horizontal, de borde a borde. Las piezas sueltas van sobre verde #00FF00 para recortar. Todo se sube a `arte/pendientes/casa-calle/`, diciendo cuál imagen es cuál.

### Qué adjuntar

| Chat | Prompt | Adjuntos, en este orden |
|---|---|---|
| A | P0 + P1, P2 | `arte/aprobadas/1-nuevas-11-dia/house-day.png` (Imagen 1), `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png` |
| A | P3 (solo si se genera la noche) | la escena elegida, `arte/aprobadas/1-nuevas-11-dia/door-day.png`, `arte/aprobadas/2-nuevas-11-noche/door-night.png` |
| A | P4, P5, P6 | la escena elegida |
| B | P0 + P10a | la escena elegida (Imagen 1), `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png` |
| B | los demás | nada |

### Pasos en ChatGPT

1. **Chat A:** mandá el P0 y el P1 en un mensaje, con los adjuntos de la tabla.
2. **Pedí 2 o 3 versiones del P1 y elegí la que conserva la casa:** techo, ventana cálida, puerta, mecedora, arbusto y agave, con la puerta despejada y sin texto, marcas, personas, nubes ni sol. Después mandá el P2 y elegí igual.
3. **Con la vista elegida (pregunta 3), en el chat A:** el P4, los dos P5 y el P6 si hace falta, cada uno con la escena adjunta. Si se movió algo más que lo pedido, repetilo.
4. **Chat B:** el P0 y el P10a, y después el P10b. Quedate con la manera en que las 4 poses calzan.
5. **En el chat B, uno por mensaje:** el P7, el P8, el P10c y los dos P11. El P9 y el P12 solo si hacen falta. Revisá que el verde sea parejo, que no haya verde en el dibujo, que tamaño y línea sean como en la escena y que el carro no tenga logo.
6. **Subí todo a `arte/pendientes/casa-calle/`** y avisá cuál es cuál.

### Los prompts (copiados tal cual del archivo)

#### P0. Estilo (primero en cada chat)

```
STYLE for every image in this chat. Match the attached Homecoming art exactly:
- Clean hand-drawn illustration with one uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or double lines, no hatching, no texture, no grain.
- Flat fills only: no gradients, no shading, no cast shadows. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7, plus the ink. No brown, grey or black fills; plants are flat indigo. No green inside the drawing; the plain green background is only for the cut-out pieces.
- Flat, few colours, printed look, with our own shapes. AVOID: label or sticker outlines, oval badges, any oval blue-and-yellow banana sticker.
- No text, letters, numbers, logos, brands or licence-plate characters anywhere. No people.
- Day version only.
```

#### P1. Casa de lado (como está), con vecinos

```
Style as above. No text, no brands, no people.
Keep the house in Image 1 EXACTLY: same 3/4 view, roof, walls, barred windows (the big one glowing warm apricot), door, rocking chair, bush and agave. Only change: move the potted plant aside so the front door is completely clear.
FORMAT: 1536×1024 PNG, edge to edge. House centred, about 60% of the width.
ADD a Costa Rican street, in the same 3/4 view: light-blue sky, no clouds, no sun; a simpler neighbour house each side, cut by the image edge: light-blue walls, indigo zinc roof; curb, then a plain light-blue street, edge to edge, with one pothole right of centre; two off-white concrete power poles, sagging ink cables with three clear stretches for birds; an old bakery bicycle leaning still on the left neighbour's wall.
No cars, no animals, no birds.
```

#### P2. La misma escena, de frente

Va después de elegir el mejor P1, porque usa «the scene you just made».

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Now the SAME scene seen straight from the front: no 3/4 view, camera a little above the street, so sidewalk and street are horizontal bands. Our house from Image 1 faces us flat, front door exactly in the centre and completely clear (plant moved aside), no side wall visible. Keep every detail: roof, walls, barred windows (the big one glowing warm apricot), door, columns, plant pot, rocking chair, bush and agave.
Everything else from the scene you just made, seen from the front: neighbours, curb, street with the pothole, poles, cables with three clear stretches, bicycle. Flat light-blue sky, no clouds, no sun.
FORMAT: 1536×1024 landscape PNG, edge to edge. House about 60% of the width.
```

#### P3. Noche generada (solo si en la pregunta 4 mantenés «generarla»)

```
Style as in my first message, but this one is the NIGHT version. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the colours, the same way the attached door-day.png becomes door-night.png: ink lines become off-white; light blue (sky, glass, sidewalk, street, neighbour walls) becomes dark slate blue #31405E; indigo, apricot, peach and off-white stay as they are. No moon, no stars, no new lights, no glow. Nothing else changes.
```

#### P4. La escena sin piezas (para recortar)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Remove only these, and continue what is behind them as if they were never there: the rocking chair, the bush, the agave, the bakery bicycle, and the pothole (plain street there). Also turn OFF the warm glow of the big window left of the door: its glass flat light blue like the other windows, bars unchanged. Nothing else changes. Nothing added.
```

#### P5. Cortina, abierta y cerrada

Va en la ventana grande, a la izquierda de la puerta (la misma del prompt del 10 oct). Son dos mensajes, y cada uno lleva la escena elegida adjunta.

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: a simple peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, OPEN, gathered in two soft panels at the sides, most of the glass still showing. The bars stay in front of it. Nothing else changes.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the original scene, not the curtain image). Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: the same peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, now CLOSED, covering the whole glass, with a few straight vertical ink folds. The bars stay in front of it. Nothing else changes.
```

#### P6. Luz de ventana (solo si la ventana grande salió celeste en la escena)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the big window to the LEFT of the door: a lamp is ON inside, so its glass is filled with flat warm apricot #F2A97E behind the bars, as in Image 1 of my first message. No glow outside the window, no rays, no light on the wall. Nothing else changes.
```

#### P7. Yigüirro: posado y volando (W15: más poses)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same small bird three times, side by side, well apart, same size: a clay-coloured thrush (yigüirro, Costa Rica's national bird), few big shapes. Back, head and wings apricot #F2A97E, belly peach #F8DCC8, beak apricot, eye and legs ink.
1) perched in profile facing left, wings folded, toes curled as if holding a thin cable (no cable drawn);
2) flying, wings up;
3) flying, wings down.
Scale: as on a cable in Image 1, a bit bigger than life: about half as long as the front door is wide. No shadow. FORMAT: 1536×1024 PNG.
```

#### P8. Nube

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One simple cloud, centred: off-white #F6F1E7 fill with the ink outline, three soft rounded bumps on top, flat bottom. No shading, no shadow, no other clouds, nothing else in the image.
Scale: as it would float in the sky of Image 1, about a quarter of the image width. FORMAT: 1536×1024 PNG.
```

#### P9. Bici del panadero (de reserva: apoyada, y la misma sin pared)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The old bakery bicycle from Image 1, seen from the side, leaning still against a short piece of plain light-blue wall: sturdy indigo #304DB5 frame, big apricot #F2A97E basket on the front with a peach cloth over the bread, a small off-white box on the rear rack, ink tyres with off-white rims. No rider, no writing on the box.
Scale: about as long as the front door in Image 1 is tall. No shadow. FORMAT: 1536×1024 PNG.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the bicycle image you just made. Redraw it EXACTLY identical, same canvas and same position of every line, with the piece of wall removed: plain green #00FF00 where the wall was. The bicycle keeps exactly the same lean, size and shapes; the basket, the cloth, the box and both wheels stay complete. Nothing else changes, nothing added.
```

#### P10. Zaguate: la prueba de poses (W16) y sus poses (W15)

La prueba compara dos maneras: **A**, las 4 poses en una imagen, y **B**, una pose por mensaje. Quedate con la que calce mejor.

**P10a (prueba A):**

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A walk cycle of one dog: FOUR poses in a row, identical size, colours and line, all walking in profile to the LEFT, paws on one ground line:
1) left front and right back legs forward; 2) legs passing under the body; 3) right front and left back legs forward; 4) legs passing again.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a third of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

**P10b (prueba B):** mandá el primero una vez y el segundo tres veces.

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
ONE dog, centred, walking in profile to the LEFT: left front and right back legs forward.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a third of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the dog image you just made. Same dog, EXACTLY the same size, colours, line and place on the canvas, same green background. Only the legs move to the NEXT step of the walk, in this order: (2) legs passing under the body; (3) right front and left back legs forward; (4) legs passing again. Draw only the next step after the last image. Nothing else changes.
```

**P10c:** sentado y oliendo, con la manera que ganó (si fue la B, una pose por mensaje).

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same dog as in the walk images, EXACTLY the same size, colours and line, in two more poses side by side, well apart:
1) sitting, body in 3/4 view, head turned to us;
2) standing in profile facing LEFT, head down, sniffing the ground.
No collar, no leash. No shadow. FORMAT: 1536×1024 PNG.
```

#### P11. Carrito tico de los 90, genérico (pasa de largo; y cae en el hueco)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A small boxy three-door hatchback from the early 1990s, generic: no real make or model, no emblem, blank plate. Side view, front to the RIGHT, wheels perfectly round. Body indigo #304DB5; windows and bumpers light blue; ink rubber side strip; off-white headlight; apricot rear light; plain off-white hubcaps. Old but well kept.
Side by side, same scale: (A) the complete car; (B) the same car with both wheels removed, empty wheel arches; (C) its two wheels alone.
Scale: on the street of Image 1, about a third as long as the house front. No shadow. FORMAT: 1536×1024 PNG.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Same green #00FF00 background. The same car as (A) in the image you just made, EXACTLY the same size, colours and line: it has just dropped its FRONT wheel into a pothole. Nose tipped down about 10 degrees, front wheel lower than the rear wheel, body jolted. Do NOT draw the pothole, the road or any shadow: only the car. FORMAT: 1536×1024 PNG.
```

#### P12. Hueco de la calle (de reserva, si el de la escena no sirve para tapar la rueda)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One pothole in a small patch of the light-blue #DBE5F1 street, seen from the same angle as the street in Image 1: an irregular flattened oval with a broken ink edge and a darker indigo #304DB5 inside. Only a thin rim of street around it, nothing else.
Scale: about half as long as the car. No shadow. FORMAT: 1536×1024 PNG.
```

**Plan B, si la casa de lado cambia en todas las versiones** (no probado): la escena con el terreno vacío, y Claude pone encima la casa aprobada (es integrar).

```
No text, no brands, no people. Same scene, EXACTLY identical, but with our house removed: leave its lot empty, with only flat ground and the sidewalk continued. Neighbours, street, poles, cables and everything else unchanged.
```

---

## A4. Ventana con luna (T2)

- **Para qué sirve:** la franja de arte de noche de la tarjeta de pago en Hoy. Hoy de noche sigue saliendo el sol. Paso 19 del mapa y fila T2 del libro.
- **Dónde está:** `docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md`, en las dos ramas. Commit **6c99769** (8 oct). Ese commit es el borde del historial poco profundo, así que el original puede ser anterior.
- **Revisión:** no encontré ningún registro de revisión independiente. El libro dice «12 oct: entregado en el chat para copiar y en el resumen gráfico».
- **Idioma:** este prompt va **en español**. En el archivo es una cita con «>»; aquí va como bloque.
- **Adjuntar 2 imágenes:** `arte/aprobadas/1-nuevas-11-dia/sunrise-day.png` (el dibujo) y `arte/aprobadas/2-nuevas-11-noche/sunrise-night.png` (los colores de noche).
- **Qué devuelve Wil:** 1 PNG en 4:3 horizontal, idealmente de 1448×1086, con transparencia fuera de la ventana. Si llega de otro tamaño o con fondo, se ajusta al integrarla. Si cambia el dibujo (otra ventana, otra taza, otro encuadre), hay que pedirla otra vez.
- **Si la quiere creciente:** cambiá «luna llena» por «luna creciente» y quitá el punto 3.

```
Te adjunto dos imágenes del mismo dibujo: una ventana abierta, de día y de noche. Quiero la versión de noche otra vez, pero con una luna en vez del sol.

Mantené el dibujo igual que en la imagen de noche: el mismo encuadre y la misma proporción (4:3, horizontal). Mantené también los mismos objetos en el mismo lugar: la ventana, los postigos, la cortina índigo, las montañas, los árboles, el lago, el alféizar y la taza. Usá el mismo estilo plano, con las líneas color crema y los mismos colores.

Cambiá solo esto:
1. En vez del sol con rayos, poné una luna llena, sin rayos, en el mismo lugar donde está el sol: un poco a la derecha del centro, asomando sobre las montañas igual que el sol. Del mismo tamaño que el disco del sol y del mismo color crema.
2. Cuatro o cinco estrellas pequeñas y simples, cerca de la luna, más o menos a la altura donde ahora están los rayos del sol. Que no toquen la luna ni las montañas.
3. En el lago, el reflejo de la luna, en el mismo lugar del reflejo del sol.

No agregues texto, letras, números ni marcas. El fondo de afuera de la ventana debe quedar transparente, como en las imágenes que te adjunto.
```

---

## A5. La balanza de «Tu plan»: chorreador (recomendado) o balanza redibujada (T3)

- **Para qué sirve:** la tarjeta «Tu plan» en Hoy y el paso 5 de Armá tu plan. Paso 19 del mapa y fila T3 del libro.
- **Dónde está:** `arte/prompts/plan-v753.md`, en las dos ramas. Originalmente es de b8bbe4d, con correcciones en 124d476 y 9c35e78 según la bitácora. En el historial que bajé, el commit más viejo que lo toca es 6c99769.
- **Revisión:** no encontré ningún registro de revisión independiente. Se le entregó a Wil el 1 y el 2 oct, y otra vez el 12 oct en el chat y en el resumen gráfico.
- **Adjuntar:** `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png` y `arte/aprobadas/4-nuevas-v732/calc-day.png`. Para el rediseño, también `arte/aprobadas/3-v6-favoritas-9/scale-day.png`.
- **Cómo se manda:** primero el bloque común y después el bloque del objeto. Para el chorreador hay que agregar «balance scale» a la lista AVOID del bloque común.
- **Qué devuelve Wil:** 1 PNG de 1448×1086 (4:3) con fondo transparente con alfa real. Se mira a 96×72 y la versión de noche la saca `herramientas/noche_nueva.py`. Wil elige cuál queda.

### Bloque común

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
```

### 1 · Chorreador de café (recomendado)

```
[paste the COMMON BLOCK above first, and add "balance scale" to its AVOID list]

SUBJECT: a traditional Costa Rican coffee "chorreador": a simple wooden-style stand made as an indigo #304DB5 frame (two legs and a ring on top), holding a cloth coffee filter bag ("bolsita de tela") in off-white #F6F1E7 with a light-blue #DBE5F1 rim.
- Under the filter, a round enamel coffee pot ("olla") in indigo #304DB5 with an off-white rim and a small handle — the large indigo mass.
- Three or four big round apricot #F2A97E drops falling in a straight line from the filter into the pot, evenly spaced: steady, one at a time.
- Inside the pot, the top of the coffee shows as a peach #F8DCC8 ellipse, about two thirds full.
- Next to the pot, small: a closed indigo coffee tin with a peach lid, no label.
- Flat apricot shadow under the stand and the pot.
Feeling: calm, patient, homemade; slow and steady wins. No steam swirls, no hands, no table, no mug, no kitchen behind.
```

### 2 · Rediseño de la balanza

```
[paste the COMMON BLOCK above first]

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

---

## A6. Fotos de O10: no hay prompt

Las fotos de O10 son capturas de la app hechas con Chromium, no arte para generar. Están en git desde 516a5fd (aviso T031), en `docs/investigacion/2026-10-13/tarjetas-o10/imagenes/`:
- `o4-s1b-hoja-despues-dia.jpg`
- `o4-s1b-cajita-despues-dia.jpg`
- `o4-n585-despues-dia.jpg`
- `o4-o3c-despues-dia.jpg`
- `LEEME.md`

Son 4 archivos únicos; el aviso T031 habla de «6 fotos» porque algunas se repiten entre tarjetas. La tarjeta «¿Ya pagaste?» no lleva foto. Wil no tiene que generar nada para O10.
