# g7-presupuesto · Ataque a los campos de app/presupuesto.html

Sobre el repo tal cual (v7.49), sin tocarlo. Chromium 1194, servidor http local, reloj fijo 2026-09-29, datos «Ver un ejemplo» (pareja Ana y Luis) con ids fijos.
Scripts: `ataque.py` (1950 casos: 13 campos × 50 cargas × fill / keyboard.type / pegar con Ctrl+V), `foco.py` (reproducciones con capturas a 390 y 320), `umbral.py`, `base_ov.py`. Resultados: `res_390_*.json`, `foco.json`, capturas en `shots/`.
Ojo: el borrador guarda en `homecoming.v7.presupuesto-borrador`, no en `homecoming.v7.proto`. En los 1950 casos `homecoming.v7.proto` no se tocó (null antes y después).
En los 1950 casos no hubo ningún error de consola, ningún pageerror y ningún diálogo. El HTML (`<b>1</b>`, `"><img onerror>`) se escapa bien en todas partes.

## Campos del grupo
| Campo | Dónde | type / inputmode / pattern / maxlength | Quién lo lee |
|---|---|---|---|
| Tu nombre `#n1`, Su nombre `#n2` | Armar › ¿Quiénes? | text / – / – / 20 | change: `trim().slice(0,20)` (l. 305) |
| Aguinaldo `#agui1`, `#agui2` | Armar › Lo que entra | text / decimal / – / – | `num()` (l. 144–145) |
| Sobre inicial `#sobreIni` | Gastos del año | text / decimal / – / – | `num()` |
| Ingreso: nombre, monto, día | fila de ingreso | nombre text sin maxlength; monto decimal; día numeric | nombre `slice(0,40)` (l. 309); monto `num()`; día `match(/\d+/)` y lo limita a 1–31 (l. 311) |
| Gasto: nombre, monto (+ menús) | filas de los 6 grupos | igual que el ingreso | igual |
| Gasto del año: nombre, monto | Gastos del año | igual | igual |
| «Ana pone» `#pct1` (y `#pct2`, deshabilitado) | El mes › Quién pone qué › Otro | text / decimal / – / – | `numD()` con `Math.min(100,…)`, en input y en change (l. 306, 331) |
| CSV | «Descargar para Excel» | – | `csv()` (l. 279) |

`numD` (l. 144) es una **copia** del `num()` de index.html, así que tiene sus mismos defectos (R8-01, R8-02, R8-06). Si se arregla solo index.html, el presupuesto sigue igual.

## Hallazgos

### g7-presupuesto-A1 · media · CONFIRMADO: un monto muy largo pone «∞», «Infinity %» y «NaN %» en pantalla, y al recargar se borra sin avisar
- **Campos:** todos los montos (ingreso, gasto, gasto del año, aguinaldo, sobre inicial). Carga: 400 nueves, igual con fill, type o pegando; pasa con cualquier cosa de más de ~309 dígitos.
- **Qué pasa (foco.py, 390 y 320):** `numD` devuelve `Number("999…")=Infinity` y `Math.max(0,Infinity)` lo deja pasar. El campo muestra «∞» y el total del grupo «₡∞». En «El mes» se lee «Te falta ₡∞», «Gastos Infinity %», «Infinity % de lo que entra», «Este mes faltan ₡∞», «Ana pone el Infinity % de lo que gana y Luis el NaN %: Ana ₡∞ y Luis ₡0.», y «Ana le pasa ₡0 a Luis cada mes.» (captura `shots/w320_A_result.png`). El CSV trae `Casa;Alquiler;Infinity`, `Resumen;Falta;-Infinity` y `Pareja;Luis: le toca;NaN`.
- **Guardado:** `JSON.stringify` convierte Infinity en `null` y en localStorage queda `"monto":null`. Al recargar el Alquiler vale 0 y la pantalla dice «Te queda ₡624,750»: el dato se perdió sin avisar.
- **Arreglo:** en `numD`, `const x=Number(...); return isFinite(x)?Math.max(0,x):0` (lo mismo hace index.html desde v7.45). Mejor aún, con un tope razonable (ver A3).

