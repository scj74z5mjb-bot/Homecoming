# Adversario 1 · cierre del prototipo (spec 6l)

- **Dónde probé:** worktree `/home/user/Homecoming/.claude/worktrees/union`, rama `proto/union`, HEAD `2d409ae`.
- **Qué revisé:** los 5 commits sobre `bdb94fb`: `787429d`, `eab1ffc`, `15e1df0`, `bac5a03` y `2d409ae`.
- **Qué no hice:** no toqué código ni hice commits. No hice push. `git status` sigue vacío antes y después de todas las corridas.
- **Dónde está lo que corrí:** en `scratchpad/proto/cierre/adv1/`. Las salidas de las pruebas están en `t/`, con `head.txt` = `2d409ae`, `status.txt` vacío y `resumen.txt` con los códigos de salida. Las sondas son `p_*.py`, con sus `.json`. Los oráculos son `fechas_orig.py`, `fechas_ext.py`, `repro-3.py`/`oracle-m18.js` y `repro-3x.py`/`oracle-m18x.js`. `b8.py` es el caso del adversario. La copia de `bdb94fb` para comparar está en `old/`.

## Veredicto

**Pasa. No encontré bloqueantes.**
- Los 7 puntos quedan cerrados en todas las pantallas que los muestran (Hoy, Deudas, la lista del mes, la hoja, el `.ics`, el paso 1, el paso 2 y el paso 5), en español y en inglés.
- No hay regresiones en las pruebas pedidas ni en cinco más.
- Ninguna prueba se debilitó.
- Los oráculos de fechas y de frases dan 0 en todo.
- Dejo 6 menores. Ninguno es de esta ronda: o vienen de antes, o son cosas para anotar en el spec.

## Punto por punto

| # | Estado en `2d409ae` | Evidencia |
|---|---|---|
| 1 · B6 | **Cerrado** | Ver el detalle debajo de la tabla. |
| 2 · B7 | **Cerrado** | Ver el detalle debajo de la tabla. |
| 3 · M18 | **Cerrado.** La frase ya era cierta en HEAD, por `2e2491a` y `692a5b4`. | Ver el detalle debajo de la tabla. |
| 4 · B8 | **Sigue cerrado** | Ver el detalle debajo de la tabla. |
| 5 · ordinal en inglés | **Cerrado** | Ver el detalle debajo de la tabla. |
| 6 · campostest a12 | **Cerrado, y sin debilitar la prueba** | Ver el detalle debajo de la tabla. |
| 7 · puerta del recordatorio | **Cerrado** | Ver el detalle debajo de la tabla. |

**1 · B6.**
- **Sonda con los botones** (`p_b6.py`). La deuda se paga desde la lista del mes, con «Ya pagué».
  - Una **tarjeta** pagada este mes hasta ₡0, con dos compras que terminan este mes:
    - paso 2: «terminás en 1 mes (octubre de 2026)»;
    - paso 5: «Tele queda en cero en 1 mes (octubre…)» y «Terminás todo en 1 mes (octubre de 2026)»;
    - Hoy: «Este mes terminás 2».
  - Lo mismo con un préstamo en ₡0 y con una compra a cuotas en ₡0.
  - Con la tarjeta pagada el día 1: octubre. Con el reloj del 10 de diciembre: «diciembre de 2026».
  - En inglés: «October 2026» en los dos pasos.
- **Controles.** Todos dicen noviembre:
  - lo demás termina el mes que viene;
  - la tarjeta pagada queda con saldo;
  - una en cero y otra pagada con saldo.
- **`cuotastest` `b6_*`:** los 4 casos dicen octubre y el control, noviembre.
- **Oráculo de fechas del adversario** (`fechas_orig.py`): 7 fechas × 3 semillas, unos 5.200 escenarios. `{}` en todas, sin errores.
- **Oráculo ampliado** (`fechas_ext.py`, mío): unos 6.000 escenarios en 7 fechas.
  - Mete tarjetas y préstamos que su pago deja en ₡0, pagos parciales y pagos «extra».
  - Revisa dos cosas: que «Terminás todo» sea el mes más tardío de «X queda en cero» entre las deudas con saldo, y que quitar las deudas en ₡0 no cambie la fecha.
  - Resultado: 0 en HEAD.
  - Con `bdb94fb` encuentra `A_terminas_todo_distinto_del_ultimo_queda_en_cero` y `B_deudas_en_cero_corren_la_fecha` en todas las fechas, así que sí detecta B6.
