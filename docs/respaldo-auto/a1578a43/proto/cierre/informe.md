# Cierre del prototipo «simplificar» (spec 6l) · informe del constructor

- Worktree: `/home/user/Homecoming/.claude/worktrees/union`, rama `proto/union`.
- HEAD al empezar: `bdb94fb`. HEAD al terminar: `2d409ae`. `git status` limpio. Sin push.
- No subí versión ni caché (`app/sw.js`): el spec 6l E los pone después de la unión, igual que dice UNION.md.
- No toqué el spec: son arreglos para que las pantallas digan lo mismo, no decisiones nuevas. Lo que convendría anotar en 6l está en «Para el orquestador».
- Todo lo que corrí está en esta carpeta (`scratchpad/proto/cierre/`). Las copias para comparar con la versión anterior están en `antes/` (`bdb94fb`), `antes-787429d/`, `antes-eab1ffc/` y `antes-bac5a03/`.

## Resultado por punto

| # | Punto | Reproducido en `bdb94fb` | Qué hice | Commit |
|---|---|---|---|---|
| 1 | B6 «Terminás todo» un mes tarde | Sí, en 4 casos | `planEndLabel` se salta las deudas sin saldo | `787429d` |
| 2 | B7 última cuota a medias | Sí, en español e inglés | `cuoEnding`: con la cuota del mes anotada y saldo, no termina este mes | `eab1ffc` |
| 3 | M18 «van solas… hasta que terminan» | **No: ya estaba arreglado en HEAD** (`2e2491a` y `692a5b4`, que llegaron con la unión) | Lo verifiqué con el oráculo del adversario. 0 frases falsas | sin commit |
| 4 | B8 préstamo en su última cuota | **No: sigue cerrado** | Lo verifiqué con el caso exacto del adversario, con los botones | sin commit |
| 5 | Inglés «due on the 5» | Sí | `ordDay(d.due)` en las dos filas de «Your debts» | `15e1df0` |
| 6 | `campostest` a12 bajo carga | Sí, con la CPU frenada 6 veces | Los consejos se dan por vistos en a12. No quité ningún assert | `bac5a03` |
| 7 | «Recordármelo en el calendario ›» con la única deuda en ₡0 | Sí | La puerta sale solo si queda una deuda con saldo | `2d409ae` |

Cada commit lleva su prueba nueva. Comprobé que **cada prueba nueva falla con la versión anterior y pasa con esta**.

### 1 · B6 (`787429d`)

**Reproducción.** `repro-1.py` corre con el reloj del 10 de octubre. Los resultados quedaron en `repro-1-antes.json` y `repro-1-despues.json`.

| Caso | Antes | Después |
|---|---|---|
| `cero_mas_dos` (compra a cuotas en ₡0, pagada el 5, y dos que terminan este mes) | Paso 2: «terminás en 1 mes (noviembre de 2026)». Paso 5: «Tele queda en cero en 1 mes (octubre…)» y debajo «Terminás todo en 1 mes (noviembre…)» | octubre en las tres frases |
| `cero_mas_una` (con una sola compra viva) | paso 2 en noviembre | octubre |
| `tarjeta_cero` | noviembre | octubre |
| `prestamo_cero` | noviembre | octubre |

Los dos controles no cambian:
- sin deuda en cero, todo dice octubre;
- con el pago anotado y saldo, todo dice noviembre (SUPUESTO 33).

**Causa.** Una deuda en ₡0 entra al motor con `payoff 1`. Si tiene su pago del mes anotado, `p+1 > R.months` y la fecha corre un mes.

**Arreglo.** En `planEndLabel` agregué `d.balance>.005` a la condición.

**Pruebas (regla 10, en el mismo commit):**
- **`mathcheck.py`** compara la fecha de «Terminás todo» con una cuenta aparte, escrita en Python a partir de `sim()`. La regla de esa cuenta: el mes de la última deuda con saldo, más un mes si su pago de este mes está anotado.
  - Son 288 escenarios con deudas en cero, deudas que terminan este mes y pagos anotados al azar. En 54 se da el caso de B6.
  - Con `bdb94fb` da `plan_end_mismatches 16`: dice «1 mes (noviembre de 2026)» donde tocaba octubre. Con esta versión da 0.
- **`cuotastest` 6d (e)** tiene los 4 casos y el control, con el texto exacto del paso 2 y del paso 5. Con `bdb94fb` falla en `b6_cuotas_cero` (`b6-cuotastest-antes.txt`).

