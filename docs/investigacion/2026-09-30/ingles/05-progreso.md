# 05 · Progreso (app en inglés) — síntesis y verificación

Reloj fijo: 2026-09-30 10:00 hora de Costa Rica (C4: 2026-10-03 10:00). Chromium 1194, 390×844, app en inglés con `S.lang='en'` y datos de ejemplo (`loadDemo`). Scripts y capturas en `sint/` (s1.py/s1.json, s2.py/s2.json, s3.py, capturas t1-sheet.png, t2-base.png, c1-usd-surprise.png, c2-paid-extra.png, c3-paid-progress.png, z-grid.png). Sin errores de consola en ninguna corrida. No toqué el repo.

## Resumen para Wilmer
- **Lo más visible:** en los stickers hechos con código (del 09 al 26), la palabra de arriba queda cortada por la forma: «ONE DOWN», «EXTRA CASH», «EARLY BIRD». En español pasa lo mismo. Es el único arreglo que no necesita tu aprobación.
- **¿Y si…? con dólares:** el monto viene fijo en 300000 y 450000 aunque la moneda sea $. Con 450000 dice «the plan never finishes. First the payment has to go up.», y eso es falso: con $800 el mismo plan dice «about 2 more months».
- **Cuando todo está pagado:** ¿Y si…? sigue hablando de deudas («That money goes to —.»). El tarrito queda en 955 de 1,038 horas y promete una celebración que ya no puede llegar.
- **Los logros pendientes hablan en pasado** («You recorded your first payment.») cuando todavía no los ganaste.
- **Detalles menores:** «1 more months», «0 months sooner», «Your savings cover ₡0.», «Early bird» que se gana con un pago atrasado, «Every colón» aunque la moneda sea $, dos nombres distintos para la misma meta en inglés, y un solo aviso cuando ganás dos logros a la vez.
- **Descartados:** el tarrito que cuenta desde la meta anterior (así lo pide el spec) y los stickers en español dentro de la app en inglés (lo decidiste el 2026-09-27).

## Verificación de cada hallazgo

**T1 · media · CONFIRMADO (lo corrí).** Ejemplo base con `S.payments=[]`. La cajita No. 03 dice «First payment recorded / You recorded your first payment.» y la hoja dice lo mismo (t1-sheet.png). El spec pide una pista, y una frase en pasado no sirve de pista. Corrección del adversario: «First cushion» (fund0) ya está ganado en el ejemplo. Pasa en los dos idiomas.

**T2 · DESCARTADO como defecto (lo corrí).** jarState da `prev 40, need 133, have 18`: el tarrito muestra «18 of 133 hours» y la fila dice «58 of 173 h». Es lo que pide el spec (§82: «se llena con las horas hacia el siguiente logro… vuelve a vacío»), y la misma pantalla lo explica. Si confunde, queda como propuesta de diseño para vos.

**T3 · media · CONFIRMADO (lo corrí).** Probé con `isPointInFill` si las esquinas del texto de arriba caen dentro de la forma: quedan afuera en debt1 (las dos esquinas), extra1, h8 y s_early. En z-grid.png se ven cortadas «ONE DOWN», «EXTRA CASH» y «EARLY BIRD». En «8 HOURS» el borde queda justo. A debt1 también se le cortan las puntas de abajo contra el borde del SVG. Arreglo: medir con el ancho real de la forma, no con el `SAFE` fijo (stickerFR). No cambia el diseño aprobado.

**T4 · baja · CONFIRMADO (lo corrí).** En el diccionario en inglés: ms_8 «A full workday» contra ach_h8 «A full day», y ms_40 «A work week» contra ach_h40 «A week of work». En español son iguales. Tiene razón el adversario: el aviso del t5 fue la celebración que quedó pendiente al cargar el ejemplo, pero los dos nombres existen.

**T5 · baja · CONFIRMADO (lo corrí), duplicado de 08-textos-ingles-T4.** Base, Surprise expense ₡2,000,000: «about 1 more months at the end». Se reporta una sola vez, en 08.

**T6 · baja · CONFIRMADO (lo corrí).** Aumento de 0: «0% is ₡0 more a month… you finish 0 months sooner.» En español es igual.

**T7 · baja · CONFIRMADO (lo corrí).** Ejemplo tight, gasto de ₡100,000: «Your savings cover ₡0. The other ₡100,000…».

**T8 · baja · CONFIRMADO (lo corrí).** Pago extra por el saldo de Tarjeta BAC: S.earned suma extra1 y debt1, pero el único aviso es «New achievement: First extra payment». El spec no dice qué hacer cuando se ganan dos a la vez.

**T9 · baja · CONFIRMADO (lo corrí), decide Wilmer.** activeWeeks: 30-09 y 01-10 dan 2 semanas, lunes 28-09 y domingo 04-10 también dan 2, y 31-12 con 01-01 da 2. Cuenta bloques de 7 días desde el 1 de enero. Qué es «una semana» es la pregunta 5, todavía abierta, de 6e9 B, así que el arreglo necesita tu decisión (corrijo al tester, que puso needs_wilmer=false).

