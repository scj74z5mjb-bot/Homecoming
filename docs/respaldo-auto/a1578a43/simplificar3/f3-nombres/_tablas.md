
### G0 · dia_deuda

«Toca pagar el {day}» para la deuda; «cuando te pagan» para tu quincena. Se separan las dos cosas que hoy se llaman «día de pago».

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `dv_due` | Día de pago | Día que toca pagar | 3 → 4 |
| `f_due` | Día de pago (1–31) | Día que toca pagar (1–31) | 4 → 5 |
| `wz_err_due` | El día de pago va del 1 al 31. | El día que toca pagar va del 1 al 31. | 9 → 10 |
| `due_on` | vence el {day} | toca pagar el {day} | 3 → 4 |
| `due_day` | día {day} | toca pagar el {day} | 2 → 4 |
| `ct_today3_b` | Es un cálculo: lo que te queda de tu salario hasta el día de pago. Tocalo para ver de dónde sale. | Es un cálculo: lo que te queda de tu salario hasta que te paguen. Tocalo para ver de dónde sale. | 21 → 20 |
| `ct_today3n_b` | Anotá tus gastos básicos y te decimos cuánto te queda hasta el día de pago. | Anotá lo básico y te decimos cuánto te queda hasta que te paguen. | 15 → 13 |
| **Total** | | | **57 → 60** |

### G0 · anotar

Un solo verbo: «anotar». «Registrar» desaparece. La hoja se llama igual que el botón que la abre («Ya pagué», «Me cayó plata extra»).

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `sh_pay_h` | Registrar el pago | Ya pagué | 3 → 2 |
| `sh_pay_sub` | Registrá lo que ya pagaste. Homecoming nunca mueve plata. | Anotá lo que ya pagaste. Homecoming nunca mueve plata. | 9 → 9 |
| `confirm_pay` | Confirmar pago | Anotar el pago | 2 → 3 |
| `pay_toast` | Pago registrado. {hours} horas a casa. | Pago anotado. {hours} horas a casa. | 6 → 6 |
| `pay_count` | Pagos registrados | Pagos anotados | 2 → 2 |
| `achh_pay1` | Registraste tu primer pago. | Anotaste tu primer pago. | 4 → 4 |
| `history_empty` | Tu primer pago registrado empieza el historial. | Tu primer pago anotado empieza el historial. | 7 → 7 |
| `dh_empty` | Todavía no hay pagos registrados de esta deuda. | Todavía no anotaste pagos de esta deuda. | 8 → 7 |
| `sh_extra_h` | Registrar un pago extra | Me cayó plata extra | 4 → 4 |
| `confirm_extra` | Registrar pago extra | Anotar el pago extra | 3 → 4 |
| `fund_toast_use` | Registrado. Te quedan {fund}. | Anotado. Te quedan {fund}. | 4 → 4 |
| `remove_confirm` | ¿Quitar {name} de tu plan? No registra ningún pago. | ¿Quitar {name} de tu plan? No anota ningún pago. | 9 → 9 |
| `ob_reveal_worth` | Tu saldo es información. No dice nada de tu valor. Cada pago que registrés trae horas de vuelta a casa. | Tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | 20 → 20 |
| `ob_reveal_worth_name` | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que registrés trae horas de vuelta a casa. | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | 21 → 21 |
| `wi_extra` | Si me cae plata extra | Pongo un pago extra | 5 → 4 |
| **Total** | | | **107 → 106** |

### G0 · plan

«Plan» solo nombra lo que armás en Armá tu plan (tu pago a deudas y cuál va primero). No se dice antes de que exista ni para «tus datos».

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `ob_h2hint` | Sumá lo que pagás de tarjetas y préstamos en un mes normal. Tu plan empieza con este número. | Sumá lo que pagás de tarjetas y préstamos en un mes normal. | 18 → 12 |
| `sy_pair_note` | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar el mismo plan. | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar los mismos datos. | 20 → 20 |
| `sy_join_replace` | Los datos de este teléfono se cambian por los del plan guardado. ¿Seguir? | Los datos de este teléfono se cambian por los del respaldo. ¿Seguir? | 13 → 12 |
| `sy_off_hint` | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja. | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan las cuentas en pareja. | 36 → 36 |
| **Total** | | | **87 → 80** |

### G0 · pago_deudas

