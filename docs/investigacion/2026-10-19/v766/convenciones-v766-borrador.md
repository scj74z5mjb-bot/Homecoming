# Convenciones de cálculo de la v7.66 «Tu mes» (borrador, 19 oct)

**Qué es:** la regla de cada número que la v7.66 muestra. Es texto para el spec. No toca la app, las pruebas ni el spec.
**Base leída:** rama `proto/v764`, commit `f4a47a6`, caché `homecoming-v7.64` (`app/sw.js:2`). Todas las líneas `index.html:N` son de esa copia (`…/scratchpad/w764/app/index.html`). La v7.65 todavía no está construida (su borrador: `docs/investigacion/2026-10-19/v765/spec-v765-borrador.md`); cuando entre, las líneas se corren.
**Qué entra en la v7.66** (spec, «Orden de construcción», l. 2170): «Por día» (S1b, P34), la hoja «Lo que te llega al mes» (H1 con PF5), «¿Ya pagaste?» (antes v7.68) y las horas (U6, antes v7.69). Juntas por decisión de Wilmer: 14 oct, 6:21 p. m. CR, «todo lo recomendado» (`docs/tablero/llegar-al-30.md` de `claude/tablero`, filas 6, 7 y 10; aviso T059).

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[decide Wilmer]**: con opciones A/B/C y una recomendada. Regla de las 24 horas (Wilmer, 14 oct, «La regla de las 24 horas: sí», mismo archivo): si una tarjeta pasa 24 horas sin respuesta, va la recomendada y se le avisa.
- **inferido**: lo deduzco de leer código o documentos; no lo corrí ni lo dijo nadie.

**Ojo con el archivo del tablero:** el encargo nombra `docs/tablero/llegar-al-30-2026-10-14.md`. En `origin/claude/tablero` ese archivo no existe; el que existe es `docs/tablero/llegar-al-30.md` (commit `589cddf`), con la decisión de las 6:21 p. m. Leí ese.

---

## 0. Lo que no cambia

- **El motor:** `simulate` (`index.html:1633`), `plan` (`:1664`), `monthSplit` (`:1689`) y `targetDebt` (`:1707`) no se tocan. `pruebas/mathcheck.py` sigue verde sin cambios.
- **La cuenta del mes:** `monthParts` (`:1755–1757`) y `freeCash` (`:1758`) no cambian. Cada parte se redondea como `money()` y «lo que te queda» es `ingreso − lo básico − deudas − ahorro − gastos del año` (spec l. 980–983, 6l R, «La cuenta cuadra siempre»).
- **El período:** `paydays` (`:1949–1950`) no cambia. Va del último día de pago (incluido) al siguiente. Un día de pago que no existe en el mes (31 en noviembre) pasa al último día del mes. `days` es el largo del período: 28 a 31.
- **El recibo ya no existe.** La v7.57 (6l T6 A) quitó `shUntil()` y sus claves `r_*`: en el código no hay `shUntil` ni `r_day` (búsqueda: 0). La acción `until` de Hoy lleva a Tu plata (`:3336`). Donde el encargo dice «el recibo», este borrador compara con **«Tu mes»** (la lista de Tu plata, `moneyTop`, `:2016–2030`), que es la cuenta que lo reemplazó (spec l. 1186). Ver conflicto 1.

---

## 1. Los números, uno por uno

### N1 · «Por día» (la cajita de Tu plata)

