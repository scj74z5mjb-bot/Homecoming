# F3 · G0 + D1 dinámico (cuota/mínimo según tipo) + D2 horas en dos lugares — informe

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, encima de `68f1d83` (F1 letra B + ronda 1). Sin push. Solo `app/index.html` y tres pruebas tocadas. Sin `(?<`, sin CSS nuevo, sin tocar `simulate`/`rank`/`mins` (mathcheck no aplica). Paridad I18N: 780 → 784 claves en cada idioma (`invariantes.py`: es 784 / en 784, ok).

## Qué cambié (por archivo y función)

`app/index.html`:

1. **Diccionario I18N (es y en)**: 136 claves cambiadas, renombradas, agregadas o borradas (tabla completa abajo, `tabla-claves.md` tiene la misma tabla). Las agrupo:
   - **G0 · dos «día de pago»**: `dv_due`, `f_due`, `wz_err_due`, `due_on`, `due_day`, `focus_body`, `ct_today3_b`, `ct_today3n_b` → «toca pagar el {día}» / «Día que toca pagar» para la deuda; «hasta que te paguen» para la persona (`f_payday` «Día en que te pagan» ya estaba).
   - **G0 · anotar**: `sh_pay_h` («Ya pagué»), `sh_pay_sub`, `confirm_pay` («Anotar el pago»), `pay_toast`, `pay_count`, `achh_pay1`, `history_empty`, `dh_empty`, `sh_extra_h` («Me cayó plata extra», igual que el botón), `confirm_extra`, `fund_toast_use`, `remove_confirm`, `ob_reveal_worth`, `ob_reveal_worth_name`, `wi_extra` («Pongo un pago extra»), `hero_hours_zero`, `prog_lead`.
   - **G0 · «plan» solo cuando existe**: `ob_h2hint`, `sy_pair_note`, `sy_join_replace`, `sy_off_hint`. `ob_h1` («Tu ritmo. Tu plan.») no se toca: es marca, decisión de Wilmer.
   - **G0 · lo básico**: `st_ess_t` («Lo básico»), `st_ess_b`, `mn_o_ess_s`, `f_ess`, `until_need_ess`, `until_add_ess`, `ct_mn1_b`, `ct_mn1n_b`, `wz3_no_ess`, `ob_reveal_hint`, `sav_months`, `sav_need_ess`, `wi_surprise_cover`, `tip07`, `achh_ess`, `sav_hero`.
   - **G0 · ahorro de emergencia** (con su para qué en `wz3_b` y `mn_o_fund`): `mn_o_fund`, `wz3_eb`, `wz3_h`, `wz3_b`, `grp_cushion`, `ach_fund0`–`ach_fund3`, `sav_lead`, `wz5_fund`. `brk_fund` se queda «Ahorro» (ver SUPUESTO 5).
   - **G0 · gastos del año**: `st_year_t`, `st_year_b`, `eb_yearly`, `yearly_h`, `add_yearly`, `sh_yearly_h`, `yearly_empty`.
   - **G0 · camino / «ahorrar intereses»**: `prog_paid` («{pct}% pagado»), `extra_tip`, `achh_extra5`; `wi_extra_*` dicen «pagás {interest} menos de intereses». `eb_way` («Cuánto del camino llevás») **no** se toca: el spec F4 Progreso B lo deja como fila-puerta.
   - **D1 dinámico**: `dv_min`→`dv_min_card`/`dv_min_loan`; `f_min`→`f_min_card`/`f_min_loan`; `min_mo`→`min_mo_card`/`min_mo_loan`; `wz5_min`/`wz5_cuota`→`pay_w_card`/`pay_w_loan`; `wz5_min_more`/`wz5_cuota_more`→`pay_more_card`/`pay_more_loan`; `wz2_fact_one`→`wz2_fact_one_card`/`wz2_fact_one_loan`; `sh_budget_sub_one_card`/`_loan` (nuevas). EN: «minimum payment» / «installment».
   - **«pagos» cuando son varias**: `wz2_fact` («Tus pagos suman {mins} al mes. Eso ya está contado.»), `ct_debts2_b` (texto exacto del spec), `plan_budget_min` (texto exacto del spec), `plan_budget`, `plan_budget_short`, `plan_split_over`, `sh_budget_sub`, `sh_budget_freed`, `sh_budget_freed_many`, `wz4_b`, `wz4_b_zero`, `sheet_snow_b`, `sheet_aval_b`, `wz3_gap`, `wz3_gap_pay`, `wz3_gap_tight`, `r_short_b`, `wi_short`, `wi_job_r`, `demo_tight_b`, `mn_o_debts_s`. `wz2_h` (la pregunta del paso 2) sigue igual.
   - **Tu plan, tres filas**: `wz5_row_mins` («Tus pagos»), `wz5_row_more`→**`row_more`** («Lo de más», UNA clave, usada en Tu plan y en el paso 5), `wz5_row_total` («Al mes, en total»). `f_budget` («Lo de más, al mes», etiqueta del campo en «Cambiar mi pago») también lleva la palabra: si Wilmer la cambia, son dos claves (`row_more`, `f_budget`).
   - **D2-A horas**: `debts_hero` («En {count} deudas.»), `debts_hero_one` (borrada), `tot_row`, `tot_row_guess`, `tot_total` (sin horas), `r_hours` (borrada), `wz_int` («Intereses: {amount}.»), `cmp_aval_saves`, `cmp_snow_saves`, `cmp_same`, `wi_extra_gain*`, `wi_extra_r`, `wi_extra_none`, `wi_extra_spill*` (sin «({hours} horas)»), `dh_left` (sin «({hours} h)»), `ob_reveal_body` y `hours_sub` («a {hourly} la hora de trabajo»), `ct_today1_t`/`ct_today1_b` («en horas de trabajo»), `hours_home_l` y `prog_hours` («Horas a casa» / «horas a casa»), `prog_sub`, `tip11`, `ach_h173`/`ms_173` («Un mes de trabajo»), `achh_h8`, `hero_hours`. `eb_hours` y `ob_reveal_eb` («Tu deuda en horas de tu vida») se quedan: voz de la casa en el rótulo grande y en la revelación.
2. **`payKey(k,d)`** (nueva, junto a `debtType`): devuelve `k+'_card'` si la deuda es tarjeta y `k+'_loan'` en cualquier otro caso (préstamo y, cuando llegue, `cuotas`). La frase completa vive en el diccionario (regla 7); el código solo elige la clave.
3. **`vDebts()`**: fila de cada deuda con `payKey('min_mo',d)`; «Cuánto va a cada deuda» con `payKey('pay_more'/'pay_w')` (antes siempre decía «mínimo», aunque fuera préstamo: 6e9 A); tarjeta «Debés en total» sin horas (`.money` solo con más de una deuda: «En N deudas.»); filas sin `<small>N h</small>`; en **Tu plan**, debajo del número grande, un recibo `#planSum` con `Tus pagos · mins` / `Lo de más · extra` / `Al mes, en total · budget` (solo con deudas vivas, lo de más ≥ 0 y el pago cubriendo los intereses); la comparación de caminos en plata.
4. **`shTotal()`**: tabla sin horas (`tot_row`, `tot_total`); se quitan `hs`, `DH`, `h`.
5. **`shUntil()`** (recibo de Hoy y Tu plata): se quita la línea `r_hours`.
6. **`shHist()`**: «Hoy todavía debés X.» sin horas; «Sus datos» con `payKey('dv_min',d)`.
7. **`shDebt()`** y el `case 'dtype'`: etiqueta `f_min_card`/`f_min_loan` según el tipo, y cambia al tocar Tarjeta/Préstamo.
8. **`shBudget()`**: con una sola deuda viva dice su palabra (`sh_budget_sub_one_card`/`_loan`); con varias, «Tus pagos suman…».
9. **`renderWiz()`**: paso 2 con `wz2_fact_one_card`/`_loan` según la única deuda viva; paso 5 con `row_more` y `payKey`; `wizOption()` con `wz_int` en plata.
10. **¿Y si…?** (`shWhatIf`): se quita `hx=hh(di)` y los `hours:` de las frases.

`pruebas/` (cambié lo que esperaban; ningún assert ni caso borrado):
- `hoytest.py`: la hoja de lo básico se titula «Lo básico».
- `v725test.py`: `whatif_needs_ess` busca «lo básico»; el aviso empieza con «Pago anotado»; `short_whatif` «Primero hay que cubrir tus pagos»; `rev2_min_whole` «justo lo necesario»; `rev2_over_generic` «más los pagos que faltan»; `rev_wiz_mins_live` acepta «Tus pagos suman» / «Tu cuota es» / «Tu mínimo es».
- `v727test.py`: `debt_hours_one_count` ahora verifica lo contrario (ninguna hora en las filas de «Tus deudas», en «Debés en total» ni en la hoja de la deuda) y que `debtHours()` siga sumando las horas de Hoy; `total_hours_match_hoy_*` verifica 0 horas en la hoja y `debtHours()` = Hoy.
- `v734test.py`: `no_ess_asks` «Anotá lo básico»; `freed_says_minimum` «Incluye los ₡55,500 de Tarjeta BAC».

## Las 8 claves con nombres viejos que G0 no había listado (crítico, confirmadas)

| clave | antes | ahora |
|---|---|---|
| `hero_hours` | «…horas de tu vida a casa» | «Ya trajiste {hours} horas a casa.» (sin uso en el código; se actualizó igual) |
| `achh_h8` | «8 horas de tu vida de vuelta.» | «8 horas de vuelta a casa.» |
| `hero_hours_zero` | «Tu primer pago registrado…» | «Tu primer pago anotado…» (sin uso en el código) |
| `sav_hero` | «de gastos básicos» | «de lo básico» (sin uso en el código) |
| `wz5_fund` | «para imprevistos» | «para tu ahorro de emergencia» |
| `focus_body` | «Vence el {day}.» | «Toca pagar el {day}.» |
| `ob_warn_low` | «una hora de tu trabajo» / «salario» | **sin cambio**: es la bienvenida (F2, carril 2) |
| `ob_h3hint` | «Tu salario neto…» | **sin cambio**: F2 lo reescribe («lo que te llega al mes…»), carril 2 |

## Tabla clave vieja → clave nueva (ES y EN)

