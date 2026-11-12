# M2 · Mapa de repeticiones del texto de Homecoming (v7.50, solo español)

Medido el 2026-09-30 sobre `app/index.html` (commit 9ae387f). Reloj fijo 2026-09-30. Sin tocar el repo.

## Qué medí y cómo

- Saqué el diccionario `I18N.es` (779 claves) sin la línea `const WEBP=`.
- Clasifiqué a mano cada clave que nombra o explica uno de los 17 conceptos pedidos: **588 filas, 439 claves distintas, 152 filas de explicación**. «Explicación» = dice qué es o cómo funciona. «Mención» = solo lo nombra (título, botón, campo o dentro de una frase).
- Abrí la app con Playwright a 390 px en **159 estados** (bienvenida, las 4 pestañas, el recorrido, Armá tu plan paso a paso, 30 hojas, 5 juegos de datos de ejemplo y el caso de la beta tester: una sola deuda de ₡300,000, pago ₡30,000, ₡450,000 al mes). Guardé el texto visible y 126 capturas.
- Para cada clave busqué su texto en cada pantalla. Si el texto cabe dentro del texto de otra clave más larga, no cuenta (así «Una semana de trabajo» no se cuenta en el paso 4, donde solo es parte de otra frase).
- Resultado por clave: 438 filas **vistas en pantalla**, 127 **en el código pero no alcanzadas** (sobre todo los 56 consejos que rotan: sale uno por día, y el del 30 de setiembre es el `tip49`) y 23 **sin uso** (claves viejas que el código ya no llama; no se cuentan).

Archivos al lado de este informe:
- `repeticiones.json`: la lista completa, una fila por (concepto, clave): concepto, clave, tipo, nombre que usa, elemento, texto exacto, pantallas, estados de Playwright, función del código, estado y nota.
- `resumen.json`: los números de cada concepto y los pares de explicaciones parecidas.
- `nombres_curados.json`: los nombres distintos de cada concepto, con las claves que los usan.
- `conceptos.py` (la clasificación a mano), `analisis.py` (el cruce), `pantallas.py` y `pantallas2.py` (Playwright), `capturas/`.

Una «pantalla» junta variantes: por ejemplo, Hoy con datos de ejemplo y Hoy recién salida de la bienvenida cuentan como «Pestaña Hoy».

## 1. La tabla: cuántas veces se explica y cuántos nombres recibe

«Pantallas donde se explica» = pantallas distintas donde Playwright vio al menos una explicación. «Más en código» = lugares donde también se explica pero la captura no llegó (consejo del día, avisos, variantes).

| Concepto | Claves que lo tocan | Claves que lo explican | Pantallas donde se explica (vistas) | Más en código | Nombres distintos |
|---|---:|---:|---:|---|---:|
| Horas de vida (la deuda en horas) | 68 | 12 | **6** | consejo del día | **10** (4 para la deuda + 6 para las que vuelven) |
| Pago mínimo / los mínimos | 36 | 11 | **7** | consejo del día | **5** |
| Cuota | 11 | 2 | 1 | — | **4** |
| El plan (Armá tu plan / Tu plan) | 50 | 7 | **7** | — | 2 nombres, **4 significados** |
| El pago al mes | 45 | 11 | **5** | — | **9** |
| Cómo funciona el plan (mínimo a todas, el resto a una) | 15 | 13 | **7** | consejo del día | — |
| Ahorro de emergencia / apartá para imprevistos | 70 | 13 | **5** | consejos, ¿Y si…?, aviso | **4** |
| Tarrito | 6 | 2 | 2 | — | 1 |
| Bola de nieve («la más pequeña primero») | 22 | 13 | **5** | — | **2** |
| Avalancha («la más cara primero») | 19 | 9 | **5** | — | **3** |
| Elegir camino (los dos métodos) | 27 | 7 | **4** | — | **5** |
| Lo básico / gastos básicos | 38 | 4 | **4** | — | **2** |
| Quincena / día en que te pagan | 27 | 5 | **5** | — | **5** (y choca con otro) |
| Gastos del año / aguinaldo | 41 | 20 | **4** | 9 consejos, hoja | **4** + aguinaldo 1 |
| Logros y stickers | 55 | 6 | **4** | hoja del sticker | **5** |
| «Ya pagué» | 36 | 9 | **5** | calendario, consejos | **4** + 2 verbos |
| «Me cayó plata extra» | 22 | 7 | **3** | historial, Deudas, consejo | **4** (y choca con otro) |

