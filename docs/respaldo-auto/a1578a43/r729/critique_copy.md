# Textos para los puntos 5, 6, 12, 14, 23, 24 y 25 (revisados contra el código)

No toqué el repositorio. Corrí `simulate` copiado en `…/scratchpad/r729/sim.js`, y es idéntico al de la app: `diff` sale vacío.

## Lo que corregí del borrador

- **La tanda 1 de v7.29 no está «sin commit».** Ya está en el commit `a6366a5`. El único archivo cambiado sin commit es `herramientas/noche_papel.py`. Ojo: `app/sw.js` sigue en `homecoming-v7.28`. Si la tanda 1 se publica sola, falta subir el caché (regla 3).
- **`r_honest` no recibe `{amount}`.** Se llama como `t('r_honest')`, sin datos. Para nombrar el monto hay que pasar `money(Math.abs(free))` en `shUntil`. Es un cambio de código pequeño, pero es cambio.
- **El inglés «Left until the {payday}» está bien.** `ordDay` pone «24th» en inglés. Se lee «Left until the 24th».
- **Rehíce el punto 14 para cumplir la regla 7.** El borrador metía un pedazo de frase («una semana de lo básico») dentro de otra. Ahora cada marca tiene su frase completa.
- **Quité `sav_skip`** («¿Este mes no pudiste guardar?…»). Necesita lógica nueva para detectar el mes en cero. Además, «tu plan sigue igual» no siempre es cierto, porque lo que queda libre depende del ahorro.
- **`step_w`…`step_3` y `fund_step_toast` salen.** Ya existen los logros «Un mes de colchón», 2 y 3, con su aviso. Solo falta el aviso de la semana.
- **Agregué `cmp_snow_saves`.** El borrador la había dejado con «Con «la más pequeña primero»», sin «pagar».

## Tabla

