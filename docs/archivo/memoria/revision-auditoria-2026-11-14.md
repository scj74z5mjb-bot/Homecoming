---
name: revision-auditoria-2026-11-14
description: Auditoría semanal de la regla 6 (14 nov 2026) y choques entre los dos v8 y la v7.116; qué quedó abierto y cómo se revisa un choque antes de subir
metadata:
  type: project
  modified: 2026-11-14T09:37:49.958Z
---

Informe: `/mnt/project-files/revision/auditoria-regla6-y-choques-2026-11-14.md`. Guiones: `revision/auditoria-2026-11-14-guiones/` (LEEME). `choques.sh rama1 rama2` hace la unión de prueba con `git merge-tree` y solo lee.

- Lista (tablero a295ee69, fb7e2f24, acf4d54a): 155 de 155 «hecho» con evidencia; 153 de 153 commits existen con todas las ramas bajadas.
- C1: `pendientes-check.sh` no baja narrativa, los v8 ni tiendas (falla en un clon de una rama); su barrido solo mira docs/ de 3 ramas. Arreglo: `+refs/heads/claude/*`.
- C2: K033 es falso: 492 commits distintos con nombre de modelo desde el 31 oct (App 0 de 11). Ya era falso al escribirse. ESTADO.md de Tablero l.186 contradice la regla. Decide Wil.
- C3: cerrar el PR #1 no tiene fila. El PR sigue abierto y unible; subiría `main` de la v7.16 a la v7.51.
- Choques (09:33Z, igual que 08:53Z): los dos v8 chocan solo en el `index.html` armado, se resuelve con `herramientas/armar_v8.py` + `--comprobar`, nunca a mano. Cualquier v8 con la v7.116: 9 archivos (APP_V, sw.js, 5 pruebas de caché, v750-4.py de fondo, atras.cjs). La v7.116 se une limpia sobre beta-prueba; su caché sigue en v7.115 (R5).
- R3 («pagado el 28» contra «28 nov.») y R4 (APP_V ≠ caché) los arregló el constructor 1 a las 09:22Z (71ef7899, 4f2e37a4); comprobado. v8-paralelo solo sigue en vista1 hasta unirse.
- 5 pruebas de la v7.116 (v1_pagado_mes, logro_una_vez, logros_recorrido, k098_marca, k096_atras) no corren sobre el acomodo del v8: hay que pasarlas antes de subir la v8. Pruebas largas sobre la unión a5f8bde3 + 249ee3d9: v8 16 de 18; atras y sinperdidas rojas igual que en el v8 solo; contra la v7.116, la capa v8 no pierde nada nuevo (`compara_perdidas.py`).
- `sinperdidas.cjs` sobre una unión se corre con `V7=` la v7 que entra (v7.116), no la v7.114: si no, los cambios de la v7.116 salen como pérdidas.

**Why:** Wil, 14 nov 07:14:34Z: «que no suban nada sin antes verificar que NO hay conflicto». Un `merge-tree` limpio no alcanza: dos ramas pueden tocar la misma regla de texto o de cifra sin que git lo marque (así fue R3).
**How to apply:** antes de cada push o unión, `choques.sh` con el par que se une y las pruebas de las dos ramas sobre lo unido. Las pruebas v8 que comparan con la v7.114 piden `V7=`; `k096_atras.py` pide `V115=<carpeta con index.html>`; quitar `N` y `TOPE` del entorno del runner (cambian camino.cjs y bu_todo.py). Ver [[revision-v7114-6bo7-codigo]], [[v8-segundo-constructor]], [[app-v7116-plan]].
