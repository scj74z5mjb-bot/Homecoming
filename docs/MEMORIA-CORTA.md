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
- **Mapa:** 28 pasos en `.scratch/rediseno-a-beta/`. Tercera revisión: «se entrega» (`docs/tablero/revisiones/2026-10-12-mapa-3.md`); sus arreglos, de 133cf9b a ec34fba. Prueba: `python3 .scratch/rediseno-a-beta/cobertura.py` (piso mecánico: el código aparece en algún paso; no mira versiones ni el paso correcto). Se le mostró a Wilmer en resumen el 12 oct, ~3:30 p. m.
- **Regla de Wilmer (12 oct): «necesito que se hablen entre sí».** Cada decisión suya: `para-el-libro.md` + aviso en `docs/avisos.md` (al menos «para: Diseño») + commit y push, en el mismo turno. Al empezar y antes de cerrar algo, leer los avisos de las otras ramas. Leídos: D001, D002, A004. Escritos: T003 a T007.
- **Modelos (Wilmer, 12 oct, 3:25 p. m.): «[el rápido] construye, [el grande] revisa, no quiero estar gastando de forma innecesaria».** Cada agente que construye se lanza con el modelo rápido (parámetro `model` del agente), y se le dice a Wilmer el modelo al lanzarlo. El grande solo revisa (`revisor-entrega` ya trae el suyo). El kanban y el buzón se lanzaron con el grande por herencia sin decírselo; Wilmer dijo que terminen así.
- **Buzón de avisos:** hook `.claude/hooks/avisos.sh`, avisos en `docs/avisos.md`. Un agente arregla lo de `docs/tablero/revisiones/2026-10-12-buzon.md`; después, revisor y el pedido de `docs/tablero/prompts/instalar-avisos.md` para Wilmer, en el chat.
- **Kanban:** encargo en `docs/tablero/kanban/ENCARGO-constructor.md` (3c4a64c); lo construye un agente sobre la página «Tu turno» de App. Después: `revisor-entrega`, publicar en un enlace nuevo, sembrar `meta` y las tarjetas de Tablero, y darle a App y Diseño la URL y `FORMATO.md`.
- **Falta:** la noche (encargo, paso 4): `docs/tablero/NOCHE.md` y el Routine, cuando el kanban tenga URL.
- **Chats:** App es «Homecoming · app · desde el 12 oct (noche)» (`session_01BRFfcjcRxf33B8VtmW71o2`); el viejo lo archivó App con el sí de Wilmer (aviso A004). La v7.60 está cerrada en `proto/v760` @ de7990f, en revisión antes de `beta-prueba`. Tablero anterior archivado.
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
