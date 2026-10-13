# Memoria corta · chat «Homecoming · Tablero» (rama `claude/tablero`; la carga el hook en cada sesión)

**Antes de hacer nada:** leé entero, con Read, `docs/tablero/ENCARGO.md`, y después, si existen, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md`, `docs/tablero/NOCHE.md` y el diario de la noche más nuevo (`ls docs/tablero/diario/ | tail -1`): lo que la noche no pudo hacer (archivar, avisos sin atender) lo hace el chat de día.

## Qué es esta rama
- Es el tablero de todo lo que llevamos (libro de decisiones, fila TB). Nació el 12 oct, después de que dos chats hicieron la misma maqueta P.
- Lleva el mapa (wayfinder), el registro de qué chat lleva qué y la página liviana que se actualiza cada noche.
- Escribe solo aquí. Lee las otras dos ramas:
  - **App:** `claude/dreamy-faraday-wt46rh` (app, spec, versiones).
  - **Diseño:** `claude/investigacion-finerd` (maquetas, páginas de decisión, el libro `docs/DECISIONES.md`).
- **Destino** (Wilmer, 12 oct): «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»
- **Una sola fuente por cosa:** las decisiones van en el libro y el producto en el spec. El tablero señala con códigos y enlaces; no copia.

## Dónde estamos (13 oct, 1:53 a. m.; pase en `docs/handoff/2026-10-13-tablero-project.md`)
- **Todo pasa a un Project de Claude Code «Homecoming»** (Wilmer, 13 oct, ~1:25 a ~1:47 a. m.: «podemos moverlo todo no?»). La conversación del project es la directora (lo que hacía Tablero); App, Diseño y Tablero corren como hilos, uno por área. Paquete en `docs/project/` (instrucciones, pasos, arranque, síntesis de las tres ramas, inventario de lo que se puede perder). Este chat no abre chat nuevo: Wilmer lo mueve al project. Avisos T028–T031.

## Antes del project (13 oct, ~1:20 a. m.)
- **Latido a 300 mil** (Wilmer, 13 oct, ~1:15 a. m.; 7008bb6; aviso T027 para que App y Diseño lo copien).
- **Rol:** Tablero es el director de proyecto (Wilmer, 4:08 p. m.). App y Diseño revisan con Tablero antes de empezar y le avisan todo «para: Tablero»; Tablero se lo muestra a Wilmer. Tablero lee los avisos en cada mensaje de Wilmer y cada noche; nadie lo espera («sí, la 1»).
- **Regla de avisos (Wilmer, 12 oct: «necesito que se hablen entre sí»):** cada decisión de Wilmer en este chat va a `docs/tablero/para-el-libro.md` (sus palabras y la hora) y a un aviso en `docs/avisos.md` (al menos «para: Diseño»), con commit y push en el mismo turno. Cada aviso leído: hacer lo que toca, su código en `docs/avisos-vistos.txt`, y contestar con otro aviso si algo cambió.
- **Modelos (Wilmer, 3:25 p. m.): «[el rápido] construye, [el grande] revisa».** Cada agente que construye sale con el modelo rápido (parámetro `model`) y se le dice a Wilmer al lanzarlo.
- **Revisión de la matemática en xhigh (Wilmer, ~5:51 p. m.: «sin eso, no corre esa revisión ok?»; ~6:00 p. m.: «Chat aparte en xhigh»).** El chat dueño pone las dos líneas de esfuerzo de su settings en xhigh, push, y Wilmer abre un chat nuevo solo para la revisión; ese chat comprueba con `get_session` que dice xhigh antes de empezar. Al terminar, high. Avisos T017 a T019.
- **Mapa:** 28 pasos en `.scratch/rediseno-a-beta/`, tercera revisión «se entrega»; prueba `python3 .scratch/rediseno-a-beta/cobertura.py`.
- **Kanban:** publicado en https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7 (4:39 p. m.), sembrado (`meta/*` y 5 tarjetas `tab-`, copia en `docs/tablero/kanban/siembra-tablero.json`). Probado en la base real: `query` con `where`, la foto con `/_blob/` + id, `batch` sin aprobación. No comprobado en el iPhone: la tarjeta «Mirá este tablero en tu iPhone» se lo pide a Wilmer. Revisión de los arreglos: `docs/tablero/revisiones/2026-10-12-kanban-2.md`.
- **Buzón:** hook `.claude/hooks/avisos.sh` (47d878c), segunda revisión «se entrega» con arreglos 1, 2 y 3 antes de pegarlo (`docs/tablero/revisiones/2026-10-12-buzon-2.md`); un constructor del modelo rápido los hace (12 oct, desde las 4:42 p. m.); falta revisarlos y darle a Wilmer el pedido en el chat.
- **Noche:** Routine «Homecoming · Tablero · noche», creado por Wilmer en claude.ai (12 oct, 6:10 p. m.), diario 9:45 p. m. de CR, con el repo y el rápido. Primera corrida a mano (6:10 p. m.): bien (diario `docs/tablero/diario/2026-10-12.md`, kanban solo fecha, push a `claude/tablero`, sin pedir permisos). **No trae las herramientas de chats:** no se pone título ni archiva. Por eso, **al empezar, el chat de día archiva la noche anterior**: `list_triggers` → esa rutina → `last_run.session_id` (`cse_X` es `session_X`) → `get_session` (título «⚡ Homecoming · Tablero · noche», no `working`) → `archive_session`; y del mismo `get_session` saca el modelo servido. La revisión: `docs/tablero/revisiones/2026-10-12-noche-3.md`.
- **Chats:** App es «Homecoming · app · desde el 12 oct (noche 2)» (`session_011FXk8ZmSBUypSHA9Gcfxog`, aviso A014; el anterior, `session_01BRFfcjcRxf33B8VtmW71o2`, ya dice «viejo»); Diseño, «Homecoming · diseño · desde el 13 oct» (`session_014AcDKKQMWpKcqXFL4Hof4R`); el del 12 oct (noche), archivado (13 oct, 1:10 a. m.). El Diseño de la tarde y el App anterior, archivados (6:15 p. m.). App y Diseño ya copiaron el buzón arreglado (T020; hook idéntico). Los tableros viejos, archivados (el cuarto, a las 5:52 p. m.).
- **Tope de cadena:** este chat va en la profundidad 8 de 8 (`get_session`, `lineage`): no puede abrir chats. Wilmer eligió «Abrís vos el chat» (para-el-libro, ~5:01 p. m.): el pase se le da como mensaje listo para copiar y él abre el chat nuevo, que empieza cadena nueva.
- **Error (12 oct, 6:13 p. m.):** otra vez una hora adelantada en el kanban (`tab-noche.fecha` 00:16Z con el reloj en 00:13Z), corregida al minuto. Regla, sin excepción: `date -u` en el mismo paso, justo antes de cada escritura con `fecha`.
- **Error (12 oct, H1 de la revisión 2 del kanban):** publiqué y sembré antes del veredicto del revisor. Enlace nuevo y privado, sin daño. Regla: el revisor primero, después publicar, aunque sea un enlace nuevo. Y «va tarde» se dice después de mirar el reloj (pasó con la prueba de las 4:55). **Tres veces el 12 oct** puse en una tarjeta una `fecha` u hora adelantada sin mirar el reloj: antes de escribir cualquier hora, en un archivo o en la base, `TZ=America/Costa_Rica date` y `date -u` en el mismo paso.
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
