# Handoff · chat «Homecoming · Tablero» · 13 oct 2026, 1:53 a. m.

Del sexto chat del tablero (`session_01EMzhoXrGJRLJQvENfPNvKv`) a la conversación del Project de Claude Code «Homecoming», adonde Wilmer lo mueve («Move to project»). No va a un chat nuevo: Wilmer decidió que todo pasa al project (`docs/tablero/para-el-libro.md`, 13 oct ~1:25, ~1:30 y ~1:47 a. m.). Leé antes `docs/project/SINTESIS.md` y `docs/project/INSTRUCCIONES.md`.

## Foco, en orden
1. **Que Wilmer arme el project** con `docs/project/PASOS.md` (pasos 1 a 6) y pegue `docs/project/ARRANQUE.md`. El hilo del arranque dice qué no pudo (esfuerzo, kanban, agentes): eso decide si se ajustan las instrucciones antes de mover App y Diseño.
2. **Mover los chats viejos** cuando digan «listo para mover» (aviso T030): App después de la suite y la subida de la v7.60 o un punto estable; Diseño después de la maqueta Q y de subir las 6 fotos de O10 (T031). Este chat, primero.
3. **Archivar la noche del 12 oct** (`session_01UEJdniw4jg4ocbrTXoEw2L`) cuando corra la del 13 (9:45 p. m.). Rutina: `trig_01Aa7SuNufivXN9YZ8jZTTyP`.
4. **Pendientes que no cambian:** App sube la v7.60 si la suite sale limpia; Diseño termina la Q; las 6 tarjetas de Diseño en «Te toca»; stickers 09, 13, 15, 16.
5. **20 oct:** preguntarle a Wilmer si se jubilan los avisos, `chats.md` y la noche.

## En curso
Nada corriendo en este chat. Todo en git (`claude/tablero`).

## Probado y descartado
- Una sesión de nube que arranca en `main` lee el `CLAUDE.md` viejo, no corre hooks de inicio y no tiene los agentes revisores. Después de `git checkout` de otra rama, los hooks sí funcionan (el candado bloqueó un push a `main`) y los agentes no vuelven (`SINTESIS.md`, «Probado»).
- El latido se apaga con `LATIDO_ROJO=LATIDO_AMARILLO=999999999` (lo corrió el revisor con una conversación de 450 mil). No comprobado que el entorno de nube le pase las variables.
- Las fotos del kanban no se bajan desde una sesión (Artifact read por id de asset: «not found through this cloud session's artifact mount»).
- Error mío: dije que un project no corre código. Falso (`code.claude.com/docs/en/claude-projects`). Regla: un hecho de configuración se lee en la fuente antes de afirmarlo.

## Espera a Wilmer
- Armar el project (PASOS 1–6) y captura del entorno de hoy antes.
- Cotejar sus preferencias en `INSTRUCCIONES.md` con las de su perfil.
- Sus respuestas en «Lo que me preguntaste» viven en su teléfono.
- Las 6 tarjetas de Diseño; stickers; D012 (variable de esfuerzo) en App.

## Auditoría de decisiones de Wilmer de este chat
Releí sus mensajes (este chat no se compactó). Todas están en `docs/tablero/para-el-libro.md` con sus palabras y la hora: ~1:25 (todo a un project, uno solo, lo pendiente primero), ~1:30 (con el repo, regla de modelos, una semana de convivencia; la pregunta de las ramas), ~1:47 (las tres áreas en paralelo; reemplaza el piloto). Ninguna está en el libro de Diseño todavía (aviso T028–T030 «para el libro»). «es que lo que quiero es abrir un chat principal y controlar todo desde ahí» y «¿estoy arriesgando el proyecto?» son preguntas, no decisiones nuevas.

## Skills sugeridos
`revisor-entrega` (en un hilo, como agente general con su texto) antes de dar algo a Wilmer; `revisor-iphone` para pantallas; `artifact-capabilities` si se toca el kanban; `grilling` para preguntas de diseño.

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea del arte en base64, sin nombres de modelos.
