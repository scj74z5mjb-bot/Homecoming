# 08-textos-ingles · Crítico (v7.49, commit 3e01769)

Reloj fijo: **miércoles 30-09-2026, 10:00** (`page.clock.install`), y además 11 fechas para los textos que dependen del día: 1, 18, 20, 21, 23, 24 y 31 de octubre, 29 de noviembre, 19 y 21 de diciembre de 2026, y 5 de enero de 2027. Chromium 1194, locale en-US, 390×844 (y 320/360 para las hojas del respaldo). No toqué el repo.

Scripts y salida en `en/08-textos-ingles/cri/`:
- `c1.py` → `c1.json`: respaldo de punta a punta **en pantalla** con `servidor/local.mjs` (puerto al azar): activar, clave, confirmar mal y bien, conectar un segundo teléfono con código (malo, corto, bueno), sin internet, y las 4 confirmaciones.
- `c2.py` → `c2.json`: avisos (toasts) y confirmaciones después de acciones reales (pagar, pagar todo, plata extra de más, ahorro, gasto del año pagado, quitar deuda, ejemplo, borrar todo, respaldo, restaurar un archivo malo); **todas las deudas en cero**; **sin deudas**; las **5 monedas** (₡ $ € £ MX$) en 4 pestañas, 7 hojas y el paso 1 de Armá tu plan; montos enormes.
- `c3.py` → `c3.json`: Hoy, Tu plata y el recibo en las 11 fechas.
- `c4.py`: hojas del respaldo y confirmaciones a 320/360 (desbordes).

Cero errores de consola, salvo los 404 esperados del código inventado y el `ERR_INTERNET_DISCONNECTED` de la prueba sin internet.

Nada de esto lo tocaron el tester ni el adversario: los dos corrieron solo con colones, sin hacer acciones (solo abrir pantallas), sin respaldo en pantalla y con una sola fecha.

## Hallazgos nuevos

### 08-textos-ingles-C1 · media · CONFIRMADO: con dólares (o €, £, MX$), el inglés sigue hablando de «colón» y de ₡
- **Dónde:** hoja «What is each path?» (bola de nieve y avalancha), Progress (`prog_sub`), Debts (`plan_aval`), Hoy (`st_agui_b`) y el consejo `tip23`.
- **Repro:** app en inglés, Ajustes → Currency → `$`. Abrir Progress y la hoja de avalancha.
- **Evidencia (`cri/c2.json`, `cur$_*`):**
  - Progress con `$492,000 paid of $16,712,000`, y justo debajo: «Every colón that lowers your balance gives you time back.»
  - Avalancha: «…the one that charges the most interest per colón. … Example: card at 36%, loan at 18%. For every ₡1,000 you owe…».
  - Bola de nieve: «Example: you owe ₡90,000 on a card and ₡800,000 on a loan.»
  - Pasa igual con €, £ y MX$.
- **Por qué importa:** Ajustes promete «Only the symbol changes». Quien usa la app en inglés tiene más probabilidad de manejarse en dólares, y «colón» no le dice nada. En español pasa lo mismo, pero ahí «colón» se entiende.
- **Arreglo:** en inglés, textos neutros: «Every {cur} that lowers your balance…» o «Every payment that lowers…»; «the most interest for each unit you owe» / «per dollar you owe»; ejemplos con `money()` en vez de ₡ fijo. Cambia textos visibles: lo decide Wilmer.

### 08-textos-ingles-C2 · media · CONFIRMADO: con €, £ o MX$, «I don't know» usa 36.48 % y dice «the maximum the law allows in Costa Rica»
- **Dónde:** Armá tu plan, paso 1, casilla «I don't know it» (`wz_rate_unknown_h`). `app/index.html:1572-1573`: `RATE_CAP={'₡':36.48,'$':30.11}`; para cualquier otra moneda, `capRate()` usa el tope de colones.
- **Repro:** Currency `£` → Review my plan → Start → marcar «I don't know it».
- **Evidencia:** `cri/cur_£_wizunk.png` y `cur_€_wizunk.png`: «We use 36.48%, the maximum the law allows in Costa Rica. Your real rate is the same or lower, so the plan won't fall short.» Con `$` dice 30.11 %, que está bien.
- **Por qué importa:** para alguien con libras, euros o pesos mexicanos, la frase «tu tasa real es igual o menor» no está garantizada y cita una ley que no le aplica. Es una afirmación de hecho, no de estilo. El que elige £ o € casi seguro usa la app en inglés.
- **Arreglo:** con monedas que no son ₡ ni $, no esconder la tasa: pedirla, o decir «We use 36.48% as an estimate; check your statement». Otra opción: quitar €, £ y MX$ en la beta. Decide Wilmer.

