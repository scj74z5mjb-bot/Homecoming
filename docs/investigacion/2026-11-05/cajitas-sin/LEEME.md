# Hojas sin cajitas: dos versiones de cada una (5 nov 2026)

Lo pidió Wil el 5 nov a las 06:47:34Z. Quiere dos versiones sin cajitas de Pagos de este mes, Qué podés mover, Historial de pagos y ¿Cuál me conviene?. Si no lo convencen, se quedan como las hizo App en proto/v7101 (2e4776a5, spec 6ba).

Son solo maquetas. `mock.js` redefine las cuatro hojas sobre una copia de la app de proto/v7101. No hay texto nuevo: todo usa claves que ya existen. `fotos.py` saca las fotos a 440×956 (2x), de día y de noche, con los datos de ejemplo. Para Qué podés mover sube lo básico hasta que no alcance por ₡383,708, como en las fotos de App.

- Pagos de este mes. V1: «Por pagar» como titular, con «Pagaste» y una barra debajo. V2: como un recibo, con «Pagaste» y «Por pagar» al pie de la lista y una raya gruesa encima.
- Qué podés mover. V1: «No alcanza por» como titular, con el número grande. V2: el número en una fila, igual que la fila de Tu plata que abre la hoja.
- Historial. V1: «Pagaste en total» como titular y el resto en filas. V2: el titular y una barra partida en lo que bajó la deuda (índigo) y los intereses y pólizas (albaricoque), con la leyenda al lado.
- ¿Cuál me conviene?. V1: «Empezás por» y el nombre grande. V2: la frase «Tu plan empieza por {name}.» de antes y las dos explicaciones separadas por una raya.

Opinión de un revisor sin contexto (Fable): Pagos V2, Mover V1, Historial V2, Cuál V2. Regla que propone: el celeste solo marca algo que se toca o que está elegido. Esa regla choca con 6m.2 c (las cajitas celestes de las hojas solo muestran).

Sin comprobar: no se probó en el iPhone, ni a 320 o 360, ni con nombres largos.

## Lo que eligió Wil (5 nov, 07:02:39Z)
- Pagos de este mes: versión 1.
- Qué podés mover: versión 1. Pidió revisar la ilustración. Fable sin contexto: «se ve bien… no le cambiaría nada».
- Historial: versión 2.
- ¿Cuál me conviene?: versión 1 con las rayas de la versión 2. En `mock.js` es `MV=3`; la foto es `why-v1-con-rayas.jpg`.
- Para que quede igual en toda la app, falta decidir: el grupo del PRO, el álbum y el historial de una deuda (shHist), que tiene las mismas cuatro cajitas 2×2 que Historial.

## Ronda 2 (Wil 5 nov 07:16:17Z: «vamos cambiando las que me dijiste del 1 al 4 y revisá si hay que cambiar algo más»)
- Aprobadas: (1) historial de una deuda igual que Historial V2 (`shHist` en mock.js); (2) grupo del PRO y (3) álbum como antes de la v7.101; (4) Por día con «Redondeado / ₡1,300 por día» grande y dos filas.
- «Tal cual» (dona, Por día y Otros como App), salvo que los skills o Fable digan otra cosa. Fable sin contexto: dona con una deuda → A, la de antes («la cajita repite el mismo número»); Otros → «Lo gastado» arriba del número, sin caja (`window.HERO`).
- Propuestas de la revisión (falta el sí de Wil): con `window.FILAS`, las cajitas que solo se leen pasan a filas (Siguiente paso, Cuánto del camino llevás, Sus datos del gasto del año, Lo que te llega, Sus datos de una deuda). Las cajitas que se tocan (button) se quedan. Fotos en `ronda2/mas-hojas-*.jpg`.
- Para después: en las pestañas, la cuadrícula 2×2 de Hoy, las dos de Tu plata y las tarjetas dentro de tarjetas (Gastos del año, Ahorro). Wil dijo el 3 nov que las cajas dentro de tarjetas se quedan.
- Dibujo nuevo de «Qué podés mover» (Weave, 2 corridas, 20 créditos): sobres (tres sobres, una moneda pasa de uno a otro) y monedas (de la pila alta a la baja). Recortados a 1200×900 con fondo transparente (`ronda2/*_1200.png`). Falta: la elección de Wil y la versión de noche.

