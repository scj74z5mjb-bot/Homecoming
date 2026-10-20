### Textos de 6n (del borrador del 19 oct, con lo que Wilmer decidió el 20 oct)

Las tablas que 6n nombra (T1, T2, T3 y T5). El anexo A (las 59 claves) y T1b (las 7 del paso 4) quedan en el borrador (`docs/investigacion/2026-10-19/v765/spec-v765-borrador.md` de la rama de Diseño) y ya están en el código.

#### T1 · Aprobados, entran tal cual (el español; el inglés, para ver)

| Clave | ES | EN (para ver) | Fuente |
|---|---|---|---|
| `pay_hint` | Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa. | What you pay above the interest lowers your debt and brings hours home. | W4 «c» (10 oct); 8f 10 B (17 oct): «queda como está». Dónde: [65-P1]. |
| `f_budget` | Lo de más, a tus deudas | Extra, toward your debts | O6 «c» (9 oct); el inglés sí está aprobado: 8f 11 B (17 oct). |
| `mn_o_fund` | Ahorro de emergencia | Emergency savings | L32 2c. LENGUAJE 32: «falta su inglés». |
| `mn_o_fund_to` (nueva) | Por apartar | To set aside | O4 «c». |
| `mp_to_pay`, `mn_paid_nm` (ya existen) | Por pagar · Pagadas {n} de {m} | To pay · Paid {n} of {m} | 8f 14 A (17 oct): «19 textos aprobados tal cual». |
| `sav_miss` (nueva) | faltan {amount} | {amount} to go | 8f 14 A. |
| `sav_miss_when` (nueva) | faltan {amount} · {month} | {amount} to go · {month} | 8f 13 A. |
| `jar_left` / `jar_left_one` (nuevas) | Faltan {n} h para {name}. · Falta 1 h para {name}. | {n} h to go for {name}. · 1 h to go for {name}. | 8f 14 A; L32 12b. |
| `ach_miss_amt` (nueva) | faltan {amount} | {amount} to go | 8f 14 A; L32 13b. |
| `ach_miss_pay_one` / `ach_miss_pay` | falta 1 pago · faltan {n} pagos | 1 payment to go · {n} payments to go | 8f 14 A. |
| `ach_miss_h_one` / `ach_miss_h` | falta 1 h · faltan {n} h | 1 h to go · {n} h to go | 8f 14 A. |
| `ach_miss_mo_one` / `ach_miss_mo` | falta 1 mes · faltan {n} meses | 1 month to go · {n} months to go | W13 «a» (10 oct; la tanda: «los meses de 13b»). |
| `mv_h` (nueva) | Qué podés mover | What you can move | 8f 14 A («Qué podés mover ›»; el «›» es de la fila). |
| `mv_fund` / `mv_budget` / `mv_ess` | Bajar el ahorro al mes · Bajar lo de más · Revisar lo básico | Lower monthly savings · Lower what you add on top · Review your essentials | 8f 14 A. |
| `mv_talk` (nueva) | Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | If it still falls short, talk to whoever lent you the money before you fall behind. | La segunda frase de `r_short_b` (6l T6); la tanda: «ya está en la app». |
| `sh_fund_add_sub` (nueva) | Cualquier monto cuenta. | Any amount counts. | W3 «a» (10 oct). |
| `yp_more` / `yp_more_cuo` (nuevas) | Cambiar intereses o fecha · Cambiar la fecha | Change interest or date · Change the date | Maqueta Q, yp-3; LENGUAJE 24; plan P33. |
| `yp_sum` / `yp_sum_ins` / `yp_sum_cuo` (nuevas) | Intereses {interes} · {date} · Intereses y pólizas {interes} · {date} · Fecha: {date} | Interest {interes} · {date} · Interest and insurance {interes} · {date} · Date: {date} | Maqueta Q; LENGUAJE 24. |
| `apr_note_sh` (nueva) | Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar». | I assumed {rate}% a year. If you know your rate, tap “Change”. | Maqueta (LENGUAJE 19), con «%» pegado (N58-5). Solo en la hoja de la deuda. |
| `wz2_counted` (nueva; solo si 65-P4 es A) | al mes, ya está contado | a month, already counted | Maqueta O (LENGUAJE 19); va con la cajita del paso 2. |
| `tip23` | Con 36% de interés al año, cada ₡100,000 de deuda generan cerca de ₡3,000 de intereses al mes. | (igual que hoy) | N58-5; T024 («los números siempre con comas»). |
| 13 claves de 6n.2 | solo «␠%» → «%» | sin cambio | N58-5 «b»; O10 A. |
| 59 claves del anexo A | ver anexo | ver anexo | LENGUAJE 19. Una depende de 65-P4 (`wz2_h`). |
| Rótulos de ¿Y si…? (T5) | ver T5 | ver T5 | Maqueta O; LENGUAJE 18 y 19. |

