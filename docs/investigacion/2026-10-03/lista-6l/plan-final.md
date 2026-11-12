# Plan final · lista aprobada (arreglos 1–11, D1–D11, M) sobre `proto/l-cambiar` @ 475c08b (v7.55)

2026-10-03. Une `plan-A.md` y `plan-B.md` con cada hallazgo de `critica-A.md` y `critica-B.md` resuelto o rechazado con motivo (tabla al final). Lo que este archivo no corrige sigue como está en plan-A o plan-B (líneas, reproducciones, bordes).
Fuentes leídas: spec 6l completo en `claude/dreamy-faraday-wt46rh` (A, F, G, K–R; mandan O, P y Q), ESTADO §6, SINTESIS (c) y (e), LEEME, `maquetas/camino.md`, las 21 imágenes A1–A11 y D1–D11, la imagen «Opción a» de Ajustes (`scratchpad/ajustes/opcion-a.png`) y el §4 de `mensaje-wilmer-k-d1.md`. Código leído en 475c08b (`monthPayments`, `monthSplit`, `planEndLabel`, `dropOnb`, `needsPlan`, `wizFinish`, `payConfirm`, `shPay`, `rank`, `vToday`, diccionario). No corrí la app: las reproducciones son las de los dos planes y las dos críticas.

---

## 1. Reglas para todas las tandas

- **Spec antes que código (regla 1).** Primero se sube `6l S` (borrador en `spec-6lS-borrador.md`) con lo que Wilmer conteste de `para-wilmer.md`. Nada que dependa de una respuesta suya entra antes.
- **Un commit por cambio, en español**, con su prueba en el mismo commit o en el anterior.
- **La prueba la escribe otro agente (regla 12).** Por tanda: el agente P escribe las pruebas leyendo solo el spec 6l S y los scripts de las críticas (`trabajo-critA/`, `trabajo-critB/repro/`). Las corre contra 475c08b y guarda la salida roja con el error que busca. Después el agente C construye hasta que pasen; C no puede aflojar una prueba sin que P lo apruebe. La versión en Python de toda regla de matemática para `mathcheck.py` la escribe P desde el texto del spec, no C.
- **Pruebas nuevas en una carpeta**, como v751: `pruebas/lista6l/<id>.py` (una por cambio, cada una falla con v7.55), corredor `pruebas/listatest.py` (`SOLO=a02` corre una). Se agrega a CLAUDE.md.
- **Interruptores** (bloque de la l. 482, junto a `SW_DEDO` que es del 23): `SW_APOYADO` (6), `SW_BRINCO` (7), `SW_NEUTRO` (14). Cada prueba de un interruptor corre también con una copia de la app con la constante en `false` (como `app_sin_dedo()` de `qtest.py`) y ahí tiene que fallar: así se prueba que el interruptor quita el cambio entero.
- **Cada tanda cierra igual:** caché `homecoming-v7.N` (regla 3), suite completa de CLAUDE.md + `listatest.py` leída valor por valor y sin errores de consola, `revisor-iphone` en las tandas que cambian algo que se ve, `revisor-entrega` (otro modelo) y arreglar lo que encuentre, y publicar **solo en el enlace de prueba** (`Pq23PKGVgP7S62pxtwghxU`). El enlace de Wilmer (`CK7ei7Vd3XkQqp75rb82nx`) no se toca hasta que él confirme. Cada error que se escape va al registro de ESTADO §7b.
- **Un solo autor de código por versión** (spec §7): las tandas van una detrás de otra, no en paralelo.
- **Choque con 6l R (presupuesto A + D):** R reescribe Tu plata, y D3 cambia claves de Tu plata (`mn_order_eb`, `ct_mn2_t`, `sav_lead`, `sav_goal_nomo`). Si R se construye antes que la tanda 3, D3 se rehace sobre las claves de R. Si va después, R hereda `SW_NEUTRO`.

---

## 2. Tandas, orden y horas

Las horas son de agentes (pruebas, construcción, suite de ~45 min por corrida, revisor y publicación). No cuentan el tiempo de Wilmer. Son estimaciones, ±25 %.

| Tanda | Versión | Cambios, en orden (un commit cada uno) | Necesita de Wilmer antes | iPhone | Horas |
|---|---|---|---|---|---|
| 0 | — | Spec 6l S + enviar `para-wilmer.md` | — | — | 1–2 |
| 1 · Lo que miente, sin texto nuevo | v7.56 | 2 → 5 → 11a → 4a → 1a → D9 → D7b → D2 → (D11 solo spec) | nada (5 y D2 van con la recomendada; si dice otra cosa, se ajusta en la tanda 3) | no | 9–12 |
| 2 · Lo que se prueba en el iPhone | v7.57 | 6 (`SW_APOYADO`) → 7 (`SW_BRINCO`) → 10 → 4b | nada (10 quita «(1–31)» solo si ya lo aprobó) | **sí**: dedo, brinco, rueda, deslizar | 10–14 |
| 3 · Textos que apruebe | v7.58 | 1b → 9 → D10 → D3 (`SW_NEUTRO`) → D8 → D7ii → D6 (solo si quiere aviso) → 11b → D5 (con 3 adentro) | textos 1–9 y preguntas 3, 4, 5, 7 y 9 de `para-wilmer.md` | no | 12–16 |
| 4 · La matemática | v7.59 | 8 → pago a medias (si sí) → D1 → D7c | preguntas 1, 2 y 6 | no | 18–24 |
| 5 · Coma de miles | v7.60 | M | pregunta 8 | **sí**: cursor, tecla decimal, dictado | 10–14 |
| | | | | **Total** | **≈ 60–82 h** |