### 08-textos-ingles-C3 · media · CONFIRMADO: la bienvenida en inglés promete «Your financial entries stay on this phone.», y en la misma pantalla se ofrece otro teléfono y el respaldo
- **Dónde:** bienvenida, línea final (`ob_privacy`).
  - ES: «No necesitás cuenta. Tus datos financieros se quedan con vos.»
  - EN: «No account required. Your financial entries stay on this phone.»
- **Repro:** app nueva con locale en-US, primera pantalla.
- **Evidencia (`cri/c1.json`, `B_welcome`):** «…I already use Homecoming on another phone Español English No account required. Your financial entries stay on this phone.» En Ajustes (`settings_off`): «Your numbers are stored locked on our server…».
- **Por qué importa:** solo el inglés cambia el sentido. «Con vos» sigue siendo cierto con el respaldo cifrado; «on this phone» no lo es, y lo desmiente el botón de arriba. Es una promesa de privacidad, así que conviene que sea exacta. Además, «financial entries» suena a contabilidad.
- **Arreglo:** «No account required. Your numbers stay with you.» Decide Wilmer (texto visible).

### 08-textos-ingles-C4 · media · CONFIRMADO: cuando todo está pagado (la meta de la app), el inglés sigue hablando como si hubiera deuda
- **Dónde:** Debts, Today y Progress, con todas las deudas en 0. También sin deudas, y con una deuda ya pagada.
- **Repro:** ejemplo «Card, loan and car», todos los saldos en 0 (en la app real se llega pagando cada deuda). Abrir Debts.
- **Evidencia (`cri/allpaid_debts.png`, `c2.json`):**
  - Debts: «YOU OWE IN TOTAL ₡0 / Across 3 debts. That is 0 hours of your work.»
  - Debts: «You pay ₡520,000 a month, ₡520,000 more than the minimums. That difference goes to one debt at a time.» Sigue «ATTACK ORDER» con los dos botones, y la lista con «₡0 0 h».
  - Today: «₡0 · at ₡8,382 an hour». Ninguna frase de cierre: la clave `ns_pay_done` «All paid. Take a breath.» existe, pero es de otra cosa.
  - Sin deudas: «Across 0 debts.» y «₡0 paid of ₡0 · 0% of the way».
  - Con una sola deuda pagada (`debts_after_payoff`): «Across 3 debts», aunque una está en ₡0.
- **Por qué importa:** es el momento más importante para el usuario, y la pantalla le dice que todavía reparte ₡520,000 «to your debts». Las mismas claves hacen lo mismo en español, así que no es solo de inglés. R1 revisó «todas pagadas» buscando NaN, no leyó los textos.
- **Arreglo:** con total 0, un texto propio en Debts y Today (por ejemplo «You owe nothing. Every hour is yours again.»), y esconder «Your plan» y «Attack order». Contar solo las deudas con saldo en `debts_hero`. Es comportamiento y texto nuevo: spec primero, decide Wilmer.

### 08-textos-ingles-C5 · baja · CONFIRMADO: «It arrives by 20 December.» sigue igual el 21 de diciembre y el 5 de enero
- **Dónde:** Money → «Your aguinaldo» (`agui_sub`, texto fijo).
- **Evidencia (`cri/c3.json`):** en las 11 fechas, del 1 de octubre de 2026 al 5 de enero de 2027, dice «It arrives by 20 December.» El 21/12 y el 5/1 ya pasó. En español es el mismo texto fijo.
- **Relación:** T9 cubre el formato británico de la fecha; R2-08 cubre el aviso que no vuelve. Esto es otra cosa: la frase habla en futuro de algo que ya pasó.
- **Arreglo:** después del 20 de diciembre, «It arrived on December 20. Did you decide where it goes?», o esconder la tarjeta hasta noviembre. Decide Wilmer.

