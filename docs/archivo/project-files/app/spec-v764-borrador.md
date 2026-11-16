# Borrador · spec de la v7.64 «Pantallas» (continuación de 6m)

**Estado: borrador, no aprobado.** No está en el spec. Se pega como bloque propio, «6m, v7.64», **después** de la línea «Sin texto nuevo. Sin matemática. Pruebas: `pruebas/v763test.py`…» de la v7.63 (`docs/HOMECOMING-v7-SPEC.md`, l. 2233), cuando Wilmer diga que sí. Escrito el 17 oct contra la v7.63 (`w763/app/index.html`) y el spec de la rama App (`2cc1890`). Corregido el mismo día con la revisión independiente (14 puntos).

**Base:** el plan `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (rama Diseño; §3 P18 a P24, §4 choques, §5b, §5e), `LENGUAJE.md` (las palabras de Wilmer), `docs/DECISIONES.md`, la maqueta Q (`docs/investigacion/2026-10-13/Q/`) y la tanda que contestó Wilmer el 17 oct (spec 8f; página en `/mnt/project-files/app/tanda764/`).

**Qué entra:** P18 a P24 y C25, con las letras de 8f: 1A, 2A, 3B, 4A, 5A, 6A, 7A, 8B, 9C. **Qué no entra:** lo de la v7.65 (8f 10 a 14, P25 a P33, salvo los textos que adelanta Q1), «Por día» (v7.66) y el PRO (v7.70).

**Marcas:**
- `clave` = texto que ya existe en el diccionario de la v7.63.
- **[nuevo · aprobado: fuente]** = texto nuevo que Wilmer ya aprobó.
- **[nuevo · sin aprobar]** = texto nuevo que nadie aprobó. No entra sin su sí.
- **[Revisión]** = toca un número que se muestra: pasa por la revisión de la matemática.
- **[aparte]** = se aparta de algo aprobado antes, con la letra de Wilmer.
- **[Q n]** = decidido por quien construye, corregible por Wilmer (lista al final).
- **[P n]** = pregunta para Wilmer; no entra sin su sí.
- **[sin fuente]** = sale de la maqueta, sin decisión de Wilmer.

---

## Texto para pegar: «6m, v7.64»

### 6m.1 · Hoy (v7.64; P18; 8f 1 a 5)

Reemplaza el «Orden en Hoy» de 6l F (l. 810). Manda sobre 6l A D2-A (l. 761) en dónde van las horas.

- **6m.1 a · Orden (LENGUAJE 1 y 7; 8f 5; PF4 B; Q1 A).** De arriba abajo: la tarjeta del nombre, cuando sale [Q3]; la tarjeta del pago; la tarjeta de instalar o de copia de U3, cuando sale; la fila de plata extra; el aviso de compras a cuotas, cuando sale [Q3]; las cuatro cajitas; la línea de la tasa supuesta, cuando sale; los próximos pasos; el consejo [Q4]; «¿Cómo funciona esta pantalla?».
- **6m.1 b · La tarjeta del pago (LENGUAJE 1).** Arriba, el arte de la ventana en franja, dentro de la tarjeta. Después «TU PRÓXIMO PAGO» (`eb_next`), el monto grande, el nombre y el día, «Ya pagué» (`paid_btn`, albaricoque, 6m.10) y «Ver los {n} pagos del mes» (`focus_list`). Con todo pagado, lo de hoy (`focus_done_t`, `focus_done_b`). Lo que dice y lo que abre no cambia.
- **6m.1 c · Sin bajar (LENGUAJE 7).** El pago y «Ya pagué» se ven enteros sin bajar a 320 × 568, con las áreas seguras del iPhone (47 px arriba, 34 abajo; LENGUAJE, «Cómo se mide»). **Sin medir: se mide antes de pegar**, también con la tarjeta del nombre arriba (sale con los datos de ejemplo, ver Q3). Lo demás puede pedir bajar.
- **6m.1 d · La tarjeta de U3 (8f 5; C16).** Va debajo de la tarjeta del pago, como en la v7.62. Sigue saliendo una a la vez, con sus reglas de U3.
- **6m.1 e · La fila de plata extra (8f 1; D10; PM2).** Dice «Anotar un pago extra» (`extra_door`), como hoy. Va como fila, sin tarjeta y sin ícono (6m.8). Sale cuando hoy sale.
- **6m.1 f · Las cuatro cajitas (LENGUAJE 2; 6m.2).** En 2 × 2; debajo de 360 px, en columna. Blancas. Cada una es un botón entero, con «›» y sin texto de enlace. No hay números nuevos: cada cajita muestra lo que hoy muestra Hoy o la pestaña de donde viene.
  1. **Horas.** Rótulo `eb_hours` («Tu deuda, en horas de trabajo»). Número: las horas de la tarjeta de hoy, con el carrete. Abre «Lo que debés, deuda por deuda» (la hoja de `hours_open`). Sin deudas con saldo, no abre nada, como hoy.
  2. **Hasta tu día de pago (8f 2; D3; PM3).** El rótulo es siempre `eb_until` («Hasta tu día de pago»), no «Hasta que te paguen». Número: lo que te queda (`freeCash()`). Debajo, «hasta el {payday}» [Q2]. Cuando no alcanza, como hoy: el rótulo sigue y el texto es `r_h_short` («No alcanza por {amount}»). Sin lo básico: `until_need_ess`, y abre la hoja de lo básico. Si no, lleva a «Tu mes» en Tu plata, como hoy «Ver de dónde sale».
  3. **Ahorro de emergencia (8f 4; W11 «b»; PM5).** Rótulo `eb_fund`. Número: el ahorro. Con lo básico y ahorro, la línea `sav_months`. Con ₡0, la cajita dice solo ₡0. Abre «Entradas y salidas» (la hoja de `fl_h`) siempre, también con ₡0.
  4. **Cuánto del camino llevás.** Rótulo `eb_way`; número `way_pct`, el mismo de Progreso. Abre su hoja de hoy (la de «Cuánto del camino llevás»), sin cambios.
- **6m.1 g · Lo que sale de Hoy (LENGUAJE 1 y 2; 8f 3).** Se van la tarjeta de horas y la de «Hasta tu día de pago». Con ellas se van «{monto} · a {hourly} la hora de trabajo» (`hours_sub`), la línea de las compras a cuotas (`hours_cuo`), «Horas a casa» (sigue en Progreso) y «Ver de dónde sale» (`until_open`). Las cuentas no cambian (8f 3). Lo que se pierde es la explicación: con una deuda con intereses, las horas de Hoy no cuentan las compras a cuotas y las de Deudas sí (6l D2), y ya no hay línea que lo diga (8f 3).
- **6m.1 h · La tasa supuesta (8f 3; W10; PM4).** De las tres líneas de la tarjeta de horas vuelve solo la tasa supuesta: `apr_note` («Supuse un {rate} % de interés al año. Si sabés tu tasa, cambiala en Deudas.»), en una línea de letra gris debajo de las cajitas, sin tarjeta. Sale solo con el 20 % de la bienvenida, no con «No la sé» [Q5].
- **6m.1 i · Con ₡0 de ahorro (8f 4; W11 «b»).** Al abrir «Entradas y salidas» con ₡0, la hoja dice «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.» (`sav_hero_zero`, ya en la app). En la foto de la tanda (p4-A, maqueta Q) va en lugar de «Todavía no anotaste entradas ni salidas.» (`fl_empty`): es lectura de la foto.
- **6m.1 j · El consejo (PF4 B y Q1 A, 13 oct; 8f 5) [Q4].** El consejo del día sale siempre al final de Hoy, arriba de «¿Cómo funciona esta pantalla?», y sale de Tu plata. Después de «Ya pagué» sale la tarjeta de la taza en su lugar, sin repetir el consejo (maqueta Q, duda 5). «¿Cómo funciona esta pantalla?» queda de último (6m.11).
- **6m.1 k · Recorrido (6e8 C; 6l G).** Siguen las 4 tarjetas de Hoy, una sola vez [Q7]. La 1 ilumina la cajita de horas y la 3 la de «Hasta tu día de pago». El texto de la 3 (`ct_today3_b`) nombra «Ver de dónde sale», que se va: su texto nuevo es [P1].
- **6m.1 l · De noche (LENGUAJE 6; regla 8) [Q17].** La franja usa la ventana de noche que ya existe (con el sol). La ventana con luna entra cuando exista el arte (P40).

### 6m.2 · La cajita: dónde se usa (añadido; LENGUAJE 2, 18 y 29; P22)

- **6m.2 a · Excepción escrita (C15).** La cajita entera es puerta y su rótulo dice qué es. Es una excepción a «Toda puerta… dice qué hay detrás. Se toca la fila, no la tarjeta entera» (6l A F4, l. 764).
- **6m.2 b · En las pestañas, blancas:** las cuatro de Hoy (6m.1 f) y la de los días en Tu plata. **Las dos del ahorro, dentro de su tarjeta, van en color papel con borde `--hair`** (6m.2, l. 2222; 8e 10 A). Resuelto por 6m.2.
- **6m.2 c · En las hojas, celestes (LENGUAJE 18):** el historial de una deuda, «Entradas y salidas» y ¿Y si…?. Solo con rótulos que ya existen; la que necesite un rótulo nuevo espera a la v7.65 [Q18]. La hoja «Cuánto del camino llevás» no entra en la v7.64: LENGUAJE 18 no la aprueba.
- **6m.2 d · Gasto del año (LENGUAJE 18 y 29).** «Sus datos» va en 2 × 2. «Cambiar» mide 44 px de alto y queda a 6 px de las cajitas.

### 6m.4 · Deudas (v7.64; P19; C25; 8f 7)

- **6m.4 a · Orden (LENGUAJE 4 y 25).** De arriba abajo: el aviso de Armá tu plan, cuando sale; «Debés en total»; «Tus deudas» (carrusel o lista, «Agregar una deuda»); «Tu plan»; «Cuánto va a cada deuda este mes»; «¿Cómo funciona esta pantalla?».
- **6m.4 b · «Debés en total» (LENGUAJE 17).** Lleva arriba el reloj de arena en franja, con un velo lleno donde empieza el texto: el contraste del texto sobre el arte da 4,5:1 o más, de día y de noche. Monto, `debts_hero` y «Ver deuda por deuda» (`tot_open`) como hoy.
- **6m.4 c · Carrusel (LENGUAJE 4).** «Tus deudas» arranca en carrusel: una tarjeta por deuda que no es compra a cuotas, que se desliza de lado sin mover la página. Cada tarjeta: el nombre, el saldo, el día («toca pagar el {day}», `due_day`; en ₡0, `dh_zero`), una barra de 4 px (8f 12) y «{pct}% pagado» (`e3_pct`) [Q1] [Revisión 1]. Tocar la tarjeta abre la hoja de la deuda. Las compras a cuotas, como hoy (6l S D7): con dos o más, la fila «Tus cuotas ›» debajo del carrusel, que abre su hoja; con una, su fila [Q9].
- **6m.4 d · Lista (LENGUAJE 4).** Debajo del carrusel va la fila «Ver todas en lista ›» (`f2_list`) [Q1]; en la lista, «Ver de a una ›» (`f2_one`) vuelve. Sale con dos deudas o más **[sin fuente: es lo que hace la maqueta O]**. Al abrir la pestaña otra vez, arranca en carrusel («que arranque en carrusel», LENGUAJE 4). Las filas, sin ícono (6m.8).
- **6m.4 e · Deslizar para «Ya pagué» (8f 7; C30; PM11) [aparte].** En la lista, deslizar a la izquierda la fila de una deuda con pago pendiente este mes muestra «Ya pagué» (`paid_btn`), en albaricoque (6m.10) [Q21]. Deslizar no anota nada: tocar «Ya pagué» abre la hoja de «Ya pagué» con el monto de ese pago, igual que desde Hoy. Es un atajo: «Ya pagué» sigue en Hoy y en «Pagos de este mes». Con «reducir movimiento», la fila se abre sin animación.
- **6m.4 f · Antes de construirlo en la v7.64 (8f 7).** Se prueba en el iPhone de Wilmer, con la app instalada, que deslizar una fila no dispara el gesto de atrás (6e7 A), sobre todo al cerrarla deslizando a la derecha desde el borde. Va primero a un enlace de Netlify aparte, no a claude.ai ni al enlace que Wilmer usa (regla 12). Cómo se enseña el gesto es [P2]; no se construye la enseñanza hasta su sí.
- **6m.4 g · «Tu plan» y «Cuánto va a cada deuda este mes» en dos tarjetas (LENGUAJE 25; C25; PM14 «a»).** «Tu plan» (`#planCard`) lleva lo que ya tiene en la v7.63, con la opción 1 (`plan_more_to`, `plan_end_about`; cierre de v7.60, punto 9). «Cuánto va a cada deuda este mes» (`plan_split_h`) pasa a su propia tarjeta, con sus filas y su frase. La caja de las filas no lleva borde ni relleno (6m.9; W8 «a»). Sale cuando hoy sale.
- **6m.4 h · Recorrido (6l G; 8e 14).** Los dos consejos de Deudas no cambian (iluminan «Tu plan» y «A cuál le toca primero», o ¿Y si…?).

