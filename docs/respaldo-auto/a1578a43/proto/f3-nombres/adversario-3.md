# Adversario 3 · F3 · G0 + D1 dinámico + D2 horas en dos lugares (rama `proto/carril-1`, HEAD `ce94ed4`)

Esta es la verificación número 3. Primero revisé que lo marcado en `adversario-2.md` quedara arreglado. Después busqué hallazgos nuevos.

Todo se corrió sobre copias exactas hechas con `git archive`. No toqué el worktree (`git status` limpio) ni hice commits:
- `adv4/head/` = `ce94ed4` (fin de la ronda 2)
- `adv4/prev/` = `3e41e8b` (antes de la ronda 2)
- `adv4/base/` = `68f1d83` (base del paso)

**Veredicto: no hay bloqueantes.**
- El bloqueante de la verificación 2 (una deuda en ₡0 decía «toca pagar el {día}») quedó bien arreglado y tiene prueba.
- N3 (inglés «1 more months») y N4 («Día de pago») también quedaron bien.
- Las 13 pruebas que corrí pasan, leídas valor por valor. Hay tres excepciones y ninguna viene de F3: dos `false` que ya fallaban en la base y `achtest`, que se cae desde F4.
- No hay errores de consola en ninguna corrida y los números cuadran en las 38 combinaciones.
- Encontré cinco hallazgos MENORES nuevos. El que más vale la pena es de una línea: en inglés, la fila de Deudas dice «due on the 5» sin ordinal.

## 1. Lo que marqué en la verificación 2: estado

| # | Hallazgo | Estado | Evidencia |
|---|---|---|---|
| BLOQUEA N1 | Una deuda en ₡0 decía «toca pagar el {día}» en Deudas | **Arreglado** (`feeeef4`) | Ver el detalle debajo de la tabla. |
| MENOR N3 | EN «about 1 more months» | **Arreglado** (`03842fd`) | Ver el detalle debajo de la tabla. |
| MENOR N4 | `f_payday` «Tu día de pago» | **Arreglado** (`ce94ed4`) | Ver el detalle debajo de la tabla. |
| MENOR N2 | «tu pago del mes» en `plan_split_*` y «Cuánto pago al mes» | Sin cambio | Sigue visible: «Suman ₡420,000, tu pago del mes.» (`adv-v3-tu-plan-320-dark-es.png`). Espera la palabra de Wilmer. |
| MENOR N5 | La palabra de la fila 2 vive en tres claves (`row_more`, `f_budget`, `r_short_b`) | Sin cambio | El constructor explica que juntarlas armaría frases con pedazos (regla 7). Estoy de acuerdo: dejarla así y avisarle a Wilmer que son tres claves. |
| Plural con una deuda | «Tus pagos de este mes» con un préstamo; «tus pagos» en ¿Y si…? con una tarjeta corta | Sin cambio | Sigue: `plural_with_one` en `unprestamo`, `enuna` y `corta` (`adv4/adv.json`). |
| MENOR 3, 4 y 7 de la verificación 1 | Paso 4 con horas y apodos; horas en el historial y en «Ya pagué»; tercera fila | Sin cambio | Son los SUPUESTOS 3 y 4: carril 2 o decisión de Wilmer. |

**Detalle de N1 (`feeeef4`).**
- La fila de una deuda en cero dice exactamente «Esta deuda ya está en cero.» (EN «This debt is already at zero.»). Ya no muestra la cuota, el mínimo ni el día.
- Las deudas con saldo siguen con «cuota/mínimo · tasa · toca pagar el {día}».
- Lo probé con préstamo y tarjeta, en ES y EN, a 320 de noche y a 430 de día. Usé el de siempre con dos deudas en 0 y «Muchas deudas pequeñas» (`adv4/foco.json` `*-cero`, `adv4/adv.json` `pagadas-*`).
- Capturas: `adv-v3-deudas-en-cero-{320-dark,430-light}-{es,en}.png` y `adv-v3-pagadas-320-dark-deudas.png`.
- **Dónde corta el límite.** Con un saldo de 0.004 la fila dice «en cero». Con 0.006 dice la cuota, igual que el resto de la app, porque todo usa el mismo límite `.005` (`adv4/esp.json` `casicero`).
- **La prueba sirve.** Corrí el `v727test` nuevo sobre la copia de `3e41e8b`: falla con `AssertionError: ['zero_debt_row_no_due', 'zero_debt_row_no_due_en', 'surprise_one_more_month_en']` (`adv4/prev-v727-headtest.txt`). Sobre HEAD pasa.