Por qué este orden:
- La tanda 1 arregla lo que miente sin esperar a nadie. 1a va ahí porque «Tu cuota» sale en el camino de toda persona nueva.
- La 2 junta lo que solo se juzga en el iPhone, para que Wilmer lo pruebe una sola vez. 10 va antes que M porque los dos tocan las filas de dos campos y las mismas 16 pruebas. 4b va después de 4a.
- La 3 junta todo lo que espera un texto. 5 (tanda 1) va antes que D3 porque los dos tocan `focus_done_b`. 11 va antes que D5 porque los dos tocan el paso 4. D5 va antes que D1 porque D1 mete una pregunta entre el paso 4 y el 5.
- La 4 junta la matemática con `mathcheck.py`. 8 va primero porque D1 corre fechas de compras a cuotas y D7c usa el mes de 8. 1 (tandas 1 y 3) va antes que D1 porque el paso 5 de D1 muestra la fila de «Faltan de anotar» con las palabras de 1.
- M va sola y al final (6l M: «por separado y primero en el enlace de prueba»), después de 10, D6 y D8, que tocan los mismos campos.

---

## 3. Cada cambio, ya corregido

Formato: **qué se hace** · prueba (P la escribe; falla hoy) · se rompen · textos · hallazgos que resuelve.

### Tanda 1 (v7.56)

**2 · Día 31 en un mes de 30.** Las cuatro llamadas de plan-A §2 pasan a `ordDay(dueThisMonth(d))`. El dato guardado sigue en 31. **Donde se escribe el día** (el formulario «Cambiar», la hoja chica de 16a y la fila «Día de pago» de Ajustes, que sale de `setVal`) se ve el dato, 31: si se viera 30 y la persona guardara, en diciembre diría 30. Va a Wilmer como confirmación (pregunta 9). El .ics ya está bien (BYSETPOS=-1).
- Prueba: reloj 2026-11-02 y 2027-02-02, tarjeta y préstamo el 31. Ningún texto de Deudas, Hoy, la lista del mes ni la hoja dice 31 (dice 30 o 28). EN «30th». El campo y la fila de Ajustes sí dicen 31.
- Resuelve A-10.

**5 · «Nada más que hacer» con pagos antes.** Como plan-A §5: con todo pagado, si alguna deuda viva (no en ₡0) tiene su día del mes que viene, `min(due, días del mes)`, antes de `paydays().next`, la tarjeta queda solo con `focus_done_t` y la puerta de la lista. **Se va también «{total} en total»** en ese caso: se dice en el spec y en la pregunta 9. Si Wilmer lo quiere de vuelta, el texto nuevo va en la tanda 3.
- Prueba: reloj 2026-10-26, `sample()` (te pagan el 24), las tres deudas pagadas → sin «Nada más que hacer». Control: reloj 21 oct con día de pago 30 → la frase sale.
- Se rompe: buscar «Nada más que hacer» en hoytest.
- Resuelve A-8. La clave muerta `hero_all_done` dice lo mismo: se anota, no se toca.

**11a · «La que cobra más intereses» con empate o tasa supuesta (sin texto nuevo).**
- Condición «arriba no es claro»: otra deuda viva que no es compra a cuotas tiene la misma tasa máxima (±0,005), **o** la de arriba tiene la tasa supuesta (`aprAssumed`: «No la sé» o el 20 % de la bienvenida). Es lo de Wilmer: «con tasas iguales o «No la sé»».
- Paso 4, rama `same` (los dos órdenes coinciden): `wz4_why_equal` / `_cuo` en vez de `wz4_why_first` + `wz4_why_either`. Siempre es cierto, porque los dos órdenes son el mismo.
- Deudas, órdenes iguales: `cmp_same` en vez de `cmp_equal` / `cmp_equal_cuo`.
- Tu plan, `plan_aval` con órdenes iguales: la línea de la más pequeña (`plan_snow` / `plan_snow_last`). Con órdenes iguales, la de arriba es también la más pequeña de todas.
- **Rechazo parcial de A-2:** con 3+ deudas, empate arriba y órdenes distintos, `plan_snow` diría «la más pequeña» de una que no lo es. Ahí `plan_aval` queda como hoy (se anota en el spec). Las ramas `nx` / `gen` del paso 4 esperan el texto 11b (tanda 3).
- Prueba: dos «No la sé» → paso 4 sin «cobra más intereses» / «charges the most» y con «Da casi igual»; Deudas sin «la más cara»; Tu plan con el plan guardado por la más cara sin «la que cobra más». Una «No la sé» y otra al 14 %, la más pequeña arriba → paso 4 con «Da casi igual» (caso b de A-2). Guardia: la más pequeña con tasa dada y mayor sigue con `wz4_why_first`.
- Se rompen las que esperan `cmp_equal` con tasas iguales.

