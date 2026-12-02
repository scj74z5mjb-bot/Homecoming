# «Terminás» con un pago sin respuesta de «¿A qué deuda fue?»: cruce con los votos (Tablero, 2 dic 2026, 04:45Z = 10:45 p. m. del 1 dic, hora de Costa Rica)

Fuentes leídas a esta hora:
- `revision/2026-12-02-k261-cuarta/INFORME.md`, sección 5 (Revisión 3, sobre 4552470f, con revisor).
- `docs/HOMECOMING-v7-SPEC.md` en la punta de lni42k f366e3c4 (bajado a las 04:43Z): 6v8.108 (convención 6 con K207, líneas 9417 a 9434), 6v8.113 (K236), 6v8.42 punto 2 (116-Q57), las líneas de 116-Q56 (7238 y 7239) y las filas K169, K207 y K303 de PENDIENTES.

## El caso (fila K320)

Estado `varias_reparte`, con ₡33,424 escritos (camino 1: la app pregunta). Ya se pagaron ₡15,000 y las filas piden ₡23,424 más.
- Si la persona cierra la pregunta sin contestar, la caja dice «Terminás todo este mes».
- Si contesta Préstamo o Tarjeta, la caja dice «Terminás todo en 1 mes».
- En los tres casos no sale ningún aviso.
- Revisión 3 lo lee como confuso, no como falso. Si la persona paga lo que pide Hoy, las deudas sí quedan en cero este mes. El revisor lo pone en «media». Ya pasaba antes de K298 (con K298B=0 da lo mismo). Sale en 1 de 24 estados con pregunta.

## Votos y reglas que tocan «Terminás»

| Voto o regla | Qué dice | ¿Cubre el caso? |
|---|---|---|
| K207, «No avisar hasta saber» (Wil, 30 nov 19:27:29Z) y la convención 6 de 6v8.108 | Habla del aviso y de lo guardado en Armá tu plan. Dice «No cambia nada más: ni las filas del paso 2, ni la fecha (`eq`)…». Línea 9426: «la frase habla del aviso y de lo guardado, no de la caja «Terminás»». | No. Deja la caja fuera a propósito. |
| 6v8.113, K236 (Wil, 30 nov 23:27:37Z, «Sí, antes de la beta») | Arregla el mismo síntoma («Terminás todo este mes» mientras una fila todavía pide plata), pero solo en el modo «cubierto» con A vacía. El punto 3 dice que «pregunta» no cambia. | No. Es la misma clase de error, en otro modo. Es el precedente más cercano. |
| 116-Q56 con K104 (Wil, 15 nov 20:06Z) | «Lo que se debe» se mide con el mismo cálculo que dice «Terminás». | No. Dice cómo se mide el monto, no qué dice la caja sin respuesta. |
| 116-Q57 y K169 (Wil, 29 nov 08:16:28Z, «Después de la beta») | El desacuerdo de fondo entre «Terminás» y `clears` (interés anotado mayor que el pago, céntimos) va después de la beta. | No. Otra causa. Muestra que un desacuerdo de la caja se votó como «después», pero no nombra la pregunta sin respuesta. |
| K303 (candidata a «después», espera a Wil) | `planEndQ0` del paso 5 cuenta sin la respuesta lo pagado a deudas quitadas. No se ve (588 de 588). | No. Otra causa, y no se ve. |

## Lectura de Tablero

Ningún voto cubre el caso. K207 deja la caja fuera a propósito. K236 arregló el mismo síntoma solo en «cubierto». Que la caja espere la respuesta sería un cambio de comportamiento (regla 1). Encaja en la regla 8 a: algo confuso sobre la plata. Las salidas posibles son una tarjeta a Wil o «después de la beta». Las dos las decide Wil.
