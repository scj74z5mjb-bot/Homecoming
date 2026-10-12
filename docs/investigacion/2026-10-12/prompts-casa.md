# Prompts de la casa con calle (12 oct 2026)

Para ChatGPT. Regla 8: el arte lo dibuja ChatGPT; el código recorta, pasa a noche y mide. Sale de lo que elegiste el 10 oct (`LENGUAJE.md` 34 y 35, `DECISIONES.md` T1): 1b, 2b, 3b, 4b, 5b, 6b, las seis piezas del 7, 8a, W14 (la bici quieta y el carro que cae en un hueco) y T1 (vecinos, calle, acera y cables ticos; de lado y de frente).

**Cómo se usan:**
- Cada bloque se copia entero, y arriba de cada uno dice qué adjuntar.
- Van en inglés, como los de `arte/prompts/` y los del informe del 8 oct.
- Llevan mis recomendaciones de las 3 preguntas del final. Si elegís otra cosa, cada pregunta trae el cambio.

**La casa de hoy (la miré; los prompts la conservan):** un piso en vista 3/4 desde la izquierda. Tiene techo de zinc índigo a dos aguas con canoa y bajante, paredes durazno con zócalo albaricoque y un corredor con tres columnas crema, murito y piso de mosaico azul y blanco en la entrada. La puerta es índigo, de dos tableros, con perilla albaricoque. Las tres ventanas llevan reja índigo con una voluta al centro: la grande, a la izquierda de la puerta, tiene el vidrio cálido albaricoque; las otras dos, celeste. Hay una mecedora de mimbre a la derecha del corredor y una planta índigo en maceta albaricoque junto a la puerta. A la izquierda, el arbusto y el agave índigo, sobre una sombra albaricoque. Abajo, la acera celeste con su cordón. Sin cielo: el fondo es transparente.

**Tamaño: 1536×1024, horizontal, en todos.** Por qué:
- **Es el horizontal de ChatGPT** [I, no lo comprobé hoy]. El 1448×1086 de la casa de hoy no lo da exacto (nota de `prompt-ventana-luna.md`).
- **El recorte se decide después.** La casa va al ~60 % del ancho, con aire a los lados, y el código recorta 4:3 al tamaño que elijas en la maqueta, sin generar otra vez. Recortar es integrar, no dibujar. Ojo, la cuenta [I]:
  - con la casa al 93 % (1b), los vecinos quedan en una tira de unos 16 px por lado en la caja de 340 px;
  - con la casa al 75 %, quedan unos 42 px por lado.

  T1 (vecinos) choca un poco con 1b. Con 1536 px alcanza: al 93 %, el recorte mide unos 1020 px para los 1020 puntos de pantalla de un iPhone (340 × 3).
- **Todo en el mismo lienzo y a la escala de la escena,** para que la línea salga del mismo grosor que la casa. Si se agranda o se achica una pieza, la línea cambia; ya pasó con los niveles del tarrito, que venían con la línea 3 veces más gruesa.
- **Vertical (1024×1536), no:** la bienvenida es horizontal, y lo vertical saca «Empezar» de la pantalla (F5).

**Dos cosas que hago distinto de lo pedido:**
- **La cortina y la luz no van sobre fondo liso:** van como edición de la escena (4b y 4c), porque tienen que calzar al píxel con la ventana. En la v7.40, las piezas sueltas «venían más grandes, corridas y la mecedora cortada» (spec 6e9 H).
- **La bici y el hueco ya salen de la escena,** por diferencia con 4a. Sus prompts sueltos (4f y 4i) quedan de reserva.

---

## 0. Estilo (pegalo primero en cada chat nuevo)

Por qué así lo de la «etiqueta de fruta»: ese lenguaje (contorno troquelado, brillo) es de los stickers. Para la escena tomo solo el aspecto de impreso plano y pocos colores, sin la forma de etiqueta (regla 9).

Adjuntá: `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png` y `arte/aprobadas/4-nuevas-v732/tendedero-day.png` (solo estilo), además de lo que pida el prompt que va con este bloque.

