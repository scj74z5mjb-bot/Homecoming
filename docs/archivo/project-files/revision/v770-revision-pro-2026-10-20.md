# v7.70 PRO, borrador versión 3: revisión de la matemática

**Hora:** 20 oct 2026, 01:57 UTC (19 oct, 7:57 p. m. en Costa Rica). Solo lectura, sin subagentes.
**Modelo y esfuerzo, comprobados con `get_session` a las 01:35 UTC:** `session_context.model` = `claude-opus-5-5[1m]`, `external_metadata.last_served_model` = `claude-opus-5-5`, `effort_level` = `xhigh`.
**Pruebas mías:** `/mnt/project-files/revision/v770-pruebas/` (ver su `LEEME.md`). El modelo (`modelo770.py`) sale de pro-reglas §3 y de la sección 2 del borrador, no del JS del PRO, que no existe. De la app solo copia `numS`, porque R2 la nombra; la copia calza con la de la app en 24 de 24 cadenas (`numS_cruce.js`).

## Lo que App necesita para armar la tanda

**Nada bloquea.** Hay 8 cosas que conviene arreglar. Tres están en texto que Wilmer va a leer (6, 7 y 8): conviene arreglarlas antes de mandarle la tanda. Las otras 5 son del spec y de las pruebas.

## Conviene arreglar

1. **N6 no dice lo de R10 «Sin deudas con saldo, dA = 0»** (pro-reglas l. 191). El borrador saca `dA` de las filas también sin deudas con saldo. En el control de M29 eso da `dA` ₡300,000 y cajitas −₡200,000 / ₡500,000 (corrido, `m29.py`). Con la letra de R10 da `dA` = 0 y ₡100,000 / ₡200,000. Hay que elegir una y decirla en N6, en T10 y en el caso «sin deudas con saldo» de C6.
2. **N5: sin deudas con saldo, la barra de deudas no siempre va llena.** El borrador dice que va llena. Corrido en la v7.64 (`sonda_k5.py`, estado 4): la última deuda se pagó el 30 set (el día de pago) y hoy es el 10 oct. `monthPayments()` da 0 filas, `debt` = ₡50,000 y Tu mes dice «Pagadas este mes ✓ −₡50,000». La barra Σ (`paidTotal` + `part`) ÷ `debt` daría 0 %. La causa: las filas cuentan el mes del calendario y `debt` cuenta desde el último día de pago (`:1755–1757`). Pasa justo cuando alguien paga su última deuda el día de pago. Arreglo de una línea: sin deudas con saldo, la barra va llena siempre que la fila sale (o el numerador es `monthParts().paid`). K16 tiene que nombrarlo.
3. **M17 no se ve con 2 ≤ d ≤ 6.** El borrador dice «falla después de las 12:00 con d ≥ 2». Con d menor que 7, la cajita y la hoja dicen «Hasta el {día} · unos ⌊r ÷ st⌋ × st»: ese monto no usa d. En los 44,640 minutos de octubre (día de pago 30), M17 cambia d en 21,570, todos desde las 12:01. La cajita cambia solo cuando d ≥ 7. Lo demás del borrador está bien: a las 12:00 en punto no cambia, el día antes del pago `máx(1, …)` lo tapa, y `Math.ceil` sin la medianoche da 0 diferencias. **El caso de C3 tiene que ser a las 15:00 con d ≥ 7.** Con d = 7 la cajita cambia de forma («Por semana» pasa a «Hasta el»). Con d de 2 a 6, M17 solo se ve si la prueba compara la cajita de los días con el d del modelo (y eso pasa solo si el PRO usa `daysToPayday()`).
4. **C3: «7 × por día = 6,999» no existe.** 7 × por día es múltiplo de 7. El borde del millar va con por día ₡999 (6,993 → ₡6,000) y ₡1,000 (7,000 → ₡7,000). Lo mismo en pro-reglas l. 413.
5. **K5 está mal en la deuda «cubierta».** Dice: «Una cubierta no entra en `dA` y queda en `dB`». Corrido (estado 1): pago de la bienvenida de ₡60,000 el 3, que cubre el mes de la Tarjeta. `d1State` da `covered`, `debt` = ₡50,000, y `monthPayments()` devuelve **una fila de deuda quitada con ese pago** (vence el 3, ₡60,000). La cuenta de N6 da `dA` = mín(₡50,000, ₡60,000) = ₡50,000 y `dB` = 0: pesa en la primera, no en la segunda. Sin el `mín`, `dB` = −₡10,000. **Es un segundo caso para M29**, más común que el de la deuda quitada (lo atrapa: ₡50,000 / ₡500,000 contra ₡40,000 / ₡510,000).
6. **T10 (lo lee Wilmer): «la Tarjeta, que vence el 20, lleva ₡50,000 al mes».** Ese mes la fila de la Tarjeta pide **₡20,000** (su mínimo; `m29.py` y `sonda_k5.py` lo dan). Los ₡300,000 de la deuda quitada se comieron el pago del mes. Los ₡50,000 son el pago al mes de todas las deudas. Propuesta: «el pago al mes es ₡50,000 y a la Tarjeta, que vence el 20, le faltan ₡20,000: los ₡50,000 van del 1 al 15 y esos ₡20,000 no pesan del 16 en adelante». El mismo arreglo en N6.
7. **P3, renglón 2 A (lo lee Wilmer): «es exactamente lo que elegiste» no es exacto.** La A suma algo sin fuente: «algo anotado» = algo que resta (`Gh > 0`). Leída al pie, 12 A también saca la frase con un gasto de Comida que no resta. En el caso 2, con ₡2,500 de Comida, la letra pura no da «Pasá…» y la A del borrador sí. Propuesta: «Es la letra de 12 A. Que cuente solo lo que resta en la cajita lo propongo yo.»
8. **El borde `free = 0`.** K16 dice que la línea del total sale con `free ≥ 0`. N2, N5 y C5 dicen `free > 0`. Con `free` = 0 y `G` = ₡5,000, saldría «No alcanza por ₡5,000» debajo del total, pero no la cajita: el invariante de C5 se rompe. Propongo `free > 0` también para la línea. Falta decir otra cosa: si con `G` = 0 sale «Gastaste ₡0». Lo básico la esconde con `B` = 0; el total no lo dice.

