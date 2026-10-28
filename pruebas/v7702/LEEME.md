# v7702 · prueba independiente de «Tu mes» que se mueve (spec 6t, v7.70.2)

Escrita desde el texto de 6t por alguien que no construye (regla 12, 6t.3), sin ver el prototipo ni la prueba de quien construye.
Corre con `python v7702test.py` desde `pruebas/` (o un caso: `SOLO=t03-anio` o `SOLO=t03`, o `python v7702/t03-anio.py`).
Reloj fijo: miércoles 28 de octubre de 2026, 10:00 (Costa Rica), el día del ejemplo de 6t.2; t04 usa otros relojes (31 dic, 1 ene, 31 mar, 1 abr).
Datos de base: salario ₡900,000, lo básico ₡400,000, pago al mes ₡100,000 en tres deudas (bola de nieve), ahorro al mes ₡20,000, Marchamo
₡210,000 en diciembre; día de pago 30 (corte del ciclo: 30 de setiembre). Lo que te queda: ₡362,500.

## Qué mide cada caso

| Caso | Spec | Qué mide | Con la v7.70.1 |
|---|---|---|---|
| t01-ahorro | 6t.1 | «Ahorro de emergencia» con fm = 0 (con y sin algo apartado), A = 0, a medias (dos filas: «Apartado ✓» −round(a) con ok, «Por apartar» −(fm − round(a))), una entrada el mismo día de pago, justo, de más; un «Usé» no resta de A; las dos filas abren lo mismo que la única; con el PRO, la barra una vez y debajo de la segunda | a, b, e, f, h pasan (como hoy); c, d, g fallan |
| t02-deudas | 6t.1 | «Tus deudas» sin pagar; una pagada de varias; un pago parcial; las dos con un «extra» que no cuenta; todas pagadas; P ≥ D sin todas; una que queda en ₡0 con otras vivas; la última deuda pagada (sin deudas con saldo: como hoy, una fila); con el PRO, la barra una vez | a, e, f, h pasan (como hoy); b, c, d, g, i fallan |
| t03-anio | 6t.2 | con los botones de la hoja: «Ya lo pagué» en un gasto de cada año deja de restar en la cajita «Apartá al mes» de la tarjeta, en «Tu mes», en lo que te queda, arriba y en Hoy; la cajita «Apartá al mes» de la hoja pasa a ₡0 (F6); la lista dice «Pagado ✓» sin «{monto} al mes»; con todos pagados la fila «Gastos del año» no sale; «Todavía no lo pagué» lo devuelve sin recargar; en inglés | a pasa; b, c, d, e (la hoja antes de «Todavía no lo pagué»), f fallan |
| t04-reloj | 6t.2 | diciembre pagado el 28 oct: ₡0 el 28 oct y el 31 dic, vuelve el 1 ene 2027; marzo pagado el 20 feb 2027: ₡0 el 31 mar, vuelve el 1 abr; uno pagado el ciclo pasado sigue restando; la hoja (F6) | a, b, d fallan; c, e, f pasan (como hoy) |
| t05-suma | 6t.1, 6t.3 | ₡8,000.50 apartados: exacto −₡8,001 y −₡11,999; A = 19,999.40 da dos filas (−₡19,999 y −₡1) y A = 19,999.60 una (margen de 0,5); pagos con céntimos; ahorro al mes y pago al mes con céntimos, todo junto | c pasa (como hoy); a, b, d, e fallan |
| t06-anchos | 6t.3 | 320/390/440 × ES/EN × día/noche con las dos parejas a la vez y un gasto del año pagado: filas y suma, en pantalla, montos en columna y en un renglón, «−» a 2 px o más del nombre, la fila hecha con los colores de una fila única hecha de hoy y la otra con los de una sin hacer, la fila del gasto pagado sin «al mes» | falla en las 12 (filas, suma con el modelo, colores de las filas nuevas, la lista); en pantalla, columna, renglón y «−» pasan |
| t07-mes | 6t.1 (F2) | P del mes de calendario: día de pago 15 (pagos antes y después del 15, uno del mes pasado después del día de pago), día de pago 30 (uno del 30 de setiembre), el 31 dic con reloj el 15 ene (P = 0) y con un pago de enero, una deuda quitada, un «extra» | d pasa (como hoy); a, b, c, e, f, g fallan |
| t08-bordes | 6t.1 (F3), 6t.2 (m3, m4, F6) | ₡0.30 de ₡20,000 y $0.30 de $50 (una fila), $0.60 de $50 (dos: −$1 y −$49), un pago de ₡0.40 (una fila); ₡95,001 ÷ 12 = ₡7,917 (no 7,916); pagado el último día de su mes de cobro: ₡0 ese día y vuelve al día siguiente (diciembre y marzo); la hoja (F6) | a, b, d, e, g, i pasan (como hoy; tumban a m3 y m4); c, f, h, j fallan |
| t09-quincena | 6t.2 | PRO con «Por quincena» (₡450,000 del 1 al 15) y sin deudas: «Primera» y «Segunda» (#pfQ1, #pfQ2) = a1 − (e1 + y1) y a2 − (e2 + y2 + fm), y1 = ⌊yr ÷ 2⌋; se mueven con «Ya lo pagué» y vuelven con «Todavía no lo pagué»; q1 + q2 = lo que te queda | a, c pasan; b falla |

Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide; `info_*` solo se leen; `errores*` vacíos.
En cada estado, `revisar_mes` pone: `ok_*_filas_como_6t` (título, línea chica, monto y ok de cada fila, en orden), `ok_*_filas_suman_lo_que_te_queda`
(«Te llega al mes» menos las filas que se ven = el total que se ve), `ok_*_lo_que_te_queda` (= el modelo), `ok_*_arriba_igual` (#moneyCard),
`ok_*_hoy_igual` (#untilCard), `ok_*_cajita_gastos_del_anio` (#yearlyCaj), `ok_*_menos_pegado` («−₡…» o «−$…» sin espacio, un renglón) y,
con una pareja a medias, `ok_*_{ahorro|deudas}_pareja_suma_exacta` y `ok_*_{ahorro|deudas}_pareja_primera_redondeada`.

## De dónde salen los números

De `modelo_mes` y `anual_pagado` en `_v7702.py`, escritos desde 6t con el estado crudo: no se llama a `yearlyMonthly`, `monthParts`, `yrDone`,
`freeCash` ni `monthPayments`. Lo que te queda = salario − lo básico − (D con deudas con saldo, o lo pagado desde el último día de pago sin ellas)
− fm − Σ(pagado en el ciclo ? 0 : round(monto/12)). P de la pareja de deudas: los pagos sin «extra» del mes de calendario hasta hoy, también de
deudas quitadas, redondeado (F2). A: las entradas positivas desde el último día de pago; con round(a) = 0, como A = 0 (F3). «Pagado en el ciclo» de uno de cada año con mes M: la fecha de pago es el 1 del mes siguiente al M anterior o después (el
ejemplo de 6t.2: diciembre pagado el 28 oct 2026 → ₡0 hasta el 31 dic 2026, ₡10,000 desde el 1 ene 2027; t04 comprueba que el modelo da eso).
«Todas pagadas» (`debtsDone`) no se modela: el caso lo sabe por cómo armó los pagos (t02 e).

## Cómo encuentra las cosas (sin clases ni ids nuevos)

Las filas de «Tu mes» son los `.row-btn` de `#payOrder` (como en la v7.70.1): el título es el texto de `.name` sin su `<small>`, la línea chica el
`<small>`, el monto `.amt` (y su `.nw`), «hecha» la clase `ok`, lo que abre `data-action`/`data-tab`/`data-scroll`/`data-f`/`data-sheet`; las barras
del PRO son `.pfbar` con `--c:var(--ring-2)` (deudas) o `--ring-3` (ahorro). Si quien construye arma las dos filas con otra forma (otro elemento,
sin `.row-btn`), la prueba falla y hay que decidir cuál cambia; 6t dice «dos filas» y «la clase ok de hoy», así que se leen como filas de hoy.
Lo que te queda, además: `#moneyCard .big` (arriba de Tu plata) y `#untilCard .num` (Hoy). Gastos del año: `#yearlyCaj .num` y las filas
`[data-action=yearly-view]` de `#yearlyCard`; «lo de debajo del monto» es el `<small>` dentro de `.amt`.

## Dudas del spec

Las dudas 1 a 4 de la primera versión (el recibo, fm = 0 con algo apartado, el margen de 0,5 y el redondeo de la pareja) las contestó el spec
(2ff39a4 y b04137f) y la prueba sigue esas respuestas. Quedan estas lecturas:

1. **P ≥ D sin todas pagadas (t02 f).** «Una fila, como hoy… con su línea de hoy»: se exige una fila con −D y no se mira la línea (hoy dice
   «Pagadas 1 de 3»).
2. **«La última deuda pagada».** Se lee como: la única deuda con saldo se paga entera en este ciclo y ya no hay deudas con saldo; entonces 6t dice
   «sin deudas con saldo queda como hoy»: una fila «Tus pagos de este mes» con lo pagado desde el último día de pago (monthParts().paid, que 6t.1
   dice que no cambia), sin dos filas aunque sea menos que el pago al mes (t02 h). Una deuda en ₡0 con otras vivas es t02 g (dos filas).
3. **La lista de «Gastos del año» sin «{monto} al mes».** 6t no dice qué va debajo del monto de un gasto de cada año pagado; la prueba exige que no
   diga «al mes» ni el monto al mes, y deja pasar cualquier otra cosa (o nada).
4. **«Sin texto nuevo» y la línea «Pagadas {n} de {m}».** Con dos filas, la primera dice «Pagado ✓» y la segunda «Por pagar»; ya no sale «Pagadas 1
   de 3». La prueba lo exige así, como dice la tabla.
5. **La quincena sin deudas (t09).** Se prueba sin deudas para que dA y dB sean 0 y la cuenta de 6q N6 no dependa de monthPayments. Con deudas la
   quincena no se mira aquí.

## Cómo se probó la prueba

- Con la v7.70.1 (275803e): ver la tabla; los 9 casos fallan, con la letra del contenedor y con la angosta. Ningún `ok_control_*` falla y no hay
  errores de consola. Lo que pasa con la v7.70.1 es lo que 6t deja como hoy.
- Con una maqueta de 6t hecha por quien escribió la prueba (un guion puesto con `V7702_INIT=archivo.js`, fuera del repo; no es la construcción)
  pasan los 9, con las dos letras. Cada mutante de la maqueta tumba lo suyo:
  - m3 (`Math.floor` en monto ÷ 12): t08 e y j, t09; m4 (el pago del último día del mes de cobro cuenta para el ciclo siguiente): t08 g e i;
  - P desde el último día de pago (la lectura vieja de F2): t07; sin F3: t08 a y b; la primera fila con `Math.floor(a)`: t05 a;
  - la hoja con el monto de antes (sin F6): t03, t04 y t08 `*_hoja_apartar*`; la regla vieja de `yearlyMonthly`: t03, t04, t05 e, t08, t09;
  - redondear cada fila de la pareja por su lado (t05 a), la barra del PRO en las dos filas (t01 g, t02 i), la primera fila que abre otra cosa
    (`*_las_dos_abren_lo_mismo`), el corte con «>» en vez de «≥» (t01 d), sin la pareja del ahorro (t01) o de las deudas (t02, t07), la pareja
    también sin deudas con saldo (t02 h) y la lista del año con «al mes» (t03, t04, t08 `*_lista_anual_como_la_cuenta`).
- Tiempos (este contenedor): unos 3 min 30 s la corrida entera, con cualquiera de las dos letras (t06, 60 s; los otros, 8 a 31 s).

## Lo que esta prueba no ve

iPhone y Safari (6t, «No comprobado»), VoiceOver, la quincena con deudas y las pruebas viejas que modelan la regla vieja de `yearlyMonthly`
(6t.3: las pone al día quien construye).
