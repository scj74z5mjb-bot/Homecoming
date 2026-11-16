# v7.101: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.101`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

Esta versión pasa varias hojas de cajitas a titular y filas, como elegiste el 5 nov. Las cuentas son las mismas de la v7.100. Fotos de todas las hojas a 320: `cajitas-v7101/final/todo-320-dia.jpg`.

## Hojas con titular (las cuatro que elegiste primero)
- **Pagos de este mes** (Hoy › «Ver los pagos del mes»): «Por pagar» grande, y debajo «Pagaste» con la barra.
- **Qué podés mover** (Tu plata, cuando no alcanza): «No alcanza por» grande y el dibujo nuevo de las monedas. Fijate en el dibujo de noche.
- **Historial de pagos** (Progreso): «Pagaste en total», la barra partida y su leyenda, y las filas.
- **¿Cuál me conviene?** (Deudas): «Empezás por» y el nombre grande, con las dos rayas.

## Hojas con filas (ronda 2 y ronda 3)
- **El historial de una deuda** (tocá una deuda): igual que el Historial de pagos. En un préstamo, «Historial de pagos» va de título y «Pagaste en total» debajo del número.
- **Sus datos de una deuda**: filas en lugar de cajitas.
- **Por día** (Tu plata): el número grande y dos filas.
- **Siguiente paso** (Tu plata, el ahorro): filas, con más aire entre el título y el número.
- **Camino**, **Lo que te llega** y **Sus datos del gasto del año**: filas.
- **Otros** (PRO): «Lo gastado» arriba del número, sin caja.
- **El grupo del PRO**, **el álbum** y **la dona con una sola deuda**: quedan como en la v7.100.

## Para decidir
- **Encabezado del historial:** te dejé una tarjeta en el hilo. Hoy va solo en el préstamo, como dijiste. Tarjeta y cuotas lo tienen distinto.
- **Otros, opción 4:** no está. Su texto nuevo espera tu sí.
- **Un gasto del PRO** (tocá un gasto anotado) sigue con una cajita «Monto». Viene de la ronda que paraste y no lo elegiste en ninguna ronda. Si no te gusta, vuelve a como estaba.
- **₡1 de diferencia con céntimos:** si un pago tiene céntimos (por ejemplo ₡100.50), «Por pagar» de Pagos de este mes puede decir ₡1 menos que Tu plata. La hoja suma lo que muestran las filas, y cada fila se redondea. Sin céntimos cuadra siempre. Lo mismo pasa entre «Bajó la deuda» del Historial y «Cuánto del camino llevás» de Progreso; eso ya pasaba en la v7.100.

## Revisado
- Dos revisores aparte: Fable y el modelo grande. Informes en `revision/v7101-revisor-2026-11-05.md` y `revision/v7101-revisor2-2026-11-05.md`.
- La prueba nueva la escribió otro agente y falla con la v7.100. Unas 30 pruebas viejas se pusieron al día porque buscaban las cajitas (spec 6ba.6 decía que no se editaban; se editaron porque el diseño cambió).

## No comprobado en el iPhone
Todo lo probé en Chromium. Lo que más puede cambiar en el iPhone es la letra (SF Pro): una fila larga puede partirse en dos renglones.