| Clave | Actual | Propuesto ES | Propuesto EN | Dónde |
|---|---|---|---|---|
| **5** `r_honest` | «Es un cálculo con lo que anotaste, no tu saldo del banco. Si lo básico te cuesta más de lo que anotaste, «Te quedan» baja.» | «Este número sale de lo que anotaste, no de tu banco. Si lo básico te sale más caro, te va a quedar menos de {amount}. Tocá «Cambiar» en «Lo básico» para corregirlo.» | "This number comes from what you entered, not from your bank. If essentials cost more, you will have less than {amount} left. Tap “Change” on “Essentials” to fix it." | Recibo de «Hasta que te paguen», nota final. Pide pasar `{amount}`. |
| **5** `r_honest_short` (nueva) | — | «Este número sale de lo que anotaste, no de tu banco. Si lo básico te sale más caro, te va a faltar más de {amount}.» | "This number comes from what you entered, not from your bank. If essentials cost more, you will be short by more than {amount}." | El mismo recibo, cuando no alcanza |
| **6** `r_h_left` | «Te quedan {amount}» | Queda igual | Queda igual | Título del recibo |
| **6** `r_left` | «Te quedan hasta el {payday}» | Queda igual. «Te quedan ₡X hasta el 24» está bien dicho: el sujeto es la plata, que va en plural (colones). | Queda igual («Left until the 24th») | Fila total del recibo |
| **6** `brk_left` | «Te queda» | «Te quedan al mes» | "Left each month" | Paso 3 de Armá tu plan |
| **23** `wz_rec_aval` | Ya dice «pagar primero» | Queda igual | Queda igual | Paso 4 |
| **23** `wz_rec_snow` | «Con la más cara primero ahorrarías {amount}…» | «Si pagás primero la más cara, ahorrás {amount}: unas {hours} horas de trabajo. Es menos de una semana (40 horas). Por eso te recomendamos pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir.» | "If you pay the most expensive first, you save {amount}: about {hours} hours of work. That is less than a work week (40 hours). So we recommend paying the smallest first: you see a debt at zero sooner, and that helps you keep going." | Paso 4 |
| **23** `wz_rec_snow_cheaper` | «…la más pequeña primero también sale más barata… Te la recomendamos.» | «Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te recomendamos pagar primero la más pequeña.» | "With your debts, paying the smallest first is also cheaper: you pay {amount} less interest (about {hours} hours). We recommend paying the smallest first." | Paso 4 |
| **23** `sheet_rule` | «…si la más cara primero te ahorra… te recomendamos la más pequeña primero…» (la tanda 1 no la tocó, aunque el spec 6e8 A la pide) | «Cómo recomendamos: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te recomendamos pagar primero la más cara. Si ahorra menos, te recomendamos pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir.» | "How we recommend: if paying the most expensive first saves you a work week (40 hours) or more in interest, we recommend paying it first. If it saves less, we recommend paying the smallest first: seeing a debt at zero soon helps you keep going." | Hoja «¿Qué es?» |
| **25** `wz5_first` | Ya dice «…se suma al de **{next}**.» | Queda igual | "Then its {min} payment moves to **{next}**." («joins» se entiende mal) | Paso 5 |
| **25** `plan_snow` | «…unos **{months} meses** y libera **{min}** al mes para la siguiente.» | «Primero {name}, la más pequeña. Queda en cero en unos **{months}** y libera **{min}** al mes para **{next}**.» | "First {name}, the smallest. It reaches zero in about **{months}** and frees **{min}** a month for **{next}**." | Tu plan, en Deudas. Pide calcular `{next}` como en `wz5_first`, y que `{months}` traiga «1 mes» o «N meses». |
| **24** `cmp_aval_saves` | «Con «la más cara primero» pagarías… Con «la más pequeña» ves la primera deuda en cero antes.» | «Si pagás primero la más cara, pagás **{diff}** menos de intereses en total ({hours} horas).» | "If you pay the most expensive first, you pay **{diff}** less interest in total ({hours} hours)." | Comparación de caminos |
| **24** `cmp_snow_saves` | «Con «la más pequeña primero» pagarías…» | «Si pagás primero la más pequeña, pagás **{diff}** menos de intereses en total ({hours} horas).» | "If you pay the smallest first, you pay **{diff}** less interest in total ({hours} hours)." | Comparación |
| **24** `cmp_first` (nueva) | — | «La primera en quedar en cero: si pagás primero la más pequeña, **{a}** en {m1}. Si pagás primero la más cara, **{b}** en {m2}.» | "First to reach zero: if you pay the smallest first, **{a}** in {m1}. If you pay the most expensive first, **{b}** in {m2}." | Comparación, cuando la primera en caer es distinta |
| **24** `cmp_first_same` (nueva) | — | «Con los dos caminos, la primera en quedar en cero es **{name}**: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara.» | "With both paths, the first to reach zero is **{name}**: in {m1} if you pay the smallest first, in {m2} if you pay the most expensive first." | Comparación, cuando es la misma |
| **12** `wi_extra` / `wi_extra_amt` | «Hago un pago extra» / «Pago extra, una sola vez» | «Si me cae plata extra» / «¿Cuánto? (una sola vez)» | "If extra money comes in" / "How much? (one time)" | Chips de «¿Y si…?». Sigue el nombre de «Me cayó plata extra». |
| **12** `wi_extra_r` | «Ese pago va a {name}. Terminás **{months} meses antes**…» | «Esa plata va a **{name}**. Terminás **{months}** antes y te ahorrás **{interest}** de intereses ({hours} horas).» | "That money goes to **{name}**. You finish **{months}** sooner and save **{interest}** in interest ({hours} hours)." | «¿Y si…?». `{months}` = «1 mes» o «N meses». |
| **12** `wi_extra_none` | «…Baja el saldo, pero no cambia el mes en que terminás.» | «Esa plata va a **{name}**. Te ahorrás **{interest}** de intereses ({hours} horas). El mes en que terminás todo no cambia.» | "That money goes to **{name}**. You save **{interest}** in interest ({hours} hours). The month you finish everything stays the same." | «¿Y si…?» |
| **12** `wi_extra_spill` (nueva) | — | «Con **{need}**, **{name}** queda pagada. Los otros **{rest}** van a **{next}**. Terminás **{months}** antes y te ahorrás **{interest}** de intereses ({hours} horas).» | "With **{need}**, **{name}** is paid off. The other **{rest}** goes to **{next}**. You finish **{months}** sooner and save **{interest}** in interest ({hours} hours)." | «¿Y si…?» |
| **12** `wi_extra_spill_same` (nueva) | — | «Con **{need}**, **{name}** queda pagada. Los otros **{rest}** van a **{next}**. Te ahorrás **{interest}** de intereses ({hours} horas). El mes en que terminás todo no cambia.» | "With **{need}**, **{name}** is paid off. The other **{rest}** goes to **{next}**. You save **{interest}** in interest ({hours} hours). The month you finish everything stays the same." | «¿Y si…?» |
| **12** `wi_extra_all` (nueva) | — | «Con **{need}** quedan pagadas todas tus deudas. Los otros **{rest}** son tuyos: ponelos en tu ahorro.» | "With **{need}** all your debts are paid off. The other **{rest}** is yours: put it in your savings." | «¿Y si…?» |
| **12** `wi_extra_do` (nueva, **depende de una decisión suya**) | — | «Si te cae esa plata, anotala con «Me cayó plata extra» en dos veces: **{need}** a {name} y **{rest}** a {next}.» | "If that money comes in, log it with “Extra money came in” twice: **{need}** to {name} and **{rest}** to {next}." | Debajo del resultado |
| **14** `wz3_b` | «…La meta es juntar 3 meses de gastos básicos. Cero también vale por ahora.» | «Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora.» | "Emergency savings keep a surprise from turning into new debt. Start small. First step: one week of essentials. Then one month. Zero is fine for now." | Paso 3 |
| **14** `sav_hero_zero` | «…Empezá con lo que sea; un mes de gastos básicos es la primera meta.» | «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.» | "No emergency savings yet. Start with what you can: any amount counts." | Ahorro |
| **14** `goal_w` / `goal_1` / `goal_2` / `goal_3` | Solo existe `goal_3`: «Meta: tres meses» | «Primer paso: una semana» / «Siguiente paso: un mes» / «Siguiente paso: dos meses» / «Siguiente paso: tres meses» | "First step: one week" / "Next step: one month" / "Next step: two months" / "Next step: three months" | Barra de Ahorro. Se muestra la marca que sigue. |
| **14** `sav_goal` | «La meta son 3 meses, **{goal}**…» | «Te faltan **{missing}** para el siguiente paso. Guardando **{monthly}** al mes, llegás en {when}.» | "You need **{missing}** more for the next step. Saving **{monthly}** a month, you get there by {when}." | Ahorro |
| **14** `sav_goal_nomo` (nueva) | — | «Te faltan **{missing}** para el siguiente paso. Cuando te paguen, apartá lo que puedas.» | "You need **{missing}** more for the next step. When you get paid, set aside what you can." | Ahorro, sin monto al mes |
| **14** `fund_week_toast` (nueva) | — | «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.» | "You have one week of essentials saved! Next step: one month." | Aviso al agregar ahorro. Del mes en adelante ya avisan los logros. |

