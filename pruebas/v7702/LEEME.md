# v7702 · prueba independiente de «Tu mes» que se mueve (spec 6t, v7.70.2)

Escrita desde el texto de 6t por alguien que no construye (regla 12, 6t.3), sin ver el prototipo ni la prueba de quien construye.
Corre con `python v7702test.py` desde `pruebas/` (o un caso: `SOLO=t03-anio` o `SOLO=t03`, o `python v7702/t03-anio.py`).
Reloj fijo: miércoles 28 de octubre de 2026, 10:00 (Costa Rica), el día del ejemplo de 6t.2; t04, t07, t08, t10 y t12 h usan otros relojes (los dice cada caso).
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
| t10-gracia | 6t.2 b (A), 6t.5 punto 5 | Riteve de setiembre (₡14,500 → ₡1,208): «Ya lo pagué» el 28 oct pregunta «¿De cuál setiembre es este pago?» con «✓ El que pasó · Set. 2026 · Seguís apartando» (marcada), «El próximo · Set. 2027 · Dejás de apartar» y «Guardar», sin guardar nada antes; «El que pasó» guarda paid sin next y sigue restando ₡1,208 («Pagado ✓» con «₡1,208 al mes», la hoja ₡1,208); «El próximo» guarda next = 1 y resta ₡0; «Todavía no lo pagué» borra paid y next; la gracia el 30 nov (sigue «Pagado ✓») y el 1 dic (ya no); con next = 1 el 1 dic y el 30 set 2027, ₡0; Regalos el 1 ene 2027 («Dic. 2026», «Dic. 2027»); fuera de la gracia (15 ene) no pregunta y borra un next viejo; en su mes (20 set) no pregunta y resta ₡0; después del cobro (spec 0eb7d84): Riteve con «El próximo» el 1 oct, 30 nov y 1 dic 2027 y Regalos pagado el 28 oct el 1 ene y 1 mar 2027; en cada reloj, el botón de la hoja («Todavía no lo pagué» o «Ya lo pagué») | c pasa (la v7.70.1 nunca deja de restar; la tumba un 6t.2 sin gracia); a, b, d, e, f, g, h, i, j, l fallan |
| t11-pagaste-todo | 6t.4 B, 6t.5 puntos 1–4, 7, 8 | con la hoja de «Ya pagué» de verdad (Hoy → «Pagos de este mes» → la deuda → «Ya pagué»), deudas al 0 %: Tarjeta B ₡20,000 de su parte de ₡45,000 → «¿Pagaste todo lo de Tarjeta B este mes?», «Según tu plan» ₡45,000, «Pagaste» ₡20,000, «Sí, era todo», «No, me falta pagar», «Si era todo, tenés ₡25,000 más para gastar este mes.», sin el formulario y sin nada guardado; después de «Sí» y «No» sale el aviso de las horas y se vuelve a «Pagos de este mes», al día (desde la tarjeta de Hoy, sin hoja); «Sí» guarda el pago como se escribió con all: 1 y D' = 75,000 («Pagado ✓» −₡20,000, «Por pagar» −₡55,000, ₡387,500 en Tu mes, arriba y Hoy); Deshacer quita pago y marca; «No» guarda sin marca; ₡5,000 (menos del mínimo) no pregunta y ₡10,000 (el mínimo) sí; la deuda por terminar (₡20,000, mín. ₡20,000, paga ₡15,000) no pregunta; con fecha del mes pasado no pregunta; «Me cayó plata extra» no pregunta; «Terminás» sube un mes con «Sí» (10 → 11 en la maqueta) | e, h pasan (como hoy); a, b, c (las dos filas de 6t.1), c2, d (las dos filas), f, g fallan |
| t12-marca | 6t.5 puntos 1, 2, 6, 8 | la marca all: 1 puesta en los datos: una (D' 75,000); dos pagos en el mes con la marca en el segundo; dos deudas marcadas (D' 55,000: −₡30,000 / −₡25,000); el resto pagado después (D' = D); pagado de más después de la marca (máx(0, …): D' = D); la deuda marcada y quitada (no resta); la marca del mes pasado (no vale); todas las filas pagadas con la marca («Pagadas este mes ✓» −₡75,000); con el PRO la barra de deudas 26.7 % y 100 % (lo pagado ÷ D') y la quincena (₡211,250 y ₡176,250, dB = D' − dA); el mes siguiente vuelve D; okShared y okFile aceptan next 1 y all 1 y rechazan 2, «1» y true | f, h pasan (como hoy); a, b, c, d, e, k (las dos filas de 6t.1), g, i, j fallan |
| t13-hojas | 6t.2 b, 6t.4 (revisor F6) | las dos hojas nuevas a 320 × ES/EN × día/noche y a 390 en inglés de noche: nada se sale a lo ancho ni la página se corre, ningún texto cortado (fuera de su caja o escondido por overflow), las dos cajitas (`.yv-which`; las `.cajita` de «¿Pagaste todo?») y los dos botones de `.pa-btns` calzan (en columna: mismo borde y ancho; en fila: mismo arriba y alto), y cada frase (yv_which_*, save, pa_*) sale en el idioma de la página, distinta de la del otro idioma y sin la del otro | falla (no hay preguntas) |

Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide; `info_*` solo se leen; `errores*` vacíos.
En cada estado, `revisar_mes` pone: `ok_*_filas_como_6t` (título, línea chica, monto y ok de cada fila, en orden), `ok_*_filas_suman_lo_que_te_queda`
(«Te llega al mes» menos las filas que se ven = el total que se ve), `ok_*_lo_que_te_queda` (= el modelo), `ok_*_arriba_igual` (#moneyCard),
`ok_*_hoy_igual` (#untilCard), `ok_*_cajita_gastos_del_anio` (#yearlyCaj), `ok_*_menos_pegado` («−₡…» o «−$…» sin espacio, un renglón) y,
con una pareja a medias, `ok_*_{ahorro|deudas}_pareja_suma_exacta` y `ok_*_{ahorro|deudas}_pareja_primera_redondeada`.

## De dónde salen los números

De `modelo_mes` y `anual_estado` en `_v7702.py`, escritos desde 6t con el estado crudo: no se llama a `yearlyMonthly`, `monthParts`, `yrDone`,
`freeCash` ni `monthPayments` para esperar un número. Lo que te queda = salario − lo básico − (D con deudas con saldo, o lo pagado desde el último día de pago sin ellas)
− fm − Σ(pagado en el ciclo ? 0 : round(monto/12)). P de la pareja de deudas: los pagos sin «extra» del mes de calendario hasta hoy, también de
deudas quitadas, redondeado (F2). A: las entradas positivas desde el último día de pago; con round(a) = 0, como A = 0 (F3).
Un gasto de cada año (`anual_estado`) sigue 6t.5 punto 5 al pie de la letra: con mes de cobro M y fecha de pago f, k = (mes(f) − M + 12) % 12,
ciclo(f) = año(f) + (mes(f) > M ? 1 : 0), cubre = ciclo(f) − (1 ≤ k ≤ 2 y sin next ? 1 : 0), Y = el año del próximo mes de cobro (este año si
mes(hoy) ≤ M); resta 0 si cubre = Y; «Pagado ✓» también si cubre = Y − 1 y kHoy está entre 1 y 2 (el ejemplo de 6t.2: diciembre pagado el
28 oct 2026 → ₡0 hasta el 31 dic 2026, ₡10,000 desde el 1 ene 2027; Riteve de setiembre pagado el 28 oct 2026 → sigue ₡1,208 y «Pagado ✓»
hasta el 30 nov). «Todas pagadas» (`debtsDone`) no se modela: el caso lo sabe por cómo armó los pagos (t02 e, t12 g).
Con la marca «Sí, era todo» (t11, t12): `modelo_mes(..., partes=...)` recibe la parte del plan de cada deuda marcada, escrita a mano en el caso desde
la regla de bola de nieve con deudas al 0 % (Tarjeta A 30,000, Tarjeta B 45,000, Préstamo C 25,000); resto = máx(0, round(parte − pagado este mes
sin «extra»)), solo deudas vivas con un pago all: 1 de este mes; D' = D − Σ resto; 6t.1 y lo que te queda usan D'. Que la app reparta igual es un
`ok_control_partes` (lee `monthPayments()` solo para ver que el escenario está bien armado, no para esperar nada); las filas de `monthPayments()`
salen en `info_*_partes_app`. «Terminás» (t11 g) no se calcula: se compara con la misma app sin la marca (n(Sí) = n(No) + 1, ver t11).

## Cómo encuentra las cosas (sin clases ni ids nuevos)

Las filas de «Tu mes» son los `.row-btn` de `#payOrder` (como en la v7.70.1): el título es el texto de `.name` sin su `<small>`, la línea chica el
`<small>`, el monto `.amt` (y su `.nw`), «hecha» la clase `ok`, lo que abre `data-action`/`data-tab`/`data-scroll`/`data-f`/`data-sheet`; las barras
del PRO son `.pfbar` con `--c:var(--ring-2)` (deudas) o `--ring-3` (ahorro). Si quien construye arma las dos filas con otra forma (otro elemento,
sin `.row-btn`), la prueba falla y hay que decidir cuál cambia; 6t dice «dos filas» y «la clase ok de hoy», así que se leen como filas de hoy.
Lo que te queda, además: `#moneyCard .big` (arriba de Tu plata) y `#untilCard .num` (Hoy). Gastos del año: `#yearlyCaj .num` y las filas
`[data-action=yearly-view]` de `#yearlyCard`; «lo de debajo del monto» es el `<small>` dentro de `.amt`.

Las dos preguntas (t10, t11) se leen por su texto, sin clases ni ids: el texto de `#sheet` (innerText, sin distinguir mayúsculas en las etiquetas de
las cajitas, que pueden ir en mayúsculas por CSS), lo tocable más chico que contiene «El que pasó», «El próximo», «Guardar», «Sí, era todo» o «No, me
falta pagar» (`button`, `[role=button]`, `[role=radio]`, `label`), y «marcada» = tiene «✓», `aria-pressed`/`aria-checked` true o un radio marcado.
Para pagar se usa el camino de hoy: el «Ya pagué» de la tarjeta de Hoy si es la deuda que sigue; si no, Hoy → «Pagos de este mes» (`[data-action=month]`)
→ la deuda (`mp-pick`) → «Ya pagué» (`[data-action=pay]`); en la hoja, `#pTotal`, `#pDate` y `[data-action=pay-confirm]`. El pago extra: `[data-action=extra]`,
`#xAmt`, `#xDebt`, `[data-action=extra-confirm]`. Deshacer: `[data-action=undo-pay]` en Progreso y `#confirmYes`. «Terminás todo en unos {n} meses»
se busca en el texto de Deudas. Lo guardado se lee de localStorage.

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
5. **La quincena sin deudas (t09).** Se prueba sin deudas para que dA y dB sean 0 y la cuenta de 6q N6 no dependa de monthPayments. Con deudas
   solo se mira en t12 i, armado para que la parte de lo que vence hasta el 15 (Tarjeta A) no tenga marca: así dA = 30,000 se lea como se lea x.plan.
6. **«Pagado ✓» después del cobro: CONTESTADA** (spec 0eb7d84, 6t.2 b). Vale la fórmula de 6t.5 punto 5: «Pagado ✓» si el pago cuenta para el
   cobro que viene, o si cuenta para el cobro que acaba de pasar y hoy está en los 2 meses después de ese cobro; no importa cuándo se anotó.
   `anual_estado` ya no tiene «ambiguo»: da 'gracia' (resta, con «Pagado ✓» y «al mes») con cubre = Y − 1 y kHoy entre 1 y 2. t10 lo prueba con
   los ejemplos del spec: Regalos pagado el 28 oct 2026, el 1 ene 2027 («Pagado ✓») y el 1 mar 2027 (ya no); Riteve con «El próximo», el 1 oct
   y el 30 nov 2027 («Pagado ✓») y el 1 dic 2027 (vuelve a «Ya lo pagué»). En cada reloj de t10 la hoja ofrece «Todavía no lo pagué» mientras
   dice «Pagado ✓» y «Ya lo pagué» cuando no.
7. **El inglés de las dos preguntas** ya lo escribió quien construye (claves yv_which_* y pa_*). t10 y t11 siguen en español (con los textos
   aprobados del spec); t13 mira que en inglés salgan las frases inglesas del diccionario y no las españolas, no si están bien escritas (eso lo
   revisa una persona antes de la beta, 6t.4).
8. **«Ya anotaste el de {mes corto} {año} el {fecha}.»** espera el sí de Wilmer (6t.2 b): no se prueba. Tampoco qué dice la hoja del gasto en la
   gracia, además de «Apartá al mes» (que se lee como ₡1,208, porque la cuenta lo sigue restando).
9. **«Pagaste · {lo pagado este mes}»** se lee como lo pagado este mes contando el pago que se está anotando (como decía la propuesta, «con este
   pago»). En t11 no hay pagos antes en el mes, así que es el mismo monto; la suma con pagos anteriores se ve en el `{resto}` de la línea (t12 b no
   pasa por la hoja).
10. **Después de «Sí» o «No»: CONTESTADA** (spec f44fc02, 6t.4, que corrige la nota de 0eb7d84): lo mismo que hoy al guardar un pago (v7.70.1,
   `closeSheet()`, regla de 6e8 «una hoja abierta desde otra vuelve a ella»): la pregunta se va, la pantalla se pone al día y sale el aviso de
   las horas; si «Ya pagué» se abrió desde «Pagos de este mes», se vuelve a esa hoja, ya al día; si se abrió desde una tarjeta, no queda hoja.
   t11 lo pide así: en a, b y c2 (abiertos desde «Pagos de este mes») `ok_*_vuelve_a_pagos_de_este_mes` (la hoja abierta con el mismo título
   de antes y la fila de la deuda), `ok_*_sin_pregunta_ni_formulario` y `ok_*_pagos_al_dia` (la fila de la deuda cambió: con «No» dice «Faltan
   {resto}», con «Sí» ya no dice «Faltan»); en g (abierto desde la tarjeta de Hoy) `ok_g_*_ninguna_hoja_abierta`; en todos
   `ok_*_aviso_de_las_horas` (empieza con lo de antes de {hours} en `pay_toast`; la prueba vacía #toast antes de tocar). Además (revisor F1), en
   a, b y c2 UN toque al fondo cierra «Pagos de este mes» y no cambia lo guardado (`ok_*_un_toque_cierra`, `ok_*_un_toque_no_cambia_lo_guardado`).
   Lo mismo en t10 a y b después de «Guardar»: se ve la hoja del gasto al día («Pagado ✓»), y UN toque no deja hoja, no trae la pregunta y no
   cambia paid ni next (`ok_{a,b}_tras_guardar_*`, `ok_{a,b}_un_toque_*`). `cerrar_hoja` toca el fondo hasta cuatro veces y por eso no veía una
   hoja de más en la pila: estos toques usan `un_toque_al_fondo`, que toca una sola vez.
11. **«Terminás» y el interruptor.** La prueba lee `MARCA_MUEVE_PLAN` como variable global: si vale false espera n(Sí) = n(No); si es true o no
   existe (o vive dentro de una función), espera n(Sí) = n(No) + 1, que es lo que se construye según 6t.5 punto 7. El número exacto no se espera:
   solo la diferencia, que sale de la regla (950,000 en vez de 900,000 a ₡100,000 al mes).
12. **Lo que no se prueba de 6t.4:** los pagos de la bienvenida (`pre`), el pago que salda la deuda con una parte mayor que el pago (con deudas al
   0 % la parte nunca pasa del saldo), las compras a cuotas (6t.4 pregunta si entran y el spec no lo contestó), la fusión del respaldo con la marca
   y `monthParts({budget})` de Armá tu plan con D.

## Cómo se probó la prueba

- Con la v7.70.1 (275803e): ver la tabla; los 13 casos fallan, con la letra del contenedor y con la angosta, con los mismos subcasos. Ningún
  `ok_control_*` falla y no hay errores de consola. Lo que pasa con la v7.70.1 es lo que 6t deja como hoy.
- Con una maqueta de 6t hecha por quien escribió la prueba (un guion puesto con `V7702_INIT=archivo.js`, fuera del repo; no es la construcción)
  pasan los 12, con las dos letras. La maqueta hace la regla de 6t.5 punto 5, las dos preguntas en la hoja, la marca en `monthPayments`, D' en
  `monthParts().debt`, `debtsDone` con D', «Terminás» con la marca y los validadores. 42 mutantes, cada uno tumbado por lo suyo:
  - de Revisión 1: m3 (`Math.floor` en monto ÷ 12): t08 e y j, t09; m4 (un pago en el mes de cobro cuenta para el ciclo siguiente): t08 f a i;
    P desde el último día de pago: t07; sin F3: t08 a y b; la primera fila con `Math.floor(a)` o cada fila redondeada por su lado: t05 a; la hoja
    sin F6: t03, t04, t08; la regla vieja de `yearlyMonthly`: t03, t04; la barra del PRO en las dos filas: t01 g, t02 i; la primera fila que abre
    otra cosa: t01, t02; el corte con «>»: t01 d; sin la pareja del ahorro: t01; sin la de deudas: t02, t07; la pareja también sin deudas con
    saldo: t02 h; la lista del año con «al mes»: t03, t04, t08;
  - de 6t.2 b: sin pregunta: t10 a, b, f; next sin efecto: t10 b, e; sin gracia (cuenta para el próximo siempre): t10 a, b, c, d, f; next que no se
    borra: t10 g, i; el año de las cajitas corrido uno: t10 a, f; guardar antes de «Guardar»: t10 a; sin «Pagado ✓» después del cobro (solo
    cuando cuenta para el que viene): t10 a, c, f, j, l (lista y botón de la hoja); con «Pagado ✓» después del cobro solo si el pago se anotó en la
    gracia (la lectura que 0eb7d84 descartó): t10 j y l, lista y botón de la hoja (`ok_j_next_1oct27_*`, `ok_j_next_30nov27_*`, `ok_l_regalos_1ene27_*`);
  - de 6t.4 y 6t.5: sin pregunta: t11 a, b, c2, f, g; el mínimo con el saldo de después: t11 d; sin mirar la fecha: t11 e; guardar antes de tocar:
    t11 a, b, c2, f, g; después de «Sí» o «No» cerrar todo (`closeSheet(true)`) en vez de volver a «Pagos de este mes»: `ok_{a_si,b_no,c2_justo_el_minimo}_vuelve_a_pagos_de_este_mes`
    (y `_pagos_al_dia`); volver al formulario de «Ya pagué»: `ok_*_sin_pregunta_ni_formulario`; volver a «Pagos de este mes» sin ponerla al día:
    `ok_*_pagos_al_dia`; sin el
    aviso de las horas: `ok_*_aviso_de_las_horas` en a, b, c2, g; «Sí» que anota la parte (la A): t11 a, f, g; «Sí» sin marca: t11 a, f, g; «Terminás» que no se mueve: t11 g; sin D':
    t11 a, g, t12 a, b, c, g, i; la marca de cualquier mes: t12 f, h; la deuda quitada que resta: t12 e; sin máx(0, …): t12 k; `debtsDone` con D:
    t12 g; sin validadores: t12 j.
- Revisor F1 y F6 (con la construcción, no con la maqueta): con `app/index.html` de 6dab6eb (que abría la hoja del gasto encima de la pregunta)
  fallan `ok_a_un_toque_no_trae_la_pregunta`, `ok_a_un_toque_cierra`, `ok_b_un_toque_no_trae_la_pregunta` y `ok_b_un_toque_cierra` (el toque deja
  «¿De cuál setiembre es este pago?»); con 5a593c1 pasan. En t11, el mutante de la maqueta que vuelve al formulario tumba
  `ok_{a_si,b_no,c2_justo_el_minimo}_un_toque_cierra`. t13 con guiones puestos encima de 5a593c1: un ancho mínimo de 340 px en la primera cajita y
  el primer botón tumba `*_dentro` y `*_calzan`; correr la segunda 12 px, `*_calzan`; recortar `.sub` y los botones a 70 px con overflow,
  `*_sin_cortar`; poner en I18N.en el español de pa_yes y yv_which_prev, `*_textos_del_idioma` (en inglés y en español: la misma frase en los dos).
  t13 no se corre con la maqueta (la maqueta no tiene esas clases ni el inglés).
- Tiempos (este contenedor, una corrida a la vez): unos 7 min la corrida entera, con cualquiera de las dos letras (t06, 60 s; t10, 74 s;
  t11, 54 s; t13, 40 s; t12, 30 s; los otros, 8 a 30 s).

## Lo que esta prueba no ve

iPhone y Safari (6t, «No comprobado»), VoiceOver, el inglés de las dos preguntas, la quincena con deudas fuera de t12 i, lo de la duda 12 y las
pruebas viejas que modelan la regla vieja de `yearlyMonthly` o de `monthParts` (6t.3: las pone al día quien construye).