Aclaración sobre los logros: las 26 frases «cómo se gana» de cada sticker (`achh_*`) las conté como mención, porque explican ese logro y no qué es un logro.

## 2. Conceptos que se explican en 3 pantallas o más

Son **15 de 17**. Solo la cuota (1) y el tarrito (2) se explican en menos de 3.

| Concepto | Dónde se explica (vista con Playwright) |
|---|---|
| Pago mínimo (7) | Armá tu plan pasos 1, 2 y 4 · hoja «¿Qué es?» de bola de nieve · hoja «¿Qué es?» de avalancha · recorrido de Deudas 2 · hoja «Cambiar mi pago» |
| El plan (7) | Bienvenida 3 · Hoy (próximos pasos) · Deudas (aviso de arriba) · Armá tu plan pasos 0 y 5 · recorrido de Hoy 4 · recorrido de Deudas 1 |
| Cómo funciona el plan (7) | Armá tu plan pasos 2, 4 y 5 · las dos hojas «¿Qué es?» · Deudas · recorrido de Deudas 2 |
| Horas de vida (6) | Bienvenida 4 y 5 · recorrido de Hoy 1 · Hoy · Progreso · hoja Ya pagué |
| El pago al mes (5) | Bienvenida 3 · Armá tu plan paso 2 · Deudas · hoja «Cambiar mi pago» · recorrido de Deudas 1 |
| Ahorro de emergencia (5) | Hoy (próximos pasos) · Armá tu plan paso 3 · Tu plata · Progreso · hoja «Usé» |
| Bola de nieve (5) y avalancha (5) | Armá tu plan paso 4 · las dos hojas «¿Qué es?» · Deudas · Ajustes (ejemplos) |
| Día en que te pagan (5) | Bienvenida 4 · recorrido de Hoy 3 · Hoy · hoja Hasta que te paguen · Ajustes |
| «Ya pagué» (5) | recorrido de Hoy 2 · hoja Ya pagué · Tu plata · recorrido de Tu plata 2 · recorrido de Progreso 2 |
| Elegir camino (4) | Armá tu plan paso 4 · las dos hojas «¿Qué es?» · Deudas |
| Lo básico (4) | Hoy (próximos pasos) · hoja de gastos básicos · hoja Hasta que te paguen · Tu plata |
| Gastos del año (4) | Hoy · Tu plata · hoja Hasta que te paguen · hoja del gasto del año |
| Logros (4) | Progreso · recorrido de Progreso 1 y 2 · hoja de un sticker |
| Plata extra (3) | hoja «Me cayó plata extra» · hoja ¿Y si…? · Progreso |

**En el primer uso** (bienvenida, recorrido, las 4 pestañas, Armá tu plan y las hojas «¿Qué es?»), una persona puede encontrarse con **10 textos distintos** que explican el pago al mes, **10** que explican cómo funciona el plan, **9** para las horas, **9** para la bola de nieve y **8** para los mínimos y para la avalancha.

Las horas se explican 3 veces en el primer minuto: bienvenida 5 («Tu deuda en horas de tu vida»), recorrido de Hoy 1 («Es lo que debés, contado en horas de tu trabajo») y la tarjeta de Hoy que queda justo debajo del recorrido («Tu deuda en horas de tu vida», «₡300,000 · a ₡2,601 la hora»). Captura: `capturas/B-recorrido-hoy-1.png`.

## 3. Conceptos con 2 nombres o más

Son **14 de 17** (todos menos tarrito, aguinaldo y «cómo funciona», que no tiene nombre propio). Los nombres, con sus claves, están en `nombres_curados.json`.

