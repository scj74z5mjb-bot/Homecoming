# K038 · lo que medí (6 nov)

Para Wil. Es para que decidás mañana.

> **Corrección después de la Revisión xhigh (6 nov, `revision/k038-revision-xhigh-2026-11-06.md`):**
> - La opción C2 muestra los mismos números que 6bd.4 cada vez que parte la fila. El margen de ₡0,50 por fila sigue ahí; la v7.105 también lo tiene, en otra fila. La pregunta real es en qué fila queda ese margen, no si se acepta.
> - «0 desajustes» era falso: con pagos de fecha futura como únicos del mes, Tu mes dice «Por pagar −₡565,447» y la hoja «₡510,144». Pasa en la v7.105 (en vivo) y en C2.
> - «₡2 como mucho» no es un tope: con céntimos el tope es ~₡0,50 por deuda (₡3 en un caso de seis cuotas).
> - Hallazgo aparte (alto, ya existe en vivo): el reparto del mes redondea hacia abajo la parte de cada deuda; una fila puede pedir menos que el mínimo del banco (₡67,089 para ₡67,089.25).
> - Que todos los números sean exactos solo se logra mostrando céntimos cuando existen. Es un proyecto aparte.

## En corto
- Hoy, «Pagado ✓» de Tu mes y «Pagaste» de «Pagos de este mes» no cuadran en 2.2 % de los casos reales. Siempre por ₡1.
- Te recomiendo que Tu mes use los dos números de la hoja. Medido: cuadran en todos los casos y no se mueve ningún otro número.
- Ojo: es la misma idea de 6bd.4, la que retiraste. La diferencia es que ahora está medida, y la otra salida («céntimos exactos») rompe más cosas. Abajo está el detalle.
- Está en la rama `proto/k038`. No va a beta-prueba sin tu sí.
- **No comprobado en el iPhone.**

## Cómo medí
- Primero medí, sin tocar la app.
- Abrí la app en Chromium con el reloj fijo (10:00 en Costa Rica). Leí cada número que se ve: Hoy, Deudas, Tu plata, Progreso, la hoja «Pagos de este mes», «Por día» y la quincena.
- Lo hice en 5,510 estados al azar. Siempre salen los mismos (semilla fija):
  - 3,000 parecidos a la vida real: tarjetas, préstamos con póliza y compras a cuotas. Céntimos donde los pone el banco, no en todo. Pagos exactos, con el monto del banco, a medias, en dos partes, de más, extra, del mes pasado, de deudas quitadas.
  - 1,000 iguales, pero sin un solo céntimo.
  - 1,500 de estrés, de la revisión 2. En 141 hay un pago con fecha futura (solo llega de otro teléfono o de un archivo).
  - 10 casos conocidos de las revisiones.
- En cada uno comparé todo lo que tiene que decir lo mismo. Por ejemplo: Tu mes contra la hoja, «Por pagar» contra la suma de las filas, Hoy contra su fila, «Lo que te queda» en sus tres lugares.

## Lo que pasa hoy (v7.105)
- Solo falla una pareja: Tu mes contra la hoja. Todo lo demás cuadra en los 5,510.
- Casos reales: 65 de 3,000 (2.2 %). Siempre ₡1.
- Sin céntimos: nunca.
- Estrés: 190 de 1,500. Sin fecha futura, ₡1 o ₡2. Con un pago de fecha futura, hasta ₡30,348.
- Ejemplo: pagaste ₡100.50 de una cuota y ₡50.50 de otra. La hoja dice «Pagaste ₡152» (₡101 + ₡51). Tu mes dice «Pagado ✓ −₡151». La hoja redondea cada fila. Tu mes redondea todo junto una vez.

## Lo que movería «céntimos exactos»
Es la otra salida: lo pagado de cada fila en céntimos, redondeado una sola vez al final. Los estados de las filas (pagada o pendiente) y la regla de ₡0.50 se quedan como hoy. La metí en una copia de la app y la medí igual.
- Arregla Tu mes contra la hoja, salvo con fecha futura.
- Pero mueve «Lo que te queda» ₡1 en 156 estados: 44 de los 3,000 reales (1.5 %). Se mueve arriba en Tu plata, en Tu mes y en Hoy. Ese número ya está aprobado.
- También mueve la quincena (29 estados) y «Lo que sigue» de Hoy con «Ya pagué» (21).
- **El peor caso real:** pagaste exacta la cuota del banco, ₡22,264.49. La fila queda pendiente y dice «Faltan ₡0». Hoy dice que lo que sigue es ₡1. Son tres cosas distintas para la misma cuota: pendiente, ₡0 y ₡1. Pasa en 15 estados (9 reales).
- **Otro caso real:** Hoy dice que lo que sigue es ₡23,196. La fila de esa tarjeta en la hoja dice ₡23,197. Pasa en 85 estados (27 reales).
- Una fila pagada puede decir ₡1 menos que el historial de esa deuda.

