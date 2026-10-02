# 10-diseno-320-noche · Crítico · v7.49

Busqué lo que el tester y el adversario no miraron. Chromium 1194 con toque, `is_mobile` y zona America/Costa_Rica. Reloj fijo: **30 set 2026, 10:00** (`page.clock.install`). App en inglés, de noche salvo donde digo. Scripts y capturas en `crit/` (`c1.py`…`c9.py`, `c*.json`, `crit/shots/`, mosaicos `crit/m*.png`). No toqué el repo.

## Qué no probaron (y probé)
1. **Los avisos (toast)**. Salen y se van en 2,6 s, así que el barrido del tester los saltó: su medidor descarta todo lo que tiene opacidad < 0,3.
2. **El teléfono en horizontal** con el recorrido (568×320, 667×375, 844×390). 06-C4 miró Settings en horizontal, pero no el recorrido.
3. **Otras monedas y montos grandes** (`$`, `MX$`, montos ×3, ×10 y ×1000), **nombres largos** (una palabra de 44 letras, una frase de 57 y un nombre de 30) y **sin deudas**, a 320 y 390.

## Hallazgos nuevos

### 10-diseno-320-noche-C1 · baja · CONFIRMADO — El aviso nunca pasa de la mitad de la pantalla: a 320 un aviso corto ocupa 3 o 4 líneas y tapa los botones de Today
- **Dónde:** `app/index.html:144`, `.toast{position:fixed;left:50%;…;transform:translate(-50%,10px);max-width:90vw}`.
  - Con `left:50%` y sin `width`, el ancho que el navegador le da es de `left` al borde derecho: la mitad de la pantalla.
  - El `max-width:90vw` nunca llega a aplicarse.
- **Medido (`crit/c7.py`):** ancho máximo **160 px a 320** y **195 px a 390**, en los dos idiomas (lo que el CSS pedía era 288 y 351). Líneas a 320, en inglés:
  - «You have one week of essentials saved! Next step: one month.»: 4 líneas.
  - «File ready. Keep it somewhere you can find it.», «That file is not a Homecoming backup.», «Offline. Try again when you have internet.», «Open the file to add the reminders to your calendar.»: 3 líneas.
  - En español, «¡Ya tenés una semana…»: **5 líneas** (125 px de alto).
- **Efecto (`crit/shots/c6-toast-dark.png`):** a 320×568, un aviso de 3 líneas («Payment recorded. That is 15 hours back home.») queda justo encima de «I paid» y «Extra money came in», en la tarjeta «Next up».
  - No bloquea el toque (`pointer-events:none`), pero lo tapa mientras dura.
  - Con una hoja abierta, el aviso (z-index 30) queda sobre el contenido de la hoja (`crit/shots/c4-568x320-sh-shUntil.png`: «Full! You earned: A work week.» encima de «Essentials (your estimate)» y de su «Change»).
- **No es solo del inglés:** es de todos los anchos y de los dos idiomas. A 320 se nota más.
- **Arreglo:** agregar `width:max-content` a `.toast`, que ya tiene `max-width:90vw`. Así cumple lo que el CSS ya pedía y no cambia el diseño.
- **Prueba:** a 320, `toast(t('fund_week_toast'))` y comprobar que el ancho es > 250 px y que ocupa ≤ 2 líneas.
- No está en R10-03 (el aviso y el lector de pantalla), que es otro defecto del mismo elemento.

### 10-diseno-320-noche-C2 · baja · CONFIRMADO en Chromium (en iPhone: PLAUSIBLE) — En horizontal, el recorrido de Today tapa entero lo que explica (0 %)
- **Dónde:** `tourPlace()`/`tourStep()`, `app/index.html:1479-1489`.
- **Repro (`crit/c5.py`, la medida de `tour3.py` del tester):** `loadDemo('base')`, `startTour('today')`, y tocar «Next» en cada paso. Porcentaje de lo iluminado que queda a la vista:
  - **568×320** (SE en horizontal): «Your debt, in hours» **0 %**, «When you pay, tap here» **0 %**, «Until payday» **0 %**, «Your plan is in Debts» **0 %**.
  - **667×375**: 0 %, 0 %, 0 %, 100 %.
  - **844×390** (iPhone 13 en horizontal): 0 %, 0 %, 0 %, 100 %.
- **Captura `crit/m5.png`:** la tarjeta del recorrido (de y=23 a 218) cubre toda la vista.
  - En el paso 2, el botón «I paid» no se ve en ningún momento.
  - En el paso 4 («The 4 screens are below»), la tarjeta se monta sobre las pestañas.