```
STYLE for every image in this chat. Match the attached Homecoming art exactly:
- Clean hand-drawn illustration with one uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or double lines, no hatching, no texture, no grain.
- Flat fills only: no gradients, no shading, no cast shadows. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7, plus the ink. No green, brown, grey or black fills; plants are flat indigo.
- The flat, few-colour printed look of a vintage fruit-crate label, but with our own shapes: no label or sticker outline, no oval badge, never an oval blue-and-yellow banana sticker.
- No text, letters, numbers, logos, brands or licence-plate characters anywhere. No people.
- Day version only.
```

## 1. Casa de lado (como está) con vecinos

Chat nuevo (A). Adjuntá, en este orden: `arte/aprobadas/1-nuevas-11-dia/house-day.png` (va primero: es la Imagen 1), `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png` y `arte/aprobadas/4-nuevas-v732/tendedero-day.png`. Pegá el bloque 0 y este en el mismo mensaje.

```
Style as above. No text, no brands, no people.
Image 1 is our approved house. Keep it EXACTLY: same 3/4 angle, roof, walls, barred windows (the big one glowing warm apricot), door, columns, tile step, plant pot, rocking chair, bush and agave.
FORMAT: 1536×1024 landscape PNG, edge to edge. House centred, about 60% of the width.
ADD a Costa Rican street:
- flat light-blue sky;
- a simpler neighbour house each side, cut by the image edge: light-blue walls, indigo zinc roof;
- curb, gutter with a drain grate, plain light-blue street across the full width with one rainwater pothole, right of centre;
- two off-white concrete power poles beside our house; five sagging ink cables, a transformer, a spare-cable coil;
- an old bakery bicycle leaning still against the porch wall, right of the steps.
No cars, no animals.
```

## 2. La misma escena de frente, directo

En el mismo chat A, justo después del 1. No hace falta adjuntar nada: usa la Imagen 1 del primer mensaje.

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Now the SAME scene seen straight from the front: no 3/4 angle, camera a little above the street, so sidewalk and street are horizontal bands. Our house from Image 1 faces us flat, front door exactly in the centre of the image, no side wall visible. Keep every detail: roof, walls, barred windows (the big one glowing warm apricot), door, columns, tile step, plant pot, rocking chair, bush and agave.
Keep everything else from the scene you just made, now seen from the front: neighbours, curb, gutter, drain grate, pothole, poles, cables, transformer, cable coil, bicycle.
FORMAT: landscape 1536×1024 PNG, full scene edge to edge, flat light-blue sky. House about 60% of the image width.
```

## 3. De noche: convertir, no generar (sin prompt)

**Recomiendo convertirla con el método de `herramientas/noche_nueva.py`,** como se hizo en la v7.32 con el tendedero, la calculadora, el dominó y el chanchito. Por qué:
- **Las piezas tienen que calzar de día y de noche, píxel por píxel.** La mecedora, el arbusto, el agave, la bici, el hueco, la cortina y la luz se recortan por diferencia, como en la v7.40. Una noche generada es otro dibujo: las líneas se corren y habría que pedir otra vez todas las capas, ahora de noche.
- **3b es «igual que de día», y eso es justo lo que hace la conversión.** El dibujo queda igual y cambian los colores:
  - la línea pasa a crema;
  - el celeste (cielo, vidrios, acera, calle y paredes de los vecinos) pasa a pizarra #31405E;
  - el índigo, el albaricoque, el durazno y el crema quedan casi iguales.

  Es la noche del resto del arte; la puerta de noche se ve así. Tu casa queda cálida, y los vecinos y la calle se oscurecen.
- **No te cuesta ninguna imagen,** y la regla 8 lo permite: el código «convierte a noche».

**Ojo:**
- **Hoy la casa de la bienvenida no cambia de noche.** `arte/aprobadas/2-nuevas-11-noche/house-night.png` es copia exacta de `house-day.png` desde la subida del 26 sep (ESTADO §9). Lo volví a medir hoy: en la app, día y noche difieren 0,47 sobre 255, que es solo compresión.
- **ESTADO dice que esa casa no se oscurece por código** hasta saber si la subida estuvo mal. La escena nueva no tiene noche aprobada, así que va por conversión, y la ves de noche antes de aprobarla.
- **La ventana grande sigue cálida de noche,** como hoy. Con 3b no hay luces que se encienden.

## 4. Piezas para el loop

### A. Las que salen de la escena (mismo chat A, solo para la vista que elijas)

Adjuntá en cada uno **la escena elegida** (la imagen del 1 o del 2, bajada a tu teléfono). Así ChatGPT edita esa y no la última que hizo.

**4a. La escena sin piezas.** De aquí salen, por diferencia: la mecedora, el arbusto, el agave, la bici, el hueco y la luz de ventana (encendida en la escena y apagada aquí).

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Remove only these, and continue what is behind them as if they were never there: the rocking chair, the bush, the agave, the bakery bicycle, and the pothole (plain street there). Also turn OFF the warm glow of the big window left of the door: its glass flat light blue like the other windows, bars unchanged. Nothing else changes. Nothing added.
```

