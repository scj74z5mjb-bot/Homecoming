# Handoff · chat «Homecoming · Tablero» · 12 oct 2026, ~5:45 p. m.

Del cuarto chat del tablero (`session_01HXwBj1SaNLnY7zDpuhypHa`, pase por el latido a los ~510 mil tokens) al que siga. Leé antes `docs/MEMORIA-CORTA.md`, `docs/tablero/ENCARGO.md`, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md`, `docs/tablero/NOCHE.md` y `docs/tablero/para-el-libro.md` (las secciones de las 4:44 p. m. en adelante). Aquí va solo lo que no está ahí.

## Ojo: sos el último de la cadena
`get_session` decía `lineage: depth 7, limit 8` en este chat; el que sigue es el 8. Tu pase automático va a fallar por el tope. Wilmer eligió «Abrís vos el chat» (para-el-libro, ~5:01 p. m.): cuando llegue, dale en el chat el mensaje de arranque completo, listo para copiar, y él abre el chat nuevo (el latido de esta rama ya lo dice, c1c5f10). Ese chat nuevo empieza una cadena nueva.

## Foco de la próxima sesión, en orden
1. **La noche.** La segunda revisión dijo «se programa» con 4 arreglos (`docs/tablero/revisiones/2026-10-12-noche-2.md`). El 4 está hecho (9e2f5db). Los 1, 2, 3 y 5 a 8, más `docs/tablero/probar-noche.sh`, los estaba haciendo un agente del modelo rápido al cerrar (ver «En curso»). Revisalos vos (sos el grande): `git diff`, `bash docs/tablero/probar-noche.sh`, y que falle con el `noche.sh` viejo. Después dale a Wilmer, en el chat y listo para copiar:
   - los pasos de la documentación oficial (code.claude.com/docs/en/routines): claude.ai/code/routines → **New routine**; nombre «Homecoming · Tablero · noche»; el prompt de arriba de `NOCHE.md`; en el selector de modelo del prompt, el rápido; repositorio Homecoming; environment **Default**; **Select a trigger** → Schedule → diario, 9:45 p. m. (hora local, la convierte sola); **Connectors**: dejar solo el de Claude Code Remote si aparece (sirve para archivar y poner título), quitar los demás; **Create**;
   - la primera corrida, a mano y mirada: **Run now** con este chat abierto, y leer su diario.
   No comprobado: que la corrida tenga las herramientas de chats, que `ArtifactData` escriba sin pedir permiso y que pueda hacer push a `claude/tablero`. La doc dice que un Routine corre sin pedir aprobación «apart from some artifact actions».
2. **El buzón en App.** Diseño ya lo instaló y anda solo (e6fce2e; paso 10: «UserPromptSubmit» a las 5:27 p. m.). Wilmer lo iba a pegar en App. Comprobá la subida de App como se hizo con Diseño: los dos archivos del hook iguales a los de `origin/claude/tablero`, `settings.json` válido con 2 entradas de `avisos.sh`, una sola línea de avisos en su memoria. Y que App diga «UserPromptSubmit» en su paso 10.
3. **Archivar el Diseño de la tarde** (`session_01JHfGst4AfQhV7TDpv7DL6y`) cuando exista `pro-opciones/REVISION.md` en `claude/investigacion-finerd` (aviso D008). Wilmer ya aprobó archivar los chats cerrados.
4. **Stickers esta noche:** Wilmer pide el prompt («Esperemos a la noche y yo te pido los prompts»). Es `docs/tablero/prompts/stickers-09-13-15-16.md`, el bloque entre ``` (ya se le dio una vez a las ~5:05 p. m.). Cuando los tenga, van al chat de App.
5. **«listo el tablero 7.60»** (5:08 p. m.): se le preguntó qué quería decir «7.60» y no contestó. Lo más probable es la p12 de App (subir la v7.60), que contestó «A» a las 5:15 p. m. No lo volvás a preguntar salvo que haga falta.

## En curso al cerrar
- Un agente del modelo rápido arreglando la noche (arreglos 1, 2, 3, 5 a 8 y `probar-noche.sh`). Si al pasar el chat ya terminó, sus archivos están en el último commit con «sin revisar» en el mensaje. Si no terminó, lo que haya en disco se pierde con el contenedor: relanzalo con `model: "sonnet"` desde la revisión `2026-10-12-noche-2.md` (el encargo completo está en ese informe).
- El kanban: https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7, versión 2 (con la línea «N tarjetas no se pudieron leer»). En la base: 5 tarjetas de Tablero, 4 de App; Diseño prepara las del PRO (D007, D008).

## Probado y descartado
- **Routine creado desde un chat** (`create_trigger`, 4:51 y 4:58 p. m.): arranca sin repositorio, sin `add_repo`, sin `get_session` ni las demás de chats; solo `ArtifactData`; modelo rápido; sin cadena (`config:routine-lineage-none`). No sirve para la noche ni para pases. Los tres Routines de prueba se borraron (y con ellos sus chats).
- **Leer la conversación de un chat de Routine** desde aquí: no hay herramienta. Para ver qué hizo, que escriba en la base del kanban (colección `pruebas`, después se borra) o mirarlo en la app.
- **El tope de cadena:** no hay ajuste para quitarlo (la documentación de la sesión no lo nombra).

## Errores de este chat (están en la memoria corta)
- Publicar y sembrar el kanban antes del veredicto del revisor (H1 de la revisión 2).
- Tres horas adelantadas sin mirar el reloj (tarjetas y un «va tarde»).
- No decirle a Wilmer que sus respuestas del kanban le llegan solas a cada chat: las pegó aquí («tu falta de claridad me hizo mandarte lo del tablero»).

## Espera a Wilmer
- Crear el Routine de la noche en claude.ai (cuando le des los pasos).
- Pegar el pedido del buzón en App, si no lo hizo.
- Los 4 stickers esta noche.

## Auditoría de decisiones
Releí los mensajes de Wilmer de este chat (no se compactó). Están en `docs/tablero/para-el-libro.md`, de «entre 4:44 y 4:48 p. m.» a «entre 5:01 y 5:04 p. m.», y los que tocan a otros chats salieron en avisos (T012 a T015). Agregué en este cierre las dos preferencias de 5:01 a 5:04 p. m. («dame updates ordenaditos»; «los prompts puedes írmelos dando»). «ok me avisas», «ahora lo pego en app?» y «entonces ya estás haciendo el routine?» son pedidos o preguntas, no decisiones. Falta que Diseño pase al libro lo de para-el-libro (avisos T012 a T015 lo piden).

## Skills sugeridos
`revisor-entrega` antes de dar cualquier cosa a Wilmer; `artifact-capabilities` si se toca el kanban; `wayfinder` para el mapa (`.claude/skills/wayfinder/SKILL.md`, con Read).

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=`, sin nombres de modelos.