### 6m.5 · La dona (v7.64, después de medir; P19; LENGUAJE 5, 9 y 22; W41)

- **6m.5 a · Primero se mide (W41; «Orden de construcción», v7.64).** Antes de tocar la dona se mide en el iPhone de Wilmer la animación («se detenía, cargaba lento o a medias») y los % de los pedazos chicos.
- **6m.5 b · El tamaño (LENGUAJE 5).** El aro ocupa cerca del 72 % del ancho, con el total en el centro. Los % van afuera, en tinta, con el color al lado del número, nunca debajo de la letra. Nunca adentro del aro (LENGUAJE 22).
- **6m.5 c · Sin rótulo repetido (LENGUAJE 9).** La hoja «Lo que debés, deuda por deuda» (`tot_title`) pierde «DEBÉS EN TOTAL» (`eb_total`) arriba del título.
- **6m.5 d · «Cambia el centro» (14 oct, D026, A; spec l. 1469–1478) [P3].** Un solo total: sin la fila `tot_total` cuando hay dona; el centro dice el monto, `tot_center` y las horas de todo (`tot_center_h`). Tocar un color resalta ese pedazo y el centro muestra esa deuda (`tot_center_pct`, `tot_center_h`); tocar otra vez, el centro o fuera vuelve al total. Detalle en esas líneas del spec. La versión la decide Wilmer: entra en la v7.64 solo si dice que sí.

