# g2-arma-plan · Ataque a los campos de «Armá tu plan»

v7.49 (sin tocar el repo). Chromium 1194, Playwright, http local con el service worker bloqueado, 390 px y 320 px.
Líneas = `app/index.html` **sin contar la línea WEBP** (archivo `idx.txt` de esta carpeta).
Scripts: `t1_matriz.py` (paso 1: 6 campos × 54 cargas × fill/type/pegar = 972 casos), `t2_pasos23.py` (pasos 2 y 3: 324 casos), `t3_e2e.py` (20 escenarios de punta a punta, 4 pestañas, recarga, a 390 y 320), `t4_casos.py` (nombre reservado, editar, recargar, Enter, deuda pagada), `t5_mas_que_deuda.py`. Resultados: `t1_matriz.json`, `t1_tabla.txt`, `t2_pasos23.json`, `t3_e2e.json`, `t4_casos.json`; capturas `*.png`.

## Campos del grupo

| Campo | id | type | inputmode | pattern | maxlength | Lo lee |
|---|---|---|---|---|---|---|
| Tipo | `#wType` (botones .seg) | — | — | — | — | `wizRead` 1596 |
| Nombre | `wName` | text (sin type) | — | no | **no** | `wizRead` 1597 (`.trim()`) |
| ¿Cuánto debés hoy? | `wBal` | text | decimal | no | no | `num('wBal')` 1597 |
| Tasa de interés al año | `wApr` | text | decimal | no | no | `num('wApr')` 1597; solo se valida que no esté vacío (1599) |
| No la sé | `wUnk` | checkbox | — | — | — | 1596; `capRate()` |
| Pago mínimo / cuota | `wMin` | text | decimal | no | no | `num('wMin')` 1597 |
| Día de pago (1–31) | `wDue` | text | numeric | no | no | `Math.round(num('wDue'))` 1597 |
| Póliza (préstamo) | `wIns` | text | decimal | no | no | `num('wIns')`, luego `Math.min(ins,min)` 1600 |
| ¿Cuánto más podés pagar? | `wBudget` | text | numeric | no | no | `num('wBudget')` en `wizNext` 1607, `wizBack` 1609, vista previa `wizBudgetPreview` |
| Ahorro de emergencia | `wFund` | text | numeric | no | no | `num('wFund')` 1608, `wizFundPreview` |
| Editar deuda anotada | los mismos + `wizFill` 1602 | | | | | `wiz-add` 2008 |

Ningún campo es `type=number`, así que `fill`, `keyboard.type` y pegar (evento `paste` con `clipboardData` + `insertText`) dieron **lo mismo** en los 1.296 casos, salvo dos esperables: en `wBudget`/`wFund` un salto de línea escrito con teclado es un Enter y avanza de paso (lo que queda después se pierde), y el tabulador con teclado pasa al campo siguiente.

**Sin errores de consola ni `pageerror` en ninguno de los 1.296 + 40 + 11 casos.** Ningún HTML se ejecutó (`<img src=x onerror>` y `<b>` salen como texto en el paso 1, paso 5, Deudas, Hoy y tras recargar). No hubo NaN, Infinity ni undefined en pantalla. Recargar nunca dejó la pantalla en blanco.

## Hallazgos

### g2-arma-plan-A1 · alta · CONFIRMADO — Tasa (y póliza) con letras se guarda como 0 % sin avisar; al editar borra la tasa real
- **Dónde:** `wizRead`, index.html:1596–1599. La tasa solo da error si el texto está vacío (`!unk&&!aprTxt`); después `num('wApr')` devuelve 0 para lo que no entiende. La póliza no se valida nada.
- **Cargas que la dejan en 0 %:** «abc», «uno mil», «Infinity», «NaN», «١٢٣», «１２３», «½», «²», «💸», «'», «"», 5000 letras, 400 dígitos (t1_tabla.txt). Con fill, teclado y pegado.
- **Punta a punta (t3 `tasa_abc`, 390 y 320):** tarjeta ₡620,000 con tasa «abc» → se guarda `apr:0`; paso 5: «Tarjeta cara queda en cero en 13 meses (septiembre de 2027).», sin un colón de intereses.
- **Editar una deuda ya anotada (t4 `editar_basura`, 390 y 320):** Préstamo Popular ₡2,400,000 al 19 % con póliza ₡6,000. «Revisar mi plan paso a paso» → tocar la deuda → tasa «diecinueve», póliza «seis mil» → «Guardar cambios» → terminar. Queda `apr:0, ins:0`. En Deudas: «mín. ₡85,000 · 0% · día 15» y «Préstamo Popular queda en cero en unos 29 meses.». Antes eran 42 meses y ₡898,430 de intereses; después 29 meses y ₡0. Captura `c_editar_basura_390_deudas.png`.
- **Por qué importa:** regla 10. El plan promete terminar 13 meses antes de lo real. Es lo que pasa si alguien escribe la tasa en palabras o pega algo raro.
- **Arreglo mínimo:** en `wizRead`, si no está «No la sé» y `!/\d/.test(aprTxt)` → `err=t('wz_err_rate')`. Lo mismo para la póliza de un préstamo cuando el texto no está vacío (reusar un error ya existente). No hace falta texto nuevo.
- **Prueba:** tasa «abc» y «💸» → aparece «Falta la tasa…» y no se agrega la deuda; editar con tasa «diecinueve» no cambia `apr`.

