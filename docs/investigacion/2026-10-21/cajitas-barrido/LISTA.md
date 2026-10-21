# Barrido de cajitas · 21 oct · INCOMPLETO (se paró por límite de uso)

Fotos: base `/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/cajitas-barrido/fotos/`.
Nombre: `<versión>/<escenario>__<lugar>_<light|dark>.png` (a 440×956, ES, reloj 21 oct 2026 10:00; las hojas largas tienen `_2`, `_3` al bajar).
v7.66.1 = `v7661/` (origin/proto/v7661, 1f55d47). PRO = `v770/` (origin/proto/v770, d4dcacb, con el PRO prendido).
Las hojas se abrieron llamando a su función (shX()) con el estado puesto a mano. Las pestañas son capturas de página entera, sin la barra de pestañas, «Más abajo» ni el aviso.
Líneas: de `app/index.html` (contando la línea de WEBP). En el PRO, la línea va entre paréntesis.
Comprobado = lo vi en la captura. Inferido = salió del código o del análisis automático y no lo miré en foto.
Lo que falta: no miré una por una todas las fotos de noche (están todas sacadas); no miré a fondo Ajustes, el álbum, los stickers ni la bienvenida; el detector automático está en `fotos/*/analisis.json` (resumen en `digest7661.txt` y `digest770.txt`).

## v7.66.1 (también en el PRO)

