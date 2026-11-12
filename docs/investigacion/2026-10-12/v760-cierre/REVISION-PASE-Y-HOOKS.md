# Revisión del pase al chat nuevo (commits d47743a a 8423cff) · 12 oct 2026

Veredicto: se puede entregar diciendo lo de abajo. Nada bloquea. Cuatro cosas importantes que conviene arreglar antes de que Wilmer confíe en el pase.

## Pruebas hechas (todas en el scratchpad; no toqué archivos reales)
- Clones nuevos (--depth 1, una sola rama) en `scratchpad/revision/clon` y `clon2`, hook corrido con `CLAUDE_PROJECT_DIR`.
- 20 mutantes de una copia de `latido-tokens.sh` en `scratchpad/cierre760/hooks/mNN-*/` (script `mutar.py`) contra `probar-latido.sh`.
- Hook de memoria con el JSON de startup, resume, compact y clear; sin jq (PATH sin jq).
- Latido contra el transcript real de esta sesión (formato real: `.message.usage`, `isSidechain`).
- Documentación de Claude Code (code.claude.com/docs/en/hooks, /settings, /model-config) bajada y leída.

## Importante
1. **«último commit desconocido» (tu punto 1): la hipótesis es a medias.** El script SÍ hace fetch antes de leer (`cargar-memoria.sh` línea 25: `timeout 8 git fetch -q origin "$otra" 2>/dev/null`). Falla porque el `timeout 8` mata el fetch: en un clon nuevo y superficial el fetch tarda 9,2 s; dos corridas del hook seguidas, las dos «desconocido» y 8,03 s cada una; un fetch cortado no deja referencia, así que no se cura solo. El `2>/dev/null` esconde la causa. Segunda causa latente: en un clon de una sola rama el refspec es solo la propia; después de un fetch completo `git branch -r` no lista la otra (solo queda en FETCH_HEAD = 0a8724c) y los `git show origin/...` del hook, de MEMORIA-CORTA y de ARRANQUE fallan. ¿Le dicen al chat que haga fetch? ARRANQUE paso 2 y MEMORIA-CORTA («Dos chats, dos ramas») sí; el hook no, ni cuando dice «desconocido». Arreglo probado en el clon: `git fetch -q --depth=1 origin "+refs/heads/$otra:refs/remotes/origin/$otra"` tarda 4,4 s y el hook dice 0a8724c en 0,8 s. Cuidado: `--depth=1` solo si `git rev-parse --is-shallow-repository` da true (en un clon completo lo volvería superficial). Además: timeout 15 y, si queda «desconocido», imprimir el comando del fetch.
2. **ESTADO (tu punto 2): nadie avisa que las secciones 1 a 10 son del 2 oct.** `grep` en handoff, MEMORIA-CORTA y ARRANQUE: nada. MEMORIA-CORTA manda a leer ESTADO «entero» sin advertencia, y §1 dice «la app publicada es v7.16, rama de trabajo v7.51, proto/union». El encabezado dice «Actualizado: 2026-10-05 (noche)» y trae contenido del 12 oct. Además tres frases ya falsas: ESTADO línea 5 («Se carga solo… BITACORA también se carga»), ESTADO línea 18 («se cargan solos») y CLAUDE.md línea 100 («Un hook de inicio… los carga»): el hook ahora solo carga MEMORIA-CORTA.
3. **`probar-latido.sh`: 13 de 20 mutantes se detectan; 4 no (reales).** (a) «gana el último mensaje» no prueba nada: `{ hacer viejo.jsonl…; printf … } > ultimo.jsonl` deja en `ultimo.jsonl` solo la línea de 100 mil (`hacer` escribe en `viejo.jsonl`); el mutante con `head -n 1` pasa 55 de 55; con un archivo bien armado (700 mil y luego 100 mil) el mutante avisa y el original calla. (b) «session_id hostil»: sin la limpieza del id el archivo se escapa de la carpeta de estado (reproducido: `…/e/sub/../../etc/passwd.traspasado`), y la prueba pasa porque ese directorio no existe y el `find` mira otro lado. (c) No hay prueba sin jq: el mutante que sale con código 2 sin jq pasa (código 2 en UserPromptSubmit borra el mensaje de Wilmer). (d) El segundo intento de 3000 líneas no se prueba. El código real está bien en los cuatro (lo comprobé a mano). Se vio fallar de verdad: `LATIDO_AMARILLO=400000` da «6 de 55 FALLAN», y 13 mutantes la rompen.
4. **Handoff: referencias que no se pueden seguir.** `f5db83f` no existe (`git cat-file -t f5db83f`: Not a valid object name; el propio handoff dice que se deshizo). «Reusar Verificar y Cerrar cambiando las rutas» no alcanza en `v760b.js`: `MODELO_RAPIDO='CAMBIAR'`, `SP`/`OUT` apuntan a un scratchpad que no existe, usa `${OUT}/build/INFORME.md` (ahora `INFORME-constructor.md`), y `Verificar` depende de las variables `build` y `cri` de las fases Pruebas y Construir, que ya no hay que repetir. La sintaxis sí es válida (envuelta en función).

