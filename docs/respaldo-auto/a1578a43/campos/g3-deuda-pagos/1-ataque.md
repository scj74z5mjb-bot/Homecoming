# g3-deuda-pagos · Ataque a los campos de pagos y deudas (v7.49, 2026-09-30)

No toqué el repo. Scripts, JSON y capturas en esta carpeta (`common.py`, `t1_matriz.py`, `t2_casos.py`, `t3_fechas.py`, `t4_ui.py`). Chromium 1194, reloj fijo 2026-09-30 10:00 (Costa Rica), service worker bloqueado, datos de ejemplo cargados con «Ver con datos de ejemplo» (mismo `loadDemo('base')` que usa Ajustes). Líneas = `app/index.html` **sin contar la línea WEBP** (igual que `num()` en 1529).

## Campos del grupo

| Campo | Hoja | Elemento | type / inputmode / pattern / maxlength | Lo lee |
|---|---|---|---|---|
| `pTotal` «Total que pagaste» | Ya pagué | `field()` 1532 | texto · `decimal` · — · — | `num` en `shPay.upd` 1538 y `payConfirm` 1541 |
| `pInt` «Intereses» | Ya pagué | `field()` | texto · `decimal` · — · — | ídem |
| `pIns` «Póliza» (solo préstamos) | Ya pagué | `field()` | texto · `decimal` · — · — | ídem |
| `pDate` | Ya pagué | `<input type=date max=hoy>` 1536 | date · — · — · — | `okDate` 1547 |
| `xAmt` «Monto» | Me cayó plata extra | `field()` 1550 | texto · `decimal` · — · — | `num` en `upd` 1554 y `extraConfirm` 1556 |
| `xDebt` | Me cayó plata extra | `<select>` (solo deudas con saldo) | — | `extraConfirm` |
| `xDate` | Me cayó plata extra | `type=date max=hoy` | date | `okDate` |
| `dName` | Cambiar / Nueva deuda | `<input>` 1793 | texto · — · — · **sin maxlength** | `debtSave` 1800 (`trim()`) |
| `dBal`, `dApr`, `dMin` | Cambiar / Nueva deuda | `field()` 1795-1796 | texto · `decimal` · — · — | `debtSave` → `num` |
| `dDue` | Cambiar / Nueva deuda | `field(...,'inputmode="numeric"')` | texto · `numeric` · — · — | `Math.min(31,Math.max(1,Math.round(num)||1))` |
| `dIns` | Cambiar / Nueva deuda (préstamo) | `field()` | texto · `decimal` | `Math.min(min,num('dIns'))` |
| Deshacer el último pago | Progreso | botón `undo-pay` | — | 2013 (`principalOf` 1171) |

Ningún campo numérico es `type=number`: por eso `fill`, `keyboard.type` y pegar (Ctrl+V) dieron lo mismo en todas las cargas, salvo el salto de línea en el nombre (con `type` el Enter no deja espacio: «150000» contra «150 000»). Las pocas filas con stickers distintos entre métodos eran de tiempo (el sticker se anota 260 ms después); las revisé y no son un hallazgo.

## Hallazgos

### g3-deuda-pagos-A1 · alta · CONFIRMADO — Un monto gigante en «Ya pagué» regala 5 stickers para siempre y, al deshacerlo, borra la deuda entera
- **Carga:** 308 nueves pegados (o cualquier total ≥ ~1,8·10³⁰⁶) en «Total que pagaste». Probado en Tarjeta BAC (390 px) y en Carro desde el botón «Ya pagué» de Hoy (320 y 390 px).
- **Qué pasa, paso a paso:**
  1. La vista previa dice «Bajan ₡9,200,000 de Carro. Eso son 1,098 horas a casa.» y guarda. En memoria el pago queda con `interest: Infinity` (`cents(1e308*100)` se desborda). En `localStorage` queda `"interest": null`. La deuda queda en 0 y sale el sticker `debt1`.
  2. Hoy dice «Todo lo de este mes está pagado · ₡100,000,000,000,…,000 en total» y la página mide **3093 px** de ancho (captura `U_A_hoy_recarga_320.png`).
  3. **Al recargar**, `principalOf` lee `1e308 − null` = 1e308: las horas pasan a 1,19·10³⁰⁴ y se ganan solos **h173, h346, h519, h1038 y h2076** (Un mes… hasta Un año). Quedan en `S.earned` para siempre (§6h: lo ganado no se pierde).
  4. **Deshacer sin recargar:** «¿Deshacer el último pago de ₡100,000,…?» → Sí. El pago se va, pero el saldo **no vuelve** (`principalOf` = `max(0,1e308−Infinity)` = 0): Tarjeta BAC queda en ₡0 y se pierden ₡620,000 de deuda (`A2_undo_debts_390.png`).
  5. **Deshacer después de recargar:** el saldo pasa a `Infinity`: «DEBÉS EN TOTAL ₡∞», «Son ∞ horas». Se guarda como `null`. Al recargar otra vez, Carro cuenta como ₡0: «DEBÉS EN TOTAL ₡7,020,000» (antes ₡16,220,000). Desaparecieron ₡9,200,000 y vuelve a ganarse `debt1` (`U_A_deudas_deshecho_recarga_320.png`).
  - `okShared(shared())` da `true` con el `null` adentro: el respaldo y el otro teléfono lo aceptarían (el validador lo acepta, lo comprobé; la subida real al servidor no la corrí).
  - Consola sin errores en todo el recorrido.
- **Por qué importa:** no hace falta mala intención: basta pegar algo raro. Rompe la regla 10 (la matemática no cuadra), regala logros y el único arreglo que ofrece la app, «Deshacer», empeora las cosas y borra una deuda.
- **Dónde:** `payConfirm` 1541-1543 (no revisa que `tot`, `i`, `ins` e `interest` sean finitos); `cents` 1188; `principalOf` 1171; `undo-pay` 2013 (`cents(d.balance+principalOf(last))`); `okShared` 1909-1912 (`n()` acepta `null`, ver R3-04).
- **Arreglo mínimo (sin texto nuevo):** en `payConfirm` y `extraConfirm`, salir si `!isFinite(cents(tot))` o si `tot` pasa el tope que Wilmer decida para R8-10, mostrando el `pay_bad`/error que ya existe. En `undo-pay`, no tocar el saldo si `principalOf(last)` no es finito. Mejor aún: un tope en `num()` (R8-10). **Prueba:** Ya pagué con 308 nueves → no se guarda; y un estado con `interest:null` + Deshacer → el saldo no cambia a `Infinity`.

### g3-deuda-pagos-A2 · media · CONFIRMADO — Un pago de ₡1 o de céntimos marca la deuda del mes como pagada y da stickers
- **Carga:** «Ya pagué» en Carro con `<b>1</b>` (o `0x1F`, `0,01`, `0.0000001`, `1e9`→19, `12abc`→12…). En «Me cayó plata extra»: `0,01` cinco veces.
- **Qué pasa:**
  - La vista previa avisa «Bajan ₡1 de Carro. Eso son 0 horas a casa.» (con `0,01`: «Bajan ₡0…»), pero guarda. En Hoy, Carro pasa a **«pagado el 30 ₡1 ✓»**. Desaparece «Lo que sigue» y **se gana «Dos meses al día» (`ontime2`)**. Probado a 320 y 390 px (`U_C_hoy_320.png`).
  - Con `0.0000001` el saldo ni se mueve (9,200,000), pero la deuda sale «pagado el 30 ₡0 ✓» y también da `ontime2` (`B2_micro_today_390.png`).
  - «Me cayó plata extra» con `0,01` ×5: «Bajan ₡0 de Tarjeta BAC. Eso son 0 horas a casa.» cada vez. Se ganan **extra1, extra5 y s_double**. «Pagos registrados 10».
