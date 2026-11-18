# Convenciones de `horas_ref.js` v2

Fuente única: `fuentes/spec-v8.md`, especialmente 6v8.39, con la regla de cuotas ya aprobada. No se consultó código de la app.

## Regla aplicada

- `m = deudaCajita / salario`, al entero más cercano y con el medio hacia arriba. `horasSemana` no interviene en el cociente.
- Cada saldo, cada cuota y el salario se redondean **por separado** a céntimos. La conversión decimal llega a milésimas y calcula `entero × 100 + floor((milésimas + 5) / 10)` con BigInt; por eso 0,005 sube y 0,004 queda en cero sin depender del error binario de multiplicar por 100.
- La deuda se suma ya en céntimos. Si hay saldo positivo con tasa positiva, entran todas las tarjetas y préstamos —también al 0 %— y se excluyen las cuotas. Si no, entran todas, cuotas incluidas.
- El saldo de una cuota es cuota mensual × cuotas faltantes.
- `floor((2d+s)/(2s))` equivale a `floor(d/s + 1/2)`, así que implementa el redondeo pedido sin dividir con flotantes.
- La línea sale con salario redondeado positivo, deuda positiva, horas presentes y `m >= 2`. Los textos no llevan punto final.
- Un salario que redondea a 0 céntimos cuenta como sin salario.
- Las tarjetas y préstamos al 0 % siempre aportan su saldo; solo no activan por sí solos la exclusión de cuotas.

## Más allá de 2⁵³

El spec garantiza el empate hacia arriba mientras `2 × deuda + salario`, en céntimos, quepa en 2⁵³. La referencia hace esa expresión con BigInt y por tanto conserva el redondeo exacto también más allá. La salida pública usa Number para `deudaCajita` y `m`; por encima de `Number.MAX_SAFE_INTEGER`, esos valores devueltos pueden no ser representables exactamente aunque la decisión interna sí lo sea.

## Generador aleatorio

`azar(semilla, n)` es determinista. Genera salarios de 100000 a 5000000, de 1 a 5 deudas, horas de 1 a 112 y también estados `null`/0. Los importes alternan 0, 2 y 3 decimales. Cada índice múltiplo de 5 fuerza un empate exacto `k,5` salarios en céntimos. El resto incluye tasas 0 y positivas, con deuda total no mayor que 200 salarios.

## HUECOS EN LA REGLA

1. **Horas vacías o en 0.** 6v8.39 no lo dice; el encargo informa que la app queda sin número y pide aplicarlo. La referencia conserva el `m` calculado pero pone `sale: false` y textos `null` con `null`, cadena vacía o 0 horas.
2. **`m` cuando el salario redondea a 0.** La división no existe. Se devuelve `m: null`, no 0 ni Infinity; la línea nunca sale.
3. **Fuera del contrato decimal.** No se definen negativos, más de 3 decimales, exponentes, enteros de cuotas faltantes no seguros o tipos desconocidos. La referencia rechaza esos casos con `TypeError`; no se atribuye ese comportamiento a la app.

No hay otros huecos en los puntos utilizados.
