# E1 · «Un número» (foco y aire): notas de la maqueta

Copia: `scratchpad/maq-E1/app/` (base: `scratchpad/copia/app/`, v7.55). Solo cambió `index.html`; `sw.js` y lo demás quedaron igual. La línea `const WEBP=` no se tocó (tiene el mismo md5; ahora está en la 507 porque el CSS agregó 22 líneas).

**No comprobado en iPhone ni en Safari real.** El WebKit de Playwright no es el iPhone: no tiene la letra del sistema (San Francisco) y usa una de repuesto más ancha.

## Qué cambió (archivo `app/index.html`, líneas de la copia)
- **CSS, líneas 454–475**: un bloque al final del `<style>`. No cambia ninguna regla vieja ni los valores de `:root`, y solo usa tokens que ya existían.
  - Rótulo (`.eyebrow`): 14 px, sin mayúsculas sostenidas ni `letter-spacing`. Los textos del diccionario ya venían con la primera en mayúscula.
  - Tarjetas (`.card`, `.focus-card`): `border-color: transparent`, sin sombra, radio 20, 24 px de aire por dentro y 20 entre tarjetas.
  - Número grande (`.big`): hasta 56 px. Se achica solo con `min(3.5rem, 100cqi / (caracteres × 0,68))` para que quepa. El rótulo baja hasta el pie del dibujo, así queda pegado a su número.
  - `.e1-duo`: dos tarjetas chicas en fila (subgrid para que rótulo, número y puerta queden a la misma altura). A menos de 360 px van en columna.
  - `.e1-bar`: la barra fina de avance (2 px, `--cta` sobre `--hair`).
  - Entrada: fundido con 8 px de subida, 160 ms, de 40 en 40 ms. Con `prefers-reduced-motion: reduce` no hay animación.
- **Ayudantes de dibujo, líneas 1561–1564**: `bigN()` cuenta los caracteres del número y `debtBar(d)` dibuja la barra. La barra usa capital pagado ÷ (capital pagado + saldo), sacado de `S.payments` con `principalOf()`. Solo lee datos, no cambia nada.
- **`vToday()`, 1572–1598**:
  - En la tarjeta «Tu próximo pago», el nombre y el día van en una línea: «Tarjeta BAC · Toca pagar el 5.».
  - «¿Te cayó plata extra?» ya no es tarjeta: es una fila con puerta (`.e1-row`; conserva el id `extraCard`).
  - «Tu deuda en horas» y «Hasta que te paguen» son ahora dos tarjetas chicas (`.mini`; conservan los ids `hoursCard` y `untilCard`), cada una con rótulo, número de 22 px, una línea de 14 px y la puerta.
  - «¿Cómo funciona esta pantalla?» bajó al final.
- **`vDebts()`, 1600 y siguientes**: los números de «Debés en total» y «Tu plan» usan `bigN`. Las filas de «Tus deudas» y de compras a cuotas llevan la barra debajo del nombre.
- **`moneyTop()` (1689) y `vSavings()` (1705)**: los números de «Lo que te queda» y del ahorro de emergencia usan `bigN`. «Por semana…» ya iba a 17 px.

## Qué no se pudo hacer igual al brief, y por qué
- **Letra del número.** El brief dice «serif, como hoy», pero hoy `.big` usa la letra del sistema (sin serifa). Dejé la de hoy: cambiarla sería otra decisión de diseño.
- **56 px solo en números cortos.** ₡140,000, ₡41,292 y ₡520,000 quedan a 55–56 px a 390. ₡16,220,000 queda a 40 px a 390, 36 a 360 y 31 a 320; a 56 px no cabe ni a 390 (lo medí y se sale 21 px a 320). Por eso el tamaño se ajusta solo.
- **Tarjeta «Tu deuda en horas» sin la línea de 14 px.** El brief pide «sin cifras secundarias» y no hay una frase en el diccionario que sirva sin cifra (para «Hasta que te paguen» usé `r_left`, «Te quedan hasta el 24»). La fila queda vacía y la puerta se alinea con la de al lado.
- **Lo que se quitó de Hoy:**
  - «₡16,220,000 · a ₡8,382 la hora de trabajo».
  - «Horas a casa 58 h», con su carrete.
  - El aviso de tasa supuesta (`apr_note`) y el de compras a cuotas (`hours_cuo`).
  - El arte de la billetera en la tarjeta chica.

  Todo eso sigue un toque más allá, en «Ver deuda por deuda». **Ojo:** el aviso de tasa supuesta es información honesta que hoy se ve sin tocar nada.
