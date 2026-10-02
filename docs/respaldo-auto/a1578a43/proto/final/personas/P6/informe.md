# P6 · Josué, 22 · call center bilingüe, Heredia

Perfil: ₡550,000 al mes, ₡1,2 M en dos tarjetas, lee poco, teléfono en inglés.
Prototipo: `.claude/worktrees/union/app/index.html` (file://), 390×844 a 2×, locale en-US, táctil, reloj fijo 2026-10-15 10:00 -06:00.
Script: `pasos.py` (repite toda la sesión de punta a punta; corrió completo, sin errores de consola). Log: `toques.json` (repetición) y `toques-sesion.json` (sesión original). Capturas de la sesión: `NN-*.png` (01–79); las de la repetición están en `replay/`.

Los toques cuentan cada toque, cada campo que se toca para escribir y cada deslizada. Los «perdidos» son los que no llevaron a nada útil.

## Tareas

| Tarea | Logrado | Toques | Perdidos | Dónde buscó primero |
|---|---|---|---|---|
| T0 Primer uso | sí | 8 | 0 | Empezar |
| T1 Recorrido | sí | 5 | 1 | Siguiente |
| T2 Hoy sin tocar | a medias | 0 | 0 | la tarjeta azul |
| T3 Ya pagué | sí | 2 | 0 | botón Ya pagué |
| T4 Plata extra | sí | 3 | 0 | «¿Te cayó plata extra?» en Hoy |
| T5 Armá tu plan | a medias | 28 | 4 | pestaña Deudas (no estaba ahí) |
| T6 Cuota y mínimo | a medias | 3 | 0 | lista de Deudas |
| T7 Compra a cuotas | sí | 10 | 0 | «+ Agregar una deuda» |
| T8 Día de pago e idioma | sí | 7 | 0 | engranaje |
| T9 Dibujito y moneda | sí | 13 (6 la tarea + 7 para volver a ₡) | 2 | engranaje → Más |
| T10 Progreso | sí | 5 | 0 | la pantalla de Progreso |
| T11 Dedo en recorrido y consejo | sí | 19 | 0 | — |

### T0 · Primer uso (teléfono en inglés)
- **Idioma:** salió en **español** aunque el teléfono está en inglés (en-US). Arriba a la derecha hay un botón «English» que se ve bien (01). No lo toqué: soy tico y el español se me hace más fácil. Funciona igual, pero la app no hace caso al idioma del teléfono.
- Pasos: debés en total → pagás al mes → te llega al mes. «¿Cuánto te llega al mes?» y «Si te pagan por quincena, sumá las dos» calzan con mi vida (me pagan el 15 y el 30). Puse 550,000.
- **Número:** «377 h · ₡1,200,000, a ₡3,179 la hora de trabajo» (06). Lo entendí: son horas de trabajo. No leí los dos párrafos de abajo.
- Cita: «Ah, 377 horas trabajando para pagar las tarjetas. Diay, son como dos meses y resto de turnos.»

### T1 · El recorrido
- Vi «Saltar» y «Siguiente» de una vez, grandes y del mismo tamaño (07).
- **Toqué la pestaña Deudas a media guía: no pasó nada** (11). La guía se quedó en «2 de 4» y el toque se perdió, sin ningún aviso.
- En el paso 2 la guía me dejó «Ya pagué» arriba y la tarjeta con **cuánto y para cuándo quedó cortada fuera de la pantalla** («Todas mis deudas · Toca pagar el 15» quedó arriba del borde, 08). No se puede subir porque la pantalla no se mueve.
- Terminé con Siguiente → Siguiente → Listo. No leí los textos; solo los títulos.
- Cita: «Toqué Deudas y nada. Bueno, le doy siguiente hasta que se quite.»

### T2 · Hoy, sin tocar
- Respuesta: **₡70,000**, «Todas mis deudas», «Toca pagar el 15» (y hoy es 15).
- **Traba:** la pastilla «Más abajo» se pone **encima de «Todas mis deudas» y «Toca pagar el 15»** (15, 16; igual en la repetición, replay/05). Cinco segundos después sigue ahí. El monto se lee, pero la deuda y la fecha quedan medio tapadas. Después del pago tapa «hasta que te paguen el 30» (18).
- ¿Sé que la pantalla sigue hacia abajo? Sí, por «Más abajo». Es justo lo que tapa.
- Cita: «Son setenta mil… ¿para cuándo? Dice “toca pagar”… algo; esa burbuja me tapa la fecha.»

### T3 · Ya pagué
- La hoja venía con el monto lleno (₡70,000), intereses 0, pólizas 0 y la fecha de hoy. Abajo decía: «Bajan ₡70,000 de Todas mis deudas. Eso son 22 horas a casa.» (17). Toqué «Anotar el pago».
- **Confirmación:** la tarjeta cambió a «Todo lo de este mes está pagado · ₡70,000 en total. Nada más que hacer hasta que te paguen el 30.», salió el aviso «Logro nuevo: Primer pago anotado» y las horas bajaron de 377 a 355 (18).
- Notas: la fecha salió como «10/15/2026» (formato de EE. UU. por el teléfono en inglés). «Pólizas y cargos incluidos» no lo entendí; lo dejé en 0.
- Cita: «Fácil. Me salió “todo pagado” y un logro.»

### T4 · ₡50,000 de un trabajo extra
- Lo busqué primero en «¿Te cayó plata extra?», que estaba en Hoy, justo debajo. Monto 50000, deuda ya escogida, «Anotar el pago extra» (19–21).
- Confirmación: «Logro nuevo: Primer pago extra»; las horas bajaron a 340.
- Ojo: la hoja dice «Para un pago extra que ya hiciste». Si la plata me cayó pero todavía no la he pagado, no sé si va aquí. Igual la anoté.
- Cita: «Plata extra, ahí está. Tres toques.»

### T5 · Armá tu plan con mis dos tarjetas
- **Dónde busqué:** en Deudas, porque el recorrido decía «Tu plan está en Deudas». Ahí salió el consejo «Tu plan» y abajo no había ningún «Armá tu plan» (22–27). Volví a Hoy y lo encontré en «Tus próximos pasos · 01 Armá tu plan» (28). Ese ida y vuelta me costó 2 toques perdidos.
- Anoté BAC ₡800,000, mínimo ₡40,000, día 20, y Promerica ₡400,000, mínimo ₡25,000, día 5. En la tasa marqué **«No la sé»**: usa 36.48 %, el máximo legal. Lo de más: ₡5,000. Ahorro: vacío.
- **Sugerencia:** «Te sugiero empezar por Promerica. Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.» (37). **Por qué:** las dos dan igual porque le puse la misma tasa a las dos («No la sé»). Lo de «cobra más intereses» con tasas iguales no es exacto: la grande cobra más plata en intereses.
- **¿Cómo elegir la otra?** En ese paso no hay cómo: solo «Dale, por esa» y «¿Cuál me conviene?». Abrí «¿Cuál me conviene?» y salió un ejemplo que **empieza con «Debés ₡90,000 en una tarjeta al 36 % y ₡800,000 en un préstamo»**. Pensé que eran mis números. Yo no tengo préstamo (38). Después, en Deudas, encontré «La más pequeña primero / La más cara primero» con «los dos órdenes dan lo mismo… Elegí cualquiera» (42). Ahí sí se puede cambiar.
- **Traba grande al final (39–40):** «Este mes pagás **₡135,000**, porque ya anotaste pagos distintos a tu plan» y en la lista aparecen Promerica, **«Todas mis deudas · pagado el 15 · ₡70,000»** y BAC. En Deudas sigue «Suman ₡135,000: más que tu pago del mes (₡70,000)» con la fila de «Todas mis deudas», aunque «Debés en total» ya dice 2 deudas. Me asusté: pago 70 mil, no 135.
- **Las horas volvieron a 377** en Hoy (66), porque anoté los saldos de antes de pagar. Las «Horas a casa» siguen en 37. Para mí fue como si los pagos se hubieran borrado.
- Cita: «¿135 mil este mes? Yo pago 70. Y esa “Todas mis deudas” ya la había cambiado por mis tarjetas… ¿por qué sigue ahí?»

### T6 · Cuota y mínimo
- Mis tarjetas dicen **«mínimo»** en todos lados: en la lista de Deudas («mínimo ₡40,000 · 36.48% · toca pagar el 20») y en la hoja de BAC («Pago mínimo ₡40,000»). La Tele dice **«cuota»**.
- **Dónde lo explica:** solo en el paso 1 de Armá tu plan, debajo del tipo: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.», y en el campo: «Lo menos que el banco te pide pagar este mes.» La hoja de la deuda no lo explica.
- Antes de armar el plan, el consejo de Deudas decía **«Tu cuota ₡70,000»** (22) para un total de tarjetas. Después pasó a «Tus pagos». Las mismas palabras cambian de un momento a otro.
- Además, en la hoja de BAC: «Si sabés tu tasa, cambiala en Deudas.» Ya estoy en Deudas.
- Cita: «Mínimo es lo menos que pide el banco, eso sí lo sé. ¿Cuota? Lo del préstamo, creo. Al principio me dijo “tu cuota” y yo tengo tarjetas.»

### T7 · Compra a cuotas (tele ₡20,000 × 10)
- «+ Agregar una deuda» → tipo «Compra a cuotas». Las tres cajas son «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?» y «¿Qué día te la cobran?». **Se entienden** (48). El texto de arriba no lo leí.
- Después aparece en Deudas bajo «Tus cuotas · ₡20,000 al mes», en «Cuánto va a cada deuda este mes» («Tele · cuota · toca pagar el 25») y en Hoy («Más ₡200,000 en compras a cuotas, sin intereses: no entran en estas horas»). «Debés en total» subió a ₡1,400,000.
- **Lo que no vi venir:** el plan pasó de ₡70,000 a **₡85,000** y **«Lo de más» bajó de ₡5,000 a ₡0** sin avisar (51). La cuenta da, pero mis ₡5,000 de más desaparecieron sin que nadie me dijera nada.
- Cita: «Las cajitas bien. Pero ahora el plan dice 85 y lo de más en cero… yo no toqué eso.»

### T8 · Día de pago e idioma
- Engranaje → «Día de pago» (tenía 30) → 15 → bajé → «Guardar». La hoja se cerró. No vi ninguna confirmación, pero al volver a abrir decía 15.
- Me pagan el 15 **y** el 30, y solo hay un día. Puse 15.
- Idioma: «English» en Ajustes cambió todo al instante (56), y «Español» lo devolvió. Todo bien.
- Cita: «Bien. Solo que me pagan dos veces y solo me deja un día.»

### T9 · El dibujito de «Tu plata»
- Sin leer: **una bolsita de plata con «¢» adentro**. Pensé «mi plata». Ojo: es el signo de centavo **¢**, no el de colón **₡**.
- Ajustes → Más → «$»: **el dibujito cambió a una bolsa con «$»** (62) y todos los montos pasaron a «$». Dice «Solo cambia el símbolo. No se convierte nada.»: entonces mi deuda sería de «$1,400,000».
- Los botones de moneda miden 35–38 px de ancho, más pequeños que el resto.
- Para cerrar Ajustes arrastrando, el primer jalón solo subió el contenido y hubo que jalar otra vez (1 perdido cada vez, 2 en total).
- Cita: «Es una bolsita de plata. Con dólares le pone el signo de dólar. Lo devolví a colones.»

### T10 · Progreso
- **37 h** «horas a casa» (63–64).
- **Próximo sticker:** «Una semana de trabajo · 37 de 40 h · Faltan 3 h».
- **Pagado del total:** «Cuánto del camino llevás 8 %». Al tocarlo: «₡120,000 pagados de ₡1,520,000 · 8 % pagado» (65). Salté el consejo del tarrito sin leerlo.
- El tarrito se ve casi lleno, y cuadra con 37 de 40.
- Cita: «Llevo 37 horas, me faltan 3 para el otro sticker. Ocho por ciento. Poquito, pero algo.»

### T11 · El dedo durante el recorrido y el consejo; las cuatro formas
- **Primer intento descartado:** en la sesión, las primeras deslizadas usaron `Input.synthesizeScrollGesture`, que en esta página no mueve nada aunque no haya guía. Las repetí con eventos de toque reales: volví a abrir el recorrido desde Ajustes → Más → «Ver el recorrido otra vez» y repetí el consejo de Deudas. Los resultados de abajo son los de toque real, también en `pasos.py`.
- **Recorrido de Hoy, pasos 1–4 (67–71):** la pantalla **no se mueve** con el dedo (scrollY igual antes y después en los cuatro pasos). No saltó nada ni hubo parpadeo. Lo que sí molesta: en el paso 2 **queda tapada la parte de arriba** (monto, deuda y fecha) y no se puede subir para verla.
- **Consejo «Tu plan» de Deudas (72–73):** tampoco se mueve (467→467; en la repetición una vez 694→697, 3 px). **Recorte raro:** el marco que ilumina corta la tarjeta a media frase: «Primero Promerica, la más pequeña sin…» asoma debajo del marco y pasa encima del borde. El texto del consejo habla de «el mes en que terminás», pero ese dato queda fuera del marco, detrás de la tarjeta del consejo.
- **Mi pago al mes:** **₡85,000**.
- **Las cuatro formas (74–79):** A, subrayado azul bajo ₡85,000. B, fondo durazno detrás del número. C, el número late apenas: en 8 cuadros cada 250 ms casi no se nota y en reposo se ve igual que sin resalte. D, una etiqueta azul que dice **«Esto pagás al mes»**.
  - **Elijo D.** Son tres palabras y me dice qué es el número sin leer el párrafo. **A** es la segunda: el subrayado se ve rápido. **B** parece una mancha y **C** no la noté.
- Cita: «Cuando sale la guía la pantalla se queda pegada, no pasa nada raro. La de la etiquetita es la que entiendo: “esto pagás al mes”, listo.»

## Lo mejor
«Ya pagué» y «¿Te cayó plata extra?» están en Hoy, a la vista, con el monto ya lleno: cada uno se hizo en 2–3 toques y confirmó con horas y un logro. El número en horas se entiende sin leer.

## Lo peor
Armá tu plan deja a la vista la deuda inicial «Todas mis deudas» en «Cuánto va a cada deuda» y en el resumen: «Este mes pagás ₡135,000» y «Suman ₡135,000: más que tu pago del mes». Además, las horas de Hoy vuelven a 377 después de pagar. Para alguien que lee poco, es como si la app sumara mal o borrara sus pagos. Le sigue la pastilla «Más abajo», que tapa la deuda y la fecha en la tarjeta más importante de Hoy.

## Hallazgos para Wilmer (ordenados)
1. **Armá tu plan con pagos hechos a «Todas mis deudas»:** el resumen y Deudas muestran «Este mes pagás ₡135,000» con «Todas mis deudas · pagado el 15» en la lista, aunque esa deuda ya no está («En 2 deudas»). Capturas 39, 40, 42 y 46.
2. **Las horas vuelven a 377** después de armar el plan, si la persona anota los saldos de su estado de cuenta (de antes de pagar). Las horas a casa siguen en 37. Falta decir que los pagos ya anotados no se descuentan de los saldos nuevos. Capturas 28 y 66.
3. **«Más abajo» tapa «Todas mis deudas / Toca pagar el 15»** y después «hasta que te paguen el 30». Se queda fija. Capturas 15, 16, 18 y replay/05.
4. **Pestaña a media guía:** el toque se pierde sin aviso. Capturas 11 y 12.
5. **Paso 2 del recorrido:** la tarjeta del próximo pago queda cortada arriba y no se puede subir. Capturas 08 y 69.
6. **«¿Cuál me conviene?»** empieza con «Debés ₡90,000… y ₡800,000 en un préstamo»: parece que fueran los datos de la persona. Captura 38.
7. **«La que cobra más intereses»** cuando las dos tienen la misma tasa («No la sé» en las dos). Captura 37.
8. **Agregar una compra a cuotas pone «Lo de más» en ₡0** sin aviso, y el plan sube de 70 a 85 mil. Captura 51.
9. **Teléfono en inglés → la app sale en español.** El botón «English» está a la vista, así que no traba, pero no sigue el idioma del teléfono. Captura 01.
10. «Tu cuota» en el consejo de Deudas antes de armar el plan, para un total de tarjetas. Captura 22.
11. Fecha «10/15/2026» en formato de EE. UU. dentro de la hoja en español (sale del input nativo con locale en-US). Captura 17.
12. Un solo día de pago para quien cobra por quincena (Ajustes).
13. El dibujito de Tu plata usa «¢» (centavo), no «₡». Botones de moneda de 35–38 px de ancho.
14. Marco del consejo «Tu plan»: el texto de abajo asoma por debajo del marco, y lo que menciona el consejo («el mes en que terminás») queda fuera de lo iluminado. Captura 73.

## Fuera del personaje
**Qué es suposición del modelo:** que Josué deja la app en español aunque su teléfono esté en inglés (un bilingüe de call center bien podría tocar «English»); los números (mínimos 40 y 25 mil, «No la sé» en la tasa, ₡5,000 de más, días 20 y 5); que no lee párrafos sino solo títulos y números; que se asusta con ₡135,000; y la preferencia por D en el resalte. «Lee poco» lo traduje a no abrir textos largos, pero yo sí extraje todo el texto visible con el script para describirlo. Eso es más de lo que él vería.
**Lo que vi y una persona real probablemente no:** las coordenadas exactas que prueban que «Más abajo» tapa el texto, el scrollY que confirma que la página no se mueve durante la guía, el ancho de 35 px de los botones de moneda y la diferencia entre «¢» y «₡» en el ícono. También que la animación C existe, pero casi no se nota en 8 cuadros.
**Lo que una persona real vería y yo no:** la sensación del dedo cuando la pantalla no responde durante la guía (en un iPhone de verdad el rebote y el gesto se sienten distintos que con eventos sintéticos), el teclado del iPhone tapando campos (Playwright no lo dibuja), cómo se ve el selector de fecha nativo de iOS en inglés, y el cansancio real a los 28 toques de Armá tu plan. Además, toda la sesión usa Chromium con tamaño de iPhone, no Safari.
**Ruido del método:** dos toques del script cayeron en un elemento equivocado: un «Listo» detrás de la guía y un texto «BAC» fuera de la fila. Los quité del conteo porque una persona tocaría lo que ve. Las primeras deslizadas con `synthesizeScrollGesture` no movían la página ni sin guía. Por eso repetí T11 con eventos de toque reales.
