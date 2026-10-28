# v7702 · prueba independiente de «Tu mes» que se mueve (spec 6t, v7.70.2)

Escrita desde el texto de 6t por alguien que no construye (regla 12, 6t.3), sin ver el prototipo ni la prueba de quien construye.
Corre con `python v7702test.py` desde `pruebas/` (o un caso: `SOLO=t03-anio` o `SOLO=t03`, o `python v7702/t03-anio.py`).
Reloj fijo: miércoles 28 de octubre de 2026, 10:00 (Costa Rica), el día del ejemplo de 6t.2; t04 usa otros relojes (31 dic, 1 ene, 31 mar, 1 abr).
Datos de base: salario ₡900,000, lo básico ₡400,000, pago al mes ₡100,000 en tres deudas (bola de nieve), ahorro al mes ₡20,000, Marchamo
₡210,000 en diciembre; día de pago 30 (corte del ciclo: 30 de setiembre). Lo que te queda: ₡362,500.

## Qué mide cada caso

| Caso | Spec | Qué mide | Con la v7.70.1 |
|---|---|---|---|
| t01-ahorro | 6t.1 | «Ahorro de emergencia» con fm = 0, A = 0, a medias (dos filas: «Apartado ✓» −a con ok, «Por apartar» −(fm − a)), una entrada el mismo día de pago, justo, de más; un «Usé» no resta de A; las dos filas abren lo mismo que la única; con el PRO, la barra una vez y debajo de la segunda | a, b, e, f pasan (como hoy); c, d, g fallan |
| t02-deudas | 6t.1 | «Tus deudas» sin pagar; una pagada de varias; un pago parcial; las dos con un «extra» que no cuenta; todas pagadas; P ≥ D sin todas; una que queda en ₡0 con otras vivas; la última deuda pagada (sin deudas con saldo: como hoy, una fila); con el PRO, la barra una vez | a, e, f, h pasan (como hoy); b, c, d, g, i fallan |
| t03-anio | 6t.2 | con los botones de la hoja: «Ya lo pagué» en un gasto de cada año deja de restar en la cajita «Apartá al mes», en «Tu mes», en lo que te queda, arriba y en Hoy; la fila de la lista dice «Pagado ✓» sin «{monto} al mes»; con todos pagados la fila «Gastos del año» no sale; «Todavía no lo pagué» lo devuelve sin recargar; en inglés | a y e pasan (sin nada pagado de cada año); b, c, d, f fallan |
| t04-reloj | 6t.2 | diciembre pagado el 28 oct: ₡0 el 28 oct y el 31 dic, vuelve el 1 ene 2027; marzo pagado el 20 feb 2027: ₡0 el 31 mar, vuelve el 1 abr; uno pagado el ciclo pasado sigue restando | a, b, d fallan; c, e, f pasan (como hoy) |
| t05-suma | 6t.1, 6t.3 | ₡8,000.50 apartados: los dos montos suman exacto fm; A = 19,999.40 da dos filas (−₡19,999 y −₡1) y A = 19,999.60 una (margen de 0,5); pagos con céntimos; ahorro al mes y pago al mes con céntimos, todo junto | c pasa (como hoy); a, b, d, e fallan |
| t06-anchos | 6t.3 | 320/390/440 × ES/EN × día/noche con las dos parejas a la vez y un gasto del año pagado: filas y suma, en pantalla, montos en columna y en un renglón, «−» a 2 px o más del nombre, la fila hecha con los colores de una fila única hecha de hoy y la otra con los de una sin hacer, la fila del gasto pagado sin «al mes» | falla en las 12 (filas, suma con el modelo, colores de las filas nuevas, la lista); en pantalla, columna, renglón y «−» pasan |

Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide; `info_*` solo se leen; `errores*` vacíos.
En cada estado, `revisar_mes` pone: `ok_*_filas_como_6t` (título, línea chica, monto y ok de cada fila, en orden), `ok_*_filas_suman_lo_que_te_queda`
(«Te llega al mes» menos las filas que se ven = el total que se ve), `ok_*_lo_que_te_queda` (= el modelo), `ok_*_arriba_igual` (#moneyCard),
`ok_*_hoy_igual` (#untilCard), `ok_*_cajita_gastos_del_anio` (#yearlyCaj), `ok_*_menos_pegado` («−₡…» sin espacio, un renglón) y, con el ahorro
a medias, `ok_*_ahorro_par_suma_fm` y `ok_*_ahorro_par_montos`.

## De dónde salen los números

De `modelo_mes` y `anual_pagado` en `_v7702.py`, escritos desde 6t con el estado crudo: no se llama a `yearlyMonthly`, `monthParts`, `yrDone`,
`freeCash` ni `monthPayments`. Lo que te queda = salario − lo básico − (D con deudas con saldo, o P sin ellas) − fm − Σ(pagado en el ciclo ? 0 :
round(monto/12)). «Pagado en el ciclo» de uno de cada año con mes M: la fecha de pago está entre el 1 del mes siguiente al M anterior y hoy (el
ejemplo de 6t.2: diciembre pagado el 28 oct 2026 → ₡0 hasta el 31 dic 2026, ₡10,000 desde el 1 ene 2027; t04 comprueba que el modelo da eso).
«Todas pagadas» (`debtsDone`) no se modela: el caso lo sabe por cómo armó los pagos (t02 e).

## Cómo encuentra las cosas (sin clases ni ids nuevos)

Las filas de «Tu mes» son los `.row-btn` de `#payOrder` (como en la v7.70.1): el título es el texto de `.name` sin su `<small>`, la línea chica el
`<small>`, el monto `.amt` (y su `.nw`), «hecha» la clase `ok`, lo que abre `data-action`/`data-tab`/`data-scroll`/`data-f`/`data-sheet`; las barras
del PRO son `.pfbar` con `--c:var(--ring-2)` (deudas) o `--ring-3` (ahorro). Si quien construye arma las dos filas con otra forma (otro elemento,
sin `.row-btn`), la prueba falla y hay que decidir cuál cambia; 6t dice «dos filas» y «la clase ok de hoy», así que se leen como filas de hoy.
Lo que te queda, además: `#moneyCard .big` (arriba de Tu plata) y `#untilCard .num` (Hoy). Gastos del año: `#yearlyCaj .num` y las filas
`[data-action=yearly-view]` de `#yearlyCard`; «lo de debajo del monto» es el `<small>` dentro de `.amt`.

## Dudas del spec (se leyeron así; que las confirme Wilmer o quien escribió 6t)

1. **«El recibo».** 6t.2 dice que se mueve «Lo que te queda (Tu plata, Hoy y el recibo)» y 6t.3 pide «Hoy y el recibo»; pero 6o (v7.66, «El recibo
   ya no existe desde la v7.57: donde el borrador dice «el recibo», se compara con «Tu mes»») dice que el recibo ya no está. La prueba mide Tu mes
   (#mnTot), el número de arriba de Tu plata (#moneyCard) y la cajita «Hasta tu día de pago» de Hoy (#untilCard), que es la que abre «Tu mes».
2. **fm = 0 con algo apartado.** La tabla de 6t.1 dice para fm = 0 «Como hoy: «Por apartar, lo que puedas», sin monto». Pero hoy (v7.70.1), con
   fm = 0 y una entrada en el ciclo, la fila dice «Apartado ✓» (fundDone es `ap > 0` cuando fm es 0). Solo se prueba fm = 0 con A = 0, que en las
   dos lecturas da «Por apartar, lo que puedas»; el caso fm = 0 con A > 0 queda sin probar hasta que se aclare.
3. **El borde del margen.** «0 < A < fm (con el margen de hoy, −0,5)» se lee como dos filas cuando 0 < A < fm − 0,5, y una fila «Apartado ✓» cuando
   A ≥ fm − 0,5 (el `fundDone` de hoy). t05 b (19,999.40 → dos filas, −₡19,999 y −₡1) y c (19,999.60 → una) dependen de esta lectura.
4. **Cómo se redondea la pareja con céntimos.** 6t dice que la suma es exacta pero no qué fila lleva el medio colón. La prueba acepta cualquier
   reparto que sume exacto fm y deje cada monto a menos de ₡1 de su cuenta (t05 a: ₡8,000 + ₡12,000 o ₡8,001 + ₡11,999).
5. **P ≥ D sin todas pagadas (t02 f).** «Una fila, como hoy… con su línea de hoy»: se exige una fila con −D y no se mira la línea (hoy dice
   «Pagadas 1 de 3»).
6. **«La última deuda pagada».** Se lee como: la única deuda con saldo se paga entera en este ciclo y ya no hay deudas con saldo; entonces 6t dice
   «sin deudas con saldo queda como hoy»: una fila «Tus pagos de este mes» con lo pagado, sin dos filas aunque lo pagado sea menos que el pago al
   mes (t02 h). El caso de una deuda en ₡0 con otras vivas es t02 g (dos filas).
7. **La lista de «Gastos del año» sin «{monto} al mes».** 6t no dice qué va debajo del monto de un gasto de cada año pagado; la prueba exige que no
   diga «al mes» ni el monto al mes, y deja pasar cualquier otra cosa (o nada).
8. **«Sin texto nuevo» y la línea «Pagadas {n} de {m}».** Con dos filas, la primera dice «Pagado ✓» y la segunda «Por pagar»; ya no sale «Pagadas 1
   de 3». La prueba lo exige así, como dice la tabla.

## Cómo se probó la prueba

- Con la v7.70.1 (275803e): ver la tabla. Ningún `ok_control_*` falla y no hay errores de consola. Lo que pasa con la v7.70.1 es lo que 6t deja
  como hoy (A = 0, fm = 0, justo, de más, sin pagar, todas pagadas, P ≥ D, la última deuda, el 1 del mes siguiente, el ciclo pasado, el borde de 0,5)
  y, en t06, las medidas que no cambian.
- Con una maqueta de 6t hecha por quien escribió la prueba (un guion puesto con `V7702_INIT=archivo.js`, fuera del repo; no es la construcción)
  pasan los 6, con las dos letras. Cada mutante de la maqueta tumba lo suyo: la regla vieja de `yearlyMonthly` (t03 b–d y f, t04 a, b, d,
  t05 e), redondear cada fila de la pareja por su lado (t05 a, suma), la barra del PRO en las dos filas (t01 g, t02 i), la primera fila que
  abre otra cosa (`*_las_dos_abren_lo_mismo`), el corte con «>» en vez de «≥» (t01 d), sin la pareja del ahorro (t01 c, d, g) o de las deudas
  (t02 b–d, g, i), la pareja también sin deudas con saldo (t02 h) y la lista del año con «al mes» (t03 y t04 `*_lista_anual_como_la_cuenta`).
- Tiempos (este contenedor): unos 2 min 30 s la corrida entera, con cualquiera de las dos letras (t06, 60 s; los otros, 13 a 23 s).

## Lo que esta prueba no ve

iPhone y Safari (6t, «No comprobado»), VoiceOver, la quincena del PRO (`y1`, `y2`: 6t.2 dice que se mueve, 6t.3 no lo pide) y las pruebas viejas
que modelan la regla vieja de `yearlyMonthly` (6t.3: las pone al día quien construye).
