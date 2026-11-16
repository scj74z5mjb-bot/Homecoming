# P007 · ¿Cómo mostramos el color de cada deuda?

Maquetas en una copia de la v7.113 (8d9642f6). Datos de ejemplo «Tarjeta, préstamo y carro». El repo no se tocó.

En todas, el color de una deuda es el mismo en su barrita del carrusel, en el anillo de «Debés en total» y en Tu lista, y no cambia cuando cambia el orden por saldo. La barra grande de arriba sigue azul.

**W (recomendada)** · `W-hoja-dia/noche`, `W-anillo-dia/noche`
Cada deuda escoge entre los 6 colores del anillo, en «Color ›» de su hoja. Para todos.

**X** · sin foto
Igual que W, solo con el PRO.

**Y** · `Y-dia/noche`
Nadie escoge: cada deuda queda fija con un color del anillo, y su barrita lo usa. No trae texto nuevo. No cumple lo que pediste el 27 oct («que las personas puedan escoger»).

**Z** · `Z-hoja-dia/noche` (también `Z-dia/noche`)
Escoge entre los colores de los grupos, sin Violeta (de noche no llega a 3:1).

Con 0 % pagado la barrita no muestra color; se ve en el anillo y en Tu lista.

## Reglas (W, X, Y)
- Dos deudas pueden tener el mismo color.
- Una deuda nueva trae el primer color del anillo que nadie usa; si están todos, el siguiente en orden.
- La línea del historial de una deuda usa su color.
- La barrita lleva un hueco de 3 px antes del riel, para el contraste.

## Por qué W
Son 6 colores para hasta 6 pedazos del anillo, y los grupos quedan con su paleta aparte (el 28 oct, a «¿Colores del anillo para los grupos?», tocaste «Otros colores»). Con Z hay 4 colores, se repiten desde la quinta deuda, y una deuda y un grupo pueden quedar del mismo color.
Ojo en W: Mostaza y Fucsia se parecen a Dorado y Rosado de los grupos.

**Por qué para todos (W) y no solo PRO (X):** el anillo y Tu lista son de todos; con X, quien no tiene PRO sigue viendo el color cambiar cuando cambia el orden.

## Qué toca cada una
- **W, X, Y:** ningún token. El anillo pasa a pintar por deuda, no por puesto. La barrita lleva el hueco de 3 px.
- **Z:** el anillo deja sus 6 colores y usa los de los grupos.

## Contraste (WCAG, 3:1 para gráficos), medido en Chromium contra la tarjeta
| | Día | Noche |
|---|---|---|
| W, X, Y (6 del anillo) | 3,08 a 6,94 | 3,18 a 4,25 |
| Z (4 de los grupos) | 3,23 a 4,96 | 3,09 a 4,07 |
| Violeta (fuera de Z) | 3,96 | **2,76 ✗** |

Sin el hueco, contra el riel de hoy, casi ningún color llega (2,0 a 2,7). El riel contra la tarjeta mide 1,5 de día y 1,6 de noche, igual que hoy; el «27 % pagado» va escrito.

## Texto nuevo (lo aprobás vos)
| | ES | EN |
|---|---|---|
| W, X, Z | Color | Color |
| W, X, Z | Color de {debt} | {debt} color |
| W, X | Azul · Naranja · Turquesa · Morado · Mostaza · Fucsia | Blue · Orange · Teal · Purple · Mustard · Fuchsia |

Se reusan «en {group}», «Listo» y, en Z, los nombres de los colores de los grupos. Y no trae texto nuevo.

## Comprobado
- Las cifras de Deudas, del anillo y de Progreso son iguales en la copia y en la original (W, X, Y, Z; día y noche). La comparación da «distintas» si se cambia un saldo.
- En la maqueta de W, Tarjeta sale morada en su barrita, en el anillo, en sus puntitos y en Tu lista.
- Sin errores de consola en las fotos.

## No comprobado
- No comprobado en iPhone ni en Safari. Solo en Chromium a 440 px; no a 320, 360 ni 390, ni en inglés.
- No probado con dos teléfonos (cada uno cambia el color de la misma deuda).
- Tu lista no cupo en la foto del anillo; se midió, no se fotografió.
- La línea del historial con el color de la deuda: sin foto.
- La hoja «Color de Tarjeta» y la fila «Color ›» son maqueta: no hay código de la app.

Herramientas: `herramientas/` (`fotos.py` saca las fotos, `medir.py` mide el contraste y las cifras, `p007-maqueta.js` es la maqueta, `medidas.json` tiene los números).

## Skills (regla 11)
No cargué ningún skill. Podían aplicar `dataviz` (colores por serie y contraste) y `design:accessibility-review`; no los usé. Contraste y fotos salieron de scripts propios.
