---
name: modelo-de-respaldo
description: Wil quiere que se vigile y se le avise cuando un hilo cae solo al modelo de respaldo (p. ej. Opus 5.5 → Opus 5)
metadata:
  type: feedback
---

3 nov 2026 16:06Z: en el hilo Narrativa, Opus 5.5 dio error 500 no reintentable y el sistema pasó solo a Opus 5 (respaldo configurado). Wil preguntó «¿Por qué tuvimos que usar opus 5?» y después «Ok ojito con eso» (16:20Z).

**Why:** Wil eligió el modelo a propósito (hilos en Opus, revisión Fable, Revisión Opus xhigh); un cambio silencioso rompe esa elección sin que él lo sepa.

**How to apply:** después de un trabajo largo, revisar `get_session` (configured_model vs external_metadata.last_served_model) o los avisos model_fallback del registro. Si un entregable, la matemática o una revisión corrió en el respaldo, decírselo a Wil en el mismo mensaje del resultado y ofrecer repetir esa parte en el modelo correcto. Ver [[revisores-con-su-tipo-de-agente]].
