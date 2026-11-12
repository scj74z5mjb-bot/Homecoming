# Adversario 2 · F3 · G0 + D1 dinámico + D2 horas en dos lugares (rama `proto/carril-1`, HEAD `3e41e8b`)

Esta es la verificación número 2. Primero revisé que lo que marqué en `adversario.md` quedara arreglado. Después busqué hallazgos nuevos.

Todo se corrió sobre copias exactas hechas con `git archive`, sin tocar el worktree ni hacer commits:
- `adv3/head/`: `3e41e8b`, el final de la ronda 1.
- `adv3/prev/`: `c8cb991`, antes de la ronda 1.
- `adv3/f3end/`: `59f6614`, el final de F3.
- `adv3/base/`: `68f1d83`, la base del paso.

**Veredicto: un hallazgo BLOQUEA, y es nuevo.** Una deuda que ya está en ₡0 sigue diciendo «toca pagar el {día}» en Deudas. Lo trajo el cambio de G0 (`062f828`). La primera verificación no lo vio. El bloqueante anterior («día de pago») quedó bien arreglado. Las 10 pruebas que corrí pasan, leídas valor por valor, salvo un `false` que ya fallaba en la base (`v729test`). No hay errores de consola y los números cuadran en las 20 combinaciones.

## 1. Lo que marqué en la verificación 1: estado

| # | Hallazgo | Estado | Evidencia |
|---|---|---|---|
| BLOQUEA 1 | «Día de pago» debe quedarse donde habla de la persona | **Arreglado** (`f98b841`) | `ct_today3_b` / `ct_today3n_b`: «…hasta tu día de pago» (EN «until your payday»); `f_payday`: «Tu día de pago» (EN «Your payday»). Lo comprobé en el recorrido de Hoy, con lo básico y sin él, en ES y EN, a 320 y 430, de día y de noche (`adv3/foco2.json`; capturas `adv-r3-recorrido-hasta-*`). En Ajustes, a 320 la fila de dos campos queda pareja abajo: los inputs terminan en 337/337 px, «Lo básico al mes» ocupa 2 líneas y «Tu día de pago» 1 (`adv-r3-ajustes-dia-de-pago-*`). La prueba nueva de `hoytest` (`tour_until_says_payday`, `settings_says_your_payday`) da `true`. Para la deuda sigue «toca pagar el {día}». |
| MENOR 1 | «pago a deudas» en ¿Y si…? | **Arreglado** (`668f356`) | «…salen de lo que pagás a tus deudas…» (`adv-r3-ysi-sorpresa-*`). Queda `brk_debts` «Pago a deudas» en el recibo (SUPUESTO 6, lo decide Wilmer). |
| MENOR 2 | Con una sola deuda, Tu plan decía «Tus pagos» | **Arreglado** en Tu plan y en el paso 5 (`3810ea8`) | Una tarjeta: «Tu mínimo ₡55,500 / Lo de más ₡30,000 / Al mes, en total ₡85,500», «…más que tu mínimo. Eso de más baja tu deuda más rápido.». Un préstamo: «Tu cuota». Pago justo: «justo lo necesario». Pago corto: «tu mínimo es… para cubrirlo». Inglés: «Your minimum payment», «Your installment». El paso 5 igual (`adv-r3-tu-plan-*`, `adv-r3-paso5-*`). `v725test`: las 9 `one_word_*` en `true`. **Siguen en plural** con una sola deuda, como el constructor ya dejó escrito: Tu plata «Tus pagos de este mes» con un préstamo y ¿Y si…? «Primero hay que cubrir tus pagos» con una tarjeta corta (`adv3/adv.json`, `plural_with_one`), además de `wz3_gap_pay`, `wi_job_r` y `r_short_b`. |
| MENOR 3 | Paso 4 y «¿Cuál me conviene?» con horas y apodos | Sin cambio | SUPUESTO 4: lo reescribe el carril 2 (Camino C + D3-A). |
| MENOR 4 | Horas en el historial de la hoja de la deuda y en «Ya pagué» | Sin cambio | SUPUESTO 3: lo decide Wilmer. Sigue en las 20 combinaciones (`hours_outside`). |
| MENOR 5 | EN: «extra» en `plan_budget`; «anotar» con cuatro traducciones | `plan_budget` arreglado (`3dbaf5d`). «anotar»: sin cambio, con propuesta escrita | Barrido del diccionario: ninguna clave EN dice «extra» si su ES no lo dice. |
| MENOR 6 | La palabra de la fila 2 vive en más de una clave | Sin cambio y algo peor | Ahora son tres: `row_more`, `f_budget` y además `r_short_b` («podés bajar el ahorro o **lo de más** que ponés a deudas»). Ver MENOR N5. |
| MENOR 7 | Tercera fila: «Al mes, en total» o «Tus pagos al mes, con lo de más» | Sin cambio | Que lo confirme Wilmer. |

