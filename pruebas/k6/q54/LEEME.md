# ref_q54.py · referencia aparte de 6v8.54, punto 3

## Qué es

Un modelo en Python de lo que guarda una casilla marcada en la hoja «¿Ya pagaste alguna de estas este mes?» (spec 6v8.54, punto 3). Cubre también lo que los puntos 1, 4, 5, 8 y 9 dicen de la cuenta: cuándo sale una deuda en la hoja, el saldo de inicio de mes, deshacer, logros, horas y el respaldo o el archivo.

Lo escribí solo desde el spec y el anexo K123. No vi el código de la app ni sus pruebas. Por eso sirve para compararla.

**Qué spec.** Los renglones («spec:NNNN») son los de `docs/HOMECOMING-v7-SPEC.md` en c36f11c5. Del 1 al 8761 son los mismos que en 5eb33526, salvo el 8739 (el monto, con la decisión de P3). Del 8762 al 8767 está el punto 9, que contesta las preguntas de esta referencia.

Montos exactos con `Fraction`. Se redondea solo donde el spec lo dice:
- el interés de «Ya pagué» (`estInterest`): en colones al colón, mitades hacia arriba, `floor(x + 0.5)`; en otras monedas al céntimo, `floor(x*100 + 0.5)/100` (spec:1568, spec:1657);
- el interés del motor: al céntimo (spec:1279, spec:1281);
- `dueMin`: `ceil(cDue − 0.005)`, en unidades enteras de la moneda (spec:1282, spec:7205);
- con B menor que el mínimo, el monto es `d.min` tal cual, sin redondear (spec:8739, spec:8765; pregunta 15).

## Cómo se corre

```
python3 -I ref_q54.py              # autoprueba: «X de Y»
python3 -I ref_q54.py --mutantes   # la autoprueba con cada uno de los 14 mutantes
REF_Q54_MUTANTE=3 python3 -I ref_q54.py
```

El mutante sale de `REF_Q54_MUTANTE` y solo al correr el archivo solo. Al importarlo no se lee: un `MUTANTE=1` de otra prueba no lo toca.

## La deuda

Un `dict`. Acepta los nombres en español o los del spec:

| Español | Spec | Qué es |
|---|---|---|
| `id` | `id` | |
| `tipo` | `type` | `tarjeta`, `prestamo` o `cuotas` (también `card`, `loan`) |
| `saldo` | `balance` | B, el saldo que se escribió |
| `tasa` | `apr` | al año; en cuotas no se usa |
| `minimo` | `min` | el mínimo o la cuota (en un préstamo, con la póliza adentro) |
| `poliza` | `ins` | solo en préstamos |
| `dia` | `due` | el día del mes que toca pagar |
| `faltan_de_anotar` | | `True` en la deuda de la bienvenida |

Los montos van como texto, `int` o `Decimal` («440000», «62500.40»). Las fechas, como `date` o «AAAA-MM-DD». La moneda: `"₡"` (colones) o `"$"`, `"€"`, `"£"`, `"MX$"` (las de Ajustes, spec:1568; están en `MONEDAS`). Cualquier otra («CRC», «USD», «¢») levanta `ValueError` en todas las funciones que reciben moneda: `pago_antes`, `calcular_pago_antes`, `guardar_casillas` (aunque no haya marcadas) y `est_interest`, también en una compra a cuotas, donde la moneda no se usa. Así un código mal pasado no cae callado en la regla del céntimo (con «CRC» el caso de Revisión daría ₡14,155.34 en vez de ₡14,155). `revisar_moneda(moneda)` hace esa revisión sola.

## Interfaz

