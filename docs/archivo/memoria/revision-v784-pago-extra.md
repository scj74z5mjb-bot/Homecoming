---
name: revision-v784-pago-extra
description: Revisión de la matemática del pago extra que se pasa de la deuda (v7.84, spec 6aa): veredicto, B1 del campo, C1 del texto y dónde está la sonda
metadata:
  type: project
  modified: 2026-10-31T05:21:36.054Z
---

Revisado el 31 oct 2026 a las 05:21Z (xhigh, solo lectura): proto/v784 @ 435dd34f contra la v7.83.1 (354d96af). La cuenta está bien: el reparto coincide con el modelo en 1156 de 1156 casos (dada la deuda del campo), «Deshacer» deja todo exacto en 1499 de 1499 y los logros cuentan un grp una vez.
- B1 (bloquea): al cambiar la deuda en la hoja, `upd()` deja en el campo la sugerida de la deuda anterior. El aviso nombra una deuda y la app anota en otra (182 de 1156 casos). Arreglo: `dataset.mine` en `#xRest` (arreglo_campo.py), probado con 0 diferencias en 384 casos.
- C1 (texto, va al sí de Wil): extra_pass dice «los otros {rest} a {next}» aunque se reparta en 3 o 4 deudas.
- Notas: N1 partes de menos de ₡1; N2 céntimos ≤ ₡0,50 sin anotar; N3 la sugerida sigue wiOrder, no «Tu lista» (distintas en 20 de 58 casos); N4 «Faltan de anotar»; N5 dólares redondeados; N6 k5-extra quedó vieja.

**Why:** App necesita esta revisión antes de subir la v7.84, y los textos todavía esperan el sí de Wil.
**How to apply:** el informe está en /mnt/project-files/revision/v784-pago-extra-reparto-revision-2026-10-31.md (md5 b48dd36e). La sonda está en v784-pago-extra-pruebas/ (reparto.py + compara.py). Correrla de nuevo cuando App aplique B1. Ver [[revision-v782-fecha-quieta]].