**Detalle de N3 (`03842fd`).**
- «Tarjeta cara» en inglés con un gasto sorpresa de ₡400,000 dice «…about **1 more month** at the end.». En español sigue «1 mes más».
- La regla nueva de `plural()` es `/(^|[^\d.,])1 more months/g`. No tiene lookbehind y no atrapa «11 more months».
- Captura: `adv-v3-ysi-sorpresa-320-dark-en.png`.
- La prueba `surprise_one_more_month_en` falla en `3e41e8b` y pasa en HEAD.

**Detalle de N4 (`ce94ed4`).**
- La etiqueta dice «Día de pago» (EN «Payday»).
- La fila de dos campos queda pareja abajo: los inputs terminan en 337/337 px a 320 y en 537/537 a 430, en ES y EN.
- Capturas: `adv-v3-ajustes-dia-de-pago-*.png`.
- `settings_says_your_payday` falla en `3e41e8b` (`adv4/prev-hoy-headtest.txt`) y pasa en HEAD. Se cambió lo que espera, no se quitó.

## 2. Spec 6l A (F3), punto por punto en HEAD

| Pide el spec | Estado |
|---|---|
| «toca pagar el {día}» para la deuda | Está en ES (filas, «Cuánto va a cada deuda», Hoy, hoja de la deuda «Día que toca pagar», formulario). En EN la fila de Deudas no lleva ordinal: MENOR M1. Las deudas en ₡0 ya no lo dicen. |
| «Día de pago» se queda para la persona; «cuando te pagan» | Está: `ct_today3_b`/`ct_today3n_b` «…hasta tu día de pago», `f_payday` «Día de pago», títulos «Hasta que te paguen». |
| La hoja se llama «Ya pagué»; verbo «anotar» | Está en ES: `registr` da 0. En EN el verbo sigue con cuatro traducciones (MENOR 5 de la verificación 1, sin cambio): aparece «First payment recorded» en Progreso y «you already recorded payments» en el paso 5. |
| «plan» solo cuando existe | Está. En la bienvenida solo quedan `ob_h1` y `ob_promise` (marca, igual que en la base). |
| Un nombre para lo básico, el ahorro de emergencia (con su para qué) y los gastos del año | Está. En ES, `gastos básicos`, `colchón`, `imprevistos`, `Gasto anual` y `Una vez al año` (como rótulo) dan 0. |
| Las 8 claves que G0 no listó | Están en el informe, con lo que se hizo con cada una. |
| D1: cuota (préstamo) o mínimo (tarjeta) | Está. Hay 0 filas con la palabra equivocada en 38 combinaciones. La etiqueta del formulario cambia al tocar el tipo («Pago mínimo al mes» / «Cuota al mes»; EN «Minimum payment a month» / «Installment a month»). Ninguna frase fija de una deuda quedó con una sola palabra: las que dicen «mínimo» o «cuota» son ayudas del tipo o consejos (`wz_type_h`, `tip17`, `tip35`). |
| «pagos» para varias: los tres textos exactos; la pregunta del paso 2 igual | Está: `wz2_fact`, `ct_debts2_b`, `plan_budget_min`; `wz2_h` sin cambio. |
| «Tu pago a deudas» desaparece; tres filas; la palabra de la fila 2 | El rótulo desapareció. Las filas suman `S.budget` en todas las combinaciones. La palabra sigue en tres claves (N5). |
| D2-A: horas solo en el número grande de Hoy y en Progreso | Está, con los SUPUESTOS 3 (historial y «Ya pagué») y 4 (paso 4, carril 2). Deudas, «Debés en total», Tu plata, el recibo, ¿Y si…? y el paso 5 tienen 0 horas en 38 combinaciones. |
| Reglas 5, 6, 7 y 10 | Regla 5: `(?<` da 0. Regla 6: la ronda no pinta texto nuevo del usuario; `esc(d.name)`, `esc(d.id)`, `esc(d.apr)` y `esc(d.due)` siguen en la fila; con nombres con HTML (`<b>x</b>`, nombre «Wilmer <i>y</i>») todo sale como texto en 10 pantallas. Regla 7: paridad 797/797, sin claves sueltas, sin texto en español fuera del diccionario en el código que tocó F3. Regla 10: `simulate`, `rank` y `mins` no se tocaron; `mathcheck` pasa. |
| CSS y tamaños bajo 14 px | La ronda no toca CSS. En las 38 combinaciones no hay texto bajo 14 px fuera de los SVG de los stickers. |

