# g6 · ¿Y si…?, Progreso y barrido de todos los campos — ataque

Sobre v7.49, sin tocar el repo. Chromium 1194, servidor `http.server` en puerto al azar (30000–39999, apagado al terminar), service worker bloqueado, reloj fijo 2026-09-28, datos de ejemplo `base`.
Scripts: `sweep.py`, `ataque.py` (fill / type / paste), `confirma.py`, `confirma2.py`, `umbral.py`, `shot.py`. Resultados crudos: `res_fill_390.json`, `res_type_390.json`, `res_paste_390.json`. Capturas: `A_*`, `B_goal_*`, `C_*`, `D_hoy_*`, `E_undefinedNaN_320.png`.
Líneas = `app/index.html` **sin** la línea WEBP (sumá 1 para el archivo real desde la 374).

## Barrido: todos los campos de la app
`input,textarea,[contenteditable]` abriendo las 4 pestañas y 25 hojas. **No hay ningún `textarea` ni `contenteditable`, ni ningún `type=number`.** Ninguno tiene `pattern`. `maxlength` solo en `sName`/`onbName` (30) y `syConf` (4).

| Campo | Dónde | type / inputmode | Lo lee |
|---|---|---|---|
| `wAmt` | ¿Y si…? (extra / salario % / gasto sorpresa) | text / decimal | `num('wAmt')` en `shWhatIf` (1817) |
| `agui` | Tu plata → «Monto del aguinaldo» | text / numeric | `change` → `S.aguinaldo=num('agui')` (2080) |
| `bAmt` | «Cambiar mi pago» | text / decimal | `budget-save` (2067) y vista previa `#bTot` (1810) |
| `eEss` | hoja de gastos básicos | text / decimal | `ess-save` (1995) |
| `syIn` | «Conectar con código» | text / — | `normKey` + regex en `syncJoin` (1970) |
| `syConf` | confirmar clave (4) | text / — maxlength 4 | `syncConfirm` (1962) |
| `pTotal pInt pIns pDate` | Ya pagué | text/decimal, date | otro grupo |
| `xAmt xDate` | Me cayó plata extra | text/decimal, date | otro grupo |
| `dName dBal dApr dMin dDue dIns` | hoja de deuda | text, text/decimal | otro grupo |
| `fAmt` | Agregué / Usé | text/decimal | otro grupo |
| `yName yAmt` (+ `yMon` select) | gasto del año | text, text/decimal | otro grupo |
| `sName sSal sHrs sEss sPay sFund` | Ajustes | text, text/decimal | otro grupo (pero ver A1) |
| `onbName onbIn`, `wName wBal wApr wMin wDue wIns wBudget wFund` | bienvenida, Armá tu plan | text, numeric/decimal | otros grupos |
| `restoreFile` | Restaurar | file (oculto) | otro grupo |

**Progreso no tiene ningún campo** (solo botones: historial, deshacer, stickers). Lo que Progreso muestra sale de los otros campos.
Como ningún campo es `type=number`, `fill`, `keyboard.type` y pegar (evento `paste` + `insertText`) dieron **el mismo número en los 50 casos**, salvo el salto de línea tecleado: en `agui` y `eEss` el Enter guarda en ese momento (`100⏎200` → 100). Eso es esperado.
Errores de consola o `pageerror`: **cero** en las 3 × 50 cargas × 6 campos, y cero en las confirmaciones. HTML y `onerror` nunca se ejecutaron (0 `<img src=x>` ni `<b>` en la página): `num()` los reduce a número y `syIn` los rechaza.

## Hallazgos

