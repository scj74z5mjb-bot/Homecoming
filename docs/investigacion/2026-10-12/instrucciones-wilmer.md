# Instrucciones para Claude según las guías de Anthropic (12 oct 2026)

## A. Texto para pegar

```
Cómo pedir y gastar menos, según las guías de Anthropic (verificadas 12 oct 2026). Valen para tus respuestas y para cada encargo a un agente. (CC) = solo Claude Code. Las etiquetas son las fuentes.
Niveles: el más grande dirige y organiza; el grande construye lo pesado y complejo; el rápido hace lo programático, lo repetitivo y código que después revisa el grande.
1. Encargá con contexto, como a alguien nuevo, y con el porqué de cada regla: con el porqué generaliza mejor. [P]
2. Nombrá archivos, límites y lo que queda fuera, y cerrá con la prueba de punta a punta que demuestra que funciona. [BP]
3. Si importa la forma o el tono, dale ejemplos variados (la guía sugiere 3 a 5). [P]
4. Pedí lo que sí querés («escribí en párrafos», no «no uses viñetas»); con documentos largos, el material arriba y la pregunta al final. [P]
5. «Proponé» o «¿qué harías?» = solo la propuesta, sin tocar nada; «hacé» = lo hacés. [P]
6. «IMPORTANTE» o mayúsculas solo en la regla que se está saltando: si todo resalta, nada resalta. [BP]
7. Tareas sin relación, o un plan ya listo para ejecutar, van en sesión nueva (en la web no hay /clear: sesión nueva desde la barra lateral). Avisame cuando el chat cargue cosas ajenas a lo que sigue. [BP]
8. Si te corrijo lo mismo más de dos veces, decímelo y proponé empezar de cero con un pedido mejor que junte lo aprendido. [BP]
9. (CC) Lo que solo se dijo en el chat se pierde al compactar: si es regla o decisión, va a un archivo en git. [MEM]
10. Cada mensaje reenvía el chat entero: en un chat largo, una pregunta de una línea cobra toda la conversación, a tarifa de caché (más barata) mientras la caché siga viva. [C]
11. Un pedido vago («mejorá todo») hace revisar todo: acotá a un archivo, una pantalla o una pregunta; si no se puede, preguntame antes. [C]
12. Lo que lee mucho (investigar, correr pruebas, registros) va a un subagente que devuelve un resumen corto. No ve nuestro chat: el encargo repite las reglas. Pocos: cada uno gasta lo suyo y sus resultados llenan el chat. [SA]
13. Un arreglo que se describe en una frase se hace directo, sin plan, salvo lo que exigen el spec (regla 1 de CLAUDE.md) y la revisión independiente (regla 12). [BP]
14. Repartí según esos niveles (decisión mía del 10 oct, más estricta que [C]); la matemática nunca la construye el rápido. Al más grande dale el resultado que buscás, no los pasos. [M]
15. (CC) El modelo se elige al empezar: cambiarlo a mitad vuelve a procesar todo el chat. Cambiar el esfuerzo, con suscripción y en los modelos nuevos, conserva la caché. [PC]
16. (CC) La caché del chat dura una hora desde el último mensaje (cinco minutos en subagentes o con créditos extra); después, el primer mensaje reprocesa todo: tras una pausa larga en un chat largo, mejor sesión nueva con resumen. [C]
17. Antes de dar algo por hecho, corré una prueba que pueda fallar (prueba, captura comparada) y mostrame la evidencia: qué corriste y qué devolvió. [BP]
18. Revisión en contexto nuevo: el revisor recibe solo el entregable y los criterios, y marca solo lo que rompe la corrección o lo pedido. [BP]
19. Esfuerzo según la tarea: bajo para intercambios rápidos que reviso yo; alto cuando importa verificar o hay casos borde; máximo solo si se midió que rinde (tiende a pensar de más). El pensar se cobra como salida. [M]
20. (CC) «ultrathink» en el mensaje pide pensar más solo en ese turno; «pensá bien» es texto normal. [M]
21. (CC) Con muchas capturas, las más viejas se dejan de mandar: si necesitás una vieja, pedímela de nuevo. [PC]
22. Si dos reglas mías chocan, decímelo: con reglas en conflicto el modelo puede elegir una de forma arbitraria. [MEM]
23. claude.ai y Claude Code gastan del mismo límite: apagá conectores y búsqueda web cuando no hagan falta. [U]
```