| grupo | clave vieja | clave nueva | ES antes | ES después | EN antes | EN después |
|---|---|---|---|---|---|---|
| G0 | dv_due | dv_due | Día de pago | Día que toca pagar | Due day | Day the payment is due |
| G0 | f_due | f_due | Día de pago (1–31) | Día que toca pagar (1–31) | Due day (1–31) | Day the payment is due (1–31) |
| G0 | wz_err_due | wz_err_due | El día de pago va del 1 al 31. | El día que toca pagar va del 1 al 31. | The due day goes from 1 to 31. | The day the payment is due goes from 1 to 31. |
| G0 | due_on | due_on | vence el {day} | toca pagar el {day} | due on the {day} | due on the {day} |
| G0 | due_day | due_day | día {day} | toca pagar el {day} | day {day} | due on the {day} |
| G0 | focus_body | focus_body | Vence el {day}. Este mes ya pagaste {paid} de {total}. | Toca pagar el {day}. Este mes ya pagaste {paid} de {total}. | Due on the {day}. This month you have paid {paid} of {total}. | Due on the {day}. This month you have paid {paid} of {total}. |
| G0 | ct_today3_b | ct_today3_b | Es un cálculo: lo que te queda de tu salario hasta el día de pago. Tocalo para ver de dónde sale. | Es un cálculo: lo que te queda de tu salario hasta que te paguen. Tocalo para ver de dónde sale. | It is an estimate: what is left of your pay until payday. Tap it to see where it comes from. | It is an estimate: what is left of your pay until you get paid again. Tap it to see where it comes from. |
| G0 | ct_today3n_b | ct_today3n_b | Anotá tus gastos básicos y te decimos cuánto te queda hasta el día de pago. | Anotá lo básico y te decimos cuánto te queda hasta que te paguen. | Add your basic expenses and we tell you what you have left until payday. | Add your essentials and we tell you what you have left until you get paid. |
| G0 | sh_pay_h | sh_pay_h | Registrar el pago | Ya pagué | Record the payment | I paid |
| G0 | sh_pay_sub | sh_pay_sub | Registrá lo que ya pagaste. Homecoming nunca mueve plata. | Anotá lo que ya pagaste. Homecoming nunca mueve plata. | Record what you already paid. Homecoming never moves money. | Write down what you already paid. Homecoming never moves money. |
| G0 | confirm_pay | confirm_pay | Confirmar pago | Anotar el pago | Confirm payment | Save the payment |
| G0 | pay_toast | pay_toast | Pago registrado. {hours} horas a casa. | Pago anotado. {hours} horas a casa. | Payment recorded. {hours} hours home. | Payment saved. {hours} hours home. |
| G0 | pay_count | pay_count | Pagos registrados | Pagos anotados | Payments recorded | Payments saved |
| G0 | achh_pay1 | achh_pay1 | Registraste tu primer pago. | Anotaste tu primer pago. | You recorded your first payment. | You saved your first payment. |
| G0 | history_empty | history_empty | Tu primer pago registrado empieza el historial. | Tu primer pago anotado empieza el historial. | Your first recorded payment starts the history. | Your first saved payment starts the history. |
| G0 | dh_empty | dh_empty | Todavía no hay pagos registrados de esta deuda. | Todavía no anotaste pagos de esta deuda. | No payments recorded for this debt yet. | You have not saved any payments for this debt yet. |
| G0 | sh_extra_h | sh_extra_h | Registrar un pago extra | Me cayó plata extra | Record an extra payment | Extra money came in |
| G0 | confirm_extra | confirm_extra | Registrar pago extra | Anotar el pago extra | Record extra payment | Save the extra payment |
| G0 | fund_toast_use | fund_toast_use | Registrado. Te quedan {fund}. | Anotado. Te quedan {fund}. | Recorded. You have {fund} left. | Saved. You have {fund} left. |
| G0 | remove_confirm | remove_confirm | ¿Quitar {name} de tu plan? No registra ningún pago. | ¿Quitar {name} de tu plan? No anota ningún pago. | Remove {name} from your plan? This records no payment. | Remove {name} from your plan? This saves no payment. |
| G0 | ob_reveal_worth | ob_reveal_worth | Tu saldo es información. No dice nada de tu valor. Cada pago que registrés trae horas de vuelta a casa. | Tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | Your balance is information. It says nothing about your worth. Every payment you record brings hours back home. | Your balance is information. It says nothing about your worth. Every payment you write down brings hours back home. |
| G0 | ob_reveal_worth_name | ob_reveal_worth_name | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que registrés trae horas de vuelta a casa. | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | {name}, your balance is information. It says nothing about your worth. Every payment you record brings hours back home. | {name}, your balance is information. It says nothing about your worth. Every payment you write down brings hours back home. |
| G0 | wi_extra | wi_extra | Si me cae plata extra | Pongo un pago extra | If extra money comes in | I make an extra payment |
| G0 | hero_hours_zero | hero_hours_zero | Todavía no has traído horas a casa. Tu primer pago registrado cambia eso. | Todavía no has traído horas a casa. Tu primer pago anotado cambia eso. | No hours home yet. Your first recorded payment changes that. | No hours home yet. Your first saved payment changes that. |
| G0 | prog_lead | prog_lead | Cada pago que registrás trae horas de vuelta. | Cada pago que anotás trae horas de vuelta. | Every payment you record brings hours back. | Every payment you write down brings hours back. |
| G0 | ob_h2hint | ob_h2hint | Sumá lo que pagás de tarjetas y préstamos en un mes normal. Tu plan empieza con este número. | Sumá lo que pagás de tarjetas y préstamos en un mes normal. | Add up what you pay on cards and loans in a normal month. Your plan starts from this number. | Add up what you pay on cards and loans in a normal month. |
| G0 | sy_pair_note | sy_pair_note | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar el mismo plan. | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar los mismos datos. | It expires in 10 minutes and works only once. The other phone will see and change the same plan. | It expires in 10 minutes and works only once. The other phone will see and change the same data. |
| G0 | sy_join_replace | sy_join_replace | Los datos de este teléfono se cambian por los del plan guardado. ¿Seguir? | Los datos de este teléfono se cambian por los del respaldo. ¿Seguir? | The data on this phone will be replaced by the saved plan. Continue? | The data on this phone will be replaced by the backup. Continue? |
| G0 | sy_off_hint | sy_off_hint | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja. | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan las cuentas en pareja. | Your numbers are stored locked on our server, with a key that only your phones have. We cannot open it. It helps if you lose your phone, use two, or share the plan as a couple. | Your numbers are stored locked on our server, with a key that only your phones have. We cannot open it. It helps if you lose your phone, use two, or keep the accounts as a couple. |
| G0 | st_ess_t | st_ess_t | Tus gastos básicos | Lo básico | Your essentials | Essentials |
| G0 | st_ess_b | st_ess_b | Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda. | Casa, comida, pasajes y recibos. Con eso sabemos cuánto te queda. | Rent, food, bills and transport. With that we know what you have left. | Home, food, transport and bills. With that we know what you have left. |
| G0 | mn_o_ess_s | mn_o_ess_s | Casa, comida, pasajes, recibos | Casa, comida, pasajes y recibos | Home, food, transport, bills | Home, food, transport and bills |
| G0 | f_ess | f_ess | Gastos básicos al mes | Lo básico al mes | Essentials a month | Essentials a month |
| G0 | until_need_ess | until_need_ess | Agregá tus gastos básicos para ver cuánto te queda. | Anotá lo básico para ver cuánto te queda. | Add your essentials to see what you have left. | Add your essentials to see what you have left. |
| G0 | until_add_ess | until_add_ess | Agregar gastos básicos | Anotar lo básico | Add essentials | Add essentials |
| G0 | ct_mn1_b | ct_mn1_b | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana. Tu ahorro sigue aquí, más abajo. | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week. Your savings are still here, further down. | It is what is left of the month for what is not in your essentials, and how much that is per week. Your emergency savings are still here, further down. |
| G0 | ct_mn1n_b | ct_mn1n_b | Anotá tus gastos básicos y te decimos cuánto te queda del mes y por semana. Tu ahorro sigue aquí, más abajo. | Anotá lo básico y te decimos cuánto te queda del mes y por semana. Tu ahorro de emergencia sigue aquí, más abajo. | Add your essentials and we will tell you what is left of the month and per week. Your savings are still here, further down. | Add your essentials and we will tell you what is left of the month and per week. Your emergency savings are still here, further down. |
| G0 | wz3_no_ess | wz3_no_ess | Todavía no pusiste tus gastos básicos. Los podés agregar después en Ajustes. | Todavía no anotaste lo básico. Lo podés agregar después en Ajustes. | You have not added your essentials yet. You can add them later in Settings. | You have not added your essentials yet. You can add them later in Settings. |
| G0 | ob_reveal_hint | ob_reveal_hint | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, tus gastos básicos. | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico. | We start with one total and a 20% yearly rate. In Debts you can split each debt with its real rate, and in Settings, your essentials. | We start with one total and a 20% yearly rate. In Debts you can split each debt with its real rate, and in Settings, your essentials. |
| G0 | sav_months | sav_months | {months} de gastos básicos | {months} de lo básico | {months} of essentials | {months} of essentials |
| G0 | sav_need_ess | sav_need_ess | Agregá tus gastos básicos para saber cuántos meses te cubre tu ahorro. | Anotá lo básico para saber cuántos meses te cubre tu ahorro de emergencia. | Add your essentials to see how many months your savings cover. | Add your essentials to see how many months your emergency savings cover. |
| G0 | wi_surprise_cover | wi_surprise_cover | Tu ahorro lo cubre completo. Te quedan <strong>{left}</strong> ({months} de gastos básicos) y el plan no se mueve. | Tu ahorro de emergencia lo cubre completo. Te quedan <strong>{left}</strong> ({months} de lo básico) y el plan no se mueve. | Your savings cover it completely. You keep <strong>{left}</strong> ({months} of essentials) and the plan does not move. | Your emergency savings cover it completely. You keep <strong>{left}</strong> ({months} of essentials) and the plan does not move. |
| G0 | tip07 | tip07 | Un mes de gastos básicos ahorrado evita que un imprevisto se vuelva deuda nueva. | Un mes de lo básico ahorrado evita que un imprevisto se vuelva deuda nueva. | One month of essentials saved keeps a surprise from becoming new debt. | One month of essentials saved keeps a surprise from becoming new debt. |
| G0 | achh_ess | achh_ess | Pusiste tus gastos básicos. | Anotaste lo básico. | You added your essentials. | You added your essentials. |
| G0 | sav_hero | sav_hero | Tenés <strong>{fund}</strong> guardados: <strong>{months}</strong> de gastos básicos. | Tenés <strong>{fund}</strong> guardados: <strong>{months}</strong> de lo básico. | You have <strong>{fund}</strong> set aside: <strong>{months}</strong> of essentials. | You have <strong>{fund}</strong> set aside: <strong>{months}</strong> of essentials. |
| G0 | mn_o_fund | mn_o_fund | Apartá para imprevistos | Apartá tu ahorro de emergencia | Set aside for surprises | Set aside your emergency savings |
| G0 | wz3_eb | wz3_eb | Paso 3 de 4 · Tu ahorro | Paso 3 de 4 · Ahorro de emergencia | Step 3 of 4 · Your savings | Step 3 of 4 · Emergency savings |
| G0 | wz3_h | wz3_h | ¿Cuánto apartás al mes para imprevistos? | ¿Cuánto apartás al mes para tu ahorro de emergencia? | How much do you set aside each month for surprises? | How much do you set aside each month for your emergency savings? |
| G0 | wz3_b | wz3_b | Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora. | Es plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco: una semana de lo básico, después un mes. Cero también vale por ahora. | Emergency savings keep a surprise from turning into new debt. Start small. First step: one week of essentials. Then one month. Zero is fine for now. | It is money kept for a surprise, so it does not turn into new debt. Start small: one week of essentials, then one month. Zero is fine for now. |
| G0 | grp_cushion | grp_cushion | Tu colchón | Ahorro de emergencia | Your cushion | Emergency savings |
| G0 | ach_fund0 | ach_fund0 | Primer colchón | Primer ahorro | First cushion | First savings |
| G0 | ach_fund1 | ach_fund1 | Un mes de colchón | Un mes de ahorro | One month of cushion | One month saved |
| G0 | ach_fund2 | ach_fund2 | Dos meses de colchón | Dos meses de ahorro | Two months of cushion | Two months saved |
| G0 | ach_fund3 | ach_fund3 | Tres meses de colchón | Tres meses de ahorro | Three months of cushion | Three months saved |
| G0 | sav_lead | sav_lead | Lo que te queda, qué hacer cuando te pagan, y tus ahorros. | Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia. | What you have left, what to do when you get paid, and your savings. | What you have left, what to do when you get paid, and your emergency savings. |
| G0 | wz5_fund | wz5_fund | Y apartás {fund} al mes para imprevistos. | Y apartás {fund} al mes para tu ahorro de emergencia. | And you set aside {fund} a month for surprises. | And you set aside {fund} a month for your emergency savings. |
| G0 | st_year_t | st_year_t | Gastos que vienen una vez al año | Gastos del año | Costs that come once a year | Yearly costs |
| G0 | st_year_b | st_year_b | Marchamo, Riteve, regalos de diciembre. Apartados mes a mes pesan menos. | Los que llegan una vez al año: marchamo, Riteve, regalos de diciembre. Apartados mes a mes pesan menos. | Marchamo, Riteve, December gifts. Set aside month by month, they weigh less. | The ones that come once a year: car tax, inspection, December gifts. Set aside month by month, they weigh less. |
| G0 | eb_yearly | eb_yearly | Una vez al año | Gastos del año | Once a year | Yearly costs |
| G0 | yearly_h | yearly_h | Gastos que vienen una vez al año | Los que llegan una vez al año | Costs that come once a year | The ones that come once a year |
| G0 | add_yearly | add_yearly | Agregar un gasto anual | Agregar un gasto del año | Add a yearly cost | Add a yearly cost |
| G0 | sh_yearly_h | sh_yearly_h | Gasto anual | Gasto del año | Yearly cost | Yearly cost |
| G0 | yearly_empty | yearly_empty | Marchamo, Riteve, entrada a clases, regalos de diciembre. Anotalos y te decimos cuánto apartar al mes. | Marchamo, Riteve, entrada a clases, regalos de diciembre. Anotalos y te decimos cuánto guardar al mes. | Car tax, inspection, school start, December gifts. Write them down and we tell you how much to set aside each month. | Car tax, inspection, school start, December gifts. Write them down and we tell you how much to set aside each month. |
| G0 | prog_paid | prog_paid | <strong>{paid}</strong> pagados de <strong>{total}</strong> · {pct}% del camino | <strong>{paid}</strong> pagados de <strong>{total}</strong> · {pct}% pagado | <strong>{paid}</strong> paid of <strong>{total}</strong> · {pct}% of the way | <strong>{paid}</strong> paid of <strong>{total}</strong> · {pct}% paid |
| G0 | extra_tip | extra_tip | Tu plan sugiere {name}: es la que más acorta el camino. | Tu plan sugiere {name}: con esa terminás antes. | Your plan suggests {name}: it shortens the road the most. | Your plan suggests {name}: with that one you finish sooner. |
| G0 | achh_extra5 | achh_extra5 | Cinco pagos extra. Eso acorta el camino. | Cinco pagos extra. Así terminás antes. | Five extra payments. That shortens the road. | Five extra payments. That is how you finish sooner. |
| D1 | dv_min | dv_min_card | Pago mínimo | Pago mínimo | Minimum payment | Minimum payment |
| D1 | f_min | f_min_card | Pago mínimo al mes | Pago mínimo al mes | Minimum payment a month | Minimum payment a month |
| D1 | min_mo | min_mo_card | mín. {min} · {apr}% | mínimo {min} · {apr}% | min. {min} · {apr}% | minimum {min} · {apr}% |
| D1 | wz5_min | pay_w_card | mínimo | mínimo | minimum | minimum |
| D1 | wz5_cuota | pay_w_loan | cuota | cuota | installment | installment |
| D1 | wz5_min_more | pay_more_card | mínimo {min} + {more} | mínimo {min} + {more} | minimum {min} + {more} | minimum {min} + {more} |
| D1 | wz5_cuota_more | pay_more_loan | cuota {min} + {more} | cuota {min} + {more} | installment {min} + {more} | installment {min} + {more} |
| D1 | wz2_fact | wz2_fact | Entre todas tus deudas, cada mes te toca pagar <strong>{mins}</strong>. Eso ya va en tu plan. | Tus pagos suman <strong>{mins}</strong> al mes. Eso ya está contado. | Across all your debts, you have to pay <strong>{mins}</strong> each month. That is already in your plan. | Your payments add up to <strong>{mins}</strong> a month. That is already counted. |
| D1 | wz2_fact_one | wz2_fact_one_card | Tu deuda te pide <strong>{mins}</strong> al mes. Eso ya va en tu plan. | Tu mínimo es <strong>{mins}</strong> al mes. Eso ya está contado. | Your debt asks for <strong>{mins}</strong> a month. That is already in your plan. | Your minimum payment is <strong>{mins}</strong> a month. That is already counted. |
| D1 | wz5_row_mins | wz5_row_mins | Mínimos y cuotas | Tus pagos | Minimums and installments | Your payments |
| D1 | wz5_row_more | row_more | Lo que pusiste además | Lo de más | What you added on top | On top |
| D1 | wz5_row_total | wz5_row_total | Total al mes | Al mes, en total | Total each month | Each month, in total |
| D1 | sh_budget_sub | sh_budget_sub | Entre todas tus deudas te toca pagar {mins}. ¿Cuánto más podés pagar cada mes, además? | Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | Across all your debts you have to pay {mins}. How much more can you pay each month, on top? | Your payments add up to {mins} a month. How much more can you pay each month, on top? |
| D1 | sh_budget_freed | sh_budget_freed | Incluye el mínimo de {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | Incluye los {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | It includes the {freed} minimum of {name}, which is now at zero. If you lower it, you finish later. | It includes the {freed} of {name}, which is now at zero. If you lower it, you finish later. |
| D1 | sh_budget_freed_many | sh_budget_freed_many | Incluye {freed} de mínimos de deudas que ya están en cero. Si lo bajás, terminás más tarde. | Incluye {freed} de deudas que ya están en cero. Si lo bajás, terminás más tarde. | It includes {freed} in minimums of debts that are now at zero. If you lower it, you finish later. | It includes {freed} from debts that are now at zero. If you lower it, you finish later. |
| D1 | f_budget | f_budget | Además de los mínimos | Lo de más, al mes | On top of the minimums | On top, a month |
| D1 | plan_budget | plan_budget | Pagás <strong>{budget}</strong> al mes, <strong>{extra}</strong> más que los mínimos. Esa diferencia va a una sola deuda a la vez. | Pagás <strong>{budget}</strong> al mes: <strong>{extra}</strong> más que tus pagos. Eso de más va a una sola deuda a la vez. | You pay <strong>{budget}</strong> a month, <strong>{extra}</strong> more than the minimums. That difference goes to one debt at a time. | You pay <strong>{budget}</strong> a month: <strong>{extra}</strong> more than your payments. That extra goes to one debt at a time. |
| D1 | plan_budget_min | plan_budget_min | Pagás <strong>{budget}</strong> al mes: justo los mínimos. Si algún mes podés pagar más, terminás antes. | Pagás <strong>{budget}</strong> al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes. | You pay <strong>{budget}</strong> a month: the minimums exactly. If some month you can pay more, you finish sooner. | You pay <strong>{budget}</strong> a month: just what is needed. If some month you can pay more, you will finish sooner. |
| D1 | plan_budget_short | plan_budget_short | Pagás <strong>{budget}</strong> al mes, pero los mínimos suman <strong>{mins}</strong>. <span class=warn>Faltan {gap}</span> para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte. | Pagás <strong>{budget}</strong> al mes, pero tus pagos suman <strong>{mins}</strong>. <span class=warn>Faltan {gap}</span> para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte. | You pay <strong>{budget}</strong> a month, but minimums add up to <strong>{mins}</strong>. <span class=warn>{gap} short</span> of covering them. Tap “Change my payment”, or talk to your bank before you fall behind. | You pay <strong>{budget}</strong> a month, but your payments add up to <strong>{mins}</strong>. <span class=warn>{gap} short</span> of covering them. Tap “Change my payment”, or talk to your bank before you fall behind. |
| D1 | plan_split_over | plan_split_over | Suman {total}: más que tu pago del mes ({budget}). Es lo que ya pagaste este mes más los mínimos que faltan, que se pagan igual. | Suman {total}: más que tu pago del mes ({budget}). Es lo que ya pagaste este mes más los pagos que faltan, que se pagan igual. | They add up to {total}: more than your monthly payment ({budget}). It is what you already paid this month plus the minimums still due, which have to be paid anyway. | They add up to {total}: more than your monthly payment ({budget}). It is what you already paid this month plus the payments still due, which have to be paid anyway. |
| D1 | mn_o_debts_s | mn_o_debts_s | Tu pago del mes, según el plan | Tus pagos de este mes | Your monthly payment, per the plan | Your payments this month |
| D1 | ct_debts2_b | ct_debts2_b | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | Every debt gets its minimum. The rest of your debt payment goes to this one. When it is done, the next. | Every debt gets its payment. When one is done, it moves to the next. |
| D1 | wz4_b | wz4_b | A todas les pagás el mínimo. Los otros {amount} de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | Todas reciben sus pagos. Los otros {amount} van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | You pay the minimum on all of them. The other {amount} of your monthly payment goes to one debt. When that one reaches zero, what you were paying it moves to the next. Both paths work this way; what changes is which one goes first. | Every debt gets its payment. The other {amount} goes to one debt. When that one reaches zero, what you were paying it moves to the next. Both paths work this way; what changes is which one goes first. |
| D1 | wz4_b_zero | wz4_b_zero | A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | Todas reciben sus pagos. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | You pay the minimum on all of them. When one reaches zero, what you were paying it moves to the next. Both paths work this way; what changes is which one goes first. | Every debt gets its payment. When one reaches zero, what you were paying it moves to the next. Both paths work this way; what changes is which one goes first. |
| D1 | sheet_snow_b | sheet_snow_b | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar. | Todas reciben sus pagos. Lo que ponés de más va a la más pequeña: la que tiene menos por pagar. | You pay the minimum on every debt. What is left of your monthly payment goes to the smallest one: the one with the least left to pay. | Every debt gets its payment. What you put on top goes to the smallest one: the one with the least left to pay. |
| D1 | sheet_aval_b | sheet_aval_b | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. | Todas reciben sus pagos. Lo que ponés de más va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. | You pay the minimum on every debt. What is left of your monthly payment goes to the one with the highest rate: the one that charges the most interest per colón. It is not always the biggest. | Every debt gets its payment. What you put on top goes to the one with the highest rate: the one that charges the most interest per colón. It is not always the biggest. |
| D1 | wz3_gap | wz3_gap | Con estos números, la plata del mes no alcanza por {gap}. Para que alcance, podés apartar hasta <strong>{max}</strong> al mes. | Con estos números, lo que te llega no alcanza por {gap}. Para que alcance, podés apartar hasta <strong>{max}</strong> al mes. | With these numbers, the month's money comes up {gap} short. To make it work, you can set aside up to <strong>{max}</strong> a month. | With these numbers, what comes in falls {gap} short. To make it work, you can set aside up to <strong>{max}</strong> a month. |
| D1 | wz3_gap_pay | wz3_gap_pay | Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2 y poner hasta <strong>{maxmore}</strong> además de los mínimos. Cero de ahorro está bien por ahora. | Aun sin ahorro, lo que te llega no alcanza por {gap}. Podés volver al paso 2 y poner hasta <strong>{maxmore}</strong> además de tus pagos. Cero de ahorro está bien por ahora. | Even with no savings, the month's money comes up {gap} short. You can go back to step 2 and put up to <strong>{maxmore}</strong> on top of the minimums. Zero savings is fine for now. | Even with no savings, what comes in falls {gap} short. You can go back to step 2 and put up to <strong>{maxmore}</strong> on top of your payments. Zero savings is fine for now. |
| D1 | wz3_gap_tight | wz3_gap_tight | Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | Aun sin poner nada de más ni ahorrar, lo que te llega no alcanza por {gap}. Revisá lo básico, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | Even paying only the minimums and saving nothing, the month's money comes up {gap} short. Check your essentials, and talk to your bank before you fall behind: there are almost always more options. | Even with nothing on top and no savings, what comes in falls {gap} short. Check your essentials, and talk to your bank before you fall behind: there are almost always more options. |
| D1 | r_short_b | r_short_b | Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico. Si ni así alcanza, hablá con el banco antes de atrasarte. | Para que alcance, podés bajar el ahorro o lo de más que ponés a deudas, o revisar lo básico. Si ni así alcanza, hablá con el banco antes de atrasarte. | To make it work, you can lower your savings or your debt payment (not below the minimums), or review your essentials. If it still falls short, talk to your bank before you fall behind. | To make it work, you can lower your savings or what you put on top of your debt payments, or review your essentials. If it still falls short, talk to your bank before you fall behind. |
| D1 | wi_short | wi_short | Primero hay que cubrir los mínimos: faltan <strong>{gap}</strong>. | Primero hay que cubrir tus pagos: faltan <strong>{gap}</strong>. | First the minimums have to be covered: <strong>{gap}</strong> short. | First your payments have to be covered: <strong>{gap}</strong> short. |
| D1 | wi_job_r | wi_job_r | Sin salario, tu ahorro cubre lo básico y los mínimos por <strong>{months}</strong>. Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | Sin salario, tu ahorro de emergencia cubre lo básico y tus pagos por <strong>{months}</strong>. Mientras tanto pagás solo eso, sin nada de más, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | With no salary, your savings cover essentials and minimums for <strong>{months}</strong>. Meanwhile you pay only the minimums, and nothing you brought home is lost. Talk to your bank before missing a payment: there are almost always more options. | With no salary, your emergency savings cover essentials and your payments for <strong>{months}</strong>. Meanwhile you pay only that, nothing on top, and nothing you brought home is lost. Talk to your bank before missing a payment: there are almost always more options. |
| D1 | demo_tight_b | demo_tight_b | El pago apenas pasa los mínimos y el salario no alcanza. | Apenas alcanza para los pagos de las deudas y el salario no da. | The payment barely covers the minimums and the salary falls short. | It barely covers the debt payments and the salary falls short. |
| D2 | debts_hero | debts_hero | En {count} deudas. Son <strong>{hours} horas</strong> de tu trabajo. | En {count} deudas. | Across {count} debts. That is <strong>{hours} hours</strong> of your work. | Across {count} debts. |
| D2 | debts_hero_one | (borrada) | Son <strong>{hours} horas</strong> de tu trabajo. | — | That is <strong>{hours} hours</strong> of your work. | — |
| D2 | tot_row | tot_row | {pct} de lo que debés · tasa {apr}% al año · {hours} h de trabajo | {pct} de lo que debés · tasa {apr}% al año | {pct} of what you owe · rate {apr}% a year · {hours} h of work | {pct} of what you owe · rate {apr}% a year |
| D2 | tot_row_guess | tot_row_guess | {pct} de lo que debés · tasa {apr}% al año (el máximo legal) · {hours} h de trabajo | {pct} de lo que debés · tasa {apr}% al año (el máximo legal) | {pct} of what you owe · rate {apr}% a year (the legal maximum) · {hours} h of work | {pct} of what you owe · rate {apr}% a year (the legal maximum) |
| D2 | tot_total | tot_total | Total: {amount} · {hours} h de trabajo | Total: {amount} | Total: {amount} · {hours} h of work | Total: {amount} |
| D2 | r_hours | (borrada) | Tus deudas se llevan {debt} de tus {total} horas de trabajo del mes. | — | Your debts take {debt} of your {total} work hours this month. | — |
| D2 | wz_int | wz_int | Intereses: {amount}, unas {hours} horas de tu trabajo. | Intereses: {amount}. | Interest: {amount}, about {hours} hours of your work. | Interest: {amount}. |
| D2 | cmp_aval_saves | cmp_aval_saves | Si pagás primero la más cara, pagás <strong>{diff}</strong> menos de intereses en total ({hours} horas). | Si pagás primero la más cara, pagás <strong>{diff}</strong> menos de intereses en total. | If you pay the most expensive first, you pay <strong>{diff}</strong> less interest in total ({hours} hours). | If you pay the most expensive first, you pay <strong>{diff}</strong> less interest in total. |
| D2 | cmp_snow_saves | cmp_snow_saves | Si pagás primero la más pequeña, pagás <strong>{diff}</strong> menos de intereses en total ({hours} horas). | Si pagás primero la más pequeña, pagás <strong>{diff}</strong> menos de intereses en total. | If you pay the smallest first, you pay <strong>{diff}</strong> less interest in total ({hours} hours). | If you pay the smallest first, you pay <strong>{diff}</strong> less interest in total. |
| D2 | cmp_same | cmp_same | Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia. | Con tus deudas, los dos caminos cuestan casi lo mismo en intereses. | With your debts, both paths cost about the same: less than an hour of work apart. | With your debts, both paths cost about the same in interest. |
| D2 | wi_extra_gain | wi_extra_gain | Terminás <strong>{months}</strong> antes y te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). | Terminás <strong>{months}</strong> antes y pagás <strong>{interest}</strong> menos de intereses. | You finish <strong>{months}</strong> sooner and save <strong>{interest}</strong> in interest ({hours} hours). | You finish <strong>{months}</strong> sooner and pay <strong>{interest}</strong> less in interest. |
| D2 | wi_extra_gain_same | wi_extra_gain_same | Te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). El mes en que terminás todo no cambia. | Pagás <strong>{interest}</strong> menos de intereses. El mes en que terminás todo no cambia. | You save <strong>{interest}</strong> in interest ({hours} hours). The month you finish everything stays the same. | You pay <strong>{interest}</strong> less in interest. The month you finish everything stays the same. |
| D2 | wi_extra_r | wi_extra_r | Esa plata va a <strong>{name}</strong>. Terminás <strong>{months}</strong> antes y te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). | Esa plata va a <strong>{name}</strong>. Terminás <strong>{months}</strong> antes y pagás <strong>{interest}</strong> menos de intereses. | That money goes to <strong>{name}</strong>. You finish <strong>{months}</strong> sooner and save <strong>{interest}</strong> in interest ({hours} hours). | That money goes to <strong>{name}</strong>. You finish <strong>{months}</strong> sooner and pay <strong>{interest}</strong> less in interest. |
| D2 | wi_extra_none | wi_extra_none | Esa plata va a <strong>{name}</strong>. Te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). El mes en que terminás todo no cambia. | Esa plata va a <strong>{name}</strong>. Pagás <strong>{interest}</strong> menos de intereses. El mes en que terminás todo no cambia. | That money goes to <strong>{name}</strong>. You save <strong>{interest}</strong> in interest ({hours} hours). The month you finish everything stays the same. | That money goes to <strong>{name}</strong>. You pay <strong>{interest}</strong> less in interest. The month you finish everything stays the same. |
| D2 | wi_extra_spill | wi_extra_spill | Con <strong>{need}</strong>, <strong>{name}</strong> queda pagada. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Terminás <strong>{months}</strong> antes y te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). | Con <strong>{need}</strong>, <strong>{name}</strong> queda pagada. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Terminás <strong>{months}</strong> antes y pagás <strong>{interest}</strong> menos de intereses. | With <strong>{need}</strong>, <strong>{name}</strong> is paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You finish <strong>{months}</strong> sooner and save <strong>{interest}</strong> in interest ({hours} hours). | With <strong>{need}</strong>, <strong>{name}</strong> is paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You finish <strong>{months}</strong> sooner and pay <strong>{interest}</strong> less in interest. |
| D2 | wi_extra_spill_same | wi_extra_spill_same | Con <strong>{need}</strong>, <strong>{name}</strong> queda pagada. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). El mes en que terminás todo no cambia. | Con <strong>{need}</strong>, <strong>{name}</strong> queda pagada. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Pagás <strong>{interest}</strong> menos de intereses. El mes en que terminás todo no cambia. | With <strong>{need}</strong>, <strong>{name}</strong> is paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You save <strong>{interest}</strong> in interest ({hours} hours). The month you finish everything stays the same. | With <strong>{need}</strong>, <strong>{name}</strong> is paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You pay <strong>{interest}</strong> less in interest. The month you finish everything stays the same. |
| D2 | wi_extra_spill_n | wi_extra_spill_n | Con <strong>{need}</strong> quedan pagadas <strong>{names}</strong>. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Terminás <strong>{months}</strong> antes y te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). | Con <strong>{need}</strong> quedan pagadas <strong>{names}</strong>. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Terminás <strong>{months}</strong> antes y pagás <strong>{interest}</strong> menos de intereses. | With <strong>{need}</strong>, <strong>{names}</strong> are paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You finish <strong>{months}</strong> sooner and save <strong>{interest}</strong> in interest ({hours} hours). | With <strong>{need}</strong>, <strong>{names}</strong> are paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You finish <strong>{months}</strong> sooner and pay <strong>{interest}</strong> less in interest. |
| D2 | wi_extra_spill_n_same | wi_extra_spill_n_same | Con <strong>{need}</strong> quedan pagadas <strong>{names}</strong>. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Te ahorrás <strong>{interest}</strong> de intereses ({hours} horas). El mes en que terminás todo no cambia. | Con <strong>{need}</strong> quedan pagadas <strong>{names}</strong>. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>. Pagás <strong>{interest}</strong> menos de intereses. El mes en que terminás todo no cambia. | With <strong>{need}</strong>, <strong>{names}</strong> are paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You save <strong>{interest}</strong> in interest ({hours} hours). The month you finish everything stays the same. | With <strong>{need}</strong>, <strong>{names}</strong> are paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>. You pay <strong>{interest}</strong> less in interest. The month you finish everything stays the same. |
| D2 | dh_left | dh_left | Hoy todavía debés <strong>{balance}</strong> ({hours} h). | Hoy todavía debés <strong>{balance}</strong>. | You still owe <strong>{balance}</strong> today ({hours} h). | You still owe <strong>{balance}</strong> today. |
| D2 | ob_reveal_body | ob_reveal_body | {debt} · a {hourly} la hora | {debt}, a {hourly} la hora de trabajo | {debt} · {hourly} an hour | {debt}, at {hourly} per hour of work |
| D2 | hours_sub | hours_sub | a {hourly} la hora | a {hourly} la hora de trabajo | at {hourly} an hour | at {hourly} per hour of work |
| D2 | ct_today1_t | ct_today1_t | Tu deuda, en horas | Tu deuda, en horas de trabajo | Your debt, in hours | Your debt, in hours of work |
| D2 | ct_today1_b | ct_today1_b | Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa. | Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | It is what you owe, counted in hours of your work. Each payment brings hours back home. | What you owe, divided by what you earn per hour. Each payment brings hours back home. |
| D2 | hours_home_l | hours_home_l | Ya de vuelta en casa | Horas a casa | Already back home | Hours home |
| D2 | prog_hours | prog_hours | horas en casa | horas a casa | hours home | hours home |
| D2 | prog_sub | prog_sub | Cada colón que baja tu saldo te devuelve tiempo. Los intereses y las pólizas no cuentan. | Cada colón que baja tu saldo trae horas a casa. Los intereses y las pólizas no cuentan. | Every colón that lowers your balance gives you time back. Interest and insurance do not count. | Every colón that lowers your balance brings hours home. Interest and insurance do not count. |
| D2 | tip11 | tip11 | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de vida. | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de trabajo. | A month of 40-hour weeks has about 173 hours. That is how this app counts your hours of life. | A month of 40-hour weeks has about 173 hours. That is how this app counts your hours of work. |
| D2 | ach_h173 | ach_h173 | Un mes de tu vida | Un mes de trabajo | A month of your life | A month of work |
| D2 | ms_173 | ms_173 | Un mes de tu vida | Un mes de trabajo | A month of your life | A month of work |
| D2 | achh_h8 | achh_h8 | 8 horas de tu vida de vuelta. | 8 horas de vuelta a casa. | 8 hours of your life back. | 8 hours back home. |
| D2 | hero_hours | hero_hours | Ya trajiste <strong>{hours} horas</strong> de tu vida a casa. | Ya trajiste <strong>{hours} horas</strong> a casa. | You have already brought <strong>{hours} hours</strong> of your life home. | You have already brought <strong>{hours} hours</strong> home. |
| D1 | (nueva) | dv_min_loan | — | Cuota del mes | — | Installment |
| D1 | (nueva) | f_min_loan | — | Cuota al mes | — | Installment a month |
| D1 | (nueva) | min_mo_loan | — | cuota {min} · {apr}% | — | installment {min} · {apr}% |
| D1 | (nueva) | wz2_fact_one_loan | — | Tu cuota es <strong>{mins}</strong> al mes. Eso ya está contado. | — | Your installment is <strong>{mins}</strong> a month. That is already counted. |
| D1 | (nueva) | sh_budget_sub_one_card | — | Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | — | Your minimum payment is {mins} a month. How much more can you pay each month, on top? |
| D1 | (nueva) | sh_budget_sub_one_loan | — | Tu cuota es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | — | Your installment is {mins} a month. How much more can you pay each month, on top? |

