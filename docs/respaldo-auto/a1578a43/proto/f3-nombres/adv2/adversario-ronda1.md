# Adversario · F3 · G0 + D1 dinámico + D2 horas en dos lugares (rama `proto/carril-1`, 062f828…59f6614)

Veredicto: **sin hallazgos bloqueantes.** El paso hace lo que pide el spec 6l A (F3); las siete pruebas pasan leídas valor por valor; no debilitó ninguna prueba; no hay errores de consola en 12 combinaciones (6 escenarios × 320 noche / 430 día) ni en 7 casos límite; los números cuadran entre Hoy, Deudas, Tu plata, Progreso y Armá tu plan.

## 1. Spec 6l A (F3) punto por punto

| Pide el spec | Estado | Evidencia |
|---|---|---|
| «toca pagar el {día}» para la deuda; «cuando te pagan» / «tu día de pago» para la persona | Está | Filas de Deudas «cuota ₡25,000 · 12% · toca pagar el 8»; Hoy «Toca pagar el 22. Este mes ya pagaste…»; «Día que toca pagar» en la hoja y el formulario; `f_payday` «Día en que te pagan»; `ct_today3_b` «hasta que te paguen». `grep -i vence` en ES solo deja `sy_pair_note` (el código de 10 minutos, no una deuda). |
| La hoja de pagar se llama «Ya pagué»; verbo «anotar» | Está | `sh_pay_h` «Ya pagué», botón «Anotar el pago», «Pagos anotados», «Pago anotado». `grep registr` en ES: 0. |
| «plan» solo cuando existe | Está | `ob_h2hint`, `sy_*` sin «plan»; `ob_h1` (marca) se queda, bien justificado. |
| Un nombre: lo básico, ahorro de emergencia (con su para qué la primera vez), gastos del año | Está | «Lo básico» en Tu plata, hoja, Ajustes, recibo; «Ahorro de emergencia» con `wz3_b` («Es plata guardada para un imprevisto…») y `mn_o_fund`; «Gastos del año» en Tu plata y hoja. En ES no quedan «gastos básicos», «colchón» ni «imprevistos» como nombre (solo «un imprevisto» como concepto en `st_fund_b`, `wz3_b`, `tip07`). |
| D1 dinámico: «cuota» préstamo/cuotas, «mínimo» tarjeta, en cada fila, hoja y paso | Está | `payKey(k,d)` → `_card`/`_loan`; filas de Deudas, «Cuánto va a cada deuda», hoja de la deuda («Cuota del mes»/«Pago mínimo»), formulario (la etiqueta cambia al tocar el tipo: medido `['Pago mínimo al mes','Cuota al mes']`), paso 2 con una deuda («Tu cuota es…»/«Tu mínimo es…»), paso 5, «Cambiar mi pago». EN «installment»/«minimum payment». Verificado en los 6 escenarios: ninguna fila con la palabra equivocada (`rows_wrong` vacío). |
| «pagos» con varias: los tres textos exactos | Está | `wz2_fact` «Tus pagos suman {mins} al mes»; `ct_debts2_b` texto exacto; `plan_budget_min` texto exacto. La pregunta del paso 2 sigue igual. |
| «Tu pago a deudas» desaparece; Tu plan con tres filas, segunda palabra en UNA clave | Está (con nota) | `#planSum`: «Tus pagos / Lo de más / Al mes, en total»; `row_more` es una clave y se usa en Tu plan y paso 5. Nota: `f_budget` («Lo de más, al mes») también lleva la palabra: si Wilmer cambia, son dos claves (el constructor lo dijo). El rótulo de la tercera fila sigue la sección B.1 («Al mes, en total»), no la frase de A («Tus pagos al mes, con lo de más»); el spec se contradice y B.1 trae las filas escritas: elección razonable, pero que Wilmer lo vea (MENOR 4). |
| D2-A: horas solo en el número grande de Hoy y en Progreso; fuera de la tarjeta y filas de Deudas, de «Lo que debés, deuda por deuda», de Tu plata y de las líneas de la cuenta en Armá tu plan; «horas de trabajo» fuera de la voz de la casa | Está (con dos restos deliberados) | Deudas: tarjeta «En 4 deudas.» sin horas, filas sin `<small>N h</small>`; hoja total sin horas (`tot_row`, `tot_total`); recibo sin `r_hours`; `wz_int` en plata; ¿Y si…? sin horas; `hours_sub` «a {hourly} la hora de trabajo»; Progreso «horas a casa». Mi barrido de texto fuera de Hoy/Progreso encuentra horas solo en: (a) la hoja de la deuda, en el **historial** («Horas a casa 37 h» y «7 h» por pago); (b) la vista previa y el aviso de «Ya pagué» («Eso son 4 horas a casa»); (c) el **paso 4** (`wz_rec_*`, `sheet_rule`: «unas {hours} horas de tu trabajo… una semana de trabajo (40 horas)»). (a) y (b) son el SUPUESTO 3 del constructor (horas que vuelven, voz del tarrito); (c) es el SUPUESTO 4 (Camino C, carril 2, lo reescribe en colones). Son decisiones defendibles y declaradas, no errores; quedan como MENOR 1 y 2 para que la unión las cierre. |
| Las 8 claves que G0 no listó | Está | Tabla en el informe del constructor; `ob_warn_low` y `ob_h3hint` quedan para F2 (carril 2), correcto. |
| Regla 7 (paridad ES/EN) | Está | `invariantes.py`: es 784 / en 784, `ok: true`. |
| Regla 5 (sin lookbehind) | Está | `grep -c '(?<'` = 0. |
| Regla 6 (`esc()`) | Está | Nombres largos con `<b>x</b> &amp; más` se ven como texto en Deudas, Tu plan, paso 5 (captura `adv-largos-320-dark-deudas.png`). El código nuevo no mete texto del usuario sin `esc`. |
| Regla 10 | No aplica | `simulate`/`rank`/`mins` sin tocar (diff verificado). |
| CSS / nada bajo 14 px | No aplica | El paso no toca CSS. Lo único bajo 14 px en pantalla son los textos dentro de los stickers SVG (arte, preexistente). |

