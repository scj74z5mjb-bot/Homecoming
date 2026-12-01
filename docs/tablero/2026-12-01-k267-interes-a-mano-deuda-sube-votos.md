# K267 · K257 con un interés escrito a mano menor que el propuesto y el aviso «la deuda sube»: cruce con los votos (1 dic, 4:35 a. m. CR)

Pedido de la directora (relay de 10:29:42Z). Fuentes: el mensaje del Constructor de 10:29:30Z (según la directora) y el final de `constructor/2026-12-01-k257-forma-capital/LEEME.md` («La deuda sube» contra el plan). Es una medida del Constructor y no tiene revisión. Los votos los leí en el spec de la punta `origin/claude/project-thread-lni42k` (fetch de las 10:00Z). Todo esto es lectura de Tablero, no palabra de Wil.

## El caso fijo (reloj 13 nov)

- Tarjeta de ₡353,524 al 36 %, con mínimo ₡5,000. El interés del mes es ₡10,606.
- «Ya pagué» de ₡5,000 con el interés escrito a mano en ₡0. Respuesta «No, me falta pagar». Pago al mes: ₡25,000.
- La hoja dice «…Si no pagás más este mes, la deuda sube» antes y después de editar el interés (480 de 480, en las dos apps).
- **Punta:** el plan cuenta el interés estimado (₡10,605.72). Fin del mes ₡339,129.72, 19 meses.
- **K257 nueva:** el plan cuenta ₡0. Fin del mes ₡328,524, 18 meses. Con ₡2,500 escritos: ₡331,024 y 19 meses.
- Al azar: la punta cuenta el interés que dice la hoja en 60 de 240 pares (los que tienen un pago al mes mayor que lo pagado). K257 nueva lo cuenta en 0 de 240.

**La pregunta:** ¿el plan usa el interés que escribió la persona, o suma lo que falta hasta el interés estimado, como hoy?

## Los votos que tocan esto

| Voto | Palabras y hora | Qué dice para el caso |
|---|---|---|
| **K257, tarjeta cmsg_…8sbPkeXM** (6v8.121) | Wil 1 dic 07:32:45Z, «2. Antes de la beta». La opción: «Se arregla respetando el interés que la persona anotó. Cambia cifras en 367 de 6,741 estados medidos.» El spec agrega: «Con este voto cambia una parte de 8e.1 B». | **Por la letra va hacia K257 nueva:** respetar ₡0. Pero el caso de la tarjeta era otro: ₡30,000 pagados, que llegan al mínimo y pasan el interés. En ese caso no salía «la deuda sube». La cifra de la tarjeta además estaba mal (367 de 6,741 con S directo; 71 de 8,302 con load()). |
| **U2, opción A** (l. 1566) | Wil 6 oct | «Intereses incluidos» arranca con el interés calculado, no con 0. «Una línea manda al estado de cuenta (tarjeta) o al comprobante (préstamo).» El campo se puede editar, así que la app supone que la persona escribe lo que dice su papel. **Ni a favor ni en contra:** no dice qué hace el plan con lo escrito. |
| **`pay_int_over`** (l. 1628, U2 opción A; aviso afuera en 65-P1 A, l. 2462) | Wil 6 oct (texto corregido); la tabla de pruebas, punto 17, pide que diga «Si no pagás más este mes» | «Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube.» **Va hacia la punta.** La pantalla le dice a la persona que la deuda sube, y K257 nueva hace que el plan no la suba. La pantalla y el plan se contradicen. |
| **U2 regla 2** (l. 1574) | Wil 6 oct | «Pendiente de interés … ni se cuenta dos veces ni se pierde.» Habla del campo de «Ya pagué», no del plan. **No lo cubre por la letra.** Por el espíritu va hacia la punta: con K257 nueva, el interés que la app calcula y que la persona no escribió se pierde del plan. |
| **8e.1 B** (l. 1412) | Wil 15 oct 18:39:18Z, «BBBBBBaby» | En la rama «con algo que falta» dice: «menos el interés del mes que todavía no se anotó (el de su base F1 …, menos el ya anotado)». **Va hacia la punta:** suma lo que falta hasta el estimado. El voto de 07:32:45Z cambia esta parte, así que manda el voto más nuevo, si lo cubre. |
| **6t.4 B y 6t.8 A** | Wil 28 oct 07:02:30Z y 20:19:01Z | Con «No, me falta pagar» el pago «se guarda como lo escribiste y queda pendiente lo que falta (como hoy)». **Ni a favor ni en contra:** dice que el pago se guarda tal cual, no qué interés cuenta el plan. |
| **K258, opción 3** | Wil 1 dic 08:45:36Z, «3. Arreglo entero antes». Ese mismo minuto, a las 08:44:47Z: «Yo necesito que la matemática esté bien … que los usuarios no tengan que preocuparse». | K258 es otro caso (interés escrito a mano después de pagos `pre:1`). El voto no aprueba ninguna regla de cálculo. Lo que sí dice es el criterio de Wil: que la cuenta cierre. **No cubre el caso.** |

## En una frase

**Ningún voto lo cubre solo.** La letra del voto de 07:32:45Z apunta a respetar el ₡0 escrito, pero el aviso «la deuda sube» (U2 opción A, 6 oct) apunta a lo contrario en la misma pantalla, y la tarjeta que Wil votó no mostraba ese caso. Son dos votos que chocan, y por eso va a tarjeta (regla 8, c).

## Para la tarjeta

- Opción a, «respetar lo escrito»: el plan cuenta ₡0 (18 meses). Para que la pantalla no mienta, el aviso tendría que cambiar o no salir con el interés editado. Eso sería texto o vista: otro voto.
- Opción b, «como hoy»: el plan suma lo que falta hasta el estimado (19 meses) y el aviso queda cierto. K257 se aplica solo cuando lo anotado llega al interés (la forma «con capital» más esta condición). Sin texto nuevo.
- Conviene decirle a Wil que la cifra de la tarjeta de K257 era falsa (71 de 8,302, no 367 de 6,741) y cruzar esto con K258, que también es interés escrito a mano.

## Voto (1 dic 13:41:08Z)

Wil votó por botón «1. Sumar lo que falta, como hoy»: el plan cuenta el interés estimado (19 meses), el aviso queda cierto y K257 aplica solo si lo anotado llega al interés. Sin texto nuevo. Lo transmite la directora (relay 13:41:19Z); Tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGHKW4kbYEp3KtQFJRJw7t12 (13:38:40Z), leída por Tablero a las 13:43Z: la pregunta y las opciones cuadran.