**Oráculo de fechas del adversario** (`fechas.py`, copia de `cuotas/adv5`): 5.200 escenarios en 7 fechas.
- Con `bdb94fb` aparece `plan_fin_distinto`.
- Después del arreglo da 0 (`fechas-despues.txt` y `fechas-final.txt`).

### 2 · B7 (`eab1ffc`)

**Reproducción.** `repro-2.py` usa el ejemplo «Compras a cuotas» con el reloj del 15 de octubre. Se paga Zapatos con ₡7,500 de ₡15,000. Los resultados quedaron en `repro-2-antes.json` y `repro-2-despues.json`.

| Pantalla | Antes, con la mitad pagada | Después, con la mitad pagada |
|---|---|---|
| Hoy | «Este mes terminás una: Zapatos. Desde noviembre…» | sin aviso |
| Hoja | «Te faltan ₡7,500. Termina en noviembre de 2026.» | igual |
| .ics | `DTSTART 20261128 COUNT=1` | igual |
| Motor y paso 5 | «1 mes (noviembre de 2026)» | igual |

- En inglés pasa lo mismo: antes, «This month you finish one» frente a «It ends in November 2026».
- **Al anotar la otra mitad**, Zapatos queda en ₡0 y Hoy avisa este mes, como antes.
- **El 3 de noviembre, sin la otra mitad,** todo dice noviembre y Hoy avisa «Desde diciembre…».

**Arreglo.** En `cuoEnding`, `if(reg.length)return false;` va después del caso en cero. Quedó equivalente a la propuesta del adversario (`reg.length&&d.balance>.005 → false`), porque el caso en cero se resuelve antes.
- Con eso, la suma `reg.reduce(...)` ya no hacía nada, así que la quité: `cents(d.balance)<=d.min`.
- B2 sigue igual: si se anota la cuota del penúltimo mes, Hoy no avisa.

**Prueba.** `cuotastest` 6d (f) cubre la mitad (en español y en inglés), la otra mitad y noviembre. Revisa Hoy, la hoja, el .ics, el motor y el paso 5.
- Con `787429d` (B6 ya arreglado, B7 no) falla en `b7_media_es`, porque Hoy nombra a Zapatos (`b7-cuotastest-antes.txt`).
- El oráculo de fechas da `aviso_sin_terminar` 0. Con `bdb94fb` daba al menos 4 por semilla y fecha; el oráculo guarda como máximo 4 ejemplos por clave.

### 3 · M18 (sin cambio de código)

**HEAD ya trae el arreglo.** Llegó con la unión desde el carril 2:
- `2e2491a` cambió `plan_snow_cuo` a «…esas van solas, con su cuota, **mientras te quede una deuda con intereses**» (EN «…while you still have a debt that charges interest»);
- `692a5b4` deja `cmp_cuo_one` («se terminan solas») solo cuando el motor no le manda lo de más a ninguna compra a cuotas. Si se la manda, usa `cmp_cuo_one_then` («…y después a la compra a cuotas más pequeña que te quede»).

El texto viejo «hasta que terminan» ya no está en el diccionario.

**Cómo lo verifiqué.**
- **El oráculo.** Partí de `oracle6.js` del adversario (`f4-camino-c/adv6`) y lo actualicé a los textos de HEAD en `oracle-m18.js`. Lo corre `repro-3.py`, con los mismos generadores y semillas, en español y en inglés.
- **Qué cuenta como falso** (`M18_solas_false`, BAD): que una compra a cuotas reciba plata de más en un mes que **termina** con una deuda con intereses todavía viva.
- **Las otras frases** de Tu plan con compras a cuotas también se revisan contra el motor: `cmp_cuo_one`, `cmp_cuo_one_then`, `plan_cuo_one` y `cmp_cuo_none`.

**Resultado**, igual en `bdb94fb` y en `2d409ae` (`repro-3-antes.txt` y `repro-3-despues.txt`):
- **BAD {} en los 12 grupos.**
  - zerocuo: 500 pantallas con la frase;
  - mix: 500;
  - zero: 188;
  - six: 124;
  - last: 392;
  - en inglés: 250, 166 y 150.
  - `simcheck_bad 0`. Sin errores de consola.
- **Cuántas veces la frase vieja habría sido falsa** (`frase_vieja_hasta_que_terminan_seria_falsa`), lo que el adversario midió:
  - zerocuo: 198 de 500 (el adversario contó 193);
  - mix: 110 de 500 (él, 107);
  - zero: 55 de 188 (él, 55);
  - six: 17 de 124 (él, 16).
