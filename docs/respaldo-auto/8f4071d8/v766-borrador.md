# Convenciones de cálculo de la v7.66 «Tu mes» (borrador, versión 5, 20 oct)

**Qué es:** la regla de cada número que la v7.66 muestra. Es texto para el spec. No toca la app, las pruebas ni el spec.
**Versión 4 (20 oct):** arreglos de la revisión de la matemática en xhigh (`/mnt/project-files/revision/v766-revision-tumes-2026-10-20.md`, 00:14Z): C15 con el orden «primero» (punto 1), C33 nueva (punto 2), K1 con un salario de ,50 (punto 3), N6b con «0,4» y la fila vacía (punto 4), y las notas 5d, 5e, 5h y 5i.
**Versión 5 (20 oct):** los tres detalles del punto propio de Revisión sobre la versión 4 (`/mnt/project-files/revision/v766-revision-tumes-v4-2026-10-20.md`, 00:20Z): la fórmula entera de C15, la excepción de C33 con deudas de solo céntimos, y C31 con horas chicas.
**Base leída:** rama `proto/v764`, commit `f4a47a6`, caché `homecoming-v7.64` (`app/sw.js:2`). Todas las líneas `index.html:N` son de esa copia (`…/scratchpad/w764/app/index.html`). La v7.65 todavía no está construida (su borrador: `docs/investigacion/2026-10-19/v765/spec-v765-borrador.md`); cuando entre, las líneas se corren.
**Qué entra en la v7.66** (spec, «Orden de construcción», l. 2170): «Por día» (S1b, P34), la hoja «Lo que te llega al mes» (H1 con PF5), «¿Ya pagaste?» (antes v7.68) y las horas (U6, antes v7.69). Juntas por decisión de Wilmer: 14 oct, 6:21 p. m. CR, «todo lo recomendado» (`docs/tablero/llegar-al-30.md` de `claude/tablero`, filas 6, 7 y 10; aviso T059).

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[pregunta a Wilmer]**: va en la tanda de preguntas (§2: 1, 2, 3a y 3b; la 4 se pregunta con la versión de «¿Ya pagaste?»).
- **[la vio, no la dijo]**: estuvo en una página u opción que Wilmer vio y eligió, pero no son palabras suyas.
- **[24 h]**: no va como pregunta. Se decide con la recomendada y se le avisa, por la regla de las 24 horas (Wilmer, 14 oct, «La regla de las 24 horas: sí», mismo archivo).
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
| Montos enormes | No hay tope en los campos (`numS`, `:2442`). Con la fórmula copiada en node (`…/scratchpad/chk766-semilla.js`, semilla 766, 2 millones de casos por corrida), la invariante `a × d ≤ free` se cumple hasta 9 × 10¹⁵ (0 fallas) y falla desde unos 10¹⁶ por el redondeo de punto flotante (37 fallas hasta 10¹⁷; la primera: `free` 70,141,196,600,161,496, 31 días). Es una copia de la fórmula: no prueba el código. Ver C10 |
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
- **Redondeo:** cada fila con `money()`. **Problema:** las tres filas pueden sumar ₡1 más que el aguinaldo. Calculado en node con la misma cuenta: aguinaldo ₡100,000, sin ahorro, lo básico ₡800,000 y la meta con saldo ₡10,000.50 dan 50,000 + 10,001 + 40,000 = **100,001**. Pasa solo cuando una fila cae en ,50 exacto (la meta con saldo, el ahorro o lo básico con céntimos), y siempre es +₡1. Con céntimos solo en el aguinaldo, suma bien (revisión del 20 oct, §2). Hoy se lee en una frase; con filas se suma con el ojo. Ver C15.
- **Tiene que ser igual a:** «A {name}» nombra la misma deuda que «Me cayó plata extra» (`extraTarget()||targetDebt()`, `:2487`; ver C33). No siempre es la primera de «Lo de más va a» (`targetDebt`, 8d.2): `extraTarget()` (`:3060`) salta la deuda que el plan ya deja en cero este mes. La revisión lo midió: distintas en 21 de 61 estados. La suma de las filas = la cajita del aguinaldo.
- **Casos:** sin deudas con saldo, sin fila «A …» (hoy dice «₡0 a —»; NOTAS de H1, duda 5). Sin lo básico, `goal = 0`: nada al ahorro. Con el ahorro lleno: nada al ahorro. Aguinaldo 0: sin sugerencia (`:2042`, `if(!(ag>0))return ''`).

### N5 · «¿Ya pagaste?»

Decidido el día y la idea (C16). **Abierto el mes por el que pregunta** (pregunta 3a de §2). Esto frena solo «¿Ya pagaste?»: «Por día», la hoja del ingreso y las horas no dependen de ella.

**N5a · Cuándo sale**
- **Qué significa:** el día que te pagan, la app te pregunta si ya pagaste tus deudas.
- **Regla propuesta:** sale al abrir la app si (1) hoy ≥ `paydays().last` (siempre se cumple); (2) todavía no contestó en este período: marca = `localISO(paydays().last)`; (3) hay alguna deuda con saldo; (4) «Pagos de este mes» tiene filas sin pagar; y (5) lo que conteste Wilmer en la pregunta 3a.
- **Casos:** día de pago hoy: sale hoy. Dos veces al mes: una vez, en el día anotado (C9). Día 31 en febrero: el 28. Modo libre: no existe. Sin salario: sale igual (no usa el salario). Todo pagado o todas en ₡0: no sale. Mes del aguinaldo: igual que los otros.

**N5b · Qué pregunta (filas y total)**
- **Fórmula si la respuesta es «el mes que termina» (A de la pregunta 3a):** las filas son las de `monthPayments()` (`:1731`) que no están pagadas (`!x.paid`), cada una con `x.amount` (lo que falta; con un pago a medias, lo que falta y no la parte entera: 6l S P6 a). El total es `Σ x.amount`.
- **Redondeo:** ninguno nuevo. **inferido:** `x.amount` ya es entero (parte de `monthSplit` menos lo pagado redondeado, `:1737`).
- **Tiene que ser igual a:** las filas sin pagar de «Pagos de este mes» (`shMonth`, `:1856`); la primera, al número grande de Hoy (`next.amount`, `:1817`); y lo que dice «Faltan {amount}» de una deuda a medias (8f 6 A).
- **El problema del mes.** «Pagos de este mes» cuenta por **mes del calendario**: el plan es del mes de hoy (`ym = localISO().slice(0,7)`, `:1737`) y un pago cuenta para el mes de su fecha (`monthRegular`, `:1695`; spec l. 983). La pregunta sale por **período** (`paydays`, `:1949–1950`). La bienvenida guarda el día 30 para todos (`:1787`).
  - Ejemplo: te pagan el 30 y la tarjeta vence el 15. El 30 y el 31 de octubre, las filas son las de **octubre**: el pago del 15 de octubre, que ya salió de la plata del 30 de setiembre. La pregunta **nunca** pregunta por el 15 de noviembre, que es el pago que cubre la plata del 30 de octubre. El 1 de noviembre las filas ya son de noviembre, pero ya no es el día de pago.
  - A sirve solo cuando el día de pago cae antes de los vencimientos del mes (te pagan el 5, la tarjeta vence el 20).
  - «El mes que empieza» (B de la pregunta 3a) es cuenta nueva: el plan de noviembre todavía no existe el 30 de octubre, y un pago anotado el 30 de octubre hoy cuenta para octubre (`:1695`). Cambia `monthPayments`, el interés de U2 (`payInt` busca el mes por la fecha, `:2470`) y la fecha quieta. Necesita su propio modelo en `mathcheck.py`.