**4a · Frase del primer sticker.** Se quita `stk_empty` (ES/EN). La tarjeta con 0 ganados queda con los dos que siguen y «Tu álbum ›». **Razón corregida (A-9):** la frase choca con las dos cajitas que muestra («Tu plan armado» y «Tus gastos en orden» se ganan sin pagar). No es falsa siempre: si pagás antes de armar el plan, el primer sticker sí llega con el pago. El spec 6l A F4 se corrige.
- Prueba: recién salida de la bienvenida → Progreso sin `.stk-empty` ni la frase.
- Se rompe achtest l. 91: se ajusta en el mismo commit.

**1a · «Tu cuota» en la deuda de la bienvenida (sin texto nuevo).** Para `isOnbDebt(d)` no hay «cuota» ni «mínimo»:
- Donde el código usa `one` y la única deuda es la de la bienvenida, va el plural que ya existe (`wz5_row_mins`, `plan_budget*`, `sh_budget_sub`).
- Fila de Tus deudas: `per_mo_amt` · `dv_apr_v` · `due_day` («₡150,000 al mes · 20% · toca pagar el 15»). **El 20 % se queda** (A-6a: la tasa supuesta se dice, 6l A F1).
- Cuánto va a cada deuda: solo `due_on`. Con lo de más, clave nueva sin palabras `pay_more_all` «{min} + {more}».
- **Fuera de 1a (A-6b):** el tipo «Préstamo» marcado y «Póliza al mes ₡0» en su hoja y su formulario quedan como hoy. Es la misma causa (`type:'loan'`), pero esconderlos va más allá de lo aprobado. Se anota.
- **Borde K-5 (A-6c), nombrado:** si le cambiás el saldo o el nombre, pasa a ser tuya (aviso «Listo: ahora … cuenta como una deuda tuya»), es un préstamo y vuelve a decir «Tu cuota». Es correcto: ya es una deuda tuya.
- Prueba: bienvenida 2,500,000 / 150,000 / 600,000 y el camino con «Faltan de anotar» + una tarjeta (`p1b.py`). En ES y EN, **los rótulos y las filas** de la deuda de la bienvenida (no los botones del tipo, A-6d) no dicen cuota / installment / mínimo / minimum. Tu plan dice «Tus pagos». Guardia: un préstamo real sigue con «Tu cuota».
- La hoja y el formulario («Cuota del mes» / «Cuota al mes») van en 1b, con texto.

**D9 · Solo compras a cuotas: «0 h · ₡0».** Como plan-B: `hot=S.debts.some(d=>d.balance>.005&&d.apr>0)`. Sin `hot`, `td=totalDebt()` y no sale `hours_cuo`.
- Prueba: el guion de `d9.py` → «43 h» y «₡150,000», sin «Más ₡150,000 en compras a cuotas». Control: con una tarjeta con interés, como hoy.

**D7b · La siguiente compra ya viene como cuotas.** **Solo para compras a cuotas (D7-1):** después de guardar una compra a cuotas en Armá tu plan («Guardar y agregar otra») o en Deudas, el formulario siguiente arranca en «Compra a cuotas». Después de una tarjeta o un préstamo, todo sigue como hoy.
- Prueba: `c1.py CASO=d7b` → `#wType .on` = `cuotas`. Lo mismo en Deudas. Guardia: después de un préstamo vuelve a «Tarjeta».

**D2 · «Más abajo» se va sola.**
- Al mostrarse, un temporizador de **6,5 s** la esconde, y no vuelve en esa pantalla (`cueKey`: pestaña / paso de la bienvenida / paso de Armá tu plan). Antes de los 6,5 s, bajar la esconde y subir la trae, como hoy (F2 no cambia; D2-1).
- Además esquiva los avisos de error (`[role=alert]:not(:empty)`, `.onb-err:not(:empty)`): la tercera pregunta de la bienvenida a 320 (adversario de primer uso). Estaba en la recomendación que vio Wilmer.
- **No** esquiva el texto de la tarjeta del pago. 6l G dice que se queda aunque tape una línea, y en O Wilmer solo cambió el tiempo. Si quiere más, pregunta 4.
- Prueba: (a) Deudas a 320, donde sale y no tapa: sale, y con `clock.run_for(7000)` queda escondida, también después de `render(true)` y de cambiar el tamaño; en Tu plata vuelve. (b) Tercera pregunta de la bienvenida a 320 con el aviso: no lo tapa. (c) Antes de 6,5 s, bajar la esconde y subir la trae. La prueba no puede pasar si la píldora no sale (D2-1).
- Se rompe primerusotest «abajo» solo en lo del tiempo.

**D11 · Píldora del idioma.** Solo spec: 6l A F2 pasa a decir «visible en toda la bienvenida; adentro, en Ajustes».

### Tanda 2 (v7.57) · todo esto, no comprobado en iPhone

**6 · Dedo apoyado (`SW_APOYADO`).** Como plan-A §6, con las correcciones de A-4:
- Los dedos se leen de `e.touches.length` en cada `touchstart/touchmove/touchend/touchcancel` (pasivos), no se suman ni se restan.
- Se ponen en 0 con `visibilitychange`, `pagehide` y `blur`.
- Tope duro de 6 s desde que el consejo quiso abrir: abre aunque no haya llegado el `touchend`.
- Red de seguridad: al soltar, si lo iluminado quedó fuera, `tourGo('step')` lo trae.
- Prueba: la parte `apoyado` de tourtest (plan-A §6). Más un caso nuevo: `touchStart` sin `touchEnd` y después `visibilitychange` → el consejo abre. Con `false`, vuelve a fallar.

