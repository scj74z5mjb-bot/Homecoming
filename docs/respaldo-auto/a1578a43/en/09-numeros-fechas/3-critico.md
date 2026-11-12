# 09 · Números y fechas en inglés — crítico (v7.49)

Scripts: `crit/c1.py`, `crit/c2.py` (resultados en `crit/c1.json`, `crit/c2.json`, capturas en `crit/shots/`). Chromium 1194, `locale en-US`, zona America/Costa_Rica, **reloj fijo 2026-09-30 10:00 (−06:00)**. App en inglés con el botón de idioma de la bienvenida y «Explore with sample data»; después cambié el estado por JS. Día y noche; 390×844 y 320×568. Sin errores de consola en ninguna corrida.

Lo que el tester no miró: **los bordes del redondeo** (cerca de 0, cerca del 100 %, un faltante de centavos, montos por día), y **montos enormes a 320 px**. Probé las tres primeras cosas y salieron tres hallazgos; lo de 320 salió limpio.

## Hallazgos nuevos

### 09-numeros-fechas-C1 · media · CONFIRMADO — En el último tramo la app dice «100% of the way» y «0 h» aunque todavía debés; y «0% of the way» después de pagar
- **Repro:** una deuda con ₡2,000 de saldo y un pago de ₡998,000 de capital (salario de ejemplo, ₡8,382 la hora). Progress, Today, Debts.
- **Evidencia (`crit/c1.json` A_light/A_dark, `crit/c2.json`, `crit/shots/A-pct-*.png`, `A-hours-*.png`):**
  - Progress: «₡998,000 paid of ₡1,000,000 · **100% of the way**» (la barra está en 99.8 %).
  - Today, al mismo tiempo: «YOUR DEBT IN HOURS OF YOUR LIFE **0 h** · ₡2,000 · at ₡8,382 an hour».
  - Debts: «YOU OWE IN TOTAL ₡2,000 · **That is 0 hours of your work.**» y la fila «Card … ₡2,000 · **0 h**».
  - Con saldo ₡5,000 (99.5 %) también dice «100% of the way» y «1 h».
  - Al revés: pagando ₡4,000 de ₡1,004,000: «₡4,000 paid of ₡1,004,000 · **0% of the way**».
- **Causa:** `pct.toFixed(0)` redondea al más cercano (Progress, línea del `prog_paid`); `hrs()` redondea las horas con `Math.round`. Con este salario, cualquier saldo menor que ₡4,191 da «0 h». El anillo ya evita esto con `tot_lt1` («less than 1%»), pero Progress y las horas no.
- **Por qué importa:** es el momento de la meta. Alguien sin educación financiera lee «100%» y «0 h» y deja de pagar; el banco le sigue cobrando los ₡2,000 más intereses. Y «0% of the way» después de su primer pago desanima.
- **No es duplicado:** 05-progreso-C3 es el tarrito a medias al terminar; 02-hoy-C4 es «0 h» con salario 0; 06-hojas-formularios-T5 es «0 hours home» de un pago. Este es el saldo que queda. Igual en español (misma función), no es de la traducción.
- **Arreglo:** el porcentaje hacia abajo (`Math.floor`) y nunca 100 mientras quede saldo; con saldo y menos de 1 h, un texto tipo «less than 1 h» (como `tot_lt1`). Cambia texto: decide Wilmer.