**T10 · baja · duplicado de 08-textos-ingles-T3, T6 y T8.** Se ve en t1_prog («sticks a sticker», «Your plan built», «within a month»). «You are just looking» es cuestión de gusto. No se cuenta aparte.

**T11 · DESCARTADO.** Es la decisión del spec (línea 628): mientras no exista el set en inglés, los stickers salen en español. También está en 08-textos-ingles-T12.

**C1 · media · CONFIRMADO (lo corrí).** Moneda $, deudas de $1,850 y $9,400, pago de $400. Extra por defecto 300000: «With $10,970 all your debts are paid off. The other $289,030 is yours». Surprise por defecto 450000: «With your current payment the plan never finishes. First the payment has to go up.». Con 800: «about 2 more months». El diagnóstico con el monto por defecto es falso (c1-usd-surprise.png).

**C2 · media · CONFIRMADO (lo corrí).** Las tres deudas en 0: Extra dice «That money goes to —. You save ₡0 in interest (0 hours).». Raise: «you finish 0 months sooner». Surprise ₡2,000,000: «comes out of debt payments, but the month you finish does not change». Job: «you pay only the minimums». No está en R1: R1 revisó el caso «todas pagadas» solo buscando NaN.

**C3 · media · CONFIRMADO (lo corrí).** En el mismo estado: «₡16,712,000 paid of ₡16,712,000 · 100% of the way» y a la vez «Your jar toward A whole year / 955 of 1,038 hours. When it fills up, it celebrates…» (c3-paid-progress.png). Sin deuda, las horas ya no suben.

**C4 · baja · CONFIRMADO (lo corrí).** Reloj 2026-10-03. Una deuda que vence el 28, pagada en agosto; se anota un pago el 03-10 (5 días tarde). Los logros pasan a incluir `ontime1` y `s_early`. La parte de «a tiempo» ya está en R2-01; lo de «Early bird» es nuevo.

**C5 · baja · CONFIRMADO (lo corrí).** Con $: «$0 paid of $11,250 … Every colón that lowers your balance…». R6 aceptó «colón» en inglés, pero solo tiene sentido con ₡.

## Tabla final

| id | título | sev. | estado | ¿lo corrí? | Wilmer |
|---|---|---|---|---|---|
| C1 | ¿Y si…? con montos en colones fijos aunque la moneda sea $; diagnóstico falso | media | CONFIRMADO | sí | sí |
| C2 | Todo pagado: ¿Y si…? sigue hablando de deudas («goes to —») | media | CONFIRMADO | sí | sí |
| C3 | Todo pagado: el tarrito queda a medias y promete celebrar | media | CONFIRMADO | sí | sí |
| T3 | Stickers de código con la etiqueta cortada por la forma | media | CONFIRMADO | sí | no |
| T1 | Logros pendientes escritos en pasado | media | CONFIRMADO | sí | sí |
| C4 | «Early bird» con un pago atrasado | baja | CONFIRMADO | sí | sí |
| T4 | Dos nombres en inglés para la misma meta | baja | CONFIRMADO | sí | sí |
| T6 | «0 months sooner» | baja | CONFIRMADO | sí | sí |
| T7 | «Your savings cover ₡0.» | baja | CONFIRMADO | sí | sí |
| T8 | Dos logros a la vez, un solo aviso | baja | CONFIRMADO | sí | sí |
| T9 | Semanas contadas en bloques de 7 días desde el 1 de enero | baja | CONFIRMADO | sí | sí |
| C5 | «Every colón» aunque la moneda sea $ | baja | CONFIRMADO | sí | sí |
| T5 | «1 more months» (duplicado de 08-T4) | baja | CONFIRMADO | sí | sí |
| T10 | Frases poco naturales (duplicado de 08-T3, T6, T8) | baja | CONFIRMADO | sí (texto) | sí |
| T2 | El tarrito cuenta desde la meta anterior | baja | DESCARTADO (lo pide el spec §82) | sí | propuesta |
| T11 | Stickers de Astra en español dentro del inglés | baja | DESCARTADO (spec, línea 628) | no | no |

## Cómo llegué aquí
- **Qué supuse:** que forzar el estado con `S.*`, `save()` y `render()` equivale a llegar ahí tocando la app. Para T8 envolví `toast` para contar los avisos. Para C2 y C3 puse los saldos en 0 con pagos extra, como hizo el crítico, y no con la interfaz.
- **Qué pesé más:** lo que la persona lee y que es falso (C1 y C2 dan diagnósticos equivocados, C3 promete algo imposible) por encima de lo que solo suena raro. Por eso esos tres, con T1 y T3, quedan arriba.
- **Dónde tengo dudas:** en C1, cuánta gente usa $ en la beta (quizás poca). En T3, solo medí 4 stickers con isPointInFill; el tester midió 12. En T2, un «descartado» técnico puede igual confundir a alguien sin educación financiera: vale la pena preguntarlo en las pruebas con personas.
- **Qué sesgos pudieron influir:** leí primero los veredictos del adversario, y eso pudo anclarme en sus estados; por eso volví a correr todo. Las capturas son de Chromium, no del iPhone.
