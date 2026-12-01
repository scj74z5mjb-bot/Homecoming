# K258 · Las formas del Constructor y los votos (1 dic, 7:5x a. m. CR)

Pedido de la directora (13:45:22Z). Formas: `constructor/2026-12-01-k258/FORMAS.md` (13:45:13Z, medida sin revisión, generador del Constructor). Spec leído en lni42k, punta f5e22e38. Leí la tarjeta 6 (cmsg_0133ZathTTJuAGqCPyYETvPG7mg3KJdW6Gv8ffKsQfK5Wc) y la tarjeta de K267 (cmsg_0133ZathTTJuAGqCPyYETvPGHKW4kbYEp3KtQFJRJw7t12). El cruce anterior está en `2026-12-01-k258-interes-a-mano-votos.md`.

## Respuesta corta
1. **Ningún voto decide la forma de ninguno de los dos huecos.** La tarjeta 6 que Wil votó dice, en la opción 3: «Hay que definir dos reglas nuevas, medirlas y traerte otra tarjeta.» Por la letra del voto, las dos reglas van a tarjeta.
2. **1A choca con el voto de las 08:45:36Z.** 1A no toca el saldo. Eso es la opción 2 de la tarjeta 6, «Arreglo a medias antes» («El saldo no cambia…»), y Wil no la eligió. 1A solo queda como mención en la tarjeta, no como opción.
3. **1C choca con el voto de las 07:32:45Z** («respetando el interés que la persona anotó»). Cuando lo escrito es menos que lo estimado, 1C baja el saldo por lo estimado, no por lo escrito.
4. **1B y 1D dan el mismo saldo** (los 116 estados con lo escrito menor que lo estimado incluidos, según FORMAS.md). Solo cambia el interés del mes en esos 116:
   - 1B cuenta lo estimado, como votó Wil en K267 a las 13:41:08Z.
   - 1D cuenta lo escrito, como dice el voto de las 07:32:45Z.

   Esa diferencia es la decisión de Wil.
5. **1D (y 1B) cambian lo guardado del «Ya pagué».** Ningún voto lo prohíbe por la letra, pero cambia lo que se ve contra dos reglas que Wil leyó o aprobó (detalle abajo): el historial y «Intereses en {año}» mostrarían otro interés que el escrito, y suben las horas de ese pago. La tarjeta tiene que decirlo con una cifra.
6. **Hueco 2: 2A sale de U2 regla 2 con la lectura 1. 2B choca con la letra de U2.**
   - 2A: si lo escrito es el interés del mes, lo que falta es 0.
   - 2B: vuelve a proponer interés después de que la persona dijo el del mes.

