# E · Direcciones de interfaz: brief para las maquetas (lo escribe el modelo que dirige; lo construyen agentes en copias)

Base: la copia de la app que Wilmer probó (v7.55), en `scratchpad/copia/app/`. Capturas base a 390 en `scratchpad/base/`. Cada dirección se construye en SU copia (`scratchpad/maq-E1/app/`, `maq-E2`, `maq-E3`), nunca en `app/` del repo.

Lo que pidió Wilmer: «bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless»; «intuitivas, como WhatsApp, Instagram o Facebook»; «la menor cantidad de palabras». El barbero: gente que lleva todo «en la mente, en un Excel y ya».

Lo que D encontró y que estas direcciones aprovechan: número grande con rótulo chico (todas las apps de 2026); listas con icono, título, bajada gris y monto a la derecha (finerd, Monzo, bancos ticos: el saldo a la derecha de cada fila); ✓ verde de «listo» y comprobante tipo tiquete (bancos ticos); deslizar para revisar con Deshacer de un toque (YNAB); tono de persona, no de banco (Monzo, YNAB); lo que la gente odia: gris pálido y delgado (Fintonic), ventas en la barra de abajo (Emma), mover las cosas de lugar seguido (Monzo, YNAB), menús de tres puntitos y pasos de más (Popular, Nequi). Lo que nadie hace: deuda en horas, el plan al centro, arte propio con historia local.

