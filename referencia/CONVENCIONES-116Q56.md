# Convenciones de 6bu.9 / 116-Q56 / 116-Q57

Fuente única: `docs/HOMECOMING-v7-SPEC.md` de `origin/proto/v7116` (`3b191c7a5c55033a75de9f4f129abc8e0c09d271`). Las citas son literales. No se consultó código de la aplicación ni `docs/archivo/project-files/`.

## Alcance y contrato de la referencia

La función `evaluar(entrada)` de `todas_ref.py` recibe deudas vivas, pagos normales ya anotados y pagos a deudas quitadas. Calcula el candidato, comprueba el plan y las filas, decide el aviso y muestra el plan al pago que se guardaría.

Entrada mínima:

```json
{
  "moneda": "CRC",
  "metodo": "snowball",
  "campo_cambiado": true,
  "pago_escrito": "1151400.00",
  "deudas": [
    {"id": "tarjeta", "saldo": "400000.00", "tasa": "36", "minimo": "20000.00"},
    {"id": "prestamo", "saldo": "720000.00", "tasa": "24", "minimo": "36000.00", "poliza": "5000.00"}
  ],
  "pagos_quitados": []
}
```

- Los importes son textos en la unidad monetaria, con hasta dos decimales. `pago_escrito` es el **pago total del mes**, es decir, mínimos + lo de más. La salida separa ese total en `minimos` y `lo_de_mas_guardado`.
- Cada deuda puede incluir `pagos_normales`, con `total`, `interes` y `poliza`. `saldo` es el saldo actual; la base se deriva con F1.
- `pagos_quitados` contiene pagos regulares de deudas que ya no están en la lista. Cada deuda quitada se agrupa y redondea por separado.
- `compra_a_cuotas: true` marca una compra a cuotas. Su saldo y su cuota permiten distinguir la última cuota.
- `pago_actual` solo se usa cuando el tope rechaza el cambio; si no está, se toma `pago_escrito`.
- `monto_calculado` conserva el candidato para auditoría aunque no sea válido. `monto_minimo` es `null` cuando no existe un monto que cumpla simultáneamente el motor, el plan mostrado y la condición estricta de las filas.
- En el mes 1, `deudas` contiene el paso del motor desde la base y `saldo_final_real` contiene el final calculado con los pagos del mes. Desde el mes 2 se usa el presupuesto completo.

Quedan fuera del contrato: pagos extra, sobrepagos que activan F5 A, «Sí, era todo», pagos de bienvenida asignados, modo cubierto, adelantos de otros meses y la construcción de `wizAll()`. No se inventa su tratamiento: el llamador debe limitar la entrada a los pagos normales y quitados descritos por 6bu.9.

## 1. Cuándo aplica el aviso y cuándo se recorta

La regla exige que la persona haya cambiado el campo y que el total escrito llegue al candidato:

> «La regla: si la persona **cambió** el campo de lo de más (6bu.4: `edited()`, o lo nuevo es distinto de lo que la app escribió) y mínimos + lo de más ≥ lo que se debe:»

— `docs/HOMECOMING-v7-SPEC.md:6482`

Las consecuencias son:

> «Sale `wz_budget_all` («Con ese monto pagás todas tus deudas de una vez.»). **No frena.**»

> «Se guarda solo lo que se debe: el pago al mes = lo que se debe, y lo de más = lo que se debe − mínimos. El campo, al volver al paso 2, dice ese número.»

— `docs/HOMECOMING-v7-SPEC.md:6483-6484`

Por eso `aplica_aviso` y `recorta` son conjuntamente verdaderos solo con `campo_cambiado`, candidato válido, pago escrito suficiente y ausencia del tope. Un pago mayor se guarda como `monto_minimo`, no como el excedente escrito.

Campo sin tocar:

> «Campo sin tocar: no avisa ni recorta. Alguien en sus últimos meses con un pago al mes que ya alcanza para todo, que pasa por el paso 2 sin tocar nada, no pierde su pago.»

— `docs/HOMECOMING-v7-SPEC.md:6486`

## 2. El candidato sale del motor y se redondea una sola vez

