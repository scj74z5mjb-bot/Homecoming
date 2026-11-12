# Pago extra a una compra a cuotas: ¿Y si…? se contradice

Investigación, sin arreglos. Copia aparte de `origin/proto/v760` @ `12c5d36` (v7.60 con H6a, H6b, H8, H9 y H10 ya arreglados; H1–H5 y H7 siguen igual).
Chromium 1194 de Playwright, 390 px, reloj fijo sábado 3 oct 2026 10:00 (-06:00) salvo donde digo otra fecha.
Marco cada dato: **[app]** = lo vi en la app con Playwright; **[código]** = solo lo leí.

---

## En corto

- **La cuenta del motor no está mal contra lo escrito.** `simulate` cumple P2 b y coincide con `mathcheck.py`.
- **El problema es un hueco del spec que la app llena de dos formas distintas.** El spec no dice qué pasa con un pago extra *de una sola vez* a una compra a cuotas.
  - En ¿Y si…?, el motor mete ese pago en la bolsa del mes. P2 b no deja que llegue a una cuota, así que **la plata se pierde**: nada cambia.
  - Al anotarlo con «Anotar un pago extra», la app **sí baja el saldo** de la cuota. Quedan menos cuotas y el plan termina antes.
- **¿Y si…? junta los dos modelos en la misma frase.** «Ropa queda pagada; los otros van a Tele» sale del segundo modelo. «El mes en que terminás todo no cambia» sale del primero.
- **Si hacés lo que dice la hoja, la fecha sí cambia.** Caso A: 3 meses → 2. Tres cuotas: 9 → 4.
- Por la regla 10 (la matemática cuadra en todas las pantallas), cuenta como error de matemática visible, aunque ninguna línea del motor contradiga el spec.
- **Recomiendo primero la opción 1:** que un pago extra de una vez sí pueda ir a una compra a cuotas, igual que cuando se anota. Cambia la matemática: necesita que Wilmer apruebe el spec primero.

---

## 1. Qué hace `simulate` con un pago extra a una compra a cuotas

### En el código [código] (`app/index.html` en 12c5d36)

- **Línea 1487:** el pago de una vez (`opts.oneTime`) entra en la bolsa del mes 1: `pot = budget + oneTime + carry`.
- **Línea 1488:** solo un saldo negativo pasa al mes siguiente (`carry`, para «Gasto sorpresa»). **Lo que sobra en positivo no pasa a ningún lado.**
- **Línea 1490:** cada deuda cobra su mínimo o su cuota.
- **Línea 1491:** `order = rank(ds,method).filter(i=>ds[i].type!=='cuotas')`: P2 b saca las compras a cuotas del reparto de lo que sobra.
- **Línea 1492:** lo que sobra va por `order`. **Con solo compras a cuotas, `order` está vacío.** El pago extra no baja ningún saldo, no acorta ninguna cuota y no adelanta la última. Se pierde.
- **Con tarjeta y cuotas:** el pago extra va a la tarjeta. Lo que sobra cuando la tarjeta llega a cero también se pierde.
- **Al anotarlo de verdad** (`extraConfirm`, líneas 2201–2202): el pago baja `d.balance` de la cuota que elegiste. Las cuotas que faltan salen del saldo (`cuoLeft`, línea 1510: `ceil(saldo ÷ cuota)`). La cuota sigue igual, así que la última llega antes o sale más chica.
- **Las frases de ¿Y si…?** (`shWhatIf`, líneas 2715–2717) recorren `rank(S.debts)`, que **sí incluye** las compras a cuotas. Esa parte dice adónde va cada parte. Los meses y los intereses vienen de `simulate(…,{oneTime})` (línea 2712), que no la manda ahí.
- **Desde cuándo:** según los comentarios del código, el recorrido es de v7.29–v7.30 («así, anotarlo con «Me cayó plata extra» deja en cero lo que dice», línea 2714). El filtro de P2 b se agregó en v7.59. ¿Y si…? no se adaptó. No lo pude confirmar con git: la historia de esta rama empieza el 7 oct.

### En la app [app]

**Caso A** (H1/H2): Ropa ₡60,000, cuota ₡20,000, día 5. Tele ₡100,000, cuota ₡50,000, día 20. Pago ₡70,000. Sin intereses.

