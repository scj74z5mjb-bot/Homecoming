# V750-3 · adversario 1 · APROBADO

Parche: `parche.diff`. Lo apliqué en un worktree limpio sobre `claude/dreamy-faraday-wt46rh` (9666926).
- `git apply --check` y `git apply`: limpios.
- Mi parche (`adversario-1.diff`) es idéntico byte por byte al del arreglador (sha256 de78a03b…). No cambié nada.

Ojo: el worktree venía en f4146a1, una base vieja sin `presupuesto.html`. Ahí el parche **no** aplica. Lo moví a 9666926 antes de empezar. Estaba limpio y no se perdió nada.

## 1. ¿Arregla lo que dice el hallazgo (rc-01)?
Sí. Corrí `pruebas/v751/v750-3.py` caso por caso con `SOLO`, sin el parche y con él (Chromium 1194, reloj fijo).

**Sin el parche, los 4 casos fallan con el síntoma del hallazgo:**
- **num:** U+00AD, U+200B–200F, U+202A–202E, U+2060, U+2066–2069 dan 950, 150, 0 o 60.0005.
- **salario:** «₡950.000» + U+200E deja el salario en 950.
  - Hoy pasa de «a ₡5,491 la hora» a «a ₡5 la hora».
  - Regala h40, h173, h346, h519, h1038 y h2076, que siguen al recargar.
- **pago:** Ya pagué guarda `total: 150`. El saldo baja de 620000 a 619850.
- **presupuesto:** `numD` da `[150, 150, 150, 150, 150, 150]`.

**Con el parche, los 4 pasan (EXIT 0):**
- **num:** `num_invisibles_malos` sale vacío y los 4 casos reales dan 150000. Los 13 controles leen igual que antes.
- **salario:** 950000 en los 6 casos (390 y 320 × fill, type y pegar), también al recargar.
  - Hoy sigue en «a ₡5,491 la hora».
  - Los stickers quedan en `[pay1, ontime1, h8]`.
- **pago:** guarda 150000 y el saldo queda en 470000, en las 6 combinaciones.
- **presupuesto:** `numD` da 150000 en los 6. La fila guarda 400000.
- Sin errores de consola.

## 2. ¿Rompe algo alrededor?
**Diff exacto:** solo cambian `index.html:1534` (`num`) y `presupuesto.html:144` (`numD`). Lo comparé línea por línea contra la copia de antes. La línea 374 (arte) no cambia.

**Fuzz en node.** Saqué las dos funciones de antes y de después tal como están en los archivos.
- 200 000 cadenas al azar sin invisibles, con dígitos, `.`, `,`, espacio, ₡, ¢, $, %, -, letras, NBSP, U+202F, U+FEFF, `e` y `+`. Las cuatro funciones dan **idéntico** en el 100 %.
  - Era de esperar: si la cadena no trae invisibles, la nueva primera limpieza hace lo mismo que la vieja.
- 200 000 cadenas con invisibles metidos al azar. `nuevo(con invisibles) == viejo(sin invisibles)` en el 100 %.

**Todos los números que lee la app pasan por ahí.** Hay 28 lugares que leen montos de un campo y todos usan `num('…')`. El presupuesto lee todo con `numD`/`num`. No hay otro lector:
- `+$('yMon').value` es un select;
- los `input` listeners llaman a `num`;
- `parseFloat` solo aparece en un `getComputedStyle`.

**Pruebas existentes de la zona.** Las corrí con el parche y leí cada valor:
- **campostest:** EXIT 0 y sin errores de consola.
  - a4 da 150000 ×3, 60000.5, 36.48, 50000 y 150000; `pago_con_¢` da 50000.
  - a1–a14 salen como esperan sus assert.
- **invariantes:** i1–i6 e i8 true, `i6_leaks` vacío. I18N es 779 = en 779.
  - undo ok; confirm y tour bien; `errors: []`.
- **mathcheck:** 240 escenarios con 0 diferencias y 239 pagados. 400 nuevos sin fallas, `split_sum_bad` 0.
- **presupuestotest:** las 31 verificaciones en true y las 7 listas de errores vacías.
- **presupuestocheck:** 512 escenarios, 41 948 comparaciones, `fallas` vacío y sin errores de consola. D2, D7 y D9 siguen esperando a Wilmer, como antes.
- **v734test** (Tu plata usa el salario): 0 false y sin errores.
- **wiztest:** los tres `false` son datos y no verificaciones fallidas.
  - Dos son la marca «No la sé» de las deudas; el otro, `banner: false` después de terminar el plan.
  - Saldos 850000, 2400000 y 260000. Sin errores a 390, 360 ni 320, y `layout_problems` vacío.