- **Qué significa:** si repartís parejo lo que te queda del mes entre los días de un pago al siguiente, te toca más o menos esto cada día.
- **Fórmula:** `dayAmount() = free > 0 ? floor(floor(free ÷ pd.days) ÷ st) × st : 0`, con `free = freeCash()`, `pd = paydays()`, `st = 100` en colones y `st = 1` en otra moneda. Sale de la propuesta 5c de `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (rama `claude/investigacion-finerd`) y de la maqueta O (`O/NOTAS.md` l. 171). Reemplaza a `weekAmount()` (`:2005`), que hoy da `floor(7 × floor(free ÷ days) ÷ 1000) × 1000` en colones.
- **Redondeo:** hacia abajo, a la centena en colones (₡1,376 → ₡1,300) y a la unidad en otras monedas ($27.07 → $27). `free` ya es entero (las partes se redondean antes de restar), así que no hay céntimos.
- **Lo que se ve:** «Por día» · «unos ₡1,300» · «del mes, parejo» (claves `px_day_eb` y `px_day_sub` de la maqueta O).
- **Tiene que ser igual a:**
  - la fila «Redondeado · unos {amount}» de su hoja (N2);
  - con `freeCash()` y `paydays().days`, los mismos que usan «Lo que te queda» de Tu plata (`:2011`), el total de «Tu mes» (`:2029`) y la cajita «Hasta tu día de pago» de Hoy (`:1843`).
- **Invariantes:** `dayAmount() × pd.days ≤ freeCash()`; en colones, `dayAmount() % 100 = 0`; `freeCash() − dayAmount() × pd.days < (100 + 1) × pd.days` (lo que queda sin repartir es menos de una centena más un colón por día).
- **Nota para la revisión:** el `floor` de adentro no cambia nada: con `st` entero, `floor(floor(x) ÷ st) = floor(x ÷ st)`. Quitarlo **no** es una mutación que tenga que fallar (salvo con montos enormes, ver abajo).

| Caso | Qué pasa |
|---|---|
| Sin salario | El salario en 0 solo entra por archivo (`okShared`, `:3205`, nota V750-2); la bienvenida (`:1786`) y Ajustes (`:3149`) piden más de 0. Con 0, `free < 0`: no hay cajita, arriba dice «No alcanza por» |
| Sin lo básico | No hay total ni cajita (rama `!(e>0)` de `moneyTop`, `:2010`). Ver C5 |
| Día de pago hoy | El período empieza hoy (`paydays` compara la medianoche del día de pago con la hora de ahora: `last = hoy`). `days` es el largo del período nuevo. Sin deudas con saldo, «Tus deudas» vuelve a 0 ese día (`monthParts`, `since = hoy`), así que «Por día» puede subir ese día. Con deudas con saldo no cambia |
| Día de pago a fin de mes (29, 30, 31) | El período mide 28 a 31 días según el mes. Con ₡45,000: 28 días da ₡1,600; 30 da ₡1,500; 31 da ₡1,400 (calculado). Febrero de 2028 tiene 29 |
| Dos veces al mes | El salario es la suma de las dos quincenas (`sal_hint`, `:955`) y hay un solo período al mes. Ver C9 |
| Modo libre | No existe en la v7.66: U5 salió de la beta (T059). El código no tiene `payEvery`, `workDays` ni `onbData.free` (búsqueda: 0) |
| Mes del aguinaldo | El aguinaldo no entra en `monthParts` (`inc = S.salary`, `:1757`). Ver C8 |
| Todo pagado | Con deudas con saldo, la parte de deudas es el pago al mes, pagado o no (`:1757`): pagar no mueve «Por día». Con todas en ₡0, cuenta lo pagado desde el último día de pago (W1) |
| ₡0 o casi | `free = 0`: no hay cajita. Con `0 < free < 100 × days` la cuenta da 0 (₡2,999 en 30 días: 0; ₡3,000: ₡100; ₡3,099 en 31 días: 0, calculado). Ver C5 |
| Montos enormes | No hay tope en los campos (`numS`, `:2442`). La invariante `a × d ≤ free` se cumple hasta 9 × 10¹⁵ (0 fallas en 2 millones de casos al azar, en node) y falla desde unos 10¹⁶ por el redondeo de punto flotante (32 fallas en 2 millones hasta 10¹⁷; ejemplo: `free` 67,673,695,572,133,096, 29 días). Ver C10 |
| Otra moneda | `st = 1`. Con `$` la invariante es la misma |

### N2 · La hoja de «Por día»

- **Qué significa:** cómo sale el número de la cajita.
- **Filas** (maqueta O, `O/NOTAS.md` l. 171 y 187–193; sin `px_day_sheet`, que salió por O10b A):
  1. «Lo que te queda» = `money(freeCash())`.
  2. «Entre {n} días, de un pago al siguiente» con `{n} = paydays().days` y «{amount} por día» con la división: `floor(free ÷ days)` (ver C4).
  3. «Redondeado» · «unos {amount}» = N1.
  4. Cierre `px_day_close`.
- **Tiene que ser igual a:** fila 1 = total de «Tu mes» (`:2029`) = «Lo que te queda» de arriba (`:2011`) = cajita «Hasta tu día de pago» de Hoy (`:1843`); fila 3 = N1.
- **No es igual (a propósito):** `{n}` no es la cajita de los días de al lado. Esa cuenta los días que faltan (`daysToPayday`, `:2032`). Solo coinciden **el día de pago**. Wilmer lo dejó así (C1).
- **Casos:** los de N1. Sin cajita no hay hoja.

### N3 · La cajita de los días (ya existe, no cambia)

- `daysToPayday() = max(1, round((paydays().next − hoy a la medianoche) ÷ 1 día))` (`:2032`), rótulo `eb_until`, abajo «hasta el {payday}» con `paydays().next` (`:2014`). El día de pago cuenta el siguiente período. Se usa en las invariantes de N2 y de N5.

### N4 · La hoja «Lo que te llega al mes» (H1 «A», con PF5)

Diseño aprobado: cuatro cajitas 2 × 2 y «Cambiar» (`docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md` §1, rama `claude/investigacion-finerd`). Hoy la hoja es `shSetField('sal')` (`:3136–3141`) con el aguinaldo debajo (`aguiBlk`, `:3143`).

**N4a · «Cada mes»**
- **Qué significa:** lo que te entra en un mes, ya con las rebajas.
- **Fórmula:** `money(S.salary)`, o sea `Math.round(S.salary)` con el símbolo (`:1595`).
- **Tiene que ser igual a:** la fila «Te llega al mes» de «Tu mes» (`money(p.inc)`, `:2024`, con `p.inc = round(S.salary)`, `:1757`) y la fila de Ajustes (`setVal('sal')`, `:3124`).
- **Casos:** con céntimos (₡452,317.48) dice ₡452,317 en los tres lugares. Con 0 (solo por archivo) dice ₡0, y «Guardar» con 0 no guarda (`setSave`, `:3149`). Montos enormes: los mismos tres lugares con el mismo texto. Quincena: el número es la suma; la línea `ing_quin` lo dice.

**N4b · «Día de pago»**
- **Qué significa:** el día del mes en que te pagan.
- **Fórmula:** ver C13. Hoy Ajustes muestra el día escrito, `max(1, min(31, round(S.payday)))` (`:3124`), y Tu plata y Hoy muestran la fecha que de verdad toca, `paydays().next.getDate()` (`:2014`, `:1843`).
- **Casos:** día 31 en noviembre: Ajustes «31», Tu plata «hasta el 30». Un día con decimales no llega: `normPlan` lo redondea al cargar (`:1570–1571`) y `setSave` al guardar (`:3152`).

**N4c · «Aguinaldo»**
- **Qué significa:** lo que te llega en diciembre, si ya lo sabés.
- **Fórmula:** `money(S.aguinaldo)`. Se guarda al salir del campo, con `S.aguiYear` (`:3445`).
- **Casos:** sin aguinaldo, la cajita dice lo que diga C14. **inferido:** el monto de un año anterior se sigue mostrando, porque `aguiBlk` no mira `S.aguiYear` (`:3143`) y el paso de Hoy sí (`:2599`). Ver conflicto 18.

**N4d · La sugerencia del aguinaldo, en filas** («Con tu aguinaldo, te sugiero»: «A tu ahorro», «A {name}», «Para vos»)
- **Qué significa:** una forma de repartir el aguinaldo. La app sugiere; no ordena.
- **Fórmula de hoy** (`aguiPlanText`, `:2042`): con `ag = S.aguinaldo > 0`, `goal = 3 × S.essentials`, `f = S.fund.balance`:
  - a tu ahorro = `min(max(0, goal − f), round(ag × 0,5))`;
  - a la meta = `targetDebt()` ? `min(saldo de la meta, round((ag − ahorro) × 0,7))` : 0;
  - para vos = `ag − ahorro − meta`.
- **Redondeo:** cada fila con `money()`. **Problema:** las tres filas pueden sumar ₡1 más que el aguinaldo. Calculado en node con la misma cuenta: aguinaldo ₡100,000, sin ahorro, lo básico ₡800,000 y la meta con saldo ₡10,000.50 dan 50,000 + 10,001 + 40,000 = **100,001**. También pasa con un aguinaldo con céntimos o con el ahorro con céntimos. Hoy se lee en una frase; con filas se suma con el ojo. Ver C15.
- **Tiene que ser igual a:** «A {name}» nombra la misma deuda que «Me cayó plata extra» y «Lo de más va a» (`targetDebt`, 8d.2). La suma de las filas = la cajita del aguinaldo.
- **Casos:** sin deudas con saldo, sin fila «A …» (hoy dice «₡0 a —»; NOTAS de H1, duda 5). Sin lo básico, `goal = 0`: nada al ahorro. Con el ahorro lleno: nada al ahorro. Aguinaldo 0: sin sugerencia (`:2042`, `if(!(ag>0))return ''`).

### N5 · «¿Ya pagaste?»

Decidido el día y la idea (C17). El resto es propuesta.

**N5a · Cuándo sale**
- **Qué significa:** el día que te pagan, la app te pregunta si ya pagaste tus deudas de este mes.
- **Regla propuesta:** sale al abrir la app si (1) hoy ≥ `paydays().last` (siempre se cumple); (2) todavía no contestó en este período: marca = `localISO(paydays().last)`; (3) hay alguna deuda con saldo; (4) «Pagos de este mes» tiene filas sin pagar; y (5) lo que diga C18 sobre el cambio de mes.
- **Casos:** día de pago hoy: sale hoy. Dos veces al mes: una vez, en el día anotado (C9). Día 31 en febrero: el 28. Modo libre: no existe. Sin salario: sale igual (no usa el salario). Todo pagado o todas en ₡0: no sale. Mes del aguinaldo: igual que los otros.

**N5b · Qué pregunta (filas y total)**
- **Fórmula:** las filas son las de `monthPayments()` (`:1731`) que no están pagadas (`!x.paid`), cada una con `x.amount` (lo que falta; con un pago a medias, lo que falta y no la parte entera: 6l S P6 a). El total es `Σ x.amount`.
- **Redondeo:** ninguno nuevo. **inferido:** `x.amount` ya es entero (parte de `monthSplit` menos lo pagado redondeado, `:1737`).
- **Tiene que ser igual a:** las filas sin pagar de «Pagos de este mes» (`shMonth`, `:1856`); la primera, al número grande de Hoy (`next.amount`, `:1817`); y lo que dice «Faltan {amount}» de una deuda a medias (8f 6 A).
- **Ojo:** «Pagos de este mes» cuenta por **mes del calendario** (`ym = localISO().slice(0,7)`, `:1737`; spec l. 983) y la pregunta sale por **período** (`paydays`). Ver C18 y conflicto 7.

**N5c · Lo que anota «Sí»**
- **Regla propuesta (C20 A):** por cada fila, lo mismo que «Ya pagué» con la hoja sin tocar: `total = round(x.amount)` (el `data-amount` de Hoy, `:1817`); intereses = el campo que arranca `payInt` (`:2470`, U2); póliza = `insLeft` en préstamos; compras a cuotas sin intereses (`shPay`, `:2455`); fecha de hoy (`pDate`, `:2458`); y las mismas guardas de `payConfirm` (`:2477–2481`: no más que el saldo en cuotas, menos de 20 dígitos, capital igual a lo que baja).
- **Tiene que ser igual a:** el estado que queda después de anotar cada fila con «Ya pagué» una por una, en cualquier orden. Como el plan del mes se calcula una vez con los saldos de inicio del mes (comentario de `:1732–1735`), el orden no debería cambiar los montos (**inferido**; se prueba).
- **Después:** «Tu mes» marca «Tus deudas» ✓ (`debtsDone`, `:2019`); Hoy dice «Todo lo de este mes está pagado» con el total de lo pagado (`:1818`); las horas a casa suben lo mismo que con los pagos uno por uno (`hoursFloor`, `:1605`).

### N6 · Las horas (U6)

**N6a · Horas al mes**
- **Qué significa:** cuántas horas trabajás en un mes.
- **Fórmula** (spec U6, «Cálculo», l. 1991–1997): `h = Math.round(num(lo escrito))`, válido de 1 a 112; `S.hours = Math.round(h × 52 ÷ 12)`. «No sé» = 40 h = 173. Con `h` entero, `h × 52 ÷ 12` nunca cae en ,5.
- **Comprobado en node:** la ida y vuelta `round(round(h × 52 ÷ 12) × 12 ÷ 52) = h` se cumple para los 112 valores; 40 → 173, 48 → 208, 60 → 260, 112 → 485.
- **Hoy:** la bienvenida guarda 173 fijo (`onbFinish`, `:1787`).

**N6b · Ajustes: horas a la semana**
- **Fórmula:** se muestra `round(S.hours × 12 ÷ 52)`; se guarda `round(round(h) × 52 ÷ 12)`; vacío o 0 da 173; fuera de 1–112 no guarda; abrir y guardar sin tocar no cambia `S.hours` (spec l. 2028).
- **Hoy:** el campo es por mes (`f_hours`, `:1046`) y guarda `num('sHrs') || 173` sin rango (`:3150`).
- **Casos:** un valor viejo fuera de rango (por ejemplo 1000 por mes, que hoy Ajustes acepta) se mostraría como 231 por semana. Ver conflicto 12.

**N6c · La revelación («{n} h»)**
- **Qué significa:** tu deuda, contada en horas de tu trabajo.
- **Fórmula:** `hr = sal ÷ S.hours`; horas = `Math.round(deuda ÷ hr)` (`hrs`, `:1596`). Hoy divide entre 173 fijo (`:1783`).
- **Tiene que ser igual a:** la cajita de horas de Hoy justo al terminar la bienvenida. Hoy: `round(td ÷ hourly())` (`:1811`, `:1845`), con `td` = la deuda de la bienvenida (préstamo al 20 %, así que cuenta como deuda con intereses) y `hourly() = S.salary ÷ S.hours` (`:1594`). Con U6, los dos usan `S.hours`: tienen que dar lo mismo. También el centro de «Debés en total» (`debtHours`, `:1947`) con una sola deuda.
- **Casos:** sin salario o sin deuda no se llega (la bienvenida pide más de 0, `:1786`). Montos enormes: `hrs()` usa `toLocaleString` y no corta.

**N6d · «Por hora» (la revelación y el aviso)**
- **Fórmula:** `money(sal ÷ S.hours)`. El aviso `ob_warn_low` sale si eso es menos de ₡500 (o de 1 en otra moneda). Hoy usa 173 y sale en el paso 4 (`:1786`); con U6 pasa al paso de horas.
- **Ejemplo de U6:** ₡120,000 con 40 h da ₡693 (no avisa); con 60 h da ₡462 (avisa).

**N6e · Lo que cambia en el resto de la app**
- Toda pantalla con horas usa `hourly()` (`:1594`): Hoy (`:1811`), «Debés en total» (`:1960`), horas a casa y tarrito (`hoursHome`, `hoursFloor`, `hoursAdd`, `payHours`: `:1603–1608`), historial (`:2079`), CSV (`:2153`), ¿Y si…? (`:1906`) y Armá tu plan (`:2769`, `:2815`). No hay un 173 escrito en esas cuentas (búsqueda de `173` en el código: solo la bienvenida, `:1783`, `:1786`, `:1787`, las metas `MS` en `:1764` y textos).
- Las metas 8/40/173 h y la regla de las 40 horas de la avalancha **no** cambian (U6, «Lo que no cambia»).
- **Casos:** sin salario (archivo con 0), `hourly() = 0` y la cajita de Hoy dice «0 h» (`:1811`, `:1845`), no «—». Ver C31.

---

## 2. Las convenciones

| # | Convención | Estado |
|---|---|---|
| C1 | «Por día» divide entre los días del período, de un pago al siguiente. **Nunca** entre los días que faltan | **[aprobado]** Wilmer, 10 oct: «S1b · 1 por día» (libro `docs/DECISIONES.md`, fila S1, rama `claude/investigacion-finerd`; la opción S1b decía «÷ {días} días, de un pago al siguiente», `docs/investigacion/2026-10-09/por-semana/build.py` l. 38–40). Y 13 oct, 10:48 a. m., kanban `dis-o10-30-19`: **A**, «Dejarlo como está: «30 días» en la hoja y «19 días» en la cajita» (libro, fila O10) |
| C2 | Hacia abajo: a la centena en colones, a la unidad en otra moneda. La palabra es «Redondeado» | **[aprobado]** 13 oct, 10:45 a. m., kanban `dis-o10-pordia-numero`: **A**, «Un solo número en todas partes: «unos ₡1,300», redondeado hacia abajo» (libro, fila O10). La palabra: 10 oct, «Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado» (fila S1). La unidad en dólares venía en la opción S1b. **Duda:** su nota en esa tarjeta, «Siento que se ve mejor que si son 1376, poner 1376 no?», se lee ambigua; se le preguntó el 13 oct y no la aclaró; sigue A |
| C3 | Fuera de la hoja hay un solo número de «Por día». Dentro de la hoja se ven los dos: la división (₡1,376) y «Redondeado · unos ₡1,300» | **[aprobado]** misma tarjeta, A: «los ₡1,376 quedan solo dentro de la hoja, como la cuenta» |
| C4 | La división de la hoja («{amount} por día») va hacia abajo a la unidad | **[decide Wilmer]** A: hacia abajo (`floor`) · B: al más cercano · C: sin esa fila. **Recomiendo A:** es lo que hizo la maqueta O y nunca promete más. Con ₡41,292 en 30 días A y B dan ₡1,376; cambian solo cuando sobra ,5 o más |
| C5 | Sin cajita «Por día» cuando no hay lo básico, cuando lo que te queda es 0 o menos, o cuando la cuenta da 0. La cajita de los días queda sola y ancha | **[decide Wilmer]** A: no sale, la otra va sola y ancha (lo que hizo la maqueta O) · B: sale con «unos ₡0» · C: sale con «menos de ₡100» (texto nuevo). **Recomiendo A:** menos texto y no muestra un número que no sirve. «Sin lo básico no hay por semana» sí estaba aprobado (6e9 B, 28 set, valores por defecto aceptados, spec l. 492 y 501); que valga para «Por día» es inferido |
| C6 | «Por día» es para todas las personas, con el período del día de pago | **[decide Wilmer]** Su pregunta del 10 oct («¿«por día» es para quien gana al día?», fila S1) no tiene respuesta. A: para todos (con U5 fuera, el barbero ve lo mismo que los demás) · B: esconderla a quien no tiene lo básico ni día de pago propio · C: esperar al barbero. **Recomiendo A:** es lo que ya muestra la maqueta y no pide nada nuevo |
| C7 | «Por semana» se va: sale `weekAmount()` y la línea `mn_week`; los consejos `ct_mn1_b` y `ct_mn1n_b` dicen «por día»; sale `px_day_sheet` | **[aprobado]** 9 oct, L32 «1b» (dos cajitas, sin `mn_week`; spec l. 2305); 10 oct, O2 «reemplazada por S1b»; 13 oct, 11:31 a. m., `dis-o10-ingles-dia` **A** (los textos en inglés y los dos consejos); 13 oct, 3:26 p. m., `dis-o10-menos-texto` **A** (sale la frase de arriba); 17 oct, 22:16:36Z, 8f 14 **A**: «aprobados tal cual los 19 textos de la lista, con «Por día» y «del mes, parejo»» (spec l. 1383) |
| C8 | El aguinaldo no entra en «Te llega al mes», «Por día» ni las horas, tampoco en diciembre. Tiene su propia sugerencia | **[decide Wilmer]** A: como hoy, no entra · B: en diciembre se suma a «Te llega al mes». **Recomiendo A:** no cambia ningún número de hoy y la sugerencia ya le da un lugar. Con B, «Por día» de diciembre se multiplica y enero cae de golpe |
| C9 | Quien cobra por quincena tiene un solo período al mes; el salario es la suma de las dos | **[aprobado]** como alcance: «la quincena y la semana con su propio día de pago» quedan para después de la primera tanda (spec l. 2193, «al día el 12 oct con el alcance que confirmó Wilmer en el chat Tablero»). **No encontré sus palabras en git**: solo esa línea del spec |
| C10 | Montos enormes: la regla `a × d ≤ free` se garantiza hasta 9 × 10¹⁵. Más arriba es un límite conocido, como W9 | **[decide Wilmer]** A: límite conocido, sin tope (como W9, spec l. 2125) · B: un tope en los campos de monto. **Recomiendo A:** nadie gana nueve mil billones de colones; un tope trae texto y pruebas nuevas |
| C11 | La hoja del ingreso con cajitas y «Cambiar». Salen de la hoja «Si lo que te entra cambia… negocio…», «Diciembre también es para vivir» y «Llega a más tardar el 20 de diciembre…» | **[aprobado]** 12 oct, 12:48 p. m., chat de Diseño: «Hoja del ingreso: A (cajitas y Cambiar) / Textos que salen: salen los dos» (libro, fila H1; la tercera frase sale «con A», según la página). PF5, 12 oct: «el tab de lo que llega al mes, tiene el diseño viejo, no veo cajitas como en el resto del app, y veo mucho texto.» 17 oct, 8f 8 B: «en la v7.66 se rehace con la hoja nueva (H1 «A»)» (spec l. 1377). Las 10 frases `ing_*`: 12 oct, 12:58 p. m., «1 sí, 2 sí, 3 dale, 4 dale», con «twice a month» en `ing_quin` |
| C12 | «Cada mes» es el mismo número que «Te llega al mes» de «Tu mes» y que Ajustes | **[aprobado]** regla 6l R, «La cuenta cuadra siempre», con céntimos «Cambia ₡1 … (aprobado)» (spec l. 980–982; R aprobado el 3 oct: «la a entonces, a ver qué tal nos va», l. 963) |
| C13 | La cajita «Día de pago» muestra el día que escribiste (31), no la fecha que toca este mes (30) | **[decide Wilmer]** A: el día escrito, como Ajustes · B: la fecha que toca, como Tu plata · C: el escrito, y «este mes, el 30» debajo cuando cambian (texto nuevo). **Recomiendo A:** la hoja es para cambiar el dato; Tu plata ya dice «hasta el 30» |
| C14 | Sin el salario escolar (salió de la beta) la hoja tiene tres cajitas | **[decide Wilmer]** A: tres cajitas, «Aguinaldo» ancha abajo · B: cuatro, con «Horas a la semana» en la cuarta (abre el campo de U6) · C: cuatro, con «Por hora». **Recomiendo A:** menos texto. B es útil pero mueve las horas de Ajustes a dos lugares |
| C15 | La sugerencia del aguinaldo en filas suma exacto el aguinaldo: «Para vos» = aguinaldo redondeado − las otras dos filas ya redondeadas. El reparto (hasta la mitad al ahorro, 70 % del resto a la meta) pasa al spec tal cual | **[decide Wilmer]** A: así (cambia ₡1 en algunos casos, como ya aprobó en 6l R) · B: dejar la cuenta de hoy (las filas pueden sumar ₡1 de más). **Recomiendo A:** con filas, la gente suma. Además el spec dice que el reparto «no está en el spec» (l. 195): hay que escribirlo |
| C16 | «¿Ya pagaste?» pregunta el día que te pagan, una sola vez, con los pagos de ese mes; sale al abrir la app ese día o después | **[aprobado]** 6 oct: «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste» (libro, BETA-YAPAGASTE). 12 oct, chat Tablero: «Sí, entra (Recomendado)». 13 oct, 12:20 p. m., kanban `dis-yapagaste-dia`: **A**, sin nota (issue 03 del tablero, `.scratch/rediseno-a-beta/issues/03-ya-pagaste-que-dia.md`) |
| C17 | Las filas son las sin pagar de «Pagos de este mes», con lo que falta de cada una | **[aprobado]** en lo grueso («con los pagos de ese mes», C16). Que sean exactamente las filas de `monthPayments()` con `x.amount` es **inferido** |
| C18 | Hasta cuándo sale «después» del día de pago | **[decide Wilmer]** A: hasta que conteste, llegue el próximo día de pago **o cambie el mes del calendario**, lo que pase primero · B: hasta el próximo día de pago, aunque cambie el mes (entonces pregunta por las deudas del mes nuevo) · C: solo el día de pago. **Recomiendo A:** «Pagos de este mes» cuenta por mes del calendario; con día de pago 30 y la app abierta el 2, B preguntaría «¿ya pagaste?» por pagos que vencen dentro de dos semanas. Costo de A: con día de pago 30 o 31, la pregunta vive uno o dos días |
| C19 | No sale sin deudas con saldo ni con todas las filas pagadas | **[decide Wilmer]** A: no sale · B: sale igual con «Todo pagado». **Recomiendo A:** no hay nada que preguntar |
| C20 | «Sí» anota cada fila como «Ya pagué» con la hoja sin tocar | **[decide Wilmer]** A: «Sí» anota todas de una vez, igual que «Ya pagué» una por una · B: «Sí» abre «Pagos de este mes» y la persona anota cada una · C: solo recuerda, no anota. **Recomiendo A:** es lo que pidió («solo es de programar…») y no trae cuentas nuevas: usa las de «Ya pagué». El botón para otro monto, y sus textos, son de Diseño |
| C21 | La fecha del pago anotado es hoy | **[decide Wilmer]** A: hoy, como «Ya pagué» (`pDate`, `:2458`) · B: el día que vencía. **Recomiendo A:** B puede meter un pago en el período anterior y cambiar «Tus pagos de este mes» cuando las deudas quedan en ₡0 (6l R6 a) |
| C22 | Un solo «Deshacer» quita todo lo que anotó «Sí» | **[decide Wilmer]** A: un toque deshace todo · B: «Deshacer el último pago» (hoy, `undo_pay`, `:935`), uno por uno. **Recomiendo A:** quien tocó «Sí» por error espera volver a como estaba |
| C23 | La marca de «ya contestó en este período» se guarda fuera de `S` (en `localStorage`, como `KEY+'.wizPausa'`) y «Borrar todo» la borra (hoy borra `KEY`, `.wizPausa` y `.wiz`, `:3404`) | **[decide Wilmer]** (no se ve) A: fuera de `S` · B: dentro de `S`, con `SH_KEYS`, `dataSig`, `okShared` y `okFile`. **Recomiendo A:** no cambia el formato de los datos ni las copias en archivo. Costo: con dos teléfonos se preguntaría en los dos (el respaldo está apagado en la beta) |
| C24 | El día de pago real. Hoy la bienvenida guarda 30 para todos (`:1787`) | **[decide Wilmer]** A: un campo «Día de pago» en la misma pantalla de la pregunta del ingreso (fila de dos campos; no es un paso nuevo; texto nuevo) · B: una tarjeta en Hoy, la primera vez, «¿Qué día te pagan?» (texto nuevo) · C: dejar el 30; quien no lo cambie recibe la pregunta el 30. **Recomiendo A:** sin el día real, la pregunta llega el día equivocado a casi todas las personas, y «Hasta tu día de pago» también está mal para ellas. Choca con el spec (conflicto 6) |
| C25 | Horas: a todos, como última pregunta de la bienvenida; opción B; «No sé» = 40 h = 173 | **[aprobado]** 6 oct: «quedó bello, la opción recomendada definitivamente» (spec l. 1975) y «Lo que no se pregunta más»: «Horas: a todos, como última pregunta, opción B; «No sé» = 40 h = 173…» (spec l. 2210) |
| C26 | `S.hours = round(h × 52 ÷ 12)`, `h` de 1 a 112 leído con `num()`; Ajustes en horas a la semana; guardar sin tocar no cambia | **[aprobado]** dentro de U6 («decidido por Wilmer, 6 oct», spec l. 1477, 1991–1997 y 2028). La fórmula exacta la escribió quien armó el spec, no son palabras de Wilmer |
| C27 | La revelación y el aviso «por hora» usan `S.hours`; las metas 8/40/173 h y la regla de 40 h de la avalancha no cambian | **[aprobado]** U6, «Cálculo» punto 6 y «Lo que no cambia» (spec l. 1997 y 2030–2033) |
| C28 | Cambiar las horas en Ajustes recalcula todas las horas, también las de pagos viejos (como hoy con el salario: `payHours`, `:1608`) | **[decide Wilmer]** A: recalcular todo (como hoy) · B: cada pago guarda sus horas del día en que se anotó. **Recomiendo A:** B es dato nuevo en cada pago y cambia `mathcheck`. Pregunta abierta en el libro, fila W43b («horas con el salario de cada pago»; 10 oct, «b»: «mostrámela»). Costo de A: si baja las horas, el tarrito puede bajar |
| C29 | Lo de U5 sale de U6: las notas `ob_h_note_d1` y `ob_h_note_dn`, la prueba 14 y la segunda mitad de la 17 | **[decide Wilmer]** A: salen, queda solo `ob_h_note` · B: se quedan escondidas para cuando vuelva U5. **Recomiendo A:** U5 salió (T059) y el código de U5 no existe |
| C30 | Sin salario, las horas dicen «—», no «0 h» | **[decide Wilmer]** A: «—», como Ajustes (`setVal`, `:3124`) · B: «0 h», como hoy (`:1845`). **Recomiendo A:** «0 h» es un número falso (regla 10). Solo pasa con un archivo con salario 0 |

**Cuenta:** 12 aprobadas (C1, C2, C3, C7, C9, C11, C12, C16, C17, C25, C26, C27) y 18 por decidir (C4, C5, C6, C8, C10, C13, C14, C15, C18, C19, C20, C21, C22, C23, C24, C28, C29, C30). C9, C17 y C26 están aprobadas con una nota: no son palabras textuales de Wilmer.

### Preguntas para Wilmer (una por línea)

1. C4 · La división de la hoja de «Por día», ¿hacia abajo? (A)
2. C5 · Sin plata que repartir, ¿la cajita «Por día» no sale? (A)
3. C6 · «Por día», ¿para todas las personas? (A)
4. C8 · El aguinaldo, ¿fuera de «Te llega al mes» también en diciembre? (A)
5. C10 · Montos de más de 9 mil billones, ¿límite conocido, sin tope? (A)
6. C13 · La cajita del día de pago, ¿el día que escribiste? (A)
7. C14 · Sin salario escolar, ¿tres cajitas? (A)
8. C15 · La sugerencia del aguinaldo, ¿filas que suman exacto? (A)
9. C18 · «¿Ya pagaste?», ¿hasta que contestés, cambie el mes o llegue el próximo pago? (A)
10. C19 · Sin nada que pagar, ¿no pregunta? (A)
11. C20 · «Sí», ¿anota todo como «Ya pagué»? (A)
12. C21 · La fecha de lo anotado, ¿hoy? (A)
13. C22 · Un «Deshacer», ¿quita todo lo de «Sí»? (A)
14. C23 · La marca de «ya contestó», ¿solo en el teléfono? (A)
15. C24 · ¿La bienvenida pregunta el día de pago junto con el ingreso? (A)
16. C28 · Cambiar las horas, ¿recalcula todo el historial? (A)
17. C29 · ¿Salen las notas de horas del barbero? (A)
18. C30 · Sin salario, ¿horas «—»? (A)

---

## 3. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo, escritas por quien no construye, desde este texto y el spec, no desde el JS. Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`, como `mathcheck.py:2`), y se lee valor por valor.

