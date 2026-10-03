# Plan B · D1 (e), D2, D3/14, D5, D6 (lo que falta), D7, D8, D9, D10, D11 y M

2026-10-03 · código leído: `.claude/worktrees/l-cambiar` (`proto/l-cambiar` @ 475c08b, v7.55). No toqué el repo.
Reproducciones con una copia en `scratchpad/plan-lista/trabajo-B/` (app servida en 127.0.0.1:52384, Chromium 1194, reloj fijo 2026-10-03 10:00 CR). Scripts: `trabajo-B/repro/d1.py`, `d1b.py`, `d2.py`, `d2b.py`, `d6.py`, `d8.py`, `d9.py`.
Las líneas son de `app/index.html` en 475c08b.

**Regla para todo el plan (Wilmer, 6l P):** «siempre me inclino a la menor cantidad de palabras». Cada texto nuevo va con su versión más corta. Ninguno entra al código sin su visto bueno (reglas 1 y 7).

## Resumen

| Ítem | Qué se hace | Texto nuevo | Matemática | Tamaño / riesgo | Necesita a Wilmer |
|---|---|---|---|---|---|
| D1 (e) | b cuando alcanza; preguntar solo cuando no | 1 clave (la pregunta) | sí: `monthPayments`, `planEndLabel`, mathcheck | grande / alto | sí: paso 5 con «Faltan de anotar» (6l Q, abierto) y texto |
| D2 | se va sola a los 6,5 s; esquiva la tarjeta del pago y los avisos | no | no | chico / bajo | aceptar el efecto medido: a 320 no sale en Hoy |
| D3/14 | palabras neutras, detrás de `SW_NEUTRO` | ~17 claves | no | medio / bajo | sí: elegir «tu día de pago» o «te llega la plata» |
| D5 | una frase y dos botones del mismo tamaño | 4 claves | no | medio / medio | textos |
| D6 | falta solo el aviso al guardar | 0 o 1 clave | no | chico / bajo | sí: con o sin aviso |
| D7 | (ii) + (b) + (c) | 2 o 3 claves (ES de (ii) ya aprobada) | no (depende de A8) | medio / medio | inglés y la línea de (c) |
| D8 | lo de más se queda y se avisa antes de guardar | 1 clave (ES ya aprobada) | regla del pago al mes | medio / medio | inglés |
| D9 | sin deudas con interés, las horas cuentan las cuotas | no | no | chico / bajo | no |
| D10 | la puerta dice lo que hace | 1 clave + 2 que la citan | no | chico / bajo | texto |
| D11 | nada en el código; el spec se corrige | no | no | chico / nulo | no |
| M | coma de miles al escribir | no | no (`num()` igual) | grande / alto (iPhone) | no (ya decidido); probar en iPhone |

**Orden recomendado (un commit por cambio, spec antes que código):** spec 6l S → D11 → D9 → D10 → D6 → D2 → D3 (con interruptor) → D7 (ii) → D7 (b) → D7 (c) (después de A8) → D8 → D5 (junto con A3 y A11, o antes de ellos) → D1 (cuando Wilmer decida el paso 5 con «Faltan de anotar») → M (después de A10) → caché, suite completa leída valor por valor, `revisor-entrega`, enlace de prueba.

---

## D1 · Pago anotado a «Todas mis deudas» antes de armar el plan (opción e)

**1. Qué está mal hoy.**
- `monthPayments()` (l. 1485) le resta al pago del mes lo ya pagado y le pasa el resto a `monthSplit(open, …)`. Si el resto no cubre los pagos de las deudas sin pagar, `monthSplit` (l. 1472) entra en `short` y devuelve los pagos completos (`amount: dueMin`). Así el pago a la de la bienvenida se cuenta dos veces.
- Reproducido (`d1.py`): bienvenida 300 000 / 30 000 / 600 000; «Ya pagué» 30 000 a «Todas mis deudas»; Armá tu plan con Tarjeta 200 000 (mínimo 15 000) y Préstamo 100 000 (cuota 12 000), lo de más 0.
  - El paso 5 dice: «Este mes pagás **₡57,000**, porque ya anotaste pagos distintos a tu plan: Todas mis deudas · pagado el 3 · ₡30,000 / Tarjeta ₡15,000 / Préstamo ₡12,000».
  - Dice «Terminás todo en 13 meses (octubre de 2027)».
  - Después de terminar, Hoy: «Tu próximo pago ₡15,000 · Tarjeta». `S.budget` = 27 000 y `monthPayments` = 30 000 + 15 000 + 12 000.
- Variantes medidas (`d1b.py`):
  - **Con lo de más 50 000** (pago 77 000): da 30 000 + 15 000 + 32 000 = **77 000**, sin doble conteo. El resto (47 000) cubre los pagos y el motor lo reparte. **El error solo pasa cuando lo que falta no cubre los pagos de las deudas sin pagar.**
  - **Pagando 10 000:** el paso 5 dice ₡37,000 (10 000 + 15 000 + 12 000) contra un plan de 27 000.
  - **Con «Faltan de anotar» que se queda** (anotadas 100 000 + 50 000): el paso 5 dice ₡57,000 con «Al mes, en total ₡27,000». Se guarda `S.budget` 40 333, porque sube a los mínimos con el pago de «Faltan de anotar». En Hoy la lista del mes suma 57 000. Es el «Abierto» de 6l Q: el paso 5 no muestra «Faltan de anotar».

**2. Qué decidió Wilmer.** 6l O: «D1 (12): «sería un b+c»: sí, la opción e (b cuando lo pagado alcanza para el mes; si no, preguntar como en c)». Lo que se le explicó (`mensaje-wilmer-k-d1.md` §4):
- b: «Lo pagado este mes cuenta como el pago del mes del plan nuevo. Este mes pagás ₡30,000, y Hoy dice «todo lo de este mes está pagado»».
- c: «Preguntar a cuál deuda fue el pago».
- El riesgo aceptado: «Si los 30 mil fueron todos a la tarjeta, la app dice «todo pagado» y el préstamo queda sin pagar».
- «La fecha de fin se tiene que correr un mes, y la prueba de la matemática se ajusta».

**3. El cambio.** Regla, con P = lo pagado este mes a la de la bienvenida (sin `p.extra`) y R = el pago del mes − todo lo pagado este mes:

| Caso | Qué pasa | Fuente |
|---|---|---|
| R ≤ 0 | **b, mes cubierto.** Las otras deudas no reciben nada este mes; Hoy: «Todo lo de este mes está pagado». | b |
| R ≥ suma de los pagos (`dueMin`) de las deudas sin pagar | **b, «pide solo lo que falta».** El motor reparte R, como hoy (el caso de los 77 000). | b |
| 0 < R < esa suma | **c.** Se pregunta a cuál deuda fue. Si hay una sola deuda posible, se asigna sola, sin preguntar. | c |

Esta lectura de «alcanza» es mía: b también cuando el resto cubre los pagos. Así se pregunta lo menos posible, como pide 6l P. **Por confirmar con Wilmer.**

