# «Tu plan» en Deudas: opciones de rediseño (8 oct, versión 3)

Son maquetas: la app no cambió. Los números salen de la app v7.60 (worktree `v760` @ 46d8af1), con el reloj fijo en el 8 oct 2026. Esta versión arregla lo que encontraron dos revisiones independientes.

**No comprobado en:** iPhone, Safari, el visor de claude.ai, personas. Medí solo en Chromium.

## En corto

1. Hoy esa parte de la tarjeta elige entre 30 frases según el caso. Cada caso nuevo rompió una.
2. Propuesta: decir solo lo que calcula el motor. A dónde va lo de más y cuándo terminás, con «unos».
3. «Cuál va primero» solo cuando cambia el plan: 3 de los 10 casos. Hoy sale en 8.
4. Seis opciones: 0 la base (ya en construcción), 1 frases, 2 cajitas fijas, 3 lista, 4 hoja, 5 cajitas con flecha.
5. Recomiendo la 1: arregla lo mismo que la 2 y la 5, con menos texto nuevo y menos riesgo.
6. De paso: la regla de fechas aprobada en v7.59 da una fecha falsa si pagaste unas deudas del mes y otras no. La opción 1 necesita cambiarla (pregunta 2).

---

## Las imágenes, en orden

Todas a 390 px, con densidad 2 (780 px de ancho), y el caso (b): tarjeta + préstamo, la más pequeña primero. Muestran solo la tarjeta «Tu plan» hasta «¿Por qué este orden?». Los tres botones de abajo y «Cuánto va a cada deuda este mes» no cambian.

| Imagen | Qué mirar |
|---|---|
| `maquetas/tuplan-0.png` | La base: así queda (b), igual que hoy |
| `maquetas/tuplan-1.png` | Dos frases fijas en vez de cuatro |
| `maquetas/tuplan-2.png` | Lo mismo, en dos cajitas celestes que no se tocan |
| `maquetas/tuplan-3.png` | Una fila por deuda con su mes |
| `maquetas/tuplan-4.png` | Tarjeta corta; el orden se elige en una hoja (el paso 4) |
| `maquetas/tuplan-5.png` | Cajitas que se tocan, como en Hoy, y la hoja que abre «Terminás todo en» |
| `maquetas/tuplan-rec-g.png` | La recomendada en el caso (g): préstamo al 0 % + compras a cuotas |
| `maquetas/tuplan-rec-noche.png` | La recomendada de noche |
| `maquetas/tuplan-fecha.png` | El paso 5 de hoy: la fecha de fin cambia al pagar (pregunta 2) |

---

## Lo que encontré de paso

1. **La regla de fechas aprobada da una fecha falsa cuando unas deudas ya están pagadas este mes y otras no.**
   - La regla es la 4 de v7.59, aprobada en el cierre de v7.59 (B): «Terminás en…» corre un mes solo con el pago del mes completo. El paso 5 de v7.60 la cumple, y aun así, en el caso (c), «Revisar mi plan paso a paso» dice:
     - sin pagar: «Tarjeta queda en cero en 12 meses (septiembre de 2027)» y «Terminás todo en 14 meses (noviembre de 2027)». Correcto.
     - con la tarjeta pagada completa el 3 oct: «Tarjeta… en 11 meses (septiembre de 2027)» y «Terminás todo en 13 meses (octubre de 2027)».
     - con la tarjeta pagada a medias: «Tarjeta… en 11 meses (agosto de 2027)», que debería ser septiembre, y «Terminás todo en 13 meses (octubre de 2027)».
     - con la cuota del préstamo pagada: «Tarjeta… en 12 meses (septiembre de 2027)» y «Terminás todo en 14 meses (diciembre de 2027)».
   - **Lo correcto en los cuatro:** la tarjeta en septiembre de 2027 y todo en noviembre de 2027. Lo comprobé simulando desde el inicio del mes. La revisión lo reprodujo aparte, también con `sim()` de `mathcheck.py`.
   - **La contradicción está dentro del paso 5, no entre pantallas.**
     - Con la tarjeta pagada dice tarjeta en septiembre y todo en octubre.
     - Con el préstamo pagado, tarjeta en septiembre y todo en diciembre.
     - En los dos, la distancia entre las dos fechas cambia sin que cambie el plan.
   - **La causa:** `planEndLabel` simula desde los saldos de hoy. Vuelve a cobrar este mes el pago ya hecho de una deuda, pero no el de la otra. La corrección de un mes de la regla solo mira la última deuda.
   - **Por qué las pruebas no lo vieron:** `mathcheck.py` (los casos `fin_cases`) marca la deuda «pagada» sin bajar su saldo, así que no puede ver ese cobro doble.
   - Pasa igual en v7.59.1: viene del commit 3ec2537. No miré el paso 2.
   - **No es un arreglo sin decisión:** cambia una regla que aprobaste. Es la pregunta 2, con su foto (`maquetas/tuplan-fecha.png`).
   - **No es el mismo error:** en Deudas, «Queda en cero en unos 12 meses» pasa a 11 cuando pagás la tarjeta. Es la cuenta de pagos que faltan, como la de `debtEndLabel` en el paso 5, no una fecha que se corre.
   - Evidencia: `verificacion/datos/fechas-al-pagar.txt`.
