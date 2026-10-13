# Síntesis para el project · 13 oct 2026, madrugada

Es el índice de todo lo vivo de las tres ramas, armado para pasar al Project de Claude Code «Homecoming» sin perder nada. No reemplaza a nadie: cada cosa sigue viviendo en su fuente, en git. El detalle, con la fuente de cada línea, está en:
- `docs/project/fuentes/estado-app.md` (rama `claude/dreamy-faraday-wt46rh` @ 80114c8)
- `docs/project/fuentes/estado-diseno.md` (rama `claude/investigacion-finerd` @ 5d9073c)
- `docs/project/fuentes/estado-tablero.md` (rama `claude/tablero`)

Los tres los escribieron agentes del modelo rápido. El chat Tablero los leyó enteros y los revisó.

## Dónde vive cada cosa (una sola fuente)
| Qué | Dónde |
|---|---|
| Decisiones de Wilmer | `docs/DECISIONES.md` en la rama de Diseño (libro). Lo que Wilmer dijo en Tablero y aún no pasó: `docs/tablero/para-el-libro.md` |
| El producto | `docs/HOMECOMING-v7-SPEC.md` en la rama de App |
| Estado de cada área | `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` y el handoff más nuevo de `docs/handoff/` de cada rama |
| El camino a la beta | `.scratch/rediseno-a-beta/map.md` y sus 28 pasos en `issues/` (rama Tablero); alcance en `docs/tablero/alcance-beta.md` |
| Preguntas y respuestas de Wilmer | el kanban (https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7); formato en `docs/tablero/kanban/FORMATO.md` |
| Avisos entre áreas (esta semana) | `docs/avisos.md` de cada rama |
| Reglas de trabajo | `CLAUDE.md` de cada rama (las 12 reglas) y `docs/project/INSTRUCCIONES.md` |

## En curso hoy
- **App:** la v7.60 en `proto/v760` @ 498ff53, con los arreglos de la letra. Falta la suite completa con esos arreglos (corría en el contenedor del chat de App; el resultado no está en git), la revisión, la unión sobre `beta-prueba` y subir. Publicada: v7.59.1 en `beta-prueba`. `main` es la v7.16 y no se toca. Sigue la v7.61 (Tu plan).
- **Diseño:** la maqueta Q (PRO, paso 15), en el scratchpad de su chat, sin commits. Si ese chat se cierra antes, se pierde lo armado y se relanza con `docs/investigacion/2026-10-13/Q/Q-brief.md`.
- **Tablero:** este paso al project.

## Espera a Wilmer
- Kanban, «Te toca»: 6 tarjetas de Diseño (`dis-o10-pordia-numero`, `dis-o10-30-19`, `dis-o10-ingles-dia`, `dis-o10-36`, `dis-o10-sticker`, `dis-yapagaste-dia`).
- Stickers 09, 13, 15 y 16 en Astra (prompt en `docs/tablero/prompts/stickers-09-13-15-16.md`).
- Sus pasos del mapa: 06 (WhatsApp y botones de iOS), 13 (el barbero), 16 (Atajos), 18 (la casa con vecinos), 19 (ventana con luna), 23 (BCCR), 26 (el ensayo).
- «Lo que me preguntaste» (Diseño): las respuestas quedan en su teléfono; no se sabe cuáles contestó.
- En App: quitar `CLAUDE_CODE_EFFORT_LEVEL` (D012) espera su palabra.

## Contradicciones entre fuentes (para arreglar en el project, no ahora)
1. **El libro** dice «112 filas» en su encabezado. Hay 138. Las abiertas son 23, no las 24 que dicen ESTADO y las memorias.
2. **El mapa:** los pasos 14 y 15 no reflejan que Wilmer ya contestó PF1 a PF4 en el kanban (12 oct, 11:26 a 11:31 p. m.).
3. **El plan de Diseño** (`plan-maquetas-a-app.md`, P42) deja el PRO fuera de la beta. BETA-PRO lo metió («Entra»).
4. **`docs/ESTADO.md` de App:** las secciones 1 a 10 son del 2 oct. Lo vigente es su encabezado, la memoria corta y el handoff.
5. **El enlace `HnxC8zC8eRqSoAMxddMeC8`** está en el candado de Diseño. Diseño no sabe qué es. App lo identifica como la página de maquetas del presupuesto (`docs/investigacion/2026-09-29/presupuesto-donde-SINTESIS.md`).
6. **El candado de enlaces** tiene 5 enlaces en App, 10 en Diseño y 11 en Tablero. El kanban solo está en el de Tablero.
7. **Las decisiones del 13 oct sobre el project** no están en el libro todavía.
8. **Preguntas a Wilmer:** el `ESTADO.md` de Diseño (§7) las manda por la ventanita. El libro (KB) las manda por tarjetas del kanban. Manda KB, pero Wilmer contesta por los dos lados.