Cómo se construye:
- **Qué pagos son «de la bienvenida»:** pagos de este mes, sin `p.to`, cuya deuda es `isOnbDebt`. También los de una deuda que ya no está, si `p.name` está en `onbNames()` (dropOnb le pone el nombre al quitarla) o si `p.debt === S.onbGone.id`.
  - Si la deuda ya no está, esos pagos solo pudieron hacerse antes del plan: la regla aplica siempre.
  - Si sigue como «Faltan de anotar», aplica solo mientras `needsPlan()` o dentro de Armá tu plan. Después del plan, un pago a «Faltan de anotar» es un pago normal.
- **Campo nuevo en el pago: `p.to`.**
  - `'plan'` = cuenta como pago del mes (b).
  - Id de una deuda = respuesta de c: cuenta como pago de este mes de esa deuda.
  - Lo escribe `wizFinish()` (l. 2145) en los pagos de la bienvenida de este mes. Fuera de Armá tu plan la regla se aplica al vuelo. El caso c sin respuesta sigue como hoy (pide los pagos completos): pide de más, nunca de menos.
- **`monthPayments(debts,budget,method)`:**
  - Los pagos con `p.to` = id cuentan en la fila de esa deuda (no en la de `p.debt` ni en una fila de deuda quitada).
  - Si hay pagos de la bienvenida (sin resolver o `'plan'`) y R ≤ 0, las deudas sin pagar quedan en 0 (sin la vuelta de `short`).
  - Devuelve además `ask: true` cuando cae en c sin respuesta.
- **Fechas:** `debtEndLabel` (l. 2074) y `planEndLabel` (l. 2077) corren un mes también para una deuda viva sin fila en el mes por estar cubierta. Hoy solo lo hacen con `monthRegular(d).length`.
  - Propuesta: `planEndLabel(ds,R,mp)` con `mp` de `monthPayments`. Corre si la fila está pagada o si no hay fila y la deuda está viva.
  - Lo mismo en `cuoEnd`/«Termina en» y en el .ics de compras a cuotas (`remindersICS`, l. 2276, `paidM`): ahí choca con A8.
- **La pregunta (c):** un paso corto entre el 4 (o el 3) y el 5, solo cuando hace falta. Un botón por deuda: sus nombres, más «Faltan de anotar» si se queda.
  - Recomiendo paso aparte y no dentro del 5: el total del 5 depende de la respuesta, y mostrar un número y cambiarlo confunde.
  - «‹ Atrás» desde el 5 vuelve a la pregunta. La respuesta vive en `wiz.toAns` hasta terminar.
- **Dependencia dura:** en el caso «Faltan de anotar se queda», el paso 5 calcula con `wiz.debts` y `wiz.budget`, y Hoy después con «Faltan de anotar» y el pago subido a los mínimos (40 333 en el ejemplo). La misma regla da resultados distintos en los dos lugares.
  - Para que cuadre, el paso 5 tiene que calcular y **mostrar** «Faltan de anotar» con su pago y usar el pago del mes que se va a guardar. Es el «Abierto» de 6l Q.
  - Opciones para Wilmer:
    - (a) **recomendada:** el paso 5 muestra la fila «Faltan de anotar» con su pago (su nombre ya existe, sin texto nuevo), y el total del 5 es el que se guarda;
    - (b) no mostrarla: D1 se construye solo para cuando «Todas mis deudas» se va al terminar, y con «Faltan de anotar» queda como hoy.
- **Casos borde:**
  - **Dólares:** igual, montos con céntimos (`cents`).
  - **Compras a cuotas cubiertas:** quedan en 0 este mes y su «Termina en» corre un mes (choca con A8). `cuoEnding()` (l. 1465) diría «última cuota este mes» de una compra cubierta: hay que contar `p.to`/cubierto ahí también.
  - **Una deuda:** no se pregunta; la respuesta es esa deuda.
  - **Sin salario:** no afecta.
  - **320 px y noche:** el paso de la pregunta con nombres de 40 caracteres en columna.
  - **Inglés:** la misma pregunta en EN.
  - **Respaldo:**
    - `okShared` (l. 2541) acepta campos desconocidos. Hay que validar `p.to === undefined || p.to === 'plan' || id(p.to)`.
    - `merge3` lo junta campo por campo.
    - Un teléfono con v7.55 ignora `p.to` y muestra el doble conteo hasta fin de mes.
  - **El historial de la deuda elegida en c** no muestra ese pago: queda en el historial de «Todas mis deudas». La fila del mes dice «pagado el 3» y al tocarla abre un historial sin ese pago. Propongo listarlo también ahí, de solo lectura; es una decisión chica.
  - **Datos de quien ya armó el plan con ese pago este mes:** sin `p.to`. Si la deuda ya se fue, se arreglan solos con la regla al vuelo. Si quedó «Faltan de anotar», siguen como hoy hasta fin de mes.

**4. Textos.**
- Reutiliza:
  - `wz5_month` «Este mes pagás {budget}:» / «This month you pay {budget}:»
  - `wz5_month_diff` «Este mes pagás {amount}, porque ya anotaste pagos distintos a tu plan:» / «…because you already recorded payments that differ from your plan:»
  - `focus_done_t` «Todo lo de este mes está pagado» / «Everything for this month is paid»
  - `paid_on` «pagado el {day}»
  - `ob_rest_name` «Faltan de anotar»
- **Texto nuevo (por aprobar)**, que no estaba en lo que vio Wilmer: `wz_to_q` «¿A cuál deuda fue tu pago de {amount}?» / «Which debt was your {amount} payment for?». Con varios pagos, {amount} es la suma.
- Con b y P mayor que el pago del mes, `plan_split_over` de Deudas diría «…más los pagos que faltan» cuando no falta ninguno. Hay que mirarlo; con b, `splitSum === P` y conviene la variante `plan_split_sum`.

**5. Matemática (regla 10).** `simulate` y `rank` no cambian. Cambian `monthPayments` (la lista del mes y Hoy), `planEndLabel` y `debtEndLabel`. En `pruebas/mathcheck.py`, en el mismo commit:
- Bloque nuevo «mes con pago a la bienvenida». Con unos 300 escenarios al azar (de `cases` y `cuotas_cases`, con P de 0,2 a 1,5 veces el pago y con o sin «Faltan de anotar»), una versión en Python de la regla de arriba:
  - R ≤ 0: filas abiertas en 0;
  - R ≥ pagos: `split(alloc)` de `sim(open, R)`;
  - si no: `ask`. Con una respuesta X: X pagada con P y las demás con `due_min` (`short`) o con su reparto.
- Se compara con `monthPayments` de la app, inyectando `S.payments` como ya hace `res5`.
- `fin_cases` suma el caso «cubierto»: la fecha corre un mes para todas las vivas.

**6. Prueba nueva que falla hoy** (`pruebas/dtest.py`, caso d1, clics de verdad, reloj 2026-10-03):

