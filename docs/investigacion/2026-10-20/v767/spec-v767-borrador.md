# Borrador del spec de la v7.67 «¿Ya pagaste?» (versión 6, 21 oct; lo que cambió está al final, en «Cambios de la versión 6»)

**Descongelado.** El PRO ya está construido (`proto/v770` @ `8c7d826`) y la versión 5 tuvo su ronda corta de revisión de la matemática. Esta versión 6 la arregla. Va a revisión por quien coordina (regla 12) y después a Wilmer, en una tanda de seis preguntas.
**Los nombres de las preguntas cambiaron.** Tu 3aB de la v7.66 queda; estas son otras preguntas. Ahora se llaman 1 a 6 (en la versión 4 eran 1, 2, 3a, 3b y 4; la 6 es nueva en la versión 6). Donde este borrador habla de lo que Wilmer ya contestó, dice «3aB de la v7.66» o «3bA de la v7.66».
**Qué es:** la regla de cada número y de cada momento de «¿Ya pagaste?» y del día de pago en la bienvenida. Es texto para el spec. No toca la app, las pruebas ni el spec. No se ha construido nada.
**Base leída (versión 6):** el PRO, rama `proto/v770`, commit `8c7d826`, construido sobre la v7.66 (`ab39654`, la misma `app/index.html` que `beta-prueba` @ `d678a4e`). La v7.67 se construye encima del PRO. Todas las líneas `:N` son de esa copia (la línea 715, `const WEBP=`, no se imprimió). Hasta la versión 5 eran de la v7.64 (`f4a47a6`); el mapa de una a otra se hizo buscando la misma línea de código en las dos copias. Las de `mathcheck.py` son iguales en la v7.64 y en el PRO (`fq_casos` :159, `fq_armar` :174).
**Qué cambió en el código desde la v7.64:** las funciones de la cuenta son iguales letra por letra en la v7.64, la v7.66 y el PRO (md5 del cuerpo: `simulate`, `monthSplit`, `monthRegular`, `d1State`, `goneOf`, `monthParts`, `freeCash`, `paydays`, `shMonth`, `insLeft`, `estInterest`, `payInt`, `okDate`, `monthBase`, `xcOf`, `monthEnd`, `monthDone`, `dueThisMonth`, `dueBeforePayday`, `onTimeStreak`, `daysToPayday`, `dataSig`, `wizOpen`, `nudgeCard`). Cambian: `monthPayments` (el PRO le pone `plan` a cada fila, 6q N6; la versión que recibe el mes `M` lo conserva), `shPay` (otro dibujo, y `payInt` también en `upd`: conflicto 12), `payConfirm` (solo el aviso), `onbNext` y `onbFinish` (las horas de la v7.66), `setSave`, `ingSave` (la hoja del ingreso, nueva en la v7.66) y `okFile`. **Corrido:** `ejemplos767.py` de la versión 5 da exactamente el mismo JSON con la v7.64 y con el PRO. «Por semana» de la v7.64 (`weekAmount`) ya no existe: en el PRO es la cajita «Por día» o, con el PRO prendido, «Por semana» de Tu plata (:2212–2213; `proBox` :2097).
**De dónde sale:** de N5, C16 a C24, K3, K4, la pregunta 4 y los conflictos 5, 6, 7 y 17 del borrador de la v7.66 (`docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`, versión 5, `275765a`).
**Revisiones:** la versión 1 y la 2 tuvieron cada una su revisión independiente. La 3 (`506a829`) tuvo dos (A1 a A7 con otro modelo; B1 a B6 de la matemática, `/mnt/project-files/revision/v767-revision-yapagaste-2026-10-20.md`). La 4 (`b3b4870`) tuvo dos: la de la matemática, independiente y de solo lectura (`/mnt/project-files/revision/v767-revision-yapagaste-v4-2026-10-20.md`, pruebas en `/mnt/project-files/revision/v767-pruebas/v4/`; aquí sus puntos son R1 a R11), y la de otro modelo, con veredicto «se puede entregar diciendo X» (aquí S1 a S6). La 5 (`6eab8d6`) tuvo una ronda corta de la matemática (`/mnt/project-files/revision/v767-revision-yapagaste-v5-2026-10-21.md`: puntos 1 a 6 y notas 1 a 11; «nada bloquea»). Esta versión 6 arregla los seis puntos y las notas 1, 2, 5, 6, 7 y 8, y **no** está revisada.

---

## Qué cambió de la v4 a la v5

Cada punto dice qué hallazgo arregla. **[cambia una regla]** marca lo que cambia una regla o agrega una opción: eso vuelve a la revisión de la matemática cuando el borrador se descongele.

**Letras recomendadas.** Antes: «1B 2A 3aB 3bE 4A». Ahora: **«Todo lo recomendado: 1B 2A 3B 4D 5A»**. Son las mismas elecciones con nombres nuevos (S1). Ninguna letra recomendada cambió de fondo.

| Versión 4 | Versión 5 | Nombre corto |
|---|---|---|
| Pregunta 1 | Pregunta 1 | ¿Qué hace «Sí»? |
| Pregunta 2 | Pregunta 2 | El día de pago en la bienvenida |
| Pregunta 3a (A, B) | Pregunta 3 (A, B) | ¿Por cuáles pagos? |
| Pregunta 3b: C, D, E | Pregunta 4: A, C, D; **B es nueva** | ¿Y si algo quedó atrás? |
| Pregunta 4 (A, B) | Pregunta 5 (A, B) | ¿A qué mes cuenta? |

En la 4: la vieja 3b C («sale igual, sin contar lo de atrás») es **4A**; la nueva «C con candado por deuda» es **4B**; la vieja 3b D («contando que lo de atrás se paga») es **4C**; la vieja 3b E («espera») es **4D**.

**De la revisión de la matemática de la v4 (R):**
1. **R1** P1 sin el atajo de `monthEnd` hace falta también con la 4D, no solo con la 4A. Caso nuevo, corrido sobre la emulación (E12): febrero, día de pago 30, dos deudas que vencen el 28, nada anotado. Con el atajo, la tarjeta del 28 de febrero pide para marzo Visa ₡45,000 y Préstamo ₡35,000 (es P2). Con «Sí» (1 A), la Visa de marzo guarda **₡28,000 como intereses** y el Préstamo queda en ₡761,620. Sin el atajo: Visa ₡17,567 y Préstamo ₡62,433, y el 1 de marzo queda igual que anotando cada cosa en su día (Préstamo ₡734,187, feb. 2028; E12o). La regla ya decía «sin el atajo»: lo nuevo es el caso en K3 y la frase en «Dónde tengo dudas» (N3, K3).
2. **R2 · [cambia una regla]** P1 redondea el interés que falta del mes **como la hoja «Ya pagué»** (`estInterest`, :2691: a colones con ₡, a céntimos con $), no a céntimos como `monthEnd` (:2799). Corrido (E13): una tarjeta con ₡782.25 de interés; P1 en céntimos da Tarjeta ₡7,356 y Préstamo ₡63,779, y el 1 de noviembre la app pide ₡7,355 y ₡63,780. Redondeado como la hoja, P1 da ₡7,355 y ₡63,780. La revisión lo probó en sus 60 estados al azar: de 59 de 60 a 60 de 60. Solo es para P1: el `monthEnd` de «Terminás» no se toca (N3, K3).
3. **R3 · [cambia una regla]** «El orden» con la 1 B: el «Ya pagué» del mes siguiente de una deuda sale cuando su fila del mes de hoy está **pagada** (con su ✓, sin nada que falte), no «anotada». Emulado (E14b): la Visa de febrero anotada a medias (₡20,000), después la de marzo, después el resto de febrero: la Visa queda en **₡833** que no se deben. Con la regla nueva (E14c), en ₡0 (N4, N5, K4, K5).
4. **R4** El costo de la 4D se escribe entero: para la app, «quedó atrás» quiere decir «no lo anotaste». Quien pagó a tiempo y no lo anotó no ve la tarjeta el día de pago (con S2; N2, N3, Y7, pregunta 4). Y en la 4A: lo que se guarda como intereses puede ser casi todo el pago de lo que quedó atrás (corrido sobre la emulación, E11b: ₡39,000 de un pago de ₡45,000).
5. **R5 · [cambia una regla]** Opción nueva **4B, «sale igual, con candado por deuda»**: la fila del mes siguiente de una deuda no se puede anotar mientras una fila del mes de hoy de esa misma deuda esté sin pagar, en la tarjeta o atrás. Cumple Y4 sin dejar datos malos (emulado, E15). Va con sus costos. La recomendada sigue siendo la 4D, por poco; la pregunta 4 dice por qué (N3, Y7, K3, pregunta 4).
6. **R7** (nota de la revisión): la regla de la 3 en A sin P1 se sostiene. Falta la línea: **si elegís 3A, con la 1 en A o B recomiendo también 4D; con la 1 en C, 4A** (pregunta 4, Y7).
7. **R9** «F1 sin "o después"» no tiene caso en pantalla con las letras recomendadas: dicho en la pregunta 5 (nota para App) y en K4.
8. **R10** «3aB» quería decir dos cosas: se arregla con los nombres nuevos (S1).
9. **R6 y R11** (notas): quitar el atajo dentro de `monthEnd` no movió «Terminás» en ningún estado (conflicto 18). Lo del mínimo que no cubre el interés es de la v7.61 y queda fuera (conflicto 19).

**De la revisión del otro modelo de la v4 (S):**
1. **S1** Las preguntas se llaman 1 a 5, con nombre corto. La tanda abre con «Tu 3aB de la v7.66 queda; estas son otras preguntas». La línea de «Todo lo recomendado» usa los nombres nuevos.
2. **S2** El costo de la 4D dice que «atrás» incluye a quien pagó a tiempo y no lo anotó. En la 4A se explica la salida que proponía la revisión de la v3 (`v767-revision-yapagaste-2026-10-20.md:57`: que la fila de octubre de una deuda con un pago adelantado no pida más que su saldo más su interés) y por qué no se toma. **No es lo mismo que el candado:** el tope arregla lo que se guarda después de un adelanto con un monto malo; el candado no deja anotar ese adelanto (N3, pregunta 4).
3. **S3** El caso que separa la 4A de la 4C (E9d no las separa) entra en N3 y K3 y lo produce `ejemplos767.py` (E11, corrido): día 15, Tienda ₡50,000 al 24 % (mínimo ₡10,000, vence el 10, sin anotar), Préstamo ₡800,000 (vence el 20), ₡80,000, bola de nieve. La 4A da Tienda ₡45,000 y Préstamo ₡35,000; la 4C, ₡6,120 y ₡73,880. El 1 de noviembre, con la Tienda sin anotar, la app pide ₡45,000 y ₡35,000 (= 4A); con la Tienda anotada el 25, ₡6,120 y ₡73,880 (= 4C). Da lo mismo que `/mnt/project-files/app/v767/cvsd.py`.
4. **S4** Las opciones que lee Wilmer ya no traen nombres de código, números de línea, nombres de casos (E1, E3…) ni «emulado» o «corrido». Eso va en una nota **«Para App»** debajo de cada pregunta.
5. **S5** N2, con la 3 en B: la tarjeta sale si la marca es anterior al próximo día de pago **o no hay marca** (como ya decía N1). Igual en Y5.
6. **S6** Regla 11: qué skills se usaron y cuáles no aplicaban, en «Cómo llegué aquí».

`ejemplos767.py`, versión 5: P1 sin el atajo, con el redondeo de la hoja y con los adelantos (F1′ b) cuando la copia los tiene. Nuevos: E11 (Tienda que quedó atrás), E12 (febrero sin pagos), E13 (el redondeo), E14 (el orden y la 1 B a medias) y E15 (la 4B). E1 a E10 dan exactamente lo mismo que con la versión 4 (comparado el JSON entero), sin errores de consola. Los casos nuevos dan los mismos números que las sondas de la revisión (`sondas_v4.py`, `sondas_v4b.py`, `sondas_v4c.py`) y que `cvsd.py`, que corrí otra vez contra la misma v7.64: dieron exactamente sus salidas guardadas.

---

## Lo que decidió Wilmer

En la tanda de la v7.65 y la v7.66 (`https://claude.ai/artifact/RP1qV32fdU9GYcPEbghquG`), escrito en el hilo de Diseño el 20 oct a las 01:56:57Z (7:56 p. m. CR del 19 oct): **«1A 2A 3A 4A 5A · v7.66: 1A 2A 3aB 3bA»** (aviso A079, `docs/avisos.md:87`). Esos nombres son los de aquella tanda, no los de esta.
- **3aB de la v7.66**, con el texto de la opción que eligió: «El mes que empieza: pregunta por el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre.» Y el costo que aceptó: «“¿Ya pagaste?” sale de la v7.66 y va en una versión propia […] Hay que calcular de nuevo cosas que hoy la app no calcula (el plan de noviembre antes del 1), con su revisión de la matemática».
- **3bA de la v7.66**: «Sí, junto con “¿Ya pagaste?”: si la 3a es B, en su versión propia». La página decía: «Esto agrega un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés.»
- La página avisaba lo que falta: «Falta una pregunta: qué hace el botón «Sí» de «¿Ya pagaste?». Te la traigo después, con sus fotos […] Con ella van dos detalles más: la fecha del pago anotado y el «Deshacer».» Y en la 3b de la v7.66: «el del día todavía no está escrito» (el texto del error).
- Las notas 7 y 8 de la v7.66 («Sin deudas con saldo, o con todo pagado, no pregunta» y «Si ya contestaste […] no te lo vuelve a preguntar hasta tu próximo día de pago. Esto vale por teléfono […] «Borrar todo» lo olvida») iban «con la recomendada si no decís nada». No dijo nada en contra. Siguen siendo **[24 h]**, no palabras suyas.

**El orden:** el 20 oct a las 03:04Z eligió «PRO primero» (aviso A080, `docs/avisos.md:88`). Va v7.65, v7.66, v7.70 PRO y después la v7.67 «¿Ya pagaste?», que sale de la beta si no da el tiempo.
**F1 («La base del mes», v7.61) está aprobada** (14 oct, «Aprobar todo»). Por eso M1, que la cambia, es su propia pregunta (la 5) y no va por 24 h.

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[la vio, no la dijo]**: estuvo en una página u opción que eligió, pero no son palabras suyas.
- **[24 h]**: no va como pregunta. Se decide con la recomendada y se le avisa (Wilmer, 14 oct, «La regla de las 24 horas: sí»).
- **[pregunta a Wilmer]**: va en la tanda de §3.
- **[cambia una regla]**: cambio de la versión 5 (o de la 4, en su historia) que cambia una regla o agrega una opción; vuelve a la revisión de la matemática.
- **inferido**: lo deduzco de leer código o documentos; no lo corrí ni lo dijo nadie.
- **corrido**: salió de `ejemplos767.py` (en esta carpeta), que corre las funciones del PRO (hasta la versión 5, las de la v7.64: dan lo mismo) con reloj fijo en Chromium. **No es una prueba:** usa el código que se quiere probar y no puede fallar contra él. Muestra qué hace hoy la app en cada caso.
- **emulado**: corrido sobre una copia temporal del PRO (hasta la versión 5, de la v7.64) que imita M1 (E8, E9, E11b, E11c, E12, E14 y E15). El pago adelantado se guarda con fecha del día 1 del mes para el que cuenta, y la base y el fin de mes suman los adelantados (F1′ y F1′ b, abajo). **No es M1:** la fecha guardada no es la de hoy, así que R6 a, el historial y los logros que leen la fecha no se ven así. Es la misma idea que usó la revisión, con código escrito aparte.
- **a mano**: una resta o una cuenta corta hecha con números que sí salieron corridos o son datos del caso.

---

## 0. Lo que no cambia

- **El motor:** `simulate` (:1687), `monthSplit` (:1743), `rank` y `dueMin` no se tocan. El modelo de `simulate` en `mathcheck.py` no cambia.
- **El período:** `paydays()` (:2021–2022) no cambia: va del último día de pago (incluido) al siguiente; un día que no existe en el mes pasa al último día. **Corrido:** 240 momentos (80 fechas al azar con semilla 767 y fijas, a las 00:05, 10:00 y 23:55 de Costa Rica) dan lo mismo en `paydays()` y en un modelo aparte escrito desde esa frase.
- **La cuenta del mes:** `monthParts` (:1809–1811) y `freeCash` (:1812) no cambian. En particular la regla 6l R6 a («Tus pagos de este mes», sin deudas con saldo) sigue contando **por la fecha del pago**, desde el último día de pago (spec l. 983–984). Ver N7.
- **«Pagos de este mes»** sigue siendo del mes del calendario (`monthPayments`, :1785–1802; spec l. 151). Lo nuevo le pasa el mes como dato; no cambia lo que muestra hoy.
- **«Terminás»** sigue saliendo de `monthEnd` como hoy, con su atajo y su redondeo. Lo nuevo de P1 (sin atajo, la hoja «Ya pagué» entera: N3) es solo para las filas del mes siguiente.
- **Ajustes** (`setSave`, :3404) sigue guardando el día igual que hoy en el PRO, que es lo mismo que en la v7.64 (Y23).
- **La app no lleva atrasos** (conflicto 9): lo de un mes que ya terminó y no se anotó no se pide después. Esta versión no lo cambia (Y27).

---

## 1. Los números, uno por uno

### N1 · Por cuáles pagos pregunta (pregunta 3)

- **La opción que eligió Wilmer decía dos cosas.** Lo aprobado es «3aB de la v7.66 = el mes que empieza» (Y2). La opción B de aquella página decía además «el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre»: eso es texto de la página, **[la vio, no la dijo]** (tanda, `docs/investigacion/2026-10-19/v765/tanda/index.html`, v7.66, pregunta 3a). Abajo, «las dos mitades» son esas dos cosas. Con el día 30 las dos mitades dan lo mismo. Con otros días se separan. La misma duda quedó abierta el 13 oct en el libro de Diseño (fila BETA-YAPAGASTE: «¿pregunta el día que le pagan o el día que vence cada deuda?», texto del libro), después de que Wilmer preguntó, ~1:03 a. m.: «el o10 debería de preguntar cuando te pagan?» (sus palabras; pregunta, no decisión). Es la **pregunta 3** (Y3).
- **Regla A, la primera mitad:** `mesQueEmpieza()` = el mes del calendario cuyo **día 1** cae en el período `[paydays().last, paydays().next)`. En `AAAA-MM`. La tarjeta pregunta por todas las filas de ese mes.
- **Regla B, la segunda mitad:** la **ventana** va desde el último día de pago o desde la marca, lo que sea más tarde, hasta el día antes del próximo: `[max(paydays().last, marca), paydays().next)`, con la marca de Y5 (sin marca, desde `paydays().last`). Por cada deuda con saldo, la tarjeta pregunta por el pago que **vence en la ventana**. El día de la deuda es el de ese mes (un día que no existe pasa al último, como el día de pago). Cada fila lleva su mes. Puede mezclar el mes de hoy y el siguiente. Las filas de un mes anterior al de hoy no salen, aunque su día caiga en la ventana (Y27, N3). La marca solo cuenta cuando cambiaste el día de pago en Ajustes después de contestar; si no, la marca es `paydays().last` del período nuevo y da lo mismo.
- **Por qué A existe siempre y es uno solo:** un período mide un mes, de un día al mismo día del mes siguiente (o al último, si no existe). Contiene exactamente un día 1. **Modelo aparte** (Python, desde el texto del spec, sin el JS): los 33,976 períodos de los días de pago 1 a 31, cada día de 2026 a 2028, tienen un solo día 1 (0 fallas).
- **Por qué B no salta ni repite ningún pago, y cuándo sí salta:** los períodos van uno detrás del otro, sin huecos, así que cada vencimiento cae en uno solo. **Modelo aparte** (E5c): de 35,526 pares período–deuda (días de pago y de vencimiento del 1 al 31, 2026 a 2028), 35,472 tienen un solo vencimiento. 27 no tienen ninguno y 27 tienen dos, todos alrededor de febrero, con día de pago del 29 al 31 y deuda del 28 al 30. Ejemplo: día de pago 30 y deuda del 28: del 30 de enero al 28 de febrero no vence nada; del 28 de febrero al 30 de marzo vencen el 28 de febrero y el 28 de marzo (dos filas de la misma deuda).
  - **Con un cambio de día de pago (modelo E5d):** una persona que abre la app todos los días y contesta cada vez: 84,630 corridas, 0 huecos y 0 ventanas encimadas. Si abre cada 5 días: 0 encimadas, pero 962 corridas dejan un hueco. Ejemplo de la revisión: del día 1 al 2 el 2 de noviembre, con la primera apertura el 5: el vencimiento del 1 de noviembre queda fuera de la tarjeta. Ese pago sigue en Hoy, porque es del mes de hoy (**inferido**).
  - **Si abrís la app por primera vez en el período después del día 1:** lo que venció en la ventana pero en el mes anterior no sale. Ejemplo (modelo, E5d): día de pago 30, la primera vez que abrís la app es el 3 de noviembre. La ventana va del 30 de octubre al 30 de noviembre. Una deuda que vence el 30 (o el 31) venció el 30 (o el 31) de octubre: esa fila es de octubre y no sale, ni en la tarjeta ni en Hoy. Su pago de noviembre vence el 30 de noviembre, que ya es del período siguiente (30 nov – 30 dic). Así que ese pago de octubre no se pregunta nunca. Es lo mismo que pasa hoy el 1 de cada mes (conflicto 9). Abriendo cada 5 días, 34,711 ventanas (sin contar la primera) traen días del mes anterior.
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
  1. Con la 3 en A: el mes que empieza es **posterior** a la marca guardada (`mesQueEmpieza() > marca`; los textos `AAAA-MM` se comparan bien), o no hay marca. **[cambia una regla]** Con la 3 en B: la marca es una fecha y la tarjeta sale si es anterior a `paydays().next` **o no hay marca** (Y5; la v4 no decía «o no hay marca» aquí, S5). La marca va fuera de `S`, en `KEY+'.yaPagaste'`. Una marca que no tiene la forma `AAAA-MM` (3 A) o `AAAA-MM-DD` (3 B) cuenta como «no hay marca» (versión 6, nota 1 de la revisión: con `'x'` la tarjeta no saldría nunca);
  2. hay alguna deuda con saldo (`d.balance > .005`) (Y6);
  3. las filas de N3 tienen al menos una sin pagar con monto mayor que 0 (Y6);
  4. no estás en la bienvenida, Armá tu plan, el recorrido de Hoy ni con datos de ejemplo, como las tarjetas de instalar y de copia (`nudgeCard`, :2356) (Y15).
