# Adversario · F3 · G0 + D1 dinámico + D2 horas en dos lugares (rama `proto/carril-1`, 062f828…59f6614)

Segunda pasada («Try again»). La rama ya avanzó (HEAD `c8cb991`, con F4 Hoy A y F2 nombre encima), así que todo lo de esta pasada se corrió sobre una copia exacta del final del paso: `git archive 59f6614 app pruebas servidor` en `adv2/head/` (no toqué el worktree ni hice commits). La primera pasada quedó guardada en `adv2/adversario-ronda1.md`.

**Veredicto: un hallazgo BLOQUEA (pequeño, dos claves): el paso quitó «día de pago» donde habla de la persona, y el spec 6l dice que se queda.** Todo lo demás cumple: las siete pruebas pasan leídas valor por valor, no se debilitó ninguna prueba, no hay errores de consola y los números cuadran en todas las pantallas.

## 1. Spec 6l A (F3), punto por punto

| Pide el spec | Estado | Evidencia |
|---|---|---|
| «toca pagar el {día}» para la deuda | Está | `due_day` «toca pagar el {day}», `f_due` «Día que toca pagar (1–31)», `dv_due`, `wz_err_due`. En las filas: «mínimo ₡55,500 · 36% · toca pagar el 5». |
| **«Día de pago» se queda donde habla de la persona («tu día de pago»)** (línea 16 del 6l, entre «las palabras que Wilmer cambió») | **Distinto** | En la base había dos textos donde «día de pago» era de la persona: `ct_today3_b` («…hasta el día de pago») y `ct_today3n_b`. El paso los cambió a «hasta que te paguen». En el diccionario ES de 59f6614 ya no queda **ninguna** «día de pago» (`grep` en `adv2/es.txt`: 0). Ver BLOQUEA 1. |
| La hoja de pagar se llama «Ya pagué»; verbo «anotar» | Está | `sh_pay_h` «Ya pagué», «Anotar el pago», «Pago anotado». `registr` en ES: 0. |
| «plan» solo cuando existe | Está (con matices) | Quedan `ob_h1` (marca) y `wz_rate_unknown_h` («así el plan no te queda corto», dentro de Armá tu plan, mientras se arma). Defendible. |
| Un nombre: lo básico, ahorro de emergencia (con su para qué), gastos del año | Está | «gastos básicos», «colchón», «imprevistos» como nombre: 0 en ES. `brk_fund` queda «Ahorro» en el recibo por espacio a 320 (SUPUESTO 5 del constructor, medido). |
| D1: «cuota» préstamo, «mínimo» tarjeta en filas, hojas y pasos | Está | `payKey(k,d)` con 7 claves, todas con su `_card` y `_loan` en ES y EN. Filas de Deudas: ninguna con la palabra equivocada en 12 combinaciones. Formulario: la etiqueta cambia al tocar el tipo (`['Pago mínimo al mes','Cuota al mes']`, EN `['Minimum payment a month','Installment a month']`). Armá tu plan: editar el préstamo en el paso 1 muestra «Cuota del mes». |
| «pagos» con varias, tres textos exactos; pregunta del paso 2 igual | Está | `wz2_fact`, `ct_debts2_b`, `plan_budget_min` con el texto del spec; `wz2_h` sin cambio. |
| «Tu pago a deudas» desaparece; Tu plan con tres filas; la palabra de la fila 2 en UNA clave | Está (con nota) | `#planSum`: «Tus pagos / Lo de más / Al mes, en total»; `row_more` es una clave (Tu plan y paso 5). `f_budget` («Lo de más, al mes») también la lleva: si Wilmer cambia la palabra, son dos claves. Quedan «pago a deudas» en otros tres textos (ver MENOR 1). |
| D2-A: horas solo en el número grande de Hoy y en Progreso | Está | Barrido de texto en Deudas, Tu plata, «Debés en total», recibo, ¿Y si…? (pago extra, salario), paso 5: 0 horas, en «Tarjeta cara» y en el de siempre. Quedan horas en el historial de la hoja de la deuda, en «Ya pagué» (horas que vuelven, SUPUESTO 3) y en el paso 4 (SUPUESTO 4, lo reescribe Camino C del carril 2). |
| «horas de trabajo» fuera de la voz de la casa; «horas a casa» en Progreso | Está | `ct_today1_t` «Tu deuda, en horas de trabajo», `hours_sub` «a {hourly} la hora de trabajo». «horas de tu vida» solo en `eb_hours` (Hoy) y `ob_reveal_eb` (bienvenida). `prog_hours` «horas a casa». |
| Regla 5 (sin `(?<`) | Está | `grep -c '(?<'` = 0. |
| Regla 6 (`esc()`) | Está | En las líneas `+` del diff, ningún `.name` sin `esc(`. Nombres con `<b>x</b> &amp; más` salen como texto (captura `adv-largos-320-dark-deudas.png`). |
| Regla 7 (paridad) | Está | `invariantes.py`: es 784 / en 784, `ok: true`. Ninguna clave usada con `t('…')` falta en ES (las únicas «faltantes» son prefijos que se arman con un sufijo, como `tip`, `ach_`: ya estaban así). |
| Regla 10 | No aplica | `simulate`, `rank` y `mins` no se tocaron. |
| CSS / nada bajo 14 px | No aplica | El diff no trae ningún `font-size`. |

