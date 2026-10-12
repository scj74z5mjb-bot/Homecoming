# Memoria corta · chat «Homecoming · Tablero» (rama `claude/tablero`; la carga el hook en cada sesión)

**Antes de hacer nada:** leé entero, con Read, `docs/tablero/ENCARGO.md`, y después, si existen, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md` y `docs/tablero/NOCHE.md`.

## Qué es esta rama
- Es el tablero de todo lo que llevamos (libro de decisiones, fila TB). Nació el 12 oct, después de que dos chats hicieron la misma maqueta P.
- Lleva el mapa (wayfinder), el registro de qué chat lleva qué y la página liviana que se actualiza cada noche.
- Escribe solo aquí. Lee las otras dos ramas:
  - **App:** `claude/dreamy-faraday-wt46rh` (app, spec, versiones).
  - **Diseño:** `claude/investigacion-finerd` (maquetas, páginas de decisión, el libro `docs/DECISIONES.md`).
- **Destino** (Wilmer, 12 oct): «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»
- **Una sola fuente por cosa:** las decisiones van en el libro y el producto en el spec. El tablero señala con códigos y enlaces; no copia.

## Dónde estamos (12 oct, tarde)
- **Paso 1 hecho:** `docs/tablero/chats.md` (quién lleva qué, enlaces y su candado, choques). Wilmer aprobó archivar: 9 archivados; la noche nueva archiva la anterior. Se abrió «Dudas de Claude Code (Wilmer)», sin repositorio. Pendientes de Wilmer: la prueba de `/effort` (dos chats de prueba esperan) y archivar él un chat que el sistema de permisos no dejó.
- **Paso 2, trazado hecho:** destino, alcance y pulido confirmados por Wilmer (`docs/tablero/alcance-beta.md`, «confirmo»). Mapa en `.scratch/rediseno-a-beta/map.md`, 12 pasos en `issues/`, cada uno con el chat que lo lleva. Sus palabras para el libro: `docs/tablero/para-el-libro.md` (Diseño las pasa).
- **Hallazgo para Diseño o App:** el candado de enlaces no tiene la maqueta O de siempre (7XPmSz) ni la página de pendientes (1RhHXg8).
- **Sigue:** paso 3 (la página liviana: cargar `artifact-design`, `artifact-capabilities` y `dataviz`; datos en la base de la página; copia en `docs/tablero/filas.json`) y paso 4 (Routine de cada noche y `docs/tablero/NOCHE.md`, que también pone al día `chats.md` y archiva la noche anterior).
- **Wilmer (12 oct):** revisar lo que hacen App y Diseño antes de cada tanda de preguntas, «para cuando armes tu decisión, estén en la misma página».

## Lo que quedó de la rama de diseño
- Esta rama salió de la de diseño (0c75b1b). Sus `docs/ESTADO.md`, `docs/DECISIONES.md` y `docs/BITACORA.md` son copias viejas: **no las edites aquí**. Leé las vigentes con `git show origin/claude/investigacion-finerd:docs/…`.

## Reglas
- `CLAUDE.md` 1–12.
- Push solo a `claude/tablero`. Nunca `main`, nunca `--force`.
- Sin nombres de modelos en archivos.
- La línea `const WEBP=` nunca se imprime. Ningún `.xlsx`.
- Fechas con `TZ=America/Costa_Rica date`.
- Español de Costa Rica con voseo y pocas palabras; «Cómo llegué aquí» corto.
- **Preguntas:** en la ventanita, máximo 4, la recomendada primero.
- **Prompts:** siempre en el chat, listos para copiar.
