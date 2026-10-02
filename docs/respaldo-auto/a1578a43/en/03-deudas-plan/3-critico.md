# 03-deudas-plan · Crítico (v7.49, app en inglés)

Scripts, salidas y capturas en `critico/` (`c1.py`…`c4.py`, `c1.json`…`c4.json`, `critico/shots/`). Chromium 1194, `locale en-US`, zona America/Costa_Rica, **reloj fijo 2026-09-30 10:00 (−06:00)** en todo. Entrada siempre por la bienvenida real → English → «Explore with sample data». Anchos 390, 360 y 320, día y noche. Cero errores de consola. No toqué el repo.

## Lo que el tester no miró y probé
1. **Todas las deudas en cero** (las pagué con «Extra money came in» por la interfaz): Debts, «Change my payment», «What if…?» y «Review my plan step by step».
2. **Una deuda en cero y las otras vivas**: «Change my payment» y el asistente completo.
3. **«What if…?» en sus cuatro casos** (extra 1,000–300,000; raise 0–50 %; surprise con y sin ahorro; job).
4. **360 px** día y noche: Debts, 12 hojas (deuda, nueva, I paid, Extra, Change my payment, 4 What if, Snowball, Avalanche, historial) y los 6 pasos del asistente.
5. **Plan muy largo** (hipoteca de ₡60,000,000 al 12 % pagando solo la cuota) y **$ con centavos** en el paso 2.

## Hallazgos nuevos

### 03-deudas-plan-C1 · media · CONFIRMADO: con todas las deudas en cero, «Review my plan step by step» te hace llenar 3 pasos y termina en un callejón sin botón para seguir
- **Dónde:** Debts → «Review my plan step by step». `app/index.html:1669` (`wz_nothing` en el paso ≥4, solo con `back`) y `wizNext` paso 3 (`wizLive()<=1` → paso 5).
- **Repro (c2.py, c4.py):** datos de ejemplo → Today → «Extra money came in» por el saldo completo de cada deuda (620,000 / 6,400,000 / 9,200,000) → Debts → «Review my plan step by step» → Start → «That's all of them» → Next → Next.
- **Evidencia:**
  - Paso 1: «Already written down: Tarjeta BAC · ₡0 / Préstamo Popular · ₡0 / Carro · ₡0».
  - Paso 2: «Your debt asks for ₡0 a month. That is already in your plan. How much more can you pay each month, on top of that ₡0?» y abajo «With that you pay less interest, though you finish around the same date.» (en singular, «Your debt», con tres deudas en la lista).
  - Paso 5: título «This is how you start» y la caja «Your debts are already at zero: there is no plan to build.». El único botón es «‹ Back» (`c4.json`: `light_btns: ["‹ Back"]`, igual de noche). La barra de pestañas está oculta (`display:none`) y el logo no hace nada con el asistente abierto (`case 'home': if(onb()||wiz)break`). **Recargar deja el mismo callejón** (paso 5 guardado en el borrador). Para salir hay que tocar «Back» 4 veces. Lo que escribiste en el paso 3 se pierde.
  - Captura: `critico/shots/c2-all0-s5.png`, `critico/shots/c4-light-320-deadend.png`, `c4-dark-320-deadend.png`.
- **Por qué importa:** quien acaba de pagar todo es justo quien toca «Review my plan». La app lo lleva por 3 preguntas sin sentido («on top of that ₡0?») y lo deja sin salida clara, con un título que promete un plan.
- **Arreglo propuesto:** sin deudas con saldo, que «Review my plan step by step» no salga en Debts (o que el paso 0 lo diga y ofrezca volver), y que el paso final sin plan tenga un botón para volver a Debts. Cambia comportamiento y texto: lo decide Wilmer.

### 03-deudas-plan-C2 · baja · CONFIRMADO: Debts con todo pagado sigue hablando de un plan: «₡520,000 more than the minimums. That difference goes to one debt at a time.»
- **Dónde:** Debts, tarjeta «Your plan» y lista «Your debts»; hoja «Change my payment» (`shBudget`, `index.html:1809`).
- **Repro:** el mismo estado de C1 → Debts.
- **Evidencia (`c2.json`, `all0_debts`, captura `critico/shots/c2-all0-debts.png`):**
  - «YOU OWE IN TOTAL ₡0 · Across 3 debts. That is 0 hours of your work.»
  - «YOUR PLAN ₡520,000 a month, to your debts. You pay ₡520,000 a month, ₡520,000 more than the minimums. That difference goes to one debt at a time.»
  - Siguen «Attack order», «Smallest first / Most expensive first» y los tres botones. Las deudas pagadas siguen con «min. ₡55,500 · 36% · day 5 · ₡0 · 0 h».
  - «Change my payment»: «Across all your debts you have to pay ₡0. How much more can you pay each month, on top? … It includes ₡435,500 in minimums of debts that are now at zero. If you lower it, you finish later.» Ya no hay nada que terminar.
  - No hay ninguna celebración ni ningún «¿y ahora qué?» (por ejemplo, pasar esa plata al ahorro). Es lo mismo que vio 02-hoy-C2 en Today, pero en Debts y en la hoja del pago. Allá no se reportó.
- **Arreglo propuesto:** sin deudas con saldo, la tarjeta «Your plan» cambia a un estado final (deudas pagadas, qué hacer con los ₡520,000) y se esconden el orden de ataque y «Change my payment». Texto y diseño nuevos: lo decide Wilmer.

