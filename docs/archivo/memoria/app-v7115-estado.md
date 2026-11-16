---
name: app-v7115-estado
description: v7.115 de Homecoming (rama proto/v7115): qué trae, decisiones de App sin sí de Wil, y lecciones de la subida (12 nov 2026)
metadata:
  type: project
  modified: 2026-11-14T03:30:00Z
---
**SUBIDA a beta-prueba el 14 nov ~03:20Z (4aacf93d, APP_V 7.115 vivo).** Lista 265/266 (rev790 conocida), p006 92/92, rev761 al día (K078, 7 commits) con K064 (Wil sí) y K014 rojas. Resumen: /tmp/claude-0/run115c/resumen.md. Sigue a [[app-v7114-revision-externa]].

**Trae:** M-2 y B-1 (6br), B3 (6bs.3 p7), B2 (6bs.4 p3-4 y 6bs.8: cuota del campo, también en la 2.ª edición de Armá tu plan), V-1 R2 (6bt; Wil: ES 17:12:16Z, EN «paid on Nov 15» 18:56:09Z), logro «una sola vez» (6bq.3; Wil 18:56:20Z).

**Decisiones de App que Wil no aprobó (dichas a la coordinación):** los 300 ms (una salida del logro de menos de 300 ms no gasta la vuelta, también la vuelta y con el recorrido); V-1 sin año; V-1 también en la fila de «¿A qué deuda fue?».

**Fuera de la v7.115:** todo lo de la v7.116 está en [[app-v7116-plan]].

**Arreglos del 13 nov (Fable 1):** 8aa8b104 (logro de la fila no se pierde tras recorrido + hoja), 5ddfdd6f (achVuelve), prueba 070499db; t07 de p006 al día por V-1 (6465bc6e); 5 pruebas v7111 en CLAUDE.md (f6078d4d). La lista no traía rev761/ronda2–5: la Revisión clasifica sus rojas (tabla en /mnt/project-files/revision/2026-11-13-rev761-rojas-v7115.md).

**Rojas conocidas, no de esta versión:** rev761/banco.py (₡0.01, K014) y rev761/nombres.py + las sondas nombres/quitadas_azar de ronda2-5 (modelo.py sin 8e.1 B, 8e.5, 8e.7, 8e.9; la Revisión rehízo los 13 casos: la app tiene razón). Falta poner al día modelo.py (K078).

**Lecciones:**
- Al subir el caché, buscar en pruebas/ todo `homecoming-v7.NNN` y `'7.NNN'` fijos (v760test, v760b, v758test, v7100/cache, v764/q24, igual7112/7113, igual_color, v7102test claves nuevas) y ponerlos al día en el mismo commit. En la v7.115 se olvidó y salieron 5 rojas en la lista completa.
- Cada arreglo después de empezar la lista completa la reinicia (6 veces el 12 nov). Mejor: esperar las revisiones (Revisión y Fable) ANTES de lanzar la lista, y lanzarla sin agentes corriendo Playwright (si no, ERR_INSUFFICIENT_RESOURCES).
- Bash en segundo plano muere a las 2 h; el corredor /tmp/claude-0/run115/todas.sh salta lo ya anotado, así que se relanza.
- El disco se llena con copias de `git archive` de los agentes: pedirles borrar sus copias; worktrees viejos limpios y con push se pueden quitar.
- La rama local beta-prueba del worktree wbeta estaba vieja (v7.107): un merge ahí no contenía b7c29897. Siempre `git reset --hard origin/beta-prueba` y comprobar `merge-base --is-ancestor origin/beta-prueba HEAD` antes de push (14 nov).
- El contenedor se reinicia (3 veces el 13–14 nov) y mata todo lo de fondo. Correr la lista con `setsid nohup ./todas.sh &` y un vigía `until … FIN` aparte; relanzar salta lo hecho. Con 4 tandas y sin agentes, lo que faltaba (197) corrió en ~70 min; tres pruebas de tiempo salieron rojas con carga y verdes solas.
- 14 nov 09:30Z: el disco llegó a 218 MB libres por worktrees viejos y /tmp/ext-* (1.3 GB, de extras_azar). Se liberaron 3 GB quitando los worktrees ya subidos (w7113, w7114q, w7114int, w7115) y los ext-* de más de 30 min. Revisar `df -h /tmp` antes de lanzar agentes.