## Por qué no se puede «todo exacto y todo suma»
- Tres cuotas de ₡1,000.49, pagadas con ₡1,000.49 cada una. A cada una le faltan ₡0.51, así que siguen pendientes con «Faltan ₡1».
- Lo pagado exacto es ₡3,001.47, o sea ₡3,001. El total del mes es ₡3,003. Entonces «Por pagar» sería ₡2.
- Pero son tres filas pendientes. Para sumar ₡2, una tendría que decir «Faltan ₡0».
- Hay un segundo ejemplo en el spec (6bg.3) donde la fila que sale mal ni siquiera tiene céntimos.
- Conclusión: con el total del mes como está aprobado, la única forma de que todo cuadre sin mover otros números es que Tu mes y la hoja usen lo que muestra cada fila.

## Lo que te recomiendo
- La hoja «Pagos de este mes» no cambia nada.
- Tu mes, cuando parte «Tus deudas» en dos, usa los dos números de la hoja: «Pagado ✓» es «Pagaste», y «Por pagar» es «Por pagar».
- En el código sale de una sola cuenta que usan los dos. Así no se pueden volver a separar.
- Se parte en dos en los mismos casos que hoy. Un solo cambio: si la hoja dice ₡0 pagado, va una sola fila «Por pagar» con todo, como cuando no hay pagos. Hoy ahí dice «Pagado ✓ −₡1» y la hoja «Pagaste ₡0».
- En el ejemplo: Tu mes pasa a decir «Pagado ✓ −₡152», igual que la hoja.
- Lo que tenés que saber: con céntimos, «Pagado» puede quedar ₡1 arriba o abajo de tus pagos sumados de una vez (₡152 en vez de ₡151). Es la suma de lo que muestra cada fila (₡101 y ₡51). Con un solo pago por deuda, cada fila dice lo mismo que el historial de esa deuda.

## La prueba de que no mueve otro número
- Medido en los 5,510 estados con el cambio: 0 desajustes (antes 261).
- Solo se mueven las dos filas de «Tus deudas» en Tu mes, y solo en los 261 estados donde hoy no cuadran. En ningún otro estado se mueve nada.
- Sin fecha futura se mueven ₡1 (₡2 en 3 estados).
- Con un pago de fecha futura, «Pagado» sube lo que la hoja ya contaba como pagado (hasta ₡30,348). Ese pago ya estaba en el total y en la hoja. Ahora Tu mes dice lo mismo.
- No se movieron en ningún estado: Hoy, Deudas, Progreso, el resto de Tu plata, la hoja entera, «Por día», la quincena y «Lo que te queda».
- Una prueba nueva, `pruebas/k038test.py`, lo revisa contra la v7.105: casos fijos (los de las revisiones) y 240 estados al azar. Pasa con el cambio. Falla con la v7.105 y con cada variante que no es esta.
- Las pruebas de la matemática y de Tu plata pasan (lista abajo).

## Lo que no sé
- **No comprobado en el iPhone.** Solo en Chromium, no en Safari.
- La prueba nueva la escribí yo. La tiene que revisar otro agente.
- Cuánto aparecen los céntimos en la vida real lo supuse yo al armar los estados. El 2.2 % depende de eso.
- Lo de fecha futura: Tu mes se puede mover mucho. Pasa solo con datos de otro teléfono o de un archivo.
- Aparte, viene de antes: si pagás exacta una cuota con céntimos menores de .50, la fila queda «Faltan ₡1». Esto no lo toca. Arreglarlo cambia estados de filas: es otra decisión tuya.

## Lo que decidís
- ¿Tu mes usa los dos números de la hoja? Si decís que sí, pasa a la revisión de otro agente y después a beta-prueba.
- Si no, la otra salida es «céntimos exactos», con lo que mueve (arriba).

## Pruebas corridas (Chromium, desde pruebas/)
- `mathcheck.py`: 0 diferencias en todo.
- `v7104centimos.py`: pasan los 7 casos.
- `v7101test.py`: pasan los 25 casos.
- `v7102test.py`: pasan los 7 casos.
- `v725test.py`: todo en «true», sin errores.
- `v734test.py`: todos en «true», sin errores.
- `v7104igual.py`: 309 casos iguales a la v7.103, salvo lo que 6bg cambia a propósito. Con la v7.105 falla en 12, todos porque Tu mes no es la hoja.
- `k038test.py` (nueva): pasan los 12 casos. Y falla donde tiene que fallar:
  - con la v7.105: 8 casos;
  - con «céntimos exactos»: 10;
  - con la hoja copiando a Tu mes (lo de la v7.104): 8;
  - sin la regla de la hoja en ₡0: 1;
  - decidiendo las dos filas solo con la hoja: 2.
- Sin errores de consola en las que abren la app.
- Rama `proto/k038`. El cambio en la app es el commit `a7125ec9`. Caché `homecoming-v7.105-k038`.

## Cómo llegué aquí
- **Supuse** que «número aprobado» es todo lo que se ve menos las dos filas de K038. Esas dos tienen que moverse: si no, no cuadran.
- **Pesé más** que no se moviera nada fuera de K038. Por eso descarté «céntimos exactos»: mueve «Lo que te queda», que ya aprobaste.
- **Dudo** de cuánto pesa para vos que «Pagado» no sea tus pagos sumados de una vez. Lo rechazaste en 6bd.4 con «necesito que la matemática sea impecable». Mi lectura: impecable es que todo cuadre en todas partes, y eso solo lo logra esta salida. Puedo estar leyéndote mal.
- **Sesgo posible:** yo armé los estados, el arreglo y la prueba. Por eso pido la revisión de otro agente antes de que lo veás en el teléfono.
