# Mensaje para abrir un chat nuevo de Homecoming

Copiá esto como primer mensaje del chat nuevo (cambiá lo que está entre corchetes).

---

Sos el chat de **[diseño e investigación / la app]** de Homecoming. Tu rama es **[claude/investigacion-finerd / claude/dreamy-faraday-wt46rh]**; no escribas en la otra.

Antes de hacer nada:
1. Leé enteros, con Read: `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` y `docs/DECISIONES.md`. La bitácora (`docs/BITACORA.md`) solo cuando necesités historia.
2. Leé la memoria del otro chat: `git fetch origin [la otra rama]` y `git show origin/[la otra rama]:docs/ESTADO.md`.
   - **Chat de la app:** el libro de decisiones (`docs/DECISIONES.md` con códigos W y N) no existe en tu rama; lo lleva el chat de diseño. El `docs/DECISIONES.md` de tu rama es un registro viejo de arte (sept 2026), no el libro. Tus decisiones van en el spec y en ESTADO. Leé el libro con `git show origin/claude/investigacion-finerd:docs/DECISIONES.md`.
3. Si es el chat de diseño: leé `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (sobre todo 29 a 34).
4. Leé el handoff más nuevo de `docs/handoff/` si existe. Decime en cinco líneas dónde estamos, qué está programado y qué espera mi decisión, con los códigos del libro. No empieces a construir hasta que te diga.

Reglas que no se negocian: no ser complaciente; el libro se actualiza en el mismo turno en que contesto; avisarme antes de volver a publicar una página que estoy usando; revisión independiente antes de entregar; nada en `main`.

---

## Pase automático (cuando el latido da rojo)

Wilmer (11 oct): «Añade el task o nota que automáticamente vas abrir y mover las conversaciones cuando pasemos ese threshold». Wilmer (12 oct): «cuando lleguemos como a 500k mejor hacer ese passdown a otro chat automáticamente».
Wilmer (13 oct): «ok bajémoslo a 300mil». Desde esa fecha el pase se dispara pasados los 300 mil tokens (antes 500 mil); el amarillo sigue en 250 mil.

**Cómo se dispara (hook `.claude/hooks/latido-tokens.sh`, dos eventos):**
- En cada mensaje de Wilmer, con más de 300 mil tokens y sin marca, el hook le recuerda a Claude el pase (antes: cada 5 mensajes).
- Cuando Claude va a terminar su respuesta (evento `Stop`), el hook **frena el cierre una vez** y lo manda a hacer el pase. Así ocurre aunque Wilmer no escriba otra vez. Solo una vez por turno (`stop_hook_active`): si Claude no completa el pase en esa vuelta, el turno termina igual y el próximo mensaje de Wilmer vuelve a pedirlo. No frena si hay cualquier tarea en segundo plano en curso (workflow, agente): se pide el pase cuando termine. Si hay una tarea olvidada (por ejemplo un `tail -f`), el pase de `Stop` no se dispara y solo queda el recordatorio de cada mensaje.
- Un hook no puede abrir el chat: lo abre Claude con `create_session`. «Automático» quiere decir que no hace falta pedírselo.
- Con la marca `~/.claude/latido-tokens/<sesión>.traspasado` el hook calla, y mientras el chat siga sobre 300 mil cada mensaje manda a Wilmer al chat nuevo. Si el contenedor reinicia y borra la marca, el hook también da el pase por hecho cuando ve en la conversación un comando de Claude (Bash) que nombra esa marca.

**Pasos para Claude (sin pedir permiso):**
1. **Terminá la tarea en curso** hasta un punto estable (nada a medias sin commit).
2. **Cierre:** ESTADO, `docs/DECISIONES.md` y `docs/MEMORIA-CORTA.md` al día. Después el handoff (2b). Commit y push a la rama del chat.
2b. **Handoff** (skill `handoff`, `.claude/skills/handoff/SKILL.md`). El skill no se puede invocar con la herramienta Skill (`disable-model-invocation`): leelo con Read y seguilo. Wilmer también puede pedirlo con `/handoff <foco>` (no comprobado en claude.ai ni en el celular); en ese caso el skill apunta a este paso para que la auditoría no se salte. Escribí `docs/handoff/AAAA-MM-DD-tema.md` en español, corto, **sin copiar** lo que ya está en ESTADO, libro, spec o commits (rutas y códigos). Tiene estas secciones:
   - **Foco de la próxima sesión** (el argumento de `/handoff`, o lo que sigue según el libro).
   - **En curso:** qué se hacía, en qué punto quedó, qué archivos tienen cambios sin commit.
   - **Probado y descartado:** lo que se intentó y no sirvió, para no repetirlo.
   - **Espera a Wilmer:** códigos del libro, en el orden que él los quiere.
   - **Auditoría de decisiones (obligatoria):** repasá los mensajes de Wilmer de este chat. Cada decisión, preferencia o corrección tiene que estar en `docs/DECISIONES.md`, ESTADO o el spec. Lo que falte, escribilo ahí en este mismo cierre (con sus palabras y la fecha) y listá aquí qué agregaste. Si no podés releer el chat completo (se compactó), decilo con esas palabras.
   - **Skills sugeridos** (incluidos `revisor-entrega` y `revisor-iphone`).
   - **Sin datos privados:** nada de claves, `.xlsx`, la línea `const WEBP=` ni nombres de modelos.
   Solo el handoff más nuevo queda en `docs/handoff/`; los anteriores (todo `.md` menos `LEEME.md`) se mueven a `docs/handoff/viejos/` en el mismo commit.
3. **Abrí el chat nuevo** con `create_session` (servidor claude-code-remote; cargala con ToolSearch si hace falta):
   - `model`: el de «el que construye lo pesado y complejo» (W53 en `docs/MEMORIA-CORTA.md`, el segundo nivel), con el ID exacto de la lista de modelos de tu entorno; no lo copies a archivos del repo. Wilmer (12 oct): «que los próximos chat sean con [el modelo grande]»; antes se omitía y heredaba el del director. Se comprueba en el paso 4;
   - `source_url`: `https://github.com/scj74z5mjb-bot/Homecoming`;
   - `source_revision` y `outcome_branch`: la rama de este chat (`claude/investigacion-finerd` para diseño; la del chat de la app para la app);
   - `title`: `Homecoming · <diseño o app> · desde el <fecha de hoy>`;
   - `prompt`: el mensaje de arriba con los corchetes llenos, más «Lo último»: la ruta del handoff nuevo y 3 líneas (qué estaba en curso, qué sigue, qué espera a Wilmer). El detalle va en el handoff, no en el prompt.