**N5c · Lo que anota «Sí»**
- **Regla si la pregunta 4 queda en A:** por cada fila, lo mismo que «Ya pagué» con la hoja sin tocar: `total = round(x.amount)` (el `data-amount` de Hoy, `:1817`); intereses = el campo que arranca `payInt` (`:2470`, U2); póliza = `insLeft` en préstamos; compras a cuotas sin intereses (`shPay`, `:2455`); fecha de hoy (`pDate`, `:2458`); y las mismas guardas de `payConfirm` (`:2477–2481`: no más que el saldo en cuotas, menos de 20 dígitos, capital igual a lo que baja).
- **Tiene que ser igual a:** el estado que queda después de anotar cada fila con «Ya pagué» una por una, en cualquier orden. Como el plan del mes se calcula una vez con los saldos de inicio del mes (comentario de `:1732–1735`), el orden no debería cambiar los montos (**inferido**; se prueba).
- **Después:** «Tu mes» marca «Tus deudas» ✓ (`debtsDone`, `:2019`); Hoy dice «Todo lo de este mes está pagado» con el total de lo pagado (`:1818`); las horas a casa suben lo mismo que con los pagos uno por uno (`hoursFloor`, `:1605`).

### N6 · Las horas (U6)

**N6a · Horas al mes**
- **Qué significa:** cuántas horas trabajás en un mes.
- **Fórmula** (spec U6, «Cálculo», l. 1991–1997): `h = Math.round(num(lo escrito))`, válido de 1 a 112; `S.hours = Math.round(h × 52 ÷ 12)`. «No sé» = 40 h = 173. Con `h` entero, `h × 52 ÷ 12` nunca cae en ,5.
- **Comprobado en node:** la ida y vuelta `round(round(h × 52 ÷ 12) × 12 ÷ 52) = h` se cumple para los 112 valores; 40 → 173, 48 → 208, 60 → 260, 112 → 485.
- **Hoy:** la bienvenida guarda 173 fijo (`onbFinish`, `:1787`).

**N6b · Ajustes: horas a la semana**
- **Fórmula:** se muestra `round(S.hours × 12 ÷ 52)`, o «—» si `S.hours` no es un número mayor que 0 (C31); se guarda `round(round(h) × 52 ÷ 12)`; lo que `num()` lee como 0 (vacío, «0», «abc») da 173; todo lo demás que redondea fuera de 1–112 («0,4», «113») no guarda y sacude el campo; abrir y guardar sin tocar no cambia `S.hours` (spec l. 2028).
- **Hoy:** el campo es por mes (`f_hours`, `:1046`) y guarda `num('sHrs') || 173` sin rango (`:3150`).
- **Casos:** un valor viejo fuera de rango (por ejemplo 1000 por mes, que hoy Ajustes acepta) se mostraría como 231 por semana. Ver conflicto 12.

**N6c · La revelación («{n} h»)**
- **Qué significa:** tu deuda, contada en horas de tu trabajo.
- **Fórmula:** `hr = sal ÷ S.hours`; horas = `Math.round(deuda ÷ hr)` (`hrs`, `:1596`). Hoy divide entre 173 fijo (`:1783`).
- **Tiene que ser igual a:** la cajita de horas de Hoy justo al terminar la bienvenida. Hoy: `round(td ÷ hourly())` (`:1811`, `:1845`), con `td` = la deuda de la bienvenida (préstamo al 20 %, así que cuenta como deuda con intereses) y `hourly() = S.salary ÷ S.hours` (`:1594`). Con U6, los dos usan `S.hours`: tienen que dar lo mismo. También el centro de «Debés en total» (`debtHours`, `:1947`) con una sola deuda.
- **Casos:** sin salario o sin deuda no se llega (la bienvenida pide más de 0, `:1786`). Montos enormes: `hrs()` usa `toLocaleString` y no corta.

**N6d · «Por hora» (la revelación y el aviso)**
- **Fórmula:** `money(sal ÷ S.hours)`. El aviso `ob_warn_low` sale si eso es menos de ₡500 (o de 1 en otra moneda). Hoy usa 173 y sale en el paso 4 (`:1786`); con U6 pasa al paso de horas.
- **Ejemplo de U6:** ₡120,000 con 40 h da ₡694 (120,000 ÷ 173 = 693.64, y `money()` redondea al más cercano; no avisa); con 60 h da ₡462 (avisa).

**N6e · Lo que cambia en el resto de la app**
- Toda pantalla con horas usa `hourly()` (`:1594`): Hoy (`:1811`), «Debés en total» (`:1960`), horas a casa y tarrito (`hoursHome`, `hoursFloor`, `hoursAdd`, `payHours`: `:1603–1608`), historial (`:2079`), CSV (`:2153`), ¿Y si…? (`:1906`) y Armá tu plan (`:2769`, `:2815`). No hay un 173 escrito en esas cuentas. La búsqueda de `173` en el código da: la bienvenida (`:1783`, `:1786`, `:1787`), lo que guarda Ajustes con el campo vacío (`|| 173`, `:3150`), los datos de ejemplo (`hours:173`, `:1503`), las metas `MS` (`:1764`) y textos.
- Las metas 8/40/173 h y la regla de las 40 horas de la avalancha **no** cambian (U6, «Lo que no cambia»).
- **Casos:** sin salario (archivo con 0), `hourly() = 0` y la cajita de Hoy dice «0 h» (`:1811`, `:1845`), no «—». Ver C30.

---

## 2. Las convenciones

