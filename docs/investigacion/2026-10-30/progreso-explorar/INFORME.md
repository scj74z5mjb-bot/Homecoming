# Progreso: qué más poner y cómo equilibrar las pestañas (30 oct 2026)

Pedido de Wil, 30 oct 01:10:47Z (P051): research de funciones que acompañen el progreso, medir la carga de Hoy, Tu plata y Progreso, y formas dinámicas de mostrar las deudas («una burbuja grandota… la que ya esté más cerca de irse, y luego la de segundo y de tercero»). **Es exploratorio: no se construye nada sin su sí.**

Ya decidido (página «Progreso: 4 preguntas», respuestas guardadas 01:08Z): 1A «la próxima» grande y las demás chicas; 2A la fecha; 3A «Este mes bajaste {n} h»; 4A dentro del rediseño grande. Esto no lo repite: lo usa de base.

Lectura de «quitar los stickers y dejar solo el tarrito»: habla de Progreso (el tarrito y la tira de stickers viven ahí). Se libera espacio en Progreso y se trae algo de Tu plata. Si Wil quiso decir otra cosa, lo corrige.

Fotos: `/mnt/project-files/diseno/progreso-30oct/fotos/` (jpg). Maquetas inyectadas sobre la app real de `beta-prueba` (v7.80.2) a 440 × 956, de día y de noche, con los datos de ejemplo. Textos sin aprobar. No comprobado en iPhone.

## 1. Cuánto pesa cada pestaña hoy (v7.80.2, datos de ejemplo, 440 px)
Medido con `medir.py` y `medir2.py` (alto de la página entre 956 px de pantalla; palabras, cifras y toques visibles en `#view`).

| Pestaña | Pantallas | Palabras | Cifras | Toques | Cajitas |
|---|---|---|---|---|---|
| Hoy | 1.28 | 71 | 6 | 8 | 4 |
| Deudas | 2.13 | 149 | 17 | 13 | 0 |
| Tu plata, sin PRO | 2.36 | 115 | 21 | 17 | 5 |
| Tu plata, PRO con 5 grupos | **3.24** | 175 | **34** | 25 | 11 |
| Progreso | 1.65 | 210 | 16 | 34 | 0 |

- Wil tiene razón: Tu plata es la más cargada. Con el PRO prendido pasa de 3 pantallas y muestra 34 cifras.
- Hoy es la más liviana y así debe quedar: es la que se abre todos los días.
- Progreso tiene muchas palabras y toques, pero casi todos son de la tira de 26 stickers. Lo que dice de las deudas es poco: el tarrito y el historial.

## 2. Equilibrio propuesto
**Regla:** en Tu plata va lo que se **hace** con la plata (anotar, apartar, gastar). En Progreso va lo que se **ve avanzar**. Hoy no crece: cambia una cajita por otra.

| Pieza | Hoy está en | Va a | Por qué |
|---|---|---|---|
| Barra 1-2-3 meses y «Siguiente paso» del ahorro | Tu plata | Progreso | Es avance, no acción. En Tu plata quedan el saldo y «Agregué / Usé». |
| «Entradas y salidas» del ahorro | Tu plata | Progreso, junto al historial de pagos | Es historia, como el historial de pagos. |
| Las 3 filas de gastos del año | Tu plata | Se quedan en Tu plata, detrás de «Ver los 3 gastos del año ›» | Se miran pocas veces al año. |
| Tira de 26 stickers | Progreso | Una fila «Tus logros · 8 de 26 ›» que abre el álbum | Libera ~250 px sin borrar los stickers aprobados. |
| Cajita «Cuánto del camino llevás 3 %» | Hoy | Se cambia por «La próxima en irse · feb. 2027» | El 3 % ya está en el tarrito, y el 3 % desanima (Fable, 29 oct). Hoy queda con 4 cajitas. |

Medido después del cambio (`equi.py`, sin PRO):
- Tu plata: 2,260 px → **1,804 px** (2.36 → 1.89 pantallas). Con el PRO serían unas 2.76 pantallas (estimado: restando los mismos 456 px; no medido).
- Progreso: 1,579 px → **2,179 px** (1.65 → 2.28). Crece, pero cada pieza contesta «¿cómo voy?».
- Hoy: 1,225 px, igual.

Fotos: `eq-tuplata-ahora`, `eq-tuplata`, `eq-progreso-ahora`, `eq-progreso`, `eq-hoy` (día y noche).

