# K264 · «Terminás» un mes antes, en la ventana de C4: cruce con los votos (1 dic, 2:55 a. m. CR)

Pedido de la directora (relay de 08:50:52Z) y de Revisión 3 (08:51:24Z). Fuente del hallazgo: `revision/2026-12-01-k252-ref/INFORME.md`, R1 (Revisión 3, con revisor). Los votos los leí en el spec de la punta `origin/claude/project-thread-lni42k` (fetch 1 dic 08:52Z), en las líneas que cito. No leí el código. Lectura de Tablero; no es palabra de Wil.

## El hallazgo, en una línea

Caso 204, tarjeta: debe ₡4,833.59, mínimo ₡5,329.74, adelantó ₡3,197.84 de diciembre. Con un pago al mes entre ₡5,329.74 y ₡5,330, la app dice «Terminás» diciembre. Pagando lo que pide Hoy (₡2,132), deja ₡3,002.77 para enero. Pasa en 10 estados cargados con `load()`. Ya pasa con c6617431, sin K252. Según el revisor, la causa es esta: el pago queda menos de ₡1 por debajo de la suma de los mínimos redondeados (C4) de la base con F5 A, así que «no alcanza», y la app cae al arreglo de antes de F2, con el saldo de hoy.

## Los votos del tema

| Regla | Qué dice (cita corta) | Voto | ¿Cubre el caso? |
|---|---|---|---|
| **C4 · Mínimo** (spec l. 1282) | «redondeado hacia arriba a colones enteros … El pago al mes nunca es menor que la suma de los mínimos.» | v7.61, «Aprobar todo», Wil 14 oct 20:19Z (C1 a C7, F1 a F7) | Pone el redondeo. No dice qué hacer cuando el pago cae a menos de ₡1 de la suma redondeada de la base. |
| **C4 · aclaración** (l. 1289) | «El redondeo hacia arriba de C4 sirve para ver si el pago al mes alcanza y para lo que se muestra; la diferencia (menos de ₡1 por deuda) queda en lo de más.» | Aclaración del 14 oct, escrita al construir. Dice que «no cambian ningún número». No tiene un voto aparte; entra como parte de la v7.61. | Es la que hace que el pago «no alcance» en la ventana. No distingue los mínimos de hoy de los de la base. |
| **C6 · Cuándo no hay plan** (l. 1285) | «Si el pago no cubre los mínimos, no se simula.» | v7.61 (14 oct 20:19Z) | Con C4, el plan desde la base queda sin simular: «no termina». |
| **F2 · Dónde se queda el arreglo de antes** (l. 1292) | «… la fecha sigue como en la v7.60.2 … **También si el plan desde la base no termina y el de hoy sí.** Solo pasa el mes en que se arma el primer plan.» | Wil 15 oct 08:18:49Z: «tenemos que entrenar y mostrar números correctos siempre. Solo que no agreguemos texto extra». El spec dice: «No cambia ningún número que ya se veía en la v7.60.2». | Esta es la cláusula que se activa. La letra la cubre tal cual: la app hace lo votado. Pero el número sale falso. |
| **F2 · «Terminás»** (l. 1295) y 6bl.3 (Wil 10 nov 02:20:32Z) | El plan sale desde la base del mes. «Terminás» no cambia con 6bl.3. | votadas | No tocan la cláusula de arriba. |
| **F5 · A** (l. 1299) | «Pagar la parte entera o menos no mueve la fecha.» «La base de esa deuda nunca queda por debajo de su saldo de hoy.» | Wil 14 oct 21:17Z, «A · Que adelante» | **Choca con el resultado.** Aquí lo pagado (₡3,198) es menos que la parte, así que según F5 A la fecha no se mueve: sale de la base, en enero. Con la cláusula de F2, la fecha se adelanta a diciembre. |
| **6v8.108 convención 2** (Wil 29 nov 18:46:15Z) | con un pago asignado, `planEnd` y `planEndQ` «no usan el arreglo de antes de F2» | votada | No cubre el caso: el 204 es un «Ya pagué» normal, no un pago de la bienvenida asignado. |
| **K252** («1. Mes del día 1, sin comparar», Wil 1 dic 07:32:25Z) | el mes sale del día 1 | votada | No es de K252, porque el día 1 ya dice diciembre. La prueba de K252 anota aparte estos casos (informe, punto 4). |
| Criterio de Wil (1 dic 08:44:47Z) | «Yo necesito que la matemática esté bien … que los usuarios no tengan que preocuparse» | palabras, no un voto de regla | Sirve para decidir entre la fecha y el arreglo. No aprueba ninguna regla. |

Busqué otros votos sobre «no alcanza» o el redondeo de los mínimos en el spec: §3, 6e5 B, el paso 2 (l. 603), la fórmula B del 13 nov 07:25:50Z (l. 7186, el pago después de un error: `max(m, b0)`) y `mins()` (l. 9287). Ninguno dice qué hacer con una diferencia de menos de ₡1 entre la base y hoy. No hallé otro.

## Lectura de Tablero

1. **Clase (a), algo falso sobre la plata (regla 8).** Puede ir en tarjeta.
2. **Hoy no lo cubre ninguna regla votada.** La app cumple la letra de C4 (aclaración), de C6 y de la cláusula de F2. Arreglarlo cambia la letra de una de las tres, así que no lo puede decidir el Constructor solo. Coincide con Revisión 3.
3. **Hay que darle a Wil el choque con F5 A.** F2 trae la cláusula «si la base no termina» sin decir por qué. F2 se aprobó con «No cambia ningún número que ya se veía en la v7.60.2» y «mostrar números correctos siempre». Aquí cambia un número y lo deja falso contra F5 A. Es un argumento para que el arreglo sea corregir un error y no reabrir un voto. Pero no alcanza para hacerlo sin Wil: cualquier arreglo cambia el texto de una regla de cálculo, y «un dale suelto no aprueba reglas de cálculo».
4. **Para la tarjeta**, que salga de la medida de Revisión 3 y no de esta lectura. Formas posibles, sin medir:
   - (i) Ver si alcanza contra la base con los mínimos con céntimos y no con los redondeados (cambia la aclaración de C4 solo para esa comprobación).
   - (ii) Que la cláusula de F2 no actúe cuando la base «no termina» por menos de ₡1 por deuda.
   - (iii) Que al caer al arreglo de antes, la fecha no quede antes que la de la base (cuida F5 A).
   Ninguna tiene texto nuevo visible. Las tres cambian una regla votada.
5. **Una cosa que no cuadra y que tiene que medir Revisión 3.** En la tabla del caso 204, ₡5,015 y ₡5,200 también quedan por debajo de ₡5,330 y dan enero, no diciembre. Así, «menos que la suma redondeada» no basta para caer en diciembre. El informe dice que eso solo pasa entre ₡5,329.74 y ₡5,330. Para que la tarjeta diga bien cuándo pasa, hace falta saber qué separa los dos tramos. Tal vez sea el mínimo de hoy, que es lo que se debe porque es menor que el mínimo.
6. Cruzar esta tarjeta con K252 (07:32:25Z), K257 y K258 (07:32:45Z y 08:45:36Z). Las cuatro tocan «Terminás» o la base del mes con pagos de antes.