## 2. Spec 6l A (F3), punto por punto en HEAD

| Pide el spec | Estado |
|---|---|
| «toca pagar el {día}» para la deuda | Está. **Pero también sale en las deudas en ₡0** (BLOQUEA N1). |
| «Día de pago» se queda para la persona («tu día de pago»); «cuando te pagan» | Está (recorrido y Ajustes). «Hasta que te paguen» sigue como título. |
| La hoja se llama «Ya pagué»; verbo «anotar» | Está en ES. `registr`: 0. |
| «plan» solo cuando existe | Está. `sy_join_replace` pasa a «…por los del respaldo» (y `synctest` se actualizó a eso). |
| Un nombre: lo básico, ahorro de emergencia (con su para qué), gastos del año | Está. «gastos básicos» y «colchón» dan 0. «imprevisto» solo aparece como el para qué. |
| Las 8 claves que G0 no listó | Está. Son las mismas 8 del crítico (`f3-nombres-4-sintesis.md:33`), con lo que hizo cada una. |
| D1: cuota (préstamo) o mínimo (tarjeta) en cada fila, hoja y paso | Está. 0 filas con la palabra equivocada en 20 combinaciones. El formulario cambia la etiqueta al tocar el tipo (ES `Pago mínimo al mes`/`Cuota al mes`, EN `Minimum payment a month`/`Installment a month`). Todas las bases de `payKey` tienen `_card` y `_loan` en ES y EN. |
| «pagos» para varias: los tres textos exactos; la pregunta del paso 2 igual | Está: `wz2_fact`, `ct_debts2_b`, `plan_budget_min` y `wz2_h` sin cambio. |
| «Tu pago a deudas» desaparece; tres filas; palabra de la fila 2 en UNA clave | El rótulo desapareció y las filas suman en todas las combinaciones. La palabra está en tres claves (MENOR N5). «tu pago del mes», que G0 también quitaba, sigue en tres claves (MENOR N2). |
| D2-A: horas solo en el número grande de Hoy y en Progreso | Está, con los SUPUESTOS 3 y 4 de antes. En Deudas, «Debés en total», Tu plata, el recibo, ¿Y si…? y el paso 5 hay 0 horas. |
| Reglas 5, 6, 7 y 10 | Sin `(?<` (0). Esta ronda no pinta ningún nombre nuevo, así que la regla 6 no está en juego, y los nombres con HTML siguen saliendo como texto (`largos`). Paridad 797/797, sin claves sueltas. Ninguna clave usada con `t('…')` falta. `simulate`, `rank` y `mins` no se tocaron, y `mathcheck` pasa igual. |
| CSS y tamaños bajo 14 px | La ronda no toca CSS (0 líneas con `font-size` o `px;`). Lo único bajo 14 px son las letras de los stickers SVG de Progreso, que son arte. |

## 3. Pruebas que corrí (HEAD `3e41e8b`, Chromium 1194), leídas valor por valor

