# F4 · Presupuesto para personas sin educación financiera, y gratis contra PRO sin trampas

2026-10-08. Notas para la síntesis. No toqué `app/`, no abrí ningún `.xlsx`, no hice commit.

**Marcas.** [V] leí la página o el resumen oficial en la fuente. [V\*] leí el texto completo, pero en una copia no oficial. [R] solo vi el resumen del buscador (o una nota de prensa o un blog que lo cita). [I] inferencia mía. [NV] no verificado o no encontrado.

**Lo que ya estaba investigado y no repito** (solo lo cito cuando hace falta):
- `docs/investigacion/2026-09-29/presupuesto-donde-2-evidencia.md`: reglas simples en República Dominicana (Drexler), dos sobres en India (Soman y Cheema), CFPB 2017 «abrumador», ensayo de Irlanda del Norte, Carlin/Olafsson/Pagel, Levi y Benartzi, quincena, pareja.
- `docs/investigacion/2026-09-30/presupuesto-A-vs-D-investigacion.md`: efecto avestruz (Olafsson y Pagel), YNAB «Budget» → «Plan».
- `docs/investigacion/2026-09-30/simplificar/r4-progresiva-informe.md`: menos y más claro (Giné, Peters 2007, CFPB), un número con referencia (Hsee, Peters 2009), explicar en el momento, inversión por experiencia (Tetzlaff), máximo dos niveles (NN/g).
- `r1-mayores-informe.md` y `m4-lectura-informe.md`: letra, gris, cantidad de texto por pantalla, nivel de lectura.
- `r3-primer-uso-informe.md`: Zhang y Sussman 2024 (ingreso impredecible: el presupuesto ayuda, pero lo hacen menos).

**Hosts bloqueados (403 en el CONNECT del proxy):** chicagobooth.edu, oraprdnt.uqtr.uquebec.ca, research.tilburguniversity.edu, chicagopolicyreview.org, blogs.worldbank.org, ftc.gov, eur-lex.europa.eu, commission.europa.eu, digital-strategy.ec.europa.eu, europarl.europa.eu, oecd.org, one.oecd.org, oecd-ilibrary.org, openknowledge.worldbank.org, goodbudget.com, everydollar.com, monarch.com, copilot.money, pocketguard.com, cppa.ca.gov, oag.ca.gov, leginfo.legislature.ca.gov, federalregister.gov, govinfo.gov, ecfr.gov, law.cornell.edu, finrafoundation.org, files.consumerfinance.gov, econstor.eu, econpapers.repec.org, core.ac.uk, annualreviews.org, mdpi.com, arxiv.org, scholar.archive.org, pnas.org, journals.plos.org, frontiersin.org, cambridge.org, gov.uk, fca.org.uk, moneyandmentalhealth.org, meic.go.cr, consumidor.go.cr, static1.squarespace.com, irrationallabs.com, research-repository.st-andrews.ac.uk, chibe.upenn.edu, globalfintechseries.com, bwl.uni-mannheim.de, ecija.com, kpmg.com, api.semanticscholar.org, cdn.nber.org. **403 del propio sitio:** papers.ssrn.com, academic.oup.com, journals.sagepub.com, sciencedirect.com, pubsonline.informs.org, onlinelibrary.wiley.com, dl.acm.org. **sugef.fi.cr:** conexión cortada. **Abrieron:** nber.org, consumerfinance.gov, developer.apple.com, support.google.com, nngroup.com, aeaweb.org, ynab.com, ideas.repec.org, bufetedecostarica.com, bccr.fi.cr, pmc.ncbi.nlm.nih.gov. La herramienta de lectura falló por DNS en casi todo; usé `curl`. No resolví captchas ni leí `robots.txt`.

---

## 1. Contabilidad mental y sobres: ¿ayudan a gastar menos o a ahorrar?, ¿en quién?, ¿con cuántas categorías se rompe?

### Takeaway
Ponerle nombre a la plata funciona: frena el gasto dentro de una categoría y sube el ahorro, también en gente pobre y en estudios de campo en Kenia, India y Latinoamérica. Pero tiene un costo. La plata rotulada «para algo responsable» se vuelve intocable, y la gente prefiere endeudarse caro antes que usarla. Nadie midió con cuántas categorías se rompe. Lo más cercano dice «pocas metas mejor que muchas».

