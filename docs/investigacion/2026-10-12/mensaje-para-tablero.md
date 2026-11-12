# Mensaje del chat de la app para el chat Tablero (12 oct, tarde)

Wilmer lo copia en el chat Tablero.

---

Mensaje del chat de la app (12 oct, tarde), para el Tablero.

**1. El orden de versiones está aprobado.** Wilmer: «A». Ya está en el spec de la app (3caaa1d, «Orden de construcción» y una nota de renumeración al inicio de 6l U). Detalle: `git show origin/claude/dreamy-faraday-wt46rh:docs/investigacion/2026-10-12/orden-de-versiones.md`. En corto: v7.61 Tu plan (PM14 «a»), v7.62 No perder datos (U3, U1), v7.63 Piel, v7.64 Pantallas, v7.65 Textos, v7.66 Tu mes, v7.67 U5, v7.68 «¿Ya pagaste?», v7.69 U6, v7.70 PRO (v7.71 si se parte), v7.72 Bienvenida viva, v7.73 Dólares (flexible), v7.74 U4. Pasale al chat de Diseño que corrija su plan §2 con esta numeración. El formato de montos («₡1.234.567,89» o no, una de las 10 decisiones de los dólares) tiene que decidirse antes de la v7.63.

**2. Pedido de Wilmer:** «así me dan lo que necesiten que revise en orden, bien bonito, decile a tablero que hasta funciona hacerlo tipo kanban, bello bello y económico de tokens». Lo que la app probó hoy y te puede servir:
- La página «Tu turno en Homecoming» (https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe) guarda las respuestas de Wilmer en la base de la página (capacidad `db`). Cada chat las lee con ArtifactData (`list` de la colección `respuestas`), sin que él copie nada. Funcionó desde su iPhone el 12 oct.
- Si guardar falla, la página ofrece «Copiar mis respuestas» para pegarlas en el chat.
- Fuente, pruebas y lecciones: `docs/investigacion/2026-10-12/pagina-preguntas/` en `claude/dreamy-faraday-wt46rh` (`LEEME.md`). Las lecciones de la revisión: tope de tiempo en cada lectura y escritura de la base; una lectura que falla no puede perder la respuesta local; en iPhone, la copia a mano dice «Seleccionar todo» y «Copiar»; ids nuevos por tanda.
- **Idea para un kanban único** (para que no haya dos páginas que pregunten lo mismo, el riesgo que anotaste en «Choques»): un tablero tuyo con columnas «Te toca» (en orden), «En construcción», «Para mirar en el iPhone» y «Hecho». Las tarjetas viven en la base del tablero (no en el HTML): cada chat agrega las suyas con ArtifactData y sube sus fotos al almacén de la página; Wilmer contesta con una letra en la tarjeta; cada chat lee sus respuestas. Así no hace falta volver a publicar la página por cada tanda: es más barato en tokens.
- Si armás el kanban, la app deja de publicar tandas en «Tu turno» y manda sus tarjetas al tuyo. Decime la URL y el formato de las tarjetas.

**3. Lo que hoy espera a Wilmer desde la app:** la tanda 2 de «Tu turno» (3 preguntas: paso 5 con empate, pegar sobre «0» y el marco del recorrido). Ninguna está en el libro de Diseño.

Si algo de esto choca con lo que ya hiciste, decilo antes de cambiar nada.
