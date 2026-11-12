# R6-09 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R6-09/parche.diff`. Base: `claude/dreamy-faraday-wt46rh` en 9666926 (el worktree venía en f4146a1, un commit viejo; lo moví a la rama antes de aplicar). `git apply --check` y `git apply`: limpios. Toca una línea de `app/index.html` (`csv()`, única: `grep -c '^function csv'` = 1) y agrega `pruebas/v751/r6-09.py`.

## 1 · ¿Arregla el hallazgo?
Sí. Sin el parche la columna de horas da `14.4, 8.2, 13.0, 14.7, 8.4` (decimal con punto) y con salario 0 «Infinity». Con el parche: `14, 8, 13, 15, 8, 15`, iguales a `payHours()`, suma 73 = `hoursFloor()` 73; salario 0 → celda vacía, sin «Infinity/NaN/undefined». La prueba nueva lo verifica con un pago de ₡123 456 (horas no enteras a propósito) y pasa, sin errores de consola.

## 2 · Lo de alrededor (valores leídos)
- `pruebas/v751/r6-09.py`: pasa (arriba).
- `campostest.py` SOLO=a7 (la única que usa `csv()`): `csv_limpio` true, `a7_viejos` sin false, consola `[]`.
- `v725test.py`: `hours_match` true, `hist_ok` true, ningún `false` en las 106 claves.
- `mathcheck.py`: 240 escenarios, 0 mismatches; 400 nuevos `{}`; `split_sum_bad` 0.
- `invariantes.py`: i18n 779 = 779, ok true; errores `[]`.

## 3 · Reglas
- `grep -c '(?<'` en `app/*.html`: 0 en los cuatro.
- I18N: el diff usa las mismas seis claves antes y después (`f_date, sh_debt_h, f_total, f_interest, f_ins, hrs`); ninguna clave nueva ni texto cambiado. Encabezado ES/EN idéntico al de antes (7 columnas, «Capital», «h»), separador coma.
- esc(): no aplica, el CSV no va a HTML; sigue entrecomillando todo campo.
- Edición única; matemática del motor intacta (mathcheck).

## 4 · Casos borde propios (`adv1/borde.py`, 320 px, noche)
- Los 6 ejemplos (`base, cards, small, house, tight, split`): horas enteras, suma = `hoursFloor()` (58, 137, 159, 168, 112, 149), sin «Infinity».
- Sin deudas ni pagos: solo el encabezado (1 línea, 7 columnas).
- Deuda borrada con pagos: fila con el nombre guardado, suma 58 = 58.
- Recargar: el CSV sale idéntico.
- `S.hours=0` (hourly 0): celdas vacías, sin NaN. Salario ₡1: enteros grandes, sin raro.
- Pagos sin `id` (solo posible manipulando localStorage): la columna repite el último valor (8,8,8,8,8; suma 40 ≠ 58). No lo rechazo: `okShared` exige `id` en cada pago (`L=(x,f)=>…id(e.id)…`), así que ni un archivo ni el otro teléfono lo meten (`okFile` = false), y el historial de la app ya se comporta igual con `PH[p.id]||0`. Queda anotado.

## Lo que no es del parche
- Caché de `sw.js` sigue en v7.50: lo sube quien junte v7.51 (dicho por el arreglador).
- Salario 0 → celda vacía en vez de «0»: decisión de Wilmer, abierta.
- Excel real con coma decimal: no probado (R3-07, sin Excel).

## Cómo llegué aquí
- Supuse que «igual que la app» es el criterio del hallazgo (lo dice R6-09: usar `payHours()[p.id]`). Pesé más la suma contra `hoursFloor()` y la paridad del encabezado que la fidelidad decimal por fila (una fila puede decir 15 donde el exacto es 14,7; es el reparto por piso acumulado, igual que el historial).
- Busqué romperlo con pagos sin id y lo logré, pero el camino de entrada está cerrado por la validación; lo reporto sin bloquear.
- Duda: no abrí el CSV en Excel ni en Numbers. Sesgo posible: el arreglo es de una línea y la tentación es aprobar rápido; por eso corrí cinco scripts y uno propio.