| | Meses del plan | Cuándo termina cada una (meses) |
|---|---|---|
| Plan de hoy (`plan()`) | 3 | Tele 2, Ropa 3 |
| ¿Y si…? con ₡65,000 (`simulate` con `oneTime`) | **3** | Tele 2, Ropa 3 |
| Después de anotar lo que dice la hoja, con el botón de la app: ₡40,000 a Ropa y ₡25,000 a Tele | **2** | Ropa 1, Tele 2 |

- La hoja dice, palabra por palabra: «Con ₡40,000, Ropa queda pagada. Los otros ₡25,000 van a Tele. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» y «…así, una vez por deuda: ₡40,000 a Ropa y ₡25,000 a Tele.» Captura: `capturas/A-es-ysi-65000.png`.
- Después de anotarlo:
  - Saldos: Ropa ₡20,000 (1 cuota), Tele ₡75,000 (2 cuotas).
  - Hoja «Tus cuotas»: Ropa pasa de «faltan 3» a «falta 1».
  - Deudas: «La próxima termina en noviembre» pasa a «octubre».
  - El último mes pasa de diciembre a noviembre. Esto es cuenta mía: hoy + meses del plan.

**Otros casos [app]:**

| Caso | Lo que dice ¿Y si…? | `simulate` con el pago extra | Después de anotarlo como dice |
|---|---|---|---|
| A, ₡40,000 | «Con ₡40,000, Ropa queda pagada. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | 3 → 3 | 3 → **2** |
| A, ₡30,000 (la frase que D1 ya dejó) | «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» No dice adónde va. | 3 → 3 | Si va a Ropa: 3 → **2** |
| Tres cuotas (+ Celular ₡360,000 / ₡40,000, pago ₡110,000), monto por defecto ₡300,000 | «Con ₡90,000 quedan pagadas Ropa y Tele. Los otros ₡210,000 van a Celular. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | 9 → 9 | 9 → **4** |
| C: Ropa ₡60,000/₡30,000 + Tele ₡100,000/₡10,000, pago ₡40,000, con ₡50,000 | «Con ₡30,000, Ropa queda pagada. Los otros ₡20,000 van a Tele. … no cambia.» | 10 → 10 | 10 → **8** |
| G: tarjeta ₡100,000 al 36 % (mínimo ₡10,000) + Ropa + Tele, pago ₡100,000, con ₡100,000 | «Con ₡73,000, Tarjeta queda pagada. Los otros ₡27,000 van a Ropa. Pagás ₡3,546 menos de intereses. El mes en que terminás todo no cambia.» | 3 → 3 | 3 → **2** |

**El caso G no es «solo cuotas».** El mismo error sale cada vez que lo que sobra va a una compra a cuotas.
Ninguno de los casos dejó errores de consola.

---

## 2. Qué dice el spec y si el motor lo cumple [código: spec]

- **P2 b** (6l S 8, decidido el 6 oct): «Lo de más nunca va a una compra a cuotas. Si solo quedan compras a cuotas, lo de más queda libre. Todo cuenta las cuotas de la tienda.»
  - Cuando se le preguntó a Wilmer (`docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`, pregunta 2), el motivo era que «faltan N» cuadrara («Todo dice 9 y cuadra»).
  - Habla de **lo de más de cada mes**. No dice nada de un pago extra de una vez.
- **Regla 1 de v7.59** (línea ~1207): «`simulate` hace `rank(...)` sin las compras a cuotas para repartir lo de más y para la meta del mes. … Con solo compras a cuotas no hay meta del mes (`target` = null) y Tu plan cae a `rank`.»
- **6l S 9:** si en «Ya pagué» ponés más que el saldo de una compra a cuotas, sale el aviso de «Me cayó plata extra». O sea, el spec da por hecho que **se puede anotar un pago extra a una compra a cuotas.**
- **Cierre de v7.60, D1:** con solo cuotas, toda frase que nombre una deuda «primero» o diga que el pago de una cuota «pasa a otra» se esconde, y ¿Y si…? está en la lista de pantallas.
- **Cierre de v7.60, punto 9:** «No `targetDebt()` tal cual (con solo compras a cuotas devuelve una y el motor no le manda nada)». El spec ya vio este mismo hueco en `targetDebt()`.
- **¿El motor lo cumple?**
  - **Sí, para lo de más de cada mes.** [app] Con solo cuotas, `reparto` = [] y la meta del motor es `null`. Con el pago en ₡100,000 los ₡30,000 de más quedan libres. Cada cuota termina en `ceil(saldo ÷ cuota)`.
  - **Para el pago de una vez, el spec no dice nada.** El motor le aplica P2 b sin que nadie lo haya decidido. El resto de la app (anotar, aguinaldo, `extra_tip`) hace lo contrario.