> «Cómo se calcula: en el mes 1 el motor suma a cada deuda su interés (`cents(saldo × tasa ÷ 1200)`, o el ya anotado si es mayor), cobra la póliza y paga el saldo. La suma exacta, al céntimo, de `póliza + cents(saldo + interés)` de cada deuda con saldo se redondea **una sola vez**, hacia arriba al colón. (Redondear cada deuda y después sumar puede dar ₡1 o ₡2 de más.) Después se comprueba con `simulate`: con ese monto termina en el mes 1; si no, no hay «lo que se debe».»

— `docs/HOMECOMING-v7-SPEC.md:6479`

La implementación suma primero, en centésimos enteros:

1. la base de cada deuda;
2. su interés del mes, ya redondeado a céntimos;
3. su póliza;
4. los pagos a deudas quitadas, con el redondeo por deuda exigido por 8d.1.

Solo entonces aplica techo a una unidad monetaria. No suma techos individuales de las deudas vivas.

El ejemplo de céntimos fija el control externo:

> «Lo exacto: ₡604,251.01; lo que se debe: **₡604,252**. Con ₡604,252 termina en 1 mes; con ₡604,251, en 2 (queda ₡0.01).»

— `docs/HOMECOMING-v7-SPEC.md:6488`

## 3. Condición doble de 116-Q56 y opción estricta de 116-Q57

No basta con que la suma teórica alcance:

> «116-Q56 (K104 y K105, Wil aprobó la tarea corta el 15 nov 20:06Z): «lo que se debe» se mide con el plan que se muestra.** El monto más chico con el que **el mismo cálculo que dice «Terminás» en Tu plan y en el paso 5** deja todas las deudas en cero este mes: con lo ya pagado este mes (pagos normales anotados, 6l S y 8e.5) y con lo pagado este mes a deudas quitadas, que sale del mes 1 (8d.1).»

— `docs/HOMECOMING-v7-SPEC.md:6477`

La condición de las filas es independiente y obligatoria:

> «Si el aviso «pagás todas tus deudas de una vez» sale, el plan guardado tiene que decir «este mes» **y cada fila de «Cuánto va a cada deuda este mes» que no sea de una deuda quitada tiene que quedar en cero, estar pagada o no tener saldo** (116-Q57); si con ese monto no se cumple, el aviso no sale y no se recorta.»

— `docs/HOMECOMING-v7-SPEC.md:6477`

La nota posterior reafirma la opción B solicitada:

> «116-Q57 (App, 16 nov).** El aviso de 6bu.9 exige además que toda fila no quitada de «Cuánto va» quede en cero, esté pagada o no tenga saldo. El desacuerdo de fondo entre «Terminás» y `clears` (interés anotado mayor que el pago; céntimos) va a la v8.»

— `docs/HOMECOMING-v7-SPEC.md:6605`

La referencia exige las tres comprobaciones: `motor_mes1_cero`, `plan_este_mes` y `filas_ok`. Si alguna falla, no hay monto válido, aviso ni recorte; no busca un número mayor ni relaja la condición.

## 4. Base del mes y capital de pagos normales

> «F1 · La base del mes.** Para cada deuda: su saldo de hoy más el capital de los pagos normales («Ya pagué», no «Me cayó plata extra») con fecha en el mes del calendario de hoy (lo que hace hoy `monthStart()`). Una deuda agregada este mes entra con su saldo de hoy. Una deuda quitada no entra.»

— `docs/HOMECOMING-v7-SPEC.md:1294`

El capital se calcula sin valores negativos:

> «F1 · El capital de un pago** es su total menos el interés y la póliza, y nunca baja de 0.»

— `docs/HOMECOMING-v7-SPEC.md:1289`

Por eso un pago parcial no se resta otra vez del candidato: el pago al mes es el total del mes. La base recupera el capital ya pagado y las filas descuentan después lo anotado.

El plan del mes usa esa base, no saldos reordenados por los pagos:

> «P6: el plan del mes se calcula con los saldos de inicio del mes** y pagar de más a una deuda **no** baja lo que piden las otras. La suma de las filas de la lista del mes ya no es el pago del mes cuando hay una fila a medias: `amount` es lo que falta y `part` lo ya pagado; `amount + part` sí suma el pago del mes (Deudas, paso 5). Hoy y Deudas muestran lo que falta.»

— `docs/HOMECOMING-v7-SPEC.md:1219`

## 5. Interés ya anotado

En el reparto del mes 1 se toma el mayor interés:

> «Regla:** en el reparto del mes 1 desde la base (las filas de «Cuánto va a cada deuda», la parte de cada deuda en F5 A, la deuda del mes y a quién le llega lo de más en el mes 1, F6), el interés del mes de cada deuda es **el mayor entre el del saldo con que arranca ese reparto (en céntimos) y el que ya anotaron sus pagos normales de este mes**.»

— `docs/HOMECOMING-v7-SPEC.md:1427`

La fórmula nominal y el redondeo interno son:

> «C1 · Tasa.** La tasa al año que se escribe es nominal. El interés del mes es saldo × tasa ÷ 1200 (entre 12 meses y entre 100). No se cuentan días ni se usa tasa efectiva. Cada mes del plan es un paso igual.»

— `docs/HOMECOMING-v7-SPEC.md:1279`

> «C3 · Redondeo.** Cada interés y cada pago se redondea a céntimos en cada paso. En pantalla los montos van en colones enteros.»

— `docs/HOMECOMING-v7-SPEC.md:1281`

## 6. Pagos a deudas quitadas

> «Una deuda quitada con pagos de este mes (regla A).** Lo pagado este mes a una deuda que ya no está en la lista […] cada deuda redondeada a colones) sale del pago del mes, **solo este mes**, y si se quitaron varias se suman: la parte de cada deuda (F5 A, `monthSplit` sobre la base) se reparte con el pago del mes menos eso, y en el plan de la fecha (F1, F2), «Lo de más va a» (F6) y «Esa plata va a» (17c), el mes 1 tiene ese pago menos eso; del mes 2 en adelante, el pago entero.»

— `docs/HOMECOMING-v7-SPEC.md:1398`

El candidato incluye esos pagos; de otro modo, el presupuesto restante para las deudas vivas quedaría corto. En la salida aparecen como `pago_quitadas` en el mes 1 y como cero después.

## 7. Compras a cuotas

> «Compras a cuotas:** lo de más nunca va a una compra a cuotas (`simulate`, 6l S 8: `order` deja fuera `type==='cuotas'`). Una compra a la que le falta más de una cuota no termina en el mes 1 con ningún monto. Entonces **no hay «lo que se debe»: no sale el aviso ni se recorta nada**. (Una compra en su última cuota sí termina con su cuota, y cuenta.)»

— `docs/HOMECOMING-v7-SPEC.md:6480`

Una compra con saldo mayor que su cuota bloquea el candidato. Si su saldo no supera la cuota, entra en la suma como las demás deudas.

## 8. Nada pendiente

> «Sin nada que pagar (116-Q58):** si con ₡0 el plan ya queda en cero este mes (no hay deudas con saldo, o todo lo de este mes ya está pagado), **no hay «lo que se debe»**: no sale el aviso y se guarda lo que la persona escribió, como en la v7.115.»

— `docs/HOMECOMING-v7-SPEC.md:6481`

En ese caso `monto_minimo` es `null`, no cero, y el pago escrito se conserva.

## 9. Filas, pagos parciales y final real del mes 1

Para las filas mostradas se aplica el piso al banco:

> «La regla nueva del reparto:** sea c la parte que el banco cobra este mes a esa deuda (lo que el motor le paga antes de lo de más: la póliza y el mínimo, sin pasar de lo que se debe; con el interés ya anotado, 8e.5). La parte que se muestra de cada deuda nunca es menor que c redondeado hacia arriba al colón.»

— `docs/HOMECOMING-v7-SPEC.md:7847`

Y para pagos parciales:

> «Pago a medias (texto final, Revisión xhigh de la v7.109, 6 nov):** Faltan = máx(0, parte − lo pagado al colón (la regla de siempre), c − lo pagado hacia arriba, y si la deuda termina este mes: lo que falta para terminarla hacia arriba).»