## Pruebas corridas (worktree, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor (`logs/`)

- **invariantes.py**: exit 0. i1–i6 e i8 `true`, `i6_leaks: []`, i18n es 784 / en 784 `ok: true`; deshacer ok (6→5, saldo 9,200,000); confirmación cancela (`still: 3`); recorrido ok (`a: 'Tu deuda, en horas de trabajo'`); `errors: []`.
- **wiztest.py**: exit 0. 26 claves, ninguna `false`; `loan_shows_ins: 'Cuota del mes'`; `fund_line` dice «Todavía no anotaste lo básico…»; `result_rows_sum` 260000 = `result_budget`; `errors_390/360/320: []`, `layout_problems: []`.
- **v725test.py**: primera corrida falló en `rev_wiz_mins_live` (esperaba «te pide»/«toca pagar» en el paso 2); actualizada a la conducta nueva. Segunda corrida: exit 0, 106 claves, ninguna `false`, `errors_*` vacíos.
- **v727test.py**: primera corrida falló en `total_hours_match_hoy_*` (3) y `receipt_no_overflow_house_320` (el monto del ahorro se salía 12 px con «Ahorro de emergencia» en el recibo a 320). Arreglo: `brk_fund` vuelve a «Ahorro»; prueba de horas actualizada. Segunda corrida: exit 0, 86 claves, ninguna `false`, `receipt_no_overflow_*` y `total_no_overflow_*` `true`, `errors_*` vacíos.
- **v734test.py**: primera corrida falló en `freed_says_minimum` («mínimo de ₡55,500» ya no existe); actualizada. Segunda corrida: exit 0, 48 claves, ninguna `false`, `errors_*` vacíos.
- **hoytest.py**: exit 0. 43 claves, ninguna `false`; `errors_*` vacíos; `reel_*` 0/0.
- **journey.py**: exit 0. 27 claves, ninguna `false`; `toggle_failures: []`, `errors: []`.
- Además `smoke.py` (propio, ES y EN): filas de Tu plan «Tus pagos ₡435,500 / Lo de más ₡84,500 / Al mes, en total ₡520,000»; filas de Deudas «mínimo … · toca pagar el 5» para la tarjeta y «cuota …» para los préstamos; la etiqueta del formulario cambia al tocar el tipo; cero errores de consola; sin `⟨clave⟩`, `undefined` ni `NaN`.