### g2-arma-plan-A2 · alta · CONFIRMADO — Una deuda llamada «Todas mis deudas» (o «All my debts») se borra sola al revisar el plan
- **Dónde:** `isOnbDebt` 1574 decide por el **nombre** (`d.name===I18N.es.ob_debt_name`); `wizOpen` 1594 saca esas deudas de la lista; `wizFinish` 1611–1613 con `mergeList` 1920: estaba en la base y en `S`, falta en lo mío → «gana el borrado».
- **Pasos (t4, 390 y 320, y «All my debts» y «  Todas mis deudas  » con espacios):** paso 1, nombre «Todas mis deudas», ₡620,000, 30 %, ₡31,000, día 10; otra «Tarjeta BAC» ₡300,000 → Empezar mi plan. `S.debts` tiene las dos. Deudas → «Revisar mi plan paso a paso» → paso 1: «Ya anotaste: Tarjeta BAC · ₡300,000» (la otra no sale; captura `c_reservado_390_2_paso1.png`) → seguir y «Empezar mi plan».
- **Se ve:** `S.debts = [["Tarjeta BAC",300000]]`. Los ₡620,000 desaparecieron, también después de recargar. Sin aviso ni forma de deshacer. Con el respaldo encendido el borrado pasa al otro teléfono.
- **Por qué es creíble:** «Todas mis deudas» es un nombre que alguien puede poner a una deuda que agrupa varias, y la app misma lo sugiere en la bienvenida.
- **Arreglo mínimo:** que `isOnbDebt` use solo la marca `d.onb`, o que por nombre solo cuente cuando `d.onb` no viene (datos viejos) **y** la deuda no salió de Armá tu plan: `wizRead` pone `onb:false`, y `wizFinish` borra `x.onb` solo si es `true`. Sin texto nuevo.
- **Prueba:** el caso de t4 → después de revisar el plan siguen las dos deudas.

### g2-arma-plan-A3 · media · CONFIRMADO — «Lo de más» mayor que lo que se debe: el paso 5 inventa pagos anotados y Hoy y Deudas no cuadran
- **Dónde:** `wizNext` 1607 acepta cualquier `wBudget`; paso 5 1688 (`wz5_month_diff`); Deudas usa `S.budget`.
- **Pasos (t5, 390 y 320):** deudas A ₡620,000 y B ₡500,000 (mínimos ₡56,000). Paso 2: «5.000.000» (también «1.200.000»). La vista previa avisa «¿Escribiste el total? Aquí va solo lo que ponés además de ₡56,000.», pero «Siguiente» lo acepta igual.
- **Se ve:** paso 5: «Total al mes ₡5,056,000» y debajo «Este mes pagás ₡1,152,167, porque ya anotaste pagos distintos a tu plan:». No hay ningún pago anotado. Después, Deudas: «TU PLAN ₡5,056,000 al mes, a tus deudas… ₡5,000,000 más que los mínimos». Hoy: «Este mes ya pagaste ₡0 de ₡1,152,167.» Son dos números distintos para lo mismo (regla 10).
- **Arreglo:** que el paso 2 no deje avanzar con más de lo que falta para pagar todo, o que guarde como mucho ese monto. También cambiar el texto de `wz5_month_diff` cuando la causa es que sobra plata. Hace falta texto nuevo, así que decide Wilmer.

