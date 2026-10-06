# Borrador (privado) de las direcciones de interfaz para E — se afina con D

Base medida: prototipo v7.55 a 390 (capturas en `base/`). Lo que no se toca: paleta de interfaz (tokens), paleta del arte, logo 01, regla 8 (arte por modelo de imagen), día y noche, 390/360/320.

Qué dijo Wilmer: «simple y directo», «intuitivas, como WhatsApp, Instagram o Facebook», «la menor cantidad de palabras», «bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless».

Lo que se ve hoy en Hoy (390, día): encabezado con logo + 2 iconos; «Hola, Wilmer» serif 34 px; fecha; fila-puerta «¿Cómo funciona esta pantalla?»; tarjeta azul «TU PRÓXIMO PAGO» con número 44 px, nombre, «Toca pagar el 5.», botón lleno «Ya pagué», puerta «Ver los 3 pagos del mes»; fila-puerta «¿Te cayó plata extra?»; tarjeta horas (número + cifra gris + «Horas a casa» + puerta); tarjeta «HASTA QUE TE PAGUEN» (número + puerta). Barra de 4 pestañas. Dos niveles de letra en eyebrow (12 px mayúsculas) y lead (15 px) por debajo de 14 px: la escala B (6l A F1) no está del todo aplicada en v7.55.

## E1 · «Un número» (foco)
- Una idea por pantalla: en Hoy, el pago que sigue ocupa el primer vistazo (número a 56 px, nombre, día, un botón). Lo demás baja a filas de una línea con el número a la derecha (como una lista de WhatsApp): horas · te quedan · plata extra.
- Tarjetas sin borde (superficie `--card` sobre `--ink`, radio 20, sin `--hair`), sombra cero; separación por aire (28 px) en vez de líneas.
- Eyebrows en 14 px sin mayúsculas sostenidas (menos «formulario»); títulos serif más grandes; una sola fuente de lectura 17 px.
- Dinámica: el número grande rueda al entrar (ya existe el carrete); las filas entran con un fundido de 150 ms escalonado.
- Costo: CSS + reorden de `renderToday`; medio. Rompe: pruebas de botones/márgenes (medidas), nada de matemática.

## E2 · «Lista» (WhatsApp)
- Todo es una lista: icono a la izquierda (trazo SVG, interfaz), título, bajada de 1 línea, monto a la derecha, chevrón. Sin tarjetas. Secciones con un rótulo corto. La tarjeta del próximo pago es la primera fila, «pegada» arriba, con el botón «Ya pagué» dentro.
- Deudas: una fila por deuda con barra de avance fina debajo (ya hay datos). Tu plata: la lista «Tu mes» ya es lista; la tarjeta del ahorro pasa a fila con el tarrito chico.
- Dinámica: deslizar una fila revela «Ya pagué» (como archivar en WhatsApp); feedback háptico no existe en web: vibración `navigator.vibrate` no en iOS.
- Costo: alto (render de las cuatro pestañas); familiar para el barbero. Riesgo: pierde el arte (quedaría solo en bienvenida, Progreso y hojas) y la identidad «casa».

## E3 · «Arte adelante» (Instagram)
- La tarjeta principal lleva el arte a sangre (fondo ilustrado completo, el número encima en papel); las deudas en un carrusel horizontal de tarjetas (como Revolut/Nubank muestran tarjetas), cada una con su color de anillo (`--ring-n`) y su ilustración chica.
- Botones con `--apricot` solo para la acción principal; el resto en `--cta`.
- Dinámica: carrusel con snap, parallax leve del arte al bajar (sin `reducir movimiento`).
- Costo: CSS medio + arte nuevo (prompts para ChatGPT/Astra: fondos a 390×240 día y noche, con paleta del arte). Rompe: peso (más arte en base64), 320 px (carrusel con una tarjeta visible).

Para cada una: maqueta en una copia (`scratchpad/maq-E1/`, …) con CSS inyectado al final de `<head>` + cambios mínimos de HTML en `renderToday`, `renderDebts`, `renderSavings`; capturas 390/360/320 día y noche con `shot.py` (Chromium y WebKit); una imagen por cosa con su pregunta.
