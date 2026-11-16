# Arreglos para dos hallazgos de «persona nueva» (v8) · 14 nov 2026

Sale de `revision/2026-11-14-v8-persona-nueva.md`, puntos 5 y 6. Maqueta: una capa (`pn.css`, `pn.js`) inyectada con Playwright sobre la v8 real (`wv8/app`, puerto 8201). **No se tocó la app. Nada de git.** Todo es Chromium: **no comprobado en iPhone ni en Safari.**

**Recomiendo:**
- **(a) A2, la arriesgada:** antes de armar el plan, Hoy no tiene tarjeta de pago. Arriba van tus horas y un solo botón, «Armá tu plan». Quita la fecha inventada, el recordatorio con día inventado y el pago «pendiente» que la persona tal vez ya hizo.
- **(b) B1, la ordenada:** el símbolo de la moneda dentro de cada campo de monto, como ya lo tiene «Ya pagué». Arregla el lugar exacto donde pasó el error, sin texto nuevo y sin adelantarse a la idea de colones y dólares, que sigue sin decidir.

Datos de las capturas: Dani (le llegan ₡520,000; debe ₡2,480,000 = tarjeta de ₡680,000 + préstamo de ₡1,800,000; paga ₡74,000 al mes) y Jordan (inglés; ₡1,428,000; una tarjeta que él piensa en dólares: 3,200). Reloj fijo: 11 nov 2026, 10:00, Costa Rica.

---

## (a) Una fecha de pago que la persona nunca dio

### Diagnóstico (código + pantalla)

Código leído en `idx-v8-leer.html` (los números de línea son de ese archivo, no de `app/index.html`).

- **Dónde se guarda el 15:** `onbFinish()`, línea 3443. La deuda de la bienvenida nace así: `{name:t('ob_debt_name'), type:'loan', onb:true, balance, apr:20, aprAssumed:true, min, due:15, ins:0}`. El 15 y el 20 % son fijos. Comprobado en pantalla: después de la bienvenida por el camino real, `S.debts[0].due === 15`.
- **La bienvenida nunca pregunta ese día.** Pregunta cuánto debés, cuánto pagás al mes, cuánto te llega y el «Día de pago» (`f_payday`, el día que te pagan a vos) y tus horas. El día que *vos* pagás no se pide.
- **Frases que pintan el día:**

| Pantalla | Función | Clave | Español | Inglés |
|---|---|---|---|---|
| Hoy, tarjeta grande | `vToday` | `focus_body` + `date_dm` | «Toca pagar el {date}.» · «{day} de {month}» | "Due on {date}." · "{month} {day}" |
| Hoja «Pagos de este mes» y «Cuánto va a cada deuda» | `shMonth`, `vDebts` | `due_on` | «toca pagar el {day}» | "due on the {day}" |
| Deudas: fila, carrusel y cuotas | `debtsBlock`, `dcarCard`, `cuoNextEnd` | `due_day` | «toca pagar el {day}» | "due on the {day}" |
| Hoja de la deuda | `shHist` | `dv_due` | «Día que toca pagar» | "Day the payment is due" |
| Formularios | `renderWiz`, `shDebt` | `f_due`, `wz_cuo_due_l` | «Día que toca pagar», «¿Qué día te la cobran?» | "Day the payment is due", "What day are you charged?" |
| Calendario (.ics) | `remindersICS` | `rem_title` | «Pagar {name}» | "Pay {name}" |

- **Es peor que una frase:** el botón «Recordármelo en el calendario» de esa misma tarjeta baja un `.ics` con `RRULE:FREQ=MONTHLY;BYMONTHDAY=15` y `SUMMARY:Pagar Todas mis deudas` (lo leí llamando a `remindersICS()` en la página; no lo abrí en un calendario). El día inventado se iría al calendario del teléfono, todos los meses.
- **En Deudas también sale:** la fila dice «₡74,000 al mes · 20% · toca pagar el 15» (captura `capturas/c-a-es-deudas.png`).
- **¿Qué pasa hoy con una deuda sin día?** No existe.
  - Armá tu plan (paso 1) lo exige: sin un día de 1 a 31 sale `wz_err_due`, «El día que toca pagar va del 1 al 31.».
  - La hoja «Agregar una deuda» de Deudas (`shDebt` / `debtSave`) trae el campo con un **1 ya escrito** y, si queda vacío o raro, lo fuerza a 1–31 sin avisar. Es otra fecha que la persona no dio. Leído en el código; no lo reproduje en pantalla.
  - El motor ordena los pagos del mes por `d.due` (`monthPayments`), y lo usan `dueBeforePayday`, `dueIn`, `cuoEnd` y el calendario. Lo que llega de otro teléfono o de un archivo se rechaza si `d.due` no es un número (`okShared`, `okFile`).
