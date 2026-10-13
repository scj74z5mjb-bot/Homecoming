# Prompts de la casa con calle (12 oct 2026)

Para ChatGPT (regla 8), con lo que elegiste el 10 oct (LENGUAJE 34–35, T1, W14–W16 y W20). Van en inglés, como `arte/prompts/`, y cada bloque se copia entero.

**Reemplazan a `prompt-t1-como-esta.md` y `prompt-t1-de-frente.md`** (`docs/investigacion/2026-10-10/lo-que-preguntaste/`, commit 86f1950). De esos conservan la puerta despejada (4b), el cielo sin nubes ni sol, la vista 3/4 para vecinos y calle, y los tres tramos de cable para pájaros. Cambian la calle, que pasa a celeste (de noche se oscurece), y el lienzo. Lo que no pediste estaba en la pregunta 6 (Wil lo aceptó el 13 oct).

**Notas:**
- **Lienzo de 1536×1024** (el horizontal de ChatGPT [I]), con la casa al 60 %. El código recorta 4:3 después. Con la casa al 93 % (1b), los vecinos quedan de unos 16 px por lado en la caja de 340 px; al 75 %, de unos 46 px.
- **La puerta queda de unos 69 px de ancho en el lienzo de 1536,** contra 105 en `house-day.png` (1448 de ancho): es otra escala de lienzo, no una puerta más chica en la pantalla (revisión 2). El acercamiento (4b) no está medido: no se sabe cuánto se nota sin maqueta.
- **La cortina y la luz salen por diferencia con la escena,** como ya decía el informe del 8 oct (`Bienvenida viva en loop.md`, l. 120 y 127). La bici y el hueco también, así que el P9 y el P12 quedan de reserva.

## Qué adjuntar

| Chat | Prompt | Adjuntos, en este orden |
|---|---|---|
| A | P0 + P1 | `arte/aprobadas/1-nuevas-11-dia/house-day.png` (Imagen 1), `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png` |
| A | P2 | la escena del P1 que elegiste (el prompt la llama «the attached scene»); el chat ya tiene las tres de arriba |
| A | P3 (solo si se genera la noche) | la escena elegida, `arte/aprobadas/1-nuevas-11-dia/door-day.png`, `arte/aprobadas/2-nuevas-11-noche/door-night.png` |
| A | P4, P5, P6 | la escena de cada vista: la elegida del P1 (de lado) para un juego, la elegida del P2 (de frente) para otro |
| B | P0 + P10a | la escena elegida (Imagen 1), `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png` |
| B | P10c | la imagen del zaguate de la pose que ganó |
| B | los demás | nada |

## P0. Estilo (primero en cada chat)

```
STYLE for every image in this chat. Match the attached Homecoming art exactly:
- Clean hand-drawn illustration with one uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or double lines, no hatching, no texture, no grain.
- Flat fills only: no gradients, no shading, no cast shadows. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7, plus the ink. No brown, grey or black fills; plants are flat indigo. No green inside the drawing; the plain green background is only for the cut-out pieces.
- Flat, few colours, printed look, with our own shapes. AVOID: label or sticker outlines, oval badges, any oval blue-and-yellow banana sticker.
- No text, letters, numbers, logos, brands or licence-plate characters anywhere. No people.
- Day version only.
```

## P1. Casa de lado (como está), con vecinos

```
Style as above. No text, no brands, no people.
Keep the house in Image 1 EXACTLY: same 3/4 view, roof, walls, barred windows (the big one glowing warm apricot), door, rocking chair, bush and agave. Only change: move the potted plant aside so the front door is completely clear.
FORMAT: 1536×1024 PNG, edge to edge. House centred, about 60% of the width.
ADD a Costa Rican street, in the same 3/4 view: light-blue sky, no clouds, no sun; a simpler neighbour house each side, cut by the image edge, each with a different wall colour: the LEFT one light-blue #DBE5F1 walls, the RIGHT one off-white #F6F1E7 walls, both with an indigo zinc roof; curb, then a plain light-blue street, edge to edge, with one pothole right of centre holding flat indigo #304DB5 rainwater with one light-blue ripple line; two off-white concrete power poles, an indigo transformer on one pole, a coil of spare cable on the other, sagging ink cables with three clear stretches for birds; no marks or writing on either pole; on the sidewalk between the house and the curb, to the right of the front door, one small water-meter box lid set flush in the ground, drawn flat in the same perspective as the sidewalk: a plain peach #F8DCC8 rectangle (not round) with an ink outline, one thin inner rectangle and two small oval finger holes, no letters, no numbers, no logo; an old bakery bicycle leaning still on the left neighbour's wall.
No cars, no animals, no birds.
```

