# Stickers 10, 11 y 12: colchones en vez de cojines (21 oct)

Pedido de Wilmer (21 oct, ~08:55Z, por la directora): «Y en los stickers de colchón de emergencias pusiste cojines en vez de colchones, corrije». Gasto aprobado en tarjeta (09:13:18Z, «Aprobar»): 3 ediciones de 5 créditos, modelo de imagen de Weave, 2K.

Método: se editó cada sticker verde del 15 oct (`/mnt/project-files/diseno/weave-15oct/verde-14/stk-1N-verde.png`; md5 igual al subido) cambiando solo el objeto. Recorte con los scripts de `docs/investigacion/2026-10-15/weave/` (recortar_verde → quitar_canto → quitar_sombra).

Archivos: verdes en `/mnt/project-files/diseno/colchon-21oct/verde/`, recortados en `/mnt/project-files/diseno/colchon-21oct/listos/`, comparación en `/mnt/project-files/diseno/colchon-21oct/comparacion-colchon.jpg`. `comparar.py` (aquí) pone los nuevos en una copia de la app de beta-prueba a 440×956 (álbum y de cerca); se vio fallar con un cuadrado rojo.

Medidas del autor: canto gris 0,1 / 0,0 / 6,0 % (hoy 0,1 / 0,0 / 5,2 %); ocupan 88 %, margen 6,1 %; `integrar_stickers.py --revisar` acepta los tres. No comprobado en iPhone ni en WebKit.

Estado: ALTO de la directora (09:29Z, Wilmer en 99 % del límite semanal). La revisión independiente se lanzó a las ~09:20Z y no se sabe si terminó; falta mostrárselos a Wilmer. No entran a la app hasta que él diga que sí.

## Prompts

### 10
```
Edit Image 1 with exactly one change: replace the cushion in the middle of the sticker with one mattress. Keep everything else in Image 1 exactly as it is: the scalloped sticker shape, the thick flat off-white #F6F1E7 die-cut border, the light blue #DBE5F1 sticker colour, the glossy reflection and the thin diagonal streak, the hand-lettered text "1 MES" at the top, the word "homecoming" and "No. 10" at the bottom, no creases and no peeled corner, the size and position of the sticker on the canvas, and the flat solid green #00FF00 background edge to edge.

THE NEW OBJECT: one mattress in peach #F8DCC8, with one indigo #304DB5 stripe running along its front side. Each mattress is a single bed mattress seen from the front and a little from above, so its quilted top surface and its thick front side both show. It is a long, low, flat rectangle, about three times as wide as it is thick, with straight sides and slightly rounded corners: clearly a bed mattress, never a pillow or a cushion, with no button in the middle and no pointed corners. The top surface is quilted with two neat rows of small tufted dimples. The thick front side has a piped seam along its top edge and its bottom edge. Drawn like the rest of the set: dark ink outline #252B3A, flat fills, no gradients inside the drawing. It sits in the middle of the sticker, between the text and "homecoming", about as wide as the word "homecoming", in the space the cushion used.

Only these colours inside the sticker: ink #252B3A, indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7. No other words, no emoji, no faces, no bed frame, no sheets, no pillows, no green inside the sticker.
```

### 11
```
Edit Image 1 with exactly one change: replace the two stacked cushions in the middle of the sticker with two stacked mattresses. Keep everything else in Image 1 exactly as it is: the scalloped sticker shape, the thick flat off-white #F6F1E7 die-cut border, the light blue #DBE5F1 sticker colour, the glossy reflection and the thin diagonal streak, the hand-lettered text "2 MESES" at the top, the word "homecoming" and "No. 11" at the bottom, the faint creases exactly where they are, the size and position of the sticker on the canvas, and the flat solid green #00FF00 background edge to edge.

THE NEW OBJECT: two mattresses stacked one on top of the other, neatly aligned, the bottom one indigo #304DB5 and the top one peach #F8DCC8. Each mattress is a single bed mattress seen from the front and a little from above, so its quilted top surface and its thick front side both show. It is a long, low, flat rectangle, about three times as wide as it is thick, with straight sides and slightly rounded corners: clearly a bed mattress, never a pillow or a cushion, with no button in the middle and no pointed corners. The top surface is quilted with two neat rows of small tufted dimples. The thick front side has a piped seam along its top edge and its bottom edge. Drawn like the rest of the set: dark ink outline #252B3A, flat fills, no gradients inside the drawing. It sits in the middle of the sticker, between the text and "homecoming", about as wide as the word "homecoming", in the space the two stacked cushions used.

Only these colours inside the sticker: ink #252B3A, indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7. No other words, no emoji, no faces, no bed frame, no sheets, no pillows, no green inside the sticker.
```

### 12
```
Edit Image 1 with exactly one change: replace the three stacked cushions in the middle of the sticker with three stacked mattresses. Keep everything else in Image 1 exactly as it is: the scalloped sticker shape, the thick flat off-white #F6F1E7 die-cut border, the light blue #DBE5F1 sticker colour, the glossy reflection and the thin diagonal streak, the hand-lettered text "3 MESES" at the top, the word "homecoming" and "No. 12" at the bottom, the peeled bottom-right corner with the white paper backing and its small shadow, the size and position of the sticker on the canvas, and the flat solid green #00FF00 background edge to edge.

THE NEW OBJECT: three mattresses stacked one on top of the other, neatly aligned, from bottom to top indigo #304DB5, apricot #F2A97E and peach #F8DCC8. Each mattress is a single bed mattress seen from the front and a little from above, so its quilted top surface and its thick front side both show. It is a long, low, flat rectangle, about three times as wide as it is thick, with straight sides and slightly rounded corners: clearly a bed mattress, never a pillow or a cushion, with no button in the middle and no pointed corners. The top surface is quilted with two neat rows of small tufted dimples. The thick front side has a piped seam along its top edge and its bottom edge. Drawn like the rest of the set: dark ink outline #252B3A, flat fills, no gradients inside the drawing. It sits in the middle of the sticker, between the text and "homecoming", about as wide as the word "homecoming", in the space the three stacked cushions used.

Only these colours inside the sticker: ink #252B3A, indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white #F6F1E7. No other words, no emoji, no faces, no bed frame, no sheets, no pillows, no green inside the sticker.
```
