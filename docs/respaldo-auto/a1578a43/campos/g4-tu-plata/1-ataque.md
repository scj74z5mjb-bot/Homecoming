# g4-tu-plata · Ataque a los campos de Tu plata (v7.49)

Probé sobre `app/` en el estado actual, sin tocar el repo. Usé Chromium 1194 con Playwright, un servidor http local con el service worker bloqueado, el reloj fijo en 2026-09-28 y los datos de ejemplo `base`.
Las líneas son de `app/index.html` **sin contar la línea WEBP**, y en el texto van como `index.html:N`.
Scripts en esta carpeta: `ataque.py` (barrido), `escenas.py` y `escenas2.py` (casos puntuales), `anal.py`. Resultados crudos en `res_*_390.json`, `escenas_{390,320}.json`, `escenas2_{390,320}.json` y `tabla.tsv`. Capturas en `*.png`.

## Campos del grupo

Ningún campo del grupo es `type=number`, y ninguno tiene `pattern`. Casi todos salen de `field()` (index.html:1532): `<input inputmode="decimal">` sin maxlength.

| Campo (pantalla) | id | type / inputmode / pattern / maxlength | Lo lee |
|---|---|---|---|
| Salario neto al mes (Ajustes; quincena = «sumá las dos») | `sSal` | text / decimal / — / — | `settings-save` 2039: `num('sSal')`, solo si > 0 |
| Horas que trabajás al mes (Ajustes) | `sHrs` | text / decimal / — / — | 2039: `num('sHrs')\|\|173` |
| Gastos básicos al mes (Ajustes) | `sEss` | text / decimal / — / — | 2039: `num('sEss')`, sin control |
| Día en que te pagan (Ajustes) | `sPay` | text / decimal / — / — | 2039: `min(31,max(1,num\|\|1))` |
| Ahorro al mes (Ajustes) | `sFund` | text / decimal / — / — | 2039: `num('sFund')`, sin control |
| Lo básico, hoja corta (Tu plata › «Lo básico») | `eEss` | text / decimal / — / — | `ess-save` 1995: `max(0,num('eEss'))`, **sin `edited` ni control**; Enter guarda (1984) |
| Ahorro de emergencia «Agregué» / «Usé» | `fAmt` | text / decimal / — / — | `fund-save` 2072: `num('fAmt')`; `v<=0` → no hace nada |
| Gasto del año: nombre | `yName` | text / — / — / **sin maxlength** | `yearly-save` 2077: `.trim()\|\|'Gasto anual'` |
| Gasto del año: monto | `yAmt` | text / decimal / — / — | 2077: `num('yAmt')`, sin control |
| Gasto del año: mes | `yMon` | `<select>` 1–12 | 2077: `+value` (no acepta texto) |
| Gasto del año: «Cada año / Una sola vez» | `yRep` | botones `.seg` | 2077 |
| «Cambiar mi pago» (lo de más) | `bAmt` | text / decimal / — / — | `budget-save` 2067: `mins()+max(0,num('bAmt'))`; vista previa en vivo 1810 |
| Tu aguinaldo (Tu plata) | `agui` | text / **numeric** / — / — | evento `change` 2080: `num('agui')` |

La meta del ahorro no se escribe: sale de lo básico (`goal=e*3`, 1398). No hay campos de fecha en el grupo: el gasto del año usa un selector de mes, así que las cargas de fecha no aplican.

## Hallazgos

