# Prompt para ChatGPT · niveles del tarrito (opcional)

**No es para los dos tonos.** Los dos tonos se arreglan en nuestro código, sin imágenes nuevas.
Esto es para otra cosa, sin prisa:

- en los niveles a medio llenar, la línea del frasco es unas 3 veces más gruesa que en el vacío y el lleno;
- faltan los niveles de 12 % y 87 %.

**Cómo usarlo:** en ChatGPT, «Editar» sobre la imagen 1. Una imagen por cada valor: 12, 24, 34, 46, 52, 63, 70, 74 y 87.

Adjuntá:
1. `arte/aprobadas/tarrito-v736/jar-empty-day.png` (la base).
2. `arte/aprobadas/tarrito-v736/jar-full-day.png` (solo para las monedas).

```
Image 1 = the approved empty jar. EDIT it, do not redraw it. Image 2 = only a reference for the coins.
Add a pile of coins inside the glass. The top of the pile sits at {X}% of the inside height (bottom = 0%, lid = 100%). {FACE}
Keep everything else identical to image 1: same 1254x1254 canvas, same jar size and position, same lid, white reflection, apricot floor shadow, sunglasses, nose and smile (same place, same size).
Same THIN outline as image 1 (about 6 px). Never thicker, anywhere.
The glass between and around the coins is exactly the same flat light blue as the empty glass in image 1: no second shade, no gradient, no see-through effect.
Coins exactly like image 2. Flat colors only: ink #252B3A, indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, paper #F6F1E7.
PNG 1254x1254, transparent background, day version only. No text, no symbols, no sparkles, no specks.
```

`{FACE}` según el valor:

| X | {FACE} |
|---|---|
| 12 | Coins lie almost flat, two or three coins high, wall to wall. The whole face stays over empty glass. |
| 24, 34 | The whole face stays over empty glass. |
| 46 | The top of the pile stops clearly below the smile. |
| 52 | The top coins just touch the lower edge of the smile; the smile is drawn on top of them. |
| 63 | The coins cover the smile; the nose stays over empty glass. |
| 70 | The coins cover the smile and the whole nose; the sunglasses stay over empty glass. |
| 74 | The coins reach just below the sunglasses. |
| 87 | The coins cover the lower half of the sunglasses; a band of empty glass stays under the lid. |

Cuando lleguen: se suben a `arte/`, se corre la misma conversión a noche (ya con el arreglo de los dos tonos), se sube el caché y se corren las pruebas. La forma de cada imagen se revisa mirándola: el script no la verifica.
