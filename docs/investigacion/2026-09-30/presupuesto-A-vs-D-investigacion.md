# Presupuesto: ¿A (tarjeta que abre una hoja) o D (la pestaña es el presupuesto)?

2026-09-30. Sigue a los informes del 29 (`../2026-09-29/presupuesto-donde-*.md`); no repito lo que ya está ahí, solo lo cito cuando hace falta.
No cambié nada del repo, salvo crear este archivo. No abrí ningún .xlsx.

**Marcas:** **[V]** leí la página. **[R]** solo vi el resumen del buscador. **[I]** inferencia mía. **[NV]** no verificado o no encontrado.
**Bloqueados desde aquí** (por eso hay tantos [R]): researchgate, academia.edu, cutrell.org (el PDF de Medhi 2013), cnbc, 9to5mac, tomsguide, gobankingrates, measuringu, lukew.com, research.google (Sedley), cepr.org, monarch.com, support.ynab.com, support.optimalworkshop.com, cdn de la encuesta CAF-OCF, crhoy. El blog de YNAB sobre «Plan» da 404.

---

## En corto

- **Nadie ha comparado «tarjeta que abre el detalle» contra «la pantalla es el detalle» en apps de finanzas** [NV]. Lo que hay son principios (NN/g) y estudios con personas de baja alfabetización en India. Apuntan a lo mismo: **pocos niveles, listas planas y etiquetas claras**.
- **D no esconde menos que A. Esconde otras cosas** [I]. A esconde el desglose del presupuesto. D esconde el ahorro de emergencia, los gastos del año y el aguinaldo, que hoy se ven de una vez.
- **Reorganizar cuesta, pero el costo crece con los usuarios.** Hoy Homecoming tiene a lo sumo un puñado de testers [I]. Si D va a pasar alguna vez, lo más barato es decidirlo **antes de la beta amplia**, no después.
- **Veredicto: híbrido.** Construir A de forma que pasar a D sea cambiar el nombre y el orden. Probar las dos como prototipo con las 5–8 personas de la beta. Los criterios para pasar a D se escriben en el spec antes de la primera sesión (regla 1).

---

## (a) Respuestas, una por pregunta

### 1. Tarjeta resumen que abre el detalle, contra la pantalla es el detalle
**Confianza: media** en los principios; **baja** en cuál de las dos gana para Homecoming.

Lo que encontré:
- **No hay estudio directo** que compare las dos en apps móviles de finanzas, ni para novatos [NV].
- **Lista plana contra jerarquía, en teléfono, con personas que no leen** (Medhi, Toyama, Joshi, Athavankar y Cutrell, INTERACT 2013; Bangalore, India). Una lista de 40 cosas en 7 páginas le ganó a una jerarquía de 4 niveles, **en tiempo y en aciertos**, aunque la lista obligaba a pasar páginas [V, resumen oficial de Microsoft Research; el PDF estaba bloqueado]. No vi el tamaño de la muestra.
  - Aplica a medias: nuestro público sí lee, y ni A ni D tienen 4 niveles. Lo que sí dice: **pasar páginas cuesta menos que adivinar en qué cajón está algo** [I].
- **Divulgación progresiva** (NN/g, Nielsen 2006) [V]. Funciona si se cumplen dos cosas:
  - que lo de uso frecuente quede en el primer nivel;
  - que sea obvio cómo pasar al segundo nivel, con una etiqueta que diga qué hay.
  - Más de 2 niveles «suelen tener baja usabilidad».
- **Rastro de información** (NN/g 2020) [V]. La gente decide si toca algo según dos cosas: qué tan probable es que ahí esté la respuesta y cuánto va a tardar. Lo que acompaña a la etiqueta (un número, un texto corto) fortalece el rastro. En pantallas chicas el contexto se ve menos y la etiqueta tiene que ser más específica.
  - Para A [I]: la tarjeta «Tu mes» que ya muestra «Te quedan ₡41,292» tiene un rastro fuerte para «¿cuánto me queda?». Para «¿cuánto gasto en comida?», el rastro depende de que la tarjeta diga algo como «Casa, comida, transporte…».
- **Contar toques no sirve; sirve el rastro** (NN/g 2019, «The 3-click rule is arbitrary») [V]. El estudio de Porter (UIE 2003; 44 personas, 620 tareas) no encontró más abandono después del tercer clic [R]. Así que «A cuesta un toque más» pesa menos que «A tiene una etiqueta clara».
- **El primer toque predice el éxito.** Bailey y Wolfson (2006–2009, una docena de estudios en sitios web): con el primer clic bien, 87 % terminó la tarea; con el primer clic mal, 46 % [R]. De ahí sale la prueba de primer toque (pregunta 6).
- **Acordeones como índice** (NN/g 2015) [V]. En páginas largas, una lista de encabezados que se abren sirve de índice: dice qué hay, lleva directo y arma el mapa mental. **Esto es lo que D haría con el ahorro y los gastos del año.**
- **Lo escondido se usa menos** (NN/g 2016: 57 % contra 86 %). Ya está en el informe del 29 y lo confirmé [V]. Ojo: eso compara menú visible contra menú hamburguesa, no tarjeta contra pantalla.
- **Caso real en contra de A** (reseña de Spendee en el App Store, enero de 2021) [V]: «el monto que queda del presupuesto está escondido y tenés que ir a otra pantalla para verlo». Es una sola reseña y de 2021, no de 2025 como decía un resumen del buscador. Igual retrata el riesgo de A si la tarjeta no muestra el número.

