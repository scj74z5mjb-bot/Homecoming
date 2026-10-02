# Adversario · «Compra a cuotas» · verificación 3

Revisé el worktree `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`, HEAD `3cf4bb1`).

- **Qué revisé:** los 5 commits de la ronda 2 del constructor, de `b50e5a4` a `3cf4bb1` (`git diff 7d4c2c7..3cf4bb1`: 38 renglones de `app/index.html` y 122 de `pruebas/cuotastest.py`).
- **Qué no hice:** no toqué código ni hice commits. `git status` sigue vacío.
- **Dónde está lo que corrí:** en `adv5/`:
  - las salidas de las pruebas, `t-*.txt`, con `head.txt` = `3cf4bb1`;
  - `probe5.py` (sondas nuevas) y `probe5old.py`, la misma sonda contra `7d4c2c7` para ver si algo es regresión;
  - `fechas.py`: un oráculo de fechas con 5.200 escenarios al azar;
  - `parcial.py` (la última cuota pagada a medias) y `parcialold.py` contra `7d4c2c7`;
  - `oracle7.py` (el oráculo de Tu plan de la verificación 2, otra vez) y `caps.py` (capturas y desbordes).
- **Capturas:** son las `adv-v3-*.png`, a 2×.

## Veredicto

**No pasa: hay 2 bloqueantes nuevos. Los dos son angostos y se arreglan con una condición cada uno.**

Lo marcado antes:
- B5 quedó arreglado. El oráculo de fechas no encuentra ninguna diferencia entre «Termina en», el `.ics`, el aviso de Hoy y la fecha del paso 5, salvo los dos casos de abajo.
- M14, M15 y M16 quedaron arreglados.
- M17, M18 y M19 siguen igual, con razón dada.

Las pruebas:
- Las 15 que corrí pasan, leídas valor por valor.
- No se debilitó ninguna: se agregaron 28 `assert` y no se quitó ninguno.

**Los dos bloqueantes:**
- **B6, regresión de esta ronda (`3ec2537`).** Si una deuda quedó en cero este mes con un pago anotado y todo lo demás termina este mes, la app pone la fecha final un mes tarde.
  - Paso 5, en la misma pantalla: «Tele queda en cero en 1 mes (octubre de 2026).» y debajo «Terminás todo en 1 mes (noviembre de 2026).».
  - Paso 2: «terminás en 1 mes (noviembre de 2026)».
  - Con `7d4c2c7` las dos decían octubre.
- **B7, viene de la ronda 1; se me pasó en la verificación 2.** Si la última cuota se paga a medias, por ejemplo la mitad en cada quincena:
  - Hoy dice «Este mes terminás una: Zapatos»;
  - la hoja, el `.ics` y el paso 5 dicen noviembre.
  - Es el mismo síntoma que B2: Hoy avisa de más.

## 1. Lo que marqué la vez pasada

