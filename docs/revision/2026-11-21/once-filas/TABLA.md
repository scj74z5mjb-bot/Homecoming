# Las 11 filas de matemática «después de la beta»: ¿alguna tiene que ir antes?

21 nov 2026, Revisión. Pedido de la directora a las 9:35 a. m. (hora de Costa Rica), por lo que dijo Wil: «me da miedo que esté dejando cambios necesarios solo por esa regla y que luego se atrase la salida».

Fuentes: las filas del Tablero (`docs/PENDIENTES.md` de la rama del Tablero, `f31ffbd3`), los informes de Revisión que cita cada fila y una medición nueva de K123.

## La tabla

K014 y P153 son lo mismo (el medio céntimo), así que van en una fila.

| Fila | ¿La ve una persona normal en un uso normal? | ¿Qué tan seguido pasa? | ¿Cuánto cuesta arreglarla? | Recomiendo |
|---|---|---|---|---|
| **K123** · 116-Q54, «el saldo baja dos veces» | **Sí.** Arma el plan el 20 de noviembre. Ya pagó su tarjeta el 5 y anota el saldo de hoy: ₡440,000. Hoy le dice «Tocaba pagar el 5 de noviembre.», con el botón «Ya pagué». Lo toca con los ₡46,000 que propone la app, y la deuda baja a ₡407,200: ₡32,800 menos de lo que debe. | **Seguido.** La app pide ese pago siempre que el plan se arma después del día de pago de una deuda: 25 de 56 combinaciones de día de armar y día de pago. | Medio. La forma ya la elegiste el 14 nov (opción A: al terminar Armá tu plan, preguntar «¿Ya pagaste algo de esto este mes?»). Falta su spec, frases nuevas en español e inglés con tu sí, una prueba de otro y la revisión de la matemática. | **Antes de la beta.** Es reabrir lo que quedó como «después, siempre» (abajo). |
| **K127** · «Queda −₡1» en «Por quincena» | Sí, cuando pasa: «Queda −₡1» y «Pasá ₡1 de la otra quincena.». | Pide cuatro cosas a la vez: todas las deudas pagadas, «Por quincena» prendido, céntimos escritos a mano y la segunda quincena justa en ₡0. Con esas condiciones forzadas: 41 de 955 casos en colones y 42 de 972 en dólares. No se sabe cada cuánto una persona deja la segunda quincena justa. | Chico en el código (un redondeo de 6bw.3), pero cambia una cifra del spec y dos pruebas (`k040_quincena.py` y `ref_k040.py`). | Después (ya lo dijiste hoy, 1:35 a. m.). |
| **K124** · 6by-2, en dólares | Ve un cambio, pero no parece error: «unos 30 meses» pasa a «unos 29 meses» al pagar justo lo que pide la app. | Rara. Solo en dólares, con un mínimo a menos de $1 del interés del mes: 1 de 398 casos armados con esa condición. Los mismos casos en colones: 0 de 398. | Chico: un umbral en dólares, con su prueba. | Después (ya lo dijiste hoy, 12:55 a. m.). |
| **K126** · E4, «Solo el mínimo» | No. «Con tu plan te ahorrás» cambia entre ₡2 y ₡194, por ejemplo ₡208,190 contra ₡208,233. La persona no puede saber cuál es la buena. Los meses no cambian (0 de 600). | Poco común: 168 de 600 casos armados con un pago con mucho interés, plata extra a la misma deuda y un pago al mes que no alcanza los mínimos. | Chico, pero antes decidís cuál de dos lecturas del spec vale. | Después (ya lo dijiste hoy, 12:55 a. m.). |
| **K122** · 116-Q50 | No. Solo cambia un nombre en «Lo de más va a…», por ₡0.55 de redondeo. Montos, filas y fecha quedan iguales (0 de 104 cambian). Ejemplo: «Casa Gris» en vez de «Banco Azul». | Rara: 15 de 3,479 estados al azar, todos de una prueba con deudas quitadas y céntimos. | Medio: toca el cálculo de a quién va lo de más, el paso 5 de Armá tu plan y la regla H3. | Después (ya lo dijiste el 17 nov). |
| **K125** · `more0` | No. «Lo de más va a Casa Gris.» en vez de «Casa Gris y Banco Azul.». La fecha no cambia. | Rara: pide un pago a una deuda quitada este mes, un pago con mucho interés y plata extra a la misma deuda. | Medio, junto con K122: decidís qué mínimos cuenta. | Después, con K122 (ya lo dijiste hoy, 12:55 a. m.). |
| **P160** · lo ya pagado este mes | No como error. La app pide ₡824,981, que es lo que falta pagar. La otra lectura pediría ₡934,862: suma también la deuda ya pagada este mes (₡107,747) más su interés. | Rara: 4 de 295 estados al azar. Solo pasa cuando los mínimos cubren todo el saldo que queda (la última cuota o un saldo chico) y una deuda ya se pagó este mes. | Medio: primero una definición tuya, después el motor y su referencia. | Después (ya lo dijiste el 17 nov). |
| **K014 y P153** · el medio céntimo | No. ₡71,242.385 queda ₡71,242.38, y la pantalla muestra ₡71,242 igual. En 20 años de un préstamo de ₡53.5 millones suma ₡0.01. | Nunca se ve. | Chico en el código (`cents()`), pero hay que cambiar también la referencia de `mathcheck.py`, que redondea igual. | Después (ya lo dijiste). |
| **K061** · pegar lo del banco | No. «Pegar lo del banco» está escondido en la beta: sale solo con un interruptor de prueba. Lo comprobé en la v8 de hoy. | Nunca en la beta. | Se arregla junto con el botón, antes de volver a mostrarlo. | Después, con el botón (elegiste esconderlo el 4 nov). |
| **P138** · escenarios propios en «¿Y si…?» | No es un error. Es una función nueva: un viaje, un carro. | No aplica. | Grande: el motor, guardar escenarios, unas 13 frases nuevas y la revisión de la matemática. | Después (lo dijiste el 14 nov). |

