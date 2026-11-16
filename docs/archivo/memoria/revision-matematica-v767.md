---
name: revision-matematica-v767
description: Revisión de la matemática del borrador v7.67 «¿Ya pagaste?» (v3–v6.2, 20–21 oct): informes, cómo se emuló M1, hallazgos abiertos para App y lecciones
metadata:
  type: project
  modified: 2026-10-21T05:33:00.000Z
---

- Informes en `/mnt/project-files/revision/`: v3 `v767-revision-yapagaste-2026-10-20.md`, v4 `…-v4-…`, v5 `…-v5-2026-10-21.md`, **v6 `…-v6-2026-10-21.md` (04:15Z, xhigh)**. Pruebas en `v767-pruebas/` (v4/ a v62/).
- v5: nada bloquea; 6 «conviene arreglar», tomados por App en la v6.
- v6 (PRO 8c7d826): nada bloquea; P1 120/120. Abiertos entonces: C1 ₡0 de intereses → «Terminás» jul. 2028 (e19_rev); C2 `upd`/payConfirm con `mes`; C3 quién tiene el 30 (`main` v7.16 también); C4 la 6 B es «hasta que la contestés».
- v6.1 (c061143): nada bloquea; C1 y C2 bien; 3 mutantes K4 fallan (`v61/e19b_rev.py`). Pedí: R1 fila B·a/B·b con 8e.4; R2 la puerta de syncJoin; R3 marca única y solo con PRO. Todo tomado en la v6.2.
- v6.2 (30b2293–55c68fd, R2 solo; informe `…-v62-2026-10-21.md`, 05:32Z; `v62/marca_rev.py` con `servidor/local.mjs` y HC_RESPALDO): nada bloquea. Salida 2 (`S.diaOk` en SH_KEYS) bien por restaurar, clave y código. Conviene arreglar: «algo raro se rechaza» deja sin restaurar el respaldo y corta la sincronización (corrido) → «contestada = `=== true`, lo demás sin marca» (U3 regla 6); K7 sin valores raros, dos teléfonos, `sample()`, guardar el 30 sin tocar. Nota: un teléfono viejo borra la respuesta en cada subida, no «una vez más».
- La recomendación «1B 2A 3B 4D 5A 6B» es de App, no de Wilmer.
- Las funciones de la matemática son iguales en v7.64, v7.66 y PRO (línea real = línea de la copia sin arte + 1 después de la línea del arte).
- Cómo emular M1 sin código: el pago adelantado con fecha del día 1 de su mes y parches en una copia (base de monthPayments, monthBase, d1State, monthEnd; en la hoja, HM y payConfirm con la fecha del 1 de HM). Oráculo: anotar con «Ya pagué» y la hoja sin tocar, y leer el día 1.
- Lección: al azar, las filas calzaban 117/120 aun con la cuenta vieja; solo los casos a mano (tope, covered, pago a medias) separan. **Why:** el azar casi nunca cae en bordes. **How to apply:** por cada regla, un caso fijo que la haga fallar.
- Lección: un «inferido» se corre (fecha: jun. 2028 deducido era jul. 2028; teléfono viejo: «una vez más» era «cada vez»). **Why:** el caso parecido tiene otro camino. **How to apply:** emular en copia antes de afirmar.

Ver también [[revision-matematica-pro-v770]], [[revision-matematica-v766]] y [[revision-matematica-v761]].
