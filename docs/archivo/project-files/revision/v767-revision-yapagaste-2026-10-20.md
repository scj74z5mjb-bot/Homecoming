# Revisión de la matemática · v7.67 «¿Ya pagaste?», borrador v3 (commit 506a829) · 20 oct 2026

- **Cuándo:** 20 oct, 04:25 UTC (19 oct, 10:25 p. m. en Costa Rica). La ronda empezó a las 02:53 UTC. Se cortó por el límite de uso de 03:01 a 04:06 UTC.
- **Quién:** hilo Revisión. `get_session` a las 04:18 UTC: `session_context.model` claude-opus-5-5[1m], `last_served_model` claude-opus-5-5, `effort_level` xhigh. Sin subagentes.
- **Qué miré:** `docs/investigacion/2026-10-20/v767/spec-v767-borrador.md` (517 líneas, entero) y `ejemplos767.py` @ 506a829. El borrador no cambió en los commits de App que siguen (43c85fc, b2d75d8).
- **Contra qué:** `proto/v764` @ f4a47a6 (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914), en Chromium con reloj fijo y hora de Costa Rica. Solo lectura.
- **Pruebas:** `/mnt/project-files/revision/v767-pruebas/` (LEEME, tres scripts y sus salidas).
- **Cómo probé M1 sin que exista:** copias temporales de la v7.64. El pago adelantado se guarda con la fecha del día 1 del mes para el que cuenta, así todo lo que agrupa por mes lo ve en ese mes (como `mesDe`). La copia «m1» suma además F1′ (la base) y F1′ b (el fin de mes) tal como están escritos. Las mutaciones son copias sin una de las dos. **Límite:** la fecha guardada no es la de hoy, así que R6 a, el historial y los logros de fecha no se pueden ver con esta copia. El 1 de noviembre, el oráculo es anotar ese día con «Ya pagué» (la invariante de K4).

## Resumen

Nada bloquea la subida: todavía no hay código. `ejemplos767.py` da en la v7.64 todos los números «corrido» del borrador, sin errores de consola. La regla única de 3B no salta ni repite pagos si abrís la app en cada período, con cualquier cambio de día de pago. M1 en E1 da en pantalla lo que dice la pregunta 4.

**Hay 6 «conviene arreglar», todos antes de la tanda.** El 1, el 2 y el 5 cambian lo que Wilmer lee en la pregunta 3:
- Con un día de pago que no es fin de mes, «falta algo del mes de hoy» (Y7) es lo normal, no un olvido.
- Con 3B, el Préstamo queda a medias por ₡27,433 sin que falte nada.
- El costo de 3C con «Sí» en 1A no es el que dice el borrador.

## Conviene arreglar (antes de la tanda)

### 1. Con un día de pago que no es fin de mes, Y7 es el caso normal. Con 3B, el Préstamo queda a medias por ₡27,433 sin que falte nada.

- **Con el día 15 y una deuda que vence el 20,** el 15 ese pago siempre está sin pagar, porque todavía no vence.
  - **Con 3A**, eso es «falta algo del mes de hoy». Con E, esa persona no ve la tarjeta el día de pago nunca: sale cuando anota el pago del 20. Se aparta de Y4 para todos los que cobran el 15 y tienen una deuda que vence después del 15. No solo para quien olvidó anotar.
  - **Con 3B**, ese pago va dentro de la tarjeta.
- **Corrido sobre la copia «m1» (C4).** El caso es E7 con la Visa de ₡60,000 (en `ejemplos767.py` la Visa es de ₡120,000, y ahí P1 = P2):
  - Día de pago 15. Visa ₡60,000 al 40 %, mínimo ₡10,000, vence el 20. Préstamo ₡800,000 al 24 %, ₡35,000, vence el 10. ₡80,000 al mes, bola de nieve. El Préstamo de octubre se anotó el 10.
  - El 15 de octubre, la tarjeta B trae la Visa del 20 de octubre (₡45,000) y el Préstamo del 10 de noviembre (₡35,000, P2).

| «Sí» anota | El 1 de noviembre |
|---|---|
| Los dos montos de la tarjeta, en cualquier orden | Préstamo: **falta ₡27,433** (pagado ₡35,000 de ₡62,433). Visa: ₡17,567 |
| La Visa primero, y el Préstamo con P2 calculado otra vez después de ella (₡62,433) | Préstamo pagado. Visa: ₡17,567, que se pregunta el 15 de noviembre |