**7 · Brinco al cerrar la hoja (`SW_BRINCO`).** Como plan-A §7: `startTour(tb,from,seguir)` con un tercer argumento que solo pasa `tourBack`. Misma pestaña: sin `render()` ni `scrollTo(0)`.
- Prueba: la parte `brinco` (ningún cuadro con un salto de más de 60 px, a 320×568, 390×664 y 430×751). Con `false`, falla.

**10 · Día del mes como lista 1–31.** Como plan-A §10: `dayField()` con un `<select>` en `dDue`, `wDue` y `sPay` (Ajustes incluido: Wilmer, 10.1, «para donde se usan fechas, usamos el scroller nativo»). Deuda nueva sin día marcado.
- **Comportamiento nuevo, dicho en el spec (A-11):** guardar una deuda nueva sin día muestra el error que ya existe (`wz_err_due`). Hoy Deudas la guardaba en el 1 sin avisar.
- `change` además de `input`.
- Quitar «(1–31)» de `f_due` solo si Wilmer ya lo aprobó (texto 5). Si no, va en la tanda 3.
- Prueba y las ~17 pruebas que cambian `fill` por `select_option`: lista de plan-A §10, en el mismo commit. qtest `ok_dia45` / `ok_dia0` pasan a «la lista solo tiene 1–31».

**4b · La tira de stickers se desliza.** Como plan-A §4b, con las cuatro reglas de A-3:
- (a) Una sorpresa sin ganar va como en el álbum: `ach_secret`, sin nombre ni avance.
- (b) Solo la cajita del último ganado (la que se ve al abrir) consume la marca de caída (`achDrop`). Las demás caen en el álbum, como hoy.
- (c) La posición inicial se pone de una vez siempre, sin animar.
- (d) `render(true)` en la misma pestaña conserva `scrollLeft`. Al volver a Progreso desde otra pestaña, arranca en la vista de siempre.
- Contenido por defecto: los 26, con las sorpresas sin ganar al final. Si a Wilmer no le gusta en el enlace, se quitan.
- Se rompen: achtest l. 14–16 y 89–91, botonestest l. 10 (regla nueva: dentro de `.stk-tira` cuenta el borde del carril), stktest l. 65 **y l. 90–93** (`drop_tira_one`, `drop_ok`).

### Tanda 3 (v7.58) · cada texto, con el visto bueno de Wilmer

**1b · Hoja y formulario de la de la bienvenida.** Rótulo nuevo `min_all` «Pago al mes» / «Payment a month», una sola clave para la hoja y el formulario (texto 1).

**9 · Pago de más guardado como «Intereses».** **Solo compras a cuotas** (lo que mostró A9 y aprobó Wilmer; A-7). Los préstamos al 0 % quedan como hoy y se anotan.
- Si lo que baja pasa del saldo (+0,5, como `shExtra`), la vista previa muestra el aviso y «Anotar el pago» no guarda.
- Con otra deuda viva: `extra_over`. Sin otra: texto nuevo corto `extra_over_one` «{name} debe {balance}.» (texto 2). Se usa también en «Me cayó plata extra», que hoy dice «en otra deuda» con una sola.
- Prueba: Zapatos debe ₡15,000; ₡30,000 → aviso y nada guardado; ₡15,000 → se guarda con `interest:0`; una sola deuda → sin «otra deuda». Guardia: tarjeta, ₡103,000 sobre ₡100,000 → se guarda con ₡3,000 de intereses.

**D10 · La puerta dice lo que hace.** `extra_door` y las dos claves que la citan (`plan_split_left`, `wi_extra_how`). El título de la hoja, con la misma clave si Wilmer dice sí (pregunta 5). `app/guia.html` en el mismo commit. Se rompe `v725test` `split_left_says_where`.

**D3 / 14 · Palabras para quien no tiene salario (`SW_NEUTRO`).** Como plan-B, con las correcciones de D3-1 y D3-2:
- Mapa `NEUTRO` y una línea en `t()`. Con `false`, todo como hoy.
- La opción (A «tu día de pago» o B «te llega la plata») la elige Wilmer (pregunta 3).
- `wi_raise_pct` EN pasa a «Increase (%)».
- La búsqueda de la prueba deja fuera `sal_hint`, que es condicional («Si te pagan por quincena…»).
- «El día de pago, apartá lo que puedas.» (no «Tu día de pago, apartá…»).

**D8 · Lo de más al agregar una deuda.** Solo con una deuda nueva desde Deudas:
- `S.budget=Math.max(S.budget, mins()+more0)` (D8-1). Nunca baja el pago y cumple 6l K («el pago de la bienvenida se queda»), sin caso aparte para «Faltan de anotar».
- La línea `dPayR` «Tu pago al mes pasa a {amount}.» sale solo si ese monto es distinto de `S.budget`.
- **Corrijo a la crítica:** la línea sí necesita calcular con una copia. Con «Faltan de anotar», `dropOnb` le baja el pago, y sin la copia no se sabe si el máximo sube. Basta una copia por tecla con `structuredClone(S)`, sin tocar `S`.
- Texto EN: texto 4.