**Horas: 10 nombres, repartidos en dos cosas distintas.**
- La deuda medida en horas: «horas de tu vida» (`eb_hours`), «horas de tu trabajo» (`ct_today1_b`, `debts_hero`), «h de trabajo» (`tot_row`), «horas de vida» (`tip11`).
- Las horas que vuelven al pagar: «horas de vuelta a casa» (`ob_reveal_worth`), «Ya de vuelta en casa» (`hours_home_l`), «horas en casa» (`prog_hours`), «Horas a casa» (`grp_hours`, `dh_hours`, `pay_toast`), «horas de vuelta» (`prog_lead`), «tiempo» (`prog_sub`).
- En una sola vista de Hoy salen tres de estos nombres a la vez: «horas de tu trabajo» (recorrido), «horas de tu vida» (tarjeta) y «Ya de vuelta en casa» (tarjeta).

**Pago mínimo: 5 nombres.** «pago mínimo» (`wz_type_h`, `dv_min`), «el mínimo / los mínimos» (`wz4_b`, `plan_budget_min`), «Mínimos y cuotas» (`wz5_row_mins`), «mín.» (`min_mo`). Además, 4 frases dan el monto sin decir la palabra: «cada mes te toca pagar {mins}» (`wz2_fact`), «Tu deuda te pide {mins}» (`wz2_fact_one`), «además de esos {mins}» (`wz2_h`).

**Cuota: 4 nombres, y uno es el de otra cosa.** En Armá tu plan un préstamo tiene «Cuota del mes» (`wz_min_loan_l`). En la hoja de ese mismo préstamo dice «Pago mínimo ₡165,000» (`dv_min`, visto en `A-tasa-hoja-historial-d2-prestamo`) y en el formulario «Pago mínimo al mes» (`f_min`).

**El plan: 2 nombres y 4 significados.**
1. El asistente: «Armá tu plan».
2. La tarjeta de Deudas: «Tu plan» (el pago al mes y cuándo terminás).
3. En la bienvenida, el pago al mes: «Tu plan empieza con este número.» (`ob_h2hint`), dicho antes de que exista un plan.
4. En el respaldo, todos tus datos: «El otro teléfono va a ver y cambiar el mismo plan.» (`sy_pair_note`), «los del plan guardado» (`sy_join_replace`).

**El pago al mes: 9 nombres.** «¿Cuánto pagás al mes, en total, a tus deudas?» (`ob_q2`), «Tu pago al mes» (`wz2_eb`), «tu pago del mes» (`wz4_b`), «Total al mes» (`wz5_row_total`), «al mes, a tus deudas» (`per_month`), «Pago a deudas» (`brk_debts`), «Cuánto pago al mes» / «Cambiar mi pago» (`sh_budget_h`, `change_budget`), «la plata del mes» (`wz3_gap`), y «lo de más» / «además de esos {mins}» (`wz2_h`, `wz5_row_more`).
- Ojo, no es solo el nombre: **la pregunta cambia de cantidad**. La bienvenida pide el total. El paso 2 de Armá tu plan y la hoja «Cambiar mi pago» piden solo lo de más.
- Con los números de la beta tester, lo que ella escribió como total aparece en Deudas como «Pagás ₡30,000 al mes: justo los mínimos.» (`plan_budget_min`, en `B-deudas.png`).

**Ahorro: 4 nombres.** «ahorro de emergencia» (`eb_fund`, `wz3_b`), «ahorro / tu ahorro / tus ahorros» (`brk_fund`, `sav_lead`), «apartá para imprevistos» (`mn_o_fund`, `wz3_h`), «colchón» (en los 5 logros de ahorro: `grp_cushion`, `ach_fund0`–`ach_fund3`).
- El **tarrito no es el ahorro**. Se llena con horas hacia el siguiente logro: «Se llena con las horas que traés de vuelta, hacia tu siguiente logro.» (`ct_prog1_b`). Pero se dibuja con monedas con ¢. Lo marco porque esta misma tarea lo agrupó con el ahorro.