2. **(f) ya está resuelto.** El cierre de v7.60 (punto 1) decidió «Pagás {budget} al mes: justo lo necesario.» (`plan_budget_min_cuo`).
3. **«Cuál va primero» casi nunca cambia el plan.** En (a), (d), (g), (h) e (i), tocar el otro botón no cambia el plan.
   - En (a), (g) e (i) no cambia nada.
   - En (d) y (h) cambian las palabras. «Primero Tarjeta BAC, la única que cobra intereses» pasa a «Primero Tarjeta BAC, la más cara (36% al año): la que cobra más intereses por cada colón que debés».
   - En (h) además muestra el 20 % supuesto como si fuera dato: «la más cara (20% al año)». La regla 1 de v7.58 dice que eso no se dice.
4. **Paso 4, caso (j): confirmado.** Dice «Es la que cobra más intereses (36 % al año)» con otra tarjeta también al 36 %. En `wizWhy`, la rama de la más cara no mira el empate. Lo arregla la sesión principal aparte.
5. **El recorrido promete «el mes en que terminás»** (`ct_debts1_b`). La tarjeta de hoy no lo dice en ningún caso.
6. Menor: «Eso de más va a una sola deuda a la vez» no es exacta el mes en que la primera queda en cero. Ese mes, lo de más se reparte entre dos.

---

## Los diez casos

Los datos los inventé, con tasas dentro del tope legal. Todo lo demás lo calculó la app.

| Caso | Deudas | Pago al mes | Lo que da el motor |
|---|---|---|---|
| (a) | Tarjeta BAC ₡620,000 al 36 %, mínimo ₡31,000 | ₡60,000 | Todo en 13 meses (octubre de 2027) |
| (b) | Tarjeta ₡900,000 al 36 % (mín. ₡45,000) + Préstamo ₡450,000 al 18 % (cuota ₡25,000); la más pequeña primero | ₡120,000 | Lo de más a Préstamo, en cero en 7 meses (abril de 2027). Todo en 14 (noviembre de 2027) |
| (c) | Lo mismo, la más cara primero | ₡120,000 | Lo de más a Tarjeta, 12 meses (septiembre de 2027). Todo en 14. Ahorra ₡46,940 |
| (d) | Tarjeta BAC + Ropa ₡60,000 (cuota ₡20,000) + Tele ₡100,000 (cuota ₡50,000) | ₡150,000 | Lo de más a Tarjeta BAC. Tele 2 meses, Ropa 3, todo 6 (marzo de 2027) |
| (e) | Solo Ropa y Tele | ₡100,000 | Lo de más no va a ninguna. Todo en 3 meses (diciembre de 2026) |
| (f) | Solo Ropa y Tele | ₡70,000 | Igual: 3 meses |
| (g) | Préstamo al 0 % ₡500,000 (cuota ₡25,000) + Ropa y Tele | ₡150,000 | Lo de más a Préstamo. Todo en 5 meses (febrero de 2027) |
| (h) | «Faltan de anotar» (20 % supuesto) + Ropa y Tele. La bienvenida decía ₡400,000; la app la deja en ₡240,000 (menos las dos compras) | ₡140,000 | Lo de más a «Faltan de anotar». Todo en 3 meses (diciembre de 2026) |
| (i) | Lo de (b) | ₡60,000 | No alcanza: faltan ₡10,000 |
| (j) | Tarjeta BAC ₡620,000 y Tarjeta BN ₡400,000, las dos al 36 %, + Préstamo ₡300,000 al 18 %; la más cara primero | ₡120,000 | Lo de más a Tarjeta BN, 7 meses (abril de 2027). Todo en 14. Ahorra ₡32,602 |

**Piezas que se repiten:**
- **[botones]**: «CUÁL VA PRIMERO» + «La más pequeña primero» / «La más cara primero». EN: «WHICH GOES FIRST» + «Smallest first» / «Most expensive first».
- **[puerta]**: «¿Por qué este orden? ›». EN: «Why this order? ›».
- **[cuotas]**: «Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.» EN: «Your installment purchases charge no interest: they end on their own, with their installment.»
- **[ahorro]**: «Si pagás primero la más cara, pagás **₡46,940** menos de intereses en total.» EN: «If you pay the most expensive first, you pay **₡46,940** less interest in total.» En (j), ₡32,602.
- **[aviso]** (caso i): «Pagás ₡60,000 al mes, pero tus pagos suman ₡70,000. Faltan ₡10,000 para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte.» EN: «You pay ₡60,000 a month, but your payments add up to ₡70,000. ₡10,000 short of covering them. Tap “Change my payment”, or talk to your bank before you fall behind.»

---

## Reglas comunes de las opciones 1 a 5

