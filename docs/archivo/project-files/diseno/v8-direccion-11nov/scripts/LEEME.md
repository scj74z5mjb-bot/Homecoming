# Scripts de medida (11 nov 2026)

Corren con Node y el Playwright que ya trae el contenedor (`node medir.js`). Python no tiene Playwright ahí.
Antes: servir `app/` de la rama a medir en el puerto 8114 (`cd app && python3 -m http.server 8114`).

- `shots.js <carpeta>`: bienvenida y las 4 pestañas a 440×956, día y noche, con el ejemplo «base» y reloj fijo.
- `shots2.js <carpeta>`: primer uso, 6 hojas y el estado sin deudas.
- `medir.js`: por pestaña, alto de la página, palabras, cifras repetidas, flechas «›», tamaños, pesos y radios que se ven, y «cajas con borde».

Definición de «caja con borde» en `medir.js`: elemento visible con borde de 1 px o más arriba y a la izquierda, radio de 10 px o más, y más de 120×60 px. Si se cambia la definición, el antes y el después dejan de ser comparables.

