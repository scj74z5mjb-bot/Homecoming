# Guías de Anthropic para pedir mejor y gastar menos tokens (10 oct 2026)

Wilmer (10 oct): «quiero que siempre uses las guías de anthropic para mejorar el uso de tokens y la mejor forma de promptear. es más cuando lo revises y tengas todas la información, me los das para agregarlo en mis instrucciones a claude».

Citas traídas de las páginas por un agente (5 páginas leídas). Fuentes:
- [P] platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- [BP] code.claude.com/docs/en/best-practices
- [C] code.claude.com/docs/en/costs
- [M] code.claude.com/docs/en/model-config
- [PC] code.claude.com/docs/en/prompt-caching

1. **Pedir:** dar contexto como a un empleado nuevo y decir por qué [P]; ejemplos cuando importa la forma [P]; textos largos arriba y la pregunta abajo [P]; decir qué hacer en vez de qué no hacer [P]; nombrar archivos y restricciones concretas [BP].
2. **Sesiones:** limpiar o abrir sesión nueva entre tareas que no tienen que ver [BP]; si hubo que corregir lo mismo más de dos veces, empezar de nuevo con un pedido más específico [BP]; con el spec listo, ejecutarlo en una sesión nueva [BP]; pasar el estado por archivos y git [P]; CLAUDE.md corto, menos de 200 líneas [C][BP].
3. **Tokens:** el contexto viejo cuesta en cada mensaje [C]; pedidos vagos («mejorá todo») hacen revisar todo [C]; subagentes para explorar, devuelven resúmenes [BP]; el modelo rápido hace bien la mayoría del código y el grande va para arquitectura y razonamiento de varios pasos [C]; elegir modelo y esfuerzo al empezar la sesión [PC]; la caché dura una hora en la suscripción, después se reprocesa todo [C].
4. **Verificar:** darle a Claude una prueba que pueda correr (pruebas, captura para comparar) [BP]; que muestre evidencia en vez de afirmar [BP]; revisor en contexto nuevo que marque solo lo que afecta la corrección o lo pedido [BP].
5. **Esfuerzo:** bajo para intercambios rápidos que uno revisa; alto cuando la verificación importa; máximo tiende a pensar de más [M]; el pensar se cobra como salida [C]; «ultrathink» en el pedido pide pensar más en ese turno (Claude Code) [M].

**No cubierto:** consejos propios del chat de claude.ai (Proyectos, cuándo abrir chat nuevo, esfuerzo en el chat) y diferencias entre Claude Code en la web y en la terminal (`/clear` no existe en la web: se abre sesión nueva).