| Caso | Qué se hace | Qué se espera | Hoy |
|---|---|---|---|
| d1a | el guion de arriba | el paso 5 dice «Este mes pagás ₡30,000» con una sola fila; «Terminás todo en 13 meses (noviembre de 2027)»; después Hoy dice «Todo lo de este mes está pagado» y `monthPayments` suma 30 000 | dice ₡57,000, octubre y «₡15,000 · Tarjeta» |
| d1b | «Ya pagué» 10 000 | sale la pregunta con «Tarjeta» y «Préstamo»; al tocar «Tarjeta», el paso 5 dice ₡27,000 (Tarjeta pagado 10 000; Préstamo 17 000); al terminar, `p.to` = id de la tarjeta | no hay pregunta y dice ₡37,000 |
| d1c (control) | lo de más 50 000 | ₡77,000 | ya pasa |
| d1d | «Faltan de anotar» se queda | paso 5 y Hoy suman lo mismo | depende de la decisión de Wilmer |
| d1e | una sola deuda anotada, pago 10 000 | sin pregunta | — |
| d1f | inglés; 320 de noche (sin desbordes en la pregunta) | — | — |
| d1g | dos teléfonos (`servidor/local.mjs`): A resuelve c y B recibe `p.to` | B suma igual | — |

- **Pruebas que pueden cambiar:**
  - `iniciotest` k1 y c2 (pago a la bienvenida, sin Armá tu plan; el resultado no debería cambiar);
  - `qtest` q04/q05 (22, «Faltan de anotar» al terminar);
  - `cambiartest` (filas del paso 5: una fila «gone» ya no siempre sale);
  - `v725test` `rev_wiz_clears_month1`;
  - `mathcheck` `fin_cases`, si cambia la firma de `planEndLabel`.

**7. Interruptor:** no lo pidió Wilmer. Depende de: la decisión «paso 5 con Faltan de anotar» (6l Q, abierto); A5 («Nada más que hacer»: b hace que «todo pagado» salga más); A8 (fechas de las compras a cuotas); D3 (`focus_done_b`).

**8. Tamaño:** grande. Riesgo alto: toca la lista del mes, que alimenta Hoy, Deudas, Tu plata y el paso 5, además del respaldo. Va solo, con la suite completa y primero al enlace de prueba.

---

## D2 · «Más abajo» se va sola y no tapa la tarjeta del pago

**1. Qué está mal hoy.** `cueCheck()` (l. 1908) esquiva solo lo que se toca (botones, campos). El texto no. Se esconde al bajar más de 24 px y vuelve al subir; no tiene tiempo.

Medido (`d2.py`, `d2b.py`):

| Tamaño | Hoy | Deudas | Tu plata | Progreso |
|---|---|---|---|---|
| 320×568 | tapa «Todas mis deudas / Toca pagar el 15.» y, con el ejemplo «base», «Tarjeta BAC / Toca pagar el 5.» | tapa «₡16,220,000 / En 3 deudas.» | tapa «Por semana…» | tapa «Faltan 115 h…» |
| 390×844 | tapa la línea de las horas | — | — | — |

- **Si esquivara todo texto:** no queda hueco en el 40 % de abajo en ninguna pestaña a 320. En Hoy tampoco a 390×664 ni a 390×844: la píldora dejaría de salir en Hoy.
- **Si esquiva solo la tarjeta del pago y los avisos:** a 320 en Hoy no hay hueco y **no sale**. En Deudas, Tu plata y Progreso sale más abajo sin tapar nada. A 390×844 en Hoy sale y sigue tapando la línea de las horas.

**2. Qué decidió Wilmer.** 6l O: «D2 (13): «Más abajo» se va solo a los 6–7 s (no a los 3)». Lo recomendado (ESTADO 6.2 D2) era: «que esquive también el texto de la tarjeta principal y los avisos, y se vaya sola a los 3 s o al primer movimiento». 6l G sigue vigente: «Más abajo» se queda, aunque tape una línea al abrir.

**3. El cambio.**
- **En `cueCheck`:** a la lista `hit` se suman las líneas de texto de `#view .focus-card`, `[role=alert]:not(:empty)` y `.onb-err:not(:empty)`. Se miden con `Range.getClientRects` (cada renglón), como en `d2.py`. Si no hay hueco, no sale (la regla de hoy).
- **Tiempo:** al mostrarse, `setTimeout` de **6 500 ms** la esconde. Queda escondida en **esa pantalla** hasta que cambie: pestaña, paso de la bienvenida o paso de Armá tu plan. Se lleva con `cueKey()` = `tab` / `'onb'+onbStep` / `'wiz'+wiz.step` y un `cueDone[key]`.
- **Primer movimiento:** bajar la esconde y tampoco vuelve en esa pantalla. Hoy vuelve al subir; lo cambio porque la recomendación aprobada decía «se vaya… al primer movimiento».
- `ResizeObserver` y `render(true)` no la traen de vuelta.
- **Reducir movimiento:** igual (no hay animación nueva).
- **Casos borde:** el aviso de la pregunta 3 a 320 (primer uso, M1 del adversario) queda libre. En el recorrido y con una hoja abierta ya no sale. Inglés: «More below», igual.

**4. Textos:** ninguno nuevo (`more_below` «Más abajo» / «More below»).

**5. Matemática:** no.

**6. Prueba nueva que falla hoy** (dtest d2):
- d2a: a 320×568 en Hoy, recién salido de la bienvenida y con `loadDemo('base')`, la píldora no cruza ninguna línea de texto de `.focus-card`. Hoy la cruza en y = 358.
- d2b: a 390×664 en Deudas, la píldora sale. Con `pg.clock.run_for(7000)` queda `hidden`. Después de `render(true)` y de un cambio de tamaño, sigue escondida. Al pasar a Tu plata puede volver. Hoy no se esconde con el tiempo.
- d2c: pregunta 3 a 320 con el aviso: no tapa `#onbErr`.
- d2d: 320 de noche, inglés.

**Pruebas existentes que cambian:** `primerusotest` (caso «abajo»).
- `abajo_sale_donde_hace_falta` exige que salga a 320 en `hoy_nuevo` y `base_today`. Con el arreglo ahí no sale.
- El bloque «toque» espera que vuelva al subir.

Las dos se actualizan con lo que acepte Wilmer.

**7. Interruptor:** no lo pidió. Depende de: nada. Toca lo mismo que G (recorrido) solo en `cueSoon`.

**8. Tamaño:** chico. Riesgo bajo. **Lo que tiene que saber Wilmer:**
- Con lo aprobado, en Hoy a 320 la píldora no sale: la tarjeta del pago llena la parte de abajo.
- A 390 sigue tapando 6,5 s la línea de las horas.
- Alternativa: solo el tiempo (tapa como hoy, pero se va sola).

---

## D3 / 14 · Palabras para quien no tiene salario (con interruptor)

