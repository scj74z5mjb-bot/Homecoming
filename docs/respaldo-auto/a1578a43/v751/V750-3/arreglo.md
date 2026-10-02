# V750-3 · un invisible pegado divide el monto entre mil

**Estado: listo.** Arreglo sin cambio visible. Parche: `parche.diff` (aplica limpio sobre `claude/dreamy-faraday-wt46rh` en 9666926; lo verifiqué con `git apply --cached --check` en un índice aparte).

## Qué pasaba
`num()` (index.html:1534) y `numD()` (presupuesto.html:144) quitaban espacios y `₡¢$€£`, pero no los invisibles. Esos no son espacio para JavaScript (`\s` no cubre U+200E).
Entonces «₡950.000» + U+200E no calzaba con la regla de miles. Al final se borraba todo lo que no era dígito ni punto, y `Number("950.000")` daba 950.

## Lo reproduje antes de tocar nada (Playwright, reloj fijo 2026-09-30 10:00 −06:00)
- Ajustes → Salario «₡950.000» + U+200E. Probé fill, type y pegar, a 390 y 320. El salario quedó en 950.
  - Hoy pasó de «a ₡5,491 la hora» a **«a ₡5 la hora»**.
  - `S.earned` pasó de `[pay1, ontime1, h8]` a `[…, h40, h173, h346, h519, h1038, h2076]`, y siguen ahí al recargar.
- Ya pagué con «₡150.000» + U+200E guardó **150**.
- Presupuesto: `numD` dio 150 en los 6 casos.
- Con el invisible en medio («1\u200E.450.000»), `num` daba **0**.

## El arreglo (2 líneas)
En la primera limpieza de las dos funciones, la clase pasa de `[\s₡¢$€£]` (y `…%]` en el presupuesto) a:

`[\s₡¢$€£\u00AD\u200B-\u200F\u202A-\u202E\u2060-\u2064\u2066-\u2069]`

- Cada línea lleva su comentario `/* v7.51 · V750-3 · … */`.
- Sin lookbehind. Escapes `\u` en ASCII, no caracteres crudos, como `cleanName()`.
- Ojo para quien una los parches: la herramienta Edit convertía los `\u` en invisibles crudos. Los reescribí con un script y verifiqué 0 invisibles crudos en las líneas tocadas.
- U+FEFF no va en la clase porque `\s` ya lo cubre. Lo comprobé en node y en la prueba.

## Prueba nueva: `pruebas/v751/v750-3.py`
Usa assert, reloj fijo, imprime JSON y toma APP, PRES y CHROME del entorno. Con `SOLO=num|salario|pago|presupuesto` corre un solo caso.
- **num:** 17 invisibles (U+00AD, 200B–200F, 202A–202E, 2060, 2066–2069, FEFF), cada uno en 5 posiciones: después, antes, alrededor, en medio y con decimales. Más 13 controles que ya leían bien (a4 «¢», v7.25 decimales, vacío, letras).
- **salario:** el repro completo a 390 y 320 × fill, type y pegar. Revisa que el invisible sí llegue al campo, el salario de 950.000 (también al recargar), la línea de Hoy igual que antes y ningún sticker nuevo.
- **pago:** Ya pagué guarda 150.000, en las 6 combinaciones.
- **presupuesto:** `numD` con 6 invisibles, los controles de presupuestotest y una fila escrita en pantalla que guarda 400.000.

**Sin el parche falla en los 4 casos**, por separado (950, 150, «a ₡5 la hora», los 6 stickers, `[150,…]`). **Con el parche pasa** y no hay errores de consola.
Para correrla sin el parche no usé `git stash`, porque la pila se comparte con otros agentes. Guardé el diff de `app/`, restauré, corrí y volví a aplicar.

## Pruebas existentes (con el parche; leí los valores)
- campostest: a1–a14 pasan. a4 da 150000, 150000, 150000, 60000.5, 36.48, 50000, 150000 y el pago con ¢ 50000. Sin errores.
- presupuestotest: todo true, incluido `num`. Sin errores.
- presupuestocheck: 512 escenarios, 41 948 comparaciones, `fallas` vacío.
  - `split.monto` 0,5 es justo la tolerancia (`TOL = 0.5`).
  - D2, D7 y D9 siguen esperando a Wilmer, como antes.
- mathcheck: 240 escenarios con 0 diferencias, 400 nuevos sin fallas, `split_sum_bad` 0.
- invariantes: i1–i8 true, I18N 779 = 779. Sin errores.
- v725test: 0 false. Sin errores.
- wiztest: el único false es la marca «No la sé» de una deuda, que es un dato y no una verificación. Saldos 850000, 2400000 y 260000. Sin errores a 390, 360 ni 320.
- nametest: todo true. Sin errores.

## Lo que queda para quien arme v7.51
- **Regla 3:** este parche no sube el caché de `app/sw.js`. Hay que subirlo a `homecoming-v7.51` al unir; si cada arreglo lo subiera, los parches chocarían.
- **Regla 1:** el spec no se tocó. Falta una línea en la nota v7.51 del spec: «V750-3: un invisible pegado junto a un monto ya no lo divide entre mil (sin cambio visible)».
- **iPhone real:** sigue PLAUSIBLE. No medí si Safari en iOS mete U+200E o U+202A al pegar. El arreglo cubre igual ese caso.
- **Stickers ya regalados:** a quien ya le pasó le quedan h40–h2076. Este arreglo no los quita. Quitarlos sería un cambio aparte y lo tendría que decidir Wilmer.
- **Fuera de alcance:** «-5.000» se lee como 5 (el «-» rompe la regla de miles). No es este hallazgo y no lo toqué; lo saqué de mis controles para no dejarlo como si fuera lo correcto.

## Revisión (skill code-review, nivel bajo)
- Propuso agregar U+FEFF. **Lo rechacé con evidencia:** en JavaScript `/\s/.test('\uFEFF')` da true y la prueba lo cubre en 5 posiciones sin fallas.
- Recordó la regla 3 del caché. Va arriba, para quien una.

## Cómo llegué aquí
- **Supuse** que la rama correcta era `claude/dreamy-faraday-wt46rh`, aunque el worktree venía en `main`, que es viejo y no tiene `presupuesto.html` ni campostest. Moví la rama del worktree ahí antes de empezar; estaba limpia y no se perdió nada.
- **Pesé más** que el arreglo fuera mínimo. Toqué solo la primera limpieza de las dos funciones, como pedía el hallazgo. No hay otro lector de montos: los 22 `num()` de index.html pasan por ahí.
- **Dudas:**
  - Si U+2061–2064 (operadores invisibles) llegan alguna vez pegados. Los incluí porque venían en la sugerencia y no hacen daño.
  - Que «pegar» en Chromium se parezca a pegar en Safari de iPhone.
- **Sesgos:** tendía a confiar en la tabla del verificador. Por eso volví a medir todo en mi worktree antes y después, y no tomé su JSON como prueba.
- **Skills:** usé code-review (bajo). No aplicaban artifact-design, dataviz, docs ni los demás: el entregable es un parche y este informe corto, que el flujo pidió como archivo.