## Hueco 1 · el saldo
| Voto | Hora y palabras | Qué toca | ¿Decide la forma? |
|---|---|---|---|
| V5, 6v8.108 convención 2 | Wil, 29 nov 18:46:15Z, «Sí, ya lo tiene restado» | El saldo de Armá tu plan ya tiene restados los pagos pre:1. Es el supuesto del Constructor para «el saldo queda alto» con la lectura 1. | No. Dice de dónde parte el saldo, no cómo baja. Si V5 no valiera, 1A sería la buena (lo dice el Constructor). |
| Convención 3 (6v8.108) | Wil, 30 nov 15:51:36Z, lectura de la directora: «Cubrió interés y póliza» | El pre:1 cubre el interés y la póliza del mes. Con la lectura 1, el banco aplicó primero el interés de los pre:1, así que en el «Ya pagué» fue más a capital. | No. Apunta a que el saldo baje (1B, 1C, 1D), sin elegir entre ellas. |
| Convención 4 (6v8.108) | Decidida con la 3; la tarjeta decía «el pago guardado no se reescribe: horas e historial quedan como hoy» | La partición de los pre:1 se calcula cada vez y no se guarda. | No. Habla de los pre:1. Que 1D baje «las copias» es partición calculada, y la convención 4 lo permite. Pero 1B y 1D guardan en el «Ya pagué» nuevo otro interés que el escrito. No es reescribir un pago viejo, pero las horas y el historial de ese pago dejan de ser «como hoy». |
| U2 regla 2 | Wilmer, 6 oct, «opción A» | «ni se cuenta dos veces ni se pierde» | No. Pide el resultado (el mes cuenta el interés una vez), y eso lo cumplen 1D siempre y 1B cuando lo escrito llega a lo estimado. |
| U2 regla 9 | Wilmer, 6 oct, «opción A» | «Los pagos viejos no se recalculan… Deshacer sigue devolviendo `principalOf(pago)`, exacto.» | No. 1B y 1D cumplen solo si el capital nuevo queda guardado en el pago, para que Deshacer devuelva lo justo. Si se calcula cada vez sin guardarlo, Deshacer no devuelve lo que bajó. |
| 6v8.116 (K250, V7) | Arreglo cubierto por U2 regla 2 y 8e.4, sin tarjeta | Los pre:1 de una deuda se parten juntos, «ni se cuenta dos veces ni se pierde» | No. Es el mismo resultado que U2 regla 2. |
| 8e.1 H1 regla B | Wil, 15 oct 18:39:18Z, «BBBBBBaby» | El mes 1 termina en «el saldo de hoy» (con el pago completo). Los intereses del mes 1 son «los ya anotados más los que faltan». | No. Usa el saldo que deje la forma. Con 1A el saldo queda alto y «Terminás» va un mes después en 2 de 296. Con 1B, 1C o 1D, un mes antes en 50 a 55 de 296. |
| 6t.4 y 6t.5 punto 3 | Wilmer, 28 oct, «B» | `dueMin` sobre el `start` del mes = saldo de hoy + capital pagado este mes | No choca. Con 1B o 1D el saldo baja X y el capital del pago sube X, así que `start` queda igual. Lectura mía, sin medir. |
| Tarjeta K257 y K258 | Wil, 1 dic 07:32:45Z, «2. Antes de la beta» (cmsg_0133ZathTTJuAGqCPyYETvPG8sbPkeXMnrcwZeRSVBC3PG) | «Se arregla respetando el interés que la persona anotó» | Descarta 1C (baja por lo estimado, no por lo escrito). Con lo escrito menor que lo estimado, la letra apunta a 1D: el mes cuenta lo escrito. |
| Tarjeta 6, opción 3 | Wil, 1 dic 08:45:36Z, «3. Arreglo entero antes» (cmsg_0133ZathTTJuAGqCPyYETvPG7mg3KJdW6Gv8ffKsQfK5Wc); 08:44:47Z: «necesito que la mate esté cerrando» | Arreglo entero = corrige también el saldo. La opción 2 («El saldo no cambia») no la eligió. | Descarta 1A. Por la letra, las dos reglas vuelven a Wil en otra tarjeta. |
| K267 | Wil, 1 dic 13:41:08Z, «1. Sumar lo que falta, como hoy» (cmsg_0133ZathTTJuAGqCPyYETvPGHKW4kbYEp3KtQFJRJw7t12) | Interés anotado menor que el de la app: el plan cuenta el estimado, porque «El banco cobra ese interés aunque la persona escriba ₡0». La opción dice «K257 aplica solo si lo anotado llega al interés». | No por la letra: es el caso de K257 (un pago, sin pre:1). Pero el porqué del voto choca con 1D en los 116 estados con lo escrito menor que lo estimado: ahí 1D cuenta lo escrito y 1B cuenta lo estimado. Si la tarjeta no lo muestra, se repite lo de K257: un caso que la tarjeta no le enseñó. |

### ¿1D choca con algún voto por cambiar lo guardado o el historial?
Por la letra, no hay un voto que diga «se guarda lo que la persona escribió». Lo que más se acerca:
- **6bf.1, reglas aprobadas por Wil** (6 nov, «Intereses en {año}»):
  - «De dónde sale: de los pagos anotados, tal como quedaron guardados (lo que la persona escribió o lo que la app estimó con la tasa y la persona dejó).»
  - «cada pago aporta los intereses que ya se ven en su fila del historial».

  Con 1D, lo guardado ya no es «lo que la persona escribió»: esa frase deja de ser cierta para ese pago. La cifra del año y la fila del historial cuadran entre sí, pero no con el número que la persona escribió.
