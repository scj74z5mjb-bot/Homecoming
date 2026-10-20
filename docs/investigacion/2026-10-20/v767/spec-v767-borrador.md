# Borrador del spec de la v7.67 «¿Ya pagaste?» (versión 4, 20 oct: arreglos de las dos revisiones de la versión 3; lo que cambió va primero)

**Qué es:** la regla de cada número y de cada momento de «¿Ya pagaste?» y del día de pago en la bienvenida. Es texto para el spec. No toca la app, las pruebas ni el spec. No se ha construido nada.
**Base leída:** rama `proto/v764`, commit `f4a47a6`, caché `homecoming-v7.64`. Todas las líneas `:N` son de esa copia (la línea 665, `const WEBP=`, no se imprimió). Las de `mathcheck.py` son de la misma copia (418 líneas; la de `claude/dreamy-faraday-wt46rh` tiene 115 y no trae la fecha quieta).
**Las líneas se corren con la v7.65.** La v7.65 ya está construida en `proto/v765` (`4c098fc`, caché `homecoming-v7.65`). Las funciones que importan aquí son iguales letra por letra en las dos copias (comparadas con `diff` en la versión 2: `paydays`, `monthPayments`, `monthSplit`, `monthEnd`, `monthRegular`, `insLeft`, `payInt`, `payConfirm`, `shPay`). Sus líneas se corren de +2 a +4 (`monthSplit` :1689 → :1691, `onbFinish` :1787 → :1789, `payInt` :2470 → :2474, `monthEnd` :2575 → :2579, `s_early` :2919 → :2923, «Borrar todo» :3404 → :3406; `wz_err_due` sigue en :828). La v7.66 todavía no existe y va a tocar la bienvenida (U6, horas: :1773–1794, `total:3` en :1780 pasa a 4), Tu plata (`weekAmount` :2005 → «Por día»), la hoja del ingreso (:3136–3143), Ajustes (:3150) y el diccionario. Todo número de línea de este borrador mayor que ~800 se mueve; los nombres de función no.
**De dónde sale:** de N5, C16 a C24, K3, K4, la pregunta 4 y los conflictos 5, 6, 7 y 17 del borrador de la v7.66 (`docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`, versión 5, `275765a`).
**Revisiones:** la versión 1 y la 2 tuvieron cada una su revisión independiente. La versión 3 (`506a829`) tuvo dos: una con otro modelo (hallazgos A1 a A7) y la de la matemática, independiente y con esfuerzo alto (hallazgos B1 a B6; `/mnt/project-files/revision/v767-revision-yapagaste-2026-10-20.md`, con sus pruebas en `/mnt/project-files/revision/v767-pruebas/`). Esta versión 4 arregla las dos y **no** está revisada. Lo marcado **[cambia una regla]** vuelve a la revisión de la matemática en una ronda corta.

---

## Qué cambió de la v3 a la v4

Cada punto dice qué hallazgo arregla. **[cambia una regla]** marca lo que cambia una regla o una letra recomendada: eso vuelve a la revisión.

**Letras recomendadas.** Antes: «1B 2A 3B (3 segunda parte: C, y E con 1A) 4A». Ahora: **«Todo lo recomendado: 1B 2A 3aB 3bE 4A»**.
- La 3b pasa de C (con E si la 1 es A) a **E** **[cambia una regla]**. Por qué: con la regla nueva de 3aB (punto 1), E ya no aparta a quien cobra el 15: solo espera cuando algo quedó atrás de verdad. Y el costo de C con «Sí», bien corrido, es peor que lo que decía la v3 (punto 2), con la 1 en A y también en B. Con la 1 en C, la 3b recomendada es C.
- Las otras letras no cambian.

**De la revisión de la matemática (B):**
1. **B1 · [cambia una regla]** Con la 3a en B, las filas del mes siguiente salen de **P1**: lo que pediría el día 1 si pagás lo de este mes que trae la tarjeta. Y7 (la 3b) vale solo para **lo que quedó atrás**: lo del mes de hoy que venció antes de que empezara la ventana y no está anotado. Corrido sobre la emulación (E9): con P2 (la v3), el Préstamo queda a medias por ₡27,433 el 1 de noviembre, en los dos órdenes; con P1, queda pagado en los dos órdenes. Con la 3a en A, la 3b sigue valiendo para todo lo que falta del mes de hoy; la pregunta 3a ya dice que, con el día 15, eso pasa todos los meses (N1, N2, N3, Y7, Y8, K2, K3, preguntas 3a y 3b).
2. **B2** El costo de 3b C con «Sí» estaba mal. Corrido sobre la emulación (E8c): nada queda a medias. La Visa de octubre (₡45,000) solo baja ₡17,000 de saldo, y `payConfirm` (:2481) guarda **₡28,000 como intereses**. Son ₡26,000 más que el interés de verdad, que no bajan ninguna deuda ni cuentan como horas. Y el Préstamo recibe ₡35,000 y no ₡62,433. El costo de D sí estaba bien (E8d). Nuevo, corrido sobre la emulación (E8e): con D, si la Visa de octubre se anota después, la Visa queda en **₡1,433** que no se deben (N3, N4, pregunta 3b).
3. **B3 · [cambia una regla]** F1′ b vale para **toda deuda**, no solo para las filas pagadas: el fin del mes de hoy suma el capital de los pagos adelantados de esa deuda, tenga la fila pagada, sin pagar o sin fila. Corrido sobre la emulación (E8c): con la regla de la v3, «Terminás» pasa de oct. 2027 (13) a sept. 2027 (12) el 30 de octubre; con la de la v4 no se mueve. E1 no cambia (N4; K4 gana E3 con «Sí»).
4. **B4** K4: cada mutación tiene ahora un caso donde se ve en pantalla, o dice que no lo tiene. «La base de `payInt` por fecha» e «`insLeft` por fecha» usan un pago adelantado **a medias** (₡30,000 con ₡10,000 de intereses): la hoja del 3 de noviembre arranca en ₡16,145, y con la mutación en ₡15,545 (E8b). «F1 sin "o después"» se ve con E3 y «Sí» (E8c). «`monthEnd` sin sumar» se ve con E1 (ago. 2028 → jul. 2028, E8a) y con E9. La lista de lugares de M1 (conflicto 12) suma `monthPayments` (:1739), `monthBase` (:2571) y `d1State` (:1724).
5. **B5 · [cambia una regla]** Con la 3a en A, la condición de la marca es «el mes que empieza es **posterior** a la marca», no «no es la marca». Modelo (E5d): con «no es», 13,308 de 84,630 corridas preguntan un mes dos veces al cambiar el día de pago; con «posterior», 0. Ninguna salta un mes (N2, Y5, K2).
6. **B6 · [cambia una regla]** Con la 3a en B, la ventana puede traer días del mes anterior (34,711 ventanas en el modelo, abriendo cada 5 días). Las filas de un mes anterior al de hoy **no salen**: la app no lleva atrasos. Es Y27, nueva, por 24 h (N3, K3).

**De la revisión del otro modelo (A):**
1. **A1** Lo que vence el 30 o el 31 del mes anterior y no anotaste, si abrís la app por primera vez en el período después del día 1: no sale en la tarjeta ni en Hoy. Es lo mismo que B6 (Y27; N1, N3, conflicto 9).
2. **A2** Y26 ya no dice «como hoy»: dice «por la fecha del pago, como la app ya cuenta los logros» (Y26, K4, conflicto 17).
3. **A3** El borrador ya no da por hecho qué día cobra Wilmer (Y25, preguntas 2 y 3a, cambios de la versión 3). No está en el repo.
4. **A4** El costo de 1A dice que obliga a E en la 3b.
5. **A5** La línea «Todo lo recomendado: 1B 2A 3aB 3bE 4A» va al principio de la tanda. Las preguntas se llaman 3a y 3b.
6. **A6** La pregunta 4 tiene su «Antes», dice cómo se arma la foto 4A-1 y nombra la regla: «(F1, «La base del mes», v7.61)».
7. **A7** La pregunta 3a B está en palabras simples.

**Otras, que salieron al correr los casos (las vio solo App, sin revisar):**
- **[cambia una regla]** P1 se calcula con la cuenta de `monthEnd` **aunque no haya ningún pago en el mes**. Hoy `monthEnd` devuelve `null` sin pagos, y entonces el «mes 2» da P2 (corrido, E9d: el 15 de octubre sin nada anotado, P1 sale ₡45,000 y ₡35,000; con la cuenta sin ese atajo, ₡17,567 y ₡62,433, lo mismo que pide el 1 de noviembre con la Visa de octubre anotada el 20).
- **[cambia una regla]** «Sí» (1 A) anota primero las filas del mes de hoy y después las del mes siguiente. Con la 1 B, si una deuda tiene dos filas en la hoja (pasa en febrero, E5c), la del mes siguiente se anota después de la otra. Sin eso, el interés de la segunda se calcula sobre el saldo de antes de la primera (es el caso de los ₡1,433).
- Notas 10 a 13 de la revisión de la matemática: K3 gana el caso de la plata extra (E10b) y el de `dueThisMonth` con la 3a en B; K7 dice cuándo puede fallar «guardar 15.5»; E7 tiene el Préstamo que vence el 10 (los montos no cambian).

`ejemplos767.py`, versión 4: E7 con el Préstamo del 10; nuevos E5d (la persona que cambia el día de pago), E8 (copias de la v7.64 que imitan M1), E9 (3a B con P1, y la 3a A con C y D) y E10 (casos de K3). E1 a E7, E5, E5b, E5c y E6 dan lo mismo que en la versión 3, sin errores de consola. E5d da lo mismo que el modelo de la revisión (`modelo_b.py`), con código escrito aparte. E8 da lo mismo que las sondas de la revisión (`sondas_v767.py`) en los casos que comparten.

---

## Lo que decidió Wilmer

En la tanda de la v7.65 y la v7.66 (`https://claude.ai/artifact/RP1qV32fdU9GYcPEbghquG`), escrito en el hilo de Diseño el 20 oct a las 01:56:57Z (7:56 p. m. CR del 19 oct): **«1A 2A 3A 4A 5A · v7.66: 1A 2A 3aB 3bA»** (aviso A079, `docs/avisos.md:87`).
- **3aB**, con el texto de la opción que eligió: «El mes que empieza: pregunta por el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre.» Y el costo que aceptó: «“¿Ya pagaste?” sale de la v7.66 y va en una versión propia […] Hay que calcular de nuevo cosas que hoy la app no calcula (el plan de noviembre antes del 1), con su revisión de la matemática».
- **3bA**: «Sí, junto con “¿Ya pagaste?”: si la 3a es B, en su versión propia». La página decía: «Esto agrega un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés.»
- La página avisaba lo que falta: «Falta una pregunta: qué hace el botón «Sí» de «¿Ya pagaste?». Te la traigo después, con sus fotos […] Con ella van dos detalles más: la fecha del pago anotado y el «Deshacer».» Y en 3b: «el del día todavía no está escrito» (el texto del error).
- Las notas 7 y 8 de la v7.66 («Sin deudas con saldo, o con todo pagado, no pregunta» y «Si ya contestaste […] no te lo vuelve a preguntar hasta tu próximo día de pago. Esto vale por teléfono […] «Borrar todo» lo olvida») iban «con la recomendada si no decís nada». No dijo nada en contra. Siguen siendo **[24 h]**, no palabras suyas.

**El orden:** el 20 oct a las 03:04Z eligió «PRO primero» (aviso A080, `docs/avisos.md:88`). Va v7.65, v7.66, v7.70 PRO y después la v7.67 «¿Ya pagaste?», que sale de la beta si no da el tiempo.

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[la vio, no la dijo]**: estuvo en una página u opción que eligió, pero no son palabras suyas.
- **[24 h]**: no va como pregunta. Se decide con la recomendada y se le avisa (Wilmer, 14 oct, «La regla de las 24 horas: sí»).
- **[pregunta a Wilmer]**: va en la tanda de §3.
- **[cambia una regla]**: cambio de la versión 4 que cambia una regla o una letra recomendada; vuelve a la revisión de la matemática.
- **inferido**: lo deduzco de leer código o documentos; no lo corrí ni lo dijo nadie.
- **corrido**: salió de `ejemplos767.py` (en esta carpeta), que corre las funciones de la v7.64 con reloj fijo en Chromium. **No es una prueba:** usa el código que se quiere probar y no puede fallar contra él. Muestra qué hace hoy la app en cada caso.
- **emulado**: corrido sobre una copia temporal de la v7.64 que imita M1 (E8 y E9). El pago adelantado se guarda con fecha del día 1 del mes para el que cuenta, y la base y el fin de mes suman los adelantados (F1′ y F1′ b, abajo). **No es M1:** la fecha guardada no es la de hoy, así que R6 a, el historial y los logros que leen la fecha no se ven así. Es la misma idea que usó la revisión, con código escrito aparte.

---

## 0. Lo que no cambia

- **El motor:** `simulate` (:1633), `monthSplit` (:1689), `rank` y `dueMin` no se tocan. El modelo de `simulate` en `mathcheck.py` no cambia.
- **El período:** `paydays()` (:1949–1950) no cambia: va del último día de pago (incluido) al siguiente; un día que no existe en el mes pasa al último día. **Corrido:** 240 momentos (80 fechas al azar con semilla 767 y fijas, a las 00:05, 10:00 y 23:55 de Costa Rica) dan lo mismo en `paydays()` y en un modelo aparte escrito desde esa frase.
- **La cuenta del mes:** `monthParts` (:1755–1757) y `freeCash` (:1758) no cambian. En particular la regla 6l R6 a («Tus pagos de este mes», sin deudas con saldo) sigue contando **por la fecha del pago**, desde el último día de pago (spec l. 983–984). Ver N7.
- **«Pagos de este mes»** sigue siendo del mes del calendario (`monthPayments`, :1731–1748; spec l. 151). Lo nuevo le pasa el mes como dato; no cambia lo que muestra hoy.
- **Ajustes** (`setSave`, :3152) sigue guardando el día igual que en la v7.64 (Y23).
- **La app no lleva atrasos** (conflicto 9): lo de un mes que ya terminó y no se anotó no se pide después. Esta versión no lo cambia (Y27).

---

## 1. Los números, uno por uno

### N1 · Por cuáles pagos pregunta (pregunta 3a)

