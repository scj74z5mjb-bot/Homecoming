# ref_q54.py · referencia aparte de 6v8.54, punto 3

## Qué es

Un modelo en Python de lo que guarda una casilla marcada en la hoja «¿Ya pagaste alguna de estas este mes?» (spec 6v8.54, punto 3). Cubre también lo que los puntos 1, 4, 5 y 8 dicen de la cuenta: cuándo sale una deuda en la hoja, el saldo de inicio de mes, deshacer, logros y el respaldo o el archivo.

Lo escribí solo desde el spec (en 5eb33526) y el anexo K123. No vi el código de la app ni sus pruebas. Por eso sirve para compararla.

Montos exactos con `Fraction`. Se redondea solo donde el spec lo dice:
- el interés de «Ya pagué» (`estInterest`): en colones al colón, mitades hacia arriba, `floor(x + 0.5)`; en otras monedas al céntimo, `floor(x*100 + 0.5)/100` (spec:1568, spec:1657);
- el interés del motor: al céntimo (spec:1279, spec:1281);
- `dueMin`: `ceil(cDue − 0.005)`, en unidades enteras de la moneda (spec:1282, spec:7205).

## Cómo se corre

```
python3 -I ref_q54.py              # autoprueba: «X de Y»
python3 -I ref_q54.py --mutantes   # la autoprueba con cada uno de los 10 mutantes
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

- `pago_antes(deuda, hoy, moneda="₡", dia_de_pago=None)` → el pago que se guarda: `{'deuda', 'fecha', 'total', 'interest', 'ins', 'antes': 1}`. Sin `extra`. Montos en `Decimal`. (spec:8738 a 8742)
- `calcular_pago_antes(deuda, hoy, moneda="₡", dia_de_pago=None)` → `{'pago', 'S0', 'capital', 'saldo_queda', 'saldo_inicio_mes'}`. `S0` es `Fraction` sin redondear. `saldo_queda` es B (spec:8743). `saldo_inicio_mes` es B + capital (spec:8744).
- `debe_preguntar(deuda, hoy, pagos=(), nueva=True, dia_de_pago=None)` → `bool`. Las tres cosas del punto 1 (spec:8732 a 8736).
- `filas_de_la_hoja(deudas, hoy, pagos=(), ids_al_abrir=())` → las filas en el orden de su día, cada una `{'id', 'dia', 'fecha', 'marcada': False}` (spec:8737).
- `guardar_casillas(deudas, marcadas, hoy, moneda="₡")` → la lista de pagos `antes`. Sin marcadas, `[]` (cerrar vale como «ninguna», spec:8737).
- `due_min(deuda)` → `Fraction`, el `dueMin(d)` con el saldo B (spec:1282, spec:7204 a 7208, spec:7747).
- `est_interest(base, apr, moneda)` → `Fraction` (spec:1568, spec:1657).
- `capital_de(pago)` → `principalOf`, nunca menos de 0 (spec:1291).
- `saldo_inicio_mes(saldo_hoy, pagos_regulares_mes)` → `Decimal` (spec:8744, spec:1569).
- `deshacer(saldo_actual, pago)` → `Decimal`. Con `antes: 1` el saldo no sube (spec:8748); con otro pago sube `principalOf` (spec:1602).
- `da_logros(pago)` → `False` con `antes: 1` (spec:8746, 8747).
- `inicio_del_plan(hoy, start_at=None, pagos=())` → el día 1 del inicio de 6bu.18 (spec:7480, 7481).
- `acepta_pago_antes(pago, hoy, start_at=None, pagos=(), deudas=None, lectura="inicio", exigir_dia=False)` → `(True|False|None, motivo)`. `None` es «el pago no trae `antes`: regla de hoy», que este modelo no cubre (spec:8740, spec:8750).
- `acepta_archivo(pagos, hoy, start_at=None, deudas=None, **kw)` → `False` si un pago `antes` no pasa.
- `parte_mes1(deudas, pagos_mes, presupuesto, camino="bola"|"avalancha")` → por deuda: `inicio`, `interes`, `c`, `parte`, `recibe_extra`, `parte_mostrada`. Es un modelo chico del mes 1, no el motor: cubre lo de más a una sola deuda que no termina este mes. Fuera de eso, `parte_mostrada` es `None` (spec:8744, 1288, 1289, 7220, 8593).
- `faltan_fila(parte_mostrada, pagado, c, falta_para_terminar=None)` y `fila_pagada(faltan)` (spec:8594, spec:8719).

## La autoprueba

108 comprobaciones. Cada esperado está escrito a mano en el caso, con su cuenta en un comentario y su renglón del spec. Casos del anexo (k123.md:72 a 80): Revisión (₡440,000 queda en ₡440,000; interés ₡14,155), tarjeta con mínimo con céntimos, préstamo con póliza, compra a cuotas (con y sin céntimos), dólares (tarjeta y préstamo con póliza con céntimos), la deuda que recibe lo de más (sola y con un préstamo, bola de nieve y avalancha), deshacer, respaldo y archivo en el mes y en otro mes. Además: «No la sé» con 36.48, el empate de medio colón, los dos bordes de las preguntas 2 y 3, el punto 1 caso por caso, y la moneda fuera de la lista (cinco casos que levantan `ValueError` y dos controles).

Los 10 mutantes hacen fallar la autoprueba: el saldo baja; el interés sale de B; se acepta otro mes; redondeo al par; deshacer sube; S0 sin la póliza; el mínimo sin redondear; la hoja pregunta por la que vence hoy; dólares al entero; una moneda fuera de la lista pasa callada.

## Renglones del spec que usé

6v8.54: 8727 a 8761. U2: 1568 a 1570, 1602, 1657. Convenciones C1 a C4 y F1: 1279 a 1282, 1288, 1289, 1291. P6: 1219. `dueMin`: 7204, 7205, 7208. Cuotas, c: 7747. Interés anotado en el mes 1 (8e.5): 7220. 6bu.18: 7472 a 7493. `dueIn`: 8086. «Tocaba pagar»: 4801, 4802. Pago a medias (6bh.3): 8593, 8594, 8719. Anexo: k123.md 24, 28, 45 a 53, 68 a 80.

## Preguntas

1. **«No de otro mes», ¿otro mes que cuál?** (spec:8740 y 8750). Leí: un pago `antes` del respaldo o del archivo se acepta si su mes no es anterior al del inicio de 6bu.18 (el de `S.startAt`; sin ella, el del pago más viejo o el de hoy) y su fecha es anterior a hoy. Por qué: la frase habla de una fecha «anterior a S.startAt, pero no de otro mes», o sea, del mes de `S.startAt`; y la fecha del punto 3 siempre es de antes de hoy. Hay otras dos lecturas, y las dos se pueden pedir con `lectura=`:
   - `mes_de_hoy`: el mes de hoy. Con esa, un respaldo restaurado el mes siguiente se rechaza entero, y el respaldo entre dos teléfonos deja de pasar. Me parece un error, por eso no la elegí.
   - `mes_de_start_at`: el mismo mes de `S.startAt`. Con esa, quien terminó la bienvenida el 20 oct y armó el plan el 20 nov tiene un pago `antes` del 5 nov que el archivo rechaza, aunque lo hizo la app.
   Con el reloj del 20 nov 2026 y `startAt` ese día, las tres dan lo mismo en los casos del anexo (5 nov sí; 5 oct y 5 dic no).
2. **La cuota no cubre el interés** (spec:8742). Con ₡1,000,000 al 36 % y mínimo ₡20,000, la fórmula da `interest` ₡29,709 y `total` ₡20,000: el interés guardado es mayor que el pago. En «Ya pagué», U2 (spec:1583) pone en el campo solo lo disponible. El punto 3 no lo dice. Seguí el punto 3 tal cual: `interest` 29,709, capital 0 (F1), inicio de mes = B. ¿Lo acepta `okFile` con interés mayor que el total?
3. **Saldo menor que el mínimo** (spec:8739). `dueMin(d)` con el saldo B da B + interés: con ₡10,000 y mínimo ₡46,000, el pago es ₡10,300 y S0 sale ₡19,709, casi el doble de B. Seguí el texto (`dueMin(d)` con la deuda como se guardó). ¿Es lo que se quiere, o el monto debería salir del saldo de inicio?
4. **¿S0 se redondea?** (spec:8742). El spec no lo dice. No lo redondeo. Con S0 al céntimo el interés puede cambiar solo si `S0 × tasa` cae muy cerca de una mitad. Con coma flotante (como en JavaScript), el empate de la autoprueba (₡114,684.50 al 12 %, S0 = 123,450 exacto) también da 1234.5 y sube a 1,235; lo medí en Python, que usa el mismo flotante. En otros casos cerca de una mitad el flotante podría dar distinto que la cuenta exacta.
5. **`dueMin` en dólares, a dólares enteros** (spec:1282, C4). $73.52 da $74. Lo tomé de C4. Si la app lo hace al céntimo, el caso de dólares cae.
6. **El día de pago.** El punto 3 no lo usa, y el punto 1 tampoco. Las funciones lo reciben y no lo usan. Los «25 de 56» de Revisión (spec:8728) dependen de la ventana de Hoy, que sí usa el día de pago. No los reproduje: no leí esa carpeta. Ojo: la hoja puede salir en combinaciones donde Hoy no diría «Tocaba pagar».
7. **Dos deudas con el mismo día** (spec:8737). El spec no dice el orden. Dejé el de la lista.
8. **«Saldo de más de ₡0»** (spec:8733). Usé `> 0`. En otro lugar (spec:5899, H2) «saldo mayor que 0» es `> 0.005`.
9. **«Ningún pago regular anotado este mes»** (spec:8735). Lo leí por la fecha del pago en el mes de hoy, sin «extra» (`monthRegular`). Un adelanto con fecha del mes pasado que cuenta para este mes no lo miro. En una deuda recién anotada no puede haberlo.
10. **El día en el archivo** (spec:8750, «con la fecha del punto 3»). Por defecto no exijo que el día sea el de la deuda (`exigir_dia=False`). Por qué: si la persona cambia el día de la deuda después, el respaldo se rechazaría entero; y una deuda quitada no se puede revisar. Con `exigir_dia=True` se exige.
11. **Qué cuenta como `antes: 1`.** Solo el número 1. `true`, `"1"` y `2` se rechazan. Un pago con `antes` y `extra`, o con `antes` y `pre`, también: el punto 3 dice «pago regular» y el anexo dice «no reutilices pre». Un `antes` de una deuda que ya no está se acepta.
12. **Las horas.** «En el historial, el CSV y las horas cuenta como un pago más» (spec:8750). No lo modelo. ¿Las horas cuentan el capital del pago `antes` aunque el saldo no bajó en la app?
13. **Interés anotado contra el del motor.** El pago guarda el interés al colón (₡14,155) y el motor del mes 1 usa el mayor entre el suyo al céntimo (₡14,155.35) y el anotado (spec:7220). Lo modelé así. La diferencia es de menos de ₡0.50 y no cambia filas en los casos de la autoprueba.
14. **`parte_mes1` es chico.** Solo lo de más a una deuda que no termina este mes, sin «Faltan de anotar» ni deudas quitadas. El redondeo de las partes sigue 6bh.3 en ese caso. Para lo demás, la comparación tiene que usar el motor de `mathcheck.py`.
