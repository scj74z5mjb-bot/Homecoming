# Revisión K038 (C2) · xhigh · 6 nov 2026

Rama `proto/k038` (2b685b99), contra la v7.105 (2b8dc652). Solo leí. No toqué el repo.
Chromium 1243. **No comprobado en iPhone ni en Safari.**

## En corto

- **C2 hace lo que dice en casi todo.** Medí 4,000 estados míos, leyendo pantallas. Tu mes partido queda igual a la hoja. Nada más se mueve: ni Hoy, ni Deudas, ni Progreso, ni el resto de Tu plata, ni la hoja, ni «Por día», ni la quincena.
- **Pero en lo que se ve, C2 es 6bd.4.** Es lo que rechazaste el 6 nov a las 05:13. Cuando Tu mes parte la fila, los dos números son los mismos que proponía 6bd.4. El margen de ₡0,50 por fila sigue ahí. Lo único distinto es cuándo se parte la fila.
- **Algo que no sabías al rechazar 6bd.4:** ese margen ya está en la v7.105. Si no está en «Pagado», cae en «Por pagar». Con todo pagado, cae en «Pagadas este mes ✓». Rechazar C2 no lo quita. Solo lo deja en otra fila.
- **«0 desajustes» no es cierto (B1).** Puede llegar un pago con fecha futura (de un archivo o de otro reloj) sin nada pagado antes de hoy. Entonces Tu mes dice «Por pagar −₡565,447» y la hoja dice «Por pagar ₡510,144». Pasa en la v7.105 y sigue igual con C2. La medición del autor no comparaba esa pareja, aunque tiene 3 casos así en sus propios datos.
- **La prueba `k038test.py` deja pasar ese desajuste y además rechaza el arreglo (B2).** Atrapa mis cinco mutantes. Pero un arreglo de B1 la hace fallar.
- **«No hay forma» de que todo sea exacto y sume: es cierto solo si los montos se muestran sin céntimos (B4).** Mostrando céntimos sí hay forma. Es un cambio grande. Abajo están las opciones.
- **Aparte, viene de antes y es más serio (A1).** Algunas filas piden menos que la cuota o el mínimo del banco. Si pagás lo que trae «Ya pagué», quedás corto por céntimos (o por ₡1) y la fila sale ✓. Pasa hasta en el ejemplo del spec. C2 no lo causa ni lo arregla.

---

## 1 · ¿C2 es lo mismo que 6bd.4?

**Sí, en los números que ves.** Comparé el código de 6bd.4 (43c3f233) con el de C2 (a7125ec9).

| | 6bd.4 (retirado) | C2 (propuesta) |
|---|---|---|
| «Pagado ✓» de Tu mes | lo que muestra cada fila, sumado (= «Pagaste» de la hoja) | igual |
| «Por pagar» de Tu mes | el total del mes menos eso | igual |
| Cuándo se parte la fila | si lo de la hoja está entre ₡1 y el total | además, lo pagado redondeado una vez tiene que estar entre ₡1 y el total |

Esa condición extra cambia solo dos casos raros:
- La tarjeta pagada con el mínimo exacto del banco (₡66,684.33): 6bd.4 partía la fila en «Pagado −₡169,874 · Por pagar −₡1». C2 deja una sola fila, «Pagadas 3 de 4 −₡169,875», como la v7.105.
- Lo pagado este mes solo con fecha futura: 6bd.4 partía la fila igual que la hoja. **C2 no la parte y queda distinta de la hoja.** Es B1.

**Qué ves.** Tomo el ejemplo de 6bd.3: pagaste ₡100.50 de la cuota del celular y ₡50.50 de la tele. Más la tarjeta.

| | Tu mes | La hoja «Pagos de este mes» | El historial de cada deuda |
|---|---|---|---|
| v7.105 | Pagado ✓ −₡151 · Por pagar −₡25,151 | Por pagar ₡25,150 · Pagaste ₡152 | ₡101 y ₡51 |
| C2 | Pagado ✓ −₡152 · Por pagar −₡25,150 | igual | igual |

En el banco pagaste ₡151.00. Con C2, ninguna pantalla dice ₡151. Todas dicen ₡152.

**Lo nuevo frente a 6bd.4: el margen ya está en la v7.105.** El total de deudas del mes (T) suma las filas, cada una redondeada. Eso está aprobado (6l R, 6y.1). Si T no cambia, «Pagado» + «Por pagar» = T, y una de las dos filas carga el redondeo:

- **Seis cuotas de ₡10,000.50 pagadas exactas, y la tarjeta (₡25,000) sin pagar.** Pagaste ₡60,003.00. A la tarjeta le faltan ₡25,000.
  - v7.105: «Pagado −₡60,003» (exacto) y «Por pagar −₡25,003». Te dice que te faltan ₡3 que no debés. La hoja dice ₡60,006 y ₡25,000.
  - C2: «Pagado −₡60,006» (₡3 de más) y «Por pagar −₡25,000» (exacto). Igual que la hoja.
- **Todo pagado (A1 de la revisión 2): ₡100.50 y ₡200.50.** Pagaste ₡301.00. La v7.105 ya dice «Pagadas este mes ✓ −₡302». C2 no cambia eso. Medido: con todo pagado y céntimos, en 16 de 176 estados (9 %) esa fila no es lo pagado redondeado una vez. Pasa en las dos versiones.

Entonces la pregunta honesta no es «¿aceptás el margen?». El margen ya está. La pregunta es **en qué fila querés que caiga**: en «Pagado», igual a la hoja (C2), o en «Por pagar», distinta de la hoja (v7.105). Si querés que no esté en ninguna, hay que cambiar T o mostrar céntimos (punto 4).

## 2 · Mi medición, aparte de la del autor

**Cómo.** Escribí mi propio generador y mi propio lector. No usé `gen.py` ni `leer.js` del autor.
- Los estados los arma la misma app (v7.105). Cada pago se anota con `payCommit`, la función de «Ya pagué», con los intereses y la póliza que la hoja trae por defecto (a veces escritos a mano con céntimos). «Sí, era todo» solo sale cuando la app lo pregunta.
- Tipos de pago: lo que trae «Ya pagué», el monto exacto del banco, a medias, en dos partes, de más, «Sí, era todo», extra, del mes anterior, la deuda que termina este mes, deudas quitadas, pagos de la bienvenida con y sin «¿A qué deuda fue?».
- Días: del 1 al último del mes, en oct., nov. y dic. de 2026 y feb. de 2027. Seis días de pago distintos. 26 % en inglés. Quincena del PRO en 1,097 estados.
- Familias: R, realistas (2,815; 1,068 con algún pago con céntimos este mes). N, sin un céntimo (583). F, R más pagos con fecha futura (572 con fecha futura; 30 sin, porque era fin de mes).
- El mismo estado, el mismo reloj (10:00 en Costa Rica) y el mismo `Math.random` en las dos versiones.
- Leí lo que se ve: Hoy (la tarjeta del pago, «Ya pagué», las cajitas), Deudas, Tu plata (arriba, «Por día», Tu mes fila por fila y el total), Progreso, la hoja «Pagos de este mes», la hoja «Por día», la quincena (cajita y hoja), el Historial de pagos y el historial de cada deuda.
- **¿Mi prueba puede fallar?** Sí, de dos maneras. Con la v7.105 ve el desajuste de K038. Y con un mutante que mueve T, ve moverse Hoy, Tu plata, «Por día» y la quincena (22 de 200 estados).

**Lo que cuadra y lo que no** (estados donde la pareja no cuadra):

| Pareja | v7.105 | C2 |
|---|---|---|
| Tu mes partido = la hoja (K038) | R 54 de 2,815 (1.9 %; 5.1 % de los que tienen pagos con céntimos) · N 0 · fecha futura 365 de 572 | **0** |
| Tu mes con una sola fila «Por pagar» = «Por pagar» de la hoja | 23 (todos con fecha futura) | **23 (igual)** |
| «Por pagar» de la hoja = suma de las filas pendientes | 0 | 0 |
| «Faltan» = monto de su fila; ninguna pendiente en ₡0 | 0 | 0 |
| Hoy y «Ya pagué» = la primera fila pendiente | 0 | 0 |
| Te llega − filas de Tu mes = total; total = arriba = Hoy | 0 | 0 |
| «Por día»: cajita = hoja | 0 | 0 |