**Lo que concluyo** [I]:
- A y D tienen **2 niveles** los dos. La diferencia es **qué queda en el primer nivel**.
- En A: el número de lo que queda, el ahorro, los gastos del año y el aguinaldo. El desglose del mes va adentro.
- En D: el número y el desglose del mes. El ahorro, los gastos del año y el aguinaldo van adentro.
- La regla de NN/g dice que al primer nivel va **lo que se usa más seguido**. Nadie sabe todavía qué usan más los ticos de la beta. Eso es justo lo que la beta tiene que medir.

### 2. Costo de reorganizar la navegación con usuarios adentro
**Confianza: media** en que cuesta; **baja** en cuánto, porque ninguna app de finanzas publica retención.

- **Snapchat, 2018** (el caso mejor documentado, aunque no es de finanzas). Rediseñó la navegación en febrero. Los usuarios diarios bajaron de 191 a 188 millones en el segundo trimestre, la primera baja de su historia. El CEO lo atribuyó «principalmente» a que la gente la usó menos seguido «por la disrupción del rediseño». Más de 1,2 millones firmaron una petición, y Snap devolvió parte de lo que cambió [R, varias notas de prensa que coinciden].
- **«Aversión al cambio»** (Aaron Sedley, Google, sobre el paso de Google Docs a Drive) [R]:
  - Es una reacción negativa **de corto plazo**. Si el cambio es bueno, la satisfacción vuelve a donde estaba o sube.
  - Para bajarla: avisar antes, dejar probar lo nuevo antes de quitar lo viejo y, a veces, dejar volver a lo viejo por un tiempo.
  - No pude leer el artículo original (bloqueado).
- **YNAB, mayo de 2025, «Budget» pasa a «Plan».** Hubo polémica en Reddit. Alguien pidió en el Toolkit for YNAB (una extensión de terceros) un interruptor para volver a llamarla «Budget». El pedido es del 16 de mayo de 2025, y la página no muestra comentarios ni reacciones [V]. No hay cifras de retención [NV].
- **YNAB, setiembre de 2025, «Great Remodel».** Agregó «Home» como primera pestaña y la app ya no abre en el plan [R]. No hay datos públicos de reacción [NV].
- **EveryDollar, setiembre de 2022.** Reseña en el App Store: «otra vez cambiaron la interfaz… y rompen funciones». El equipo contestó que pasaron a otra tecnología para poder cambiar más rápido [V].
- **Spendee.** Reseñas de 2021 contra el rediseño («Regret updating»: hay que hacer más scroll) [V]. Las quejas de 2025 que resumió el buscador no las pude leer [R].
- **Mint → Credit Karma, 2023–2024.** No fue un cambio de navegación: cerraron la app. El presupuesto y las categorías **no pasaron** a Credit Karma [R]. Intuit dijo que se pasaron «más usuarios de lo esperado», sin dar cifras [R, titular de Bloomberg].
- **Instagram, 2023.** Quitó la pestaña Shop y movió Reels. El motivo fue comercial, no de usabilidad [R].
- **Monarch, 2022.** «Volvió a poner» la pestaña Plan en la barra principal [R]. O sea, antes la había sacado. No se sabe qué señal usó [NV].
- **Zeebox**, citado por Luke Wroblewski. Pasó de pestañas a menú escondido y el uso cayó. Con una prueba A/B, las pestañas dieron 55 % más frecuencia semanal y 8,7 % más diaria [R; fuente secundaria, el original estaba bloqueado]. Es anecdótico.

**Lo que concluyo** [I]:
- El costo de reorganizar existe y se nota en **frecuencia de uso** (Snapchat) y en **quejas** (YNAB, EveryDollar, Spendee).
- Es mayor cuanta más gente tiene la costumbre hecha.
- **Homecoming hoy casi no tiene esa costumbre que romper.** Si hay que mover algo, el momento más barato es ahora, antes de la beta amplia.
- Pasar de A a D después obliga a volver a aprender dos veces: primero la tarjeta, después la pestaña.

### 3. Apps que movieron el presupuesto de sección a pantalla principal, o al revés
**Confianza: baja.** Ninguna publicó la métrica que usó para decidir.

