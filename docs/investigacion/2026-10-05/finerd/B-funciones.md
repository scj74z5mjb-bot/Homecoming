# B · Qué más traer de finerd y de apps que «dejan lo aburrido a la app»

5 oct 2026. Solo investigación: no toca la app. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Lo que pidió Wilmer: «dejar todo lo aburrido para la aplicación y que así la gente vea lo sencillo que puede llegar a ser». El barbero: «mantienen todo en su mente, en un Excel y ya».

Lo que ya cubrieron los informes del 28 y 29 de setiembre (no lo repito): cajitas con nombre, apartar el día de pago, un número para gastar, sobres anuales, anotar solo el monto, respaldo en la nube del usuario, «modo demo», privacidad en una frase, reglas por comercio (BAC), arranque con plantilla, pareja con el mismo plan. Aquí va **solo lo nuevo**.

---

## En corto

*Corregido el 5 oct con el veredicto del escéptico (`escepticos/B-funciones.md`): el pago del mes ya lleno ya existe en v7.55; las apps citadas también guardan solas; seis versiones de finerd corregidas; el correo sí llega (A4); marcas [V]/[I] afinadas.*

1. finerd tiene unas 45 funciones [I, conteo mío]. **Casi todas dependen de su servidor, de conectar el banco o de mandar datos a OpenAI.** Para Homecoming sirven las **ideas chicas**, no el motor. [V sus páginas; I el juicio]
2. Lo que más se parece a «lo aburrido lo hace la app» sin servidor es un patrón que se repite en finerd, Cashew y Chronicle: **la app llena el dato.** finerd, Cashew y Chronicle también guardan solos; solo el enlace con pantalla llena de Cashew y el widget de Chronicle piden confirmar [V las notas; R los enlaces de Cashew]. Confirmar siempre antes de guardar es elección nuestra [I].
3. Tres ideas nuevas, baratas y sin choque con la privacidad: **ocultar montos** (finerd 1.24), **los datos para pagar guardados en cada deuda con «Copiar»** (finerd 1.22) y **cuadrar el saldo con el estado de cuenta** (finerd, Chronicle, Bluecoins). El pago del mes ya lleno ya está en v7.55 (spec 6l F4). [V las apps; I la adaptación]
4. Para el barbero del Excel: **pegar la lista de deudas** desde Excel, Notas o WhatsApp para arrancar. Ninguna app lo hace igual; finerd y Cashew importan hojas de cálculo. [V finerd y Cashew; I la adaptación]
5. **Imposible en una PWA:** Siri, Spotlight, widgets, botones del Centro de control y del bloqueo. Todo eso es App Intents o WidgetKit, código nativo de Apple. [V developer.apple.com; I que una PWA no puede]
6. Lección de las reseñas: la automatización que adivina mal da **más** trabajo. Una usuaria de Rocket Money: «each week I have to go through and make sure everything is accurate. Usually half of my upcoming bills/paydays are right». [V App Store]

---

## 1. finerd, función por función

Fuentes: home, pricing, monarch-vs-finerd (33 aspectos), App Store (EE. UU.), Google Play, páginas MCP y de integraciones con IA, data-and-ai (copias en el scratchpad, bajadas el 5 oct). Las citas y versiones son [V] (verificadas en el HTML crudo por el escéptico: nota, luego número); las columnas «¿Sirve?», «Esfuerzo» y «Veredicto» son juicio mío [I]. El detalle de la empresa, el precio y la privacidad está en `A1-finerd-hechos.md`; las automatizaciones de pago, en `A2-iphone.md` y `A3-android.md`.

**Esfuerzo** en una PWA de un archivo sin servidor: bajo (menos de un día con pruebas), medio (1 a 3 días), alto (más), imposible (pide app nativa, servidor o banco).
**¿Sirve?** = al público tico sin educación financiera.

**Contradicciones de finerd (para no copiar lo que ni ellos tienen claro):**
- Pricing y App Store venden presupuestos («Set budgets by category»; alertas en la 1.15.0). La comparación con Monarch dice: «finerd does not offer category-based budgeting with planned amounts and spending caps». Play dice «Budgets don't work. We choose to forecast instead.» [V las tres]
- La comparación dice «finerd does not have a built-in AI chat»; la 1.25.0 agrega «Ask finerd with Siri». [V]
- Metas: «finerd does not currently offer a Goals feature». [V] Homecoming sí tiene metas (ahorro por escalones).