### 6m.6 · Arte en franja (añadido; LENGUAJE 1, 16 y 17; L32 1b)

- **6m.6 a.** En la v7.64 llevan franja: la tarjeta del pago en Hoy (la ventana), «Debés en total» en Deudas (el reloj de arena) y «Lo que te queda» en Tu plata (la billetera). El tarrito de Progreso no se recorta. En las hojas, el arte sigue chico arriba a la derecha (6m.6). El código no dibuja: usa el arte que hay (regla 8).

### 6m.13 · Ajustes: la moneda (añadido; v7.64; P24; 8f 9) [aparte]

Se aparta de la aj-2 de N (8 oct, LENGUAJE 20, 26 y 29): Ajustes no pasa a una sola página.

- **6m.13 a · Como hoy (8f 9).** Ajustes queda con sus filas y «Más ›». Sin la hoja «Archivos» y sin el texto nuevo de la aj-2 en Datos de ejemplo.
- **6m.13 b · «Moneda» es una fila (8f 9).** «Moneda ₡ ›» (`set_currency`, con el símbolo elegido a la derecha) va justo encima de «Más», como dijo Wilmer («lo pongamos arriba de más»), con el mismo aspecto que Idioma y Tema [Q15]. Abre su hoja con las cinco monedas (44 px de ancho, 6m.13), `currency_hint` y «Atrás». Elegir una moneda se aplica al tocarla, como hoy en «Más».
- **6m.13 c · «Más» sin la moneda (8f 9).** La hoja «Más» pierde el bloque de la moneda. Su subtítulo `set_more_sub` cambia: «Ejemplos, archivos y recorrido» / «Samples, files and tour» **[texto que cambia · lectura de quien construye en 8f 9; Wilmer la puede corregir]**.
- **6m.13 d · «Contanos» (8f 9; 6l U1, l. 1516; U4).** Va debajo de «Más» cuando entre, en la v7.74. No entra en la v7.64.
- **6m.13 e · El respaldo [Q16].** W19 «a» (al terminar de activarlo, quedás en «Tu respaldo») no entra en la v7.64: el respaldo sigue escondido (U1).

### 6m L32 · Tu plata, «Pagos de este mes» y Progreso (v7.64: la forma)

**Tu plata (P21; L32 1b, 4b y 7c; 8f 8)**

