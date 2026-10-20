# Borrador del spec de la v7.67 «¿Ya pagaste?» (versión 1, 20 oct)

**Qué es:** la regla de cada número y de cada momento de «¿Ya pagaste?» y del día de pago en la bienvenida. Es texto para el spec. No toca la app, las pruebas ni el spec. No se ha construido nada.
**Base leída:** rama `proto/v764`, commit `f4a47a6`, caché `homecoming-v7.64`. Todas las líneas `:N` son de esa copia (`…/scratchpad/w764/app/index.html`; la línea 665, `const WEBP=`, no se imprimió). Las de `mathcheck.py` son de la misma copia (418 líneas; la de `claude/dreamy-faraday-wt46rh` tiene 115 y no trae la fecha quieta).
**Las líneas se van a correr.** La v7.65 está en construcción en `proto/v765` y toca la hoja «Ya pagué» (P33: `shPay` :2455–2460, `payConfirm` :2477), ¿Y si…? (:1906), el paso 2 de Armá tu plan y el diccionario (:~800–1470). La v7.66 todavía no existe y va a tocar la bienvenida (U6, horas: :1773–1794, `total:3` en :1780 pasa a 4), Tu plata (`weekAmount` :2005 → «Por día»), la hoja del ingreso (:3136–3143), Ajustes (:3150) y el diccionario. Todo número de línea de este borrador mayor que ~800 se mueve; los nombres de función no.
**De dónde sale:** de N5, C16 a C24, K3, K4, la pregunta 4 y los conflictos 5, 6, 7 y 17 del borrador de la v7.66 (`docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`, versión 5, `275765a`). Esas partes pasaron por la revisión de la matemática **sin** la respuesta 3aB; la revisión dejó «¿Ya pagaste?» fuera de su ronda (`/mnt/project-files/revision/v766-revision-tumes-2026-10-20.md`, encabezado: «Fuera de esta ronda: «¿Ya pagaste?» (N5, K3, K4)»). Todo lo de abajo es nuevo y **no está revisado**.

## Lo que decidió Wilmer

En la tanda de la v7.65 y la v7.66 (`https://claude.ai/artifact/RP1qV32fdU9GYcPEbghquG`), escrito en el hilo de Diseño el 20 oct a las 01:56:57Z (7:56 p. m. CR del 19 oct): **«1A 2A 3A 4A 5A · v7.66: 1A 2A 3aB 3bA»** (aviso A079, `docs/avisos.md:87`).
- **3aB**, con el texto de la opción que eligió: «El mes que empieza: pregunta por el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre.» Y el costo que aceptó: «“¿Ya pagaste?” sale de la v7.66 y va en una versión propia […] Hay que calcular de nuevo cosas que hoy la app no calcula (el plan de noviembre antes del 1), con su revisión de la matemática».
- **3bA**: «Sí, junto con “¿Ya pagaste?”: si la 3a es B, en su versión propia». La página decía: «Esto agrega un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés.»
- La página avisaba lo que falta: «Falta una pregunta: qué hace el botón «Sí» de «¿Ya pagaste?». Te la traigo después, con sus fotos […] Con ella van dos detalles más: la fecha del pago anotado y el «Deshacer».» Y en 3b: «el del día todavía no está escrito» (el texto del error).
- Las notas 7 y 8 de la v7.66 («Sin deudas con saldo, o con todo pagado, no pregunta» y «Si ya contestaste […] no te lo vuelve a preguntar hasta tu próximo día de pago. Esto vale por teléfono […] «Borrar todo» lo olvida») iban «con la recomendada si no decís nada». No dijo nada en contra. Siguen siendo **[24 h]**, no palabras suyas.

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[la vio, no la dijo]**: estuvo en una página u opción que eligió, pero no son palabras suyas.
- **[24 h]**: no va como pregunta. Se decide con la recomendada y se le avisa (Wilmer, 14 oct, «La regla de las 24 horas: sí»).
- **[pregunta a Wilmer]**: va en la tanda de §3.
- **inferido**: lo deduzco de leer código o documentos; no lo corrí ni lo dijo nadie.
- **corrido**: salió de `ejemplos767.py` (en esta carpeta), que corre las funciones de la v7.64 con reloj fijo en Chromium. **No es una prueba:** usa el código que se quiere probar y no puede fallar contra él. Muestra qué hace hoy la app en cada caso.

---

## 0. Lo que no cambia

- **El motor:** `simulate` (:1633), `monthSplit` (:1689), `rank` y `dueMin` no se tocan. El modelo de `simulate` en `mathcheck.py` no cambia.
- **El período:** `paydays()` (:1949–1950) no cambia: va del último día de pago (incluido) al siguiente; un día que no existe en el mes pasa al último día. **Corrido:** 240 momentos (80 fechas al azar con semilla 767 y fijas, a las 00:05, 10:00 y 23:55 de Costa Rica) dan lo mismo en `paydays()` y en un modelo aparte escrito desde esa frase.
- **La cuenta del mes:** `monthParts` (:1755–1757) y `freeCash` (:1758) no cambian. En particular la regla 6l R6 a («Tus pagos de este mes», sin deudas con saldo) sigue contando **por la fecha del pago**, desde el último día de pago (spec l. 983–984). Ver N7.
- **«Pagos de este mes»** sigue siendo del mes del calendario (`monthPayments`, :1731–1748; spec l. 151). Lo nuevo le pasa el mes como dato; no cambia lo que muestra hoy.
- **Ajustes** (`setSave`, :3152) sigue guardando el día como hoy (Y23).

---

## 1. Los números, uno por uno

### N1 · «El mes que empieza»

- **Qué significa:** el mes cuyos pagos cubre la plata que te llega este día de pago.
- **Regla propuesta (Y3):** `mesQueEmpieza()` = el mes del calendario cuyo **día 1** cae en el período `[paydays().last, paydays().next)`. En `AAAA-MM`.
- **Por qué existe siempre y es uno solo:** un período mide un mes, de un día al mismo día del mes siguiente (o al último, si no existe). Contiene exactamente un día 1. **Comprobado con un modelo aparte** (Python, desde el texto del spec, sin el JS): los 33,976 períodos de los días de pago 1 a 31, cada día de 2026 a 2028, tienen un solo día 1 (0 fallas). Así cada mes del calendario se pregunta en un solo período, y ningún mes se salta.
- **Ejemplos** (modelo; el período coincide con la app):

| Día de pago | Hoy | Período | Mes que empieza |
|---|---|---|---|
| 30 | 30 oct 2026 | 30 oct – 30 nov | noviembre |
| 30 | 31 oct 2026 | 30 oct – 30 nov | noviembre |
| 30 | 1 nov 2026 | 30 oct – 30 nov | noviembre (ya empezó: las filas son las reales) |
| 31 | 30 nov 2026 | 30 nov – 31 dic | diciembre |
| 31 | 31 dic 2026 | 31 dic – 31 ene | enero 2027 |
| 30 | 28 feb 2027 | 28 feb – 30 mar | marzo |
| 30 | 29 feb 2028 | 29 feb – 30 mar | marzo |
| 1 | 1 nov 2026 | 1 nov – 1 dic | noviembre (el mismo mes) |
| 15 | 15 oct 2026 | 15 oct – 15 nov | noviembre |
| 24 | 3 oct 2026 | 24 set – 24 oct | octubre |

- **Lo que no dijo Wilmer:** su ejemplo es el día 30. Con el día 15, esta regla pregunta el 15 de octubre por **todo** noviembre (el préstamo del 10 y la tarjeta del 20), y nunca por la tarjeta del 20 de octubre en ese día (esa ya se preguntó el 15 de setiembre). Ver Y3 y conflicto 4.

### N2 · Cuándo sale y cuándo deja de salir

