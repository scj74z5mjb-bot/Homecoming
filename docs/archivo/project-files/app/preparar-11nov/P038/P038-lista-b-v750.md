# P038 · La lista b de la v7.50, contra la v7.114

## Para Wil

**Ejemplo (foto 9):** la Tarjeta debe ₡498,600 (ya le habías anotado un pago). En Deudas → Tarjeta → «Cambiar» borrás el saldo y tocás «Guardar». Queda en ₡0, sin aviso, y te da el sticker «Una deuda menos».

**Pregunta:** ¿Para la beta hacemos solo esto: si el saldo o la cuota quedan vacíos o en 0, no se guarda y sale el aviso que ya existe («Falta cuánto debés.» o «Falta el pago del mes.»)? Para dejar una deuda en ₡0 está «Ya pagué». Lo demás de la lista, después.

- **14** · Sí, solo eso. Sin texto nuevo.
- **15** · Nada para la beta; toda la lista después. Sigue pasando lo de la foto 9.

Elegí una. **Recomiendo 14.** En contra: quien quiera poner una deuda en ₡0 a mano ya no puede desde «Cambiar».

**Foto:** `9-deuda-en-cero.png` (lo que pasa hoy). 440×956, de día.

## Técnico (no va a Wil)

Medido en la v7.114 (`proto/v7114-int`, 42f013d2; `app/sw.js` dice `homecoming-v7.114`), Chromium 1243, reloj 11 nov 2026. No se cambió la app ni git.

### Respuesta corta
- De los 17 (10 textos y 7 cambios), **12 siguen vigentes** y **5 no**: 3 resueltos de otra forma (horas, largo de nombres, lo de más enorme), 1 ya no existe (el porcentaje era de `presupuesto.html`) y 1 no pedía cambio (el teclado).
- Ninguno de los 10 textos está en el diccionario.
- «Un monto que no se entiende no se guarda» ya está casi hecho desde la v7.60 (6l M): los campos de monto borran las letras mientras escribís, y se guarda lo que se ve.
- Lo que queda de esa pieza: **un campo vacío se guarda como ₡0.**

### El caso real, con toques (`foto_p038.py`, `medidas.json`)
Deudas → Tarjeta → «Cambiar» → borrar el saldo → «Guardar».
- Queda Tarjeta ₡0. Sin pregunta. La fila dice «Esta deuda ya está en cero.»
- «Debés en total» baja a ₡15,600,000.
- **El sticker «Una deuda menos» (`debt1`) sale solo si a esa deuda ya le anotaste un pago.** Con un «Ya pagué» de ₡140,000 antes (saldo ₡498,600): sale y se queda al corregir. Sin ningún pago (saldo ₡620,000): queda en ₡0 igual, sin sticker. El revisor midió lo mismo.
- Escribir «abc» o «0» da lo mismo (medido por el revisor, `rep_p038.json` y `rep_p038_conpago.json`).

### La propuesta, exacta
- En «Cambiar» de una deuda: **saldo vacío o 0 no guarda** y sale `wz_err_bal` («Falta cuánto debés.»). **Cuota vacía o 0 no guarda** y sale `wz_err_min` («Falta el pago del mes.»).
- **«0» tampoco guarda, salvo que la deuda ya estuviera en ₡0** (decisión de la coordinación; mismo criterio que `debtSave` ya usa en compras a cuotas, y `fable-cierre/decisiones.md` l. 29: «vacío o ₡0 muestra el error que ya existe»). Para dejarla en ₡0 está «Ya pagué».
- **La tasa y los días no entran:** no hay aviso que sirva tal cual. El de la tasa habla de «No la sé» y esa hoja no lo ofrece; el del día habla del día de la deuda. Quedan para después.
- Cambia lo que se ve: va al spec antes y lo aprueba Wil. La prueba la escribe otro.

