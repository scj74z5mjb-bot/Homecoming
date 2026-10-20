# Quién lleva qué · chats de Homecoming

> **Jubilado el 20 oct 2026** (decisión de la directora; Wilmer, 19 oct, 7:11 p. m. CR (20 oct, 01:11Z): «ok analiza bien todos los riesgos… confío en lo que me dices»). Ya no se pone al día. Quién lleva qué: `list_thread_sessions` en el project. Lo de abajo es historia, de antes del project.

Lo lleva el chat «Homecoming · Tablero». Fuente: `list_sessions` (`mine: true`), `get_session` y la memoria de cada rama, 12 oct 2026, mediodía; puesto al día a la 1 p. m. y a las 3 p. m. (hora de Costa Rica). La noche no lo pone al día: lo hace el chat Tablero de día (con lo que diga el diario de la noche).

**Títulos antes que etiquetas.** A «¿ves las etiquetas de tus chats o podés filtrar por ellas?», Wilmer contestó «siempre veo lo que dicen los chats» (12 oct). Lo leo como que ve los títulos. Por eso el orden va en los títulos y en archivar.

## Abiertos: estos son los que se usan

| Chat | Rama donde escribe | Para qué es | No toca |
|---|---|---|---|
| **Homecoming · Tablero** · `session_01EMzhoXrGJRLJQvENfPNvKv` (desde el 13 oct, 1:20 a. m.; cadena nueva, la abrió Wilmer). El anterior, `session_011HtXDiowveeXpeaEVYMmgU`, archivado el 13 oct a la 1:27 a. m. | `claude/tablero` | El director de proyecto: el mapa hacia la beta (wayfinder), este registro, el kanban y la noche. | La app, las maquetas, el libro, el spec, `proto/*`, `beta-prueba`, `main`. No decide ni construye. |
| **Homecoming · diseño · desde el 12 oct (noche)** · `session_01RHQTw7Ftu2bCPz2TpxgLK9` (desde el 12 oct, 5:29 p. m., cadena 5 de 8; aviso D008). El de la tarde, `session_01JHfGst4AfQhV7TDpv7DL6y`, sigue abierto solo hasta que termine su revisión de las opciones del PRO; después se archiva. | `claude/investigacion-finerd` | Maquetas, páginas de decisión, investigación, el libro `docs/DECISIONES.md`, los prompts del arte. | `app/`, el spec, `proto/*`, `beta-prueba`. Lee `proto/l-cambiar` como base de la maqueta O; no escribe ahí. |
| **Homecoming · app · desde el 12 oct (noche 2)** · `session_011FXk8ZmSBUypSHA9Gcfxog` (desde el 12 oct, 5:49 p. m.; etiqueta `hc-activo`; aviso A014). El anterior, `session_01BRFfcjcRxf33B8VtmW71o2`, ya se llama «… viejo … (cerrado)» | `claude/dreamy-faraday-wt46rh`, `proto/*`, `beta-prueba` y `beta` (Netlify) | Código, spec, versiones, subir a Netlify, su propia página de preguntas. Pase: `docs/handoff/2026-10-12-app-noche2.md` de su rama. | Las maquetas, el libro, las páginas de decisión de Diseño. |
| **Dudas de Claude Code (Wilmer)** · `session_014y3JaA7i1seqDi6nAXTXJW` | ninguna (sin repositorio) | Las dudas de Wilmer sobre Claude Code y la app de Claude. Pidió «un proyecto aparte» el 12 oct; desde aquí solo se pueden abrir chats, así que es un chat. | Homecoming. |

- Qué está haciendo cada uno hoy: su memoria corta (`git show origin/<rama>:docs/MEMORIA-CORTA.md`). Este registro no la copia.
- **`main`:** ningún chat escribe ahí.
- **`beta`:** la sube solo App, después de que Wilmer vea todo en `beta-prueba`.
- Lo que Wilmer conteste en un chat que no es el dueño del tema va a la memoria de ese chat con sus palabras. Aquí va a `docs/tablero/para-el-libro.md`; Diseño lo pasa al libro.

## Enlaces que Wilmer usa y qué chat publica en ellos
**Archivar no apaga los enlaces.** Prueba del 12 oct, una sola vez:
- un chat publicó https://claude.ai/artifact/6P79KYo88suU77FHuuSx7S;
- ese chat se archivó;
- el enlace se leyó igual, y Tablero publicó la versión 2.

Los enlaces son de Wilmer, no del chat. No comprobado en el iPhone de Wilmer, ni con chats archivados hace días.