- **Qué significa:** el día que te pagan, o la primera vez que abrís la app después, una tarjeta en Hoy te pregunta si ya pagaste lo del mes que empieza.
- **Regla propuesta.** La tarjeta sale en Hoy si se cumplen todas:
  1. la marca guardada (fuera de `S`, `KEY+'.yaPagaste'`) **no** es `mesQueEmpieza()` (Y5);
  2. hay alguna deuda con saldo (`d.balance > .005`) (Y6);
  3. las filas de N3 tienen al menos una sin pagar con monto mayor que 0 (Y6);
  4. **no queda nada sin pagar del mes de hoy** en «Pagos de este mes» (`monthPayments().every(x => x.paid || !(x.amount > 0))`), **o** el mes que empieza ya es el mes de hoy (Y7);
  5. no estás en la bienvenida, Armá tu plan, el recorrido de Hoy ni con datos de ejemplo, como las tarjetas de instalar y de copia (`nudgeCard`, :2146) (Y15).
- **Deja de salir** cuando contestás («Sí» o «Todavía no»): se guarda la marca = `mesQueEmpieza()`. Vuelve en el siguiente período.
- **Por qué la marca es el mes y no la fecha del día de pago:** si cambiás el día de pago en Ajustes después de contestar, el mes que empieza casi nunca cambia, y no te pregunta dos veces lo mismo. Ejemplo: contestaste el 30 de octubre (día 30, marca `2026-11`); el 2 de noviembre ponés día 15: el período es 15 oct – 15 nov, el mes sigue siendo noviembre, no sale. Con la marca = `localISO(paydays().last)` (lo que proponía la v7.66, N5a) saldría otra vez (`2026-10-15` ≠ `2026-10-30`).

| Caso | Qué pasa |
|---|---|
| Día de pago hoy, octubre pagado | Sale con lo de noviembre |
| Día de pago hoy, falta algo de octubre | No sale. Hoy ya muestra lo de octubre con «Ya pagué». Sale cuando lo anotás o el 1 de noviembre (Y7) |
| Día 31 en noviembre | El período empieza el 30: sale el 30 con lo de diciembre |
| Día 30 en febrero | Sale el 28 (o el 29 en 2028) con lo de marzo |
| Te pagan el 1 | Sale el 1 con las filas reales del mes (no hace falta proyectar) |
| Te pagan el 15 | Sale el 15 con lo del mes siguiente, si el mes de hoy ya está pagado (N1) |
| Abrís la app por primera vez en el período el 3 de noviembre | Sale con las filas reales de noviembre que falten |
| Recargar sin contestar | Sale otra vez (la marca se guarda al contestar, no al mostrar) |
| Recargar después de contestar | No sale |
| «Borrar todo» | Borra la marca (:3404 hoy borra `KEY`, `.wizPausa` y `.wiz`; se agrega `.yaPagaste`) |
| Terminaste la bienvenida en este período | No sale hasta el siguiente: `onbFinish` guarda la marca (Y15) |
| Sin plan armado (solo la deuda de la bienvenida) | Sale igual, con esa deuda (Y16) |
| Sin deudas con saldo, o todo lo del mes que empieza pagado | No sale (Y6) |
| Dos teléfonos | Pregunta en los dos (marca por teléfono; el respaldo está apagado en la beta) |
| Datos de ejemplo | No sale |
| Con la tarjeta de instalar o de copia pendiente | Sale «¿Ya pagaste?» sola; las otras esperan a que la contestés (Y14) |

### N3 · Las filas: el plan del mes que empieza, antes de que empiece

- **Qué significa:** cuánto le toca a cada deuda en noviembre, visto el 30 de octubre.
- **Hay dos lecturas, y el motor da las dos:**
  - **P2 · el mes 1 del motor con los saldos de hoy.** Es lo que «Pagos de este mes» va a pedir el 1 de noviembre si no anotás nada más.
  - **P1 · el mes 2 del plan desde la base de octubre.** Es lo que pediría el 1 de noviembre **si pagás lo que falta de octubre** (el fin de mes de `monthEnd`, :2575).
- **Cuándo difieren (corrido, E3):** Visa ₡60,000 al 40 % (mínimo ₡10,000, vence el 15), Préstamo ₡800,000 al 24 % (₡35,000, vence el 5), ₡80,000 al mes, bola de nieve, día de pago 30. El préstamo de octubre anotado el 5; la Visa de octubre **sin anotar** el 30:
  - P2: Visa ₡45,000, Préstamo ₡35,000.
  - P1: Visa ₡17,567, Préstamo ₡62,433.
  - El 1 de noviembre sin anotar la Visa, «Pagos de este mes» dice Préstamo ₡35,000 y Visa ₡45,000 (= P2).
  - Si la Visa de octubre se anota el 31 (₡45,000), el 1 de noviembre dice Préstamo ₡62,433 y Visa ₡17,567 (= P1).
- **Con el mes de hoy pagado, P1 = P2** (`monthEnd` deja el saldo de hoy en las filas pagadas, :2577). Corrido: una tarjeta (E1) y dos deudas con octubre pagado (E2) dan lo mismo por las dos vías, y lo mismo que «Pagos de este mes» el 1 de noviembre (E2: Visa ₡45,000 y Préstamo ₡35,000 el 30 de octubre y el 1 de noviembre).
- **Regla propuesta (Y7 + Y8):** la tarjeta no sale mientras falte algo del mes de hoy (N2, condición 4). Así, cuando sale antes del día 1, P1 = P2 y no hay que elegir. Las filas son:
  - **antes del día 1:** `monthPayments(S.debts, S.budget, S.method, undefined, M)` con `M = mesQueEmpieza()`, donde ese `M` cambia, en vez del mes de hoy: los pagos que cuentan para `M` (N4), su interés ya anotado (`recInt`), las deudas quitadas con pagos en `M` (ninguna antes del 1) y el pago de antes del plan (`d1State`) con pagos en `M` (ninguno). Sin pagos para `M`, es exactamente `monthSplit(S.debts, S.budget, S.method)`: el mes 1 con los saldos de hoy;
  - **desde el día 1:** las filas sin pagar de `monthPayments()` de hoy, como «Pagos de este mes».
- **Monto de cada fila:** `x.amount` (lo que falta; con un pago a medias, lo que falta y no la parte entera: 6l S P6 a). El día de cada fila es el de la deuda **en el mes `M`** (hoy `dueThisMonth`, :2883, usa el mes de hoy: una deuda del 31 diría 31 el 30 de octubre aunque en noviembre toca el 30). Hace falta `dueIn(d, M)`.
- **Invariante principal:** las filas que muestra la tarjeta el día de pago = las filas sin pagar de «Pagos de este mes» el día 1 de `M`, si entre los dos días no se anota nada, no se cambia el pago al mes, el orden ni las deudas. Vale con bola de nieve y avalancha, compras a cuotas, pólizas, la deuda de la bienvenida, dólares y céntimos.
- **Lo que no entra en el mes que empieza (inferido, se prueba):** la plata extra de octubre (`xcOf` con `ym` = octubre), los pagos de octubre a deudas quitadas (`goneOf`), el pago de antes del plan de octubre (`d1State`) y el interés anotado en octubre (`recInt`). Todos filtran por `ym` hoy (:1720, :1728, :1698, :2572); con `M` = noviembre no ven nada de octubre.
- **Lo que la app ya hace y aquí se ve más (conflicto 9):** si la Visa de octubre nunca se anota, el 1 de noviembre la app pide la parte normal de noviembre y lo de octubre desaparece. No lleva atrasos. No se cambia en esta versión.

### N4 · A qué mes cuenta un pago anotado el día de pago

