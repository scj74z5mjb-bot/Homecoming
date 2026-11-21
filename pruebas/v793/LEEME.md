# pruebas/v793 · el aviso del día 1 y el mes en «Toca pagar» (spec 6ak.2 y 6ak.3, v7.93)

`ak.py` es la prueba independiente de 6ak.4 para 6ak.2 y 6ak.3. La escribió un agente que no construyó la v7.93, desde el texto de 6ak.2, 6ak.3 y
6ak.4 (al día con el spec de 13c5f18f: los recorridos, y los 7 días de las otras tarjetas de 7f63ade9). 6ak.1 (lo pagado de más sale de «Lo que te queda»)
no se prueba aquí: lo prueba `pagodemas.py` (abajo). Los textos nuevos (k36_1, k36_n,
k36_see1, k36_seen, focus_body) están escritos en la prueba, copiados de la tabla del spec; no se leen de la app. De la app se usa lo que ya
existía en la v7.92 para llegar y leer: el estado en localStorage, `sample()` (los datos de ejemplo cargados como datos propios, `S.demo` en
false), las pestañas, `tab`, `S`, «Ya pagué» (`button[data-action=pay]`) para ubicar la tarjeta del pago, `.card.nudge`, las filas de Deudas
(`[data-action=dhist]`), «Revisar mi plan paso a paso» (`[data-action=wiz-open]`), «¿Cómo funciona esta pantalla?» (`[data-action=tour]`,
`#tourNext`), «Ver con datos de ejemplo» de la bienvenida y `#sheet`/`#sheetBody`.

```
cd pruebas
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
python v793/ak.py                      # la app de ../app
python v793/ak.py /ruta/a/otra/app     # otra carpeta (la v7.92: git worktree add /tmp/t793old 02062f67, y /tmp/t793old/app)
SOLO=varias,una,entendido python v793/ak.py
SOLO=excluidas,donde_no,escape,tarjetas,medidas,toca_pagar python v793/ak.py
FONTCONFIG_FILE=$PWD/letra-angosta.conf python v793/ak.py     # las medidas, con la otra letra
```

Relojes fijos (America/Costa_Rica): 1, 2, 15 y 30 nov y 1 dic de 2026 para el aviso; 2 nov y 21 oct para «Toca pagar». Para cambiar de día en
el mismo teléfono se cambia el reloj y se recarga (el localStorage queda). Datos: `sample()` de la app (Tarjeta BAC el 5, Préstamo del banco el
15, Carro el 20; pagos en agosto y setiembre, ninguno en octubre), con los pagos que cada caso agrega o quita. 390×844 salvo en `medidas` y en el
recorrido (320×568 también). Cada caso imprime un JSON con lo que falla (los `ok_*` que pasan solo se cuentan) y termina con un assert.
`ok_control_*` pasan con la v7.92 y con la v7.93 (prueban el montaje); los demás `ok_*` son lo nuevo y fallan con la v7.92. Los «no sale» se
piden junto con el «sí sale» del mismo montaje sin la condición: si no, pasarían solos con la v7.92, que no tiene aviso.

