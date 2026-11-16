# Convenciones de la referencia de `simulate`

Fuente única: `docs/HOMECOMING-v7-SPEC.md` de `origin/claude/dreamy-faraday-wt46rh` (`ed853a6a`). Las citas de abajo son literales. No se consultó código de la aplicación.

## Alcance

La función proyecta desde saldos iniciales, con presupuesto y método fijos. Incluye deudas ordinarias, pólizas y compras a cuotas, en colones (`CRC`) o dólares (`USD`). No reconstruye la base del mes a partir de pagos anotados, no aplica pagos parciales ya realizados y no evalúa los escenarios «¿Y si…?». El llamador debe suministrar los saldos base que quiere proyectar.

El spec separa esa base de la proyección:

> «F2 · «Terminás». El plan se simula desde la base del mes con el pago al mes y el orden de hoy.»

— `docs/HOMECOMING-v7-SPEC.md:1293`

La deuda especial «Faltan de anotar» y la asignación de pagos históricos quedan fuera del contrato JSON de esta referencia; no se las trata como deudas ordinarias por omisión.

## Contrato de esta referencia (no atribuido al spec)

Entrada:

```json
{
  "moneda": "CRC",
  "metodo": "snowball",
  "presupuesto": "25000.00",
  "deudas": [
    {
      "id": "deuda-a",
      "saldo": "100000.00",
      "tasa": "18.5",
      "minimo": "10000.00",
      "poliza": "0.00",
      "compra_a_cuotas": false
    }
  ]
}
```

- `metodo`: `snowball` o `avalanche`; `moneda`: `CRC` o `USD`.
- Todos los importes de entrada y salida son textos en la unidad mayor de la moneda, con dos decimales en la salida. La tasa es porcentaje anual. Así se evita introducir errores de coma flotante en el JSON.
- `pago_poliza`, `pago_minimo` y `pago_extra` componen `pago_aplicado`. `pago_minimo` no incluye la póliza.
- Se emite una fila por deuda en todos los meses, incluso después de llegar a cero. `saldo_inicial` es anterior al interés del mes; `saldo_final` es posterior a todos los pagos del mes.
- `total_intereses` suma los intereses devengados en las filas. `total_meses` es el número de pasos hasta que todos los saldos quedan en cero; es `null` si no hay plan terminado o se llega al tope.
- El remanente es presupuesto no aplicado, por ejemplo cuando todo terminó o solo quedan compras a cuotas.
- Los importes se conservan a céntimos en el resultado. No se aplica el redondeo visual a colones enteros.

## Convenciones tomadas del spec

### 1. Tasa nominal y pasos mensuales iguales

> «C1 · Tasa. La tasa al año que se escribe es nominal. El interés del mes es saldo × tasa ÷ 1200 (entre 12 meses y entre 100). No se cuentan días ni se usa tasa efectiva. Cada mes del plan es un paso igual.»

— `docs/HOMECOMING-v7-SPEC.md:1277`

Se calcula el interés de cada deuda sobre su saldo inicial, antes de cualquier pago del mes.

### 2. Orden dentro del mes

> «C2 · Orden dentro del mes. Primero el interés del mes se suma al saldo con que empezó el mes. Después sale el pago al mes: primero las pólizas, después el mínimo de cada deuda (el mínimo menos su póliza) y lo que sobra a una sola deuda, según el orden (bola de nieve o avalancha). Si esa queda en cero, lo que sobra pasa a la siguiente en el mismo mes.»

— `docs/HOMECOMING-v7-SPEC.md:1278`

Por eso la traza separa interés, póliza, mínimo y lo de más. La póliza no reduce el saldo; el mínimo y lo de más sí lo reducen después de sumar el interés.

También concuerda con la regla general:

> «Capital pagado = total − intereses − pólizas. Solo el capital baja el saldo y trae horas.»

— `docs/HOMECOMING-v7-SPEC.md:39`

### 3. Redondeo interno a céntimos

> «C3 · Redondeo. Cada interés y cada pago se redondea a céntimos en cada paso. En pantalla los montos van en colones enteros.»