- **L32 1b-a · «Lo que te queda» con franja (L32 1b).** La tarjeta lleva la billetera en franja. Debajo, una cajita blanca: rótulo `eb_until`, número «{n} días» o «1 día» y debajo «hasta el {payday}» [Q1] [Revisión 2]. Abre la hoja del día de pago (`f_payday`, la de Ajustes) [Q21].
- **L32 1b-b · «Por día» no entra en la v7.64 (S1b; «Orden de construcción», v7.66).** Hasta entonces queda la línea `mn_week` («Por semana: unos {week}…») y el recorrido sigue diciendo «por semana» (`ct_mn1_b`, `ct_mn1n_b`).
- **L32 4b-a · Ahorro (L32 4b; LENGUAJE 23) [Q12].** El monto grande, `sav_months`, la barra de 18 px con sus marcas, y «Agregué» y «Usé» (`sav_add`, `sav_use`) debajo de la barra. Debajo, dos cajitas en color papel con borde `--hair` (6m.2; 8e 10 A): «Siguiente paso ›» (`sav_next_eb`) [Q1] con el monto del siguiente escalón, que abre su hoja con la frase larga (`sav_goal`); y «Entradas y salidas ›» (`fl_open`) con cuántas hay [Revisión 3]. «faltan {amount} · mes» (O1a) es de la v7.65 (8f 13).
- **L32 7c-a · El aguinaldo sale de Tu plata (8f 8; C31) [aparte].** La tarjeta «Tu aguinaldo» se va de Tu plata en la v7.64. Pasa a la hoja «Lo que te llega al mes» de hoy (la de Ajustes, `f_salary`), con su diseño de hoy: debajo del campo y de `sal_hint`, una raya, «Tu aguinaldo» (`agui_t`), `agui_sub`, el campo (`agui_amount`) y la sugerencia (`agui_plan`) cuando hay monto (foto p8-B de la tanda). Sin el arte de las alas [Q14]. El aguinaldo se guarda solo al salir del campo, como hoy; «Guardar» y «Atrás» son del ingreso [Q13]. La cuenta de la sugerencia no cambia.
- **L32 7c-b · El paso «Tu aguinaldo» de Hoy (L32 7c).** Abre esa hoja, con el foco en el campo del aguinaldo (hoy lleva a Tu plata). Sale en las mismas fechas de hoy (noviembre al 20 de diciembre).
- **L32 7c-c · En la v7.66 (8f 8; H1 «A»).** La hoja se rehace con cajitas y «Cambiar». No es de esta versión.

**«Pagos de este mes» (P23; L32 5c; LENGUAJE 29; 8f 6)**

- **L32 5c-a · Una fila por deuda (L32 5c).** A la izquierda el nombre, con la flechita pegada (6m.9), y debajo «toca pagar el {day}» (`due_on`) o «pagado el {day}» (`paid_on`). A la derecha, el monto (lo que falta, si se pagó a medias) y el estado.
- **L32 5c-b · Elegir y pagar (L32 5c).** Tocar la fila la elige: borde `--accent` y fondo `--accent-soft`. Al abrir viene elegida la primera pendiente [Q21]. La flechita es un botón aparte de 44 × 44 y abre la hoja de la deuda. Un solo «Ya pagué», albaricoque (6m.10), anota la elegida con su monto [Revisión 3]. Las filas pagadas no se eligen.
- **L32 5c-c · Se quedan (L32 5c).** El dibujo del calendario, «Recordármelos en el calendario» (`rem_btn`) y su línea (`rem_hint`, la de hoy hasta la v7.65).
- **L32 5c-d · El estado (8f 6; C20; PM7) [Q1, Q10].** Pendiente: «Por pagar» (`mp_to_pay`). Pagada a medias: «Faltan {amount}» / «{amount} to go» **[nuevo · aprobado: 8f 6; entra en la v7.64]**. Pagada: «✓» (con «pagado el {day}» a la izquierda).
- **L32 5c-e · Lector de pantalla.** El botón que elige la fila y la flechita llevan su nombre para el lector [P1].

**Progreso (P20; L32 12b, 13b, 14b; O3c; O10; 6l S 4)**

- **L32 12b-a · La barra en la fila (L32 12b; LENGUAJE 23).** La barra de 18 px va dentro de la fila «Cuánto del camino llevás › {pct}%» (`eb_way`, `way_pct`), debajo del texto. Abre su hoja como hoy. La frase nueva del tarrito es de la v7.65 (P28).
- **L32 13b-a · La tira de stickers se desliza (O3c; 6l S 4, l. 1026–1028; C21).** Los 26, en el orden aprobado: primero los ganados, después los que siguen y al final las sorpresas sin ganar, que se ven como en el álbum (sin nombre ni avance). Al abrir se ve lo mismo que hoy (el último ganado y los dos que siguen), sin animación. El sticker que cae, cae en la cajita que se ve. La página no se mueve de lado.
- **L32 13b-b · El cuarto asoma 10 px (O10 «A», 13 oct; PM15; 6l S 4).** Los stickers quedan del tamaño de hoy (tres a la vista). El cuarto asoma 10 px: la tira usa el margen de la tarjeta (22 px menos los 12 px entre stickers). Si en el iPhone no se nota, se vuelve a preguntar (la B de esa tarjeta: 8 px entre stickers).
- **L32 13b-c · Debajo de cada sticker (C8).** En la v7.64 sigue lo de hoy («{have} de {need} h», `ach_prog_h`, `ach_prog_m`). Lo que falta, en minúscula, es de la v7.65 (P28).
- **L32 14b-a · Deshacer al final (L32 14b).** «Deshacer el último pago» (`undo_pay`) sale de arriba de la tarjeta de pagos y va al final, como fila, con la misma confirmación. Sin sticker en los pagos (Wilmer lo quitó de la 14b de la página).
- **L32 14b-b · Recorrido (6e8 C; L32 14b).** El paso 2 de Progreso sigue iluminando «Deshacer el último pago», ahora en su lugar nuevo.

### Pruebas de la v7.64

Cada prueba la escribe otro agente desde este texto y se la ve fallar con la v7.63 (regla 12). Se corren a 320, 360, 390 y 440 px, de día y de noche, en español y en inglés, y con la letra angosta (`FONTCONFIG_FILE=$PWD/letra-angosta.conf`). La suite se lee valor por valor. Caché `homecoming-v7.64` (regla 3).

