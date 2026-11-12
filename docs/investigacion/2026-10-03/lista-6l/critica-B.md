# Crítica del plan B (D1 e, D2, D3/14, D5–D11, M)

2026-10-03 · código: `proto/l-cambiar` @ 475c08b (v7.55), sin tocar el repo. Copia en `scratchpad/plan-lista/trabajo-critB/app` (idéntica a la del worktree). Chromium 1194, reloj 2026-10-03 10:00 CR.
Scripts míos: `trabajo-critB/repro/c1.py` (CASO=d7b, parcial, ics), `ev.py` (eventos de input), y los de B copiados (`d1.py`, `d1b.py` con MODO=falta/poco/mas, `d8.py`, `d9.py`).

## 1. ¿Sigue pasando en 475c08b? Sí, todo

| Ítem | Comprobado | Cómo |
|---|---|---|
| D1 | sí | `d1.py`: paso 5 «Este mes pagás ₡57,000», «13 meses (octubre de 2027)», Hoy «₡15,000 · Tarjeta». `MODO=falta`: `S.budget` 40 333 y la lista suma 57 000. `MODO=poco`: ₡37,000. `MODO=mas`: 77 000 sin doble conteo. Igual que dice B. |
| D2 | sí | `cueCheck` (l. 1908–1915): solo esquiva lo que se toca; no hay temporizador. Las medidas de 320/390 son de B; no las repetí. |
| D3 | sí | claves `eb_until`, `mn_order_eb`, `wi_*`, `f_salary` EN. |
| D5 | sí | l. 2248–2252: botón `wz4_go` + fila `wiz-pick`. |
| D6 | sí, falta el aviso | `setSave` (l. 2493–2500) cierra sin `toast`. La recomendación que vio Wilmer (D6.png y SINTESIS e) **sí** incluía «un aviso corto al guardar»; la imagen «Opción a» que eligió en Q no lo muestra. |
| D7 | sí | `cuo_end_one` l. 881; `c1.py CASO=d7b`: después de guardar una compra a cuotas el formulario vuelve a `card`. |
| D8 | sí | `d8.py`: 520 000 / 84 500 → 520 000 / 69 500, sin línea en la hoja. |
| D9 | sí | `d9.py`: «0 h · ₡0 … Más ₡150,000 en compras a cuotas». |
| D10 | sí | `extra_door`, `plan_split_left`, `wi_extra_how`. |
| M | sí | `fmtIn` con `useGrouping:false` (l. 2109). |

## 2. Lista corta (de lo más grave a lo menor)

### Bloquea: arreglar en el plan antes de construir

**D1-1. La regla que reconoce «pagos de la bienvenida» atrapa pagos normales.** El plan dice: pagos de este mes a una deuda `isOnbDebt` «mientras `needsPlan()` o dentro de Armá tu plan», y los de una deuda que ya no está «si `p.name` está en `onbNames()` o `p.debt === S.onbGone.id`… esos pagos solo pudieron hacerse antes del plan». Falso desde 6l P (22 b): «Faltan de anotar» **sigue después del plan**.
- Caso 1: plan terminado con «Faltan de anotar»; el 10 le pagás su cuota normal en Hoy; el 12 abrís «Revisar mi plan» → el plan la trata como pago de la bienvenida (está «dentro de Armá tu plan»). `wizOpen` (l. 2097) la deja fuera de `wiz.debts`, así que hoy sale como fila «gone»; con la regla de B, o cubre todo el mes (b) o pregunta «¿A cuál deuda fue?» por un pago que la persona hizo a «Faltan de anotar».
- Caso 2: ese mismo pago, y después anotás una deuda en Deudas que la alcanza → `dropOnb` la quita y le pone `p.name` = «Faltan de anotar» → la regla «al vuelo, siempre» la reinterpreta en Hoy.
- Además depende del interruptor de 23: `S.onbGone` solo se guarda con `SW_DEDO` (l. 2054).
- **Arreglo:** marcar al anotar, no adivinar después. En `payConfirm`, si la deuda es `isOnbDebt` y `needsPlan()`, el pago lleva una marca; `wizFinish` la resuelve (`p.to`). Sin migración «al vuelo»: solo afecta el prototipo de Wilmer hasta fin de mes (la app publicada es v7.16).