## Capturas (`capturas/`, 96, `device_scale_factor=2`, errores de consola `[]` en las 8 combinaciones)

«Tarjeta cara» (`cards-*`) y el de siempre (`siempre-*`, `sample()`), a 430 y 320, día y noche: Hoy, Deudas, Tu plata, Progreso, hoja «Debés en total», hoja de la deuda, «Cambiar mi pago», editar deuda, recibo «Hasta que te paguen», pasos 2, 4 y 5. Miré `cards-430-light-deudas`, `cards-320-dark-deudas`, `siempre-320-light-paso5`, `cards-320-dark-hoja-total`, `cards-430-light-hoy`: nada fuera de pantalla; las filas de «Tus deudas» a 320 crecen a tres renglones con «mínimo ₡230,000 · 36% · toca pagar el 12» (lo que el crítico predijo, +20 px por fila con nombres largos; a 430 caben en una o dos líneas). Las capturas de página completa muestran la barra de pestañas en medio y las hojas cortadas al alto de la ventana: artefacto de la captura larga, no de la app.

## Decisiones donde el spec no llegaba (SUPUESTO)

1. **Tu plan con tres filas y el número grande**: dejé el número grande («₡420,000 · al mes, a tus deudas») y debajo el recibo con las tres filas; la tercera repite el número grande a propósito (es la suma de las dos de arriba, igual que en el paso 5). Si Wilmer prefiere sin el número grande, es quitar una línea.
2. **Filas solo cuando cuadran**: el recibo de Tu plan no sale si el pago no cubre tus pagos (`extra<0`) ni si no cubre los intereses: ahí manda la frase de aviso (`plan_budget_short` / `plan_under`).
3. **«Horas a casa» se queda** donde son las horas que vuelven con cada pago (vista previa y aviso de «Ya pagué», historial de Progreso, historial dentro de la hoja de la deuda, logros): es el tarrito, la voz de Progreso. Quité solo la deuda medida en horas fuera de Hoy y Progreso (Deudas, «Debés en total», recibo, paso 4, ¿Y si…?, «Hoy todavía debés»).
4. **`wz_rec_aval`, `wz_rec_snow`, `wz_rec_snow_cheaper`, `wz_rec_snow_tiny`, `sheet_rule`, `wz_snow_name`, `wz_aval_name`, `plan_methods`, `plan_order`** siguen con horas y apodos: son el paso 4 y la hoja «¿Cuál me conviene?» que Camino C + D3-A (carril 2) reescriben en colones; tocarlas aquí era conflicto seguro al unir. Dejo «caminos» en `wz4_b`, `cmp_same` y `cmp_first*` por lo mismo.
5. **`brk_fund` «Ahorro»** en el recibo de «Hasta que te paguen»: con «Ahorro de emergencia» el monto se salía 12 px a 320 (`v727test` lo atrapó; captura `capturas/_over-recibo-320.png`). En el recibo todos los rótulos son cortos («Lo básico (tu cálculo)», «Pago a deudas»); el nombre completo está en el título de la tarjeta, el paso 3 y la lista de Tu plata. Es lo que el crítico recomendó.
6. **`brk_debts` «Pago a deudas»** (fila del recibo) y `per_month` («al mes, a tus deudas») se quedan: el spec hace desaparecer el rótulo «Tu pago a deudas» de Tu plan, y en el recibo la fila necesita decir qué es.
7. **EN de «Lo de más»: «On top»** (y `f_budget` «On top, a month»); «extra» en inglés ya es «Extra money came in».
8. **`plan_budget`** (cuando ponés de más): «Pagás {budget} al mes: {extra} más que tus pagos. Eso de más va a una sola deuda a la vez.» El spec solo escribió la de «justo lo necesario».
9. **Una deuda viva**: el paso 2 y «Cambiar mi pago» dicen «Tu cuota es…» o «Tu mínimo es…» según su tipo (la síntesis pedía el singular que no existía).
10. **`ob_reveal_body` y `hours_sub`** dicen «a {hourly} la hora de trabajo» (D2-A, «la cuenta explicada debajo del número»).
11. **Claves sin uso** (`hero_hours`, `hero_hours_zero`, `hero_pay*`, `hero_free`, `hero_gap`, `sav_hero`): no se borraron (regla 2); se actualizó el texto de las que tenían nombres viejos.