- **Hoy:** el orden de 6m.1 a; las cuatro cajitas con los mismos números que la v7.63 (horas, lo que te queda, ahorro, % del camino) con los ejemplos de Ajustes; cada cajita abre lo que dice 6m.1 f; «Hasta tu día de pago» no cambia de rótulo cuando no alcanza; con ₡0 la cajita dice ₡0 y la hoja la frase; «Anotar un pago extra»; la tasa supuesta solo con el 20 %; el consejo arriba de «¿Cómo funciona…?» y no en Tu plata; «sin bajar» a 320 × 568 con áreas seguras, también con la tarjeta del nombre; la tarjeta de U3 debajo del pago. `pruebas/v763/p16.py` tiene que pasar. Al día: `hoytest`, `journey`, `tourtest`, `botonestest`, `margenestest`, `v727test`, `v729test`, `listatest` (l01, l32), `v758test`, `v759test`, `v760test`, `v762test`.
- **Deudas:** el orden de 6m.4 a; carrusel por defecto, «Ver todas en lista» y vuelta; deslizar muestra «Ya pagué» solo con pago pendiente y anota lo mismo que desde Hoy; con «reducir movimiento», sin animación; contraste del texto sobre la franja ≥ 4,5:1; dos tarjetas. Al día: `anillotest`, `v758test`, `v759test`, `v760b`, `lista6l` (l06, l08, l09, l12, l24, l26), `etiquetadtest`, `flechatest`, `tourtest`, `zoomtest`, `cuotastest`.
- **«Pagos de este mes»:** elegir, la flechita aparte, un solo «Ya pagué» con el monto de la elegida, la pagada a medias con «Faltan {amount}» y lo que falta. Al día: `v759test` (P6), `listatest`, `ntest`, `qtest`, `v751/en-03-t1.py`.
- **Tu plata:** sin la tarjeta del aguinaldo ni el consejo; la hoja «Lo que te llega al mes» con el aguinaldo y la misma sugerencia que la v7.63 con los mismos datos; el paso «Tu aguinaldo» abre esa hoja con el foco en el campo; la cajita de los días abre la hoja del día de pago; las cajitas del ahorro en papel con `--hair`. Al día: `rtest`, `v734test`, `paso3test`, `qtest`, `hoytest`, `tourtest`, `v760test`, `v751` (r2-08: el aguinaldo cada año).
- **Progreso:** 26 stickers en el orden de 6l S 4, al abrir los tres de hoy a la vista, el cuarto asomando 10 px a 390, el sticker que cae a la vista, la página no se mueve de lado; «Deshacer» al final con su confirmación. Al día: `achtest`, `stktest`, `v725test`, `v727test`, `v729test`, `lista6l/l10.py`, `tourtest`, `wiztest`.
- **Ajustes:** la fila «Moneda» justo encima de «Más», su hoja, el cambio de símbolo, `set_more_sub` nuevo en los dos idiomas; «Más» sin la moneda. Al día: `tuitest` (u03, u04), `qtest`, `nametest`, `journey`, `margenestest`, `botonestest`, `v760test`, `seguridadtest`, `synctest`.
- **Siempre:** `esc()` en todo nombre de deuda nuevo en pantalla (carrusel, lista, filas); sin `(?<`; sin colores nuevos en `:root`; letra de 14 px o más y toques de 44 × 44 o más; paridad ES/EN (`invariantes.py`); `mathcheck.py` igual.
- **No comprobado en iPhone:** el deslizar contra el gesto de atrás, la franja con la letra de Apple, el carrusel con el dedo. Lo mira Wilmer en el enlace de Netlify aparte.

### Textos de la v7.64

**Ya existen (sin cambio):** `eb_next`, `paid_btn`, `focus_list`, `focus_list_paid`, `focus_list_paid1`, `focus_done_t`, `focus_done_b`, `extra_door`, `eb_hours`, `eb_until`, `r_h_short`, `until_need_ess`, `eb_fund`, `sav_months`, `sav_hero_zero`, `fl_h`, `fl_open`, `fl_now`, `eb_way`, `way_pct`, `apr_note`, `ct_help`, `tip_eb`, `tip_eb_s`, `tip_eb_v`, `eb_total`, `tot_center`, `debts_hero`, `tot_open`, `tot_title`, `your_debts`, `add_debt`, `due_day`, `cuo_row`, `cuo_done`, `cuo_group`, `cuo_next`, `cuo_eb`, `dh_zero`, `plan_h`, `plan_split_h`, `plan_more_to`, `plan_end_about`, `this_month`, `due_on`, `paid_on`, `rem_btn`, `rem_hint`, `mn_left_eb`, `mn_week`, `sav_add`, `sav_use`, `sav_goal`, `goal_w`, `goal_1`, `goal_2`, `goal_3`, `goal_done`, `f_salary`, `f_payday`, `sal_hint`, `agui_t`, `agui_sub`, `agui_amount`, `agui_plan`, `st_agui_t`, `st_agui_b`, `save`, `ob_back`, `milestones`, `album_door`, `ach_count`, `ach_prog_h`, `ach_prog_m`, `history`, `undo_pay`, `pays_all`, `set_currency`, `currency_hint`, `set_more`, `set_lang`, `set_theme`, `tour_done`, y los de U3.

**Cambia:**

| Clave | Español | Inglés | Fuente |
|---|---|---|---|
| `set_more_sub` | Ejemplos, archivos y recorrido | Samples, files and tour | 8f 9 (lectura de quien construye; Wilmer la puede corregir) |

**Nuevos y aprobados que entran en la v7.64:**

| Clave propuesta | Español | Inglés | Fuente · dónde |
|---|---|---|---|
| `mp_left` | Faltan {amount} | {amount} to go | 8f 6 (inglés de 13b) · «Pagos de este mes» |
| `f2_list` | Ver todas en lista | See all as a list | 8f 14, adelantado [Q1] · Deudas |
| `f2_one` | Ver de a una | See one at a time | 8f 14 [Q1] · Deudas |
| `e3_pct` | {pct}% pagado | {pct}% paid | 8f 14 [Q1] · carrusel |
| `days_n` / `days_one` | {n} días · 1 día | {n} days · 1 day | 8f 14 [Q1] · cajita de Tu plata |
| `until_day` | hasta el {payday} | until the {payday} | 8f 14 [Q1] · cajitas de Hoy y Tu plata |
| `mp_to_pay` | Por pagar | To pay | 8f 14 [Q1] · «Pagos de este mes» |
| `mn_paid_nm` | Pagadas {n} de {m} | Paid {n} of {m} | 8f 14 [Q1] · queda en el diccionario; lo usa la fila de deudas de «Tu mes» cuando entren sus estados (v7.65, P26) |
| `sav_next_eb` | Siguiente paso | Next step | 8f 14 [Q1] · cajita del ahorro |

