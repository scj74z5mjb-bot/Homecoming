# 04-tu-plata · Tester en inglés (v7.49)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)**. Chromium 1194, 390×844 (y 320×700, 360×700), día y noche, `locale en-US`.
Datos: `loadDemo()` de los 6 ejemplos (base, cards, small, house, tight, split) con `S.lang='en'`, pestaña Money.
Scripts: `t1.py` (textos de la pestaña y de 9+ hojas, 6 ejemplos × día/noche), `t2.py` (tocar: I added / I used, orden, aguinaldo, gasto del año nuevo, pagado, una sola vez, lo básico, recorrido), `t3.py` (320/360 día y noche, dólares, día de pago 31), `t4.py` (escalones del ahorro). Salidas en `t1.json`…`t4.json`, capturas en `shots/`.

Sin errores de consola en ninguna corrida. Nada fuera de pantalla a 320, 360 ni 390 (scrollWidth = ancho; ningún elemento se sale), día y noche.
Los números cuadran: lo que te queda = salario − básico − pago − ahorro − gastos del año, igual en la tarjeta y en el recibo; por semana = ⌊7·⌊libre/días⌋/1000⌋·1000 (o /1 en dólares); escalones del ahorro (semana ×12÷52, 1, 2, 3 meses) y el mes en que llegás; suma de gastos del año = suma de las filas; ordinales 1st…31st bien; día de pago 31 en setiembre → «September 30 to October 31».

## Hallazgos

### 04-tu-plata-T1 · media · CONFIRMADO — Gasto del año: «1 month to go» y «₡60,000 a month» para ₡120,000
- **Dónde:** hoja «Yearly cost» (`shYearlyView`, index.html ~l.1844–1848; claves `yv_due`, `yv_start`).
- **Repro:** base, Money → «+ Add a yearly cost»: *Car insurance*, 120000, October → abrir. 
- **Evidencia (t2.json `yv_oct`):** «Due in October: 1 month to go.» y «If you start from zero today, you need ₡60,000 a month until October.» ₡60,000 × 1 mes = ₡60,000, no ₡120,000. Lo mismo con Marchamo: «Due in December: 3 months to go.» + «₡52,500 a month» (×3 = ₡157,500 de ₡210,000); Riteve «6 months to go» + «₡2,072» (÷7). El código divide entre `left+1` (cuenta también el mes actual) pero el texto dice `left`. Es el ejemplo del spec 6e8 (₡52,500 con «faltan 3 meses»), así que pasa igual en español; para quien lee, la cuenta no cierra.
- **Arreglo (propuesta, decide Wilmer):** que el texto cuente los apartados: «Due in October. If you start from zero today, set aside ₡60,000 this month and next» / «…₡52,500 a month for 4 months (September to December)». O dividir entre `left` si el mes actual ya no cuenta. Cambia texto → spec primero.

### 04-tu-plata-T2 · baja · CONFIRMADO — Frases en inglés raras o poco naturales en la pestaña
- **Evidencia (textos exactos que muestra):**
  - «**Its details**» (cabecera del cuadro de la hoja del gasto del año; `dv_data`). Natural: «Details».
  - «**Set aside a month** ₡17,500» (`yv_monthly`): se lee como «apartá un mes». Mejor «Set aside each month» o «Monthly share».
  - «Per week: about ₡9,000, **for what is not in your essentials**.» (`mn_week`) y el recorrido: «It is what is left of the month **for what is not in your essentials**, and how much that is per week.» Calco del español. Mejor «…for anything outside your essentials».
  - «Write them down **and we tell you** how much to set aside each month.» (`yearly_empty`) → «and we'll tell you».
  - «**what you can**» en minúscula en la columna de montos de «Set aside for surprises» (`mn_o_fund_any`, ejemplo *tight*), al lado de montos.
  - «It arrives by **20 December**» (`agui_sub`, formato británico) mientras el resto dice «September 24», «September 30, 2026» (formato de EE. UU.).
  - Consejo 12: «Split the car tax across the months left: set aside month by month, it weighs less.» (coma empalmada, calco).
  - La línea «What you have left: about ₡9,000 a week.» repite en la misma pantalla lo de la tarjeta de arriba.