### 08-textos-ingles-C6 · baja · CONFIRMADO: el botón dice una cosa y la confirmación otra (respaldo)
- **Dónde:** Ajustes → «Remove the other phones» (`sy_rot_btn`). La confirmación termina con el botón «Create new key» (`sy_rot_ok`).
- **Evidencia (`cri/c1.json`, `sync-rot`):** «A new key is created and the other phones stop getting changes. What they already have stays on those phones: that cannot be erased from here. [Create new key]».
- **Por qué importa:** la persona tocó «quitar teléfonos» y le piden confirmar «crear clave». Parece otra acción. En español pasa lo mismo («Sacar a los otros teléfonos» / «Crear clave nueva»).
- **Arreglo:** botón de confirmar «Remove them» / «Sacarlos», y mencionar la clave nueva en el cuerpo. Decide Wilmer.

## Probé y está bien (cobertura nueva)
- **Respaldo en pantalla, en inglés:** clave, «Copied.», «They do not match. Check your key.», «Done: your backup is on.», «Backed up a moment ago.», código de 10, «That code does not exist or has expired…», «That does not look like a code or a key. The code has 10 characters and the key 32.», «Done: your data arrived.», «Offline: it backs up when you are back online.», y las confirmaciones de apagar y de borrar. Todo en inglés y natural.
- **A 320 y 360 px:** ni la clave ni el código ni las confirmaciones se salen de la pantalla (`c4.py`).
- **Avisos después de acciones:** «Payment recorded. 74 hours home.», «New achievement: One debt down», «Savings updated: ₡1,810,000.», «Recorded. You have ₡1,800,000 left.», «You can't use more than you have saved (₡1,800,000).», «Done: Marchamo paid ✓.», «File ready…», «That file is not a Homecoming backup.». Todos en inglés.
- **Plata extra de más:** «Préstamo Popular owes ₡6,400,000. Log ₡6,400,000 here and the other ₡93,599,999 on another debt.» Se entiende.
- **Paridad de números y variables:** comparé las 779 claves ES/EN buscando cifras y `{variables}` distintas. Solo difieren `wz0_b` («4 pasos» / «Four steps») y `tip23` (formato de ₡). Ninguno es error.
- **Fechas:** los días de la semana cambian bien en las 11 fechas. «Due on the 5th» el 31 de octubre es R1-04; «until the 24th» el mismo 24 es R2-12. Ya estaban.
- **Montos enormes:** el texto no se rompe. El carrete en plena animación sí se ve encimado (`huge_today.png`), pero es R8-10 y es número, no texto.

## Lo que el tester no probó y debió probar
- Otras monedas (C1, C2): el tester corrió todo en ₡.
- Acciones reales y sus avisos: solo abrió pantallas.
- El estado final de la app, todo pagado (C4).
- El respaldo en pantalla: lo dejó fuera, y ahí salió C3 y C6.
- Fechas distintas de una sola (C5).
- Una comparación de sentido ES↔EN, no solo de naturalidad: C3 es una traducción fluida que dice otra cosa.

## Cómo llegué aquí
- **Supuse** que quien usa la app en inglés tiene más probabilidad de elegir `$`, `€` o `£` que alguien en español. Por eso C1 y C2 pesan más en inglés, aunque el código es el mismo.
- **Pesé más** lo que es una afirmación falsa (C2 con la ley, C3 con la privacidad) que el estilo. C4 lo subí a media porque es el momento que la app promete.
- **Dudas:**
  - Para C4 puse los saldos en 0 a mano, no pagando deuda por deuda. Pagando se llega al mismo estado: `debts_after_payoff` muestra la deuda en ₡0 que sigue contando.
  - En C2 no verifiqué topes legales de otros países. Solo que la frase cita Costa Rica para cualquier moneda.
  - C5 y C6 pasan igual en español: los cuento porque salen en inglés, pero no son de traducción.
- **Sesgos:** buscaba a propósito lo que el tester dejó fuera (monedas, acciones, fechas, respaldo), así que no volví a leer lo que él ya cubrió. Mi juicio de inglés natural es el mismo tipo de juicio que el suyo.