**1. Qué está mal hoy.** La pregunta 3 dice «salario, pensión, alquileres o lo que sacás de tu negocio», pero después la app habla de sueldo:
- Hoy: «Hasta que te paguen» (`eb_until`, l. 762) y «…hasta que te paguen el {payday}» (`focus_done_b`).
- Recorrido: «lo que te queda de tu salario hasta tu día de pago» (`ct_today3_b`).
- Tu plata: «Cuando te pagan, en este orden» (`mn_order_eb`) y «…cuando te pagan…» (`sav_lead`).
- ¿Y si…?: «Me sube el salario», «Pierdo el trabajo» y «Sin salario» (`wi_raise`, `wi_job`, `wi_job_r` l. 846, `wi_job_zero`).
- En inglés, «Take-home pay» (`f_salary` l. 853, `brk_income`).

Evidencia: adversario de primer uso M5, nombres M6, SINTESIS golpe 2. Captura D3.png.

**2. Qué decidió Wilmer.**
- 6l O: «D3 (14): palabras neutras».
- 6l P: «14 sin salario: «intentemos pero dejémoslo fácil de quitar si no me gusta»… 14: sin pregunta nueva, palabras que sirven para todos… detrás de un interruptor».
- Lo recomendado: «Palabras neutras: «el día en que te llega la plata», «hasta que te llegue». Las horas se quedan».

**3. El cambio.**
- `const SW_NEUTRO=true;` al lado de `SW_DEDO` (l. 482).
- Un mapa `NEUTRO={eb_until:'eb_until_n',…}`.
- En `t()` (l. 1293): `if(SW_NEUTRO&&NEUTRO[k])k=NEUTRO[k];`. Una línea; las claves viejas se quedan. Con `false` todo vuelve como hoy.
- **No cambian:**
  - «horas de trabajo» (D2-A, decisión del 1 oct; «las horas se quedan»);
  - «Horas que trabajás al mes» (es el 173 de la cuenta);
  - «Día de pago» (G0: «se queda donde habla de la persona»);
  - las ayudas «Si te pagan por quincena…», que son condicionales.
- **Casos borde:**
  - **320 px:** los títulos nuevos tienen la misma cantidad de palabras o menos.
  - **Noche:** sin cambios.
  - **Inglés:** paridad 1:1 (invariantes).
  - **Respaldo:** no viaja nada; es texto.

**4. Textos (todos por aprobar).**
- Wilmer vio solo el ejemplo «el día en que te llega la plata».
- **Recomiendo la opción A, «tu día de pago»:**
  - ya está aprobada en G0;
  - tiene menos palabras;
  - en Costa Rica también se dice «me pagan la pensión» o «el alquiler».
- **La opción B** es la del ejemplo: «hasta que te llegue la plata» y «el día en que te llega la plata».

| Clave | Hoy ES | Propuesta ES (A) | Hoy EN | Propuesta EN |
|---|---|---|---|---|
| eb_until, ct_today3_t | Hasta que te paguen | Hasta tu día de pago | Until payday | (igual) |
| ct_today3_b | Es un cálculo: lo que te queda de tu salario hasta tu día de pago. Tocá «Ver de dónde sale»… | Es un cálculo: lo que te queda hasta tu día de pago. Tocá «Ver de dónde sale» para ver la cuenta. | …what is left of your pay until your payday… | It is an estimate: what you have left until your payday. Tap “See how it adds up” to see the math. |
| focus_done_b | …Nada más que hacer hasta que te paguen el {payday}. | (la frase la cambia A5; si queda) …hasta tu día de pago, el {payday}. | …until payday on the {payday}. | (igual) |
| mn_order_eb | Cuando te pagan, en este orden | Tu día de pago, en este orden | When you get paid, in this order | On payday, in this order |
| ct_mn2_t | Cuando te pagan | Tu día de pago | When you get paid | On payday |
| sav_lead | Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia. | Lo que te queda, qué hacer tu día de pago y tu ahorro de emergencia. | …what to do when you get paid… | …what to do on payday… |
| sav_goal_nomo | …Cuando te paguen, apartá lo que puedas. | …Tu día de pago, apartá lo que puedas. | When you get paid, set aside… | On payday, set aside… |
| rem_hint | …y otro el día que te pagan… | …y otro tu día de pago… | …one on payday… | (igual) |
| rem_pay_title | Hoy te pagan | Hoy es tu día de pago | Payday today | (igual) |
| tip37 | …el mismo día que te pagan… | …tu día de pago… | on payday | (igual) |
| wi_raise | Me sube el salario | Me entra más | I get a raise | More comes in |
| wi_job | Pierdo el trabajo | Sin ingreso | I lose my job | No income |
| wi_job_r | Sin salario, tu ahorro… | Sin ingreso, tu ahorro… | With no salary, … | With no income, … |
| wi_job_zero | Sin salario y sin ahorro… | Sin ingreso y sin ahorro… | With no salary and no savings… | With no income and no savings… |
| ct_debts2one_b | Mirá qué pasa si te sube el salario o tenés un gasto sorpresa… | Mirá qué pasa si te entra más o tenés un gasto sorpresa. No se guarda nada. | See what happens with a raise… | See what happens if more comes in or you have a surprise expense. Nothing is saved. |
| f_salary (solo EN) | — | — | Take-home pay a month | What comes in each month |
| brk_income (solo EN) | — | — | Take-home pay | Comes in each month |

Si Wilmer prefiere B: «Hasta que te llegue la plata», «Cuando te llega la plata, en este orden» / «Until money comes in», «When money comes in, in this order».

**5. Matemática:** no.

**6. Prueba nueva que falla hoy** (dtest d3):
- **Con `SW_NEUTRO` en `true`:** se recorren Hoy (con y sin lo básico), el recorrido de Hoy paso 3, Tu plata, ¿Y si…? (los tres chips y «Sin ingreso» con y sin ahorro) y Ajustes › recibo, en ES y EN. Ningún texto visible calza con `/te paguen|te pagan|salario|sueldo|take-home|your pay\b|raise|lose my job/i`. Hoy falla con «Hasta que te paguen».
- **Con una copia en `false`** (como `app_sin_dedo()` de `qtest.py`): vuelve el texto de hoy.
- La paridad de claves pasa en los dos.
- **Pruebas existentes que cambian:**
  - `hoytest` `tour_until_says_payday` (exige «hasta tu día de pago» en `ct_today3_b` y «until your payday» en el inglés: con la opción A pasa igual; con la B se rompe);
  - `v727test` «hasta el 30» (no cambia);
  - `onbtest` y `primerusotest` (pregunta 3, no cambia).

**7. Interruptor:** sí, `SW_NEUTRO`. Depende de: A5 (`focus_done_b`) y D10 (si `wi_extra_how` cambia a la vez, un solo commit por clave).

**8. Tamaño:** medio (17 claves × 2 idiomas + 3 líneas de código). Riesgo bajo.

---

## D5 · Elegir por cuál empezar: una frase y dos botones del mismo tamaño

**1. Qué está mal hoy.** El paso 4 (`renderWiz`, l. 2219–2257) tiene:
- un botón grande `wz4_go` «Dale, por esa»;
- una fila-puerta `wz4_door_other` «Mejor empezar por {name}» que no elige: vuelve a dibujar el paso con la otra arriba (`wiz-pick`, l. 2683) y hay que confirmar otra vez.