- `pago_antes(deuda, hoy, moneda="₡", dia_de_pago=None)` → el pago que se guarda: `{'deuda', 'fecha', 'total', 'interest', 'ins', 'antes': 1}`. Sin `extra`. Montos en `Decimal`. (spec:8738 a 8742, 8764, 8765)
- `calcular_pago_antes(deuda, hoy, moneda="₡", dia_de_pago=None)` → `{'pago', 'S0', 'capital', 'saldo_queda', 'saldo_inicio_mes'}`. `S0` es `Fraction` sin redondear. `saldo_queda` es B (spec:8743). `saldo_inicio_mes` es B + capital (spec:8744).
- `monto_pago_antes(deuda)` → `Fraction`. `dueMin(d)`; si B es menor que `d.min`, `d.min` (spec:8739, spec:8765).
- `interes_topado(interes, total, ins)` → `Fraction`. La regla 3 de U2: con disponible ≤ 0, 0; con interés ≥ disponible, el disponible (spec:8764; tabla spec:1575 a 1583).
- `debe_preguntar(deuda, hoy, pagos=(), nueva=True, dia_de_pago=None)` → `bool`. Las tres cosas del punto 1 (spec:8732 a 8736).
- `filas_de_la_hoja(deudas, hoy, pagos=(), ids_al_abrir=())` → las filas en el orden de su día, cada una `{'id', 'dia', 'fecha', 'marcada': False}` (spec:8737).
- `guardar_casillas(deudas, marcadas, hoy, moneda="₡")` → la lista de pagos `antes`. Sin marcadas, `[]` (cerrar vale como «ninguna», spec:8737).
- `due_min(deuda)` → `Fraction`, el `dueMin(d)` con el saldo B (spec:1282, spec:7204 a 7208, spec:7747).
- `est_interest(base, apr, moneda)` → `Fraction` (spec:1568, spec:1657).
- `capital_de(pago)` → `principalOf`, nunca menos de 0 (spec:1291).
- `saldo_inicio_mes(saldo_hoy, pagos_regulares_mes)` → `Decimal` (spec:8744, spec:1569).
- `deshacer(saldo_actual, pago)` → `Decimal`. Con `antes: 1` el saldo no sube (spec:8748); con otro pago sube `principalOf` (spec:1602).
- `da_logros(pago)` y `da_aviso_horas(pago)` → `False` con `antes: 1` (spec:8746, 8747, 8766).
- `capital_en_horas(pago)` → `Decimal`, el `principalOf` que cuentan las horas, también en un pago `antes` (spec:8766, spec:8750). Cómo se pasa a horas no es de este punto.
- `inicio_del_plan(hoy, start_at=None, pagos=())` → el día 1 del inicio de 6bu.18 (spec:7480, 7481).
- `acepta_pago_antes(pago, hoy, start_at=None, pagos=(), deudas=None, lectura="inicio", exigir_dia=False)` → `(True|False|None, motivo)`. `lectura="inicio"` y `exigir_dia=False` son lo que decidió spec:8763. Las lecturas `mes_de_hoy` y `mes_de_start_at` quedan solo para comparar. `None` es «el pago no trae `antes`: regla de hoy», que este modelo no cubre (spec:8740, 8750, 8763).
- `acepta_archivo(pagos, hoy, start_at=None, deudas=None, **kw)` → `False` si un pago `antes` no pasa.
- `parte_mes1(deudas, pagos_mes, presupuesto, camino="bola"|"avalancha")` → por deuda: `inicio`, `interes`, `c`, `parte`, `recibe_extra`, `parte_mostrada`. Es un modelo chico del mes 1, no el motor: cubre lo de más a una sola deuda que no termina este mes. Fuera de eso, `parte_mostrada` es `None` (spec:8744, 1288, 1289, 7220, 8593).
- `faltan_fila(parte_mostrada, pagado, c, falta_para_terminar=None)` y `fila_pagada(faltan)` (spec:8594, spec:8719).

## La autoprueba

123 comprobaciones. Cada esperado está escrito a mano en el caso, con su cuenta en un comentario y su renglón del spec.
- **Casos del anexo** (k123.md:72 a 80): Revisión (₡440,000 queda en ₡440,000; interés ₡14,155), tarjeta con mínimo con céntimos, préstamo con póliza, compra a cuotas (con y sin céntimos), dólares (tarjeta y préstamo con póliza con céntimos), la deuda que recibe lo de más (sola y con un préstamo, bola de nieve y avalancha), deshacer, respaldo y archivo en el mes y en otro mes.
- **Punto 9:** la cuota que no cubre el interés, en tarjeta y préstamo (P2, `interest` = disponible); B menor que el mínimo, en tarjeta (₡46,000, S0 ₡54,369), con céntimos, en préstamo y en compra a cuotas (P3); el archivo con la deuda que cambió de día (P1); las horas (P12).
- **Además:** «No la sé» con 36.48, el empate de medio colón, el punto 1 caso por caso, y la moneda fuera de la lista.

Los 14 mutantes hacen fallar la autoprueba: el saldo baja; el interés sale de B; se acepta otro mes; redondeo al par; deshacer sube; S0 sin la póliza; el mínimo sin redondear; la hoja pregunta por la que vence hoy; dólares al entero; una moneda fuera de la lista pasa callada; el interés sin tope (11, lo de antes de P2); el monto `dueMin(d)` recortado a B (12, lo de antes de P3); el archivo exige el día (13, contra P1); las horas sin el pago `antes` (14, contra P12).

## Renglones del spec que usé

6v8.54: 8727 a 8767 (punto 9: 8762 a 8767). U2: 1568 a 1570, 1575 a 1583 (regla 3), 1602, 1657. Convenciones C1 a C4 y F1: 1279 a 1282, 1288, 1289, 1291. P6: 1219. `dueMin`: 7204, 7205, 7208. Cuotas, c: 7747. Interés anotado en el mes 1 (8e.5): 7220. 6bu.18: 7472 a 7493. `dueIn`: 8086. «Tocaba pagar»: 4801, 4802. Pago a medias (6bh.3): 8593, 8594, 8719. Anexo: k123.md 24, 28, 45 a 53, 68 a 80.

## Preguntas

### Contestadas por el punto 9

