# Memoria inicial del project

El primer hilo del project guarda esto en la memoria (Project settings > Memory). Solo apunta: nada de copiar decisiones ni estado, porque se desfasan. Si algo cambia de lugar, se cambia aquí.

## MEMORY.md (índice)
- Fuente única de todo: git, repo `scj74z5mjb-bot/Homecoming`. Ramas: App `claude/dreamy-faraday-wt46rh`, Diseño `claude/investigacion-finerd`, Tablero `claude/tablero`. `main` es del 28 set (v7.16, la publica Netlify): no se toca, y el PR #1 no se une nunca.
- Primero: cada hilo se cambia a su rama y lee `CLAUDE.md`, `docs/MEMORIA-CORTA.md` y el handoff más nuevo de esa rama (ver instrucciones del project).
- Síntesis del paso al project: `docs/project/SINTESIS.md` (rama Tablero), con el detalle por área en `docs/project/fuentes/`.
- Decisiones de Wilmer: `docs/DECISIONES.md` (rama Diseño). Lo dicho en Tablero que todavía no pasó al libro: `docs/tablero/para-el-libro.md`.
- Producto: `docs/HOMECOMING-v7-SPEC.md` (rama App); orden de versiones en «Orden de construcción».
- Camino a la beta: `.scratch/rediseno-a-beta/map.md` (rama Tablero), con 28 pasos; alcance en `docs/tablero/alcance-beta.md`.
- Kanban: https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7; formato en `docs/tablero/kanban/FORMATO.md`.
- Convivencia del 13 al 20 oct: siguen los avisos (`docs/avisos.md`), `docs/tablero/chats.md` y la rutina «Homecoming · Tablero · noche». El 20 oct se le pregunta a Wilmer si se jubilan.

## Lecciones (cada una con su fuente)
- Dos hilos en lo mismo malgastan su uso: antes de abrir uno, mirá si ya hay otro en esa área (12 oct; `docs/tablero/ENCARGO.md`).
- Horas: `TZ=America/Costa_Rica date` y `date -u` en el mismo paso antes de escribir una (tres errores el 12 oct; `docs/MEMORIA-CORTA.md` de Tablero).
- El revisor va antes de publicar, aunque sea un enlace nuevo (12 oct; revisión 2 del kanban).
- Un hecho de configuración no se afirma sin comprobarlo en la fuente (T025 y el «project no corre código», 13 oct; `docs/project/fuentes/estado-tablero.md` §9).