**D7ii · La frase de Hoy.** `cuo_end_one` «{name}: última cuota este mes.» (ES aprobado), plural y EN (texto 6). Nombres con `Intl.ListFormat` («Zapatos y Ropa»).

**D6 · Aviso al guardar en Ajustes.** Solo si Wilmer lo pide (pregunta 7). La opción a que eligió no lo mostraba. Si va: «Guardado.» / «Saved.», y solo si el dato de verdad cambió (antes ≠ después; D6-1: un salario en 0 que no se guarda no avisa).

**11b · Empate parcial con 3+ deudas.** Texto 7 «Es la más pequeña.» / «It is the smallest.» en las ramas `nx` / `gen` del paso 4 con la condición de 11a.

**D5 · Elegir camino: una frase y dos botones (3 va adentro).** Como plan-B: lo que Wilmer aprobó es D5.png, «dos botones del mismo tamaño, cada uno diciendo qué es». No es la maqueta «Empezamos por… ¿Dale?» / «Mejor la otra» (A-1).
- Se quedan el título (`wz4_sug_h`, o `wz4_mine_h` al revisar) y el porqué.
- Dos `wiz-choose` del mismo ancho y alto, en columna. Un toque elige y pasa al paso 5.
- Etiquetas: texto 8.
- Se quitan `wiz-pick`, `wiz.pick`, `wz4_go`, `wz4_keep` y las `wz4_door_*` que ya no se usan.
- Al revisar (6e7 A): el botón lleno es el tuyo y el suave lleva «Es la que te sugiero».
- El paso 5 abre con «Tu plan empieza por {name}» cuando hubo elección.
- CSS que iguala los dos botones cuando un nombre de 40 caracteres baja de renglón, con su prueba.
- **3 es criterio de aceptación de D5:** ningún estado del paso 4 dice «Tu plan empieza por» / «Seguir con» salvo con el plan armado y lo elegido igual a `wiz.base.method`. La prueba toca el `wiz-choose` del otro. No se agrega «Empezás por».
- Reemplaza la regla 6e7 A «tocar selecciona, un botón»: va al spec.
- Pruebas que usan `wiz-pick`: v727test (17), cambiartest (3), campostest (2), v725test (1), wiztest (1) y v751 v750-1, v750-7 y v750-9.

### Tanda 4 (v7.59) · matemática; `mathcheck.py` en el mismo commit que cada regla

**8 · «Faltan N», el calendario y «Terminás en».** Lo decide Wilmer (pregunta 2). Recomiendo **(b)**:
- `rank` / `simulate` nunca le ponen lo de más a una compra a cuotas. Si solo quedan compras a cuotas, lo de más queda libre (no va a ninguna).
- Así `cuoLeft`, la fila, la hoja, el .ics y «Termina en» cuentan las cuotas de la tienda, y «Terminás todo» cae en la última cuota.
- Es lo que Wilmer decidió en el abanico: «D1 = no extra» a compras a cuotas. La segunda mitad de 6l A Minicuotas («si solo quedan compras a cuotas, lo de más sí va a la más chica») la agregó el constructor.
- Textos: `cmp_cuo_none` cambia (texto 9) y `cmp_cuo_one_then` deja de usarse (sale `cmp_cuo_one`, que ya existe). `plan_split_left` sigue sirviendo para lo que queda libre.
- Si elige (a): como plan-A §8 (a), con el desajuste dicho (fila «faltan 4» contra hoja «Cuotas que faltan 9» y 4 × 40,000 ≠ 360,000), y el «Termina en» de una compra nueva calculado con ella adentro y el pago de D8 (A-5).
- Prueba: ≥200 planes al azar (tarjeta + 1–6 compras, lo de más 0–200k, y solo compras). Para cada compra: N de la fila = COUNT del .ics (+1 si su día pasó sin anotar) = meses del motor, y su último mes ≤ «Terminás todo». P escribe la regla en `mathcheck.py`.
- Se rompen: cuotastest l. 237–241 y 278–297, uno por uno.

**Pago a medias** (solo si Wilmer dice sí; pregunta 6). Si lo anotado este mes a una deuda (sin `extra`) es menos que su pago del mes (`dueMin`), la fila queda pendiente por lo que falta, en vez de «pagada»:
- Hoy pide el resto con «Ya pagué».
- Tu plata pone ✓ solo cuando se completa.
- Con la última cuota pagada a medias, el resto es de este mes (cambia 6l F).
- Sin texto nuevo: la fila muestra lo que falta como cualquier pago pendiente.
- En `monthPayments`, con su bloque en mathcheck. Va antes que D1 porque la c de D1 la necesita (D1-2).