**Nuevos aprobados que entran solo con [P3] (la dona del 14 oct, D026):**

| Clave | Español | Inglés |
|---|---|---|
| `tot_center_h` | {hours} h de trabajo | {hours} h of work |
| `tot_center_pct` | {pct} de lo que debés | {pct} of what you owe |

**Nuevos sin aprobar (no entran sin su sí, [P1] y [P2]):**

| Clave | Español | Inglés | Por qué hace falta |
|---|---|---|---|
| `ct_today3_b` (cambia) | Es un cálculo: lo que te queda hasta tu día de pago. | It is an estimate: what you have left until your payday. | «Ver de dónde sale» se va |
| `mp_pick_row` | Elegir {name} para anotar el pago | Choose {name} to record the payment | lector de pantalla |
| `mp_open_debt` | Abrir {name} | Open {name} | lector de pantalla |
| (por escribir) | la frase que enseña el deslizar | — | P2 |

`agui_h` («TU AGUINALDO») deja de usarse en la hoja (choque 21). Ningún texto entra con prefijo `px_` (plan §1, punto 4). El inglés lo revisa Marco una vez, al final (libro, ING).

### Para la revisión de la matemática

La v7.64 no cambia `simulate`, `freeCash()`, `paydays()` ni `monthPayments()`. Lo que muestra un número nuevo o en otro lugar:

- **Revisión 1 · «{pct}% pagado» de cada deuda (carrusel).** Número nuevo en pantalla: capital pagado de sus pagos anotados ÷ (eso + saldo). La maqueta lo calcula de dos formas: en el carrusel hacia abajo y con tope de 99 % mientras queda saldo; en la barrita de la lista, sin redondear. Tiene que haber una sola cuenta. Casos que pide revisar: pagos de la bienvenida asignados, deudas quitadas, saldo cambiado a mano en «Cambiar», plata extra, compra a cuotas.
- **Revisión 2 · Los días hasta tu día de pago (Tu plata).** Cuenta nueva de fechas: desde hoy hasta `paydays().next`, con mínimo 1. Revisar el mismo día de pago, fin de mes (31 en un mes de 30) y febrero.
- **Revisión 3 · Mismos números en otro lugar** (prueba de igualdad con la v7.63, no cuenta nueva):
  - las cuatro cajitas de Hoy;
  - la sugerencia del aguinaldo en su hoja nueva;
  - el «Ya pagué» que sale al deslizar;
  - el «Ya pagué» único de «Pagos de este mes»: el monto de la elegida es el de su fila (`monthPayments()`), y en una pagada a medias es lo que falta, igual que el botón de cada fila en la v7.63;
  - el monto de «Siguiente paso»: el escalón que sigue redondeado hacia arriba (`Math.ceil`, como la línea de la v7.63 y la maqueta);
  - el número de «Entradas y salidas ›»: cuántas entradas y salidas anotadas hay (`fundLog().length`); no cuenta «Lo que ya tenías» (`fl_start`). La cajita sale con alguna anotada o con ahorro mayor que 0, como hoy el botón.

---

## Choques (no se pegan; para decidir junto con este texto)