1. **Aviso**, como en la base:
   - si no alcanza (`plan_budget_short`, y sus variantes de una deuda);
   - si los intereses se comen el pago (`plan_under`);
   - si es justo lo necesario: `plan_budget_min`, o `plan_budget_min_cuo` con solo compras a cuotas (ya decidido).
2. **«Lo de más va a {name}»**: la deuda a la que el motor manda lo de más este mes, con los saldos del inicio del mes. Es el `target` de `monthSplit(monthStart())`, el mismo plan del que sale «Cuánto va a cada deuda». Si esa ya quedó en cero este mes, la que sigue en ese plan.
   - **No usar `targetDebt()` tal cual.** Con solo compras a cuotas devuelve la más pequeña («Ropa» en (e) y (f)), y el motor no le manda nada (P2 b). Con el pago corto, (i), devuelve «Préstamo» y el motor, nada.
   - Sale solo si lo de más es mayor que 0 y hay más de una deuda. **Con solo compras a cuotas no sale**, porque el motor no tiene meta.
   - **No cambia al pagar.** En (c) da «Tarjeta» sin pago, con la tarjeta pagada completa el 3 oct, con la tarjeta pagada a medias (P6) y con el préstamo pagado. Evidencia: `verificacion/datos/meta-motor.txt`.
   - Sacarla de las filas de «Cuánto va…» que llevan «+», como proponía la versión 1, falla con la tarjeta pagada completa y con la pagada a medias: la fila pagada dice «pagado el 3» sin «+», y la de a medias tampoco lleva «+».
   - Si ese mes lo de más termina la meta y sobra, nombra las dos: «Tarjeta y Préstamo». Salen del plan con los saldos del inicio del mes (`monthSplit(monthStart())`).
   - Evidencia del «+»: `verificacion/datos/meta-al-pagar.txt`.
3. **Fechas**: salen de una simulación con los saldos del inicio del mes. La fecha no se mueve cuando pagás lo planeado; lo que baja es la cuenta de meses que faltan. **Esto cambia la regla 4 de v7.59:** pide tu sí (pregunta 2) y cambiar el spec, `mathcheck.py` y su prueba. Van siempre con **«unos»**: puede haber tasas supuestas («No la sé», el 20 % de «Faltan de anotar»). Hoy la tarjeta también dice «unos».
4. **[cuotas]** si hay compras a cuotas con saldo.
5. **[botones] + [ahorro] + [puerta]** solo si los dos órdenes dan un plan distinto, en fechas o en intereses.

---

## 0 · La base (ya en construcción)

No es una opción: es v7.60 más lo decidido en el cierre de v7.60 (puntos 1, 2 y 4). Las demás se comparan contra esta.

**Qué cambia contra hoy:** solo (e), (f) y (g).
- **(e)** «Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.» [cuotas]. Sin «Primero…», sin botones, sin puerta.
  EN: «You pay ₡100,000 a month: ₡30,000 more than your payments.» [cuotas]
- **(f)** «Pagás ₡70,000 al mes: justo lo necesario.» [cuotas]
  EN: «You pay ₡70,000 a month: just what is needed.» [cuotas]
- **(g)** «Pagás ₡150,000 al mes: ₡55,000 más que tus pagos. Eso de más va a una sola deuda a la vez.» «Primero Préstamo. Ninguna cobra intereses.» [botones] [cuotas] [puerta]
  EN: «…What you add on top goes to one debt at a time.» «First Préstamo. None charge interest.» [buttons] [cuotas] [door]

**Igual que hoy** (texto exacto en `verificacion/datos/casos-v760.json`):
- **(a)** «Pagás ₡60,000 al mes: ₡29,000 más que tu mínimo. Eso de más baja tu deuda más rápido.» «Tarjeta BAC queda en cero en unos 13 meses.» [botones] [puerta]
  EN: «You pay ₡60,000 a month: ₡29,000 more than your minimum payment. What you add on top pays your debt down faster.» «Tarjeta BAC reaches zero in about 13 months.»
- **(b)** «Pagás ₡120,000 al mes: ₡50,000 más que tus pagos. Eso de más va a una sola deuda a la vez.» «Primero Préstamo, la más pequeña. Queda en cero en unos 7 meses y libera ₡75,000 al mes para Tarjeta.» [botones] [ahorro] «La primera en quedar en cero: si pagás primero la más pequeña, Préstamo en 7 meses. Si pagás primero la más cara, Tarjeta en 12 meses.» [puerta]
  EN: «…What you add on top goes to one debt at a time.» «First Préstamo, the smallest. It reaches zero in about 7 months and frees ₡75,000 a month for Tarjeta.» [savings] «First to reach zero: if you pay the smallest first, Préstamo in 7 months. If you pay the most expensive first, Tarjeta in 12 months.»
- **(c)** Como (b), pero: «Primero Tarjeta, la más cara (36% al año): la que cobra más intereses por cada colón que debés.»
  EN: «First Tarjeta, the most expensive (36% a year): the one that charges the most interest per colón you owe.»
