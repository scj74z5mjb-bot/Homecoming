# El latido de tokens y los skills para mejorar pedidos

Fecha: 2026-10-11. Pedido de Wilmer: un monitoreo que gaste casi nada, que ayude a gastar menos o avise cuándo pasarse a un chat nuevo, y buscar el mejor skill o plugin para mejorar prompts.

## 1. El latido de tokens

### Qué hace
Un hook de `UserPromptSubmit` (corre cada vez que Wilmer manda un mensaje). Es un script de shell con `jq`; **no llama a ningún modelo**, así que no gasta tokens. Tarda unos 45 ms con el transcript real de 101 MB, y 138 ms con uno falso de 58 MB.

1. Recibe por la entrada estándar `session_id` y `transcript_path` (la documentación oficial de hooks los lista entre los campos comunes de todos los eventos).
2. Lee solo el final del transcript (`tail -n 300`; si no encuentra nada, `tail -n 3000`) y toma el **último mensaje del asistente con `usage`**. Ignora los de subagentes (`isSidechain`) y los que traen 0 tokens.
3. Tamaño del contexto = `input_tokens + cache_read_input_tokens + cache_creation_input_tokens`. Los nombres de los campos se confirmaron en el transcript real de esta sesión.
4. Si pasa un umbral y no avisó hace poco, devuelve un JSON con `systemMessage` (para Wilmer) y `hookSpecificOutput.additionalContext` (una línea para el modelo). El aviso es de una línea, muy por debajo del tope de 10,000 caracteres.
5. Ante cualquier falla (sin `jq`, sin archivo, JSON roto, sin `usage`) sale callado con código 0. Nunca bloquea el mensaje.

Archivos:
- `.claude/hooks/latido-tokens.sh` — el hook.
- `.claude/hooks/probar-latido.sh` — la prueba.
- `.claude/settings.json` — se agregó solo el bloque `UserPromptSubmit` (timeout 5 s); `PreToolUse`, `SessionStart` y `PreCompact` quedaron idénticos (comparados con `diff` contra la copia de antes).

### Umbrales y avisos

| Contexto | Qué pasa | Frecuencia máxima |
|---|---|---|
| menos de 250,000 | nada (cero salida) | — |
| 250,000 a 500,000 | amarillo: «Este chat ya pesa unos {N} mil tokens: cada mensaje los vuelve a leer. Al terminar esta tarea conviene cerrar (ESTADO, libro y commit) y abrir uno nuevo.» | una vez cada 20 mensajes |
| más de 500,000 | rojo: «Este chat pesa {N} mil tokens. Cerralo en el próximo punto natural y abrí uno nuevo con docs/ARRANQUE-CHAT-NUEVO.md.» | una vez cada 5 mensajes |

Detalles de la frecuencia: el primer mensaje que pasa el umbral avisa de una vez; después el amarillo vuelve en el mensaje 21 y el rojo en el 6. Si el chat pasa de amarillo a rojo, el rojo avisa enseguida. Si ya está en rojo y el rojo avisó hace poco, no baja a mostrar el amarillo.

El conteo de mensajes y el último aviso se guardan en `~/.claude/latido-tokens/<session_id>` (una línea, tres números), fuera del repo. En un contenedor nuevo ese archivo no existe y el primer mensaje pesado avisa de nuevo; es lo esperado.

### Cómo cambiar los umbrales
Están arriba de `latido-tokens.sh`:

```
AMARILLO=${LATIDO_AMARILLO:-250000}
ROJO=${LATIDO_ROJO:-500000}
CADA_AMARILLO=${LATIDO_CADA_AMARILLO:-20}
CADA_ROJO=${LATIDO_CADA_ROJO:-5}
```

Se cambia el número después de `:-`. También se pueden pasar por variable de entorno (`LATIDO_AMARILLO=400000`), que es lo que usa la prueba. Para apagarlo: borrar el bloque `UserPromptSubmit` de `.claude/settings.json`.

