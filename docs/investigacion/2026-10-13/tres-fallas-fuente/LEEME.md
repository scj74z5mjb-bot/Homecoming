# Las 3 pruebas que fallan por la fuente (13 oct)

Chat de la app. Pedido: T021 (Wilmer en Tablero, 7:41 p. m. del 12 oct: «Sube; las 3 aparte (Recomendada)»). Este informe propone el arreglo aparte. No cambia textos.

## Qué falla
| Prueba | Caso | Qué se ve |
|---|---|---|
| `achtest.py` | `tira_cortes_ok` | A 320 px, en inglés, el sticker de diciembre dice «Decembe» y «r with a plan» en otro renglón. |
| `etiquetadtest.py` | `375-en-1250000` | En el recorrido de Deudas, a 375 px, en inglés, con ₡1,250,000, la etiqueta «Your monthly payment» baja abajo del número en vez de ir al lado. |
| `rtest.py` | `r05` | En Tu plata, a 320 px, «Apartá tu ahorro de emergencia» ocupa 3 renglones (se pedían 2 como mucho), y en inglés a 320 con $50 la fila tiene un renglón más que en 475c08b. |

Las 3 fallan igual en la v7.59.1 publicada (d525276) y en la unión de la v7.60: no son de la v7.60.

## Causa (comprobada en este contenedor)
La app usa la fuente del sistema (`--ui: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif`). En este contenedor `sans-serif` es **Inter**; en los contenedores donde estas pruebas pasaban era **Liberation Sans**, más angosta. Con Liberation Sans forzada (`fonts-liberation.conf` de esta carpeta, `FONTCONFIG_FILE=…`), las 3 pasan sobre la unión de la v7.60: `etiquetadtest` sin casos en falso, `achtest` «tira_cortes_ok: true», `rtest` «TODO PASA».

En el iPhone la fuente es SF Pro, que no está aquí. Supuesto sin comprobar: SF Pro mide parecido a Inter, así que estas 3 se pueden ver en el iPhone. **No comprobado en iPhone.**

## Medidas con Inter (Chromium)
1. **Sticker de diciembre, 320 px:** columna 70.0 px; «December» mide 70.7 px (14 px, peso 650). Falta 0.7 px. Con Liberation mide 67.7 px.
2. **Etiqueta del recorrido, ₡1,250,000:** número 176.4 px (33.6 px de letra), etiqueta en inglés 115.3 px, margen 12 px, espacio 289 px a 375. Falta 14.7 px. A 390 px sobra 0.3 px; en español a 375 sobra 1.5 px. Con Liberation el número mide 155.2 px y sobra.
3. **Fila del ahorro en Tu plata, 320 px:** la columna del nombre mide 129.8 px; «Apartá tu ahorro» mide 136.6 px (17 px, peso 700), así que se parte en «Apartá tu / ahorro de / emergencia». Falta 6.8 px. La fila mide 234 px: nombre 129.8, monto 72.9, flecha 7.3 y dos espacios de 12 px.

## Dos fallas más de la suite (13 oct, después de escribir lo de arriba)
- **`tuitest` u14** (`ok_a_abre_al_soltar`): primera vez en Deudas, con un dedo apoyado en la página, al soltarlo el consejo del recorrido no abre; abre solo a los 6 s (la parte b pasa). Con Inter falla 3 de 3 en la unión de la v7.60 y 3 de 3 en la v7.59.1 (d525276). Con Liberation Sans pasa 2 de 2 (abre a los 17 y 106 ms de soltar). Mecanismo (medido el 13 oct): la prueba apoya el dedo en el punto fijo (200, 420). Con Inter, en ese punto queda un botón (`chip`); al soltar, Chromium lo cuenta como un toque, se abre una hoja y el consejo espera a que se cierre, como manda el spec. Con Liberation, en ese punto queda la tarjeta, que no es un botón. **La app hace lo correcto; lo que falla es la prueba.** Arreglo: que la prueba apoye el dedo en un punto que no sea un botón (buscarlo en la página, no con coordenadas fijas) y que falle si lo que queda bajo el dedo es tocable.
- **`v758test` p20** (`ok_w7_d9_sin_reemplazar_pendiente`): no mide la app; lee el spec de la rama de trabajo (`/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md`, no el de la unión) y busca una frase del 8 oct que ya cambió. Falla igual con la v7.59.1. Ya había salido así al publicar la v7.59.1 («spec viejo en esa rama»). Arreglo: que la prueba lea el spec de la carpeta que prueba, o retirar p20 si el punto ya se cerró; lo decide quien lleva la prueba.

## Propuesta (versión aparte; la recomendada primero)

**Superada por el spec** («Decidido el 12 oct (noche): arreglos por la letra», puntos 18 a 22): Wilmer eligió «B» (arreglar antes de subir la v7.60) y «A» para la etiqueta; lo construido está en `proto/v760` y difiere en dos cosas: la etiqueta solo achica el número a más de 340 px, y la fila del total de Tu plata también lleva los 6 px. Lo de abajo queda como historia.
Va en la v7.61 o en una v7.60.1, como decida Tablero, con una prueba que corra con Inter (la de hoy) y otra con Liberation, y `revisor-iphone` antes de mostrar.

1. **Sticker de diciembre:** a 340 px o menos, el espacio entre stickers baja de 12 a 8 px. La columna queda en 72.7 px y «December» cabe. Solo CSS; no cambia la letra.
2. **Etiqueta del recorrido:**
   - **A (recomendada):** mientras está la etiqueta, el número grande se achica lo justo para que quepa al lado (por ejemplo, de 33.6 a 30 px con 7 cifras o más). Sigue la forma D que eligió Wilmer el 2 oct. Es un cambio visual: necesita su visto bueno con foto.
   - **B:** aceptar que baje cuando no cabe (la app ya lo hace bien: no se sale de la tarjeta) y poner al día el spec 6l J («abajo solo a 320») y la prueba.
   - **C:** un texto en inglés más corto. Cambia un texto: necesita su visto bueno.
3. **Fila del ahorro:** a 340 px o menos, los dos espacios de la fila bajan de 12 a 6 px. El nombre gana 12 px (141.8 px) y «Apartá tu ahorro» cabe con 5 px de aire. Solo CSS; no cambia la letra (W12: con letra grande nunca se achica la letra).

Para Wilmer en el iPhone: mirar en inglés si «December with a plan» se parte en el sticker de diciembre (Progreso). Ojo: en este contenedor solo se parte a 320 px; a 340 px la columna ya mide 76.7 px. En un iPhone de 390 px solo se vería si SF Pro es bastante más ancha que Inter, o con la pantalla en «Ampliada» (Zoom de pantalla), que achica el ancho.