- **(d)** «…₡49,000 más que tus pagos. Eso de más va a una sola deuda a la vez.» «Primero Tarjeta BAC, la única que cobra intereses. Queda en cero en unos 6 meses.» [botones] «Con tus deudas, los dos órdenes dan lo mismo: lo de más va a Tarjeta BAC hasta que quede en cero, y tus compras a cuotas se terminan solas, con su cuota.» [puerta]
  EN: «First Tarjeta BAC, the only one that charges interest. It reaches zero in about 6 months.» «With your debts both orders come out the same: what you add on top goes to Tarjeta BAC until it reaches zero, and your installment purchases end on their own, with their installment.»
- **(h)** Como (d), con ₡140,000, ₡46,000, «Faltan de anotar» y «unos 3 meses».
- **(i)** [aviso] [botones] [puerta]
- **(j)** «…₡49,000 más que tus pagos…» «Primero Tarjeta BN, una de las más caras (36% al año).» [botones] [ahorro ₡32,602] «La primera en quedar en cero: … Préstamo en 5 meses … Tarjeta BN en 7 meses.» [puerta]
  EN: «First Tarjeta BN, one of the most expensive (36% a year).»

**Frases que se eligen por caso:** 30, con más de 20 condiciones anidadas.
**Texto nuevo para aprobar:** ninguno. `plan_cuo_zero` cambiado y `plan_budget_min_cuo` ya están decididos.
**Lo que sigue mal:**
- los hallazgos 3, 5 y 6;
- la deriva de «unos 12 meses» al pagar;
- y el patrón de fondo: el próximo caso raro puede romper otra frase.

---

## 1 · Lo que hace el plan  ← recomendada

**Idea:** dos frases fijas, con las reglas comunes. Sin el porqué.

- **(a)** «Terminás todo en unos 13 meses (octubre de 2027).»
  EN: «Everything is paid in about 13 months (October 2027).»
- **(b)** «Lo de más va a **Préstamo**. Terminás todo en unos 14 meses (noviembre de 2027).» [botones] [ahorro] [puerta]
  EN: «What you add on top goes to **Préstamo**. Everything is paid in about 14 months (November 2027).» [buttons] [savings] [door]
- **(c)** «Lo de más va a **Tarjeta**. Terminás todo en unos 14 meses (noviembre de 2027).» [botones] [ahorro] [puerta]
  EN: «What you add on top goes to **Tarjeta**. Everything is paid in about 14 months (November 2027).»
- **(d)** «Lo de más va a **Tarjeta BAC**. Terminás todo en unos 6 meses (marzo de 2027).» [cuotas]
  EN: «What you add on top goes to **Tarjeta BAC**. Everything is paid in about 6 months (March 2027).» [cuotas]
- **(e)** «Terminás todo en unos 3 meses (diciembre de 2026).» [cuotas]
  EN: «Everything is paid in about 3 months (December 2026).» [cuotas]
- **(f)** «Pagás ₡70,000 al mes: justo lo necesario.» y lo de (e).
  EN: «You pay ₡70,000 a month: just what is needed.» and (e).
- **(g)** «Lo de más va a **Préstamo**. Terminás todo en unos 5 meses (febrero de 2027).» [cuotas]
  EN: «What you add on top goes to **Préstamo**. Everything is paid in about 5 months (February 2027).» [cuotas]
- **(h)** «Lo de más va a **Faltan de anotar**. Terminás todo en unos 3 meses (diciembre de 2026).» [cuotas]
  EN: «What you add on top goes to **Faltan de anotar**. Everything is paid in about 3 months (December 2026).» [cuotas]
- **(i)** [aviso], sin botones ni puerta.
- **(j)** «Lo de más va a **Tarjeta BN**. Terminás todo en unos 14 meses (noviembre de 2027).» [botones] [ahorro ₡32,602] [puerta]
  EN: «What you add on top goes to **Tarjeta BN**. Everything is paid in about 14 months (November 2027).»

**Frases que se eligen por caso:** 13: 7 avisos, 2 nuevas, [cuotas] y 3 de ahorro. Se van 19 claves que solo usa esta tarjeta.
**Texto nuevo (2):**
- `plan_more_to`: «Lo de más va a <strong>{name}</strong>.» / «What you add on top goes to <strong>{name}</strong>.»
- `plan_end_about`: «Terminás todo en unos {m}.» / «Everything is paid in about {m}.» (como `wz_all` del paso 5, con «unos»).

**Se gana:**
- No hay porqué armado por casos. Los errores de (e), (g), (d) y (h) ya no pueden salir aquí.
- Sale el mes de fin, que el recorrido promete.
- Las fechas no saltan al pagar.

**Se pierde:**
- El porqué en la tarjeta. Cuando importa, lo dice el botón marcado.
- «libera ₡75,000 al mes para Tarjeta».
- «La primera en quedar en cero…». Tocando el otro botón se ve el cambio.