### La prueba y su resultado
`.claude/hooks/probar-latido.sh` arma transcripts falsos en una carpeta temporal y un estado aparte; no toca el estado real. Resultado: **24 de 24 pasan**. Cubre:

- 100,000 → callado; 300,000 → amarillo; 700,000 → rojo.
- El amarillo no se repite en los mensajes 2 a 20 y vuelve en el 21; el rojo no se repite en 2 a 5 y vuelve en el 6.
- Bordes exactos: 249,999 callado; 250,000 amarillo; 500,000 todavía amarillo; 500,001 rojo.
- Suma los tres campos; gana el último mensaje (antes 700 mil, ahora 100 mil → callado); ignora subagentes.
- Sin archivo, archivo vacío, líneas rotas, sin `usage`, sin `transcript_path`, entrada vacía, entrada que no es JSON → callado, código 0.
- Velocidad bajo 1 segundo con un transcript de 58 MB, y que igual avisa.
- El JSON es válido, trae `hookEventName: UserPromptSubmit`, `additionalContext`, y el aviso mide menos de 300 caracteres.

**Cómo se vio fallar** (la prueba tiene que poder fallar):
1. Con `LATIDO_AMARILLO=400000` fallan 5 pruebas (el caso de 300 mil deja de avisar, y también 250,000, la suma y el transcript grande).
2. Con una copia del hook donde `CADA_AMARILLO` se cambió por 1: fallan «300 mil, mensaje 2: no se repite» y «amarillo repetido antes de tiempo».
3. Con una copia sin el filtro de subagentes: falla «ignora mensajes de subagentes».

Estas tres roturas las hice yo mismo (misma persona que escribió la prueba). Regla 12 pide que no la diseñe solo quien hizo el trabajo: falta el paso por el revisor independiente.

### Contra el transcript real de esta sesión
`/root/.claude/projects/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957.jsonl` (101 MB): último contexto medido, **751 mil tokens → daría hoy el aviso rojo**: «Este chat pesa 751 mil tokens. Cerralo en el próximo punto natural y abrí uno nuevo con docs/ARRANQUE-CHAT-NUEVO.md.» Una segunda corrida inmediata sale callada (el rojo ya avisó).

### Lo que no está comprobado
- **Que Wilmer vea el `systemMessage` en pantalla.** La documentación dice que `systemMessage` es un aviso para el usuario en todos los eventos, pero la sección de `UserPromptSubmit` no lo menciona y solo dice que `additionalContext` no se ve en el chat. No lo pude probar desde dentro de este turno. Si en su pantalla no aparece, el aviso igual le llega al modelo por `additionalContext`, y el modelo se lo puede decir. Hay que mirar con el próximo mensaje de Wilmer.
- **Que el hook dispare en vivo.** Lo comprobé con la misma línea de comando que quedó en `settings.json` y con `CLAUDE_PROJECT_DIR`, pero `UserPromptSubmit` no se puede disparar desde dentro del turno. Si no aparece nada en el primer mensaje, abrir `/hooks` una vez (o reiniciar) para que lea la configuración.
- **Que el transcript no se atrase.** La documentación avisa que el transcript se escribe asincrónicamente. Como el hook lee el último mensaje del asistente (de la respuesta anterior), el atraso no cambia el número de forma importante.
- El umbral es absoluto (250 mil y 500 mil), no un porcentaje de la ventana de contexto. Son umbrales del encargo, no medidos contra el límite real de Wilmer.

### Para gastar menos (de la documentación oficial de costos)
Cada mensaje vuelve a enviar toda la conversación; el caché la lee barata, pero sigue contando. Lo que más ayuda: `/clear` entre tareas sin relación (antes `/rename`, después `/resume` para volver), `/usage` para ver el gasto de la sesión y qué skills, subagentes y plugins consumen más, `/compact` con instrucciones de qué conservar, pedidos específicos («agregá validación en la función X del archivo Y» en vez de «mejorá esto»), modo plan (Shift+Tab) para tareas grandes, y delegar a subagentes lo que produce mucha salida. También: el primer mensaje después de una pausa larga reprocesa todo el contexto (el caché dura una hora en suscripción).