- **La app ya trata distinto a esa deuda:** con `isOnbDebt(d) && needsPlan()` se apagan «¿Ya pagaste?» (`ypRows`), `ypMes` y `payAsk`. O sea, el código ya sabe que antes del plan esa deuda es un total, no un pago con fecha. Hoy es la única pantalla que no se enteró.
- **La familia («pendiente» algo ya pagado):** Hoy pinta como pendiente todo lo que no tenga un pago anotado este mes (`monthPayments().filter(x=>!x.paid)`). No mira si el día ya pasó ni si la persona entró hoy por primera vez.

**Reproducido** (bienvenida desde cero, toques y teclado reales): en español, «TU PRÓXIMO PAGO ₡74,000 · Todas mis deudas · Toca pagar el 15 de noviembre.» (`capturas/c-a-es-hoy.png`); en inglés, "YOUR NEXT PAYMENT ₡190,000 · All my debts · Due on November 15th." (`capturas/c-a-en-hoy.png`). De paso: con el teléfono en inglés (`locale en-US`) la app arranca en español.

### Salidas consideradas y lo que cuesta cada una

| # | Salida | Cuesta | ¿Quita el error? |
|---|---|---|---|
| 1 | **Hoy (y Deudas) no dicen día ni ofrecen recordatorio mientras la deuda sea la de la bienvenida.** | Una regla de pantalla en 5 funciones. Sin texto nuevo. No toca el motor: el 15 sigue guardado, pero nadie lo ve. | Sí. Deja el pago «pendiente». |
| 2 | **Antes del plan, Hoy no tiene tarjeta de pago:** horas arriba y un botón, «Armá tu plan». | Cambia qué enseña Hoy antes del plan (decide Wil con el hilo de la app). «Ya pagué» queda en «Anotar». Hay que rehacer el paso 1 del recorrido de Hoy. Sin texto nuevo. | Sí, y también lo de «pendiente» antes del plan. |
| 3 | Pedir el día en la bienvenida (paso 2, al lado del monto, con `f_due`). | Un campo más en una bienvenida que hoy es corta. La pregunta es por «todas juntas»: quien tiene dos deudas no tiene *un* día y lo inventa. Quedan dos «días» seguidos (el que pagás y el que te pagan), y el informe ya vio que se confunden (2 de 4). | A medias: cambia quién inventa. |
| 4 | Guardar la deuda de la bienvenida sin día (`due` vacío). | Lo más caro: orden del motor, `dueBeforePayday`, validación de lo que llega, respaldo entre teléfono viejo y nuevo, `mathcheck`. No hace falta: la marca `onb:true` ya dice lo mismo. | Sí, pero por el camino largo. |
| 5 | La línea de la fecha se vuelve puerta: «Día que toca pagar ›» abre la hoja en ese campo. | Texto que existe. Pero sigue pidiendo un día para un total de varias deudas, y agrega una tarea a una pantalla que ya tiene «Armá tu plan». | A medias. |
| 6 | Decir el mes y no el día: «Toca pagar en noviembre.» | TEXTO NUEVO. Sigue afirmando un pago pendiente. | A medias. |
| 7 | (Familia, ya con plan) Al guardar una deuda cuyo día ya pasó este mes, preguntar «¿Ya pagaste?» con la mecánica que ya existe (6bo.2). | Es regla de la app, no de pantalla. Fuera de este encargo: lo dejo anotado para App. | Es lo único que arregla el caso de F y de I. |

**Elegidas: la 1 (ordenada, A1) y la 2 (arriesgada, A2).**

### A1 · Ordenada: «Sin fecha hasta armar el plan»

Imagen: `a1-sin-fecha.png`. Además: `a1-noche-320-ingles.png`.

