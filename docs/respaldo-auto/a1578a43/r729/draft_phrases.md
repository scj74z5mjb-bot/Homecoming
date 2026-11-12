Wilmer, te dejo 56 frases: 22 consejos, 19 «¿Sabías que…?» y 15 «para vos». Ninguna pasa de 21 palabras. No toqué el repo. El archivo está en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/r729/tips.txt`.

**Esto hay que saberlo antes de aprobar:**
- **Cuándo sale la tarjeta:** hoy solo aparece después de un pago y cambia una vez por día (spec, línea 81). Con 56 frases y unos 2 a 4 pagos al mes, alguien vería una parte pequeña de la lista. Te propongo que avance una frase cada vez que se muestra, con un contador guardado en el teléfono. Eso cambia el comportamiento, así que va primero al spec y lo aprobás vos.
- **Uno de tus 6 consejos actuales no cumple la regla:** dice «un pago extra», y «extra» solo va en «Me cayó plata extra». Lo corregí en tip03.
- **Una frase vence:** tip22 (tope de intereses) hay que actualizarla en enero de 2027, junto con la tasa «No la sé».
- **Tres frases son de temporada:** tip53 (marchamo), tip02 y tip06 (aguinaldo) tienen más sentido de octubre a diciembre. Filtrarlas por mes sería opcional; así nomás también funcionan.
- **Para que salga el título de cada tipo:** hay que guardar el tipo de cada frase. La lista en inglés tiene que tener la misma cantidad y el mismo orden; la prueba de paridad del idioma tendría que revisar eso.

**Títulos por tipo**
- Consejo: «Un consejo, ya que hay espacio» / "A tip, since there is room" (el que ya existe)
- ¿Sabías que…?: «¿Sabías que…?» / "Did you know?"
- Para vos: «Esto es para vos» / "This one is for you"

**Tus ejemplos, corregidos**
- «Si nadie te lo ha dicho hoy: te ves increíble» → «Si nadie te lo ha dicho hoy: qué bueno que estás aquí.» La app no te ve. Un comentario sobre la apariencia puede sonar falso, o hasta burlón, para alguien que la está pasando mal. Además mete el físico en una app de plata.
- «Tu valor no depende de tu deuda» → «Tu valor como persona no depende de lo que debés.» Más claro.
- «Sos importante en este mundo» → se queda, y le agregué «Con deuda o sin deuda.» para atarla al tema sin exagerar.

**Lista completa (clave|tipo|ES|EN|fuente).** c = consejo, s = ¿Sabías que…?, v = para vos. Van intercaladas para que no salgan tres del mismo tipo seguidas.
```
tip01|c|Los intereses y las pólizas no bajan tu deuda. Revisá el comprobante y anotá solo lo que fue al capital.|Interest and insurance do not lower your debt. Check the receipt and record only what went to the principal.|
tip02|s|El aguinaldo es la suma de lo que ganaste de diciembre a noviembre, dividida entre 12.|Your aguinaldo is everything you earned from December to November, divided by 12.|F1
tip03|c|Si este mes te sobra plata, ponela en la deuda que va primero en tu plan. Así se termina antes.|If money is left over this month, put it on the first debt in your plan. That way it ends sooner.|
tip04|v|Si nadie te lo ha dicho hoy: qué bueno que estás aquí.|In case no one has told you today: it is good that you are here.|
tip05|c|Un mes de gastos básicos ahorrado evita que un imprevisto se vuelva deuda nueva.|One month of essentials saved keeps a surprise from becoming new debt.|
tip06|s|El aguinaldo se paga dentro de los primeros 20 días de diciembre. Es un derecho de toda persona asalariada.|The aguinaldo is paid within the first 20 days of December. Every salaried worker has the right to it.|F1
tip07|c|Hablar con el banco antes de atrasarte casi siempre deja más opciones que después.|Talking to the bank before you fall behind almost always leaves more options than after.|
tip08|v|Tu valor como persona no depende de lo que debés.|Your worth as a person does not depend on what you owe.|
tip09|c|Dividí el marchamo entre los meses que faltan: apartado mes a mes pesa menos.|Split the car tax across the months left: set aside month by month, it weighs less.|
tip10|s|Al aguinaldo solo se le puede rebajar la pensión alimentaria. Ni siquiera las cargas sociales.|The only deduction allowed from the aguinaldo is child support. Not even social security charges.|F1
tip11|c|Anotá el pago el mismo día que lo hacés. Son dos minutos y no se te olvida.|Record the payment the same day you make it. Two minutes, and it is not forgotten.|
tip12|v|Sos importante en este mundo. Con deuda o sin deuda.|You matter in this world. With debt or without it.|
tip13|c|Cuando pagués más que la cuota, pedí que vaya al capital. Si no, a veces se usa para cuotas futuras.|When you pay more than the installment, ask for it to go to the principal. Otherwise it may cover future installments.|
tip14|s|Si dejás un trabajo antes de diciembre, igual te toca la parte del aguinaldo por los meses trabajados.|If you leave a job before December, you still get the aguinaldo for the months you worked.|F1
tip15|c|Antes de adelantar pagos a un préstamo, preguntá si cobran comisión por pagar antes.|Before paying a loan ahead of time, ask whether there is a fee for paying early.|
tip16|v|Acabás de hacer un pago. Eso es cuidarte, aunque no se sienta así.|You just made a payment. That is taking care of yourself, even if it does not feel like it.|
tip17|c|Si te ofrecen juntar tus deudas en un préstamo, compará cuánto vas a pagar en total, no solo la cuota.|If you are offered one loan for all your debts, compare the total you will pay, not just the installment.|
tip18|s|Si no te pagaron el aguinaldo al salir de un trabajo, tenés un año desde que saliste para reclamarlo.|If you did not get your aguinaldo when you left a job, you have one year from when you left to claim it.|F1
tip19|c|Nadie del banco te va a pedir la clave o el token por teléfono. Si te lo piden, colgá.|No one from the bank will ask for your password or token by phone. If they do, hang up.|F9
tip20|v|No tenés que hacerlo perfecto. Solo seguir, un pago a la vez.|You do not have to do it perfectly. Just keep going, one payment at a time.|
tip21|c|Antes de firmar como fiador, pensalo bien: si la otra persona no paga, te pueden cobrar a vos.|Before you co-sign a loan, think it through: if the other person does not pay, they can collect from you.|
tip22|s|El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares.|The legal interest cap, from July to December 2026, is 36.48% in colones and 30.11% in dollars.|F4
tip23|c|Guardá los comprobantes de pago hasta que la deuda esté en cero. Una foto sirve.|Keep your payment receipts until the debt is at zero. A photo works.|
tip24|v|Si este mes fue difícil, está bien. Tu plan te espera cuando podás volver.|If this month was hard, that is okay. Your plan will be here when you can come back.|
tip25|c|Revisá el estado de cuenta de la tarjeta cada mes. Si ves un cobro que no reconocés, reclamalo pronto.|Check your card statement every month. If you see a charge you do not recognize, dispute it soon.|
tip26|s|El tope legal de intereses también aplica a las tarjetas de crédito. Si te cobran más, podés reclamar.|The legal interest cap also applies to credit cards. If you are charged more, you can file a complaint.|F4
tip27|c|Si pagás solo el mínimo de la tarjeta, la deuda baja muy despacio. Cualquier monto de más ayuda.|If you pay only the card minimum, the debt goes down very slowly. Any amount above it helps.|
tip28|v|Pedir ayuda no es fracasar. Es parte del camino.|Asking for help is not failing. It is part of the way.|
tip29|c|Apartá el ahorro el mismo día que te pagan, antes de gastar. Aunque sea poco.|Set your savings aside on payday, before spending. Even a little.|
tip30|s|El Banco Central actualiza los topes de intereses dos veces al año: en enero y en julio.|The Central Bank updates the interest caps twice a year: in January and in July.|F4
tip31|c|Anotá los gastos que llegan una vez al año, como el marchamo o los útiles. Así no te sorprenden.|Write down the costs that come once a year, like the car tax or school supplies. That way they do not surprise you.|
tip32|v|Mirar tus deudas de frente es valiente. Mucha gente no se atreve.|Looking at your debts head on is brave. Many people do not dare.|
tip33|c|Cuando terminés una deuda, pasá lo que pagabas a la siguiente. Así el plan avanza más rápido.|When you finish a debt, move what you were paying to the next one. That way the plan moves faster.|
tip34|s|El CIC de la SUGEF muestra tu historial de pagos de los últimos cuatro años.|SUGEF's CIC credit report shows your payment history for the last four years.|F2
tip35|c|Antes de una compra grande, esperá un día. Si mañana todavía la necesitás, la pensás de nuevo.|Before a big purchase, wait one day. If you still need it tomorrow, think it over again.|
tip36|v|Tener deudas es una situación. No dice quién sos.|Having debt is a situation. It does not say who you are.|
tip37|c|Pedí tu reporte del CIC una vez al año y revisá que cada deuda sea tuya.|Ask for your CIC credit report once a year and check that every debt is yours.|F2
tip38|s|La SUGEF no decide quién recibe un préstamo. Cada banco o cooperativa decide con sus propias reglas.|SUGEF does not decide who gets a loan. Each bank or cooperative decides with its own rules.|F2
tip39|c|Antes de que llegue el aguinaldo, decidí qué parte va a deudas, qué parte al ahorro y qué parte a disfrutar.|Before your aguinaldo arrives, decide what part goes to debts, what part to savings and what part to enjoy.|
tip40|v|Hoy avanzaste. Ahora podés descansar un rato de pensar en plata.|You moved forward today. Now you can take a break from thinking about money.|
tip41|c|Tené el ahorro en una cuenta aparte o en un tarrito. Así no se gasta sin querer.|Keep your savings in a separate account or a jar. That way it is not spent by accident.|
tip42|s|Podés pedir tu reporte del CIC en cualquier banco o cooperativa supervisada por la SUGEF.|You can ask for your CIC credit report at any bank or cooperative supervised by SUGEF.|F2
tip43|c|Si una deuda te tiene sin dormir, escribí cuánto es y a quién. Verla en papel ya pesa menos.|If a debt keeps you up at night, write down how much and to whom. Seeing it on paper already weighs less.|
tip44|v|Tu esfuerzo cuenta, aunque el número baje despacio.|Your effort counts, even if the number goes down slowly.|
tip45|s|Si tu reporte del CIC tiene un error, se pide la corrección primero a la entidad que lo reportó.|If your CIC report has an error, you first ask the entity that reported it to correct it.|F2
tip46|v|Nadie nace sabiendo de plata. Estás aprendiendo, y eso ya es mucho.|No one is born knowing about money. You are learning, and that is already a lot.|
tip47|s|Los rebajos de planilla no pueden dejarte con menos del salario mínimo. La excepción es la pensión alimentaria.|Payroll deductions cannot leave you with less than the minimum wage. The exception is child support.|F3
tip48|v|Date permiso de celebrar este pago. No hace falta gastar: con un respiro alcanza.|Let yourself celebrate this payment. No need to spend: a deep breath is enough.|
tip49|s|El MEIC publica cada seis meses una comparación de tasas y comisiones de tarjetas. Sirve para comparar la tuya.|MEIC publishes a comparison of card rates and fees every six months. It helps you compare yours.|F5
tip50|v|Si hoy te pesa, es normal. Estás cargando mucho y aun así seguís.|If today feels heavy, that is normal. You are carrying a lot, and you keep going.|
tip51|s|La mitad de los hogares ticos no logra ahorrar todos los meses. Si te cuesta, no sos la única persona.|Half of Costa Rican households cannot save every month. If it is hard for you, you are not the only one.|F6
tip52|v|Merecés tranquilidad con tu plata. Cada pago que hacés es un paso hacia eso.|You deserve to feel calm about money. Every payment you make is a step toward that.|
tip53|s|El marchamo se paga sin recargo hasta el 31 de diciembre. Después se suman multas.|The car tax can be paid with no surcharge until December 31. After that, fines are added.|F7
tip54|s|Con 36 % de interés al año, cada ₡100 000 de deuda generan cerca de ₡3 000 de intereses al mes.|At 36% interest a year, each ₡100,000 of debt costs about ₡3,000 in interest a month.|F0
tip55|s|Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de vida.|A month of 40-hour weeks has about 173 hours. That is how this app counts your hours of life.|F0
tip56|s|Un estudio encontró que cerrar deudas una por una ayuda a seguir pagando, sin importar el monto de cada una.|One study found that closing debts one by one helps people keep paying, whatever the size of each debt.|F8
```

**Fuentes y qué tan confiables son**
- **F1 — Ministerio de Trabajo (MTSS), folleto «El Aguinaldo en la Empresa Privada».** Sin fecha; sus ejemplos son de 2009–2010. Está en el sitio de la Escuela Judicial: https://escuelajudicialpj.poder-judicial.go.cr/Archivos/bibliotecaVirtual/otrasPublicaciones/brochures/Aguinaldo.pdf
  - Lo leí completo. Es fuente oficial y primaria.
  - Es viejo, pero la Ley 2412 no ha cambiado en esos puntos, según artículos de 2025–2026 que vi solo por el resumen del buscador.
  - No dice nada del impuesto de renta; por eso no lo afirmé.
- **F2 — SUGEF, «Preguntas frecuentes sobre el CIC», versión de febrero de 2023.** https://www.sugef.fi.cr/contactenos/faqs/Preguntas%20frecuentes%20sobre%20el%20CIC%20Vfebr2023.pdf
  - Lo leí. Es oficial y primaria, con las preguntas 3, 4, 6, 26 y 33.
  - No dice si el reporte es gratis; por eso no lo afirmo.
  - También dice que el CIC no incluye deudas con tiendas no supervisadas. Lo dejé fuera a propósito: alguien podría leer «esas no cuentan».
- **F3 — MTSS, comunicado CP031-2022, 4 de agosto de 2022.** https://www.mtss.go.cr/prensa/comunicados/2022/agosto/cp_031_2022.html
  - Lo leí. Es oficial.
- **F4 — Delfino.cr, «Topes de usura tendrán ajustes mixtos para el segundo semestre», julio de 2026.** https://delfino.cr/2026/07/topes-de-usura-tendran-ajustes-mixtos-para-el-segundo-semestre
  - Lo leí. Es periodismo que cita al BCCR, o sea, fuente secundaria.
  - Da 36,48 %, 30,11 % y 51,51 % para microcréditos. Dice que las tarjetas llevan el tope general y que el BCCR publica los topes en enero y julio (art. 36 bis de la Ley 7472).
  - El Observador y La Nación dicen lo mismo, pero eso lo vi solo en el resumen del buscador.
  - No pude abrir la página del BCCR.
- **F5 — Delfino.cr, informe semestral del MEIC sobre medios de pago, octubre de 2025.** https://delfino.cr/2025/10/meic-detecta-aumento-en-el-uso-de-tarjetas-y-caida-en-los-saldos-de-credito-y-debito
  - Lo leí. Es secundaria y cita el Decreto 43270-MEIC, art. 39.
  - El sitio del MEIC estaba bloqueado.
- **F6 — La República, «Solo la mitad de los hogares en Costa Rica logra ahorrar todos los meses», 2026.** Reporta la encuesta de la Oficina del Consumidor Financiero (OCF): 1 200 adultos, junio–julio de 2026. https://www.larepublica.net/ahorro/
  - Lo leí. Es secundaria.
  - Sesgo: la OCF la financian las entidades financieras.
  - No vi el método completo.
- **F7 — La República, «Casi 2 millones de conductores deben pagar el marchamo 2026», Brenda Camarillo, 6 de noviembre de 2025.** https://www.larepublica.net/noticia/casi-2-millones-de-conductores-deben-pagar-el-marchamo-2026
  - Lo leí. Es secundaria y cita al INS.
  - Es del marchamo 2026. Revisalo cuando salga el 2027.
- **F8 — Gal y McShane, «Can Small Victories Help Win the War?», Journal of Marketing Research 49(4), 2012.** https://journals.sagepub.com/doi/10.1509/jmr.11.0272
  - **Solo leí el resumen del buscador;** el artículo estaba bloqueado.
  - Usa datos de una empresa de arreglo de deudas de Estados Unidos. Es sesgo anglófono y no es población tica.
  - Es una asociación, no prueba causa y efecto; por eso dice «encontró», no «demuestra».
  - Recomiendo verificarlo o quitar tip56 antes de publicar.
- **F9 — Banco Nacional, citado por La Nación y El Economista (2018).** https://www.eleconomista.net/economia/Costa-Rica-Banco-Nacional-alerta-sobre-nueva-modalidad-de-estafa-telefonica-20180807-0035.html
  - **Solo el resumen del buscador.** Lo usé como consejo, no como dato.
  - Es la recomendación de siempre de los bancos, pero no leí la política de cada uno.
- **F0 — Cálculo propio.** 36 % ÷ 12 = 3 % al mes, aproximado porque las tarjetas cobran por día. 40 × 52 ÷ 12 = 173,3.

**Lo que dejé fuera a propósito**
- Pago anticipado sin comisión: la regla está en discusión y no la pude confirmar. Quedó como consejo: «preguntá si cobran comisión» (tip15).
- El límite de intereses moratorios: lo vi solo de segunda mano.
- Inversiones, y la regla de «usá el ahorro para pagar deudas».

## Cómo llegué aquí
- **Qué supuse:** que la tarjeta sale justo después de un pago (lo leí en el código), así que varias frases «para vos» hablan de ese pago. Supuse también que el formato con el tipo delante es solo una propuesta; no lo implementé.
- **Qué pesé más:** que ningún dato pudiera hacer daño o quedar mal entendido. Por eso quité lo del CIC y las tiendas, lo del pago anticipado y lo de la renta del aguinaldo.
- **Mi sesgo:** preferí las fuentes oficiales ticas, pero varias páginas del gobierno estaban bloqueadas (SCIJ, MEIC, BCCR). Por eso tres datos se apoyan en periodismo tico que cita al ente oficial.
- **Dónde tengo dudas:** tip56 (solo el resumen), tip19 (solo el resumen) y el tono de tip40 y tip48, que conviene probar con gente real. También el inglés: es neutro y no lo revisó un hablante nativo.
- **Qué sesgos pudieron influir:** el único estudio sobre la bola de nieve viene de Estados Unidos. Y la encuesta de la OCF la paga el sector financiero.