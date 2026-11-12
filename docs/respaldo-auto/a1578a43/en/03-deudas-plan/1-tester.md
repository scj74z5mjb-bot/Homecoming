# 03-deudas-plan · Tester en inglés · Deudas y Armá tu plan (v7.49)

Reloj fijo: 2026-09-30 10:00 (America/Costa_Rica) en t1–t5; 2026-10-02 10:00 en t6. Viewport 390x844 (y 320 en t2/t5), día y noche, `locale en-US`, app puesta en inglés tocando «English» en la bienvenida. Chromium 1194. Scripts, JSON y capturas en esta carpeta (`t1.py`…`t6.py`, `shots/`). Cero errores de consola en todas las corridas. Ningún elemento fuera de pantalla a 320 ni a 390.

## Hallazgos

### 03-deudas-plan-T1 · media · CONFIRMADO: después de «I paid», «Next up» y «Extra money came in» desaparecen de Today hasta recargar
- **Dónde:** Today. `app/index.html:1544` (`payConfirm` pone `justPaid=true`), `1285` (`focus = justPaid ? '' : …`), `1256` (única vez que vale `false`). `justPaid` sale 5 veces en el archivo y nunca se vuelve a poner en `false`.
- **Repro (t6.py, reloj 2026-10-02):** bienvenida → English → «Explore with sample data». Today tiene «Next up» y el botón «Extra money came in» (1). Tocás «I paid» en la primera fila → «Confirm payment». Después pasás por Debts, Money, Progress y volvés a Today; esperás 60 s y lo volvés a hacer.
- **Evidencia:** `t6.json`: `before [1, ["Next up"]]`, `after_pay [0, []]`, `after_tabs [0, [], 2]` (todavía quedan 2 «I paid» por pagar), `after_60s [0]`, `after_reload [1, ["Next up"]]`. En t4 pasa lo mismo con el mes pagado completo: también desaparece la tarjeta «Everything for this month is paid» con su botón (`light_extra_btn_count: 0`). Capturas `shots/t6-before.png` y `shots/t6-after-tabs.png`.
- **Por qué importa:** «Extra money came in» solo existe en esa tarjeta. Debts («you can log the other … with “Extra money came in”») y What if… («log it with “Extra money came in”») mandan a buscar un botón que ya no está. En la app instalada del iPhone no se recarga casi nunca, así que queda escondido por días. Además, con `justPaid` en `true` los carretes vuelven a rodar en cada render.
- **Arreglo propuesto:** poner `justPaid=false` al cambiar de pestaña (o después del primer render tras el pago), así el consejo sale una vez y la tarjeta vuelve. Hay que confirmar con Wilmer si «consejo solo después de pagar» (spec, línea 894) quería decir solo en ese momento. Yo creo que sí.

### 03-deudas-plan-T2 · baja · CONFIRMADO: fuera de Armá tu plan, a los préstamos se les dice «minimum»
- **Dónde:** Debts. En «How much goes to each debt this month» (`index.html:1323`) se usa `wz5_min` para todas las deudas, sin ver el tipo. En «Your debts» sale `min_mo` «min. {min}». En la hoja de la deuda sale `dv_min` «Minimum payment». En la hoja de editar/nueva deuda sale `f_min` «Minimum payment a month», también con «Loan» elegido.
- **Repro:** datos de ejemplo → Debts. O Armá tu plan con un préstamo «Car loan».
- **Evidencia:** en el paso 5 de Armá tu plan, «Car loan / installment ₡120,000»; en Debts, un segundo después, «Car loan / minimum · due on the 31st ₡120,000» y «min. ₡120,000 · 14% · day 31» (`t2_390.json`, `light390_s5` y `light390_debts-after`). En la hoja: «Carro … Minimum payment ₡215,000 … Insurance per month ₡18,000» (`t1.json`, `light_debt2`). En la edición del préstamo: «Minimum payment a month» (`light_debt1_edit`, `shots/light-t1-debt1-edit.png`). El paso 1 del asistente sí cambia a «Monthly installment / What you pay every month for this loan». En español pasa igual (mín./Pago mínimo).
- **Arreglo propuesto:** usar `wz5_cuota` para los préstamos en las filas de Debts, como ya hace el paso 5, y hacer lo mismo en `min_mo`, `dv_min` y `f_min` con claves para préstamo. Son textos nuevos: los aprueba Wilmer.

