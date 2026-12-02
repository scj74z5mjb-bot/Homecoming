# K287, referencia v2: cruce de D1 y de los huecos con los votos (Tablero, 2 dic 2026, 04:25Z = 10:25 p. m. del 1 dic, hora de Costa Rica)

Fuentes leídas a esta hora:
- `referencia/k287/LEEME.md` en claude/project-thread-bro5m1, commit 0ef862a7 (comprobado en git: está en la rama).
- `docs/HOMECOMING-v7-SPEC.md` en la punta de lni42k f366e3c4: 6v8.129, 6v8.121 puntos 9 y 10, 6v8.78 punto 9 y «Decidido: la póliza», sección M (montos).
- `/mnt/project-files/tablero/2026-11-30-poliza-votos.md` (votos de la póliza).
- La tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG3yVxqWAY5p9urWLnwauj2P (K292, 2 dic 03:43:42Z), leída con su texto.

No leí el código de la app. Las cifras de la app son de la referencia.

Resultado de la referencia: la app en 4552470f da 216 de 218. Los dos que fallan son D1 (A y B).

## D1. El borde de medio colón (fila K308)

Qué pasa: la app compara lo pagado con el interés del mes en céntimos. El spec dice que se compara con el interés de la hoja «Ya pagué», redondeado a colones enteros.
- Caso A: tarjeta de ₡353,520 al 36 %. El interés es ₡10,605.60 y la hoja dice ₡10,606. La persona paga ₡10,605.60. Según el spec, el día 1 se suman ₡10,605.60 (saldo ₡353,520.00). La app no suma nada (₡342,914.40).
- Caso B: tarjeta de ₡353,513 al 36 %. El interés es ₡10,605.39 y la hoja dice ₡10,605. La persona paga ₡10,605. Según el spec, no se suma (₡342,908). La app suma ₡10,605.39 (₡353,513.39).

¿Qué voto fija el redondeo? Ningún voto de Wil nombra el redondeo con sus palabras.
- 6v8.121 punto 10 (K279) dice «redondeado a colones enteros». Ese punto es una lectura de la directora: «lo cubre la opción votada de K267, «El aviso queda cierto»; sin texto nuevo». El voto es de Wil, 1 dic 13:41:08Z, tarjeta K267, «1. Sumar lo que falta, como hoy». El texto de la opción decía: «El plan cuenta el interés estimado (19 meses). El aviso queda cierto. K257 aplica solo si lo anotado llega al interés. Sin texto nuevo.»
- 6v8.129 punto 1 lo aplica a K287: «Si lo pagado cubrió el interés del mes (llega al de la hoja «Ya pagué»), no se suma nada». El voto de K287 es de 1 dic 22:30:23Z, «2. Sumarlo al saldo el día 1». Esa opción no nombra el redondeo.
- Lectura de Tablero: el spec es claro y la app no lo sigue. El redondeo viene de «El aviso queda cierto» (K267). Si el cierre del día 1 usa céntimos, la hoja «Ya pagué» y el saldo del día 1 dicen cosas distintas. Eso pasa en el caso B: la hoja no avisó que la deuda subía y el saldo subió igual. Pero la regla de colones enteros no tiene un voto propio: sale de una lectura de la directora.

## Huecos

**HA (fila K309). Préstamo con todo el pago escrito como interés y la póliza sin pagar.** Préstamo de ₡500,000 al 24 % (interés de ₡10,000), con póliza de ₡3,000. La persona anota «Ya pagué» de ₡10,000: todo como interés y ₡0 de póliza. El pago cubre el interés, pero no la póliza. Una lectura del spec no suma nada (₡500,000). La otra suma la póliza (₡503,000). La app da ₡503,000.
- Votos que se acercan:
  - «Guardar lo que alcanza» (24 nov 22:12:21Z): cada pago cubre primero la póliza. Lo que falte queda pendiente del mes.
  - «Parte de la cuota, como hoy» (24 nov 22:14:57Z).
  - El mensaje de Wil del 30 nov 15:51:36Z: la cuota incluye la póliza, y pagar menos deja moroso.
  - 6v8.129 punto 1: «el saldo real menos el guardado es (interés del mes − interés anotado) + (póliza del mes − póliza anotada)».
  - Todos apuntan a ₡503,000, igual que la app.
