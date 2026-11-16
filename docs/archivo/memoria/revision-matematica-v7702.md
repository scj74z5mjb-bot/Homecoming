---
name: revision-matematica-v7702
description: Revisión de la cuenta del spec 6t (v7.70.2 y 6t.7 de v7.70.3), 28 oct: hallazgos F1–F6, la marca, deuda en ₡0 con menos de su parte (céntimos, quincena, quitada), qué no agarra la prueba de App
metadata:
  type: project
  modified: 2026-10-28T07:09:53.121Z
---

- Informe (28 oct, ~06:36Z, xhigh): `revision/v770-revision-6t-2026-10-28.md`; pruebas en `revision/v770-pruebas/6t/` (r6t_regla.py con REGLA_DEUDAS=spec|mes, hacer_copias6t.py con 5 mutantes de yearlyMonthly, sondas, salidas). App de 2ff39a4 = 275803e = v7.70.1.
- Veredicto: 6t.2 bien con pagos a tiempo (600 al azar + 9 fijos con una copia de una línea). Bloquean: F1 un pago anotado DESPUÉS del mes de cobro (yrDone lo cuenta para el ciclo siguiente → ₡0 unos 12 meses; propuse B «2 meses de gracia»); F2 en 6t.1 P usa el último día de pago y «Pagos de este mes»/debtsDone el mes de calendario (con día de pago 15 la pareja vuelve a −D; propuse P del mes). F3 nota: A < 0,5 da «Apartado ✓ −$0». F6: la hoja del gasto pagado sigue con «Apartá al mes ₡10,000».
- 3 preguntas a Wil: respondió (06:47–07:02Z) gracia 2 meses, deudas por mes, ₡0 en la hoja; 6t.2 b A (la app pregunta «¿De cuál {mes}?»); 6t.4 B «¿Pagaste todo?».
- Revisión 2 (07:10Z, spec 34b7f1a): `revision/v770-revision-6t-r2-2026-10-28.md`, prueba con gracia en `v770-pruebas/6t/r2/`. Dato propuesto: `y.next = 1` solo si en la gracia elige «El próximo»; cubre = ciclo(fecha) − (1 ≤ k ≤ 2 && !next). Bloquean: debtsDone/6t.1 con D'; dueMin usa el saldo DESPUÉS del pago (esconde atrasos con poco saldo) → saldo de inicio de mes. D' = D − Σ max(0, round(parte − pagado)). simulate no se mueve, pero monthEnd lee monthPayments → «Terminás» se corre con «Sí, era todo»: 1 pregunta a Wil (recomendé que sí se mueva).
- Prueba de App 60afa00: agarra m1, m2, m5; NO m3 (montos exactos entre 12) ni m4 (pago el último día del mes de cobro); no ve F1, F2, quincena, hoja ni A < 0,5.
- Revisión 6t.7 (15:26Z, spec 5a9860f, código f296a9af): `revision/v770-revision-6t7-2026-10-28.md`, sondas `v770-pruebas/6t/r3/` (4 copias v0–v3). Nada bloquea; X29 → «Pagadas este mes ✓ −₡99,967», +₡33. Conviene: céntimos (saldo < ₡1 no entra; payAsk pregunta y «No» deja «Faltan ₡1,000» con la deuda dada por pagada) → umbral < 1 en la rama y en payAsk, sí de Wil; construir EN LA FILA (all/rest solo si falta ≥ ₡1) y ampliar la condición de monthParts, si no la quincena pone −₡33 en la otra mitad; quitar la deuda terminada pasa el resto a otra (como t12 e) → aceptar y documentar. «Terminás» no se mueve (monthEnd deja igual toda fila pagada). Aparte: último mes del plan (Σ partes < D) sin ✓ y «Por pagar» de más (R6 a); regla general D' = Σ filas, falta ver modo cubierto.
- Lección: un mutante con paréntesis de más rompe la página entera; comprobar que cada copia carga antes de contar lo que agarra. **Why:** m5 salió en blanco la primera vez.

Ver también [[revision-matematica-pro-v770]] y [[revision-matematica-presupuesto-v780]].
