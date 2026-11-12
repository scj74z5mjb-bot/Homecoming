# Plan: campos que aceptan letras y números raros

Para Wilmer · 2026-09-30 · base: v7.49 (`app/sw.js` = `homecoming-v7.49`)

## Lo corto

8 grupos intentaron romper los campos. Salieron **49 hallazgos confirmados y 2 plausibles**. Ninguno deja la app en blanco ni ejecuta HTML: `esc()` aguantó en todos los casos. Lo grave es otra cosa:

1. **Se pierden datos sin aviso.** Una deuda llamada «Todas mis deudas» se borra sola. Si deshacés un pago absurdo, la deuda queda en ₡0. Un nombre de 6 millones de letras llena el almacenamiento.
2. **La matemática se rompe en silencio.** Una tasa escrita con letras se guarda como 0 %. «¢150.000» se guarda como ₡150. «325000+325000» se guarda como 325 mil millones. Un aguinaldo con letras se borra.
3. **Hay stickers regalados que se quedan para siempre** y viajan al otro teléfono. Pasa con un salario de ₡650 o con «Lo básico» de ₡800.
4. **Un archivo o el otro teléfono pueden meter datos imposibles:** montos negativos, salario 0 o moneda «9».

Casi todo sale de **6 causas**. La principal es `num()` (index.html:1530): cuando no entiende un texto devuelve 0 o un número equivocado, y casi ningún «Guardar» revisa si lo entendió.

Separé los arreglos en dos listas:
- **(a) Sin cambio visible.** Quien escribe bien no nota nada. Se pueden hacer ya, cada uno en su commit.
- **(b) Necesitan spec y tu aprobación.** Hay mensajes nuevos, rechazos de lo que hoy se acepta callado, o cambios en lo que se ve. Van con el texto exacto en ES y EN.

---

## 1. Causas raíz (deduplicado)

| # | Causa | Función culpable | Hallazgos que explica |
|---|---|---|---|
| C1 | `num()` adivina: devuelve 0 si no entiende, quita el «-», pega números («325000+325000»), lee «¢150.000» como 150 y «1e9» como 19, y no tiene tope (1e308 pasa como finito) | `index.html:1530 num` (y su copia `presupuesto.html:144 numD`) | g1-A1, g2-A1, g2-A4, g3-A2, g3-X1, g4-A1, g4-A2, g4-A5, g4-A6, g4-X1, g6-A2, g6-A3, g6-A5, g6-A7, g8-A1, g8-A2, g8-A4, g7-A1, g7-A3, g7-A4 (más R8-01, R8-02, R8-06 y R8-10 de la revisión anterior) |
| C2 | Los «Guardar» no validan (o validan menos que Armá tu plan) | `settings-save` 2039, `ess-save` 1995, `budget-save` 2067, `yearly-save` 2077, listener `agui` 2080, `wizRead` 1596-1600, `wizNext` 1607, `onbNext` 1271, `payConfirm` 1541, `extraConfirm` 1556, ¿Y si…? `run` 1817-1837 | g1-A1, g2-A1, g2-A3, g2-A4, g2-A5, g3-A2, g3-A4, g4-A6, g4-A7, g6-A2..A5 |
| C3 | Infinity y NaN llegan a guardarse (localStorage los vuelve `null`) y las cuentas no chequean `isFinite` | `payConfirm` 1543, `undo-pay` 2013, `principalOf` 1171, `cents` 1188, `goalLine`/`vSavings` 1401, `money` 1166 | g3-A1, g3-X1, g8-A4, g4-A4, g5-A4, g8-A5, g5-A8, g7-A1 |
| C4 | Los nombres se guardan sin limpiar: caracteres de control, U+202E (da vuelta el texto) y sin límite de largo | `onbNext` 1271, `settings-save` (sName), `wizRead` 1597, `debtSave` 1800, `yearly-save` 2077, `icsEsc` 1697, `csv` 1463, `presupuesto.html:305/309` | g1-A3, g2-A8, g3-A5, g4-A9, g5-A9, g8-A6, g8-A8, g7-A6, g7-A7 |
| C5 | Lo que llega de un archivo o del otro teléfono solo se revisa por tipo, no por rango | `okShared` 1908-1915 | g5-A1, g5-A2, parte de g3-A1 (acepta `interest:null`) y el contagio de g8-A1 |
| C6 | Lógica puntual que falla con datos raros | `isOnbDebt` 1574 (por nombre), `t()` 1089 (reemplazo encadenado), `wizFill` 1602, `normKey` 1892, `syncConfirm` 1962, `fund-undo` 2071, `dueMin` contra la fila de Deudas 1329, paso 5 1688 | g2-A2, g8-A7, g2-A6, g2-A7, g5-A5, g5-X1, g5-A6, g5-A7, g4-A3, g1-X1, g2-A3 |

