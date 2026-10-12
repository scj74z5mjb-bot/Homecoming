# Mensaje para abrir un chat nuevo de Homecoming

Copiá esto como primer mensaje del chat nuevo (cambiá lo que está entre corchetes).

---

Sos el chat de **[diseño e investigación / la app]** de Homecoming. Tu rama es **[claude/investigacion-finerd / claude/dreamy-faraday-wt46rh]**; no escribas en la otra.

Antes de hacer nada:
1. Leé enteros, con Read: `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` y `docs/DECISIONES.md`. La bitácora (`docs/BITACORA.md`) solo cuando necesités historia.
2. Leé la memoria del otro chat: `git fetch origin [la otra rama]` y `git show origin/[la otra rama]:docs/ESTADO.md`.
3. Si es el chat de diseño: leé `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (sobre todo 29 a 34).
4. Decime en cinco líneas dónde estamos, qué está programado y qué espera mi decisión, con los códigos del libro. No empieces a construir hasta que te diga.

Reglas que no se negocian: no ser complaciente; el libro se actualiza en el mismo turno en que contesto; avisarme antes de volver a publicar una página que estoy usando; revisión independiente antes de entregar; nada en `main`.

---

## Pase automático (cuando el latido da rojo)

Wilmer (11 oct): «Añade el task o nota que automáticamente vas abrir y mover las conversaciones cuando pasemos ese threshold». Wilmer (12 oct): «cuando lleguemos como a 500k mejor hacer ese passdown a otro chat automáticamente».

**Cómo se dispara (hook `.claude/hooks/latido-tokens.sh`, dos eventos):**
- En cada mensaje de Wilmer, con más de 500 mil tokens y sin marca, el hook le recuerda a Claude el pase (antes: cada 5 mensajes).
- Cuando Claude va a terminar su respuesta (evento `Stop`), el hook lo **obliga a seguir** con el pase. Así ocurre aunque Wilmer no escriba otra vez. Una sola vez por cadena (`stop_hook_active`), y no corta un workflow o tarea en segundo plano que siga corriendo (se pide el pase cuando termine).
- Un hook no puede abrir el chat: lo abre Claude con `create_session`. «Automático» quiere decir que no hace falta pedírselo.
- Con la marca `~/.claude/latido-tokens/<sesión>.traspasado` el hook calla y cada mensaje manda a Wilmer al chat nuevo.

**Pasos para Claude (sin pedir permiso):**
1. **Terminá la tarea en curso** hasta un punto estable (nada a medias sin commit).
2. **Cierre:** ESTADO, `docs/DECISIONES.md` y `docs/MEMORIA-CORTA.md` al día; commit y push a la rama del chat.
3. **Abrí el chat nuevo** con `create_session` (servidor claude-code-remote; cargala con ToolSearch si hace falta):
   - `model`: **omitilo**: hereda el modelo de este chat (el director);
   - `source_url`: `https://github.com/scj74z5mjb-bot/Homecoming`;
   - `source_revision` y `outcome_branch`: la rama de este chat (`claude/investigacion-finerd` para diseño; la del chat de la app para la app);
   - `title`: `Homecoming · <diseño o app> · desde el <fecha de hoy>`;
   - `prompt`: el mensaje de arriba con los corchetes llenos, más una sección «Lo último» de 5 a 10 líneas: qué estaba en curso, qué sigue y qué espera a Wilmer (con códigos del libro).
4. **Comprobá** con `get_session` que existe, que el modelo es el correcto y que la rama es la de este chat.
5. **Marcá el pase** con el comando exacto que trae el aviso del hook (`printf "%s\n" "<id del chat nuevo>" > …traspasado`). Si `create_session` falló, **no marques**: decile a Wilmer qué falló.
6. **Avisale a Wilmer** en dos líneas: el nombre del chat nuevo, que revise que el esfuerzo esté en xhigh (la herramienta no lo fija), y que este chat queda cerrado.
7. **No sigas trabajando en el chat viejo.** Si Wilmer escribe ahí, recordale en una línea que siga en el nuevo.
Si el chat ya tiene un sucesor abierto (por ejemplo, el de diseño del lunes 12), no abras otro: marcá con el id del que existe y decíselo a Wilmer.

**Límites conocidos:** el hook solo corre cuando termina una respuesta o llega un mensaje; un turno muy largo (un workflow de horas) puede pasar de 500 mil sin que nada lo frene hasta que termine. El tamaño sale del archivo de la conversación, que puede ir un mensaje atrasado. Probado con conversaciones falsas (`.claude/hooks/probar-latido.sh`); **no comprobado en un chat real** hasta el primer pase.