**4b. Cortina, dos estados.** Va en la ventana de la derecha de la puerta. La abierta queda siempre puesta; el evento la cierra un rato y la vuelve a abrir. Mandá los dos mensajes, adjuntando en cada uno la escena elegida (no la cortina anterior).

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: a simple peach #F8DCC8 curtain inside the window to the RIGHT of the door, behind the bars, OPEN, gathered in two soft panels at the sides, most of the glass still showing. The bars stay in front of it. Nothing else changes.
```

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene (the original scene, not the curtain image). Redraw it EXACTLY identical: same canvas, same position of every line. Add only one thing: the same peach #F8DCC8 curtain inside the window to the RIGHT of the door, behind the bars, now CLOSED, covering the whole glass, with a few straight vertical ink folds. The bars stay in front of it. Nothing else changes.
```

**4c. Luz de ventana, solo si hace falta.** Los dos estados ya salen de la escena (encendida) y de 4a (apagada). Este prompt es solo para cuando la ventana grande salió celeste en la escena. Con 3b, el evento pasa igual de día y de noche.

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the attached scene. Redraw it EXACTLY identical: same canvas, same position of every line. Change only the big window to the LEFT of the door: a lamp is ON inside, so its glass is filled with flat warm apricot #F2A97E behind the bars, as in Image 1 of my first message. No glow outside the window, no rays, no light on the wall. Nothing else changes.
```

### B. Las sueltas (chat nuevo B)

**Primer mensaje:** el bloque 0 y el 4d juntos, con estos adjuntos en este orden:
1. la escena elegida (es la Imagen 1, para la escala);
2. `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`;
3. `arte/aprobadas/4-nuevas-v732/tendedero-day.png`.

Después, un prompt por mensaje, sin adjuntar nada.

**Por qué el fondo es verde puro #00FF00:** no está en la paleta, así que se recorta por color sin tocar el dibujo. Si ChatGPT da fondo transparente de verdad, también sirve.

**Ojo con el zaguate:** con una sola pose caminando, el zaguate patina (`animacion-natural.md`). El código lo hace rebotar 1–2 px. Si igual patina, se pide una pose más de patas.

**4d. Yigüirro** (posado en el cable y volando).

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
The same small bird three times, side by side, well apart, same size: a clay-coloured thrush (yigüirro, Costa Rica's national bird), few big shapes. Back, head and wings apricot #F2A97E, belly peach #F8DCC8, beak apricot, eye and legs ink.
1) perched in profile facing left, wings folded, toes curled as if holding a thin cable (no cable drawn);
2) flying, wings up;
3) flying, wings down.
Scale: as on a cable in Image 1, a bit bigger than life: about half as long as the front door is wide. No shadow. FORMAT: 1536×1024 PNG.
```