## Notas

9. **M27 no falla con los casos fijos de C6:** ninguno tiene ahorro al mes. La atrapan el plan de N2 en C7 y los casos al azar. Con el caso «vencen el 15, 16 y 31» más ₡200,000 de ahorro, falla.
10. **M26 necesita el pago a medias o de más en una deuda que vence el 15 o antes.** Si no, `dA` no cambia. Corrido: estados 5 y 3.
11. **M9, M10 y M12:** con el gasto del borde en Comida y `B < ess`, la cajita no cambia; solo cambia «Gastaste {B}». C2 tiene que decir qué lee, o poner esos gastos en Gustitos.
12. **M24 y M25 dependen de las fechas y de `free`.** M24 necesita una entrada entre el 1 y L (día de pago 15, hoy 20, entrada el 10), o justo en L cuando L es del mes anterior. «Antes y después de L» no alcanza. M25 necesita `free ≤ 0`, y C5 no lo lista (está en C3).
13. **M7:** el caso tiene que ser justo ₡1,000,000,000,000. Con 10¹³ o más, M7 no se ve.
14. **T10, «pesa el día que la pagaste»:** una deuda quitada con dos pagos va entera al día del primero de la lista, no al más viejo. Corrido (estado 6): ₡10,000 el 20, anotado primero, y ₡30,000 el 5. La fila vence el 20 y lleva ₡40,000. O se dice así, o se cuenta cada pago en su fecha.
15. **K5, más preciso:** la parte del plan solo falta en las filas pagadas. En toda fila sin pagar, `amount + part` ya es la parte del plan (`:1742`, `:1745`). Corrido: en el estado 5, ₡70,000 + ₡10,000 = ₡80,000, la misma que sin pago (estado 3b). Con un pago de más (estado 3: A pagada ₡120,000, su parte ₡80,000), sin el campo nuevo `dA` = ₡100,000 y B, que vence el 25, no pesa en la segunda; con el campo, ₡80,000 / ₡20,000. Ojo: `m29.py` usa `paidTotal` en las filas pagadas, que es la cuenta sin el campo.
16. **Una opción para quitar el «Ojo» de T10 (sin fuente, como la de App).** Primero las deudas vivas, cada una en su quincena. Lo que quede del pago del mes va a las filas de las quitadas que vencen el 15 o antes. Usa las mismas filas de `monthPayments()`. En los 8 estados de `sonda_k5.py` da lo mismo que R10. En el de M29 da ₡70,000 / ₡480,000, y los ₡20,000 de la Tarjeta pesan en la segunda (`t10_vivas.py`). El `mín` de R10 protege solo a las deudas de la primera quincena. Con la deuda viva el 10 y el pago a la quitada el 18 (estado 7), R10 ya da lo justo. El costo es una oración más en T10. Decide App.
17. **R2 deja que el número de antes de la marca empiece pegado a «/» o «:».** Sin monto después, «… 14:32 CRC» anota ₡32 y «… 05/10/2026 colones» anota ₡2,026. Ningún aviso real debería venir así. Si se quiere cerrar, la regla del final vale también para el principio.
18. **N2 nombra el ₡0 solo con d ≥ 7.** Con d < 7 y 0 < r < ₡1,000, sale «Hasta el {día} · unos ₡0». T6 lo cubre en palabras.
19. **P3, foto 3:** con nada anotado, la cajita dice «queda, con lo anotado». Es texto, no cuenta.

