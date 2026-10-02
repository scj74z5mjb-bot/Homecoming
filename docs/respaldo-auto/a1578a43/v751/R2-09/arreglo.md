# R2-09 · el historial de Progreso mostraba la fecha cruda «2026-09-15»

**Estado:** listo.

## Qué pasaba
En `vProgress()` (app/index.html, sección «Historial») cada fila llevaba `<small>${esc(p.date)}</small>`, o sea el ISO guardado. La hoja de la deuda ya usaba `fmtLong(p.date)` («15 de septiembre de 2026» / «September 15, 2026»). Reproducido con Playwright: las cinco filas del ejemplo salían como `2026-09-15`, `2026-09-05`… y la hoja de la misma deuda decía «15 de septiembre de 2026».

## Arreglo (mínimo)
- `app/index.html`: `esc(p.date)` → `fmtLong(p.date)` en esa fila (el texto ya viene por `t('date_long')`, que existe en ES y EN; `fmtLong` escapa el año). Comentario `/* v7.51 · R2-09 · … */` al inicio de `vProgress()` (fuera del template literal, para que no salga en pantalla).
- `app/sw.js`: caché `homecoming-v7.50` → `homecoming-v7.51` (regla 3). Si otro parche de v7.51 ya lo sube, esta línea choca y basta con dejar una.
- Sin texto nuevo ni cambio de diseño: usa el formato que ya tiene el resto de la app.

## Prueba nueva
`pruebas/v751/r2-09.py` (APP y CHROME del entorno, reloj fijo 2026-09-30, `assert`, JSON): carga el ejemplo, abre Progreso en ES y en EN, lee los `<small>` de las filas del historial, exige que ninguna parte del `innerText` tenga `\d{4}-\d\d-\d\d`, que la primera fila sea «15 de septiembre de 2026» / «September 15, 2026», y que la fecha coincida con la de la hoja de la deuda que abre esa fila. Sin errores de consola.
- Sin el parche (WIP commit y `git checkout HEAD~1 -- app/`): falla en `assert not crudas` con `['2026-09-15','2026-09-05','2026-08-20','2026-08-15','2026-08-05']`.
- Con el parche: pasa en los dos idiomas.

## Pruebas existentes (leídas, no solo el código de salida)
- `v725test.py`: 106 claves, ningún `false`, listas de errores vacías.
- `invariantes.py`: i1–i8 `true`, i6_leaks `[]`, i18n es 779 = en 779 `ok`, deshacer ok, errors `[]`.
- `mathcheck.py`: 240 escenarios, 0 mismatches; 400 nuevos, 0 mismatches; split_sum_bad 0.

## Parche
`parche.diff` (3 archivos, +39/−2). Verificado con `git apply --cached --check` sobre 6ed1d74 = `claude/dreamy-faraday-wt46rh`.

## Cómo llegué aquí
- Supuse que el worktree tenía que estar sobre la rama destino: venía 220 commits atrás (f4146a1), lo moví a 6ed1d74 con `reset --hard` antes de tocar nada.
- Pesé más que el arreglo sea exactamente el que propone R2.md: una función que ya existe, sin texto nuevo. No toqué el orden ni el `esc()` de nombres.
- Duda: el número de caché v7.51 lo van a subir varios parches a la vez; puede chocar al aplicar todos. Es un conflicto trivial.
- La prueba sin parche la corrí con un commit WIP en vez de `git stash` (la pila de stash es compartida entre sesiones).
- Sesgo posible: solo probé con los datos de ejemplo «base»; los pagos anotados a mano siguen el mismo camino (`S.payments[].date` en ISO), así que no vi razón para otro escenario.
