# Cajitas (spec 6r.4, v7.66.2) · fotos antes y después

- **antes/**: la v7.66.1 (commit 19f379c).
- **despues/**: la v7.66.2 (rama proto/v7662, commit 875b1f8: con los intereses de ejemplo corregidos, 6r.5, y «setiembre», 6r.6). Las primeras se habían sacado antes de 6r.5 y 6r.6 (commit 9c3f9b6) y mostraban «septiembre» y los intereses viejos en el historial; se rehicieron todas el 26 oct.

Cómo se sacaron las fotos:
- De día, con los datos de ejemplo de Ajustes, con el nombre Ana.
- El reloj está fijo en el 26 oct 2026, 10:00 hora de Costa Rica.
- Todas a 440×956, y también a 320×568 en las hojas que tienen más texto.
- Si la hoja no cabe en una foto, se baja y se saca otra: `_2` y `_3`.
- Se sacaron con `fotos.py`: `python fotos.py <carpeta app> <carpeta salida>`.

La letra es la del contenedor (Chromium en Linux), no SF Pro: **no comprobado en iPhone**.

| Par | Hoja | Qué cambió (spec 6r.4) |
|---|---|---|
| 01 | Siguiente paso (Tu plata › Tenés · cajita del ahorro) | a: Tenés hoy · Te faltan / Ahorro al mes · Llegás, en vez de la frase |
| 01b | Siguiente paso sin ahorro al mes | a: Tenés hoy · Te faltan y la frase «El día de pago, apartá lo que puedas.» |
| 01c | Siguiente paso con los 3 meses cumplidos | a: Tenés hoy (con los meses de lo básico) · Siguiente meta |
| 02 | Hoja de una deuda: tarjeta | c: «Sus datos» en cajitas 2 × 2 (a 320, en columna, 6m.2), «Cambiar» a la derecha |
| 02b | Hoja de una deuda: préstamo | c: lo mismo, con la póliza a todo el ancho |
| 02c | Hoja de una deuda: compra a cuotas | c: Saldo · Cuota al mes / Cuotas que faltan · Día que toca pagar |
| 02d | Hoja de una deuda: tasa «No la sé» | c: la tasa «36.48% (el máximo legal)» entera dentro de la cajita |
| 06 | Hoja de un gasto del año | f: la frase «Si empezás hoy de cero…» a 12 px de las cajitas (iba pegada, 0 px) |
| 08 | Tus cuotas (Hoy › Tus cuotas) | e: cajita «Al mes · ₡…» en vez de la línea «Tus cuotas · ₡… al mes» |
| 09 | Cuánto pago al mes (Deudas › Cambiar mi pago) | d: «Tus pagos · al mes» arriba, la pregunta sola, «Al mes, en total» debajo del campo |
| 11 | Armá tu plan, paso 3 | k: «Te quedan · ₡… · al mes para todo lo demás» en cajita blanca |
| 12 | Armá tu plan, paso 5 | l: «Ahorro al mes · ₡…» en una caja como «Empezás por», en vez de la frase |
| 13 | Tu plata › Gastos del año | j: cajita color papel «Apartá al mes · ₡… · y ninguno te agarra desprevenido» |
| 16 | Anotar un pago extra (Hoy), con ₡50,000 escritos | b: Bajó la deuda · Horas a casa, en vez de la frase «Bajan … a casa.» |

Estas hojas no tienen fotos porque no cambian; quedan para Wilmer (spec 6r.4 g, h, i y n):
- Tu plan;
- la tarjeta «Tus cuotas» de Hoy;
- el tarrito;
- la hoja del camino;
- ¿Y si…?
