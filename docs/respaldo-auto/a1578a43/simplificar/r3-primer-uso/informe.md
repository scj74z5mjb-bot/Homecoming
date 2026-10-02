# R3 · Primer uso y recorridos: qué dice la evidencia

Investigación del 2026-09-30. Esta ronda mide e investiga. **No propone cómo reescribir Homecoming.** Las 8 reglas del final son criterios para juzgar propuestas futuras, no pantallas nuevas.

Todo se compara contra la única observación real: la beta tester de más de 60 años, sin salario, que vive de una renta y tiene una deuda informal (`docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`).

Archivos al lado: `tour_medir.py` (script), `tour-medidas.json` (datos), `capturas/T-*.png` (14 capturas), `fuentes/andersen2012.pdf` y `.txt` (el único artículo revisado por pares que leí completo). Los números del camino completo (palabras, pantallas, botones) vienen de M3 (`../m3-primer-uso/informe.md`); no los volví a medir. Consola: 0 errores.

## Aviso: qué tan verificado está esto

- **Leí completas:** 8 páginas de Nielsen Norman Group (NN/g) y el artículo de Andersen y otros (CHI 2012), en PDF. La página de Chameleon la leí, pero la resume un modelo pequeño: tomé solo los números.
- **El proxy bloqueó** GOV.UK, el INEC, la UCR, PubMed Central, el artículo de Décieux, Survey Practice, la UBC (Leung 2012), Infobae y El Observador. De esas fuentes tengo **solo el resumen del buscador**. Lo marco así: «(resumen del buscador)». El dato existe según el buscador, pero yo no leí la página.
- **Casi toda la literatura es de EE. UU. y Europa, y en inglés.** Las únicas fuentes de Costa Rica son el INEC y la UCR, y ninguna habla de apps. No encontré ningún estudio de recorridos o de onboarding hecho en Costa Rica, en Centroamérica o en español. En cada regla digo si eso importa.

## Lo principal, en números

**En Homecoming (v7.50, Chromium, 320×568 y 390×844, perfil de la tester: renta ₡250 000, deuda ₡80 000, pago ₡20 000):**

1. **Antes de ver algo propio** («Tus horas»), la persona pasa por 5 pantallas con **205 palabras** y 3 preguntas obligatorias. Las 3 piden sumar o saber un número: «Sumá tarjetas, préstamos, todo», «Sumá lo que pagás…», «Tu salario neto: lo que te depositan después de las cargas sociales» (M3).
2. **Después de ver sus horas**, antes de poder usar la app, le sale un recorrido de **4 tarjetas con 100 palabras**. Después, cada pestaña tiene 2 consejos más (143 palabras entre las 3) (M1, M3).
3. **Nada del primer uso nombra la renta ni la pensión.** La ayuda de la pregunta 3 dice «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.» La primera tarjeta del recorrido dice «Es lo que debés, contado en horas de tu **trabajo**». A una persona que vive de una renta, eso no le describe nada.
4. **La capa oscura del recorrido no bloquea los toques.** Todo lo que se ve atenuado se puede tocar (medido, abajo). A 390×844, en el paso 1, **8 botones** siguen activos debajo de la capa, fuera de la ventana iluminada. «Ya pagué» y «Me cayó plata extra» están ahí, a 6 px por debajo de la tarjeta.
5. **Si toca «Ya pagué» atenuado** (390×844, paso 1): se abre «Registrar el pago», **el recorrido desaparece sin aviso y queda como visto**. No vuelve al recargar.
6. **Si toca la pestaña «Deudas»** en el paso 1: el recorrido de Hoy se cierra y **arranca otro**: «1 de 2 · Tu plan». O sea, sale de un recorrido y cae en otro.
7. **Si cierra o recarga la app a mitad del recorrido**, el recorrido **no vuelve nunca**, y los consejos de las otras pestañas tampoco se activan. En el código, el recorrido solo arranca cuando se toca «Entrar» (o se abre el ejemplo).
8. **«Saltar» no es difícil de ver en Chromium**: 16 px, negrita, 52 px de alto, contraste de 5,78:1 (pasa el mínimo de 4,5:1). **Lo que sí mide mal es la distancia.** «Saltar» queda **97 a 226 px por encima** de lo iluminado a 320 px, y **97 a 550 px** a 390 px. En el paso 4, lo iluminado es la barra de pestañas, al fondo de la pantalla, y los botones quedan arriba.

**En la evidencia:**

