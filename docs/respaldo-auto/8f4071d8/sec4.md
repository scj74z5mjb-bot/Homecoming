## 4. Lo que falta que decida Wilmer (máximo 6, de más a menos importante)

**La regla de las 24 horas:** si una tarjeta pasa 24 horas sin respuesta, va la recomendada y se le avisa (T059). Vale para P2 a P6, **no para P1**: P1 pregunta qué quiso decir él, y eso no se puede suponer.

**P1 · Cuando decís «el presupuesto», ¿es la página aparte (6 grupos, pareja, 6 meses) o anotar gastos en Tu plata?** (sección 2)
- **A (recomendada, débil) · Anotar gastos en Tu plata, como la Q.** Es lo que elegiste viendo pantallas (PF1–PF4, Q1–Q9), y es lo único que hace «anotar un gasto y ver cuánto te queda». La página aparte sigue fuera de la beta y queda para después. Hay un solo «lo que te queda».
- B · La página aparte del presupuesto, en cajitas. Su matemática ya está probada (512 escenarios). Pero no anota gastos, tiene otra cuenta de quincena (dos «Queda» que no cuadran) y se deja de lado lo que elegiste en la Q.
- C · La página aparte en cajitas, y anotar gastos dentro de ella. Hace las dos cosas, pero no cabe en una versión: es la página entera más toda la cuenta nueva.

**P2 · Después de anotar, ¿dónde ves cuánto te queda?**
- **A (recomendada) · Como la Q.**
  - «Lo que te queda», el total de «Tu mes» y Hoy siguen siendo lo del mes.
  - La cajita de la izquierda pasa a «Por semana, con lo anotado», y su hoja dice «Te queda hoy». Debajo del total, «Gastaste ₡X».
  - Cada cosa tiene un solo número, y «Te llega al mes» menos las filas sigue dando lo que te queda. «Te queda hoy» se ve solo al tocar.
- B · Lo de A, y además Hoy dice «Te queda hoy» con el PRO (la P recomendaba esto). Se ve más rápido, pero Hoy y el total de «Tu mes» dicen números distintos.
- C · El número grande de Tu plata pasa a ser «Te queda hoy». Se ve de una, pero «Te llega al mes» menos las filas ya no da el número de arriba: deja de cuadrar con Hoy y con el total.

**P3 · Un gasto de Comida, Pasajes o Recibos, ¿de qué sale?**
- **A (recomendada) · De lo básico, y solo cuenta lo que te pasés** (R5). Nunca resta dos veces, y si te pasás de lo básico, «por semana» lo muestra.
- B · **Lo que elegiste el 10 oct:** la página de S2a decía «"Lo gastado" es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año». Es más simple. Pero si te pasás de lo básico, «por semana» promete plata que ya no está.
- **El caso del comercio nuevo, igual en A y en B.** Un súper que pegás por primera vez viene «Sin grupo», y Sin grupo resta entero de lo que te queda (R3). Hasta que lo agrupes como Comida, ese gasto cuenta dos veces: ya está dentro de lo básico y además en lo gastado. «Por semana» baja de más; no promete de más.
  - Al agruparlo, con A deja de contar, salvo lo que pase de lo básico. Con B deja de contar del todo.
  - La otra salida, que Sin grupo no cuente hasta agruparlo, choca con lo aprobado: PF2a A y el texto «Ya cuenta. Si no elegís un grupo, queda sin grupo.». Por eso no va como opción.

**P4 · ¿Se puede anotar a mano? (efectivo, SINPE sin aviso, un aviso que la app no lee, o la app en otra moneda: R2b)**
- **Lo que dijiste:**
  - El 12 oct (PF2): «eso de gasto de hoy se complica, por que nadie va a tener el hábito de estarlo metiendo a diario».
  - En la misma tanda elegiste pegar (PF2c A). La opción decía «El efectivo y lo que el banco no avisa, a mano.».
  - La Q quitó el campo en todas las variantes («Gasto de hoy» sale).
- **A (recomendada) · Sí, como salida, no como camino diario.** «Pegar lo del banco» sigue siendo el botón grande. Al lado, una fila chica, «Anotar a mano», abre un campo de monto con los mismos grupos. El mismo campo se abre solo cuando no se lee el monto o la app no está en colones. Lleva `src: 'mano'`. Lo de efectivo también cuenta.
- B · No, solo pegar. Cuando no se lee, la app lo dice (texto nuevo) y no anota nada. El efectivo y el SINPE sin aviso no están, y «por semana» da de más.