No doy horas ni días: no tengo una cifra fresca del hilo que construye.

**En qué versión se midió cada una.** K123 y K061, en la v8 sola de hoy (`f368f892`; desde entonces la rama solo cambió documentos y unió la tanda 4). K122, K124, K125, K126 y K127 vienen de informes medidos en la beta v7.116. La v8 sola no tiene la regla de K124 (6by.2), y su «Lo de más va a» no usa `more0` (K125): las dos llegan a la v8 con la unión de la tanda 4 de Kimi. K123 no la medí en esa unión (`cfb8a11e`, de hoy a las 10:22 a. m.).

## ¿Es la regla la que las frena?

No. La regla de la matemática congelada (P142, 14 nov) dice que **los arreglos de errores sí entran**. Y nombra «el saldo baja dos veces» como **fuera** del congelamiento, por estar en curso. Lo que dejó cada fila para después fue una respuesta tuya a su pregunta, no la regla:
- K123: «después pero solo si es algo sumamente raro» (17 nov, 10:43 p. m.). Una hora después, a «¿va siempre después de la beta?», respondiste «si todo se lo mandamos a kimi…» (11:43 p. m.). La directora lo leyó como «después, siempre», y así quedó en el spec (6v8.42) y en el Tablero. El Tablero mismo dice que la fila se reabre si se mide y no es rara. Hoy se midió: no es rara.
- Las otras 9: cada una tiene tu «después» con su fecha, en la tabla.

K127 y K124 son errores contra lo que pide el spec, así que la regla las dejaría entrar. No las recomiendo antes porque son raras y no confunden a nadie en el primer uso, no por la regla.

Hacer K123 antes puede mover la meta tentativa de la beta (26 al 28 nov). No sé cuánto: eso lo dice el constructor.

## K123, la que no es rara

![116-Q54 a 440 px](q54-440-lado-a-lado.png)