- **La opción que eligió Wilmer decía dos cosas.** Lo aprobado es «3aB = el mes que empieza» (Y2). La opción B de la página decía además «el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre»: eso es texto de la página, **[la vio, no la dijo]** (tanda, `docs/investigacion/2026-10-19/v765/tanda/index.html`, v7.66, pregunta 3a). Abajo, «las dos mitades» son esas dos cosas. Con el día 30 las dos mitades dan lo mismo. Con otros días se separan. La misma duda quedó abierta el 13 oct en el libro de Diseño (fila BETA-YAPAGASTE: «¿pregunta el día que le pagan o el día que vence cada deuda?», texto del libro), después de que Wilmer preguntó, ~1:03 a. m.: «el o10 debería de preguntar cuando te pagan?» (sus palabras; pregunta, no decisión). Es la **pregunta 3a** (Y3).
- **Regla A, la primera mitad:** `mesQueEmpieza()` = el mes del calendario cuyo **día 1** cae en el período `[paydays().last, paydays().next)`. En `AAAA-MM`. La tarjeta pregunta por todas las filas de ese mes.
- **Regla B, la segunda mitad:** la **ventana** va desde el último día de pago o desde la marca, lo que sea más tarde, hasta el día antes del próximo: `[max(paydays().last, marca), paydays().next)`, con la marca de Y5 (sin marca, desde `paydays().last`). Por cada deuda con saldo, la tarjeta pregunta por el pago que **vence en la ventana**. El día de la deuda es el de ese mes (un día que no existe pasa al último, como el día de pago). Cada fila lleva su mes. Puede mezclar el mes de hoy y el siguiente. **[cambia una regla]** Las filas de un mes anterior al de hoy no salen, aunque su día caiga en la ventana (Y27, N3). La marca solo cuenta cuando cambiaste el día de pago en Ajustes después de contestar; si no, la marca es `paydays().last` del período nuevo y da lo mismo.
- **Por qué A existe siempre y es uno solo:** un período mide un mes, de un día al mismo día del mes siguiente (o al último, si no existe). Contiene exactamente un día 1. **Modelo aparte** (Python, desde el texto del spec, sin el JS): los 33,976 períodos de los días de pago 1 a 31, cada día de 2026 a 2028, tienen un solo día 1 (0 fallas).
- **Por qué B no salta ni repite ningún pago, y cuándo sí salta:** los períodos van uno detrás del otro, sin huecos, así que cada vencimiento cae en uno solo. **Modelo aparte** (E5c): de 35,526 pares período–deuda (días de pago y de vencimiento del 1 al 31, 2026 a 2028), 35,472 tienen un solo vencimiento. 27 no tienen ninguno y 27 tienen dos, todos alrededor de febrero, con día de pago del 29 al 31 y deuda del 28 al 30. Ejemplo: día de pago 30 y deuda del 28: del 30 de enero al 28 de febrero no vence nada; del 28 de febrero al 30 de marzo vencen el 28 de febrero y el 28 de marzo (dos filas de la misma deuda).
  - **Con un cambio de día de pago (modelo E5d):** una persona que abre la app todos los días y contesta cada vez: 84,630 corridas, 0 huecos y 0 ventanas encimadas. Si abre cada 5 días: 0 encimadas, pero 962 corridas dejan un hueco. Ejemplo de la revisión: del día 1 al 2 el 2 de noviembre, con la primera apertura el 5: el vencimiento del 1 de noviembre queda fuera de la tarjeta. Ese pago sigue en Hoy, porque es del mes de hoy (**inferido**).
  - **Si abrís la app por primera vez en el período después del día 1** (A1, B6): lo que venció en la ventana pero en el mes anterior no sale. Ejemplo (modelo, E5d): día de pago 30, la primera vez que abrís la app es el 3 de noviembre. La ventana va del 30 de octubre al 30 de noviembre. Una deuda que vence el 30 (o el 31) venció el 30 (o el 31) de octubre: esa fila es de octubre y no sale, ni en la tarjeta ni en Hoy. Su pago de noviembre vence el 30 de noviembre, que ya es del período siguiente (30 nov – 30 dic). Así que ese pago de octubre no se pregunta nunca. Es lo mismo que pasa hoy el 1 de cada mes (conflicto 9). Abriendo cada 5 días, 34,711 ventanas (sin contar la primera) traen días del mes anterior.
  - **O sea:** ningún pago se salta si abrís la app en cada período antes de que termine el mes del pago.
- **Ejemplos de A** (modelo; el período coincide con la app):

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

- **Las dos con el mismo caso** (E7, **corrido** para los montos): día de pago 15, Préstamo ₡800,000 (₡35,000, vence el 10), Visa ₡120,000 (mínimo ₡10,000, vence el 20), ₡80,000 al mes, bola de nieve. El préstamo de octubre anotado el 10. Con esta Visa, P1 = P2 (los dos dan ₡45,000 y ₡35,000).

| Día de pago | Hoy | A pregunta por | B pregunta por |
|---|---|---|---|
| 15 | 15 oct | Préstamo del 10 nov (₡35,000) y Visa del 20 nov (₡45,000) | Visa del 20 oct (₡45,000) y Préstamo del 10 nov (₡35,000) |
| 30 | 30 oct | Préstamo del 5 nov y Visa del 15 nov | lo mismo |
| 30, con una deuda que vence el 30 | 30 oct | la del 30 nov | la del 30 oct |
| 1 | 1 nov | todo noviembre (filas reales) | lo mismo |

- **Qué mitad cumple cada una:** A cumple «el mes que empieza» y rompe «el que pagás con la plata de hoy»: con el día 15, la Visa del 20 de noviembre se paga con la plata del 15 de noviembre, y la del 20 de octubre, que se paga con la de hoy, ya se preguntó el 15 de setiembre. B cumple «el que pagás con la plata de hoy» y rompe «el mes que empieza»: mezcla octubre y noviembre. Con el día 30 cumplen las dos, salvo con deudas que vencen el 30 o el 31.

### N2 · Cuándo sale y cuándo deja de salir

- **Qué significa:** el día que te pagan, o la primera vez que abrís la app después, una tarjeta en Hoy te pregunta si ya pagaste.
- **Regla propuesta.** La tarjeta sale en Hoy si se cumplen todas:
  1. **[cambia una regla]** con la 3a en A, el mes que empieza es **posterior** a la marca guardada (`mesQueEmpieza() > marca`; los textos `AAAA-MM` se comparan bien), o no hay marca. Con la 3a en B, la marca es una fecha y la tarjeta sale si es anterior a `paydays().next` (Y5). La marca va fuera de `S`, en `KEY+'.yaPagaste'`;
  2. hay alguna deuda con saldo (`d.balance > .005`) (Y6);
  3. las filas de N3 tienen al menos una sin pagar con monto mayor que 0 (Y6);
  4. no estás en la bienvenida, Armá tu plan, el recorrido de Hoy ni con datos de ejemplo, como las tarjetas de instalar y de copia (`nudgeCard`, :2146) (Y15).
- **Si falta algo del mes de hoy (la 3b, Y7):**
  - **Con la 3a en B, «falta algo» es solo lo que quedó atrás:** las filas sin pagar del mes de hoy que vencen **antes** de que empiece la ventana. Lo del mes de hoy que vence dentro de la ventana va en la tarjeta: no es «falta algo». **[cambia una regla]**
  - **Con la 3a en A, «falta algo» es cualquier fila sin pagar del mes de hoy.** Con un día de pago que no es fin de mes, eso pasa **todos los meses**: con el día 15 y una deuda que vence el 20, el 15 ese pago todavía no vence y está sin pagar.
  - Con C o D la tarjeta sale igual, sin esperar. Con E hay una condición 5: «no queda nada que falte»; la tarjeta sale cuando anotás lo que falta, o desde el día 1 (ahí lo de octubre ya no se pide: no hay atrasos). E se aparta de Y4, que está aprobada («pregunta el día que te pagan»): con la 3a en B, solo para quien dejó algo atrás; con la 3a en A, para todos los que cobran el 15 y tienen una deuda que vence después del 15.
- **Deja de salir** cuando contestás («Sí» o «Todavía no»): se guarda la marca = `mesQueEmpieza()` (con la 3a en B, la fecha del próximo día de pago). Vuelve en el siguiente período.
- **Por qué la marca es el mes y por qué «posterior» y no «no es»:** si cambiás el día de pago en Ajustes después de contestar, el mes que empieza puede moverse para atrás. Ejemplo: contestaste el 30 de octubre con día 30 (marca `2026-11`). El 31 de octubre ponés día 1: el período es 1 oct – 1 nov y el mes que empieza es octubre. Con «no es la marca», sale otra vez con octubre, y el 1 de noviembre sale otra vez con noviembre. Con «posterior a la marca» no sale ninguna de las dos veces. **Modelo (E5d):** una persona que abre la app todos los días, contesta cada vez y cambia el día de pago una vez (días viejo y nuevo del 1 al 31, el cambio un día sí y uno no de octubre a marzo): con «no es», 13,308 de 84,630 corridas preguntan un mes dos veces; con «posterior», 0. Ninguna de las dos salta un mes. Con la marca = `localISO(paydays().last)` (lo que proponía la v7.66, N5a) saldría otra vez al pasar del día 30 al 15 (`2026-10-15` ≠ `2026-10-30`).

| Caso | Qué pasa |
|---|---|
| Día de pago hoy, octubre pagado | Sale con lo de noviembre |
| Día de pago hoy, algo de octubre quedó atrás | La 3b (Y7). E: no sale hasta que anotás lo que falta (o el 1 de noviembre). C: sale igual, contando que lo de atrás no se paga. D: sale igual, contando que sí. Arriba, Hoy sigue pidiendo lo de octubre con «Ya pagué» |
| Día 31 en noviembre | El período empieza el 30: sale el 30 con lo de diciembre |
| Día 30 en febrero | Sale el 28 (o el 29 en 2028) con lo de marzo |
| Te pagan el 1 | Sale el 1 con las filas reales del mes (no hace falta proyectar) |
| Te pagan el 15 | Sale el 15. Con la 3a en A, con todo noviembre (y la Visa del 20 de octubre cuenta como «falta algo»); con la 3a en B, con lo que vence del 15 de octubre al 14 de noviembre (N1) |
| Abrís la app por primera vez en el período el 3 de noviembre | 3a A: sale con las filas reales de noviembre que falten. 3a B: sale con lo de noviembre que vence en la ventana; lo de octubre de la ventana no sale (Y27) |
| Recargar sin contestar | Sale otra vez (la marca se guarda al contestar, no al mostrar) |
| Recargar después de contestar | No sale |
| Cambiás el día de pago después de contestar | No te pregunta otra vez lo que ya contestaste (Y5) |
| «Borrar todo» | Borra la marca (:3404 hoy borra `KEY`, `.wizPausa` y `.wiz`; se agrega `.yaPagaste`) |
| Terminaste la bienvenida en este período | No sale hasta el siguiente: `onbFinish` guarda la marca (Y15) |
| Sin plan armado (solo la deuda de la bienvenida) | Sale igual, con esa deuda (Y16) |
| Sin deudas con saldo, o todo lo de la tarjeta pagado | No sale (Y6) |
| Dos teléfonos | Pregunta en los dos (marca por teléfono; el respaldo está apagado en la beta) |
| Datos de ejemplo | No sale |
| Con la tarjeta de instalar o de copia pendiente | Sale «¿Ya pagaste?» sola; las otras esperan a que la contestés (Y14) |

### N3 · Las filas: el plan del mes siguiente, antes de que empiece

- **Qué significa:** cuánto le toca a cada deuda en noviembre, visto antes del 1 de noviembre.
- **Hay dos lecturas, y el motor da las dos:**
  - **P2 · el mes 1 del motor con los saldos de hoy.** Es lo que «Pagos de este mes» va a pedir el 1 de noviembre si no anotás nada más.
  - **P1 · el mes 2 del plan desde la base de octubre.** Es lo que pediría el 1 de noviembre **si pagás lo que falta de octubre**: cada deuda termina octubre como dice `monthEnd` (:2575) y noviembre se reparte con esos saldos. **[cambia una regla]** P1 se calcula con la cuenta de `monthEnd` **aunque no haya ningún pago en octubre**: hoy `monthEnd` devuelve `null` sin pagos del mes, y con eso el «mes 2» sale igual a P2 (corrido, E9d).
- **Cuándo difieren (corrido, E3):** Visa ₡60,000 al 40 % (mínimo ₡10,000, vence el 15), Préstamo ₡800,000 al 24 % (₡35,000, vence el 5), ₡80,000 al mes, bola de nieve, día de pago 30. El préstamo de octubre anotado el 5; la Visa de octubre **sin anotar** el 30:
  - P2: Visa ₡45,000, Préstamo ₡35,000.
  - P1: Visa ₡17,567, Préstamo ₡62,433.
  - El 1 de noviembre sin anotar la Visa, «Pagos de este mes» dice Préstamo ₡35,000 y Visa ₡45,000 (= P2).
  - Si la Visa de octubre se anota el 31 (₡45,000), el 1 de noviembre dice Préstamo ₡62,433 y Visa ₡17,567 (= P1).
- **Con el mes de hoy pagado, P1 = P2** (`monthEnd` deja el saldo de hoy en las filas pagadas, :2577). Corrido: una tarjeta (E1) y dos deudas con octubre pagado (E2) dan lo mismo por las dos vías, y lo mismo que «Pagos de este mes» el 1 de noviembre (E2: Visa ₡45,000 y Préstamo ₡35,000 el 30 de octubre y el 1 de noviembre).
- **Con la 3a en B: las filas del mes siguiente salen de P1 [cambia una regla] (B1).** La tarjeta trae las filas del mes de hoy que vencen en la ventana. «Sí» quiere decir que las pagaste. Así que lo de noviembre se calcula contando que esas filas se pagan. Con P2 (lo que decía la v3), el monto de noviembre depende de qué anotás primero. **Emulado (E9):** día de pago 15, Visa ₡60,000 (vence el 20), Préstamo ₡800,000 (vence el 10, el de octubre anotado el 10), ₡80,000 al mes. La tarjeta del 15 de octubre trae la Visa del 20 de octubre (₡45,000) y el Préstamo del 10 de noviembre:
  - con P2, el Préstamo de noviembre pide ₡35,000. Anotados los dos, en cualquier orden, el 1 de noviembre el Préstamo **queda a medias: faltan ₡27,433** (pagado ₡35,000 de ₡62,433), sin que la persona haya olvidado nada;
  - con P1, pide ₡62,433. Anotados los dos, en cualquier orden, el 1 de noviembre el Préstamo sale pagado con ₡62,433 y la Visa pide ₡17,567, que se pregunta el 15 de noviembre.
  - El ₡27,433 sale cada vez que pagar lo de este mes termina una deuda el mes siguiente: el mes antes de cada «pagaste una deuda».
