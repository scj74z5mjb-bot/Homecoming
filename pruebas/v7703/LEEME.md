# v7703 · prueba independiente de «Ya lo pagué» otra vez (spec 6t.6, v7.70.3, DECIDIDO C)

Escrita desde el texto de 6t.6 (y 6t.2 b y 6t.5 punto 5 para `yrCubre`, `yrNextYear` y la gracia de 2 meses) por alguien que no construye
(regla 12), sin ver el código ni la prueba de quien construye. Reusa los ayudantes de `pruebas/v7702/_v7702.py` (estado de base, modelo de
«Tu mes», lectura de Tu plata y de la hoja del gasto, corredor).
Corre con `python v7703test.py` desde `pruebas/` (o un caso: `SOLO=t02-si` o `SOLO=t02`, o `python v7703/t02-si.py`). La app se elige con
`APP=carpeta` (la que tiene `index.html`) o como primer argumento; sin nada, `../app`.
Reloj fijo en cada caso (lo dice cada uno; siempre 10:00 de Costa Rica). Datos de base (los de v7702): salario ₡900,000, lo básico
₡400,000, tres deudas con ₡100,000 al mes, ahorro ₡20,000 al mes, día de pago 30; Marchamo ₡210,000 (diciembre, sin pagar: ₡17,500 al mes)
y el gasto del caso. El del ejemplo de 6t.6: Riteve ₡14,500, setiembre (₡1,208 al mes), marcado el 28 oct 2026 con «El que pasó» (paid =
2026-10-28, sin next: cubre 2026).

## Qué mide cada caso

| Caso | Qué mide | v7.70.1 | v7.70.2 |
|---|---|---|---|
| t01-sale | la pregunta sale el 1 dic 2026, 15 dic 2026, 20 ago 2027 y 30 set 2027 con la línea exacta «Ya anotaste el de set. 2026 el 28 de octubre de 2026. ¿Es otro pago?» y los botones «Sí, es otro» / «No, es el mismo»; no es «¿De cuál…?» ni la hoja del gasto; el dibujo del recibo (la misma imagen de la hoja del gasto), «Gasto del año» y el nombre; «Sí» con el fondo albaricoque de «Ya lo pagué» y «No» con el de un botón suave; nada guardado ni aviso antes de contestar. Además {año} = yrCubre y {fecha} = fmtLong(y.paid): pagado el 28 oct 2025 con next = 1 (reloj 15 dic 2026: «…de set. 2026 el 28 de octubre de 2025…») y pagado a tiempo el 15 set 2026 (reloj 15 mar 2027) | falla (no ofrece «Ya lo pagué»: la v7.70.1 no tiene la gracia y lo da por «Pagado ✓») | falla: guarda en el acto, sin pregunta |
| t02-si | «Sí, es otro» (15 dic 2026, 20 ago 2027, y uno con next = 1 que tiene que borrarse): paid = hoy sin next, el aviso `yv_paid_toast`, vuelve a la hoja del gasto con «Pagado ✓» y «Todavía no lo pagué», «Apartá al mes» ₡0; UN toque al fondo cierra todo y no cambia lo guardado; la cuenta antes y después con el modelo de v7702 («Tu mes», lo que te queda, arriba, Hoy, la cajita «Gastos del año» ₡18,708 → ₡17,500, la lista «Pagado ✓» sin «al mes») | falla | falla: sin pregunta (lo guardado y la cuenta ya dan, porque «Ya lo pagué» de hoy hace lo mismo que «Sí») |
| t03-no | «No, es el mismo» (15 dic 2026, 20 ago 2027): todo lo guardado igual, sin aviso, la hoja del gasto con el mismo texto de antes y «Ya lo pagué», «Apartá al mes» ₡1,208; UN toque cierra; la cuenta igual (₡18,708); otra vez «Ya lo pagué» pregunta otra vez | falla | falla: guarda en el acto |
| t04-no-sale | no sale: en la gracia (1 oct y 30 nov 2027: sale «¿De cuál setiembre es este pago?»); con «Pagado ✓» (next = 1 el 15 dic 2026; en la gracia el 15 nov 2026); la primera vez (sin paid); en uno de una sola vez (Lentes pagado); con yrCubre ≤ yrNextYear − 2 (pagado el 28 oct 2025 sin next con reloj 15 mar 2027; pagado el 10 set 2025 con reloj 15 dic 2026). Donde se guarda en el acto: paid = hoy sin next, el aviso, «Pagado ✓» | falla a (sin gracia) y b `todavia_no_borra_paid` (la v7.70.1 deja next) | pasa |
| t05-ingles | `yv_again_q`, `yv_again_yes`, `yv_again_no` en I18N.es y I18N.en, los botones con el texto de 6t.6; en inglés la línea exacta «You already logged the Sep 2026 one on October 28, 2026. Is this another payment?», sin español; «Yes, it's another one» guarda y avisa en inglés, «Paid ✓» | falla | falla |
| t06-anchos | 320 × ES/EN × noche/día y 390 ES de noche: nada se sale a lo ancho, ningún texto cortado (la medida de v7702/t13), la línea y los dos botones visibles, los botones calzan, el recibo del tema, los colores del tema | falla | falla |

Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide (el modelo dice que la pregunta debe salir, o
la hoja ofrece «Ya lo pagué»); `info_*` solo se leen; `errores*` vacíos (consola y página).