### g4-tu-plata-A1 · alta · CONFIRMADO: un salario o unas horas mal escritos regalan para siempre los 5 stickers de horas
- **Dónde:** `settings-save` (index.html:2039) acepta cualquier `num('sSal')>0` y cualquier `num('sHrs')`. Las horas de vuelta se calculan con el salario **actual** (`hourly` 1164, `hoursHome` 1173). `checkAchievements` (1776) guarda lo ganado en `S.earned`, y lo ganado no se pierde (§6h).
- **Pasos:** datos de ejemplo (salario ₡1,450,000, 58 h de vuelta) → Ajustes → Salario `650 mil` → Guardar.
- **Se ve:** salario ₡650. Hoy dice «4,317,015 h» y «a ₡4 la hora», «Ya de vuelta en casa 130,947 h». `S.earned` suma `h173, h346, h519, h1038, h2076`. Después se corrige el salario a 1450000 y se recarga: las horas vuelven a 58, **pero los 5 stickers quedan** (`escenas_390.json` E1, `escenas2_*.json` B_sal_650 mil; igual a 320 px).
- **Otras cargas que lo hacen:** `325 mil`, `abc1`, `0x1F` (→1), `1e9` (→19), `12abc`, `$20`, `20 dólares`, `🔥100`, `<b>1</b>`, `-5000`, `15.5`, `¢150.000` y `CRC 150.000` (→150, la causa es R8-01). En Horas: `1.000.000`, `1 000 000`, `1,000,000`, 30 nueves, `-5000`, `150<TAB>000`. Hay 57 combinaciones campo×carga con stickers regalados en `tabla.tsv`.
- **Por qué importa:** es lo mismo que R8-02 (saldo), pero desde Ajustes. «650 mil» es una forma normal de escribir un salario. El álbum queda con premios que la persona no ganó, y no hay forma de quitarlos. `earned` está en `SH_KEYS` (1885), así que con el respaldo encendido viaja al otro teléfono (ver A10).
- **Arreglo mínimo:** una `numOk(id)` (la misma que propone R8-02) que rechace texto con letras o signos que no sean de monto. En `settings-save`, si `sSal` o `sHrs` no se entienden, mostrar un error en la hoja y no guardar. Opcional, y lo decide Wilmer: al bajar el salario desde Ajustes, no dar logros de horas en ese mismo `render`.

### g4-tu-plata-A2 · alta · CONFIRMADO: lo básico mal escrito regala «Tres meses» del ahorro para siempre
- **Dónde:** `ess-save` (1995) y `settings-save` (2039, `sEss`). `fundMonths` (1738) = ahorro ÷ lo básico.
- **Pasos:** datos de ejemplo (ahorro ₡1,800,000, lo básico ₡800,000, 2,2 meses) → Tu plata › «Lo básico» → `800 mil` → Guardar.
- **Se ve:** `S.essentials = 800`. La tarjeta dice «2250 meses de gastos básicos», «Tres meses: listo ₡2,400», «Ya tenés 3 meses cubiertos. La siguiente meta son 6.» `S.earned` suma `fund3`. Después se corrige a 800000 y se recarga: la tarjeta vuelve a 2,2 meses, **pero `fund3` queda** (E3; confirmado a 390 y 320).
- **Otras cargas:** `¢800.000`, `abc5`, `12abc`, `1e9`, `0x1F`, `$20`, `-5000`, `15.5`, `32`, `<b>1</b>`, `CRC 150.000`, `150.000 colones`… en `eEss` y en `sEss` (27 cargas cada uno).
- **Arreglo mínimo:** el de A1 en `ess-save` y en `sEss`: si no se entiende, error y no guardar.

### g4-tu-plata-A3 · media · CONFIRMADO: «Agregué» con un monto enorme regala los 4 stickers del ahorro, y «Deshacer el último» no los quita
- **Dónde:** `fund-save` (2072) no tiene tope. `fund-undo` (2071) baja el saldo, pero `S.earned` se queda igual.
- **Pasos:** ahorro en 0, sin stickers de ahorro → «Agregué» → 30 nueves → Guardar → «Entradas y salidas» → «Deshacer el último» → «Deshacer».
- **Se ve:** antes de deshacer, «₡1,000,000,000,000,000,000,000,000,000,000» (el `.big` se sale hasta 662 px a 390 y a 320), «1.25e+24 meses de gastos básicos», y el toast «Ahorro actualizado: ₡1,000,…». Después de deshacer: ahorro ₡0 y `earned` con `fund0, fund1, fund2, fund3`, también al recargar (E5, `I_*`).
- **Nota:** con `1.000.000` de más (un cero de más en un monto real) también se gana `fund3`.
- **Arreglo mínimo:** al deshacer, quitar de `earned` lo que ese movimiento dio (como `p.gave` en los pagos, 1546). Además, un tope razonable al monto, que decide Wilmer (lo mismo pide R8-10).