### 1.1 Que los movimientos entren solos

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| Conectar bancos (Plaid, Flinks, Salt Edge, Monobank) | No anotar nada a mano | Sí, pero ningún banco tico está | Imposible | Servidor, cuenta, agregador | **No** |
| Cripto (Vezgo) | Ver billeteras cripto | No | Imposible | Servidor | **No** |
| Pagos de Apple Pay y avisos del banco que se anotan solos (atajo) | Lo de arriba sin banco conectado | Sí; es lo que le gustó a Wilmer | Ver A2 y A3 | En finerd el texto va a OpenAI | **Adaptar** (A2/A3); aquí solo el patrón de confirmar, ítem 3.1 |
| Google Wallet en Android: lee la notificación del pago | Igual en Android | Sí | Imposible sin app nativa (A3) | Permiso de notificaciones | **No** como está; Share Target en A3 |
| «Track banks we don't support yet through Apple Wallet» (1.22.0) | Bancos sin conexión | Sí | Igual que A2 | — | Lo cubre A2 |
| Correo conectado o reenvío a una dirección privada | Facturas y pedidos que llegan solos | Sí: los bancos ticos avisan cada compra por correo (A4); el problema es que pide servidor y leer tu correo | Imposible sin servidor | Lee tu correo en su servidor | **No** |
| Foto de recibo, compartir foto o PDF, Visual Intelligence | Anotar sin escribir, partido por producto | Poco | Imposible sin OCR pesado o nube | Imagen a OpenAI | **No** (el 28 set ya se descartó OCR) |
| «Paid cash? Say what you bought» (voz con IA) | Efectivo sin escribir | Sí | Alto con IA; **bajo** si se usa el dictado del teclado del iPhone en un campo de texto | Con IA, audio al servidor | **Adaptar después**: un campo donde se escribe o se dicta «pagué 5 mil de luz». El dictado ya lo trae el teclado [I]. No comprobado en iPhone |
| Importar CSV de cualquier forma con IA; estados de cuenta en PDF | Traer el historial | Poco el historial; **sí** la idea de traer lo que ya está en un Excel | Alto con IA; medio con una regla simple | Con IA, filas a OpenAI | **Adaptar**: pegar la lista de deudas, ítem 3.7 |
| «Your AI adds the transactions via MCP» | Llenar huecos con un chat de IA | No | Imposible | Servidor, cuenta | **No** |
| Telegram Bot | Anotar desde Telegram | No (en CR se usa WhatsApp [I]) | Imposible | Servidor | **No** |