**D1 · Pago antes del plan (opción e).** Cambia `monthPayments`, `planEndLabel`, `debtEndLabel`, `remindersICS`, `onTimeStreak`, el paso 2 y el paso 5. `simulate` y `rank` no cambian.
- **Qué pago cuenta (D1-1).** En `payConfirm`, si `isOnbDebt(d)&&needsPlan()`, el pago se guarda con `pre:1`. Es lo único que se mira. No se adivina por nombre ni por `onbGone`, y no depende de `SW_DEDO`. Los pagos viejos sin la marca siguen como hoy (solo el prototipo de Wilmer, hasta fin de mes).
- **La regla, con P = lo anotado este mes con `pre` (sin `extra`), B = el pago del mes y A = las deudas sin pago de este mes, sin las compras a cuotas si Wilmer dice sí en la pregunta 1c:**

  | Caso | Qué pasa |
  |---|---|
  | R = B − P ≤ 0 | **b, mes cubierto:** las deudas de A quedan `covered` (monto 0) y Hoy dice «Todo lo de este mes está pagado». |
  | R ≥ Σ `dueMin` de A | **b, pide lo que falta:** el motor reparte R, como hoy (el caso de 77 000). Solo si Wilmer dice sí en la pregunta 1a. Si no, cae en la fila de abajo. |
  | 0 < R < Σ `dueMin` de A | **c:** en Armá tu plan se pregunta a cuál fue. Con una sola deuda posible, se asigna sola. |

- **La pregunta (D1-9):** `f_extra_to` «¿A qué deuda fue?» con la fila del pago debajo y un botón por deuda (más «Faltan de anotar» si se queda). Va antes del paso 5, con su mismo rótulo. **Sin texto nuevo.**
  - La respuesta se guarda en el pago como `to:<id>`, y ese pago cuenta como el de esa deuda este mes. El historial sigue con el nombre de la de la bienvenida.
  - **D1-5:** la regla se recalcula con cada cambio. Si desde el paso 5 algo pasa de b a c y no hay respuesta válida, la pregunta sale antes de volver al 5 (como L punto 3). Una respuesta que apunta a una deuda borrada, o que ahora es compra a cuotas, se descarta.
  - Fuera de Armá tu plan (por Deudas, sin plan) no hay dónde preguntar: c sin respuesta pide los pagos completos, como hoy. Pide de más, nunca de menos.
- **`covered` explícito (D1-4):** `monthPayments` devuelve la marca. «Sin fila» no cuenta como cubierta, porque una deuda viva con mínimo 0 tampoco tiene fila.
- **Que cuadre en todas partes (D1-3):**
  - `planEndLabel(ds,R,mp)` y `debtEndLabel` corren un mes las deudas `covered` o con pago de este mes. El paso 2 (`wz2_ends` / `wz2_zero`) y el paso 5 dicen el mismo mes.
  - Frase del paso 5: con el mes cubierto, `wz5_month` con la suma de lo pagado (no `wz5_month_diff`, que diría «distintos a tu plan»).
  - Deudas: con el mes cubierto y lo pagado mayor que el pago del mes, sin línea de suma (`plan_split_over` y `plan_split_sum` serían falsas las dos).
  - El .ics empieza el mes que viene para las `covered`.
  - `onTimeStreak` cuenta el mes cubierto como al día.
- **Paso 5 con «Faltan de anotar» (6l Q, «Abierto»; D1-7):** si Wilmer dice sí (pregunta 1b), el paso 5 la muestra con su pago (K-2) y su total es el que se guarda: `wizMins` la incluye como queda después de `dropOnb`. Si dice no, D1 solo arregla el caso en que «Todas mis deudas» se va al terminar, y hay que decirle que en el caso común (anotás menos que lo de la bienvenida) sigue pidiendo de más.
- **Dólares (D1-10):** R y los pagos se comparan con el mismo redondeo de `monthPayments`. mathcheck lleva un caso en dólares en el borde.
- **Respaldo:** `okShared` y `okFile` aceptan `pre` (1) y `to` (un id válido). `merge3` los junta campo por campo. Un teléfono con v7.55 los ignora y cuenta doble hasta fin de mes.
- **mathcheck (regla 10):** bloque nuevo de ~300 escenarios (`cases` y `cuotas_cases`, P de 0,2 a 1,5 veces el pago, con y sin «Faltan de anotar», en colones y en dólares), escrito por P desde el spec. `fin_cases` suma el mes cubierto.
- **Pruebas** (`lista6l/d1*.py`; P las escribe):
  - d1a: el guion de `d1.py` → paso 5 «Este mes pagás ₡30,000» con una fila; «Préstamo queda en cero» y «Terminás todo» un mes más tarde; Hoy «Todo lo de este mes está pagado»; el .ics sin octubre; la racha cuenta octubre.
  - d1b: pago de 10 000 → la pregunta; Tarjeta → el resultado según la pregunta 6.
  - d1c: lo de más 50 000 → ₡77,000, con o sin pregunta según la pregunta 1a.
  - d1d: «Faltan de anotar» se queda → paso 5 = Hoy = lo guardado.
  - d1e: una sola deuda.
  - d1f: inglés, 320 de noche.
  - d1g: dos teléfonos.
  - d1h: un pago a «Faltan de anotar» **después** del plan + «Revisar mi plan» → no se pregunta nada (D1-1).
- **Antes de mostrárselo a Wilmer:** el §4 del mensaje le prometió «diciembre» para el ejemplo de la hoja. En 475c08b el mismo ejemplo da 13 meses (octubre), así que corrido da noviembre. Hay que encontrar por qué cambió (no lo sé todavía) y decírselo con la captura.