**Hoy (corrido, E1).** Tarjeta BAC ₡900,000 al 36 %, mínimo ₡55,500, vence el 15, día de pago 30, ₡55,500 al mes. El 15 de octubre se anota el de octubre (₡55,500; intereses ₡27,000). El 30 de octubre se anota ₡55,500 más, con la idea de que es el de noviembre:
- la hoja «Ya pagué» arranca «Intereses incluidos» en **₡0** (el interés de octubre ya está anotado) y todo baja el saldo (₡871,500 → ₡816,000);
- «Pagos de este mes» dice la tarjeta **pagada con ₡111,000** (los dos cuentan para octubre, :1695);
- «Terminás» pasa de **ago. 2028 (23 meses) a jun. 2028 (21)** ese mismo día: lo pagado de más que la parte de octubre cuenta como plata extra (F5 A, spec l. 1297);
- el 1 de noviembre, Hoy **vuelve a pedir ₡55,500** por la tarjeta.
- Sin anotar nada el 30, el 1 de noviembre dice ago. 2028 con 22 meses (F4: N baja en 1).

Con 3aB, eso no sirve: la pregunta dice «lo de noviembre» y la app lo guarda como octubre. Hoy además no hay dónde anotar un pago normal de noviembre antes del 1: los tres «Ya pagué» (Hoy :1817, «Pagos de este mes» :1862, Deudas :1928) salen solo en filas sin pagar del mes del calendario; con octubre pagado, solo queda «Anotar un pago extra», que es otra cosa.

**Opciones (no decididas; van a la revisión de la matemática; lo que se ve va en la pregunta 1):**

| | Regla | Lo que cuesta |
|---|---|---|
| **M1** | El pago guarda a qué mes cuenta en un campo nuevo, `mes: 'AAAA-MM'`, solo cuando se anota desde «¿Ya pagaste?» para el mes que empieza. La fecha es la de hoy. Todo lo que agrupa pagos por mes usa `mesDe(p) = p.mes \|\| p.date.slice(0,7)`. Lo que cuenta por período (R6 a) sigue por la fecha. La base del mes (F1) suma también los pagos adelantados (ver abajo) | Un campo nuevo en cada pago así anotado: `okShared` y `okFile` lo validan (:3200–3214); ~10 lugares del código cambian `p.date.startsWith(ym)` por `mesDe` (:1695, :1720, :1728, :2471, :2575, :2718, :2869, :2926–2927 y `insLeft` :2468 por `monthRegular`); F1 del spec cambia (l. 1292); `mathcheck.py` gana pagos adelantados en la fecha quieta. `dataSig` (:1560) ya firma `S.payments`: cambia solo cuando hay un pago así, sin cambio de una sola vez |
| **M2** | Sin campo: el pago se guarda con la fecha del día que vence en el mes que empieza (15 nov) | Una fecha que todavía no pasó: `okDate` (:2485) la cambia hoy por hoy, y el campo de fecha tiene `max` = hoy (:2458). El historial y el CSV muestran «15 de noviembre» el 30 de octubre. R6 a la cuenta desde su día (spec l. 1000, «Un pago con fecha futura cuenta desde su día»). F1 igual tiene que sumar los pagos de fecha futura. Es lo que C21 B de la v7.66 descartaba |
| **M3** | Como hoy: cuenta para el mes de su fecha | Lo de E1: octubre pagado dos veces, «Terminás» salta dos meses, y el 1 de noviembre pide otra vez. Solo sirve si «Sí» no anota nada (pregunta 1, C) |
| **M4** | «El mes» pasa a ser el período en toda la app | Cambia `monthPayments`, la fecha quieta, `mathcheck.py`, las pruebas de 6l, Tu plan y el paso 5. Es otra versión entera. No lo recomiendo |

**Propongo M1 si la pregunta 1 queda en A o B, y M3 si queda en C.** Es una propuesta, no una regla decidida. Lo que pesa: M1 deja la fecha verdadera (la plata salió el 30 de octubre, como dice 3aB), R6 a no cambia y la cuenta del 1 de noviembre queda igual que si lo anotaras ese día.

**M1 escrito para el spec (propuesta):**
- **F1′ · La base del mes `M`.** Para cada deuda: su saldo de hoy más el capital de los pagos normales que cuentan para `M` **o para un mes después de `M`**. Hoy (F1, l. 1292) solo suma los de `M`. Sin pagos adelantados da lo mismo que F1.
- **F1′ b · El fin del mes de hoy** (`monthEnd`, :2575) en una fila pagada es el saldo de hoy más el capital de los pagos adelantados de esa deuda. Si no, «Terminás» se mueve el 30 de octubre (rompe F3).
- **Interés del pago adelantado (U2).** La hoja «Ya pagué» abierta para `M` calcula con `payInt(d, total, insLeft(d, M), M)`. Su base ya es «saldo de hoy + capital de los pagos con fecha desde el 1 de `M`» (:2470, «sin tope por arriba»): el 30 de octubre, sin pagos de noviembre, es el saldo de hoy. Lo que cambia es `here` (los pagos de `M`), que pasa a `mesDe`. En E1: ₡871,500 × 36 ÷ 1200 = **₡26,145** de intereses, no ₡0 (calculado a mano).
- **Qué no cambia:** la fecha del pago es hoy (Y11); el historial, el CSV y R6 a usan la fecha.
- **Invariante:** anotar el 30 de octubre lo de noviembre desde la pregunta deja, el 1 de noviembre, los mismos saldos, filas, «Terminás», N, horas (`hoursFloor`) y logros que anotarlo el 1 de noviembre con «Ya pagué» (salvo la fecha guardada y el campo `mes`).
- **Lo que queda distinto, a propósito:** un «Ya pagué» de Deudas o de Hoy sigue contando para el mes de su fecha. Solo la pregunta adelanta. Ver conflicto 6.

### N5 · Qué hace «Sí»

**[pregunta a Wilmer, 1].** Tres opciones; cada una con su costo en §3. Resumen de la cuenta:
- **A · anota todo de una vez.** Por cada fila de N3 sin pagar, lo mismo que «Ya pagué» con la hoja sin tocar: total = `x.amount`; intereses = el campo que arranca `payInt` con `M` (U2); póliza = `insLeft(d, M)` en préstamos; compras a cuotas sin intereses (`shPay`, :2455); fecha = hoy; `mes = M` (M1); las mismas guardas de `payConfirm` (:2477–2481). Un «Deshacer» quita todo (Y12). Como el plan del mes se calcula una vez con los saldos de inicio del mes (:1732–1735), el orden de las filas no debería cambiar los montos (**inferido**; K5 lo prueba).
- **B · abre «Pagos de {mes}».** La hoja de «Pagos de este mes» (`shMonth`, :1856) con las filas de N3, y cada «Ya pagué» abre la hoja de siempre para el mes `M` (M1). Desde el día 1 es la misma «Pagos de este mes». Ya no choca con 3aB, porque la hoja recibe el mes; el choque que anotaba la v7.66 (pregunta 4 B) era llevarte a la de hoy, que el 30 de octubre muestra octubre.
- **C · solo cierra la tarjeta.** No anota nada. El 1 de noviembre Hoy pide los pagos como siempre. Sin cuenta nueva (M3).

### N6 · El campo «Día de pago» de la bienvenida

- **Dónde:** en la pantalla «¿Cuánto te llega al mes?» (hoy paso 3 de 3, `onbStep === 4`, :1780–1782; con U6 en la v7.66, paso 3 de 4), al lado del monto, en una fila de dos campos (`.two`, como en Armá tu plan :2805). **[aprobado]** 3bA.
- **Rótulo:** «Día de pago» / «Payday», que ya existe (`f_payday`, :1046 y :1454; Ajustes). **[la vio, no la dijo]**: la foto 3b A lo traía (««Día de pago» es la palabra que ya usa Ajustes»).
- **El campo:** como `wDue` de Armá tu plan (`inputmode="numeric" autocomplete="off"`, :2805), con `enterkeyhint="next"`.
- **Cómo se lee lo escrito (corrido, E6):** `num()` (:2442) lee «15,5» y «15.5» como 15.5, «-5» como 5, «1e1» como 11, «1.234.567» como 1234567, «₡700,000» como 700000 y «abc», «» y «0» como 0. Lo que haría cada regla que ya existe:

| Escrito | Ajustes hoy (:3152) | Armá tu plan hoy (:2627, :2630) |
|---|---|---|
| «», «0», «abc», «0,4» | guarda 1, sin aviso (nota 5g de la revisión) | error «El día que toca pagar va del 1 al 31.» |
| «15,5» | 16 | 16 |
| «32», «45», «31,6», «1.234.567», «₡700,000» | 31, sin aviso | error |
| «-5» | 5 | 5 |
| «1e1» | 11 | 11 |
| « 7 », «07» | 7 | 7 |

- **La validación y el texto del error:** **[pregunta a Wilmer, 2]**. Ver §3.
- **Los dos campos mal:** sale el error del monto (como hoy, :1786) y el foco va al monto; al arreglarlo, sale el del día (Y20).
- **Lo que guarda:** `onbFinish` (:1787) escribe `payday: onbData.payday` en vez de `30`. Recargar en la bienvenida retoma el día: `onbDraft` (:1794) ya guarda `onbData` entero; el que lo lee al arrancar (:3451) acepta solo `debt`, `pay` y `sal` y tiene que aceptar `payday` si es un entero de 1 a 31, o descartarlo (Y21). El paso al que vuelve (:3451, `onbStep = … onbData.sal > 0 ? 5 : 4`) no puede pasar del ingreso si el día no sirve.
- **Diseño (CLAUDE.md, «Diseño»):** fila de dos campos alineada abajo, nada fuera de pantalla a 390, 360 y 320 px, de día y de noche, en español y en inglés, y con la letra angosta. El error va en el `onbErr` que ya existe (:1781): un solo renglón de error a la vez.
- **«Atrás»:** vuelve con el día escrito, como con los montos.
- **Lo que cambia para todos:** «Hasta tu día de pago» de Hoy (:1843) y de Tu plata dicen el día real desde el primer día. Hoy quien cobra el 15 ve «hasta el 30» hasta que lo cambia en Ajustes (spec l. 1889).

### N7 · «Tus pagos de este mes» (6l R6 a) y la fecha

- **Regla:** no cambia. Sin deudas con saldo, la parte de deudas de «Tu mes» es lo pagado (pagos normales) **con fecha** desde el último día de pago (:1755–1756). Con M1 la fecha es hoy, así que un pago adelantado anotado el 30 de octubre cuenta en el período que empezó el 30, que es el de la plata que lo pagó. Eso calza con 3aB.
- **Corrido (E4):** una tarjeta de ₡40,000, el de octubre el 15 (₡10,000) y el resto, ₡31,000, el 30 de octubre: «Tus pagos de este mes» dice ₡31,000 el 30 de octubre y el 1 de noviembre, y ₡0 el 30 de noviembre. Con M2 (fecha futura) contaría desde el 15 de noviembre.
- **`dataSig`** (:1560): el pago adelantado entra en `S.payments` como cualquier pago. La marca de N2 queda fuera de `S`, así que contestar la pregunta no cambia `dataSig` y no se pierde un borrador pausado de Armá tu plan (`wizOpen`, :2610). Con la marca dentro de `S` (C23 B de la v7.66) sí se perdería.

---

## 2. Las convenciones

| # | Convención | Viene de | Estado |
|---|---|---|---|
| Y1 | «¿Ya pagaste?» va en su propia versión, la v7.67, después de la v7.66; sale de la v7.66 | 3a | **[aprobado]** 20 oct, 01:56:57Z, «3aB» (A079), con el costo de la opción: «sale de la v7.66 y va en una versión propia» |
| Y2 | Pregunta por los pagos del mes que empieza | C18 | **[aprobado]** misma respuesta: «el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre» |
| Y3 | «El mes que empieza» = el mes cuyo día 1 cae en el período de hoy (N1). Con el día 15, el 15 de octubre pregunta por todo noviembre | nuevo | **[24 h]** A: así · B: por vencimiento, cada deuda con el pago que vence entre este día de pago y el siguiente (el 15 de octubre: la tarjeta del 20 de octubre y el préstamo del 10 de noviembre). **Recomiendo A:** es la lectura literal de «el mes que empieza», un mes por tarjeta, y cada mes se pregunta una sola vez (comprobado en N1). B mezcla dos meses en una tarjeta y pide dos cuentas (la de octubre y la de noviembre). Con el día 30 (el que tenían todos hasta hoy) A y B dan lo mismo salvo con deudas que vencen el 30 o el 31 |
| Y4 | Sale el día que te pagan o la primera vez que abrís la app después, una vez por período | C16 | **[aprobado]** 13 oct, 12:20 p. m., kanban `dis-yapagaste-dia`: **A** («pregunta el día que te pagan, una sola pregunta con los pagos de ese mes; sale al abrir la app ese día o después»; libro, fila BETA-YAPAGASTE). 6 oct: «para que el día de pago le pregunte a las personas si ya pagaste» |
| Y5 | La marca de «ya contestó» es el mes que empieza (`AAAA-MM`), va fuera de `S` (`KEY+'.yaPagaste'`), se guarda **al contestar** y «Borrar todo» la borra | C23 | **[24 h]**. Lo de fuera de `S`, por teléfono y «Borrar todo» ya fue la nota 8 de la tanda del 19 oct, sin objeción. Lo nuevo: la marca es el mes y no la fecha del día de pago (N2: no repite al cambiar el día en Ajustes), y se guarda al contestar (recargar sin contestar la vuelve a mostrar) |
| Y6 | No sale sin deudas con saldo ni con todas las filas del mes que empieza pagadas | C19 | **[24 h]**, nota 7 de la tanda del 19 oct, sin objeción |
| Y7 | Mientras falte algo del mes de hoy en «Pagos de este mes», la tarjeta espera; sale cuando lo anotás o el día 1 | nuevo | **[24 h]** A: espera · B: sale igual con P2 (lo del 1 de noviembre si no anotás lo de octubre) · C: sale igual con P1 (como si pagaras lo de octubre). **Recomiendo A:** Hoy ya pide lo de octubre arriba, y con A los dos números del mes que empieza (P1 y P2) son el mismo (N3). Con B la Visa sale dos veces con ₡45,000 (octubre arriba, noviembre abajo); con C los números del 30 de octubre no son los del 1 de noviembre si no pagás octubre |
| Y8 | Las filas antes del día 1 son lo que «Pagos de este mes» pedirá el día 1 si no anotás nada más; desde el día 1, las filas sin pagar de «Pagos de este mes» | C17 | **[24 h]** (cuenta). Reemplaza a C17 de la v7.66 (inferido, «las filas sin pagar de «Pagos de este mes»»), que con 3aB ya no sirve. Es la «cuenta nueva» que 3aB pidió revisar |
| Y9 | A qué mes cuenta un pago anotado desde la pregunta para el mes que empieza | nuevo | **Sin decidir.** Propuesta M1 (campo `mes`, fecha de hoy) si la pregunta 1 queda en A o B; M3 (como hoy) si queda en C (N4). Lo que se ve está en la pregunta 1; la regla va a la revisión de la matemática |
| Y10 | Qué hace «Sí» | C20 | **[pregunta a Wilmer, 1]** |
| Y11 | La fecha del pago que anota la pregunta es hoy. Solo con 1 A o 1 B | C21 | **[24 h]** A: hoy · B: el día que vence. **Recomiendo A:** B es M2 (fecha que no pasó todavía). La página del 19 oct dijo que este detalle venía con la pregunta de «Sí» |
| Y12 | Con 1 A, un «Deshacer» quita todo lo que anotó «Sí»; con 1 B, «Deshacer el último pago» como hoy (:3354) | C22 | **[24 h]** A: uno solo · B: uno por uno. **Recomiendo A** (con 1 A): quien tocó «Sí» por error espera volver a como estaba. Mismo aviso que Y11 |
| Y13 | La tarjeta tiene dos botones: «Sí» y «Todavía no». Los dos guardan la marca | nuevo | **[pregunta a Wilmer, 1]** (son textos nuevos y van en las opciones). «Ahora no» (`name_later`) ya existe, pero no contesta «¿Ya pagaste?» |
| Y14 | La tarjeta va donde las de instalar y de copia (`.nudge`, debajo de la tarjeta grande de Hoy) y sale sola: si sale, las otras esperan a que la contestés | nuevo | **[24 h]** A: sola, primero · B: las dos a la vez. **Recomiendo A:** una tarjeta a la vez es lo que ya hace `nudgeCard` (:2146). La foto 3a B de la tanda la puso en ese lugar |
| Y15 | No sale en la bienvenida, Armá tu plan, el recorrido ni con datos de ejemplo; tampoco en el período en que terminaste la bienvenida (`onbFinish` guarda la marca) | nuevo | **[24 h]** A: así · B: sí en el período de la bienvenida. **Recomiendo A:** acabás de anotar tus datos; preguntarte «¿ya pagaste?» al entrar es ruido. Costo: quien termina la bienvenida el 30 de octubre con día 30 no ve la pregunta hasta el 30 de noviembre |
| Y16 | Sin plan armado sale igual, con la deuda de la bienvenida | nuevo | **[24 h]** A: sale · B: solo con el plan armado. **Recomiendo A:** mucha gente de la beta puede no armar el plan; esa deuda es todo lo que la app sabe |
| Y17 | La bienvenida pregunta el día de pago en la pantalla del ingreso, al lado del monto, no en un paso nuevo | C24 | **[aprobado]** 20 oct, «3bA»; la opción decía «un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés» |
| Y18 | El rótulo es «Día de pago» / «Payday» (`f_payday`, ya existe) | nuevo | **[la vio, no la dijo]**: estaba en las fotos 3b A |
| Y19 | Cómo se valida el día y qué dice el error | nuevo | **[pregunta a Wilmer, 2]** |
| Y20 | Con el monto y el día mal, sale primero el error del monto | nuevo | **[24 h]** A: el del monto primero · B: los dos juntos (dos renglones). **Recomiendo A:** el lugar del error (`onbErr`) es uno y la foto 3b A ya lo mostraba así |
| Y21 | Recargar en la bienvenida retoma el día escrito; un día raro en el borrador se descarta y la bienvenida vuelve a la pantalla del ingreso | nuevo | **[24 h]** (no se ve, salvo al recargar). Sigue la regla de R7-04 (v7.51): montos finitos, paso acotado a lo ya respondido |
| Y22 | «Tus pagos de este mes» (R6 a) sigue contando por la fecha del pago | 6l R6 a | **[24 h]**. Con M1 calza con 3aB (N7). Ver conflicto 5 |
| Y23 | Ajustes guarda el día como hoy («0» guarda 1 sin aviso; nota 5g) | nuevo | **[24 h]** A: Ajustes como hoy en esta versión · B: Ajustes da el mismo error que la bienvenida. **Recomiendo A:** no es lo que pidió 3bA y Ajustes tiene sus propias pruebas. Costo: la bienvenida y Ajustes leen distinto el mismo campo (conflicto 8). La hoja del ingreso de la v7.66 (C13, cajita «Día de pago» con «Cambiar») es el lugar natural para igualarlos |
| Y24 | El día de cada fila es el del mes que empieza: una deuda del 31 dice 30 en una fila de noviembre | nuevo | **[24 h]**, como `dueThisMonth` ya hace para el mes de hoy (spec 6l S 2) |