| | Estado en `3cf4bb1` | Evidencia |
|---|---|---|
| **B5** «Termina en» y el `.ics` contaban un mes más con el día de cobro ya pasado | **Arreglado** | <ul><li>`cuotastest` 6d (a)–(d) pasa con `assert` y texto exacto.</li><li>El oráculo `fechas.py` revisa 5.200 escenarios, unas 11.000 compras, en 7 fechas (1, 10, 21 y 31 de octubre; 15 y 31 de diciembre; 28 de febrero) y en los dos órdenes, con pagos de este mes anotados o no. Da 0 en `ics_distinto_de_hoja`, `ics_sin_evento_y_no_termina_este_mes`, `termina_este_mes_sin_aviso` y `paso5_distinto_de_hoja`.</li><li>Cambio de año (`probe5` B, 10 de diciembre, día 5 sin anotar):<ul><li>con 1 cuota: «Termina en diciembre de 2026», Hoy «Desde enero…», sin evento en el `.ics`;</li><li>con 2 cuotas: «enero de 2027», `DTSTART:20270105 COUNT=1` y el motor «2 meses (enero de 2027)».</li></ul></li></ul> |
| La variante con la cuota anotada (lo que el constructor encontró de más) | **Arreglada, pero el arreglo trae B6** | `cuotastest` 6d (d) pasa. Ver B6. |
| **M14** el aviso de la hoja no se borraba al escribir | **Arreglado** | `m14_aviso_al_escribir` da `[true,'Falta el pago del mes.','none']`. |
| **M15** la fusión armaba una compra a cuotas con cuota 0 | **Arreglado** | `merge_min0` da `['cuotas',25000,250000,true,…]` en los dos sentidos. |
| **M16** el informe decía que las pruebas corrieron en el HEAD final, y no era cierto | **Arreglado** | <ul><li>`r4/final/head.txt` dice `3cf4bb1` y `status.txt` está vacío.</li><li>Los `f-*.txt` son de las 12:10 a las 12:16, después del commit de las 12:09.</li><li>Incluye `syncfix`.</li></ul> |
| **M17** letra de 13 y 12 px | Sin cambio, como dijo el constructor | Lo resuelve F1 al unir. `caps.py` lo vuelve a ver: `.hint`/`small` en 13 px y `.eyebrow`/`#cuoGroup` en 12 px. |
| **M18** pasar de compra a cuotas a préstamo deja la tasa en 0 | Sin hacer, con propuesta | La propuesta es razonable: que la hoja pida la tasa como el paso 1. Le toca a Wilmer o al orquestador. |
| **M19** «setiembre» o «septiembre» | Sin cambio | Lo decide Wilmer. |
| M1, M2, M6, M8, M10, M11, M12 | Siguen igual | Como en la verificación 2. |

## 2. Spec 6l, punto por punto

**Igual que en la verificación 2, y bien:**
- tipo con tres cajas en el paso 1 y en la hoja;
- saldo = cuota × cuotas, tasa 0 y mínimo = cuota;
- la ayuda del tipo y la línea de la tarjeta;
- D1 = no en `rank`, con 88 escenarios con cuotas en `mathcheck`;
- D2: en horas y en el tarrito, no en la frase grande de Hoy (234 h frente a 418 h);
- el grupo «Tus cuotas · ₡115,000 al mes», con una fila por compra;
- `okShared`/`okFile`, la fusión y el respaldo;
- CSV y `.ics`, ahora con `COUNT` bien contado;
- pagar una cuota baja exactamente una cuota;
- «Ya pagué» sin intereses;
- el ejemplo «Compras a cuotas».

**Lo que falla:** «Hoy avisa cuando una termina este mes» falla en B7, con la última cuota pagada a medias.

**Lo que esta ronda agrega fuera del spec** (los tres son SUPUESTOS del constructor, marcados para Wilmer; el spec no se actualizó):
- la regla «la cuota de este mes queda pendiente hasta que se anota» (SUPUESTO 31–32);
- la fecha del paso 2 y del paso 5 corre un mes también para **tarjetas y préstamos** pagados este mes (SUPUESTO 33). Es un cambio de conducta fuera del tipo nuevo;
- la caja «¿Cuántas cuotas faltan, contando la de este mes?» (SUPUESTO 34).

Ver M20.

## 3. Pruebas que corrí en `3cf4bb1` (CHROME = chromium-1194), leídas valor por valor

