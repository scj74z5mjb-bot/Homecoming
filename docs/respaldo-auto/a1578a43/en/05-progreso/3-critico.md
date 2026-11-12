# 05-progreso · Crítico (v7.49, app en inglés)

Reloj fijo con `page.clock`, zona America/Costa_Rica: **2026-09-30 10:00** (dólares, todo pagado, atrás, más de 2,076 h, recorrido), **2026-12-02 10:00** (sorpresas por la interfaz) y **2026-10-03 10:00** (pago atrasado). Chromium 1194, 390×844 y 320×640, ×2. Scripts `crit/c1.py`, `crit/c2.py`, `crit/c3.py`; salidas `crit/c1.json`, `c2.json`, `c3.json`; capturas en `crit/`. Cero errores de consola y cero `pageerror`.
Leí los títulos de `revision/R1–R10` y los informes del tester y del adversario; lo que ya estaba lo cito abajo.

## Lo que nadie había probado
1. **Otra moneda ($)**: nadie cambió la moneda; en inglés es lo más probable que alguien elija `$`.
2. **Después de pagar todo** («You came home»): Progress, el tarrito y ¿Y si…? con todas las deudas en 0.
3. **Las sorpresas ganadas por la interfaz** (Today → «I paid» el 2 de diciembre y el 3 de octubre), el recorrido de Progress en inglés a 320 día/noche, atrás y recargar con el sticker de cerca abierto, y más de 2,076 h.

## Hallazgos nuevos

### 05-progreso-C1 · media · CONFIRMADO — ¿Y si…? trae montos de colones por defecto aunque la moneda sea dólares
- **Dónde:** `shWhatIf` (index.html:1815): `field('wAmt',…,300000)` y `450000` fijos.
- **Repro:** Ajustes → moneda `$`, salario $2,800, deudas $1,850 y $9,400, pago $400; Debts → «What if…?».
- **Evidencia (`crit/c1.json`, `crit/usd-whatif-extra.png`):** al abrir, sin tocar nada: «With **$11,251** all your debts are paid off. The other **$288,749** is yours: put it in your savings.» En «Surprise expense» (450000 por defecto): «With your current payment the plan never finishes. First the payment has to go up.»; ese diagnóstico es falso: el plan sí termina, lo que pasa es que el gasto de $450,000 tarda más de 1,200 meses (el tope del motor). Con $800 el mismo plan da una respuesta normal («about 2 more months»).
- **Arreglo:** montos por defecto que dependan de la moneda o del plan (por ejemplo, un pago del mes), o el campo vacío. Y, cuando el gasto sorpresa es el que no deja terminar, que no se diga «the payment has to go up». Decide Wilmer (comportamiento).

### 05-progreso-C2 · media · CONFIRMADO — Con todas las deudas pagadas, ¿Y si…? sigue hablando de deudas
- **Dónde:** `shWhatIf` (index.html:1835-1838); el botón está en Debts (1327) y sigue ahí cuando todo está en 0.
- **Repro:** ejemplo `base`, un pago extra por el saldo de cada deuda (las 3 en ₡0; «You came home» ganado); Debts → «What if…?».
- **Evidencia (`crit/c1.json`, `crit/paid-whatif-extra.png`, `crit/paid-whatif-surprise.png`):**
  - extra: «That money goes to **—**. You save **₡0** in interest (0 hours). The month you finish everything stays the same.»
  - raise: «10% is ₡145,000 more a month. If half goes to the plan (₡72,500), you finish **0 months sooner**.»
  - surprise ₡2,000,000: «Your savings cover ₡1,800,000. The other ₡200,000 **comes out of debt payments**, but the month you finish does not change.»
  - job: «…Meanwhile you pay only the minimums…» sin deudas.
- **Arreglo:** con todo pagado, ¿Y si…? debería mandar lo que llega al ahorro (o esconder el botón). Texto nuevo: decide Wilmer. (El «0 months sooner» es T6, pero aquí sale siempre, no solo con 0–1 %.)

