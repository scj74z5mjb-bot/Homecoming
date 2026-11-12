# R4-02 · Adversario 1 · APROBADO

Parche: `scratchpad/v751/R4-02/parche.diff` (app/index.html, `syncConfirm`, 2 líneas → 8; prueba nueva `pruebas/v751/r4-02.py`).
Worktree: `wf_781f4aea-675-36`, puesto sobre `claude/dreamy-faraday-wt46rh` en `7e2ce8c` (la cabeza de hoy; entre `6ed1d74` y `7e2ce8c` solo cambian CLAUDE.md y el spec).
`git apply --check`: limpio. `git apply`: limpio. Mi parche (`adversario-1.diff`) es byte a byte igual al del arreglador: no cambié nada.

## 1. ¿Arregla el hallazgo?
Sí. `r1` de la prueba nueva contra el `index.html` sin parche (copia de `HEAD:app/index.html` en el scratchpad, mismo servidor local):
`AssertionError: {'A_saldo_d1': 620000, 'A_pagos': 5, 'A_tiene_el_pago_de_B': False, 'pantalla_al_dia': False, ..., 'C_saldo_d1': 620000, 'C_pagos': 5}` — exactamente lo que describe R4.md.
Con el parche, los cuatro casos pasan: r1 `A_saldo_d1 590000, A_pagos 6, C_saldo_d1 590000, C_pagos 6, pantalla_al_dia true`; r2 los dos pagos (590000 y 6380000, 7 pagos en A y en C); r3 B conserva lo no subido y A sigue en 620000; r4 plan idéntico. `errores_consola: []`. En todos: `boveda_vieja_borrada` (404), `boveda_nueva_existe` (200), `B_queda_fuera`, `C_ve_lo_mismo_que_A`, `toast_listo`, `clave_nueva` (SY.ver===1).

## 2. ¿Rompe algo alrededor? (pruebas existentes, valores leídos)
- `synctest.py` (copia temporal con puerto 31417 para no chocar con otros agentes; borrada después): 41 claves, ninguna `false`; `rotated`, `others_removed`, `old_copy_gone`, `other_phone_gets_it` true; `errors: []`.
- `syncfix.py` (copia temporal, puerto 42611; borrada): 16 casos sin ningún `false`, incluidos `syn10_rotar_solo_get`, `syn10_rotar_con_put`, `v743_rotar_carreras`; `errores: []`.
- `invariantes.py`: i1–i8 true, `i6_leaks: []`, I18N es 779 = en 779, `errors: []`.
- `mathcheck.py`: 240 escenarios, 0 diferencias; 400 nuevos, `new_mismatches: {}`, `split_sum_bad: 0`. (El parche no toca `simulate`; lo corrí igual.)

## 3. Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro archivos.
- Un solo trozo en el diff: `@@ -1977,2 +1977,8 @@`, dentro de `syncConfirm`. El diccionario I18N (383–1087) no se toca: cero textos nuevos o cambiados; paridad verificada por invariantes.
- esc(): el parche no manda nada a HTML; solo `applyShared`, `save(true)` y `render(true)`, que ya existían en `syncNow`.
- Edición única: el contexto reemplazado (las dos líneas de `const sy=…` y `if(p.old){…DELETE…}`) existe una sola vez; `git apply` lo confirma.
- Sin cambio visible: ninguna línea de CSS ni de plantilla. `render(true)` deja la página donde estaba (v7.25).

## 4. Casos borde propios (`adv/adv_r402.py`, servidor local en puerto al azar, reloj fijo, `errores_consola: []`)
- **a1 borrado que gana:** B quita d1 y respalda; A rota → A y un teléfono nuevo C quedan sin d1 (merge3/mergeList con la versión común de la clave vieja). **Recargar** A después: sigue con la clave nueva (`SY.ver===1`), sin d1, no cae en la bienvenida ni en Armá tu plan.
- **a2 sin internet al rotar:** termina con «No se pudo respaldar. Se intenta de nuevo solo.», la clave nueva queda guardada en localStorage, A no cambia (620000), la bóveda vieja sigue (200) y al volver la red `syncNow` crea la nueva (`ver 1`). Igual que antes del parche: la red que falla no aplica nada raro. (Que la bóveda vieja quede huérfana sin red es lo de siempre: cri-07, no es del parche.)
- **a3 dos teléfonos con cambios distintos respaldados** (B pagó d1, C pagó d2): A rota y trae los dos; un cuarto teléfono con la clave nueva ve `[590000, 6380000]`, 7 pagos.
- **a4 `syncSoon` real (sin el stub de la prueba), 320 px y de noche:** A paga d2 y a los <2 s confirma la rotación (queda un temporizador que `clearTimeout` mata): A y C quedan con los dos pagos; sin desborde horizontal; `isDark()` true.
- **a5 vuelta en camino de verdad** (GET con 1,5 s de retraso, `syncBusy` true al confirmar): el pago de B igual llega (590000, 6 pagos en A y en C). La guarda `SY!==sy` de la vuelta vieja y el `syncIdle()` nuevo se llevan bien.
- No probé datos de ejemplo con el respaldo encendido: `applyShared` ya hace `delete S.demo` igual que en `syncNow`; no es camino nuevo. Sin deudas: la fusión con listas vacías es la misma de `syncNow` (cubierta por `fusion` y `control` de syncfix).

## Lectura del código (lo que busqué y no encontré)
- Carrera entre `shared()` y `applyShared`: `L=shared()` se toma después del `await unseal` y no hay otro `await` antes de aplicar; no se pisa un cambio hecho en medio (syncNow necesita el `continue` porque sí tiene awaits entre medio).
- `o.ver`/`o.base` viejos mutados por una vuelta en camino: `syncNow` solo los escribe después de pasar la guarda `SY!==sy`, y si ya los escribió, la fusión con la versión nueva da lo mismo.
- `save(true)` no programa `syncSoon` (q=true): el único `syncNow` posterior es el de `syncConfirm`, con la clave nueva. Correcto.
- `okShared` falso o 404 de la bóveda vieja: se salta en silencio y se borra, como antes. No es regresión, pero es el mismo agujero de siempre (nada se avisa).

## Lo que sigue abierto (no bloquea; ya lo dice el arreglador)
- **Decisión de Wilmer** (R4.md lo marca): en una separación quizá no quiera traer lo último del otro. El parche sigue 6j «nada se pierde en silencio»; si decide lo contrario, se revierte esta parte y se invierten r1/r2.
- Spec 6j, línea en «Sacar a los otros teléfonos» (regla 1); caché `homecoming-v7.51`; agregar `python v751/r4-02.py` a CLAUDE.md.

## Cómo llegué aquí
- **Supuse** que la regla buena es la del hallazgo (lo respaldado se trae, lo no subido se queda). Es decisión de producto, no mía; la dejo marcada.
- **Pesé más** las carreras con una vuelta en camino (a5 y syncfix) porque es donde v7.42–v7.43 ya se rompieron dos veces, y el camino sin red (a2) porque ahí el parche agrega una espera nueva antes del DELETE.
- **Dudas:** todo corrió en Chromium con `servidor/local.mjs`, no en iPhone ni en Netlify real. El primer a5 no probó nada (mi `evaluate` esperó la promesa); lo corregí con `syncNow();0` y volví a correr solo ese caso.
- **Sesgos:** tendencia a aprobar porque la prueba del arreglador ya era buena; por eso escribí cinco casos míos antes de decidir. Borré mis copias temporales de synctest/syncfix (puertos distintos) para que no entren en el parche.
