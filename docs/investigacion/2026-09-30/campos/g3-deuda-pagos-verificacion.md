# g3-deuda-pagos · Verificación final (v7.49, 2026-09-30)

Script propio: `campos/g3-deuda-pagos/ver/v.py` (Chromium 1194, reloj fijo 2026-09-30 10:00 CR, datos de ejemplo entrando por la bienvenida, cargas **pegadas** con Ctrl+V, service worker bloqueado). Resultados: `ver/ver_390.json` y `ver/ver_320.json`; capturas en `ver/`. Repo sin tocar. Consola y pageerror: **vacíos en todos los casos**, a 390 y 320. Líneas citadas sin contar la línea WEBP.

## Resultado: los 6 se reproducen hoy

| id | sev. | 390 | 320 | nota |
|---|---|---|---|---|
| A1 | alta | sí | sí | 308 nueves en «Ya pagué» de Carro |
| X1 | media | sí | sí | 20/22 nueves o IBAN en Tarjeta BAC |
| A2 | media | sí | sí | ₡0,01 / «¢140.000» / «<b>1</b>» en tarjeta; 5 extras de 0,01 |
| A3 | baja (el adversario la bajó; coincido) | sí | sí | mínimo 2.150.000 → 215.000 |
| A4 | baja | sí | sí | fecha 1900-12-01 y 0001-12-03 |
| A5 | baja | sí | sí | «‮Tarjeta BAC» |

### A1 · 308 nueves en «Total que pagaste»
- Vista previa: «Bajan ₡9,200,000 de Carro. Eso son 1,098 horas a casa.» Se guarda `total:1e308, interest:Infinity` (en localStorage `interest:null`). Página de 3093 px de ancho.
- Al recargar: horas 1,19e304 y se ganan solos `h173, h346, h519, h1038, h2076` (más `debt1`, `ontime2`).
- Deshacer sin recargar: el pago se va pero Carro queda en ₡0; «DEBÉS EN TOTAL» ₡7,020,000 (antes ₡16,220,000); `debt1` sigue ganado.
- Deshacer después de recargar: Carro = `Infinity` en memoria, `null` en localStorage; al recargar total ₡7,020,000 y los h… siguen. `okShared(shared())` = true en todos los pasos.
- Culpable: 1543 `interest:cents(i+pr-k)` sin chequeo de finito (1541 solo mira `pr<0||tot<=0`); 1171 `principalOf` da 0 (1e308−Infinity) o Infinity (1e308−null); 2013 suma eso al saldo.

### X1 · 20+ dígitos o IBAN (no hace falta Infinity)
- Vista previa «Bajan ₡620,000 de Tarjeta BAC. Eso son 74 horas a casa.», aviso «Logro nuevo: Una deuda menos».
- 22 nueves: `interest` = `total` → capital 0, horas no suben (58,7). «¿Deshacer el último pago de ₡10,…? El saldo vuelve a como estaba.» → Tarjeta sigue ₡0, total ₡15,600,000, `debt1` se queda. Igual al recargar.
- IBAN `CR05015202001026284066`: Deshacer deja ₡619,520 (faltan ₡480). 20 nueves: ₡622,592 (sobran ₡2,592). Persisten al recargar.
- Culpable: 1543 (guarda total e interés enormes y el capital se recalcula restando en coma flotante en 1171).

### A2 · pagos de céntimos marcan «pagado ✓» y dan stickers
- Tarjeta BAC sin pago de setiembre (quité ese pago y devolví su capital, como el adversario). Pegando «0,01»: «Bajan ₡0 de Tarjeta BAC. Eso son 0 horas a casa.»; se guarda; Hoy pasa de «vence el 5» a «pagado el 30». Igual con «¢140.000» (→₡140, R8-01) y «<b>1</b>» (→₡1). Sigue al recargar.
- Cinco «Me cayó plata extra» de «0,01»: se ganan `extra1`, `extra5`, `s_double`.
- Culpable: 1541 (`tot<=0` único piso), 1556 (`!(v>0)`), 1228 `monthRegular` cuenta cualquier pago.

### A3 · el pago del mes solo sube
- 520,000 → 2,370,500 con mínimo «2.150.000»; corrigiendo a «215.000» y recargando sigue 2,370,500. Hoy: «Carro · ₡2,065,500», «Vence el 20. Este mes ya pagaste ₡305,000 de ₡2,370,500.», «No alcanza por…».
- Culpable: 1805 `if(S.budget<mins())S.budget=mins();`. Es lo que hace hoy a propósito (pendiente de Wilmer); se arregla con «Cambiar mi pago». Baja.

### A4 · fecha del pago en 1900 o 0001
- Se guarda `1900-12-01` / `0001-12-03`, da `s_early` y `s_dec`, sigue al recargar, `okShared` true, y Hoy sigue diciendo «Carro … vence el 20». Año 3000 sí se cambia a hoy.
- Culpable: 1547 `okDate` (solo formato y futuro); 1537 y 1552 sin `min`. En iPhone (rueda) es plausible, no medido.

### A5 · U+202E en el nombre de la deuda
- Deudas: «Primero .añeuqep sám al ,CAB atejraT arebil y sesem 5 …» (captura `ver/A5_crop.png`). El nombre viaja en `shared()`.
- Culpable: 1800 `$('dName').value.trim()`.

## Descartados
Ninguno.

## Cómo llegué aquí
- Supuse que las líneas «sin WEBP» se cuentan quitando esa línea (lo comprobé: 1541, 1543, 1547, 1800, 1805, 2013 caen donde dicen los informes).
- Usé pegar (el camino real en iPhone) y llamé `shPay`/`shDebt`/`shExtra` por JS para abrir las hojas (es lo mismo que hace el botón); el guardado siempre por clic en el botón real.
- Para A2 en tarjeta manipulé el estado igual que el adversario; en Carro no lo repetí (la póliza prellenada lo frena).
- Duda: iPhone real (rueda de fecha, pegar un IBAN en ese campo). Sesgo: como verificador tiendo a confirmar lo que ya vino bien documentado; lo compensé reproduciendo cada valor con un script nuevo y leyendo cada número.
