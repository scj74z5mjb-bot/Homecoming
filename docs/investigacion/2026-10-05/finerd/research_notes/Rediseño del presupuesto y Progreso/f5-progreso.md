# F5 · Progreso: cómo muestran el avance las apps top, y cómo aplicarlo a «Progreso B»

Frente chico, 8 oct 2026. Parte de lo decidido: spec 6l F4 («Progreso B, corto a la vista»), la corrección 4 de 6l (la tira de los 26 stickers se desliza de lado: primero los ganados, después los que siguen, al final las sorpresas sin ganar) y LENGUAJE 2, 8, 11, 16 y 23 (cajitas, minúsculas, flechitas a 347, arte chico en hojas, barras de 18 px). El tarrito como compañero ya está en `bienvenida-arte/F2-tarrito.md` y `F6-personaje.md`; acá no se repite.

**Marcas.** [V] = lo vi en la fuente primaria (ficha de la tienda leída con la API pública de Apple el 8 oct 2026, captura mirada, página del autor o resumen oficial del artículo). [V\*] = visto, pero en una captura de mercadeo que puede no ser la pantalla real de hoy, o en una fuente secundaria seria. [R] = solo el resumen del buscador; no abrí la página. [I] = inferencia mía. [NV] = no verificado.

**Hosts bloqueados (un solo bloque).** `help.monarch.com`, `blog.duolingo.com`, `tecnoblog.net` y `business.columbia.edu`: el proxy rechazó la conexión (CONNECT 403), tanto con la herramienta de lectura como con `curl`. La herramienta de lectura no resolvía `undebt.it`, `support.apple.com` ni `ideas.repec.org`; con `curl` sí abrieron. `itunes.apple.com` cortó una vez por exceso de pedidos; repetí después de una pausa. `is1-ssl.mzstatic.com` cortó la conexión en algunas capturas; las que faltan no se usan. No leí `robots.txt`, no resolví captchas y no rodeé el proxy.

**Imágenes** (solo referencia interna; capturas de mercadeo de la App Store de EE. UU., bajadas el 8 oct 2026; carpeta `docs/investigacion/2026-10-08/presupuesto-rediseno/imagenes/`):

| Archivo | Qué muestra | Autor | URL de la ficha | Fecha de la versión |
|---|---|---|---|---|
| `f5-dpp-cuenta-regresiva.jpg` | Inicio: arriba la tarjeta «Debt-free countdown» con mes y año y «3 años 4 meses» en grande, con un sol dibujado; debajo, un anillo con el porcentaje pagado, lo pagado en verde y el saldo en rojo | OxbowSoft LLC | https://apps.apple.com/us/app/id1009323715 | v2.3.4, 26 set 2026 |
| `f5-dpp-anillo-y-linea.jpg` | «Payoff progress» (anillo, 14,9 % pagado) y una línea de tiempo del saldo por categoría | OxbowSoft LLC | igual | igual |
| `f5-dpp-pasos-con-trofeo.jpg` | Plan por pasos («Step 1… completes on…», «8 to go») y cada deuda que se termina como fila morada con trofeo y fecha | OxbowSoft LLC | igual | igual |
| `f5-monarch-meta.jpg` | Una meta con foto arriba, monto, «50 % of $6,000», etiqueta «At risk», barra; cuatro cajitas 2 × 2 (ahorrado, falta, gastado, disponible); línea de tiempo en escalones con proyección | Monarch Money, Inc. | https://apps.apple.com/us/app/id1459319842 | v2.0.120, 5 oct 2026 |
| `f5-qapital-meta.jpg` | Meta con foto de fondo («That next trip»), disponible en grande, «70 % of $3,000», barra, «Projected to reach $3,000 · about 6 months» | Qapital, LLC | https://apps.apple.com/us/app/id969977669 | v5.53.1, 7 oct 2026 |
| `f5-ynab-meta-cumplida.jpg` | Meta cumplida: ✓ verde grande y una pastilla «You've met your target!», debajo «Fill up to $5,000 by Sep 25 2025» | You Need A Budget LLC | https://apps.apple.com/us/app/id1010865877 | v26.38, 7 oct 2026 |
| `f5-finch-racha.jpg` | «30 day streak» en grande, un globo del pájaro y una tira de la semana con ✓; un día lleva otro ícono en vez de ✓ (parece un martillo, [I]) | Finch Care PBC | https://apps.apple.com/us/app/id1528595748 | v3.73.221, 6 oct 2026 |
| `f5-finch-progreso-por-area.jpg` | «My Self-Care Progress»: una fila por área con un mini gráfico de puntos y barras, sin números | Finch Care PBC | igual | igual |
| `f5-streaks-estadisticas.jpg` (baja resolución) | Mejor racha, porcentaje de días cumplidos y total de veces, con gráficos | Crunchy Bagel Pty Ltd | https://apps.apple.com/us/app/id963034692 | v11.4.2, 27 set 2026 |
| `f5-copilot-anillo.jpg` | Recurrentes del mes: anillo con «$40 left to pay» y «$2,718 paid so far», y cajitas por cobro con ✓ en la esquina | Copilot Money, Inc. | https://apps.apple.com/us/app/id1447330651 | v8.5.0, 8 oct 2026 |