- Qué cambia: en la tarjeta grande de Hoy se van la línea «Toca pagar el 15 de noviembre.» y la puerta «Recordármelo en el calendario ›». En Deudas, la fila pierde «· toca pagar el 15» (`capturas/p-a1-es-deudas.png`). Todo lo demás queda igual. La franja queda 80 px más corta.
- Texto: **ninguno nuevo.** Se dejan de pintar `focus_body`, `rem_btn_one` y el pedazo `due_day` de la fila. Se quedan `eb_next`, el nombre (`ob_debt_name`) y `paid_btn`.
- **Es un retoque para la captura; al construirlo cambia esta regla:** si `isOnbDebt(d) && needsPlan()`, `vToday`, `debtsBlock`, `dcarCard` y `shHist` no pintan el día, y `remindersICS` no escribe esa deuda. La matemática no cambia.
- No retoqué en la maqueta: el carrusel de Deudas ni la fila «Día que toca pagar 15» de la hoja de la deuda.

### A2 · Arriesgada: «Primero tus horas»

Imagen: `a2-primero-el-plan.png`. Además: `a2-noche-320-ingles.png`.

- Qué cambia: mientras solo exista la deuda de la bienvenida, la franja de Hoy no es un pago. Es el número que hace distinta a la app, grande: «825 h · TU DEUDA, EN HORAS DE TRABAJO · unos 5 meses de trabajo». Debajo, el único botón albaricoque, «Armá tu plan», y su frase. La cajita de horas y el paso 01 suben a la franja; no se repiten abajo. El pago, la fecha y el calendario aparecen cuando la persona arma el plan y da los días.
- Toques (clics reales en la maqueta): el número abre la misma hoja que la cajita de hoy («Lo que debés, deuda por deuda»); el botón abre Armá tu plan («Vamos paso a paso»).
- Cifras: «825 h» y «unos 5 meses de trabajo» salen del nodo `#hoursCard` que la app ya pinta. Ninguna cuenta nueva.
- Texto: **ninguno nuevo.** `eb_hours` («Tu deuda, en horas de trabajo» / "Your debt, in hours of work"), `h_months` («unos {m} meses de trabajo» / "about {m} months of work"), `st_plan_t` («Armá tu plan» / "Build your plan"), `st_plan_b` («Anotá tus deudas una por una y elegí cómo pagarlas. Unos 5 minutos.» / "Write down your debts one by one and choose how to pay them. About 5 minutes.").
- **Es un retoque para la captura; al construirlo cambia esta regla:** con `needsPlan()` y solo la deuda de la bienvenida, `vToday` no arma la tarjeta del pago (ni «Ya pagué» ni recordatorio): arma las horas y el botón del plan. **Eso cambia qué cuenta como pago pendiente en Hoy antes del plan: lo decide Wil con el hilo de la app.** El motor y las cuentas quedan igual; «Ya pagué» sigue en «Anotar».

### Crítica de mis propuestas de (a)

- **A1 deja la mitad del problema.** «TU PRÓXIMO PAGO ₡74,000» sin fecha abre una duda nueva: ¿próximo cuándo? Y el botón «Ya pagué» sigue invitando a anotar un pago que quizá ya hizo antes de bajar la app (es el punto 2 del informe: el saldo baja dos veces).
- **A2 repite el número.** La bienvenida termina en «825 h» y Hoy abre con «825 h». Puede leerse como continuidad o como «¿y qué más?».
- **A2 pone la deuda en grande todos los días** hasta que la persona arme el plan. Hoy ya está, pero pequeña. Con el tono «sin juicios» de la app, esto hay que verlo con personas. No lo probé.
- **A2: el número se puede tocar y no lo parece** (no lleva «›»). Si se quiere la puerta a la vista, hay que dibujarla.
- **A2: la lista de pasos arranca en 02** y dice «0 de 4 listos». El 01 está arriba, pero nadie lo dice.
- **A2: la cajita «Hasta tu día de pago» queda sola** y se ve huérfana.
- **A2: quien nunca arme el plan nunca ve su pago en Hoy.** Es a propósito, pero es un cambio de fondo.
- **A2: el recorrido de Hoy** (paso 1 de 4) ilumina la cajita de horas, que ya no está ahí. No lo comprobé: en las capturas el recorrido se cerró antes.
- **Ninguna de las dos arregla el caso de F y de I** (deuda ya con su día, el día ya pasó, la persona ya pagó). Eso es la salida 7.