### Otros casos medidos (abriendo la hoja por función; ver «Qué se hizo con toques»)
- Lo básico: «650 mil» → el campo muestra «650» → guarda ₡650 y da «Tres meses de ahorro». Vacío: de ₡800,000 a ₡0.
- Tasa (las letras se quedan a la vista): «diecinueve» → guarda 0 % (era 36 %).
- Día de pago en Ajustes: «15 y 30» → guarda 31. Vacío → 1.
- Salario, «1'000.000» puesto de un golpe: el campo muestra «1,000.00» y guarda ₡1,000.

Las letras solo entran pegando si el teclado es de números: **no comprobado en iPhone**. Un campo vacío pasa con cualquier teclado.

### P037 · un IBAN pegado
Medido por el revisor, no por mí: un IBAN pegado en el saldo y en el salario guarda ₡5,015,202,001,026,285,000 sin aviso. Según el código (`payConfirm`, v7.51), «Ya pagué» sí rechaza 20 dígitos o más; no lo volví a medir. Queda para después, dentro de b2-2 (el tope). `decisiones.md` l. 29 lo traía en la misma pregunta con la frase nueva «No entendí ese monto.»; aquí se separa para que la beta no lleve texto nuevo.

### Los 17, uno por uno

| # | Qué era | Hoy en la v7.114 | Estado |
|---|---|---|---|
| b2-1 | Aviso «No entendí ese monto» | En campos de monto ya no hay letras. Falta: vacío = ₡0, y tasa y días con letras | Vigente en parte |
| b2-2 | Aviso «monto demasiado grande» | Salario 999,999,999,999,999 se guarda. «Agregué» al ahorro 325,000,325,000 se guarda. P037 | Vigente |
| b2-3 | Salario fuera de rango | Salario ₡650 y ₡5 se guardan | Vigente |
| b2-4 | Horas de 1 a 744 | Ahora son horas a la semana, 1 a 112; con 200 o 744 el campo se sacude y no guarda (6o.3 e). Con «0», vacío y «abc» la hoja cierra callada y queda 173 al mes; «12abc» guarda 12 h (52 al mes) | Resuelto de otra forma (queda lo de las letras) |
| b2-5 | Póliza mayor que la cuota | Póliza ₡50,000 con cuota ₡40,000: guarda ₡40,000 sin decir nada | Vigente |
| b2-6 | Tasa de más de 100 % | 150 %, 1000 % y 3648 % se aceptan sin aviso | Vigente |
| b2-7 | Lo de más paga todo de una vez | El paso 2 ya dice «¿Escribiste el total? Aquí va solo lo que ponés además de ₡115,000.» y el paso 5 «con esto queda en cero» | Resuelto de otra forma |
| b2-8 | ¿Y si…? sin monto | Vacío: «Va a Tarjeta. El mes en que terminás todo no cambia.» | Vigente |
| b2-9 | ¿Y si…? subida fuera de 1–100 % | 1000 %: «Más al mes ₡14,500,000». «abc»: ₡0 | Vigente |
| b2-10 | ¿Y si…? gasto sorpresa enorme | ₡99,999,999,999: «Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.» No es cierto: el plan de hoy termina en 41 meses | Vigente |
| b2-11 | Nombres de 40 letras como máximo | Ya tienen tope de 40 (escribí 60, quedaron 40) | Resuelto |
| b2-12 | Stickers por error de dedo | Salario ₡650: 5 stickers de horas que se quedan al corregir a ₡650,000. Lo básico ₡800: «Tres meses de ahorro», se queda | Vigente |
| b2-13 | Mínimo mayor que el saldo | Mínimo ₡700,000 con saldo ₡620,000: Deudas dice «mínimo ₡700,000»; Hoy y «Pagos de este mes» piden ₡638,600 | Vigente (solo el rótulo) |
| b2-14 | El pago al mes sube y no baja | Mínimo ₡555,000 por error: pago al mes de ₡520,000 a ₡935,000. Corregido a ₡55,500: sigue en ₡935,000. Lo de más pasó de ₡84,500 a ₡499,500 | Vigente (hoy es a propósito: «nunca baja», 6l S D8) |
| b2-15 | Fechas viejas | «Ya pagué» y pago extra guardan 31 dic 1999. Una fecha futura pasa a hoy | Vigente |
| b2-16 | Porcentaje del presupuesto | Era de `presupuesto.html`; salió del sitio (6bl.5) | Ya no aplica |
| b2-17 | Teclado | No pedía cambio | Nada que decidir |

