---
name: revision-v8-adversarial
description: Ronda adversarial de la v8 (14 nov 2026, acbce98b, 6 atacantes + 6 revisores): 2 bloquean la beta (tasa en blanco = 0 %, dos copias se pisan), 4 para decidir antes, cómo se armó
metadata:
  type: project
  modified: 2026-11-14T12:39:01.748Z
---

Pedido de Wil 14 nov 09:16:47Z («pruebas de seguridad y adversariales») y 09:41:32Z («quiero que se puedan guardar datos siempre de forma local y segura»). Hilo «Probar la v8 contra ataques y abusos» (cmsg_0133ZathTTJuAGqCPyYETvPGE4FGjJ7AcPjM2cvSRmjiwY).
Informe: `/mnt/project-files/revision/2026-11-14-v8-adversarial.md`. Guiones por área: `revision/2026-11-14-v8-adversarial-guiones/{A..F}/` (+ `revisor/`). Reglas comunes que se dieron a los agentes: `BRIEF-COMUN.md` en el scratchpad del hilo (copiar si se repite).

- Bloquean: H1 «+ Agregar una deuda» con tasa en blanco guarda 0 % y quita el aviso de tasa supuesta (debtSave index.html:5408); H2 dos copias abiertas, la vieja pisa a la nueva y «Borrar todo» se deshace (save :3297, sin listener de storage). Android: WebAPK comparte con Chrome.
- Antes de la beta (recomendado/decide Wil): H3 doble clic duplica pago, deuda, gasto anual, PRO; H4 céntimos (dólares o pólizas) filas ≠ total, sin arreglo mecánico; H5 en iPhone Safari sin instalar la tarjeta de copia no sale nunca (instIOS :4263); H6 «Tus horas» se corta ~27 % a 390 px.
- Aguantó: XSS, respaldos maliciosos, prototipos, v7.115↔v8, ida y vuelta del respaldo, 10 000 pagos, calendario local.
- Después de acbce98b el constructor arregló S1/S2/S3 (hasta 95726abd); H1, H2, H12 seguían en el código de 95726abd.

**Why:** la próxima ronda no rehace el método, y los arreglos de H1–H6 tocan comportamiento: spec primero.
**How to apply:** antes de cada push que toque estos puntos, volver a correr los guiones del área. LECCIÓN: dar a cada agente puertos propios y prohibir buscar PIDs por nombre (un agente mató el guion de otro). Todo fue Chromium: H2, H3, H6 dependen de iPhone. Ver [[revision-v8-seguridad-accesibilidad]].
