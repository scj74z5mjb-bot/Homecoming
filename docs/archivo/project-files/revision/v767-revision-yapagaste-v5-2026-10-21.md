# Revisión de la matemática · v7.67 «¿Ya pagaste?», borrador versión 5 · ronda corta

- **Qué revisé:** `docs/investigacion/2026-10-20/v767/` en `claude/dreamy-faraday-wt46rh`, commit `6eab8d6` (20 oct 05:37Z). Borrador md5 `d362aaba…`, `ejemplos767.py` md5 `dae0fbfc…`. La carpeta no cambió hasta la punta de la rama (`d68ca6e`, 21 oct 00:15Z).
- **Con qué comparé:** el PRO, `proto/v770` @ `aef4a2c2` (código y spec 6q). A las 00:46Z la rama pasó a `9f9ec325`; ese commit solo cambia pruebas: `app/index.html` y el spec quedan iguales. También la v7.64 (`f4a47a6`), para el mapa de líneas.
- **Cuándo:** 21 oct 2026, de 00:17Z a 00:55Z (6:17 p. m. a 6:55 p. m. del 20 oct, Costa Rica).
- **Quién:** la sesión de Revisión. Control 1: `get_session` a las 00:16:55Z (tool_use `toolu_01DRY4KnczgRPyK6wUnYcNy6`). Control 2: `get_session` a las 00:50Z. En los dos: `session_context.model` = `claude-opus-5-5[1m]`, `last_served_model` = `claude-opus-5-5`, `effort_level` = `xhigh`. No usé subagentes.
- **Pruebas:** `/mnt/project-files/revision/v767-pruebas/v5/` (`sondas_v5.py`, tres ayudas, `marca.js`, salidas y un LEEME). Todas solo leen. Sin errores de consola en ninguna corrida.
- **Oráculo:** anotar cada fila sin pagar con «Ya pagué», con la hoja sin tocar, en la v7.66 de verdad, y leer «Pagos de este mes» el 1 de noviembre. Es lo que P1 dice predecir (N3, l. 167).

**Resultado:** nada bloquea. Las cuatro cosas que cambiaron están bien en la idea. Hay 6 puntos que conviene arreglar antes de la tanda y 11 notas. El más importante es el 1: «redondear como la hoja» no alcanza. P1 tiene que copiar la hoja entera. Con eso, P1 calza con el 1 de noviembre en los 120 estados al azar y en los 5 casos fijos. La recomendada «1B 2A 3B 4D 5A» se sostiene.

| Lo que cambió desde la v4 | Veredicto | Dónde |
|---|---|---|
| P1 redondea el interés como la hoja (R2) | Bien en la idea. La frase no alcanza: faltan el tope de la hoja, la deuda sin fila y el redondeo del pago al mes | punto 1 |
| «Pagada» y no «anotada», con la 1 B (R3) | Bien (el caso de los ₡833 de mi v4). Falta una deuda que no tiene fila | punto 2 |
| La 4B, con candado (R5) | Bien en los números (corrido). Falta qué pasa con la fila con candado después de contestar, y el orden con la 1 A | punto 3 |
| «O no hay marca», con la 3 B (S5) | Bien, y hace falta | nota 1 |

---

## Conviene arreglar (antes de la tanda)

### 1. P1 «como la hoja» tiene que ser la hoja entera, no solo su redondeo
- **Lo que dice el borrador** (N3 l. 169, R2 l. 31, Y8 l. 290, conflicto 18): P1 parte de la cuenta de `monthEnd` y redondea el interés que falta como la hoja (`estInterest`).
- **Lo que corrí** (A, `sondas_v5.py`): 120 estados al azar, semilla 76705.
  - 98 con algún pago en octubre: a medias, con intereses escritos con céntimos, o enteros.
  - 53 con póliza; 41 en dólares; modos normal (79), tope (18) y covered (23).
  - Además, 5 casos fijos (A2).
  - Probé seis maneras de calcular P1:

| Variante | Qué hace | Filas iguales al 1 nov (al azar) | Saldos de fin iguales al 1 nov | Casos fijos que calzan |
|---|---|---|---|---|
| c | `monthEnd` tal cual (la v4) | 117 de 120 | 34 de 120 | 1 de 5 |
| h | lo que dice la v5: `cents(estInterest(F1) − anotado)` | 117 | 90 | 3 de 5 |
| r | la otra lectura: redondear (F1 × tasa ÷ 1200 − anotado) | 117 | 58 | 2 de 5 |
| hoja | lo que guarda la hoja: `payInt` con su tope, y el capital no pasa del saldo (`payConfirm`) | 117 | 97 | 4 de 5 |
| hs | hoja, y la deuda sin fila este mes con su saldo de hoy | 117 | **120** | **5 de 5** |
| hsr | hs, y el reparto como `monthPayments` (pago al mes redondeado) | **120** | **120** | **5 de 5** |

- **Cuatro cosas que la frase no dice.** Cada una tiene su caso, todos corridos en la v7.66:
  - **a. Cuál redondeo.** La frase se lee de dos maneras. La buena es h: redondear el interés del mes y después restar lo anotado. Así lo hace `payInt` (:2544: `pend = cents(est − anotado)`). **Caso:** E13 con la Tarjeta pagada a medias el 10 de octubre (₡3,000, con ₡300.40 de intereses).
    - r da Tarjeta ₡7,356 y Préstamo ₡63,779.
    - El 1 de noviembre la app pide ₡7,355 y ₡63,780. La hoja anota ₡481.60 de intereses (₡782 − ₡300.40).
    - h da lo mismo que la app.
  - **b. El tope de la hoja.** Si lo que pide la fila no cubre el interés, la hoja guarda todo el pago como intereses y el saldo no sube. La cuenta de `monthEnd` sí sube el saldo con lo que falta. **Caso:** el tope, en colones, hoy 27 de octubre, sin pagos.
    - Tienda ₡20,000 al 24 %. Micro ₡1,034,847.18 al 51.51 %, con mínimo ₡41,454 (el interés es ₡44,421). Préstamo ₡1,067,488 al 18 %. ₡91,854 al mes, bola de nieve.
    - La hoja guarda los ₡41,454 de la Micro como intereses.
    - c, h y r dan Micro ₡41,454 y Préstamo ₡50,400.
    - El 1 de noviembre la app pide **Micro ₡61,854 y Préstamo ₡30,000**: la bola de nieve apunta a otra deuda. hoja, hs y hsr dan eso.
    - Es el caso del conflicto 19, que viene de la v7.61. Para «Terminás» queda fuera. Para P1 no: si P1 no copia el tope, la tarjeta y el día 1 dicen cosas distintas. Es raro: al azar cambió las filas en 0 de 18 estados con tope, porque solo pesa cuando dos deudas están casi empatadas.
  - **c. Una deuda sin fila este mes.** `monthEnd` le suma el interés del mes (`cents(bal + pi)`). La app no: el día 1 usa el saldo de hoy, porque no se anotó nada. Pasa en el modo covered (un pago de antes del plan ya cubrió el mes) y con deudas que ya están en ₡0. **Caso:** covered, Visa ₡43,000 y Préstamo ₡800,000 (E3 con otra Visa), ₡80,000, pago de antes del plan de ₡80,000 el 3 de octubre, hoy 30 de octubre.
    - c, h, r y hoja dan Visa ₡45,000 y Préstamo ₡35,000.
    - El 1 de noviembre la app pide **Visa ₡44,433 y Préstamo ₡35,567**. Solo hs y hsr dan eso.
    - Al azar, los saldos de fin pasan de 97 de 120 (hoja) a 120 de 120 (hs).
  - **d. El pago al mes, en dólares.** `monthPayments` reparte `Math.round(S.budget)` (:1775). La frase de N3 (l. 195) dice «exactamente `monthSplit(S.debts, S.budget, S.method)`». Con un pago al mes con céntimos no es exacto.
    - Los 3 estados que fallan en las otras cinco variantes son en dólares (22, 53 y 76; pagos al mes $506.51, $347.70 y $282.67).
    - Cada uno se va por $1 entre dos deudas. Estado 22: P1 da Préstamo 0 $78 y Tarjeta 1 $378; la app pide $77 y $379.
    - Con el reparto redondeado (hsr): 120 de 120.
    - En colones no falló ninguno, pero mis pagos al mes en colones son enteros. Con céntimos en colones pasaría lo mismo (**inferido**).