---

## 3. Qué dice `mathcheck.py` [código + corrida]

- **Sí modela las cuotas:** `rank` (líneas 8–16) las pone de últimas, y `rank_x` (líneas 17–20) las saca del reparto, igual que el motor (línea 52).
- **Coincide con `simulate`** [corrida]: `python mathcheck.py` en la copia sale con 0 y `cuotas_mismatches: 0` en 168 escenarios de cuotas. `mismatches: 0` en 240, `extra_to_cuota_with_interest_debt: 0`, `only_cuotas_not_smallest: 0`.
- **Nunca prueba un pago extra positivo.** Los únicos `one_time` son «sorpresa» (negativo) y 0 en los demás (líneas 84–104). Los casos de cuotas corren sin pago extra (línea 228).
- **Su modelo tiene la misma regla que el motor** [corrida, `mc_caso.py`, que usa `sim` de `mathcheck.py` sin cambiarlo]:
  - Caso A con `one_time=65000`: 3 meses (igual que la app).
  - Con los saldos después de anotarlo (Ropa 20,000, Tele 75,000): 2 meses.
  - Tres cuotas: 9 → 9 con el pago extra, y 4 con los saldos anotados.
  - G: 3 → 3, y 2 con los saldos anotados.
- **Coincide con el motor porque los dos suponen lo mismo.** Por eso no puede ver esta contradicción. No hay ningún caso que compare «lo que dice ¿Y si…?» con «lo que pasa si lo anotás».

---

## 4. Las frases, una por una

«Según el motor» = lo que calcula `simulate` (el pago extra no llega a ninguna cuota). «Si lo hacés» = lo que pasa en la app al anotarlo con su botón.
Todas las frases en ES y EN las vi en la app [app], salvo donde digo [código].

