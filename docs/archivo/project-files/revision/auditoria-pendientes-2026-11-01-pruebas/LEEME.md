# Auditoría de la lista de pendientes · 1 nov 2026 · scripts
- `extrae.py PENDIENTES.md salida.json avisos.md`: saca las filas «hecho» con sus commits (existen o no), avisos y mensajes citados. `avisos.md` = `docs/avisos.md` de las ramas de App, Diseño y Tablero, uno detrás del otro.
- `ramas.py hechos2.json`: en qué ramas está cada commit citado; marca las filas que dicen «beta-prueba» sin ningún commit ahí. Resultado guardado: `ramas_commits.json`.
- `k033.sh`: cuenta los commits con nombre de modelo en la línea Co-Authored-By desde el 30 oct 01:42:14Z.
- `hechos2.json`: las 44 filas «hecho» de `claude/tablero` @ e36d2e1a.
Todo se corre desde el repo, con las ramas bajadas. Solo lee.