---

## (b) Dólares guardados como colones, sin aviso

### Diagnóstico (código + pantalla)

- **Dónde se pinta el símbolo:** `money()`, línea 3144: `S.cur||'₡'` + el número con comas. Toda cifra de la app pasa por ahí.
- **Qué hace la fila «Moneda» de Ajustes:** `door('cur-sheet', t('set_currency'), …)` abre `shCurrency()`: cinco fichas (₡ $ € £ MX$) y `currency_hint`, «Solo cambia el símbolo. No se convierte nada.» / "Only the symbol changes. Nothing is converted.". Tocar una hace `S.cur=…; save(); render()`. Comprobado en pantalla: ₡5,632,000 pasa a $5,632,000; el número guardado no cambia.
  - **Ojo: no es *solo* el símbolo.** Con «$» también cambia la tasa que se supone con «No la sé» (`RATE_CAP`: 36.48 → 30.11; lo vi en pantalla con `capRate()`), el redondeo (céntimos en vez de colones enteros) y se apaga pegar avisos del banco (`pf_onlycrc`). La frase de la hoja se queda corta.
- **Nunca se pregunta:** `onbFinish()` copia `S.cur||'₡'`. La fila está dentro de «Preferencias», en Ajustes.
- **Campos donde se escribe un monto** (`data-amt`), y si enseñan la moneda:

| Dónde | Campo | ¿Enseña la moneda? |
|---|---|---|
| Bienvenida, pasos 1 a 3 | `onbIn` | **Sí, en el rótulo:** «Monto (₡)» / "Amount (₡)". El paréntesis se arma en el código (`ob_amount` + el símbolo), no viene del diccionario. |
| Armá tu plan, paso 1 | `wBal` «¿Cuánto debés hoy?», `wMin` «Pago mínimo del mes», `wIns` | **No.** Aquí le pasó a Jordan. |
| Armá tu plan, pasos 2 y 3 | `wBudget`, `wFund` | Sí, en el rótulo: «Monto (₡)». |
| Armá tu plan, paso final | `wMore5` | No lo miré en pantalla. |
| Hoja «Ya pagué» | `pTotal` | **Sí, dentro del campo** (`.yp-amt`). Es el único. |
| Las demás hojas | `dBal`, `dMin`, `dIns`, `bAmt`, `xAmt`, `fAmt`, `yAmt`, `eEss`, `sSal`, `sAgui`, `wAmt`, `pInt`, y las del PRO | No (leído en el código; en pantalla solo miré las de arriba). |

**Reproducido** (inglés, camino real): bienvenida → paso 01 → Armá tu plan → paso 1: «Credit card», 3,200 en "How much do you owe today?" → «Already written down: Credit card · ₡3,200» (`capturas/c-b-en-plan-campo.png`, `capturas/c-b-en-plan-guardado.png`). La hoja de Ajustes: `capturas/c-b-en-ajustes-moneda.png`.

### Salidas consideradas y lo que cuesta cada una

| # | Salida | Cuesta | ¿Quita el error? |
|---|---|---|---|
| 1 | **El símbolo dentro de cada campo de monto** (el patrón de «Ya pagué»). | Un componente para unos 22 campos. Se va el «(₡)» de 3 rótulos. Sin texto nuevo. Roza «formato de montos» solo mientras se escribe. | Sí donde pasó: nadie escribe «3,200» al lado de un «₡» creyendo que son dólares. No dice qué hacer con los dólares. |
| 2 | **La moneda es un botón en el primer monto de la bienvenida** y abre la hoja «Moneda» que ya existe (incluye la 1). | Una decisión más, a la vista, en la primera pregunta de plata. Abre «$», un modo menos probado. Se adelanta a la idea de «la moneda de tu casa» (propuesta del 2 oct, punto 4, sin decidir). | Sí, y además le dice a la persona que hay una sola moneda. |
| 3 | Preguntar la moneda en un paso propio de la bienvenida. | Un paso más para todos por un caso de pocos. TEXTO NUEVO. | Sí, caro. |
| 4 | Preguntarla solo en inglés. | Supone que inglés = dólares. En Costa Rica hay carros y casas en dólares de gente que usa la app en español. Regla escondida. | No para ellos. |
| 5 | Avisar cuando el monto «huele» a dólares (una deuda de menos de ₡10,000), como ya hace `ob_warn_low` con el salario. | TEXTO NUEVO. Umbral a ojo. No avisa con un carro de 32,000. | A veces. Sirve de complemento. |
| 6 | La palabra en vez del símbolo: «en colones». | TEXTO NUEVO por moneda y por idioma. Más texto en cada campo. Es lo único que entiende quien no conoce el «₡» (el informe dice que «¢» se lee «centavos» en EE. UU.). | Sí, con más texto. |
| 7 | Deudas con su propia moneda y tipo de cambio. | Es la idea del 2 oct: «No se implementa todavía». | Fuera de alcance. |