## Punto 12: lo que hace el motor

En `simulate`, la plata de una sola vez entra en el mes 1 (`pot = budget + oneTime`) y recorre el orden de ataque. **Lo que pasa del saldo de la primera deuda sí va a la siguiente.** Revisé la tabla del borrador con el ejemplo de pago de ₡520,000 al mes:

| Plata de una vez | Terminás | Intereses que ahorrás |
|---|---|---|
| ₡100,000 | igual | ₡80,401 (hoy no se dice) |
| ₡150,000 | 1 mes antes (hoy dice «1 meses») | ₡118,945 |
| ₡450,000 | 2 meses antes | ₡335,118 |
| ₡700,000 | 2 meses antes | ₡497,453 |
| ₡1,000,000 | 3 meses antes | ₡683,200 |

- **Lo que no cambia es el texto, no la cuenta.** Los meses bajan por escalones y la frase siempre nombra solo la primera deuda.
- **Para pagar la Tarjeta BAC bastan ₡498,600, no ₡620,000.** La cuenta: saldo 620,000 + intereses del mes 18,600 − 140,000 que el plan ya le da ese mes. `{need}` tiene que salir de `alloc` (con `trace`), no del saldo.
- **La app real no reparte así.** «Me cayó plata extra» corta en el saldo de una sola deuda (`Math.min(v,d.balance)`, líneas 1442 y 1444). Hay que decidir entre:
  - (a) el aviso `wi_extra_do`, que no toca el flujo;
  - (b) que el flujo reparta solo, que es más simple para la persona pero es código nuevo.

  Yo prefiero (b). Es su decisión.

