# 06-hojas-formularios · tester con la app en inglés (v7.49)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)** con `page.clock`. Chromium 1194, contexto `locale=en-US`, 390×844 y 320×844, día y noche. Datos de ejemplo «base» cargados con `loadDemo('base')` y `S.lang='en'`. Scripts, JSON y capturas en esta carpeta (`t1.py`…`t8.py`, `shots/`). Cero errores de consola en todas las corridas.

## Hallazgos

### 06-hojas-formularios-T1 · alta · CONFIRMADO — En Settings, «900K», «1.2M» o «about 900 thousand» dejan el salario en ₡900 / ₡1.2 y regalan 5 logros para siempre
- **Dónde:** hoja Settings, campo «Take-home pay a month» (`app/index.html:2039`, `settings-save`: `const v=num('sSal');if(v>0)S.salary=v;`).
- **Repro (t5.py):** datos de ejemplo → Settings → escribir `900K` en «Take-home pay a month» → Save.
- **Evidencia:** `S.salary` = 900 (`1.2M` → 1.2). Today pasa a «3,117,844 h · ₡16,220,000 · at ₡5 an hour» y «Already back home 94,573 h» (`shots/t5-sal-900K.png`; con `1.2M`: «at ₡0 an hour», 2,338,383,333 h). Sale el aviso «New achievement: A month of your life». `S.earned` suma `h173, h346, h519, h1038, h2076`. Después de corregir a `900,000`, los cinco logros siguen ahí.
- **Relación:** misma causa que R8-01 y 01-bienvenida-T1 (`num()` bota las letras). Lo nuevo: el camino es Ajustes y el efecto es permanente, como R8-02. R8-02 dice «Salario y horas sí se protegen»: solo se protegen del 0, no de un número 1000 veces menor.
- **Arreglo:** si al limpiar quedan letras, no guardar y mostrar el error (se puede reusar `ob_err`, «Enter an amount above zero.», o uno nuevo). El mismo `numOk` que propone R8-02 sirve aquí.

### 06-hojas-formularios-T2 · media · CONFIRMADO — Quitar un gasto del año es un toque: sin confirmación y sin deshacer
- **Dónde:** hoja «Yearly cost», botón «Remove from my plan» (`app/index.html:2078`, `case 'yearly-remove'`), justo debajo de «Save».
- **Repro (t6.py, t7.py):** Money → un gasto del año (Marchamo) → Change → Remove from my plan.
- **Evidencia:** `S.yearly` pasa de `['Marchamo','Riteve','Regalos de diciembre']` a `['Riteve','Regalos de diciembre']`. La confirmación no se abre (`#confirm` cerrado) y no hay aviso con «Undo». Con una deuda, el mismo botón sí pregunta: «Remove Tarjeta BAC from your plan? This records no payment.» / «Remove» / «Cancel».
- **Por qué:** el spec (línea 83) dice que las confirmaciones destructivas usan la hoja propia (Cancel / Remove). Se pierde el monto, el mes y si ya se pagó.
- **Arreglo:** pasar por `ask()` como `debtRemove`. El texto de la pregunta es nuevo (ES y EN): lo aprueba Wilmer.

### 06-hojas-formularios-T3 · media · CONFIRMADO — Armá tu plan acepta una tasa escrita en palabras y la guarda como 0 %
- **Dónde:** Build your plan, paso 1, «Interest rate per year (%)» (`app/index.html:1597-1599`, `wizRead`): solo revisa que el texto no esté vacío (`aprTxt`); después `num('wApr')` da 0.
- **Repro (t8.py):** Build your plan → Start → Name `Visa`, owe `1,500,000`, rate `twenty`, minimum `75,000`, due `15` → Next.
- **Evidencia:** sin error; pasa al paso 2 con `{"name":"Visa","balance":1500000,"apr":0,…}`. Con el campo vacío sí sale «Add the rate. If you don't know it, tick “I don't know it”.». Una deuda al 0 % cambia el orden de avalancha y los intereses.
- **Relación:** R8-02 y R8-03 lo ven en «Cambiar» y en «Nueva deuda». Este camino es otro: Armá tu plan, que sí valida los demás campos.
- **Arreglo:** si la tasa trae letras o no se entiende, mostrar `wz_err_rate` (el texto ya existe).

