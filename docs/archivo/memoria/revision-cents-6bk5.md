---
name: revision-cents-6bk5
description: Revisiones xhigh de cents() con 10^15 o más (spec 6bk.5) en la v7.112, 7 y 9 nov 2026: cd7bfb28 dejaba guardar 307 cifras; 9196ed69 (isFinite) está bien; lo que queda abierto
metadata:
  type: project
---

Informes:
- `/mnt/project-files/revision/cents-6bk5-revision-2026-11-07.md` (cd7bfb28)
- `/mnt/project-files/revision/cents-isfinite-revision-2026-11-09.md` (9196ed69)

**9196ed69 está bien.**
- Es igual a la v7.111 bajo 10^15 y donde ×100 desborda (±Infinity).
- Es igual a 6bk.5 entre 10^15 y 1.7976931348623156e306.
- En Node, 3 millones de valores dieron 0 diferencias.
- iniciotest c6 y V750-4 están en verde.

**Mi error del 7 nov.** Dije que cd7bfb28 estaba bien. No corrí iniciotest c6, que guardaba un saldo de 307 cifras. Lección: al cambiar una función de redondeo, correr también las pruebas que validan lo que se guarda (iniciotest, campostest), no solo las de montos enormes.

**Sigue abierto, sin cambio:**
- Ruido de 0.06–0.1 en enteros entre 9×10^13 y 10^15.
- `presupuesto.html` sigue con el `cents()` viejo.

**Why:** la garantía de Wil es que toda cifra tenga una prueba que pueda fallar, y una regla de redondeo afecta tanto las cifras como lo que la app acepta guardar.
**How to apply:** si vuelve un cambio de `cents()`, revisarlo por tramos (bajo 10^15, en el medio, donde desborda) y correr iniciotest, V750-4 y campostest.

Ver [[revision-k064-k065-modelos]].