### 03-deudas-plan-T3 · baja · CONFIRMADO: «All my debts reaches zero in about 20 months.»
- **Dónde:** Debts, «Your plan», después de la bienvenida y antes de Armá tu plan: `plan_one` con el nombre `ob_debt_name` («All my debts»).
- **Repro:** bienvenida en inglés sin datos de ejemplo (2,000,000 / 120,000 / 900,000) → Debts.
- **Evidencia:** `t2_390.json` `light390_debts-before`: «All my debts reaches zero in about 20 months.» El sujeto es plural y el verbo está en singular. En español queda «Todas mis deudas queda en cero…», con el mismo problema.
- **Arreglo propuesto:** con la deuda de la bienvenida, una frase propia (por ejemplo «You reach zero in about {months} months.»). Texto nuevo: lo aprueba Wilmer.

### 03-deudas-plan-T4 · baja · CONFIRMADO: frases que suenan raras en inglés
- `wz2_h`: «How much more can you pay each month, on top of that ₡155,000?». «On top of that» se lee como la muletilla «además». Sugiero «on top of the ₡155,000?» (`light390_s2`).
- `extra_over`: «Tarjeta BAC owes ₡620,000. Log ₡620,000 here and the other ₡80,000 on another debt.» La deuda no «debe»; la persona le debe. Sugiero «You owe ₡620,000 on Tarjeta BAC. …» (`light_extra_overmsg`, `shots/light-t4-extra-over.png`).
- `ach_plan`: el aviso dice «New achievement: Your plan built» (captura `dark-t1-debts.png`) y también sale en Progress. Es un fragmento. Sugiero «Plan built» o «Your plan is built».
- Póliza con tres nombres: «Insurance a month (optional)» (formulario), «Insurance per month» (hoja de la deuda) e «Insurance and charges included» (Ya pagué). Sugiero un solo nombre.
- **Arreglo propuesto:** cambiar esas claves en `I18N.en`. Son textos visibles: los aprueba Wilmer.

### 03-deudas-plan-T5 · baja · CONFIRMADO: con la moneda en $, «What is it?» sigue hablando en colones
- **Repro:** datos de ejemplo → `S.cur='$'` (Ajustes → Currency) → Debts → «Snowball» y «Avalanche».
- **Evidencia (`t5.json`):** «Example: you owe ₡90,000 on a card and ₡800,000 on a loan…», «For every ₡1,000 you owe…», «…the most interest per colón». En «Your plan» sale «the one that charges the most interest per colón you owe». El resto de la pantalla ya está en $ («frees $140,000 a month»), y el tope de «I don't know it» sí cambia a 30.11 %.
- **Arreglo propuesto:** poner la moneda en los ejemplos con `{cur}` y cambiar «per colón» por algo neutro («per unit you owe»). Texto: lo aprueba Wilmer.

### 03-deudas-plan-T6 · baja · PLAUSIBLE: sin salario, el paso 4 dice «less than an hour of work»
- **Repro (t3.py, caso `nosal`):** `S.salary=0`, dos tarjetas (500,000 al 30 % y 400,000 al 20 %), pago de 150,000 → Armá tu plan, paso 4.
- **Evidencia:** «The interest difference is tiny (₡11,494): less than an hour of work.» e «Interest: ₡79,623, about — hours of your work.». En Debts: «(— hours)». La cuenta de horas no se puede hacer (`hourly()=0` → `dh=0`), pero la frase afirma que es menos de una hora.
- **Por qué PLAUSIBLE:** Ajustes y la bienvenida no aceptan un salario de 0 (`settings-save` exige `v>0`). Solo se llega con un archivo restaurado o con datos de otro teléfono (ver R3-04).
- **Arreglo propuesto:** sin salario, usar `cmp_same`/`wz_rec_snow` sin horas, o no decir nada de horas.

## Ya reportado, visto en inglés (no lo cuento otra vez)
- 02-hoy-T1: los datos de ejemplo tienen nombres en español («Tarjeta BAC», «Préstamo Popular», «Carro») con la app en inglés.
- R2-09: en Progress, «Payment history» muestra «2026-09-30» crudo; en inglés se ve igual.
- R2-04: «Car loan … due on the 31st» en meses de 30 días.
- R7-01 / R3-05 (recargar con «Edit this debt» abierto): no lo volví a probar.