### g4-tu-plata-A4 · media · CONFIRMADO: «llegás en undefined NaN» en el ahorro, y sigue después de recargar
- **Dónde:** `vSavings` (1401): `n=Math.ceil(miss/S.fund.monthly)`, y después `d.setMonth(d.getMonth()+n)`. Con `n` de más de ~3,3 millones de meses la fecha queda inválida: `monthName(NaN)` da `undefined` y `getFullYear()` da `NaN`.
- **Pasos:** Ajustes › Ahorro al mes `0,01` (o `0,1`) → Guardar → Tu plata. También pasa con Gastos básicos = 30 nueves, en `sEss` o en `eEss`.
- **Se ve:** «Te faltan ₡600,000 para el siguiente paso. Guardando ₡0 al mes, llegás en undefined NaN.» (captura `A_sFund_390.png`, y `H_ess30_320.png` para lo básico). Al recargar, igual.
- **Parecido y no roto:** con `abc1` o `0.001` (que `num` lee como 1: `0.001` pasa por miles) sale «Guardando ₡1 al mes, llegás en septiembre 52026».
- **Arreglo mínimo:** si `n>1200` (100 años) o la fecha es inválida, usar `sav_goal_nomo` («Te faltan…» sin fecha), que ya existe. No hace falta texto nuevo.

### g4-tu-plata-A5 · media · CONFIRMADO: la quincena escrita como «325000+325000» junta los dígitos y da un salario de ₡325 mil millones
- **Dónde:** `num` (1529): el último `replace(/[^\d.]/g,'')` pega los dígitos de dos números distintos. Es un efecto distinto de R8-01: allá el monto se divide entre mil, acá se pegan dos números.
- **Pasos:** Ajustes. La ayuda del salario dice «Si te pagan por quincena, sumá las dos.» Escribir `325000+325000` (o `325000 y 325000`) → Guardar.
- **Se ve:** `S.salary = 325000325000`. Hoy dice «0 h» y «a ₡1,878,614,595 la hora». Tu plata dice «Lo que te queda ₡324,998,916,292» y «Por semana: unos ₡75,833,080,000». No sale ningún aviso.
- **Lo mismo en lo básico:** `200000+150000` o `casa 200000, comida 150000` dan `S.essentials = 200000150000`, y Tu plata dice «No alcanza por ₡199,999,308,708» (`B_ess_suma_*.png`).
- **Con puntos de miles** (`325.000 + 325.000`) el salario se ignora sin decir nada, y en lo básico queda en 0 (ver A6).
- **Arreglo mínimo:** con `numOk`, rechazar si después de quitar ₡, espacios, puntos y comas queda algo que no es dígito. Otra opción es sumar si hay «+», pero eso es un cambio de comportamiento y lo decide Wilmer.

### g4-tu-plata-A6 · media · CONFIRMADO: un texto que no se entiende borra el dato que ya estaba (queda en 0) sin avisar
Son tres lugares que R8-02 no nombra (R8-02 solo cubre `sEss` y `sFund` en Ajustes):
- **Hoja corta «Lo básico»** (`ess-save` 1995, sin `edited` ni control). Con `ochocientos mil`, `½`, `１２３`, `١٢٣`, `💸`, `'`, vacío o `200.000 + 150.000` queda `S.essentials = 0`. Tu plata vuelve a «Agregá tus gastos básicos para ver cuánto te queda.» y el ahorro a «Agregá tus gastos básicos para saber cuántos meses te cubre tu ahorro.» (`E4_tuplata_390.png`).
- **Gasto del año que ya existe** (`yearly-save` 2077, `if(edited('yAmt'))o.amount=amount`). Marchamo → Cambiar → `doscientos mil` → Guardar: Marchamo queda en «₡0 · ₡0 al mes» y «Apartá» baja de ₡37,041 a ₡11,208 (`E_yearly_cero_*.png`). R8-08 solo cubre el gasto nuevo.
- **«Cambiar mi pago»** (`budget-save` 2067). Con `ochenta mil`, la vista previa dice «En total: ₡435,500 al mes.», y al guardar lo de más se borra: el presupuesto pasa de ₡520,000 a ₡435,500.
- **Arreglo mínimo:** con `numOk`, si no se entiende, mostrar un error y no guardar. Hay que reusar un texto que ya exista (`ob_err`) o agregar uno nuevo, que va al spec y lo aprueba Wilmer.

### g4-tu-plata-A7 · baja · CONFIRMADO: el día de pago y las horas cambian solos con texto inválido
- **Dónde:** 2039.
- **Qué pasa:** con `a`, `0`, `-1`, `abc`, `uno mil` o `NaN`, el día de pago pasa de 24 a **1** y «Hasta que te paguen» dice «hasta el 1». `32`, `15 y 30` (que `num` lee como 1530) y `1e400` dan 31. `el 15` da 15, que está bien. Si las horas no se entienden, vuelven a 173 sin aviso. `15.5` en el día de pago ya es R8-05.
- **Arreglo:** si no se entiende o no es un entero entre 1 y 31, mostrar un error y no guardar (como `dDue` en Armá tu plan).