**El candado.** Publicar en un enlace de `.claude/enlaces-de-wilmer.txt` pide el permiso de Wilmer (hook `enlace-de-wilmer.sh`). Al mediodía del 12 oct no tenía la maqueta O de siempre (7XPmSz) ni la página de pendientes (1RhHXg8). Diseño los agregó en cfca0b0 (12:38 p. m.), con las tres páginas de preguntas, y probó que O pide permiso. Leído en la rama de Diseño; en las otras ramas el archivo puede ser más viejo.

| Enlace | Qué es | Publica | Candado |
|---|---|---|---|
| https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k | Maqueta O, el enlace de siempre | Diseño | sí (cfca0b0) |
| https://claude.ai/artifact/1RhHXg8HNn2xSGNs8Tb6AW | «Lo que espera tu decisión» (pendientes del 9 oct) | Diseño | sí (cfca0b0) |
| https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P | Maqueta O cerrada, de prueba | Diseño | no hace falta |
| https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r | Maqueta P (PRO) | Diseño | — |
| https://claude.ai/artifact/DGgTLSGg5uEvy3WKP7nE63 | Resumen del lunes 12 oct | Diseño | sí (lista de Diseño) |
| https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm | Hoja del ingreso | Diseño | sí (lista de Diseño) |
| https://claude.ai/artifact/McmPZ79WuTFnis4w4YTZ6X | «Lo que me preguntaste»; se contesta en el chat de Diseño | Diseño | sí (lista de Diseño) |
| https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7 | Kanban: las preguntas y avisos de todos los chats (publicado el 12 oct, 4:39 p. m.; formato en `docs/tablero/kanban/FORMATO.md`) | Tablero (la página); App, Diseño y Tablero ponen tarjetas en su base | después de que Wilmer lo use |
| https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx | Prototipo, el de Wilmer | App | sí |
| https://claude.ai/artifact/Pq23PKGVgP7S62pxtwghxU | Prototipo de prueba (todo cambio va aquí antes) | App | no hace falta |
| https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe | «Tu turno en Homecoming», preguntas de la app | App | — |
| `beta-prueba` en Netlify | La app de prueba | App | — |

Los chats archivados publicaron 20 enlaces en total (lista en `get_session` de cada uno). Los de arriba son los que las memorias vigentes nombran. No comprobado: si un comentario «para Claude» en una página de un chat archivado le llega a algún chat.

## Esperan a Wilmer antes de archivar

| Chat | Qué espera |
|---|---|
| (ninguno) | «Análisis de stocks WDAY» (`session_01WavBqnKfpjFNJYJx2uXqci`) lo borró Wilmer el 12 oct, ~5 p. m. (`get_session`: «not found»). |

## Archivado el 12 oct por App
- «Homecoming · App - VIEJO» (`session_01LhMkepjuwvJXwMSKtTcKAN`), con el sí de Wilmer («sí, cerralo cuando suba el informe»), después de subir el cierre de la v7.60 (`proto/v760` @ de7990f). Fuente: aviso A004 de App.

## Archivados el 12 oct por Tablero
- «Homecoming · viejo · diseño 12 oct, tarde (cerrado)» (`session_01JHfGst4AfQhV7TDpv7DL6y`) y «Homecoming · viejo · app 12 oct, noche (cerrado)» (`session_01BRFfcjcRxf33B8VtmW71o2`), a las 6:15 p. m., con el sí de Wilmer para los chats cerrados. Diseño ya había subido `pro-opciones/REVISION.md` (b2cce99); los dos decían «completed».
- «Homecoming · viejo · tablero 12 oct, noche 2 (cerrado)» (`session_01HXwBj1SaNLnY7zDpuhypHa`), a las 5:52 p. m., por el chat Tablero que lo siguió, con el sí de Wilmer para los chats cerrados. Pase: `docs/handoff/2026-10-12-tablero-noche-2.md`. Al archivarlo decía «idle» y «completed».
- «Homecoming · viejo · tablero 12 oct, noche (cerrado)» (`session_01U7gk2sY5HVFB3jrAtVLZxP`), entre las 4:34 y las 4:38 p. m. (no se anotó la hora exacta), por el chat Tablero que lo siguió, con el sí de Wilmer para los chats cerrados. Pase: `docs/handoff/2026-10-12-tablero-noche.md`. Al archivarlo decía «idle» y «completed».
- «Homecoming · viejo · tablero 12 oct, tarde (cerrado)» (`session_01GnBdPktucBwWWrWjBMCbDv`), poco antes de las 3 p. m. (hora sin medir), por el chat Tablero que lo siguió. Pase: `docs/handoff/2026-10-12-tablero-tarde.md`. Al archivarlo decía «idle» y su pase, «Nada corriendo. Todo en git».
- «Homecoming · viejo · tablero 12 oct (cerrado)» (`session_012gbMEwutP3KeQWGbiZwxsi`), el primer chat Tablero, archivado por el segundo en la tarde del 12 oct.
- «Homecoming · viejo · diseño 12 oct, tarde (cerrado)» (`session_018s9qsLi3RdSA7qL2qUr8qq`), a la 1 p. m. Su único trabajo después del pase, el research de la captura, ya estaba en git (0f38d1c), y el chat nuevo de Diseño ya había subido trabajo (8d19f24).
  - Wilmer contestó «si se archiva se pierde todo o solo se guarda? me gustaría que haya orden entonces creo que es una buena idea». Tablero hizo la prueba de enlaces y archivó antes de que Wilmer leyera la respuesta. Si quiere alguno de vuelta, se desarchiva.