## 3. Pruebas que corrí (HEAD `ce94ed4`, Chromium 1194), leídas valor por valor

| Prueba | Exit | `false` | Errores de consola | Notas |
|---|---|---|---|---|
| invariantes.py | 0 | ninguno | `[]` | i1–i8 `true`, `i6_leaks: []`, i18n es 797 / en 797 `ok`. Deshacer 6→5 con 9,200,000; confirmación ok; recorrido ok. |
| wiztest.py | 0 | `after.banner` | `[]` a 390/360/320 | `after.banner` es igual en la base `68f1d83` (verificaciones 1 y 2). `result_rows_sum` 260000 = `result_budget`; `layout_problems: []`. |
| v725test.py | 0 | ninguno | `[]` | Las 9 `one_word_*` en `true`. |
| v727test.py | 0 | ninguno | `[]` en los 10 grupos | `zero_debt_row_no_due`, `zero_debt_row_no_due_en` y `surprise_one_more_month_en` en `true`. |
| v734test.py | 0 | ninguno | `[]` | |
| hoytest.py | 0 | ninguno | `[]` | `tour_until_says_payday`, `settings_says_your_payday` en `true`. |
| journey.py | 0 | ninguno | `[]` | `toggle_failures: []`. |
| v729test.py | 1 | `tour_never_covers` | `[]` | Falla igual en la base `68f1d83` (`adv3/base-v729.txt`, verificación 2). |
| synctest.py | 0 | ninguno | `[]` | |
| mathcheck.py | 0 | — | — | 240 + 400 escenarios, 0 diferencias, `max_interest_diff_colones: 0`, `split_sum_bad: 0`. |
| margenestest.py | 0 | ninguno | `[]` | 184 pantallas; `fuera`, `anchos` y `dos` vacíos; `pad` simétrico; alturas de campo parejas. |
| botonestest.py | 0 | ninguno | `[]` | `fuera` y `cortado` vacíos en todas. |
| achtest.py | 1 | traceback `#hoursCard .big` | — | Se cae desde `c8cb991` (F4 · Hoy A), no desde F3 (verificación 2). |

Logs en `adv4/log-*.txt` y `adv4/exits.txt`. El lector es `adv4/rd.py`.

**¿Se debilitó alguna prueba?** No.
- Ronda 2 (`3e41e8b..ce94ed4`):
  - En `hoytest`, solo cambió lo que espera `settings_says_your_payday`, que ahora además revisa el EN.
  - En `v727test` se agregaron 4 claves R y dos verificaciones de texto.
  - No se quitó ningún `assert`, ningún caso ni ninguna clave.
- Todo el paso (`68f1d83..HEAD`):
  - Los `assert` quedan iguales en todas las pruebas.
  - Las claves R suben en hoytest (37→45), nametest, v725test, v727test y wiztest.
  - La única clave que desapareció es `hoytest` `steps_before_until`. La reemplazó `steps_after_cards_one_step` en `cf5fc49`, que es F4 · Hoy A, no F3.