— `docs/HOMECOMING-v7-SPEC.md:7849`

El final real del mes 1 sigue la regla B citada por Q56:

> «Regla (B). […] si este mes hay algún pago (normal, «Me cayó plata extra» o a una deuda quitada), el mes 1 del plan **termina donde quedás si pagás lo que falta de «Cuánto va a cada deuda»**, y de ahí sigue el plan igual que siempre (meses 2 en adelante).»

— `docs/HOMECOMING-v7-SPEC.md:1411`

Para una fila pendiente se resta el capital de lo que falta; para una pagada se conserva el saldo actual. La excepción N2 vigente agrega lo no cubierto cuando sus condiciones se cumplen:

> «La regla.** Aplica en el mes 1 desde la base (8e.1 B), a una deuda con su pago del mes completo (la fila de «Cuánto va» pagada) que es **N2 este mes**. Esa deuda termina el mes en el **saldo de hoy más lo que sus pagos normales de este mes no cubrieron**:»

— `docs/HOMECOMING-v7-SPEC.md:5666`

Sus condiciones de capital cero, saldo positivo y al menos una unidad sin cubrir están en `docs/HOMECOMING-v7-SPEC.md:5674-5680`.

## 10. Orden del reparto

El motor cobra interés, pólizas y mínimos antes de lo de más:

> «C2 · Orden dentro del mes.** Primero el interés del mes se suma al saldo con que empezó el mes. Después sale el pago al mes: primero las pólizas, después el mínimo de cada deuda (el mínimo menos su póliza) y lo que sobra a una sola deuda, según el orden (bola de nieve o avalancha). Si esa queda en cero, lo que sobra pasa a la siguiente en el mismo mes.»

— `docs/HOMECOMING-v7-SPEC.md:1280`

El orden se decide con los saldos posteriores a los mínimos:

> «C2 · Cuándo se decide el orden.** El orden para lo de más se decide dentro de cada mes, después de sumar el interés y pagar las pólizas y los mínimos, con el saldo que queda en ese momento. Bola de nieve: el saldo menor. Avalancha: la tasa mayor; con la misma tasa, el saldo menor. Con un empate va primero la que está antes en la lista.»

— `docs/HOMECOMING-v7-SPEC.md:1288`

## 11. Moneda y tope

El tope se revisa antes del aviso:

> «Con el tope:** más de ₡50,000,000 de más da `num_big` (6bu.4), antes que este aviso.»

— `docs/HOMECOMING-v7-SPEC.md:6491`

La tabla de 6bu.4 fija ₡50,000,000 al mes en colones y $100,000 al mes en dólares (`docs/HOMECOMING-v7-SPEC.md:6376-6392`). En ambos casos la referencia aplica el techo a una unidad para el candidato; C4 ya establece explícitamente mínimos a colones o dólares enteros (`docs/HOMECOMING-v7-SPEC.md:1282`). La moneda no implica conversión.

## HUECO EN EL SPEC

### Medio céntimo exacto

El hueco sigue declarado por el propio documento:

> «Sigue abierto: el medio céntimo.** C3 no dice si ₡0.005 sube.»

— `docs/HOMECOMING-v7-SPEC.md:1404`

La referencia calcula con fracciones exactas y lanza `HuecoSpecError` si un interés cae exactamente en medio céntimo. No escoge redondeo bancario, par/impar ni coma flotante. Ninguno de los diez casos depende de ese empate.

## Precisión sobre la prueba de «un céntimo menos»

La prueba incluida usa una deuda de ₡100.00 al 0 %: el total exacto y el candidato son ₡100.00; con ₡99.99 queda ₡0.01 y el plan termina en el mes 2.

No se generaliza esa propiedad a un candidato que acaba de recibir fracción por el techo. En el ejemplo del spec, lo exacto es ₡604,251.01 y el candidato ₡604,252: con ₡604,251.99 todavía alcanza el total exacto y el motor termina en el mes 1, aunque el aviso no sale porque no llega al candidato. El control de dos meses fijado por el spec es con ₡604,251, no con un céntimo menos.