**Qué se mueve de la v7.105 a C2.** Solo las filas «Tus deudas» de Tu mes. Se movieron en 419 estados, justo los 54 + 365 donde K038 no cuadraba. En ningún otro estado se movió nada: Hoy, Deudas, Progreso, Tu plata sin esas filas, la hoja, «Por día», la quincena y los historiales quedaron iguales letra por letra. El código lo confirma: el único cambio es `dRp` y `dTwo` en `moneyTop`, y `mpSplit` es la misma cuenta que ya tenía la hoja.

**Cuánto se mueve.**
- Sin fecha futura: ₡1 abajo en 24 estados y ₡1 arriba en 30.
- Con fecha futura: hasta ₡426,248 (el estado 3975).
- «Pagado» de C2 frente a lo pagado redondeado una vez (R con céntimos, fila partida): igual en 830 de 884. ₡1 distinto en 54 (6.1 %).
- **«₡2 como mucho» no es un tope.** Es lo más grande que salió en la muestra. El tope es más o menos ₡0,50 por cada deuda con céntimos en el mes. Con las seis cuotas de ₡10,000.50, C2 dice ₡3 de más (y la v7.105, ₡3 de más en «Por pagar»). Ver B3.

## 3 · El pago con fecha futura

**Cómo entra.** Desde la app no entra: la fecha de «Ya pagué» y la de «Me cayó plata extra» no pasan de hoy (`okDate`). Entra por tres caminos:
- Restaurar un archivo de respaldo hecho en un teléfono con otra fecha. `okFile` no revisa que la fecha de un pago no sea futura.
- El respaldo entre teléfonos (6j). En la beta está escondido (`HC_RESPALDO`). La pareja en otro huso horario, o un reloj adelantado, mandaría fechas de mañana. `okShared` tampoco lo revisa.
- El mismo teléfono con el reloj adelantado cuando se anotó el pago, y después corregido.

**Qué muestra cada versión.** El saldo de la deuda ya bajó con ese pago. La hoja, T, Hoy y las filas lo cuentan como pagado. Lo pagado redondeado una vez (`pm`, que la v7.105 usa para «Pagado») no lo cuenta (`p.date<=now`).
- v7.105, con algo pagado antes de hoy: «Pagado» de Tu mes deja afuera ese pago. Queda distinto de la hoja por el monto entero (hasta ₡426,248 en mi muestra).
- C2, con algo pagado antes de hoy: Tu mes = la hoja. Para mí eso es un arreglo, no un movimiento malo.
- **Las dos, sin nada pagado antes de hoy (B1):** Tu mes no parte la fila y dice «Por pagar −T». La hoja dice «Por pagar» = T menos ese pago.

**¿Es un defecto aparte?** Sí. Hay que decírselo a Wil, se elija lo que se elija con K038. En la v7.105 que está en la beta, un pago con fecha futura hace que Tu mes y la hoja digan cosas distintas por el monto entero del pago. Es raro: hay que restaurar un archivo o cambiar el reloj. Arreglos posibles (decide Wil):
- (a) Contar en `pm` los pagos del mes con fecha futura, como ya hacen el saldo y la hoja. Es el arreglo más chico.
- (b) Al restaurar o recibir, pasar una fecha futura a hoy. Cambia lo guardado.

## 4 · ¿De verdad no hay forma de que todo sea exacto y además sume?

**La frase de 6bg.3 está bien acotada.** Dice «con T como está aprobado». Si nada más se puede mover, la conclusión es forzada: la hoja tiene que sumar T y sus filas pendientes no cambian, así que «Pagado» tiene que ser lo que la hoja ya dice. C2 es la única salida dentro de esa regla.

**El título exagera.** «No hay forma de que todo sea el exacto redondeado una vez y además todo sume» es cierto **solo con montos sin céntimos en pantalla**. El problema no es de C2: es de redondear a colones. Basta un ejemplo: dos filas pagadas de ₡100.50 y ₡200.50 muestran ₡101 y ₡201. Suman ₡302, pero lo exacto redondeado una vez es ₡301. Si se muestran céntimos, todo es exacto y todo suma.

Otras dos cosas sobre 6bg.3:
- El contraejemplo 1 (₡1,000.49) se apoya en otro defecto: la cuota se redondea hacia arriba y queda «Faltan ₡1». No sirve para probar la imposibilidad. El contraejemplo 2 sí sirve.
- La premisa «las filas son exactas» tampoco se cumple siempre. En el ejemplo de 6bd.3, la fila de la tele dice «Faltan ₡149». Lo que falta de verdad para la cuota es ₡150.00 (ver A1).