Los b1 (rechazos con textos que ya existen):
- **b1-1:** es la pieza de arriba.
- **b1-2** menos de ₡1: vigente. Bienvenida con «0,01»: pasa al paso siguiente. «Ya pagué» de ₡0.01 se guarda; el segundo dio «Dos de un solo». Pago extra de ₡0.01 dio el sticker del primer pago extra.
- **b1-3** día de pago raro en Ajustes: vigente («15 y 30» → 31, «0» → 1, «32» → 31). La bienvenida sí lo rechaza desde la v7.114.
- **b1-4** presupuesto: ya no aplica.

### Para después, en este orden
1. **b2-14:** el que más mueve números (₡415,000 de más al mes por un dedo). Cambia «nunca baja»: decide Wil.
2. **b2-12 y b2-3:** stickers regalados por un salario de ₡650.
3. **b1-2:** pagos de ₡0.01 que dan stickers. Usa un texto que ya existe.
4. **b2-2 con P037:** el tope y el IBAN pegado. Lleva frase nueva.
5. El resto: ¿Y si…?, tasa, días, póliza, fechas.

### Qué se hizo con toques y qué no
- **Con toques** (`foto_p038.py`): «Ya pagué» de Hoy, Deudas, la fila de la Tarjeta, «Cambiar», borrar el campo con el teclado, «Guardar».
- **Mezcla** (`sonda/`, la tabla de 16 campos y los puntos b): cada hoja se abrió llamando a su función (`shDebt`, `shPay`, `shIng`, `shSetField`, `shWhatIf`…); el texto se tecleó en el campo real y «Guardar» se tocó de verdad. Armá tu plan y la bienvenida: los pasos se pusieron por función; los campos y «Siguiente», con toques.
- «Pegado» en la tabla es `fill` de Playwright (el valor entra de un golpe), no el portapapeles.
- Datos de la tabla: los «Datos de ejemplo» de la app (`loadDemo('base')`), que ya traen pagos.

### No comprobado
- iPhone: todo es Chromium con teclado de compu. No sé qué deja escribir el teclado de números del iPhone en cada campo.
- Inglés y dólares.
- P037: no lo medí yo.
- Armá tu plan: solo póliza, tasa y lo de más.
- La quincena, «Anotar a mano» y los grupos del PRO.
- Lo que llega de un archivo o de otro teléfono (era la lista a).
- El aviso «Logro nuevo: Una deuda menos» se ve en la foto 9; la sonda no lo leyó como texto, el sticker sí quedó guardado (`debt1`).

### Archivos
- `foto_p038.py`, `medidas.json`, `9-deuda-en-cero.png`.
- `sonda/`: `sonda_p038.py` (tabla de campos, `salida_campos.json`), `sonda_p038b.py` (puntos b, `salida_b_*.json`), `sonda_c.py`.
- Guiones del revisor: `/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev/rep_p038*.py`, `rep_iban.py`.

## Cómo llegué aquí
- **Supuse** en la primera vuelta que el sticker salía siempre: usé los datos de ejemplo, que ya traen pagos. El revisor mostró que sin pagos no sale. Corregido.
- **Pesé más** lo que pasa con cualquier teclado (campo vacío) que lo que solo entra pegando.
- **Dudas:** el orden de «para después» es mío. b2-14 es regla aprobada («nunca baja»); puede que Wil la quiera así.
- **Sesgo:** prefiero rechazar al guardar antes que cambiar el teclado; no medí qué hace la gente en el iPhone.
- **Skills:** usé `design:ux-copy` para la pregunta y para elegir avisos que ya existen (aplica a medias: no escribí texto nuevo de interfaz). No aplicaban: `dataviz`, `artifact-design`, `data:*`, `snagly:form-fuzzing` (la sonda ya estaba hecha con las ayudas del repo).
- **Revisión:** pasó dos vueltas por revisor-entrega; esta versión trae los retoques de la segunda.