### 06-hojas-formularios-T4 · baja · CONFIRMADO — «I paid» de un préstamo con póliza se abre con un error en rojo antes de escribir nada
- **Dónde:** `shPay` (`app/index.html:1541-1543`): la vista previa corre al abrir; la póliza viene prellenada (18000) y el total vacío cuenta como 0.
- **Repro (t4.py):** `shPay('d3')` (Carro, póliza ₡18,000) o Today → I paid con Carro.
- **Evidencia:** al abrir, sin tocar nada: «Interest and insurance cannot be more than the payment.» en rojo (`shots/t4-390light-carro-open.png`, igual a 320 de noche). Con la tarjeta, que no tiene póliza, sale «₡0 comes off Tarjeta BAC. That is 0 hours home.» (lo del ₡0 ya está en R8-07).
- **Arreglo:** no mostrar la vista previa ni el aviso mientras «Total amount paid» esté vacío. No cambia textos.

### 06-hojas-formularios-T5 · baja · CONFIRMADO — Un pago real menor que una hora dice «That is 0 hours home.»
- **Dónde:** `pay_preview` en «I paid» y en «Extra money came in» (`hrs()` redondea).
- **Repro (t2.py):** I paid en Préstamo Popular, total `1,000` → «₡1,000 comes off Préstamo Popular. That is 0 hours home.». En dólares, `$12.50` → «$13 comes off Tarjeta BAC. That is 0 hours home.».
- **Por qué:** la persona anota un pago de verdad y la app le dice que no trajo nada. El paso 4 de Armá tu plan tiene el mismo problema con otra frase (03-deudas-plan-T6).
- **Arreglo:** con menos de una hora, decir «less than an hour» (texto nuevo, ES y EN; lo aprueba Wilmer).

### 06-hojas-formularios-T6 · baja · CONFIRMADO — En «Change» de una deuda, el día de pago tiene el teclado decimal y no el numérico
- **Dónde:** `app/index.html:1797`: `field('dDue',t('f_due'),d.due,'inputmode="numeric"')`. `field()` ya pone `inputmode="decimal"` (1533), así que el atributo queda repetido y gana el primero.
- **Evidencia (t2.json, `debt_form`):** `{"id":"dDue","im":"decimal"}`. En el iPhone sale el teclado con punto decimal para un día del 1 al 31, y deja escribir `15.5` (así se llega a R8-05).
- **Arreglo:** que `field()` acepte el `inputmode` como parámetro, o no poner el suyo cuando `extra` ya trae uno.

### 06-hojas-formularios-T7 · baja · PLAUSIBLE — Cuatro campos de monto usan `inputmode="numeric"`: en el iPhone no se pueden escribir centavos
- **Dónde:** `onbIn` (1267), `wBudget` (1668), `wFund` (1670) y `agui` (1414). Los demás montos usan `decimal`.
- **Por qué:** en iOS, `numeric` muestra solo dígitos, sin punto ni coma. Con la moneda en $, € o £ (lo más probable para quien usa la app en inglés), la deuda de la bienvenida o lo de más al mes no se pueden escribir con centavos, mientras que «I paid» sí deja. No lo pude ver en un iPhone: lo saco de cómo funciona iOS.
- **Arreglo:** `inputmode="decimal"` en esos cuatro, igual que el resto. Cambia el teclado: lo decide Wilmer.

### 06-hojas-formularios-T8 · baja · CONFIRMADO — La tasa tiene cuatro nombres en inglés, y el recibo manda a un «Essentials» que no está escrito así
- **Evidencia (t1_390.json, t5.json):** «Annual rate %» (hoja «Change» de la deuda), «Interest rate per year (%)» (Armá tu plan), «Yearly rate» (hoja de la deuda) y «rate 36% a year» (You owe in total). En «Until payday» el pie dice «Tap “Change” on “Essentials” to fix it.», pero la fila dice «Essentials (your estimate)».
- **Relación:** complementa 03-deudas-plan-T4 (la póliza con tres nombres) y 03-deudas-plan-T2 (a los préstamos se les dice «minimum»).
- **Arreglo:** un solo nombre, por ejemplo «Interest rate (per year)», y citar la fila tal cual se ve. Son textos visibles: los aprueba Wilmer.

## Ya reportado, visto igual en inglés (no lo cuento otra vez)
- **Nombres de ejemplo en español** con la app en inglés («Tarjeta BAC», «Préstamo Popular», «Carro», «Regalos de diciembre») en todas las hojas: R6-03 / 02-hoy-T1.
- **Vista previa «₡0 … 0 hours home» con el campo vacío y Guardar que no dice nada:** R8-07.
- **Montos con decimales que se redondean al mostrarse:** `50,000.50` → «₡50,001 comes off…»; `$12.50` → «$13»: R1-03 y 04-tu-plata-T4.
- **Arrastrar desde un campo cierra la hoja sin guardar:** R7 lo da por correcto. Lo medí igual: arrastrar 120 px desde «Take-home pay a month» cierra Settings.
- **Pastillas «Change» chicas (62×22 px en inglés):** R7-07.
- **«Yearly costs → Change» cierra el recibo y lleva a Money, y atrás no lo vuelve a abrir:** en la cobertura de R7.
- **Frases raras:** «Its details», «Set aside a month» (04-tu-plata-T2); «Tarjeta BAC owes ₡620,000…» (03-deudas-plan-T4); «New achievement: Your plan built» (03-deudas-plan-T4).
- **Montos con «¢»/«k»/palabras:** R8-01 y 01-bienvenida-T1. T1 y T3 son caminos nuevos de la misma causa, con otro efecto.