#### T2 · Los textos nuevos de 65-P3 (aprobados con la A, 20 oct) y el rótulo de 65-P2

| Clave | ES | EN | Por qué |
|---|---|---|---|
| `rem_hint` | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. | Hoja «Pagos de este mes» (`shMonth()`), debajo del botón de recordatorios. La maqueta reducida, con «el día de pago» (D3) en vez de «el día que te pagan». |
| `wi_extra_how` | Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}. | Log it on Today, in “Log an extra payment”, once per debt: {parts}. | La maqueta reducida, con el botón de hoy (D10). |
| `apr_note` | Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas. | I assumed {rate}% a year. If you know your rate, change it in Debts. | La maqueta reducida para Hoy, donde no hay botón «Cambiar». |
| `wi_more_int` | Más intereses | More interest | Rótulo para cuando la plata extra sube los intereses (8e.8). Se aprueba en [65-P2], no en 65-P3. |
| `wi_c_paid1_next` | {name} queda pagada. Los otros {rest} van a {next}. | {name} gets paid off. The other {rest} goes to {next}. | Dos frases de la maqueta en una clave (regla 7). |
| `wi_c_paidn_next` | Quedan pagadas {names}. Los otros {rest} van a {next}. | {names} get paid off. The other {rest} goes to {next}. | Ídem. |
| `wi_c_all_fund` | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | All your debts get paid off. The other {rest} is yours: put it in your savings. | Ídem. |

Cada frase de las tres combinaciones ya la vio Wilmer en la maqueta; lo nuevo es pegarlas en una clave. {name}, {names} y {next} van con `esc()` y en `<strong>`, como la maqueta.

#### T3 · Rótulos de ¿Y si…? (de la maqueta O; LENGUAJE 18 y 19)

`wi_left` Te quedan / You have left · `wi_lasts` Alcanzan para / Enough for · `wi_of_ess` de lo básico / of essentials · `wi_cover` Tu ahorro cubre / Your savings cover · `wi_cover_t` Tu ahorro lo cubre entero. El plan no se mueve. / Your savings cover it all. The plan does not move. · `wi_rest` Sale de tus pagos / Comes out of your payments · `wi_later` Terminás después / You finish later · `wi_same` El mes en que terminás todo no cambia. / The month you finish everything stays the same. · `wi_more` Más al mes / More a month · `wi_plan` Va al plan / Goes to the plan · `wi_yours` Para vos / For you · `wi_sooner` Terminás antes / You finish sooner · `wi_int` Menos intereses / Less interest · `wi_goes` Va a {name}. / It goes to {name}. · `wi_paid1` {name} queda pagada. / {name} gets paid off. · `wi_paidn` Quedan pagadas {names}. / {names} get paid off. · `wi_all` Quedan pagadas todas tus deudas. / All your debts get paid off. · `wi_job_sub` lo básico y tus pagos / essentials and your payments · `wi_job_t` Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. / You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options.

#### T5 · ¿Y si…?: qué lleva cada caso (65-P2 A, 20 oct)

Columna «Línea»: la frase de arriba. «Cajitas»: rótulo → número. «Abajo»: lo que va debajo de las cajitas. Lo que hoy sale como frase sola sigue igual (6n.11 e).

**Meses:** «1 mes» con 1 (`month_one`, ya existe) y «{n} meses» (`wi_months`) con 2 o más; nunca «1 meses». Hoy `wi_months` no tiene singular, y la frase de la v7.64 puede decir «1 meses». **Intereses en ₡0:** la cajita de intereses no sale cuando el número redondeado es ₡0 [sin fuente]; si no sale ninguna cajita, queda solo la línea «El mes en que terminás todo no cambia.».

| Caso (rama de `shWhatIf()`) | Línea | Cajitas | Abajo |
|

