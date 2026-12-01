# K257 construida: los puntos b y c de la Revisión de matemática contra los votos (1 dic, 10:1x a. m. CR)

Pedido de la directora (16:03:09Z). Fuente: `revision/2026-12-01-k257-construida/INFORME.md` («Para decidir», puntos 2 y 3; 16:02Z). Spec leído en lni42k, punta 92c727b3: U2 (6 oct), 6t.4, 6t.5 y 6t.8, 8e.1 B, 6by.2 y 6v8.121 (puntos 1, 3 y 9). Tarjetas leídas: K257 y K258 (cmsg_0133ZathTTJuAGqCPyYETvPG8sbPkeXMnrcwZeRSVBC3PG) y K267 (cmsg_0133ZathTTJuAGqCPyYETvPGHKW4kbYEp3KtQFJRJw7t12). K258 no tiene voto todavía: la tarjeta de las 14:07:58Z espera a Wil.

## Respuesta corta
- **b (dos pagos a la misma deuda):** ningún voto la cubre sola. K267 pide «El aviso queda cierto», pero el aviso sale por la tabla de U2 (6 oct), que compara con el interés que falta anotar. El arreglo obliga a cambiar cuándo sale el aviso de U2, o a que K257 no actúe con dos pagos. Elegir entre las dos es de Wil: tarjeta por la regla 8 (c). Además, en 1 de los 5 estados «Terminás» se adelanta.
- **c (fila pagada con «Sí, era todo»):** lectura de Tablero, la cubre la letra de K267. La pregunta de la tarjeta era general, y su ejemplo es justo un pago que puede contestar «Sí, era todo». Choca solo con la línea de excepciones de 8e.1 B (15 oct), y K267, que es posterior y habla del mismo caso, la reemplaza. El arreglo va hacia más tarde y no tiene texto nuevo. Si la directora no acepta esa lectura, es tarjeta.

## b · Dos pagos a la misma deuda
**Qué pasa** (informe, punto 2): el primer pago lleva un interés escrito más bajo. En el segundo, la hoja avisa «la deuda sube» aunque lo pagado en el mes ya llega al interés: 20 de 86 estados con dos pagos. Con K257, el plan respeta lo escrito y baja la deuda: el aviso queda falso en 5 de 86 (9 pares). En uno, «Terminás» pasa de 49 a 45 meses.

| Voto | Palabras | Qué dice para b |
|---|---|---|
| U2 opción A, `pay_int_over` | Wilmer, 6 oct. Texto: «Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube.» | La tabla de U2 saca el aviso cuando «disponible < pendiente». El spec dice: «La tabla compara con el pendiente (regla 2), no con el interés del mes». Y que el aviso «sigue siendo verdadero también con pagos anteriores… «Si no pagás más este mes» cuenta lo ya pagado». Eso supone que los pagos de antes anotaron su interés. Con un interés escrito más bajo, el supuesto no se cumple. |
| U2 regla 2 | Wilmer, 6 oct | Pendiente = interés del mes (lo estimado) menos el `interest` anotado en el mes, «ni se cuenta dos veces ni se pierde». Mide lo anotado como interés, no el capital pagado. |
| K257 y K258 | Wil, 1 dic 07:32:45Z: «Se arregla respetando el interés que la persona anotó» | El plan respeta lo escrito. |
| K267 | Wil, 1 dic 13:41:08Z: «El plan cuenta el interés estimado (19 meses). El aviso queda cierto. K257 aplica solo si lo anotado llega al interés.» | 6v8.121 punto 9 lee «lo anotado» como la suma del mes. Con esa lectura, en b K257 actúa y el aviso queda falso. La tarjeta mostraba un solo pago y no dice si «lo anotado» es el mes o el pago. |
| 6t.4 y 6t.8 | Wilmer, 28 oct | No tocan el aviso ni el interés. |
| 8e.1 B | Wil, 15 oct 18:39:18Z | Habla del final del mes 1 y no del aviso. |

**Lectura:** K267 pide el resultado («El aviso queda cierto») y no dice la forma. Hay dos arreglos y cada uno toca otro voto:
- **Que el aviso mire todo lo pagado en el mes:** cambia cuándo sale `pay_int_over`, que sale de la tabla de U2. Sin texto nuevo.
- **Que K257 cuente pago por pago:** cambia la lectura de «lo anotado» de 6v8.121 punto 9. El plan vuelve a contar lo estimado.

Elegir entre las dos es de Wil (regla 8 c). Es también algo falso sobre la plata (regla 8 a), y en 1 de 5 adelanta «Terminás». Antes de la tarjeta, medir los dos arreglos (X de Y y el caso de 49 a 45).