- **Lo que quedó atrás (la 3b, Y7; [pregunta a Wilmer, 3b]).** Con la 3a en B: las filas sin pagar del mes de hoy que vencen antes de la ventana. Con la 3a en A: todas las filas sin pagar del mes de hoy. Las tres opciones:
  - **C · sale igual, contando que lo de atrás no se paga.** Las filas del mes siguiente salen de P1, pero las deudas de lo que quedó atrás se quedan con su saldo de hoy (con la 3a en A, eso es P2). En E3 da lo mismo que P2: Préstamo ₡35,000 y Visa ₡45,000. **Corrido, E9d:** día 15, el Préstamo del 10 de octubre quedó atrás y la Visa del 20 va en la tarjeta: la tarjeta pide para el Préstamo de noviembre ₡62,433; el 1 de noviembre, con la Visa anotada y el Préstamo de octubre no, la app pide lo mismo (₡62,433 y Visa ₡17,567). *Costo con «Sí» y lo de atrás anotado después* (**emulado**, E8c, con la 3a en A o en B y el día 30): el 30 de octubre «Sí» anota para noviembre el Préstamo (₡35,000) y la Visa (₡45,000); la Visa queda en ₡17,000. El 31 se anota la Visa de octubre: la hoja pide ₡45,000 con ₡2,000 de intereses, pero `payConfirm` (:2481) no deja que el capital pase del saldo. Baja ₡17,000 y **guarda ₡28,000 como intereses**. El 1 de noviembre todo sale pagado y «Terminás» dice oct. 2027. Nada queda a medias, pero ₡26,000 quedan anotados como intereses que no existieron: no bajan ninguna deuda ni cuentan como horas (las horas salen del capital, **inferido** de :2481). Y el Préstamo recibe ₡35,000 y no los ₡62,433 que le tocaban. En los dos órdenes da lo mismo. Pasa igual con la 1 B si anotás la Visa de noviembre por ₡45,000; con la 1 C no pasa. **Con la 3a en A y el día 15 pasa todos los meses** (emulado, E9c: «Sí» el 15 y la Visa de octubre el 20: los mismos ₡28,000).
  - **D · sale igual, contando que lo de atrás se paga (P1).** Visa ₡17,567 y Préstamo ₡62,433 el 30 de octubre (**corrido**, E3). *Costo:* si la Visa de octubre no se anota nunca, el 1 de noviembre la app pide Visa ₡45,000 y Préstamo ₡35,000 (**corrido**): la tarjeta y el día 1 no coinciden. Con «Sí» en la 1 A, la Visa queda a medias: faltan ₡27,433 (pagado ₡17,567 de ₡45,000) y el Préstamo sale pagado con ₡62,433 (**emulado**, E8d). Si la Visa de octubre se anota después de «Sí», la Visa queda en **₡1,433** que no se deben y el 1 de noviembre pide ₡1,433 más (**emulado**, E8e; con la 3a en A y el día 15, E9c). Por qué: «Sí» anotó la Visa de noviembre con ₡2,000 de intereses, calculados sobre ₡60,000; con octubre pagado el saldo era ₡17,000 y el interés, ₡567 (a mano: ₡17,000 × 40 % ÷ 12; la diferencia, ₡1,433, es lo que queda).
  - **E · espera a que lo de atrás esté anotado.** Sale cuando anotás lo que falta, o desde el 1 con las filas reales. Ahí P1 = P2: anotada la Visa de octubre el 30, la tarjeta dice Visa ₡17,567 y Préstamo ₡62,433, lo mismo que el 1 de noviembre (**corrido**, E3). Ningún «Sí» se anota con lo de atrás sin pagar, así que no pasa ninguno de los costos de C y D. *Costo:* se aparta de Y4 (aprobada) para quien dejó algo atrás: no ve la pregunta el día de pago. Arriba ve lo que falta con «Ya pagué». Con la 3a en A, el costo es para todos los que cobran el 15 y tienen una deuda que vence después.
  - Sin nada atrás, las tres dan lo mismo (Y8).
- **Las filas son:**
  - **con la 3a en A, antes del día 1:** `monthPayments(S.debts, S.budget, S.method, undefined, M)` con `M = mesQueEmpieza()`, donde ese `M` cambia, en vez del mes de hoy: los pagos que cuentan para `M` (N4), su interés ya anotado (`recInt`), las deudas quitadas con pagos en `M` (ninguna antes del 1) y el pago de antes del plan (`d1State`) con pagos en `M` (ninguno). Sin pagos para `M`, es exactamente `monthSplit(S.debts, S.budget, S.method)`: el mes 1 con los saldos de hoy (P2); con la 3b en D, desde los saldos de P1;
  - **con la 3a en A, desde el día 1:** las filas sin pagar de `monthPayments()` de hoy, como «Pagos de este mes»;
  - **con la 3a en B:** las filas del mes de hoy que vencen en la ventana salen de `monthPayments()` de hoy (las sin pagar). Las del mes siguiente salen de la proyección de arriba, con `M` = ese mes y los saldos de fin de mes de P1 (con la 3b en C, sin contar lo que quedó atrás). **[cambia una regla]** Las de un mes anterior al de hoy no salen (Y27).
- **Monto de cada fila:** `x.amount` (lo que falta; con un pago a medias, lo que falta y no la parte entera: 6l S P6 a). El día de cada fila es el de la deuda **en el mes de la fila** (hoy `dueThisMonth`, :2883, usa el mes de hoy: una deuda del 31 diría 31 el 30 de octubre aunque en noviembre toca el 30). Hace falta `dueIn(d, M)`.
- **Invariante principal:** las filas del mes siguiente que muestra la tarjeta el día de pago = las filas sin pagar de «Pagos de este mes» el día 1 de ese mes, si entre los dos días anotás, con lo que piden, las filas del mes de hoy que trae la tarjeta, y nada más: no se cambia el pago al mes, el orden ni las deudas. Con la 3b en C, vale también si lo que quedó atrás no se anota. Vale con bola de nieve y avalancha, compras a cuotas, pólizas, la deuda de la bienvenida, dólares y céntimos.
- **Lo que no entra en el mes siguiente (inferido, se prueba):** la plata extra de octubre (`xcOf` con `ym` = octubre), los pagos de octubre a deudas quitadas (`goneOf`), el pago de antes del plan de octubre (`d1State`) y el interés anotado en octubre (`recInt`). Todos filtran por `ym` hoy (:1720, :1728, :1698, :2572); con `M` = noviembre no ven nada de octubre.
- **Lo que la app ya hace y aquí se ve más (conflicto 9, Y27):** si la Visa de octubre nunca se anota, el 1 de noviembre la app pide la parte normal de noviembre y lo de octubre desaparece. No lleva atrasos. No se cambia en esta versión.

### N4 · A qué mes cuenta un pago anotado antes del 1

**Hoy (corrido, E1).** Tarjeta BAC ₡900,000 al 36 %, mínimo ₡55,500, vence el 15, día de pago 30, ₡55,500 al mes. El 15 de octubre se anota el de octubre (₡55,500; intereses ₡27,000). El 30 de octubre se anota ₡55,500 más, con la idea de que es el de noviembre:
- la hoja «Ya pagué» arranca «Intereses incluidos» en **₡0** (el interés de octubre ya está anotado) y todo baja el saldo (₡871,500 → ₡816,000);
- «Pagos de este mes» dice la tarjeta **pagada con ₡111,000** (los dos cuentan para octubre, :1695);
- «Terminás» pasa de **ago. 2028 (23 meses) a jun. 2028 (21)** ese mismo día: lo pagado de más que la parte de octubre cuenta como plata extra (F5 A, spec l. 1297);
- el 1 de noviembre, Hoy **vuelve a pedir ₡55,500** por la tarjeta.
- Sin anotar nada el 30, el 1 de noviembre dice ago. 2028 con 22 meses (F4: N baja en 1).

Con 3aB, eso no sirve: la pregunta dice «lo de noviembre» y la app lo guarda como octubre. Hoy además no hay dónde anotar un pago normal de noviembre antes del 1: los tres «Ya pagué» (Hoy :1817, «Pagos de este mes» :1862, Deudas :1928) salen solo en filas sin pagar del mes del calendario; con octubre pagado, solo queda «Anotar un pago extra», que es otra cosa.

**Opciones (M1 contra M3 es la pregunta 4; la regla escrita va a la revisión de la matemática):**

| | Regla | Lo que cuesta |
|---|---|---|
| **M1** | El pago guarda a qué mes cuenta en un campo nuevo, `mes: 'AAAA-MM'`, solo cuando se anota desde «¿Ya pagaste?» para un mes después del de hoy. La fecha es la de hoy. Todo lo que agrupa pagos por mes usa `mesDe(p) = p.mes \|\| p.date.slice(0,7)`. Lo que cuenta por período (R6 a) sigue por la fecha. La base del mes (F1) suma también los pagos adelantados (ver abajo) | Un campo nuevo en cada pago así anotado: `okShared` y `okFile` lo validan (:3200–3214). Unos diez lugares cambian `p.date.startsWith(ym)` por `mesDe` y cinco suman los adelantados a la base o al fin de mes (conflicto 12). **Cambia F1, una regla que Wilmer aprobó el 14 oct** (spec l. 1292; aprobación «Aprobar todo», 20:19Z, l. 1275). `mathcheck.py` gana pagos adelantados en la fecha quieta. `dataSig` (:1560) ya firma `S.payments`: cambia solo cuando hay un pago así, sin cambio de una sola vez |
| **M2** | Sin campo: el pago se guarda con la fecha del día que vence en el mes siguiente (15 nov) | Una fecha que todavía no pasó: `okDate` (:2485) la cambia hoy por hoy, y el campo de fecha tiene `max` = hoy (:2458). El historial y el CSV muestran «15 de noviembre» el 30 de octubre. R6 a la cuenta desde su día (spec l. 1000, «Un pago con fecha futura cuenta desde su día»). F1 igual tiene que sumar los pagos de fecha futura. Es lo que C21 B de la v7.66 descartaba |
| **M3** | Como en la v7.64: cuenta para el mes de su fecha | Lo de E1: octubre pagado dos veces, «Terminás» salta dos meses, y el 1 de noviembre pide otra vez. Solo sirve si «Sí» no anota nada (pregunta 1, C) |
| **M4** | «El mes» pasa a ser el período en toda la app | Cambia `monthPayments`, la fecha quieta, `mathcheck.py`, las pruebas de 6l, Tu plan y el paso 5. Es otra versión entera. No lo recomiendo |

**[pregunta a Wilmer, 4]**, solo si la pregunta 1 queda en A o B (con C es M3 y no hay pregunta). La pregunta 4 pone M1 (A) contra M3 (B), con un antes y un después. M2 y M4 no van: cuestan más que M1 y no dan nada que M1 no dé. **M1 cambia F1, que está aprobada** (14 oct): por eso es pregunta y no va por 24 h. Recomiendo M1. Con la 3a en B, cada fila cuenta para el mes en que vence (las del mes de hoy no llevan `mes`). Lo que pesa: M1 deja la fecha verdadera (la plata salió el 30 de octubre, como decía la opción 3aB), R6 a no cambia y la cuenta del 1 de noviembre queda igual que si lo anotaras ese día.

**M1 escrito para el spec (propuesta):**
- **F1′ · La base del mes `M`.** Para cada deuda: su saldo de hoy más el capital de los pagos normales que cuentan para `M` **o para un mes después de `M`**. Hoy (F1, l. 1292) solo suma los de `M`. Sin pagos adelantados da lo mismo que F1. El «o después» no es un cambio de `startsWith`: se suma donde se arma la base, en `monthPayments` (`start`, :1739), `monthBase` (:2571) y `d1State` (`st`, :1724).
- **F1′ b · El fin del mes de hoy** (`monthEnd`, :2575). **[cambia una regla]** En **toda deuda**, la cuenta de `monthEnd` parte del saldo de hoy **más el capital de los pagos adelantados de esa deuda**: con la fila pagada, ese es el fin de mes; con la fila sin pagar, a eso se le resta lo que pide menos su interés y su póliza; sin fila, se le suma el interés. La v3 lo decía solo para las filas pagadas. **Emulado (E8c):** E3 con la Visa de octubre sin pagar y «Sí» el 30 de octubre: con la regla de la v3, «Terminás» pasa de oct. 2027 (13 meses) a sept. 2027 (12) ese mismo día, porque la Visa sin pagar parte del saldo ya bajado por el adelanto. Con la de la v4 queda en oct. 2027 (13). E1 no cambia: ago. 2028 (23) con las dos (E8a). Sin esto, «Terminás» se mueve el día del adelanto (rompe F3).
- **Interés del pago adelantado (U2).** La hoja «Ya pagué» abierta para `M` calcula con `payInt(d, total, insLeft(d, M), M)`. En `payInt` cambian **dos** cosas:
  - `here` (los pagos de `M`, :2471) pasa a `mesDe`. En E1, el 30 de octubre: ₡871,500 × 36 ÷ 1200 = **₡26,145** de intereses, no ₡0 (**emulado**, E8a).
  - **la base** (:2470) es hoy «saldo de hoy + capital de los pagos con **fecha** desde el 1 de `M`». Pasa a «fecha desde el 1 de `M` **o** `mesDe(p) >= M`», como F1′. Sin eso, después del 1 la base de `M` sale con el saldo ya bajado por el adelanto. Se nota con un adelanto **a medias**, que deja la fila de `M` pidiendo algo más. **Emulado (E8b):** en E1, el 30 de octubre se anotan ₡30,000 para noviembre con ₡10,000 de intereses escritos a mano. El 3 de noviembre la fila pide ₡25,500 y la hoja «Ya pagué» arranca «Intereses incluidos» en **₡16,145** (₡26,145 − ₡10,000). Con la base por fecha arrancaría en **₡15,545** (₡851,500 × 3 % − ₡10,000). Con el adelanto entero (₡55,500) no hay caso: la fila de noviembre ya sale pagada y no hay «Ya pagué».
  - `insLeft` (:2468, por `monthRegular`) igual: con un préstamo con póliza y un adelanto a medias, la póliza de `M` no se vuelve a pedir.
- **El orden [cambia una regla].** El interés de un adelanto se calcula sobre la base de `M`, que no sabe de una fila del mes de hoy de esa misma deuda que todavía no se anotó. Si esa fila se anota después, el interés del adelanto quedó calculado de más (es el caso de los ₡1,433 de N3 D). Por eso «Sí» (1 A) anota primero las filas del mes de hoy y después las del mes siguiente, y con la 1 B, si una deuda tiene dos filas en la hoja (pasa en febrero, N1), su «Ya pagué» del mes siguiente sale cuando la otra está anotada (**inferido**: no corrido con la hoja). Con la 3b en E, ninguna tarjeta sale con lo de atrás sin pagar, así que solo queda el caso de febrero.
- **Qué no cambia:** la fecha del pago es hoy (Y11); el historial, el CSV y R6 a usan la fecha.
- **Invariante:** anotar el 30 de octubre lo de noviembre desde la pregunta deja, el 1 de noviembre, los mismos saldos, filas, «Terminás», N, horas (`hoursFloor`) y logros que anotarlo el 1 de noviembre con «Ya pagué» (salvo la fecha guardada y el campo `mes`). **Emulado (E8a), con E1:** el 30 de octubre, después: tarjeta pagada con ₡55,500, «Terminás» ago. 2028 (23), saldo ₡842,145. El 1 de noviembre: pagada, ago. 2028 (22), racha «al día» 2. Lo mismo que da la v7.64 anotando el 1 (**corrido**, E1).
- **Lo que queda distinto, a propósito:** un «Ya pagué» de Deudas o de Hoy sigue contando para el mes de su fecha. Solo la pregunta adelanta. Ver conflicto 6.

### N5 · Qué hace «Sí»

**[pregunta a Wilmer, 1].** Tres opciones; cada una con su costo en §3. Resumen de la cuenta:
- **A · anota todo de una vez.** Por cada fila de N3 sin pagar, lo mismo que «Ya pagué» con la hoja sin tocar: total = `x.amount`; intereses = el campo que arranca `payInt` con el mes de la fila (U2); póliza = `insLeft(d, M)` en préstamos; compras a cuotas sin intereses (`shPay`, :2455); fecha = hoy; `mes` = el mes de la fila si es después del de hoy (M1, si la pregunta 4 queda en A); las mismas guardas de `payConfirm` (:2477–2481). **[cambia una regla]** Primero las filas del mes de hoy, después las del siguiente (N4, «El orden»). Un «Deshacer» quita todo (Y12). Con la 3a en B y P1, el orden de las filas no cambia los montos (**emulado**, E9: los dos órdenes dan lo mismo el 1 de noviembre). Con P2 sí los cambiaba (los ₡27,433).
- **B · abre «Pagos de {mes}».** La hoja de «Pagos de este mes» (`shMonth`, :1856) con las filas de N3, y cada «Ya pagué» abre la hoja de siempre para el mes de la fila (M1, si la pregunta 4 queda en A). Desde el día 1 es la misma «Pagos de este mes». Ya no choca con 3aB, porque la hoja recibe el mes; el choque que anotaba la v7.66 (pregunta 4 B) era llevarte a la de hoy, que el 30 de octubre muestra octubre.
- **C · solo cierra la tarjeta.** No anota nada. El 1 de noviembre Hoy pide los pagos como siempre. Sin cuenta nueva (M3).

