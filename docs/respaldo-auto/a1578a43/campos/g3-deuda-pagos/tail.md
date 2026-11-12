
## Cómo llegué aquí
- Leí R8.md, R3.md y el informe de g1 para no repetir. Después leí `num`, `field`, `shPay`/`payConfirm`, `shExtra`/`extraConfirm`, `shDebt`/`debtSave`, `okDate`, `undo-pay`, `ACH` y `okShared`, en un volcado sin la línea WEBP.
- Probé las 47 cargas (más 5 de día y 5000 letras en el nombre) en 15 campos, con tres formas de escribir: unas 2.100 corridas. Después de cada una revisé la pantalla (NaN, Infinity, ∞, null, `[object`, ancho) en Hoy, Deudas, Progreso y Tu plata, el estado, `localStorage`, los stickers y la consola. Lo que salió raro lo repetí en recorridos enteros por la interfaz (Hoy → «Ya pagué», Deudas → hoja → «Cambiar»), con recarga y a 320 px.
- Para la matriz abrí las hojas llamando `shPay`/`shExtra`/`shDebt` por JS (es lo mismo que hace el botón). A1, A2 y A3 los repetí tocando los botones reales.
- Pesé más lo que cambia números o logros sin avisar y lo que no se puede deshacer (regla 10 y §6h). Por eso A1 es alta: la reproduje entera y termina en una deuda perdida.
- Dudas: A1 necesita un número de más de 300 cifras. Es raro a mano, pero posible pegando. La gravedad viene de que Deshacer no lo repara, no de lo probable que sea. En A2 no sé si Wilmer quiere que un pago parcial marque «pagado ✓» (hoy cualquier pago lo hace); lo marco porque el caso extremo es ₡0. La subida real al respaldo no la probé: solo que `okShared` acepta el `null`.
- Sesgo posible: Chromium no es Safari. El campo de fecha de iPhone es una rueda, así que lo de tipear fechas (A4, segunda parte) puede no pasar allá. No abrí ningún .xlsx ni imprimí la línea WEBP.
