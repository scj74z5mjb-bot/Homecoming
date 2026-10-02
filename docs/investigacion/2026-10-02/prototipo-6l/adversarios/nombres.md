# Adversario F3 · nombres (prototipo proto/union contra v7.51)

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/proto/final/adv/nombres/`

## Cómo se buscó
- Diccionario I18N extraído con node (`proto.json`, `old.json`): 857 claves por idioma, paridad ES/EN completa (0 faltantes). 119 nuevas, 137 cambiadas, 46 borradas.
- `crawl.py`: 14 estados (los 7 ejemplos + una tarjeta, un préstamo, una compra a cuotas, seis deudas mezcladas, todo pagado, una pagada, sin deudas) × ES/EN × 4 pestañas, 13 hojas generales, hoja de deuda / historial / «Ya pagué» por cada deuda, ¿Y si…? ×4, Armá tu plan pasos 0–5. Lo mismo con la v7.51 (`out/v751.json`) para comparar. Reloj fijo 2026-10-01.
- Aparte: `onb2.py`/`onb.py` (deuda de la bienvenida), `wizpaid.py` (Armá tu plan con todo en cero), `due31.py` (día 31 en noviembre).
- Resultado general: no quedan «bola de nieve», «avalancha», «Orden de ataque», «mín.», «vence», «Tu pago a deudas» en pantalla (ES ni EN); no hay español en EN ni inglés en ES; sin `undefined`/`NaN`/`{llave}`; sin errores de consola en el recorrido real. Horas: Tu plata, Deudas (tarjeta, filas y «deuda por deuda») y las líneas de Armá tu plan ya no las tienen.

## BLOQUEA (del prototipo)

### B1. La deuda de la bienvenida («Todas mis deudas») se llama «cuota»
- Reproducir: bienvenida con 2,500,000 / 150,000 / 600,000 (o `onbData.debt=2500000;onbData.pay=150000;onbData.sal=600000;onbFinish()`), ir a Deudas.
- Dice: Tu plan «Tu cuota ₡150,000», «Pagás ₡150,000 al mes: justo lo necesario», fila «cuota ₡150,000 · 20% · toca pagar el 15»; «Cambiar mi pago»: «Tu cuota es ₡150,000 al mes»; hoja de la deuda «Cuota del mes» y «Póliza al mes ₡0». EN: «Your installment».
- Por qué: esa deuda es la suma de tarjetas y préstamos (la pregunta 2 fue «¿Cuánto pagás al mes, en total, a tus deudas?»). 6l D1: para varias deudas juntas la palabra es «pagos». Se ve en el camino de toda persona nueva. Causa: `onbFinish` le pone `type:'loan'` y `payKey()` elige `_loan`.
- v7.51 decía «justo los mínimos» y «mín. ₡150,000» (tampoco exacto, pero genérico). Lo nuevo es «cuota».
- Captura: `h-bienvenida-tu-cuota.png`, `onb-debts-es-proto.png`, `onb-shHist-es-proto.png`, `onb-shBudg-es-proto.png`, `onb-debts-en-proto.png`.
- Arreglo propuesto: con `isOnbDebt(d)` usar las claves de «pagos» (`wz5_row_mins`, `sh_budget_sub`, `plan_budget_min`; fila «tus pagos ₡150,000») y no mostrar «Póliza al mes».

### B2. Día 31 en un mes de 30: la misma tarjeta dice «el 30» y «el 31»
- Reproducir: `due31.py` (reloj 2026-11-02, dos deudas con día 31).
- Deudas: «Cuánto va a cada deuda este mes» dice «toca pagar el 30»; «Tus deudas», justo debajo, «toca pagar el 31»; la hoja de la deuda «Día que toca pagar 31». Noviembre no tiene 31.
- v7.51 decía «día 31» en la lista (neutro, no decía cuándo toca este mes). «Toca pagar el 31» es del prototipo.
- Captura: `h-dia31-deudas.png`.
- Arreglo: en «Tus deudas» y en la hoja usar `ordDay(dueThisMonth(d))`, o una frase neutra para el día fijo (la decisión «vence el 30» de v7.51 sigue esperando a Wilmer).

### B3. Solo compras a cuotas: Hoy dice que debés ₡0
- Reproducir: una sola deuda `cuotas` (Tele, ₡150,000, 25,000 al mes).
- Hoy: «Tu deuda, en horas de trabajo · 0 h · ₡0 · a ₡8,382 la hora de trabajo», con la línea «Más ₡150,000 en compras a cuotas…». Deudas: «Debés en total ₡150,000».
- Sale de 6l D2 (las cuotas no entran en la frase grande). Con al menos una deuda con intereses está bien. Con solo cuotas, el rótulo «Tu deuda» con «₡0» es falso. Decide Wilmer: esconder el número o cambiar la frase en ese caso.
- Captura: `h-solo-cuotas-hoy.png`, `h-solo-cuotas-deudas.png`.

## MENOR (del prototipo)
1. **Horas en el paso 4:** «Empezar por la más cara te ahorraría ₡X de intereses, menos de una semana de tu trabajo» (`wz4_why_snow*`, `wz4_why_then_snow`, `wz4_why_gen_snow`, también `_cuo`). 6l: horas solo en Hoy y Progreso, y Camino C dice la regla en colones. En v7.51 no existía. Captura `h-paso4-semana.png`.
2. **El mismo dato con cinco nombres:** paso 1 «Pago mínimo del mes» / «Cuota del mes»; formulario «Pago mínimo al mes» / «Cuota al mes»; hoja de la deuda «Pago mínimo» / «Cuota del mes»; compra a cuotas «Cuota al mes». EN: «This month's minimum», «Minimum payment a month», «Minimum payment», «Monthly installment», «Installment a month», «Installment».
3. **Armá tu plan con todo en cero (paso 2):** con tarjeta y préstamo en ₡0 dice «Tu mínimo es ₡0 al mes» (mezcla: también hay un préstamo), «además de esos ₡0» y «Con eso pagás menos intereses, aunque terminás casi en la misma fecha» (falso). v7.51 decía «Tu deuda te pide ₡0» y la misma frase falsa; la mezcla «mínimo» es nueva. Captura `wiz2-twopaid-es-proto.png`, `wiz2-twopaid-en-proto.png`.
4. **Una sola deuda:** Deudas sigue mostrando «Cuál va primero» con los dos botones y ahora también «¿Por qué este orden? ›», que abre la hoja de los dos órdenes sin decir nada de tu deuda (6g: con una deuda no hay elección). Los botones ya estaban en v7.51 («Orden de ataque»); la puerta es nueva. Captura `h-una-deuda-orden.png`.
5. **Consejo del recorrido en Deudas (`ct_debts2_b`):** «Todas reciben sus pagos. Cuando una se termina, va a la siguiente.» No dice qué va a la siguiente (lo de más), y con compras a cuotas no es así. Es el texto que dice 6l D1: lo cambia Wilmer.
6. **EN quedó con el nombre viejo del ingreso:** ES cambió a «Lo que te llega al mes» (Ajustes); EN sigue «Take-home pay a month» y el recibo «Take-home pay» (= salario neto, lo que F2 quitó). El consejo `ct_today3_b` sigue diciendo «de tu salario» / «of your pay».
7. **Tercera fila de Tu plan:** el prototipo dice «Al mes, en total»; 6l A dice «Tus pagos al mes, con lo de más» y 6l B1 pone «Al mes, en total». El spec se contradice: que Wilmer elija.
8. **«Camino»:** D3-A dice que desaparece, pero Progreso B conserva «Cuánto del camino llevás» (y lo pide el mismo spec). Solo para dejarlo escrito.

## Ya pasaba en la v7.51 (no es del prototipo)
- **Todo pagado (BLOQUEA de severidad, pero viene de antes):** Deudas dice «Pagás ₡135,000 al mes: ₡135,000 más que tus pagos. Eso de más va a una sola deuda a la vez.» con todas las deudas en ₡0 (v7.51: «más que los mínimos. Esa diferencia…»). Con una sola deuda en ₡0, la misma frase en plural. Captura `h-todo-pagado-plan.png`.
- **Aguinaldo con todo pagado o sin deudas:** «te sugiero: ₡600,000 a tu ahorro, ₡0 a —, y ₡850,000 para vos». Captura `h-todo-pagado-aguinaldo.png`.
- **Día inventado de la bienvenida:** la deuda de la bienvenida lleva `due:15` sin que la persona lo diga. Hoy ahora lo pone de titular («Tu próximo pago · Todas mis deudas · Toca pagar el 15.») y ofrece «Recordármelo en el calendario» para ese día. En v7.51 decía «Vence el 15». Captura `onb-today-es-proto.png`.
- **Sin deudas:** «Pagás ₡0 al mes: justo lo necesario», los botones de orden, y en Hoy «Todo lo de este mes está pagado · ₡0 en total».
- **Horas fuera de Hoy y Progreso:** hoja de la deuda («Horas a casa» y «N h» por pago), «Ya pagué» («Eso son N horas a casa») y el aviso «Pago anotado. N horas a casa.». 6l no los nombra entre los lugares de donde se quitan; el prototipo sacó las horas de `dh_left` pero dejó estas. Decide Wilmer. Captura `h-hoja-deuda-horas.png`, `h-ya-pague-horas.png`.
- **«Pago a deudas»** en el recibo de «Hasta que te paguen» (`brk_debts`, igual en las dos versiones). G0 pide un solo nombre; es el «Tu pago a deudas» de antes con otro artículo. Captura `h-recibo-pago-a-deudas.png`.
- **Recorrido de Deudas (`ct_debts1_b`):** «Cuánto pagás al mes y el mes en que terminás». Tu plan no dice en qué mes terminás todo (solo cuándo queda en cero la primera). `ct_today4_b` dice lo mismo.
- **EN `wz2_h`:** «on top of that ₡435,500» suena raro.

## Lo que salió bien
- «mínimo» en tarjetas y «cuota» en préstamos y compras a cuotas, sin excepciones en filas, «Cuánto va a cada deuda», paso 5, «Cambiar mi pago» y «Tu plan» con una deuda (aparte de la deuda de la bienvenida, B1).
- «toca pagar el X» en Hoy, la lista del mes, Deudas y la hoja; «día de pago» solo para la persona (Ajustes, Tu plata, recorrido). EN usa ordinales en todas partes («due on the 1st/2nd/3rd»).
- Con seis deudas no hay frases cortadas ni mezcladas. Con compras a cuotas, «Tus cuotas · ₡X al mes» y «falta 1/faltan N» están bien.