| # | Convención | Estado |
|---|---|---|
| C1 | «Por día» divide entre los días del período, de un pago al siguiente. **Nunca** entre los días que faltan | **[aprobado]** Wilmer, 10 oct: «S1b · 1 por día» (libro `docs/DECISIONES.md`, fila S1, rama `claude/investigacion-finerd`; la opción S1b decía «÷ {días} días, de un pago al siguiente», `docs/investigacion/2026-10-09/por-semana/build.py` l. 38–40). Y 13 oct, 10:48 a. m., kanban `dis-o10-30-19`: **A**, «Dejarlo como está: «30 días» en la hoja y «19 días» en la cajita» (libro, fila O10) |
| C2 | Hacia abajo: a la centena en colones, a la unidad en otra moneda. La palabra es «Redondeado» | **[aprobado]** 13 oct, 10:45 a. m., kanban `dis-o10-pordia-numero`: **A**, «Un solo número en todas partes: «unos ₡1,300», redondeado hacia abajo» (libro, fila O10). La palabra: 10 oct, «Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado» (fila S1). La unidad en dólares venía en la opción S1b. **Duda:** su nota en esa tarjeta, «Siento que se ve mejor que si son 1376, poner 1376 no?», se lee ambigua; se le preguntó el 13 oct y no la aclaró; sigue A |
| C3 | Fuera de la hoja hay un solo número de «Por día». Dentro de la hoja se ven los dos: la división (₡1,376) y «Redondeado · unos ₡1,300» | **[aprobado]** misma tarjeta, A: «los ₡1,376 quedan solo dentro de la hoja, como la cuenta» |
| C4 | La división de la hoja («{amount} por día») va hacia abajo a la unidad | **[24 h]** A: hacia abajo (`floor`) · B: al más cercano · C: sin esa fila. **Recomiendo A:** es lo que hizo la maqueta O y nunca promete más. Con ₡41,292 en 30 días A y B dan ₡1,376; cambian solo cuando sobra ,5 o más |
| C5 | Sin cajita «Por día» cuando no hay lo básico, cuando lo que te queda es 0 o menos, o cuando la cuenta da 0. La cajita de los días queda sola y ancha | **[24 h]** A: no sale, la otra va sola y ancha (lo que hizo la maqueta O) · B: sale con «unos ₡0» · C: sale con «menos de ₡100» (texto nuevo). **Recomiendo A:** menos texto y no muestra un número que no sirve. «Sin lo básico no hay por semana» sí estaba aprobado (6e9 B, 28 set, valores por defecto aceptados, spec l. 492 y 501); que valga para «Por día» es inferido |
| C6 | «Por día» es para todas las personas, con el período del día de pago | **[pregunta a Wilmer, 1]** Su pregunta del 10 oct («¿«por día» es para quien gana al día?», fila S1) no tiene respuesta. A: para todos (con U5 fuera, el barbero ve lo mismo que los demás) · B: esconderla a quien no tiene lo básico ni día de pago propio · C: esperar al barbero. **Recomiendo A:** es lo que ya muestra la maqueta y no pide nada nuevo |
| C7 | «Por semana» se va: sale `weekAmount()` y la línea `mn_week`; los consejos `ct_mn1_b` y `ct_mn1n_b` dicen «por día»; sale `px_day_sheet` | **[aprobado]** 9 oct, L32 «1b» (dos cajitas, sin `mn_week`; spec l. 2305); 10 oct, O2 «reemplazada por S1b»; 13 oct, 11:31 a. m., `dis-o10-ingles-dia` **A** (los textos en inglés y los dos consejos); 13 oct, 3:26 p. m., `dis-o10-menos-texto` **A** (sale la frase de arriba); 17 oct, 22:16:36Z, 8f 14 **A**: «aprobados tal cual los 19 textos de la lista, con «Por día» y «del mes, parejo»» (spec l. 1383) |
| C8 | El aguinaldo no entra en «Te llega al mes», «Por día» ni las horas, tampoco en diciembre. Tiene su propia sugerencia | **[24 h]** A: como hoy, no entra · B: en diciembre se suma a «Te llega al mes». **Recomiendo A:** no cambia ningún número de hoy y la sugerencia ya le da un lugar. Con B, «Por día» de diciembre se multiplica y enero cae de golpe |
| C9 | Quien cobra por quincena anota la suma de las dos, y la app tiene un solo período al mes | **[aprobado] solo la suma:** `sal_hint` y la frase nueva `ing_quin` dicen «Si te pagan por quincena, sumá las dos» (`:955`); libro, fila H1, 12 oct, 12:58 p. m.: «1 sí, 2 sí, 3 dale, 4 dale». **«Un solo período al mes» no tiene palabras de Wilmer:** es lo que hace el código (`paydays`) y lo que deja el spec l. 2193 («la quincena y la semana con su propio día de pago» después de la primera tanda). Queda como hoy |
| C10 | Montos enormes: la regla `a × d ≤ free` se garantiza hasta 9 × 10¹⁵. Más arriba es un límite conocido, como W9 | **[24 h]** A: límite conocido, sin tope (como W9, spec l. 2125) · B: un tope en los campos de monto. **Recomiendo A:** nadie gana nueve mil billones de colones; un tope trae texto y pruebas nuevas |
| C11 | La hoja del ingreso con cajitas y «Cambiar». Salen de la hoja «Si lo que te entra cambia… negocio…», «Diciembre también es para vivir» y «Llega a más tardar el 20 de diciembre…» | **[aprobado]** 12 oct, 12:48 p. m., chat de Diseño: «Hoja del ingreso: A (cajitas y Cambiar) / Textos que salen: salen los dos» (libro, fila H1; la tercera frase sale «con A», según la página). PF5, 12 oct: «el tab de lo que llega al mes, tiene el diseño viejo, no veo cajitas como en el resto del app, y veo mucho texto.» 17 oct, 8f 8 B: «en la v7.66 se rehace con la hoja nueva (H1 «A»)» (spec l. 1377). Las 10 frases `ing_*`: 12 oct, 12:58 p. m., «1 sí, 2 sí, 3 dale, 4 dale», con «twice a month» en `ing_quin` |
| C12 | «Cada mes» es el mismo número que «Te llega al mes» de «Tu mes» y que Ajustes | **[aprobado]** regla 6l R, «La cuenta cuadra siempre», con céntimos «Cambia ₡1 … (aprobado)» (spec l. 980–982; R aprobado el 3 oct: «la a entonces, a ver qué tal nos va», l. 963) |
| C13 | La cajita «Día de pago» muestra el día que escribiste (31), no la fecha que toca este mes (30) | **[24 h]** A: el día escrito, como Ajustes · B: la fecha que toca, como Tu plata · C: el escrito, y «este mes, el 30» debajo cuando cambian (texto nuevo). **Recomiendo A:** la hoja es para cambiar el dato; Tu plata ya dice «hasta el 30» |
| C14 | Sin el salario escolar (salió de la beta) la hoja tiene tres cajitas | **[pregunta a Wilmer, 2]** A: tres cajitas, «Aguinaldo» ancha abajo · B: cuatro, con «Horas a la semana» en la cuarta (abre el campo de U6) · C: cuatro, con «Por hora». **Recomiendo A:** menos texto. B es útil pero mueve las horas de Ajustes a dos lugares |
| C15 | La sugerencia del aguinaldo, en filas, suma exacto el aguinaldo. Orden «primero», con `A = round(aguinaldo)`: `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5)))`; `resto = A − ahorro`; `deuda = min(round(saldo de la deuda), round(resto × 0,7))`; «Para vos» = `resto − deuda`. La mitad es la del aguinaldo **ya redondeado**, no la del escrito (las dos lecturas difieren en ₡1 en algunos casos; revisión del 20 oct, versión 4, detalle 1) | **[24 h]** A: así (frente a la frase de hoy cambia ₡1 en «A tu ahorro» o «A {name}» en algunos casos con céntimos, como ya aprobó en 6l R, spec l. 982) · B: la cuenta de hoy (las filas pueden sumar ₡1 de más). **Recomiendo A:** con filas, la gente suma. La versión 3 decía «Para vos = aguinaldo redondeado − las otras dos ya redondeadas»: con un aguinaldo de ₡1,49 o menos daba «₡-1» (revisión del 20 oct, punto 1, 186 de 280,000 casos chicos). El orden «primero» nunca da negativo y siempre suma, por construcción: ahorro ≤ round(aguinaldo ÷ 2) ≤ aguinaldo, y deuda ≤ round(0,7 × resto) ≤ resto. **El reparto en sí (hasta la mitad al ahorro, 70 % del resto a la meta) queda como hoy, pendiente de W43b:** es el punto «Aguinaldo» abierto de 6e5 D (spec l. 195: «no está en el spec») y la fila W43b del libro (10 oct, «b»: «mostrámela»). No es una convención de esta versión |
| C16 | «¿Ya pagaste?» pregunta el día que te pagan, una sola vez, con los pagos de ese mes; sale al abrir la app ese día o después | **[aprobado]** 6 oct: «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste» (`docs/ESTADO.md:146` de `claude/investigacion-finerd`, y en el contexto de la tarjeta `dis-yapagaste-dia` / issue 03 del tablero, `.scratch/rediseno-a-beta/issues/03-ya-pagaste-que-dia.md`). 12 oct, chat Tablero: «Sí, entra (Recomendado)» (libro, BETA-YAPAGASTE). 13 oct, 12:20 p. m., kanban `dis-yapagaste-dia`: **A**, sin nota. **Lo que no dice:** de qué mes son «los pagos de ese mes» (pregunta 3a) |
| C17 | Las filas son las sin pagar de «Pagos de este mes», con lo que falta de cada una | **inferido.** Vale solo si la pregunta 3a queda en A. Con B, las filas son otras (los pagos del mes que empieza) y hay que definirlas |
| C18 | De qué mes son los pagos por los que pregunta, y hasta cuándo sale | **[pregunta a Wilmer, 3a]**. Ver la pregunta 3a abajo. Corrige la versión 1 de este borrador, que recomendaba «hasta que cambie el mes» con el argumento al revés: con día de pago 30, el mes que termina es el que ya se pagó |
| C19 | No sale sin deudas con saldo ni con todas las filas pagadas | **[24 h]** A: no sale · B: sale igual con «Todo pagado». **Recomiendo A:** no hay nada que preguntar |
| C20 | Qué hace «Sí» | **[pregunta a Wilmer, 4; se pregunta con su versión]**. Si la 3a queda en B, sale de esta tanda y va con la versión propia de «¿Ya pagaste?». Es una pregunta de verdad: sus palabras del 6 oct son sobre **preguntar**, no sobre que «Sí» anote pagos. Con A cambian datos y lo que ve, y trae texto nuevo para su visto bueno. Ver la pregunta 4 abajo |
| C21 | La fecha del pago anotado es hoy. **Solo aplica si la pregunta 4 queda en A** | **[24 h]** A: hoy, como «Ya pagué» (`pDate`, `:2458`) · B: el día que vencía. **Recomiendo A:** B puede meter un pago en el período anterior y cambiar «Tus pagos de este mes» cuando las deudas quedan en ₡0 (6l R6 a) |
| C22 | Un solo «Deshacer» quita todo lo que anotó «Sí». **Solo aplica si la pregunta 4 queda en A** | **[24 h]** A: un toque deshace todo · B: «Deshacer el último pago» (hoy, `undo_pay`, `:935`), uno por uno. **Recomiendo A:** quien tocó «Sí» por error espera volver a como estaba |
| C23 | La marca de «ya contestó en este período» se guarda fuera de `S` (en `localStorage`, como `KEY+'.wizPausa'`) y «Borrar todo» la borra (hoy borra `KEY`, `.wizPausa` y `.wiz`, `:3404`) | **[24 h]** (no se ve) A: fuera de `S` · B: dentro de `S`, con `SH_KEYS`, `dataSig`, `okShared` y `okFile`. **Recomiendo A:** no cambia el formato de los datos ni las copias en archivo. Costo: con dos teléfonos se preguntaría en los dos (el respaldo está apagado en la beta) |
| C24 | La bienvenida pregunta el día de pago. Hoy guarda 30 para todos (`:1787`) | **[pregunta a Wilmer, 3b]**. Sale de su **A** del 13 oct en `dis-yapagaste-dia`: la tarjeta decía el costo («la bienvenida pone el 30 para todos, así que para que sirva tendría que preguntar el día de pago (texto nuevo, con inglés, que Wilmer aprueba)», libro, BETA-YAPAGASTE). Se aparta del spec («`payday:30` para todos al salir de la bienvenida» queda para después, l. 2193; «No se arregla aquí», l. 1889). Por eso es su decisión y **no** va por la regla de 24 h |
| C25 | Horas: a todos, como última pregunta de la bienvenida; opción B; «No sé» = 40 h = 173 | **[aprobado]** 6 oct: «quedó bello, la opción recomendada definitivamente» (spec l. 1975) y «Lo que no se pregunta más»: «Horas: a todos, como última pregunta, opción B; «No sé» = 40 h = 173…» (spec l. 2210) |
| C26 | `S.hours = round(h × 52 ÷ 12)`, `h` de 1 a 112 leído con `num()`; Ajustes en horas a la semana; guardar sin tocar no cambia | **[la vio, no la dijo]** La fórmula estuvo frente a Wilmer cuando eligió B el 6 oct («quedó bello, la opción recomendada definitivamente»): `docs/investigacion/2026-10-06/horas/opciones.md` §2.2 y §2.5 (commit `0308d79`), «común a las tres». Pero **no son palabras suyas**: la escribió quien armó las opciones, y el spec la copió (l. 1991–1997 y 2028) |
| C27 | La revelación y el aviso «por hora» usan `S.hours`; las metas 8/40/173 h y la regla de 40 h de la avalancha no cambian | **[la vio, no la dijo]** Las dos cosas estaban en las opciones que vio (`opciones.md` §2.2, punto 6, y §2.8: «Recomiendo no tocarlas ahora… y mirar en la beta si alguien lo nota»). **No son palabras suyas**; el spec las copió (l. 1997 y 2030–2033) |
| C28 | Cambiar las horas en Ajustes recalcula todas las horas, también las de pagos viejos (`payHours`, `:1608`) | **Fuera de la v7.66: queda como hoy; W43b sigue abierta** (libro, fila W43b, «horas con el salario de cada pago»; 10 oct, «b»: «mostrámela»). Hoy ya pasa lo mismo al cambiar el salario. Costo dicho: si alguien baja sus horas, el tarrito puede bajar |
| C29 | Lo de U5 sale de U6: las notas `ob_h_note_d1` y `ob_h_note_dn`, la prueba 14 y la segunda mitad de la 17 | **[24 h]** A: salen, queda solo `ob_h_note` · B: se quedan escondidas para cuando vuelva U5. **Recomiendo A:** U5 salió (T059) y el código de U5 no existe |
| C30 | Sin salario, las horas dicen «—», no «0 h» | **[24 h]** A: «—», como ya hace el historial (`:2079`) cuando `hourly()` es 0 · B: «0 h», como hoy en Hoy (`:1845`). **Recomiendo A:** «0 h» es un número falso (regla 10). Solo pasa con un archivo con salario 0, o con `S.hours` vacío (revisión del 20 oct, nota 5h): vale para los dos, siempre que `hourly()` sea 0. Ajustes, con salario 0, dice «₡0» (`money(S.salary)`, `:3124`) |
| C31 | Horas viejas fuera de 1–112 a la semana (por ejemplo 1000 al mes, que hoy Ajustes acepta, `:3150`, y los archivos también, `:3205`) se muestran tal cual; solo se valida lo que la persona escribe | **[24 h]** A: se muestran tal cual (1000 al mes → «231») · B: se recortan a 112 al abrir la app (cambia el dato sin que lo toque). **Recomiendo A:** no cambia datos solos; si la persona guarda, entra la regla 1–112 (conflicto 12). Si `S.hours` no es un número mayor que 0 (vacío, 0, negativo o texto, solo con datos tocados a mano), la fila de Ajustes dice «—», como hoy con `fmtIn`; nunca «−1» ni «NaN». Con `S.hours` mayor que 0 y menor que 2,17 (por ejemplo 2 al mes, que hoy Ajustes acepta) la fila dice «0», tal cual, porque `round(S.hours × 12 ÷ 52)` da 0 (revisión del 20 oct, versión 4, detalle 3) (revisión del 20 oct, punto 4) |
| C32 | La cajita del aguinaldo muestra el monto solo si es de este año (`S.aguiYear`); si es de otro año, sale vacía para anotarlo | **[24 h]** A: solo el de este año, como ya hace el paso de Hoy (`:2599`) · B: el último anotado, como hoy la hoja (`:3143`). **Recomiendo A:** en octubre de 2027 la sugerencia no puede repartir el aguinaldo de 2026. **inferido**, no corrido (conflicto 18) |
| C33 | «A {name}» de la sugerencia del aguinaldo es la deuda que sugiere «Me cayó plata extra» (`extraTarget()||targetDebt()`), no `targetDebt()` | **[24 h]** A: la de «Me cayó plata extra» · B: como hoy, `targetDebt()` (la primera de «Lo de más va a»). **Recomiendo A:** el aguinaldo también es plata de más, y si el plan ya termina una deuda este mes, mandarle el aguinaldo a esa deuda no sirve. Cambia lo que ve la persona en algunos estados (en 21 de 61 de la revisión del 20 oct, punto 2). El reparto del aguinaldo no está en el spec (l. 195) ni aprobado, así que no se aparta de nada que Wilmer aprobó. **Excepción:** si las únicas deudas que quedan tienen solo céntimos (8e.7), `extraTarget()||targetDebt()` no da ninguna y la sugerencia va sin fila «A …», como sin deudas con saldo; «Me cayó plata extra» sí sugiere esa deuda (sigue hasta `live[0]`, `:2487`). Ahí no se comparan (revisión del 20 oct, versión 4, detalle 2) |