Lo que vos ponés al mes a todas tus deudas se llama «tu pago a deudas». «Total al mes», «Cuánto pago al mes», «tu pago del mes» y «la plata del mes» desaparecen.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz2_eb` | Paso 2 de 4 · Tu pago al mes | Paso 2 de 4 · Tu pago a deudas | 8 → 8 |
| `wz5_row_total` | Total al mes | Tu pago a deudas al mes | 3 → 6 |
| `sh_budget_h` | Cuánto pago al mes | Tu pago a deudas | 4 → 4 |
| `change_budget` | Cambiar mi pago | Cambiar mi pago a deudas | 3 → 5 |
| `mn_o_debts_s` | Tu pago del mes, según el plan | Tu pago a deudas de este mes | 7 → 7 |
| `wz3_gap` | Con estos números, la plata del mes no alcanza por {gap}. Para que alcance, podés apartar hasta &lt;strong&gt;{max}&lt;/strong&gt; al mes. | Con estos números, lo que te llega no alcanza por {gap}. Para que alcance, podés apartar hasta &lt;strong&gt;{max}&lt;/strong&gt; al mes. | 20 → 20 |
| **Total** | | | **45 → 50** |

### G0 · basico

Un nombre: «lo básico», y una sola lista de ejemplo: casa, comida, pasajes y recibos. «Gastos básicos» desaparece.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `st_ess_t` | Tus gastos básicos | Lo básico | 3 → 2 |
| `st_ess_b` | Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda. | Casa, comida, pasajes y recibos. Con eso sabemos cuánto te queda. | 11 → 11 |
| `mn_o_ess_s` | Casa, comida, pasajes, recibos | Casa, comida, pasajes y recibos | 4 → 5 |
| `f_ess` | Gastos básicos al mes | Lo básico al mes | 4 → 4 |
| `until_need_ess` | Agregá tus gastos básicos para ver cuánto te queda. | Anotá lo básico para ver cuánto te queda. | 9 → 8 |
| `until_add_ess` | Agregar gastos básicos | Anotar lo básico | 3 → 3 |
| `ct_mn1n_b` | Anotá tus gastos básicos y te decimos cuánto te queda del mes y por semana. Tu ahorro sigue aquí, más abajo. | Anotá lo básico y te decimos cuánto te queda del mes y por semana. Tu ahorro de emergencia sigue aquí, más abajo. | 21 → 22 |
| `wz3_no_ess` | Todavía no pusiste tus gastos básicos. Los podés agregar después en Ajustes. | Todavía no anotaste lo básico. Lo podés agregar después en Ajustes. | 12 → 11 |
| `ob_reveal_hint` | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, tus gastos básicos. | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico. | 29 → 28 |
| `sav_months` | {months} de gastos básicos | {months} de lo básico | 4 → 4 |
| `sav_need_ess` | Agregá tus gastos básicos para saber cuántos meses te cubre tu ahorro. | Anotá lo básico para saber cuántos meses te cubre tu ahorro de emergencia. | 12 → 13 |
| `wi_surprise_cover` | Tu ahorro lo cubre completo. Te quedan &lt;strong&gt;{left}&lt;/strong&gt; ({months} de gastos básicos) y el plan no se mueve. | Tu ahorro de emergencia lo cubre completo. Te quedan &lt;strong&gt;{left}&lt;/strong&gt; ({months} de lo básico) y el plan no se mueve. | 18 → 20 |
| `tip07` | Un mes de gastos básicos ahorrado evita que un imprevisto se vuelva deuda nueva. | Un mes de lo básico ahorrado evita que un imprevisto se vuelva deuda nueva. | 14 → 14 |
| `achh_ess` | Pusiste tus gastos básicos. | Anotaste lo básico. | 4 → 3 |
| **Total** | | | **148 → 148** |

### G0 · ahorro

Un nombre: «ahorro de emergencia». «Apartá para imprevistos», «colchón» y «tus ahorros» desaparecen. Se explica la primera vez que sale (paso 3 y próximos pasos), en una línea.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `mn_o_fund` | Apartá para imprevistos | Apartá tu ahorro de emergencia | 3 → 5 |
| `wz3_eb` | Paso 3 de 4 · Tu ahorro | Paso 3 de 4 · Ahorro de emergencia | 6 → 7 |
| `wz3_h` | ¿Cuánto apartás al mes para imprevistos? | ¿Cuánto apartás al mes para tu ahorro de emergencia? | 6 → 9 |
| `wz3_b` | Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora. | Es plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco: una semana de lo básico, después un mes. Cero también vale por ahora. | 30 → 29 |
| `grp_cushion` | Tu colchón | Ahorro de emergencia | 2 → 3 |
| `ach_fund0` | Primer colchón | Primer ahorro | 2 → 2 |
| `ach_fund1` | Un mes de colchón | Un mes de ahorro | 4 → 4 |
| `ach_fund2` | Dos meses de colchón | Dos meses de ahorro | 4 → 4 |
| `ach_fund3` | Tres meses de colchón | Tres meses de ahorro | 4 → 4 |
| `brk_fund` | Ahorro | Ahorro de emergencia | 1 → 3 |
| `sav_lead` | Lo que te queda, qué hacer cuando te pagan, y tus ahorros. | Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia. | 12 → 14 |
| `wi_extra_gain` | Terminás &lt;strong&gt;{months}&lt;/strong&gt; antes y te ahorrás &lt;strong&gt;{interest}&lt;/strong&gt; de intereses ({hours} horas). | Terminás &lt;strong&gt;{months}&lt;/strong&gt; antes y pagás &lt;strong&gt;{interest}&lt;/strong&gt; menos de intereses ({hours} horas). | 11 → 11 |
| `wi_extra_gain_same` | Te ahorrás &lt;strong&gt;{interest}&lt;/strong&gt; de intereses ({hours} horas). El mes en que terminás todo no cambia. | Pagás &lt;strong&gt;{interest}&lt;/strong&gt; menos de intereses ({hours} horas). El mes en que terminás todo no cambia. | 15 → 15 |
| `wi_extra_r` | Esa plata va a &lt;strong&gt;{name}&lt;/strong&gt;. Terminás &lt;strong&gt;{months}&lt;/strong&gt; antes y te ahorrás &lt;strong&gt;{interest}&lt;/strong&gt; de intereses ({hours} horas). | Esa plata va a &lt;strong&gt;{name}&lt;/strong&gt;. Terminás &lt;strong&gt;{months}&lt;/strong&gt; antes y pagás &lt;strong&gt;{interest}&lt;/strong&gt; menos de intereses ({hours} horas). | 16 → 16 |
| `wi_extra_none` | Esa plata va a &lt;strong&gt;{name}&lt;/strong&gt;. Te ahorrás &lt;strong&gt;{interest}&lt;/strong&gt; de intereses ({hours} horas). El mes en que terminás todo no cambia. | Esa plata va a &lt;strong&gt;{name}&lt;/strong&gt;. Pagás &lt;strong&gt;{interest}&lt;/strong&gt; menos de intereses ({hours} horas). El mes en que terminás todo no cambia. | 20 → 20 |
| **Total** | | | **136 → 146** |

### G0 · anual

Un nombre: «gastos del año». «Una vez al año», «gasto anual» y «gastos que vienen una vez al año» desaparecen; la explicación queda en la línea de abajo.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `st_year_t` | Gastos que vienen una vez al año | Gastos del año | 7 → 3 |
| `st_year_b` | Marchamo, Riteve, regalos de diciembre. Apartados mes a mes pesan menos. | Los que llegan una vez al año: marchamo, Riteve, regalos de diciembre. Apartados mes a mes pesan menos. | 11 → 18 |
| `eb_yearly` | Una vez al año | Gastos del año | 4 → 3 |
| `yearly_h` | Gastos que vienen una vez al año | Los que llegan una vez al año | 7 → 7 |
| `add_yearly` | Agregar un gasto anual | Agregar un gasto del año | 4 → 5 |
| `sh_yearly_h` | Gasto anual | Gasto del año | 2 → 3 |
| `yearly_empty` | Marchamo, Riteve, entrada a clases, regalos de diciembre. Anotalos y te decimos cuánto apartar al mes. | Marchamo, Riteve, entrada a clases, regalos de diciembre. Anotalos y te decimos cuánto guardar al mes. | 16 → 16 |
| **Total** | | | **51 → 55** |

### G0 · camino

«Camino» deja de usarse para el avance en Progreso; queda libre para nada (ver D3). «Ahorrar intereses» pasa a «pagar menos intereses» para no chocar con el ahorro.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `eb_way` | Cuánto del camino llevás | Cuánto llevás pagado | 4 → 3 |
| `prog_paid` | &lt;strong&gt;{paid}&lt;/strong&gt; pagados de &lt;strong&gt;{total}&lt;/strong&gt; · {pct}% del camino | &lt;strong&gt;{paid}&lt;/strong&gt; pagados de &lt;strong&gt;{total}&lt;/strong&gt; · {pct}% pagado | 7 → 6 |
| `extra_tip` | Tu plan sugiere {name}: es la que más acorta el camino. | Tu plan sugiere {name}: con esa terminás antes. | 11 → 8 |
| `achh_extra5` | Cinco pagos extra. Eso acorta el camino. | Cinco pagos extra. Así terminás antes. | 7 → 6 |
| **Total** | | | **29 → 23** |

### D1-A · «Cuota» para tarjeta y préstamo (`d1a-cuota`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz_type_h` | Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija. | Tarjeta o préstamo: cada una te cobra una cuota al mes. En la tarjeta, la cuota es el pago mínimo del estado de cuenta. | 15 → 24 |
| `wz_min_card_l` | Pago mínimo del mes | Cuota del mes | 4 → 3 |
| `wz_min_card_h` | Lo menos que el banco te pide pagar este mes. | En la tarjeta es el pago mínimo que dice el estado de cuenta. | 10 → 13 |
| `wz_min_loan_l` | Cuota del mes | Cuota del mes | 3 → 3 |
| `wz_min_loan_h` | Lo que pagás cada mes por este préstamo. | Lo que pagás cada mes por este préstamo. | 8 → 8 |
| `dv_min` | Pago mínimo | Cuota del mes | 2 → 3 |
| `f_min` | Pago mínimo al mes | Cuota del mes | 4 → 3 |
| `min_mo` | mín. {min} · {apr}% | cuota {min} · {apr}% | 3 → 3 |
| `wz5_row_mins` | Mínimos y cuotas | Las cuotas | 3 → 2 |
| `wz5_row_more` | Lo que pusiste además | Además de las cuotas | 4 → 4 |
| `wz5_min_more` | mínimo {min} + {more} | cuota {min} + {more} | 3 → 3 |
| `wz2_h` | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | ¿Cuánto más podés pagar al mes, además de esas cuotas ({mins})? | 10 → 11 |
| `wz2_fact` | Entre todas tus deudas, cada mes te toca pagar &lt;strong&gt;{mins}&lt;/strong&gt;. Eso ya va en tu plan. | Tus cuotas suman &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya está contado. | 16 → 10 |
| `wz2_fact_one` | Tu deuda te pide &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya va en tu plan. | Tu cuota es &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya está contado. | 13 → 10 |
| `plan_budget_min` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: justo los mínimos. Si algún mes podés pagar más, terminás antes. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: justo las cuotas, lo menos que te cobran. Si algún mes podés pagar más, terminás antes. | 15 → 20 |
| `plan_budget` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, &lt;strong&gt;{extra}&lt;/strong&gt; más que los mínimos. Esa diferencia va a una sola deuda a la vez. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: &lt;strong&gt;{extra}&lt;/strong&gt; más que las cuotas. Eso de más va a una sola deuda a la vez. | 19 → 20 |
| `plan_budget_short` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, pero los mínimos suman &lt;strong&gt;{mins}&lt;/strong&gt;. &lt;span class=warn&gt;Faltan {gap}&lt;/span&gt; para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, pero las cuotas suman &lt;strong&gt;{mins}&lt;/strong&gt;. &lt;span class=warn&gt;Faltan {gap}&lt;/span&gt; para cubrirlas. Tocá «Cambiar mi pago a deudas», o hablá con el banco antes de atrasarte. | 25 → 27 |
| `sh_budget_sub` | Entre todas tus deudas te toca pagar {mins}. ¿Cuánto más podés pagar cada mes, además? | Tus cuotas suman {mins} al mes. ¿Cuánto más podés pagar, además? | 15 → 11 |
| `sh_budget_freed` | Incluye el mínimo de {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | Incluye la cuota de {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | 18 → 18 |
| `sh_budget_freed_many` | Incluye {freed} de mínimos de deudas que ya están en cero. Si lo bajás, terminás más tarde. | Incluye {freed} de cuotas de deudas que ya están en cero. Si lo bajás, terminás más tarde. | 17 → 17 |
| `ct_debts2_b` | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben su cuota. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | 19 → 19 |
| `wz3_gap_pay` | Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2 y poner hasta &lt;strong&gt;{maxmore}&lt;/strong&gt; además de los mínimos. Cero de ahorro está bien por ahora. | Aun sin ahorro, lo que te llega no alcanza por {gap}. Podés volver al paso 2 y poner hasta &lt;strong&gt;{maxmore}&lt;/strong&gt; además de las cuotas. Cero de ahorro está bien por ahora. | 31 → 31 |
| `wz3_gap_tight` | Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | Aun pagando solo las cuotas y sin ahorro, lo que te llega no alcanza por {gap}. Revisá lo básico, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | 33 → 32 |
| `r_short_b` | Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico. Si ni así alcanza, hablá con el banco antes de atrasarte. | Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de las cuotas), o revisar lo básico. Si ni así alcanza, hablá con el banco antes de atrasarte. | 32 → 32 |
| `wi_short` | Primero hay que cubrir los mínimos: faltan &lt;strong&gt;{gap}&lt;/strong&gt;. | Primero hay que cubrir las cuotas: faltan &lt;strong&gt;{gap}&lt;/strong&gt;. | 8 → 8 |
| `wi_job_r` | Sin salario, tu ahorro cubre lo básico y los mínimos por &lt;strong&gt;{months}&lt;/strong&gt;. Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | Sin salario, tu ahorro de emergencia cubre lo básico y las cuotas por &lt;strong&gt;{months}&lt;/strong&gt;. Mientras tanto pagás solo las cuotas, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | 42 → 44 |
| `plan_snow` | Primero {name}, la más pequeña. Queda en cero en unos &lt;strong&gt;{months} meses&lt;/strong&gt; y libera &lt;strong&gt;{min}&lt;/strong&gt; al mes para &lt;strong&gt;{next}&lt;/strong&gt;. | Primero {name}, la más pequeña. Queda en cero en unos &lt;strong&gt;{months} meses&lt;/strong&gt; y su cuota de &lt;strong&gt;{min}&lt;/strong&gt; pasa a &lt;strong&gt;{next}&lt;/strong&gt;. | 19 → 20 |
| `demo_tight_b` | El pago apenas pasa los mínimos y el salario no alcanza. | El pago apenas pasa las cuotas y el salario no alcanza. | 11 → 11 |
| **Total** | | | **402 → 410** |

### D1-B · «Mínimo» para tarjeta y préstamo (`d1b-minimo`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz_type_h` | Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija. | Tarjeta o préstamo: cada una tiene un mínimo, lo menos que te cobran al mes. En un préstamo, el mínimo es la cuota. | 15 → 23 |
| `wz_min_card_l` | Pago mínimo del mes | Mínimo del mes | 4 → 3 |
| `wz_min_card_h` | Lo menos que el banco te pide pagar este mes. | Lo menos que el banco te cobra este mes. | 10 → 9 |
| `wz_min_loan_l` | Cuota del mes | Mínimo del mes | 3 → 3 |
| `wz_min_loan_h` | Lo que pagás cada mes por este préstamo. | La cuota: lo que pagás cada mes por este préstamo. | 8 → 10 |
| `dv_min` | Pago mínimo | Mínimo del mes | 2 → 3 |
| `f_min` | Pago mínimo al mes | Mínimo del mes | 4 → 3 |
| `min_mo` | mín. {min} · {apr}% | mínimo {min} · {apr}% | 3 → 3 |
| `wz5_row_mins` | Mínimos y cuotas | Los mínimos | 3 → 2 |
| `wz5_row_more` | Lo que pusiste además | Además de los mínimos | 4 → 4 |
| `wz2_h` | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | ¿Cuánto más podés pagar al mes, además de esos mínimos ({mins})? | 10 → 11 |
| `wz2_fact` | Entre todas tus deudas, cada mes te toca pagar &lt;strong&gt;{mins}&lt;/strong&gt;. Eso ya va en tu plan. | Tus mínimos suman &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya está contado. | 16 → 10 |
| `wz2_fact_one` | Tu deuda te pide &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya va en tu plan. | Tu mínimo es &lt;strong&gt;{mins}&lt;/strong&gt; al mes. Eso ya está contado. | 13 → 10 |
| `plan_budget_min` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: justo los mínimos. Si algún mes podés pagar más, terminás antes. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: justo los mínimos, lo menos que te cobran. Si algún mes podés pagar más, terminás antes. | 15 → 20 |
| `plan_budget` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, &lt;strong&gt;{extra}&lt;/strong&gt; más que los mínimos. Esa diferencia va a una sola deuda a la vez. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes: &lt;strong&gt;{extra}&lt;/strong&gt; más que los mínimos. Eso de más va a una sola deuda a la vez. | 19 → 20 |
| `plan_budget_short` | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, pero los mínimos suman &lt;strong&gt;{mins}&lt;/strong&gt;. &lt;span class=warn&gt;Faltan {gap}&lt;/span&gt; para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte. | Pagás &lt;strong&gt;{budget}&lt;/strong&gt; al mes, pero los mínimos suman &lt;strong&gt;{mins}&lt;/strong&gt;. &lt;span class=warn&gt;Faltan {gap}&lt;/span&gt; para cubrirlos. Tocá «Cambiar mi pago a deudas», o hablá con el banco antes de atrasarte. | 25 → 27 |
| `sh_budget_sub` | Entre todas tus deudas te toca pagar {mins}. ¿Cuánto más podés pagar cada mes, además? | Tus mínimos suman {mins} al mes. ¿Cuánto más podés pagar, además? | 15 → 11 |
| `wz3_gap_pay` | Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2 y poner hasta &lt;strong&gt;{maxmore}&lt;/strong&gt; además de los mínimos. Cero de ahorro está bien por ahora. | Aun sin ahorro, lo que te llega no alcanza por {gap}. Podés volver al paso 2 y poner hasta &lt;strong&gt;{maxmore}&lt;/strong&gt; además de los mínimos. Cero de ahorro está bien por ahora. | 31 → 31 |
| `wz3_gap_tight` | Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | Aun pagando solo los mínimos y sin ahorro, lo que te llega no alcanza por {gap}. Revisá lo básico, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones. | 33 → 32 |
| `wi_job_r` | Sin salario, tu ahorro cubre lo básico y los mínimos por &lt;strong&gt;{months}&lt;/strong&gt;. Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | Sin salario, tu ahorro de emergencia cubre lo básico y los mínimos por &lt;strong&gt;{months}&lt;/strong&gt;. Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | 42 → 44 |
| `plan_snow` | Primero {name}, la más pequeña. Queda en cero en unos &lt;strong&gt;{months} meses&lt;/strong&gt; y libera &lt;strong&gt;{min}&lt;/strong&gt; al mes para &lt;strong&gt;{next}&lt;/strong&gt;. | Primero {name}, la más pequeña. Queda en cero en unos &lt;strong&gt;{months} meses&lt;/strong&gt; y su mínimo de &lt;strong&gt;{min}&lt;/strong&gt; pasa a &lt;strong&gt;{next}&lt;/strong&gt;. | 19 → 20 |
| **Total** | | | **294 → 299** |

### D2-A · «Horas de trabajo» (`d2a-horas-trabajo`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `ob_reveal_eb` | Tu deuda en horas de tu vida | Tu deuda en horas de trabajo | 7 → 6 |
| `ob_reveal_body` | {debt} · a {hourly} la hora | {debt}, a {hourly} la hora de trabajo | 5 → 7 |
| `ct_today1_t` | Tu deuda, en horas | Tu deuda, en horas de trabajo | 4 → 6 |
| `ct_today1_b` | Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa. | Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | 18 → 18 |
| `eb_hours` | Tu deuda en horas de tu vida | Tu deuda en horas de trabajo | 7 → 6 |
| `hours_home_l` | Ya de vuelta en casa | Horas a casa | 5 → 3 |
| `prog_hours` | horas en casa | horas a casa | 3 → 3 |
| `prog_lead` | Cada pago que registrás trae horas de vuelta. | Cada pago que anotás trae horas de trabajo a casa. | 8 → 10 |
| `prog_sub` | Cada colón que baja tu saldo te devuelve tiempo. Los intereses y las pólizas no cuentan. | Cada colón que baja tu saldo trae horas a casa. Los intereses y las pólizas no cuentan. | 16 → 17 |
| `debts_hero` | En {count} deudas. Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu trabajo. | En {count} deudas. Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de trabajo. | 9 → 8 |
| `debts_hero_one` | Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu trabajo. | Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de trabajo. | 6 → 5 |
| `tip11` | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de vida. | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de trabajo. | 21 → 21 |
| `ach_h173` | Un mes de tu vida | Un mes de trabajo | 5 → 4 |
| `wz_rec_aval` | Te sugiero pagar primero la más cara. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más. | Te sugiero empezar por la más cara: pagás {amount} menos de intereses, unas {hours} horas de trabajo. Es una semana de trabajo (40 horas) o más. | 28 → 26 |
| **Total** | | | **142 → 140** |

### D2-B · «Horas de tu vida» (`d2b-horas-vida`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `ob_reveal_body` | {debt} · a {hourly} la hora | {debt}, a {hourly} la hora que trabajás | 5 → 7 |
| `ct_today1_t` | Tu deuda, en horas | Tu deuda, en horas de tu vida | 4 → 7 |
| `ct_today1_b` | Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa. | Lo que debés, dividido entre lo que ganás por hora de trabajo. Cada pago trae horas de vuelta a casa. | 18 → 20 |
| `hours_home_l` | Ya de vuelta en casa | Horas a casa | 5 → 3 |
| `prog_hours` | horas en casa | horas a casa | 3 → 3 |
| `prog_lead` | Cada pago que registrás trae horas de vuelta. | Cada pago que anotás trae horas de tu vida a casa. | 8 → 11 |
| `prog_sub` | Cada colón que baja tu saldo te devuelve tiempo. Los intereses y las pólizas no cuentan. | Cada colón que baja tu saldo trae horas a casa. Los intereses y las pólizas no cuentan. | 16 → 17 |
| `debts_hero` | En {count} deudas. Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu trabajo. | En {count} deudas. Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu vida. | 9 → 9 |
| `debts_hero_one` | Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu trabajo. | Son &lt;strong&gt;{hours} horas&lt;/strong&gt; de tu vida. | 6 → 6 |
| `tot_row` | {pct} de lo que debés · tasa {apr}% al año · {hours} h de trabajo | {pct} de lo que debés · tasa {apr}% al año · {hours} h de tu vida | 13 → 14 |
| `tot_row_guess` | {pct} de lo que debés · tasa {apr}% al año (el máximo legal) · {hours} h de trabajo | {pct} de lo que debés · tasa {apr}% al año (el máximo legal) · {hours} h de tu vida | 16 → 17 |
| `r_hours` | Tus deudas se llevan {debt} de tus {total} horas de trabajo del mes. | Tus deudas se llevan {debt} de las {total} horas que trabajás al mes. | 13 → 13 |
| `wz_rec_aval` | Te sugiero pagar primero la más cara. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más. | Te sugiero empezar por la más cara: pagás {amount} menos de intereses, unas {hours} horas de tu vida. Es una semana de trabajo (40 horas) o más. | 28 → 27 |
| **Total** | | | **144 → 154** |

### D3-A · «La más pequeña / la más cara primero», sin apodos (`d3a-sin-apodo`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz4_eb` | Paso 4 de 4 · Cómo pagar | Paso 4 de 4 · Cuál va primero | 6 → 7 |
| `wz_aval_sub` | pagás menos intereses | la que más intereses cobra; pagás menos en total | 3 → 9 |
| `plan_methods` | ¿Qué es cada camino? | ¿Cuál me conviene? | 4 → 3 |
| `sheet_mine` | Con tus deudas, este camino empieza por {name}. | Con tus deudas, esta opción empieza por {name}. | 8 → 8 |
| `sheet_rule` | Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara. Si ahorra menos, te sugiero pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir. | Mi regla: si empezar por la más cara te quita una semana de trabajo (40 horas) o más de intereses, te sugiero esa. Si es menos, te sugiero la más pequeña: ver una deuda en cero pronto ayuda a seguir. | 46 → 40 |
| `plan_order` | Orden de ataque | Cuál va primero | 3 → 3 |
| `ct_debts2_t` | A cuál le toca primero | Cuál va primero | 5 → 3 |
| `wz_rec_snow` | Si pagás primero la más cara, ahorrás {amount}: unas {hours} horas de trabajo. Es menos de una semana (40 horas). Por eso te sugiero pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir. | Empezar por la más cara te quita {amount} de intereses: unas {hours} horas, menos de una semana. Por eso te sugiero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir. | 40 → 35 |
| `wz_rec_snow_cheaper` | Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te sugiero pagar primero la más pequeña. | Con tus deudas, empezar por la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te sugiero esa. | 27 → 23 |
| `wz_rec_snow_tiny` | La diferencia en intereses es mínima ({amount}): menos de una hora de trabajo. Te sugiero pagar primero la más pequeña: ves una deuda en cero antes. | La diferencia en intereses es casi nada ({amount}): menos de una hora de trabajo. Te sugiero la más pequeña: ves una deuda en cero antes. | 26 → 25 |
| `wz_rec_equal` | Con tus deudas, los dos caminos dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera. | Con tus deudas da lo mismo: la más pequeña también es la más cara. Elegí cualquiera. | 19 → 16 |
| `demo_cards_b` | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho. | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: empezar por la más cara te quita muchos intereses. | 18 → 21 |
| `demo_split_b` | La primera deuda en caer cambia según el camino. Miralo en «Revisar mi plan». | La primera deuda en caer cambia según cuál va primero. Miralo en «Revisar mi plan». | 14 → 15 |
| `set_demo_hint` | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se recomienda cada camino. Lo que hayás cambiado en el ejemplo se reemplaza. | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se sugiere un orden u otro. Lo que hayás cambiado en el ejemplo se reemplaza. | 30 → 32 |
| `cmp_same` | Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia. | Con tus deudas, las dos opciones cuestan casi lo mismo: menos de una hora de trabajo de diferencia. | 18 → 18 |
| `cmp_first_same` | Con los dos caminos, la primera en quedar en cero es &lt;strong&gt;{name}&lt;/strong&gt;: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara. | Con las dos opciones, la primera en quedar en cero es &lt;strong&gt;{name}&lt;/strong&gt;: en {m1} si empezás por la más pequeña, en {m2} si empezás por la más cara. | 28 → 28 |
| `sheet_snow_ex` | Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. | Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. | 26 → 26 |
| `wz_rec_aval` | Te sugiero pagar primero la más cara. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más. | Te sugiero empezar por la más cara: pagás {amount} menos de intereses, unas {hours} horas de trabajo. Es una semana de trabajo (40 horas) o más. | 28 → 26 |
| `wz_snow_name` | Bola de nieve | *(se borra: ya no se usa)* | 3 → 0 |
| `wz_aval_name` | Avalancha | *(se borra: ya no se usa)* | 1 → 0 |
| **Total** | | | **353 → 338** |

### D3-B · Igual que A, y el apodo una sola vez dentro de «¿Cuál me conviene?» (`d3b-con-apodo`)

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz4_eb` | Paso 4 de 4 · Cómo pagar | Paso 4 de 4 · Cuál va primero | 6 → 7 |
| `wz_aval_sub` | pagás menos intereses | la que más intereses cobra; pagás menos en total | 3 → 9 |
| `plan_methods` | ¿Qué es cada camino? | ¿Cuál me conviene? | 4 → 3 |
| `sheet_mine` | Con tus deudas, este camino empieza por {name}. | Con tus deudas, esta opción empieza por {name}. | 8 → 8 |
| `sheet_rule` | Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara. Si ahorra menos, te sugiero pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir. | Mi regla: si empezar por la más cara te quita una semana de trabajo (40 horas) o más de intereses, te sugiero esa. Si es menos, te sugiero la más pequeña: ver una deuda en cero pronto ayuda a seguir. | 46 → 40 |
| `plan_order` | Orden de ataque | Cuál va primero | 3 → 3 |
| `ct_debts2_t` | A cuál le toca primero | Cuál va primero | 5 → 3 |
| `wz_rec_snow` | Si pagás primero la más cara, ahorrás {amount}: unas {hours} horas de trabajo. Es menos de una semana (40 horas). Por eso te sugiero pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir. | Empezar por la más cara te quita {amount} de intereses: unas {hours} horas, menos de una semana. Por eso te sugiero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir. | 40 → 35 |
| `wz_rec_snow_cheaper` | Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te sugiero pagar primero la más pequeña. | Con tus deudas, empezar por la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas). Te sugiero esa. | 27 → 23 |
| `wz_rec_snow_tiny` | La diferencia en intereses es mínima ({amount}): menos de una hora de trabajo. Te sugiero pagar primero la más pequeña: ves una deuda en cero antes. | La diferencia en intereses es casi nada ({amount}): menos de una hora de trabajo. Te sugiero la más pequeña: ves una deuda en cero antes. | 26 → 25 |
| `wz_rec_equal` | Con tus deudas, los dos caminos dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera. | Con tus deudas da lo mismo: la más pequeña también es la más cara. Elegí cualquiera. | 19 → 16 |
| `demo_cards_b` | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho. | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: empezar por la más cara te quita muchos intereses. | 18 → 21 |
| `demo_split_b` | La primera deuda en caer cambia según el camino. Miralo en «Revisar mi plan». | La primera deuda en caer cambia según cuál va primero. Miralo en «Revisar mi plan». | 14 → 15 |
| `set_demo_hint` | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se recomienda cada camino. Lo que hayás cambiado en el ejemplo se reemplaza. | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se sugiere un orden u otro. Lo que hayás cambiado en el ejemplo se reemplaza. | 30 → 32 |
| `cmp_same` | Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia. | Con tus deudas, las dos opciones cuestan casi lo mismo: menos de una hora de trabajo de diferencia. | 18 → 18 |
| `cmp_first_same` | Con los dos caminos, la primera en quedar en cero es &lt;strong&gt;{name}&lt;/strong&gt;: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara. | Con las dos opciones, la primera en quedar en cero es &lt;strong&gt;{name}&lt;/strong&gt;: en {m1} si empezás por la más pequeña, en {m2} si empezás por la más cara. | 28 → 28 |
| `sheet_snow_ex` | Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. | Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. | 26 → 26 |
| `wz_rec_aval` | Te sugiero pagar primero la más cara. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más. | Te sugiero empezar por la más cara: pagás {amount} menos de intereses, unas {hours} horas de trabajo. Es una semana de trabajo (40 horas) o más. | 28 → 26 |
| `wz_snow_name` | Bola de nieve | A este orden le dicen «bola de nieve». | 3 → 8 |
| `wz_aval_name` | Avalancha | A este orden le dicen «avalancha». | 1 → 6 |
| **Total** | | | **353 → 352** |

### Claves que tocan D1 y D3 a la vez (texto completo por combinación)

| Clave | Antes | Con D1-A (cuota) | Con D1-B (mínimo) | Palabras |
|---|---|---|---|---:|
| `wz4_b` | A todas les pagás el mínimo. Los otros {amount} de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | A todas les pagás su cuota. Los otros {amount} de tu pago a deudas van a una sola. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | A todas les pagás el mínimo. Los otros {amount} de tu pago a deudas van a una sola. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | 44 → 43 / 43 |
| `wz4_b_zero` | A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | A todas les pagás su cuota. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | 31 → 31 / 31 |
| `sheet_snow_b` | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar. | Todas reciben su cuota. Lo demás de tu pago a deudas va a la que tiene menos por pagar. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a la que tiene menos por pagar. | 24 → 19 / 19 |
| `sheet_aval_b` | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. | Todas reciben su cuota. Lo demás de tu pago a deudas va a la que cobra más intereses por cada colón. No siempre es la más grande. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a la que cobra más intereses por cada colón. No siempre es la más grande. | 34 → 27 / 27 |
| `ct_debts2_b` | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben su cuota. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | 19 → 19 / 19 |