### 1.2 Ordenar sin que la persona piense

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| Categoría con IA según comercio y monto («a small charge at a gas station goes to coffee and a large one goes to fuel») | No elegir categoría | Sí | Imposible con IA local; **bajo** con una regla de recordar | Con IA, datos afuera | **Adaptar**: recordar el nombre, ítem 3.6 |
| «Fix a category once and finerd applies the fix to similar transactions» | Corregir una vez | Sí | Bajo (regla local) | No | **Adaptar** (ítem 3.6) |
| Biblioteca global de comercios con logo | Nombres limpios | Poco | Imposible (servidor compartido) | Sí | **No** |
| Detectar transferencias entre cuentas tuyas | Que no cuente como gasto | Poco (Homecoming no lleva cuentas) | — | — | **No** |
| Bandeja «Inbox» / «Needs-review» con widget en el tablero (1.20.0, 1.23.0) | Ver qué falta revisar | **Sí**, si llegan pagos pegados o compartidos | Medio | No | **Traer** el patrón: ítem 3.1 |
| Partir un movimiento en varias partes | Un pago de cuota con seguro y capital | Ya existe en «Ya pagué» (intereses y pólizas) | — | — | Ya está |
| Etiquetas por proyecto («Italy '25») | Ver un viaje o una remodelación | Poco | Bajo | No | **No** ahora (más pantallas) |
| Duplicar un movimiento (1.22.0) | Repetir lo de siempre | Sí, cuando haya registro de gastos | Bajo | No | **Adaptar después** («Igual que la otra vez») |
| Marcar varios como repetidos de una vez | Edición por lote | No: el barbero no tendrá cientos | — | — | **No** |
| Calculadora dentro del campo (reseña de Play) | Sumar sin salir | Sí | Bajo | No | **Adaptar después**; aceptar «5000+3500» en el campo [I]. Ojo con la coma decimal (v7.50) |

### 1.3 Pagos que se repiten y avisos

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| Detectar suscripciones y cobros repetidos con IA, también los de App Store y Google Play | Cancelar lo olvidado | Sí la idea; detectar no se puede sin ver los movimientos | Imposible detectar; bajo preguntar | — | **Adaptar** como consejo o lista en «lo básico», no como detección |
| Calendario de pagos que vienen (tira compacta, 1.12.0) | Ver qué se viene | Sí | Medio | No | **Pensar** con el otro chat (recibo repetido en Hoy y Tu plata). No lo propongo aquí |
| Alertas de presupuesto por categoría (1.15.0) | Avisar antes de pasarse | Poco: sin servidor el aviso solo sale con la app abierta | Bajo dentro de la app | No | **No** ahora (el presupuesto por categorías es modo avanzado, 29 set) |
| Aviso de conexión bancaria por vencer | — | — | — | — | **No aplica** |
| Intervalo de seis meses para lo repetido (1.21.0) | Marchamo, seguros | Ya existe en «gastos del año» | — | — | Ya está |

### 1.4 Planear

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| Pronóstico a 4, 12 meses o «a los 90 años»; escenarios («what if I move to Spain») | Ver el futuro | La fecha en que salís de deudas sí; patrimonio a 20 años no | — | — | **Ya está** lo que sirve (fecha de fin, «¿Y si…?») |
| Plan financiero armado «in one tap» con tus datos (1.9.0) | No configurar | Sí, la idea | — | — | **Ya está** en espíritu: Armá tu plan usa lo que ya anotaste |
| «Plan Insights»: la IA dice dónde enfocarte y el impacto esperado (1.10.0) | Saber qué hacer primero | Sí la idea | Bajo sin IA | Con IA, datos afuera | **Ya está**: próximos pasos y «¿Y si…?» dicen el impacto |
| Patrimonio neto, inversiones, propiedades, opciones de acciones | Riqueza total | No | — | — | **No** |
| Puntos de lealtad y «Credit Card Economics» | Jugar con millas | No; empuja a usar tarjeta | — | Choca con el propósito | **No** |
| Contabilidad de doble partida, «Money On The Way», pendientes, mes de devengo, reportes de caja y de devengo | Exactitud contable | No | Alto | Complejidad | **No**. Lo único útil es el cuadre de saldo: ítem 3.3 |
| Saldo calculado contra saldo del banco, con aviso si no cuadran | Ver errores y duplicados | **Sí** | Medio | No | **Adaptar**: ítem 3.3 |
| Varias monedas en una cuenta y en un movimiento | Gente con varias monedas | Colones y dólares sí es tico | — | — | **No tocar ahora**: hay propuesta aparte (`docs/propuestas/2026-10-02-colones-dolares.md`) |

### 1.5 Otras personas

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| Pareja con espacios propios y partes privadas | Plata de la casa | Sí, pero 6j ya comparte el mismo plan | Alto | Cuentas | **No** más allá de 6j |
| Reporte «mío / nuestro que pagué / nuestro que pagó mi pareja» | Saber quién puso qué | Quizás en pareja | Medio | No | **No** ahora; esperar la beta |
| «Know who owes what»: deudas entre personas con saldo por persona | El préstamo de la familia | Lo que yo debo: **ya está** (el ejemplo trae «préstamo familiar sin intereses»). Lo que me deben: fuera del propósito | — | — | Ya está lo que sirve |
| Datos para pagarle a cada persona (tarjeta, IBAN, Venmo…) y botón «Pay» (1.22.0); pegar del portapapeles con revisión de errores (1.18.0) | No buscar el número de cuenta cada mes | **Sí**: en CR se paga la tarjeta o el préstamo por SINPE o transferencia a una cuenta IBAN | Bajo | Solo si se guarda el número completo de la tarjeta (no se debe) | **Adaptar**: ítem 3.5 |
| CheckPie: foto de la cuenta del restaurante y enlace para que cada uno elija lo suyo | Dividir la cuenta | No es el propósito | Imposible sin servidor | Servidor, otra gente | **No** |
| Espacio de negocio | Emprendedores | Quizás el barbero, pero es otro producto | Alto | — | **No** |

### 1.6 Interfaz, privacidad y sistema

| Función | Qué resuelve | ¿Sirve? | Esfuerzo | ¿Choca? | Veredicto |
|---|---|---|---|---|---|
| **Ocultar montos**: todo monto se cambia por ***** para capturas, compartir pantalla y en público (1.24.0) | Enseñar la app sin enseñar tu plata | **Sí**: el barbero y la beta (Wilmer pide capturas a testers) | Bajo | No | **Traer**: ítem 3.4 |
| «Start fresh»: borrar todo y empezar | Volver a empezar | Ya existe («borrar todo») | — | — | Ya está |
| Modo compacto; elegir qué pestañas van en la barra (1.22.0) | Personalizar | No: más decisiones | Bajo | Simpleza | **No** |
| Siri («Siri, ask finerd»), Spotlight, Visual Intelligence | Usar sin abrir la app | Sí, pero… | **Imposible** [I fuerte]: App Intents es un marco nativo de Apple («Make content and actions discoverable by Apple Intelligence and support system experiences like Siri, Spotlight, Shortcuts, and widgets») [V developer.apple.com] | — | **No** |
| Botones «Crear gasto» en Centro de control, pantalla bloqueada o botón de acción (1.16.0); widgets | Anotar en un toque | Sí, pero… | **Imposible** en iPhone sin app nativa [I fuerte]. En Android, la PWA instalada puede tener **atajos al mantener el ícono** (`shortcuts` del manifiesto) [V web.dev]; Safari en iPhone no lo tiene; Samsung Internet sí, desde la 14 [V datos de compatibilidad de MDN]; no comprobado en iPhone | — | **Adaptar solo en Android**: ítem 3.8 |
| Iniciar con Apple o Google; cuenta obligatoria | Entrar | — | — | Choca con «sin cuentas» | **No** |
| Servidor MCP para Claude, ChatGPT y otros | Preguntarle a una IA | No | Imposible | Servidor, OAuth | **No** |
| 29 idiomas | Más países | Lo cubre el frente C | — | — | Ver C |
| «Real people answer questions in the app» | Soporte humano | Sí (el 28 set ya se propuso acompañamiento humano) | — | — | Ya propuesto |
| Exportar todo y borrar en un toque | Que tus datos sean tuyos | Ya existe (respaldo, CSV, borrar todo) | — | — | Ya está |

---

## 2. Apps que «dejan lo aburrido a la app» y no estaban en los informes previos

### 2.1 Cuáles elegí y por qué

Busqué apps que automatizan **sin depender del banco**, o que muestran qué sale mal cuando la automatización falla. Descarté las que ya estaban (YNAB, Copilot, Monarch, Goodbudget, Spendee, Monefy, Wallet, EveryDollar, PocketGuard, Simplifi, Emma, Fintonic y las latinas). Rocket Money ya salía el 29 set, pero solo por el presupuesto; aquí miro sus suscripciones y avisos.

| App | Por qué la elegí | Qué es | Calificación (fecha de hoy) |
|---|---|---|---|
| **Cashew** (James Kokoska) | Sin banco, datos en el teléfono, código abierto, **también es PWA**, tiene enlaces que crean movimientos | Gastos y presupuesto, manual | App Store EE. UU. 4,9 (520) [V] |
| **Chronicle** (LittleFin) | Solo recordatorios de pagos, sin banco, muy simple; lo más parecido a «Pagos de este mes» | Organizador de cuentas por pagar | 4,8 (3.798) [V] |
| **Money Manager** (Realbyte) | Manual, popular en Asia y Latinoamérica [I], plantillas de pagos frecuentes | Libro de gastos | 4,8 (19.434) [V] |
| **Bluecoins** | Android: anota con la notificación o el SMS del banco; cuadra con el estado de cuenta | Gastos, presupuesto, cuadre | Play 4,48 (40.900) [V] |
| **Ivy Wallet** | Código abierto, manual, widget para anotar; sirve de lección | Gastos manual | Play 4,93 (13.771) [V] |
| **1Money** | «All you have to enter is the amount»; lo más simple de Android | Gastos manual | Play 4,23 (127.951) [V] |
| **Rocket Money** | Suscripciones, aviso de subidas de precio, asistente que escribe por mensajes | Todo en uno con banco (EE. UU.) | 4,5 (396.595) [V] |
| **Cleo** | El asistente con «personalidad»; muestra qué no copiar | Chat de IA, adelantos de efectivo | 4,7 (264.531) [V] |
| **Buddy** (Suecia [I]) | Europa, compartido, vista de calendario | Presupuesto | 4,7 (9.535) [V] |

No elegí Plum ni Toshl (Plum mueve plata real en el Reino Unido; Toshl no aporta un patrón distinto). Fudget, sin fuente abierta.

### 2.2 Patrones nuevos, por tipo

**a) La app llena, vos confirmás (el patrón más útil)**
- **Cashew** tiene enlaces que crean un gasto con monto, nombre y categoría, y otro que **abre la pantalla de agregar ya llena** para que la persona revise. Su README: «App Links: Automatically create transactions with pre-filled data using app linking». [V README, la frase general] Los dos tipos de enlace (uno crea sin preguntar, otro abre la pantalla llena) y que funcionen en Android, iOS y web: [R, FAQ bloqueada].
- **Chronicle**: «auto-log» (14.9.5, may 2026; no dice que pida confirmar) y, aparte, en el widget, marcar pagado y confirmar al abrir la app (14.3.0, 2023). [V notas de versión]
- **finerd**: la bandeja «Needs-review», para revisar lo que ya entró («mark it reviewed») [V]; si guarda antes de revisar, [NV].
- [I] Para Homecoming: lo que entre por pegar o compartir (A2, A3) va primero a una lista «Por confirmar». Un toque guarda. Nada se guarda solo.

