# 09 · Números y fechas en inglés — adversario (v7.49)

Script propio: `adv/a1.py` (resultados en `adv/a1.json`, capturas en `adv/shots/`). Chromium 1194, 390×844, `locale en-US`, zona America/Costa_Rica, reducir movimiento. **Reloj fijo: 2026-09-30 10:00 (−06:00).** Estado puesto por JS después de los datos de ejemplo: moneda `$`, salario 1500, lo básico 820.40, pago al mes 299.5, Visa 1234.56 (mín. 35.50), Car loan 5000 (cuota 150.25); para T6 dos pagos (capital 9.79 y 110.15). Corrí **inglés y español**, día y noche. Sin errores de consola en las 4 corridas.

**Lo más importante para todos:** los seis se reproducen **idénticos en español** con `$` (`money()` usa `toLocaleString('en-US')` y la moneda es solo un símbolo, spec línea 743). No son defectos del inglés: son defectos de «moneda distinta de ₡», que el spec nunca trató (dice «colones enteros» en 6e5, líneas 151–152). Que se vean más en inglés es una suposición razonable del tester (quien usa la app en inglés probablemente usa $), no algo medido.

| id | veredicto | resumen |
|---|---|---|
| T1 | exagerado | Reproducido («719 h», «$6,235 · at $9 an hour», `hourly()`=8.6705). Pero las horas están bien y cuadran en todas partes; solo la etiqueta de la tarifa va redondeada. Baja, no media. |
| T2 | se sostiene (media) | `dueMin` = [36, 151]; `mins()`=187; lista «min. $150»; el plan le da $150 al Car loan: menos que su cuota real (150.25) y que el mínimo de la propia app (151). |
| T3 | se sostiene (baja) | «$113 more than the minimums» y «minimum $36 + $114» en la misma tarjeta; `bAmt`=113; Save sin tocar: 299.5 → 300. Contradice «las hojas guardan solo lo que cambiaste» (v7.43). |
| T4 | se sostiene (media) | `wAmt` arranca en 300000 y 450000 con $: «The other $293,999 is yours» y «the plan never finishes». Con $450 da una respuesta sensata. |
| T5 | se sostiene (baja) | «Essentials $820» y «Next step: one month $821». Pariente de 04-tu-plata-T4 pero otro par de números; el arreglo de 04-T4 no lo resuelve. No es duplicado. |
| T6 | se sostiene (baja) | `startingDebt()` = 6354.499999999999 → «$120 paid of $6,354»; Debts «$6,235». Otra pantalla que R1-03; no es duplicado. |

## Detalle

### T1 — exagerado
- Medido: Today «719 h» / «$6,235 · at $9 an hour» (en) y «a $9 la hora» (es). `hourly()` = 8.670520…; `debtHours` = 142 + 577 = 719, igual en Debts («That is 719 hours of your work»).
- Por qué no es media: ningún número calculado está mal; las horas cuadran entre pantallas (spec «Horas que cuadran»). Lo que no cuadra es una etiqueta redondeada, y solo lo nota quien divida a mano. El público (sin educación financiera) casi no lo va a hacer. Queda como **baja**, y es un cambio de texto (decide Wilmer). Igual en español.

### T2 — se sostiene
- Medido (en y es igual): `S.debts.map(dueMin)` = [36, 151]; `mins()` = 187. «How much goes to each debt»: «Car loan · minimum · $150». «Your debts»: «min. $150». Visa «minimum $36 + $114 · $150». Suma 300.
- La propia app dice que el mínimo del Car loan es 151 (lo usa para «los mínimos suman»), pero el reparto le da 150, y la cuota real es 150.25. Spec 6e5: «el número que se muestra es el que se acepta»; acá se muestra 150 y se acepta 151 en un lado y 150 en otro. Con R1-01 (pagar menos del mínimo cuenta como pagado), la persona puede quedar $0.25 corta con el banco sin aviso. No encontré cómo refutarlo. Media es razonable. Igual en español.
- Ojo: `dueMin` hace `ceil` **siempre**, y el spec (línea 152) pide redondear hacia arriba sobre todo cuando la deuda debe menos que su mínimo. En colones da lo mismo; en $ no.

### T3 — se sostiene
- Medido: «You pay $300 a month, $113 more than the minimums» y «minimum $36 + $114»; hoja con `bAmt` = "113"; Save sin tocar: `S.budget` [299.5, 300]. Igual en español.
- Es poco dinero ($0.50), por eso baja. Pero cambiar un dato sin que la persona lo toque contradice lo que el spec dice de las hojas desde v7.43 («guardan solo lo que cambiaste»).

### T4 — se sostiene
- Medido: `wAmt` = "300000" → «With $6,001 all your debts are paid off. The other $293,999 is yours: put it in your savings.»; «Surprise expense» `wAmt` = "450000" → «With your current payment the plan never finishes. First the payment has to go up.» Con 450 escrito: «Your savings cover $251. The other $199 comes out of debt payments: about 1 more months at the end.»
- El valor inicial es una elección de diseño para colones (6e8, «¿Y si…? con plata grande»), pero con $ se ve absurdo y el «never finishes» asusta sin razón. Media se sostiene: es lo primero que ve quien abre la hoja. Igual en español. (Aparte: «about 1 more months» es plural roto, ya visto en otras áreas.)

### T5 — se sostiene
- Medido: «Essentials $820» y «Next step: one month $821» (en y es). La meta con `Math.ceil` parece a propósito (no mostrar una meta cumplida antes de tiempo); la fila usa `Math.round`. Es real, baja. No es duplicado de 04-tu-plata-T4 (allá era saldo vs. «te faltan»); el arreglo propuesto allá no toca este par.

### T6 — se sostiene
- Medido: `totalDebt()` = 6234.5599999999995, `principalPaid()` = 119.94, `startingDebt()` = 6354.499999999999 → `Math.round` = 6354. Progress «$120 paid of $6,354 · 2% of the way» / «$120 pagados de $6,354». Error de coma flotante, arreglo simple (`cents()` antes de redondear). R1-03 nombra el recibo y el aguinaldo, no Progreso: no es duplicado. Baja. Nota lateral: el mismo texto dice «Every colón that lowers your balance» con $ (ya reportado en 03-deudas-plan-T5).

## Cómo llegué aquí
- Supuse que la mejor forma de refutar era buscar si el spec pedía este comportamiento. El spec solo habla de «colones enteros» y trata la moneda como símbolo; no dice qué hacer con centavos en $. Eso no hace buenos los números que no cuadran, así que no me sirvió para refutar, pero sí explica de dónde vienen.
- Lo que más pesé fue correr lo mismo en español: salió idéntico en los seis. No los doy por refutados por eso (el veredicto no tiene esa casilla y el defecto existe), pero hay que decir claro que **no son de la traducción**.
- Bajé T1 porque lo que está mal es una etiqueta, no una cuenta. Puede que Wilmer lo vea más grave porque la tarifa por hora es la idea central; es un juicio, no una medición.
- Dudas: no sé cuánta gente de la beta va a usar $. Si casi nadie, todos bajan de prioridad salvo T4, que pasa aunque los montos sean enteros.
- Sesgos: usé un estado puesto por JS, parecido al del tester, así que comparto sus supuestos sobre los datos; no repetí el recorrido tecleando (el tester sí lo hizo, `t4.py`).