- Pero ningún voto nombra este caso: la póliza sin pagar cuando el pago se escribió todo como interés. Lectura de Tablero: se inclina a ₡503,000, pero no lo cubre. Decide la directora o Wil.

**H3 (fila K310). El saldo escrito a mano el mismo día del último pago.** Tarjeta de ₡353,524 al 36 %. El 13 nov en la mañana la persona escribe ₡353,524 a mano. En la tarde anota «Ya pagué» de ₡5,000 (₡0 de interés). El punto 3 dice «igual o posterior»: por eso el 1 dic no se suma nada y el saldo queda en ₡348,524. Si contara el orden del día, se sumaría y el saldo quedaría en ₡359,129.72.
- El voto «1. Sí, gana lo que escribió» (1 dic 22:35:27Z) no dice qué pasa el mismo día. «Igual» es texto del spec, no del voto. No lo cubre ningún voto.

**H5 (fila K311). El monto de la fila con una mitad y en dólares.** 8 e da «+₡10,606» para ₡10,605.72, pero no dice qué pasa con ₡10,605.50. Con US$2,000 al 30 % y US$20 sin interés, la app muestra «+US$50».
- La sección M (Wilmer, 2 oct) dice: «Las pantallas siguen sin decimales». Eso cubre los dólares sin céntimos.
- La mitad (₡10,605.50) la redondea `money()` como en el resto de la app. Eso es una convención del código: ningún voto la nombra. Lectura de Tablero: cubierto en lo que se ve (sin decimales), sin un voto que fije la mitad. Es la misma forma que todos los montos de la app.

**H6 (fila K312). Cuándo va «Intereses y póliza…».** Préstamo de ₡500,000 al 24 % con póliza de ₡3,000. La persona anota «Ya pagué» de ₡5,000, con ₡0 de interés y ₡3,000 de póliza. Se suman ₡10,000 de interés y nada de póliza.
- La tarjeta del voto de 2 dic 03:45:32Z («1. Sí, los dos») mostró la frase con póliza para un «Préstamo donde el pago tampoco cubrió la póliza del mes». En este caso la póliza sí se cubrió, así que la tarjeta da «Intereses de noviembre…».
- Lectura de Tablero: lo cubre el texto de la tarjeta votada. La frase con póliza va solo si se sumó póliza (pf > 0), como hace la referencia.

**H8 (fila K313). Rehacer un mes viejo cuando hay un saldo escrito a mano antes del día 1.** Tarjeta de ₡353,524 al 36 %. La persona paga ₡5,000 en octubre (₡0 de interés). El 20 nov escribe ₡360,000 a mano. El 2 dic deshace el pago de octubre. ¿Se rehace octubre (−₡10,605.72) encima del saldo que dio el banco?
- 8 d y el punto 4 dicen: «si la persona escribió el saldo a mano después del día 1, no se toca». No dicen cuál día 1 (el del cierre de octubre, 1 nov, o el de noviembre, 1 dic).
- El voto «Sí, gana lo que escribió» (1 dic 22:35:27Z) se inclina a no tocar el saldo, pero no nombra deshacer. Lectura de Tablero: se inclina, no lo cubre.

## Resumen

- D1 está en el spec, con una lectura de la directora que viene de un voto (K267, «El aviso queda cierto»). La app no lo sigue.
- H6 lo cubre la tarjeta votada.
- H5 está cubierto en lo que se ve (sin decimales). La mitad no tiene voto.
- HA y H8: los votos se inclinan, pero no los nombran.
- H3: ningún voto.
- Toca la matemática (regla 10 de CLAUDE.md, criterio de Wil del 1 dic). Un cambio del spec necesita las palabras de Wil en el hilo del Constructor.

## Corrección (2 dic 04:40Z = 10:40 p. m. CR)

D1 no existe. Era un error de la prueba de la referencia: ponía la moneda «CRC» y la app guarda «₡». El hilo de la referencia lo comprobó por pantalla (bro5m1 0fdbe180, 04:38Z). Con la línea corregida, la app en 4552470f da 218 de 218, y los casos A y B dan lo del spec. K308 queda hecha. La lectura del voto de arriba sigue valiendo para el spec: la regla de colones enteros sale de K267, «El aviso queda cierto», y la app ya la cumple.