### N6 · El campo «Día de pago» de la bienvenida

- **Dónde:** en la pantalla «¿Cuánto te llega al mes?» (hoy paso 3 de 3, `onbStep === 4`, :1780–1782; con U6 en la v7.66, paso 3 de 4), al lado del monto, en una fila de dos campos (`.two`, como en Armá tu plan :2805). **[aprobado]** 3bA.
- **Rótulo:** «Día de pago» / «Payday», que ya existe (`f_payday`, :1046 y :1454; Ajustes). **[la vio, no la dijo]**: la foto 3b A lo traía (««Día de pago» es la palabra que ya usa Ajustes»).
- **El campo:** como `wDue` de Armá tu plan (`inputmode="numeric" autocomplete="off"`, :2805), con `enterkeyhint="next"`.
- **Cómo se lee lo escrito (corrido, E6):** `num()` (:2442) lee «15,5» y «15.5» como 15.5, «-5» como 5, «1e1» como 11, «1.234.567» como 1234567, «₡700,000» como 700000 y «abc», «» y «0» como 0. Lo que haría cada regla que ya existe:

| Escrito | Ajustes en la v7.64 (:3152) | Armá tu plan en la v7.64 (:2627, :2630) |
|---|---|---|
| «», «0», «abc», «0,4» | guarda 1, sin aviso (nota 5g de la revisión) | error «El día que toca pagar va del 1 al 31.» |
| «15,5» | 16 | 16 |
| «32», «45», «31,6», «1.234.567», «₡700,000» | 31, sin aviso | error |
| «-5» | 5 | 5 |
| «1e1» | 11 | 11 |
| « 7 », «07» | 7 | 7 |

- **La validación y el texto del error:** **[pregunta a Wilmer, 2]**. Ver §3. Con 2 A (o C), la regla mira el texto escrito, no `num()`: sin los espacios de los lados, solo dígitos (`/^[0-9]{1,2}$/`) y de 1 a 31. `num()` no sirve para revisar: lee «-5» como 5 y «1e1» como 11 (E6).
- **Los dos campos mal:** sale el error del monto (como ya hace la bienvenida, :1786) y el foco va al monto; al arreglarlo, sale el del día (Y20).
- **Lo que guarda:** `onbFinish` (:1787) escribe `payday: onbData.payday` en vez de `30`. Recargar en la bienvenida retoma el día: `onbDraft` (:1794) ya guarda `onbData` entero; el que lo lee al arrancar (:3451) acepta solo `debt`, `pay` y `sal` y tiene que aceptar `payday` si es un entero de 1 a 31, o descartarlo (Y21). El paso al que vuelve (:3451, `onbStep = … onbData.sal > 0 ? 5 : 4`) no puede pasar del ingreso si el día no sirve.
- **Diseño (CLAUDE.md, «Diseño»):** fila de dos campos alineada abajo, nada fuera de pantalla a 390, 360 y 320 px, de día y de noche, en español y en inglés, y con la letra angosta. El error va en el `onbErr` que ya existe (:1781): un solo renglón de error a la vez.
- **«Atrás»:** vuelve con el día escrito, como con los montos.
- **Lo que cambia, y para quién:** para quien entra por la bienvenida desde la v7.67, «Hasta tu día de pago» de Hoy (:1843) y de Tu plata dicen el día real desde el primer día. **No es para todos.** Quien ya usa la app, Wilmer incluido, sigue con el día que tiene: el 30 que puso `onbFinish`, si nunca lo cambió en Ajustes. La app no sabe si ese 30 lo eligió la persona o lo puso la bienvenida. Propuesta (Y25): no tocar lo guardado ni volver a preguntar; al salir la v7.67, avisarle a Wilmer y a cada persona de la beta que revise «Día de pago» en Ajustes. Costo: hasta que lo cambie, quien cobra el 15 ve «hasta el 30» (spec l. 1889) y «¿Ya pagaste?» le sale el 30.

### N7 · «Tus pagos de este mes» (6l R6 a) y la fecha

- **Regla:** no cambia. Sin deudas con saldo, la parte de deudas de «Tu mes» es lo pagado (pagos normales) **con fecha** desde el último día de pago (:1755–1756). Con M1 la fecha es hoy, así que un pago adelantado anotado el 30 de octubre cuenta en el período que empezó el 30, que es el de la plata que lo pagó. Eso calza con lo que decía la opción 3aB («la plata del 30 de octubre»; [la vio, no la dijo]).
- **Corrido (E4):** una tarjeta de ₡40,000, el de octubre el 15 (₡10,000) y el resto, ₡31,000, el 30 de octubre: «Tus pagos de este mes» dice ₡31,000 el 30 de octubre y el 1 de noviembre, y ₡0 el 30 de noviembre. Con M2 (fecha futura) contaría desde el 15 de noviembre.
- **Ojo: los ₡31,000 no son lo que anotaría «Sí».** La fila de noviembre de esa tarjeta sería ₡10,000 (el pago al mes; **inferido** de `monthSplit` con una sola deuda, no corrido). Con ₡10,000 la deuda sigue con saldo, y R6 a no se usa. E4 es quien paga todo el 30 de octubre: con la pregunta 1 en B, cambiando el monto a ₡31,000 en la hoja «Ya pagué» de noviembre.
- **`dataSig`** (:1560): el pago adelantado entra en `S.payments` como cualquier pago. La marca de N2 queda fuera de `S`, así que contestar la pregunta no cambia `dataSig` y no se pierde un borrador pausado de Armá tu plan (`wizOpen`, :2610). Con la marca dentro de `S` (C23 B de la v7.66) sí se perdería.

---

## 2. Las convenciones

| # | Convención | Viene de | Estado |
|---|---|---|---|
| Y1 | «¿Ya pagaste?» va en su propia versión, la v7.67, después de la v7.66; sale de la v7.66 | 3a | **[aprobado]** 20 oct, 01:56:57Z, «3aB» (A079), con el costo de la opción: «sale de la v7.66 y va en una versión propia». El orden lo puso Wilmer el 20 oct, 03:04Z, «PRO primero» (A080): va después de la v7.70 PRO y sale de la beta si no da el tiempo |
| Y2 | Pregunta por los pagos del mes que empieza | C18 | **[aprobado]** misma respuesta: «3aB» = el mes que empieza. La frase «el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre» es el texto de la opción B de la página, no la escribió Wilmer: **[la vio, no la dijo]**. Con la 3a en B, Y2 pasa a «lo que vence hasta tu próximo día de pago» |
| Y3 | Por cuáles pagos pregunta con días de pago que no son a fin de mes (N1) | 3a | **[pregunta a Wilmer, 3a]**. A: el mes que empieza (la primera mitad de 3aB) · B: lo que vence hasta el próximo día de pago (la segunda mitad). Recomiendo B |
| Y4 | Sale el día que te pagan o la primera vez que abrís la app después, una vez por período | C16 | **[aprobado]** 13 oct, 12:20 p. m., kanban `dis-yapagaste-dia`: **A**, sin nota. Lo que dice la opción A en el libro (fila BETA-YAPAGASTE: «pregunta el día que te pagan, una sola pregunta con los pagos de ese mes; sale al abrir la app ese día o después») es el texto de la tarjeta, **no son palabras de Wilmer**. Palabras suyas: 6 oct, «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste» (`docs/ESTADO.md:146` de `claude/investigacion-finerd`, citado en C16 de la v7.66) |
| Y5 | La marca de «ya contestó» es el mes que empieza (`AAAA-MM`), va fuera de `S` (`KEY+'.yaPagaste'`), se guarda **al contestar** y «Borrar todo» la borra. La tarjeta sale si el mes que empieza es **posterior** a la marca | C23 | **[24 h]**. Lo de fuera de `S`, por teléfono y «Borrar todo» ya fue la nota 8 de la tanda del 19 oct, sin objeción. Lo nuevo: la marca es el mes y no la fecha del día de pago, y se guarda al contestar (recargar sin contestar la vuelve a mostrar). **[cambia una regla]** «posterior», no «no es»: con «no es», 13,308 de 84,630 corridas del modelo preguntan un mes dos veces al cambiar el día (N2). **Con la 3a en B** la marca es otra: la fecha del próximo día de pago (`localISO(paydays().next)`); la tarjeta sale si esa fecha es anterior al `next` de hoy, con lo que vence en la ventana (N1, regla B). Así tampoco repite al cambiar el día (contestó el 30 oct con día 30, marca 30 nov; el 2 nov pone día 15: `next` = 15 nov, no sale; el 15 nov sale solo con lo que vence del 30 nov al 14 dic). Modelo (E5d): 0 huecos y 0 encimadas abriendo la app todos los días |
| Y6 | No sale sin deudas con saldo ni con todas las filas de la tarjeta pagadas | C19 | **[24 h]**, nota 7 de la tanda del 19 oct, sin objeción |
| Y7 | Qué hace la tarjeta si algo quedó atrás (N3) | nuevo | **[pregunta a Wilmer, 3b]**. C: sale igual, contando que lo de atrás no se paga · D: sale igual, contando que sí (P1) · E: espera a que lo de atrás esté anotado. **[cambia una regla]** Con la 3a en B, «quedó atrás» es lo del mes de hoy que venció antes de la ventana; con la 3a en A, todo lo del mes de hoy sin pagar. **Recomiendo E** (con la 1 en C, C). En la v3 recomendaba C, y E con 1A; ver «Qué cambió» |
| Y8 | Sin nada atrás, las filas del mes siguiente antes del día 1 son lo que «Pagos de este mes» pedirá el día 1 si anotás lo del mes de hoy que trae la tarjeta (P1; con el mes de hoy pagado, P1 = P2); desde el día 1, las filas sin pagar de «Pagos de este mes». Con algo atrás, sigue a la 3b | C17 | **[24 h]** (cuenta), en la parte sin nada atrás. **[cambia una regla]** con la 3a en B, P1 y no P2 (B1). Reemplaza a C17 de la v7.66 (inferido, «las filas sin pagar de «Pagos de este mes»»), que con 3aB ya no sirve. Es la «cuenta nueva» que 3aB pidió revisar |
| Y9 | A qué mes cuenta un pago anotado desde la pregunta para el mes siguiente | nuevo | **[pregunta a Wilmer, 4]**, solo con la pregunta 1 en A o B; con C es M3 y no se pregunta. A: M1 (campo `mes`, fecha de hoy) · B: M3 (como en la v7.64). **A cambia F1, aprobada el 14 oct** (spec l. 1292; aprobación l. 1275): no va por 24 h. Recomiendo A (N4) |
| Y10 | Qué hace «Sí» | C20 | **[pregunta a Wilmer, 1]** |
| Y11 | La fecha del pago que anota la pregunta es hoy. Solo con 1 A o 1 B | C21 | **[24 h]** A: hoy · B: el día que vence. **Recomiendo A:** B es M2 (fecha que no pasó todavía). La página del 19 oct dijo que este detalle venía con la pregunta de «Sí» |
| Y12 | Con 1 A, un «Deshacer» quita todo lo que anotó «Sí»; con 1 B, «Deshacer el último pago» como ya hace la app (:3354) | C22 | **[24 h]** A: uno solo · B: uno por uno. **Recomiendo A** (con 1 A): quien tocó «Sí» por error espera volver a como estaba. Mismo aviso que Y11 |
| Y13 | La tarjeta tiene dos botones: «Sí» y «Todavía no». Los dos guardan la marca | nuevo | **[pregunta a Wilmer, 1]** (son textos nuevos y van en las opciones). «Ahora no» (`name_later`) ya existe, pero no contesta «¿Ya pagaste?» |
| Y14 | La tarjeta va donde las de instalar y de copia (`.nudge`, debajo de la tarjeta grande de Hoy) y sale sola: si sale, las otras esperan a que la contestés | nuevo | **[24 h]** A: sola, primero · B: las dos a la vez. **Recomiendo A:** una tarjeta a la vez es lo que ya hace `nudgeCard` (:2146). La foto 3a B de la tanda la puso en ese lugar |
| Y15 | No sale en la bienvenida, Armá tu plan, el recorrido ni con datos de ejemplo; tampoco en el período en que terminaste la bienvenida (`onbFinish` guarda la marca) | nuevo | **[24 h]** A: así · B: sí en el período de la bienvenida. **Recomiendo A:** acabás de anotar tus datos; preguntarte «¿ya pagaste?» al entrar es ruido. Costo: quien termina la bienvenida el 30 de octubre con día 30 no ve la pregunta hasta el 30 de noviembre |
| Y16 | Sin plan armado sale igual, con la deuda de la bienvenida | nuevo | **[24 h]** A: sale · B: solo con el plan armado. **Recomiendo A:** mucha gente de la beta puede no armar el plan; esa deuda es todo lo que la app sabe |
| Y17 | La bienvenida pregunta el día de pago en la pantalla del ingreso, al lado del monto, no en un paso nuevo | C24 | **[aprobado]** 20 oct, «3bA» (sus palabras son solo esas). Lo de «al lado del monto» es el texto de la página, **no son palabras de Wilmer**: «Esto agrega un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés» |
| Y18 | El rótulo es «Día de pago» / «Payday» (`f_payday`, ya existe) | nuevo | **[la vio, no la dijo]**: estaba en las fotos 3b A |
| Y19 | Cómo se valida el día y qué dice el error | nuevo | **[pregunta a Wilmer, 2]** |
| Y20 | Con el monto y el día mal, sale primero el error del monto | nuevo | **[24 h]** A: el del monto primero · B: los dos juntos (dos renglones). **Recomiendo A:** el lugar del error (`onbErr`) es uno y la foto 3b A ya lo mostraba así |
| Y21 | Recargar en la bienvenida retoma el día escrito; un día raro en el borrador se descarta y la bienvenida vuelve a la pantalla del ingreso | nuevo | **[24 h]** (no se ve, salvo al recargar). Sigue la regla de R7-04 (v7.51): montos finitos, paso acotado a lo ya respondido |
| Y22 | «Tus pagos de este mes» (R6 a) sigue contando por la fecha del pago | 6l R6 a | **[24 h]**. Con M1 calza con 3aB (N7). Ver conflicto 5 |
| Y23 | Ajustes guarda el día como en la v7.64 («0» guarda 1 sin aviso; nota 5g) | nuevo | **[24 h]** A: Ajustes sin cambios en esta versión · B: Ajustes da el mismo error que la bienvenida. **Recomiendo A:** no es lo que pidió 3bA y Ajustes tiene sus propias pruebas. Costo: la bienvenida y Ajustes leen distinto el mismo campo (conflicto 8). La hoja del ingreso de la v7.66 (C13, cajita «Día de pago» con «Cambiar») es el lugar natural para igualarlos |
| Y24 | El día de cada fila es el del mes de la fila: una deuda del 31 dice 30 en una fila de noviembre | nuevo | **[24 h]**, como `dueThisMonth` ya hace para el mes de hoy (spec 6l S 2) |
| Y25 | Quien ya usa la app sigue con su día de pago (el 30 de `onbFinish` si nunca lo cambió). No se toca lo guardado ni se vuelve a preguntar; se avisa que lo revisen en Ajustes | nuevo | **[24 h]** A: así · B: preguntarlo una vez a quien tenga el 30. **Recomiendo A:** B es otra pantalla y otro texto, y molesta a quien sí cobra el 30. Costo: hasta que lo cambie en Ajustes, a quien cobra otro día la tarjeta le sale el 30 (N6). La beta todavía no empieza (`payday:30` está en «Queda para después de la primera tanda», spec l. 2193), así que hoy ese costo no le cae a nadie de la beta. A Wilmer le cae si no cobra el 30: no sé qué día cobra (no está en el repo) |
| Y26 | Los logros de un pago anotado desde la pregunta van por la fecha del pago, que es la de hoy (Y11), como la app ya cuenta los logros: anotado el 30 de octubre no gana «Madrugador» («Pagaste antes del día 5», `s_early` :2919); anotado el 1 de noviembre, sí | nuevo | **[24 h]** A: por la fecha del pago · B: un pago adelantado gana «Madrugador». **Recomiendo A:** es nuevo; lo dejo por la fecha para no tocar los logros. B se ve en Progreso: si Wilmer lo quiere, es decisión suya y es un cambio aparte. K4 deja fuera los tres logros sorpresa que leen la fecha |
| Y27 | Lo que venció en un mes que ya terminó y no se anotó no sale en la tarjeta ni en Hoy: la app no lleva atrasos (conflicto 9). Con la 3a en B, las filas de un mes anterior al de hoy no salen aunque su día caiga en la ventana | nuevo (A1, B6) | **[24 h]** A: así · B: la tarjeta trae también lo del mes pasado que no se anotó. **[cambia una regla]** **Recomiendo A:** es lo que ya hace la app desde el día 1 de cada mes; B es llevar atrasos, que es otra versión. Costo: con el día 30, quien abre la app por primera vez en el período el 3 de noviembre nunca ve la pregunta por lo que vencía el 30 o el 31 de octubre (N1) |