## Ronda 3 (Wil 5 nov 07:33:37Z)
- Por día: aprobado.
- Préstamo, encabezado del historial: 4 variantes (`window.HV`). Fable recomienda la 3 (título, número y «Pagaste en total» debajo) y dice que centrar no ayuda.
- Otros: 4 variantes (`window.OV`). Fable recomienda la 4 (barra y «de ₡X» del total del período). Texto nuevo propuesto: «de {amount} que gastaste en total» + «Hasta tu día de pago». Falta el sí de Wil y el inglés.
- Cinco hojas con cajitas o con filas: Wil se inclina por las cajitas. Fable, a ciegas en pares A/B con el orden mezclado, eligió filas en las cinco (`ronda3/par-*.jpg`; A son filas en Siguiente paso, Gasto del año y Sus datos; B en Camino y Lo que te llega). Espera a Wil.

## Decidido (Wil 5 nov 07:41:27Z)
- Las cinco hojas van con filas (`window.FILAS`).
- Préstamo: encabezado 3 (`window.HV=3`).
- Otros: la 4. El texto nuevo espera el sí de Wil.
- «¿Se ve muy tallado?» (Siguiente paso): medido, hay 6 px entre el título y el número (`shSavNext` pone `margin-top:4px` en línea) y casi nada entre el número y la primera fila. Fable: la 1 se ve apretada; la 2 es la mejor (14 px arriba, 16 px abajo); soltar las letras (3) no aporta. Para App: `.big` justo después del `h3` de una hoja lleva 14 px arriba y 16 px abajo. Fable sugiere bajar el chanchito un par de píxeles. Foto: `ronda3/siguiente-paso-3-espacios.jpg`.

## Tallado (Wil 5 nov 16:24:38Z: «La 2 me gusta y si revisa todo lo que se vea tallado»)

Medí el aire con la tinta de la captura, no con las cajas de los elementos (`tallado/tinta.py`, 440×956, dsf 2). La norma es la del spec 6m.2: 12 px entre rótulo y número.

| Lugar | Antes | Después |
|---|---|---|
| Hoy: rótulo → ₡140,000 → Tarjeta | 12,0 / 11,8 | igual |
| Deudas: Debés en total | 19,0 | igual |
| Deudas, tarjeta: nombre → monto → «toca pagar» | 10,9 / 11,4 | igual |
| Progreso: 56 h → horas a casa | 14,3 | igual |
| Progreso: Ahorro de emergencia | 13,0 | igual |
| **Siguiente paso: título → número** | **6,4** | 14,4 (versión 2, aprobada) |
| Siguiente paso: número → primera fila | 22,8 | 34,8 (versión 2) |
| Maqueta Pagos: «Por pagar» → número → «Pagaste» | 9,0 / 10,3 | 12,0 / 12,3 |
| Maqueta Préstamo (opción 3) | 10,5 / 11,8 | igual |
| Maqueta Por día | 12,5 | igual |

- Lo único apretado de verdad era Siguiente paso. La versión 2 lo arregla.
- El número grande sin cajita de las maquetas (Pagos y las hojas con el mismo patrón) quedaba 2–3 px corto. Se sube a 12 px solo cuando hay rótulo arriba.
- Préstamo se probó con y sin el arreglo. La revisión a ciegas prefirió el de antes («ninguno apretado»), así que queda igual.
- Revisión a ciegas (otro modelo, sin contexto, orden cambiado en un par): Pagos, el de después; «el izquierdo se ve un poco apretado». Préstamo, el de antes por poco.
- CSS para App: `tallado/tallado-arreglo.css`. Las clases `.mx-*` son de la maqueta; App las cambia por las suyas.

## Otros: texto aprobado (Wil 5 nov 17:52:09Z, «si dale»)

- ES: «de {amount} que gastaste en total», con «Hasta tu día de pago» debajo (eb_until, ya existe).
- EN: «of {amount} you spent in total», with «Until payday» below (eb_until). Aprobado por Wil en tarjeta, 5 nov 18:41:24Z.
- Clave nueva sugerida: bg_de_total. bg_de («de {amount}» / «of {amount}») sigue igual para donde ya se usa.