**Cuenta:** 24 convenciones. 4 aprobadas (Y1, Y2, Y4, Y17); 1 «la vio, no la dijo» (Y18); 3 en la tanda (Y10, Y13 = pregunta 1; Y19 = pregunta 2); 1 sin decidir que sigue a la pregunta 1 y va a la revisión (Y9); 15 por la regla de 24 h (Y3, Y5, Y6, Y7, Y8, Y11, Y12, Y14, Y15, Y16, Y20, Y21, Y22, Y23, Y24).

---

## 3. La tanda de preguntas (una, con dos preguntas)

Las fotos no existen todavía. Salen de una maqueta sobre la v7.64 con reloj fijo, a 440 y a 320 px, de día, en español; la de inglés donde se dice. Cada una con la banda azul de siempre («Armada a mano sobre la v7.64»).

### Pregunta 1 · ¿Qué hace «Sí»? (Y10, Y13; trae Y9, Y11 y Y12)

El 30 de octubre te pagan y la app pregunta por lo de noviembre. Tocás «Sí».

**Textos nuevos de la tarjeta (los tres opciones los usan):**
- «¿Ya pagaste lo de {month}?» / «Did you pay your {month} payments?»
- Cada fila: nombre, monto y «toca pagar el {day}» (ya existe, `due_day`).
- «Sí» / «Yes».
- «Todavía no» / «Not yet».

**A · La app anota todo de una vez.** Anota cada pago con su monto, con la fecha de hoy, y cuentan para noviembre. Sale «Listo: anotados los pagos de {month}.» / «Done: your {month} payments are logged.» con «Deshacer», que quita todo.
- *Costo:* cambia tus datos sin que veas cada monto. Si pagaste solo uno de los dos, anota los dos. Cuenta nueva: cada pago guarda a qué mes va (M1). Un texto nuevo más.
- *Foto 1A-1:* Hoy, 30 oct, día 30. Visa ₡45,000 (toca pagar el 15) y Préstamo ₡35,000 (toca pagar el 5); octubre ya pagado. Arriba, «Todo lo de este mes está pagado»; abajo, la tarjeta con las dos filas, «Sí» y «Todavía no».
- *Foto 1A-2:* después de «Sí»: el aviso con «Deshacer».
- *Foto 1A-3:* Hoy el 1 de noviembre: «Todo lo de este mes está pagado».

**B · La app abre «Pagos de noviembre».** Ves las filas de noviembre y anotás cada una con «Ya pagué», como hoy. Desde el 1, es «Pagos de este mes». Texto nuevo: «Pagos de {month}» / «{month} payments».
- *Costo:* un toque más por pago. La misma cuenta nueva que A (M1). La hoja «Pagos de este mes» aprende a mostrar otro mes.
- *Foto 1B-1:* la misma tarjeta.
- *Foto 1B-2:* después de «Sí»: la hoja «Pagos de noviembre», con la Visa elegida y «Ya pagué».
- *Foto 1B-3:* la hoja «Ya pagué» de la Visa: ₡45,000, «Intereses incluidos» con el interés de noviembre.

**C · La tarjeta solo se cierra.** «Sí» y «Todavía no» hacen lo mismo: la tarjeta se va hasta tu próximo día de pago. El 1 de noviembre Hoy te pide los pagos como siempre.
- *Costo:* si ya pagaste y decís «Sí», el 1 de noviembre la app igual te pide ese pago y lo anotás otra vez. La respuesta no cambia nada. Sin cuenta nueva.
- *Foto 1C-1:* la misma tarjeta.
- *Foto 1C-2:* Hoy el 1 de noviembre: «Tu próximo pago · ₡35,000 · Préstamo» con «Ya pagué».

**Recomiendo B.** *Por qué:* ves cada monto antes de anotarlo, anotás solo lo que pagaste y la hoja es la que ya conocés. A es más rápida, pero anota montos que no viste. C no cuesta nada, pero «Sí» no hace nada y la app te vuelve a pedir lo que dijiste que pagaste.
**Ojo con las tres:** el día de pago casi nadie ha pagado todavía lo del 15 de noviembre (**inferido**, no lo he visto en personas). Con A y B muchos van a tocar «Todavía no», y la pregunta sirve más de recordatorio que para anotar.

