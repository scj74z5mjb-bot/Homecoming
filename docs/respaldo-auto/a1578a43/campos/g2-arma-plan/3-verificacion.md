# g2-arma-plan · Verificación final (2026-09-30)

Script propio: `ver/v.py` (Playwright, Chromium 1194, servidor http.server en puerto al azar, apagado al final; reloj fijo 2026-09-28). Resultados: `ver/v_A1.json`, `ver/out_b.txt` (A2 A3 A5 A6 A7 A8), `ver/out_a4.txt`. Capturas en `ver/`. En todos los casos: 0 errores de consola, 0 pageerror, 0 diálogos. Líneas de index.html contadas sin la línea WEBP.

## Confirmados hoy (390 y 320)

| id | sev. | qué reproduje |
|---|---|---|
| A1 | alta | Tasa «abc», «diecinueve», «uno mil», «Infinity», «NaN», «💸», «½», «١٢٣», «'», «,», «.»: sin error, `apr:0` en localStorage y tras recargar; Deudas «mín. ₡31,000 · 0% · día 10». Igual con fill, keyboard.type y pegado (Ctrl+V). Editar el préstamo (19 %, póliza 6000) con «diecinueve»/«seis mil»: `apr:0, ins:0`, paso 5 pasa de «42 meses (febrero de 2030)» a «29 meses (enero de 2029)». |
| A2 | alta | «Todas mis deudas», «All my debts», «  Todas mis deudas  »: se guardan; en «Revisar mi plan paso a paso» la lista solo muestra «Tarjeta BAC · ₡300,000»; al «Empezar mi plan» queda solo Tarjeta BAC, también tras recargar. Control «Mi tarjeta»: se conserva. |
| A3 | media | Dos deudas (₡1,120,000), lo de más «5.000.000»: vista previa «¿Escribiste el total?…», pasa; paso 5 «Total al mes ₡5,056,000» y «Este mes pagás ₡1,157,300, porque ya anotaste pagos distintos a tu plan:» con `S.payments.length=0`; Deudas «Pagás ₡5,056,000 al mes, ₡5,000,000 más que los mínimos»; Hoy «Este mes ya pagaste ₡0 de ₡1,157,300.». Con «150.000» (no sobra) todo cuadra. El spec dice que el aviso no bloquea: el arreglo no debe bloquear. |
| A4 | baja (amplía R8-10/R8-06) | Lo de más 308 nueves: `budget:1e308`, paso 5 3071 px de ancho, Deudas 6028 px (también tras recargar), Tu plata 3086 px. Tasa 10^30 guardada `apr:1e30`; «-5000» → 5000. Mínimo 308 nueves aceptado (`min:1e308`), paso 5 «Tarjeta queda en cero en 1 mes». Solo con 30+ cifras o pegando. |
| A5 | baja | Póliza «1.000.000» con cuota ₡85,000: `ins:85000` sin aviso; paso 2 «Escribí por lo menos ₡39,000 aquí.», paso 5 «Con este pago la deuda no termina de bajar…» sin botón para terminar. Nunca menciona la póliza. La comparación con «Nueva deuda» del atacante es falsa (debtSave también recorta; el texto citado es de «Ya pagué»), como dijo el adversario. |
| A6 | baja | Saldo 25 nueves y mínimo 22 nueves; editar solo el nombre: campos «1e+25»/«1e+22», queda `balance:125, min:122` guardado. |
| A7 | baja | Deuda en ₡0 sale «Tarjeta pagada · ₡0»; al editar el saldo sale vacío y «Guardar cambios» da «Falta cuánto debés.». |
| A8+X1 | baja | Nombre pegado «U+202E AMOC 000,01₡»: paso 5 la fila se ve «₡10,000 COMA» y la frase entera sale al revés («orene) sesem 92 ne orec ne adeuq ₡10,000 COMA a nasap sabagap le euq 000,5₡ sol íhA…»). En Hoy a 320 el chevron de la fila sale «‹». `\u0000` y `\u0007` quedan en localStorage. Uno los dos: misma causa y mismo arreglo. |

## Arreglos mínimos
- A1: `wizRead` (1596-1600): tras leer `aprTxt`, `else if(!unk&&!/\d/.test(aprTxt))err=t('wz_err_rate')`; para préstamo, si `$('wIns').value.trim()` no está vacío y no tiene dígitos, el mismo error con otro texto existente o uno nuevo. Muestra un error donde antes no había: visible.
- A2: `isOnbDebt` (1574): `return d.onb!=null?!!d.onb:(d.name===…)`, y `wizRead` crea `onb:false`; `wizFinish` (1611) pone `x.onb=false` en vez de `delete x.onb`. Sin cambio visible.
- A3: paso 5 (1688): usar `wz5_month_diff` solo si hay pagos anotados este mes; y en `wizNext` st 2 (1607) o `wizFinish`, guardar como mucho lo que hace falta para pagar todo en un mes. No bloquear (spec). Texto nuevo si se avisa: decide Wilmer.
- A4: topes de R8-10 aplicados también en `wizRead` (wMin) y `wizNext` (wBudget 1607, wFund 1608); número decide Wilmer.
- A5: `wizRead` 1600: en vez de `d.ins=Math.min(d.ins,d.min)`, `if(!err&&d.ins>=d.min)err=…` (texto nuevo o reutilizado, decide Wilmer).
- A6: `wizFill` 1602: escribir montos con `Number(x).toLocaleString('en-US',{useGrouping:false,maximumFractionDigits:2})` o desaparece con el tope de A4.
- A7: `wizRead`/`wiz-add` (2008): al editar, aceptar saldo 0 si `wiz.debts[wiz.edit].balance===0`.
- A8/X1: `wizRead` 1597: `name.replace(/[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]/g,'')` (sin lookbehind); opcional `maxlength` (visible si se agrega).

## Descartados
Ninguno se refutó. A4 queda como ampliación de R8-10/R8-06, no como hallazgo nuevo aparte.

## Cómo llegué aquí
- Supuse que el onboarding por estado (`onbData`… `onbStep=5` y clic real en «onb-finish») equivale al real; el resto fue con clics y teclado reales.
- Pesé más lo que cambia la matemática sin aviso (A1, A2) sobre desbordes con números absurdos.
- Duda: A3 con un caso realista necesita lo de más mayor que toda la deuda, algo raro pero posible («escribí el total»). No reproduje el caso exacto del adversario (tarjeta ₡100,000 + ₡150,000), sí el de ₡5,000,000.
- Sesgo posible: partí de los informes previos y busqué confirmarlos; para compensar incluí un control («Mi tarjeta», lo de más 150.000) que debía salir bien, y salió bien.
