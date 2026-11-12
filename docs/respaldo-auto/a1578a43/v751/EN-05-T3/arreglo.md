# EN-05-T3 · stickers de código: etiqueta cortada por la forma y puntas de debt1 fuera del SVG

**Estado: listo.** Parche: `parche.diff` (aplica limpio sobre `claude/dreamy-faraday-wt46rh`, 7e2ce8c). Prueba: `pruebas/v751/en-05-t3.py`.

## Qué pasaba (reproducido)
`stickerFR` calculaba el tamaño de la etiqueta de arriba con un ancho fijo por forma (`SAFE`), pero las formas 0 (horas), 3 (extra/sorpresa) y 5 (debt1, debtall, h2076) son más angostas a la altura de las letras. Medido con `isPointInFill`: 27 de 36 etiquetas (18 stickers × 2 idiomas) tenían esquinas fuera de la forma (ONE DOWN, EXTRA CASH, EARLY BIRD, 8 HOURS, MADRUGADOR…). Además la forma 5 va de y=3.3 a y=112.1 en un viewBox de 110, así que con el borde de 7 las puntas de arriba y abajo quedaban fuera del SVG en debt1, debtall y h2076.

## Qué cambié (`app/index.html`, solo dentro de `stickerFR`)
- `stkPoly(si)`: la forma como polígono (los `SHAPES` son solo M/L). `stkWide(P,y0,y1)`: ancho libre alrededor de x=80 entre dos alturas. `stkTextW`: ancho real del texto con un canvas (`measureText`), con respaldo si no hay canvas.
- La etiqueta prueba cada línea base desde `sy0+10` hasta 2 px arriba del círculo y se achica de 0,25 en 0,25 hasta que su caja (altura de mayúsculas a línea base, con 2 px de margen por lado) cabe en la forma; se queda con la posición que da la letra más grande.
- `SAFE[5]` pasa de `[46,18,114,96]` a `[46,22,114,90]` (círculo r=19 en vez de 21, «homecoming» y «No.» quedan en 84 y 93, como antes) y el `<g>` de la forma 5 lleva `transform="translate(80 55) scale(.94) translate(-80 -57.7)"` para que quepa con su borde.
- Comentario `/* v7.51 · EN-05-T3 · … */`. No hay texto nuevo ni I18N. Los stickers de Astra no se tocan (salen antes del cálculo).

## Efecto visible (capturas en esta carpeta: `sin-*.png` y `con-*.png`)
Las etiquetas ya no se cortan, pero en las formas angostas quedan más chicas: ONE DOWN 10,1→8,5; EARLY BIRD 9,5→8; 8 HOURS 11→8,75; MADRUGADOR 9,5→6,5 (6,5 unidades = unos 13 px en la hoja de cerca, unos 4 px en la cajita del álbum). Las de la forma 2 (ahorro) no cambian. Si a Wilmer le parece poco legible en el álbum, la alternativa es bajar el círculo en esas formas; eso ya es cambio de diseño.

## Pruebas
- `pruebas/v751/en-05-t3.py`: con el parche pasa (0 cortados, 26 cajitas, hoja de debt1 abre con «ONE DOWN», 0 errores de consola). Sin el parche (copia de v7.50 por `APP=`) falla: 27 etiquetas con esquinas fuera y 6 con la forma fuera del SVG.
- `achtest.py`: todos los valores bien, `layout: []`, sin errores. `mathcheck.py`: 240+400 escenarios, 0 diferencias. `invariantes.py`: 8 invariantes true, I18N 779/779. `v725test.py`: 89 valores true, 0 false, sin errores.
- `stktest.py` falla en `drop_ok` (espera 3 stickers cayendo y hay 4: pay1, ontime1, h8 y s_early). **Falla igual con v7.50 sin mi parche** (lo corrí cambiando index.html por la copia y restaurando): viene de antes, no es de este arreglo.

## Fuera de alcance, visto de paso
- «No. NN» de la forma 0 (horas) toca las puntas de abajo: en la captura `con-h8.png` se ve «No  15» con los puntos comidos. Ya pasaba en v7.50.
- La forma 4 (grupo «empezar») llega a x=159,5 y con el borde se saldría del SVG, pero hoy esos tres stickers son de Astra y no se dibujan con código.

## Cómo llegué aquí
- Supuse que «arreglo mínimo» permite que la letra se achique y baje unos píxeles: es lo que el hallazgo propone (medir con el ancho real) y no toca textos ni paleta.
- Pesé más que ninguna esquina quede fuera por geometría (`isPointInFill`) que mantener el tamaño de la letra. Por eso usé el ancho real del texto (canvas) y no el factor 0,74, que subestimaba hasta un 15 %.
- Dudas: la altura de mayúsculas la aproximo con 0,75 em (SF en iPhone anda en 0,70); la prueba mide con 0,72 y pasa, pero conviene mirar debt1 y s_early en el iPhone. Y la legibilidad de MADRUGADOR a 6,5 en la cajita del álbum es cosa de gusto de Wilmer.
- Sesgo posible: preferí una solución general por polígono a retocar seis números a mano; es más código, pero sirve igual si cambian las etiquetas o llega otro idioma.