### g4-tu-plata-A8 · baja · CONFIRMADO: montos enormes se salen de la pantalla y dan «1.25e+24 meses» (amplía R8-10 a Tu plata)
- Con 30 nueves en salario, lo básico, ahorro al mes, «Agregué», monto del gasto del año o «Cambiar mi pago», el `.big` de Hoy y de Tu plata llega a 621–662 px, con el ancho de la pantalla en 390 y en 320. En el recibo «Hasta que te paguen», las filas llegan a 498–525 px. Con Horas = 30 nueves, «11,186,206,896,551,726,000,000,000,000,000 h» llega a 681 px.
- Con lo básico = 30 nueves y a 320 px, «Primer paso: una semana ₡230,769,…» se corta en el borde de la tarjeta (`H_ess30_320.png`).
- `monthsText` (1184) muestra «1.25e+24 meses» y «2250 meses» (sin separador de miles).
- **Arreglo:** el tope que ya pide R8-10. Wilmer decide el número.

### g4-tu-plata-A9 · baja · CONFIRMADO: el nombre del gasto del año no tiene límite y acepta el carácter que da vuelta el texto
- **Dónde:** `shYearly` (1851): `<input id="yName">` sin `maxlength`. `yearly-save` (2077) no limpia nada.
- **Se ve:**
  - Con 5000 letras, la tarjeta «Una vez al año» mide 5021 px de alto (7614 px a 320) y la hoja del gasto 5196 px. «Ya lo pagué» saca un toast de 5017 caracteres (`E7_largo_*.png`). Se guarda y se comparte (`okShared` = true).
  - Con `‮` delante, la fila dice «6202 omahcraM» (`E7_rtl_390.png`).
  - El HTML sí se escapa: `<img src=x onerror=alert(1)>` sale como texto y no corre nada (regla 6 cumplida).
- **Arreglo:** `maxlength="40"` como `sName`, y quitar los caracteres de control y de dirección (`[\u0000-\u001F‪-‮⁦-⁩]`) al guardar. No usar lookbehind (regla 5).

### g4-tu-plata-A10 · media · PLAUSIBLE: los stickers regalados y los números basura pasan al otro teléfono
- **Dónde:** `SH_KEYS` (1885) incluye `earned`, `salary`, `essentials`… `okShared` (1909) solo pide números finitos, y todos los valores de A1–A6 lo son: `okShared(shared())` dio true en los 2016 casos.
- **Qué pasaría:** con el respaldo encendido, el salario de ₡650 o lo básico de ₡800 llegan a la pareja, y los stickers regalados también, sin forma de quitarlos. No lo corrí con dos teléfonos ni con el servidor; lo deduzco del código.
- **Arreglo:** el mismo de A1–A6. Validar en la entrada evita que el problema salga del teléfono.

## Tabla campo × carga (método fill, 390 px)

Cada celda es el valor que quedó guardado. «+h…» = stickers de horas regalados. «+fund3» = sticker «Tres meses» regalado. «[hoja abierta]» = no guardó y no dijo nada (R8-07). «desborde» = se sale de la pantalla. Base: salario 1450000, horas 173, lo básico 800000, día 24, ahorro al mes 60000, ahorro 1800000, Riteve 14500, presupuesto 520000 (mínimos 435500).