9. En un experimento de NN/g con 70 personas, **leer el tutorial no ayudó**: 91 % de éxito con tutorial contra 94 % sin él, y la tarea se les hizo **más difícil** (4,92 contra 5,49 de 7; p = 0,047).
10. Con 45 000 jugadores (Andersen y otros, 2012), los tutoriales **no cambiaron nada en los 2 juegos simples**. Solo ayudaron en el juego complejo: hasta 29 % más tiempo jugado. Ahí, la ayuda que sale en el momento dio **40 % más niveles** que la ayuda dada al principio.
11. Recorridos de 3 o 4 pasos: **72–74 %** los terminan. De 7 pasos o más: **16 %** (Chameleon, datos de su propia herramienta, sin revisión externa).
12. Encuestas web: anunciar 10 minutos en vez de 30 sube de **62,4 % a 75 %** los que empiezan, y de **46,8 % a 68,2 %** los que terminan (Galesic y Bosnjak, 2009, revisado por pares).
13. **Costa Rica:** el 36,8 % de la gente ocupada trabaja en la informalidad (INEC, 2026). De las 546 225 personas de más de 65 años, **solo el 44 % tiene pensión contributiva**, el 17 % tiene la del Régimen No Contributivo y **cerca del 39 % no tiene ninguna** (UCR, 2024). Las dos cifras vienen del resumen del buscador. Por eso, el caso de la tester no es raro.

## 1. Lo que medí hoy en el recorrido

Tres pasos con el perfil de la tester: bienvenida, «Saltar» en el nombre y las 3 preguntas (80 000 / 20 000 / 250 000). Después toqué «Entrar». En cada caso volví a empezar desde cero. Reloj fijo al 2026-09-30, español.

### 1a. Dónde está cada cosa, paso por paso

| Tamaño | Paso | Tarjeta (y) | «Saltar» (y, tamaño) | Ventana iluminada (y) | Distancia de «Saltar» a la ventana | Botones activos bajo la capa, fuera de la ventana |
|---|---|---|---|---|---|---|
| 320×568 | 1 «Tu deuda, en horas» | 8–322 | 188, 246×52 | 407–490 | 166 px | 5 (Me cayó plata extra + 4 pestañas) |
| 320×568 | 2 «Cuando pagués, tocá aquí» | 76–394 | 260 | 411–467 | 98 px | 8 (logo, Tema, Ajustes, Me cayó plata extra, 4 pestañas) |
| 320×568 | 3 «Hasta que te paguen» | 8–348 | 214 | 433–490 | 166 px | 5 (03 Tus gastos básicos + 4 pestañas) |
| 320×568 | 4 «Tu plan está en Deudas» | 8–348 | 214 | 493–568 | 226 px | 4 |
| 390×844 | 1 | 8–262 | 188, 154×52 | 347–541 | 107 px | **8** (Ya pagué, Me cayó plata extra, 01 Armá tu plan, 02 Pagos de este mes, 4 pestañas) |
| 390×844 | 2 | 17–248 | 175 | 324–380 | 97 px | 6 |
| 390×844 | 3 | 8–239 | 166 | 324–512 | 105 px | 9 |
| 390×844 | 4 | 8–239 | 166 | 769–844 | **550 px** | 9 |

- Contraste: «Saltar» 5,78:1 (texto índigo sobre celeste); «Siguiente» 6,54:1; el texto de la tarjeta 6,59:1, en 15 px; el conteo «1 de 4» en 12 px.
- La capa oscurece al 62 %. Lo atenuado se sigue leyendo (captura `T-390x844-paso1.png`: «Ya pagué», «Me cayó plata extra» y «Tus próximos pasos · 01 Armá tu plan» se leen bien).
- El «Saltar» del nombre, en la pantalla anterior, tiene el mismo estilo (16 px, celeste, y = 403 a 390 px). La tester ya había visto un «Saltar» igual, en otro lugar y para otra cosa.

### 1b. Qué pasa cuando toca fuera de la tarjeta

| Qué toca (paso 1) | 320×568 | 390×844 |
|---|---|---|
| «Ya pagué» atenuado | Queda debajo de la tarjeta: el toque cae en «Siguiente» y pasa al paso 2 | **Abre «Registrar el pago». El recorrido se cierra sin aviso y queda como visto (`toured = true`)** |
| Un lugar vacío de la capa (borde izquierdo) | Nada | Nada |
| Pestaña «Deudas» | Se cierra el de Hoy y **arranca «1 de 2 · Tu plan»** en Deudas | Igual |
| Desplazar con el dedo | La página se mueve 400 px, la ventana sigue a la tarjeta de horas y la tarjeta del recorrido se queda arriba | Igual; la tarjeta de horas sale de la pantalla (y = −47) |
| Recargar sin terminar | **El recorrido no vuelve**; `toured` queda sin valor y los consejos de las pestañas no se activan | (no medido; mismo código) |

M3 ya había medido tocar la pestaña Hoy: el recorrido se cierra sin aviso, queda como visto y no vuelve. Eso calza con lo que contó Wilmer: «tocó la pestaña Hoy y volvió a la misma pantalla».

**Qué explica esto de lo que le pasó a la tester, y qué no:**
- *No vio «Saltar» ni «Siguiente».* Tamaño y contraste no alcanzan para explicarlo: son botones grandes y bien contrastados en Chromium. Lo que sí medí: lo iluminado queda 100 a 550 px lejos de los botones, y lo atenuado se sigue leyendo. La evidencia (sección 2c) dice que las personas mayores y las que leen con esfuerzo miran un campo más angosto. Es una explicación posible, **no probada**. Además, ella usó v7.4x, no v7.50: el diseño que vio pudo ser otro.
- *Se puso a leer lo de abajo.* A 390 px, «Tus próximos pasos» y «01 Armá tu plan» se leen debajo de la ventana. Esto sí lo reproduje.
- *Tocó Hoy y «volvió a la misma pantalla».* Reproducido (M3).

