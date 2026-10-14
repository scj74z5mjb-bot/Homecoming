# Dona de «Debés en total»: tocar un color y un solo total

Pedido de Wilmer (14 oct, 17:15 UTC = 11:15 a. m. CR, hilo de App): «quiero que donde está el gráfico de dona, si uno toca uno de los colores de la dona que sea interactivo y si ves ese sector hay doble total entonces le estamos diciendo a las personas dos veces lo que deben».
Eligió en tarjeta (17:19:04 UTC = 11:19 a. m. CR): **A, «Cambia el centro»**.

## Comportamiento (para el spec; la App lo escribe allá antes del código)
1. **Un solo total.** Se quita la fila de abajo `tot_total` («Total: {amount} · {hours} h de trabajo»). El centro de la dona dice, en tres líneas: el monto total (como hoy), «Debés en total» (`tot_center`, como hoy) y una línea nueva con las horas de todo: `tot_center_h` = «{hours} h de trabajo» / «{hours} h of work». Con una sola deuda no hay dona: la fila de total sigue como hoy (si no, las horas de todo desaparecen).
2. **Tocar un color.** Ese pedazo queda a color pleno y un poco más grueso; los otros bajan a ~35 % de opacidad. El centro cambia a esa deuda: su monto, «{pct} de lo que debés» (frase nueva `tot_center_pct`, en es y en) y «{hours} h de trabajo» (`tot_center_h`). La frase bajo la dona (`ring-say`) pasa a ser el nombre de esa deuda (`esc()`), y su fila de la lista se ilumina (sin mover la página).
3. **Volver al total.** Tocar el mismo color otra vez, tocar el centro o tocar fuera de la dona vuelve al total. Tocar otro color cambia directo a ese.
4. **«Otras N».** Tocar el pedazo gris muestra la suma de esas deudas: monto, `tot_other` como hoy en el centro no cabe; usar «{pct} de lo que debés» y las horas sumadas, y bajo la dona `tot_other` («Otras {count} · {pct} de lo que debés»).
5. **Tocar fácil.** Cuenta todo el anillo en ese ángulo (de radio 40 a 90 en el viewBox 250×190), no solo el trazo de 22; así los pedazos de 1,5 % se pueden tocar. Las filas siguen abriendo la hoja de la deuda como hoy.
6. **Accesible.** Cada pedazo es un botón con nombre (nombre de la deuda y su porcentaje), se elige con teclado (flechas o Tab), y el centro anuncia el cambio (`aria-live="polite"`). Con «reducir movimiento», el cambio es inmediato; sin él, fundido de 150–200 ms solo con opacidad.
7. **Números iguales.** El monto, el % y las horas del centro salen de lo mismo que ya usa la fila de esa deuda (`pctTxt`, `debtHours`), así que siempre cuadran.

## Frases nuevas (paridad es/en)
- `tot_center_h`: «{hours} h de trabajo» / «{hours} h of work»
- `tot_center_pct`: «{pct} de lo que debés» / «{pct} of what you owe»
- Sale `tot_total` de esta hoja (si no se usa en otro lado, se borra de los dos idiomas).

## Abierto
- Tamaño de letra del centro con montos largos (hoy baja a 12 px con más de 11 caracteres): con tres líneas hay que medir a 320 px.
- No comprobado en iPhone. Sin maqueta todavía; si Wilmer quiere verla antes del código, se hace después de la Q con la bienvenida.