**Archivo nuevo:** `pruebas/tumescheck.py` (nombre propuesto), con `assert`. Su modelo de la cuenta del mes se escribe aparte, como `partes()` y `dias_del_periodo()` de `pruebas/rtest.py:160–185` (se puede copiar la idea, no importar el JS). `mathcheck.py` no cambia su modelo de `simulate`; se le agrega solo lo de K4 si C20 queda en A. `presupuestocheck.py` no cambia (la página PRO no está en la beta); se corre como control.

### K1 · «Por día» (N1, N2)
- **Escenarios** (unos 400 al azar con semilla fija + fijos): día de pago 1, 15, 24, 28, 29, 30 y 31; hoy = día de pago, el día antes, el día después, 28 feb 2027, 29 feb 2028, 31 dic y 1 ene; ₡ y $; salario con céntimos (₡452,317.48); con y sin lo básico; con deudas con saldo y con todas en ₡0 y pagos en el período; ahorro y gastos del año; fronteras ₡2,999 y ₡3,000 en 30 días, ₡3,099 y ₡3,100 en 31; ₡45,000 en 28, 30 y 31 días; negativo; 9 × 10¹⁵ − 1.
- **Se lee de la pantalla:** la cajita, las tres cifras de la hoja, el total de «Tu mes», «Lo que te queda» de arriba, la cajita «Hasta tu día de pago» de Hoy y la de los días.
- **Invariantes:** cajita = fila «Redondeado» = modelo; hoja fila 1 = total de «Tu mes» = Hoy; `a × d ≤ free`; `a % 100 = 0` en ₡; `free − a × d < 101 × d`; `{n}` = largo del período, y = la cajita de los días solo el día de pago; sin cajita en los casos de C5; sin «Por semana» en ninguna pestaña ni en el recorrido.
- **Mutaciones que tienen que fallar:** M1 ÷ `daysToPayday()` en vez de `paydays().days`; M2 `Math.round` en vez de `floor`; M3 `st = 1000`; M4 `st = 100` también en dólares; M5 `S.salary` sin redondear en vez de `p.inc` (falla con un salario de ,5 en la frontera de una centena); M6 días del mes del calendario en vez del período (hoy 3 oct, día de pago 24, ₡45,000: 30 días dan ₡1,500 y 31 dan ₡1,400); M7 la hoja con `round` en la división (según C4). **No es mutación:** quitar el `floor` de adentro (es equivalente por debajo de 9 × 10¹⁵).

