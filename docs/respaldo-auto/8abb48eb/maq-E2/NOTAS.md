# E2 · «Lista» (WhatsApp): notas de la maqueta

Copia: `scratchpad/maq-E2/app/` (la de v7.55; `app/` del repo no se tocó). Capturas en `capturas/` (390/360/320, día y noche), `capturas-largas/` (390, página entera) y `capturas-webkit/` (390 de día). Extras en `capturas/`: `extra-deslizar-*` (fila de deuda deslizada con «Ya pagué») y `extra-plan-abierto-*` («Tu plan» desplegado).

**No comprobado en iPhone ni en Safari real.** El WebKit de Playwright en Linux no es el iPhone: otras letras, sin barras de Safari y sin gesto táctil real.

## Qué cambió (solo `index.html`)
- **CSS**: un bloque nuevo al final del `<style>` (líneas 454–494). Solo usa tokens que ya existen (`--accent-soft`, `--cta`, `--hair`, `--muted`, `--ink`, `--card`, `--green`, `--on-cta`). No toqué `:root`.
- **Ayudantes nuevos** antes de `vToday` (líneas 1587–1593): `LICO` (9 iconos de trazo de 24 px; casa, tarjeta y bolsa son los mismos de la barra), `lico()`, `lrow()` (la fila) y `debtPct()` (avance = capital pagado ÷ (capital pagado + saldo), sacado de `S.payments` con `principalOf`; solo lee datos).
- **`vToday`** (1594): la tarjeta grande ahora es la fila 1 destacada (fondo `--accent-soft`, borde izquierdo de 4 px `--cta`, con el nombre, «Toca pagar el 5.» y ₡140,000). Debajo, «Ya pagué» de ancho completo, igual que antes. Después vienen las filas «Ver los 3 pagos del mes», «¿Te cayó plata extra?», «Tu deuda, en horas de trabajo» (1,935 h a la derecha y ₡16,220,000 de bajada), «Hasta que te paguen» (₡41,292 y «hasta el 24») y «¿Cómo funciona esta pantalla?» al final. Se quitaron las cifras secundarias: la tarifa por hora y «Horas a casa».
- **`vDebts`** (1624): arriba va «Debés en total» como cabecera a 44 px. Después la fila «Ver deuda por deuda» y una fila por deuda: icono, nombre, «toca pagar el 15 · ₡165,000 al mes», saldo y una barra de avance de 2 px. Las compras a cuotas van en su grupo, con el mismo formato. «Tu plan» es una fila que se despliega (`<details>`): adentro está todo lo de antes (recibo, orden, cuál va primero, cuánto va a cada deuda, botones). La tarjeta «Tus deudas» de abajo desapareció: sus filas subieron.
- **`moneyTop` y `vSavings`** (1716 y 1732): «Lo que te queda» va como cabecera a 44 px, seguida de la fila «Ver de dónde sale». «Cuando te pagan» tiene las mismas 4 filas, ahora con icono (✓ en círculo cuando ya está anotado). «¿Sabías que…?» quedó sin tarjeta. El ahorro de emergencia es una fila con el chanchito de 40 px de icono, y debajo siguen la barra, los escalones y los botones. «Gastos del año» y «Tu aguinaldo» quedaron como secciones con rótulo.
- **Deslizar** (2709): un `pointerdown/move` mínimo. Si deslizás una fila de deuda a la izquierda aparece «Ya pagué», que abre la confirmación de siempre. Deslizar a la derecha o tocar afuera la cierra, y el toque con que termina el deslizamiento no abre la hoja. El brief pedía algo solo visual; esto ya funciona en Chromium con mouse, pero no está probado con dedo.
- **Lo que se aplanó**: el resto de tarjetas de estas tres pestañas (cuotas por terminar, tu nombre, próximos pasos) pierde fondo y borde con `.lstv .card`, y todo el arte de tarjeta se esconde con `.lstv .card-art`. Progreso no cambia.

## Textos nuevos (regla 7)
Uno solo, en los dos idiomas:
- `until_to`: ES «hasta el {payday}» / EN «until the {payday}».

Lo demás reusa claves. Ojo: en la fila de deuda pegué `due_day` + « · » + `per_mo_amt`. Es el mismo patrón que ya usa la app en «Tus deudas» (`min_mo · due_day`), pero en rigor es una frase armada con pedazos. Para llevarlo a la app conviene una clave entera.

## Lo que no se hizo como dice el brief
- **Icono del ahorro**: el brief dice «el tarrito». El tarrito de la app es el de las horas, en Progreso. Para el ahorro usé el chanchito, que es el arte de esa tarjeta. A 40 px el chanchito casi no se entiende (sobre todo de noche) y conviene un recorte propio. Lo decide Wilmer.
- **Rótulo de sección**: lleva 12 px de aire arriba más 16 px de margen. Con 12 solos las secciones se pegaban.
- **«Tu plan» plegado**: el brief dice «como fila con bajada». Si fuera solo una fila se perdía todo el plan, así que la fila se despliega.