### Pregunta 2 · El día de pago en la bienvenida: ¿qué pasa si escribís algo que no es un día? (Y19)

En la pantalla del ingreso, al lado del monto, está «Día de pago». Ajustes, si escribís «0», guarda 1 sin avisar; si escribís «45», guarda 31.

**A · Hay que escribirlo, del 1 al 31.** Vacío, «0», «45» o letras: no avanza y dice «Poné un día del 1 al 31.» / «Enter a day from 1 to 31.» (como «Poné un monto mayor que cero.»). «15,5» guarda 16, como Ajustes y Armá tu plan.
- *Costo:* un campo obligatorio más en la bienvenida. Unas 20 pruebas que recorren la bienvenida se ponen al día en el mismo commit. Ajustes sigue leyendo distinto (guarda 1 con «0»).
- *Foto 2A-1:* el día en «0» y el error debajo, a 320.
- *Foto 2A-2:* lo mismo en inglés, a 320 («Enter a day from 1 to 31.» en un renglón).

**B · Como Ajustes, sin error.** Vacío deja el 30 de hoy; «0» guarda 1; «45» guarda 31. Sin texto nuevo.
- *Costo:* quien no lo llena queda con el 30, y la pregunta y «Hasta tu día de pago» le llegan el día que no es. «0» guarda el 1 sin que lo sepa.
- *Foto 2B-1:* el día en «0», sin error; después, Hoy dice «hasta el 1».

**C · Se puede dejar vacío (queda el 30); lo escrito mal da el error de A.**
- *Costo:* el mismo de B para quien no lo llena; el texto nuevo de A.
- *Foto 2C-1:* el día vacío y la app avanza; el día en «45» con el error.

**Recomiendo A.** *Por qué:* 3bA es para tener el día real; un campo que se puede saltar deja a muchos con el 30. El error se parece al del monto.

---

## 4. La tarjeta de 24 h

> **v7.67 · «¿Ya pagaste?» · Se hace con la recomendada si no decís nada**
> 1. Con el día 15, el 15 de octubre pregunta por todo noviembre (el préstamo del 10 y la tarjeta del 20). (Y3)
> 2. Contestás una vez por mes. Si cambiás el día de pago, no te pregunta dos veces lo mismo. Si recargás sin contestar, vuelve a salir. (Y5)
> 3. Si falta algo de este mes, la tarjeta espera a que lo anotés o al día 1. (Y7)
> 4. Los montos son los que «Pagos de este mes» va a pedir el día 1 si no anotás nada más. (Y8)
> 5. Si la pregunta 1 queda en A o B: el pago lleva la fecha de hoy y cuenta para el mes que empieza. Con A, un «Deshacer» quita todo. (Y11, Y12)
> 6. Sale sola: las tarjetas de instalar y de copia esperan. (Y14)
> 7. No sale el mismo mes en que terminás la bienvenida, ni con datos de ejemplo. (Y15)
> 8. Sale aunque no hayas armado el plan, con la deuda de la bienvenida. (Y16)
> 9. Con el monto y el día mal, sale primero el error del monto. (Y20)
> 10. Ajustes sigue guardando el día como hoy («0» guarda 1). (Y23)
> 11. Una deuda que vence el 31, en una fila de noviembre dice 30. (Y24)
>
> Sin pregunta, porque no se ven: Y6 y Y22 (ya avisadas el 19 oct) y Y21.

---

## 5. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo y zona `America/Costa_Rica`, a las 00:05, 10:00 y 23:55. Las escribe quien no construye, desde este texto y el spec, no desde el JS. Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`) y se lee valor por valor. Los números de abajo marcados **corrido** salieron de la v7.64 (`ejemplos767.py`): el modelo de la revisión los tiene que sacar por su cuenta.

**Archivo nuevo propuesto:** `pruebas/yapagastecheck.py`, con `assert`. Su modelo del período y del mes que empieza se escribe desde N1 (no importa `paydays`).

### K1 · El mes que empieza (N1)
- Barrido del modelo: días de pago 1 a 31, todos los días de 2026 a 2028: un solo día 1 por período (lo que dio 0 fallas aquí es el modelo, no la app).
- La app contra el modelo en 120 momentos (los 10 de la tabla de N1 y 30 al azar, semilla fija, a las tres horas).
- **Mutaciones que tienen que fallar:** el mes de hoy (falla el 30 oct con día 30: daría octubre); siempre el mes siguiente al de hoy (falla el 1 nov con día 1: daría diciembre); el mes de `paydays().next` (falla con día 1: el 1 nov da diciembre); la fecha en UTC (falla a las 23:55 del 29 oct: en UTC ya es 30 y saldría un día antes).

### K2 · Cuándo sale (N2), tabla de verdad
- Casos: los 16 de la tabla de N2, cada uno con «sale» o «no sale» escrito antes de correr. Además: contestó el 24 de setiembre con día 24 y abre el 3 de octubre (no sale; mes que empieza = octubre = marca); contestó el 30 de octubre con día 30 y el 2 de noviembre pone día 15 en Ajustes (no sale); y con día 5 (no sale).
- **Mutaciones:** marca = `localISO(paydays().last)` (falla al cambiar a día 15); marca = mes del calendario de hoy (falla con día 24: el 3 de octubre sale otra vez); marca guardada al mostrar (falla al recargar sin contestar: no saldría); sin la condición 4 (falla con la Visa de octubre sin anotar el 30: saldría); sin mirar deudas con saldo (sale con todo en ₡0); «Borrar todo» sin borrar la marca (después de la bienvenida nueva, en el siguiente período no saldría si coincide el mes); `onbFinish` sin guardar la marca (sale al entrar).

### K3 · Las filas antes del día 1 (N3)
- **Invariante:** filas de la tarjeta el día de pago = filas sin pagar de `monthPayments()` el día 1 del mes que empieza, sin cambios en el medio. Se lee de la pantalla (la tarjeta y la hoja «Pagos de este mes» el día 1).
- **Casos fijos:** E2 (**corrido**: Visa ₡45,000 y Préstamo ₡35,000 los dos días); E3 con la Visa de octubre anotada antes del día de pago (**corrido** con la Visa anotada el 31: el 1 nov, Visa ₡17,567 y Préstamo ₡62,433); una compra a cuotas; un préstamo con póliza; una deuda que quedó en ₡0 en octubre (sin fila); «Me cayó plata extra» en octubre; una deuda quitada con pagos de octubre; el pago de antes del plan en octubre (`pre`, `to`); dólares; céntimos (₡35,000.40); avalancha; la deuda de la bienvenida sin plan; día de pago 1 (filas reales); un pago a medias de noviembre después del 1.
- **Mutaciones:** las filas de `monthPayments()` de hoy (falla siempre: da octubre, pagadas); `d.min` por deuda (falla con E2: la Visa recibe lo de más, ₡45,000 y no ₡10,000); el interés anotado en octubre (`recInt` de octubre) como `int1` de noviembre (falla con la Visa en ₡17,000: el interés de octubre, ₡2,000, es mayor que el de noviembre, unos ₡567, y la fila sube); la plata extra de octubre en el orden de noviembre (falla con un caso de «Me cayó plata extra» en octubre armado para que cambie el orden; si la revisión no encuentra uno, lo dice y la mutación sale); las deudas quitadas de octubre restadas del pago de noviembre (falla con el caso de la deuda quitada); `dueThisMonth` en vez del día del mes que empieza (falla con una deuda del 31 el 30 de octubre).
- **No es mutación:** P1 en vez de P2 da lo mismo cuando la tarjeta sale antes del día 1 (Y7). Si Y7 se quita, sí: falla con E3 (P1 ₡17,567 / ₡62,433 contra P2 ₡45,000 / ₡35,000, **corrido**).

