
### g8-contagio-A1 · alta · CONFIRMADO — Un salario mal escrito regala los 5 stickers de horas, para siempre
- **Campo:** Ajustes → «Salario» (`sSal`); también «Horas al mes» (`sHrs`).
- **Carga:** `¢450.000`, `450 mil`, `CRC 150.000`, `150.000 colones`, `$20`, `-5000`, `12abc`, `0,01`, `🔥100`… (26 de 47 cargas en `sSal`; 15 en `sHrs`, por ejemplo `1.000.000` o `₡150.000` como horas).
- **Qué pasa (t11_sal.py, t1_contagio.py, capturas `t11_hoy_*.png`, `t11_prog_*.png`, 390 y 320 px):** con los datos de ejemplo, escribir `¢450.000` en el salario → `S.salary = 450`. Hoy dice «6,235,689 h» y «₡16,220,000 · a ₡3 la hora», y sale el aviso «Logro nuevo: Un mes de tu vida». `S.earned` gana `h173, h346, h519, h1038, h2076` (un mes, dos, tres, medio año y un año de vida de vuelta) sin anotar ningún pago. Al corregir el salario a 1.450.000 y recargar: las horas vuelven a 58, **pero los 5 stickers se quedan** en el álbum.
- **Por qué:** `hoursHome` usa el salario de hoy para todos los pagos viejos (`hourly` 1164, `hoursFloor` 1175). `checkAchievements` (1776) guarda lo ganado y `achievements` (1763) dice que lo ganado no se pierde. «Deshacer» tampoco sirve: el sticker no lo trajo un pago (`markGave` solo anota lo de un pago).
- **Arreglo propuesto:** en `settings-save`, rechazar un salario que `num()` no entendió o que es absurdo (sugiero < ₡10.000) y horas fuera de 1–744, con mensaje en la hoja (reusar el error de la bienvenida). Aparte (decisión de Wilmer): que los stickers de horas solo se ganen al anotar un pago, no al cambiar el salario.

### g8-contagio-A2 · media · CONFIRMADO — Lo básico mal escrito regala «Tres meses de colchón»
- **Campo:** Tu plata → «Lo básico» (`eEss`) y Ajustes → «Lo básico» (`sEss`).
- **Carga:** 26 de 47 en cada campo: `¢350.000` (→350), `350 mil`, `CRC 150.000`, `$20`, `1.000,50`, `12abc`, `-5000`, `0,01`…
- **Qué pasa (t10_ess.py, `t10_tuplata_390.png`, `t10_tuplata_320.png`):** `¢350.000` → `S.essentials = 350`. Tu plata dice «Lo básico ₡350» y «5142.8 meses de gastos básicos»; sale «Logro nuevo: Tres meses de colchón» (`fund3`). Al corregir a 800.000 y recargar, `fundMonths() = 2.25` pero `fund3` sigue ganado.
- **Por qué:** `ess-save` (1995) y `settings-save` (2039) guardan lo que dé `num()`, sin revisar. `fundMonths` (1738) = ahorro ÷ lo básico.
- **Arreglo propuesto:** validar lo básico igual que A1 (texto que `num()` entienda y un mínimo razonable), con mensaje.

### g8-contagio-A3 · media · CONFIRMADO — Esos stickers regalados y los montos mal leídos pasan al otro teléfono
- **Campo:** respaldo (Ajustes → «Respaldo y otros teléfonos»), dos contextos de Playwright con `servidor/local.mjs`.
- **Carga:** en A, salario `¢450.000` y lo básico `¢350.000`.
- **Qué pasa (t4_respaldo.py, t4.json, `t4_B_progreso.png`):** B ya estaba conectado. Después de `syncNow` en los dos, B tiene `salary: 450`, `essentials: 350` y los mismos 6 stickers nuevos (`fund3, h173…h2076`). A corrige el salario y vuelve a respaldar: el salario vuelve en los dos, **los stickers se quedan en los dos**. `okShared` los acepta porque son números finitos.
- **Por qué:** `earned` está en `SH_KEYS` (1885), y la fusión de listas junta lo ganado.
- **Arreglo propuesto:** el mismo de A1 y A2 (que no entre la basura). Si Wilmer quiere, además: que cada teléfono recalcule sus stickers en vez de recibirlos.