| carga | sSal | sHrs | sEss | sPay | sFund | eEss | fAdd | fUse | yAmt nuevo | yAmt Riteve | bAmt→budget | agui |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abc | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 (R8-08) | **0** | **435500** | 0 |
| 12abc / abc12 | 12 +h | 12 | 12 +fund3 | 12 | 12 | 12 +fund3 | +12 | −12 | 12 | 12 | +12 | 12 |
| 1a2b3 | 123 +h | 123 | 123 +fund3 | 31 | 123 | 123 +fund3 | +123 | −123 | 123 | 123 | +123 | 123 |
| uno mil | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | **435500** | 0 |
| vacío / espacios / 0 | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | 435500 | 0 |
| -5000 / −5000 | 5000 +h | 5000 +h | 5000 +fund3 | 31 | 5000 | 5000 +fund3 | **+5000** (R8-06) | −5000 | 5000 | 5000 | +5000 | 5000 |
| 1e9 | 19 +h | 19 | 19 +fund3 | 19 | 19 | 19 +fund3 | +19 | −19 | 19 | 19 | +19 | 19 |
| 1e400 | 1400 +h | 1400 +h | 1400 +fund3 | 31 | 1400 | 1400 +fund3 | +1400 | −1400 | 1400 | 1400 | +1400 | 1400 |
| Infinity / NaN | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | 435500 | 0 |
| 0x1F | 1 +h | 1 | 1 +fund3 | 1 | 1 | 1 +fund3 | +1 | −1 | 1 | 1 | +1 | 1 |
| 30 nueves | 1e30 desborde | 1e30 +h desborde | 1e30 **undefined NaN** desborde | 31 | 1e30 desborde | 1e30 **undefined NaN** desborde | 1e30 +fund3 desborde | «No podés usar más…» | 1e30 desborde | 1e30 desborde | 1e30 desborde | 1e30 |
| 400 dígitos | igual | 173 | 0 | 1 | 0 | 0 | [hoja abierta] | [hoja abierta] | 0 | 0 | 435500 | 0 |
| 1.000.000 / 1,000,000 / 1 000 000 | 1000000 | 1000000 +h | 1000000 | 31 | 1000000 | 1000000 | 2800000 +fund3 | 800000 | 1000000 | 1000000 | +1000000 | 1000000 |
| 1.000,50 / 1,000.50 | 1000.5 +h | 1000.5 +h173 | 1000.5 +fund3 | 31 | 1000.5 | 1000.5 +fund3 | +1000.5 | −1000.5 | 1000.5 | 1000.5 | +1000.5 | 1000.5 |
| 1'000.000 | 1000 +h | 1000 +h173 | 1000 +fund3 | 31 | 1000 | 1000 +fund3 | +1000 | −1000 | 1000 | 1000 | +1000 | 1000 |
| ₡150.000 | 150000 +h | 150000 +h | 150000 +fund3 | 31 | 150000 | 150000 +fund3 | +150000 | −150000 | 150000 | 150000 | +150000 | 150000 |
| ¢150.000 / CRC 150.000 / 150.000 colones | 150 +h (R8-01) | 150 | 150 +fund3 | 31 | 150 | 150 +fund3 | +150 | −150 | 150 | 150 | +150 | 150 |
| $20 / 20 dólares | 20 +h | 20 | 20 +fund3 | 20 | 20 | 20 +fund3 | +20 | −20 | 20 | 20 | +20 | 20 |
| ١٢٣ / １２３ / ½ / ² / 💸 | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | 435500 | 0 |
| 🔥100 | 100 +h | 100 | 100 +fund3 | 31 | 100 | 100 +fund3 | +100 | −100 | 100 | 100 | +100 | 100 |
| &lt;b&gt;1&lt;/b&gt; / "&gt;&lt;img…&gt; | 1 +h | 1 | 1 +fund3 | 1 | 1 | 1 +fund3 | +1 | −1 | 1 | 1 | +1 | 1 |
| ' / " | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | 435500 | 0 |
| 150⏎000 (pegado) | 150000 +h | 150000 +h | 150000 +fund3 | 31 | 150000 | 150000 +fund3 | +150000 | −150000 | 150000 | 150000 | +150000 | 150000 |
| 150⇥000 | 150000 +h | 150000 +h | 150000 +fund3 | 31 | 150000 | 150000 +fund3 | +150000 | −150000 | 150000 | 150000 | +150000 | 150000 |
| 1\u00005 | 15 +h | 15 | 15 +fund3 | 15 | 15 | 15 +fund3 | +15 | −15 | 15 | 15 | +15 | 15 |
| ‮150000 | 150000 +h | 150000 +h | 150000 +fund3 | 31 | 150000 | 150000 +fund3 | +150000 | −150000 | 150000 | 150000 | +150000 | 150000 |
| 5000 letras | igual | 173 | 0 | 1 | 0 | 0 | [hoja abierta] | [hoja abierta] | 0 | 0 | 435500 | 0 |
| 15.5 | 15.5 +h | 15.5 | 15.5 +fund3 | 15.5 (R8-05) | 15.5 | 15.5 +fund3 | +15.5 | −15.5 | 15.5 | 15.5 | +15.5 | 15.5 |
| 32 | 32 +h | 32 | 32 +fund3 | 31 | 32 | 32 +fund3 | +32 | −32 | 32 | 32 | +32 | 32 |
| -1 | 1 +h | 1 | 1 +fund3 | 1 | 1 | 1 +fund3 | +1 | −1 | 1 | 1 | +1 | 1 |
| a | igual | 173 | **0** | **1** | **0** | **0** | [hoja abierta] | [hoja abierta] | 0 | **0** | 435500 | 0 |