- **Por qué importa:** la persona cree que ya pagó Carro este mes y no le sale el recordatorio en Hoy. Los logros del mes se ganan sin pagar. Es la cara visible de R8-01 (lo que `num()` entiende mal se guarda como un pago chiquito).
- **Dónde:** `payConfirm` 1541 (`tot<=0` es la única traba); `extraConfirm` 1556 (`v>0`); «pagado» sale de `monthRegular` 1228, que cuenta cualquier pago del mes; `onTimeStreak` 1740 igual; `extraCount` 1739.
- **Arreglo:** decisión de Wilmer. Opciones: (a) no guardar si lo que baja se redondea a ₡0 (`Math.round(k)<1`), sin texto nuevo, usando el mismo bloqueo; (b) pedir un monto mínimo razonable con un aviso nuevo (ES/EN); (c) que «pagado ✓» pida al menos el mínimo del mes (cambia el comportamiento, va al spec). **Prueba:** Ya pagué `0,01` → no hay pago nuevo; Carro sigue «vence el 20».

### g3-deuda-pagos-A3 · media · CONFIRMADO — Un mínimo mal escrito sube «tu pago del mes» y no baja al corregirlo
- **Carga:** Deudas → Carro → «Cambiar» → Mínimo `2.150.000` (un cero de más) → Guardar. Después corregir a `215.000` → Guardar.
- **Qué pasa:** `S.budget` sube de 520,000 a **2,370,500** y **se queda ahí** después de corregir y de recargar. Hoy: «Carro · ₡2,065,500 · Este mes ya pagaste ₡305,000 de ₡2,370,500», «HASTA QUE TE PAGUEN · **No alcanza por ₡1,809,208**» (`U_B_hoy_390.png`). Nada avisa que el pago del mes cambió. Con 308 nueves en dos mínimos: el pago del mes pasa a ₡7,349,600 y aparece «No alcanza por ₡6,788,308».
- **Dónde:** `debtSave` 1805: `if(S.budget<mins())S.budget=mins();` solo sube, nunca baja. Se cruza con el pendiente «qué pasa con lo de más al agregar una deuda desde Deudas».
- **Arreglo:** decisión de Wilmer. Opciones: (a) guardar el pago anterior y volver a él si los mínimos bajan en la misma edición; (b) avisar «Tu pago del mes subió a {x}» (texto nuevo). Rechazar mínimos absurdos (R8-10) evita la mayoría de los casos. **Prueba:** mínimo 2.150.000 → 215.000 → `S.budget` vuelve a 520000.

### g3-deuda-pagos-A4 · baja · CONFIRMADO — La fecha del pago acepta el año 1900 o el 0001 y da stickers sorpresa
- **Carga:** fecha `1900-12-01` o `0001-12-03` en «Ya pagué» o en «Me cayó plata extra» (el campo no tiene `min`; en iPhone la rueda llega a años viejos).
- **Qué pasa:** se guarda tal cual y se ganan **s_early y s_dec** («pagaste antes del 5», «pago en diciembre»). El saldo baja, pero el pago no cuenta en «este mes»: Hoy sigue pidiendo «Carro · vence el 20 · ₡215,000». Sigue igual al recargar, y `okShared` lo acepta. Las fechas futuras (3000, 9999) y las mal formadas («31/02/2026», «2026-13-45», «abc», vacío) sí se cambian a hoy.
- Aparte, en Chromium, **tipear** «31/02/2026» en el campo de fecha da otra fecha real (2026-03-10) sin aviso. Es comportamiento del navegador; en iPhone el campo es una rueda, así que ahí es PLAUSIBLE.
- **Dónde:** `okDate` 1547 (solo revisa formato y futuro); `pDate`/`xDate` 1536 y 1552 sin `min`; stickers en 1733-1735.
- **Arreglo:** `min` en el campo (por ejemplo, un año atrás o `S.start`) y el mismo tope en `okDate`, que cambia la fecha a hoy como ya hace con las futuras. **Prueba:** `1900-12-01` → se guarda hoy y no hay `s_dec`.

### g3-deuda-pagos-A5 · baja · CONFIRMADO — Nombre de deuda con U+202E pone al revés las frases del plan (g1-bienvenida-A3, ahora en «Cambiar · Nombre»)
- **Carga:** `‮Tarjeta BAC` en el nombre (Cambiar o Nueva deuda).
- **Qué pasa:** en Deudas, «Tu plan» se lee «Primero .añeuqep sám al ,CAB atejraT arebil y sesem 5 …» (`crop_rlo.png`, de `H_rlo_debts_390.png`). Se guarda y se comparte así. El HTML no se ejecuta en ningún lugar (lista, hoja, selector de «Me cayó plata extra», historial, «¿Quitar …?», que usa `textContent`). 5000 letras no desbordan (390 px).
- **Dónde:** `debtSave` 1800 (`trim()` solo). **Arreglo:** el mismo de g1-A3: quitar los caracteres de control y de dirección al guardar, sin lookbehind.

### Ya se sabía y reapareció (no es nuevo)
- **R8-01:** `¢150.000`, `CRC 150.000`, `150.000 colones`→150; `1'000.000`→1000; `12abc`→12, `1e9`→19, `1e400`→1400, `0x1F`→1, `🔥100`→100, `<b>1</b>`→1, `$20`/`20 dólares`→20, `\u0000150` y `‮150`→150. Pasa en todos los campos del grupo, sin aviso. Dígitos árabes, de ancho completo, `½`, `²` y emoji solo → 0.
- **R8-02:** «Cambiar · Saldo» con `abc`, vacío, `Infinity`, `NaN`, `١٢٣`, `💸`, `'`… → saldo 0 y `debt1`. Con las tres deudas: `debtall`, `ontime2`, «TU DEUDA… 0 h ₡0» (`J_ceros_today_390.png`). Lo mismo en tasa, mínimo y póliza (quedan en 0).
- **R8-03:** «Nueva deuda» con todo basura crea `{name:"Nueva deuda",balance:0,apr:0,min:0,due:1}`.
- **R8-05:** el día `15.5` se redondea a 16 en `dDue` (bien); `0`, `-1` y `a` → 1; `32` y `1a2b3` → 31, sin aviso.
- **R8-06:** `-5000` y `−5000` → +5000 (en intereses y póliza, sube el saldo que queda).
- **R8-07:** total vacío, `abc`, `Infinity`, `NaN`, `½`… en Ya pagué: la vista previa dice «Bajan ₡0…» y el botón no hace nada.
- **R8-10 / g1-A2:** saldo de 30 nueves → Hoy mide 581 px y Deudas 662 px; 308 nueves → «₡∞», «∞ horas», 6028 px; tasa de 30 o 308 nueves → «los intereses y las pólizas (unos ₡∞) son más que tu pago».
- **Pago mayor que el saldo** (`1.000.000` a la tarjeta de ₡620,000): el resto va a intereses, como dice el spec. Lo nuevo con montos gigantes es A1.

## Tabla campo × carga (390 px, cada carga con `fill`, `keyboard.type` y Ctrl+V)
«num()» es lo que la app entiende. «no guarda» = el botón no hace nada, a veces con el aviso «Los intereses y las pólizas no pueden ser más que el pago.». «deuda …» = el campo que cambió en la deuda. En `pIns` no anoto `ontime2`: sale porque es el pago normal de Carro de este mes. Las fechas están en `t3_fechas.json` y en A4.