**Riesgo: medio-bajo.**
- Todo vive en `vDebts`; la matemática del motor no cambia.
- **Depende de la regla nueva de fechas (pregunta 2).** Con la regla de hoy, la fecha de Deudas cambiaría al pagar, como la del paso 5. Hay que cambiar los dos juntos, con el spec, `mathcheck.py` y su prueba.
- 18 pruebas de v7.60 leen estas frases o `#planOrder` (algunas por el paso 4). Contadas con `grep -rlE "planOrder|Primero [A-Z{]|una sola deuda a la vez|los dos órdenes|Cuál va primero|plan_snow|plan_aval|plan_first_only|plan_cuo|cmp_" pruebas --include=*.py` en el worktree `v760`; en v7.59.1 son 16.
- El paso 2 del recorrido de Deudas apunta a `#planOrder`.

**Encaja:** con «menos palabras» (Wilmer, 3 oct, ESTADO §7). Sin cajitas.

---

## 2 · Cajitas fijas

**Idea:** lo de la 1 en dos cajitas celestes, en una columna, que no se tocan.

En una columna porque dentro de la tarjeta, a 390, cada mitad deja unos 119 px de texto: «Terminás todo en» y «unos 14 meses» se partían.

**Qué dice** (rótulo · valor · línea de abajo). A = «Lo de más va a», B = «Terminás todo en»:
- **(a)** solo B: «unos 13 meses · octubre de 2027»
- **(b)** A: «Préstamo · en cero en unos 7 meses». B: «unos 14 meses · noviembre de 2027». [botones] [ahorro] [puerta]
- **(c)** A: «Tarjeta · en cero en unos 12 meses». B: igual que (b). [botones] [ahorro] [puerta]
- **(d)** A: «Tarjeta BAC · en cero en unos 6 meses». B: «unos 6 meses · marzo de 2027». [cuotas]
- **(e)** y **(f)** solo B: «unos 3 meses · diciembre de 2026». [cuotas]; en (f), además, el aviso de justo lo necesario.
- **(g)** A: «Préstamo · en cero en unos 5 meses». B: «unos 5 meses · febrero de 2027». [cuotas]
- **(h)** A: «Faltan de anotar · en cero en unos 3 meses». B: «unos 3 meses · diciembre de 2026». [cuotas]
- **(i)** [aviso]
- **(j)** A: «Tarjeta BN · en cero en unos 7 meses». B: «unos 14 meses · noviembre de 2027». [botones] [ahorro ₡32,602] [puerta]
- EN: A «What you add on top goes to · X · at zero in about N months». B «Everything is paid in · about N months · Month YYYY». Mismas palabras que el paso 5.

**Frases que se eligen por caso:** 11, más **4 rótulos nuevos**. En total son más textos que la 1.
**Texto nuevo (4):**
- `plan_c_to` «Lo de más va a» / «What you add on top goes to»
- `plan_c_zero` «en cero en unos {m}» / «at zero in about {m}»
- `plan_c_end` «Terminás todo en» / «Everything is paid in»
- `plan_c_about` «unos {m}» / «about {m}»

**Contra la 1:** dice lo mismo. La diferencia es CSS y gusto. Suma la fecha de la meta («en cero en unos 7 meses»), que la 1 no dice.
**Riesgo: medio.** Lo de la 1 más CSS nuevo. Hay que correr `margenestest` y `botonestest` en los dos idiomas. Un nombre largo ocupa 3 líneas, sin cortarse.
**Encaja, con dos choques:**
- LENGUAJE.md (borrador del otro chat con decisiones de Wilmer; no es el spec), punto 18: las cajitas van celestes en las hojas y blancas en las pestañas. Deudas es pestaña: **celeste aquí no está decidido**.
- Punto 2: las cajitas se tocan y llevan «›». Estas no.

---

## 3 · Cuándo queda en cero cada una

**Idea:** una fila por deuda, en el orden en que quedan en cero, con su mes. La meta del mes dice «recibe lo de más».

- No es una pastilla, porque se confundía con las pastillas «Ya pagué», que sí se tocan.
- Cada fila abre su deuda («›»).

**Qué dice** (nombre · línea de abajo):
- **(a)** Tarjeta BAC · en unos 13 meses (octubre de 2027) · recibe lo de más
- **(b)** Préstamo · en unos 7 meses (abril de 2027) · recibe lo de más / Tarjeta · en unos 14 meses (noviembre de 2027). [botones] [ahorro] [puerta]
- **(c)** Tarjeta · en unos 12 meses (septiembre de 2027) · recibe lo de más / Préstamo · en unos 14 meses (noviembre de 2027). [botones] [ahorro] [puerta]
- **(d)** Tele · en unos 2 meses (noviembre de 2026) / Ropa · en unos 3 meses (diciembre de 2026) / Tarjeta BAC · en unos 6 meses (marzo de 2027) · recibe lo de más. [cuotas]
- **(e)** y **(f)** Tele · noviembre de 2026 / Ropa · diciembre de 2026 (con «en unos N meses»). [cuotas]
- **(g)** Tele / Ropa / Préstamo · en unos 5 meses (febrero de 2027) · recibe lo de más. [cuotas]
- **(h)** Tele / Ropa · diciembre de 2026 / Faltan de anotar · en unos 3 meses (diciembre de 2026) · recibe lo de más. [cuotas]
- **(i)** [aviso]
- **(j)** Tarjeta BN · en unos 7 meses (abril de 2027) · recibe lo de más / Tarjeta BAC · en unos 13 meses (octubre de 2027) / Préstamo · en unos 14 meses (noviembre de 2027). [botones] [ahorro ₡32,602] [puerta]
- EN: «When each one reaches zero»; «in about N months (Month YYYY)»; «gets what you add on top».