## R7 paso 6 (K4): App tiene razón

Con r = ₡5,000 y d = 20: ⌊5,000 ÷ 20⌋ = 250; 7 × 250 = 1,750; ⌊1,750 ÷ 1,000⌋ × 1,000 = **₡1,000**. Con r = ₡5,000, ningún d de 1 a 31 da ₡0. Con d = 20, el último r que da ₡0 es ₡2,859 (₡2,860 da ₡1,000). Un ejemplo bueno: r = ₡2,000 y d = 20.

## Mutaciones M1–M30: ¿fallan de verdad?

Cada una corrida en mi modelo, con los casos que el borrador pone en C1–C6. «Sí» quiere decir que al menos un caso de la lista cambia lo que se ve.

| M | ¿Falla? | La atrapa | Ojo |
|---|---|---|---|
| M1 | Sí | 15 de 30 casos de C1 («₡3 200» → 3) | |
| M2 | Sí | «Tarjeta 4321 ₡6,450» (→ 4321) y «el 05/10/2026 CRC 6,450.00» (→ 2026) | |
| M3 | Sí | «PASEO COLON 2» (→ 2) | |
| M4 | Sí | «CRC 05/10/2026» (→ 5) y «CRC 14:32» (→ 14) | |
| M5 | Sí | «₡6,50» (6 contra 7) | |
| M6 | Sí | el aviso con la app en $, €, £ y MX$ | |
| M7 | Sí | ₡1,000,000,000,000 | nota 13 |
| M8 | Solo leyendo el DOM | `<img onerror>` | un modelo de números no lo ve |
| M9, M10, M12 | Sí | el gasto de L − 1, de mañana o de L | nota 11 |
| M11 | Sí | cualquier gasto de lo básico | |
| M13 | Sí | 11 de 14 (no el día de pago) | |
| M14 | Sí | 3 de 14 (por día al más cercano) y 5 de 14 (semana al más cercano) | |
| M15 | Sí | d = 1 y d = 6 | |
| M16 | Sí | 7 de 14 | |
| M17 | A las 15:00 sí; a las 9:00 no | d = 7, 8, 10, 20, 28 y 31 | **arreglo 3**: d = 2 a 6 no |
| M18 | Sí | 9 de 14 | |
| M19 | Sí | hoy lunes con gastos de la semana anterior | el domingo no puede |
| M20 | Sí | 3 de 3 | |
| M21 | Sí | gastos de lo básico en la semana | |
| M22 | Sí | la semana que cruza el día de pago | |
| M23 | Sí | el pago a medias | |
| M24 | Sí, con fechas precisas | entrada el 10 con día de pago 15; o entrada en L | nota 12 |
| M25 | Sí, con `free ≤ 0` | | nota 12 |
| M26 | Sí | pago a medias o de más que vence el 15 o antes | nota 10 |
| M27 | **No con C6** | sí con C7 y al azar | nota 9 |
| M28 | Sí | lo básico impar | |
| M29 | **Sí** | la deuda quitada con la Tarjeta (−₡200,000 / ₡750,000) y la cubierta (arreglo 5) | sin la Tarjeta, no (control) |
| M30 | **Sí** | la deuda que vence el 15 (₡270,000 / ₡240,000 contra ₡300,000 / ₡210,000) | |