| Clave | Dónde | ES (como sale) | EN (como sale) | Según el motor | Si lo hacés |
|---|---|---|---|---|---|
| `extra_tip` | Hoy → «Anotar un pago extra» (`shExtra`, l. 2196). El select también deja marcada a Ropa | «Tu plan sugiere Ropa: con esa terminás antes.» | «Your plan suggests Ropa: with that one you finish sooner.» | **Mentira**: el plan no le manda nada a ninguna (meta `null`; `targetDebt()` cae a `rank`, l. 1537–1538) | Caso A: verdad (3 → 2). Caso C: **mentira** para «todo» (10 → 10; solo Ropa termina antes; con Tele se terminaría antes) |
| `wi_extra_spill_same` | ¿Y si…? → «Pongo un pago extra» (A con ₡45,000, ₡65,000 u ₡80,000; C con ₡50,000; G con ₡100,000) | «Con ₡40,000, Ropa queda pagada. Los otros ₡25,000 van a Tele. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | «With ₡40,000, Ropa is paid off. The other ₡25,000 goes to Tele. You pay ₡0 less in interest. The month you finish everything stays the same.» | «Queda pagada» y «van a Tele»: **mentira**. «No cambia»: verdad | «Queda pagada» y «van a»: verdad. «No cambia»: **mentira** (A 3 → 2, C 10 → 8, G 3 → 2) |
| `wi_extra_spill_n_same` | ¿Y si…?, tres cuotas, al abrir (₡300,000) | «Con ₡90,000 quedan pagadas Ropa y Tele. Los otros ₡210,000 van a Celular. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | «With ₡90,000, Ropa and Tele are paid off. The other ₡210,000 goes to Celular. You pay ₡0 less in interest. The month you finish everything stays the same.» | Igual que arriba | «No cambia»: **mentira** (9 → 4) |
| `wi_extra_spill`, `wi_extra_spill_n` | ¿Y si…?, solo con `dm > 0` | «…Los otros {rest} van a {next}. Terminás {months} antes y pagás {interest} menos de intereses.» | «…The other {rest} goes to {next}. You finish {months} sooner and pay {interest} less in interest.» | Con solo cuotas nunca salen (`dm` siempre es 0). Con tarjeta + cuotas pueden salir; los meses no cuentan la parte que «va a» la cuota [código] | Pueden quedarse cortos [código; no lo reproduje] |
| `wi_extra_paid1` + `wi_extra_gain_same` | ¿Y si…?, A con ₡40,000 | «Con ₡40,000, Ropa queda pagada. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | «With ₡40,000, Ropa is paid off. You pay ₡0 less in interest. The month you finish everything stays the same.» | «Queda pagada»: **mentira**. «No cambia»: verdad | «No cambia»: **mentira** (3 → 2) |
| `wi_extra_all` | ¿Y si…?, A con ₡300,000 | «Con ₡90,000 quedan pagadas todas tus deudas. Los otros ₡210,000 son tuyos: ponelos en tu ahorro.» | «With ₡90,000 all your debts are paid off. The other ₡210,000 is yours: put it in your savings.» | **Mentira** (el motor sigue en 3 meses), pero la frase no muestra ningún número del motor | Verdad |
| `wi_extra_how` + `wi_part` | Debajo de cada resultado de ¿Y si…? | «Si te cae esa plata, anotala en Hoy, debajo de tu próximo pago («Anotar un pago extra»), así, una vez por deuda: ₡40,000 a Ropa y ₡25,000 a Tele.» | «If that money comes in, log it on Today, under your next payment (“Log an extra payment”), once per debt: ₡40,000 to Ropa and ₡25,000 to Tele.» | Manda plata a cuotas, que el motor no hace | Funciona: es lo que hace falsa la frase de arriba |
| `wi_extra_gain_same` sola (lo que dejó D1) | ¿Y si…?, A con ₡30,000 | «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» | «You pay ₡0 less in interest. The month you finish everything stays the same.» | Verdad | Verdad si la plata no va a una cuota; si va a Ropa, 3 → 2. No dice adónde va, así que no se contradice en pantalla |
| `wi_raise_r` | ¿Y si…? → «Me entra más» (10 %, salario ₡900,000) | «Un 10% son ₡90,000 más al mes. Si la mitad va al plan (₡45,000), terminás 0 meses antes. La otra mitad es tuya.» | «10% is ₡90,000 more a month. If half goes to the plan (₡45,000), you finish 0 months sooner. The other half is yours.» | Verdad (P2 b: lo de más del mes queda libre) | Rara: invita a meter plata al plan que el plan no usa, y dice «0 meses antes». **Ojo:** H2 dice «Me entra más», pero la frase de H2 sale en «Pongo un pago extra» |
| `agui_plan` | Tu plata, aguinaldo ₡300,000, pago ₡100,000 (l. 1789, usa `targetDebt()`) | «Con ₡300,000, te sugiero: ₡150,000 a tu ahorro, ₡60,000 a Ropa, y ₡90,000 para vos. Diciembre también es para vivir.» | «With ₡300,000, I suggest: ₡150,000 to your savings, ₡60,000 to Ropa, and ₡90,000 for you. December is for living too.» | Va contra P2 b si se extiende al pago de una vez; el motor no lo haría | Verdad: Ropa queda en 0 y el plan 3 → 2 |
| `tip04` | Tu plata, consejo del día (11 oct 2026); Hoy después de un pago | «Si este mes te sobra plata, ponela en la deuda que va primero en tu plan. Así se termina antes.» | «If money is left over this month, put it on the first debt in your plan. That way it ends sooner.» | **Mentira**: con solo cuotas no hay «la que va primero» (D1 la esconde) | Si la ponés en una cuota, termina antes |
| `tip42` | Tu plata, consejo del día (18 nov 2026) | «Cuando terminés una deuda, pasá lo que pagabas a la siguiente. Así el plan avanza más rápido.» | «When you finish a debt, move what you were paying to the next one. That way the plan moves faster.» | **Mentira**: con solo cuotas el motor no pasa nada a la siguiente; `cmp_cuo_none` dice «se terminan solas» y `cuo_end_one`, «te quedan {amount} más al mes» | Si lo hacés anotando pagos extra, termina antes |
| `ct_today4_b` | Recorrido de Hoy, «4 de 4» | «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.» | «The 4 screens are below. In “Debts” you see which debt goes first and when you finish.» | **Mentira** con solo cuotas: Deudas no dice «Primero…» (revisado: no aparece «Primero» ni «First») ni cuándo terminás todo; solo «La próxima termina en noviembre» | Igual |
| `cmp_cuo_none` | Deudas, Tu plan (con solo cuotas) | «Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.» | «Your installment purchases charge no interest: they end on their own, with their installment.» | Verdad | Verdad, pero choca con `extra_tip`, `agui_plan`, `tip04`, `tip42` y `wi_extra_how`, que mandan plata a las cuotas |