- **Si algo quedó atrás (la pregunta 4, Y7):**
  - **Para la app, «quedó atrás» quiere decir «no está anotado».** No sabe si lo pagaste. Quien pagó a tiempo y no lo anotó cuenta igual que quien no pagó (R4, S2).
  - **Con la 3 en B, «quedó atrás» es solo** lo del mes de hoy sin pagar que vence **antes** de que empiece la ventana. Lo del mes de hoy que vence dentro de la ventana va en la tarjeta: no quedó atrás.
  - **Con la 3 en A, «quedó atrás» es cualquier fila sin pagar del mes de hoy.** Con un día de pago que no es fin de mes, eso pasa **todos los meses**: con el día 15 y una deuda que vence el 20, el 15 ese pago todavía no vence y está sin pagar.
  - Con la 4A, la 4B o la 4C la tarjeta sale igual, sin esperar. Con la 4D hay una condición 5: «no queda nada atrás». La tarjeta sale cuando anotás lo que falta, o desde el día 1 (ahí lo de octubre ya no se pide: no hay atrasos). La 4D se aparta de Y4, que está aprobada («pregunta el día que te pagan»): con la 3 en B, para quien tiene algo sin anotar de antes de su día de pago, **lo haya pagado o no**; con la 3 en A, además, para todos los que cobran el 15 y tienen una deuda que vence después del 15. Quien nunca anota la ve el día 1, nunca el día de pago: con el día 15, más de dos semanas tarde. Y «¿Ya pagaste?» existe justamente para la gente que no anota (Wilmer, 6 oct: «para que el día de pago le pregunte a las personas si ya pagaste»). Lo que sí ve el día de pago es lo de atrás arriba en Hoy, con «Ya pagué».
- **Deja de salir** cuando contestás («Sí» o «Todavía no»): se guarda la marca = `mesQueEmpieza()` (con la 3 en B, la fecha del próximo día de pago). Vuelve en el siguiente período.
- **Por qué la marca es el mes y por qué «posterior» y no «no es»:** si cambiás el día de pago en Ajustes después de contestar, el mes que empieza puede moverse para atrás. Ejemplo: contestaste el 30 de octubre con día 30 (marca `2026-11`). El 31 de octubre ponés día 1: el período es 1 oct – 1 nov y el mes que empieza es octubre. Con «no es la marca», sale otra vez con octubre, y el 1 de noviembre sale otra vez con noviembre. Con «posterior a la marca» no sale ninguna de las dos veces. **Modelo (E5d):** una persona que abre la app todos los días, contesta cada vez y cambia el día de pago una vez (días viejo y nuevo del 1 al 31, el cambio un día sí y uno no de octubre a marzo): con «no es», 13,308 de 84,630 corridas preguntan un mes dos veces; con «posterior», 0. Ninguna de las dos salta un mes. Con la marca = `localISO(paydays().last)` (lo que proponía la v7.66, N5a) saldría otra vez al pasar del día 30 al 15 (`2026-10-15` ≠ `2026-10-30`).

| Caso | Qué pasa |
|---|---|
| Día de pago hoy, octubre pagado | Sale con lo de noviembre |
| Día de pago hoy, algo de octubre quedó atrás (sin anotar, pagado o no) | La pregunta 4 (Y7). 4A: sale igual, contando que lo de atrás no se paga. 4B: sale igual, con candado en la fila de noviembre de esa deuda. 4C: sale igual, contando que sí. 4D: no sale hasta que anotás lo que falta (o el 1 de noviembre). Arriba, Hoy sigue pidiendo lo de octubre con «Ya pagué» |
| Día 31 en noviembre | El período empieza el 30: sale el 30 con lo de diciembre |
| Día 30 en febrero | Sale el 28 (o el 29 en 2028) con lo de marzo |
| Te pagan el 1 | Sale el 1 con las filas reales del mes (no hace falta proyectar) |
| Te pagan el 15 | Sale el 15. Con la 3 en A, con todo noviembre (y la Visa del 20 de octubre cuenta como «quedó atrás»); con la 3 en B, con lo que vence del 15 de octubre al 14 de noviembre (N1) |
| Abrís la app por primera vez en el período el 3 de noviembre | 3A: sale con las filas reales de noviembre que falten. 3B: sale con lo de noviembre que vence en la ventana; lo de octubre de la ventana no sale (Y27) |
| Recargar sin contestar | Sale otra vez (la marca se guarda al contestar, no al mostrar) |
| Recargar después de contestar | No sale |
| Cambiás el día de pago después de contestar | No te pregunta otra vez lo que ya contestaste (Y5) |
| «Borrar todo» | Borra la marca (:3661 hoy borra `KEY`, `.wizPausa` y `.wiz`; se agrega `.yaPagaste`) |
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
  - **P1 · el mes 2 del plan desde la base de octubre.** Es lo que pediría el 1 de noviembre **si pagás lo que falta de octubre**: cada deuda termina octubre como la deja la hoja «Ya pagué» y noviembre se reparte con esos saldos. Hasta la versión 5 se decía «como dice la cuenta de `monthEnd` (:2797)»; con la versión 6 ya no es esa cuenta. Lo que la separa de `monthEnd` tal cual:
    - P1 se calcula **aunque no haya ningún pago en octubre**: hoy `monthEnd` devuelve `null` sin pagos del mes, y con eso el «mes 2» sale igual a P2 (corrido, E9d; emulado, E12: con la 4D también, R1).
    - **[cambia una regla] (versión 6, punto 1 de la revisión del 21 oct) P1 es la hoja «Ya pagué» entera, no solo su redondeo.** La regla: «P1 = los saldos que quedan si cada fila sin pagar del mes de hoy se anota con «Ya pagué», con la hoja sin tocar: intereses = el campo de `payInt` (con su tope), póliza = `insLeft`, y el capital no pasa del saldo, como en `payConfirm`. Una deuda sin fila este mes queda con su saldo de hoy. El mes siguiente se reparte como lo haría `monthPayments` ese día: el pago al mes redondeado y sin interés anotado.» Con un pago adelantado para ese mes (M1), «sin interés anotado» es «con el interés que ya anotó el adelanto» (`recInt` de ese mes, como `monthPayments` ese día). Reemplaza a R2 de la versión 5 («redondear como la hoja»), que no alcanzaba. Cuatro cosas, cada una con su caso (**corrido** en el PRO, E13b, E16, E17 y E18; los números son los mismos que la revisión sacó en la v7.66):
      - **a. Cuál redondeo:** el de `payInt` (:2693): `pend = cents(est − anotado)`, el interés del mes redondeado y después restado lo anotado. **E13b:** E13 con la Tarjeta pagada a medias el 10 de octubre (₡3,000, con ₡300.40 de intereses escritos). Redondeando (interés − anotado) junto, P1 da Tarjeta ₡7,356 y Préstamo ₡63,779; con la hoja, ₡7,355 y ₡63,780, lo que pide la app el 1 de noviembre (la hoja anota ₡481.60: ₡782 − ₡300.40).
      - **b. El tope de la hoja:** si lo que pide la fila no cubre el interés, la hoja guarda todo el pago como intereses y el saldo no sube (`r.field = min(avail, pend)`, :2696). **E16:** Tienda ₡20,000 al 24 %, Micro ₡1,034,847.18 al 51.51 % (mínimo ₡41,454; interés ₡44,421), Préstamo ₡1,067,488 al 18 %, ₡91,854 al mes, bola de nieve, día 30, hoy 27 de octubre, sin pagos. Con la cuenta de `monthEnd` (y con la regla de la versión 5), P1 da Micro ₡41,454 y Préstamo ₡50,400. Con la hoja entera, Micro ₡61,854 y Préstamo ₡30,000, lo que pide la app el 1 de noviembre (la hoja guardó los ₡41,454 de la Micro como intereses). Es el caso del conflicto 19: para «Terminás» queda fuera; para P1 no.
      - **c. Una deuda sin fila este mes queda con su saldo de hoy** (no con el interés del mes sumado, como `monthEnd`). Pasa en el modo covered y con deudas en ₡0. **E17:** Visa ₡43,000 al 40 % y Préstamo ₡800,000 al 24 %, ₡80,000, bola de nieve, día 30, un pago de antes del plan de ₡80,000 el 3 de octubre, hoy 30 de octubre. Con la cuenta de `monthEnd`, P1 da Visa ₡45,000 y Préstamo ₡35,000; con la regla, Visa ₡44,433 y Préstamo ₡35,567, lo que pide la app el 1 de noviembre.
      - **d. El pago al mes redondeado:** `monthPayments` reparte `Math.round(S.budget)` (:1795). **E18:** dólares, tres tarjetas, $282.67 al mes, avalancha, día 30, hoy 26 de octubre, sin pagos (el estado 76 de la revisión). Con el pago al mes sin redondear, P1 da $49, $132 y $102; redondeado, $50, $131 y $102, lo que pide la app el 1 de noviembre. En colones con céntimos pasaría lo mismo (**inferido**: no hay caso corrido).
      - **Contra el oráculo (corrido en el PRO, con las sondas de la revisión y una variante con esta regla escrita aparte en `ejemplos767.py`):** anotar cada fila sin pagar con «Ya pagué» y leer «Pagos de este mes» el 1 de noviembre. 120 de 120 estados al azar (semilla 76705; 79 normal, 18 con tope, 23 covered; 41 en dólares) y 5 de 5 casos fijos, sin errores de consola. La regla de la versión 5 daba 117 de 120 y 3 de 5.
    - El «Terminás» de siempre sigue con `monthEnd` como está (conflicto 18).
- **Cuándo difieren (corrido, E3):** Visa ₡60,000 al 40 % (mínimo ₡10,000, vence el 15), Préstamo ₡800,000 al 24 % (₡35,000, vence el 5), ₡80,000 al mes, bola de nieve, día de pago 30. El préstamo de octubre anotado el 5; la Visa de octubre **sin anotar** el 30:
  - P2: Visa ₡45,000, Préstamo ₡35,000.
  - P1: Visa ₡17,567, Préstamo ₡62,433.
  - El 1 de noviembre sin anotar la Visa, «Pagos de este mes» dice Préstamo ₡35,000 y Visa ₡45,000 (= P2).
  - Si la Visa de octubre se anota el 31 (₡45,000), el 1 de noviembre dice Préstamo ₡62,433 y Visa ₡17,567 (= P1).
- **Con el mes de hoy pagado, P1 = P2** (`monthEnd` deja el saldo de hoy en las filas pagadas, :2799). Corrido: una tarjeta (E1) y dos deudas con octubre pagado (E2) dan lo mismo por las dos vías, y lo mismo que «Pagos de este mes» el 1 de noviembre (E2: Visa ₡45,000 y Préstamo ₡35,000 el 30 de octubre y el 1 de noviembre).
- **Con la 3 en B: las filas del mes siguiente salen de P1.** La tarjeta trae las filas del mes de hoy que vencen en la ventana. «Sí» quiere decir que las pagaste. Así que lo de noviembre se calcula contando que esas filas se pagan. Con P2, el monto de noviembre depende de qué anotás primero. **Emulado (E9):** día de pago 15, Visa ₡60,000 (vence el 20), Préstamo ₡800,000 (vence el 10, el de octubre anotado el 10), ₡80,000 al mes. La tarjeta del 15 de octubre trae la Visa del 20 de octubre (₡45,000) y el Préstamo del 10 de noviembre:
  - con P2, el Préstamo de noviembre pide ₡35,000. Anotados los dos, en cualquier orden, el 1 de noviembre el Préstamo **queda a medias: faltan ₡27,433** (pagado ₡35,000 de ₡62,433), sin que la persona haya olvidado nada;
  - con P1, pide ₡62,433. Anotados los dos, en cualquier orden, el 1 de noviembre el Préstamo sale pagado con ₡62,433 y la Visa pide ₡17,567, que se pregunta el 15 de noviembre.
  - El ₡27,433 sale cada vez que pagar lo de este mes termina una deuda el mes siguiente: el mes antes de cada «pagaste una deuda».
  - **Febrero, sin nada atrás (emulado, E12):** día de pago 30, Visa ₡60,000 y Préstamo ₡800,000, los dos vencen el 28, ₡80,000, bola de nieve, nada anotado en febrero. La tarjeta del 28 de febrero trae las dos filas de febrero (Visa ₡45,000, Préstamo ₡35,000) y las dos de marzo. Con P1 sin el atajo, marzo pide Visa ₡17,567 y Préstamo ₡62,433, y después de «Sí» el 1 de marzo queda igual que anotando febrero el 28 y marzo el 1 (Visa ₡0, Préstamo ₡734,187, feb. 2028; E12o). Con el atajo, marzo pide ₡45,000 y ₡35,000; «Sí» guarda **₡28,000 como intereses** en la Visa de marzo y el Préstamo queda en ₡761,620.
- **Lo que quedó atrás (la pregunta 4, Y7; [pregunta a Wilmer, 4]).** Con la 3 en B: las filas sin pagar del mes de hoy que vencen antes de la ventana. Con la 3 en A: todas las filas sin pagar del mes de hoy. En los dos casos, «sin pagar» es «sin anotar»: la app no sabe si lo pagaste. Las cuatro opciones:
  - **4A · sale igual, contando que lo de atrás no se paga.** Las filas del mes siguiente salen de P1, pero las deudas de lo que quedó atrás se quedan con su saldo de hoy (con la 3 en A, eso es P2). En E3 da lo mismo que P2: Préstamo ₡35,000 y Visa ₡45,000.
    - **El caso que separa la 4A de la 4C (corrido, E11; S3):** día de pago 15, 3 en B. Tienda ₡50,000 al 24 % (mínimo ₡10,000, vence el 10, **sin anotar**: quedó atrás), Préstamo ₡800,000 al 24 % (₡35,000, vence el 20), ₡80,000, bola de nieve. La ventana va del 15 de octubre al 14 de noviembre: la tarjeta trae el Préstamo del 20 de octubre (₡35,000) y la Tienda del 10 de noviembre. El reparto de noviembre, con la 4A: Tienda ₡45,000 y Préstamo ₡35,000; con la 4C: Tienda ₡6,120 y Préstamo ₡73,880. Con el Préstamo de octubre anotado el 20: si la Tienda de octubre no se anota nunca, el 1 de noviembre la app pide ₡45,000 y ₡35,000 (= 4A); si se anota el 25, ₡6,120 y ₡73,880 (= 4C). E9d no los separa (ahí la deuda de atrás es la grande y las dos dan lo mismo).
    - *Costo con «Sí» y lo de atrás anotado después* (**emulado**, E8c, con la 3 en A o en B y el día 30): el 30 de octubre «Sí» anota para noviembre el Préstamo (₡35,000) y la Visa (₡45,000); la Visa queda en ₡17,000. El 31 se anota la Visa de octubre: la hoja pide ₡45,000 con ₡2,000 de intereses, pero `payConfirm` (:2702) no deja que el capital pase del saldo. Baja ₡17,000 y **guarda ₡28,000 como intereses**. El 1 de noviembre todo sale pagado y «Terminás» dice oct. 2027. Nada queda a medias, pero ₡26,000 (a mano: ₡28,000 − ₡2,000 del interés de verdad) quedan anotados como intereses que no existieron: no bajan ninguna deuda ni cuentan como horas (las horas salen del capital, **inferido** de :2702). Y el Préstamo recibe ₡35,000 y no los ₡62,433 que le tocaban. En los dos órdenes da lo mismo. Pasa igual con la 1 B si anotás la Visa de noviembre por ₡45,000; con la 1 C no pasa. **Con la 3 en A y el día 15 pasa todos los meses** (emulado, E9c: «Sí» el 15 y la Visa de octubre el 20: los mismos ₡28,000).
    - **Puede ser casi todo el pago (emulado, E11b):** en el caso de la Tienda, «Sí» el 15 anota el Préstamo de octubre y la Tienda de noviembre (₡45,000, con ₡1,000 de intereses; la Tienda queda en ₡6,000). El 25 se anota la Tienda de octubre: la hoja pide ₡45,000 con ₡1,000 de intereses y la app **guarda ₡39,000 como intereses**. Son ₡38,000 de más (a mano: ₡39,000 − ₡1,000) en un pago de ₡45,000.
    - **La salida que proponía la revisión de la v3, y por qué no se toma (S2):** que la fila de octubre de una deuda con un pago adelantado no pida más que su saldo más su interés. Arregla lo que se guarda: no quedan intereses que no existieron. Pero no arregla lo que pasó antes: el adelanto ya se anotó con el monto de la 4A (la Visa de noviembre por ₡45,000), que no sirve si octubre se paga. Si la persona pagó en el banco lo que dijo la tarjeta, pagó de más, y la app anota menos de lo que pagó. El candado (4B) no deja anotar ese adelanto, así que no hace falta tope. **No son lo mismo.**
  - **4B · sale igual, con candado por deuda. [cambia una regla] (R5)** Las filas salen como en la 4A. Además, la fila del mes siguiente de una deuda **no se puede anotar** mientras una fila del mes de hoy de esa misma deuda esté sin pagar, en la tarjeta o atrás. La fila con candado no muestra monto («—» en su cajita); dice «Primero anotá {month}.» / «Log {month} first.» (texto nuevo, propuesta mía, sin revisar; en la versión 5 era «Primero anotá el pago de {month}.», más largo). Cuando lo de atrás está pagado, la fila se abre con su monto de P1. Es la regla del orden (N4) un poco más ancha: también para lo de atrás, no solo para lo de la tarjeta.
    - **Emulado (E15), en E3 con la 1 B:** el 30 de octubre la tarjeta sale (Y4 se cumple) con el Préstamo de noviembre en ₡35,000; la Visa de noviembre, con candado. Se anota el Préstamo de noviembre (₡35,000). El 31 se anota la Visa de octubre (₡45,000, con ₡2,000 de intereses): la Visa de noviembre se abre con ₡17,567, se anota y la Visa queda en ₡0. El 1 de noviembre el Préstamo pide **₡27,433 más**: es un monto cierto, porque el plan le pasa lo que la Visa ya no necesita. Pagado eso, el Préstamo queda en ₡734,187, igual que anotando cada cosa en su día (E15o). Ningún interés se guarda de más.
    - **Después de contestar (versión 6, punto 3).** La marca se guarda al contestar (Y5). Si la persona contesta primero y anota lo de atrás después, la tarjeta ya no está y «Pagos de este mes» muestra octubre: la fila con candado no tiene dónde anotarse antes del 1. **Regla:** desde el 1, esa fila se anota con el «Ya pagué» de siempre, en «Pagos de este mes», como cualquier otra. No hace falta otra regla ni otra puerta. Da los mismos números (**emulado en el PRO**, E15b: la tarjeta se contesta el 30 anotando solo el Préstamo de noviembre, la Visa de octubre se anota el 31, y el 1 de noviembre el Préstamo pide ₡27,433 (ya tiene ₡35,000) y la Visa ₡17,567; anotados, Visa ₡0, Préstamo ₡734,187, «Terminás» oct. 2027, igual que E15 y E15o). La otra salida (que la tarjeta no guarde la marca mientras quede una fila con candado) no se toma: es una regla más y deja la tarjeta en Hoy días enteros.
    - **Con la 1 A, el candado se mira después de anotar lo de hoy (versión 6, punto 3).** «Sí» anota primero las filas del mes de hoy que están en la tarjeta y **después** mira el candado. Así, solo lo de atrás (una fila del mes de hoy que no está en la tarjeta y sigue sin pagar) deja filas con candado. Si el candado se mirara al dibujar la tarjeta, en febrero (E12: las dos filas de la Visa en la misma tarjeta) «Sí» anotaría la Visa de febrero y las dos del Préstamo, y se saltaría la Visa de marzo: el 1 de marzo la app todavía pediría ₡17,567 de la Visa (**emulado en el PRO**, E12b). Bien hecho (E12), la Visa de marzo queda anotada y el 1 de marzo no falta nada.
    - *Costo:* una regla más y un texto nuevo. Los montos de la tarjeta cambian cuando anotás lo de atrás (el Préstamo pasa de ₡35,000 a ₡62,433 si todavía no lo anotaste). Si ya lo anotaste, el día 1 te pide lo que falta (los ₡27,433): la tarjeta y el día 1 no coinciden para esa deuda. Con la 1 A, «Sí» se salta las filas que siguen con candado después de anotar lo de hoy (solo las de una deuda con algo atrás), y el aviso de «Listo» tiene que decirlo (otro texto, no escrito). Con la 3 en A y el día 15, la fila de noviembre de una deuda que vence el 20 tiene candado todos los meses hasta el 20 (**inferido**). Con la 1 C no hace falta: «Sí» no anota nada. Emulado en E3 (E15 y E15b) y en febrero con la 1 A (E12b); nada más.
  - **4C · sale igual, contando que lo de atrás se paga (P1).** Visa ₡17,567 y Préstamo ₡62,433 el 30 de octubre (**corrido**, E3). En el caso de la Tienda, Tienda ₡6,120 (E11). *Costo:* si lo de atrás no se anota nunca, el 1 de noviembre la app pide otra cosa: Visa ₡45,000 y Préstamo ₡35,000 en E3; Tienda ₡45,000 y Préstamo ₡35,000 en E11 (**corrido**). Con «Sí» en la 1 A, la Visa queda a medias: faltan ₡27,433 (pagado ₡17,567 de ₡45,000) y el Préstamo sale pagado con ₡62,433 (**emulado**, E8d). Si la Visa de octubre se anota después de «Sí», la Visa queda en **₡1,433** que no se deben y el 1 de noviembre pide ₡1,433 más (**emulado**, E8e; con la 3 en A y el día 15, E9c). Por qué: «Sí» anotó la Visa de noviembre con ₡2,000 de intereses, calculados sobre ₡60,000; con octubre pagado el saldo era ₡17,000 y el interés, ₡567 (a mano: ₡17,000 × 40 % ÷ 12; la diferencia, ₡1,433, es lo que queda).
  - **4D · espera a que lo de atrás esté anotado.** Sale cuando anotás lo que falta, o desde el 1 con las filas reales. Ahí P1 = P2: anotada la Visa de octubre el 30, la tarjeta dice Visa ₡17,567 y Préstamo ₡62,433, lo mismo que el 1 de noviembre (**corrido**, E3). En el caso de la Tienda (**emulado**, E11c): anotada la Tienda de octubre el 16, la tarjeta sale con el Préstamo de octubre (₡35,000) y la Tienda de noviembre (₡6,120); con «Sí», el 1 de noviembre la Tienda sale pagada y el Préstamo pide ₡73,880, igual que anotando cada cosa en su día (E11o). Ningún «Sí» se anota con lo de atrás sin pagar, así que no pasa ninguno de los costos de la 4A ni de la 4C. *Costo (R4, S2):* se aparta de Y4 (aprobada). Para la app, lo de atrás es lo que no anotaste: **si pagaste a tiempo pero no lo anotaste, la tarjeta no sale el día de pago: sale cuando lo anotás (Hoy te lo pide arriba) o el día 1.** Quien nunca anota la ve el día 1, nunca el día de pago; con el día 15, más de dos semanas tarde. Es justo la gente para la que existe la pregunta. Con la 3 en A, el costo es además para todos los que cobran el 15 y tienen una deuda que vence después.
  - Sin nada atrás, las cuatro dan lo mismo (Y8).