- **El caso borde (FLAG, no BAD):** el mes en que la última deuda con intereses termina, lo que sobra ese mismo mes ya pasa a una compra a cuotas. En zerocuo son 96 pantallas; en 5 de ellas, eso pasa en el mes 1.
  - En todos los casos la deuda con intereses queda en ₡0 ese mes, así que la frase («mientras te quede») sigue siendo cierta.
  - Lo dejo dicho por si Wilmer prefiere otra palabra.
- **Una falla del oráculo, no de la app.** Mi primera corrida dio `d_cmp_none_not_smallest` 526 en last y 18 en allzero. Eso pasó porque el chequeo comparaba contra deudas que su propio pago ya dejaba en ₡0. Lo corregí: la comparación es solo entre las que siguen vivas. Después dio 0. Está explicado en un comentario dentro de `oracle-m18.js`.

### 4 · B8 (sin cambio de código)

Corrí `repro-4.py`, que es `b8.py` del adversario con la app de la unión. Anota con los botones desde el paso 1:
- Préstamo del carro: ₡45,000 al 18 %, cuota ₡50,000.
- Zapatos: ₡15,000 × 3.
- Tele: ₡20,000 × 10.
- ₡20,000 de más.

**Deudas** (`repro-4-despues.json`; antes igual):
- Tu plan: «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera ₡80,675 al mes para Tele.»
- La comparación: «Tus compras a cuotas no cobran intereses: los dos órdenes dan lo mismo y lo de más va a la más pequeña.»
- La fila de Zapatos: «cuota ₡15,000 + ₡20,000».
- El motor, mes a mes: `[[Zapatos],[Tele],[Tele]]`.

**Ya no dice** «sin contar las compras a cuotas» ni «van solas». Lo mismo con la mamá al 0 % (L2) y en inglés.

**`cuotastest`** `b8_snowball`, `b8_avalanche` y `b8_mama` pasan con el texto exacto.

### 5 · Inglés con ordinal (`15e1df0`)

**Reproducción.** `repro-5.py` usa «Muchas deudas pequeñas» y «Compras a cuotas» en inglés.
- Antes, «Your debts» decía «due on the 5», «due on the 10»…, mientras Tu plan decía «due on the 5th».
- Pasaba también en las filas de compras a cuotas: «₡15,000 a month · 1 left · due on the 28».

**Arreglo.** `t('due_day',{day:ordDay(d.due)})` en las dos filas. `ordDay` ya pasa por `esc()` (regla 6) y en español devuelve el número solo. No hay claves nuevas.

**Después:** «due on the 1st / 2nd / 3rd / 11th / 12th / 13th / 21st / 22nd / 23rd / 31st». El español no cambia: «toca pagar el 5».

**Prueba.** `v727test` `debt_rows_ordinal_en` usa diez deudas con esos días, una de ellas compra a cuotas. Con `eab1ffc` falla (`ord-v727-antes.txt`).

### 6 · `campostest` a12 (`bac5a03`)

**Reproducción.** `repro-6.py` repite los pasos de a12 con la CPU de la página frenada 6 veces (CDP `Emulation.setCPUThrottlingRate`).
- Con a12 como estaba, falla 3 de 3: `Page.click` se agota y el recorrido queda abierto.
- Con los consejos dados por vistos, pasa 3 de 3.
- Sin frenar la CPU, pasan las dos variantes (`repro-6-sin-carga.json`).

**Arreglo.** En a12: `S.tips={debts:true,money:true,progress:true}` antes de abrir Tu plata, como `wiztest` en `579a08d`. No quité ningún assert ni ningún paso.

**Comprobado con la misma prueba, frenada 6 veces.** Hice una copia con el freno metido en `nueva()`, en `antes-eab1ffc/pruebas/campostest-*-throttle.py`:
- la versión anterior se cae 2 de 2 con «tour-block intercepts pointer events» y «Lo que te queda»;
- esta pasa 2 de 2 con los mismos valores: antes `["ess"]`, con el ahorro `fund0`–`fund3`, y al deshacer y al recargar `["ess"]`.

### 7 · La puerta del recordatorio con la deuda en ₡0 (`2d409ae`)

**Reproducción.** `repro-7.py` usa una sola deuda de ₡150,000 que se paga entera desde Hoy, en español y en inglés.
- **Antes:** la tarjeta decía «Todo lo de este mes está pagado · Recordármelo en el calendario ›». Al tocarla no bajaba ningún archivo y salía «Primero anotá tus deudas.».
- **Después:** la puerta no sale.

