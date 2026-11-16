---
name: v8-persona-nueva
description: Recorrido de la v8 con 4 agentes sin contexto haciendo de personas nuevas (14 nov 2026): dónde está el informe, cómo se manejó el teléfono y qué salió
metadata:
  type: project
  modified: 2026-11-14T09:59:29.080Z
---

- Informe: `/mnt/project-files/revision/2026-11-14-v8-persona-nueva.md` (capturas e informes crudos en la carpeta del mismo nombre). Rama lni42k, commit 0ed1af8c, sin la capa del reacomodo. Revisado por un revisor independiente (high, 09:52Z); las correcciones ya están aplicadas.
- Método reusable: `driver.cjs` (navegador que queda abierto y recibe órdenes por HTTP; cada orden devuelve una captura y la lista de lo que se puede tocar) + `hc` (cliente con curl y jq). Se cerró con la orden quit y kill por PID, nunca con pkill. Los scripts quedaron en el scratchpad del hilo (se pierden); para repetirlo, rehacerlos según esta nota.
- Lo más pesado: no hay términos ni privacidad (4 de 4); el saldo baja dos veces si «¿Cuánto debés hoy?» ya traía el pago (2 de 4); ingreso semanal o variable y deudas sin cuota no entran (E bloqueado); día 15 y 20 % fijos en la deuda de la bienvenida; USD guardados como ₡ sin aviso; las 40 h y 173 h fijas las notaron 3 de 4 (el spec dijo «se mira en la beta»).
- Agentes ≠ personas: los conteos no son tasas.

**Why:** Wil preguntó «qué más»; la directora pidió ver la app como alguien que nunca la vio.
**How to apply:** no repetir estos hallazgos en otra ronda; repartir a App (mate: puntos 2, 3, 10) y a Diseño. Ver [[v8-reacomodo-por-area]], [[v8-galeria-estados]].