Los **stickers regalados** (g4-A1, A2, X1, g8-A1, A2, g3-A2, A4) no son una causa aparte. Son la consecuencia de C1 y C2 más la regla del spec «Stickers ganados se quedan» (spec, línea 161). Si se arregla C1+C2, casi no pasan. Lo que queda (un error de dedo con números buenos, «650» en vez de «650000») es decisión tuya (ver b2-12).

---

## 2. Orden por severidad

1. **Pérdida de datos:** g2-A2 (deuda borrada por su nombre), g3-A1/X1 + g8-A4 (Deshacer deja la deuda en 0 o en Infinity), g6-A2 + g4-A6 (aguinaldo, pago y lo básico a 0 sin aviso), g8-A6 (almacenamiento lleno), g7-A1/A4 (presupuesto).
2. **Matemática rota:** g2-A1 (tasa 0 %), R8-01 «¢» ÷ 1000, g4-A5 (números pegados), g2-A3 (paso 5 dice pagos que no existen), g3-X1 (Deshacer no devuelve el saldo exacto), g1-X1 (tres mínimos distintos), g7-A2 (porcentajes).
3. **Contagio al otro teléfono:** g5-A1, g5-A2, g8-A1 (stickers y salario malos viajan).
4. **Stickers regalados para siempre:** g4-A1, A2, A3, X1, g3-A2, A4, g8-A2.
5. **Pantalla fea o confusa:** «undefined NaN», «₡-0», notación científica, texto al revés, desbordes, ¿Y si…? con respuestas falsas, la clave que no pega.

---

## 3. Lista (a): arreglos sin cambio visible

Ninguno agrega texto, cambia diseño ni cambia lo que ve quien escribe bien. Van en el orden en que los haría, un commit por fila (regla 2). Todos van sin lookbehind (regla 5).

Las pruebas nuevas van en **`pruebas/campostest.py`** (usa `assert`, reloj fijo, 390 y 320 px, `fill` + `keyboard.type` + pegar con Ctrl+V). Cada caso lleva el id del hallazgo y tiene que fallar con v7.49.

### a1 · La deuda «Todas mis deudas» ya no se borra (g2-A2, alta)
- **Archivo y función:** `index.html` 1574 `isOnbDebt`, 1597 `wizRead`, 1611 `wizFinish`.
- **Cambio:** `isOnbDebt=d=>d.onb!=null?!!d.onb:(chequeo por nombre de hoy)`. En `wizRead`, la deuda nueva lleva `onb:false`. En `wizFinish`, `x.onb=false` en vez de `delete x.onb`. Las deudas viejas sin `onb` siguen como hoy.
- **Prueba:** crear en Armá tu plan una deuda «Todas mis deudas» de 620000 y otra «  All my debts  ». Revisar el plan, «Empezar mi plan» y recargar. `assert` que están las 2 deudas en `S.debts` y en localStorage. Control: la deuda de la bienvenida sigue reemplazándose como hoy (onbtest y wiztest siguen pasando).

