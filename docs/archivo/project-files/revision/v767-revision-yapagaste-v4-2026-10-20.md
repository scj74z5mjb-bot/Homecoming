# Revisión de la matemática · v7.67 «¿Ya pagaste?», borrador versión 4 · ronda corta

- **Qué revisé:** `docs/investigacion/2026-10-20/v767/` en `claude/dreamy-faraday-wt46rh`, commit `b3b4870` (20 oct 04:53Z). Borrador md5 `309535f9…`, `ejemplos767.py` md5 `4fdf269e…`.
- **Contra qué corrí:** `proto/v764` @ `f4a47a6`, `app/index.html` md5 `c9c1d0b9e140d89d579ce63b2492b914` (no imprimí la línea 665).
- **Cuándo:** 20 oct 2026, de 04:55Z a 05:20Z (10:55 p. m. a 11:20 p. m. del 19 oct, Costa Rica).
- **Quién:** la sesión de Revisión. `get_session` a las 05:11Z: `session_context.model` = `claude-opus-5-5[1m]`, `last_served_model` = `claude-opus-5-5`, `effort_level` = `xhigh`. No usé subagentes.
- **Pruebas:** `/mnt/project-files/revision/v767-pruebas/v4/` (`sondas_v4.py`, `sondas_v4b.py`, `sondas_v4c.py`, sus salidas y un LEEME). Todas solo leen. No hubo errores de consola en ninguna corrida.
- **Cómo:** M1 emulado como en la v3: el pago adelantado se guarda con fecha del día 1 de su mes. La copia «m1» lleva F1′ en `monthPayments`, `monthBase` y `d1State` y F1′ b en toda deuda. El oráculo es anotar con «Ya pagué», con la hoja sin tocar, en la app real.

**Resultado:** nada bloquea. Hay 5 puntos que conviene arreglar antes de la tanda y 6 notas. Las tres reglas nuevas están bien en la idea. (a) y (b) necesitan una frase más cada una. (c) se sostiene. La recomendada 3bE se sostiene en la matemática, pero su costo está escrito más chico de lo que es (en eso tiene razón el otro revisor).

---

## Conviene arreglar (antes de la tanda)

### 1. (a) P1 sin el atajo hace falta también con las letras recomendadas. El caso de K3 es solo de la 3b C
- **El caso de K3 no existe con la recomendada.** E9d, el caso que da el borrador, es de la 3b C. Con la 3b E no existe: la tarjeta espera.
- **Con E igual se rompe, en febrero** (A2, emulado). Día de pago 30. Visa ₡60,000 al 40 % y Préstamo ₡800,000 al 24 %, los dos vencen el 28. ₡80,000, bola de nieve. Nada anotado en febrero.
  - La tarjeta del 28 de febrero (3a B) trae las dos filas de febrero y las dos de marzo.
  - Con el atajo, marzo sale como P2: Visa ₡45,000 y Préstamo ₡35,000.
  - «Sí» (1 A, primero febrero) anota la Visa de marzo por ₡45,000 cuando la Visa ya debe ₡17,000. Guarda **₡28,000 como intereses**. El Préstamo recibe ₡35,000 y queda en ₡761,620.
  - Sin el atajo: Visa ₡17,567 y Préstamo ₡62,433. El 1 de marzo queda igual al oráculo (todo en febrero el 28 y marzo el 1): Visa ₡0, Préstamo ₡734,187, feb. 2028.
- **Al azar** (A1): 60 estados sin ningún pago en octubre, con 1 a 3 deudas, céntimos en todos, 19 con póliza y bola de nieve o avalancha.
  - P1 sin el atajo calza con el oráculo en 59 de 60 (el que falla está en el punto 2).
  - La mutación «con el atajo» (P2) calza solo en 55 de 60. Falla cuando pagar lo del mes termina una deuda el mes siguiente.
- **Arreglo:** K3 gana el caso de febrero como caso de la mutación «P1 con el atajo», para la 3b E. En «Dónde tengo dudas» (l. 543), decir que el atajo no es solo de la 3b C.

### 2. (a) El redondeo: P1 y la hoja difieren en ₡1
- **Un estado de A1 no calza por ₡1.** Es el 56: P1 da Tarjeta ₡7,356 y Préstamo ₡63,779. El 1 de noviembre la app pide ₡7,355 y ₡63,780. La suma es la misma.
- **La causa:** `monthEnd` calcula el interés que falta en céntimos (`cents(F1·tasa/1200)`, :2577). La hoja «Ya pagué» lo redondea a colones (`estInterest`, :2469). La tarjeta tiene ₡782.25 de interés; la hoja anota ₡782.
- **Probado** (A1 otra vez, `sondas_v4c.py`): con P1 redondeado como la hoja (`estInterest` en vez de `cents`), calzan los 60 de 60.
- **Arreglo propuesto:** P1 redondea el interés que falta como la hoja. Es solo para P1, que es cuenta nueva; `monthEnd` de «Terminás» no se toca. La otra salida es que K3 acepte ₡1 por fila con la suma igual. Esa es peor: la tarjeta diría ₡7,356 y el día 1, ₡7,355. Esto es mío; App no lo vio.

