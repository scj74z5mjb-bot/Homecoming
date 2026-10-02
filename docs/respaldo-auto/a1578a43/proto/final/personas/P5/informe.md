# P5 · Doña Ligia (61, pensionada y costurera, Pérez Zeledón)

Lee despacio, miedo de borrar. Teléfono 390×844 a 2×, contexto en inglés (en-US), toques táctiles, reloj fijo 2026-10-15 10:00 -06:00.
Prototipo: `.claude/worktrees/union/app/index.html` (file://).

Sus números: pensión ₡285,000 + costura de un mes flojo ₡60,000 = **₡345,000**. Debe **₡1,630,000**: préstamo Coopealianza ₡1,450,000 (cuota ₡55,000, día 15) y tarjeta Popular ₡180,000 (mínimo ₡15,000, día 5). Paga **₡70,000** al mes. No sabe ninguna tasa.

Archivos: `pasos.py` (todo lo que se corrió, en orden), `toques.log` (un renglón por toque, con tarea), capturas `01-…png` a `74-…png`, `resalte-ABCD-430.png`, `45-resalte-ABC-vivo.png`, `iconos-comparados.png`.

## Resumen por tarea

| T | Logrado | Toques | Perdidos | Buscó primero |
|---|---|---|---|---|
| T0 Primer uso | sí | 7 (+3 tecleos) | 0 | «Empezar» |
| T1 Recorrido | sí | 6 | 1 | «Siguiente» |
| T2 Hoy sin tocar | a medias | 0 (1 deslizada) | 0 | la tarjeta azul |
| T3 Ya pagué | sí | 2 | 0 | «Ya pagué» en Hoy |
| T4 ₡50,000 extra | sí | 3 (+1 tecleo) | 0 | «¿Te cayó plata extra?» en Hoy |
| T5 Armá tu plan | sí (la otra opción: no) | 23 (+9 tecleos) | 2 | «Armá tu plan» en Próximos pasos |
| T6 Cuota y mínimo | a medias | 2 | 0 | Deudas, la fila de la tarjeta |
| T7 Compra a cuotas | sí, con error | 15 (+5 tecleos) | 5 | «+ Agregar una deuda» |
| T8 Día de pago e idioma | sí | 6 (+1 tecleo) | 1 | el engranaje |
| T9 Dibujito y moneda | sí | 9 (4 para cambiar, 5 para volver a ₡) | 0 | Ajustes → Más |
| T10 Progreso | sí | 5 | 0 | pestaña Progreso |
| T11 Deslizar y resalte | sí | 6 deslizadas, 3 toques | 0 | — |

## T0 · Primer uso (contexto en inglés)
- **Idioma:** salió **en español** aunque el teléfono estaba en en-US. Para ella está perfecto. Arriba hay un botón «English» (es para cambiar a inglés). Ella no lo tocó: «Eso dice English, no lo toco, no vaya a ser.» Sí entiende que ahí se cambia el idioma, pero no le hacía falta.
- No salió la pregunta del nombre en la bienvenida. Salió después, en Hoy («¿Cómo te gustaría que te llame?»), arriba del pago.
- **Ingreso:** «Lo que te llega al mes: salario, **pensión**, alquileres o lo que sacás de tu negocio… Si cambia, poné lo de un mes flojo.» Calza muy bien: la pensión aparece con nombre, y la costura es justo «un mes flojo».
- Escribió los montos con puntos («1.630.000», «70.000», «345.000») y la app los leyó bien (₡1,630,000). Después los muestra con comas.
- **Número:** «**817 h** · ₡1,630,000, a ₡1,994 la hora de trabajo». Lo entendió a medias: «¿Horas de trabajo? Yo ya no trabajo por hora, soy pensionada… ¿817 horas de qué?» La frase «Tu saldo es información. No dice nada de tu valor» le gustó.
- Cita: «Me preguntó lo de la pensión, qué dicha. Lo de las horas no lo agarro, pero el número de la deuda sí es el mío.»

## T1 · El recorrido
- Vio «Saltar» y «Siguiente» de una: son grandes, lado a lado. Lo siguió completo (4 pasos) porque no quiere saltarse nada.
- En el paso 2 tocó la pestaña «Deudas»: **no pasó nada**. Ni se movió ni avisó. Las capturas 12 y 13 son idénticas píxel por píxel. Toque perdido.
- Paso 2 («Cuando pagués, tocá aquí»): el globo tapa la parte de arriba de la tarjeta del pago; solo se ve el botón «Ya pagué».
- Paso 4: resalta la pestaña Deudas y dice «Abajo están las 4 pantallas»; ella tocó «Listo».
- Cita: «Toqué Deudas y no me hizo caso. Mejor le doy a Siguiente como dice.»

## T2 · Hoy sin tocar
- Al terminar el recorrido ve «Tu próximo pago **₡70,000**». **La píldora «Más abajo» tapa justo «Todas mis deudas / Toca pagar el 15.»** (captura 16). Esperé 5 s y no se quitó.
- Sin tocar sabe **cuánto** (₡70,000), pero no **a qué** ni **para cuándo**. Tuvo que bajar con el dedo para leer «Todas mis deudas · Toca pagar el 15.»
- «El 15»: hoy es 15 y no dice si es hoy ni de qué mes. Ella dudó.
- Sí sabe que la pantalla sigue hacia abajo: la píldora lo dice.
- Cita: «Setenta mil, eso sí. Pero el botoncito ese de “Más abajo” me tapa lo que dice abajo.»

## T3 · Ya pagué
- La hoja trae ₡70,000 puesto y la fecha de hoy. Dejó «Intereses incluidos» y «Pólizas y cargos incluidos» en 0 porque no sabe qué poner. El recuadro azul («Bajan ₡70,000 de Todas mis deudas. Eso son 35 horas a casa.») la tranquilizó.
- La fecha sale **10/15/2026** (formato de EE. UU. por el teléfono en inglés). Una tica lee «10» como el día.
- **Confirmación:** la tarjeta pasa a «**Todo lo de este mes está pagado** · ₡70,000 en total. Nada más que hacer hasta que te paguen el 30», más el aviso «Logro nuevo: Primer pago anotado». Las horas ruedan de 817 a 782.
- No vio ningún «Deshacer» al lado. «Hasta que te paguen el 30»: ella nunca dijo cuándo le pagan.
- Cita: «Dice que ya está todo pagado este mes. Qué alivio. ¿Y si me equivoqué? No veo cómo devolverme.»

## T4 · ₡50,000 extra
- Lo encontró de primero: «¿Te cayó plata extra?» está justo debajo del pago, en Hoy.
- La hoja dice «Para un pago extra que ya hiciste». Ella lo interpretó como «la plata que me cayó». Anotó 50.000; la deuda bajó a ₡1,510,000 (+25 h), con el aviso «Logro nuevo: Primer pago extra».
- La frase «Guardar plata para lo básico también es una decisión válida» queda cortada y es larga. No la leyó.
- Cita: «Me cayó plata, aquí dice “me cayó plata extra”. Fácil.»

## T5 · Armá tu plan (dos deudas)
- Lo buscó en Hoy → «Tus próximos pasos» → «01 Armá tu plan» (lo recordaba del recorrido).
- Paso 1, por cada deuda: Tipo, Nombre, Saldo, Tasa con «No la sé», Cuota o Mínimo, Día y Pólizas. Marcó «No la sé» las dos veces. «Quitar», al lado de la deuda ya anotada, le dio miedo, pero no lo tocó.
- Paso 2: «Tus pagos suman ₡70,000 al mes… ¿Cuánto más podés pagar…?». Tocó «**Nada por ahora**»: «terminás en 42 meses (marzo de 2030)».
- Paso 3: ahorro ₡5,000.
- **Paso 4 («Cómo pagar»): «Te sugiero empezar por Tarjeta Popular. Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.»**
  - Por qué: dice que es la más pequeña y la más cara. **Pero las dos quedaron al 36.48 %** («No la sé» = el tope legal), así que «cobra más intereses» no es cierto: es un empate. Deudas lo dice mejor: «los dos órdenes dan lo mismo».
  - **Cómo elegir la otra:** en el paso 4 **no hay manera**. Solo están «Dale, por esa» y «¿Cuál me conviene?». La hoja de «¿Cuál me conviene?» explica con un ejemplo inventado (₡90,000 al 36 % y ₡800,000 al 12 %) que no son sus deudas. Termina con «Con tus deudas, **empieza** por Tarjeta Popular» (tuteo en vez de voseo). La otra opción aparece hasta después, en Deudas: «La más pequeña primero / La más cara primero». Dos toques perdidos buscando.
- **Resumen final, lo más grave:** «**Este mes pagás ₡140,000**, porque ya anotaste pagos distintos a tu plan». Suma el ₡70,000 que ella ya pagó a «Todas mis deudas» más las cuotas de las mismas deudas, ahora separadas. Para una pensionada con ₡345,000 eso asusta: «¿Ciento cuarenta mil? ¡Yo no tengo eso!» En Deudas se repite: «Suman ₡140,000: más que tu pago del mes».
- Cita: «Me dijo que empiece por la tarjeta y le hice caso. Si quisiera el préstamo primero no sabría dónde. Y eso de 140 mil me asustó.»

## T6 · Cuota y mínimo
- En Deudas cada fila dice «cuota ₡55,000» o «mínimo ₡15,000». Al tocar la tarjeta sale «Pago mínimo ₡15,000», pero no explica qué es.
- La definición solo aparece **en el paso 1 de Armá tu plan**: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» y «Lo menos que el banco te pide pagar este mes». Después de armar el plan no se vuelve a ver.
- Ella ya lo sabía por la vida real (la cuota de Coopealianza se la rebajan), así que la entendió por experiencia, no por la app.
- La hoja de la tarjeta dice «Si sabés tu tasa, cambiala en Deudas», pero ya estás en Deudas.
- La tasa sale como «36.48%», con punto; en Costa Rica se escribe 36,48.
- Cita: «La cuota es lo fijo del préstamo, eso lo sé yo. Aquí no me lo explica, solo lo pone chiquitito.»

## T7 · Compra a cuotas (tele ₡20,000 × 10)
- Deudas → «+ Agregar una deuda» → «Compra a cuotas». Las tres cajas («¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?», «¿Qué día te la cobran?») se entienden bien.
- **Error real:** el campo del día **ya trae «1»**. Ella tocó y escribió «20», y quedó **«120»**. La app guardó sin avisar y sin ponerse en rojo, y lo dejó en «**toca pagar el 31**». Ella lo notó leyendo despacio y lo corrigió con la fila → «Cambiar» → borrar → 20 → Guardar: 5 toques perdidos. Muchas personas no lo notarían.
- **Dónde aparece:** en Deudas, en un bloque aparte «Tus cuotas · ₡20,000 al mes» («faltan 10 · toca pagar el 20»). En «Cuánto va a cada deuda este mes». En Hoy, «Ver los 4 pagos del mes». Y debajo de las horas: «Más ₡200,000 en compras a cuotas, sin intereses: no entran en estas horas».
- En «Pagos de este mes» la tarjeta dice «toca pagar el **5**» sin marca de atrasado, siendo hoy 15. «Tu próximo pago» en Hoy también muestra la tarjeta del 5, aunque la tele del 20 vence antes. Ella: «¿El 5? ¡Si ya pasó! ¿Me atrasé?»
- Cita: «Puse 20 y me salió 31. Menos mal que lo leí.»

## T8 · Día de pago e idioma
- Engranaje → Ajustes → «Día de pago» (tenía 30) → borrar → 1 → bajar → «Guardar».
- «Guardar» cierra Ajustes **sin ningún aviso**. Ella lo volvió a abrir para ver si quedó: sí quedó en 1. Un toque perdido por desconfianza.
- «Horas que trabajás al mes: 173» le resulta extraño a una pensionada.
- Idioma: «Español / English» está arriba en Ajustes. Cambió a English: todo cambió en el acto («Hi», «Your next payment», «Due on the 5th»). Volvió a Español con un toque. Los datos quedaron igual.
- Cita: «Le di Guardar y se cerró. ¿Se guardó? Lo abrí otra vez y sí.»

## T9 · El dibujito de «Tu plata»
- Es una **bolsita o saquito de plata** con «¢» adentro. Lo reconoció sin leer: «un saquito de plata».
- Ajustes → Más → Moneda «$». **El dibujito cambió: ahora el saquito tiene «$»** (`iconos-comparados.png`). Toda la app pasa a «$» sin convertir («Solo cambia el símbolo. No se convierte nada.»): «$1,630,000».
- En la hoja «Más», los «Datos de ejemplo» están justo debajo de la moneda y dicen que reemplazan tus datos. Le dio miedo y no los tocó. Volvió a ₡.
- Cita: «Es un saquito de plata. Ahora tiene el signo del dólar… y la deuda dice un millón de dólares, ¡Dios guarde!»

## T10 · Progreso
- **Horas de vuelta: 60 h** («horas a casa»), con el tarrito de lentes oscuros.
- **Próximo sticker:** «Tu tarrito hacia **Un mes de trabajo**», faltan 113 h (No. 17, «60 de 173 h»). También «Cinco pagos extra 1 de 5».
- **Pagado del total: 6 %**. Al tocar: «₡120,000 pagados de ₡1,950,000». Ese ₡1,950,000 suma lo que ya pagó, lo que debe ahora y los ₡200,000 de la tele, aunque «Un mes de trabajo» para ella no aplica.
- El 2.º consejo de Progreso, «Si te equivocaste: Tocá “Deshacer el último pago”», es lo que ella necesitaba en T3, pero aparece aquí y no donde pagó.
- Cita: «Llevo 60 horas y un 6 %. Poquito, pero algo es algo.»

## T11 · Deslizar durante el recorrido y los consejos
- Durante el paso 1 y el paso 2 del recorrido de Hoy, y en el consejo «Tu plan» de Deudas, deslicé con el dedo (eventos touch reales) y con la rueda. **No se movió nada:** la página está fija y las capturas son idénticas píxel por píxel (`scrollY` igual). No se tapó nada nuevo ni saltó nada.
- El globo del paso 2 sí tapa el monto del pago (lo de arriba de «Ya pagué»).
- **Consejo «Tu plan» en Deudas: el pago al mes es ₡70,000** (el número grande; «Al mes, en total ₡70,000»). El consejo promete «el mes en que terminás», pero ese mes no está en la parte iluminada: queda tapado más abajo.
- **Las cuatro formas** (capturas de 430 y en vivo con sus números, poniendo `homecoming.proto.resalte`):
  - A, rayita azul debajo: se ve, pero parece un enlace.
  - B, fondo durazno de resaltador: «como cuando subrayo con el marcador». Se entiende sin leer que eso es lo importante.
  - C: quieta, no se ve nada. En la captura «en movimiento» tampoco se nota.
  - D, etiqueta «**Esto pagás al mes**»: la más clara para ella, aunque son tres palabras que leer. Queda redundante con «al mes, a tus deudas» justo debajo.
  - **Elige D; sin leer, B.** Lee despacio, pero tres palabras sí las lee, y le dice exactamente qué es el número. B es la única que entiende sin leer nada.
- Cita: «El que dice “Esto pagás al mes” es el que entiendo. El amarillito también, como mi marcador.»

## Lo mejor
- La bienvenida de 3 preguntas, con «pensión» y «mes flojo», le habla a ella. Los montos con puntos se entienden.
- «Ya pagué» y «¿Te cayó plata extra?» están a la vista, piden poco y confirman claro («Todo lo de este mes está pagado»).
- «No la sé» para la tasa evita que se trabe.

## Lo peor
1. «Este mes pagás ₡140,000» después de Armá tu plan, cuando ya había pagado los ₡70,000 de «Todas mis deudas»: el número asusta y no es lo que tiene que pagar.
2. El campo del día de la compra a cuotas viene con «1». Al escribir 20 queda 120 y se guarda en silencio como 31.
3. En el paso 4 no se puede elegir la otra deuda. La razón dice «la que cobra más intereses» con tasas iguales, y la hoja usa un ejemplo con números que no son los de ella.
4. «Más abajo» tapa «a qué deuda y para cuándo» en Hoy. «Toca pagar el 5» ya pasó, sin decir si está atrasado.
5. No hay Deshacer ni confirmación donde se paga ni donde se guarda Ajustes; para alguien con miedo de equivocarse, eso pesa.

---

## Fuera del personaje

**Qué es suposición del modelo:** los números de Ligia (pensión, costura, Coopealianza, tarjeta Popular, tele de Gollo) son inventados y plausibles, no datos de una persona. Que lea «Más abajo» como píldora y no como texto, que no toque «English» ni «Datos de ejemplo», que vuelva a abrir Ajustes para verificar, que note el «31» y que prefiera D: todo eso es mi modelo de «lee despacio y tiene miedo de borrar», no una observación. Una persona real de 61 años podría no notar el 31 (entonces el error quedaría), podría no encontrar el engranaje (es un ícono sin texto) o podría salirse del recorrido sin querer. Las citas son mías.

**Lo que vi y una persona real probablemente no vería:**
- Que tocar la pestaña durante el recorrido no hace nada (lo comprobé píxel por píxel). Ella solo sentiría que «no respondió».
- Que las dos tasas quedaron iguales (36.48 %), lo que hace falsa la frase «la que cobra más intereses».
- Que ₡1,950,000 en Progreso mezcla lo pagado con los ₡200,000 de la tele.

**Lo que una persona real vería y yo no:**
- Letra y contraste en un iPhone real al sol.
- El teclado numérico de iOS (puede que no tenga punto, y entonces «1.630.000» no se puede escribir así).
- El gesto real de deslizar: usé eventos touch por CDP, no un dedo.
- El cansancio en el paso 1 de Armá tu plan (9 campos por deuda).

**Mi propio error:** en el paso 1 de Armá tu plan anoté los saldos de antes de pagar (₡1,630,000 otra vez). Eso infla un poco los ₡140,000 y los ₡1,950,000, pero el problema de los ₡140,000 sale igual, porque viene de «Todas mis deudas» pagada más las deudas nuevas.

**Investigación, fuera de la persona:** recargué y toqué Deudas cuatro veces para ver A, B, C y D en vivo. Uno de esos toques quedó en el log de T11 y no cuenta como toque de la persona.
