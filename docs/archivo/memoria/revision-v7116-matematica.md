---
name: revision-v7116-matematica
description: Revisión 14 nov 2026: juicio P1/P2/P3/D0/PM del modelo rev761 (mandado a App 19:42Z) y revisión de matemática de la v7.116 (09759673 contra 4aacf93d); hallazgos y quién decide
metadata:
  type: project
  modified: 2026-11-15T15:50:00.000Z
---

**Juicio P123** (pedido de App 17:41Z, modelo e35e4479): informe `/mnt/project-files/revision/2026-11-14-rev761-p123-juicio.md`, guiones en `revision/2026-11-14-p123-guiones/`. Mandado a App 19:42Z.
- P1 filas: app bien, m6bh3 mal; m6bh3v rompe W3 (pago a medias con céntimos) → antes `m6bh3v_spec.py` + fix2. F5 A (101) choca en el spec → Wil con 116-Q50.
- P2 (bud1 sin interés anotado, 8d.1/8e.5/F5 A): defecto de la app; falta decidir qué mínimos usa more0 → Wil. «v4 0 incoherencias» falso (medida amplia: hoy 13/95, v4 16).
- P3 (bud1 sin Math.round con g=0): arreglo de error de una línea; recomendé v8.
- D0/caso 40: app bien (6y.2 al abrir); pruebas sin `cero_6y2`. Texto viejo 8e.7 (1437), 1574, 1605.
- PM: modelo sin el Faltan de 6bh.3; usar fix2 (con `if regs and hoy<1: falta=0`), falta revisión aparte.
- Aparte (todo de la v7.115): E1 6y.2 no entra al plan (Wil), E2 wz5_month_diff falso (App), E3 6bh.3 vs 6t.7, E4 sin sonda, capital() sin `red`.
- bud1, f5Base, more0, monthSplit, monthPayments, monthEnd(salvo 6by) iguales en v7.115 y v7.116; moreTo cambió (6bv.2).

**Revisión de la v7.116** (pedido de App 18:44Z, xhigh): A MEDIAS, parada 20:15Z por el 96 % (Wil). SIN veredicto; App avisado de no subir con ella. Estado: `/mnt/project-files/revision/2026-11-14-v7116-mate-A-MEDIAS.md`, guiones y `hallazgos_sin_verificar.json` en `revision/2026-11-14-v7116-mate-guiones/`.
- Pruebas de cálculo en verde (33 corridas). Rojas viejas: bu_igual (P130 + 6bz contra v7.115), bu_pegar c18 (achWait en S). k064_nombres y pagodemas piden git (truco: archivo `.git` con `gitdir:` al repo local en el árbol de git archive).
- 15 nov 15:49Z: H1 y H2 COMPROBADOS, REALES (aviso_todo.py en guiones/h1h2-15nov; controles sin el pago pasan). Antes: 6bu.9 H1 (Armá tu plan con pago este mes: recorte con saldos de hoy, aviso «pagás todo» falso) y H2 (bAmt con quitada pagada este mes, 8d.1). Más H3–H9, 6by-1/2, 6bv2-1..3, 6bw-1..4.
- LUNES: escépticos de 6by/6bv2/6bw/6bu, área 6bz+6ca, pagodemas con git, semillas 37/31, informe + revisor-entrega (opus xhigh) + veredicto a App.

**Why:** App necesita veredicto «se puede subir / con arreglos / no subir» y la matemática está congelada (Wil 16:20Z): arreglo de error sí, fórmula nueva no.
**How to apply:** lo de P2/P3/E1 son filas del paso v7.116→v8, no bloquean. Ver [[revision-matematica-v761]], [[app-v7116-plan]], [[revision-auditoria-2026-11-14]].