| App | Qué hizo | Señal que dijo usar |
|---|---|---|
| YNAB (2025) | El presupuesto **era** la pantalla principal. Le cambió el nombre a «Plan» y puso «Home» (un tablero con tarjetas) como pantalla de entrada. Es decir, **fue de D hacia algo como A**. [R] | El nombre: la palabra «budget» suena a culpa y restricción (su blog, que resumió el buscador) [R]. Para Home: nada público [NV]. |
| EveryDollar | El presupuesto era el centro; agregó «Today» [R, informe del 29]. | [NV] |
| Mint (2022) | El presupuesto **perdió su etiqueta** en el teléfono y pasó a una pestaña mensual, junto con gastos, facturas y metas [R]. **Se parece a D** («Tu mes»). | [NV]. La app cerró en 2024 por otras razones (el modelo de anuncios), no por esto. |
| Monarch (2022) | Sacó «Plan» de la barra y después la devolvió [R]. | [NV] |
| Zeebox | Quitó las pestañas y las devolvió [R]. | Frecuencia de uso semanal y diaria (una prueba A/B) [R]. |

**Lo que concluyo** [I]:
- La tendencia de las apps grandes es **poner un resumen de «hoy» adelante y dejar el presupuesto un paso atrás**, no al revés.
- Homecoming ya tiene ese resumen: «Hoy», con «Hasta que te paguen».
- Las señales razonables para decidir son dos: **frecuencia** (Zeebox) y **encontrabilidad** (la guía de NN/g).

### 4. Camino híbrido: construir A para que pasar a D sea renombrar y reordenar
**Confianza: alta** en que es posible técnicamente; **media** en los umbrales, que son criterio mío.

**Patrones que existen:**
- **Interruptores de funciones** (feature flags): mostrar lo nuevo a una parte de la gente, dejar entrar al que quiera y apagarlo si falla [R, documentación de LaunchDarkly y otros].
- **A/B de navegación**: Zeebox es el ejemplo [R].
- «IA progresiva» como método con nombre: **no lo encontré** [NV].

**Una limitación de Homecoming:** no tiene servidor ni analítica, así que un A/B de verdad no se puede hacer [I]. Con 5–8 personas tampoco daría números (pregunta 6).

**Cómo construir A para que D sea barato** (propuesta técnica; va al spec antes que al código) [I]:
1. **Una sola función para el mes** (la «una sola cuenta» de la síntesis del 29). La usan la tarjeta, la hoja, Hoy y el recibo.
2. **El contenido de la hoja como bloque aparte.** La misma función que llena la hoja tiene que poder dibujarse como cuerpo de la pestaña. Así, D es cambiar el contenedor, no reescribir.
3. **El id interno de la pestaña sigue siendo `savings`.** El nombre visible sale del diccionario I18N. Renombrar la pestaña queda en cambiar dos textos (ES y EN), sin tocar el historial, el «atrás» ni el respaldo.
4. **El ahorro, los gastos del año y el aguinaldo, con hoja propia desde ya.** Hoy el aguinaldo tiene su campo dentro de la tarjeta, sin hoja. Si en A cada una ya tiene hoja, D es solo cambiar la tarjeta por una fila que abre esa misma hoja.
5. **Probarlo como prototipo, no como interruptor dentro de la app.** Con 5–8 personas, un interruptor en la app no aporta nada que no dé el prototipo, y agrega código.

**Qué debería disparar el paso a D.** Los umbrales son **criterio mío**. Salen de la regla del plan de beta (se cuentan personas y 2 es problema), de la guía de Apple (una pestaña es para un lugar al que se entra seguido) y de Olafsson y Pagel (la gente mira sus cuentas el día de pago).

| Señal | Dónde se mide | Pasa a D si… | Se queda A si… |
|---|---|---|---|
| **Encontrar el desglose** («¿Cuánto se te va en comida al mes?») | Sesión, con el prototipo A | **2 o más** personas no llegan sin ayuda o tocan primero en otro lado | 0–1 fallan |
| **Encontrar el ahorro** («¿Cuánto te falta para 3 meses de ahorro?») | Sesión, con el prototipo D | — | **2 o más** no lo encuentran en D (**D pierde**) |
| **Frecuencia en casa** | Dos semanas | **3 o más de 5** (o 5 de 8) abren la hoja del mes **al menos una vez por semana** sin que nadie les recuerde, **y** la abren el día de pago o el siguiente | Menos que eso |
| **Emoción** | Sesión y llamada de cierre | — | **2 o más** dicen de D algo como «parece contabilidad», «me estresa» o «no quiero ver eso» (**D pierde**) |
| **Lo que no usan** | Dos semanas | Casi nadie toca las tarjetas de ahorro ni de gastos del año (entonces bajarlas a filas cuesta poco) | Las usan |

**Cómo medir la frecuencia sin servidor** (decide Wilmer; si se hace, va al spec) [I]:
- **a.** Preguntarlo en la llamada de cierre. Es lo que la persona **dice** que hizo, así que pesa poco (la regla de oro del plan de beta).
- **b.** Un contador que vive **solo en el teléfono** («veces que abriste Tu mes, días en que la abriste»), visible en Ajustes solo durante la prueba. La persona lo lee en la llamada. **No se manda a ningún lado.** Necesita textos ES y EN, y aprobación.
- **c.** Mirar si anotó pagos cerca del día de pago. Ya está en el plan de beta, fila 2c.