— `docs/HOMECOMING-v7-SPEC.md:1279`

La implementación mantiene saldos y pagos como centésimos enteros. El interés se calcula como fracción exacta y se redondea antes de sumarlo al saldo. El redondeo de presentación no altera la simulación. El propio spec distingue el redondeo del formulario de pago del usado por el motor:

> «Es la cuenta que hace `simulate` en su mes 1, pero `simulate` redondea siempre al céntimo: en colones difieren hasta ₡0,5 por deuda y por mes; en las demás monedas coinciden.»

— `docs/HOMECOMING-v7-SPEC.md:1566`

### 4. Mínimo escrito y mínimo exigible

> «C4 · Mínimo. El que escribe la persona, redondeado hacia arriba a colones enteros (₡96,859.45 cuenta como ₡96,860; en dólares, a dólares enteros: `dueMin`). Si la deuda debe menos que su mínimo, el mínimo es lo que debe ese mes (saldo + interés del mes + póliza), también redondeado hacia arriba (6e5 B). El pago al mes nunca es menor que la suma de los mínimos.»

— `docs/HOMECOMING-v7-SPEC.md:1280`

Para comprobar si el presupuesto alcanza, cada deuda aporta el menor entre su mínimo escrito redondeado hacia arriba a una unidad monetaria y lo adeudado ese mes, también redondeado hacia arriba.

Dentro de la cuenta se conservan los céntimos:

> «C4 · El mínimo dentro de la cuenta. Dentro de la cuenta de cada mes, a cada deuda le toca (además de su póliza) lo menor entre lo que debe (saldo + interés del mes) y su mínimo menos la póliza, con los céntimos que se escribieron. El redondeo hacia arriba de C4 sirve para ver si el pago al mes alcanza y para lo que se muestra; la diferencia (menos de ₡1 por deuda) queda en lo de más.»

— `docs/HOMECOMING-v7-SPEC.md:1287`

Estas son deliberadamente dos operaciones distintas: techo a unidad para validar el presupuesto y céntimos exactos para repartirlo.

### 5. Presupuesto insuficiente

> «Si el presupuesto no cubre los mínimos: el plan no se simula; Deudas muestra la frase de faltante en rojo.»

— `docs/HOMECOMING-v7-SPEC.md:45`

La referencia devuelve `pago_insuficiente`, cero meses simulados, el mínimo requerido y el faltante. No fabrica una distribución parcial.

### 6. Orden de ataque, recalculado después de los mínimos

> «C2 · Cuándo se decide el orden. El orden para lo de más se decide dentro de cada mes, después de sumar el interés y pagar las pólizas y los mínimos, con el saldo que queda en ese momento. Bola de nieve: el saldo menor. Avalancha: la tasa mayor; con la misma tasa, el saldo menor. Con un empate va primero la que está antes en la lista. «Faltan de anotar» va de última (6l Q).»

— `docs/HOMECOMING-v7-SPEC.md:1286`

Las claves de orden son, por tanto:

- `snowball`: saldo restante ascendente y luego posición original.
- `avalanche`: tasa descendente, saldo restante ascendente y luego posición original.

La posición original resuelve empates completos. No se ordena por el saldo anterior al interés ni por el saldo anterior a los mínimos.

### 7. Rollover dentro del mismo mes

La regla C2 citada en el punto 2 dice literalmente: «Si esa queda en cero, lo que sobra pasa a la siguiente en el mismo mes.» No se espera al mes siguiente. Si el presupuesto alcanza, una deuda puede recibir mínimo y lo de más, y varias deudas pueden terminar en una misma fila mensual.

La regla general de rollover también aparece así:

> «Presupuesto total fijo. Primero mínimos (menos pólizas), el resto a UNA deuda según el orden. Cuando una queda en cero, su mínimo se suma al resto (rollover).»

— `docs/HOMECOMING-v7-SPEC.md:43`

### 8. Compras a cuotas

> «C5 · Compras a cuotas. Pagan su cuota y nunca reciben lo de más (6l S 8).»