### g2-arma-plan-A4 · media · CONFIRMADO — Sin tope en saldo, tasa, mínimo, lo de más y ahorro: montos absurdos rompen el ancho y dan mensajes imposibles (amplía R8-10 y R8-06)
- **Dónde:** `num` 1529 (acepta hasta 308 dígitos) y `wizRead`/`wizNext` sin límite.
- **Se ve (t3):**
  - Lo de más = 30 nueves (1e30) o 308 nueves (1e308): el **paso 5 de Armá tu plan** mide 3071 px de ancho (captura `e2e_more_308n_paso5_390.png`): «Lo que pusiste además ₡100,000,000,000,…». Después, Deudas `DIV.big` hasta 6028 px y Tu plata `DIV.amt`, también tras recargar, a 390 y a 320.
  - Ahorro 1e30 / 1e308: Hoy y Tu plata desbordan (`DIV.big` 662 / 6028 px).
  - Tasa 1e30: «Ojo: con eso la deuda no termina de bajar. Escribí por lo menos ₡43,980,465,111,040,000 aquí.». La culpa cae en el pago y no en la tasa mal escrita. Tasa «-5000» → 5000 % (R8-06) → «Escribí por lo menos ₡2,553,000 aquí.».
  - Mínimo 1e308 en dos deudas: se acepta; el paso 5 dice «Terminás todo en 1 mes» y `S.debts[].min = 1e308` queda guardado.
  - Saldo 1e30: el plan no se puede terminar, con el mismo mensaje del pago.
  - Día de pago: «1e9» → 19, «0x1F» → 1, «$20» → 20, «<b>1</b>» → 1, «-1» → 1, «12abc» → 12. Se aceptan sin decir nada (efecto de `num`, R8-01).
- **Arreglo:** los topes que R8-10 deja a Wilmer (saldo < 10¹², tasa ≤ 51,51 % o 100 %) aplicados también a `wMin`, `wBudget` y `wFund`, y un aviso de tasa fuera de rango en lugar del de pago. Hace falta texto nuevo, así que decide Wilmer.

### g2-arma-plan-A5 · baja · CONFIRMADO — Póliza mayor que la cuota se recorta en silencio y el error culpa al pago
- **Dónde:** `wizRead` 1600: `d.ins=Math.min(d.ins,d.min)`.
- **Pasos (t3 `poliza_mayor`):** préstamo ₡2,400,000, 19 %, cuota ₡85,000, póliza «1.000.000». Se guarda `ins:85000`, así que toda la cuota se va en póliza. En el paso 2 sale «Escribí por lo menos ₡39,000 aquí.» y en el paso 5 «Con este pago la deuda no termina de bajar…». Nunca se dice que la póliza está mal. En «Nueva deuda» (Deudas), el mismo dato da «Los intereses y las pólizas no pueden ser más que el pago» (R8-01 lo cita). Hay dos reglas distintas para el mismo campo.
- **Arreglo:** en `wizRead`, si `ins>=min` → error (reusar el texto de Deudas).

### g2-arma-plan-A6 · baja · CONFIRMADO — Editar una deuda con un número de 22 cifras o más la corrompe sin tocarla
- **Dónde:** `wizFill` 1602 pone `d.balance` en el campo como texto. JavaScript lo escribe «1e+25», y `num` lo lee como 125.
- **Pasos (t4 `idavuelta`):** saldo de 25 nueves y mínimo de 22 nueves → tocar la deuda → cambiar solo el nombre → «Guardar cambios». Queda `balance:125, min:122`.
- **Arreglo:** con el tope de A4 desaparece. Si no, `wizFill` con `toLocaleString('en-US',{useGrouping:false,maximumFractionDigits:2})`.

### g2-arma-plan-A7 · baja · CONFIRMADO — Una deuda ya pagada no se puede editar en Armá tu plan
- **Dónde:** `wizFill` 1602 (`d.balance||''`) y `wizRead` 1599 (saldo > 0 obligatorio).
- **Pasos (t4 `pagada`):** deuda con saldo 0 → «Revisar mi plan paso a paso» → tocarla → el saldo sale vacío → cambiar solo el nombre → «Guardar cambios» → «Falta cuánto debés.». Solo queda «Cancelar».
- **Arreglo:** al editar, aceptar saldo 0 si ya era 0 (`wiz.edit!=null&&o.balance<=.005`).