### g6-y-si-progreso-A1 · media · CONFIRMADO — «llegás en undefined NaN» en Tu plata, y se queda así al recargar
- **Campo:** Ajustes → «Cuánto guardás al mes» (`sFund`), o lo básico (`eEss`/`sEss`) con un número enorme. Se ve en Tu plata, tarjeta del ahorro.
- **Carga:** `sFund` = `0,01` (o `0.01`); o `eEss` = `1.000.000.000.000`.
- **Se ve (E_undefinedNaN_320.png, B_goal_*):** «Te faltan ₡184,616 para el siguiente paso. Guardando ₡0 al mes, llegás en undefined NaN.» A 390 y 320 px. Después de recargar, igual. `localStorage`: `fund.monthly: 0.01`. Con `0,5` dice «Guardando ₡1 al mes, llegás en septiembre 27026».
- **Causa:** 1401 `n=Math.ceil(miss/S.fund.monthly)` sin tope; `d.setMonth(+n)` da una fecha inválida y `monthName(NaN)` → `undefined`, `getFullYear()` → `NaN`. Además `money()` redondea 0,01 a «₡0» mientras la condición `S.fund.monthly>0` es verdadera.
- **Arreglo:** si `S.fund.monthly<1` o `n>600` (50 años), usar `sav_goal_nomo` (texto que ya existe). Y guardar `sFund` redondeado a colones.

### g6-y-si-progreso-A2 · media · CONFIRMADO — Letras en «Cambiar mi pago», lo básico o el aguinaldo borran lo guardado sin aviso
- **Campos:** `bAmt` (Cambiar mi pago), `eEss` (hoja de gastos básicos), `agui` (Tu plata). Es la misma causa que R8-02 (`num()`→0), pero R8-02 solo nombra la hoja de deuda y `sEss`/`sFund` de Ajustes; estos tres no.
- **Carga:** `cien mil`, `seiscientos mil`, `un millón`, `abc`, `NaN`, `١٢٣`, `１２３`, `½`, `💸`, `'`, espacios, 400 dígitos.
- **Se ve (confirma2.py, D_hoy_tras_letras_*):** pago al mes 520,000 → 435,500 (se pierde lo de más, ₡84,500, y el plan se alarga); lo básico 800,000 → 0; aguinaldo 1,450,000 → 0 y el campo queda vacío. La vista previa de `bAmt` dice «En total: ₡435,500 al mes.» sin decir que no entendió. Tras recargar: `[aguinaldo 0, budget 435500, essentials 0]`. Sin deshacer.
- **Arreglo:** la `numOk()` de R8-02 también en `budget-save`, `ess-save` y el `change` de `agui`: si no se entendió, no guardar y mostrar error (necesita texto ES/EN aprobado).

### g6-y-si-progreso-A3 · media · CONFIRMADO — ¿Y si…? con «¢» o letras da una respuesta tranquilizadora y falsa
- **Campo:** ¿Y si…? → «Gasto sorpresa» y «Si me cae plata extra» (`wAmt`).
- **Carga:** `¢5.000.000` → `num`=0 (dos puntos: `Number("5.000.000")`=NaN→0). `5 millones` → 5. `abc` → 0.
- **Se ve (C_surprise_¢5.000.000_390.png / _320):** «Tu ahorro lo cubre completo. Te quedan ₡1,800,000 (2.2 meses de gastos básicos) y el plan no se mueve.» Con `5.000.000` la verdad es «…Los otros ₡3,200,000 salen del pago a deudas: unos 11 meses más al final». En extra, `¢1.000.000` → «Te ahorrás ₡0 de intereses (0 horas). El mes en que terminás todo no cambia.»
- **Por qué importa:** la hoja existe para decidir. Nada se guarda, pero la persona se lleva una conclusión falsa. Es R8-01 en otra pantalla, con un efecto peor que dividir entre mil: aquí da 0 y el texto dice «lo cubre completo».
- **Arreglo:** el de R8-01 en `num()`, más: si `wAmt` no se entendió o es 0, mostrar una pista en vez de un resultado.