- **Las filas son:**
  - **con la 3 en A, antes del día 1:** `monthPayments(S.debts, S.budget, S.method, undefined, M)` con `M = mesQueEmpieza()`, donde ese `M` cambia, en vez del mes de hoy: los pagos que cuentan para `M` (N4), su interés ya anotado (`recInt`), las deudas quitadas con pagos en `M` (ninguna antes del 1) y el pago de antes del plan (`d1State`) con pagos en `M` (ninguno). Sin pagos para `M`, es exactamente `monthSplit(S.debts, S.budget, S.method)`: el mes 1 con los saldos de hoy (P2); con la 4C, desde los saldos de P1;
  - **con la 3 en A, desde el día 1:** las filas sin pagar de `monthPayments()` de hoy, como «Pagos de este mes»;
  - **con la 3 en B:** las filas del mes de hoy que vencen en la ventana salen de `monthPayments()` de hoy (las sin pagar). Las del mes siguiente salen de la proyección de arriba, con `M` = ese mes y los saldos de fin de mes de P1 (con la 4A y la 4B, sin contar lo que quedó atrás). Las de un mes anterior al de hoy no salen (Y27).
- **Monto de cada fila:** `x.amount` (lo que falta; con un pago a medias, lo que falta y no la parte entera: 6l S P6 a). El día de cada fila es el de la deuda **en el mes de la fila** (hoy `dueThisMonth`, :3105, usa el mes de hoy: una deuda del 31 diría 31 el 30 de octubre aunque en noviembre toca el 30). Hace falta `dueIn(d, M)`.
- **Invariante principal:** las filas del mes siguiente que muestra la tarjeta el día de pago = las filas sin pagar de «Pagos de este mes» el día 1 de ese mes, si entre los dos días anotás, con lo que piden, las filas del mes de hoy que trae la tarjeta, y nada más: no se cambia el pago al mes, el orden ni las deudas. Con la 4A y la 4B, vale también si lo que quedó atrás no se anota (si se anota, la 4B cambia la tarjeta y la 4A deja la tarjeta vieja). Vale con bola de nieve y avalancha, compras a cuotas, pólizas, la deuda de la bienvenida, dólares y céntimos.
- **Lo que no entra en el mes siguiente (inferido, se prueba):** la plata extra de octubre (`xcOf` con `ym` = octubre), los pagos de octubre a deudas quitadas (`goneOf`), el pago de antes del plan de octubre (`d1State`) y el interés anotado en octubre (`recInt`). Todos filtran por `ym` hoy (:1774, :1782, :1752, :2794); con `M` = noviembre no ven nada de octubre.
- **Lo que la app ya hace y aquí se ve más (conflicto 9, Y27):** si la Visa de octubre nunca se anota, el 1 de noviembre la app pide la parte normal de noviembre y lo de octubre desaparece. No lleva atrasos. No se cambia en esta versión.

### N4 · A qué mes cuenta un pago anotado antes del 1

**Hoy (corrido, E1).** Tarjeta BAC ₡900,000 al 36 %, mínimo ₡55,500, vence el 15, día de pago 30, ₡55,500 al mes. El 15 de octubre se anota el de octubre (₡55,500; intereses ₡27,000). El 30 de octubre se anota ₡55,500 más, con la idea de que es el de noviembre:
- la hoja «Ya pagué» arranca «Intereses incluidos» en **₡0** (el interés de octubre ya está anotado) y todo baja el saldo (₡871,500 → ₡816,000);
- «Pagos de este mes» dice la tarjeta **pagada con ₡111,000** (los dos cuentan para octubre, :1749);
- «Terminás» pasa de **ago. 2028 (23 meses) a jun. 2028 (21)** ese mismo día: lo pagado de más que la parte de octubre cuenta como plata extra (F5 A, spec l. 1297);
- el 1 de noviembre, Hoy **vuelve a pedir ₡55,500** por la tarjeta.
- Sin anotar nada el 30, el 1 de noviembre dice ago. 2028 con 22 meses (F4: N baja en 1).

Con la 3aB de la v7.66, eso no sirve: la pregunta dice «lo de noviembre» y la app lo guarda como octubre. Hoy además no hay dónde anotar un pago normal de noviembre antes del 1: los tres «Ya pagué» (Hoy :1882, «Pagos de este mes» :1934, Deudas :2000) salen solo en filas sin pagar del mes del calendario; con octubre pagado, solo queda «Anotar un pago extra», que es otra cosa.

**Opciones (M1 contra M3 es la pregunta 5; la regla escrita va a la revisión de la matemática):**

| | Regla | Lo que cuesta |
|---|---|---|
| **M1** | El pago guarda a qué mes cuenta en un campo nuevo, `mes: 'AAAA-MM'`, solo cuando se anota desde «¿Ya pagaste?» para un mes después del de hoy. La fecha es la de hoy. Todo lo que agrupa pagos por mes usa `mesDe(p) = p.mes \|\| p.date.slice(0,7)`. Lo que cuenta por período (R6 a) sigue por la fecha. La base del mes (F1) suma también los pagos adelantados (ver abajo) | Un campo nuevo en cada pago así anotado: `okShared` y `okFile` lo validan (:3452–3466). Unos diez lugares cambian `p.date.startsWith(ym)` por `mesDe` y cinco suman los adelantados a la base o al fin de mes (conflicto 12). **Cambia F1, una regla que Wilmer aprobó el 14 oct** (spec l. 1292; aprobación «Aprobar todo», 20:19Z, l. 1275). `mathcheck.py` gana pagos adelantados en la fecha quieta. `dataSig` (:1614) ya firma `S.payments`: cambia solo cuando hay un pago así, sin cambio de una sola vez |
| **M2** | Sin campo: el pago se guarda con la fecha del día que vence en el mes siguiente (15 nov) | Una fecha que todavía no pasó: `okDate` (:2707) la cambia hoy por hoy, y el campo de fecha tiene `max` = hoy (:2674). El historial y el CSV muestran «15 de noviembre» el 30 de octubre. R6 a la cuenta desde su día (spec l. 1000, «Un pago con fecha futura cuenta desde su día»). F1 igual tiene que sumar los pagos de fecha futura. Es lo que C21 B de la v7.66 descartaba |
| **M3** | Como hoy (v7.64 a PRO): cuenta para el mes de su fecha | Lo de E1: octubre pagado dos veces, «Terminás» salta dos meses, y el 1 de noviembre pide otra vez. Solo sirve si «Sí» no anota nada (pregunta 1, C) |
| **M4** | «El mes» pasa a ser el período en toda la app | Cambia `monthPayments`, la fecha quieta, `mathcheck.py`, las pruebas de 6l, Tu plan y el paso 5. Es otra versión entera. No lo recomiendo |

**[pregunta a Wilmer, 5]**, solo si la pregunta 1 queda en A o B (con C es M3 y no hay pregunta). La pregunta 5 pone M1 (A) contra M3 (B), con un antes y un después. M2 y M4 no van: cuestan más que M1 y no dan nada que M1 no dé. **M1 cambia F1, que está aprobada** (14 oct): por eso es pregunta y no va por 24 h. Recomiendo M1. Con la 3 en B, cada fila cuenta para el mes en que vence (las del mes de hoy no llevan `mes`). Lo que pesa: M1 deja la fecha verdadera (la plata salió el 30 de octubre, como decía la opción 3aB de la v7.66), R6 a no cambia y la cuenta del 1 de noviembre queda igual que si lo anotaras ese día.

**M1 escrito para el spec (propuesta):**
- **F1′ · La base del mes `M`.** Para cada deuda: su saldo de hoy más el capital de los pagos normales que cuentan para `M` **o para un mes después de `M`**. Hoy (F1, l. 1292) solo suma los de `M`. Sin pagos adelantados da lo mismo que F1. El «o después» no es un cambio de `startsWith`: se suma donde se arma la base, en `monthPayments` (`start`, :1793), `monthBase` (:2793) y `d1State` (`st`, :1778).
- **F1′ b · El fin del mes de hoy** (`monthEnd`, :2797). En **toda deuda**, la cuenta de `monthEnd` parte del saldo de hoy **más el capital de los pagos adelantados de esa deuda**: con la fila pagada, ese es el fin de mes; con la fila sin pagar, a eso se le resta lo que pide menos su interés y su póliza; sin fila, se le suma el interés. **Emulado (E8c):** E3 con la Visa de octubre sin pagar y «Sí» el 30 de octubre: con la regla de la v3 (solo las filas pagadas), «Terminás» pasa de oct. 2027 (13 meses) a sept. 2027 (12) ese mismo día. Con la de la v4 queda en oct. 2027 (13). E1 no cambia: ago. 2028 (23) con las dos (E8a). Sin esto, «Terminás» se mueve el día del adelanto (rompe F3). P1 (N3) suma los adelantados igual, pero no usa la cuenta de `monthEnd`: usa la hoja «Ya pagué» entera (versión 6).
- **Interés del pago adelantado (U2).** La hoja «Ya pagué» abierta para `M` calcula con `payInt(d, total, insLeft(d, M), M)`. En `payInt` cambian **dos** cosas:
  - `here` (los pagos de `M`, :2693) pasa a `mesDe`. En E1, el 30 de octubre: ₡871,500 × 36 ÷ 1200 = **₡26,145** de intereses, no ₡0 (**emulado**, E8a).
  - **la base** (:2692) es hoy «saldo de hoy + capital de los pagos con **fecha** desde el 1 de `M`». Pasa a «fecha desde el 1 de `M` **o** `mesDe(p) >= M`», como F1′. Sin eso, después del 1 la base de `M` sale con el saldo ya bajado por el adelanto. Se nota con un adelanto **a medias**, que deja la fila de `M` pidiendo algo más. **Emulado (E8b):** en E1, el 30 de octubre se anotan ₡30,000 para noviembre con ₡10,000 de intereses escritos a mano. El 3 de noviembre la fila pide ₡25,500 y la hoja «Ya pagué» arranca «Intereses incluidos» en **₡16,145** (₡26,145 − ₡10,000). Con la base por fecha arrancaría en **₡15,545** (₡851,500 × 3 % − ₡10,000). Con el adelanto entero (₡55,500) no hay caso: la fila de noviembre ya sale pagada y no hay «Ya pagué».
  - `insLeft` (:2690, por `monthRegular`) igual: con un préstamo con póliza y un adelanto a medias, la póliza de `M` no se vuelve a pedir.
- **El orden.** El interés de un adelanto se calcula sobre la base de `M`, que no sabe de una fila del mes de hoy de esa misma deuda que todavía no se pagó. Si esa fila se paga después, el interés del adelanto quedó calculado de más. **Emulado (E14a):** febrero, día 30, la Visa (₡60,000, vence el 28) con dos filas en la tarjeta (28 de febrero y 28 de marzo) y el Préstamo de febrero anotado el 5. Anotando primero febrero, el 1 de marzo la Visa queda en ₡0 y el Préstamo en ₡734,187. Anotando primero marzo, la Visa queda en **₡1,433** que no se deben (es el mismo número de la 4C). Por eso:
  - con la 1 A, «Sí» anota primero las filas del mes de hoy y después las del mes siguiente;
  - **[cambia una regla] (R3; versión 6, punto 2)** con la 1 B, el «Ya pagué» del mes siguiente de una deuda sale cuando **ninguna fila del mes de hoy de esa deuda está sin pagar** (la misma frase de la 4B). Una fila a medias está anotada y no alcanza. «Pagada» es el ✓ **de la fila** en «Pagos de este mes», no el ✓ de «Tus deudas» en «Tu mes»: «Pagadas 3 de 3» puede salir sin ✓ (`debtsDone`, spec 6n.4 c, l. 2486), justo en el modo covered. En código es `monthDone(d)` (:1754), que cuenta también las deudas que cubrió un pago de antes del plan (`rows.done`, :1800). **No** se escribe como «buscar la fila del mes de hoy y mirar `x.paid`»: en el modo covered la deuda no tiene fila. **Corrido en el PRO (E17):** con el pago de antes del plan de ₡80,000 el 3 de octubre, el 30 de octubre «Pagos de este mes» trae una sola fila, «Mi deuda» (quitada, pagada); la Visa y el Préstamo no tienen fila, y `monthDone` y «ninguna fila sin pagar» dan sí en las dos. Buscando la fila, su «Ya pagué» de noviembre no saldría nunca antes del 1. Las dos maneras difieren solo en una deuda sin fila y sin cubrir (en ₡0, sin pagos este mes): `monthDone` dice no, «ninguna fila sin pagar» dice sí; esa deuda no tiene fila el mes siguiente, así que da igual (**inferido** de `monthSplit`: una deuda en ₡0 no recibe nada). **Emulado (E14b):** la Visa de febrero se anota a medias (₡20,000); la de marzo, por ₡17,567, con ₡1,400 de intereses (sobre un saldo de ₡42,000); después el resto de febrero (₡25,000). La Visa queda en **₡833** que no se deben y el 1 de marzo el Préstamo pide ₡61,600 en vez de ₡62,433. Con la regla nueva (E14c: el resto de febrero primero, después marzo), la Visa de marzo lleva ₡567 de intereses y queda en ₡0.
  - Con la 4D, ninguna tarjeta sale con lo de atrás sin pagar, así que solo queda el caso de febrero (dos filas de la misma deuda en la tarjeta). Con la 4B, el candado ya lo cubre.
- **Qué no cambia:** la fecha del pago es hoy (Y11); el historial, el CSV y R6 a usan la fecha.
- **Invariante:** anotar el 30 de octubre lo de noviembre desde la pregunta deja, el 1 de noviembre, los mismos saldos, filas, «Terminás», N, horas (`hoursFloor`) y logros que anotarlo el 1 de noviembre con «Ya pagué» (salvo la fecha guardada y el campo `mes`). **Emulado (E8a), con E1:** el 30 de octubre, después: tarjeta pagada con ₡55,500, «Terminás» ago. 2028 (23), saldo ₡842,145. El 1 de noviembre: pagada, ago. 2028 (22), racha «al día» 2. Lo mismo que da el PRO anotando el 1 (**corrido**, E1; también con la v7.64).
- **Lo que queda distinto, a propósito:** un «Ya pagué» de Deudas o de Hoy sigue contando para el mes de su fecha. Solo la pregunta adelanta. Ver conflicto 6.

### N5 · Qué hace «Sí»

**[pregunta a Wilmer, 1].** Tres opciones; cada una con su costo en §3. Resumen de la cuenta:
- **A · anota todo de una vez.** Por cada fila de N3 sin pagar, lo mismo que «Ya pagué» con la hoja sin tocar: total = `x.amount`; intereses = el campo que arranca `payInt` con el mes de la fila (U2); póliza = `insLeft(d, M)` en préstamos; compras a cuotas sin intereses (`shPay`, :2665); fecha = hoy; `mes` = el mes de la fila si es después del de hoy (M1, si la pregunta 5 queda en A); las mismas guardas de `payConfirm` (:2699–2702). Primero las filas del mes de hoy, después las del siguiente (N4, «El orden»). Con la 4B, salta las filas que tienen candado, **mirado después de anotar las del mes de hoy de la tarjeta** (solo lo de atrás deja candado; E12b). Un «Deshacer» quita todo (Y12). Con la 3 en B y P1, el orden de las filas de deudas distintas no cambia los montos (**emulado**, E9: los dos órdenes dan lo mismo el 1 de noviembre). Con P2 sí los cambiaba (los ₡27,433).
- **B · abre «Pagos de {mes}».** La hoja de «Pagos de este mes» (`shMonth`, :1928) con las filas de N3, y cada «Ya pagué» abre la hoja de siempre para el mes de la fila (M1, si la pregunta 5 queda en A). La fila del mes siguiente de una deuda muestra su «Ya pagué» solo cuando ninguna fila del mes de hoy de esa deuda está sin pagar (`monthDone`: en el modo covered la deuda no tiene fila y cuenta como pagada; N4, «El orden»; con la 4B, también la de atrás). Desde el día 1 es la misma «Pagos de este mes». Ya no choca con la 3aB de la v7.66, porque la hoja recibe el mes; el choque que anotaba la v7.66 (su pregunta 4 B) era llevarte a la de hoy, que el 30 de octubre muestra octubre.
- **C · solo cierra la tarjeta.** No anota nada. El 1 de noviembre Hoy pide los pagos como siempre. Sin cuenta nueva (M3).

### N6 · El campo «Día de pago» de la bienvenida

- **Dónde:** en la pantalla «¿Cuánto te llega al mes?» (hoy paso 3 de 3, `onbStep === 4`, :1834–1836; con U6 en la v7.66, paso 3 de 4), al lado del monto, en una fila de dos campos (`.two`, como en Armá tu plan :3027). **[aprobado]** 3bA de la v7.66.
- **Rótulo:** «Día de pago» / «Payday», que ya existe (`f_payday`, :1097 y :1507; Ajustes). **[la vio, no la dijo]**: la foto 3b A de la tanda de la v7.66 lo traía (««Día de pago» es la palabra que ya usa Ajustes»).
- **El campo:** como `wDue` de Armá tu plan (`inputmode="numeric" autocomplete="off"`, :3027), con `enterkeyhint="next"`.
- **Cómo se lee lo escrito (corrido, E6):** `num()` (:2652) lee «15,5» y «15.5» como 15.5, «-5» como 5, «1e1» como 11, «1.234.567» como 1234567, «₡700,000» como 700000 y «abc», «» y «0» como 0. Lo que haría cada regla que ya existe:

| Escrito | Ajustes hoy (:3404) | Armá tu plan hoy (:2849, :2852) |
|---|---|---|
| «», «0», «abc», «0,4» | guarda 1, sin aviso (nota 5g de la revisión) | error «El día que toca pagar va del 1 al 31.» |
| «15,5» | 16 | 16 |
| «32», «45», «31,6», «1.234.567», «₡700,000» | 31, sin aviso | error |
| «-5» | 5 | 5 |
| «1e1» | 11 | 11 |
| « 7 », «07» | 7 | 7 |

- **La validación y el texto del error:** **[pregunta a Wilmer, 2]**. Ver §3. Con 2 A (o C), la regla mira el texto escrito, no `num()`: sin los espacios de los lados, solo dígitos (`/^[0-9]{1,2}$/`) y de 1 a 31. `num()` no sirve para revisar: lee «-5» como 5 y «1e1» como 11 (E6).
- **Los dos campos mal:** sale el error del monto (como ya hace la bienvenida, :1849) y el foco va al monto; al arreglarlo, sale el del día (Y20).
- **Lo que guarda:** `onbFinish` (:1852) escribe `payday: onbData.payday` en vez de `30`. Recargar en la bienvenida retoma el día: `onbDraft` (:1859) ya guarda `onbData` entero; el que lo lee al arrancar (:3709) acepta los montos `debt`, `pay` y `sal` (y aparte `hw` y `name`) y tiene que aceptar `payday` si es un entero de 1 a 31, o descartarlo (Y21). El paso al que vuelve (:3709, `onbStep = … onbData.sal>0?(onbData.hw>0?6:5):4 …`, con el paso de las horas de la v7.66) no puede pasar del ingreso si el día no sirve: la revisión del día va junto con `sal`, antes de las horas, y sin día válido vuelve al paso 4 aunque haya horas (versión 6, nota 6 de la revisión; hasta la versión 5 citaba la forma de la v7.64, `sal > 0 ? 5 : 4`).
- **Diseño (CLAUDE.md, «Diseño»):** fila de dos campos alineada abajo, nada fuera de pantalla a 390, 360 y 320 px, de día y de noche, en español y en inglés, y con la letra angosta. El error va en el `onbErr` que ya existe (:1835): un solo renglón de error a la vez.
- **«Atrás»:** vuelve con el día escrito, como con los montos.
- **Lo que cambia, y para quién:** para quien entra por la bienvenida desde la v7.67, «Hasta tu día de pago» de Hoy (:1908) y de Tu plata dicen el día real desde el primer día. **No es para todos.** Quien ya usa la app, Wilmer incluido, sigue con el día que tiene: el 30 que puso `onbFinish`, si nunca lo cambió en Ajustes. La app no sabe si ese 30 lo eligió la persona o lo puso la bienvenida. Qué se hace con esa gente es **[pregunta a Wilmer, 6]** (Y25; es la misma que la 70-Q23 del PRO). **Con el PRO el costo es plata, no solo una fecha (versión 6, punto 5):** hasta que lo cambie, quien cobra el 15 ve «hasta el 30» (spec del PRO l. 1889), «¿Ya pagaste?» le sale el 30 y, con el PRO prendido, la cajita «Por semana» divide entre los días que faltan para el 30 (`proBox` :2097, `d = daysToPayday()`): el 20 de octubre dice **₡430,000** cuando con el 15 serían **₡165,000** (2.6 veces de más); el 23, ₡614,000 contra ₡187,000 (3.3 veces); del 1 al 15 dice de menos (el 10, «Por semana» ₡227,000 en vez de «Hasta el 15» ₡650,000). **Corrido** en el PRO (E20). Recomiendo preguntarlo una vez en Hoy (6 B).

### N7 · «Tus pagos de este mes» (6l R6 a) y la fecha

- **Regla:** no cambia. Sin deudas con saldo, la parte de deudas de «Tu mes» es lo pagado (pagos normales) **con fecha** desde el último día de pago (:1809–1810). Con M1 la fecha es hoy, así que un pago adelantado anotado el 30 de octubre cuenta en el período que empezó el 30, que es el de la plata que lo pagó. Eso calza con lo que decía la opción 3aB de la v7.66 («la plata del 30 de octubre»; [la vio, no la dijo]).
- **Corrido (E4):** una tarjeta de ₡40,000, el de octubre el 15 (₡10,000) y el resto, ₡31,000, el 30 de octubre: «Tus pagos de este mes» dice ₡31,000 el 30 de octubre y el 1 de noviembre, y ₡0 el 30 de noviembre. Con M2 (fecha futura) contaría desde el 15 de noviembre.
- **Ojo: los ₡31,000 no son lo que anotaría «Sí».** La fila de noviembre de esa tarjeta sería ₡10,000 (el pago al mes; **inferido** de `monthSplit` con una sola deuda, no corrido). Con ₡10,000 la deuda sigue con saldo, y R6 a no se usa. E4 es quien paga todo el 30 de octubre: con la pregunta 1 en B, cambiando el monto a ₡31,000 en la hoja «Ya pagué» de noviembre.
- **`dataSig`** (:1614): el pago adelantado entra en `S.payments` como cualquier pago. La marca de N2 queda fuera de `S`, así que contestar la pregunta no cambia `dataSig` y no se pierde un borrador pausado de Armá tu plan (`wizOpen`, :2832). Con la marca dentro de `S` (C23 B de la v7.66) sí se perdería.

---

## 2. Las convenciones

| # | Convención | Viene de | Estado |
|---|---|---|---|
| Y1 | «¿Ya pagaste?» va en su propia versión, la v7.67, después de la v7.66; sale de la v7.66 | 3aB de la v7.66 | **[aprobado]** 20 oct, 01:56:57Z, «3aB» (A079), con el costo de la opción: «sale de la v7.66 y va en una versión propia». El orden lo puso Wilmer el 20 oct, 03:04Z, «PRO primero» (A080): va después de la v7.70 PRO y sale de la beta si no da el tiempo |
| Y2 | Pregunta por los pagos del mes que empieza | C18 | **[aprobado]** misma respuesta: la 3aB de la v7.66 = el mes que empieza. La frase «el pago del 15 de noviembre, el que pagás con la plata del 30 de octubre» es el texto de la opción B de aquella página, no la escribió Wilmer: **[la vio, no la dijo]**. Con la 3 en B, Y2 pasa a «lo que vence hasta tu próximo día de pago» |
| Y3 | Por cuáles pagos pregunta con días de pago que no son a fin de mes (N1) | 3aB de la v7.66 | **[pregunta a Wilmer, 3]**. A: el mes que empieza (la primera mitad) · B: lo que vence hasta el próximo día de pago (la segunda mitad). Recomiendo B |
| Y4 | Sale el día que te pagan o la primera vez que abrís la app después, una vez por período | C16 | **[aprobado]** 13 oct, 12:20 p. m., kanban `dis-yapagaste-dia`: **A**, sin nota. Lo que dice la opción A en el libro (fila BETA-YAPAGASTE: «pregunta el día que te pagan, una sola pregunta con los pagos de ese mes; sale al abrir la app ese día o después») es el texto de la tarjeta, **no son palabras de Wilmer**. Palabras suyas: 6 oct, «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste» (`docs/ESTADO.md:146` de `claude/investigacion-finerd`, citado en C16 de la v7.66) |
| Y5 | La marca de «ya contestó» es el mes que empieza (`AAAA-MM`), va fuera de `S` (`KEY+'.yaPagaste'`), se guarda **al contestar** y «Borrar todo» la borra. La tarjeta sale si el mes que empieza es **posterior** a la marca, o no hay marca | C23 | **[24 h]**. Lo de fuera de `S`, por teléfono y «Borrar todo» ya fue la nota 8 de la tanda del 19 oct, sin objeción. Lo nuevo: la marca es el mes y no la fecha del día de pago, y se guarda al contestar (recargar sin contestar la vuelve a mostrar). «Posterior», no «no es»: con «no es», 13,308 de 84,630 corridas del modelo preguntan un mes dos veces al cambiar el día (N2). **Con la 3 en B** la marca es otra: la fecha del próximo día de pago (`localISO(paydays().next)`); la tarjeta sale si esa fecha es anterior al `next` de hoy **o no hay marca** (S5), con lo que vence en la ventana (N1, regla B). Así tampoco repite al cambiar el día (contestó el 30 oct con día 30, marca 30 nov; el 2 nov pone día 15: `next` = 15 nov, no sale; el 15 nov sale solo con lo que vence del 30 nov al 14 dic). Modelo (E5d): 0 huecos y 0 encimadas abriendo la app todos los días |
| Y6 | No sale sin deudas con saldo ni con todas las filas de la tarjeta pagadas | C19 | **[24 h]**, nota 7 de la tanda del 19 oct, sin objeción |
| Y7 | Qué hace la tarjeta si algo quedó atrás, sin anotar (N3) | nuevo | **[pregunta a Wilmer, 4]**. A: sale igual, contando que lo de atrás no se paga · B: sale igual, con candado por deuda · C: sale igual, contando que sí (P1) · D: espera a que lo de atrás esté anotado. Con la 3 en B, «quedó atrás» es lo del mes de hoy sin anotar que venció antes de la ventana; con la 3 en A, todo lo del mes de hoy sin anotar. **Recomiendo D**, por poco (con la 1 en C, A; con la 3 en A, lo mismo). La B es nueva en la versión 5 **[cambia una regla]** |
| Y8 | Sin nada atrás, las filas del mes siguiente antes del día 1 son lo que «Pagos de este mes» pedirá el día 1 si anotás lo del mes de hoy que trae la tarjeta (P1; con el mes de hoy pagado, P1 = P2); desde el día 1, las filas sin pagar de «Pagos de este mes». Con algo atrás, sigue a la pregunta 4 | C17 | **[24 h]** (cuenta), en la parte sin nada atrás. Con la 3 en B, P1 y no P2. **[cambia una regla]** P1 sin el atajo de `monthEnd` y como la hoja «Ya pagué» entera: su campo de intereses con el tope, el capital que no pasa del saldo, la deuda sin fila con su saldo de hoy y el pago al mes redondeado (R1; versión 6, punto 1). Reemplaza a C17 de la v7.66 (inferido, «las filas sin pagar de «Pagos de este mes»»), que con la 3aB de la v7.66 ya no sirve. Es la «cuenta nueva» que esa 3aB pidió revisar |
| Y9 | A qué mes cuenta un pago anotado desde la pregunta para el mes siguiente | nuevo | **[pregunta a Wilmer, 5]**, solo con la pregunta 1 en A o B; con C es M3 y no se pregunta. A: M1 (campo `mes`, fecha de hoy) · B: M3 (como hoy). **A cambia F1, aprobada el 14 oct** (spec l. 1292; aprobación l. 1275): no va por 24 h. Recomiendo A (N4) |
| Y10 | Qué hace «Sí» | C20 | **[pregunta a Wilmer, 1]** |
| Y11 | La fecha del pago que anota la pregunta es hoy. Solo con 1 A o 1 B | C21 | **[24 h]** A: hoy · B: el día que vence. **Recomiendo A:** B es M2 (fecha que no pasó todavía). La página del 19 oct dijo que este detalle venía con la pregunta de «Sí» |
| Y12 | Con 1 A, un «Deshacer» quita todo lo que anotó «Sí»; con 1 B, «Deshacer el último pago» como ya hace la app (:3609) | C22 | **[24 h]** A: uno solo · B: uno por uno. **Recomiendo A** (con 1 A): quien tocó «Sí» por error espera volver a como estaba. Mismo aviso que Y11 |
| Y13 | La tarjeta tiene dos botones: «Sí» y «Todavía no». Los dos guardan la marca | nuevo | **[pregunta a Wilmer, 1]** (son textos nuevos y van en las opciones). «Ahora no» (`name_later`) ya existe, pero no contesta «¿Ya pagaste?» |
| Y14 | La tarjeta va donde las de instalar y de copia (`.nudge`, debajo de la tarjeta grande de Hoy) y sale sola: si sale, las otras esperan a que la contestés | nuevo | **[24 h]** A: sola, primero · B: las dos a la vez. **Recomiendo A:** una tarjeta a la vez es lo que ya hace `nudgeCard` (:2356). La foto 3a B de la tanda de la v7.66 la puso en ese lugar |
| Y15 | No sale en la bienvenida, Armá tu plan, el recorrido ni con datos de ejemplo; tampoco en el período en que terminaste la bienvenida (`onbFinish` guarda la marca, calculada **después** de `S.payday = onbData.payday`; con el 30 viejo, quien cobra el 15 y termina el 20 de octubre vería la tarjeta ese mismo día: nota 2 de la revisión, **inferido**) | nuevo | **[24 h]** A: así · B: sí en el período de la bienvenida. **Recomiendo A:** acabás de anotar tus datos; preguntarte «¿ya pagaste?» al entrar es ruido. Costo: quien termina la bienvenida el 30 de octubre con día 30 no ve la pregunta hasta el 30 de noviembre |
| Y16 | Sin plan armado sale igual, con la deuda de la bienvenida | nuevo | **[24 h]** A: sale · B: solo con el plan armado. **Recomiendo A:** mucha gente de la beta puede no armar el plan; esa deuda es todo lo que la app sabe |
| Y17 | La bienvenida pregunta el día de pago en la pantalla del ingreso, al lado del monto, no en un paso nuevo | C24 | **[aprobado]** 20 oct, «3bA» de la v7.66 (sus palabras son solo esas). Lo de «al lado del monto» es el texto de la página, **no son palabras de Wilmer**: «Esto agrega un campo «Día de pago» al lado del monto, en la misma pantalla (no es un paso nuevo). Es texto nuevo, en español y en inglés» |
| Y18 | El rótulo es «Día de pago» / «Payday» (`f_payday`, ya existe) | nuevo | **[la vio, no la dijo]**: estaba en las fotos 3b A de la tanda de la v7.66 |
| Y19 | Cómo se valida el día y qué dice el error | nuevo | **[pregunta a Wilmer, 2]** |
| Y20 | Con el monto y el día mal, sale primero el error del monto; después el del día; el aviso del salario (`ob_warn_pay`, «¿seguro?», una vez) va al final (versión 6, nota 7 de la revisión: el error del día no deja seguir, el aviso sí) | nuevo | **[24 h]** A: el del monto primero · B: los dos juntos (dos renglones). **Recomiendo A:** el lugar del error (`onbErr`) es uno y la foto 3b A de la v7.66 ya lo mostraba así |
| Y21 | Recargar en la bienvenida retoma el día escrito; un día raro en el borrador se descarta y la bienvenida vuelve a la pantalla del ingreso | nuevo | **[24 h]** (no se ve, salvo al recargar). Sigue la regla de R7-04 (v7.51): montos finitos, paso acotado a lo ya respondido |
| Y22 | «Tus pagos de este mes» (R6 a) sigue contando por la fecha del pago | 6l R6 a | **[24 h]**. Con M1 calza con la 3aB de la v7.66 (N7). Ver conflicto 5 |
| Y23 | Ajustes (`setSave`, :3404) y la hoja del ingreso (`ingSave`, :3394; nota 5 de la revisión) guardan el día como hoy («0» guarda 1 sin aviso; nota 5g) | nuevo | **[24 h]** A: Ajustes sin cambios en esta versión · B: Ajustes da el mismo error que la bienvenida. **Recomiendo A:** no es lo que pidió la 3bA de la v7.66 y Ajustes tiene sus propias pruebas. Costo: la bienvenida y Ajustes leen distinto el mismo campo (conflicto 8). La hoja del ingreso de la v7.66 (C13, cajita «Día de pago» con «Cambiar») es el lugar natural para igualarlos |
| Y24 | El día de cada fila es el del mes de la fila: una deuda del 31 dice 30 en una fila de noviembre | nuevo | **[24 h]**, como `dueThisMonth` ya hace para el mes de hoy (spec 6l S 2) |
| Y25 | Qué pasa con quien ya usa la app y tiene el 30 que guardó `onbFinish` (la app no sabe si lo eligió) | nuevo | **[pregunta a Wilmer, 6]** (versión 6, punto 5; es la misma que la 70-Q23 del PRO, spec del PRO 6q.10, l. 3090: una sola pregunta para las dos). A: no tocar y avisar · B: preguntarlo una vez en Hoy («¿Te pagan el 30?») · C: preguntarlo al prender el PRO. **Recomiendo B.** Costo de A: con el PRO prendido, «Por semana» da hasta 3.3 veces de más (₡430,000 contra ₡165,000 el 20 oct; E20, **corrido**) y de menos del 1 al 15; «¿Ya pagaste?» sale el 30. La beta todavía no empieza (spec del PRO l. 2195). No sé qué día cobra Wilmer (no está en el repo) |
| Y26 | Los logros de un pago anotado desde la pregunta van por la fecha del pago, que es la de hoy (Y11), como la app ya cuenta los logros: anotado el 30 de octubre no gana «Madrugador» («Pagaste antes del día 5», `s_early` :3141); anotado el 1 de noviembre, sí | nuevo | **[24 h]** A: por la fecha del pago · B: un pago adelantado gana «Madrugador». **Recomiendo A:** es nuevo; lo dejo por la fecha para no tocar los logros. B se ve en Progreso: si Wilmer lo quiere, es decisión suya y es un cambio aparte. K4 deja fuera los tres logros sorpresa que leen la fecha |
| Y27 | Lo que venció en un mes que ya terminó y no se anotó no sale en la tarjeta ni en Hoy: la app no lleva atrasos (conflicto 9). Con la 3 en B, las filas de un mes anterior al de hoy no salen aunque su día caiga en la ventana | nuevo (versión 4) | **[24 h]** A: así · B: la tarjeta trae también lo del mes pasado que no se anotó. **Recomiendo A:** es lo que ya hace la app desde el día 1 de cada mes; B es llevar atrasos, que es otra versión. Costo: con el día 30, quien abre la app por primera vez en el período el 3 de noviembre nunca ve la pregunta por lo que vencía el 30 o el 31 de octubre (N1) |

**Cuenta:** 27 convenciones. 4 aprobadas (Y1, Y2, Y4, Y17; en Y2, la frase de «la plata del 30» es «la vio, no la dijo»); 1 «la vio, no la dijo» (Y18); 7 en la tanda (Y10, Y13 = pregunta 1; Y19 = pregunta 2; Y3 = pregunta 3; Y7 = pregunta 4; Y9 = pregunta 5, solo con 1 A o 1 B; Y25 = pregunta 6, desde la versión 6); 15 por la regla de 24 h (Y5, Y6, Y8, Y11, Y12, Y14, Y15, Y16, Y20, Y21, Y22, Y23, Y24, Y26, Y27).

---

## 3. La tanda de preguntas (una, con seis partes; la 5 solo si en la 1 elegís A o B)

**Tu 3aB de la v7.66 queda; estas son otras preguntas.** Se llaman 1 a 6 para no confundirlas con las de la v7.66.

**Todo lo recomendado: 1B 2A 3B 4D 5A 6B**

**Las fotos (versión 6, punto 6)** están en `/mnt/project-files/app/v767/fotos-v6/`. Son de una copia del PRO (`proto/v770` @ `8c7d826`; la original no se toca), con Playwright, reloj fijo y hora de Costa Rica, a 390 y a 440×956, de día y de noche, en español; las de 320, en inglés donde se dice. Nombre: `{foto}-{390|440}-{dia|noche}.png`, y a 320 `{foto}-320-{dia|noche}-en.png`. Son 100, sin errores de consola (`fotos.json` y `fotos2.json`; los scripts `fotos.py` y `fotos2.py`, en la misma carpeta). Arriba, la banda azul dice qué es: «Maqueta» (la tarjeta, la hoja de noviembre o el campo no existen y se arman con las clases de la app), «Copia que imita la A» (M1, como E8) o «Pantalla del PRO tal cual». Los montos salen de la app (`monthPayments` y P1 de la versión 6).
- **Las cajitas (propuesta de forma; Wilmer no la vio).** La tarjeta lleva una cajita por fila (`cajita()`, :1902, como las de Hoy y «Tu mes»): arriba la deuda, en grande el monto, abajo el día con `date_dm` («5 de noviembre», ya existe). Encima, el título; debajo, «Sí» y «Todavía no». Con eso **no hace falta** el texto nuevo «toca pagar el {day} de {month}» de la 3 B. La fila con candado es la cajita sin monto («—») y abajo «Primero anotá {month}.» / «Log {month} first.», más corto que el de la versión 5. A 320 las cajitas van una debajo de la otra (4B-3).
- **Lo que no va en cajitas, y por qué:** la hoja de noviembre (1B-2) es «Pagos de este mes» de siempre, con sus filas; la hoja «Ya pagué» (1B-3) es la del PRO, que ya trae sus cajitas («Bajó la deuda», «Horas a casa»); «Día de pago» (2A, 2B, 2C) es un campo en la fila de dos campos; «¿Te pagan el 30?» (6B-1) es una pregunta con dos botones, sin números.
- **Sin foto:** 1A-2 (el aviso de «Listo» con «Deshacer»: la app no tiene un aviso con botón y el texto no está escrito). 1A-1, 1C-1 y 3-0 son la tarjeta de 1B-1. 4A-2 y 4D-2 son la 4B-2.
- **No comprobado en iPhone** ni con la letra angosta.

