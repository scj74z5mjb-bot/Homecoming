---
name: revision-v7113-6bl
description: Revisiones xhigh (10 nov 2026) de la v7.113: 6bl.1/6bl.2, 6bl.3 (meses de calendario, F1/F2/F2b), pctDown K063 y la última vuelta (104 de 106; v770test t70-c01 roja por prueba vieja)
metadata:
  type: project
  modified: 2026-11-10T12:07:13.722Z
---

Informes en `/mnt/project-files/revision/` (cada uno con `-guiones/`). Handoff al hilo nuevo de Revisión: `/mnt/project-files/revision/HANDOFF.md` (12:06Z).

- **6bl.1/6bl.2** (`v7113-6bl-…`): el código sigue el spec; 5 pruebas viejas puestas al día. Esa vez corrí solo 23 de 91.
- **6bl.3** (`v7113-meses-…`, `v7113-meses-arreglo-…`): N = m − 1 + sh. F1 (paso 4 desde saldos de hoy), F2 y F2b («Solo el mínimo» +1) encontrados y arreglados (f0a45ada).
- **pctDown K063** (`v7113-pctdown-…`): exacto bajo ₡10^12. Wil eligió N = aceptar (10 nov 08:00:45Z, cmsg_0133ZathTTJuAGqCPyYETvPGAmHZsGaToPZorAQsGfbDfL); en spec 6bl.2 (075bb94b).
- **Última vuelta** (`v7113-ultima-vuelta-…`, bd2f476f, 12:06Z): **104 de 106**. meses.py 27/27, igual7112 384 estados 0 dif; mutantes F1, F2b y «meses del plan» mueren. Rojas: **v770test t70-c01** sigue la regla vieja de la cajita del 16 (líneas 182 y 242 de `v770/t70-c01.py`; app bien, ₡732,000 = Lo que te queda) y **tourtest acostado** (falla igual con la v7.112). 2 de 18 pruebas viejas copian parte de la cuenta (v727 b7_mama, k003): sin hueco.

**Why:** una regla de «N igual a la fecha» solo se comprueba leyendo cada pantalla contra la fecha que la app muestra; una prueba que copia la fórmula no ve el error. Y una selección de pruebas no ve las viejas que codifican la regla de antes (v770test).
**How to apply:**
- En cambios de cifras o de regla, correr la lista completa con la versión vieja y la nueva, no una selección.
- Probar con el pago del mes anotado y sin anotar, y con un pago a una deuda borrada.
- Aquí no hay WebKit (MOTOR=chromium); k003/k002 piden BASE_DIR (6edf12b6); v7106/v7109 piden ramas `origin/proto/*` en la copia.
- No dar por buena la subida con rojas sin arreglo o sin el sí de Wil.

Ver [[revision-cents-6bk5]], [[revision-k064-k065-modelos]].