| Caso | Qué comprueba |
|---|---|
| `varias` | 1 nov, las tres deudas sin octubre: k36_n exacto (ES «Tarjeta BAC, Préstamo del banco y Carro», EN con «and» y «October»), botones «Ver las deudas» y «Entendido», el aviso arriba de la tarjeta del pago y con `.card.nudge`. El 2 nov y el 15 nov, sin cerrarlo, sigue («hasta que lo cerrás»). «Ver las deudas» lleva a Deudas, guarda `S.nudge.k36` = hoy, y en Hoy ya no está; el 30 nov tampoco. ES y EN. |
| `una` | Solo la Tarjeta BAC sin octubre: k36_1 exacto, botones «Ver la deuda» y «Entendido»; «Ver la deuda» abre la misma hoja (título y texto) que su fila en Deudas, guarda k36 y al cerrar la hoja el aviso no está; al recargar tampoco. ES y EN. |
| `entendido` | «Entendido» lo cierra y guarda k36 = 1 nov (en `S` y en localStorage); no vuelve al recargar ni el 2, 15 o 30 nov. El 1 dic, con noviembre sin anotar, vuelve con «noviembre» / «November» y las tres. El 1 dic con noviembre anotado en las tres: no sale. ES y EN. |
| `excluidas` | Sobre las tres sin octubre: una deuda nueva sin pagos, o con un pago solo el 1 nov, no sale; el préstamo con octubre anotado no sale; la tarjeta con un pago el 31 oct no sale; la tarjeta con pagos el 30 set y el 1 nov, sin octubre, sí; el carro con saldo ₡0.99 no sale, con ₡1 sí; la tarjeta con octubre solo en un pago «extra» sí sale (6ak.2 b: «sin extra»). Con octubre anotado en las tres (también con una deuda nueva): no sale. |
| `donde_no` | Mismo montaje que sale en Hoy: no sale con `S.demo`, ni en la bienvenida (`onboarded` false), ni después de «Ver con datos de ejemplo» de la bienvenida; no se ve en Armá tu plan (Deudas › «Revisar mi plan paso a paso») ni al recargar ahí; los recorridos (13c5f18f y 6l G), en 12 montajes: el de «¿Cómo funciona esta pantalla?» (390 y 320, con y sin reducir movimiento, terminado con «Listo» o con «Saltar» en el segundo paso) y el de Hoy que quedó a medias para retomarlo (`S.toured` false, `S.tourStep` {t:'today', i:0 o 2}, que sale solo al abrir). En ningún paso el aviso está en la página; al terminar no vuelve (a los 150, 600 y 1500 ms) y la página no salta: «Ya pagué» queda quieto (600 y 1500 ms, ±1 px) donde queda en Hoy sin el aviso (los mismos datos con octubre anotado, ±2 px), arriba de todo; terminar no es «Entendido» (k36 vacío); vuelve la próxima vez que se dibuja Hoy (Deudas y Hoy, o recargar), todavía sin k36. |
| `escape` | Nombres con HTML (`<b id=k36inj>`, `<i id=k36i>`, `<svg onload=__k36=1 id=k36svg>`) en k36_1 y en k36_n: el texto del aviso los muestra tal cual, en el aviso no hay ningún elemento con esos id y `window.__k36` no existe. Los nombres miden 40 caracteres o menos: la app ya los cortaba a 40 al cargar (v7.92). |
| `tarjetas` | La de copia (`bkAt` 1 set, sin agente de iPhone) y la de instalar (agente de iPhone/Safari, `bkAt` 25 oct): con octubre anotado salen (control); con octubre sin anotar sale el aviso y ellas no. Con `S.nudge` de ayer (inst y bk el 31 oct) el aviso sale igual: no espera los 7 días. Cerrado con «Entendido» el 1 nov, la de copia y la de instalar esperan 7 días desde ese día: no salen el 1 nov (al tocar y al recargar), el 2 ni el 7 nov; sí el 8 nov. |
| `medidas` | 320×568 y 440×956, día y noche, ES y EN, una y varias (16 montajes): sin desborde horizontal, el texto exacto, el aviso dentro de la pantalla y sin texto cortado, los dos botones dentro de la pantalla (también de alto) y sin cortar, color del texto distinto del fondo. |
| `toca_pagar` | 6ak.3, la línea de la tarjeta del pago de Hoy: el 2 nov «Toca pagar el 5 de noviembre.» / «Due on November 5th.»; el 21 oct (octubre sin anotar) «Toca pagar el 5 de octubre.» / «Due on October 5th.»; con la tarjeta anotada en noviembre, «… el 15 de noviembre.» / «November 15th»; una deuda el 22, «November 22nd»; una deuda el 31, en noviembre «el 30 de noviembre» / «November 30th» (`dueThisMonth`). Control: las filas de Deudas siguen sin el mes («Solo cambia la tarjeta de Hoy»). |

## Medido el 3 nov (con el spec de 13c5f18f)

Las dos letras: la del contenedor (Inter) y `FONTCONFIG_FILE=$PWD/letra-angosta.conf` (Liberation Sans); dan lo mismo en todas las corridas.
Se cuentan las nuevas (`ok_*` sin `control_`) que fallan, de las que hay. Los controles pasan en todas las corridas y no hay errores de consola.
La punta de la rama es da16314f. 3e0130d1, dea7a589 y 14309aec se corrieron solo con `donde_no` y `tarjetas`, que son los casos que cambiaron
después (los demás pasaban con 3e0130d1 el 2 nov y con 14309aec el 3 nov). da16314f, entera con las dos letras.

