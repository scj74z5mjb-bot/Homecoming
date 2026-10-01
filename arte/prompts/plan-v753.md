# Prompts para la pieza de «Tu plan» (hoy `scale`, la balanza), 2026-10-01

Para ChatGPT. Van en inglés, como `arte-v729.md`. La balanza sale en dos lugares: la tarjeta «Tu plan» en Hoy (lo que pagás al mes) y el paso 5 de Armá tu plan.

Por qué desentona: es de v6. Línea delgada y temblorosa, rellenos claros, sin una masa índigo grande, de frente (sin vista 3/4) y sombra gris. Las nuevas (reloj de arena, tendedero, calculadora) tienen línea limpia y gruesa, masas índigo, vista 3/4 desde arriba y sombra albaricoque.

Adjuntar como referencia: `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png`, `arte/aprobadas/4-nuevas-v732/calc-day.png`. Para el rediseño, también `arte/aprobadas/3-v6-favoritas-9/scale-day.png`.

Después: mirarla a 96×72 (tamaño real de `.card-art`), noche con `herramientas/noche_nueva.py`, y Wilmer aprueba.

## Bloque común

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

## 1. Algo distinto: chorreador de café (recomendado)

Idea: «Tu plan» es la misma plata cada mes, poco a poco, sin apuro. Un chorreador pasa el café gota a gota y al final la olla está llena. Es de cualquier cocina tica. Duda: sin el texto de la tarjeta, alguien puede leer «café» y no «plan»; la tarjeta ya dice «Tu plan» y el monto, así que el dibujo no explica solo (igual que el tendedero).

```
[paste the COMMON BLOCK above first]

SUBJECT: a traditional Costa Rican coffee "chorreador": a simple wooden-style stand made as an indigo #304DB5 frame (two legs and a ring on top), holding a cloth coffee filter bag ("bolsita de tela") in off-white #F6F1E7 with a light-blue #DBE5F1 rim.
- Under the filter, a round enamel coffee pot ("olla") in indigo #304DB5 with an off-white rim and a small handle — the large indigo mass.
- Three or four big round apricot #F2A97E drops falling in a straight line from the filter into the pot, evenly spaced: steady, one at a time.
- Inside the pot, the top of the coffee shows as a peach #F8DCC8 ellipse, about two thirds full.
- Next to the pot, small: a closed indigo coffee tin with a peach lid, no label.
- Flat apricot shadow under the stand and the pot.
Feeling: calm, patient, homemade; slow and steady wins. No steam swirls, no hands, no table, no mug, no kitchen behind.
```

Otras dos que pesé:
- **Escalera de madera pequeña recostada a nada** (cada peldaño, un mes). Se lee como «subir», pero sola en el aire se ve rara y sin casa no cuenta nada.
- **Mapa doblado con un camino punteado y una casita al final.** Dice «plan» muy bien, pero el camino punteado y la casita son detalles chicos que se pierden a 96×72.

## 2. Rediseño de la balanza en el lenguaje nuevo

Mantiene la idea (lo que pagás pesa más que lo que debés: monedas a la izquierda, un poco más abajo; tarjeta a la derecha).

```
[paste the COMMON BLOCK above first — but REMOVE "scale" from nothing, the scale IS the subject here]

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
