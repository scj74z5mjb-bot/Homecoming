---
name: revision-v790-montos
description: Revisión xhigh de la v7.90, montos pegados (spec 6ah.2 D1–D3, amtOne/numS/amtNorm, U+2009 en proParse), 2 nov 2026: veredicto, C1 del teclado y cómo se corre
metadata:
  type: project
  modified: 2026-11-02T14:54:59.633Z
---

Pedido de la directora 2 nov 13:45Z, sobre proto/v790 @ 303d89e8. Informe: `/mnt/project-files/revision/v790-montos-revision-2026-11-02.md`; guiones en `v790-montos-pruebas/`.

- D1–D3 cumplen 6ah.2. `arreglos.py` d1–d3 pasa con 303d89e8 y falla sin cada arreglo (mutantes mSinD12 y mSinD3). campostest pasa.
- **C1 (conviene arreglar antes de subir):** `amtEdit` usa `amtNorm` en entradas de varias teclas con punto (bulk), aunque no sean pegadas. `amtOne` quita el punto final. Con «1250.» de una vez y después «5», el campo queda «12,505». Arreglo probado: `amtOne(x,k)`, `amtNorm(raw,k)` y `split(amtNorm(raw,!paste))`; arreglos.py pasa con él.
- Notas: «.5» pegado da 5; con dos números «queda como hoy» junta cifras («3 cuotas de ₡10.000» → ₡310); H10 (spec L1311) dice que numS no cambia.
- Para correr v751test desde una copia hace falta `git archive … servidor netlify package.json`; sin `servidor/local.mjs` fallan 7 casos (R4-01..03, V750-2/6/7/8).

**Why:** 6ah.3 pide Revisión en xhigh para D1–D3 antes de subir la v7.90.
**How to apply:** si App toma el arreglo de C1, comprobar con `teclado.py` (VERS=<carpeta>) y `arreglos.py` SOLO=d1,d2,d3. Ver [[v790-ronda-chica]] y [[revision-ronda-adversarial-v787]].
