Wilmer, esta es la versión corregida. Son 56 frases: 22 consejos, 19 «¿Sabías que…?» y 15 «para vos». Ninguna pasa de 21 palabras. No toqué el repo. La lista quedó en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/r729/tips_final.txt`.

**Lo que corregí del borrador**
- **tip47 decía algo falso.** Decía que los rebajos no pueden dejarte con menos del salario mínimo. El MTSS habla de un «salario mínimo inembargable», que es un monto fijo mucho más bajo (₡216 887 en 2022). Además, alguien podía leer «no me pueden cobrar». La quité.
- **El aguinaldo:** el folleto del MTSS es solo para la **empresa privada**. En el sector público se suma de noviembre a octubre, no de diciembre a noviembre. Eso lo vi en el resumen del buscador, sin abrir el artículo. Las frases de aguinaldo ahora dicen «empresa privada».
- **tip56 (el estudio de la bola de nieve):** no pude abrirlo. Sagepub, el PDF del autor y Northwestern estaban bloqueados. Un dato sin leer no va, así que lo quité.
- **tip51 (la encuesta):** la encuesta preguntó a personas, no a hogares. La frase ahora dice «personas».
- **tip26:** quité «podés reclamar», porque no encontré dónde se reclama.
- **tip19:** antes prometía lo que haría cualquier banco. Ahora solo dice qué hacer.
- **Lo que no se podía comprobar o sobraba:** tip32 decía «mucha gente no se atreve» y no hay dato. tip41 decía «tarrito», que en la app es otra cosa, y guardar efectivo en la casa es riesgoso. tip48 decía «respiro», que no es lo mismo que «a deep breath». tip24 decía «cuando podás volver», pero la tarjeta sale justo después de un pago. tip35 tenía la lógica al revés.
- **El orden:** el borrador decía que no salían tres del mismo tipo seguidas, pero al final salían cuatro «¿Sabías que…?» juntas. Ahora nunca salen dos del mismo tipo seguidas, y los temas (aguinaldo, CIC, topes) quedan repartidos.
- **Dos datos nuevos, con fuente leída:** la Inspección de Trabajo (F1) y ver el reporte del CIC con firma digital (F2).

**Antes de aprobar**
- **Cuándo sale la tarjeta:** hoy solo aparece después de un pago y cambia por día (spec, línea 81). Además, `tipOfDay()` cuenta los días en hora UTC, así que en Costa Rica la frase cambia a las 6 p. m. Propongo avanzar una frase cada vez que se muestra, con un contador en el teléfono. Es un cambio de comportamiento: va primero al spec.
- **La prueba de paridad:** hoy revisa solo las claves. Todas las frases viven en una sola clave `tips`, así que 6 frases en español contra 5 en inglés pasarían la prueba. Propongo una clave por frase (`tip01`…`tip56`) y el tipo en un arreglo del código. Así la prueba cubre todo sin cambiarla.
- **Cambian tres textos que ya están en la app** y necesitan tu visto bueno:
  - tip01: «registrá solo el capital» pasa a «anotá solo lo que fue al capital».
  - tip04: quita el «extra» y dice «la que va primero en tu plan», no «la más pequeña». Así sirve también con avalancha.
  - tip15: «Registrá» pasa a «Anotá».
- **Una frase vence:** tip05, en enero de 2027, junto con la tasa «No la sé».
- **Frases de temporada:** tip12, tip39 y tip46 (marchamo) y tip50 (aguinaldo). Los datos de aguinaldo (tip02, 13, 26, 38, 49 y 54) sirven todo el año, pero pesan más de octubre a diciembre. Filtrarlas por mes es opcional.
- **tip11 y las 173 horas:** la frase es cierta. Pero en Costa Rica la jornada ordinaria puede ser de 48 horas por semana; eso lo digo de memoria, no lo verifiqué. Si es así, las 173 horas dan menos horas de deuda de las reales. No cambia la frase, pero conviene que lo sepás.

**Títulos por tipo**
- Consejo: «Un consejo, ya que hay espacio» / "A tip, since there is room". Es el que ya existe.
- ¿Sabías que…?: «¿Sabías que…?» / "Did you know?"
- Para vos: «Esto es para vos» / "This one is for you"

**Tus ejemplos**
- «Si nadie te lo ha dicho hoy: te ves increíble» pasa a «Si nadie te lo ha dicho hoy: qué bueno que estás aquí.» La app no te ve. A alguien que la está pasando mal, un comentario sobre cómo se ve le puede sonar falso.
- «Tu valor no depende de tu deuda» pasa a «Tu valor como persona no depende de lo que debés.»
- «Sos importante en este mundo» se queda, y agregué «Con deuda o sin deuda.»

**Lista completa (clave|tipo|ES|EN|fuente).** c = consejo, s = ¿Sabías que…?, v = para vos.
```
tip01|c|Los intereses y las pólizas no bajan tu deuda. Revisá el comprobante y anotá solo lo que fue al capital.|Interest and insurance do not lower your debt. Check the receipt and record only what went to the principal.|
tip02|s|En empresa privada, el aguinaldo es lo que ganaste de diciembre a noviembre, dividido entre 12.|In private companies, the aguinaldo is what you earned from December to November, divided by 12.|F1
tip03|v|Si nadie te lo ha dicho hoy: qué bueno que estás aquí.|In case no one has told you today: it is good that you are here.|
tip04|c|Si este mes te sobra plata, ponela en la deuda que va primero en tu plan. Así se termina antes.|If money is left over this month, put it on the first debt in your plan. That way it ends sooner.|
tip05|s|El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares.|The legal interest cap, from July to December 2026, is 36.48% in colones and 30.11% in dollars.|F4
tip06|v|Tu valor como persona no depende de lo que debés.|Your worth as a person does not depend on what you owe.|
tip07|c|Un mes de gastos básicos ahorrado evita que un imprevisto se vuelva deuda nueva.|One month of essentials saved keeps a surprise from becoming new debt.|
tip08|s|El CIC de la SUGEF muestra tu historial de pagos de los últimos cuatro años.|SUGEF's CIC credit report shows your payment history for the last four years.|F2
tip09|c|Hablar con el banco antes de atrasarte casi siempre deja más opciones que después.|Talking to the bank before you fall behind almost always leaves more options than after.|
tip10|v|Sos importante en este mundo. Con deuda o sin deuda.|You matter in this world. With debt or without it.|
tip11|s|Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de vida.|A month of 40-hour weeks has about 173 hours. That is how this app counts your hours of life.|F0
tip12|c|Dividí el marchamo entre los meses que faltan: apartado mes a mes pesa menos.|Split the car tax across the months left: set aside month by month, it weighs less.|
tip13|s|En empresa privada, el aguinaldo se paga en los primeros 20 días de diciembre.|In private companies, the aguinaldo is paid within the first 20 days of December.|F1
tip14|v|Acabás de hacer un pago. Eso es cuidarte, aunque no se sienta así.|You just made a payment. That is taking care of yourself, even if it does not feel like it.|
tip15|c|Anotá el pago el mismo día que lo hacés. Son dos minutos y no se te olvida.|Record the payment the same day you make it. Two minutes, and it is not forgotten.|
tip16|s|El tope legal de intereses también aplica a las tarjetas de crédito.|The legal interest cap also applies to credit cards.|F4
tip17|c|Cuando pagués más que la cuota, pedí que vaya al capital. Si no, a veces se usa para cuotas futuras.|When you pay more than the installment, ask for it to go to the principal. Otherwise it may cover future installments.|
tip18|v|No tenés que hacerlo perfecto. Solo seguir, un pago a la vez.|You do not have to do it perfectly. Just keep going, one payment at a time.|
tip19|c|Antes de adelantar pagos a un préstamo, preguntá si cobran comisión por pagar antes.|Before paying a loan ahead of time, ask whether there is a fee for paying early.|
tip20|s|La SUGEF no decide quién recibe un préstamo. Cada banco o cooperativa decide con sus propias reglas.|SUGEF does not decide who gets a loan. Each bank or cooperative decides with its own rules.|F2
tip21|v|Si este mes fue difícil, está bien. El plan se puede ajustar.|If this month was hard, that is okay. The plan can be adjusted.|
tip22|c|Si te ofrecen juntar tus deudas en un préstamo, compará cuánto vas a pagar en total, no solo la cuota.|If you are offered one loan for all your debts, compare the total you will pay, not just the installment.|
tip23|s|Con 36 % de interés al año, cada ₡100 000 de deuda generan cerca de ₡3 000 de intereses al mes.|At 36% interest a year, each ₡100,000 of debt costs about ₡3,000 in interest a month.|F0
tip24|c|Si alguien te llama y te pide la clave o el código del banco, colgá. Después llamá vos al banco.|If someone calls and asks for your bank password or code, hang up. Then call the bank yourself.|
tip25|v|Pedir ayuda no es fracasar. Es parte del camino.|Asking for help is not failing. It is part of the way.|
tip26|s|En empresa privada, al aguinaldo no se le rebajan cargas sociales. Solo se le puede rebajar la pensión alimentaria.|In private companies, no social security is taken from the aguinaldo. Only child support can be deducted.|F1
tip27|c|Antes de firmar como fiador, pensalo bien: si la otra persona no paga, te pueden cobrar a vos.|Before you co-sign a loan, think it through: if the other person does not pay, they can collect from you.|
tip28|s|En una encuesta de 2026, solo la mitad de las personas dijo que ahorra todos los meses. No sos la única.|In a 2026 survey, only half of people said they save every month. You are not the only one.|F6
tip29|v|Mirar tus deudas de frente es valiente.|Looking straight at your debts takes courage.|
tip30|c|Guardá los comprobantes de pago hasta que la deuda esté en cero. Una foto sirve.|Keep your payment receipts until the debt is at zero. A photo works.|
tip31|s|Podés pedir tu reporte del CIC en cualquier banco o cooperativa supervisada por la SUGEF.|You can ask for your CIC credit report at any bank or cooperative supervised by SUGEF.|F2
tip32|c|Revisá el estado de cuenta de la tarjeta cada mes. Si ves un cobro que no reconocés, reclamalo pronto.|Check your card statement every month. If you see a charge you do not recognize, dispute it soon.|
tip33|v|Tener deudas es una situación. No dice quién sos.|Having debt is a situation. It does not say who you are.|
tip34|s|El MEIC publica cada seis meses una comparación de tasas y comisiones de tarjetas. Sirve para comparar la tuya.|MEIC publishes a comparison of card rates and fees every six months. It helps you compare yours.|F5
tip35|c|Si pagás solo el mínimo de la tarjeta, la deuda baja muy despacio. Cualquier monto de más ayuda.|If you pay only the card minimum, the debt goes down very slowly. Any amount above it helps.|
tip36|v|Hoy avanzaste. Ahora podés descansar un rato de pensar en plata.|You moved forward today. Now you can take a break from thinking about money.|
tip37|c|Apartá el ahorro el mismo día que te pagan, antes de gastar. Aunque sea poco.|Set your savings aside on payday, before spending. Even a little.|
tip38|s|Si dejás una empresa privada antes de diciembre, igual te toca el aguinaldo de los meses trabajados.|If you leave a private company before December, you still get the aguinaldo for the months you worked.|F1
tip39|c|Anotá los gastos que llegan una vez al año, como el marchamo o los útiles. Así no te sorprenden.|Write down the costs that come once a year, like the car tax or school supplies. That way they do not surprise you.|
tip40|v|Tu esfuerzo cuenta, aunque el número baje despacio.|Your effort counts, even if the number goes down slowly.|
tip41|s|El Banco Central actualiza los topes de intereses dos veces al año: en enero y en julio.|The Central Bank updates the interest caps twice a year: in January and in July.|F4
tip42|c|Cuando terminés una deuda, pasá lo que pagabas a la siguiente. Así el plan avanza más rápido.|When you finish a debt, move what you were paying to the next one. That way the plan moves faster.|
tip43|s|Si tu reporte del CIC tiene un error, se pide la corrección primero a la entidad que lo reportó.|If your CIC report has an error, you first ask the entity that reported it to correct it.|F2
tip44|v|Nadie nace sabiendo de plata. Estás aprendiendo, y eso ya es mucho.|No one is born knowing about money. You are learning, and that is already a lot.|
tip45|c|Antes de una compra grande, esperá un día. Si mañana todavía la necesitás, ahí decidís.|Before a big purchase, wait one day. If you still need it tomorrow, decide then.|
tip46|s|El marchamo se paga sin recargo hasta el 31 de diciembre. Después se suman multas.|The car tax can be paid with no surcharge until December 31. After that, fines are added.|F7
tip47|c|Pedí tu reporte del CIC una vez al año y revisá que cada deuda sea tuya.|Ask for your CIC credit report once a year and check that every debt is yours.|F2
tip48|v|Celebrá este pago. No hace falta gastar: con respirar hondo alcanza.|Celebrate this payment. No need to spend: a deep breath is enough.|
tip49|s|Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo.|If you left a private company and did not get your aguinaldo, you have one year to claim it.|F1
tip50|c|Antes de que llegue el aguinaldo, decidí qué parte va a deudas, qué parte al ahorro y qué parte a disfrutar.|Before your aguinaldo arrives, decide what part goes to debts, what part to savings and what part to enjoy.|
tip51|v|Si hoy te pesa, es normal. Estás cargando mucho y aun así seguís.|If today feels heavy, that is normal. You are carrying a lot, and you keep going.|
tip52|s|Con firma digital, podés ver tu reporte del CIC en la página de la SUGEF, sin ir al banco.|With a digital signature, you can see your CIC report on SUGEF's website, without going to the bank.|F2
tip53|c|Tené el ahorro en una cuenta aparte. Así no se gasta sin querer.|Keep your savings in a separate account. That way it is not spent by accident.|
tip54|s|Si una empresa privada no te paga el aguinaldo a tiempo, podés denunciarlo en la Inspección de Trabajo.|If a private company does not pay your aguinaldo on time, you can report it to the Labor Inspection office.|F1
tip55|c|Si una deuda te tiene sin dormir, escribí cuánto es y a quién. Verla en papel a veces pesa menos.|If a debt keeps you up at night, write down how much and to whom. Seeing it on paper can weigh less.|
tip56|v|Merecés tranquilidad con tu plata. Cada pago que hacés es un paso hacia eso.|You deserve to feel calm about money. Every payment you make is a step toward that.|
```

**Fuentes**
- **F1. MTSS, folleto «El Aguinaldo en la Empresa Privada».** Sin fecha; sus ejemplos son de 2009. https://escuelajudicialpj.poder-judicial.go.cr/Archivos/bibliotecaVirtual/otrasPublicaciones/brochures/Aguinaldo.pdf
  - Lo leí. Es oficial y primaria.
  - Confirma: el doceavo de diciembre a noviembre, los primeros 20 días de diciembre, que solo se rebaja la pensión alimentaria y no las cargas sociales, la parte que toca si el contrato termina antes, un año para reclamar y la denuncia en la Inspección de Trabajo.
  - Límites: es solo para empresa privada y es viejo. No encontré nada que diga que esas reglas cambiaron, pero no busqué a fondo.
- **Sector público (dato para excluir, no para citar).** Resumen del buscador sobre El Financiero y La Nación, 2025. El sitio de El Financiero estaba bloqueado: no lo leí.
- **F2. SUGEF, «Preguntas frecuentes sobre el CIC», febrero de 2023.** https://www.sugef.fi.cr/contactenos/faqs/Preguntas%20frecuentes%20sobre%20el%20CIC%20Vfebr2023.pdf
  - Lo leí. Es oficial y primaria.
  - Confirma, por número de pregunta: 3 (cualquier entidad supervisada, o la web con firma digital), 4 (cuatro años), 6 (el error se corrige primero con la entidad) y 33 (cada entidad decide los créditos).
  - No dice si el reporte cuesta algo.
- **F3 (MTSS, comunicado CP031-2022).** Ya no se usa. Lo leí, y por eso quité la frase: el comunicado habla del salario mínimo inembargable, no del salario mínimo.
- **F4. Delfino.cr, Luis Manuel Madrigal, «Topes de usura tendrán ajustes mixtos para el segundo semestre», 3 de julio de 2026.** https://delfino.cr/2026/07/topes-de-usura-tendran-ajustes-mixtos-para-el-segundo-semestre
  - Lo leí. Es secundaria y cita al BCCR.
  - Confirma: 36,48 % en colones, 30,11 % en dólares, que las tarjetas llevan el tope general y que se publica en enero y julio (art. 36 bis, Ley 7472).
  - No pude abrir la página del BCCR.
- **F5. Delfino.cr, «MEIC detecta aumento en el uso de tarjetas…», 13 de octubre de 2025.** https://delfino.cr/2025/10/meic-detecta-aumento-en-el-uso-de-tarjetas-y-caida-en-los-saldos-de-credito-y-debito
  - Lo leí. Es secundaria. Cita el Decreto 43270-MEIC, art. 39, que obliga al MEIC a publicar el estudio cada seis meses.
- **F6. La República, Brenda Camarillo, «Solo la mitad de los hogares en Costa Rica logra ahorrar todos los meses», 24 de septiembre de 2026.**
  - La dirección que registra la página es https://www.larepublica.net/ahorro/, que parece una sección y no el artículo. Buscá el enlace bueno antes de citarlo.
  - Lo leí. Es secundaria y reporta la encuesta de la OCF: 1 200 adultos, junio y julio de 2026.
  - La encuesta preguntó a personas, aunque el título diga «hogares». No vi el método.
  - Posible sesgo: la OCF sale del sector financiero. Esto lo afirmo de memoria, no lo verifiqué.
- **F7. La República, Brenda Camarillo, «Casi 2 millones de conductores deben pagar el marchamo 2026», 6 de noviembre de 2025.** https://www.larepublica.net/noticia/casi-2-millones-de-conductores-deben-pagar-el-marchamo-2026
  - Lo leí. Es secundaria y cita al INS: sin recargo hasta el 31 de diciembre; después, multas.
  - Revisalo cuando salga el marchamo 2027.
- **F0. Cálculo propio.** 36 % ÷ 12 = 3 % al mes; es aproximado, porque las tarjetas cobran por día. 40 × 52 ÷ 12 = 173,3.
- **Fuera por ahora: Gal y McShane (2012), Journal of Marketing Research 49(4).** Dos resúmenes del buscador coinciden: cerrar cuentas predice salir de la deuda, sin importar el saldo. Pero no lo leí. Además usa datos de una empresa de arreglo de deudas de Estados Unidos y muestra una relación, no causa y efecto. Si alguien lo abre y lo confirma, se puede volver a meter.

## Cómo llegué aquí
- **Qué supuse:** que la tarjeta sale solo después de un pago (lo vi en el código, línea 1245), y que las frases «para vos» se leen en ese momento.
- **Qué pesé más:** que ningún dato se pudiera leer como «no pasa nada si no pago», y que cada dato tuviera una fuente abierta y leída. Por eso quité el salario inembargable y el estudio.
- **Qué verifiqué:** leí las copias locales del folleto del MTSS, el PDF de la SUGEF, Delfino, La República y el comunicado del MTSS. Con Python conté palabras y tipos y revisé que no hubiera «extra» ni «chiquita».
- **Dónde tengo dudas:**
  - Que el aguinaldo del sector público sea diferente lo vi solo en el resumen del buscador.
  - tip17 («a veces se usa para cuotas futuras») sale de lo que sé en general; no tiene fuente.
  - Las 48 horas de la jornada tica las dije de memoria.
  - El inglés no lo revisó un hablante nativo.
  - El tono de tip36 y tip48 conviene probarlo con gente.
- **Sesgos:**
  - Preferí fuentes oficiales, pero BCCR, MEIC y la revista del estudio estaban bloqueados. Por eso tres datos se apoyan en periodismo tico.
  - Como revisor escéptico, pude cortar de más.
  - La OCF sale del sector financiero; eso también lo afirmo de memoria.