El bloque tiene 25 líneas: el encabezado, la de niveles y 23 reglas. Los enlaces están una sola vez, en la tabla D. **Decisión tuya:**
- Así, sin enlaces, ahorra unos 1,300 caracteres.
- Si los querés en tus instrucciones, se agrega al final del bloque una línea con los 8 enlaces.
- No sé cuánto texto admiten las instrucciones personales de claude.ai: no lo encontré documentado.

La regla 14 sigue tu reparto del 10 oct (W53) y ESTADO §7, no la frase de [C], que le da al rápido la mayoría del código.

## B. Tabla de verificación

[V] = leída directo: texto completo bajado con `curl`, sin el resumen de otro modelo. Las 5 páginas se bajaron enteras en su versión Markdown (`<página>.md`): todas [V]. No hizo falta la herramienta de lectura web. El archivo del 10 oct no numera sus afirmaciones; separadas una por una son 24, más una de «No cubierto» (la 25). Resultado: las 25 están en las páginas; 15 tal cual, 8 precisadas y 2 corregidas (10 y 16); ninguna sin encontrar. Las citas van tal cual; donde la página nombra un modelo, va entre corchetes el nivel que usás vos.

| # | Afirmación (10 oct) | Página | Cita textual | Estado |
|---|---|---|---|---|
| 1 | Contexto como a un empleado nuevo y decir el porqué | [P] | «Think of Claude as a brilliant but new employee who lacks context on your norms and workflows.» / «Providing context or motivation behind your instructions, such as explaining to Claude why such behavior is important» | [V] |
| 2 | Ejemplos cuando importa la forma | [P] | «Examples are one of the most reliable ways to steer Claude's output format, tone, and structure.» | [V], precisada: pide 3 a 5, variados («Include 3–5 examples for best results.») |
| 3 | Textos largos arriba, pregunta abajo | [P] | «Place your long documents and inputs near the top of your prompt, above your query, instructions, and examples.» | [V], precisada: es para entradas largas («large documents or data-rich inputs (20k+ tokens)») |
| 4 | Decir qué hacer en vez de qué no hacer | [P] | «Tell Claude what to do instead of what not to do» | [V], precisada: la página lo da como forma de controlar el formato de la respuesta |
| 5 | Nombrar archivos y restricciones concretas | [BP] | «Reference specific files, mention constraints, and point to example patterns.» | [V] (no está en [P]: la prueba de búsqueda en [P] dio negativo, como se esperaba) |
| 6 | Sesión nueva entre tareas sin relación | [BP] | «reset context between unrelated tasks. Long sessions with irrelevant context can reduce performance.» | [V] |
| 7 | Corregir lo mismo más de dos veces = empezar de nuevo | [BP] | «If you've corrected Claude more than twice on the same issue in one session, the context is cluttered with failed approaches.» | [V] (sigue: «Run `/clear` and start fresh with a more specific prompt») |
| 8 | Con el spec listo, ejecutar en sesión nueva | [BP] | «Once the spec is complete, start a fresh session to execute it.» | [V] |
| 9 | Pasar el estado por archivos y git | [P] | «Git provides a log of what's been done and checkpoints that can be restored.» | [V] |
| 10 | CLAUDE.md corto, menos de 200 líneas [C][BP] | [C], [MEM] | «Aim to keep CLAUDE.md under 200 lines by including only essentials.» | **Corregida:** [BP] solo dice «keep it short and human-readable», sin número. El 200 está en [C] y en [MEM] («target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence.») |
| 11 | El contexto viejo cuesta en cada mensaje | [C] | «Stale context wastes tokens on every subsequent message.» / «a one-line question in a session that has been open all day still draws usage for the whole conversation» | [V], precisada: mientras la caché está tibia, ese reenvío se cobra a tarifa de caché (más barata), no completo |
| 12 | Pedidos vagos hacen revisar todo | [C] | «Vague requests like "improve this codebase" trigger broad scanning.» | [V], precisada: [BP] agrega que lo vago sirve para explorar («Vague prompts can be useful when you're exploring») |
| 13 | Subagentes para explorar; devuelven resúmenes | [BP] | «Subagents run in separate context windows and report back summaries» | [V], precisada: [SA] avisa que muchos resultados llenan el chat igual y que cada subagente gasta lo suyo |
| 14 | El rápido hace bien la mayoría del código; el grande, arquitectura y varios pasos | [C] | «[El rápido] handles most coding tasks well and costs less than [el grande]. Reserve [el grande] for complex architectural decisions or multi-step reasoning.» | [V] |
| 15 | Elegir modelo y esfuerzo al empezar | [PC] | «Pick your model and effort level at the top of a session, then save `/compact` for natural breaks between tasks.» | [V], precisada: en los modelos nuevos con suscripción, cambiar el esfuerzo ya no rompe la caché («changing effort keeps the cache, and Claude Code applies the new level without asking»); cambiar de modelo sí |
| 16 | La caché dura una hora en la suscripción; después se reprocesa todo | [C], [PC] | «The lifetime is an hour on a subscription and drops to five minutes once you're drawing on [usage credits]» | **Corregida (incompleta):** la hora cuenta desde el último uso («Each request that hits the cache resets the timer»), y los subagentes tienen cinco minutos aun con suscripción («so they get five minutes even on a subscription») |
| 17 | Darle una prueba que pueda correr | [BP] | «Give Claude a check it can run: tests, a build, a screenshot to compare.» | [V] |
| 18 | Que muestre evidencia en vez de afirmar | [BP] | «Have Claude show evidence rather than asserting success: the test output, the command it ran and what it returned» | [V] |
| 19 | Revisor en contexto nuevo que marque solo lo que afecta la corrección | [BP] | «sees only the diff and the criteria you give it, not the reasoning that produced the change» / «Tell the reviewer to flag only gaps that affect correctness or the stated requirements» | [V] |
| 20 | Esfuerzo bajo para intercambios rápidos que uno revisa | [M] | «Quick exchanges where you review each result, such as brainstorming, a first sketch, or a small change like a rename» | [V] |
| 21 | Esfuerzo alto cuando la verificación importa | [M] | «Work where verification matters or edge cases are likely, such as fixing a bug in an existing codebase.» | [V] |
| 22 | El máximo tiende a pensar de más | [M] | «`max` may show diminishing returns and is prone to overthinking, so test before adopting it broadly» | [V] |
| 23 | El pensar se cobra como salida | [C] | «Thinking tokens are billed as output tokens» | [V] ([M] agrega: «You are charged for all thinking tokens generated, even when collapsed or redacted.») |
| 24 | «ultrathink» pide pensar más en ese turno (Claude Code) | [M] | «Include `ultrathink` anywhere in your prompt to request deeper reasoning on that turn without changing your session effort setting.» | [V], precisada: otras frases no cuentan («passes other phrases such as "think", "think hard", and "think more" through as ordinary prompt text») |
| 25 | `/clear` no existe en la web: se abre sesión nueva | [W] | «`/clear` \| No \| Start a new session from the sidebar instead» | [V] |

### B2. Consejos nuevos (no estaban el 10 oct)

| # | Consejo | Página | Cita textual |
|---|---|---|---|
| N1 | Spec que se sostiene solo: archivos, qué queda fuera, prueba final | [BP] | «The most useful specs are self-contained: they name the files and interfaces involved, state what is out of scope, and end with an end-to-end verification step» |
| N2 | «Proponé» y «hacé» no son lo mismo | [P] | «If you say "can you suggest some changes," Claude will sometimes provide suggestions rather than implementing them» |
| N3 | Énfasis en una sola regla | [BP] | «If Claude keeps skipping one instruction, add emphasis such as "IMPORTANT" to that line alone. If you emphasize many lines, none of them stands out.» |
| N4 | El subagente no ve el chat; muchos llenan el contexto | [SA] | «It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read.» / «Running many subagents that each return detailed results can consume significant context» |
| N5 | Arreglo de una frase: sin plan | [BP] | «If you could describe the diff in one sentence, skip the plan.» |
| N6 | Lo dicho solo en el chat se pierde al compactar | [MEM] | «If an instruction disappeared after compaction, it was given only in conversation» |
| N7 | Reglas que chocan | [MEM] | «if two instructions contradict each other, Claude may pick one arbitrarily.» |
| N8 | Capturas viejas que se dejan de mandar | [PC] | «Claude can no longer see the removed images. If Claude needs one of them again, share it again.» |
| N9 | Al más grande, el resultado y no los pasos | [M] | «**Describe the outcome, not the steps**: hand it the result you want and let it plan the path.» |
| N10 | Un solo límite para todo; apagar herramientas | [U] | «your usage of all different Claude product surfaces (claude.ai, Claude Code, Claude Desktop) counts towards the same usage limit.» / «ask Claude not to search the web when you don't need current information» |

## C. Lo que no está en las guías

**Chat de claude.ai.** Las cinco guías son de Claude Code y de la API. Para el chat, lo único oficial que encontré es el centro de ayuda [U], [U2]:
- Los chats largos que se resumen solos gastan más del límite; sugiere empezar uno nuevo: «Longer conversations that trigger automatic context management consume more of your usage limit. Try starting a new conversation».
- Distinto de Claude Code: en el chat, el resumen guarda la historia entera para consultarla («Your full chat history is preserved»). Por eso la regla 9 lleva (CC).
- Esfuerzo en el chat [U]: «Choose a lower effort level for routine tasks that don't need Claude's most thorough responses. Higher effort uses more tokens.» y «Turn off this feature when you don't need Claude's enhanced reasoning for a particular task.» (el pensamiento extendido).
- Proyectos: instrucciones cortas y lo de cada tarea en el chat: «Keep your project instructions concise and focused on essential information.» y «Reserve task-specific instructions for the chat itself.»
- Juntar preguntas relacionadas en un mensaje: «If you have multiple related tasks or questions, group them in a single message.» [U2].
- No encontré:
  - cuántos mensajes o tokens marcan «abrí chat nuevo»;
  - si «ultrathink» sirve en el chat (la página lo describe como palabra clave de Claude Code);
  - si las instrucciones personales de claude.ai llegan a las sesiones de Claude Code en la web.

  Lo que sí llega seguro a Claude Code es el CLAUDE.md del repo o `~/.claude/CLAUDE.md` [MEM].

**Claude Code en la web y en la terminal** [W], [RC]:
- `/clear` no existe en la web: se abre sesión nueva desde la barra lateral. `/compact` y `/context` sí funcionan.
- `/model` y `/effort` llevan el valor escrito (por ejemplo `/effort high`), sin el selector de la terminal.
- En la nube, el compactado automático lo fija el entorno: agregar la variable no lo cambia.
- `/plugin` y `/resume` son solo de terminal.

**Lo que la app del celular no muestra** [MOB], [RC]:
- La app es cliente, no corre código. No permite elegir «Bypass permissions».
- Los comandos solo de terminal no funcionan.
- La página de control remoto dice que `/context` y `/usage` salen como texto desde el celular. En las sesiones de la nube, `/context` está confirmado; `/usage` no lo encontré.
- El contador de tokens junto al indicador de trabajo y la línea de estado son de la terminal. La documentación no dice si la app los muestra: para ver el consumo, `/context` o Ajustes > Uso en claude.ai.
- El esfuerzo que se elige desde el celular vale solo para esa sesión [M]: «The level applies to the current session only.»

**Aplicado a este proyecto:**

1. **Esfuerzo: te contradigo lo que decidiste el 12 oct.**
   - Lo que decidiste: «dale con xhigh todo bien, vos sabes mas que yo» (MEMORIA-CORTA). `.claude/settings.json` fija xhigh con `effortLevel` y con la variable `CLAUDE_CODE_EFFORT_LEVEL` (commits 4a38c2c y ec6e19d).
   - Lo que dicen las tres guías por modelo [G]:
     - El grande: «Start at `medium`, the default on [el grande]» y «Reserve `xhigh` and `max` for work where you've measured a quality gain.»
     - El rápido: la misma frase de reservar xhigh, y «run routine work at `high` or below, where it's rare.»
     - El más grande: «Start at the default effort level, `high`, then test the other levels».
   - Donde xhigh sí se defiende: en matemática, diseño y revisión. Con más esfuerzo el modelo «tested more edge cases and verified more of its work» [M].
   - Mi propuesta: xhigh solo para eso, y high para lo mecánico del rápido. `arranque-lunes.md` ya lo dice en la línea 15 («en high para lo mecánico»).
   - Para aplicarlo hay que tocar settings.json; hoy no se cumple y todo corre en xhigh. Con la variable fijada:
     - desde el celular no se puede elegir otro nivel: «Claude Code refuses a different pick from the effort control» [RC];
     - el esfuerzo de un subagente no la pisa: «overriding the session level but not the environment variable» [M]; «environment variable takes precedence over both» [SA].
   - Cómo se haría: quitar la variable y fijar el esfuerzo de cada agente al encargarlo. No está probado: con solo `effortLevel`, la prueba del 12 oct arrancó en medium. Si aceptás, la regla 19 suma «xhigh y máximo solo donde se midió que mejoran».
   - Confianza media: no hay medición propia.

2. **Memoria que se lee siempre (inferencia por analogía).**
   - Lo que pasa: el arranque (MEMORIA-CORTA.md) pide leer enteros ESTADO.md (307 líneas, 73 KB) y DECISIONES.md (44 KB), en cada sesión y después de cada compactado. Son unos 30 mil tokens, estimados a unos 4 caracteres por token; no está medido.
   - Por qué es analogía: las 200 líneas de [MEM] son para CLAUDE.md, no para archivos que un hook manda leer. Lo que sí aplica directo es [C]: el contexto que sobra cuesta en cada mensaje.
   - Esa lectura entera es el arreglo del error del 10 oct «La memoria no se cargaba» (ESTADO §7b). No hay que quitarla.
   - Propuesta: adelgazar ESTADO a lo vigente (la sección 0 y las reglas) y mover la historia a la bitácora.
   - Confianza alta en el costo; no está medido cuánto se pierde con menos.

3. **Verificar contra no recargar al más grande.** La regla 17 choca con dos consejos:
   - [M], para el más grande: «Skip the verification reminders».
   - [P]: «verification instructions carried over from prompts tuned for earlier models can cause over-verification, adding tokens and latency».

   Se queda: tu prioridad es errores antes que costo (regla 12).

4. Además: editar CLAUDE.md a mitad de sesión no cambia nada hasta sesión nueva o compactado («Editing them mid-session does not invalidate the cache, but the edit also doesn't apply.» [PC]).

## D. Fuentes

Todas son documentación oficial de Anthropic, o sea del fabricante. Sesgo: describen su producto con su mejor cara, empujan sus funciones y planes, y dan números de pruebas internas sin método publicado (por ejemplo «up to 30 percent» en [P]). Sirven para saber cómo funciona el producto, no para saber si conviene.

| Etiqueta | Página | Fecha de la página | Cómo se leyó | Evaluación |
|---|---|---|---|---|
| [P] | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | no trae | [V] curl, .md completo | Guía general de cómo pedir; mezcla consejos para todos los modelos con notas por modelo. |
| [BP] | https://code.claude.com/docs/en/best-practices | 6 oct 2026 | [V] curl, .md completo | La más útil para vos; pensada para la terminal (atajos de teclado). |
| [C] | https://code.claude.com/docs/en/costs | 11 oct 2026 | [V] curl, .md completo | Costos y tokens; los montos en dólares son de API, no de suscripción. |
| [M] | https://code.claude.com/docs/en/model-config | 8 oct 2026 | [V] curl, .md completo | Modelos y esfuerzo; muy detallada por versión, cambia seguido. |
| [PC] | https://code.claude.com/docs/en/prompt-caching | 8 oct 2026 | [V] curl, .md completo | Caché; técnica y precisa. |
| [SA] | https://code.claude.com/docs/en/sub-agents | 10 oct 2026 | [V] curl, .md (secciones de modelo, delegación, patrones y contexto) | Subagentes. |
| [MEM] | https://code.claude.com/docs/en/memory | 8 oct 2026 | [V] curl, .md (secciones de CLAUDE.md y problemas) | Memoria y CLAUDE.md. |
| [W] | https://code.claude.com/docs/en/claude-code-on-the-web | 9 oct 2026 | [V] curl, .md (búsqueda y sección de contexto) | Diferencias de la web. |
| [RC] | https://code.claude.com/docs/en/remote-control | 11 oct 2026 | [V] curl, .md (qué ve el otro aparato y limitaciones) | Comandos que sirven desde el celular. |
| [MOB] | https://code.claude.com/docs/en/mobile | 7 oct 2026 | [V] curl, .md completo | La app del celular. |
| [U] | https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work | 8 oct 2026 | [V] curl, HTML, texto del artículo | Centro de ayuda: límites del chat y de Claude Code. |
| [U2] | https://support.claude.com/en/articles/9797557-usage-limit-best-practices | 22 sep 2026 | [V] curl, HTML, texto del artículo | Centro de ayuda: cómo rendir el límite. |
| [G] | Guías por modelo: la del rápido, la del grande y la del más grande (se llega desde la tabla «Model-specific guidance» de [P]; sin enlace aquí porque cada dirección lleva el nombre del modelo) | no traen | [V] curl, .md (sección «Calibrate effort» de cada una; en la del más grande, también escritura y entrega) | Cada una vale para su modelo. Las tres piden empezar en el esfuerzo por defecto y subir solo con mejora medida (C.1). No se usan en el texto para pegar. |
| — | Skill `claude-api` (referencia empaquetada, en caché del 6 oct 2026) | 6 oct 2026 | leída en la sesión | Es de la API, no de Claude Code. Solo sirvió para cruzar datos: la caché se lee a cerca de 0,1 del precio y el esfuerzo se juzga por tarea terminada, no por pedido. |

Cómo se probó que las citas existen: un script sacó de este archivo todo lo que va entre comillas (96 frases) y buscó cada una, letra por letra, en el texto bajado (en las guías por modelo, también sin el formato de los enlaces). Las 80 en inglés aparecen tal cual; los corchetes marcan los nombres de modelo cambiados por el nivel. De las 16 en español, 3 son citas de archivos del repo y aparecen tal cual en MEMORIA-CORTA, arranque-lunes y ESTADO; las otras son frases de ejemplo o texto propuesto. Dos búsquedas puestas a propósito para fallar (la cita de la fila 5 buscada en [P] y la cita «You are charged for all thinking tokens generated» buscada en [C]) fallaron, como se esperaba.

## Cómo llegué aquí

- **Supuesto:** tus instrucciones personales las lee el chat de claude.ai y quizá Claude Code en la web. Por eso marqué con (CC) lo que solo vale en Claude Code.
- **Cómo verifiqué:** separé una por una las afirmaciones del 10 oct; son 24.
- **Dudas:** si «ultrathink» sirve fuera de la terminal; si las instrucciones personales llegan a Claude Code; cómo queda el esfuerzo en la nube sin la variable.
- **Sesgo pesado:** todas las fuentes son del fabricante. No hay medición independiente de nada de esto.
- **Skills (regla 11):** usé `claude-api` para cruzar caché y esfuerzo; ninguno más aplicaba.

No comprobado:
- No probado pegado en claude.ai ni en el iPhone.
- No comprobado que las instrucciones personales de claude.ai lleguen a Claude Code en la web (las reglas marcadas CC dependen de eso).
- No comprobado en la web ni en el chat: «ultrathink»; `/usage` en sesiones de la nube; el esfuerzo sin `CLAUDE_CODE_EFFORT_LEVEL` (C.1).
- Sin página que lo diga:
  - cuándo abrir chat nuevo en claude.ai (número o señal);
  - cuánto texto admiten las instrucciones personales.
- Ninguna página quedó bloqueada por la red.
