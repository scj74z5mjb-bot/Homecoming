---
name: revision-matematica-presupuesto-v780
description: Revisión de la cuenta del presupuesto del PRO v7.80: borrador (28 oct, R3/R4) y cuenta construida en proto/v780-wip (29 oct): veredictos, bloqueos y la prueba v780test.py
metadata:
  type: project
---

- Informe (28 oct ~07:49Z, xhigh): `revision/v780-revision-presupuesto-pro-2026-10-28.md`; pruebas en `revision/v780-pruebas/presupuesto/` (r3_presupuesto.py, modelo desde el texto; sonda_pasado7702.py contra proto/v7702-codigo).
- Cuenta de la tarjeta bien: X = Σ r_i − O y G = máx(0, −X), 0 fallas en 3,500; maqueta exacta (₡279,100; Gustitos −₡8,900).
- Bloquean: (1) dos números de lo básico: S.essentials cambia por Ajustes con el PRO apagado, archivo, respaldo (essentials en SH_KEYS, S.pro no) o archivo con Σa = 0 → propuse M = Σa solo si Σa > 0 y = round(ess), si no estado B0. (2) P1 B, P3 B y P4 B sin fórmula (G, ventana, qué resta).
- Conviene: P2 falta el pago a mitad de mes (ejemplos de la app: 15, 24, 25; con pago el 15 y hoy 20, A ₡190,000 vs B ₡770,000); P3 junta dos reglas y falta «suma sí, Otros aparte» y lo que mueve (meta del ahorro, stickers); P4 A NO es «como hoy»: la v7.70.2 muestra «No alcanza por ₡88,708» (sonda); quincena con alquiler el 30 da «no alcanza» falso → propuse que la pareja sume free − G (cambia N7, sí de Wil); X < 0 con «te quedan».
- Revisión 4 (07:57Z, f91a8b6): `revision/v780-revision-presupuesto-pro-r4-2026-10-28.md`, prueba `v780-pruebas/presupuesto/r4/`. Fórmulas nuevas bien (P4 B: X = M − Sg, G = máx(0, −X) + O; quincena Gh + Oh; P1 B Gs). BLOQUEA: P2 A con P4 B o P1 B (3 de 8 combinaciones): el día de pago arrastra lo del período anterior y el 1 sube sin plata. SOSTENGO P2 B (como App): acierta con el día anotado, sin él (30) da casi lo mismo que A, única que funciona con P4 B/P1 B, y es R4 aprobada. En R3 no recomendé A; mi razón «A no depende del día de pago» era débil. Conviene: «Por día» con P4 B = dayAmount con free − G (6o.1 C1: días del período, no los que faltan); el ejemplo de P2 omitía 2 gastos; «Gastaste de más» incluye Otros planeado.
- Cuenta construida (29 oct 04:31Z, xhigh): `revision/v780-revision-cuenta-construida-2026-10-29.md`, sondas en `v780-pruebas/construido/`. 83a5c65c: las 8 fallas de v780test.py son lecturas viejas (80-Q1/Q6/Q8/Q9/Q10, barritas), ninguna de la cuenta; al día pasan 7/8 y ve 4 mutantes. 52f06863 no toca la cuenta; con 2B/3B pasan 12/13. c11: el spec no dice si «Quitar» cierra la hoja (vuelve a la lista). La prueba la actualiza quien la escribió. Tandas distintas: cuenta «1A 2B 3Sí 4B» (00:27Z) y textos «1A 2B 3B 4Sí» (03:38Z).

Ver también [[revision-matematica-v7702]] y [[revision-matematica-pro-v770]].
