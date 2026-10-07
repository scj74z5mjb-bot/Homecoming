# Patrones de interfaz para las pantallas que Homecoming rediseña («Ya pagué», Ajustes, cajitas, consejos y barras de avance)

Hecho el 7 oct 2026 para Wilmer. Marcas: **[V]** verificado en una fuente primaria que abrí (página, PDF, ficha de la App Store, imagen, código del repo); **[I]** inferencia mía; **[NV]** no verificado (fragmento del buscador o memoria). Límites que pesan: casi todos los centros de ayuda de apps y varios bancos estaban bloqueados (lista al final), y nada se probó en un iPhone ni con personas. Las citas de Apple, NN/g y MDN vienen del texto que devolvió la herramienta de lectura (un modelo chico resume la página) y no las comparé letra por letra con el HTML crudo; las de los PDF de bancos, el `.md` de Material y las fichas de la App Store sí las revisé en texto crudo.

## 1. «Ya pagué»: cómo lo hacen otras apps y qué puede no cerrar

### Takeaway
La única hoja de «registrar pago» que alcancé a ver entera (Debt Payoff Planner) pide pocos datos, muestra el efecto antes de guardar y no pide intereses; YNAB y Undebt.it, según fragmentos del buscador, los calculan [NV]. La hoja de Homecoming pide intereses con valor inicial 0 y debajo afirma «Bajan ₡140,000», así que lo que puede no cerrar es que el resultado se presenta como hecho antes de que la persona diga cuánto fue de intereses [I]. Solo vi una hoja de otra app por dentro: no puedo decir «ninguna otra lo hace».