De ahí sale A3: «Tu plan empieza por X / Seguir con X» aunque el plan guardado empieza por otra (adversario una-cosa B1). Captura D5.png.

**2. Qué decidió Wilmer.**
- 6l O: «D5 (15): sí».
- Lo que vio (D5.png): «Recomendado: una frase y dos botones del mismo tamaño, cada uno diciendo qué es».
- SINTESIS (e): «(b) frase y dos botones, con la otra opción nombrada por lo que es y el paso 5 diciendo primero por cuál empieza».

**3. El cambio.**
- **Se quedan:** el título (`wz4_sug_h`, o `wz4_mine_h` si es el camino ya guardado) y la línea del porqué (`wizWhy`, sin cambios).
- **Botones:** en lugar del botón y la fila-puerta van dos botones del mismo ancho y alto, en columna (`btn wide` lleno para el sugerido o el tuyo, `btn soft wide` para el otro). Los dos son `data-action="wiz-choose"` con su `data-m`: **un toque elige y pasa al paso 5**.
- Se quitan `wiz.pick`, `wiz.picked` y el caso `wiz-pick`.
- **Etiquetas:**
  - normal: «Por {la deuda}» en cada uno;
  - si empiezan por la misma y se separan después (`prev`/`nx`/`ox`): «Después, por {nombre}»;
  - si se separan sin un «después» (`gen`): «Siempre por la más cara» / «Pasarme a la más pequeña»;
  - si los dos caminos son el mismo (`same`): un solo botón «Por {nombre}».
- **Al revisar:** debajo del suave va `<small>` «Es la que te sugiero» o «Es el orden que te sugiero» (ya existen).
- **Paso 5:** la primera línea dice «Tu plan empieza por {name}» (`wz4_mine_h`, ya existe) cuando hubo elección (`wizChoice()`).
- **A3 se resuelve solo:** ya no hay estado intermedio que cambie el encabezado. Conviene construir D5 antes que A3 o hacer A3 dentro de D5.
- **A11** («Da casi igual» con tasas iguales) va en `wizWhy` y no choca.
- **Casos borde:**
  - **320 px:** nombres de 40 caracteres en columna, sin desborde.
  - **Inglés:** las etiquetas en inglés.
  - **Noche:** el botón suave se tiene que ver como botón.
  - **Una deuda:** el paso 4 no sale (6g).
  - **Compras a cuotas:** se siguen excluyendo de la elección (`wizChoice`).
  - **6e7 A:** al revisar, el lleno es el tuyo.
  - **Recargar en el paso 4:** sin `wiz.pick`, el borrador no lo necesita.

**4. Textos.**
- Reutiliza: `wz4_sug_h`, `wz4_mine_h`, `wz4_door_sug` «Es la que te sugiero», `wz4_door_sug_then` «Es el orden que te sugiero», `why_h`.
- Se dejan de usar y se quitan de los dos idiomas: `wz4_go`, `wz4_keep`, `wz4_door_other`, `wz4_door_then`, `wz4_door_gen_aval`, `wz4_door_gen_snow`.
- **Nuevos (por aprobar):**

| Clave | ES | EN |
|---|---|---|
| wz4_by | Por {name} | Start with {name} |
| wz4_by_then | Después, por {name} | Then {name} |
| wz4_by_aval | Siempre por la más cara | Always the most expensive |
| wz4_by_snow | Pasarme a la más pequeña | Switch to the smallest |

**5. Matemática:** no. `simulate`, `rank` y `wizTarget` no cambian.

**6. Prueba nueva que falla hoy** (dtest d5):
- `loadDemo('split')` › «Revisar mi plan paso a paso» › paso 4, a 320/390, ES/EN, día y noche.
- Hay exactamente dos botones `.wiz [data-action=wiz-choose]`, con ancho y alto iguales (±1 px), sin `.door[data-action=wiz-pick]`, y cada etiqueta contiene el nombre de su deuda.
- Al tocar el suave, el paso 5 empieza con «Tu plan empieza por {la otra}». Al terminar, `S.method` es el otro.
- Hoy falla: hay un botón y una fila-puerta.
- **Pruebas existentes que usan `wiz-pick`** y hay que cambiar: `v727test` (17 usos), `cambiartest` (3), `campostest` (2), `v725test` (1), `wiztest` (1). Las que tocan `wiz-choose` siguen.

**7. Interruptor:** no lo pidió. Depende de: A3 (lo absorbe) y A11.

**8. Tamaño:** medio. Riesgo medio: cambia la pantalla donde peor le fue a la gente (T5) y muchas pruebas.

---

## D6 · Ajustes 16a: lo que falta

**1. Qué hay hoy.** 16a está construido (`shSettings`/`shSetField`/`setSave`, l. 2482–2500):
- una fila por dato, con el valor a la derecha;
- montos con coma (`money()`), nombre vacío «—»;
- «Tu respaldo» y «Más» al final;
- a 320×568 se ven al abrir del nombre al tema (filas en y = 159–534; `d6.py`).

**Falta el aviso al guardar:** `setSave` cierra la hoja chica sin `toast` (medido: después de guardar el día de pago, `toast` vacío; la fila dice «20»).

**2. Qué decidió Wilmer.**
- Lo recomendado que vio (D6.png): «una fila por dato, que se toca para cambiar solo ese, y **un aviso corto al guardar**».
- 6l Q: «opción a, «definitivamente». Una fila por dato… tocar abre una hoja chica con un solo campo y «Guardar»». No nombra el aviso.

**3. El cambio (necesita a Wilmer).**
- **(a) Recomendada: sin aviso.** Al guardar volvés a Ajustes y la fila ya dice el valor nuevo: eso es el aviso, sin palabras de más (6l P). El pedido original (P5, P12 y P18: «cierra sin decir que guardó») era del formulario largo, que cerraba todo Ajustes.
- **(b)** En `setSave`, si el campo cambió (`edited`), `toast(t('set_saved'))` después de `render(true)`. Sin cambio no sale.

**4. Textos.** (a): ninguno. (b): `set_saved` «Guardado.» / «Saved.» (por aprobar).

**5. Matemática:** no.

**6. Prueba:** solo con (b). dtest d6: cambiar el día de pago → sale «Guardado.»; «Guardar» sin cambiar → no sale. Hoy falla.

**7. Interruptor:** no.

**8. Tamaño:** chico. Riesgo bajo. Con M, los campos de las hojas chicas (`sSal`, `sEss`, `sFund`) llevan la coma (ver M).

---

## D7 · Compras a cuotas: la frase (ii), (b) y (c)