**Elegidas: la 1 (ordenada, B1) y la 2 (arriesgada, B2).**

### B1 · Ordenada: «El símbolo dentro del campo»

Imagen: `b1-simbolo-en-el-campo.png`. Además: `b1-noche-320-espanol.png`.

- Qué cambia: todo campo de monto lleva el símbolo adentro, a la izquierda, del tamaño de lo que se escribe y en gris. En la bienvenida y en los pasos 2 y 3 de Armá tu plan el rótulo queda «Monto», sin «(₡)».
- Texto: **ninguno nuevo.** `ob_amount` («Monto» / "Amount") tal como está en el diccionario.
- Al construirlo: es un componente de campo, no una regla. Lo guardado y `money()` no cambian. En la maqueta envolví el campo con JS; en la app tiene que ser el mismo patrón de `.yp-amt`.
- **Roza la instrucción de la moneda:** enseña el símbolo dentro del campo mientras se escribe. No convierte nada ni cambia cómo se guardan o se pintan los montos. Wil tiene que saberlo.

### B2 · Arriesgada: «La moneda se elige donde se escribe»

Imagen: `b2-moneda-en-el-primer-monto.png`. Además: `b2-noche-320-espanol.png`.

- Qué cambia: todo lo de B1, y en el primer monto de la bienvenida el símbolo es un botón de 44 px («₡» con una flechita, dibujada con una línea). Tocarlo abre la hoja «Moneda» de Ajustes, igual que hoy. La fila de Ajustes se queda.
- Comprobado en la maqueta (Chromium): la hoja abre encima de la bienvenida; al tocar «$» cambia el símbolo del campo; lo que la persona ya había escrito no se pierde; al volver a «₡» y cerrar, sigue ahí.
- Texto: **ninguno nuevo.** `set_currency` («Moneda» / "Currency": título de la hoja y nombre del botón para el lector de pantalla), `currency_hint`, y el botón de la hoja con `ob_back` («Atrás» / "Back").
- Al construirlo cambia una regla: la hoja «Moneda» se puede abrir desde la bienvenida (hoy solo desde Ajustes).
- **Roza más la instrucción de la moneda:** pone a escoger moneda en la primera pantalla. No convierte ni cambia el formato, pero invita a usar «$», y eso mueve la tasa supuesta y el redondeo (ver diagnóstico).

### Crítica de mis propuestas de (b)

- **Ninguna resuelve el caso de Jordan completo.** Él tiene una tarjeta en dólares y un carro en colones. La app tiene una sola moneda. B1 y B2 solo evitan que escriba dólares creyendo que la app los entiende; la cuenta a colones la sigue haciendo él, y nadie se lo dice.
- **B1: un «₡» gris puede pasar de largo**, y a quien no conoce el signo no le dice nada. Es más visible que hoy (no hay nada), pero no es un aviso.
- **B1: campos con símbolo y campos sin símbolo en la misma fila** (el pago y el día). Es correcto, pero se ve desparejo.
- **B1: el campo pierde unos 20 px de ancho útil.** A 320, con ₡680,000 cabe (lo vi). Con un monto de ocho cifras en una fila de dos campos no lo probé.
- **B2: el botón con flechita parece un selector de país.** Es un control más en la primera pregunta de plata, contra «la simpleza».
- **B2: cinco monedas (€, £, MX$) en la bienvenida de una app para Costa Rica** es ruido. Y un toque equivocado en «$» cambia toda la app sin preguntar.
- **B2: «Solo cambia el símbolo» no es del todo cierto** (tasa supuesta, redondeo, avisos). Mandar a más gente a esa hoja hace más visible esa frase.
- **B2: el botón de la hoja dice «Atrás»**, que en la bienvenida se confunde con «‹ Atrás» del paso.