## P2. La misma escena, de frente

Va después de elegir el mejor P1. Mandalo con la escena elegida del P1 adjunta (el prompt la llama «the attached scene») y con las imágenes del chat.

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Now the SAME scene seen straight from the front: no 3/4 view, camera a little above the street, so sidewalk and street are horizontal bands. Our house from Image 1 of my first message faces us flat, front door exactly in the centre and completely clear (plant moved aside), no side wall visible. Keep every detail: roof, walls, barred windows (the big one glowing warm apricot), door, columns, plant pot, rocking chair, bush and agave.
Everything else from the attached scene, seen from the front: neighbours (keep their two different wall colours), curb, street with the pothole holding its indigo rainwater, poles (an indigo transformer on one pole, a coil of spare cable on the other, no marks or writing on either pole), cables with three clear stretches, bicycle, and the small peach water-meter box lid (rectangle, two finger holes, no letters) set flush in the sidewalk right of the door. Flat light-blue sky, no clouds, no sun.
FORMAT: 1536×1024 landscape PNG, edge to edge. House about 60% of the width.
```

## P3. Noche generada (NO SE USA: Wil eligió convertirla el 13 oct; si algún día se usa, corregir: el marco crema de door-day también pasa a pizarra en door-night, y el prompt dice lo contrario)

```
Style as in my first message, but this one is the NIGHT version. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the colours, the same way the attached door-day.png becomes door-night.png: ink lines become off-white; light blue (sky, glass, sidewalk, street, neighbour walls) becomes dark slate blue #31405E; indigo, apricot, peach and off-white stay as they are. No moon, no stars, no new lights, no glow. Nothing else changes.
```

## P4. La escena sin piezas (para recortar)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Remove only these, and continue what is behind them as if they were never there: the rocking chair, the bush, the agave, the bakery bicycle, and the pothole (plain street there). Also turn OFF the warm glow of the big window left of the door: its glass flat light blue like the other windows, bars unchanged. Nothing else changes. Nothing added.
```

## P5. Cortina, abierta y cerrada

Va en la ventana grande, a la izquierda de la puerta (la misma del prompt del 10 oct). Son dos mensajes, y cada uno lleva la escena elegida adjunta.

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: a simple peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, OPEN, gathered in two soft panels at the sides, most of the glass still showing. The bars stay in front of it. Nothing else changes.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the original scene, not the curtain image). Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: the same peach #F8DCC8 curtain inside the big window to the LEFT of the door, behind the bars, now CLOSED, covering the whole glass, with a few straight vertical ink folds. The bars stay in front of it. Nothing else changes.
```

## P6. Luz de ventana (solo si la ventana grande salió celeste en la escena)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the big window to the LEFT of the door: a lamp is ON inside, so its glass is filled with flat warm apricot #F2A97E behind the bars, as in Image 1 of my first message. No glow outside the window, no rays, no light on the wall. Nothing else changes.
```

