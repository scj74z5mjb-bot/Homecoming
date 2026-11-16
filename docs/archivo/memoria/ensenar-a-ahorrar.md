---
name: ensenar-a-ahorrar
description: Hoja «¿Querés ahorrar? Acá te ayudo» (6bz, en v7.107) y sugerencia de cuánto apartar (6bz.7, P110 aprobada con condición, construida 6 nov)
metadata:
  type: project
---

Pedido de Wil, 6 nov 05:14:09Z (cmsg_0133ZathTTJuAGqCPyYETvPG6CpXLBTTCEYppWDwPFH24j). Wil eligió la opción A con el sí de 05:52:37Z. Título: «¿Querés ahorrar? Acá te ayudo» (05:43Z).

**Construida (6 nov ~07:00Z):**
- Rama `claude/project-thread-vyayfo` sobre origin/proto/v7105, no sobre beta-prueba (que estaba en la v7.103).
- Commits: 05ba695e spec 6bz, 062cd1d5 código, 27ea0faa fila 1 a 17 px, 716f1639 prueba `pruebas/v6bz/ahorrar.py` (otro agente; falla con la v7.105; 564/564 con la rama y con la letra angosta), 05a3d234 CLAUDE.md.
- Revisor Fable high: se puede entregar.
- El caché NO está subido: App lo sube al unir. El coordinador ya tiene el aviso para App.
- Fotos: /mnt/project-files/diseno/ahorro-ensenar-6nov/construida/. No probado en iPhone.

**Dudas para Wil (no bloquean):**
1. Sin lo básico anotado, la hoja dice «la barra sube» y «Primero una semana de lo básico», pero no hay barra.
2. El monto de la fila 1 no dice «al mes».

**Sugerir cuánto ahorrar (P110, spec 6bz.7):** Wil 13:28:59Z «J, L, N, Q, siempre y cuando los numeros y escenarios probados cuadren»; 14:57:29Z «1b» (se mueve con Hoy) y «2c» (quincena de 6an en otra tanda), confirmado 14:58:42Z.
- Regla: S = min(ceil(lo básico/6 a miles), floor(D/2 a miles)), D = leftNow() + ahorro al mes redondeado. Sin fecha si n > 12. Botón abre «Ahorro al mes» con el monto escrito.
- Commits en `claude/project-thread-vyayfo`: a5184ea4 código, 915c8227/3bc19a38/35629a0f corrección de la Revisión (D = leftNow, no freeCash), 8bebb9e4 y 029bfdca dos referencias independientes (0 diferencias en 2000), 4ab919d3 prueba de pantalla de otro agente (2345/2345; falla 877 sin la sugerencia).
- Revisión xhigh: cuadra al colón con Hoy, Tu plata, «Tu mes», «Siguiente paso». Fable high: «se puede entregar»; único hallazgo, la raya bajo la fila 1 (CSS) en el caso «subir a».
- Conocido: con quincena 60/40 «Esta quincena» puede quedar en «te falta» (6an, 2c). Sin iPhone ni WebKit.
- 6fb25bb3: raya bajo la fila 1 (hallazgo de Fable). Pruebas finales en verde con las dos letras; coordinador avisado 6 nov 16:08Z para que App una.
- Fotos (con cah_ll1/2/3 y el caso 1b): /mnt/project-files/diseno/ahorro-ensenar-6nov/sugerir/. Caché lo sube App.

**Why:** la revisión del 6 nov encontró que «antes de gastar» sin orden puede llevar a mora.
**How to apply:** todo texto de ahorro sigue el orden lo básico → deudas → ahorro, y pide liquidez. `tip37`/`tip53` tienen la misma ambigüedad. Ver [[pendientes-lista-unica]].