## 2. Qué dice la evidencia, pregunta por pregunta

Separo **datos** (alguien midió a personas) de **opinión de expertos** (alguien con experiencia lo recomienda, sin medir o sin publicar la medición).

### 2a. ¿Cuándo ayuda un recorrido y cuándo estorba?

**Datos:**
- **NN/g, Kendrick, 2020.** Prueba remota con 70 personas (35 por grupo) y 4 apps de iPhone. Con tutorial: 91 % de éxito; sin tutorial: 94 %, diferencia no significativa. Tiempo: 93,5 s contra 85,2 s, no significativo. **Dificultad percibida: 4,92 con tutorial contra 5,49 sin tutorial** (escala de 7, más alto es más fácil; p = 0,047). Conclusión textual: «tutorials don't make users faster or more successful at completing tasks; on the contrary, they make them perceive the tasks as more difficult».
- **Andersen y otros, CHI 2012** (revisado por pares). 45 000 jugadores, 3 juegos, 8 versiones de tutorial asignadas al azar. En los 2 juegos simples y parecidos a otros, **tener tutorial no mejoró nada**; con tutorial en contexto, en uno de ellos volvió **3,5 % menos gente**. Solo en el juego complejo y raro (Foldit), el tutorial subió el tiempo de juego hasta **29 %**. Frase clave: «players seem to learn more from exploring than from reading text».
- **Vevo** (caso de industria): quitar el tutorial subió los inicios de sesión 9,69 %, con 160 000 personas. **No verificado**: viene de un blog de CleverTap, que vende herramientas de retención; no encontré el informe original.

**Opinión de expertos:**
- NN/g (Kendrick, 2020, y Laubheimer, 2023) dice que el onboarding se justifica solo en 3 casos: cuando se necesitan datos para arrancar, cuando la app es muy personal, o cuando lo que hace es muy poco común. El carrusel de tarjetas «make[s] the interface appear more complicated than it actually is».

**Lectura para Homecoming:** la evidencia no dice «nunca un recorrido». Dice que el recorrido ayuda cuando lo que se enseña **no se descubre usando**, y que en lo demás no ayuda y hasta estorba. «Deuda en horas» es una idea poco común (el caso Foldit). «Tocá Ya pagué» o «las pestañas están abajo» no lo son.

### 2b. Recorrido al entrar («modal») contra ayuda en el momento

**Datos:**
- **Andersen 2012:** en el juego complejo, la ayuda que aparece **cuando hace falta** dio **40 % más niveles y 16 % más tiempo** que la misma ayuda dada al principio. En los juegos simples no hubo diferencia. **Ojo con el botón de ayuda:** en un juego, tener un botón «ayuda» bajó los niveles **12 %** y el tiempo **15 %**. Solo el 31 % de los jugadores lo usó. Los autores no saben por qué.
- **Chameleon** (datos de su herramienta): los recorridos que la persona abre tocando algo los termina el **67 %**; los que salen solos después de un rato, el **31 %**. En esos mismos datos, la mitad de las ventanas modales se cierran sin leer (~50 %). Es software de empresas en computadora, no apps de teléfono para el público.

**Opinión de expertos:**
- NN/g (Harley, 2014): la memoria corta «fades in about 20 seconds»; «Bombarding users with frequent hint screens causes them to dismiss hints more quickly»; un consejo a la vez, corto y en su momento.
- NN/g (Kendrick, 2020, heurística 10): la ayuda que se muestra sin pedirla tiene que ser «easy to ignore» y «accessible elsewhere».

**Lectura para Homecoming:** hoy el recorrido de Hoy sale solo, al entrar, con 4 tarjetas seguidas (100 palabras). La tarjeta 2 explica un botón («Ya pagué») antes de que exista la necesidad de pagar. Las tarjetas 3 y 4 explican cosas que la tester no iba a usar ese día.

### 2c. Cuando «Saltar» no se ve

No encontré ningún estudio que mida esto directo, o sea, cuánta gente no ve el botón de saltar de un recorrido. Lo más cercano:

**Datos (del fenómeno, no de apps):**
- **Campo visual útil que se achica con la edad** (Ball, Owsley y otros; hay mucha literatura revisada por pares). Con los años se angosta el área de la que se saca información en una sola mirada. Pesa más la atención que la vista. Las personas con un campo útil más chico «tienen dificultad para dejar de mirar» lo que las atrapó (PubMed 22048613, resumen del buscador). **Aplicarlo a un teléfono es inferencia mía**: esos estudios miden manejo y caídas, no pantallas.
- **NN/g, Nielsen, 2005** (50 personas, patrocinado por Pfizer): quienes leen con esfuerzo tienen «a narrow field of view» y «miss objects outside the main flow of the text they're reading». Además, «Having to scroll breaks lower-literacy users' visual concentration».
- **NN/g, Fessenden, 2018** (seguimiento ocular, 120 personas, **en computadora**): el 57 % del tiempo de mirada cae en la primera pantalla y el 74 % en las dos primeras. Advierte de los «false floors», donde la pantalla parece terminar aunque siga. Esto calza con que la tester no sabía que Hoy seguía hacia abajo.

