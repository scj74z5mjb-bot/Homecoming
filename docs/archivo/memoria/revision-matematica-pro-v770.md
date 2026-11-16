---
name: revision-matematica-pro-v770
description: Revisión de la matemática del PRO v7.70 (borradores v3–v5 del 20 oct; construido 8c7d826 y arreglos de pantalla b8f651e/8cf3252 el 21 oct): informes, pruebas, hallazgos abiertos para App y lecciones
metadata:
  type: project
  modified: 2026-10-28T06:36:28.371Z
---

- Borradores (20 oct, contra la v7.64): `revision/v770-revision-pro-2026-10-20.md` (v3), `…-pro-v4-…`, `…-pro-v5-…`; pruebas en `revision/v770-pruebas/` (v3), `v4/`, `v5/`.
- **Construido 8c7d826 (21 oct, 03:57Z, xhigh comprobado dos veces):** `revision/v770-revision-pro-construido-2026-10-21.md`; pruebas en `revision/v770-pruebas/construido/` (modelo70.py desde el spec, r70_cuenta 1500 al azar, r70_fijos 48 casos, r70_r6, sonda_parse70, sonda_b1, sonda_p6, 69 mutantes). Nada bloquea beta-prueba. Cuenta = spec en todo. B1/P8 y P6 bien. v7.66 sin moverse. 0a2f2ed solo toca pruebas/primerusotest.py.
- **Pantallas (21 oct, ~07:50Z):** b8f651e (t70-c05) y 8cf3252 (t70-c06, ¿Y si…? con fitPairs): `revision/v770-revision-pro-pantallas-2026-10-21.md`, pruebas en `v770-pruebas/pantallas/` (c05_corre, wi_compara, sonda_unapalabra). Nada bloquea; la cuenta igual en los dos. C1 CERRADA (los 6 mutantes caen en las pruebas de App). Notas: «Spent» con relleno arriba no estuvo en foto (llevar a la tanda); ¿Y si…? también fallaba en español.
- Abierto para App: (C1, cerrada el 21 oct) sus pruebas no agarraban M17, M18b, M52, M28c, M41, M42. (C2) 70-Q22: «listo» con Math.ceil (₡30,322 con ₡30,321); propuse Math.floor(meta+0,005), decide Wil. (C3) 70-Q23: además del 24 al 29 dice «Hasta el 30» con toda la plata.
- Nota para la v7.67 P1: interés del mes en ,50 justo (₡60,000 al 51.51 %): el plan usa cents y «Ya pagué» Math.round; pagar lo que pide deja ₡1 (también en ab39654).
- Lección: equivalentes (M53b, B1c) no cuentan; mirarlo antes de culpar a una prueba. **Why:** las filas quitadas traen plan = paidTotal; a.ok tapa achMissText.
- Lección: un caso fijo con números redondos no ve un redondeo. **Why:** ₡615,000 es millar justo y escondió M18b en App y en mis fijos.
- Lección: «X no se mueve al pagar» se prueba antes y después por la hoja de pago, también con la última deuda. **Why:** q1 + q2 = free no vio el salto de dA (v4) ni el cambio de free (v5).

Ver también [[revision-matematica-v7702]] (spec 6t, 28 oct), [[revision-matematica-v767]], [[revision-matematica-v766]] y [[revision-matematica-v761]].