### 3. (b) El orden hace falta, pero con la 1 B tiene que decir «pagada», no «anotada»
- **El orden hace falta** (B1, emulado). Día de pago 30. Visa ₡60,000 que vence el 28. Préstamo que vence el 5, con el de febrero anotado el 5. El 28 de febrero la tarjeta trae la Visa del 28 de febrero, el Préstamo del 5 de marzo y la Visa del 28 de marzo.
  - Primero el mes de hoy: el 1 de marzo queda igual al oráculo (Visa ₡0, Préstamo ₡734,187).
  - Primero el mes siguiente: la Visa queda en **₡1,433** que no se deben. El 1 de marzo pide ₡1,433 más.
  - Es el mismo número que E8e: el interés de la fila de marzo se calculó sobre ₡60,000 y no sobre ₡17,000.
- **Con la 1 B falla si la fila de hoy está a medias** (B2, emulado). La hoja dice que el «Ya pagué» del mes siguiente sale «cuando la otra está anotada» (N4, l. 210). Una fila a medias está anotada:
  - la Visa de febrero se anota a medias, ₡20,000;
  - la de marzo se anota por ₡17,567, con ₡1,400 de intereses, sobre un saldo de ₡42,000;
  - después se anota el resto de febrero, ₡25,000.
  - Resultado: la Visa queda en **₡833 que no se deben**, y el 1 de marzo el Préstamo pide ₡833 menos.
- **Arreglo:** «sale cuando la otra está **pagada** (con su ✓, sin nada que falte)», en N4 «El orden», en N5 B y en K5. K4 gana la mutación «anotada en vez de pagada», que falla con B2.

### 4. El costo de la 3b E está escrito más chico de lo que es (coincido con el otro revisor)
- **Lo que dice el borrador:** que E se aparta de Y4 «solo para quien dejó algo atrás». Eso se lee como «el que no pagó».
- **Lo que pasa:** para la app, «quedó atrás» quiere decir «no lo anotaste».
  - Quien pagó la Visa a tiempo el 15 y no la anotó no ve la tarjeta el 30. La ve cuando la anota (Hoy se la pide arriba) o el día 1.
  - Quien nunca anota la ve el día 1, nunca el día de pago. Con el día de pago 15, eso es 16 días tarde.
  - «¿Ya pagaste?» existe justamente para la gente que no anota (Wilmer, 6 oct: «para que el día de pago le pregunte a las personas si ya pagaste»). E le esconde la tarjeta a ese grupo el día de pago.
- **El costo de C con «Sí» puede ser más grande** que los ₡26,000 de E3. Caso del otro revisor (F1 c, emulado): «Sí» el 15 y la Tienda de octubre anotada el 25. La hoja pide ₡45,000 con ₡1,000 de intereses, y la app guarda **₡39,000 como intereses**. Son ₡38,000 de un pago de ₡45,000 que no bajan ninguna deuda.
- **Arreglo:** en la 3b E, N2, N3 y Y7, escribir el costo con esas palabras: «si pagaste a tiempo pero no lo anotaste, la tarjeta no sale el día de pago: sale cuando lo anotás (Hoy te lo pide arriba) o el día 1». En la 3b C, decir que lo guardado como intereses puede ser casi todo el pago de lo que quedó atrás.

### 5. Falta una opción que cumple Y4 sin dañar los datos: C con candado por deuda
- **La regla:** la fila del mes siguiente de una deuda no se anota mientras su fila del mes de hoy esté sin pagar, esté en la tarjeta o atrás. Es la misma regla del punto 3, un poco más ancha.
- **Corrido con la 1 B en E3** (F2, emulado):
  - el 30 de octubre la tarjeta sale (Y4 se cumple) con el Préstamo de noviembre en ₡35,000, y la Visa de noviembre queda con candado;
  - se anota el Préstamo de noviembre (₡35,000) y el 31 la Visa de octubre (₡45,000, con ₡2,000 de intereses);
  - la Visa de noviembre se abre con ₡17,567, se anota y queda en ₡0.
  - El 1 de noviembre el Préstamo pide ₡27,433 más. Es un monto cierto: el plan le pasa lo de la Visa. Pagado eso, todo queda igual al oráculo (Préstamo ₡734,187).
  - Ningún interés se guarda de más.
- **Costo:** una regla más. Los montos de la tarjeta cambian si se anota lo de atrás. Con la 1 A, «Sí» tendría que saltarse las filas con candado.
- **Mi lectura:** me quedo con E como recomendada, pero por poco. Es más simple, y es la única en que la tarjeta nunca dice un monto que después no cuadra (F1 d: con E, anotada la Tienda el 16 y «Sí», el 1 de noviembre es exactamente el oráculo). Si Wilmer pesa más Y4, que es aprobada, la salida segura es C con candado, no C ni D. El borrador debería traerla como opción o decir por qué no.

---

## Notas