## Cómo encuentra las cosas

- La hoja del gasto se abre desde su fila de «Gastos del año» en Tu plata (`#yearlyCard [data-action=yearly-view]`); «Ya lo pagué» es
  `[data-action=yearly-paid]` y «Todavía no lo pagué» `[data-action=yearly-unpaid]` (los de la v7.70.2).
- La pregunta nueva se busca por su texto, sin clases ni ids: la línea dentro del `textContent` de `#sheetBody` (espacios duros como
  espacios, ’ como ') y dos `button` (o `[role=button]`) visibles con el texto exacto. Se toca el botón con ese texto exacto.
- «Lo guardado» es el JSON entero de localStorage; el aviso es `#toast` (se vacía antes de tocar).
- «Albaricoque» y «suave» se miden, no se escriben: el fondo de «Ya lo pagué» en la hoja del gasto (albaricoque de hoy) y el de un
  `button.btn.wide.soft` puesto un momento en la hoja y quitado (suave de hoy), en el mismo tema.
- El dibujo del recibo: alguna `img` visible de la pregunta tiene la misma `src` que la primera de la hoja del gasto (la de ese tema).

## Lecturas del spec

1. **Las condiciones «fuera de la gracia», «no Pagado ✓» y «no de una sola vez» ya salen de `yrCubre(y) === yrNextYear(y) − 1`** cuando se
   puede tocar «Ya lo pagué»: si cubre = Y − 1 y hoy está en la gracia, 6t.5 punto 5 da «Pagado ✓»; uno de una sola vez con paid siempre está
   «Pagado ✓» y sin paid es la primera vez. Por eso t04 a, b y d miran lo que se ve (sale «¿De cuál…?», no hay «Ya lo pagué», no hay
   pregunta), pero no pueden separar una construcción que se salte esas tres condiciones y deje cubre = Y − 1 (en la maqueta, esos tres
   mutantes pasan: no hay forma de llegar). Sí tumban una regla floja (cubre ≤ Y − 1, o «tiene paid»): t04 e.
2. **{mes corto} es «set.» en minúscula**, como `months_abbr` y la línea de 6t.6; {fecha} es `fmtLong(y.paid)` («28 de octubre de 2026»;
   en inglés «October 28, 2026»).
3. **El apóstrofo** de «it's» se compara sin distinguir ' de ’.
4. **«Como shPayAll»** se lee como: el dibujo del recibo, «Gasto del año», el nombre, la línea y los dos botones (albaricoque y suave). No
   se exigen las clases de shPayAll. (La de la v7.70.2 no tiene dibujo; 6t.6 lo pide en esta.)
5. **«No guarda nada»** se lee como: localStorage igual, entero, al de antes de tocar «Ya lo pagué», y sin aviso.
6. **«Vuelve a la hoja del gasto»**: la hoja del gasto se abre desde la lista de Tu plata, así que después de «Sí» o «No» se ve la hoja del
   gasto y UN toque al fondo no deja ninguna hoja (la pregunta no queda en la pila, regla de 6e8).
7. **«Lo que cuesta»**: con el pago a tiempo (15 set 2026) la pregunta sale en marzo de 2027 (t01 f), como dice 6t.6.

## Cómo se probó la prueba

- **Con la v7.70.1** (la app de esta rama, `homecoming-v7.70.1`): fallan los seis; t01, t02, t03, t05 y t06 porque la hoja ni siquiera
  ofrece «Ya lo pagué» (`ok_control_*_ofrece_ya_lo_pague`; la v7.70.1 no tiene la gracia de 6t.2 b y da el Riteve por «Pagado ✓»);
  t04 por lo de 6t.2 b y 6t.5 punto 5 que la v7.70.1 no tiene (la gracia y borrar next). Sin errores de consola.
- **Con la v7.70.2** (`homecoming-v7.70.2`): fallan t01, t02, t03, t05 y t06 por lo que mide 6t.6 (no hay pregunta: «Ya lo pagué» guarda
  en el acto); ningún `ok_control_*` falla; t04 pasa entero. Sin errores de consola.
- **Con una maqueta de 6t.6** puesta encima de la v7.70.2 (`V7702_INIT=archivo.js`, fuera del repo; no es la construcción) pasan los seis,
  también t06 con `FONTCONFIG_FILE=$PWD/letra-angosta.conf`. Mutantes de la maqueta y quién los tumba: el año de la línea corrido uno
  (t01); la fecha de hoy en vez de la del pago (t01); «Sí» suave (t01, t06); la regla floja cubre ≤ Y − 1 (t04 e); «Sí» que no borra next
  (t02 c); «Sí» sin aviso (t02); cerrar todo en vez de volver a la hoja del gasto (t02, t03); abrir la hoja del gasto encima de la pregunta
  (t02, t03: el toque al fondo trae la pregunta); «No» que guarda (t03). Pasan (no se pueden alcanzar, lectura 1): sin mirar «una sola vez»,
  sin mirar yrDone, sin mirar la gracia.
- Tiempo: unos 95 s la corrida entera en este contenedor (t02, 18 s; t04, 26 s; t05, 4 s).

## Lo que esta prueba no ve

iPhone y Safari, VoiceOver, si el inglés suena bien (lo lee una persona, 6t.6), la pregunta abierta desde otra hoja que no sea la lista de
Tu plata, y el respaldo entre dos teléfonos.

---

# 6t.7 · una deuda que termina este mes con menos de su parte cuenta como pagada (t07 a t17)

Escrita desde el texto de 6t.7 (con «Revisión 3», sus puntos 1 a 6, y «Pruebas que se agregan») y 6t.5 puntos 1 y 2 (D', debtsDone, la
quincena del PRO), por alguien que no construye (regla 12), sin ver el código ni la prueba de quien construye. Los estados y los números
esperados salen del informe de Revisión 3 (`/mnt/project-files/revision/v770-revision-6t7-2026-10-28.md`) y de sus sondas
(`v770-pruebas/6t/r3/sonda_6t7.py`, `sonda_6t7_b.py`, con las salidas v0 = v7.70.2 y v2/v3 = la regla puesta a mano); cada caso dice de
dónde sale cada número. Las comprobaciones son propias: el modelo `modelo_67` (en `_v7703.py`) es `modelo_mes` de v7702 más la regla de 6t.7
escrita aquí, y no llama a `monthParts` ni a `monthPayments` para saber qué esperar (solo para `info_`).

Reloj fijo 2 oct 2026, 10:00 de Costa Rica (el de Revisión 3), salvo t11 (2 nov 2026). Datos: `base()` de v7702 (salario ₡900,000, lo básico
₡400,000, ₡100,000 al mes a tres deudas, ahorro ₡20,000 al mes, Marchamo ₡17,500 al mes, día de pago 30). **X29** (v765/t65-p26.py): Visa en
₡0 con ₡1,000 de su parte de ₡1,033; Tarjeta BAC ₡58,967 y Préstamo ₡40,000 pagados el 1.

## Qué mide cada caso

| Caso | Qué mide | v7.70.2 |
|---|---|---|
| t07-x29 | una fila «Pagadas este mes ✓ −₡99,967» (hecha); ₡362,533 (+₡33) en «Tu mes», arriba, Hoy y «Por día»; filas que suman; «Pagos de este mes» con las tres hechas (control) | falla: «Pagado ✓ −₡99,967» + «Por pagar −₡33», ₡362,500 |
| t08-prestamo | sin el pago del Préstamo: «Pagado ✓ −₡59,967» y «Por pagar −₡40,000»; ₡362,533; «Por pagar» = lo que pide «Pagos de este mes» | falla: −₡40,033 |
| t09-quincena | PRO por quincena (₡450,000): a) Visa el 10 con ₡1,000 de ₡1,033, Préstamo el 20 sin pagar: cajitas «Primera»/«Segunda» ₡181,283 / ₡181,250 y en su hoja Sale −₡268,717 / −₡268,750, de donde las deudas por mitad son ₡59,967 / ₡40,000; b) X29 con PRO: ₡98,967 / ₡1,000 | falla: ₡60,000 / ₡40,000 y ₡98,967 / ₡1,033 |
| t10-deshacer | «Ya pagué» de verdad a Visa (₡1,000, «Intereses incluidos» ₡0): sin «¿Pagaste todo?», Visa en ₡0, «Pagadas este mes ✓ −₡99,967», ₡362,533; «Deshacer» (Progreso): lo guardado (deudas, pagos, ahorro, gastos, pago al mes) y la pantalla («Tu mes», arriba, Hoy, «Por día», «Pagos de este mes») exactos como antes | falla solo el paso del pago; el antes y el Deshacer pasan |
| t11-mes-siguiente | 2 nov: sin fila de Visa en «Pagos de este mes» (₡60,000 + ₡40,000), «Por pagar −₡100,000», ₡362,500 | pasa (control) |
| t12-quitar | X29 y quitar Visa con la hoja (Deudas → Visa → «Cambiar» → «Quitar de mi plan» → «Sí»): antes «Pagadas este mes ✓»; después su pago sigue con su nombre y hecho, Tarjeta BAC «Faltan ₡33», «Pagado ✓ −₡99,967» + «Por pagar −₡33», ₡362,500 (6t.7 punto 5, aceptado) | falla el «antes»; el «después» pasa |
| t13-si-y-cero | Tarjeta BAC ₡30,000 (parte ₡30,900): 1) ₡15,000 «Sí, era todo» con la hoja (control: −₡55,000 / −₡29,100, ₡378,400); 2) después un pago regular hasta ₡0, escrito a mano (la app no ofrece «Ya pagué» para una deuda ya pagada este mes: así llega de otro teléfono o de un archivo); 3) lo mismo con la hoja: «No, me falta pagar» y después ₡15,000. En 2 y 3: «Pagado ✓ −₡70,000», «Por pagar −₡29,100» = lo que pide «Pagos de este mes» (Visa), ₡363,400 | fallan 2 y 3 (−₡30,000, ₡362,500) |
| t14-parte-completa | Visa termina con su parte justa (₡1,033) o con más (₡1,200): «Pagadas este mes ✓ −₡100,000», ₡362,500; c) avalancha con Visa al 10 % pagada entera (₡30,000 contra una parte de ₡8,000, control): en la quincena pesa su parte, ₡60,000 / ₡40,000 | pasa (control) |
| t15-terminas | «Terminás todo en unos {n} meses» 15 (X29), 15 (Préstamo sin pagar), 13 (marca y ₡0) y «Lo de más va a» Tarjeta BAC, Tarjeta BAC, Visa: sin cambio | pasa (control) |
| t17-idiomas | X29 y Préstamo sin pagar a 390 y 320, ES y EN, y 320 EN de noche: filas y números, dentro de la pantalla, montos en columna y en un renglón, «−» a 2 px del nombre, nada en español en inglés | falla solo por los números de 6t.7 |
| t16-centimos | 6t.7 punto 6, **DECIDIDO «Sí, menos de ₡1»** (Wilmer, 28 oct 17:18:31Z); corre con la pasada de siempre en modo `menos1`. Visa ₡30,000.40 (parte ₡31,000), pago ₡30,000 con intereses ₡0. `CENTIMOS=menos1` (sin nada; lo que recomienda Revisión): sin «¿Pagaste todo?», Visa queda en ₡0.40 y cuenta terminada: −₡85,000 / −₡14,000, ₡363,500. `CENTIMOS=como_hoy`: sale la pregunta (₡31,000, ₡30,000, «tenés ₡1,000 más»), «No» → «Faltan ₡1,000», −₡85,000 / −₡15,000, ₡362,500. En los dos modos, el mismo caso con saldo ₡30,000 justo: −₡85,000 / −₡14,000, ₡363,500 (6t.7 con el umbral aprobado) | menos1 falla; como_hoy: la parte de céntimos pasa, la del saldo justo falla |