**b) Recordar en vez de reglas**
- **Cashew** «Custom Titles»: «Automatically assign transactions with the same name to specific categories… These titles are stored in memory and popup when you add another transaction with a similar name». Es local, sin IA. [V README]
- **Money Manager** «Payment Profiles»: «You can easily enter frequent expenditures by creating payment profiles». [V App Store]
- **1Money**: «Add a new transaction with a single tap. All you have to enter is the amount.» [V Play] (igual que Monefy, ya visto.)

**c) Pagos que vencen, contados desde el día de pago**
- **Chronicle**: «Option to set "Due Soon" to mean due before next payday». [V 14.11.0, 25 set 2026] Es exactamente el «Hasta que te paguen» de Homecoming. Confirma la idea; no es nuevo para nosotros.
- **Chronicle Pro** «Amount to Save»: cuánto apartar cada mes para un cobro cada 6 meses (el ejemplo: US$500 cada 6 meses = US$83,33 al mes). [V] **Ya está** en Homecoming («Apartá {monthly} al mes» en gastos del año). Chronicle lo cobra; nosotros lo damos gratis.
- **Chronicle Pro** «Intelligent Estimated Amount Due»: estima la luz según el historial y la época del año. [V] Para lo básico que varía. Después, si hay registro de pagos.
- **Money Manager**: «Change the start date of the month». [V] **Ya está** (día de pago).