- **Aire de las tarjetas chicas.** Llevan 20 px por dentro y 12 entre ellas, no 24 y 20. Con 24/20, a 360 cada tarjeta quedaba con 102 px útiles y «Ver deuda por deuda» se partía en tres renglones.
- **Fondo de «Tu próximo pago».** Le dejé `--accent-soft` (sin borde) en vez de `--card`, para que la única acción de la pantalla se distinga. Si se quiere `--card`, es una línea.
- **Escalonado.** Cuenta desde el título: la primera tarjeta arranca a los 80–120 ms, no a los 0. Tampoco hay animación al abrir la app, solo al cambiar de pestaña, porque se reusa la señal `view-in` que ya existía.
- **«¿Cómo funciona esta pantalla?»** se quedó arriba en Deudas y Tu plata: el brief solo pedía bajarlo en Hoy.

## Pros
- Se lee de un vistazo: el pago que sigue y su botón llenan la primera pantalla. Cumple «la menor cantidad de palabras».
- Hoy queda más corto: casi todo cabe en una pantalla a 390, con «Más abajo» solo para las dos tarjetas chicas.
- Las deudas muestran avance sin abrir nada (la barra). Es lo único nuevo que se ve, y sale de datos que ya existen.
- El cambio es chico y está en un solo lugar: un bloque de CSS y unas 15 líneas de dibujo. La matemática no se tocó.
- Funciona igual de día y de noche, y a 320 las tarjetas chicas pasan a columna.

## Contras
- **Dos números grandes compiten en Deudas.** «Tu plan» (₡520,000 a 55 px) se ve más grande que «Debés en total» (₡16 M a 40 px) porque tiene menos cifras. Va contra «una cosa por pantalla». Arreglo posible: que «Tu plan» lleve número de 32 px; queda para que Wilmer decida.
- **De día, las tarjetas casi no se distinguen del fondo.** `--card` #FBF8F1 sobre `--ink` #F6F1E7, sin borde. Es aire a propósito, pero a alguien mayor o con el brillo bajo le puede costar ver dónde termina cada tarjeta.
- **Hoy pierde contexto en pantalla:** el monto de la deuda, lo que vale la hora y las «horas a casa» (motivación) ya no se ven sin tocar.
- **Las puertas de las tarjetas chicas se parten en dos renglones** a 390 y 360 («Ver deuda / por deuda», «Ver de dónde / sale»). Es legible, pero no tan limpio como una sola línea.
- **El número cambia de tamaño según cuántas cifras tenga.** El mismo rótulo puede verse a 56 px un mes y a 40 el otro.

## Costo para llevarlo a la app (con pruebas)
Entre 9 y 13 horas:
- Spec y aprobación de Wilmer: 1 h.
- CSS y dibujo, pasado a limpio: 2 h.
- Ajustar y escribir pruebas: 4–6 h. Una prueba nueva que falle con v7.55: número que cabe, barra, dos tarjetas alineadas a 320/360/390 y movimiento reducido.
- `revisor-entrega` e `revisor-iphone`: 1–2 h.
- Probarlo en el iPhone de Wilmer: 1 h.
- Subir el caché (`homecoming-v7.N`).