## P7. Yigüirro: posado y volando (W15: más poses)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same small bird three times, side by side, well apart, same size: a clay-coloured thrush (yigüirro, Costa Rica's national bird), few big shapes. Back, head and wings apricot #F2A97E, belly peach #F8DCC8, beak apricot, eye and legs ink.
1) perched in profile facing left, wings folded, toes curled as if holding a thin cable (no cable drawn);
2) flying, wings up;
3) flying, wings down.
Scale: as on a cable in Image 1, a bit bigger than life: about a third as long as the front door is wide. No shadow. FORMAT: 1536×1024 PNG.
```

## P8. Nube

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One simple cloud, centred: off-white #F6F1E7 fill with the ink outline, three soft rounded bumps on top, flat bottom. No shading, no shadow, no other clouds, nothing else in the image.
Scale: as it would float in the sky of Image 1, about a quarter of the image width. FORMAT: 1536×1024 PNG.
```

## P9. Bici del panadero (de reserva: apoyada, y la misma sin pared)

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

## P10. Zaguate: la prueba de poses (W16) y sus poses (W15)

La prueba compara dos maneras: **A**, las 4 poses en una imagen, y **B**, una pose por mensaje. Quedate con la que calce mejor.

**P10a (prueba A):**

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A walk cycle of one dog: FOUR poses in a row, identical size, colours and line, all walking in profile to the LEFT, paws on one ground line:
1) left front and right back legs forward; 2) legs passing under the body; 3) right front and left back legs forward; 4) legs passing again.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a quarter of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

**P10b (prueba B):** mandá el primero una vez y el segundo tres veces.

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
ONE dog, centred, walking in profile to the LEFT: left front and right back legs forward.
Dog: a medium-sized Costa Rican mutt (zaguate), one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
Scale: its back reaches a quarter of the front door's height in Image 1. No shadow. FORMAT: 1536×1024 PNG.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the dog image you just made. Same dog, EXACTLY the same size, colours, line and place on the canvas, same green background. Only the legs move to the NEXT step of the walk, in this order: (2) legs passing under the body; (3) right front and left back legs forward; (4) legs passing again. Draw only the next step after the last image. Nothing else changes.
```

**P10c:** sentado y oliendo, con la manera que ganó (si fue la B, una pose por mensaje).

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
The same dog as in the attached image, EXACTLY the same size, colours and line, in two more poses side by side, well apart:
1) sitting, body in 3/4 view, head turned to us;
2) standing in profile facing LEFT, head down, sniffing the ground.
No collar, no leash. No shadow. FORMAT: 1536×1024 PNG.
```

## P11. Carrito tico de los 90, genérico (pasa de largo; y cae en el hueco)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
A small boxy three-door hatchback from the early 1990s, generic: no real make or model, no emblem, blank plate. Side view, front to the RIGHT, wheels perfectly round, ink tyres. Body indigo #304DB5; windows and bumpers light blue; ink rubber side strip; off-white headlight; apricot rear light; plain off-white hubcaps. Old but well kept.
Side by side, same scale: (A) the complete car; (B) the same car with both wheels removed, empty wheel arches; (C) its two wheels alone.
Scale: on the street of Image 1, about 40% as long as the house front. No shadow. FORMAT: 1536×1024 PNG.
```

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Same green #00FF00 background. The same car as (A) in the image you just made, EXACTLY the same size, colours and line: it has just dropped its FRONT wheel into a pothole. Nose tipped down about 10 degrees, front wheel lower than the rear wheel, body jolted. Two small light-blue splashes of rainwater jump from the front wheel. Do NOT draw the pothole, the road or any shadow: only the car and the two splashes. FORMAT: 1536×1024 PNG.
```