Uso: `python v7703test.py [app]` corre t01 a t17 (t16 en modo `menos1`). `SOLO=t16 CENTIMOS=como_hoy` muestra lo que hacía la v7.70.2.

## Lecturas del spec (6t.7)

1. **«El recibo»** ya no existe (6t.1: desde la v7.57). Se lee como la hoja «Por día» (la cajita `#mnDay` de Tu plata), cuya primera fila es
   «Lo que te queda» (Revisión 3 la nombra junto a Hoy: «Hoy, el recibo y "Por día"»). Con el PRO esa cajita no sale y no se mira.
2. **«Como la ve la persona», la quincena:** la página no muestra «deudas de la primera mitad». Se lee «Sale» de cada mitad en la hoja de
   «Por quincena» y se le restan lo básico y el año (y el ahorro en la segunda), que son los de 6q: así salen ₡59,967 y ₡40,000.
3. **Una deuda en ₡0** que pagó «más que su parte» casi no existe: lo de más se guarda como interés y la parte sube con él (la parte es
   lo pagado). Para ver «pesa su parte» (Revisión 3 punto 2) hace falta una deuda con la parte menor que su saldo (t14 c).
4. **«Sí, era todo» y después ₡0:** la app no deja anotar otro pago regular en una deuda marcada este mes; el estado se escribe a mano
   (como en Revisión 3), y aparte se prueba el camino que sí existe («No» y después ₡0, t13 paso 3).