**Las opciones reales:**

| Opción | Qué ves | Lo que cuesta |
|---|---|---|
| 0 · Dejar la v7.105 | Tu mes ≠ la hoja por ₡1 en 1.9 % de los estados realistas (5 % con céntimos), y por el monto entero con fecha futura | El margen queda en «Por pagar» o en «Pagadas este mes ✓». Dos pantallas con dos números para lo mismo |
| 1 · C2 (arreglando B1) | Todas las pantallas dicen lo mismo | «Pagado» puede quedar ₡1 (o ₡0,50 por deuda con céntimos) por encima o por debajo de lo que pagaste en el banco. Es lo que rechazaste en 6bd.4 |
| 2 · C1, «céntimos exactos» (medida por el autor) | «Pagado» es lo pagado redondeado una vez | Mueve «Lo que te queda» ₡1 en Hoy, Tu plata y el total. Salen filas con «Faltan ₡0». Una fila pagada no coincide con su historial. Cambia un número aprobado |
| 3 · Mostrar céntimos cuando hay céntimos | Todo exacto y todo suma: ₡100.50, ₡200.50, «Pagaste ₡301» | Es la única opción que cumple las dos cosas. Pero es grande: los céntimos salen en «Lo que te queda» y en Tu mes para quien tenga céntimos en el salario, los mínimos o los pagos. T pasa a ser lo que de verdad sale, así que «Lo que te queda» cambia. Las partes del plan tendrían que ir en céntimos, lo que toca el motor (`monthSplit`) y `mathcheck.py`. Toca el diseño. No lo medí |
| 4 · Tu mes con una sola fila «Tus deudas» y el detalle solo en la hoja | Ya no hay dos números para lo mismo | Deshace «Dos filas» (6t.1, decisión tuya). La hoja sigue con su «Pagaste» = suma de filas, con el mismo margen |
| (No recomiendo) Montos sin céntimos al anotar | Todo cuadra, sin redondeo | Cambia lo guardado. No sirve con dólares ni con el monto exacto del banco |

Mi lectura. Si «impecable» quiere decir **que todas las pantallas digan lo mismo**, C2 lo logra (con B1 arreglado) sin mover nada más. Si quiere decir **que cada número sea exacto**, la única opción es la 3, y es un proyecto aparte. Mientras tanto, la v7.105 no es «exacta». Su margen solo está en otra fila.

## 5 · ¿`k038test.py` falla cuando debe?

- Con C2 pasa los 12 casos (93 s). Con la v7.105 fallan 8, como dice el autor.
- Mis mutantes (los diff están en la carpeta de guiones):

| Mutante | Qué rompe | Casos que fallan |
|---|---|---|
| M1 · Tu mes toma la hoja solo si difiere ₡1 o menos | ₡2 o más, fecha futura | cuatro, futuro, azar |
| M2 · «Por pagar» = T − lo pagado redondeado una vez | la pareja | spec, cuatro, tres049, pagadas050, futuro, azar |
| M5 · T redondeado una vez | «Lo que te queda» | 8 casos |
| M7 · «Pagado» y «Por pagar» con las etiquetas al revés | las etiquetas | 7 casos |
| M10 · lo pagado de cada fila hacia abajo | las filas | spec, cuatro, pagadas050, todo, azar |
| **M9 · arreglo de B1** (se parte también sin nada pagado antes de hoy) | **nada: arregla** | **azar** (estado 194: Tu mes pasa de «Por pagar −₡26,899» a «Pagado −₡179 · Por pagar −₡26,720», que es lo que dice la hoja) |

- **Lo que le falta (B2):** su `cuadra()` no compara una fila sola «Por pagar» con el «Por pagar» de la hoja. Solo compara el total. Además, «Tu mes cambia solo donde no cuadraba» toma ese desajuste como si cuadrara. Entonces la prueba fija el desajuste y falla con el arreglo.

---

## Hallazgos

(Los bajos van como Ca, Cb y Cc, para no confundirlos con las opciones C1, C2 y C3 del autor.)

