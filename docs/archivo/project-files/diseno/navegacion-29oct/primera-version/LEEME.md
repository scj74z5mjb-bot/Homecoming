# Navegación: hojas y pantallas (Diseño, 29 oct 2026)

Pedido de Wil (29 oct, 15:27Z y 15:30Z): la hoja de grupos del PRO se cerró al hacer scroll; revisar toda la app, qué es hoja y qué es pantalla, y un tour al activar el PRO.

- `scripts/inventario.py <index.html> <salida>`: saca del código cada función que llama a `openSheet` (45 en la v7.80.1), abre cada una con su estado, toma la foto a 440×956 (día y noche) y mide cajitas, filas, palabras, campos y alto. **Sale con error** si una función del código no tiene caso o si un caso no abre. Visto fallar: sin el caso de `shMove` dio `FALTAN en el inventario: ['shMove']`, salida 1.
- `inventario.json`: resultado sobre beta-prueba ce42b63d (v7.80.1), reloj 29 oct 2026 10:00 CR.
- `scripts/maq_pro.py`: maquetas de «Lo que trae el PRO», pantallas completas y el tour del PRO, con el motor real del tour.
- `scripts/armar.py` arma `pagina/hojas-y-pantallas.html`.
- Fotos completas (día y noche): `/mnt/project-files/diseno/navegacion-29oct/`.
- Todo en Chromium. No comprobado en iPhone.