**Frases que se eligen por caso:** 11. **Texto nuevo (3):** `plan_zero_h` «Cuándo queda en cero cada una» / «When each one reaches zero»; `plan_zero_row` «en unos {m}» / «in about {m}»; `plan_gets_more` «recibe lo de más» / «gets what you add on top».
**Se gana:** responde la confusión de (e) y (g) sin la palabra «primero». Se ve que Tele termina antes.
**Se pierde:** lo de la 1. Crece con cada deuda (6 deudas son 6 filas) y repite deudas del carrusel y de «Cuánto va…».
**Riesgo: medio.** Las fechas por deuda salen de la misma simulación del inicio del mes. En (d), (e), (g) y (h), sin pagos, coinciden con «La próxima termina en noviembre» de las compras a cuotas (`verificacion/datos/cuotas-fechas.txt`). No lo medí con pagos ni contra el `.ics`.
**Encaja:** filas con flechitas alineadas en 347 (LENGUAJE 11).

---

## 4 · Tarjeta corta, el orden en una hoja

**Idea:** la tarjeta dice lo de la 1. «Cuál va primero» sale de la tarjeta. Si los dos órdenes dan algo distinto, «¿Por qué este orden? ›» abre una hoja con el paso 4: sus textos de hoy y sus dos botones.

**Tarjeta:** igual que la 1, sin [botones] ni [ahorro]. [puerta] solo en (b), (c) y (j).
**Hoja:**
- **(b)** «Tu plan empieza por Préstamo» / «Es la más pequeña: la ves en cero en 7 meses. Empezar por la más cara te ahorraría ₡46,940 de intereses, menos de una semana de tu trabajo.» / [Por Préstamo] [Por Tarjeta] / «¿Cuál me conviene? ›»
  EN: «Your plan starts with Préstamo» / «It is the smallest: you see it at zero in 7 months. Starting with the most expensive would save you ₡46,940 in interest, less than a week of your work.» / [Start with Préstamo] [Start with Tarjeta]
- **(c)** «Tu plan empieza por Tarjeta» / «Es la que cobra más intereses (36 % al año). Te ahorra ₡46,940 de intereses frente a empezar por la más pequeña.»
  EN: «It charges the most interest (36% a year). It saves you ₡46,940 in interest compared with starting with the smallest.»
- **(j)** Hoy dice algo falso (hallazgo 4). Esta opción hereda ese error hasta que se arregle.

**Frases por caso en la tarjeta:** 10. La hoja usa unas 50 del paso 4, que ya existen.
**Texto nuevo:** los 2 de la 1.
**Se gana:** la tarjeta más corta. Un solo vocabulario para elegir: hoy el paso 4 dice «Por Préstamo» y Deudas dice «La más pequeña primero».
**Se pierde:** cambiar el orden pasa de un toque a dos. El ahorro deja de verse en la tarjeta.
**Riesgo: alto.** Hay que abrir el paso 4 como hoja: sacar su cálculo a una función común, y cuidar atrás e historial (6e7 A, 6l L).
**Encaja:** «¿Por qué este orden? ›» es la fila-puerta de siempre (F4). El vocabulario del paso 4 (D5) también aparecería en Deudas.

---

## 5 · Cajitas con flecha

**Idea:** las cajitas de la 2 con el patrón de Hoy (LENGUAJE 2): se tocan y llevan «›».
- **A** («Lo de más va a») abre la hoja de esa deuda (ya existe).
- **B** («Terminás todo en») abre una hoja nueva con la lista de la 3.

La tarjeta no crece con 6 deudas.

**Qué dice:** la tarjeta, lo mismo que la 2. La hoja, lo mismo que la lista de la 3, con título «Cuándo queda en cero cada una».
**Frases que se eligen por caso:** 11. **Texto nuevo (7):** los 4 de la 2 y los 3 de la 3.
**Se gana:** une la 2 y la 3. Sigue el patrón de cajitas que se tocan.
**Se pierde:** lo de la 1. El detalle por deuda queda a un toque.
**Riesgo: medio-alto.** Hoja nueva, cajitas tocables y lo de la 3.
**Color:** en la maqueta van blancas con borde, porque en las pestañas las cajitas van blancas. Es la «caja 1» que viste en N y no elegiste para las hojas. Va en la pregunta 4.

---

## Comparación