**Cuenta:** 33 convenciones. 9 aprobadas (C1, C2, C3, C7, C9 solo la suma, C11, C12, C16, C25); 2 «la vio, no la dijo» (C26, C27); 1 inferida (C17); 4 en la tanda (C6, C14, C18, C24 = preguntas 1, 2, 3a y 3b); 1 que se pregunta con su versión (C20 = pregunta 4); 15 por la regla de 24 h; 1 fuera de la v7.66 (C28).

### Las preguntas para Wilmer (tanda: 1, 2, 3a y 3b)

**1 · «Por día» (C6).** «Por día» dice cuánto te toca cada día si repartís parejo lo que te queda: ₡41,292 entre 30 días son unos ₡1,300. ¿Lo ve todo el mundo, también quien gana por día?
- **A (recomendada):** sí, todos, cada uno con el período de su día de pago. *Por qué:* no pide nada nuevo; el ingreso por día (U5) salió de la beta y ninguna de las personas dijo que gana así (T062).
- **B:** «Por día» no entra para nadie hasta oír al barbero (X3); mientras, la cajita de los días queda sola. Ojo: B le quita «Por día» **a todos**, y va contra lo que ya aprobaste (S1b, 10 oct, y los textos de 8f 14 A, 17 oct).

**2 · La hoja «Lo que te llega al mes» (C14).** Iba a tener 4 cajitas: cada mes, día de pago, aguinaldo y salario escolar. El salario escolar salió de la beta. ¿Cuántas quedan?
- **A (recomendada):** 3; el aguinaldo va ancho abajo. *Por qué:* menos cosas en la hoja, y no agrega nada.
- **B:** 4; la cuarta es «Horas a la semana» y abre ese dato.

