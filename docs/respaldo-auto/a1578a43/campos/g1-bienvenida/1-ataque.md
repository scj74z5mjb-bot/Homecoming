# g1-bienvenida · Ataque a los campos de la bienvenida y el onboarding (v7.49)

No toqué el repo. Scripts y capturas en esta carpeta (`t1_num.py`, `t2_fields.py`, `t3_e2e.py`, `t4_sync.py`, `t5_len.py`; resultados `fields_390.json`, `e2e_390.json`, `e2e_320.json`, `sync.json`). Chromium 1194, http.server local (puerto al azar), service worker bloqueado, localStorage vacío al empezar, reloj 2026-09-30.
Líneas = `app/index.html` **sin** la línea WEBP.

## Campos del grupo
| Campo | Pantalla | type / inputmode / pattern / maxlength | Lo lee |
|---|---|---|---|
| `#onbName` «Nombre o apodo» | «¿Cómo te gustaría que te llame?» | text (sin type) / — / — / **30** | `onbNext` (1271: `.trim().slice(0,30)`) y el `input` global (1985) |
| `#onbIn` paso 1 (deuda) | 1 de 3 | text / **numeric** / — / — | `num('onbIn')` (1529) en `onbNext`; exige `x>0` |
| `#onbIn` paso 2 (pago al mes) | 2 de 3 | igual | igual |
| `#onbIn` paso 3 (salario) | 3 de 3 | igual | igual + aviso único `ob_warn_low`/`ob_warn_pay` (`onbWarned`) |
| `#syIn` código | «Ya uso Homecoming en otro teléfono» (solo con http/https) | text / — / — / — | `syncJoin` (1970): `normKey` + `/^[0-9A-HJKMNP-TV-Z]*$/`, largo 10 o 32 |
| Día de pago | **no existe en el onboarding**: `onbFinish` (1272) fija `payday:30` | — | — |

## Hallazgos

### g1-bienvenida-A1 · media · CONFIRMADO — La deuda de la bienvenida acepta montos menores a ₡1 o más chicos que el pago del mes, y las pantallas se contradicen
- **Carga:** deuda `1,5` (alguien que piensa «1,5 millones»), `0,01`, `0.0000001`; pago `60.000`, salario `500.000`.
- **Qué pasa:** `num` da 1.5 (la regla de coma decimal de 1 o 2 cifras, correcta según el spec). `onbNext` solo pide `>0`. La revelación dice «0 h» y «₡2 · a ₡2,890 la hora»; Hoy: «Todas mis deudas · ₡2», «Este mes ya pagaste ₡0 de ₡2». Guardado: `balance:1.5, min:60000`. Con `0,01`: Deudas muestra la deuda en **₡0** con «mín. ₡10,000», y Tu plan dice «Pagás ₡10,000 al mes, **₡9,999 más que los mínimos**» y «queda en cero en 1 mes» (captura `E_centdebt_debts_320.png`). Con `0.0000001`, Hoy dice «Todo lo de este mes está pagado · ₡0 en total».
- **Por qué importa:** la matemática deja de cuadrar entre pantallas (mínimo ₡10,000 contra «₡9,999 más que los mínimos») y la persona arranca con una deuda falsa. Para el salario sí hay aviso (`ob_warn_low`); para la deuda no.
- **Dónde:** 1271 `onbNext` (solo `x>0`); 1272-1273 `onbFinish` (`min:onbData.pay` aunque sea mayor que el saldo).
- **Arreglo:** en el paso 3, si `onbData.debt<onbData.pay` (o `debt<1`), mostrar un aviso único como `ob_warn_pay`, que se acepta tocando otra vez. Texto nuevo → spec + I18N ES/EN y aprobación de Wilmer.

