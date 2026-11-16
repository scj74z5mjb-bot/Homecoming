# v7.112: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.112`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

## Probá esto
1. **Ahorro sin monto (tu T).** Andá a Ajustes › Datos de ejemplo › «Tarjeta, préstamo y carro». En Progreso, abrí «¿Querés ahorrar? Acá te ayudo». Tiene que decir «Vas bien: ya apartás ₡60,000 al mes».
2. **Ahorro, pago apretado.** Con «Pago apretado», la misma hoja muestra un botón: «Este mes no alcanza para apartar», con «Mirá Tu plata» abajo. Tocarlo te lleva a Tu plata.
3. **Contanos.** En Ajustes, la última fila es «Contanos». Escribí algo y tocá WhatsApp **desde la app instalada**. Tiene que abrir WhatsApp con tu mensaje y una línea abajo, por ejemplo «Homecoming 7.112 · 440 × 956 · día».
4. **Progreso.** La flechita de «Historial de pagos ›» queda en la misma línea que las demás. La tarjeta del ahorro tiene una sola raya entre las filas, no dos.
5. **K046 (de la v7.111).** Todavía falta tu captura de la hoja con el teclado abierto.

## Revisado
- **Lista completa de pruebas:** 149 de 150 en verde. La roja es tourtest «chica»: con el teléfono acostado, el marco del recorrido en Deudas queda corrido 3 px. Viene del 1 oct y ya fallaba igual en la v7.111.
- **Comparación con la v7.111:** en 338 estados, la v7.112 muestra lo mismo, salvo lo aprobado.
- **Fable:** «se puede entregar».
- **Revisión (Opus xhigh):** aprobó el cambio de montos enormes (6bk.5).
- **Se arreglaron 3 errores viejos:**
  - un mínimo de 16 cifras pedía menos que el mínimo;
  - la flechita del historial no quedaba en la línea;
  - la tarjeta del ahorro tenía rayas dobles.

## No comprobado en el iPhone
- Todo se probó en Chromium, y algo en WebKit.
- No se probó que WhatsApp abra de verdad desde la app instalada.
