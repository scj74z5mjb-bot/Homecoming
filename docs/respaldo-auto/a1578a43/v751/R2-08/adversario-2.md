# R2-08 · Adversario 2 — APROBADO

Parche: `scratchpad/v751/R2-08/parche.diff` (ronda 2). Worktree `wf_781f4aea-675-72`. Estaba en `f4146a1` (viejo). Lo puse en la punta de `claude/dreamy-faraday-wt46rh` (`9666926`). `git apply --check` y `git apply`: limpio. No cambié código. Mi copia guardada (`adv2/parche-adversario-2.diff`) es idéntica byte por byte a `parche.diff` (`cmp`).

Salidas y guion en `scratchpad/v751/R2-08/adv2/`.

## 1 · ¿Arregla lo que dice el hallazgo? Sí

Corrí `pruebas/v751/r2-08.py` contra tres versiones:

| versión | resultado |
|---|---|
| rama sin parche (v7.50) | falla en el caso 2: el 15-11-2027 con el monto de 2026, `pasos` = `['pay']`. Es el caso original de R2-08. |
| parche de la ronda 1 (`r1/app/index.html`) | falla en el caso 3: tocar el paso deja `year` en 2026 y el paso queda pegado. Es el callejón del adversario 1. |
| este parche | pasa, exit 0. `2_nov_2027` = `['pay','agui']`. `3_hoja.year` = 2027. `3_mismo_monto` = `['pay']` con el monto igual. Sin errores de consola. |

El callejón del adversario 1 ya no existe. Con el mismo monto, tocar el paso lo cierra. Con monto 0, tocarlo no lo cierra (`1_cero_solo_tocar`: sigue `agui`, `year` null).

## 2 · ¿Rompe algo alrededor? No

Leí cada valor, no solo el exit 0. Con `adv2/scan.py` busqué todos los `false` y todas las listas de errores no vacías.

- `invariantes.py`: i1–i6 e i8 true (el script no tiene i7), i18n 779/779 ok, undo ok, confirm ok, tour ok, errors [].
- `hoytest.py`: 37 valores, 0 false. `reels` y `fila` en 0, igual que antes. Todos los `errors_*` vacíos.
- `v725test.py`: 129 valores, 0 false, errores vacíos.
- `v729test.py`: 88 valores, 0 false, errores vacíos.
- `v734test.py`: 41 valores, 0 false, `agui_suggests` true, errores vacíos.
- `mathcheck.py`: 240 escenarios, 0 diferencias. 400 nuevos, `{}`. `split_sum_bad` 0.
- `journey.py`: 21 valores, todo true, `toggle_failures` [], errors [].
- `synctest.py` (copia con puerto 34871): 39 valores, todo true, errors [].
- `seguridadtest.py` (copia con puerto 41297): igual al del arreglador salvo el código al azar. Los `false` son rechazos esperados (`1_cur_joined`, `5_clave_joined`, entradas malas de `13_validador`). `13_validador_ok` true, `6_merge_aguinaldo` "number", `errores_de_pagina` [].
- `syncfix.py` (copia con puerto 47213): todo true menos `syn11_un_404`. Ese caso cayó por `EADDRINUSE` en el puerto 47214, ocupado por otro proceso, no por el parche. Lo corrí solo (`SOLO=syn11_un_404`, puerto 52741): los tres valores true, errores [].

Las copias de las pruebas con otro puerto las borré antes de guardar el parche.

## 3 · Reglas

- **Regla 5:** `grep -c '(?<'` da 0 en `encuesta.html`, `guia.html`, `index.html` y `presupuesto.html`.
- **Regla 4:** cada texto que reemplaza el parche aparece 1 vez en la base (`grep -cF` = 1 en los cinco).
- **Regla 7 y sin cambio visible:** `JSON.stringify(I18N)` es igual antes y después en el navegador (`A_i18n_igual` true). El diff toca 5 líneas (1154, 1593, 1896, 2010, 2092), todas después del diccionario (383 a ~1088). No hay texto nuevo ni CSS.
- **Regla 6:** `aguiYear` nunca va a HTML. Restauré un archivo con `aguiYear:'<b>2027</b>'` y el HTML no contiene esa cadena (`D_anio_texto.html_crudo` false).
- **Regla 10:** `mathcheck.py` pasa. El parche no toca números.

## 4 · Casos borde (`adv2/borde2.py`, reloj fijo, zona CR, servidor en puerto al azar)

