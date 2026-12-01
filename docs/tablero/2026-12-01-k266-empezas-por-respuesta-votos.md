# K266 · «Empezás por» del paso 5 antes de «Listo»: ¿fue votada la viñeta de la convención 6? (1 dic, 3:24 a. m. CR)

Pedido de la Revisión de matemática (relay de 09:21:12Z): cruzar si fue votada la segunda viñeta de 6v8.108 convención 6. Fuente: `revision/2026-12-01-k251-construida/INFORME.md`, hallazgo (c). Votos leídos en el spec de la punta `origin/claude/project-thread-lni42k` ff4fadd1, fetch 09:15Z. No leí el código. Esto es lectura de Tablero, no palabra de Wil.

## El hallazgo

En el paso 5, después de contestar «¿A qué deuda fue?» y antes de «Listo» (respuesta sin guardar), «Empezás por» puede nombrar otra deuda que la de después de «Listo». Pasa en 6 de 175 respuestas y en 5 de 76 estados, y en pantalla se vio en 4. Según el revisor, la causa es que g5, more0 y m5 no reciben la respuesta y e5 sí. Es de antes de K251.

## La viñeta

6v8.108, convención 6 («Cuándo se aplica»), segunda viñeta: «En Armá tu plan, desde que hay respuesta, con la respuesta que vale con el monto que se prueba (`wizToAt`, K104).»

| Pregunta | Respuesta | De dónde |
|---|---|---|
| ¿Wil votó esa viñeta en una tarjeta propia? | **No.** | El spec dice al final de la convención: «*(Viñetas 1, 2 y 4: del voto y de reglas votadas (U2, 116-Q56 con K104).)*». La viñeta sale de reglas votadas; no es un voto aparte. |
| ¿De qué votos sale? | Del voto de la convención («Sí, ya lo tiene restado», Wil 29 nov 18:46:15Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGCfo1BnZNAzHS5xWCPGqEqc) y de 116-Q56 (Wil aprobó la tarea corta el 15 nov 20:06Z: «lo que se debe» se mide con el mismo cálculo que dice «Terminás»). | spec l. 9388 y l. 7237 |
| ¿Hay un voto directo que cubra el arreglo? | **Sí: F6 A.** Wil 15 oct 04:35Z, «A · Misma deuda»: «Lo de más va a» sale de la misma base que «Terminás». «Lo mismo «Esa plata va a» de ¿Y si…? y «Empezás por» del paso 5». | spec l. 1300 |

## Lectura de Tablero

1. **Lo cubre F6 A como un error, y eso basta. No hace falta tarjeta.** F6 A pide que «Empezás por» del paso 5 salga de la misma base que «Terminás». Si e5 («Terminás») usa la respuesta y g5 («Empezás por») no la usa, salen de bases distintas: va contra un voto directo de Wil. Se arregla por la regla votada y se le avisa a Wil en una línea (regla 8).
2. La viñeta 2 de la convención 6 no es un voto de Wil. Es una regla que se deduce de votos. Refuerza la lectura, pero no sostiene sola el arreglo: lo sostiene F6 A.
3. No hay texto nuevo. Coincide con la clase que da el revisor.
