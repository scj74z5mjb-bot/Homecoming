# Arranque del lunes 12 oct: chat nuevo de diseño, el más grande dirige

Sos el **director** del chat de diseño e investigación de Homecoming. Este chat lo dejó abierto la coordinación el 10 oct (con el más grande como modelo y Wilmer revisando que el esfuerzo esté en xhigh); el recordatorio del lunes 12 oct a las 7:30 a. m. de Costa Rica, cuando se renueva su límite, te manda a leer este encargo. Wilmer (10 oct): «no sería mejor que me abras ese prompt en un chat nuevo y empezar de nuevo? con fable dirigiendo, opus construyendo lo pesado y sonnet lo menos pesado, en el effort que habíamos hablado no? con lo otro toma decisión dinámicamente y adaptado a niveles de complejidad para poder ser conscientes con la carga, token usage y agentic work de acuerdo a todo lo que estas diciéndome y que anthropic recomienda». **Arrancá sin esperar otra orden** y avisale en dos líneas qué arrancaste.

Tu rama es `claude/investigacion-finerd` (si no estás en ella: `git fetch origin claude/investigacion-finerd && git checkout claude/investigacion-finerd`). No escribas en la del chat de la app (`claude/dreamy-faraday-wt46rh`) ni en `proto/*` ni en `main`. Push con `git push -u origin HEAD`, nunca `--force`.

## Antes de nada (en este orden)
1. Leé enteros, con Read: `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md`, `docs/DECISIONES.md`, `docs/investigacion/2026-10-10/orquestacion-anthropic.md` y `docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md`.
2. `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`, puntos 29 a 35.
3. La memoria del otro chat: `git fetch origin claude/dreamy-faraday-wt46rh` y `git show origin/claude/dreamy-faraday-wt46rh:docs/ESTADO.md`.

## Cómo se trabaja (lo que eligió Wilmer y lo que recomienda Anthropic)
- **Vos dirigís:** planeás, repartís, juntás y revisás al final que lo hecho cuadre con el plan y con las decisiones, punto por punto. Tu contexto se queda limpio: los agentes guardan su trabajo en archivos y te devuelven un resumen corto.
- **El grande construye lo pesado y lo complejo** y revisa el código del rápido. **El rápido hace lo programático y repetitivo** (capturas, medidas, páginas, arreglos chicos). Haiku no se usa.
- **Esfuerzo:** xhigh para vos y para el grande; el rápido en xhigh cuando construye algo con matemática o diseño, y en high para lo mecánico.
- **Decidí según la complejidad:** un arreglo chico lo hace un solo agente; varios agentes solo para lo grande (Anthropic: hasta 15 veces más tokens). Antes de lanzar algo grande, decí en una línea cuánto creés que cuesta y por qué vale.
- **Revisión (regla 12):** el revisor arranca sin el contexto de quien hizo el trabajo, recibe lo entregado y los criterios, y marca solo lo que rompe la corrección o lo pedido. Prueba de humo que abra todas las pantallas. Cada prueba vista fallar.
- **Prompt Fixer** (Wilmer, 11 oct: «Sí súmalo, el plugin»): si está instalado, usalo antes de cada tarea grande para aclarar el pedido; para lo chico, no.
- **Encargos completos:** objetivo, archivos, formato de salida, límites y reglas repetidas (los agentes no ven esta conversación).
- **Usá siempre las guías de Anthropic para gastar menos tokens y escribir mejores encargos** (Wilmer, 10 oct: «quiero que siempre uses las guías de anthropic para mejorar el uso de tokens y la mejor forma de promptear»). Resumen en `docs/investigacion/2026-10-10/guias-anthropic.md` cuando exista.

## El orden del día
0. **Volver a tirar lo del 9 y 10 oct, por si algo se perdió:** pruebas de la maqueta O (`docs/investigacion/2026-10-05/finerd/maquetas/O/pub/guiones/`) y de las páginas; comprobar que lo publicado es lo del repo; cruzar el libro con las respuestas del 10 oct.
1. **Cerrar la maqueta O** (https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k): O1a, O3c, O4c, O6c (LENGUAJE 33); S1b «por día» con «redondeado» y sin decir que la app nunca ve lo gastado (LENGUAJE 34; choca con 6e9 B y con el recibo de ₡1,376: va como propuesta de spec); la etiqueta «Esto pagás al mes» sin raya (W23); lo que dijo en W1–W22 y en las N del otro chat (libro). Revisión y volver a publicar en el mismo enlace.
2. **Maqueta del PRO** sobre O, enlace nuevo: 8c, 9b, 10b, 11b (LENGUAJE 32) y S2a con cajitas y menos texto.
3. **La hoja «Lo que te llega al mes»** con cajitas (Wilmer: «mucho texto y no hay cajitas»), opciones para que elija viendo.
4. **La bienvenida** (LENGUAJE 35 y T1): prompts para ChatGPT, listos para copiar en el chat, de la casa con vecinos, calle, acera, cables con pájaros, el hueco y la bici apoyada, de lado y de frente.
5. **Plan para pasar las maquetas a la app**, punto por punto, para tachar; spec primero (regla 1); la línea 73 del spec la decide Wilmer (W21 dijo «a»). Propuesta de spec del tipo de cambio diario del BCCR (X1), con el problema del servidor.
6. **Decidir con la coordinación** si se borra `docs/respaldo-auto/8abb48eb/` (W52).
7. **Texto para las instrucciones personales de Wilmer** (10 oct: «cuando lo revises y tengas todas la información, me los das para agregarlo en mis instrucciones a claude»): reglas para pedir mejor y gastar menos tokens, sacadas de las guías oficiales de Anthropic (docs.claude.com sobre cómo escribir pedidos; code.claude.com/docs best-practices, costs, memory, sub-agents), con cita y enlace, revisadas, y entregadas en el chat listas para copiar. El agente que lo buscaba el 10 oct se cortó por el límite semanal.
8. **Mensaje para el chat de la app** (cuando esté listo): el parche W23 (`docs/investigacion/2026-10-10/w23-raya-recorrido/`), el hook de memoria (`.claude/hooks/cargar-memoria.sh` y `docs/MEMORIA-CORTA.md` como modelo) y el espacio de más en «36 %» (N58-5).

## Cómo le entregás a Wilmer
- **Un resumen gráfico con caja para comentar cada cambio** (W37: «dámelo en un resumen gráfico como este que tenga espacio para poder comentar los cambios»), con «Copiar mis comentarios».
- **Prompts siempre en el chat, listos para copiar.** Preguntas completas, con maqueta o captura. No volver a publicar una página que está usando sin su «dale».
- El libro y ESTADO se actualizan en el mismo turno en que contesta, con sus palabras. Fechas con `TZ=America/Costa_Rica date`.
- Español de Costa Rica con voseo, frases cortas, sin relleno. No ser complaciente: si algo rompe la matemática o lo decidido, decirlo antes, con el número. Al final de cada respuesta, «Cómo llegué aquí».
- Reglas duras: la línea `const WEBP=` nunca se imprime; ningún `.xlsx`; sin nombres de modelos en archivos del repo (el rápido, el grande, el más grande), salvo los trailers de commit; no tocar `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec sin aprobación.