**d) Cuadrar con el banco**
- **Bluecoins**: «reconcile accounts with bank records and credit-card statements with ease». [V Play]
- **Chronicle**: «Balance View allows you to enter your bank balance and see how it changes over time as you pay your bills». [V]
- **finerd**: compara el saldo calculado con el del banco y avisa si no cuadran. [V]
- [I] Para Homecoming: los saldos salen de lo que la persona anota en «Ya pagué». Si se equivoca en los intereses, la deuda se desvía (lo dice el LEEME del 28 set, A1 #3, y ESTADO, «saldo que sale de los pagos»). Una pregunta al mes, «¿Cuánto dice el estado de cuenta?», corrige sin culpa.

**e) Anotar desde fuera de la app**
- **Bluecoins**: «log transactions quickly via bank notifications or SMS». App nativa de Android. [V Play] Lo cubre A3.
- **Ivy Wallet**: widget para agregar «with one click directly from your home screen». [V Play]
- **Chronicle**: Siri para crear cuentas y marcar pagado. [V] Nativo; imposible en PWA.

**f) Suscripciones y avisos**
- **Rocket Money**: busca y cancela suscripciones; su asistente avisa por mensaje de «a subscription price increase, a new subscription you didn't know you signed up for, a balance running low». Necesita el banco y su servidor. [V] Cancelar y negociar pasa por su equipo; el 29 set se anotó, con [V/R], que cobran 35–60 % de lo ahorrado al negociar.
- **Reseña de Rocket Money** (2023): la automatización que adivina mal obliga a revisar cada semana; «Usually half of my upcoming bills/paydays are right». La empresa contesta que el aviso usa la fecha del mes anterior. [V]