## Punto 24: cuál cae primero

Con «Tarjeta cara» (₡420,000 al mes), el Préstamo de la cooperativa cae primero en los dos caminos:
- si pagás primero la más pequeña, a los 9 meses;
- si pagás primero la más cara, a los 20 meses (cae sola, con su mínimo).

Ahí se usa `cmp_first_same`. En este ejemplo no pude armar un caso donde la primera sea distinta. `cmp_first` queda para cuando pase.

## Errores que confirmé de paso

1. **«1 meses».** Pasa en `wz_in` (paso 5 y paso 4), `wi_extra_r`, `wi_raise_r`, `wi_surprise_part` y `plan_snow`. Ya existen `month_one` y `one_month`.
2. **`sheet_rule` sin «pagar».** Falta en ES y EN, aunque el spec 6e8 A lo pide.
3. **`wz5_first` con nombre vacío.** Si ninguna deuda cae después de la primera, `{next}` queda vacío y se lee «se suma al de ». En ese caso debería usarse `wz5_one`.
4. **`tips`, segunda frase.** Dice «Si te sobra plata… un pago extra». Usa «extra» fuera de «Me cayó plata extra».
5. **Decisiones para el punto 14:**
   - Cuánto es «una semana». Propongo lo básico × 12 ÷ 52 (≈ ÷ 4,33, que cuadra con 173 ÷ 40). No uso ÷ 4.
   - La frase «La siguiente meta son 6» sigue pendiente (6e5 D).
   - Un logro nuevo para la semana pediría sticker nuevo. Alcanza con el aviso.

## Fuentes

No pude abrir ninguna. El proxy bloqueó urban.org, consumerfinance.gov, files.consumerfinance.gov y corporate.vanguard.com. Todo lo de abajo es del resumen del buscador.

- **«Thriving Residents, Thriving Cities…»**, Urban Institute (McKernan y otros), 2016. https://www.urban.org/research/publication/thriving-residents-thriving-cities-family-financial-security-matters-cities
  - El borrador cita: con US$250–749 ahorrados, menos atrasos en vivienda y servicios (15 % contra 21 %).
  - **No verificado.** Es una correlación en EE. UU. y no prueba causa.
- **«Perceived Financial Preparedness, Saving Habits, and Financial Security»**, CFPB, 2020. https://www.consumerfinance.gov/data-research/research-reports/perceived-financial-preparedness-saving-habits-and-financial-security/
  - Según el resumen, quienes dicen «no ahorro» tienen casi tres veces más dificultad para pagar cuentas.
  - **No verificado.** Es una encuesta de lo que la gente dice de sí misma. La autora es una agencia pública con un programa propio («Start Small, Save Up»), así que promueve la idea que reporta.

Las dos sostienen «poco ya ayuda». Ninguna sostiene que la meta sea «una semana». Las dos son de EE. UU. No hay fuente costarricense: ese hueco sigue abierto.

## Cómo llegué aquí

- **Qué supuse:**
  - que el ejemplo de ₡520,000 y «Tarjeta cara» con ₡420,000 son los datos de ejemplo de la app (los confirmé en `index.html`);
  - que Wilmer vio «se congela» en los meses.
- **Qué pesé más:** lo que el código hace de verdad. Por eso corrí el motor, miré dónde se llama cada clave y con qué datos, y así encontré que `r_honest` no recibe monto y que la tanda 1 ya tiene commit. Después pesé las reglas 7 («nada de frases armadas concatenando pedazos») y «extra», y quité claves que suman lógica nueva.
- **Dónde tengo dudas:**
  - `{need}` usa los saldos de hoy y el pago completo del mes. Si ya pagó este mes, el número puede quedar corto.
  - La escalera semana → 1 → 2 → 3 meses es criterio mío, sin fuente que la respalde.
  - No probé en la app que las frases quepan a 320 px.
- **Qué sesgos pudieron influir:** fuentes solo de EE. UU. y sin leerlas enteras; preferencia por frases con números concretos. También pudo influir la tendencia del revisor a cortar: saqué `sav_skip` aunque el pedido hablaba de «sin culpa».