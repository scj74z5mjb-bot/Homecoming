# Pruebas del revisor, v7.66 «Tu mes» (19–20 oct 2026)

Escritas desde el spec y el borrador de convenciones, no desde el JS. Informe: `../v766-revision-tumes-2026-10-20.md`.

- `modelo766.py` — el modelo propio: período del día de pago, días al pago, la cuenta del mes (6l R), «Por día» (N1), la división de la hoja (N2), la sugerencia del aguinaldo en tres órdenes (hoy, C15, «primero») y las horas de U6. Enteros y `Fraction`.
- `k1_pordia.py` — K1 en la app con reloj fijo: 149 casos fijos + N al azar. Uso: `CHROME=... APP=/ruta/index.html N=400 SEMILLA=766 python3 k1_pordia.py`.
- `c15_agui.py` — C15 sin navegador. Uso: `python3 c15_agui.py`.
- `k2k5_horas_hoja.py` — K2 y K5 en la app: partes a–f (`PARTES=abcdef`). Uso: `CHROME=... APP=/ruta/index.html python3 k2k5_horas_hoja.py`.
- `sonda_c33.py` — C33 en cuatro estados (punto propio sobre la versión 4). Correr desde la carpeta de arriba de `pruebas/` con la misma estructura.
- `n1_flotante.js` — N1 en punto flotante contra BigInt (C10). Uso: `node n1_flotante.js`.
- `salidas/` — las salidas de las corridas del informe (`k1-s766.out`, `k1-s1019.out`, `k2k5.out` primera corrida con la lectura mala del centro, `k2k5-b.out` partes a, b, e y f corregidas, `k2k5-e.out` la parte e con el conteo final).

Para correr: copiar esta carpeta fuera de `/mnt/project-files` (los scripts copian la app a una carpeta temporal y levantan un servidor local).
