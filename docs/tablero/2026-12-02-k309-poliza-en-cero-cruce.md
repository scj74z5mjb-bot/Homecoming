# K309 (HA): ¿el caso existe solo porque «Ya pagué» deja escribir ₡0 de póliza? (Tablero, 2 dic 2026, 05:40Z = 11:40 p. m. del 1 dic, hora de Costa Rica)

Fuentes leídas a esta hora:
- `docs/HOMECOMING-v7-SPEC.md` en la punta de lni42k 8439dd1e (bajado 05:21Z): 8e punto 4 (línea 1425), 6by (líneas 6438 a 6445 y 6520 a 6530), 6v8.78 punto 9 y «Decidido: la póliza» (líneas 9109 y 9113).
- `/mnt/project-files/tablero/2026-11-30-poliza-votos.md`.
- Los mensajes de Wil del 2 dic, de 05:33:34Z a 05:33:57Z, que la directora adjuntó.

## Lo que dijo Wil

- 30 nov 15:51:36Z: las cuotas en Costa Rica incluyen la póliza.
- 2 dic 05:33:34Z: «Ese voto de la póliza fue error, necesito que revises por que es continuo el problema tuyo que la póliza en costa rica se tiene que pagar SI O SI».
- 05:33:40Z: «Ya viene en la cuota».
- 05:33:57Z: «Entonces no podemos pensar en escenarios que no son posibles».
- Antes, a las 05:32:54Z, había tocado «1. Como hoy: suma la póliza» en la tarjeta de K309. Después retiró ese toque. No es un voto.

## Qué dice el spec de la hoja «Ya pagué» en un préstamo con póliza

- La hoja tiene un campo «Pólizas y cargos incluidos» (`pIns`). Arranca con la póliza del mes. Si ese mes ya hay un pago normal, arranca con la póliza que falta (8e punto 4, Wilmer, 15 oct 18:27:56Z, «Arreglar»).
- **La persona puede cambiar ese campo a mano, y puede dejarlo en ₡0.** El spec lo usa en sus casos de prueba:
  - 6by, línea 6443: «Préstamo ₡300,000 al 36 % con póliza ₡1,500, fila ₡15,000, póliza escrita ₡0».
  - 6by, línea 6526: «En «Ya pagué» para el préstamo se escribe ₡18,000 de interés y ₡0 de póliza».
- El spec lo trata como algo que pasa: «lo que escribió es lo que cobró el banco» (línea 6441).
- No encontré ninguna regla que impida escribir menos póliza que la del mes cuando el pago la alcanza.

## Lo que dicen los votos de la póliza

- «Guardar lo que alcanza» (Wil, 24 nov 22:12:21Z, 6v8.78 punto 9): «cada pago y cada parte cubre primero la póliza que falta, después el interés que falta, y lo que queda es capital». Es la regla de P210 (pagos de «Anotar un pago extra» con plata del mes y el reparto). Para «Ya pagué» el punto dice: «Es lo mismo que guarda «Ya pagué» si la persona escribe esa póliza en el campo «Póliza»». O sea, en «Ya pagué» manda lo que la persona escribe.
- «Parte de la cuota, como hoy» (Wil, 24 nov 22:14:57Z): «la póliza viene dentro de la cuota y sale de ella cada mes».

## Respuesta

- **Sí. El caso HA existe solo porque «Ya pagué» deja escribir ₡0 de póliza, o menos que la del mes, con un pago que sí la alcanza.** Si el campo no dejara bajar la póliza, el pago de ₡10,000 cubriría primero los ₡3,000 de póliza. Quedarían ₡7,000 para interés, y el día 1 se sumarían ₡3,000 de interés, no de póliza. Así es la regla de «Guardar lo que alcanza».
- **¿Choca con los votos?** Choca con lo que Wil dijo: la póliza se paga sí o sí y viene en la cuota. Escribir ₡0 de póliza con un pago que la alcanza describe algo que, según Wil, no puede pasar en Costa Rica. No choca con la letra de «Guardar lo que alcanza», porque esa regla deja que «Ya pagué» guarde lo escrito.
- Lo que se puede decidir: que el campo no deje bajar la póliza de la que falta del mes cuando el pago la alcanza, o dejar la hoja como está y no llevarle el caso a Wil. Lo primero cambia lo que hace la hoja (regla 1) y toca la cuenta. Lo decide la directora con Wil. Tablero no recomienda.