**D7c · Las compras juntas en una fila.**
- Con **2 o más** compras a cuotas, una fila-puerta «Tus cuotas · {amount} al mes» con una segunda línea «La próxima termina en {month}» (texto 6). Con una sola, su fila como hoy.
- Abre la hoja «Tus cuotas» (puerta única F4: una puerta abre una hoja), **ordenada por cuál termina primero**. Cada fila abre su deuda y vuelve a «Tus cuotas».
- El mes sale de la misma función que 8.

### Tanda 5 (v7.60) · M, coma de miles

Como plan-B §M, con estas correcciones:
- **Decimal (M-1):** el decimal es el carácter que acaba de entrar (`ev.data` `,` o `.` en la posición del cursor). Las comas que ya estaban son de miles. Si ya hay decimal, el segundo no entra.
- **Todo lo que entra de más de un carácter, o un `input` sin `inputType` (M-2), se lee con `num()` y se vuelve a escribir:** pegar, `fill`, el dictado y las sugerencias. campostest a4 (`'¢50.000'` → 50 000) sigue pasando.
- **Oyente con captura (M-3):** `addEventListener('input',amtFmt,true)`, para que `wizBudgetPreview`, `wizFundPreview`, `wizCuoPreview` y `dPayR` lean el valor ya formateado. Prueba: borrar en medio de «1,234» con la línea del paso 2 a la vista.
- **Cursor (M-5):** cuenta los números **y** el separador decimal a su izquierda. Borrar el «.» borra también los decimales: «1,500.5» → «1,500», no «15,005».
- **Por costumbre «520.000» (M-4):** pregunta 8. Recomiendo que tres números después del separador lo vuelvan miles. Con la regla aprobada tal cual, el tercer número no entra y el campo se sacude (la sacudida de los topes de 6l N).
- **Sin símbolo en el campo:** «520,000», como el punto 1 de 6l M.
- Campos, fuera de M y casos borde: como plan-B. `inputmode="decimal"` en todos los de monto.
- Pruebas que leen el valor crudo, lista de plan-B **más** M-6: wiztest:51, v751 r2-03, r2-08, r7-01, r7-04, en-01-t4 y v750-3.
- No comprobado en iPhone (cursor, tecla decimal según la región, dictado, app instalada). Primero en el enlace de prueba.

---

## 4. Registro de hallazgos de las críticas

### Crítica A

| # | Hallazgo | Qué se hizo |
|---|---|---|
| A-1 | 3 choca con el D5 de B | **Resuelto.** 3 es criterio de aceptación de D5. D5 es el de D5.png (botones que nombran la deuda), no la maqueta «¿Dale?». Sin «Empezás por» ni `wz4_go`. |
| A-2 | 11 deja la frase falsa en dos lugares | **Resuelto en parte.** Condición «empate o tasa supuesta». `plan_aval` usa la línea de la más pequeña solo con órdenes iguales. **Rechazado** con 3+ deudas, empate y órdenes distintos: `plan_snow` mentiría («la más pequeña»). Queda como hoy, anotado. |
| A-3 | 4b: sorpresas, caída, salto, `render(true)` | **Resuelto**, las cuatro reglas, más stktest l. 90–93. |
| A-4 | Contador de dedos que se traba | **Resuelto:** `e.touches.length`, reinicio con `visibilitychange` / `pagehide` / `blur`, tope de 6 s y caso de prueba. |
| A-5 | 8 (a) crea un desajuste | **Resuelto:** se recomienda (b) a Wilmer, con el motivo (su «D1 = no»). Para (a), el «Termina en» de una compra nueva va después de D8. |
| A-6 | 1: el 20 %, el tipo, K-5, la prueba | **Resuelto:** el 20 % se queda; el tipo y la póliza, fuera y anotados; K-5 nombrado (correcto que vuelva «Tu cuota»); la prueba mira rótulos y filas. |
| A-7 | 9: texto que no calza, préstamo al 0 %, umbral | **Resuelto:** solo compras a cuotas, +0,5, texto corto con una sola deuda (también en «Me cayó plata extra»). |
| A-8 | 5 borra «{total} en total» | **Resuelto:** se dice a Wilmer (pregunta 9). 5 va antes que D3. |
| A-9 | Razón falsa del 4a | **Resuelto:** el spec dice la razón correcta. |
| A-10 | Ajustes muestra 31 | **Resuelto:** entra en la pregunta 9, junto al campo. |
| A-11 | 10: error nuevo; 10 antes que M | **Resuelto:** el error se dice en el spec. 10 en la tanda 2 y M en la 5. |
| A-12 | Proceso | **Resuelto:** 6 antes que 7, `SW_NEUTRO`, quién escribe las pruebas (§1) y `revisor-entrega` en cada tanda. |
| fuera | D6: la recomendación tenía aviso y v7.55 no | **Resuelto:** pregunta 7. La opción a que eligió no lo mostraba (imagen `ajustes/opcion-a.png`). |

### Crítica B

