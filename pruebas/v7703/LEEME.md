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