**4e. Nube.**

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
One simple cloud, centred: off-white #F6F1E7 fill with the ink outline, three soft rounded bumps on top, flat bottom. No shading, no shadow, no other clouds, nothing else in the image.
Scale: as it would float in the sky of Image 1, about a quarter of the image width. FORMAT: 1536×1024 PNG.
```

**4f. Bici del panadero, de reserva** (si la de la escena sale mal). Dos mensajes: el primero, apoyada; el segundo, la misma sin pared, para recortarla.

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
The old bakery bicycle from Image 1, seen from the side, leaning still against a short piece of plain peach wall: sturdy indigo #304DB5 frame, big apricot #F2A97E basket on the front with a peach cloth over the bread, a small off-white box on the rear rack, ink tyres with off-white rims. No rider, no writing on the box.
Scale: about as long as the front door in Image 1 is tall. No shadow. FORMAT: 1536×1024 PNG.
```

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
EDIT the bicycle image you just made. Redraw it EXACTLY identical, same canvas and same position of every line, with the piece of wall removed: plain green #00FF00 where the wall was. The bicycle keeps exactly the same lean, size and shapes; the basket, the cloth, the box and both wheels stay complete. Nothing else changes, nothing added.
```

**4g. Zaguate** (sentado y caminando).

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
The same dog twice, side by side, well apart, same size: a friendly medium-sized Costa Rican street mutt (zaguate), short coat, one ear up and one folded, curled tail. Body apricot #F2A97E; muzzle, chest and paws peach #F8DCC8; eye and nose ink. No collar, no leash.
1) sitting, body in 3/4 view, head turned to us;
2) walking in profile to the LEFT, mid-step.
Scale: as on the sidewalk of Image 1: standing, its back reaches about a third of the front door's height. No shadow. FORMAT: 1536×1024 PNG.
```

**4h. Carrito tico de los 90, genérico** (pasa de largo y cae en el hueco). Dos mensajes. La carrocería y las ruedas vienen aparte para que las ruedas giren: de lado son redondas y girarlas no las deforma. Ese riesgo lo tenía la vista 3/4 del informe del 8 oct.

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
A small boxy three-door hatchback from the early 1990s, generic: no real make or model, no emblem, blank plate. Side view, front to the RIGHT, wheels perfectly round. Body indigo #304DB5; windows and bumpers light blue; ink rubber side strip; off-white headlight; apricot rear light; plain off-white hubcaps. Old but well kept.
Side by side, same scale: (A) the complete car; (B) the same car with both wheels removed, empty wheel arches; (C) its two wheels alone.
Scale: on the street of Image 1, about a third as long as the house front. No shadow. FORMAT: 1536×1024 PNG.
```

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Same green #00FF00 background. The same car as (A) in the image you just made, same size and colours: it has just dropped its FRONT wheel into a pothole. Nose tipped down about 10 degrees, front wheel lower than the rear wheel, body jolted. Two small splashes of rainwater jumping from the front wheel: light-blue #DBE5F1 drops with the ink outline. Do NOT draw the pothole, the road or any shadow: only the car and the splashes. FORMAT: 1536×1024 PNG.
```

**4i. Hueco de la calle con agua, de reserva** (si el de la escena no sirve para tapar la rueda).

```
STYLE as in my first message: ink outline #252B3A, flat palette colours, no gradients, no shadows. No text, no brands, no people.
Background: one flat solid green #00FF00, edge to edge, only for cutting out; never use green in the drawing.
One pothole in a small patch of the light-blue #DBE5F1 street, seen from the same angle as the street in Image 1: an irregular flattened oval with a broken ink edge, darker indigo #304DB5 inside, half filled with rainwater (light blue, two short ink ripple lines). Only a thin rim of street around it.
Scale: about half as long as the car. No shadow. FORMAT: 1536×1024 PNG.
```

---

## Cómo generarlas en ChatGPT (6 pasos)

1. **Chat A, las escenas.** Adjuntá las tres imágenes que dice el 1, en ese orden. Pegá el bloque 0 y el 1 en el mismo mensaje, y después mandá el 2.
2. **Pedí 2 o 3 versiones de cada escena** (botón de volver a generar) y quedate con la que mejor conserva la casa. Revisá esto:
   - **¿Es la misma casa?** Techo índigo, ventana grande cálida, puerta índigo con perilla, mosaico, mecedora, arbusto, agave.
   - **¿Sin texto ni marcas?** Nada de letras, números, logos ni personas, en ningún lado.
   - **¿Mismo estilo?** Línea de tinta pareja, colores planos, sin degradados ni sombras.
   - **¿Se ve tico?** Postes, cables, cordón, alcantarilla (tragante con rejilla), hueco y bici.

   Si cambió la casa, escribí «Keep the house exactly like Image 1» y generá otra vez.