### a2 · Pagos imposibles no se guardan y Deshacer siempre devuelve el saldo exacto (g3-A1, g3-X1, g8-A4)
- **`payConfirm` 1541-1543:** calcular antes de guardar. Si `!isFinite(tot)||!isFinite(i)||!isFinite(ins)`, o `Math.abs(principalOf({total:tot,interest:…,ins})-k)>.005`, no guardar y mostrar `pay_bad`, un texto que ya existe. Esto solo lo ve quien pega 20 o más dígitos o un IBAN.
- **`extraConfirm` 1556:** mismo chequeo de `isFinite`.
- **`undo-pay` 2013:** `const k=principalOf(last); if(d&&isFinite(k)) d.balance=cents(d.balance+k)`.
- **`debtSave` 1800:** si el saldo nuevo no es finito, no guardar el campo. Los topes con mensaje van en b1-1.
- **Prueba:** Ya pagué con 308 nueves, con 22 nueves y con «CR05015202001026284066». `assert` que no se agrega el pago, que `S.earned` no cambia y que el ancho del documento es ≤ ancho de pantalla. Con un pago normal de 100000 → Deshacer → `assert` que el saldo vuelve exacto (al centavo) sin recargar y después de recargar. Extender `v725test.py` con esa misma vuelta exacta.

### a3 · Lo que llega de un archivo o del otro teléfono se revisa por rango (g5-A1, g5-A2, parte de g3-A1)
- **`okShared` 1908-1915:**
  - `salary>=0` y `hours>0`.
  - Montos ≥ 0 en deudas (`balance`, `apr`, `min`, `ins`), en pagos (`total`, `interest`, `ins`, finitos y **no null**), en `yearly.amount`, `fund.balance`, `fund.monthly`, `essentials`, `budget` y `aguinaldo`. `fund.log[].amount` puede ser negativo: es a propósito.
  - `cur` solo de la lista `['₡','$','€','£','MX$']`, o sin moneda.
  - `payday`, `due` y `month` se normalizan (redondear y acotar), no se rechazan, porque hay teléfonos con `payday` 15.5 (R8-05).
- El rechazo usa los textos que ya existen (`restore_bad`, `sy_err_*`).
- **Antes de subirlo:** correr el corpus de 3.994 estados de v7.45, para no rechazar respaldos buenos.
- **Prueba:** extender `seguridadtest.py`: `.json` con `balance:-500000`, `salary:0`, `hours:0`, `cur:"9"`, `payments[].interest:null` → `assert` que se rechaza y que S no cambia. Lo mismo por el servidor local (teléfono B no aplica). Un respaldo bueno sí se aplica.

### a4 · `num()` entiende «¢» y el espacio duro (parte de R8-01)
- **`num` 1530:** en la primera limpieza, agregar `¢` y ` ` a `[\s₡¢$€£]`. «¢150.000» → 150000, igual que «₡150.000». Quien escribe «¢» hoy ve un número mil veces menor. Con el arreglo ve el que escribió; no hay texto nuevo.
- **Prueba:** tabla de `num()` en `campostest.py`: `¢150.000→150000`, `₡60.000,50→60000.5`, `150.000→150000`, `36,48→36.48`. Punta a punta: Ya pagué con «¢50.000» guarda 50000.
- **Ojo:** «CRC 150.000» o «150.000 colones» los dejo para b1-1, porque ahí se rechazan con mensaje.

### a5 · Nada de «undefined NaN» ni años 52026 en el ahorro (g4-A4, g5-A4, g8-A5)
- **`goalLine`/`vSavings` 1401:** usar `sav_goal` solo si `S.fund.monthly>=1 && n<=600 && isFinite(d.getTime())`. Si no, usar `sav_goal_nomo`, que ya existe.
- **`settings-save` 2039:** `S.fund.monthly=Math.round(num('sFund'))`.
- **Prueba:** sFund «0,01», «0,1», «1» y sEss con 13 nueves. `assert` que el texto de Tu plata no contiene «undefined», «NaN» ni un año de 5 cifras, también después de recargar.

### a6 · Nunca «₡-0» (g5-A8)
- **`money` 1166:** `(Math.round(n)||0).toLocaleString('en-US')`.
- **Prueba:** mínimo 0 → `assert` que «-0» no aparece en ninguna pestaña.

### a7 · Nombres limpios: sin caracteres de control ni U+202E (g1-A3, g2-A8, g3-A5, g4-A9 parte, g5-A9, g8-A8)
- **Función nueva junto a `esc`:** `cleanName=s=>String(s==null?'':s).replace(/[\u0000-\u001F\u007F​-‏‪-‮⁦-⁩]/g,'').trim()`. Sin lookbehind.
- **Dónde se usa:** `onbNext` 1271, el input `onbName` 1985, `sName` en settings-save 2039, `wizRead` 1597, `debtSave` 1800 y `yearly-save` 2077. También dentro de `icsEsc` 1697 y de `csv` 1463, para limpiar los datos viejos.
- **Qué no cambia:** los largos que ya existen (30 para el nombre). El límite nuevo de largo es visible y va en b2-10.
- **Prueba:** «‮Ana», «Tar\u0000je\u0007ta» y «‮Tarjeta BAC» en los 5 campos. `assert` que lo guardado no trae esos caracteres, que el .ics y el CSV tampoco, y que nametest sigue pasando.