| Prueba | Leído |
|---|---|
| `mathcheck.py` | `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `scenarios 240`, `mismatches 0`, `paid_off_scenarios 239`, `max_interest_diff_colones 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`. Exit 0. |
| `wiztest.py` | Exit 0. <ul><li>`method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en true; `recommended snowball`.</li><li>`zero_line` «…terminás en 30 meses (marzo de 2029)».</li><li>`result_rows_sum 260000 = result_budget 260000`.</li><li>`layout_problems []` y `errors_390/360/320 []`.</li><li>El único false es `after.banner`, que se espera.</li></ul> |
| `v725test.py` | 89 true y 0 false; todos los `errors_*` vacíos. Exit 0. |
| `seguridadtest.py` | Exit 0. <ul><li>Los 6 false son los rechazos que se esperan: `1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring` y `moneda_html`.</li><li>`13_validador_ok` true y `errores_de_pagina []`.</li></ul> |
| `synctest.py` | 39 true, `errors []`. Exit 0. |
| `campostest.py` | Exit 0. <ul><li>a1–a14 pasan; `a3_buenos.demo_cuotas [true,true]`.</li><li>Los false son `okShared` de los casos malos y `a5.*.malo`, que se esperan.</li><li>`errores_consola []`.</li></ul> |
| `invariantes.py` | Exit 0. <ul><li>i1–i6 e i8 en true, `i6_leaks []`.</li><li>i18n **825/825**, `ok true`.</li><li>`undo ok`, `confirm cancel open True`, `tour ok`, `errors []`.</li></ul> |
| `hoytest.py` | 32 true y 0 false; `errors_*` vacíos. Exit 0. |
| Extra: `cuotastest.py` | Todos los `assert` pasan, también los nuevos: 6d (a)–(d), `rotulo_*`, `m14_aviso_al_escribir` y `merge_min0`. Los 19 `errs_*` vacíos. Exit 0. |
| Extra: `syncfix.py` | 80 true y 0 false, `errores []`. Exit 0. |
| Extra: `journey.py` | `ics_balanced true`, `ics_events 3`, `ics_max_line_octets 73`, `errors []`. Exit 0. |
| Extra: `v727test.py` y `v729test.py` | 98 y 88 true, 0 false. Exit 0. |
| Extra: `botonestest.py` | Ningún `fuera` ni `cortado`. Las únicas `columnas` son las de Ajustes, que se permiten. Errores `[]`. |
| Extra: `margenestest.py` | 192 pantallas sin `fuera`, `anchos` ni `dos`, y `*-errores []`. |
| Oráculo `oracle7` (Tu plan) | 9 generadores en español y 3 en inglés: `BAD {}` en todos y `simcheck_bad 0`. Igual que en la verificación 2. |
| Oráculo `fechas.py` (nuevo) | 0 diferencias en todo, salvo `aviso_sin_terminar` (B7) y `plan_fin_distinto` (B6). |

### ¿Se debilitaron pruebas?

No. `git diff 7d4c2c7..3cf4bb1 -- pruebas/` solo quita dos renglones:
- el comentario del encabezado, que cambió de texto;
- `fill` + `click` en un mismo renglón, que se partió en dos para meter el `assert` de M14 en medio.

Agrega 28 `assert`. No hay casos borrados.

### Revisión estática

- `(?<` aparece 0 veces y «se te cae» 0 veces.
- Lo nuevo que va con `innerHTML`/`textContent` sale de `t()`, `money()` y `monthName()`; ningún texto de la persona sin `esc()`.
- La ronda no toca CSS.
- La clave nueva `wz_cuo_left_now_l` está en español y en inglés (825/825).
- Skill `code-review`, nivel bajo, sobre `7d4c2c7..3cf4bb1`: «(none)». No vio B6.

### Números entre pantallas («Compras a cuotas», 1 de octubre)

- Total ₡1,810,920.
- Hoy: 234 h, más «₡795,000 en compras a cuotas».
- Deudas y «Debés en total»: 418 h.
- La lista del mes suma ₡195,000, igual al pago del plan.
- Igual que en la verificación 2.

## 4. Hallazgos nuevos

### BLOQUEA

**B6 · `planEndLabel` toma como pendiente una deuda que ya quedó en cero este mes.**

«Terminás todo» y el paso 2 dicen el mes que viene cuando todo termina este mes. Es una regresión de `3ec2537`.

**Cómo verlo** (`adv5/probe5.py` A; reloj del 10 de octubre):
- Zapatos es una compra a cuotas que se pagó entera el 5 de octubre: saldo 0, con su pago anotado.
- Lentes (₡25,000, día 20) y Tele (₡20,000, día 25) tienen su última cuota este mes, sin anotar.
- El pago al mes es ₡45,000.
- Armá tu plan → paso 2, con 0 de más → paso 5.