Lo medí en la v8 de hoy:
- **El caso:** una tarjeta de ₡440,000, mínimo ₡46,000, 36 %, que vence el 5. El plan se arma el 20 de noviembre. Hoy dice «Tocaba pagar el 5 de noviembre.», con el botón «Ya pagué». El botón abre la hoja con ₡46,000. Al confirmar, la app anota ₡13,200 de interés y ₡32,800 que bajan la deuda: queda en ₡407,200. «Terminás todo en unos 11 meses» no cambia.
- **El otro camino:** ese día también sale la tarjeta «¿Ya pagaste?». Su «Sí» abre la lista «Por pagar» con «Ya pagué»; de ahí, la misma hoja con ₡46,000, y la deuda queda en ₡407,200 igual (`salidas/si.out`).
- **Cuándo lo pide:** probé 8 días de armar el plan (1 al 28) por 7 días de pago (1 al 28), en noviembre. «Tocaba pagar» con el botón «Ya pagué» sale en **25 de 56**. Son justo las 25 donde el día de pago ya pasó. En las otras 31 dice «Toca pagar el…», que está bien. La tarjeta «¿Ya pagaste?» sale en 15 de esas 25: no sale cuando el plan se arma el 24 o el 28 con un día de pago del 1 al 20.
- **Puede fallar:** si la condición no importara, «Tocaba pagar» saldría en las 56. Sale en 25.

Lo que esto no dice: cuántas personas ya pagaron cuando arman el plan, ni cuántas tocan «Ya pagué». Quien todavía no pagó ve un aviso correcto. Quien ya pagó y lo dice en la app queda con la deuda más baja de lo real. Con dos o más deudas, la probabilidad de que una ya haya vencido sube; eso lo deduzco, no lo medí.

Armé el estado por código, sin pasar por Armá tu plan. En el código, «Tocaba pagar» sale de la lista de pagos del mes, y esa lista no mira cuándo se anotó la deuda. Por eso creo que el camino no cambia el resultado. No lo comprobé recorriendo Armá tu plan.

## Lo que no revisé

- Solo estas 11. No busqué otras filas que hayan quedado para después.
- Las cifras de K122, K124, K125, K126, K127 y P160 son de informes anteriores de Revisión. No las volví a correr. K014 y P153 vienen del Tablero.
- K123 en la unión de hoy (`cfb8a11e`).
- Una duda nueva de H9 («Va al plan $0 · Terminás antes 2 meses», en dólares) está en el informe de la tanda 4 de hoy. No es de las 11.
- No comprobado en iPhone ni en Safari/WebKit (ni en Netlify).

## Archivos

- `q54-440-lado-a-lado.png`: la imagen de K123.
- `guiones/`: `dos_veces.cjs` (el caso), `rejilla.cjs` (las 56 combinaciones), `si.cjs` (el camino del «Sí»), `fotos.cjs` y `armar_foto.py` (la imagen).
- `salidas/`: `dos_veces.json`, `rejilla.txt` y `si.out`.

## Skills

Usé `data:validate-data`, cargado en esta sesión: su lista sobre denominadores y casos forzados contra uso real. `dataviz` no aplica: no hay gráfico.

**La respuesta: 10 de las 11 pueden esperar, y no las frena la regla: cada una tiene tu «después». K123, «el saldo baja dos veces», no es rara: una persona la ve el primer día, con ₡32,800 de menos en su deuda. Recomiendo hacerla antes de la beta, con la opción A que ya elegiste, sabiendo que puede mover la fecha.**

## Cómo llegué aquí

Leí cada fila en el Tablero y el informe que cita. Para K123 no había medición, así que la hice en la app de Homecoming. Pesé más «¿la ve una persona en el primer uso, con una cifra mala?» que el tamaño del error en colones. Lo más dudoso: la frecuencia de K123 sale de una rejilla de días, no de personas reales. Un sesgo posible: yo soy el que midió K123 y el que la recomienda; otro revisor repitió la medición y le dio lo mismo. Otro: supongo que la gente paga a tiempo antes de instalar la app; si muchos están atrasados, el aviso es correcto para ellos y el error pasa menos.