**Opinión:** Harley (NN/g, 2014) pide que la ayuda se distinga de la interfaz real. En Homecoming, «Saltar» del recorrido y «Saltar» del nombre son iguales.

**Lectura:** en v7.50 el problema no es el contraste. Es que lo iluminado (brillante, en medio de algo oscuro) jala la vista, y los botones quedan 100 a 550 px lejos. No hay datos que prueben esto con personas en Homecoming. Es la hipótesis que hay que probar con gente.

### 2d. Personas que tocan fuera del recorrido

**Datos, y no dicen lo mismo:**
- **Kelleher y Pausch, CHI 2005** (revisado por pares): un tutorial que **bloquea** todo menos lo que hay que tocar (una «plantilla») contra el mismo tutorial en papel. Resultado: **26 % más rápido, menos errores y menos ayuda de otra persona.** (Resumen del buscador; no leí el artículo.) Compara contra papel, no contra un recorrido que no bloquea.
- **Andersen 2012**: bloquear los toques fuera del tutorial **no cambió** cuánto jugaron ni cuánto volvieron, en ninguno de los 3 juegos: «we found no evidence supporting the practice of restricting player freedom».

**Convención de plataforma (opinión):** Material Design (Google) dice que tocar la capa oscura cierra el diálogo, salvo cuando se necesita una decisión. Apple no lo dice igual. No verifiqué la página de Apple.

**Lectura:** la evidencia no dice si conviene bloquear o dejar tocar. **Lo que sí muestran las mediciones es que Homecoming hace las dos cosas a medias.** La capa oscura *parece* bloquear, pero deja tocar. Tocar lo atenuado cierra el recorrido sin decir nada, o lo cambia por otro (Deudas). Y si se interrumpe, no vuelve. No encontré una fuente que diga que un comportamiento invisible e irreversible es aceptable. NN/g pide que lo que se cierra se pueda encontrar después.

### 2e. ¿Cuántas preguntas aguanta una persona antes de ver valor?

**Nadie tiene un número mágico.** Lo que hay:

**Datos:**
- **Galesic y Bosnjak, 2009** (revisado por pares, encuesta web): anunciar 10, 20 o 30 minutos. Empezaron 75 %, 64,9 % y 62,4 %; terminaron 68,2 %, 56,8 % y 46,8 %. Las preguntas del final se respondieron más rápido y con menos cuidado.
- **Peytchev, 2009** (revisado por pares): el abandono lo predicen cosas que la persona **solo ve después de empezar**. Las preguntas que piden **hacer cuentas de cabeza** y las introducciones de un tema nuevo pesan más. Menos escolaridad, más abandono. (Leí el resumen; no tengo el tamaño de la muestra.)
- **Baymard** (compras en línea en EE. UU., estudio pagado por sus clientes): hacen falta 8 campos; el promedio es 11,3. El 18 % abandonó una compra por un pago «demasiado largo o complicado» (resumen del buscador).
- **Duolingo**: pedir la cuenta **después** de la primera lección subió 20 % la vuelta al día siguiente. **No verificado**: lo cuentan blogs y una entrevista de First Round; no hay informe de Duolingo con método.
- **Chameleon**: 3–4 pasos, 72–74 % terminan; 7 o más, 16 %.

**Opinión de expertos:** GOV.UK recomienda «una cosa por página» y dice que a las personas con poca confianza les resulta más fácil (resumen del buscador). NN/g recomienda asistentes de 3 a 5 pasos.

**Lectura para Homecoming:** las 3 preguntas son pocas. **El problema que señala la evidencia no es cuántas son, sino que las 3 piden cuentas de cabeza** («Sumá…», «Sumá…», «después de las cargas sociales»). Peytchev dice que justo ese tipo de pregunta hace abandonar, y más a quien tiene menos escolaridad. La tester «no sabía cuánto poner de aproximado; al rato se sentó y lo hizo». Eso calza.

### 2f. Onboarding para quien no calza en las preguntas

**Qué tan común es en Costa Rica (datos oficiales, vía resumen del buscador):**
- **36,8 %** de la población ocupada trabaja en la informalidad (INEC, Encuesta Continua de Empleo 2026; unas 785 000 personas en el II trimestre de 2026). No verifiqué el trimestre exacto del 36,8 %.
- Personas de más de 65 años: **44 %** con pensión contributiva, **17 %** con Régimen No Contributivo y **~39 % sin pensión** (UCR, 2024, con datos de 2023–2024).
- ENAHO 2025: los ingresos de los hogares incluyen salario, trabajo independiente, **rentas** y **transferencias (pensiones)**. Las rentas pesan 0,5 % del ingreso en el quintil más pobre y 7,6 % en el más rico.
- En resumen: salario fijo, trabajo por cuenta propia, pensión y renta son 4 casos grandes. «Salario neto» y «cargas sociales» describen solo el primero.