## Revisado sin defecto
- **Paso 0:** textos correctos.
- **Paso 1:** los 5 errores («Write down at least one debt.», «Add how much you owe.», la tasa, «Add the monthly payment.», el día) salen en orden. «I don't know it» usa 36.48 % (30.11 % con $) y en la hoja dice «36.48% (the legal maximum)». Con Card/Loan cambian la etiqueta, la ayuda y el campo de póliza. Editar un préstamo llena bien los campos (tipo loan, 14, 120000, 31, 15000). Editar una tarjeta con tasa desconocida deja la casilla marcada y el campo desactivado. Guardar cambios y Remove funcionan.
- **Paso 2:** «Nothing for now»/0, 1, 20,000, 50,000 y 200,000 (≥ mínimos → «Did you enter the total?») dan la frase correcta. La suma del paso 5 cuadra: 155,000 + 50,000 = 205,000.
- **Paso 3:** sin gastos básicos dice «You have not added your essentials yet».
- **Paso 4, regla de 40 horas probada en los tres lados:**
  - 42 h: sugiere «Most expensive first», con la frase «a work week (40 hours) or more».
  - 21 h y 2 h: sugiere «Smallest first», con «less than a work week».
  - Menos de 1 h: frase «tiny».
  - Mismo orden en los dos caminos: «Pick either», sin «Suggested».
  - Plan que no termina: «With this payment the debt never finishes going down».
- **«What is it?» (Snowball/Avalanche):** dentro y fuera del asistente. Tocarlo no cambia la opción elegida; «Got it» cierra.
- **Paso 5:** filas con «minimum», «installment», «minimum ₡25,000 + ₡50,000» e «installment ₡20,000 + ₡55,000». «Start my plan» guarda las deudas, el pago, el ahorro y el camino elegido.
- **Quitar en el asistente una deuda con pagos de este mes:** sigue en la lista del mes como pagada (decisión de v7.26), y el texto lo explica con «plan_split_over».
- **Hoja de la deuda e historial:** los totales cuadran con las filas (140,000 + 140,000 + 50,000 = 330,000; 123,000 + 121,000 + 50,000 = 294,000). Un pago extra sale como «Extra payment: all of it went to the debt».
- **Ya pagué de un préstamo con póliza:** trae 18,000 de póliza. Con intereses de 300,000 da «Interest and insurance cannot be more than the payment.». Con 88,000 da «₡109,000 comes off Carro. That is 13 hours home.».
- **Me cayó plata extra:** sugiere la deuda meta y no deja pasar del saldo.
- **Horas:** las horas de las deudas suman el total (74 + 763 + 1,098 = 1,935).
- **Filas de dos campos en la hoja de deuda:** alineadas abajo a 320 y 390 (inputs al mismo `top`).
- **Avalanche con una deuda al 0 %:** muestra «First to go: Family loan» aunque la meta es «Big card». La cuenta está bien (sale primero por su cuota); lo dejo como observación.

## No cubierto
- iPhone real y Safari. Teclado, gesto atrás y recargar dentro del asistente (lo cubrieron R7 y R3).
- «Change my payment» con deudas en cero (`sh_budget_freed`).
- «What if…?» más allá del primer caso.
- Datos que llegan de otro teléfono con el asistente abierto.
- Anchos de 360 px.

## Cómo llegué aquí
- **Supuse** que una persona angloparlante entra por la bienvenida en inglés. Por eso usé la bienvenida real y los datos de ejemplo, y para los casos de la regla de 40 horas armé los datos con `page.evaluate` (no son pantallas a las que se llegue tal cual).
- **Pesé más** lo que rompe un camino (T1: un botón que las otras pantallas mencionan y que desaparece) que los textos. T1 lo encontré porque mi script no encontraba el botón y fui a ver por qué; después lo confirmé con recarga y con espera.
- **Dudas:** T1 podría ser a propósito (el consejo reemplaza la tarjeta), pero que dure hasta recargar no parece a propósito, porque la variable nunca vuelve a `false`. T6 depende de datos que hoy solo entran por un archivo o un respaldo.
- **Sesgos:** leí el código antes de probar, y eso orientó qué buscar. Mi oído de inglés es de hablante no nativo «estándar», y las sugerencias de frases son opinión. No comparé contra el spec en inglés porque no existe.