**1. Qué está mal hoy.**
- **Frase de Hoy** (`cuo_end_one`/`cuo_end_many`, l. 881): «Este mes terminás una: {name}. Desde {month} te quedan {amount} más al mes.». Es falsa: el motor manda esa plata a la deuda que sigue (adversario de cuotas B1; maqueta: los ₡15,000 van a la cooperativa o a la tarjeta).
- `names` se junta con «, », sin «y» (M6).
- **Deudas** (l. 1605): una fila por compra bajo «Tus cuotas · ₡X al mes» (`cuo_group`, l. 880). Con 6 compras son unos 600 px más.
- **Armá tu plan:** después de guardar una compra con «Guardar y agregar otra», el formulario vuelve a «Tarjeta» (`renderWiz` paso 1 pone `card` en `on`). Si la persona no cambia el tipo, queda como tarjeta, y con «No la sé» le pone 36,48 % (maqueta B.5).

**2. Qué decidió Wilmer.**
- 6l O: «D7 (17): sí, «pensando en cuotas y con mate que matchee»».
- Lo que vio (D7.png): «Recomendado: la frase «Zapatos: última cuota este mes», las compras juntas en una fila, y la siguiente compra ya viene como cuotas».

**3. El cambio.**
- **(ii):** `cuo_end_one` y `cuo_end_many` sin `{month}` ni `{amount}`. Los nombres con `Intl.ListFormat` (como en ¿Y si…?, l. 2443) para el «y». Se toca en `vToday` (l. 1555).
- **(b), como en la imagen («ya viene como cuotas»):** sin pantalla de pregunta. Son 5 claves menos que la maqueta W2.
  - En Armá tu plan, `wiz-add` guarda `wiz.nextType=r.d.type`; el paso 1 vacío arranca con ese tipo (`wizTypeUI`).
  - En Deudas, «+ Agregar una deuda» arranca con el tipo de la última que agregaste en esta sesión (`lastNewType`, se pone en `debtSave` con una deuda nueva). El valor de fábrica sigue siendo el de hoy.
- **(c):** el rótulo y las filas pasan a una sola fila-puerta (`door()`): «Tus cuotas · {amount} al mes» con una segunda línea `<small>`.
  - **Recomiendo que abra una hoja «Tus cuotas»** con las filas de hoy. Cada fila abre su hoja de deuda y vuelve a «Tus cuotas»; ya existe la vuelta a la hoja madre, 6e8.
  - Así es la misma puerta única de F4, que siempre abre una hoja. La maqueta se inclinaba por abrirla en el mismo lugar; las dos sirven, y la hoja no necesita un control nuevo.
- **«Con mate que matchee»:** el mes de «la próxima termina en {month}» sale de la misma función que A8 («faltan N», el .ics y «Terminás en»). D7 (c) va después de A8.
- **Casos borde:**
  - **Una compra:** la fila-puerta igual; la segunda línea en singular.
  - **Todas terminadas:** sin segunda línea; se usa `cuo_done` si existe.
  - **La próxima ya está en 0:** se salta.
  - **320 px:** el rótulo en dos renglones. Noche e inglés, sin cambios.
  - **Respaldo:** nada nuevo viaja; `lastNewType` es local.

**4. Textos.**
- **(ii)** ES `cuo_end_one` «{name}: última cuota este mes.»: **aprobado** (D7.png). Por aprobar:
  - EN «{name}: last installment this month.»;
  - plural `cuo_end_many` «{names}: últimas cuotas este mes.» / «{names}: last installments this month.».
- **(c), por aprobar:**
  - `cuo_next_end` «{n} compras · la próxima termina en {month}» / «{n} purchases · the next one ends in {month}»;
  - `cuo_next_now` «{n} compras · una termina este mes» / «{n} purchases · one ends this month»;
  - la versión más corta, sin mes, sería «{n} compras».
  - Reutiliza `cuo_group` «Tus cuotas · {amount} al mes» y `cuo_eb` como título de la hoja.
- **(b):** sin texto.

**5. Matemática:** no cambia el motor. El mes de (c) depende de A8.

**6. Prueba nueva que falla hoy** (dtest d7):
- d7a: reloj 2026-10-01, compra «Zapatos» con 1 cuota y «Ropa» con 1. Hoy dice «Zapatos y Ropa: últimas cuotas este mes.», sin «te quedan»; en inglés con «and». Hoy falla («Desde noviembre te quedan…»).
- d7b: en Armá tu plan, guardar una compra a cuotas → el formulario siguiente tiene `#wType .on` = `cuotas`. Lo mismo con «+ Agregar» en Deudas después de guardar una compra. Hoy falla: vuelve a «Tarjeta».
- d7c: con 6 compras, Deudas tiene una sola fila de cuotas y Deudas mide menos que hoy a 320. Al tocarla se abre la hoja con 6 filas, y al cerrar una deuda vuelve a «Tus cuotas». El mes de la segunda línea es igual al «Termina en» de esa compra y al .ics.
- **Pruebas que cambian:** `cuotastest` (aviso de Hoy y filas de Deudas) y las que buscan `#cuoGroup`.

**7. Interruptor:** no. Depende de A8 (el mes) y D8 (anotar varias compras desde Deudas ya no se come lo de más).

**8. Tamaño:** medio. Riesgo medio (cuotastest).

---

## D8 · Lo de más al agregar una deuda

**1. Qué está mal hoy.** `debtSave()` (l. 2409–2422) con una deuda nueva hace `if(S.budget<mins())S.budget=mins()`: el pago al mes se queda y lo de más baja sin aviso.

Reproducido (`d8.py`, `loadDemo('base')`): antes 520 000 / pagos 435 500 / lo de más 84 500. Se agrega una tarjeta con mínimo 15 000 → 520 000 / 450 500 / **69 500**. En la hoja no hay ninguna línea antes de «Guardar».

**2. Qué decidió Wilmer.**
- 6l O: «D8… sí a las recomendadas».
- Lo que vio (D8.png): «Recomendado: que se quede igual y avisar antes de guardar: «Tu pago al mes pasa a ₡X»».

**3. El cambio.**
- **Solo con una deuda nueva desde Deudas.** Editar una deuda o quitarla queda como hoy. Armá tu plan ya mantiene lo de más (`wizMins()+wiz.more`).
- **Al guardar:** `more0=Math.max(0,S.budget-mins())` antes, y después de `push` y `dropOnb()` → `S.budget=mins()+more0`.
- **Aviso en la hoja:** debajo de los campos, un `<div class="result" id="dPayR">` que se actualiza con `input` en `dMin`/`dLeft`/`dType`. Dice «Tu pago al mes pasa a {amount}.» cuando ese monto es distinto de `S.budget`.
  - Con «Faltan de anotar», el pago nuevo depende de `dropOnb` (su pago baja en proporción, K-2). Se calcula con una copia: `S` se cambia por una copia dentro de `try/finally`, se corre `dropOnb()` y se lee `mins()`, como hace `mathcheck` con `S.payments`.
- **Casos borde:**
  - **Sin plan armado (bienvenida):** la regla es la misma; el pago puede bajar si «Faltan de anotar» baja más que la deuda nueva. El aviso lo dice.
  - **Compras a cuotas:** el pago sube su cuota.
  - **Dólares:** con céntimos.
  - **Inglés y 320 de noche:** sin desborde.
  - **Respaldo:** nada nuevo viaja.