### A1 · ALTO (aparte; viene de antes; C2 no lo causa ni lo arregla) · Filas que piden menos que la cuota o el mínimo del banco
- Dónde: `monthSplit`, `app/index.html:1981-1985`. Reparte el pago del mes con los mínimos exactos (con céntimos) y redondea cada parte hacia abajo. Los colones que sobran van a la fracción más grande. Entonces una deuda puede quedar con menos que su mínimo, aunque `dueMin` (línea 1890) lo redondea hacia arriba «para que el número que se muestra sea el que se acepta».
- Cómo se ve: la fila dice menos que el mínimo. «Ya pagué» trae ese monto. Al pagarlo, la fila sale ✓, pero al banco le faltan céntimos (o ₡1). Lo comprobé pagando con lo que trae «Ya pagué»:
  - Préstamo con cuota de ₡67,089.25: la fila y «Ya pagué» dicen ₡67,089. `dueMin` da ₡67,090. Falta ₡0.25 y la fila sale ✓ (estado `e124.json`, 24 oct).
  - Tarjeta con mínimo de ₡6,162.65: la fila dice ₡6,162. Falta ₡0.65 y la fila sale ✓ (`e180.json`).
  - **El ejemplo de 6bd.3:** la cuota de la tele es ₡200.50, ya pagaste ₡50.50, y la fila y Hoy dicen «₡149». Pagás eso y llevás ₡199.50 de ₡200.50: **falta ₡1.00 y la fila sale ✓.** El colón se fue a la tarjeta (₡25,001 en vez de ₡25,000).
- Cuánto pasa: en 305 de 1,677 estados realistas donde el pago al mes alcanza para todos los mínimos redondeados hacia arriba (18 %), hay una fila sin pagar que pide menos que el mínimo. Esto depende de cuántos mínimos traen céntimos; yo puse entre 45 % y 70 %, según el tipo de deuda.
- Por qué la prueba de la matemática no lo ve: `mathcheck.py` reparte con la misma regla (`split`, línea 74). Coinciden en el mismo error.
- Riesgo: un mínimo de tarjeta o una cuota pagada corta por céntimos puede traer cargo por atraso. **No comprobado con ningún banco.**
- Arreglo posible (decide Wil; toca el motor, el spec y `mathcheck.py`): si el pago al mes alcanza para los mínimos redondeados hacia arriba, darle a cada deuda al menos `dueMin` y sacar los colones de la que recibe lo de más.

### B1 · MEDIO · Con todo lo del mes pagado con fecha futura, Tu mes dice «Por pagar −T» y la hoja otro «Por pagar» (en la v7.105 y en C2)
- Dónde: `app/index.html:2629`. La condición `dRp0>=1` usa `pm`, que deja afuera las fechas futuras (línea 2053). La hoja (`monthRegular`, línea 1987) sí las cuenta.
- Ejemplo (`e672.json`, hoy 1 oct): un préstamo con un pago de ₡55,302.99 fechado el 24 oct. Tu mes: «Tus deudas · Por pagar −₡565,447». La hoja: «Por pagar ₡510,144 · Pagaste ₡55,303». Hoy dice que lo que sigue es lo de la hoja.
- Medido: 23 de 572 estados con fecha futura, en las dos versiones, de ₡352 a ₡267,497. En los datos del autor (`med1.jsonl`) hay 3: S1030, S1213 y S1499. Su análisis no comparaba esa pareja, por eso dice «0 desajustes».
- Arreglo: quitar `dRp0>=1` (el mutante M9) o contar las fechas futuras en `pm` (punto 3 a). Con eso, la prueba tiene que cambiar (B2).

### B2 · MEDIO (prueba) · `k038test.py` no mira la fila sola «Por pagar» y falla con el arreglo de B1
- `cuadra()` (líneas 270-286): con una fila, solo compara el total con «Pagaste» + «Por pagar». No compara «Por pagar» con «Por pagar».
- Con M9, «azar» falla en el estado 194: la prueba llama «cambio sin motivo» a lo que es el arreglo.
- Falta además un caso fijo: lo de este mes pagado solo con fecha futura y una deuda a medias.