- **Además:** 161 pantallas reales del paso 2 y del paso 5, contra `planEndLabel`. 0 diferencias.

**2 · B7.**
- **Sonda con los botones** (`p_b7.py`). Ejemplo «Compras a cuotas», 15 de octubre. Se pagan ₡7,500 de los ₡15,000 de Zapatos desde la lista del mes.
  - Hoy: sin aviso.
  - Fila de Deudas: «falta 1 · toca pagar el 28 · ₡7,500».
  - Lista del mes: «pagado el 15 ₡7,500 ✓».
  - Hoja: «Te faltan ₡7,500. Termina en noviembre de 2026.».
  - `.ics`: `20261128 COUNT=1`.
  - Motor y paso 5: «1 mes (noviembre de 2026)».
  - Paso 1 de Armá tu plan, al editar Zapatos (`p_misc.py`): «Termina en noviembre de 2026».
  - En inglés, lo mismo: «It ends in November 2026», sin aviso.
- **La otra mitad.** La única forma en pantalla es «¿Te cayó plata extra?». Con eso Zapatos queda en ₡0 y Hoy dice «Este mes terminás una».
- **Otros casos, todos coherentes:**
  - con el reloj del 15 de diciembre: enero de 2027 en todas las pantallas;
  - la penúltima cuota pagada de más (₡20,000 de ₡30,000): noviembre en todas;
  - dos cuotas de una vez: ₡0 y aviso;
  - la mitad como plata extra: octubre en todas, con aviso.
- **Oráculos:**
  - `fechas_orig.py`: `aviso_sin_terminar` 0 en las 7 fechas.
  - `fechas_ext.py`: `D_b7_pagada_con_saldo_avisa` 0 en unos 435 casos por fecha. En `bdb94fb` sale en todas las fechas.

**3 · M18.**
- **El texto en HEAD:**
  - `plan_snow_cuo` dice «…mientras te quede una deuda con intereses» (EN «…while you still have a debt that charges interest»);
  - `cmp_cuo_one` («se terminan solas») sale solo si el motor no le da plata de más a ninguna compra; si no, sale `cmp_cuo_one_then`.
  - «hasta que terminan» ya no está en el diccionario.
- **El oráculo** (`repro-3.py`, el del adversario actualizado):
  - BAD `{}` en los 9 generadores en español y los 3 en inglés;
  - `simcheck_bad 0`, sin errores;
  - la frase vieja habría sido falsa en zerocuo 198 de 500, mix 110, zero 55 y six 17.
- **Tres generadores que agregué** (`repro-3x.py`) porque los del adversario casi nunca daban una sola deuda con intereses:
  - una tarjeta o un préstamo más 1 a 4 compras;
  - Mamá al 0 % más compras;
  - una deuda en su última cuota más compras.
  - Son 2.600 pantallas de Deudas: `cmp_cuo_one` 566, `cmp_cuo_one_then` 454, `plan_cuo_one` 510 y `cmp_cuo_none` 1.580. BAD `{}`.
- **Por qué no puede fallar:** con la frase nueva, el caso falso no puede darse. `rank` pone las compras de últimas mientras quede una deuda con interés, así que una compra solo recibe plata de más cuando todas las demás ya quedaron en cero ese mes.

**4 · B8.**
- Corrí el `b8.py` del adversario, sin cambios, contra la unión: préstamo en su última cuota, Zapatos, Tele y ₡20,000 de más, anotado con los botones desde el paso 1.
- Tu plan dice «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera ₡80,675 al mes para Tele.».
- La comparación dice «Tus compras a cuotas no cobran intereses: los dos órdenes dan lo mismo y lo de más va a la más pequeña.».
- La fila dice «Zapatos · cuota ₡15,000 + ₡20,000». L2 (con Mamá) da lo mismo.
- No dice «sin contar» ni «van solas». `cuotastest` `b8_*` pasa.

