# R2-09 · adversario 1 · veredicto: APROBADO

Parche: `scratchpad/v751/R2-09/parche.diff` (index.html: `esc(p.date)` → `fmtLong(p.date)` en el historial de Progreso; sw.js v7.51; prueba `pruebas/v751/r2-09.py`).
Copia guardada tal como quedó aplicada: `scratchpad/v751/R2-09/adversario-1.diff`.

## Aplica
- El worktree estaba en `f4146a1` (v7.16, viejo). Lo puse en `7e2ce8c`, la punta de `claude/dreamy-faraday-wt46rh` hoy. Ahí `git apply --check` y `git apply` limpios.
- `git diff --stat`: index.html +2/−1 (comentario fuera del template literal y la línea del historial), sw.js 1 línea, prueba nueva. El diccionario I18N no cambia (ninguna línea `clave:` en el diff). Edición única: la línea del historial aparece una vez.

## (1) Arregla lo que dice
- Con el parche: `r2-09.py` pasa. Historial de Progreso: «15 de septiembre de 2026 … 5 de agosto de 2026» en ES, «September 15, 2026 …» en EN; cero fechas `AAAA-MM-DD` en el texto de la pestaña; la primera fila dice lo mismo que la hoja de la deuda (`.dh-on .name`). Consola limpia.
- Sin el parche (index.html de HEAD, mismo script): falla en `assert not crudas` con `['2026-09-15','2026-09-05','2026-08-20','2026-08-15','2026-08-05']` y la hoja ya decía «15 de septiembre de 2026». O sea, la prueba distingue y el hallazgo era real.

## (2) Alrededor (todos leídos valor por valor)
- `v725test.py`: ningún `false`, listas de errores vacías, salida 0.
- `invariantes.py`: 8 invariantes true, i18n es 779 / en 779 ok, deshacer ok, confirmación ok, recorrido ok, errors [], salida 0.
- `mathcheck.py`: 240 escenarios 0 desajustes, 400 nuevos sin desajustes, split_sum_bad 0.
- `achtest.py`: 8 de 26 logros de ejemplo, carretes, toast, layout [] y errores [] a 390/360/320.

## (3) Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro.
- esc(): `fmtLong` no lleva texto del usuario; arma `t('date_long')` con número de día, nombre de mes del diccionario y el año pasado por `esc()`. El nombre de la deuda sigue con `esc()`.
- Sin texto visible nuevo: usa `date_long`, que ya existe en ES y EN. Paridad 779/779.
- Matemática intacta (mathcheck).

## (4) Casos borde (script propio `adv-bordes.py`, 320/360/390, ES y EN, claro y oscuro)
- Ninguna fila desbordada, la página no desborda, la fecha no pisa el monto ni se corta en ningún ancho ni idioma. Color de la fecha: `--muted` de día (83,89,106) y de noche (207,210,220), igual que antes (misma clase `small`).
- Recargar: sigue en formato largo.
- Deuda quitada: «Deuda que quitaste» + fecha larga.
- Sin pagos y sin deudas: «Tu primer pago registrado empieza el historial.», sin errores.
- Datos de ejemplo: los cinco pagos de `base` bien.
- Consola limpia en todo.

## Lo que encontré y NO es del parche (lo anoto, no rechaza)
- `okShared` acepta fechas como `15/09/2026`, `2026.9.5`, `2026-13-45` (regex `dt`). Con una de esas, `fmtLong` dibuja «NaN de undefined de 15/09/2026» o «45 de undefined de 2026». Esto ya pasaba en la hoja de la deuda (`shHist`, línea 1570) y en los gastos del año antes del parche; lo único nuevo es que ahora el historial de Progreso dice lo mismo que la hoja en vez de la fecha cruda. La app nunca produce esas fechas (campo `type=date`); solo entran de un archivo o de otro teléfono raro. Si se quiere, va aparte como hallazgo de `fmtLong`/`dt` (normalizar o rechazar). No toca este arreglo.
- Nota operativa: por un error mío de comillas, dos corridas dejaron `/adv-math.log` y `/adv-ach.log` vacíos de valor en la raíz del contenedor; no los pude borrar (el sistema bloquea rm en `/`). No afectan nada.

## Cómo llegué aquí
- Supuse que la rama de referencia es la punta actual de `claude/dreamy-faraday-wt46rh` (7e2ce8c), no 6ed1d74; el parche aplica igual en las dos.
- Pesé más la reproducción con y sin parche y las pruebas leídas que la lectura del diff, que es de una línea.
- Duda: no probé el otro teléfono con la bóveda real (synctest), porque el cambio es solo de render y el camino de entrada (`okShared`) no se toca; lo cubrí simulando las fechas que `okShared` deja pasar.
- Sesgo posible: tentación de rechazar por el «NaN de undefined»; no lo hice porque es idéntico a lo que ya mostraba la hoja de la deuda antes del parche y el arreglo no lo introduce.
