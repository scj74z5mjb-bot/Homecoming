# Emoji en cada grupo del PRO · propuesta de spec (borrador 6ac, v7.86)

Pedido de Wilmer, 31 oct 20:36:31Z: «lo otro que quiero cambiar es que en vez de solo colores, la gente pueda poner un emoji y escoger el color de su barrita». A la pregunta de qué barritas son, dijo «Sip» a las 20:38:39Z: son las de los 5 grupos del PRO.

Estado: **borrador**. No hay nada construido. Entra al spec (`docs/HOMECOMING-v7-SPEC.md`, sección 6ac) cuando Wilmer elija y apruebe los textos. Revisado por un revisor independiente (31 oct ~20:50Z); sus hallazgos están corregidos aquí.

## 1. Qué cambia
- Cada uno de los 5 grupos (Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos) tiene un emoji.
- El emoji va donde hoy está el puntito de color: la cajita del grupo en Tu plata › «Lo básico hasta tu día de pago», el título de la hoja del grupo y la muestra de abajo en la hoja de color. En «Cuánto va a cada grupo» va adentro del círculo de color.
- La barrita no cambia: sigue con el color que elegís.
- El emoji se guarda con «Guardar», igual que el color. Si salís sin guardar, no queda.
- La lista de gastos de un grupo y la ficha de cada gasto siguen solo con el nombre, sin emoji (decisión de quien construye: hoy tampoco llevan el puntito).
- No cambia nada de la matemática.

## 2. Pregunta 1 · Cómo se elige el emoji
- **C (recomendada): una lista de 19 más un botón «Otro».** Con un toque elegís de la lista. «Otro» abre el teclado para poner cualquier emoji.
- **A: solo la lista de 20.** Es lo más simple, pero si alguien le cambia el nombre a un grupo («Mascota», «Carro»), solo puede usar lo que trae la lista.
- **B: cualquiera del teclado.** Un cuadro en la hoja. Lo tocás y elegís con las caritas del teclado.

Por qué C: el pedido dice «poner un emoji», y C es la que deja poner cualquiera sin obligar a nadie a buscarlo en el teclado. Además, los nombres de los grupos ya aceptan emojis del teclado y la app ya los limpia, así que «Otro» usa algo que ya existe. Lo que cuesta: la app tiene que aceptar un solo emoji en «Otro» y rechazar letras, varias caritas o HTML.

Lista: 🏠 🍚 🛒 🚌 ⛽ ❤️ 💊 👶 🎓 🐶 🍦 🎉 ☕ 📱 💡 🚗 👕 🎁 ✈️ (y ⚽ si es A). No trae símbolos religiosos, políticos ni banderas.

## 3. Pregunta 2 · El emoji que trae de fábrica
- **A (recomendada): cada grupo trae uno.** Casa 🏠, Comida 🍚, Pasajes o gasolina 🚌, Familia y salud ❤️, Gustitos 🍦. Así la gente ve que se puede cambiar. Quien ya usa el PRO va a ver aparecer los emojis sin haberlos elegido.
- **B: el puntito de color hasta que la persona elija uno.** Se ve igual que hoy hasta que alguien lo cambie.

Con A, si el nombre de un grupo ya empieza con un emoji (por ejemplo «🏠 Casa»), la app no le pone otro adelante.

## 4. Textos nuevos o que cambian (regla 7: español e inglés)
| Clave | Hoy | Propuesto (ES) | Propuesto (EN) |
|---|---|---|---|
| `bg_color_t` | «Color de {group}» | «Color y emoji de {group}» | "{group} color and emoji" |
| `bg_color_b` | «Se ve en su cajita y en su barrita.» | «El emoji va junto al nombre. El color, en la barrita.» | "The emoji goes next to the name. The color, on the bar." |
| `bg_emoji` (nueva) | — | «Emoji» | "Emoji" |
| `bg_split_b` | «Al mes. Tocá el color para cambiarlo.» | «Al mes. Tocá el círculo para cambiarlo.» | "Per month. Tap the circle to change it." |
| `bg_edit` | «Cambiar montos y colores» | «Cambiar montos, colores y emojis» | "Change amounts, colors and emojis" |
| `bg_emoji_otro` (solo C) | — | «Otro» | "Other" |
| `bg_emoji_b` (solo B) | — | «Tocá el cuadro y elegí uno del teclado.» | "Tap the box and pick one from the keyboard." |

