# Revisión v7.33–v7.34 · lente: matemática y estado

Revisé `git diff 2ca964f~1..HEAD` y también 7e7b50c, que es donde está el código de v7.33. Probé todo con Playwright y Chromium 1194, con el reloj fijo en 2026-09-28 10:00 (-06:00). Los scripts están en esta carpeta: r1.py a r9.py.

## Hallazgos

### 1. [ALTA] Después de la bienvenida, Armá tu plan toma el total que pagás hoy como si fuera «lo de más», y el pago al mes se duplica
- `app/index.html:1544` (`wizOpen`): `wiz.more = S.budget - wizMins()`. En `wizOpen`, `wiz.debts` deja afuera la deuda de la bienvenida, así que `wizMins()` da 0 y `wiz.more` queda igual a `S.budget`, que es el total de la bienvenida.
- Cómo reproducirlo: en la bienvenida, deuda 3,000,000, pago 200,000 y salario 900,000. Después Armá tu plan: agregar Tarjeta A (mínimo 120,000) y Préstamo B (mínimo 80,000) y tocar «Ya anoté todas».
- Qué se ve: el paso 2 dice «te toca pagar ₡200,000» y el campo «¿Cuánto más…?» ya trae **200000**. Debajo sale «Con eso terminás unos 10 meses antes». Al tocar Siguiente, `wiz.budget` queda en **400,000**, cuando la persona dijo que paga 200,000 en total. El aviso «¿Escribiste el total?» solo sale si lo prellenado es ≥ los mínimos. Si los mínimos reales son más altos que lo que dijo en la bienvenida, el total se infla sin ningún aviso. Pasa lo mismo si antes agregó una deuda en Deudas.
- Qué debería verse (6e9 A): «campo prellenado con max(0, budget − mínimos)», con los mínimos de las deudas del plan. La bienvenida pregunta «cuánto pagás hoy, en total», que es otra pregunta. Con la deuda de la bienvenida, lo prellenado tendría que salir de los mínimos reales anotados en el paso 1, o quedar vacío. v7.32 conservaba el total (`max(budget, mínimos)`).

### 2. [MEDIA] {need} del paso 2 se calcula con un solo método, pero el paso 4 exige que terminen los dos: la persona escribe lo que le pidieron y queda bloqueada
- `app/index.html:1566` (bisección con `mt = wiz.method`) contra el paso 4 (`if(!A.ok||!Sn.ok)` → `wz_plan_bad`).
- Cómo reproducirlo (r7.py): `S.method='avalanche'`. Deudas: préstamo de 11,060,562 al 40.42 %, mínimo 253,926 y póliza 2,165; tarjeta de 1,472,692 al 0.43 %, mínimo 1,000. Abrir Armá tu plan y, en el paso 2, escribir 9601.
- Qué se ve: «Escribí por lo menos ₡121,000 aquí». Con 121000 dice «Con eso terminás en 231 meses». Siguiente, Siguiente, y el paso 4 dice «Con este pago la deuda no termina de bajar… Volvé al paso 2 y subí el pago». Queda en círculo. En 400 escenarios al azar, en 47 de 183 el {need} de avalancha no alcanza para bola de nieve. Al revés no pasa nunca.
- Qué debería verse: {need} es «lo mínimo con lo que el plan sí termina». Tendría que alcanzar para los dos caminos (el máximo de los dos), porque el paso 4 exige los dos.

### 3. [MEDIA] «Cambiar mi pago»: {freed} es el mínimo y no lo que le pagabas, y la frase sigue saliendo aunque ya no sea cierta
- `app/index.html:1751`: `fr = suma de d.min` de las deudas en cero.
- Cómo reproducirlo (r1.py): `loadDemo('base')`, `S.debts[0].balance=0`, abrir `shBudget()`.
- Qué se ve: «Incluye los **₡55,500** que le pagabas a Tarjeta BAC». Según el plan (`planPay`) le pagaba ₡140,000, y el paso 5 dice «los ₡140,000 que le pagabas». Después, si se guarda 0 en el campo y se vuelve a abrir: «En total: ₡380,000» (que es justo lo de los mínimos) y la frase sigue diciendo «Incluye los ₡55,500… Si lo bajás, terminás más tarde». Es falso: ya no los incluye.
- Qué debería verse (6e9 A, «Cuando una deuda queda en cero»): {pay} = `planPay`, «no solo su mínimo», en «Cambiar mi pago» y en el paso 5. Y la frase solo debería salir si el total de verdad incluye esa plata.

### 4. [MEDIA] Paso 5: «Total al mes ₡390,000» y justo debajo «Este mes pagás ₡420,000»
- `app/index.html:1633` (las filas nuevas de `wSum`) contra `wz5_month` (`mpSum`).
- Cómo reproducirlo (r3.py): `loadDemo('cards')`, `S.planDone=false`, abrir Armá tu plan, en el paso 2 poner 0 y seguir hasta el paso 5.
- Qué se ve: «Mínimos y cuotas ₡390,000 · Lo que pusiste además ₡0 · Total al mes ₡390,000» y en la línea siguiente «Este mes pagás ₡420,000». Pasa porque este mes ya se pagó más de la cuota en una deuda (cooperativa ₡55,000 contra una cuota de ₡25,000) y a las demás les falta su mínimo.
- Qué debería verse: «la cuenta, una sola vez». Dos totales distintos, uno encima del otro, sin explicación, contradicen la idea del cambio.

