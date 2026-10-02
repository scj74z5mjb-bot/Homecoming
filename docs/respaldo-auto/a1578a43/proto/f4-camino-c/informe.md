# Informe · Carril 2, paso 2: Camino C («Te sugiero… ¿dale?») + D3-A sin apodos (spec 6l A: F4 Camino C y F3 D3-A)

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-2` · rama `proto/carril-2`, encima de `49fab52` (paso anterior, f5-ajustes-b). Sin push. No se tocó el caché (`sw.js`): 6l E numera versión y caché al unir. No se tocó `simulate`, `rank` ni `mins` (la regla de 40 horas sigue en el motor: `recA=hourly()>0&&dh>=40`).

## Palabras del paso 4 (ejemplo «Tarjeta cara», texto visible de la pantalla, 430 px)
| | Antes | Después |
|---|---|---|
| Paso 4, plan sin armar | 178 | 52 |
| Paso 4, «Revisar mi plan» | 178 | 59 |
| Paso 4, «El de siempre» (mismo orden por los dos lados) | 164 | 40 |
| Hoja de un método (antes: Avalancha) → hoja «¿Cuál me conviene?» | 131 | 70 de explicación (79 con título, «Entendido» y el nombre de la deuda en 4 palabras) |
Conteos en `antes.json` y `despues.json` (los cuatro ejemplos, día y noche, 430 y 320).

## Qué cambié

### `app/index.html`
- **Paso 4 de Armá tu plan (`renderWiz`, `st===4`)** — Camino C. Título «Te sugiero empezar por {deuda}» (`wz4_sug_h`), una línea de porqué en plata y comparada (`.lead.wz-why`, tinta, 17 px), botón «Dale, por esa» (`wz4_go`), y un bloque `.doors` con la fila-puerta «Mejor empezar por {otra} ›» (`door('wiz-pick')`, `data-m` del otro orden) y «¿Cuál me conviene? ›» (`door('method-info')`). La sección lleva `class="wz-sug" data-pick data-sug` (lo que está arriba y lo sugerido). Estados:
  - sugerido = elegido (plan sin armar): título «Te sugiero…», «Dale, por esa», la otra en la fila-puerta;
  - elegido ≠ sugerido (6e7 A, «Revisar mi plan paso a paso», o después de tocar la fila-puerta): título «Tu plan empieza por {deuda}» (`wz4_mine_h`), botón «Seguir con {deuda}» (`wz4_keep`), y la sugerida en la fila-puerta con el subtítulo «Es la que te sugiero» (`wz4_door_sug`, 14 px gris);
  - los dos órdenes son el mismo («El de siempre»): «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.» (`wz4_why_same`), sin fila-puerta (no hay otra deuda que ofrecer), sin inventar ahorro;
  - casi igual (menos de una hora de trabajo de diferencia): «Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}.» (`wz4_why_equal`);
  - la más pequeña también sale más barata: `wz4_why_snow_cheaper`;
  - si el primer blanco coincide pero los órdenes divergen después: la fila-puerta dice «Después de {deuda}, mejor seguir por {siguiente} ›» (`wz4_door_then`).
  Con una deuda no sale (6g, ya estaba: `wizLive()>1?4:5`).
- **`wizTarget(m)`** (nueva): la deuda a la que va lo de más con cada orden (`monthSplit(...).target`, y si no, `rank(...)[0]`), la misma meta que Tu plan y el paso 5.
- **`wizWhy(pick,me,R,diff,dh,same)`** (nueva): elige la línea del porqué; nunca dice un ahorro que no existe (si el orden elegido cuesta más, lo dice: `wz4_why_aval_costs`, `wz4_why_snow_costs`). «Menos de una semana de tu trabajo» solo cuando hay salario y la diferencia es menor de 40 horas.
- **Acción `wiz-pick`**: ahora cambia la deuda de arriba (`wiz.pick`, `wiz.picked=true`) y vuelve a pintar el paso con fundido; se confirma con el botón (`wiz-choose`, igual que antes).
- **`wizOption`, `termBtn`, `shMethod` fuera.** Entra **`shWhy()`**: una sola hoja «¿Cuál me conviene?» con el arte de la calculadora, `h3` + `.body` (dos tamaños): «La más cara primero: menos intereses.» + el ejemplo del spec (₡90,000 al 36 %, ₡800,000 al 12 %: ₡360 contra ₡120 por cada ₡1,000) · «La más pequeña primero: la ves en cero antes.» · «Te sugiero la más cara si te ahorra {una semana de trabajo en colones} o más (una semana de trabajo); si no, la más pequeña.» (sin salario: la misma regla en horas, `why_rule_nosal`) · «Con tus deudas, empieza por {deuda}.» (el orden que tenés elegido: en Armá tu plan el de arriba, en Deudas el de Tu plan; solo con más de una deuda viva). Acción `method-info` → `shWhy()`.
- **Deudas (`vDebts`, tarjeta Tu plan)**: el rótulo «Orden de ataque» pasa a «Cuál va primero» (`plan_first_eb`); se quita la línea «¿Qué es cada camino? Bola de nieve · Avalancha» y entra la fila-puerta «¿Por qué este orden? ›» (`door('method-info')`) después de la comparación. Los dos chips («La más pequeña primero» / «La más cara primero») y la acción `method` no cambian.
- **Textos con «camino» en el sentido de método**: `wz_rec_equal` → `cmp_equal` («los dos órdenes dan lo mismo»), `cmp_same` y `cmp_first_same` («los dos órdenes»), `set_demo_hint` («por qué se sugiere cada orden»), `demo_split` («Dos órdenes distintos») y `demo_split_b` («según el orden»). Se quedan los «camino» de recorrido («Cuánto del camino llevás», «% del camino», «acorta el camino», «parte del camino»): el spec conserva «Cuánto del camino llevás».
- **CSS**: fuera `.wz-opt*`, `.wz-radio`, `.wz-badge`, `.term*`, `.methods-line` (ya nada los usa). Entra `.wz-why` (tinta, 17 px, 1.5) y `.wz-sug .doors{margin-top:18px}`. Nada bajo 14 px (el subtítulo de la puerta usa el `small` de 14 px que ya existía).
- `esc()` en todo nombre de deuda que va a HTML (título, botón, filas-puerta, hoja) y en el `apr`.

### Pruebas (a la conducta nueva, sin quitar casos ni asserts)
- `wiztest.py`: `method_screen` ya no busca los dos intereses y los dos plazos (la pantalla ya no los muestra): verifica la diferencia en plata (o «casi igual» si es menor de una hora), la deuda sugerida, «Te sugiero empezar por», la fila-puerta de la otra y que no haya apodos; el avance toca solo «Dale, por esa».
- `v727test.py`: `paso4()` lee `data-sug`/`data-pick`; `cards_recommends_avalanche` acepta los dos modos (plan armado o no); `pick_highlights_card` toca la fila-puerta y verifica el estado nuevo (título, botón, «Es la que te sugiero», scroll arriba); nuevo `pick_swaps_back`; `method_sheet` verifica la hoja única (título, ₡360, «Te sugiero la más cara», sin apodos, ≤70 palabras de explicación, ≤2 tamaños de letra) y guarda `method_sheet_words`; `tie_without_badge` ahora verifica que con el mismo orden no hay fila-puerta y se dice sin inventar ahorro; el teclado prueba con «Tarjeta cara» (con «El de siempre» no hay fila-puerta); `method_sheet_matches_plan` abre `shWhy()`.
- `v729test.py`: `rec_says_pagar` lee las claves nuevas (sugiere, no recomienda); `aval_sheet_calc_*` abre `shWhy()` desde Deudas; `snow_sheet_domino_*` pasa a verificar la misma hoja desde el paso 4 (calculadora, sin apodos): el dominó ya no abre desde ningún lado.
- `v725test.py`, `journey.py`, `campostest.py`: avanzan por el paso 4 con la fila-puerta (si hace falta y existe) y el botón.
- `botonestest.py`: `PERMITIDO` ya no necesita la columna de «Bola de nieve · Avalancha» (queda solo la de idioma/tema).

## Claves I18N (ES y EN, paridad 776 / 776 según `invariantes.py`)
- **Agregadas (25)**: `wz4_sug_h`, `wz4_mine_h`, `wz4_why_aval`, `wz4_why_aval_tiny`, `wz4_why_aval_costs`, `wz4_why_snow`, `wz4_why_snow_costs`, `wz4_why_snow_cheaper`, `wz4_why_equal`, `wz4_why_same`, `wz4_go`, `wz4_keep`, `wz4_door_other`, `wz4_door_sug`, `wz4_door_then`, `why_h`, `why_order_door`, `why_aval`, `why_ex`, `why_snow`, `why_rule`, `why_rule_nosal`, `why_mine`, `plan_first_eb`, `cmp_equal`.
- **Quitadas (30)**: `wz4_b`, `wz4_b_zero`, `wz_snow_t`, `wz_aval_t`, `wz_snow_sub`, `wz_aval_sub`, `wz_snow_name`, `wz_aval_name`, `wz_method_what`, `wz_continue`, `wz_first`, `wz_int`, `wz_rec_aval`, `wz_rec_snow`, `wz_rec_snow_cheaper`, `wz_rec_snow_tiny`, `wz_rec_badge`, `wz_rec_equal` (renombrada a `cmp_equal`), `plan_methods`, `plan_order`, `sheet_mine`, `sheet_rule`, `sheet_snow_b/ex/pro/con`, `sheet_aval_b/ex/pro/con`.
- **Cambiadas**: `cmp_same`, `cmp_first_same`, `set_demo_hint`, `demo_split`, `demo_split_b` (solo «camino(s)» → «orden(es)»). `wz4_h` se queda (la usan los avisos de «todo en cero» y «el plan no termina»).

## Pruebas corridas (CHROME=chromium-1194), leídas valor por valor; salidas `c2-*.txt`
| Prueba | Resultado |
|---|---|
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door`, `no_nicknames` `true`, `recommended snowball`; `result_rows_sum 260000 = result_budget`; `layout_problems []`; `errors_390/360/320 []`. Los únicos `false` son los de antes (banderas de póliza de las deudas y `after.banner`). |
| `v727test.py` | 0 `false`; `cards_recommends_avalanche`, `pick_highlights_card`, `pick_swaps_back`, `method_sheet` (`method_sheet_words 70`), `method_sheet_keeps_pick`, `choose_goes_step5`, `tie_without_badge`, `small_recommends_snowball`, `step4_pick_follows_rec`, `step4_tap_is_kept`, `step4_keyboard_selects`, `method_sheet_matches_plan` `true`; `errors_* []`; assert pasa. |
| `v729test.py` | 0 `false` (88 `true`): `rec_says_pagar`, `aval_sheet_calc_light/dark`, `snow_sheet_domino_light/dark` (hoja única desde el paso 4) `true`; `errors_* []`. |
| `mathcheck.py` | `scenarios 240, mismatches 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0` (no cambió nada del motor). |
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n 776/776 `ok true`, undo ok, confirm cancel abierto, tour ok, `errors []`. |
| `botonestest.py` | Recorre `wiz:0..5` (el paso 4 incluido) a 320/360/390, día y noche: `fuera []` y `cortado []` en todo; la única `columnas` es la permitida de Ajustes (idioma/tema); `*-errores []`; assert pasa. |
| `journey.py` | 0 `false`, `errors []`. |
| `campostest.py` | Todos los asserts pasan (a1–a14), `errores_consola []`. |
| `v725test.py` | 0 `false` (89 `true`), `errors_1..8/eta/jar_dark []`. |
Sin errores de consola en ninguna. `(?<`: 0.