### B3 · MEDIO (lo que se le dice a Wil) · «Siempre ₡1» y «₡2 como mucho» son de la muestra, no un tope
- En 6bg.2, 6bg.8 y `k038-medicion.md`. El tope es más o menos ₡0,50 por cada deuda con céntimos en el mes.
- Seis cuotas de ₡10,000.50 pagadas exactas: C2 dice «Pagado −₡60,006» y pagaste ₡60,003.00. La v7.105 dice «Por pagar −₡25,003» cuando a la tarjeta le faltan ₡25,000.
- Es la misma trampa de 6bd.4 («₡1 como mucho», después salieron ₡614). Conviene decirlo así: «₡1 casi siempre; ₡0,50 por cada deuda con céntimos como mucho; sin límite si hay fechas futuras (B1)».

### B4 · MEDIO (lo que se le dice a Wil) · «No hay forma» vale solo sin céntimos en pantalla
- Ver el punto 4. Hay que cambiar el título de 6bg.3 y nombrar la opción 3, aunque no se recomiende.
- El contraejemplo 1 depende de otro defecto. Conviene usar el de dos filas pagadas (₡101 + ₡201 ≠ ₡301), que pasa hoy en la v7.105.

### Ca · BAJO (viene de antes) · Dos pagos con céntimos a la misma deuda: la fila no es la suma de su historial
- La fila redondea la suma. El historial redondea cada pago.
- `e296.json`: tarjeta con ₡56,837.55 + ₡20,500.55. La fila dice ✓ ₡77,338. El historial dice ₡56,838 y ₡20,501, o sea ₡77,339.
- 27 de 6,037 filas pagadas, en las dos versiones. 6bg.4 ya lo dice.

### Cb · BAJO · La regla de la hoja en ₡0 no salió en mis 4,000 estados
- Solo la cubre el caso fijo «cero» del autor (dos pagos de ₡0.40). Lo leí en el código y está bien.

### Cc · Nota · «Por semana» ya no existe
- Lo reemplazó «Por día» en la v7.66 (`weekAmount` solo queda en un comentario). No había nada que comparar.

## Lo que no comprobé
- iPhone, Safari y la letra SF Pro.
- Grupos del PRO con gastos: no generé gastos, así que G = 0. C2 no toca G.
- La opción 3 (céntimos en pantalla): no la construí ni la medí.
- Si un banco cobra atraso por céntimos de menos (A1).
- Si en la vida real la gente anota los céntimos que yo supuse. Las tasas dependen de eso.
- No corrí la batería completa. Solo `k038test.py`, con C2, la v7.105 y 6 mutantes.

## Guiones y estados
`/mnt/project-files/revision/k038-revision-xhigh-2026-11-06-guiones/`:
- `gen.js` (generador dentro de la app), `leer.js` (lector de pantallas), `harness.py`, `ana.py`, `ana_min.py` (A1), `fijos.py` (casos fijos), `vermin.py` y `vspec.py` (pagar con «Ya pagué»).
- `estados/` (e124, e180, e36: A1; e672: B1; e164: K038 realista; e296: Ca). Son estados sintéticos, sin datos de nadie.
- `mutantes/` (los diff de cada mutante contra C2).
- `harness.py` espera las carpetas `base/` y `c2/` al lado (copias de `app/` con el `index.html` de cada versión).
- La salida completa (4,000 estados) está en el scratchpad de la sesión, en `rk038/run1.jsonl`.

## Cómo llegué aquí
- **Supuse** que «lo que se ve» es la verdad que hay que comparar, y que los números internos solo sirven para abrir pantallas. Por eso leí texto de pantalla en vez de llamar a `monthParts`.
- **Pesé más** dos cosas: que el generador usara la misma función de «Ya pagué» (pagos guardados como los guarda la app), y que mi lector pudiera fallar. Lo comprobé con la v7.105 y con un mutante de T.
- **Dudas:**
  - Cuántos céntimos hay en la vida real. Mis tasas (1.9 %, 18 %) dependen de mi generador.
  - La familia con fecha futura es de estrés (15 % de los estados). No dice qué tan seguido pasa.
  - A1 lo clasifico alto por lo que puede costar, pero no sé cómo trata un banco ₡0.25 de menos.
- **Sesgo posible:** busqué dónde fallaba el «0 desajustes» y lo encontré. Eso me puede llevar a sobrevalorar casos raros. Por eso B1 queda en medio y no en alto. En la pregunta de 6bd.4 traté de no empujar a ninguna opción. Mi lectura (C2 si «impecable» es «todo dice lo mismo») está marcada como mía.
- Skills: no cargué ninguno. Es una revisión de matemática con guiones propios, y ninguno de la lista aplica a eso.