## 3. Research: qué más sirve en Progreso
Criterio: que conteste «¿cuál se va primero?», «¿cuándo?» o «¿cómo voy?» (las tres preguntas de Wil, 29 oct 00:59:48Z), que sirva a alguien sin educación financiera y que no castigue.

| # | Función | Ejemplo | Evidencia | Cuesta | Cuándo |
|---|---|---|---|---|---|
| 1 | **«Ya se fueron X de N»** y un sello «Pagada» en la deuda que se fue | «Ya se fueron 1 de 3» | Gal y McShane 2012: en ~6,000 clientes de una firma de arreglo de deudas, la fracción de **cuentas cerradas** predijo mejor terminar el programa que la fracción de plata pagada. Amar y otros 2011 explican por qué cerrar una cuenta se siente como alivio. | código | Con la forma que se elija. Mostrar el contador solo desde la primera que se va (en 0 no dice nada bueno). |
| 2 | **Lo que llevás de la próxima** | «Llevás 27 % de esta deuda» | Kettle y otros 2016: la gente juzga su avance por la deuda que más bajó **en proporción**; concentrar el pago en una cuenta aumentó la motivación (un estudio de campo y tres experimentos). | código; hay que confirmar que la app guarda el saldo inicial de cada deuda | Con la forma |
| 3 | «Este mes bajaste {n} h» | — | Ya aprobado (3A). | cuenta pequeña | Ya decidido |
| 4 | **Avance del ahorro de emergencia** | Barra 1-2-3 meses y «faltan ₡600,000» | Mismo principio de metas cercanas (Kivetz y otros 2006). | código, se mueve lo que ya existe | Con el equilibrio |
| 5 | **Qué hizo tu último pago** | «De ₡140,000, ₡117,864 bajaron tu deuda y ₡22,136 fueron intereses» (pago de la Tarjeta BAC del 5 de setiembre, datos de ejemplo) | Amar y otros 2011: mirar los intereses pagados ayudó a pagar mejor. La app ya guarda el interés de cada pago. | código | Después de la beta. Puede desanimar: probarlo con personas. |
| 6 | «Tu fecha se adelantó 2 meses» | — | Undebt.it lo usa («la fecha se acerca cada mes»). No encontré estudio independiente. | cuenta y un dato guardado | Después de la beta (ya lo dijo el borrador de App) |
| 7 | Intereses que te ahorrás contra pagar solo mínimos | — | Débil: en EE. UU., el aviso obligatorio de cuánto se ahorra pagando en 36 meses llevó a menos de 1 % de las cuentas a cambiar su pago (Agarwal y otros 2015). | cuenta grande | No antes de la beta; quizá nunca |

**No recomiendo:** comparar con otras personas; rachas que se rompen (spec §9); gráficos con ejes; burbujas del tamaño de la deuda (ver B).

Contexto de Costa Rica (notas de prensa sobre encuestas oficiales; no leí los informes originales): casi la mitad de los hogares tiene deudas y 1 de cada 4 dedica más del 30 % de su ingreso a cuotas (INEC, Encuesta Financiera de Hogares 2022); 69 % no lleva registro de ingresos y gastos (Sugef). Eso apoya mostrar avance simple y concreto, no tablas.

## 4. Cuatro formas de mostrar las deudas en Progreso
Tres estados por forma: hoy, cuando se va la Tarjeta BAC (números de ilustración) y con 5 deudas (solo de día).

**A · Filas (lo aprobado, 1A).** La próxima grande, las demás en filas con su mes.
- A favor: la más simple; aguanta 5 deudas sin crecer mucho; ya aprobada.
- En contra: son filas, no cajitas (la regla de Wil del 20 oct pide cajitas).

**B · Burbujas (tu idea).** Un círculo grande para la próxima, círculos más chicos para la 2.ª y la 3.ª. El anillo es lo que llevás de cada una. El tamaño va por **orden**, no por monto.
- A favor: es la más llamativa; el cambio cuando se va una deuda se puede animar (la grande se va y la siguiente crece).
- En contra (fuerte): la gente lee un círculo grande como «debo más». En el ejemplo, la Tarjeta BAC es la deuda más chica y sale como el círculo más grande. Comparar áreas de círculos es de las lecturas menos exactas (Cleveland y McGill 1984).
- En contra: con 5 deudas, los círculos 4 y 5 quedan sin nombre («4.ª», «5.ª») y hay que repetirlos en filas.