## Tu punto 3 (nombre de modelo en settings.json)
Choca con la letra de ESTADO §7 («nunca nombres ni identificadores de modelo en commits, código o documentos»), pero: Wilmer lo pidió («que los próximos chat sean con opus», verificado en la MEMORIA-CORTA de la rama de diseño, línea 29); un archivo de configuración no puede elegir modelo sin nombrarlo; ya hay precedente (`.claude/agents/revisor-entrega.md` tiene `model: sonnet`). Además el mensaje del commit c176915 cita «opus» (la historia no se reescribe). Haría: dejar `settings.json` como está y escribir en ESTADO §7 la excepción («nombres de modelos solo en `.claude/settings.json` y en `model:` de `.claude/agents/*.md`; en prosa se escribe “el modelo grande”»). Notas: `opus` es un alias que se mueve solo al Opus más nuevo (hoy Opus 5.5 en la API de Anthropic, según la documentación); que `opus` sea «el segundo nivel» (W53) solo se deduce del reemplazo «[el modelo grande]» en ARRANQUE; nada lo dice en la rama de la app, y el paso 3 de ARRANQUE no manda mirar `model` de settings.json. `effortLevel` de proyecto aplica a todo modelo (documentación): bien. No comprobado si el chat nuevo sale en xhigh.

## Menor
- La memoria corta no tiene prueba de tamaño; el hook corta con `head -c 9500` por el final, y la línea «Otra rama» es lo último: si MEMORIA-CORTA pasa de ~9 mil, lo primero que se pierde es eso. Hoy: 4.754 caracteres con los cuatro `source` (startup, resume, compact, clear), 4.462 de MEMORIA-CORTA. Bien.
- El latido cuenta cualquier tarea de fondo (también un Monitor olvidado) y no mira `session_crons`: documentado en ARRANQUE lo primero; lo segundo no. Sin jq calla del todo (sin aviso); comprobado: código 0 en ambos hooks.
- Avisos y razón del Stop hablan de «libro» y de DECISIONES, que en la rama de la app no existen (el `docs/DECISIONES.md` de aquí es el registro viejo de arte); ARRANQUE lo aclara en el paso 2, el aviso no.
- El commit 8423cff junta tres cambios (handoff, ESTADO, guion): regla 2.
- `argument-hint` de `/handoff` queda en inglés y lo ve Wilmer si lo usa. `.claude/skills/LEEME.md` describe 27 skills que en esta rama no están (lo dice, pero confunde).
- Preexistente, fuera de este rango (aab5d79): `.claude/hooks/respaldo-antes-de-compactar.sh` lleva dos apellidos en un patrón de grep, en el repo.

## Comprobado y bien
- `proto/v760` @ b4fff4e: worktree `.claude/worktrees/v760` limpio, local = remoto tras `git fetch`. `beta-prueba` remoto en d525276 con `homecoming-v7.59.1` en `sw.js`; `proto/v760` trae `homecoming-v7.60`.
- Informes de v7.60b en `docs/investigacion/2026-10-08/v760b/` (4 archivos); `mensaje-chat-app.md` existe en la rama de diseño y coincide con lo que dice el handoff. La BITACORA del 8 oct y el spec («Decidido en el cierre de v7.60») tienen las citas de la auditoría.
- Hook de memoria: 4.754 caracteres (límite 10.000); con y sin jq sale con código 0.
- Latido: 55 de 55; `latido-tokens.sh`, `probar-latido.sh`, SKILL.md y licencia son idénticos a los de la rama de diseño; contra el transcript real calcula 190 mil tokens. UserPromptSubmit corre en vivo en esta rama (el archivo de estado de esta sesión cuenta 2 mensajes). `background_tasks` y `stop_hook_active` existen en el Stop según la documentación.
- Licencia MIT: la copia es byte a byte igual a `raw.githubusercontent.com/mattpocock/skills/main/LICENSE`; el aviso va junto al skill y SKILL.md marca lo agregado por Homecoming. Se puede copiar así. El cuerpo de SKILL.md difiere del original solo en la línea de «dónde guardar».
- Sin datos privados, sin `.xlsx`, sin `const WEBP=`, sin correo; nada en main.

## No pude revisar
- El Stop en vivo en la rama de la app (ARRANQUE lo dice: no comprobado) ni `create_session` real.
- Si el chat nuevo sale con el modelo y el esfuerzo de settings.json; si el celular muestra el bloqueo del Stop.
- Que `v760b.py` dé «35 PASA» (no lo corrí; está fuera del pase).
- Los skills `code-review`, `workflow-authoring`, `artifact-design` del handoff: no están en el repo; dependen del entorno.
- La evidencia de la prueba en vivo de la rama `claude/latido-pase-prueba` (la rama existe; no abrí su contenido).
- Si un contenedor nuevo real es de una sola rama (el refspec): en este contenedor es comodín.