**M30 de la versión 1** («sin `dueThisMonth`») no podía fallar: `dueThisMonth` (`:2883`) solo mueve días de 29 a 31 al último del mes, siempre del lado de la segunda. La de la versión 3 sí falla.
**`m29.py`:** corrido contra la v7.64 (`APP_HTML`, md5 de arriba): sus `assert` pasan. Con la Tarjeta, `debt` ₡50,000, `free` ₡550,000, filas ₡300,000 (vence el 5) y ₡20,000 (vence el 20). Que la mutación «falle» se ve en la cuenta, no en la app: la cajita no existe todavía (el borrador lo dice).

## N1–N9 y C1–C7: lo que calza

- **N1/C1:** mi lector de R2, escrito aparte, da el monto de las 18 filas de pro-reglas l. 432–449. También da el de «₡6,50», «₡ 6 450» con espacio duro, «colones 3 200» y «Pagó en colones.».
- **N2/N3:** el ejemplo (₡430,000; «Hasta el 30 · unos ₡615,000» con d = 5), d el día de pago = 31 y el día antes = 1. En 200,000 casos al azar: semana × d ≤ 7r, «Hasta el» ≤ r y múltiplos de 1,000, con 0 fallas.
- **N4:** el lunes y los cuatro bordes de C4.
- **N6:** q1 + q2 = `free` en 200,000 casos al azar y en los 11 de C6. El ₡400,001 da ₡200,000 y ₡200,001.
- **N7/N8:** los ejemplos 1 y 2 de R10b (cajitas ₡300,000 y ₡335,000; `Gh` ₡50,000). Lo básico ₡400,001 con Comida ₡200,001 desde el 16 da `Gh` = 0 (M40 da 1).
- **N9/P3:** las cinco fotos de P3 y los tres casos de N2 (₡450,000 y ₡520,000) dan lo que dice el borrador, con A y con B.
- **C7:** lo que pide sobre P3 está bien hecho: los casos fijos de P3 entran cuando Wilmer conteste.

## K16: los choques con la v7.65

Revisado contra el borrador de la v7.65 en `f3cc49b` (6n.4 y 6n.7). `proto/v765` no está en `origin`, así que no vi los commits `adf3b80` ni `286c43f`. Lo de K16 calza con el borrador: lo básico no cambia en 6n.4; «Pagadas {n} de {m}» y «Por pagar» cuentan filas y la barra cuenta plata; el ahorro y su barra salen de la misma suma desde L (`fundDone`, `:2020`); «Qué podés mover ›» va con `free < 0` (el rótulo es `mn_short` con `free < 0`, `:2029`). Faltan tres cosas:
- Sin deudas con saldo: «Pagadas este mes ✓» con la barra vacía (arreglo 2).
- El borde `free = 0` (arreglo 8).
- Con un pago de más, la barra va llena y la línea dice «Pagadas 1 de 2» (estado 3). N5 ya lo dice; K16 puede repetirlo.