Lo que lee Wilmer va primero en cada pregunta. Debajo de cada una, una nota **«Para App»** con los nombres de código, los casos y de dónde sale cada número. Esa nota no va en la página.

### Pregunta 1 · ¿Qué hace «Sí»?

El 30 de octubre te pagan y la app pregunta por lo de noviembre. Tocás «Sí».
Si la 3 queda en B, el título de la tarjeta y la hoja de B dicen «lo que vence hasta el {date}» en vez del mes, y cada pago cuenta para el mes en que vence.

**Textos nuevos de la tarjeta (las tres opciones los usan):**
- «¿Ya pagaste lo de {month}?» / «Did you pay your {month} payments?»
- Cada fila: nombre, monto y «toca pagar el {day}» (ese ya existe).
- «Sí» / «Yes».
- «Todavía no» / «Not yet».

**A · La app anota todo de una vez.** Anota cada pago con su monto, con la fecha de hoy, y cuentan para noviembre. Sale «Listo: anotados los pagos de {month}.» / «Done: your {month} payments are logged.» con «Deshacer», que quita todo.
- *Costo:* cambia tus datos sin que veas cada monto. Si pagaste solo uno de los dos, anota los dos. A qué mes cuenta lo que anota, y lo que eso cambia, es la pregunta 5. Un texto nuevo más. **En la 4 te deja D o B:** con la 4A o la 4C, si algo quedó atrás y lo anotás después de «Sí», la app guarda montos que no cuadran (con la A, ₡28,000 anotados como intereses en un caso y ₡39,000 en otro; con la C, la Visa con ₡1,433 de más, o a medias por ₡27,433).
- *Foto 1A-1 = 1B-1* (`1B-1-*.png`): Hoy, 30 oct, día 30, octubre ya pagado. Arriba, «Todo lo de este mes está pagado»; abajo, la tarjeta «¿Ya pagaste lo que vence hasta el 29 de noviembre?» (el título de la 3 B) con dos cajitas por día de vencimiento: Préstamo ₡35,000 · 5 de noviembre y Visa ₡45,000 · 15 de noviembre; «Sí» y «Todavía no».
- *Foto 1A-2:* después de «Sí»: el aviso con «Deshacer». **Sin foto** (no existe un aviso con botón).
- *Foto 1A-3* (`1A-3-*.png`, copia que imita la 5A): Hoy el 1 de noviembre: «Todo lo de este mes está pagado», ₡80,000 en total.

**B · La app abre «Pagos de noviembre».** Ves las filas de noviembre y anotás cada una con «Ya pagué», como ya se hace en «Pagos de este mes». Si una deuda tiene algo de este mes sin pagar en la misma hoja, su pago de noviembre se anota después de ese. Desde el 1, es «Pagos de este mes». Texto nuevo: «Pagos de {month}» / «{month} payments».
- *Costo:* un toque más por pago. La hoja «Pagos de este mes» aprende a mostrar otro mes. A qué mes cuenta lo que anotás, igual que en A, es la pregunta 5. Con B también recomiendo D en la 4: ver el monto no evita el caso malo de la 4A.
- *Foto 1B-1* (`1B-1-*.png`): la misma tarjeta.
- *Foto 1B-2* (`1B-2-*.png`, maqueta): después de «Sí»: la hoja «Pagos de noviembre», con las filas de siempre (Préstamo ₡35,000 y Visa ₡45,000, «Por pagar»), la Visa elegida y «Ya pagué».
- *Foto 1B-3* (`1B-3-*.png`, copia que imita la 5A con el mes de la fila en las cuatro llamadas de `shPay`): la hoja «Ya pagué» de la Visa: ₡45,000, «Bajó la deuda ₡42,367» y «Intereses ₡2,633 · 30 de octubre de 2026» (el interés de noviembre).

**C · La tarjeta solo se cierra.** «Sí» y «Todavía no» hacen lo mismo: la tarjeta se va hasta tu próximo día de pago. El 1 de noviembre Hoy te pide los pagos como siempre.
- *Costo:* si ya pagaste y decís «Sí», el 1 de noviembre la app igual te pide ese pago y lo anotás otra vez. La respuesta no cambia nada. Sin cuenta nueva.
- *Foto 1C-1 = 1B-1.*
- *Foto 1C-2* (`1C-2-*.png`, el PRO tal cual): Hoy el 1 de noviembre: «Tu próximo pago · ₡35,000 · Préstamo» con «Ya pagué».

**Recomiendo B.** *Por qué:* ves cada monto antes de anotarlo, anotás solo lo que pagaste y la hoja es la que ya conocés. A es más rápida, pero anota montos que no viste. C no cuesta nada, pero «Sí» no hace nada y la app te vuelve a pedir lo que dijiste que pagaste.
**Ojo con las tres:** el día de pago casi nadie ha pagado todavía lo del 15 de noviembre (no lo he visto en personas). Con A y B muchos van a tocar «Todavía no», y la pregunta sirve más de recordatorio que para anotar.

**Para App** (no va en la página):
- Convenciones: Y10 y Y13; trae Y11 y Y12. Con A o B sigue la pregunta 5 (Y9). Cuenta en N5 y K5.
- «toca pagar el {day}» es `due_day`. Con la 3 en B la fila lleva mes: ver la nota de la pregunta 3.
- Fotos 1A y 1B: los montos son de E2 (**corrido**). Los ₡28,000 son de E8c y E12, los ₡39,000 de E11b, los ₡1,433 de E8e y los ₡27,433 de E8d (**emulado**).
- «El orden» con la 1 B (pagada, no anotada; R3) está en N4. «Ojo con las tres» es **inferido**.

### Pregunta 2 · El día de pago en la bienvenida

En la pantalla del ingreso, al lado del monto, está «Día de pago». ¿Qué pasa si escribís algo que no es un día? Hoy Ajustes acomoda lo que escribís, sin avisar: vacío o «0» guarda 1, «45» guarda 31 y «1e1» guarda 11.

**A · Hay que escribir un día entero, del 1 al 31.** Se aceptan solo números enteros; los espacios de los lados no cuentan y «07» es 7. La app mira lo que escribiste tal cual; no lo acomoda antes de revisarlo (si lo acomodara, «-5» pasaría como 5). Vacío, «0», «45», «15,5», «-5», «1e1» o letras: no avanza y dice «Poné un día del 1 al 31.» / «Enter a day from 1 to 31.» (como «Poné un monto mayor que cero.»).
- *Por qué un texto nuevo:* ya existe «El día que toca pagar va del 1 al 31.», en Armá tu plan. Habla del día en que vos le pagás a una deuda. Aquí es el día en que te pagan a vos, al lado de «lo que te llega al mes»: ese texto confunde. Si preferís no sumar un texto, decí «2A con el de Armá tu plan».
- *Costo:* un campo obligatorio más en la bienvenida. Unas 21 pruebas que recorren la bienvenida se ponen al día en el mismo cambio. Armá tu plan y Ajustes siguen leyendo distinto: «15,5» da 16 y «1e1» da 11 en los dos; «0» da error en Armá tu plan y guarda 1 en Ajustes.
- *Foto 2A-1* (`2A-1-*.png`, maqueta, a 390 y 440): «Monto» y «Día de pago» en una fila; el día en «0» y debajo «Poné un día del 1 al 31.».
- *Foto 2A-2* (`2A-2-320-*-en.png`): lo mismo en inglés, a 320 («Enter a day from 1 to 31.» en un renglón).

**B · Sin error: la app lo acomoda sola.** Vacío deja el 30; «0» guarda 1; «45» guarda 31; «1e1» guarda 11. Sin texto nuevo. No es igual a Ajustes: allá, el campo vacío guarda 1.
- *Costo:* quien no lo llena queda con el 30, y la pregunta y «Hasta tu día de pago» le llegan el día que no es. «0», «45» o «1e1» guardan un día que la persona no escribió, sin que lo sepa.
- *Foto 2B-1* (`2B-1-*.png`, maqueta): el día en «0», sin error. (Lo de después, Hoy con «hasta el 1», no tiene foto.)

**C · Se puede dejar vacío (queda el 30); lo escrito mal da el error de A.**
- *Costo:* el mismo de B para quien no lo llena; el texto nuevo de A.
- *Foto 2C-1* (`2C-1-*.png`, maqueta): el día en «45» con el error. (El día vacío que avanza no tiene foto.)

**Recomiendo A.** *Por qué:* lo que elegiste en la v7.66 (3bA) es para tener el día real; un campo que se puede saltar deja a muchos con el 30. El error se parece al del monto.

**Nota (no es parte de la pregunta):** esto cambia solo para quien entra por la bienvenida desde la v7.67. Quien ya usa la app, vos incluido, sigue con el día que tiene: el 30 que puso la bienvenida, si nunca lo cambiaste en Ajustes. Si no cobrás el 30, revisalo ahí. Qué hacer con eso es la pregunta 6.

**Para App** (no va en la página):
- Convención Y19; la nota lleva a la pregunta 6 (Y25). Cuenta en N6 y comprobaciones en K7.
- Lo que hace Ajustes hoy, y lo de «15,5» y «1e1», es de E6 (**corrido**; `num()` :2652, Ajustes :3404, Armá tu plan :2849 y :2852).
- El texto de Armá tu plan es `wz_err_due` (:878). Las 21 pruebas están en K9.
- Con A o C, la regla mira el texto escrito (`/^[0-9]{1,2}$/` sin los espacios de los lados, de 1 a 31), no `num()`.

### Pregunta 3 · ¿Por cuáles pagos?

Si te pagan otro día, no el 30, ¿por cuáles pagos pregunta la tarjeta?

La opción B que elegiste en la v7.66 (la 3aB) decía dos cosas: «el mes que empieza» y «el que pagás con la plata del 30 de octubre». Con el día 30 son lo mismo. Con el día 15 se separan, y hay que elegir una. Es lo que quedó abierto el 13 oct en el libro de Diseño, después de que preguntaste «el o10 debería de preguntar cuando te pagan?»: ¿pregunta el día que le pagan o el día que vence cada deuda?

Ejemplo de las fotos 3A y 3B: te pagan el 15. El préstamo vence el 10 y la Visa el 20. El préstamo de octubre ya está anotado; la Visa del 20 de octubre, todavía no (todavía no vence). Hoy es 15 de octubre.

**A · El mes que empieza.** El 15 de octubre pregunta por todo noviembre: el préstamo del 10 y la Visa del 20 de noviembre. Título: «¿Ya pagaste lo de {month}?» (el de la pregunta 1).
- *Cumple* «el mes que empieza». *Rompe* «el que pagás con la plata de hoy»: la Visa del 20 de noviembre la pagás con la plata del 15 de noviembre. Y la del 20 de octubre, que pagás con la plata de hoy, nunca se pregunta el día de pago: se preguntó el 15 de setiembre, con lo de octubre.
- *Costo:* pregunta por un pago 36 días antes de que venza; casi siempre vas a decir «Todavía no». Y con el día 15, la Visa del 20 de octubre está sin anotar el día de pago **todos los meses**, aunque no se te olvidó nada: la pregunta 4 pesa todos los meses. Con la 4D, a quien cobra el 15 la tarjeta no le sale nunca el día de pago (sale cuando anota la Visa, el 20). Con la 4A, si usa «Sí» y paga la Visa el 20, quedan ₡26,000 anotados como intereses que no existieron, cada mes que lo hace. Con la 4C, la Visa queda con ₡1,433 que no debe.
- *Foto 3A-1* (`3A-1-*.png`, maqueta): Hoy, 15 oct, día de pago 15. Arriba, «Tu próximo pago · ₡45,000 · Visa» con «Ya pagué» (la de octubre). Abajo, la tarjeta: «¿Ya pagaste lo de noviembre?», cajitas Préstamo ₡35,000 · 10 de noviembre y Visa ₡45,000 · 20 de noviembre.

**B · Lo que vence hasta tu próximo día de pago.** El día que te pagan, la tarjeta pregunta por cada pago que vence desde ese día hasta el día antes del próximo pago. El 15 de octubre: la Visa del 20 de octubre y el préstamo del 10 de noviembre. Si después de contestar cambiás el día de pago en Ajustes, no te vuelve a preguntar lo que ya contestaste.
- *Cumple* «el que pagás con la plata de hoy». *Rompe* «el mes que empieza»: mezcla octubre y noviembre en la misma tarjeta.
- *Lo de noviembre cuenta con lo de octubre:* el monto del préstamo de noviembre se calcula contando que pagás la Visa de octubre que trae la misma tarjeta. Así da lo mismo en qué orden anotás, y el 1 de noviembre la app pide lo mismo que dijo la tarjeta.
- *Costo:* el título deja de ser un mes, y es texto nuevo: «¿Ya pagaste lo que vence hasta el {date}?» / «Did you pay what's due by {date}?», con {date} = el día antes del próximo pago (14 de noviembre). Cada fila dice el día y el mes. Con las cajitas (versión 6) va en la línea chica con `date_dm` («20 de octubre», ya existe), sin texto nuevo; en filas de texto haría falta «toca pagar el {day} de {month}» / «due on {month} {day}», porque pegarle el mes al texto de hoy sería armar la frase con pedazos. Más cuenta y más pruebas. En febrero, si te pagan del 29 al 31 y una deuda vence del 28 al 30, esa deuda puede no salir un mes y salir dos veces el siguiente (pasa en muy pocos casos: 54 de 35,526 combinaciones de día de pago, día de la deuda y mes). Si abrís la app por primera vez en el período después del día 1, lo del mes anterior que no anotaste no sale.
- *Foto 3B-1* (`3B-1-*.png`, maqueta): el mismo día. Arriba igual (la Visa de octubre). Abajo: «¿Ya pagaste lo que vence hasta el 14 de noviembre?», cajitas Visa ₡45,000 · 20 de octubre y Préstamo ₡35,000 · 10 de noviembre. La Visa de octubre sale arriba y en la tarjeta: es el mismo pago, con el mismo monto. Más abajo, la cajita «Hasta tu día de pago» dice «hasta el 15»: dos días en la misma pantalla (nota 8 de la revisión de la v5). Si molesta, el título puede decir «lo que vence antes del {date}» con el día de pago (15 de noviembre); propuesta, sin revisar.

**Las dos, con el día 30 (el que tiene hoy todo el que entró por la bienvenida):**
- *Foto 3-0 = 1B-1:* Hoy, 30 oct, día de pago 30, octubre pagado. A y B dan lo mismo: Préstamo ₡35,000 (toca pagar el 5) y Visa ₡45,000 (toca pagar el 15). Solo cambian con una deuda que vence el 30 o el 31.

**Recomiendo B.** *Por qué:* es la que sirve para lo que pediste: preguntar por lo que pagás con la plata que te acaba de llegar. Con A, a quien cobra el 15 la app le pregunta por pagos que todavía no tocan, nunca le pregunta el día de pago por el que sí toca, y la pregunta 4 le pesa todos los meses. *Lo que cuesta B:* dos textos nuevos (el título y la fila con el mes), más cuenta y más pruebas. Con el día 30, casi nada cambia.

**Para App** (no va en la página):
- Convención Y3. Reglas en N1 (A: `mesQueEmpieza()`; B: la ventana) y N2; comprobaciones en K1 y K2.
- Montos de las fotos 3A y 3B: E7 (**corrido**); foto 3-0: E2 (**corrido**). Con el día 15: los ₡1,433 y los ₡28,000 guardados como intereses son de E9c (**emulado**); los ₡26,000 son a mano (₡28,000 − ₡2,000).
- «Lo de noviembre cuenta con lo de octubre» es P1 (N3, Y8), sin el atajo de `monthEnd` y con la hoja «Ya pagué» entera (R1; versión 6, punto 1).
- La fila de B no puede usar `due_day` («toca pagar el {day}» / «due on the {day}»): solo recibe `ordDay(dueThisMonth(d))`, el día sin mes, en sus tres usos (:1952, :1999, :2001). Meterle el mes rompe la regla 7. Hace falta `dueIn(d, M)` (Y24).
- Febrero: modelo E5c (27 pares sin vencimiento y 27 con dos). La primera apertura después del día 1: Y27 y E5d.

### Pregunta 4 · ¿Y si algo quedó atrás?

Te pagan, y un pago de este mes que ya venció **no está anotado**. ¿Qué hace la tarjeta?

Para la app, «quedó atrás» quiere decir «no lo anotaste». No sabe si lo pagaste. Si lo pagaste a tiempo y no lo anotaste, para la app quedó atrás igual. Con la 3 en B, lo que vence después de tu día de pago no cuenta: va en la tarjeta. Con la 3 en A, cuenta todo lo de este mes que falta (con el día 15, eso es todos los meses: ver 3A).

Ejemplo: te pagan el 30. Visa de ₡60,000 que vence el 15, Préstamo que vence el 5. El préstamo de octubre ya está anotado; la Visa de octubre (₡45,000), todavía no. Hoy es 30 de octubre.

**A · Sale igual, contando que lo de atrás no se paga.** Préstamo ₡35,000 y Visa ₡45,000. Es lo que la app te va a pedir el 1 si no anotás la Visa de octubre.
- *Costo:* la Visa sale dos veces: arriba la de octubre, en la tarjeta la de noviembre. Si después anotás la de octubre, lo de noviembre cambia a Préstamo ₡62,433 y Visa ₡17,567. Y si antes tocaste «Sí» con la 1 en A, la app ya anotó ₡35,000 y ₡45,000 para noviembre. Cuando anotás la Visa de octubre, la Visa ya solo debía ₡17,000: la app baja eso y guarda **₡28,000 como intereses**. El 1 de noviembre todo sale pagado, pero ₡26,000 que pagaste quedan anotados como intereses que no existieron: no bajan ninguna deuda ni cuentan como horas. Y el préstamo recibe ₡35,000 en vez de ₡62,433. Puede ser casi todo el pago: en otro caso (una tienda de ₡50,000 que quedó atrás, con el día 15), de un pago de ₡45,000 quedan ₡39,000 como intereses. Con la 1 en B pasa igual si anotás la Visa de noviembre por ₡45,000; con la 1 en C no pasa.
- *Foto 4A-1* (`4A-1-*.png`, maqueta): Hoy, 30 oct. Arriba, «Tu próximo pago · ₡45,000 · Visa» (la de octubre) con «Ya pagué»; abajo, la tarjeta con Préstamo ₡35,000 y Visa ₡45,000.
- *Foto 4A-2 = 4B-2:* la misma pantalla después de anotar la Visa de octubre: la tarjeta dice Préstamo ₡62,433 y Visa ₡17,567.

**B · Sale igual, con candado.** La tarjeta sale el día de pago. La Visa de noviembre tiene candado: no se puede anotar hasta que anotés la de octubre. En su cajita no hay monto («—»); dice «Primero anotá octubre.» / «Log October first.» El Préstamo de noviembre sí se puede anotar: ₡35,000.
- Cuando anotás la Visa de octubre, el candado se quita y la Visa de noviembre dice ₡17,567. Si todavía no anotaste el Préstamo de noviembre, ahora dice ₡62,433. Si ya lo anotaste por ₡35,000, el 1 de noviembre te pide ₡27,433 más: es cierto, porque la Visa ya casi no necesita y el plan le pasa eso al Préstamo. Ningún número malo queda en tus datos.
- Si contestás la tarjeta antes de anotar la Visa de octubre, la de noviembre se anota desde el 1, en «Pagos de este mes», con «Ya pagué», como siempre. Da lo mismo: Visa en ₡0 y el plan termina en oct. 2027.
- *Costo:* una regla más y un texto nuevo. Los montos de la tarjeta cambian cuando anotás lo de atrás. Si ya anotaste otro pago de noviembre, el 1 te pide un poco más por él. Con la 1 en A, «Sí» anota primero lo de octubre que está en la tarjeta y solo deja sin anotar la fila de una deuda que tiene algo de octubre atrás; el aviso de «Listo» tiene que decirlo (otro texto). Con la 3 en A y el día 15, la Visa de noviembre tiene candado todos los meses hasta que pagás la de octubre, el 20.
- *Foto 4B-1* (`4B-1-*.png`, maqueta): Hoy, 30 oct. Arriba, la Visa de octubre con «Ya pagué». Abajo, la tarjeta: Préstamo ₡35,000 · 5 de noviembre y Visa «—» con «Primero anotá octubre.»
- *Foto 4B-2* (`4B-2-*.png`, maqueta; sirve para 4A-2 y 4D-2): después de anotar la Visa de octubre: la tarjeta con Préstamo ₡62,433 y Visa ₡17,567.
- *Foto 4B-3* (`4B-3-320-*-en.png`): a 320 px, en inglés; las cajitas una debajo de la otra y «Log October first.» en un renglón.