### a8 · Un nombre con {llaves} o «1 horas» no cambia la frase (g8-A7)
- **`t()` 1089:** reemplazar en una sola pasada.
  1. Los valores que no son números entran como marcas temporales.
  2. Se corre `plural()`.
  3. Se ponen los valores en su lugar con `s.replace(/\{(\w+)\}/g,(m,k)=>k in v?String(v[k]):m)`.
- **Prueba:** deuda «Tarjeta {hours} {amount}» y «Tarjeta 1 horas». `assert` que la vista previa de Ya pagué y el .ics traen el nombre literal. `invariantes.py` (paridad) sigue pasando.

### a9 · Editar una deuda no la corrompe ni trabaja con saldo 0 (g2-A6, g2-A7, parte de g6-A7)
- **`wizFill` 1602:** escribir los números con `Number(x).toLocaleString('en-US',{useGrouping:false,maximumFractionDigits:2})`, así nunca sale «1e+25».
- **`wizRead`:** al editar, aceptar saldo 0 si la deuda ya tenía 0. `wizFill` escribe «0».
- **Aguinaldo 1413:** pintar el valor sin notación científica, de la misma forma.
- **Prueba:** saldo 25 nueves, cambiar solo el nombre → `assert` que el saldo es igual. Deuda en 0 → cambiar el nombre → guarda sin error.

### a10 · La clave y el código se pegan como los da la app (g5-A5, g5-X1, g5-A6, g5-A7)
- **`#syConf` 1958:** `maxlength="48"`, y `syncConfirm` compara `normKey(v).slice(-4)`.
- **`syncConfirm`:** `syErr('')` cuando coincide.
- **`normKey` 1892:** `String(s||'').normalize('NFKC').toUpperCase().replace(/[^0-9A-Z]/g,'').replace(/O/g,'0').replace(/[IL]/g,'1')`. Esto quita la raya, el guion corto, el punto, las comillas, U+200B y los dígitos anchos.
- **Ojo:** confirmar antes que el alfabeto Crockford de la app mapea O→0 e I/L→1. Si no, sacar esa parte.
- **Prueba:** extender `synctest.py`: pegar la clave entera de «Copiar» → se activa. « XXXX» → se activa. «ZZZZ» y después la buena → el error se borra. Unirse con «TXC7A—WAM8N» y «ＤＤ０ＴＳＦＮ８ＪＪ» → conecta.

### a11 · El paso 5 no inventa «pagos anotados» (g2-A3, la parte del texto)
- **1688:** usar `wz5_month_diff` solo si hay pagos anotados este mes, no solo porque `mpSum≠budget`. El tope a lo de más va en b2-7.
- **Prueba:** lo de más «5.000.000» con 2 deudas y sin pagos → `assert` que el paso 5 no muestra el texto de «ya anotaste pagos».

### a12 · Deshacer en el ahorro quita solo los stickers que dio ese movimiento (g4-A3)
- **`fund-save` 2073:** guardar `gave` como hace `markGave` en los pagos (1546).
- **`fund-undo` 2071:** quitar esos ids de `S.earned`.
- Es la misma regla que el spec ya dice para Deshacer pagos (línea 163). Si preferís que el spec lo diga también para el ahorro, pasa a (b) con una línea en 6e5.
- **Prueba:** Agregué 2400000 (gana fund1–fund3) → Deshacer → `assert` que `S.earned` vuelve a lo de antes, también al recargar. `achtest.py` sigue pasando.