1. **6l F, l. 810, «Orden en Hoy».** El plan (C16) propone reemplazarlo por 6m.1 a. Este borrador lo hace.
2. **6l A D2-A, l. 761:** las horas son «el número grande de Hoy (la cara del producto)». Con H2 lo grande es el pago y las horas van en una cajita. El plan (C17) propone corregir la l. 761.
3. **6l A F4, l. 764, la puerta única.** La cajita no tiene texto de enlace y se toca entera. 6m.2 se pegó sin la frase de excepción del plan (C15). Este borrador la agrega (6m.2 a).
4. **6e9 B, punto 4, l. 510:** el aguinaldo queda en Tu plata. Choca con 8f 8 y L32 7c. El plan (C31) propone corregir el punto 4.
5. **§6b, l. 81:** el consejo sale en Hoy «solo después de un pago. Nunca en otro momento». PF4 B y Q1 A (13 oct) lo ponen siempre al final de Hoy y lo sacan de Tu plata (6l R R9, l. 978). Con Q4 se corrigen §6b y R9.
6. **6l S D7 (v7.59):** con 2 compras a cuotas o más, «Tus cuotas · {amount} al mes». La maqueta (sobre la v7.57) pone una tarjeta por compra. Manda D7 (Q9).
7. **6m.8 (sin íconos en las filas)** contra la lista de la maqueta (E2, O), con un ícono en círculo por tipo de deuda. Manda 6m.8.
8. **6m.10 (albaricoque)** contra la maqueta O, donde el «Ya pagué» único de «Pagos de este mes» es azul. Manda 6m.10 (la foto p6-A de la Q ya lo trae albaricoque).
9. **El recorrido de Hoy en el código** (`TIPS.today`, l. 1962): la tarjeta 3 nombra «Ver de dónde sale», que se va. Texto nuevo en P1.
10. **8f 7, el orden:** pide probar en el iPhone antes de la v7.64 un gesto que solo existe en la maqueta. La prueba tiene que ser con la app instalada, así que necesita un enlace de Netlify aparte (no claude.ai): se construye primero ahí (regla 12) y Wilmer la prueba.
11. **8f 6 contra el plan:** el plan pone los textos de estado en la v7.65 (P23: «los estados van en P26»). Wilmer contestó «Faltan {amount}» como pregunta de la v7.64: entra en la v7.64.
12. **Textos aprobados en 8f 14 (grupo de la v7.65) que piezas de la v7.64 necesitan.** Resuelto con Q1: se adelantan.
13. **Las fuentes chocan sobre los dos textos del lector de pantalla:** la página de la tanda los da por aprobados con W13 «a» (10 oct); el plan (P23 y §6, PM12) los da sin aprobar; la fila W13 del libro solo nombra los meses de 13b. Van a P1.
14. **H1 «A» (12 oct) saca `agui_sub` de la hoja del ingreso,** pero 8f 8 pide la tarjeta «con su diseño de hoy». Se queda en la v7.64 y sale en la v7.66.
15. **6l T4b («¿Salir sin guardar?»)** contra el aguinaldo, que se guarda solo al salir del campo. Con Q13 el aguinaldo sigue como hoy y la pregunta de «Atrás» mira solo el ingreso.
16. **6m.6 (en las hojas, arte chico arriba a la derecha)** contra la tarjeta del aguinaldo, que trae las alas. Q14: sin arte, como la foto p8-B.
17. **`apr_note` en español dice «{rate} %» con espacio;** N58-5 «b» pide «36%». Es de la v7.65 (P31); en la v7.64 la línea vuelve tal cual.
18. **La aj-2 de N** (LENGUAJE 20, 26 y 29) contra 8f 9 (como hoy, con «Más»). Manda 8f 9 [aparte]. El 6m.13 propuesto en el plan §5b no se pega.
19. **La cajita de Hoy en la maqueta lleva «Te quedan hasta el {payday}»** (`r_left`, texto nuevo, sin aprobar). Q2 usa «hasta el {payday}», aprobado en 8f 14.
20. **Las pruebas que nombra el plan no están en `pruebas/` de la rama App** (`tourtest`, `listatest`, `v758test`–`v760test`, `rtest`, `qtest`, `tuitest`, `lista6l`, `v763/` y otras). Están en `w763/pruebas/`. Hay que traerlas con la v7.64.
21. **LENGUAJE 9 («Sin rótulos que repiten el título»)** contra la parte del aguinaldo en la foto p8-B: «TU AGUINALDO» (`agui_h`) encima de «Tu aguinaldo» (`agui_t`). Propuesta: queda solo el título; manda LENGUAJE 9.
22. **El rótulo de la cajita cuando no alcanza:** la maqueta O lo cambia a «No alcanza por» (`mn_short`). 8f 2 dice que la cajita dice «Hasta tu día de pago». Queda como hoy: el rótulo sigue y el texto es `r_h_short` (6m.1 f 2).
23. **«Con dos deudas o más» para la fila «Ver todas en lista»** (6m.4 d) no tiene fuente de Wilmer: sale de la maqueta O. Marcado en la regla.
24. **El orden de la tira de stickers:** la maqueta O pone primero los tres de hoy (el último ganado y los dos que siguen) y después el resto. 6l S 4 (l. 1026) dice ganados, los que siguen y sorpresas. Manda 6l S 4; la tira abre mostrando los tres de hoy (l. 1027).
25. **NOMBRE (14 oct; spec l. 1462; libro, l. 183):** el nombre se pregunta en la bienvenida y no pasa a una tarjeta en Hoy («me estorba ver el como te gustaría que te llame en hoy»). Pero la v7.63 todavía muestra la tarjeta del nombre en Hoy cuando no hay nombre, y con los datos de ejemplo sale (`loadDemo`, l. 1442; `vToday`, l. 1703). Ver Q3.

---

## Decidido por quien construye, corregible

Wilmer puede cambiar cualquiera; si no dice nada, se construye así.

- **Q1 · Se adelantan a la v7.64 los textos aprobados en 8f 14** que estas pantallas necesitan: «Ver todas en lista», «Ver de a una», «{pct}% pagado», «{n} días» / «1 día», «hasta el {payday}», «Por pagar», «Pagadas {n} de {m}» y «Siguiente paso». Ya están aprobados tal cual; sin ellos, el carrusel, la lista y las cajitas de Tu plata no se pueden construir.
- **Q2 · La línea bajo el número de «Hasta tu día de pago» en Hoy** dice «hasta el {payday}», el mismo texto de Tu plata.
- **Q3 · La tarjeta del nombre y el aviso de compras a cuotas quedan donde están hoy:** el nombre arriba del pago; las cuotas debajo de la fila de plata extra, antes de las cajitas. Quitar la tarjeta del nombre de Hoy (NOMBRE, choque 25) no es de esta versión. Con los datos de ejemplo sale, y por eso cuenta para «sin bajar» (6m.1 c).
- **Q4 · El consejo pasa ya en la v7.64 a «siempre, al final de Hoy»** (PF4 B, Q1 A) y sale de Tu plata. Hoy se rehace igual, y el orden de 8f 5 ya lo pone ahí.
- **Q5 · La tasa supuesta sale solo con el 20 % de la bienvenida,** como dice 8f 3. Con «No la sé» ya está el paso «Revisá una tasa».
- **Q7 · El recorrido de Hoy sigue con 4 tarjetas** (v7.29). Que baje a 3, como proponen las investigaciones del tour, se anota para probarlo con las 5 personas de la beta.
- **Q9 · Las compras a cuotas, como hoy (6l S D7):** fuera del carrusel; con dos o más, la fila «Tus cuotas ›»; con una, su fila.
- **Q10 · Una fila pagada en «Pagos de este mes»** dice «pagado el {day}» y «✓», que ya existen. «Pagado ✓» de la maqueta no entra.
- **Q12 · El ahorro con dos cajitas (4b) entra en la v7.64,** con «Siguiente paso» y la frase larga en su hoja; O1a entra en la v7.65.
- **Q13 · El aguinaldo se guarda como hoy:** solo, al salir del campo. «Guardar» y «Atrás» son del ingreso.
- **Q14 · La parte del aguinaldo va sin el arte de las alas,** como la foto p8-B y 6m.6.
- **Q15 · «Moneda» va justo encima de «Más»,** literal, como lo dijo Wilmer, aunque vuelva «Tu respaldo».
- **Q16 · W19 «a» no entra en la v7.64;** va con el respaldo, después de la beta.
- **Q17 · De noche, la franja de Hoy usa la ventana de noche que ya existe** (con el sol) hasta que llegue la de la luna.
- **Q18 · Las hojas con cajitas (historial, «Entradas y salidas», ¿Y si…?) cambian de forma solo con rótulos que ya existen;** la hoja del camino no entra (LENGUAJE 18 no la aprueba).
- **Q19 · El paso 1 del recorrido de Tu plata ilumina «Lo que te queda» y su cajita juntas.**
- **Q20 · La franja grande al pagar (Q-PAGUE «B», 14 oct) no entra en la v7.64;** lleva su propio spec.
- **Q21 · Tres detalles de la maqueta:** al abrir «Pagos de este mes» viene elegida la primera pendiente; deslizar en la lista solo muestra «Ya pagué» en una deuda con pago pendiente este mes; la cajita de los días de Tu plata abre la hoja del día de pago (`f_payday`).