- «Homecoming · viejo · app 26 set–12 oct (cerrado)» (se llamaba «Homecoming»). Pase: `docs/handoff/2026-10-12-app.md` de la rama de la app. Su pase dice que los informes de v7.60b «no existen» y que el trabajo a medias «quedó en la carpeta temporal del chat viejo y no se recupera».
- «Homecoming · viejo · diseño 5–10 oct (cerrado)» (se llamaba «Investigación pagos que se anotan solos, idiomas e interfaz»).
- «Homecoming · viejo · diseño 10–12 oct (cerrado)». Subió la maqueta P (a8a9dfc); Diseño la publicó (ec4fcc2). Pase: `docs/handoff/2026-10-12-lunes.md` de la rama de diseño.
- «Arreglar la descarga del CSV en presupuestocheck». Su cambio está en la app (792bd49 = 9ffc3a4 de `claude/keen-newton-oi0v5e`).
- «Monitor de tokens con handoff automático». Le agregó al pase automático el hook `Stop` y el umbral de 500 mil (23effde, rama de diseño). El latido y el pase son de antes (11 oct, d55d2ce). Dejó un pendiente: borrar a mano la rama `claude/latido-pase-prueba`.
- «Prueba de esfuerzo xhigh · 12 oct» y «Prueba del pase · … xhigh · 12 oct». Su rama de prueba (la que empieza con `claude/prueba-pase-`) no está unida a Diseño ni se une.
- «Cloud vs local usage y procesadores». No era de Homecoming: su resumen dice que explicó dónde corre Claude, y su rama nunca se subió.
- «PRUEBA tablero · enlace y archivar (borrable)»: la prueba de los enlaces de arriba.

- «PRUEBA 500k · nieto (borrable)» y «Prueba de esfuerzo xhigh 2 · variable · 12 oct» (12 oct, tarde). Esperaban la prueba de `/effort`, que ya no hace falta: `get_session` de App y de Diseño dice `effort_level: xhigh`. Tablero no muestra su nivel. Wilmer preguntó «¿en cuál prueba de esfuerzo? o no pongo nada aún?»; se le dijo que no pusiera nada.

En total, 14: 12 de Homecoming, la prueba de enlaces y «Cloud vs local».

**Rutina vieja borrada (12 oct, 6:03 p. m., con el sí de Wilmer):** «Tablero → prueba de aviso a otro chat» (`trig_011tMHCqRBsG1AayXvwgSHMK`), pausada, que le escribía a «Dudas de Claude Code». Comprobado después: borrar una rutina que escribe en un chat que ya existía no borra ese chat (`get_session` lo sigue dando, «idle»).

Archivar se puede deshacer (`unarchive_session`). Según la herramienta, la conversación queda «read-only» (para leer) y se libera el contenedor: lo que no esté en git se puede perder. Al momento de archivar, `get_session` decía «disconnected» en todos, salvo la prueba de enlaces.

Ya archivados antes: «PRUEBA 500k · pase real», «PRUEBA latido · nieto» y «PRUEBA latido · pase automático» (rama `claude/latido-pase-prueba`, con el umbral en 1 token; no se une), «Investigación finerd.ai…» (5 oct), «Deudas en colones y dólares» (idea en `docs/propuestas/2026-10-02-colones-dolares.md`), «Múltiples conversaciones por proyecto».

## Orden de los chats
- **Lo que decidió Wilmer (12 oct):**
  - archivar los cerrados y las pruebas;
  - cada noche nueva archiva la noche anterior: «que se cierre cuando el otro se genere, así me da chance de verlo»;
  - archivar los dos que no son de Homecoming.