### a13 · Presupuesto: nada de ∞, emojis partidos ni control en el CSV (g7-A1, g7-A5, g7-A6, g7-A7)
- **`presupuesto.html:144 numD`:** si `!isFinite(x)`, devolver `null`. En el handler de change (305/310), con `null` se conserva el valor anterior y se vuelve a pintar el campo.
- **Día (311):** solo `^\s*(\d{1,2})\s*$` entre 1 y 31. Si no, se repinta el valor anterior.
- **Nombre (309):** `Array.from(v.trim()).slice(0,40).join('')` más `cleanName`.
- **`csv()` c() (279):** revisar el primer carácter después de limpiar.
- **Prueba:** extender `presupuestotest.py` con 400 nueves → el campo no muestra «∞» y el CSV no trae Infinity ni NaN. «\u0000=1+1» → el CSV lleva el apóstrofo. «a» y 40 «💸» → sin «\ud83d» suelto. `presupuestocheck.py` sigue pasando.

### a14 · Día de pago con decimales (R8-05, parte de g4-A7)
- **`settings-save`:** `Math.round` antes del `min/max`. Rechazar valores raros es visible y va en b1-3.
- **Prueba:** «15,5» → `S.payday===16` y el mismo día en `paydays()` y en el .ics.

**Después de a1–a14:** subir el caché (`homecoming-v7.50`, regla 3). Correr **todas** las pruebas de CLAUDE.md más `campostest.py`, leer cada JSON y revisar que no haya errores de consola.

---

## 4. Lista (b): necesitan spec y tu aprobación

### b1 · Rechazos que usan textos que ya existen (aprobación rápida)

**b1-1 · `numOk()`: un monto que no se entiende no se guarda (C1+C2; resuelve g2-A1, g4-A1, A2, A5, A6, g6-A2, g8-A1, A2, A4, R8-01/02/06/10)**

Esta es la pieza central.
- **Función nueva junto a `num`:** `amt(id)` devuelve `{ok,v}`.
  1. Quita espacios, `₡ ¢ $ € £` y el espacio duro.
  2. Si queda algo que no sea un dígito, un punto o una coma → `ok:false`. Así caen letras, «-», «+», «e», «'», «=» y los dígitos raros.
  3. Si se entiende, aplica las mismas reglas de miles y decimales que `num`.
  4. Si pasa de **₡999.999.999.999**, también es `ok:false`. El número lo decidís vos.
- **Cuándo es error:**
  - En **pagos, deudas, bienvenida y Armá tu plan**, vacío también es error.
  - En **lo básico, el pago al mes, el ahorro al mes y el aguinaldo**, vacío sigue siendo 0, como dice el spec.
- **Dónde se usa:** `settings-save` (sSal, sHrs, sEss, sFund), `ess-save`, `budget-save`, `yearly-save` (yAmt, también al editar), listener `agui`, `debtSave`, `wizRead` (wBal, wMin, wApr, wIns), `wizNext` (wBudget, wFund), `payConfirm`, `extraConfirm`, `fund-save` y `onbNext`.
- **Texto:** cuando ya hay uno (`wz_err_bal`, `wz_err_min`, `wz_err_rate`, `ob_err`), se usa ese. Donde no hay, va el texto nuevo b2-1.
- **Tasa (g2-A1):** si no trae dígitos → `wz_err_rate`. Póliza sin dígitos → error.
- **Por qué es (b):** hoy estas entradas se aceptan calladas. Con el arreglo se rechazan.
- **Prueba en `campostest.py`:** tabla completa de entradas por campo: «abc», «diecinueve», «650 mil», «12abc», «-5000», «−5000», «1e9», «0x1F», «$20», «<b>1</b>», «325000+325000», «１２３», «½», «²», 308 nueves, «=1+1», «1'000.000», vacío. `assert` que S no cambia (salvo vacío=0 donde aplica), que aparece `[role=alert]` con texto y que `S.earned` no cambia. Control: «650.000», «₡650.000», «¢650.000», «36,48» y «60.000,50» se guardan bien. A 390 y 320 px, con los tres modos de escribir.

**b1-2 · Menos de ₡1 no cuenta como pago ni como deuda (g1-A1, g3-A2)**
- `onbNext`: `Math.round(v)>=1`, si no `ob_err`.
- `payConfirm`: si lo que baja la deuda redondea a menos de ₡1, `ob_err`.
- `extraConfirm`: lo mismo.
- **Prueba:** bienvenida «0,01» → error. Ya pagué «0,01» → Hoy sigue diciendo «vence el …». Cinco extras de ₡0,01 → no se gana ningún sticker.

