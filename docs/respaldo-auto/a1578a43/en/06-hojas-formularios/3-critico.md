# 06-hojas-formularios · crítico (app en inglés, v7.49)

Reloj fijo **2026-09-30 10:00 America/Costa_Rica** (`page.clock`), Chromium 1194, `file://`, `locale=en-US`, datos de ejemplo «base» en inglés (mismo `common.py` del tester). Scripts `crit/c1.py`–`c4.py`, salidas `crit/c1.json`–`c4.json`, capturas en `crit/shots/`. Cero errores de consola en todas las corridas. No toqué el repo.

## Lo que nadie miró
El tester y el adversario se concentraron en **montos** (`num()` con comas y puntos) y en la mecánica de las hojas. Nadie probó: el campo **«Hours you work a month»**, el **día** escrito a la inglesa (en Ajustes y en «Change»), un **pago con un cero de más** en «I paid», la hoja en **horizontal / pantalla baja**, ni la tecla **Enter/return** y el autollenado del teclado del iPhone.

## Hallazgos nuevos

### 06-hojas-formularios-C1 · media · CONFIRMADO — «Hours you work a month» acepta 40 (una semana) o 1730 (un cero de más) sin decir nada; 1730 regala 3 logros para siempre
- **Dónde:** Settings, `sHrs` (`app/index.html:1867`; `settings-save` en 2039: `if(edited('sHrs'))S.hours=num('sHrs')||173;`). Sin pista debajo del campo y sin rango.
- **Repro (c1.py):** Settings → «Hours you work a month» → `40` (o `40 a week`) → Save. Otra corrida: `1730`.
- **Evidencia (c1.json):** con `40`: `S.hours=40`, la hora pasa de ₡8,382 a ₡36,250 y Today dice «447 h · ₡16,220,000 · at ₡36,250 an hour» (antes 1,935 h). Con `1730`: «19,352 h … at ₡838 an hour», aviso «New achievement: A month of your life» y `S.earned` suma `h173, h346, h519`; al volver a `173` los tres siguen ahí. Con `4`: «45 h … at ₡362,500 an hour».
- **Por qué en inglés:** en EE. UU. y el Reino Unido las horas se dicen por semana («40 hours a week»); 40 es la respuesta natural y divide la deuda en horas entre 4,3. La bienvenida protege el salario bajo con un aviso; este campo, que mueve la misma cuenta, no tiene nada.
- **Relación:** misma familia que 06-hojas-formularios-T1 (logros permanentes por un número mal escrito), pero otro campo y otra causa: aquí `num()` lee bien, lo que falta es un rango razonable. R8 no lo menciona.
- **Arreglo:** si el valor sale de un rango (por ejemplo < 80 o > 320 h al mes), mostrar un aviso antes de guardar, y una pista bajo el campo con el valor típico (173 = 40 h a la semana). Textos nuevos: Wilmer.

### 06-hojas-formularios-C2 · media · CONFIRMADO — «1st and 15th» como día de pago queda en el 31; «10/15» como día de cobro queda en el 31, sin error
- **Dónde:** Settings `sPay` (2039: `Math.min(31,Math.max(1,num('sPay')||1))`) y hoja «Change» de una deuda `dDue` (`debtSave`, 1800: `Math.min(31,Math.max(1,Math.round(num('dDue'))||1))`). `num()` junta todos los dígitos: «1st and 15th» → 115 → 31.
- **Repro (c1.py, c2.py):** Settings → «Day you get paid» → `1st and 15th` → Save. Debts → deuda → Change → «Due day (1–31)» → `10/15` → Save.
- **Evidencia:** `1st and 15th`, `15 & 30` y `15/30` → `S.payday=31`; la tarjeta dice «Free after essentials, debts, savings and yearly costs, until the 31st.» y el campo vuelve a mostrar «31». En la deuda, `10/15` → `due` 5 → **31**, la hoja se cierra como si todo estuviera bien. (`the 15th`, `Oct 15`, `15th of each month` sí dan 15.)
- **Por qué en inglés:** cobrar «on the 1st and 15th» es la forma más común de pago quincenal en EE. UU.; y las fechas se escriben mes/día. Armá tu plan ya rechaza el día fuera de 1–31 con «The due day goes from 1 to 31.» (`wz_err_due`); estas dos hojas no.
- **Relación:** R8-05 es el día con decimales; 04-tu-plata-C3 es el texto de la quincena. Esto es distinto: un texto normal que termina en el último día del mes.
- **Arreglo:** si el campo trae más de un número o da más de 31, no guardar y mostrar `wz_err_due` (ya existe en los dos idiomas). Para `sPay` con dos días, tomar el primero sería otra opción: decide Wilmer.

