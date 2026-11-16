---
name: revisores-con-su-tipo-de-agente
description: Los revisores se lanzan con subagent_type revisor-entrega (o revisor-iphone); desde el 20 oct revisor-entrega va con model fable y esfuerzo escrito; Revisión sigue en Opus xhigh
metadata:
  type: feedback
  modified: 2026-10-20T02:32:03.664Z
---

Cada revisión independiente se lanza con `subagent_type: "revisor-entrega"` (o `"revisor-iphone"` para pantallas) y `effort` escrito en la llamada. **Desde el 20 oct 02:31Z (directora):** revisor-entrega corre con `model: "fable"`. Así cada entrega tiene la mirada de otro modelo (regla 12 de CLAUDE.md, «otro modelo») y la de Opus en Revisión (xhigh). A Wil le gusta que Fable y Opus miren por separado.

**Why:** el 20 oct un revisor-entrega con opus avisó que era el mismo modelo que el autor, así que no cumplía «otro modelo». Antes (13 oct), las revisiones con `general-purpose` tenían Write y Edit, y no eran de solo lectura.

**How to apply:** si el tipo de agente no existe en la sesión, decirlo en el reporte en vez de caer en silencio a `general-purpose`. En cada reporte poner la hora UTC, el id de la llamada, el modelo y el esfuerzo. El esfuerzo que el revisor dice de sí mismo es su propio informe, no una prueba. Ver [[lecciones-de-revision]] si existe.