### K4 · A qué mes cuenta (N4; solo con la pregunta 1 en A o B)
- **Invariante fuerte:** dos corridas desde el mismo estado del 30 de octubre. Una anota lo de noviembre desde la pregunta el 30; la otra lo anota con «Ya pagué» el 1 de noviembre. El 1 de noviembre comparan: saldos, filas y su ✓, «Terminás» y N, `hoursFloor()`, logros (`S.earned`) y lo que dice Hoy. Solo pueden diferir `date` y `mes` de los pagos.
- **Además el 30 de octubre:** «Pagos de este mes» sigue diciendo lo de octubre con los mismos montos (E1 hoy: la tarjeta pasa a «pagada con ₡111,000», **corrido**); «Terminás» no se mueve (E1 hoy: ago. 2028 → jun. 2028, **corrido**); «Intereses incluidos» arranca con el interés de noviembre (E1: ₡26,145, calculado a mano; hoy arranca en ₡0, **corrido**).
- **Tiene que fallar con la v7.64** (M3), y se ve fallar antes de construir.
- **Casos:** E1; E2; un pago adelantado mayor que la parte de noviembre (F5 A en noviembre: el 1 de noviembre la fecha puede adelantarse, el 30 de octubre no); uno a medias; préstamo con póliza (`insLeft` de noviembre); compra a cuotas (y su «Termina en» y el `.ics`, que usan `monthDone` y `cuoEnd`, :1676); tasa supuesta y «No la sé» (U2); dólares; «Deshacer» del pago adelantado (vuelve todo a como estaba, `dataSig()` igual).
- **Mutaciones:** sin el campo `mes` (es M3: falla E1); `payInt` con el mes de la fecha (intereses ₡0: falla E1); F1 sin «o después» (falla: «Pagos de este mes» y «Terminás» de octubre cambian el 30); `monthEnd` sin sumar los adelantados (falla: «Terminás» se mueve el 30); `insLeft` por fecha (falla con póliza: pide la póliza de noviembre otra vez el 1); la racha «al día» (`onTimeStreak`, :2926) por fecha (falla: noviembre sin pago el 1); `okFile` que rechaza el campo `mes` (falla al restaurar una copia con un pago adelantado).

### K5 · «Sí» (N5; según la pregunta 1)
- **Con A:** el `S` que deja «Sí» = el que dejan los «Ya pagué» uno por uno para el mes `M` con la hoja sin tocar (sin comparar `id`), en todos los órdenes de las filas. Un «Deshacer» deja `dataSig()` igual que antes de «Sí». Mutaciones: monto = la parte entera en vez de lo que falta (falla con un pago a medias); fecha = el día que vence (falla Y11); «Deshacer» que quita solo el último (falla con dos filas).
- **Con B:** la hoja muestra las filas de K3; cada «Ya pagué» guarda `mes = M`. Mutación: la hoja de hoy sin mes (falla el 30 de octubre: muestra octubre pagado).
- **Con C:** después de «Sí», `S` no cambia (comparado entero) y la marca sí. Mutación: «Sí» que anota algo.
- **Las tres:** «Todavía no» guarda la marca y no cambia `S`.

### K6 · `mathcheck.py` (solo con la pregunta 1 en A o B)
- En la familia de la fecha quieta (`fq_casos`, `mathcheck.py:159`), pagos adelantados: pagos normales con `mes` = el mes siguiente, con fecha de los últimos días del mes. Su modelo se escribe solo desde F1′, F1′ b y F2 a F6 (spec l. 1292–1298), como `fq_armar` (:174). Compara «Terminás» y N el día del pago y el día 1 siguiente.
- Se ve fallar con la v7.64: los casos con un pago adelantado dan «Terminás» antes (E1: dos meses).

### K7 · El día de pago en la bienvenida (N6)
- La tabla de E6 con lo que espera la opción que elija Wilmer, leída en `S.payday` después de `onbFinish` y en la pantalla (el error).
- Después de la bienvenida con el día 15, Hoy dice «hasta el 15» y Tu plata también (falla con la v7.64: dice 30).
- Recargar en la pantalla del ingreso con el día escrito: vuelve escrito. Un borrador `.onb` con `payday` 0, 45, «x» o 15.5: no rompe, vuelve a la pantalla del ingreso y el campo sale vacío o redondeado según Y21.
- «Atrás» y «Siguiente»: el día sigue.
- La fila de dos campos a 320, 360 y 390, de día y de noche, en español y en inglés, con las dos letras: los dos campos con el mismo borde de abajo (diferencia ≤ 1 px), nada fuera de pantalla, el error en un renglón a 320 (`margenestest.py`, `botonestest.py` y `v710.py` ganan la pantalla).
- Paridad: el error en los dos idiomas (`invariantes.py`).
- **Mutaciones:** `onbFinish` con `payday: 30` (falla); el borrador que no guarda el día (falla al recargar); aceptar 32 (falla con A o C); guardar 15.5 sin redondear (falla: Hoy y el calendario dirían cosas distintas, como R8-05); el error del día antes que el del monto (falla Y20).

### K8 · R6 a con el pago adelantado (N7)
- E4 (**corrido**): ₡31,000 el 30 de octubre, el 1 de noviembre y ₡0 el 30 de noviembre en «Tus pagos de este mes», con la última deuda pagada el 30 de octubre desde la pregunta (con M1).
- **Mutación:** R6 a con la fecha del pago adelantado cambiada por el día 1 de su `mes` (falla: el 30 de octubre «Tus pagos de este mes» diría ₡0 y no ₡31,000).

### K9 · Lo que se rompe a propósito
- Las pruebas que recorren la bienvenida llenando `onbIn` (20 archivos en `proto/v764`: `cambiartest`, `cazatest`, `hoytest`, `iniciotest`, `journey`, `nametest`, `ntest`, `onbtest`, `primerusotest`, `rtest`, `ttxttest`, `v727test`, `v760fix`, `v760test`, `v761test`, `lista6l/_comun`, `lista6l/l23`, `v751/en-01-t4`, `v751/r7-04`, `v751/v750-1`, `v751/v750-4`): con la pregunta 2 en A, llenan el día. La v7.66 las toca antes por las horas (U6).
- Las que miran las tarjetas de Hoy (`v762test`, `v762/tournudge.py`, `v762/abc762.py`): con Y14 se agrega el caso de «¿Ya pagaste?».

---

## 6. Conflictos con el código o el spec de hoy