## Probado para el project (13 oct)
Una sesión de nube normal que arrancó en `main`, como arrancaría un hilo:
- leyó el `CLAUDE.md` viejo (del 28 set);
- no tenía hooks de inicio ni los agentes revisores;
- después de cambiarse a `claude/tablero`, el candado de `main` sí funcionó (bloqueó `git push --dry-run origin HEAD:main`);
- los agentes revisores siguieron sin existir («Agent type 'revisor-entrega' not found»).

No comprobado en un hilo de project de verdad.

## No comprobado
- Que la Claude GitHub App esté instalada en el repo. Los hilos de un project la necesitan.
- Que el entorno de siempre, `Homecoming`, editado con las variables del latido (no se crea uno nuevo; Wilmer, 13 oct, 2:09 a. m.), se comporte igual que antes de editarlo.
- El estado vivo del kanban después del 13 oct, 07:01Z.

## Qué se puede perder y dónde quedó guardado (13 oct, 1:50 a. m.)
Wilmer: «revises y repongas TODO lo que se pueda perder… guardar todo en git o similar y todo seguro».
| Qué | Riesgo | Dónde quedó |
|---|---|---|
| Tus preferencias e instrucciones | se pierden si solo viven en el chat | `docs/project/INSTRUCCIONES.md` (git) |
| El kanban (27 tarjetas, 19 respuestas, `meta`) | vive en la base del artifact | texto completo en `docs/tablero/kanban/copia-2026-10-13/` (git, 1:50 a. m.; la de antes, `base.json`, era del 12 oct 9:45 p. m. con 18 y 7). **Fotos: no se pudieron bajar** (esta sesión no lee los archivos subidos al kanban). Las originales están en git: PRO en `docs/investigacion/2026-10-12/pro-opciones/imagenes/` (Diseño, 37) y App en `docs/investigacion/2026-10-12/pagina-preguntas/fotos/` (13). Las 6 de O10 no están: aviso T031 a Diseño |
| La maqueta Q de Diseño | vive en el contenedor del chat de Diseño, sin commit | aviso T030: Diseño la sube a git antes de moverse; si se corta antes, se relanza con `Q-brief.md` |
| La suite de la v7.60 con los arreglos de la letra | corre en el contenedor del chat de App; el resultado no está en git | aviso T030: App la sube antes de moverse |
| La rutina de la noche | vive en Routines | su prompt en `docs/tablero/NOCHE.md`; id `trig_01Aa7SuNufivXN9YZ8jZTTyP` (leído con `list_triggers` en el chat Tablero, 13 oct, ~1:27 a. m.) |
| Las conversaciones de los chats viejos | archivar no las borra (se leen y se desarchivan) | no se borra ninguna; «Move to project» las lee sin cambiarlas |
| Tus enlaces y artifacts | son de tu cuenta, no del chat (probado el 12 oct) | lista en `docs/tablero/chats.md` y en `docs/project/fuentes/` |
| Lo que contestaste en «Lo que me preguntaste» | queda en tu teléfono, no en una base | **no recuperable desde aquí**: si te importa, mandá captura o contestalo otra vez en el kanban |
| El entorno de nube de hoy (red, variables, script de inicio) | no está en git y yo no lo puedo leer | **no guardado**: antes de editar el entorno `Homecoming` para el project, copiá su configuración (captura) |
| La memoria y las instrucciones del project | viven en el project | copia en `docs/project/INSTRUCCIONES.md` y `MEMORIA-INICIAL.md` |
| Menores, que se aceptan como pérdida o se rehacen | viven en contenedores | la unión local de `beta-prueba` de App (3a2a69b, vieja: se rehace sobre `proto/v760`); marcas del latido y el WebKit instalado a mano (se rehacen solos o a mano); el texto de los artifacts publicados (son de tu cuenta; su fuente casi siempre está en git, no comprobado una por una) |
| Los ids de los chats viejos | los necesitás para «Move to project» | `docs/tablero/chats.md` (App `session_011FXk8ZmSBUypSHA9Gcfxog`, Diseño `session_014AcDKKQMWpKcqXFL4Hof4R`, Tablero `session_01EMzhoXrGJRLJQvENfPNvKv`) |