| # | Dónde | Qué dice hoy | Propuesta de cajitas | Clave | Línea | Foto día / noche | |
|---|---|---|---|---|---|---|---|
| 1 | Tu plata › Ahorro › cajita «Siguiente paso» › hoja | «Te faltan ₡600,000 para el siguiente paso. Guardando ₡60,000 al mes, llegás en agosto 2027.» | Prototipo hecho (TAREA 2): Tenés hoy · ₡1,800,000 / Te faltan · ₡600,000 / Ahorro al mes · ₡60,000 / Llegás · Ago. 2027 | sav_goal, sav_goal_nomo, sav_goal_done | 2095–2098 (2244–2247) | base__h_sigpaso_light/dark; sinahorromes__, metacumplida__, apretado__ | Comprobado |
| 2 | Deudas › una deuda (hoja) › «Sus datos» | Filas en una caja: Saldo ₡620,000 / Tasa al año 36% / Pago mínimo ₡55,500 / Día que toca pagar 5 (préstamo: + Póliza; cuotas: Saldo, Cuota, Faltan, Día) | 2 × 2 como el gasto del año: Saldo · Tasa al año / Pago mínimo · Día que toca pagar; préstamo con póliza: 5 → 2 × 2 + «Póliza al mes» ancha (o 3 × 2 con «Pagos anotados», que hoy es una fila suelta debajo del historial) | dv_data, dv_balance, dv_apr, dv_min*, dv_due, dv_ins, dv_cuota, dv_left | 2578 (2729) | base__h_deuda_d1, base__h_deuda_d3, cuotas__h_deuda_cuota, deudapagada__h_deuda_cero | Comprobado (d1, d3); cuota Inferido |
| 3 | Deudas › Tu plan | «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos. Eso de más va a una sola deuda a la vez.» (repite las filas de arriba) y «Lo de más va a Tarjeta BAC. Terminás todo en unos 41 meses.» | Quitar los montos de la frase (ya están en las filas); cajitas Lo de más va a · Tarjeta BAC / Terminás · Feb. 2030 (en unos 41 meses), como el paso 5 | plan_budget, plan_budget_cuo, plan_more_to, plan_end_about | 1941, 1955–1956 (1966, 1980–1981) | base__deudas, cuotas__deudas | Comprobado |
| 4 | Progreso › frasco | «Faltan 115 h para Un mes de trabajo.» | Te faltan · 115 h / Próxima meta · Un mes de trabajo | jar_left, jar_left_one | 2133 (2283) | base__progreso | Comprobado |
| 5 | Progreso › «Cuánto del camino llevás» (hoja) | «₡492,000 pagados de ₡16,712,000 · 3% pagado» + filas «Semanas con pagos 5», «Pagos anotados 5» | 2 × 2: Pagaste · ₡492,000 / Debías al empezar · ₡16,712,000 / Semanas con pagos · 5 / Pagos anotados · 5 (el 3% queda con la barra). Ojo: spec 6m.2 c dice que esta hoja no entró en la v7.64 porque LENGUAJE 18 no la aprobó: decide Wilmer | prog_paid | 2141 (2291) | base__h_camino | Comprobado |
| 6 | Tu plata › Gastos del año › un gasto (hoja) | Arriba «Se paga en diciembre: faltan 2 meses.»; abajo «Si empezás hoy de cero: ₡70,000 al mes hasta diciembre.» (pegada a las cajitas, sin aire); pagado: «Pagado ✓ el 10 de octubre de 2026. Volvés a apartar desde enero.» | Arriba solo «Faltan 2 meses» o una cajita «Faltan · 2 meses»; «Si empezás hoy · ₡70,000 al mes» como cajita ancha bajo el 2 × 2; pagado: Pagado · 10 oct. 2026 / Volvés a apartar · Enero. Ojo: otro agente cambia yv_start (spec 6p.8) | yv_due, yv_due_now, yv_start, yv_paid_year, yv_paid_once | 3195–3198 (3348–3351) | base__h_anual_ver, anualpagado__h_anual_pagado, __h_anual_unavez, __h_anual_estemes | Comprobado |
| 7 | Hoy › tarjeta «Tus cuotas» (con una compra en su última cuota) | «Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.» | Última cuota · Zapatos / Desde Noviembre · +₡15,000 al mes | cuo_end_one, cuo_end_many | 1866 (1885) | cuotas__hoy | Comprobado |
| 8 | Deudas › «Tus cuotas» (hoja) | Arriba «Tus cuotas · ₡115,000 al mes»; cada fila «₡25,000 al mes · faltan 4 · toca pagar el 20» (3 datos en la línea chica) | Pareja Al mes · ₡115,000 / Compras · 4 arriba; en las filas, menos datos (la cuota y «faltan 4») | cuo_group, cuo_row | 1932–1934 (1957–1959) | cuotas__h_cuotas | Comprobado |
| 9 | Deudas › «Cambiar mi pago» (hoja) | «Tus pagos suman ₡435,500 al mes. ¿Cuánto más podés pagar?» … «En total: ₡520,000 al mes.» | Como el paso 2 de Armá tu plan (6n.9 f): cajita Tus pagos · ₡435,500 (al mes, ya está contado) y, debajo del campo, Al mes, en total · ₡520,000 | sh_budget_sub, sh_budget_sub_one*, sh_budget_total | 3136–3137 (3289–3290) | base__h_pago_mes | Comprobado |
| 10 | Tu plata › ¿Y si…? › pago extra que paga una deuda | «Tarjeta BAC queda pagada. Los otros ₡201,400 van a Préstamo Popular.» + «Anotalo en Hoy… ₡498,600 a Tarjeta BAC y ₡201,400 a Préstamo Popular.» | A Tarjeta BAC · ₡498,600 (queda pagada) / A Préstamo Popular · ₡201,400; la instrucción queda corta sin montos. 6n.11 e dejó wi_extra_how sin cambio: decide Wilmer | wi_c_paid1_next, wi_c_paidn_next, wi_c_all_fund, wi_extra_how | 3176–3182 (3329–3335) | v7661/base__h_ysi_extra_paga1_light/dark | Comprobado |
| 11 | Armá tu plan › paso 3 | Caja de color: «Te quedan ₡41,292 al mes para todo lo demás.» | Cajita Te quedan al mes · ₡41,292 | wz3_free | 2828 (2979) | wiz__paso3 | Comprobado |
| 12 | Armá tu plan › paso 5 | Caja «Tarjeta BAC queda en cero en febrero de 2027 / ₡140,000 pasan a Préstamo Popular» y «Y apartás ₡60,000 al mes para tu ahorro de emergencia.»; además las cajas de arriba (Al mes, Terminás, Empezás por) son `wz-card wz-stat`, no `.cajita` (rótulo más chico, blancas) | Queda en cero · Feb. 2027 / Pasan a Préstamo Popular · ₡140,000; Al ahorro · ₡60,000 al mes; pasar las de arriba a `.cajita` | wz5_first, wz5_one, wz5_moves, wz5_fund | 2933, 2943, 2947 (3084, 3094, 3098) | wiz__paso5 | Comprobado |
| 13 | Tu plata › Gastos del año (tarjeta) | «Apartá ₡28,708 al mes y ninguno te agarra desprevenido.» (1 dato; el mismo monto está en «Tu mes») | Cajita Apartá al mes · ₡28,708, o quitar la frase | yearly_sub | 2120 (2269) | base__tuplata | Comprobado (1 dato) |
| 14 | Deudas › «Cuánto va a cada deuda» | «Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».» | Quitar (el total ya está en «Al mes, en total») | plan_split_sum | 1947 (1972) | base__deudas | Comprobado (1 dato + mucho texto) |
| 15 | Listas con datos en la línea chica (filas aprobadas; para decidir, no urge) | «Lo que debés, deuda por deuda»: «57% de lo que debés · tasa 11.5% al año»; historial de una deuda: «Bajó ₡123,000 · intereses ₡17,000»; Ya pagué: «Intereses ₡0 · 21 de octubre de 2026»; «Por día»: tres filas (6o.1, aprobadas como filas); sugerencia del aguinaldo en filas (6o.2 c) | Dejar como filas o pasar el % y la tasa a la derecha | tot_row, dh_row, yp_sum, day_*, ing_sug_* | 2028, 2576, 2536, 2061, ~3243 | base__h_total, base__h_deuda_d1, base__h_yapague, base__h_pordia, aguinaldo__h_ingreso | Comprobado |