## 2. Skills y plugins para mejorar prompts

### Cómo busqué
- Búsqueda de plugins (catálogo «Anthropic Directory»): `prompt engineering`, `prompt improver`, `prompt optimization`, `token usage`, `context management`, `improve prompts`, `writing prompts`, `session cost`.
- Búsqueda en los skills de su cuenta (`SearchSkills` y `ListSkills`): la búsqueda por esos términos no devolvió nada; su lista tiene 15 skills y ninguno es de prompts.
- Plugins instalados en su cuenta (`ListPlugins`): ninguno. **Todos los candidatos de abajo están sin instalar (`enabled: false`) y no instalé nada.**
- Documentación oficial de costos de Claude Code y la herramienta de mejora de prompts de Anthropic.
- Limitación: de los plugins solo vi la ficha del catálogo (descripción, componentes, nivel de alcance). **No leí su código ni sus instrucciones**, y los de la comunidad entran por «directory_review», no por una auditoría mía. Las fichas no traen número de instalaciones.

### Candidatos

| Candidato | Qué hace (una línea) | De quién | ¿Instalado? | ¿Sirve a Wilmer? |
|---|---|---|---|---|
| **Prompt Fixer** 1.0.2 | Convierte un pedido flojo en uno preciso que Claude Code ejecuta de una pasada, haciendo antes unas pocas preguntas | Comunidad (Shakeel Mohun) · alcance «contained» | No | Es el que mejor calza con «asumes mucho»: fuerza aclarar antes. Cuesta una ronda extra de preguntas. |
| **Prompt Optimizer** 1.1.0 | Mejora un borrador y devuelve un solo prompt; nunca ejecuta la tarea | Comunidad · «contained» | No | Genérico («cualquier IA»); útil para redactar, pero Claude ya aclara y discute sin plugin. |
| **SweetPrompt** 0.6.0 | Compila un pedido desordenado en un prompt de Claude Code anclado al código (`quick` y `deep`) | Comunidad (Brett Olmstead) · «privileged» | No | Lo más cercano a este repo, pero pide permisos altos y lee el código: más superficie para un beneficio dudoso. |
| **Prompt Tightener** 1.0.0 | Revisa y reescribe prompts y prompts de sistema más cortos y claros, y mide el ahorro de tokens | Comunidad · «contained» | No | Sirve para recortar `CLAUDE.md` o los agentes, **no** para los pedidos del día a día. El `CLAUDE.md` es de reglas duras: un recorte automático puede perder una. |
| **Prompt-enhancer-pack** 2.0.0 | Reescribe solo los pedidos vagos antes de que Claude responda (`/enhance`…) | Comunidad · «privileged» | No | **No.** Reescribir cada pedido en silencio agrega tokens y puede cambiar lo que Wilmer quiso decir. |
| **Promptize** 0.1.1 | Convierte un pedido vago en un prompt estructurado y revisable antes de correr nada | Comunidad · «privileged» | No | Versión 0.1: muy nuevo. |
| **Prompeteer**, **AirPrompter**, **GodPrompt** | Generadores de prompts o bibliotecas con servidor externo (MCP «remote») | Comunidad | No | **No.** Mandan texto a un servicio de terceros; en este repo hay planes y datos del producto. |
| **token-usage** 0.6.1 | Reparte el gasto de tokens por comando, skill, agente y modelo, con historial | Comunidad (Craig Fletcher) · «remote» | No | Lo que ya hace `/usage` (atribución por skill, subagente, plugin y servidor MCP). No suma. |
| **token-saver** 0.2.0 | Instantáneas de la conversación y base de preguntas entre sesiones | Comunidad · «privileged» | No | Duplica lo que ya hacen `ESTADO.md`, `BITACORA.md` y los hooks de memoria, con más riesgo de contradecirlos. |
| **Token Weather Usage** 3.10.7 | Una línea sobre el prompt: contexto, límites de 5 h y 7 días, caché, costo | Comunidad · «privileged» | No | Sería la versión «siempre visible» del latido. No hace falta si el latido funciona; se puede mirar si Wilmer quiere verlo continuo. |
| **Engineering** 1.2.0 | Revisión de código, arquitectura, incidentes, documentación | **Anthropic** | No | No es de prompts. |
| `skill-creator` (ya en su lista) | Crear y mejorar skills y su descripción | Anthropic | Sí (disponible) | No mejora pedidos. Sirve para el día en que se quiera un skill propio. |
| Herramienta de mejora de prompts de la consola de Anthropic | Reescribe un prompt con técnicas de ingeniería de prompts | **Anthropic**, oficial | No es plugin: función web de la consola de desarrolladores | Es para prompts de una app que llama a la API, no para hablar con Claude Code. |

