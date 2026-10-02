# P18 · Carlos, 45, contador de cooperativa (Cartago) · Corporativos

Prototipo: `.claude/worktrees/union/app/index.html` (file://). Teléfono de 390×844 a 2×, contexto en-US, reloj fijo 2026-10-15 10:00 -06:00.
Script: `pasos.py` (bloques en orden; `driver.py` mantiene el teléfono abierto). Log: `toques.log` / `toques.txt` (134 líneas; escribir en un campo cuenta como toque). Capturas: `01-…png` a `72-…png`.

Números que usé (los de Carlos): debe ₡29,200,000 (vivienda BCR ₡27,985,000 al 9,5 %, cuota ₡260,000 con ₡18,000 de pólizas, día 15; tarjeta BAC ₡1,100,000 al 36 %, mínimo ₡60,000, día 28). Paga ₡320,000 al mes. Le llegan ₡1,123,500 netos (sale de ₡1,3 M brutos menos CCSS y renta).

## Tareas

| T | Logrado | Toques (perdidos) | Lo más importante |
|---|---|---|---|
| T0 Primer uso | sí | 11 (0) | Salió en **español** aunque el teléfono estaba en inglés. Arriba había un botón «English»; no lo toqué. Dio **4,496 h** = ₡29,200,000 ÷ (₡1,123,500 ÷ 173) = ₡6,494 la hora. La cuenta es correcta. «Lo que te llega» calza: puse el neto. Supone 20 % de interés, y eso es mucho para una vivienda. |
| T1 Recorrido | sí | 5 (1) | Vi «Saltar» y «Siguiente/Listo». Toqué «Deudas» en el paso 2: **no pasó nada**, ni un aviso. El paso 2 tapa el monto del pago, y la pantalla no se puede mover para verlo. En el paso 4 aparece un segundo «Listo» (el del nombre) que se confunde con el de la guía. |
| T2 Hoy | sí | 0 | ₡320,000, «Todas mis deudas», «Toca pagar el 15.» No dice «hoy», y hoy es 15. La pastilla «Más abajo» se ve, pero **tapa el texto** «Todas mis deudas / Toca pagar el 15» y después «hasta que te paguen el 30». |
| T3 Ya pagué | sí | 6 (0) | Separé intereses (₡237,000) y pólizas (₡18,000). La vista previa dice «Bajan ₡65,000… 10 horas». Eso cuadra. Confirmó con «Todo lo de este mes está pagado», el aviso «Logro nuevo: Primer pago anotado» y las horas, que bajaron a 4,486. La fecha salió **10/15/2026** (formato de EE. UU.) dentro de una app en español. |
| T4 Plata extra | sí | 4 (0) | Lo busqué primero en Hoy («¿Te cayó plata extra?»). Lo encontré a la primera. Dice «7 horas»: 50,000 ÷ 6,494 = 7,7, o sea que la app trunca. «Tu plan sugiere Todas mis deudas: con esa terminás antes» suena raro cuando hay una sola deuda. |
| T5 Armá tu plan | a medias | 41 (0) | Lo hice completo con 2 deudas. Me sugiere **Tarjeta BAC**: «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma». **No hay forma de elegir la otra.** En «¿Cuál me conviene?», ₡259,769 = 40 h × ₡6,494, correcto. Pero el ejemplo usa números que no son míos (₡90,000 / ₡800,000). **Error de números:** «Este mes pagás ₡640,000»: suma los ₡320,000 que ya anoté contra «Todas mis deudas» más ₡260,000 de vivienda y ₡60,000 de tarjeta, que son *el mismo pago*. En Deudas la vivienda sigue «toca pagar el 15» como si no la hubiera pagado, y su historial y el de la tarjeta dicen «Todavía no anotaste pagos». El final (13 meses la tarjeta, 136 meses en total) es plausible: lo recalculé aparte y me dio unos 137. |
| T6 Cuota y mínimo | a medias | 8 (0) | Solo lo dice el texto de «Tipo» en el paso 1: «Tarjeta: el banco te pide un pago mínimo… Préstamo: pagás una cuota fija». En Deudas, en la hoja de la deuda y en el consejo solo aparecen las palabras «cuota» y «mínimo», sin explicar qué son. Yo lo sé por oficio; otro no. |
| T7 Compra a cuotas | sí | 16 (0) | Entendí las tres cajas: monto al mes, cuántas faltan contando la de este mes, día. Después aparece en Deudas («Tus cuotas · ₡20,000 al mes») y en Hoy como **próximo pago: «Tele Gollo, Toca pagar el 5»**, y hoy es 15. ¿Está atrasado o es noviembre? **«Lo de más» bajó solo de ₡50,000 a ₡30,000** para mantener ₡370,000, sin avisarme. «Suman ₡660,000» sigue contando el pago doble. |
| T8 Día de pago e idioma | sí | 10 (0) | En Ajustes: Día de pago 30 → 27 y «Guardar» (está abajo, hay que bajar para verlo). No confirma con ningún mensaje. Al volver, el campo decía 27. English → Español funcionó al instante y los datos quedaron igual. |
| T9 Dibujito de Tu plata | sí | 16 (2) | Es una bolsita de plata con «¢». De contador: **¢ es céntimo, no colón (₡)**. Cambié a $: la bolsita pasó a «$». «Solo cambia el símbolo» deja «$29,085,000», un número absurdo, así que lo volví a ₡. Perdí 2 toques: el encabezado no queda fijo y al tocar el engranaje con la página bajada no pasó nada. |
| T10 Progreso | sí | 5 (0) | **17 h** a casa. Próximo sticker: «Una semana de trabajo», 17 de 40 h (faltan 23). Del total: **₡115,000 de ₡29,400,000, «0%»**. En realidad es 0,39 %, y redondearlo a 0 desanima. Además el total ya incluye la tele que agregué después. |
| T11 Mover la pantalla en guías | sí | 7 (0) | En Hoy (pasos 2 y 3) y en el consejo de Deudas (1 y 2) arrastré hacia arriba y hacia abajo. **No se movió nada**: la pantalla queda bloqueada. No saltó, pero tampoco puedo ver lo que queda tapado. En el paso 2 de Hoy el monto quedó arriba, fuera de vista. En el consejo «Tu plan» el recuadro corta la línea «Primero Tarjeta BAC…». El consejo dice «el mes en que terminás», pero ese mes queda fuera del recuadro. Pago al mes: **₡370,000**. Formas: A subrayado, B resaltador, C no le vi nada en dos momentos, D etiqueta «Esto pagás al mes». Sin leer entiendo **B**: es lo que yo hago con un estado de cuenta. D es la más clara si uno lee. |

## Citas (en primera persona)
- T0: «Bien, 29,2 millones entre 6,494 la hora da 4,496. La cuenta está bien, pero ese 20 % no es mi tasa: la casa está al 9,5».
- T1: «Toqué Deudas y nada. Ni un "terminá primero la guía"».
- T2: «₡320,000, el 15… ¿hoy? No me lo dice. Y la burbuja "Más abajo" me tapa la línea».
- T3: «Me gusta que separe intereses y pólizas: así sí bajan 65 mil y no 320».
- T4: «Fácil. Pero 7,7 horas no son 7».
- T5: «¿₡640,000 este mes? Eso es mi pago contado dos veces. Ya pagué la vivienda y aquí sale pendiente».
- T6: «Cuota y mínimo los explica una sola vez, en el paso 1. Después solo pone la palabra».
- T7: «Le quitó 20 mil a lo de más sin preguntarme. Y "toca pagar el 5" estando a 15…».
- T8: «Guardó, creo. No me dijo nada».
- T9: «Una bolsita con ¢. Eso es céntimo, el colón es ₡».
- T10: «¿0 %? Pagué 115 mil. Poneme 0,4 %».
- T11: «Quise subir para ver el monto y no se mueve. Me quedo con B: es un resaltador, como en papel».

## Lo mejor
La matemática de las horas, los intereses y el umbral de 40 h cuadra al colón. «Ya pagué» con intereses y pólizas aparte es exactamente lo que un contador quiere.

## Lo peor
Al armar el plan no concilia lo ya anotado: el pago de «Todas mis deudas» se suma al de las deudas reales (₡640,000 / ₡660,000), la vivienda pagada sale pendiente y el historial queda vacío. Además, «lo de más» cambia solo al agregar la tele.

## Fuera del personaje
- **Suposiciones del modelo:** el ingreso neto de ₡1,123,500 lo estimé yo (CCSS 10,67 % y renta 2026 aproximada). Las tasas, cuotas y pólizas son inventadas pero creíbles. Que Carlos lea todo y recalcule es la exigencia del perfil llevada al extremo. Su preferencia por B es una inferencia mía. Que Carlos se quede en español sin tocar «English» también lo supuse.
- **Lo que vi y una persona real quizá no:** valores de los campos y el texto oculto por DOM. Supe que el segundo «Listo» era el del nombre por el error de Playwright. En la forma C no vi movimiento en capturas fijas; en un teléfono real quizá sí se nota.
- **Al revés:** el bloqueo del gesto lo probé con eventos táctiles CDP. En Safari real el «rebote» puede sentirse distinto. El salto de la página al abrir un consejo se nota más en vivo. Cerré hojas con Escape en vez de arrastrarlas, aunque conté el gesto igual.
- **Toques:** escribir un número cuenta como un toque. T5 sale alto (41) por eso: son unos 14 campos con su escritura más los botones.