## 1. Apps de deudas: ¿cómo muestran el avance? ¿Qué número va grande? ¿Barra, anillo, línea de tiempo o fecha de libertad?

### Takeaway
Las apps de deudas ponen en grande **la fecha de libertad**, como mes y año o como cuenta regresiva, y la acompañan con **un porcentaje pagado en anillo o barra** y una línea de tiempo del saldo que baja. Las apps de presupuesto (Monarch, YNAB, Rocket Money) tratan la deuda como una meta más o como una línea del patrimonio. Ninguna usa horas de trabajo [I: no lo vi en ninguna ficha].

### Cited Findings
- **Debt Payoff Planner (OxbowSoft), 4,73 estrellas con 7 349 calificaciones.** La ficha dice que la fecha de libertad sale del saldo, la tasa y el mínimo. Agrega que el gráfico compara dos escenarios, pagar solo el mínimo o pagar más, y que se anota un pago con monto y fecha [V] — [App Store, Debt Payoff Planner](https://apps.apple.com/us/app/id1009323715).
- En sus capturas, el inicio abre con la tarjeta «Debt-free countdown»: el mes y año, «3 years 4 months» en grande y un dibujo de sol. Debajo va «Payoff progress», un anillo con «14.9 % paid», lo pagado en verde y el saldo en **rojo**. Hay una línea de tiempo del saldo y un plan por pasos donde cada deuda terminada es una fila con trofeo y fecha. El rótulo de la captura es «Track & celebrate your progress» [V\*: capturas de mercadeo] — `f5-dpp-*.jpg`.
- **Undebt.it** promete ver «exactly when you'll be debt-free» y ver la fecha de libertad acercarse con cada pago. Los pagos de una sola vez se llaman «Debt Snowflakes» y también mueven la fecha. Tiene 8 métodos, con bola de nieve y avalancha como los más usados [V] — [Undebt.it, inicio](https://undebt.it/).
- Undebt.it **no está en la App Store**: «New this fall… an installable app for iPhone and Android… with no app store in between». Es una PWA, igual que Homecoming hoy. La versión de pago trae «Payoff snapshots» [V] — [Undebt.it](https://undebt.it/). La búsqueda en la App Store devuelve un «Debt Tracker by UnDebt» de otro autor, con 4 calificaciones; no es la misma app [V] — [API de búsqueda de la App Store, 8 oct 2026](https://itunes.apple.com/search?term=undebt.it&entity=software).
- Un testimonio en la portada de Undebt.it dice que ver el historial de pagos «is a great motivator on how far I have come». Es un testimonio elegido por la empresa, no un dato [V] — [Undebt.it](https://undebt.it/).
- **YNAB, Loan Planner.** El 30 nov 2022 YNAB agregó un gráfico de progreso con el historial de pagos del préstamo y cuánto se acerca a la meta de pago [V] — [YNAB, «YNAB's Loan Planner just got better»](https://www.ynab.com/whats-new/ynabs-loan-planner-just-got-better). Según resúmenes, muestra el tiempo y los intereses que quedan, y al cumplir la meta del mes dice cuánto tiempo e intereses te ahorrás [R] — [YNAB, Loan Planner](https://www.ynab.com/ynab-loan-planner/). La ficha vende «start seeing progress with your paydown» y «Visualize progress as you go» [V] — [App Store, YNAB](https://apps.apple.com/us/app/id1010865877).
- **Monarch, metas de pagar deuda («Pay Down»).** Según el resumen del centro de ayuda, la barra no sigue cada pago. Sale del saldo reportado de las cuentas ligadas, contado desde el saldo al crear la meta, y solo se mueve cuando lo pagado supera los cargos nuevos. También proyecta una fecha por deuda y modela pagar un poco más [R: `help.monarch.com` bloqueado] — [Monarch, «Using Goals»](https://help.monarch.com/hc/en-us/articles/15000751305108-Using-Goals).
- Un blog de Monarch del 18 jun 2026 diría que las metas nuevas salieron de beta [R] — [Monarch, blog «Goals»](https://www.monarch.com/blog/goals).
- **Rocket Money** no tiene un planificador de pagos de deuda, según sitios comparadores [R: terceros de baja calidad] — [fincomparelab](https://www.fincomparelab.com/comparisons/rocket-money-vs-everydollar/). En sus capturas, la deuda es una pestaña del patrimonio («Debt $5.11k ↑ 2 %»): una tendencia, no un avance [V\*] — [App Store, Rocket Money](https://apps.apple.com/us/app/id1130616675).
- **Tally** (línea de crédito para pagar tarjetas) anunció en abril 2024 que dejaba la app de consumo y cerró en agosto 2024 por falta de fondos [R] — [Fintech Futures](https://www.fintechfutures.com/venture-capital-funding/us-fintech-tally-to-shut-down-after-failing-to-secure-necessary-funding-to-continue-operations); [Axios, 13 ago 2024](https://www.axios.com/pro/fintech-deals/2024/08/13/credit-card-tally-shuts-down).
- **Copilot** ilustra «lo que falta y lo que ya pagaste» de los cobros del mes con un anillo y dos números a los lados («$40 left to pay», «$2,718 paid so far») [V\*] — `f5-copilot-anillo.jpg`; [App Store, Copilot](https://apps.apple.com/us/app/id1447330651).

### Inferences
- El patrón común es **una fecha grande, un porcentaje en anillo o barra, y lo pagado junto a lo que falta** [I]. Homecoming ya tiene sus equivalentes: horas en vez de fecha, «Cuánto del camino llevás › 16 %» en vez del anillo, y el capital pagado que pide §1.
- Debt Payoff Planner pinta el saldo en **rojo**. Homecoming decidió en v7.27 el faltante sin rojo. No copiar eso [I].
- La fila con trofeo por cada deuda terminada en Debt Payoff Planner es el equivalente directo de «una deuda pagada» en la lista de pagos de Progreso B. En Homecoming, el trofeo sería el sticker de ese logro, que ya existe (regla 8: no se dibuja nada nuevo) [I].
- Monarch mide el avance por saldo, no por pagos; Homecoming lo mide por pagos anotados. Para la persona sin educación financiera, «lo que anoté» es más claro que «lo que reportó el banco» [I]. Además, Homecoming no conecta bancos.

### Gaps
- No pude abrir el centro de ayuda de Monarch (bloqueado): lo de «Pay Down» es [R].
- Tally ya no existe y no hallé capturas confiables de su pantalla de progreso.
- No vi capturas de la pantalla de deuda de YNAB (Loan Planner) en la ficha: las 7 capturas son de presupuesto y metas.
- Las capturas de las tiendas son de mercadeo. No probé ninguna app por dentro.

## 2. Metas de ahorro: Qapital, Nubank caixinhas, Monarch y Copilot. ¿Cómo se ve llegar a la meta?

### Takeaway
Una meta de ahorro se ve igual en casi todas: **una imagen arriba, el monto guardado en grande, una barra con «X % de Y» y una frase de proyección** («faltan unos 6 meses»). Llegar a la meta es **un ✓ grande con una frase corta** (YNAB). Lo demás que vi son proyecciones y estados («On track», «At risk»).

### Cited Findings
- **Qapital** (4,8 estrellas, 85 872 calificaciones): metas ilimitadas que se personalizan, con dinero que se mueve solo y «track your progress as you go» [V] — [App Store, Qapital](https://apps.apple.com/us/app/id969977669). La captura muestra la meta con foto de fondo, el disponible en grande, «70 % of $3,000», una barra y «Projected to reach $3,000 · about 6 months» [V\*] — `f5-qapital-meta.jpg`.
- **Monarch** (4,89 estrellas, 113 082 calificaciones): «Create and track progress toward your medium and long term goals» y «visual progress bars» [V] — [App Store, Monarch](https://apps.apple.com/us/app/id1459319842).
- La captura de metas de Monarch muestra una foto arriba, el monto, «50 % of $6,000», la etiqueta «At risk», una barra y **cuatro cajitas 2 × 2**: ahorrado, falta, gastado y disponible. Debajo va una línea de tiempo en escalones [V\*] — `f5-monarch-meta.jpg`.
- Según el resumen de su ayuda, la línea de tiempo trae el saldo, la meta, lo gastado y una proyección punteada. Los estados «on track / ahead / at risk» solo salen si pusiste fecha, monto y aporte mensual [R] — [Monarch, «Using Save Up Goals»](https://help.monarch.com/hc/en-us/articles/44373182867476-Using-Save-Up-Goals).
- **YNAB**: la meta cumplida es un ✓ verde grande y «You've met your target!», con la meta y la fecha debajo [V\*] — `f5-ynab-meta-cumplida.jpg`; [App Store, YNAB](https://apps.apple.com/us/app/id1010865877).
- **Copilot**: «Savings goals: Set goals, link accounts and transactions, and track your progress» [V] — [App Store, Copilot](https://apps.apple.com/us/app/id1447330651). Ninguna de sus 7 capturas muestra una meta.
- **Nubank, caixinhas:** cada meta tendría una barra de progreso, el valor guardado y lo que falta, un plazo estimado que calcula la app con los depósitos y rendimientos, y nombre y foto propios. Las sugerencias por defecto serían «reserva de emergência», «reformar a casa» y «fazer uma viagem» [R: blogs brasileños sin fecha] — [Seu Crédito Digital](https://seucreditodigital.com.br/caixinhas-do-nubank-entenda-como-elas-vao-funcionar/); [hardware.com.br](https://www.hardware.com.br/tecnologia/nubank-lanca-recurso-caixinhas-para-ajudar-a-guardar-dinheiro-no-app/amp/).
- La ficha de Nu en EE. UU. no describe las caixinhas [V] — [App Store, Nu](https://apps.apple.com/us/app/id814456780).

### Inferences
- **El tarrito ya cumple el papel de la foto de la meta** (Qapital, Monarch, Nubank) y es mejor: además se llena [I]. No hace falta otra imagen.
- La frase de proyección («about 6 months») es la única línea de texto que todas repiten. En Homecoming, su par sería la próxima marca del tarrito en horas («Faltan 36 h para…»), no una fecha. La fecha de fin sigue como decisión abierta de Wilmer (spec 6e5 D) [I].
- Las etiquetas «At risk» u «Off track» juzgan. Van contra la regla de oro del tarrito: nunca hablar de la conducta de la persona (F2, sección 3). No traerlas [I].
- Llegar a la meta = un ✓ grande y una frase. Homecoming ya tiene su momento: el tarrito lleno con animación (v7.27) y el sticker que cae (6h). No hace falta inventar otro [I].

### Gaps
- No pude abrir una fuente oficial de Nubank sobre las caixinhas (Tecnoblog bloqueado; el resto son blogs sin fecha). Todo es [R].
- No sé qué hacen Monarch, Qapital ni Copilot **después** de cumplir la meta (archivar, repetir, celebrar). Ni las capturas ni lo que abrí lo dicen.

## 3. Logros y rachas sin castigar: Duolingo, Finch y apps de hábitos. ¿Qué funciona, qué cansa? ¿Cómo mostrar 26 logros sin una lista larga?

### Takeaway
Las rachas funcionan cuando **perdonan**: Duolingo agregó congeladores de racha y Finch vende «progress, not perfection». Pero una racha diaria no le calza a un pago mensual. Para muchos logros, las apps muestran **pocos a la vista y el resto detrás de «Ver más»**. Homecoming ya decidió una tira que se desliza (6l, corrección 4).

### Cited Findings
- **Duolingo (blog propio, vía resumen del buscador).** El congelador de racha está pensado como «slack»: al principio parece trampa, pero ese margen ayuda a seguir. Cita un estudio de UPenn y UCLA: un poco de holgura motiva más que reglas rígidas. Dejar tener dos congeladores a la vez subió los activos diarios en +0,38 % relativo, sin más días saltados. Quien llega a 7 días de racha tendría 3,6 veces más chance de terminar el curso (correlación, no causa) [R: `blog.duolingo.com` bloqueado] — [Duolingo, «How Duolingo streak builds habit»](https://blog.duolingo.com/how-duolingo-streak-builds-habit).
- El 13 sep 2025, la página de estado de Duolingo registró un incidente: rachas que salían en cero o mal, por 1 h 18 min [R] — [pingoru, incidente de Duolingo](https://pingoru.io/providers/duolingo/incidents/44520). [I] Cuando la racha importa, un error que la borra duele.
- **Finch** (4,95 estrellas, 760 779 calificaciones): «Celebrate your progress, not perfection» es el rótulo de una captura. Muestra «30 day streak» con una tira de la semana con ✓, un día con otro ícono y el globo del pájaro [V\*] — `f5-finch-racha.jpg`; [App Store, Finch](https://apps.apple.com/us/app/id1528595748). Otra captura muestra el progreso por área con mini gráficos de puntos, sin números [V\*] — `f5-finch-progreso-por-area.jpg`.
- **Streaks** (4,81 estrellas, 27 349 calificaciones): «Your goal is to build a streak of consecutive days»; muestra «your current and best streak» y otras estadísticas [V] — [App Store, Streaks](https://apps.apple.com/us/app/id963034692). La captura pone en fila la mejor racha, el % de días cumplidos y el total de veces [V\*] — `f5-streaks-estadisticas.jpg`.
- **Apple Fitness:** según una respuesta de la comunidad de Apple (dic 2022), los premios están al final de Resumen con «Mostrar más», e incluyen los que aún no ganaste [R; vieja] — [Apple Support Community](https://discussions.apple.com/thread/254465757).
- **Evidencia, «goal gradient».** Kivetz, Urminsky y Zheng (2006, *Journal of Marketing Research* 43(1): 39-58): con una tarjeta de café, la gente compra más seguido cuanto más cerca está del premio. Una tarjeta con sellos de regalo hizo terminar antes [R: página de Columbia bloqueada] — [Columbia Business School](https://business.columbia.edu/faculty/research/goal-gradient-hypothesis-resurrected-purchase-acceleration-illusionary-goal).
- **«Endowed progress».** Nunes y Drèze (2006, *Journal of Consumer Research*): en un lavacar, una tarjeta de 10 con 2 sellos regalados se completó 34 % contra 19 % de una de 8 sin regalo. El esfuerzo era el mismo [R: resúmenes de blogs de fidelización; un solo experimento de campo] — [Coglode](https://coglode.com/nuggets/endowed-progress-effect); [Performance Loyalty Group](https://performanceloyaltygroup.com/a-concept-that-could-double-your-loyalty-program-results/).
- **«Small-area».** Koo y Fishbach (2012, *Journal of Consumer Research* 39(3): 493-509): la motivación sube cuando se mira **el número más chico**, lo hecho o lo que falta. Al inicio, «20 % hecho» motiva más que «80 % falta»; cerca del final, «20 % falta» motiva más que «80 % hecho». Funciona por una ilusión de avance rápido [V: resumen oficial en IDEAS] — [IDEAS/RePEc, Koo y Fishbach 2012](https://ideas.repec.org/a/oup/jconrs/doi10.1086-663827.html).
- Un experimento natural con insignias en una comunidad alemana de preguntas y respuestas halló el mismo efecto [R] — [Kundisch y Rechenberg 2017, EconPapers](https://econpapers.repec.org/RePEc:spr:binfse:v:59:y:2017:i:4:d:10.1007_s12599-016-0441-5).

### Inferences
- **Racha: no.** Un pago es mensual. «Meses seguidos» se rompe con un mes malo, justo cuando la persona ya se siente mal (F2, sección 3) [I]. Lo que Homecoming ya cuenta, «18 pagos», **solo sube**: es la versión sin castigo de una racha. Si algún día se quiere algo parecido, que sea un total que nunca baja, no días seguidos [I].
- La «mejor racha» de Streaks enseña algo: guardar el récord para que romper no borre todo. En Homecoming eso ya pasa porque nada se pierde [I].
- **Los 26 logros:** la tira que se desliza (6l, corrección 4) ya es lo que hacen Apple Fitness y Finch: pocos a la vista y el resto a un gesto [I]. Lo que falta decidir es **qué dice la cajita de los que siguen**. Por la regla de Koo y Fishbach, lo que falta cuando es poco: «falta 1 pago» [I]. Eso responde a la tester de F4, que se quejó de que «me muestran lo que no tengo». Si la cajita dice cuánto falta, deja de ser un hueco [I]. Es texto nuevo: pasa por Wilmer y por I18N (regla 7).
- El «endowed progress» funciona, pero un sello regalado de mentira choca con la honestidad del producto. Homecoming tiene una versión honesta: los stickers que se ganan sin pagar (al armar el plan). Ponerlos **primero** en la tira, para que con 0 pagos no se vea vacía, es progreso real, no inventado [I]. La corrección 4 de 6l ya los pone primero si están ganados.
- Las tres fuentes de evidencia son de tarjetas de fidelización y una comunidad en línea, no de deudas. Son hipótesis para probar con personas, no reglas [I].

### Gaps
- No pude abrir el blog de Duolingo ni el artículo de Kivetz: van como [R].
- No hallé cómo muestra Duolingo sus logros hoy (2025–2026) en una fuente primaria.
- No hallé ningún estudio de rachas o insignias en apps de **deudas**.

## 4. Menos texto: ¿qué hacen para que la pantalla de progreso se entienda de un vistazo?

### Takeaway
Cinco trucos se repiten: **un número grande con un rótulo corto**, **una imagen que ya dice el estado** (foto de la meta, sol, pájaro), **«X % de Y» en una barra**, **una sola frase de proyección** y **cajitas de dos o cuatro números**. El texto largo vive detrás de un toque.

### Cited Findings
- Debt Payoff Planner: «3 years 4 months» y el mes y año en grande, un sol dibujado, un anillo con «14.9 % paid» y solo dos números al lado [V\*] — `f5-dpp-cuenta-regresiva.jpg`.
- Qapital: la foto con el monto encima, «70 % of $3,000» y «about 6 months» [V\*] — `f5-qapital-meta.jpg`.
- Monarch: la foto, «50 % of $6,000» y cuatro cajitas 2 × 2 de un número y dos palabras cada una [V\*] — `f5-monarch-meta.jpg`.
- Finch: un número enorme («30») con dos palabras y una tira de 7 círculos. El progreso por área va sin un solo número [V\*] — `f5-finch-*.jpg`.
- YNAB: la meta cumplida es un ícono y cuatro palabras [V\*] — `f5-ynab-meta-cumplida.jpg`.
- Copilot: un anillo y dos números a los lados, cada uno con dos o tres palabras [V\*] — `f5-copilot-anillo.jpg`.
- En Homecoming, la tester de F4 contó «siete números antes de llegar a mis pagos» en la maqueta de Progreso B. La lista con «12 de septiembre» sí le sirvió [V: interno] — `docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md`, F4.

### Inferences
- Las apps top casi nunca ponen más de **dos o tres números** antes de lo tocable [I, por las capturas]. Ese es el riesgo que la tester vio en B. La salida es contar cuántos números hay arriba de los pagos y dejar tres o menos [I].
- La imagen hace el trabajo de una frase: el tarrito ya es «el sol» de Debt Payoff Planner y «la foto» de Qapital [I].

### Gaps
- No hay medición de lectura (tiempo o comprensión) de estas pantallas. Todo sale de mirar capturas de mercadeo.

## 5. Ideas para «Progreso B» en el lenguaje nuevo (sin reabrir lo decidido)

### Takeaway
Progreso B ya calza con lo que hacen las apps top. Lo que falta es **quitar números arriba de los pagos**, **que la frase del tarrito diga el número más chico** (lo llevado o lo que falta), **que las cajitas de los stickers que siguen digan cuánto falta**, y **marcar con su sticker el pago que termina una deuda**. Todo con arte existente (regla 8). Lo que cambia texto pasa por Wilmer.

### Cited Findings
- Lo decidido: Progreso B es tarrito, tres stickers (el último ganado y los dos más cerca de ganarse, sin sorpresas), los tres últimos pagos con fecha en palabras y «Ver los 18 pagos ›», más la fila «Cuánto del camino llevás › 16 %» [V: interno] — `docs/HOMECOMING-v7-SPEC.md`, 6l F4.
- La tira se desliza con los 26 stickers; el sticker que cae lo hace en la cajita que se ve; se quitó «Tu primer sticker llega con tu primer pago» [V: interno] — `docs/HOMECOMING-v7-SPEC.md`, 6l, arreglo 4.
- El lenguaje: cajitas que se tocan enteras con «›» arriba a la derecha; rótulos en minúscula; flechitas a 347 px en 390; barras de 18 px; arte chico en las hojas. El tarrito de Progreso sigue grande y no se recorta en franja. Siguen abiertas las cajitas 2 × 2 en Progreso [V: interno] — `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`, puntos 2, 8, 11, 16, 23 y «Abierto».
- La regla del número más chico (lo hecho al inicio, lo que falta cerca del final) [V] — [Koo y Fishbach 2012](https://ideas.repec.org/a/oup/jconrs/doi10.1086-663827.html).
- Las filas con trofeo por deuda terminada [V\*] — `f5-dpp-pasos-con-trofeo.jpg`; las cajitas 2 × 2 en una meta [V\*] — `f5-monarch-meta.jpg`.

### Inferences
Propuestas en orden de valor contra riesgo. Todas son [I] y ninguna está probada con personas.

1. **Tres números o menos arriba de los pagos.** Contar en la maqueta todo número visible antes de «Tus pagos». Hoy B tiene unos siete, según la tester. Los candidatos a bajar a una hoja: porcentajes repetidos y números dentro de las cajitas de stickers. El de las horas del tarrito no se toca: es la cara del producto.
2. **La frase del tarrito dice el número más chico.** Lejos de la próxima marca: «Ya trajiste {h} horas a casa». Cerca: «Faltan {n} para {marca}». La regla del cambio: mostrar el que sea menor de los dos. Las dos frases ya estaban en la maqueta de Progreso A. Lo nuevo es la regla, que hay que escribir en el spec y en I18N (ES y EN) y probar en `v725test` con reloj fijo (las horas tienen que cuadrar). Riesgo: la evidencia es de tarjetas de café, no de deudas.
3. **Las cajitas de los stickers que siguen dicen cuánto falta.** Silueta, no hueco vacío, y una línea corta en minúscula: «falta 1 pago». Así, «me muestran lo que no tengo» pasa a «me falta poquito». Con el avance (`prog`) que ya usa la regla de 6l F4. Texto nuevo: decide Wilmer. Las sorpresas siguen sin nombre ni avance (6l, arreglo 4).
4. **El pago que terminó una deuda lleva su sticker** en la fila de la lista, como el trofeo de Debt Payoff Planner, pero con el sticker ya ganado (el arte ya integrado o el de código). No se dibuja nada. Sin rojo en ninguna parte (v7.27).
5. **Los pagos van en una tarjeta blanca con filas**, la fecha en palabras a la derecha, y «Ver los 18 pagos ›» como fila-puerta con la flechita en 347. Es lo que la tester sí entendió. No le hace falta gráfico: la línea de tiempo de Debt Payoff Planner y Monarch es para quien sabe leer ejes.
6. **«Cuánto del camino llevás» con barra de 18 px dentro de su fila-puerta**, «16 %» al lado y sin el saldo en grande. Es el «X % de Y» de Qapital y Monarch, pero con el «de Y» detrás del toque, en la hoja del camino (`shWay`).
7. **Cajitas 2 × 2 en Progreso: solo si Wilmer las pide.** Monarch lo hace en una meta. Pero en Progreso B sumarían cuatro números arriba de los pagos y chocan con la propuesta 1. Si van, que sean dos («Bajó la deuda» y «Cuánto del camino llevás») y que reemplacen a la fila, no que se sumen.
8. **Sin racha ni etiquetas de estado** («vas atrasado», «en riesgo»). Lo que cuenta solo sube: horas, pagos, stickers.
9. **Llegar a la meta usa lo que ya existe:** el tarrito lleno con su animación y el sticker que cae en la cajita a la vista. No hace falta una pantalla de confeti nueva. Con «reducir movimiento», todo tiene que aparecer al instante: no lo comprobé, hay que medirlo en la maqueta.
10. **Con 0 pagos:** la tira arranca con los stickers ganados al armar el plan, si hay, y después los que siguen con «falta 1 pago». La tarjeta de pagos dice que todavía no hay pagos, con una frase que ya exista. No se usa «Tu primer sticker llega con tu primer pago»: se quitó por falsa (6l, arreglo 4).

Lo que **no** se reabre: el arte del tarrito (no se recorta ni se redibuja), la tira de 26 que se desliza, la regla de «los dos que siguen», las barras de 18 px y la fecha de fin (sigue en 6e5 D, aunque las apps de deudas la pongan en grande).

### Gaps
- Ninguna de estas propuestas se probó con personas. Las dos testers de F4 son simuladas.
- No medí cuántos números tiene hoy la maqueta de Progreso B en el lenguaje nuevo: la cifra de siete es de la tester, sobre la maqueta de F4.
- El umbral «el número más chico» puede saltar de una frase a la otra entre dos visitas seguidas. Falta decidir si se fija por marca o se recalcula en cada visita.
- No sé si con la letra grande del iPhone (LENGUAJE, abierto) cabe «falta 1 pago» debajo de un sticker a 320 px. Hay que medirlo en la maqueta.
