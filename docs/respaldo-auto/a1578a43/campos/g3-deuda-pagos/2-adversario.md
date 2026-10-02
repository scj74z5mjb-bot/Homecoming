# g3-deuda-pagos · Adversario (v7.49, 2026-09-30)

No toqué el repo. Scripts y capturas en `campos/g3-deuda-pagos/adv/` (`adv.py`, `adv2.py`, `adv3.py`, `adv4.py`; JSON `adv_390.json`, `adv2_390.json`, `adv2_320.json`). Chromium 1194, reloj fijo 2026-09-30, datos de ejemplo por la bienvenida. Todas las cargas se metieron **pegando** (Ctrl+V), no con `fill`. Ningún campo del grupo es `type=number` (son texto con `inputmode=decimal`), así que en iPhone el camino real para meter letras o 300 dígitos es **pegar** (o autocompletar / teclado externo). Consola sin errores en todos los casos (solo el aviso de service worker bloqueado por Playwright).

## Veredictos

| id | veredicto | por qué |
|---|---|---|
| A1 | **se sostiene** (alta) | Reproducido a 390 y 320 pegando 308 nueves en Carro. `interest: Infinity` en memoria, `null` en localStorage, Hoy mide 3093 px. Al recargar: horas 1,19·10³⁰⁴ y se ganan h173, h346, h519, h1038, h2076. Deshacer sin recargar: Carro queda en ₡0 (se pierden ₡9,200,000). Deshacer después de recargar: Carro = `Infinity` → «₡∞» → `null` → al recargar «DEBÉS EN TOTAL ₡7,020,000». `okShared(shared())` = true en todo momento. No es duplicado: R8-10 vio el ∞ en el **saldo**, no en un pago ni en Deshacer; R3-04 es el validador de lo que llega. El camino real es pegar; solo 307+ dígitos llegan a Infinity, pero ver X1: el mismo daño empieza en ~22 dígitos. |
| A2 | **se sostiene** (media) | Con Carro (préstamo) la póliza prellenada ₡18,000 **bloquea** «0,01» y «¢215.000» («Los intereses y las pólizas no pueden ser más que el pago.»): el atacante tuvo que poner la póliza en 0. Pero en una **tarjeta** pasa tal cual: pegando «0,01» en Tarjeta BAC, Hoy pasa de «Tarjeta BAC › vence el 5 ₡140,000 · Ya pagué» a «Tarjeta BAC › pagado el 30 ₡0 ✓», y lo que faltaba se muda a Carro («vence el 20 ₡355,000»). Con el camino real de R8-01 («¢140.000» pegado) sale «pagado el 30 ₡140 ✓». El mínimo de la tarjeta no se pagó y la app lo marca con ✓. Es la cara visible de R8-01, pero el efecto (✓ con ₡0) es propio. |
| A3 | **exagerado** (media → baja) | Se reproduce igual: 520,000 → 2,370,500 y se queda al corregir y al recargar. Pero no se pierde nada y se arregla con «Cambiar mi pago» (la hoja dice «Entre todas tus deudas te toca pagar ₡435,500… En total: ₡2,370,500 al mes»; con 0 vuelve a 435,500 y se puede poner lo de antes). Que el total solo suba es lo que hace hoy a propósito (CLAUDE.md, Pendientes: «hoy se mantiene el total»; spec 6e9 pregunta 2). Y Hoy lo muestra fuerte («No alcanza por ₡1,809,208»), no en silencio. |
| A4 | **se sostiene** (baja) | `1900-12-01` en «Ya pagué» de Carro: se guarda, da `s_early` y `s_dec`, sigue al recargar, `okShared` true. En iPhone es PLAUSIBLE: la rueda del campo de fecha permite ir a años viejos, pero hay que girarla 126 años. Solo regala 2 stickers sorpresa; el saldo baja correctamente. |
| A5 | **se sostiene** (baja) | Pegando «‮Tarjeta BAC» en «Cambiar · Nombre»: Deudas dice «Primero ‮Tarjeta BAC, la más pequeña…» y se ve al revés. A diferencia de g1-A3 (tu nombre, que no viaja), el nombre de la deuda sí va en `shared()` al otro teléfono. Mismo arreglo que g1-bienvenida-A3 y g2-arma-plan-A8 (conviene una sola función para los tres campos), pero es otro camino de código (`debtSave`). |