## P3: mi lectura (decide Wilmer)

- **Renglón 2: la letra de 12 A es la A.** «Sale solo si q1' alcanza» con q1' < 0 no se cumple. La B va más allá, y App lo dice bien.
- **Aun así, yo también elegiría B.** Tengo tres razones:
  - La razón de 12 A, «nunca contradice la cajita de al lado», se cumple con B. La condición «solo si q1' alcanza» se escribió para el único caso que la página mostró (q2 < 0, pasar de la primera a la segunda).
  - **Con B, hasta el 15, la frase sale solo de los dos números que se ven.** Con A no. Corrido: las cajitas «−₡50,000» y «₡500,000» salen en el caso 2 sin nada anotado y en otro plan (q1 = 0, una deuda de ₡100,000 que vence el 10) con ₡50,000 de Gustitos. Con A, la primera muestra «Pasá ₡50,000…» y la segunda no, aunque se ven iguales. Con B, las dos muestran «Pasá ₡50,000…».
  - Con A, la frase se va con el primer gasto que resta (₡2,500), justo cuando falta más.
- **En contra de B:** no es lo que Wilmer leyó, y su regla dice que un cambio a lo aprobado va en tarjeta nueva. P3 es esa tarjeta: está bien que se pregunte.
- **Renglón 1 («no alcanza»):** la página de 12 A ya decía que sale «en las dos opciones». Preguntarlo otra vez no daña. Recomiendo A, como App.
- **Hay una tercera lectura.** Es la letra sin el marco de la pregunta: hasta el 15, nunca sale con q1' < 0, haya gastos o no. Deja el caso 2 sin frase toda la primera quincena: es el costo que la versión 2 había descrito. No propongo sumarla a la tanda. Pero por eso la A del borrador no es «exactamente» lo que eligió (arreglo 7).

## Errores míos en esta ronda

- La primera versión de `sonda_k5.py` no leía Tu mes (el selector de la pestaña estaba mal) y la del servidor dejaba el registro de pedidos. Las arreglé antes de usar las salidas.
- Mi primer «pago de más» (₡80,000) era igual a la parte del plan: no probaba nada. Lo cambié a ₡120,000 (estado 3).
- En `mut770.py`, M17 a las 9:00 salía como falla, pero es lo esperado. Lo dejé como comprobación.

## Cómo llegué aquí

- **Qué supuse:**
  - Que «falla de verdad» quiere decir que un caso de la lista del borrador cambia lo que se ve. El PRO no tiene código, así que cada mutación se corre en mi modelo, no en la app.
  - Que lo que se ve es la cajita, su hoja, las líneas de las barras y las dos cajitas de la quincena.
  - Para M24, M26 y C2 elegí fechas y grupos propios, porque el borrador no los fija. Ahí digo cuáles atrapan y cuáles no.
- **Qué pesé más:** que una comprobación que no puede fallar no sirve (M17, M27), y que los números que Wilmer va a leer estén bien (T10, P3).
- **Dudas:**
  - En el arreglo 1 no sé cuál quiso App: la letra de R10 (`dA` = 0) o la cuenta con filas. Las dos cumplen q1 + q2 = `free`.
  - En el arreglo 2 no sé si App prefiere «llena siempre» o `monthParts().paid`. Dan lo mismo en mis estados.
  - En P3 mi lectura coincide con la de App. Puede ser sesgo: leí su argumento antes de armar el mío. Para mirarlo aparte, busqué un caso que App no tenía (dos pares de cajitas iguales).
  - No vi `proto/v765`.
- **Fuentes:** solo el repositorio (`f3cc49b`, `f4a47a6`), la tanda en `/mnt/project-files/app/tanda/preguntas.md` y corridas propias. No usé fuentes externas.