Los controles no cambian:
- pendiente: la puerta sigue;
- pagada con saldo: la puerta sigue y baja `homecoming-recordatorios.ics`.

**Arreglo.** `mp.length===1&&live` en `listDoor`, como propuso el adversario de Hoy A.

**Prueba.** `hoytest` `one_debt_zero_no_reminder`. Con `bac5a03` falla (`door-hoytest-antes.txt`).

**Capturas** (`cap-hoy-una-*.png`, 2×): la tarjeta en ₡0 a 320 de noche y con saldo a 390 de día. Las miré: la tarjeta queda entera, sin hueco abajo, y no se sale nada.

## Pruebas pedidas, en `2d409ae`, leídas valor por valor

CHROME = chromium-1194. Las corrí una por una, sin otras pruebas a la vez. Las salidas están en `t/`: `head.txt` = `2d409ae`, `status.txt` vacío y `resumen.txt` con los códigos de salida.

**`mathcheck.py`** · exit 0.
- Valores: `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`.
- Nuevo: `plan_end_scenarios 288`, `plan_end_mismatches 0`, `plan_end_zero_paid_ends_this_month 54`.

**`cuotastest.py`** · exit 0 (118 s). Todos los `assert` pasan.
- 139 claves, 0 `false`, y los 23 `errs_*` vacíos.
- `b6_*`: octubre en los 4 casos y noviembre en el control.
- `b7_media_es` y `b7_media_en`: Hoy vacío y noviembre en todas las demás pantallas. `b7_entera`: aviso. `b7_noviembre`: aviso con «Desde diciembre».
- `b8_*`, `m18_then`, `m18_two`, `m18_then_en`, `b1_*` y `plan_order`/`cmp` del ejemplo traen el texto que espera la prueba.

**`wiztest.py`** · exit 0.
- 27 claves. El único `false` es `after.banner`, que viene de la base y está documentado. En `wizard_debts` hay además `false` que son las marcas de «no sé la tasa».
- `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`; `recommended snowball`.
- `result_rows_sum 260000 = result_budget 260000`.
- `errors_390`, `errors_360`, `errors_320` y `layout_problems` vacíos.

**`hoytest.py`** · exit 0. 55 claves (53 más las 2 nuevas), 0 `false`, todos los `errors_*` vacíos. `one_debt_zero_no_reminder true`.

**`v725test.py`** · exit 0. 118 claves, 0 `false`, todos los `errors_*` vacíos. `hours_match` y `inv1_ok` en `true`.

**`v727test.py`** · exit 0.
- 122 claves (120 más las 2 nuevas), 0 `false`, todos los `errors_*` vacíos.
- `debt_rows_ordinal_en true` y `method_sheet_words 70`.
- `b3_sweep nbad 0` y `b4_sweep`, `b4_sweep_mix` y `b4_sweep_zero` con `nbad 0`.

**`campostest.py`** · exit 0. `errores_consola []`.
- `a12`: antes `["ess"]`, con el ahorro `fund0`–`fund3`, y al deshacer y al recargar `["ess"]`.
- Los únicos `false` son los esperados, los mismos de UNION.md:
  - los `okShared` de los 7 `a3_malos`;
  - los 4 `a5.*.malo`;
  - `a11.dice_ya_anotaste`.

**`invariantes.py`** · exit 0.
- i1–i6 e i8 en `true`, `i6_leaks []`.
- i18n 851/851, `ok true`.
- Deshacer ok (6→5, 9,200,000), confirmación con `open True` y recorrido con `hidden False`. `errors []`.

**Chequeo estático** (`check.sh`, después de cada cambio): `node --check` del script pasa, `(?<` aparece 0 veces y no hay marcadores de conflicto. No hay claves I18N nuevas, así que la paridad sigue en 851/851.

**`code-review`** (skill), nivel bajo, sobre `bdb94fb..HEAD`: «(none)».

## Commits (rama `proto/union`)

