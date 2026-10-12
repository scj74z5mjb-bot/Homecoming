# En el sitio del BCCR: leer los términos del servicio web (y, si dejan, pedir el token) y ver la tasa máxima del II semestre 2026 (el antiguo cuadro 5508).

Nombre: El sitio del BCCR
Type: task
Blocked by: —
Lo lleva: Wilmer. Diseño le da los pasos (`propuesta-spec-X1-tipo-de-cambio.md` §2, «Lo que te pido que abrás, en este orden»).
Frena: que la función del tipo de cambio use el BCCR (si los términos no dejan, usa solo Hacienda, sin token). La tasa máxima confirma en la fuente oficial el tope de «No la sé» que ya está en la app (regla 10, pulido).

## Question

En el sitio del BCCR: leer los términos del servicio web (y, si dejan, pedir el token) y ver la tasa máxima del II semestre 2026 (el antiguo cuadro 5508).

## Contexto

- **El orden lo decide Diseño.** X1 §2 (l. 82) dice «Los términos, antes que nada». X1 §6 los pone como «Tarea tuya, no decisión, en este orden (con X1-a «a» o «b»)». Leerlos antes deja decidir X1-a («Tipo de cambio», 22) sabiendo si el BCCR se puede usar. Por eso este paso ya no espera al 22 (tercera revisión del mapa, 12 oct, noche).
- **La tasa máxima (libro, fila X1; spec de App, «Wilmer, ahora (1)»):** la app usa 36,48 % en colones y 30,11 % en dólares (`RATE_CAP`), tomados de cuatro medios porque el cuadro no abrió desde los chats. El libro: «Preguntarle si ya lo mandó». Desde el 1 nov 2025 los enlaces viejos a los cuadros no funcionan (X1, «Lo que queda de la X1 original»).
- El token va como variable de entorno del sitio en Netlify. Nunca en el chat.
- Otra salida que da X1 §2: que Wilmer agregue los dominios del BCCR a la red del entorno para que los chats lo lean ellos.