- **320 px de noche, sin deudas, monto de 2026, 15-11-2027:** sale `[plan, agui]`. El botón va de 43 a 277 px y no hay scroll horizontal (`scrollWidth` 320). Al tocarlo pasa a Tu plata, el campo queda a la vista y el año se guarda en 2027. En Hoy queda `[plan]`. Al recargar sigue igual.
- **Los 6 datos de ejemplo cargados en noviembre de 2027:** no sale el paso, igual que en v7.50 (el monto cuenta como de este año). Al recargar queda marcado 2027. En noviembre de 2028 el paso vuelve.
- **Restaurar un archivo:**
  - con `aguiYear` 2026: el paso sale y tocarlo lo cierra;
  - sin año (archivo de v7.50): cuenta como de este año;
  - con año como texto o como objeto: no se cae, el paso sale y tocarlo deja 2027 como número.
- **Dos teléfonos con el parche:** A toca el paso y B, al sincronizar, queda con 2027 y sin el paso. En 2028, a la vez, A toca el paso y B escribe 1 700 000. Los dos quedan con 1 700 000 y 2028, sin el paso, y con el mismo `shared()`.
- **Otro teléfono todavía en v7.50:** no hay errores ni subidas en bucle. El teléfono viejo no guarda `aguiYear`, y cuando sube algo se lo quita al nuevo. El nuevo lo toma como de este año, y al recargar vuelve a quedar con el año. Es pasajero: el teléfono viejo se actualiza con el service worker. El arreglador ya lo había avisado.
- **Bienvenida nueva** (caso 8 de la prueba): no guarda nada ni marca el año.

Errores de consola en mi guion: solo dos «404» del respaldo al activarlo (la bóveda todavía no existe). Pasa igual sin el parche.

## Skill usado: `code-review` (nivel medio)

Dio tres puntos. Los evalué así:

1. **«Lo anotado antes de v7.51 queda como de este año.»** Si fuera de 2025, el paso no saldría en 2026. No aplica: el repositorio empieza el 2026-09-26, así que no existe ningún monto de 2025. Lo anotado hasta hoy es para el aguinaldo de diciembre de 2026. v7.50 tampoco mostraba el paso con monto.
2. **Teléfono en v7.50 borra el año.** Confirmado en mi caso F. Es pasajero y ya estaba avisado. No bloquea.
3. **`aguiYear` no se valida en `okShared`.** Confirmado en mi caso D: un año raro hace salir el paso hasta que se toca. No llega a HTML ni tumba la app. Otras claves compartidas tampoco se validan (`planDone`). Es opcional; no bloquea.

## Lo que queda para Wilmer o para quien integre (no bloquea)

- **Spec, regla 1.** 6e5 «Tus próximos pasos», punto 8, dice «sin monto». Ahora es «sin monto de este año», y tocar el paso cuenta como revisarlo. Hay que escribirlo en el spec y que Wilmer lo apruebe. El hallazgo original decía que tocaba 6e5 D.
- **«Mirar = revisado».** Tocar el paso por error lo cierra hasta el año siguiente. Una confirmación explícita («Sigue igual») sería texto nuevo: la decide Wilmer.
- **El paso puede no verse.** Si hay 3 pasos antes (ejemplo `tight` en 2028: pay, fund, yearly), queda cuarto y `slice(0,3)` lo esconde. Ya pasaba en v7.50 con monto 0; no es del parche.
- **Caché.** `sw.js` no se subió. Lo sube quien integre v7.51.

## Veredicto

Aprobado. Arregla R2-08 y quita el callejón de la ronda 1. Sin texto ni diseño nuevo. Pasan las 10 pruebas de la zona y mis casos borde.

## Cómo llegué aquí

- **Supuestos:** que «tocar el paso = lo revisé» es aceptable sin texto nuevo, porque el paso lleva justo al plan del aguinaldo. Lo marco como decisión de Wilmer.
- **Lo que más pesé:** el caso original y el callejón de la ronda 1, probados contra las tres versiones. Después, lo que viaja entre teléfonos y archivos: es donde un dato nuevo suele romper cosas.
- **Dudas:**
  - Un teléfono en v7.50 borra el año. Es pasajero, pero existe.
  - No probé en un iPhone real; todo es Chromium.
  - La falla de puerto de `syncfix` la atribuyo a otro proceso. Lo sostiene el `EADDRINUSE` y que el caso pasó solo.
- **Sesgos posibles:** inclinarme a aprobar porque el arreglador siguió la salida que propuso el adversario 1. Para compensarlo:
  - corrí un `code-review` aparte;
  - armé casos que la prueba del arreglador no cubre: noche a 320 px, ejemplos, archivos raros, dos teléfonos a la vez y un teléfono viejo;
  - verifiqué cada punto del `code-review` con datos, en vez de descartarlo.