**D1-2. c con un pago menor que el mínimo deja un mínimo sin cubrir, y Hoy y Tu plata no cuadran.** El d1b del plan espera «Tarjeta pagado 10 000; Préstamo 17 000». La tarjeta pide 15 000: quedan 5 000 de su mínimo sin pagar, y esos 5 000 van de más al préstamo. Lo mismo con una sola deuda (d1e): se asigna sola, Hoy dice «Todo lo de este mes está pagado» y el mínimo no está cubierto.
- Ya pasa hoy con cualquier pago a medias (`c1.py CASO=parcial`): bienvenida 30 000 al mes y «Ya pagué» 10 000 → Hoy «Todo lo de este mes está pagado · ₡10,000 en total», y en Tu plata la fila «Tus deudas» **sin ✓**, con ₡30,000 (l. 1663 exige suma ≥ `S.budget`). Con D1 lo decide la app, no la persona.
- **Arreglo propuesto (decide Wilmer, es regla de matemática):** en c, la deuda elegida recibe además `dueMin(X) − P` si P no le alcanza, y el resto se reparte después. d1b esperaría Tarjeta 10 000 pagado + 5 000 que faltan, y Préstamo 12 000. `mathcheck` lo modela.

**D1-3. Faltan pantallas en «que cuadre en todas partes».**
- **Paso 2:** `wz2_ends`/`wz2_zero` usan `planEndLabel` (l. 2164–2165). La regla F dice que el paso 2 y el 5 corren el mes igual. B solo cambia el 5: el paso 2 diría octubre y el 5 noviembre.
- **Frase del paso 5:** con b, `mpSum` (30 000) ≠ `wiz.budget` (27 000) → sale `wz5_month_diff` «porque ya anotaste pagos distintos a tu plan». El mensaje a Wilmer (§4) ya dijo que esa frase «no calza». B no decide cuál va.
- **Deudas, «Cuánto va a cada deuda»:** con P > pago del mes sale `plan_split_over` («…más los pagos que faltan», falso). B propone `plan_split_sum` («Suman ₡30,000, tu pago del mes»): también es falso, el pago del mes es 27 000. Hace falta otra frase o no mostrar la suma.
- **El .ics:** `remindersICS` (l. 2278–2281) solo salta el mes pagado en compras a cuotas (`paidM`). Comprobado (`c1.py CASO=ics`): con «Todo lo de este mes está pagado» en Hoy, la puerta «Recordármelo en el calendario» baja un .ics cuyo primer aviso es «Pagar Todas mis deudas» el 15 de octubre. Con b pasa con todas: Tarjeta el 15 y Préstamo el 20. Ya pasa hoy con cualquier deuda pagada, pero D1 lo vuelve el camino de toda persona nueva.
- **Logros:** `onTimeStreak` (l. 2318) mira `p.debt` de cada deuda viva. Un mes cubierto por b o con `p.to` no cuenta: Hoy dice «todo pagado» y «1 mes al día» no llega.
- **La prueba d1a** no pide la fecha de «Préstamo queda en cero en 9 meses»: con b tiene que correr a julio de 2027 (hoy, junio).

**D1-4. «Sin fila = cubierta» falla.** B propone correr la fecha «si no hay fila y la deuda está viva». Una deuda viva con mínimo 0 (Deudas lo deja guardar: `debtSave` no exige `min>0` fuera de cuotas) que no es la meta queda con `amount` 0 y sin fila (`filter(x=>x.amount>0||x.paid)`, l. 1492). La fecha correría sin motivo. Hace falta que `monthPayments` devuelva una marca `covered` explícita.

**D1-5. Cambios desde el paso 5 pueden pasar de b a c y al revés.** «Lo de más» se edita ahí mismo (6l N, `wMore5`). Las deudas se abren desde el 5 y vuelven al 5 (L). Las dos cosas cambian R o la suma de los mínimos. B no dice si vuelve a salir la pregunta ni qué pasa con `wiz.toAns` si la deuda elegida se borró o se volvió compra a cuotas.