### K2 · La hoja «Lo que te llega al mes» (N4)
- «Cada mes» = «Te llega al mes» de «Tu mes» = Ajustes, en los 7 ejemplos de `sample()` (`:1501`), con céntimos y con 8 cifras.
- «Día de pago» según C13, con 31 en noviembre y en febrero.
- La sugerencia: las filas suman la cajita del aguinaldo en casos con la meta con saldo ₡10,000.50, el ahorro con céntimos, el aguinaldo con céntimos, sin lo básico, el ahorro lleno y sin deudas. «A {name}» = `targetDebt()` = la deuda que sugiere «Me cayó plata extra».
- Guardar en la hoja = guardar en Ajustes: mismo `S` (comparado entero) con «1.234.567», «₡700,000», «15,5», «31» y 0.
- **Mutaciones:** «Para vos» como hoy (`ag − ahorro − meta` sin redondear: falla con ₡10,000.50); el salario + 1 al guardar; el día sin redondear; el aguinaldo sin `aguiYear`.

### K3 · «¿Ya pagaste?» (N5)
- **Cuándo sale, tabla de verdad:** día de pago hoy, ayer, hace 10 días; ya contestó en este período o en el anterior; deudas con saldo o todas en ₡0; filas pendientes o todas pagadas; día de pago 30 con la app abierta el 30, el 31 y el 2 del mes siguiente (C18); recargar el mismo día; «Borrar todo».
- **Filas:** = las sin pagar de «Pagos de este mes» = el número grande de Hoy para la primera; con un pago a medias, lo que falta.
- **«Sí» contra «Ya pagué»:** el `S` que deja «Sí» = el que dejan los «Ya pagué» uno por uno con la hoja sin tocar (sin comparar `id`), en todos los órdenes de las filas. Casos: pago a medias, préstamo con póliza (`insLeft`), compra a cuotas, tasa supuesta y «No la sé» (U2), dólares, la deuda de la bienvenida.
- **Después:** «Tu mes» ✓, Hoy «Todo lo de este mes está pagado» con su total, `monthPayments()` sin filas pendientes, `hoursFloor()` y logros iguales a los de uno por uno; «Deshacer» deja `dataSig()` (`:1560`) igual que antes de «Sí» (según C22).
- **Mutaciones:** fecha = el día que vencía; monto = la parte entera en vez de lo que falta (falla con pago a medias); intereses en 0 (falla con U2); marca por mes del calendario en vez de por período (día de pago 24: contestó el 24 de setiembre y el 3 de octubre pregunta otra vez); sin mirar si hay deudas con saldo (pregunta con todo en ₡0); «Borrar todo» sin borrar la marca.

