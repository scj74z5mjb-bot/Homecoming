# F2 · Cómo diseñan el presupuesto las apps top (2025–2026)

Fecha: 2026-10-08. Autor: investigador F2. Para el redactor de la síntesis.

Marcas: [V] fuente primaria leída · [V*] leída con herramienta que resume · [R] solo el resumen del buscador · [I] inferencia mía · [NV] no verificado. **NUEVO** = no estaba en `D3-europa-internacional.md`, `vanguardia/`, `SINTESIS-R2.md`, `2026-09-28/6-apps-y-precios.md` ni `2026-09-29/presupuesto-donde-1-otras-apps.md`.

**De dónde sale casi todo.** Los centros de ayuda de 11 de las 13 apps dan 403 en el CONNECT del proxy (lista al final). Lo que sí abrió:
- las **fichas de la App Store de EE. UU.**, bajadas con curl hoy: texto, compras dentro de la app con precio, notas de versión con fecha y capturas [V];
- el **centro de ayuda y la página de novedades de YNAB** [V];
- 15 capturas de venta guardadas y miradas una por una [V captura].

Lo de los centros de ayuda de Monarch, Copilot, Rocket, Simplifi, Goodbudget y EveryDollar es [R]: lo resume el buscador.

**Ojo con las capturas.** Son capturas de venta, con datos de ejemplo. No muestran pantallas vacías, errores ni movimiento. La de Wallet trae un iPhone X con la hora 11:13: es vieja, de 2018 o 2019 [I].

---

## 0. Catálogo de patrones de presupuesto, de lo más simple a lo más completo (el objetivo)

### Takeaway
Hay 12 patrones. Van de **una sola cifra que se calcula sola** («lo que te queda») a **base cero con categorías y reglas de arrastre** (YNAB). En las fichas de 2025–2026, Rocket, Cleo, PocketGuard y Simplifi ponen arriba la cifra simple y dejan las categorías como segundo nivel [V capturas]. Casi todas cobran por conectar el banco. Ninguna de las 13 funciona sin banco **y** sin anotar a mano: Homecoming tiene que elegir cuál de las dos cosas le pide a la persona.

### Cited Findings