| | 0 Base | 1 Frases | 2 Cajitas fijas | 3 Lista | 4 Hoja | 5 Cajitas con flecha |
|---|---|---|---|---|---|---|
| Frases que se eligen por caso | 30 | 13 | 11 | 11 | 10 + paso 4 | 11 |
| Texto nuevo para aprobar | 0 | 2 | 4 | 3 | 2 | 7 |
| «Cuál va primero» sale en | 8 de 10 | 3 | 3 | 3 | en la hoja, 3 | 3 |
| Dice el mes de fin, sin saltar al pagar (con la regla de la pregunta 2) | no | sí | sí | sí | sí | sí |
| Alto en (b) a 390, sin los 3 botones | 807 | 626 | 760 | 741 | 422 + hoja | 764 + hoja |
| Riesgo | en construcción | medio-bajo | medio | medio | alto | medio-alto |

**Sobre los altos:**
- Hoy, en la app, la tarjeta entera mide 1,273 px en (g) y 1,309 en (b), porque «Cuánto va…» va adentro.
- Partirla en dos tarjetas está solo en la maqueta N (LENGUAJE 25). No está en el spec ni en la app.

No doy horas: no planeé ninguna contra el código.

---

## Recomendada: la 1

**Por qué:**
1. Ataca la causa: solo lo que calcula el motor, sin porqués armados por casos.
2. Arregla lo mismo que la 2 y la 5, con 2 textos nuevos en vez de 4 o 7.
3. No abre preguntas de diseño que no decidiste (color, cajitas que no se tocan).
4. Depende de la pregunta 2: sin la regla nueva de fechas, la 1 mostraría en Deudas la misma fecha que se mueve al pagar.

**Dudas:**
- No sé si «Lo de más va a» se entiende sin el porqué. Eso lo dicen 5 personas, no yo.
- El botón «La más pequeña primero» puede chocar cuando la más pequeña es una compra a cuotas o «Faltan de anotar». [cuotas] lo explica en el primer caso; en el segundo, nada. Hoy pasa igual.
- Si te gustan las cajitas, la 5 es la que sigue tu patrón. Se puede construir después, encima de la 1, sin cambiar sus reglas.

---

## Preguntas para Wilmer

1. **¿Qué rediseño construimos después de la base?**
   a) ninguno; b) la 1, dos frases fijas; c) la 5, cajitas que se tocan; d) la 3, una fila por deuda.
   Las opciones 1 a 5 esconden «Cuál va primero» cuando no cambia el plan.
   **Recomiendo b.**
   Fotos: `tuplan-0.png` a `tuplan-5.png`.
2. **Cuando pagás lo planeado, ¿la fecha de fin se queda quieta?**
   Hoy, si pagaste la tarjeta este mes y el préstamo todavía no, «Revisar mi plan» dice que terminás en octubre de 2027. Antes de pagar decía noviembre, y lo cierto es noviembre. Pasa por la regla de fechas que aprobaste en v7.59.
   a) Sí: la fecha sale de cómo estaban tus deudas el primero del mes. No se mueve al pagar lo planeado; lo que baja es la cuenta de meses que faltan. Pide cambiar el spec, `mathcheck.py` y su prueba.
   b) No: dejar la regla como está.
   **Recomiendo a.** La opción 1 la necesita.
   Foto: `tuplan-fecha.png`.
3. **¿Cómo se dice la fecha de fin en Deudas?**
   a) «Terminás todo en unos 14 meses (noviembre de 2027).»
   b) sin el mes: «Terminás todo en unos 14 meses.»
   c) la a, y además «Supuse un 20 % de interés…» cuando hay una tasa que no diste. Ese texto ya existe, pero dice «cambiala en Deudas», raro estando en Deudas.
   **Recomiendo a.** El «unos» avisa que es aproximada.
   Fotos: `tuplan-1.png` y `tuplan-rec-g.png`.
4. **Si van cajitas (opción 2 o 5), ¿de qué color dentro de la tarjeta?**
   a) blancas con borde: en las pestañas las cajitas van blancas, y esta tarjeta está en una pestaña;
   b) celestes, como en las hojas que suben desde abajo.
   **Recomiendo a.**
   Fotos: `tuplan-5.png` (blancas) y `tuplan-2.png` (celestes).

---

## Cómo llegué aquí

**Supuestos:**
- La base es lo decidido en el cierre de v7.60.
- Las maquetas siguen N: dos tarjetas.
- Los datos de los casos los inventé; los resultados son de la app v7.60.

**Qué pesé más:**
- Menos frases que se eligen por caso.
- Que nada salte al pagar.
- Lo que Wilmer ya decidió.

**Lo que corregí en la versión 3:**
- Llamé «arreglo sin decisión» a algo que cambia una regla aprobada. Ahora es la pregunta 2.
- Confundí la cuenta de pagos que faltan con el error de fechas.
- La regla de «Lo de más va a» usaba `targetDebt()`, que nombra una compra a cuotas cuando no debe.
- (h) decía ₡400,000; la app usa ₡240,000.