#### Ya pagué · Total que pagaste (tarjeta)

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | no guarda (silencio o aviso) |
| `12abc` | 12 | pago 12 int 0; deuda balance: 619988 |
| `abc12` | 12 | pago 12 int 0; deuda balance: 619988 |
| `1a2b3` | 123 | pago 123 int 0; deuda balance: 619877 |
| `uno mil` | 0 | no guarda (silencio o aviso) |
| `vacio` | 0 | no guarda (silencio o aviso) |
| `espacios` | 0 | no guarda (silencio o aviso) |
| `0` | 0 | no guarda (silencio o aviso) |
| `-5000` | 5000 | pago 5000 int 0; deuda balance: 615000 |
| `u-5000` | 5000 | pago 5000 int 0; deuda balance: 615000 |
| `1e9` | 19 | pago 19 int 0; deuda balance: 619981 |
| `1e400` | 1400 | pago 1400 int 0; deuda balance: 618600 |
| `Infinity` | 0 | no guarda (silencio o aviso) |
| `NaN` | 0 | no guarda (silencio o aviso) |
| `0x1F` | 1 | pago 1 int 0; deuda balance: 619999 |
| `30nueves` | 1e+30 | pago 1e+30 int 1e+30; deuda balance: 0; STICKERS+debt1; {"today": [[], 391], "debts": [[], 394]} |
| `400dig` | 0 | no guarda (silencio o aviso) |
| `308nueves` | 1e+308 | pago 1e+308 int inf; deuda balance: 0; STICKERS+debt1; NULL en localStorage=1; {"today": [[], 3093], "debts": [[], 3097], "progress": [[], 3086]} |
| `1.000.000` | 1000000 | pago 1000000 int 380000; deuda balance: 0; STICKERS+debt1 |
| `1,000,000` | 1000000 | pago 1000000 int 380000; deuda balance: 0; STICKERS+debt1 |
| `1.000,50` | 1000.5 | pago 1000.5 int 0; deuda balance: 618999.5 |
| `1,000.50` | 1000.5 | pago 1000.5 int 0; deuda balance: 618999.5 |
| `1 000 000` | 1000000 | pago 1000000 int 380000; deuda balance: 0; STICKERS+debt1 |
| `1'000.000` | 1000 | pago 1000 int 0; deuda balance: 619000 |
| `₡150.000` | 150000 | pago 150000 int 0; deuda balance: 470000 |
| `¢150.000` | 150 | pago 150 int 0; deuda balance: 619850 |
| `CRC 150.000` | 150 | pago 150 int 0; deuda balance: 619850 |
| `150.000 colones` | 150 | pago 150 int 0; deuda balance: 619850 |
| `$20` | 20 | pago 20 int 0; deuda balance: 619980 |
| `20 dólares` | 20 | pago 20 int 0; deuda balance: 619980 |
| `arabe` | 0 | no guarda (silencio o aviso) |
| `ancho` | 0 | no guarda (silencio o aviso) |
| `½` | 0 | no guarda (silencio o aviso) |
| `²` | 0 | no guarda (silencio o aviso) |
| `💸` | 0 | no guarda (silencio o aviso) |
| `🔥100` | 100 | pago 100 int 0; deuda balance: 619900 |
| `<b>1</b>` | 1 | pago 1 int 0; deuda balance: 619999 |
| `img` | 1 | pago 1 int 0; deuda balance: 619999 |
| `'` | 0 | no guarda (silencio o aviso) |
| `"` | 0 | no guarda (silencio o aviso) |
| `salto` | 150000 | pago 150000 int 0; deuda balance: 470000 |
| `tab` | 150000 | pago 150000 int 0; deuda balance: 470000 |
| `nul` | 150 | pago 150 int 0; deuda balance: 619850 |
| `rlo` | 150 | pago 150 int 0; deuda balance: 619850 |
| `0,01` | 0.01 | pago 0.01 int 0; deuda balance: 619999.99 |
| `0.0000001` | 1e-07 | pago 1e-07 int 0 |

#### Ya pagué · Intereses (total 100000)

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `12abc` | 12 | pago 100000 int 12; deuda balance: 520012 |
| `abc12` | 12 | pago 100000 int 12; deuda balance: 520012 |
| `1a2b3` | 123 | pago 100000 int 123; deuda balance: 520123 |
| `uno mil` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `vacio` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `espacios` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `0` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `-5000` | 5000 | pago 100000 int 5000; deuda balance: 525000 |
| `u-5000` | 5000 | pago 100000 int 5000; deuda balance: 525000 |
| `1e9` | 19 | pago 100000 int 19; deuda balance: 520019 |
| `1e400` | 1400 | pago 100000 int 1400; deuda balance: 521400 |
| `Infinity` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `NaN` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `0x1F` | 1 | pago 100000 int 1; deuda balance: 520001 |
| `30nueves` | 1e+30 | no guarda (silencio o aviso) |
| `400dig` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `308nueves` | 1e+308 | no guarda (silencio o aviso) |
| `1.000.000` | 1000000 | no guarda (silencio o aviso) |
| `1,000,000` | 1000000 | no guarda (silencio o aviso) |
| `1.000,50` | 1000.5 | pago 100000 int 1000.5; deuda balance: 521000.5 |
| `1,000.50` | 1000.5 | pago 100000 int 1000.5; deuda balance: 521000.5 |
| `1 000 000` | 1000000 | no guarda (silencio o aviso) |
| `1'000.000` | 1000 | pago 100000 int 1000; deuda balance: 521000 |
| `₡150.000` | 150000 | no guarda (silencio o aviso) |
| `¢150.000` | 150 | pago 100000 int 150; deuda balance: 520150 |
| `CRC 150.000` | 150 | pago 100000 int 150; deuda balance: 520150 |
| `150.000 colones` | 150 | pago 100000 int 150; deuda balance: 520150 |
| `$20` | 20 | pago 100000 int 20; deuda balance: 520020 |
| `20 dólares` | 20 | pago 100000 int 20; deuda balance: 520020 |
| `arabe` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `ancho` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `½` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `²` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `💸` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `🔥100` | 100 | pago 100000 int 100; deuda balance: 520100 |
| `<b>1</b>` | 1 | pago 100000 int 1; deuda balance: 520001 |
| `img` | 1 | pago 100000 int 1; deuda balance: 520001 |
| `'` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `"` | 0 | pago 100000 int 0; deuda balance: 520000 |
| `salto` | 150000 | no guarda (silencio o aviso) |
| `tab` | 150000 | no guarda (silencio o aviso) |
| `nul` | 150 | pago 100000 int 150; deuda balance: 520150 |
| `rlo` | 150 | pago 100000 int 150; deuda balance: 520150 |
| `0,01` | 0.01 | pago 100000 int 0.01; deuda balance: 520000.01 |
| `0.0000001` | 1e-07 | pago 100000 int 0; deuda balance: 520000 |

#### Ya pagué · Póliza (préstamo Carro)

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `12abc` | 12 | pago 215000 int 88000; deuda balance: 9073012 |
| `abc12` | 12 | pago 215000 int 88000; deuda balance: 9073012 |
| `1a2b3` | 123 | pago 215000 int 88000; deuda balance: 9073123 |
| `uno mil` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `vacio` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `espacios` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `0` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `-5000` | 5000 | pago 215000 int 88000; deuda balance: 9078000 |
| `u-5000` | 5000 | pago 215000 int 88000; deuda balance: 9078000 |
| `1e9` | 19 | pago 215000 int 88000; deuda balance: 9073019 |
| `1e400` | 1400 | pago 215000 int 88000; deuda balance: 9074400 |
| `Infinity` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `NaN` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `0x1F` | 1 | pago 215000 int 88000; deuda balance: 9073001 |
| `30nueves` | 1e+30 | no guarda (silencio o aviso) |
| `400dig` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `308nueves` | 1e+308 | no guarda (silencio o aviso) |
| `1.000.000` | 1000000 | no guarda (silencio o aviso) |
| `1,000,000` | 1000000 | no guarda (silencio o aviso) |
| `1.000,50` | 1000.5 | pago 215000 int 88000; deuda balance: 9074000.5 |
| `1,000.50` | 1000.5 | pago 215000 int 88000; deuda balance: 9074000.5 |
| `1 000 000` | 1000000 | no guarda (silencio o aviso) |
| `1'000.000` | 1000 | pago 215000 int 88000; deuda balance: 9074000 |
| `₡150.000` | 150000 | no guarda (silencio o aviso) |
| `¢150.000` | 150 | pago 215000 int 88000; deuda balance: 9073150 |
| `CRC 150.000` | 150 | pago 215000 int 88000; deuda balance: 9073150 |
| `150.000 colones` | 150 | pago 215000 int 88000; deuda balance: 9073150 |
| `$20` | 20 | pago 215000 int 88000; deuda balance: 9073020 |
| `20 dólares` | 20 | pago 215000 int 88000; deuda balance: 9073020 |
| `arabe` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `ancho` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `½` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `²` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `💸` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `🔥100` | 100 | pago 215000 int 88000; deuda balance: 9073100 |
| `<b>1</b>` | 1 | pago 215000 int 88000; deuda balance: 9073001 |
| `img` | 1 | pago 215000 int 88000; deuda balance: 9073001 |
| `'` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `"` | 0 | pago 215000 int 88000; deuda balance: 9073000 |
| `salto` | 150000 | no guarda (silencio o aviso) |
| `tab` | 150000 | no guarda (silencio o aviso) |
| `nul` | 150 | pago 215000 int 88000; deuda balance: 9073150 |
| `rlo` | 150 | pago 215000 int 88000; deuda balance: 9073150 |
| `0,01` | 0.01 | pago 215000 int 88000; deuda balance: 9073000.01 |
| `0.0000001` | 1e-07 | pago 215000 int 88000; deuda balance: 9073000 |