## 2. Pruebas corridas (worktree, Chromium 1194), leídas valor por valor

| Prueba | Exit | Claves | Falsos | Errores de consola |
|---|---|---|---|---|
| invariantes.py | 0 | 9 (i1–i8, i18n es 784/en 784 ok) | ninguno | `[]` |
| wiztest.py | 0 | 26 | `after.banner=false` es informativo (el aviso de Deudas se va al terminar el plan) y da `false` también en la base 68f1d83 (lo corrí aparte: `adv/wiz-base.txt`) | `[]` 390/360/320, `layout_problems: []` |
| v725test.py | 0 | 106 | ninguno | `[]` |
| v727test.py | 0 | 86 | ninguno | `[]` |
| v734test.py | 0 | 48 | ninguno | `[]` |
| hoytest.py | 0 | 43 | ninguno | `[]` |
| journey.py | 0 | 27 | ninguno; `toggle_failures: []` | `[]` |

Logs en `adv/log-*.txt`.

**¿Debilitó pruebas?** No. Diff de `pruebas/` revisado línea por línea: `hoytest` (título «Lo básico»), `v725test` (5 textos esperados), `v734test` (2 textos), `v727test`: `total_hours_match_hoy_*` ahora exige 0 horas en la hoja **y** `debtHours()` = Hoy; `debt_hours_one_count` exige ninguna hora en filas, anillo ni hoja de la deuda, `debtHours()` = total y «debés» sin « h)». Ningún assert ni caso borrado; cada verificación cambió a la conducta nueva manteniendo una condición equivalente o más fuerte.

## 3. Intentos de romperlo (`adv/adv.py`, `adv/edge.py`; capturas `adv-*.png`, 132, `device_scale_factor=2`)

Escenarios: «Tarjeta cara», «Muchas deudas pequeñas», una sola deuda (préstamo), sin gastos básicos, nombres largos con HTML, inglés; cada uno a 320 noche y 430 día; 11 pantallas por combinación (Hoy, Deudas, Tu plata, Progreso, «Debés en total», hoja de la deuda, «Cambiar mi pago», editar deuda, recibo, ¿Y si…?, «Ya pagué», pasos 2, 4 y 5). Casos límite a 320 noche: pago menor que los pagos, todo en cero, una tarjeta (ES y EN), «Pago apretado», pago que no cubre intereses, sin salario.