La **b** es la única que mide lo que la gente **hace**. Por eso la recomiendo, si Wilmer acepta el costo de construirla.

### 5. El nombre: «Tu mes», «Tu presupuesto», «Tu plan del mes», «Tu plata»
**Confianza: baja.** No hay evidencia en español ni de Latinoamérica sobre la palabra «presupuesto» [NV].

- **YNAB** cambió «Budget» por «Plan» porque, según la empresa, la palabra carga estrés, vergüenza, restricción y culpa [R]. Es la razón que da la propia empresa. No publicó ninguna prueba con usuarios [NV]. Hubo gente que pidió volver al nombre viejo [V].
- **CFPB 2017** (EE. UU., cualitativo): presupuestar y llevar el control se sienten «abrumadores» o «demasiada molestia», y quien tiene presupuesto casi nunca lo compara con lo que gastó [V]. Habla de la tarea, no de la palabra.
- **CFP Board, encuesta de 2019** (EE. UU.): quien tiene presupuesto dice sentirse con más control (62 %), más seguro de sí (55 %) y más tranquilo (52 %) [R]. Es una encuesta de un gremio y no leí el método. Muestra que la palabra también puede sonar bien, a quien ya lo hace.
- **Costa Rica, encuesta CAF, SUGEF y OCF de 2023** (1.170 personas, en persona): el 61 % «hace un plan» para manejar lo que entra y lo que sale, y el 69 % aparta plata para los recibos [R; lo confirmé por prensa en el informe del 29]. La encuesta habla de «plan», no de «presupuesto». No pude leer el cuestionario para ver la pregunta exacta [NV].
- **Colombia y México** (Banco Mundial, 2014): más del 70 % dice que planea sus gastos y menos de un tercio dice que cumple su presupuesto [R].
- **NN/g sobre etiquetas** [V]:
  - En los menús no se inventan palabras ni se usan categorías abstractas (2024).
  - Las etiquetas vagas o «conversacionales» tienen poco rastro (2023).
  - En el teléfono la etiqueta tiene que ser más específica (2020).

**Lo que concluyo** [I]:
- **«Tu plata»** es concreta, tica y ya existe. No cambiarla no cuesta nada.
- **«Tu mes»** es un periodo de tiempo, no una cosa. Se pisa con «Hoy», que también es tiempo, y las dos mostrarían «cuánto te queda». Como **título de la tarjeta** dentro de «Tu plata» funciona bien (tiene el número al lado, que es rastro). Como **nombre de pestaña**, es más débil.
- **«Tu presupuesto»** es la palabra que la gente busca cuando ya sabe qué es. Puede asustar a quien no sabe. No hay dato tico. Sirve como **subtítulo**, para que quien la busque la encuentre («Tu presupuesto del mes, grupo por grupo»).
- **«Tu plan del mes»** se confunde con «Tu plan» de Deudas (ya lo dijo la síntesis del 29).
- **En la sesión, antes de mostrar nada:** «¿Dónde buscarías cuánto gastás en comida?» y «¿Cómo le decís vos a eso?». Se anotan sus palabras, como pide el plan de beta en 1b.

### 6. Cómo validar A contra D con 5–8 personas
**Confianza: alta** en el método; **alta** en que 5–8 no dan porcentajes.

**Lo que dicen las fuentes:**
- **Con 5 personas se encuentran los problemas, no se miden porcentajes** (NN/g) [V]. «Saber que la tasa de éxito está entre 5 % y 95 % no sirve de mucho». Para medir hacen falta 20 o más; NN/g suele decir 40.
- **Pruebas de árbol** (NN/g) [V]:
  - Para comparar dos árboles con números: más de 50 personas por árbol.
  - Escala de éxito por tarea (Albert y Tullis): menos de 40 % malo; 41–60 % regular; 61–80 % bueno; 80–90 % muy bueno; más de 90 % excelente. La mediana fue 62 %.
  - Para comparar **nombres**, cada persona ve un solo árbol (entre sujetos). Para comparar **dónde va** una misma cosa, basta un árbol y ver a dónde tocan primero.
  - La versión cualitativa necesita pocas personas.
- **Cuatro métodos para encontrabilidad** (NN/g) [V]: prueba de árbol, clasificación cerrada de tarjetas, prueba de clics (sobre imágenes fijas) y prueba de uso con prototipo. Recomiendan **combinar dos**.
- **Primer toque:** el 80 % se usa como umbral de «fuerte» [R, blogs de herramientas]. Optimal Workshop dice que quien acierta el primer clic tiene casi 3 veces más probabilidad de terminar [R] y recomienda 20 o más personas por prototipo [R].
- **Entre sujetos contra dentro de sujetos** (NN/g) [V]:
  - Si la misma persona prueba A y después D, ya aprendió lo que hay y D le sale más fácil.
  - Hay que rotar el orden. Aun así, **en encontrabilidad solo el primer diseño que ve cada persona es limpio** [I].