**4. Textos.** ES «Tu pago al mes pasa a {amount}.»: **aprobado** (D8.png). EN por aprobar: «Your monthly payment becomes {amount}.» (clave `pay_goes`).

**5. Matemática:** cambia la regla del pago al mes al agregar (no `simulate`). Se cubre en dtest; `mathcheck` no modela el estado. Si el revisor lo pide, se suma a `mathcheck` un caso con `dropOnb` sobre una copia, que además deja cubierto K-2: hoy `mathcheck` no lo tiene, aunque 6l N lo pidió.

**6. Prueba nueva que falla hoy** (dtest d8):
- `loadDemo('base')`, «+ Agregar una deuda», tarjeta con mínimo 15 000. Antes de «Guardar», la hoja dice «Tu pago al mes pasa a ₡535,000». Al guardar, `S.budget` = 535 000 y lo de más = 84 500.
- También: con «Faltan de anotar» (bienvenida y una deuda) y con una compra a cuotas.
- Hoy falla: 520 000 / 69 500, sin línea.
- **Pruebas que pueden cambiar:** `iniciotest` (k1, c1, «el pago al mes que pusiste en la bienvenida se queda, y si queda por debajo de los mínimos sube», 6l K «Lo que no cambia») y `qtest` q06–q10. **Ojo:** 6l K dice que el pago de la bienvenida «se queda»; D8 lo puede bajar cuando «Faltan de anotar» baja. Hay que confirmarlo con Wilmer o aplicar D8 solo cuando no está la de la bienvenida. **Recomiendo lo segundo:** menos sorpresa y no contradice K.

**7. Interruptor:** no. Depende de: K/22 (`dropOnb`), D7 (b) y M (el aviso lee campos con coma; `num()` ya los lee).

**8. Tamaño:** medio. Riesgo medio.

---

## D9 · Solo compras a cuotas: Hoy dice ₡0

**1. Qué está mal hoy.** `vToday()` (l. 1541): `td` suma solo lo que no es compra a cuotas.

Reproducido (`d9.py`, 320 de noche): bienvenida 150 000 y después una compra «Tele» (₡25,000 × 6). Hoy dice «0 h · ₡0 · a ₡3,468 la hora de trabajo · Más ₡150,000 en compras a cuotas…». Deudas dice «Debés en total ₡150,000».

**2. Qué decidió Wilmer.** 6l O: «D9… sí a las recomendadas». Lo que vio (D9.png): «Recomendado: que las horas cuenten las cuotas».

**3. El cambio.**
- `const hot=S.debts.some(d=>d.balance>.005&&d.apr>0)`. Es el mismo criterio que `rank` (`hot`) y «sin deudas con interés» de la recomendación.
- Si `!hot`: `td=totalDebt()`, `cuoT=0` (no sale `hours_cuo`).
- **Casos borde:** un préstamo al 0 % con compras a cuotas también cuenta todo, y es lo que dice la regla. «Horas a casa» y el tarrito no cambian.

**4. Textos:** ninguno (se esconde `hours_cuo`).

**5. Matemática:** no.

**6. Prueba nueva que falla hoy** (dtest d9): el guion de `d9.py` → `#hoursCard` dice «₡150,000» y «43 h» (150 000 / 3 468), sin «Más ₡150,000 en compras a cuotas». Control: con una tarjeta con interés y saldo, sigue como hoy.

**7. Interruptor:** no. Dependencias: ninguna.

**8. Tamaño:** chico. Riesgo bajo.

---

## D10 · «¿Te cayó plata extra?» contra «un pago que ya hiciste»

**1. Qué está mal hoy.**
- La fila-puerta de Hoy pregunta `extra_door` «¿Te cayó plata extra?» (l. 759). La hoja que abre dice `sh_extra_sub` «Para un pago extra que ya hiciste…».
- T4 6/10 (SINTESIS b): la puerta suena a plata que entró y la hoja es para anotar un pago.
- `plan_split_left` y `wi_extra_how` citan la puerta entre comillas.

**2. Qué decidió Wilmer.** 6l O: «D10… sí a las recomendadas». Lo que vio (D10.png): «Recomendado: que el botón diga lo que hace». El ejemplo de la SINTESIS: «Le metí plata extra a una deuda».

**3. El cambio.** Solo texto: `extra_door` y las dos claves que la citan. El título de la hoja «Me cayó plata extra» (6e7 A) se queda.

**4. Textos (por aprobar).**
- **Recomendado, 4 palabras, con el verbo de G0:** «Anotar un pago extra» / «Log an extra payment».
- Alternativa (SINTESIS): «Le metí plata extra a una deuda» / «I put extra money on a debt».
- `plan_split_left` y `wi_extra_how` cambian la cita entre comillas por la misma etiqueta, en los dos idiomas.

**5. Matemática:** no.

**6. Prueba nueva que falla hoy** (dtest d10): la puerta de Hoy dice el texto aprobado. Lo citado en `plan_split_left` y `wi_extra_how` es igual a `I18N[lang].extra_door` (ES y EN). Hoy falla por el texto. **Cambia:** `v725test` `split_left_says_where`.

**7. Interruptor:** no. Depende de D3 si se cambian en el mismo período (claves distintas, sin choque).

**8. Tamaño:** chico. Riesgo bajo.

---

## D11 · Píldora del idioma

**1. Hoy.** «English» está arriba en toda la bienvenida. Al entrar se esconde y el idioma queda en Ajustes (D11.png; adversario de primer uso M3). `primerusotest` exige que se esconda.

**2. Decidió:** 6l O «D11… sí a las recomendadas» = «dejarla como está».

**3. Cambio:** ninguno en el código. **El spec se corrige** (regla 1): 6l A F2 dice «siempre visible»; pasa a «visible en toda la bienvenida; adentro, en Ajustes».

**4–7.** Sin texto, matemática, prueba nueva ni interruptor.

**8.** Chico, solo el spec.

---

## M · Coma de miles al escribir montos

**1. Qué está mal hoy.**
- Los campos se escriben sin separador. Los valores que traen las hojas usan `plainIn`/`fmtIn` con `useGrouping:false` (l. 2109–2111) y salen como «1450000» (D6.png).
- `num()` (l. 1990) ya lee «520,000», «1.234,56» y «1500,5».
- `inputmode="numeric"` en `onbIn`, `wBudget`, `wFund`, `wMore5` y `agui`; el resto, `decimal`.

**2. Qué decidió Wilmer.** 6l M: «se hace después de K y L, por separado y primero en el enlace de prueba. La forma es la de hoy, «₡520,000», también en los campos. Las pantallas siguen sin decimales». Recomendación aprobada:
- puntos 1–3: la app pone la coma;
- la tecla de coma o punto es el decimal, con 2 como máximo;
- los campos de monto pasan a `decimal`.

**3. El cambio.**
- **Campos de monto:**
  - bienvenida: `onbIn` (pasos 2–4);
  - Armá tu plan: `wBal`, `wMin`, `wIns`, `wBudget`, `wFund`, `wMore5`;
  - hojas: `dBal`, `dMin`, `dIns`, `pTotal`, `pInt`, `pIns`, `xAmt`, `fAmt`, `yAmt`, `eEss`, `bAmt`, `wAmt` (extra y sorpresa, **no** el % de aumento), `sSal`, `sEss`, `sFund`;
  - Tu plata: `agui`.