**Datos sobre ingreso variable (EE. UU.):**
- **JPMorgan Chase Institute, 2019** (6 millones de cuentas, 2013–2018): la familia mediana tuvo un cambio de **36 %** en su ingreso de un mes a otro.
- **Zhang y Sussman, 2024** (revisado por pares, ~4000 adultos de EE. UU.): cuanto menos predecible el ingreso, peor el bienestar financiero. Hacer presupuesto reduce mucho ese efecto, **pero los de ingreso más impredecible son los que menos presupuesto hacen**. Justo la gente a la que más le serviría la app es la que menos calza en «¿Cuánto te llega al mes?».

**Datos sobre preguntas que la persona no puede contestar exacto (encuestas):**
- **Juster y Smith, 1997** (revisado por pares, estudio HRS con personas mayores en EE. UU.): cuando la persona dice «no sé» a un monto, preguntarle por rangos («¿más o menos de…?») **baja a la mitad** los ingresos que quedan sin dato (resumen del buscador).
- **Décieux y otros, 2015** (revisado por pares, Alemania): obligar a contestar cada pregunta **sube el abandono y baja la calidad** de las respuestas. No tengo los porcentajes (resumen del buscador).

**Opinión de expertos:** NN/g (Wang, 2025) recomienda ramificar para no hacer preguntas que no aplican y usar palabras como las piensa la persona, no términos técnicos.

**Lectura para Homecoming:** la tester no es un caso raro. Es uno de los 4 casos grandes del país, y en su edad es la mayoría (el 56 % de los mayores de 65 no tiene pensión contributiva). La pregunta 3 hoy obliga a poner un número mayor que cero («Poné un monto mayor que cero») y no ofrece un «no sé» ni rangos. Después, la app le dice que su deuda son «horas de tu trabajo» aunque no trabaje.

## 3. Ocho reglas para el primer uso de Homecoming

Escala de fuerza:
- **Fuerte:** varios estudios con datos que coinciden, o uno grande revisado por pares.
- **Media:** un estudio con datos, o datos de industria grandes pero sin revisión externa.
- **Débil:** opinión de expertos, o se aplica por inferencia a un caso distinto.

| # | Regla | Fuente | Fuerza | ¿Importa que sea anglosajona? |
|---|---|---|---|---|
| 1 | **No explicar al entrar lo que se entiende usando.** Un recorrido solo para lo que no se descubre solo (en Homecoming: la idea de «deuda en horas»); lo demás, cuando la persona llegue ahí. | Kendrick/NN/g 2020 (70 personas: igual éxito y más difícil con tutorial); Andersen 2012 (45 000: sin efecto en lo simple, +29 % solo en lo complejo) | **Media-fuerte.** Dos estudios con datos que coinciden; uno es de juegos. | Poco para el mecanismo (memoria, atención). Pero las muestras son de gente que lee bien y usa mucho el teléfono. Con la tester, el efecto de un recorrido que no sirve probablemente es **peor**, no mejor. |
| 2 | **Si hay recorrido, máximo 3 o 4 tarjetas, una idea cada una, pocas palabras.** | Chameleon (72–74 % contra 16 % con 7 o más); Harley/NN/g 2014 (memoria de ~20 s); Galesic 2009 (más largo, menos terminan) | **Media.** Muchos datos, pero del vendedor, en computadora y en empresas. | Sí importa: los datos son de usuarios de software de empresa en inglés. Para Costa Rica, el límite puede ser **más bajo**. Hay que medirlo con gente de aquí. |
| 3 | **La ayuda aparece cuando la persona llega a la cosa, no antes.** Un consejo a la vez, pegado a lo que explica. | Andersen 2012 (en contexto: +40 % niveles, +16 % tiempo en el juego complejo); Chameleon (lo que se abre al tocar: 67 % contra 31 %); Laubheimer/NN/g 2023 | **Media.** | Poco. Es cómo funciona la memoria. |
| 4 | **Salir o seguir tiene que estar donde está la mirada**: cerca de lo iluminado, no en la otra punta de la pantalla. Y ningún otro «Saltar» igual en otra pantalla con otro sentido. | Campo visual útil (Ball/Owsley, revisado por pares); Nielsen/NN/g 2005 (quien lee con esfuerzo no ve lo que está fuera de lo que lee); Harley 2014 | **Débil-media.** El fenómeno está bien medido; aplicarlo a botones de un recorrido es inferencia mía. | Poco para el fenómeno visual (es fisiología). Los estudios de lectura son de EE. UU. y en inglés; en español hay más palabras por idea, así que el texto ocupa más y puede empujar los botones más lejos (sin medir). |
| 5 | **Lo que parece bloqueado tiene que estar bloqueado; lo que se cierra tiene que poder volver.** Tocar fuera no puede cerrar el recorrido ni cambiarlo por otro sin avisar. Y si la persona cierra la app a medias, el recorrido no se pierde. | Kelleher y Pausch 2005 (bloquear: −26 % de tiempo y menos errores contra papel); Andersen 2012 (bloquear: sin efecto); Kendrick/NN/g 2020 («accessible elsewhere»); medición de hoy (sección 1b) | **Débil** sobre si bloquear o no (la evidencia se contradice). **Fuerte** sobre que hoy no es predecible: está medido. | Poco. |
| 6 | **Mostrar lo propio (las horas) con lo mínimo, y que ninguna pregunta pida cuentas de cabeza.** Cada pregunta extra antes del valor tiene que ganarse su lugar. | Peytchev 2009 (las preguntas con cuentas y las introducciones hacen abandonar, más con menos escolaridad); Galesic 2009 (de 68,2 % a 46,8 % terminan); Baymard (18 % abandona por lo largo); Duolingo (no verificado) | **Media-fuerte** para «más corto y más fácil = más terminan». **Nadie da el número exacto de preguntas.** | Sí importa: Peytchev dice que la escolaridad pesa. La población de Homecoming (sin educación financiera) está en el lado donde el efecto es más fuerte. |
| 7 | **Aceptar «más o menos» y «no sé»**: rangos, un aproximado, o seguir sin el dato. No obligar a un número exacto que la persona no tiene. | Juster y Smith 1997 (los rangos bajan a la mitad los ingresos sin dato, en adultos mayores); Décieux 2015 (obligar a contestar sube el abandono) | **Fuerte en encuestas** (revisado por pares). Pasarlo a una app es inferencia. | Poco para el mecanismo. Juster y Smith midieron a **personas mayores**, justo el perfil de la tester. |
| 8 | **Preguntar con las palabras de los 4 casos de Costa Rica** (salario, negocio o trabajo por cuenta propia, pensión, renta), y que lo que la app dice después («horas de tu trabajo», «salario») calce con lo que la persona contestó. | INEC 2026 (36,8 % informal); UCR 2024 (~39 % de los mayores de 65 sin pensión, 17 % con RNC); JPMorgan Chase 2019 (36 % de cambio de un mes a otro); Zhang y Sussman 2024; Wang/NN/g 2025 (ramificar) | **Fuerte** sobre el tamaño del problema en Costa Rica (datos oficiales, aunque leídos vía buscador). **Débil** sobre cómo resolverlo (opinión de expertos). | **Aquí sí importa y a favor de la regla**: la informalidad y la falta de pensión en Costa Rica son mucho mayores que en EE. UU. y el Reino Unido, de donde viene casi toda la literatura. Los estudios de allá subestiman este problema para Homecoming. |

