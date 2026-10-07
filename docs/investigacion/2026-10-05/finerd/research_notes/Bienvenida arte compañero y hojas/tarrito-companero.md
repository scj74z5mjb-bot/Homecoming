# El tarrito como compañero de la gente

Notas del 2026-10-07. Etiquetas: **[V]** abrí la fuente primaria y lo vi; **[I]** inferencia mía; **[NV]** no verificado (lo vi solo en el resumen de un buscador porque la página estaba bloqueada, o es de segunda mano). Las cifras que pasaron por el resumidor de WebFetch (Wikipedia, NN/g, fichas de la App Store) conviene cotejarlas contra la página antes de citarlas en el informe final. «Spec» = [`docs/HOMECOMING-v7-SPEC.md`](/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md).

Contexto del repo [V]: el tarrito de Progreso se llena por niveles (vacío, 7 intermedios, lleno) con las horas hacia el siguiente logro; la tapa va aparte y salta al llenarse; el arte lo genera el modelo de imagen (Spec 6e9 G). El spec ya excluye «rachas que se rompen, notificaciones a la hora de la ansiedad, pérdidas disfrazadas de ganancias» (Spec §9) y dice «Usarlo [el ahorro] no es fallar» (Spec 6e9 B).

## 1. ¿Qué apps usan compañero o mascota, y cómo exactamente?

### Takeaway
Hay cuatro familias: el compañero que **necesita** (Tamagotchi, Forest, Habitica, la racha de Duolingo), el que **acompaña sin castigar** (Finch), el **burlón** (Cleo, el Duo de los memes) y el **lugar que crece** (el bosque de Forest, la ciudad de Fortune City). El tarrito se parece a Finch y al cerdito Puerquito, con una diferencia que conviene proteger: no tiene necesidades, así que no se le puede fallar.

