# Para App: marcar en la hoja de colores qué grupo usa cada color (K007, Wil 29 oct 20:54:37Z, «ok démosle a la A»)

- En `shBgColor`, debajo del nombre de cada color que ya usa otro grupo, el nombre de ese grupo: «en {grupo}» / «in {group}» (texto nuevo aprobado con la A; va al diccionario ES/EN y al spec primero).
- Se pueden seguir repitiendo colores: la regla B1 de 6u.2 no cambia. No hay intercambio.
- Si dos grupos usan el color, se nombran los dos separados por coma; si no caben, se corta con «…» (máximo 2 renglones).
- Estilo de la maqueta: centrado, `font-size:.75rem`, color `--muted` **sin opacidad** (con `opacity:.75` daba 3,68:1 de día), `-webkit-line-clamp:2`, sin cortar palabras por la mitad (`overflow-wrap:normal`).
- «Otros» no tiene color y no entra.
- Maqueta y fotos a 440 y 320, día y noche: `k007_maq.py`, `hoja-colores.jpg` (en esta carpeta y en /mnt/project-files/diseno/abierto-29oct/). No comprobado en el iPhone.
- Prueba que debería fallar con la v7.80.1: con los colores de fábrica, la hoja de Casa muestra 4 marcas y ninguna en Dorado; con dos grupos en verde, la marca nombra a los dos; nada se sale a 320.