**Cuenta:** 27 convenciones. 4 aprobadas (Y1, Y2, Y4, Y17; en Y2, la frase de «la plata del 30» es «la vio, no la dijo»); 1 «la vio, no la dijo» (Y18); 6 en la tanda (Y10, Y13 = pregunta 1; Y19 = pregunta 2; Y3 = pregunta 3a; Y7 = pregunta 3b; Y9 = pregunta 4, solo con 1 A o 1 B); 16 por la regla de 24 h (Y5, Y6, Y8, Y11, Y12, Y14, Y15, Y16, Y20, Y21, Y22, Y23, Y24, Y25, Y26, Y27).

---

## 3. La tanda de preguntas (una, con cinco partes: 1, 2, 3a, 3b y 4; la 4 solo si en la 1 elegís A o B)

**Todo lo recomendado: 1B 2A 3aB 3bE 4A**

Las fotos no existen todavía. Salen de una maqueta sobre la v7.64 con reloj fijo, a 440 y a 320 px, de día, en español; la de inglés donde se dice. Cada una con la banda azul de siempre («Armada a mano sobre la v7.64»).

### Pregunta 1 · ¿Qué hace «Sí»? (Y10, Y13; trae Y11 y Y12; con A o B sigue la pregunta 4)

El 30 de octubre te pagan y la app pregunta por lo de noviembre. Tocás «Sí».
Si la 3a queda en B, el título de la tarjeta y la hoja de B dicen «lo que vence hasta el {date}» en vez del mes, y cada pago cuenta para el mes en que vence.

**Textos nuevos de la tarjeta (las tres opciones los usan):**
- «¿Ya pagaste lo de {month}?» / «Did you pay your {month} payments?»
- Cada fila: nombre, monto y «toca pagar el {day}» (ya existe, `due_day`).
- «Sí» / «Yes».
- «Todavía no» / «Not yet».

**A · La app anota todo de una vez.** Anota cada pago con su monto, con la fecha de hoy, y cuentan para noviembre. Sale «Listo: anotados los pagos de {month}.» / «Done: your {month} payments are logged.» con «Deshacer», que quita todo.
- *Costo:* cambia tus datos sin que veas cada monto. Si pagaste solo uno de los dos, anota los dos. A qué mes cuenta lo que anota, y lo que eso cambia, es la pregunta 4. Un texto nuevo más. **Y te obliga a E en la 3b:** con C o D, si algo quedó atrás y lo anotás después de «Sí», la app guarda montos que no cuadran (₡28,000 anotados como intereses con C; la Visa con ₡1,433 de más, o a medias por ₡27,433, con D).
- *Foto 1A-1:* Hoy, 30 oct, día 30. La lista va por día de vencimiento: Préstamo ₡35,000 (toca pagar el 5) y Visa ₡45,000 (toca pagar el 15); octubre ya pagado. Arriba, «Todo lo de este mes está pagado»; abajo, la tarjeta con las dos filas, «Sí» y «Todavía no».
- *Foto 1A-2:* después de «Sí»: el aviso con «Deshacer».
- *Foto 1A-3:* Hoy el 1 de noviembre: «Todo lo de este mes está pagado».

**B · La app abre «Pagos de noviembre».** Ves las filas de noviembre y anotás cada una con «Ya pagué», como ya se hace en «Pagos de este mes». Desde el 1, es «Pagos de este mes». Texto nuevo: «Pagos de {month}» / «{month} payments».
- *Costo:* un toque más por pago. La hoja «Pagos de este mes» aprende a mostrar otro mes. A qué mes cuenta lo que anotás, igual que en A, es la pregunta 4. Con B también recomiendo E en la 3b: ver el monto no evita el caso malo de C.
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

En la pantalla del ingreso, al lado del monto, está «Día de pago». Hoy Ajustes acomoda lo que escribís, sin avisar: vacío o «0» guarda 1, «45» guarda 31 y «1e1» guarda 11 (E6, **corrido**).

**A · Hay que escribir un día entero, del 1 al 31.** Se aceptan solo números enteros; los espacios de los lados no cuentan y «07» es 7. La app mira lo que escribiste tal cual; no lo acomoda antes de revisarlo (si lo acomodara, «-5» pasaría como 5). Vacío, «0», «45», «15,5», «-5», «1e1» o letras: no avanza y dice «Poné un día del 1 al 31.» / «Enter a day from 1 to 31.» (como «Poné un monto mayor que cero.»).
- *Por qué un texto nuevo y no `wz_err_due`:* ya existe «El día que toca pagar va del 1 al 31.» (:828, Armá tu plan). Habla del día en que vos le pagás a una deuda. Aquí es el día en que te pagan a vos, al lado de «lo que te llega al mes»: ese texto confunde. Si preferís no sumar un texto, decí «2A con el de Armá tu plan».
- *Costo:* un campo obligatorio más en la bienvenida. Unas 21 pruebas que recorren la bienvenida se ponen al día en el mismo commit (K9). Armá tu plan y Ajustes siguen leyendo distinto: «15,5» da 16 y «1e1» da 11 en los dos; «0» da error en Armá tu plan y guarda 1 en Ajustes.
- *Foto 2A-1:* el día en «0» y el error debajo, a 320.
- *Foto 2A-2:* lo mismo en inglés, a 320 («Enter a day from 1 to 31.» en un renglón).

**B · Sin error: la app lo acomoda sola.** Vacío deja el 30; «0» guarda 1; «45» guarda 31; «1e1» guarda 11. Sin texto nuevo. No es igual a Ajustes: allá, el campo vacío guarda 1.
- *Costo:* quien no lo llena queda con el 30, y la pregunta y «Hasta tu día de pago» le llegan el día que no es. «0», «45» o «1e1» guardan un día que la persona no escribió, sin que lo sepa.
- *Foto 2B-1:* el día en «0», sin error; después, Hoy dice «hasta el 1».

**C · Se puede dejar vacío (queda el 30); lo escrito mal da el error de A.**
- *Costo:* el mismo de B para quien no lo llena; el texto nuevo de A.
- *Foto 2C-1:* el día vacío y la app avanza; el día en «45» con el error.

**Recomiendo A.** *Por qué:* 3bA es para tener el día real; un campo que se puede saltar deja a muchos con el 30. El error se parece al del monto.

**Nota (no es parte de la pregunta):** esto cambia solo para quien entra por la bienvenida desde la v7.67. Quien ya usa la app, vos incluido, sigue con el día que tiene: el 30 que puso la bienvenida, si nunca lo cambiaste en Ajustes. Si no cobrás el 30, revisalo ahí. Propongo no tocarlo y avisar a la beta que lo revise en Ajustes (Y25, en la tarjeta de 24 h).

### Pregunta 3a · Si te pagan otro día, no el 30, ¿por cuáles pagos pregunta? (Y3)

La opción B que elegiste decía dos cosas: «el mes que empieza» y «el que pagás con la plata del 30 de octubre». Con el día 30 son lo mismo. Con el día 15 se separan, y hay que elegir una. Es lo que quedó abierto el 13 oct en el libro de Diseño, después de que preguntaste «el o10 debería de preguntar cuando te pagan?»: ¿pregunta el día que le pagan o el día que vence cada deuda?

Ejemplo de las fotos 3aA y 3aB (E7, montos **corridos**): te pagan el 15. El préstamo vence el 10 y la Visa el 20. El préstamo de octubre ya está anotado; la Visa del 20 de octubre, todavía no (todavía no vence). Hoy es 15 de octubre.

**A · El mes que empieza.** El 15 de octubre pregunta por todo noviembre: el préstamo del 10 y la Visa del 20 de noviembre. Título: «¿Ya pagaste lo de {month}?» (el de la pregunta 1).
- *Cumple* «el mes que empieza». *Rompe* «el que pagás con la plata de hoy»: la Visa del 20 de noviembre la pagás con la plata del 15 de noviembre. Y la del 20 de octubre, que pagás con la plata de hoy, nunca se pregunta el día de pago: se preguntó el 15 de setiembre, con lo de octubre.
- *Costo:* pregunta por un pago 36 días antes de que venza; casi siempre vas a decir «Todavía no». Y con el día 15, la Visa del 20 de octubre está sin pagar el día de pago **todos los meses**, aunque no se te olvidó nada: la 3b pesa todos los meses. Con E, a quien cobra el 15 la tarjeta no le sale nunca el día de pago (sale cuando anota la Visa, el 20). Con C, si usa «Sí» y paga la Visa el 20, quedan ₡26,000 anotados como intereses que no existieron, cada mes que lo hace (**emulado**, E9c). Con D, la Visa queda con ₡1,433 que no debe (**emulado**, E9c).
- *Foto 3aA-1:* Hoy, 15 oct, día de pago 15. Arriba, «Tu próximo pago · ₡45,000 · Visa» con «Ya pagué» (la de octubre). Abajo, la tarjeta: «¿Ya pagaste lo de noviembre?», Préstamo ₡35,000 (toca pagar el 10) y Visa ₡45,000 (toca pagar el 20).

**B · Lo que vence hasta tu próximo día de pago.** El día que te pagan, la tarjeta pregunta por cada pago que vence desde ese día hasta el día antes del próximo pago. El 15 de octubre: la Visa del 20 de octubre y el préstamo del 10 de noviembre. Si después de contestar cambiás el día de pago en Ajustes, no te vuelve a preguntar lo que ya contestaste.
- *Cumple* «el que pagás con la plata de hoy». *Rompe* «el mes que empieza»: mezcla octubre y noviembre en la misma tarjeta.
- *Lo de noviembre cuenta con lo de octubre:* el monto del préstamo de noviembre se calcula contando que pagás la Visa de octubre que trae la misma tarjeta. Así da lo mismo en qué orden anotás, y el 1 de noviembre la app pide lo mismo que dijo la tarjeta.
- *Costo:* el título deja de ser un mes, y es texto nuevo: «¿Ya pagaste lo que vence hasta el {date}?» / «Did you pay what's due by {date}?», con {date} = el día antes del próximo pago (14 de noviembre). Cada fila dice el día y el mes, con un texto nuevo: «toca pagar el {day} de {month}» / «due on {month} {day}» («toca pagar el 20 de octubre» / «due on October 20»). No sirve `due_day` («toca pagar el {day}» / «due on the {day}»): solo recibe `ordDay(dueThisMonth(d))`, el día sin mes, en sus tres usos (:1880, :1927, :1929); meterle el mes sería armar la frase con pedazos (regla 7). Más cuenta y más pruebas. En febrero, con día de pago del 29 al 31 y deudas que vencen del 28 al 30, una deuda puede no salir un mes y salir dos veces el siguiente (E5c: 54 de 35,526 casos). Si abrís la app por primera vez en el período después del día 1, lo del mes anterior que no anotaste no sale (Y27).
- *Foto 3aB-1:* el mismo día. Arriba igual (la Visa de octubre). Abajo: «¿Ya pagaste lo que vence hasta el 14 de noviembre?», Visa ₡45,000 (toca pagar el 20 de octubre) y Préstamo ₡35,000 (toca pagar el 10 de noviembre). La Visa de octubre sale arriba y en la tarjeta: es el mismo pago, con el mismo monto.

**Las dos, con el día 30 (el que tiene hoy todo el que entró por la bienvenida):**
- *Foto 3a-0:* Hoy, 30 oct, día de pago 30, octubre pagado (E2). A y B dan lo mismo: Préstamo ₡35,000 (toca pagar el 5) y Visa ₡45,000 (toca pagar el 15). Solo cambian con una deuda que vence el 30 o el 31.

**Recomiendo B.** *Por qué:* es la que sirve para lo que pediste: preguntar por lo que pagás con la plata que te acaba de llegar. Con A, a quien cobra el 15 la app le pregunta por pagos que todavía no tocan, nunca le pregunta el día de pago por el que sí toca, y la 3b le pesa todos los meses. *Lo que cuesta B:* dos textos nuevos (el título y la fila con el mes), más cuenta y más pruebas. Con el día 30, casi nada cambia.

### Pregunta 3b · Si te pagan y algo quedó atrás sin anotar, ¿qué hace la tarjeta? (Y7)

«Quedó atrás» es un pago de este mes que ya venció antes de tu día de pago y no lo anotaste. Con la 3a en B, lo que vence después de tu día de pago no cuenta: va en la tarjeta. Con la 3a en A, cuenta todo lo de este mes que falta (con el día 15, eso es todos los meses: ver 3a A).

Ejemplo (E3, montos **corridos**): te pagan el 30. Visa de ₡60,000 que vence el 15, Préstamo que vence el 5. El préstamo de octubre ya está anotado; la Visa de octubre (₡45,000), todavía no. Hoy es 30 de octubre.