**C · Sale igual, contando que lo de atrás se paga.** Préstamo ₡62,433 y Visa ₡17,567.
- *Costo:* al revés que A. Si la Visa de octubre no se anota nunca, el 1 de noviembre la app pide Préstamo ₡35,000 y Visa ₡45,000, no lo que dijo la tarjeta. Con «Sí» en la 1 A, la Visa queda a medias por ₡27,433. Y si anotás la Visa de octubre después de «Sí», la Visa queda con ₡1,433 que no debés, y el 1 de noviembre te los pide.
- *Foto 4C-1* (`4C-1-*.png`, maqueta): Hoy, 30 oct. Arriba, la Visa de octubre; abajo, la tarjeta con Préstamo ₡62,433 y Visa ₡17,567.

**D · Espera a que anotes lo que quedó atrás.** El 30 de octubre no sale. Cuando anotás la Visa de octubre (ese día o después), sale con Préstamo ₡62,433 y Visa ₡17,567, lo mismo que la app pide el 1 de noviembre. Si no la anotás, desde el 1 de noviembre sale con lo de noviembre.
- *Costo:* se aparta de lo que aprobaste el 13 oct («pregunta el día que te pagan»). **Si pagaste a tiempo pero no lo anotaste, la tarjeta no sale el día de pago: sale cuando lo anotás (Hoy te lo pide arriba) o el día 1.** Quien nunca anota la ve el día 1, nunca el día de pago; si le pagan el 15, más de dos semanas tarde. Y «¿Ya pagaste?» es justamente para la gente que no anota: vos lo pediste para que «el día de pago le pregunte a las personas si ya pagaste». Lo que sí ve el día de pago es la Visa de octubre arriba, con «Ya pagué». Con la 3 en A, el costo es además para todos los que cobran el 15 y tienen una deuda que vence después del 15.
- *Foto 4D-1* (`4D-1-*.png`, el PRO tal cual): Hoy, 30 oct: solo «Tu próximo pago · ₡45,000 · Visa» con «Ya pagué», sin la tarjeta.
- *Foto 4D-2 = 4B-2:* después de anotar la Visa: la tarjeta con Préstamo ₡62,433 y Visa ₡17,567.

**Recomiendo D, por poco** (si en la 1 elegís C, recomiendo A; si en la 3 elegís A, lo mismo: D con la 1 en A o B, A con la 1 en C).
- *Por qué D:* es la más simple y la única en que la tarjeta nunca dice un monto que después no cuadra. Una cosa a la vez: el día de pago, Hoy te pregunta primero por lo de atrás; apenas lo anotás, sale la tarjeta. No suma reglas ni textos.
- *Por qué no A ni C:* salen el día de pago, como aprobaste, pero con «Sí» (1 A) o anotando desde la hoja (1 B) dejan números malos en tus datos.
- *Por qué no B, y cuándo sí:* B cumple lo que aprobaste el 13 oct y no deja números malos. Cuesta una regla, un texto y montos que cambian en la tarjeta. **Si te pesa más que la tarjeta salga el día de pago, elegí B, no A ni C.**
- *Con la 1 en C:* «Sí» no anota nada, así que A no hace daño y cumple lo que aprobaste.

**Para App** (no va en la página):
- Convención Y7 (la vieja 3b de la versión 4: C → 4A, D → 4C, E → 4D; 4B es nueva). Cuenta en N3 y N2; comprobaciones en K2 y K3.
- Montos del ejemplo y fotos 4A, 4C y 4D: E3 (**corrido**). Los ₡28,000: E8c (**emulado**); los ₡26,000, a mano (₡28,000 − ₡2,000). Los ₡39,000 de la tienda: E11b (**emulado**; el caso es E11, día 15, con la 3 en B). La 4C: ₡27,433 de E8d y ₡1,433 de E8e (**emulado**). Foto 4B y los ₡27,433 de la 4B: E15 (**emulado**, con la 1 B; corrido en un solo caso).
- El candado es la regla del orden (N4) más ancha: con la 4B, la fila del mes siguiente de una deuda se abre solo cuando ninguna fila del mes de hoy de esa deuda está sin pagar, en la tarjeta o atrás. Su texto es nuevo (ES y EN, paridad); no está comprobado a 320 px.
- La salida de la revisión de la v3 (tope a la fila de octubre de una deuda con adelanto) no es el candado y no se toma: ver N3, 4A.
- La recomendación es la de la revisión de la matemática (R5: «me quedo con E, pero por poco»). La otra revisión (S2) pesa más el costo de la 4D. No sé cuánta gente anota tarde.

### Pregunta 5 · ¿A qué mes cuenta? (solo si en la 1 elegís A o B)

Si anotás el 30 de octubre lo de noviembre, ¿a qué mes cuenta? Con la 1 A o la 1 B, la app te deja anotar el 30 de octubre el pago de noviembre. Hay que decidir para qué mes cuenta. Con la 1 C esta pregunta no va: «Sí» no anota nada.

Ejemplo: Tarjeta BAC de ₡900,000, pago de ₡55,500 que vence el 15, te pagan el 30. El pago de octubre ya está anotado el 15. El 30 de octubre anotás ₡55,500 más: el de noviembre.

**Antes (las dos opciones):** 30 de octubre, antes de anotar. «Pagos de este mes» dice la tarjeta pagada con ₡55,500, «Terminás» dice ago. 2028 y debés ₡871,500.

**A · Cuenta para noviembre.** El 1 de noviembre la app queda igual que si lo anotaras ese día.
- *Después:* el 30 de octubre, después de anotarlo, «Pagos de este mes» sigue diciendo octubre pagado con ₡55,500 y «Terminás» sigue en ago. 2028. La hoja «Ya pagué» separa los intereses de noviembre (₡26,145), así que debés ₡842,145. El 1 de noviembre la tarjeta sale pagada y «Terminás» dice ago. 2028 (22 meses). Es lo mismo que da la app de hoy anotando ese pago el 1 de noviembre.
- *Costo:* cambia una regla que aprobaste el 14 oct («Aprobar todo») (F1, «La base del mes», v7.61). La regla dice cómo arma la app la cuenta de cada mes: parte de lo que debés hoy y le suma lo que ya pagaste ese mes, para saber cuánto le toca a cada deuda. Hoy «ese mes» lo dice la fecha del pago. Con A, también suma lo que anotaste antes para ese mes. Sin pagos anotados antes da lo mismo que hoy. Es cuenta nueva: unos quince lugares del código, su revisión de la matemática y más pruebas. El historial dice «30 de octubre» y no dice que cuenta para noviembre.
- *Foto 5A-1* (`5A-1-*.png`): 30 oct, después de anotar: «Pagos de este mes» con la Tarjeta BAC «pagado el 15», ₡55,500 y ✓. *Foto 5A-1b* (`5A-1b-*.png`): el mismo día en Deudas, «Terminás todo en unos 23 meses» (ago. 2028). A no existe todavía: las dos salen de una copia del PRO que la imita (banda «Copia que imita la A»), y por eso no muestran el historial.
- *Foto 5A-2* (`5A-2-*.png`, copia que imita la A): 1 nov: Hoy dice «Todo lo de este mes está pagado».

**B · Cuenta para el mes de su fecha, octubre (lo que hace la app hoy).**
- *Después:* el 30 de octubre, después de anotarlo, «Pagos de este mes» dice la tarjeta pagada con ₡111,000. La hoja «Ya pagué» no separa intereses (₡0), así que todo baja la deuda: de ₡871,500 a ₡816,000. «Terminás» salta de ago. 2028 a jun. 2028 ese mismo día, porque lo pagado de más cuenta como plata extra. El 1 de noviembre Hoy te vuelve a pedir ₡55,500 por la tarjeta.
- *Costo:* la tarjeta preguntó por noviembre y la app lo guarda como octubre. Lo que dijiste que pagaste te lo pide otra vez el 1. Sin cuenta nueva; la regla del 14 oct no cambia.
- *Foto 5B-1* (`5B-1-*.png`, el PRO tal cual): 30 oct: «Pagos de este mes» con la Tarjeta BAC en ₡111,000 y ✓. *Foto 5B-1b* (`5B-1b-*.png`): Deudas, «Terminás todo en unos 21 meses» (jun. 2028).
- *Foto 5B-2* (`5B-2-*.png`, el PRO tal cual): 1 nov: «Tu próximo pago · ₡55,500 · Tarjeta BAC» con «Ya pagué».

**Recomiendo A.** *Por qué:* con B, la respuesta a «¿Ya pagaste lo de noviembre?» se guarda en octubre, mueve «Terminás» dos meses y el 1 te pide otra vez lo mismo. La app se contradice con lo que le dijiste. A cuesta más cuenta y cambia una regla tuya, pero solo para los pagos anotados antes del 1; lo demás da lo mismo que hoy. Si no querés tocar esa regla, la salida es la 1 C, no esta B.

**Para App** (no va en la página):
- Convención Y9; es M1 (A) contra M3 (B), en N4. Comprobaciones en K4 y K6.
- Ejemplo E1. «Antes» y la B: **corrido** con el PRO (y con la v7.64). «Después» de la A: **emulado** (E8a: el pago se guarda con fecha del 1 de noviembre y la cuenta del mes suma lo anotado antes); el 1 de noviembre anotado ese día es **corrido** (E1). La foto 5A-1 sale de E8a; la 5A-2, de la copia que imita M1 el 1 de noviembre.
- Los «unos quince lugares» son los del conflicto 12.
- R9: la parte de la regla que suma los pagos «de ese mes o después» (F1′) no tiene un caso que se vea en pantalla con las letras recomendadas (1B, 4D y el orden): solo se ve con la 4A y «Sí» (K4). Igual se pide, porque deja la base verdadera.

---

### Pregunta 6 · ¿Y quien ya tiene el 30?

Quien ya usa la app tiene el día de pago que guardó la bienvenida vieja: el 30, si nunca lo cambió. La app no sabe si ese 30 lo eligió la persona. Con el PRO prendido, ese día cambia la plata que ves, no solo una fecha.

Ejemplo: te pagan el 15 y la app tiene el 30. Hoy es 20 de octubre. Te quedan ₡650,000 y gastaste ₡35,000.
- Con el 30, «Por semana» dice **₡430,000** y faltan 10 días.
- Con el 15, que es lo cierto, diría **₡165,000**. La app te dice 2.6 veces más plata de la que tenés por semana.
- El 23 es peor: ₡614,000 contra ₡187,000 (3.3 veces).
- Del 1 al 15 se equivoca para el otro lado: el 10 de octubre dice «Por semana ₡227,000», y lo cierto es «Hasta el 15: ₡650,000».

**A · No preguntar; avisar.** El día guardado se queda. Al salir la v7.67 se le avisa a la beta, fuera de la app, que revise «Día de pago» en Ajustes.
- *Costo:* hasta que lo cambie, quien cobra otro día ve «Por semana» con plata de más o de menos, «hasta el 30» en Hoy, y «¿Ya pagaste?» le sale el 30. Un aviso fuera de la app se olvida.
- *Foto Y25-dia30* (`Y25-dia30-*.png`): 20 oct, Tu plata con el PRO prendido y el 30 guardado: «Por semana ₡430,000», «10 días, hasta el 30». Es la pantalla del PRO tal cual.
- *Foto Y25-dia15* (`Y25-dia15-*.png`): lo mismo con el 15: «Por semana ₡165,000», «26 días».

**B · Preguntarlo una vez, en Hoy.** A quien tiene el 30 y nunca lo escribió, Hoy le pregunta «¿Te pagan el 30?», con «Sí» y «Cambiar». «Sí» lo deja como está. «Cambiar» abre «Día de pago». Sale una sola vez, antes que «¿Ya pagaste?».
- *Costo:* una tarjeta más y un texto nuevo («¿Te pagan el 30?» / «Is your payday the 30th?»). Quien sí cobra el 30 la ve una vez y toca «Sí». En otro teléfono sale otra vez, una vez.
- *Foto 6B-1* (`6B-1-*.png`, maqueta): 20 oct, Hoy con la tarjeta «¿Te pagan el 30?» debajo de la tarjeta grande.

**C · Preguntarlo solo al prender el PRO.**
- *Costo:* arregla la plata del PRO. Quien no prende el PRO sigue con «hasta el 30» y «¿Ya pagaste?» el día que no es.

**Recomiendo B.** *Por qué:* es plata, no solo una fecha. Con el 30 equivocado, el PRO te dice que tenés más del doble por semana. Un aviso no le llega a todos. B lo arregla con un toque, y arregla también «¿Ya pagaste?» y «Hasta tu día de pago». C deja «¿Ya pagaste?» el día que no es.

**Para App** (no va en la página):
- Es Y25 y es la 70-Q23 del PRO (spec del PRO 6q.10, l. 3090): **una sola pregunta para las dos**. La letra que elija Wilmer cierra también la 70-Q23.
- Los números son de E20 (**corrido** en el PRO con reloj fijo: `proBox` el 10, 20 y 23 de octubre con el día 30 y con el 15; `free` ₡650,000 y `G` ₡35,000 anotado el 18, como en la 70-Q23). Las fotos Y25 son el PRO tal cual. Un gasto entre el 1 y el 15 cuenta en `G` con el 30 y no con el 15 (70-Q23; no está en el ejemplo).
- Sin el PRO prendido, «Por día» divide entre los días del período entero (6o.1 a): el efecto es sobre todo las fechas (**inferido**, de la revisión; no corrido).
- B (propuesta mía, **inferido**, no construido; la foto 6B-1 es maqueta): sale si `S.onboarded`, no hay datos de ejemplo, `S.payday === 30` y no está la marca `KEY+'.diaOk'` (fuera de `S`, como la de Y5). La marca la ponen `onbFinish` (con la 2 en A el día siempre se escribe), «Sí», y `setSave` e `ingSave` al guardar el día. «Borrar todo» la borra. No sale en la bienvenida, Armá tu plan, el recorrido ni con datos de ejemplo (como Y15). Va donde las de instalar y de copia (`.nudge`, Y14); mientras está, «¿Ya pagaste?» espera. «Cambiar» es `r_change` (existe); «Sí» es la clave de la tarjeta de la v7.67 (nueva en esta versión). Texto nuevo: la pregunta (ES y EN, paridad).
- Comprobaciones de B en K7.

## 4. La tarjeta de 24 h

> **v7.67 · «¿Ya pagaste?» · Se hace con la recomendada si no decís nada**
> 1. Contestás una vez por mes (con la 3 en B, una vez por día de pago). Si cambiás el día de pago, no te pregunta dos veces lo mismo. Si recargás sin contestar, vuelve a salir. (Y5)
> 2. Si no quedó nada atrás, los montos de la tarjeta son los que «Pagos de este mes» va a pedir el día 1, si pagás lo de este mes que trae la tarjeta. (Y8)
> 3. Si la pregunta 1 queda en A o B: el pago lleva la fecha de hoy. Con A, un «Deshacer» quita todo. (Y11, Y12)
> 4. Sale sola: las tarjetas de instalar y de copia esperan. (Y14)
> 5. No sale hasta tu próximo día de pago después de la bienvenida. Tampoco con datos de ejemplo. (Y15)
> 6. Sale aunque no hayas armado el plan, con la deuda de la bienvenida. (Y16)
> 7. Con el monto y el día mal, sale primero el error del monto. (Y20)
> 8. Ajustes sigue guardando el día como ahora (vacío o «0» guarda 1). (Y23)
> 9. Una deuda que vence el 31, en una fila de noviembre dice 30. (Y24)
> 10. Un pago anotado desde la pregunta el 30 no gana «Madrugador»: los logros van por la fecha del pago, como ya funcionan. (Y26)
> 11. Lo que venció el mes pasado y no anotaste no sale en la tarjeta: la app no lleva atrasos, como ya pasa el día 1. (Y27)
>
> Sin pregunta, porque no se ven: Y6 y Y22 (ya avisadas el 19 oct) y Y21.
> No van por 24 h: qué hace la tarjeta si algo quedó atrás (pregunta 4; Y7), a qué mes cuenta un pago anotado antes del 1 (pregunta 5; Y9) y qué pasa con quien ya tiene el 30 (pregunta 6; Y25).

---

## 5. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo y zona `America/Costa_Rica`, a las 00:05, 10:00 y 23:55. Las escribe quien no construye, desde este texto y el spec, no desde el JS. Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`) y se lee valor por valor. Los números de abajo marcados **corrido** o **emulado** salieron de `ejemplos767.py`: el modelo de la revisión los tiene que sacar por su cuenta.

**Archivo nuevo propuesto:** `pruebas/yapagastecheck.py`, con `assert`. Su modelo del período, del mes que empieza y de la ventana se escribe desde N1 (no importa `paydays`).

### K1 · Por cuáles pagos pregunta (N1)
- Barrido del modelo: días de pago 1 a 31, todos los días de 2026 a 2028: un solo día 1 por período (lo que dio 0 fallas aquí es el modelo, no la app).
- La app contra el modelo en 120 momentos (los 10 de la tabla de N1 y 30 al azar, semilla fija, a las tres horas), más el caso fijo de abajo.
- **Caso fijo para la fecha en UTC:** día de pago 30, 29 oct 2026 a las 23:55 de Costa Rica (en UTC ya es el 30, 05:55). El período es 30 set – 30 oct y el mes que empieza es octubre. No está en la tabla de N1 ni sale seguro al azar: va escrito.
- **Mutaciones que tienen que fallar:** el mes de hoy (falla el 30 oct con día 30: daría octubre); siempre el mes siguiente al de hoy (falla el 1 nov con día 1: daría diciembre); el mes de `paydays().next` (falla con día 1: el 1 nov da diciembre; con día 30 da lo mismo); la fecha en UTC (falla con el caso fijo de arriba: daría noviembre, un período antes de tiempo).
- **Con la 3 en B**, K1 gana el barrido de E5c contra la app (cada deuda con su vencimiento en la ventana) y el caso de febrero: día de pago 30 y deuda del 28, ninguna fila de esa deuda el 30 de enero y dos el 28 de febrero (28 feb y 28 mar). Y el modelo de E5d: abriendo la app todos los días, con un cambio de día de pago, 0 huecos y 0 ventanas encimadas en 84,630 corridas.

### K2 · Cuándo sale (N2), tabla de verdad
- Casos: los 17 de la tabla de N2, cada uno con «sale» o «no sale» escrito antes de correr. Además: contestó el 24 de setiembre con día 24 y abre el 3 de octubre (no sale; mes que empieza = octubre = marca); contestó el 30 de octubre con día 30 y el 2 de noviembre pone día 15 en Ajustes (no sale); y con día 5 (no sale). **Con la 3 en A:** contestó el 30 de octubre con día 30 y el 31 de octubre pone día 1 (no sale ese día ni el 1 de noviembre). **Con la 3 en B:** sin marca (quien ya usaba la app antes de la v7.67 y nunca contestó) sale el día de pago.
- **Mutaciones:** marca = `localISO(paydays().last)` (falla al cambiar a día 15); marca = mes del calendario de hoy (falla con día 24: el 3 de octubre sale otra vez); **con la 3 en A, «no es la marca» en vez de «posterior»** (falla con el caso del 31 de octubre: sale con octubre); **con la 3 en B, sin «o no hay marca»** (falla con el caso sin marca: no saldría nunca); marca guardada al mostrar (falla al recargar sin contestar: no saldría); con la 4D, la que no espera (falla con E3: saldría el 30 sin la Visa anotada); **con la 3 en B y la 4D, la que espera también por lo del mes de hoy que vence en la ventana** (falla con E9: el 15 de octubre no saldría por la Visa del 20); con la 4A, 4B o 4C, la que espera (falla con E3: el 30 de octubre no saldría); sin mirar deudas con saldo (sale con todo en ₡0); «Borrar todo» sin borrar la marca (la prueba lee `localStorage[KEY+'.yaPagaste']` **justo después** de «Borrar todo», antes de la bienvenida nueva, y tiene que dar `null`; mirarlo después de la bienvenida no sirve, porque `onbFinish` escribe la marca otra vez y tapa el error); `onbFinish` sin guardar la marca (sale al entrar).
- Con la 3 en B, la marca es una fecha (Y5) y estas mutaciones se escriben para ella.
- **La 4D y quien pagó sin anotar:** el caso de E3 se lee como «la Visa de octubre se pagó en el banco el 15 y no se anotó». La tarjeta no sale el 30 y sí sale apenas se anota. No es una mutación: es el costo escrito (R4), para que la prueba lo deje a la vista.