### g8-contagio-A4 · baja · CONFIRMADO — Montos de 307 dígitos o más se vuelven «∞» y al recargar se pierden
- **Campos:** saldo (`dBal`) + un pago; «Agregar al ahorro» (`fAmt`) dos veces; monto pagado (`pTotal`).
- **Carga:** `9` repetido 308 veces (también pasa desde ~307 dígitos).
- **Qué pasa (t3_motor.py, t3_390.json, t3_320.json, `t3_saldo308_pago_390.png`):**
  - Saldo de 308 nueves + «Ya pagué» ₡100.000 → el saldo queda `Infinity`. Hoy: «∞ h», «₡∞ · a ₡8,382 la hora»; Deudas: «DEBÉS EN TOTAL ₡∞ … Son ∞ horas»; Progreso: «₡574,000 pagados de ₡∞ · 0% del camino». En localStorage queda `"balance": null`. **Al recargar, el Carro cuenta como pagado**: total ₡7,020,000 y «Logro nuevo: Una deuda menos». Por el respaldo, B recibe `balance: null` y también gana `debt1` (t4.json `B_inf`).
  - Ahorro: dos veces 308 nueves → «₡∞» y «Infinity meses de gastos básicos» (el texto «Infinity» en pantalla), `fund3` ganado; guardado `null`, al recargar el ahorro vale ₡0.
  - Pago de 308 nueves: `interest: Infinity` → `null` guardado; el CSV trae «Infinity».
- **Sin cuelgue:** `simulate` tarda 0–2 ms incluso con saldo 1e308, tasa `1000000000` o tasa de 308 dígitos (el lazo corta a los 1.200 meses o antes). Ninguna hoja pasa de 35 ms.
- **Por qué:** `num()` solo revisa `isFinite` al leer; `cents` (1188) multiplica por 100 y desborda desde ~1,8e306; `JSON.stringify(Infinity)` guarda `null`.
- **Arreglo propuesto:** un tope en `num()` (junto con R8-10, por ejemplo < 10¹²). Nadie escribe 307 dígitos a propósito; por eso es baja.

### g8-contagio-A5 · baja · CONFIRMADO — Horas al mes o ahorro al mes extremos ponen «∞», «Infinity» y «undefined NaN» en pantalla
- **Campos:** Ajustes → «Horas al mes» (`sHrs`), «Ahorro al mes» (`sFund`), «Lo básico» (`sEss`/`eEss`).
- **Carga y resultado (t1_*.json, t3_*.json):**
  - `sHrs` = 308 nueves → Hoy «∞ h», «a ₡0 la hora»; Deudas «Son ∞ horas de tu trabajo»; hojas «∞ h de trabajo».
  - `sSal` = `0,01` y `sHrs` = 308 nueves → además el CSV trae «Infinity» en la columna de horas y ¿Y si…? dice «(∞ horas)».
  - `sFund` = `0,01`, o lo básico = 30 nueves → Tu plata: «Guardando ₡0 al mes, llegás en undefined NaN.» (la fecha pasa del año 275760, 1401).
  - `sSal` = 308 nueves y `sHrs` = `0,01` → «a ₡∞ la hora».
- **Arreglo propuesto:** rangos en Ajustes (horas 1–744, salario y ahorro con tope) y, en 1401, no mostrar la fecha si `n` es enorme.

### g8-contagio-A6 · baja · CONFIRMADO — Un nombre enorme pegado deja de guardar todo, o traba el respaldo para siempre
- **Campos:** nombre de deuda (`dName`) y de gasto del año (`yName`): **sin `maxlength`** (el tuyo sí tiene 30).
- **Carga:** pegar texto muy largo. Con 5.000 letras no pasa nada malo (no se sale de pantalla a 390 ni 320; .ics dobla bien las líneas a 73 bytes).
- **Qué pasa:**
  - **6.000.000 de letras** (t8_cuota.py): la deuda muestra el nombre, pero en localStorage sigue el viejo. Después, «Ya pagué» dice «Pago registrado. 9 horas a casa.»; al recargar el pago **no está** (5 pagos en vez de 6). Todo lo que se hace después se pierde sin aviso. (Es R3-01; lo nuevo es que se llega desde un campo.)
  - **900.000 letras con el respaldo encendido** (t9_respaldo_grande.py, `t9_A_ajustes.png`): el servidor responde 400 (el paquete pasa de 1 MB, `servidor/boveda.mjs:5`). Ajustes dice «No se pudo respaldar. Se intenta de nuevo solo.» y se reintenta para siempre; B no recibe el pago nuevo (5 pagos en B, 6 en A).
- **Arreglo propuesto:** `maxlength` (por ejemplo 40) en `dName`, `yName` y `wName`, y `.slice(0,40)` al guardar, como `sName`.