**C · Sale igual, contando que lo de atrás no se paga.** Préstamo ₡35,000 y Visa ₡45,000. Es lo que la app te va a pedir el 1 si no anotás la Visa de octubre.
- *Costo:* la Visa sale dos veces: arriba la de octubre, en la tarjeta la de noviembre. Si después anotás la de octubre, lo de noviembre cambia a Préstamo ₡62,433 y Visa ₡17,567. Y si antes tocaste «Sí» con la 1 en A, la app ya anotó ₡35,000 y ₡45,000 para noviembre. Cuando anotás la Visa de octubre, la Visa ya solo debía ₡17,000: la app baja eso y guarda **₡28,000 como intereses**. El 1 de noviembre todo sale pagado, pero ₡26,000 que pagaste quedan anotados como intereses que no existieron: no bajan ninguna deuda ni cuentan como horas. Y el préstamo recibe ₡35,000 en vez de ₡62,433 (**emulado**: copia de la v7.64 que imita «Sí» y la 4 A). Con la 1 en B pasa igual si anotás la Visa de noviembre por ₡45,000; con la 1 en C no pasa.
- *Foto 3bC-1:* Hoy, 30 oct. Arriba, «Tu próximo pago · ₡45,000 · Visa» (la de octubre) con «Ya pagué»; abajo, la tarjeta con Préstamo ₡35,000 y Visa ₡45,000.
- *Foto 3bC-2:* la misma pantalla después de anotar la Visa de octubre: la tarjeta dice Préstamo ₡62,433 y Visa ₡17,567.

**D · Sale igual, contando que lo de atrás se paga.** Préstamo ₡62,433 y Visa ₡17,567.
- *Costo:* al revés que C. Si la Visa de octubre no se anota nunca, el 1 de noviembre la app pide Préstamo ₡35,000 y Visa ₡45,000, no lo que dijo la tarjeta. Con «Sí» en la 1 A, la Visa queda a medias por ₡27,433. Y si anotás la Visa de octubre después de «Sí», la Visa queda con ₡1,433 que no debés, y el 1 de noviembre te los pide (**emulado**).
- *Foto 3bD-1:* Hoy, 30 oct. Arriba, la Visa de octubre; abajo, la tarjeta con Préstamo ₡62,433 y Visa ₡17,567.

**E · Espera a que anotes lo que quedó atrás.** El 30 de octubre no sale. Cuando anotás la Visa de octubre (ese día o después), sale con Préstamo ₡62,433 y Visa ₡17,567, lo mismo que la app pide el 1 de noviembre. Si no la anotás, desde el 1 de noviembre sale con lo de noviembre.
- *Costo:* se aparta de lo que aprobaste el 13 oct (Y4, «pregunta el día que te pagan»), pero solo para quien dejó algo atrás: no ve la pregunta el día de pago. Arriba igual ve la Visa de octubre con «Ya pagué». Con la 3a en A, el costo es para todos los que cobran el 15 y tienen una deuda que vence después del 15.
- *Foto 3bE-1:* Hoy, 30 oct: solo «Tu próximo pago · ₡45,000 · Visa» con «Ya pagué», sin la tarjeta.
- *Foto 3bE-2:* después de anotar la Visa: la tarjeta con Préstamo ₡62,433 y Visa ₡17,567.

**Recomiendo E** (si en la 1 elegís C, recomiendo C). *Por qué:* con E la tarjeta nunca dice un monto que después no cuadra, y con la 3a en B solo espera cuando de verdad quedó algo atrás. C y D salen el día de pago, como aprobaste, pero con «Sí» (1 A) o anotando desde la hoja (1 B) dejan números malos en tus datos. Con la 1 en C, «Sí» no anota nada, así que C no hace daño y cumple lo que aprobaste. *Cambio desde la versión anterior:* antes recomendaba C, y E solo con la 1 A. Cambió porque la revisión encontró que el costo de C con «Sí» era otro y peor, y porque con la 3a en B E ya no le quita la pregunta a quien cobra el 15.

### Pregunta 4 · Si anotás el 30 de octubre lo de noviembre, ¿a qué mes cuenta? (Y9; solo si en la 1 elegís A o B)

Con la 1 A o la 1 B, la app te deja anotar el 30 de octubre el pago de noviembre. Hay que decidir para qué mes cuenta. Con la 1 C esta pregunta no va: «Sí» no anota nada.

Ejemplo (E1): Tarjeta BAC de ₡900,000, pago de ₡55,500 que vence el 15, te pagan el 30. El pago de octubre ya está anotado el 15. El 30 de octubre anotás ₡55,500 más: el de noviembre.

**Antes (las dos opciones, corrido):** 30 de octubre, antes de anotar. «Pagos de este mes» dice la tarjeta pagada con ₡55,500, «Terminás» dice ago. 2028 y debés ₡871,500.

**A · Cuenta para noviembre.** El 1 de noviembre la app queda igual que si lo anotaras ese día.
- *Después (**emulado**: una copia de la v7.64 que imita A):* el 30 de octubre, después de anotarlo, «Pagos de este mes» sigue diciendo octubre pagado con ₡55,500 y «Terminás» sigue en ago. 2028. La hoja «Ya pagué» separa los intereses de noviembre (₡26,145), así que debés ₡842,145. El 1 de noviembre la tarjeta sale pagada y «Terminás» dice ago. 2028 (22 meses). Es lo mismo que da la v7.64 anotando ese pago el 1 de noviembre (**corrido**).
- *Costo:* cambia una regla que aprobaste el 14 oct («Aprobar todo») (F1, «La base del mes», v7.61). La regla dice cómo arma la app la cuenta de cada mes: parte de lo que debés hoy y le suma lo que ya pagaste ese mes, para saber cuánto le toca a cada deuda. Hoy «ese mes» lo dice la fecha del pago. Con A, también suma lo que anotaste antes para ese mes. Sin pagos anotados antes da lo mismo que hoy. Es cuenta nueva: unos quince lugares del código, su revisión de la matemática y más pruebas. El historial dice «30 de octubre» y no dice que cuenta para noviembre.
- *Foto 4A-1:* 30 oct, después de anotar: «Pagos de este mes» con la Tarjeta BAC pagada con ₡55,500 y «Terminás ago. 2028». *Cómo se arma:* A no existe. La foto sale de una copia de la v7.64 que la imita (E8a de `ejemplos767.py`): el pago se guarda con fecha del 1 de noviembre y la cuenta del mes suma lo anotado antes. Por eso la foto no muestra el historial (diría «1 de noviembre»). La banda azul dice «Armada sobre una copia de la v7.64 que imita la opción A».
- *Foto 4A-2:* 1 nov: Hoy dice «Todo lo de este mes está pagado». Se arma con la v7.64 anotando el 1, que es lo que A tiene que dar.

**B · Cuenta para el mes de su fecha, octubre (lo que hace la v7.64).**
- *Después (**corrido**, E1):* el 30 de octubre, después de anotarlo, «Pagos de este mes» dice la tarjeta pagada con ₡111,000. La hoja «Ya pagué» no separa intereses (₡0), así que todo baja la deuda: de ₡871,500 a ₡816,000. «Terminás» salta de ago. 2028 a jun. 2028 ese mismo día, porque lo pagado de más cuenta como plata extra. El 1 de noviembre Hoy te vuelve a pedir ₡55,500 por la tarjeta.
- *Costo:* la tarjeta preguntó por noviembre y la app lo guarda como octubre. Lo que dijiste que pagaste te lo pide otra vez el 1. Sin cuenta nueva; la regla del 14 oct no cambia.
- *Foto 4B-1:* 30 oct: «Pagos de este mes» con «pagada con ₡111,000» y «Terminás jun. 2028».
- *Foto 4B-2:* 1 nov: «Tu próximo pago · ₡55,500 · Tarjeta BAC» con «Ya pagué».

**Recomiendo A.** *Por qué:* con B, la respuesta a «¿Ya pagaste lo de noviembre?» se guarda en octubre, mueve «Terminás» dos meses y el 1 te pide otra vez lo mismo. La app se contradice con lo que le dijiste. A cuesta más cuenta y cambia una regla tuya, pero solo para los pagos anotados antes del 1; lo demás da lo mismo que hoy. Si no querés tocar esa regla, la salida es la 1 C, no esta B.

---

## 4. La tarjeta de 24 h

> **v7.67 · «¿Ya pagaste?» · Se hace con la recomendada si no decís nada**
> 1. Contestás una vez por mes (con la 3a en B, una vez por día de pago). Si cambiás el día de pago, no te pregunta dos veces lo mismo. Si recargás sin contestar, vuelve a salir. (Y5)
> 2. Si no quedó nada atrás, los montos de la tarjeta son los que «Pagos de este mes» va a pedir el día 1, si pagás lo de este mes que trae la tarjeta. (Y8)
> 3. Si la pregunta 1 queda en A o B: el pago lleva la fecha de hoy. Con A, un «Deshacer» quita todo. (Y11, Y12)
> 4. Sale sola: las tarjetas de instalar y de copia esperan. (Y14)
> 5. No sale hasta tu próximo día de pago después de la bienvenida. Tampoco con datos de ejemplo. (Y15)
> 6. Sale aunque no hayas armado el plan, con la deuda de la bienvenida. (Y16)
> 7. Con el monto y el día mal, sale primero el error del monto. (Y20)
> 8. Ajustes sigue guardando el día como ahora (vacío o «0» guarda 1). (Y23)
> 9. Una deuda que vence el 31, en una fila de noviembre dice 30. (Y24)
> 10. Si ya usás la app, tu día de pago no cambia: si nunca lo cambiaste, es el 30. Revisalo en Ajustes; a la beta se le avisa. Si cobrás el 30, a vos no te cambia nada. (Y25)
> 11. Un pago anotado desde la pregunta el 30 no gana «Madrugador»: los logros van por la fecha del pago, como ya funcionan. (Y26)
> 12. Lo que venció el mes pasado y no anotaste no sale en la tarjeta: la app no lleva atrasos, como ya pasa el día 1. (Y27)
>
> Sin pregunta, porque no se ven: Y6 y Y22 (ya avisadas el 19 oct) y Y21.
> No van por 24 h: qué hace la tarjeta si algo quedó atrás (pregunta 3b; Y7) y a qué mes cuenta un pago anotado antes del 1 (pregunta 4; Y9).

---

## 5. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo y zona `America/Costa_Rica`, a las 00:05, 10:00 y 23:55. Las escribe quien no construye, desde este texto y el spec, no desde el JS. Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`) y se lee valor por valor. Los números de abajo marcados **corrido** o **emulado** salieron de `ejemplos767.py`: el modelo de la revisión los tiene que sacar por su cuenta.

**Archivo nuevo propuesto:** `pruebas/yapagastecheck.py`, con `assert`. Su modelo del período, del mes que empieza y de la ventana se escribe desde N1 (no importa `paydays`).

### K1 · Por cuáles pagos pregunta (N1)
- Barrido del modelo: días de pago 1 a 31, todos los días de 2026 a 2028: un solo día 1 por período (lo que dio 0 fallas aquí es el modelo, no la app).
- La app contra el modelo en 120 momentos (los 10 de la tabla de N1 y 30 al azar, semilla fija, a las tres horas), más el caso fijo de abajo.
- **Caso fijo para la fecha en UTC:** día de pago 30, 29 oct 2026 a las 23:55 de Costa Rica (en UTC ya es el 30, 05:55). El período es 30 set – 30 oct y el mes que empieza es octubre. No está en la tabla de N1 ni sale seguro al azar: va escrito.
- **Mutaciones que tienen que fallar:** el mes de hoy (falla el 30 oct con día 30: daría octubre); siempre el mes siguiente al de hoy (falla el 1 nov con día 1: daría diciembre); el mes de `paydays().next` (falla con día 1: el 1 nov da diciembre; con día 30 da lo mismo); la fecha en UTC (falla con el caso fijo de arriba: daría noviembre, un período antes de tiempo).
- **Con la 3a en B**, K1 gana el barrido de E5c contra la app (cada deuda con su vencimiento en la ventana) y el caso de febrero: día de pago 30 y deuda del 28, ninguna fila de esa deuda el 30 de enero y dos el 28 de febrero (28 feb y 28 mar). Y el modelo de E5d: abriendo la app todos los días, con un cambio de día de pago, 0 huecos y 0 ventanas encimadas en 84,630 corridas.

### K2 · Cuándo sale (N2), tabla de verdad
- Casos: los 17 de la tabla de N2, cada uno con «sale» o «no sale» escrito antes de correr. Además: contestó el 24 de setiembre con día 24 y abre el 3 de octubre (no sale; mes que empieza = octubre = marca); contestó el 30 de octubre con día 30 y el 2 de noviembre pone día 15 en Ajustes (no sale); y con día 5 (no sale). **Con la 3a en A:** contestó el 30 de octubre con día 30 y el 31 de octubre pone día 1 (no sale ese día ni el 1 de noviembre).
- **Mutaciones:** marca = `localISO(paydays().last)` (falla al cambiar a día 15); marca = mes del calendario de hoy (falla con día 24: el 3 de octubre sale otra vez); **con la 3a en A, «no es la marca» en vez de «posterior»** (falla con el caso del 31 de octubre: sale con octubre); marca guardada al mostrar (falla al recargar sin contestar: no saldría); con la 3b en E, la que no espera (falla con E3: saldría el 30 sin la Visa anotada); **con la 3a en B y la 3b en E, la que espera también por lo del mes de hoy que vence en la ventana** (falla con E9: el 15 de octubre no saldría por la Visa del 20); con la 3b en C o D, la que espera (falla con E3: el 30 de octubre no saldría); sin mirar deudas con saldo (sale con todo en ₡0); «Borrar todo» sin borrar la marca (la prueba lee `localStorage[KEY+'.yaPagaste']` **justo después** de «Borrar todo», antes de la bienvenida nueva, y tiene que dar `null`; mirarlo después de la bienvenida no sirve, porque `onbFinish` escribe la marca otra vez y tapa el error); `onbFinish` sin guardar la marca (sale al entrar).
- Con la 3a en B, la marca es una fecha (Y5) y estas mutaciones se escriben para ella.