### K3 · Las filas antes del día 1 (N3)
- **Invariante:** las filas del mes siguiente en la tarjeta el día de pago = las filas sin pagar de `monthPayments()` el día 1 de ese mes, si en el medio se anotan, con lo que piden, las filas del mes de hoy que trae la tarjeta, y nada más. Se lee de la pantalla (la tarjeta y la hoja «Pagos de este mes» el día 1).
- **Casos fijos:** E2 (**corrido**: Visa ₡45,000 y Préstamo ₡35,000 los dos días); E3 con la Visa de octubre anotada antes del día de pago (**corrido** con la Visa anotada el 31: el 1 nov, Visa ₡17,567 y Préstamo ₡62,433); **con la 3 en B, E9** (día 15: la tarjeta del 15 de octubre trae la Visa del 20 de octubre, ₡45,000, y el Préstamo del 10 de noviembre, ₡62,433; anotados en cualquier orden, el 1 de noviembre el Préstamo sale pagado y la Visa pide ₡17,567, **emulado**); **con la 3 en B y la 4D, E12, febrero sin ningún pago** (día de pago 30, las dos deudas vencen el 28: la tarjeta del 28 de febrero trae las filas de febrero, Visa ₡45,000 y Préstamo ₡35,000, y las de marzo, Visa ₡17,567 y Préstamo ₡62,433; con «Sí», el 1 de marzo, Visa ₡0, Préstamo ₡734,187 y feb. 2028, igual que E12o, **emulado**); **E13, el redondeo** (Tarjeta ₡31,394.59 al 29.9 % y Préstamo ₡684,614.72 al 27.75 %, ₡71,135, avalancha, día 23, hoy 27 de octubre, sin pagos en octubre: la tarjeta pide Tarjeta ₡7,355 y Préstamo ₡63,780, y el 1 de noviembre, anotado octubre, la app pide eso, **corrido**); **con la 3 en B, la primera apertura del período después del día 1** (día 15, primera vez el 3 de noviembre: la ventana va del 15 de octubre al 15 de noviembre; la Visa del 20 de octubre no sale, el Préstamo del 10 de noviembre sí; y día 30 con una deuda del 30, primera vez el 3 de noviembre: la del 30 de octubre no sale, Y27); una compra a cuotas; un préstamo con póliza; una deuda que quedó en ₡0 en octubre (sin fila); «Me cayó plata extra» en octubre; una deuda quitada con pagos de octubre; el pago de antes del plan en octubre (`pre`, `to`); dólares (el redondeo de P1 a céntimos); céntimos (₡35,000.40); avalancha; la deuda de la bienvenida sin plan; día de pago 1 (filas reales); un pago a medias de noviembre después del 1; **sin ningún pago en el mes** (E9d y E12).
- **Mutaciones:** las filas de `monthPayments()` de hoy (falla siempre: da octubre, pagadas); **con la 3 en B, el mes siguiente con P2** (falla con E9: el 1 de noviembre el Préstamo queda a medias, faltan ₡27,433, **emulado**); **P1 con el atajo de `monthEnd`** (con la 4A falla con E9d: el 15 de octubre da ₡45,000 y ₡35,000; el 1 de noviembre, con la Visa de octubre anotada el 20, la app pide ₡17,567 y ₡62,433, **corrido**; **con la 4D falla con E12**: la tarjeta pide para marzo ₡45,000 y ₡35,000, y con «Sí» la Visa de marzo guarda ₡28,000 como intereses y el Préstamo queda en ₡761,620 en vez de ₡734,187, **emulado**; R1); **P1 redondeado a céntimos** (falla con E13: ₡7,356 y ₡63,779 contra ₡7,355 y ₡63,780, **corrido**; R2); **versión 6, P1 como la hoja entera (punto 1), cuatro mutaciones, cada una con su caso (corrido en el PRO):** (a) redondear (interés − anotado) junto: falla con E13b (₡7,356 y ₡63,779 contra ₡7,355 y ₡63,780); (b) sin el tope de la hoja: falla con E16 (Micro ₡41,454 y Préstamo ₡50,400 contra ₡61,854 y ₡30,000); (c) la deuda sin fila con el interés del mes sumado: falla con E17 (Visa ₡45,000 y Préstamo ₡35,000 contra ₡44,433 y ₡35,567); (d) `S.budget` sin redondear: falla con E18 ($49, $132 y $102 contra $50, $131 y $102). Las cuatro son las variantes r, h, hoja y hs de la revisión, que fallan en sus casos; y el barrido de 120 estados al azar de la revisión (semilla 76705) va entero en K3; `d.min` por deuda (falla con E2: la Visa recibe lo de más, ₡45,000 y no ₡10,000); el interés anotado en octubre (`recInt` de octubre) como `int1` de noviembre (falla con E3 y la Visa de octubre anotada el 30: da Visa ₡19,000 y Préstamo ₡61,000 en vez de ₡17,567 y ₡62,433, **corrido**, E10a); la plata extra de octubre en el orden de noviembre (falla con E10b: Tienda A ₡100,000 y Tienda B ₡120,000, las dos al 24 % con mínimo ₡10,000, ₡60,000 al mes, bola de nieve, ₡70,000 de plata extra a B el 3 de octubre, las filas de octubre anotadas el 8 y el 12; el 30 de octubre, lo de noviembre da A ₡18,180 y B ₡41,820, y con la mutación A ₡50,000 y B ₡10,000, **corrido**; el caso lo encontró la revisión); las deudas quitadas de octubre restadas del pago de noviembre (falla con el caso de la deuda quitada); `dueThisMonth` en vez del día del mes de la fila (con la 3 en A falla con una deuda del 31 el 30 de octubre; con la 3 en B esa fila es la del 31 de octubre y da lo mismo, así que el caso es día de pago 30 y deuda del 29 el 28 de febrero de 2027: la fila es la del 29 de marzo y `dueThisMonth` diría 28; caso de la revisión, `k3_dia_b.py`); **con la 3 en B, sacar las filas de un mes anterior** (falla con el caso del 3 de noviembre: saldría la Visa del 20 de octubre).
- **Mutación de Y7 (según la pregunta 4):**
  - con la 4A, P1 completo en vez de P1 sin lo de atrás: falla con E3 el 30 de octubre (daría Visa ₡17,567 y Préstamo ₡62,433; el 1 de noviembre, sin anotar la Visa, la app pide ₡45,000 y ₡35,000, **corrido**) y, con la 3 en B, **con E11** (S3): día 15, la Tienda de octubre atrás; la tarjeta del 15 tiene que pedir la Tienda de noviembre por ₡45,000 (el reparto de noviembre, ₡45,000 y ₡35,000) y la mutación da ₡6,120 (₡6,120 y ₡73,880); con el Préstamo de octubre anotado el 20 y la Tienda nunca, el 1 de noviembre la app pide ₡45,000 y ₡35,000 (**corrido**). E9d no sirve para esto: ahí las dos dan lo mismo;
  - con la 4C, al revés: P1 sin lo de atrás falla con E3 y con E11 con la Tienda anotada el 25 (el 1 de noviembre, ₡6,120 y ₡73,880, **corrido**);
  - con la 4B: las filas sin candado, como la 4A. **Sin candado** falla con E8c y con E11b (₡28,000 y ₡39,000 guardados como intereses, **emulado**); **candado solo para lo de la tarjeta, no para lo de atrás** falla con E15 (la Visa de noviembre se podría anotar el 30 de octubre por ₡45,000: es E8c otra vez); con E15 bien hecho, la Visa de noviembre se abre el 31 con ₡17,567 y el 1 de noviembre el Préstamo pide ₡27,433 más y termina en ₡734,187, igual que E15o (**emulado**); **sin puerta después de contestar**: E15b, la fila se anota el 1 con «Ya pagué» y da lo mismo (Visa ₡0, Préstamo ₡734,187, oct. 2027; **emulado en el PRO**); **con la 1 A, candado mirado al dibujar la tarjeta** falla con E12b (la Visa de marzo queda sin anotar y el 1 de marzo pide ₡17,567);
  - con la 4D, la invariante solo se mira desde que lo de atrás está anotado (E11c: anotada la Tienda el 16, la tarjeta pide la Tienda de noviembre por ₡6,120; el 1 de noviembre, Tienda pagada y Préstamo ₡73,880, igual que E11o, **emulado**), y la mutación es la de K2 (no esperar).
- **Caso más:** E7, día de pago 15 (con la 3 en A: las filas de noviembre el 15 de octubre = las del 1 de noviembre sin anotar la Visa de octubre, ₡35,000 y ₡45,000, **corrido**; en B, la fila de octubre sale de «Pagos de este mes» de hoy).

### K4 · A qué mes cuenta (N4; solo con la pregunta 1 en A o B y la 5 en A)
- **Invariante fuerte:** dos corridas desde el mismo estado del 30 de octubre. Una anota lo de noviembre desde la pregunta el 30; la otra lo anota con «Ya pagué» el 1 de noviembre. El 1 de noviembre comparan: saldos, filas y su ✓, «Terminás» y N, `hoursFloor()`, logros (`S.earned`) **sin los tres sorpresa que leen la fecha** (`s_early` :3141, `s_double` :3142, `s_dec` :3143), lo que dice Hoy y cómo arranca la hoja «Ya pagué» de un segundo pago de noviembre. Solo pueden diferir `date` y `mes` de los pagos.
- **Por qué fuera esos tres:** leen la fecha, y la fecha es justo lo que difiere a propósito. «Madrugador» (`s_early`, pago normal antes del día 5) lo gana quien anota el 1 de noviembre y no quien anota el 30 de octubre; «Diciembre con plan» (`s_dec`) al revés con lo de enero anotado el 31 de diciembre; «Dos de un solo» (`s_double`) depende de qué más se anotó ese día. Que un pago adelantado gane «Madrugador» se ve en pantalla: es decisión de Wilmer (Y26, en la tarjeta de 24 h con la recomendada: por la fecha del pago). Esos tres se prueban aparte, por la fecha del pago, igual que hoy.
- **Además el 30 de octubre:** «Pagos de este mes» sigue diciendo lo de octubre con los mismos montos (E1 en el PRO sin M1: la tarjeta pasa a «pagada con ₡111,000», **corrido**); «Terminás» no se mueve (E1 en el PRO sin M1: ago. 2028 → jun. 2028, **corrido**); «Intereses incluidos» arranca con el interés de noviembre (E1: ₡26,145, **emulado**; en el PRO sin M1 arranca en ₡0, **corrido**).
- **Contra el PRO sin la v7.67 la invariante fuerte no sirve para verla fallar:** la tarjeta no existe, así que falla porque falta la tarjeta, no por el error que busca. Lo que sí falla de verdad con el PRO son los subcasos del 30 de octubre de arriba, anotando como en E1 (la hoja «Ya pagué» con `shPay` y `payConfirm`, sin la tarjeta): «pagada con ₡111,000», «Terminás» a jun. 2028 e intereses en ₡0 (**corrido**). La invariante fuerte se ve fallar por la razón buena con la v7.67 construida y la mutación «sin el campo `mes`» (abajo).
- **Casos:** E1; E2; **E3 con «Sí» el 30 de octubre y la Visa de octubre sin pagar** (con la 4A o la 4C; con la 4D no hay tarjeta ese día; con la 4B la Visa de noviembre tiene candado, E15); E9 (3 en B, día 15: el Préstamo de noviembre anotado el 15 con la Visa de octubre todavía sin pagar); E12 y E14 (febrero); un pago adelantado mayor que la parte de noviembre (F5 A en noviembre: el 1 de noviembre la fecha puede adelantarse, el 30 de octubre no); **uno a medias** (E8b); préstamo con póliza y un adelanto a medias (`insLeft` de noviembre); compra a cuotas (y su «Termina en» y el `.ics`, que usan `monthDone` y `cuoEnd`, :1730); tasa supuesta y «No la sé» (U2); dólares; «Deshacer» del pago adelantado (vuelve todo a como estaba, `dataSig()` igual).
- **Mutaciones, cada una con el caso donde se ve:**
  - sin el campo `mes` (es M3): falla E1;
  - `payInt` con el mes de la fecha: intereses ₡0, falla E1;
  - **`sync` (o `upd`) con el mes de la fecha** (versión 6, punto 4): falla con E1, porque el campo da ₡0 y no ₡26,145 después de escribir el monto (**corrido** en una copia del PRO que imita M1, E19 `m1_hoja_abre`). Con `PI0` y la póliza también por fecha, el campo ya abre en ₡0 (E19 `m1_hoja_hoy`);
  - la base de `payInt` por fecha: falla con E8b, el adelanto a medias (₡30,000 con ₡10,000 de intereses): el 3 de noviembre la hoja arranca en ₡15,545 y no en ₡16,145 (**emulado**). Con el adelanto entero no hay caso: no queda «Ya pagué» de noviembre;
  - `insLeft` por fecha: falla con un préstamo con póliza y un adelanto a medias (pide la póliza de noviembre otra vez);
  - F1 sin «o después»: con E1 y con E9 no se ve nada (**emulado**). Falla con E3 y «Sí» (la 4A): el 30 de octubre el Préstamo de octubre, ya pagado, pasa a «faltan ₡27,433» y «Terminás» a sept. 2027 (**emulado**, E8c). **Con las letras recomendadas (1B, 4D y el orden) no tiene caso en pantalla** (R9: la revisión probó E3 con la Visa anotada y después «Sí», y no cambia nada el 30 ni el 1). La regla se pide igual: deja la base verdadera;
  - `monthEnd` sin sumar los adelantados: falla con E1 (el 30 de octubre «Terminás» pasa de ago. 2028 a jul. 2028) y con E9 (el 15 de octubre, de oct. 2027 a sept. 2027) (**emulado**, E8a y E9e);
  - F1′ b solo en las filas pagadas (la regla de la v3): falla con E3 y «Sí» (la 4A): «Terminás» pasa de oct. 2027 a sept. 2027 el 30 (**emulado**, E8c). Con E1 y E9 no se ve. Con la 4D no tiene caso en pantalla, salvo en febrero (N4, «El orden»);
  - «Sí» con las filas del mes siguiente primero: falla **con la 4D y E14a** (febrero: la Visa queda en ₡1,433, **emulado**) y con la 4C, E3 y la Visa de octubre anotada después (la Visa queda en ₡1,433, **emulado**, E8e);
  - **con la 1 B, «buscar la fila del mes de hoy y mirar `x.paid`» en vez de `monthDone`** (versión 6, punto 2): falla con E17 (covered: la Visa y el Préstamo no tienen fila el 30 de octubre y su «Ya pagué» de noviembre no saldría, **corrido** que no hay fila; que no saldría es **inferido**, la hoja no existe);
  - **con la 1 B, «anotada» en vez de «pagada»** (R3): falla con E14b (la Visa de febrero a medias, ₡20,000; la de marzo se deja anotar y queda en ₡833 que no se deben; el 1 de marzo el Préstamo pide ₡61,600 y no ₡62,433, **emulado**). Con la regla bien (E14c) la Visa queda en ₡0;
  - la racha «al día» (`onTimeStreak`, :3150) por fecha: con M1 la racha es 2 el 1 de noviembre (**emulado**, E8a); por fecha sería 1 (**inferido** de :3150) y `ontime2` no se ganaría;
  - `okFile` que rechaza el campo `mes`: falla al restaurar una copia con un pago adelantado.

### K5 · «Sí» (N5; según la pregunta 1)
- **Con A:** el `S` que deja «Sí» = el que dejan los «Ya pagué» uno por uno para el mes de cada fila con la hoja sin tocar (sin comparar `id`), primero las del mes de hoy. Con la 3 en B y P1, los montos de deudas distintas dan lo mismo en todos los órdenes (E9, **emulado**); dos filas de la misma deuda, no (E14a). Con la 4B, «Sí» no anota las filas que siguen con candado después de anotar las del mes de hoy de la tarjeta. Un «Deshacer» deja `dataSig()` igual que antes de «Sí». Mutaciones: monto = la parte entera en vez de lo que falta (falla con un pago a medias); fecha = el día que vence (falla Y11); «Deshacer» que quita solo el último (falla con dos filas); con la 4B, «Sí» que anota la fila con candado (falla con E15: es E8c); con la 4B, candado mirado al dibujar (falla con E12b: el 1 de marzo pide ₡17,567 de la Visa).
- **Con B:** la hoja muestra las filas de K3; cada «Ya pagué» guarda `mes` = el mes de la fila si es después del de hoy. La fila del mes siguiente de una deuda muestra su «Ya pagué» solo cuando ninguna fila del mes de hoy de esa deuda está sin pagar (`monthDone`, con el ✓ de la fila; R3 y versión 6, punto 2; con la 4B, también la de atrás). Mutaciones: la hoja de hoy sin mes (falla el 30 de octubre: muestra octubre pagado); «anotada» en vez de «pagada» (falla con E14b); buscar la fila en vez de `monthDone` (falla con E17).
- **Con C:** después de «Sí», `S` no cambia (comparado entero) y la marca sí. Mutación: «Sí» que anota algo.
- **Las tres:** «Todavía no» guarda la marca y no cambia `S`.

### K6 · `mathcheck.py` (solo con la pregunta 1 en A o B y la 5 en A)
- En la familia de la fecha quieta (`fq_casos`, `mathcheck.py:159`), pagos adelantados: pagos normales con `mes` = el mes siguiente, con fecha de los últimos días del mes, enteros y a medias, con la fila del mes de hoy pagada y sin pagar. Su modelo se escribe solo desde F1′, F1′ b y F2 a F6 (spec l. 1292–1298), como `fq_armar` (:174). Compara «Terminás» y N el día del pago y el día 1 siguiente.
- Se ve fallar con el PRO: los casos con un pago adelantado dan «Terminás» antes (E1: dos meses).

### K7 · El día de pago en la bienvenida (N6)
- La tabla de E6 con lo que espera la opción que elija Wilmer, leída en `S.payday` después de `onbFinish` y en la pantalla (el error).
- Después de la bienvenida con el día 15, Hoy dice «hasta el 15» y Tu plata también (falla con el PRO: dice 30).
- Recargar en la pantalla del ingreso con el día escrito: vuelve escrito. Un borrador `.onb` con `payday` 0, 45, «x» o 15.5: no rompe, vuelve a la pantalla del ingreso y el campo sale vacío o redondeado según Y21.
- «Atrás» y «Siguiente»: el día sigue.
- La fila de dos campos a 320, 360 y 390, de día y de noche, en español y en inglés, con las dos letras: los dos campos con el mismo borde de abajo (diferencia ≤ 1 px), nada fuera de pantalla, el error en un renglón a 320 (`margenestest.py`, `botonestest.py` y `v710.py` ganan la pantalla).
- Paridad: el error en los dos idiomas (`invariantes.py`).
- **Con la 6 B (versión 6, punto 5):** con el 30 guardado, sin la marca y el PRO prendido, la tarjeta «¿Te pagan el 30?» sale una vez; «Cambiar» al 15 deja «Por semana» en ₡165,000 el 20 de octubre (E20); «Sí» la quita y no vuelve al recargar; con la marca, con el día en 15 o con datos de ejemplo no sale; «Borrar todo» quita la marca. Mutaciones: «Sí» sin guardar la marca (sale en cada carga); `setSave` sin la marca (después de «Cambiar» vuelve a preguntar si el día nuevo es 30); «¿Ya pagaste?» antes que esta (el 30 equivocado sale primero).
- **Mutaciones:** `onbFinish` con `payday: 30` (falla); el borrador que no guarda el día (falla al recargar); aceptar 32 (falla con A o C); leer el día con `num()` sin mirar que sea un entero (falla con A o C: «1e1» guarda 11 y «15,5» guarda 16 sin error); guardar 15.5 sin redondear (falla: Hoy y el calendario dirían cosas distintas, como R8-05; **solo puede fallar con 2B o con un borrador `.onb` que traiga 15.5**: con 2A y 2C «15,5» da error y no se guarda nada); revisar que `num()` dé un entero del 1 al 31 en vez de mirar el texto escrito (falla con A o C: «-5» pasa como 5 y «1e1» como 11, sin error); el error del día antes que el del monto (falla Y20).

### K8 · R6 a con el pago adelantado (N7)
- E4 (**corrido**): ₡31,000 el 30 de octubre, el 1 de noviembre y ₡0 el 30 de noviembre en «Tus pagos de este mes», con la última deuda pagada el 30 de octubre desde la pregunta (con M1). **Ojo:** ₡31,000 no es lo que anotaría «Sí». La fila de noviembre sería ₡10,000 (**inferido**), y con eso la deuda sigue con saldo y R6 a no se usa. El caso es el de la pregunta 1 en B con el monto cambiado a ₡31,000 en la hoja; con A no se puede armar.
- **Mutación:** R6 a con la fecha del pago adelantado cambiada por el día 1 de su `mes` (falla: `monthParts` filtra `p.date<=now`, :1810, así que el 30 de octubre «Tus pagos de este mes» diría ₡0 y no ₡31,000).