**g) Lecciones**
- **Ivy Wallet dejó de mantenerse el 5 nov 2024** («Ivy Wallet is no longer maintained»), con 4,93 de calificación. [V Play] Ser querida y de código abierto no garantiza que siga. Para Homecoming: el respaldo y la exportación importan aunque la app no muera.
- **Chronicle**, reseña: «I am impatient with bells and whistles… All I wanted…». [V] Gente que quiere una sola cosa bien hecha.
- **Cleo** mezcla chat simpático con **adelantos de efectivo** («up to $250 cash advance»), «build credit» y un concurso semanal con premios en efectivo (Money IQ). [V] Es lo que el 28 set se llamó «vender crédito desde la app de deudas». No copiar.
- **Cashew** se mantiene con una compra para apoyar: una reseña dice «I bought it in support of its developers»; otra, «I chose to purchase the lifetime subscription just to support the developers». [V] Respalda la idea de «Apoyá Homecoming» del 28 set, pero dos reseñas no son evidencia de cuánta gente paga.

---

## 3. Síntesis: qué traer

Orden: lo que Wilmer pediría primero («lo aburrido lo hace la app»), sin servidor nuevo, sin cuentas, sin datos afuera. Todo pasa primero por el spec y su aprobación (regla 1). Nada copia textos ni marca de otra app.

| # | Qué | Por qué (una línea) | Dónde | Esfuerzo | De dónde viene |
|---|---|---|---|---|---|
| 1 | **«Por confirmar»**: lo que llega pegado o compartido queda listo; un toque lo guarda, otro lo descarta | Es la mitad que falta de A: la app llena, la persona no escribe; nada entra a escondidas | Hoy (aviso con el número) y Tu plata (la lista) | Medio | finerd Inbox, Cashew, Chronicle |
| 2 | **Ya está en v7.55:** Hoy muestra el próximo pago con «Ya pagué» y la hoja viene llena con el monto del plan (spec 6l F4). Solo quedaría, si Wilmer quiere, preguntar «¿Ya pagaste?» con «Sí / Otro monto» el día que vence | — | Hoy | Bajo | Chronicle (widget con confirmación) |
| 3 | **Cuadrar con el estado de cuenta**: una vez al mes, «¿Cuánto dice el banco que debés?»; la app corrige y dice la diferencia, sin culpa | Las deudas se desvían si los intereses se anotan mal; esto corrige y da confianza en el número | Deudas (hoja de cada deuda) y un recordatorio en Hoy | Medio (toca el motor: spec y `mathcheck.py` antes) | finerd, Chronicle, Bluecoins |
| 4 | **Ocultar montos** con un toque | Para enseñarle la app al barbero, mandar capturas a la beta o usarla en público; «Datos de ejemplo» borra tus datos y no sirve para eso | Ajustes (interruptor) y un ícono en Hoy | Bajo | finerd 1.24.0 |
| 5 | **«Cómo se paga» en cada deuda**: guardar la cuenta IBAN de la tarjeta o del préstamo (el Popular la publica para pagar por SINPE [V folleto]; otros bancos [R]), con «Copiar»; el IBAN viajaría en el respaldo y el CSV: decide Wilmer | Cada mes la gente busca a dónde pagar; con esto paga en dos toques desde la app del banco. Nunca el número completo de la tarjeta | Deudas (hoja de la deuda) y el aviso del ítem 2 | Bajo | finerd 1.22.0 |
| 6 | **Recordar nombres**: si anotaste «Automercado → comida de la casa», la próxima vez se elige solo | Corregir una vez y no volver a pensar; local, sin IA | Tu plata (cuando haya registro o pegar) | Bajo, después del #1 | Cashew Custom Titles, finerd, BAC (28 set) |
| 7 | **Pegar tu lista de deudas** desde Excel, Notas o WhatsApp: «Tarjeta BAC 850 000» por línea → la app arma las deudas para que las confirmés | El barbero ya tiene sus números en un Excel o en la cabeza; empezar sin teclear cada campo | Armá tu plan (paso 1) | Medio; probar con 5 personas antes | finerd (CSV con IA), Cashew (Google Sheets) |
| 8 | **Atajos del ícono en Android**: mantener apretado → «Ya pagué» o «Pegar aviso» | Un toque menos en Android, sin app nativa; en iPhone no existe | Manifiesto (Android) | Bajo | Ivy Wallet y finerd (widgets); `shortcuts` de la PWA |