### g1-bienvenida-A2 · baja · CONFIRMADO — Sin tope, un monto absurdo muestra «∞» y rompe el ancho de la página (amplía R8-10)
- **Carga:** 308 nueves en la deuda con salario `1` (el aviso sale una vez y se acepta tocando otra vez); o 308 nueves en los tres campos; o 30 nueves en la deuda.
- **Qué pasa:** revelación y Hoy dicen «**∞ h**»; con los tres campos: «Todas mis deudas · **₡∞**», «Este mes ya pagaste ₡0 de ₡∞». En Deudas la página mide **6028 px** de ancho (`DIV.big`) a 390 y a 320 (captura `C_1e308_debts_390.png`). Con 30 nueves: 676–699 px de ancho en revelación, Hoy y Deudas. Se guarda (`balance:1e+308`) y sigue igual al recargar. Sin errores de consola.
- **Umbral:** la revelación se desborda a 320 px desde 18 cifras (`t5_len.py`); con montos reales no pasa. Por eso baja.
- **Dónde:** `num` (1529) no pone tope; `money`/`hrs` (1165-1166) formatean `Infinity` como «∞».
- **Arreglo:** el tope que decida Wilmer para R8-10, aplicado también en `onbNext`.

### g1-bienvenida-A3 · baja · CONFIRMADO — Un nombre con el carácter invisible U+202E pone al revés la frase de la revelación
- **Carga:** nombre `‮Ana` (pegado o escrito).
- **Qué pasa:** `esc()` no lo quita. La frase «Ana, tu saldo es información…» sale en espejo: «ut ed adan ecid oN .nóicamrofni se odlas ut ,anA…» (captura `H_rlo_reveal_390.png`, igual a 320). En Hoy, «Hola, anA». Se guarda así y sigue igual al recargar. `\u0000` también se guarda. No se ejecuta HTML: `<img src=x onerror=…>` sale como texto, sin diálogo.
- **Dónde:** 1271 (`onbNext`), 1985, 1269 y 1286 (se muestra).
- **Arreglo:** al guardar el nombre, quitar los caracteres de control y de dirección (`/[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]/g`, sin lookbehind), o envolverlo en `<bdi>`. Lo mismo en `sName` (Ajustes, 2039).

### Lo que ya se sabía y reapareció (no es nuevo)
- R8-01: `¢150.000`→150, `CRC 150.000`→150, `150.000 colones`→150, `1'000.000`→1000; además `12abc`→12, `1e9`→**19**, `1e400`→1400, `0x1F`→1, `🔥100`→100, `<b>1</b>`→1, `"><img…>`→1 se aceptan sin error. `1e9/1e5/5e5` terminó como deuda ₡19, pago ₡15, salario ₡55 (el aviso de salario bajo salió una vez y se aceptó).
- R8-06: `-5000` y `−5000` → 5000.
- R8-10: cifras enormes (ver A2).
- R3-06: el onboarding no se guarda; recargar vuelve al paso 0 (lo vi, no lo repito).

## Tabla campo × carga (390 px; `fill`, `keyboard.type` y pegar con Ctrl+V dieron lo mismo salvo donde se dice)
Deuda, pago y salario usan el mismo `#onbIn` y `num`: el resultado es igual en los tres (405 pruebas, 0 errores de consola). «Rechaza» = «Poné un monto mayor que cero.»