| Prueba | Exit | Claves (hojas) | `false` | Errores de consola |
|---|---|---|---|---|
| invariantes.py | 0 | 11: i1–i8 `true`, `i6_leaks: []`, i18n es 797 / en 797 `ok`; deshacer 6→5 con 9,200,000; confirmación ok; recorrido ok | ninguno | `[]` |
| wiztest.py | 0 | 43 | `after.banner`: igual en la base 68f1d83, ya visto en la verificación 1 | `[]` a 390/360/320; `layout_problems: []` |
| v725test.py | 0 | 157 (las 9 `one_word_*` nuevas en `true`) | ninguno | `[]` en todos los grupos |
| v727test.py | 0 | 86 | ninguno | `[]` |
| v734test.py | 0 | 48 | ninguno | `[]` |
| hoytest.py | 0 | 53 (`tour_until_says_payday`, `settings_says_your_payday` en `true`) | ninguno | `[]` |
| journey.py | 0 | 27 | ninguno; `toggle_failures: []` | `[]` |
| v729test.py | 1 | 98 | solo `tour_never_covers`. **Lo corrí en la base 68f1d83 y falla igual** (`adv3/base-v729.txt`): no es de F3 | `[]` |
| synctest.py | 0 | 41 | ninguno | `[]` |
| mathcheck.py | 0 | 240 + 400 escenarios, 0 diferencias, `split_sum_bad: 0` | — | — |
| achtest.py | 1 | traceback en `#hoursCard .big` | — | Falla igual en `c8cb991` (antes de la ronda 1): es de F4 Hoy A, no de F3 |

Logs: `adv3/log-*.txt`, `adv3/exits.txt`. El lector es `adv3/rd.py`.

**¿Se debilitó alguna prueba?** No. Comparé `c8cb991` con HEAD:
- Ninguna clave `R[...]` desapareció. Cambiaron de 45→48 en hoytest y de 101→105 en v725test; quedaron iguales en v729test (84), synctest (41), v727test, v734test, wiztest y journey.
- Los `assert` quedaron iguales.
- En v729test, los tres cambios solo tocan el texto esperado, y cada uno sigue buscando una frase propia de la conducta: «Día que toca pagar», «menos de intereses», «Tus pagos».
- En synctest, el cambio es «…por los del respaldo».

## 4. Intentos de romperlo

Script `adv3/adv.py` (resultado en `adv3/adv.json`, textos por pantalla en `adv3/texts/`). Corrí 10 escenarios, cada uno a 320 de noche y a 430 de día: «Tarjeta cara», «Muchas deudas pequeñas», una tarjeta, un préstamo, deudas pagadas con una viva, una tarjeta con el pago corto, sin lo básico, nombres largos con HTML, inglés e inglés con un préstamo. Miré 17 pantallas y hojas por combinación. Aparte: `adv3/foco.py` (capturas puntuales sin el aviso flotante), `adv3/cero.py` y `cero2.py` (deudas en cero) y `adv3/plural.py`.

- Errores de consola: `[]` en las 20 combinaciones y en las 16 de `foco.py`.
- Desbordes horizontales: ninguno.
- Números en las 20 combinaciones:
  - Tu plan: `Tus pagos + Lo de más = Al mes, en total = S.budget`.
  - Paso 5: las tres filas suman `wiz.budget` (salvo con el pago corto, donde el paso 5 no muestra filas: ese estado solo se alcanza saltando al paso 5 desde código, porque el paso 2 nunca deja el pago bajo los mínimos).
  - «Debés en total» = `totalDebt()`.
  - Hoy = `debtHours()` = deuda ÷ valor de la hora (1,268 / 273 / 74 / 764 / 1,935 h).
  - Progreso = `hoursFloor()`.
  - Tu plata = `freeCash()`.
- Palabras viejas en pantalla (ES): ninguna de `registr`, `gastos básicos`, `colchón`, `Tu pago a deudas`, `pago a deudas` (fuera del recibo), `Vence`, `los mínimos`, `Mínimos y cuotas`, `Día de pago` (para la deuda), `⟨`, `undefined`, `NaN`.
- En EN, «debt payments» sale en Ajustes, en la descripción del ejemplo «Tight payment» (`demo_tight_b`). Su ES dice «los pagos de las deudas». No es el rótulo quitado.

## 5. Hallazgos nuevos

### BLOQUEA