**Nombre del gasto del año (`yName`):** todas las cargas se guardan tal cual, escapadas. Vacío o espacios quedan como «Gasto anual». Ninguna ejecuta HTML. «NaN» e «Infinity» salen en pantalla porque son el nombre que escribí; no es un error. Para 5000 letras y ‮, ver A9.

**fill, type y paste:** 2016 casos (14 campos × 48 cargas × 3 métodos). Los tres métodos dan lo mismo, porque son `inputmode` en campos de texto: no hay `type=number` ni manejador de `paste`. Hay dos diferencias, y las dos son esperadas:
- con `keyboard.type`, el «\n» es la tecla Enter. En `eEss`, Enter guarda (1984) y cierra la hoja. En `agui`, Enter dispara `change` y guarda «150»;
- «\t» mueve el foco.

## Lo que probé y no rompió
- **Errores de consola y pageerror:** 0 en los 2016 casos y en todas las escenas, a 390 y a 320 px.
- **Pantalla en blanco, bienvenida después de recargar, JSON guardado roto:** no pasó en ningún caso. Recargar siempre muestra lo mismo que antes de recargar.
- **Inyección de HTML:** ninguna, en ninguno de los campos del grupo. Nombres y toasts pasan por `esc()` o `textContent`.
- **`okShared(shared())`:** siempre true, porque `num` nunca da NaN ni Infinity. Por eso la basura sí se comparte (A10).
- **«Usé» más de lo ahorrado:** bloqueado con «No podés usar más de lo que tenés ahorrado (₡…)».
- **Datos de ejemplo después de meter basura:** pregunta antes de cargar (`demoSig` distinto). El ejemplo reemplaza `earned`, así que también borra los stickers regalados, pero con ellos se va todo lo tuyo.
- **Aguinaldo:** acepta la misma basura (misma tabla), pero no rompe nada visible fuera del desborde con 30 nueves.

## Ya conocidos que vi otra vez
- R8-01 (¢ y «colones» dividen entre mil)
- R8-02 (sEss y sFund en 0)
- R8-05 (15.5)
- R8-06 (el menos no cuenta; también en «Usé»: −5000 resta 5000)
- R8-07 (Guardar no hace nada con 0 o texto inválido en Agregué/Usé)
- R8-08 (gasto nuevo en ₡0)
- R8-10 (tope)

## Cómo llegué aquí
- **Qué leí:** primero R8 y R3. Después el código de `num`, `settings-save`, `ess-save`, `fund-save`, `fund-undo`, `yearly-save`, `budget-save`, `vSavings`, `moneyTop` y `ACH`. Vi que Tu plata tiene además el campo de aguinaldo, y lo agregué al grupo.
- **Qué supuse:** que las personas escriben «650 mil» o «325000+325000» siguiendo la ayuda. Es una suposición mía y no la medí; A1 y A5 dependen de eso. Con `¢`, que es más común, pasa lo mismo, pero la causa ya está en R8-01.
- **Qué pesé más:** lo que no se puede deshacer, es decir, los stickers ganados para siempre (A1, A2, A3), por encima de lo que se ve feo (A8, A9). Por eso A1 y A2 van altas aunque la matemática vuelve a cuadrar apenas se corrige el número.
- **Dudas:**
  - A10 no lo probé con el servidor ni con dos teléfonos.
  - Tampoco probé un iPhone real: el teclado `inputmode=decimal` de iOS no deja escribir letras, pero pegar sí. Por eso las cargas pegadas son el camino realista en el teléfono, y `escenas*` usa `fill`, que equivale a pegar.
  - En A4, `0,01` al mes no es un monto real. El caso realista es lo básico enorme, que viene de A5.
- **Sesgos posibles:** busqué sobre todo stickers y datos que cambian solos, y medí desbordes solo por la posición de las cajas, no mirando todas las capturas.
- **Reglas:** no abrí ningún .xlsx ni imprimí la línea WEBP (trabajé sobre una copia sin esa línea, `idx.html`). No toqué el repo. Apagué el servidor al terminar.