### g6-y-si-progreso-A4 · baja · CONFIRMADO — Gasto sorpresa grande: «Primero hay que subir el pago», aunque el plan sí termina
- **Campo:** ¿Y si…? → Gasto sorpresa.
- **Carga:** entre ₡30,000,000 (dice «unos 174 meses más») y ₡50,000,000 (datos `base`).
- **Se ve:** «Con tu pago de ahora el plan no termina. Primero hay que subir el pago.» El plan sin el gasto termina en 41 meses; lo que no termina es el escenario, porque el modelo deja de pagar hasta los mínimos y los intereses crecen.
- **Causa:** 1837 usa `wi_no_plan` tanto para `!P.ok` como para `!R.ok`.
- **Arreglo:** para `!R.ok` un texto propio («Un gasto así no lo cubre el plan…», nuevo, Wilmer aprueba). Montos así son raros; por eso baja.

### g6-y-si-progreso-A5 · baja · CONFIRMADO — «Me sube el salario» muestra notación científica y porcentajes absurdos
- **Campo:** ¿Y si…? → «Me sube el salario» (`wAmt`, es %).
- **Carga:** 30 nueves → «Un 1e+30% son ₡14,500,000,000,000,000,000,000,000,000,000,000 más al mes…». `12.125` → «Un 12125%». `1.000.000` → «Un 1000000%». `-10` → «Un 10%» (un rebajo se lee como aumento, R8-06). `1e3` → «Un 13%». `abc`/vacío → «Un 0% son ₡0 más al mes… terminás 0 meses antes».
- **Causa:** 1836 pone `pct:v` crudo y no tiene tope.
- **Arreglo:** tope (p. ej. 1–100 %) con pista; mostrar el porcentaje con `toLocaleString`.

### g6-y-si-progreso-A6 · baja · CONFIRMADO — Plata extra gigantesca: «Con ₡0 quedan pagadas todas tus deudas»
- **Campo:** ¿Y si…? → Si me cae plata extra.
- **Carga:** 30 nueves (1e30).
- **Se ve:** «Con ₡0 quedan pagadas todas tus deudas. Los otros ₡1,000,000,…,000 son tuyos». Con 1e22 ya dice ₡16,777,216 en lugar de ₡16,111,168 (la cuenta se pierde por encima de 2⁵³).
- **Causa:** 1824 `left-=nd` sobre un número que ya no tiene precisión. Monto irreal; baja. Se arregla con el tope de R8-10.

### g6-y-si-progreso-A7 · baja · CONFIRMADO — Pago al mes o lo básico enormes: se sale 272 px de la pantalla
- **Campos:** `bAmt`, `eEss`. **Carga:** 30 nueves.
- **Se ve:** `DIV.big` «₡1,000,000,000,000,000,000,000…» termina en x=662 a 390 px en Hoy y Deudas (scroll horizontal 272 px). Es R8-10 (que lo midió con el saldo) desde otros dos campos. El aguinaldo 1e30 no desborda, pero el campo muestra «1e+30»: si se toca y sale del campo, `num('1e+30')` guarda **130**.

## Tabla campo × carga (fill = type = pegar, salvo lo marcado)
Valor que queda: número que lee `num()` (¿Y si…?) o lo guardado (`agui`, `bAmt` = lo de más, `eEss`). `syIn` rechazó **todas** con «Eso no parece un código ni una clave…», sin errores.