**C · El camino a casa.** Una línea de arriba abajo: «Hoy, vas aquí», cada deuda en su mes y al final «Sin deudas · llegaste a casa».
- A favor: es la metáfora de la app (Homecoming, «horas a casa»); muestra el orden y el tiempo a la vez.
- En contra: crece mucho con 5 deudas; deja ver lo largo que es el camino («después, unos 2 años», «3 años y medio»), y eso puede desanimar.

**D · Cajitas (recomendada).** Lo mismo que la 1A, en cajitas: la próxima en una cajita ancha con su mes y su barra, las demás en cajitas chicas con su mes, y «Ya se fueron X de N». La que se fue queda con un sello «PAGADA ✓».
- A favor: cumple la regla de cajitas; usa las funciones 1 y 2 del research; el sello hace visible cada deuda que se va.
- En contra: con 5 deudas crece (4 cajitas chicas). Arreglo: mostrar 2 y «Ver las 5 ›».

Crítica de diseño (skill design-critique), lo más importante:
- 🔴 B: el tamaño engaña. Sin arreglo posible mientras haya círculos de tamaños distintos.
- 🟡 D y C: el contador «Ya se fueron 0 de 3» en cero no motiva. Mostrarlo desde la primera.
- 🟡 Todas: «Llevás 27 % de esta deuda» junto al «3 %» del tarrito puede confundir. El rótulo «de esta deuda» es obligatorio.
- 🟢 Contraste: el gris de las notas sobre la tarjeta pasa (≈ 6.5:1 de día, no medido de noche).

## 5. Recomendación
1. Forma **D** para «En qué orden se van». Es la 1A que ya elegiste, en cajitas, más el contador y el sello.
2. **Equilibrio:** pasar a Progreso el avance del ahorro, dejar los stickers detrás de una fila «Tus logros», achicar gastos del año en Tu plata y cambiar en Hoy el «3 %» por «La próxima en irse».
3. Lo nuevo del research (5, 6 y 7) **después de la beta**. Antes de la beta solo cambia la forma de lo ya aprobado y se mueven piezas que ya existen. Eso no agrega cuentas nuevas.
4. Las burbujas, como animación del momento en que se va una deuda, no como forma fija.

## 6. Lo que no sé
- Qué viene a ver la gente a Progreso. Lo dice la prueba con 5 personas.
- Si la app guarda el saldo inicial de cada deuda (para «Llevás 27 %»). Los 27 %, 2 % y 1 % los calculé con los pagos de ejemplo.
- Las alturas con PRO después del cambio, y todo a 320 y 360 px.
- Los estudios son de EE. UU. y Canadá, con clientes de deudas o tareas de laboratorio. Ninguno es de Costa Rica.

## Fuentes
- Kettle, Trudel, Blanchard y Häubl (2016), *Journal of Consumer Research* 43(3): https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html · resumen del gobierno de Canadá: https://www.canada.ca/en/financial-consumer-agency/programs/research/post-symposium-research-report-financial-well-being-canadians/debt-repayment-strategies.html
- Gal y McShane (2012), *Journal of Marketing Research* 49: https://www.kellogg.northwestern.edu/academics-research/research/detail/2012/can-fighting-small-battles-help-win-the-war-evidence
- Amar, Ariely, Ayal, Cryder y Rick (2011), *Journal of Marketing Research* 48: https://www.russellsage.org/sites/default/files/u137/jmr-E-s038-s050-online-cx.pdf
- Brown y Lahey (2015), *Journal of Marketing Research* 52(6) (versión NBER): https://www.nber.org/system/files/working_papers/w20125/w20125.pdf
- Kivetz, Urminsky y Zheng (2006), *Journal of Marketing Research* 43: https://business.columbia.edu/faculty/research/goal-gradient-hypothesis-resurrected-purchase-acceleration-illusionary-goal
- Agarwal, Chomsisengphet, Mahoney y Stroebel (2015), *QJE* (NBER w19484): https://www.nber.org/papers/w19484
- Cleveland y McGill (1984), *JASA* 79 (resumen de curso, no leí el artículo): https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html
- Undebt.it, página del producto (fuente comercial): https://undebt.it/how-undebt.it-works.php
- Costa Rica, prensa sobre INEC y Sugef: https://crhoy.com/nacionales/496-de-los-hogares-estan-endeudados-segun-inec/ · https://crhoy.com/economia/encuesta-55-de-ticos-no-pudo-ahorrar-en-ultimos-12-meses/
