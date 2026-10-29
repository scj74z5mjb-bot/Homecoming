# Lo abierto de Diseño, 29 oct (K007 y K015)

## K015 · La línea del cerro en la ventana de noche de Hoy
- `cresta-antes-ahora.jpg`: v7.70 (20 oct, commit f5eb1e44 de beta-prueba) contra v7.80.1 (beta-prueba), Hoy de noche a 440, DPR 3, con zoom a la derecha del sol.
- Es la línea diagonal que baja desde abajo del sol por el cerro. Antes era clara; ahora es tinta oscura. El borde de arriba del cerro antes tenía línea clara; ahora no tiene línea.
- Viene de la ventana A que Wil eligió el 26 oct (tarjeta 17:13:26Z, «A»; la tarjeta la describía como «postigos con paneles y solo tinta oscura»). Antes, a las 16:42:04Z, Wil se había quejado de «bordes todavía que se ven blancos». Nuestras notas del 26 oct dicen que la línea oscura «parece una grieta» (franjas/NOTAS.md).
- Propuesta: dejarla así (A). Alternativa: aclarar esa línea con un retoque sobre el dibujo que ya está, sin dibujo nuevo (B; hay antecedente, `franja_clara.py`).

## K007 · Hoja de colores y el dorado contra el rojo
- `hoja-colores.jpg`: la hoja «Color de Casa» hoy y con la propuesta: debajo de cada color que ya usa otro grupo, su nombre («en Comida»), centrado, en dos renglones como máximo (a 320 se corta con «…»). Texto nuevo: «en {grupo}» / «in {group}».
  - Con los colores de fábrica, los 4 colores que no tiene el grupo salen siempre marcados (5 colores para 5 grupos).
  - El spec 6u.2 (B1) dice: «Dos grupos pueden tener el mismo color». La opción «intercambiar» cambia esa regla.
- `dorado-rojo-noche.jpg`: Tu plata (Casa pasada, dorado) y Deudas («Faltan», rojo) de noche, normal y con simulación de deuteranopía.
- `rojo-claro-noche.jpg`: el «Faltan» con un rojo más claro solo en las palabras de noche (#F47C7C), normal y con deuteranopía.
- Números (`k007_colores.py`; ΔE OKLab ×100, Machado 2009 severidad 1 en RGB lineal; contraste WCAG):
  - Dorado de noche #B17F21 contra rojo de noche #E32C1E: normal 17,0; deuteranopía 2,9; protanopía 12,9. De día (#A77612 / #B3261E): 16,8; 9,6; 17,1.
  - Rojo de noche #E32C1E sobre la tarjeta #272E3D: 3,01:1 (AA pide 4,5). Con #F47C7C: 5,19:1, y contra el dorado en deuteranopía 10,8.
- En el código, los 7 usos de `var(--red)` son letra o botón con texto («Faltan», «Quitar», errores). «Te pasaste» usa el color del grupo con rayas, no rojo. El dorado sale en Tu plata; el rojo, en Deudas y en hojas: no salen juntos en la misma pantalla.
- Entre los colores de los grupos hay parecidos más fuertes para daltónicos (protanopía dorado/verde 6,8, celeste/rosado 7,5; deuteranopía celeste/violeta 8,0). Cada cajita lleva su nombre escrito.
- Propuestas: hoja de colores, solo marcar (A). Rojo: más claro solo en las palabras de noche; el botón rojo vivo se queda (A). Ninguna cambia la paleta de grupos.

No comprobado en un iPhone. Scripts en la rama de Diseño (`docs/investigacion/2026-10-29/abierto/`): `k015_foto.py`, `k007_maq.py`, `k007_componer.py`, `k007_colores.py`.