5. **Pagar dejando la deuda en ₡0** con la hoja de verdad pide escribir «Intereses incluidos» en ₡0 (la hoja propone el interés estimado,
   ₡33, y con eso Visa quedaría en ₡33). Es lo que hace quien paga el saldo que dice el banco.
6. **debtsDone** lo dice cada caso (`todas`): X29 sí (las tres pagadas, ₡99,967 ≥ D' − 0,5); los demás no.

## Cómo se probó la prueba (6t.7)

- **Con la v7.70.2** (`w7702c/app`, f296a9af): fallan t07, t08, t09, t10, t12, t13 y t17, cada uno por los números de 6t.7 (los
  `ok_control_*` pasan; t17 solo falla en filas, números y el recibo, no en lo de los anchos ni el idioma); pasan t11, t14 y t15. t16:
  menos1 falla (sale «¿Pagaste todo?»); como_hoy pasa la parte de céntimos y falla la del saldo justo (que es 6t.7). Sin errores de consola.
- **Con las copias de Revisión 3** (`variantes.py` sobre la v7.70.2, fuera del repo): **v2** («en la fila») pasa t07–t15 y t17; **v1** («solo
  en la suma») falla solo t09 (la quincena: «el −₡33 cae en la otra mitad»); **v3** (umbral < ₡1 solo en monthPayments) falla t16 menos1 por
  la pregunta («hacen falta los dos»); **v3 + payAsk con < ₡1** pasa t16 menos1; v2 pasa t16 como_hoy.
- **Mutantes de la copia v2:** la marca siempre, aunque falte menos de ₡1 (Revisión 3 punto 2) → falla t14 c; la fila sin la condición de
  `monthParts` (Revisión 3 punto 3) → falla t07.

- **Con la construcción** (`w7703/app` @ ac3e0d5, `homecoming-v7.70.3`, copiada aparte antes de correr; sin leer su código): pasan t01 a
  t15 y t17 (sin errores de consola) y t16 con menos1; t16 con como_hoy falla (la construcción ya trae el umbral de ₡1, que espera el sí de
  Wilmer). Tiempo: unos 250 s la corrida entera (t07–t17, unos 170 s).

## Lo que esta prueba no ve (6t.7)

iPhone y Safari, VoiceOver, el respaldo entre dos teléfonos (t13 paso 2 escribe el estado a mano), el modo «cubierto» de la bienvenida, las
compras a cuotas, Armá tu plan (Revisión 3: «no cambia», leído, no corrido), y el aparte del último mes del plan (R6 a, no es 6t.7).
