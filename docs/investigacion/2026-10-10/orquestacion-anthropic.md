# Cómo orquestar agentes según Anthropic, y los roles que eligió Wilmer (10 oct 2026)

Wilmer (W53): «el director y organizador - fable / el que construye lo pesado y complejo - opus / y para programatico, repetitivo y código que luego opus va a revisar - sonnet / revisalo con lo que hemos conversado acerca de la documentación de anthropic y la forma en que se debe de orchestrar, lo analizas y seguimos los pasos de anthropic».

## Qué dice Anthropic (citas traídas por un agente el 10 oct; las páginas pasan por un resumidor, verificar antes de citar textual)
1. **Director y trabajadores** (anthropic.com/engineering/building-effective-agents): un modelo central divide la tarea, la reparte y junta los resultados; sirve para «productos de código que hacen cambios complejos en varios archivos». Empezar por lo más simple y sumar complejidad solo cuando hace falta.
2. **Cuesta mucho más** (anthropic.com/engineering/multi-agent-research-system): varios agentes usan unas 15 veces más tokens que un chat; vale solo si la tarea vale eso. El código se paraleliza menos que la investigación. Para tareas en secuencia o en el mismo archivo, una sesión o subagentes rinden más (code.claude.com/docs/en/agent-teams).
3. **Modelo según la tarea** (code.claude.com/docs/en/costs y sub-agents): el modelo rápido hace bien la mayoría del código; el grande para decisiones de arquitectura y razonamiento de varios pasos. Cada subagente puede llevar su modelo. No hay una regla de que el más grande siempre planee y revise: es por costo y dificultad.
4. **Revisión** (code.claude.com/docs/en/best-practices): lo que importa es que el revisor arranque **sin el contexto** de quien hizo el trabajo, con los criterios claros, y que marque solo lo que afecta la corrección o lo pedido. No dice que tenga que ser otro modelo.
5. **Encargos completos** (multi-agent-research-system, sub-agents): cada subagente necesita objetivo, formato de salida, herramientas y límites; no ve la conversación, así que las reglas se repiten en el encargo.
6. **Director con contexto limpio** (effective-context-engineering, sub-agents): los subagentes devuelven un resumen corto y guardan su trabajo en archivos; para proyectos largos, notas de avance más git entre ventanas de contexto nuevas (effective-harnesses-for-long-running-agents).

## Cómo cuadra con lo que eligió Wilmer
- **Sí cuadra:** director que planea y reparte (el más grande), el grande para lo pesado y complejo, el rápido para lo repetitivo y programático, y una revisión aparte. Es el patrón de director y trabajadores con modelo según la dificultad.
- **Tres ajustes para seguir a Anthropic:**
  1. **El director es el modelo del chat**, no un agente más: en el chat nuevo, elegir el más grande como modelo de la conversación. Mientras el lunes corra en este chat, el más grande planea y revisa como agente.
  2. **La revisión vale por el contexto limpio y los criterios**, más que por el modelo: el revisor recibe solo lo entregado y los criterios, y marca solo lo que rompe la corrección o lo pedido (menos ruido). Se mantiene la regla 12 de que sea otro modelo.
  3. **No todo necesita varios agentes:** un arreglo chico lo hace un solo agente (cuesta hasta 15 veces menos). Varios agentes solo para lo grande. Y los chats cortos: el director con contexto enorme se equivoca más.