## Capturas (`capturas/`, 2×, 430 y 320 px, día (`light`) y noche (`dark`), ejemplos `cards` («Tarjeta cara»), `base` («El de siempre»), `small`, `split`)
- `paso4-nuevo-*` (plan sin armar: «Te sugiero… / Dale, por esa»), `paso4-revisar-*` (plan armado: «Tu plan empieza por… / Seguir con…», la sugerida en la fila-puerta), `deudas-plan-*` (la tarjeta Tu plan con «Cuál va primero» y «¿Por qué este orden? ›»), `hoja-*` (la hoja «¿Cuál me conviene?»). `capturas-antes/` tiene las mismas pantallas antes del cambio.
- Las miré (`_rev-paso4.png`, `_rev-deudas-hoja.png`, `_rev-2.png`): a 320 de noche el título de dos líneas, el botón y las dos filas-puerta caben sin cortar; el nombre largo («Préstamo de la cooperativa») parte la fila-puerta en dos líneas y la flecha queda centrada; la hoja se lee en dos tamaños; en Deudas la fila-puerta queda bajo la comparación, con su línea de arriba. En las dos primeras colecciones aparece el aviso «Logro nuevo: Tu plan armado» porque el guion de capturas cambia `planDone`; en la última lo escondí (es del guion, no de la pantalla).

## Decisiones donde el spec no llegaba (SUPUESTO)
1. **SUPUESTO** La fila-puerta «Mejor empezar por {otra} ›» no manda al paso 5: cambia la deuda de arriba y se confirma con el botón (un botón, un sí; igual que 6e7 A describe el estado al revisar). Eso hace que el estado «después de tocar» y el de «Revisar mi plan» sean el mismo.
2. **SUPUESTO** Cuando lo de arriba no es lo sugerido, el título es «Tu plan empieza por {deuda}» y el botón «Seguir con {deuda}» (el spec dice «Seguir con {el tuyo}»; la pantalla habla de deudas, no de órdenes, así que «el tuyo» es la deuda por la que empieza tu orden). La fila-puerta lleva el subtítulo «Es la que te sugiero».
3. **SUPUESTO** «Casi igual»: el texto del spec («Da casi igual por cuál empecés. Te sugiero {name}, la más pequeña: la ves en cero antes.») repetía el título; quedó «Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}.» bajo el título «Te sugiero empezar por {name}». Umbral: menos de una hora de trabajo de diferencia (el de siempre); sin salario, menos de ₡1,000.
4. **SUPUESTO** Si el primer blanco coincide pero los órdenes divergen después, la fila-puerta dice «Después de {deuda}, mejor seguir por {siguiente} ›» (no «Mejor empezar por» la misma deuda).
5. **SUPUESTO** La hoja única usa el arte de la calculadora; el dominó ya no abre desde ningún lado (el spec no dice cuál de los dos; la calculadora calza con «₡360 contra ₡120»). La decisión dominó/bolinchas/piedras sigue pendiente de Wilmer.
6. **SUPUESTO** Las 70 palabras se cuentan sobre la explicación (sin el título «¿Cuál me conviene?» ni «Entendido»), «%» no cuenta y el nombre de la deuda cuenta como una. Con todo incluido son 74 + las palabras del nombre. Para quitar más habría que recortar el ejemplo (es texto de Wilmer) o la línea «Con tus deudas, empieza por {deuda}» (6 palabras), que es la que la prueba `method_sheet_matches_plan` verifica.
7. **SUPUESTO** La regla en plata: «{una semana de trabajo} = 40 × salario por hora» con `money()`; sin salario se dice en horas (`why_rule_nosal`).
8. **SUPUESTO** En Deudas el rótulo de los chips es «Cuál va primero» (de la maqueta D3-A) y la fila-puerta va después del texto de comparación. El texto de comparación todavía dice horas («58 horas»): eso es D2-A (carril 1).
9. **SUPUESTO** `wz4_eb` sigue diciendo «Paso 4 de 4 · Cómo pagar» (el spec no pide cambiarlo).
10. **SUPUESTO** El ejemplo de la hoja está en colones aunque la moneda sea otra (igual que el ejemplo viejo): es el texto del spec.

## Qué quedó sin hacer
- Nada del paso. Caché y versión al unir (6l E). Las horas del texto de comparación en Deudas y de `cmp_aval_saves` son de D2-A (carril 1).

## Commits (rama `proto/carril-2`)
- `95aaa4c` Camino C (spec 6l, F4): el paso 4 sugiere una deuda, dice por qué en plata y pide un sí; la otra queda en una fila-puerta
- `22536ed` Sin apodos (spec 6l, D3-A): una sola hoja «¿Cuál me conviene?» y «¿Por qué este orden? ›» en Deudas; se van «bola de nieve», «avalancha», «camino» y «Orden de ataque»

Skills: ninguno de los disponibles aplicaba (cambio de pantalla y textos en la app, pruebas Playwright y capturas; sin página publicada, informe para terceros, gráfico ni documento). No usé `code-review` ni `simplify`: la unión (6l E) los corre sobre todo el prototipo.

---

## Ronda 1 (arreglo del bloqueante B1 del adversario)

### B1 · Mismo primer blanco con órdenes que divergen después: el porqué decía algo falso en plata
**Reproducido** (`ronda1/repro.py`, capturas `ronda1/*-antes.png`): Tarjeta chica ₡200,000 al 40 %, Préstamo mediano ₡900,000 al 30 %, Préstamo grande ₡600,000 al 12 %, pago ₡150,000, salario 1,200,000. Antes: «Empezar por la más cara te ahorraría ₡53,990» (la más cara es la misma Tarjeta chica) y, tocando la fila-puerta, «Te ahorra ₡53,990 de intereses frente a empezar por la más pequeña» (ella misma), con «Es la que te sugiero» bajo «Después de Tarjeta chica, mejor seguir por Préstamo grande ›».

**Arreglo** (`app/index.html`):
- `wizWhy(pick,me,R,diff,dh,same,nx)`: parámetro nuevo `nx` (la deuda por la que sigue el orden elegido después de la primera). Si viene, el porqué habla de la segunda deuda y no de «empezar por»: con el orden caro «Después, seguir por {next} te ahorra {amount} de intereses frente a seguir por la más pequeña» (o «seguir por la más pequeña te ahorraría…» si cuesta más); con el pequeño «Después, seguir por la más cara te ahorraría {amount}…» (con «menos de una semana de tu trabajo» si hay salario y son menos de 40 horas) o «seguir por {next} te ahorra {amount} frente a seguir por la más cara» si el pequeño es más barato; «casi igual» → «Después da casi igual por cuál sigás». `esc()` en `{next}`.
- Paso 4 en `render()`: `after(m)` (primera deuda del orden `m` que no es `me`) y `sameFirst=!same&&ot===me`; se pasa `after(pick)` a `wizWhy` solo en ese caso; el subtítulo de la fila-puerta «Después de…» es `wz4_door_sug_then` («Es el orden que te sugiero») en vez de «Es la que te sugiero».
- Nada del motor cambió (`simulate`, `rank`, `mins`): `mathcheck` igual.

**Demostración**: `ronda1/despues.json` y capturas `ronda1/mismo-primero-{nuevo,revisar}[-swap]-{430,320}-{light,dark}-es.png` (+ `430-light-en`). Plan sin armar: «Te sugiero empezar por Tarjeta chica · Es la más pequeña y también la que cobra más intereses. Después, seguir por la más cara te ahorraría ₡53,990 de intereses, menos de una semana de tu trabajo.» · «Dale, por esa» · «Después de Tarjeta chica, mejor seguir por Préstamo mediano ›». Tocando la fila-puerta: «Tu plan empieza por Tarjeta chica · …Después, seguir por Préstamo mediano te ahorra ₡53,990 de intereses frente a seguir por la más pequeña.» · «Seguir con Tarjeta chica» · «Después de Tarjeta chica, mejor seguir por Préstamo grande › / Es el orden que te sugiero». ₡53,990 = `Sn.interest − A.interest` del motor. Las miré a 430 y 320, día y noche: nada se sale (`scrollWidth` = ancho), el subtítulo cabe bajo la fila, sin errores de consola. En las capturas escondí el aviso «Logro nuevo» (M5: es del guion, no de la pantalla).

