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

Wilmer (11 oct): «Añade el task o nota que automáticamente vas abrir y mover las conversaciones cuando pasemos ese threshold». Cuando el hook del latido avisa en rojo (más de 500 mil tokens), el chat no sigue con trabajo nuevo:
1. **Terminá la tarea en curso** hasta un punto estable (nada a medias sin commit).
2. **Cierre:** ESTADO, `docs/DECISIONES.md` y `docs/MEMORIA-CORTA.md` al día; commit y push a la rama del chat.
3. **Abrí el chat nuevo** con la herramienta `create_session` (servidor claude-code-remote; cargala con ToolSearch si hace falta):
   - `model`: el mismo modelo de este chat (el director);
   - `source_url`: `https://github.com/scj74z5mjb-bot/Homecoming`;
   - `source_revision` y `outcome_branch`: la rama de este chat (`claude/investigacion-finerd` para diseño; la del chat de la app para la app);
   - `title`: `Homecoming · <diseño o app> · desde el <fecha de hoy>`;
   - `prompt`: el mensaje de arriba con los corchetes llenos, más una sección «Lo último» de 5 a 10 líneas: qué estaba en curso, qué sigue y qué espera a Wilmer (con códigos del libro).
4. **Comprobá** con `get_session` que existe, que el modelo es el correcto y que la rama es la de este chat.
5. **Avisale a Wilmer** en dos líneas: el nombre del chat nuevo, que revise que el esfuerzo esté en xhigh (la herramienta no lo fija), y que este chat queda cerrado.
6. **No sigas trabajando en el chat viejo.** Si Wilmer escribe ahí, recordale en una línea que siga en el nuevo.
Si el chat ya tiene un sucesor abierto (por ejemplo, el de diseño del lunes 12), no abras otro: decíselo y mandalo al que ya existe.
