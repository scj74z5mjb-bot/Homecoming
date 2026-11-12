# 09 · Números y fechas (app en inglés), síntesis y verificación

Reloj fijo: 2026-09-30 10:00 (America/Costa_Rica). Chromium 1194, 390×844, claro y oscuro. App en inglés con los datos de ejemplo cargados desde la bienvenida y el estado puesto por JS. Script propio: `sint/s1.py`, salida en `sint/s1.json`, capturas en `sint/shots/` (T1-*, T2-debts-*, T4-*, C1-*, C2-*, C3-*). No hubo errores de consola. No toqué el repo.

## Lo principal, dicho simple
Casi todo sale de una sola raíz: **en dólares la app redondea cada número a dólares enteros, pero calcula con centavos.** Por eso lo que se ve no cuadra:
- «at $9 an hour», pero las horas se cuentan con $8.67 (719 h, no 693);
- el mínimo del préstamo sale como $150 en una pantalla y $151 en otra, y el plan manda a pagar $150 de una cuota de $150.25;
- «$113 more» y «+ $114» en la misma tarjeta;
- «Essentials $820» y la meta «$821»;
- «Short by $0» y «about $0 a day».

En colones no pasa, porque los montos son enteros. Todo esto sale igual con la app en español: **no es un problema de la traducción.**

Hay dos cosas que no dependen de los centavos:
- **¿Y si…?** abre con ₡300,000 o ₡450,000 fijos aunque la moneda sea $. Por eso dice «The other $293,999 is yours» o que el plan nunca termina, y eso es falso. Ya lo reportó 05-progreso-C1.
- **En colones también**, cuando falta poco, Progress dice «100% of the way» y Today «0 h» aunque todavía se deben ₡2,000.

## Verificación, hallazgo por hallazgo

**T1 · media · CONFIRMADO (lo corrí).** `hourly()` = 8.6705. Today: «719 h» y «$6,235 · at $9 an hour». Dividiendo a mano, 6,235 ÷ 9 = 693. En el recibo, «Your debts take 35 of your 173 work hours» (300 ÷ 9 = 33). El adversario tiene razón en que las horas están bien calculadas y cuadran entre pantallas. Aun así dejo media: la app muestra la fórmula a la vista y la fórmula no da. Es la idea central del producto. El arreglo cambia un texto visible (2 decimales en la tarifa), así que lo decide Wilmer.

**T2 · media · CONFIRMADO (lo corrí).** `dueMin` = [36, 151] y `mins()` = 187. En Debts, «Car loan · minimum · $150», y «Visa card · minimum $36 + $114 · $150». El reparto le da $150 al préstamo: menos que su cuota real ($150.25) y menos que el mínimo que la misma app calcula ($151). Contradice la regla del spec de que «el número que se muestra es el que se acepta». El arreglo (trabajar en centavos cuando la moneda no es ₡) cambia montos visibles y el reparto, así que lo decide Wilmer.

**T3 · baja · CONFIRMADO (lo corrí).** «$113 more than the minimums» y «minimum $36 + $114» en la misma tarjeta. La hoja trae `bAmt` = 113; con Save sin tocar nada, `S.budget` pasa de 299.5 a 300. Guardar solo si el campo cambió cumple lo que el spec ya dice desde v7.43, así que esa parte no necesita a Wilmer. Lo de $113/$114 se arregla con T2.

**T4 · media · CONFIRMADO (lo corrí). Duplicado de 05-progreso-C1.** Con «If extra money comes in», el campo viene en 300000: «With $6,001 all your debts are paid off. The other $293,999 is yours». Con «Surprise expense», el campo viene en 450000: «With your current payment the plan never finishes. First the payment has to go up.» Se reporta una sola vez, en 05-progreso. El valor inicial cambia comportamiento visible, así que lo decide Wilmer.

**T5 · baja · CONFIRMADO (lo corrí).** En Money: «Essentials $820» y, en la tarjeta del ahorro, «Next step: one month $821». Viene de la misma raíz de centavos. Si se muestran centavos en $, se arregla con T2. Si solo se iguala el redondeo, no hace falta decisión.

**T6 · baja · CONFIRMADO (lo corrí).** `startingDebt()` = 6354.499999999999, y Progress dice «$120 paid of $6,354». Debts dice $6,235, y 6,235 + 120 = 6,355. Es un error de coma flotante. Se arregla redondeando a centavos antes de redondear a enteros, sin cambiar textos. No está en R1-03 (esa revisión habla del recibo y del aguinaldo).