### Claves I18N (ES y EN; paridad 783/783 según `invariantes.py`)
Agregadas (7): `wz4_why_then_aval`, `wz4_why_then_aval_costs`, `wz4_why_then_tiny`, `wz4_why_then_snow`, `wz4_why_then_snow_costs`, `wz4_why_then_snow_cheaper`, `wz4_door_sug_then`. Ninguna quitada ni renombrada.

### Pruebas
- `pruebas/v727test.py`: casos nuevos `same_first_why_is_true` y `same_first_swap_why_is_true` (los datos de B1; verifican el texto exacto con el monto del motor, que no diga «empezar por», la fila «Después de…» y su subtítulo). Con la versión anterior (`git stash`) los dos dan `false` y el assert falla; con el arreglo, `true`.

| Prueba | Leído (`ronda1/r1-*.txt`) |
|---|---|
| `v727test.py` | 0 `false`; `same_first_*` `true`; todos los `errors_* []`; assert pasa. |
| `wiztest.py` | `method_screen`: `says_sugiero`, `other_door` `true`, `recommended snowball`; `layout_problems []`; `errors_390/360/320 []`. Únicos `false`: las banderas de póliza de las deudas del ejemplo y `after.banner` (de antes, no de este paso). |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`. |
| `mathcheck.py` | `scenarios 240, mismatches 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0`. |
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n 783/783 `ok true`, undo ok, `errors []`. |
| `botonestest.py` | wiz:0..5 (paso 4 incluido) a 320/360/390, día y noche: ningún `fuera` ni `cortado`; la única `columnas` es la permitida de Ajustes; `*-errores []`; assert pasa. El paso 4 del caso B1 a 320 (día y noche) lo mide `repro.py`: `scrollWidth` 320. |

### Menores (sin cambio, anotados)
- M1 (70 palabras de la hoja): no es de una línea; decide Wilmer cómo se cuenta (SUPUESTO 6 del informe). Sin cambios.
- M2 («casi igual» sin el literal del spec): SUPUESTO 3; que Wilmer lo vea. Sin cambios.
- M3 (horas en `cmp_aval_saves` de Deudas): D2-A, carril 1; a la unión.
- M4 (tocar la fila-puerta vuelve a pintar y sube arriba): cambiarlo toca cómo `render()` pinta el paso con fundido; no es de una línea y hoy la fila queda visible a 320×568. Anotado para la unión.
- M5 (aviso «Logro nuevo» en capturas): es del guion; en `ronda1/` las capturas lo esconden.

### SUPUESTO (ronda 1)
11. **SUPUESTO** La primera frase de los seis porqués nuevos repite la del empate («Es la más pequeña y también la que cobra más intereses») y el ahorro se atribuye a la segunda deuda («Después, seguir por…»), nombrando la deuda cuando el orden elegido es el que ahorra y diciendo «la más cara» / «la más pequeña» cuando el que ahorra es el otro. Sin tasa en la frase (la pantalla ya dice que es la que más cobra).

### Commits (rama `proto/carril-2`)
- `f4503cd` Paso 4 (spec 6l, F4): si los dos órdenes empiezan por la misma deuda, el porqué habla de la segunda y no inventa un ahorro

Skills: ninguno aplicaba (arreglo de texto y lógica en la app, prueba Playwright, capturas); `code-review` lo corre la unión (6l E).

## Ronda 2 (arreglo del bloqueante B2 del adversario, verificación 2)

### B2 · El arreglo de B1 miraba solo la segunda posición
**Reproducido** en `f4503cd` (`r2/antes/repro_antes.py`, mismos datos del adversario; salida en la terminal, capturas del adversario `adv-c2-*`, `adv-c3-*`, `adv-c4-*`):
- C2 (cuatro deudas, los dos órdenes coinciden en los blancos 1 y 2 y se separan en el 3): «Después, seguir por la más cara te ahorraría ₡17,751» y fila «Después de Tarjeta chica, mejor seguir por Tarjeta grande ›» (lo que el plan ya hace); tocándola, «seguir por Tarjeta grande te ahorra ₡17,751 frente a seguir por la más pequeña» (ella misma).
- C3 (préstamo en última cuota) y C4 (mínimo grande): fila «Después de X, mejor seguir por Y ›» con Y la única que queda, y «Es la más pequeña» de una deuda que en Deudas se ve más grande.

**Arreglo** (`app/index.html`, commit `44b06fb`):
- Paso 4 en `render()`: `seq(m)` = el orden en que cada camino deja las deudas en cero (`payoff` de `simulate`, empates del mismo mes por la lista, para que un empate no cuente como diferencia). `same` = las dos secuencias iguales (antes: `rank` igual). Si los dos caminos empiezan por la misma deuda (`ot===me`), `k` = primera posición donde las secuencias difieren; `prev=sP[k-1]` (la última que pagan igual), `sP[k]` la que sigue en el elegido y `sO[k]` en el otro. Si no hay dónde se separen (`k<=0`: dos deudas, o solo empates), cuenta como `same`: sin fila-puerta, sin ahorro, «Dale, por esa». `plain` = `me` es a la vista la más pequeña **y** la más cara (`rank` de los dos por saldo y tasa).
- `wizWhy(pick,me,R,diff,dh,same,nx,prev,plain)`: la primera frase es `wz4_why_first` («Es la más pequeña y también la que cobra más intereses.») o `wz4_why_first_month` («Con las cuotas de este mes, queda de primera tanto por la más pequeña como por la más cara.»); la segunda, `wz4_why_either` (mismo orden) o una `wz4_why_then_*` con `{prev}` («Después de Tarjeta grande, seguir por la más cara te ahorraría…»). Son dos frases enteras del diccionario unidas con un espacio (ES y EN en el mismo orden), no pedazos. `esc()` en `{prev}` y `{next}`.
- La fila-puerta «Después de…» usa `prev` y `sO[k]` (antes `me` y «la primera que no es me»).
- Nada del motor cambió (`simulate`, `rank`, `mins`): `mathcheck` igual.

**Demostración** (`r2/repro.py` → `r2/repro.json`; capturas `r2/r2-{b1,c2,c3,c4}-{430,320}-{light,dark}-es[-swap].png` y `r2-*-430-light-en*.png`, aviso de logro escondido; sin errores de consola en las cinco corridas):
- C2: «Te sugiero empezar por Tarjeta chica · Es la más pequeña y también la que cobra más intereses. Después de Tarjeta grande, seguir por la más cara te ahorraría ₡17,751 de intereses, menos de una semana de tu trabajo.» · «Dale, por esa» · «Después de Tarjeta grande, mejor seguir por Préstamo personal ›». Tocando la fila: «Tu plan empieza por Tarjeta chica · …Después de Tarjeta grande, seguir por Préstamo personal te ahorra ₡17,751 de intereses frente a seguir por la más pequeña.» · «Seguir con Tarjeta chica» · «Después de Tarjeta grande, mejor seguir por Préstamo carro › / Es el orden que te sugiero». ₡17,751 = `Sn.interest − A.interest`; la tercera deuda es donde se separan (`payoff`: pequeña carro antes que personal; cara al revés).
- C3: «Te sugiero empezar por Préstamo (última cuota) · Con las cuotas de este mes, queda de primera tanto por la más pequeña como por la más cara. Se empieza por ella de cualquier forma.» · «Dale, por esa» · sin fila-puerta (solo «¿Cuál me conviene?»). C4 igual con Tarjeta B. Esto cierra también M6.
- B1 sigue bien, ahora con «Después de Tarjeta chica, …» (prev = la primera). C5 (tres deudas, la cara en última cuota) y C6 (misma primera, 243 horas) siguen coherentes; C7 nuevo (la cara se va entera con su cuota y la tarjeta queda sola de blanco en los dos órdenes): «Con las cuotas de este mes…», sin fila-puerta.
- Miré `r2-c2-430-light-es-swap.png` y `r2-c3-320-dark-es.png`: título, porqué, botón y filas caben, nada cortado.

### Claves I18N (ES y EN; paridad 785/785 según `invariantes.py`)
Agregadas (3): `wz4_why_first`, `wz4_why_first_month`, `wz4_why_either`. Quitada (1): `wz4_why_same` (la reemplazan `wz4_why_first` + `wz4_why_either`). Cambiadas (6): `wz4_why_then_aval`, `wz4_why_then_aval_costs`, `wz4_why_then_tiny`, `wz4_why_then_snow`, `wz4_why_then_snow_costs`, `wz4_why_then_snow_cheaper` pierden la primera frase y llevan `{prev}` («Después de {prev}, …» / «After {prev}, …»). Ninguna renombrada.

### Pruebas (`r2/t-*.txt`, leídas valor por valor)
- `pruebas/v727test.py`: `same_first_why_is_true` y `same_first_swap_why_is_true` esperan ahora «Después de Tarjeta chica, …» (misma verificación, texto nuevo); casos nuevos `two_same_then_split_why_is_true`, `two_same_then_split_swap_why_is_true` (C2, texto exacto con el monto del motor, fila «Después de Tarjeta grande…»), `last_cuota_no_door_no_saving` (C3: sin fila-puerta, sin ₡ en el porqué, frase de «con las cuotas de este mes») y `big_min_no_door_no_saving` (C4). Con `f4503cd` los cuatro dan `false` (la salida de `repro_antes.py` lo muestra); con el arreglo, `true`.

| Prueba | Leído |
|---|---|
| `v727test.py` | 83 `true`, 0 `false`; los seis casos de B1/B2 `true`; `method_sheet_words 70`; `errors_* []`; assert pasa, exit 0. |
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0`. |
| `invariantes.py` | i1–i6, i8 `true`, `i6_leaks []`, i18n **785/785** `ok true`, undo ok, confirm cancel `open true`, tour ok, `errors []`. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames` `true`, `recommended snowball`; `result_rows_sum 260000 == result_budget 260000`; `layout_problems []`; `errors_390/360/320 []`. Único `false`: `after.banner` (de antes). |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`; exit 0. |
| `botonestest.py` | 320/360/390 × día/noche (paso 4 incluido): `fuera []`, `cortado []`, solo la columna permitida de Ajustes; `*-errores []`; exit 0. |