**b1-3 · Día de pago raro en Ajustes (g4-A7)**
- Si no es un entero del 1 al 31, mostrar `wz_err_due` («El día de pago va del 1 al 31.» / «The due day goes from 1 to 31.») y no guardar.
- **Prueba:** «a», «0», «32», «15 y 30» y «1e400» → `S.payday` sigue igual y aparece el error.

**b1-4 · Presupuesto: montos raros se ignoran (g7-A3, g7-A4)**
- `numD` usa las reglas de `amt`, con el mismo tope. Si no se entiende, se conserva el valor anterior.
- El borrador no tiene textos de error. Si querés un aviso, es b2-1.
- **Prueba:** agregar a `presupuestotest.py` «abc», «¢150.000», «1e9» y «-5000» en el salario de Luis → sigue 620000. Con 13 nueves a 320 px → `scrollWidth<=320`.

### b2 · Textos nuevos (van al spec antes, ES y EN en I18N con paridad)

| id | Dónde | Español | English |
|---|---|---|---|
| **b2-1** `num_bad` | Todo campo de monto sin texto propio (Ajustes, lo básico, pago al mes, aguinaldo, gasto del año, ahorro) | «No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.» | «I couldn't read that amount. Use numbers only, for example 150,000.» |
| **b2-2** `num_big` | Monto por encima del tope | «Ese monto es demasiado grande. Revisalo.» | «That amount is too large. Please check it.» |
| **b2-3** `sal_range` | Salario fuera de ₡10.000–₡100.000.000 (g8-A1; el rango lo decidís vos) | «Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.» | «Check your salary: it should be what you get each month, for example 450,000.» |
| **b2-4** `hrs_range` | Horas fuera de 1–744 (g4-A1, g8-A5) | «Las horas al mes van de 1 a 744.» | «Hours per month go from 1 to 744.» |
| **b2-5** `ins_bad` | Póliza ≥ cuota en Armá tu plan (g2-A5), en lugar de recortarla callada | «La póliza tiene que ser menos que la cuota.» | «Insurance must be less than the payment.» |
| **b2-6** `rate_big` | Tasa > 100 % (R8-10, g2-A4) | «Revisá la tasa: ¿es {rate} % al año?» | «Check the rate: is it {rate}% a year?» |
| **b2-7** `wz_budget_all` | Paso 2 de Armá tu plan cuando lo de más paga todo de una vez (g2-A3). No bloquea: el spec dice que el aviso no bloquea | «Con ese monto pagás todas tus deudas de una vez.» | «With that amount you pay off all your debts at once.» |
| **b2-8** `wi_amt_hint` | ¿Y si…? con monto vacío o que no se entiende (g6-A3) | «Escribí un monto, solo números.» | «Enter an amount, numbers only.» |
| **b2-9** `wi_raise_hint` | ¿Y si…? «Me sube el salario» fuera de 1–100 % (g6-A5); además el % se muestra con 1 decimal | «Escribí un porcentaje entre 1 y 100.» | «Enter a percentage from 1 to 100.» |
| **b2-10** `wi_surprise_never` | ¿Y si…? gasto sorpresa cuando es el escenario el que no termina, no el plan de hoy (g6-A4) | «Con un gasto así, el plan no termina con tu pago de ahora.» | «With an expense like that, the plan won't finish at your current payment.» |

**Otros cambios visibles sin texto nuevo, que necesitan tu sí:**
- **b2-11 · Largo de nombres (g4-A9, g8-A6):** `maxlength="40"` en dName, yName y wName, y `.slice(0,40)` al guardar, con `Array.from` para no partir emojis. Hoy no tienen límite.
- **b2-12 · Stickers por error de dedo con números buenos (g4-X1, g8-A1, contagio):** choca con el spec línea 161, así que lo decidís vos.
  - (a) Los stickers que se ganan en el mismo guardado de Ajustes o de lo básico se anotan como «dados por ese guardado» y se quitan si ese dato se corrige.
  - (b) Pedir confirmación si el salario o lo básico cambia más de 10 veces. Texto: «¿Seguro? Antes era {antes} y ahora {ahora}.» / «Are you sure? It was {antes} and now it's {ahora}.»
  - Recomiendo (a): no agrega pantallas.