**D1-6. Compras a cuotas «cubiertas» por b.** Su cuota es un cobro fijo de la tienda, y la regla F dice «la cuota del mes queda pendiente hasta que se anota». Si los 30 000 fueron a «Todas mis deudas», la cuota de este mes sigue pendiente. Si la persona contó «cuotas que faltan» con la de este mes, correr el mes deja «Termina en» un mes tarde. **Propuesta:** b no cubre compras a cuotas; siguen pidiendo su cuota este mes. Lo decide Wilmer y entra en `mathcheck` (`cuotas_cases`, casos de solo cuotas).

**D1-7. La opción (b) de B no arregla D1 en el camino común.** Si «Faltan de anotar» se queda, después de terminar `S.budget` sube a los mínimos (40 333 en el ejemplo; reproducido) y R > 0 → vuelve el pedido de 57 000. Pasa cada vez que alguien anota menos de lo que dijo en la bienvenida, que es lo normal con un total a ojo. Hay que decírselo así a Wilmer: sin (a), D1 queda a medias.

### Corregir: el plan hace de más, de menos, o la prueba no prueba

**D1-8. La lectura de «alcanza».** Lo literal de e (mensaje §4: «preguntar como en c solo cuando no alcanza») pregunta también en el caso de 77 000. B no pregunta. Lo marca «por confirmar», bien. Hay que preguntárselo a Wilmer con ese ejemplo antes de construir, no después.

**D1-9. La pregunta sin texto nuevo.** Ya existe `f_extra_to` «¿A qué deuda fue?» / «Which debt did it go to?». Debajo, la fila de siempre: «Todas mis deudas · pagado el 3 · ₡30,000». Cero claves nuevas, y menos palabras que `wz_to_q`.

**D1-10. Dólares.** B dice «montos con céntimos», pero `monthPayments` redondea lo pagado a unidades enteras (l. 1488, 1491). Si R se calcula en céntimos y las filas en enteros, en el borde un pago de $26.60 contra $27 cae en b o en c según la función. Una sola regla de redondeo, y un caso en `mathcheck`.

**M-1. El algoritmo que describe B falla su propia prueba.** Dice «se quitan las comas, se toma el primer `,` o `.` como decimal». Con «1,500» en el campo, la tecla coma deja «1,500,»: la primera coma es la de los miles y queda 1.50. La prueba del plan («1500», «,», «5», «0», «0» → «1,500.50») sale roja. El decimal es el carácter que se acaba de escribir (`ev.data`, en la posición del cursor). Las comas que ya estaban son de miles.

**M-2. «Pegado» solo con `insertFromPaste` rompe campostest y el dictado del iPhone.** Comprobado (`ev.py`): `pg.fill('#a','¢50.000')` manda **un** `input` con `inputType:'insertText'` y `data:'¢50.000'`. Con la regla de B entra por el camino de «escribir»: la coma o el punto se vuelven decimal y queda 50.
- Se rompe campostest a4 (l. 132, espera 50 000). El caso de l. 243 (`'5.000.000'` en `wBudget`, más un `Event('input')` sin `inputType`) quedaría en 5 en vez de 5 000 000, aunque a11 solo revisa una frase y puede seguir pasando sin probar nada.
- En el iPhone, el dictado y las sugerencias insertan el texto entero de una vez.
- **Regla:** todo lo que entre de más de un carácter, o un `input` sin `inputType`, se lee con `num()` y se vuelve a escribir.

**M-3. El oyente delegado corre después de los que ya están en el campo.** `wizBudgetPreview`, `wizFundPreview` y `wizCuoPreview` se ponen sobre el campo (l. 2266–2268), y la línea `dPayR` de D8 haría lo mismo. Un oyente delegado en `document`, sin captura, corre **después** que ellos. Entonces leen el texto crudo antes del formato. Ejemplo: en «1,234» borrás el último número y queda «1,23». `num()` lo lee como 1.23, porque «coma y dos números» es decimal (l. 1990; lo probé con la misma expresión). La línea del paso 2 dice ₡1 hasta la tecla siguiente, aunque el campo ya muestre «123». **Arreglo:** el oyente va con captura (`addEventListener('input',amtFmt,true)`) y una prueba que borre en medio de un monto con la línea a la vista.