- **Arreglo propuesto.** Texto para N3, Y8 y el conflicto 18:
  > «P1 = los saldos que quedan si cada fila sin pagar del mes de hoy se anota con «Ya pagué», con la hoja sin tocar: intereses = el campo de `payInt` (con su tope), póliza = `insLeft`, y el capital no pasa del saldo, como en `payConfirm`. Una deuda sin fila este mes queda con su saldo de hoy. El mes siguiente se reparte como lo haría `monthPayments` ese día: el pago al mes redondeado y sin interés anotado.»
- **Para K3:** cuatro casos nuevos (E13 a medias, el tope, covered con la Visa en ₡43,000, y un estado en dólares). Cada uno con su mutación: «r», «sin el tope», «la deuda sin fila con el interés sumado» y «`S.budget` sin redondear». Las cuatro mutaciones fallan con mis casos (corrido: son las variantes r, h, hoja y hs de la tabla).
- Lo de R2 («de 59 de 60 a 60 de 60») sigue siendo cierto para esos 60 estados. No tenían pagos, covered ni dólares.

### 2. «Pagada» (R3) con una deuda que no tiene fila
- **La regla nueva** (N4 l. 234, N5 B l. 244, K4, K5): con la 1 B, el «Ya pagué» del mes siguiente de una deuda sale cuando **su fila** del mes de hoy está pagada (con su ✓).
- **En el modo covered esa fila no existe** (B, corrido): en los dos casos covered, el 30 de octubre «Pagos de este mes» tiene una sola fila, «Mi deuda» (quitada, pagada). La Visa y el Préstamo no tienen fila, pero están en `rows.done` (:1780).
- **El riesgo:** si App lo escribe como «buscar la fila de octubre y mirar `x.paid`», el «Ya pagué» de noviembre de esas deudas no sale nunca antes del 1.
- **Cuándo pasa (inferido):** el modo covered sale cuando un pago de antes del plan ya cubrió el mes (`d1State`). Lo más probable es el primer mes después de la bienvenida. Con Y15 la tarjeta no sale en el período de la bienvenida, pero sí en el siguiente. Con día de pago 30 y la bienvenida el 3 de octubre, sale el 30 de octubre, con octubre todavía cubierto.
- **Arreglo:** escribir la regla como ya dice la 4B: «cuando **ninguna fila** del mes de hoy de esa deuda está sin pagar». En código es `monthDone(d)` (:1734), que ya cuenta las cubiertas. Y decir que «su ✓» es el de la fila, no el de «Tu mes»: «Pagadas 3 de 3» puede salir sin ✓, justo en el modo covered (`debtsDone`, spec 6n.4 c, l. 2486).

### 3. La 4B: la fila con candado se queda sin puerta después de contestar; con la 1 A, el candado tiene que mirarse después de anotar lo de hoy
- **Los números están bien** (C, corrido sobre la v7.66 con M1 emulado). Es E3 con la 1 B y la 4B. Comparé tres caminos:
  - E15: la Visa de noviembre se anota desde la tarjeta el 31;
  - sin puerta: la tarjeta ya se contestó, y la Visa de noviembre se anota el 1 con «Ya pagué»;
  - el oráculo: cada cosa en su día.
  - Los tres terminan igual: Visa ₡0, Préstamo ₡734,187, «Terminás» oct. 2027.
  - Sin puerta, el 1 de noviembre el Préstamo pide ₡27,433 (ya tiene ₡35,000) y la Visa ₡17,567.
- **Lo que falta decir:** la marca se guarda al contestar (Y5). Si la persona contesta primero y anota lo de atrás después, la tarjeta ya no está. «Pagos de este mes» muestra octubre. La fila de noviembre con candado no tiene dónde anotarse hasta el 1. E15 y la foto 4B-2 suponen que la persona anota lo de atrás antes de contestar.
- **Arreglo:** que el borrador elija una de dos y lo diga.
  - Desde el 1, la fila se anota con «Ya pagué» de siempre. Da los mismos números (corrido). El texto de la fila o del «Listo» lo puede decir.
  - La otra: la tarjeta no guarda la marca mientras quede una fila con candado.
  - Yo tomaría la primera: es una regla menos.