### No traer

| Qué | Motivo |
|---|---|
| Conectar bancos, cripto, correo, Telegram, MCP | Servidor y cuentas; ningún banco tico; rompe «todo vive en tu teléfono» |
| Categorías con IA, foto de recibo, voz con IA | Mandan tus datos a un servidor de IA (finerd lo dice: sin anonimizar). OCR ya se descartó el 28 set |
| Siri, Spotlight, widgets, Centro de control, pantalla bloqueada | Imposible en una PWA [I fuerte]: es App Intents o WidgetKit, nativo |
| Detectar suscripciones o subidas de precio | Sin ver los movimientos del banco no se puede; como mucho un consejo |
| Patrimonio, inversiones, pronóstico a 20 años, puntos y millas, doble partida, devengo | No es el público; suma complejidad; los puntos empujan a usar la tarjeta |
| Partir la cuenta con un enlace (tipo CheckPie), espacio de negocio, pareja con partes privadas | Servidor u otro producto; 6j ya comparte el plan |
| Adelantos de efectivo, «construir crédito», concursos con premios (Cleo) | Vender crédito desde una app de deudas; concursos chocan con el §9 |
| Negociar o cancelar cobros por vos (Rocket Money) | Servicio humano con comisión; no es una app de un archivo |
| Elegir pestañas, modo compacto, edición por lote, etiquetas por proyecto | Más decisiones; la simpleza es el producto |
| Alertas por categoría | Sin servidor solo salen con la app abierta; categorías son modo avanzado (29 set) |
| Varias monedas | Hay propuesta aparte que espera decisión; no se toca por esto |
| Cuenta obligatoria o iniciar con Apple/Google | Choca con «sin cuentas» |

---

## Fuentes evaluadas

Consultadas el 5 oct 2026.

**finerd (primarias, del fabricante, con sesgo de venta)**
1. finerd.ai (home). Bajada en el scratchpad; leída. Lista de funciones a grandes rasgos.
2. finerd.ai/pricing. Leída. Free, Pro, Business. Precio cargado con JavaScript (ver A1).
3. finerd.ai, «Monarch vs finerd» (33 aspectos). Leída. La escribe finerd para ganar la comparación; muy detallada sobre su propio producto; se contradice con pricing en presupuestos y en el precio de Business.
4. finerd.ai, páginas MCP y de integraciones con IA. Leídas. Qué se puede pedirle a la IA, incluida la bandeja «Needs-review».
5. finerd.ai/data-and-ai. Leída. Qué datos van a OpenAI. Rara por lo franca.
6. App Store EE. UU., finerd (id6743011710). Leída. Descripción y notas de versión 1.7.1 a 1.25.0 (el texto de cada versión va antes de su número). Una sola calificación.
7. Google Play, finerd (com.finerd.app). Leída. Descripción y 3 reseñas visibles en ucraniano (de usuarios de Saldo, sesgadas por la migración).

**Otras apps (fichas de tienda: primarias para lo que la app dice de sí misma; reseñas elegidas por la tienda, no representativas)**
8. App Store EE. UU., Cashew (id6463662930). Leída. Descripción, 4 reseñas, notas hasta la 5.9.
9. GitHub, README de Cashew (raw.githubusercontent.com/jameskokoska/Cashew). Leído. Lo escribe el autor; describe funciones con detalle. La licencia no la revisé (no se copia código).
10. Google Play, Cashew (com.budget.tracker_app). Leída.
11. cashewapp.web.app/faq (automatización). **No abrió** (sin respuesta). Solo resumen del buscador.
12. App Store EE. UU., Chronicle (id572561420). Leída. Descripción, notas hasta la 14.11.0 (25 set 2026), reseñas.
13. App Store EE. UU., Rocket Money (id1130616675). Leída. Descripción, notas, reseñas. Es de Rocket Companies; el asistente se anuncia «in partnership with Anthropic» (lo anoto porque este informe lo escribe un modelo de Anthropic: posible sesgo, aunque no la recomiendo).
14. App Store EE. UU., Cleo (id1447274646). Leída. Descripción y avisos legales.
15. App Store EE. UU., Buddy (id936422955). Leída. Descripción.
16. App Store EE. UU., Money Manager de Realbyte (id560481810). Leída. Descripción.
17. Google Play, Bluecoins (com.rammigsoftware.bluecoins). Leída. Descripción.
18. Google Play, Ivy Wallet (com.ivy.wallet). Leída. Aviso de que dejó de mantenerse.
19. Google Play, 1Money (org.pixelrush.moneyiq). Leída. Descripción.