**5 · Ordinal en inglés.**
- Las filas de «Your debts» dicen «due on the 5th / 10th / 18th / 25th» con «Muchas deudas pequeñas», «due on the 28th / 20th / 5th» en las compras a cuotas y «due on the 8th / 12th / 22nd / 27th» con «Tarjeta cara».
- `v727test` `debt_rows_ordinal_en` da true: 1st, 2nd, 3rd, 11th, 12th, 13th, 21st, 22nd, 23rd y 31st, con una compra a cuotas.
- El español no cambia: «toca pagar el 5».
- No queda ningún `day:esc(` en el código. `ordDay` ya escapa con `esc()`.

**6 · campostest a12.**
- El cambio es una línea: `S.tips={debts:true,money:true,progress:true}`.
- `money` es la clave correcta para Tu plata (`tipKey('savings')==='money'`).
- Lo comprobé con la CPU frenada 6 veces (`thr/`):
  - la prueba de `bdb94fb` falla 2 de 2, con «tour-block intercepts pointer events»;
  - la de HEAD pasa 2 de 2, con los mismos valores.
- `assert` 23 → 23, claves `R` 23 → 23. Solo cambió esa línea.

**7 · La puerta del recordatorio.**
- `p_door.py`, con «Ya pagué» de la tarjeta grande:
  - **una deuda pagada entera:** la tarjeta queda sin puerta, en español y en inglés, a 390 de día y a 320 de noche. La miré en `door-en-320-dark.png`: entera, sin hueco, y `scrollWidth` igual al ancho;
  - **una deuda pagada con saldo:** la puerta sigue y baja `homecoming-recordatorios.ics`;
  - **una deuda en ₡0 de antes y otra pagada entera hoy:** sin puerta;
  - **una deuda en ₡0 de antes y otra con saldo:** la puerta sigue y baja el `.ics`.

## Pruebas pedidas, en `2d409ae`, leídas valor por valor

CHROME es chromium-1194. Las corrí una por una. `campostest` corrió sola.

| Prueba | Leído |
|---|---|
| `mathcheck.py` | Exit 0. Valores: <ul><li>`scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`;</li><li>`new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`;</li><li>`cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`;</li><li>`seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`;</li><li>`plan_end_scenarios 288`, `plan_end_mismatches 0`, `plan_end_zero_paid_ends_this_month 54`.</li></ul> |
| `cuotastest.py` | Exit 0 (117 s). <ul><li>139 claves y 23 `errs_*` vacíos.</li><li>Hay 18 `false`, todos con `assert` de que deben serlo: `pay_sheet` sin campos de interés, `ok` de los malos, `b2_a`, la visibilidad de cajas, `b3_a_bien[0]` y `b3_terminada[0]`.</li><li>`b6_*`, `b7_*`, `b8_*`, `m18_*` y `b1_*`: leídos arriba.</li></ul> |
| `wiztest.py` | Exit 0. <ul><li>27 claves.</li><li>Los `false` son las dos banderas «no sé la tasa» de `wizard_debts` y `after.banner`, que se espera en false.</li><li>`method_screen`: todo en true, `recommended snowball`.</li><li>Filas 260000 = presupuesto 260000.</li></ul> |
| `hoytest.py` | Exit 0. <ul><li>55 claves, 0 `false`, errores vacíos.</li><li>`one_debt_reminder_door`: pendiente `['reminders']`, pagada con saldo `['reminders']` y en cero `[]`.</li><li>`reel_*` da `reels 0`. Es lo que la prueba exige: el carrete vuelve a texto.</li></ul> |
| `v725test.py` | Exit 0. 118 claves, 0 `false`. `hours_match` y `inv1_ok` en true. |
| `v727test.py` | Exit 0. <ul><li>122 claves.</li><li>Los únicos `false` son los `[0]` de `zero_debt_rows`, que marcan una deuda en cero, como se espera.</li><li>`debt_rows_ordinal_en` true.</li><li>`b3_sweep` y los tres `b4_sweep`: `nbad 0`.</li><li>`method_sheet_words 70`.</li></ul> |
| `v734test.py` | Exit 0. 48 claves, 0 `false`, errores vacíos. |
| `campostest.py` (sola) | Exit 0, `errores_consola []`. <ul><li>`a12` limpio.</li><li>Los 12 `false` son los esperados, igual que en UNION.md: 7 `okShared` de `a3_malos`, 4 `a5.*.malo` y `a11.dice_ya_anotaste`.</li></ul> |
| `invariantes.py` | Exit 0. <ul><li>i1–i6 e i8 true, `i6_leaks []`.</li><li>i18n 851/851 `ok`.</li><li>Deshacer 6→5 (9,200,000), confirmación `open True`, recorrido `hidden False`, `errors []`.</li></ul> |
| Extra: `journey.py` | Exit 0. 28 claves, 0 `false`. `.ics` con 3 eventos, 5 alarmas, líneas de 73 octetos o menos. `toggle_failures []`. |
| Extra: `v729test.py` | Exit 0. 98 claves, 0 `false`. |
| Extra: `achtest.py` | Exit 0. <ul><li>`tocable_al_abrir_ok` y `tira_cortes_ok` en true.</li><li>A 320 × 568, `ve` true en los 4 casos (459/485/459/459 contra 488).</li><li>Los `ve false` de 360–430 de alto bajo son los que la prueba documenta y no exige.</li></ul> |
| Extra: `botonestest.py` | Exit 0. Ningún `fuera` ni `cortado`. Solo aparecen las `columnas` permitidas de Ajustes, y los errores están vacíos. |
| Extra: `margenestest.py` | Exit 0. <ul><li>200 claves y 584 chequeos de `fuera`, `anchos`, `dos` y errores, todos vacíos.</li><li>Márgenes 22/22 en 144 pantallas. Los 0/0 son los pasos de Armá tu plan, igual que en la unión (`union/t2`).</li><li>Los campos miden todos 48 px.</li></ul> |