**3a · «¿Ya pagaste?»: ¿de qué mes? (C17, C18).** Si te pagan el 30, ¿«¿Ya pagaste?» pregunta por los pagos del mes que termina o por los del mes que empieza? Ejemplo: te pagan el 30 de octubre y tu tarjeta vence el 15.
- **A:** el mes que termina: pregunta por el pago del 15 de octubre, el que ya pagaste con la plata del 30 de setiembre. Cabe en la v7.66, sin cuenta nueva. Solo acierta cuando te pagan antes de los vencimientos.
- **B (recomendada):** el mes que empieza: pregunta por el pago del 15 de noviembre, el que paga la plata del 30 de octubre. *Por qué:* es lo que sirve. *Costo, en palabras simples:* cambia lo que decidiste el 14 oct: «¿Ya pagaste?» sale de la v7.66, con una versión y un cierre más (más o menos un día). Es cuenta nueva (el plan de noviembre antes del 1 y a qué mes cuenta un pago anotado el 30 de octubre), con su revisión de la matemática. El resto de la v7.66 («Por día», la hoja del ingreso y las horas) no espera.
- **Mi recomendación cambió** desde la versión 1 de este borrador.

**3b · El día de pago en la bienvenida (C24).** Hoy la bienvenida guarda el 30 para todos. ¿Se agrega un campo «Día de pago» en la pantalla del ingreso (al lado del monto, no es un paso nuevo; texto nuevo), y en qué versión?
- **A (recomendada):** sí, junto con «¿Ya pagaste?»: con la 3a en B, en su versión propia; con la 3a en A, en la v7.66. *Por qué:* sin el día real, la pregunta llega el día que no es, y «Hasta tu día de pago» también está mal para quien no cobra el 30. Es lo que trae tu A del 13 oct en `dis-yapagaste-dia`.
- **B:** no; queda el 30 para todos hasta después de la primera tanda, como dice el spec (l. 2193). Quien cobra otro día lo cambia en Ajustes.
- A **se aparta del spec** (l. 2193 y l. 1889): por eso es tu decisión y no va por la regla de 24 h.