### g2-arma-plan-A8 · baja · CONFIRMADO — El nombre acepta caracteres de control y de dirección: una deuda puede parecer un monto
- **Dónde:** `wizRead` 1597 (solo `.trim()`); `wName` sin `maxlength`.
- **Pasos (t3 `nombre_rlo`):** nombre `‮AMOC 000,01₡`. En el paso 5 la fila se ve como «₡10,000 COMA» (captura `e2e_nombre_rlo_paso5_390.png`). Con el plan en pareja, lo puede escribir la otra persona. `\u0000` y `\u0007` quedan guardados en `localStorage`. 5000 letras se guardan enteras (sin desborde: la fila corta bien a 320 px).
- **Arreglo:** `name.replace(/[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]/g,'')` en `wizRead` (sin lookbehind), y `maxlength` como el de tu nombre (30) u otro que decida Wilmer.

## Ya conocidos que se vieron aquí (no son nuevos)
- **R8-01:** «¢150.000», «CRC 150.000», «150.000 colones» → 150 en saldo, mínimo, póliza, lo de más y ahorro; «1'000.000» → 1000; «12abc» → 12; «1e9» → 19; «0x1F» → 1.
- **R8-06:** «-5000» y «−5000» (menos unicode) → 5000 en todos los campos.
- **R8-10:** montos y tasas sin tope; A4 lo extiende al paso 5, a lo de más y al ahorro.
- **R3-05:** recargar con una deuda en edición deja los campos vacíos.
- Recargar a mitad de un paso borra lo que estaba escrito y todavía no se guardó (el borrador se escribe solo en `render`). Las deudas ya agregadas, el paso y lo de más y el ahorro ya confirmados sí vuelven. Con basura en los campos no pasó nada más: sin errores y sin pantalla en blanco (t4 `recargas`).

## Tabla campo × carga (fill = teclado = pegado salvo donde se dice)

Leyenda: número = lo que quedó guardado; **E** = error y no guarda («Falta cuánto debés.» / «Falta la tasa…» / «Falta el pago del mes.» / «El día de pago va del 1 al 31.»). En `wBudget` y `wFund` no hay error nunca: lo que no se entiende queda en 0 y avanza.

| Carga | wBal | wApr | wMin | wDue | wIns (mín 25000) | wBudget | wFund |
|---|---|---|---|---|---|---|---|
| abc | E | **0** (A1) | E | E | 0 | 0 | 0 |
| 12abc / abc12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| 1a2b3 | 123 | 123 | 123 | E | 123 | 123 | 123 |
| uno mil | E | **0** | E | E | 0 | 0 | 0 |
| vacío / espacios | E | E | E | E | 0 | 0 (sin vista previa) | 0 |
| 0 | E | 0 | E | E | 0 | 0 | 0 |
| -5000 / −5000 | 5000 | 5000 | 5000 | E | 5000 | 5000 | 5000 |
| 1e9 | 19 | 19 | 19 | 19 | 19 | 19 | 19 |
| 1e400 | 1400 | 1400 | 1400 | E | 1400 | 1400 | 1400 |
| Infinity / NaN | E | **0** | E | E | 0 | 0 | 0 |
| 0x1F | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 30 nueves | 1e30 (plan no termina) | 1e30 | 1e30 | E | 25000 (recorta) | 1e30 (desborda, A4) | 1e30 (desborda) |
| 308 nueves | 1e308 | 1e308 | 1e308 | E | 25000 | 1e308 (3071 px) | 1e308 (6028 px) |
| 400 dígitos | E | **0** | E | E | 0 | 0 | 0 |
| 1.000.000 / 1,000,000 / 1 000 000 | 1000000 | 1000000 | 1000000 | E | 25000 | 1000000 | 1000000 |
| 1.000,50 / 1,000.50 | 1000.5 | 1000.5 | 1000.5 | E | 1000.5 | 1000.5 | 1000.5 |
| 1'000.000 | 1000 | 1000 | 1000 | E | 1000 | 1000 | 1000 |
| ₡150.000 | 150000 | 150000 | 150000 | E | 25000 | 150000 | 150000 |
| ¢150.000 / CRC 150.000 / 150.000 colones | 150 | 150 | 150 | E | 150 | 150 | 150 |
| $20 / 20 dólares | 20 | 20 | 20 | 20 | 20 | 20 | 20 |
| ١٢٣ / １２３ / ½ / ² | E | **0** | E | E | 0 | 0 | 0 |
| 💸 | E | **0** | E | E | 0 | 0 | 0 |
| 🔥100 | 100 | 100 | 100 | E | 100 | 100 | 100 |
| &lt;b&gt;1&lt;/b&gt; | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| "&gt;&lt;img src=x onerror=alert(1)&gt; | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ' / " | E | **0** | E | E | 0 | 0 | 0 |
| 12⏎34 | 1234 | 1234 | 1234 | E | 1234 | fill/pegar 1234; teclado: Enter avanza con 12 | ídem |
| 12⇥34 | 1234 | 1234 | 1234 | E | 1234 | 1234 | 1234 |
| 12\u000034 | 1234 | 1234 | 1234 | E | 1234 | 1234 | 1234 |
| ‮12345 | 12345 | 12345 | 12345 | E | 12345 | 12345 | 12345 |
| 5000 letras | E | **0** | E | E | 0 | 0 | 0 |
| día 0 / 32 | E / 32 | 0 / 32 | E / 32 | E / E | 0 / 32 | 0 / 32 | 0 / 32 |
| día 15.5 | 15.5 | 15.5 | 15.5 | **16** | 15.5 | 15.5 | 15.5 |
| día -1 | 1 | 1 | 1 | **1** | 1 | 1 | 1 |
| día «a» | E | 0 | E | E | 0 | 0 | 0 |
| 31/02/2026 | 31022026 | 31022026 | 31022026 | E | 25000 | 31022026 | 31022026 |
| 2026-13-45 | 20261345 | 20261345 | 20261345 | E | 25000 | 20261345 | 20261345 |
| 1900 / 3000 | 1900/3000 | 1900/3000 % | 1900/3000 | E | 1900/3000 | 1900/3000 | 1900/3000 |

