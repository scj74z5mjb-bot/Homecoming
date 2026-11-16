---
name: revision-auditoria-instrucciones
description: Auditoría de instrucciones del project y CLAUDE.md (29 oct): en un hilo no corre .claude/, main sin protección en GitHub, choque Fable, recortes propuestos
metadata:
  type: project
  modified: 2026-10-29T16:43:59.193Z
---

- Informe 29 oct 16:43Z: `revision/auditoria-instrucciones-2026-10-29.md`; recortes en `revision/auditoria-instrucciones-recortadas-2026-10-29.md` (project 14,443 → 7,773 B) y `revision/auditoria-claude-app-recortado-2026-10-29.md` (CLAUDE.md App 27,998 → 4,293 B). Pedido de la directora con el «Si» de Wil 16:35:09Z.
- Medido: en un hilo no se cargan agentes ni skills de `.claude/` (init del hilo App 29 oct 09:36Z; este hilo arranca en main sin `.claude/`). Hooks: inferido que tampoco. Los «candados» no-main.sh y enlace-de-wilmer.sh no protegen hilos.
- `main` "protected": false en GitHub (list_branches 29 oct). Propuesto: protección de rama que pone Wil.
- Choque: texto dice Fable solo asesor y revisor opus; práctica y memoria usan revisor fable high. Recomendé Fable solo antes de beta-prueba.
- Los Pendientes del CLAUDE.md viejo no se borran sin pasar por PENDIENTES.md (salvaguarda 1).

Ver también [[revision-matematica-presupuesto-v780]].