---

## Recomendación y por qué

- **(a) A2.** A1 quita la mentira; A2 quita la causa: antes del plan la app no sabe fechas, así que no debería jugar a calendario. Además ordena Hoy el primer día (un número, un botón) y usa una excepción que el código ya tiene (`isOnbDebt && needsPlan`). Si Wil no quiere tocar qué es «pendiente» antes de la beta, A1 es segura y se puede hacer primero: A2 la contiene.
- **(b) B1.** Es el cambio más chico que quita el error donde pasó, y no abre una puerta hacia una hoja que la idea de colones y dólares va a rediseñar. B2 queda lista para cuando esa idea se decida. Le llevo la contraria al pedido de «riesgo» solo aquí: el riesgo de B2 no es de diseño, es de producto (qué significa «$» en la app), y esa decisión todavía no existe.

## No comprobado

- **iPhone y Safari: nada.** Todo es Chromium con tacto simulado.
- Con personas: ninguna de las cuatro propuestas. Que Jordan *vea* el «₡» gris es una suposición.
- Anchos 360, 375, 390, 393, 402, 414 y 430. Vi 440 y 320, de día; de noche solo 440.
- A2: el recorrido de Hoy, «reducir movimiento», el carrete del número, y Hoy después de anotar un pago desde «Anotar» sin plan.
- A1: el carrusel de Deudas, la hoja de la deuda y el `.ics` ya sin esa deuda.
- B1/B2: las hojas (deuda, ahorro, gasto del año, lo básico, salario, ¿Y si…?, PRO) y el paso final de Armá tu plan. En pantalla solo vi la bienvenida y los pasos 1 de Armá tu plan. Teclado del iPhone, pegar un monto, lector de pantalla.
- B2: recargar la página con la hoja abierta en la bienvenida; el gesto de atrás.
- Contraste medido con herramienta: no. Usé tokens que la v8 ya usa juntos (gris `--cr-muted` sobre `--cr-block`; índigo `--cr-indigo` sobre `--cr-celeste`).
- No corrí `medir.js` ni la prueba de «todo con su espacio»: este encargo no lo pedía y no dio el tiempo. Las capturas las miré una por una.
- Revisión independiente (`revisor-entrega`): no pasó por ella; el encargo pedía trabajar solo. Le toca al hilo de diseño.

## Archivos

- Imágenes finales: `a1-sin-fecha.png`, `a2-primero-el-plan.png`, `b1-simbolo-en-el-campo.png`, `b2-moneda-en-el-primer-monto.png`; y de noche, a 320 y en el otro idioma: `a1-noche-320-ingles.png`, `a2-noche-320-ingles.png`, `b1-noche-320-espanol.png`, `b2-noche-320-espanol.png`.
- Capa: `pn.css`, `pn.js` (`<html data-pn="a1|a2|b1|b2">`). Arnés: `h.js` (puerto 8201), `camino.js` (la bienvenida con toques reales).
- Scripts: `propuestas.js` (todas las capturas; `corrida.json` y `corrida-brec.json` guardan lo que imprimió), `ajustes.js`, `como-esta.js`, `imagenes.sh`. `explora*.js` son de exploración.
- Capturas sueltas: `capturas/` (`c-` = como está, `p-` = propuesta, `x-` = exploración).
- Skills: usé `design:design-critique` para la crítica. No apliqué `artifact-design` ni `dataviz` (no hay página ni gráfico).

## Cómo llegué aquí

Supuse que el error de (a) es de Hoy y no del dato: por eso no propongo guardar la deuda sin día. Supuse que ver «₡» junto a lo que se escribe alcanza para frenar a alguien que piensa en dólares; no lo sé. Mi duda más grande es A2: quita «Ya pagué» de la primera pantalla del primer día, y no sé cuánta gente anota un pago antes de armar el plan. Sesgo: hice las cuatro propuestas y también su crítica.