**Por qué los porcentajes no sirven con 5–8.** Calculé los intervalos de confianza de 95 % con el método Wald ajustado, el que usa NN/g:

| Aciertos | Intervalo real |
|---|---|
| 5 de 5 | 51 % a 100 % |
| 4 de 5 | 36 % a 98 % |
| 3 de 5 | 23 % a 88 % |
| 8 de 8 | 63 % a 100 % |
| 7 de 8 | 51 % a 100 % |
| 6 de 8 | 40 % a 94 % |

Con 5–8 personas, «80 %» no se distingue de «50 %». **Se cuentan personas, no porcentajes** (igual que el plan de beta).

**Método que propongo** (se mete en el bloque 4 de la sesión del plan de beta, sin agregar sesiones):
1. **Antes de mostrar nada** (1 minuto): «¿Dónde buscarías cuánto gastás en comida al mes?» y «¿Cómo le decís vos a eso?». Da el nombre en sus palabras.
2. **Primer toque en el prototipo** que ya existe (el artefacto del 29, con el teléfono tocable), repartido entre sujetos. La mitad empieza con A y la otra mitad con D. Con 8 personas: 4 y 4. Con 5: 3 y 2, y el orden alterna.
   - **Tareas, en este orden**, cada una desde la pantalla de Hoy:
     1. «¿Cuánto te queda hasta que te paguen?» (las dos deberían andar bien).
     2. «¿Cuánto se te va en comida al mes?» (prueba el costo de A).
     3. «¿Cuánto te falta para tener 3 meses de ahorro?» (prueba el costo de D).
     4. «¿Cuándo toca pagar el Marchamo?» (gastos del año; costo de D).
     5. «Anotá que te llegó el aguinaldo» (costo de D).
   - Se anota el primer toque, si llegó sin ayuda y en cuánto tiempo (el cronómetro del plan de beta).
3. **Después, el otro diseño** con las mismas tareas. Esto ya no mide encontrabilidad limpia; sirve para comparar y preguntar cuál prefiere y por qué. La preferencia pesa menos que lo observado.
4. **Opcional, fuera de sesión:** una prueba de primer toque con capturas fijas por WhatsApp, con 20 o más personas nuevas, repartidas A/D. Daría números más firmes, pero cuesta reclutar. Solo si las sesiones quedan empatadas.

**Umbral:**
- **2 o más** personas que fallan una tarea, en el diseño que vieron primero = problema de ese diseño (misma regla que el plan de beta, 10.2).
- Si **las dos fallan** en tareas distintas, gana la que falla en **lo que más se usa**. Eso solo lo dicen las dos semanas en casa (pregunta 4).

**Un error que hay que evitar:** usar el prototipo con datos de ejemplo en un teléfono ajeno mide si encuentran, no si lo usarían. Por eso las dos semanas en casa pesan más para decidir D.

### 7. Riesgos de D para quien no sabe de finanzas
**Confianza: media** (la evidencia es de otros países y contextos).

- **Que se sienta como contabilidad.** Presupuestar se vive como «abrumador» (CFPB 2017, EE. UU.) [V]. Las reglas simples le ganaron a la contabilidad en República Dominicana, y más en quien sabía menos (Drexler y otros, 2014; ya citado el 29). Una pestaña hecha de filas con montos por grupo se parece más a contabilidad que una tarjeta con un número [I].
- **Efecto avestruz.** Olafsson y Pagel (Islandia, datos de inicios de sesión de una app de finanzas, NBER 2017, revisado en 2023) [V resumen]:
  - La gente mira sus cuentas cuando le cae la plata: el día de pago es 62 % más probable que entre una vez y 94 % más probable que entre dos o más veces [R, cifra del resumen del buscador].
  - Mira **menos** cuando tiene más deuda y **más** cuando el saldo pasa de negativo a positivo.
  - Parecido con inversionistas: 9,5 % menos entradas después de una caída de la bolsa (Sicherman y otros, 2016) [R].
  - **Qué significa para D** [I]: nuestro público tiene deudas. Si la pestaña entera abre con «No alcanza por ₡X», la persona puede dejar de entrar, y con eso deja de ver su ahorro de emergencia, que es lo que la anima. En A, el ahorro (el chanchito que crece) queda a la vista aunque el mes esté en rojo.