1. `787429d` Armá tu plan (spec 6l, compra a cuotas): una deuda que ya quedó en cero este mes no corre un mes «Terminás todo» ni la línea del paso 2. Cambia `app/index.html`, `pruebas/cuotastest.py` y `pruebas/mathcheck.py`.
2. `eab1ffc` Hoy (spec 6l, compra a cuotas): con la última cuota pagada a medias no dice «Este mes terminás una»; dice el mismo mes que la hoja, el .ics y el paso 5. Cambia `app/index.html` y `pruebas/cuotastest.py`.
3. `15e1df0` Deudas en inglés: la fila de «Your debts» dice «due on the 5th», con ordinal, como Tu plan, la lista del mes y la hoja. Cambia `app/index.html` y `pruebas/v727test.py`.
4. `bac5a03` Prueba campostest a12: los consejos de cada pestaña se dan por vistos, para que el de Tu plata no ataje un clic cuando la máquina va lenta. Cambia `pruebas/campostest.py`.
5. `2d409ae` Hoy A (spec 6l, F4): con la única deuda ya en ₡0, «Todo lo de este mes está pagado» no lleva «Recordármelo en el calendario ›». Cambia `app/index.html` y `pruebas/hoytest.py`.

## Para el orquestador

- **M18 y B8 no necesitaron commit.** Si el encargo esperaba un cambio de texto para M18, ya está en HEAD desde el carril 2. No toqué la frase.
- **El spec 6l no dice nada de estos cinco arreglos.** Anotarlo es decisión tuya o de Wilmer. Son tres cosas:
  - **B6 y B7** ajustan la regla «la cuota del mes cuenta cuando se anota» (SUPUESTOS 31–33 del paso de cuotas): una deuda en ₡0 terminó este mes, y un pago a medias deja el resto para el mes que viene.
  - **El punto 7** cambia el SUPUESTO 1 de Hoy A: con la única deuda en ₡0 no hay puerta.
  - **El ordinal** es una corrección de inglés.
- **Lo que vi y no toqué, porque está fuera del encargo:**
  - **El paso 5 con pago a medias.** Dice «Ahí los ₡7,500 que le pagabas pasan a Tarjeta Credix». Es el monto de lo pagado este mes, no la cuota. Es de la misma familia que M22 del adversario de cuotas, y viene de v7.25.
  - **`debtEndLabel` de una deuda en ₡0** con su pago anotado da el mes que viene. No se ve en ninguna pantalla, porque `firstToFall` solo toma deudas con saldo, pero es la misma trampa que B6 si alguien lo usa después.
  - **`hoytest` `reel_light`** da `{"reels":0}`, igual que en la unión (`union/t2`). La prueba pasa porque `reel_aligned_light` sigue en `true`.
- **Lo que espera a Wilmer** según UNION.md quedó sin tocar: M1 y M2 de Camino C, las variantes «Después de X…», `brk_debts`, las horas en el historial y en «Ya pagué», y «Más abajo» a 320.

## Skills

- **`code-review`:** lo usé en nivel bajo sobre el rango. Aplica a medias: devolvió «(none)», pero no corre la app ni cruza pantallas. Por eso cada punto tiene su reproducción y su prueba que falla antes.
- **`artifact-design`, los de documentos y `dataviz`:** no aplicaban. El encargo pide un Markdown de trabajo, sin página ni gráficos.

## Cómo llegué aquí

- **Qué supuse:**
  - que la regla que manda es que todas las pantallas digan el mismo mes y lo mismo que el motor;
  - que en B7, «la cuota del mes está anotada» incluye un pago parcial, porque así lo tratan ya la lista del mes, `cuoEnd`, el .ics y el motor; solo `cuoEnding` se apartaba;
  - para M18, que «mientras te quede una deuda con intereses» es cierto en el mes en que esa deuda llega a ₡0 y lo que sobra pasa a una compra. Lo conté aparte (FLAG) para que se vea.
- **Qué pesé más:**
  - reproducir antes de tocar;
  - que cada prueba nueva falle con la versión anterior. Lo comprobé con copias exactas de cada commit previo;
  - para las fechas, una cuenta independiente en `mathcheck` (regla 10) y el oráculo de 5.200 escenarios del adversario, no solo casos armados a mano.
- **Dónde tengo dudas:**
  - Mi oráculo de M18 lo escribí yo sobre el del adversario. Puede tener puntos ciegos: ya tuve que corregir un falso positivo mío.
  - El caso borde del mes en que termina la deuda con intereses es cuestión de lectura, no de números.
  - Para reproducir a12 «bajo carga» usé la CPU frenada, no carga real. Es una aproximación, aunque da la misma falla que se vio en la unión: la capa del recorrido ataja el clic.
- **Sesgos posibles:**
  - soy el mismo modelo que escribió los carriles y las pruebas;
  - tiendo a dar por buena una prueba que yo mismo hice fallar y pasar. Por eso dejé los scripts y las salidas de antes y después, para que otro los vuelva a correr.