### Cited Findings
- **Duolingo (Duo).** La pantalla de racha muestra a Duo con un globo en primera persona («Keep it up! I'm off to brag about your streak») y un botón grande «keep your daily streak»; la ficha tiene 4,7 estrellas y 5 492 844 calificaciones [V] — [App Store, Duolingo](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) (`f2-duolingo-racha`). Los recordatorios frecuentes lo volvieron un meme que «persigue o amenaza»; Duolingo lo adoptó (video de abril de 2019). El 11 de febrero de 2025 anunció que Duo «murió» y lo resucitó el 25 cuando los usuarios juntaron 50 000 millones de XP; en mayo de 2025, por su giro de «IA primero», usuarios terminaron sus rachas en protesta («That Owl is Dead to Me»); 130 millones de usuarios activos al mes en el primer trimestre de 2025 [V, terciaria] — [Wikipedia, Duolingo](https://en.wikipedia.org/wiki/Duolingo). Una reseña en la ficha se queja de que perder la racha obliga a pagar gemas [V, anécdota]. Que una racha de 7 días suba 240 % la permanencia circula en blogs de diseño sin fuente de Duolingo [NV, dudoso].
- **Finch (autocuidado).** 4,9 estrellas, 760 530 calificaciones, elección de los editores de Apple. La ficha describe un chequeo matutino donde el pájaro «se energiza» y sale a explorar, y una vuelta nocturna donde «cuenta» su aventura; se personaliza (banderas, ayudas de movilidad, pronombres). Reseñas citadas dicen «me siento tan responsable de este pájaro» y que no hay castigo por tareas sin hacer (no es declaración de Finch) [V] — [App Store, Finch](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748). Las capturas muestran al pájaro «de aventura, vuelve en 7:36», metas del día, un globo «Nourish what matters to you, cheep!» y «Goal Buddies» donde amigos se mandan ánimo (`f2-finch-aventura`, `f2-finch-animo`, `f2-finch-amigos`). Ausentarse «de aventura» es no estar sin estar triste [I]. Un estudio autoetnográfico de 9 meses (depresión estacional) con una app así halló mejora del autocuidado, conexión emocional, interacción social y «adicción a las funciones gamificadas» [NV; título no confirmado] — [Chalmers, vía buscador](https://research.chalmers.se/en/publication/552903).
- **Cleo (dinero con personalidad).** 4,7 estrellas, 264 674 calificaciones. Las capturas venden «End the debt spiral» con «Debt Reset»: fecha sin deudas (mayo 2028), intereses evitados y estrategia «Smallest amount first» (bola de nieve), con la letra chica «requiere suscripción Plus»; y «Cleo talks back — You've been warned» con una burla de ejemplo («So is your willpower, apparently») [V] — [App Store, Cleo](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) (`f2-cleo-deuda`, `f2-cleo-habla`). Una reseña cuenta que se la recomendó una amiga a quien le encanta cómo «la roastea» y que la quería para su «problema de gasto crónico»; luego tuvo problemas con la app [V, anécdota]. Modo «roast» frente a «hype» y 15 redactores, algunos comediantes [NV] — [Sifted, vía buscador](https://sifted.eu/articles/want-to-make-your-ai-chatbot-funny-hiring-comedians-is-a-start). En marzo de 2025 pagó 17 millones de dólares a la FTC por afirmaciones engañosas sobre adelantos y cancelaciones difíciles [NV] — [FTC, vía buscador](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers).
- **Forest.** La ficha: «Stay off your phone and a tree grows. Leave early and it withers»; 4,8 estrellas, 49 517 calificaciones; el globo de la captura dice «Stay focused, or I'll wither!» [V] — [App Store, Forest](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) (`f2-forest-marchita`, `f2-forest-bosque`). Salir de la app seca el árbol; más de 2 millones de árboles reales plantados según la organización aliada [V, terciaria] — [Wikipedia, Forest](https://en.wikipedia.org/wiki/Forest_(app)).
- **Habitica.** El avatar sube de nivel; los compromisos incumplidos le restan vida; subir de nivel la restaura [V, terciaria] — [Wikipedia, Habitica](https://en.wikipedia.org/wiki/Habitica). Capturas: cientos de mascotas coleccionables y barras de salud, experiencia y maná; 4,3 estrellas, 3 477 calificaciones [V] — [App Store, Habitica](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) (`f2-habitica-mascotas`, `f2-habitica-salud`).
- **Fortune City (gastos).** Cada ingreso o gasto anotado hace crecer una ciudad; personajes animales (yeti, zorro, conejo con lentes) acompañan el presupuesto; 4,5 estrellas, 4 979 calificaciones [V] — [App Store, Fortune City](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) (`f2-fortune-ciudad`, `f2-fortune-animales`).
- **monobank (Ucrania), el banco más cercano a deuda.** El gato aparece «al cargar datos, procesar transacciones y en ajustes» como guía y señal de estado; desde septiembre de 2023 se lo viste completando tareas financieras (más de 100 versiones en 2024); explica temas en la base de conocimiento [V, terciaria] — [Wikipedia, Mono cat](https://en.wikipedia.org/wiki/Mono_cat_(mascot)). 4,9 estrellas, 965 160 calificaciones; una captura lo muestra en el banner de pagos a cuotas [V] — [App Store, monobank](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) (`f2-monobank-gatos`, `f2-monobank-gato-mercado`).
- **Puerquito (alcancía en español).** App de ahorro por metas de Rome Rock LLC; 4,8 estrellas pero solo 79 calificaciones (tienda de Perú). Cada meta lleva un cerdito con lentes; la meta cumplida («META LOGRADA») lo muestra sentado sobre monedas con una banderita [V] — [App Store, Puerquito](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) (`f2-puerquito-metas`, `f2-puerquito-chanchito`). Es un personaje con lentes en una app de ahorro: parecido en idea al tarrito [I].
- **Tamagotchi (origen, 1996).** Tres medidores (hambre, felicidad, entrenamiento); la mascota podía morir en medio día de descuido; unos 98,1 millones vendidos hasta 2025 [V, terciaria; vieja] — [Wikipedia, Tamagotchi](https://en.wikipedia.org/wiki/Tamagotchi).

### Inferences
- Los compañeros aparecen en la celebración (Duo, Puerquito), en la carga y la espera (monobank), en el asesoramiento (Fortune City) y en las explicaciones (monobank). Ninguna ficha muestra uno que se calle por diseño, salvo la «aventura» de Finch [I].
- Los que castigan (Forest, Habitica, Tamagotchi) lo hacen con una pérdida visible; Finch cambia el castigo por ausencia y ánimo [I].
- El tarrito ya está en el cuadrante «objeto con metas» (Puerquito) con el comportamiento «crece contigo» (Finch). Falta decidir voz y momentos; no hace falta sumarle necesidades.

### Gaps
- No hallé una app de **deudas** (no de ahorro ni de gastos) con mascota; Cleo y monobank son comerciales (crédito, adelantos). No hay estudios de resultado de una mascota en apps de deuda.
- No abrí fuentes primarias de Duolingo (blog, cartas a accionistas): bloqueadas. Sus números vienen de terciarias.

## 2. ¿Qué dice la evidencia sobre engagement, motivación y confianza, y qué críticas hay?

### Takeaway
Un personaje puede subir el compromiso y bajar el estrés, pero la evidencia es pequeña, de otros contextos (aprendizaje, salud, ambiente) y ninguna es de deudas. Lo único medido en un contexto financiero (NN/g) dice que el tono juguetón puede **bajar la confianza** donde el tema es serio y que la confianza pesa mucho más que la simpatía. Las críticas fuertes (culpa, patrones oscuros, adicción) vienen de mecánicas de pérdida, no del dibujo.

### Cited Findings
- **Tono y confianza.** NN/g probó 4 pares de páginas casi idénticas (seguros, banca, hospitales, seguridad) con 100 personas de EE. UU. Tono casual en banca: más amigable (+0,7) y más confiable (+0,3). Tono juguetón en seguro de auto: más amigable (+0,3) pero **menos confiable (−0,3)**, «demasiado confianzudo». «El 52 % de la variación del atractivo se explica por la confianza», contra 8 % por la simpatía [V] — [NN/g](https://www.nngroup.com/articles/tone-voice-users/).
- **Conversar baja el estrés financiero.** Tres experimentos: una interfaz conversacional reduce el estrés de planear frente a una hoja de cálculo, sobre todo con bajo bienestar financiero, porque la experiencia se vuelve más lúdica (Zehnle y Hildebrand, EMAC 2022) [NV] — [EMAC](https://proceedings.emac-online.org/pdfs/A2022-107747.pdf).
- **Agentes con personaje.** Un metaanálisis de 43 estudios (3 088 personas) halló un efecto pequeño pero significativo en aprendizaje, mayor en STEM y en escolares (fecha y autores no confirmados) [NV] — [IATED](https://library.iated.org/view/PENG2020AME); el «efecto persona» (1997, viejo) es sobre la percepción de la experiencia [NV] — [CHI 1997](https://www.chi1997.chistatic.hosting.acm.org/proceedings/paper/jl.html). Una revisión sistemática de agentes conversacionales en salud cardiometabólica: el antropomorfismo mejora el compromiso, con riesgo de apego excesivo y baja de autoeficacia [NV] — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12491886/).
- **Mascota virtual y conducta.** Con un oso polar virtual sobre hielo que se derrite, la gente cumplió más sus compromisos de ahorro de energía, sobre todo con apego emocional (Dillahunt y otros, 2008) [NV; vieja] — [PDF](https://tawannadillahunt.com/wp-content/uploads/2024/05/Motivating-with-a-Virtual-Polar-Bear.pdf). Con FocusBuddy (20 estudiantes, 2026) la mascota hizo cuidado mutuo cuando respetaba la concentración y «fabricó culpa» cuando no [NV; muestra chica] — [arXiv](https://arxiv.org/pdf/2609.00412).
- **Culpa.** Un estudio cualitativo de Duolingo (2022) halló aprensión y culpa extrema en algunos usuarios por el mal uso de la gamificación [NV] — [arXiv 2203.16175](https://arxiv.org/pdf/2203.16175).
- **Rachas rotas.** Siete estudios: una racha intacta sube el compromiso posterior frente a una rota, más si la persona se atribuye la ruptura y menos si puede «repararla» (Silverman y Barasch, *Journal of Consumer Research* 2023) [NV] — [CU Boulder](https://www.colorado.edu/business/faculty-research/2023/04/19/or-track-how-broken-streaks-affect-consumer-decisions).
- **Patrones oscuros.** Un rastreo de 11 000 tiendas halló 1 818 casos; el «confirmshaming» (avergonzar a quien dice que no: «No gracias, me gusta pagar completo») fue frecuente (Mathur y otros, CHI 2019) [NV] — [arXiv 1907.07032](https://arxiv.org/pdf/1907.07032).
- **Futuro yo.** Ver una imagen envejecida de uno mismo subió ~33 % lo destinado a jubilación y ~2× en una cuenta de ahorro (Hershfield y otros, *JMR* 2011); una réplica de 2020 con 219 personas no halló el efecto y una revisión de 2025 dice «prometedor pero variable» [NV] — [Stern NYU](https://www.stern.nyu.edu/experience-stern/faculty-research/hershfield-retirement-savings); [IDEAS](https://ideas.repec.org/a/cup/judgdm/v20y2025ip-_9.html).
- **Lo que ya usa Homecoming.** Concentrar pagos en la deuda más chica sube la motivación porque la gente infiere progreso de la mayor reducción *proporcional* en una sola cuenta (Kettle, Trudel, Blanchard y Häubl, *JCR* 2016; estudio de campo más tres experimentos) [V] — [IDEAS](https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html). Con 6 000 personas de una empresa de arreglo de deudas, cerrar cuentas predijo salir de la deuda sin importar el monto (Gal y McShane, *JMR* 2012) [NV; vieja] — [Kellogg](https://www.kellogg.northwestern.edu/news/blog/2012/08/07/the-snowball-approach-to-debt/).
- **Pérdida como motor.** Forest seca el árbol, Habitica resta vida, el Tamagotchi muere, Duolingo vendió reparar la racha y sufrió rechazo masivo en 2025 [V; sección 1].

### Inferences
- El efecto parece depender de **qué hace** el personaje (cuidado recíproco frente a culpa), no de que exista [I].
- Con bajo bienestar financiero, lo cálido y lúdico ayuda (EMAC) pero lo chistoso en un tema serio cuesta confianza (NN/g): calidez con humor seco y poco frecuente [I].
- Ningún estudio mide una mascota **en una app de deudas**; lo que se transfiera es hipótesis para las 5 personas del plan beta [I].

### Gaps
- No pude abrir los textos completos de Silverman y Barasch, Hershfield, Mathur: sus cifras son de resúmenes. No hallé estudio sobre infantilizar a adultos con dibujos en apps financieras (es crítica de diseño, no medida).

## 3. Deuda y estrés: vergüenza, evitación, y cómo reaccionar a un pago sin hacer o a un ahorro usado

### Takeaway
Quien debe mira menos su plata cuando le va peor y esconde la deuda por miedo al juicio. Un compañero con cara puede sentirse como un juez. Regla de oro: el tarrito **no reacciona** a lo malo; solo se alegra con lo bueno, y en un tropiezo la ayuda la da el texto de la app (un paso concreto), no la cara.

### Cited Findings
- **Efecto avestruz.** Con datos de inicio de sesión y gasto de Meniga (Islandia), la gente revisa más sus cuentas cuando le pagan, evita las cuentas en negativo, y el monitoreo sube de forma marcada cuando el saldo pasa de negativo a positivo (Olafsson y Pagel, NBER 23945, 2017, revisado 2023) [V] — [NBER](https://www.nber.org/papers/w23945). Que la atención se correlacione negativamente con la deuda de consumo viene del resumen de un buscador [NV].
- **Estigma y encubrimiento.** Quien anticipa ser juzgado por su deuda se oculta (secreto, gasto social, evitar pedir ayuda), lo que frena reducir la deuda y daña el bienestar; ~20 % de los endeudados del estudio se preocupaba de forma moderada o mucha; quienes se conectaron con otros en una condición comunitaria redujeron su deuda (Moorhouse, Goode, Cotte y Widney, *JMR*) [NV] — [Ivey](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/).
- **Autocompasión.** Tras un fracaso, la autocompasión (frente a la autoestima o la distracción) llevó a estudiar más y a querer mejorar más en cuatro experimentos (Breines y Chen, *PSPB* 2012) [NV; vieja] — [Psychology Today](https://www.psychologytoday.com/us/blog/the-science-of-willpower/201206/does-self-compassion-or-criticism-motivate-self-improvement).
- **Empezar de cero.** La gente retoma metas tras hitos temporales (inicio de semana o mes, después de un feriado o cumpleaños) porque se siente lejos de sus fracasos pasados (Dai, Milkman y Riis, *Management Science* 2014) [NV] — [Wharton](https://faculty.wharton.upenn.edu/wp-content/uploads/2014/06/Dai_Fresh_Start_2014_Mgmt_Sci.pdf).
- **Reglas del producto.** «Marcar o no marcar nunca cambia un número. No hay racha»; «No hay racha ni castigo»; «Usarlo no es fallar; es para eso»; la app no ve el banco («Es un cálculo: la app no ve lo que gastás») [V, repo] — Spec 6e9 B. Si sube el salario, las horas ganadas bajan y el tarrito retrocede; los stickers no se pierden [V, repo] — Spec, nota «Horas y salario».

### Inferences
**Reglas para que nunca avergüence** (propuestas) [I]:
1. **El tarrito no tiene necesidades.** No se pone triste, no «te extraña», no se seca. Nadie le falla.
2. **Su cuerpo no cambia con lo malo.** Si algo baja (salario nuevo, «Deshacer el último pago»), el nivel baja con fundido, sin cara triste, y el texto explica el número.
3. **Callar es una reacción válida.** Ante un pago sin anotar, el tarrito no dice nada: la app no sabe si no pagaste o no anotaste. El texto de Hoy pregunta sin suponer («¿Ya lo pagaste? Si sí, anotalo. Si no, el plan se puede ajustar»).
4. **Si habla en un tropiezo: hecho + normalizar + un paso, máximo dos frases.** «Ajustar el plan es parte del plan. Lo que ya pagaste sigue contado.» y un botón «Cambiar mi pago».
5. **Nada de contar días ni comparar.** Prohibido «hace X días», «otra vez», «no te rindás», «fallaste», «perdiste», «te extrañé», y comparaciones con otras personas.
6. **Ahorro usado:** «Para eso estaba. Usarlo no es fallar.» Sin monedas que se van; el ahorro es del chanchito, el tarrito solo asiente con la tapa.
7. **Mejor momento = pago y progreso**, cuando la gente sí mira (día de pago, saldo que mejora). Mes nuevo = «empezamos limpio» sin borrar horas.
8. **No aparece donde está el monto de la deuda** (Hoy, Deudas): no juntar una cara sonriente con el número que da miedo.
9. **Celebrar cerrar una deuda**, no solo cruzar umbrales de horas (Gal y McShane; Kettle y otros).

### Gaps
- No hay medición de cómo reacciona la gente en deuda a una cara que comenta su situación; todo es hipótesis a probar (sección 4).
- No leí los estudios de estigma completos: no sé si distinguen el juicio del banco, la familia o el dispositivo.

## 4. Propuesta concreta para el tarrito

### Takeaway
Un compañero **callado por defecto, sin necesidades, con ocho estados** que salen de datos que la app ya tiene (horas, pagos, deudas cerradas), con solo **3 poses nuevas** de arte (dormido, asomado, celebrando); el resto usa la tapa que ya se mueve más una frase. Vive en Progreso, hace un cameo corto después de «Ya pagué» y se calla en Hoy y Deudas.

### Cited Findings
- **Arte actual.** Cuerpo de vidrio con cara (lentes ovalados oscuros, nariz de una línea, sonrisa), tapa índigo con ranura, monedas albaricoque, sombra elíptica [V, mirado] — [`jar-empty-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-v736/jar-empty-day.png), [`nivel-46-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-niveles/nivel-46-day.png), [`jar-full-day.png`](/home/user/Homecoming/arte/aprobadas/tarrito-v736/jar-full-day.png). Los 7 niveles quedaron con la línea unas 3 veces más gruesa que el vacío y el lleno (16–24 px contra 6–7) y se alinean con `herramientas/tarrito_niveles.py` [V, repo] — Spec 6e9 G.
- **Peso medido.** `app/index.html` pesa 5 333 692 bytes. El juego actual del tarrito (vacío 20 KB, lleno 65 KB, tapa 8 KB, siete niveles de 33 a 50 KB) suma ≈392 KB de día y ≈423 KB de noche, ya decodificado; la moneda, 3 KB [V, medido con un script que lee las claves de `WEBP` sin imprimirlas] — [`app/index.html`](/home/user/Homecoming/app/index.html).
- **Movimiento ya hecho.** La tapa salta, el tarrito sale a la derecha y cae otro; `prefers-reduced-motion` hoy apaga el estallido y la transición [V, repo] — `app/index.html`, CSS del tarrito.
- **Reducir movimiento:** se recomienda reducir los efectos decorativos y conservar los de retroalimentación, no apagar todo a ciegas [V] — [web.dev](https://web.dev/articles/prefers-reduced-motion). **Lectores de pantalla:** `aria-live="polite"` es para cambios importantes pero no rápidos; `assertive` «puede ser extremadamente molesto»; la región debe existir desde el HTML inicial [V] — [MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions).
- **Sin servidor no hay empujón.** En iPhone, Web Push existe para apps agregadas a la pantalla de inicio desde iOS 16.4, pide un gesto del usuario y trae el distintivo del ícono; el artículo no trata notificaciones programadas localmente [V] — [WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/). Homecoming no tiene servidor de notificaciones y ya usa eventos de calendario [V, repo] — Spec, «Enganche».
- WCAG 2.2.2 (movimiento automático de más de 5 s debe poder pausarse) y 2.3.3 (animación por interacción, AAA): los conozco pero el sitio del W3C está bloqueado [I].

### Inferences

**Los 8 estados.** Se derivan de datos existentes (`hoursFloor`, pagos, deudas); no hace falta campo nuevo ni tocar `sample()`, así que no se cruza con el respaldo [I].

| # | Estado | Cuándo (dato real) | Arte | Movimiento (código) | Frases (voseo) |
|---|---|---|---|---|---|
| 1 | Hola | Al terminar Armá tu plan; primera vez en Progreso | vacío actual | la tapa se levanta, como quien saluda | «Soy tu tarrito. Acá guardo las horas que traigás de vuelta.» |
| 2 | Reposo | Tarrito nuevo y vacío después de llenarse uno | **pose nueva: dormido** (ojos cerrados, lentes arriba) | ninguno | «Uno nuevo, vacío. Sin apuro.» |
| 3 | Llenándose | Normal, 24–74 % | los 7 niveles actuales | fundido entre niveles | «Llevás {have} de {need} horas hacia {logro}.» |
| 4 | Asomado | ≥ 90 % del siguiente logro | **pose nueva: asomado** (lentes en la punta de la nariz, mira la ranura) | un cabeceo | «Ya casi. Faltan {n} horas.» |
| 5 | Celebrando | Se llena | **pose nueva: lleno, lentes arriba, ojos felices** | la tapa salta (ya existe) | «¡Se llenó! Son {need} horas que ya son tuyas.» |
| 6 | Deuda cerrada | Una deuda llega a cero | la de celebrar, más chica | salto corto | «Se fue {nombre}. Una menos.» |
| 7 | Acompañando | Pago ajustado, ahorro usado, horas que bajan, regreso tras tiempo | **ninguna**: el cuerpo de siempre | la tapa asiente una vez | «Para eso estaba. Usarlo no es fallar.» · «Cambió el valor de tu hora; por eso cambió el número. Lo pagado sigue pagado.» · «Tus {h} horas siguen acá.» |
| 8 | Callado | Hoy, Deudas, Tu plata, Ajustes; y Progreso si nada cambió desde la última visita | el que esté | ninguno | (sin frase) |

**Dónde aparece.**
- **Progreso:** su casa. Una frase bajo el tarrito, solo si el estado cambió desde la última visita.
- **Después de «Ya pagué»:** cameo de ~64 px en la hoja de confirmación, solo si el pago sube las horas («+3 h a casa»).
- **Al ganar un sticker:** el tarrito celebra; el sticker sigue siendo arte aparte.
- **Final de Armá tu plan:** primera aparición. Antes del plan no hay avance que guardar, y una cara sonriente junto al número que asusta es lo que la regla 8 evita. **La bienvenida sigue siendo de la casa**, ya aprobada.
- **Calendario (.ics):** una frase sin imagen: «Hoy te pagan. Si podés, anotá tu pago y mirá cuántas horas volvieron.»
- **Después:** «Ponele nombre a tu tarrito» en Ajustes (el spec ya usa la idea del «efecto IKEA» para nombrar las deudas); el nombre va con `esc()` (regla 6).

**Voz.** Primera persona solo sobre sí mismo y sobre hechos («Guardé», «Acá estoy»); nunca sobre la conducta de la persona ni sobre sentimientos propios causados por ella. Una frase, máximo 12 palabras, una exclamación solo al celebrar. Humor seco y raro por los lentes (no más de 1 de cada 10 frases). Varias frases por estado, elegidas por fecha (el spec ya lo prevé). Todas en el diccionario I18N, ES y EN, con parámetros (`{nombre}`, `{n}`), sin armar frases por pedazos (reglas 6 y 7).

**Peso.** Las 3 poses nuevas, del peso de las equivalentes (vacío ~20 KB, nivel alto ~50 KB, lleno ~65 KB), suman ≈135 KB de día y ≈140 KB de noche: embebidas en `index.html` serían ≈370 KB en base64, **+7 %**. Alternativa: archivos aparte (como `app/stk/`), cargados la primera vez y guardados por el service worker, con el cuerpo normal de respaldo si no hay internet. **Recomendado: archivos aparte**, porque la primera apertura en 4G ya es el punto flojo del spec [I].

**Accesibilidad.** Imagen con `alt=""` (decorativa) porque el estado va en texto real al lado. `role="status"` (educado) **solo** para lo que cambia por una acción de la persona (se llenó, deuda cerrada), una vez, con la región ya en el HTML [MDN]. Con «reducir movimiento»: sin salto ni cabeceo, poses que cambian al instante, nada en bucle (ni «parpadeo») [web.dev]. Sin emojis en las frases. La expresión nunca es la única señal: el estado siempre está dicho. Si el tarrito se toca, 44 px mínimo (Spec 6b).

**Prompts para el modelo de imagen (español).** Adjuntar siempre `jar-empty-day.png`, `jar-full-day.png` y `nivel-70-day.png`; una pose por mensaje; alinear después con `tarrito_niveles.py` (aprendido en ocho rondas). Noche: se convierte con las herramientas existentes, no se pide.

*Bloque de estilo (al principio de cada prompt):* «Ilustración vectorial plana de un tarro de vidrio con cara, idéntica en forma, tamaño y posición al tarro de las imágenes adjuntas. Contorno tinta #252B3A **fino y de grosor uniforme, igual al del tarro vacío adjunto (unos 6–7 px en 1254 px)**, no más grueso. Tapa índigo #304DB5 con perilla redonda y ranura para monedas; vidrio celeste #DBE5F1 con un brillo vertical crema a la izquierda; monedas albaricoque #F2A97E con borde tinta y un círculo interior; sombra elíptica albaricoque debajo. Lentes ovalados negros, nariz de una línea curva, boca de una línea. Fondo liso o transparente, cuadrado 1254×1254. Sin texto ni letras, sin manos ni brazos, sin degradados ni sombras suaves.»

1. **Dormido (vacío):** «Igual al tarro vacío adjunto. Los lentes subidos, apoyados arriba sobre el vidrio. Ojos cerrados, dos arcos suaves hacia abajo; sonrisa más pequeña y tranquila. Sin monedas. Dos pequeñas “z” de trazo simple en celeste a la derecha de la tapa.»
2. **Asomado (nivel ~74 %):** «Igual al nivel 74 % adjunto, mismas monedas. Lentes bajados hasta la punta de la nariz; se ven los ojos, redondos, mirando arriba a la derecha hacia la ranura. Sonrisa pequeña de expectativa.»
3. **Celebrando (lleno):** «Igual al tarro lleno adjunto. Lentes subidos al borde superior del vidrio; ojos felices en arcos hacia arriba; sonrisa abierta pequeña. Tapa levemente inclinada y levantada unos 8°. Tres monedas sueltas saltando sobre la tapa y tres destellos de cuatro puntas, uno índigo y dos albaricoque.»
4. **Opcional, prueba aparte: «sin lentes» (momentos de verdad):** «Igual al nivel 46 % adjunto, sin lentes: ojos abiertos, tranquilos y amables, de frente; sonrisa suave.» Riesgo: solo existiría en un nivel y en otros se vería el salto de monedas; probar con un solo momento (ahorro usado) o como capa de solo ojos [I].

**Cómo probarlo (plan beta del spec).** Con 5 personas, Progreso con y sin frase, con y sin cameo. Preguntas: «¿Sentiste que el tarrito te juzgó alguna vez?», «¿Te acompañó o te estorbó?», «¿Qué te dijo la última vez?» (si no se acuerdan, la voz sobra). Lo sostiene que nadie lo sienta juez y que al menos 3 recuerden una frase [I].

### Gaps
- Los pesos nuevos son estimaciones con archivos equivalentes, no medidas. No probé «sin lentes» ni la capa de solo ojos (pueden fallar contra las monedas). No comprobé en iPhone el cabeceo ni el cambio de poses.

## 5. Encaje cultural en Costa Rica

### Takeaway
Los personajes publicitarios ticos son de comida y comercio, con humor y mucha nostalgia; no hallé ninguno de banco para adultos con deuda. El tono casual funciona en banca (NN/g). «Pura vida» es una expresión real y a la vez un lema turístico gastado: mejor no hacerla la muletilla del tarrito.

### Cited Findings
- Una exposición reunió 80 personajes publicitarios ticos desde los años 50: la vaca Lula (Dos Pinos), Pinito, Tito Gallito, Gollo y Fresita, Tío Pelón, El Verdugo, Tía Florita, Jacinto Basurilla (ICT). El curador dice que «la idiosincrasia de nuestro país se plasma en los personajes», que se prueban con público (estilo gráfico, colores, rasgos de personalidad) y que los propios han perdido espacio frente a figuras importadas [V; fecha del artículo no confirmada] — [La Nación](https://www.nacion.com/viva/cultura/los-personajes-de-la-publicidad-costarricense-juegan-y-sonrien-en-el-madc/CTUXP3ALYFGJJKQVU6JPRGK43E/story/).
- Harrick's relanzó a «Comelón», personaje de los 80 y 90, para conectar con quienes lo conocieron de niños: nostalgia como estrategia [V; la fecha que mostró la página puede ser la de la consulta] — [El Financiero CR](https://www.elfinancierocr.com/negocios/harricks-trae-de-vuelta-a-su-personaje-comelon/RR32G2WBRNH3RNMTD6DXGJ4XOE/story/).
- La educación financiera con personajes en CR es para niños: Club de Leoncitos de BAC (5 a 10 años, desde 2010) y la plataforma Monetarium (6 a 12 años) [NV] — [CRHoy](https://www.crhoy.com/nacionales/un-libro-impulsa-la-educacion-financiera-desde-la-ninez/).
- Se llama «ticos» por el diminutivo en «-ico» («momentico»). «Usted» es el pronombre predominante; «vos» se usa entre amigos y familia y, según el artículo, «es menos popular en menores de 30 años, a 2016» (afirmación de una terciaria, con cuidado). Tiquismos de ejemplo: «mae», «tuanis», «chima», «taco» [V, terciaria] — [Wikipedia, español de Costa Rica](https://en.wikipedia.org/wiki/Costa_Rican_Spanish).
- «Pura vida» expresa bienestar y sirve de saludo; la entrada en español dice que nació de una película mexicana de 1956 [V, terciaria] — [Wikipedia, Pura vida](https://es.wikipedia.org/wiki/Pura_vida). Que su uso como lema turístico preocupa a algunos ticos por diluir su sentido sale de un resumen de buscador [NV] — [Delfino](https://www.delfino.cr/2024/03/pura-vida-el-eslogan-costarricense-que-nos-caracteriza).

### Inferences
- Un personaje-objeto con humor suave cabe en la tradición de personajes ticos (la vaca Lula, Pinito); lo sin precedente es la deuda, así que la seriedad la pone el texto [I].
- El voseo es decisión de Wilmer y suena a confianza. Probar con adultos mayores si «mirá» y «tenés» suenan naturales o si esperan «usted»; esa prueba decide [I].
- Léxico: «ya casi», «qué bien», «con gusto», «tranquilidad», «listo». Evitar «mae» y «diay» (marcan edad y grupo) y «pura vida» como muletilla; una vez, en una celebración rara, puede pasar [I]. El humor tico no tiene fuente: probarlo, no asumirlo.
- Revisar que «tarrito» no cause un chiste no deseado en CR; no lo pude verificar [NV].

### Gaps
- Sin fuente sobre el humor tico como rasgo medido; la exposición habla de idiosincrasia sin definir humor. Sin encuestas de aceptación de mascotas financieras en CR.

## Caminos nuevos (direcciones que Wilmer no pidió)

**A. La casa, no el tarrito, como compañera.** «Horas a casa»: una casa tica que se enciende por dentro a medida que vuelven las horas (la ventana, la mecedora que ya se mueve en la bienvenida).
- *Evidencia:* el lugar que crece engancha sin cara: el bosque de Forest y la ciudad de Fortune City [V] — [App Store, Forest](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515); la casa ya está aprobada y animada (Spec 6e9 H) [V, repo].
- *Contra:* sin cara hay menos apego, y el apego fue el mecanismo del oso polar [NV]; una casa no «reacciona»; el spec llama al tarrito «con anteojos (OG), sin cambios». Híbrido: el tarrito vive en la casa.

**B. Sin mascota: acompañar con palabras.**
- *Evidencia:* el tono casual fue lo mejor en banca (+0,7 amistad, +0,3 confianza) [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/); la interfaz conversacional baja el estrés, sobre todo con bajo bienestar [NV — EMAC](https://proceedings.emac-online.org/pdfs/A2022-107747.pdf); el spec ya tiene «Esto es para vos».
- *Contra:* poco apego y poca memoria; Wilmer pidió menos texto («los textos reducidos todos queda super») [V, repo] — [LENGUAJE.md](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md); sin imagen la gente salta el texto [I].

**C. Compañero en pantalla de bloqueo, widget o notificación.**
- *Evidencia:* la notificación es la palanca más fuerte y más criticada de Duolingo [V, terciaria — Wikipedia](https://en.wikipedia.org/wiki/Duolingo); en iPhone existe Web Push para apps instaladas desde iOS 16.4 [V — WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/).
- *Contra:* pide servidor de notificaciones y no lo hay; el spec excluye «notificaciones a la hora de la ansiedad»; los widgets de iPhone piden app nativa [I, no verificado]. Lo viable sin servidor: la voz del tarrito en el texto del evento del calendario.

**D. El compañero es «tu yo del futuro» (casa sin deuda con tu nombre).**
- *Evidencia:* imágenes del yo envejecido subieron el ahorro en laboratorio [NV — Stern](https://www.stern.nyu.edu/experience-stern/faculty-research/hershfield-retirement-savings).
- *Contra:* la réplica de 2020 no halló el efecto [NV — IDEAS](https://ideas.repec.org/a/cup/judgdm/v20y2025ip-_9.html); mirar un «yo sin deuda» puede doler; pide foto o avatar (privacidad, arte) y rompe «la simpleza».

**E. Compañeros humanos: el tarrito de la pareja o la familia.**
- *Evidencia:* conectarse con otros redujo la deuda en quienes temen el juicio [NV — Ivey](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/); Finch tiene «Goal Buddies» [V — App Store, Finch](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748); Homecoming ya sincroniza el plan de la pareja (Spec 6j) [V, repo].
- *Contra:* el estigma que se anticipa es lo que impide compartir; el efecto fue en clases comunitarias presenciales, no en una función de app [I]; privacidad y complejidad.

**F. Cameo mínimo: sale solo en hitos.**
- *Evidencia:* el spec ya limita el consejo a «después de pagar»; los compañeros siempre presentes terminan en engagement por recompensa (Finch 9 meses [NV — Chalmers](https://research.chalmers.se/en/publication/552903)); lo juguetón en exceso baja la confianza [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/).
- *Contra:* se siente menos «compañero» de lo que pidió Wilmer.

### La posición contraria: por qué una mascota podría ser mala idea en una app de deudas
1. **Confianza.** Explica 52 % de lo atractivo y lo juguetón en un tema serio la bajó (−0,3 en seguros) [V — NN/g](https://www.nngroup.com/articles/tone-voice-users/).
2. **Una cara puede sentirse juez.** Quien anticipa el juicio se esconde (~20 % se preocupa) [NV — Ivey](https://www.ivey.uwo.ca/impact/read/2023/02/fear-of-judgment-is-keeping-consumers-indebted-study-shows-peer-groups-can-help-turn-that-around/); unos ojos que «miran» el saldo pueden empujar a no abrir la app: el efecto avestruz [I].
3. **Infantilizar.** Un adulto con deuda real puede sentirse tratado como niño; en CR los personajes bancarios son para niños [NV — CRHoy](https://www.crhoy.com/nacionales/un-libro-impulsa-la-educacion-financiera-desde-la-ninez/). No hay estudio; es crítica de diseño [I].
4. **La culpa viene de las mecánicas y un compañero invita a sumarlas.** Forest, Habitica, Tamagotchi y la racha de Duolingo castigan la ausencia [V]; el tarrito lo evita si no tiene necesidades [I].
5. **Apego y recompensa.** Sobreuso y baja de autoeficacia [NV — PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12491886/); «adicción» a lo gamificado [NV — Chalmers](https://research.chalmers.se/en/publication/552903). En una app de deudas la meta es salir, no engancharse.
6. **Simpatía no es honestidad.** Cleo tiene personalidad y una sanción de 17 millones de dólares por afirmaciones engañosas [NV — FTC](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers).
7. **El apego puede volverse rechazo:** el «Duo está muerto para mí» de 2025 [V, terciaria — Wikipedia](https://en.wikipedia.org/wiki/Duolingo).
8. **Sin evidencia directa en deudas ni en CR**; todo es analogía [I], y cuesta arte, peso y pruebas cuando «la simpleza es el secreto» ([CLAUDE.md](/home/user/Homecoming/CLAUDE.md)).

*Respuesta:* el tarrito es un **objeto sin necesidades**, callado por defecto, que solo se alegra con lo bueno y no comenta lo malo. Eso desactiva 2, 4 y 5 en el diseño; 1, 3 y 8 se prueban con personas.

### Ranking (mi lectura) [I]
1. **F, con A como visión y B como piso:** tarrito de cameo (sección 4) dentro de una casa que se ve cada vez más encendida; cuando el tarrito calla, bastan las palabras.
2. **E** después de la beta, porque sí actúa sobre el estigma.
3. **C** solo como frase en el evento de calendario.
4. **D** no por ahora (evidencia mixta, complejidad).
5. Probar **B contra F** con las 5 personas: esa pregunta decide si el tarrito vale su costo.

## Tabla de imágenes guardadas

Carpeta: `/home/user/Homecoming/docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`. Son capturas de la ficha de la App Store (alojadas en `is1-ssl.mzstatic.com`), descargadas el 2026-10-07 a 600 px de ancho, JPG de 59 a 218 KB. **Solo referencia interna de investigación: no se integran ni se reutilizan en la app.** Ningún sitio negó la imagen.

| archivo | qué muestra | URL de origen (ficha · imagen) | fecha |
|---|---|---|---|
| `f2-finch-aventura.jpg` | Pájaros «de aventura, vuelven en 7:36» y 3 metas del día | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/01/f7/19/01f7194f-379f-5b81-bb5d-e05a30711938/iPhone_social_large_04.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-finch-animo.jpg` | Pájaro regando una flor, globo «Nourish what matters to you, cheep!», progreso de autocuidado | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bf/c4/59/bfc45963-b7a0-97e2-39c1-da95a3059a3c/iPhone_social_large_06.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-finch-amigos.jpg` | «Goal Buddies»: dos pájaros con pompones y «Send encouragement» | [ficha](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/79/1d/c2/791dc207-24ec-5d17-ae7f-2faafaf7bdbc/iPhone_social_large_05.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-duolingo-racha.jpg` | Duo con llama, «Keep it up! I'm off to brag about your streak», racha de 3 días | [ficha](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/37/b0/99/37b099cd-086d-b920-2ed3-0be6507353c4/V2_iOS6.5_06.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-duolingo-personajes.jpg` | Lección con un personaje y globo de diálogo | [ficha](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c2/f5/5c/c2f55ce1-38da-64cc-a7ec-af549fd053e6/V2_iOS6.5_04.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-cleo-deuda.jpg` | «End the debt spiral»: fecha sin deudas, interés evitado, «Smallest amount first» | [ficha](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/1d/f4/ca/1df4ca24-66ae-dcdc-ffd2-f865ebb606c5/ASO_CPP_JulyGTM-Consumer-AI-Owned_CRID2164.3.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-cleo-habla.jpg` | «Cleo talks back — You've been warned», chat con la burla «So is your willpower, apparently» | [ficha](https://apps.apple.com/us/app/cleo-ai-cash-advance-budget/id1447274646) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/dd/f1/a4/ddf1a497-32af-0e47-e38e-9c8deb41901e/ASO_CPP_JulyGTM-Consumer-AI-Owned_CRID2164.2.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-forest-marchita.jpg` | Bosque joven con globo «Stay focused, or I'll wither!» | [ficha](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/3a/01/d8/3a01d8d7-5aab-30eb-0063-fb946b406f88/en-1.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-forest-bosque.jpg` | Bosque isométrico crecido, resumen del año | [ficha](https://apps.apple.com/us/app/forest-focus-for-productivity/id866450515) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/97/0d/83/970d8367-8531-fd46-8249-dbc44951770d/en-3.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-habitica-mascotas.jpg` | Colección de mascotas y monturas (pixel art) | [ficha](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/61/6a/57/616a57c1-7ed4-0afe-bb9d-3726ad246d4b/101c1417-db8d-4b21-bb62-58e0896c6689_6_pets_6.5.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-habitica-salud.jpg` | Avatar con barras de salud, experiencia y maná sobre la lista de tareas diarias | [ficha](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/90/93/93/90939344-d4f8-fe62-e394-ca90c1d35af2/3ba5d260-29bd-405e-a800-12f961ab8b53_1_mockup_6.5.png/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-fortune-ciudad.jpg` | Ciudad que crece con cada gasto anotado, «Watch the City Flourish» | [ficha](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/37/44/10/374410d3-5d2a-c97f-27fa-cb71d2d012d5/iphone-6-en.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-fortune-animales.jpg` | Presupuesto con tarro al 75 % y un yeti asesor con lentes | [ficha](https://apps.apple.com/us/app/fortune-city-expense-tracker/id1172713884) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/1f/85/ed/1f85edde-628c-7c59-ee9b-a262f06fb323/iphone-5-en.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-puerquito-metas.jpg` | «Mis metas»: cerditos con lentes; «META LOGRADA» con el cerdito sobre monedas y banderita | [ficha](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/Purple113/v4/df/ed/f1/dfedf1ec-7834-8d64-0157-4a65b631f3f0/pr_source.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-puerquito-chanchito.jpg` | Pantalla de meta con el cerdito grande y «Ahorro total» | [ficha](https://apps.apple.com/pe/app/puerquito-alcanc%C3%ADa-de-ahorros/id1458428639) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/Purple113/v4/4d/e0/32/4de032ca-3f31-88d9-cb1d-908948a5c053/pr_source.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-monobank-gatos.jpg` | «11 000 000+ customers» con una multitud de gatos de distintas expresiones | [ficha](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ee/44/63/ee446366-d32f-d514-b0ef-d70ec801e861/app_store_screen_6-9_03.jpg/600x1300bb-60.jpg) | 2026-10-07 |
| `f2-monobank-gato-mercado.jpg` | Mercado con pagos a cuotas y el gato en el banner «Split everything into 10+ payments» | [ficha](https://apps.apple.com/ua/app/monobank-digital-mobile-bank/id1287005205) · [imagen](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/34/a7/b9/34a7b951-7d2b-2012-d4e5-4512c8b7e402/app_store_screen_6-9_05.jpg/600x1300bb-60.jpg) | 2026-10-07 |

## Hosts bloqueados

No rodeé ningún bloqueo. **Abrieron:** `apps.apple.com`, `is1-ssl.mzstatic.com` (abierto por Wilmer el 6 oct), `www.nber.org`, `www.nngroup.com`, `web.dev`, `developer.mozilla.org`, `webkit.org`, `www.nacion.com`, `www.elfinancierocr.com`, `ideas.repec.org`, `en.wikipedia.org`, `es.wikipedia.org`. `pubmed.ncbi.nlm.nih.gov` responde con una pared de cookies que impide leer los resúmenes; `developer.apple.com` abre pero la guía de movimiento no entrega texto (carga con JavaScript); `www.theguardian.com` fue rechazado por la propia herramienta de lectura. `nngroup.com/articles/mascots/` dio 404 (no existe; no es bloqueo).

**Bloqueados al abrir la página (error de salida de red o 403), y qué iba a buscar:**

| Host | Qué sitio es | Qué iba a buscar |
|---|---|---|
| `arxiv.org` | preprints | FocusBuddy (2609.00412); «When Gamification Spoils Your Learning» (2203.16175); patrones oscuros (1907.07032) |
| `sifted.eu` | prensa de startups europeas | Artículo sobre los comediantes que escriben a Cleo |
| `research.chalmers.se` | repositorio de la universidad Chalmers | La autoetnografía de 9 meses con mascota de autocuidado (título, método) |
| `cepr.org` | centro de investigación económica (VoxEU) | Resumen de «The Ostrich in Us» con cifras de Meniga |
| `blog.duolingo.com` | blog de Duolingo | Racha, notificaciones y cifras propias sobre Duo |
| `www.sec.gov` | EDGAR (regulador de EE. UU.) | Cartas a accionistas de Duolingo sobre usuarios activos y Duo |
| `www.deceptive.design` | catálogo de patrones engañosos | Definición y ejemplos de «confirmshaming» |
| `www.ftc.gov` | regulador de consumo de EE. UU. | Comunicado de Cleo (17 millones de dólares) |
| `www.w3.org` | estándares web | WCAG 2.2: 2.3.3 «Animation from Interactions» y 2.2.2 |
| `www.meltwater.com` | consultora de monitoreo de medios | Cifras de la campaña «Duo ha muerto» |
| `wlu.ca` | Universidad Wilfrid Laurier | Comunicado sobre estigma de la deuda y apoyo entre pares |
| `www.frontiersin.org` | revista Frontiers | Estudio de agentes pedagógicos (10.3389/fpsyg.2025.1635465) |
| `pages.stern.nyu.edu`, `www.stern.nyu.edu` | NYU Stern | PDF y resumen de Hershfield (futuro yo) |
| `pmc.ncbi.nlm.nih.gov` | texto completo de artículos biomédicos | Estigma de deuda (PMC13038143), agentes conversacionales (PMC12491886), gamificación y depresión (PMC8669581), deuda y salud mental (PMC13089121) |
| `journals.sagepub.com` | editorial SAGE (403) | Resumen del artículo de estigma de deuda en *JMR* |
| `revistas.uned.ac.cr` | revista de la UNED de Costa Rica | Estudio de la mascota «El Verdugo» (1983–2025) |
| `crhoy.com` | prensa de Costa Rica | Texto completo de Monetarium y educación financiera con personajes |
| `delfino.cr` | prensa de Costa Rica | Artículo de «pura vida» y tarjeta BP Pets |
| `www.colorado.edu`, `udspace.udel.edu` | universidades | Resumen de Silverman y Barasch (rachas rotas) |
| `www.ivey.uwo.ca` | escuela de negocios Ivey | Cifras de Moorhouse y otros (estigma y encubrimiento) |
| `tawannadillahunt.com` | página de la autora | PDF del oso polar virtual (Dillahunt) |
| `proceedings.emac-online.org` | congreso de marketing europeo | Resumen de Zehnle y Hildebrand |
| `www.kellogg.northwestern.edu` | escuela de negocios Kellogg | Gal y McShane (pagar primero la deuda chica) |
| `www.psychologytoday.com`, `www.psychologicalscience.org` | revista y asociación de psicología | Breines y Chen (autocompasión); efecto de empezar de cero |
| `faculty.wharton.upenn.edu` | profesores de Wharton | PDF de Dai, Milkman y Riis |
| `cgap.org` | grupo de inclusión financiera | Gamificación y diseño para personas de bajos ingresos |
| `www.bostonfed.org`, `www.newyorkfed.org` | Reserva Federal de Boston y Nueva York | «The Gamification Effect» y el informe D2D de juegos y capacidad financiera |
| `itunes.apple.com` | API de búsqueda de la tienda de Apple | Encontrar apps con personajes por país (CR, MX, CL) |

**Probados solo con una consulta de cabecera, sin respuesta (000) o 403; probablemente bloqueados, no abrí sus páginas** (qué buscaba): `investors.duolingo.com`, `www.duolingo.com`, `research.duolingo.com` (cartas, eficacia y ciencia de Duolingo); `medium.com`, `uxdesign.cc`, `www.smashingmagazine.com` (casos de diseño); `www.businessinsider.com`, `www.npr.org`, `www.bbc.com`, `www.wired.com`, `www.theverge.com`, `techcrunch.com`, `hbr.org` (prensa sobre Duo, Cleo y Finch); `journals.plos.org`, `www.jmir.org`, `mhealth.jmir.org`, `games.jmir.org`, `www.mdpi.com`, `www.nature.com`, `www.tandfonline.com`, `www.sciencedirect.com` (403), `dl.acm.org` (403; CHI y CSCW), `academic.oup.com` (403), `onlinelibrary.wiley.com` (403), `www.pnas.org`, `www.science.org`, `www.cambridge.org`, `www.researchgate.net`, `ssrn.com`, `osf.io`, `doi.org`, `api.crossref.org`, `openalex.org` (revistas y buscadores de artículos); `www.cfpb.gov`, `www.moneyandmentalhealth.org`, `www.stepchange.org` (deuda y salud mental); `finchcare.com`, `www.forestapp.cc`, `habitica.com`, `www.meetcleo.com` (sitios de las apps); `www.nubank.com.br`, `www.bncr.fi.cr`, `www.bn.com.cr`, `www.popular.cr` (bancos); `www.interaction-design.org`, `www.apple.com`, `www.youtube.com`, `www.tiktok.com`, `archive.org`, `web.archive.org` (diseño, video y archivo).