- **Con la 1 A** (leído en el borrador, no corrido): «Sí» anota primero lo del mes de hoy y «salta las filas con candado» (l. 243).
  - Si el candado se calcula al dibujar la tarjeta, la fila de noviembre de una deuda que tiene su fila de octubre **en la tarjeta** se salta. Pasa aunque «Sí» acaba de pagar octubre.
  - En E12 (febrero, las dos filas de la Visa en la tarjeta), «Sí» anotaría solo febrero.
  - **Arreglo:** «con la 1 A, el candado se mira después de anotar las filas del mes de hoy de la tarjeta; solo lo de atrás deja filas con candado».

### 4. El conflicto 12 no nombra las llamadas de `shPay`
- **El conflicto 12** lista los lugares que cambian con M1. Entre ellos están `insLeft` y el `here` de `payInt`. No lista las llamadas de la hoja misma, que eligen el mes:

| Llamada en `shPay` | v7.64 | v7.66 | PRO |
|---|---|---|---|
| `PI0 = payInt(…, today.slice(0,7))`: el campo de intereses al abrir | :2455 | :2518 | :2665 |
| `pIns` = `insLeft(d, today.slice(0,7))`: la póliza al abrir | :2457 | :2526 | :2673 |
| `upd`: `payInt(…, mes de la fecha)` | — | :2533 | :2681 |
| `sync`: `insLeft` y `payInt` con el mes de la fecha | :2462 | :2536 | :2684 |

- **Por qué importa con las recomendadas.** Con 1B y 5A, «cada «Ya pagué» abre la hoja de siempre para el mes de la fila» (N5 B). El 30 de octubre la hoja de noviembre abre con la fecha de hoy, así que las cuatro llamadas usan octubre. Además, `sync` corre con cada cambio del monto, de la póliza o de la fecha. Aunque el campo abra bien, al escribir el monto vuelve el interés de octubre.
- **Qué pasa (inferido del código, no corrido):** en E1, la Tarjeta de noviembre desde la hoja el 30 de octubre:
  - el campo da lo que falta de interés de octubre, que es ₡0 con octubre pagado;
  - todo se va a capital, y «Terminás» salta a jun. 2028. Es el «después» de la 5B, por el camino de la 5A;
  - el borrador ya lo vio en la v7.64: «arranca en ₡0» (l. 547).
- **Arreglo:** en el conflicto 12, sumar estas cuatro líneas y decir que `shPay(id, amount)` necesita el mes de la fila. En K4, la mutación «`sync` con el mes de la fecha»: falla con E1, porque el campo da ₡0 y no ₡26,145 después de escribir el monto. Se me pasó en la v3 y en la v4.

### 5. El costo de Y25 crece con el PRO
- **Lo que dice** (N6 l. 268, Y25 l. 307): hasta que la persona lo cambie, quien cobra el 15 ve «hasta el 30» y la tarjeta le sale el 30.
- **Con el PRO es más:** la v7.67 se construye encima del PRO. La cajita «Por semana» / «Hasta el {día}» del PRO divide entre `d = daysToPayday()` (PRO :2097 y :2235). `G` cuenta desde el último día de pago (spec 6q, «Notación»). Con el 30 que guardó `onbFinish`, para quien cobra el 15, los dos usan el período equivocado. Leído en el código del PRO.
- **A mano**, con el ejemplo de N2 del PRO (lo que te queda ₡650,000, gastado ₡35,000, hoy 20 de octubre), suponiendo el mismo `G`:
  - con día 30, `d` = 10 y el «por día» es ₡61,500;
  - con día 15, `d` = 26 y es ₡23,653;
  - la app le diría que tiene 2.6 veces más plata por día de la que tiene.
- **Arreglo:** el costo de Y25 lo dice. Es un número de plata, no solo una fecha. Si eso cambia A por B, decide Wilmer.
- En la v7.66 sin el PRO, «Por día» divide entre los días del período entero (6o.1 a). El efecto es más chico: sobre todo las fechas (**inferido**, no corrido).