| | `7d4c2c7` | `3cf4bb1` |
|---|---|---|
| Hoy | «Este mes terminás 3: Zapatos, Lentes, Tele.» | igual |
| Paso 2 | «terminás en 1 mes (**octubre** de 2026)» | «terminás en 1 mes (**noviembre** de 2026)» |
| Paso 5 | «Tele queda en cero en 1 mes (octubre de 2026).» y «Terminás todo en 1 mes (octubre de 2026).» | «Tele queda en cero en 1 mes (octubre de 2026).» y «Terminás todo en 1 mes (**noviembre** de 2026).» |

- **Las capturas:** `adv-v3-a-paso5-cero-430-light.png` muestra las dos frases juntas; `adv-v3-a-paso2-cero-430-light.png` muestra el paso 2.
- **Otras variantes que fallan igual:**
  - con una sola compra viva, el paso 2 dice noviembre y el paso 5 octubre;
  - con una **tarjeta** pagada este mes hasta quedar en cero, en lugar de la compra, también dice noviembre. El SUPUESTO 33 vale para todos los tipos.
- **El caso de control,** sin la deuda en cero, dice octubre.
- **El oráculo lo encuentra solo:** `plan_fin_distinto` en las 6 fechas después del 1 de octubre.

**Causa:**
- `planEndLabel(ds,R)` recorre todas las deudas.
- Una deuda con saldo 0 entra a `simulate` y sale con `payoff 1`.
- Si tiene un pago de este mes, `p+1=2 > R.months(1)` y la fecha corre un mes.
- Solo pasa cuando `R.months` es 1, o sea, cuando todo lo demás termina este mes. Justo en el mes en que la persona termina todo.

**Por qué bloquea:**
- Rompe lo que funcionaba (regla 2).
- Dice dos meses distintos en la misma pantalla, la misma clase que B2 y B5.

**Arreglo:** en `planEndLabel`, saltarse las deudas sin saldo (`d.balance>.005&&p>0&&…`).

**Prueba:** agregar a `cuotastest` 6d (d) este caso, con «Terminás todo en 1 mes (octubre de 2026).». Hoy falla.

**B7 · Con la última cuota pagada a medias, Hoy dice «Este mes terminás una» y todo lo demás dice el mes que viene.**

**Cómo verlo** (`adv5/parcial.py`; ejemplo «Compras a cuotas», reloj del 15 de octubre; a 430 de día, a 320 de noche y en inglés):
1. Zapatos tiene 1 cuota de ₡15,000, día 28.
2. «Ya pagué» → monto ₡7,500 (la mitad, por quincena) → confirmar.

| Pantalla | Dice |
|---|---|
| Hoy | «Este mes terminás una: Zapatos. Desde noviembre te quedan ₡15,000 más al mes.» (`adv-v3-p-hoy-320-dark-es.png`) |
| Lista del mes | «Zapatos › pagado el 15 ₡7,500 ✓»: la app da por hecha la cuota de este mes |
| Hoja | «Te faltan ₡7,500. Termina en **noviembre** de 2026.», con la caja «¿Cuántas cuotas faltan?» en 1 (`adv-v3-p-hoja-320-dark-es.png`) |
| `.ics` | `DTSTART:20261128 COUNT=1`, en noviembre |
| Motor / paso 5 | `payoff 1`, `debtEndLabel` «1 mes (**noviembre** de 2026)» |
| Deudas | «falta 1» |

- **En inglés:** «This month you finish one: Zapatos» frente a «It ends in November 2026».
- **Hoy es el único que dice octubre.** Además, «Desde noviembre te quedan ₡15,000 más» es falso según la propia hoja, porque en noviembre todavía hay ₡7,500 que pagar.
- **Con `7d4c2c7` ya pasaba** (`parcialold.py`): Hoy decía octubre, y la hoja y el `.ics`, noviembre.
  - No es de esta ronda. Viene del arreglo de B2 en la ronda 1, que le puso a `cuoEnd` y al `.ics` la regla «anotada = la del mes que viene», pero no a `cuoEnding`.
  - **Se me pasó en la verificación 2.**