**4 · Qué hace «Sí» (C20). Se pregunta con su versión.** Si la 3a queda en B, esta pregunta sale de esta tanda y va con la versión propia de «¿Ya pagaste?». Ejemplo: la app pregunta «¿Ya pagaste?» con tres pagos (₡25,000, ₡40,000 y ₡18,500) y tocás «Sí».
- **A:** la app anota los tres de una vez, con esos montos, como si tocaras «Ya pagué» en cada uno. *Costo:* cambia tus datos sin que veas cada monto; trae texto nuevo y un «Deshacer» que quite los tres (C21 y C22).
- **B:** la app te lleva a «Pagos de este mes» y anotás cada uno como hoy. **Choca con la 3a B:** «Pagos de este mes» cuenta por mes del calendario (`:1737`); el 30 de octubre muestra los pagos de octubre, no el del 15 de noviembre por el que preguntó la 3a B. Con la 3a en B, B necesita la misma cuenta nueva.
- Sin recomendación todavía: depende de la 3a. Con la 3a en A, recomiendo B (sin cuenta ni dato nuevo, y no se anota nada que no viste).

### Se decide con la recomendada (regla de 24 h) y se avisa

- C4 · La división de la hoja de «Por día» va hacia abajo: ₡1,376.40 → ₡1,376.
- C5 · Sin plata para repartir (sin lo básico, ₡0 o menos, o menos de ₡100 por día), la cajita «Por día» no sale.
- C8 · El aguinaldo no se suma a lo que te llega al mes, ni en diciembre.
- C10 · Arriba de 9 mil billones la cuenta de «Por día» puede pasarse por redondeo; queda como límite conocido.
- C13 · La cajita del día de pago dice el día que escribiste: 31 en noviembre dice 31, no 30.
- C15 · Las filas de la sugerencia del aguinaldo suman exacto el aguinaldo (₡1 de diferencia con la frase de hoy en algunos casos).
- C33 · La sugerencia del aguinaldo nombra la misma deuda que «Me cayó plata extra».
- C19 · Sin deudas con saldo o con todo pagado, no pregunta «¿Ya pagaste?».
- C21 · Solo si la pregunta 4 queda en A: el pago anotado con «Sí» lleva la fecha de hoy.
- C22 · Solo si la pregunta 4 queda en A: un «Deshacer» quita todo lo que anotó «Sí».
- C23 · Si ya contestaste, no vuelve a preguntar en este teléfono. «Borrar todo» lo olvida.
- C29 · Sale de la pregunta de horas lo que era para quien gana por día.
- C30 · Sin salario, las horas dicen «—» y no «0 h».
- C31 · Si tenías guardadas unas horas raras (por ejemplo 1000 al mes), se muestran tal cual; solo se revisa lo que escribás.
- C32 · La cajita del aguinaldo muestra solo el de este año; el del año pasado no se usa para la sugerencia.

### Fuera de la v7.66

- C28 · Cambiar las horas recalcula todo el historial, como hoy con el salario. W43b sigue abierta.

---

## 3. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo, escritas por quien no construye, desde este texto y el spec, no desde el JS. Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`, como `mathcheck.py:2`), y se lee valor por valor.

**Archivo nuevo:** `pruebas/tumescheck.py` (nombre propuesto), con `assert`. Su modelo de la cuenta del mes se escribe aparte, como `partes()` y `dias_del_periodo()` de `pruebas/rtest.py:160–185` (se puede copiar la idea, no importar el JS). `mathcheck.py` no cambia su modelo de `simulate`; se le agrega K4 solo si la pregunta 3a queda en B o la 4 en A. `presupuestocheck.py` no cambia (la página PRO no está en la beta); se corre como control.

### K1 · «Por día» (N1, N2)
- **Escenarios** (unos 400 al azar con semilla fija + fijos): día de pago 1, 15, 24, 28, 29, 30 y 31; hoy = día de pago, el día antes, el día después, 28 feb 2027, 29 feb 2028, 31 dic y 1 ene; ₡ y $; salario con céntimos (₡452,317.48); con y sin lo básico; con deudas con saldo y con todas en ₡0 y pagos en el período; ahorro y gastos del año; fronteras ₡2,999 y ₡3,000 en 30 días, ₡3,099 y ₡3,100 en 31; ₡45,000 en 28, 30 y 31 días; negativo; 9 × 10¹⁵ − 1; salario ₡302,999.50 con lo básico ₡300,000 en 30 días (cajita ₡100; con M5, sin cajita) y ₡344,999.50 con lo mismo (₡1,500; con M5, ₡1,400): sin estos dos, ningún caso fijo atrapa M5 (revisión del 20 oct, punto 3).
- **Se lee de la pantalla:** la cajita, las tres cifras de la hoja, el total de «Tu mes», «Lo que te queda» de arriba, la cajita «Hasta tu día de pago» de Hoy y la de los días.
- **Invariantes:** cajita = fila «Redondeado» = modelo; hoja fila 1 = total de «Tu mes» = Hoy; `a × d ≤ free`; `a % 100 = 0` en ₡; `free − a × d ≤ st × d − 1` (en colones, `100 × d − 1`); `{n}` = largo del período, y = la cajita de los días solo el día de pago; sin cajita en los casos de C5; sin «Por semana» en ninguna pestaña ni en el recorrido.
- **Mutaciones que tienen que fallar:** M1 ÷ `daysToPayday()` en vez de `paydays().days`; M2 `Math.round` en vez de `floor`; M3 `st = 1000`; M4 `st = 100` también en dólares; M5 `S.salary` sin redondear en vez de `p.inc` (falla con un salario de ,5 en la frontera de una centena); M6 días del mes del calendario en vez del período (hoy 3 oct, día de pago 24, ₡45,000: 30 días dan ₡1,500 y 31 dan ₡1,400); M7 la hoja con `round` en la división (según C4). **No es mutación:** quitar el `floor` de adentro (es equivalente por debajo de 9 × 10¹⁵).

### K2 · La hoja «Lo que te llega al mes» (N4)
- «Cada mes» = «Te llega al mes» de «Tu mes» = Ajustes, en los 7 ejemplos de `sample()` (`:1501`), con céntimos y con 8 cifras.
- «Día de pago» según C13, con 31 en noviembre y en febrero.
- La sugerencia: las filas suman la cajita del aguinaldo en casos con la meta con saldo ₡10,000.50, el ahorro con céntimos, el aguinaldo con céntimos, sin lo básico, el ahorro lleno y sin deudas. «A {name}» = la deuda que sugiere «Me cayó plata extra» (C33), con un estado donde el plan termina una deuda este mes (bola de nieve, ₡60,000 al mes, Visa ₡30,000 con mínimo ₡5,000 y Banco ₡500,000 con mínimo ₡20,000: nombra Banco). Sin comparar «A {name}» cuando las únicas deudas tienen solo céntimos (una deuda de ₡0,40 y su pago del mes: sin fila «A …»; excepción de C33). Aguinaldo ₡2,270,446.61, sin ahorro, la meta con saldo ₡2,805,031.50: «A tu ahorro» ₡1,135,224 y «A {name}» ₡794,656 (con la mitad del escrito daría ₡1,135,223 y ₡794,657: tiene que fallar). Aguinaldo de ₡1,22 con ₡0,50 al ahorro y la meta con saldo ₡0,50: ninguna fila negativa (C15). Aguinaldo de ₡650,000 guardado en 2026, visto el 14 oct 2027: la cajita sale vacía y no hay sugerencia (C32).
- Guardar en la hoja = guardar en Ajustes: mismo `S` (comparado entero) con «1.234.567», «₡700,000», «15,5», «31» y 0.
- **Mutaciones:** «Para vos» como hoy (`ag − ahorro − meta` sin redondear: falla con ₡10,000.50); el salario + 1 al guardar; el día sin redondear; el aguinaldo sin `aguiYear` (solo se ve con el caso de otro año); C15 escrito como en la versión 3 (falla con ₡1,22); «A {name}» con `targetDebt()` (falla con Visa y Banco).