**Plataforma (primarias)**
20. developer.apple.com/documentation/appintents (versión Markdown). Leída. App Intents es el marco nativo para Siri, Spotlight, Atajos y widgets.
21. web.dev/articles/app-shortcuts. Leída. Atajos del ícono de PWA: Android (mantener apretado), Windows, macOS. Página de Google, vieja pero coherente.
22. MDN, `shortcuts` del manifiesto. Leída. «Not Baseline»: no funciona en navegadores muy usados. No dice cuáles; que Safari en iPhone no lo tenga es [NV].
23. webkit.org/blog/13878 (iOS 16.4). Leída. Badging solo con la app abierta o con push; ya se sabía (verificación del 28 set).

**Del repo (para no repetir ni contradecir)**
24. `docs/investigacion/2026-09-28/6-apps-y-precios.md`, `.../LEEME.md`, `docs/investigacion/2026-09-29/presupuesto-donde-1-otras-apps.md`. Leídos.
25. `A1-finerd-hechos.md`, `A2-iphone.md`, `A3-android.md` (esta carpeta, hoy). Leídos en parte (resúmenes).
26. Copia de la app v7.55 (`scratchpad/copia/app/`): busqué en el diccionario qué ya existe (gastos del año con lo que se aparta al mes, recordatorios .ics, préstamo familiar en el ejemplo, «Hasta que te paguen»). Sin imprimir la línea `const WEBP=`.

## Hosts bloqueados

- `itunes.apple.com` (búsqueda de apps): 403 del proxy (bloqueado). Busqué los enlaces con el buscador y abrí las fichas en `apps.apple.com`.
- `cashewapp.web.app`: 403 del proxy (bloqueado; FAQ de automatización).
- `api.github.com`: 403. Usé `raw.githubusercontent.com`, que sí respondió.
- `developer.chrome.com/docs/capabilities/web-apis/app-shortcuts`: 404 (la página se movió; usé web.dev y MDN).
- Los de la lista del encargo (support.apple.com, reddit, youtube, etc.) no los intenté.

## Lo que no sé

- Si los enlaces de Cashew funcionan en su PWA en iPhone (el 28 set se vio que en iPhone un enlace abre Safari, no la app instalada). [NV]
- Si el barbero y gente como él tienen su lista en Excel o «en la mente». Wilmer dijo las dos cosas; el ítem 7 solo sirve si existe la lista escrita.
- Qué tan seguido se equivocan los saldos de la gente en Homecoming hoy (para pesar el ítem 3). No hay datos de la beta.
- Licencia del código de Cashew. No hace falta: no se copia código.
- Todo lo de iPhone de este informe: no comprobado en iPhone.

## Cómo llegué aquí

- **Supuestos:** que «lo aburrido» es escribir montos, buscar a dónde pagar y revisar que los números cuadren, no entender finanzas (eso lo ve el otro chat con los textos). Que una idea vale si no pide servidor, cuenta ni mandar datos afuera.
- **Qué pesé más:** las notas de versión de finerd (dicen qué agregaron y cuándo) por encima de su página contra Monarch, que es publicidad. Para las apps nuevas, las fichas de tienda y el README de Cashew. Las reseñas solo como ejemplos.
- **Dudas:** el orden de la síntesis es juicio mío. Puse «Por confirmar» primero porque sin eso lo de A no se ve; pero depende de que A encuentre un camino que Wilmer acepte. Si A no sale, los ítems 2, 4 y 5 siguen valiendo solos y son los más baratos.
- **Sesgos:** finerd es para «control freaks»; pude rechazar demasiado rápido lo que suena complejo. Conozco bien la app actual y eso me empuja a decir «ya está». La muestra de apps nuevas es de EE. UU. y Europa; no hallé apps latinas nuevas con fuente abierta. Rocket Money se anuncia con Anthropic, la empresa del modelo que escribe esto; no la recomiendo, pero lo anoto.
- **Skills:** no usé ninguno. Revisé la lista: no hay uno de investigación ni de informes en Markdown que aplique; `docs` y `artifact-design` son para publicar y este encargo pide un archivo en el repo y no publicar. Tampoco pasé el informe por `revisor-entrega`: lo hace el cierre del workflow (tarea 6).