Los botones de cada emoji no llevan texto nuevo: el lector de pantalla del teléfono dice el nombre de cada emoji (no comprobado en iPhone).

## 5. Para quien construya
- Se guarda en `S.pro.grp[i].e`. Hay que llevarlo por `bgGrp`, `bgSave`, `bgSplitSave`, el borrador `bgDraft`, la hoja de color y su «Listo», y `bgGrpClean`.
- «Datos de ejemplo» rearma los grupos sin `e`: hay que decidir y probar qué pasa ahí, y también con «Borrar todo» y restaurar un archivo.
- `S.pro` no viaja por el respaldo cifrado entre teléfonos (no está en `SH_KEYS`). Solo viaja en el archivo de respaldo. Un archivo con un emoji que no vale deja el de fábrica (o el puntito con 2 B). La v7.85 lee un archivo con `e` sin romperse: `bgGrpClean` rearma el grupo sin ese campo.
- Con C o B, lo que se escribe en «Otro» se limpia como el nombre (`cleanName`, sin `<` ni `>`) y tiene que ser un solo emoji.
- Dos grupos pueden tener el mismo emoji. Los colores sí marcan «en {grupo}»; el emoji no, para que la hoja no se llene.
- La cuadrícula es de 5 columnas. A 320 px cada botón mide 50 px (medido en la maqueta, Chromium), más que el mínimo de 44 px. La cajita «Lo básico al mes» con el texto nuevo cabe a 320 y 440 px en español, sin salirse (medido); en inglés no se midió.

## 6. Cómo se prueba (la prueba la escribe otro agente desde este texto, sin ver el código)
- Cada emoji de la lista se guarda y se ve en los 3 lugares y en el círculo. Lo mismo al recargar, con «Datos de ejemplo», con «Borrar todo» y al restaurar un archivo de respaldo.
- Un archivo con un emoji que no vale, con letras o con `<b>` deja el de fábrica, y no aparece HTML.
- «Otro» (si C o B): acepta un emoji, rechaza letras, dos emojis y HTML.
- La v7.85 abre un archivo que trae `e` sin errores.
- Paridad de idioma, a 320, 390 y 440 px, de día y de noche. Nada se sale de la pantalla.
- Galería de estados a 440 (salvaguarda 4) con el PRO prendido y apagado.
- La prueba tiene que fallar con la v7.85.

## 7. Lo que no está comprobado
- **No comprobado en iPhone:** las fotos usan los emojis de Google (Noto). En el iPhone se ven con los de Apple: mismas figuras, otro dibujo. Tampoco se comprobó qué dice VoiceOver.
- Las fotos son de una maqueta pegada encima de la v7.85 (`maqueta.js`), no de la app construida. Los textos de las fotos ya son los propuestos. No hay fotos en inglés.
- `fotos.py` usa las pruebas de la rama `proto/v785` (`pruebas/v780`) en una copia del contenedor; para repetirlo hace falta esa rama.

## Fotos (440 × 956, día y noche)
- `fotos/tuplata-*.png`: las cajitas de Tu plata con emoji (2 A).
- `fotos/grupo-*.png`: la hoja de un grupo, con el emoji en el título.
- `fotos/montos-*.png`: «Cuánto va a cada grupo», con el emoji en el círculo.
- `fotos/hoja-C-*.png`: la hoja de color con la lista y «Otro» (1 C, recomendada).
- `fotos/hoja-A-*.png`: la hoja con la lista de 20 (1 A).
- `fotos/hoja-B-*.png`: la hoja con el cuadro del teclado (1 B).