### 6. Las fotos y las líneas del borrador son de la v7.64
- Las fotos (3B-1, 4B-1 a 4B-3, 5A-1 «Armada sobre una copia de la v7.64…», l. 474) y los números de línea son de la v7.64.
- Hoy ya no se ve así: la v7.65 cambió la hoja «Ya pagué» (6n.10) y la v7.66 trajo las cajitas y «Tu mes». El PRO suma sus cajitas.
- Wilmer elige mirando las fotos. Una foto de una pantalla que no va a existir lo puede confundir.
- **Arreglo:** fotos sobre una copia de la v7.66 (`beta-prueba`) o del PRO. Para las líneas, el mapa está en `salidas/lineas.txt` (la línea real es el número + 1).

---

## Notas

1. **S5 está bien y hace falta** (corrido en node 22, `marca.txt`). En JavaScript, `null < '2026-11-15'` da `false`: sin «o no hay marca», la tarjeta no sale nunca la primera vez.
   - Una marca rota (`'x'`) tampoco la deja salir nunca, ni con la 3 A ni con la 3 B. Una vacía (`''`) sí.
   - Propongo: una marca que no tenga la forma `AAAA-MM-DD` (3 B) o `AAAA-MM` (3 A) cuenta como «no hay marca».
2. **Y15 con la 3 B:** `onbFinish` guarda la marca = `localISO(paydays().next)`, que depende de `S.payday`. Tiene que calcularse **después** de `S.payday = onbData.payday`, no con el 30 viejo.
   - Mutación (**inferido**, no corrido): calcular la marca antes. Falla con día 15 y la bienvenida el 20 de octubre: la marca sería el 30 de octubre.
   - `'2026-10-30' < '2026-11-15'`, así que la tarjeta saldría ese mismo día, en el período de la bienvenida.
3. **Las funciones de la matemática no cambiaron.** Son iguales letra por letra en la v7.64, la v7.66 y el PRO (md5 del cuerpo): `simulate`, `monthSplit`, `monthRegular`, `d1State`, `goneOf`, `monthParts`, `freeCash`, `onbDraft`, `dueBeforePayday`, `shMonth`, `paydays`, `nudgeCard`, `insLeft`, `estInterest`, `payInt`, `okDate`, `monthBase`, `xcOf`, `monthEnd`, `dueThisMonth`, `onTimeStreak`, `dataSig`, `wizOpen`, `paysSorted`, `payRow`.
   - Cambian: `monthPayments` (solo en el PRO, nota 4); `shPay` (otro dibujo, los mismos ids, y `payInt` también en `upd`); `payConfirm` (solo `pPrev` → `pWarn`); `onbFinish` (las horas); `setSave` (valida las horas); `ingSave` (nueva en la v7.66; el PRO le suma la quincena); `okFile` (el PRO le suma `cleanPro`).
   - Lo que el borrador supone en «Qué supuse» se sostiene.
4. **El `monthPayments` del PRO le pone `plan` a cada fila** (6q N6 lo usa). La versión de `monthPayments` que recibe el mes `M` (N3, l. 195) tiene que conservarlo.
5. **`ingSave` es otra puerta del día de pago** (v7.66 :3244, «Cambiar» en la hoja del ingreso). Guarda el día con el mismo arreglo que `setSave`: «0» guarda 1.
   - Y23 y el conflicto 8 solo nombran Ajustes. Con la 2 en A o C, la bienvenida da error con «0» y las dos puertas guardan 1.
   - Si Y23 quedara en B, son dos lugares.
   - `SET_F` (:3213) todavía tiene `pay`, y Ajustes lista todas sus claves.
6. **Recargar en la bienvenida** (v7.66 :3557) ya tiene el paso de las horas: `…onbData.sal>0?(onbData.hw>0?6:5):4…`. El borrador (l. 265) cita la forma de la v7.64 (`sal > 0 ? 5 : 4`, :3451).
   - La revisión del día va junto con `sal`, antes de las horas. Si el día no sirve, vuelve al paso del ingreso (4), aunque haya horas.
7. **Y20 y el aviso del salario.** En el paso del ingreso (`onbNext`, :1829), después del error del monto viene el aviso `ob_warn_pay` («el salario es menor que el pago», una sola vez). El borrador ordena «monto, después día», pero no dice dónde va el aviso.
   - Propongo: monto, día, aviso. El aviso es un «¿seguro?», y el error del día no deja seguir (**inferido**). Va por 24 h.