### 09-numeros-fechas-C2 · baja · CONFIRMADO — «Short by $0»: la app avisa de un faltante de cero
- **Repro:** `$`, montos con centavos de forma que lo que queda da −$0.30 (salario 1,500; lo básico 1,174.80; pago 300; ahorro 25.50). Today → «Until payday», el recibo y Money.
- **Evidencia (`crit/c1.json` B_light/B_dark, `crit/shots/short0-*.png`, `short0-receipt-*.png`):** Today: «UNTIL PAYDAY · **Short by $0** · That is what this month is short to cover everything.» Recibo: «Short by $0 … If essentials cost more, **you will be short by more than $0.**» Money: «SHORT BY $0». Y la función de fondo: `money(-0.3)` = **«$-0»** (no aparece hoy en pantalla porque se usa `Math.abs`, pero cualquier monto negativo pequeño sin `abs` saldría así).
- **Causa:** la decisión «alcanza / falta» se toma con el valor sin redondear (`free>=0`) y el número se muestra redondeado. En ₡ casi no pasa (los montos son enteros); en $, €, £ o MX$ con centavos, sí.
- **Arreglo:** decidir con el mismo número que se muestra (`Math.round(free)>=0`) o mostrar centavos cuando la moneda no es ₡. Lo segundo cambia lo que se ve: decide Wilmer. Mismo tronco que R1-03 y 09-T5/T6 (redondeo en $), pero otro síntoma y otra pantalla.

### 09-numeros-fechas-C3 · baja · CONFIRMADO — «Spread evenly, that is about $0 a day» con $12 libres
- **Repro:** `$`, lo que queda hasta el pago = $12 (mes del 24 de setiembre al 24 de octubre). Today → «Until payday».
- **Evidencia (`crit/c2.json`, `crit/shots/D-perday-*.png`):** «You have $12 left … Left until the 24th $12 · **Spread evenly, that is about $0 a day.**» Lo real son $0.40 al día. En ₡ solo pasaría con menos de ₡15 libres, así que en colones no se ve.
- **Arreglo:** con menos de 1 al día, no mostrar la línea (o mostrar centavos en monedas que no son ₡). Decide Wilmer.

## Probado sin defecto (cobertura nueva)
- **Montos enormes a 320×568, día y noche:** ₡9,892,143,210 (1,180,235 h), $1,003,254,321 y MX$31,820,000 en Today, Debts, Money, Progress y el recibo: nada fuera de pantalla (`scrollWidth` = 320 en todas; `crit/shots/big-*.png`). El recibo con «−MX$800,000» entra.
- **MX$** pantalla por pantalla (lo que el tester dejó solo en código): «MX$31,820,000 · at MX$8,382 an hour», recibo «−MX$28,708», «about MX$1,376 a day»: formato coherente.
- **Campo de fecha de «I paid»** con el navegador en `es-CR` y la app en inglés: Chromium muestra «09/30/2026» (sigue el `lang` de la página). En Safari de un iPhone en español puede verse distinto: no lo probé.

## Qué no probé
- iPhone real (teclado y campo de fecha de Safari).
- €, £ en pantalla (mismo `money()` que $ y MX$).
- Un teléfono con zona horaria de EE. UU. y horario de verano (leí el código: las fechas usan fecha local o `Date.UTC`; no vi cuentas de días en milisegundos que se rompan).

## Cómo llegué aquí
- Supuse que el tester ya había agotado «centavos que no suman» (T1–T6), así que busqué otra clase de error: **dónde un redondeo cambia una decisión o un mensaje**, no solo un número. Por eso fui a los bordes: 0, 100 %, faltante de centavos y el monto por día.
- Pesé más C1 porque es la única que puede hacer que alguien deje de pagar: «100%» y «0 h» con saldo es un mensaje de «ya terminaste». La puse en media y no en alta porque hace falta llegar a un saldo muy chico (menos de media hora de trabajo) y la deuda sigue en la lista con su monto.
- Dudas: el saldo de ₡2,000 lo puse por JS, no llegué ahí pagando de verdad durante meses; es un estado al que se llega naturalmente con el último pago, pero no lo recorrí. C2 y C3 dependen de usar $ con centavos; si en la beta casi nadie usa $, bajan.
- Sesgos: igual que el tester, leo como angloparlante de EE. UU.; y como crítico busco a propósito lo que falla, así que no pesé cuánta gente llega a estos bordes. Las capturas A-pct y E tienen encima el aviso «New achievement: Your plan built» (sale al cargar el ejemplo); el texto medido no depende de eso.