| Caso | v7.92 (02062f67) | 3e0130d1 | dea7a589 | 14309aec | da16314f | controles |
|---|---|---|---|---|---|---|
| `varias` | FALLAN 22 de 22 (no hay aviso) | pasa | — | pasa | pasa | 4 |
| `una` | FALLAN 16 de 16 | pasa | — | pasa | pasa | 2 |
| `entendido` | FALLAN 20 de 20 | pasa | — | pasa | pasa | 2 |
| `excluidas` | FALLAN 11 de 11 | pasa | — | pasa | pasa | 10 |
| `donde_no` | FALLAN 78 de 78 (los «no sale» se piden con el «sí sale») | FALLAN 24 (en los 8 del botón: el aviso sigue en la página durante el recorrido, vuelve al terminar y la página salta) | pasa (ya no volvía a dibujar Hoy al terminar, como pide 13c5f18f) | FALLAN 16 (en los 8 del botón: al terminar vuelve y «Ya pagué» baja 245 px a 390, 253 px a 320; el retomado ya pasaba) | pasa | 28 |
| `escape` | FALLAN 6 de 6 | pasa | — | pasa | pasa | 0 |
| `tarjetas` | FALLAN 15 de 15 (la de copia y la de instalar salen, sin aviso) | FALLAN 8 (cerrado el 1 nov, las dos salen el 1, 2 y 7 nov) | pasa | pasa | pasa | 3 |
| `medidas` | FALLAN 64 de 64 | pasa | — | pasa | pasa | 32 |
| `toca_pagar` | FALLAN 10 de 10 («Toca pagar el 5.», «Due on the 5th.») | pasa | — | pasa | pasa | 12 |

## Mutantes (para ver que cada caso puede fallar con el error que busca)

Copias de la app de la v7.93 (3e0130d1, 2 nov) en el scratchpad, con un cambio cada una (no se suben). Resultado del caso que tiene que fallar.
Las comprobaciones de los recorridos y de los 7 días, agregadas el 3 nov, se vieron fallar con 3e0130d1 y 14309aec (tabla de arriba):

| Mutante | Caso | Resultado |
|---|---|---|
| sin `esc()` en el aviso | `escape` | FALLA (texto e inyectado en una y varias; en varias, también se ejecuta el `onload`) |
| sin `S.demo` en la condición | `donde_no` | FALLA (`con_demo_no_sale`, `ejemplo_de_la_bienvenida_no_sale`) |
| sin `wiz` en la condición | `donde_no` | pasa: Armá tu plan ya tapa Hoy (el texto no está en `innerText`); la prueba no distingue esa parte de la condición |
| sin la regla (c) (pago antes del mes) | `excluidas` | FALLA (las dos deudas nuevas) |
| saldo `> 0` en vez de ₡1 o más | `excluidas` | pasa: la app ya lee ₡0.99 como 0 al cargar (v7.92), así que un saldo entre 0 y 1 no llega a la regla por el localStorage |
| el pago «extra» cuenta como anotado | `excluidas` | FALLA (`tarjeta_octubre_solo_extra`) |
| las otras tarjetas no se esconden | `tarjetas` | FALLA (copia e instalar) |
| «Ver las deudas» no cierra el aviso | `varias` | FALLA (ES y EN) |
| cerrado una vez, no vuelve nunca | `entendido` | FALLA (el 1 dic) |
| «Entendido» no guarda la fecha | `entendido` | FALLA |
| EN «Due on the {date}.» | `toca_pagar` | FALLA (las cinco en EN) |

## Lo que no se pudo comprobar o se comprobó de otra forma

- 6ak.1 lo prueba `pagodemas.py`, no esta prueba.
- Los recorridos: el de «¿Cómo funciona esta pantalla?» y el de Hoy retomado (`S.toured` false y `S.tourStep` escritos en el estado, como los
  deja un recorrido a medias). El que sale solo la primera vez, después de la bienvenida, no se pudo armar con un aviso: después de la
  bienvenida no hay pagos de meses anteriores. «La página no salta» se mide con «Ya pagué» de Chromium (sin el gesto ni la letra del iPhone);
  durante el recorrido la página se mueve por los pasos, así que se compara con Hoy sin el aviso y no con la posición del último paso.
