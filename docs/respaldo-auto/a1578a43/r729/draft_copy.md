# Textos para 5, 6, 12, 14, 23, 24 y 25: propuesta con lo que hace el motor

No toqué nada del repositorio. Solo corrí el motor copiado en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/r729/sim.js` y `sim2.js`.

**Antes de todo:** `app/index.html` tiene cambios sin commit de la tanda 1 de v7.29 (spec 6e8 A). Ya traen los puntos 5, 6, 23 y 25. Abajo, «actual» es lo que hay hoy en el archivo, y digo qué falta o qué está mal.

## Tabla

| Clave | Actual | Propuesto ES | Propuesto EN | Dónde |
|---|---|---|---|---|
| **5** `r_honest` (le pasa `{amount}`) | «Es un cálculo con lo que anotaste, no tu saldo del banco. Si lo básico te cuesta más de lo que anotaste, «Te quedan» baja.» | «Este número sale de lo que anotaste. No es lo que tenés en el banco: la app no ve lo que gastás. Si lo básico te sale más caro, te va a quedar menos de {amount}. Si pasa, tocá «Cambiar» en Lo básico.» | "This number comes from what you entered. It is not what you have in the bank: the app can't see what you spend. If essentials cost more, you will have less than {amount} left. If that happens, tap “Change” on Essentials." | Recibo de «Hasta que te paguen» (`shUntil`), nota del final |
| **5** `r_honest_short` (nueva) | — | «Este número sale de lo que anotaste. No es lo que tenés en el banco. Si lo básico te sale más caro, va a faltar más de {amount}.» | "This number comes from what you entered. It is not what you have in the bank. If essentials cost more, you will be short by more than {amount}." | El mismo recibo, cuando no alcanza |
| **6** `r_h_left` | «Te quedan {amount}» | Queda igual. | "You have {amount} left" | Título del recibo |
| **6** `r_left` | «Te quedan hasta el {payday}» | Queda igual. | "Left until the {payday}" (queda) | Fila total del recibo |
| **6** `brk_left` | «Te queda» | «Te quedan al mes» | "Left each month" | Paso 3 de Armá tu plan (`wizFundPreview`) |
| **23** `wz_rec_aval` | Ya dice «Te recomendamos pagar primero la más cara…» | Queda igual. | Queda igual. | Paso 4 |
| **23** `wz_rec_snow` | «Con la más cara primero ahorrarías {amount}…» | «Si pagás primero la más cara, ahorrás {amount}: unas {hours} horas de trabajo. Es menos de una semana (40 horas). Por eso te recomendamos pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir.» | "If you pay the most expensive first, you save {amount}: about {hours} hours of work. That is less than a work week (40 hours). So we recommend paying the smallest first: you see a debt at zero sooner, and that helps you keep going." | Paso 4 |
| **23** `wz_rec_snow_cheaper` | «…la más pequeña primero también sale más barata… Te la recomendamos.» | «Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te recomendamos pagar primero la más pequeña.» | "With your debts, paying the smallest first is also cheaper: you pay {amount} less interest (about {hours} hours). We recommend paying the smallest first." | Paso 4 |
| **23** `sheet_rule` | «…Si ahorra menos, te recomendamos la más pequeña primero…» | «Cómo recomendamos: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te recomendamos pagar primero la más cara. Si ahorra menos, te recomendamos pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir.» | "How we recommend: if paying the most expensive first saves you a work week (40 hours) or more in interest, we recommend it. If it saves less, we recommend paying the smallest first: seeing a debt at zero soon helps you keep going." | Hoja «¿Qué es?» |
| **25** `wz5_first` | Ya dice «…se suma al de **{next}**.» | Queda igual. | "Then its {min} payment moves to **{next}**." (el "joins" de ahora se entiende mal) | Paso 5 de Armá tu plan |
| **25** `plan_snow` | «…libera {min} al mes para la siguiente.» | «…y libera **{min}** al mes para **{next}**.» | "…and frees **{min}** a month for **{next}**." | Tu plan, en Deudas |
| **24** `cmp_first` (nueva) | — | «La primera en quedar en cero: pagando primero la más pequeña, **{a}** en {m1}. Pagando primero la más cara, **{b}** en {m2}.» | "First to reach zero: paying the smallest first, **{a}** in {m1}. Paying the most expensive first, **{b}** in {m2}." | Tu plan, debajo de la comparación |
| **24** `cmp_first_same` (nueva) | — | «Con los dos caminos, la primera en quedar en cero es **{name}**: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara.» | "With both paths, the first to reach zero is **{name}**: in {m1} paying the smallest first, in {m2} paying the most expensive first." | Tu plan |
| **24** `cmp_aval_saves` | «…Con «la más pequeña» ves la primera deuda en cero antes.» | «Pagando primero la más cara, pagás **{diff}** menos de intereses en total ({hours} horas).» (quitar la segunda frase: la reemplaza `cmp_first`) | "Paying the most expensive first, you pay **{diff}** less interest in total ({hours} hours)." | Tu plan |
| **12** `wi_extra` / `wi_extra_amt` | «Hago un pago extra» / «Pago extra, una sola vez» | «Si me cae plata extra» / «¿Cuánto? (una sola vez)» | "If extra money comes in" / "How much? (one time)" | Chips de «¿Y si…?» |
| **12** `wi_extra_r` | «Ese pago va a {name}. Terminás {months} meses antes…» | «Esa plata va a **{name}**. Terminás **{months}** antes y te ahorrás **{interest}** de intereses ({hours} horas).» ({months} con singular) | "That money goes to **{name}**. You finish **{months}** sooner and save **{interest}** in interest ({hours} hours)." | «¿Y si…?» |
| **12** `wi_extra_none` | «…Baja el saldo, pero no cambia el mes en que terminás.» | «Esa plata va a **{name}**. Te ahorrás **{interest}** de intereses ({hours} horas). El mes en que terminás todo no cambia.» | "That money goes to **{name}**. You save **{interest}** in interest ({hours} hours). The month you finish everything stays the same." | «¿Y si…?» |
| **12** `wi_extra_spill` (nueva) | — | «Con **{need}**, {name} queda pagada. Los otros **{rest}** van a **{next}**. Terminás **{months}** antes y te ahorrás **{interest}** de intereses ({hours} horas).» | "With **{need}**, {name} is paid off. The other **{rest}** goes to **{next}**. You finish **{months}** sooner and save **{interest}** in interest ({hours} hours)." | «¿Y si…?» |
| **12** `wi_extra_spill_same` (nueva) | — | «Con **{need}**, {name} queda pagada. Los otros **{rest}** van a **{next}**. Te ahorrás **{interest}** de intereses ({hours} horas). El mes en que terminás todo no cambia.» | "With **{need}**, {name} is paid off. The other **{rest}** goes to **{next}**. You save **{interest}** in interest ({hours} hours). The month you finish everything stays the same." | «¿Y si…?» |
| **12** `wi_extra_do` (nueva) | — | «Si te cae esa plata, anotala con «Me cayó plata extra» en dos partes: **{need}** a {name} y **{rest}** a {next}.» | "If that money comes in, log it with “Extra money came in” in two parts: **{need}** to {name} and **{rest}** to {next}." | «¿Y si…?», debajo |
| **12** `wi_extra_all` (nueva) | — | «Con **{need}** quedan pagadas todas tus deudas. Los otros **{rest}** son tuyos: ponelos en tu ahorro.» | "With **{need}** all your debts are paid off. The other **{rest}** is yours: put it in your savings." | «¿Y si…?» |
| **14** `wz3_b` | «…La meta es juntar 3 meses de gastos básicos. Cero también vale por ahora.» | «Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora.» | "Emergency savings keep a surprise from turning into new debt. Start small. First step: one week of essentials. Then one month. Zero is fine for now." | Paso 3 |
| **14** `sav_hero_zero` | «…Empezá con lo que sea; un mes de gastos básicos es la primera meta.» | «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.» | "No emergency savings yet. Start with what you can: any amount counts." | Ahorro |
| **14** `sav_step` (reemplaza `sav_goal`) | «La meta son 3 meses, {goal}…» | «Tu siguiente paso: **{step}** ({goal}). Te faltan {missing}. Guardando {monthly} al mes, llegás en {when}.» | "Your next step: **{step}** ({goal}). You need {missing} more. Saving {monthly} a month, you get there by {when}." | Ahorro |
| **14** `sav_step_nomo` (nueva) | — | «Tu siguiente paso: **{step}** ({goal}). Cuando te paguen, apartá lo que puedas.» | "Your next step: **{step}** ({goal}). When you get paid, set aside what you can." | Ahorro, sin aporte mensual |
| **14** `step_w` / `step_1` / `step_2` / `step_3` | — | «una semana de lo básico» / «un mes de lo básico» / «dos meses de lo básico» / «tres meses de lo básico» | "one week of essentials" / "one month…" / "two months…" / "three months…" | Ahorro |
| **14** `goal_3` | «Meta: tres meses» | «Siguiente paso: {step}» | "Next step: {step}" | Barra de Ahorro |
| **14** `fund_step_toast` (nueva) | — | «¡Llegaste a {step}! Lo siguiente: {next}.» | "You reached {step}! Next: {next}." | Aviso al agregar ahorro |
| **14** `sav_skip` (nueva) | — | «¿Este mes no pudiste guardar? Está bien. Tu plan sigue igual.» | "Couldn't save this month? That's fine. Your plan stays the same." | Ahorro, si el último mes fue 0 |

## Cómo reparte el motor la plata de una sola vez (punto 12)

Revisé `simulate` y la llamada en `shWhatIf`. La plata de una sola vez entra al mes 1 como `pot = budget + oneTime` y recorre el orden de ataque. Lo que pasa del saldo de la primera deuda **sí se pasa a la siguiente**.

Con el ejemplo de siempre (pago de ₡520,000 al mes):

| Plata de una vez | Terminás | Intereses que ahorrás |
|---|---|---|
| ₡450,000 | 2 meses antes | ₡335,118 |
| ₡700,000 | 2 meses antes | ₡497,453 |
| ₡1,000,000 | 3 meses antes | ₡683,200 |

Lo que se «congela» son tres cosas:
- **Los meses van por escalones.** El final depende del Carro, así que de ₡450,000 a ₡700,000 sigue diciendo «2 meses antes».
- **El texto siempre nombra solo la primera deuda:** «Ese pago va a Tarjeta BAC», aunque parte vaya al Préstamo Popular.
- **`wi_extra_none` esconde los intereses que sí ahorrás.** Con ₡100,000 el ahorro es ₡80,401 y no lo dice.

Dos detalles más:
- **Para pagar la tarjeta no hacen falta ₡620,000.** En el motor bastan ₡498,600: saldo 620,000 + intereses del mes 18,600 − 140,000 que el plan ya le da ese mes. `{need}` tiene que salir de `alloc` (`trace`) del mismo motor, no del saldo.
- **Incongruencia:** «Me cayó plata extra» aplica la plata a una sola deuda y la vista previa corta en el saldo (`Math.min(v,d.balance)`). El simulador supone que el resto pasa a la siguiente, la app real no. Por eso propongo `wi_extra_do`: decirle a la persona que lo anote en dos partes. Arreglar el flujo para que reparta solo es otra decisión suya.

## Cuál cae primero en cada camino (punto 24)

En «Tarjeta cara» la primera en caer es la misma en los dos caminos, pero en momentos muy distintos:
- pagando primero la más pequeña: Préstamo de la cooperativa, en 9 meses;
- pagando primero la más cara: la misma, en 20 meses (cae sola, con su mínimo).

Por eso van dos claves: `cmp_first_same` y `cmp_first`. La frase de ahora, «con la más pequeña ves la primera en cero antes», es cierta pero no dice cuánto antes.

## Errores que encontré de paso

1. **«1 meses».** `monthsLabel` usa `wz_in` («{n} meses») sin singular: el paso 5 puede decir «queda en cero en 1 meses (octubre 2026)». `wi_extra_r` dice «Terminás 1 meses antes» con ₡150,000 en el ejemplo. `wi_raise_r` y `wi_surprise_part` tienen lo mismo. Ya existen `month_one` y `one_month`.
2. **Falta `sheet_rule`.** El spec 6e8 A pide «pagar» también en la hoja de cada camino, y el cambio sin commit no la tocó (ES y EN siguen con «la más pequeña primero»).
3. **`wz5_first` con nombre vacío.** Si ninguna deuda queda en cero después de la primera (todas caen el mismo mes), `{next}` sale vacío y se ve «se suma al de ». En ese caso debería usar `wz5_one`.
4. **Palabras prohibidas en `tips`.** La segunda frase del consejo dice «Si te sobra plata… un pago extra»: rompe la regla de «extra» y la de «lo que sobra».
5. **Metas del ahorro.** El punto 14 necesita dos decisiones suyas:
   - ¿«Una semana» = lo básico ÷ 4? Eso es una decisión de producto, no un dato.
   - ¿Un logro nuevo «Una semana de colchón»? Pide sticker nuevo. Si no, alcanza con el aviso `fund_step_toast`.

## Fuente

- **«Thriving Residents, Thriving Cities: Family Financial Security Matters for Cities»**, Urban Institute (McKernan y otros), 2016. https://www.urban.org/research/publication/thriving-residents-thriving-cities-family-financial-security-matters-cities
  - **Qué dice:** familias con US$250–749 ahorrados se atrasan menos en vivienda y servicios (15 % contra 21 %).
  - **Cómo la leí:** solo el resumen del buscador, no el documento.
  - **Evaluación:** es una correlación en EE. UU., no prueba que ahorrar cause eso. Tiene sesgo anglófono. Sirve para decir que «poco ya ayuda», no para fijar la meta en «una semana».

No busqué fuentes costarricenses. Ese hueco queda abierto.

## Cómo llegué aquí

- **Qué supuse:** que los textos que Wilmer citó («No es lo que tenés en el banco…», «Te queda») venían de v7.28. Por eso tomé como «actual» los cambios sin commit.
- **Qué pesé más:** lo que el motor hace de verdad (lo simulé), que cada frase le diga a la persona qué hacer, y la regla de no usar «extra». Por eso propongo cambiar el nombre del chip, aunque Wilmer lo llamó «pago extra».
- **Dónde tengo dudas:**
  - `{need}` depende de si el pago de este mes ya se hizo. `shWhatIf` usa `simulate` directo, sin saber qué se pagó este mes.
  - La escalera semana → mes → 2 → 3 es criterio mío.
  - El inglés «Left until the 24th» suena algo raro.
- **Qué sesgos pudieron influir:** fuente única y de EE. UU., y un gusto propio por frases con números concretos.