### Cited Findings
- **Debt Payoff Planner: Tracker** (ficha, 7 oct): «Log payments; balances and progress update automatically» y «See the principal vs interest breakdown of each payment»; sin cuenta ni banco. [V] — [ficha](https://apps.apple.com/us/app/debt-payoff-planner-tracker/id6744280524)
- Su hoja «Record Payment» (captura de la ficha): ✕ y ✓ arriba; la fecha es una píldora (hoy) con la ayuda «Choose the day the money was actually paid»; «How should this payment count?» con dos tarjetas (mensual: «Counts toward the payment due Oct 5, 2026»; extra: «Does not replace the payment due…»); monto ya puesto; interruptor «I also paid extra»; cuadro «Before you record» con tres filas (Paid on, Applied to payment due, Next payment). **No hay campo de intereses.** [V, `f3-dpp-anotar-pago.jpg`]
- La misma app, en estadísticas: «Principal and interest are not split because existing payment records do not store those two amounts separately». Su desglose es estimado o calculado aparte; cómo, no lo dice. [V, `f3-dpp-estadisticas.jpg`; el cómo: NV]
- **Debt Snowball – Payoff Planner**: «See the principal and interest paid on each payment» [V, [ficha](https://apps.apple.com/us/app/debt-snowball-payoff-planner/id1478622759)]. **Eliminate**: «Log payments as you make them», con «Est. interest saved» y «Days paid early» en su tarjeta [V, [ficha](https://apps.apple.com/us/app/eliminate-debt-payoff-planner/id6768750344)].
- **YNAB**: la ficha anuncia un «Loan Planner» que calcula «time and interest saved» [V] — [ficha](https://apps.apple.com/us/app/ynab-you-need-a-budget/id1010865877); su ayuda diría que un pago de préstamo es una transferencia y que el interés se calcula solo y se puede corregir [NV, [fragmento](https://support.ynab.com/en_us/loan-accounts-a-guide-HkNSkPHJi.md)]. **Undebt.it**: se anota fecha y monto reales, el interés se suma una vez al mes y «You will still probably have to adjust the balance… to match… the bank» [NV, [guía](https://undebt.it/how-undebt.it-works.php)].
- **Monarch**: al sincronizar da «statement balances and minimum payment due»; los pagos salen de los movimientos, no de una hoja [V ficha; lo segundo I] — [ficha](https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842). Las fichas de [Wallet](https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659) y [Copilot](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) no hablan de registrar un pago de deuda a mano. [V]
- **Desdeuda** (app tica): deuda con barra «Pagado el 24%», lista de datos (Tasa anual «63% (estimada)», Intereses estimados…), botón ancho «+ Registrar pago» e «Historial de pagos». No vi el formulario. [V, `f3-desdeuda-registrar-pago.jpg`]
- **Bancos ticos**: DAVIbank muestra «Pago al contado ¢383,082.40» con «Pagar tarjeta» [V, `f3-davibank-pago-contado.jpg`]; el comprobante de BN usa ✓, «¡LISTO CARLOS!» y cada dato en negrita con su rótulo chico debajo [V, `f3-bn-comprobante.jpg`].
- **Homecoming hoy** (`origin/proto/l-cambiar`, `shPay`): «Monto total pagado» (puesto), «Intereses incluidos» (en 0), en préstamos «Pólizas y cargos incluidos», «Fecha» (hoy, no futura) y el cuadro «Bajan {principal} de {name}. Eso son {hours} horas a casa.»; las compras a cuotas no tienen campo de intereses; «Deshacer el último pago» pide confirmar. [V código]
- El repo ya había visto el riesgo: con intereses en 0 quien no llena el campo baja la deuda con el pago entero y la barra avanza más rápido que el estado de cuenta. [V, [B-funciones.md](../../capturas-wilmer/B-funciones.md), «Cuatro ojos con la barra de Deudas», punto 2]
- Apple: «Avoid displaying alerts for common, undoable actions»; NN/g: «do go to great lengths to provide undo»; Apple: mostrar el resultado de cada deshacer; botones «one or two» prominentes por vista. [V] — [alertas](https://developer.apple.com/design/human-interface-guidelines/alerts), [NN/g](https://www.nngroup.com/articles/confirmation-dialog/), [deshacer](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo), [buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)

### Inferences
- Lo que puede «no cerrar» (hipótesis; preguntarle a Wilmer cuál es): (a) el cuadro dice «Bajan ₡140,000» con intereses en 0, aunque una tarjeta al 36 % casi siempre cobra; (b) la persona teclea dos números parecidos y el que importa lo calcula la app, abajo; (c) el hint y el cuadro repiten «horas a casa» (así salen en `j-ya-pague-390-dia.jpg`); (d) la fecha ocupa una fila entera y casi siempre es hoy.
- Ajustes de bajo riesgo: la frase viva con los números reales (frase 4, sección 2) en lugar de hint más cuadro, y la fecha como píldora «Hoy» que se toca solo si cambia (como Debt Payoff Planner): una fila menos sin perder la opción.
- Pedir los intereses sigue siendo lo honesto: el banco los cuenta por días y por fecha de corte (sección 2), así que ninguna app puede adivinarlos bien; cambia cómo se pregunta.

### Gaps
- No hallé estudios que midan qué diseño de «registrar pago» produce menos errores de intereses. Ayudas de YNAB, Monarch, Undebt.it y Wallet bloqueadas. No revisé Spendee, Mobills ni Tally. No vi el formulario de Desdeuda.

## 2. Cómo hablan los bancos ticos del interés y del abono, y seis frases para reemplazar «Solo el resto baja la deuda»

### Takeaway
Banco Popular y BCR (los que pude abrir) parten la cuota en «intereses» y «abono al principal» (o «amortización al principal») y tratan de «usted»; ninguno dice «resto». Para gente sin educación financiera propongo decir «lo que baja tu deuda» y dejar «abono al principal» solo como puente con el comprobante.

### Cited Findings
- **Banco Popular** (folleto de tarjetas personales, mayo 2023): «Pago mínimo: Es el monto que cubre la amortización al principal según el plazo de financiamiento, los intereses financieros a la tasa pactada, las comisiones y los cargos»; «Pago de contado: Corresponde al saldo del principal adeudado a la fecha de corte…»; en la lista de partes del estado de cuenta, la fila 11: **«Desglose del pago mínimo: monto intereses más el monto abono principal.»** [V, PDF crudo; `f3-bp-estado-cuenta-leyenda.jpg`, `f3-bp-pago-minimo-definicion.jpg`] — [folleto](https://www.bancopopular.fi.cr/wp-content/uploads/2023/05/Folleto-Explicativo-Tarjetas-de-Credito-Personales.pdf)
- Mismo folleto: «Si realiza el pago de contado, no se realizará el cobro de intereses corrientes»; los intereses salen de «saldo anterior principal» por la tasa mensual, «se divide entre treinta y se multiplica por la cantidad de días» hasta el corte o el pago. [V]
- **BCR** (folleto de tarjetas): «Pago mínimo: Corresponde al monto que cubre la amortización al principal… más los intereses de la tarjeta, las comisiones y los cargos vigentes. Realizar el pago mínimo es optar por el financiamiento»; interés `I = S × (i / 360 × n)`; «Capital facturado» y «Capital en mora». [V, PDF crudo; `f3-bcr-pago-minimo-definicion.jpg`] — [folleto](https://www.bancobcr.com/wps/wcm/connect/bcr/9527c6a2-bea5-4249-8f0c-b4e9bbcad273/BCR_Folleto+Explicativo+Tarjetas+de+cr%C3%A9dito.pdf?MOD=AJPERES&CACHEID=ROOTWORKSPACE.Z18_4024H1S0NGVK20QQVEVDPP1G52-9527c6a2-bea5-4249-8f0c-b4e9bbcad273-oRqXJdM)
- Registro: ambos folletos van de «usted»; anuncios de 2026 de Popular y BN usan voseo («Compartí tus comprobantes», «podés»). [V, folletos; [D2-costa-rica.md](../../D2-costa-rica.md)] «Pago al contado» aparece igual en DAVIbank. [V, imagen]
- Las portadas de [SUGEF](https://www.sugef.fi.cr/) y [BCCR](https://www.bccr.fi.cr/) no traen una explicación de interés vs principal para el público. [V que no está] Apple, redacción: «If you can use fewer words, do so»; «simple, plain language… avoiding jargon». [V] — [writing](https://developer.apple.com/design/human-interface-guidelines/writing)

### Inferences — seis frases (voseo, cortas; todas [I], sin probar con personas)
Hoy (`pay_hint`): «Tu comprobante los muestra. Solo el resto baja la deuda y trae horas a casa.» «El resto» no dice de qué; «los» no dice quién; «horas a casa» ya sale en el cuadro de abajo.
1. «Los intereses no bajan la deuda. Lo demás sí.» (EN: «Interest does not lower your debt. The rest does.») Corta; sigue usando «lo demás».
2. «Solo lo que no son intereses baja tu deuda.» (EN: «Only the part that is not interest lowers your debt.») Sin «resto».
3. «En tu comprobante se llama «abono al principal». Eso baja la deuda.» (EN: «On your receipt it is called “principal payment”. That lowers the debt.») Puente con el banco; sirve solo si el comprobante dice eso (Popular y BCR sí; BAC, BN, Promerica: NV).
4. **Con los números reales, viva:** «De ₡140,000, ₡18,000 son intereses. Bajan ₡122,000 de Tarjeta BAC: 15 horas a casa.» Sin intereses: «Todo el pago baja tu deuda: ₡140,000, unas 17 horas a casa.» (EN: «Of ₡140,000, ₡18,000 is interest. ₡122,000 comes off Tarjeta BAC: 15 hours home.») Recomendada: reemplaza hint y cuadro; la resta ya viene hecha.
5. Rótulo en pregunta: «¿Cuánto fue de intereses?» con la pista «Mirá tu comprobante. Ese monto no baja la deuda.» (EN: «How much was interest?» / «Check your receipt. That amount does not lower the debt.»)
6. Antes y después: «Tu deuda pasa de ₡620,000 a ₡498,000.» (EN: «Your debt goes from ₡620,000 to ₡498,000.») Al estilo de «Before you record».
- Préstamos con póliza: «Intereses y pólizas no bajan la deuda. Lo demás sí.» (alinea con el consejo 1).
- Recomiendo 4 como línea viva y 2 como pista corta bajo el campo (o ninguna). Para probar con 5 personas: 2 contra 4.
- Un interés estimado por la app es poco confiable: Popular cuenta tasa mensual ÷ 30 × días y BCR tasa ÷ 360 × días [V], así que «saldo × tasa ÷ 12» puede fallar unos puntos.

### Gaps
- BAC, Promerica, Scotiabank y el decreto del reglamento de tarjetas bloqueados; folleto de BN con 503. No vi un comprobante real de pago de tarjeta (el de BN es una transferencia SINPE). No hay prueba de qué palabra entiende mejor el público: las frases son hipótesis.

## 3. Ajustes en una sola página

### Takeaway
Apple y Android coinciden: pocas opciones, agrupadas con encabezados, y lo que se cambia en medio de una tarea va donde ocurre la tarea. Para Homecoming: inline lo que es un conjunto chico y cerrado (idioma, tema, moneda), hoja de un campo para los montos que se escriben, hoja o página solo para el respaldo, y «Borrar todo» al final, aparte, con una confirmación que dice qué borra.

### Cited Findings
- HIG Settings: «prefer letting people modify task-specific options without going to your settings area»; en ajustes lo «general, infrequently changed»; «Minimize the number of settings»; buenos valores por defecto. [V] — [HIG](https://developer.apple.com/design/human-interface-guidelines/settings)
- Android: «Group settings in smaller relevant groups… headings»; «For 15 or more settings, group related settings under a subscreen»; lista con el valor al lado; interruptor para dos estados. [V] — [Android Developers](https://developer.android.com/design/ui/mobile/guides/patterns/settings)
- HIG: en una fila de lista el interruptor no necesita rótulo y el estado no se dice solo con color [V, [toggles](https://developer.apple.com/design/human-interface-guidelines/toggles)]; la flecha es para entrar a una subvista [V, [lists](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)]; una hoja es una tarea acotada, «For complex or prolonged user flows, consider alternatives», «Display only one sheet at a time», «Back» arriba a la izquierda [V, [sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)].
- Destructivo: alerta solo para lo poco común e irreversible; el botón destructivo no debe ser el principal; Cancelar siempre; hoja de acciones con el destructivo arriba. [V] — [alertas](https://developer.apple.com/design/human-interface-guidelines/alerts), [action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets), [buttons](https://developer.apple.com/design/human-interface-guidelines/buttons). NN/g: «Are you sure?» sin detalle se contesta sin pensar; botones con el resultado («Delete file», «Keep file»). [V] — [NN/g](https://www.nngroup.com/articles/confirmation-dialog/)
- Apple pide que quien creó una cuenta pueda borrarla, con ruta clara; Homecoming no tiene cuentas, pero «Borrar todo» es parecido (la analogía es I). [V] — [managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts)
- Ajustes hoy (v7.57): 8 filas con valor (nombre, lo que te llega, horas, lo básico, día de pago, ahorro, idioma, tema) más «Tu respaldo» y «Más» (moneda, datos de ejemplo, archivos, recorrido); la hoja del respaldo lleva «Atrás» abajo, las demás pantallas arriba. [V, `inventario-v757-3.jpg`, [LENGUAJE.md](../../maquetas/LENGUAJE.md)] En DAVIbank el interruptor «Bloqueo temporal» está en la fila misma. [V, imagen]

### Inferences
Dónde va cada cosa (≈14 filas, bajo el umbral de 15 de Android [V]):
- **Inline:** Idioma (ES | EN), Tema (Auto | Claro | Oscuro), Moneda (fichas ₡ $ € £ MX$): conjuntos cerrados de 2 a 5; una hoja para elegir una ficha es un toque de más. «Recorrido» como fila que arranca el recorrido.
- **Fila que abre una hoja de un campo:** Cómo te llamo, Lo que te llega, Horas, Lo básico, Día de pago, Ahorro. Es teclear («interacción directa») y una hoja es una tarea acotada [V]. Editar inline es posible, pero el teclado tapa media pantalla [I].
- **Respaldo:** el flujo con clave de rescate y código de 10 caracteres es largo; Apple pide otra cosa que una hoja para flujos largos [V]. Una página empujada con «‹ Atrás» arriba encaja mejor [I].
- **Archivos:** filas que abren el menú de compartir o el selector del teléfono. **Datos de ejemplo:** una fila con el estado que abre la lista; cada caso reemplaza datos y confirma.
- **Borrar todo:** grupo aparte al final, texto rojo sin fondo; confirmación con «Borrar todo» y «Conservar mis datos» y una línea con lo que se va (deudas, pagos, ahorro, nombre).
- Encabezados: «Tus números», «La app», «Tus datos», «Ayuda». «Atrás» arriba en todas.

### Gaps
- No vi los ajustes de YNAB, Monarch, Copilot ni Wallet (ayudas bloqueadas; las capturas de venta no los muestran). Material 3 bloqueado. Sobre inline vs hoja para valores numéricos no hay evidencia; es juicio mío.

## 4. Cajitas (tiles) frente a listas

### Takeaway
Las cajitas van bien para 2–4 cifras distintas y mal para comparar muchas cosas parecidas, donde gana la lista. Si se tocan, se toca toda la caja, con «›» arriba a la derecha y al menos 44 pt; si no se tocan, sin flechita ni estado «presionado».

### Cited Findings
- NN/g: una tarjeta es «a container for a few short, related pieces of information… a linked, short representation of a conceptual unit»; sirve para colecciones heterogéneas y paneles; evitarla para comparar elementos parecidos («less scannable than lists»); tocar en cualquier parte lleva al detalle. [V] — [NN/g](https://www.nngroup.com/articles/cards-component/)
- Tamaño táctil: Apple «at least 44x44 pt» (mínimo 28 pt; texto 17 pt por defecto, 11 pt mínimo) [V, [buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)]; WCAG 2.5.8, 24×24 px CSS con excepciones [V, [MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Operable)]; NN/g, 1 cm × 1 cm [V, [NN/g](https://www.nngroup.com/articles/touch-target-size/)].
- Apple pide poder agrandar el texto al menos 200 % y con letra grande «horizontally adjacent views may need to stack vertically» [V, [layout](https://developer.apple.com/design/human-interface-guidelines/layout)]: coincide con pasar a columna. La app hoy no sigue la letra del iPhone (pendiente en LENGUAJE.md). [V repo]
- Apple: la flecha es para entrar a algo; el botón de información, para más datos de una fila; no usar solo color. Agrupar lo relacionado, alinear, espaciado constante. [V] — [lists](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables), [layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- **Otras apps** (imágenes de venta con datos de ejemplo): Debt Payoff Planner, cajitas 2×2 (Incoming 1, Outgoing 3, Archived 1, Overdue 0) con rótulo chico arriba y cifra grande [V, `f3-dpp-resumen-2x2.jpg`]; Eliminate, rótulo en mayúscula arriba y la deuda en rojo [V, `f3-eliminate-resumen-cajitas.jpg`]; Monarch, cifra arriba y rótulo abajo [V, `f3-monarch-metas-2x2.jpg`]; Wallet, filas con mini gráfico y, bajo «Debt to Income Ratio», una pregunta llana («What % of my income goes to paying off my recurring debts?») [V, `f3-wallet-credito.jpg`]; YNAB, detalle de meta en filas con «›» [V, `f3-ynab-detalle-filas.jpg`]. Ninguna cajita de esas imágenes lleva flechita (no prueba que no se toquen). [V imágenes; I]

### Inferences
- Cajitas si hay 2–4 cifras de tipos distintos que se leen de un vistazo (horas, hasta que te paguen, ahorro, camino); lista si hay 5 o más, si se comparan (pagos del mes, deudas) o se editan (Sus datos con «Cambiar»). Es lo que Wilmer ya decidió; la evidencia lo respalda.
- Señal de tocable: «›» arriba a la derecha (decisión 2 de LENGUAJE.md) más estado «presionado»; la que no se toca va plana y sin flechita, para que no engañe [I]. Una regla para pantallas y hojas.
- Tres de cuatro ejemplos ponen el rótulo arriba de la cifra, como Wilmer. El color de la cifra (rojo/verde) debe ir con palabra o signo.
- La pregunta llana bajo el rótulo (Wallet) ayuda al público sin educación financiera pero choca con «menos palabras»: reservarla a las hojas [I].
- A 320 px, dos columnas dejan unos 138 px por cajita (320 − 2×16 − 12, ÷ 2) [I]; Wilmer ya decidió columna bajo 360.

### Gaps
- No hallé guía oficial de «stat tiles» ni de tamaño mínimo de tarjeta (Material 3 bloqueado). Sin datos de cuánta gente entiende «›» como tocable en una cajita.

## 5. Consejos que rotan

### Takeaway
No hay evidencia directa a favor ni en contra de un consejo por día; lo que sí dicen Apple, NN/g y un experimento con mensajes de texto es que la ayuda funciona mejor ligada al momento y a la acción. El código de Homecoming rota hoy las 56 frases en orden fijo, sin mirar qué hizo la persona, y por eso algunas llegan a destiempo.

### Cited Findings
- Apple (ayuda): relacionar la ayuda «to the precise action or task people are doing right now» y hacerla fácil de cerrar; con varios consejos, «once every 24 hours» como cadencia de ejemplo; reglas para que lo vea quien podría beneficiarse; una o dos oraciones; no más de tres acciones. [V] — [offering help](https://developer.apple.com/design/human-interface-guidelines/offering-help)
- NN/g: las guías por adelantado «don't result in better task performance»; la ayuda que sale por una señal en el momento (pull) rinde más que la empujada sin contexto (push). [V] — [NN/g](https://www.nngroup.com/articles/onboarding-tutorials/)
- Colombia (jóvenes de bajos ingresos, de 12 años en promedio, que abrieron una cuenta; mensajes de texto durante 12 meses; Journal of Development Economics 2019): los recordatorios de ahorro subieron los saldos y no se agotaron después; la educación financiera tuvo un efecto menor y no significativo. [V, resumen en RePEc] — [artículo](https://ideas.repec.org/a/eee/deveco/v139y2019icp135-156.html). La muestra (~10 000) y los aumentos de 28 % y 43 % salen de un fragmento del buscador [NV]. Otro resumen dice que los recordatorios rinden más cuando acercan un gasto concreto [NV, [Karlan y otros](https://img.nber.org/papers/w16205)].
- YNAB muestra el aprendizaje como tarjeta propia, «Learn to be good at money», con arte, «4 min · Read» y «See More», no como consejo diario. [V, `f3-ynab-para-ti.jpg`]
- Código de Homecoming: `tipOfDay()` cuenta los días desde el 1 de enero de 2026 módulo 56; el orden es igual para todos y no depende de la persona; el tipo (consejo, «¿Sabías que…?», «Esto es para vos») sale de una cadena fija `TIP_T`. En Hoy el consejo sale solo justo después de un pago (`justPaid`) pero es el del día; en Tu plata hay una tarjeta con el del día (no vi que dependa de nada más). [V, `origin/proto/l-cambiar`, líneas 1597 y 1606–1607]
- Tres frases suponen un pago reciente: 14 «Acabás de hacer un pago», 36 «Hoy avanzaste», 48 «Celebrá este pago»; en Tu plata salen en su día aunque no haya pago. Otras dependen de la fecha: 13 y 50 (aguinaldo), 46 (marchamo), 5 y 41 (topes de julio a diciembre de 2026; la 5 queda mal desde enero de 2027). [V, [frases-consejos-v757.md](../../frases-consejos-v757.md) cruzado con el código]
- Cansancio: un resumen del buscador dice que demasiadas notificaciones irrelevantes es la causa principal de borrar una app; habla de notificaciones, no de tarjetas dentro de la app. [NV] — [Credit Union Times, 2019](https://cutimes.com/2019/09/12/brands-fail-because-of-noisy-apps-survey/?amp=1)

### Inferences
- Una tarjeta de una frase al día coincide con la cadencia de 24 h de Apple [V]; no veo evidencia de que dañe si se puede ignorar y no usa notificaciones.
- Lo que falla hoy es el momento: las frases «para vos» de pago deberían salir después de pagar, y las de aguinaldo o marchamo en su temporada. Sin reglas, la persona lee «Celebrá este pago» un martes cualquiera.
- El rótulo «Un consejo, ya que hay espacio» suena a relleno; Apple pide ayuda ligada a la acción. Bastaría «Un consejo»; los otros dos rótulos ya dicen qué son. Sin evidencia directa sobre rótulos en apps de finanzas [I].
- Las frases «para vos» (15 de 56) no tienen respaldo propio en lo que leí; es decisión de tono de Wilmer.

### Gaps
- Sin estudios sobre consejos diarios dentro de apps de finanzas (frecuencia, fatiga, uso): la evidencia es de mensajes de texto y guías generales. NN/g sobre carruseles dio 404. Cansancio sin fuente primaria.

## 6. Grosor de la barra de avance: ¿12, 14 o 18 px?

### Takeaway
No hallé fuente que pruebe 12 contra 14 contra 18 px; las guías hablan de 4 dp por defecto y 8 dp «grueso». Con 3 % el relleno mide 9 px de ancho sea cual sea el alto: subir de 14 a 18 px agranda la mancha pero no la hace más visible. Ayudan más el número al lado, el contraste y, si se quiere, un largo mínimo igual al alto. Recomiendo 14 px en la barra principal y 12 px en las secundarias.

### Cited Findings
- Material Components (Android): grosor por defecto `4dp`; variante gruesa «The recommended value is `8dp`», con radio de 4 dp «to keep the track fully rounded»; con 4 dp o menos el foco de los lectores de pantalla puede no verse. [V, `.md` crudo] — [ProgressIndicator.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/ProgressIndicator.md), [API](https://developer.android.com/reference/com/google/android/material/progressindicator/LinearProgressIndicator)
- Apple: «Be as accurate as possible when reporting advancement»; descripción breve junto al indicador; sin cifras de grosor. [V] — [progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators). Apple: «Convey information with more than color alone»; contraste 4,5:1 para texto hasta 17 pt y 3:1 en negrita. [V] — [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility). WCAG 1.4.11: 3:1 para componentes y objetos gráficos; MDN no nombra las barras. [V] — [MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Color_contrast)
- NN/g: los indicadores de porcentaje son «the most informative type» (contexto de espera, no de avance de deuda). [V] — [NN/g](https://www.nngroup.com/articles/progress-indicators/)
- Medí barras de apps ticas en sus capturas: Desdeuda y Nequi, unos 10 px sobre ~420 px de pantalla (≈ 9–10 pt en un iPhone de 390 pt); escala aproximada, imágenes de venta. [V medido, `f3-desdeuda-registrar-pago.jpg`, `f3-nequi-metas-barras.jpg`; escala I]
- **Con los tokens de `proto/l-cambiar`:** ancho útil de una tarjeta a 390 px = 304 px (390 − 2×20 − 2 − 2×22; medido en Chromium); 3 % = 9,1 px (8,2 a 360 px; 7,0 a 320 px). Verde `#285F55` contra pista `#D3CEC4`: 4,69:1 de día (noche `#A8D4C8` contra `#424C60`: 5,31:1); pista contra tarjeta: 1,48:1 y 1,58:1. [V, cálculo propio; coincide con B-funciones.md]
- Render propio a 390 px (Chromium, no iPhone), 3 % con 8, 12, 14 y 18 px: la mancha sube de alto, no de ancho; a 18 px parece media píldora; 12 y 14 casi no se distinguen; con largo mínimo igual al alto se ve un punto completo. [V, `f3-barras-3-por-ciento-render.jpg`; el juicio visual es mío]
- Barras que mostró Wilmer: camino 8→14 px, álbum 6→12, ahorro 8→14. [V, `k-barras.jpg`] En el código hoy, `.bar{height:8px}`. [V]

### Inferences
- 14 px ya es 3,5 veces el defecto de Material y 1,75 veces su «grueso»; 18 px no tiene respaldo en ninguna guía que abrí, y con «Ya pagué» en albaricoque como único resaltado, una barra de 18 px empieza a competir con él [I].
- Lo que sí hace notar un 3 %: (1) el número a la vista («3 % pagado», ya sale en la captura); (2) el verde contra la pista pasa 3:1 de sobra (la pista no necesita 3:1: es lo vacío); (3) largo mínimo igual al alto para ver un punto; cuesta algo de exactitud (3 % se ve como 4,6 %) que la cifra corrige, y Apple pide exactitud [I].
- Recomendación: 14 px en «Cuánto del camino llevás» y en ahorro; 12 px en el álbum y en barras dentro de filas; 18 px no. Si se quiere ver el 18, comparar primero con el 14 con punto mínimo.

### Gaps
- Material 3 y Primer bloqueados: sin su guía de grosor ni de largo mínimo (un fragmento del buscador habla de 3 % mínimo en un sistema de diseño; NV). Sin estudio de baja visión para estos grosores. Sin prueba en iPhone.

## Caminos nuevos

Direcciones que Wilmer no pidió. Cada una con evidencia y contra; todas pasan por el spec antes del código.

1. **«Pago de contado / mínimo / otro monto» en tarjetas, con palabras del banco.** Tres fichas arriba. Contado pone intereses en 0 (Popular: «Si realiza el pago de contado, no se realizará el cobro de intereses corrientes» [V]); mínimo muestra el campo con la pista «En tu estado de cuenta: Desglose del pago mínimo» (fila 11 de Popular [V]); otro monto pide ambos. *Contra:* una decisión más; «contado» es palabra de banco (DAVIbank la usa [V]; si la entiende el público: NV); solo tarjetas.
2. **Intereses como pregunta, no como campo en 0.** «¿Traía intereses?» con fichas No | Sí (y el campo). Evita el error silencioso del 0 que ya notó el repo [V]. *Contra:* un toque más en cada pago; las apps que vi calculan en vez de preguntar [V/NV].
3. **Anotar sin hoja, con Deshacer.** Un toque en «Ya pagué» guarda la cuota y muestra «Anotado ₡140,000 · Deshacer · Cambiar». Apple: no alertar lo que se puede deshacer [V]; NN/g: dar deshacer a toda costa [V]. *Contra:* en tarjeta o préstamo el pago casi nunca es exacto y los intereses mal asumidos se guardan sin que nadie los vea; la regla 10 (la matemática manda) pesa más que un toque; hoy ya son 2 toques [V, SINTESIS.md, sección A]. Razonable solo para compras a cuotas (sin intereses [V código]).
4. **Confirmar el pago desde una notificación.** Apple exige permiso y relevancia [V]; en iPhone el web push solo funciona con la app en la pantalla de inicio y un servicio de envío (APNs) [V, [WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)]. *Contra, fuerte:* Homecoming no tiene servidor ni cuentas (CLAUDE.md [V]); enviar notificaciones lo rompe. Alternativa con lo que hay: tarjeta «¿Ya pagaste Tarjeta BAC? Sí / Otro monto» al abrir el día que vence (ya listada [V, SINTESIS.md, sección B, punto 2]) y el recordatorio de calendario (.ics).
5. **Una sola hoja para el pago del mes y el extra.** Debt Payoff Planner pregunta «How should this payment count?» y dice a qué vencimiento se aplica [V]; Homecoming tiene dos hojas. *Contra:* el extra pide elegir deuda; las dos ya están pulidas.
6. **Ajustes sin los números de plata.** HIG: lo propio de una tarea va donde se hace la tarea [V]; «Lo que te llega», «Lo básico», «Ahorro» y «Día de pago» ya tienen hoja en Tu plata [V, inventario]. Ajustes quedaría con nombre, idioma, tema, moneda, respaldo y datos (menos de 10 filas). *Contra:* Wilmer pidió todo en una página y la gente busca su salario en Ajustes; duplicar sitios es lo que Apple desaconseja [V]. Variante: Ajustes los muestra y cada fila abre la misma hoja de Tu plata.
7. **Respaldo como página, no como hoja.** Apple: flujos largos fuera de las hojas y una hoja a la vez [V]. *Contra:* ya funciona y toca varias pruebas.
8. **Consejos en el momento justo.** Reglas con lo que la app ya sabe: tras un pago, una frase «para vos» de pago (14, 36, 48, 40, 56); en diciembre, aguinaldo (13, 50); antes del día de pago, consejos de pago (4, 17, 19); si nunca anotó intereses, el 1; topes (5, 41) solo hasta diciembre de 2026. Máximo uno por día [V, cadencia de Apple]. Evidencia: Apple, NN/g, Colombia [V]. *Contra:* tabla de reglas y pruebas; el orden deja de ser parejo y algunas semanas repetirían.
9. **Barra hacia la próxima meta, además del total.** Con 3 % del total, una barra «hacia la primera meta (₡1,000,000)» mostraría avance visible. Debt Payoff Planner premia 25/50/75/100 % [V ficha]; la barra de ahorro ya tiene marcas de 1, 2 y 3 meses [V, `k-barras.jpg`]; la hipótesis del gradiente de meta dice que el empuje sube al acercarse a una meta [NV, [fragmento](https://sites.dartmouth.edu/dujs/?p=9646)]. *Contra:* esa literatura también habla de «illusionary goal progress» [NV] y Apple pide exactitud [V]; la barra del camino hoy es verdad completa y mover la meta confunde. Si se hace, una segunda barra con rótulo claro.

## Hosts bloqueados

La red devolvió «EGRESS_BLOCKED» (herramienta de lectura) o «CONNECT tunnel failed, response 403» (curl). No rodeé ningún bloqueo ni reintenté después del primer error.

| Dominio | Qué sitio era | Qué iba a buscar |
|---|---|---|
| `m3.material.io` | Material Design 3 | Guía de indicadores de progreso (grosor), de tarjetas y de ajustes |
| `baccredomatic.com` | BAC Costa Rica | Folleto de tarjeta de crédito (2024-09): cómo separa intereses y abono al capital |
| `promerica.fi.cr` | Promerica Costa Rica | Folleto de tarjetas: palabras de pago mínimo, intereses y capital |
| `cdn.agilitycms.com` | Scotiabank Costa Rica (CDN de folletos) | Folleto «Super Club»: orden en que se aplica un pago |
| `www.lawinsider.com` | Contratos publicados de Scotiabank CR | Cláusulas de imputación del pago (intereses, comisiones, capital) |
| `somos.bancobcr.com` | Blog de BCR | Explicación de pago mínimo y abono |
| `www.leybook.com` | Copia del reglamento de tarjetas | Decreto 35867: definiciones y contenido del estado de cuenta |
| `sinalevi.go.cr` | Texto oficial de leyes de Costa Rica (tras redirección de `pgrweb.go.cr`) | El mismo decreto 35867 |
| `www.banamex.com` | Banamex (México) | Columnas «capital» e «intereses» de una tabla de amortización, palabras de otra región |
| `support.ynab.com` | Ayuda de YNAB | Guía de cuentas de préstamo: pago, interés calculado, edición |
| `help.monarch.com` | Ayuda de Monarch | Metas de pago de deuda y cuentas manuales |
| `undebt.it` | Undebt.it | Cómo se anota un pago y cómo trata los intereses |
| `www.w3.org` y `w3c.github.io` | WCAG 2.2 (W3C) | «Understanding» de 1.4.11 y 2.5.8 (lo cubrí con MDN) |
| `primer.style` | Sistema de diseño de GitHub | Alturas y ancho mínimo de la barra de progreso |
| `csd.wustl.edu` | Washington University (CSD) | Página del experimento de Colombia (usé RePEc) |
| `developer-mdn.apple.com` | Espejo del HIG | Guía de ajustes (usé el JSON público de `developer.apple.com`) |
| `itunes.apple.com` | API de búsqueda de iTunes | Encontrar las capturas de cada app (usé `apps.apple.com`, que abrió) |

No bloqueados pero con error: `www.bncr.fi.cr` dio 503 en el folleto de tarjeta, en `tasas.pdf` y en un blog (Banco Nacional; buscaba el mismo desglose); `www.nngroup.com/articles/carousels/` dio 404; `developer.apple.com` entrega la página sin texto (JavaScript), por eso leí su JSON público. Abrieron: `apps.apple.com`, `is1-ssl.mzstatic.com`, `developer.apple.com`, `developer.android.com`, `www.nngroup.com`, `developer.mozilla.org`, `webkit.org`, `raw.githubusercontent.com`, `ideas.repec.org`, `www.sugef.fi.cr`, `www.bccr.fi.cr`, `www.bancopopular.fi.cr` y `www.bancobcr.com` (los PDF de Popular y BCR los leí en texto crudo).

## Imágenes guardadas

Carpeta: `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/` (20 archivos, todos de menos de 100 KB). Son referencias internas de investigación, no para el producto; las de la App Store son imágenes de venta con datos de ejemplo, no la app por dentro.

| Archivo | Qué muestra | URL de origen | Fecha |
|---|---|---|---|
| `f3-dpp-anotar-pago.jpg` | Debt Payoff Planner: hoja «Record Payment» (fecha, mensual o extra, monto, «Before you record») | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/3b/12/3b/3b123bd2-d37d-d872-53c9-c3b1a99db1f6/Screen4.png (ficha https://apps.apple.com/us/app/debt-payoff-planner-tracker/id6744280524) | 2026-10-07 |
| `f3-dpp-resumen-2x2.jpg` | La misma app: resumen con cajitas 2×2 y tarjetas de deuda con barra | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/d5/70/12/d5701260-2dfc-ae04-f2e1-bf928b478c43/Screen1.png | 2026-10-07 |
| `f3-dpp-estadisticas.jpg` | La misma app: estadísticas y nota «Principal and interest are not split…» | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/c8/1a/c1/c81ac1bd-0bd7-ab99-f357-df98be7258f1/Screen3.png | 2026-10-07 |
| `f3-eliminate-resumen-cajitas.jpg` | Eliminate: cajitas de totales y avisos de uso de crédito | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c8/bb/b4/c8bbb4eb-2ab8-c710-514d-9bc5d015ebd7/screenshot_1_overview_2.png (ficha https://apps.apple.com/us/app/eliminate-debt-payoff-planner/id6768750344) | 2026-10-07 |
| `f3-ynab-plan-barras.jpg` | YNAB: categorías con barras finas y estado en palabra («Funded. Spent $572.17 of $800.00») | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/cc/35/96/cc3596e9-f620-aba4-4666-88ddc245cb05/iPhone69_USD_3.png (ficha https://apps.apple.com/us/app/ynab-you-need-a-budget/id1010865877) | 2026-10-07 |
| `f3-ynab-detalle-filas.jpg` | YNAB: detalle de meta con filas, «›» y «You've met your target!» | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/8d/52/d7/8d52d7b1-032d-cd21-96cf-3c73c116b092/iPhone69_USD_5.png | 2026-10-07 |
| `f3-ynab-para-ti.jpg` | YNAB: tarjeta «Learn to be good at money» con arte, lectura de 4 min y «See More» | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/1a/b5/db/1ab5dbfd-360a-efdb-b449-9822e68b1ca6/iPhone69_USD_8.png | 2026-10-07 |
| `f3-monarch-presupuesto-barras.jpg` | Monarch: presupuesto con barras de gastado y restante | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ef/75/a3/ef75a312-a9f9-e48d-22a0-0eede260c5d5/Frame_1400002681.jpg (ficha https://apps.apple.com/us/app/monarch-budget-track-money/id1459319842) | 2026-10-07 |
| `f3-monarch-metas-2x2.jpg` | Monarch: meta con cuatro cajitas (cifra arriba, rótulo abajo) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/6a/dc/98/6adc98ff-5bd3-7237-b688-38e3718a60df/Frame_1400002683.jpg | 2026-10-07 |
| `f3-wallet-estadisticas.jpg` | Wallet (BudgetBakers): filas de rótulo, cifra y mini gráfico | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ba/b9/87/bab98778-2db2-b283-940a-9911fef36e3c/5.8_IphoneX-XS_Img_3.jpg (ficha https://apps.apple.com/us/app/wallet-daily-budget-profit/id1032467659) | 2026-10-07 |
| `f3-wallet-credito.jpg` | Wallet: «Credit» con 39 % y «Debt to Income Ratio» con pregunta en lenguaje llano | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/82/18/60/8218608b-35ba-536f-0666-b009e6eb884e/0cc96d58-4d22-4116-99d5-90633577e03a_5.8_IphoneX-XS_Img_9-3.jpg | 2026-10-07 |
| `f3-copilot-recurrentes.jpg` | Copilot: cuadrícula de pagos recurrentes en cajitas | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/fc/15/52/fc1552d9-1340-9f42-540e-d3244f166c4f/4.5.jpg (ficha https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) | 2026-10-07 |
| `f3-desdeuda-registrar-pago.jpg` | Desdeuda (Play): deuda con barra «Pagado el 24%», datos y «+ Registrar pago» | https://play-lh.googleusercontent.com/7lgpQJ3MxKN9NPL_OvResL6zboP7-4mBwCanjNqDCtooalNQ-dibG3L2IvqbTqxRMdI3rGXgx7RR-w9jXW5JRBo=w1440-h3200 | descargada el 2026-10-06 (copia del repo, `cap-la-desdeuda-1.jpg`) |
| `f3-davibank-pago-contado.jpg` | DAVIbank: detalle de tarjeta con «Pago al contado», «Pagar tarjeta» y «Bloqueo temporal» | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/54/a8/5d/54a85d22-a56a-da10-2fb6-a652ab96af7c/Pant_5.jpg/600x1300bb.jpg | descargada el 2026-10-06 (copia del repo, `cap-cr-davibank-1.jpg`) |
| `f3-nequi-metas-barras.jpg` | Nequi: «Tus Metas» con barras de unos 10 px | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/03/e7/69/03e769f7-0a62-f5bd-a076-352a3f5f9c38/b0cf182a-de0e-40b7-b288-d1ba3c5fdb9f_4.png/1290x2796bb.jpg | descargada el 2026-10-06 (copia del repo, `cap-la-nequi-2.jpg`) |
| `f3-bn-comprobante.jpg` | Banco Nacional: comprobante de transferencia SINPE con ✓ y rótulos chicos | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/05/71/11/0571113b-7acd-83be-4a78-d3eb04daffca/Asset_comprobante-NA.png/600x1300bb.jpg | descargada el 2026-10-06 (copia del repo, `cap-cr-bn-1.jpg`) |
| `f3-bp-estado-cuenta-leyenda.jpg` | Banco Popular, folleto p. 9: partes del estado de cuenta, fila 11 «Desglose del pago mínimo: monto intereses más el monto abono principal» | https://www.bancopopular.fi.cr/wp-content/uploads/2023/05/Folleto-Explicativo-Tarjetas-de-Credito-Personales.pdf (página 9) | PDF de mayo 2023; leído el 2026-10-07 |
| `f3-bp-pago-minimo-definicion.jpg` | Banco Popular, folleto p. 5: definiciones de pago mínimo y pago de contado | la misma URL (página 5) | ídem |
| `f3-bcr-pago-minimo-definicion.jpg` | BCR, folleto p. 5: pago de contado y pago mínimo («amortización al principal») | https://www.bancobcr.com/wps/wcm/connect/bcr/9527c6a2-bea5-4249-8f0c-b4e9bbcad273/BCR_Folleto+Explicativo+Tarjetas+de+cr%C3%A9dito.pdf?MOD=AJPERES (página 5) | sin fecha en el PDF; leído el 2026-10-07 |
| `f3-barras-3-por-ciento-render.jpg` | Render propio (Chromium, 390 px, no iPhone): barras de 3 % a 8, 12, 14 y 18 px con los tokens de `proto/l-cambiar` | sin URL: página de prueba hecha para esta nota | 2026-10-07 |

Los 12 archivos de la App Store se descargaron de `is1-ssl.mzstatic.com` con curl, a 600 px de ancho, tal como lista cada ficha. Los del 6 de oct son copias de los que bajó la investigación anterior (origen según [D2-costa-rica.md](../../D2-costa-rica.md) y [D4-sudamerica.md](../../D4-sudamerica.md)); los volví a mirar para esta nota. Ningún sitio negó la descarga de imágenes.