#### Me cayó plata extra · Monto

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | no guarda (silencio o aviso) |
| `12abc` | 12 | pago 12 int 0; deuda balance: 619988; STICKERS+extra1 |
| `abc12` | 12 | pago 12 int 0; deuda balance: 619988; STICKERS+extra1 |
| `1a2b3` | 123 | pago 123 int 0; deuda balance: 619877; STICKERS+extra1 |
| `uno mil` | 0 | no guarda (silencio o aviso) |
| `vacio` | 0 | no guarda (silencio o aviso) |
| `espacios` | 0 | no guarda (silencio o aviso) |
| `0` | 0 | no guarda (silencio o aviso) |
| `-5000` | 5000 | pago 5000 int 0; deuda balance: 615000; STICKERS+extra1 |
| `u-5000` | 5000 | pago 5000 int 0; deuda balance: 615000; STICKERS+extra1 |
| `1e9` | 19 | pago 19 int 0; deuda balance: 619981; STICKERS+extra1 |
| `1e400` | 1400 | pago 1400 int 0; deuda balance: 618600; STICKERS+extra1 |
| `Infinity` | 0 | no guarda (silencio o aviso) |
| `NaN` | 0 | no guarda (silencio o aviso) |
| `0x1F` | 1 | pago 1 int 0; deuda balance: 619999; STICKERS+extra1 |
| `30nueves` | 1e+30 | no guarda (silencio o aviso) |
| `400dig` | 0 | no guarda (silencio o aviso) |
| `308nueves` | 1e+308 | no guarda (silencio o aviso) |
| `1.000.000` | 1000000 | no guarda (silencio o aviso) |
| `1,000,000` | 1000000 | no guarda (silencio o aviso) |
| `1.000,50` | 1000.5 | pago 1000.5 int 0; deuda balance: 618999.5; STICKERS+extra1 |
| `1,000.50` | 1000.5 | pago 1000.5 int 0; deuda balance: 618999.5; STICKERS+extra1 |
| `1 000 000` | 1000000 | no guarda (silencio o aviso) |
| `1'000.000` | 1000 | fill: pago 1000 int 0; deuda balance: 619000; STICKERS+extra1 · type: pago 1000 int 0; deuda balance: 619000 · paste: pago 1000 int 0; deuda balance: 619000; STICKERS+extra1 |
| `₡150.000` | 150000 | pago 150000 int 0; deuda balance: 470000; STICKERS+extra1 |
| `¢150.000` | 150 | pago 150 int 0; deuda balance: 619850; STICKERS+extra1 |
| `CRC 150.000` | 150 | pago 150 int 0; deuda balance: 619850; STICKERS+extra1 |
| `150.000 colones` | 150 | pago 150 int 0; deuda balance: 619850; STICKERS+extra1 |
| `$20` | 20 | pago 20 int 0; deuda balance: 619980; STICKERS+extra1 |
| `20 dólares` | 20 | pago 20 int 0; deuda balance: 619980; STICKERS+extra1 |
| `arabe` | 0 | no guarda (silencio o aviso) |
| `ancho` | 0 | no guarda (silencio o aviso) |
| `½` | 0 | no guarda (silencio o aviso) |
| `²` | 0 | no guarda (silencio o aviso) |
| `💸` | 0 | no guarda (silencio o aviso) |
| `🔥100` | 100 | pago 100 int 0; deuda balance: 619900; STICKERS+extra1 |
| `<b>1</b>` | 1 | pago 1 int 0; deuda balance: 619999; STICKERS+extra1 |
| `img` | 1 | pago 1 int 0; deuda balance: 619999; STICKERS+extra1 |
| `'` | 0 | no guarda (silencio o aviso) |
| `"` | 0 | no guarda (silencio o aviso) |
| `salto` | 150000 | pago 150000 int 0; deuda balance: 470000; STICKERS+extra1 |
| `tab` | 150000 | pago 150000 int 0; deuda balance: 470000; STICKERS+extra1 |
| `nul` | 150 | pago 150 int 0; deuda balance: 619850; STICKERS+extra1 |
| `rlo` | 150 | pago 150 int 0; deuda balance: 619850; STICKERS+extra1 |
| `0,01` | 0.01 | pago 0.01 int 0; deuda balance: 619999.99; STICKERS+extra1 |
| `0.0000001` | 1e-07 | pago 1e-07 int 0; STICKERS+extra1 |

