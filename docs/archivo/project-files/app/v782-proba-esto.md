# v7.82 · probá esto (8 minutos)

Lo que cambia: Progreso trae «Tu lista» y el ahorro. Tu plata queda más corta. Hoy cambia una cajita. Los stickers quedan detrás de una fila.

**Antes de empezar:** cerrá la app del todo y abrila otra vez para que baje la versión nueva. Si ves la versión anterior, cerrala y abrila otra vez.

## 1. «Tu lista» en Progreso
1. Andá a Progreso. Entre el tarrito y «Tus logros» está la tarjeta «Tu lista».
2. Cada deuda lleva su número, su nombre y debajo «en …» y el mes en que se va. La primera dice «La próxima».
3. Las deudas van de la que termina antes a la que termina después (cuenta regresiva).
4. El mes de la última es el mismo de «Terminás» en Armá tu plan.
5. Anotá un «Ya pagué». Los meses de «Tu lista» no cambian.
6. Cuando pagués una deuda entera, sale arriba como pastilla tachada y el contador dice «Ya se fue 1 de {total}».

## 2. Hoy: «Se va primero»
1. En Hoy, la cuarta cajita dice «Se va primero», con el mes y el año en grande y el nombre debajo.
2. Es la misma deuda y el mismo mes que «La próxima» de «Tu lista».
3. Al tocarla vas a Progreso.

## 3. El ahorro pasa a Progreso
1. En Tu plata, el ahorro de emergencia muestra el saldo, «Agregué» y «Usé». Debajo hay una fila nueva, «Cómo va tu ahorro ›».
2. Tocala. Te lleva a la tarjeta del ahorro en Progreso, con la barra de 1, 2 y 3 meses, «Siguiente paso» y «Entradas y salidas».
3. Los montos son los mismos de antes.

## 4. Gastos del año
1. En Tu plata, los gastos del año ahora están detrás de «Ver los {n} gastos del año ›».
2. Tocala. Entra una pantalla con la lista. Tocá un gasto: se abre su hoja encima, y «‹ Atrás» te devuelve a la lista.

## 5. «Tus logros»
1. En Progreso, la tira de stickers se cambió por la fila «Tus logros · {n} de 26 ›». Al tocarla, abre el álbum.
2. Si ganás un logro estando en Progreso, sale el aviso «Logro nuevo».
3. Recorrido: en Progreso, el paso que ilumina «Tus logros» ahora dice «Tocá para abrir tu álbum y ver cómo se gana cada sticker.»

## 6. Arreglo que venía de antes
- Ajustes › Más: bajala hasta el fondo. Si la pantalla se vuelve a dibujar, ya no sube unos 36 px.

Lo que ya sé:
- No comprobado en iPhone: todo se midió en Chromium. En especial, cómo se ven «Tu lista» y la cajita «Se va primero» con la letra del iPhone.
- Con dos deudas que terminan el mismo mes, el orden es el del plan, igual que en Armá tu plan.
- Puede pasar que una fecha se adelante 1 o 2 meses cuando un pago no cubre el interés y la póliza. Viene de la v7.61 y queda para después de la beta (Revisión, N1).

---
Para el registro (no hace falta leerlo):
- Rama proto/v782-app. Spec 6w (6w.1 a 6w.12). Tus tarjetas: 30 oct 15:15Z (A, A, A). Tu «seguí» de la v7.81.1: 15:40Z.
- Revisiones:
  - revisor 1 (esfuerzo alto, él dijo «alto»), 14:13–14:30Z;
  - revisor 2, otro modelo (esfuerzo alto, él dijo «alto»), 14:13–14:23Z: encontró 3 errores reales;
  - revisor del último tramo (esfuerzo alto, él dijo «alto»), 15:50–16:05Z;
  - Revisión de la fecha quieta (xhigh), 16:08Z: aprobó, con dos arreglos de empate (C1, C2) ya puestos.
- Pruebas nuevas: v782test (otro agente, 564 comprobaciones), v782/fechaquieta (otro agente, 112), v782/aviso_logro. Las tres fallan con la versión anterior.