- **Con 1B, el monto depende del orden en que la persona anota.** Con la Visa primero, el Préstamo pide ₡62,433. Con el Préstamo primero, pide ₡35,000 y después faltan ₡27,433. La invariante de K5 («en todos los órdenes de las filas») no se cumple con 3B.
- **Por qué pasa:** P2 usa los saldos de hoy, y no cuenta que la Visa de octubre de la misma tarjeta se paga. Sale cada vez que pagar lo de este mes termina una deuda el mes siguiente, o sea, el mes antes de cada «pagaste una deuda».

**Lo que recomiendo:**
- **Con 3B,** las filas del mes siguiente salen de P1: lo que pediría el día 1 si se paga lo que falta de este mes, que incluye las filas de este mes de la misma tarjeta. Y7 (C, D o E) vale solo para las filas de este mes que vencen **antes** del último día de pago, lo que de verdad quedó atrás. Así «Sí», 1B en cualquier orden y el día 1 dan lo mismo.
- **Con 3A,** la pregunta 3 tiene que decir que, con el día 15, «falta algo» es lo de todos los meses. La foto de E con el día 15 no sale el día de pago.
- **En los dos casos,** el costo de C y la recomendación «C, y E con 1A» se reescriben con un caso del día 15. A Wilmer, que cobra el 30, casi no le cambia; a la beta sí.

### 2. El costo de 3C con «Sí» en 1A no es el que dice el borrador (C3)

- **El borrador dice (inferido; l. 115 y 317):** el 1 de noviembre el Préstamo queda a medias por ₡27,433 y la Visa pagada de más por ₡27,433.
- **Lo que da la copia «m1» con E3:**
  - El 30 de octubre, «Sí» anota para noviembre el Préstamo (₡35,000, intereses ₡15,620) y la Visa (₡45,000, intereses ₡2,000). La Visa queda en ₡17,000.
  - El 31, la hoja «Ya pagué» de la Visa de octubre sigue pidiendo ₡45,000 con «Intereses incluidos» ₡2,000.
  - `payConfirm` (:2481) no deja que el capital pase del saldo: baja ₡17,000 y **guarda ₡28,000 como intereses**. La Visa queda en ₡0.
  - El 1 de noviembre todo sale pagado: Préstamo ₡35,000, Visa ₡45,000. «Terminás» dice oct. 2027.
  - Con «Sí» en el otro orden da lo mismo.
- **O sea:** nada queda a medias. ₡26,000 de la persona quedan anotados como intereses que no existieron, y no cuentan como horas (inferido de :2481: las horas salen del capital `k`).
- **El costo de D sí está bien (C3c).** «Sí» con P1 y la Visa de octubre nunca anotada: el 1 de noviembre la Visa queda a medias (faltan ₡27,433) y el Préstamo pagado con ₡62,433.

**Lo que recomiendo:**
- Reescribir el costo de C con 1A con lo de arriba, marcado como «corrido sobre una emulación de M1», no como inferido.
- Cómo evitarlo es de App. Por ejemplo, que la fila de octubre de una deuda con un pago adelantado no pida más que su saldo más su interés. Hoy no hay nada escrito para ese caso.

### 3. F1′ b está escrito solo para las filas pagadas; con una fila de octubre sin pagar, «Terminás» se mueve el 30

- **Corrido (C3 y C3d), con E3 y «Sí» el 30 de octubre, con la Visa de octubre sin pagar:**
  - `monthEnd` (:2575) calcula el fin de mes de la fila sin pagar desde el saldo de hoy. Ese saldo ya bajó por el pago adelantado, así que la Visa termina octubre en ₡0.
  - «Terminás» pasa de **oct. 2027 (13) a sept. 2027 (12)** ese mismo día. Eso rompe F3 y lo que dice K4 («"Terminás" no se mueve el 30»).