- Armá tu plan: se comprueba que el texto no está en `innerText` (no se ve). El mutante sin `wiz` pasa igual (ver arriba).
- Saldo menor que ₡1: ₡0.99 se lee como 0 al cargar desde la v7.92; la regla (a) no se pudo probar sola por el localStorage.
- Que `S.nudge.k36` no viaja por el respaldo ni entra al restaurar un archivo no se prueba aquí.
- 320×568: el spec avisa que «Ya pagué» puede quedar debajo de la primera pantalla ese mes; no se mide.
- Lo de EN con tres nombres sigue `list_and` de la v7.92: «Tarjeta BAC, Préstamo del banco and Carro», sin coma antes de «and». El spec no da el
  ejemplo en inglés.
- El 31 en noviembre («el 30 de noviembre», «November 30th») sale de la lectura de `dueThisMonth` en el spec; pasa con la v7.93.
- No comprobado en iPhone ni con la letra de Apple.

## pagodemas.py: lo pagado de más sale de «Lo que te queda» (spec 6ak.1, v7.93)

`pagodemas.py` es la prueba independiente de 6ak.4 para 6ak.1 (K039 A). La escribió un agente que no construyó la v7.93, desde el texto de
6ak.1 y 6ak.4 (con 6t.1, 6y.1 y 6q.2 N6/N8 de contexto) y la técnica de la Revisión xhigh del 2 nov
(`/mnt/project-files/revision/k039-6ak1-revision-2026-11-02.md` y sus sondas). Lo esperado sale del spec, no del código. De la app se usa lo
que ya existía en la v7.92 para llegar (estado en localStorage, `S`, `tab`, `render`, «Ya pagué» de Hoy) y para leer: «Tu mes» (`#payOrder`,
`#mnTot`), Hoy (`#untilCard`, la tarjeta del pago), las cajitas y la hoja de la quincena del PRO (`#pfQ1`, `#pfQ2`, `#pfQB1`, `#pfQB2`) y, como
la sonda de Revisión, `monthPayments()` (los campos `plan`, `amount`, `paid`, `all`, `rest` que nombra el spec), `dueThisMonth` y `d1State`.
Lo pagado a cada deuda este mes (`paidR`) lo calcula la prueba desde los pagos que ella misma escribe.

```
cd pruebas
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
python v793/pagodemas.py                       # la app de ../app
python v793/pagodemas.py /ruta/a/otra/app      # otra carpeta (la v7.92: git worktree add /tmp/claude-0/t793pm 02062f67)
SOLO=ej25,ej40,todo,quincena,cubierto,azar python v793/pagodemas.py
FONTCONFIG_FILE=$PWD/letra-angosta.conf python v793/pagodemas.py
```

La copia de la v7.92 para los controles de «no cambia» sale de `git archive 02062f67 app` (o `V792=<carpeta>`). Reloj fijo: 10 nov 2026,
10:00 (Costa Rica); el caso `azar` usa además el 3, 20 y 30 nov. Ejemplo del spec: ₡1,000,000, lo básico ₡400,000, gastos del año ₡28,708 (uno
de ₡344,496), sin ahorro, pago al mes ₡30,000 (Tarjeta A ₡10,000 el 5, Tarjeta B ₡20,000 el 20, al 24 %), día de pago 24. Cada caso imprime un
JSON con lo que falla y termina con assert. `ok_control_*` pasan con la v7.92 y la v7.93; los demás `ok_*` son lo nuevo y fallan con la v7.92.

