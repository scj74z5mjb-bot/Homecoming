# Informe · Carril 2, paso 3: «Compra a cuotas» (spec 6l A, Minicuotas · Opción A; D1 = no, D2; grupo en Deudas, aviso en Hoy)

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-2` · rama `proto/carril-2`. Sin push. No se tocó el caché (`sw.js`): 6l E numera versión y caché al unir.

**Este es el reintento.** La primera corrida del paso (04:35–04:52, commits `dc272ce`…`d7be5a5`) ya había construido el tipo, el motor, las pantallas, el ejemplo y la prueba. Después, las rondas del paso F4 (Camino C) cambiaron textos de cuotas (`25db7f1`, `2afd72d`, `5cbb4da`). Su última verificación (`f4-camino-c/adversario-3.md`, 09:45) dejó tres hallazgos que son de este paso: **B8** (bloqueante), **M18** («si el orquestador cuenta el paso de cuotas, es bloqueante: contradice 6l D1») y **M17**. El reintento parte de `5cbb4da`, revisa el paso contra 6l punto por punto, arregla esos tres y un caso vecino que encontré (la «siguiente» deuda de Tu plan), hace que el recordatorio de una compra a cuotas termine, vuelve a correr todas las pruebas y rehace las capturas. No se rehízo nada de lo que ya funcionaba.

## 6l punto por punto (estado en `c2559a3`)
| Pide el spec / el encargo | Estado |
|---|---|
| Tipo `type:'cuotas'` con tres cajas en el paso 1 y en la hoja de agregar deuda (cuánto pagás al mes, cuántas cuotas faltan, qué día) | Está (`afaf6f3`). Capturas `cards-paso1-cuotas-*`, `cards-hoja-agregar-cuotas-*`. |
| Saldo = cuota × cuotas, apr 0, min = cuota | Está (`wizRead`, `debtSave`). cuotastest lo verifica en el paso 1 y en la hoja. |
| Ayuda del tipo («tasa cero, minicuotas, Credix, crédito de tienda; si cobra interés, es Préstamo») y la línea del doble conteo | Está (`wz_type_cuo_h`, `wz_cuo_note`). |
| D1 = no en `rank`, los dos órdenes; solo cuotas → la más chica; mathcheck en el mismo commit, ≥ 40 escenarios | Está (`dc272ce`): 88 escenarios de cuotas, 0 diferencias. |
| D2: cuentan en el total de horas y el tarrito; no en la cuenta en horas de la frase grande de Hoy | Está: Hoy 234 h sin cuotas + «Más ₡795,000 en compras a cuotas…»; Deudas 418 h con todo; el tarrito usa el total. |
| Deudas: «Tus cuotas · {al mes}», una fila por compra | Está: «Tus cuotas · ₡115,000 al mes», «Zapatos · ₡15,000 al mes · falta 1 · día 28». |
| Hoy avisa cuando una termina este mes, en una clave | Está: `cuo_end_one` «Este mes terminás una: Zapatos. Desde noviembre te quedan ₡15,000 más al mes.» |
| okShared/okFile aceptan el tipo; rechazan cuotas con apr ≠ 0 o sin cuota; fusión y respaldo lo pasan; plan viejo válido | Está (cuotastest `ok`, `merge`; campostest `demo_cuotas [true,true]`; seguridadtest y synctest sin cambios). |
| CSV y .ics lo incluyen | Está. **Nuevo en el reintento:** el .ics de una compra a cuotas lleva `COUNT` = cuotas que faltan (antes se repetía para siempre). |
| Pagar una cuota baja el saldo exactamente una cuota; «Ya pagué» no habla de intereses | Está (cuotastest `pay [75000,0,25000,3]`; la hoja no tiene campo de intereses). |
| Ejemplo «Compras a cuotas» (tarjeta al 36 % + cuatro compras) | Está (`0eed6bf`). |
| Que lo que dice Tu plan con cuotas sea lo que hace el motor | **Arreglado en el reintento** (B8, M17, M18 y la «siguiente» deuda): ver abajo. |

## Qué cambié en el reintento

### `app/index.html` — commit `2e2491a`
- **`vDebts` (tarjeta Tu plan), frase del orden.** Nueva constante `cuoT` = la meta del mes (`targetDebt()`, que sale del motor después de los pagos del mes) es una compra a cuotas.
  - **B8:** si `cuoT`, no se usa `plan_snow_cuo` (decía «Primero Zapatos, la más pequeña sin contar las compras a cuotas», falso). Va la frase de siempre: «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera ₡85,000 al mes para Tele.», que es lo que hace el motor (mes 1: lo de más a Zapatos; después a Tele).
  - **M17:** con una sola deuda viva que no es compra a cuotas (y cobra intereses), clave nueva `plan_cuo_one`: «Primero Tarjeta Credix, la única que cobra intereses. Queda en cero en unos 11 meses.» (antes «la más pequeña» de la deuda más grande de la pantalla).
  - **M18:** `plan_snow_cuo` cambia «esas van solas, con su cuota, hasta que terminan» por «…mientras te quede una deuda con intereses» (6l D1: después lo de más va a la compra más pequeña).
  - Por la más cara, `plan_aval` solo si la meta cobra intereses (`tg.apr>0`). Si no, ninguna de las que quedan cobra (la regla de `rank`), el motor va por la más pequeña y se dice eso, no «la más cara (0 % al año)».
- **`cuoNext(tg,R)`** (nueva, junto a `cuoLast`): con compras a cuotas vivas, la deuda de «libera … al mes para {next}» sale de `simulate(…,{hits})` (la primera que recibe lo de más desde el mes en que la meta queda en cero), no del orden de hoy. Caso que lo pide: préstamo en su última cuota + Mamá al 0 % + Zapatos + Tele. El orden de hoy decía «para Mamá»; el motor manda lo de más a Tele. Sin compras a cuotas, la regla de antes no cambia.
- **`vDebts`, comparación de órdenes.**
  - Si `cuoT`, `cmp_cuo_none` («Tus compras a cuotas no cobran intereses: los dos órdenes dan lo mismo y lo de más va a la más pequeña.»). Antes decía `cmp_cuo_one` («…van solas con su cuota»), falso en B8; o `cmp_equal` («la más pequeña también es la más cara»), falso de un préstamo que ya termina.
  - `cmp_cuo_one` solo si la única deuda con intereses es la meta (`tg===hotD`). Texto nuevo: «…lo de más va a {name} hasta que quede en cero, y tus compras a cuotas se terminan solas, con su cuota.».
  - Si alguna compra a cuotas termina después que ella (`P.payoff`), va la clave nueva `cmp_cuo_one_then`: «…y después a la compra a cuotas más pequeña que te quede.».
  - Con compras a cuotas al final del orden (`cuoLast`), `cmp_equal` pasa a `cmp_equal_cuo` («sin contar las compras a cuotas, la más pequeña también es la más cara»).
  - La línea «cuál queda en cero primero» no sale si `cuoT`, porque los dos órdenes son el mismo.
- `esc()` en todo nombre (`tg.name`, `hotD.name`). Nada de `(?<`. CSS sin cambios. El motor (`simulate`, `rank`, `mins`) no cambia: `cuoNext` solo lee `opts.hits`, que ya existía.

### `app/index.html` — commit `c2559a3`
- **`remindersICS()`**: el `RRULE` de una compra a cuotas termina en `;COUNT={cuotas que faltan}` (`cuoLeft(d)`). Por ejemplo, Lentes con 3 cuotas: `FREQ=MONTHLY;BYMONTHDAY=20;COUNT=3`. Tarjetas y préstamos no cambian.

### Pruebas
- **`pruebas/cuotastest.py`**:
  - `plan_order` y `cmp` del ejemplo esperan los textos nuevos. Además verifican que no diga «la más pequeña» (M17).
  - Bloque nuevo **6b** con assert y el texto exacto:
    - B8 por los dos órdenes (`hits[0]==['Zapatos']`, la fila «cuota ₡15,000 + ₡24,325», sin «sin contar» ni «van solas»);
    - B8 con Mamá al 0 % (`hits[:2]==[['Zapatos'],['Tele']]`, «libera ₡85,000 al mes para Tele»);
    - M18 con una deuda con intereses (`cmp_cuo_one_then`, Tele recibe lo de más en el mes 5) y con dos (`plan_snow_cuo` y `cmp_equal_cuo`);
    - M18 en inglés.
  - `ics_count` lee el RRULE de Lentes (`COUNT=3`), Celular (`COUNT=10`) y la tarjeta (sin COUNT).
  - Con la versión anterior (`git stash`) la prueba falla en el primer assert nuevo (`plan_order`). No se quitó ningún assert ni caso: los que cambiaron esperan el texto nuevo.
- **`pruebas/v727test.py`**: `b7_mama_0_cuotas_deudas` espera «…mientras te quede una deuda con intereses.» en lugar de «…hasta que terminan.». Es la misma verificación.

## Qué hizo la primera corrida (sigue igual; detalle en los commits)
- **`rank`** (D1 = no, `dc272ce`): `c(i)` manda las `type:'cuotas'` al final mientras alguna deuda viva tenga `apr>0`, en los dos órdenes. Si no, rige el orden normal (la más chica). `mathcheck.py` reimplementa la regla y tiene 44 casos × 2 órdenes (semilla 17). Además de comparar todo con la reimplementación, verifica dos cosas: con una deuda con interés viva, el extra del mes 1 nunca cae en una compra a cuotas; con solo cuotas, el blanco es la más chica.
- **Ayudantes:** `cuoLeft`, `cuoEnd`, `cuoEnding`.
- **Paso 1:** `wizTypeUI`, `wizCuoPreview` («Te faltan ₡400,000. Termina en julio de 2027.»), `wizRead`, `wizFill`.
- **Hoja de la deuda:** `shDebt`, `debtSave`, `case 'dtype'`.
- **Validación:** `okShared` (con cuotas, entra solo si `!(apr>0) && min>0`).
- **Hoy:** `vToday` (`#cuoCard`, `hours_cuo`).
- **Deudas:** `vDebts` (`#cuoGroup`, «cuota»/«mínimo» por tipo).
- **Otras hojas y el paso 4:** `shHist` (Cuota al mes, Cuotas que faltan), `shPay` y `payConfirm` (sin intereses ni pólizas), `wizChoice` (sin paso 4 si una sola deuda no es compra a cuotas).
- **Ejemplo:** `DEMOS` + `'cuotas'`.
- **Pruebas:** `pruebas/cuotastest.py` (nueva) y `v727test` (siete ejemplos).

## Claves I18N (ES y EN; paridad **824 / 824** según `invariantes.py`)
- **Agregadas en el reintento (3):** `plan_cuo_one`, `cmp_cuo_one_then`, `cmp_equal_cuo`.
- **Cambiadas en el reintento (2):** `plan_snow_cuo` («mientras te quede una deuda con intereses» / «while you still have a debt that charges interest»), `cmp_cuo_one` («lo de más va a {name} hasta que quede en cero, y tus compras a cuotas se terminan solas, con su cuota» / «the extra goes to {name} until it reaches zero, and your installment purchases end on their own, with their installment»).
- **Agregadas en la primera corrida (24):** `type_cuotas`, `wz_type_cuo_h`, `wz_cuo_note`, `wz_cuo_l`, `wz_cuo_h`, `wz_cuo_left_l`, `wz_cuo_due_l`, `wz_cuo_calc`, `wz_err_left`, `cuo_group`, `cuo_row`, `cuo_done`, `cuo_eb`, `cuo_end_one`, `cuo_end_many`, `hours_cuo`, `dv_cuota`, `dv_left`, `pay_hint_cuo`, `plan_snow_cuo`, `cmp_cuo_one`, `cmp_cuo_none`, `demo_cuotas`, `demo_cuotas_b`. Cambiada: `wz_type_h`.
- **Quitadas o renombradas:** ninguna.
- Las cinco `wz4_why_*_cuo` son del paso F4 (`25db7f1`, `2afd72d`), no de este.

## Pruebas corridas en el HEAD final `c2559a3` (CHROME=chromium-1194), leídas valor por valor (`r2/f-*.txt`)
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, seq_mismatches 0, seq_changes_numbers 0, hits_mismatches 0, hits_months 6473`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames` en `true`, `recommended snowball`. `result_rows_sum 260000 == result_budget 260000`, `layout_problems []`, `errors_390/360/320 []`. Los `false` son esperados: la bandera «no sé la tasa» de dos deudas del ejemplo y `after.banner` (el aviso ya no sale). Exit 0. |
| `v725test.py` | 81 `true` arriba (más 8 anidados), 0 `false`. `inv1` cuadra en los 7 casos (520000 = 520000). Horas iguales en todas partes (132). Todos los `errors_* []`. Exit 0. |
| `seguridadtest.py` | Sin Traceback. `1_cur_rechazado_al_conectar`, `2_id_rechazado`, `3_fecha_rechazado`, `4_method_rechazado`, `8_proto_no_entra`, `9_fecha_no_tumba`, `9_bueno_vuelve_a_entrar`, `11_monto_infinito`, `13_validador_ok` en `true`. Los `false` son rechazos esperados: `tipo_con_html`, `id_constructor`, `id_tostring`, `moneda_html`, `1_cur_joined`, `5_clave_joined`. `errores_de_pagina []`. Exit 0. |
| `synctest.py` | Los 40 en `true` (`rescue_key_restores`, `other_phone_gets_it`, `merge_*`, `rotated`, `deleted_on_server`, …), `errors []`. Exit 0. |
| `campostest.py` | Asserts a1–a14 pasan. `a3_buenos.demo_cuotas [true,true]`. Los `okShared false` de `a3_malos` y los `malo false` son esperados. `errores_consola []`. Idéntico a la corrida anterior. Exit 0. |
| `invariantes.py` | i1–i6 e i8 en `true`, `i6_leaks []`, i18n **824/824** `ok true`, undo ok, confirm cancel `open True`, tour ok, `errors []`. Exit 0. |
| `hoytest.py` | 32 `true`, 0 `false`. `orden` como antes, `errors_* []`. Idéntico a la corrida anterior. Exit 0. |
| Extra: `cuotastest.py` | Todos los asserts pasan, el bloque 6b incluido. `errs_1`, `errs_1b`, `errs_wiz_390/320` y `errs_sheet` en `[]`. Exit 0. |
| Extra: `v727test.py` | 98 `true`, 0 `false`. `b7_mama_0_cuotas_deudas` y `cuo_one_loan_at_0` en `true`. `b3_sweep` n 400, nbad 0 (315/85, igual que en `5cbb4da`); `b4_sweep*` nbad 0; `method_sheet_words 70`. `errors_* []`. Exit 0. |
| Extra: `v729test.py` | 88 `true`, 0 `false`, `errors_* []`. Exit 0. |
| Extra: `journey.py` | 12 `true`, 0 `false`, `errors []`. Los ics del recorrido no tienen compras a cuotas: sin COUNT, igual que antes. Exit 0. |
| Extra: `botonestest.py` | 320/360/390, de día y de noche: sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes (`on|>seg`). `*-errores []`. Exit 0. |

## Capturas (`capturas-r2/`, 2×, 430×932 y 320×568, `light` y `dark`, reloj 2026-10-01; `r2/shots2.py`)
- **Ejemplo «Compras a cuotas»:**
  - `cuotas-hoy-*`: tarjeta «Tus cuotas» con el aviso de Zapatos, 234 h y la línea de cuotas;
  - `cuotas-deudas-*`: Tu plan con los textos nuevos, «Tus cuotas · ₡115,000 al mes» y cuatro filas;
  - `cuotas-tuplan-*` (la tarjeta sola), `cuotas-hoja-zapatos-*`, `cuotas-ya-pague-*` y `cuotas-progreso-*`.
- **B8:** `b8-tuplan-*`. «Primero Zapatos, la más pequeña… libera ₡85,000 al mes para Tele» y, en la misma tarjeta, «Zapatos · cuota ₡15,000 + ₡24,325»: ya no se contradicen.
- **«Tarjeta cara»:** `cards-hoja-agregar-cuotas-*` (hoja con las tres cajas), `cards-deudas-*` (Zapatos agregada, en su grupo) y `cards-paso1-cuotas-*` (paso 1 con «Te faltan ₡400,000. Termina en julio de 2027.»).
- **«El de siempre» + una compra a cuotas que termina este mes:** `base-hoy-*` (aviso y «Más ₡15,000 en compras a cuotas…») y `base-deudas-*` (grupo de una fila).
- **Lo que miré:** `cuotas-tuplan-320-dark`, `b8-tuplan-430-light`, el corte de `cuotas-deudas-430-light` y `-320-dark`, `base-hoy-320-light`, `base-deudas-430-dark`, `cards-paso1-cuotas-320-light`, `cards-hoja-agregar-cuotas-320-dark`, `cuotas-ya-pague-430-light` y `cuotas-hoja-zapatos-320-light`. En las 48 capturas `scrollWidth` es igual al ancho y no hay errores de consola.
- **Artefactos de la captura, no de la app:** en las capturas de página entera y de elemento, la barra de pestañas fija sale a media página. Los avisos de logro están escondidos.
- Las capturas de la primera corrida siguen en `capturas/`, pero son de antes del reintento.

## Decisiones donde el spec no llegaba (SUPUESTO)
Del reintento:
13. **SUPUESTO** La frase del orden mira la meta del mes del motor (`targetDebt`), no los saldos de hoy. Si la meta es una compra a cuotas, se usa la frase de siempre, sin «sin contar». Es la opción 1 que propuso el adversario, generalizada a la comparación.
14. **SUPUESTO** Con una sola deuda que no es compra a cuotas, «Primero {name}, la única que cobra intereses.» (M17). Lo de «las compras a cuotas van solas» pasó a la comparación, para no decirlo dos veces. Texto para que Wilmer apruebe.
15. **SUPUESTO** M18: «mientras te quede una deuda con intereses» (la propuesta del adversario). La comparación con una sola deuda con intereses tiene dos variantes según el motor: «se terminan solas» si ninguna compra dura más que ella, o «y después a la compra a cuotas más pequeña que te quede». Las dos las aprueba Wilmer.
16. **SUPUESTO** «libera … al mes para {next}»: con compras a cuotas vivas, `{next}` sale de `opts.hits` del motor. Sin compras a cuotas no lo cambié (la regla de siempre; v725test la verifica).
17. **SUPUESTO** Por la más cara, si la meta no cobra intereses (ninguna de las que quedan cobra), se dice «la más pequeña». Esto también cambia el caso «todas al 0 %» sin cuotas (antes «la más cara (0 % al año)»): es parte de M15, que el adversario dejó para Wilmer. En el paso 4 (F4) no toqué la frase de M15.
18. **SUPUESTO** `cmp_equal_cuo` («sin contar las compras a cuotas, la más pequeña también es la más cara») cuando las compras a cuotas van al final. Antes decía «la más pequeña» aunque hubiera una compra a cuotas más chica.
19. **SUPUESTO** El .ics de una compra a cuotas termina con `COUNT` = cuotas que faltan. La cuenta empieza igual que «Termina en…»: si el día de cobro ya pasó este mes, desde el mes que viene. La ayuda de «Recordármelos» («todos los meses») no cambia: sigue siendo mensual mientras haya cuotas.

De la primera corrida (siguen):
1. **SUPUESTO** Las compras a cuotas van al final solo mientras haya una deuda viva con `apr > 0`.
2. **SUPUESTO** Las cuotas que faltan no se guardan: se derivan del saldo.
3. **SUPUESTO** Hoy dice «Más ₡X en compras a cuotas, sin intereses: no entran en estas horas».
4. **SUPUESTO** Si terminan varias el mismo mes, se usa `cuo_end_many`.
5. **SUPUESTO** El aviso se queda todo el mes aunque ya se haya pagado la última cuota.
6. **SUPUESTO** Sin paso 4 con una sola deuda con interés.
7. **SUPUESTO** Textos de Tu plan con cuotas (los rehízo el reintento, ver arriba).
8. **SUPUESTO** La ayuda corta del tipo se ve por defecto; la completa, al elegir el tipo.
9. **SUPUESTO** El monto del grupo es lo que se cobra este mes (`dueMin`).
10. **SUPUESTO** La hoja conserva «Saldo» y «Día de pago».
11. **SUPUESTO** El ejemplo tiene cuatro compras; Zapatos tiene el día 28.
12. **SUPUESTO** El historial de pagos sigue diciendo «intereses ₡0».

## Qué quedó sin hacer y por qué
- **M15 en el paso 4** («Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara» dicho de una compra a cuotas al 0 %, y «la que cobra más intereses» con todas al 0 %): falta un texto para «ninguna cobra intereses», que es del paso F4 y lo decide Wilmer. Sin cambios.
- **Caché y versión:** van al unir (6l E).
- **Opciones B5 b y c y frases ii–iv:** son maquetas de la sección B, no del prototipo.
- **Pendiente de Wilmer (6l):** la foto del estado de cuenta de la hija.
- **Sin cambios por ser de otro carril o de antes:** en el paso 1 el día de cobro queda solo en la segunda fila, con la ayuda de la cuota debajo. Es igual que con tarjeta y la regla de filas de dos lo permite. Las filas de Deudas siguen con horas (D2-A, carril 1) y «mín.» (G0, carril 1).

## Commits del paso (rama `proto/carril-2`)
Primera corrida:
- `dc272ce` Motor (spec 6l, compra a cuotas, D1 = no): lo de más no va a una compra a cuotas mientras haya una deuda con interés; mathcheck con 88 escenarios de cuotas
- `afaf6f3` Compra a cuotas (spec 6l, opción A): tercer tipo con tres cajas en el paso 1 y en la hoja de la deuda; saldo = cuota × cuotas, tasa 0; lo que llega de otro teléfono o de un archivo acepta el tipo
- `1618642` Compra a cuotas en las pantallas (spec 6l, D2): Deudas las agrupa en «Tus cuotas · {al mes}», Hoy avisa cuando una termina este mes y no las cuenta en sus horas, la hoja de la compra dice cuota y cuotas que faltan, «Ya pagué» no habla de intereses
- `0eed6bf` Datos de ejemplo (spec 6l): escenario «Compras a cuotas», una tarjeta al 36 % y cuatro compras sin intereses; la prueba cuenta siete ejemplos
- `6a091e0` Prueba cuotastest (spec 6l): compra a cuotas de punta a punta, con assert y reloj fijo
- `d7be5a5` Compra a cuotas (spec 6l): Tu plan dice «la más pequeña de las que cobran intereses» y la comparación habla de la única con interés; el paso 4 no sale si solo una deuda cobra interés; se quita un comentario que salía en pantalla

Reintento:
- `2e2491a` Tu plan (spec 6l, compra a cuotas): la meta y la siguiente salen del motor; «van solas» solo mientras quede una deuda con intereses
- `c2559a3` Recordatorios (spec 6l, compra a cuotas): el .ics de una compra a cuotas se repite solo las cuotas que faltan

Los commits del reintento llevan la atribución que pide el entorno (`Co-Authored-By: Claude Opus 5.5`) y la línea `Claude-Session`. El encargo pedía «Claude Fable 5.1», pero el aviso de atribución del sistema manda sobre el texto del guion. Entre `d7be5a5` y `2e2491a` están los commits del paso F4 (`4c7f21a`…`5cbb4da`), que no son de este paso.

## Skills
- No usé ninguno. Revisé la lista: no hay página publicada, gráfico ni documento. Este informe es Markdown para el orquestador.
- `code-review` y `simplify` los corre la unión (6l E).

## Cómo llegué aquí
- **Supuse** que «Try again» pedía rehacer el paso sobre el estado actual de la rama, no desde cero. La primera corrida ya cumplía casi todo 6l, y rehacerlo rompería la regla 2. Por eso el trabajo del reintento es lo que dejó abierto la última verificación (B8, M17, M18), más lo que encontré al revisar.
- **Pesé más** que cada frase de Tu plan diga lo que hace el motor mes a mes (`opts.hits`) que la forma de las frases.
- **Encontré un caso más que el adversario no marcó:** «libera … para Mamá» cuando el motor manda lo de más a Tele. Lo encontré al probar B8 con un préstamo al 0 %.
- **Dudas:**
  - los textos nuevos son míos y los aprueba Wilmer;
  - cambiar la frase de la más cara cuando la meta no cobra intereses toca también el caso «todas al 0 %» sin cuotas, que es M15 y es de F4. Lo dejé porque la frase vieja decía «la más cara (0 % al año)»;
  - no corrí un barrido aleatorio grande de Tu plan como el oráculo del adversario. Probé los cinco casos con nombre en los dos órdenes y en dos idiomas.
- **Sesgos:**
  - soy el mismo modelo que escribió los textos que arreglo;
  - tiendo a agregar variantes de texto (tres claves nuevas) en vez de una frase que sirva para todo. Lo compensé haciendo que cada variante dependa de un dato del motor, no de una suposición.

---

# Ronda 1 · arreglos de la verificación 7 (`adversario.md`, HEAD de partida `c2559a3`, final `7d4c2c7`)

Los cuatro bloqueantes se reprodujeron primero con las sondas del adversario (`r3/probe.py`, `r3/probe2.py`; resultado antes en `r3/probe-antes.json` y `r3/probe2-antes.json`), se arreglaron uno por commit, y cada arreglo trae su caso en `pruebas/cuotastest.py` con `assert` y el texto exacto. **Cada caso nuevo falla con el commit anterior** (lo comprobé con `git stash` del `index.html`) y pasa con el arreglo. Después corrí otra vez las sondas (`r3/probe-despues.json`, `r3/probe2-despues.json`). A `probe.py` solo le cambié la parte P2: ahora la hoja no guarda y el respaldo sí se restaura, así que la sonda vieja se quedaba esperando el diálogo de «¿Restaurar este respaldo?».

## Bloqueantes

| | Antes (reproducido) | Arreglo | Después |
|---|---|---|---|
| **B1** | Paso 1 con Tarjeta Credix al 30 % + Zapatos ×7, Tele ×16, Refri ×14, Lentes ×8, ₡6,822 de más: «…y tus compras a cuotas se terminan solas, con su cuota.» El motor manda lo de más a Refri+Tele en el mes 13. | `cuoGetsExtra()` (nueva, junto a `cuoNext`): mira `opts.hits` de `simulate`. Si alguna compra a cuotas recibe lo de más en cualquier mes, va `cmp_cuo_one_then`. Reemplaza la comparación de `payoff`, que no veía el mes en que terminan juntas. | «…lo de más va a Tarjeta Credix hasta que quede en cero, y después a la compra a cuotas más pequeña que te quede.» En ES y EN, a 430 y 320. cuotastest `b1_snowball`, `b1_avalanche` y `b1_solas` (el caso en que sí «se terminan solas»). |
| **B2** | 10/10: Tele 2×₡15,000 día 5, pagada el 5 → Hoy «Este mes terminás una: Tele». Pagada antes del día 20 → «terminás 2: Zapatos, Tele». `.ics` `DTSTART 20261020 COUNT=1`. Lentes pagada el 1/10 → `DTSTART 20261020 COUNT=3`: se saltaba enero. | `cuoEnding()` usa el saldo al empezar el mes (el de hoy + lo que bajaron las cuotas anotadas este mes, como `monthStart`). `remindersICS()`: si la cuota de este mes de una compra a cuotas ya está anotada, empieza el mes que viene. | Hoy sin aviso de Tele y «falta 1» en Deudas. `.ics` `DTSTART 20261105 COUNT=1` (Tele día 5) y `20261120 COUNT=1` (Tele día 20). Lentes `DTSTART 20261120 COUNT=3`: noviembre, diciembre y enero. En noviembre sí avisa («Desde diciembre…»). `ics_count` corregido, más los bloques `b2_a`, `b2_a_nov`, `b2_b` y `b2_b_otras`. |
| **B3** | (a) Compra nueva con solo el nombre → `{min:0,balance:0}`, `okFile` false, restaurar: «Ese archivo no es un respaldo de Homecoming.». (b) Lentes con la cuota vacía → min 0. (c) Tarjeta principal ₡4,890,411 → compra a cuotas sin cuotas → saldo 0, tasa 0, «Logro nuevo: Una deuda menos». | `debtSave` revisa la compra a cuotas con las reglas de `wizRead`: sin cuota → `wz_err_min` («Falta el pago del mes.»); sin cuotas que faltan → `wz_err_left` («Falta cuántas cuotas quedan.»). El aviso sale en la hoja (`#dErr`, clase `.onb-err`, escondido hasta que hay error) y no guarda. Una compra que ya estaba en cero se puede guardar con 0 cuotas. El aviso se esconde al cambiar el tipo. | (a) La hoja sigue abierta con el aviso; 5 deudas; `okFile` y `okShared` true; el respaldo pregunta «¿Restaurar este respaldo?». (b) Lentes queda `[25000,100000]`. (c) Tarjeta igual (₡4,890,411, 36 %, card), logros 9 → 9. cuotastest `b3_*` con `okFile` y `okShared` después de cada guardado desde la hoja. |
| **B4** | Sillón ₡45,000 (3×₡15,000), ₡10,000 de más → ₡35,000. Paso 1 «Te faltan ₡45,000»; «Guardar cambios» sin tocar nada → ₡45,000 después de «Empezar mi plan». | `wizFill` guarda en `wiz.fill` la cuota, las cuotas y el saldo que escribió. `wizCuoSame()` compara por número. Si no cambiaron, `wizRead` usa el saldo guardado y la línea lo dice. Si cambian, el saldo es cuota × cuotas (regla del spec) y la línea lo anuncia antes de guardar. | «Te faltan ₡35,000. Termina en diciembre de 2026.»; guardado ₡35,000; después del plan `[35000,3]` y `okFile` true. Otra cuota (14,000): la línea dice ₡42,000 antes de guardar. La misma cuota escrita «15,000» → ₡35,000. cuotastest `b4_*`. |

## Lo que encontré de más (misma clase)
- **«Termina en» del paso 1 al editar** (clase B2, no estaba marcado): Lentes pagada en octubre decía «Termina en diciembre», pero el `.ics` arreglado avisa hasta enero. `cuoEnd(due,left,paid)`: con una cuota anotada este mes, empieza el mes que viene. cuotastest `termina_lentes` («enero de 2027»), y una compra nueva con el mismo día sigue en «diciembre». Commit `feac690`.
- **Regresión mía, encontrada con el skill `code-review`:** el commit `a31a9da` comparaba la hoja con la deuda de ahora. Si con la hoja abierta llegaba un pago de otro teléfono, guardar solo el nombre lo deshacía, y se perdía la regla syn-06 de v7.43. Ahora la hoja compara con lo que mostró al abrir (`data-min`, `data-left`). cuotastest `b4h_sync`: llega un pago de ₡42,000 → ₡28,000 y queda en ₡28,000. Commit `7d4c2c7`.

## Menores
| | Qué hice |
|---|---|
| M1 | Nada: es información para Wilmer (la frase (i) promete ₡15,000 «más al mes», pero el plan los pasa a la tarjeta). |
| M2 | Nada: lo decide Wilmer (D2 literal: «0 h» en Hoy con solo compras a cuotas). |
| M3 | **Arreglado** (`1720775`). `cuoEnding` también cuenta las compras que la lista del mes deja en cero con lo de más (`monthPayments().clears`). Con solo Zapatos y Lentes y ₡75,000 de más: «Este mes terminás 2: Zapatos, Lentes. Desde noviembre te quedan ₡40,000 más al mes.» |
| M4 | **Arreglado** (`f003831`). `mergeList`: si la deuda fusionada queda como compra a cuotas, la tasa queda en 0. `merge_tasa` da `['cuotas',0,True,…]` en los dos sentidos. |
| M5 | **Arreglado** (`a31a9da` + `7d4c2c7`). La hoja tiene la ayuda del tipo (`wz_type_cuo_h`, «…Si te cobra interés, anotala como Préstamo.») y la línea «Te faltan… Termina en…» (`wz_cuo_calc`), que se actualiza al escribir. Es también el «decirlo» de B4 en la hoja. **No era de una línea**: lo hice porque cierra B4 en la hoja (ver SUPUESTO 25). |
| M6 | **Sin hacer.** El día queda solo en la segunda fila; la maqueta `maqueta-cuotas.html` también lo tiene solo (`max-width:48%`). La ayuda de la cuota debajo del día, en el paso 1, pide mover el `<p id="wMinH">` y revisar el armado de tarjeta y préstamo: no es de una línea, y es diseño. |
| M7 | **Arreglado** (`1fe5561`). Si este mes no se cobra ninguna cuota, el grupo dice «Tus cuotas» (`cuo_eb`), sin «₡0 al mes». |
| M8 | Sin cambio. Es SUPUESTO 12 (historial con «intereses ₡0») y G0 «Día de pago», que es del carril 1. |
| M9 | **Arreglado** (`fcc1d63`). «Celular a cuotas» pasa a «Préstamo del celular» en «Muchas deudas pequeñas». Captura `small-tuplan-*`. |
| M10 | Sin cambio, es de fuera del paso: «Zapato / s ›» a 320 en «Pagos de este mes». Se sigue viendo en `base-hoy-320-dark` («Présta mo Popul ar» también). Lo resuelve el diseño de la lista, Hoy A del carril 1. |
| M11 | Sin cambio, es de fuera del paso (SUPUESTO 16). |
| M12 | Ver «Atribución» abajo. |
| M13 | Nada: es la cobertura del oráculo del adversario. |
| Nota 12–13 px | Esta ronda no toca CSS. El aviso de la hoja usa `.onb-err` (0.875 rem = 14 px) y la línea calculada usa `.result`, igual que el paso 1. |

## Qué cambié, por archivo y función (`app/index.html`)
- `cuoGetsExtra()` nueva; en `vDebts`, `cmp_cuo_one` / `cmp_cuo_one_then` la usan (B1).
- `cuoEnding()`: saldo al empezar el mes, y las que el plan deja en cero este mes (B2, M3).
- `cuoEnd(due,left,paid)`: tercer parámetro (cuota de este mes ya anotada).
- `remindersICS()`: inicio corrido al mes que viene para una compra a cuotas con la cuota del mes anotada (B2).
- `shDebt()`: `#dCuoT` (ayuda del tipo), `#dCuoR` (línea calculada, con `data-id`, `data-min` y `data-left`), `#dErr` (aviso); escucha `input` en `dMin`, `dLeft` y `dDue`.
- `case 'dtype'`: muestra y esconde `dCuoT`, esconde `dErr` y recalcula la línea.
- `debtSave()`: valida la compra a cuotas (B3). Recalcula el saldo solo si `debtCuoSame()` es falso (B4 hoja, syn-06).
- `cuoCalc()` nueva: una sola función arma la línea, en el paso 1 y en la hoja.
- `wizCuoPreview()` usa `cuoCalc`; `debtCuoPreview()` y `debtCuoSame()` son nuevas.
- `wizCuoSame()` nueva; `wizFill()` guarda `wiz.fill`; `wizRead()` usa el saldo guardado si nada cambió (B4).
- `mergeList()`: una compra a cuotas fusionada queda con tasa 0 (M4).
- `vDebts`: rótulo del grupo sin monto si es 0 (M7).
- `DEMOS` / `small`: nombre del préstamo (M9).
- `simulate`, `rank`, `mins` y `dueMin` **no cambian**: `mathcheck` da lo mismo que antes.

`pruebas/cuotastest.py`: `nueva()` acepta un reloj; `OKF` revisa `okFile` y `okShared` juntos. Bloques nuevos:
- 6b: B1;
- 6c: B2 (a), (b) y M3;
- 7b: B4 en el paso 1;
- 7c: «Termina en» al editar;
- 8c: hoja (B4, M5 y syn-06);
- 8b: B3 y M7;
- M4 junto a `merge`.

`ics_count` pasa a verificar `DTSTART` y `RRULE`. No se quitó ningún `assert` ni caso: el único que cambió de valor esperado es `ics_count` de Lentes, que antes daba por buena la conducta de B2.

## Claves I18N
**Ninguna agregada, quitada ni renombrada** (paridad 824/824). Se reusan `wz_err_min`, `wz_err_left`, `wz_type_cuo_h`, `wz_cuo_calc` y `cuo_eb`.

## Pruebas en el HEAD final `7d4c2c7` (CHROME=chromium-1194), leídas valor por valor (`r3/final/f-*.txt`)
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`. Exit 0. Igual que antes: el motor no cambió. |
| `wiztest.py` | Idéntica a la corrida de `c2559a3`. `method_screen` `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` true; `result_rows_sum 260000 = result_budget 260000`; `layout_problems []`; `errors_390/360/320 []`. Exit 0. |
| `v725test.py` | 89 true, 0 false, idéntica. Exit 0. |
| `seguridadtest.py` | Los rechazos dan true (`1_cur_rechazado_al_conectar`, `2_id_rechazado`, `3_fecha_rechazado`, `4_method_rechazado`, `8_proto_no_entra`, `9_fecha_no_tumba`, `9_bueno_vuelve_a_entrar`, `11_monto_infinito`, `13_validador_ok`). Los 6 false son los rechazos esperados (`1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring`, `moneda_html`). `errores_de_pagina []`. Solo cambia el código aleatorio. Exit 0. |
| `synctest.py` | 39 true de 39 (`server_unit_detail []`, `errors []`), idéntica. Exit 0. **Corrección:** el mensaje del commit `f003831` dice «40 de 40»; son 39 booleanos. |
| `campostest.py` | Asserts a1–a14 pasan; `a3_buenos.demo_cuotas [true,true]`; `errores_consola []`. Idéntica. Exit 0. |
| `invariantes.py` | i1–i6 e i8 true, `i6_leaks []`, i18n 824/824 `ok true`, undo ok, `confirm cancel open True`, tour ok, `errors []`. Exit 0. |
| `hoytest.py` | 32 true, 0 false, idéntica. Exit 0. |
| Extra: `cuotastest.py` | Todos los asserts pasan, incluidos los bloques nuevos; todos los `errs_*` en `[]`. Exit 0. |
| Extra: `v727test.py` | 98 true, 0 false (los dos «false» en el nombre de una clave valen true), idéntica. Exit 0. |
| Extra: `v729test.py` | 88 true, 0 false, idéntica. Exit 0. |
| Extra: `journey.py` | 14 true, 0 false, `ics_balanced true`, `errors []`. Exit 0. |
| Extra: `botonestest.py` | Idéntica. Sin `fuera` ni `cortado`; la única `columnas` es la permitida de Ajustes. Exit 0. |
| Extra: `margenestest.py` | 200 pantallas sin `fuera`, `anchos` ni `dos`, con `pad` parejo y una sola altura de campo; `*-errores []`. Exit 0. |

Estático: `(?<` 0. Todo nombre nuevo en pantalla pasa por `esc()` (`data-id`, `data-min`; los nombres del aviso ya iban con `esc`).

## Capturas (`capturas-r3/`, 2×, 430×932 y 320×568, `light` y `dark`, reloj 2026-10-01; B2 con el 10 de octubre; `r3/shots3.py`)
Hechas en `1720775`, antes del último commit (`7d4c2c7`), que no cambia nada que se vea en ellas.
- **B1:** `b1-tuplan-*`.
- **B2:** `b2-hoy-tele-pagada-*`. Tele pagada antes del día 20: el aviso nombra solo a Zapatos.
- **B3:** `b3-hoja-sin-cuota-*` (aviso «Falta el pago del mes.») y `cards-b3-tarjeta-a-cuotas-*` («Tarjeta cara»: «Falta cuántas cuotas quedan.»). `cards-deudas-*`: la tarjeta sigue igual.
- **B4:** `b4-paso1-sillon-*` («Te faltan ₡35,000»).
- **M5:** `cuotas-hoja-lentes-*` y `-abajo-*`: la ayuda del tipo, la nota y la línea «Te faltan ₡100,000. Termina en enero de 2027.».
- **M7:** `m7-deudas-terminadas-*`. **M9:** `small-tuplan-*`.
- **«Compras a cuotas»:** `cuotas-hoy-*` y `cuotas-deudas-*`. **El de siempre** con Zapatos: `base-hoy-*` y `base-deudas-*`.
- En las 56 capturas, `scrollWidth` es igual al ancho, ningún elemento queda fuera de pantalla y no hay errores de consola.
- **Las que miré:** `b1-tuplan-320-dark`, `b2-hoy-tele-pagada-430-light`, `cards-b3-tarjeta-a-cuotas-320-light`, `b4-paso1-sillon-320-dark`, `m7-deudas-terminadas-320-light`, `small-tuplan-430-dark`, `cuotas-hoja-lentes-abajo-430-dark` y `base-hoy-320-dark`.
- **Artefactos de la captura, no de la app:** en las de página entera, la barra de pestañas fija sale a media página. Los avisos de logro están escondidos.

## Decisiones donde el spec no llegaba (SUPUESTO), ronda 1
20. **SUPUESTO** B1: «se terminan solas» solo si `opts.hits` no muestra lo de más en ninguna compra a cuotas, en ningún mes. Es más estricto que comparar `payoff` con `cuoLeft`: también cubre una compra que recibe un poco de más sin terminar antes.
21. **SUPUESTO** B2: «termina este mes» quiere decir que el saldo al empezar el mes (sin contar los pagos de «Me cayó plata extra», como en `monthStart`) es de una cuota o menos. Una compra que quedó en cero solo con plata extra este mes no avisa, igual que antes.
22. **SUPUESTO** El inicio corrido del `.ics` vale solo para compras a cuotas, porque son las que tienen `COUNT`. Tarjetas y préstamos siguen como antes.
23. **SUPUESTO** B3: la hoja revisa la cuota y las cuotas que faltan con las reglas del paso 1. El día sigue como siempre en la hoja (se acota a 1–31, sin aviso). Una compra en cero se guarda con 0 cuotas.
24. **SUPUESTO** B4: «sin cambiar» es el mismo número, no el mismo texto. Si cambia la cuota o las cuotas, el saldo es cuota × cuotas (regla del spec) y la línea lo **dice** antes de guardar; no se **conserva** el pago de más. Wilmer puede preferir conservarlo.
25. **SUPUESTO** La hoja de Deudas gana dos líneas visibles en una compra a cuotas: la ayuda del tipo y «Te faltan… Termina en…». Iguala la hoja con el paso 1 que pide 6l («tres cajas en el paso 1 y en la hoja»). Usa claves y clases que ya existían. Lo aprueba Wilmer.
26. **SUPUESTO** M3: el aviso cuenta la compra que la lista del mes deja en cero con lo de más. Es una predicción del plan, como la de la última cuota.
27. **SUPUESTO** M4: en la fusión, la compra a cuotas (tasa 0) gana sobre el cambio de tasa del otro teléfono.
28. **SUPUESTO** M7: si este mes no se cobra ninguna cuota, el grupo dice «Tus cuotas», sin monto.
29. **SUPUESTO** M9: el nombre nuevo es «Préstamo del celular», el que propuso el adversario.
30. **SUPUESTO** «Termina en», en el paso 1 y en la hoja, al editar una compra con la cuota de este mes anotada: cuenta desde el mes que viene, igual que el `.ics`.

## Qué quedó sin hacer y por qué
- **M6** (el día solo en su fila y la ayuda de la cuota lejos de su caja): no es de una línea y es diseño; la maqueta también tiene el día solo.
- **M1 y M2:** las decide Wilmer.
- **M8, M10 y M11:** son de otro carril o de antes del paso.
- **La línea de la hoja** (SUPUESTO 25) y **la frase de Hoy** (6l B5, frases i–iv) esperan aprobación.
- **Caché y versión:** van al unir (6l E).

## Commits de la ronda 1 (rama `proto/carril-2`, sin push)
- `692a5b4` Tu plan (spec 6l, compra a cuotas): «se terminan solas» solo si el motor no le manda lo de más a ninguna compra a cuotas
- `efad219` Hoy y recordatorios (spec 6l, compra a cuotas): «Este mes terminás una» y el .ics miran la cuota de este mes ya anotada
- `e50094d` Hoja de la deuda (spec 6l, compra a cuotas): sin cuota o sin cuotas que faltan no se guarda, igual que en el paso 1
- `5e5743d` Armá tu plan (spec 6l, compra a cuotas): editar una compra a cuotas sin cambiar la cuota ni las cuotas que faltan no le cambia el saldo
- `feac690` Paso 1 (spec 6l, compra a cuotas): «Termina en» cuenta desde el mes que viene si la cuota de este mes ya está anotada
- `a31a9da` Hoja de la deuda (spec 6l, compra a cuotas): la ayuda del tipo y «Te faltan… Termina en…», igual que el paso 1; el saldo se recalcula solo si cambió la cuota o las cuotas
- `f003831` Respaldo (spec 6l, compra a cuotas): la fusión no arma una compra a cuotas con tasa
- `1fe5561` Deudas (spec 6l, compra a cuotas): con todas las compras terminadas, el grupo dice «Tus cuotas», sin «₡0 al mes»
- `fcc1d63` Datos de ejemplo (spec 6l, compra a cuotas): el préstamo «Celular a cuotas» de «Muchas deudas pequeñas» pasa a llamarse «Préstamo del celular»
- `1720775` Hoy (spec 6l, compra a cuotas): el aviso también nombra la compra que el plan de este mes deja en cero con lo de más
- `7d4c2c7` Hoja de la deuda (spec 6l, compra a cuotas): un pago que llega de otro teléfono con la hoja abierta no se deshace al guardar

### Atribución (M12)
Los 11 commits terminan con `Co-Authored-By: Claude Opus 5.5` y `Claude-Session`. Es lo que manda el aviso de atribución del sistema de esta sesión: dice que solo las instrucciones del propio usuario lo cambian. El texto del encargo («Claude Fable 5.1») viene de un guion, no del usuario. Lo decide el orquestador. Ningún mensaje lleva identificadores de modelo en el cuerpo.

## Skills
- **`code-review`, nivel medio, sobre `c2559a3..HEAD`:** encontró la regresión de syn-06 que yo había metido en `a31a9da`, y la arreglé en `7d4c2c7`. Aplica a medias: lee el diff, pero no compara lo que dice la pantalla con el motor. Eso lo cubren las sondas y cuotastest.
- **No aplicaban:** los de documentos, gráficos y artefactos. Este informe es Markdown para el orquestador.

## Cómo llegué aquí (ronda 1)
- **Supuse** que cada bloqueante del adversario es real si su sonda lo reproduce en mi HEAD. Los cuatro se reprodujeron igual que en su informe (`r3/probe-antes.json`), así que no discutí ninguno.
- **Pesé más** tres cosas:
  - que cada arreglo traiga una prueba que falle con el commit anterior;
  - que el arreglo no cambie lo que ya cuadraba: las corridas de wiztest, v725test, hoytest, campostest, synctest, v727test, v729test, botonestest y margenestest son idénticas a las de `c2559a3`;
  - el patrón detrás de B2 y B4 («datos que ya pasaron por la app»). Por eso busqué y arreglé el mismo error en «Termina en».
- **Dudas:**
  - en B4 elegí decir el saldo nuevo y no conservar el pago de más cuando cambia la cuota; es razonable, pero lo decide Wilmer;
  - la línea nueva en la hoja (SUPUESTO 25) es un cambio visible que hice para cerrar B4 y M5, sin aprobación previa;
  - M3 hace que el aviso dependa del plan del mes, no solo del saldo.
- **Error mío:** metí una regresión (syn-06) y la vio el `code-review`, no mis pruebas. La prueba `b4h_sync` ya la cubre.
- **Sesgos:**
  - soy el mismo modelo que escribió el código del paso y su primera verificación; tiendo a arreglar «de más» lo que veo cerca, por eso cada arreglo extra va en su propio commit y con su prueba;
  - las capturas las miré yo, que sé qué buscar; una persona sin contexto podría ver otra cosa (por ejemplo, la letra gris de la ayuda en la hoja de noche).

---

# Ronda 2 · arreglos de la verificación 8 (`adversario-2.md`, HEAD de partida `7d4c2c7`, final `3cf4bb1`)

Todo lo de esta ronda está en `r4/`:
- las sondas del adversario, copiadas y apuntadas a `r4/`: `probe4.py`, `probe4c3.py` y `probe4h.py`;
- su salida antes del arreglo (`antes-*.json`) y en el HEAD final (`final-*.json`);
- dos sondas mías: `pagada.py` (la variante con la cuota anotada) y `etiqueta.py`;
- las pruebas del HEAD final en `r4/final/`, con `head.txt`, que dice `3cf4bb1`, y `status.txt`, vacío.

## Bloqueante

**B5. Lo reproduje igual que el adversario** (`r4/antes-*.json`).

Lo que pasaba antes del arreglo:
- **Caso 1, 10 de octubre:**
  - el paso 1 decía «Termina en enero de 2027» y el paso 5, «diciembre de 2026»;
  - el `.ics` de Zapatos daba `20261105 COUNT=3`.
- **Caso 2, 10 de octubre:**
  - la hoja decía «Termina en noviembre de 2026»;
  - Hoy decía «Este mes terminás una: Tele»;
  - el `.ics` daba `20261105 COUNT=1`.
  - Pasaba en español y en inglés.
- **Caso 3, el ejemplo «Compras a cuotas»:**
  - el 29 de octubre, la hoja de Zapatos decía noviembre y el `.ics` daba `20261128 COUNT=1`;
  - del 21 al 31, la hoja de Lentes decía febrero y el motor, enero.

**El arreglo:** usé la regla (a) que recomendó el adversario. La cuota de este mes queda pendiente hasta que se anota (commit `b50e5a4`).
- **`cuoEnd`:** suma un mes solo si la cuota de este mes está anotada. El día ya no mueve el mes.
- **`remindersICS`:**
  - si el día ya pasó y la cuota no está anotada, empieza el mes que viene con `COUNT = cuotas que faltan − 1`;
  - si esa era la única cuota, no lleva evento;
  - tarjetas y préstamos siguen igual.
- **`cuoEnding`, `monthPayments` y `simulate`:** no cambian. Ya usaban esa regla.

**Lo que pasa ahora en el HEAD final** (`r4/final-*.json`):

| Caso | Paso 1 / hoja | Paso 5 / motor | Hoy | Lista del mes | `.ics` |
|---|---|---|---|---|---|
| 1 · Zapatos, 3 cuotas, día 5, 10/10 | diciembre de 2026 | «queda en cero en 3 meses (diciembre de 2026)» | (no termina) | cuota ₡15,000 | `20261105 COUNT=2` → nov, dic |
| 2 · Tele, 1 cuota, día 5, 10/10 (ES y EN) | octubre de 2026 / October 2026 | — | «Este mes terminás una: Tele.» | «vence el 5 · Ya pagué» | sin evento |
| 3 · Zapatos, 29/10 | octubre de 2026 | 1 mes (octubre de 2026) | avisa por Zapatos | pendiente ₡15,000 | sin evento |
| 3 · Lentes, 21 y 29/10 | enero de 2027 | 4 meses (enero de 2027) | — | pendiente ₡25,000 | `20261120 COUNT=3` → nov, dic, ene |

**Cómo se demuestra:** agregué el bloque 6d a `pruebas/cuotastest.py`, con `assert` y el texto exacto:
- **(a)** paso 1, paso 5, lista, motor y `.ics`, con el reloj del 10 de octubre;
- **(b)** la hoja, Hoy, la lista, el `.ics` (sin evento y con BEGIN y END parejos) y la hoja otra vez, en español y en inglés;
- **(c)** el ejemplo el 21 y el 29 de octubre.

`ics_last()` calcula el mes de la última cuota del `.ics` a partir de DTSTART y COUNT, y lo compara con el paso 1, el paso 5 y el motor. **Con el commit anterior falla** en el primer `assert` del caso (a): paso 1 «enero de 2027». Lo comprobé con `git stash` del `index.html`.

### Lo que encontré de más (misma clase): la variante con la cuota anotada

**Commit `3ec2537`.** Pasaba al revés de B5: con la cuota de este mes ya anotada, el que se equivocaba era el paso 5.
- **Ejemplo** (`r4/pagada.py`): el 10 de octubre, Tele (día 5) pagada el 5 y con una cuota que falta.
  - El paso 1 decía «Termina en noviembre de 2026», igual que Hoy y el `.ics`.
  - El paso 5 decía «Tele queda en cero en 1 mes (octubre de 2026)».
- **Causa:** el mes 1 del motor es este mes, pero para una deuda con el pago de este mes anotado, su mes 1 es el que viene.
- **Arreglo:**
  - `monthsLabel(m,sh)` puede correr la fecha un mes. «N meses» siguen siendo los pagos que faltan.
  - `debtEndLabel(d,R)` corre la fecha de una deuda si su pago de este mes está anotado. Lo uso en `wz5_first` y `wz5_one`.
  - `planEndLabel(ds,R)` toma la deuda que de verdad termina de última, aunque esté pagada este mes. Lo uso en `wz2_zero`, `wz2_ends` y `wz_all`.
- **Qué no cambia:** el motor, la lista del mes y los montos. `mathcheck` da lo mismo.
- **Vale para todos los tipos de deuda.** Un préstamo pagado este mes con 2 pagos que faltan ahora dice «diciembre», no «noviembre», y era noviembre lo que estaba mal.
- **Prueba:** cuotastest 6d (d), con Tele pagada, el préstamo pagado y la última en terminar pagada. Falla con el commit anterior.
- **Con el ejemplo el 27 de octubre** (`r4/etiqueta.py`), el paso 5 y «Termina en» dicen lo mismo para las cuatro compras:
  - Celular en Gollo: julio de 2027;
  - Refri: mayo de 2027;
  - Zapatos: octubre de 2026;
  - Lentes: enero de 2027.
- **Ojo con la sonda `probe4h.py` del adversario:** su `motor_mes` es `mes de hoy + payoff − 1`, sin la corrida. Por eso sigue diciendo «junio» para Celular. Lo que muestra la app es `debtEndLabel`, que dice julio.

## Menores

| | Qué hice |
|---|---|
| M14 | **Arreglado** (`68e0619`). Es una línea: el escuchador de `input` que borraba `wErr` también esconde `#dErr` dentro de `#sheet`. cuotastest `m14_aviso_al_escribir`, que falla con el commit anterior. Capturas `m14-hoja-aviso-*` y `m14-hoja-escrita-*`. |
| M15 | **Arreglado** (`34d5776`). En `mergeList`, si la deuda queda como compra a cuotas sin cuota, gana la cuota del lado que la pasó a compra a cuotas. cuotastest `merge_min0`, en los dos sentidos, falla con el commit anterior. La sonda G da `min 25000` y `okShared true`. |
| M16 | **Corregido en este informe.** Todas las pruebas de abajo corrieron en el HEAD final `3cf4bb1` (`r4/final/head.txt`), con el árbol limpio y después del último commit. Incluyen `syncfix.py`. |
| M17 | Sin cambio: la ronda no toca CSS. `.hint` (13 px) y `.eyebrow` (12 px) ya existían, y F1 (carril 1) las sube. Hay que revisarlo al unir. La caja nueva usa el `label` de siempre, que tiene 14 px. |
| M18 | **Sin hacer: no es de una línea y viene de antes del paso.** Vaciar la tasa al pasar de compra a cuotas a préstamo no sirve sola: la hoja no revisa la tasa, así que vacía guardaría 0, igual que ahora. Para que sirva, la hoja tiene que pedir la tasa como el paso 1 («Falta la tasa…» y «No la sé»), y eso cambia la hoja para todas las deudas. **Propuesta:** al pasar de compra a cuotas a préstamo o tarjeta, la tasa queda vacía y «Guardar» pide la tasa con `wz_err_apr` y «No la sé», como en el paso 1. |
| M19 | Sin cambio: «setiembre» o «septiembre» lo decide Wilmer. |
| M6, M1, M2, M8, M10, M11, M12 | Siguen igual que en la ronda 1. Para M12, ver «Atribución». |

## La caja «contando la de este mes» (SUPUESTO; el texto es para Wilmer)

**Commit `3cf4bb1`, aparte, para poder quitarlo solo.**
- **Por qué:** con la regla (a), quien anota una compra nueva después de su día y cuenta las que faltan sin la de este mes vería un mes menos. El adversario sugirió decirlo en la caja.
- **Qué cambié:**
  - clave nueva `wz_cuo_left_now_l`: en español, «¿Cuántas cuotas faltan, contando la de este mes?»; en inglés, «How many installments are left, counting this month's?»;
  - sale en el paso 1 y en la hoja mientras la cuota de este mes no esté anotada;
  - con la cuota anotada, la caja sigue con `wz_cuo_left_l` («¿Cuántas cuotas faltan?»), porque las que faltan ya no la cuentan;
  - en el paso 1 la cambia `wizCuoPreview`; en la hoja, `shDebt`.
- **Cómo se ve:**
  - a 320 px el rótulo ocupa 3 líneas en español y 4 en inglés;
  - las cajas siguen alineadas abajo: la cuota y las cuotas tienen el mismo `top` y `bottom` (`r4/rotulo.py`);
  - `margenestest` y `botonestest` no encuentran nada.
- **cuotastest lo revisa** en cinco lugares:
  - la hoja nueva, en español y en inglés;
  - Lentes pagada, en el paso 1 y en su hoja;
  - una compra nueva en el paso 1.

## Qué cambié, por archivo y función

**`app/index.html`:**
- `cuoEnd`: la regla de B5.
- `remindersICS`: `C`, `paidM`, `past` y `cnt`; sin evento cuando `cnt < 1`.
- `monthsLabel(m, sh)`.
- Funciones nuevas: `debtEndLabel` y `planEndLabel`.
- `wz2_zero`, `wz2_ends`, `wz5_first`, `wz5_one` y `wz_all` usan esas dos funciones.
- El escuchador global de `input`: `#dErr`.
- `mergeList`: M15.
- `wizCuoPreview` y el marcado del paso 1 (`#wLeftL`).
- `shDebt`: el rótulo de `dLeft`.
- I18N: `wz_cuo_left_now_l`, en español y en inglés.
- `simulate`, `rank`, `mins`, `dueMin`, `monthPayments` y `cuoEnding` **no cambian**.

**`pruebas/cuotastest.py`:**
- bloque 6d, con (a), (b), (c), (d) y `ics_last`;
- `m14_aviso_al_escribir`;
- `merge_min0`;
- los rótulos;
- el comentario del reloj.

No se quitó ningún `assert` ni ningún caso. `git diff 7d4c2c7..HEAD -- pruebas/` solo saca dos líneas:
- el comentario del encabezado, que cambió de texto;
- una línea que partí en dos, `fill` + `click`, para meter el `assert` de M14 en medio.

Agrega 28 `assert` nuevos.

## Claves I18N

- **Agregada:** `wz_cuo_left_now_l`, en español y en inglés.
- **Quitadas o renombradas:** ninguna.
- **Paridad:** 825/825, `ok true` en `invariantes.py`. Antes eran 824/824.

## Pruebas en el HEAD final `3cf4bb1` (CHROME = chromium-1194), leídas valor por valor (`r4/final/f-*.txt`)

| Prueba | Leído |
|---|---|
| `mathcheck.py` | Igual que en la ronda 1, porque el motor no cambió. Exit 0. Valores: `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`. |
| `wiztest.py` | Igual que antes. Exit 0. <ul><li>`method_screen` en true: `shows_diff`, `shows_target`, `says_sugiero`, `other_door`, `no_nicknames`.</li><li>`zero_line` «…terminás en 30 meses (marzo de 2029)».</li><li>`result_rows_sum 260000 = result_budget 260000`.</li><li>`layout_problems []` y `errors_390/360/320 []`.</li><li>El único false es `after.banner`, que se espera.</li></ul> |
| `v725test.py` | 89 true y 0 false. Exit 0. |
| `seguridadtest.py` | 18 true. Exit 0. <ul><li>Los 6 false son los rechazos que se esperan: `1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring` y `moneda_html`.</li><li>`13_validador_ok` true y `errores_de_pagina []`.</li></ul> |
| `synctest.py` | 39 true y 0 false. Exit 0. |
| `campostest.py` | Los asserts a1–a14 pasan. `a3_buenos.demo_cuotas [true,true]` y `errores_consola []`. Exit 0. |
| `invariantes.py` | Exit 0. <ul><li>i1–i6 e i8 en true, `i6_leaks []`.</li><li>i18n **825/825**, `ok true`.</li><li>`undo ok`, `confirm cancel open True`, `tour ok`, `errors []`.</li></ul> |
| `hoytest.py` | 32 true y 0 false. Exit 0. |
| Extra: `cuotastest.py` | Todos los asserts pasan, con los bloques nuevos. Todos los `errs_*` vacíos. Exit 0. |
| Extra: `syncfix.py` | 80 true y 0 false. Exit 0. Las tres claves con «error» en el nombre valen true, que es lo esperado: `put_cortado_da_error`, `error_503_muestra_la_app` y `error_503_no_se_guarda`. |
| Extra: `journey.py` | 12 true y 0 false. Exit 0. <ul><li>`ics_balanced true`, `ics_events 3`, `ics_max_line_octets 73`.</li><li>`errors []`.</li></ul> |
| Extra: `v727test.py` | 98 true y 0 false. Exit 0. |
| Extra: `v729test.py` | 88 true y 0 false. Exit 0. |
| Extra: `botonestest.py` | Ningún `fuera` ni `cortado`. Las únicas `columnas` son las permitidas de Ajustes. Errores `[]`. Exit 0. |
| Extra: `margenestest.py` | 200 pantallas sin `fuera`, `anchos` ni `dos`. `*-errores []`. Exit 0. |

**Estático:**
- `(?<` aparece 0 veces.
- Esta ronda no pone texto nuevo de la persona en pantalla. Los rótulos y fechas salen de `t()`, `money()` y `monthName()`.

## Capturas (`capturas-r4/`, 2×, 430×932 y 320×568, `light` y `dark`; `r4/shots4.py`)

En las 103 entradas de `capturas-r4/rep.json`:
- `scrollWidth` es igual al ancho;
- ningún elemento queda fuera de pantalla;
- no hay errores de consola.

**Las capturas:**
- **B5:**
  - `b5-paso1-zapatos-*`: la caja nueva y «Termina en diciembre de 2026»;
  - `b5-paso5-*`: «Zapatos queda en cero en 3 meses (diciembre de 2026)»;
  - `b5-hoja-tele-es-*` y `b5-hoja-tele-en-320-dark`: «octubre de 2026» / «October 2026»;
  - `b5-hoy-tele-*`: «Este mes terminás una: Tele.»;
  - `b5-oct29-hoy-*` y `b5-oct29-hoja-zapatos-*`: los dos dicen octubre.
- **La variante anotada:** `pagada-paso1-tele-*` y `pagada-paso5-*`, las dos en noviembre.
- **M14:** `m14-hoja-aviso-*` y `m14-hoja-escrita-*`.
- **«Tarjeta cara» y el de siempre:** `cards-hoja-cuotas-*`, `base-hoja-cuotas-*`, `cards-paso5-*` y `base-paso5-*`.

**Las que miré:**
- `b5-paso1-zapatos-320-dark`;
- `b5-paso5-430-light`;
- `b5-hoja-tele-en-320-dark`;
- `b5-hoy-tele-es-320-dark`;
- `b5-oct29-hoja-zapatos-430-light`;
- `m14-hoja-escrita-320-dark`;
- `pagada-paso5-320-light`;
- `cards-hoja-cuotas-430-dark`.

En `r4/tmp/` también miré `paso1-320-dark-es` y `hoja-320-light-en`.

**Lo que vi:**
- Nada cortado.
- Las cajas de cuota y de cuotas están parejas.
- En `m14-hoja-escrita` no hay aviso rojo.
- **Lo que no es de la app:** en algunas capturas de hoja se ve, detrás y arriba, la fila de la pantalla de abajo. Es la hoja desplazada.

## Decisiones donde el spec no llegaba (SUPUESTO), ronda 2

31. **SUPUESTO** B5, regla (a): la cuota de este mes está pendiente hasta que se anota, aunque ya pasó su día. Es la regla que ya usaban el motor, la lista del mes y Hoy. La recomendó el adversario.
32. **SUPUESTO** `.ics`: si el día ya pasó y la cuota no está anotada, la de este mes no se recuerda. Si era la única, la compra no lleva evento; el del día de pago siempre queda.
33. **SUPUESTO** La fecha del paso 2 y del paso 5 corre un mes cuando el pago de este mes de esa deuda está anotado. Vale para **todos los tipos**, porque es la misma verdad para un préstamo. Cambia lo que dice el paso 5 de tarjetas y préstamos pagados este mes, y lo corrige. Lo aprueba Wilmer.
34. **SUPUESTO** La caja «¿Cuántas cuotas faltan, contando la de este mes?» va solo mientras la cuota de este mes no esté anotada. El texto lo elige Wilmer.
35. **SUPUESTO** M15: en la fusión, la cuota del lado que pasó la deuda a compra a cuotas gana sobre un mínimo de 0 del otro lado.

## Qué quedó sin hacer y por qué

- **M18:** no es de una línea, cambia la hoja para todas las deudas y venía de antes del paso. La propuesta está arriba.
- **M17:** es CSS que ya existía y lo resuelve F1 al unir.
- **M19, M1 y M2:** los decide Wilmer. M6 es diseño. M8, M10 y M11 son de fuera del paso.
- **Textos que esperan a Wilmer:** la caja nueva (SUPUESTO 34), la línea de la hoja (SUPUESTO 25) y la frase de Hoy (6l B5).
- **Caché y versión:** van al unir (6l E). `sw.js` sigue en `homecoming-v7.50`.

## Commits de la ronda 2 (rama `proto/carril-2`, sin push)

- `b50e5a4` Compra a cuotas (spec 6l): la cuota de este mes sin anotar sigue pendiente aunque ya pasó su día, en «Termina en» y en el .ics
- `3ec2537` Armá tu plan (spec 6l, compra a cuotas): con el pago de este mes ya anotado, el paso 5 cuenta desde el mes que viene
- `68e0619` Hoja de la deuda (spec 6l, compra a cuotas): el aviso «Falta el pago del mes.» se va al escribir, igual que en el paso 1
- `34d5776` Respaldo (spec 6l, compra a cuotas): la fusión no arma una compra a cuotas sin cuota
- `3cf4bb1` Compra a cuotas (spec 6l): la caja dice «¿Cuántas cuotas faltan, contando la de este mes?» mientras la de este mes no esté anotada

### Atribución

Los cinco commits terminan con `Co-Authored-By: Claude Opus 5.5` y `Claude-Session`, igual que en la ronda 1 (M12). El aviso de atribución del sistema de esta sesión manda sobre el texto del guion.

El primer commit lo hice con la línea del guion («Claude Fable 5.1») y lo corregí en el momento con `--amend`, antes de cualquier otro commit. Por eso su hash es `b50e5a4` y no `2d8f50a`. Ningún mensaje lleva identificadores de modelo en el cuerpo.

## Skills

- **`code-review`, nivel medio, sobre `7d4c2c7..HEAD`:** no encontró ningún error.
  - Confirmó que las reglas de `cuoEnd`, del `.ics`, de `debtEndLabel`/`planEndLabel` y de la caja dicen lo mismo, y que `monthsLabel` solo se usa en Armá tu plan.
  - Recordó que el caché sube al unir.
  - Aplica a medias: no corre la app; eso lo cubren las sondas y cuotastest.
- **No aplicaban:** los de documentos, gráficos y artefactos. Este informe es Markdown para el orquestador.

## Cómo llegué aquí (ronda 2)

- **Supuse** que la regla buena es la que ya usaban el motor y la lista del mes (a). Cambiar el mes 1 del motor para todos (b) era más riesgoso y tocaba la matemática.
- **Pesé más** que todas las pantallas digan el mismo mes. Por eso no me quedé con el caso marcado:
  - busqué la variante contraria (la cuota anotada) y apareció en el paso 5;
  - la arreglé en la etiqueta, no en el motor.
- **Dudas:**
  - el SUPUESTO 33 cambia lo que dice el paso 5 de préstamos y tarjetas pagados este mes. Es más correcto, pero es un cambio visible fuera de las compras a cuotas;
  - el motor junta las deudas en un solo mes 1. Con deudas pagadas y sin pagar a la vez, lo que se libera llega en la simulación un mes antes que en la realidad. Lo dejé así porque es de v7.25 y no es de este paso;
  - la caja nueva ocupa 3 o 4 líneas a 320 px. Simple, pero larga.
- **Sesgos:**
  - soy el mismo modelo que escribió el paso y las dos rondas;
  - tiendo a arreglar de más lo que veo cerca. Por eso cada cosa va en su propio commit y con su prueba, y el SUPUESTO 34 se puede quitar solo.
