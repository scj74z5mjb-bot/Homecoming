---
name: revision-v7111-intereses
description: Revisión xhigh de la v7.111 (tarjeta «Tus intereses», Progreso Y2, Deshacer en la hoja del historial), 6–7 nov 2026: A1 solo-mínimo doble, A2 hoja vieja, A3 recorrido
metadata:
  type: project
  modified: 2026-11-07T00:01:35.878Z
---

Pedido de App 6 nov 23:33Z sobre proto/v7111 @ b672fa5b (base v7.110 @ 4f826336). Informe: `/mnt/project-files/revision/v7111-revision-xhigh-2026-11-06.md`; guiones en `…-guiones/`.

- Tarjeta = hoja al colón en 1,800 estados (tarjeta.py); v7.110 con HC_INTERESES da lo mismo (comparar110.py). v7.109 (céntimos, red, capOf): 0 diferencias.
- **A1 (ya en v7.110, ahora visible):** con pagos este mes y presupuesto < mínimos de la BASE (monthSplit short), f5Base quita todo lo pagado de la base y minVsPlan vuelve a restar el mínimo: «solo el mínimo» paga dos veces. 16/1,800 cambian; ahorro hasta ₡69,524 más bajo; 2 con «solo el mínimo» terminando antes. Más −₡1 por own=Math.round en f5Base. Arreglo probado en copia de minVsPlan (over = own − dueMin con short; own en cents): negativos 3→0.
- **A2 (nuevo):** deshacer desde shPays no redibuja la hoja (render(true) solo dibuja Progreso). Saldos y stickers iguales a v7.110. deshacer.py imprime «COMPROBACIÓN … FALLA».
- **A3:** recorrido de Progreso: paso 1 «Tu tarrito» sin tarrito; sin paso de Deshacer ni de intereses. Textos → Wil.
- Notas: fila «Historial de pagos» con número aunque 6cb.2 dice sin cuenta si no hay n_pays; EN de la tarjeta espera a Wil.

- Wil 7 nov 02:30:45Z en el hilo Revisión (cmsg_0133ZathTTJuAGqCPyYETvPGLvPSjSuGnG74mHn4QFScmd): «Si arregla» = sí a arreglar A1 y A2. A3 (textos del recorrido) sigue sin su sí.

- 7 nov 02:39Z: arreglos revisados en proto/v7111 @ b58afeb6 (`v7111-arreglos-revision-2026-11-07.md`): A1 = mi copia en 1,800 (31 cambian; negativos 3→0), A2 pasa 8/8 (falla 8/8 con b672fa5b). Verde. Nota: el paso «Tus intereses» promete «cuánto te ahorrás» y solo 781/1,800 muestran ahorro.

**Why:** Wil puso esta revisión como condición para quitar la llave (16:43:26Z).
**How to apply:** si App arregla, correr deshacer.py (V111=carpeta app) y corto.py/tarjeta.py contra la versión nueva; Chromium en /opt/pw-browsers/chromium-1194 (Playwright pide 1248). Ver [[revision-k039-pagar-de-mas]], [[intereses-progreso-6nov]].