## Qué quedó sin hacer y por qué

- No subí el caché de `app/sw.js` ni la nota de versión del spec: se numeran al unir (6l E).
- `ob_warn_low` y `ob_h3hint` («salario»): F2, carril 2.
- Las claves del paso 4 y la hoja del camino con horas y apodos (SUPUESTO 4): Camino C + D3-A, carril 2.
- No corrí `botonestest`/`margenestest` (no están en la lista de este paso y no toqué CSS); las filas más altas a 320 no cambian botones ni márgenes.

## Commits (rama `proto/carril-1`, sobre `68f1d83`)

- `062f828` Un nombre por cosa (spec 6l A, F3 · G0): «toca pagar el {día}» para la deuda y «cuando te pagan» para la persona; la hoja de pagar se llama «Ya pagué» y el verbo es «anotar»; «plan» solo cuando existe; «lo básico», «ahorro de emergencia» y «gastos del año» con un solo nombre; «pagado» en vez de «del camino»
- `f4ceb63` «Cuota» o «mínimo» según el tipo de deuda (spec 6l A, F3 · D1 dinámico): payKey() elige la clave completa en filas, hojas, formulario, paso 2 y paso 5; «pagos» cuando son varias; Tu plan con tres filas («Tus pagos», «Lo de más» en una sola clave, «Al mes, en total»); «Tu pago a deudas» desaparece
- `7c97d60` Las horas solo en dos lugares (spec 6l A, F3 · D2-A): el número grande de Hoy y Progreso; se quitan de la tarjeta y las filas de Deudas, de «Lo que debés, deuda por deuda», del recibo de Tu plata, de la cuenta del paso 4 y de ¿Y si…?; «horas de trabajo» fuera de la voz de la casa y «horas a casa» para las que vuelven
- `63487bf` Recibo de «Hasta que te paguen»: la fila del ahorro dice «Ahorro» a secas (con «Ahorro de emergencia» el monto se salía de la pantalla a 320 px)
- `59f6614` Pruebas a la conducta del spec 6l A (F3): el paso 2 dice «Tus pagos suman» o la palabra del tipo; «Cambiar mi pago» dice «Incluye los {monto} de {deuda}»; «Debés en total» ya no muestra horas y el reparto por deuda sigue cuadrando con Hoy

Skills: ninguno de los listados aplica (textos y lógica de la app; el informe es el .md de trabajo que pidió la tarea).

---

# Ronda 1 (arreglo del hallazgo del adversario)

Rama `proto/carril-1`, encima de `c8cb991` (F3 + F4 Hoy A + F2 nombre). Cinco commits, sin push. Solo se tocaron `app/index.html` y cuatro pruebas. Sin `(?<` (`grep -c` = 0), sin CSS, sin `simulate`/`rank`/`mins` (mathcheck corrido igual: pasa). Paridad I18N: 791 → **797** claves por idioma (`invariantes.py`: es 797 / en 797, `ok: true`).

## BLOQUEA 1 · «Día de pago» donde habla de la persona