1. **«No de otro mes».** Contestada en spec:8763: la lectura `inicio` (mes no anterior al del inicio de 6bu.18 y fecha anterior a hoy). Era la mía. Caso y mutante 3.
2. **La cuota no cubre el interés.** Contestada en spec:8764: la regla 3 de U2. `interest` = disponible (`total` − `ins`) cuando el interés es mayor o igual; capital 0; inicio de mes B. **Esto cambió:** antes guardaba el interés sin tope (₡29,709 con un pago de ₡20,000); ahora ₡20,000. Casos en tarjeta y préstamo; el mutante 11 vuelve a lo de antes y falla. `okShared` y `okFile` tratan ese `interest` como el de cualquier pago regular: el modelo no lo juzga.
3. **Saldo menor que el mínimo.** Decidida por Wil, «La cuota de la deuda» (21 nov 17:35:17Z), en spec:8765 y spec:8739: si B es menor que `d.min`, `total` = `d.min` (en un préstamo con la póliza adentro; en una compra a cuotas, la cuota). Con B ₡10,000 y mínimo ₡46,000 al 36 %: `total` ₡46,000, S0 ₡54,369, interés ₡1,631, saldo sigue en ₡10,000. **Esto cambió:** antes daba ₡10,300. Casos en tarjeta, con céntimos, préstamo y cuotas; el mutante 12 vuelve a lo de antes y falla. No dejé parámetro: spec:8765 dice que la otra opción «no va».
10. **El día en el archivo.** Contestada en spec:8763: no se exige (`exigir_dia=False`). Era la mía. Caso nuevo (la deuda cambió su día al 10) y mutante 13.
12. **Las horas.** Contestada en spec:8766: cuentan el capital del pago `antes` (`principalOf`), sin aviso ni logros. Lo agregué: `capital_en_horas` y `da_aviso_horas`. Caso y mutante 14.

### Se quedan con mi lectura (spec:8767)

spec:8767 deja las preguntas 4 a 9, 11, 13 y 14 como las leí. Si una cambia una cifra visible, vuelve al spec antes de construir.

4. **¿S0 se redondea?** No lo redondeo. En coma flotante (como en JavaScript) el empate de la autoprueba (S0 = 123,450 exacto) también da 1234.5 y sube a 1,235; lo medí en Python, que usa el mismo flotante. Cerca de otra mitad el flotante podría dar distinto que la cuenta exacta.
5. **`dueMin` en dólares, a dólares enteros** (spec:1282, C4). $73.52 da $74.
6. **El día de pago.** Ni el punto 1 ni el 3 lo usan. Las funciones lo reciben y no lo usan. No reproduje los «25 de 56» (spec:8728): dependen de la ventana de Hoy.
7. **Dos deudas con el mismo día:** el orden de la lista.
8. **«Saldo de más de ₡0»:** `> 0` (spec:5899 usa `> 0.005` en otra regla).
9. **«Ningún pago regular este mes»:** por la fecha en el mes de hoy, sin «extra». No miro adelantos de otro mes.
11. **`antes: 1`:** solo el número 1. `true`, `"1"`, `2`, `antes` con `extra` y `antes` con `pre` se rechazan. Un `antes` de una deuda quitada se acepta.
13. **Interés anotado contra el del motor:** el mes 1 usa el mayor (spec:7220). Menos de ₡0.50.
14. **`parte_mes1` es chico:** solo lo de más a una deuda que no termina este mes.

### Abiertas, nuevas con el punto 9

15. **`d.min` con céntimos cuando B es menor que el mínimo** (spec:8739, spec:8765). El spec dice «`total` = `d.min`» y nombra el campo. Lo tomé tal cual, sin redondear: con mínimo ₡46,000.40 y B ₡20,000, `total` ₡46,000.40. Pero con B mayor o igual que el mínimo, `dueMin` lo sube a ₡46,001. La otra lectura es `ceil(d.min − 0.005)` (como `minUp`, spec:8618), que en dólares daría dólares enteros. Con mínimos enteros las dos dan lo mismo. No dejé parámetro; el caso 8c lo muestra.
16. **«B menor que el mínimo» contra «se debe menos que el mínimo».** Uso la condición del spec, B < `d.min`. Entre B < `d.min` y B + interés + póliza ≥ `d.min`, `dueMin(d)` ya daría el mínimo hacia arriba, así que solo cambia algo si el mínimo tiene céntimos (pregunta 15).
17. **Interés con céntimos en colones por la regla 3 de U2.** Si la póliza tiene céntimos, el disponible también, y el `interest` topado queda con céntimos en colones (por ejemplo ₡29,482.67). Lo dejo así, porque spec:8764 dice «el disponible». La fila de disponible ≤ 0 (interés 0) está en el modelo, pero no debería darse en un pago `antes`: la hoja sale solo para deudas recién anotadas en Armá tu plan, y ahí 6v8.25 no deja guardar una póliza igual o mayor que la cuota (spec:5689).