### 03-deudas-plan-C3 · baja · CONFIRMADO: «What if…?» con todo pagado: «That money goes to —. You save ₡0 in interest (0 hours).»
- **Dónde:** `shWhatIf('extra')`, `index.html:1836` (`name: tg ? … : '—'`).
- **Repro:** el estado de C1 → Debts → «What if…?» (se abre en «If extra money comes in» con 300,000).
- **Evidencia (`c2.json`, `all0_whatif.extra`):** «That money goes to —. You save ₡0 in interest (0 hours). The month you finish everything stays the same.» En el mismo estado, «raise» dice «you finish 0 months sooner» (eso ya es 05-progreso-T6, no lo cuento otra vez).
- **Arreglo propuesto:** sin deudas con saldo, los casos «extra» y «raise» dicen que ya no hay deudas y sugieren el ahorro, o solo se ofrecen «surprise» y «job». Texto nuevo: lo decide Wilmer.

### 03-deudas-plan-C4 · baja · PLAUSIBLE: planes largos se dicen en meses: «Mortgage reaches zero in about 279 months.»
- **Dónde:** Debts `plan_one`/`plan_snow` y el paso 5 (`monthsLabel`).
- **Repro (c3.py):** una hipoteca de ₡60,000,000 al 12 % con cuota de ₡640,000 (estado puesto con `page.evaluate`).
- **Evidencia (`c3.json`):** Debts: «Mortgage reaches zero in about 279 months.» Paso 5: «Mortgage reaches zero in 279 months (November 2049).» El paso 5 pone la fecha, pero Debts no.
- **Por qué PLAUSIBLE:** la cuenta está bien. Que «279 months» no se entienda como «23 años» es un juicio sobre el público (sin educación financiera), no lo medí con personas. Hipotecas y préstamos de carro largos son comunes en CR.
- **Arreglo propuesto:** a partir de 24 meses, decir años y meses («about 23 years») o poner la fecha también en Debts. Texto: lo decide Wilmer.

## Ya reportado (lo vi también, no lo cuento)
- «about 1 more months» en surprise → 08-textos-ingles-T4.
- «you finish 0 months sooner» y «Your savings cover ₡0.» → 05-progreso-T6 y T7.
- Valores iniciales de What if (300000/450000) con $ → 09-numeros-fechas (adversario, T sobre `wAmt`).
- $ con centavos: el mínimo $35.50 se ve «$36» y «$1 short» → 09-numeros-fechas-T3 y 04-tu-plata-T4. En mi prueba, con `S.budget=35.5` Debts dice: «You pay $36 a month, but minimums add up to $36. $1 short of covering them.» Es el mismo problema de redondeo, y en esta pantalla se lee peor: los dos números son iguales y aun así «falta $1».
- Un solo aviso cuando un pago trae dos logros → 05-progreso-T8 (vi «New achievement: Two months on time» después de pagar todo con extras).

## Revisado sin defecto
- **360 px, día y noche:** Debts, 12 hojas y los 6 pasos del asistente, sin nada fuera de pantalla (`c3.json`, `sweep360` vacío salvo la lista de Debts, también vacía).
- **Una deuda en cero:** «Change my payment» explica «It includes the ₡55,500 minimum of Tarjeta BAC, which is now at zero. If you lower it, you finish later.» El asistente conserva lo de más (₡140,000 = 520,000 − 380,000); el paso 5 cuadra (380,000 + 140,000 = 520,000) y la lista del mes suma 520,000.
- **What if extra:** de 1,000 a 100,000, «stays the same» con ahorro de intereses creciente; con 150,000 o más, «1 month sooner». Coherente.
- **Raise:** 1 % → 1 mes; 10 % → 6; 50 % → 19. El plural «1 month» está bien.
- **Surprise con ahorro:** «Your savings cover it completely. You keep ₡1,350,000 (1.6 months of essentials)».

## Qué debió probar el tester y no probó
Todo pagado (el final feliz del producto), una deuda en cero en el asistente, los cuatro casos de What if, 360 px y planes largos. Tampoco probó el asistente con una sola deuda en $ con centavos, ni qué pasa con el logo dentro del asistente.

## Cómo llegué aquí
- **Supuse** que el borde más importante de un área de deudas es el final: cuando ya no hay deudas. Nadie lo había recorrido en Debts ni en el asistente, así que lo llevé ahí por la interfaz (tres «Extra money came in»), no poniendo el estado a mano.
- **Pesé más** C1 porque deja a la persona en una pantalla sin salida clara y sobrevive a recargar. C2 y C3 son textos que no calzan: bajan a baja.
- **Dudas:** C1 podría verse como menor, porque «Back» existe. Lo dejo en media por los 4 toques, porque recargar no lo arregla y porque el logo tampoco saca. C4 es opinión sobre el público. El estado largo y el de $ los puse con `page.evaluate`.
- **Sesgos:** leí el código antes de probar (`wizNext`, `renderWiz`, `shWhatIf`, `shBudget`) y eso me dirigió a los bordes. Antes de escribir busqué duplicados en `revision/R*.md` y en los informes de las otras áreas en inglés; lo repetido lo moví a «Ya reportado». Mi inglés es de hablante no nativo.