---

## 5. Diagnóstico

- **No es un error de cuenta del motor contra el spec.** `simulate` hace lo que dice P2 b, y `mathcheck.py` está de acuerdo.
- **Es un error de texto:** las frases de ¿Y si…? dicen que una cuota «queda pagada» y que el resto «va a» otra cuota, y el motor no hace eso. `extra_tip`, `tip04`, `tip42` y `ct_today4_b` hablan de una deuda «primero» o «la siguiente» que, con solo cuotas, el motor no tiene. Algunas ya violaban la regla de construcción de D1.
- **Y es un hueco del modelo:** el spec no dice qué hace un pago extra de una vez con una compra a cuotas.
  - El motor (en ¿Y si…?) supone que se pierde.
  - La app, al anotarlo, supone que baja el saldo y adelanta la última cuota.
  - Con la regla 10 la app tiene que dar una sola respuesta. Hoy da dos, y ¿Y si…? las pone en la misma oración.
- **En una línea: las dos cosas.** El texto miente sea cual sea el modelo que se elija. Que el motor esté «mal» depende de lo que Wilmer decida para ese hueco.
- **Por qué las pruebas no lo vieron:**
  - `mathcheck.py` no tiene pagos extra positivos.
  - `v760b.py` (`hojas_sin_primero`, línea ~305) prueba ¿Y si…? con solo cuotas usando ₡30,000 y ₡300,000. Con Ropa + Tele, ₡30,000 no alcanza a Ropa (necesita ₡40,000) y ₡300,000 alcanza para las dos (₡90,000). **Los dos montos se saltan la rama de «van a»**, que sale entre ₡40,001 y ₡89,999.
- **Lo de la tanda 2:** no encontré el informe de esa revisión en el repo ni en `docs/respaldo-auto/`. Lo único que hay es el mensaje del commit 8f03217 («las de frases con solo compras a cuotas salieron porque la app se contradice con un pago extra a una compra a cuotas»), la memoria corta (línea 18) y el handoff de la noche (línea 14). No sé qué decían p3, p4, p5 y p7 palabra por palabra.

---

## 6. Formas de arreglarlo

En todas, primero la prueba y después el código. Según la regla 12, la prueba la escribe alguien distinto del que arregla, y se la ve fallar en v7.60.
La prueba que sirve para cualquier opción: **«lo que dice ¿Y si…? = lo que pasa si lo anotás».** Abrir ¿Y si…?, anotar cada parte con «Anotar un pago extra» y comparar el mes de fin y los intereses. Hoy falla en A con ₡65,000 (dice «no cambia», da 3 → 2). Es solo prueba: no cambia nada visible.

### Opción 1 (la recomiendo primero) · un pago extra de una vez sí puede ir a una compra a cuotas · **cambia la matemática y lo que se ve: Wilmer aprueba el spec primero**