**Bola de nieve: 2 nombres. Avalancha: 3 nombres.**
- «La más pequeña primero» y «Bola de nieve»; «La más cara primero», «Avalancha» y «la de tasa más alta» (`sheet_aval_b`).
- La hoja «¿Qué es?» de bola de nieve pone, uno debajo del otro, «BOLA DE NIEVE», «La más pequeña primero», «este camino» y la regla con «la más cara» (`capturas/A-hoja-que-es-bola-de-nieve.png`).
- En la hoja de bola de nieve, «la más pequeña» sale 3 veces y «la más cara» 2. En el paso 4 son 3 y 2, en 164 palabras.

**Elegir camino: 5 nombres.** «Cómo pagar» (`wz4_eb`), «¿Cuál deuda querés terminar primero?» (`wz4_h`), «los dos caminos» / «este camino» (`wz4_b`, `sheet_mine`), «Orden de ataque» (`plan_order`), «A cuál le toca primero» (`ct_debts2_t`).
- Además, «camino» significa otra cosa en Progreso: todo el trayecto hasta pagar. Aparece en «Cuánto del camino llevás» (`eb_way`), «% del camino» (`prog_paid`) y «la que más acorta el camino» (`extra_tip`).

**Lo básico: 2 nombres.** «gastos básicos» (15 claves) y «lo básico» (16 claves), usados casi mitad y mitad.

**Día en que te pagan: 5 nombres, y uno choca.**
- Los nombres: «Día en que te pagan» (`f_payday`), «Hasta que te paguen» (`eb_until`), «Cuando te pagan» (`mn_order_eb`), «día de pago» (`ct_today3_b`) y «quincena» (solo en `sal_hint`).
- **El choque:** «Día de pago» es también la fecha en que vence cada deuda (`dv_due`, `f_due`, `wz_err_due`). El recorrido de Hoy 3 dice «hasta el día de pago» (el tuyo). La hoja de la deuda dice «Día de pago 15» (el del banco).

**Gastos del año: 4 nombres.** «Gastos que vienen una vez al año» (`st_year_t`, `yearly_h`), «Una vez al año» (`eb_yearly`), «gasto anual» (`add_yearly`, `sh_yearly_h`) y «Gasto(s) del año» (`yv_eb`, `brk_yearly`). En la pestaña Tu plata salen a la vez el título «Una vez al año», «Gastos que vienen una vez al año» y el botón «Agregar un gasto anual».

**Logros: 5 nombres para piezas del mismo sistema.** «Logros», «sticker», «Tu álbum», «cajita» y «Sorpresa». A eso se suma el tarrito, que lleva hacia el siguiente logro.

**«Ya pagué»: 4 nombres y 2 verbos.**
- Los nombres: «Ya pagué» (botón), «Registrar el pago» (título de la hoja), «Confirmar pago» (botón de la hoja) y «Pago registrado» (aviso).
- Los verbos: para lo mismo, la app dice «anotar» en 28 claves y «registrar» en 14.

**«Me cayó plata extra»: 4 nombres, y uno choca.**
- Los nombres: «Me cayó plata extra» (botón de Hoy), «Registrar un pago extra» (título de la hoja), «pago extra» y «Plata extra» (logros).
- **El choque:** «Si me cae plata extra» (`wi_extra`) es la hoja ¿Y si…?, que solo calcula y no anota nada. La hoja ¿Y si…? muestra además el botón «Me cayó plata extra».

## 4. Palabra por palabra o con otras palabras

