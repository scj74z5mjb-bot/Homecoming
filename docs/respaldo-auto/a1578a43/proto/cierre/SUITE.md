# Suite completa del prototipo — proto/union @ 2d409ae

- Worktree: `/home/user/Homecoming/.claude/worktrees/union` (rama `proto/union`, HEAD `2d409ae`, árbol limpio antes y después; las capturas `*.png` están en `.gitignore`).
- Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
- Corridas una por una (script `run.sh`, sin paralelo), 2026-10-01 18:39–19:05. Carga de la máquina al empezar cada una: 0,15–1,78 (4 núcleos), sin otras pruebas corriendo.
- Salidas completas: `scratchpad/proto/cierre/out/<prueba>.log`; resumen en `out/resumen.tsv`.
- No se tocó código de la app ni de las pruebas.

## Resultado

**25 de 25 pasan** (las 23 de la lista de CLAUDE.md del worktree, que ya incluye `cuotastest.py`, más `primerusotest.py`). Ningún error de consola ni de página en ninguna. Tiempo total: 1519 s (~25 min).

Como ninguna falla, no hubo que comparar fallas con `bdb94fb`. Igual se hizo un cruce corto (abajo): las pruebas nuevas del cierre (HEAD) contra la app de `bdb94fb` fallan justo en lo que arreglan los commits del cierre, así que lo que verifican sí distingue.