## 4. Intentos de romperlo

**Escenarios** (`adv4/adv.py`, resultado en `adv4/adv.json`, textos por pantalla en `adv4/texts/`). Son 14 escenarios en 38 combinaciones, mirando 17 pantallas y hojas en cada una:
- «Tarjeta cara» y el de siempre, cada uno a 320 y 430, de día y de noche;
- «Muchas deudas pequeñas»;
- una tarjeta y un préstamo solos;
- deudas pagadas con una viva;
- una tarjeta con el pago corto;
- sin lo básico;
- nombres largos con HTML;
- inglés con «Tarjeta cara», con «Muchas deudas pequeñas» y con un préstamo.

**Casos aparte** (`adv4/esp.py`, `adv4/esp.json`) y capturas puntuales sin el aviso flotante (`adv4/foco.py`, `adv4/foco.json`):
- seis deudas con nombres largos, en ES y EN;
- sin salario;
- pagar desde Hoy y volver a Deudas;
- saldos de 0.004 y 0.006.

**Lo que salió:**
- **Errores de consola:** `[]` en todas.
- **Desbordes horizontales:** ninguno.
- **Números que cuadran**, en todas las combinaciones:
  - Tu plan: `Tus pagos + Lo de más = Al mes, en total = S.budget`.
  - «Debés en total» = `totalDebt()`.
  - Hoy = `debtHours()`.
  - Progreso = `hoursFloor()`.
  - Tu plata = `freeCash()`.
  - El paso 5 suma `wiz.budget`, salvo con el pago corto. Ese estado ya estaba explicado: solo se llega saltando al paso 5 desde código.
- **Palabras viejas en pantalla (ES):** ninguna de `registr`, `gastos básicos`, `colchón`, `Tu pago a deudas`, `Vence`, `los mínimos`, `Mínimos y cuotas`, `mín.`, `imprevistos`, `⟨`, `undefined`, `NaN`, `Infinity`.
- **Palabras viejas en pantalla (EN):** solo `recorded` (el verbo «anotar» con varias traducciones, ya anotado).
- **Horas fuera de Hoy y Progreso:** solo en la hoja de la deuda (historial), en «Ya pagué» y en el paso 4. Son los SUPUESTOS 3 y 4.

## 5. Hallazgos nuevos

### BLOQUEA

Ninguno.

### MENOR

**M1. En inglés, la fila de «Your debts» dice «due on the 5», sin ordinal.**
- **Dónde está.** `vDebts()` arma la fila con `t('due_day',{day:esc(d.due)})`. Hoy, «Cuánto va a cada deuda» y la hoja de la deuda usan `ordDay(d.due)` («due on the 5th»). La misma pantalla dice «5th» en Tu plan y «5» en la lista de abajo.
- **De dónde viene.** Nació en G0 (`062f828`). En la base, `due_day` EN decía «day {day}», así que el número solo estaba bien.
- **Reproducir.** `loadDemo('small');S.lang='en';tab='debts';render()`. Las filas dicen «installment ₡32,000 · 34% · due on the 5», «… due on the 10», «… due on the 18» y «… due on the 25».
- **Evidencia.** `adv-v3-en-dia-sin-ordinal-320-dark.png`; `adv4/adv.json` `en_bare_day` en las 6 combinaciones en inglés; `adv4/log-v727test.txt` `zero_debt_rows.en`.
- **Arreglo de una línea.** `t('due_day',{day:ordDay(d.due)})`. `ordDay` ya escapa con `esc()` y en español devuelve el número solo. Hoy `filas_ok` de `v727test` busca «due on the » y no lo atrapa. Conviene que también verifique el ordinal.

**M2. A 320 px, el día queda solo en el tercer renglón.**
- **Cómo se ve.**
  - «mínimo ₡60,000 · 36% · toca pagar el / 5» en 4 de 6 filas con nombres largos.
  - En el de siempre: «… toca pagar el / 5».
  - En «Cuánto va a cada deuda»: «cuota · toca pagar / el 22».