### K4 · `mathcheck.py` (solo si C20 queda en A)
- En la familia de la fecha quieta (`fq_casos`, `mathcheck.py:159`), un caso donde todos los pagos del mes se anotan el mismo día en cualquier orden: los saldos de fin de mes y el plan dan lo mismo que anotados en días distintos. Su modelo es el de `fq_armar` (`:174`), sin código nuevo de la app.

### K5 · Horas (N6)
- Las pruebas 1, 2, 5, 11, 12 y 13 de U6 (spec l. 2083–2096).
- Nueva: la revelación = la cajita de Hoy justo después de `onbFinish`, para `h` en 1, 20, 40, 48, 60, 112 y «37,5» (→ 38), con tres pares de deuda e ingreso; y = el centro de «Debés en total».
- Nueva: con `S.hours = 260`, ¿Y si…?, Armá tu plan (la regla de 40 h sigue en 40), CSV e historial usan 260.
- **Mutaciones:** 4,33 o 4 en vez de 52 ÷ 12; `floor` en vez de `round`; la revelación con 173; `onbFinish` que escribe 173; el aviso con 173; Ajustes que guarda siempre.

### K6 · Lo que se rompe a propósito
- `rtest.py` r13 (`:24`, `:772`) y `v734test.py` esperan «Por semana»: se ponen al día con «Por día» en el mismo commit.
- La búsqueda de U6 (spec l. 2043) para «Paso N de 3» y `onbStep=5`.