**P1. Una cifra: «lo que te queda» (o «seguro para gastar»).** NUEVO en detalle; ya se había nombrado PocketGuard y Simplifi [R] en `presupuesto-donde-1`.
- **Cómo se ve.**
  - PocketGuard: «Leftover» arriba y «$2,965» enorme. Debajo, el ingreso estimado con barra («4 more paychecks this month») y la lista «Regular payments» con fecha y monto — [V captura `f2-pocketguard-leftover.jpg`](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).
  - Quicken Simplifi: «$1,415 · Left this month» con una dona. Debajo, cinco filas que dan la cuenta: Income +$4,000, Bills −$1,385, Planned Spend −$600, Other Spend −$400, Savings Goals −$200 — [V captura `f2-simplifi-left.jpg`](https://apps.apple.com/us/app/quicken-budget-track-money/id1449777194). Las cinco filas suman exacto: 4,000 − 1,385 − 600 − 400 − 200 = 1,415 [I cuenta mía].
  - Cleo: un medio anillo con «Left to spend $753.72» y la pastilla verde «On track». Debajo, «Money in +$2500.00» y «Money out −$1746.28» — [V captura `f2-cleo-plan.jpg`](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646). Ojo: 2500 − 1746.28 = 753.72; es entrada menos salida, igual que «Tu mes».
- **Cómo lo dicen.**
  - PocketGuard: «Safe-to-spend amount after bills, goals, and essentials» — [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).
  - Simplifi: «See what's available to spend and save, updated in real time as transactions come in» — [V ficha](https://apps.apple.com/us/app/quicken-budget-track-money/id1449777194).
- **Qué hace la persona.** Conecta el banco; la app detecta ingresos y pagos fijos y los confirma [R, `presupuesto-donde-1`]. Después, nada: la cifra baja sola con cada compra.
- **Quién lo hace parecido en Homecoming.** «Tu mes» (lo que te llega − lo que sale = lo que te queda) es este patrón, sin banco [I].

**P2. La cifra partida por día o por semana.** NUEVO.
- Rocket Money: rótulo «Spending», «$623 left to spend» y, en una pastilla verde arriba a la derecha, «$48/day for 13d». Barra de avance y «$762 spent · $1,385 budgeted» — [V captura `f2-rocket-presupuesto.jpg`](https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675).
- Cleo: «Budget · Aug 1 – Aug 31 · $200.00 · Left of $600 · 12 days to go · $16.67 per day» — [V captura `f2-cleo-presupuesto.jpg`](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646).
- Emma: anillo con «$1,000 left of $2,182.10», «Rolling active» y la fila «Daily allowance $192.78 · Until 29 Nov». El titular de la captura dice «Payday to payday budgeting, merchant budgets, past and rolling budgets» — [V captura `f2-emma-presupuesto.jpg`](https://apps.apple.com/us/app/emma-budget-planner-tracker/id1270062373).
- Spendee: «Keep spending. You can spend 25,20 € each day for the rest of the period» — [V captura `f2-spendee-presupuesto.jpg`](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140).
- La cuenta que usan: lo que queda ÷ días que faltan (Toshl lo explica así; en Monzo la gente lo pide) — [R](https://community.monzo.com/t/left-to-spend-daily-budget/133261).
- Homecoming ya muestra «por semana» en Tu plata [V `SINTESIS-R2.md`]. Ojo: allí 6 personas simuladas no lograron cuadrar «unos ₡4,000 por semana» con lo que quedaba [V `SINTESIS-R2.md`, etiqueta «cuadre»].

**P3. Una barra del total con una marca de «hoy» (el ritmo).** NUEVO.
- Spendee: «308 € spent out of 560 €», una línea del gasto contra una línea punteada ideal, y una barra «55 %» con una marca «Today». Debajo, el período anterior: «Spent 616 € (110%)» con barra roja — [V captura `f2-spendee-presupuesto.jpg`](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140).
- PocketGuard «Spending Pace»: «analyzes your spending habits to predict whether you'll stay on budget before the month ends» — [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).

**P4. Fijos + una sola bolsa flexible («Flex»).**
- Monarch ofrece «two ways to budget - Flex Budgeting or Category Budgeting» — [V ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842). Flex viene por defecto y junta en una bolsa lo variable; lo fijo y lo que no es mensual van aparte — [R, ayuda de Monarch](https://help.monarch.com/hc/en-us/articles/4411119762196-Rollover-Budgets). Ya estaba [R] en `presupuesto-donde-1`.
- Simplifi hace lo mismo con otros nombres: Bills, Planned Spend y Other Spend [V captura].

**P5. Los pagos fijos con estado: pagado o por pagar.** NUEVO como patrón de presupuesto.
- Rocket: cajita «Bills & Utilities · $290 left to pay · $1,647 paid», al lado de «Earnings · $1,938 to earn · $3,872 earned» — [V captura `f2-rocket-presupuesto.jpg`](https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675). Son dos cajitas 2 × 2, como las de Hoy en Homecoming [I].
- Cleo: puntos «Spent $340 · Due $30 · Savings $30» y «Upcoming bills · No more bills this week» — [V captura `f2-cleo-presupuesto.jpg`](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646).
- PocketGuard: «Regular payments $1,215» con fecha a la izquierda (MAR 01, MAR 10) y etiqueta «BILL» o «BUDGET» — [V captura](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).
- Monarch: «subscriptions and bills tracked in one easy calendar or list view» y «statement balances and minimum payment due» de tarjetas y préstamos — [V ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842).
- En Homecoming esto es «Cuando te pagan, en este orden» con ✓ [I].

**P6. Categorías con una barra por fila y la palabra de estado.**
- Wallet: «Weekly», «Monthly» y «Yearly» en tarjetas. Cada fila: nombre, barra y «Remains 105 / 650 EUR». La que se pasó: barra **roja llena** y «Overspend 55 / 500 EUR» en rojo — [V captura `f2-wallet-presupuestos.jpg`, vieja](https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659).
- Copilot: «$629 under total budget», cambio entre «Amount» y «Percentage», y por categoría una flecha con monto (↑ $12, ↓ $29). Cada categoría lleva emoji y color propio — [V captura `f2-copilot-presupuestos.jpg`](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651).
- Monarch: «June Budget», franja verde «Left to budget $4,640», y tres bloques con barra: Income «$4,200 spent · $4,210 remaining», Expenses «$3,371 spent · $399 remaining», Goals «$2,000 contributed · −$1 remaining» — [V captura `f2-monarch-presupuesto.jpg`](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842).
- EveryDollar: tres pestañas arriba, «Planned · Spent · Remaining». Las filas llevan una línea verde que se llena — [V captura `f2-everydollar-plan.jpg`](https://apps.apple.com/us/app/everydollar-budget-management/id942571931).
- Ya estaba: YNAB con barra y palabra («Funded», «Fully Spent») [V `vanguardia`].

**P7. Sobres que se llenan (Goodbudget).**
- «Free Forever version includes 10 regular envelopes & 10 annual envelopes» — [V ficha](https://apps.apple.com/us/app/goodbudget-budget-planner/id471112395). Ya estaba en `6-apps-y-precios`.
- Pantalla: lista por grupos (Food, Fun, Bills, Car, Giving). Cada sobre lleva saldo grande, presupuesto chico debajo, barra verde y una rayita vertical. El sobre que se pasó tiene **saldo negativo (−12.45) y barra roja** — [V captura `f2-goodbudget-sobres.jpg`](https://apps.apple.com/us/app/goodbudget-budget-planner/id471112395).
- NUEVO, el arrastre: cada llenado es «Add» (suma a lo que sobró: $50 con $5 de sobra empieza en $55) o «Set» (vuelve a $50). Si te pasaste: con «Add», $200 − $250 deja el mes siguiente en $150; con «Set», vuelve a $200 y el faltante sale de «Unallocated» — [R, foro de Goodbudget](https://forums.goodbudget.com/t/add-vs-set/642), [R](https://forums.goodbudget.com/t/negative-money/1356).

**P8. Base cero: cada colón con un trabajo (YNAB, EveryDollar).**
- YNAB: la meta es «Ready to Assign» en $0. Ya estaba [P] en `6-apps-y-precios`; aquí, verificado y con el arrastre (NUEVO):
  - Lo positivo que sobra en una categoría se queda ahí el mes siguiente.
  - Lo gastado de más **en efectivo** sale en rojo y se resta de «Ready to Assign» del mes nuevo.
  - Lo gastado de más **con tarjeta** sale en amarillo y pasa a ser deuda de la tarjeta.
  - Lo asignado vuelve a $0 cada mes.
  - Fuente: [V, ayuda de YNAB, actualizada 2026-09-08](https://support.ynab.com/en_us/when-the-month-rolls-over-a-guide-rkyyd6qC9).
  - Si asignás más de lo que tenés: barra roja «You assigned more than you have» — [R](https://support.ynab.com/en_us/when-ready-to-assign-is-negative-an-overview-HylZA0zCc).
- EveryDollar: cuando lo que falta por asignar llega a cero, sale «✓ It's an EveryDollar budget!» — [V captura `f2-everydollar-plan.jpg`](https://apps.apple.com/us/app/everydollar-budget-management/id942571931).
- YNAB, NUEVO: **«Plan Reset»** (16 sept 2026). Devuelve todo a «Ready to Assign» para volver a contestar «What's it for?» categoría por categoría. No se guarda hasta que decidís y se puede deshacer — [V, novedades de YNAB](https://www.ynab.com/whats-new).

**P9. Por día de pago (quincena).**
- EveryDollar: «Track spending, when you get paid & due dates with paycheck planning», en la lista de lo de pago — [V ficha](https://apps.apple.com/us/app/everydollar-budget-management/id942571931). Con «Safe to Spend» encendido, lo que queda se acomoda al plan por quincena — [R, ayuda de EveryDollar](https://everydollar.help.ramseysolutions.com/hc/en-us/articles/25152824750093-How-to-Reset-Paycheck-Planning).
- Emma: «Payday to payday budgeting» — [V captura](https://apps.apple.com/us/app/emma-budget-planner-tracker/id1270062373).
- Rocket: su ayuda tiene un artículo «Payday View» — [R](https://help.rocketmoney.com/en/collections/18429353-budgeting-with-rocket-money).
- EveryDollar captura 2: el ingreso son filas «Paycheck 1 $2,782.90 · Paycheck 2 $2,782.90 · Side Hustle $525.00» — [V captura](https://apps.apple.com/us/app/everydollar-budget-management/id942571931). Así se ve una quincena sin decir «quincena» [I].

**P10. Elegí tu método.** NUEVO.
- PocketGuard: «Choose your budgeting method: Zero-based budgeting, Envelope budgeting, 50/30/20 budget rule, Build your own custom budgeting system». Y aclara: «PocketGuard is a category budgeting but the app lets you budget your way» — [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).
- Es la única de las 13 que nombra 50/30/20 en su ficha [V, revisé las 12 fichas con texto].

**P11. Un asistente que conversa o arma por vos.** Ver la pregunta 6.

**P12. El mismo presupuesto en pareja o en casa.** Ver la pregunta 6.

**Cuánto pide cada patrón: toques y texto.** No pude contar toques en ninguna app (no hay acceso sin cuenta ni banco). Lo que sigue es [I], salvo el conteo de palabras en las capturas [I conteo].

| Patrón | Para armarlo | Cada día | Palabras en la pantalla principal (captura) |
|---|---|---|---|
| P1 una cifra | Con banco: confirmar ingresos y fijos (la app los detecta). Sin banco: ingreso + fijos, unos 3–6 campos | 0 toques con banco; anotar cada gasto sin banco | PocketGuard: 1 palabra + 1 cifra arriba; Simplifi: 3 palabras + 1 cifra arriba y 5 filas |
| P2 por día | Nada extra: sale de P1 | 0 | Rocket: ~30 palabras y 10 cifras en la tarjeta y las dos cajitas |
| P3 ritmo | Nada extra | 0 | Spendee: ~25 palabras |
| P4 Flex | Fijos + un monto para lo variable | Igual que P1 | — |
| P5 pagos con estado | Cada pago fijo: nombre, monto, día | 1 toque por pago (✓) sin banco | Cleo: ~25 palabras |
| P6 categorías | 1 monto por categoría; 10–20 categorías es común (Goodbudget gratis: 10 + 10) | Anotar gasto: monto, categoría, guardar (3–4 toques sin banco) | Wallet: ~25 palabras; Monarch: ~35 |
| P7 sobres | 1 monto por sobre y elegir «Add» o «Set» | Igual que P6 + mover plata entre sobres | Goodbudget: ~30 palabras y ~30 cifras |
| P8 base cero | Asignar todo el ingreso hasta $0; la guía de YNAB pide 20–30 min [R `presupuesto-donde-1`] | Asignar cada ingreso; cubrir lo que se pasó | — |
| P9 por quincena | Fechas de pago | Igual que P6 | — |
| P10 método | 1 elección + los montos del método | Igual que P6 | — |

**Qué es gratis y qué es de pago.** Precios de la lista de compras de la App Store de EE. UU., leída hoy [V]. Ojo: la tienda también muestra planes viejos que siguen vivos para clientes antiguos. Por eso hay varios precios por app.

| App | Compras listadas (USD) | Gratis | Detrás del pago |
|---|---|---|---|
| YNAB | $14.99 · $109.00 | Nada después de 30 días («Free for 30 Days») [V] | Todo [V] |
| Monarch | $14.99 mes · $99.99 año · **«Yearly Plus» $199.99** (NUEVO) | 7 días de prueba [V] | Todo. Pareja «at no extra cost» [V] |
| Copilot | $13.00 · $95.00 | 1 mes de prueba [V] | Todo [V] |
| Rocket Money | «Premium» $2.99 a $9.99 (6 precios) | Presupuesto básico: «Start budgeting for free» [V]; más de 2 presupuestos, de pago [R `presupuesto-donde-1`] | Más presupuestos, banco completo, negociar facturas [R] |
| Quicken Simplifi | $9.99 mes · $84.99 año · «Business & Personal» $7.99 / $109.99 | [NV] | [NV]; la ficha ya se llama «Quicken: Budget & Track Money» (NUEVO) [V] |
| PocketGuard | $12.99 mes · $74.99 año · **«Weekly offer with 7 day trial» $2.99** · viejos $4.99, $7.99, $34.99 | 7 días de prueba [V] | Todo («PocketGuard Plus») [V] |
| Goodbudget | Plus $5.99–7.99 · Premium $9.99 · año $49.99–79.99 | 10 + 10 sobres, sin anuncios [V] | Sobres ilimitados, banco, más aparatos [V `6-apps-y-precios`] |
| EveryDollar | Plus $7.99 / $12.99 · Premium $12.99–17.99 mes, $79.99 año · Ramsey+ $59.99 (3 meses), $129.99 (año) | Presupuesto mensual, categorías ilimitadas, compartir en casa, dividir movimientos, fechas de vencimiento [V] | Movimientos del banco, informe, **plan por día de pago** [V] |
| Emma | Plus $4.99 / $41.99 · Pro $9.99 / $83.99 · Ultimate $14.99 | «Set budgets», informes semanales [V] | Categorías propias, dividir, «Spaces», «True Balance» [V] |
| Cleo | La ficha no lista compras [V] | Chat y presupuesto [R] | «Debt reset requires a paid subscription»; Grow, Plus y Credit Builder [V] |
| Spendee | Plus $3.99 / $27.99 · Premium $5.99, $6.99 trimestre, $35.99 · de por vida $44.99 y $59.99 | 1 billetera, 1 presupuesto [R `6-apps-y-precios`] | Banco (Premium), presupuestos ilimitados (Plus) [R] |
| Wallet | $5.99 a $29.99 · de por vida $49.99 · 3 años $49.99 | 1 billetera [R] | Banco, «Flexible Budgeting» [V] |
| Lunch Money | Sin ficha encontrada; es sobre todo web [R] | [NV] | Pagá lo que querás, $40–150 al año [R, fuente que compite] |

Cambios desde el 28 de setiembre (`6-apps-y-precios`), NUEVO:
- Wallet: «Lifetime Premium» pasó de $29.99 a $49.99 (los dos siguen listados) [V].
- Spendee: aparece un segundo «Lifetime Premium» a $59.99 [V].
- Monarch: aparece «Yearly Plus» a $199.99 [V]. Un tercero dice que Monarch subió el precio el 3 de mayo de 2026 — [R, CostBench](https://costbench.com/changelog/monarch-money-price-increase-2026-05/); la ficha sigue mostrando $14.99 y $99.99 [V]. No calza: queda [NV].

### Inferences
- **La escalera que más se repite** es P1 → P2 → P5 → P6 [I]. Rocket, Cleo, PocketGuard y Simplifi ponen arriba una cifra (P1), al lado la cifra por día (P2), después los pagos fijos (P5) y al final las categorías (P6).
- **Homecoming ya tiene P1, P2 y P5 sin banco**: «Tu mes», «por semana» y «Cuando te pagan, en este orden». Le faltan P3 (el ritmo) y P6 (categorías) [I].
- **Un nivel simple y un PRO aparte calza con lo que hacen** Monarch (Flex por defecto, categorías como opción) y PocketGuard (método elegible) [I]. El PRO sería P6 o P7. P8 (base cero) es lo que más enseñanza pide; no lo recomendaría para este público [I, con `2-metodos-de-presupuesto`].
- **Sin banco, todo lo de la columna «cada día» cuesta toques.** En las apps grandes, la cifra se mueve sola porque llega lo del banco. En Homecoming solo se mueve si la persona anota [I]. Por eso P1 sin anotar gastos (lo planeado, no lo gastado) es lo que hoy hace «Tu mes». Ya se vio que 26 de 36 personas simuladas lo notan: «esto es lo que planeé, no lo que gasté» [V `SINTESIS-R2.md`].
- **Ninguna de las 13 regala el plan por quincena.** EveryDollar lo cobra; Emma lo pone en su lista de funciones, sin decir el plan [V]. En Costa Rica se cobra por quincena: ahí Homecoming puede diferenciarse si lo da gratis [I].

### Gaps
- No pude contar toques reales en ninguna app: sin cuenta ni banco no se puede pasar del inicio. La tabla de toques es estimación [I].
- No pude leer la ayuda de Monarch Flex completa (host bloqueado). Los nombres exactos de los tres grupos (fijos, no mensuales, flex) salen del buscador [R].
- No sé qué es gratis en Quicken Simplifi hoy ni si queda gratis algo en Rocket Money más allá de «free budgeting features» [NV].
- Lunch Money: sin ficha en la App Store encontrada y su sitio, bloqueado. Todo es [R] de una página que vende otra cosa.

### Imágenes de referencia (f2-*.jpg)
Carpeta: `docs/investigacion/2026-10-08/presupuesto-rediseno/imagenes/`. JPG de 460 px de ancho, recortadas a la parte del teléfono, de 32 a 62 KB. Son capturas de venta de cada empresa, bajadas hoy (2026-10-08) de `is1-ssl.mzstatic.com` desde la ficha de la App Store de EE. UU. Solo referencia interna: **nunca van a la app**. Las miré todas con Read.

| Archivo | Qué muestra | Autor | URL de la ficha | Fecha |
|---|---|---|---|---|
| `f2-rocket-presupuesto.jpg` | «$623 left to spend», «$48/day for 13d», barra, cajitas «Bills & Utilities $290 left to pay» y «Earnings $1,938 to earn», «Category budgets» | Rocket Money | https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675 | Captura con «September 2025» |
| `f2-cleo-plan.jpg` | Medio anillo «Left to spend $753.72 · On track», «Money in / Money out» | Cleo AI | https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646 | Sin fecha visible |
| `f2-cleo-presupuesto.jpg` | «$200.00 Left of $600», «12 days to go», «$16.67 per day», Spent/Due/Savings, «Upcoming bills» | Cleo AI | misma | Sin fecha visible (nombre de archivo con «JulyGTM») |
| `f2-cleo-deuda.jpg` | «Your new estimated debt-free date · May 2028», tiempo ahorrado, intereses evitados, «Paydown strategy: Smallest amount first» | Cleo AI | misma | Sin fecha visible |
| `f2-pocketguard-leftover.jpg` | «Leftover $2,965» enorme, ingreso estimado con barra, «Regular payments» con fecha | PocketGuard | https://apps.apple.com/us/app/pocketguard-budget-app/id949414211 | Sin fecha visible |
| `f2-simplifi-left.jpg` | «$1,415 Left this month», dona, 5 filas que dan la cuenta | Quicken | https://apps.apple.com/us/app/quicken-budget-track-money/id1449777194 | Sin fecha visible |
| `f2-copilot-presupuestos.jpg` | «September in review», «$629 under total budget», Amount/Percentage, flechas por categoría | Copilot Money | https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651 | Sin fecha visible |
| `f2-everydollar-plan.jpg` | Planned/Spent/Remaining, «It's an EveryDollar budget!», Paycheck 1 y 2, categorías con línea verde | Ramsey Solutions | https://apps.apple.com/us/app/everydollar-budget-management/id942571931 | Archivo con «260420» (abr. 2026) |
| `f2-everydollar-categoria.jpg` | Movimientos como burbujas («Sept. 22 −$30.00 Trader Joe's») que se arrastran a una categoría | Ramsey Solutions | misma | Abr. 2026 |
| `f2-everydollar-margen.jpg` | «You can free up $3,015 of extra margin in 30 days!» (Margin Finder) | Ramsey Solutions | misma | Abr. 2026 |
| `f2-emma-presupuesto.jpg` | Anillo «$1,000 left of $2,182.10», «Rolling active», «Daily allowance $192.78 until 29 Nov» | Emma | https://apps.apple.com/us/app/emma-budget-planner-tracker/id1270062373 | Sin fecha visible |
| `f2-goodbudget-sobres.jpg` | Sobres por grupo con saldo, barra verde y uno en rojo (−12.45) | Goodbudget | https://apps.apple.com/us/app/goodbudget-budget-planner/id471112395 | Sin fecha visible |
| `f2-monarch-presupuesto.jpg` | «June Budget», «Left to budget $4,640», Income/Expenses/Goals con barra y «remaining» | Monarch | https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842 | Sin fecha visible |
| `f2-spendee-presupuesto.jpg` | «308 € spent out of 560 €», línea contra ideal, barra 55 % con «Today», «You can spend 25,20 € each day», período anterior al 110 % en rojo | Spendee | https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140 | Datos de 2020 en la captura |
| `f2-wallet-presupuestos.jpg` | Semanal, mensual y anual; «Remains 105 / 650 EUR»; «Overspend 55 / 500 EUR» con barra roja | BudgetBakers | https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659 | Vieja: iPhone X (2018–2019) [I] |

### Fuentes evaluadas
| Fuente | Quién escribe y qué vende | Fecha | Peso |
|---|---|---|---|
| Fichas de la App Store de EE. UU. (12 apps) | Cada empresa; vende su app. Texto, precios y capturas son venta | Leídas 2026-10-08; notas de versión de sept.–oct. 2026 | Alta para precios y lo que dicen que hacen; baja para cómo se usa |
| Capturas de venta en `is1-ssl.mzstatic.com` | Cada empresa; datos de ejemplo | Varias sin fecha; Wallet vieja | Media: muestran el diseño que quieren mostrar |
| support.ynab.com y ynab.com/whats-new | YNAB; vende suscripción | Ayuda actualizada 2026-09-08; novedades hasta 2026-10-07 | Alta para cómo funciona YNAB |
| Ayudas de Monarch, Copilot, Rocket, Simplifi, EveryDollar; foro de Goodbudget | Cada empresa | Sin fecha visible | Media-baja: solo el resumen del buscador [R] |
| 9to5Mac (finalistas App Store Awards 2025) | Prensa de Apple; vive de anuncios | 19 nov. 2025 | Media [R] |
| primetel.com.cy y otros agregadores | Copian comunicados | 2025 | Baja: uno dijo que LADDER era de finanzas; es de ejercicio [R] |
| getfinny.app (Live Activities, widgets) | Una app de presupuesto que vende la suya | 2026 | Baja: es venta [R] |
| CostBench, Gerald, fincomparelab | Comparadores; Gerald vende adelantos de efectivo | 2026 | Baja [R] |
| NerdWallet | No lo abrí (bloqueado). Vive de comisiones por recomendar productos | — | Solo aparece citado dentro de la ficha de PocketGuard |

### Hosts bloqueados (403 en el CONNECT, probados con curl hoy)
`help.monarch.com`, `www.monarch.com`, `www.monarchmoney.com`, `help.copilot.money`, `www.copilot.money`, `help.rocketmoney.com`, `www.rocketmoney.com`, `simplifi.quicken.com`, `support.simplifi.quicken.com`, `pocketguard.com`, `help.pocketguard.com`, `goodbudget.com`, `www.everydollar.com`, `www.ramseysolutions.com`, `emma-app.com`, `help.emma-app.com`, `web.meetcleo.com`, `lunchmoney.app`, `support.lunchmoney.app`, `www.spendee.com`, `support.budgetbakers.com`, `www.nerdwallet.com`, `www.theverge.com`, `www.nytimes.com`, `www.webbyawards.com`, `www.engadget.com`. Además, WebFetch no resuelve `help.monarch.com` (ENOTFOUND).

Abren: `apps.apple.com`, `is1-ssl.mzstatic.com` (las imágenes; la raíz da 403), `support.ynab.com`, `www.ynab.com`, `developer.apple.com`, `play.google.com`, `techcrunch.com`, `budgetbakers.com` (302), `mobbin.com` (200 en la raíz; no probé si pide cuenta).

---

## 1. Cómo arman el presupuesto las 13 apps (método, período, qué pasa con lo que sobra o falta)

### Takeaway
Hay tres familias: **cifra que se calcula sola** (PocketGuard, Simplifi, Rocket, Cleo), **categorías con barra** (Copilot, Monarch, Emma, Spendee, Wallet, EveryDollar) y **sobres o base cero** (Goodbudget, YNAB, EveryDollar). Casi todas van por mes; Wallet y Emma dejan elegir semana; EveryDollar cobra el plan por día de pago. El arrastre de lo que sobra casi siempre es **opcional y por categoría**; YNAB y Goodbudget lo traen por diseño.

### Cited Findings

| App | Método | Período | Lo que sobra | Lo que falta (te pasaste) | Fuente |
|---|---|---|---|---|---|
| YNAB | Base cero: «Ready to Assign» a $0 | Mes; podés ir un mes adelante | Se queda en la categoría | Efectivo: se resta del mes nuevo (rojo). Tarjeta: pasa a deuda de la tarjeta (amarillo) | [V](https://support.ynab.com/en_us/when-the-month-rolls-over-a-guide-rkyyd6qC9) |
| Monarch | Flex (por defecto) o por categorías | Mes | Arrastre opcional por categoría y para toda la bolsa Flex; ícono de ciclo junto a «Remaining» | Igual, por el mismo arrastre | [V ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842) · [R ayuda](https://help.monarch.com/hc/en-us/articles/4411119762196-Rollover-Budgets) |
| Copilot | Categorías; presupuesto inicial sacado de lo que ya gastaste | Mes | Arrastre opcional desde un mes que elegís; se puede apagar por categoría | Lo gastado de más pasa al mes siguiente (ej.: abril a mayo) | [R](https://help.copilot.money/en/articles/3790828-budget-rollovers) |
| Rocket Money | Categorías + «left to spend»; empieza preguntando el ingreso mensual | Mes | [NV] | [NV] | [V ficha](https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675) · [R](https://help.rocketmoney.com/en/articles/2649810-creating-a-budget) |
| Quicken Simplifi | «Spending plan»: ingreso − fijos − planeado − metas = disponible | Mes | Arrastre opcional por serie de «Planned Spending»; lo que no gastaste cuenta como meta para que «Available» no cambie | Sí cuenta en los totales | [V ficha](https://apps.apple.com/us/app/quicken-budget-track-money/id1449777194) · [R](https://support.simplifi.quicken.com/en/articles/9091749-using-rollover-in-planned-spend-on-the-mobile-app) |
| PocketGuard | Categorías; elegís base cero, sobres, 50/30/20 o propio; «Leftover» | Mes | «Rollover budgets» | «Overspending prevention» | [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211) |
| Goodbudget | Sobres | Mes, y sobres anuales | «Add» lo suma; «Set» lo devuelve a lo presupuestado | Sobre en negativo y rojo; se tapa pasando plata de otro sobre | [V ficha](https://apps.apple.com/us/app/goodbudget-budget-planner/id471112395) · [R foro](https://forums.goodbudget.com/t/add-vs-set/642) |
| EveryDollar | Base cero («give every dollar a job») | Mes; por día de pago si pagás | [NV] | [NV] | [V ficha](https://apps.apple.com/us/app/everydollar-budget-management/id942571931) |
| Emma | Categorías y comercios; «rolling budgets» | Mes, semana o día de pago a día de pago; límite diario | «Rolling active» | [NV] | [V captura](https://apps.apple.com/us/app/emma-budget-planner-tracker/id1270062373) · [R `presupuesto-donde-1`] |
| Cleo | Un presupuesto con «left to spend» y «per day»; «Autopilot» con hoja de ruta | Mes | [NV] | [NV] | [V ficha y capturas](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) |
| Spendee | Presupuestos por categoría y billetera | Período elegible | No pasa al mes siguiente [R `presupuesto-donde-1`] | Período anterior en rojo con «110%» | [V captura](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140) |
| Wallet | Presupuestos «Periodic» (semana, mes, año) o «One-Time» | Semana, mes, año | [NV] | Barra roja llena y «Overspend» | [V captura](https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659) |
| Lunch Money | [NV]: sitio bloqueado | [NV] | En su tablero de pedidos, la gente pide separar el arrastre de lo que sobra y de lo que falta | [NV] | [R](https://feedback.lunchmoney.app/budget/p/separate-rollover-behavior-for-overspent-vs-underspent-categories) |

- YNAB dice una regla que sirve como principio: «Only make changes in the current and future months… don't go back in time» — [V](https://support.ynab.com/en_us/when-the-month-rolls-over-a-guide-rkyyd6qC9). NUEVO.
- Simplifi: en su comunidad, un usuario no logró cuadrar el total de «Planned spending» con las categorías al usar el arrastre; un moderador respondió con la regla, pero no hay fórmula publicada — [R](https://community.simplifimoney.com/discussion/comment/49917/). NUEVO.

### Inferences
- **El arrastre es la parte que más confunde** [I]: YNAB necesita una guía entera para explicarlo, Simplifi tiene usuarios que no cuadran, Goodbudget tiene dos modos con nombres casi iguales («Add» y «Set») y Lunch Money recibe pedidos para separar lo que sobra de lo que falta. Para un nivel simple, lo más seguro es **no arrastrar**: cada mes empieza de nuevo, y lo que sobró se ofrece mandar al ahorro o a una deuda (que Homecoming ya tiene) [I].
- **Semanal contra mensual:** las apps que dan cifra por día (Rocket, Cleo, Emma, Spendee) no cambian el período del presupuesto; dividen lo que queda entre los días que faltan [V capturas · I]. Es lo que Homecoming hace con «por semana».

### Gaps
- Arrastre de Rocket, EveryDollar, Cleo, Emma y Wallet: no lo encontré [NV].
- Si Monarch Flex y Simplifi se pueden usar sin banco: no lo encontré. Sus fichas solo hablan de conectar cuentas [V].

---

## 2. El primer armado: pantallas, preguntas y montos sugeridos

### Takeaway
Las apps con banco **sugieren los montos desde tu historial** (Copilot, Rocket, Emma, Simplifi, Monarch). Las que no dependen del banco arrancan con **pocas preguntas o una plantilla** (YNAB, EveryDollar). Nadie publica cuántas pantallas tiene su bienvenida; los conteos que hay son de terceros.

### Cited Findings
- **Copilot:** «By importing your historic data, Copilot is able to suggest categories, create an initial budget, and identify & track your income». El total no se calcula del ingreso: lo ponés vos. El presupuesto se puede apagar en «Settings > Features» — [R, ayuda de Copilot](https://help.copilot.money/en/articles/5542019-income-vs-budget). NUEVO en detalle.
- **Rocket Money:** el paso 1 pide el ingreso mensual, para estimar cuánto ahorrás al cierre de mes — [R](https://help.rocketmoney.com/en/articles/2649810-creating-a-budget). «Set up your budget in minutes» — [V ficha](https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675).
- **YNAB:** según un tercero, la bienvenida pregunta: «¿Alquilás o tenés casa?», «¿En qué gastás seguido?» (con opciones como comida, teléfono, internet) y «¿Qué metas de ahorro tenés?»; calcula unos 18 pasos — [R, screensdesign.com, estimado](https://screensdesign.com/showcase/ynab). La pregunta central de YNAB: «What does this money need to do before I get paid again?» — [R, guía Day One de YNAB](https://www.ynab.com/day-one-with-ynab-how-to-set-up-your-budget). Plantillas prehechas desde set. 2024 (boda, bebé, casa) — [R](https://www.ynab.com/blog/ynab-templates).
- **EveryDollar:** «Margin Finder» en la ficha, con la captura «You can free up $3,015 of extra margin in 30 days!» — [V captura `f2-everydollar-margen.jpg`](https://apps.apple.com/us/app/everydollar-budget-management/id942571931). Ojo: los $3,015 son cifra de venta de Ramsey [R]. Ya estaba [R] en `presupuesto-donde-1` (cuestionario de 15 min, enero 2026).
- **Emma:** automático (analiza 3 meses y sugiere) o desde cero [R `presupuesto-donde-1`].
- **Simplifi:** detecta ingresos y pagos fijos y te pide confirmar cada uno [R `presupuesto-donde-1`].
- **PocketGuard:** «connects to your bank accounts… calculates leftover» — [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211). La captura 7 de la ficha es «Add bank accounts to simplify budgeting» con logos de bancos [V captura].
- **Wallet:** pide entrar con Facebook o correo («Sign In Via Facebook or Email») — [V ficha](https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659). Ya estaba.

### Inferences
- **Sin banco, la única forma de sugerir montos es preguntar** [I]. Homecoming ya pregunta salario, mínimos y lo básico. La forma más corta de las vistas es la de Rocket: un solo dato primero (el ingreso) y lo demás después.
- **La sugerencia sin historial podría salir de una regla**: 50/30/20 (PocketGuard la ofrece) o los promedios de la ENIGH de Costa Rica (`2-metodos-de-presupuesto`, 3.3) [I]. Ojo: una cifra sugerida que no calza («es mi salario, no mi aguinaldo») baja la confianza; 32 de 36 personas simuladas lo dijeron del aguinaldo prellenado [V `SINTESIS-R2.md`].
- **«¿Para qué es esta plata?»** de YNAB es la misma pregunta que Homecoming podría hacer en un PRO, sin enseñar el método [I].

### Gaps
- Conteo real de pantallas de bienvenida: ninguno abierto. Habría que instalar las apps (Wilmer) y grabar el primer armado. Términos para Wilmer: «YNAB onboarding», «Monarch setup flex», «Rocket Money create budget».
- Cómo sugieren montos Monarch y Emma en detalle: hosts bloqueados [NV].

---

## 3. La pantalla diaria del presupuesto

### Takeaway
La cifra grande es **lo que queda** (no lo gastado) en 7 de las 10 pantallas vistas que tienen una cifra grande (PocketGuard, Simplifi, Rocket, Cleo, Emma, Copilot y cada sobre de Goodbudget); Spendee pone lo gastado, y Monarch y YNAB lo que falta asignar [I conteo]. Barras para filas, anillo o medio anillo para el total. «Te pasaste» va en rojo en Wallet, Goodbudget, Spendee y YNAB; Cleo y Copilot usan palabra o flecha. Las pantallas vacías no salen en ninguna captura.

### Cited Findings (todo [V captura] de las fichas de la App Store; ver la tabla de imágenes)

| App | Número grande | Barra o anillo | Te pasaste | Por día |
|---|---|---|---|---|
| PocketGuard | «Leftover $2,965» | Barra del ingreso estimado | — | — |
| Simplifi | «$1,415 Left this month» | Dona por tipo | — | — |
| Rocket | «$623 left to spend» (no es enorme: la letra es apenas más grande que la del rótulo) | Barra del total y barras en cajitas | — | «$48/day for 13d» en pastilla |
| Cleo | «$753.72 Left to spend» y «$200.00 Left of $600» | Medio anillo; barra | Pastilla verde «On track» | «$16.67 per day» |
| Emma | «$1,000 left of $2,182.10» | Anillo morado | — | «Daily allowance $192.78» |
| Spendee | «308 € spent out of 560 €» (lo gastado) | Línea contra ideal + barra 55 % con «Today» | Período anterior en rojo «110%» | «25,20 € each day» |
| Copilot | «$629 under total budget» | Flechas por categoría | Flecha ↑ con monto | — |
| Monarch | «Left to budget $4,640» en franja verde | Barra por bloque | — | — |
| Wallet | No hay cifra grande | Barra por fila | Barra roja llena y «Overspend 55 / 500 EUR» en rojo | — |
| Goodbudget | Saldo de cada sobre | Barra por sobre con rayita | Saldo negativo y barra roja | — |
| YNAB | Ya visto: «$1,000.00 Ready to Assign» en barra verde [V `vanguardia`] | Barra por categoría con palabra | Rojo (efectivo) o amarillo (tarjeta) [V ayuda] | — |
| EveryDollar | «Planned / Spent / Remaining» por fila | Línea verde por fila | [NV] | — |

- **Editar un monto.**
  - Goodbudget tiene una pantalla «Edit Budget»: un campo por sobre y «Total Budgeted 1508» abajo [V captura 6 de la ficha].
  - Monarch muestra el monto presupuestado en un recuadro editable («$8,400» junto a «Paychecks») [V captura `f2-monarch-presupuesto.jpg`].
  - EveryDollar: los movimientos salen como burbujas con fecha y monto para meterlos en una categoría (captura 5) [V captura `f2-everydollar-categoria.jpg`].
  - Lo demás [NV].
- **Ocultar montos**, NUEVO en estas apps:
  - YNAB agregó en la web el interruptor para esconder los montos del plan (ya estaba en iOS y Android), en la entrada de junio 2026 — [V](https://www.ynab.com/whats-new).
  - Monarch: «Weekly Recap now opens in Demo Mode, with dollar amounts hidden» — [V notas de versión](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842).
  - Wallet: «Forecasted spend breakdown showing how your budget is calculated» — [V notas de versión 5.7.x](https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659). Explicar de dónde sale la cifra es la misma idea que «Ver de dónde sale ›» de Homecoming [I].

### Inferences
- **La cifra grande es «lo que queda», con la cuenta debajo en filas** (Simplifi, Cleo, Monarch) [I]. Homecoming ya decidió una cifra grande con rótulo chico (LENGUAJE 1 y 2). Simplifi muestra la cuenta completa en 5 filas sin pedir un toque; es lo más parecido a «Tu mes» [I].
- **Rojo:** Homecoming decidió «faltante sin rojo» (6e7) y la vanguardia aconseja no regañar (patrón 3). Cleo («On track») y Copilot (flecha) muestran que se puede decir el estado con palabra y sin rojo [I].
- **La marca de «hoy» en la barra** (Spendee) responde «¿voy bien para la fecha?» sin cuentas. Es la única pieza de esta lista que Homecoming no tiene y no pide datos nuevos [I].

### Gaps
- Estados vacíos (primer día, sin datos): ninguna captura de venta los muestra [NV]. Hay que verlos en la app instalada.
- Colores exactos de «te pasaste» en EveryDollar, Monarch y Copilot [NV].
- Cómo se edita un monto, en toques: no medido [NV].

---

## 4. Qué es gratis y qué es de pago, y cómo lo muestran sin trampas

### Takeaway
De las 13, las que según su ficha dejan armar un presupuesto gratis son **Goodbudget, EveryDollar, Rocket y Spendee** (Spendee, uno solo) [V/R]; en todas es manual o recortado. Emma, Cleo, Wallet y Simplifi: no está claro [NV]. YNAB, Monarch, Copilot y PocketGuard son de pago después de la prueba. Lo que más se cobra es el banco; después, el plan por día de pago, los «espacios» compartidos y la ayuda humana. Ver la tabla de precios en la sección 0.

### Cited Findings
- **Formas honestas de mostrar el pago:**
  - YNAB: «Free for 30 Days, then Monthly/Annual Subscriptions Available» y cómo se apaga la renovación — [V ficha](https://apps.apple.com/us/app/ynab/id1010865877). Ya estaba el aviso antes del fin de prueba [V `6-apps-y-precios`].
  - Monarch: «No Ads… we will never… try to sell you another financial product» — [V ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842).
  - Goodbudget: «Ad-free, Free Forever version» — [V ficha](https://apps.apple.com/us/app/goodbudget-budget-planner/id471112395).
  - EveryDollar separa en su ficha «Free budget app features» de «Upgraded digital budgeting features» — [V ficha](https://apps.apple.com/us/app/everydollar-budget-management/id942571931).
- **Formas que empujan.** NUEVO:
  - PocketGuard lista «Weekly offer with 7 day trial $2.99» — [V](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211).
  - Cleo mete en la misma app un adelanto de efectivo de hasta $250, con «express fees» de $3.99–14.99, y un concurso con premios de hasta $4K — [V ficha](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646).
  - Emma lista que las suscripciones no se pueden cancelar a mitad de período [R]; ya estaban sus quejas de cobro [V `D3`].
- **Lo de pago que toca el presupuesto:**
  - EveryDollar cobra el plan por día de pago [V].
  - Emma cobra categorías propias, dividir movimientos y «Spaces» [V].
  - Cleo cobra «Debt reset» (la fecha de fin de deudas) [V].
  - PocketGuard cobra el plan de deudas [R `presupuesto-donde-1`].

### Inferences
- **El PRO de Homecoming no puede cobrar lo que cobran ellos** (banco) [I, igual que `6-apps-y-precios`]. Lo que sí podría ir en un PRO sin servidor: categorías propias (Emma), sobres anuales o más de N (Goodbudget), plan por quincena (EveryDollar). Pero el plan por quincena le sirve a casi todo el público tico: cobrarlo choca con «lo gratis alcanza» [I].
- **Ninguna cobra la cifra simple.** Donde hay gratis, la cifra de lo que queda es gratis [I, por las fichas].

### Gaps
- Qué queda gratis en Simplifi, Cleo y Wallet hoy [NV].
- Precios fuera de EE. UU. (Costa Rica): no los revisé en esta pasada.

---

## 5. Premios y apps que destacaron (2024–2026)

### Takeaway
**Ninguna app de presupuesto ganó un premio de Apple o Google en 2024–2026.** Copilot sigue siendo la única finalista (Apple Design Awards 2024). En los App Store Awards 2025 no hubo ninguna app de finanzas entre los 45 finalistas. Lo demás son premios de revistas y listas de comparadores, que cada app cita en su ficha.

### Cited Findings
- **Copilot:** su ficha dice «Apple Editor's Choice in Personal Finance, Apple Design Awards Finalist 2024, Apple Must-Have Finance Apps, Webby Award Winner» — [V ficha](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651). El Webby no tiene año en la ficha [NV]; webbyawards.com, bloqueado. La finalista 2024 ya estaba [V `vanguardia`].
- **App Store Awards 2025:** finalistas a app del año de iPhone: BandLab, LADDER y Tiimo; ganó Tiimo — [R, 9to5Mac](https://9to5mac.com/2025/11/19/here-are-the-2025-app-store-awards-finalists/). Un agregador dijo que LADDER es «personal finance»; es de ejercicio de fuerza — [R, error](https://primetel.com.cy/apple-reveals-a-standout-lineup-for-the-2025-app-store-awards-8058). NUEVO.
- **App Store Awards 2026:** todavía no se anuncian (suelen salir a fin de noviembre) [I]. Un resultado del buscador titulado «2026 App Store Award Winners» no se pudo abrir y no calza con la fecha [NV](https://www.macobserver.com/?p=431293).
- **Apple Design Awards 2025–2026 y Google Play 2023–2025:** ninguna de finanzas [V `vanguardia`].
- **Webby:** Qapital fue nominada en 2024 a la mejor app de servicios financieros — [R](https://www.qapital.com/blog/qapital-nominated-for-best-financial-services-app-in-the-28th-annual-webby-awards/). Ganadores 2025–2026: no los pude ver (bloqueado).
- **Lo que citan las fichas** (prensa y comparadores):
  - Monarch: «Best Budgeting App» del Wall Street Journal 2025, «Best App for Couples» de Motley Fool 2024 y «Best Mint Replacement» de Forbes 2025 — [V capturas de la ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842).
  - PocketGuard: listas 2026 de NerdWallet, Experian e Investopedia — [V ficha](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211). NerdWallet vive de comisiones.
  - EveryDollar: «Best for zero-based budgeting — Forbes, 2026» — [V captura](https://apps.apple.com/us/app/everydollar-budget-management/id942571931).
  - Spendee: sellos «Editors' Choice» y «App of the Day» de Apple, sin año — [V captura](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140). Emma: «App of the Day» — [V captura](https://apps.apple.com/us/app/emma-budget-planner-tracker/id1270062373).
  - Emma: «best budgeting app of 2025» de Finder, dicho en su propio blog — [R](https://emma-app.com/blog/emma-wins-best-budgeting-app-of-2025).
- **Qué tenía de distinto Copilot** según Apple y su ficha: «an interface that's a genuine joy to use»; colores y emoji por categoría; anillos; «clear instead of chaotic» [V `D3`].

### Inferences
- **Los premios no dicen qué presupuesto funciona para gente sin educación financiera** [I]. Los premios de revistas de EE. UU. premian funciones (banco, pareja, inversiones); Homecoming no compite ahí.
- **Lo que sí repiten las premiadas** (Copilot, Monarch): calma visual, una cifra con rótulo y colores por categoría. Eso ya está en la vanguardia [V `vanguardia`].

### Gaps
- Ganadores Webby 2025 y 2026 en finanzas: sitio bloqueado. Término para Wilmer: «Webby 2026 Financial Services Banking app winner».
- Editors' Choice de Apple con fecha: la App Store no da fecha del sello [NV].

---

## 6. Tendencias 2025–2026 y qué le sirve a gente sin educación financiera

### Takeaway
Cuatro cosas se mueven: **asistentes con IA** (Cleo, Rocket con «Rowan» por mensaje de texto, Copilot Intelligence), **la cifra de «seguro para gastar»** (PocketGuard, Simplifi, EveryDollar), **pareja y hogar gratis o incluidos** (Monarch, YNAB, EveryDollar) y **widgets**. **No encontré ni una Live Activity de presupuesto en las 13.** Para el público de Homecoming sirven la cifra simple, la cifra por día o semana, la pareja y, en la app nativa, un widget. La IA con datos choca con «todo en tu teléfono».

### Cited Findings
- **IA:**
  - Rocket Money: «Rowan… your new AI powered financial assistant that lives in your text messages». Cancela suscripciones y negocia cuentas con «human verification» — [V ficha](https://apps.apple.com/us/app/rocket-money-bills-budgets/id1130616675). NUEVO.
  - Cleo: «An AI money coach you can actually talk to»; «Autopilot» arma una hoja de ruta «that adjusts with daily spending». Su captura 6 dice «Cleo talks back · You've been warned» — [V ficha y captura](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646).
  - Copilot: «Copilot Intelligence handles your transactions automatically»; «Smart budgets: Adaptive» — [V ficha](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651).
  - Spendee: «AI Receipt Scanner (NEW)» — [V ficha](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140).
  - PocketGuard: «Financial Wellness» (6 oct 2026) relaciona tu rutina con tu gasto — [V notas de versión](https://apps.apple.com/us/app/pocketguard-budget-app/id949414211). NUEVO.
  - YNAB: la categorización automática ahora «waits for evidence» (dos de tres veces) antes de cambiar — [V](https://www.ynab.com/whats-new). NUEVO.
  - Monarch: no encontré un asistente que arme el presupuesto [R].
- **«Seguro para gastar»:**
  - PocketGuard: «Safe-to-spend amount after bills, goals, and essentials» [V].
  - Simplifi: «See what's available to spend» [V].
  - YNAB: «Always know how much you have to spend» [V ficha].
  - EveryDollar: un ajuste «Safe to Spend» junto al plan por día de pago [R ayuda].
  - Apps chicas nuevas con ese nombre (SafeToSpend, Spending Pulse) — [R](https://apps.apple.com/us/app/-/id6758524287).
- **Pareja y hogar:**
  - YNAB: «Create and share unlimited plans with up to six people with one subscription» y «Cheaper than couples counseling» [V ficha].
  - Monarch: «Add your partner… All at no extra cost»; también tu asesor [V ficha].
  - EveryDollar: «Share your household budget» en lo gratis [V ficha].
  - Goodbudget: compartir entre teléfonos y web [V ficha].
  - Spendee: «Shared Finances… with partners or flatmates» [V ficha].
  - Emma: «Spaces» de pago y «Groups» [V ficha y captura].
- **Widgets, Siri, pantalla bloqueada:**
  - Monarch: «a dashboard widget» [V ficha].
  - Spendee: widgets que «now count exactly what you've spent so far this month, just like the app» (última versión) [V notas](https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140). NUEVO.
  - YNAB: «Ask Siri to update your plan or provide expense category balances» [V ficha].
- **Live Activities:** busqué en las 12 fichas «Live Activit», «Lock Screen» y «Dynamic Island»: 0 resultados [V]. Solo un blog de otra app de presupuesto las promueve — [R, venta](https://getfinny.app/blog/live-activities-budget-tracking-iphone-2026).
- **Otras novedades con fecha:** Card Mode (22 sept 2026, ya estaba en D3) y Plan Reset (16 sept 2026) [V](https://www.ynab.com/whats-new). En Copilot, «Month in Review» y «Year in Review» [V notas](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651).

### Inferences
- **Sirve a gente sin educación financiera** [I]:
  - **La cifra «lo que te queda» y por día o semana:** no pide entender un método, y la usan Rocket, Cleo, PocketGuard y Emma.
  - **Pagos fijos con ✓:** responde «¿ya pagué?» sin cuentas.
  - **Pareja en el mismo plan:** Homecoming ya lo tiene con el respaldo (6j).
  - **Explicar de dónde sale la cifra** (Wallet, Simplifi): Homecoming ya tiene «Ver de dónde sale ›».
- **No sirve o es riesgoso** [I]:
  - **IA con tus datos:** rompe «todo en tu teléfono»; ya se descartó en `vanguardia`.
  - **El tono «Cleo talks back»:** a alguien endeudado le cae como burla; ya se descartó.
  - **Adelantos de efectivo y concursos dentro de la app de plata** (Cleo): empujan a deber más.
  - **Ofertas semanales** (PocketGuard): urgencia falsa.
- **Widgets y Live Activities:** una PWA en iPhone no puede poner widgets ni Live Activities [I; NV en esta pasada]. En la app nativa, un widget con «lo que te queda» o «por semana» es lo más útil y barato. Ninguna de las 13 usa Live Activity para el presupuesto: no hay modelo que copiar [I].

### Gaps
- Fechas de lanzamiento de Rowan (Rocket) y del cambio de nombre de Simplifi a «Quicken» en la ficha [NV].
- Si alguna de las 13 tiene widget de pantalla bloqueada (no de inicio): las fichas no lo dicen [NV].
- Evidencia de que la cifra «seguro para gastar» mejore algo medible: no encontré estudios, solo venta [NV].