6. **(a) Quitar el atajo dentro de `monthEnd` no movió «Terminás»** en ninguno de los 60 estados. Lo del conflicto 18 (dejar el atajo para «Terminás») está bien, pero no tiene un caso que lo vea fallar. Da igual cuál de las dos cosas haga App.
7. **(c) 3aA sin P1 se sostiene.**
   - Lo repetí aparte (C1). Con la 3a en A y C, «Sí» el 15 y la Visa de octubre el 20, la Visa sale pagada con ₡45,000 y el Préstamo queda en ₡761,620: son los ₡28,000. Con D, la Visa queda en ₡1,433. Es lo mismo que E9c.
   - El caso del otro revisor (3a B, día 15, Tienda atrás) da lo mismo que su script: C ₡45,000 y ₡35,000; D ₡6,120 y ₡73,880 (F1).
   - Cuál calza depende de si lo de atrás se anota después: si nunca se anota, C (F1 a); si se anota el 25, D (F1 b). Es lo mismo que pasa en E3, así que no cambia la regla.
   - Darle P1 a la 3a A para lo que todavía no vence pediría el candado del punto 5. No arreglarlo es razonable, porque la 3a A no es la recomendada.
   - Falta una línea: qué 3b se recomienda si Wilmer elige la 3a A. Con la 1 en A o B, también E.
8. **B1 a B6 están bien escritos y B1 da lo que dice** (C1). Con P1, en los dos órdenes, el 1 de noviembre el Préstamo sale pagado con ₡62,433 y la Visa pide ₡17,567.
9. **«F1 sin "o después"» no tiene caso con las letras recomendadas.** Probé E3 con la Visa anotada y después «Sí» (C2): no cambia nada en pantalla, ni el 30 ni el 1. La regla sigue siendo correcta (deja la base verdadera), pero con 1B, 3bE y el orden no hay una prueba que la vea fallar. K4 ya lo dice; que quede dicho también en el costo de la pregunta 4.
10. **«3aB» quiere decir dos cosas en el mismo borrador.**
    - En N4 (l. 190, l. 201) y N7 (l. 247) es lo que Wilmer aprobó en la v7.66: «el mes que empieza».
    - En la tanda («1B 2A 3aB 3bE 4A») es la opción B de la pregunta 3a nueva: «lo que vence hasta tu próximo día de pago».
    - Wilmer ya contestó «3aB» el 20 oct. Propongo escribir «3aB de la v7.66» donde se habla de la aprobada.
11. **Fuera de esta versión, viene de la v7.61** (estado 15 de A1). Una tarjeta al 51.51 % con un mínimo de ₡41,454 tiene ₡44,421 de interés: el mínimo no cubre el interés.
    - Anotar lo que pide mueve «Terminás» de feb. 2032 a ene. 2032, porque la hoja no sube el saldo con el interés que no se pagó.
    - No es de la v7.67 y no la toca. La dejo para cuando se vuelva a mirar F3.

**Las letras recomendadas calzan:** cada «Recomiendo» del borrador (1 B, 2 A, 3a B, 3b E, 4 A; Y3, Y7 y Y9) dice lo mismo que «Todo lo recomendado: 1B 2A 3aB 3bE 4A».

**Lo que no comprobé:** M1 de verdad (solo la copia que lo imita); la hoja de la 1 B de verdad (la emulo con `ADELANTAR` y «Ya pagué»); el iPhone; el código de la v7.66; la condición de espera de E en la app (no existe todavía); con qué frecuencia la gente anota tarde (no hay datos).

---

## Cómo llegué aquí
- **Qué supuse:**
  - Que la copia que imita M1 se porta como M1 en saldos, filas, «Terminás» e intereses. Es la misma idea de la v3, y App la repitió aparte con los mismos números.
  - Que «Sí» con la 1 A y la hoja de la 1 B guardan lo mismo cuando no se toca el monto.
- **Qué pesé más:** que ningún camino deje intereses o saldos falsos en los datos de la persona. Por eso los puntos 1, 3 y 5 llevan un caso armable en pantalla con su número.
- **Dónde tengo dudas:**
  - Entre E y C con candado. Me quedo con E, pero el argumento del otro revisor es fuerte: E le esconde la tarjeta a quien más la necesita. No sé cuánta gente anota tarde.
  - El candado lo corrí en un solo caso (E3).
  - Los 60 estados al azar no traen compras a cuotas, deudas quitadas, plata extra, dólares ni el pago de antes del plan.
- **Sesgo posible:** me pesa lo que ya probé en la v3, porque mi informe anterior es el que movió la recomendada a E. Eso me puede hacer defender E de más.
- **Fuentes (todas internas, ninguna externa):**
  - El borrador y `ejemplos767.py` de `b3b4870`.
  - El código de `proto/v764` @ `f4a47a6`.
  - El script del otro revisor, `/mnt/project-files/app/v767/cvsd.py` (md5 `1d087bac…`). Lo leí y repetí su caso con mi propio código; no lo corrí tal cual. Es un script de otra sesión: sirve como caso, no como prueba.