### 06-hojas-formularios-C3 · media · CONFIRMADO — «I paid» con un cero de más cierra la deuda y anota ₡5,580,000 de intereses sin avisar; «Extra money came in» sí avisa
- **Dónde:** `shPay`/`payConfirm` (1535-1543): lo que pasa del saldo se cuenta como intereses (`interest:cents(i+pr-k)`); la vista previa solo dice lo que baja.
- **Repro (c4.py):** Tarjeta BAC (saldo ₡620,000) → I paid → «Total amount paid» `6,200,000` (quiso 620,000) → Confirm payment.
- **Evidencia (c4.json, `crit/shots/c4-pay-typo-preview.png`, `c4-hist.png`):** vista previa sin aviso: «₡620,000 comes off Tarjeta BAC. That is 74 hours home.». Se guarda `{total:6200000, interest:5580000}`, sale «New achievement: One debt down» y el historial dice «Total paid ₡6,480,000 · Interest ₡5,616,000» y «To the debt ₡620,000 · interest ₡5,580,000». Para arreglarlo hay que deshacer desde la hoja de la deuda.
- **Contraste:** con el mismo monto de más, «Extra money came in» bloquea y explica: «Tarjeta BAC owes ₡620,000. Log ₡620,000 here and the other … on another debt.» (`extra_over`).
- **Relación:** R8 lo dejó en cobertura («Pago mayor que el saldo → el resto va a intereses, como dice el spec»). Está bien para unos colones de más; con un cero de más es un error de dedo que la app guarda como «intereses» sin decirlo. Lo reporto por lo que ve la persona, no por la regla.
- **Arreglo:** si el total pasa del saldo más intereses y póliza por más de un margen (por ejemplo, el mínimo del mes), mostrar un aviso en `pPrev` como `extra_over` antes de confirmar. Texto nuevo: Wilmer.

### 06-hojas-formularios-C4 · baja · CONFIRMADO (Chromium) — En horizontal o en pantallas bajas, Settings abre desplazada: el título y el idioma quedan fuera de vista
- **Dónde:** `openSheet` (1498) enfoca el primer `input` de toda hoja a los 300 ms. En Settings ese campo es «What I call you», debajo de Idioma y Tema, y el navegador desplaza la hoja hasta él.
- **Repro (c2.py):** viewport 667×375 y 568×320 (iPhone en horizontal) → Settings.
- **Evidencia (c2.json, `crit/shots/c2-land-568x320-settings.png`):** el `h3` «Settings» queda en y = −132 (667×375) y −162 (568×320); se ve «Your numbers» con el campo del nombre enfocado y el selector de tema cortado arriba. A 844×390 no pasa. En las otras hojas (deuda, I paid, gasto del año) la hoja cabe desplazando y «Save» se alcanza.
- **Duda:** en el iPhone, `focus()` dentro de un `setTimeout` normalmente no abre el teclado, pero el desplazamiento sí ocurre. Que abra el teclado en cada hoja: PLAUSIBLE.
- **Arreglo:** no enfocar solo en Settings cuando no viene `fo`, o enfocar sin desplazar (`focus({preventScroll:true})`). Cambia comportamiento: Wilmer.

### 06-hojas-formularios-C5 · baja · PLAUSIBLE — La tecla «return» del iPhone no hace nada en ninguna hoja, y «Name» de la deuda no apaga el autollenado
- **Dónde:** ningún campo de las hojas tiene `enterkeyhint` ni está dentro de un `<form>`; `dName` (1792) no tiene `autocomplete="off"`, a diferencia de `wName` en Armá tu plan (1660).
- **Evidencia medida (c3.json):** inventario: `sSal, sHrs, sEss, sPay, sFund, dName, dBal, dApr, dMin, dDue, dIns, pTotal, pInt, pIns, xAmt` → `autocomplete=null, enterkeyhint=null`. Enter en «Total amount paid»: `payments` 5 → 5, la hoja sigue abierta.
- **Lo PLAUSIBLE (sin iPhone):** Safari suele ofrecer «AutoFill Contact» en un campo etiquetado «Name», así que al anotar una deuda nueva el teclado sugiere el nombre de la persona. Y quien toca «return»/«Go» esperando guardar no ve nada.
- **Arreglo:** `autocomplete="off"` en `dName` (como `wName`) y `enterkeyhint="done"`; que Enter en el último campo pulse el botón principal es cambio de comportamiento: Wilmer.

## Probado sin defecto
- **Montos y nombres enormes a 320 px, día y noche, en dólares:** «Extra money came in» con `999,999,999,999` y la deuda «MyChaseSapphireReservedCreditCard2026» (sin espacios): el texto parte bien, `scrollWidth` 318 = `clientWidth`, nada fuera (c3.json). Lo mismo en I paid y Change.
- **Horizontal 844×390, 667×375, 568×320:** las hojas miden 90 vh, se desplazan y todos los botones de guardar se alcanzan (c2.json).

## Qué no probé
iPhone real (teclado, autollenado, «return»); respaldo con servidor; hojas de stickers y álbum (las revisó 05-progreso).

## Cómo llegué aquí
- **Supuse** que una persona angloparlante sin educación financiera piensa en horas por semana, cobra «the 1st and 15th» y escribe fechas mes/día. Por eso fui a los campos que no son montos, que es donde el tester no miró.
- **Pesé más** lo que cambia las horas o deja datos malos guardados sin aviso (C1, C2, C3) que lo de pantalla (C4, C5). Leí los títulos de R1–R10 y de las áreas 01–10 antes de reportar: la moneda está en 07, la quincena en 04-tu-plata-C3, el día decimal en R8-05, y el pago mayor que el saldo en la cobertura de R8 (por eso C3 dice por qué lo subo igual).
- **Dudas:** C3 choca con una regla del spec (lo que sobra va a intereses); lo planteo como aviso, no como bloqueo. En C4 no sé si en el iPhone aparece el teclado. C5 es PLAUSIBLE entero en lo que importa (Safari).
- **Sesgos:** abrí varias hojas con `page.evaluate` (`shDebt`, `shPay`) para ir rápido; en C1 y C2 usé el botón real de Settings y Save. Busqué hallazgos, así que pude inflar C1–C3; los tres se reproducen con valores medidos.
