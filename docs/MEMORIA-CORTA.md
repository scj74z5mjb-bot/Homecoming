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

## Dónde estamos (12 oct, 3:05 p. m.; chat `session_01U7gk2sY5HVFB3jrAtVLZxP`)
- **Mapa:** 27 pasos en `.scratch/rediseno-a-beta/`, arreglados con la segunda revisión (cc0e0fa). Prueba: `python3 .scratch/rediseno-a-beta/cobertura.py` (cada fila abierta del libro y cada pendiente tiene paso). En tercera revisión (`revisor-entrega`). Recién con «se entrega» se le muestra a Wilmer.
- **Buzón de avisos:** hook `.claude/hooks/avisos.sh`, avisos en `docs/avisos.md`. Un agente arregla lo de `docs/tablero/revisiones/2026-10-12-buzon.md`; después, revisor y el pedido de `docs/tablero/prompts/instalar-avisos.md` para Wilmer, en el chat.
- **Avisos por escribir cuando el buzón esté:** a Diseño, la página del PRO no ofrece la ruta con servidor de PF2 (INFORME §4b; decisión de Wilmer) y la parte del inglés de PM12 ya está decidida (Marco, paso 10); a App, «every two weeks» sigue en `ob_h3note` y `sal_hint` de la v7.60 (libro H1, «Paid twice a month…» aprobada a las 2:50 p. m.) y PF6 solo contesta C18, no C19.
- **Kanban:** encargo en `docs/tablero/kanban/ENCARGO-constructor.md` (3c4a64c); lo construye un agente sobre la página «Tu turno» de App. Después: `revisor-entrega`, publicar en un enlace nuevo, sembrar `meta` y las tarjetas de Tablero, y darle a App y Diseño la URL y `FORMATO.md`.
- **Falta:** la noche (encargo, paso 4): `docs/tablero/NOCHE.md` y el Routine, cuando el kanban tenga URL.
- **Chats:** App se pasó a `session_01BRFfcjcRxf33B8VtmW71o2` (2:50 p. m.); el App anterior (`session_01LhMkep…`) sigue abierto, quizá con el agente del cierre de la v7.60b: no se archiva hasta que App diga. Tablero anterior archivado.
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