### Recomendación
**Ninguno para instalar hoy.**

1. Ninguno es de Anthropic ni es un estándar que se reconozca como el mejor: todos son de la comunidad, nuevos (de las últimas semanas, versiones 0.x–1.x) y sin número de instalaciones. No hay uno claramente mejor; no voy a inventar un ganador.
2. Lo que Wilmer quiere (que los pedidos salgan mejor y gastar menos) lo resuelven más los hábitos de arriba y el latido que un plugin. Un mejorador de prompts **agrega** una ronda (y tokens) antes de cada tarea; solo ahorra si evita repetir trabajo.
3. Varios piden permisos «privileged» o mandan texto a servidores de terceros, y este repo tiene datos del producto.

**Si Wilmer igual quiere probar uno:** **Prompt Fixer**, porque está hecho para Claude Code, su alcance es «contained» y su método (preguntar antes de ejecutar) ataca el problema que Wilmer nombró el 2 de octubre: «asumes mucho». Reglas del repo: probarlo primero en un chat de prueba, no en el que Wilmer usa; leer su `SKILL.md` completo antes de activarlo (yo no lo leí) y pasarlo por `revisor-entrega`; y medir con `/usage` si el chat de prueba gastó menos en tareas parecidas. Si no se nota ahorro ni menos correcciones en una semana, se quita.

Alternativa sin terceros: pedir a Claude (con el skill `skill-creator`, que ya está) un skill propio de tres preguntas fijas antes de cada tarea grande (qué cambia, qué no se toca, cómo se comprueba). Cuesta menos que un plugin ajeno y se escribe con las reglas de Homecoming. No lo hice: no estaba pedido.

## Cómo llegué aquí
- Supuse que «latido» es el aviso por tamaño de contexto y no un cobro por dinero; que 250 mil y 500 mil son los umbrales finales (los dio el encargo) y que alcanzan tokens absolutos.
- Dudo de que el `systemMessage` se vea en la pantalla de Wilmer (ver arriba). Es lo primero que hay que mirar.
- Sobre los plugins: juzgué por la ficha del catálogo, no por su código. La recomendación de «ninguno» es una opinión con esa limitación; lo que la sostiene son los costos y permisos, no una prueba de que sean malos.
- Sesgo posible: me inclino a no instalar cosas; si Wilmer prefiere probar, Prompt Fixer es mi elección.

Fuentes: documentación oficial de hooks (code.claude.com/docs/en/hooks) y de costos (code.claude.com/docs/en/costs), ambas de Anthropic, fiables para este tema (la de hooks es larga y leí solo los primeros 200,000 de 266,639 caracteres); anuncio y ayuda del mejorador de prompts de la consola (claude.com/blog/prompt-improver, claude.com/resources/articles/prompt-improver), oficial pero de 2024; catálogo «Anthropic Directory» vía la herramienta de búsqueda de plugins (solo fichas).
