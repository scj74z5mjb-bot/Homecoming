# R7-01 · Recargar mientras editás una deuda en Armá tu plan ya no vacía el formulario (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar el motor. Cubre también R3-05 (mismo hallazgo, otro revisor).

## Qué pasaba
El borrador de Armá tu plan (`wizDraft`, v7.34) guarda `wiz.edit`, pero el formulario solo se llenaba en el clic de `wiz-edit`. Al recargar (o cuando iOS recarga la app al volver del banco) la pantalla volvía en modo edición —«Editá esta deuda», la deuda resaltada, «Guardar cambios»— con todos los campos vacíos y «Tarjeta» marcado. Si la persona llenaba lo que veía y guardaba, `Préstamo Popular` quedaba `card` con póliza 0, sin aviso.

Reproducido con Playwright antes de tocar nada (`repro.py` en esta carpeta): antes de recargar `type:'loan', bal:'6400000'`; después `type:'card', bal:''`; guardada `['Préstamo Popular','card',5000000,0]`.

## Qué cambié (`app/index.html`, 1 línea nueva, texto de anclaje único)
Después del primer `render()` del arranque:

```
if(wiz&&wiz.edit!=null){const d=wiz.step===1?(wiz.debts||[])[wiz.edit]:null;if(d)wizFill(d);else{wiz.edit=null;render();}} /* v7.51 · R7-01 · … */
```

- Si el borrador trae una edición válida (paso 1 y la deuda existe): `wizFill` la vuelve a poner en el formulario, igual que al tocarla. Tipo, nombre, saldo, tasa (o «No la sé» con la tasa apagada y su ayuda), mínimo, día y póliza quedan como antes de recargar.
- Si no cuadra (deuda que ya no está, `edit` fuera del paso 1, borrador sin deudas): se sale de la edición y se vuelve a dibujar. Sin errores.

Elegí el arranque y no `renderWiz` porque es el único punto donde se retoma el borrador; meterlo en `renderWiz` habría cambiado también qué pasa al quitar una deuda mientras editás otra. Tampoco puse `wiz.edit=null` a secas al restaurar (la otra opción del hallazgo): el spec pide volver a donde estabas.

## Prueba nueva: `pruebas/v751/r7-01.py` (usa `assert`, reloj fijo, `APP`/`CHROME` del entorno, imprime JSON, `SOLO=c1` corre uno)
- c1 · préstamo del ejemplo: editar → recargar → el formulario vuelve idéntico (11 campos comparados uno a uno, `loan`, póliza visible, la deuda resaltada); «Guardar cambios» sin tocar nada deja la deuda igual y el mismo número de deudas.
- c2 · préstamo anotado en la sesión con «No la sé» y póliza 20000: recargar conserva la casilla, la tasa apagada y vacía, la ayuda del tope y la póliza; cambiar solo el nombre guarda `loan`, `aprUnknown`, tasa tope 36,48 y póliza 20000.
- c3 · tarjeta: lo escrito y no guardado no vuelve (el borrador no lo guarda), pero el formulario trae la tarjeta tal como está, sin póliza.
- c4 · borrador que no cuadra (`edit=99`, `edit` en el paso 2, sin deudas): sale de la edición, título normal («Deuda 4»), 0 errores.
- c5 · control: recargar en el paso 1 sin editar sigue igual (formulario vacío, título normal); cancelar la edición después de recargar también.

Sin parche (copia de `HEAD:app/` por `APP=`): c1, c2, c3 y c4 fallan con `AssertionError`; c5 pasa (es el control). Con parche: los 5 pasan, `errores: []`. Salidas en `sin_parche.out` y `con_parche.out`.

## Pruebas existentes corridas con el parche (valores leídos, no solo el código de salida)
- wiztest: `errors_390/360/320: []`, `layout_problems: []`, deudas y sumas del paso 5 iguales.
- campostest: pasa; el JSON es idéntico al de la corrida del hermano R7-04 (mismos `false` esperados: rechazos de `okShared`, `malo: false`).
- v729test (98 claves) y v734test (48 claves, `reload_keeps_wizard: true`, `draft_cleared: true`): ningún `false`, listas de errores vacías.
- journey: `wiz_form_kept`, `wiz_budget_kept`, `demo_survives_reload: true`, `errors: []`.
- invariantes: 8 invariantes en true, i18n 779/779 ok, `errors: []`.
- mathcheck: 240 escenarios, 0 desajustes; 400 nuevos, `{}`; `split_sum_bad: 0`.

## Para quien integre
- `app/sw.js` sigue en `homecoming-v7.50`: lo sube a v7.51 quien junte los parches, una sola vez (regla 3); ningún parche hermano lo toca.
- Spec: no hace falta regla nueva; la conducta es la que ya promete «recargar nunca saca del armado del plan» (6e9 D). Si se agrega la nota «v7.51» al estilo de la de v7.50, este arreglo va ahí como R7-01/R3-05.
- Parche: `parche.diff` en esta carpeta (1 línea en `app/index.html` + `pruebas/v751/r7-01.py`); aplica limpio sobre `claude/dreamy-faraday-wt46rh` (6ed1d74), comprobado con `git apply --cached --check` sobre un índice temporal de esa rama.
- El worktree venía en `f4146a1` (220 commits atrás); lo moví a `6ed1d74` antes de tocar nada para que el parche calce.

## Cómo llegué aquí
- Supuse que «volver como antes de recargar» vale más que «salir de la edición», porque el spec 6e9 D promete retomar el armado del plan y el hallazgo lo pone primero. Pesé más no cambiar nada fuera del arranque.
- Dudas: lo escrito en el formulario y no guardado se pierde al recargar (c3 lo documenta); el borrador nunca lo guardó y guardarlo es otro cambio. Si la deuda cambió en otro teléfono mientras editabas, el formulario trae lo del borrador, no lo nuevo: eso ya lo junta `wizFinish` (syn-05).
- No probé en iPhone real: la recarga de iOS al volver del banco la simulé con `reload()` en Chromium.
- Sesgos: escribí la prueba después de ver el arreglo funcionar, así que pude cubrir lo que arreglé y no lo que no vi; por eso metí c4 (borrador roto) y c5 (control), que no salen del hallazgo.