**N1. Una deuda en ₡0 dice «toca pagar el {día}» en Deudas.**
- **Qué pasa.** En «Tus deudas», cada fila pinta `t(payKey('min_mo',d)) · t('due_day')` para todas las deudas, sin mirar el saldo. Está en `vDebts()`: `S.debts.map(d=>…<small>${t(payKey('min_mo',d),…)} · ${t('due_day',{day:esc(d.due)})}</small>…)`.
- **Qué cambió.** En la base, `due_day` decía «día {day}», un dato neutro. G0 (`062f828`) lo cambió a «toca pagar el {day}», que es una instrucción. Una deuda pagada sigue en la lista hasta que la quitás, así que cuando alguien termina una deuda (la meta del producto), la app le dice que le toca pagar.
- **Cómo se ve.** «Préstamo Popular · cuota ₡165,000 · 18% · toca pagar el 15 · ₡0».
- **Cómo pasa en la app real.** Pasa con el ejemplo «Muchas deudas pequeñas» que se carga desde Ajustes, y le pasa a cualquiera que pague una deuda completa.
- **Reproducir.** `loadDemo('small');tab='debts';render()`. La fila de «Crédito en la tienda» (saldo 0) dice «mínimo ₡15,000 · 30% · toca pagar el 2». En inglés dice «minimum ₡15,000 · 30% · due on the 2».
- **Comparación entre versiones** (`adv3/cero.py`):
  - base: «mín. ₡15,000 · 30% · día 2»
  - f3end y HEAD: «mínimo ₡15,000 · 30% · toca pagar el 2»
- **Capturas.**
  - `adv-r3-deuda-en-cero-320-dark.png`
  - `adv-r3-deuda-en-cero-small-430-light-es.png`
  - `adv-r3-deuda-en-cero-small-320-dark-en.png`
  - `adv-r3-deuda-en-cero-pagadas-430-light-es.png` (dos préstamos en ₡0 con «toca pagar el 15» y «toca pagar el 20»)
- **Lo que sí está bien.** La hoja de la deuda en cero dice primero «Esta deuda ya está en cero.» (`adv-r3-deuda-en-cero-hoja-320-dark.png`). Hoy, «Pagos de este mes» y «Cuánto va a cada deuda» solo muestran «toca pagar» para lo pendiente.
- **Por qué BLOQUEA.** El paso mismo hace que la app diga algo falso sobre la plata, en el estado al que todos quieren llegar. Para alguien sin educación financiera, «mínimo ₡15,000 · toca pagar el 2» se lee como «pagá ₡15,000 el 2».
- **Arreglo de una condición, sin texto nuevo.** En la fila, si `d.balance<=.005`, no pintar `· toca pagar el {día}` (y, si se quiere, tampoco el mínimo). Si se quiere decir algo, ya existe `dh_zero` «Esta deuda ya está en cero.» en ES y EN. Hace falta una verificación en v725test o v727test: la fila de una deuda en cero no dice «toca pagar».
- **Lectura alternativa.** Si la unión decide que las deudas en cero salen de la lista o se agrupan aparte, baja a MENOR. Hoy no pasa ninguna de las dos cosas.

### MENOR

- **N2. «tu pago del mes» sigue en tres claves, y G0 dice que desaparece.** G0 (`f3-nombres-1-propuesta.md:121`): «"Total al mes", "Cuánto pago al mes", "tu pago del mes" y "la plata del mes" desaparecen».
  - El constructor lo quitó de `wz4_b`, `sheet_snow_b`, `sheet_aval_b` y `mn_o_debts_s`.
  - Quedan `plan_split_sum` («Suman ₡420,000, tu pago del mes. Es la misma lista…», visible en Deudas → Tu plan debajo de «Cuánto va a cada deuda», en todas las combinaciones), `plan_split_left` y `plan_split_over`.
  - También queda `sh_budget_h` «Cuánto pago al mes», el título de «Cambiar mi pago».
  - No lo marco BLOQUEA porque el nombre que G0 ponía en su lugar («tu pago a deudas») es justo el que Wilmer quitó, y el spec no da otro. Hoy la misma cosa tiene cuatro nombres: «Al mes, en total», «tu pago del mes», «Cuánto pago al mes» y «Cambiar mi pago».
  - Propuesta: «Suman {total}: lo que pagás al mes.» Lo decide Wilmer.
- **N3. EN: «about 1 more months at the end»** (`wi_surprise_part`, ¿Y si…? → Gasto sorpresa, «Tarjeta cara» en inglés con ₡400,000). En ES, `plural()` lo deja en «1 mes más». En EN la regla no atrapa «1 more months».
  - Viene de antes: sale igual en la base y en `c8cb991` (`adv3/plural.py`).
  - La ronda 1 tocó esta misma clave y no lo arregló.
  - Captura: `adv-r3-ysi-sorpresa-320-dark-en.png`.
  - Arreglo: una regla EN en `plural()` («1 more months» → «1 more month») o reescribir la frase.
