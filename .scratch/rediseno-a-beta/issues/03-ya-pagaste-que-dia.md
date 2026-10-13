# «¿Ya pagaste?»: ¿pregunta el día que le pagan a la persona o el día que vence cada deuda?

Nombre: ¿Ya pagaste?
Type: grilling
Status: resolved
Blocked by: —
Lo lleva: Diseño le pregunta a Wilmer; App lo pasa al spec (regla 1).
Frena: v7.68, y si va antes o después de U5.

## Question

«¿Ya pagaste?»: ¿pregunta el día que le pagan a la persona o el día que vence cada deuda?

## Contexto

- Libro BETA-YAPAGASTE. Wilmer, 6 oct: «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste».
- La síntesis del servidor de finerd dice «el día que vence» (`docs/investigacion/2026-10-05/finerd/servidor/SINTESIS-servidor.md`, rama de Diseño). En la app, «día de pago» es el día que le pagan a la persona.
- App, orden de versiones: si es el día que vence cada deuda, no depende de U5 y puede adelantarse. Si es el día que le pagan, hay que ver `payday:30` (hoy queda para después de la beta).
- El pase de Diseño ya la tiene en su lista de lo que espera a Wilmer.

## Answer

13 oct, 12:20 p. m. (kanban, tarjeta `dis-yapagaste-dia`): **A**, sin nota: pregunta el día que te pagan, una sola vez con los pagos de ese mes. Las palabras y el costo están en el libro, fila BETA-YAPAGASTE. Falta: App lo pasa al spec antes del código (regla 1), y la bienvenida tendría que preguntar el día de pago (hoy pone el 30 sin preguntar) con texto nuevo que Wilmer aprueba.