8. **Dos días en la misma pantalla, con la 3 B.** La cajita de Hoy dice «hasta el 15» (`until_day` con `paydays().next`, :1888). El título de la tarjeta dice «hasta el 14 de noviembre» (l. 406). Para mirar en la foto 3B-1.
9. **Las claves del diccionario** que nombra el borrador existen en la v7.66 y en el PRO: `due_day`, `f_payday`, `focus_done_t`, `fq_armar`, `fq_casos`, `name_later`, `s_dec`, `s_double`, `s_early` y `wz_err_due`.
10. **R1, R4, R7, R9 y S1–S4 están como se pidió.** «Pagada» (R3) arregla el caso de los ₡833 (B2 de mi v4; no lo volví a correr).
11. **Las letras «1B 2A 3B 4D 5A» son coherentes.** La 5 aplica porque la 1 está en B. Con la 3 en B y la 1 en B, la 4 recomendada es D. La línea de R7 para la 3 A está.

## Lo que no revisé

- La v7.67 no existe: todo es sobre la v7.66, con M1 emulado (C) o sin M1 (A, B).
- El punto 4 y la segunda parte del punto 3: leídos, no corridos.
- **El PRO con la tarjeta.** Las cajitas de la quincena cortan el 1 y el 16; la 3 B corta de día de pago a día de pago. Con 1A y 5A, «lo pagado desde el día de pago» (6q N6) incluiría lo adelantado de noviembre. No miré si las cajitas se mueven.
- **Lo que no traen los estados al azar:** compras a cuotas, deudas quitadas ni plata extra. Tampoco pagos al mes con céntimos en colones.
- `mathcheck.py`: no lo corrí. El motor no cambia y no hay código.
- Los textos nuevos (ES/EN, 320 px) y las fotos.

## Cómo llegué aquí

- **Supuse** que el oráculo es «Ya pagué» con la hoja sin tocar en la v7.66 de verdad, porque eso es lo que P1 dice predecir. Si App quiere otra definición de P1, los números del punto 1 cambian.
- **Pesé más** las filas del 1 de noviembre (lo que la tarjeta muestra) que los saldos de fin. Por eso el punto 1 es «conviene arreglar» y no «bloquea»: al azar, las filas calzan en 117 de 120 aun con la cuenta de la v4. Solo los casos armados a mano (el tope, covered, a medias) separan las variantes. Es la misma lección de la v7.66: el azar casi nunca cae en los bordes.
- **Dudas:**
  - el caso del tope está armado para que dos deudas casi empaten; en la vida real es raro;
  - lo de los colones con céntimos es inferido;
  - el punto 5 está hecho a mano con el ejemplo del spec, con el mismo `G`.
- **Sesgo:** R2 salió de mi v4, y ahí no vi el tope, la deuda sin fila ni el redondeo del pago al mes. Ahora digo que estaba incompleto. Revisar con un programa que compara números me hace ver menos lo que es solo de palabras o de pantalla. Por eso los puntos 3 y 6 son más de texto que de cuenta.
- **Herramientas:** no usé skills ni subagentes. Fue revisión de lectura, con Playwright y node.

## Fuentes (todas internas)

- **Borrador v5** (`6eab8d6`): lo revisado. Sus números de línea son de la v7.64. Sus casos «emulados» corren sobre copias que imitan M1, no sobre la v7.67.
- **Código de la v7.66** (`ab39654` = `beta-prueba` `d678a4e`): fuente primaria, es lo que corre hoy en la beta-prueba.
- **Código y spec del PRO** (`proto/v770`, `aef4a2c2`; `9f9ec325` no cambia la app): todavía en construcción, puede cambiar.
- **Spec de la v7.66:** 6n.4 c, l. 2486 (X29) y 6o.1.
- **v7.64** (`f4a47a6`): solo para el mapa de líneas.
- **Mis pruebas de la v4** (`v767-pruebas/v4/`): mías, así que no son una segunda opinión.
- **node 22** para la comparación de textos: es el mismo orden de JavaScript que usa Safari (**inferido**: la regla de `<` entre textos es la misma en todo motor que sigue el estándar).
