# Auditoría de las instrucciones · adenda (P041, con P036 y P044) · 29 oct 2026, 20:10Z

Hilo Revisión. Solo leí. Esta adenda cierra lo que P041 juntó y la auditoría de las 16:43Z no cubría: P036 (las instrucciones personales del 12 oct) y la fuente para contestarle a Wil lo de medium (P044).

## 1. P044: lo que dice la documentación sobre medium

Wil, 17:50:34Z: «todo esto, según lo que te pasé, hay que trabajarlo en Medium, y si hay algo, si no pasa, lo deja ahí… Por favor, confírmame».

**Respuesta corta:** sí en lo de medium como punto de partida. Pero la documentación lo pide para empezar y medir, no para todo. Y en lo de «si no pasa, lo deja ahí» es al revés: si la prueba no pasa, Claude sigue trabajando.

La fuente primaria es la documentación de Claude Code, `https://code.claude.com/docs/en/model-config`. La bajé hoy a las 20:07Z; según el servidor, su última modificación es del 29 oct, 20:04:18Z.
- «Opus 5.5 defaults to `medium`, one level below Opus 5's default of `high`. In Anthropic's testing, Opus 5.5 at `medium` matches or exceeds Opus 5 at `high` on coding and knowledge-work evaluations.»
- «When you move from Opus 5 to Opus 5.5, start at `medium` rather than carrying over the level you used on Opus 5.»
- La tabla de niveles dice:
  - `medium`: «fits day-to-day engineering work with a clear scope, such as implementing a new feature».
  - `high`: «Work where verification matters or edge cases are likely, such as fixing a bug in an existing codebase».
- «Claude at a higher level tested more edge cases and verified more of its work before answering… At a lower level, Claude returned a starting point sooner, which fits work where you review each result».

`https://code.claude.com/docs/en/best-practices`, bajada a la misma hora:
- «Give Claude something it can run that comes back pass or fail. Once it has that, it can keep going on its own and you don't have to watch.»
- La tabla «What you can stop doing» (lo que se puede dejar de hacer) es la versión oficial del artículo que pegó Wil. Dice, entre otras cosas:
  - «Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help».
  - la fila «Describe your architecture and file layout in `CLAUDE.md`», con la razón «Claude reads the repo itself».

**Lo que eso significa aquí:**
1. Hoy los hilos corren en high porque así está la configuración del project, no porque sea el valor por defecto de Opus 5.5 (que es medium).
2. Según la documentación, medium alcanza para construir algo con un alcance claro. High conviene para arreglar errores en código existente o cuando hay casos borde. Eso es casi todo lo que hace App: la cuenta, los céntimos, las hojas que ya existen.
3. «Si no pasa, lo deja ahí» no es lo que dicen. El ciclo es: Claude trabaja, corre la prueba, y si no pasa sigue («Not yet: keep going» en la imagen del artículo). Solo avisa cuando pasa, y muestra el comando y lo que devolvió.
4. Mi propuesta sigue siendo la de la auditoría (§5): medium primero en Tablero y en la directora, que tienen `pendientes-check.sh` como prueba que falla. Se mide una semana con el % semanal. App y la revisión de la matemática no bajan.

**Sesgo de la fuente:** es documentación del fabricante. La cifra «matches or exceeds» viene de sus propias pruebas y no publica el método. No hay medición independiente.

## 2. P036: las instrucciones personales del 12 oct

Archivo: `docs/investigacion/2026-10-12/instrucciones-wilmer.md`, de la rama de Diseño (commits f56d3768 y 2b76b0b4). Libro de decisiones, fila I1: «abierta: me pidió explicación o acción».

- **No se pegó (inferido).** La directora dice que las preferencias personales de Wil son «idénticas a las del 15 oct», y no traen el bloque de 23 reglas.
- **C.1 (xhigh de base) ya se resolvió.** El 13 oct salió `CLAUDE_CODE_EFFORT_LEVEL` y el esfuerzo pasó a la configuración del project (D012). Hoy la documentación va más lejos: Opus 5.5 parte de medium (sección 1).
- **C.2 (leer enteros ESTADO y DECISIONES al arrancar) ya no aplica así.** El arranque de hoy lee MEMORIA-CORTA y el handoff (paso 2 de las instrucciones del project).
- **Varias de las 23 reglas quedaron viejas según la tabla «What you can stop doing»:**
  - la 12 (subagentes para ahorrar contexto);
  - la 6 (énfasis en mayúsculas). La documentación ahora dice que el énfasis hace que Claude aplique la regla de más.
- **Siguen valiendo:**
  - la 17 (una prueba que pueda fallar y mostrar la evidencia);
  - la 18 (revisor en contexto nuevo, que solo marca lo que rompe lo pedido);
  - la 19 (esfuerzo según la tarea).
  
  Esas ya están en las instrucciones recortadas v2.

**Propuesta:** P036 se cierra como reemplazada por P041. I1 en el libro pasa a «reemplazada», con esta adenda como evidencia. Lo hace Diseño, porque el libro es suyo. No hace falta preguntarle nada a Wil: no se cambia nada que él haya aprobado. El bloque nunca se pegó, y lo que servía ya está en el texto recortado, que sí vuelve a él antes de aplicarse.

## 3. Estado de P041

- Hecho:
  - la auditoría (16:43Z);
  - el texto recortado v2, con Lista única y Salvaguardas palabra por palabra (16:45Z);
  - esta adenda.
- Falta, y no es de Revisión: que la directora le lleve a Wil el texto v2 y la respuesta de la sección 1. Lo que cambie en las instrucciones vuelve a Wil antes de aplicarse.
- Ojo: App sigue agregando pruebas a mano a la lista de `CLAUDE.md`. Lo hizo hoy en bfbfd0ce (19:03Z), que justo es la lista que la auditoría propone cambiar por «todas».

## Cómo llegué aquí

- Bajé las dos páginas en Markdown con curl y cité frases que están tal cual en el texto bajado.
- Supuse que «si no pasa, lo deja ahí» habla de la prueba. Si Wil quiso decir otra cosa (por ejemplo, «si medium no rinde, se queda en high»), la sección 1.3 no le contesta eso; la 1.4 sí.
- Que P036 no se pegó es inferido: se apoya en la nota de la directora.
