---
name: revision-k039-pagar-de-mas
description: Revisión xhigh de 6ak.1 (K039 A, pagar de más baja «Lo que te queda», D = Σ máx(plan, pagado) − rest), 2 nov 2026: veredicto, C1 de la quincena, respuesta sobre cov
metadata:
  type: project
  modified: 2026-11-02T21:59:38.479Z
---

Pedido de App por la directora 2 nov 21:51Z, antes de construir; spec en proto/v793 @ 9a8b7d54. Informe: `/mnt/project-files/revision/k039-6ak1-revision-2026-11-02.md`; sondas en `k039-6ak1-pruebas/`.

- Fórmula bien; ejemplo cuadra (D 45,000 y 60,000; ₡526,292 y ₡511,292). «Lo pagado» por fila = `paidTotal` (pagadas, marca, terminadas, quitadas) o `part` (las que piden algo). Redondear como `sumP`.
- **C1 (escribir en el spec antes de construir):** `proQuin` usa `x.plan` en `w`. Lo pagado de más a una deuda del 1 al 15 cae en la segunda caja (396 de 773 estados). Arreglo: máx(plan, pagado) en las filas vivas sin marca.
- Pregunta abierta: las deudas en `cov` nunca tienen pagos este mes (`D1.A` exige `!own(d).length`). El primer pago las saca de `cov` y les da fila. El pago `pre` sin `to` ya está en D como fila quitada. En 152 estados cubiertos, `pm` = Σ lo pagado de las filas.
- Notas: ±₡1 con céntimos (`pm` contra `paidR`); salto de ventana al terminar la última deuda (R6 a); pagar con ahorro vía «Ya pagué» baja «Lo que te queda»; una deuda de `cov` pagada a medias pide su mínimo (ya pasa hoy).

**Why:** es regla de la cuenta; 6ak.1 pide Revisión xhigh antes y después de construir.
**How to apply:** al revisar lo construido, correr `sonda_k039.py` contra la app nueva: `monthParts().debt` tiene que dar `__newD().D`, y la quincena tiene que usar máx en `w`. Ver [[revision-v790-montos]].
