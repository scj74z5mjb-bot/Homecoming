# El tarrito como compañero de la gente

Fecha de las notas: 2026-10-07. Etiquetas: **[V]** abrí la fuente primaria y lo vi; **[I]** inferencia mía; **[NV]** no verificado (lo vi solo en el resumen de un buscador porque la página estaba bloqueada, o es de segunda mano). Las cifras que pasaron por el resumidor de WebFetch (Wikipedia, NN/g, fichas de la App Store) conviene cotejarlas contra la página antes de citarlas en el informe final. «Spec» = `docs/HOMECOMING-v7-SPEC.md`.

Contexto leído en el repo: el tarrito de Progreso se llena por niveles (vacío, 7 intermedios, lleno) con las horas hacia el siguiente logro, la tapa va aparte y salta al llenarse, y el arte lo genera el modelo de imagen ([Spec 6e9 G](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md)). El spec ya prohíbe «rachas que se rompen, notificaciones a la hora de la ansiedad, pérdidas disfrazadas de ganancias» y dice «Usarlo [el ahorro] no es fallar» ([Spec §9 y 6e9 B](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md)).

## 1. ¿Qué apps usan compañero o mascota, y cómo exactamente?

### Takeaway
Hay cuatro familias: el compañero que **necesita** (Tamagotchi, Forest, Habitica, la racha de Duolingo), el que **acompaña sin castigar** (Finch), el **burlón** (Cleo, el Duo de los memes) y el **lugar que crece** (el bosque de Forest, la ciudad de Fortune City). El tarrito se parece más a Finch y al cerdito Puerquito, pero con una diferencia que conviene proteger: no tiene necesidades, así que no se le puede fallar.