| Carga | ¿Y si…? extra | ¿Y si…? % salario | ¿Y si…? sorpresa | agui | bAmt | eEss |
|---|---|---|---|---|---|---|
| abc, uno mil, vacío, espacios, 0, Infinity, NaN, ', ", 5000 letras | 0 → «Te ahorrás ₡0» (A3) | «Un 0%… 0 meses antes» (A5) | 0 → «lo cubre completo» (A3) | 0, **borra** (A2) | 0, **borra** (A2) | 0, **borra** (A2) |
| 12abc, abc12 | 12 | 12 % | 12 | 12 | 12 | 12 |
| 1a2b3 | 123 | 123 % | 123 | 123 | 123 | 123 |
| -5000, −5000 | 5000 (R8-06) | 5000 % | 5000 | 5000 | 5000 | 5000 |
| 1e9 / 1e400 / 0x1F | 19 / 1400 / 1 | igual | igual | igual | igual | igual |
| 30 nueves | 1e30 → «Con ₡0…» (A6) | «Un 1e+30%» (A5) | «plan no termina» (A4) | 1e30, campo «1e+30» (A7) | desborda 272 px (A7) | desborda + «undefined NaN» (A1) |
| 400 dígitos | 0 (conocido v7.45) | 0 | 0 | 0 borra | 0 borra | 0 borra |
| 1.000.000, 1,000,000, 1 000 000 | 1000000 | 1000000 % | 1000000 | ok | ok | ok |
| 1.000,50 / 1,000.50 | 1000.5 | 1000.5 % | 1000.5 | 1000.5 | 1000.5 | 1000.5 |
| 1'000.000 | 1000 (R8-01) | | | 1000 | 1000 | 1000 |
| ₡150.000 | 150000 | | | ok | ok | ok |
| ¢150.000, CRC 150.000, 150.000 colones | 150 (R8-01) | 150 % | 150 | 150 | 150 | 150 |
| ¢5.000.000 / ¢1.000.000 | 0 (A3) | | 0 → «lo cubre completo» (A3) | | | |
| $20, 20 dólares | 20 | | | 20 | 20 | 20 |
| ١٢٣, １２３, ½, ², 💸 | 0 | 0 | 0 | 0 borra | 0 borra | 0 borra |
| 🔥100 | 100 | | | 100 | 100 | 100 |
| `<b>1</b>`, `"><img src=x onerror=…>` | 1, nada se ejecuta | | | 1 | 1 | 1 |
| 100⏎200 / 100⇥200 | 100200 | | | fill/pegar 100200; tecleado 100 (Enter guarda) | 100200 | 100200 |
| 1\u00002 / ‮150000 | 12 / 150000 | | | igual | igual | igual |
| 15.5 / 10,5 | 15.5 / 10.5 | 15.5 % / 10.5 % | | igual | igual | igual |
| 12.125 | 12125 | «Un 12125%» (A5) | 12125 | 12125 | 12125 | 12125 |
| 32, -1 | 32, 1 | | | | | |

Fechas y día de pago no aplican a estos campos (no hay fecha en ¿Y si…? ni en Progreso). `pDate`/`xDate`/`sPay`/`dDue` son de otros grupos.
Se comprobó que ¿Y si…? no escribe nada: `localStorage` igual antes y después de 3 × 17 montos (`whatif_no_guarda: true`). Ningún logro ni sticker nuevo salió de estos campos (el aviso «Logro nuevo: Tu plan armado» de las capturas viene de cargar el ejemplo en la preparación).

## Cómo llegué aquí
- Leí R8.md y R3.md primero y no repito R8-01/02/06/10 como nuevos: A2, A3 y A7 son esas causas en campos que no nombraban. Lo nuevo de verdad es A1 (fecha inválida), A4 (mensaje equivocado) y A6 (precisión).
- Supuse que otros grupos cubren bienvenida, Armá tu plan, Ya pagué, Me cayó plata extra, deudas, ahorro, gastos del año y Ajustes. A1 entra por Ajustes (`sFund`) pero se ve en Tu plata; lo reporto igual porque se rompe la pantalla.
- Pesé más lo que queda guardado o engaña (A1, A2, A3) que lo que solo pasa con montos irreales (A5–A7).
- Chromium, no un iPhone. Como ningún campo es `type=number`, espero que Safari se comporte igual, pero no lo probé; el teclado numérico del iPhone no deja escribir letras en `inputmode=decimal` salvo pegando.
- Duda: no sé cuánta gente escribirá «¢» o «5 millones». Es suposición mía por costumbre tica.
- No abrí ningún .xlsx ni imprimí la línea WEBP. No toqué el repo.