### 5. [MEDIA] El ✓ de «Tus deudas» usa el mes del calendario y el del ahorro usa el período de pago: justo después de que te pagan dice que las deudas ya están listas
- `app/index.html:1344–1345`.
- Cómo reproducirlo (r2.py): `loadDemo('base')` (pagos el 24; deudas los días 5, 15 y 20), el 28 de septiembre, con los pagos de septiembre anotados.
- Qué se ve: «Cuando te pagan, en este orden» → «Tus deudas · Pagadas este mes ✓ ₡520,000». El período es del 24 de setiembre al 24 de octubre, y los pagos del 5, 15 y 20 de octubre tienen que salir de este salario, pero la lista dice que ya están. El 1 de octubre el ✓ desaparece, y el del ahorro (por período) se queda.
- Qué debería verse: el código hace lo que dice el spec («el mismo mes de Pagos de este mes»). Aun así, en una lista que se titula «Cuando te pagan», los dos ✓ miden cosas distintas y el de deudas engaña a quien acaba de recibir el salario. Lo decide Wilmer.

### 6. [MEDIA] El ✓ «Pagadas este mes ✓» sale al lado del pago completo aunque se haya pagado menos
- `app/index.html:1344` (`mp.every(x=>x.paid)`) y la fila con `money(S.budget)`.
- Cómo reproducirlo (r9.py): `loadDemo('base')` sin los pagos de septiembre. En Hoy, «Ya pagué» en cada deuda, anotando solo el mínimo (55,500, 165,000 y 215,000 → ₡435,500).
- Qué se ve: en Tu plata, «Tus deudas · Pagadas este mes ✓ · ₡520,000». Lo pagado fue ₡435,500.
- Qué debería verse: el ✓ sale de lo anotado. Si se muestra un monto junto al ✓, tendría que ser lo pagado, o el ✓ tendría que exigir que se cubriera el pago del plan.

### 7. [MEDIA] Con $, €, £ o MX$ nunca sale «por semana»
- `app/index.html:1337`: redondea hacia abajo a miles sin importar la moneda.
- Cómo reproducirlo (r2.py): `S.cur='$'`, salario 2400, básico 1200, deuda Visa de 3000 con mínimo 150, pago 250 y ahorro 100.
- Qué se ve: «Lo que te queda $850», con $28 por día, y `weekAmount()` da 0. No aparecen «Por semana», la frase «Es un cálculo…», la de quincena ni la línea final de la lista.
- Qué debería verse: con dólares (la app los ofrece en Ajustes y tiene tope de tasa en dólares), unos $196 por semana, redondeados a una unidad que tenga sentido para esa moneda.

### 8. [BAJA] El paso 2 calcula fechas y «N meses antes» con el método guardado y no con el que se elige después
- `app/index.html:1566` (`mt = wiz.method||'snowball'`).
- Cómo reproducirlo: `loadDemo('cards')`, plan sin armar, paso 2 con 0: «terminás en 34 meses (junio de 2029)», calculado con bola de nieve. Si en el paso 4 se elige avalancha, el paso 5 dice 33 meses (mayo de 2029).
- Qué debería verse: la misma fecha. Otra opción es no dar una fecha exacta en el paso 2 antes de elegir el camino.

### 9. [BAJA] {need} a veces pide ₡1,000 de más
- `app/index.html:1566`: la bisección para cuando la diferencia es ≤ ₡100 y después sube a miles. Si el límite cae justo sobre un múltiplo de mil, redondea al siguiente.
- Con r4.py, en 6 de 198 escenarios {need} − 1000 ya alcanzaba. Ejemplo: tres deudas (préstamo de 866,480 al 34.57 % con mínimo 21,003; tarjeta de 12,151,281 al 0.52 % con mínimo 3,809; préstamo de 9,842,792 al 19.24 % con mínimo 111,041), avalancha: pide 52,000 y alcanza con 51,000.
- En todos los casos {need} sí terminó el plan con ese método, y la búsqueda siempre termina.

## Lo que revisé y está bien
- `weekAmount × días ÷ 7 ≤ freeCash` se cumple siempre por construcción: floor(7·floor(f/d)/1000)·1000·d/7 ≤ floor(f/d)·d ≤ f, con meses de 28 a 31 días y día de pago del 29 al 31. `paydays()` y el .ics usan el último día del mes en los meses cortos; el RRULE `BYMONTHDAY=28..N;BYSETPOS=-1` está bien.
- «Lo que te queda» en Tu plata = Hoy = recibo, en los 6 ejemplos, en ES y EN, a 320 px, sin desbordes ni errores de consola.
- `budget-save` guarda mínimos + lo de más (y nunca menos que los mínimos). El prellenado de «Cambiar mi pago» no es negativo. En Armá tu plan, al volver al paso 1 y agregar o quitar deudas o editar una, se conserva `wiz.more` y el total se recalcula.
- Respaldos sin `fund.log` o sin `tips` no se rompen (`fundLog()` devuelve []; `tipsMaybe` sale si no hay `tips`).
- Menor, sin cuenta aparte: el evento del día de pago solo se genera si hay deudas con saldo (`remindersICS` sale antes).