- **De dónde viene.** Lo trajo el texto más largo de G0 («día 5» → «toca pagar el 5»). La fila crece a tres renglones y el número se separa de su frase.
- **Evidencia.** `adv-v3-esp-seis-largos-es-320-dark-deudas.png`, `adv-v3-pagadas-320-dark-deudas.png` y `adv-v3-tu-plan-320-dark-es.png`.
- **Arreglo.** Un espacio duro en el diccionario: `toca pagar el {day}` en `due_day` y `due_on`, y `the {day}` en EN. Es texto, no CSS.

**M3. «Debés en total» dice «En 3 deudas.» cuando dos están en ₡0.**
- **Dónde está.** El conteo es `S.debts.length`.
- **De dónde viene.** Viene de la base: `68f1d83` contaba igual. Pero con el arreglo de N1 la contradicción queda a la vista: la tarjeta dice 3 y dos filas abajo dicen «Esta deuda ya está en cero.».
- **Reproducir.** El de siempre con las deudas 2 y 3 en 0.
- **Evidencia.** `adv-v3-pagadas-320-dark-deudas.png`; `adv4/foco.json` `*-cero-total`: «En 3 deudas.» y «Across 3 debts.».
- **Arreglo.** Contar las vivas (`balance>.005`) y esconder la línea con una sola.

**M4. En inglés a 320, la etiqueta «Day the payment is due (1–31)» ocupa tres renglones.**
- **Cómo se ve.** En el formulario de la deuda, al lado sale «Minimum payment a month» en dos. La fila queda pareja abajo (inputs en 411/411 px; margenestest pasa). En ES, «Día que toca pagar (1–31)» ocupa dos.
- **Evidencia.** `adv-v3-editar-card-320-dark-en.png`, `adv4/foco.json` `*-editar-*`.
- **Opinión.** En la base decía «Due day (1–31)». En inglés no hay choque con «Payday», así que podría volver a eso.

**M5. La tabla «clave vieja → clave nueva» no quedó al día.**
- **Qué falta.**
  - `tabla-claves.md` y la tabla grande del informe todavía tienen el valor de la ronda 0 en `ct_today3_b` y `ct_today3n_b` (ES y EN) y en `plan_budget` (EN). Las tres cambiaron en la ronda 1.
  - No incluyen las 6 claves nuevas de la ronda 1 (`row_mins_card/_loan`, `plan_budget_one_card/_loan`, `plan_budget_short_one_card/_loan`) ni el cambio de `wi_surprise_same/_part`.
  - Todo eso sí está en las secciones de cada ronda del informe, pero la unión (6l E) va a leer la tabla.
  - `focus_body` también difiere, pero lo cambió F4 (`cf5fc49`).
- **Cómo lo medí.** Comparé cada fila de la tabla con el diccionario de HEAD.

### Fuera de F3 (para la unión, sin clasificar)

- **Sin salario.** Con `S.salary=0`, Hoy dice «0 h» y «₡16,220,000 · a ₡0 la hora de trabajo» (`adv4/esp.json` `sinsalario`). Pasaba igual en la base con «a ₡0 la hora». F3 solo cambió las palabras.
- **Nombres partidos letra por letra.** A 320, un nombre largo en «Tus deudas» se parte así: «electrodoméstico / s» (`adv-v3-esp-seis-largos-es-320-dark-deudas.png`). Es CSS de antes. `68f1d83` lo arregló solo en «Pagos de este mes».
- **Paso 4.** Al saltar al paso 4 desde código con un plan ya armado, la tarjeta «SUGERIDO» es la más cara y el botón dice «Seguir con «La más pequeña primero»». Es 6e7 A y lo rehace Camino C (carril 2).
- **Pruebas que ya fallaban.** `achtest` (F4), `v729 tour_never_covers` y `wiztest after.banner` (base).

## 6. Archivos