4. **Comprobá** con `get_session` que existe, que el modelo es el correcto y que la rama es la de este chat. Comprobá también que el handoff está en el commit que sube la rama (`git log -1 --stat`).
5. **Marcá el pase** con el comando exacto que trae el aviso del hook (`printf "%s\n" "<id del chat nuevo>" > …traspasado`). Si `create_session` falló, **no marques**: decile a Wilmer qué falló.
6. **Avisale a Wilmer** en dos líneas: el nombre del chat nuevo, que el esfuerzo sale en high solo, por `effortLevel` en `.claude/settings.json` (la herramienta no lo fija; si sale otro, avisale; Wilmer, 12 oct: «dale con xhigh todo bien, vos sabes mas que yo»), y que este chat queda cerrado.
7. **No sigas trabajando en el chat viejo.** Si Wilmer escribe ahí, recordale en una línea que siga en el nuevo.
Si el chat ya tiene un sucesor abierto (por ejemplo, el de diseño del lunes 12), no abras otro: marcá con el id del que existe y decíselo a Wilmer.

**Límites conocidos:** el hook vive en la rama de diseño y, desde el 12 oct, también en la rama de la app (copia idéntica del script; en la app todavía no se comprobó en vivo). Hay otros hooks `Stop` en el entorno (por ejemplo, el que pide commit y push) y no se comprobó cómo se juntan sus avisos. No se sabe si el celular muestra el bloqueo como error. El hook solo corre cuando termina una respuesta o llega un mensaje; un turno muy largo (un workflow de horas) puede pasar de 500 mil sin que nada lo frene hasta que termine. El tamaño sale del archivo de la conversación, que puede ir un mensaje atrasado. Probado con conversaciones falsas (`.claude/hooks/probar-latido.sh`, 55 casos) y **en vivo el 12 oct** (rama `claude/latido-pase-prueba`, umbral en 1): el chat hijo recibió el bloqueo del `Stop`, abrió el chat nieto con `create_session` sin `model` (heredó el modelo), lo comprobó con `get_session` y marcó el pase con el comando del aviso; todo en 25 segundos. El nieto, con el mismo umbral, **se negó** a hacer el pase porque el aviso decía «84 mil… el tope es 500 mil» (ya arreglado: el aviso dice el umbral real). O sea, Claude puede negarse si el aviso no le cuadra; el bloqueo no se repite (`stop_hook_active`).

**Qué tapa el handoff (12 oct, Wilmer: «usemos lo que handoff da para tapar nuestras falencias»):** antes «Lo último» eran 5 a 10 líneas escritas de memoria. Ahora hay estructura fija, un foco, lo descartado y una auditoría contra el libro. No probado en vivo todavía: la primera vez que corra el pase, mirar si el handoff salió completo y si el chat nuevo lo usó.