## 2. Pruebas corridas (sobre 59f6614, Chromium 1194), leídas valor por valor

| Prueba | Exit | Claves | Falsos | Errores de consola |
|---|---|---|---|---|
| invariantes.py | 0 | 9 (i1–i8; i18n es 784 / en 784, ok) | ninguno; `i6_leaks: []`; undo, confirmación y recorrido ok | `[]` |
| wiztest.py | 0 | 26 | `after.banner=false`: también da `false` en la base 68f1d83 (`adv/base/wiz-base.txt`); el aviso se va al terminar el plan. `layout_problems: []` | `[]` a 390/360/320 |
| v725test.py | 0 | 106 | ninguno | `[]` |
| v727test.py | 0 | 86 | ninguno | `[]` |
| v734test.py | 0 | 48 | ninguno | `[]` en los 7 grupos |
| hoytest.py | 0 | 43 | ninguno | `[]` |
| journey.py | 0 | 27 | ninguno; `toggle_failures: []` | `[]` |

Logs: `adv2/log-*.txt`; lector: `adv2/rd.py`.

**¿Se debilitaron pruebas?** No. El diff de `pruebas/` son 17 líneas en 4 archivos. Ningún assert ni caso borrado. En `hoytest`, `v725test` y `v734test` solo cambia el texto esperado. En `v727test`, `total_hours_match_hoy_*` y `debt_hours_one_count` pasan de «las horas de cada fila suman las de Hoy» a «no hay horas en las filas, en el anillo ni en la hoja, **y** `debtHours()` suma lo mismo que Hoy»: sigue verificando la cuenta y además la conducta nueva. `rev_toast_matches` (horas de la vista previa = las del aviso) no cambió.

## 3. Intentos de romperlo

Script `adv2/adv_head.py`, apuntado a la copia de 59f6614. Seis escenarios («Tarjeta cara», «Muchas deudas pequeñas», una sola deuda, sin lo básico, nombres largos con HTML, inglés), cada uno a 320 de noche y 430 de día, 14 pantallas por combinación. Las capturas `adv-*.png` quedaron regeneradas desde esa copia. Aparte, `adv2/probe.py` y `adv2/ev.py`.

- Errores de consola: `[]` en las 12 combinaciones.
- Desbordes a 320: ninguno.
- Números: en las 12 combinaciones, Tu plan da `Tus pagos + Lo de más = Al mes, en total = S.budget`. También cuadran «Debés en total» = `totalDebt()`, Hoy = `debtHours()` sumado (1,268 / 273 / 764 / 1,935 h), Progreso = `hoursFloor()` y Tu plata = `freeCash()`.
- Palabras viejas en pantalla (ES): ninguna de vence, registr, gastos básicos, colchón, imprevistos, Tu pago a deudas, los mínimos, ⟨, undefined, NaN.
- Gasto sorpresa de ¿Y si…? (5 montos × 3 ejemplos): sale «salen del pago a deudas» (MENOR 1).
- Una sola tarjeta: Tu plan dice «Tus pagos ₡55,500» y «₡30,000 más que tus pagos», mientras la hoja «Cambiar mi pago» dice «Tu mínimo es ₡55,500» (MENOR 2).

## 4. Hallazgos

### BLOQUEA

1. **«Día de pago» ya no está donde habla de la persona, y el spec dice que se queda.** El spec 6l A, F3, en «las palabras que Wilmer cambió», dice: «**«Día de pago» se queda** donde habla de la persona («tu día de pago»); para la deuda, «toca pagar el {día}»». El commit `062f828` cambió los únicos dos textos donde la persona tenía su «día de pago»: `ct_today3_b` («…hasta el día de pago» → «…hasta que te paguen») y `ct_today3n_b` (igual). `f_payday` ya decía «Día en que te pagan» desde antes. El resultado: en ES no queda ninguna «día de pago». Hizo lo que pedía la base de G0 («cuando te pagan» para la persona), pero no aplicó lo que Wilmer cambió encima.
   - Reproducir: `grep -o 'ct_today3_b:"[^"]*"\|ct_today3n_b:"[^"]*"\|f_payday:"[^"]*"' app/index.html` en 59f6614 (y sigue igual en `c8cb991`). Salida de `adv2/ev.py`: `["Es un cálculo: lo que te queda de tu salario hasta que te paguen. …", "Anotá lo básico y te decimos cuánto te queda hasta que te paguen.", "Día en que te pagan"]`.
   - Arreglo: devolver «día de pago» donde es de la persona (`ct_today3_b`, `ct_today3n_b`: «…hasta tu día de pago») y decidir si el campo de Ajustes `f_payday` pasa a «Tu día de pago». Ajustes B del mismo spec ya lo escribe así: «Día de pago › 15». En ES y en EN (el EN ya dice «payday»), con la prueba que lo verifique.
   - Nota honesta: la tarea computada pone «tu día de pago / cuando te pagan» como equivalentes, y la frase de G0 (línea 13 del spec) dice «cuando te pagan». Lo clasifico BLOQUEA porque la línea 16 es la palabra de Wilmer, escrita para corregir justamente esa parte de G0, y el paso la dejó sin ningún lugar. Si la unión decide que «hasta que te paguen» basta, baja a MENOR. Pero la decisión tiene que ser de Wilmer, no quedar implícita.