## P12. Hueco de la calle (de reserva, si el de la escena no sirve para tapar la rueda)

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out.
One pothole in a small patch of the light-blue #DBE5F1 street, seen from the same angle as the street in Image 1: an irregular flattened oval with a broken ink edge and a darker indigo #304DB5 inside. Only a thin rim of street around it, nothing else.
Scale: about half as long as the car. No shadow. FORMAT: 1536×1024 PNG.
```

**Plan B, si la casa de lado cambia en todas las versiones** (no probado): la escena con el terreno vacío, y Claude pone encima la casa aprobada (es integrar).

```
Style as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the one I chose). Redraw it EXACTLY identical: same canvas, same position of every line, but with our house removed: leave its lot empty, with only flat ground and the sidewalk continued. Neighbours, street, poles, cables and everything else unchanged.
```

---

## Pasos en ChatGPT

1. **Chat A:** mandá el P0 y el P1 en un mensaje, con los adjuntos de la tabla.
2. **Pedí 2 o 3 versiones del P1 y elegí la que conserva la casa** (techo, ventana cálida, puerta, mecedora, arbusto, agave), con la puerta despejada y sin texto, logos, personas, nubes ni sol. Si trae letras, números o marcas pintadas en los postes o en las paredes, pedí otra o decile «remove all marks, writing and letters from the poles and walls». Después mandá el P2 y elegí igual.
3. **Con cada una de las dos vistas (Wil, 13 oct, 5:53 p. m.: «las dos vistas»),** en el chat A: el P4, los dos P5 y el P6 si hace falta, cada uno con la escena de esa vista adjunta (primero todo con la del P1, después todo con la del P2). Si se movió algo más que lo pedido, repetilo.
4. **Chat B:** el P0 y el P10a, y después el P10b. Quedate con la manera en que las 4 poses calzan.
5. **En el chat B, uno por mensaje:** el P7, el P8, el P10c (con la imagen del zaguate adjunta) y los dos P11 (el P9 y el P12 solo si hacen falta). Revisá que el verde sea parejo, que no haya verde en el dibujo, que tamaño y línea sean como en la escena y que el carro no tenga logo.
6. **Subí todo a `arte/pendientes/casa-calle/`** y avisame cuál es cuál.

## Qué hace Claude después

1. **Recorta 4:3,** al 93 % y con los vecinos a la vista. Saca las piezas de la escena por diferencia con el P4 y el P5 (como `casa_v740.py`) y las sueltas por el verde; al carro le separa la carrocería y las ruedas.
2. **Pasa a noche según la pregunta 4 y mide:** fondo más piezas igual a la escena, colores y línea. Cada prueba se ve fallar una vez.
3. **Arma la maqueta** a 320, 360 y 390 px en un enlace aparte. A la app va solo con tu visto bueno, y después del spec (regla 1).

## Respuestas de Wil (13 oct, 4:30 p. m. CR)

«1. El mismo, puede ser en bucle, que pase cada cierto tiempo · 2. De diferentes colores que combinen no? · 3. hagamos las dos, estoy de acuerdo · 4. convertirla · 5. si · 6. si de fijo que sí · 7. ponele unos stickers o grafittis al poste». Ya aplicado: P1 (vecino izquierdo celeste #DBE5F1, derecho crema #F6F1E7, techo índigo; transformador y rollo; hueco con agua; los postes lisos), P2 (lo mismo) y el segundo P11 (salpicaduras). Sin P3 (la noche se convierte). Sin rejilla. Pedido 7 (stickers o grafitis al poste): primero se aplicó como marcas de grafiti sin letras; Wil lo retiró (13 oct, 5:13 p. m. CR: «sin letras ni grafitis entonces»), así que los postes quedan lisos y ningún prompt pide marcas ni letras en postes o paredes. De noche el vecino crema no se oscurece (nota para Wil). Contestado el 13 oct, 5:53 p. m.: capas para las dos vistas; el crema de noche «si»; sin rejilla, pero con una tapa de medidor de agua en la acera (sin letras ni logo).

## Preguntas para vos (historia: contestadas arriba; sus cambios ya están aplicados en los prompts, no se repiten)

1. **¿El carro que cae en el hueco es el mismo carrito que pasa de largo (2b)?** Recomiendo el mismo: es una pieza, con menos poses que tienen que calzar. Dijiste «otro carro», y no sé si es otro carro u otra pasada. Si es otro, en el primer P11 cambiá «A small boxy three-door hatchback from the early 1990s» por «A small old pickup truck from the 1990s», y «Body indigo #304DB5» por «Body apricot #F2A97E».
2. **¿Vecinos en el mismo estilo, o más apagados?** Recomiendo el mismo estilo, más sencillos y con paredes celestes. «Apagados» pide grises, que están fuera de la paleta; el celeste se queda atrás de día y se oscurece de noche. Si los querés iguales de detallados, en el P1 cambiá «a simpler neighbour house each side, cut by the image edge: light-blue walls, indigo zinc roof» por «a neighbour house each side, cut by the image edge, as detailed as ours, off-white walls, indigo zinc roof». Ojo: el crema queda claro de noche.
3. **¿La de frente reemplaza a la de lado, o elegís al verlas?** Wil contestó (13 oct, 5:53 p. m.): «las dos vistas», y las capas (P4–P6) se hacen para las dos. Para animar me inclino por la de frente [I]: la calle queda recta, la puerta al centro y las ruedas redondas.
4. **Noche: en W20 dijiste «a», que hay que generarla.** Te propongo lo contrario: convertirla con el método de `herramientas/noche_nueva.py`. La mecedora, las plantas, la bici, el hueco, la cortina y la luz tienen que calzar al píxel de día y de noche. Una noche generada es otro dibujo: habría que generar de noche también el P4 y el P5, y no calzarían. ¿Convertimos, o generamos con el P3?
5. **Luz de ventana y 3b.** 3b dice «de noche sin luces», y en el 7 elegiste la luz de ventana para el loop. No sé si 3b descartaba solo los faros y la ventana que se enciende cuando llega el carro (así estaba planteada la opción), o toda luz de noche. Recomiendo que la luz pase igual de día y de noche. ¿Así?
6. **¿Querés transformador, rollo de cable de reserva, tragante con rejilla y agua en el hueco con salpicadura?** No los pediste, y los prompts van sin ellos. Recomiendo sí al transformador y al rollo, que hacen ticos los cables, y al agua con salpicadura, porque así se entiende la caída. No a la rejilla: a 340 px no se ve. Si decís que sí:
   - en el P1 y el P2, agregá «a transformer on one pole, a coil of spare cable on the other»;
   - en el P1, cambiá «one pothole» por «one pothole with rainwater»;
   - en el segundo P11, agregá «Two small light-blue splashes of rainwater jump from the front wheel».

## No comprobado

- Cómo responde ChatGPT; el recorte depende del resultado.
- Que 1536×1024 sea su tamaño horizontal.
- Que dibuje chicas las piezas chicas.
- Que, al editar, no cambie nada más que lo pedido.
- Que calcen las poses del zaguate.
- El acercamiento con una puerta de 69 px.
- Nada en iPhone.
- La tercera pasada de `revisor-entrega` (13 oct) se hizo y sus arreglos de texto están aplicados; no hubo cuarta pasada. Resultado en `pendientes-arte-wil-2026-10-13.md`.

## Fuentes

- `CLAUDE.md`: reglas 8 y 9 y la paleta.
- `LENGUAJE.md`: puntos 34 y 35.
- `docs/DECISIONES.md`: T1, W14, W15 «a» y W16 «a» (l. 29–30), y W20 «a» (l. 34).
- `docs/investigacion/2026-10-09/pendientes-wilmer/lista.md`: l. 29–30 y 40.
- `bienvenida-viva/animacion-natural.md` (4 poses de patas) y `maqueta-brief.md`.
- `Bienvenida viva en loop.md`: sus prompts y las l. 120 y 127.
- Los prompts T1 del 10 oct.
- El spec, 6e9 H.
- Las herramientas `casa_v740.py` y `noche_nueva.py`.
- Los prompts `plan-v753.md` y `arte-v729.md`.
- `docs/ESTADO.md` §9.
- Las imágenes de la casa y de la puerta, medidas.

**Texto nuevo:** ninguno en la app. Solo los nombres P0–P12 y la carpeta `arte/pendientes/casa-calle/`.

## Cómo llegué aquí

- **Supuse que el 93 % es de la imagen de la casa:** el dibujo ocupa 1410 de 1448 px, y de ahí salen los 16 y los 46 px.
- **Pesé más que las piezas calcen** que tu «generarla»; por eso fue pregunta (Wil contestó «convertirla»).
- **Sesgo:** tiendo a lo barato.