- **Carga de lectura.** En D la pantalla muestra todos los grupos (casa, comida, transporte, familia, deudas, ahorro, gastos del año, te queda) más tres filas nuevas. Eso son más números a la vez que hoy. Las guías para baja alfabetización piden pocas opciones por pantalla y listas planas (Srivastava y otros, 2021, revisión de 20 años de literatura [R]; Medhi 2011 y 2013).
- **La primera vez, una pantalla que no armaste vos.** Si lo básico sigue siendo un solo número (decisión 5 de la síntesis), la pestaña D mostraría grupos vacíos o llenados por la app. Es la pantalla principal de una pestaña con datos que la persona no reconoce como suyos [I].
- **El nombre.** Perder «Tu plata», que es concreto y tico, por «Tu mes», que se pisa con «Hoy» (pregunta 5) [I].
- **Abandono:** no encontré ninguna cifra de abandono con método que sirva [NV]. Las de blogs («67 % en 30 días») ya se descartaron el 29.
- **Trabajo y riesgo técnico** [I]:
  - D mueve 3 tarjetas a filas con hojas y le hace hoja nueva al aguinaldo.
  - Obliga a revisar `botonestest`, `margenestest`, `v734test` (Tu plata) y el recorrido (los 2 consejos de la pestaña).
  - Más superficie para errores que A.

---

## (b) Veredicto

**Híbrido: se construye A para poder pasar a D, y se decide con la beta chica, antes de la beta amplia.**

Condiciones:
1. **Antes de construir**, se prueban los dos prototipos (A y D) con las 5–8 personas del plan de beta, con el método de la pregunta 6. Los criterios de la tabla de la pregunta 4 se escriben en el spec antes de la primera sesión (regla 1).
2. **Se construye A** con estas piezas:
   - una sola función del mes;
   - el contenido de la hoja como bloque que se puede dibujar como pestaña;
   - el id `savings` intacto;
   - el aguinaldo con hoja propia.
   Así D queda en renombrar y reordenar.
3. **La pestaña sigue llamándose «Tu plata».** «Tu mes» es el título de la tarjeta, y «presupuesto» va en el subtítulo para quien lo busque.
4. **Se pasa a D solo si pasan las dos cosas a la vez:**
   - A falla en encontrar el desglose (2 o más personas);
   - en casa, 3 o más de 5 abren el mes al menos una vez por semana, sin recordatorio.
   Y **no se pasa** si 2 o más no encuentran el ahorro en D o dicen que D les pesa.
5. **Si se pasa a D, que sea antes de abrir la beta amplia** (8–12 personas). Después cuesta más: hay que volver a aprender (el caso Snapchat, a otra escala).
6. **Si la prueba no alcanza para decidir** (empate o señales mezcladas), se queda A. Es lo más barato de revertir y deja el ahorro a la vista.

**Por qué no D de una vez:** no hay evidencia de que la gente vaya a abrir el presupuesto seguido. Además, D esconde el ahorro, que es lo que anima a nuestro público (avestruz), y las apps grandes van hacia «resumen adelante, detalle atrás» (YNAB 2025).

**Por qué no A a secas, sin preparar D:** A tiene un costo documentado (lo escondido se usa menos; la reseña de Spendee). Si la beta dice que el presupuesto es lo central, hay que poder moverlo sin reescribir.

---

## (c) Riesgos de cada una

| Riesgo | A | D | Cómo se baja |
|---|---|---|---|
| El presupuesto no se encuentra | **Alto.** Queda detrás de un toque; «lo escondido se usa menos» (NN/g 2016; Spendee 2021) | Bajo | A: la tarjeta muestra el número y nombra los grupos; prueba de primer toque |
| El ahorro, los gastos del año o el aguinaldo no se encuentran | Bajo (siguen como tarjetas) | **Alto.** Pasan a filas | D: filas con número y avance a la vista |
| Se siente como contabilidad | Bajo (un número y «Ver») | **Medio-alto** | D: pocos grupos, los vacíos no se muestran |
| Efecto avestruz (mes en rojo, deja de entrar) | Medio (la tarjeta en rojo, pero el chanchito sigue abajo) | **Alto** (toda la pestaña abre en rojo) | Texto honesto sin rojo (como hoy con el faltante); el ahorro a la vista |
| Pestaña larga | Medio (5 tarjetas, cerca de 2,5 pantallas) | Bajo-medio | A: juntar «Lo que te queda» y «Cuando te pagan» |
| Hoja dentro de hoja (3 niveles) | **Medio.** Desde el mes se abre lo básico partido | Bajo | Abrir desde la hoja solo hojas cortas, que vuelven a la anterior (como desde v7.29) |
| El nombre confunde | Bajo («Tu plata» no cambia) | **Medio** («Tu mes» contra «Hoy») | Probar el nombre en la sesión; subtítulo con «presupuesto» |
| Costo de cambiar después | Medio (si después hay que ir a D, se vuelve a aprender) | Bajo si se hace ahora; alto si se hace con la beta amplia | Decidir antes de la beta amplia |
| Trabajo y errores | Bajo-medio | **Medio-alto** (más pantallas y pruebas que tocar) | A preparada para D; pruebas existentes |
| Mismo número en tres lugares que se separan | Bajo con una sola función | Bajo con una sola función | La «una sola cuenta» de la síntesis del 29 |
| Evidencia de otros países | Igual en las dos | Igual | Lo que pese es la beta tica |

---

## (d) Fuentes evaluadas