---

## 4. Conflictos con el código o el spec de hoy

1. **El recibo.** El spec 6e7 A (l. 231) y 6e9 B (l. 501 y 527) todavía describen el recibo con «unos ₡1,376 por día» sin redondear y «Tus deudas se llevan 62 de tus 173 horas». La v7.57 lo quitó (no hay `shUntil` ni `r_day` en el código). Con O10 A, si vuelve, dice ₡1,300. Hay que tacharlo. `rtest.py` todavía habla del recibo en sus comentarios (`:12`, `:359`).
2. **«Por día» no está en el spec.** No hay «6m S1», `dayAmount` ni la hoja. Siguen «Por semana» en 6e9 B (l. 501, la invariante de l. 527) y L32 1b-b (l. 2305). Regla 1: el spec antes que el código.
3. **La propuesta 5c choca con lo que Wilmer eligió después.** 5c dice que la hoja «No muestra la división sin redondear» y pone «Redondeado» como línea de la cajita. O10 A (13 oct) deja ₡1,376 dentro de la hoja; PM12 (8f 14 A, 17 oct) aprobó «del mes, parejo» como línea de la cajita; «Redondeado» es la fila de la hoja (`px_day_round`). 5c también dice que los consejos están «sin aprobar»; se aprobaron el 13 oct. Se pega 5c corregida.
4. **U6 depende de U5, que salió.** U6 usa `onbData.free`, `onbData.days`, `ob_h_note_d1`, `ob_h_note_dn` y las pruebas 14 y 17 (spec l. 1982–1984, 2019, 2097 y 2100). U5 salió de la beta (T059, l. 2171) y su código no existe. Pasa lo mismo con la invariante de 5c «en el modo sin día fijo da lo mismo que con `payday: 1`»: no se puede probar. Ver C29.
5. **El contador de pasos.** U6 pide «Paso 4 de 4»; el código dice `total:3` (`:1780`). Si C24 queda en A (un campo en la pregunta del ingreso), el contador sigue en 4. Si fuera un paso nuevo, serían 5 y U6 cambia.
6. **El día de pago de la bienvenida.** «¿Ya pagaste?» necesita el día real. La bienvenida guarda 30 (`:1787`); el spec dice «No se arregla aquí» (l. 1889) y deja «`payday:30` para todos al salir de la bienvenida» para después de la primera tanda (l. 2193). El issue 03 dice que, para que sirva, la bienvenida tendría que preguntarlo. Las dos cosas no caben juntas: decide C24.
7. **Mes del calendario contra período.** «Pagos de este mes» cuenta por mes del calendario (`:1737`; el spec lo dice en l. 983) y la pregunta sale por período (`:1949`). Con día de pago 30 o 31 y la app abierta el 1 o después, las filas ya son del mes siguiente. Decide C18.
8. **La sugerencia del aguinaldo no suma.** `aguiPlanText` (`:2042`) puede dar filas que suman ₡1 más que el aguinaldo (calculado: ₡100,000 da 50,000 + 10,001 + 40,000). Además, el spec dice que el reparto «no está en el spec» (l. 195). Decide C15.
9. **El salario escolar.** La hoja A tiene cuatro cajitas con «Salario escolar» (`ing_esc`, NOTAS de H1 §1 y §5), pero PM9 y P35 salieron de la beta (T059, l. 2171). Decide C14.
10. **`ing_quin` en inglés.** Las NOTAS de H1 (§5) dicen «If you are paid every two weeks, add both.». Lo aprobado es «twice a month» (12 oct, 12:58 p. m., «1 sí»; spec l. 1255). `sal_hint` en inglés ya lo dice (`:1363`). Se usa «twice a month».
11. **Dos «días de pago».** Ajustes muestra el día escrito (`:3124`); Tu plata y Hoy, la fecha que toca (`:2014`, `:1843`). Con 31 en noviembre: «31» contra «hasta el 30» (NOTAS de H1, duda 4). Decide C13.
12. **Horas viejas fuera de rango.** Hoy Ajustes guarda horas al mes sin rango (`:3150`) y los archivos aceptan cualquier número mayor que 0 (`:3205`). Un valor como 1000 al mes se vería como 231 a la semana, fuera de 1–112. U6 no dice qué pasa al abrir Ajustes con ese valor. Propongo: se muestra tal cual y solo se valida lo que la persona escribe.
13. **«0 h» sin salario.** Hoy dice «0 h» (`:1811`, `:1845`), Ajustes «—» (`:3124`) y «Debés en total» no muestra horas (`:1960`). Decide C30.
14. **Montos enormes.** La invariante de «Por día» falla desde unos 10¹⁶ (calculado en node) y los campos no tienen tope (`:2442`). Decide C10.
15. **Pruebas que esperan «Por semana».** `rtest.py` r13 (`:24`, `:772`), `v734test.py`, y las pruebas 2 y 3 de U5 (spec l. 1948–1949). Las de U5 ya no aplican; las otras se ponen al día.
16. **Horas del historial.** El libro tiene abierta W43b («horas con el salario de cada pago»). Con U6, cambiar las horas mueve las horas de todos los pagos viejos (`:1608`). Decide C28.
17. **«Deshacer».** Hoy deshace solo el último pago (`undo_pay`, `:935`). Si «Sí» anota varias filas, no alcanza. Decide C22.
18. **El aguinaldo de otro año.** **inferido:** la hoja muestra `S.aguinaldo` sin mirar `S.aguiYear` (`:3143`); el paso de Hoy sí lo mira (`:2599`). En octubre de 2027 la cajita mostraría el de 2026. No lo corrí.

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que «el recibo» del encargo es hoy «Tu mes», porque el recibo no existe desde la v7.57.
  - Que la v7.65 se construye antes y no cambia `monthParts`, `freeCash`, `paydays`, `monthPayments` ni `payConfirm`. Su borrador dice que «Por día» espera a la v7.66; no leí su código, porque no existe todavía.
  - Que «los pagos de ese mes» de Wilmer son las filas de «Pagos de este mes». Es la lectura más simple, pero él no lo dijo con esas palabras.
  - Que el archivo del tablero es `docs/tablero/llegar-al-30.md`: el que nombra el encargo no existe en esa rama.