**M-4. Escribir los miles por costumbre da montos mil veces más chicos.** Hoy, escribir «520.000» o «1,450,000» guarda bien (`num()`). Con M, la tecla `.` o `,` es decimal y el tercer número no entra: queda 520 o 1.45, en silencio. Es la regla aprobada (6l M punto 3), pero ese caso no se le mostró a Wilmer. En Costa Rica se escribe «520.000». Hay que enseñárselo antes del enlace de prueba (por ejemplo, la sacudida de los topes cuando el número no entra) y que mtest lo cubra con el valor esperado.

**M-5. El cursor y el punto decimal.**
- Contando «solo los números a la izquierda», el cursor queda **antes** del «.» recién escrito, y el número siguiente cae en la parte entera. Hay que contar también el separador.
- Borrar el «.» de «1,500.5» deja «1,5005» → «15,005»: el monto sube diez veces. Hace falta una regla (borrar el punto borra los decimales) y una prueba.

**M-6. Faltan pruebas en la lista de las que se actualizan.** Leen el valor crudo de campos de monto y B no las nombra: `wiztest.py:51` (`wBudget`), `v751/r2-03.py:45` (`pTotal`), `v751/r2-08.py:54` (`agui`), `v751/r7-01.py` (`wBal`), `v751/r7-04.py` y `v751/en-01-t4.py:39` (`onbIn`), `v751/v750-3.py:80,103` (`sSal`, `pTotal`).

**D3-1. La prueba d3 de B falla con el cambio de B.** `wi_raise_pct` «Aumento (%)» / «Raise (%)» y `wi_raise_r` se quedan, y en inglés calzan con `/raise/` de la prueba. Además, «Me entra más» con «Aumento (%)» y «Un 10% son ₡X más al mes» no se lee bien. Y `sal_hint` («Si te pagan por quincena…») sale en la hoja de «Lo que te llega», que se abre desde el recibo de Tu plata: choca con `/te pagan/`. Hay que cambiar esas claves o sacarlas de la búsqueda, y decirlo.

**D3-2. La palabra que vio Wilmer.** D3.png recomendaba «el día en que te llega la plata». B recomienda A, «tu día de pago». Está bien ofrecerla por ser más corta, pero lo que Wilmer aprobó es B. Va como pregunta, no como lo construido. Además, «Tu día de pago, apartá lo que puedas.» suena trabado; «El día de pago, apartá lo que puedas.» se lee mejor.

**D2-1. Esquivar la tarjeta del pago contradice una decisión de Wilmer.** 6l G (l. 817 del spec): «“Más abajo” se queda como está (Wilmer, 1 oct: le gusta, aunque tape una línea al abrir)». En O cambió solo el tiempo. Con lo que propone B, la píldora deja de salir en Hoy a 320 y a 390 sigue tapando la línea de las horas. Por defecto: **solo el tiempo** (6,5 s), más el caso del aviso de la pregunta 3 (adversario de primer uso, caso 1). Lo demás, como opción.
- Además, «no vuelve al subir» cambia F2 («vuelve si regresás arriba»). No está en la lista de decisiones de B.
- La prueba d2a pasa sin hacer nada si la píldora no sale. Hace falta un caso donde sí sale y no tapa: Deudas a 320.

**D6-1. Con (b), «Guardado.» saldría aunque no se guardó nada.** `setSave` ignora un salario en 0 o vacío (l. 2495), pero `edited('sSal')` da verdadero. El aviso tiene que salir solo si el dato cambió de verdad (antes ≠ después).

**D7-1. (b) hace de más.** Lo aprobado es «la siguiente compra ya viene como cuotas». B recuerda cualquier tipo (`wiz.nextType=r.d.type`, `lastNewType`): después de un préstamo, la siguiente vendría como préstamo. Hay que limitarlo a las compras a cuotas.