### Menores
- M6: resuelto con B2 (con dos deudas no hay fila-puerta ni «da casi igual por cuál sigás»).
- M7 (`eyebrow` 12 px, CSS de toda la app): sin cambio; requiere aprobación de Wilmer.
- M1–M5: sin cambio (ver ronda 1).

### SUPUESTO (ronda 2)
12. **SUPUESTO** «El mismo orden» se mide por cómo lo ejecuta el motor (orden en que cada camino deja las deudas en cero), no por `rank` con los saldos de hoy: una cuota final o un mínimo grande cambian el blanco del mes y `rank` solo no lo ve. Empates del mismo mes se desempatan por la lista (no por método) para que no cuenten como diferencia.
13. **SUPUESTO** Cuando la deuda sugerida no es a la vista la más pequeña y la más cara (C3, C4, C7), la primera frase es «Con las cuotas de este mes, queda de primera tanto por la más pequeña como por la más cara.» (verdadera por construcción: es el blanco de los dos caminos después de los mínimos del mes). El adversario lo dejó como decisión de Wilmer; lo construí porque la frase anterior contradecía la pantalla de Deudas. Texto para que Wilmer apruebe.
14. **SUPUESTO** El porqué de «mismo primer blanco» son dos frases enteras del diccionario unidas con un espacio (regla 7: no son pedazos, cada una es una oración completa en ES y EN). Si Wilmer prefiere claves de una sola frase, son 2 × 7 claves más.
15. **SUPUESTO** En el porqué y la fila-puerta, «Después de {prev}» nombra la última deuda que los dos caminos pagan igual (en C2, Tarjeta grande), no la sugerida: decir «Después de Tarjeta chica» cuando la diferencia está en la tercera era lo que B2 señalaba.

### Qué quedó sin hacer
- Nada del bloqueante. M1–M5 y M7 siguen esperando decisión de Wilmer o la unión.

### Commits (rama `proto/carril-2`)
- `44b06fb` Paso 4 (spec 6l, F4): «el mismo orden» se mide como lo ejecuta el motor y el porqué habla de donde los órdenes se separan

Skills: ninguno aplicaba (arreglo de lógica y texto en la app, prueba Playwright, capturas, informe en Markdown para el orquestador); `code-review` lo corre la unión (6l E).

## Ronda 3 (arreglo del bloqueante B3 del adversario, verificación 3)

Encima de `d7be5a5` (el paso «cuotas» ya estaba en la rama; no se tocó nada de cuotas). Sin push, sin caché.

### B3 · «El mismo orden» por orden de caída escondía ahorros reales
**Reproducido** con los datos del adversario (`r3/b3.py`; con el código anterior la prueba nueva falla, salida en `r3/antes/t-v727-antes.txt`): dos deudas (carro ₡900,000 al 12 %, tarjeta ₡1,500,000 al 30 %, pago ₡67,424) decían «Se empieza por ella de cualquier forma» y escondían ₡387,918 (56 horas); con el empate del mes 1 (cinco deudas) escondían ₡194,914.

**Arreglo**
- `simulate` (`app/index.html`): opción nueva `opts.seq` (un arreglo que el llamador pasa): recibe cada deuda la primera vez que le llega plata de más, en el orden en que el camino ataca. No cambia ningún número (mathcheck lo verifica). Commit aparte con mathcheck (regla 10).
- Paso 4 en `renderWiz`: las secuencias de ataque reemplazan al orden de caída (`payoff`). Reglas:
  1. Si los dos caminos empiezan por deudas distintas (`ot!==me`), Camino C de siempre (fila «Mejor empezar por…»). Así vuelve el caso de dos deudas.
  2. Si empiezan por la misma, `k` = primera posición donde atacan distinto; con lo que la tarjeta recibe después de la primera dentro del mismo mes, el empate del mes 1 ya no da `k=0` (vuelve «Después de Cuota del cel, mejor seguir por Tarjeta 2»).
  3. «El mismo orden» (sin fila-puerta, «de cualquier forma») solo si además la diferencia es menor de una hora de trabajo (sin salario, de ₡1,000).
  4. Red de seguridad (`loose`): misma primera, diferencia de una hora o más, y no hay una deuda clara donde se separen → porqué «Después de {deuda}, seguir por la más cara / la más pequeña te ahorra…» y fila-puerta «Después de {deuda}, mejor seguir por la más cara / la más pequeña». En 17,976 pantallas al azar no salió ninguna vez; está para no esconder nunca un ahorro.
- `wizWhy(...,loose)`: parámetro nuevo para la red de seguridad.

**Demostración** (`r3/b3.py`, salida en la terminal; capturas `r3/r3-b3-dos-deudas-{nuevo,revisar}-{430,320}-{light,dark}.png`, `r3/r3-b3-dos-deudas-deudas-430-light.png`, `r3/r3-b4-empate-mes1-430-light.png`; sin errores de consola):
- Dos deudas, plan sin armar: «Te sugiero empezar por Tarjeta · Es la que cobra más intereses (30 % al año). Te ahorra ₡387,918 de intereses frente a empezar por la más pequeña.» · «Dale, por esa» · «Mejor empezar por Préstamo del carro ›». Revisando con la más pequeña: «Tu plan empieza por Préstamo del carro · …Empezar por la más cara te ahorraría ₡387,918 de intereses.» · «Seguir con Préstamo del carro» · «Mejor empezar por Tarjeta › / Es la que te sugiero». Deudas dice el mismo monto.
- Empate del mes 1: «Te sugiero empezar por Cuota del cel · Es la más pequeña y también la que cobra más intereses. Después de Cuota del cel, seguir por la más cara te ahorraría ₡194,914 de intereses, menos de una semana de tu trabajo.» + «Después de Cuota del cel, mejor seguir por Tarjeta 2 ›».
- Barrido amplio (`r3/barrido.py` → `r3/barrido.json`): 6,000 escenarios × (sin armar, revisar en pequeña, revisar en cara) = 17,976 pantallas: 0 malas; ninguna pantalla sin fila-puerta con diferencia de una hora o más (la mayor escondida: 0.05 horas); siempre «Mejor empezar por» cuando los blancos difieren; el monto dicho es siempre el del motor; nunca «mejor seguir por» la misma deuda; si lo de arriba no es lo sugerido, la fila-puerta lleva «te sugiero». Tipos: 11,325 Camino C normal, 2,871 «Después de…», 3,780 mismo orden, 0 red de seguridad. M8 (ranks iguales hoy que se separan después) y M9 quedan cubiertos por las reglas 2–3.
- Capturas generales otra vez (`r3/capturas/`, cards/base/small/split, 430 y 320, día y noche): textos iguales a la ronda 2 en los cuatro ejemplos. Miré `r3-b3-dos-deudas-revisar-320-dark.png` y `r3-b4-empate-mes1-430-light.png`: nada cortado.

### Claves I18N (ES y EN; paridad 813/813 según `invariantes.py`, contando lo que agregó el paso de cuotas)
Agregadas (4): `wz4_why_then_aval_gen`, `wz4_why_then_snow_cheaper_gen`, `wz4_door_then_aval`, `wz4_door_then_snow`. Ninguna quitada ni renombrada. (`wz4_why_first_month` y `wz4_why_either` siguen; ahora solo salen con diferencia menor de una hora.)

### Pruebas (salidas en `r3/t-*.txt`, leídas valor por valor; CHROME=chromium-1194)
- `mathcheck.py`: nuevo control `seq_mismatches` (la secuencia del motor contra la reimplementación en Python, 328 escenarios × 2 caminos) y `seq_changes_numbers` (pedir la secuencia no cambia meses, intereses ni `payoff`); el assert los incluye.
- `v727test.py`: casos nuevos `b3_two_debts_says_saving`, `b3_tie_month1_says_saving` (texto con el monto del motor) y `b3_sweep_ok` (400 escenarios con semilla fija, mismos invariantes que el barrido). Con el código anterior: los tres `false` (`nbad 97`) y el assert falla; con el arreglo, `true`. Ningún caso ni assert quitado.

| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0`; exit 0. |
| `v727test.py` | 86 `true`, 0 `false`; B1/B2 (`same_first_*`, `two_same_then_split_*`, `last_cuota_*`, `big_min_*`) siguen `true`; `b3_*` `true`; `b3_sweep` n 400, doors 316, same 84, nbad 0; `method_sheet_words 70`; todos los `errors_* []`; exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames true`, `recommended snowball`; `result_rows_sum 260000 == result_budget 260000`; `layout_problems []`; `errors_390/360/320 []`. Los `false` son datos (bandera «no sé la tasa» de las deudas) y `after.banner` (de antes). Exit 0. |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`; exit 0. |
| `invariantes.py` | i1–i6, i8 `true`, `i6_leaks []`, i18n 813/813 `ok true`; undo ok; confirm cancel `open true`; tour ok; `errors []`; exit 0. |
| `botonestest.py` | 320/360/390 × día/noche (Armá tu plan, paso 4 incluido): sin `fuera` ni `cortado`; la única `columnas` es la permitida de Ajustes (idioma/tema); `*-errores []`; exit 0. |
| `cuotastest.py` (extra, el paso de cuotas toca el paso 4) | Salida idéntica antes y después del arreglo; asserts pasan; exit 0. |

### SUPUESTO (ronda 3)
16. **SUPUESTO** «Atacar» = recibir plata de más por primera vez (no ser `order[0]`): así un mes en que la primera queda en cero y el resto pasa a otra cuenta como separación.
17. **SUPUESTO** El umbral de «mismo orden» es el mismo de «casi igual» (menos de una hora de trabajo; sin salario, menos de ₡1,000).
18. **SUPUESTO** Textos de la red de seguridad («…seguir por la más cara / la más pequeña…»): no salieron en ningún escenario probado; si Wilmer prefiere, se puede cambiar por la fila de Camino C sin nombre.

### Qué quedó sin hacer
- Nada del bloqueante. M1–M5, M7 y M10 siguen esperando decisión de Wilmer o la unión.

### Commits de la ronda 3 (rama `proto/carril-2`)
- `4c7f21a` Motor (spec 6l, F4): simulate puede contar en qué orden ataca cada camino (opts.seq) sin cambiar ningún número; mathcheck lo compara con la reimplementación
- `de12e41` Paso 4 (spec 6l, F4): «el mismo orden» solo cuando los dos caminos atacan igual y la diferencia es menor de una hora; nunca se esconde un ahorro

### Todos los commits del paso
`95aaa4c`, `22536ed`, `f4503cd`, `44b06fb`, `4c7f21a`, `de12e41` (mensajes arriba).

Skills: ninguno aplicaba (arreglo de lógica en la app, pruebas Playwright, capturas, informe en Markdown para el orquestador); `code-review` lo corre la unión (6l E).

## Ronda 1 de la verificación 4 (B4, B5 y B6 del adversario; carpeta `r4/`)

Encima de `de12e41`. Sin push y sin tocar el caché. Los tres bloqueantes se reprodujeron primero con los botones de verdad (`r4/repro.py` → `r4/antes/repro.json`, capturas `r4/antes/r4-*.png`). Los tres son ciertos y se arreglaron. Ninguno se discute.

### B6 · «Con las cuotas de este mes» se decía de dos tarjetas
- **Reproducido:** Tarjeta A ₡100,000 al 20 % (mín. ₡5,000), Tarjeta B ₡105,000 al 30 % (mín. ₡20,000), pago ₡60,000. El paso 4 decía «Con las cuotas de este mes, queda de primera…».
- **Arreglo** (`d5db04e`): `wz4_why_first_month` en ES pasa a «Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara.». El EN ya decía «payments». También cambié el comentario de `wizWhy`.
- **Prueba:** en `v727test`, `last_cuota_no_door_no_saving` espera la palabra nueva y `big_min_no_door_no_saving` compara con ella. No se quitó nada.
- **Demostración:** `r4/despues/repro.json` (`b6_c4`) y `r4/despues/r4-b6-dos-tarjetas-*.png`. Miré `430-light-es`.

### B5 · Con compras a cuotas, el paso 4 decía «Es la más pequeña» y Deudas «la más pequeña de las que cobran intereses»
- **Reproducido:** Tarjeta ₡500,000 al 36 %, Préstamo ₡300,000 al 18 %, Zapatos ₡30,000 y Tele ₡120,000 a cuotas, pago ₡100,000. Decía «Te sugiero empezar por Préstamo · Es la más pequeña: la ves en cero en 7 meses…».
- **Arreglo** (`25db7f1`): `wizWhy(…, cuo)` usa una variante `_cuo` cuando hay una compra a cuotas con saldo. La condición es la misma de Tu plan en Deudas (`cuoN>0`). Hay cinco claves nuevas:
  - `wz4_why_snow_cuo`, `wz4_why_snow_costs_cuo`, `wz4_why_snow_cheaper_cuo` y `wz4_why_equal_cuo` dicen «Es la más pequeña de las que cobran intereses…».
  - `wz4_why_first_cuo` dice «De las que cobran intereses, es la más pequeña y también la que cobra más.».
- **Prueba:** `v727test` tiene tres casos nuevos.
  - `cuotas_mix_smallest_with_interest`: el caso del adversario, con el texto exacto y el monto del motor.
  - `cuotas_mix_matches_deudas`: después de «Empezar mi plan», Deudas dice lo mismo.
  - `cuotas_plain_first_with_interest`: la primera es la más pequeña y la más cara de las que cobran intereses.
  - Con el código anterior el primero y el tercero dan `false` y el assert falla (`r4/b5-antes-v727test.txt`).
- **Demostración:** «Te sugiero empezar por Préstamo · Es la más pequeña de las que cobran intereses: la ves en cero en 7 meses. Empezar por la más cara te ahorraría ₡19,781…». Deudas dice «Primero Préstamo, la más pequeña de las que cobran intereses…». Capturas en `r4/despues/r4-b5-cuotas-*.png`; miré `320-dark-es`.

### B4 · «Después de {deuda}» cuando los órdenes se separan antes de que esa deuda quede en cero
- **Reproducido** (`r4/antes/repro.json`): Préstamo del carro ₡450,000 al 8 % con cuota ₡27,739 y Tarjeta ₡300,000 al 36.48 % con mín. ₡9,266, pago ₡45,411.
  - Decía «…Después de Tarjeta, seguir por la más cara te ahorraría ₡7,816…».
  - La fila decía «Después de Tarjeta, mejor seguir por la más cara ›».
  - Lo que hace el motor (`b4_engine_story`): en el mes 9 el orden por la más pequeña manda lo de más al préstamo y el de la más cara sigue con la Tarjeta. La Tarjeta queda en cero en el mes 20 con los dos órdenes.
- **Causa:** `opts.seq` solo decía en qué orden se ataca cada deuda la primera vez, no en qué mes ni con qué saldo. La red de seguridad (`loose`) suponía que la separación pasaba después de la primera.
- **Arreglo** (`2229c25`, con el motor y `mathcheck` en el mismo commit, regla 10):
  - **Motor (`simulate`):** `opts.hits` recibe, mes a mes, la lista de deudas a las que les llega plata de más, en orden. Reemplaza a `opts.seq`, que solo usaba el paso 4. No cambia ningún número.
  - **`mathcheck.py`:** la reimplementación lleva la misma lista (`hits`). Hay dos controles nuevos, `hits_mismatches` (0) y `hits_months` (6473 meses comparados). `seq_mismatches` sigue y ahora se saca de `hits` en los dos lados. `seq_changes_numbers` sigue.
  - **Paso 4 (`renderWiz`, `st===4`):** si los dos órdenes empiezan por la misma deuda, `d` es el primer mes en que lo de más va distinto. Hasta ese mes los dos hacen exactamente lo mismo. Hay «Después de X» solo si X ya está en cero cuando se separan:
    - o la terminan los dos ese mes antes de separarse (prefijo común `c>0`);
    - o era la última que pagaban juntos y quedó en cero antes de repartir lo de más de ese mes: en un mes anterior, o ese mes con su propio pago. El saldo se mira con los dos órdenes.
    - Si se separan con X viva, es el estado `gen`: otra quedó más pequeña y el orden por la más pequeña se pasa a ella.
  - **«Mismo orden»:** sin fila-puerta y sin ahorro, solo si no hay un «después» cierto y la diferencia es menor de una hora (regla de la ronda 3, igual).
  - **`wizWhy(…, gen, cuo)`:** reemplaza `loose`. Los textos `gen` no usan «después»:
    - órdenes por la más pequeña: «Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría {amount} de intereses[, menos de una semana de tu trabajo].»;
    - órdenes por la más cara: «Con los meses otra queda más pequeña, pero seguir siempre por la más cara te ahorra {amount} de intereses frente a pasarte a la más pequeña.»;
    - más las variantes `_costs` y `_cheaper`;
    - filas: «Mejor seguir siempre por la más cara ›» y «Mejor pasarme a la que quede más pequeña ›», con «Es el orden que te sugiero» cuando corresponde.
  - Fuera de la red vieja: `wz4_why_then_aval_gen`, `wz4_why_then_snow_cheaper_gen`, `wz4_door_then_aval`, `wz4_door_then_snow`.
- **Revisión de código** (`30ab004`): `code-review` en nivel bajo pidió mirar el saldo con los dos órdenes y no solo con uno. Es equivalente, porque hasta el mes en que se separan los dos órdenes pagan igual, pero ahora el código lo dice explícito. El barrido da exactamente los mismos conteos antes y después.
- **Pruebas (`v727test`):**
  - `b4_loan_card_engine`: la historia del motor. En el mes 9 el orden por la más pequeña va a [Préstamo del carro] y el de la más cara a [Tarjeta]. La Tarjeta queda en cero en el mes 20 con los dos.
  - `b4_loan_card_no_false_after` y `b4_loan_card_swap_no_false_after`: texto exacto, sin «Después de», con ₡7,816.
  - `b3_sweep` agrega la condición del adversario: si dice «Después de X», X está en cero con los dos en o antes del primer mes en que el primero de cada orden es distinto. Se ve registrando `rank` mes a mes, aparte de `opts.hits`.
  - `b4_sweep`: barrido nuevo con semilla fija. Usa préstamo de cuota grande (2,5–8,5 %) con una o dos tarjetas, y otra tanda con compras a cuotas. Corre en tres modos (sin armar, revisando por la más pequeña, revisando por la más cara). Verifica:
    - el «después» es cierto;
    - «otra queda más pequeña» solo si la de antes sigue viva cuando el orden por la más pequeña se pasa a otra;
    - el monto es el del motor;
    - nunca «Es la más pequeña» a secas con compras a cuotas;
    - nunca «cuotas de este mes»;
    - nunca la fila vieja.
  - Con el código anterior fallan cinco: `b3_sweep_ok` (1 «después» falso), `b4_loan_card_*` y `b4_sweep_ok` (57 + 18 malas). Salida en `r4/b4-antes-v727test.txt`. No se quitó ningún caso ni assert.
- **Demostración:**
  - Plan sin armar: «Te sugiero empezar por Tarjeta · Es la más pequeña y también la que cobra más intereses. Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría ₡7,816 de intereses, menos de una semana de tu trabajo.» · «Dale, por esa» · «Mejor seguir siempre por la más cara ›».
  - Tocando la fila: «Tu plan empieza por Tarjeta · …Con los meses otra queda más pequeña, pero seguir siempre por la más cara te ahorra ₡7,816 de intereses frente a pasarte a la más pequeña.» · «Seguir con Tarjeta» · «Mejor pasarme a la que quede más pequeña › / Es el orden que te sugiero».
  - En EN dice lo mismo.
  - Deudas sigue diciendo ₡7,816.
  - Capturas en `r4/despues/r4-b4-{nuevo,swap}-{430,320}-{light,dark}-es.png` y `-430-light-en`. Miré `nuevo-320-dark-es` y `swap-430-light-es`.
- **Barridos** (`r4/sweep.js` + `sweep.py` → `r4/despues/sweep.json`): 30,879 pantallas, 0 malas.
  - Préstamo + tarjetas (dos semillas): 17,997 pantallas, 1,410 «después», 471 `gen`.
  - Solo tarjetas (el generador de `b3_sweep`): 5,982.
  - Con compras a cuotas: 4,500.
  - Inglés: 2,400.
  - La mayor diferencia escondida sin fila-puerta es de 0.49 horas.
- **El `sweep3.js` del adversario sobre el código nuevo** (`r4/despues/sweep3-adversario.json`): `loose 0`, `loose_false_after 0`, `named 192`, sin `named_false_after`. Antes daba 95, 84 y 46.
- **Caso B1 que encontré mientras arreglaba:** Tarjeta chica queda en cero en el mes 3 con su propio mínimo, sin plata de más, y ese mismo mes los órdenes se separan. El «después» es cierto: la primera versión del arreglo lo mandaba a `gen` y la prueba `same_first_*` lo atrapó. Por eso «antes de repartir lo de más de ese mes» cuenta el pago propio de la deuda.

### Botones y márgenes de los estados nuevos
- `r4/botones4.py` corre el `MEASURE` de `botonestest` sobre los casos B4 (nuevo y tocando la fila), B5 (nuevo y tocando) y B6. Lo hice a 320, 360 y 390, de día y de noche, y a 320 de noche en inglés. Son 35 pantallas: `malos []`, sin errores de consola.
- `repro.py` mide `scrollWidth` = ancho, nada fuera y nada bajo 14 px.

### Palabras del paso 4 (texto visible, 430, ES)
| Pantalla | Antes | Ahora |
|---|---|---|
| B4, plan sin armar | 62 | 70 |
| B4, tocando la fila | 67 | 72 |
| B5 | 54 | 59 |
| B6 | 48 | 48 |
| «Tarjeta cara», sin armar | 52 | 52 |
| «Tarjeta cara», revisando | 59 | 59 |
| «El de siempre» | 40 | 40 |
| Hoja | 70 (prueba) | 70 (prueba) |

Decir la verdad en B4 cuesta 8 palabras.

Capturas generales otra vez: `r4/capturas/`, con «Tarjeta cara», «El de siempre», «small» y «split», a 430 y 320, de día y de noche. Los textos de las cuatro son idénticos a los de la ronda 3 (comparado clave por clave con `r3/capturas.out`). Miré `paso4-revisar-320-dark-cards`.

### Claves I18N (ES y EN; paridad 821/821 según `invariantes.py`)
- **Agregadas (12):**
  - de B5: `wz4_why_snow_cuo`, `wz4_why_snow_costs_cuo`, `wz4_why_snow_cheaper_cuo`, `wz4_why_equal_cuo`, `wz4_why_first_cuo`;
  - de B4: `wz4_why_gen_aval`, `wz4_why_gen_aval_costs`, `wz4_why_gen_snow`, `wz4_why_gen_snow_costs`, `wz4_why_gen_snow_cheaper`, `wz4_door_gen_aval`, `wz4_door_gen_snow`.
- **Quitadas (4, de B4):** `wz4_why_then_aval_gen`, `wz4_why_then_snow_cheaper_gen`, `wz4_door_then_aval`, `wz4_door_then_snow`.
- **Cambiada (1, de B6):** `wz4_why_first_month` en ES.
- **Renombradas:** ninguna.

### Pruebas (CHROME=chromium-1194), leídas valor por valor; salidas `r4/final-*.txt` (HEAD `30ab004`) y `r4/fin-*.txt`
| Prueba | Leído |
|---|---|
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`, `recommended snowball`. `result_rows_sum 260000 == result_budget 260000`. `layout_problems []`, ahora también midiendo `.wz-why` (M12). `errors_390/360/320 []`. Exit 0. |
| `v727test.py` | 93 `true` y 0 `false`. Todos los casos B1–B6 en `true`. `b3_sweep` n 400, doors 315, same 85, nbad 0. `b4_sweep` n 900, named 75, gen 27, nbad 0. `b4_sweep_mix` n 450, named 36, gen 12, nbad 0. `method_sheet_words 70`. `step4_keyboard_selects` y `pick_highlights_card` en `true`. `errors_* []`. Exit 0. |
| `v729test.py` | 88 `true` y 0 `false`; `errors_* []`; exit 0. |
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0, hits_mismatches 0, hits_months 6473`; exit 0. |
| `invariantes.py` | i1–i6 e i8 en `true`, `i6_leaks []`, i18n **821/821** `ok true`. undo ok. confirm cancel `open True`. tour ok. `errors []`. Exit 0. |
| `botonestest.py` | 320, 360 y 390, de día y de noche, incluido `wiz:0..5` (paso 4). Sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes. `*-errores []`. Exit 0. Los estados nuevos del paso 4 los mide `r4/botones4.py` (arriba). |
| Extra: `v725test.py`, `journey.py`, `cuotastest.py`, `campostest.py` | 81 `true` y 0 `false`; 12 `true` y 0 `false`; asserts pasan; `errores_consola []`. Exit 0 en los cuatro. |

`(?<` en `index.html`: 0. `esc()` en todos los nombres: `prev` y `ox` en la fila, `prev` y `nx` en el porqué. Los textos `gen` no llevan nombre. No toqué CSS.

### Menores
- **M12, arreglado** (`1e5a606`):
  - el `keydown` ya no busca `.wz-opt`; la fila-puerta es un `<button>` y `step4_keyboard_selects` sigue en `true`;
  - `wiztest.LAYOUT` mide `#view .wz-why` en lugar de `#view .wz-opt`, así que la prueba queda más estricta;
  - no renombré `v729test.snow_sheet_domino_*`: ya verifica la hoja de la calculadora, y cambiar el nombre de un resultado se leería como quitar una verificación.
- **M1, M2, M3, M4 y M7:** sin cambio. Son decisión de Wilmer (ver rondas anteriores).
- **M10:** no es de una línea. Con ₡0 de más los dos órdenes son idénticos aunque empiecen por deudas distintas a la vista, y la primera frase «queda de primera tanto por…» sería falsa. Hace falta un texto nuevo («Con lo que pagás hoy no queda plata de más…») que Wilmer apruebe.
- **M11:** sin cambio. Es la misma semántica de Tu plan en Deudas, desde v7.25.
- **M13:** sin cambio. El spec 6l no dice nada sobre Deudas con una deuda; decide Wilmer.
- **M14:** sin cambio. Sin salario hace falta un texto; casi no se alcanza.
- **Limpieza:** `/t-invariantes.txt` y `/t-wiztest.txt` siguen en la raíz del contenedor. Están fuera de mi worktree y las reglas de la tarea no me dejan tocarlos. Hay que borrarlos a mano.

### SUPUESTO (ronda 1 de la verificación 4)
19. **SUPUESTO** Textos del estado `gen` (para que Wilmer los apruebe):
    - «Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría…» y las filas «Mejor seguir siempre por la más cara» y «Mejor pasarme a la que quede más pequeña».
    - No usé la sugerencia del adversario («Aun así, pagar primero la más cara…», «Mejor pagar primero la más cara»). Los dos órdenes ya pagan primero la Tarjeta, así que «pagar primero la más cara» se lee como lo que el plan ya hace. La diferencia real es quedarse con la cara cuando otra queda más pequeña.
    - Es cierto en todo `gen`: si se separan con la de antes viva, el que la deja es siempre el orden por la más pequeña, y la deja por una más pequeña. El razonamiento está en el comentario de `renderWiz`; `b4_sweep` lo verifica.
20. **SUPUESTO** «Ya en cero cuando se separan» incluye una deuda que ese mismo mes queda en cero con su propio pago, antes de repartir lo de más. Es el caso B1: Tarjeta chica queda en cero con su mínimo de ₡12,000 en el mes 3.
21. **SUPUESTO** Para `cuo` basta una compra a cuotas con saldo, igual que Deudas. Los textos de la más cara siguen diciendo «frente a empezar por la más pequeña», porque ahí nombra el orden (el chip «La más pequeña primero»), no una deuda.
22. **SUPUESTO** Los textos `gen` no nombran la deuda que queda más pequeña: con dos nombres la frase se alarga, y la regla es la misma para cualquier deuda.
23. **SUPUESTO** `opts.seq` se reemplaza por `opts.hits`. Solo lo usaba el paso 4, y `mathcheck` conserva `seq_mismatches`, que ahora sale de `hits`.

### Commits de esta ronda (rama `proto/carril-2`)
- `d5db04e` Paso 4 (spec 6l, F4): «Con los pagos de este mes», no «cuotas», cuando habla de varias deudas (6l F3 D1 y 6e9 A: la tarjeta tiene mínimo)
- `25db7f1` Paso 4 (spec 6l, F4 y compra a cuotas): con compras a cuotas vivas dice «la más pequeña de las que cobran intereses», igual que Tu plan en Deudas
- `2229c25` Paso 4 (spec 6l, F4): «Después de {deuda}» solo si esa deuda ya está en cero cuando los dos órdenes se separan; si no, dice que otra queda más pequeña
- `1e5a606` Limpieza (spec 6l, F4): fuera el selector .wz-opt, que ya no existe; wiztest vuelve a medir el párrafo del porqué del paso 4
- `30ab004` Paso 4 (spec 6l, F4): el «después» mira el saldo de la deuda con los dos órdenes, como dice el comentario

### Skills
- **`code-review`, nivel bajo, cargado dos veces.**
  - La primera revisó el checkout principal y no mi worktree: el commit `9666926` de `claude/dreamy-faraday-wt46rh`, que no está en esta rama. Sus hallazgos no aplican a este paso y no los toqué. Quedan anotados para el orquestador: según esa revisión, ese commit de investigación también cambia `app/index.html` y `CLAUDE.md`.
  - La segunda, sobre `de12e41..1e5a606` en este worktree, dio un hallazgo: mirar el saldo con los dos órdenes. Lo apliqué en `30ab004`; no cambia ningún resultado.
  - Aplica a medias: no mira si lo que dice la pantalla es cierto, y eso lo cubren los barridos.
- **No aplicaban** los de documentos, gráficos y artefactos: el informe es Markdown para el orquestador.

### Cómo llegué aquí
- **Supuse** que la verdad del paso 4 es lo que hace el motor mes a mes. Por eso el arreglo mide la separación con `opts.hits`, del mismo `simulate`. Las pruebas la miden aparte, registrando `rank`, para no verificar el código con él mismo.
- **Pesé más** que ninguna frase afirme algo falso que el largo: B4 cuesta 8 palabras más. Elegí textos sin «después» y sin nombres antes que una regla más fina que nombre deudas, porque es más difícil que una frase genérica sea falsa.
- **Dudas:**
  - los textos `gen` y `_cuo` son míos y Wilmer no los aprobó;
  - «Con los meses otra queda más pequeña y te pasás a ella» puede costarle a alguien sin educación financiera; habría que probarlo con personas.
- **Sesgos:** soy el mismo modelo que escribió el código y las rondas anteriores.
  - Para no repetir mis puntos ciegos usé el generador del adversario (préstamos de cuota grande) y su `sweep3.js` sin cambiarlo.
  - El caso B1 me mostró que mi primera versión del arreglo era demasiado estricta. La prueba vieja lo atrapó.

## Ronda 2 (ronda de arreglo 2 del encargo: B7 de la verificación 5 del adversario; carpeta `r5/`)

Encima de `30ab004`. Sin push. No toqué el caché (`sw.js`), ni CSS, ni `simulate`, `rank` o `mins`: `mathcheck` da exactamente lo mismo que antes. Primero reproduje B7 con los botones de verdad, desde el paso 1 de Armá tu plan (`r5/repro.py antes` → `r5/antes/repro.json` y `r5/antes/r5-*.png`). B7 es cierto, así que lo arreglé. Al reproducirlo apareció un caso vecino del mismo tipo, en Deudas, y lo arreglé en otro commit.

### B7 · «la más pequeña de las que cobran intereses» de un préstamo al 0 %
- **Reproducido** con el caso del adversario: Mamá ₡200,000 al 0 % con cuota ₡6,549; Tarjeta ₡1,200,000 al 32 % con mínimo ₡81,366; Zapatos ₡40,000 × 6 a cuotas; ₡3,890 de más; salario ₡1,200,000.
  - El paso 4 decía: «Te sugiero empezar por Mamá · Es la más pequeña de las que cobran intereses: la ves en cero en 9 meses. Empezar por la más cara te ahorraría ₡28,753…».
  - Deudas decía: «Primero Mamá, la más pequeña de las que cobran intereses. Las compras a cuotas van solas…».
  - En inglés: «It is the smallest of the ones that charge interest».
- **Causa:** el paso 4 usaba `cuo` = «hay compras a cuotas vivas», y Deudas usaba `cuoN>0&&hot>=1`, donde `hot` cuenta las deudas que no son compras a cuotas, aunque estén al 0 %. Ninguna de las dos condiciones miraba si alguna deuda cobra intereses, que es lo que mira `rank`.
- **Arreglo** (`2afd72d`):
  - **`app/index.html`, función nueva `cuoLast(ds)`**, junto a `rank`. Es la misma condición con que `rank` manda las compras a cuotas al final: alguna deuda viva con `apr>0` y alguna compra a cuotas viva.
    - En el paso 4 (`renderWiz`, `st===4`), `cuo=cuoLast(wiz.debts)`.
    - En Deudas (`vDebts`), `plan_snow_cuo` sale con `cuoLast(S.debts)`.
    - Así las dos pantallas usan la misma condición.
  - **Textos.** Con `cuoLast`, la frase dice «sin contar las compras a cuotas». Siempre es cierta, porque es justo lo que hace `rank`, aunque la sugerida sea un préstamo al 0 %.
  - **Ahora dice:**
    - paso 4, ES: «Te sugiero empezar por Mamá · Es la más pequeña, sin contar las compras a cuotas: la ves en cero en 9 meses. Empezar por la más cara te ahorraría ₡28,753 de intereses, menos de una semana de tu trabajo.» · «Mejor empezar por Tarjeta ›»;
    - Deudas, ES: «Primero Mamá, la más pequeña sin contar las compras a cuotas: esas van solas, con su cuota, hasta que terminan. Queda en cero en unos 9 meses.»;
    - EN: «It is the smallest, not counting installment purchases: …» y «First Mom, the smallest not counting installment purchases: those run on their own…».
  - El monto (₡28,753) y los meses no cambian, y coinciden con el motor.
- **Efecto en M15 (lo que el arreglo cambia de paso).** Con dos préstamos al 0 % y una compra a cuotas más pequeña (Z3), ya no hay deuda que cobre intereses, así que no aplica «sin contar».
  - El paso 4 decía «De las que cobran intereses, es la más pequeña y también la que cobra más» de Zapatos, que es compra a cuotas. Ahora dice «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.». Es el mismo texto que M15 ya muestra con dos préstamos al 0 % (Z2): quedan menos frases falsas, pero el texto propio de M15 sigue pendiente (abajo).
  - Deudas decía «Primero Zapatos, la más pequeña de las que cobran intereses. Las compras a cuotas van solas…», y era falso dos veces. Ahora dice «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera ₡20,000 al mes para Mamá.». Eso es cierto según el motor y según el paso 5 de la misma sesión.
- **Pruebas:**
  - **`v727test`**, cambiadas a la conducta nueva sin quitar nada: `cuotas_mix_smallest_with_interest`, `cuotas_mix_matches_deudas` y `cuotas_plain_first_with_interest` esperan el texto nuevo.
  - **`v727test`**, casos nuevos con texto exacto:
    - `b7_mama_0_cuotas_step4`: paso 4 con ₡28,753, que es el monto del motor, y los meses del motor;
    - `b7_mama_0_cuotas_deudas`: Deudas, después de «Empezar mi plan», sin «cobran intereses» y con el mismo monto;
    - `b7_mama_0_cuotas_en`: inglés.
  - **`v727test`**, tanda nueva del barrido `b4_sweep_zero`: semilla 5150, 200 juegos de deudas × 3 modos, con compras a cuotas y, en la mitad, el préstamo al 0 %. Las dos tandas de antes quedan idénticas: el generador sigue llamando `r()` las mismas veces.
    - Condiciones nuevas, en las tres tandas: la del adversario, tal cual («si dice "de las que cobran intereses", la sugerida tiene tasa > 0»), y otra más estricta: «si dice "sin contar las compras a cuotas", hay una compra a cuotas viva, alguna deuda viva cobra intereses y la sugerida no es compra a cuotas».
    - `b4_sweep_zero_ok` pide `nbad 0`, `n ≥ 400` y `z0 > 0`. `z0` cuenta las pantallas con la sugerida al 0 % y una compra a cuotas viva.
    - El ayudante `paso4con` acepta el idioma como parámetro opcional (`lang='es'` por defecto).
  - **`cuotastest`:** `plan_order` espera el texto nuevo y además verifica que no diga «cobran intereses».
  - **Con el código anterior** (`git stash` de `app/index.html`, `r5/b7-antes-v727test.txt`) fallan los seis casos de texto. La tanda nueva da `z0 40, nbad 40`: las 40 pantallas con préstamo al 0 % y compra a cuotas decían algo falso. `cuotastest` también falla (`r5/b7-antes-cuotastest.txt`).
  - **Con el arreglo:** `z0 40, nbad 0`.
- **Demostración:** `r5/despues/repro.json` y `r5/despues/r5-z1-mama-0-*.png` (430 y 320, día y noche, y EN), más `r5-z1-mama-0-deudas-430-light.png`. Miré `z1-mama-0-320-dark` y `z1-mama-0-deudas-430-light`: no hay nada cortado y el texto es el nuevo.
- **Controles en el mismo guion:**
  - Mamá al 5 % (Z1I): dice lo mismo, con «sin contar», y también es cierto.
  - Sin compras a cuotas (Z1N): sigue «Es la más pequeña:».
  - El caso B5 de la verificación 4: «Es la más pequeña, sin contar las compras a cuotas…».

### Caso vecino, mismo tipo · «{préstamo} es la única que cobra intereses» con el préstamo al 0 % (`5cbb4da`)
- **Hallado al reproducir B7** (`r5/antes/repro.json`, `d1_deudas`): Mamá ₡200,000 al 0 % y Zapatos a cuotas. Es la única deuda que no es compra a cuotas, así que el paso 4 no sale y se pasa del paso 3 al 5.
  - La comparación de Deudas decía «Con tus deudas, los dos órdenes dan lo mismo: Mamá es la única que cobra intereses y las compras a cuotas van solas con su cuota.». Es falso dos veces: Mamá no cobra intereses y, como nadie cobra, lo de más va a Zapatos (`rank`, spec 6l D1).
  - El texto viene del paso de cuotas (`d7be5a5`). El adversario no lo marcó.
- **Arreglo de una línea** en `vDebts`: `cmp_cuo_one` solo si esa única deuda tiene `apr>0`. Si no, sale `cmp_cuo_none`, un texto que ya existía: «Tus compras a cuotas no cobran intereses: los dos órdenes dan lo mismo y lo de más va a la más pequeña.». No hay textos nuevos.
- **Prueba:** `v727test` `cuo_one_loan_at_0`. Con el código anterior da `false` y el assert falla (`r5/c1-antes-v727test.txt`).
- **Demostración:** `r5/caps5-despues.json` (`d1-deudas-*`) y `r5/capturas-b7/deudas-plan-d1-*.png`. Miré `d1-320-dark`.

### Claves I18N (ES y EN; paridad 821/821 según `invariantes.py`)
- **Cambiadas en ES y EN (6):** `wz4_why_snow_cuo`, `wz4_why_snow_costs_cuo`, `wz4_why_snow_cheaper_cuo`, `wz4_why_equal_cuo`, `wz4_why_first_cuo` y `plan_snow_cuo`.
- **Agregadas, quitadas y renombradas:** ninguna.

### Pruebas (CHROME=chromium-1194, HEAD `5cbb4da`), leídas valor por valor; salidas en `r5/fin-*.txt`
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0, hits_mismatches 0, hits_months 6473`. Exit 0. |
| `invariantes.py` | i1–i6 e i8 en `true`, `i6_leaks []`, i18n **821/821** `ok true`. undo ok. confirm cancel `open True`. tour ok. `errors []`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`, `recommended snowball`. `result_rows_sum 260000 == result_budget 260000`. `layout_problems []`. `errors_390/360/320 []`. Los `false` son los de siempre: dos banderas `aprUnknown` de las deudas del ejemplo y `after.banner`, que se espera en `false`. Exit 0. |
| `v727test.py` | **98 `true` y 0 `false`** (93 + los 5 nuevos). `b3_sweep`: n 400, doors 315, same 85, nbad 0. `b4_sweep`: n 900, named 75, gen 27, nbad 0. `b4_sweep_mix`: n 450, named 36, gen 12, nbad 0, igual que antes. `b4_sweep_zero`: n 600, doors 258, same 342, named 39, gen 3, **z0 40, nbad 0**. `method_sheet_words 70`. `errors_* []`. Exit 0. |
| `v729test.py` | 88 `true` y 0 `false`; `errors_* []`; exit 0. La salida es idéntica a la de la ronda anterior. |
| `botonestest.py` | 320, 360 y 390, de día y de noche: sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes (`on|>seg`). `*-errores []`. Exit 0. La salida es idéntica a la de la ronda anterior. |
| `r5/botones5.py` | El `MEASURE` de `botonestest` sobre el paso 4 de B4, B5, **B7** y C6 (primera vez y tocando la fila), a 320, 360 y 390, de día y de noche, y a 320 de noche en inglés: 49 pantallas, `malos []`. |
| Extra: `cuotastest.py`, `v725test.py`, `journey.py`, `campostest.py` | Los asserts pasan; `errs_* []`. v725test da 89 `true` y 0 `false`, y journey 12 `true` y 0 `false`. Las dos salidas son idénticas a las de la ronda anterior. campostest también es idéntico: sus `false` son rechazos esperados (`okShared`, `malo`, `dice_ya_anotaste`). Exit 0 en los cuatro. |

`(?<` en `index.html`: 0. Los nombres siguen pasando por `esc()`, y los textos cambiados no llevan nombres nuevos.

### Palabras del paso 4 (texto visible de `#view`, 430, ES; `r5/caps5-antes.json` contra `r5/caps5-despues.json`)
| Pantalla | Antes | Ahora |
|---|---|---|
| B7 (Mamá al 0 %), sin armar y revisando | 59 | 60 |
| B5 (compras a cuotas) | 59 | 60 |
| C6 (la primera es la más pequeña y la más cara) | 44 | 46 |
| «Tarjeta cara» sin armar / revisando, «El de siempre» | 52 / 59 / 40 | igual («small» y «split» también) |

Decir la verdad cuesta una o dos palabras («de las que cobran intereses» → «, sin contar las compras a cuotas»). Las capturas generales de esta ronda (`r5/capturas/`, con «Tarjeta cara», «El de siempre», «small» y «split», a 430 y 320, de día y de noche) dan textos idénticos clave por clave a los de `r4/capturas.out` (116 claves, 0 distintas).

### Capturas de lo que tocó esta ronda (`r5/capturas-b7/`, 2×, 430 y 320, día y noche)
- `paso4-{z1,b5,c6}-{nuevo,revisar}-*`: el paso 4 con compras a cuotas, con y sin préstamo al 0 %.
- `deudas-plan-{z1,b5,c6,d1,demo-cuotas}-*`: la tarjeta Tu plan. Incluye el ejemplo «Compras a cuotas».
- Miré `paso4-z1-revisar-320-light`, `paso4-c6-nuevo-430-dark`, `deudas-plan-d1-320-dark` y `deudas-plan-demo-cuotas-320-dark`. Nada cortado, nada se sale (`scrollWidth` = ancho en todas) y no hay errores de consola.
- Borré las capturas del paso 4 de D1: el guion forzaba `wiz.step=4` y en la app real ese paso no sale (`wizChoice` pide dos deudas que no sean compras a cuotas).

### Revisión
- **`code-review` (skill), nivel bajo**, sobre `30ab004..5cbb4da` en el worktree. Devolvió «(none)», sin hallazgos, pero no puedo confirmar que haya revisado el worktree y no el checkout principal (en la ronda anterior le pasó). Por eso revisé el diff a mano.
- **`r5/edge.py`:** ¿puede Tu plan decir «la más pequeña sin contar las compras a cuotas» de una compra a cuotas? Probé una tarjeta que su propio mínimo deja en cero este mes, con y sin préstamo. `targetDebt()` sigue siendo la tarjeta, así que no puede.

### Menores
- **M10** (con ₡0 de más, la deuda del título no recibe plata de más primero): no es de una línea. Hace falta un texto para «no queda plata de más» que decida Wilmer. Propuesta: «Con lo que pagás hoy no queda plata de más: cada deuda va con su pago hasta que alguna termina.». Sin cambio.
- **M15** (nadie cobra intereses): no es de una línea, porque hacen falta claves nuevas en ES y EN para el paso 4 y para `cmp_equal` en Deudas.
  - Después de esta ronda, el paso 4 dice en Z2 y en Z3 «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.», y Deudas «la más pequeña también es la más cara».
  - Propuesta para Wilmer: en el paso 4, «Ninguna cobra intereses: se empieza por la más pequeña de cualquier forma.»; en Deudas, «Ninguna de tus deudas cobra intereses: los dos órdenes dan lo mismo y lo de más va a la más pequeña.».
  - Lo que esta ronda sí arregló de M15: Deudas en Z3 ya no dice «la más pequeña de las que cobran intereses» de una compra a cuotas, y la comparación con un solo préstamo al 0 % ya no dice «es la única que cobra intereses».
- **M16** (el paso 5 nombra a qué deuda pasan los pagos con el orden de hoy): es código de v7.29, fuera de este paso, y es para la unión. Se arregla con `opts.hits`. Sin cambio.
- **Hallazgo de `code-review` de la verificación 5** (`gen` falso si un orden se queda sin plata): el adversario lo descartó con razonamiento y con el oráculo. Estoy de acuerdo. Sin cambio.
- **M1, M2, M3, M4, M7, M11, M13 y M14:** sin cambio. Esperan a Wilmer o la unión.
- **Limpieza:** `/t-invariantes.txt` y `/t-wiztest.txt` siguen en la raíz del contenedor. Están fuera de mi worktree y las reglas de la tarea no me dejan tocarlos: hay que borrarlos a mano. Esta ronda no dejó nada fuera de `r5/`.

### SUPUESTO (ronda 2)
24. **SUPUESTO** Textos de B7 (los aprueba Wilmer). Tomé la propuesta del adversario casi literal, con dos cambios:
    - en `wz4_why_snow_cheaper_cuo`, «Sin contar las compras a cuotas» va al principio, para no poner dos comas seguidas;
    - en `plan_snow_cuo`, «Las compras a cuotas van solas…» pasa a «esas van solas…», para no repetir «compras a cuotas» dos veces en la misma frase.
25. **SUPUESTO** Si ninguna deuda viva cobra intereses (M15), no se usan los textos `_cuo`: `rank` no manda las compras a cuotas al final, así que «sin contar» sería falso. Sale el texto general hasta que Wilmer apruebe uno propio.
26. **SUPUESTO** Con un solo préstamo al 0 % y compras a cuotas, uso `cmp_cuo_none`, que ya existía. Es cierto, pero no dice que el préstamo tampoco cobra intereses. Un texto más exacto entraría con el de M15.
27. **SUPUESTO** `cuoLast` copia la condición de `rank` tal cual: `apr>0` en cualquier deuda viva. Si una compra a cuotas llegara con tasa (de un archivo), `rank` igual la mandaría al final, y la frase sigue diciendo lo que hace el motor.

### Commits de esta ronda (rama `proto/carril-2`)
- `2afd72d` Paso 4 y Tu plan (spec 6l, F4 y compra a cuotas): «la más pequeña, sin contar las compras a cuotas», no «de las que cobran intereses», que era falso de un préstamo al 0 %
- `5cbb4da` Tu plan (spec 6l, compra a cuotas): si la única deuda que no es compra a cuotas es un préstamo al 0 %, no se dice que «es la única que cobra intereses»

### Skills
- **`code-review`, nivel bajo:** lo usé, con lo que dice «Revisión» arriba. Aplica a medias: no mira si lo que dice la pantalla es cierto, y eso lo cubren la prueba exacta, el barrido con préstamo al 0 % y `edge.py`.
- **No aplicaban** los de documentos, gráficos y artefactos: el informe es Markdown para el orquestador.

### Cómo llegué aquí
- **Supuse** que la frase cierta es la que describe lo que hace `rank`. Por eso la condición nueva (`cuoLast`) es una copia de la de `rank`, y no una regla aparte que pueda separarse con el tiempo.
- **Pesé más** que las dos pantallas digan lo mismo y que nada sea falso que ahorrar palabras: cuesta 1 o 2 palabras.
- **No cambié las tandas viejas del barrido.** Agregué una aparte para no mover lo que ya se verificaba.
- **Dudas:**
  - «sin contar las compras a cuotas» puede leerse raro para alguien que no anotó compras a cuotas como tales; solo sale cuando hay alguna;
  - los textos de M10 y M15 siguen sin decidir;
  - `code-review` devolvió «(none)» y no sé si revisó el lugar correcto.
- **Sesgos:**
  - soy el mismo modelo que escribió el código, las rondas anteriores y la frase que falló (la propuso el adversario y la copié sin probarla con un préstamo al 0 %). Esta vez el barrido mete el 0 % a propósito;
  - el caso vecino de Deudas lo encontré porque lo busqué al reproducir B7, no porque alguien lo marcara. Puede haber otros del mismo tipo en textos que no toqué: «la más cara (0 % al año)» con todas al 0 % es M15.