## Pruebas del repo que probablemente se rompen
No las corrí contra la copia; esto sale de buscar en el código de `pruebas/` los selectores que cambiaron.
- `hoytest.py`: `ALINEA` usa `#hoursCard .runway`, que ya no existe, y el orden de las tarjetas.
- `v725test.py`: `#hoursCard .runway strong` («Horas a casa»), que ya no existe.
- `achtest.py`: `#hoursCard .big` y los carretes de Hoy. Puede que ya estuviera desactualizada con v7.52; no lo comprobé.
- `v727test.py` y `v751/r7-08.py`: tratan `#untilCard` como tarjeta tocable (`role=button`, `data-action=until`); en la maqueta la acción está en la puerta de adentro. Puede que ya fallaran con v7.55.
- `v729test.py`: el recorrido y `#view .how`. En Hoy ahora está al final; el clic sirve, pero cambia lo que se ve al abrir.
- `margenestest.py`: «mismo margen», porque el aire pasó de 22 a 24 px y las tarjetas chicas llevan 20.
- `botonestest.py`: los botones iguales en columna, porque las dos puertas de las tarjetas chicas van lado a lado.
- `journey.py` e `invariantes.py`: si leen el texto de Hoy («Te quedan ₡X hasta el 24» ahora está partido en número y línea). `v734test.py` (`today_same_number`) debería pasar, porque el monto sigue en `#untilCard`.

## Textos nuevos
Ninguno. Todo reusa claves que ya existen en `I18N.es` e `I18N.en` (`r_left`, `mn_short`, `eb_hours`, `hours_open`, `until_open` y las demás). Solo se agregó « · » entre el nombre y «Toca pagar el 5.», como ya hace la app en otras filas.

## Arte
No hay arte nuevo ni prompt: se reusa el que ya existe. En las tarjetas chicas se quitó la billetera.

## Errores de consola y desbordes medidos
- **Chromium** (`shot.py` y `medir.py`), 320/360/390 × día/noche × Hoy/Deudas/Tu plata: errores ninguno. `scrollWidth <= innerWidth` en los 18 casos, y ningún botón, número grande ni número chico cortado (`getBoundingClientRect().right <= innerWidth` y `scrollWidth <= clientWidth`).
- **La medición puede fallar.** Con el número fijo en 56 px, a 320 detecta «big:₡16,220,000» y `scrollWidth` 341.
- **WebKit** (Playwright), 390 claro: capturas en `capturas-webkit/`, sin desborde a 360 y 390.
  - A 320, `scrollWidth` es 331. Viene de la base: el logo «homecoming» con la letra de repuesto empuja los botones de arriba. Pasa igual en `copia/app` sin cambios.
  - Hay dos errores «Origin null is not allowed by Access-Control-Allow-Origin» por abrir con `file://`. También salen igual en la base.
- **Movimiento:** con `reduced_motion=reduce` la animación de las tarjetas es `none`; sin eso, es `e1in` de 0,16 s con 40 ms entre una y otra.

## Archivos
- `capturas/`: hoy|deudas|plata a 390/360/320, día y noche (primera pantalla, `shot.py`).
- `capturas-largas/`: lo mismo, página entera.
- `capturas-webkit/`: 390 claro.
- `revision/`: páginas enteras sin la píldora «Más abajo» ni la barra encima. Solo sirven para revisar; no son entregables.
- `e1edit.py`: la primera tanda de ediciones exactas (cada una exige aparecer una sola vez). Después, con la misma regla, hice cuatro arreglos que salieron de mirar las capturas:
  - `container-type:normal` en las tarjetas chicas: con contención, el subgrid no funcionaba y la puerta tapaba «hasta el 24».
  - La barra con ancho fijo de hasta 160 px.
  - El rótulo bajado al pie del dibujo.
  - El factor 0,6 → 0,68: con 0,6, en WebKit, ₡140,000 se cortaba a 320 y 360.
- `medir.py` (desborde y botones; `MOTOR=webkit` opcional) y `movimiento.py`.