**D8-1. Más simple y sin caso especial:** `S.budget=Math.max(S.budget, mins()+more0)`. Cumple K («el pago de la bienvenida se queda») y nunca baja el pago. B lo resuelve con «no aplicar si está la de la bienvenida». Ejemplo de por qué hace falta: bienvenida 300 000 con pago 30 000, y anotás una compra de 50 cuotas de 5 000. «Faltan de anotar» baja a 50 000 con pago 5 000; los mínimos dan 10 000. Con `mins()+more0` el pago bajaría de 30 000 a 10 000. Además, con `max` la línea «Tu pago al mes pasa a…» no necesita correr `dropOnb` sobre una copia de `S` en cada tecla.

### Menor

- **D5:** también usan `wiz-pick` `v751/v750-1.py`, `v750-7.py` y `v750-9.py`; B no las nombra.
  - «Mismo alto ±1 px» no se cumple solo cuando un nombre de 40 caracteres pasa a dos líneas: hace falta CSS que iguale los dos botones y una prueba con nombre largo.
  - El cambio reemplaza la regla de 6e7 A («tocar selecciona, un botón»): va al spec.
- **D7 (c):** la hoja «Tus cuotas» debería ordenar por cuál termina primero (adversario de cuotas, M7). La segunda línea dice «la próxima termina en…» y la lista va en el orden en que se anotaron.
- **D10:** la puerta diría «Anotar un pago extra», pero la hoja sigue titulada «Me cayó plata extra»: queda la mitad del desajuste. Enseñárselo a Wilmer. `app/guia.html` también nombra «Me cayó plata extra».
- **p.to = 'plan'** pasa la validación de un id (`/^[\w-]{1,40}$/`). Conviene un valor que no pueda ser id, y tratar un `p.to` que apunta a una deuda ya quitada (vuelve a su fila «gone»).
- **mathcheck (regla 12):** la versión en Python de la regla de D1 la tiene que escribir otro agente, desde el texto del spec, no el que escribe `monthPayments`.
- **Mensaje a Wilmer:** el §4 le prometió «diciembre» para el ejemplo de la hoja (14 meses). En 475c08b el mismo ejemplo da 13 meses y octubre, así que corrido da noviembre. Hay que decirle por qué cambió el número, o va a parecer un error.

## 3. Lo que está bien en B

- Las reproducciones de D1, D8 y D9 dan lo mismo que las mías.
- D1: ve la dependencia con 6l Q («Abierto») y pide decisión.
- D9: la regla `hot` es la misma que `rank`.
- D11: solo el spec.
- D3: con interruptor, como pidió Wilmer.
- M: deja fuera días, tasas, horas y el presupuesto. El valor inicial se escribe con el mismo formato para que `edited()` no cambie (v7.43).
- El orden (spec primero, D1 y M solos y al final, enlace de prueba) es el correcto.

## 4. No comprobado

- En iPhone, nada: cursor, tecla decimal según la región, dictado ni PWA instalada.
- Las medidas de D2 a 320 y 390 son de B; no las repetí.
- Que las pruebas de M-6 fallen de verdad depende del valor que esperan; solo vi que leen el campo crudo.

## Cómo llegué aquí

- **Supuestos:**
  - Lo aprobado es O, P y Q del spec en `/home/user/Homecoming/docs` (rama `claude/dreamy-faraday-wt46rh`), más las imágenes D1–D11 y el §4 del mensaje.
  - Donde la imagen y una decisión anterior chocan (D2 con 6l G), pesa lo que Wilmer dijo con sus palabras.
- **Qué pesé más:** que un número de plata sea falso (D1-2, D1-3, M-1 a M-4) por encima del texto o del diseño.
- **Dudas:**
  - D1-2 y D1-6 son reglas nuevas de matemática: las propongo, pero las decide Wilmer.
  - En M-4, la regla aprobada es clara. Mi punto es que no se le mostró el caso de la costumbre tica.
- **Sesgos:** soy el mismo modelo que escribió B y las recomendaciones. Por eso comprobé corriendo lo que pude, en vez de leerlo.
- **Skills:** ninguno aplicaba. Es un `.md` para otro script, no una página, un documento compartido ni un gráfico. `code-review` revisa un diff, y esto es un plan.
