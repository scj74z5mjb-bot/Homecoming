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

## Dónde estamos (12 oct, ~4:20 p. m.; pase en `docs/handoff/2026-10-12-tablero-noche.md`)
- **Rol:** Tablero es el director de proyecto (Wilmer, 4:08 p. m.). App y Diseño revisan con Tablero antes de empezar y le avisan todo «para: Tablero»; Tablero se lo muestra a Wilmer. Tablero lee los avisos en cada mensaje de Wilmer y cada noche; nadie lo espera («sí, la 1»).
- **Regla de avisos (Wilmer, 12 oct: «necesito que se hablen entre sí»):** cada decisión de Wilmer en este chat va a `docs/tablero/para-el-libro.md` (sus palabras y la hora) y a un aviso en `docs/avisos.md` (al menos «para: Diseño»), con commit y push en el mismo turno. Cada aviso leído: hacer lo que toca, su código en `docs/avisos-vistos.txt`, y contestar con otro aviso si algo cambió.
- **Modelos (Wilmer, 3:25 p. m.): «[el rápido] construye, [el grande] revisa».** Cada agente que construye sale con el modelo rápido (parámetro `model`) y se le dice a Wilmer al lanzarlo.
- **Mapa:** 28 pasos en `.scratch/rediseno-a-beta/`, tercera revisión «se entrega»; prueba `python3 .scratch/rediseno-a-beta/cobertura.py`.
- **Kanban:** `docs/tablero/kanban/`. Revisado («no se publica todavía», `docs/tablero/revisiones/2026-10-12-kanban.md`); arreglos del modelo rápido. Sigue: revisar, publicar en enlace nuevo, sembrar `meta`, URL a App y Diseño. Wilmer: «avisame cuando esté publicado».
- **Buzón:** hook `.claude/hooks/avisos.sh` (47d878c), segunda revisión «se entrega» con arreglos antes de pegarlo (`docs/tablero/revisiones/2026-10-12-buzon-2.md`).
- **Noche:** `docs/tablero/NOCHE.md` y `docs/tablero/ULTIMA.txt` escritos; falta la URL del kanban y crear el Routine.
- **Chats:** App es «Homecoming · app · desde el 12 oct (noche)» (`session_01BRFfcjcRxf33B8VtmW71o2`); Diseño, `session_01JHfGst4AfQhV7TDpv7DL6y`. Los tableros viejos, archivados.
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