- **Diferencia con T2:** T2 es vertical a 320×568, con 34 % visible. Aquí es 0 % en cualquier teléfono puesto de lado. 06-C4 miró Settings en horizontal, no el recorrido.
- **Duda:** el manifiesto trae `"orientation": "portrait"`, pero eso solo sirve instalada. En Safari, que es donde la beta la va a abrir primero (Pendientes: «mostrarla desde Safari»), el teléfono se puede poner de lado. No lo vi en un iPhone real.
- **Arreglo (visual, decide Wilmer):** si `innerHeight < 420`, poner la tarjeta del recorrido a un lado de lo iluminado (mitad izquierda o derecha), o posponer el recorrido hasta que el teléfono vuelva a vertical.

### 10-diseno-320-noche-C3 · baja · CONFIRMADO (solo con montos absurdos) — Sin tope de montos, a 320 los nombres se parten letra por letra y el monto se pega al texto
- **Depende de R8-10** («Sin tope para montos absurdos»): es su efecto en pantalla, que R8-10 no describe.
- **Repro (`crit/c1.py`, escenario `mxhuge`):** datos de ejemplo con moneda `MX$` y todo ×1000, a 320, de noche. Captura `crit/m1.png`:
  - Today, «This month's payments»: «Carro» sale como «Ca / rro / ›» y «due on the 20t / h», porque el monto «MX$215,000,000» y «I paid» se comen el ancho de la fila.
  - «Next up»: «MX$215,000,00 / 0», con el monto partido.
  - Money: «Next step: threeMX$2,400,000,000 months», sin espacio entre el texto y el monto. El `.runway` es `flex` con `space-between` y sin `gap`, y queda a 0 px.
  - En los gastos del año, «Marcham / o» y «Regalos de / diciembr / e».
- **Umbral (`crit/c2.py`):** con `₡`, `$` y `MX$` a ×1, ×3 y ×10 (hasta ₡24,000,000 de meta de ahorro y mínimos de ₡2,150,000) **no se parte ninguna palabra** a 320, 360 ni 390.
  - La separación del `.runway` a 320 baja a 0 px con `₡`, pero ahí el texto baja de línea y se ve bien (`crit/shots/c3-runway-en-320.png`).
  - Con `MX$` ×1 queda en 6 px.
  - O sea: con montos reales aguanta. Solo se rompe con los montos que R8-10 permite.
- **Arreglo:** el tope de R8-10. Además, `gap:8px` en `.runway` (no cambia nada con montos normales) y `min-width` para el nombre en las filas de pago. El tope lo decide Wilmer.

## Probado sin defecto nuevo
- **Nombres largos** («CreditCardFromTheBigNationalBankPlatinumVisa», «My sister Mary loan for the car repair and the new fridge», gasto «VehicleRegistrationAndMandatoryInsurance», nombre «Maximiliano Alejandro»), a 320 y 390, en las 4 pestañas y 13 hojas (`crit/m2.png`):
  - se parten donde deben y nada sale de pantalla;
  - solo el paso 1 de Armá tu plan corta, que ya está en T3 y en el marco del adversario.
- **Dólares con decimales** (`$2,300.55`, `$69.4`): sin desbordes.
- **Horizontal (568×320, 667×375) fuera del recorrido:** todas las hojas se desplazan, y la confirmación «Erase everything?» con «Cancel/Erase» cabe (233–285 de 320).
- **Sin deudas a 320:** sin desbordes. Los textos raros («Across 0 debts», «₡0 to —», «Nothing else to do» con «Build your plan») ya están en 02-hoy-C2, 03-deudas-plan-C3, 04-tu-plata-C2 y 08-textos-ingles-C. No los repito.
- **Contraste del aviso:** 15:1 de día y de noche (colores invertidos).
- **Un falso positivo que descarté:** en Armá tu plan, a 320, `scrollWidth` 328 en los primeros 200 ms. Es la animación del paso que se desliza; a los 400 ms vuelve a 320 (`crit/c8.py`).

## Qué le faltó al tester
Los elementos que viven poco (avisos, animaciones), el teléfono de lado, y los datos que no son de ejemplo (monedas, montos, nombres, sin deudas). Con eso se mide lo que la persona ve en el momento de hacer algo, no la pantalla quieta.

## Cómo llegué aquí
- **Qué supuse:**
  - Que el tester no vio el aviso porque su medidor salta la opacidad < 0,3. Lo confirmé leyendo `meas.js`.
  - Que 568×320 y 844×390 representan un iPhone de lado en Safari. Chromium no es Safari: el ancho del aviso sale de CSS estándar y debería ser igual en Safari; lo del horizontal en iPhone es PLAUSIBLE.
- **Qué pesé más:** lo que un usuario real encuentra. Por eso C3 queda baja y atado a R8-10: con montos reales, incluso ×10, no se rompe nada.
- **Dudas:**
  - Si Wilmer considera que usarla de lado importa; el manifiesto dice vertical.
  - C1 no es del inglés: lo cuento porque el área es 320.
- **Sesgos:** como mi papel es encontrar algo, pude inflar. Por eso descarté el `scrollWidth` 328 (animación) y los textos de «sin deudas» (ya reportados), y medí el umbral de C3 antes de reportarlo.