3. **Elegí la vista** (pregunta 3). Para esa, en el mismo chat A, mandá el 4a, los dos del 4b y, solo si hace falta, el 4c. En cada uno adjuntá la escena elegida. Al recibirlas, pasá rápido de una a otra en Fotos: si se movió algo más que lo pedido, repetila.
4. **Chat B, las sueltas.** Primer mensaje: el bloque 0, el 4d y los adjuntos que dice «B». Después, del 4e al 4i, uno por mensaje; el 4f y el 4i solo si hacen falta. Revisá esto:
   - el fondo verde parejo, y nada verde en el dibujo;
   - la pieza del tamaño que tendría en la escena, y la línea igual de gruesa que la de la casa;
   - el carro sin logo ni letras en la placa;
   - las poses del yigüirro y del zaguate del mismo tamaño y los mismos colores entre sí.
5. **Subí todo a `arte/pendientes/casa-calle/`** con estos nombres (o como salgan, y me decís cuál es cuál):

   | Prompt | Archivo |
   |---|---|
   | 1, 2 | `escena-lado.png`, `escena-frente.png` |
   | 4a | `sin-piezas-lado.png` o `sin-piezas-frente.png` |
   | 4b | `cortina-abierta.png`, `cortina-cerrada.png` |
   | 4c | `luz.png` |
   | 4d, 4e | `yiguirro.png`, `nube.png` |
   | 4f | `bici-pared.png`, `bici.png` |
   | 4g | `zaguate.png` |
   | 4h | `carrito.png`, `carrito-hueco.png` |
   | 4i | `hueco.png` |
6. **Avisame** cuáles elegiste, y con eso sigo.

**Plan B si la casa de lado cambia en todas las versiones** (en la v7.40 costó dos descartes). No está probado. Pedí la escena con el terreno del medio vacío, y Claude pone encima la casa aprobada, achicada por código. Eso es integrar, no dibujar. Para la vista de frente no hay plan B: la casa se dibuja de nuevo sí o sí.

```
No text, no brands, no people. Same scene, EXACTLY identical, but with our house removed: leave its lot empty, with only flat ground and the sidewalk continued. Neighbours, street, poles, cables and everything else unchanged.
```

## Qué hace Claude después

1. **Recorta las escenas a 4:3** en dos tamaños: la casa al 93 % (1b) y otro con los vecinos a la vista. Así elegís en una maqueta.
2. **Saca las piezas de la escena por diferencia,** como `herramientas/casa_v740.py`:
   - mecedora, arbusto, agave, bici, hueco y luz, contra 4a;
   - la cortina abierta y la cerrada, contra la escena.

   La mecedora se corta en la baranda, como hoy. Las piezas de hoy no sirven, porque la casa se dibuja de nuevo.
3. **Recorta las sueltas por el verde** y les limpia el borde verde. Al carro: la carrocería y las ruedas aparte, para girar las ruedas.
4. **Pasa todo a noche** con el método de `noche_nueva.py`.
5. **Mide, y cada prueba se ve fallar una vez:**
   - fondo más piezas igual a la escena: falla si más del 0,3 % de los píxeles difiere más de 24/255 (informe del 8 oct, §5);
   - colores a menos de 12 de la paleta;
   - la línea de cada pieza del mismo grosor que la de la casa;
   - el carro sobre la calle y el yigüirro sobre el cable.
6. **Arma la maqueta a 320, 360 y 390 px en un enlace aparte,** con el loop y el acercamiento a la puerta (4b; el logo es el SVG de la app). Nada entra a la app sin tu visto bueno, y primero va al spec (regla 1).

## Preguntas para vos

1. **¿El carro que cae en el hueco es el mismo carrito que pasa de largo (2b) o es otro?**
   - **Recomiendo el mismo.** Es una sola pieza que a veces pasa y a veces cae. Hay menos poses que tienen que calzar entre sí, que es lo más riesgoso según `animacion-natural.md`, y pesa menos.
   - Tus palabras dicen «que pase otro carro»; no sé si es otro carro u otra pasada.
   - **Si querés otro,** generá el 4h otra vez con dos cambios: «A small boxy three-door hatchback from the early 1990s» → «A small old pickup truck from the 1990s», y «Body indigo #304DB5» → «Body apricot #F2A97E».