**Guías y estudios de usabilidad** (NN/g es una consultora de EE. UU. que vive de vender cursos. Publica guías con estudios propios, casi siempre con sitios web y participantes de EE. UU.)
1. NN/g, «Progressive Disclosure», 2006. Opinión de experto. https://www.nngroup.com/articles/progressive-disclosure/ [V]
2. NN/g, «Information Scent», 2020. Guía. https://www.nngroup.com/articles/information-scent/ [V]
3. NN/g, «The 3-Click Rule for Navigation Is False», 2019. Guía; cita a Porter/UIE 2003 (44 personas, 620 tareas). https://www.nngroup.com/articles/3-click-rule/ [V]; el estudio de UIE [R]
4. NN/g, «Accordions on Mobile», 2015. Guía. https://www.nngroup.com/articles/mobile-accordions/ [V]
5. NN/g, «Beyond the Hamburger… Mobile», 2016. Estudio con 179 personas y 6 sitios. https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/ [V]
6. NN/g, «3 Common IA Mistakes», 2023. Guía. https://www.nngroup.com/articles/3-ia-mistakes/ [V]
7. NN/g, «Menu-Design Checklist», 2024. Guía. https://www.nngroup.com/articles/menu-design/ [V]
8. NN/g, «Tree Testing Part 2: Interpreting the Results». Guía; escala de Albert y Tullis. https://www.nngroup.com/articles/interpreting-tree-test-results/ [V]
9. NN/g, «Tree Testing». Guía. https://www.nngroup.com/articles/tree-testing/ [V]
10. NN/g, «Low Findability and Discoverability: Four Testing Methods». Guía. https://www.nngroup.com/articles/navigation-ia-tests/ [V]
11. NN/g, «Why 5 Participants Are Okay in a Qualitative Study, but Not in a Quantitative One». Guía. https://www.nngroup.com/articles/5-test-users-qual-quant/ [V]
12. NN/g, «Between-Subjects vs. Within-Subjects». Guía. https://www.nngroup.com/articles/between-within-subjects/ [V]
13. Medhi, Toyama, Joshi, Athavankar y Cutrell, INTERACT 2013. Revisado por pares; India; personas que no leen; lista contra jerarquía de 4 niveles. https://www.microsoft.com/en-us/research/publication/a-comparison-of-list-vs-hierarchical-uis-on-mobile-phones-for-non-literate-users/ [V resumen; PDF bloqueado]
14. Srivastava, Kapania, Tuli y Singh, CSCW 2021 (marco SARAL). Revisión de literatura más consulta a 20 profesionales; India. https://dl.acm.org/doi/10.1145/3449210 [R; 403]
15. Bailey y Wolfson, 2006–2009 (primer clic 87 % contra 46 %). Sin publicación revisada que haya podido ver; citado por Optimal Workshop y MeasuringU (empresas que venden pruebas de clic). [R]
16. Optimal Workshop, ayuda sobre tamaño de muestra (20 o más por prototipo). Empresa que vende la herramienta. https://support.optimalworkshop.com/en/articles/9679633 [R; bloqueado]

**Casos de apps** (fuentes de empresa o de prensa; ninguna publica retención)
17. YNAB, «We Renamed the Budget Tab to Plan», 21 de mayo de 2025. Empresa. https://www.ynab.com/blog/budget-tab-breakdown [R; 404 al abrirla]
18. Toolkit for YNAB, issue #3604, 16 de mayo de 2025. Pedido de un usuario, sin comentarios visibles. https://github.com/toolkit-for-ynab/toolkit-for-ynab/issues/3604 [V]
19. YNAB, «The Great YNAB Remodel», 15 de setiembre de 2025. Empresa. [V en el informe del 29; hoy da 404] Blog de accesibilidad de Rachele DiTullio sobre Home (setiembre de 2025) [R; bloqueado]
20. Monarch, «New mobile navigation», febrero de 2022. Empresa. https://www.monarch.com/blog/new-mobile-navigation [R; bloqueado]
21. App Store, EveryDollar: reseña del 7 de setiembre de 2022 y respuesta del equipo. Muestra que elige Apple. https://apps.apple.com/us/app/everydollar-budget-management/id942571931?see-all=reviews [V]
22. App Store, Spendee: reseñas de 2021 («presupuesto escondido», «Regret updating»). https://apps.apple.com/us/app/expense-budget-app-spendee/id635861140?see-all=reviews [V]
23. Snapchat 2018: MacRumors, 9to5Mac y Digital Trends, que citan el informe trimestral de Snap. Prensa. https://www.macrumors.com/2018/08/07/snapchat-redesign-millions-of-lost-users/ [R]
24. Mint → Credit Karma: Wikipedia (fechas) [V]; Bloomberg, abril de 2024 (titular) [R]; blogs de reseñas [R].
25. Mint 2022, el presupuesto pasa a una pestaña mensual: GOBankingRates y Tom's Guide. Prensa de consumo, con afiliados. [R; bloqueado]
26. Instagram 2023, quita Shop: TechCrunch y NBC. Prensa. [R]
27. Zeebox, pestañas contra menú escondido: Luke Wroblewski y Mobile Marketer. Anécdota de la industria. [R; original bloqueado]
28. Sedley y Müller, «Minimizing change aversion for the Google Drive launch», Google, 2013. Estudio de caso de empresa. https://research.google/pubs/pub41221 [R; bloqueado]
29. Interruptores de funciones: LaunchDarkly y Optimizely. Empresas que los venden. [R]

