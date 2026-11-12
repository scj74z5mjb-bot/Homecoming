# Una cosa grande por pantalla · síntesis para Wilmer (Hoy, Progreso, elegir camino)

2026-09-30. Frente 4 de simplificar3. Junta la propuesta (`1-propuesta.md`, nueve maquetas), las dos pruebas simuladas (`2-p-mayor.md`, la tester; `2-p-hija.md`, la hija) y la crítica (`3-critica.md`). Miré las capturas de las nueve maquetas a 430 y 320 y las de la app actual. Nada del repo se tocó. Son propuestas: el spec cambia primero y lo aprobás vos.

La palabra que manda es **intuitivo**: que la persona sepa qué tocar sin leer. Cada variante se juzga primero por eso.

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f4-una-cosa/`

Dos cosas antes de leer la tabla:

1. **A la tester el paso «elegir camino» no le sale.** Con una sola deuda la app lo salta (ya es así desde 6g). Lo que la abrumó ese día fue la demo con «Dos caminos distintos». Las tres variantes de camino cambian la demo y lo que verá la hija; a ella no le cambian nada. Hoy y Progreso sí le pegan.
2. **Las maquetas se hicieron con «Tarjeta cara»** (4 deudas, salario). Todo lo que las dos personas dicen sobre «con una sola deuda» o «con mis 7 deudas» es imaginado a partir del texto de la propuesta, no visto en una maqueta.

---

## 0. En una pantalla

| | Cambia | Tester (60+, renta, 1 deuda) | Hija (muchas cuotas) | Qué se pierde (crítica) | Riesgo | Diseño | Esfuerzo |
|---|---|---|---|---|---|---|---|
| **Puerta única** | Toda «puerta» a más info se ve igual: 16 px, azul, 44 px de alto, dice qué hay detrás | Las filas azules con flecha «se ven como para tocar» | Las entiende; toca lo primero azul | Nada de fondo. Sobre la tarjeta azul el contraste queda en 5,8:1 (bajo 7:1 para vista mayor) | bajo | **Sí** (tamaños) | chico |
| **Hoy A** · primero el pago | Grande: el pago que sigue y «Ya pagué». Horas y «Te quedan» en dos tarjetas chicas. La lista del mes a un toque | Sabe qué hacer. Las dos tarjetas de abajo «no me hablan, pero ya no estorban». Segunda | Sabe qué hacer. El día 12 con tres pagos ve uno; los otros dos a un toque. Empate con C | Lista y «plata extra» a un toque. Contradice 6e3 (fecha) y 6f (3 pasos). Carrete de horas a 16 px | medio | Sí | medio |
| **Hoy B** · primero las horas | Grande: «1,268 h» con «unos 7 meses de trabajo». El pago debajo | Última. Lo grande no lo entiende; a 320 el botón queda fuera | No. Abre para pagar, no para que le recuerden 614 h; a 320 tocaría lo equivocado | Lo de A y, a 320, la acción fuera de pantalla: repite el problema de la sesión | **alto** | Sí | medio |
| **Hoy C** · solo el pago | Grande: el pago que sigue. Debajo la lista del mes con «Ya pagué» por fila. Sin horas ni «Te quedan» | **La prefiere**: con una deuda queda «una tarjeta y un botón» | **La prefiere**: la lista es su herramienta. Pide de vuelta «Te quedan ₡X hasta el 15» | Contradice §1 (tres datos en Hoy) y 6h (carretes). Se cae la regla «Tu plata = Hoy = recibo». «Me cayó plata extra» sin lugar | medio | Sí | medio |
| **Progreso A** · tarrito y tres puertas | Tarrito con «137 h» y tres filas: álbum, pagos, camino | **La prefiere**: cabe, un número, tres filas grandes | A 430 sí; a 320 «nada tocable, cambiaría de pestaña». «Lista de menú» | El sticker que cae pasa dentro de una hoja. A 320 nada tocable al abrir | medio | Sí | medio |
| **Progreso B** · corto a la vista | Tarrito, 3 stickers (uno ganado, dos que siguen), 3 últimos pagos | Última: «siete números antes de mis pagos», cajitas vacías | La que más informa; con 0 pagos vuelve a ser «no tenés nada» | La regla «los 2 que siguen» no existe (spec). Junta 10 % con horas | bajo | Sí | medio |
| **Progreso C** · lo ganado a la vista | Tarrito y solo los stickers que ya tenés, sin nombres. Lo que falta a un toque | Segunda. Le gusta ver; la frase «semana de trabajo» es lo peor; los 3 stickers de código «parecen mal impresos» | **La prefiere**: «la única que me da ganas de abrir» | Elimina «Cuánto del camino llevás» (capital pagado, §1). `stk_empty` está muerto y dice algo falso | medio | Sí | medio |
| **Camino A** · la app elige | El paso 4 desaparece. «Así arrancás» dice por cuál empezás y por qué; un enlace para cambiarlo | Sabe qué hacer. El enlace «con miedo, no lo toco». Segunda | **La prefiere**: «la app ya sabe lo que yo haría» | Contradice 6g y tu pedido de v7.29 (6e8 A 25: «su pago de {min} se suma al de {next}»). La persona no sabe que decidió | medio | Sí | **grande** |
| **Camino B** · una pregunta, dos botones | Se pregunta, pero con dos opciones de una línea y un número cada una | A medias: «sensación de examen» | Sí, «Seguir». Para quien compara | Pierde «Terminás todo en» por opción (6g). Faltan 2 estados de la sugerencia. Ojo 6e7 A | bajo | Sí | chico |
| **Camino C** · te sugiero, ¿dale? | La app propone una y pide un sí. La otra es un enlace | **La prefiere**: «me dicen cuál y me piden un sí» | Segunda: si queda pregunta, esta | La otra opción no trae número. «Te ahorra ₡X» sin «comparado con». Un estado daría un texto falso | bajo | Sí | chico |

**Donde los dos perfiles no coinciden:** Progreso (tester A, hija C) y camino (tester C, hija A). En Hoy los dos eligen C. Abajo digo por qué en cada caso.

Todas mueven el diseño porque todas usan la puerta única (tamaños, no tokens). Ninguna toca el motor ni `mathcheck.py` (verificado por el crítico; las cifras son las que la app calcula hoy).

---

## 1. La puerta única (atraviesa las nueve)

**Qué cambia.** Hoy hay tres formas de decir «tocá aquí y ves más»: 15 px azul en Hoy, 13 px gris en Tu plata, 11 px gris en el paso 4. Pasa a una sola: texto de 16 px en azul, flecha «›», 44 px de alto, y dice qué hay detrás («Ver los 4 pagos del mes», «Ver el álbum»), no «más».

**Tester.** Las filas azules con flecha «se ven como para tocar (tienen buen tamaño, no como el «¿Qué es?» chiquito de antes)». Los enlaces subrayados y las flechitas «›» pegadas a un nombre, en cambio, no los tocaría.

**Hija.** Las entiende. Toca lo primero azul que ve: eso es bueno cuando lo azul es la acción y malo cuando no (ver Hoy B).

**Qué se pierde.** Nada de fondo. Contraste calculado con los tokens: 6,9:1 de día y 8,1:1 de noche sobre tarjeta normal; 5,8:1 y 6,2:1 sobre la tarjeta azul de «Lo que sigue». Pasa 4,5:1; no llega al 7:1 que se recomienda para vista mayor, y es justo la tarjeta que más se mira. Un riesgo que la propuesta no dijo: en Hoy A y B la tarjeta azul se toca entera **y** tiene un botón adentro. Tocar al lado del botón abre la hoja de la lista. Ninguna tarjeta tocable de la app tiene hoy un botón dentro. Mejor que la puerta sea la fila, no la tarjeta, cuando hay botón.

**Diseño.** Sube `.card-link` de 15 a 16 px, unifica los tres aspectos. Sin tokens nuevos. Es §6: lo aprobás vos.

**Esfuerzo: chico.** Sirve aunque no elijás ninguna variante.

**Mejor captura:** `hoy-A-primero-el-pago/430-dia-abrir.png` (las tres puertas juntas).

---

## 2. Hoy

Lo que tienen en común las tres: se va la fecha («Hoy es miércoles 30…»; contradice 6e3, pedido tuyo de v7.23), se va la pista del calendario (queda en su hoja), «Tus próximos pasos» sale solo cuando falta algo y con un paso (6f dice tres y una barra «X de 4»), y el consejo del día sigue igual. Palabras al abrir: 171 → 56–60. A 320 el número grande **sí se ve** (hoy no se ve ninguno).

Una decisión que las tres necesitan y que la propuesta dio por resuelta: **dónde vive «Me cayó plata extra».** La propuesta dice que «sigue en Deudas». Es falso: lo verifiqué, solo existe en la tarjeta azul de Hoy (dos apariciones, líneas 1288–1289 de `index.html`). En A y B puede ir dentro de la hoja de la lista del mes; en C no hay dónde ponerlo. Y la hoja «¿Y si…?» le dice a la persona «anotalo con «Me cayó plata extra»»: tendría que adivinar dónde está.

### Hoy A · «Primero el pago»

**Qué cambia.** Lo grande es el pago que sigue: «₡40,000 · Préstamo familiar · Vence el 22» y un solo botón ancho, «Ya pagué». Debajo, «Ver los 4 pagos del mes › 2 ya pagados». Horas y «Te quedan ₡93,750 hasta el 15» en dos tarjetas chicas, cada una con su puerta.

**Tester.** «Eso lo entiendo sin leer: es lo que debo pagar este mes y cuándo.» Le tranquiliza que el botón sea para avisar, no para cobrar. No entiende «LO QUE SIGUE» (¿sigue de qué?; pondría «Tu próximo pago»), ni «137 ya en casa», ni «Hasta que te paguen» (a ella no le pagan). Esas dos tarjetas «ya no compiten con lo grande». A 320 lo de abajo sale cortado y eso, sin querer, le dice que la pantalla sigue. Sabría qué hacer: sí.

**Hija.** «La pantalla ya me dijo qué toca.» El día 12 tiene tres pagos: la tarjeta le muestra uno, los otros dos a un toque; hoy tiene que bajar cuatro pantallas, así que en la práctica es menos. «Te quedan ₡93,750 hasta el 15» es «la frase que más me sirve de toda la app para no gastar por emoción». Lo que ninguna arregla: el número grande sin explicar («₡79,250» para un Credix de ₡8,000, porque ahí va lo de más); ponerlo grande hace la duda más visible.

**Qué se pierde.** La lista del mes a la vista (para 1–2 deudas no se pierde nada; para la hija es un toque más). «Este mes ya pagaste ₡115,000 de ₡260,000» se vuelve «2 ya pagados». El carrete de las horas (6h) baja a 16 px: a ese tamaño casi no se ve rodar. Faltan dos estados de la fila chica «Te quedan…»: «No alcanza por ₡70,000» (el perfil de la tester) y «Agregá tus gastos básicos»; los textos existen, la maqueta no los muestra. Al «no sabía que la pantalla seguía» solo lo alivia (cabe en una pantalla a 932 px de alto; instalada en el Pro Max el alto útil es menor).

**Diseño y spec.** Puerta única; carrete chico o sin carrete (6h); tarjeta tocable con botón adentro (6e8 B). Spec: §1 se cumple, 6e3 y 6f cambian.

**Esfuerzo: medio.** Hoja nueva para la lista del mes; claves nuevas con plural y cero («Ver el pago del mes», «1 ya pagado», «ninguno todavía»).

**Mejor captura:** `hoy-A-primero-el-pago/430-dia-abrir.png`. A 320: `hoy-A-primero-el-pago/320-dia-abrir.png`.

### Hoy B · «Primero las horas»

**Qué cambia.** Lo grande es «1,268 h» con una referencia nueva: «Son unos 7 meses de trabajo. Ya trajiste 137 h a casa.» El pago y «Ya pagué» van en la segunda tarjeta.

**Tester.** «Me quedo ahí. ¿1,268 qué?» No trabaja: «pensaría que la app se equivocó de persona». A 320 lo grande tapa todo y «Ya pagué» queda fuera de la pantalla: «ahí me pasaría lo mismo que ese día». Última de las tres.

**Hija.** «Son unos 7 meses de trabajo» es la frase que más le hace sentir el tamaño real (con sus números, «unos 3 meses y medio»). Pero abre la app para saber qué pagar, «no para que me recuerden 614 horas»; le daría pereza abrirla. A 320 lo primero azul es «Ver deuda por deuda» y eso tocaría primero.

**Qué se pierde.** Lo mismo que A, más la acción fuera de pantalla a 320 (lo vi en `320-dia-abrir.png`: se ve «1,268 h», la referencia, la puerta, y el nombre del préstamo partido en tres líneas; el botón no). Es el problema de la sesión con otro número arriba. «Unos 7 meses» es una cuenta nueva (÷ 173) que no está en el motor ni en `mathcheck.py`, y no hay texto para quien debe menos de 173 h. Riesgo alto.

**Diseño y spec.** Igual que A, más el texto nuevo de la referencia.

**Esfuerzo: medio.**

**Mejor captura:** `hoy-B-primero-las-horas/430-dia-abrir.png`. El problema: `hoy-B-primero-las-horas/320-dia-abrir.png`.

### Hoy C · «Solo el pago»

**Qué cambia.** Hoy es el pago que sigue con «Ya pagué», y debajo la lista «Pagos de este mes» con lo pagado tachado y ✓ y lo que falta con su botón. Nada más: ni horas ni «Te quedan». Con una sola deuda, la lista no se muestra (propuesta; no hay maqueta).

**Tester.** La prefiere. La lista «es como el papelito que tengo pegado en la refri». Con su única deuda quedaría «una sola tarjeta y nada más: eso es lo que más me gusta de todo el frente». Sin horas ni «hasta que te paguen»: «para mí es alivio, no pérdida». Lo que la detendría: a 320 los nombres se parten letra por letra («Présta / mo / familiar»; viene de la app real, `320-dia-todo.png`): «pensaría que el teléfono está fallando». Las flechitas «›» junto al nombre no las tocaría.

**Hija.** La prefiere. «Es exactamente mi rutina de pago, sin abrir nada»: el 5 la tarjeta, el 12 bajo a la lista. Pero extraña «Te quedan ₡X hasta el 15» porque es lo que la frena en una compra a mitad de quincena, y no abre Tu plata («su ícono sigue siendo una medusa»). Pide C con esa fila de una línea debajo de la lista. Con todo pagado, tarjeta y lista dicen lo mismo: sobra una.

**Qué se pierde.** Es la que más producto pierde. §1 del spec dice que Hoy da tres datos (qué pagar, cuánto queda libre, horas en casa); C deja uno. 6h: los carretes de Hoy desaparecen. La regla «lo que te queda en Tu plata = Hoy = recibo» (6e9 B, probada en `v734test.py`) pierde una pata. «Me cayó plata extra» no tiene dónde vivir. Sin deudas, lo único en pantalla es «Todo pagado · ₡0», que ya hoy es engañoso. Si las horas son la cara del producto (CLAUDE.md: «muestra la deuda en horas de vida»), C saca esa cara de la pantalla que se abre todos los días. Es decisión tuya, no técnica.

**Diseño y spec.** Puerta única; carretes de Hoy (6h); §1 reescrito; qué pasa con «plata extra».

**Esfuerzo: medio.** Menos código que A (no hay hoja nueva), pero cambia §1 y una prueba, y hay que arreglar el corte de nombres a 320 (la lista con botón en la fila).

**Mejor captura:** `hoy-C-solo-el-pago/430-dia-abrir.png`. El corte de nombres: `hoy-C-solo-el-pago/320-dia-todo.png`.

**Por qué los dos eligen C.** Por razones distintas. La tester, porque con una deuda queda una tarjeta y un botón y nada que no entienda. La hija, porque sus pagos caen en cuatro fechas y la lista con «Ya pagué» por fila es lo que usa. A las dos les sirve A también («sabría qué hacer: sí» en las dos).

---

## 3. Progreso

Lo que tienen en común las tres: el tarrito se queda como es, «137 h» sigue grande, la caja de 26 logros con su propio desplazamiento se va de la pantalla principal, y **ninguna crece con el tiempo** (hoy: 12–15 pantallas a los 2 años). Palabras: 568 → 43–98. A 320, en las tres, al abrir se ve el tarrito y el número y **nada tocable** debajo del corte (lo vi en las tres `320-dia-abrir.png`): el tarrito ocupa el 60 % del alto. Achicarlo es arte aprobado; decidís vos. La hija lo dice claro: «a mí me hace bajar, a mi mamá no».

### Progreso A · «El tarrito y tres puertas»

**Qué cambia.** Tarrito, «137 h», «Ya trajiste 137 horas a casa.», «Faltan 36 para «Un mes de tu vida».» y tres filas azules: «Tu álbum · 9 de 26 stickers», «Tus pagos · 18 anotados · el último, el 12 de septiembre», «Cuánto del camino llevás · 10 %». Cabe en una pantalla a 430.

**Tester.** La prefiere. «Es lo contrario de lo que vi ese día: no hay que bajar.» Tocaría «Tus pagos» para ver que lo suyo quedó anotado. No sabe de qué es un «álbum», ni qué son las comillas de «Un mes de tu vida», ni «stickers» (diría «calcomanías»); «36 ¿qué?». Pero un frasco que se llena lo entiende sin leer.

**Hija.** A 430 tocaría «Tu álbum». A 320 «me quedaría mirando el tarrito y cambiaría de pestaña»: lo mismo que le pasó a su mamá con «Tus próximos pasos» cortado. «Cuánto del camino llevás · 10 %» como puerta: «¿para qué abrirla si ya me dijo 10 %?». Le parece «una lista de menú, no una pantalla de progreso».

**Qué se pierde.** El momento del sticker: 6h dice que al ganar un logro el sticker cae y se asienta al abrir Progreso; con el álbum a un toque, cae dentro de una hoja que la persona abre solo si toca «Tu álbum». Es lo único que da ganas de volver (hija) y queda detrás de una puerta que la tester «no sabe de qué es». «Deshacer el último pago» queda a un toque más. Detrás de «Cuánto del camino» hay una barra y dos cifras que casi nadie pide.

**Diseño y spec.** Puerta única; 6h (presentación del álbum) y §1 (barra de capital pagado a un toque).

**Esfuerzo: medio.** Dos hojas nuevas (álbum completo, historial completo).

**Mejor captura:** `progreso-A-tarrito-y-puertas/430-dia-abrir.png`. A 320: `progreso-A-tarrito-y-puertas/320-dia-abrir.png`.

### Progreso B · «Corto a la vista»

**Qué cambia.** Tarrito con «Ya trajiste 137 horas a casa. Llevás 10 % del camino.», una tira de tres stickers (el último ganado y los dos que siguen, con lo que les falta), los tres últimos pagos con fecha en palabras («12 de septiembre», no «2026-09-12») y «Ver los 18 pagos ›».

**Tester.** Última. La lista de pagos sí le sirve («nombre, fecha que entiendo, monto»). Pero «homecoming No. 07» en un cuadro vacío no le dice nada, y «en una pantalla que se llama Progreso hay siete números distintos antes de llegar a mis pagos». Los dos cuadros vacíos «me muestran lo que no tengo». A 320 se ve apretado (lo vi: los nombres se parten en tres líneas).

**Hija.** «Es lo que quiero ver de los logros: el que tengo y qué sigue.» Las fechas en palabras: «por fin». Pero con sus 0 pagos son tres cajitas grises «0 de 1», «0 de 8 h» y la lista vacía: «una pantalla de no tenés nada otra vez, más corta, pero igual».

**Qué se pierde.** Poco de lo que casi todos miran; es la que más respeta «no esconder lo que casi todos necesitan». Pero **la regla de «los 2 que siguen» no existe**: hay 7 grupos de logros en paralelo y tres sorpresas; nada dice cuál es «el siguiente». Sin esa regla no se puede construir ni probar; va al spec. Junta dos medidas de lo mismo (horas y %) en una frase.

**Diseño y spec.** Puerta única; 6h; la regla nueva.

**Esfuerzo: medio.** El código es chico; lo que cuesta es escribir y probar la regla.

**Mejor captura:** `progreso-B-corto-a-la-vista/430-dia-todo.png`. Apretada a 320: `progreso-B-corto-a-la-vista/320-dia-todo.png`.

### Progreso C · «Lo ganado a la vista»

**Qué cambia.** Tarrito, «Ya pasaste una semana de trabajo (40 h). A las 173 completás un mes.», y un tablero con los 9 stickers que ya tenés, sin nombres (el nombre sale al tocar). «Los que faltan › 17». «Tus pagos › 18 anotados». Se elimina «Cuánto del camino llevás» entero.

**Tester.** Segunda. «Son lindas y son mías; eso lo entiendo sin leer. Es la que más me hace querer volver.» Lo que la echa para atrás: la frase de arriba («tres números en dos líneas y ninguno es mío»; con «Ya trajiste 137 horas a casa.» le bastaba) y los tres stickers de código («8 HORAS», «1 SEMANA») que «parecen mal impresos; pensaría que se dañó algo». Su cierre: «C con la frase de A».

**Hija.** La prefiere. «Es como el álbum de la Selección.» «Para alguien que se siente abrumada, eso pesa más» que informar. Con sus datos reales tendría 2 stickers y un tablero casi vacío; el texto para los primeros días hay que hacerlo.

**Qué se pierde.** «Cuánto del camino llevás» es el único lugar donde la app dice capital pagado de capital total (§1). Las horas miden lo mismo con otra unidad; se pierde la unidad en colones. El texto para la persona nueva, `stk_empty` («Tu primer sticker llega a las 8 horas en casa»), lo verifiqué: está en el diccionario y ningún código lo usa, y además es falso: los stickers 01 y 02 (plan armado, lo básico) llegan antes de las 8 horas. Hay que escribirlo de nuevo. Los 3 stickers de código se ven de otra familia; en C es más visible porque el tablero es lo único.

**Diseño y spec.** Puerta única; 6h; §1 (capital pagado: como fila con puerta, o fuera de la app).

**Esfuerzo: medio.** Tablero nuevo, hoja de «los que faltan», texto nuevo para la persona nueva.

**Mejor captura:** `progreso-C-lo-ganado-a-la-vista/430-dia-abrir.png`.

**Por qué no coinciden.** La tester no sabe qué es un sticker, un álbum ni «Un mes de tu vida»; a ella le sirve lo que cabe en una pantalla con tres puertas grandes (A). La hija sí lo sabe y lo que la hace volver es ver lo ganado (C). Las dos, cada una por su lado, llegan al mismo puente: **C con la frase de A** («Ya trajiste 137 horas a casa. Faltan 36 para «Un mes de tu vida».»).

---

## 4. Elegir camino (paso 4 de Armá tu plan)

Lo que tienen en común las tres: **una sola deuda → el paso se salta** (ya es así). **Empate → no preguntar** (hoy la app pregunta igual y dice «Elegí cualquiera»; saltarlo no cambia ninguna cuenta, el resultado es idéntico por definición). Sacan «Bola de nieve» y «Avalancha» del paso y dicen «la más pequeña» y «la que cobra más intereses» («más cara» se entendía como «más grande»). Ojo: Deudas sigue diciendo «La más cara primero» y «Bola de nieve · Avalancha»; hasta que el frente de nombres decida, sería un quinto nombre.

Un hueco que las tres omiten y que **sí toca plata**: 6e7 A dice que al revisar un plan ya armado arranca seleccionado el camino que ya tenías. Lo que la propuesta vio en «Tarjeta cara» («Sugerido» en una, seleccionada la otra) no es un error, es esa regla; confunde, pero existe. Si B o C ponen «sugerido = seleccionado» al entrar, a quien vuelve a revisar su plan le cambian el camino sin que lo note, y con eso cambian todos los números de Deudas. Hay que decir qué pasa al revisar, en las tres.

### Camino A · «La app elige; cambiás después»

**Qué cambia.** El paso 4 desaparece: Armá tu plan pasa a 3 pasos. La app arranca con el camino que hoy sugiere y «Así arrancás» lo dice en una frase: «Empezás por Tarjeta principal: es la que cobra más intereses (36 %). Cuando quede en cero, lo que le pagabas pasa a la siguiente.» Abajo del botón, un enlace: «Prefiero empezar por la más pequeña» (cambia y recalcula ahí mismo).

**Tester.** Tocaría «Empezar mi plan». «Nunca sabría que había una decisión, y eso a mí no me molesta: es lo que hizo Wilmer conmigo.» El enlace: «no sabría qué pasa si lo toco; con miedo, no lo toco». No entiende si el 36 % es mucho, ni «cuota» contra «pagado el 8», ni quién aparta los ₡20,000. Prefiere que se lo digan en una pantalla corta aparte (C) antes que enterrado en «Así arrancás».

**Hija.** La prefiere. «Es la variante donde menos decido y más me dicen.» Con sus datos diría «Empezás por Credix zapatos, la más pequeña…»: «exactamente lo que yo ya hago, dicho en una línea». Pero si la app le pusiera la tarjeta al 36 % primero y ella quería su bola de nieve, la salida es el enlace, que a 320 queda a dos pantallas.

**Qué se pierde.** 6g (el paso 4 con los números) y **tu pedido de v7.29** (6e8 A, punto 25: «Ahí su pago de {min} se suma al de {next}», con monto y nombre): la frase nueva quita el monto y el nombre, y en la versión de intereses quita «en N meses». La persona no sabe que había decisión; el enlace no dice qué cuesta elegir la otra. La evidencia de «la app elige» es de pensiones y tarjetas, no de bola de nieve contra avalancha. Cuatro claves «Paso N de 4» por idioma, más lo que diga «4 pasos» en el recorrido. Es la única que **elimina** literalmente la pantalla que dijiste que querés eliminar.

**Diseño y spec.** Puerta única; 6g, 6e8 A 25, 6e7 A (al revisar debe respetar el camino guardado), cuenta de pasos.

**Esfuerzo: grande.** Cambia la estructura de Armá tu plan, la regla de qué camino se toma, el texto del resultado y `wiztest.py`.

**Mejor captura:** `camino-A-la-app-elige/430-dia-todo.png`.

### Camino B · «Una pregunta, dos botones»

**Qué cambia.** «¿Por cuál empezamos?» y dos opciones de una línea con un solo número cada una: «TE SUGIERO ESTA · Por la que cobra más intereses · Tarjeta principal, al 36 %. Pagás ₡404,354 menos de intereses: unas 58 horas de trabajo.» y «Por la más pequeña · Préstamo de la cooperativa. Queda en cero en 4 meses.» Botón «Seguir». Puerta «¿Cómo funciona esto? ›» a una sola hoja. 178 → 52 palabras; 18 → 6 cifras.

**Tester.** «Con dos cajas siento que me están pidiendo que decida y yo no sé de eso.» Compararía «₡404,354» con «4 meses», que no son la misma cosa; al rato, como una ya está marcada, tocaría «Seguir», «pero me tomaría un minuto y una pregunta a Wilmer». «Queda en cero en 4 meses» es «la línea más clara del frente». Sabría qué hacer: a medias.

**Hija.** «Seguir», ya viene marcada. «Por la que cobra más intereses» es mucho más claro que «La más cara primero». «Pagás ₡404,354 menos… unas 58 horas» son dos números para una idea; con uno alcanza. «Empezamos» le gusta: «suena a que la app va conmigo».

**Qué se pierde.** «Primera en caer», «Terminás todo en» e «Intereses» por opción (6g las exige); quien compara pierde «cuándo termino». La regla de las 40 horas ya no se dice. Faltan dos estados de la sugerencia que el código sí tiene (`wz_rec_snow_cheaper`: la más pequeña también es la más barata; `_tiny`: la diferencia es menos de una hora). Y el hueco de 6e7 A. Riesgo bajo.

**Diseño y spec.** Puerta única (reemplaza el «¿Qué es?» de 11 px); 6g y 6e7 A.

**Esfuerzo: chico.** Es el mismo paso con menos texto; los dos cuadros siguen siendo radio.

**Mejor captura:** `camino-B-una-pregunta-dos-botones/430-dia-abrir.png`.

### Camino C · «Te sugiero… ¿dale?»

**Qué cambia.** «Te sugiero empezar por Tarjeta principal», una línea con el porqué («Es la que cobra más intereses (36 %). Empezar por ella te ahorra ₡404,354: unas 58 horas de trabajo.»), un botón «Dale, por esa» y un enlace «Prefiero empezar por la más pequeña: Préstamo de la cooperativa». 178 → 44 palabras; cabe en una pantalla a 320 y a 430, día y noche.

**Tester.** La prefiere. «Alguien me está diciendo qué hacer y me pide un sí. Eso es lo que yo quería ese día.» «Dale» lo entiende; a su edad diría «Sí, por esa». Otra vez «trabajo»: «con «te ahorra ₡404,354» tenía suficiente». El enlace no lo tocaría, y no lo necesita.

**Hija.** Segunda. «Dale, por esa» le suena a su amiga, no a un banco. Con sus datos el «solo» de «ahorraría solo ₡190,723» la tranquiliza. Lo que ve: si la sugerencia no es la suya, el enlace no dice qué gana ni qué pierde; con un nombre largo («Tasa Cero BAC (tele)») el título se parte en tres líneas a 320.

**Qué se pierde.** La comparación: la otra opción no trae número. «Te ahorra ₡404,354» sin «comparado con empezar por la más pequeña» puede leerse como ahorro absoluto; si Deudas después dice otra cosa, la confianza en el número cae. En el estado «la más pequeña también es la más barata» el texto propuesto diría algo falso («ahorraría solo ₡X» negativo): hay que escribir ese caso. Y el hueco de 6e7 A. Riesgo bajo.

**Diseño y spec.** Puerta única; 6g; 6e7 A; «Dale» o «Sí».

**Esfuerzo: chico.** Mismo paso, una opción a la vista, la otra como enlace.

**Mejor captura:** `camino-C-te-sugiero-dale/430-dia-abrir.png`. A 320: `camino-C-te-sugiero-dale/320-dia-abrir.png`.

**Por qué no coinciden.** La hija ya hizo bola de nieve por su cuenta y la app le sugiere justo eso: por eso A le calza (no decide nada y queda como ella quería). La tester no sabe de caminos y quiere que le digan cuál con un sí: C. Las dos ponen B de última o penúltima. Y para la tester real, con una deuda, nada de esto aparece.

---

## 5. Los textos: qué está completo en español y qué falta

**Completo y en español** (verificado en `medidas-despues.json`, texto de cada maqueta; ninguna trae inglés): los textos de las nueve maquetas con «Tarjeta cara», tal como están en la propuesta. Coinciden palabra por palabra.

**Falta escribir** (la propuesta lista 14 textos nuevos; contando plurales, ceros y estados son unos 24):
- Plurales y ceros: «Ver el pago del mes», «1 ya pagado», «ninguno todavía», «1 anotado», «todavía ninguno», «Falta 1», «Tu 1 sticker», «Los que faltan · 0».
- Hoy A/B, la fila «Te quedan…» en sus dos estados: «No alcanza por ₡70,000» y «Agregá tus gastos básicos».
- Hoy B: «Son unos 7 meses» con menos de 173 h (¿«unas 3 semanas»? ¿«menos de un mes»?). No hay regla.
- Camino B y C con la sugerencia «la más pequeña» (están en prosa en la propuesta, no en maqueta) y los dos estados que faltan (`wz_rec_snow_cheaper`, `_tiny`).
- Camino A con la sugerencia «la más pequeña» (en prosa, no en maqueta).
- Progreso C para la persona nueva: `stk_empty` no sirve (muerto y falso).
- «LO QUE SIGUE»: la tester lo leería como «lo que sigue en la pantalla» y pondría «Tu próximo pago». Es texto que ya existe (`eb_next`); va al frente de nombres.
- «Dale, por esa» o «Sí, por esa».
- El inglés de todo, antes de la prueba de paridad (regla 7).

Nada de esto arma frases por pedazos si cada texto va como clave con marcadores.

---

## 6. Recomendación (separada de los datos; podés ignorarla)

**Confianza: media.** Las dos personas son simuladas por el mismo modelo que hizo las maquetas; lo único real es el relato de la sesión.

1. **La puerta única: sí.** Confianza alta. No pierde nada, sirve con cualquier variante y arregla la puerta más chica de la app en la pantalla que más querés arreglar. Con un ajuste: donde hay botón adentro de la tarjeta, que se toque la fila, no la tarjeta.

2. **Empate → no preguntar, y fechas en palabras: sí.** Confianza alta. No pierden nada.

3. **Hoy: A, con tres ajustes.** Confianza media. Las dos personas eligieron C, y eso pesa. Elijo A porque C saca las horas de la pantalla que se abre todos los días, y las horas son la cara del producto (CLAUDE.md, §1, 6h): esa es una decisión tuya, no mía. A también pasa la prueba de «sabría qué hacer» con las dos, y pierde lo menos. Los ajustes: (a) con una sola deuda, sin la puerta «Ver el pago del mes» (la tarjeta ya es la lista: es lo que la tester más quiere); (b) la fila «Te quedan…» con sus dos estados escritos; (c) «Me cayó plata extra» dentro de la hoja de la lista, y que «¿Y si…?» diga dónde está. **Si decidís que las horas no tienen que estar en Hoy, entonces C con la fila «Te quedan ₡X hasta el 15 ›» debajo de la lista** (lo que pidió la hija; mantiene la regla de Tu plata) y con el corte de nombres a 320 arreglado antes.

4. **Progreso: C con la frase de A y una fila «Cuánto del camino llevás › 10 %».** Confianza media. Es el puente que las dos personas armaron solas: el tablero de lo ganado (hija) con «Ya trajiste 137 horas a casa. Faltan 36 para «Un mes de tu vida».» (tester), y la fila del camino para no perder el capital pagado (§1). Pendiente antes de spec: el texto para la persona nueva (`stk_empty` no sirve), y algo tocable que asome a 320 debajo del tarrito (o el tarrito más chico: arte aprobado, decidís vos). Los 3 stickers de código se ven rotos entre los de Astra; eso ya está en pendientes.

5. **Camino: C, con 6e7 A respetada y los dos estados escritos.** Confianza media. Es la que más calza con «intuitivo» sin eliminar la decisión: un botón, un sí, y la otra opción a la vista. No A, porque quita la frase con monto y nombre que pediste hace dos días (6e8 A 25) y la persona no sabe que decidió; y es la de más esfuerzo. No B, porque a la tester le deja «sensación de examen». Si querés eliminar el paso de verdad (A), primero hay que decidir qué pasa con tu pedido de v7.29 y con quien vuelve a revisar el plan. Y recordá: **a la tester real este paso no le sale**; lo que la abrumó fue la demo.

6. **Antes de construir, probar con 5 personas** como dice la propuesta (§7): maqueta en el teléfono, sin explicar, «¿qué harías aquí?». No cuesta código y es la línea base con personas reales que el crítico de completitud pidió.

Orden de esfuerzo si aprobás todo: puerta única (chico) → camino C (chico) → Hoy A (medio) → Progreso C+A (medio).

---

## Cómo llegué aquí

- **Supuse** que «intuitivo» se juzga como lo hicieron las dos pruebas: al abrir, ¿sabe qué tocar sin leer? Después, ¿entiende lo grande? Después, cuánto se pierde. La cantidad de palabras la dejé de última: bajó en todas y no hay un número defendible (r5).
- **Pesé más** lo que las dos personas vieron en las capturas y que yo pude confirmar mirándolas (Hoy B a 320 sin botón; Progreso A/B/C a 320 sin nada tocable; los nombres partidos en Hoy C; Camino C completa a 320), que sus preferencias, que son del mismo modelo. Del crítico pesé más lo verificable en el código: confirmé con grep que `stk_empty` no se usa y que «Me cayó plata extra» solo existe en Hoy; el contraste y las secciones del spec las tomo de él sin recalcular.
- **Pesé más** el relato real de la sesión que las simulaciones: por eso insisto en que el paso 4 no le sale a la tester y en que ninguna variante pone una señal de que la pantalla sigue (eso es del frente de primer uso).
- **Dudas:** (1) No sé si la gente abre Hoy para pagar o para ver cómo va; eso decide entre A y B/C y no hay dato. (2) No sé cuánto pesa el álbum en que la gente vuelva; decide entre Progreso A y C. (3) Todo se midió en Chromium a 932 px de alto; instalada en el Pro Max el alto útil es menor y las «1,0 pantallas» pueden cortar algo. (4) Las versiones «con una deuda» y «con 7 deudas» no existen en maqueta. (5) No verifiqué si `checkAchievements` dispara la caída del sticker dentro de una hoja (Progreso A).
- **Sesgos:** soy el mismo modelo que escribió la propuesta, las dos pruebas, la crítica y buena parte de los textos de la app. Eso empuja a dos cosas: a preferir la variante que menos pierde (Hoy A) por encima de la que las dos personas eligieron (Hoy C), y a encontrar atractivo «la app elige» por la evidencia de opciones por defecto, que no es de este caso. Por eso la recomendación va aparte y con la salida a C escrita al lado.