2. **¿Los vecinos van en el mismo estilo exacto o más apagados, para que la casa resalte?**
   - **Recomiendo el mismo estilo y la misma línea, pero más sencillos y con paredes celestes.** «Apagados» de verdad pide grises o transparencias, que están fuera de la paleta. Con celeste, de día se quedan atrás, y de noche se oscurecen mientras tu casa sigue cálida. Así van el 1 y el 2.
   - **Si los querés iguales de detallados,** cambiá en el 1 «a simpler neighbour house each side, cut by the image edge: light-blue walls, indigo zinc roof» por «a neighbour house each side, cut by the image edge, as detailed as ours, with porch and plants, off-white walls, indigo zinc roof». Ojo: el crema queda claro de noche, y los vecinos competirían con tu casa.
3. **¿La vista de frente reemplaza a la de lado, o se eligen después de verlas?**
   - **Recomiendo elegir después de verlas.** Generá solo el 1 y el 2, y las capas (4a a 4c) solo para la que elijas: te ahorra la mitad.
   - **Para animar, me inclino por la de frente** [I]: la calle queda recta, así que el carro y el zaguate van derecho; la puerta queda al centro para el acercamiento de 4b; y las ruedas se ven redondas.
   - **La de lado es la que ya aprobaste.**

---

## Fuentes (lo que leí)

- `CLAUDE.md`: reglas 8 y 9 y la paleta del arte.
- `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`, puntos 29–35.
- `docs/DECISIONES.md`, fila T1.
- La carpeta `docs/investigacion/2026-10-08/bienvenida-viva/`: `LEEME.md`, `encargo.md`, `animacion-natural.md`, `maqueta-brief.md`, `revision.md` y `maqueta/capas.py`.
- El informe `docs/investigacion/2026-10-05/finerd/reports/Bienvenida viva en loop.md`, secciones 1–6, con sus prompts 1–11.
- `docs/HOMECOMING-v7-SPEC.md` 6e9 H.
- Las herramientas `herramientas/casa_v740.py` y `herramientas/noche_nueva.py`.
- Los prompts anteriores: `arte/prompts/plan-v753.md`, `arte/prompts/arte-v729.md` y `arte/prompts/stickers-astra.md` (el comienzo), y `docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md` (el único en español).
- `docs/ESTADO.md` §9: la casa de noche es la de día.
- Las imágenes que miré: `house-day.png`, `house-fondo-night.png`, la ventana recortada, la puerta de día y de noche, y el tendedero de día y de noche. Medí los colores de la casa y comparé día y noche en el mapa WEBP de la app, sin imprimir la línea.

**Skills (regla 11):** revisé la lista y ninguno aplica: esto no es una página, ni un documento para compartir, ni un gráfico.

## Texto nuevo

En la app no hay nada nuevo. Lo único nuevo son estos nombres:
- **Las piezas:** «escena de lado», «escena de frente», «sin piezas», «cortina abierta», «cortina cerrada», «carrito que cae en el hueco».
- **Los archivos:** los de la tabla del paso 5.
- **La carpeta:** `arte/pendientes/casa-calle/`.

## No comprobado

- Cómo responde ChatGPT a estos prompts. El recorte depende del resultado.
- Que 1536×1024 sea su tamaño horizontal.
- Que ChatGPT dibuje chicas las piezas chicas (yigüirro, zaguate) en un lienzo grande.
- Que, al editar, la escena quede igual fuera de lo pedido.
- Nada en iPhone.
- Todavía no pasó por `revisor-entrega` (regla 12).

## Cómo llegué aquí

- **Supuse:**
  - que «93 %» es la casa a 90,6 % del ancho visible (la casa aprobada ocupa 1409 de 1448 px);
  - que «de frente, directo» lleva la cámara un poco alta, para que se vea la calle;
  - que «otro carro» puede ser otra pasada del mismo.
- **Pesé más que las piezas calcen** (lo enseñaron la v7.40 y el tarrito) que el «fondo liso» literal para la cortina y la luz.
- **Dudo:**
  - de que ChatGPT conserve la casa al redibujarla con vecinos;
  - de la cuenta de los vecinos en tirita, que no medí en maqueta.
- **Sesgo:** tiendo a lo barato: el mismo carro, y las capas para una sola vista.