- **El oráculo:** `aviso_sin_terminar` en las 6 fechas, siempre con un pago parcial de la última cuota.
- **Con cuotas que no son la última, un pago parcial no da problemas:** la hoja, el `.ics` y el motor dicen enero (`probe5` C).

**Causa:**
- `cuoEnding` toma «saldo al empezar el mes ≤ cuota» como «termina este mes», aunque la cuota de este mes ya esté anotada y quede saldo.
- `cuoEnd`, el `.ics`, `monthPayments` y el motor toman esa cuota como la de este mes, y el resto, para el mes que viene.

**Por qué bloquea:**
- Es el mismo síntoma que B2 (Hoy avisa de más), que fue bloqueante.
- El spec 6l pide el aviso «cuando una termina este mes», y según la propia app no termina este mes.
- Se llega con una acción normal: pagar la cuota en dos partes, una por quincena, algo común en el público de la app.

**Arreglo de una condición, coherente con el resto de la app:** en `cuoEnding`, una compra con un pago de este mes anotado y saldo mayor que 0 no termina este mes (`reg.length&&d.balance>.005 → false`). Cuando se anota la otra mitad, el saldo llega a 0 y el aviso sale, como ya hace hoy.
- La otra salida es que un pago parcial no cuente como la cuota del mes. Esa cambia `monthPayments` para todos los tipos, y no la recomiendo en este paso.

**Prueba:** en `cuotastest`, pagar ₡7,500 de Zapatos el 15 y hacer `assert` de que Hoy, la hoja, el `.ics` y el paso 5 dicen el mismo mes. Hoy falla.

### MENOR

- **M20 · Lo que esta ronda decide fuera del spec 6l, sin que el spec cambie (regla 1).**
  - (a) la cuota del mes queda pendiente hasta que se anota;
  - (b) SUPUESTO 33: la fecha del paso 2 y del paso 5 de **tarjetas y préstamos** pagados este mes corre un mes. Es un cambio visible fuera del tipo nuevo;
  - (c) la caja nueva.
  - El constructor los marca como SUPUESTO para Wilmer, y eso está bien en un prototipo. Lo anoto para que el orquestador lo lleve al spec, o a Wilmer, antes de unir.
- **M21 · «¿Cuántas cuotas faltan, contando la de este mes?» es ambigua en dos casos, y es larga.**
  - Una compra recién hecha cuya primera cuota es el mes que viene: «la de este mes» no existe. La app igual pone una cuota en este mes, como antes del cambio.
  - Quien ya pagó la de este mes y todavía no la anotó.
  - A 320 px el rótulo ocupa 3 renglones en español y 4 en inglés. Las cajas siguen parejas abajo: misma altura, 540–588 px (`adv-v3-d-*-rotulo-*`).
  - El texto lo elige Wilmer (SUPUESTO 34).
- **M22 · Un límite del motor que el SUPUESTO 33 deja más a la vista** (el constructor ya lo anotó en sus dudas).
  - En el paso 5, «Ahí los ₡15,000 que le pagabas pasan a Tarjeta» sale con la fecha corrida («Tele queda en cero en 2 meses (diciembre de 2026)»), pero el motor le da lo de más a Tarjeta desde su mes 3.
  - No hay frase falsa: «ahí» no dice un mes (`adv5/ahi.py`).
  - Es de v7.25 y no es de este paso.
- **Siguen abiertos:** M17, M18 y M19, M6 (diseño), M1 y M2 (Wilmer), y M8, M10 y M11 (fuera del paso).

### Lo que intenté y no se rompió

- **El oráculo de fechas `fechas.py`:**
  - 5.200 escenarios con 1 a 4 compras a cuotas, 0 a 2 tarjetas o préstamos y pagos de este mes anotados (completos o parciales) en el 40 % de las deudas;
  - días de cobro del 1 al 31, en los dos órdenes y en 7 fechas, con cambio de año y febrero;
  - fuera de B6 y B7, «Termina en», el `.ics`, el aviso de Hoy y la fecha del paso 5 dicen siempre el mismo mes.