- **Con F1′ b en todas las filas** queda en oct. 2027, y E1 no cambia (ago. 2028, 23). F1′ b para todas las filas es: sin pagar, el saldo de hoy más el capital adelantado menos lo que pide; sin fila, lo mismo más el interés.
- **Cuándo pasa:** solo con 3C o 3D (la tarjeta sale con octubre sin pagar) o con 3B. Con 3E no.

**Lo que recomiendo:**
- Escribir F1′ b como «en toda deuda, el saldo de hoy más el capital de sus pagos adelantados».
- Agregar E3 con «Sí» a los casos de K4.

### 4. Tres mutaciones de K4 no se ven con su caso, y la lista de lugares de M1 deja afuera tres bases

- **«F1 sin "o después"»:**
  - Con E1 no cambia nada en pantalla (C1: filas, «Terminás» y saldo iguales a «m1»).
  - Con E3 y «Sí» sí se ve (C3b): el 30 de octubre, el Préstamo de octubre, ya pagado, pasa a «falta ₡27,433», y «Terminás» pasa a sept. 2027.
  - El caso tiene que ser ese.
- **«La base de `payInt` por fecha» e «`insLeft` por fecha»:** el caso «otro «Ya pagué» de noviembre el 3» no se puede armar en pantalla.
  - Con el adelantado de ₡55,500, la fila de noviembre está pagada el 3 y no hay ningún «Ya pagué» de esa deuda (C2: cero botones).
  - Con un adelantado **a medias** sí hay: ₡30,000 con ₡10,000 de intereses deja la fila con ₡25,500.
  - En ese caso la hoja arranca en **₡16,145** con F1′ (C2). Con la mutación arrancaría en ₡15,545 (a mano: 851,500 × 0.03 − 10,000).
  - Lo mismo vale para la póliza.
  - Las cuentas de ₡14,780 y ₡16,145 del borrador están bien hechas, pero su caso no existe.
- **«Monthend sin sumar» sí falla con E1** (C1): «Terminás» pasa de ago. 2028 a jul. 2028 el 30.
- **La lista de lugares de M1 (conflicto 12):** el «o después» de F1′ no es un cambio de `startsWith`. Hay que sumarlo donde se arma la base: `monthPayments` (`start`, :1739), `monthBase` (:2571) y `d1State` (`st`, :1724). La lista no trae ninguna de las tres. Con `mesDe`, `monthRegular` (:1695) solo ve el mes M. En la copia, sin :1739 y :2571 las filas de octubre cambian (C3b).

### 5. Con 3A, la condición «la marca no es el mes que empieza» repite meses al cambiar el día de pago

- **Modelo propio (Python, sin el JS, `modelo_b.py`).** Una persona abre la app todos los días y contesta cada vez. Día viejo y día nuevo del 1 al 31, cambio un día sí y uno no de octubre a marzo.
  - Con «no es» (N2, condición 1): **13,308 de 84,630** corridas preguntan un mes dos veces.
  - Con «el mes que empieza es posterior a la marca»: 0 repetidos y 0 saltados.
- **Ejemplo:**
  - Contestó el 30 de octubre con día 30: la marca es noviembre.
  - El 31 de octubre pone día 1. El período es del 1 de octubre al 1 de noviembre, así que el mes que empieza es octubre. Como octubre no es noviembre, **sale otra vez, con octubre**.
  - El 1 de noviembre, noviembre no es octubre: **sale otra vez, con noviembre**.
- **No pasa solo al mover el día antes:** del día 5 al 31 a mitad de mes también repite octubre. «Casi nunca cambia» (N2, l. 81) se queda corto.
- **Con 3B no pasa:** Y5 ya compara con «anterior».

**Lo que recomiendo:**
- Condición 1 de N2 con 3A: `mesQueEmpieza() > marca`. Los textos `AAAA-MM` se comparan bien.
- K2 gana el caso del 31 de octubre y la mutación «no es».

### 6. Con 3B, la ventana puede traer días del mes anterior, y el borrador no dice qué filas salen ahí

- **Ejemplo:** día de pago 15, primera vez que abrís la app en el período el 3 de noviembre. La ventana va del 15 de octubre al 15 de noviembre y trae la Visa del 20 de octubre.
- **Lo que dice el borrador:** N3 dice de dónde salen las filas del mes de hoy y del siguiente, no las del anterior.
- **Lo que hace la app:** no lleva atrasos (conflicto 9). El 3 de noviembre, la fila de la Visa de octubre ya no existe.
- **Modelo:** con aperturas cada 5 días, 34,711 ventanas (sin contar la primera) traen días del mes anterior.