### g7-presupuesto-A2 · media · CONFIRMADO: «Ana pone» con letras queda en 0 %, y «33.333» sube a 100 %
- **Campo:** `#pct1` (El mes › Quién pone qué › Otro).
- **Qué pasa:** vacío o solo espacios vuelve al valor anterior, como dice el comentario de la línea 329. Pero `abc`, `uno mil`, `½`, `١٢٣`, `１２３`, `💸`, `Infinity`, `NaN`, `'` y `"` guardan **0**. Se lee «Ana pone el 0 % de lo que gana y Luis el 138 %: Ana ₡0 y Luis ₡858,250.», y `D.pct1=0` sigue ahí después de recargar.
- `33.333` y `12.500` se leen como miles (33333 y 12500) y `Math.min(100,…)` los deja en 100: «Ana pone el 101 % de lo que gana y Luis el 0 %». Lo mismo pasa con `1a2b3`, `1e400`, `¢150.000` y `🔥100`. Como corre con cada tecla (`input`), escribir «33.333» muestra 33.3 → 33.33 → 100.
- `-40` y `−40` dan 40 (el signo se ignora, familia de R8-06). `1e9` da 19.
- **Arreglo:** si el texto no trae ningún dígito ASCII, tratarlo como vacío (volver a `pct0`). Para porcentajes, no aplicar la regla de miles. Un valor mayor que 100 debería volver a `pct0` en vez de convertirse en 100.

### g7-presupuesto-A3 · baja · CONFIRMADO: un monto de 13 dígitos saca «El mes» de la pantalla a 320 px, y el CSV sale en notación científica
- **Campos:** montos. Con 13 dígitos a 320 px, «El mes» tiene `scrollWidth` 329 (18 dígitos: 428; a 390 px desborda desde 18 dígitos). Con 30 dígitos, «Quincenas» también desborda y en Armar el total del grupo (`span.hint`) llega a 372 px a 320. Sin la carga, todas las pestañas miden exactamente 320 y 390 (`base_ov.py`).
- Un número de cuenta o un IBAN pegado por error («CR05…», 20 dígitos después de quitar las letras) cae ahí.
- El CSV escribe `Casa;Alquiler;1e+30` y `Resumen;Falta;-1e+30`. El campo muestra «1,000,000,000,000,000,000,000,000,000,000», que no es lo que se escribió (se perdió precisión).
- **Arreglo:** un tope (por ejemplo, ₡999.999.999.999). Lo que pase del tope no se guarda.

### g7-presupuesto-A4 · media · CONFIRMADO (misma familia que R8-01, R8-02 y R8-06, pero en otra copia): los montos del presupuesto convierten texto en números equivocados sin avisar
- Tabla de `ataque.py`, igual en todos los montos: `¢150.000`→150, `CRC 150.000`→150, `150.000 colones`→150, `1'000.000`→1000, `1e9`→19, `1e400`→1400, `0x1F`→1, `-5000` y `−5000`→5000, `1a2b3`→123, `=1+1`→11, `12\t34`→1234, `abc` / `Infinity` / `NaN` / `½` / `١٢٣` / `１٢٣`→**0**.
- **Lo que rompe aquí:** con `abc` en el salario de Luis, ese ingreso queda en 0, el resultado pasa a «Te falta» y el CSV exporta `Resumen;Falta;-345250`. No hay mensaje y el campo vuelve vacío, así que el monto anterior se pierde.
- **Arreglo:** el mismo que se decida para `num()` de index.html (R8-01, R8-02), aplicado a `presupuesto.html:144`. Si el texto no se entiende, conservar el monto anterior. Hay que agregar los mismos casos a `presupuestotest.py`.

### g7-presupuesto-A5 · baja · CONFIRMADO: el día de pago agarra el primer número que encuentre
- **Campo:** «Día» del ingreso mensual (l. 311). `-5000`→31, `¢150.000`→31, `33.333`→31, `50,5`→31, `1.000.000`→1, `1e9`→1, `<b>1</b>`→1, `15.5`→15. Con `abc`, `½`, `١٢٣` o `１２`, el campo vuelve a 30 sin decir nada. `0`→1 y `32`→31, como se espera.
- El día solo decide la quincena (≤15 o >15), así que el daño es poco. Aun así, «-5000» o «¢150.000» cambian la quincena del ingreso sin aviso.
- **Arreglo:** aceptar solo `^\s*\d{1,2}\s*$` entre 1 y 31; si no calza, volver al valor anterior.

### g7-presupuesto-A6 · baja · CONFIRMADO: el nombre cortado a 40 parte un emoji a la mitad
- **Campos:** nombre de ingreso, de gasto y de gasto del año (`slice(0,40)`, l. 309, que cuenta unidades UTF-16). Carga: «a» + 40 «💸». El último carácter guardado es `\ud83d` solo. En el CSV sale `a💸…💸�`.
- **Arreglo:** cortar por caracteres completos: `Array.from(v.trim()).slice(0,40).join('')`.