- **b2-13 · Mínimo que cuadra (g1-X1):** la fila de Deudas muestra `min(d.min, dueMin(d))` y Hoy redondea igual. Cambia un número visible cuando el mínimo es mayor que el saldo.
- **b2-14 · El pago del mes que sube con un mínimo mal escrito y no baja (g3-A3):** esto es a propósito hoy. La opción mínima es que lo de más se mantenga (`budget=mins()+extra`).
- **b2-15 · Fechas viejas en Ya pagué y Me cayó plata extra (g3-A4):** `min` en pDate y xDate, y `okDate` cambia a hoy lo anterior a `S.start` (o a hace un año). En la rueda del iPhone es solo plausible.
- **b2-16 · Porcentaje del presupuesto (g7-A2):** parser propio con la coma como decimal. Si no calza o pasa de 100, vuelve al valor anterior. «33,333» pasa a ser 33,3 % en vez de 100 %.
- **b2-17 · Teclado:** no propongo cambiar `inputmode`. Hoy el teclado numérico ya limita al iPhone, y casi todo lo roto entra pegando.

**Pruebas de (b):** los mismos casos de `campostest.py` pasan de «documentar el defecto» a `assert` del mensaje. `invariantes.py` revisa la paridad ES/EN de las claves nuevas. `botonestest.py` y `margenestest.py` revisan que el `[role=alert]` no saque nada de pantalla a 320 px.

---

## 5. Reglas que el trabajo tiene que cumplir
- Spec antes que código para todo (b). (a) se anota en el spec como «arreglos sin cambio visible», igual que v7.42.
- Sin `(?<` en ninguna regex nueva. Las de arriba no lo usan. Revisar con `grep -n '(?<' app/*.html` antes de cada commit.
- `esc()` en todo nombre que va a HTML, incluido lo que devuelve `cleanName`: limpiar no reemplaza escapar.
- Cada texto nuevo va en I18N ES y EN (paridad). Nada de frases armadas por pedazos: `rate_big` usa `{rate}` y no concatena.
- Ediciones exactas en `index.html`: el texto a reemplazar aparece una sola vez.
- Subir el caché en `app/sw.js` en cada versión: v7.50 para (a) y v7.51+ para (b).
- No se tocó el repo en esta síntesis.

---

## Cómo llegué aquí
- **Qué supuse:** que los 49 confirmados son ciertos como los reportaron los verificadores. No los reproduje otra vez. Solo leí `num`, `money`, `dueMin` y `t` en v7.49, los textos I18N que reuso (`pay_bad`, `ob_err`, `wz_err_*`, `sav_goal_nomo`, `restore_bad`, `sy_err_*`), las líneas 158-165 del spec y R8.md. Los números de línea vienen de los informes y pueden correrse 1 o 2 líneas (vi `num` en la 1530, no en la 1529).
- **Qué pesé más:** pérdida de datos y matemática (regla 10), después el contagio. Por eso a1–a3 van primero aunque algunos solo se alcanzan pegando cosas absurdas.
- **Dónde tengo dudas:**
  - **La frontera entre (a) y (b).** Puse en (a) a4 («¢» se lee bien) y a12 (Deshacer del ahorro quita stickers) porque no traen texto nuevo. Pero cambian lo que alguien ve si escribía «¢» o si deshace. Si preferís aprobarlos, pasan a (b) sin problema.
  - **El tope.** ₡999.999.999.999 y el rango de salario los inventé para tener un número. Decidís vos.
  - **`normKey` con O→0 e I/L→1.** Supone el alfabeto Crockford. Hay que confirmarlo en el código antes.
  - **g7-A7 y g8-A8 (Excel y el Calendario del iPhone).** Siguen PLAUSIBLES: nadie probó la app real. El arreglo (a7) es barato igual.
- **Sesgos:** leí más de cerca a los grupos que dieron más detalle (g3, g4, g5). Eso puede hacer que sus hallazgos parezcan más graves que los de g1 o g7. Y tiendo a preferir validar al guardar sobre cambiar el teclado; no medí qué hacen las personas reales en el iPhone.