— `docs/HOMECOMING-v7-SPEC.md:1282`

La entrada `compra_a_cuotas: true` excluye esa deuda del reparto de lo de más, pero conserva su interés, póliza y cuota mensual. Si solo quedan compras a cuotas:

> «Lo de más nunca va a una compra a cuotas. Si solo quedan compras a cuotas, lo de más queda libre.»

— `docs/HOMECOMING-v7-SPEC.md:1035`

### 9. Falta de amortización y detección desde el mes 3

> «C6 · Cuándo no hay plan. Si el pago no cubre los mínimos, no se simula (§3). Si el saldo total no baja en un mes completo, después del segundo, el plan no termina. Tope: 1200 meses.»

— `docs/HOMECOMING-v7-SPEC.md:1283`

La aclaración precisa la comparación y el primer mes en que se evalúa:

> «C6 · Sin deudas. Sin deudas con saldo, el plan tiene 0 meses. «El saldo total no baja» se mira desde el mes 3: al final del mes el total no es menor que al empezar ese mes.»

— `docs/HOMECOMING-v7-SPEC.md:1288`

Se compara la suma de saldos al final con la suma al inicio del mismo mes, antes del interés. Si final es mayor o igual desde el mes 3, el estado es `no_termina` y `total_meses` es `null`. Los meses hasta detectarlo quedan disponibles para auditoría.

### 10. Cero deudas y tope

Sin saldo inicial, se devuelven cero meses, según C6 citada arriba. Si hay saldo después de 1200 pasos, se detiene la ejecución con `tope_1200`; no se presenta como un plan pagado.

### 11. Moneda

C4, citada en el punto 4, define techo a colones enteros y, explícitamente, a dólares enteros. Por eso esta referencia limita su contrato a `CRC` y `USD`; ambos usan techo a la unidad para validar mínimos y céntimos dentro de la cuenta. No hay conversión entre monedas ni mezcla de monedas dentro de una simulación.

## HUECOS EN EL SPEC

### H1. Medio céntimo exacto

El propio spec lo deja abierto:

> «Sigue abierto: el medio céntimo. C3 no dice si ₡0.005 sube.»

— `docs/HOMECOMING-v7-SPEC.md:1404`

No se adopta `ROUND_HALF_UP`, `ROUND_HALF_EVEN` ni el comportamiento de un número de coma flotante. Si un interés cae exactamente en medio céntimo, la referencia lanza `HuecoSpecError`. Los demás valores se redondean al céntimo más cercano, como exige C3. Ningún caso de `casos.json` depende de ese empate.

### H2. Póliza mayor que el mínimo escrito

C2 y C4 (puntos 2 y 4) ordenan aplicar «el mínimo menos su póliza», pero el spec no define qué ocurre si esa diferencia es negativa: no fija tope en cero, tratamiento del exceso de póliza ni validación de entrada. La referencia no inventa un pago negativo; rechaza ese caso con `HuecoSpecError` mientras la deuda tenga saldo.

### H3. Resultado observable al llegar a 1200 meses

C6 (punto 9) dice «Tope: 1200 meses», pero no define el valor de retorno, si `total_meses` debe ser 1200 o indefinido, ni qué totales deben mostrarse. Como decisión de reporte —no como regla financiera atribuida al spec— la referencia conserva la traza, devuelve `tope_1200`, `total_meses: null` y los intereses acumulados en esos 1200 pasos.

## Dudas que no se convirtieron en reglas nuevas

- La coexistencia de C4 y su aclaración obliga a no reutilizar el mínimo redondeado en el reparto: hacerlo cambiaría lo de más hasta en casi una unidad por deuda.
- El redondeo visual de colones en «Ya pagué» no se propagó al motor, porque el mismo spec dice que `simulate` siempre trabaja a céntimos.
- El historial y la «fecha quieta» tienen reglas adicionales extensas. Como esta entrega recibe saldos base y no pagos históricos, no se infirió ninguna de esas reglas ni se incorporaron supuestos al núcleo.