### g7-presupuesto-A7 · baja · CONFIRMADO en el archivo, PLAUSIBLE en Excel: caracteres de control en nombres pasan al CSV y esquivan la protección contra fórmulas
- Nombres con `\u0000` o `‮` (inversión de texto) se guardan tal cual (`trim()` no los quita) y salen crudos en el CSV. `\u0000=1+1` empieza con NUL, así que `c()` (l. 279) no le antepone el apóstrofo: el CSV contiene `Casa;\x00=1+1;350000`. No abrí Excel. Si Excel descarta el NUL, la celda quedaría como la fórmula `=1+1`.
- `‮` da vuelta el texto en pantalla y en el CSV, por ejemplo «‮Alquiler 000.05» (captura `shots/w390_E_rlo.png`).
- **Arreglo:** al guardar un nombre, quitar `[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]` (sin lookbehind). En `c()`, revisar el primer carácter después de quitar esos mismos.

## Tabla campo × carga (resumen; el detalle de cada caso está en res_390_*.json)
Los tres métodos (fill, type, pegar) dieron lo mismo, salvo el salto de línea: con type, Enter cierra el campo y se guarda «12». Los campos son de texto, no `type=number`, por eso se comportan igual.

| Carga | Montos (ingreso, gasto, año, aguinaldo, sobre) | Ana pone (pct1) | Día | Nombres (n1, n2, filas) |
|---|---|---|---|---|
| abc, uno mil, 💸, ½, ², ١٢٣, １２３, ' y " | 0, el monto anterior se pierde (A4) | 0 % (A2) | sin cambio (30) | se guarda tal cual, escapado |
| 12abc, abc12 | 12 | 12 | 12 | tal cual |
| 1a2b3 | 123 | 100 | 1 | tal cual |
| vacío, espacios | 0 | vuelve al anterior | sin cambio | vacío; n1 muestra «Yo» |
| 0 | 0 | 0 | 1 | «0» |
| -5000, −5000 | 5000 (R8-06) | 100 | 31 | tal cual |
| 1e9 / 1e400 / 0x1F | 19 / 1400 / 1 | 19 / 100 / 1 | 1 | tal cual |
| Infinity, NaN | 0 | 0 | sin cambio | tal cual (no rompe nada) |
| 30 nueves | 1e30, desborde, CSV 1e+30 (A3) | 100 | 31 | n1 cortado a 20 |
| 400 dígitos | ∞, Infinity %, NaN %, se pierde al recargar (A1) | 100 | 31 | cortado a 20 / 40 |
| 1.000.000, 1,000,000, 1 000 000 | 1000000 | 100 | 1 | tal cual |
| 1.000,50, 1,000.50 | 1001 | 100 | 1 | tal cual |
| 1'000.000 | 1000 (R8-01) | 100 | 1 | tal cual |
| ₡150.000 / ¢150.000, CRC, colones | 150000 / 150 (R8-01) | 100 | 31 | tal cual |
| $20, 20 dólares | 20 | 20 | 20 | tal cual |
| 🔥100 | 100 | 100 | 31 (100 limitado a 31) | tal cual |
| `<b>1</b>`, `"><img …>` | 1 | 1 | 1 | escapado, sin ejecutar |
| salto de línea, tab | 1234 (type: 12) | 100 | 12 | el input los aplana |
| \u0000, ‮ | 12, 12345 | 12, 100 | 1, 31 | crudos en el CSV (A7) |
| 5000 letras | 0 | 0 | sin cambio | 20 / 40 caracteres; sin desborde a 320 |
| 33.333, 12.500 | 33333, 12500 | 100 (A2) | 31, 12 | tal cual |
| =1+1, -HYPERLINK, @SUM | 11, 0, 1 | 11, 0, 1 | 1, 30, 1 | el CSV antepone «'» (bien) |

No se probó (no existe en el borrador): fechas. El único campo de fecha es «Mes», que es un menú.

## Cómo llegué aquí
- Leí R8.md y R3.md y el código completo del borrador. Vi que `numD` es una copia del `num()` viejo de index.html, así que no reporté como nuevas las conversiones ya conocidas (A4 las junta y cita R8). Me concentré en lo que rompe algo propio del presupuesto: Infinity (A1), el porcentaje (A2) y el CSV.
- Supuse que la matriz a 390 px cubre 320 px, porque la lógica no depende del ancho. A 320 solo repetí lo que rompió (A1, A2, A3) y también falló ahí.
- Duda: A7 en Excel real. No abrí Excel ni ningún .xlsx, por eso esa parte es PLAUSIBLE.
- Sesgo posible: con mis banderas automáticas marqué «Infinity» y «NaN» cuando eran nombres escritos a propósito. Los revisé a mano y los descarté como falsos positivos. A3 depende de cuán realista sea pegar un número de 13 dígitos; por eso la dejé en baja.