**Lo que corregí en la versión 2:**
- «Lo de más va a» salía de las filas y fallaba al pagar.
- La fecha del paso 5 saltaba.
- Llamé «tu lenguaje» a cosas que LENGUAJE no decide para Deudas.
- Los altos no aclaraban la tarjeta partida.
- «De 29 a 10» estaba inflado.
- Faltaba la 5.

**Dudas:** las de la recomendada. Además, la 3 es la que mejor responde a «primero», pero crece con cada deuda.

**Sesgos:**
- Hice y medí las opciones yo.
- Dos revisiones independientes: la primera encontró 10 cosas y la segunda 3, y las arreglé. Esta versión 3 no tuvo tercera revisión.
- Tiendo a «menos texto». Puedo subestimar cuánto ayuda el porqué a quien no sabe de finanzas.
- Ninguna persona vio esto.

**Cómo comprobé:**
- Un guion mide 60 capturas: las de entrega y, para revisión, de noche, en inglés y con nombre largo, a 390 y 320 px.
- Revisa que nada se salga de pantalla, que ningún texto se corte, que la letra sea de 14 px o más y que nada quede escondido.
- Lo vi fallar a propósito y una vez de verdad, con la hoja de la 4 escondida en la versión 1.
- Resultado: 60 sin problemas.
- Miré cada imagen de entrega.
- Contraste del texto nuevo: gris sobre celeste 5,49 y 6,86; gris sobre blanco 6,59 y 9,00; la flecha 6,94 y 8,08 (día y noche).
- Los datos los corrí dos veces, contra la v7.60 del worktree `beta-prueba` (f5db83f, que después volvió a v7.59.1) y contra el worktree `v760`. Dieron iguales.

**Skills que revisé:** ninguno aplicaba.
- `artifact-design`: no hay artefacto que publicar.
- `dataviz`: no hay gráficos.
- `docs`: el entregable es un `.md` pedido, no un documento compartido.
- `theme-factory`: los colores son los tokens de la app.
- `artifact-diagramming`: no hay diagrama.

---

## Fuentes

| Fuente | Qué saqué | Peso |
|---|---|---|
| App v7.60 (`v760` @ 46d8af1), corrida con Playwright | Textos de hoy, números del motor, paso 4 y paso 5 al pagar, `targetDebt`, `planEndLabel`, `monthStart` | Alta: medida |
| Spec, «Decidido en el cierre de v7.60» (commit c109370) | La base: `plan_budget_min_cuo`, «Primero {name}. Ninguna cobra intereses.», sin «¿Por qué este orden?» con solo cuotas | Alta: decisión de Wilmer |
| Spec 6l A, J, S, T y los cierres de v7.57 y v7.59 | P2 b, D1 dinámico, regla 11, W5, reglas de v7.58 | Alta |
| `docs/ESTADO.md` §7 y 7b | «Menos palabras» (3 oct); reglas de dos idiomas y de estimaciones | Alta |
| `LENGUAJE.md` (rama `investigacion-finerd`) | Puntos 2, 11, 18, 19 y 25 con palabras de Wilmer | Media: borrador de otro chat, no el spec; 19 vale para hojas, bienvenida y Armá tu plan |
| `maquetas/N/NOTAS.md` e `imagenes/n-deudas.jpg` | Deudas en dos tarjetas; caja con borde sin respuesta | Media: maqueta |
| `F3-pantallas.md` y su escéptico | NN/g: cajitas para pocas cifras distintas, lista para comparar | Media |
| Guiones de la revisión (`rev1/h7.py`, `h3.py`, `alto.py`, `p4.py`) | Los casos de pago, el cambio de palabras en (d) y (h), los altos de hoy, el paso 4 | Alta: los corrí |
| Segunda revisión (`rev2/`) y spec, regla 4 de v7.59 (línea ~1210) | Que el error de fechas viene de una regla aprobada; `mathcheck.py` (`fin_cases`) no puede verlo | Alta: lo reproduje en pantalla |
| Fotos `fotos760/` 1 y 2 | Los dos errores de hoy. La 3 es de «Ya pagué» y no aplica | Alta |

---

## Archivos

- `OPCIONES.md`: este documento.
- `maquetas/`: `tuplan-0.png` … `tuplan-5.png`, `tuplan-rec-g.png`, `tuplan-rec-noche.png` y `tuplan-fecha.png`.
- `verificacion/capturas/`: 60 capturas y `revision.json`.
- `verificacion/datos/`: `casos-v760.json`, `fechas-v760.json`, `meta-al-pagar.txt`, `fechas-al-pagar.txt`, `paso4-v760.txt`, `cuotas-fechas.txt` y `meta-motor.txt`. `verificacion/fecha/`: los recortes del paso 5.
- `html/` y `guiones/`: `casos.py`, `fechas.py`, `meta.py`, `estable.py`, `cuo.py`, `meta2.py`, `fotofecha.py`, `paso4.py`, `borde.py`, `maquetas.py` y `capturar.py`.
