# Dibujo nuevo de «Qué podés mover» (5 nov 2026)

Wil eligió «Monedas» en la tarjeta, el 5 nov a las 07:29:40Z. Va en lugar de `wallet_mini`, que sigue en «Por día».

- `mover-monedas-day.png`: 1200×900 con fondo transparente, como las demás piezas del mapa WEBP. Lo dibujó Weave (corrida eab264ea, original en `../ronda2/weave-monedas-original.png`). El código solo le quitó el fondo papel (relleno desde los bordes, ±14) y lo recortó a 4:3.
- `mover-monedas-night.png`: hecha con `convertir()` de `herramientas/noche_nueva.py` (rama de App), el mismo método de las noches aprobadas; alfa igual al de día.
- Para App: agregar una clave nueva al mapa WEBP (por ejemplo `coins_move`, con day y night) y usarla en `shMove` en lugar de `art('wallet_mini')`.
- Sin comprobar: no se vio en el iPhone.