- **N4. `f_payday` «Tu día de pago».** Las otras etiquetas de esa sección de Ajustes no llevan «Tu» («Lo básico al mes», «Ahorro al mes», «Horas que trabajás al mes»). El mismo spec escribe el campo como «Día de pago › 15» (6l B, 4b).
  - «Día de pago» cumple la línea de Wilmer y calza con sus vecinas. Es una opinión.
  - Ojo para la unión: el carril 2 (Ajustes B) toca la misma clave, y `hoytest` ahora espera el texto exacto «Tu día de pago».
- **N5. La palabra de la fila 2 vive en tres claves, no en una.** Son `row_more`, `f_budget` y `r_short_b` («…o lo de más que ponés a deudas…»). Si Wilmer elige «El empujón», hay que cambiar las tres, en ES y EN. Además, `plan_budget*` («Eso de más…») quedaría raro.
- **N6 (fuera de F3, para la unión).**
  - A 320×568, el recorrido tapa casi toda la tarjeta «Hasta que te paguen» (`adv-r3-recorrido-hasta-con-320-dark-es.png`). Es `tour_never_covers`, igual en la base.
  - `achtest` cae desde F4.
  - Ajustes sigue diciendo «Salario neto al mes». F2 solo lo quita de la bienvenida y G0 no lo cubre.

## 6. Archivos

- Copias probadas: `adv3/head/`, `adv3/prev/`, `adv3/f3end/` y `adv3/base/`.
- Logs: `adv3/log-*.txt`, `adv3/base-v729.txt`, `adv3/head-achtest.txt` y `adv3/prev-achtest.txt`.
- Diccionarios: `adv3/head-i18n.json` y `adv3/dict-base-head.txt`.
- Scripts: `adv3/adv.py`, `foco.py`, `cero.py`, `cero2.py`, `plural.py`, `i18n.js`, `dump.js` y `run.sh`.
- Capturas de esta pasada:
  - 340 de `adv-{cards,small,unatarjeta,unprestamo,pagadas,corta,sinbasico,largos,en,enuna}-{320-dark,430-light}-*.png`. Son de página completa: la barra de pestañas y el aviso flotante salen en medio por la captura larga, no por la app.
  - 93 de `adv-r3-*.png`, de la ventana o del elemento, sin el aviso flotante.
  - Las `adv-una-*` y `adv-r2-*` son de la verificación 1 (59f6614) y no se regeneraron.

## 7. Cómo llegué aquí

- **Qué supuse.**
  - Que la verificación 2 cubre las dos cosas: lo que marqué antes y el paso F3 entero tal como queda en HEAD.
  - La rama trae F4 y F2 en el medio. Cada falla la comparé contra `68f1d83` o `c8cb991` antes de atribuirla, y separé lo que es de F3 de lo que no.
- **Qué pesé más.**
  - Lo medido: errores, desbordes, que los números cuadren y las palabras en pantalla.
  - Además, un caso que nadie había probado: deudas en ₡0, que es el estado al que el producto quiere llevar a la persona.
- **Dónde dudo.**
  - El BLOQUEA N1 es de texto, no de cálculo, y la verificación 1 (yo mismo) no lo vio.
  - Lo dejo BLOQUEA porque dice algo falso sobre la plata y el arreglo es una condición. Si la unión ya tiene pensado sacar las deudas en cero de la lista, puede bajar a MENOR.
  - N2 depende de una lectura de G0 que choca con lo que Wilmer quitó.
- **Sesgos posibles.**
  - Esta pasada viene a verificar arreglos, y eso empuja a decir «todo bien». Para compensar, busqué fuera de lo que se tocó.
  - También soy el mismo que no vio N1 la primera vez. No lo suavicé por eso.
- **Skills (regla 11).**
  - Cargué `code-review` en nivel bajo sobre `c8cb991..3e41e8b`. Volvió sin hallazgos («(none)»). No puedo distinguir si eso es «nada que reportar» o una corrida vacía, así que no me apoyo en ella. Tampoco cubre `062f828`, donde nació N1. Quedó fuera la parte de textos contra el spec, que hice a mano.
  - No aplicaban los de documentos, gráficos ni artefactos: este es un informe .md de trabajo que pidió la tarea.