- **Spec:** P2 b sigue valiendo solo para lo de más de cada mes. Un pago de una vez, lo que sobra después de las deudas que reciben lo de más, va a las compras a cuotas en el orden de `rank`, como ya lo recorre ¿Y si…?. Con eso baja el saldo y se adelanta la última cuota, igual que al anotarlo.
- **Motor** (`simulate`, l. 1487–1492): en el mes 1, separar el pago de una vez de la bolsa del mes. Lo que quede de ese pago, después de `order`, va a las cuotas. Lo de más del mes sigue libre. «Gasto sorpresa» (negativo) no cambia.
- **Mismo commit (regla 10):** `mathcheck.py` con el mismo cambio y casos nuevos con pago extra positivo y cuotas. Hoy no hay ninguno; tienen que fallar con el motor de hoy.
- **Textos:** ninguno nuevo. Las frases de ¿Y si…? pasan a decir la verdad: en A con ₡65,000 saldría `wi_extra_spill` con «Terminás 1 mes antes». `wi_extra_how`, `agui_plan` y `wi_extra_all` quedan coherentes.
- **Detalle para quien construya:** con un préstamo al 0 % y cuotas (`hot` = false), `rank` mezcla préstamo y cuotas. El recorrido de ¿Y si…? y el motor tienen que usar el mismo orden: primero las que reciben lo de más (`rank_x`), después las cuotas.
- **Por qué primero:**
  1. Es la única opción donde ¿Y si…?, «Anotar un pago extra», el aguinaldo y Deudas cuentan lo mismo sin textos nuevos y sin prohibir lo que la persona sí hizo.
  2. Es lo que ¿Y si…? quería desde v7.29: «anotarlo deja en cero lo que dice».
  3. No rompe el motivo de P2 b: las cuotas que faltan salen del saldo, así que «faltan N» sigue cuadrando.
  4. Es honesta: dice «terminás antes» y «₡0 menos de intereses». La hoja de «Anotar un pago extra» ya dice que guardar para lo básico también vale, y el aguinaldo ya pone el ahorro primero.
- **Lo que no arregla sola:** `tip04`, `tip42`, `ct_today4_b` y el «Tu plan sugiere» de `extra_tip` cuando la sugerida no es la que termina de última (caso C). Esos son textos (ver opción 3).

### Opción 2 · P2 b también para el pago de una vez: ninguna sugerencia manda plata a una cuota · **cambia lo que se ve y necesita textos nuevos: Wilmer aprueba el spec primero**

- ¿Y si…? recorre solo las deudas que reciben lo de más. Con solo cuotas queda «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.»
- En G, `wi_extra_all` diría «quedan pagadas todas tus deudas», y eso es mentira (quedan Ropa y Tele). Hace falta una frase nueva.
- `agui_plan` necesita una versión sin deuda (frase nueva). `extra_tip` se esconde. `tip04` y `tip42` no salen con solo cuotas.
- **Igual queda la contradicción** si la persona anota un extra a una cuota: el plan termina antes de lo que dijo ¿Y si…?. Para que sea honesta, la frase de solo cuotas tendría que decir algo como «adelantarlas no te ahorra plata». Es texto nuevo y lo decide Wilmer.
- La dejo segunda porque necesita más textos nuevos y deja dos respuestas en la app.

### Opción 3 · parche mientras Wilmer decide, sin texto nuevo ni matemática · **cambia lo que se ve (esconde frases): Wilmer lo aprueba (regla 1)**

- En ¿Y si…?, cuando el recorrido le da plata a una compra a cuotas, no mostrar la parte que viene del motor («Pagás … menos de intereses. El mes en que terminás todo no cambia.» o «Terminás … antes»). Queda «Con ₡40,000, Ropa queda pagada.» y la instrucción, que es verdad al anotarlo.
- Con solo cuotas: esconder `extra_tip`, y que `tip04` y `tip42` no salgan.
- Es la regla de construcción de D1 aplicada a lo que se le escapó, pero esconde una parte que hoy es útil en G («₡3,546 menos»).
- `ct_today4_b` no tiene una frase de repuesto: hace falta texto nuevo o esconder el paso.

---

## Visto de paso (fuera del alcance; no lo investigué a fondo)

1. **Los intereses de ¿Y si…? y los de anotarlo no coinciden, aunque no haya cuotas** [app]. Tarjeta sola ₡100,000 al 36 %, pago ₡30,000, extra ₡73,000:
   - ¿Y si…? calcula ₡3,000 de intereses: cobra el interés del mes sobre el saldo entero antes de restar el extra.
   - Al anotarlo hoy, el plan da ₡810.
   - En G, la hoja dice «₡3,546 menos» y al anotarlo son ₡5,736 menos. La diferencia es un mes de interés sobre lo que se paga de más.
   - Que sea error o no depende de cuándo llega la plata frente al corte del banco. Lo decide el spec (regla 10).