### K3 · Las filas antes del día 1 (N3)
- **Invariante:** las filas del mes siguiente en la tarjeta el día de pago = las filas sin pagar de `monthPayments()` el día 1 de ese mes, si en el medio se anotan, con lo que piden, las filas del mes de hoy que trae la tarjeta, y nada más. Se lee de la pantalla (la tarjeta y la hoja «Pagos de este mes» el día 1).
- **Casos fijos:** E2 (**corrido**: Visa ₡45,000 y Préstamo ₡35,000 los dos días); E3 con la Visa de octubre anotada antes del día de pago (**corrido** con la Visa anotada el 31: el 1 nov, Visa ₡17,567 y Préstamo ₡62,433); **con la 3a en B, E9** (día 15: la tarjeta del 15 de octubre trae la Visa del 20 de octubre, ₡45,000, y el Préstamo del 10 de noviembre, ₡62,433; anotados en cualquier orden, el 1 de noviembre el Préstamo sale pagado y la Visa pide ₡17,567, **emulado**); **con la 3a en B, la primera apertura del período después del día 1** (día 15, primera vez el 3 de noviembre: la ventana va del 15 de octubre al 15 de noviembre; la Visa del 20 de octubre no sale, el Préstamo del 10 de noviembre sí; y día 30 con una deuda del 30, primera vez el 3 de noviembre: la del 30 de octubre no sale, Y27); una compra a cuotas; un préstamo con póliza; una deuda que quedó en ₡0 en octubre (sin fila); «Me cayó plata extra» en octubre; una deuda quitada con pagos de octubre; el pago de antes del plan en octubre (`pre`, `to`); dólares; céntimos (₡35,000.40); avalancha; la deuda de la bienvenida sin plan; día de pago 1 (filas reales); un pago a medias de noviembre después del 1; **sin ningún pago en el mes** (E9d: P1 sin el atajo de `monthEnd`).
- **Mutaciones:** las filas de `monthPayments()` de hoy (falla siempre: da octubre, pagadas); **con la 3a en B, el mes siguiente con P2** (falla con E9: el 1 de noviembre el Préstamo queda a medias, faltan ₡27,433, **emulado**); **P1 con el atajo de `monthEnd`** (falla con E9d: el 15 de octubre da ₡45,000 y ₡35,000; el 1 de noviembre, con la Visa de octubre anotada el 20, la app pide ₡17,567 y ₡62,433, **corrido**); `d.min` por deuda (falla con E2: la Visa recibe lo de más, ₡45,000 y no ₡10,000); el interés anotado en octubre (`recInt` de octubre) como `int1` de noviembre (falla con E3 y la Visa de octubre anotada el 30: da Visa ₡19,000 y Préstamo ₡61,000 en vez de ₡17,567 y ₡62,433, **corrido**, E10a); la plata extra de octubre en el orden de noviembre (falla con E10b: Tienda A ₡100,000 y Tienda B ₡120,000, las dos al 24 % con mínimo ₡10,000, ₡60,000 al mes, bola de nieve, ₡70,000 de plata extra a B el 3 de octubre, las filas de octubre anotadas el 8 y el 12; el 30 de octubre, lo de noviembre da A ₡18,180 y B ₡41,820, y con la mutación A ₡50,000 y B ₡10,000, **corrido**; el caso lo encontró la revisión); las deudas quitadas de octubre restadas del pago de noviembre (falla con el caso de la deuda quitada); `dueThisMonth` en vez del día del mes de la fila (con la 3a en A falla con una deuda del 31 el 30 de octubre; con la 3a en B esa fila es la del 31 de octubre y da lo mismo, así que el caso es día de pago 30 y deuda del 29 el 28 de febrero de 2027: la fila es la del 29 de marzo y `dueThisMonth` diría 28; caso de la revisión, `k3_dia_b.py`); **con la 3a en B, sacar las filas de un mes anterior** (falla con el caso del 3 de noviembre: saldría la Visa del 20 de octubre).
- **Mutación de Y7 (según la 3b):** con C, P1 completo en vez de P1 sin lo de atrás (falla con E3 el 30 de octubre: daría Visa ₡17,567 y Préstamo ₡62,433; el 1 de noviembre, sin anotar la Visa, la app pide ₡45,000 y ₡35,000, **corrido**). Con D, al revés. Con E, la invariante solo se mira desde que lo de atrás está anotado, y la mutación es la de K2 (no esperar).
- **Caso más:** E7, día de pago 15 (con la 3a en A: las filas de noviembre el 15 de octubre = las del 1 de noviembre sin anotar la Visa de octubre, ₡35,000 y ₡45,000, **corrido**; en B, la fila de octubre sale de «Pagos de este mes» de hoy).

### K4 · A qué mes cuenta (N4; solo con la pregunta 1 en A o B y la 4 en A)
- **Invariante fuerte:** dos corridas desde el mismo estado del 30 de octubre. Una anota lo de noviembre desde la pregunta el 30; la otra lo anota con «Ya pagué» el 1 de noviembre. El 1 de noviembre comparan: saldos, filas y su ✓, «Terminás» y N, `hoursFloor()`, logros (`S.earned`) **sin los tres sorpresa que leen la fecha** (`s_early` :2919, `s_double` :2920, `s_dec` :2921), lo que dice Hoy y cómo arranca la hoja «Ya pagué» de un segundo pago de noviembre. Solo pueden diferir `date` y `mes` de los pagos.
- **Por qué fuera esos tres:** leen la fecha, y la fecha es justo lo que difiere a propósito. «Madrugador» (`s_early`, pago normal antes del día 5) lo gana quien anota el 1 de noviembre y no quien anota el 30 de octubre; «Diciembre con plan» (`s_dec`) al revés con lo de enero anotado el 31 de diciembre; «Dos de un solo» (`s_double`) depende de qué más se anotó ese día. Que un pago adelantado gane «Madrugador» se ve en pantalla: es decisión de Wilmer (Y26, en la tarjeta de 24 h con la recomendada: por la fecha del pago). Esos tres se prueban aparte, por la fecha del pago, igual que en la v7.64.
- **Además el 30 de octubre:** «Pagos de este mes» sigue diciendo lo de octubre con los mismos montos (E1 en la v7.64: la tarjeta pasa a «pagada con ₡111,000», **corrido**); «Terminás» no se mueve (E1 en la v7.64: ago. 2028 → jun. 2028, **corrido**); «Intereses incluidos» arranca con el interés de noviembre (E1: ₡26,145, **emulado**; en la v7.64 arranca en ₡0, **corrido**).
- **Contra la v7.64 la invariante fuerte no sirve para verla fallar:** la tarjeta no existe, así que falla porque falta la tarjeta, no por el error que busca. Lo que sí falla de verdad con la v7.64 son los subcasos del 30 de octubre de arriba, anotando como en E1 (la hoja «Ya pagué» con `shPay` y `payConfirm`, sin la tarjeta): «pagada con ₡111,000», «Terminás» a jun. 2028 e intereses en ₡0 (**corrido**). La invariante fuerte se ve fallar por la razón buena con la v7.67 construida y la mutación «sin el campo `mes`» (abajo).
- **Casos:** E1; E2; **E3 con «Sí» el 30 de octubre y la Visa de octubre sin pagar** (con la 3b en C o D; con E no hay tarjeta ese día); E9 (3a B, día 15: el Préstamo de noviembre anotado el 15 con la Visa de octubre todavía sin pagar); un pago adelantado mayor que la parte de noviembre (F5 A en noviembre: el 1 de noviembre la fecha puede adelantarse, el 30 de octubre no); **uno a medias** (E8b); préstamo con póliza y un adelanto a medias (`insLeft` de noviembre); compra a cuotas (y su «Termina en» y el `.ics`, que usan `monthDone` y `cuoEnd`, :1676); tasa supuesta y «No la sé» (U2); dólares; «Deshacer» del pago adelantado (vuelve todo a como estaba, `dataSig()` igual).
- **Mutaciones, cada una con el caso donde se ve:**
  - sin el campo `mes` (es M3): falla E1;
  - `payInt` con el mes de la fecha: intereses ₡0, falla E1;
  - la base de `payInt` por fecha: falla con E8b, el adelanto a medias (₡30,000 con ₡10,000 de intereses): el 3 de noviembre la hoja arranca en ₡15,545 y no en ₡16,145 (**emulado**). Con el adelanto entero no hay caso: no queda «Ya pagué» de noviembre;
  - `insLeft` por fecha: falla con un préstamo con póliza y un adelanto a medias (pide la póliza de noviembre otra vez);
  - F1 sin «o después»: con E1 y con E9 no se ve nada (**emulado**). Falla con E3 y «Sí» (la 3b en C): el 30 de octubre el Préstamo de octubre, ya pagado, pasa a «faltan ₡27,433» y «Terminás» a sept. 2027 (**emulado**, E8c). Con la 3b en E no tiene caso en pantalla;
  - `monthEnd` sin sumar los adelantados: falla con E1 (el 30 de octubre «Terminás» pasa de ago. 2028 a jul. 2028) y con E9 (el 15 de octubre, de oct. 2027 a sept. 2027) (**emulado**, E8a y E9e);
  - F1′ b solo en las filas pagadas (la regla de la v3): falla con E3 y «Sí» (la 3b en C): «Terminás» pasa de oct. 2027 a sept. 2027 el 30 (**emulado**, E8c). Con E1 y E9 no se ve. Con la 3b en E no tiene caso en pantalla, salvo en febrero (N4, «El orden»);
  - «Sí» con las filas del mes siguiente primero: falla con la 3b en D, E3 y la Visa de octubre anotada después (la Visa queda en ₡1,433, **emulado**, E8e); con la 3b en E, solo con el caso de febrero;
  - la racha «al día» (`onTimeStreak`, :2926) por fecha: con M1 la racha es 2 el 1 de noviembre (**emulado**, E8a); por fecha sería 1 (**inferido** de :2926) y `ontime2` no se ganaría;
  - `okFile` que rechaza el campo `mes`: falla al restaurar una copia con un pago adelantado.

### K5 · «Sí» (N5; según la pregunta 1)
- **Con A:** el `S` que deja «Sí» = el que dejan los «Ya pagué» uno por uno para el mes de cada fila con la hoja sin tocar (sin comparar `id`), primero las del mes de hoy. Con la 3a en B y P1, los montos dan lo mismo en todos los órdenes de las filas (E9, **emulado**). Un «Deshacer» deja `dataSig()` igual que antes de «Sí». Mutaciones: monto = la parte entera en vez de lo que falta (falla con un pago a medias); fecha = el día que vence (falla Y11); «Deshacer» que quita solo el último (falla con dos filas).
- **Con B:** la hoja muestra las filas de K3; cada «Ya pagué» guarda `mes` = el mes de la fila si es después del de hoy. Mutación: la hoja de hoy sin mes (falla el 30 de octubre: muestra octubre pagado).
- **Con C:** después de «Sí», `S` no cambia (comparado entero) y la marca sí. Mutación: «Sí» que anota algo.
- **Las tres:** «Todavía no» guarda la marca y no cambia `S`.

### K6 · `mathcheck.py` (solo con la pregunta 1 en A o B y la 4 en A)
- En la familia de la fecha quieta (`fq_casos`, `mathcheck.py:159`), pagos adelantados: pagos normales con `mes` = el mes siguiente, con fecha de los últimos días del mes, enteros y a medias, con la fila del mes de hoy pagada y sin pagar. Su modelo se escribe solo desde F1′, F1′ b y F2 a F6 (spec l. 1292–1298), como `fq_armar` (:174). Compara «Terminás» y N el día del pago y el día 1 siguiente.
- Se ve fallar con la v7.64: los casos con un pago adelantado dan «Terminás» antes (E1: dos meses).

### K7 · El día de pago en la bienvenida (N6)
- La tabla de E6 con lo que espera la opción que elija Wilmer, leída en `S.payday` después de `onbFinish` y en la pantalla (el error).
- Después de la bienvenida con el día 15, Hoy dice «hasta el 15» y Tu plata también (falla con la v7.64: dice 30).
- Recargar en la pantalla del ingreso con el día escrito: vuelve escrito. Un borrador `.onb` con `payday` 0, 45, «x» o 15.5: no rompe, vuelve a la pantalla del ingreso y el campo sale vacío o redondeado según Y21.
- «Atrás» y «Siguiente»: el día sigue.
- La fila de dos campos a 320, 360 y 390, de día y de noche, en español y en inglés, con las dos letras: los dos campos con el mismo borde de abajo (diferencia ≤ 1 px), nada fuera de pantalla, el error en un renglón a 320 (`margenestest.py`, `botonestest.py` y `v710.py` ganan la pantalla).
- Paridad: el error en los dos idiomas (`invariantes.py`).
- **Mutaciones:** `onbFinish` con `payday: 30` (falla); el borrador que no guarda el día (falla al recargar); aceptar 32 (falla con A o C); leer el día con `num()` sin mirar que sea un entero (falla con A o C: «1e1» guarda 11 y «15,5» guarda 16 sin error); guardar 15.5 sin redondear (falla: Hoy y el calendario dirían cosas distintas, como R8-05; **solo puede fallar con 2B o con un borrador `.onb` que traiga 15.5**: con 2A y 2C «15,5» da error y no se guarda nada); revisar que `num()` dé un entero del 1 al 31 en vez de mirar el texto escrito (falla con A o C: «-5» pasa como 5 y «1e1» como 11, sin error); el error del día antes que el del monto (falla Y20).

### K8 · R6 a con el pago adelantado (N7)
- E4 (**corrido**): ₡31,000 el 30 de octubre, el 1 de noviembre y ₡0 el 30 de noviembre en «Tus pagos de este mes», con la última deuda pagada el 30 de octubre desde la pregunta (con M1). **Ojo:** ₡31,000 no es lo que anotaría «Sí». La fila de noviembre sería ₡10,000 (**inferido**), y con eso la deuda sigue con saldo y R6 a no se usa. El caso es el de la pregunta 1 en B con el monto cambiado a ₡31,000 en la hoja; con A no se puede armar.
- **Mutación:** R6 a con la fecha del pago adelantado cambiada por el día 1 de su `mes` (falla: `monthParts` filtra `p.date<=now`, :1756, así que el 30 de octubre «Tus pagos de este mes» diría ₡0 y no ₡31,000).

### K9 · Lo que se rompe a propósito
- Las pruebas que recorren la bienvenida llenando `onbIn` (21 archivos en `proto/v764`: `cambiartest`, `cazatest`, `hoytest`, `iniciotest`, `journey`, `nametest`, `ntest`, `onbtest`, `primerusotest`, `rtest`, `ttxttest`, `v727test`, `v760fix`, `v760test`, `v761test`, `lista6l/_comun`, `lista6l/l23`, `v751/en-01-t4`, `v751/r7-04`, `v751/v750-1`, `v751/v750-4`): con la pregunta 2 en A, llenan el día. La v7.66 las toca antes por las horas (U6).
- Las que miran las tarjetas de Hoy (`v762test`, `v762/tournudge.py`, `v762/abc762.py`): con Y14 se agrega el caso de «¿Ya pagaste?».

---

## 6. Conflictos con el código o el spec de hoy

