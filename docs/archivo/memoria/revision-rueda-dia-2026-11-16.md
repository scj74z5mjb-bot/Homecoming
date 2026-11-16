---
name: revision-rueda-dia-2026-11-16
description: Revisión 16 nov de los arreglos de la rueda del día (21ce6660 tema/keepView, 802c4f5d foco de «Cambiar») y del seguro de doble clic de 0,7 s; veredicto y hueco del pago a medias
metadata:
  type: project
---

Informe: `/mnt/project-files/revision/2026-11-16-rueda-dia/INFORME.md` (guiones real.cjs, sucio.cjs, medias.cjs). Pedido de Wil por la directora 04:42Z.
- Veredicto: los dos arreglos bien; cada prueba falla sin el arreglo y pasa con él. Regla de 0,7 s por acción (no por deuda): bien.
- Hueco real, previo a estos arreglos: doble clic en «Anotar el pago» con pago a medias → el 2º clic contesta «No, me falta pagar» (pay-all, fuera del seguro). Arreglo posible: frenar pay-all 0,7 s tras pay-confirm. Decide Wil.
- Nada probado en iPhone. Sin revisor-entrega (uso 97 %).

**Why:** el constructor preguntó si el seguro está bien; la directora relaya.
**How to apply:** si vuelve el tema del doble clic, empezar por medias.cjs. Ver [[revision-v7116-matematica]].
