# 09 · Números y fechas en inglés — tester (v7.49)

App en inglés (`S.lang='en'`, elegido con el botón de idioma de la bienvenida), Playwright con Chromium 1194, 390×844, día y noche, `locale en-US`, zona America/Costa_Rica. **Reloj fijo: 2026-09-30 10:00 (−06:00)**, miércoles.
Escenarios: (a) datos de ejemplo en colones (`t1.py`); (b) moneda **$** con montos con centavos puestos en el estado (`t3.py`, `t5.py`, `t6.py`); (c) recorrido real en $: bienvenida con `6,234.56` / `300.00` / `$1,500.50`, Armá tu plan escribiendo `1,234.56`, `24.99`, `35.50`, `1`, `5,000`, `9.5`, `150.25`, `22`, paso 2 `112.50`, paso 3 `25.50` (`t4.py`); (d) `num()` con 31 formatos (`t2.py`).
Scripts, JSON y capturas: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/en/09-numeros-fechas/` (capturas en `shots/`). Sin errores de consola en ninguna corrida (día y noche).

Idea común: en colones todo cuadra (los montos son enteros). Con **$, €, £ o MX$** (que Ajustes ofrece) la app sigue redondeando todo a la unidad, y ahí $1 sí se nota.

## Hallazgos

### 09-numeros-fechas-T1 · media · CONFIRMADO — En dólares, «at $9 an hour» no es la tarifa con la que se cuentan las horas
- **Repro:** salario $1,500 (o `$1,500.50` en la bienvenida), deuda $6,234.56. Today / revelación.
- **Evidencia:** Today «719 h» y «$6,235 · at $9 an hour»; revelación «$6,235 · $9 an hour» con «719 h» (`t3.json`, `t4-light.json`, `shots/usd-light-today.png`, `shots/wiz-light-reveal.png`). La app usa $8.67 (`hourly()`=8.6705); con el $9 que muestra, 6,235 ÷ 9 = **693 h**, no 719 (3,7 % de diferencia). Igual en el recibo: «Your debts take 35 of your 173 work hours» (300 ÷ 9 = 33) y en «I paid»: «$150 comes off Visa card. That is 17 hours home» (150 ÷ 9 = 16,7). En colones la diferencia es invisible (₡8,382).
- **Causa:** `money()` (línea `const money=n=>…Math.round(n).toLocaleString('en-US')`) redondea a la unidad también la tarifa por hora.
- **Arreglo:** mostrar la tarifa por hora con 2 decimales cuando la moneda no es ₡ (p. ej. `$8.67`), o con una función `moneyRate`. Cambia texto visible: lo decide Wilmer.

### 09-numeros-fechas-T2 · media · CONFIRMADO — En dólares, el mínimo de una deuda sale con tres números distintos, y el plan manda a pagar menos que la cuota
- **Repro:** $; préstamo «Car loan» con cuota `150.25`, tarjeta con mínimo `35.50` (recorrido real en Armá tu plan, `t4.py`; y estado directo, `t3.py`).
- **Evidencia (misma pestaña Debts, `t3.json`):** «How much goes to each debt»: «Car loan · minimum **$151** + $113 · $264»; más abajo, «Your debts»: «Car loan · min. **$150** · 9.5% · day 22»; hoja de la deuda: «Minimum payment **$150**». Paso 2: «you have to pay **$187** each month», pero los mínimos que se ven suman $36 + $150 = $186. En el recorrido real (paso 5 y Debts, `t4-light.json`): «Car loan · installment · **$150**» con la cuota real en $150.25 y el mínimo interno en $151 (`dueMin`); el calendario dice «This month's payment: $150» (`t5.json`, .ics) y «I paid» trae 150 escrito.
- **Causa:** `money()` redondea (150.25 → $150); `dueMin()` redondea hacia arriba a la unidad (→ 151, «en colones enteros»); `monthSplit()` reparte en unidades enteras con piso (la cuota queda en 150).
- **Efecto:** la persona paga $150 y el banco espera $150.25; la app lo cuenta como pagado (R1-01 es la misma familia, pero aquí el monto bajo lo propone la app).
- **Arreglo:** con moneda distinta de ₡, trabajar en céntimos: `dueMin` hacia arriba al céntimo, `monthSplit` por céntimos y `money()` con 2 decimales. Cambia lo que se ve: lo decide Wilmer.

### 09-numeros-fechas-T3 · baja · CONFIRMADO — Un pago mensual con centavos se muestra de dos maneras y se cambia solo al abrir y guardar «Change my payment»
- **Repro:** $; paso 2 de Armá tu plan: `112.50` (presupuesto guardado 299.50).
- **Evidencia (`t4-light.json`, `t6.json`):** paso 5: «What you added on top $113 · Total each month $300», y la fila: «Visa card · minimum $36 + **$114** · $150». Debts: «You pay $300 a month, **$113** more than the minimums» y en la misma tarjeta «minimum $36 + **$114**». Abrir «Change my payment» trae `113` en el campo; tocar «Save» sin tocar nada cambia `S.budget` de **299.5 a 300** (`budget-save` no revisa si el campo se editó, a diferencia de Ajustes desde v7.43).
- **Arreglo:** el mismo arreglo de céntimos de T2; y en `budget-save`, guardar solo si el campo cambió (como `edited()` en Ajustes).

### 09-numeros-fechas-T4 · media · CONFIRMADO — ¿Y si…? propone ₡300,000 y ₡450,000 aunque la moneda sea $
- **Repro:** moneda $, salario $1,500, deudas $6,235 → Debts → «What if…?».
- **Evidencia (`t6.json`, `shots/usd-light-whatif-extra.png`, `shots/usd-dark-whatif-surprise.png`):** «If extra money comes in» abre con `300000`: «With $6,011 all your debts are paid off. The other **$293,989** is yours: put it in your savings.» «Surprise expense» abre con `450000`: «With your current payment the plan never finishes. First the payment has to go up.» — un susto falso: con un gasto razonable el plan sí termina.
- **Causa:** los valores iniciales están fijos en colones (`field('wAmt',…,300000)` y `450000`).
- **Arreglo:** que el valor inicial dependa de la moneda o del salario (p. ej. un 20 % y un 30 % del salario, redondeado). Cambia lo que se ve: lo decide Wilmer.

### 09-numeros-fechas-T5 · baja · CONFIRMADO — En Money, la misma meta dice $820 y $821
- **Repro:** $; lo básico `820.40`.
- **Evidencia (`t3.json`, `shots/usd-light-savings.png`):** «When you get paid»: «Essentials … **$820**»; en la tarjeta del ahorro: «Next step: one month **$821**». La meta usa `Math.ceil`, la fila `Math.round`. Es de la misma familia que 04-tu-plata-T4, pero con otro número y en otra fila (allá lo básico era exacto).
- **Arreglo:** mostrar la meta con el mismo redondeo que lo básico (o con centavos en $).

### 09-numeros-fechas-T6 · baja · CONFIRMADO — En Progress, lo pagado más lo que falta no da lo que debías
- **Repro:** $; pagos con centavos (capital 9.79 + 110.15).
- **Evidencia (`t3.json`):** Progress «**$120** paid of **$6,354**»; Debts «You owe in total **$6,235**». 6,235 + 120 = 6,355, no 6,354 (6,234.56 + 119.94 = 6,354.50 → redondeo de coma flotante hacia abajo). Misma familia que R1-03 (decimales que no suman), pero en otra pantalla que R1-03 no nombra.
- **Arreglo:** calcular «de X» como la suma de lo que ya se muestra redondeado, o mostrar centavos en $.

## Ya reportado, visto en inglés (no lo cuento otra vez)
- Historial de Progress con la fecha cruda «2026-09-15» (R2-09): igual en inglés.
- «It arrives by 20 December» en formato británico, el resto en formato de EE. UU. (04-tu-plata-T2).
- «Every colón that lowers your balance…» (Progress), «…interest per colón you owe» con la moneda en $ (03-deudas-plan-T5; `prog_sub` y `st_agui_b` son dos lugares más de lo mismo).
- «3,5%» se lee 35 y «36,48%» 3648: el «%» queda antes de las reglas de coma decimal (misma causa que R8-01; el arreglo de R8-01 lo resuelve).
- «1.200» se lee 1,200 aunque en $ alguien quiera decir 1.20 con tres decimales (R8-10).
- CSV con «Capital» y «h», decimal con punto (R3-07, R6-09).
- Campos del paso 2 y 3 con `inputmode="numeric"`: en iPhone no se escriben centavos (06-hojas-formularios-T7).

## Revisado sin defecto
- **`num()` con formato inglés:** `2,450.75`, `$2,450.75`, `1,000,000`, `1,000,000.00`, `12,500`, `10,000.25`, `$ 1,200`, `USD 1,200`, `MX$1,500.50`, `.75`, `2,450.`, `24.99%`, `2 450` → todos bien. La coma decimal española (`12,50`, `36,48`, `€1.234,56`) también. Lo que se escribe es lo que se guarda (Ajustes, bienvenida y Armá tu plan; `S` y `wiz.debts` guardan 1234.56, 35.5, 150.25, 1500.5).
- **Miles y signos:** siempre `₡16,220,000` / `$6,235` con coma de miles; negativos como «−$820» con el signo menos tipográfico antes del símbolo.
- **Fechas:** «Today is Wednesday, September 30.»; `fmtDate` para 1 ene, 1/2/3 set, 31 dic; «September 5, 2026»; «September 24 to October 24»; «June 2027», «August 2028». Nombres de mes completos en todo lado: no hay «Sept» ni «Sep».
- **Ordinales:** 1st…31st, incluidos 11th, 12th, 13th, 21st, 22nd, 23rd, 31st; también con el día como texto.
- **Plurales:** `plural()` pasa «1 months/hours» a singular sin tocar «21 hours» ni «1,001 hours».
- **Horas de vida en colones (datos de ejemplo):** Today 1,935 h = 74 + 763 + 1,098 (Debts y anillo); «Already back home 58 h» = 15 + 14 + 8 + 8 + 13 (historial) = 29 + 16 + 13 (hojas de deuda); ₡492,000 pagado + ₡16,220,000 = ₡16,712,000; recibo 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292 y 62 de 173 horas; aguinaldo 600,000 + 595,000 + 255,000 = 1,450,000; ahorro «July 2027» (600,000 ÷ 60,000 = 10 meses).
- **Horas en $:** 142 + 577 = 719 en Debts, anillo y Today (cuadran entre sí; el problema de T1 es solo la tarifa mostrada).
- **Recordatorios .ics en inglés:** «Pay Visa card», «Payday today», fechas y RRULE bien.
- Día y noche: mismos textos; sin desbordes vistos en las capturas revisadas.

## No cubierto
- €, £ y MX$ solo por código (mismo `money()`); no los recorrí pantalla por pantalla.
- 320/360 px (lo cubren otras áreas).
- iPhone real: el teclado decimal y cómo Safari muestra los números.
- Respaldo cifrado y fechas de «último respaldo» (`toLocaleDateString('en-US')`), solo leído en el código.

## Cómo llegué aquí
- Supuse que una persona angloparlante en Costa Rica muy probablemente usa dólares, porque Ajustes ofrece $ y muchos préstamos y tarjetas en CR van en dólares. Por eso puse la mayor parte de la prueba en $ con centavos. Si Wilmer piensa que en la beta casi nadie va a usar $, T1–T3 y T5–T6 bajan de prioridad. T4 no baja: pasa aunque los montos sean enteros.
- Le di más peso a lo que cambia una decisión: la tarifa por hora (es la idea central de la app) y una cuota que la app propone por debajo de la real. Lo de $1 que no suma lo dejé en baja.
- Dudas: no sé si Wilmer quiere centavos en pantalla (va contra «simpleza»). Otra opción es redondear, pero con una sola regla en todas partes. En T2 no confirmé qué hace un banco real con $0.25 de menos: el efecto en el banco es PLAUSIBLE; lo que muestra la app sí está medido.
- Sesgos: leo con ojos de EE. UU. (formato de fechas y comas), y busqué a propósito casos con centavos, que en colones casi no existen. Los datos en $ los puse directo en el estado en `t3`, pero el recorrido real de `t4` (tecleando) dio lo mismo.
