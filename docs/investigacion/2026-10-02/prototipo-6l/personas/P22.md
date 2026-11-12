# P22 · Andrés, 41, jefe de TI (San José) — prueba del prototipo

Teléfono 390×844 a 2×, locale en-US, zona America/Costa_Rica, reloj fijo 2026-10-15 10:00 -06:00.
Prototipo: `.claude/worktrees/union/app/index.html` (file://). Navegador persistente (`drv.py`), comandos en orden en `pasos.py`, toques en `toques.log` (JSON por línea). Capturas `NN-tX-*.png`. Sin errores de consola en toda la sesión.

Números que usé (inventados para el perfil): neto ₡2,050,000 al mes (bruto ₡2,5 M), quincenal.
Hipoteca BCR ₡45,000,000 al 9.5 %, cuota ₡420,000 (pólizas ₡35,000), día 5 · Préstamo BN ₡6,000,000 al 15 %, cuota ₡210,000 (pólizas ₡8,000), día 20 · Tarjeta BAC ₡1,200,000 al 34 %, mínimo ₡60,000, día 22 · Tarjeta Promerica ₡800,000 al 32 %, ₡40,000, día 10 · Tarjeta Davivienda ₡500,000 al 30 %, ₡25,000, día 28. Total ₡53,500,000. En la bienvenida dije que pago ₡720,000 al mes.

## Tabla

| T | Logrado | Toques | Perdidos | Buscó primero |
|---|---|---|---|---|
| T0 bienvenida | sí | 8 | 0 | botón «Empezar» |
| T1 recorrido | sí | 5 | 1 | lo siguió; tocó «Deudas» a media guía y no pasó nada |
| T2 Hoy sin tocar | a medias | 0 | 0 | tarjeta «Tu próximo pago» (la pastilla «Más abajo» la tapa) |
| T3 Ya pagué | sí | 3 | 0 | botón «Ya pagué» en Hoy |
| T4 plata extra | sí | 3 | 0 | «¿Te cayó plata extra?» en Hoy |
| T5 Armá tu plan | sí (pero con un número que no cuadra) | 51 (37 son campos) | 0 | tarjeta «Armá tu plan» en Deudas |
| T6 cuota y mínimo | a medias | 8 | 0 | la fila de la deuda, después «¿Cómo funciona esta pantalla?» |
| T7 compra a cuotas | sí | 9 | 0 | «+ Agregar una deuda» |
| T8 día de pago e idioma | sí | 8 | 0 | engranaje |
| T9 dibujito y moneda | sí | 13 | 2 | engranaje → «Más» |
| T10 Progreso | sí | 5 | 0 | el tarrito, después «Cuánto del camino llevás» |
| T11 recorrido y resaltes | sí | 3 de la persona (+21 míos para cambiar A–D) | 0 | — |

Toques del log por tarea: T0 8, T1 6 (5 + 1 perdido; incluye un deslizamiento que es de T11), T3 4 (uno fue error de mi script: escribió en el monto; no lo cuento), T4 3, T5 51, T6 8, T7 9, T8 8, T9 13 (2 arrastres que no cerraron la hoja), T10 5, T11 24 (21 son recargas y aperturas para ver las formas A–D).

## Por tarea

**T0.** Salió **en español** aunque el teléfono está en inglés. Vi «English» arriba a la derecha y no lo cambié: soy tico y prefiero español. Pero si mi teléfono está en inglés, esperaba que arrancara en inglés. Las tres preguntas son claras. «¿Cuánto te llega al mes?» con «Si te pagan por quincena, sumá las dos» calza con mi vida: puse el neto, no los 2,5 M brutos. El resultado fue **4,515 h** («₡53,500,000, a ₡11,850 la hora de trabajo»). La cuenta está bien (2,050,000 ÷ 173). Lo que no me gustó: «Arrancamos con un solo total y una tasa de 20 % al año». Mi hipoteca va al 9,5 %. Con eso, Hoy me dice «Tu pago no cubre los intereses. Así la deuda crece», y en Deudas «los intereses (unos ₡885,167) son más que tu pago». Para alguien con hipoteca, ese primer mensaje es falso y asusta.
> «La división está bien. Pero meterle 20 % a una hipoteca y decirme que mi deuda crece… eso es un número inventado.»

**T1.** Vi **Saltar** y **Siguiente** (el paso 4 dice **Listo**). Lo seguí completo: 4 pasos. A media guía toqué la pestaña **Deudas** y **no pasó nada**: ni cambió de pestaña ni dijo nada. Lo cuento como toque perdido. Mientras dura la guía la pantalla no se mueve con el dedo (ver T11). En el paso 2 la burbuja tapa la línea del saldo de la tarjeta de horas («₡53,500,000 · a ₡11,850…» queda cortado debajo).
> «Toqué Deudas y nada. No es grave, pero no sé si se trabó o si me está obligando a terminar.»

**T2.** Hoy arriba muestra **₡720,000**, «Todas mis deudas», «Toca pagar el 15». Pero la pastilla **«Más abajo»** queda justo encima de esa línea: se lee «Todas mis d…» y «Toca paga…» (captura 15 y, 5 s después, 16: sigue ahí). Sé que la pantalla sigue porque la pastilla lo dice. Lo que no sé es para cuándo hasta adivinar la palabra cortada. Además la tarjeta «¿Cómo te gustaría que te llame?» queda arriba del pago y lo empuja hacia abajo.
> «Lo único que necesito saber, cuánto y para cuándo, está tapado por un botón que me dice que hay más abajo.»

**T3.** «Ya pagué» abre una hoja con el monto prellenado (₡720,000), «Intereses incluidos», «Pólizas y cargos incluidos» y fecha. Puse ₡380,000 de intereses. La hoja dice antes de guardar «Bajan ₡340,000 de Todas mis deudas. Eso son 28 horas a casa.» Me gustó, es exacto. Después: la tarjeta cambia a «Todo lo de este mes está pagado · ₡720,000 en total. Nada más que hacer hasta que te paguen el 30.» y sale «Logro nuevo: Primer pago anotado». Las horas bajan a 4,486 y «Horas a casa» queda en 28 h. Pegas: no vi un aviso con «Deshacer» al lado; la fecha sale en formato gringo (10/15/2026) por el locale aunque la app esté en español; y otra vez la pastilla «Más abajo» tapa «hasta que te paguen el 30».
> «Me separó intereses de capital. Eso casi ninguna app lo hace. Bien.»

**T4.** Lo busqué en Hoy y estaba ahí: «¿Te cayó plata extra?». Hoja «Me cayó plata extra»: «Para un pago extra que ya hiciste.» Me trabó, porque la plata me cayó pero todavía no la abono: ¿anoto el ingreso o el abono? Igual lo anoté como abono. «Tu plan sugiere Todas mis deudas: con esa terminás antes» no tiene sentido con una sola deuda genérica. Confirmación: «Logro nuevo: Primer pago extra», horas 4,482 y 32 h a casa.
> «Dice "me cayó plata" pero pregunta "a qué deuda fue". Son dos cosas distintas.»

**T5.** Desde Deudas → «Empezar» → «Vamos paso a paso» (dice 4 pasos, unos 5 minutos). Anoté las 5 deudas sin perderme. No hay tipo «Hipoteca»: la puse como Préstamo, con pólizas. Paso 2: «Tus pagos suman ₡755,000… ¿Cuánto más podés pagar…?»: ₡100,000. Paso 3, ahorro: ₡50,000. Paso 4: **«Te sugiero empezar por Tarjeta Davivienda. Es la más pequeña: la ves en cero en 5 meses. Empezar por la más cara te ahorraría ₡40,688 de intereses, menos de una semana de tu trabajo.»** La regla está dicha en «¿Cuál me conviene?»: «Te sugiero la más cara si te ahorra ₡473,988 o más (una semana de trabajo)». Elegí la otra con el enlace **«Mejor empezar por Tarjeta BAC»** y después «Seguir con Tarjeta BAC». Fue fácil. Resultado: «Tarjeta BAC queda en cero en 9 meses (junio de 2027)… Terminás todo en 95 meses (agosto de 2034).»

**Lo grave:** el resumen dice **«Este mes pagás ₡1,475,000, porque ya anotaste pagos distintos a tu plan»** y la lista suma «Todas mis deudas · pagado el 15 · ₡720,000» **más** todas las cuotas nuevas. Esos ₡720,000 eran a estas mismas deudas. Después, en Deudas, «Cuánto va a cada deuda este mes» repite «Suman ₡1,475,000: más que tu pago del mes (₡855,000). Es lo que ya pagaste este mes más los pagos que faltan, que se pagan igual». Además pone la hipoteca (día 5) y Promerica (día 10) como pagos que faltan, cuando hoy es 15. «Todas mis deudas» ya no está en «Tus deudas», pero sigue en el historial de Progreso con «Deshacer el último pago».
Pegas menores: el ejemplo de «¿Cuál me conviene?» habla de «₡90,000 en una tarjeta al 36 %» y no de mis deudas; «una semana» sale como ₡473,988 cuando la app dice ₡11,850 la hora (× 40 = ₡474,000); «Con tus deudas, empieza por…» (tuteo en medio del voseo).
> «La sugerencia está bien explicada y cambiarla es un toque. Pero ese ₡1,475,000 es un doble conteo. Si veo eso en el banco, cierro la app.»

**T6.** «Cuota» y «mínimo» salen como etiqueta en cada fila («cuota ₡420,000 · 9.5% · …», «mínimo ₡60,000 · 34% · …»). La explicación está **solo en Armá tu plan, paso 1, bajo «Tipo»**: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» La hoja de la deuda («Pago mínimo ₡60,000») no lo explica, y «¿Cómo funciona esta pantalla?» en Deudas solo repite el consejo «Tu plan». Yo lo sé por mi trabajo; alguien que no lo sepa no lo encuentra después de armar el plan.
> «Lo sé porque lo sé, no porque la app me lo diga donde lo estoy viendo.»

**T7.** «+ Agregar una deuda» → «Compra a cuotas». Las tres cajas: «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?» y «¿Qué día te la cobran?» (viene en 1). Las entendí. La nota «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte» es buena. Aparece en Deudas bajo **«TUS CUOTAS · ₡20,000 AL MES»** («Tele Gollo · ₡20,000 al mes · faltan 10 · toca pagar el 15 · ₡200,000»), en «Cuánto va a cada deuda este mes» y en Hoy («Más ₡200,000 en compras a cuotas, sin intereses: no entran en estas horas»). **Lo que me molestó:** el total se quedó en ₡855,000 y «Lo de más» bajó **sin avisar** de ₡100,000 a ₡80,000. La BAC pasó de 9 a 10 meses.
> «Yo dije 100 mil de más. La app me quitó 20 sin preguntarme.»

**T8.** Engranaje → «Día de pago» (venía en 30) → 15 → «Guardar». Se cerró sin confirmación visible, pero al volver estaba en 15. «Día de pago» es un solo día, y yo cobro quincenal: no supe si poner 15 o 30. Idioma: «English» cambió todo al instante («Debts», «Your plan», «On top») y «Español» lo devolvió. El día de pago se mantuvo.
> «Rápido. Pero con quincena, ¿cuál día pongo?»

**T9.** El dibujito de «Tu plata» es una **bolsa de plata con ¢**. Con «Más → Moneda → $» la bolsa pasó a **$**, y todos los montos pasaron a $ («$53,700,000») sin convertir; lo avisa: «Solo cambia el símbolo. No se convierte nada.» Lo volví a ₡. Toques perdidos: dos veces arrastré la hoja de Ajustes para cerrarla y solo se movió el contenido hacia arriba; hubo que arrastrar otra vez.
> «La bolsita con el colón está bien pensada. Que cambie con la moneda, mejor.»

**T10.** Progreso: **32 h** «horas a casa». Próximo sticker: **«Una semana de trabajo» · 32 de 40 h** (No. 16; «Faltan 8 h»). Pagado del total: «Cuánto del camino llevás **1%**» → «₡390,000 pagados de ₡54,090,000 · 1% pagado». No reconozco ₡54,090,000: yo debía ₡53,500,000 y con la tele ₡53,700,000; parece deuda de hoy más lo pagado. La pastilla «Más abajo» otra vez tapa «Faltan 8 h. Cuando se llena…». Cuando cerré el consejo de Progreso, la página quedó al fondo (scrollY 1102) y tuve que subir.
> «32 horas, 8 para el sticker, 1 %. Lo encontré. El 54 millones no sé de dónde sale.»

**T11.** Durante la guía de Hoy y el consejo de Deudas deslicé hacia abajo y hacia arriba. **La pantalla no se movió** (scrollY igual antes y después; ver 09–10, 25–26). Nada saltó ni se tapó de más. Pero si quiero leer lo de abajo, no puedo: o sigo la guía o la cierro. Probé el mismo gesto fuera de la guía y la página sí se mueve, así que el bloqueo viene de la guía. En el consejo «Tu plan» mi pago al mes es **₡855,000**. El marco del resalte corta la línea siguiente («Primero Tarjeta BAC, la más cara (34%…» queda a medias bajo el borde). El texto del consejo promete «el mes en que terminás», pero la tarjeta resaltada no muestra ningún mes.
Formas (capturas 77/79/81/83, juntas en 84):
- **A (subrayado azul):** la entiendo sin leer; es «este número».
- **B (marcador anaranjado detrás):** parece una mancha o un error de dibujo.
- **C:** a los 0,4 s y a los 1,9 s no se ve nada distinto en el número. Para mí no destaca.
- **D (etiqueta «Esto pagás al mes»):** es la más clara, pero hay que leerla, y empuja la tarjeta y la burbuja unos 35 px hacia abajo.
Sin leer elijo **A**. Si me dejan leer cuatro palabras, **D**.
> «El subrayado lo entiendo de un vistazo. La etiqueta me lo dice con palabras, que para mí es mejor, pero eso ya es leer.»

## Lo mejor
- Separar intereses y pólizas en «Ya pagué», con «Bajan ₡340,000… 28 horas» antes de guardar.
- El paso de elegir: sugerencia con número («₡40,688, menos de una semana de tu trabajo»), regla explícita y la otra opción a un toque.
- Compra a cuotas: tres cajas claras y la nota de no contarla dos veces.

## Lo peor
1. **Doble conteo después de Armá tu plan:** «Este mes pagás ₡1,475,000» y «Suman ₡1,475,000» cuentan el pago a «Todas mis deudas» más las cuotas de las deudas reales. Además pone como pendientes pagos de días que ya pasaron (5 y 10).
2. **20 % supuesto para todo**, incluida la hipoteca: «Tu pago no cubre los intereses. Así la deuda crece» a alguien que paga bien.
3. **La pastilla «Más abajo» tapa justo el dato** («Toca pagar el 15», «hasta que te paguen el 30», «Faltan 8 h»).
4. «Lo de más» baja de ₡100,000 a ₡80,000 sin avisar al agregar la tele.
5. Tocar una pestaña a media guía no hace nada y no da ninguna señal.

## Citas
- «La división está bien. Pero meterle 20 % a una hipoteca y decirme que mi deuda crece… eso es un número inventado.»
- «Lo único que necesito saber, cuánto y para cuándo, está tapado por un botón que me dice que hay más abajo.»
- «Me separó intereses de capital. Eso casi ninguna app lo hace. Bien.»
- «Ese ₡1,475,000 es un doble conteo. Si veo eso en el banco, cierro la app.»
- «Yo dije 100 mil de más. La app me quitó 20 sin preguntarme.»

¿Lo usaría? **Quizá.** La idea de las horas y el plan me sirven, pero con el doble conteo no le confío los números todavía.

## Fuera del personaje: qué es suposición del modelo
- Los números de Andrés (neto, tasas, cuotas, días, pólizas) los inventé yo. El perfil solo dice «₡2,5 M; hipoteca, préstamo y 3 tarjetas». Con otra hipoteca (por ejemplo al 7 %), los meses cambian; el doble conteo y el 20 % supuesto no cambian.
- Que Andrés no cambie a inglés, que meta los intereses en «Ya pagué», que elija la avalancha y que cobre quincenal son decisiones mías de personaje, no datos.
- Mi script cometió un error en T3 (escribió los intereses en el campo del monto). Lo corregí sin contarlo; queda anotado en el log.
- Lo que una persona real probablemente no vería: los valores de scrollY que confirman que la guía bloquea el desplazamiento; que la forma C no se diferencia de nada en las capturas (en un teléfono real puede tener un movimiento que yo no capturé; el reloj de Playwright estaba instalado y puede afectar animaciones); el ₡473,988 contra ₡474,000.
- Lo que una persona real sí vería y yo no: la fecha y el teclado nativos de iOS, la sensación del arrastre de las hojas (mis arrastres son eventos táctiles sintéticos por CDP; que haga falta arrastrar dos veces puede venir de cómo los mando), el rendimiento y el peso de la app en 4G, y el cansancio real de anotar 5 deudas (37 campos).
- La pantalla grande: usé 390×844, no 430×932, porque el perfil no dice qué teléfono tiene.