- **Reproducido.** En `c8cb991`, `ct_today3_b` y `ct_today3n_b` decían «…hasta que te paguen» y `f_payday` «Día en que te pagan»: ninguna «día de pago» en el diccionario ES. La prueba nueva (abajo), corrida sobre una copia de `c8cb991` (`r1/prev/`), da `tour_until_says_payday: false` y `settings_says_your_payday: false` (`r1/hoytest-nuevo-sobre-c8cb991.txt`).
- **Arreglo** (`f98b841`):
  - `ct_today3_b` ES «Es un cálculo: lo que te queda de tu salario hasta tu día de pago. Tocá «Ver de dónde sale» para ver la cuenta.» · EN «It is an estimate: what is left of your pay until your payday. Tap “See how it adds up” to see the math.»
  - `ct_today3n_b` ES «Anotá lo básico y te decimos cuánto te queda hasta tu día de pago.» · EN «Add your essentials and we tell you what you have left until your payday.»
  - `f_payday` (campo de Ajustes) ES «Tu día de pago» · EN «Your payday» (SUPUESTO R1-1).
  - Para la deuda no cambia nada: «toca pagar el {día}», «Día que toca pagar».
- **Demostrado.** `hoytest.py` tiene dos verificaciones nuevas: el recorrido de Hoy en «Hasta que te paguen» dice «hasta tu día de pago» con lo básico y sin lo básico (y el inglés dice «until your payday»), y la etiqueta de `#sPay` en Ajustes es «Tu día de pago». Fallan en `c8cb991` y pasan en `HEAD`. Capturas `capturas-r1/*-recorrido-hasta.png` y `*-ajustes-dia-de-pago.png` (la fila de dos campos de Ajustes queda pareja: «Tu día de pago» cabe en una línea a 320).

## MENORES

1. **«pago a deudas» en ¿Y si…? → Gasto sorpresa**: arreglado (`668f356`). `wi_surprise_same` y `wi_surprise_part` dicen «Los otros {rest} salen de lo que pagás a tus deudas…» (EN «comes out of what you pay toward your debts»). Captura `capturas-r1/*-ysi-sorpresa.png` (Tarjeta cara: «Tu ahorro cubre ₡150,000. Los otros ₡250,000 salen de lo que pagás a tus deudas: 1 mes más al final.»). `brk_debts` «Pago a deudas» del recibo **se queda** (SUPUESTO 6 de la ronda 0): decisión de Wilmer; opciones «Tus deudas» o «Deudas».
2. **Una sola deuda: «Tus pagos»**: arreglado (`3810ea8`). Con una sola deuda viva, la primera fila de Tu plan y del paso 5 es «Tu mínimo» (tarjeta) o «Tu cuota» (préstamo), y la frase de Tu plan dice «Pagás {budget} al mes: {extra} más que tu mínimo/tu cuota. Eso de más baja tu deuda más rápido.» (con varias sigue «…más que tus pagos. Eso de más va a una sola deuda a la vez.»; con una, «a una sola deuda a la vez» no tenía sentido). Cuando el pago no cubre: «…pero tu mínimo es {mins}. Faltan {gap} para cubrirlo.» / «tu cuota es… cubrirla». `v725test.py` verifica tarjeta, préstamo y varias en Tu plan, en el aviso de faltante y en el paso 5, y que las tres filas sigan sumando `S.budget`: 9 verificaciones nuevas que fallan 6 de 6 en `c8cb991` (`r1/v725-nuevo-sobre-c8cb991.txt`) y pasan en `HEAD`. Capturas `*-tu-plan-una-tarjeta.png`, `*-tu-plan-un-prestamo.png`, `*-paso5-una-tarjeta.png`, `*-paso5-un-prestamo.png`, `*-tu-plan-en-una-tarjeta.png`.
   - Quedan con «pagos» aunque haya una sola deuda (no los marcó el adversario; son otras pantallas): `wi_short` («Primero hay que cubrir tus pagos»), `wz3_gap_pay`, `wi_job_r`, `r_short_b`, `mn_o_debts_s` («Tus pagos de este mes»). Mismo patrón (`payKey` + `_one_card/_loan`) si Wilmer lo quiere.
3. **Paso 4 y «¿Cuál me conviene?» con horas, «Orden de ataque» y «caminos»**: sin cambio. Es SUPUESTO 4 (Camino C + D3-A, carril 2); se cierra en la unión. En Tu plan también siguen «Orden de ataque» y «¿Qué es cada camino? Bola de nieve · Avalancha» (se ven en las capturas), por lo mismo.
4. **Horas en el historial de la hoja de la deuda y en «Ya pagué»**: sin cambio (SUPUESTO 3, horas que vuelven). Decisión de Wilmer.
5. **Inglés**: `plan_budget` EN arreglado (`3dbaf5d`): «What you add on top goes to one debt at a time.» Ya no queda ninguna clave EN con «extra» cuyo ES no diga «extra» (barrido del diccionario). **«anotar» con cuatro traducciones: sin cambio**, no es de una línea: son unas 20 claves EN (write down: `sh_pay_sub`, `prog_lead`, `ob_reveal_worth*`, `tip39`, `yearly_empty`, `wz_list_h`, `wz_err_none`; save: `confirm_pay`, `confirm_extra`, `pay_toast`, `pay_count`, `history_empty`, `dh_empty`, `hero_hours_zero`, `fund_toast_use`; record: `tip01`, `tip15`, `mn_o_hint`, `ct_mn2_b`, `wz5_month_diff`; log: `plan_split_left`, `wi_extra_how`, `extra_over`, `fl_start_sub`, `fl_empty`). Propuesta para la unión: «log» para pagos y movimientos, «write down» para listas, «Save» solo en botones de guardar.
6. **`f_budget` también lleva «Lo de más»**: sin cambio, ya estaba escrito. Si Wilmer cambia la palabra, son dos claves (`row_more`, `f_budget`), en ES y EN.
7. **Tercera fila de Tu plan («Al mes, en total», B.1, contra «Tus pagos al mes, con lo de más», A)**: sin cambio; que Wilmer lo confirme.

## Pruebas que la ronda 0 no había corrido y que F3 había roto

Al correr la suite completa aparecieron dos pruebas que el paso F3 no corrió y que esperaban los textos viejos (comparado contra copias de `68f1d83`, base, y `59f6614`, fin de F3, en `r1/base/` y `r1/f3end/`):

- `v729test.py`: `debt_view_has_data` buscaba «Día de pago» en la hoja de la deuda (ahora «Día que toca pagar», G0), `whatif_small_says_interest` buscaba «Te ahorrás» (ahora «Pagás {interest} menos de intereses», D2) y `p5_sum_rows` buscaba «Mínimos y cuotas» (ahora «Tus pagos», D1). Las tres pasan en la base y fallan desde `59f6614`.
- `synctest.py`: `asks_before_replace` esperaba «…por los del plan guardado. ¿Seguir?» (ahora «…por los del respaldo. ¿Seguir?», G0 «plan» solo cuando existe).

Actualizadas en `3e41e8b` a la conducta nueva, sin quitar ningún caso ni assert.

## Pruebas corridas en esta ronda (Chromium 1194, `HEAD` = `3e41e8b`), leídas valor por valor

Logs en `logs/r1/final/` (las siete pedidas), `logs/r1/resto/` (el resto de la suite), `logs/r1/v729-fix5.txt`, `logs/r1/synctest-fix5.txt`. Lector: `r1/rd.py` (lista claves, `false` y errores).

| Prueba | Exit | Claves | `false` | Errores de consola |
|---|---|---|---|---|
| invariantes.py | 0 | i1–i8 `true`, `i6_leaks: []`, i18n es 797 / en 797 `ok`; deshacer ok (6→5, 9,200,000); confirmación ok; recorrido ok | ninguno | `[]` |
| wiztest.py | 0 | 43 | `after.banner` (igual en la base 68f1d83, ver ronda 0) | `[]` a 390/360/320, `layout_problems: []` |
| v725test.py | 0 | 157 (9 nuevas `one_word_*`) | ninguno | `[]` en todos los grupos |
| v727test.py | 0 | 86 | ninguno | `[]` |
| v734test.py | 0 | 48 | ninguno | `[]` |
| hoytest.py | 0 | 53 (2 nuevas) | ninguno | `[]` |
| journey.py | 0 | 27 | ninguno, `toggle_failures: []` | `[]` |
| v729test.py | 1 | 98 | solo `tour_never_covers` (ver abajo) | `[]` |
| synctest.py | 0 | 41 | ninguno | `[]` |
| mathcheck.py | 0 | ok | ninguno | — |
| onbtest.py | 0 | 21 | `after.onb` (igual en base, f3end y c8cb991) | `[]` |
| v710.py | 0 | 25 | los 9 `*_insurance_shown` (igual en base, f3end y c8cb991) | `[]` |
| nametest, v740test, presupuestocheck, presupuestotest, syncfix, botonestest, margenestest | 0 | 33 / 14 / 93 / 38 / 99 / 30 / 832 | ninguno | `[]` (syncfix: las dos claves `error_503_*` son `true`) |
| campostest.py, seguridadtest.py | 0 | 97 / 46 | los `false` son valores esperados (validador que rechaza, no se conecta); ambas usan assert y salen con 0 | `[]` |
| achtest.py | 1 | traceback | — | — |
| stktest.py | 1 | 26 | `drop_ok` | `[]` |

Fallas que **no** vienen de F3 ni de esta ronda (comprobado con las copias):
- `v729test tour_never_covers`: falla igual en la base `68f1d83`. A 320×568 la ventana del recorrido sobre «Hasta que te paguen» queda de 13 px (base) / 13–15 px (HEAD, también en el primer consejo de Tu plata); el umbral es 20. Diagnóstico: `r1/tourdiag.py`. Viene de F1 (letra más grande, tarjeta del recorrido más alta).
- `stktest drop_ok`: falla igual en `68f1d83`, `59f6614` y `c8cb991` (`drop` trae `img, img, svg, svg` y la prueba espera tres).
- `achtest`: pasa en `68f1d83` y en `59f6614`, falla desde `c8cb991` en la línea 39 (`#hoursCard .big` ya no existe: con Hoy A las horas van en la tarjeta chica). Es de F4 · Hoy A (`cf5fc49`); queda para ese paso o para la unión.
- `wiztest after.banner`, `onbtest after.onb` y los `*_insurance_shown` de `v710`: iguales en la base.

## Claves I18N de esta ronda (ES y EN)

| Tipo | Clave | ES | EN |
|---|---|---|---|
| cambiada | `ct_today3_b` | …hasta tu día de pago. Tocá «Ver de dónde sale» para ver la cuenta. | …until your payday. Tap “See how it adds up” to see the math. |
| cambiada | `ct_today3n_b` | Anotá lo básico y te decimos cuánto te queda hasta tu día de pago. | Add your essentials and we tell you what you have left until your payday. |
| cambiada | `f_payday` | Tu día de pago | Your payday |
| cambiada | `wi_surprise_same` | …salen de lo que pagás a tus deudas, pero no cambia el mes en que terminás. | …comes out of what you pay toward your debts, but the month you finish does not change. |
| cambiada | `wi_surprise_part` | …salen de lo que pagás a tus deudas: unos {months} meses más al final. Para eso está el ahorro. | …comes out of what you pay toward your debts: about {months} more months at the end. This is what savings are for. |
| cambiada (solo EN) | `plan_budget` | (sin cambio) | …more than your payments. What you add on top goes to one debt at a time. |
| nueva | `row_mins_card` / `row_mins_loan` | Tu mínimo / Tu cuota | Your minimum payment / Your installment |
| nueva | `plan_budget_one_card` / `_loan` | Pagás {budget} al mes: {extra} más que tu mínimo / tu cuota. Eso de más baja tu deuda más rápido. | You pay {budget} a month: {extra} more than your minimum payment / installment. What you add on top pays your debt down faster. |
| nueva | `plan_budget_short_one_card` / `_loan` | Pagás {budget} al mes, pero tu mínimo es {mins} / tu cuota es {mins}. Faltan {gap} para cubrirlo / cubrirla. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte. | You pay {budget} a month, but your minimum payment / installment is {mins}. {gap} short of covering it. Tap “Change my payment”, or talk to your bank before you fall behind. |

