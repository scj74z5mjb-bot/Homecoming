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