**Mucho texto, sin datos** (Comprobado en foto): Tu plata «No alcanza por» r_short_b (2068); ahorro en cero sav_hero_zero (2051); «Pagos de este mes» rem_hint (1915); Ya pagué pay_hint; ¿Y si…? «Sin ingreso» wi_job_t (3188); «Qué podés mover» mv_talk; Deudas «Eso de más va a una sola deuda a la vez» (dentro de plan_budget); Armá tu plan paso 1 (ayudas de tipo) y paso 3 (lead); Ajustes › Más set_demo_hint; hoja «Instalar» (pasos).

## Solo PRO (v7.70)

| # | Dónde | Qué dice hoy | Propuesta | Clave | Línea PRO | Foto | |
|---|---|---|---|---|---|---|---|
| P1 | Tu plata › Tu mes › «Por quincena» | Debajo de la pareja: «Pasá ₡19,354 de la otra quincena.» | Cajita ancha Pasá de la otra quincena · ₡19,354, o en el «sub» de «Primera» | pp_move | 2155 | v770/base__tuplata | Comprobado (1 dato) |
| P2 | Hoja «Por quincena» | Dos cajas con filas: Del 1 al 15 Entra ₡700,000 / Sale −₡719,354 / Queda −₡19,354; Del 16 al fin de mes Entra / Sale / Lo gastado (desde el 16) / Queda; y otra vez «Pasá ₡19,354…» | Pareja Del 1 al 15 queda · −₡19,354 / Del 16 al fin queda · ₡23,146, con las filas debajo; la frase como cajita | pp_q_* , pp_move | 2196 | v770/base__p_quincena | Comprobado |
| P3 | Tu mes › «Gastaste ₡37,500» bajo «Lo que te queda» | línea suelta | Decidido que se queda (6q.8 8 B): sin cambio | pp_spent_amt | 2231 | v770/base__tuplata | Comprobado |
| P4 | Hojas «Esta semana», un gasto, «Por semana», PRO, Anotar a mano | Sin texto corrido con datos (filas con «Comida · 20 de octubre» en la línea chica) | Nada | – | – | v770/base__p_* | Comprobado |

## Cajitas cuyo valor es solo un mes o mes y año

