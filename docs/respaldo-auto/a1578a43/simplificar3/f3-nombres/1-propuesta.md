# Un nombre por cosa · propuesta del frente f3-nombres

2026-09-30 · sobre v7.50 (`app/index.html`, diccionario `I18N.es`). No toqué el repo. Todo lo de aquí es propuesta: el spec va antes que el código y lo aprobás vos.

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f3-nombres/`
- `glosario.py`: todos los cambios de claves, con el «antes» leído del diccionario real y el conteo de palabras.
- `maquetas.py` y `capturas.py`: las maquetas (CSS de la app tal cual) y las 28 capturas (430×932 y 320×568, día y noche). Ninguna captura tiene desbordes ni errores de consola.
- Una carpeta por variante: `g0-base/`, `d1a-cuota/`, `d1b-minimo/`, `d2a-horas-trabajo/`, `d2b-horas-vida/`, `d3a-sin-apodo/`, `d3b-con-apodo/`. En cada una: `index.html`, `430-dia.png`, `430-noche.png`, `320-dia.png`, `320-noche.png`.

## 0. En corto

- Lo que trabó a la tester en «mínimos» y «plan» no fue una palabra difícil: fue **la misma cosa con varios nombres y el nombre antes que la explicación** (m2 verificado: el préstamo de ella se llama de 5 formas en 4 pantallas; «mínimo» se explica en 1 pantalla y aparece en 11; 14 de 24 términos salen antes de explicarse).
- Propongo un **glosario cerrado de 16 conceptos**: un nombre por cosa y la explicación en la primera pantalla donde sale, en una línea. Se juzga por lo que pediste: **intuitivo** = que la persona sepa qué es sin leer dos veces y sin tocar «¿Qué es?».
- Hay **una base sin alternativa real (G0)**: 8 choques que se arreglan de una sola forma sensata (los dos «día de pago», «anotar» vs «registrar», «plan» antes de existir, «lo básico», «ahorro de emergencia», «gastos del año», «camino», «ahorrar intereses»). 72 claves, 660 → 668 palabras.
- Hay **tres decisiones reales**, cada una con dos variantes parejas:
  - **D1** · lo que cada deuda te cobra al mes: **«cuota»** (A) o **«mínimo»** (B).
  - **D2** · la unidad de la app: **«horas de trabajo»** (A) o **«horas de tu vida»** (B).
  - **D3** · los dos órdenes: **«la más pequeña / la más cara primero» y nada más** (A) o **igual, más el apodo «bola de nieve / avalancha» una sola vez dentro de «¿Cuál me conviene?»** (B).
- Este frente **casi no baja palabras** (en total, entre −4 y +25 según la combinación). Baja nombres: de 5 a 1 para el pago de la deuda, de 4 a 2 para las horas, de 4 a 1 para el ahorro, de 5 a 2 para los órdenes, de 2 significados a 1 para «día de pago». Recortar texto es de otro frente.
- **Nada de esto mueve el diseño**: mismos tokens, mismos tamaños, mismas pantallas. Lo único que toca estructura es borrar dos claves sin uso (D3-A) o cambiar su texto (D3-B). Todo cambia el spec (6e7 C / 6e9 textos) y lo aprobás vos.

## 1. Qué arregla este frente y qué no

**Arregla** lo que se midió en m2 (y confirmó su verificación) y en m4 §4:

| Lo medido | Dónde lo vio la tester |
|---|---|
| Un préstamo se llama «Cuota del mes», «cuota», «mín.», «Pago mínimo» y «justo los mínimos» | Armá tu plan paso 1 y 5, Deudas, hoja de la deuda |
| Las horas tienen 4 nombres («de tu vida», «de tu trabajo», «a casa / de vuelta», «tiempo»), 3 a la vez en Hoy con el recorrido abierto | Bienvenida 5, Hoy, Progreso |
| El ahorro de emergencia tiene 4 nombres y en el primer recorrido nadie dice para qué sirve | Tu plata, Progreso, paso 3 |
| Los dos órdenes tienen 5 nombres («Cómo pagar», «camino», «Orden de ataque», «A cuál le toca primero», «bola de nieve / avalancha») | Paso 4, Deudas, hojas «¿Qué es?» |
| «Plan» sale 3 veces antes de que exista y tiene 4 significados | Portada, pregunta 2, respaldo |
| «Día de pago» es tu quincena y también el día que vence la deuda | Recorrido de Hoy 3, hoja de la deuda, paso 1 |
| «Anotar» (10 claves) y «registrar» (13) para lo mismo, una debajo de la otra en Progreso | Hoja «Ya pagué», Progreso |

**No arregla** (otros frentes): cuánto texto hay por pantalla, letra y gris, el recorrido, el ícono de Tu plata (la «medusa»), Ajustes. Solo lo nombro donde un nombre nuevo se cruza con eso.

## 2. El glosario cerrado

Regla de la casa: **un nombre por concepto; la primera vez que sale, una línea que dice qué es, en la misma pantalla; «¿Qué es?» solo para lo que pocos necesitan.** Nada de frases armadas por pedazos (regla 7): cada texto de abajo es una clave completa.

| # | Concepto | Nombre único | Primera vez que sale (persona nueva) y cómo se explica | Nombres que desaparecen | Dónde se decide |
|---|---|---|---|---|---|
| 1 | Lo que cada deuda te cobra al mes | **«cuota»** (D1-A) o **«mínimo»** (D1-B) | Deudas (caso de la tester) o paso 1 de Armá tu plan: la frase de «Tu plan» dice «justo las cuotas, lo menos que te cobran»; el campo del paso 1 lleva una línea de ayuda | «cuota del mes», «mín.», «Pago mínimo», «Mínimos y cuotas», «justo los mínimos» | D1 |
| 2 | Lo que vos ponés al mes a todas tus deudas | **«tu pago a deudas»** | Pregunta 2 de la bienvenida («¿Cuánto pagás al mes, en total, a tus deudas?», ya existe); después siempre el mismo nombre | «Total al mes», «Cuánto pago al mes», «tu pago del mes», «la plata del mes», «Cambiar mi pago» | G0 |
| 3 | Lo que ponés además de las cuotas | **«además de las cuotas / los mínimos»** | Paso 2: la pregunta lo dice con el monto entre paréntesis | «Lo que pusiste además», «lo de más» | D1 |
| 4 | Anotar un pago | verbo **«anotar»**; la hoja se llama **«Ya pagué»** (igual que el botón) | Botón de Hoy; la hoja repite el nombre del botón | «Registrar el pago», «Confirmar pago», «Pago registrado», «Pagos registrados» | G0 |
| 5 | Un pago fuera del plan | **«Me cayó plata extra»** (botón y hoja); dentro, «pago extra» | Botón de Hoy; la hoja repite el nombre | «Registrar un pago extra»; en ¿Y si…? la opción pasa a «Pongo un pago extra» para no chocar con la que sí anota | G0 |
| 6 | La deuda medida en horas | **«horas de trabajo»** (D2-A) o **«horas de tu vida»** (D2-B) | Bienvenida, «Ver mis horas»: debajo del número grande dice «₡300,000, a ₡2,601 la hora de trabajo» | «h de trabajo», «tiempo», el otro de los dos | D2 |
| 7 | Las horas que ya pagaste | **«horas a casa»** (rótulo) / «trae horas de vuelta a casa» (frase) | Misma pantalla de la bienvenida: «Cada pago que anotés trae horas de vuelta a casa.» | «Ya de vuelta en casa», «horas en casa», «horas de vuelta» | G0 + D2 |
| 8 | El ahorro para imprevistos | **«ahorro de emergencia»** | Hoy → próximos pasos y paso 3: «Es plata guardada para un imprevisto, para que no se vuelva deuda nueva.» | «Apartá para imprevistos», «colchón», «tus ahorros» | G0 |
| 9 | Elegir cuál deuda va primero | **«cuál va primero»**; las opciones **«la más pequeña primero»** y **«la más cara primero»** | Paso 4: cada opción lleva su línea («ves una deuda en cero antes» / «la que más intereses cobra; pagás menos en total») | «Cómo pagar», «Orden de ataque», «A cuál le toca primero», «camino»; «bola de nieve / avalancha» (D3-A) o solo como apodo dentro de la hoja (D3-B) | D3 |
| 10 | El plan | **«tu plan»** = lo que armás en Armá tu plan (pago a deudas + cuál va primero) | Hoy → «Armá tu plan» y su paso 0 («Anotamos tus deudas una por una y vemos la mejor forma de pagarlas», ya existe) | «Tu plan empieza con este número» (antes de existir), «el mismo plan» / «el plan guardado» (= tus datos) | G0 (la portada «Tu ritmo. Tu plan.» la decidís vos, ver §8) |
| 11 | El día que te pagan | **«cuando te pagan»** / «hasta que te paguen» / «Día en que te pagan» (mismas palabras, tres tiempos) | Ajustes y «Hasta que te paguen» | «día de pago» (para esto) | G0 |
| 12 | El día que vence una deuda | **«toca pagar el {day}»** / «Día que toca pagar» | Hoy, fila de la deuda | «Día de pago», «vence el», «día 15» | G0 |
| 13 | Lo básico | **«lo básico»**, con una sola lista: casa, comida, pasajes y recibos | Hoy → próximos pasos | «gastos básicos», las otras dos listas | G0 |
| 14 | Gastos del año | **«gastos del año»** | Hoy → próximos pasos: «Los que llegan una vez al año: marchamo, Riteve, regalos de diciembre.» | «Una vez al año», «gasto anual», «gastos que vienen una vez al año» | G0 |
| 15 | Cuánto llevás | **«cuánto llevás pagado»** / «{pct}% pagado» | Progreso | «camino» (queda libre; «casa» sigue siendo la meta: «Llegaste a casa», sticker EN CASA es arte) | G0 |
| 16 | Pagar menos intereses | **«pagás {x} menos de intereses»** | Paso 4 y ¿Y si…? | «te ahorra / te ahorrás intereses» (chocaba con el ahorro; m2-verif §4) | G0 + D3 |

Lo que queda con dos nombres a propósito, y por qué: «plata extra» (la plata) y «pago extra» (lo que hacés con ella); «Tu plan» (tarjeta de Deudas) y «Armá tu plan» (el asistente); «casa» para las horas que vuelven y para la meta final. Son la misma metáfora, no dos cosas.

## 3. G0 · la base (sin variantes)

Son los choques donde no encontré una segunda opción que valga la pena presentar. Igual se aprueban: van al spec. Tablas completas con el «antes» exacto del diccionario y palabras antes → después.

Maquetas: `g0-base/430-dia.png`, `g0-base/430-noche.png`, `g0-base/320-dia.png`, `g0-base/320-noche.png`.

### G0 · Los dos «día de pago»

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

### G0 · Anotar, no registrar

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

### G0 · «Plan» solo cuando existe

«Plan» solo nombra lo que armás en Armá tu plan (tu pago a deudas y cuál va primero). No se dice antes de que exista ni para «tus datos».

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `ob_h2hint` | Sumá lo que pagás de tarjetas y préstamos en un mes normal. Tu plan empieza con este número. | Sumá lo que pagás de tarjetas y préstamos en un mes normal. | 18 → 12 |
| `sy_pair_note` | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar el mismo plan. | Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar los mismos datos. | 20 → 20 |
| `sy_join_replace` | Los datos de este teléfono se cambian por los del plan guardado. ¿Seguir? | Los datos de este teléfono se cambian por los del respaldo. ¿Seguir? | 13 → 12 |
| `sy_off_hint` | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja. | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan las cuentas en pareja. | 36 → 36 |
| **Total** | | | **87 → 80** |

### G0 · Tu pago a deudas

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

### G0 · Lo básico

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

### G0 · Ahorro de emergencia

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

### G0 · Gastos del año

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

### G0 · Camino y «ahorrar intereses»

«Camino» deja de usarse para el avance en Progreso; queda libre para nada (ver D3). «Ahorrar intereses» pasa a «pagar menos intereses» para no chocar con el ahorro.

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `eb_way` | Cuánto del camino llevás | Cuánto llevás pagado | 4 → 3 |
| `prog_paid` | &lt;strong&gt;{paid}&lt;/strong&gt; pagados de &lt;strong&gt;{total}&lt;/strong&gt; · {pct}% del camino | &lt;strong&gt;{paid}&lt;/strong&gt; pagados de &lt;strong&gt;{total}&lt;/strong&gt; · {pct}% pagado | 7 → 6 |
| `extra_tip` | Tu plan sugiere {name}: es la que más acorta el camino. | Tu plan sugiere {name}: con esa terminás antes. | 11 → 8 |
| `achh_extra5` | Cinco pagos extra. Eso acorta el camino. | Cinco pagos extra. Así terminás antes. | 7 → 6 |
| **Total** | | | **29 → 23** |


**Palabras de G0:** 660 → 668 palabras en 72 claves. Mueve el diseño: no. En la fila de Deudas, «toca pagar el 15» es 3 palabras más que «día 15»; a 320 px cabe en una línea (captura `g0-base/320-dia.png`, sección Hoy; y `d1a-cuota/320-dia.png`, sección Deudas).

## 4. D1 · lo que cada deuda te cobra al mes

**La decisión:** una palabra para tarjeta y préstamo. Hoy la tarjeta tiene «pago mínimo» y el préstamo «cuota», y después la app junta todo bajo «mínimos». La tester (préstamo informal) y 3 personas simuladas dijeron lo mismo: «yo no pago mínimos, yo pago la cuota».

Descarté una tercera («lo menos que te cobran» como nombre): sirve como explicación, no como rótulo de un campo ni de una fila; la uso como la línea que explica al nombre elegido, en las dos variantes.

### D1-A · «Cuota»

- **Nombre:** Cuota.
- **Qué cambia en una línea:** todo pago fijo de una deuda se llama «cuota»; la tarjeta también, y una línea dice una vez que «en la tarjeta, la cuota es el pago mínimo del estado de cuenta».
- **Cómo se entiende sola en Costa Rica:** es la palabra que usan los bancos para préstamos (BN y BCR: «cuota mensual» en sus calculadoras; BAC Tasa Cero: «cuota mensual», «cuotas fijas»; Minicuotas: «cuotas»; Credix y EPA: «12 cuotas sin interés») y la prensa para el día a día («la cuota del carro», «la cuota de la casa», El Financiero). **Seguridad alta para préstamos, tasa cero y minicuotas**, que es justo el mundo de la hija de la tester. **Media para tarjetas**: el banco dice «pago mínimo» en el estado de cuenta, por eso la línea de ayuda lo nombra una vez.
- **Riesgo:** quien paga el mínimo de una tarjeta y lee «cuota» puede pensar que es una compra a cuotas. La línea de ayuda del paso 1 lo aclara.
- **Palabras:** 402 → 410 palabras en 28 claves. Mueve el diseño: no.
- **Maquetas:** `d1a-cuota/430-dia.png`, `d1a-cuota/430-noche.png`, `d1a-cuota/320-dia.png`, `d1a-cuota/320-noche.png`.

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

### D1-B · «Mínimo»

- **Nombre:** Mínimo.
- **Qué cambia en una línea:** todo pago fijo de una deuda se llama «mínimo del mes», el préstamo también, y una línea dice una vez que «en un préstamo, el mínimo es la cuota».
- **Cómo se entiende sola en Costa Rica:** para tarjetas es la palabra oficial (BAC: «pago mínimo» y «pago de contado»; El Financiero: «Pagar solo el mínimo de la tarjeta de crédito dificulta la disminución de la deuda»; crédito.cr). **Seguridad alta para tarjetas.** **Baja para préstamos**: nadie le dice «mínimo» a la cuota del carro, y así lo dijeron la tester y P2, P11 y P2r en m4 §5.
- **Riesgo:** «mínimo» suena a «lo mínimo que puedo hacer»; y la palabra «mínima» ya se usaba para otra cosa («la diferencia es mínima», que en D3 paso a «casi nada»).
- **Palabras:** 294 → 299 palabras en 21 claves. Mueve el diseño: no.
- **Maquetas:** `d1b-minimo/430-dia.png`, `d1b-minimo/430-noche.png`, `d1b-minimo/320-dia.png`, `d1b-minimo/320-noche.png`.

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

En D1-B las claves `ct_debts2_b`, `wz3_gap_pay`, `wz3_gap_tight`, `r_short_b`, `wi_short`, `wi_job_r`, `sh_budget_freed*` y `demo_tight_b` mantienen «mínimo» como hoy; solo cambian lo que ya cambia G0 («lo que te llega», «lo básico», «pago a deudas»).

## 5. D2 · las horas

**La decisión:** la unidad de la app. Hoy: «horas de tu vida» (bienvenida y Hoy), «horas de tu trabajo» (recorrido y Deudas), «h de trabajo» (filas), «tiempo» (Progreso). En las dos variantes, las horas que vuelven se llaman **«horas a casa»** (rótulo único; hoy son «Ya de vuelta en casa», «horas en casa», «Horas a casa»), y la primera pantalla explica la unidad debajo del número grande.

### D2-A · «Horas de trabajo»

- **Qué cambia en una línea:** la deuda se cuenta en «horas de trabajo» en todas partes; «de tu vida» desaparece (queda solo en la frase de la bienvenida sobre tu valor, que no nombra la unidad).
- **Cómo se entiende sola en Costa Rica:** Teletica (marzo 2026) hizo exacto este ejercicio con salario de ₡800,000: «¿Cuántos minutos de trabajo cuesta lo que compramos todos los días?», y habla de «minutos de trabajo», «horas de trabajo», «día de trabajo». La gente entrevistada contesta «tuve que trabajar tres días». **Seguridad alta**: es concreto y se explica solo.
- **Riesgo:** pierde carga emocional; «horas de tu vida» es parte de la voz de Homecoming.
- **Palabras:** 142 → 140 palabras en 14 claves. Mueve el diseño: no.
- **Maquetas:** `d2a-horas-trabajo/430-dia.png`, `d2a-horas-trabajo/430-noche.png`, `d2a-horas-trabajo/320-dia.png`, `d2a-horas-trabajo/320-noche.png`.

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

### D2-B · «Horas de tu vida»

- **Qué cambia en una línea:** la deuda se cuenta en «horas de tu vida» en todas partes, incluidas las filas de Deudas («h de tu vida»); «de trabajo» queda solo donde son literalmente las horas que trabajás en el mes (recibo de «Hasta que te paguen», «una semana de trabajo (40 horas)»).
- **Cómo se entiende sola en Costa Rica:** el mismo artículo de Teletica usa «tiempo de vida invertido en trabajo» como idea general, pero cuenta en «horas de trabajo». No encontré prensa ni bancos ticos que digan «horas de vida» para una deuda. **Seguridad media**: sola, «115 horas de tu vida» se puede leer como tiempo de vida que perdés, no como horas trabajadas; por eso la línea de abajo dice «a ₡2,601 la hora que trabajás».
- **Riesgo:** necesita siempre esa línea al lado; en Deudas la fila «h de tu vida» queda sin ella.
- **Palabras:** 144 → 154 palabras en 13 claves. Mueve el diseño: no.
- **Maquetas:** `d2b-horas-vida/430-dia.png`, `d2b-horas-vida/430-noche.png`, `d2b-horas-vida/320-dia.png`, `d2b-horas-vida/320-noche.png`.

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

## 6. D3 · cuál deuda va primero

**La decisión:** qué hacer con «bola de nieve» y «avalancha». Es la pantalla que vos querés eliminar como problema. Las dos variantes comparten todo lo demás: el concepto se llama **«cuál va primero»** (paso 4, tarjeta de Deudas, recorrido), las opciones **«la más pequeña primero»** y **«la más cara primero»**, cada una con su línea, «camino» desaparece, la hoja se llama **«¿Cuál me conviene?»**, y «te ahorra intereses» pasa a «pagás menos de intereses» / «te quita intereses».

Con una sola deuda la app no debería mostrar esta elección (m2-verif §4): eso es comportamiento, no nombre; va al spec aparte.

### D3-A · Sin apodos

- **Qué cambia en una línea:** «bola de nieve» y «avalancha» no aparecen en ningún lado; se borran `wz_snow_name` y `wz_aval_name` (ES y EN).
- **Cómo se entiende sola en Costa Rica:** «la más pequeña primero» se explica sola (**seguridad alta**). «La más cara primero» necesita su línea, porque «cara» aquí quiere decir «la de tasa más alta» (**media**; la línea «la que más intereses cobra; pagás menos en total» va pegada en el paso 4 y en Deudas). Y ojo con «bola de nieve» en Costa Rica: en crhoy, La República y El Financiero «bola de nieve» es **una deuda que crece sin control** (deuda del Gobierno, Fanal, pluses estatales). Es el sentido contrario al del método. Solo encontré un artículo tico que usa los dos nombres como métodos (El Financiero, 2021, gerente de Scotiabank).
- **Riesgo:** quien ya conoce el método (la hija de la tester «hizo una bola de nieve») no lo reconoce por el nombre. Lo reconoce por la descripción.
- **Palabras:** 353 → 338 palabras en 20 claves. Mueve el diseño: no (la hoja pierde un rótulo en mayúsculas).
- **Maquetas:** `d3a-sin-apodo/430-dia.png`, `d3a-sin-apodo/430-noche.png`, `d3a-sin-apodo/320-dia.png`, `d3a-sin-apodo/320-noche.png`.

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

### D3-B · El apodo una sola vez

- **Qué cambia en una línea:** igual que A, pero dentro de la hoja «¿Cuál me conviene?» cada orden termina con una línea: «A este orden le dicen «bola de nieve».» / «A este orden le dicen «avalancha».». Nunca en botones, títulos ni Deudas.
- **Cómo se entiende sola en Costa Rica:** no hace falta que se entienda sola: la línea está debajo de la explicación, para quien viene de YouTube, Credit Karma o de un asesor y busca el nombre que conoce. **Seguridad alta de que no estorba** (una línea gris al final) y **media de que ayude**: solo sirve a quien ya trae el nombre.
- **Riesgo:** una persona nueva lee «bola de nieve» con el sentido de la prensa tica (la deuda que crece) justo en la opción que le sugerimos.
- **Palabras:** 353 → 352 palabras en 20 claves. Mueve el diseño: no.
- **Maquetas:** `d3b-con-apodo/430-dia.png`, `d3b-con-apodo/430-noche.png`, `d3b-con-apodo/320-dia.png`, `d3b-con-apodo/320-noche.png`.

Las claves son las mismas de D3-A salvo estas dos:

| Clave | Antes | Después | Palabras |
|---|---|---|---:|
| `wz_snow_name` | Bola de nieve | A este orden le dicen «bola de nieve». | 3 → 8 |
| `wz_aval_name` | Avalancha | A este orden le dicen «avalancha». | 1 → 6 |
| **Total** | | | **4 → 14** |

## 7. Claves que tocan dos decisiones a la vez

D1 y D3 se cruzan en 5 claves (dicen «mínimo» y «camino» en la misma frase). Para no armar frases por pedazos, aquí va el texto completo de cada combinación. D2 y D3 se cruzan en `wz_rec_aval`: con D2-B dice «horas de tu vida» donde la tabla de D3 dice «horas de trabajo».

| Clave | Antes | Con D1-A (cuota) | Con D1-B (mínimo) | Palabras |
|---|---|---|---|---:|
| `wz4_b` | A todas les pagás el mínimo. Los otros {amount} de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | A todas les pagás su cuota. Los otros {amount} de tu pago a deudas van a una sola. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | A todas les pagás el mínimo. Los otros {amount} de tu pago a deudas van a una sola. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | 44 → 43 / 43 |
| `wz4_b_zero` | A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero. | A todas les pagás su cuota. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Las dos opciones funcionan así; lo que cambia es cuál va primero. | 31 → 31 / 31 |
| `sheet_snow_b` | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar. | Todas reciben su cuota. Lo demás de tu pago a deudas va a la que tiene menos por pagar. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a la que tiene menos por pagar. | 24 → 19 / 19 |
| `sheet_aval_b` | Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. | Todas reciben su cuota. Lo demás de tu pago a deudas va a la que cobra más intereses por cada colón. No siempre es la más grande. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a la que cobra más intereses por cada colón. No siempre es la más grande. | 34 → 27 / 27 |
| `ct_debts2_b` | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben su cuota. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | 19 → 19 / 19 |

## 8. Lo que necesita spec y tu aprobación

Todo. En orden de lo que más pesa:

1. **D1, D2 y D3**: tres decisiones tuyas. Podés combinarlas como querás (A/B por separado).
2. **G0 completa**: 72 claves. Sin decisión de nombre, pero cambia textos visibles y va al spec (nota de textos, como 6e7 C).
3. **La portada «Tu ritmo. Tu plan.»** (`ob_h1`): dice «plan» antes de que exista. Es marca; no la toco sin que lo digás. Si querés quitarla de la lista de choques, una opción que no inventa nada nuevo es «Tu ritmo. Tu casa.»; otra es dejarla y aceptar que «plan» suene una vez como promesa.
4. **Paridad ES/EN (regla 7)**: cada clave cambiada pide su inglés. No lo escribí (el frente es solo español); la prueba `invariantes.py` lo va a exigir. En D3-A se borran 2 claves en los dos idiomas.
5. **Los logros que cambian de nombre** (`ach_fund0`–`ach_fund3`, `ach_h173`): son texto de código, no arte. Los stickers de Astra dicen «PRIMER AHORRO», «1 MES», «EN CASA»: calzan con los nombres nuevos, no hay que tocar arte (regla 8).
6. **Comportamiento, no nombre, que salió al paso** y va aparte al spec: con una sola deuda, no mostrar «cuál va primero» en Deudas; la pregunta 2 de la bienvenida pide el total y el paso 2 pide lo de más (m2).

## 9. Minicuotas y tasa cero (lo que preguntó la tester)

No es de nombres, es de producto, pero el glosario lo deja listo:
- Con **D1-A («cuota»)** una compra a tasa cero o minicuotas es simplemente una deuda con «cuota del mes» y tasa 0 %: el nombre calza con lo que dice BAC («cuota mensual», «cuotas fijas») y Credix («cuotas sin interés»). Faltaría en el paso 1 un tipo «Compra a cuotas» junto a Tarjeta y Préstamo, con saldo = cuotas que faltan × cuota. Eso es spec (tipo de deuda nuevo, sin pólizas, tasa fija en 0 y «No la sé» sin tope legal).
- Con **D1-B («mínimo»)** la persona que tiene 12 minicuotas lee «mínimo del mes» en cada una. Funciona, pero es la palabra que la hija de la tester no usa.
- La hija «hizo una bola de nieve»: con muchas deudas pequeñas sin intereses, «la más pequeña primero» y «la más cara primero» dan órdenes muy distintos; la regla de 40 horas ya lo resuelve. Con D3-B ella encuentra su palabra dentro de la hoja.

## 10. Lo que no toqué

- El ícono de Tu plata («medusa o campana») y el nombre de la pestaña «Tu plata»: es de otro frente. Solo anoto que el nombre de la pestaña no choca con nada del glosario.
- Ajustes y el respaldo: solo las 3 claves donde «plan» quería decir «tus datos».
- Los 56 consejos que rotan: cambié 2 (`tip07`, `tip11`) porque usan los nombres viejos; el resto no toca el glosario.
- `app/presupuesto.html`: fuera.

## 11. Fuentes (cómo se usan las palabras en Costa Rica) y qué tan confiables son

| Fuente | Qué dice | Confiabilidad |
|---|---|---|
| BAC Credomatic, «Tasa Cero» (página oficial CR) | «cuota mensual», «cuotas fijas», «cuotas iguales»; «la cuota mensual se cobra en el pago de contado de tu estado de cuenta» | Alta: banco más grande del país, texto leído directo |
| BAC Credomatic, «Minicuotas» (página oficial CR) | «cuotas», «cuota mensual»; plazos de 12 a 60 meses; se ven «en tu estado de cuenta» | Alta, leída directo |
| BAC, centro de ayuda «Conceptos del estado de cuenta» | «pago mínimo», «pago de contado»; el mínimo incluye las cuotas de Minicuotas y Tasa Cero | Media: solo por el resumen del buscador (la página está bloqueada desde aquí) |
| Credix, preguntas frecuentes; EPA «12 cuotas sin interés con Credix» | «cuotas sin interés», de 3 a 24 | Media: resumen del buscador; la página de Credix está bloqueada |
| BN y BCR, calculadoras de crédito | «cuota mensual» | Media: títulos y resúmenes, no leí la página |
| El Financiero, «¿Le conviene hacer un abono extraordinario…?» | «la cuota mensual acordada»; «abono extraordinario», «pago extra» (una vez); nunca «plata extra» | Alta, leída directo |
| El Financiero, «Conozca dos métodos para reducir el saldo de una deuda» (2021, Scotiabank) | Usa «bola de nieve» y «avalancha» como métodos | Alta, leída directo; es un solo artículo y de 2021 |
| crhoy, La República, El Financiero (Fanal) | «bola de nieve» = deuda o gasto que crece sin control | Media: títulos y resúmenes; el sentido es claro en los títulos |
| El Financiero, «EF Explica: Pagar solo el mínimo de la tarjeta…» | «el mínimo» es palabra corriente para tarjetas | Media: título y resumen |
| Teletica, «¿Cuántos minutos de trabajo cuesta lo que compramos?» (18-3-2026) | «minutos / horas / día de trabajo», «tiempo de vida invertido en trabajo»; salario de referencia ₡800,000 | Alta, leída directo |
| Banco Nacional, «Más salario» | «fondo de emergencia», 3 a 6 meses de gastos básicos | Baja: la página dio 503; solo el resumen del buscador |
| El Financiero y La Nación (ahorro) | «colchón» entre comillas, como metáfora | Media: resúmenes |
| Infobae CR (29-9-2026), encuesta sobre ahorro | 28 % ahorra para «crear un fondo de emergencia» | Baja: bloqueada; solo resumen |
| «toca pagar el 15», «cuando te pagan» | No tengo fuente escrita: es habla cotidiana que conozco. BAC dice «fecha máxima de pago» | Es mi juicio; probalo con 5 personas |

Lo que **no** encontré: prensa o bancos ticos que digan «horas de vida» para deudas; estudios de comprensión de estas palabras en Costa Rica (tampoco los tenía la fase 2).

## Cómo llegué aquí

- **Qué supuse.** Que la persona tipo es la tester y su hija: sin educación financiera, con préstamo informal o con muchas cuotas sin intereses. Que «intuitivo» se mide así: ¿entiende la palabra en la primera pantalla sin tocar nada? Que un «nombre» es una palabra distinta, no otra preposición (criterio de la verificación de m2, no del medidor).
- **Qué pesé más.** Los choques (una palabra para dos cosas) por encima de los sinónimos: «día de pago», «plan», «ahorrar», «camino» los resolví sin variantes porque un choque no tiene dos soluciones buenas. Las palabras que usan los bancos ticos y la prensa por encima de las de la literatura en inglés. La verificación de m2 por encima del medidor donde no coincidían.
- **Dónde tengo dudas.**
  - «Toca pagar el 15» no tiene fuente; es como se dice, pero conviene oírlo de 5 personas.
  - «La más cara» sigue necesitando una línea; una alternativa más larga («la que más intereses cobra primero») no cabe en un botón a 320 px. No la maqueté.
  - D2-B deja «h de tu vida» en las filas de Deudas sin la línea que lo explica; es el punto débil de esa variante y lo digo.
  - Los conteos de palabras son del diccionario, no de lo que se ve en pantalla: una clave puede salir 0 o 3 veces según los datos.
  - No escribí el inglés. Cada clave pide su par.
- **Sesgos posibles.** Yo mismo vengo de la línea que escribió estos textos: tiendo a proteger la voz («horas de tu vida», «a casa»). Por eso puse D2-A como la de más seguridad aunque D2-B me guste más. Busqué en la web con palabras que ya esperaba encontrar («cuota», «bola de nieve»); una búsqueda ciega podría dar otras. Las maquetas son mías: las hice con el CSS de la app pero no son la app; la prueba real es en tu iPhone.
