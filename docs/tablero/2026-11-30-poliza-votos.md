# La póliza: votos y filas (Tablero, 30 nov 2026, 15:58Z)

Pedido de la directora (15:52Z), después del mensaje de Wil de las 15:51:36Z. Fuentes leídas: `docs/HOMECOMING-v7-SPEC.md` en lni42k (fetch a las 15:55Z), `docs/PENDIENTES.md` y `docs/tablero/para-el-libro.md` en claude/tablero. `docs/DECISIONES.md` no tiene la palabra «póliza». No leí los chats viejos: un voto que solo está en un chat no sale aquí.

## Lo que Wil escribió hoy
30 nov 15:51:36Z (cmsg_0133ZathTTJuAGqCPyYETvPGTNcU6WCLW7UFZaA41QWxih): «No entiendo por que seguimos con el tema de la poliza, revisa los votos pasados y temas acerca de esto, las cuotas en costa rica incluyen la cuota de la poliza, por ejemplo: el banco te prestó para una casa, es obligatorio tener una poliza, si uno paga menos o solo la cuota del prestamo, queda moroso. Solo las tarjetas no incluyen poliza por temas de obviedades»

## Votos con palabras y hora (en orden)
| Fecha y hora | Qué decidió Wil | Dónde está |
|---|---|---|
| 15 oct 18:27:56Z | «Ya pagué» no repite la póliza en el segundo pago del mes: «Arreglar» | spec, línea 1425 (8e) |
| 16 nov 14:05Z | K108 «Si dele»: aviso provisional de que la póliza se baja a la cuota (lo reemplazó el voto de las 19:31:58Z) | spec 6v8.25; fila K108 (hecho) |
| 16 nov 19:31:58Z | La póliza tiene que ser menos que la cuota: «A. No guardar y avisar» | spec 6v8.25 y 6bu.16 (esta trae «Wil, 07:23:03Z», sin fecha en la línea) |
| 16 nov 20:44:23Z | Texto del aviso de póliza mayor que la cuota: «Con el porqué» | spec 6v8.24; fila P151 (hecho); libro, 16 nov |
| 16 nov 21:31:36Z | `ins_bad` en inglés: «Sí, con installment» | spec 6bu, tabla de textos |
| 24 nov 22:12:21Z | P210, un pago menor que la póliza que falta: «Guardar lo que alcanza» (cubre primero la póliza; lo que falte queda pendiente del mes) | spec 6v8.78 punto 9; fila P210 |
| 24 nov 22:13:05Z | Mensaje, no voto: «con lo de la poliza hay que hacer un cambio, en costa rica una vez que la aceptas es parte de la cuota total» | fila P210; libro, 24 nov |
| 24 nov 22:13:46Z | Idea, no voto: «simplificar mate y quitar póliza y que sea solo un valor contable…» | fila P210; libro |
| 24 nov 22:14:57Z | «¿Cómo cuenta la app la póliza de un préstamo?»: «Parte de la cuota, como hoy». La idea de quitarla quedó descartada | spec 6v8.78 «Decidido: la póliza»; libro, 24 nov |
| 30 nov 15:51:36Z | El mensaje de arriba. Lectura de la directora, no palabra de Wil: elige la lectura 1 de la convención 3 de K179 | fila K179 |

## Filas abiertas que nombran la póliza
- **K179** (convención 3 de 6v8.108): la lectura 1 (el pago cubrió el interés y la póliza del mes) es la que sigue a «Parte de la cuota, como hoy». La lectura 2 (solo capital) cobraría la póliza otra vez. Con el mensaje de hoy, el Constructor construye la lectura 1 (según la directora).
- **K202**: el paso 5 con el pago de la bienvenida; va junto con K179.
- **P210**: «Guardar lo que alcanza» se votó a las 22:12:21Z, antes del «Parte de la cuota» de las 22:14:57Z. Según el spec (6v8.78), la regla ya trata la póliza como parte de la cuota (puntos 4 y 9).
- **P038**: solo nombra la prueba bu_poliza, que pasa.

## Lo que Tablero no encontró
Ninguna fila abierta dice que la póliza va aparte de la cuota en un préstamo, ni que una tarjeta lleva póliza. Esto es una lectura de los textos de las filas y del spec. No lo comprobé contra el código.