1. **El número v7.67 ya está usado.** El «Orden de construcción» tiene «~~v7.67 · Ingreso sin día fijo~~ · Sale de la beta» (spec l. 2171) y «~~v7.68 · ¿Ya pagaste?~~ · Pasa a la v7.66» (l. 2172). La fila de la v7.66 (l. 2170) todavía dice que «¿Ya pagaste?» va ahí. Hay que: sacar «¿Ya pagaste?» de la fila v7.66, escribir una fila nueva «v7.67 · ¿Ya pagaste?» (con el día de pago de la bienvenida), aclarar que la v7.67 tachada era U5 y respetar el «Orden del 20 oct» (A080: después de la v7.70 PRO). Lo mismo en el borrador de la v7.66, l. 7, N5 (l. 103–124), C17–C24 (l. 176–183), K3–K4 (l. 264–273) y la pregunta 4 (l. 216–219).
2. **`payday:30` para todos.** El spec dice «No se arregla aquí» (l. 1889) y lo deja «para después de la primera tanda» (l. 2193). 3bA lo cambia: hay que tachar las dos frases y apuntar a la v7.67. El código: `onbFinish` (:1787).
3. **F1 cuenta por la fecha.** «F1 · La base del mes» dice «con fecha en el mes del calendario de hoy» (l. 1292), y «Pagos del mes» dice «lo que ya se pagó este mes» (l. 151). Con M1 las dos cambian a «que cuenta para el mes» (F1′). Con M3 no cambian. Es una regla aprobada (14 oct, 20:19Z, «Aprobar todo», spec l. 1275): cambiarla es de Wilmer. Es la pregunta 4 (solo con la 1 en A o B), con un antes y un después en palabras simples. No va por 24 h.
4. **El mes que empieza con días de pago que no son a fin de mes.** El ejemplo de 3aB es el día 30. Con el día 15, sus dos mitades se separan: A cumple «el mes que empieza» y B «el que pagás con la plata de hoy». Es la pregunta 3a.
5. **R6 a y «Pagos de este mes» cuentan cosas distintas.** R6 a cuenta por período y por fecha (l. 983–984); «Pagos de este mes» por mes del calendario (:1737). Ya era así; con M1 un pago adelantado cuenta en «Tus pagos de este mes» el 30 de octubre y en «Pagos de este mes» de noviembre. Los dos son ciertos para su pantalla.
6. **Dos maneras de pagar antes.** Con M1, solo la pregunta adelanta. El historial no dice a qué mes cuenta cada pago. Con la pregunta 1 en B, la hoja «Pagos de noviembre» es la única puerta para anotar lo de noviembre antes del 1; «Anotar un pago extra» sigue siendo plata extra.
7. **«Todo lo de este mes está pagado» y la pregunta, juntos.** El 30 de octubre la tarjeta grande de Hoy dice «Tu próximo pago · Todo lo de este mes está pagado» (`focus_done_t`, :948 y :1817) y debajo pregunta por noviembre (así salió en la foto 3a B de la tanda). «Este mes» es octubre y es cierto, pero «Tu próximo pago» no dice el de noviembre. No se cambia aquí; se mira en las fotos de la pregunta 1.
8. **La bienvenida y Ajustes leen distinto el día.** Con la pregunta 2 en A o C, «0» da error en la bienvenida y guarda 1 en Ajustes (:3152, nota 5g). Y23 lo deja así en esta versión.
9. **La app no lleva atrasos (Y27).** Si un pago de octubre no se anota nunca, el 1 de noviembre la app pide solo la parte de noviembre (E3, **corrido**). Con la 3a en B, además, lo que vence el 30 o el 31 de un mes y no se anotó no sale en la tarjeta si la primera apertura del período es después del día 1 (N1). No se cambia aquí.
10. **`dueThisMonth` y `dueBeforePayday` miran el mes de hoy.** `dueThisMonth` (:2883) da el día de la deuda en el mes de hoy; las filas de otro mes necesitan el de su mes (Y24). `dueBeforePayday` (:1852) ya mira el mes siguiente y esconde «Nada más que hacer hasta tu día de pago» el 30 de octubre; no cambia.
11. **`okDate` y el campo de fecha no dejan fechas futuras** (:2485, :2458). Es la razón por la que M2 cuesta más que M1.
12. **Los lugares que cambian con M1.** Pasan a `mesDe`: :1695 `monthRegular`, :1720 `d1State` (los pagos de antes del plan), :1728 `goneOf`, :2468 `insLeft` (por `monthRegular`), :2471 el `here` de `payInt`, :2575 `monthEnd` (el `startsWith` del atajo), :2718 y :2869 Armá tu plan, :2926–2927 `onTimeStreak`. Suman los adelantados («o después», F1′ y F1′ b), que no es un cambio de `startsWith`: :1739 `monthPayments` (`start`), :2571 `monthBase`, :1724 `d1State` (`st`), :2470 la base de `payInt` (pagos con fecha desde el 1 del mes, o `mesDe(p) >= M`) y :2575–2577 `monthEnd` (en toda deuda). :2572 `xcOf` (solo extra) no cambia. `paysSorted` (:2078), `payRow` (:2079) y el CSV (:2153) siguen por fecha. **Emulado** solo en parte (E8: `monthPayments`, `monthBase`, `d1State` y `monthEnd`); los demás, **inferido**.
13. **Validación del campo nuevo.** `okShared` (:3200–3213) revisa cada clave de un pago (`dt(p.date)`, `p.pre`, `p.to`…), y `okFile` (:3214) también. Un `mes` raro tiene que rechazarse como un `date` raro, con los textos de error que ya existen (v7.45).
14. **«Borrar todo»** (:3404) borra `KEY`, `.wizPausa` y `.wiz`. Tiene que borrar `.yaPagaste`. El borrador de la bienvenida (`.onb`) lo maneja `onbDraft` (:1794) y no cambia.
15. **El paso de la bienvenida.** Hoy es «Paso 3 de 3» (`total:3`, :1780); la v7.66 lo pasa a 3 de 4 (U6). El campo va en el paso del ingreso, sea cual sea su número (conflicto 5 de la v7.66).
16. **La fila del libro.** BETA-YAPAGASTE dice «una sola pregunta con los pagos de ese mes» y «a quien le pagan por día o sin fecha fija (el barbero) le falta otra pieza» (`DECISIONES.md:49` de `claude/investigacion-finerd`). Con 3aB, «ese mes» es el que empieza. Con la pregunta 2 en A, el barbero tiene que escribir un día: lo que pierde es que la app no sabe que gana por día (U5 salió, T059). Con la 3a en B, «los pagos de ese mes» pasa a ser «lo que vence hasta tu próximo día de pago».
17. **Los logros sorpresa leen la fecha** (`s_early` :2919, `s_double` :2920, `s_dec` :2921). Un pago adelantado con fecha 30 no gana «Madrugador». Y26 los deja ir por la fecha del pago, como ya funcionan; K4 los deja fuera de su comparación.
18. **`monthEnd` devuelve `null` sin pagos del mes** (:2575). Para P1 hace falta su cuenta aunque no haya pagos (N3). Hoy el «Terminás» de siempre usa ese `null` para volver al plan de siempre; eso no cambia: lo nuevo es solo para las filas del mes siguiente.

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que la v7.66 no cambia `paydays`, `monthPayments`, `monthSplit`, `monthEnd`, `payInt` ni `payConfirm` en lo que importa aquí. La v7.65 ya la comparé (versión 2). La v7.66 no existe todavía.
  - Que la copia que imita M1 (E8, E9) se porta como M1 en lo que mido: saldos, filas, «Terminás», intereses de la hoja y racha. Guarda el adelanto con fecha del 1 del mes y suma los adelantados donde se arma la base y el fin de mes. Lo que lee la fecha de verdad (R6 a, el historial, los logros de fecha) no lo puede mostrar.
  - Que en la 3a hay solo dos lecturas razonables de 3aB.
  - Que el día de pago casi nadie ha pagado todavía lo del mes siguiente. No lo vi en personas.
- **Qué pesé más:** que la matemática no deje números malos en los datos de la persona. Por eso cambié la 3b a E: C y D cuestan poco en pantalla, pero con «Sí» guardan intereses que no existieron o saldos que no se deben. Después, que la tarjeta salga el día que te pagan (Y4, aprobada): con la regla nueva de 3aB, E la cumple salvo para quien dejó algo atrás.
- **Dónde tengo dudas:**
  - Cambiar la letra recomendada de la 3b es mío, no de la revisión: la revisión pidió reescribir el costo de C, no cambiar la letra. Puede que pese de más el caso de «Sí» con algo atrás, que no sé qué tan seguido pasa.
  - P1 sin lo que quedó atrás (3b C con la 3a en B) es cuenta nueva. La corrí en un solo caso (E9d), con código mío que repite la cuenta de `monthEnd`.
  - «El orden» (N4) lo deduje del caso de los ₡1,433; con la hoja de la 1 B no lo corrí.
  - Con la 3a en A no apliqué la regla de P1 de la 3a B. Con A y el día 15, la 3b pesa todos los meses; lo digo en la pregunta, pero no propongo arreglarlo, porque recomiendo B.
  - Y25: no sé qué día cobra Wilmer.
- **Lo que comprobé, y lo que eso vale:**
  - `ejemplos767.py` corrió con la v7.64 (`f4a47a6`, md5 `c9c1d0b9e140d89d579ce63b2492b914`), sin errores de consola. E1 a E7, E5, E5b, E5c y E6 dan lo mismo que en la versión 3. Muestra qué hace la app; **no puede fallar contra el código**.
  - Corrí las tres pruebas de la revisión (`sondas_v767.py`, `modelo_b.py`, `k3_dia_b.py`) contra la misma v7.64: dieron exactamente sus salidas guardadas.
  - Mi modelo de la persona que cambia el día (E5d) lo escribí aparte del de la revisión y dio lo mismo: 13,308; 0; 962; 34,711 de 84,630.
  - Mi copia que imita M1 (E8) dio lo mismo que las sondas de la revisión en los casos que comparten (C1, C2, C3, C3b, C3c, C3d, C4).
  - Lo nuevo que no estaba en la revisión: los ₡1,433 de D (E8e, E9c), el atajo de `monthEnd` (E9d) y que «`monthEnd` sin sumar» se ve también con E9 (E9e). Eso lo vi solo yo.
- **Lo que no pude comprobar:** el iPhone; el código de la v7.66; las fotos de esta tanda (no existen); cómo se ve la tarjeta junto a las de instalar y de copia; cómo se ve la fila con «toca pagar el 20 de octubre» a 320 px; M1 de verdad (solo una copia que lo imita); los lugares de M1 que no emulé (conflicto 12).
- **Sesgos posibles:** escribí desde lo que el código ya hace, y eso empuja a reglas que reutilizan funciones. Recomiendo B en la 1 en parte porque me gusta que la persona vea cada monto; A es más simple de usar. En la 3a recomiendo la opción que cuesta más. En la 3b cambié a E después de ver los costos de C y D corridos: puede que me pese de más lo último que vi.
- **Regla 11 (skills):** no cargué ninguno en la versión 4. Es un borrador en Markdown para el repo, no una página, gráfico ni documento publicado; los textos nuevos para la pantalla son los mismos de la versión 3 (para esos se usó `design:ux-copy`, a medias, en la versión 3).
- **Regla 12:** esta versión 4 **no** está revisada. Lo marcado **[cambia una regla]** vuelve a la revisión de la matemática en una ronda corta. Las comprobaciones de §5 no están escritas ni vistas fallar. Antes de mostrarlo a Wilmer: esa ronda y el agente `revisor-entrega`.

---

## Cambios de la versión 3 (20 oct)

Arreglos de la segunda revisión independiente (sobre `3b2365c`):
1. **Pregunta 4 nueva** (bloqueaba): «Si anotás el 30 de octubre lo de noviembre, ¿a qué mes cuenta?», solo con la 1 en A o B. A = M1; B = como en la v7.64 (M3), con un antes y un después de E1 y sus fotos. Dice que A cambia la regla aprobada el 14 oct, explicada sin «base del mes». Recomiendo A. Se quitaron las frases de «vuelve a Wilmer después de la revisión» (N4, Y9, tarjeta, conflicto 3, costos de 1 A y 1 B, «Cómo llegué aquí»).
2. **Y7 pasa a la pregunta 3, segunda parte** (C = P2, D = P1, E = esperar), con fotos y el costo completo. Ya no dice «la única forma». Sale de la tarjeta de 24 h; Y8 queda solo para el mes pagado. Recomendaba C, y E con 1A. N2, N3, K2 y K3 al día. (En la versión 4 el costo de C con «Sí» se corrigió y la recomendada pasó a E.)
3. **Y2:** la frase de «la plata del 30 de octubre» es texto de la opción: [la vio, no la dijo]. Lo aprobado es «3aB = el mes que empieza». La pregunta 3 dice «La opción B que elegiste decía dos cosas». N1 y N7 igual.
4. **Pregunta 3 B, una sola regla** en N1, la pregunta 3 y Y5: «vence desde el último día de pago o desde la marca, lo que sea más tarde, hasta el día antes del próximo». El costo de 3 B trae el texto nuevo de la fila con día y mes, en ES y EN; `due_day` solo recibe `ordDay(dueThisMonth(d))`.
5. **Y26:** «es nuevo; lo dejo por la fecha para no tocar los logros».
6. **Y25:** la beta no empieza (spec l. 2193): hoy el costo no le cae a la beta. (En la versión 4 se quitó lo que daba por hecho el día de pago de Wilmer.)
7. **K4:** con la v7.64 la invariante falla porque falta la tarjeta; solo los subcasos del 30 de octubre fallan de verdad. La invariante se ve fallar con la v7.67 y la mutación sin `mes`.
8. **Pregunta 2 A y K7:** la regla mira el texto escrito, no `num()`; mutación nueva («-5» pasaría como 5).

`ejemplos767.py`, versión 3: E1 gana el pago de noviembre anotado el 1 (₡26,145 de intereses, ₡842,145, ago. 2028 con 22 meses) y E3 la Visa de octubre anotada el 30 (la tarjeta de E: Visa ₡17,567 y Préstamo ₡62,433). Lo demás no cambia y dio lo mismo.

## Cambios de la versión 2 (20 oct)

Arreglos de la revisión independiente de la versión 1 (`047c9b8`):
1. **Y3 pasa a ser la pregunta 3** (bloqueaba). La 3aB tiene dos mitades y A rompía la segunda con el día 15. N1 ya no se contradice: muestra las dos reglas, con fotos del día 15 y qué mitad cumple cada una. Se cita la pregunta abierta del 13 oct (libro, BETA-YAPAGASTE). Recomiendo B.
2. **Y7 ya no espera** (bloqueaba). La tarjeta sale el día de pago aunque falte algo del mes (Y4, aprobada), con P2. Va por 24 h, con su costo y su foto (3-1) dentro de la pregunta 3: no es una pregunta aparte. Se quitó la condición 4 de N2; K2 y K3 cambian (P1 en vez de P2 ahora es mutación).
3. **M1 y F1** (bloqueaba). El punto 5 de la tarjeta de 24 h ya no dice «cuenta para el mes que empieza». El costo de 1A y 1B dice «cambia la regla de la base del mes que aprobaste el 14 oct». Y9 vuelve a Wilmer después de la revisión de la matemática (Y9, N4, conflicto 3, tarjeta).
4. **`payInt`:** la base también agrupa por fecha (:2470); se agregó a la lista de N4 y al conflicto 12, con su mutación en K4. Ya no dice «Lo que cambia es `here`».
5. **K4:** fuera de la comparación los tres logros sorpresa que leen la fecha (`s_early`, `s_double`, `s_dec`). Y26 nuevo (24 h): un pago adelantado no gana «Madrugador»; cambiarlo es decisión de Wilmer. Conflicto 17 nuevo.
6. **K2:** la mutación de «Borrar todo» lee `localStorage[KEY+'.yaPagaste']` justo después de borrar.
7. **K1:** caso fijo «día 30, 29 oct 23:55» para la mutación de la fecha en UTC.
8. **Tarjeta de 24 h, punto 7 de la versión 1:** ahora dice «No sale hasta tu próximo día de pago después de la bienvenida».
9. **Quien ya usa la app** sigue con su día (el 30 de `onbFinish`). N6 ya no dice «para todos». Nota en la pregunta 2 y Y25 nuevo (24 h), con lo que propongo.
10. **Pregunta 2:** A ahora acepta solo enteros («1e1», «15,5» y «-5» dan error). B ya no dice «como Ajustes» (allá, vacío guarda 1). Se explica por qué no se usa `wz_err_due`. K7 gana la mutación de «1e1».
11. **La v7.65** ya está construida (`proto/v765`, `4c098fc`): comparadas las funciones (iguales) y las líneas (+2 a +4). Líneas 5 y «Qué supuse» al día. `ejemplos767.py` corrido con las dos copias.
12. **E4 y K8:** los ₡31,000 no son lo que anotaría «Sí» (la fila de noviembre sería ₡10,000); dicho en N7 y K8.
13. **Redacción:** «las tres opciones los usan»; 21 archivos en K9; Y4 y Y17 marcan qué no son palabras de Wilmer; la foto 1A-1 va por día de vencimiento (Préstamo primero).

`ejemplos767.py`, versión 2: agrega E5c (modelo de vencimientos por período, para la pregunta 3 B) y E7 (día de pago 15, los montos de las fotos 3A y 3B). Lo demás no cambia.