Ninguna clave quitada ni renombrada en esta ronda.

## Código (por función)

- `vDebts()`: `one` = la única deuda viva, o `null`; elige `payKey('plan_budget_one'|'plan_budget_short_one', one)` y `payKey('row_mins', one)` en el recibo `#planSum`; con varias, las claves de siempre.
- `renderWiz()`, paso 5: la primera fila de `#wSum` usa `payKey('row_mins', …)` con una deuda viva, igual que ya hacía el paso 2 (`wizLive()>1`).

## SUPUESTOS de esta ronda

- **R1-1 · `f_payday` pasa a «Tu día de pago».** El spec 6l dice «Día de pago se queda donde habla de la persona («tu día de pago»)». El campo de Ajustes es justo eso. Además, Ajustes B (b) ya lo escribe «Día de pago › 15» y una tarea de la prueba con personas (6l C) es «encontrar el día de pago en Ajustes». Los títulos «Hasta que te paguen» (`ct_today3_t`, `eb_until`) se quedan: G0 usa «cuando te pagan» para la persona, y F4 aprobó «Te quedan ₡X hasta el 15». Quedan las dos formas: el sustantivo «tu día de pago» y el verbo «cuando te pagan / hasta que te paguen». Si Wilmer quiere una sola, es una decisión suya. Ojo para la unión: el carril 2 (Ajustes B) puede tocar la misma línea del diccionario.
- **R1-2 · «salen de lo que pagás a tus deudas»** en vez de «…de lo que pagás al mes», que sugirió el adversario: «al mes» se puede leer como todo lo que gastás en el mes, no lo que va a deudas.
- **R1-3 · Con una deuda, «Eso de más baja tu deuda más rápido»**: es la frase que ya usa el paso 2 con una deuda (`wz2_b_one`). «A una sola deuda a la vez» no tiene sentido cuando hay una sola.
- **R1-4 · EN a 320**: «Your minimum payment» ocupa dos renglones en el recibo de Tu plan, igual que «Each month, in total» desde la ronda 0. No se sale de la pantalla (`scrollWidth` ≤ ancho en las 8 combinaciones).

## Capturas (`capturas-r1/`, 80, `device_scale_factor=2`, errores de consola `[]` y sin desborde horizontal en las 8 combinaciones)

«Tarjeta cara» (`cards-*`) y el de siempre (`siempre-*`, `sample()`), a 430 y 320, de día y de noche: `recorrido-hasta`, `ajustes-dia-de-pago`, `ysi-sorpresa`, `tu-plan-varias`, `tu-plan-una-tarjeta`, `tu-plan-un-prestamo`, `paso5-una-tarjeta`, `paso5-un-prestamo`, `tu-plan-en`, `tu-plan-en-una-tarjeta`. Script: `r1/r1caps.py`; textos leídos de cada pantalla en `r1/r1caps.json`. Miré `cards-320-dark-recorrido-hasta`, `siempre-430-light-recorrido-hasta`, `cards-320-dark-ajustes-dia-de-pago`, `cards-320-dark-ysi-sorpresa`, `siempre-320-{light,dark}-tu-plan-una-tarjeta`, `cards-430-light-tu-plan-un-prestamo`, `cards-320-light-paso5-una-tarjeta`, `siempre-320-dark-paso5-un-prestamo`, `siempre-320-dark-tu-plan-en` y `cards-320-dark-tu-plan-en-una-tarjeta`: todo dentro de la pantalla, la fila de dos campos de Ajustes pareja y alineada abajo. A 320×568 el recorrido tapa casi toda la tarjeta de «Hasta que te paguen». Pasa igual en la base (`tour_never_covers`); no viene de esta ronda. Las capturas de esta ronda limpian `S.tips` después del recorrido de Hoy y recalculan logros después de dejar una sola deuda, para que ningún consejo ni aviso tape la tarjeta.

## Qué quedó sin hacer y por qué

- `brk_debts` «Pago a deudas», horas en el historial y en «Ya pagué», la palabra de la fila 2 (`row_more` + `f_budget`), la tercera fila de Tu plan: decisiones de Wilmer (arriba).
- Unificar «anotar» en inglés: unas 20 claves, no es de una línea. Propuesta escrita arriba.
- «pagos» con una sola deuda en `wi_short`, `wz3_gap_pay`, `wi_job_r`, `r_short_b` y `mn_o_debts_s`: el adversario no los marcó y no son de una línea; mismo patrón si se quiere.
- Paso 4, «¿Cuál me conviene?», «Orden de ataque» y «caminos»: carril 2 (Camino C + D3-A).
- `achtest` (F4) y `tour_never_covers` / `stktest drop_ok` (de antes de F3): no son de este paso.
- Caché de `app/sw.js` y nota de versión: se numeran al unir (6l E).

## Commits de la ronda 1 (rama `proto/carril-1`, sobre `c8cb991`)

- `f98b841` «Día de pago» se queda donde habla de la persona (spec 6l A, F3; ronda 1 del adversario): el recorrido en «Hasta que te paguen» dice «hasta tu día de pago» (con y sin lo básico) y el campo de Ajustes se llama «Tu día de pago» (EN «until your payday», «Your payday»); para la deuda sigue «toca pagar el {día}». hoytest lo verifica
- `668f356` ¿Y si…? → Gasto sorpresa ya no dice «pago a deudas» (spec 6l A, F3: «Tu pago a deudas» desaparece; ronda 1 del adversario): lo que el ahorro no cubre «sale de lo que pagás a tus deudas» (EN «comes out of what you pay toward your debts»)
- `3dbaf5d` Tu plan en inglés: «What you add on top goes to one debt at a time» en vez de «That extra goes…»; «extra» queda solo para «Extra money came in» (spec 6l B1 y 6e7 A; ronda 1 del adversario)
- `3810ea8` Con una sola deuda, Tu plan y el paso 5 dicen su palabra (spec 6l A, F3 · D1; ronda 1 del adversario): la primera fila es «Tu mínimo» o «Tu cuota» y la frase dice «más que tu mínimo / tu cuota. Eso de más baja tu deuda más rápido» (o «tu mínimo es… Faltan… para cubrirlo»); «Tus pagos» queda para cuando son varias. […] v725test lo verifica con tarjeta, préstamo y varias, y que las tres filas sigan sumando
- `3e41e8b` Pruebas que el paso F3 no había corrido, a sus textos nuevos (spec 6l A, F3; ronda 1): v729test busca «Día que toca pagar» en la hoja de la deuda, «menos de intereses» en ¿Y si…? y «Tus pagos» en el paso 5; synctest espera «…por los del respaldo. ¿Seguir?». […]

Skills: no usé ninguno. La lista no trae uno que aplique a textos de la app ni a pruebas con Playwright. `code-review` se corre en la unión (6l E). Este informe es el .md de trabajo que pidió la tarea, no un artefacto.

## Cómo llegué aquí (ronda 1)

- **Qué supuse.** Que el bloqueante es real: la línea 16 del 6l es la palabra de Wilmer, escrita sobre G0. Por eso devolví «tu día de pago» donde estaba en la base (las dos frases del recorrido) y lo llevé al campo de Ajustes.
- **Qué pesé más.** Que cada arreglo tenga una prueba que falle antes y pase después. Lo comprobé corriendo las pruebas nuevas sobre una copia de `c8cb991`. También corrí la suite entera, no solo las siete pedidas. Así aparecieron cuatro verificaciones de F3 que nadie había corrido (v729test, synctest).
- **Dónde tengo dudas.** En el menor 2 hice más que una línea: seis claves y dos lugares en el código. Lo hice porque el spec (D1, «en cada fila, hoja y paso») lo pide y el patrón ya existía en el paso 2 y en «Cambiar mi pago». Si la regla era solo una línea, ese commit (`3810ea8`) se puede revertir solo, sin tocar los demás. También dudo de `f_payday`: cambiarlo es leer el spec al pie de la letra, pero el campo nunca dijo «día de pago».
- **Sesgos posibles.** Soy el mismo que construyó el paso, así que puedo leer el spec a favor de lo que ya hice. Para compensar, comparé cada falla con la base antes de decir que no era mía.

---

# Ronda 2 (arreglos de `adversario-2.md`, rama `proto/carril-1`, sobre `3e41e8b`)

## BLOQUEA N1 · Una deuda en ₡0 decía «toca pagar el {día}» en Deudas

- **Reproducido** en `3e41e8b` con `r2/cero.py` (Chromium 1194, 320 de noche):
  - «Muchas deudas pequeñas»: «Crédito en la tienda», saldo 0 → «mínimo ₡15,000 · 30% · toca pagar el 2» (EN «minimum ₡15,000 · 30% · due on the 2»).
  - El de siempre con dos deudas en 0 → «mínimo ₡55,500 · 36% · toca pagar el 5» y «cuota ₡165,000 · 18% · toca pagar el 15».
  - Errores de consola: `[]`.
- **Arreglo** (`feeeef4`, `vDebts()`, la fila de «Tus deudas»): si `d.balance>.005`, la línea chica sigue igual («cuota/mínimo · tasa · toca pagar el {día}»). Si no, dice `t('dh_zero')`: «Esta deuda ya está en cero.» (EN «This debt is already at zero.»). Es la misma frase con que empieza la hoja de esa deuda. No hay clave nueva.
- **Demostrado.**
  - `v727test.py` tiene dos verificaciones nuevas en el bloque de textos:
    - `zero_debt_row_no_due`: en «Muchas deudas pequeñas», la tarjeta en cero y además un préstamo que se deja en cero dicen exactamente «Esta deuda ya está en cero.», sin «toca pagar». Las deudas con saldo siguen con «toca pagar el ».
    - `zero_debt_row_no_due_en`: lo mismo en inglés.
  - Las dos fallan sobre una copia de `3e41e8b` (`r2/v727-nuevo-sobre-3e41e8b.txt`, `AssertionError: ['zero_debt_row_no_due', 'zero_debt_row_no_due_en']`) y pasan en HEAD.
  - Capturas en `capturas-r2/*-deudas-en-cero-{es,en}.png`: «Tarjeta cara» con «Préstamo de la cooperativa» en 0, el de siempre con «Tarjeta BAC» en 0 y «Muchas deudas pequeñas». Están a 430 y 320, de día y de noche. Las vi; ninguna fila con saldo 0 dice «toca pagar» ni «due on».
- **Fuera de la fila, ya estaba bien** (lo revisé):
  - `due_on` y `focus_body` solo se pintan para pagos pendientes (`monthPayments()`, solo deudas con saldo).
  - La hoja de la deuda en cero muestra «Esta deuda ya está en cero.» arriba. Abajo, en sus datos, sigue el rótulo «Día que toca pagar», que es una etiqueta y no una instrucción. El adversario lo dio por bueno.

## MENORES

- **N3 · EN «about 1 more months»**: arreglado (`03842fd`). `plural()`, en inglés, también cambia «1 more months» por «1 more month». Es una regla más con grupo de captura, sin lookbehind.
  - `v727test` `surprise_one_more_month_en` revisa tres casos: con 1 dice «1 more month», con 2 dice «2 more months» y en español sigue «1 mes más». Falla en `feeeef4` (`r2/v727-n3-sobre-feeeef4.txt`) y pasa en HEAD.
  - Captura `capturas-r2/{cards,siempre}-*-ysi-sorpresa-en.png`: «…about **1 more month** at the end.»