| # | Hallazgo | Qué se hizo |
|---|---|---|
| D1-1 | La regla atrapa pagos normales | **Resuelto:** marca `pre` al anotar, con `isOnbDebt && needsPlan()`. Sin adivinar y sin depender de `SW_DEDO`. Prueba d1h. |
| D1-2 | c con un pago menor que el mínimo | **A Wilmer** (pregunta 6). Choca con 6l F («el resto para el mes que viene»), así que no lo decido yo. |
| D1-3 | Faltan pantallas | **Resuelto:** paso 2, frase del paso 5, línea de suma, .ics, racha y la fecha del préstamo en d1a. |
| D1-4 | «Sin fila» no es cubierta | **Resuelto:** marca `covered`. |
| D1-5 | De b a c desde el paso 5 | **Resuelto:** se recalcula; la pregunta sale si hace falta; las respuestas inválidas se descartan. |
| D1-6 | Compras a cuotas cubiertas | **A Wilmer** (pregunta 1c), recomendado que no las cubra (regla F: la cuota queda pendiente hasta que se anota). |
| D1-7 | Sin la fila de «Faltan de anotar», D1 queda a medias | **A Wilmer** (pregunta 1b), dicho así. |
| D1-8 | Lectura de «alcanza» | **A Wilmer** (pregunta 1a), con el ejemplo de 77 000. |
| D1-9 | Pregunta sin texto nuevo | **Resuelto:** `f_extra_to`. |
| D1-10 | Dólares | **Resuelto:** un solo redondeo y un caso en mathcheck. |
| M-1 | Decimal mal tomado | **Resuelto:** `ev.data`. |
| M-2 | Pegado y dictado | **Resuelto:** más de un carácter o sin `inputType` → `num()`. |
| M-3 | Oyente después de los del campo | **Resuelto:** captura + prueba. |
| M-4 | «520.000» por costumbre | **A Wilmer** (pregunta 8). |
| M-5 | Cursor y borrar el punto | **Resuelto.** |
| M-6 | Faltaban pruebas | **Resuelto:** lista ampliada. |
| D3-1 | La prueba falla con el cambio | **Resuelto:** «Increase (%)» y `sal_hint` fuera de la búsqueda. |
| D3-2 | A o B | **A Wilmer** (pregunta 3), con B dicho como la que vio. «El día de pago, apartá…». |
| D2-1 | Esquivar la tarjeta contradice 6l G | **Resuelto:** solo el tiempo y los avisos; F2 igual. Lo demás, pregunta 4. La prueba exige que la píldora salga. |
| D6-1 | «Guardado.» sin guardar | **Resuelto:** solo si antes ≠ después. |
| D7-1 | (b) recuerda cualquier tipo | **Resuelto:** solo compras a cuotas. |
| D8-1 | `max` | **Resuelto**, con una corrección: la línea sí necesita la copia de `S` para saber si sube. |
| menores | v750-1/7/9, mismo alto, 6e7 A; orden de «Tus cuotas»; título de la hoja de D10 y `guia.html`; `p.to='plan'`; mathcheck de otro agente; diciembre → noviembre | **Resueltos todos:** tests nombrados, CSS y prueba, spec; hoja ordenada por fin; pregunta 5 y `guia.html` en el commit; ya no hay `'plan'`, b no se guarda (se calcula) y c guarda solo un id; P escribe mathcheck; averiguarlo antes de mostrarle D1. |

---

## 5. Lo que se vio y no entra (anotado para después)

- En la hoja y el formulario de «Todas mis deudas», el tipo «Préstamo» marcado y «Póliza al mes ₡0» (A-6b).
- El nombre «Todas mis deudas» no cambia de idioma después de creada. Su día 15 lo inventa la bienvenida.
- Pago de más en un préstamo al 0 %, con o sin póliza (A-7).
- `plan_aval` con 3+ deudas, empate arriba y órdenes distintos (A-2).
- El historial de la deuda elegida en c no muestra el pago de la bienvenida (está en el de «Todas mis deudas»).
- D1 por Deudas, sin pasar por Armá tu plan: c no se puede preguntar, y pide los pagos completos como hoy.
- La clave muerta `hero_all_done`.

## Cómo llegué aquí

- **Supuse** que lo aprobado es lo que mostraban las imágenes más las palabras de Wilmer en O, P y Q. Donde una crítica proponía algo más allá, lo mandé a Wilmer o lo anoté fuera. Por eso el 20 % se queda, el tipo y la póliza de «Todas mis deudas» no se tocan, y 9 vale solo para compras a cuotas.
- **Pesé más** que ningún número de plata quede falso (D1, 8, pago a medias) y no hacerle leer a Wilmer más de lo necesario. Por eso armé la tanda 1 sin texto nuevo y junté los textos en una sola tanda.
- **Me separé de las dos críticas en dos cosas:**
  - En 11 rechacé usar `plan_snow` con empate parcial, porque mentiría con 3+ deudas.
  - En D8 la copia de `S` sí hace falta.
- **En 8 recomiendo (b) y plan-A recomendaba (a).** Me apoyo en que el abanico decía «D1 = no extra por defecto» y en que (b) es lo único que hace cuadrar 4 × 40,000 con el saldo. Es la más grande de las dos.
- **Dudas:**
  - No sé por qué el ejemplo de D1 pasó de 14 a 13 meses.
  - Las horas son una estimación.
  - El pago a medias (pregunta 6) cambia una regla de 6l F que yo no escribí.
  - Nada de esto está comprobado en iPhone.
- **Sesgos:** soy el mismo modelo que escribió los planes, las críticas y las recomendaciones que Wilmer aprobó. Por eso dejé cada interpretación mía marcada como decisión suya.
- **Skills:** ninguno aplicaba. Son tres .md para el orquestador, no una página, un documento compartido ni un gráfico.
