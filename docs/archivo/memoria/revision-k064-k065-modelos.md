---
name: revision-k064-k065-modelos
description: Revisión xhigh (7 nov 2026) de los modelos K064/K065 de cazatest, t66-dia y v7702 y de las 16 pruebas de K063 en proto/v7112 @ 07da0b81; qué mutantes viven y el CSV con ruido en la v7.111
metadata:
  type: project
  modified: 2026-11-07T11:58:51.605Z
---

Pedido de la coordinación, 7 nov 10:25Z. Informe en `/mnt/project-files/revision/k064-k065-modelos-revision-2026-11-07.md`. El corredor y los registros están en `…-guiones/` (`run.py`, con controles y mutantes; Chromium 1194).

- Los tres modelos siguen al texto de 6bh.2, 6bh.3 y 6bh.3 b.
- Límites de los modelos:
  - t66-dia prueba K065 solo sin deudas con saldo;
  - el modelo de v7702 no tiene K065.
- Controles: 36 de 36 en verde (18 pruebas, con la v7.111 y con la v7.112).
- Mutantes: 27 propios en la v7.111, y los 27 mueren.
- Dos reglas solo las agarra v7109test:
  - K065 en `pm` (J1);
  - el «termina» de Faltan de K064 (K6: 1 fila de 5,035).
- El «te faltan ₡X» del logro de ahorro lo cubre v770 `t70-p8`, no achtest.
- En vivo en la v7.111: el CSV escribe el capital con ruido de coma flotante (`36339.130000000005`); la v7.112 lo arregla (6bk.4). En 07da0b81, csv_pagos todavía no exige el formato, aunque el spec 6bk.4 dice que sí.

**Why:** la regla de Wil es que cada cifra tenga una prueba que pueda fallar. Una regla cubierta por una sola fila de una prueba larga se pierde fácil.
**How to apply:**
- No sacar v7109test de la lista de pruebas antes de subir.
- Al revisar la puesta al día de csv_pagos, correr su control con la v7.111: tiene que fallar.

Ver [[revision-k063-inventario]].