- **N4 · `f_payday` «Tu día de pago»**: cambiado a «Día de pago» (EN «Payday») en `ce94ed4`.
  - Así calza con las etiquetas vecinas («Lo básico al mes», «Ahorro al mes», «Horas que trabajás al mes») y con como el spec escribe el campo (6l B4b, «Día de pago › 15»). En las frases sigue «tu día de pago».
  - `hoytest` `settings_says_your_payday` espera el texto nuevo en ES y además revisa el EN. No se quitó la verificación.
  - A 320 y 430 la fila de dos campos queda pareja abajo (inputs en 337/337 y 537/537 px, `r2/r2caps.json`). Captura `capturas-r2/*-ajustes-dia-de-pago.png`.
  - Ojo para la unión: el carril 2 (Ajustes B) toca la misma línea del diccionario. Si allá también dice «Día de pago», el cambio coincide.
- **N2 · «tu pago del mes»** en `plan_split_sum`, `plan_split_left` y `plan_split_over`, y «Cuánto pago al mes» en `sh_budget_h`: sin cambio.
  - No es de una línea: son cuatro claves en ES y EN.
  - El spec no da el nombre que reemplaza a «Tu pago a deudas». La propuesta del adversario («Suman {total}: lo que pagás al mes.») queda para Wilmer.
  - Hoy esa cosa tiene cuatro nombres: «Al mes, en total», «tu pago del mes», «Cuánto pago al mes» y «Cambiar mi pago».
- **N5 · la palabra de la fila 2 en tres claves** (`row_more` «Lo de más», `f_budget` «Lo de más, al mes», `r_short_b` «…o lo de más que ponés a deudas…»): sin cambio.
  - Dejarla en una sola clave obligaría a armar `f_budget` y `r_short_b` con un `{more}` adentro. Eso es frase armada con pedazos (regla 7) y además rompe las mayúsculas a media frase.
  - Si Wilmer cambia la palabra, son estas tres claves en ES y en EN. Si elige otra palabra, también conviene revisar «Eso de más…» en `plan_budget*`.
- **Plural con una sola deuda** en «Tus pagos de este mes» (`mn_o_debts_s`), «Primero hay que cubrir tus pagos» (`wi_short`), `wz3_gap_pay`, `wi_job_r` y `r_short_b`: sin cambio, como quedó escrito en la ronda 1. No es de una línea.
- **Siguen esperando decisión de Wilmer** (sin cambio):
  - horas en el historial y en «Ya pagué» (SUPUESTO 3);
  - paso 4 con horas y apodos (SUPUESTO 4, carril 2);
  - `brk_debts` «Pago a deudas»;
  - la tercera fila «Al mes, en total»;
  - «anotar» con cuatro traducciones en EN (la propuesta está en la ronda 1).
- **Fuera de F3** (sin cambio):
  - `v729 tour_never_covers` falla igual en la base `68f1d83`.
  - `achtest` falla desde `c8cb991` (F4).
  - Ajustes sigue diciendo «Salario neto al mes» (F2 solo lo quita de la bienvenida).

## Código (por función)

- `vDebts()`, la fila de «Tus deudas»: con saldo pinta `min_mo_* · due_day` y en cero pinta `dh_zero`.
- `plural()`: una regla EN más (`1 more months` → `1 more month`).

## Claves I18N de esta ronda (ES y EN)

| Tipo | Clave | ES | EN |
|---|---|---|---|
| cambiada | `f_payday` | Día de pago (era «Tu día de pago» en la ronda 1; en la base, «Día en que te pagan») | Payday (era «Your payday»; en la base, «Day you get paid») |
| usada en un lugar nuevo | `dh_zero` | Esta deuda ya está en cero. | This debt is already at zero. |

Ninguna clave nueva, quitada ni renombrada. La paridad queda en 797/797. También agregué la fila de `f_payday` a `tabla-claves.md`.

## SUPUESTOS de esta ronda

- **R2-1 · La deuda en cero dice `dh_zero` en vez de solo quitar «· toca pagar el {día}».**
  - Con D1 la fila dice «cuota ₡165,000» o «mínimo ₡55,500» con la palabra completa. En una deuda pagada eso también se lee como algo que hay que pagar, porque ya no hay cuota.
  - «Esta deuda ya está en cero.» es verdad, ya existe en los dos idiomas y es lo primero que dice su hoja.
  - Se pierde la tasa de una deuda pagada en la fila, pero sigue en la hoja.
  - El adversario dio las dos salidas como válidas. Si Wilmer prefiere ver «mínimo ₡15,000 · 30%» en la fila de una deuda pagada, el cambio es de una línea.
- **R2-2 · `f_payday` «Día de pago» deshace el R1-1.** En la ronda 1 lo puse con «Tu» leyendo al pie de la letra «(«tu día de pago»)». El adversario mostró que el mismo spec escribe el campo «Día de pago» (6l B4b) y que las vecinas no llevan «Tu». Las dos lecturas cumplen la línea de Wilmer, y esta es la más pareja.
- **R2-3 · N3 deja «about 1 more month».** En español, `plural()` quita «unos» delante de 1. En inglés, «about 1 more month» es correcto, así que no quité «about».

## Pruebas (Chromium 1194, HEAD `ce94ed4`), leídas valor por valor

Los logs están en `r2/logs/final/` y el lector es `r1/rd.py`.

| Prueba | Exit | Claves | `false` | Errores de consola |
|---|---|---|---|---|
| invariantes.py | 0 | i1–i8 `true`, `i6_leaks: []`, i18n es 797 / en 797 `ok`; deshacer 6→5 con 9,200,000; confirmación ok; recorrido ok | ninguno | `[]` |
| wiztest.py | 0 | 43 | `after.banner`, igual en la base `68f1d83` (ya escrito en la ronda 0) | `[]` a 390/360/320; `layout_problems: []` |
| v725test.py | 0 | 157 | ninguno | `[]` |
| v727test.py | 0 | 91 (86 + 5 nuevas: `zero_debt_rows.es/.en`, `zero_debt_row_no_due`, `zero_debt_row_no_due_en`, `surprise_one_more_month_en`) | ninguno | `[]` |
| v734test.py | 0 | 48 | ninguno | `[]` |
| hoytest.py | 0 | 53 (`settings_says_your_payday` con el texto nuevo) | ninguno | `[]` |
| journey.py | 0 | 27 | ninguno; `toggle_failures: []` | `[]` |
| v729test.py | 1 | 98 | solo `tour_never_covers`, igual en la base `68f1d83` | `[]` |
| synctest.py | 0 | 41 | ninguno | `[]` |
| mathcheck.py | 0 | 240 + 400 escenarios | 0 diferencias, `split_sum_bad: 0` | — |
| margenestest.py | 0 | 832 | ninguno | `[]` |
| botonestest.py | 0 | 30 | ninguno | `[]` |

Margenestest y botonestest los corrí porque N4 cambia la etiqueta de una fila de dos campos. No se quitó ninguna verificación ni ningún assert. La única clave R que cambió de texto esperado es `settings_says_your_payday`.

## Capturas (`capturas-r2/`, 44, `device_scale_factor=2`, sin el aviso flotante)

- Escenarios: «Tarjeta cara» (`cards-*`), el de siempre (`siempre-*`, `sample()`) y «Muchas deudas pequeñas» (`small-*`). Cada uno a 430 y 320, de día y de noche.
- Pantallas:
  - `deudas-en-cero-es` y `deudas-en-cero-en`;
  - `ajustes-dia-de-pago`: en español con el de siempre; en inglés con «Tarjeta cara» y «Muchas deudas pequeñas», porque `loadDemo` conserva el idioma del paso anterior;
  - `ysi-sorpresa-en`.
- Script `r2/r2caps.py`; textos leídos en `r2/r2caps.json`.
- En las 12 combinaciones: errores de consola `[]` y sin desborde horizontal.
- Las que miré:
  - `cards-320-dark-deudas-en-cero-es`, `small-430-light-deudas-en-cero-es` y `siempre-320-dark-deudas-en-cero-en`;
  - `siempre-320-dark-ajustes-dia-de-pago`, `siempre-430-light-ajustes-dia-de-pago` y `cards-320-light-ajustes-dia-de-pago`;
  - `cards-320-dark-ysi-sorpresa-en`.

## Qué quedó sin hacer y por qué

- N2, N5 y el plural con una sola deuda: no son de una línea. N2 y N5 además piden una palabra que decide Wilmer, y N5 choca con la regla 7.
- Caché de `app/sw.js` y nota de versión: no se subieron. Se numeran al unir (6l E), igual que en las rondas 0 y 1. El `code-review` lo señaló, y así queda dicho.
- Lo de otros pasos (`achtest`, `tour_never_covers`, «Salario neto al mes»): no es de F3.

## Commits de la ronda 2 (rama `proto/carril-1`, sobre `3e41e8b`)

- `feeeef4` Deudas: una deuda en ₡0 ya no dice «toca pagar el {día}» (spec 6l A, F3 · G0; ronda 2 del adversario): en «Tus deudas», la fila de una deuda sin saldo dice «Esta deuda ya está en cero.» (dh_zero […]) en vez de su cuota o mínimo y el día […]. v727test lo verifica con una tarjeta y un préstamo en cero, en español e inglés (falla en 3e41e8b, pasa ahora)
- `03842fd` ¿Y si…? → Gasto sorpresa en inglés con un mes: «about 1 more month», no «1 more months» (ronda 2 del adversario, N3; venía de antes de F3): plural() en inglés también atrapa «1 more months». […] v727test lo verifica con 1 y 2 meses, en inglés y en español (falla en feeeef4, pasa ahora)
- `ce94ed4` Ajustes: el campo se llama «Día de pago», sin «Tu» (ronda 2 del adversario, N4; spec 6l A y B4b): […] EN «Payday». hoytest espera el texto nuevo en español e inglés, sin quitar la verificación

## Skills (regla 11)

- **`code-review` (nivel bajo).** La primera corrida, con `3e41e8b..HEAD`, se hizo en el repo principal y revisó otra rama, así que no cuenta. La segunda, con `3e41e8b..ce94ed4`, no encontró nada que se rompa al correr. Solo señaló que el caché de `sw.js` no sube, y eso se decide en la unión (6l E). Esa corrida no verificó que `dh_zero` exista en los dos idiomas; lo verifiqué aparte (líneas del diccionario ES y EN, e `invariantes` con 797/797).
- **No aplicaban:** los de documentos, gráficos y artefactos. Este informe es el .md de trabajo que pidió la tarea.

## Cómo llegué aquí (ronda 2)

- **Qué supuse.** Que el bloqueante es real y nació en G0: la base decía «día 2», un dato, y G0 lo volvió «toca pagar el 2», una instrucción. Lo reproduje antes de tocar nada.
- **Qué pesé más.** Que la fila diga algo verdadero en el estado al que el producto quiere llevar a la persona, sin texto nuevo. Por eso usé `dh_zero` y no solo quité el día. También pesé que cada arreglo tenga una prueba que falle antes y pase después; lo comprobé con copias de `3e41e8b` y `feeeef4`.
- **Dónde tengo dudas.**
  - En R2-1: esconder la cuota o el mínimo de una deuda pagada es más que lo mínimo que pidió el adversario.
  - En N4 cambié de lado entre una ronda y otra. Las dos lecturas del spec se sostienen, y elegí la que calza con las vecinas y con B4b.
- **Sesgos posibles.** Soy el mismo que construyó el paso y no vio el caso de la deuda en cero. Para compensar, busqué todas las claves con «toca pagar» y «{day}» y revisé dónde se pintan, no solo la fila que señaló el adversario.