| Caso | Qué comprueba |
|---|---|
| `ej25` | «Ya pagué» ₡25,000 a la Tarjeta A: «Pagado ✓ −₡25,000» (con ✓) y «Por pagar −₡20,000»; «Lo que te queda» ₡526,292; Hoy «Hasta tu día de pago» ₡526,292. ES a 390 y EN a 320. Controles: antes «Por pagar −₡30,000» y ₡541,292; el pago quedó anotado; partes del plan 10,000 y 20,000; la lista «Pagos de este mes» igual que la v7.92 con el mismo pago. |
| `ej40` | ₡40,000: «Pagado ✓ −₡40,000» y «Por pagar −₡20,000» (la v7.92: «Pagadas 1 de 2 −₡30,000»); ₡511,292; Hoy igual. |
| `todo` | Las dos pagadas, una de más (A ₡25,000 + B lo que propone = ₡45,000; A lo que propone + B ₡50,000 = ₡60,000): «Pagadas este mes ✓ −{total}», «Lo que te queda» = 1,000,000 − 400,000 − total − 28,708, y la tarjeta de Hoy «{total} en total» cuadra con «Hasta tu día de pago». |
| `quincena` | PRO, «Por quincena» con ₡500,000 del 1 al 15. Deudas de cada caja = Sale − lo básico de la mitad − gastos del año de la mitad: con ₡25,000 a A, 25,000 y 20,000; con ₡40,000, 40,000 y 20,000; con B ₡50,000, 10,000 y 50,000; cajitas y «Lo que te queda» de 6ak.1. Controles: sin pagos 10,000 y 20,000; A con la marca «Sí, era todo» (₡6,000, escrito en el estado: la hoja no pregunta con un pago que es todo intereses) 6,000 y 20,000; las cajitas suman «Lo que te queda». |
| `cubierto` | Pago de la bienvenida ₡15,000 (`pre`, sin deuda), Tarjeta A mínimo ₡10,000 el 20, pago al mes ₡10,000. Un pago de ₡12,000 a la A (estaba en `cov`): «Lo que te queda» ₡544,292 (D = 27,000) en Tu plata y Hoy. Controles: sin ese pago, modo «cubierto» con A en `cov`, ₡556,292; con ₡5,000, D = 25,000 («Pagado ✓ −₡20,000», «Por pagar −₡5,000»). |
| `azar` | 240 estados (semilla 793): pagos de más, a medias, con marca, «extra», del mes pasado, deudas quitadas, pagos de la bienvenida, cuotas, deudas terminadas; PRO en ~35 %. Las filas «Tus deudas» suman D de 6ak.1 (±₡1); «Lo que te queda» = 600,000 − D (±₡1); «Por pagar» = Σ round(amount) de las filas sin pagar (±₡1, N1 de la Revisión; cuántos no son exactos se imprime en `por_pagar_exacto`); la cajita «Primera» = a1 − ⌊lo básico ÷ 2⌋ − dA. Controles: Hoy = «Tu mes»; las cajitas suman; sin pagos de más, D igual y «Tu mes», Hoy y las cajitas iguales a la v7.92 (sin el mes de «Toca pagar», que es 6ak.3); 24 estados recargados dan lo mismo. |

Medido el 2 nov:

| Caso | v7.93 (db3ea478) | v7.92 (02062f67) | mutante C1 (proQuin con `plan`) |
|---|---|---|---|
| `ej25` | pasa | falla 6 de 6 (la v7.92: «Por pagar −₡5,000», ₡541,292) | — |
| `ej40` | pasa | falla 6 de 6 («Pagadas 1 de 2 −₡30,000», ₡541,292) | — |
| `todo` | pasa | falla 6 de 6 («Pagadas este mes ✓ −₡30,000», ₡541,292 con «₡45,000 en total») | — |
| `quincena` | pasa | falla 9 de 9 (10,000 y 20,000 siempre) | falla 4 (25,000 → 10,000 en la primera caja; la segunda 35,000) |
| `cubierto` | pasa | falla 3 de 3 (₡546,292, «Pagadas este mes ✓ −₡25,000») | — |
| `azar` | pasa (158 estados con pagos de más, 82 sin; «Por pagar» a ₡1 de lo que falta en 6) | falla las 4 (filas ≠ D en 152, «Por pagar» ≠ lo que falta en 98, cajita en 38) | — |

En las dos versiones los controles pasan y no hay errores de consola. Las dos letras (la del contenedor y `letra-angosta.conf`) dan lo mismo.
El mutante C1 es una copia de la v7.93 con `proQuin` sumando `plan` en vez de máx(plan, lo pagado) (solo para ver fallar la prueba; no se sube).

**No comprobado:** iPhone; noche (esta prueba no mide colores ni anchos).