### K3 · «¿Ya pagaste?» (N5; se escribe cuando Wilmer conteste las preguntas 3a y 4)
- **Cuándo sale, tabla de verdad:** día de pago hoy, ayer, hace 10 días; ya contestó en este período o en el anterior; deudas con saldo o todas en ₡0; filas pendientes o todas pagadas; día de pago 30 con la tarjeta que vence el 15, con la app abierta el 30, el 31 y el 2 del mes siguiente: con A pregunta por el 15 del mes que termina, con B por el 15 del que empieza (la prueba tiene que fallar con la otra respuesta); recargar el mismo día; «Borrar todo».
- **Filas:** = las sin pagar de «Pagos de este mes» = el número grande de Hoy para la primera; con un pago a medias, lo que falta.
- **«Sí» contra «Ya pagué» (solo si la pregunta 4 queda en A):** el `S` que deja «Sí» = el que dejan los «Ya pagué» uno por uno con la hoja sin tocar (sin comparar `id`), en todos los órdenes de las filas. Casos: pago a medias, préstamo con póliza (`insLeft`), compra a cuotas, tasa supuesta y «No la sé» (U2), dólares, la deuda de la bienvenida.
- **Después:** «Tu mes» ✓, Hoy «Todo lo de este mes está pagado» con su total, `monthPayments()` sin filas pendientes, `hoursFloor()` y logros iguales a los de uno por uno; «Deshacer» deja `dataSig()` (`:1560`) igual que antes de «Sí» (según C22).
- **Mutaciones:** fecha = el día que vencía; monto = la parte entera en vez de lo que falta (falla con pago a medias); intereses en 0 (falla con U2); marca por mes del calendario en vez de por período (día de pago 24: contestó el 24 de setiembre y el 3 de octubre pregunta otra vez); sin mirar si hay deudas con saldo (pregunta con todo en ₡0); «Borrar todo» sin borrar la marca.

### K4 · `mathcheck.py` (solo si la pregunta 3a queda en B o la 4 en A)
- Con la 3a en B: un modelo aparte del plan del mes que empieza, antes de que empiece, y de a qué mes cuenta un pago anotado el día de pago; comparado con lo que la pregunta muestra y con «Pagos de este mes» el día 1. Mutación: el pago del día 30 cuenta para el mes de su fecha (como hoy, `:1695`).
- Con la 4 en A: en la familia de la fecha quieta (`fq_casos`, `mathcheck.py:159`), un caso donde todos los pagos del mes se anotan el mismo día en cualquier orden: los saldos de fin de mes y el plan dan lo mismo que anotados en días distintos. Su modelo es el de `fq_armar` (`:174`), sin código nuevo de la app.

### K5 · Horas (N6)
- Las pruebas 1, 2, 5, 11, 12 y 13 de U6 (spec l. 2083–2096).
- Nueva: la revelación = la cajita de Hoy justo después de `onbFinish`, para `h` en 1, 20, 40, 48, 60, 112 y «37,5» (→ 38), con tres pares de deuda e ingreso; y = el centro de «Debés en total».
- Nueva: con `S.hours = 260`, ¿Y si…?, Armá tu plan (la regla de 40 h sigue en 40), CSV e historial usan 260.
- **Ojo:** las mutaciones de `S.hours` (4,33, 4, 4,345, `floor`, sin redondear) las atrapa la prueba 1 de U6, no la nueva de la revelación: las tres pantallas usan el mismo `S.hours`. No quitar la prueba 1 (revisión del 20 oct, nota 5e).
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
5. **El contador de pasos.** U6 pide «Paso 4 de 4»; el código dice `total:3` (`:1780`). Si el día de pago va en la pantalla del ingreso (pregunta 3b), el contador sigue en 4. Si fuera un paso nuevo, serían 5 y U6 cambia.
6. **El día de pago de la bienvenida.** «¿Ya pagaste?» necesita el día real. La bienvenida guarda 30 (`:1787`); el spec dice «No se arregla aquí» (l. 1889) y deja «`payday:30` para todos al salir de la bienvenida» para después de la primera tanda (l. 2193). El issue 03 dice que, para que sirva, la bienvenida tendría que preguntarlo. Wilmer eligió A en `dis-yapagaste-dia` sabiendo ese costo: preguntar el día es su decisión y se aparta del spec. Se pregunta en la 3b; no va por la regla de 24 h.
7. **Mes del calendario contra período.** «Pagos de este mes» cuenta por mes del calendario (`:1737`, `monthRegular` `:1695`; spec l. 983) y la pregunta sale por período (`:1949–1950`). Con día de pago 30, la pregunta sale el 30 y el 31 por los pagos de **octubre**, que ya salieron de la plata de setiembre, y nunca pregunta por los de noviembre, que son los que paga la plata del 30. Pregunta 3. **Frena solo «¿Ya pagaste?».**
8. **La sugerencia del aguinaldo no suma.** `aguiPlanText` (`:2042`) puede dar filas que suman ₡1 más que el aguinaldo (calculado: ₡100,000 da 50,000 + 10,001 + 40,000). Además, el spec dice que el reparto «no está en el spec» (l. 195); queda como hoy, pendiente de W43b. C15 (24 h) arregla solo el ₡1.
9. **El salario escolar.** La hoja A tiene cuatro cajitas con «Salario escolar» (`ing_esc`, NOTAS de H1 §1 y §5), pero PM9 y P35 salieron de la beta (T059, l. 2171). Pregunta 2.
10. **`ing_quin` en inglés.** Las NOTAS de H1 (§5) dicen «If you are paid every two weeks, add both.». Lo aprobado es «twice a month» (12 oct, 12:58 p. m., «1 sí»; spec l. 1255). `sal_hint` en inglés ya lo dice (`:1363`). Se usa «twice a month».
11. **Dos «días de pago».** Ajustes muestra el día escrito (`:3124`); Tu plata y Hoy, la fecha que toca (`:2014`, `:1843`). Con 31 en noviembre: «31» contra «hasta el 30» (NOTAS de H1, duda 4). C13 (24 h).
12. **Horas viejas fuera de rango (C31, 24 h).** Hoy Ajustes guarda horas al mes sin rango (`:3150`) y los archivos aceptan cualquier número mayor que 0 (`:3205`). Un valor como 1000 al mes se vería como 231 a la semana, fuera de 1–112. U6 no dice qué pasa al abrir Ajustes con ese valor. C31: se muestran tal cual y solo se valida lo que la persona escribe.
13. **«0 h» sin salario.** Con salario 0, Hoy dice «0 h» (`:1811`, `:1845`); el historial dice «—» (`:2079`); «Debés en total» no muestra horas (`:1960`); y Ajustes dice «₡0» en el salario (`money(S.salary)`, `:3124`). Las horas de Ajustes salen con `fmtIn` (`:2635`): con un 0 dirían «0», no «—». C30 (24 h).
14. **Montos enormes.** La invariante de «Por día» falla desde unos 10¹⁶ (calculado en node) y los campos no tienen tope (`:2442`). C10 (24 h).
15. **Pruebas que esperan «Por semana».** `rtest.py` r13 (`:24`, `:772`), `v734test.py`, y las pruebas 2 y 3 de U5 (spec l. 1948–1949). Las de U5 ya no aplican; las otras se ponen al día.
16. **Horas del historial.** El libro tiene abierta W43b («horas con el salario de cada pago»). Con U6, cambiar las horas mueve las horas de todos los pagos viejos (`:1608`). C28: queda como hoy, fuera de la v7.66.
17. **«Deshacer».** Hoy deshace solo el último pago (`undo_pay`, `:935`). Si «Sí» anota varias filas (pregunta 4 en A), no alcanza. C22 (24 h).
18. **El aguinaldo de otro año (C32, 24 h).** **inferido:** la hoja muestra `S.aguinaldo` sin mirar `S.aguiYear` (`:3143`); el paso de Hoy sí lo mira (`:2599`). En octubre de 2027 la cajita mostraría el de 2026. No lo corrí.