- **Fuera:** tasas (`wApr`, `dApr`), cuotas que faltan (`wLeft`, `dLeft`), días (`wDue`, `dDue`, `sPay`; A10 los vuelve listas 1–31), horas (`sHrs`), clave y código, y `presupuesto.html`.
- **Cómo:**
  - Un atributo `data-amt` en esos campos (`field()` recibe la marca; los del HTML escrito a mano la llevan) y un solo oyente `input` delegado: `amtFmt(el, ev)`.
  - Escribiendo: se quitan las comas, se toma el primer `,` o `.` como decimal (dos números como máximo después), se agrupan los miles con `,` y se muestra el decimal con `.`.
  - Pegado (`ev.inputType==='insertFromPaste'`): se lee con `num()` y se vuelve a escribir. Así «520,000» pegado no queda en 520.
  - El cursor se pone contando los números a su izquierda.
  - El valor que trae cada campo al abrir se escribe con la misma forma (`fmtAmt(x)`: `toLocaleString('en-US',{maximumFractionDigits:2})`, sin notación científica, igual que V750-4). Así `edited()` (`value !== defaultValue`) sigue siendo falso si no se toca, y se respeta lo de v7.43.
  - También los que se llenan por código: `wizFill` (l. 2128), `wiz-use-need`, `wiz-fund-max`, el `placeholder` de `wMore5` y `onbDraft`.
- **Casos borde:**
  - **Dólares:** «1,234.56».
  - **Montos de 21 o más números:** sin «1e+21».
  - **Borrar:** quitar una coma con retroceso borra el número de al lado.
  - **Coma con el teclado del iPhone en región Costa Rica:** decimal.
  - **«₡» o «¢» pegados:** `num()` los quita.
  - **320 px y noche:** el campo más ancho con «₡1,000,000,000».
  - **Inglés:** la misma forma, como `money()` hoy.
  - **Respaldo:** nada viaja; se guardan números.
- **No comprobado en iPhone:** el cursor que salta, la tecla decimal según la región y el `inputmode` en la PWA instalada. Va primero al enlace de prueba.

**4. Textos:** ninguno nuevo (6l M «Sin texto nuevo»).

**5. Matemática:** no. `num()` no cambia; la prueba verifica que lo leído sea igual.

**6. Prueba nueva que falla hoy** (`pruebas/mtest.py`):
- Escribe número por número con `pg.keyboard.type` («1450000» → «1,450,000»), a 320 de noche, en cada campo de la lista.
- Comprueba que `num()` = 1 450 000 y lo guardado.
- Casos de teclado: «1500», «,», «5», «0», «0» → «1,500.50» (el tercer decimal no entra). «1», «,», «5», «0», «0» → «1.50» y el valor es 1.5, no 1 500 (el caso que pide 6l M punto 3).
- Pegar «520,000» → 520 000; pegar «1.234,56» → 1 234.56.
- Abrir una hoja y guardar sin tocar: `edited()` falso.
- El cursor no salta cuando se escribe en medio.
- Hoy falla porque el campo se queda en «1450000».
- **Pruebas existentes que leen el valor crudo y se actualizan:**

| Prueba | Línea o caso |
|---|---|
| `cambiartest` | 1476 (`'4200000'`) |
| `journey` | 32, 50, 54 |
| `onbtest` | 27 |
| `primerusotest` | 54, 91 |
| `hoytest` | 104 (`+$('wBal').value` da NaN con comas) |
| `cuotastest` | 404, 433, 463, 509, 525, 561 |
| `campostest` | 209 y los casos «1e+25» y V750-4 |
| `v751` | v750-4 |
| `qtest` | 504 |
| `v729test` | 249, 252 |
| `v734test` | 95, 101 |
| `syncfix` | 220 |

Las que escriben con `.value=` sin el evento `input` siguen pasando, porque `num()` lee sin comas.

**7. Interruptor:** no lo pidió. Depende de: A10 (días como lista; M no los toca), D6 (hojas chicas), D8 (el aviso lee `dMin`).

**8. Tamaño:** grande (unos 25 campos, unas 12 pruebas que actualizar). Riesgo alto en iPhone. Va solo, al final, primero al enlace de prueba.

---

## Lo que necesita una decisión de Wilmer antes de construir

1. **D1 y el paso 5 con «Faltan de anotar»** (6l Q, abierto): (a) mostrarla con su pago y que el total del paso 5 sea el que se guarda, **recomendado**; (b) no, y D1 solo cuando «Todas mis deudas» se va al terminar. Además: confirmar la lectura de «alcanza» (b también cuando el resto cubre los pagos) y el texto de la pregunta.
2. **D2:** aceptar que con lo aprobado la píldora no sale en Hoy a 320. Si no, solo el tiempo.
3. **D3:** A «tu día de pago» (**recomendada**) o B «te llega la plata». Las 17 claves de la tabla.
4. **D5:** las 4 etiquetas.
5. **D6:** sin aviso (**recomendado**) o «Guardado.».
6. **D7:** EN de (ii), el plural, la segunda línea de (c), y hoja (**recomendada**) o abrir en el mismo lugar.
7. **D8:** EN; y si aplica también con «Faltan de anotar» (recomiendo que no: 6l K dice que ese pago «se queda»).
8. **D10:** «Anotar un pago extra» (**recomendada**) o «Le metí plata extra a una deuda».

## Cómo llegué aquí

- **Supuestos:**
  - Lo aprobado es lo que decían las imágenes D1–D11 más 6l O, P y Q. Donde la imagen y la SINTESIS difieren, mandó la imagen. Por eso D7 (b) va sin pantalla de pregunta y D5 va con «cada uno diciendo qué es».
  - «Las horas se quedan» (D3) deja «horas de trabajo» (D2-A).
  - «Alcanza» (D1) incluye el caso en que el resto cubre los pagos, porque ya funciona así y no cuenta doble (medido: 77 000).
- **Qué pesé más:** la regla de menos palabras, no contradecir decisiones anteriores (G0, D2-A, K, 6e7 A) y lo medido (D1, D2, D8, D9 reproducidos en v7.55).
- **Dudas:**
  - D1 es el más delicado: depende de una decisión abierta (Q).
  - D2 cumple lo aprobado, pero la píldora desaparece donde más servía.
  - D8 choca con lo que dice K sobre el pago de la bienvenida.
  - M no se puede probar aquí en iPhone.
- **Sesgos:** soy el mismo modelo que escribió las recomendaciones que Wilmer aprobó. Puedo leerlas a mi favor. Por eso marqué cada interpretación.
- **Skills:**
  - No usé ninguno. El orquestador pidió un `.md` en una ruta fija para otro script.
  - `artifact-design` es para páginas publicadas y `docs` para documentos compartidos; ninguno aplica.
  - `dataviz` no aplica: no hay gráficos.