- **El historial de pagos de cada deuda** (punto 2 de la lista de v7.25 en el spec, «Historial de pagos de cada deuda»): cada fila muestra el total, cuánto bajó la deuda y los intereses. Con 1D, la fila de ese «Ya pagué» dice un interés menor y una baja mayor que lo que la persona escribió. El Constructor no lo midió en pantalla.
- **Convención 4:** la tarjeta de la convención 3 le dijo a Wil «horas e historial quedan como hoy». Era sobre los pre:1, no sobre el «Ya pagué», pero es lo último que Wil leyó sobre el historial. Con 1D, las horas de ese pago suben (cuentan el capital, P12).

Lectura de Tablero: no es un choque con un voto. Es algo que Wil no vio y que se ve con la plata, así que entra en la tarjeta por la regla 8 (a). Hay que medirlo antes de postearla (fila del historial, «Intereses en {año}», horas, Deshacer), con una cifra.

## Hueco 2 · lo que propone el siguiente «Ya pagué»
| Voto | Hora y palabras | Qué toca | ¿Decide la forma? |
|---|---|---|---|
| U2 regla 1 y regla 2 | Wilmer, 6 oct, «opción A» | El campo arranca con «interés del mes (saldo al inicio del mes × tasa) menos la suma de `interest` de los pagos regulares de esa deuda y ese mes», «ni se cuenta dos veces ni se pierde» | Con la lectura 1 (lo escrito es el interés del mes), lo que falta es lo escrito menos lo ya anotado, o sea 0. Eso es 2A. 2B usa «la base de hoy». U2 regla 1 dice «saldo al inicio del mes», no de hoy, y U2 regla 2 pide no cobrar dos veces. 2B propone interés otra vez en 175 de 296, después de que la persona dijo el del mes. Choca con la letra de U2. |
| 8e.4, «"Ya pagué" no repite la póliza» | Wil, 15 oct 18:27:56Z, «Arreglar» | El campo arranca con «la póliza que falta este mes… La persona lo puede cambiar como siempre.» | La parte de la póliza de 2A (la que falta en 0) es la misma regla. |
| V5, convención 2 | Wil, 29 nov 18:46:15Z | El interés y la póliza de los pre:1 cuentan como ya anotados en el campo (V1) y en la póliza que falta (V2) | Sostiene que el campo resta lo de los pre:1. Con 1D, lo de los pre:1 queda ajustado y 2A sale de la cuenta. |
| Tarjeta 6, opción 3 | 08:45:36Z | Contexto: «hace que el siguiente «Ya pagué» proponga ₡2,831 de interés de más». Wil votó arreglarlo entero. | 2A es la única que deja de proponer de más (0 de 296, por regla). Igual va a la tarjeta por la letra de la opción 3. |

## Lo que falta antes de la tarjeta
- **Medir 1D en pantalla:**
  - la fila del historial de ese «Ya pagué»;
  - «Intereses en {año}»;
  - las horas;
  - Deshacer, que tiene que dejar el saldo exacto.

  También decir si el capital nuevo queda guardado en el pago. Sin eso, la tarjeta no puede decir qué ve la persona.
- **Contar los 116 estados con lo escrito menor que lo estimado**, con un caso fijo. Es donde 1B y 1D se separan y donde pesa K267. Las cifras son de un generador del Constructor: no dicen cuántas personas lo ven.
- **Cada cifra de la tarjeta dice de qué fila sale**, por la lección de los 367 de K257.

## Cómo llegué aquí
- Supuse que «lectura 1» sigue siendo la del cruce anterior (la letra de 07:32:45Z), como dicen FORMAS.md y la fila.
- Que 6t.4 no choca es una cuenta mía (saldo − X, capital + X), sin medir.
- Lo de K267 es una lectura del porqué de la tarjeta («El banco cobra ese interés»), no de su letra, que es solo para K257.
- No leí el código ni corrí nada: solo spec, FORMAS.md, LEEME.md y las tres tarjetas.

## Corrección (14:08Z)
El Constructor contó otra vez (`constructor/2026-12-01-k258/CASO-FORMAS.md`): lo escrito menor que lo estimado son **121 de 296**, no 116. Tablero citó el 116 de FORMAS.md. En los 121, 1B cuenta lo estimado y 1D lo escrito (121 de 121); en 94 de los 121, 1D da menos interés del mes que 1B. La tarjeta de las 14:07:58Z (cmsg_0133ZathTTJuAGqCPyYETvPGWSrjZeysXhL9uFviGkZkbE) eligió «lo mayor», como K267, y no cita el 116.