---

## Fotos que hacen falta

Cada opción de las preguntas, a 440 y a 320 px, de día. La app no tiene estas pantallas: salen de una maqueta sobre la v7.64, con reloj fijo.

- **1 A:** Tu plata; ₡41,292 que te quedan, día de pago 24, hoy 5 oct; las dos cajitas: «Por día · unos ₡1,300 · del mes, parejo» y «Hasta tu día de pago · 19 días».
- **1 B:** Tu plata; los mismos datos; sin «Por día» para nadie, la cajita de los días sola y ancha.
- **C5 (24 h, para el aviso):** Tu plata con poco que repartir: ₡2,999 que te quedan en 30 días; sin «Por día», la cajita de los días sola y ancha.
- **2 A:** la hoja «Lo que te llega al mes», abierta desde «Te llega al mes»; ₡650,000, día 30, aguinaldo ₡650,000; tres cajitas con el aguinaldo ancho y la sugerencia en filas.
- **2 B:** la misma hoja y datos; cuatro cajitas, la cuarta «Horas a la semana · 40».
- **3a A:** Hoy el 30 de octubre; día de pago 30; una tarjeta que vence el 15, sin anotar el pago de octubre; la pregunta con el pago del 15 de octubre.
- **3a B:** Hoy el 30 de octubre; mismos datos, con el pago de octubre ya anotado; la pregunta con el pago del 15 de noviembre.
- **3b A:** la pregunta del ingreso de la bienvenida con el campo «Día de pago» al lado (fila de dos campos), vacío y con un error.
- **3b B:** la pregunta del ingreso como hoy, sin el campo.
- **4 (con su versión):** las dos fotos se hacen cuando se sepa la 3a. A: Hoy con la pregunta de tres pagos (₡25,000, ₡40,000 y ₡18,500) y, después de «Sí», «Todo lo de este mes está pagado» con «Deshacer». B: después de «Sí», «Pagos de este mes» abierta, con la primera fila elegida y los pagos del mes que diga la 3a.

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que «el recibo» del encargo es hoy «Tu mes», porque el recibo no existe desde la v7.57.
  - Que la v7.65 se construye antes y no cambia `monthParts`, `freeCash`, `paydays`, `monthPayments` ni `payConfirm`. Su borrador dice que «Por día» espera a la v7.66; no leí su código, porque no existe todavía.
  - En la versión 1 supuse que «los pagos de ese mes» eran las filas de «Pagos de este mes». Era la lectura más barata y, con día de pago 30, la equivocada. Ahora es la pregunta 3a y C17 queda como inferido.
  - Que el archivo del tablero es `docs/tablero/llegar-al-30.md`: el que nombra el encargo no existe en esa rama.
- **Qué pesé más:** que cada número nuevo salga de una función que ya existe (`freeCash`, `paydays`, `monthPayments`, `payConfirm`, `hourly`), para que nada pueda decir dos cosas distintas. Por eso recomiendo B en casi nada.
- **Dónde tengo dudas:**
  - La pregunta 3a es la que más pesa. En la versión 1 razoné al revés: recomendé «hasta que cambie el mes», que con día de pago 30 pregunta por el mes ya pagado. Lo corrigió la primera revisión independiente.
  - En la versión 1 usé sus palabras del 6 oct para defender que «Sí» anote. Esas palabras son sobre preguntar. Ahora la 4 es una pregunta que va con la versión de «¿Ya pagaste?», y su recomendación depende de la 3a.
  - La nota ambigua de O10 («poner 1376 no?») puede cambiar C2 y C3.
  - El orden de las filas no debería cambiar lo que anota «Sí»; lo inferí del comentario de `:1732–1735` y no lo corrí.
- **Lo que comprobé, y lo que eso vale:** las cuentas de U6 (ida y vuelta de 1 a 112), la suma de la sugerencia del aguinaldo, la invariante de «Por día» con montos enormes y los ejemplos de ₡41,292, ₡2,999, ₡3,000 y ₡45,000, con scripts de node aparte (`…/scratchpad/chk766.js` y, con semilla fija 766, `…/scratchpad/chk766-semilla.js`; dos corridas dieron la misma salida). **Esos scripts copian las fórmulas del código: no pueden fallar contra el código.** Solo muestran cómo se portan las fórmulas (el ₡1 del aguinaldo, el límite de 10¹⁶). No corrí la app ni ninguna prueba del repo. Que `new Date(2026, 9, 15.5)` cae en el 15 (node).
- **Lo que no pude comprobar:** el iPhone; el código de la v7.65; las palabras de Wilmer del 12 oct sobre la quincena (no están en git); las fotos de las tarjetas O10 y la página H1 (las leí como texto); la página `tanda764` (leída como texto, no vista).
- **Sesgos posibles:** escribí desde lo que el código ya hace, y eso empuja a «dejarlo como hoy». Preguntar el día de pago (C24) va contra lo que el spec dejó para después; lo presento como decisión de Wilmer (su A del 13 oct), no como mía. Con B en la pregunta 3a recomiendo sacar «¿Ya pagaste?» de la v7.66: es una recomendación de recorte que él no pidió.
- **Regla 11 (skills):** no cargué ninguno. Es un borrador en Markdown para el repo, no una página, gráfico ni documento publicado; ningún skill de la lista aplica.
- **Regla 12:** la versión 1 tuvo una primera revisión independiente (veredicto: todavía no para Wilmer); esta versión 2 aplica sus arreglos y **no se ha vuelto a revisar**. Las comprobaciones de §3 no están escritas ni vistas fallar.