**Lo que recomiendo:** una frase en N3: «las filas de un mes anterior al de hoy no salen (la app no lleva atrasos)», y un caso en K3.

## Notas

7. **La regla única de 3B está bien con los bordes que pidió la directora** (`modelo_b.py`, 0 fallas en los casos fijos de B):
   - Con aperturas todos los días: 84,630 corridas con un cambio de día de pago, 0 huecos y 0 ventanas encimadas.
   - **Cobro el 15:** el 15 de octubre, la Visa del 20 de octubre y el Préstamo del 10 de noviembre.
   - **Fin de mes:**
     - Con día 31 y una deuda del 31, el 30 de noviembre sale la fila del 30 de noviembre, y el 31 de octubre la del 31.
     - Con día 30 y una deuda del 28, el 30 de enero no sale nada, y el 28 de febrero salen dos filas (28 de febrero y 28 de marzo).
   - **Marca el mismo día:** contestó el 30 de octubre (marca 30 de noviembre) y ese mismo día pone día 15. No sale. El 15 de noviembre sale con lo que vence del 30 de noviembre al 14 de diciembre.
   - **Una deuda que vence el día de pago:** el 30 de octubre trae la del 30 de octubre.
   - **E5c otra vez con mi código:** 35,526 pares, 27 con 0 y 27 con 2. Días de pago del 29 al 31 y deudas del 28 al 30.
   - **«Ningún pago se salta» vale si abrís la app en cada período.** Con aperturas cada 5 días y un cambio de día, 962 de 84,630 corridas dejan un hueco. Ejemplo: del día 1 al 2 el 2 de noviembre, con la primera apertura el 5: el vencimiento del 1 de noviembre no se pregunta. Con 3A, el mismo caso salta todo noviembre. Conviene decir «si abrís la app en cada período».
8. **M1 en pantalla, con E1** (lo que pidió la directora):

| | M3, como hoy (corrido) | M1 (copia «m1»; el 1 de noviembre = anotado ese día, corrido) |
|---|---|---|
| 30 oct, la hoja: «Intereses incluidos» | ₡0 | ₡26,145 |
| 30 oct, después: «Pagos de este mes» | Tarjeta pagada con ₡111,000 | Tarjeta pagada con ₡55,500 |
| 30 oct, después: «Terminás» | jun. 2028 (21) | ago. 2028 (23), no se mueve |
| 30 oct, después: saldo | ₡816,000 | ₡842,145 |
| 1 nov: Hoy | Pide ₡55,500 otra vez | Todo pagado |
| 1 nov: «Terminás» | jun. 2028 (20) | ago. 2028 (22) |
| 1 nov: racha «al día» (`onTimeStreak`) | — | 2 meses (el logro `ontime2` se gana el 1) |

   Los números del borrador (₡26,145, ₡842,145, 22 meses) salen iguales. Con M1, lo único que cambia en pantalla el 30 de octubre es el saldo (y sus horas).
9. **Las mutaciones que sí fallan con su caso:**
   - **K1, las cuatro** (modelo). «El mes de `paydays().next`» solo falla con día 1; con día 30 da lo mismo. Está bien el caso que da.
   - **K2:** los tres casos fijos.
   - **K3, `int1` de octubre:** Visa ₡19,000 / Préstamo ₡61,000 contra ₡17,567 / ₡62,433 (corrido).
   - **K3, `d.min`.**
   - **K4:** «sin el campo `mes`» y «`payInt` con el mes de la fecha» (₡0), los dos corridos con E1. La racha por fecha también: con M1 la racha es 2 el 1 de noviembre; por fecha sería 1 (inferido de :2926) y `ontime2` no se ganaría.
   - **K8:** `monthParts` filtra `p.date<=now` (:1756), así que con la fecha cambiada al 1 de noviembre el 30 de octubre da ₡0.