### K9 · Lo que se rompe a propósito
- Las pruebas que recorren la bienvenida llenando `onbIn` (21 archivos en `proto/v764`: `cambiartest`, `cazatest`, `hoytest`, `iniciotest`, `journey`, `nametest`, `ntest`, `onbtest`, `primerusotest`, `rtest`, `ttxttest`, `v727test`, `v760fix`, `v760test`, `v761test`, `lista6l/_comun`, `lista6l/l23`, `v751/en-01-t4`, `v751/r7-04`, `v751/v750-1`, `v751/v750-4`): con la pregunta 2 en A, llenan el día. La v7.66 las toca antes por las horas (U6).
- Las que miran las tarjetas de Hoy (`v762test`, `v762/tournudge.py`, `v762/abc762.py`): con Y14 se agrega el caso de «¿Ya pagaste?».

---

## 6. Conflictos con el código o el spec de hoy

1. **El número v7.67 ya está usado.** El «Orden de construcción» tiene «~~v7.67 · Ingreso sin día fijo~~ · Sale de la beta» (spec l. 2171) y «~~v7.68 · ¿Ya pagaste?~~ · Pasa a la v7.66» (l. 2172). La fila de la v7.66 (l. 2170) todavía dice que «¿Ya pagaste?» va ahí. Hay que: sacar «¿Ya pagaste?» de la fila v7.66, escribir una fila nueva «v7.67 · ¿Ya pagaste?» (con el día de pago de la bienvenida), aclarar que la v7.67 tachada era U5 y respetar el «Orden del 20 oct» (A080: después de la v7.70 PRO). Lo mismo en el borrador de la v7.66, l. 7, N5 (l. 103–124), C17–C24 (l. 176–183), K3–K4 (l. 264–273) y su pregunta 4 (l. 216–219).
2. **`payday:30` para todos.** El spec dice «No se arregla aquí» (l. 1889) y lo deja «para después de la primera tanda» (l. 2193). La 3bA de la v7.66 lo cambia: hay que tachar las dos frases y apuntar a la v7.67. El código: `onbFinish` (:1852).
3. **F1 cuenta por la fecha.** «F1 · La base del mes» dice «con fecha en el mes del calendario de hoy» (l. 1292), y «Pagos del mes» dice «lo que ya se pagó este mes» (l. 151). Con M1 las dos cambian a «que cuenta para el mes» (F1′). Con M3 no cambian. Es una regla aprobada (14 oct, 20:19Z, «Aprobar todo», spec l. 1275): cambiarla es de Wilmer. Es la pregunta 5 (solo con la 1 en A o B), con un antes y un después en palabras simples. No va por 24 h.
4. **El mes que empieza con días de pago que no son a fin de mes.** El ejemplo de la 3aB de la v7.66 es el día 30. Con el día 15, sus dos mitades se separan: A cumple «el mes que empieza» y B «el que pagás con la plata de hoy». Es la pregunta 3.
5. **R6 a y «Pagos de este mes» cuentan cosas distintas.** R6 a cuenta por período y por fecha (l. 983–984); «Pagos de este mes» por mes del calendario (:1791). Ya era así; con M1 un pago adelantado cuenta en «Tus pagos de este mes» el 30 de octubre y en «Pagos de este mes» de noviembre. Los dos son ciertos para su pantalla.
6. **Dos maneras de pagar antes.** Con M1, solo la pregunta adelanta. El historial no dice a qué mes cuenta cada pago. Con la pregunta 1 en B, la hoja «Pagos de noviembre» es la única puerta para anotar lo de noviembre antes del 1; «Anotar un pago extra» sigue siendo plata extra.
7. **«Todo lo de este mes está pagado» y la pregunta, juntos.** El 30 de octubre la tarjeta grande de Hoy dice «Tu próximo pago · Todo lo de este mes está pagado» (`focus_done_t`, :1003 y :1882) y debajo pregunta por noviembre (así salió en la foto 3a B de la tanda de la v7.66). «Este mes» es octubre y es cierto, pero «Tu próximo pago» no dice el de noviembre. No se cambia aquí; se mira en las fotos de la pregunta 1.
8. **La bienvenida y Ajustes leen distinto el día.** Con la pregunta 2 en A o C, «0» da error en la bienvenida y guarda 1 en Ajustes (:3404, nota 5g) y en la hoja del ingreso (`ingSave`, :3394; las dos puertas, nota 5 de la revisión). Y23 lo deja así en esta versión; con Y23 en B serían dos lugares.
9. **La app no lleva atrasos (Y27).** Si un pago de octubre no se anota nunca, el 1 de noviembre la app pide solo la parte de noviembre (E3, **corrido**). Con la 3 en B, además, lo que vence el 30 o el 31 de un mes y no se anotó no sale en la tarjeta si la primera apertura del período es después del día 1 (N1). No se cambia aquí.
10. **`dueThisMonth` y `dueBeforePayday` miran el mes de hoy.** `dueThisMonth` (:3105) da el día de la deuda en el mes de hoy; las filas de otro mes necesitan el de su mes (Y24). `dueBeforePayday` (:1924) ya mira el mes siguiente y esconde «Nada más que hacer hasta tu día de pago» el 30 de octubre; no cambia.
11. **`okDate` y el campo de fecha no dejan fechas futuras** (:2707, :2674). Es la razón por la que M2 cuesta más que M1.
12. **Los lugares que cambian con M1.** Pasan a `mesDe`: :1749 `monthRegular`, :1774 `d1State` (los pagos de antes del plan), :1782 `goneOf`, :2690 `insLeft` (por `monthRegular`), :2693 el `here` de `payInt`, :2797 `monthEnd` (el `startsWith` del atajo), :2940 y :3091 Armá tu plan, :3150–3151 `onTimeStreak`. Suman los adelantados («o después», F1′ y F1′ b), que no es un cambio de `startsWith`: :1793 `monthPayments` (`start`), :2793 `monthBase`, :1778 `d1State` (`st`), :2692 la base de `payInt` (pagos con fecha desde el 1 del mes, o `mesDe(p) >= M`) y :2797–2799 `monthEnd` (en toda deuda). :2794 `xcOf` (solo extra) no cambia. `paysSorted` (:2288), `payRow` (:2289) y el CSV (:2363) siguen por fecha. **Emulado** solo en parte (E8: `monthPayments`, `monthBase`, `d1State` y `monthEnd`); los demás, **inferido**.
    - **La hoja misma (versión 6, punto 4).** `shPay(id, amount)` elige el mes en cuatro llamadas, y las cuatro tienen que recibir **el mes de la fila** (con la 1 B y la 5 A, la hoja de noviembre que se abre el 30 de octubre):

      | Llamada en `shPay` (PRO) | Qué hace | Hoy usa |
      |---|---|---|
      | :2665 `PI0 = payInt(…)` | el campo «Intereses incluidos» al abrir | `today.slice(0,7)` |
      | :2673 `field('pIns', …, insLeft(d, …))` | la póliza al abrir | `today.slice(0,7)` |
      | :2681 `upd`: `payInt(d, tot, ins, …)` | lo que dice «baja tu deuda» | el mes de la fecha |
      | :2684 `sync`: `insLeft(d, …)` y `payInt(…)` | corre con cada cambio del monto, la póliza o la fecha | el mes de la fecha |

      **Corrido en copias del PRO que imitan M1 (E19, E1, la Tarjeta de noviembre el 30 de octubre, ₡55,500):** con las cuatro como hoy, el campo abre en ₡0 y «baja tu deuda» dice ₡55,500; con el mes de la fila solo al abrir (`PI0` y la póliza), abre en ₡26,145 pero al escribir el monto `sync` lo vuelve a ₡0; con el mes de la fila en las cuatro, ₡26,145 al abrir y después de escribir, y «baja tu deuda» dice ₡29,355. Que con ₡0 «Terminás» salte a jun. 2028 es **inferido** (es el «después» de la 5B, que sí está corrido sin M1). Cómo llega el mes a `shPay` (un tercer argumento, o leerlo de la fila) es del que construye; en E19 es una variable aparte (`HM`).
13. **Validación del campo nuevo.** `okShared` (:3452–3465) revisa cada clave de un pago (`dt(p.date)`, `p.pre`, `p.to`…), y `okFile` (:3466) también. Un `mes` raro tiene que rechazarse como un `date` raro, con los textos de error que ya existen (v7.45).
14. **«Borrar todo»** (:3661) borra `KEY`, `.wizPausa` y `.wiz`. Tiene que borrar `.yaPagaste`. El borrador de la bienvenida (`.onb`) lo maneja `onbDraft` (:1859) y no cambia.
15. **El paso de la bienvenida.** Hoy es «Paso 3 de 3» (`total:3`, :1834); la v7.66 lo pasa a 3 de 4 (U6). El campo va en el paso del ingreso, sea cual sea su número (conflicto 5 de la v7.66).
16. **La fila del libro.** BETA-YAPAGASTE dice «una sola pregunta con los pagos de ese mes» y «a quien le pagan por día o sin fecha fija (el barbero) le falta otra pieza» (`DECISIONES.md:49` de `claude/investigacion-finerd`). Con la 3aB de la v7.66, «ese mes» es el que empieza. Con la pregunta 2 en A, el barbero tiene que escribir un día: lo que pierde es que la app no sabe que gana por día (U5 salió, T059). Con la 3 en B, «los pagos de ese mes» pasa a ser «lo que vence hasta tu próximo día de pago».
17. **Los logros sorpresa leen la fecha** (`s_early` :3141, `s_double` :3142, `s_dec` :3143). Un pago adelantado con fecha 30 no gana «Madrugador». Y26 los deja ir por la fecha del pago, como ya funcionan; K4 los deja fuera de su comparación.
18. **`monthEnd` devuelve `null` sin pagos del mes** (:2797), redondea el interés que falta a céntimos (:2799), no tiene el tope de la hoja, le suma el interés a una deuda sin fila (:2800) y reparte el mes siguiente con `S.budget` sin redondear. Para P1 no sirve: P1 es la hoja «Ya pagué» entera, aunque no haya pagos (N3, R1; versión 6, punto 1). App escribe la cuenta de P1 aparte; `monthEnd` queda como está. Hoy el «Terminás» de siempre usa ese `null` para volver al plan de siempre; eso no cambia: lo nuevo es solo para las filas del mes siguiente. La revisión de la v4 quitó el atajo dentro de `monthEnd` mismo y «Terminás» no se movió en ninguno de sus 60 estados (R6): App puede dejar el atajo en `monthEnd` y escribir la cuenta de P1 aparte, o quitarlo; con esos casos da igual.
19. **Fuera de esta versión, viene de la v7.61** (R11, estado 15 de la revisión de la v4). Una tarjeta al 51.51 % con un mínimo de ₡41,454 tiene ₡44,421 de interés (a mano: ₡1,034,847.18 × 51.51 % ÷ 12; el estado lo reproduje con las pruebas de la revisión): el mínimo no cubre el interés. Anotar lo que pide mueve «Terminás» de feb. 2032 a ene. 2032, porque la hoja no sube el saldo con el interés que no se pagó. No es de la v7.67 y no la toca. Queda para cuando se vuelva a mirar F3.

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que la v7.66 no cambia `paydays`, `monthPayments`, `monthSplit`, `monthEnd`, `payInt` ni `payConfirm` en lo que importa aquí. La v7.65 ya la comparé (versión 2). La v7.66 no existe todavía.
  - Que la copia que imita M1 (E8, E9, E11b, E11c, E12, E14, E15) se porta como M1 en lo que mido: saldos, filas, «Terminás», intereses de la hoja y racha. Guarda el adelanto con fecha del 1 del mes y suma los adelantados donde se arma la base y el fin de mes. Lo que lee la fecha de verdad (R6 a, el historial, los logros de fecha) no lo puede mostrar.
  - Que la hoja de la 1 B, con el monto sin tocar, guarda lo mismo que «Sí» con la 1 A. La hoja de la 1 B no existe: la imito con «Ya pagué» y el adelanto emulado, como la revisión.
  - Que en la pregunta 3 hay solo dos lecturas razonables de la 3aB de la v7.66.
  - Que el día de pago casi nadie ha pagado todavía lo del mes siguiente. No lo vi en personas.
  - Que una fila con candado sin monto se entiende. No lo vi en personas ni en pantalla.
- **Qué pesé más:** que la matemática no deje números malos en los datos de la persona. Después, que la tarjeta salga el día que te pagan (Y4, aprobada). Por eso la pregunta 4 trae la B (con candado): es la única que cumple las dos. La recomendada sigue siendo la D porque es más simple y nunca dice un monto que después no cuadra.
- **Dónde tengo dudas:**
  - **Entre la 4D y la 4B.** La revisión de la matemática se queda con E (hoy 4D) «por poco» y dice que puede estar defendiéndola de más, porque su informe anterior la movió ahí. La otra revisión pesa más que la 4D le esconde la tarjeta a quien no anota, que es para quien existe. Yo seguí a la de la matemática y dejé la B como la salida si Wilmer pesa más Y4. No sé cuánta gente anota tarde: no hay datos.
  - La 4B está emulada en E3 (E15, E15b) y en febrero (E12b), no más; la revisión, también en E3. Su texto («Primero anotá {month}.») es mío; a 320 está visto en Chromium (4B-3), no en iPhone.
  - P1 como la hoja entera (versión 6) lo escribí en `ejemplos767.py` desde la frase de N3, sin copiar las sondas; corrido en el PRO contra el oráculo de la revisión, 120 de 120 y 5 de 5. Las sondas son de la revisión y el oráculo usa la hoja de verdad, así que esto sí puede fallar; lo que no puede fallar es `ejemplos767.py` solo. El atajo no es solo de la 4A: con la 4D se rompe en febrero (E12).
  - Los 60 estados al azar de la revisión no traen compras a cuotas, deudas quitadas, plata extra, dólares ni el pago de antes del plan. Con dólares, el redondeo de P1 a céntimos no está corrido.
  - «El orden» con la 1 B está emulado (E14), no corrido con la hoja de verdad.
  - Con la 3 en A no apliqué la regla de P1 de la 3 en B. La revisión dice que se sostiene (R7).
  - Y25: no sé qué día cobra Wilmer.
- **Lo que comprobé, y lo que eso vale:**
  - `ejemplos767.py` corrió con la v7.64 (`f4a47a6`, md5 `c9c1d0b9e140d89d579ce63b2492b914`), sin errores de consola. E1 a E10 dan exactamente lo mismo que con la versión 4 (comparé el JSON entero de las dos versiones del script). Muestra qué hace la app; **no puede fallar contra el código**.
  - Corrí las pruebas de la revisión de la v4 (`sondas_v4.py` con 60 estados, `sondas_v4b.py`, `sondas_v4c.py`) y el script de la otra revisión (`cvsd.py`) contra la misma v7.64: dieron exactamente sus salidas guardadas. Los casos nuevos de `ejemplos767.py` (E11 a E15) dan sus mismos números con código mío.
  - En una cosa me aparté de las sondas a propósito: en E11b y E11c, «Sí» anota solo lo que trae la ventana de la 3 en B (el Préstamo de octubre y la Tienda de noviembre), no el Préstamo de noviembre, que vence el 20 y queda fuera. Los números que cita la revisión (₡39,000; el 1 de noviembre igual a lo que tiene que dar) no cambian.
- **Lo que no pude comprobar:** el iPhone; la letra angosta en las fotos; cómo se ve la tarjeta junto a las de instalar y de copia (en las fotos esas dos están apagadas); que la forma en cajitas le sirva a Wilmer (la propongo yo); M1 de verdad (solo una copia que lo imita); la hoja de la 1 B de verdad; la condición de espera de la 4D y el candado de la 4B en la app (no existen); los lugares de M1 que no emulé (conflicto 12); con qué frecuencia la gente anota tarde.
- **Sesgos posibles:** escribí desde lo que el código ya hace, y eso empuja a reglas que reutilizan funciones. Recomiendo B en la 1 en parte porque me gusta que la persona vea cada monto; A es más simple de usar. En la 3 recomiendo la opción que cuesta más. En la 4 seguí a la revisión que más números corrió; puede que pese de más lo que se puede medir (datos malos) sobre lo que no (quién deja de ver la tarjeta).
- **Fuentes (todas internas, ninguna externa):** el borrador y `ejemplos767.py` de `b3b4870`; el código de `proto/v764` @ `f4a47a6`; las dos revisiones de la v4 (la de la matemática, con sus pruebas, y la del otro modelo, por el resumen que me pasaron; su archivo no lo tengo); la revisión de la v3 (`v767-revision-yapagaste-2026-10-20.md:57`, el tope); `cvsd.py` (un script de otra sesión: sirve como caso, no como prueba).
- **Regla 11 (skills):** revisé la lista. Usé `design:ux-copy`, a medias, para el texto nuevo de la fila con candado (sus principios: claro, corto, que empiece con un verbo; no usé su formato de salida ni guías de marca, porque no hay conectores). No aplicaban: `artifact-design` y `artifact-capabilities` (esto no se publica como página), `dataviz` (no hay gráficos), `docx`, `pdf` y `pptx` (es Markdown en el repo), `think-before-you-build:bearing-check` (no es una decisión de inversión) y los de seguridad, backend y tiendas de apps.
- **Regla 12:** esta versión 5 **no** está revisada y queda congelada hasta que la v7.70 PRO esté construida. Lo marcado **[cambia una regla]** vuelve a la revisión de la matemática cuando se descongele. Las comprobaciones de §5 no están escritas ni vistas fallar. Antes de mostrarlo a Wilmer: esa ronda y el agente `revisor-entrega`.

---

## Cambios de la versión 4 (20 oct)

Con los nombres de entonces: la 3a, la 3b y la 4 son ahora la 3, la 4 y la 5; la 3b C, D y E son la 4A, la 4C y la 4D.

Cada punto dice qué hallazgo arregla. **[cambia una regla]** marca lo que cambia una regla o una letra recomendada: eso vuelve a la revisión.

**Letras recomendadas.** Antes: «1B 2A 3B (3 segunda parte: C, y E con 1A) 4A». Ahora: **«Todo lo recomendado: 1B 2A 3aB 3bE 4A»**.
- La 3b pasa de C (con E si la 1 es A) a **E** **[cambia una regla]**. Por qué: con la regla nueva de 3aB (punto 1), E ya no aparta a quien cobra el 15: solo espera cuando algo quedó atrás de verdad. Y el costo de C con «Sí», bien corrido, es peor que lo que decía la v3 (punto 2), con la 1 en A y también en B. Con la 1 en C, la 3b recomendada es C.
- Las otras letras no cambian.

**De la revisión de la matemática (B):**
1. **B1 · [cambia una regla]** Con la 3a en B, las filas del mes siguiente salen de **P1**: lo que pediría el día 1 si pagás lo de este mes que trae la tarjeta. Y7 (la 3b) vale solo para **lo que quedó atrás**: lo del mes de hoy que venció antes de que empezara la ventana y no está anotado. Corrido sobre la emulación (E9): con P2 (la v3), el Préstamo queda a medias por ₡27,433 el 1 de noviembre, en los dos órdenes; con P1, queda pagado en los dos órdenes. Con la 3a en A, la 3b sigue valiendo para todo lo que falta del mes de hoy; la pregunta 3a ya dice que, con el día 15, eso pasa todos los meses (N1, N2, N3, Y7, Y8, K2, K3, preguntas 3a y 3b).
2. **B2** El costo de 3b C con «Sí» estaba mal. Corrido sobre la emulación (E8c): nada queda a medias. La Visa de octubre (₡45,000) solo baja ₡17,000 de saldo, y `payConfirm` (:2702) guarda **₡28,000 como intereses**. Son ₡26,000 más que el interés de verdad, que no bajan ninguna deuda ni cuentan como horas. Y el Préstamo recibe ₡35,000 y no ₡62,433. El costo de D sí estaba bien (E8d). Nuevo, corrido sobre la emulación (E8e): con D, si la Visa de octubre se anota después, la Visa queda en **₡1,433** que no se deben (N3, N4, pregunta 3b).
3. **B3 · [cambia una regla]** F1′ b vale para **toda deuda**, no solo para las filas pagadas: el fin del mes de hoy suma el capital de los pagos adelantados de esa deuda, tenga la fila pagada, sin pagar o sin fila. Corrido sobre la emulación (E8c): con la regla de la v3, «Terminás» pasa de oct. 2027 (13) a sept. 2027 (12) el 30 de octubre; con la de la v4 no se mueve. E1 no cambia (N4; K4 gana E3 con «Sí»).
4. **B4** K4: cada mutación tiene ahora un caso donde se ve en pantalla, o dice que no lo tiene. «La base de `payInt` por fecha» e «`insLeft` por fecha» usan un pago adelantado **a medias** (₡30,000 con ₡10,000 de intereses): la hoja del 3 de noviembre arranca en ₡16,145, y con la mutación en ₡15,545 (E8b). «F1 sin "o después"» se ve con E3 y «Sí» (E8c). «`monthEnd` sin sumar» se ve con E1 (ago. 2028 → jul. 2028, E8a) y con E9. La lista de lugares de M1 (conflicto 12) suma `monthPayments` (:1793), `monthBase` (:2793) y `d1State` (:1778).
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
4. **`payInt`:** la base también agrupa por fecha (:2692); se agregó a la lista de N4 y al conflicto 12, con su mutación en K4. Ya no dice «Lo que cambia es `here`».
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