| # | Prueba | Código | Tiempo (s) | Carga | Valores leídos | `false` y listas no vacías: ¿esperado? |
|---|---|---|---|---|---|---|
| 1 | invariantes.py | 0 | 12,6 | 0,15 | i1–i8 todos `true`; `i6_leaks` []; i18n es 851 = en 851, ok; undo n 6→5 y saldo vuelve a 9 200 000 (ok); confirmar abre y cancelar deja 3 deudas; `errors` [] | `tour.hidden: false` esperado: el recorrido de Hoy tiene 4 pasos y la prueba avanza 3. |
| 2 | journey.py | 0 | 17,2 | 0,41 | todos los cambios de tema sin sacar de bienvenida/onboarding/Armá tu plan (`toggle_failures` []); valores tecleados se mantienen; .ics: 3 eventos, 5 alarmas, balanceado, 73 octetos por línea; reset → bienvenida; ejemplo sobrevive recargar; `errors` [] | Sin `false`. `reveal` = «98012345…» es el carrete a medio rodar (98 h + tiras de dígitos); la prueba no lo verifica, solo lo imprime. |
| 3 | onbtest.py | 0 | 12,7 | 0,45 | sin pantalla del nombre (spec 6l), vacío rechazado, atrás guarda el valor, pregunta 3 sin «salario neto», revelación 1,432 h = 1,432 h, reset y ejemplo bien, píldora de idioma en/es; `errors_es`/`errors_en`/`underwater_errors` [] (render bajo el agua 0,05 s) | `after.onb: false` esperado (ya salió de la bienvenida). |
| 4 | wiztest.py | 0 | 24,5 | 0,72 | 390/360/320: `layout_problems` [], `errors_*` []; filas del paso 5 suman 260 000 = presupuesto = suma del mes; paso 4: dice deuda sugerida, diferencia «casi igual» (₡1 822 < 1 h), puerta a la otra, sin «Bola de nieve/Avalancha»; un solo paso en Hoy (ess → rate → yearly → []); `en_wizard` true | `wizard_debts[0][4]` y `[1][4]` = `aprUnknown: false` (tasas conocidas: esperado); `after.banner: false` esperado (el aviso se va al terminar el plan). |
| 5 | v710.py | 0 | 21,6 | 0,54 | 11 hojas a 390/360/320 sin desborde ni filas desalineadas (`layout_problems` []); «Me cayó plata extra» baja el saldo 100 000 sin marcar el mes; tipos viejos → card,loan,loan; `errors_*` [] | Los 9 `*_insurance_shown: false` son las hojas que no son de préstamo: esperado (póliza solo en préstamos). |
| 6 | achtest.py | 0 | 90,1 | 0,52 | asserts de Progreso B todos `true` (siguen a–f, álbum 26 filas, puerta del camino 10 %, 18 pagos, hojas abren arriba y vuelven a su lugar, tarrito 137 de 173 h, «Falta 1 h», nombres sin cortes a 320/340/360); `layout` []; todos los `errors_*` [] | `date_html_escaped.img: false` = no se inyectó el `<img>` (bueno). `tocable_al_abrir.*.ve: false` en 360×640, 375×667, 390×664, 393×659 y 430×740: esperado por diseño de la prueba (solo exige la puerta a la vista a 320×568 y en pantallas altas; achicar el tarrito fuera de 320 es decisión de Wilmer, ABANICO §4). Puerta a 692 px con la barra en 560–660. |
| 7 | mathcheck.py | 0 | 3,3 | 1,02 | 240 escenarios, 0 diferencias, interés máx. ₡0; 400 nuevos sin diferencias; cuotas 88 sin diferencias; split 0, seq 0, hits 0 (6473 meses); **«Terminás todo» (B6): 288 casos, 0 diferencias, 54 del caso B6** | Sin `false`. `paid_off_scenarios` 239 de 240: igual en `bdb94fb` (un escenario no termina; ambos motores coinciden). |
| 8 | stktest.py | 0 | 82,3 | 1,02 | script rechaza lo malo sin escribir; integra 4 claves nuevas; 8 stickers de Astra en el repo, en orden de ACH; día y noche: img donde va, 288 px, rotación y sombra; `errors_*` [] | Sin `false`. El sticker que cae en la tira es `svg` (s_early es de código): esperado. |
| 9 | nametest.py | 0 | 25,9 | 1,18 | 38 valores `true`; tarjeta del nombre en Hoy a 320 (211 px, dentro); escape de nombres con HTML en todas las pestañas y hojas; `layout` []; `errors_*` [] | Sin `false`. |
| 10 | hoytest.py | 0 | 34,2 | 1,05 | logo, orden de tarjetas, lista del mes en hoja, carrete vuelve a texto (`reels` 0, fila 0 px), lo básico, edición en Armá tu plan, recorrido, «tu día de pago»; **una deuda: pendiente → [reminders], pagada con saldo → [reminders], en ₡0 → «Todo lo de este mes está pagado» sin puerta**; chanchito de noche 2380 px oscuros; `errors_*` [] | Sin `false`. |
| 11 | v725test.py | 0 | 114,8 | 1,78 | 118 claves, ningún `false`, ningún `errors*` con contenido | — |
| 12 | v727test.py | 0 | 83,8 | 0,62 | 122 claves, ningún `false` arriba; **`debt_rows_ordinal_en` true** («due on the 1st/2nd/3rd/11th/12th/13th/21st/22nd/23rd/31st», cuotas incluidas; español «toca pagar el N»); `errors*` [] | `zero_debt_rows.*[i][0]: false` = las dos deudas en cero (sin saldo): esperado, la prueba exige que esas no digan «toca pagar». |
| 13 | v729test.py | 0 | 72,1 | 0,45 | 98 claves, ningún `false`, `errors*` [] | — |
| 14 | v734test.py | 0 | 21,7 | 0,45 | 48 claves, ningún `false`, `errors*` [] | — |
| 15 | synctest.py | 0 | 42,4 | 0,43 | 40 verificaciones `true` (servidor, clave, código, fusión, sin internet, rotar, borrar, sw no guarda la API); `errors` [] | Sin `false`. |
| 16 | v740test.py | 0 | 5,9 | 0,22 | casa de día y de noche, cambio de tema, reducir movimiento, 320/360; recomposición: diferencia media 5,7 (la vieja 5,41), p99 36 (29), `recompose_ok` true; `errors_*` [] | Sin `false`. |
| 17 | presupuestocheck.py | 0 | 11,8 | 0,20 | «OK: 512 escenarios, 41948 comparaciones»; `fallas` {}; `errores_consola` []; diferencia máx. ₡0 salvo `split.monto` ₡0,5 (redondeo de la parte de cada uno, dentro de la tolerancia) | `hallazgos` D2 (2), D7 (92), D9 (96 y 129) y `observaciones` (sobre, 2): esperados, son lo que espera decisión de Wilmer y la prueba los lista aparte. |
| 18 | presupuestotest.py | 0 | 10,0 | 0,57 | 33 verificaciones `true`; todos los `errors*` [] | Sin `false`. |
| 19 | syncfix.py | 0 | 77,1 | 0,56 | 15 casos con todas sus claves `true` (subida cortada, 404 ajeno, logros, rotar, Armá tu plan y hojas abiertas, lo borrado gana, sw con 503 y sin internet, redirecciones); `errores` [] | Sin `false`. |
| 20 | seguridadtest.py | 0 | 72,9 | 0,63 | todas las listas `*_hits` []; planes con HTML, ids, fechas y método malos rechazados; `__proto__` no entra; monto infinito; subidas 200; `13_b1` ['', '', '', 3]; `errores_de_pagina` [] | `1_cur_joined` y `5_clave_joined: false` = el plan/clave malos no se conectan (esperado). `13_validador` tipo_con_html, id_constructor, id_tostring, moneda_html `false` = el validador los rechaza (esperado; `13_validador_ok` true). `4_method_paso` null: no quedó Armá tu plan abierto (esperado). |
| 21 | botonestest.py | 0 | 89,7 | 0,73 | 4 pestañas, hojas y Armá tu plan a 320/360/390, día y noche: `fuera` [] y `cortado` [] en todas; `*-errores` [] | `columnas` solo en Ajustes («Español»/«Claro» u «Oscuro», segmentos de distinto ancho): está en `PERMITIDO` (`on|>seg`), esperado. |
| 22 | margenestest.py | 0 | 97,4 | 0,24 | 192 pantallas: `fuera`, `anchos`, `dos` vacías en todas; margen igual en todas las hojas (22/22; Armá tu plan 0/0); campos de 48 px; errores [] | Sin `false`. |
| 23 | campostest.py | 0 | 78,4 | 0,27 | a1–a14 pasan sus assert; `errores_consola` [] | `a3_malos.*.okShared: false` = archivos con montos negativos, salario 0, horas 0, moneda 9, interés null, ahorro y gasto negativos rechazados (esperado). `a5.*.malo: false` = ahorro sin NaN (bueno). `a11.dice_ya_anotaste: false` esperado (lo exige el assert). |
| 24 | cuotastest.py | 0 | 119,1 | 0,94 | 139 claves, todos los assert pasan; todos los `errs_*` [] | Todos los `false` son valores exactos que el assert exige: `pay_sheet` sin intereses ni póliza; `ok` [T,T,F,F,T,T,T] (okShared rechaza dos casos malos); `b2_a` sin aviso; `wiz_vis_390/320` y `sheet_vis` campos ocultos según el tipo; `b3_a_bien`/`b3_terminada` hoja cerrada al guardar. `wiz_err_*` = «Falta cuántas cuotas quedan.» es el mensaje esperado. |
| 25 | primerusotest.py | 0 | 297,4 | 0,89 | 88 claves: idioma a 320/360/390, nombre, pregunta 3, recorrido (incl. 430 de noche, al pie de la letra a 390/360), consejos, «Más abajo» (nunca tapa, en inglés); ningún `false`; todos los `*_errores` [] | Sin `false`. |