| Carga | Deuda / pago / salario | Nombre (`#onbName`) | Código (`#syIn`) |
|---|---|---|---|
| `abc`, `uno mil`, vacío, espacios, `0`, `Infinity`, `NaN`, `١٢٣`, `１２３`, `½`, `²`, `💸`, `'`, `"` | Rechaza | se guarda tal cual (vacío/espacios → sin nombre) | «Eso no parece un código ni una clave…» |
| `12abc`, `abc12` | 12 aceptado (R8-01) | tal cual | formato inválido |
| `1a2b3` | 123 | tal cual | formato inválido |
| `-5000`, `−5000` | 5000 (R8-06) | tal cual | formato inválido |
| `1e9` / `1e400` / `0x1F` | 19 / 1400 / 1 | tal cual | formato inválido |
| 30 nueves | 1e30: desborda (A2) | recortado a 30 | formato inválido |
| 400 dígitos | Rechaza (0, sin Infinity) | recortado a 30 | formato inválido |
| 308 nueves | 1e308: «∞ h», «₡∞» (A2) | — | — |
| `1.000.000`, `1,000,000`, `1 000 000` | 1000000 ✓ | tal cual | formato inválido |
| `1.000,50`, `1,000.50` | 1000.5 ✓ | tal cual | formato inválido |
| `1'000.000` | 1000 (R8-01) | tal cual | formato inválido |
| `₡150.000` | 150000 ✓ | tal cual | formato inválido |
| `¢150.000`, `CRC 150.000`, `150.000 colones` | 150 (R8-01) | tal cual | formato inválido |
| `$20`, `20 dólares` | 20 colones | tal cual | formato inválido |
| `🔥100` | 100 | tal cual | formato inválido |
| `<b>1</b>`, `"><img src=x onerror=alert(1)>` | 1 | texto escapado, sin diálogo ni error | formato inválido |
| `150\n000` | fill y pegar: 150000; teclear: el Enter avanza con 150 (normal) | el salto se quita | formato inválido |
| `150\t000` | 150000 | tal cual | formato inválido |
| `\u0000150`, `‮150` | 150 | se guarda con el carácter (A3) | formato inválido |
| `0.0000001`, `0,01`, `1,5` | 1e-7 / 0.01 / 1.5 aceptados (A1) | tal cual | formato inválido |
| 5000 letras | — | recortado a 30 (maxlength; fill y pegar igual) | formato inválido |
| `a`+15×`💸` | — | `a`+14 emoji (29 unidades, sin romper el emoji) | — |
| `ABCDEFGHJK`, minúsculas, ` ABCDE-FGHJK `, `OOOOOIIIII`, `ABCDE\nFGHJK` | — | — | se normaliza y consulta; «Ese código no existe o ya venció…» (un GET `/api/sync/p/<hash>`) |
| `ßßßßß` | — | — | pasa a «SSSSSSSSSS» y consulta (inofensivo) |
| 32 caracteres válidos | — | — | «No encontramos datos con esa clave…» |

Código: nada llega al servidor salvo el hash de un código con formato válido; los errores de consola son solo los 404 del servidor de prueba (no hay bóveda en http.server). No se guardó nada en localStorage.
Recargar: en todos los casos la app recarga en Hoy con lo guardado y sin errores de consola (solo el aviso de Playwright por el service worker bloqueado). No hubo NaN, `undefined`, «[object», pantallas en blanco ni logros ganados solos (`S.earned` vacío) en ningún caso.

## Cómo llegué aquí
- Leí CLAUDE.md, R8.md y R3.md y el código de `renderOnb`, `onbNext`, `onbFinish`, `num`, `syncJoin`, `normKey`, `okShared` y `t()`.
- Probé cada carga en los tres pasos con `fill`, `keyboard.type` y pegar de verdad (portapapeles + Ctrl+V); los recorridos completos (hasta Hoy, las 4 pestañas y recargar) solo con las cargas que podían romper algo, a 390 y lo que rompió también a 320.
- Supuse que `num` se va a arreglar por R8-01, así que no repetí sus casos como hallazgos; pesé más lo que hace que la matemática no cuadre (A1).
- Dudas: en A1 no sé cuánta gente escribe «1,5» pensando en millones; A2 y A3 piden cargas que alguien normal no escribe, por eso bajas. El campo de código lo probé sin la bóveda real (`servidor/local.mjs`): el filtro de formato corta antes, así que no creo que cambie nada.
- Sesgo posible: Chromium, no Safari; en iPhone el teclado `numeric` ni deja escribir letras, pero pegar sí.
- No abrí ningún .xlsx ni imprimí la línea WEBP.