**Iguales o casi iguales, palabra por palabra** (la frase común más larga, entre «»):
- «Tu deuda en horas de tu vida»: idéntica en `ob_reveal_eb` (bienvenida 5) y `eb_hours` (Hoy). Son dos claves con el mismo texto.
- «evita que un imprevisto se vuelva deuda nueva» (8 palabras): `st_fund_b` (Hoy, próximos pasos), `wz3_b` (paso 3) y `tip07` (consejo). Tres veces.
- «Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la» (16 palabras): `sheet_snow_b` y `sheet_aval_b`, las dos hojas «¿Qué es?».
- «queda en cero, lo que le pagabas pasa…» (8 palabras): `wz4_b` (paso 4) y `sheet_snow_ex`. Con otras palabras vuelve en `ct_debts2_b` («Cuando termina, a la siguiente»), `wz5_first` («pasan a {next}») y `tip42`.
- «va a una sola deuda a la vez»: `wz2_b` (paso 2), `plan_budget` (Deudas) y `wz4_b` («van a una sola deuda»).
- «te sugiero pagar primero la más pequeña» (7 palabras): `wz_rec_snow`, `wz_rec_snow_tiny` y `sheet_rule`. Y «ves una deuda en cero» en 4 claves (`wz_snow_sub`, `wz_rec_snow`, `wz_rec_snow_tiny`, `sheet_snow_pro`).
- «trae horas de vuelta a casa»: `ob_reveal_worth` (bienvenida 5) y `ct_today1_b` (recorrido de Hoy 1, justo después). `prog_lead` en Progreso dice «trae horas de vuelta».
- «Cada logro trae un sticker.»: `ct_prog1_b` y `ct_prog2b_b`, los recorridos de Progreso 1 y 2, uno tras otro. `ach_lead`, en la misma pestaña, dice «Cada logro te pega un sticker».
- «El ✓ … solo cuando anotás el pago o lo que apartaste.» (9 palabras): `mn_o_hint` (Tu plata) y `ct_mn2_b` (recorrido de Tu plata 2), en la misma pestaña.
- «¿Cuánto más podés pagar cada mes, además…»: `wz2_h` (paso 2) y `sh_budget_sub` (hoja «Cambiar mi pago»).

**La misma idea con otras palabras:**
- **Qué entra en lo básico:** 3 listas distintas.
  - `st_ess_b`: «Alquiler, comida, recibos y transporte».
  - `mn_o_ess_s`: «Casa, comida, pasajes, recibos».
  - `ess_help`: 7 grupos, «comida de la casa…, casa (alquiler), pasajes y gasolina, recibos…, salud, estudio y cuido».
- **Ejemplos de gastos del año:**
  - `st_year_b`: «Marchamo, Riteve, regalos de diciembre».
  - `yearly_empty`: agrega «entrada a clases».
  - `tip39`: «el marchamo o los útiles».
- **Qué es avalancha:** 4 versiones.
  - `wz_aval_sub`: «pagás menos intereses».
  - `sheet_aval_b`: «la de tasa más alta: la que cobra más intereses por cada colón».
  - `plan_aval`: «la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés».
  - `demo_cards_b`: «la más cara primero ahorra mucho».
- **Qué es bola de nieve:** «la que tiene menos por pagar» sale solo en la hoja «¿Qué es?» (`sheet_snow_b`). En el paso 4 solo aparece el beneficio: «ves una deuda en cero antes».
- **Qué es el pago mínimo:**
  - `wz_min_card_h`: «Lo menos que el banco te pide pagar este mes».
  - `wz_type_h`: «el banco te pide un pago mínimo cada mes».
  - `wz2_fact`: «cada mes te toca pagar {mins}».
- **Las horas:**
  - Pregunta 3 de la bienvenida: «cuánto vale una hora de tu trabajo».
  - Revelación: «horas de tu vida».
  - Recorrido: «contado en horas de tu trabajo».
  - Consejo 11: «Así calcula esta app tus horas de vida».

## 5. Contra la sesión con la beta tester