(Q6, Q8 y Q11 pasaron a preguntas: P1 y P2. Los números no se renumeran.)

---

## Por decidir con Wilmer (no entra sin su sí)

- **P1 · APROBADO (Wilmer, 17 oct, 23:33:34Z = 5:33 p. m. CR, tarjeta del hilo de App: «Sí a los tres»). ¿Aprobás estos textos nuevos?** (1) La tarjeta 3 del recorrido de Hoy: «Es un cálculo: lo que te queda hasta tu día de pago.» / «It is an estimate: what you have left until your payday.» (la de hoy nombra «Ver de dónde sale», que se va). (2) Los dos del lector de pantalla: «Elegir {name} para anotar el pago» / «Choose {name} to record the payment» y «Abrir {name}» / «Open {name}». Recomiendo: **sí a los tres**.
- **P2 · DECIDIDO (Wilmer, 17 oct, 23:34:26Z = 5:34 p. m. CR, hilo de App: «deslizar, no lo metamos en el tour y sí dejémoslo en la aplicación, pero no lo metamos»; leído como la opción «En la lista», que él puede corregir). ¿Cómo se enseña el deslizar?** Recomiendo lo de `/mnt/project-files/app/tour-investigacion/recomendacion.md`: **una pista en el lugar**, no en el tour de Hoy ni con video. **Ojo: se aparta de lo que pediste** («que incluyamos en el tutorial o en el tour»). La primera vez que abrís la lista con una deuda pendiente, y no el mismo día de los consejos de Deudas: la fila de verdad se corre sola unos 44 px, muestra «Ya pagué» y vuelve (menos de 2 s), con una frase corta (texto nuevo, te la muestro con foto) y «Listo» (`tour_done`). Sale una vez; nunca más si ya deslizaste. «Ver el recorrido otra vez» la vuelve a mostrar. Con «reducir movimiento», la fila quieta y abierta; con lector de pantalla, sin demo. El botón no va rojo.
- **P3 · APROBADO (Wilmer, 17 oct, 23:33:49Z = 5:33 p. m. CR, tarjeta del hilo de App: «En la v7.64»). ¿La dona del 14 oct («Cambia el centro», D026) entra en la v7.64?** Un solo total, pedazos que se tocan, `tot_center_h` y `tot_center_pct`. Recomiendo: **sí**, junto con 6m.5, para no tocar la dona dos veces. Antes se mide en tu iPhone (6m.5 a) y la letra del centro a 320 px.

---

## Lo que no entra en la v7.64

- **v7.65 (8f 10 a 14; P25 a P33):** la frase de «Ya pagué» y la hoja yp-3; «Extra, toward your debts»; la barra del carrusel (sigue en 4 px, 8f 12); «faltan {amount} · mes» (8f 13); los textos de 8f 14 que no adelanta Q1; menos texto; «Tu mes» con estados y «Ahorro de emergencia»; «Qué podés mover»; «Por apartar»; lo que falta bajo los stickers y en el tarrito; «36%» sin espacio; «Esta deuda ya está en cero.» en un renglón.
- **La hoja «Cuánto del camino llevás» con cajitas:** LENGUAJE 18 no la aprueba.
- **v7.66:** «Por día» y la hoja nueva «Lo que te llega al mes» (H1 «A»).
- **v7.70:** el PRO (fila al final de Tu plata, PF1 C).
- **v7.74:** «Contanos».
- **Arte:** la ventana con luna, la casa de noche (P40).

---

## Cómo llegué aquí (no se pega)

- **Supuse** que «la hoja «Lo que te llega al mes» de hoy» (8f 8) es la hoja del dato de Ajustes (`shSetField('sal')`, título `f_salary`). La foto p8-B lo confirma.
- **Pesé más** las palabras de 8f y del spec vigente; el plan, donde no choca. La revisión independiente corrigió cuatro cosas mías: el orden de la tira (yo seguí la maqueta, no 6l S 4), el color de las cajitas del ahorro (papel, no blancas), la hoja del camino (LENGUAJE 18 no la aprueba) y «Faltan {amount}» (entra en la v7.64).
- **Leí el código de la maqueta O** (el parche en la rama Diseño) para saber qué muestra y qué abre cada cajita, y miré 5 fotos de la tanda (p3-B, p4-A, p5-A, p6-A, p8-B). No miré la maqueta Q funcionando ni las demás fotos.
- **Dudas:** si «Pagado ✓» y los dos del lector ya los aprobó Wilmer en algún chat que no leí; si para él la tasa supuesta incluye «No la sé».
- **Sesgo posible:** las notas de las maquetas las escribieron los mismos que las hicieron; el plan es de otro agente.
- **Skills:** no usé ninguno. Es un texto de spec en Markdown, no una página ni un gráfico.
- **No comprobado:** nada en iPhone ni en Safari; no corrí ninguna prueba; «sin bajar» a 320 × 568 está sin medir; las líneas del código son de la v7.63 sin la línea del arte.