**Finanzas y comportamiento**
30. Olafsson y Pagel, «The Ostrich in Us», NBER w23945 (2017, revisado en 2023; publicado en Review of Economics and Statistics). Revisado por pares; Islandia; datos de uso de una app. https://www.nber.org/papers/w23945 [V resumen; las cifras del día de pago, R]
31. Sicherman, Loewenstein, Seppi y Utkus, «Financial Attention», Review of Financial Studies, 2016. Revisado por pares; inversionistas de EE. UU. [R]
32. CFPB, «Consumer insights on managing spending», 2017. Gobierno de EE. UU.; cualitativo. https://www.consumerfinance.gov/data-research/research-reports/consumer-insights-managing-spending/ [V]
33. CFP Board, encuesta de 2019 (sentirse con control si tenés presupuesto). Gremio de planificadores de EE. UU.; no vi el método. [R; bloqueado]
34. Encuesta de Capacidades Financieras de Costa Rica 2023 (CAF, SUGEF y OCF; 1.170 personas en persona; margen de 2,9 %). Oficial. [R; el PDF estaba bloqueado; la prensa en el informe del 29, V]
35. Banco Mundial, 2014, México y Colombia. [R; bloqueado]

**Descartadas:** blogs de herramientas con cifras de «benchmarks» sin método (cleverx, eleken, digia); el informe de Pendo sobre funciones que no se usan (sirve para SaaS de empresas, no para este caso); LendingTree (encuesta comercial de «gasto emocional», fuera de tema).

**Cálculo propio:** los intervalos de Wald ajustado de la pregunta 6 los calculé con la fórmula estándar (z = 1,96).

**Lo que es de EE. UU. o Europa:** casi todo. Lo único de Latinoamérica: la encuesta tica de 2023 (dice «plan», no «presupuesto») y la de México y Colombia (2014). Lo de India (Medhi, Srivastava) es de baja alfabetización, más extremo que nuestro público. **Nada** de esto se probó con ticos.

---

## (e) Cómo llegué aquí

- **Qué supuse:**
  - Que Homecoming hoy tiene muy poca gente usándola (testers, no una beta abierta). No lo verifiqué; lo deduzco del plan de beta, que sigue como propuesta. Si ya hay muchos usuarios, el argumento de «ahora es barato» se debilita.
  - Que la app no tiene analítica. Lo revisé en `app/index.html`: no hay (las coincidencias «gtag» son pedazos del arte en base64).
  - Que el presupuesto se mira unas cuantas veces al mes, no todos los días. Es la misma suposición del 29, y la beta la tiene que probar.
- **Qué pesé más:**
  - Los principios de NN/g sobre el rastro de información y los niveles, porque son lo único que habla directo de «qué va en el primer nivel».
  - Medhi 2013, por ser una comparación real de lista contra jerarquía con personas que la pasan mal con menús.
  - Olafsson y Pagel, porque habla de gente con deudas mirando (o no) su plata. Es lo que más me movió contra D.
- **Dónde tengo dudas:**
  - Los umbrales de la pregunta 4 son criterio mío, no salen de un estudio.
  - La cifra del día de pago (62 %) solo la vi en el resumen del buscador.
  - Muchas fuentes estaban bloqueadas: la mitad de los casos de apps son [R].
  - No encontré nada en español sobre la palabra «presupuesto».
  - Que D «esconde el ahorro» es una lectura mía de las maquetas del 29. Si en D las filas muestran el avance del ahorro con barra, el riesgo baja.
- **Sesgos que pudieron influir:**
  - La síntesis del 29 ya recomendaba A. Eso me empuja a confirmarla. Para compensar, busqué a propósito lo que cuesta A (Spendee, NN/g 2016, Zeebox) y lo puse en la tabla de riesgos con el mismo peso.
  - Prefiero lo que se puede revertir. Eso favorece A.
  - Las fuentes de UX son casi todas de consultoras o empresas que venden pruebas. Tienden a recomendar probar más.
- **Archivos relacionados:**
  - `/home/user/Homecoming/docs/investigacion/2026-09-29/presupuesto-donde-SINTESIS.md` (las cinco opciones y la maqueta);
  - `/home/user/Homecoming/docs/investigacion/PLAN-PRUEBAS-BETA.md` (bloque 4, criterios 10.2, regla de contar personas; aquí se meterían las tareas de la pregunta 6);
  - `/home/user/Homecoming/app/index.html` (`vSavings`, `moneyTop`: la pestaña Tu plata).