| Lo que contó Wilmer | Lo que mide el texto de v7.50 | ¿De su caso o general? |
|---|---|---|
| No entendió «los mínimos» en las 3 preguntas | En la bienvenida (pantallas 0–5) la palabra «mínimo» **no aparece ni una vez**. La primera vez que ella la ve es en Deudas: «Pagás ₡30,000 al mes: justo los mínimos.» Ahí el total que ella escribió pasa a llamarse «los mínimos», sin explicación. La explicación («Lo menos que el banco te pide pagar») está solo en el paso 1 de Armá tu plan. | General: cualquiera que entre con un solo total ve esa frase. Puede que Wilmer recuerde en «las 3 preguntas» algo que pasó en Deudas; no hay grabación. |
| No entendió «el plan» | «Tu plan» sale en la portada («Tu ritmo. Tu plan.») y en la pregunta 2 («Tu plan empieza con este número.») antes de que exista un plan. Después «plan» toma otros 3 significados. | General. |
| No sabía qué monto poner | La pregunta 2 pide el total. Más adelante, el paso 2 y «Cambiar mi pago» piden solo lo de más, con casi la misma pregunta. | General para la pregunta 2. Lo del salario («Tu salario neto… cargas sociales») es más de su caso: vive de una renta. |
| «Mucho texto» y textos que compiten | La vista de Hoy con el recorrido 1 junta 3 nombres para las horas. Tu plata junta dos explicaciones iguales del ✓. Progreso junta dos recorridos seguidos con «Cada logro trae un sticker.» | General. |
| Elegir camino: abrumador, terminología confusa (lo que Wilmer quiere eliminar) | En paso 4 + hojas «¿Qué es?» se explica lo mismo en 9 textos (bola de nieve) y 8 (avalancha). Hay 5 nombres para «elegir», 2 o 3 para cada método, y «camino» con dos significados. La regla de 40 horas (`sheet_rule`) repite «la más pequeña» y «la más cara» dos veces cada una. | General. Es el caso más medible. |
| Progreso: tabla enorme | No es de este informe (es tamaño, no repetición). Dato de paso: Progreso tiene 472 palabras en el caso de ella, la pantalla más larga de las 4. | — |

## 6. Límites de esta medición

- «Explicación» o «mención» es mi juicio sobre cada clave. Lo dejé escrito fila por fila para que otro agente lo revise.
- Los 56 consejos rotan: uno por día. Los cuento como «en código» y no como pantallas. Una persona los ve de a uno, a lo largo de semanas.
- Hay textos que se ven iguales y no puedo separar en pantalla: «{debt} · a {hourly} la hora» (`ob_reveal_body`) y «a {hourly} la hora» (`hours_sub`); o «Lo básico», que es título, etiqueta y sticker. Para esos cuento lo que dice el código.
- Las claves de 1 a 7 letras («h», «mín.», «No.») las marqué como coincidencia débil y no suman lugares.
- Los 23 textos sin uso no cuentan, pero siguen en el diccionario. Entre ellos: `hero_hours`, `sav_hero`, `ns_plan_empty` y `paid_done`.

## Cómo llegué aquí

- **Qué supuse.**
  - Que un «lugar» es una pantalla distinta, y que Hoy con otros datos es la misma pantalla.
  - Que «explicar» es decir qué es o cómo funciona. Por eso el «cómo se gana» de cada sticker no cuenta como explicar qué es un logro.
  - Que los nombres se cuentan como los lee una persona: «el mínimo» y «los mínimos» son un nombre, «Pago mínimo» y «Mínimos y cuotas» son dos.
- **Qué pesé más.**
  - Lo que Playwright vio en pantalla por encima del diccionario, y el primer uso de alguien como la beta tester por encima de los estados raros.
  - Separé «nombres distintos» de «choques»: una palabra usada para dos cosas («día de pago», «plan», «camino», «plata extra»). Lo segundo me parece más grave que tener sinónimos, pero eso ya es opinión y no medida.
- **Dudas.**
  - El conteo de nombres depende de cómo agrupe. Otro criterio daría ±2 por concepto; los números de claves y pantallas no dependen de eso.
  - Lo de «los mínimos en las 3 preguntas» no calza con el texto de v7.50. O es memoria mezclada o ella vio Deudas. No lo puedo saber sin grabación.
  - Mi primera pasada contó de más: las frases con {huecos} se tragaban el texto vecino, y el «paso 5» de la primera captura era en realidad el paso 4. Lo corregí y lo revisé a mano en 10 claves, pero algún caso raro puede quedar.
- **Sesgos posibles.**
  - Busqué repeticiones, así que tiendo a verlas.
  - Clasifiqué yo solo. Un segundo clasificador probablemente pasaría algunas «explicaciones» a «menciones» (sobre todo en el ahorro y los gastos del año), lo que bajaría esos números.
  - Medí a 390 px y en claro. No medí qué ve una persona sin desplazarse.