### Cited Findings
- **Los presupuestos por categoría frenan el gasto, a veces de más.** Tres estudios: la gente sí pone topes por categoría y lleva la cuenta. Eso puede llevar a gastar de menos en esa categoría. El efecto es mayor con compras «típicas» de la categoría. Laboratorio, EE. UU., 1996. [V, resumen] — [Heath y Soll, JCR 1996, en RePEc](https://ideas.repec.org/a/oup/jconrs/v23y1996i1p40-52.html)
  - Una tesis de maestría de 2006 en Sudáfrica, con el método de Heath y Soll, no encontró evidencia suficiente de presupuesto mental en consumidores sudafricanos. [R] — [Universidad de Pretoria](https://repository.up.ac.za/handle/2263/23665)
- **Cómo presupuesta la gente (EE. UU.).** Encuesta representativa de 3.826 adultos, más datos de 194.678 clientes de un banco australiano. Revisado por pares (JEBO 2022). [V, resumen] — [Zhang, Sussman, Wang-Ly y Lyu, en RePEc](https://ideas.repec.org/a/eee/jeborg/v204y2022icp69-88.html). Los «cinco hechos», según el buscador [R] — [copia de los autores, bloqueada](https://static1.squarespace.com/static/5a0f856fe9bfdf77b08ac0b0/t/635db5ba6939111971d3bf37/1667085755185/How-Consumers-Budget_Zhang-Sussman-WangLy-Lyu.pdf):
  - 65,6 % dice que presupuesta ahora, en papel o en la cabeza. De los que no, **42,2 % lo hizo antes y lo dejó**.
  - Los de menos ingreso presupuestan apenas un poco menos.
  - La razón principal es no gastar más de lo que entra.
  - Más del 90 % de los que presupuestan usan **categorías**.
  - **Cuántas categorías varía muchísimo** de persona a persona.
  - **Asimetría:** más del 85 % ajusta algo cuando se pasa en una categoría. Menos del 30 % hace algo cuando le sobra.
- **El presupuesto mental va con mejor manejo de la casa (Países Bajos).** En una muestra grande de la población holandesa, el presupuesto mental era común. Lo explicaban la escolaridad, tener metas de ahorro, saber de finanzas, mirar a futuro y la situación económica. Iba de la mano con tener el panorama de los gastos y de las cuentas. Es correlación, no causa. [V, resumen] — [Antonides, de Groot y van Raaij, J. of Economic Psychology 2011](https://ideas.repec.org/a/eee/joepsy/v32y2011i4p546-555.html)
- **Rotular sirve para emergencias y estorba para otras cosas (Kenia, campo).** Una caja segura sola subió el ahorro para salud, por contabilidad mental. Rotular la plata **ayudó solo cuando era para emergencias**. Rotularla para prevención **bajó** el ahorro en promedio, porque amarrar la plata salía muy caro. [V, resumen] — [Dupas y Robinson, NBER w17255](https://www.nber.org/papers/w17255)
- **Una meta mejor que varias.** Presentar una sola meta de ahorro dio más intención y más ahorro real que varias. El efecto se debilita cuando ahorrar es fácil o cuando las metas se integran en una sola. Campo con 83 hogares en la India rural (5 grupos) y laboratorio con padres canadienses de ingreso medio y profesionales de Hong Kong. Revisado por pares (JMR 2011). [R] — [Cenfri](https://cenfri.org/research-paper/the-fewer-the-better-number-of-goals-and-savings-behaviour/); [nota de prensa de Rotman](https://cd-www.rotman.utoronto.ca/Connect/MediaCentre/NewsReleases/Wanna-save--keep-it-simple); [blog del Banco Mundial, bloqueado](https://blogs.worldbank.org/en/impactevaluations/marketing-saving-fewer-goals-can-lead-to-higher-savings)
- **El lado malo de rotular: endeudarse para no tocar lo ahorrado.** Seis experimentos con una emergencia hipotética de US$1.000. Con la plata rotulada para hijos, estudio o retiro, la gente dijo que se endeudaría más que con plata sin rótulo o para vacaciones o carro. Mecanismo: sacar de ahí se siente irresponsable. Experimentos en línea, EE. UU., hipotéticos. [R] — [Chicago Policy Review, bloqueada](https://chicagopolicyreview.org/?p=11767); [Money.com](https://money.com/borrowing-from-savings/?amp=true). La cita exacta (Sussman y O'Brien, JMR 2016, «Knowing When to Spend») no la pude confirmar [NV].
- **Recordatorios que nombran el gasto suben el ahorro (Latinoamérica, campo).** Tres ensayos de campo con cuentas de ahorro nuevas en Bolivia (Ecofuturo), Perú (Banco de Ica) y Filipinas. Los recordatorios subieron el ahorro, y más cuando nombraban un gasto específico. [V, resumen] — [Karlan, McConnell, Mullainathan y Zinman, NBER w16205](https://www.nber.org/papers/w16205)
- **Metas dentro de una app suben el ahorro.** Acceso aleatorio a «poner metas» en una app de fintech. Subió el ahorro, no bajó el ahorro de afuera, y ayudó más a los que menos ahorraban. Revisado por pares (Journal of Finance 2024). [R] — [resumen académico SUFE](https://academicnewsletter.sufe.edu.cn/info/358929); [versión de trabajo, bloqueada](https://www.bwl.uni-mannheim.de/media/Lehrstuehle/bwl/Area_Finance/Finance_Area_Seminar/FSS_2022/Rossi_Paper.pdf)

### Inferences
- [I] Para Homecoming, el «sobre» con más respaldo es **el ahorro de emergencia con ese nombre**: Dupas y Robinson es el único caso de campo donde rotular ayudó, y fue justo para emergencias.
- [I] Sussman y O'Brien advierten algo concreto: si el ahorro se siente intocable, la persona puede pagar un imprevisto con tarjeta al 36 %. La app debería decir, en el momento del imprevisto, que **para eso es el ahorro** y que usarlo está bien. Sin eso, un buen rótulo puede salir caro.
- [I] «Una meta» (Soman y Zhao) choca con tener ahorro de emergencia, gastos del año y aguinaldo como tres metas separadas. Una salida es una meta visible a la vez, con las otras como partes de la misma («tu colchón»). No está probado.
- [I] La asimetría de Zhang (85 % reacciona al pasarse, menos del 30 % al sobrar) dice dónde se juega el diseño: en el **momento de pasarse** (ver la pregunta 4).
- [I] Con lo que hay, «pocas categorías» se sostiene. Un número exacto (por ejemplo, 6 en `presupuesto-donde-2-evidencia.md`) es criterio, no dato.

### Gaps
- Nadie midió con cuántas categorías se cae el uso o se pierde el control. [NV]
- No encontré estudios de contabilidad mental hechos en Costa Rica ni en Centroamérica. Lo latinoamericano es Karlan (Bolivia, Perú) y lo ya citado de México y República Dominicana. [NV]
- Heath y Soll es de laboratorio con estudiantes. La réplica sudafricana falló. Es evidencia vieja y no muy robusta.
- No vi el texto completo de Zhang ni de Sussman y O'Brien. Las cifras de los cinco hechos vienen del buscador.

---

## 2. ¿Presupuestar funciona? Qué dicen los estudios, y qué pasa con las apps y el abandono

### Takeaway
La evidencia está dividida. Presupuestar va de la mano con manejar mejor la plata, pero eso es correlación. El mejor experimento con una función de presupuesto en una app (unas 9.000 personas) no cambió el gasto: la gente miraba más, pero gastaba igual. Otro estudio dice que los topes optimistas sí bajan un poco el gasto. Lo que tiene mejor evidencia causal no es el presupuesto por categorías: son **metas**, **recordatorios** y **tener la cifra a la vista**. No hay una tasa de abandono confiable para apps de presupuesto.

### Cited Findings
- **Experimento en una fintech: presupuestar no cambió el gasto.** Algo más de 9.000 usuarios, tres grupos al azar: (1) solo ver el gasto semanal por categoría; (2) un tope semanal total; (3) total más subtopes por categoría. Sin diferencia significativa en el gasto. Los que pusieron tope **miraron más** (de una vez al mes a una cada tres semanas), pero no lo cumplieron. Pusieron topes **25 % por debajo** de lo que gastaban y siguieron igual. Hecho por Common Cents Lab con Irrational Labs (consultora), informe 2020. No es revisado por pares. [R] — [Global Fintech Series](https://globalfintechseries.com/analytics/does-budgeting-actually-help-people-save-money-a-fintech-experiment/); [The Financial Brand, 2 dic 2021](https://thefinancialbrand.com/126031/4-ways-to-help-consumers-build-savings-when-budgeting-flops/); [Irrational Labs, bloqueada](https://irrationallabs.com/blog/money-budgeting-experiment/)
- **Contradicción: los topes optimistas sí bajan el gasto.** Tres fuentes: datos de una app de finanzas del Reino Unido, un experimento de campo con una cooperativa canadiense y un diario de gastos en EE. UU. Los topes suelen ser demasiado optimistas para cumplirlos, pero igual bajan el gasto, y la baja sigue seis meses después, aunque la persona siga pasada. No vi autores ni tamaños. [R] — [repositorio de St Andrews, bloqueado](https://research-repository.st-andrews.ac.uk/handle/10023/27807)
- **Ensayo con una app de presupuesto (Toshl) en adolescentes de Viena.** De tres tratamientos (documental, investigación en la web, app), solo la app tuvo efecto: subió cuántas veces revisaban su cuenta. Los otros dos no cambiaron actitudes ni conocimientos. [R] — [Journal of Behavioral and Experimental Economics, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S2214804318301642)
- **Ensayo con 500 socios de una cooperativa de Irlanda del Norte** (ya citado el 29 de setiembre). Lo nuevo: mejoró sobre todo el conocimiento, con evidencia limitada de que llevaran mejor la cuenta de lo que entra y sale. [R] — [French, McKillop y Stewart, vía ResearchGate](https://www.researchgate.net/publication/353109750_Personal_finance_apps_and_low-income_households)
- **Abandono:** entre quienes no presupuestan, 42,2 % lo hizo antes (EE. UU.). Es lo más cercano a una tasa de abandono del presupuesto con método. [R] — [Zhang y otros 2022](https://ideas.repec.org/a/eee/jeborg/v204y2022icp69-88.html)
- **Retención de apps de finanzas (no de presupuesto):** las cifras de la industria no coinciden.
  - Airship: 17,6 % siguen a los 30 días (apps con 100.000 o más usuarios activos al mes). [R] — [eMarketer](https://www.emarketer.com/content/finance-apps-keep-users-engaged-longer-than-any-other-industry)
  - AppsFlyer, informe 2024: cerca de 4,5 %. [R] — [Business of Apps](https://businessofapps.com/?p=98027)
  - Adjust, segundo semestre de 2022: cerca de 10 % al día 30. En 2025 solo da el día 1: 12,5 %. [R] — [Adjust 2025](https://www.adjust.com/blog/finance-app-insights-2025/)
  - Ninguna separa las apps de presupuesto. Son empresas que venden medición.
- Ya citado el 29 de setiembre y no lo repito: CFPB 2017 (presupuestar se siente abrumador), Carlin, Olafsson y Pagel (Islandia: con la app bajaron los cobros por fondos insuficientes), Levi y Benartzi, y Drexler (reglas simples).
- Metas en la app (Gargano y Rossi) y recordatorios (Karlan): ver la pregunta 1.

### Inferences
- [I] El nivel simple no debería tener como meta que la gente «presupueste por categorías». Lo que tiene respaldo causal es: **una cifra a la vista**, **una meta de ahorro con nombre** y **un recordatorio el día de pago que nombra el gasto**. «Tu mes» ya hace lo primero.
- [I] El hallazgo de Common Cents (topes 25 % más bajos que el gasto real) pesa contra pedirle a la persona que **invente** un tope. Mejor que el número salga de lo que ya anotó y que la app no proponga recortes irreales.
- [I] Que 42 % haya dejado de presupuestar dice que el abandono es lo normal. El diseño tiene que funcionar para quien vuelve después de semanas sin abrir la app, sin cuentas atrasadas que pongan al día.

### Gaps
- OCDE/INFE, Banco Mundial y FINRA Foundation: bloqueados. No pude leer qué dicen sobre presupuestar y bienestar. [NV]
- CFPB, escala de bienestar financiero (2015–2017): no la leí en esta ronda. [NV]
- No hay un ensayo que compare tipos de presupuesto (50/30/20, base cero, sobres) en gente con poca educación financiera. Ya estaba anotado el 29. [NV]
- No hay tasa de abandono de apps de presupuesto con método publicado. Las de blogs («67 % en 30 días») ya se descartaron. [NV]
- Todo lo de apps es de EE. UU., Reino Unido, Austria e Islandia. Aplicabilidad a Costa Rica: media en el mecanismo, baja en las cifras.

---

## 3. Carga cognitiva y números: poca alfabetización numérica, un número o varios, porcentajes o colones, barras, anillos o texto

### Takeaway
En Costa Rica, el 43 % de los muchachos de 15 años no llega al nivel básico de competencia financiera (OCDE: 18 %). Con poca alfabetización numérica, la forma de decir el número cambia lo que la gente entiende. Los porcentajes y las proporciones se prestan a error. La evidencia sobre frecuencias e íconos está dividida. Para comparar, las barras ganan a los pasteles, y las barras apiladas son de lo peor. Lo ya investigado sigue en pie: un número con referencia.

### Cited Findings
- **Costa Rica, PISA 2022 (competencia financiera, 15 años):** 418 puntos, bajo el promedio OCDE. **43 % no llega al nivel 2**, el básico; en la OCDE, 18 %. Primera vez que el país participa. [R, ficha de la OCDE vía buscador; oecd.org bloqueado] — [OCDE, ficha de Costa Rica](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv-factsheets_34d60137-en/costa-rica_2a81b07b-en); [versión en español](https://www.oecd.org/es/publications/los-resultados-de-pisa-2022-el-volumen-iv-fichas-descriptivas_0a17d609-es/costa-rica_b514a7b2-es.html)
- **Con poca numeracia, el marco cambia el juicio.** Estudiantes con menos numeracia juzgaron mejor «74 % correcto» que «26 % incorrecto», aunque es lo mismo. Al elegir entre un frasco con 9 de 100 y otro con 1 de 10, el de 9 de 100 (peores probabilidades) lo eligió el 33 % de los de baja numeracia, contra 5 % de los de alta. Peters y otros, 2006, estudiantes de EE. UU. [R] — [presentación de Peters, Decision Research](https://www.decisionresearch.org/s/PRT-Peters.pdf)
- **Frecuencias («10 de cada 100») contra porcentajes: resultados mixtos.**
  - En 342 universitarios, la ventaja de las frecuencias apareció sobre todo en los de **alta** numeracia. [R] — [Chapman y Liu 2009, JDM](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7197DAAA5CC39185A3E4E02FD36A6FD0/S1930297500000681a.pdf/numeracy-frequency-and-bayesian-reasoning.pdf)
  - Otros autores dicen que las frecuencias ayudan a lo sumo a una quinta parte. [R] — [Pighin y otros, preimpresión](https://iris.unitn.it/bitstream/11572/156152/4/Pighin%20et%20al%2008Jan2016_bis%20preprist%20version%20Natural%20Frequencies.pdf)
  - Todo es de riesgo y probabilidad, no de plata.
- **Íconos (arreglos de figuritas):** no mejoraron las decisiones en una tarea repetida con puntos (no plata). [R] — [Price y otros 2022, JDM](https://dlab.sauder.ubc.ca/sjdm/journal/21/210615/jdm210615.html)
- **Tipo de gráfico (NN/g, 2022, guía que resume investigación):** [V] — [NN/g, «Choosing Chart Types»](https://www.nngroup.com/articles/choosing-chart-types/)
  - Las barras se entienden mucho más fácil que los pasteles: se ven bien las diferencias.
  - Las barras apiladas están entre los gráficos con más errores; recomiendan no usarlas.
  - «Los números no significan nada sin contexto»: hay que compararlos con otro número.
- **Topes irreales:** la gente se pone topes 25 % más bajos que su gasto real (Common Cents, pregunta 2). [R]
- Ya investigado (r4, 30 set) y no lo repito: menos información y más clara ayuda más a quien sabe menos (Peters 2007; Giné, México y Perú); una marca de «bueno o malo» junto al número ayuda a la baja numeracia (Peters 2009); la gente de bajos ingresos se fija en cuánto paga y cuándo, no en la tasa (CGAP).

### Inferences
- [I] **Colones antes que porcentajes.** Los porcentajes se prestan al efecto de marco y a errores de proporción en quien maneja poco los números, y el público de Homecoming es justo ese. Un «%» puede ir de apoyo, nunca solo.
- [I] **Un número grande, con una referencia corta.** Por ejemplo, «Te quedan ₡41,292 · hasta el 30». Varios números del mismo tamaño compiten (ya medido en r4).
- [I] **Si hace falta un dibujo de «parte de un todo», una barra simple** («llevás ₡X de ₡Y»), no un anillo con varios colores ni barras apiladas. Un anillo de un solo valor (progreso) es parecido a una barra; uno de seis colores es un pastel. Esto choca con «seis colores del anillo», que está en los pendientes del proyecto, y con la «dona grande» de la maqueta H.
- [I] El texto sigue mandando cuando hay que comparar contra algo: «₡12,000 más que el mes pasado» se entiende sin dibujo.

### Gaps
- No encontré ningún estudio que compare porcentajes contra montos **en presupuestos o deudas**. Todo es de salud y riesgo. [NV]
- No hay datos de numeracia de adultos en Costa Rica (no vi que el país esté en PIAAC). PISA mide a los de 15 años, no a la tester de 62. [NV]
- Ningún estudio de anillos contra barras en apps de finanzas, ni en personas mayores. [NV]
- Howard, Hardisty, Sussman y Lukas, sobre el sesgo al predecir gastos: no pude abrirlo. [NV]

---

## 4. Emoción: culpa, vergüenza, no querer mirar; cómo decir «te pasaste» sin castigar; tono

### Takeaway
Lo que aleja a la gente de su plata es la **vergüenza** (sentirse mala persona), más que la culpa (sentir que hizo algo mal). Fallar una submeta puede tumbar la meta entera. Un «colchón» planeado de antemano ayudó a seguir después de fallar. En el tono, un banco **conversacional pero serio** salió más confiable que uno formal; el humor bajó la confianza.

### Cited Findings
- **Vergüenza y no mirar.** Gladstone, Jachimowicz, Greenberg y Galinsky (OBHDP 2021): la vergüenza daña más que la culpa porque lleva a evitar la información de la plata y a desconectarse. [R] — [resumen en getoutofdebt.org](https://getoutofdebt.org/244216/debt-shame-psychology). **Las fuentes no coinciden en el tamaño:** una dice nueve estudios con 9.110 personas; otra, seis estudios con datos de banco y gemelos. No vi el original.
- **La literatura sobre vergüenza financiera es poca,** según una tesis de 2025 de la Universidad Tecnológica de Auckland. [R] — [AUT](https://openrepository.aut.ac.nz/items/576e226d-8492-4db6-b20f-3514338b35af)
- **Efecto «ya qué» (what-the-hell).** Quien cree que ya rompió la meta abandona y se suelta más. Lo que pesa es **creer** que falló, no haber fallado. Viene de dietas: Polivy, Herman y Deo 2010 (*Appetite*), con dietantes engañados sobre el tamaño de la pizza. En plata no encontré un experimento. [R] — [resumen en blog, fuente débil](https://www.spring.org.uk/?p=13881)
- **Colchón planeado («reservas de emergencia»).** Sharif y Shu, OBHDP: un estudio de campo y cuatro de laboratorio. En el de campo, más de 240 personas contaron sus pasos durante cinco semanas. Con metas que traían días de reserva, dieron **hasta 20 % más pasos** que con metas iguales sin reserva. Mecanismo: sentían más avance y más compromiso. [R] — [PDF del artículo, UCLA](https://anderson-review.ucla.edu/wp-content/uploads/2021/03/Sharif-Shu_EmergencyReserveFailure_OBHDP2019.pdf); [CHIBE, bloqueada](https://chibe.upenn.edu/publications/nudging-persistence-after-failure-through-emergency-reserves/)
  - Una réplica chica (tesis de maestría, Utrecht 2023, 8 a 11 personas por grupo, comida vegetariana) no encontró el efecto. [R] — [Utrecht](https://studenttheses.uu.nl/handle/20.500.12932/44466)
  - No es de plata, y el año del artículo no coincide entre fuentes (2019 o 2021).
- **Tono (NN/g, Moran, 2016, revisado en 2024):** [V] — [NN/g, «The Impact of Tone of Voice on Users' Brand Perception»](https://www.nngroup.com/articles/tone-voice-users/)
  - Estudio en dos partes (cualitativo y encuesta en línea), con páginas casi idénticas que solo cambiaban el tono.
  - Un banco **casual y serio** salió más amigable (+0,7 sobre 5), más confiable (+0,3) y más recomendable (+0,4) que su par formal. A ese formal lo llamaron «aburrido» e «intimidante».
  - Un seguro **chistoso e irreverente** salió más amigable, pero **menos confiable** (−0,3): «demasiado confianzudo».
  - La confianza explicó el 52 % de las ganas de recomendar; la amabilidad solo agregó 8 %.
  - En el hospital, el tono cálido y sin chistes tranquilizó.
  - Páginas de EE. UU., no apps. NN/g es consultora.
- **Asimetría al pasarse:** más del 85 % ajusta algo cuando se pasa (Zhang y otros, pregunta 1). [R]
- **YNAB** dice en su portada «Being bad at money isn't a character flaw. It's a skill gap». Cambió «Budget» por «Plan» porque, según la empresa, es «intención, no restricción». Ya verificado el 5 de octubre (`finerd/escepticos/D3-europa-intl.md`). Es una empresa explicando su decisión, sin prueba publicada.
- Ya citado el 30 de setiembre: efecto avestruz (Olafsson y Pagel; la gente mira menos cuando debe más y más cuando le cae la plata).

### Inferences
- [I] **«Te pasaste» como dato del plan, no de la persona.** Hablar de la plata («este mes la comida pasó por ₡12,000») y no de quien la gastó («te pasaste»). Es la diferencia entre culpa y vergüenza que mide Gladstone.
- [I] **Un colchón dentro del presupuesto.** Una línea de «imprevistos» o «colchón del mes» hace que pasarse sea **usar el colchón**, no fallar. Es la idea de Sharif y Shu, pasada de pasos a plata sin prueba.
- [I] **Volver a empezar en cada pago.** Si el mes salió mal, el próximo pago abre la cuenta nueva sin arrastrar el «fallo» a la vista. La evidencia del «nuevo comienzo» no la verifiqué en esta ronda.
- [I] **Nada de rojo, alarma ni chistes** en el momento de pasarse. Siguiente paso concreto: «¿Lo sacamos del colchón o del ahorro?». La app ya evita el rojo en el faltante (v7.27).
- [I] El voseo cálido de Homecoming calza con lo que NN/g encontró para bancos («casual y serio»). Los chistes en plata son riesgo.

### Gaps
- No encontré un estudio que pruebe **textos de «te pasaste»** en una app de presupuesto. [NV]
- El efecto «ya qué» con plata, medido: no lo encontré. [NV]
- No vi el original de Gladstone y otros. Las cifras no coinciden entre fuentes.
- Los estudios de tono y de vergüenza son de EE. UU. y Europa. El voseo tico y la confianza en apps en Costa Rica no están medidos. Aplicabilidad: media.

---

## 5. Revelado progresivo: de un presupuesto simple a uno detallado sin perder gente

### Takeaway
No encontré ningún caso **medido** de una app que lleve a la gente de un número a un presupuesto por categorías. Lo indirecto apunta a lo mismo: en el experimento grande, sumar subtopes por categoría no cambió nada frente a un solo total. El mercado trata «más sobres» como función avanzada o de pago. La regla de los dos niveles ya estaba investigada.

### Cited Findings
- **Total contra total más categorías: sin diferencia** en gasto (unas 9.000 personas; Common Cents, pregunta 2). [R]
- **Cuántas categorías varía muchísimo** entre personas, y más del 90 % de los que presupuestan usan alguna (Zhang y otros, pregunta 1). [R]
- **Una meta mejor que varias,** salvo que se integren (Soman y Zhao, pregunta 1). [R]
- **El mercado pone el detalle en el nivel de pago:** Goodbudget da 20 sobres gratis (10 normales y 10 anuales); el pago los vuelve ilimitados. Spendee da un presupuesto gratis; el pago, ilimitados (pregunta 6). [R]
- **Apple recomienda,** para el modelo con parte gratis, avisos de suscripción «en contexto» (por ejemplo, al llegar al límite gratis), y probarlos y medirlos. [V] — [Apple, «Auto-renewable subscriptions»](https://developer.apple.com/app-store/subscriptions/)
- Ya investigado (r4, 30 set) y no lo repito: más de dos niveles pierde gente (Nielsen 2006); lo que ayuda al que empieza estorba al que sabe (Tetzlaff 2025); «rueditas de entrenamiento» (Carroll y Carrithers 1984); menús que cambian solos confunden (Findlater y McGrenere 2004); la ayuda en el momento rinde más que la que se da antes.

### Inferences
- [I] **Escalera propuesta**, cada paso abierto por la persona y nunca solo:
  1. Todos: «Tu mes», con un número, lo básico en un solo monto, el ahorro de emergencia y los gastos del año.
  2. Quien quiera: partir lo básico en pocos grupos que la persona escoge.
  3. PRO: categorías, historial, varios meses.
- [I] **La puerta al paso siguiente aparece cuando sirve.** Por ejemplo, cuando la persona cambia lo básico varias veces: «¿Querés partirlo en comida, casa y transporte?». Nunca como pantalla de venta al entrar.
- [I] **Bajar un paso siempre se puede, sin perder datos.** Si se apaga el detalle, el total queda igual.
- [I] Que el experimento grande no haya visto ganancia con subtopes da pie a pensar que **el nivel simple no pierde nada** en conducta frente al detallado. El detalle es para quien lo quiere, no una cura.

### Gaps
- Ningún ejemplo medido de crecimiento gradual en apps de presupuesto: ni retención ni conducta. [NV]
- No sé cuánta gente pasa del nivel gratis al detallado en Goodbudget o Spendee: no publican datos. [NV]
- Esto se podría medir en la beta con un contador local, como ya se propuso para la pestaña D.

---

## 6. Gratis o de pago: qué va detrás del pago, qué es engañoso, qué cambia en Costa Rica

### Takeaway
Lo que las apps cobran casi siempre es **automatización** (conexión al banco), **más de lo mismo** (sobres, cuentas, aparatos, años de historial), **compartir** y **ayuda humana**. Las grandes (YNAB, Monarch) no tienen parte gratis. Las reglas de Apple, Google, EE. UU., California, la UE y la ley nueva de Costa Rica coinciden en lo mismo:
- precio claro, y lo que se cobra es lo más visible;
- nada marcado de antemano;
- el botón de cerrar se ve;
- dejar el pago es tan fácil como entrar;
- ninguna opción con más peso visual que la otra.

**En Costa Rica**, la Ley 10946 prohíbe los patrones oscuros. Se publicó en junio de 2026 y rige 12 meses después. Es para el abogado.

### Cited Findings
**Qué cobran las apps** (casi todo [R], de páginas de comparación con afiliados, ago–set 2026; los sitios oficiales están bloqueados salvo YNAB):
- **YNAB:** sin parte gratis. US$14,99 al mes o US$109 al año. Prueba de 34 días sin tarjeta. [V] — [ynab.com/pricing](https://www.ynab.com/pricing). Estudiantes: un año gratis [R] — [CostBench](https://costbench.com/software/personal-finance/ynab/free-plan/).
- **Goodbudget:** [R] — [ayuda de Goodbudget, vía buscador](https://goodbudget.com/help/billing/subscribe-to-goodbudget/); [CostBench](https://costbench.com/software/personal-finance/goodbudget/free-plan/)
  - Gratis: 10 sobres normales y 10 anuales, 1 cuenta, 2 aparatos, 1 año de historial.
  - Premium (US$10 al mes o US$80 al año): todo ilimitado, 5 aparatos, 7 años, conexión a bancos de EE. UU. y soporte por correo.
- **EveryDollar (Ramsey):** [R] — [Finny](https://getfinny.app/blog/everydollar-pricing-2026); [CostBench](https://costbench.com/software/personal-finance/everydollar/free-plan/)
  - Gratis: presupuesto base cero a mano, categorías, fechas de pago y fondos para gastos futuros.
  - Premium (US$17,99 al mes o US$79,99 al año; 14 días de prueba): conexión al banco, plan por quincena, «Margin Finder» y asesoría.
- **Monarch:** sin parte gratis. 7 días de prueba; unos US$99,99 al año. [R] — [CostBench](https://costbench.com/software/personal-finance/monarch-money/free-plan/)
- **Spendee:** gratis, 1 presupuesto y 1 billetera. Plus: ilimitados y compartidos. Premium: conexión al banco y categorías automáticas. [R] — [Frugal for Less](https://www.frugalforless.com/spendee-review/)
- **Wallet (BudgetBakers):** gratis a mano, hasta 3 cuentas. Pago: automatización y más cuentas. [R] — [Finder UK](https://www.finder.com/uk/wallet-budgetbakers-review)
- **PocketGuard:** las fuentes no coinciden en si todavía hay parte gratis. [R] — [Finny](https://getfinny.app/blog/pocketguard-pricing-2026); [FrontDesk Review](https://frontdeskreview.com/software/budgeting-apps/pocketguard/)
- **Cleo:** gratis, chat y presupuesto básico. Pago: adelantos de efectivo, crédito y ahorro con interés. [R] — [FinCompareLab](https://www.fincomparelab.com/?p=909). Es un caso de pago que vende crédito: lo contrario de Homecoming.
- **Costa Rica, ya visto el 5 de octubre:** en las reseñas de finerd piden un «paywall menos agresivo», con una parte gratis básica y otra de pago avanzada (`finerd/A1-finerd-hechos.md`).

**Reglas de las tiendas:**
- **Apple, App Review Guidelines** (actualizadas el 8 de junio de 2026): [V] — [Apple](https://developer.apple.com/app-store/review/guidelines/)
  - 3.1.2(a): la suscripción tiene que dar valor continuo y durar al menos 7 días.
  - Al pasar a suscripción, no se quita a los usuarios lo que ya pagaron.
  - Quien intente engañar para que se suscriban, o haga «bait-and-switch», sale de la tienda.
  - 3.1.2(c): antes de pedir la suscripción, decir claro qué recibe la persona por el precio.
- **Apple, página de suscripciones:** [V] — [Apple](https://developer.apple.com/app-store/subscriptions/)
  - La pantalla de suscribirse lleva nombre, duración, qué incluye y el precio completo de renovación, «claro y prominente».
  - **El monto que se cobra es el elemento de precio más prominente**; el «equivale a X al mes» va más chico.
  - Las pruebas gratis dicen cuánto duran y cuánto se cobra después.
  - Recomienda dejar usar la app gratis y suscribirse «si quieren».
- **Google Play, política de suscripciones:** [V] — [Google Play Console Help](https://support.google.com/googleplay/android-developer/answer/9900533?hl=en)
  - Prohíbe experiencias de compra engañosas o manipuladoras.
  - Cuenta como violación:
    - suscripciones anuales mostradas sobre todo como precio mensual;
    - no avisar que se renueva sola;
    - no dejar claro que se puede usar sin suscribirse;
    - botón de cerrar que falta o no se ve;
    - ofertas que destacan «gratis» y esconden el cobro;
    - no explicar cómo cancelar la prueba.
  - Exige, en la cuenta, un enlace fácil para cancelar.

**Patrones oscuros, evidencia:**
- **Luguri y Strahilevitz** (*Journal of Legal Analysis* 2021): 1.963 adultos de EE. UU., con muestra ponderada por censo, en un plan de protección de identidad. [R]
  - Se quedaron suscritos el 11,3 % sin trampas, el 25,8 % con trampas suaves («Aceptar (recomendado)» contra «Otras opciones») y el 41,9 % con agresivas (pantallas de más y un reloj de 10 segundos).
  - Las suaves **no enojaron** a la gente.
  - Las personas **con menos escolaridad** cayeron más en las suaves.
  - Fuentes: [Public Citizen](https://clpblog.citizen.org/luguri-strahilevitz-paper-on-how-online-companies-manipulate-consumers-using-dark-patterns-and-udap/); [UChicago Law](https://www.law.uchicago.edu/news/dark-patterns-can-consumers-break-out); los porcentajes vienen de [un artículo de arXiv que los cita](https://arxiv.org/pdf/2303.03888), no del original.

**EE. UU. y California:**
- **FTC:** [R] — [Barnes & Thornburg](https://btlaw.com/en/insights/alerts/2025/eighth-circuit-vacates-ftcs-click-to-cancel-rule-days-before-enforcement); [Covington, marzo 2026](https://www.cov.com/en/news-and-insights/insights/2026/03/ftc-launches-new-rulemaking-on-the-negative-option-rule)
  - El Octavo Circuito anuló la regla «click-to-cancel» el 8 de julio de 2025, por procedimiento.
  - Sigue ROSCA: términos claros antes de cobrar, consentimiento expreso y una forma simple de parar los cobros.
  - El 11 de marzo de 2026 la FTC reabrió el proceso de la regla (comentarios hasta el 13 de abril de 2026).
- **California, AB 2863** (ley de renovación automática, para contratos desde el 1 de julio de 2025): [R] — [Davis Wright Tremaine](https://dwt.com/insights/2024/10/ab-2863-updates-california-automatic-renewal-law)
  - Cancelar por el mismo medio por el que se entró.
  - Aviso anual con los términos.
  - Consentimiento expreso, también al pasar de gratis a pagado.
  - Reglas para las ofertas que se hacen al intentar cancelar.
- **California, CCPA §7004 y aviso de la CPPA (2024):** [R] — [aviso de la CPPA, bloqueado](https://www.cppa.ca.gov/pdf/enfadvisory202402.pdf); [Hunton](https://hunton.com/privacy-and-information-security-law/cppa-issues-enforcement-advisory-regarding-dark-patterns)
  - «Simetría en la elección»: el camino que protege más no puede ser más largo ni más difícil.
  - «Los patrones oscuros son de efecto, no de intención.»
  - Es de privacidad, no de suscripciones.

**Unión Europea:**
- **DSA, art. 25:** prohíbe que las plataformas diseñen interfaces que engañen o manipulen, o que distorsionen la decisión libre e informada. [R] — [Presencis](https://presencis.com/regulations/dsa/article-25/)
- **Ley de Equidad Digital (Digital Fairness Act):** propuesta esperada para el cuarto trimestre de 2026. No encontré que ya esté publicada. Cubriría patrones oscuros y suscripciones difíciles de cancelar. [R] — [PrivacyLaws](https://www.privacylaws.com/news/eu-proposal-on-digital-fairness-act-expected-by-the-end-of-2026/); [Lewis Silkin](https://www.lewissilkin.com/insights/2025/07/18/european-commission-consults-on-digital-fairness-act-102ku4t)

**Costa Rica (solo para marcarlo al abogado; no es consejo legal):**
- **Ley 10946, «Gobernanza de los Servicios Digitales y el Comercio Electrónico».** Leí el texto completo en la transcripción de Bufete de Costa Rica, no en el SCIJ ni en La Gaceta. [V\*] — [PDF de Bufete de Costa Rica](https://bufetedecostarica.com/wp-content/uploads/2026/07/gobernanza-de-los-servicios-digitales-y-el-comercio-electronico_10946.pdf)
  - **Art. 4 ee):** define «patrones oscuros comerciales»: prácticas que alteran la decisión del consumidor por la forma en que se presentan las opciones, y que pueden «dirigir, engañar, coaccionar o manipular».
  - **Art. 16 (Información sobre el precio):** en un contrato con suscripción, el precio incluye todos los costos del período de cobro, con desglose.
  - **Art. 17:**
    - prohíbe los patrones oscuros, «incluyendo en el diseño de las interfaces»;
    - prohíbe **preseleccionar** cualquier prestación (cuenta como «engaño en la suscripción»);
    - exige informar el costo, la frecuencia y todo lo decisivo;
    - prohíbe la suscripción o el cobro automático sin consentimiento, que tiene que ser «expreso y en un medio constatable».
  - **Art. 18:** la persona sabe de antemano cuándo confirma y qué pasos faltan.
  - **Art. 39** (dirigido a «proveedores de servicios intermediarios»), prohíbe:
    - dar más protagonismo visual a una de las opciones de consentimiento;
    - que terminar un servicio sea bastante más engorroso que suscribirse.
  - **Publicidad dirigida a menores o «consumidores vulnerables»:** especial cuidado con quien «podría no tener la facultad de comprender la información». Puede tocar al público de Homecoming.
  - **Transitorio:** rige 12 meses después de publicada, y el Poder Ejecutivo la reglamenta en ese plazo.
  - Fechas, según el buscador [R]: aprobada en segundo debate el 16 de abril de 2026; publicada en La Gaceta el **24 de junio de 2026**; o sea, rige desde el **24 de junio de 2027**, aproximadamente. Fuentes: [Bufete de Costa Rica](https://bufetedecostarica.com/gobernanza-de-los-servicios-digitales-y-el-comercio-electronico-en-costa-rica-10946/); [Ecija, bloqueada](https://www.ecija.com/actualidad-insights/nueva-ley-de-comercio-electronico-en-costa-rica-guia-para-adaptar-su-negocio-en-los-12-meses-que-tiene-de-plazo)
- **Ley 7472 y su reglamento (Decreto 37899-MEIC):** el derecho de retracto (8 días) está en disputa. Un análisis de 2024 dice que solo aplica a ventas fuera del local; otro dice que el reglamento lo aplica al comercio electrónico. [R] — [World Law Group](https://www.theworldlawgroup.com/membership/news/news-application-of-the-right-of-withdrawal-in-costa-rica-convenience-and-comparative-analysis-with-spanish-legislation); [Mondaq](https://www.mondaq.com/consumer-law/670732/new-e-commerce-regulation-in-costa-rica)
- La Ley 10946 nombra también la **Ley 8968** (datos personales). [V\*]

### Inferences
- [I] **Qué podría ir en PRO sin traicionar al nivel simple**, siguiendo al mercado y sin conectar el banco (que Homecoming no quiere):
  - categorías finas y varios meses;
  - historial largo y reportes;
  - presupuesto en pareja con partes por persona;
  - plantillas por tipo de ingreso;
  - exportar en formatos avanzados.
- [I] **Lo que no debería cobrarse nunca:**
  - el número de «Tu mes»;
  - el ahorro de emergencia;
  - el plan de deudas;
  - **sacar los datos propios** (CSV y respaldo);
  - nada que hoy ya sea gratis. Es la regla de Apple de no quitar lo pagado, llevada a lo gratis, y es lo que más cuida la confianza.
- [I] **Mostrar el PRO de forma ética:**
  - un lugar aparte (como hoy `presupuesto.html`), nunca un candado sobre lo que ya funciona;
  - el aviso sale en contexto (al pedir más detalle) y una sola vez por acción, nunca en el momento de «te pasaste» ni con deudas en rojo;
  - «Ahora no» del mismo tamaño y peso que «Ver PRO» (art. 39 de la ley tica, simetría de California);
  - nada marcado de antemano, ni el plan anual (art. 17);
  - el precio que se cobra, en colones, es lo más grande (Apple), y el anual nunca se muestra solo como mensual (Google);
  - sin relojes ni «oferta termina hoy» (el brazo agresivo de Luguri);
  - cancelar desde la misma app, en los mismos pasos que suscribirse.
- [I] **Peso extra para Homecoming:** el público tiene poca escolaridad financiera, y eso es justo lo que Luguri encontró más vulnerable a las trampas suaves. Una trampa «suave» que en otra app no se nota, aquí pega más.
- [I] Si la venta va por Apple o Google, sus reglas ya cubren gran parte de la ley tica. Si va por fuera (web), Homecoming carga con todo.

### Gaps
- No pude leer en sitios oficiales: FTC, CPPA, EUR-Lex (DSA y la directiva de 2023 sobre el botón para desistir de servicios financieros a distancia), MEIC ni el SCIJ. [NV]
- **Preguntas para el abogado** [NV, solo marcadas]:
  - ¿La Ley 10946 alcanza a una app que no vende por web sino por las tiendas de Apple o Google?
  - ¿Homecoming es «prestador de servicios intermediarios» (art. 39) o solo «comerciante»?
  - ¿Qué dirá el reglamento (pendiente hasta junio de 2027)?
  - ¿Aplica el retracto de la Ley 7472 a una suscripción digital?
  - ¿Cobrar en colones o en dólares, y con qué IVA? (No verifiqué si el IVA a servicios digitales aplica aquí.)
  - ¿El respaldo cifrado en un servidor fuera del país cae en la Ley 8968?
  - ¿Una app que no presta ni asesora inversiones queda fuera de SUGEF? No lo verifiqué.
  - ¿Cuenta el público de Homecoming como «consumidores vulnerables»?
- No encontré estudios sobre cómo sentir el «PRO» cambia la confianza en el nivel gratis de una app de finanzas. [NV]
- Las cifras de precios vienen de sitios de comparación con afiliados. Solo YNAB lo vi en su página.