## c · Fila pagada con «Sí, era todo» y el interés escrito más bajo
**Qué pasa** (informe, punto 3; ya pasaba en f5e22e38): con «Sí, era todo», si el interés escrito a mano es más bajo y el pago no llega al interés del mes, la hoja avisa «la deuda sube» y el plan baja la deuda sin contar el interés. Es el caso de K267 con «Sí»: ₡348,524 y junio 2028. Contando el interés quedaría en ₡359,129.72 y julio 2028. Pasa en 54 de 400.

| Voto | Palabras | Qué dice para c |
|---|---|---|
| K267 | Wil, 1 dic 13:41:08Z | La pregunta de la tarjeta: «si la persona anota un interés menor que el que calcula la app, ¿qué interés usa el plan?». No depende de «Sí» o «No». El ejemplo de la tarjeta es «Ya pagué» de ₡5,000 con ₡0 escrito, en una tarjeta de mínimo ₡5,000. Ese pago llega a `dueMin`, así que la app le pregunta «¿Pagaste todo?» y la persona puede tocar «Sí» (6t.4 B). La opción votada: «El plan cuenta el interés estimado… El aviso queda cierto.» |
| U2 opción A | Wilmer, 6 oct | Sobre `pay_int_over`: «El saldo no sube (igual que hoy). Aquí la app y el motor se separan a propósito: el motor sí haría crecer la deuda, y el banco también.» Va en la misma dirección que K267. |
| 6t.4 B, «Sí, era todo» | Wilmer, 28 oct, 07:01:33Z; 6t.5 punto 7, «Sí, se corre», 13:16:24Z | «el pago se guarda como lo escribiste y la deuda queda pagada este mes con eso». Habla de lo que pide el mes («Lo que te queda»), no del interés del plan. Que «Terminás» se corra está votado. |
| 6t.8 | Wilmer, 28 oct 20:19:01Z | Cerrar la hoja es «No». No toca c. |
| 8e.1 B | Wil, 15 oct 18:39:18Z | La fila pagada termina el mes en «el saldo de hoy (… y su interés ya se anotó)». Y en «Excepciones»: «N2 (la app no le suma al saldo el interés que el pago no cubre)». Es lo que la app hace hoy en c. **Este es el choque.** |
| 6by.2 | Decisión de App (116-Q36), no de Wil | Suma el interés que falta solo si nada fue a capital. |
| 6v8.121 punto 3 | Spec, no voto | Deja fuera la rama de la fila pagada. |
| K258 | Sin voto (tarjeta de las 14:07:58Z) | La opción recomendada dice «El mes cuenta lo escrito o lo estimado, lo mayor (igual que tu voto de K267)». Va en la misma dirección que el arreglo de c. |

**Lectura:** la letra de K267 cubre c: la pregunta es general y el ejemplo de la tarjeta es un pago que puede salir por «Sí». La premisa de 8e.1 B («su interés ya se anotó») no se cumple cuando el interés escrito es más bajo. Su línea de excepciones describía lo que hacía la app el 15 oct, y K267 (1 dic) decide ese mismo caso después. 6by.2 y 6v8.121 punto 3 son del spec, no votos. El arreglo pone «Terminás» más tarde (junio a julio), no antes, y no trae texto nuevo. Por la regla 8, eso va sin tarjeta, con un aviso a Wil.
- **Dónde dudo:** la tarjeta de K267 no le mostró a Wil el camino «Sí», y el informe de K267 ya dijo una vez «La tarjeta de K257 no te mostró este caso». Si la directora quiere que nada vaya por una lectura, c va a tarjeta, con la cifra de 54 de 400 y el caso fijo.

## Cómo llegué aquí
- Leí la tabla de U2 y sus notas en el spec de 92c727b3. No leí el código.
- Supuse, por 6t.4 B, que un pago de ₡5,000 con mínimo ₡5,000 cumple `dueMin` y saca «¿Pagaste todo?». El informe lo confirma con su tabla («Sí, era todo», ₡25,000), pero no lo medí yo.
- «El motor sí haría crecer la deuda» de U2 es una nota del spec dentro de lo que Wil votó como opción A. No sé si Wil leyó esa nota.

## Corrección (16:05Z, la directora)
La lectura de c estaba mal. La opción de K267 se llama «1. Sumar lo que falta, **como hoy**». En la fila pagada, hoy el plan **no** suma lo que falta (8e.1 B y 6by.2). Así que «como hoy» no describe ese caso, y la letra no cubre c. Tablero leyó la pregunta de la tarjeta (general) y no el «como hoy» de la opción. c (K281) va a tarjeta. b (K280) también, con los dos arreglos medidos por la Revisión de matemática. Lección: leer la letra de la opción votada, no solo la pregunta.