10. **K3, «la plata extra de octubre en el orden de noviembre»: encontré un caso** (C5, corrido).
    - El caso: Tienda A ₡100,000 y Tienda B ₡120,000, las dos al 24 % con mínimo ₡10,000. ₡60,000 al mes, bola de nieve. ₡70,000 de plata extra a B el 3 de octubre. Las filas de octubre se anotan el 8 y el 12.
    - El 30 de octubre, lo de noviembre da A ₡18,180 y B ₡41,820. Con la mutación da A ₡50,000 y B ₡10,000.
    - Mi primer caso (B de ₡80,000) no separaba, porque las dos se terminan en noviembre.
11. **K3, `dueThisMonth`: el caso que da (deuda del 31, el 30 de octubre) falla solo con 3A.** Con 3B esa fila es la del 31 de octubre y da lo mismo. Con 3B, solo un caso de este tipo falla con la fila del mes siguiente (`k3_dia_b.py`, 7 casos): día de pago 30 y deuda del 29, el 28 de febrero de 2027. La fila es del 29 de marzo, y `dueThisMonth` diría 28.
12. **K7, «guardar 15.5 sin redondear»:** con 2A y 2C «15,5» da error, así que esa mutación solo puede fallar con 2B o con un borrador `.onb` (Y21). Hay que decirlo.
13. **E7 de `ejemplos767.py` tiene el Préstamo con vencimiento el 5** (`dos[1]`), no el 10 que dicen las l. 60 y 295. Los montos no cambian. La foto 3B («toca pagar el 10 de noviembre») no sale de esa corrida.
14. **Lo que comprobé y está bien:**
    - E1 a E4 y E7 dan lo mismo en la v7.64.
    - El barrido de 33,976 períodos da 0 fallas.
    - El modelo y `paydays()` coinciden en 240 momentos.
    - D con «Sí»: la Visa queda a medias por ₡27,433.
    - Las cuentas a mano de ₡26,145, ₡14,780 y ₡16,145 están bien.
    - K4 tiene razón en que su invariante fuerte no se puede ver fallar contra la v7.64.

## Cómo llegué aquí

- **Supuse** que M1 se emula bien guardando el pago adelantado con la fecha del día 1 de su mes. Todo lo que agrupa por mes en la v7.64 usa `startsWith(ym)` o `>= ym-01`, y con esa fecha ve el pago en ese mes, como haría `mesDe`. Lo que lee la fecha de verdad (R6 a, el historial y los logros de fecha) no lo puedo ver así, y no saqué nada de eso de la copia.
- **Pesé más** las corridas por la hoja de pago y `payConfirm` reales que mis cuentas. El hallazgo 2 salió de ahí: el tope de capital de :2481 no estaba en la cuenta del borrador ni en la mía.
- **Dudas:**
  - Los hallazgos 2 y 3 dependen de cómo construya App M1. Si la fila de octubre de una deuda con adelanto se arma distinto, cambian. Los corrí con F1′ y F1′ b tal como están escritos.
  - El hallazgo 1 pesa según cuánta gente de la beta cobre el 15. No lo sé.
  - El modelo de 3B supone que la persona contesta cada vez que sale la tarjeta. Con «Todavía no» también se guarda la marca, así que da lo mismo. No modelé que la tarjeta no sale cuando todo está pagado (condición 3 de N2).
- **Sesgos:** tiendo a buscar fallas donde ya encontré antes (el reparto del mes). Para compensar, cada hallazgo tiene su corrida y su caso. El 1 y el 5 cambian lo que se le pregunta a Wilmer, y esa decisión es suya, no mía.

## Fuentes

Todo es del repo y de corridas propias; no consulté nada externo.
- `docs/investigacion/2026-10-20/v767/spec-v767-borrador.md` y `ejemplos767.py` @ 506a829 (App). Es un borrador sin aprobar y sin revisar en su versión 3, como dice su l. 481.
- `app/index.html` de `proto/v764` @ f4a47a6: lo que corre en beta-prueba, y la fuente de lo que hace la app hoy.
- Corridas en `v767-pruebas/salidas/`:
  - `ejemplos767_v764.json`: el script de App, sin cambios.
  - `modelo_b.json` y `k3_dia_b.json`: modelos propios desde el texto.
  - `sondas_v767.json`: copias de la v7.64 con M1 emulado.
- **Límite:** C3, C4 y los casos de las mutaciones los armé yo para buscar la falla.