| Dónde | Valor hoy | Versión | Estado |
|---|---|---|---|
| Gasto del año › «Mes» (yvCajitas) | «diciembre», «enero», «octubre» | v7.66.1 y PRO (3198 / 3351) | Lo arregla otro agente en w7661 (330135e, spec 6p.7). **En proto/v770 sigue en minúscula: hay que llevarlo al PRO.** Comprobado |
| Armá tu plan › paso 5 › «Terminás» (wz-stat, no .cajita) | «feb. 2030» | v7.66.1 y PRO (2943 / 3094) | Mes y año en minúscula. Comprobado |
| Tu plata › cajita «Siguiente paso», línea chica | «faltan ₡600,000 · ago. 2027» (a 440 va en dos renglones y queda «ago. 2027» solo abajo) | ambas | Es frase (sav_miss_when): según 6p.7 sigue en minúscula; decide Wilmer si el renglón solo cuenta. Comprobado |
| Prototipo «Siguiente paso» › «Llegás» | «Ago. 2027» (EN «Aug 2027») | proto/v7662-cajitas | Con mayúscula, por la regla 6p.7. Comprobado |
| Propuestas de arriba (3, 6, 7, 12) | Feb. 2030, Enero, Noviembre, Feb. 2027 | – | Si se hacen, con mayúscula |
No encontré otras cajitas .cajita con un mes solo en el PRO (detector automático en las 156 capturas; Inferido para lo que no miré a ojo).

## TAREA 2 · prototipo «Siguiente paso» (rama proto/v7662-cajitas)

Commits: 429cd91 (cajitas, 4 claves nuevas ES/EN: sn_miss «Te faltan»/«Still to go», sn_when «Llegás»/«You get there», sn_next_goal «Siguiente meta»/«Next goal», sn_nomo_tip «El día de pago, apartá lo que puedas.»/«On payday, set aside what you can.»; reusa fl_now «Tenés hoy», f_fundm «Ahorro al mes», n_months, sav_months) y 89bfc51 (fitPairs, eyeLines y eyeWrap copiados de la v7.70, solo para esta hoja).
- Con ahorro al mes: 2 × 2 (Tenés hoy · Te faltan / Ahorro al mes · Llegás). Elegí 2 × 2 y no 2 + 1: «Tenés hoy + Te faltan = el monto grande» se lee como suma, la fila de abajo dice cómo y cuándo, y una cajita ancha con «Ago. 2027» queda vacía. A menos de 360 van en columna (como toda .cajitas).
- Sin ahorro al mes: Tenés hoy · Te faltan y la frase «El día de pago, apartá lo que puedas.».
- Meta cumplida: Tenés hoy · ₡2,500,000 (3.1 meses de lo básico) / Siguiente meta · 6 meses (antes: «Ya tenés 3 meses cubiertos. La siguiente meta son 6.»; «La siguiente meta son 6» sigue en decisiones pendientes de 6e5 D).
- Medido (sigpaso.py, 8 casos × 320/360/390/440 × día y noche, ES y EN, con Inter y con letra-angosta): nada fuera de la hoja ni cortado, página sin desborde, cajitas de una fila del mismo alto y números a la misma altura: 0 problemas con las dos letras. Antes de fitPairs fallaba EN a 360 (números desalineados): la prueba puede fallar.
- Fotos antes/después: `fotos/sigpaso/antes/`, `fotos/sigpaso/despues/`, `fotos/sigpaso/despues_angosta/` (`<caso>_<es|en>_<ancho>_<light|dark>.png`; casos conmes, sinmes, cumplida, semana, largo). Las de `despues/` son de la segunda corrida (con fitPairs).
- Sin correr: invariantes.py (paridad) y la suite. Van a fallar las pruebas que leen la frase larga en la hoja: pruebas/v751/r2-10.py, v765/t65-p27.py, v764/q17.py, v758test.py (Inferido por grep).

---
Nota del hilo de App (21 oct, 09:40Z): barrido parado por el límite de uso. Las 296 capturas del barrido (fotos/v7661 y fotos/v770, 35 MB) no se suben a git: se rehacen con `barrido.py` sobre origin/proto/v7661 (1f55d47) y origin/proto/v770 (d4dcacb), reloj fijo 21 oct 10:00. Prototipo de «Siguiente paso» en la rama proto/v7662-cajitas (429cd91, 89bfc51), sin revisión independiente, sin spec y sin correr invariantes ni la suite (cuatro pruebas leen la frase vieja: v751/r2-10, v765/t65-p27, v764/q17, v758test).
