---
name: revision-matematica-v765
description: Revisión de la matemática de la v7.65 (015aad1) y la v7.65.1 (3c8adde), 20 oct: R1, R5, R2–R4; veredictos, hallazgos abiertos (C1, B1) y cómo correr las pruebas
metadata:
  type: project
  modified: 2026-10-20T15:24:13.454Z
---

- v7.65 (R1 hoja «Ya pagué», R5 ¿Y si…?): `/mnt/project-files/revision/v765-revision-2026-10-20.md` (12:05Z). Pruebas en `revision/v765-pruebas/`. Nada bloquea. Abierto (C1, conviene arreglar): compra a cuotas con pago > saldo muestra «Bajó la deuda ₡saldo» y el botón no anota; propuesta «—» como en 6n.10 e, pasa por el spec.
- v7.65.1 (R2 «Tu mes», R3 «Siguiente paso», R4 Progreso): `revision/v7651-revision-2026-10-20.md` (15:24Z, xhigh con get_session 14:59Z y 15:14Z). Pruebas en `revision/v7651-pruebas/` (r234.py, r_bordes*.py, r_pantalla.py, frecuencia_b1.py, mutantes n1–n8). Nada bloquea beta-prueba; 300/300; 7 de 7 mutantes; t65-p26/p27/p28/wiplain pasan con 3c8adde y fallan con 015aad1.
- Abierto (B1, conviene arreglar antes de `beta`): lo básico con céntimos y ahorro = 3 × lo básico → fundMonths() = 2.9999999999999996; sticker fund3 sin ganar (viejo) y la tira dice «faltan ₡1» (nuevo) mientras «Siguiente paso» dice listo. Solo N = 3, ~13 % de montos con céntimos. Propuesta: margen `balance >= N×e − .005` en sticker, línea y frase de savNext. Cambia cuándo se gana un sticker: spec y Wil.
- Notas viejas: el resumen cerrado dice los intereses del campo aunque se guarden más (ver [[revision-matematica-v767]] punto 2). «Pagadas 2 de 2» sin ✓ existe (X29, aprobado).
- Cómo correr aquí: `v759test.py` necesita `MOTORES=chromium`. t65-* toman `APP=carpeta`; modelo_ind_u2 y mathcheck toman `APP_HTML=archivo`. La línea `const WEBP=` es la 685 en 3c8adde: no imprimirla.
- Lección: armar el borde en pantalla (hoja y botones), no solo escribiendo el estado. **Why:** App preguntó «¿se ve?»; con fotos la respuesta no se discute.
- Lección: un mutante «la versión vieja dentro de la nueva» muestra qué prueba ve el cambio. **Why:** v759test pasó 50/50 con m10.

Ver también [[revision-matematica-v761]] y [[revision-matematica-pro-v770]].