### ¿Se debilitó alguna prueba?

**No.** Sobre `bdb94fb..HEAD`:

| Prueba | `assert` | Claves `R` | Renglones quitados |
|---|---|---|---|
| `campostest` | 23 → 23 | 23 → 23 | 1: la línea de a12, con el mismo contenido más `S.tips` |
| `cuotastest` | 134 → 145 | 91 → 95 | 0 |
| `hoytest` | 1 → 1 | 47 → 49 | 0 |
| `mathcheck` | 1 → 1 | — | 3: `out`, `print` y `assert` |
| `v727test` | 2 → 2 | 95 → 97 | 0 |

En `mathcheck`, el `assert` nuevo es el viejo más `fin_bad==0 and fin_b6>0`, y `out` conserva todas sus claves.

### Revisión estática

- `node --check` del script pasa.
- `(?<` aparece 0 veces y no hay marcadores de conflicto.
- No hay claves I18N nuevas (851/851).
- **Regla 6:** lo nuevo en pantalla pasa por `ordDay`, que llama a `esc()`.
- **Regla 10:** `787429d` cambia `planEndLabel` y trae `mathcheck` y `cuotastest` en el mismo commit.
- **Commits:** son 5, uno por cambio, en español, y los 5 tienen los dos renglones de cierre.
- No tocan `sw.js` ni el spec. La versión y el caché van después de la unión (6l E).
- **Skill `code-review`,** nivel medio, sobre `bdb94fb..2d409ae`: sin hallazgos.

## Hallazgos

### BLOQUEA

Ninguno.

### MENOR (ninguno es de esta ronda)

- **m1 · La hoja de la lista del mes trae «Recordármelo en el calendario» aunque todo esté en ₡0.**
  - **Cómo verlo:** dos deudas pagadas enteras este mes. La tarjeta muestra «Ver los 2 pagos del mes · 2 ya pagados ›» y, al tocar el botón del calendario en la hoja, sale «Primero anotá tus deudas.» sin bajar nada (`p_door.py`, `dos_pagadas_enteras`).
  - **De dónde viene:** de la base. El adversario de Hoy A ya lo dijo en M1, y el punto 7 pedía solo el caso de una deuda.
  - **Arreglo:** la misma condición (`live`) en el botón de `shMonth()`.
