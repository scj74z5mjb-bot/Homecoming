# Handoff · chat «Homecoming · Tablero» · 12 oct 2026, 1:20 p. m.

Del segundo chat del tablero (`session_01GnBdPktucBwWWrWjBMCbDv`, se cerró por el latido a los ~470 mil tokens) al que siga. Leé antes `docs/MEMORIA-CORTA.md`, `docs/tablero/ENCARGO.md`, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md` y los dos informes de abajo. Aquí va solo lo que no está ahí.

## Foco de la próxima sesión, en orden
1. **Arreglar el mapa con `docs/tablero/revisiones/2026-10-12-mapa-2.md`** (3 bloquean; casi todo es ponerlo al día con App decc834 y Diseño 881d34e). Además de lo que dice el informe:
   - «Orden de versiones» (01) está **resuelto**: Wilmer «A», spec de App 3caaa1d. Ponele `Status: resolved` y su `## Answer`; línea en «Decisions so far».
   - «Tanda 2 de «Tu turno»» (04): `Status: claimed` (App la publicó, 8f03217).
   - «Formato de los montos» (09): el spec aprobado dice **antes de la v7.63** (Piel), no de la v7.65.
   - «O10» (12) y T10 («Lo que me preguntaste», 24): el spec los pone en la v7.65.
   - «Aprobar los textos» (25): las 10 frases de la hoja A ya están aprobadas (libro H1, 90cd8b3).
   - Los pasos se generan con un script (`pasos.py`) que estaba en el scratchpad y se perdió con el reinicio del contenedor. Editá los `.md` a mano o rehacé el script; la prueba de cobertura (cada fila abierta del libro tiene paso) también hay que rehacerla: con el mapa viejo dejaba 9 filas fuera.
   - Volvé a pasarlo por `revisor-entrega`. Recién ahí se le muestra a Wilmer.
2. **Arreglar el buzón con `docs/tablero/revisiones/2026-10-12-buzon.md`** (2 bloquean: el aviso T001 llega cortado a 400 caracteres sin decirlo; leé el segundo en el informe). Después, revisor otra vez y darle a Wilmer, en el chat y listo para copiar, el pedido de `docs/tablero/prompts/instalar-avisos.md` (lo pega una vez en App y una vez en Diseño).
3. **El kanban** (Wilmer, 1:15 p. m.: «Un kanban para todo»): la página del tablero pasa a ser un kanban único. Columnas «Te toca» (en orden), «En construcción», «Para mirar en el iPhone», «Hecho»; arriba, el camino de versiones; los tres chats escriben tarjetas con ArtifactData; Wilmer contesta con una letra en la tarjeta; lo que pide fotos o maquetas abre su página desde la tarjeta. La idea y las lecciones de App: `docs/investigacion/2026-10-12/mensaje-para-tablero.md` y `pagina-preguntas/LEEME.md` de su rama. App espera la URL y el formato de las tarjetas para dejar de publicar tandas. La página de `docs/tablero/pagina/` (37 KB, solo para mirar, sin publicar) sirve de base; `filas.json` está hecho con el mapa viejo de 12 pasos. Cargá `artifact-design`, `artifact-capabilities` y `dataviz`.
4. **La noche** (encargo, paso 4). Sin hacer.

## En curso al cerrar
- Nada corriendo. Todo en git hasta este commit.

## Hecho en este chat
- Mapa rehecho: 26 pasos (610021b). «Quién revisa el inglés» (10) resuelto.
- Alcance: la captura automática salió de «Fuera» (Tablero la había agregado sin preguntar); queda como meta flexible condicionada (libro PF2).
- `chats.md` al día; archivados el diseño viejo (`018s…`) y el tablero viejo (`012gb…`).
- Buzón: hook `avisos.sh`, su prueba (21 casos y 3 mutantes) y los avisos T001 y T002 para Diseño (61ce9fd). El hook ya corre en esta rama.
- Prompt de stickers corregido («one of the six shapes»).

## Probado y descartado
- **Routine atado a otro chat para avisar:** no tiene ninguna corrida registrada (trig_011tMHCqRBsG1AayXvwgSHMK, desactivado; no borrarlo). Lo urgente: el chat que lo escribe se lo dice a Wilmer en su respuesta.
- **No le volví a preguntar a Wilmer si la captura es flexible** (lo pedía la revisión anterior): ya lo dijo en Diseño (libro PF2). El revisor del mapa opina en su «supuesto 8».

## Espera a Wilmer
- Los 4 stickers en Astra; archivar él «Análisis de stocks WDAY».
- Pegar el pedido del buzón en App y en Diseño (cuando el buzón pase la revisión).

## Auditoría de decisiones
Mensajes de Wilmer en este chat: la ventanita de la 1:15 p. m. (kanban, quién revisa el inglés, cuándo) y «la persona del inglés es mi primo, dale con el pase, Marco se llama» (1:25 p. m.). Todo, con sus palabras, en `docs/tablero/para-el-libro.md` (última sección). Falta que Diseño las pase al libro.

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=`, sin nombres de modelos.