## Revisado sin defecto
- **Números escritos a la inglesa** (`num()`, t2.json): `1,500.50`→1500.5, `$1,500.50`, `₡1,500.50`, `1,234,567.89`, `150,000.00`, `0.5`, `.75`, `24.99`, `1,000.5`, `USD 1,500`→1500, `1 500.50`→1500.5, `$ 2,500`. Guardados de punta a punta: I paid (`25,000.50` / `4,250.25` → total 25000.5, interés 4250.25, saldo 599,249.75), Settings (`1,250,000.75`, horas `173.5`), Change de deuda (`480,000.40`, `36.48`, `24,000.5`), gasto del año (`120,000.00`), ahorro (`10,000.25`), lo de más al mes (`15,000`), Armá tu plan (`1,500,000.50`, `75,000`, día `15th`→15). Ambiguos: `2.000`→2000 y `7.500`→7500 (lectura tica; para tasas ya está en R8-10), `1,50`→1.5.
- **Etiquetas:** todos los campos de las 14 hojas tienen etiqueta (`label for`) en inglés. Único placeholder: «BAC card, loan, car…». Fecha en formato de EE. UU. (`09/30/2026`). `html lang="en"` en todas las hojas.
- **Mensajes de error en inglés:** «You can't use more than you have saved (₡1,800,000).», «That does not look like a code or a key. The code has 10 characters and the key 32.», «Add how much you owe.», «Add the rate…», «Add the monthly payment.», «The due day goes from 1 to 31.». Todos dentro de pantalla a 320.
- **Confirmaciones en inglés:** quitar deuda, deshacer ahorro («Undo +₡60,000? Your savings go back to how they were.»), borrar todo, cargar ejemplo. Botones «Remove/Undo/Erase/Load the sample» y «Cancel» sin cortar a 320 ni a 390.
- **Filas de dos campos** (Change de deuda, I paid del préstamo, Settings, gasto del año, Armá tu plan): inputs alineados abajo y del mismo alto (48 px) a 390 y 320, también cuando la etiqueta ocupa 2 líneas («Insurance and charges included»).
- **Nada fuera de pantalla** en 25 hojas × día/noche × 390/320 (t1_390.json, t1_320.json).
- **«Change» en «Until payday»:** cada pastilla abre la hoja correcta con el foco en el campo exacto (`sSal`, `eEss`, `bAmt`, `sFund`), y atrás vuelve al recibo.
- **Arrastrar para cerrar** (toques reales por CDP): 150 px cierra solo la hoja de arriba (Change → deuda → total → cerrada); 60 px no cierra; con el contenido desplazado no cierra. Atrás del navegador: deuda → total → cerrada.

## No cubierto
- iPhone real: teclados (`inputmode`), gesto de borde, arrastre con inercia.
- Respaldo con servidor (solo el error de formato del código).
- Hojas de stickers y álbum (`shStk`), y la hoja «¿Y si…?» por dentro (la cubre 03).

## Cómo llegué aquí
- **Supuse** que quien usa la app en inglés escribe los números como en EE. UU. (`1,500.50`), usa «K/M» o palabras, y es más probable que use $ que ₡. Por eso probé `num()` con esa tabla y guardé de punta a punta en cada hoja.
- **Pesé más** lo que deja un daño permanente (T1: logros que no se van) o borra datos sin preguntar (T2) que las frases. Leí los títulos de R1–R9 y de los testers 01–05 antes de escribir, y dejé fuera o marqué como relacionado lo que ya estaba.
- **Dudas:** T7 es PLAUSIBLE porque no tengo un iPhone. En T1 no sé si Wilmer prefiere entender «K/M/mil» o rechazar el texto. En T2 puede ser una decisión vieja (quitar gastos sin preguntar), pero choca con la línea 83 del spec.
- **Sesgos:** abrí las hojas con `page.evaluate` (`shPay`, `shDebt`…) para cubrir todo rápido. Eso no crea entradas de historial; por eso probé atrás y arrastrar aparte, tocando de verdad. El detector de español marca los nombres de los datos de ejemplo, que ya están reportados.