2. **¿Y si…? junta los nombres con `Intl.ListFormat`** (l. 2718 y 2720), y la regla 2 de v7.58 pide `list_and`. En inglés sale «₡40,000 to Ropa, ₡50,000 to Tele, and ₡210,000 to Celular»: lleva la coma antes de «and», que `list_and` no pone.
3. **H7 no lo reproduje:** es la frase «la más pequeña» de D2, no esta contradicción.
4. **«Gasto sorpresa» con solo cuotas:** el motor deja de pagar cuotas y lo pasa «al final». P1 c dice que una cuota de tienda sin pagar tiene multa. No lo probé.

---

## Qué comprobé en la app y qué solo leí

- **En la app (Playwright, Chromium, 390 px, ES y EN):**
  - Los casos A, A con pago ₡100,000 y aguinaldo, tres cuotas, C, G y tarjeta sola, con los botones de la app: Deudas → «¿Y si…?», los chips, el monto, Hoy → «Anotar un pago extra».
  - El motor antes y después de anotar.
  - La hoja «Tus cuotas».
  - Los consejos del 11 oct y del 18 nov.
  - El recorrido de Hoy, del 1 al 4.
  - Si Deudas dice «Primero».
  - `mathcheck.py` completo en la copia, y su `sim` en mis casos.
  - Sin errores de consola en ninguna corrida.
- **Solo en el código:** de qué líneas sale cada cosa; que `wi_extra_spill` / `_n` con `dm > 0` se quedan cortos con tarjeta + cuotas (no lo reproduje); de cuándo es cada parte (comentarios, no git).
- **Solo en documentos:** el spec, ADVERSARIO H1–H7, `para-wilmer.md` del 3 oct, el mensaje de 8f03217, la memoria corta y el handoff.
- **Independencia:** lo hizo un solo agente, sin revisión independiente (regla 12). Las comparaciones contra `mathcheck.py` usan su modelo, que no escribí yo, pero los casos sí los elegí yo.

## Archivos (en esta carpeta)

- `repro.py` → `repro-salida.json`: todos los casos, ES y EN.
- `seguir.py` → `seguir-salida.json`: anotar lo que dice ¿Y si…? (tres cuotas, G, C).
- `a40.py`, `a30.py`, `cuolista.py`, `tarjeta.py` → sus `*-salida.json`.
- `mc_caso.py` → `mc_caso-salida.json`: el modelo de `mathcheck.py` en mis casos.
- `mathcheck-salida.txt`.
- `capturas/`: 12 capturas a 390 px.
- **Para volver a correrlos:** hay que crear de nuevo la copia (`git worktree add --detach … origin/proto/v760`), porque la borré. Se corren con `CHROME=… python3 repro.py <copia>/app <esta carpeta>`.

## Cómo llegué aquí

- **Supuse** que «lo que pasa de verdad» es lo que hace la app al anotar un pago extra. Es la única forma que tiene la persona de registrarlo, y 6l S 9 lo da por bueno.
  - No sé cómo aplica una tienda tica un pago adelantado. Puede bajar las cuotas del final o cubrir las próximas; con 0 % el total da igual, pero la fecha cambia distinto. `tip17` sugiere que varía. No lo investigué.
- **Pesé más** que ¿Y si…? se contradice dentro de una misma oración que la pregunta de qué modelo es el «bueno». Por eso digo que el texto miente en cualquier caso.
- **Dudas:**
  - La opción 1 cambia lo que ¿Y si…? ofrece con solo cuotas, y Wilmer decidió D1 pensando en quitar frases. Puede preferir la 2.
  - No pude ver qué decían p3, p4, p5 y p7.
- **Sesgos posibles:**
  - Los casos los armé yo a partir de ADVERSARIO, y pueden repetir sus puntos ciegos.
  - Recomiendo la opción con menos textos nuevos. Puede pesarme la regla 7 más que la simpleza para quien lee.

**No comprobado en: iPhone, Safari, visor de claude.ai**