- Errores de consola: `[]` en las 12 combinaciones y los 7 casos límite.
- Desbordes a 320: ninguno (scrollWidth y `getBoundingClientRect` de todo `#view` y `#sheet`).
- Números: Tu plan `Tus pagos + Lo de más = Al mes, en total = S.budget` (6/6); «Debés en total» = `totalDebt()` en tarjeta y hoja; Hoy `hrs(totalDebt/hourly)` = suma de `debtHours()`; Progreso = `hoursFloor()`; Tu plata «Lo que te queda» = `freeCash()` (y vacío sin lo básico, como debe); paso 5 filas = Tu plan.
- Palabras viejas en ES (vence, registr, gastos básicos, colchón, imprevistos, Tu pago a deudas, su mínimo, los mínimos, ⟨, undefined, NaN, {): ninguna en ninguna pantalla.
- `payKey` con deuda inexistente: no se da (paso 1 exige una deuda antes del paso 2; con todas en cero cae en `wiz.debts[0]`, sin error).

## 4. Hallazgos

### BLOQUEA
Ninguno.

### MENOR
1. **Paso 4 y la hoja «¿Cuál me conviene?» siguen en horas** (`wz_rec_aval`, `wz_rec_snow`, `wz_rec_snow_cheaper`, `wz_rec_snow_tiny`, `sheet_rule`) y con los apodos («Orden de ataque», «Bola de nieve · Avalancha», «caminos» en `wz4_b`, `cmp_same`, `cmp_first*`). Reproducir: `loadDemo('cards')`, Armá tu plan paso 4 (captura `adv-cards-430-light-paso4.png`). El constructor lo declara (SUPUESTO 4) y el spec lo asigna a Camino C + D3-A (carril 2). Riesgo: que al unir nadie lo cierre. Para la lista de la unión.
2. **Horas en la hoja de la deuda (historial) y en «Ya pagué»** («7 h» por pago, «Horas a casa 37 h», «Eso son 4 horas a casa»). Son horas que vuelven, no deuda en horas; SUPUESTO 3, defendible. Pero la hoja de la deuda vive en Deudas, de donde el spec quita las horas: que Wilmer diga si el historial las conserva. Capturas `adv-cards-430-light-hoja-deuda.png`, `adv-cards-430-light-ya-pague.png`.
3. **Inglés con tres verbos para «anotar»**: «write down» (`ob_reveal_worth`, `prog_lead`), «save» (`confirm_pay`, `pay_toast`, `history_empty`), «record» (`mn_o_hint`, `ct_mn2_b`, `tip01`, `tip15`, `rem_desc`, `ach_pay1` «First payment recorded», `wz5_month_diff`). En ES es uno solo. Cosmético; conviene unificar al elegir el EN.
4. **Tercera fila de Tu plan**: la sección A del spec dice «Tus pagos al mes, con lo de más»; la B.1 (filas escritas) dice «Al mes, en total». El constructor tomó B.1 (y el EN «Each month, in total»). Que Wilmer confirme.
5. **Todo en cero** (`S.debts.forEach(d=>d.balance=0)`): Tu plan dice «Pagás ₡520,000 al mes: ₡520,000 más que tus pagos» y el paso 2 «Tu mínimo es ₡0 al mes». Es un borde que ya existía con las palabras viejas («más que los mínimos»); el paso 5 lo atrapa («no hay plan que armar»). No es de este paso.
6. **`f_budget`** («Lo de más, al mes») lleva la palabra de la fila 2 fuera de `row_more`: si Wilmer elige «El empujón» o «El extra», hay que cambiar dos claves (ES y EN). El constructor lo dejó escrito; lo repito para que no se pierda.
7. **Textos bajo 14 px**: solo dentro de los stickers SVG en Progreso (5,5–11 px: «homecoming», «No. 15»). Es arte preexistente, no CSS de este paso.

## 5. Cómo llegué aquí
Leí el diff completo (844 líneas sin WEBP) y el de las pruebas; comparé contra 6l A y B.1; corrí las siete pruebas y las leí con un parser de JSON (falsos y listas de errores); escribí dos scripts de Playwright propios en vez de confiar en las capturas del constructor; miré 4 capturas a 320 (Deudas noche en «Tarjeta cara» y nombres largos, paso 5, Deudas EN). Pesé más lo medido (números, errores, desbordes, palabras) que la opinión sobre voz. Dudas: si las horas del historial deben irse (MENOR 2) es decisión de Wilmer, no mía. Sesgo posible: el constructor documentó bien sus supuestos y eso inclina a aceptarlos; por eso los listo igual como menores con captura.