Una nota que no es regla, porque la evidencia se contradice: **las personas mayores aprenden distinto.** Leung y otros (2012, revisado por pares, resumen del buscador) encontraron que el ensayo y error baja con la edad, y que los mayores prefieren **una demostración y después repetir ellos**. Andersen dice lo contrario para jugadores en general: se aprende explorando. Wilmer terminó haciendo justo eso con la tester: le mostró con datos ficticios. Sin probar con personas mayores de aquí, no sé cuál de las dos pesa más en Homecoming.

## 4. Fuentes, cada una evaluada

«CR/ES» = si aplica a Costa Rica y al español.

**Nielsen Norman Group (NN/g)**: consultora de usabilidad de EE. UU. Vende cursos, informes y certificaciones; publicar artículos le trae clientes. Sesgo probable: favorece la simpleza y las pruebas con personas (es su negocio); sus estudios casi nunca se publican con el método completo ni pasan revisión externa. Buena reputación en el campo.
1. Kendrick, «Mobile Tutorials: Wasted Effort or Efficiency Boost?», 2020. https://www.nngroup.com/articles/mobile-tutorials/ · 70 personas, remoto sin moderador, 4 apps de iPhone, entre grupos. Leído completo. Muestra chica; personas de un panel pagado, probablemente de EE. UU. CR/ES: el mecanismo sí; la población no.
2. Kendrick, «Mobile-App Onboarding», 2020. https://www.nngroup.com/articles/mobile-app-onboarding/ · Opinión con base en el estudio anterior. Leído.
3. Laubheimer, «Onboarding Tutorials vs. Contextual Help», 2023. https://www.nngroup.com/articles/onboarding-tutorials/ · Opinión con citas a estudios. Leído.
4. Harley, «Instructional Overlays and Coach Marks for Mobile Apps», 2014. https://www.nngroup.com/articles/mobile-instructional-overlay/ · Opinión; el dato de 20 s viene de la psicología de la memoria. Leído.
5. Kendrick, «Help and Documentation (Heuristic #10)», 2020. https://www.nngroup.com/articles/help-and-documentation/ · Opinión. Leído.
6. Nielsen, «Lower-Literacy Users», 2005. https://www.nngroup.com/articles/writing-for-lower-literacy-users/ · 50 personas, **patrocinado por Pfizer** (interés en que sus textos de salud se entiendan). Viejo, en computadora. Leído. CR/ES: la idea sí; los números (43 % de EE. UU.) no.
7. Nielsen, «Usability for Senior Citizens: Improved, But Still Lacking», 2013. https://www.nngroup.com/articles/usability-seniors-improvements/ · 75 personas de 65+ contra 20 más jóvenes. Éxito 55,3 % contra 74,5 %; 43 % más lentos. Leído. En computadora; EE. UU.
8. Kane, «Usability for Older Adults», 2019. https://www.nngroup.com/articles/usability-for-senior-citizens/ · 123 personas de 65+, en EE. UU., Canadá, Australia, Alemania y Japón. Leído. Ningún país latino.
9. Fessenden, «Scrolling and Attention», 2018. https://www.nngroup.com/articles/scrolling-and-attention/ · Seguimiento ocular, 120 personas, **pantalla de computadora de 1920×1080**. Leído. Para teléfono es una aproximación.
10. Fessenden, «Modal & Nonmodal Dialogs», 2017. https://www.nngroup.com/articles/modal-nonmodal-dialog/ · Opinión. Leído; no dice nada de tocar fuera.
11. Wang, «4 Principles to Reduce Cognitive Load in Forms», 2025. https://www.nngroup.com/articles/4-principles-reduce-cognitive-load/ · Opinión. Leído.

**Revisados por pares:**

12. Andersen, O'Rourke, Liu y otros, «The Impact of Tutorials on Games of Varying Complexity», CHI 2012. https://grail.cs.washington.edu/projects/game-abtesting/chi2012/chi2012.pdf · Universidad de Washington, fondos públicos y de empresas. 45 000+ jugadores, experimento con asignación al azar, sin datos de edad ni país (los autores lo admiten). **Leído completo** (copia en `fuentes/`). Sesgo: los autores esperaban que los tutoriales ayudaran y no ayudaron, lo que hace el resultado más creíble. CR/ES: son juegos en inglés; el mecanismo (explorar contra leer) vale, pero con cuidado.
13. Kelleher y Pausch, «Stencils-based tutorials», CHI 2005. https://dl.acm.org/doi/10.1145/1054972.1055047 · Carnegie Mellon. Compara contra un tutorial en papel, con una muestra chica (no confirmé cuántos). **Resumen del buscador.**
14. Galesic y Bosnjak, «Effects of Questionnaire Length…», Public Opinion Quarterly, 2009. https://academic.oup.com/poq/article-abstract/73/2/349/1939196 · Experimento en una encuesta web en Croacia (según lo que conozco del artículo; **no verificado hoy**). Números del resumen del buscador. Encuestas, no apps.
15. Peytchev, «Survey Breakoff», Public Opinion Quarterly, 2009. https://academic.oup.com/poq/article-abstract/73/1/74/1868871 · Leí el resumen textual. No tengo muestra ni país. Los detalles (cuentas de cabeza, introducciones) vienen del resumen del buscador.
16. Zhang y Sussman, «Income predictability and budgeting», Journal of Consumer Affairs, 2024. https://doi.org/10.1111/joca.12568 · ~4000 adultos de EE. UU., encuesta representativa, descriptiva (no causal). Resumen del buscador.
17. Juster y Smith, «Improving the Quality of Economic Data», JASA, 1997 (estudio HRS). https://hrs.isr.umich.edu/publications/biblio/10985 · Adultos mayores de EE. UU. El «50 %» viene del resumen del buscador.
18. Décieux, Mergener, Neufang y Sischka, «Implementation of the forced answering option…», Psihologija, 2015. https://doiserbia.nb.rs/Article.aspx?ID=0048-57051504311D · Alemania. Sin porcentajes (el PDF estaba bloqueado).
19. Leung, Tang, Haddad, McGrenere, Graf e Ingriany, «How Older Adults Learn to Use Mobile Devices», ACM TACCESS, 2012. https://www.researchgate.net/publication/262275480 · Canadá, encuesta más estudio de campo. Resumen del buscador (la UBC estaba bloqueada).
20. Literatura del campo visual útil (Ball, Owsley y otros). https://pubmed.ncbi.nlm.nih.gov/22048613/ · Muchos estudios con adultos mayores, sobre todo en EE. UU.; miden manejo y atención, no pantallas. Resumen del buscador. Vale en cualquier país (es fisiología).

**Industria:**

21. Chameleon, «What 550M data points say about your product tour», 2025. https://www.chameleon.io/blog/mastering-product-tours · Vende herramientas de recorridos: **le conviene que los recorridos parezcan útiles, si están bien hechos**. Datos de sus clientes (software de empresa, en computadora); sin método publicado. Leído (vía resumen de un modelo). CR/ES: bajo.
22. Baymard Institute, «Checkout Optimization: Minimize Form Fields». https://baymard.com/blog/checkout-flow-average-form-fields · Vende investigación de comercio en línea; pruebas propias grandes en EE. UU. y Europa. Resumen del buscador. CR/ES: bajo (es comprar, no finanzas).
23. JPMorgan Chase Institute, «Weathering Volatility 2.0», 2019. https://www.jpmorganchase.com/institute/all-topics/financial-health-wealth-creation/report-weathering-volatility · Es un banco; datos reales de 6 millones de cuentas propias (solo clientes de Chase, EE. UU.). Resumen del buscador. CR/ES: la magnitud no se traslada; en Costa Rica la volatilidad probablemente es mayor, por la informalidad (sin datos).
24. Duolingo, pedir la cuenta después. https://review.firstround.com/the-tenets-of-a-b-testing-from-duolingos-master-growth-hacker/ · Entrevista en el blog de un fondo de inversión, que gana con historias de éxito. **No verificado.**
25. Vevo, vía CleverTap (2018). https://medium.com/mobile-marketing-insights-by-clevertap/user-onboarding-secrets-from-todays-fastest-growing-mobile-apps-baf4bbadf9cf · Blog de un vendedor. **No verificado.**
26. Material Design, «Dialogs». https://m3.material.io/components/dialogs/guidelines · Guía de Google para Android. Convención, no evidencia. Resumen del buscador.

**Costa Rica:**

27. INEC, Encuesta Continua de Empleo 2026 (36,8 % informal; ~785 000 personas en el II trimestre). https://www.facebook.com/INECCR/posts/1426360919527106/ y https://admin.inec.cr/sites/default/files/2026-05/ECE_1T_2026.pdf · Fuente oficial, sin interés comercial. **Resumen del buscador**; el PDF estaba bloqueado. Aplica directo.
28. UCR, «Más de 215 000 personas adultas mayores viven en Costa Rica sin ningún tipo de pensión», 2024. https://www.ucr.ac.cr/noticias/2024/9/09/mas-de-215-000-personas-adultas-mayores-viven-en-costa-rica-sin-ningun-tipo-de-pension.html · Universidad pública. Resumen del buscador (44 % / 17 % / ~39 %; el 39 % lo calculó el buscador como resto). Aplica directo.
29. INEC, ENAHO 2025. https://admin.inec.cr/sites/default/files/2025-10/ENAHO2025_PresentacionResultadosGenerales.pdf · Oficial. Resumen del buscador (rentas 0,5 % a 7,6 % por quintil). Aplica directo.

**GOV.UK** (gobierno del Reino Unido; no vende nada, pero defiende su propio sistema de diseño): «Question pages» y «One thing per page». https://design-system.service.gov.uk/patterns/question-pages · https://designnotes.blog.gov.uk/2015/07/03/one-thing-per-page/ · Resumen del buscador, bloqueados. El «menos de 1 % de errores» no lo pude verificar.

### Lo que no pude verificar

- El trimestre exacto del 36,8 % del INEC y el ~39 % sin pensión de la UCR (calculado como resto por el buscador).
- Los porcentajes de Décieux 2015, el tamaño de muestra de Kelleher y Pausch 2005 y el de Peytchev 2009.
- Los casos de Duolingo (+20 %) y Vevo (+9,69 %).
- Que Galesic y Bosnjak se hiciera en Croacia (lo recuerdo, pero no lo confirmé hoy).
- Cómo se veía el recorrido en la versión v7.4x que usó la tester. Medí v7.50.
- Todo lo de este informe es Chromium, no iPhone. En Safari real, el desplazamiento y los toques bajo la capa pueden comportarse distinto.

## Cómo llegué aquí

- **Qué supuse:**
  - Que la tester usó un recorrido parecido al de v7.50. Puede no ser así: ella usó v7.4x.
  - Que tocar lo atenuado es algo que la gente hace. Lo supuse por lo que contó Wilmer (tocó Hoy). No tengo cifras de cuántos lo hacen.
  - Que «ver valor» en Homecoming es la pantalla «Tus horas». Otra lectura válida: el valor llega cuando la persona entiende qué hacer primero, y eso vendría todavía más tarde.
- **Qué pesé más:**
  - Los 2 estudios con grupos asignados al azar sobre tutoriales (NN/g 2020 y Andersen 2012), porque coinciden y uno tiene 45 000 personas.
  - Los datos oficiales de Costa Rica sobre informalidad y pensiones, porque son lo único local y cambian el tamaño del problema de la pregunta 3.
  - Las mediciones propias de hoy sobre toques fuera de la tarjeta, porque son hechos del código, no opiniones.
- **Dudas:**
  - El salto de «el campo visual se angosta con la edad» a «no vio Saltar» es mío. Ningún estudio lo mide en un recorrido.
  - Bloquear o no los toques: la evidencia se contradice.
  - No hay un número de preguntas respaldado por datos. Las reglas 2 y 6 dicen «pocas y fáciles», no «3».
  - Leung (mayores prefieren demostración) y Andersen (se aprende explorando) tiran para lados opuestos, y la tester es mayor.
- **Sesgos que pudieron influir:**
  - NN/g pesa mucho en este informe porque su sitio fue de los pocos que el proxy dejó abrir. Eso le da más voz que a fuentes bloqueadas (GOV.UK, INEC, UCR).
  - Chameleon vende recorridos y NN/g vende simpleza. Ninguno es neutral.
  - Busqué evidencia contra los recorridos y la encontré fácil. Busqué a favor y lo único sólido fue «sirven en lo complejo» (Foldit) y la preferencia de los mayores por que les muestren. Puede que haya más a favor que no encontré.
  - Un solo caso real (la tester) guía todo: riesgo de diseñar para ella y no para la persona de 25 con salario fijo.
