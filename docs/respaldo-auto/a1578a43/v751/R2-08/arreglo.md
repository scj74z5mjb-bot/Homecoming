# R2-08 · El aviso del aguinaldo no vuelve al año siguiente — ronda 2, listo

**Base.** El worktree estaba en `f4146a1`, 222 commits atrás. Lo puse en la punta de `claude/dreamy-faraday-wt46rh` (`9666926`) antes de tocar nada. El parche sale de ahí: `git apply -R --check` limpio.

**Qué rechazó el adversario.** El paso vuelve en 2027, pero si el aguinaldo es el mismo no se puede cerrar. El año solo se marcaba en el `change` de `#agui`, y el navegador no dispara `change` si el valor queda igual. Resultado: 50 días con el paso pegado.

**Arreglo** (`app/index.html`, 5 líneas, todas JS y fuera del diccionario, cada texto reemplazado verificado único; comentarios `/* v7.51 · R2-08 · … */`):
1. `change` de `#agui`: guarda `S.aguiYear` con el año de hoy (igual que la ronda 1).
2. `stepsList()`: el paso sale si falta el monto **o** si el monto es de otro año. `aguiYear==null` cuenta como este año. La ventana no cambia: 1 de noviembre al 20 de diciembre.
3. `load()`: datos de antes de v7.51 (monto sin año) quedan con el año de hoy y se guardan con `save(true)`, sin respaldo. Con `S&&` delante: un archivo con `null` se comporta como en v7.50.
4. `SH_KEYS` incluye `aguiYear`: el año viaja con el monto al otro teléfono.
5. **Nuevo en esta ronda:** en `case 'tab'`, si el botón trae `data-scroll="agui"` (solo lo trae el paso «Tu aguinaldo») y ya hay un monto, se marca el año y se guarda. Tocar el paso te lleva al plan del aguinaldo, que es lo que pide el paso («Decidí antes de que llegue a dónde va cada colón»). Mirarlo cuenta como revisado. Con monto 0, tocarlo no lo cierra (igual que en v7.50: falta anotar el monto).

Sin texto nuevo. Sin cambio de diseño ni de I18N (779/779). 0 lookbehind. `aguiYear` nunca va a HTML. No subí el caché de `sw.js`: lo sube quien integre v7.51.

**Prueba** `pruebas/v751/r2-08.py`: APP y CHROME del entorno, reloj fijo, zona CR, blur real con Tab (sin `dispatch_event`), assert, JSON. Casos:
1. ejemplo en 2026: no sale; con 0 sale; con 0, tocarlo no lo cierra; al anotar se va.
2. 15-11-2027 con el monto de 2026: **vuelve**.
3. mismo monto: tocar el paso marca 2027 (`3_hoja.year=2027`). Entrar y salir del campo, escribir el mismo monto y volver a Hoy: no hay paso y el monto sigue igual. El 20-12 tampoco sale.
4. otro monto desde Tu plata, sin pasar por el paso: se va.
5. ventana: 31-10 y 21-12 no sale; 1-11 y 1-12 sí.
6. datos viejos sin año: en 2026 no sale y queda marcado 2026; en 2027 sí sale.
7. `shared()` trae el año; `okShared` y `okFile` lo aceptan.
8. bienvenida nueva a 320 px de noche: no guarda nada ni marca el año.
En todos, cero errores de consola.

| contra | resultado |
|---|---|
| rama sin parche (`index.html` devuelto con `git checkout`; diff guardado en `solo-index.diff` y reaplicado) | **falla**, exit 1: `2_nov_2027` trae solo `['pay']` |
| parche de la ronda 1 (copia en `r1/app/index.html`) | **falla**, exit 1: `3_hoja.year=2026`, `3_mismo_monto` con `['pay','agui']` (el callejón del adversario) |
| parche de esta ronda | **pasa**, exit 0 (`out-r2-08.txt`) |

No usé `git stash` porque la pila es compartida con otras sesiones. El diff guardado y reaplicado da el mismo resultado.

**Pruebas existentes** (salidas `out-*.txt`; leí los valores, no solo el exit 0):
- `invariantes.py`: 8 true, i18n 779/779, undo y confirm bien, errors [].
- `hoytest.py`: 0 false. `reels` y `fila` en 0, igual que en la corrida del adversario.
- `mathcheck.py`: 240 escenarios con 0 diferencias; 400 nuevos `{}`; `split_sum_bad` 0.
- `v725test.py`, `v729test.py`, `v734test.py`: 0 false y todas las listas de errores vacías. v734 incluye `agui_suggests` true.
- `journey.py`: todo true, `toggle_failures` [], errors [].
- `synctest.py`: todo true, incluidos `unknown_key` y `merge_scalar_and_list`; errors [].
- `syncfix.py`: 0 false, errores [].
- `seguridadtest.py`: los `false` son rechazos esperados (`1_cur_joined`, `5_clave_joined`, entradas malas de `13_validador`); `13_validador_ok` true, `6_merge_aguinaldo` "number", errores_de_pagina [].

## Lo que decide Wilmer (no lo toqué)
- **Spec, regla 1.** 6e5 «Tus próximos pasos», punto 8, dice «sin monto». Ahora es «sin monto de este año». El paso se va al anotar el monto o al tocar el paso cuando ya hay uno. Hay que escribirlo en el spec y que Wilmer lo apruebe al integrar.
- **«Mirar = revisado»** es una decisión de comportamiento sin texto nuevo. Si Wilmer prefiere que el paso se quede hasta confirmar a propósito, hacen falta un botón o un texto («Sigue igual»), o vaciar el campo cada año. Eso cambia lo que se ve: es de él (6e5 D).
- La tarjeta de Tu plata sigue mostrando el monto del año pasado hasta que se cambie (6e5 D).

## Cómo llegué aquí
- **Supuestos.** El paso existe para que la persona vea el reparto del aguinaldo antes de que llegue. Tocarlo la lleva justo ahí, con el monto y la sugerencia. Por eso tomé el toque como revisión.
- **Lo que pesé más.** Que siempre haya salida sin texto nuevo. Que el arreglo de la ronda 1, que el adversario aprobó, quede igual. Agregué una sola línea, en el único botón con `data-scroll="agui"` (lo verifiqué con grep: 1).
- **Dudas.**
  - Con mezcla de versiones en dos teléfonos (uno en v7.50 que sube el plan sin `aguiYear`), el año se borra y se vuelve a marcar al recargar. En ese caso el paso podría no volver ese año. Es raro y se corrige solo cuando el otro teléfono actualiza.
  - No probé dos teléfonos reales tocando el paso. Lo cubre `save()` con respaldo y la fusión que ya probó el adversario.
- **Sesgos posibles.** Seguir la salida que propuso el adversario. Lo compensé haciendo que la prueba falle también con el parche de la ronda 1, no solo con v7.50, y revisando que con monto 0 el paso no se cierre por tocarlo.
