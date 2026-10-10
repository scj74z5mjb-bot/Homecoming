# T1 (nuevo), prompt 1: la casa como está (vista 3/4), con vecinos, calle, acera y cables

Para ChatGPT (regla 8: el arte lo dibuja el modelo de imagen). Va en inglés, como `arte/prompts/arte-v729.md`.
Adjuntar: `arte/aprobadas/1-nuevas-11-dia/house-day.png` (la casa que se conserva), `arte/aprobadas/4-nuevas-v732/tendedero-day.png` y `arte/aprobadas/4-nuevas-v732/calc-day.png` (solo la línea y los rellenos).

```
Create ONE illustration for Homecoming, a personal finance app from Costa Rica. It is the welcome scene: the approved house (attached house-day.png) now standing on a street, with neighbouring houses.

KEEP THE HOUSE EXACTLY AS IN house-day.png: the same 3/4 view from the front-left, peach walls, indigo corrugated-zinc roof, indigo door with two panels, barred windows with scroll ornaments, tiled entrance, porch with the rocking chair, indigo bush and agave. Line and fills must match the attached references (house-day.png, tendedero-day.png, calc-day.png):
- One uniform ink outline #252B3A, thick and clean, rounded ends. No sketchy lines, no hatching, no texture, no grain.
- Flat fills only, no gradients, no inner shading. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white paper #F6F1E7, plus the ink #252B3A for lines. No grey, black, brown or green fills (plants are indigo, as in the reference).

SCENE (3/4 view from slightly above and from the front-left, the same angle as house-day.png)
- Centre: the approved house, scaled to about 93% of the size it has in house-day.png, so there is room for the street. Its front door must be completely clear: move the potted plant to the side and put nothing in front of the door. The app zooms into this door when someone taps "Empezar".
- Left and right: one neighbouring Costa Rican house on each side, same 3/4 view and same style, slightly smaller than the centre house, each different (for example, left: off-white walls, apricot door, indigo zinc roof, a low front wall; right: peach walls, a small porch, light-blue door), cut by the left and right edges of the image. Only the palette above.
- A continuous concrete sidewalk with a curb in front of all three houses, light blue #DBE5F1 with indigo edge shading, as in the reference.
- A strip of street at the bottom, about 18% of the image height: flat peach #F8DCC8 asphalt with a dashed off-white centre line. In the lane nearest the viewer, left of centre, ONE pothole: an irregular oval hole filled indigo #304DB5 with an ink outline and two or three short apricot crack lines around it.
- Electric wiring as in Costa Rica: two or three tapered concrete poles (off-white #F6F1E7 with ink outline) along the sidewalk edge, each with a short crossarm; a small cylindrical transformer in indigo on the middle pole; a bundle of three to five thin ink cables hanging in gentle curves from pole to pole across the whole image above the houses, slightly uneven and a little tangled at the poles, like the real ones; thinner cables from a pole down to each house wall, each ending in a small off-white electric meter box on the wall. Draw NO birds: leave three clear stretches of cable between the poles, because the app animates birds there.
- A plain bicycle leaning against the front wall of the left neighbour, near the sidewalk, standing still, no rider: indigo frame, two round wheels, and a wicker-style bread basket in apricot #F2A97E on the rear rack.
- Sky: flat light blue #DBE5F1 filling the whole top of the image. No clouds, no sun, no gradient (the app animates a cloud separately). The image is NOT transparent: sky, houses, sidewalk and street fill the whole canvas.

PLACES LEFT EMPTY ON PURPOSE (separate pieces are added later; do not draw them)
1. The window of the centre house, left of the door: plain glass with the bars, NO curtain and NO light inside.
2. The street: no cars at all, no headlights.
3. The sidewalk in front of the left neighbour, to the right of the bicycle: no dog.
4. The three cable stretches: no birds.
5. The sky: no clouds.

NO LIGHTS: no headlights, no brake lights, no glowing windows, no lit lamps anywhere. The night version is made by converting this image, so everything is drawn "off".

FORMAT
- Landscape 4:3, 1448×1086 px, PNG. Centre house horizontally centred. Nothing important cut off except the two neighbours at the left and right edges.

AVOID
- Any text, letters, numbers, currency symbols (₡ $), logos, brand marks, street signs with writing, licence plates.
- People, animals, vehicles, birds, clouds, sun, moon.
- Objects that belong to other illustrations: window with curtain, round table, armchair, books, shelf, candle, mug, key, bag, hourglass, scale, wallet, credit cards, piggy bank, calculator, clothesline, domino tiles, glass jar, umbrella, calendar, envelope, receipt, clock.
```

## Notas

- **Formato distinto del resto del arte:** las ilustraciones aprobadas van con fondo transparente. Esta lleva el cielo de color (decisión 5b de Wilmer, 10 oct) y la calle, así que es opaca. Es una excepción a la convención de `arte-v729.md`.
- **Casa al 93 %:** la decisión 1b dice «casa al 93 % con una franja de calle». Con vecinos a los lados, el 93 % es respecto del tamaño que tiene la casa en `house-day.png`. Hay que volver a medir si «Empezar» queda en pantalla a 320, 360 y 390 px, porque 1b se probó con la casa sola.
- **Noche:** 3b es sin luces de carro. La noche se hace convirtiendo esta imagen con `herramientas/noche_nueva.py` (regla 8); por eso el dibujo no trae luces.
- **Las seis cosas de la pregunta 7** (yigüirro, nube, bici del panadero, zaguate, cortina, luz de ventana): la nube y el pájaro quedan como lugares vacíos; la bici va dibujada y quieta (W14); el zaguate, la cortina y la luz de ventana quedan como lugares vacíos.
- **Antes de integrar:** mirarla a tamaño real, comparar la casa del centro con `house-day.png` (si cambió la casa, se pide otra vez) y que Wilmer apruebe.
