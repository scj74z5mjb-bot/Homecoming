# Cruce de Tablero · K344 parte 2: el relleno del teclado (6be.1) con las hojas oscuras de la v8

2 dic 2026, 5:22 a. m. (Costa Rica). Spec leído en la punta de `claude/project-thread-lni42k` (git fetch 11:21Z). Lo que dice el Constructor (11:19Z, según la directora): v7105 teclado falla 30 de 168 (`*_relleno_puntos`). Con el teclado abierto, el relleno (`html.kb-on::after`) usa el `--card` de la página, que de día es papel claro. La hoja de la v8 es de vidrio oscuro. Queda una franja de otro color debajo de la hoja.

## Las palabras de Wil

| Dónde | Palabras y hora | Qué pide |
|---|---|---|
| 6be.1 («Lo vio Wilmer») | 6 nov 04:05:05Z, captura de noche: «Mira como se parte» | que la pantalla no se parta con el teclado abierto |
| 6bj.3 (K046) | 7 nov 02:18:30Z: «Se sigue partiendo» | lo mismo: el arreglo no alcanzaba |
| 6v8.1, tabla, fila 1 | 12 nov 03:54:05Z; tarjeta «Vidrio con crema» 05:08:51Z: «…hojas oscuras» | las hojas de la v8 son oscuras |

## La redacción del spec (no es voto)

- 6be.1, «Arreglo»: «debajo de la hoja (desde su borde de abajo hasta el borde de la pantalla) se pinta **el mismo fondo de la hoja** (`--card`)».
- 6bj.3: «el fondo de la página es el de la hoja (`--card`)».
- En las dos, `--card` va entre paréntesis como el nombre del fondo de la hoja en la v7, cuando la hoja era `--card`. La regla escrita es «el mismo fondo de la hoja»: el token es cómo se llamaba ese fondo entonces.

## Veredicto: **cubre** la lectura (a)

- Lo que Wil pidió con sus palabras es que la pantalla no se parta («Mira como se parte», «Se sigue partiendo»).
- Con las hojas oscuras que votó el 12 nov, un relleno claro debajo de una hoja oscura deja otra vez una franja de otro color. Es lo mismo que él llamó «partirse».
- La regla escrita pide «el mismo fondo de la hoja». Con la hoja de vidrio oscuro, el relleno toma ese fondo.
- Es un arreglo de CSS, sin texto y sin cifras. Va por la regla 8, sin tarjeta. Cambia lo que se ve, así que va a la galería.
- **No choca.** Ningún voto dice que el relleno tenga que quedar en `--card` aparte del fondo de la hoja. El `--card` del paréntesis es redacción de la v7.
- **La lectura (b) no la cubre:** dejar el relleno claro y acomodar la prueba deja la franja que Wil reportó dos veces.
- **Límite.** Wil nunca votó el color del relleno con esas palabras. El veredicto sale de juntar su queja con el voto de las hojas oscuras. Además, 6bj.3 dice «No queda hecho hasta otra captura de Wilmer en su iPhone», así que esto va también en la pasada de Wil en el iPhone (P190).