## 3. Reglas
- **Regla 5:** `grep -c '(?<'` da 0 en index.html, presupuesto.html, guia.html y encuesta.html. El diff no trae lookbehind.
  - La clase usa escapes `\u` en ASCII, sin flag `u`, y funciona desde ES3. Confirmé que no hay invisibles crudos en las líneas tocadas.
- **Regla 4:** el texto reemplazado aparecía 1 vez en cada archivo (`.replace(/[\s₡¢$€£]/g,'` y `…%]/g,'`). `const num=id=>` y `const numD=v=>` siguen apareciendo 1 vez.
- **Reglas 6 y 7:** el parche no pinta nada en pantalla, así que no hay texto de usuario que escapar.
  - El diccionario I18N (líneas 383 y siguientes) no cambió ni un byte.
  - Paridad 779 = 779. No hay texto visible nuevo; el comentario `/* v7.51 · V750-3 … */` está en el JS.
- **Regla 10:** mathcheck pasa (arriba).

## 4. Casos borde del arreglo
Usé un script propio, `adv1/bordes.py`, fuera del worktree. Con el parche da EXIT 0 y sin errores de consola. Sin el parche falla.
- **Bienvenida a 320 px, de noche y de día,** pegando «3.500.000» entre U+202A y U+202C, «₡180.000» + U+200E y «950.000» entre U+2066 y U+2069.
  - `onbData` queda en 3500000, 180000 y 950000, sin aviso de salario bajo, y se revelan 637 h.
  - Hoy dice «₡3,500,000 · a ₡5,491 la hora». Al recargar sigue en la app con 950000, sin desborde horizontal.
  - Sin el parche, la bienvenida se traba: el salario se lee como 950 y sale el aviso de salario bajo.
- **Sin deudas, de noche:** el salario «₡1.200.000» + U+200E queda en 1200000, también al recargar, sin stickers nuevos.
- **Armá tu plan a 360:** saldo «850.000» + U+200B, tasa «36,48» + U+200E y mínimo entre U+202A/U+202C. Guarda 850000, 36.48 y 60000.
- **Datos de ejemplo:** «Me cayó plata extra» con «50.000» entre U+2066 y U+2069.
  - La vista previa dice «Bajan ₡50,000 de Tarjeta BAC. Eso son 6 horas a casa.» y se guarda 50000.
- **El otro teléfono:** `okShared(shared())` y `okFile(S)` dan true después de ese pago. Lo que viaja ya es un número; el parche no toca la fusión ni la validación.
- **320, 360 y 390 px:** cubiertos por la prueba nueva, wiztest y bordes.py. Recargar y noche, arriba.

## Lo que no bloquea (para quien arme v7.51)
- **Regla 3:** el parche no sube `homecoming-v7.50` en `app/sw.js`. Hay que subirlo al unir.
- **Regla 1:** el spec no tiene nota v7.51. Falta la línea de V750-3 (sin cambio visible).
- **Invisibles que no cubre:** U+061C (marca árabe, también es de bidi), U+180E, U+034F y U+FE0F siguen dividiendo entre mil. Lo medí en node: «150.000» con U+061C adelante da 150.
  - El hallazgo no los pedía y `cleanName()` tampoco los quita.
  - En Costa Rica casi no deberían llegar, porque U+061C sale de teléfonos en árabe. Lo dejo anotado, sin evidencia de que pase.
- **Stickers ya regalados:** a quien ya le pasó le quedan h40–h2076. Quitarlos lo decide Wilmer.
- **iPhone real:** no medí si Safari en iOS mete U+200E al pegar. El arreglo cubre el caso igual.

## Cómo llegué aquí
- **Supuse** que la rama de hoy es 9666926. Lo confirmé con `git rev-parse` antes y después.
- **Pesé más** la prueba de equivalencia (fuzz) que las pruebas de pantalla. Muestra que, para todo lo que no trae invisibles, el lector es el mismo de antes, y eso es lo que podía romper algo alrededor.
- **Para no fiarme de la prueba del arreglador,** la corrí sin el parche y vi fallar los 4 casos con el síntoma del hallazgo. Además escribí casos propios (bienvenida, noche, sin deudas, Armá tu plan, plata extra, el otro teléfono) y también los vi fallar sin el parche.
- **Dudas:**
  - Que pegar en Chromium se parezca a pegar en Safari de iPhone.
  - Los invisibles raros que quedan fuera.
- **Sesgos:** un parche de 2 líneas invita a aprobar rápido. Por eso busqué otros lectores de montos y medí con fuzz en vez de asumir.
- **Skills:**
  - Cargué code-review (bajo), como pide la regla 11. Revisó otro diff (servidor y sw.js contra una base vieja) y no cubrió las 2 líneas de este parche, así que no lo cuento como evidencia. La revisión real es la de arriba.
  - No aplicaban artifact-design, dataviz ni docs: el entregable es este informe, que el flujo pidió como archivo.