**Nombre (`wName`):** acepta todo tal cual: letras, HTML, comillas, emoji, `\u0000`, `‮` y 5000 letras. Vacío → «Deuda N». Con fill, el salto y el tabulador se quitan; con teclado, el Enter no hace nada y el tabulador pasa al campo siguiente. Siempre sale escapado (sin `<img>` ni `<b>` en el DOM). Solo rompen algo «Todas mis deudas» / «All my debts» (A2) y `‮` (A8).

**No la sé:** con la casilla marcada, `wApr` se vacía y se desactiva. Da igual qué basura tuviera escrita: se guarda `apr=36.48` y `aprUnknown:true`. Sin problemas.

## Cómo llegué aquí
- Supuse que el camino real es un iPhone con teclado decimal. Aun así se puede pegar cualquier cosa, y el teclado decimal de iOS en español trae la coma, no letras. Por eso A1 pesa más por lo que se pega o se dicta que por lo que se escribe. Igual es fácil llegar con «Revisar mi plan» y una tasa escrita como «19 %» (esa sí da 19) o «diecinueve» (da 0).
- Pesé más lo que cambia la matemática o borra datos sin aviso (A1, A2, A3), por la regla 10 y la regla 2. Lo que solo pasa con números absurdos (A4, A6) lo dejé en media o baja.
- A2 lo encontré leyendo `isOnbDebt` y después lo reproduje. No revisé otros lugares donde el nombre reservado pueda confundir: la bienvenida o la fusión del respaldo con `needsPlan` sin `planDone`, que puede pasar en datos viejos o de otro teléfono. Queda como duda.
- Lo que pegué: un `ClipboardEvent('paste')` sintético con `DataTransfer` más `execCommand('insertText')`. El pegado de iOS de verdad puede meter espacios duros o formato. Como ningún campo escucha `paste`, creo que da lo mismo, pero no lo probé en iPhone.
- Todo en Chromium. Safari puede medir distinto el desborde de A4, aunque con 3000 px da igual.
- Repasé contra R8.md y R3.md para no repetir. R8 decía «Armá tu plan valida saldo, tasa, mínimo y día»; eso es cierto para el campo vacío, pero no para texto que no es número (A1). Puede haber un sesgo mío a favor de encontrar algo nuevo ahí; por eso lo reproduje a 390 y 320 y de punta a punta.
- No abrí ningún .xlsx, no imprimí la línea WEBP y no toqué el repo.