- **Qué pesé más:** que cada número nuevo salga de una función que ya existe (`freeCash`, `paydays`, `monthPayments`, `payConfirm`, `hourly`), para que nada pueda decir dos cosas distintas. Por eso recomiendo B en casi nada.
- **Dónde tengo dudas:**
  - C18 y C24 son las que más pueden equivocarse: con el 30 para todos, «¿Ya pagaste?» casi nunca sale el día correcto, y con el mes del calendario puede preguntar por el mes que no es.
  - C20 A anota pagos de una vez. Si una persona pagó otro monto y toca «Sí», queda mal anotado, como pasaría con «Ya pagué» sin tocar el campo. No lo probé con personas.
  - La nota ambigua de O10 («poner 1376 no?») puede cambiar C2 y C3.
  - El orden de las filas no debería cambiar lo que anota «Sí»; lo inferí del comentario de `:1732–1735` y no lo corrí.
- **Lo que comprobé:** las cuentas de U6 (ida y vuelta de 1 a 112), la suma de la sugerencia del aguinaldo, la invariante de «Por día» con montos enormes y los ejemplos de ₡41,292, ₡2,999, ₡3,000 y ₡45,000, con un script de node aparte (`…/scratchpad/chk766.js`), copiando las fórmulas del código; no corrí la app ni ninguna prueba del repo. Que `new Date(2026, 9, 15.5)` cae en el 15 (node).
- **Lo que no pude comprobar:** el iPhone; el código de la v7.65; las palabras de Wilmer del 12 oct sobre la quincena (no están en git); las fotos de las tarjetas O10 y la página H1 (las leí como texto); la página `tanda764` (leída como texto, no vista).
- **Sesgos posibles:** escribí desde lo que el código ya hace, y eso empuja a «dejarlo como hoy». La recomendación de C24 va contra lo que el spec dejó para después; la di igual porque sin eso la pregunta no sirve.
- **Regla 11 (skills):** no cargué ninguno. Es un borrador en Markdown para el repo, no una página, gráfico ni documento publicado; ningún skill de la lista aplica.
- **Regla 12:** este borrador **no pasó por `revisor-entrega`**: desde aquí no puedo lanzar otro agente. Tiene que pasar antes de llegar a Wilmer. Las comprobaciones de §3 no están escritas ni vistas fallar.
