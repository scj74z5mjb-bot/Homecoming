# R1-02 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R1-02/parche.diff`. Base: `claude/dreamy-faraday-wt46rh` en 7e2ce8c (blob de `app/index.html` ecad733, el mismo que pide el parche).
Mi copia del parche (igual al del arreglador, sin cambios míos): `scratchpad/v751/R1-02/adversario-1.diff`.

Ojo: el worktree que me dieron estaba en f4146a1 (viejo); ahí el parche no aplicaba. Lo moví a `claude/dreamy-faraday-wt46rh` con `git reset --hard` (worktree limpio) y ahí sí: `git apply --check` OK, `git apply` OK.

## 1 · ¿Arregla lo que dice?

Reproducido en v7.50 (sin parche), con la prueba nueva: un archivo sin `fund.monthly` se restauraba —`toast: 'Respaldo restaurado.'`, `okFile: True`, `freeCash_finito: False`— y Hoy decía «No alcanza por ₡0».

Con el parche, `pruebas/v751/r1-02.py` pasa (rc 0, asserts, `errores_consola: []`):
- 10 rechazados con el texto que ya existe «Ese archivo no es un respaldo de Homecoming.», sin pregunta y sin cambiar nada: sin `fund.monthly`, sin `fund.balance`, `fund={}`, nombre objeto/número/31 letras, tema `'x'`/`{}`, onboarded `'no'`/`null`.
- 12 aceptados de control: nombre de 30, nombre `null`, archivo viejo sin name/theme/onboarded/tips/toured, tema dark/light, onboarded true, `fund.monthly=0`, y los cinco montos en `null` (entran y cuentan como 0: `freeCash()===101292` con `fund.monthly=null`, `561292` con `budget=null`).
- Dato malo ya adentro (`delete S.fund.monthly` y `=null`): `freeCash()` = 101292 = esperado; «₡101,292» aparece en Hoy y en Tu plata; sin NaN/undefined/Infinity.
- `okShared` del camino del otro teléfono: sin `salary`/`essentials`/`budget`/`fund.balance`/`fund.monthly` → false; en `null` → true; el bueno → true.

## 2 · ¿Rompe algo alrededor?

Todo corrido con el parche aplicado, cada valor leído:
- `seguridadtest.py` rc 0 (asserts): los `false` son los rechazos esperados (`1_cur_joined`, `5_clave_joined`, `13_validador` malos); `errores_de_pagina: []`.
- `synctest.py` rc 0: 0 `false`, `errors: []` (conectar con código, fusión, rotar, sacar teléfonos, borrar).
- `syncfix.py` rc 0: 0 `false`, `errores: []`.
- `campostest.py` rc 0 (asserts): los `false` son `okShared` de casos malos y `malo: false`; `errores_consola: []`.
- `invariantes.py` rc 0: i1–i8 true, `i18n es 779 / en 779 ok`, `errors: []`.
- `mathcheck.py`: 240 escenarios 0 mismatches, 400 nuevos `{}`, `split_sum_bad 0`.
- `v734test.py` rc 0: 0 `false`, todas las listas `errors_*` vacías (Tu plata y el recibo usan `freeCash`).

## 3 · Reglas

- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Diccionario I18N (líneas 383–1115) idéntico antes y después (`diff` vacío). Ningún texto visible nuevo ni cambiado; los rechazos usan `restore_bad`, `sy_err_key`, `sy_err_code` que ya existían.
- Ediciones: los 5 textos reemplazados aparecían una sola vez (`grep -c` = 1 cada uno); 3 marcas `v7.51 · R1-02` (dos ediciones de `okShared` van en el mismo bloque comentado).
- esc(): el nombre que entra por archivo sigue saliendo por `esc()` como desde v7.44; `field()` ya escapa el valor. No hay HTML nuevo.
- Matemática: `freeCash` solo cambia cuando `fund.monthly` no es número (undefined/null → 0); con número da lo mismo. `simulate` no se toca.

## 4 · Casos borde propios

- ¿Puede un estado legítimo no traer alguno de los cinco montos y quedar desconectado del otro teléfono? No: `sample()` (estado inicial y bienvenida), `onbFinish` (`essentials:0`, `fund:{balance:0,monthly:0}`), los 5 escenarios de ejemplo y el primer commit del repo (ccc7fa1: `fund:{balance:…,monthly:…}`) traen los cinco. `shared()` solo omite claves `undefined` y no hay `delete S.salary/essentials/budget/fund.*` en el código. `applyShared` borra claves que no llegan, pero lo que llega ya pasó `okShared`.
- `theme`: solo se asigna `'auto'/'light'/'dark'` (botones) o se copia; `name` siempre `cleanName(...).slice(0,30)` o ausente; `onboarded` solo `true/false`. Nada legítimo queda fuera.
- Script propio (`adv1/borde.py`): escenario «tight», `delete S.fund.monthly`, guardar, **recargar**, a **320 px de noche** y 390 de día: Hoy, Deudas, Tu plata, Progreso, Ajustes y «Hasta que te paguen» sin NaN/undefined/Infinity; `freeCash` = −43000 = esperado; campo del ahorro en Ajustes vacío (no «undefined»); **sin deudas** y pago 0 → 200000; consola limpia.

## Lo que no es del parche (nota, no rechazo)

- `app/sw.js` sigue en `homecoming-v7.50`; el salto a v7.51 lo hace quien integre la tanda.
- Regla 1 (spec antes que código): el parche no toca `docs/`; la nota v7.51 del spec queda para la integración.

## Cómo llegué aquí

Supuse que la base correcta era `claude/dreamy-faraday-wt46rh` (lo dice la tarea) y no el commit viejo del worktree; por eso lo moví antes de juzgar. Pesé más reproducir el caso original sin parche y luego buscar un estado legítimo que el `rq` nuevo dejara fuera (sería lo peor: desconectar teléfonos sanos); no lo encontré ni en el código ni en el primer commit. Dudas: no revisé los 3.994 estados reales que cita v7.45, solo el código y la historia de git; me apoyé en que `shared()` siempre lleva los cinco. Sesgo posible: los siete scripts pasaron a la primera y eso inclina a aprobar; lo compensé leyendo cada `false` para ver si era un rechazo esperado.