### g8-contagio-A7 · baja · CONFIRMADO — Un nombre con llaves se cambia por números en las frases
- **Campo:** nombre de deuda (`dName`), también gasto del año y tu nombre.
- **Carga:** `Tarjeta {hours} {amount} {rest}`; `Tarjeta 1 horas`.
- **Qué pasa (t6_llaves.py, `t6_pay.png`, `t6_extra.png`):** en «Ya pagué» la vista previa dice «Bajan ₡100,000 de Tarjeta **12** {amount} {rest}. Eso son 12 horas a casa.». En «Me cayó plata extra»: «Tarjeta {hours} {amount} **₡99,379,999** debe ₡620,000…». El nombre `Tarjeta 1 horas` sale como «Pagar Tarjeta 1 hora» en el .ics.
- **Por qué:** `t()` (1088-1089) reemplaza las llaves una tras otra, así que reemplaza también las que vienen dentro del nombre; después `plural()` corrige «1 horas» dentro del nombre.
- **Arreglo propuesto:** reemplazar todo de una vez: `s=s.replace(/\{(\w+)\}/g,(m,k)=>k in v?v[k]:m)` (sin lookbehind), y aplicar `plural()` antes de meter los valores. No cambia ningún texto.

### g8-contagio-A8 · baja · CONFIRMADO lo que sale; PLAUSIBLE el daño — Caracteres de control del nombre van crudos al .ics y al CSV
- **Campo:** nombre de deuda (`dName`).
- **Carga:** `Tarjeta\u0000BAC` (NUL) y `‮CAB atejraT` (RLO, invierte el texto).
- **Qué pasa (t5_textos.py, t5_390.json):** el nombre se guarda tal cual, y el `SUMMARY:` del .ics y la fila del CSV los llevan. `icsEsc` (1697) solo escapa `\`, saltos, `;` y `,`. En la app el RLO muestra el nombre al revés (como se espera de ese carácter). No probé qué hace el Calendario de iPhone con un NUL; puede cortar el evento o rechazar el archivo. Por eso lo marco PLAUSIBLE.
- **Arreglo propuesto:** quitar `[\u0000-\u001f‪-‮⁦-⁩]` del nombre al guardarlo (y en `icsEsc`/`csv`).

## Qué probé y no rompió
- **Pantallas en blanco por la interfaz:** ninguna. En 987 casos (21 campos × 47 cargas, t1_contagio.py) no hubo errores de consola ni `pageerror`, no se ejecutó ningún `alert` y todo cargó bien al recargar. Con el respaldo, el único error de consola es el 404 esperado del primer respaldo.
- **XSS:** `<b>1</b>` y `"><img src=x onerror=alert(1)>` en todos los campos: en los de monto quedan en 1; en los de texto se ven escapados. 0 alertas.
- **El respaldo recibe basura:** todo lo que se puede guardar desde la interfaz pasa `okShared` (987/987). Lo que llega mal son números válidos pero equivocados (A3) o `null` (A4).
- **localStorage directo** (t2_inyectar.py, 24 campos × 15 valores = 360): cadenas, `1e400` (= Infinity al leer), `-1e400`, `null`, `[]`, `{}` y `true` no dejan la pantalla en blanco, salvo dos formas que ya son R3-03: `payments[].date` que no es texto («p.date.startsWith is not a function») y `earned` que no es lista («e.includes is not a function»). Ninguna de las dos pasa `okShared`, así que no llega por el respaldo. **«Borrar todo» siempre dejó volver a la bienvenida** (360/360; un caso falló una vez por tiempo, `hours: 0`, y al repetirlo aparte, t7_horas0.py, funcionó).
- **Motor:** no se cuelga con saldo de 400 dígitos (queda en 0, R8-02), 1e308 ni tasa 1e9 o 1e308 (0–2 ms). Con tasa 1e308 el aviso dice «(unos ₡∞)».
- **Día de pago y fechas:** `0`, `32`, `15.5`, `-1`, `a` en `sPay`/`dDue` quedan entre 1 y 31 (R8-05 para 15,5). Fechas rotas en `pDate`/`xDate` caen a hoy (`okDate`).
- **Dígitos unicode** (`١٢٣`, `１２３`, `½`, `²`) y emoji solos: dan 0; en salario y horas se queda el valor anterior; en saldo es R8-02.

## Tabla campo × carga (t1_contagio.py, page.fill, 390 px; lo que rompió se repitió a 320 px con t3/t10/t11)
«→» es lo que quedó guardado. En las filas de pago, «no guarda» significa que el botón no hizo nada (R8-07).