### Cited Findings
- **Duolingo, Duo.** La pantalla de racha muestra a Duo con un globo en primera persona («Keep it up! I'm off to brag about your streak») y un botón grande «keep your daily streak»; la ficha tiene 4,7 estrellas y 5 492 844 calificaciones [V] — [App Store, Duolingo](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) (captura `f2-duolingo-racha.jpg`).
- Los recordatorios frecuentes volvieron a Duo un meme que «persigue o amenaza»; Duolingo lo adoptó en su marketing (video de abril de 2019 «Duolingo Push»). El 11 de febrero de 2025 anunció que Duo «murió» y lo resucitó el 25 de febrero cuando los usuarios juntaron 50 000 millones de XP. En mayo de 2025, por la decisión de «IA primero», usuarios cancelaron y terminaron sus rachas en protesta [V, fuente terciaria] — [Wikipedia, Duolingo](https://en.wikipedia.org/wiki/Duolingo), segunda parte [Wikipedia, Duolingo (resto)](https://en.wikipedia.org/wiki/Duolingo). Reportó 130 millones de usuarios activos al mes en el primer trimestre de 2025 [V, misma fuente].
- Cifras de la campaña de la «muerte» (169 000 menciones, 1 700 millones de impresiones) vienen de una consultora de monitoreo, no de Duolingo [NV] — [Meltwater, vía buscador](https://www.meltwater.com/en/blog/duolingo-dead-mascot-campaign). Que una racha de 7 días suba 240 % la probabilidad de quedarse circula en blogs de diseño sin fuente de Duolingo [NV] — [925 Studios, vía buscador](https://www.925studios.co/blog/duolingo-design-breakdown).
- Una reseña en la propia ficha se queja de que, si se pierde la racha, hay que pagar gemas para salvarla [V, anécdota] — [App Store, Duolingo](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128).
- **Finch, mascota de autocuidado.** 4,9 estrellas, 760 530 calificaciones, elección de los editores de Apple. La ficha describe un chequeo en la mañana donde el pájaro «se energiza» y sale a explorar, y una vuelta en la noche donde «cuenta» su aventura; se personaliza (banderas, ayudas de movilidad, pronombres). Una reseña citada dice «me siento tan responsable de este pájaro»; reseñas dicen que no hay castigo por tareas sin hacer (no es declaración de Finch) [V] — [App Store, Finch](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748).
- Las capturas muestran al pájaro «de aventura, vuelve en 7:36», una lista de metas del día, un globo «Nourish what matters to you, cheep!» (con el sonido del pájaro), y «Goal Buddies» donde amigos se mandan ánimo [V] — [App Store, Finch](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) (`f2-finch-aventura`, `f2-finch-animo`, `f2-finch-amigos`). Ausentarse por «aventura» es una forma de no estar sin estar triste [I].
- Un estudio autoetnográfico de 9 meses (depresión estacional) con una app de mascota de autocuidado encontró cuatro temas: mejora del autocuidado, conexión emocional, interacción social y «adicción a las funciones gamificadas»; pasó de apoyo significativo a engagement por recompensas [NV; título no confirmado] — [Chalmers, vía buscador](https://research.chalmers.se/en/publication/552903).
- **Cleo, asistente de dinero con personalidad.** 4,7 estrellas, 264 674 calificaciones. Las capturas venden «End the debt spiral» con «Debt Reset»: fecha estimada sin deudas (mayo 2028), intereses evitados, estrategia «Smallest amount first» (bola de nieve), con la letra chica «requiere suscripción Plus»; y «Cleo talks back — You've been warned» con una burla de ejemplo («So is your willpower, apparently») [V] — [App Store, Cleo](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) (`f2-cleo-deuda`, `f2-cleo-habla`). Una reseña cuenta que la recomendó una amiga a quien le encanta que «la regañe» y que la quería para su «problema de gasto crónico»; luego tuvo problemas con la app [V, anécdota].
- Modo «roast» (burla) frente a modo «hype» (ánimo), con 15 redactores, algunos comediantes [NV] — [Sifted, vía buscador](https://sifted.eu/articles/want-to-make-your-ai-chatbot-funny-hiring-comedians-is-a-start); [Writer, vía buscador](https://writer.com/blog/big-sis-energy). En marzo de 2025 Cleo pagó 17 millones de dólares a la FTC por afirmaciones engañosas sobre adelantos de efectivo y por cancelaciones difíciles [NV] — [FTC, vía buscador](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers).
- **Forest.** La ficha dice «Stay off your phone and a tree grows. Leave early and it withers»; 4,8 estrellas, 49 517 calificaciones; el globo de la captura dice «Stay focused, or I'll wither!» [V] — [App Store, Forest](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) (`f2-forest-marchita`, `f2-forest-bosque`). Salir de la app seca el árbol; hay alianza con Trees for the Future (más de 2 millones de árboles según la organización) [V, terciaria] — [Wikipedia, Forest](https://en.wikipedia.org/wiki/Forest_(app)).
- **Habitica.** El avatar sube de nivel; los compromisos incumplidos le restan vida; subir de nivel la restaura [V, terciaria] — [Wikipedia, Habitica](https://en.wikipedia.org/wiki/Habitica). Las capturas muestran cientos de mascotas coleccionables y barras de salud, experiencia y maná; 4,3 estrellas, 3 477 calificaciones [V] — [App Store, Habitica](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) (`f2-habitica-mascotas`, `f2-habitica-salud`).
- **Fortune City (gastos).** Cada ingreso o gasto anotado hace crecer una ciudad; personajes animales (un yeti, un zorro, un conejo con lentes) acompañan las pantallas de presupuesto; 4,5 estrellas, 4 979 calificaciones [V] — [App Store, Fortune City](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) (`f2-fortune-ciudad`, `f2-fortune-animales`).
- **monobank (Ucrania), el caso de banco más cercano a deuda.** El gato aparece «al cargar datos, procesar transacciones y en ajustes» como guía y señal de estado; desde septiembre de 2023 se puede vestir al gato completando tareas financieras (más de 100 versiones en 2024); explica temas en la base de conocimiento [V, terciaria] — [Wikipedia, Mono cat](https://en.wikipedia.org/wiki/Mono_cat_(mascot)). La ficha tiene 4,9 estrellas y 965 160 calificaciones; una captura muestra al gato en el banner de pagos a cuotas [V] — [App Store, monobank](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) (`f2-monobank-gatos`, `f2-monobank-gato-mercado`).
- **Puerquito (alcancía, en español).** App de ahorro por metas de Rome Rock LLC; 4,8 estrellas pero solo 79 calificaciones en la tienda de Perú. Cada meta lleva un cerdito con lentes; la meta cumplida («META LOGRADA») muestra al cerdito sentado sobre monedas con una banderita [V] — [App Store, Puerquito](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) (`f2-puerquito-metas`, `f2-puerquito-chanchito`). Disponible en Chile, Colombia y Costa Rica según un buscador [NV]. Ojo: es un personaje con lentes en una app de ahorro, parecido en idea al tarrito [I].
- Zaveapp (México), «cochinito electrónico» con redondeo de gastos, 15 000 usuarios (fecha del artículo no confirmada, probablemente vieja) [NV] — [El Financiero, vía buscador](https://www.elfinanciero.com.mx/tech/esta-app-pone-ahorrar-a-los-mexicanos-y-va-por-latinoamerica/).
- **Tamagotchi (origen, 1996).** Tres medidores (hambre, felicidad, entrenamiento); la mascota podía morir en medio día de descuido; unos 98,1 millones vendidos hasta 2025; escuelas lo prohibieron [V, terciaria; vieja] — [Wikipedia, Tamagotchi](https://en.wikipedia.org/wiki/Tamagotchi).

### Inferences
- **Cuándo aparece cada uno:** en la celebración (Duo, Puerquito), en estados de carga y de espera (monobank), en el asesoramiento (Fortune City) y en las explicaciones (monobank) [I]. Ninguna ficha muestra un compañero que se calle por diseño, salvo la «aventura» de Finch.
- Las que castigan (Forest, Habitica, Tamagotchi) lo hacen con una pérdida visible; las que acompañan (Finch) cambian el castigo por ausencia o por ánimo [I].
- El tarrito ya está en el cuadrante «objeto con metas» (Puerquito) con el comportamiento «crece contigo» (Finch). Falta decidir la voz y los momentos; no hace falta sumarle necesidades.

### Gaps
- No encontré una app de **deudas** (no de ahorro ni de gastos) con mascota: Cleo y monobank son lo más cerca y ambos son comerciales (crédito, adelantos). No hay estudios de resultado de una mascota en apps de deuda.
- No abrí ninguna fuente primaria de Duolingo (blog, cartas a accionistas): bloqueadas. Los números de Duolingo son de terciarias o consultoras.

## 2. ¿Qué dice la evidencia sobre engagement, motivación, confianza, y qué críticas hay?

### Takeaway
Un personaje puede subir el compromiso y bajar el estrés, pero la evidencia es pequeña, de contextos distintos (aprendizaje, salud, ambiente) y ninguna es de deudas. Lo que sí está medido en un contexto financiero (NN/g) dice que el tono juguetón puede **bajar la confianza** donde el tema es serio, y que la confianza pesa mucho más que la simpatía. Las críticas fuertes (culpa, patrones oscuros, adicción) vienen de mecánicas de pérdida, no del dibujo.

### Cited Findings
- **Tono y confianza.** NN/g probó 4 pares de páginas casi idénticas (seguros, banca, hospitales, seguridad) con 100 personas de EE. UU. Tono casual en banca: más amigable (+0,7) y más confiable (+0,3). Tono juguetón en seguro de auto: más amigable (+0,3) pero **menos confiable (−0,3)**, «demasiado confianzudo». «El 52 % de la variación del atractivo se explica por la confianza», contra 8 % por la simpatía [V] — [NN/g, tono de voz](https://www.nngroup.com/articles/tone-voice-users/).
- **Interfaces conversacionales y estrés financiero.** Tres experimentos mostraron que una interfaz conversacional reduce el estrés de planear frente a una hoja de cálculo, sobre todo en personas con bajo bienestar financiero, porque la experiencia se vuelve más positiva y lúdica (EMAC 2022, Zehnle y Hildebrand) [NV] — [EMAC, vía buscador](https://proceedings.emac-online.org/pdfs/A2022-107747.pdf).
- **Agentes pedagógicos.** Un metaanálisis de 43 estudios (3 088 participantes) halló un efecto pequeño pero significativo en aprendizaje, mayor en STEM y en escolares; el «efecto persona» es sobre todo percepción [NV; metaanálisis de 2013, viejo] — [IATED, vía buscador](https://library.iated.org/view/PENG2020AME); [CHI 1997, vía buscador](https://www.chi1997.chistatic.hosting.acm.org/proceedings/paper/jl.html).
- **Antropomorfismo y compromiso.** Una revisión sistemática de agentes conversacionales en enfermedad cardiometabólica concluyó que el antropomorfismo mejora el compromiso, con el riesgo de apego excesivo y de bajar la autoeficacia [NV] — [revisión en PMC, vía buscador](https://pmc.ncbi.nlm.nih.gov/articles/PMC12491886/).
- **Mascota virtual y conducta.** Con un oso polar virtual sobre un hielo que se derrite, la gente cumplió más sus compromisos de ahorro de energía, sobre todo con apego emocional (Dillahunt y otros, 2008) [NV; vieja] — [PDF, vía buscador](https://tawannadillahunt.com/wp-content/uploads/2024/05/Motivating-with-a-Virtual-Polar-Bear.pdf). Con FocusBuddy (20 estudiantes, 2026) la mascota hizo de cuidado mutuo cuando respetaba la concentración y «fabricó culpa» cuando no [NV; muestra pequeña] — [arXiv, vía buscador](https://arxiv.org/pdf/2609.00412).
- **Culpa.** Un estudio cualitativo de Duolingo (2022) halló que el mal uso de la gamificación produce aprensión y culpa extrema en algunos usuarios [NV] — [arXiv 2203.16175, vía buscador](https://arxiv.org/pdf/2203.16175).
- **Rachas rotas.** Siete estudios: una racha intacta aumenta el compromiso posterior frente a una rota, más si la persona se atribuye la ruptura y menos si puede «repararla» (Silverman y Barasch, *Journal of Consumer Research* 2023) [NV] — [resumen en CU Boulder, vía buscador](https://www.colorado.edu/business/faculty-research/2023/04/19/or-track-how-broken-streaks-affect-consumer-decisions). Un Substack le atribuye «día 30» y «bajo la línea base»; no lo vi en el resumen del artículo [NV, dudoso].
- **Patrones oscuros.** Un rastreo de 11 000 tiendas halló 1 818 casos; «confirmshaming» (culpar o avergonzar a quien dice que no, p. ej. «No gracias, me gusta pagar completo») fue de los más frecuentes (Mathur y otros, CHI 2019; Gray y otros, CHI 2018) [NV] — [arXiv 1907.07032, vía buscador](https://arxiv.org/pdf/1907.07032).
- **Futuro yo.** Ver una imagen envejecida de uno mismo subió ~33 % lo que se destina a jubilación y ~2× en una cuenta de ahorro a largo plazo (Hershfield y otros, *Journal of Marketing Research* 2011); una réplica británica de 2020 (219 personas, con textos y no imágenes) no halló el efecto y una revisión de 2025 dice «prometedor pero variable» [NV] — [Stern NYU, vía buscador](https://www.stern.nyu.edu/experience-stern/faculty-research/hershfield-retirement-savings); [IDEAS/Cambridge, vía buscador](https://ideas.repec.org/a/cup/judgdm/v20y2025ip-_9.html).
- **Lo que ya usa Homecoming.** Concentrar pagos en la deuda más chica sube la motivación porque la gente infiere progreso de la mayor reducción *proporcional* en una sola cuenta (Kettle, Trudel, Blanchard y Häubl, *JCR* 2016; estudio de campo más tres experimentos) [V, resumen oficial] — [IDEAS, Kettle y otros](https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html). Con 6 000 personas de una empresa de arreglo de deudas, cerrar cuentas predijo salir de la deuda con independencia del monto (Gal y McShane, *JMR* 2012) [NV; vieja] — [Kellogg, vía buscador](https://www.kellogg.northwestern.edu/news/blog/2012/08/07/the-snowball-approach-to-debt/).
- **Pérdida como motor.** Forest seca el árbol, Habitica resta vida, el Tamagotchi muere [V; ver sección 1]. Duolingo vendió reparar la racha (reseña) y sufrió un rechazo masivo en 2025 [V, anécdota y terciaria; ver sección 1].

### Inferences
- El efecto de la mascota parece depender de **qué hace** (cuidado recíproco frente a culpa), no de que exista [I].
- Para un público con bajo bienestar financiero, lo cálido y lúdico ayuda (EMAC) pero lo chistoso en un tema serio cuesta confianza (NN/g); la salida es calidez con humor seco y poco frecuente [I].
- Ningún estudio mide una mascota **en una app de deudas**; todo lo que se transfiera es hipótesis a probar con las 5 personas del plan beta [I].

### Gaps
- No pude abrir los textos completos de Silverman y Barasch, Moorhouse y otros, Hershfield, Mathur: sus cifras son de resúmenes. Tampoco hallé un estudio sobre infantilizar a adultos con dibujos en apps financieras (es una crítica de diseño, no medida).
- Existe un metaanálisis de gamificación en apps de depresión (Six y otros, *JMIR Mental Health* 2021, PMID 34847058); solo confirmé título y autores, no sus resultados [NV] — [PubMed, vía buscador](https://pubmed.ncbi.nlm.nih.gov/?term=Examining+the+Effectiveness+of+Gamification+in+Mental+Health+Apps+for+Depression+meta-analysis).

## 3. Deuda y estrés con la plata: vergüenza, evitación, y cómo reaccionar a un pago que no se hizo o a un ahorro usado

### Takeaway
Quien debe mira menos su plata cuando le va peor, y esconde la deuda por miedo al juicio. Un compañero con cara es justo el tipo de elemento que puede sentirse como un juez. La regla de oro: el tarrito **no reacciona** a lo malo; solo se alegra con lo bueno, y cuando hay un tropiezo la ayuda la da el texto de la app (un paso concreto), no la cara.

### Cited Findings
- **Efecto avestruz.** Con datos de inicio de sesión y gasto de Meniga (Islandia), la gente revisa más sus cuentas cuando le pagan, y evita las cuentas en negativo; el monitoreo sube de forma marcada cuando el saldo pasa de negativo a positivo (Olafsson y Pagel, NBER 23945, 2017, revisado en 2023) [V, resumen oficial] — [NBER](https://www.nber.org/papers/w23945). El estudio también reporta que la atención se correlaciona negativamente con la deuda de consumo y que Meniga lo usa ~20 % de Islandia [NV] — [VoxEU, vía buscador](https://cepr.org/voxeu/columns/ostrich-us-selective-attention-personal-finances).
- **Estigma y encubrimiento.** Quienes anticipan ser juzgados por su deuda se ocultan (secreto, gasto social, evitar pedir ayuda), lo que frena reducir la deuda y daña el bienestar; ~20 % de las personas endeudadas del estudio se preocupaba de forma moderada o mucha; quienes hicieron conexiones nuevas en una condición comunitaria redujeron su deuda (Moorhouse, Goode, Cotte y Widney, *Journal of Marketing Research*) [NV] — [Ivey, vía buscador](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/); [PubMed 41924143, vía buscador](https://pubmed.ncbi.nlm.nih.gov/41924143/).
- **Deuda y salud mental.** Una revisión sistemática estadounidense sugiere que la tensión subjetiva (sentirse abrumado, avergonzado, sin control) ayuda a explicar cómo la deuda afecta la salud mental [NV] — [PMC13089121, vía buscador](https://pmc.ncbi.nlm.nih.gov/articles/PMC13089121/).
- **Autocompasión.** Tras un fracaso, la autocompasión (frente a la autoestima o la distracción) llevó a estudiar más y a querer mejorar más, en cuatro experimentos (Breines y Chen, *PSPB* 2012) [NV; vieja] — [Psychology Today, vía buscador](https://www.psychologytoday.com/us/blog/the-science-of-willpower/201206/does-self-compassion-or-criticism-motivate-self-improvement).
- **Empezar de cero.** La gente retoma metas tras hitos temporales (inicio de semana, mes, después de un feriado o cumpleaños) porque se siente más lejos de sus fracasos pasados (Dai, Milkman y Riis, *Management Science* 2014) [NV] — [Wharton, vía buscador](https://faculty.wharton.upenn.edu/wp-content/uploads/2014/06/Dai_Fresh_Start_2014_Mgmt_Sci.pdf).
- **Reglas del propio producto.** «Marcar o no marcar nunca cambia un número. No hay racha»; «Esto es para que sepás cómo vas. No hay racha ni castigo»; «Usarlo [el ahorro] no es fallar; es para eso»; la app no ve el banco («Es un cálculo: la app no ve lo que gastás») [V, repo] — [Spec, 6e9 B](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md). Si sube el salario, las horas ganadas bajan y el tarrito retrocede; los stickers no se pierden [V, repo] — [Spec, 6e5](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md).

### Inferences
**Reglas para que nunca avergüence** (propuestas, [I]):
1. **El tarrito no tiene necesidades.** No se «pone triste», no «te extraña», no se seca. Nadie le falla.
2. **Su cuerpo no cambia con lo malo.** Mismo rostro, mismo nivel. Si algo baja (salario nuevo, «Deshacer el último pago»), el nivel baja con fundido, sin cara triste, y el texto explica el número.
3. **Callar es una reacción válida.** Ante un pago sin anotar, el tarrito no dice nada. La app no sabe si no pagaste o no anotaste: el texto de Hoy pregunta sin suponer («¿Ya lo pagaste? Si sí, anotalo. Si no, el plan se puede ajustar»).
4. **Si habla en un tropiezo: hecho + normalizar + un paso, máximo dos frases.** «Ajustar el plan es parte del plan. Lo que ya pagaste sigue contado.» + botón «Cambiar mi pago».
5. **Nada de contar días ni comparar.** Prohibido «hace X días», «otra vez», «no te rindás», «fallaste», «perdiste», «te extrañé», cualquier comparación con otras personas.
6. **Ahorro usado:** «Para eso estaba. Usarlo no es fallar.» Sin monedas que se van. El ahorro es del chanchito, no del tarrito; el tarrito solo asiente con la tapa.
7. **Mejor momento = pago y progreso**, que es cuando la gente sí mira (día de pago, saldo que mejora: Olafsson y Pagel). Mes nuevo = «empezamos limpio» sin borrar horas (Dai y otros).
8. **El tarrito no aparece donde está el monto de la deuda** (Hoy, Deudas): no juntar una cara sonriente con el número que da miedo [I].
9. **Celebrar cerrar una deuda**, no solo cruzar umbrales de horas (Gal y McShane; Kettle y otros).

### Gaps
- No hay medición de cómo reacciona la gente en deuda a una cara que comenta su situación. La propuesta es hipótesis; se prueba con personas (ver sección 4).
- No pude leer el texto completo de los estudios de estigma; no sé si distinguen entre estigma del banco, de la familia o del dispositivo.

## 4. Propuesta concreta para el tarrito

### Takeaway
Un compañero **callado por defecto, sin necesidades y con ocho estados** que salen de datos que la app ya tiene (horas, pagos, deudas cerradas), con solo **3 poses nuevas** de arte (dormido, asomado, celebrando) y el resto con la tapa que ya se mueve más una frase. Vive en Progreso, hace cameo corto después de «Ya pagué» y se calla en Hoy y Deudas.

### Cited Findings
- **Arte actual.** Cuerpo de vidrio con cara (lentes ovalados oscuros, nariz de una línea, sonrisa), tapa índigo con ranura, monedas albaricoque, sombra elíptica; tinta #252B3A, índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E [V, mirado] — [`jar-empty-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-v736/jar-empty-day.png), [`nivel-46-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-niveles/nivel-46-day.png), [`jar-full-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-v736/jar-full-day.png).
- **Lección de arte.** Los 7 niveles quedaron con la línea unas 3 veces más gruesa que el vacío y el lleno (16–24 px contra 6–7) y se alinean moviendo la imagen entera con `herramientas/tarrito_niveles.py` [V, repo] — [Spec 6e9 G](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md).
- **Peso medido.** `app/index.html` pesa 5 333 692 bytes. El juego actual del tarrito (vacío 20 KB, lleno 65 KB, tapa 8 KB, siete niveles de 33 a 50 KB) suma ≈392 KB de día y ≈423 KB de noche, ya decodificado; la moneda pesa 3 KB [V, medido en el repo con un script que lee las claves de `WEBP` sin imprimirlas] — [`app/index.html`](/home/user/Homecoming/app/index.html).
- **Movimiento ya hecho.** La tapa salta, el tarrito sale a la derecha y cae otro, y `prefers-reduced-motion` hoy apaga el estallido y la transición [V, repo] — [`app/index.html`, CSS del tarrito](/home/user/Homecoming/app/index.html).
- **Reducir movimiento.** Se recomienda reducir los efectos decorativos y conservar los de retroalimentación, y no apagar todo con `animation: none` a ciegas [V] — [web.dev](https://web.dev/articles/prefers-reduced-motion). Las regiones `aria-live="polite"` son para cambios importantes pero no rápidos; `assertive` «puede ser extremadamente molesto»; conviene que la región exista desde el inicio [V] — [MDN, regiones vivas](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions).
- **Sin servidor no hay empujón.** En iPhone, Web Push existe para apps agregadas a la pantalla de inicio desde iOS 16.4, pide un gesto del usuario y trae el distintivo del ícono (Badging); el artículo no trata notificaciones programadas localmente [V] — [WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/). Homecoming no tiene servidor de notificaciones y ya usa eventos de calendario [V, repo] — [Spec, Enganche](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md).
- **Estándares que sé pero no pude abrir (W3C bloqueado):** WCAG 2.2.2 (contenido que se mueve solo más de 5 s debe poder pausarse) y 2.3.3 (animación por interacción, nivel AAA) [I].

### Inferences

**Los 8 estados.** Todos se derivan de datos existentes (`hoursFloor`, pagos, deudas); no hace falta campo nuevo ni tocar `sample()`, así que no se mezcla con el respaldo [I].

| # | Estado | Cuándo (dato real) | Arte | Movimiento (código) | Frases (voseo) |
|---|---|---|---|---|---|
| 1 | Hola | Al terminar Armá tu plan, primera vez en Progreso | vacío actual | la tapa se levanta como quien saluda | «Soy tu tarrito. Acá guardo las horas que traigás de vuelta.» |
| 2 | Reposo | Tarrito nuevo, vacío, después de llenarse uno | **pose nueva: dormido** (ojos cerrados, lentes arriba) | sin movimiento | «Uno nuevo, vacío. Sin apuro.» |
| 3 | Llenándose | Estado normal, 24–74 % | los 7 niveles actuales | transición suave entre niveles | «Llevás {have} de {need} horas hacia {logro}.» |
| 4 | Asomado | ≥ 90 % del siguiente logro | **pose nueva: asomado** (lentes en la punta de la nariz, mira la ranura) | un cabeceo | «Ya casi. Faltan {n} horas.» |
| 5 | Celebrando | Se llena | **pose nueva: lleno con lentes arriba y ojos felices** | la tapa salta (ya existe), monedas | «¡Se llenó! Son {need} horas que ya son tuyas.» |
| 6 | Deuda cerrada | Una deuda llega a cero | pose de celebrar, más chica | un salto corto | «Se fue {nombre}. Una menos.» |
| 7 | Acompañando | Pago ajustado, ahorro usado, horas que bajan, regreso tras tiempo | **ninguna**: el cuerpo de siempre | la tapa asiente una vez | «Para eso estaba. Usarlo no es fallar.» · «Cambió el valor de tu hora; por eso cambió el número. Lo pagado sigue pagado.» · «Tus {h} horas siguen acá.» |
| 8 | Callado | Hoy, Deudas, Tu plata, Ajustes; y Progreso si nada cambió desde la última visita | el que esté | ninguno | (sin frase) |

**Dónde aparece.**
- **Progreso:** su casa. Una sola frase bajo el tarrito, solo cuando el estado cambió desde la última visita.
- **Después de «Ya pagué»:** cameo de unos 64 px en la hoja de confirmación, solo si el pago sube las horas («+3 h a casa»), una frase.
- **Al ganar un sticker:** el tarrito celebra; el sticker sigue siendo arte aparte.
- **Final de Armá tu plan:** primera aparición (por qué ahí: el tarrito representa avance y antes del plan no hay avance; mostrar una cara sonriente junto al número que asusta en la bienvenida es lo que el punto 8 de las reglas evita). **La bienvenida sigue siendo de la casa**, que Wilmer ya aprobó.
- **Texto en el calendario (.ics):** una frase sin imagen, p. ej. «Hoy te pagan. Si podés, anotá tu pago y mirá cuántas horas volvieron.»
- **Opcional, después:** «Ponele nombre a tu tarrito» en Ajustes (efecto IKEA, que el spec ya lista como pendiente). El nombre escrito por la persona va con `esc()` (regla 6).

**Voz.** Primera persona solo sobre sí mismo y sobre hechos («Guardé», «Acá estoy»); nunca sobre la conducta de la persona ni sobre sus propios sentimientos causados por ella. Una frase, máximo 12 palabras, una exclamación solo al celebrar. Humor seco y raro por los lentes («Los lentes son por tanta moneda»), no más de 1 de cada 10 frases. Varias frases por estado, elegidas por fecha (el spec ya lo prevé). Todas en el diccionario I18N, ES y EN, con parámetros (`{nombre}`, `{n}`), sin armar frases por pedazos (reglas 6 y 7).

**Peso.** Las 3 poses nuevas, equivalentes en peso a vacío (~20 KB), nivel alto (~50 KB) y lleno (~65 KB), suman ≈135 KB de día y ≈140 KB de noche; embebidas en `index.html` serían ≈370 KB en base64, cerca de **+7 %**. Alternativa: archivos aparte en una carpeta como `app/stk/`, cargados la primera vez y guardados por el service worker, con el cuerpo normal como respaldo si no hay internet. **Recomendado: archivos aparte** (la primera apertura en 4G ya es el punto flojo del spec) [I].

**Accesibilidad.**
- La imagen lleva `alt=""` (decorativa) porque el estado va en texto real al lado; la frase es el contenido accesible.
- Anunciar con `role="status"` (educado) **solo** lo que cambia por una acción de la persona (se llenó, deuda cerrada), una vez, con la región ya en el HTML [MDN, V].
- Con «reducir movimiento»: sin salto ni cabeceo; las poses cambian al instante; ningún movimiento en bucle (ni «parpadeo»). Sin ese ajuste tampoco hay bucles de más de 5 s sin forma de pausarlos [web.dev V; WCAG 2.2.2 I].
- Nada de emojis en las frases (lector de pantalla) y la expresión nunca es la única señal: el estado siempre está dicho.
- Si el tarrito se toca (hoja «Tu tarrito»), 44 px mínimo, como ya dicta el spec.

**Prompts para el modelo de imagen (español).** Adjuntar siempre `jar-empty-day.png`, `jar-full-day.png` y `nivel-70-day.png` como referencia, pedir una pose por mensaje y alinear luego con `tarrito_niveles.py` (aprendido en ocho rondas). Noche: se convierte con las herramientas existentes, no se pide.

*Bloque de estilo (va al principio de cada prompt):* «Ilustración vectorial plana de un tarro de vidrio con cara, idéntica en forma, tamaño y posición al tarro de las imágenes adjuntas. Contorno tinta #252B3A de **grosor uniforme y fino, igual al del tarro vacío adjunto (unos 6–7 px en 1254 px)**, no más grueso. Tapa índigo #304DB5 con perilla redonda y ranura para monedas; vidrio celeste #DBE5F1 con un brillo vertical crema a la izquierda; monedas albaricoque #F2A97E con borde tinta y un círculo interior; sombra elíptica albaricoque debajo. Lentes ovalados negros #252B3A, nariz de una sola línea curva, boca de una sola línea. Fondo transparente o liso, encuadre cuadrado 1254×1254. Sin texto, sin letras, sin manos ni brazos, sin degradados ni sombras suaves.»

1. **Dormido (vacío):** «Igual al tarro vacío adjunto. Los lentes quedan subidos, apoyados arriba sobre el vidrio. Los ojos están cerrados, dos arcos suaves hacia abajo. La sonrisa es más pequeña y tranquila. Sin monedas. Dos pequeñas “z” de trazo simple en celeste, a la derecha de la tapa.»
2. **Asomado (nivel ~74 %):** «Igual al nivel 74 % adjunto, con las mismas monedas. Los lentes bajados hasta la punta de la nariz; se ven los ojos, redondos, mirando hacia arriba a la derecha, hacia la ranura de la tapa. La boca, una sonrisa pequeña de expectativa.»
3. **Celebrando (lleno):** «Igual al tarro lleno adjunto. Los lentes subidos al borde superior del vidrio; ojos felices en forma de arcos hacia arriba; sonrisa abierta pequeña. La tapa levemente inclinada y levantada unos 8°. Tres monedas sueltas saltando sobre la tapa y tres destellos de cuatro puntas, uno índigo y dos albaricoque.»
4. **Opcional, prueba aparte: «Sin lentes» (para momentos de verdad):** «Igual al nivel 46 % adjunto, sin lentes: ojos abiertos, tranquilos y amables, mirando de frente; sonrisa suave.» Riesgo: solo existiría en un nivel y se vería el salto de monedas al usarlo en otros; probar primero con un solo momento (ahorro usado) o como capa de solo ojos [I].

**Cómo probarlo (plan beta del spec).** Con 5 personas, Progreso con y sin la frase y con y sin el tarrito de cameo. Preguntas: «¿Sentiste que el tarrito te juzgó alguna vez?», «¿Te acompañó o te estorbó?», «¿Qué te dijo la última vez?» (si no se acuerdan, la voz sobra). Un resultado que la sostiene: nadie lo siente juez y al menos 3 recuerdan una frase [I].

### Gaps
- No medí el peso real de los archivos nuevos: son estimaciones con los archivos equivalentes.
- No probé la pose «sin lentes» ni el truco de la capa de solo ojos: pueden fallar contra las monedas.
- No comprobé en un iPhone el cabeceo ni la transición de poses (no comprobado en iPhone).

## 5. Encaje cultural en Costa Rica

### Takeaway
Los personajes publicitarios ticos son de comida y comercio, con humor y mucha nostalgia; no hallé ningún personaje de banco para adultos con deuda. El tono casual funciona en banca (NN/g), y «pura vida» es una expresión real y a la vez un lema turístico gastado: mejor no hacerlo la muletilla del tarrito.

### Cited Findings
- Una exposición reunió 80 personajes publicitarios costarricenses desde los años 50: la vaca Lula (Dos Pinos), Pinito, Tito Gallito, Gollo y Fresita, Tío Pelón, El Verdugo, Indio del Cacique, Tía Florita y Jacinto Basurilla (ICT, mensaje ambiental). El curador dice que «la idiosincrasia de nuestro país se plasma en los personajes», que se prueban con público (estilo gráfico, colores, rasgos de personalidad) y que los propios han perdido espacio frente a figuras importadas [V; fecha del artículo no confirmada] — [La Nación](https://www.nacion.com/viva/cultura/los-personajes-de-la-publicidad-costarricense-juegan-y-sonrien-en-el-madc/CTUXP3ALYFGJJKQVU6JPRGK43E/story/).
- Harrick's relanzó a «Comelón», personaje de los años 80 y 90, para conectar con quienes lo conocieron de niños: nostalgia como estrategia [V; la fecha que mostró la página puede ser la de la consulta] — [El Financiero CR](https://www.elfinancierocr.com/negocios/harricks-trae-de-vuelta-a-su-personaje-comelon/RR32G2WBRNH3RNMTD6DXGJ4XOE/story/).
- Educación financiera con personajes en CR existe para niños: Club de Leoncitos de BAC (5 a 10 años, desde 2010) y la plataforma Monetarium (6 a 12 años); BN tiene un juego de mesa; BCR ofrece sobres electrónicos para hijos; Banco Popular lanzó la tarjeta BP Pets (mascotas de verdad) [NV] — [CRHoy, vía buscador](https://www.crhoy.com/nacionales/un-libro-impulsa-la-educacion-financiera-desde-la-ninez/); [El Financiero CR, vía buscador](https://www.elfinancierocr.com/finanzas/tarjetas-de-debito-para-menores-de-edad-conozca/P7HF6E2BPRCGTLBMNLJBOVM74U/story/); [Delfino, vía buscador](https://delfino.cr/2025/06/banco-popular-lanza-tarjeta-bp-pets-un-homenaje-financiero-a-los-companeros-mas-leales-de-la-familia).
- Se llama «ticos» por el diminutivo en «-ico» («momentico»). «Usted» es el pronombre predominante; «vos» se usa entre amigos y familia y, según el artículo, «es menos popular en menores de 30 años, a 2016» (afirmación sociolingüística de una terciaria, a tomar con cuidado). Ejemplos de tiquismos: «mae», «tuanis», «chima», «taco» [V, terciaria] — [Wikipedia, español de Costa Rica](https://en.wikipedia.org/wiki/Costa_Rican_Spanish).
- «Pura vida» expresa bienestar y sirve de saludo; la entrada en español dice que nació de una película mexicana de 1956 [V, terciaria] — [Wikipedia, Pura vida](https://es.wikipedia.org/wiki/Pura_vida). Que su comercialización como lema turístico preocupa a algunos ticos por diluir su sentido sale de resúmenes de buscador [NV] — [Delfino, vía buscador](https://www.delfino.cr/2024/03/pura-vida-el-eslogan-costarricense-que-nos-caracteriza).
- El perezoso «Tico» se usó en campañas del ICT y en la cola de un avión de Frontier; la rana de ojos rojos se considera la «mascota nacional no oficial» [NV] — [La Nación, vía buscador](https://www.nacion.com/economia/video-ict-recupera-la-imagen-del-perezoso-para/SFNX5O76WNHABH7MW6QCBQNDCU/story/).

### Inferences
- Un personaje-objeto con humor suave cabe en la tradición de personajes ticos (la vaca Lula, Pinito); lo que no tiene precedente es la deuda, así que la seriedad la pone el texto [I].
- El voseo es decisión de Wilmer y suena a confianza. Se pone a prueba si «mirá» y «tenés» suenan naturales a adultos mayores, donde «usted» podría ser lo esperado; el resultado de esa prueba decide, no yo [I].
- Léxico recomendado: «ya casi», «qué bien», «con gusto», «tranquilidad», «listo». Evitar «mae» y «diay» (marcan edad y grupo), y «pura vida» como muletilla; una vez, en una celebración rara, puede pasar [I]. El humor tico que respalda esto no tiene fuente: ponerlo a prueba, no asumirlo.
- Revisar que «tarrito» no cause un chiste no deseado en CR; no lo pude verificar [NV].

### Gaps
- Sin fuente sobre el humor «tico» como rasgo medido. La exposición habla de idiosincrasia pero no define humor.
- No hallé encuestas de aceptación de mascotas en apps financieras en CR.

## Caminos nuevos (direcciones que Wilmer no pidió)

Ranking al final del apartado. Cada uno con su evidencia y su contra.

**A. La casa, no el tarrito, como compañera.** *Homecoming* es volver a casa; «horas a casa». Una casa tica que se enciende por dentro a medida que vuelven las horas (la ventana, la mecedora que ya se mueve en la bienvenida).
- *Evidencia:* el lugar que crece engancha sin necesitar cara: el bosque de Forest y la ciudad de Fortune City [V] — [App Store, Forest](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515), [App Store, Fortune City](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884). La casa ya está aprobada y animada (v7.40) [V, repo] — [Spec 6e9 H](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md). NN/g reporta que lo «hecho a mano» se lee como señal de confianza [NV] — [NN/g, vía buscador](https://www.nngroup.com/articles/handmade-designs/).
- *Contra:* sin cara hay menos apego, y el apego fue el mecanismo del oso polar [NV]; la casa no «reacciona»; el tarrito ya es querido (Wilmer: «el tarrito con anteojos, OG»). Híbrido posible: el tarrito vive en la casa (sobre la mesa o la ventana).

**B. Sin mascota: acompañar solo con palabras.** Una voz que habla poco.
- *Evidencia:* tono casual fue lo que mejor funcionó en banca (+0,7 amistad, +0,3 confianza) [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/); la interfaz conversacional baja el estrés financiero, sobre todo con bajo bienestar [NV — EMAC](https://proceedings.emac-online.org/pdfs/A2022-107747.pdf); el spec ya tiene «Esto es para vos».
- *Contra:* cero apego y poca memoria; Wilmer pidió menos texto en toda la app («los textos reducidos todos queda super») [V, repo] — [LENGUAJE.md](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md); sin imagen la gente salta el texto [I].

**C. Compañero en la pantalla de bloqueo, el widget o la notificación.**
- *Evidencia:* la notificación es la palanca más fuerte de Duolingo y la más criticada [V, terciaria — Wikipedia](https://en.wikipedia.org/wiki/Duolingo); en iPhone existe Web Push para apps instaladas desde iOS 16.4 [V — WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/).
- *Contra:* necesita servidor de notificaciones y Homecoming no lo tiene; el spec excluye «notificaciones a la hora de la ansiedad»; los widgets de iPhone piden app nativa [I, no verificado]. Lo viable sin servidor: la voz del tarrito en el texto del evento del calendario (sección 4).

**D. El compañero es «tu yo del futuro» (casa sin deuda con tu nombre).**
- *Evidencia:* imágenes del yo envejecido subieron el ahorro en laboratorio [NV — Hershfield](https://www.stern.nyu.edu/experience-stern/faculty-research/hershfield-retirement-savings); Homecoming ya tiene «Hola, {nombre}».
- *Contra:* la réplica de 2020 no halló el efecto [NV — IDEAS](https://ideas.repec.org/a/cup/judgdm/v20y2025ip-_9.html); mirar a un «yo sin deuda» puede doler; pide foto o avatar (privacidad y arte) y rompe «la simpleza es el secreto».

**E. Compañeros humanos: el tarrito de la pareja o la familia.**
- *Evidencia:* conectarse con otros redujo la deuda en quienes temen el juicio [NV — Ivey](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/); Finch tiene «Goal Buddies» [V — App Store, Finch](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748); Duolingo tiene rachas de amigos hasta de cinco personas [V, terciaria — Wikipedia](https://en.wikipedia.org/wiki/Duolingo); Homecoming ya sincroniza el plan de la pareja [V, repo] — [Spec 6j](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md).
- *Contra:* el estigma que se anticipa es justo lo que impide compartir; el efecto del estudio fue en clases comunitarias presenciales, no en una función de app [I]; complejidad y privacidad.

**F. Cameo mínimo: un compañero que solo sale en hitos.**
- *Evidencia:* el propio spec ya limita el consejo a «después de pagar»; los compañeros siempre presentes cansan y pasan a engagement por recompensa (Finch 9 meses [NV]); lo juguetón en exceso baja la confianza [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/).
- *Contra:* se siente menos «compañero» de lo que pidió Wilmer.

### La posición contraria: por qué una mascota podría ser mala idea en una app de deudas
1. **Confianza.** La confianza explica 52 % de lo atractivo; lo juguetón en un tema serio la bajó (−0,3 en seguros) [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/). Una cara cuenta con eso en contra [I].
2. **Una cara puede sentirse como un juez.** Quien anticipa el juicio se esconde (~20 % se preocupa moderada o mucho) [NV — Ivey](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/); unos ojos que «miran» el saldo pueden empujar a no abrir la app, el efecto avestruz [I].
3. **Infantilizar.** Una persona adulta con una deuda real puede sentirse tratada como niño (los bancos ticos usan personajes para niños) [NV — CRHoy](https://www.crhoy.com/nacionales/un-libro-impulsa-la-educacion-financiera-desde-la-ninez/); no hay estudio, es una crítica de diseño [I].
4. **La culpa viene de las mecánicas, y una mascota las amplifica.** Forest, Habitica, Tamagotchi y la racha de Duolingo castigan la ausencia [V]; el tarrito evita esto si no tiene necesidades, pero un compañero **invita** a añadirlas [I].
5. **Apego y recompensa.** Los compañeros pueden fomentar sobreuso y baja de autoeficacia [NV — revisión](https://pmc.ncbi.nlm.nih.gov/articles/PMC12491886/) y «adicción» a lo gamificado [NV — Chalmers](https://research.chalmers.se/en/publication/552903). En una app de deudas, la meta es salir de la app, no engancharse.
6. **Simpatía no es honestidad.** Cleo tiene personalidad y una sanción de 17 millones de dólares por afirmaciones engañosas [NV — FTC](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers): un rostro amable puede dar una confianza que el producto debe merecer.
7. **El apego se puede volver rechazo.** El «Duo está muerto para mí» de 2025 [V, terciaria — Wikipedia](https://en.wikipedia.org/wiki/Duolingo).
8. **No hay evidencia directa en deudas ni en CR.** Todo lo de arriba se transfiere por analogía [I]; y cuesta arte, peso y pruebas, cuando «la simpleza es el secreto» ([CLAUDE.md](/home/user/Homecoming/CLAUDE.md)).

*Respuesta a esa posición:* el tarrito es un **objeto sin necesidades**, callado por defecto, que solo se alegra con lo bueno y no comenta lo malo. Eso desactiva 2, 4 y 5 en el diseño; 1, 3 y 8 se prueban con personas.

### Ranking de caminos (mi lectura, [I])
1. **F + A como visión y B como piso:** el tarrito de cameo (sección 4) dentro de una casa que cada vez se ve más encendida; las palabras bastan cuando el tarrito calla.
2. **E** como segundo paso, después de la beta, porque sí actúa sobre el estigma.
3. **C** solo como frase en el evento de calendario.
4. **D** no, por ahora (evidencia mixta y complejidad).
5. Probar **B contra F** con las 5 personas: es la pregunta que decide si el tarrito vale su costo.

## Tabla de imágenes guardadas

Carpeta: `/home/user/Homecoming/docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`. Todas son capturas de la ficha de la App Store (alojadas en `is1-ssl.mzstatic.com`, descargadas el 2026-10-07 a 600 px de ancho, JPG de 59 a 218 KB). **Solo referencia interna de investigación: no se integran ni se reutilizan en la app.** Ningún sitio se negó a entregar la imagen; el único bloqueo fue de otros hosts (ver abajo).

| archivo | qué muestra | URL de origen (ficha · imagen) | fecha |
|---|---|---|---|
| `f2-finch-aventura.jpg` | Pájaros «de aventura, vuelven en 7:36» y lista de 3 metas del día | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/01/f7/19/01f7194f-379f-5b81-bb5d-e05a30711938/iPhone_social_large_04.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-finch-animo.jpg` | Pájaro regando una flor, globo «Nourish what matters to you, cheep!» y progreso de autocuidado | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bf/c4/59/bfc45963-b7a0-97e2-39c1-da95a3059a3c/iPhone_social_large_06.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-finch-amigos.jpg` | «Goal Buddies»: dos pájaros con pompones y botón «Send encouragement» | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/79/1d/c2/791dc207-24ec-5d17-ae7f-2faafaf7bdbc/iPhone_social_large_05.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-duolingo-racha.jpg` | Duo con llama, «Keep it up! I'm off to brag about your streak», racha de 3 días | [ficha](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/37/b0/99/37b099cd-086d-b920-2ed3-0be6507353c4/V2_iOS6.5_06.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-duolingo-personajes.jpg` | Lección con personaje y globo de diálogo | [ficha](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c2/f5/5c/c2f55ce1-38da-64cc-a7ec-af549fd053e6/V2_iOS6.5_04.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-cleo-deuda.jpg` | «End the debt spiral»: fecha sin deudas, interés evitado, «Smallest amount first» | [ficha](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/1d/f4/ca/1df4ca24-66ae-dcdc-ffd2-f865ebb606c5/ASO_CPP_JulyGTM-Consumer-AI-Owned_CRID2164.3.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-cleo-habla.jpg` | «Cleo talks back — You've been warned», chat con burla «So is your willpower, apparently» | [ficha](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/dd/f1/a4/ddf1a497-32af-0e47-e38e-9c8deb41901e/ASO_CPP_JulyGTM-Consumer-AI-Owned_CRID2164.2.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-forest-marchita.jpg` | Bosque joven con globo «Stay focused, or I'll wither!» | [ficha](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/3a/01/d8/3a01d8d7-5aab-30eb-0063-fb946b406f88/en-1.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-forest-bosque.jpg` | Bosque isométrico crecido, resumen del año | [ficha](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/97/0d/83/970d8367-8531-fd46-8249-dbc44951770d/en-3.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-habitica-mascotas.jpg` | Colección de mascotas y monturas (pixel art) | [ficha](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/61/6a/57/616a57c1-7ed4-0afe-bb9d-3726ad246d4b/101c1417-db8d-4b21-bb62-58e0896c6689_6_pets_6.5.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-habitica-salud.jpg` | Avatar con barras de salud, experiencia y maná sobre la lista de tareas diarias | [ficha](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/90/93/93/90939344-d4f8-fe62-e394-ca90c1d35af2/3ba5d260-29bd-405e-a800-12f961ab8b53_1_mockup_6.5.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-fortune-ciudad.jpg` | Ciudad que crece con cada gasto anotado, «Watch the City Flourish» | [ficha](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/37/44/10/374410d3-5d2a-c97f-27fa-cb71d2d012d5/iphone-6-en.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-fortune-animales.jpg` | Presupuesto con tarro al 75 % y un yeti asesor con lentes | [ficha](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/1f/85/ed/1f85edde-628c-7c59-ee9b-a262f06fb323/iphone-5-en.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-puerquito-metas.jpg` | «Mis metas»: cerditos con lentes; «META LOGRADA» con el cerdito sobre monedas y banderita | [ficha](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/Purple113/v4/df/ed/f1/dfedf1ec-7834-8d64-0157-4a65b631f3f0/pr_source.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-puerquito-chanchito.jpg` | Pantalla de meta con el cerdito grande y «Ahorro total» | [ficha](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/Purple113/v4/4d/e0/32/4de032ca-3f31-88d9-cb1d-908948a5c053/pr_source.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-monobank-gatos.jpg` | «11 000 000+ customers» con una multitud de gatos con distintas expresiones | [ficha](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ee/44/63/ee446366-d32f-d514-b0ef-d70ec801e861/app_store_screen_6-9_03.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-monobank-gato-mercado.jpg` | Mercado con pagos a cuotas y el gato en el banner «Split everything into 10+ payments» | [ficha](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/34/a7/b9/34a7b951-7d2b-2012-d4e5-4512c8b7e402/app_store_screen_6-9_05.jpg/600x1300bb-60.jpg) | 2026-10-07 |

## Hosts bloqueados

No rodeé ningún bloqueo. **Abrieron:** `apps.apple.com`, `is1-ssl.mzstatic.com` (por la apertura del 6 oct), `www.nber.org`, `www.nngroup.com`, `web.dev`, `developer.mozilla.org`, `webkit.org`, `www.nacion.com`, `www.elfinancierocr.com`, `ideas.repec.org`, `en.wikipedia.org`, `es.wikipedia.org`. `pubmed.ncbi.nlm.nih.gov` responde pero con una pared de cookies que impide leer los resúmenes de cada artículo. `developer.apple.com` abre, pero la guía de movimiento no entrega texto (página que carga con JavaScript). La URL `nngroup.com/articles/mascots/` dio 404 porque no existe (no es bloqueo). `itunes.apple.com` (API de búsqueda de la tienda) está bloqueado: se usó el buscador para encontrar las apps.

**Bloqueados al abrir la página** (error de salida de red o 403) y qué iba a buscar:

| Host | Qué sitio es | Qué iba a buscar |
|---|---|---|
| `arxiv.org` | preprints | FocusBuddy (2609.00412); «When Gamification Spoils Your Learning» (2203.16175); patrones oscuros (1907.07032); «Adaptation Paradox» en chatbots compañeros |
| `sifted.eu` | prensa de startups europeas | Artículo sobre los comediantes que escriben a Cleo |
| `research.chalmers.se` | repositorio de la universidad Chalmers | La autoetnografía de 9 meses con mascota de autocuidado (título y método) |
| `cepr.org` | centro de investigación económica (VoxEU) | Resumen de «The Ostrich in Us» con las cifras de Meniga |
| `blog.duolingo.com` | blog de Duolingo | Racha, notificaciones y cifras propias sobre Duo |
| `www.sec.gov` | EDGAR (regulador de EE. UU.) | Cartas a accionistas de Duolingo sobre usuarios activos y Duo |
| `www.deceptive.design` | catálogo de patrones engañosos | Definición y ejemplos de «confirmshaming» |
| `www.ftc.gov` | regulador de consumo de EE. UU. | Comunicado de Cleo (17 millones de dólares) |
| `www.w3.org` | estándares web | WCAG 2.2: 2.3.3 «Animation from Interactions» y 2.2.2 |
| `www.meltwater.com` | consultora de monitoreo de medios | Cifras de la campaña «Duo ha muerto» |
| `wlu.ca` | Universidad Wilfrid Laurier | Comunicado sobre estigma de la deuda y apoyo entre pares |
| `www.frontiersin.org` | revista Frontiers | Estudio de agentes pedagógicos (10.3389/fpsyg.2025.1635465) |
| `pages.stern.nyu.edu`, `www.stern.nyu.edu` | NYU Stern | PDF y resumen de Hershfield (futuro yo) |
| `pmc.ncbi.nlm.nih.gov` | archivo de texto completo de PubMed | Estigma de deuda (PMC13038143), revisión de agentes conversacionales (PMC12491886), gamificación y depresión (PMC8669581), deuda y salud mental (PMC13089121) |
| `journals.sagepub.com` | editorial SAGE (dio 403) | Resumen del artículo de estigma de deuda en *JMR* |
| `revistas.uned.ac.cr` | revista de la UNED de Costa Rica | Estudio de la mascota «El Verdugo» (1983–2025) |
| `crhoy.com` | prensa de Costa Rica | Monetarium y educación financiera con personajes |
| `delfino.cr` | prensa de Costa Rica | Artículo de «pura vida» y la tarjeta BP Pets |
| `www.theguardian.com` | prensa del Reino Unido | Artículo sobre el modo «roast» de Cleo |
| `www.colorado.edu`, `udspace.udel.edu` | universidades | Resumen de Silverman y Barasch (rachas rotas) |
| `www.ivey.uwo.ca` | escuela de negocios Ivey | Cifras de Moorhouse y otros (estigma y encubrimiento) |
| `tawannadillahunt.com` | página de la autora | PDF del oso polar virtual (Dillahunt) |
| `proceedings.emac-online.org` | congreso de marketing europeo | Resumen de Zehnle y Hildebrand (interfaces conversacionales y estrés) |
| `www.kellogg.northwestern.edu` | escuela de negocios Kellogg | Gal y McShane (pagar la deuda chica primero) |
| `www.psychologytoday.com` | revista de divulgación | Resumen de Breines y Chen (autocompasión) |
| `www.psychologicalscience.org` | asociación de psicología | Resumen del «efecto de empezar de cero» |
| `faculty.wharton.upenn.edu` | profesores de Wharton | PDF de Dai, Milkman y Riis |
| `cgap.org` | grupo de inclusión financiera (Banco Mundial) | Gamificación y diseño en finanzas para personas de bajos ingresos |
| `www.bostonfed.org`, `www.newyorkfed.org` | Reserva Federal de Boston y Nueva York | «The Gamification Effect» y el informe D2D sobre juegos y capacidad financiera |

**Probados solo con una consulta de cabecera, sin respuesta (000) o 403; probablemente bloqueados, no abrí sus páginas:** `investors.duolingo.com`, `www.duolingo.com`, `research.duolingo.com` (cartas, eficacia y ciencia de Duolingo); `medium.com`, `uxdesign.cc`, `www.smashingmagazine.com` (casos de diseño); `www.businessinsider.com`, `www.npr.org`, `www.bbc.com`, `www.wired.com`, `www.theverge.com`, `techcrunch.com`, `hbr.org` (prensa sobre Duo, Cleo y Finch); `journals.plos.org`, `www.jmir.org`, `mhealth.jmir.org`, `games.jmir.org`, `www.mdpi.com`, `www.nature.com`, `www.tandfonline.com`, `www.sciencedirect.com` (403), `dl.acm.org` (403, CHI y CSCW), `academic.oup.com` (403), `onlinelibrary.wiley.com` (403), `www.pnas.org`, `www.science.org`, `www.cambridge.org`, `www.researchgate.net`, `ssrn.com`, `osf.io`, `doi.org`, `api.crossref.org`, `openalex.org` (revistas y buscadores de artículos); `www.cfpb.gov`, `www.moneyandmentalhealth.org`, `www.stepchange.org` (deuda y salud mental); `finchcare.com`, `www.forestapp.cc`, `habitica.com`, `www.meetcleo.com` (sitios de las apps); `www.nubank.com.br`, `www.bncr.fi.cr`, `www.bn.com.cr`, `www.popular.cr` (bancos); `www.interaction-design.org`, `www.apple.com`, `www.youtube.com`, `www.tiktok.com`, `archive.org`, `web.archive.org` (diseño, videos y archivo).

## Fuentes sin enlace por falta de URL abierta

Ninguna afirmación del informe está sin fuente. Las marcadas [NV] se apoyan en el enlace del resumen de buscador citado.
