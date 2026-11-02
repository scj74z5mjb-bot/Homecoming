# pruebas/v793 · el aviso del día 1 y el mes en «Toca pagar» (spec 6ak.2 y 6ak.3, v7.93)

`ak.py` es la prueba independiente de 6ak.4 para 6ak.2 y 6ak.3. La escribió un agente que no construyó la v7.93, desde el texto de 6ak.2, 6ak.3 y
6ak.4. 6ak.1 (lo pagado de más sale de «Lo que te queda») todavía no está construido y no se prueba aquí. Los textos nuevos (k36_1, k36_n,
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
el mismo teléfono se cambia el reloj y se recarga (el localStorage queda). Datos: `sample()` de la app (Tarjeta BAC el 5, Préstamo Popular el
15, Carro el 20; pagos en agosto y setiembre, ninguno en octubre), con los pagos que cada caso agrega o quita. 390×844 salvo en `medidas` y en el
recorrido (320×568 también). Cada caso imprime un JSON con lo que falla (los `ok_*` que pasan solo se cuentan) y termina con un assert.
`ok_control_*` pasan con la v7.92 y con la v7.93 (prueban el montaje); los demás `ok_*` son lo nuevo y fallan con la v7.92. Los «no sale» se
piden junto con el «sí sale» del mismo montaje sin la condición: si no, pasarían solos con la v7.92, que no tiene aviso.

| Caso | Qué comprueba |
|---|---|
| `varias` | 1 nov, las tres deudas sin octubre: k36_n exacto (ES «Tarjeta BAC, Préstamo Popular y Carro», EN con «and» y «October»), botones «Ver las deudas» y «Entendido», el aviso arriba de la tarjeta del pago y con `.card.nudge`. El 2 nov y el 15 nov, sin cerrarlo, sigue («hasta que lo cerrás»). «Ver las deudas» lleva a Deudas, guarda `S.nudge.k36` = hoy, y en Hoy ya no está; el 30 nov tampoco. ES y EN. |
| `una` | Solo la Tarjeta BAC sin octubre: k36_1 exacto, botones «Ver la deuda» y «Entendido»; «Ver la deuda» abre la misma hoja (título y texto) que su fila en Deudas, guarda k36 y al cerrar la hoja el aviso no está; al recargar tampoco. ES y EN. |
| `entendido` | «Entendido» lo cierra y guarda k36 = 1 nov (en `S` y en localStorage); no vuelve al recargar ni el 2, 15 o 30 nov. El 1 dic, con noviembre sin anotar, vuelve con «noviembre» / «November» y las tres. El 1 dic con noviembre anotado en las tres: no sale. ES y EN. |
| `excluidas` | Sobre las tres sin octubre: una deuda nueva sin pagos, o con un pago solo el 1 nov, no sale; el préstamo con octubre anotado no sale; la tarjeta con un pago el 31 oct no sale; la tarjeta con pagos el 30 set y el 1 nov, sin octubre, sí; el carro con saldo ₡0.99 no sale, con ₡1 sí; la tarjeta con octubre solo en un pago «extra» sí sale (6ak.2 b: «sin extra»). Con octubre anotado en las tres (también con una deuda nueva): no sale. |
| `donde_no` | Mismo montaje que sale en Hoy: no sale con `S.demo`, ni en la bienvenida (`onboarded` false), ni después de «Ver con datos de ejemplo» de la bienvenida; no se ve en Armá tu plan (Deudas › «Revisar mi plan paso a paso») ni al recargar ahí; con el recorrido de Hoy abierto por «¿Cómo funciona esta pantalla?» no queda a la vista en ningún paso (±4 px), a 390 y 320, y al terminar el recorrido se ve. |
| `escape` | Nombres con HTML (`<b id=k36inj>`, `<i id=k36i>`, `<svg onload=__k36=1 id=k36svg>`) en k36_1 y en k36_n: el texto del aviso los muestra tal cual, en el aviso no hay ningún elemento con esos id y `window.__k36` no existe. Los nombres miden 40 caracteres o menos: la app ya los cortaba a 40 al cargar (v7.92). |
| `tarjetas` | La de copia (`bkAt` 1 set, sin agente de iPhone) y la de instalar (agente de iPhone/Safari, `bkAt` 25 oct): con octubre anotado salen (control); con octubre sin anotar sale el aviso y ellas no. Con `S.nudge` de ayer (inst y bk el 31 oct) el aviso sale igual: no espera los 7 días. Lo que pasa con esas tarjetas después de «Entendido» va en `info_` (el spec no lo dice). |
| `medidas` | 320×568 y 440×956, día y noche, ES y EN, una y varias (16 montajes): sin desborde horizontal, el texto exacto, el aviso dentro de la pantalla y sin texto cortado, los dos botones dentro de la pantalla (también de alto) y sin cortar, color del texto distinto del fondo. |
| `toca_pagar` | 6ak.3, la línea de la tarjeta del pago de Hoy: el 2 nov «Toca pagar el 5 de noviembre.» / «Due on November 5th.»; el 21 oct (octubre sin anotar) «Toca pagar el 5 de octubre.» / «Due on October 5th.»; con la tarjeta anotada en noviembre, «… el 15 de noviembre.» / «November 15th»; una deuda el 22, «November 22nd»; una deuda el 31, en noviembre «el 30 de noviembre» / «November 30th» (`dueThisMonth`). Control: las filas de Deudas siguen sin el mes («Solo cambia la tarjeta de Hoy»). |

## Medido el 2 nov

Las dos letras: la del contenedor (Inter) y `FONTCONFIG_FILE=$PWD/letra-angosta.conf` (Liberation Sans).

Las nuevas (`ok_*` sin `control_`) que fallan, de las que hay; los controles pasan en las cuatro corridas y no hay errores de consola.
Con las dos letras sale lo mismo.

| Caso | v7.92 (02062f67) | v7.93 (3e0130d1) | controles |
|---|---|---|---|
| `varias` | FALLAN 22 de 22 (no hay aviso) | pasa | 4 |
| `una` | FALLAN 16 de 16 | pasa | 2 |
| `entendido` | FALLAN 20 de 20 | pasa | 2 |
| `excluidas` | FALLAN 11 de 11 | pasa | 10 |
| `donde_no` | FALLAN 10 de 10 (los «no sale» se piden con el «sí sale») | pasa | 6 |
| `escape` | FALLAN 6 de 6 | pasa | 0 |
| `tarjetas` | FALLAN 5 de 5 (la de copia y la de instalar salen, sin aviso) | pasa | 3 |
| `medidas` | FALLAN 64 de 64 | pasa | 32 |
| `toca_pagar` | FALLAN 10 de 10 («Toca pagar el 5.», «Due on the 5th.») | pasa | 12 |

## Mutantes (para ver que cada caso puede fallar con el error que busca)

Copias de la app de la v7.93 en el scratchpad, con un cambio cada una (no se suben). Resultado del caso que tiene que fallar:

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

- 6ak.1 no se prueba (no está construido).
- El recorrido: la app esconde el aviso cuando el recorrido de Hoy sale solo al entrar (`!S.toured` con `S.tourStep`); con el recorrido abierto
  por «¿Cómo funciona esta pantalla?» el aviso queda en la página, fuera de la vista. La prueba comprueba lo que se ve (en ningún paso queda a
  la vista, ±4 px) y no que no esté en la página. El recorrido que sale solo después de la bienvenida no se pudo armar con un aviso: después
  de la bienvenida no hay pagos de meses anteriores.
- Armá tu plan: se comprueba que el texto no está en `innerText` (no se ve). El mutante sin `wiz` pasa igual (ver arriba).
- Saldo menor que ₡1: ₡0.99 se lee como 0 al cargar desde la v7.92; la regla (a) no se pudo probar sola por el localStorage.
- Después de «Entendido», las tarjetas de copia y de instalar vuelven a salir el mismo día (`info_tarjetas_*`). El spec no dice qué pasa
  entonces («Mientras sale, esas otras no salen»).
- Que `S.nudge.k36` no viaja por el respaldo ni entra al restaurar un archivo no se prueba aquí.
- 320×568: el spec avisa que «Ya pagué» puede quedar debajo de la primera pantalla ese mes; no se mide.
- Lo de EN con tres nombres sigue `list_and` de la v7.92: «Tarjeta BAC, Préstamo Popular and Carro», sin coma antes de «and». El spec no da el
  ejemplo en inglés.
- El 31 en noviembre («el 30 de noviembre», «November 30th») sale de la lectura de `dueThisMonth` en el spec; pasa con la v7.93.
- No comprobado en iPhone ni con la letra de Apple.