- **Una tarjeta pagada este mes que se pasa a compra a cuotas** (`probe5` E):
  - la caja dice «¿Cuántas cuotas faltan?»;
  - la hoja dice «Termina en febrero de 2027» y el `.ics` da `20261105 COUNT=4`;
  - Hoy no avisa; `okFile` y `okShared` dan true.
- **Las pantallas del paso con `caps.py`:**
  - a 430 y 320, de día y de noche: Hoy, Deudas, Tu plata, Progreso, la hoja de agregar, el paso 1, la hoja de Zapatos y «Ya pagué»;
  - en inglés, con un nombre largo, y en «Tarjeta cara», el de siempre y «Muchas deudas pequeñas», cada uno con una compra agregada;
  - con solo compras a cuotas, y con una sola compra y sin gastos básicos.
  - `scrollWidth` es igual al ancho en todas, nada queda fuera de pantalla y no hay errores de consola.
- **El oráculo de Tu plan:** 7.800 pantallas en español y 1.600 en inglés, sin errores.

## Capturas (`adv-v3-*.png`, 2×)

- **B6:** `a-paso5-cero-430-light` y `a-paso2-cero-430-light`.
- **B7:**
  - `p-hoy-{430-light-es,320-dark-es,430-light-en}`;
  - `p-hoja-{430-light-es,320-dark-es,430-light-en}`.
- **El rótulo nuevo:** `d-paso1-rotulo-*` y `d-hoja-rotulo-*`, a 320 de día y de noche, en español y en inglés, y a 430 de día.
- **Las pantallas del paso, 49 capturas:** `caps-*`, a 430 y 320, de día y de noche, en inglés, con nombre largo, en los tres ejemplos con una compra agregada, con solo compras a cuotas y con una sola compra sin gastos básicos.
- **Las que miré:**
  - `a-paso5-cero-430-light` y `a-paso2-cero-430-light`;
  - `p-hoja-320-dark-es` y `p-hoy-320-dark-es`;
  - `d-paso1-rotulo-320-dark-en` y `d-hoja-rotulo-320-dark-es`;
  - `caps-paso1-cuotas-320-dark`.
  - Nada cortado. Las cajas de cuota y de cuotas están parejas abajo.
  - El aviso «New achievement» que se asoma en `d-paso1-rotulo-320-dark-en` es un logro del ejemplo, no un error.

## Cómo llegué aquí

- **Supuse**, igual que en las verificaciones anteriores, que la regla que manda es que todas las pantallas digan el mismo mes para la misma deuda. No me toca decidir cuál regla es la buena, sino ver dónde la app se contradice.
- **Pesé más** buscar sistemáticamente. Las pruebas del paso y las mías de antes usaban casos armados a mano, y por eso B7 se me pasó en la verificación 2. Esta vez escribí un oráculo que cruza las cinco salidas de fecha en miles de escenarios y fechas. Encontró solo dos clases, y las dos las reproduje con la app real y con la versión anterior (`7d4c2c7`) para saber si eran regresión.
- **Dudas:**
  - B6 y B7 son angostos. B6 pide que todo lo demás termine este mes; B7, un pago parcial de la última cuota. Los marco como bloqueantes porque son la misma clase que B2 y B5, que se trataron así, porque B6 es regresión y porque los dos arreglos son de una condición.
  - Si el orquestador prefiere, B7 podría ir aparte, porque depende del modelo de pagos parciales de v7.25. Mi recomendación es arreglarlo ahora.
- **Sesgos:**
  - soy el mismo modelo que escribió el paso y los informes anteriores;
  - quien busca romper tiende a marcar de más;
  - en sentido contrario, B7 es un error mío de la verificación 2, y eso me puede empujar a marcarlo más fuerte. Por eso dejé dicho que no es de esta ronda.
- **Skills:**
  - usé `code-review` en nivel bajo sobre el rango de la ronda, y dio «(none)». Aplica a medias: lee el diff, pero no corre la app ni cruza fechas entre pantallas, y por eso no vio B6;
  - los de documentos, gráficos y artefactos no aplicaban: este informe es Markdown para el orquestador.