#### Cambiar · Nombre

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | None | deuda name: abc, nl: 3 |
| `12abc` | None | deuda name: 12abc, nl: 5 |
| `abc12` | None | deuda name: abc12, nl: 5 |
| `1a2b3` | None | deuda name: 1a2b3, nl: 5 |
| `uno mil` | None | deuda name: uno mil, nl: 7 |
| `vacio` | None | deuda name: Nueva deuda |
| `espacios` | None | deuda name: Nueva deuda |
| `0` | None | deuda name: 0, nl: 1 |
| `-5000` | None | deuda name: -5000, nl: 5 |
| `u-5000` | None | deuda name: −5000, nl: 5 |
| `1e9` | None | deuda name: 1e9, nl: 3 |
| `1e400` | None | deuda name: 1e400, nl: 5 |
| `Infinity` | None | deuda name: Infinity, nl: 8; {"today": [["Infinity"], 390], "debts": [["Infinity"], 390], "progress": [["Infinity"], 390], "savings": [["Infinity"], 3 |
| `NaN` | None | deuda name: NaN, nl: 3; {"today": [["NaN"], 390], "debts": [["NaN"], 390], "progress": [["NaN"], 390], "savings": [["NaN"], 390]} |
| `0x1F` | None | deuda name: 0x1F, nl: 4 |
| `30nueves` | None | deuda name: 999999999999999999999999999999, nl: 30 |
| `400dig` | None | deuda name: 1000000000000000000000000000000000000000, nl: 400 |
| `308nueves` | None | deuda name: 9999999999999999999999999999999999999999, nl: 308 |
| `1.000.000` | None | deuda name: 1.000.000, nl: 9 |
| `1,000,000` | None | deuda name: 1,000,000, nl: 9 |
| `1.000,50` | None | deuda name: 1.000,50, nl: 8 |
| `1,000.50` | None | deuda name: 1,000.50, nl: 8 |
| `1 000 000` | None | deuda name: 1 000 000, nl: 9 |
| `1'000.000` | None | deuda name: 1'000.000, nl: 9 |
| `₡150.000` | None | deuda name: ₡150.000, nl: 8 |
| `¢150.000` | None | deuda name: ¢150.000, nl: 8 |
| `CRC 150.000` | None | deuda name: CRC 150.000 |
| `150.000 colones` | None | deuda name: 150.000 colones, nl: 15 |
| `$20` | None | deuda name: $20, nl: 3 |
| `20 dólares` | None | deuda name: 20 dólares, nl: 10 |
| `arabe` | None | deuda name: ١٢٣, nl: 3 |
| `ancho` | None | deuda name: １２３, nl: 3 |
| `½` | None | deuda name: ½, nl: 1 |
| `²` | None | deuda name: ², nl: 1 |
| `💸` | None | deuda name: 💸, nl: 2 |
| `🔥100` | None | deuda name: 🔥100, nl: 5 |
| `<b>1</b>` | None | deuda name: <b>1</b>, nl: 8 |
| `img` | None | deuda name: \><img src=x onerror=alert(1)>, nl: 30 |
| `'` | None | deuda name: ', nl: 1 |
| `"` | None | deuda name: \, nl: 1 |
| `salto` | None | fill: deuda name: 150 000, nl: 7 · type: deuda name: 150000, nl: 6 · paste: deuda name: 150 000, nl: 7 |
| `tab` | None | deuda name: 150\t000, nl: 7 |
| `nul` | None | deuda name: \u0000150, nl: 4 |
| `rlo` | None | deuda name: ‮150, nl: 4 |
| `0,01` | None | deuda name: 0,01, nl: 4 |
| `0.0000001` | None | deuda name: 0.0000001, nl: 9 |
| `largo` | None | deuda name: WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW, nl: 5000 |

#### Cambiar · Saldo

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | deuda balance: 0; STICKERS+debt1 |
| `12abc` | 12 | deuda balance: 12 |
| `abc12` | 12 | deuda balance: 12 |
| `1a2b3` | 123 | deuda balance: 123 |
| `uno mil` | 0 | deuda balance: 0; STICKERS+debt1 |
| `vacio` | 0 | deuda balance: 0; STICKERS+debt1 |
| `espacios` | 0 | deuda balance: 0; STICKERS+debt1 |
| `0` | 0 | deuda balance: 0; STICKERS+debt1 |
| `-5000` | 5000 | deuda balance: 5000 |
| `u-5000` | 5000 | deuda balance: 5000 |
| `1e9` | 19 | deuda balance: 19 |
| `1e400` | 1400 | deuda balance: 1400 |
| `Infinity` | 0 | deuda balance: 0; STICKERS+debt1 |
| `NaN` | 0 | deuda balance: 0; STICKERS+debt1 |
| `0x1F` | 1 | deuda balance: 1 |
| `30nueves` | 1e+30 | deuda balance: 1e+30; {"today": [[], 581], "debts": [[], 662]} |
| `400dig` | 0 | deuda balance: 0; STICKERS+debt1 |
| `308nueves` | 1e+308 | deuda balance: 1e+308; {"today": [[], 5955], "debts": [["∞"], 6028]} |
| `1.000.000` | 1000000 | deuda balance: 1000000 |
| `1,000,000` | 1000000 | deuda balance: 1000000 |
| `1.000,50` | 1000.5 | deuda balance: 1000.5 |
| `1,000.50` | 1000.5 | deuda balance: 1000.5 |
| `1 000 000` | 1000000 | deuda balance: 1000000 |
| `1'000.000` | 1000 | deuda balance: 1000 |
| `₡150.000` | 150000 | deuda balance: 150000 |
| `¢150.000` | 150 | deuda balance: 150 |
| `CRC 150.000` | 150 | deuda balance: 150 |
| `150.000 colones` | 150 | deuda balance: 150 |
| `$20` | 20 | deuda balance: 20 |
| `20 dólares` | 20 | deuda balance: 20 |
| `arabe` | 0 | deuda balance: 0; STICKERS+debt1 |
| `ancho` | 0 | deuda balance: 0; STICKERS+debt1 |
| `½` | 0 | deuda balance: 0; STICKERS+debt1 |
| `²` | 0 | deuda balance: 0; STICKERS+debt1 |
| `💸` | 0 | deuda balance: 0; STICKERS+debt1 |
| `🔥100` | 100 | deuda balance: 100 |
| `<b>1</b>` | 1 | deuda balance: 1 |
| `img` | 1 | deuda balance: 1 |
| `'` | 0 | deuda balance: 0; STICKERS+debt1 |
| `"` | 0 | deuda balance: 0; STICKERS+debt1 |
| `salto` | 150000 | deuda balance: 150000 |
| `tab` | 150000 | deuda balance: 150000 |
| `nul` | 150 | deuda balance: 150 |
| `rlo` | 150 | deuda balance: 150 |
| `0,01` | 0.01 | deuda balance: 0.01 |
| `0.0000001` | 1e-07 | deuda balance: 1e-07 |

#### Cambiar · Tasa

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | deuda apr: 0 |
| `12abc` | 12 | deuda apr: 12 |
| `abc12` | 12 | deuda apr: 12 |
| `1a2b3` | 123 | deuda apr: 123 |
| `uno mil` | 0 | deuda apr: 0 |
| `vacio` | 0 | deuda apr: 0 |
| `espacios` | 0 | deuda apr: 0 |
| `0` | 0 | deuda apr: 0 |
| `-5000` | 5000 | deuda apr: 5000 |
| `u-5000` | 5000 | deuda apr: 5000 |
| `1e9` | 19 | deuda apr: 19 |
| `1e400` | 1400 | deuda apr: 1400 |
| `Infinity` | 0 | deuda apr: 0 |
| `NaN` | 0 | deuda apr: 0 |
| `0x1F` | 1 | deuda apr: 1 |
| `30nueves` | 1e+30 | deuda apr: 1e+30 |
| `400dig` | 0 | deuda apr: 0 |
| `308nueves` | 1e+308 | deuda apr: 1e+308; {"debts": [["∞"], 390]} |
| `1.000.000` | 1000000 | deuda apr: 1000000 |
| `1,000,000` | 1000000 | deuda apr: 1000000 |
| `1.000,50` | 1000.5 | deuda apr: 1000.5 |
| `1,000.50` | 1000.5 | deuda apr: 1000.5 |
| `1 000 000` | 1000000 | deuda apr: 1000000 |
| `1'000.000` | 1000 | deuda apr: 1000 |
| `₡150.000` | 150000 | deuda apr: 150000 |
| `¢150.000` | 150 | deuda apr: 150 |
| `CRC 150.000` | 150 | deuda apr: 150 |
| `150.000 colones` | 150 | deuda apr: 150 |
| `$20` | 20 | deuda apr: 20 |
| `20 dólares` | 20 | deuda apr: 20 |
| `arabe` | 0 | deuda apr: 0 |
| `ancho` | 0 | deuda apr: 0 |
| `½` | 0 | deuda apr: 0 |
| `²` | 0 | deuda apr: 0 |
| `💸` | 0 | deuda apr: 0 |
| `🔥100` | 100 | deuda apr: 100 |
| `<b>1</b>` | 1 | deuda apr: 1 |
| `img` | 1 | deuda apr: 1 |
| `'` | 0 | deuda apr: 0 |
| `"` | 0 | deuda apr: 0 |
| `salto` | 150000 | deuda apr: 150000 |
| `tab` | 150000 | deuda apr: 150000 |
| `nul` | 150 | deuda apr: 150 |
| `rlo` | 150 | deuda apr: 150 |
| `0,01` | 0.01 | deuda apr: 0.01 |
| `0.0000001` | 1e-07 | deuda apr: 1e-07 |

#### Cambiar · Mínimo

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | deuda min: 0 |
| `12abc` | 12 | deuda min: 12 |
| `abc12` | 12 | deuda min: 12 |
| `1a2b3` | 123 | deuda min: 123 |
| `uno mil` | 0 | deuda min: 0 |
| `vacio` | 0 | deuda min: 0 |
| `espacios` | 0 | deuda min: 0 |
| `0` | 0 | deuda min: 0 |
| `-5000` | 5000 | deuda min: 5000 |
| `u-5000` | 5000 | deuda min: 5000 |
| `1e9` | 19 | deuda min: 19 |
| `1e400` | 1400 | deuda min: 1400 |
| `Infinity` | 0 | deuda min: 0 |
| `NaN` | 0 | deuda min: 0 |
| `0x1F` | 1 | deuda min: 1 |
| `30nueves` | 1e+30 | deuda min: 1e+30; budget=1018600 |
| `400dig` | 0 | deuda min: 0 |
| `308nueves` | 1e+308 | deuda min: 1e+308; budget=1018600 |
| `1.000.000` | 1000000 | deuda min: 1000000; budget=1018600 |
| `1,000,000` | 1000000 | deuda min: 1000000; budget=1018600 |
| `1.000,50` | 1000.5 | deuda min: 1000.5 |
| `1,000.50` | 1000.5 | deuda min: 1000.5 |
| `1 000 000` | 1000000 | deuda min: 1000000; budget=1018600 |
| `1'000.000` | 1000 | deuda min: 1000 |
| `₡150.000` | 150000 | deuda min: 150000; budget=530000 |
| `¢150.000` | 150 | deuda min: 150 |
| `CRC 150.000` | 150 | deuda min: 150 |
| `150.000 colones` | 150 | deuda min: 150 |
| `$20` | 20 | deuda min: 20 |
| `20 dólares` | 20 | deuda min: 20 |
| `arabe` | 0 | deuda min: 0 |
| `ancho` | 0 | deuda min: 0 |
| `½` | 0 | deuda min: 0 |
| `²` | 0 | deuda min: 0 |
| `💸` | 0 | deuda min: 0 |
| `🔥100` | 100 | deuda min: 100 |
| `<b>1</b>` | 1 | deuda min: 1 |
| `img` | 1 | deuda min: 1 |
| `'` | 0 | deuda min: 0 |
| `"` | 0 | deuda min: 0 |
| `salto` | 150000 | deuda min: 150000; budget=530000 |
| `tab` | 150000 | deuda min: 150000; budget=530000 |
| `nul` | 150 | deuda min: 150 |
| `rlo` | 150 | deuda min: 150 |
| `0,01` | 0.01 | deuda min: 0.01 |
| `0.0000001` | 1e-07 | deuda min: 1e-07 |

#### Cambiar · Día de pago

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | deuda due: 1 |
| `12abc` | 12 | deuda due: 12 |
| `abc12` | 12 | deuda due: 12 |
| `1a2b3` | 123 | deuda due: 31 |
| `uno mil` | 0 | deuda due: 1 |
| `vacio` | 0 | deuda due: 1 |
| `espacios` | 0 | deuda due: 1 |
| `0` | 0 | deuda due: 1 |
| `-5000` | 5000 | deuda due: 31 |
| `u-5000` | 5000 | deuda due: 31 |
| `1e9` | 19 | deuda due: 19 |
| `1e400` | 1400 | deuda due: 31 |
| `Infinity` | 0 | deuda due: 1 |
| `NaN` | 0 | deuda due: 1 |
| `0x1F` | 1 | deuda due: 1 |
| `30nueves` | 1e+30 | deuda due: 31 |
| `400dig` | 0 | deuda due: 1 |
| `308nueves` | 1e+308 | deuda due: 31 |
| `1.000.000` | 1000000 | deuda due: 31 |
| `1,000,000` | 1000000 | deuda due: 31 |
| `1.000,50` | 1000.5 | deuda due: 31 |
| `1,000.50` | 1000.5 | deuda due: 31 |
| `1 000 000` | 1000000 | deuda due: 31 |
| `1'000.000` | 1000 | deuda due: 31 |
| `₡150.000` | 150000 | deuda due: 31 |
| `¢150.000` | 150 | deuda due: 31 |
| `CRC 150.000` | 150 | deuda due: 31 |
| `150.000 colones` | 150 | deuda due: 31 |
| `$20` | 20 | deuda due: 20 |
| `20 dólares` | 20 | deuda due: 20 |
| `arabe` | 0 | deuda due: 1 |
| `ancho` | 0 | deuda due: 1 |
| `½` | 0 | deuda due: 1 |
| `²` | 0 | deuda due: 1 |
| `💸` | 0 | deuda due: 1 |
| `🔥100` | 100 | deuda due: 31 |
| `<b>1</b>` | 1 | deuda due: 1 |
| `img` | 1 | deuda due: 1 |
| `'` | 0 | deuda due: 1 |
| `"` | 0 | deuda due: 1 |
| `salto` | 150000 | deuda due: 31 |
| `tab` | 150000 | deuda due: 31 |
| `nul` | 150 | deuda due: 31 |
| `rlo` | 150 | deuda due: 31 |
| `0,01` | 0.01 | deuda due: 1 |
| `0.0000001` | 1e-07 | deuda due: 1 |
| `d0` | 0 | deuda due: 1 |
| `d32` | 32 | deuda due: 31 |
| `d15.5` | 15.5 | deuda due: 16 |
| `d-1` | 1 | deuda due: 1 |
| `da` | 0 | deuda due: 1 |

#### Cambiar · Póliza (Carro)

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | deuda ins: 0 |
| `12abc` | 12 | deuda ins: 12 |
| `abc12` | 12 | deuda ins: 12 |
| `1a2b3` | 123 | deuda ins: 123 |
| `uno mil` | 0 | deuda ins: 0 |
| `vacio` | 0 | deuda ins: 0 |
| `espacios` | 0 | deuda ins: 0 |
| `0` | 0 | deuda ins: 0 |
| `-5000` | 5000 | deuda ins: 5000 |
| `u-5000` | 5000 | deuda ins: 5000 |
| `1e9` | 19 | deuda ins: 19 |
| `1e400` | 1400 | deuda ins: 1400 |
| `Infinity` | 0 | deuda ins: 0 |
| `NaN` | 0 | deuda ins: 0 |
| `0x1F` | 1 | deuda ins: 1 |
| `30nueves` | 1e+30 | deuda ins: 215000 |
| `400dig` | 0 | deuda ins: 0 |
| `308nueves` | 1e+308 | deuda ins: 215000 |
| `1.000.000` | 1000000 | deuda ins: 215000 |
| `1,000,000` | 1000000 | deuda ins: 215000 |
| `1.000,50` | 1000.5 | deuda ins: 1000.5 |
| `1,000.50` | 1000.5 | deuda ins: 1000.5 |
| `1 000 000` | 1000000 | deuda ins: 215000 |
| `1'000.000` | 1000 | deuda ins: 1000 |
| `₡150.000` | 150000 | deuda ins: 150000 |
| `¢150.000` | 150 | deuda ins: 150 |
| `CRC 150.000` | 150 | deuda ins: 150 |
| `150.000 colones` | 150 | deuda ins: 150 |
| `$20` | 20 | deuda ins: 20 |
| `20 dólares` | 20 | deuda ins: 20 |
| `arabe` | 0 | deuda ins: 0 |
| `ancho` | 0 | deuda ins: 0 |
| `½` | 0 | deuda ins: 0 |
| `²` | 0 | deuda ins: 0 |
| `💸` | 0 | deuda ins: 0 |
| `🔥100` | 100 | deuda ins: 100 |
| `<b>1</b>` | 1 | deuda ins: 1 |
| `img` | 1 | deuda ins: 1 |
| `'` | 0 | deuda ins: 0 |
| `"` | 0 | deuda ins: 0 |
| `salto` | 150000 | deuda ins: 150000 |
| `tab` | 150000 | deuda ins: 150000 |
| `nul` | 150 | deuda ins: 150 |
| `rlo` | 150 | deuda ins: 150 |
| `0,01` | 0.01 | deuda ins: 0.01 |
| `0.0000001` | 1e-07 | deuda ins: 1e-07 |

#### Nueva deuda · Nombre

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3 |
| `12abc` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `abc12` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `1a2b3` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `uno mil` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=7 |
| `vacio` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=11 |
| `espacios` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=11 |
| `0` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=1 |
| `-5000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `u-5000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `1e9` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3 |
| `1e400` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `Infinity` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8; {"today": [["Infinity"], 390], "debts": [["Infinity"], 390], "savings": [["Infinity"], 390]} |
| `NaN` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3; {"today": [["NaN"], 390], "debts": [["NaN"], 390], "savings": [["NaN"], 390]} |
| `0x1F` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=4 |
| `30nueves` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=30 |
| `400dig` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=400 |
| `308nueves` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=308 |
| `1.000.000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=9 |
| `1,000,000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=9 |
| `1.000,50` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8 |
| `1,000.50` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8 |
| `1 000 000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=9 |
| `1'000.000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=9 |
| `₡150.000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8 |
| `¢150.000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8 |
| `CRC 150.000` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=11 |
| `150.000 colones` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=15 |
| `$20` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3 |
| `20 dólares` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=10 |
| `arabe` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3 |
| `ancho` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=3 |
| `½` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=1 |
| `²` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=1 |
| `💸` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=2 |
| `🔥100` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5 |
| `<b>1</b>` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=8 |
| `img` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=30 |
| `'` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=1 |
| `"` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=1 |
| `salto` | None | fill: nueva bal=500000 apr=30 min=25000 due=10 nl=7 · type: nueva bal=500000 apr=30 min=25000 due=10 nl=6 · paste: nueva bal=500000 apr=30 min=25000 due=10 nl=7 |
| `tab` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=7 |
| `nul` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=4 |
| `rlo` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=4 |
| `0,01` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=4 |
| `0.0000001` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=9 |
| `largo` | None | nueva bal=500000 apr=30 min=25000 due=10 nl=5000 |

#### Nueva deuda · Saldo

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `12abc` | 12 | nueva bal=12 apr=30 min=25000 due=10 nl=7 |
| `abc12` | 12 | nueva bal=12 apr=30 min=25000 due=10 nl=7 |
| `1a2b3` | 123 | nueva bal=123 apr=30 min=25000 due=10 nl=7 |
| `uno mil` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `vacio` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `espacios` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `0` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `-5000` | 5000 | nueva bal=5000 apr=30 min=25000 due=10 nl=7 |
| `u-5000` | 5000 | nueva bal=5000 apr=30 min=25000 due=10 nl=7 |
| `1e9` | 19 | nueva bal=19 apr=30 min=25000 due=10 nl=7 |
| `1e400` | 1400 | nueva bal=1400 apr=30 min=25000 due=10 nl=7 |
| `Infinity` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `NaN` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `0x1F` | 1 | nueva bal=1 apr=30 min=25000 due=10 nl=7 |
| `30nueves` | 1e+30 | nueva bal=1e+30 apr=30 min=25000 due=10 nl=7; {"today": [[], 581], "debts": [[], 662]} |
| `400dig` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `308nueves` | 1e+308 | nueva bal=1e+308 apr=30 min=25000 due=10 nl=7; {"today": [[], 5955], "debts": [["∞"], 6028]} |
| `1.000.000` | 1000000 | nueva bal=1000000 apr=30 min=25000 due=10 nl=7 |
| `1,000,000` | 1000000 | nueva bal=1000000 apr=30 min=25000 due=10 nl=7 |
| `1.000,50` | 1000.5 | nueva bal=1000.5 apr=30 min=25000 due=10 nl=7 |
| `1,000.50` | 1000.5 | nueva bal=1000.5 apr=30 min=25000 due=10 nl=7 |
| `1 000 000` | 1000000 | nueva bal=1000000 apr=30 min=25000 due=10 nl=7 |
| `1'000.000` | 1000 | nueva bal=1000 apr=30 min=25000 due=10 nl=7 |
| `₡150.000` | 150000 | nueva bal=150000 apr=30 min=25000 due=10 nl=7 |
| `¢150.000` | 150 | nueva bal=150 apr=30 min=25000 due=10 nl=7 |
| `CRC 150.000` | 150 | nueva bal=150 apr=30 min=25000 due=10 nl=7 |
| `150.000 colones` | 150 | nueva bal=150 apr=30 min=25000 due=10 nl=7 |
| `$20` | 20 | nueva bal=20 apr=30 min=25000 due=10 nl=7 |
| `20 dólares` | 20 | nueva bal=20 apr=30 min=25000 due=10 nl=7 |
| `arabe` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `ancho` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `½` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `²` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `💸` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `🔥100` | 100 | nueva bal=100 apr=30 min=25000 due=10 nl=7 |
| `<b>1</b>` | 1 | nueva bal=1 apr=30 min=25000 due=10 nl=7 |
| `img` | 1 | nueva bal=1 apr=30 min=25000 due=10 nl=7 |
| `'` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `"` | 0 | nueva bal=0 apr=30 min=25000 due=10 nl=7 |
| `salto` | 150000 | nueva bal=150000 apr=30 min=25000 due=10 nl=7 |
| `tab` | 150000 | nueva bal=150000 apr=30 min=25000 due=10 nl=7 |
| `nul` | 150 | nueva bal=150 apr=30 min=25000 due=10 nl=7 |
| `rlo` | 150 | nueva bal=150 apr=30 min=25000 due=10 nl=7 |
| `0,01` | 0.01 | nueva bal=0.01 apr=30 min=25000 due=10 nl=7 |
| `0.0000001` | 1e-07 | nueva bal=1e-07 apr=30 min=25000 due=10 nl=7 |

#### Nueva deuda · Tasa

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `12abc` | 12 | nueva bal=500000 apr=12 min=25000 due=10 nl=7 |
| `abc12` | 12 | nueva bal=500000 apr=12 min=25000 due=10 nl=7 |
| `1a2b3` | 123 | nueva bal=500000 apr=123 min=25000 due=10 nl=7 |
| `uno mil` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `vacio` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `espacios` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `0` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `-5000` | 5000 | nueva bal=500000 apr=5000 min=25000 due=10 nl=7 |
| `u-5000` | 5000 | nueva bal=500000 apr=5000 min=25000 due=10 nl=7 |
| `1e9` | 19 | nueva bal=500000 apr=19 min=25000 due=10 nl=7 |
| `1e400` | 1400 | nueva bal=500000 apr=1400 min=25000 due=10 nl=7 |
| `Infinity` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `NaN` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `0x1F` | 1 | nueva bal=500000 apr=1 min=25000 due=10 nl=7 |
| `30nueves` | 1e+30 | nueva bal=500000 apr=1e+30 min=25000 due=10 nl=7 |
| `400dig` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `308nueves` | 1e+308 | nueva bal=500000 apr=1e+308 min=25000 due=10 nl=7; {"debts": [["∞"], 390]} |
| `1.000.000` | 1000000 | nueva bal=500000 apr=1000000 min=25000 due=10 nl=7 |
| `1,000,000` | 1000000 | nueva bal=500000 apr=1000000 min=25000 due=10 nl=7 |
| `1.000,50` | 1000.5 | nueva bal=500000 apr=1000.5 min=25000 due=10 nl=7 |
| `1,000.50` | 1000.5 | nueva bal=500000 apr=1000.5 min=25000 due=10 nl=7 |
| `1 000 000` | 1000000 | nueva bal=500000 apr=1000000 min=25000 due=10 nl=7 |
| `1'000.000` | 1000 | nueva bal=500000 apr=1000 min=25000 due=10 nl=7 |
| `₡150.000` | 150000 | nueva bal=500000 apr=150000 min=25000 due=10 nl=7 |
| `¢150.000` | 150 | nueva bal=500000 apr=150 min=25000 due=10 nl=7 |
| `CRC 150.000` | 150 | nueva bal=500000 apr=150 min=25000 due=10 nl=7 |
| `150.000 colones` | 150 | nueva bal=500000 apr=150 min=25000 due=10 nl=7 |
| `$20` | 20 | nueva bal=500000 apr=20 min=25000 due=10 nl=7 |
| `20 dólares` | 20 | nueva bal=500000 apr=20 min=25000 due=10 nl=7 |
| `arabe` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `ancho` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `½` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `²` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `💸` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `🔥100` | 100 | nueva bal=500000 apr=100 min=25000 due=10 nl=7 |
| `<b>1</b>` | 1 | nueva bal=500000 apr=1 min=25000 due=10 nl=7 |
| `img` | 1 | nueva bal=500000 apr=1 min=25000 due=10 nl=7 |
| `'` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `"` | 0 | nueva bal=500000 apr=0 min=25000 due=10 nl=7 |
| `salto` | 150000 | nueva bal=500000 apr=150000 min=25000 due=10 nl=7 |
| `tab` | 150000 | nueva bal=500000 apr=150000 min=25000 due=10 nl=7 |
| `nul` | 150 | nueva bal=500000 apr=150 min=25000 due=10 nl=7 |
| `rlo` | 150 | nueva bal=500000 apr=150 min=25000 due=10 nl=7 |
| `0,01` | 0.01 | nueva bal=500000 apr=0.01 min=25000 due=10 nl=7 |
| `0.0000001` | 1e-07 | nueva bal=500000 apr=1e-07 min=25000 due=10 nl=7 |

#### Nueva deuda · Mínimo

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `12abc` | 12 | nueva bal=500000 apr=30 min=12 due=10 nl=7 |
| `abc12` | 12 | nueva bal=500000 apr=30 min=12 due=10 nl=7 |
| `1a2b3` | 123 | nueva bal=500000 apr=30 min=123 due=10 nl=7 |
| `uno mil` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `vacio` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `espacios` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `0` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `-5000` | 5000 | nueva bal=500000 apr=30 min=5000 due=10 nl=7 |
| `u-5000` | 5000 | nueva bal=500000 apr=30 min=5000 due=10 nl=7 |
| `1e9` | 19 | nueva bal=500000 apr=30 min=19 due=10 nl=7 |
| `1e400` | 1400 | nueva bal=500000 apr=30 min=1400 due=10 nl=7 |
| `Infinity` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `NaN` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `0x1F` | 1 | nueva bal=500000 apr=30 min=1 due=10 nl=7 |
| `30nueves` | 1e+30 | nueva bal=500000 apr=30 min=1e+30 due=10 nl=7; budget=948000 |
| `400dig` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `308nueves` | 1e+308 | nueva bal=500000 apr=30 min=1e+308 due=10 nl=7; budget=948000 |
| `1.000.000` | 1000000 | nueva bal=500000 apr=30 min=1000000 due=10 nl=7; budget=948000 |
| `1,000,000` | 1000000 | nueva bal=500000 apr=30 min=1000000 due=10 nl=7; budget=948000 |
| `1.000,50` | 1000.5 | nueva bal=500000 apr=30 min=1000.5 due=10 nl=7 |
| `1,000.50` | 1000.5 | nueva bal=500000 apr=30 min=1000.5 due=10 nl=7 |
| `1 000 000` | 1000000 | nueva bal=500000 apr=30 min=1000000 due=10 nl=7; budget=948000 |
| `1'000.000` | 1000 | nueva bal=500000 apr=30 min=1000 due=10 nl=7 |
| `₡150.000` | 150000 | nueva bal=500000 apr=30 min=150000 due=10 nl=7; budget=585500 |
| `¢150.000` | 150 | nueva bal=500000 apr=30 min=150 due=10 nl=7 |
| `CRC 150.000` | 150 | nueva bal=500000 apr=30 min=150 due=10 nl=7 |
| `150.000 colones` | 150 | nueva bal=500000 apr=30 min=150 due=10 nl=7 |
| `$20` | 20 | nueva bal=500000 apr=30 min=20 due=10 nl=7 |
| `20 dólares` | 20 | nueva bal=500000 apr=30 min=20 due=10 nl=7 |
| `arabe` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `ancho` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `½` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `²` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `💸` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `🔥100` | 100 | nueva bal=500000 apr=30 min=100 due=10 nl=7 |
| `<b>1</b>` | 1 | nueva bal=500000 apr=30 min=1 due=10 nl=7 |
| `img` | 1 | nueva bal=500000 apr=30 min=1 due=10 nl=7 |
| `'` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `"` | 0 | nueva bal=500000 apr=30 min=0 due=10 nl=7 |
| `salto` | 150000 | nueva bal=500000 apr=30 min=150000 due=10 nl=7; budget=585500 |
| `tab` | 150000 | nueva bal=500000 apr=30 min=150000 due=10 nl=7; budget=585500 |
| `nul` | 150 | nueva bal=500000 apr=30 min=150 due=10 nl=7 |
| `rlo` | 150 | nueva bal=500000 apr=30 min=150 due=10 nl=7 |
| `0,01` | 0.01 | nueva bal=500000 apr=30 min=0.01 due=10 nl=7 |
| `0.0000001` | 1e-07 | nueva bal=500000 apr=30 min=1e-07 due=10 nl=7 |

#### Nueva deuda · Día

| carga | num() | resultado (fill · type · paste) |
|---|---|---|
| `abc` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `12abc` | 12 | nueva bal=500000 apr=30 min=25000 due=12 nl=7 |
| `abc12` | 12 | nueva bal=500000 apr=30 min=25000 due=12 nl=7 |
| `1a2b3` | 123 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `uno mil` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `vacio` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `espacios` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `0` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `-5000` | 5000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `u-5000` | 5000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1e9` | 19 | nueva bal=500000 apr=30 min=25000 due=19 nl=7 |
| `1e400` | 1400 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `Infinity` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `NaN` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `0x1F` | 1 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `30nueves` | 1e+30 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `400dig` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `308nueves` | 1e+308 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1.000.000` | 1000000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1,000,000` | 1000000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1.000,50` | 1000.5 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1,000.50` | 1000.5 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1 000 000` | 1000000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `1'000.000` | 1000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `₡150.000` | 150000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `¢150.000` | 150 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `CRC 150.000` | 150 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `150.000 colones` | 150 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `$20` | 20 | nueva bal=500000 apr=30 min=25000 due=20 nl=7 |
| `20 dólares` | 20 | nueva bal=500000 apr=30 min=25000 due=20 nl=7 |
| `arabe` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `ancho` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `½` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `²` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `💸` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `🔥100` | 100 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `<b>1</b>` | 1 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `img` | 1 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `'` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `"` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `salto` | 150000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `tab` | 150000 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `nul` | 150 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `rlo` | 150 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `0,01` | 0.01 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `0.0000001` | 1e-07 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `d0` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `d32` | 32 | nueva bal=500000 apr=30 min=25000 due=31 nl=7 |
| `d15.5` | 15.5 | nueva bal=500000 apr=30 min=25000 due=16 nl=7 |
| `d-1` | 1 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
| `da` | 0 | nueva bal=500000 apr=30 min=25000 due=1 nl=7 |
## Cómo llegué aquí
- Leí R8.md, R3.md y el informe de g1 para no repetir. Después leí `num`, `field`, `shPay`/`payConfirm`, `shExtra`/`extraConfirm`, `shDebt`/`debtSave`, `okDate`, `undo-pay`, `ACH` y `okShared`, en un volcado sin la línea WEBP.
- Probé las 47 cargas (más 5 de día y 5000 letras en el nombre) en 15 campos, con tres formas de escribir: unas 2.100 corridas. Después de cada una revisé la pantalla (NaN, Infinity, ∞, null, `[object`, ancho) en Hoy, Deudas, Progreso y Tu plata, el estado, `localStorage`, los stickers y la consola. Lo que salió raro lo repetí en recorridos enteros por la interfaz (Hoy → «Ya pagué», Deudas → hoja → «Cambiar»), con recarga y a 320 px.
- Para la matriz abrí las hojas llamando `shPay`/`shExtra`/`shDebt` por JS (es lo mismo que hace el botón). A1, A2 y A3 los repetí tocando los botones reales.
- Pesé más lo que cambia números o logros sin avisar y lo que no se puede deshacer (regla 10 y §6h). Por eso A1 es alta: la reproduje entera y termina en una deuda perdida.
- Dudas: A1 necesita un número de más de 300 cifras. Es raro a mano, pero posible pegando. La gravedad viene de que Deshacer no lo repara, no de lo probable que sea. En A2 no sé si Wilmer quiere que un pago parcial marque «pagado ✓» (hoy cualquier pago lo hace); lo marco porque el caso extremo es ₡0. La subida real al respaldo no la probé: solo que `okShared` acepta el `null`.
- Sesgo posible: Chromium no es Safari. El campo de fecha de iPhone es una rueda, así que lo de tipear fechas (A4, segunda parte) puede no pasar allá. No abrí ningún .xlsx ni imprimí la línea WEBP.