## Reglas que no se rompen en las maquetas
- No se cambian los valores de los tokens CSS de `:root` (claro y oscuro). Se pueden usar los tokens que ya existen en lugares nuevos. Nada de colores nuevos escritos a mano.
- No se cambia el logo ni la barra de 4 pestañas (nombres, orden, iconos).
- Regla 8: el código no dibuja ilustraciones. Si una dirección pide arte nuevo, en la maqueta se reusa el arte existente (y se dice «arte provisional») y se escribe el prompt para ChatGPT/Astra con la paleta del arte (tinta #252B3A; índigo #304DB5; celeste #DBE5F1; albaricoque #F2A97E; durazno #F8DCC8; papel #F6F1E7).
- Regla 7: si hace falta un texto nuevo, va en `I18N.es` y en `I18N.en`. Mejor no agregar textos: reusar claves. Nada concatenado.
- Regla 5: sin `(?<` en expresiones regulares.
- Nunca imprimir la línea `const WEBP=` (ubicarla con `grep -n '^const WEBP=' | cut -d: -f1`).
- Funciona de día y de noche, a 390, 360 y 320 px, sin desborde horizontal (`document.documentElement.scrollWidth <= innerWidth`) y sin errores de consola.
- La matemática y los datos no se tocan: solo CSS y las funciones que dibujan (`renderToday`, `renderDebts`, `renderSavings` o como se llamen en la copia; buscarlas con grep).
- Cambios mínimos y localizados. Ediciones exactas (regla 4).

## E1 · «Un número» (foco y aire)
Idea: una cosa por pantalla. Lo primero que se ve es un número y un botón. Lo demás, filas cortas.
- Escala: número principal 56 px (serif, como hoy), rótulo encima 14 px en minúsculas con la primera mayúscula (no mayúsculas sostenidas ni `letter-spacing`), lectura 17 px, nada gris por debajo de `--muted`.
- Tarjetas sin borde (`border-color: transparent`), fondo `--card`, radio 20, sin sombra; separación entre tarjetas 20 px; dentro, 24 px de aire.
- Hoy: la tarjeta «Tu próximo pago» se queda (número a 56, nombre y «toca pagar el 5» en una sola línea 17 px, botón «Ya pagué», puerta «Ver los 3 pagos del mes»). «¿Te cayó plata extra?» deja de ser tarjeta: fila-puerta de texto (17 px, azul, chevrón). «Tu deuda en horas» y «Hasta que te paguen» pasan a DOS tarjetas chicas en una fila (grid de 2 columnas; a 320 en columna), cada una con rótulo 14, número 22 (p. ej. «1,935 h» y «₡41,292»), una línea 14 («hasta el 24») y la puerta; sin cifras secundarias. «¿Cómo funciona esta pantalla?» baja al final de la pestaña.
- Deudas: «Debés en total» número a 56; las filas de deudas con una barra fina de avance (2 px, `--cta` sobre `--hair`) debajo del nombre, usando el capital pagado si existe en los datos (si no, saldo/original); «Tu plan» igual pero con la escala nueva.
- Tu plata: «Lo que te queda» número a 56 y la línea «Por semana…» 17; la lista igual.
- Dinámica: al dibujar una pestaña, las tarjetas entran con fundido y 8 px de subida, 160 ms, escalonadas 40 ms; con `prefers-reduced-motion: reduce`, nada.

## E2 · «Lista» (WhatsApp)
Idea: todo es una lista de filas, como un chat. Sin tarjetas. La gente ya sabe tocar una fila.
- Fila: 64 px de alto mínimo; a la izquierda un círculo de 40 px con fondo `--accent-soft` y un icono de trazo SVG de 22 px (interfaz, no ilustración: reusar los iconos de la barra o trazos simples: casa, tarjeta, bolsa, reloj, chevrón); título 17 px; bajada 14 px `--muted`; monto a la derecha 17 px semibold; chevrón. Separadores de 1 px `--hair`, sin bordes externos. Rótulo de sección 14 px `--muted` con 12 px de aire arriba.
- Hoy: fila 1 destacada (fondo `--accent-soft`, borde izquierdo 4 px `--cta`): título «Tarjeta BAC», bajada «Toca pagar el 5», monto «₡140,000»; debajo, el botón «Ya pagué» de ancho completo (se queda igual, es la acción). Luego filas: «Ver los 3 pagos del mes», «¿Te cayó plata extra?», «Tu deuda, en horas de trabajo · 1,935 h» (bajada: «₡16,220,000»), «Hasta que te paguen · ₡41,292» (bajada: «hasta el 24»), «¿Cómo funciona esta pantalla?».
- Deudas: cabecera con «Debés en total» (número 44 px) y debajo una fila por deuda (icono, nombre, bajada «toca pagar el 15 · ₡140,000 al mes», monto del saldo) con barra fina de avance; «Tu plan» como fila con bajada.
- Tu plata: «Lo que te queda» como cabecera (44 px) y filas; el ahorro de emergencia como fila con el tarrito a 40 px como icono (esta es la única ilustración de la pestaña).
- Dinámica: deslizar una fila de deuda hacia la izquierda revela «Ya pagué» (solo visual en la maqueta: un `transform` al tocar, no hace falta gesto real); «Deshacer» ya existe en la app.
- Arte: en Hoy y Deudas no hay ilustración; se pierde a propósito (decirlo en pros y contras).

## E3 · «Arte adelante» (Instagram)
Idea: la ilustración manda; el número vive sobre el arte; las deudas son tarjetas que se pasan de lado.
- Hoy: la tarjeta «Tu próximo pago» lleva el arte de fondo a sangre (la ventana existente, escalada a cubrir, con un velo degradado desde `--hero` al 85 % abajo hasta transparente arriba para que el texto se lea); rótulo 14, número 56, nombre y día 17; botón «Ya pagué» con `--apricot` y texto `--on-apricot`; puerta debajo. Las otras tarjetas como E1 (sin borde).
- Deudas: carrusel horizontal con `scroll-snap` de tarjetas de 86 % del ancho (una por deuda; a 320 también una visible), cada una con franja superior de 6 px del color de su anillo (`--ring-1`…`--ring-6`), nombre, saldo 32 px, «toca pagar el 15», barra fina de avance, y su ilustración chica abajo a la derecha (el arte que ya tiene la fila, si existe; si no, sin arte). Debajo del carrusel, «Tu plan» como hoy.
- Tu plata: «Lo que te queda» con el arte de la mesa a sangre, igual que Hoy.
- Dinámica: snap del carrusel; al bajar, el arte de fondo se mueve 10 px más lento que la tarjeta (parallax con `transform` en scroll); con reducir movimiento, nada.
- Arte provisional: se reusa el arte existente estirado; el definitivo lo genera ChatGPT. Escribir el prompt (día y noche, 780×480, paleta del arte, misma ventana y mesa, sin texto) en NOTAS.md.

## Qué entrega cada maqueta
- `scratchpad/maq-E{n}/app/` (la copia modificada), `scratchpad/maq-E{n}/capturas/` con `hoy|deudas|plata-{390,360,320}-{dia,noche}.png` sacadas con `scratchpad/shot.py` (Chromium) y, si corre, también con `MOTOR=webkit`.
- `scratchpad/maq-E{n}/NOTAS.md`: qué cambió (archivo y función), pros y contras, cuánto costaría llevarlo a la app (horas, con pruebas), qué pruebas del repo se romperían (nombres), qué textos nuevos (si hay), prompt de arte (si hay), «no comprobado en iPhone», errores de consola y desbordes medidos.