**P5 · Un gasto pegado, ¿qué fecha lleva?**
- **A (recomendada para la beta) · El día en que lo pegás** (como la Q). Simple, y no depende del formato de cada banco. Un aviso de antes del día de pago, pegado después, resta del período nuevo.
- B · La fecha del aviso, si se lee bien y no es futura; si no, hoy. Es más exacta cerca del día de pago. Pero nadie probó avisos reales: uno que no se lea bien puede caer en otro período.

**P6 · Si te pagan por quincena, ¿las dos cajitas restan lo anotado?**
- **A (recomendada) · No, son el plan** («Si te pagan por quincena, lo de cada una.», como la Q). Cuadran con «Tu mes»: q1 + q2 = lo que te queda. Lo gastado se ve en «Por semana».
- B · Sí: la quincena de hoy resta lo gastado desde el 1 o desde el 16. Es más real, pero es una cuenta nueva, y va con la quincena con su propio día de pago, que quedó para después de la primera tanda.

**Propuestas sin pregunta propia:** si no dice nada, van como están.
- La semana empieza el lunes (R8).
- Qué pinta cada barra (R9).
- Quitar sin Deshacer (R11).
- Con el PRO, la cajita «Por semana» va en lugar de «Por día» (R7; está dentro de P2 A).

### 4b. Tarjeta aparte: textos que usan estas reglas y no están aprobados

No cuenta dentro de las 6. PF-TXT A aprobó los 32 `pf_` y 14 de la P (tarjetas `dis-pro-textos` y `dis-pro-textos-p`). Estos no estaban en esas tarjetas, y hay que aprobarlos en español y en inglés (regla 7). Los de la P los copié de `P/NOTAS.md` §2. Los de P4 son nuevos, míos.

| Clave | Dónde | Español | Inglés |
|---|---|---|---|
| `px_wk_eb` | R7, cajita | Por semana | Per week |
| `px_wk_about` | R7, cajita | unos {amount} | about {amount} |
| `pp_logged` | R7, cajita | con lo anotado | with what you logged |
| `pp_until` | R7, cajita con menos de 7 días | Hasta el {payday} | Until the {payday} |
| `pp_spent_k` | R7, hoja | Lo gastado | Spent |
| `pp_spent_sub` | R7, hoja | de lo que te queda | from what's left |
| `pp_today` | R7, hoja | Te queda hoy | You have left today |
| `pp_over` | R7, hoja | entre {n} días | over {n} days |
| `pp_x7` | R7, hoja | por 7, redondeado | times 7, rounded |
| `pp_s2a_b` | R7, hoja | Lo que te queda en el mes, menos lo gastado, repartido hasta que te paguen. | What you have left this month, minus what you spent, spread until payday. |
| `pp_s2a_n` | R7, hoja (solo con P3 A) | Lo básico ya está restado: de ahí solo cuenta lo que te pasés. | Essentials are already taken out: from those, only what goes over counts. |
| `pp_spent_amt` | R9, debajo de lo básico y del total | Gastaste {amount} | You spent {amount} |
| `pp_short_amt` | R9, debajo del total | No alcanza por {amount} | Short by {amount} |
| `pp_rm` | R11 | Quitar | Remove |
| `pp_rm_q` | R11 | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? |
| `pp_rm_aria` | R11, lector de pantalla | Quitar el gasto de {amount} | Remove the {amount} expense |
| `pf_hand` (nueva) | P4 A | Anotar a mano | Log it by hand |
| `pf_hand_q` (nueva) | P4 A, rótulo del campo | ¿Cuánto gastaste? | How much did you spend? |
| `pp_add` | P4 A, botón | Anotar | Log it |
| `pf_noread` (nueva) | P4 A y B, monto que no se lee | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. |
| `pf_onlycrc` (nueva) | R2b, app en otra moneda | Por ahora solo leemos avisos en colones. | For now we only read notices in colones. |

- `px_wk_eb` y `px_wk_about` vienen de la maqueta O. No están en la app (v7.61), y no encontré que se hayan aprobado.
- La hoja de R7 también usa «Lo que te queda» (`mn_left_eb`) y «No alcanza por» (`mn_short`), que ya están en la app. Usa además el rótulo «Por día» de S1b, que se aprueba con la v7.66.
- Con P4 B, en vez de `pf_hand`, `pf_hand_q` y `pp_add`, solo hace falta `pf_noread` (y `pf_onlycrc`).
- **Pregunta de la tarjeta:** «¿Aprobás estos textos?» A · Sí, todos. B · Todos menos los que anoto en la nota.