1. **El número v7.67 ya está usado.** El «Orden de construcción» tiene «~~v7.67 · Ingreso sin día fijo~~ · Sale de la beta» (spec l. 2171) y «~~v7.68 · ¿Ya pagaste?~~ · Pasa a la v7.66» (l. 2172). La fila de la v7.66 (l. 2170) todavía dice que «¿Ya pagaste?» va ahí. Hay que: sacar «¿Ya pagaste?» de la fila v7.66, escribir una fila nueva «v7.67 · ¿Ya pagaste?» (con el día de pago de la bienvenida) y aclarar que la v7.67 tachada era U5. Lo mismo en el borrador de la v7.66, l. 7, N5 (l. 103–124), C17–C24 (l. 176–183), K3–K4 (l. 264–273) y la pregunta 4 (l. 216–219).
2. **`payday:30` para todos.** El spec dice «No se arregla aquí» (l. 1889) y lo deja «para después de la primera tanda» (l. 2193). 3bA lo cambia: hay que tachar las dos frases y apuntar a la v7.67. El código: `onbFinish` (:1787).
3. **F1 cuenta por la fecha.** «F1 · La base del mes» dice «con fecha en el mes del calendario de hoy» (l. 1292), y «Pagos del mes» dice «lo que ya se pagó este mes» (l. 151). Con M1 las dos cambian a «que cuenta para el mes» (F1′). Con M3 no cambian. Es una regla aprobada (14 oct, 20:19Z, «Aprobar todo»): cambiarla es de Wilmer. Va con la pregunta 1.
4. **El mes que empieza con días de pago que no son a fin de mes.** El ejemplo de 3aB es el día 30. Con el día 15, la regla literal (Y3 A) pregunta por noviembre el 15 de octubre, y la tarjeta del 20 de octubre, que se paga con esa plata, se preguntó el 15 de setiembre. Y3 va por 24 h; si Wilmer quiere la otra lectura (B), es cuenta nueva con dos meses en la misma tarjeta.
5. **R6 a y «Pagos de este mes» cuentan cosas distintas.** R6 a cuenta por período y por fecha (l. 983–984); «Pagos de este mes» por mes del calendario (:1737). Ya era así; con M1 un pago adelantado cuenta en «Tus pagos de este mes» el 30 de octubre y en «Pagos de este mes» de noviembre. Los dos son ciertos para su pantalla.
6. **Dos maneras de pagar antes.** Con M1, solo la pregunta adelanta. El historial no dice a qué mes cuenta cada pago. Con la pregunta 1 en B, la hoja «Pagos de noviembre» es la única puerta para anotar lo de noviembre antes del 1; «Anotar un pago extra» sigue siendo plata extra.
7. **«Todo lo de este mes está pagado» y la pregunta, juntos.** El 30 de octubre la tarjeta grande de Hoy dice «Tu próximo pago · Todo lo de este mes está pagado» (`focus_done_t`, :948 y :1817) y debajo pregunta por noviembre (así salió en la foto 3a B de la tanda). «Este mes» es octubre y es cierto, pero «Tu próximo pago» no dice el de noviembre. No se cambia aquí; se mira en las fotos de la pregunta 1.
8. **La bienvenida y Ajustes leen distinto el día.** Con la pregunta 2 en A o C, «0» da error en la bienvenida y guarda 1 en Ajustes (:3152, nota 5g). Y23 lo deja así en esta versión.
9. **La app no lleva atrasos.** Si un pago de octubre no se anota nunca, el 1 de noviembre la app pide solo la parte de noviembre (E3, **corrido**). Con Y7 la pregunta espera, pero el día 1 sale igual con lo de noviembre. No se cambia aquí.
10. **`dueThisMonth` y `dueBeforePayday` miran el mes de hoy.** `dueThisMonth` (:2883) da el día de la deuda en el mes de hoy; las filas de noviembre necesitan el de noviembre (Y24). `dueBeforePayday` (:1852) ya mira el mes siguiente y esconde «Nada más que hacer hasta tu día de pago» el 30 de octubre; no cambia.
11. **`okDate` y el campo de fecha no dejan fechas futuras** (:2485, :2458). Es la razón por la que M2 cuesta más que M1.
12. **Los lugares que agrupan pagos por mes** (con M1 pasan a `mesDe`): :1695 `monthRegular`, :1720 `d1State`, :1728 `goneOf`, :2468 `insLeft` (por `monthRegular`), :2471 `payInt`, :2572 `xcOf` (solo extra: no cambia), :2575 `monthEnd`, :2718 y :2869 Armá tu plan, :2926–2927 `onTimeStreak`. `paysSorted` (:2078), `payRow` (:2079) y el CSV (:2153) siguen por fecha. **Inferido**: no los corrí todos con un pago adelantado.
13. **Validación del campo nuevo.** `okShared` (:3200–3213) revisa cada clave de un pago (`dt(p.date)`, `p.pre`, `p.to`…), y `okFile` (:3214) también. Un `mes` raro tiene que rechazarse como un `date` raro, con los textos de error que ya existen (v7.45).
14. **«Borrar todo»** (:3404) borra `KEY`, `.wizPausa` y `.wiz`. Tiene que borrar `.yaPagaste`. El borrador de la bienvenida (`.onb`) lo maneja `onbDraft` (:1794) y no cambia.
15. **El paso de la bienvenida.** Hoy es «Paso 3 de 3» (`total:3`, :1780); la v7.66 lo pasa a 3 de 4 (U6). El campo va en el paso del ingreso, sea cual sea su número (conflicto 5 de la v7.66).
16. **La fila del libro.** BETA-YAPAGASTE dice «una sola pregunta con los pagos de ese mes» y «a quien le pagan por día o sin fecha fija (el barbero) le falta otra pieza» (`DECISIONES.md:49` de `claude/investigacion-finerd`). Con 3aB, «ese mes» es el que empieza. Con la pregunta 2 en A, el barbero tiene que escribir un día: lo que pierde es que la app no sabe que gana por día (U5 salió, T059).

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que la v7.65 y la v7.66 no cambian `paydays`, `monthPayments`, `monthSplit`, `monthEnd`, `payInt` ni `payConfirm` en lo que importa aquí. La v7.65 rehace la hoja «Ya pagué» (P33): si cambia cómo arranca «Intereses incluidos», N4 y K4 se revisan. No leí el código de `proto/v765`.
  - Que «el mes que empieza» es el mes del calendario (Y3). Wilmer lo dijo con el día 30; con otros días es mi lectura.
  - Que el día de pago casi nadie ha pagado todavía lo del mes que empieza. No lo vi en personas; me pesó al recomendar B en la pregunta 1.
- **Qué pesé más:** que la tarjeta del día de pago y «Pagos de este mes» del día 1 digan lo mismo (Y7, Y8), y que un pago anotado el 30 de octubre deje la app igual que anotado el 1 de noviembre (K4). Por eso Y7: con él, las dos maneras de calcular noviembre dan el mismo número y no hay que elegir.
- **Dónde tengo dudas:**
  - M1 toca unos diez lugares del código y una regla aprobada (F1). Es la parte más arriesgada. Si la pregunta 1 queda en C, todo eso se va.
  - Y3: con el día 15 puede sentirse temprano. Lo dejé por 24 h porque es la lectura literal, pero es la que más podría cambiar si Wilmer la ve con un ejemplo.
  - Y7 hace que la pregunta no salga el día de pago a quien no ha anotado lo de este mes. Cumple «ese día o después» (C16), pero se puede leer como que llega tarde.
  - La «regla de Armá tu plan» de E6 la leí de :2627 y :2630; la corrí como una copia de la fórmula en la página, no recorriendo Armá tu plan.
- **Lo que comprobé, y lo que eso vale:**
  - `ejemplos767.py` (en esta carpeta) corrió E1 a E4 en la v7.64 con reloj fijo: sin errores de consola. Muestra qué hace la app hoy; **no puede fallar contra el código**. Los números «corrido» salen de ahí.
  - El barrido de períodos (33,976, 0 fallas) es un modelo en Python escrito desde el spec, aparte del JS; y ese modelo coincidió con `paydays()` en 240 momentos. Esa parte sí podía fallar.
  - Los ₡26,145 de intereses de noviembre en E1 los calculé a mano (871,500 × 0.03). No los corrí con M1, que no existe.
- **Lo que no pude comprobar:** el iPhone; el código de la v7.65 y de la v7.66; las fotos de esta tanda (no existen); cómo se ve la tarjeta junto a las de instalar y de copia; si los otros lugares de N4 (conflicto 12) son todos.
- **Sesgos posibles:** escribí desde lo que el código ya hace, y eso empuja a reglas que reutilizan funciones (P2 = `monthSplit`, `payInt` «sin tope por arriba»). Recomiendo B en la pregunta 1 en parte porque me gusta que la persona vea cada monto; A es más simple de usar, y la simpleza es lo que Wilmer más pide.
- **Regla 11 (skills):** no cargué ninguno. Es un borrador en Markdown para el repo, no una página, gráfico ni documento publicado; ninguno de la lista aplica.
- **Regla 12:** **no tuvo revisión independiente.** Las comprobaciones de §5 no están escritas ni vistas fallar. Antes de mostrarlo a Wilmer: la revisión de la matemática en xhigh y el agente `revisor-entrega`.