## Cruce con `bdb94fb` (las pruebas del cierre contra la app de antes)

Se extrajo `bdb94fb` con `git archive` a `scratchpad/proto/cierre/bdb94fb/` (sin tocar el repo) y se corrieron las pruebas de HEAD contra esa app:

| Prueba (HEAD) | App `bdb94fb` | Dónde falla | Commit que lo arregla |
|---|---|---|---|
| mathcheck.py | código 1 | `plan_end_mismatches` 16 de 288 («1 mes (noviembre de 2026)» donde va octubre) | 787429d (B6) |
| hoytest.py | código 1 | `one_debt_zero_no_reminder` | 2d409ae (M1 Hoy A) |
| v727test.py | código 1 | `debt_rows_ordinal_en` | 15e1df0 |
| cuotastest.py | código 1 | paso 5 «Terminás todo en 1 mes (noviembre de 2026)» con Tele en cero en octubre (primer assert que corta; el de B7 queda después) | 787429d (B6); eab1ffc no se alcanzó a ver en este cruce |

`mathcheck.py` de `bdb94fb` contra su propia app: código 0, mismos números (239 de 240 pagados).

## Observaciones (no son fallas de pruebas)

1. `app/sw.js` sigue en `homecoming-v7.50` en `proto/union` (regla 3). Ya está en la lista de pendientes del prototipo («versión y caché»).
2. `primerusotest.py` no está en la lista de pruebas de CLAUDE.md del worktree (sí `cuotastest.py`).
3. `presupuestocheck.py` escribe su detalle en `/tmp/presupuestocheck/resultado.json` (fuera del worktree; lo hace siempre).
