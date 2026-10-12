# Skills de Matt Pocock

**En esta rama (la de la app, `claude/dreamy-faraday-wt46rh`) solo está el skill `handoff`**, con la licencia. Los otros 26 viven en la rama de diseño (`claude/investigacion-finerd`); lo que sigue describe la copia completa de esa rama.

Copia de los 27 skills de https://github.com/mattpocock/skills (licencia MIT, ver `LICENSE-mattpocock-skills.txt`), versión del plugin 1.3.1, bajada el 2026-10-12 de `raw.githubusercontent.com`. Comparada archivo por archivo con el original por la segunda revisión; falta nada conocido (el árbol completo no se pudo listar: la API de GitHub estaba bloqueada).

- Copia a mano (archivos editables), no el plugin: no se actualiza sola. Para actualizar, volver a bajar y comparar.
- **Cambiado respecto al original:**
  - `handoff/SKILL.md`: guarda en `docs/handoff/`, español, apunta al paso 2b de `docs/ARRANQUE-CHAT-NUEVO.md`.
  - `code-review`, `prototype`, `domain-modeling` y `research`: se agregó `disable-model-invocation: true` para que no se carguen solos (chocan con la regla 12, el spec primero, y crean archivos sin preguntar). Se pueden pedir a mano.
  - Todo lo demás está tal cual, incluido `diagnosing-bugs/scripts/hitl-loop.template.sh`.
- Siguen cargándose solos: `tdd`, `pr`, `grilling`, `wizard`, `codebase-design`, `diagnosing-bugs`, `writing-for-agents`. `tdd` puede hacerle preguntas técnicas a Wilmer; `pr` solo da forma a un cuerpo de PR (no lo crea).
- `setup-matt-pocock-skills` no se ha corrido: edita `CLAUDE.md` y crea etiquetas con `gh`. No correrlo sin avisarle a Wilmer.
- Para revisar entregas se usa `revisor-entrega` (otro modelo, regla 12), no `code-review`.
- No comprobado: que claude.ai o el celular muestren `/handoff`; en esta sesión de Claude Code los skills sí aparecieron en la lista.