- Copias probadas: `adv4/head/`, `adv4/prev/` y `adv4/base/`.
- Logs:
  - `adv4/log-*.txt`, `adv4/exits.txt`;
  - las pruebas nuevas corridas sobre `3e41e8b`: `adv4/prev-v727-headtest.txt`, `adv4/prev-hoy-headtest.txt`, `adv4/prev-exits.txt`.
- Diccionarios: `adv4/head-i18n.json`, `adv4/base-i18n.json`.
- Scripts: `adv4/adv.py`, `adv4/esp.py`, `adv4/foco.py`, `adv4/run.sh`, `adv4/rd.py`, `adv4/i18n.js` y `adv4/dump.js`.
- Capturas de esta pasada (`adv-v3-*.png`, 523, `device_scale_factor=2`):
  - `adv-v3-{cards,base}-{320,430}-{dark,light}-*`, las dos vistas en las cuatro combinaciones.
  - `adv-v3-{small,unatarjeta,unprestamo,pagadas,corta,sinbasico,largos,en,enpeq,enuna}-{320-dark,430-light}-*`.
  - `adv-v3-esp-*`, de los casos aparte.
  - `adv-v3-{ajustes-dia-de-pago,deudas-en-cero,ysi-sorpresa,editar-card,editar-loan,tu-plan}-*`, de ventana o elemento, sin el aviso flotante.
  - `adv-v3-en-dia-sin-ordinal-320-dark.png`.
  - Las de pestaña son de página completa: la barra de pestañas sale en medio por la captura larga, no por la app.
- Las que miré:
  - `pagadas-320-dark-deudas`, `en-dia-sin-ordinal-320-dark`, `en-320-dark-editar`;
  - `deudas-en-cero-320-dark-en`, `ysi-sorpresa-320-dark-en`;
  - `ajustes-dia-de-pago-320-dark-es`, `cards-320-dark-ajustes`;
  - `esp-seis-largos-es-320-dark-deudas`, `tu-plan-320-dark-es`, `cards-430-light-plata`.

## 7. Cómo llegué aquí

- **Qué supuse.**
  - Que la verificación 3 cubre lo marcado en la 2 y el paso F3 entero tal como queda en HEAD.
  - La rama trae F4 y F2 en el medio. Cada cosa rara la comparé con `68f1d83` o con el commit que la trajo antes de atribuirla.
- **Qué pesé más.**
  - Que cada arreglo tenga una prueba que de verdad falle sin él. Por eso corrí las pruebas nuevas de HEAD sobre la copia de `3e41e8b`: fallan las tres verificaciones de `v727test` y la de `hoytest`.
  - Después, los números, los errores y las palabras en pantalla en más escenarios que antes: seis deudas, sin salario, saldos casi en cero e inglés con «Muchas deudas pequeñas».
- **Dónde dudo.**
  - M1 es un error de inglés de una línea. Lo dejo MENOR porque no dice nada falso: el día es correcto, solo le falta el ordinal. Si Wilmer quiere que el inglés salga a la beta sin errores, se arregla junto con la unión.
  - M3 viene de la base. Lo pongo porque el arreglo de N1 lo dejó a la vista, no porque F3 lo haya roto.
- **Sesgos posibles.**
  - Esta pasada viene a verificar arreglos chicos, y eso empuja a decir «todo bien».
  - Para compensar, busqué en lugares que nadie había mirado (el inglés de la fila, el corte de renglón a 320, el conteo de la tarjeta, la tabla del informe). Igual no encontré nada que contradiga el spec 6l.
- **Skills (regla 11).**
  - Cargué `code-review` en nivel bajo sobre `3e41e8b..ce94ed4`. Volvió vacío («Skill execution completed», sin hallazgos), igual que en la verificación 2. No sé si eso es «nada que reportar» o una corrida que no revisó, así que no me apoyo en ella.
  - La parte de textos contra el spec la hice a mano.
  - No aplicaban los de documentos, gráficos ni artefactos: este es el .md de trabajo que pidió la tarea.