- **Lo que ya había puesto Diseño (26706ad, 12 oct):** los títulos «Homecoming · App», «Homecoming · Diseño», «Homecoming · Tablero (empezá aquí)» y «… · viejo · … (cerrado)», y las etiquetas `homecoming`, `hc-activo` y `hc-viejo`. Tablero siguió ese formato.
- **Propuesta de Tablero:** la noche se llama «Homecoming · Tablero · noche DD mmm», con la etiqueta `tablero-noche`. Va en `docs/tablero/NOCHE.md` (por escribir). No comprobado: que un Routine sin nadie mirando pueda archivar; hoy el sistema de permisos frenó un archivado.

## Choques (12 oct)
- **Qué entra en la v7.61: dos contenidos.**
  - Spec de la app («Orden de construcción», l. 1910) y plan de Diseño (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md`, l. 45): U3 y U1. El plan de Diseño suma P5 y P6.
  - Memoria corta y pase de la app, y el libro (PM14 «a»): Tu plan opción 1, fecha quieta y empate.
  - Además, el plan de Diseño construye Tu plan opción 1 en la v7.63 (choque C25, l. 169), y PM14 la puso en la v7.61.
  - En la sincronización del 12 oct, Diseño escribió que la app mande su numeración y que Diseño corrige su plan (`sincronizacion-chats.md`, punto 10).
  - **12 oct, 1 p. m.:** App mandó la numeración. Su orden de versiones resuelve el choque por fecha: Tu plan en la v7.61, U3 y U1 en la v7.62.
  - **Resuelto:** Wilmer dijo «A» y App lo pegó en el spec (3caaa1d; mapa: «Orden de versiones», 01). Falta que Diseño corrija su plan §2 (aviso T001).
- **Dos páginas de preguntas** («Tu turno» de App y las de Diseño). Hoy no se pisan: la tanda 1 de «Tu turno» (`p0-prueba`, `p2-reglas-montos`) no está en el libro. El riesgo es que una pregunta salga en las dos.
- **El candado de enlaces:** arreglado por Diseño (cfca0b0).

## Pendiente: archivar la noche del 12 oct (13 oct, 2:48 a. m.)
- **Chat:** la sesión de la noche del 12 oct, `session_01UEJdniw4jg4ocbrTXoEw2L` (rutina `trig_01Aa7SuNufivXN9YZ8jZTTyP`; ver el bloque «Noche» de `docs/MEMORIA-CORTA.md`).
- **Cuándo:** no se archiva todavía. Se archiva después de la corrida de esta noche, la del 13 oct a las 9:45 p. m. (hora de Costa Rica), que es la que la reemplaza («que se cierre cuando el otro se genere, así me da chance de verlo»; Wilmer, 12 oct, arriba en «Lo que decidió Wilmer»).
- **Cómo:** `get_session` primero (título «⚡ Homecoming · Tablero · noche», que no esté `working`) y después `archive_session`. La noche no puede archivarse sola.

## Pendientes que quedan al cerrar el hilo de Tablero (14 oct, 10:54 a. m. CR; 16:54Z)
- **Comprobado hoy:** la noche del 12 oct (`session_01UEJdniw4jg4ocbrTXoEw2L`) ya está archivada (`get_session`: SESSION_STATUS_ARCHIVED). La noche del 13 oct (`session_01WaEncbFusDM74kJbbF9kYx`) está inactiva y sin leer; se archiva después de la corrida del 15 oct, 3:45Z (la de las 9:45 p. m. del 14 oct en CR), no antes («que se cierre cuando el otro se genere»; Wilmer, 12 oct).
- **20 oct:** la directora le pregunta a Wilmer si se jubilan los avisos (`docs/avisos.md`), este registro y la rutina «Homecoming · Tablero · noche».
- **Nombre:** `docs/tablero/nombre-consulta.md`. Falta la búsqueda formal de marca («Homecoming», «De vuelta», «Ábaco», clases 9, 36 y 42) con el abogado, y la prueba de escribir el nombre en la beta. Wilmer no ha decidido cambiarlo.
- **Ábaco:** Wilmer quiso que se vieran las páginas; se le dieron los dominios a permitir (`play.google.com`, `abaco.uno`, `www.abaco.uno`). No se sabe si los agregó; `www.abaco.uno` no resolvía.
- **Avisos sin marcar** (A021–A034, D017–D024…): se dejan sin marcar a propósito; la directora decide.