- **m2 · La última cuota pagada entera con «¿Te cayó plata extra?» no da el aviso.**
  - **Qué pasa:** Hoy no dice «Este mes terminás una» y Zapatos sale de la lista del mes. No hay dos meses distintos en pantalla: la fila dice «ya la terminaste».
  - **De dónde viene:** es igual en `bdb94fb` (`p_extra.py`), por la línea `if(d.balance<=.005)return reg.length>0`, que esta ronda no tocó.
- **m3 · El paso 5 con la última cuota a medias dice «Ahí los ₡7,500 que le pagabas pasan a Tarjeta Credix».**
  - Con la penúltima pagada de más dice ₡10,000.
  - Es lo que queda, no la cuota. Ya pasaba antes (`repro-2-antes.json`) y el constructor lo anotó (familia M22).
- **m4 · `debtEndLabel` de una deuda en ₡0 con su pago anotado da el mes que viene.**
  - Ejemplo: Zapatos en ₡0 da «1 mes (noviembre de 2026)».
  - No sale en ninguna pantalla, porque `firstToFall` la excluye. Es la misma trampa que B6 si alguien lo usa después. El constructor ya lo anotó.
- **m5 · M18, el caso borde.** En 96 de 500 pantallas de zerocuo, el mes en que la última deuda con intereses termina, lo que sobra pasa a una compra ese mismo mes. En 5, eso pasa en el mes 1, con pagos que liquidan la tarjeta de una vez. «mientras te quede» sigue siendo cierto. Es cuestión de lectura, y la decide Wilmer si quiere.
- **m6 · Regla 1.** El spec 6l no dice nada de las tres reglas nuevas:
  - una deuda en ₡0 ya terminó y no corre la fecha;
  - un pago a medias de la última cuota deja el resto para el mes que viene;
  - con la única deuda en ₡0 no hay puerta.
  - Le toca al orquestador anotarlas antes de unir.

## Lo que intenté y no se rompió

- Los pagos se anotaron con los botones (lista del mes, «Ya pagué» y «¿Te cayó plata extra?»), no con `shPay` directo.
- Cambios de mes y de año: 31 de octubre, 1 de noviembre y 15 de diciembre.
- Día 1, 10, 21 y 31, 31 de diciembre y 28 de febrero, en los oráculos.
- Inglés en todas las sondas de B6, B7 y la puerta.
- 320 de noche en la puerta.
- La copia de `bdb94fb` como control de que mis sondas detectan B6 y B7.

## Cómo llegué aquí

- **Qué supuse:**
  - que la regla que manda es que todas las pantallas digan el mismo mes que el motor para la misma deuda;
  - que «la cuota del mes está anotada» incluye un pago parcial, como ya lo trataban la lista del mes, la hoja, el `.ics` y el motor.
- **Qué pesé más:**
  - No me fié de las pruebas del constructor. Corrí los oráculos del adversario sin cambiarles la lógica y escribí uno nuevo que cruza `planEndLabel` con `debtEndLabel` y con las deudas sin las de ₡0.
  - Mis oráculos de M18 y el de fechas ampliado los corrí también contra `bdb94fb`, para ver que detectan lo que tienen que detectar.
- **Dónde tengo dudas:**
  - El caso borde de M18 es de lectura, no de números.
  - El freno de CPU de a12 es una aproximación a la carga real.
  - `margenestest` y `botonestest` miden desbordes, no si una línea en inglés se parte feo con «5th».
- **Sesgos posibles:**
  - Soy el mismo modelo que escribió el código y los informes anteriores.
  - Quien busca romper tiende a marcar de más, y por eso dejé como menor lo que viene de antes.
  - En sentido contrario, que todo dé 0 puede hacerme confiar de más. Por eso cada oráculo tiene su control contra la versión vieja.
- **Skills:**
  - Usé `code-review` en nivel medio. Aplica a medias: no corre la app ni cruza pantallas, y eso quedó para las sondas con Playwright.
  - `artifact-design`, `dataviz` y los de documentos no aplicaban: es un informe de trabajo en Markdown para el orquestador.