### MENOR

1. **«pago a deudas» sigue en tres textos**: `wi_surprise_same` y `wi_surprise_part` («Los otros ₡250,000 salen del pago a deudas…», ¿Y si…? → Gasto sorpresa; captura `adv-r2-ysi-sorpresa-320-dark.png`) y `brk_debts` «Pago a deudas» en el recibo (SUPUESTO 6 del constructor, declarado). El spec quita el rótulo de Tu plan, no prohíbe la frase. Pero G0 busca un nombre por cosa, y el nombre que Wilmer sacó sigue en dos frases que el constructor no mencionó. Sugerencia: «…salen de lo que pagás al mes».
2. **Una sola deuda: Tu plan dice «Tus pagos» y «más que tus pagos»** cuando es un solo mínimo o una sola cuota. El paso 2 y «Cambiar mi pago» sí dicen «Tu mínimo es…». El spec reserva «pagos» para cuando son varias. Reproducir: `loadDemo('base');S.debts=[S.debts[0]];…;tab='debts'` (`adv2/probe.py`, `one_card_plan`). También en el paso 5 con un préstamo (`adv-una-320-dark-paso5.png`: «Tus pagos ₡165,000»).
3. **Paso 4 y la hoja «¿Cuál me conviene?» siguen en horas y con «Orden de ataque» / «caminos»** (SUPUESTO 4; los reescribe Camino C + D3-A en el carril 2). Hay que cerrarlo en la unión.
4. **Horas en el historial de la hoja de la deuda y en «Ya pagué»** («37 h», «7 h», «Eso son 4 horas a casa»). SUPUESTO 3: son horas que vuelven, la voz del tarrito. La hoja vive en Deudas: que Wilmer diga si se quedan.
5. **Inglés**: `plan_budget` dice «That extra goes to one debt at a time». Usa «extra» para lo de más, la palabra que el spec reserva para «Me cayó plata extra» (en ES dice «Eso de más»). Y el verbo «anotar» tiene cuatro traducciones: write down, save, record, log.
6. **`f_budget` también lleva «Lo de más»**: si Wilmer elige otra palabra, son dos claves (ES y EN), no una. El constructor lo dejó escrito.
7. **Tercera fila de Tu plan**: la sección A dice «Tus pagos al mes, con lo de más»; la B.1 (las filas escritas) dice «Al mes, en total». El constructor tomó B.1. Es razonable, pero que Wilmer lo confirme.

## 5. Archivos

- Copia probada: `adv2/head/` (59f6614). Logs de pruebas: `adv2/log-*.txt`, `adv2/exits.txt`. Resultados: `adv2/adv_head.json`, textos por pantalla `adv2/texts-*.json`.
- Capturas: `adv-{cards,small,una,sinbasico,largos,en}-{320-dark,430-light}-*.png` (168) y `adv-r2-ysi-sorpresa-320-dark.png`.

## 6. Cómo llegué aquí

- **Qué supuse.** El paso termina en 59f6614 (los commits de después son F4 y F2), así que probé esa versión exacta y no la rama de hoy.
- **Qué pesé más.** Lo medido: números, errores, desbordes y palabras. También el texto literal del spec 6l contra el diccionario.
- **Dónde dudo.** El BLOQUEA sale de dos líneas del spec que se pisan (G0: «cuando te pagan»; Wilmer: «Día de pago se queda»). Leí que la segunda manda porque está entre «las palabras que Wilmer cambió», y porque ninguna de las dos pasadas anteriores la había chequeado.
- **Sesgo posible.** Esta pasada vino a contradecir la primera («sin bloqueantes»), y eso empuja a encontrar algo. Por eso dejé el hallazgo con su lectura alternativa escrita.
- **Skills.** No usé ninguno: es una revisión con pruebas y Playwright, y ninguno de la lista aplica (`code-review` revisa bugs de código, no textos contra el spec).