## Nuevo

### g3-deuda-pagos-X1 · media · CONFIRMADO — Con un total de 20 dígitos o más, «Deshacer» no devuelve el saldo (o lo devuelve mal) y el sticker se queda
- **Carga:** pegar en «Ya pagué · Total que pagaste» de Tarjeta BAC `9999999999999999999999` (22 nueves) o un IBAN tico `CR05015202001026284066` (lo que la gente copia para SINPE; `num()` quita «CR» y queda 5,0·10¹⁸).
- **Qué pasa (390 y 320, `adv4.py`):**
  - Vista previa «Bajan ₡620,000 de Tarjeta BAC. Eso son 74 horas a casa.», aviso «Logro nuevo: Una deuda menos», Tarjeta en ₡0.
  - 22 nueves: `interest = cents(1e22 − 620000) = 1e22`, así que `principalOf = 0`. Las horas no suben (58), contra las 74 que prometió. «¿Deshacer el último pago de ₡10,000,000,000,000,000,000,000? El saldo vuelve a como estaba.» → Deshacer → **Tarjeta sigue en ₡0**, «DEBÉS EN TOTAL ₡15,600,000» (antes ₡16,220,000) y `debt1` se queda en `S.earned` para siempre. Igual al recargar.
  - IBAN: `principalOf = 619,520`. Deshacer deja Tarjeta en **₡619,520** (faltan ₡480) y «DEBÉS EN TOTAL ₡16,219,520». Con 20 nueves sobran ₡2,592.
- **Por qué es distinto de A1:** no hay Infinity ni null; el arreglo de A1 («no guardar si no es finito») no lo ataja. La causa es que el pago guarda `total` e `interest` y el capital se recalcula restando dos números enormes en coma flotante (desde ~10¹⁷ se pierden colones; desde ~10²¹ se pierde todo el saldo). R8-10 (sin tope) es la raíz, pero no reportó el efecto sobre Deshacer.
- **Dónde:** `payConfirm` 1541-1543 (`interest:cents(i+pr-k)`), `principalOf` 1171, `undo-pay` 2013.
- **Arreglo (sin texto nuevo):** tope en `payConfirm` (el de R8-10; por ejemplo `tot` < 10¹² o `tot` ≤ saldo + intereses razonables) con el aviso que ya existe, o bloquear si `principalOf` del pago nuevo ≠ `k` (`Math.abs(principalOf(p)-k)>.005` → no guardar). **Prueba:** pegar 22 nueves y el IBAN → no se guarda; y un pago guardado con total 1e22 + Deshacer deja el saldo como estaba.

## Lo que no pude refutar ni agravar
- `fill`, teclado y pegar dan lo mismo en estos campos (no son `type=number`). La diferencia de iPhone es solo que letras y 300 dígitos llegan pegando.
- «Me cayó plata extra» con 22 nueves: bloqueado bien («Tarjeta BAC debe ₡620,000. Anotá ₡620,000 aquí…»). X1 no pasa por ahí.

## Cómo llegué aquí
- Supuse que los datos de ejemplo representan a un usuario real; para A2 en tarjeta quité el pago de setiembre de Tarjeta BAC (y le sumé el capital al saldo) para tener una tarjeta sin pagar este mes. Es un estado manipulado, pero equivalente a cualquier tarjeta que vence más tarde.
- Pesé más el camino real del iPhone (pegar) y si el daño se deshace. Por eso bajé A3: se arregla en dos toques y ya es una decisión pendiente de Wilmer. Por eso X1 me preocupa más que la carga de 308 dígitos: un IBAN pegado en el campo equivocado es un error de verdad.
- Duda: si en iPhone la rueda de fecha llega a 1900 (no tengo iPhone). Y si pegar un IBAN en ese campo pasa en la práctica; es plausible, no medido.
- Sesgo posible: como adversario busqué bajar severidades; en A1 y A2 no encontré con qué.
