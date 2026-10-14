# Ventana con luna (A4), pieza 2 de ChatGPT · 14 oct

`ventana-luna-noche.png`: 1448 × 1086, RGBA, tal como la mandó Wilmer (sin tocar). Luna creciente, cuatro estrellas, reflejo en el lago, taza en el alféizar.

Comprobado con un script (Pillow y numpy) el 14 oct, 2:5x UTC:
- Fuera de la ventana el fondo es transparente de verdad: 32,8 % de los píxeles con alfa 0, las cuatro esquinas con alfa 0, y solo 6 píxeles con alfa mayor que 0 a más de 12 px del dibujo.
- Dentro del dibujo el alfa es 253 o 254 (no 255): casi opaco; sobre fondo claro y sobre fondo oscuro (compuesto a mano) no se ve cuadro ni halo.
- Hay un borde suavizado de unos 18 000 píxeles con alfa entre 1 y 200; sobre fondo oscuro y claro no se nota.

No comprobado: cómo se ve dentro de la tarjeta de pago de Hoy a su tamaño real; que el crema del marco se lea sobre el fondo de noche del papel de la app (los dos fondos probados son el `--ink` y el `--card` claro). Todavía no está en la app.