### 05-progreso-C3 · media · CONFIRMADO — Al terminar, el tarrito se queda a medias para siempre
- **Dónde:** `vProgress` (index.html:1419-1421), `jarState()` (1179); logros de horas `h*`.
- **Repro:** el mismo estado de C2 (100 % pagado), pestaña Progress.
- **Evidencia (`crit/c1.json` `paid_prog`, `crit/paid-progress.png`):** «₡16,712,000 paid of ₡16,712,000 · 100% of the way», y arriba, en el mismo momento: «Your jar toward A whole year — **955 of 1,038 hours. When it fills up, it celebrates and the next one begins.**» y en la lista «A whole year … 1,993 of 2,076 h». Ya no hay deuda que pagar, así que el tarrito no puede llenarse nunca y la promesa no se cumple. Lo mismo pasa con cualquiera cuya deuda sea menor que una meta de horas: esas cajitas quedan vacías para siempre (con deuda de 95 h, 5 de las 7 metas son imposibles).
- **Arreglo:** con todo pagado, que el tarrito se muestre lleno o diga que llegaste a casa, y que las metas de horas que ya no se pueden alcanzar no se prometan. Decide Wilmer (diseño).

### 05-progreso-C4 · baja · CONFIRMADO — «Early bird» se gana con un pago atrasado
- **Dónde:** `ACH` `s_early` (index.html:1733): `!p.extra && día < 5`, sin mirar el día de pago de la deuda.
- **Repro (reloj 2026-10-03):** una deuda que vence el 28, pagada el 28 de agosto; septiembre no se pagó. Today → «I paid» → confirmar (fecha de hoy, 3 de octubre).
- **Evidencia (`crit/c3.json`, `crit/early-late.png`):** el pago da `gave: ["ontime1","h8","s_early"]`; Progress: «EARLY BIRD … Early bird / You paid before the 5th.» por un pago que llegó 5 días tarde. (Que también dé «One month on time» es R2-01; lo de «Early bird» no está en ninguna R.)
- **Arreglo:** contar «antes de tiempo» contra el día de pago de esa deuda (pagado antes de su `due` en ese mes), o que el texto diga lo que mide. Decide Wilmer (la regla del logro).

### 05-progreso-C5 · baja · CONFIRMADO — «Every colón…» con la moneda en dólares
- **Dónde:** `prog_sub` (index.html:1032; también ES en 680: «Cada colón…»).
- **Evidencia (`crit/c1.json` `usd_prog`):** con `$`: «$216 paid of $11,466 · 2% of the way … **Every colón** that lowers your balance gives you time back.» R6 dijo que «colón» en inglés está bien; lo está con ₡, no con `$`, `€`, `£` o `MX$`, que Ajustes ofrece.
- **Arreglo:** frase sin la moneda («Every bit that lowers your balance…» / «Todo lo que baja tu saldo…») o con `{cur}`. Texto: decide Wilmer.

## Probado sin hallazgo nuevo
- Sorpresas por la interfaz el 2 de diciembre: «I paid» da `s_early` y `s_dec`; se revelan en la lista y de cerca («DECEMBER … December with a plan / A payment in December.»). Solo se anuncia «New achievement: Early bird» (es T8).
- Recorrido de Progress en inglés a 320, día y noche: 2 pasos («Your jar», «If you made a mistake»), sin desborde, `scrollWidth` = 320.
- Atrás con el sticker de cerca abierto: cierra la hoja y queda en Progress. Recargar con una hoja abierta vuelve a Today (así está escrito en index.html:1521, «al cargar, la app queda en la base»).
- Más de 2,076 h (salario ₡5,000 → 17,023 h): sin línea del tarrito, número a 320 dentro de pantalla (39–281 px); la tapa que sale a la derecha ya la vio el tester.
- Dólares en Progress: el historial y «How far you have come» redondean a dólares enteros ($55.50 → «$56»); es la misma causa que R1-03.

## Lo que no probé
iPhone real, VoiceOver, Safari; `€`, `£` y `MX$` (supongo que igual que `$`); pagos con centavos que no cuadren en el historial en dólares (lo dejo en R1-03).

## Cómo llegué aquí
- **Supuse** que una persona en inglés elige `$` más a menudo que ₡; por eso fui primero a la moneda, que nadie había cambiado. También que «terminar de pagar» es el momento que más importa y nadie lo miró completo.
- **Pesé más** lo que la persona ve sin tocar nada (C1 sale al abrir la hoja) y el momento de haber terminado (C2, C3) que la redacción.
- **Dudas:** C3 y C4 pueden ser decisiones de diseño y no defectos; los marco como confirmados porque reproduje exactamente lo que se ve, pero la solución es de Wilmer. En C1, la segunda parte (el diagnóstico falso) aparece solo cuando el gasto supera ~1,200 meses de pago, que en colones casi no pasa.
- **Sesgo posible:** buscaba lo que el tester no cubrió, así que pude darle más peso a casos borde (todo pagado, dólares) que a lo que vive la mayoría durante la beta. Llegué a los estados por JS (moneda, pagos que dejan todo en 0); solo el pago de diciembre y el del 3 de octubre fueron por la interfaz.
