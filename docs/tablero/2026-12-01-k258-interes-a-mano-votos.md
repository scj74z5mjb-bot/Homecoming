# K258 · ¿Qué es «respetando el interés que la persona anotó»? Cruce con los votos (1 dic, 2:3x a. m. CR)

Pedido de la directora (08:21:51Z). El Constructor paró a las 08:21Z. El caso: hay pagos pre:1 a la deuda este mes (con su interés del mes ya puesto por la convención 3), y después la persona escribe a mano, en otro «Ya pagué», el interés y la póliza del banco.
- **Lectura 1:** lo escrito es el interés del mes. Los pre:1 pasan a capital lo que estimaron, hasta que el total del mes sea lo escrito. Lo mismo con la póliza.
- **Lectura 2:** lo escrito se suma a lo de los pre:1, como hoy. K258 no se arregla.

Spec leído en lni42k, c6617431. También leí constructor/2026-12-01-k257/LEEME.md y tablero/2026-11-30-poliza-votos.md.

## Los votos
| # | Voto | Hora y palabras | Letra que importa |
|---|---|---|---|
| V1 | U2, «Ya pagué» con el interés lleno, regla 2 | Wilmer, 6 oct: «opción A» (sin hora en el spec) | «Pendiente de interés = interés del mes menos la suma de `interest` de los pagos regulares de esa deuda y ese mes… ni se cuenta dos veces ni se pierde.» Dice qué trae el campo. U2 también dice que la persona lo cambia |
| V2 | 8e.4, «Ya pagué» no repite la póliza | Wil, 15 oct 18:27:56Z, «Arreglar» | El campo arranca con la póliza que falta. «La persona lo puede cambiar como siempre.» |
| V3 | 8e.1 H1 regla B | Wil, 15 oct 18:39:18Z, «BBBBBBaby» | El mes 1 del plan termina donde quedás. Los intereses del mes 1 son «los ya anotados más los que faltan» |
| V4 | La póliza es parte de la cuota | Wil, 24 nov 22:14:57Z, «Parte de la cuota, como hoy»; 30 nov 15:51:36Z, «las cuotas en costa rica incluyen la cuota de la poliza…» | La póliza va dentro de la cuota, una vez por mes |
| V5 | 6v8.108 convención 2 | Wil, 29 nov 18:46:15Z, «Sí, ya lo tiene restado» | «Lo ya anotado»: el interés y la póliza del pre:1 cuentan como ya anotados en el campo de «Ya pagué» (V1) y en la póliza que falta (V2) |
| V6 | 6v8.108 convención 3 | Wil, 30 nov 15:51:36Z (lectura de la directora: «Cubrió interés y póliza») | El pre:1 cubre el interés y la póliza del mes; `interest` = `estInterest(S0…)`, una estimación |
| V7 | 6v8.116 (K250) | Arreglo de error, sin tarjeta, cubierto por V1 y V2 | Varios pre:1 de la misma deuda se parten juntos: «ni se cuenta dos veces ni se pierde» |
| V8 | Tarjeta de K257 y K258 | Wil, 1 dic 07:32:45Z, «2. Antes de la beta» (cmsg_0133ZathTTJuAGqCPyYETvPG8sbPkeXMnrcwZeRSVBC3PG) | Contexto que leyó: «si escribe el interés del banco después de otros pagos a la misma deuda ese mes, se cuenta dos veces (K258)». Opción: «Se arregla respetando el interés que la persona anotó. Cambia cifras en 367 de 6,741 estados medidos.» |

## Lectura de Tablero
1. **La lectura 2 la descarta la letra de V8.** La tarjeta le dijo a Wil que en K258 el interés «se cuenta dos veces», y Wil votó que se arregla antes de la beta. Sumar lo escrito a lo de los pre:1, como hoy, deja K258 sin arreglar. Elegir la lectura 2 es no cumplir el voto.
2. **La lectura 1 es la única de las dos que arregla, y calza con las palabras de V8.** «Respetando el interés que la persona anotó» se lee como «lo que escribió es el interés del mes». V1 y V7 piden el mismo resultado: el interés del mes ni se cuenta dos veces ni se pierde. V2 y V4 piden lo mismo para la póliza: una vez por mes, dentro de la cuota. Así que la lectura 1 vale también para la póliza.
3. **¿Choca con V6?** No con lo votado. El pre:1 sigue cubriendo el interés y la póliza, que fue lo que Wil eligió. Lo que cambia es la cantidad: el `estInterest` de la convención 3 es una estimación, y cuando la persona anota el número del banco, la lectura 1 usa ese número. Es un caso que la convención 3 no consideró. El spec lo tiene que escribir antes del código, con la excepción a V6 y a V7 nombrada.
4. **Lo que no cubre V8:** el costo. Los «367 de 6,741» que leyó Wil son de fB, la forma de K257 (constructor/2026-12-01-k257/LEEME.md, «Con tu plan» y «Solo el mínimo» cambian: 367). La lectura 1 de K258 no está medida. V8 no le dijo a Wil cuántas cifras cambia K258 ni que toca la partición de 6v8.108 y 6v8.116.
5. **Conclusión.** La letra decide: la lectura 1. No hace falta tarjeta para elegir entre 1 y 2. Sí hace falta medir la lectura 1 antes de construir: cuántos estados cambian, si mueve «Terminás» y si hay casos raros (anotar más interés que la estimación; anotar 0). Si la medida sale chica, alcanza con una línea a Wil: K258 no estaba en los 367, se mide aparte y cambia X. Si sale grande, o mueve «Terminás» hacia antes, va a tarjeta por regla 8 (a).