**C1 · media · CONFIRMADO (lo corrí), en colones.** Con una deuda de ₡2,000 y ₡998,000 ya pagados: «₡998,000 paid of ₡1,000,000 · 100% of the way», con la barra al 99.8 %. Today dice «0 h · ₡2,000» y Debts «That is 0 hours of your work.» En el caso contrario, con ₡4,000 pagados de ₡1,004,000: «0% of the way». Decir 100 % y 0 h cuando todavía se debe es exactamente lo que la persona no debe creer. Es distinto de 05-progreso-C3, que es con todo pagado. El arreglo (bajar el porcentaje, no decir 100 mientras haya saldo, y «less than 1 h») agrega un texto, así que lo decide Wilmer.

**C2 · baja · CONFIRMADO (lo corrí).** Con lo que queda en −$0.30, Today dice «UNTIL PAYDAY · Short by · $0». Además `money(-0.3)` devuelve «$-0». La decisión se toma con el número sin redondear y el texto muestra el redondeado. Si la decisión se toma con el número que se muestra, no cambia ningún texto, pero cambia qué tarjeta sale, así que lo marco para Wilmer.

**C3 · baja · CONFIRMADO (lo corrí).** Con $12 libres, el recibo dice «Left until the 15th $12 · Spread evenly, that is about $0 a day.» Lo real es unos 40 centavos al día. Esconder la línea o mostrar centavos cambia lo visible, así que lo decide Wilmer.

Nada quedó descartado. Tester y adversario solo discrepan en la gravedad de T1: lo reproduje y mantengo media, por la razón de arriba.

## Tabla final

| id | título | gravedad | estado | lo corrí | dónde | arreglo | Wilmer |
|---|---|---|---|---|---|---|---|
| 09-T1 | «at $9 an hour» no es la tarifa con que se cuentan las horas (719 h en vez de 693) | media | CONFIRMADO | sí | Today, revelación, recibo, I paid; `money()` | tarifa con 2 decimales si la moneda no es ₡ | sí |
| 09-T2 | mínimo en $ sale $150/$151, y el plan asigna $150 a una cuota de $150.25 | media | CONFIRMADO | sí | Debts, hoja de deuda, pasos 2 y 5, .ics, I paid; `dueMin`, `monthSplit` | trabajar en centavos si la moneda no es ₡ | sí |
| 09-T3 | $113 y $114 en la misma tarjeta; Save sin tocar cambia 299.5 → 300 | baja | CONFIRMADO | sí | Debts «Your plan», hoja del pago (budget-save) | guardar solo si el campo cambió; lo demás con T2 | no |
| 09-T4 | ¿Y si…? abre con 300000/450000 en $ («$293,999 is yours», falso «never finishes») | media | CONFIRMADO (duplicado de 05-progreso-C1) | sí | hoja ¿Y si…? | valor inicial según la moneda o el salario | sí |
| 09-T5 | Essentials $820 y meta de un mes $821 | baja | CONFIRMADO | sí | Money | mismo redondeo, o centavos en $ | no |
| 09-T6 | «$120 paid of $6,354» cuando se debe $6,235 | baja | CONFIRMADO | sí | Progress; `startingDebt()` | redondear a centavos antes | no |
| 09-C1 | «100% of the way» y «0 h» con saldo pendiente; «0%» después de pagar | media | CONFIRMADO | sí | Progress, Today, Debts | % hacia abajo, nunca 100 con saldo; «less than 1 h» | sí |
| 09-C2 | «Short by $0» con −$0.30; `money(-0.3)` = «$-0» | baja | CONFIRMADO | sí | Today, recibo, Money | decidir con el número mostrado | sí |
| 09-C3 | «about $0 a day» con $12 libres | baja | CONFIRMADO | sí | recibo de Until payday | esconder la línea o mostrar centavos | sí |

## Cómo llegué aquí
- **Supuse** que lo que importa es qué ve la persona. Reproduje los nueve con un script propio, no con los JSON de otros, en claro y oscuro, con el reloj fijo en 2026-09-30.
- **Pesé más** que casi todo sale de una sola raíz: `money()` redondea a unidades y el motor calcula con centavos. Por eso sugiero una sola decisión («en $ se muestran centavos, o no») en vez de nueve arreglos sueltos.
- **Dudas:** no sé cuánta gente de la beta va a usar $. Si es poca, los de centavos bajan de prioridad. C1, que pasa en colones, y T4 no bajan. En T1 me separé del adversario y dejé media. Es un juicio, no una medición.
- **Sesgos:** puse el estado por JS, igual que tester y adversario, así que comparto sus supuestos sobre los datos. No repetí el recorrido tecleando en Armá tu plan (el tester sí, `t4.py`). Para T4 me apoyé en que 05-progreso ya lo tenía, pero igual lo corrí.