- **Arreglo:** revisar esas claves EN (y ES si Wilmer quiere igualar). Textos visibles → aprobación de Wilmer.

### 04-tu-plata-T3 · baja · CONFIRMADO — La sugerencia del aguinaldo no cambia mientras escribís
- **Dónde:** campo «Aguinaldo amount»; escucha solo `change` (index.html l.2080).
- **Repro:** base; borrar el campo y escribir 900000 sin salir del campo.
- **Evidencia (t2.json):** con el campo en 900000 la frase sigue «With ₡1,450,000, I suggest: ₡575,000 to your savings, ₡612,500 to Tarjeta BAC…»; al salir del campo pasa a «With ₡900,000…». Mientras tanto la pantalla muestra un número y una sugerencia de otro. En iPhone el `change` llega al tocar fuera o «Done».
- **Arreglo:** actualizar la frase en `input` (sin `render()` completo para no perder el foco). Cambia comportamiento → Wilmer.

### 04-tu-plata-T4 · baja · CONFIRMADO — En dólares con centavos, el ahorro no cuadra por $1
- **Repro:** moneda $, lo básico $1,500, ahorro 1234.50 (t3.json `usd`).
- **Evidencia:** «$1,235» · «Next step: one month $1,500» · «You need **$266** more». Con lo que se ve, faltan $265. `money()` redondea el saldo (.5 hacia arriba) y «te faltan» usa `ceil(1500−1234.5)`. Es de la familia de R1-03 (decimales), pero en la tarjeta del ahorro, que R1-03 no nombra.
- **Arreglo:** calcular «te faltan» con los mismos valores redondeados que se muestran (o mostrar centavos en dólares).

### 04-tu-plata-T5 · baja · CONFIRMADO — «I used» con texto inválido deja a la vista el error anterior, que no corresponde
- **Repro:** base → I used → 5000000 → Save (sale «You can't use more than you have saved (₡1,800,000).») → cambiar a «abc» → Save.
- **Evidencia (t2.json `use_abc`):** sigue «You can't use more than you have saved (₡1,800,000).», que ya no es la razón. Variante de **R8-07** (con 0 o texto no dice nada); aquí dice algo equivocado.
- **Arreglo:** limpiar `#fErr` al entrar a `fund-save` y, si `v<=0`, poner un mensaje propio (clave nueva ES/EN → Wilmer).

### 04-tu-plata-T6 · baja · PLAUSIBLE — «aguinaldo» sin explicar para quien habla inglés
- «Your aguinaldo», «It arrives by 20 December», consejos 02/13/26/38/49/50/54. Nunca dice qué es (el bono de diciembre / «Christmas bonus»). Un angloparlante en CR probablemente lo conoce; uno recién llegado no. No lo probé con personas.
- **Arreglo:** una vez, en `agui_sub`: «Your aguinaldo (the December bonus) arrives by…». Wilmer decide.

## Ya reportado (no se repite)
- Nombres en español en los datos de ejemplo en inglés («Regalos de diciembre», «Préstamo de la cooperativa» dentro de la frase del aguinaldo): **R6-03**, visto igual aquí.
- «you get there by July 2027» armado con concatenación: **R2-10** (en inglés se ve bien).
- Montos con decimales en recibo/aguinaldo: **R1-03**. «The next goal is 6»: decisión pendiente 6e5 D.

## Cómo llegué aquí
- Supuse que `loadDemo()` + `S.lang='en'` equivale a elegir inglés y «Sample data» en Ajustes (es lo que hacen las pruebas del repo); no toqué los botones de Ajustes.
- Pesé más la matemática visible (que lo que se lee cuadre) que el estilo; por eso T1 va primero, aunque viene del spec y es igual en español.
- Dudas: T1 puede ser intencional (contar el mes actual); lo que falla es cómo se dice. T6 es juicio mío, no medido.
- Sesgo posible: leo inglés de EE. UU. como referencia; «20 December» es correcto en inglés británico.
- No cubrí: la animación del tarrito (vive en Progreso, no en Tu plata), el recordatorio del día de pago (.ics), el ✓ de «Your debts» (ya lo cubre v734test), ni iPhone real. El aviso «New achievement: Your plan built» que salió al cargar ejemplos suena raro en inglés pero es del área de logros.