## Medido (Chromium, `tools/medir.py`; WebKit solo capturas)
- **Errores de consola**: ninguno en Chromium, en las 3 pestañas, a 390/360/320 y de día y de noche. En WebKit sale «Origin null is not allowed by Access-Control-Allow-Origin». La copia base sin cambios da el mismo error en WebKit, así que viene de abrir con `file://` y no de la maqueta.
- **Desborde horizontal**: `scrollWidth <= innerWidth` en Hoy, Deudas y Tu plata a 320, 360 y 390, de día y de noche, y también con «Tu plan» abierto. Ningún botón ni fila pasa de `innerWidth`.
- **La medición sí falla cuando debe**: en la primera vuelta encontró los botones «Cambiar mi pago» y «¿Y si…?» 16 px afuera con el plan abierto. La causa era que el contenido de `<details>` no heredaba `border-box`. Lo arreglé y la medición volvió a pasar.
- **Deslizar**: la fila queda abierta y no se abre la hoja. Al tocar el «Ya pagué» que aparece se abre la confirmación del pago, y un toque normal en la fila abre la hoja de la deuda. Probado a 320/360/390.
- **Inglés**: «until the 24th» se ve, no queda ninguna clave suelta y no hay desborde a 320.

## Pros
- Es lo más parecido a WhatsApp: todo se toca igual, con un círculo, un título, un número a la derecha y una flecha. No hay que aprender nada.
- Hoy cabe entero en la primera pantalla a 390 y casi entero a 320. Antes, «Más abajo» tapaba las horas.
- En las filas los montos quedan alineados a la derecha y se comparan de un vistazo. Así lo hacen los bancos ticos y Monzo.
- En Deudas se ven las tres deudas sin bajar. La barra de avance agrega algo que antes no había: cuánto llevás de cada una.
- El cambio es sobre todo CSS y las funciones de dibujo. La matemática no se tocó.

## Contras (honestos)
- **Se pierde el arte en Hoy y Deudas, a propósito.** Es lo que más distingue a Homecoming (D: «lo que nadie hace: arte propio con historia local»), y sin arte se parece a cualquier app de banco.
- La barra de avance casi no se ve en préstamos grandes: Popular va en 2 % y el Carro en 1 %. Puede desanimar más de lo que ayuda.
- Hay mucho texto en negrita: 17 px y semibold en cada título. A 320, «Tu deuda, en horas de trabajo» y «Hasta que te paguen» ocupan dos líneas.
- «Tu plan» plegado esconde el orden de ataque y «¿Y si…?». La gente que no toca la fila nunca lo ve.
- El recorrido se rompe: el consejo 1 de Deudas ilumina `#planHead`, que ahora está plegado, y el 2 de Tu plata busca `#payOrder .row-btn`, que ya no existe y cae al `alt`. Hay que ajustar `TIPS`.
- Deslizar es un gesto escondido: nadie sabe que existe si no se le muestra.
- El chanchito a 40 px es ilegible.

## Costo estimado para llevarlo a la app (con pruebas)
Entre 22 y 32 horas:
- **6–8 h**: pasar el CSS y las tres funciones con ediciones exactas, ajustar `TIPS`, crear la clave entera para la bajada de deuda y decidir el chanchito.
- **4–6 h**: el gesto de deslizar con dedo de verdad (touch, scroll vertical, Deshacer, lector de pantalla con una acción alternativa).
- **8–12 h**: arreglar y reescribir las pruebas que se rompen (abajo).
- **4–6 h**: revisor-entrega, revisor-iphone y prueba en iPhone.

## Pruebas del repo que se romperían (por nombre, sin correrlas)
- `botonestest.py` y `margenestest.py`: buscan tarjetas `.card`, puertas `.door` y anchos de botón en estas pestañas.
- `hoytest.py`: la tarjeta de Hoy, el carrete y «Horas a casa» (ya no se muestra).
- `v725test.py`: «la matemática cuadra en todas las pantallas», porque lee números de `#hoursCard`, `.focus-card` y «Tus deudas».
- `v727test.py`, `v729test.py` y `v734test.py`: filas `.row-btn` de Tu plata, `#payOrder .row-btn`, la tarjeta «Tus deudas», «Hasta que te paguen» y el recibo.
- `journey.py`, `invariantes.py` (el recorrido) y `achtest.py` (carretes con `data-roll`; lo dejé en las horas, pero «Horas a casa» se fue).
- Probablemente también `v751test.py` (casos de foco y de hojas que esperan `.door` o `.row-btn`).

Las de matemática pura (`mathcheck.py`), presupuesto, respaldo y seguridad no deberían cambiar.

## Prompt de arte
No hay. Esta dirección no pide arte nuevo; si se adopta, solo haría falta un icono de 40 px del ahorro, recortado del chanchito aprobado.
