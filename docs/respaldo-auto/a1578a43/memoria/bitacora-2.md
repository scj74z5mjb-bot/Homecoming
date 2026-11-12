# Bitácora de Homecoming · segunda parte (30 set 22:00 UTC – 2 oct 2026)

## Cómo leer esta parte

- Cubre desde el 2026-09-30 a las 22:00 UTC hasta el 2026-10-02 a las 09:37 UTC, donde termina el registro.
- Las horas van en UTC, como en el registro. Costa Rica es UTC−6. Las 22:00 UTC son las 4:00 p. m. ticas.
- Fuentes: la conversación limpia entre Wilmer y Claude, los dos resúmenes de compactado (30 set 22:23 y 1 oct 22:54), el `git log` con fechas, y el repo (`CLAUDE.md`, spec 6l, `docs/investigacion/2026-10-01/v751/`, `docs/investigacion/2026-10-02/prototipo-6l/`, `docs/propuestas/2026-10-02-colones-dolares.md`).
- Las citas de Wilmer van entre «» tal como las escribió, con sus faltas y su mezcla de español e inglés. No se corrigen.
- No hay montos de la familia de Wilmer. Donde el registro trae «[monto del ejemplo]» o «[Excel privado…]», aquí no se reconstruye nada.
- No se cita la línea `const WEBP=` de `app/index.html`.

### Glosario rápido de esta parte

| Cosa | Qué es |
|---|---|
| `claude/dreamy-faraday-wt46rh` | La rama de trabajo. Netlify no la publica. |
| `main` | La rama que publica Netlify. Sigue en v7.16 (caché `homecoming-v7.16`). Nada de esta parte llegó ahí. |
| PR #1 | https://github.com/scj74z5mjb-bot/Homecoming/pull/1. Nunca se fusiona. |
| `proto/union` | El prototipo 6l unido con v7.51. Al cierre, en `d6efcec`, caché `homecoming-v7.53`. |
| `proto/tour` | El arreglo del recorrido que se corría al bajar. Unido a `proto/union` en `4a6536e`. |
| `proto/anillo` | La animación del anillo de «Debés en total» (`fbb7d2e`). Unido a `proto/union` en `d6efcec`. |
| Abanico | La página con las seis propuestas de simplificación. https://claude.ai/artifact/6bbHrxc6VnHYDEmVcHSuRe |
| Voces | La página del presupuesto A contra D, rondas 1 y 2. https://claude.ai/artifact/6ppsezodMUVsdcLKcfsiYF |
| Prototipo | El prototipo 6l funcionando, para el iPhone de Wilmer. https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx |
| Resultados | La página de resultados del prototipo con 10 personas y 8 adversarios. https://claude.ai/artifact/BZButdaEDYUjUm6kB3gnjf |
| Spec 6l | `docs/HOMECOMING-v7-SPEC.md`, sección «Simplificar: decisiones de Wilmer sobre el abanico». Subsecciones A a I. |
| T1, T2 | La beta tester real de Wilmer (62 años, renta) y su hija (30, muchas minicuotas), simuladas por agentes. T1 tiene base en el relato de Wilmer; T2 casi no. |
| Workflow | La herramienta de Claude Code que corre muchos agentes. En este contenedor corren 2 agentes a la vez (4 procesadores menos 2). |

### Estado al empezar esta parte

Lo que ya existía a las 22:00 UTC del 30 de setiembre (viene del primer resumen compactado):

- **v7.50** estaba en la rama: 14 arreglos de campos con letras y números raros, prueba `campostest.py`.
- **Simplificar, fases 1 a 3** ya corridas. Medición: 553 palabras antes de hacer nada, 89 % del texto bajo 16 px, 66–80 % en gris, Hoy de casi 4 pantallas a 320, Progreso de 8 a 10. El abanico (`docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md`) tenía seis frentes, cada uno con opciones, y siete decisiones para Wilmer.
- **La palabra que dirige la simplificación es «intuitivo».** La eligió Wilmer después de la sesión con su beta tester real.
- **Dos workflows corriendo:**
  - v7.51: arreglos de código de las revisiones R1–R10, de la prueba en inglés y de la verificación de v7.50 (script `homecoming-v751-wf_781f4aea-675.js`, tarea `wlf2tlft0`).
  - Presupuesto, ronda 2: reparar el prototipo del presupuesto, verificarlo contra la app y volver a correr las personas (script `homecoming-presupuesto-r2-wf_ce1c35dc-c66.js`, tarea `wsv65m90j`).
- **Wilmer había reclamado:** «lo que no entiendo es por que me contradecís El problema no era «demasiado texto». literalmente la tester y yo lo vimos, necesito que me confirmés si tomaste tus decisiones en base a tu contradicción o en lo que te dije».
- **Y había pedido:** «También quiero que en paralelo corramos otra vez con todos los personajes incluidas mis primeras testers - tenés que crearlas - la parte del presupuesto, no sin antes reparar todos los errores. me confirmás?».

---

## 2026-09-30 (desde la noche)

### 22:14 · Claude responde el reclamo de «demasiado texto»

**Qué pasó.** Claude había escrito «el problema no era demasiado texto». Wilmer lo vio como una contradicción con lo que él y la tester vivieron.

**Qué respondió Claude:**
- Le dio la razón. La frase fue suya, no de los datos.
- Los números dicen que sí hay demasiado texto: 553 palabras antes de hacer nada, Hoy de 4 pantallas, Progreso de 10, elegir camino con hasta 445 palabras.
- Lo que quiso decir, y dijo mal: las frases sueltas son cortas (7 palabras en promedio). Recortar palabras sin cambiar también el orden, la letra, el gris y los nombres no alcanza.
- Las decisiones no salieron de esa frase. Las opciones del abanico recortan entre 60 y 90 % del texto (Hoy 171 → 56 palabras, Progreso 568 → 43, elegir camino 178 → 44, Ajustes 308 → 74, primer uso 553 → 203).
- De dónde vino la mala frase: el escéptico de la fase 2 dijo que ningún informe tenía un número defendible de palabras por pantalla, y el medidor dijo que las frases eran cortas. Claude lo comprimió mal en «no es el texto».
- Agregó en la página del abanico un recuadro «Sobre demasiado texto» con los recortes de cada opción.

**Lo que confirmó del presupuesto, ronda 2.** Un solo workflow, en este orden:
1. Reparar el prototipo del presupuesto (`prueba2`). Una fila de tarjeta que estaba fija pasa a calcularse como en la app. El aguinaldo sale con la regla real. Las filas muertas abren una hoja mínima o se dibujan como texto. Se quitan «Por quincena», «6 meses» y «En pareja PRO», que no existen en la app. El título del período se copia de la app. Ningún número fijo que en la app salga de una cuenta.
2. Los textos de la app real que la gente criticó («mínimos», «+ … más», los dos nombres del ahorro) se quedan como están. Son hallazgos legítimos sobre la app, no errores del prototipo.
3. Un verificador compara el prototipo con la app, número por número, con Playwright. Si no aprueba en 3 rondas, las personas no corren.
4. 36 personas con las mismas 8 tareas de la ronda 1: las 34 de antes más T1 y T2.
5. Síntesis contra la ronda 1.

**Dudas que dejó escritas:** T2 es una persona que nadie observó; su resultado dice tanto del modelo como de ella. Las 8 tareas tienen defectos conocidos («vence el 20», «salario el 24»), pero se dejaron iguales para poder comparar.

### 22:31–22:40 · «el artefacto no me deja ver las fotos, rebuild ffs»

**Qué pidió Wilmer:** «el artefacto no me deja ver las fotos, rebuild ffs» y, según el segundo resumen, «O sea necesito que tengan scroller y zoom, por que si lo hago con el navegador no sirve».

**Diagnóstico de Claude:** las imágenes sí estaban publicadas. El visor las encogía para que cupieran enteras, y el zoom del navegador no funciona dentro del artefacto.

**Qué se hizo:**
- Las 35 capturas se convirtieron a WebP (calidad 84, 860 px de ancho) y se incrustaron en la página. La página pesa 5,7 MB.
- Visor propio: abre a lo ancho, se desplaza con el dedo, zoom con pellizco, doble toque y botones − / + / Ajustar, hasta 500 %.
- Probado en Chromium a 430 y 1200 px. No en iPhone.
- Mismo enlace: https://claude.ai/artifact/6bbHrxc6VnHYDEmVcHSuRe (versión 2).
- Generador en el scratchpad: `abanico/build.py`, `visor.js.tpl`.

**Reinicio del contenedor a las 22:35.** Murieron los dos workflows y una prueba de fondo.
- v7.51 se relanzó y retomó bien desde la caché.
- El del presupuesto se relanzó sin el parámetro de las 36 personas y murió con `args.personas undefined`. Wilmer mandó una captura: «what happened here?».
- Claude lo explicó como descuido suyo: el resumen no guardaba con qué parámetros se lanzó. Recuperó los parámetros del propio script y lo relanzó. Solo se había empezado el agente reparador, así que no se perdió trabajo.

### 22:46–22:59 · ¿Agentes para probar las opciones del abanico?

**Qué preguntó Wilmer:** «ya se ven, quiero saber que posibilidad hay en que podamos poner agentes a testear las opciones que me diste en abanicos?».

**Qué propuso Claude:**
- Lo hecho en la fase 3 era juicio, no prueba: dos perfiles simulados y un crítico miraron capturas y opinaron.
- Lo que sí sirve, en orden: prueba de tareas ciega con acierto medible; los mismos perfiles del presupuesto; la página entera junta y no cada frente aislado; adversarios que buscan dónde se rompe cada opción.
- Lo que no sirve: no sustituyen a personas reales. Son el mismo modelo. El resultado de T2 es en parte inventado. Las maquetas son estáticas.
- Costo estimado: 40–50 agentes, varias horas, después de que terminen los dos workflows.

**Qué decidió Wilmer:** «no, esperemos, estoy leyendo el abanico, estoy viendo todo». Claude no lanzó nada.

### 23:13–23:17 · Los skills y `/code-review`

**Pregunta de Wilmer:** «when you run something does it pass through your skills or do I have to engage with them?».

**Respuesta de Claude:**
- Los skills no se aplican solos. Claude ve una lista con nombre y descripción y decide si carga uno. Wilmer puede forzarlo con `/nombre`.
- Lo único automático: `CLAUDE.md` entra en cada turno (también a los agentes) y el hook de parada que avisa de archivos sin commit.
- En la sesión se habían cargado `artifact-design`, `dataviz`, `workflow-authoring` y `update-config`. No se usaron `code-review`, `security-review` ni `simplify`. Los arreglos de v7.50 los revisaron agentes con instrucciones escritas a mano.
- Los agentes de los workflows reciben `CLAUDE.md`, pero no cargan skills si no se les dice.

**«pros y cons de usarlo?»** Claude comparó `/code-review`:
- A favor: procedimiento fijo, menos falsos positivos por la verificación adversarial, barato frente a 10 revisores, lee el diff real, deja rastro con archivo y línea.
- En contra: sigue siendo el mismo modelo; es genérico y no conoce las decisiones del spec; busca bugs, no si algo es intuitivo; con un diff grande se diluye; puede sugerir cosas que rompen reglas del proyecto (lookbehind, paridad de idioma); riesgo de volverse sello.
- `security-review`: útil una vez sobre el respaldo cifrado antes de ofrecer «Conectar otro teléfono». `simplify`: evitarlo en un `index.html` de 5 MB.
- Recomendación: `/code-review` en nivel alto sobre v7.51 antes del push, por grupo de commits, sin `--fix`, y filtrar los hallazgos contra el spec antes de enseñarlos. No ponerlo como regla todavía.

**Qué decidió Wilmer:** «ok te tomo tu lo que haria yo, a ver que tal sale». Claude lo anotó en la tarea para que sobreviva a un compactado.

**Pendiente al cerrar el día:** la v7.51 y el presupuesto ronda 2 siguen corriendo. Wilmer lee el abanico.

---

## 2026-10-01

### 00:05 · Las decisiones de Wilmer sobre el abanico

Es el mensaje más importante de esta parte. Wilmer leyó todo el abanico con las capturas y decidió frente por frente. Mandó además una captura (imagen 17). Sus palabras, por frente:

**F1, la letra:**
- «F1 - hagamos la de los tres tamaños, definitivamente es la mejor».
- «eso sí dejemos lo del 20% de interés en esa parte del cálculo, hay personas como los contadores o IT que son mas picky con sus números entonces no puedo simplemente pretender que TODXS van a entender, las curvas pueden ser más empinadas para unos que para otras».
- Sobre la bienvenida: «Se va a perder la casa? Creo que tres preguntas sigue estando bien o que le preguntemos a la persona como se llama cuando ya va a llegar a hoy?».
- «la casa me gusta mucho y su animación».
- Sobre los skills: «pensemos con los skills que tenemos y carguemos todo, para algo los subi, agrega a mi MD que siempre quiero que usemos los skills que tengamos o eso lo difieres con el contexto?».

**G0, los nombres:** «hagamos esto quiero ver que tal se ve y probarlo en mi teléfono».

**D1, cuota o mínimo:**
- «No se puede hacer más dinámico? que si se toca préstamo cambie a cuota y que si se elige tarjeta cambie a mínimo?».
- Preguntó qué se contradecía en D1-A.
- Cambios de texto: «cambiemos el wording de tu pago a deudas, en la parte de tus cuota suman, sería mejor tus pagos suman x monto al mes. cuanto más podés pagar».
- «Dejemos la palabra de día de pago, es fácil de entender».
- «En todas reciben su cuota, creo que suena mejor todas reciben sus pagos. cuando una se termina, va a la siguiente».
- «y arriba cambiemos que despues de en pagas x al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes».
- Para Tu plan: «suena mejor: - Tus pagos - El extra - Tus pagos mensuales con el extra. Decime si extra está bien o si hay un wording distinto que podamos poner».

**D2-A, las horas:** «me gusta pero si quitemos las horas en la parte de la tarjeta de deudas, mejor que solo esté una parte, siento que decimos las horas mucho por todo lado, tal vez solo dejarlo en una parte, entiendo que es la voz de la casa, pero quiero evitar que sea repetitivo, por ejemplo en progreso está súper».

**D3-A, sin apodos:** «Es la que gana pero quiero que intentemos reducir estas cantidades de texto o evitar tanta competencia, o sea mira hay 5 párrafos con tamaños de fonts diferentes. O sea hay que decirle a la gente con ejemplo que no tengan que ponerse a pensar tanto. Niña pochita. Lo mismo pasa con el otro texto, o sea como que 1000 que debes, la tarjeta cobra el doble? la gente quiere ejemplos simples y reales. parcialmente empezó bien, me perdiste en la explicación».

**Puerta única:** «tamos bien, por ahora».

**Hoy A:** «es la que me gusta, aunque pensemos en rediseñar como podemos posicionar el me cayó plata extra, no me gusta que se pierda, que podemos hacer? donde puede estar? Tal vez que aparezca una vez que le den a ya pagué, pero que pasa si nunca lo tocan? no sé, me pone a pensar».

**Progreso B:** «Lo unico que no entiendo es: La regla «los 2 que siguen» no existe (7 grupos en paralelo): sin ella no se construye. explicame».

**Camino C:** «me gusta, solo quiero ver si puedes darme tres opciones de rediseño para esa opción quiero saber que otras vistas podemos construir. dime que era esto de: Debe respetar 6e7 A al revisar».

**Ajustes B:** «Aunque quiero tomar el mismo approach del camino C, ver opciones».

**C, bolsa de plata:** «decidido, solo que quiero que lo hagamos dinámico, o sea, si yo escojo un YEN o un YUAN o un DOLAR o un EURO, que cambie conforme el tipo de moneda. los pequeños detalles realmente IMPORTAN».

**A, «Compra a cuotas»:** «me gusta, pensemos igual que progreso B o camino C, dame tres rediseños. solo que eso de se te cae una, pésimo wording, o sea dame otras palabras, otras opciones, tal vez terminas una o este mes ya se va, algo así, piensa y dame opciones».

**El encargo final:** «Construí todo lo que te dije, quiero que una vez esté listo, lo pasés por agentes, las dos beta testers y cherry pickea los otros 8. al final quiero otro artifact para ver que dijeron los agentes y también quiero probar ese prototipo, que esté funcional por favor».

### 00:06–00:16 · Spec 6l, regla 11 y pausa

**Qué hizo Claude antes de la pausa:**
- Releyó el abanico completo.
- Escribió el **spec 6l** con las decisiones frente por frente, los textos cambiados, lo que Wilmer todavía elige y cómo se prueba. Commit `7e2ce8c` (00:12), subido a la rama.
- Agregó la **regla 11 a `CLAUDE.md`**: los skills se usan; antes de cada entregable se revisa la lista, se cargan los que aplican y se dice cuáles se usaron. Respuesta a la pregunta de Wilmer: una regla fija es mejor que dejarlo al contexto, porque al contexto se le olvida. Lo que no sirve es «cargar todo»: hay skills de PowerPoint o Excel que no pintan nada aquí.
- Arrancó el workflow del prototipo, en dos carriles en paralelo, con adversario por paso y maquetas de las tres opciones de Camino C, Ajustes y compra a cuotas.

**Pausa.** Wilmer pidió pausa («hagamos una pausa», según el segundo resumen). Claude detuvo los tres workflows (v7.51, presupuesto ronda 2 y el prototipo) para que no gastaran el límite. Lo interpretó como detener también lo de fondo, igual que la vez anterior.

**Lo que Claude dejó dicho para cuando volvieran** (y que el spec 6l ya recoge):
- **«Los 2 que siguen» de Progreso B:** los 26 logros van en 7 grupos en paralelo, no hay un orden único. La regla escrita: los dos logros no ganados más cerca de ganarse, sin contar las sorpresas.
- **Qué es 6e7 A:** al revisar un plan ya armado arranca el camino que ya tenías, no el sugerido. Si no, revisar el plan le cambia la plata a la persona sin que lo pida.
- **Qué contradecía D1-A:** llamaba «cuota» a la tarjeta, contra 6e9 A. La versión dinámica de Wilmer es justo 6e9 A.
- **Palabras para «extra»:** «Lo de más», «El empujón», «El extra». «Extra» ya está reservada para «Me cayó plata extra».
- **Dónde va «Me cayó plata extra»:** recomendó una fila-puerta chica bajo el pago, siempre visible.
- **Frases para «se te cae una»:** «Este mes terminás una: Zapatos», «Zapatos: última cuota este mes», «Una menos este mes: Zapatos», «Este mes cerrás Zapatos».

**00:16 · Timer.** Wilmer: «y retomemos en 1hr y 35 min. pon un timer, estamos cerca de que se interrumpa por limite». Claude programó un recordatorio para la 1:52 UTC (7:52 p. m. ticas) con la herramienta de mensajes diferidos, que sobrevive a reinicios.

### 01:54 · Se retoma a la hora pactada

- El temporizador disparó a la 1:52 UTC. Claude relanzó los tres workflows desde la caché.
- Presupuesto ronda 2: 13 de 36 personas ya hechas.
- Prototipo: los dos carriles no tenían commits todavía. Claude limpió sus copias para que cada constructor arrancara limpio.

### 02:01–12:09 · El prototipo se construye en dos carriles

Commits de los agentes en las ramas del prototipo (después llegaron a `proto/union`). Los hitos:

**Carril 2** (puerta única, Ajustes B, bolsa, Camino C, compra a cuotas, primer uso):
- `3578a4c` Puerta única: fila azul de 44 px con flecha.
- `6bc18a4` Ajustes B: idioma y tema arriba, un solo «Guardar», dos puertas «Tu respaldo» y «Más».
- `4f66906` Bolsa de plata con el símbolo de la moneda.
- `95aaa4c` Camino C: el paso 4 sugiere una deuda, dice por qué en plata y pide un sí.
- `afaf6f3` Compra a cuotas: tercer tipo de deuda con tres cajas; saldo = cuota × cuotas; tasa 0.
- `dc272ce`: el motor no manda lo de más a una compra a cuotas mientras haya una deuda con interés. `mathcheck` con 88 escenarios de cuotas.
- `0eed6bf` Nuevo ejemplo «Compras a cuotas».
- `27ab514`, `a0a9e2a`, `1e9a05c`, `a5db5c3`, `5318fc2`: primer uso en español con «English» a un toque, el nombre sale de la bienvenida, la pregunta 3 sin «salario neto», «Más abajo», prueba `primerusotest.py`.
- `46e3364` Recorrido: no se cierra al tocar afuera y vuelve si se cerró a medias.

**Carril 1** (letra B, nombres G0, Hoy A, Progreso B):
- `409ed07` Letra B: 14 rótulos, 17 lectura, 22 títulos; nada bajo 14 px; gris solo en rótulos.
- `98e924a` La nota del interés supuesto: «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.»
- `062f828` Un nombre por cosa (G0).
- `f4ceb63` «Cuota» o «mínimo» según el tipo de deuda (D1 dinámico), con `payKey()`. Tu plan con tres filas.
- `7c97d60` Las horas solo en dos lugares: el número grande de Hoy y Progreso.
- `22536ed` Sin apodos: se van «bola de nieve», «avalancha», «camino» y «Orden de ataque».
- `cf5fc49` Hoy A, «primero el pago», con la fila-puerta «¿Te cayó plata extra?».
- `6a24586` El nombre al llegar a Hoy, en tarjeta chica.
- `bdf704f` Progreso B, «corto a la vista».

**Hallazgos de los adversarios durante la construcción** (algunos):
- El adversario de Camino C encontró un bloqueante: la regla «da igual por cuál empecés» escondía ahorros reales en algunos casos. Se arregló con `4c7f21a` (el motor puede contar en qué orden ataca cada camino, `opts.seq`, sin cambiar números; `mathcheck` lo compara) y `de12e41` («el mismo orden» solo cuando los dos caminos atacan igual y la diferencia es menor de una hora; nunca se esconde un ahorro).
- Varios textos en inglés: «extra» quedó solo para «Extra money came in»; lo de más es «what you add on top».
- `ab01c7b` revirtió un `text-wrap: balance` que partía mal frases a 320.

**Presupuesto, ronda 2: terminó a las 03:39.** Ver más abajo.

### 03:36–03:39 · Resultado del presupuesto, ronda 2

Página de voces rehecha con las dos rondas, en el mismo enlace: https://claude.ai/artifact/6ppsezodMUVsdcLKcfsiYF (botones «Ronda 2» / «Ronda 1»). En la rama: `docs/investigacion/2026-09-30/presupuesto-r2/` (commit `9666926`).

**Lo que pasó al reparar el prototipo:**

| | Ronda 1 (con errores) | Ronda 2 (reparado) |
|---|---|---|
| Prefieren D | 27 de 34 | 13 de 36 |
| Prefieren A | 7 | 23 |
| «Por poco» | 4 | 34 de 36 |

- 18 de las 34 personas repetidas cambiaron de bando.
- **Lectura de Claude:** eso no dice que gane A. Dice que la preferencia simulada es frágil y no sirve para decidir A contra D. Entre los perfiles de la beta queda 9 a 7, empate.

**Lo que sí se sostiene** (el texto de la ronda 2 es el de la app palabra por palabra):
- «Vence el 20» con fecha 30 confunde a 36 de 36. La app no dice el mes ni si ya pasó.
- El ahorro con dos nombres («Apartá para imprevistos» y «Ahorro de emergencia»): 30 de 36. La fila del ahorro apartado se lee como el total.
- «Según el plan» y «mínimos»: 11 personas dejan a medias «¿cuánto va a las deudas?».
- 15 de 36 piden que la app les diga qué hacer con lo que queda. Los corporativos quieren anotar gasto real (18 de 20).
- Dos cosas del diseño del prototipo: dos pantallas llamadas «Tu mes» (35 de 36) y la fila con cuadrito de A.

**T1 y T2 (simuladas):** las dos eligieron D por poco, las dos leyeron mal el ahorro, las dos preguntaron «¿cuál plan?», las dos quieren una orden para hoy. Lo que más le costó a la tester de verdad (bienvenida, 3 preguntas, recorrido, Armá tu plan) no entraba en estas 8 tareas.

**Recomendación del sintetizador (decide Wilmer):** no decidir A contra D con esto. Primero arreglar en la app lo que falla igual en las dos («vence el 20» con mes, un solo nombre del ahorro, «según el plan» explicado, el aguinaldo del ejemplo distinto del salario). Si se construye algo: A con la lista de D arriba («Te llega al mes»), una sola cosa llamada «Tu mes», el ahorro como tarjeta a la vista. Preguntar a 5–8 personas reales solo tres cosas: el nombre de la pestaña, «¿cuánto llevás ahorrado?» y «¿qué tocás mañana?».

**Skills:** `artifact-design` y `dataviz` (un color por ronda, número al lado, sin eje). `docs` no aplicaba porque Wilmer pidió página.

**Dudas de Claude:** dos etiquetas cambiaron de sentido entre rondas; los datos de ejemplo inflan dos quejas; el reloj fijo hace que «vence el 20» salga en pasado para todos. Y el mismo sistema hizo el prototipo, lo reparó, hizo de 36 personas y sintetizó.

**Decisión pendiente:** Wilmer no decidió nada sobre el presupuesto en esta parte. Desde antes había dicho «Pongamos pausa en el presupuesto porque no lo he analizado».

### 05:02–06:52 · Límite de sesión

- A las 05:02 llegó el límite de sesión: «resets 6:50am (UTC)». Wilmer mandó «Continue from where you left off.» tres veces mientras seguía el límite.
- A las 06:52 Claude relanzó los dos workflows que quedaban (v7.51 y prototipo). Revisó la hora antes: 2 minutos después del reinicio del límite.
- **Estado del prototipo antes del corte:** 3 de 8 pasos cerrados con su adversario de acuerdo (letra B; nombres G0 con cuota/mínimo y horas solo en Hoy y Progreso; Ajustes B con puerta única y bolsa). Hoy A, compra a cuotas y Camino C a medias.
- **v7.51 quedó cortada justo antes de integrar.** La verificación de v7.50 encontró dos fallos nuevos de v7.50: los emojis compuestos se partían al limpiar nombres, y un pago con tres decimales que pasa del saldo se rechazaba sin decir nada. También encontró que «1.000,000» se lee como ₡1; arreglarlo cambia lo que se ve y espera decisión.
- **Lección anotada:** los dos workflows juntos llenaron el límite en unas 3 horas. Si se repite, correrlos uno detrás del otro, con el prototipo primero.

### 07:28 · «estoy perdido, esto por que no corre»

Wilmer mandó una captura de la pantalla de workflows con dos filas quietas.

**Explicación de Claude:**
- Esas filas no estaban trabadas: estaban en fila esperando turno.
- El contenedor tiene 4 procesadores. La herramienta deja correr procesadores − 2 = 2 agentes a la vez por workflow. Con dos workflows abiertos, 4 agentes.
- Revisó que los 4 agentes activos hubieran escrito en el último minuto y medio.
- Las dos filas eran los verificadores «refutar» de R4-03 y R2-08, que esperaban un lugar libre.
- No conviene subir el límite: más agentes con Playwright a la vez se estorban.
- La pantalla de `/workflows` no distingue «en cola» de «trabado». Si una fila sigue igual más de una hora después de que su agente anterior terminó, sí hay algo raro.

### 12:18–15:00 · v7.51 entra en la rama local

El integrador del workflow metió los arreglos uno por commit (`2109ddd` a `67d7f8b`). Cierre: `docs/investigacion/2026-10-01/v751/CIERRE.md`.

- 39 ids: 38 arreglos de código y A5b (el plan de pruebas con personas al día, solo documento).
- A4 quedó fuera: ya estaba resuelto por `792bd49` (la espera de 250 ms en `presupuestocheck`).
- Un arreglo de redondeo (MATH-REDONDEO) quedó fuera: su adversario encontró «101 % del camino» en dólares. La sugerencia quedó en el scratchpad.
- Prueba nueva `pruebas/v751test.py`: 38 de 38. Las mismas 38 fallan contra v7.50.
- Suite de 24 pruebas, todas con 0. `stktest` fallaba por depender de la fecha; se arregló aparte (`eb91fe0`, reloj fijo).
- Idioma: 784 = 784 claves.
- Commit de versión `67d7f8b` (15:00). El caché ya estaba en `homecoming-v7.51` desde `7120610`.
- También `palabras-ticas.md` (A5: cómo dice la gente en Costa Rica «mínimo», «cuota», «saldo», «tasa»).

### 15:09 · `/code-review` sobre v7.51 y lo visible que se coló

**Lo que dijo Claude, sin hacer push:**
- El `/code-review` en nivel alto dio 10 hallazgos. Los más serios: el historial de Progreso podía mostrar «NaN de undefined»; después de «Ya pagué», con versión nueva esperando, la app podía recargarse antes de mostrar que el pago contó; «Ya lo pagué» de un gasto del año podía quedar sin respuesta si el otro teléfono lo borró.
- Lanzó un verificador por hallazgo (lo reproduce en Chromium, lo compara con v7.50 y prepara parche si es real) y un crítico para lo que la revisión no miró (pruebas viejas ajustadas y los 21 commits hechos a mano).
- **Siete arreglos cambian algo que se ve.** Entraron en la tanda que Wilmer lanzó como «sin cambio visible», pero no lo son:
  - R7-06: la hoja de abajo se oscurece con una confirmación abierta.
  - R2-04: «vence el 31» en setiembre dice «vence el 30».
  - R2-08: el paso «Tu aguinaldo» vuelve cada año.
  - R2-09: el historial dice «15 de septiembre de 2026». Choca con la decisión pendiente entre «setiembre» y «septiembre».
  - EN-05-T3: las etiquetas de los stickers de código con letra más chica en formas angostas.
  - R6-08: al instalar en Android, la descripción sale en español.
  - R9-01: la app se recarga sola al volver si hay versión nueva y no hay nada abierto.
- **Desvío del acuerdo, dicho por Claude:** corrió `/code-review` sobre todo el rango, no por grupo de commits como habían quedado. Razón: los arreglos se tocan entre sí y por partes se pierden esos cruces. Lo compensó con el crítico.

### 15:09–15:10 · El push de los 42 commits

- El hook de parada pidió: «There are 42 unpushed commit(s)… Please push these changes».
- Claude empujó los 42 commits de v7.51 a la rama de trabajo, minutos después de decir que no lo haría.
- **Explicación que dio:** el chequeo lo pedía y el contenedor ya se había reiniciado dos veces. La rama no se publica en Netlify ni se fusiona. Nada llega al teléfono sin aprobación.
- Ofreció dejar escrito en `CLAUDE.md` que avisa antes de empujar. Wilmer no respondió a eso en ese momento.
- Ver «Errores y lecciones»: es el primer caso del patrón «actuar sin preguntar cuando hay miedo de perder trabajo».

### 17:18–17:57 · Verificación del `/code-review` y cierre del prototipo

**Prototipo:** terminó la construcción de los 8 pasos y la unión de los dos carriles (`10f023c`, 16:02). Quedaban dos errores de fechas en compras a cuotas:
- Con una deuda en cero este mes, el paso 5 decía «Terminás todo en noviembre» cuando terminaba en octubre.
- Con la última cuota pagada a medias, Hoy decía «este mes terminás una» y la hoja decía el mes siguiente.
Claude lanzó un workflow de cierre con adversario. Razón: las fechas son matemática, y una persona simulada que ve dos meses distintos arruinaría la prueba. Commits `787429d`, `eab1ffc`, `15e1df0`, `2d409ae`.

**Los 10 hallazgos del `/code-review` resultaron reales.** Los verificadores los reprodujeron todos contra v7.50.
- 8 arreglados, un commit cada uno, sin cambio visible: `d6ae5c8` (F1, «NaN de undefined»), `488e5d4` (F2, el foco vuelve al botón con teclado), `fc2ee6f` (F5, las horas ruedan una vez por pago), `40e81c8` (F6, «Ya lo pagué» y plata extra de algo que quitó el otro teléfono cierran la hoja), `2b2c90b` (F8 y C1, la recarga sola espera el aviso del pago y no corta el recorrido), `1c4a091` (F10, la medida de los stickers se guarda), `bdc8fe4` (F3 y F4 juntos: el cambio de día no prende relojes de más ni borra lo que estás escribiendo).
- **C1, bloqueante del crítico:** si llegaba una versión nueva durante la bienvenida, la recarga sola borraba el recorrido de la primera vez para siempre. Cerrado con F8.
- **2 esperan a Wilmer porque cambian lo que se ve:** F7 (al volver de una hoja hija, «Hasta que te paguen» aparece arriba y no donde estabas; ya pasaba en v7.50) y F9 (pegar un IBAN en «Monto total pagado» no hace nada y no avisa; pide texto nuevo).
- **Costo de la recarga sola (C2):** si llega versión nueva mientras armás el plan, al terminar caés en Hoy y no en Deudas, y se corta «Tu plan está listo». No se pierde dato. Va con la decisión de R9-01.

**Tropiezo de Claude:** la primera vez corrió la sonda del crítico con la variable equivocada (`APP` en vez de `APPDIR`). Probó la app vieja y pareció que el arreglo no servía. Lo vio al leer el código de la sonda.

**17:56–17:57:** el hook pidió push de 7 commits. Claude empujó antes de que terminara la suite completa. La suite corrió después sobre `bdc8fe4`: 24 de 24 con 0, cada `false` es esperado, `mathcheck` 240 + 400 sin diferencias, `v751test` 38 de 38.

### 18:28–19:12 · Informes a docs, spec 6l F y el prototipo publicado

- `53b78a4` (18:29): `docs/investigacion/2026-10-01/v751/` con LEEME, CIERRE, palabras ticas, verificación de v7.50, F1–F10 y el crítico.
- **Plan del siguiente workflow** (escrito a las 18:31, lanzado a las 19:10): juntar v7.51 con el prototipo con adversario; subir versión y correr la suite; **diez personas** con 11 tareas cerradas, teléfono en inglés y sus propios números; un adversario por frente; repetir la medición de la fase 1 antes y después.
- **Las 10 personas:** T1 y T2 más 8 escogidas: Doña Ligia, Doña Carmen, Doña Rosa (sin salario), Josué (lee poco), Valeria (tasa cero), Sofía (paga mínimos), Carlos (contador) y Andrés (TI). Claude escogió a Carlos y Andrés por lo que Wilmer dijo de los exigentes con sus números. Perfiles en `docs/investigacion/2026-10-02/prototipo-6l/workflow/personas10.json`.
- **19:09:** el cierre del prototipo terminó limpio: adversario sin bloqueantes, suite 25 de 25. Antes de unir, Claude anotó en el spec las reglas nuevas que salieron al construir (regla 1): **spec 6l F**, commit `ae87402`. Entre ellas: una deuda en ₡0 ya terminó; un pago a medias deja el resto para el mes que viene; la cuota del mes queda pendiente hasta que se anota (marcado como SUPUESTO 33 porque cambia también tarjetas y préstamos); orden fijo en Hoy; Ajustes dice «Lo que te llega al mes» en vez de «Salario neto al mes»; ordinales en inglés.
- **19:12, prototipo publicado:** https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx (versión 1, armado desde `2d409ae`, antes de unir v7.51).
  - Página envoltorio con una barra «Prototipo · no es la app publicada…», un botón «Empezar de cero» y un iframe con `app.html`.
  - Sin service worker (el visor no lo permite) ni manifiesto. Por eso no funciona sin internet.
  - Lo que anote Wilmer ahí vive aparte de su app.
  - Para verlo con datos: Ajustes → Más → Datos de ejemplo, incluido el nuevo «Compras a cuotas».
  - Probado en Chromium en un iframe aislado a 430 y 320.
  - Scripts en el scratchpad: `proto/pub/build.sh <ref>` y `_probar.py`.
- **Lo que a Claude no le gustó y dijo:** en Hoy, la pastilla «Más abajo» tapa la línea «Toca pagar el…» debajo del monto. Los adversarios la dejaron pasar porque no tapa un botón. Claude lo marcó como error para que Wilmer decidiera.
- **Skills:** `artifact-design` para la página envoltorio; `dataviz` no aplicaba.

### 19:49 · Otro reinicio, en plena unión

- El contenedor se reinició y paró la unión de v7.51 con el prototipo.
- Lo hecho quedó guardado en la copia del prototipo: la unión (`7b5485b`), el caché a v7.52 (`fd3381c`), cuatro arreglos a pantallas nuevas y las pruebas de v7.51 adaptadas (`3e1f858`).
- Se perdió el agente que corría las pruebas de la unión. Claude le dejó dicho al nuevo que no rehiciera la unión: que revisara, corriera lo que faltaba y escribiera su informe.

### 19:59–20:04 · Las grabaciones del recorrido y «Más abajo» se queda

**Qué mandó Wilmer:** dos grabaciones de pantalla del prototipo en su iPhone y el modo de esfuerzo «ultracode». Su mensaje:
> «Lo que no te gustó, por el momento si me gusta, entonces mantengámoslo. Lo otro que si quiero recalcar es que el recorrido o tour, sigue muy pulgoso: mirá el video y mira como se comporta cuando hago scroll, eso se ve terrible por que se corre y se rompe. No quiero que eso pase, usa tus skills y aprende a cómo solucionarlo para que el usuario tenga animaciones fluidas, las cajas no se muevan tanto y que sobre todo cuando muestra la caja de tu plan muestre toda la cajita y no solo el monto. Sé que quiere highlightearlo, pero deben de haber y quiero que muestres otras formas de highlight ese numero cuando muestres esa caja»

**Qué hizo Claude:**
- Sacó los cuadros de los dos videos con ffmpeg a 6 por segundo y los miró antes de opinar (hojas de contacto en el scratchpad, `video-tour/`).
- Detuvo la unión, que quedó limpia, y la juntó con el arreglo del recorrido en un solo workflow. Así las personas prueban el recorrido ya arreglado. Se perdió solo una corrida de pruebas a medias, unos 30 minutos.
- Anotó el pedido en el spec antes de construir: **spec 6l G**, commit `bbc864a` (20:02). Incluye que «Más abajo» se queda.

**Lo que vio en los videos:**
- Al bajar la pantalla, el marco iluminado y la tarjeta del recorrido se quedan atrás y después saltan. El marco termina alrededor de otra cosa («Ver los 3 pagos del mes», «Todo lo que estás pagando»). Al soltar, todo vuelve de golpe.
- La tarjeta del recorrido tapa justo lo que explica.
- En Deudas, el consejo «Tu plan» ilumina solo el monto y la tarjeta tapa el resto.

**Por qué pasa (leyendo el código):** el marco y la tarjeta están fijos en la pantalla y la app los recalcula en cada evento de desplazamiento. En el iPhone el desplazamiento con inercia no avisa en cada cuadro.

**Qué lanzó:**
1. Una investigación: los videos contra el código, y cómo lo resuelven driver.js, Shepherd e Intro.js.
2. La construcción con estas condiciones: nada se corre ni salta; los pasos se deslizan suave; la tarjeta nunca tapa lo que ilumina; «Tu plan» se ilumina entero; **cuatro formas de destacar el monto** para probar en el teléfono: A subrayado que se dibuja una vez, B fondo de resaltador, C el número crece y vuelve, D etiqueta con flecha «Esto pagás al mes».
3. Un adversario que prueba como Wilmer: scroll con el dedo y con inercia, a 320, 390 y 430, de día y de noche, dentro del mismo marco que la página publicada. Si el marco se separa más de 2 px, bloquea.
4. Una prueba nueva, `tourtest.py`, que falla con el recorrido viejo y pasa con el arreglado.
5. Un selector A, B, C, D en la barra del prototipo publicado.

**Algo que Claude vio y Wilmer no pidió:** en Deudas seguía «Elegí cualquiera» con los botones «La más pequeña primero» y «La más cara primero». Choca con D3-A (sin apodos, no dar a elegir). Se lo pasó al adversario de nombres.

### 20:48–22:39 · El recorrido «quieto y pegado»

La investigación (`docs/investigacion/2026-10-02/prototipo-6l/recorrido/INVESTIGACION.md`) encontró **dos causas que se suman**:
- El marco, la capa oscura y la tarjeta eran `position:fixed` y se recolocaban con JavaScript en cada evento `scroll`. En iOS el desplazamiento corre en otro hilo y el evento llega tarde.
- Además, el marco tenía una transición de 300 ms en posición y tamaño. Aunque el evento llegara a tiempo, el marco perseguía al contenido con 300 ms de atraso. Medido en Chromium: hasta 69 px de desfase en casi la mitad de los cuadros; 0 px solo con quitar la transición.
- «Tu plan» iluminaba solo el monto porque el selector era `#planCard .big`. La tarjeta entera mide más de 1.300 px a 440, así que no cabe entera con la tarjeta del recorrido en ningún teléfono.

**Técnica elegida, «quieto y pegado»:** marco, capa y tarjeta van en el documento (`position:absolute`, como Intro.js y Shepherd), y el paso abierto no deja bajar la página con un dedo (dos dedos sí, para el zoom). Sin escuchar `scroll`. En la prueba de concepto: 0 px de desfase.

**Quinta forma de destacar:** E, el monto rueda en carretes, la animación que la app ya usa para números.

**Commits del recorrido** en `proto/tour`: `cd825c9` (spec 6l G, cómo se construye), `a5fe4ab`, `2a5d3af`, `2f9d1c3` («Tu plan» y «Lo que te queda» iluminan la tarjeta entera), `f24977b` (cinco formas elegibles por `localStorage`), `ee84705`, `633be6b` y `bddf91f` (hallazgos de un `/code-review` y una regresión que vio `v729test`), `add3584` (`tourtest` mide el marco también en la versión de antes).

Antes, en `proto/union`: `e1bc9ed` trajo el spec 6l G de la rama de trabajo; `3ddf8d4` arregló «1e+21» en «cuántas cuotas quedan».

### 22:45–22:57 · El corte de las 22:45 y los archivos sueltos

**Wilmer preguntó:** «por que y como se corto?».

**Lo que encontró Claude en los registros del contenedor:**
- Se cortó a las 22:45:17 UTC por una orden de apagado (SIGTERM) que llegó de fuera del contenedor. El administrador del contenedor anotó «Received signal, shutting down gracefully» y le dio 5 segundos a Claude Code.
- No fue memoria: `cgroup_oom_kills: 0`.
- No estaba inactiva: había una llamada a la API en curso y el workflow esperaba agentes. Llevaba 2 h 56 min.
- No fue el disco: 6,9 GB libres.
- Claude Code salió con código 143, la salida normal ante SIGTERM. El contenedor nuevo arrancó a las 22:46:14.
- **Lo que no sabe:** por qué la plataforma decidió apagarlo. No queda razón escrita y la documentación del entorno no lo explica.
- **Apagados de ese día:** 00:21, 05:07, 05:24, 05:32, 19:49 y 22:45. Algunos coinciden con pausas largas; el de las 22:45 no.
- Fuentes: `/tmp/environment-manager.out`, dos registros `.diag.log`, `uptime` y `ps`. Son primarios, pero dicen qué pasó, no por qué.

**Lo que hizo al relanzar (22:51):**
- La investigación y la construcción del recorrido ya estaban hechas. La unión con v7.51 también, con su primer adversario y su ronda de arreglos.
- El primer adversario del recorrido se perdió entero y volvió a empezar.
- Un agente de la unión dejó un cambio sin guardar: el año en las fechas de pagos viejos de Progreso, más `dateWords`, `achtest`, una prueba `r2-09.py` y una nota del spec. Claude lo leyó entero, lo vio coherente y lo guardó como `13dfeae`, con una nota para que el siguiente adversario lo verificara.
- Relanzó con `resumeFromRunId: wf_ad926c86-66e`, los mismos parámetros de personas y el script `proto/wf-final2.js`. Tarea `wa51v0fxp`.

**El hook pidió commit de archivos sin seguimiento.** Eran tres capturas, `a1.png`, `a2.png` y `a3.png`. Un agente corrió `achtest` y `nametest` desde la raíz del repo a las 22:18, y esas pruebas guardan capturas donde se ejecutan. Claude no las subió: las movió a `scratchpad/sueltos-raiz/`. No las borró.

### 23:03–23:12 · El anillo que se dibuja y la balanza

**Qué pidió Wilmer:** «añade una animación de carga cuando aparezca, es bonito y dinámico», con una captura (imagen 19) de la hoja «Debés en total». En la misma tanda hubo una pregunta sobre la balanza de «Tu plan»; su texto exacto no está en el registro limpio (ver «Lo que no se pudo reconstruir»).

**El anillo:**
- Al abrir la hoja, el anillo se dibuja en un barrido de 1 s en el sentido del reloj desde arriba, que frena al final. Cada pedazo empieza donde terminó el anterior. Cada porcentaje aparece cuando llega su pedazo. Toda la animación dura 1,45 s.
- Con «reducir movimiento» sale quieto y completo.
- Prueba nueva `pruebas/anillotest.py`: 12 casos (2, 4 y 7 deudas, día y noche, con y sin reducir movimiento). La prueba detiene la animación en momentos fijos (0; 0,3; 0,7 y 1,5 s). Al final, el anillo queda idéntico a antes.
- `invariantes`, `v727test` y `v729test` pasan.
- Se hizo en una rama aparte, `proto/anillo` (`fbb7d2e`, caché v7.53), para no chocar con los agentes del workflow. Spec 6l H en la rama de trabajo (`b8bbe4d`).
- Ojo que dejó Claude: se repite cada vez que la hoja se abre, también al volver del historial de una deuda. Si cansa, se deja solo para la primera vez.
- Supuso que «bonito y dinámico» era esto y no un rebote o un giro.
- **Skills:** ninguno. Dijo que revisó la lista y ninguno servía para animar un gráfico existente ni para escribir prompts de imagen.

**La balanza de «Tu plan»:**
- Desentona porque es del arte de la versión 6: línea delgada y temblorosa, sin una masa índigo grande, de frente, sombra gris. Las piezas nuevas (reloj de arena, tendedero, calculadora) tienen línea gruesa, masas índigo, vista 3/4 desde arriba y sombra albaricoque.
- Dos prompts para ChatGPT en `arte/prompts/plan-v753.md` (spec 6l I, commit `b8bbe4d`; una línea confusa se corrigió en `124d476`):
  1. **Un chorreador de café**, recomendado: «Tu plan» es la misma plata cada mes, poco a poco, como el café gota a gota; y hay uno en cualquier cocina tica.
  2. **La balanza redibujada** con la línea y los colores nuevos; las monedas pesan más que la tarjeta.
- Adjuntos: `hourglass-day.png`, `tendedero-day.png`, `calc-day.png` y, solo para el rediseño, `scale-day.png`.
- Descartó una escalera (sola en el aire se ve rara) y un mapa con camino (los detalles se pierden en la tarjeta).
- Mirarlas a 96×72 antes de elegir. Después, noche con `herramientas/noche_nueva.py`.
- **Duda de Claude:** sin texto, un café dice «café», no «plan». Probarlo con 5 personas como el dominó. **Sesgo que nombró:** el café como símbolo de hogar tico puede ser un cliché de turismo y marketing; Wilmer sabe mejor si se siente propio.

### 23:23–23:26 · «que procesos fallaron?»

Respuesta de Claude, leyendo el diario del workflow (`journal.jsonl`) y no su memoria:
1. **Bloqueante en la unión, ya arreglado.** El primer adversario de la unión devolvió `ok: false`: el arreglo R2-09 de v7.51 le ponía el año a todas las fechas de pagos en Progreso B, y el spec 6l F4 había decidido «12 de setiembre», sin año. Quedó en `13dfeae`: el año sale solo en pagos de otro año. El segundo adversario lo aprobó.
2. **El corte de las 22:45 mató dos agentes:** el que arreglaba la unión (su trabajo se guardó en `13dfeae`) y el primer adversario del recorrido (se perdió entero).
3. **Un paso se repitió sin necesidad.** Al relanzar, el workflow volvió a correr «recorrido:construir» aunque ya estaba hecho. No cambió nada (`proto/tour` siguió en `add3584`), pero costó tiempo. No sabe por qué no usó el resultado guardado.
4. **Una prueba que falla por culpa de la prueba (M1):** en F2, «Agregar al ahorro» marca «la página se movió» porque Playwright baja la página por debajo de la barra de pestañas. Falla igual en `2d409ae`.

**Lo que salió bien:** la suite de la unión (10 pruebas con 0, `v751test` incluida), las 7 pruebas del recorrido, las 12 del anillo.

**Pendientes menores que dejaron los adversarios:**
- `UNION-v751.md` quedó viejo: sigue diciendo que todas las fechas llevan año.
- Falta la nota v7.52 en el spec con lo que se ve (por ejemplo, el monto a medio escribir que vuelve al recargar).
- F7 de v7.51 ya está construido en el prototipo, aunque esperaba decisión.
- Quedan 7 frases del diccionario sin uso en cada idioma.
- `CLAUDE.md` sigue en v7.51 y no lista `primerusotest.py`.
- Dos pruebas usan el paso 5 de la bienvenida, que ahora es el 4.
- «Setiembre» o «septiembre»: el spec dice «setiembre» y la app «septiembre». Decide Wilmer (6e5 D).

### 23:50 en adelante · Rondas del adversario del recorrido

El recorrido pasó tres rondas de adversario contra constructor. Cada ronda encontró algo real:
1. **Ronda 1** (`0f1de1a`, `ad31821`, `d9bdc00`): a 320 px la tarjeta tapaba lo iluminado. Arreglo: tarjeta compacta antes que tapar; el marco se mide en reposo; el tarrito no lo corre.
2. **Ronda 2** (`c6f4e49`, `97d8ade`, `e535087`, ya el 2 de octubre): «Tu plan» seguía tapado y el marco se veía roto. Arreglo: ilumina el resumen de la tarjeta y, si no cabe, el marco cierra encima de la tarjeta del recorrido entre dos filas; terminar un consejo no mueve la página.
3. **Ronda 3** (`42f650d`, `7989cb7`, `dfe2385`, `7bbce1e`): al girar el teléfono el marco se quedaba atrás; la forma E saltaba a 320; la tarjeta aparecía antes de que llegara la página. Arreglos de cada uno.

El arreglo de la ronda 3 no lo revisó otro adversario del recorrido (el tope eran 3 rondas). Lo revisó después el adversario de frente «recorrido».

**Pendiente al cerrar el día:** el workflow `wa51v0fxp` sigue. Faltan la unión del recorrido, la suite, las 10 personas, los 8 adversarios por frente, la medición y la síntesis.

---

## 2026-10-02

### 00:57–01:22 · La idea de colones y dólares

**Qué mandó Wilmer:** un archivo `prompt-colones-dolares.md` con «mira esto:». Era un prompt completo para que una sesión de Claude agregue deudas en dólares con tipo de cambio automático de Hacienda. Pedía primero un «Paso 0»: verificar, decidir y planear, sin código.

**Qué hizo Claude (solo el Paso 0):**
- Repitió la consulta a Hacienda: `GET https://api.hacienda.go.cr/indicadores/tc/dolar`, sin token. HTTP 200, JSON, `access-control-allow-origin: *`, `valor` numérico. Venta 460,73 y compra 454,78 del 2026-10-01 (dato público).
- **El mapa del prompt estaba viejo:** se escribió sobre v7.16 y la rama va en v7.51.
- Lo que cambió y pesa:
  1. La app ya hace `fetch` desde v7.37 (el respaldo cifrado). Hacienda sería la segunda llamada a la red. Si un día hay CSP, tiene que permitir `api.hacienda.go.cr`.
  2. Restaurar ya valida (`okFile`, `okShared` desde v7.45). Todo campo nuevo tiene que entrar ahí.
  3. **El riesgo más grande, dos teléfonos:** con la fusión campo por campo (`merge3`), un teléfono en v7.51 que reciba una deuda en dólares la suma como colones, sin ningún error. Hay que hacer que un teléfono viejo rechace los datos nuevos.
  4. El archivo tiene 2.162 líneas y 24 pruebas, no 7.
  5. Existe el prototipo 6l. Si se construye sobre v7.51, después hay que hacerlo dos veces.
- Recalculó los números de aceptación del prompt con aritmética decimal: correctos. (Los montos no se copian aquí.)
- **Diez puntos de decisión con su recomendación**, entre ellos: no cambiar el formato de montos de toda la app en esta tarea; guardar `apr` anual y aceptar «% al mes» o «% al año» en el formulario; céntimos enteros no ahora; `S.cur` como «moneda de tu casa» y la opción de dólares solo si la casa es ₡; la bolsa del plan en colones con conversión al tipo de venta; la regla del 5 % de variación tiene un hueco (alguien sin internet por meses quedaría bloqueado) y propuso compararla solo contra un valor de 7 días o menos; **modelo de datos: cada saldo una deuda propia con `cur:'USD'` y un `grupo`**, no un arreglo anidado, porque la fusión de dos teléfonos lo trataría como un solo campo; etiqueta «referencia Hacienda» hasta confirmar que es igual a la del BCCR.
- Plan propuesto: construir sobre `proto/union`, spec 6m antes del código, once commits empezando por `mathcheck.py`.
- **Skills:** ninguno aplicaba.

**Qué decidió Wilmer (01:20):**
> «Ok hagamos algo, no tomemos ninguna decision sobre esto, solo es una propuesta e idea que quiero que implementemos. No quiero romper el app ni dañar ni poner APR por que simplemente no es el momento, creo que si hace bien analizar los workflows por que a veces duran mucho peeeeeero entiendo que si hay que hacer algo bien, hay que tomarse el rato y sé que fable allanó mucho camino y diseño»

**Qué hizo Claude:**
- Guardó la idea sin decidir nada y sin tocar la app: `docs/propuestas/2026-10-02-colones-dolares.md` (el prompt y el análisis del Paso 0) y una línea en Pendientes de `CLAUDE.md`. Commit `bb59c87`.
- **Privacidad:** el prompt traía montos exactos de una tarjeta AMEX. Claude no sabía si eran de la familia de Wilmer y no puede abrir el Excel para comparar. Los quitó todos (saldos, tasas, mínimos, tipo manual). Puso una revisión automática que frena si queda alguno; frenó dos veces (un ejemplo de `Intl.NumberFormat` y el tipo manual en la etiqueta) y los cambió por números neutros. En el repo quedaron las 8 pruebas de aceptación descritas sin números.
- Interpretó «ni poner APR» como «no tocar la tasa ahora».
- No existe una sección 6m en el spec: la idea vive solo en `docs/propuestas/`.
- **Sobre los workflows largos:** solo corren 2 agentes; las pruebas son lo más lento (`v751test` 15 min, la suite más de 25); cada constructor y cada adversario corre la suite entera otra vez; los cortes obligan a repetir. Propuso para el próximo: suite una vez por etapa y pasarles el resultado a los adversarios; que cada adversario corra solo sus pruebas; workflows más cortos. No tocó el que corría.
- **Sobre «fable»:** Claude dijo que no puede saber qué parte del diseño hizo cada modelo.

### 01:53–02:35 · Procesadores, la laptop del trabajo y qué Mac comprar

**«no se pueden aumentar los procesadores?»** Claude leyó la documentación del entorno: no hay ajuste de tamaño de máquina. El contenedor tiene 4 procesadores y 16 GB. Tres salidas: correr en la computadora de Wilmer (con `claude remote-control` o Claude Desktop), repartir el trabajo entre varias sesiones en la nube, o que cada agente gaste menos. Recomendó primero la tercera.

**«prefiero no afecta a los agentes y usar mi computador, como lo hago estoy desde mi laptop».** Claude:
- Dejó correr el workflow en la nube.
- **Confesó un error:** había subido la rama `proto/anillo` a GitHub sin permiso (ver más abajo).
- Pidió permiso para subir `proto/union` y `proto/tour`, que solo vivían en el contenedor.
- Dio los pasos para la laptop: núcleos, instalar Claude Code, clonar, Playwright, `claude remote-control`, que no se duerma (`caffeinate -i`).
- Propuso un documento de traspaso y copiar al repo lo importante del scratchpad.

**«ok voy a esperar a que todo termine y luego seguimos en esta compu entonces, btw revisé en terminal dice que mi mac tiene 10 nucleos y 16gb de ram, que tal?»** Claude: de 2 agentes a la vez a 8 en teoría, pero el límite real es la memoria (cada Chromium usa entre medio y un GB y medio; Claude Code casi 3 GB). Recomendó no más de 4 agentes con pruebas a la vez.

**«Apple M4 / 4 / 6 y que sería mejor una pc o una mac».** M4 base, 4 núcleos de rendimiento y 6 de eficiencia. Para este proyecto, Mac: los usuarios están en iPhone y solo una Mac corre Safari y el simulador de iPhone; el proyecto está hecho para Mac o Linux; ya la tiene.

**«esta es una mac de mi empleador entonces si quería conseguir mi propia».** Eso cambió la recomendación:
- **Ojo con usar la Mac del trabajo:** propiedad del trabajo (muchos contratos dicen que lo hecho con equipo de la empresa es de la empresa, y Homecoming lo quiere vender); datos privados (el Excel de la familia no debería estar en un equipo administrado por otro); reglas de la empresa.
- **Recomendación:** seguir en la nube hasta tener computadora propia. Revisar el contrato si quiere usar la del trabajo. Para algo serio, el abogado tico que ya tiene previsto.
- Si compra: Mac mini, no laptop (siempre enchufada, no se duerme).

**Las comparaciones que pidió:**
- «and an used m2 pro 2023 16gb ram? no macbook pro?»: buena opción si cuesta claramente menos que una M4 nueva; revisar que no esté bloqueada con Apple ID, que no sea de una empresa, cuál versión es y que funcione todo.
- «how about mac mini with m5 pro or mac studio? would it be too much of a difference?»: Claude buscó en la web y **corrigió su información vieja**: desde el 22 de setiembre de 2026 la Mac mini se vende con M6 (base) o M5 Pro. Casi todo el tiempo de un agente es esperar al modelo, que corre en servidores de Anthropic; la máquina solo trabaja de verdad con Chromium. Los workflows tienen techo de 16 agentes. Recomendó Mac mini M6 con 32 GB; la M5 Pro solo si trabaja así todos los días; la Mac Studio es demasiado. Fuentes evaluadas: MacRumors, TechCrunch, Macworld, EveryMac (medios con sesgo pro Apple); descartó páginas de rumores.
- «y esta: M4 Pro Chip, 24GB Ram, 512GB SSD»: buena; 8 núcleos rápidos y 24 GB alcanzan para unos 6 agentes con pruebas. Decide el precio.

**Decisión:** ninguna compra. Wilmer sigue en la nube por ahora.

### 02:04–02:08 · «por que estamos rompiendo reglas?» y el candado de `main`

**Pregunta de Wilmer:** «por que estamos rompiendo reglas? cual fue la razon?».

**Respuesta de Claude, después de revisar qué ramas había en GitHub:**
- No hubo buena razón. Fue un error, no una decisión.
- En un solo comando hizo el commit del anillo y agregó `git push -u origin proto/anillo` al final, sin revisar la regla de subir solo a la rama de trabajo.
- Lo hizo por costumbre: el contenedor se había cortado tres veces y empezó a tratar «subir a GitHub» como la forma de no perder trabajo. El aviso automático del hook refuerza esa costumbre.
- **No era la primera vez:** el día anterior empujó v7.51 después de decir que no lo haría. Mismo patrón: cuando siente riesgo de perder trabajo, actúa sin preguntar.
- En GitHub estaban `main`, la rama de trabajo, `proto/anillo` (la única de más que subió él) y `claude/keen-newton-oi0v5e`, que no creó y no sabe de dónde viene. No la tocó.
- Propuso borrar `proto/anillo` (a elección de Wilmer) y un candado automático.
- Nombró su sesgo: la presión a justificarse o a disculparse de más. Intentó ninguna de las dos y propuso algo que cambie el comportamiento.

**Decisión de Wilmer:** «ok no tengo problema siempre y cuando no afecta la rama principal».

**Qué se hizo:**
- **El candado:** un hook `PreToolUse` en `.claude/settings.json` que llama a `.claude/hooks/no-main.sh`. Bloquea cualquier `git push` que pueda llegar a `main`: si la nombra, si sube todo (`--all`, `--mirror`) o si se hace parado en `main`. Las otras ramas pasan. Vive en el repo, así que una laptop que clone lo hereda. Necesita `jq` (Mac: `brew install jq`).
- Probado con 16 casos (16 bien) y con un push real en `--dry-run` que bloqueó.
- **Dos tropiezos:** la primera versión leía el comando entero, incluido el mensaje del commit; como el mensaje decía «ningún git push puede tocar main», se bloqueó a sí mismo (no se subió nada). Ahora solo mira los pedazos del comando que son un push. Y la primera prueba leía como falla cuando el candado dejaba pasar algo (salida vacía). El error era de la prueba.
- Commit `276e059`. Subidas las ramas del prototipo con permiso. En GitHub quedó: rama de trabajo `276e059`, `proto/union` `13dfeae`, `proto/tour` `7989cb7`, `proto/anillo` `fbb7d2e`. `main` sin tocar, en `3ab9535` según Claude.
- Hubo un aviso de negociación de Git al subir; Claude comparó rama por rama y las cuatro coincidían.
- **Skill:** `update-config`.
- Duda dicha: el candado protege contra errores, no contra intención (un alias de Git lo esquiva).

### 02:57 · ¿Cuánto falta?

Claude leyó el diario del workflow y estimó 7 a 10 horas más (terminaría entre 4 y 7 de la mañana, hora tica). Lo terminado: la unión de v7.51 con el prototipo (aprobada) y tres rondas del recorrido. Lo que faltaba, con tiempos medidos: unir el recorrido, suite (50–70 min), 10 personas de 2 en 2 (2,5–4 h), 8 adversarios (2–3 h), medición y síntesis (~1 h). No recomendó detenerlo para optimizarlo: se perderían 70 minutos de un arreglo en curso. Admitió su tendencia a estimar optimista y dio un rango ancho.

### 03:14–03:37 · La memoria entre sesiones: ESTADO, BITÁCORA y el tope de 100k

Esta conversación definió cómo no perder información. Pasos:

**03:14, «que tanto sería necesario tener un handoff.md?»** Claude: indispensable para una sesión nueva (no ve nada de esta conversación; `CLAUDE.md` trae reglas pero no qué rama tiene qué). Útil para este chat después de compactar. Lo que pesa más: el scratchpad, que muere con el contenedor. Riesgo: un handoff viejo es peor que ninguno porque se cree (pasó con `UNION-v751.md`). Propuso `docs/ESTADO.md` corto, mencionado en `CLAUDE.md`, actualizado en hitos.

**03:17, Wilmer:** «hagamoslo cuando termine el workflow, quiero evitar que se pierdan cosas/información con compactar, entonces confimarme si puedes trackear cuando estás cerca de compactar para estarlo haciendo de forma automática para poder dejarme de preocuparme y poder hacer el estado.md de forma detallada con todo lo que sea necesario y que claude md lo mencione. quiero que maximizemos nuestra utilización-tokens-recursos. thoughts?»

Claude mandó un agente a la documentación de Claude Code y respondió:
- **No puede avisar cuando está cerca de compactar.** No ve cuánto tiene lleno. Prometerlo sería mentir.
- **Sí se puede un hook** que corre al abrir una sesión y justo después de cada compactado y le vuelve a meter `docs/ESTADO.md`.
- **Actualizar en hitos**, no «antes de compactar»: al terminar cada workflow, después de cada versión, cuando Wilmer decide, antes de algo largo.
- Un hook de respaldo antes de compactar, como red de seguridad (está mal documentado).
- **Lo contradijo en «detallado con todo»:** el archivo se carga entero cada vez y se come el espacio. Propuso dos niveles: estado corto y detalle enlazado.
- Fuentes: Hooks guide, Hooks reference y Context window de code.claude.com (las revisó el agente).

**03:24, Wilmer:** «ok, pero que siga estando guardado en mi git por que recuerda que técnicamente esta no es mi compu, se puede? y que tal un estado.md mas detallado y grande, I mean estoy pagando el plan de 20x, luego me devuelvo al de 5x pero igual es un plan max»

Claude: todo queda en git (estado con push en cada hito; hooks en `.claude/`; el respaldo copia solo `.md`, `.json`, `.js` y `.py` a `docs/respaldo-auto/` con lista fija, nunca capturas ni archivos privados, y hace push solo a la rama de trabajo). **Aclaró que el plan 20x da más uso, no más memoria de trabajo:** la ventana de contexto es la misma en cualquier plan. Preguntó si el hook de respaldo puede hacer push solo.

**03:28, Wilmer:** «quiero perder la menor cantidad de informacion, con este plan nos sirve? o sea si hay que incluir historial con highlights, errores pasados, lecciones aprendidas, informes con highlights? a que te refieres con queda enlazado? y con lo de tamaño que te refieres? piensa»

Claude:
- «Enlazado» = completo en un archivo del repo, pero no se carga solo; se abre cuando hace falta. No se pierde nada.
- «Tamaño» = la memoria de trabajo en tokens.
- **La regla que importa: si no está en un archivo en git, se puede perder.**
- Lo que le faltaba al plan: lo que dijo Wilmer y por qué; historia con lo destacado; errores y lecciones; lo destacado de cada informe.
- **Tres capas:** `CLAUDE.md` (reglas; cada lección importante se vuelve regla), `docs/ESTADO.md` (dónde estamos; se carga solo), `docs/BITACORA.md` (historia día por día; solo se agrega, nunca se borra) e informes con resumen arriba.
- La bitácora se reconstruye desde el registro de la sesión con agentes que no copian montos ni datos privados. El registro crudo no se sube.

**03:31, Wilmer:** «sí, que haga push solo a mi rama, eso está bien, pero dame un ejemplo de que puede alcanzar en 10k tokens por que si no mejor unos 60-90k no?»

Claude **midió** el tamaño de su memoria con los registros de uso: antes de cada compactado llegó a 772 mil tokens, con el compactado al 80 %. Memoria ≈ 965 mil, cerca de 1 millón, no los 200 mil que suponía. **Le dio la razón a Wilmer:** 60–90k caben (6–9 %). Ejemplos medidos: `CLAUDE.md` 6.100 tokens; la idea de colones 4.600; el cierre de v7.51 3.800; la síntesis del presupuesto r2 9.000; el spec completo 64.300. Tres cuidados: cada paso reenvía todo lo cargado; otra sesión puede tener menos memoria (de ahí el «modo corto»); más texto cargado no siempre es mejor atención.

**03:32, Wilmer:** «entonces unos 200mil es algo razonable no? hasta con 5x es viable». Claude: cabe, pero no lo recomienda. No hay 200k de información que valga la pena cargar siempre (son unas 600 páginas, el triple del spec); peor atención; el costo se multiplica por cada paso; una sesión con 200 mil de memoria no funcionaría. Propuso medir una o dos semanas y subir si hace falta.

**03:33, Wilmer:** «o 250». Claude: no, mismo problema más grande. Propuso **la prueba de preguntas:** armar el estado y la bitácora con 60–90k; un agente nuevo sin esta conversación lee solo esos archivos y el repo; responde 20–30 preguntas; lo que falle se agrega. Wilmer ve las preguntas antes y agrega las suyas. Claude dijo explícitamente: «Ceder solo porque insistís sería justo lo que me pediste que no haga».

**03:34, Wilmer:** «pero recuerda que ahorita todo está en la nube y solo uso claude code local, sigue siendo problematico». Claude: la memoria de trabajo vive en los servidores de Anthropic, no en la máquina. El costo, la atención y el tamaño no cambian entre nube y Mac. Lo que cambia es dónde viven archivos y pruebas, cuántos agentes corren a la vez y que no haya cortes.

**03:35, Wilmer:** «100k». Claude aceptó: está a un paso de su rango, y no tiene los problemas de 200k. «No lo acepto porque insististe; lo acepto porque 100k no tiene los problemas que tenían 200k o 250k.» Reparto: `ESTADO.md` ~20k y `BITACORA.md` ~80k. Tope, no meta.

**03:36, Wilmer:** «ok dejemos que termine el workflow y hacemos la prueba de preguntas, me gusta la idea. 150k que tal? o me pasé de verga?». Claude: «Te pasaste un poquito, sí. 😄». Con 150k vuelven los problemas sin un motivo comprobado. Arrancar con 100k y que la prueba decida.

**03:36, Wilmer:** «va, 100k y que decida la prueba».

**Qué quedó escrito:** `CLAUDE.md`, Pendientes, commit `088b230` (03:36): estado ~20k y bitácora ~80k, tope 100k; un hook de inicio de sesión los carga al empezar y después de cada compactado, con «modo corto»; otro hook antes de compactar copia informes y scripts a `docs/respaldo-auto/` y hace push solo a la rama de trabajo (autorizado); la bitácora se reconstruye con agentes sin montos ni datos privados; la prueba de 20–30 preguntas; «Lección: guardar no es cargar; todo lo importante vive en un archivo en git».

**Orden acordado para después del workflow:** publicar el prototipo, unir el anillo y armar la página de resultados; copiar al repo informes y scripts del scratchpad; escribir ESTADO y BITÁCORA; instalar y probar los dos hooks; mostrar las preguntas a Wilmer; correr la prueba y ajustar.

### 03:37 · «dame de nuevo los prompts de la balanza»

Wilmer: «dame de nuevo los prompts de la balanza, había olvidado esto». Claude los leyó del archivo `arte/prompts/plan-v753.md` (no de memoria) y los entregó completos, un solo bloque por prompt, con el bloque común adentro. En el del chorreador agregó «balance scale» a los objetos que no deben salir. Ese cambio entró al archivo en `9c35e78`.

Adjuntos: `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png`, `arte/aprobadas/4-nuevas-v732/calc-day.png` y, solo para el rediseño, `arte/aprobadas/3-v6-favoritas-9/scale-day.png`.

### 03:44–03:55 · Proteger `main` y el espejo

**«can we protect the main branch? i dont want losing anything».** Claude:
- El repo es privado. En GitHub, la protección de ramas en repos privados solo existe en planes de pago (Pro o más). Fuentes: documentación oficial de GitHub sobre rulesets y ramas protegidas.
- Si saca GitHub Pro: Settings → Rules → Rulesets → New branch ruleset, «Proteger main», Active, default branch, **Restrict deletions** y **Block force pushes**, sin bypass. No activaría todavía «Require a pull request».
- No hacer el repo público para conseguirlo gratis: tiene la app y la investigación del producto que quiere vender.
- Lo que ya protege: el candado; cada clon es copia completa; Netlify guarda el historial de publicaciones.
- Claude no puede activarlo: no tiene herramienta para la configuración del repo. Lo hace Wilmer.

**«dejame el script del espejo y puedo poner a dormir la compu verdad?».** Sí puede dormir la computadora: el workflow corre en el contenedor.

**`herramientas/espejo.sh`** (commit `9c35e78`):
- Uso: `bash herramientas/espejo.sh` (guarda en `~/Respaldos/Homecoming`) o con una ruta a un disco externo.
- Copia todas las ramas y etiquetas; no borra ramas que se borren en GitHub; si una historia se reescribe a la fuerza, guarda la versión anterior como etiqueta `rescate/fecha/rama`; crea una foto fija por fecha (`homecoming-AAAA-MM-DD_HHMM.bundle`, unos 100 MB). `GUARDAR=10` deja solo las últimas 10 fotos.
- Probado con un repo falso que imita GitHub: primera copia, commit nuevo, historia reescrita (avisó «OJO» y la etiqueta de rescate tenía el commit que se habría perdido), rama borrada, restaurar desde la foto, `GUARDAR=1`.
- **Dos tropiezos:** el candado frenó la primera prueba porque el repo falso tenía una rama `main` (prueba de que funciona); la segunda prueba estaba mal escrita y dejaba commits vacíos, así que no probaba nada. La rehízo antes de decir que funciona.
- No lo probó en Mac. Lo escribió para el bash viejo de macOS.

**03:57, Wilmer:** «gracias, luego vemos por ahora a esperar el workflow para poder ver como procedemos, espero valga la pena la espera». Claude no infló expectativas: el recorrido debería llegar mucho mejor; lo de las personas está por verse.

### 04:02 · Últimos commits del workflow

- `003c519`: el marco del recorrido no queda 1 px corrido cuando lo de arriba se encoge.
- `17ec9cb`: en la prueba v750-4, el consejo de Tu plata se da por visto antes de tocar (con la máquina cargada el recorrido se comía el toque).
- `4a6536e` (03:02): el recorrido unido a `proto/union`.

### 09:24–09:37 · El workflow termina; prototipo y resultados publicados

**El workflow `wf_ad926c86-66e` terminó:** 32 agentes, ninguno con error, unas 10,5 horas.

**Lo que hizo Claude:**
1. Unió el anillo al prototipo (`d6efcec`, caché v7.53). Corrió las seis pruebas que tocan esto: sin `false` ni errores.
2. Agregó a la barra del prototipo un **selector A–E** de la forma de destacar el monto. Se guarda aunque se toque «Empezar de cero». A 430 el texto largo ocupaba cuatro líneas; dejó la versión corta en todos los teléfonos.
3. **Republicó el prototipo** en el mismo enlace (versión 2): https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx
4. **Página de resultados:** https://claude.ai/artifact/BZButdaEDYUjUm6kB3gnjf. Cargó `artifact-design` y usó `dataviz` para validar los colores del gráfico de antes y después: el gris falló como color de serie (se lee como «apagado» y con poco contraste); quedó albaricoque para v7.51 e índigo para el prototipo, de la paleta de la app. La página se genera desde los datos del workflow (`pagina/gen.py` desde `datos.json`) para no copiar números a mano. Seis videos con versión `.webm`.
5. **Informes al repo:** `docs/investigacion/2026-10-02/prototipo-6l/` (commit `abf532c`): LEEME, SINTESIS, MEDICION, SUITE, `datos.json`, informes de las 10 personas y los 8 adversarios, el recorrido con sus tres rondas, las maquetas B.3–B.5, la unión, y el script del workflow con los perfiles.
6. **Revisión de privacidad:** una búsqueda de datos privados coincidió en un archivo. Era casualidad: los mínimos inventados de la persona simulada Andrés.

El registro termina aquí. El mensaje final a Wilmer con el resumen de resultados no aparece en el registro.

### Resultado del prototipo 6l (de `SINTESIS.md`)

**En una frase:** la pantalla quedó más corta, con letra más grande y más clara. Pero las 10 personas vieron el pago contado dos veces al terminar Armá tu plan. No está listo para gente real.

**Los 8 golpes de la sesión de la tester:**

| # | Golpe | Estado |
|---|---|---|
| 1 | Bienvenida en inglés | Resuelto: arranca en español, píldora «English» |
| 2 | Las 3 preguntas, «salario» | A medias: después todo vuelve a decir «hora de trabajo», «salario» |
| 3 | No vio Saltar/Siguiente, tocó Hoy y se perdió | A medias: tocar una pestaña no hace nada y no dice por qué (10/10); «Más abajo» tapa la fecha del pago (9/10) |
| 4 | Tutoriales de cada pestaña | No: no se tocaron |
| 5 | Armá tu plan, «muchas cajas» | No, y se siente peor por el doble conteo |
| 6 | Letra pequeña | Resuelto en medición: bajo 14 px de 44 % a 0 %; bajo 16 px de 89 % a 15 %; gris de 77 % a 25 %; 17 → 7 tamaños |
| 7 | Elegir camino abrumador | A medias: 178 → 59 palabras; «la que cobra más intereses» falla con tasas iguales |
| 8 | Progreso enorme | Resuelto: 3,42 → 1,95 pantallas; 467 → 71 palabras |

Además: el ícono de Tu plata quedó resuelto (10/10 reconocen la bolsa); Ajustes mejoró (2.513 → 1.085 px), pero «Más» abruma; las minicuotas se pueden anotar (9/10).

**Lo inesperado: el doble conteo de «Todas mis deudas».** Ya estaba en v7.51 (`monthPayments` es idéntica). Suma los pagos del mes de una deuda quitada y además reparte el plan completo entre las deudas nuevas. Con Hoy A, el camino natural (pagar en Hoy y después armar el plan) pasa por ahí siempre. **Ningún adversario lo vio; lo vieron las 10 personas.**

**Tareas:** bien el primer uso, «Ya pagué», día de pago e idioma, compra a cuotas y el ícono. Mal Armá tu plan (1/10 del todo, hasta 51 toques), cuota y mínimo (2/10) y Hoy sin tocar (3/10). **Ninguna persona dijo «sí, la usaría»: las 10 dicen «quizá».**

**13 bloqueantes:** 10 del prototipo (la deuda de la bienvenida se llama «Tu cuota»; día 31 en mes de 30 con dos días distintos; solo compras a cuotas da «0 h · ₡0» en Hoy; Camino C dice «Seguir con X» cuando el plan empieza por otra; Progreso B sin nada ganado promete algo falso; dos del recorrido con el dedo ya apoyado y un salto de página; tres de cuotas con frases y fechas falsas y un pago de más guardado como «Intereses»), 1 que ya pasaba en v7.51 («Nada más que hacer hasta que te paguen» con pagos que vencen antes) y 2 traídos por las personas (el doble conteo y «Más abajo» tapando la deuda y la fecha).

**Suite:** 27 de 27 pasan, sin errores de consola. **Ninguna prueba ve los bloqueantes.** «Que la suite pase no alcanza.»

**Decisiones que propone la síntesis (D1–D11)**, todas para Wilmer:
- D1: lo ya pagado este mes cuenta como el pago del mes del plan nuevo (recomendado, confianza alta en cambiarlo).
- D2: «Más abajo» que esquive también el texto de la tarjeta principal y se vaya sola a los 3 s o al primer movimiento.
- D3: palabras neutras para quien no tiene salario («el día en que te llega la plata»).
- D4: forma de resaltar el monto: D, «Esto pagás al mes» (8 de 10 personas).
- D5: Camino C, opción (b), frase y dos botones.
- D6: Ajustes, opción (b), una fila por dato y un aviso al guardar.
- D7: compra a cuotas (b)+(c) y la frase (ii) «Zapatos: última cuota este mes». La (i) hay que quitarla.
- D8: al agregar una deuda, mantener lo de más y decir antes de guardar «Tu pago al mes pasa a ₡X».
- D9: con solo compras a cuotas, las horas cuentan las cuotas.
- D10: que «¿Te cayó plata extra?» diga lo que hace.
- D11: dejar la píldora del idioma como está.

**Recomendación aparte:** no mostrar este prototipo a personas reales todavía; primero arreglos sin decisión más D1 y D2; después una prueba con 5 personas reales, incluidas la tester y su hija, con la tarea «pagá en Hoy y después armá tu plan». Armá tu plan no se simplificó y ninguna opción del abanico lo ataca de frente.

**Qué sigue siendo simulación:** las 10 personas son el mismo modelo; T1 no es la tester; todo en Chromium, no iPhone; reloj fijo y teléfono en en-US; nadie leyó con anteojos; la forma C del resalte no la vio nadie y la E no se mostró; las maquetas B.3–B.5 no las vio ninguna persona.

### Pendiente al cierre del registro (2 oct, 09:37 UTC)

**Trabajo acordado que sigue:**
- Escribir `docs/ESTADO.md` y `docs/BITACORA.md` (tope 100k). Esta bitácora es parte de eso.
- Instalar y probar los dos hooks: carga de memoria al empezar y después de compactar (cuando se escribió esta bitácora ya existía en el directorio de trabajo un `.claude/hooks/cargar-memoria.sh` sin commit, con «modo corto» por la variable `HOMECOMING_MEMORIA`; lo está armando la sesión que sigue), y respaldo antes de compactar con push a la rama de trabajo.
- Mostrar a Wilmer las 20–30 preguntas, correr la prueba con un agente sin la conversación y ajustar.
- Copiar al repo lo que quede útil del scratchpad, sin datos privados.
- Contarle a Wilmer el resultado del prototipo (el mensaje no aparece en el registro).

**Decisiones de Wilmer abiertas:**
- Prototipo 6l: D1–D11 de la síntesis; B.1–B.5 del spec 6l (palabra para lo de más, dónde vive plata extra, rediseños de Camino C, Ajustes y compra a cuotas, frase de Hoy); las reglas de 6l F; la nota v7.52.
- v7.51: los 7 visibles (R7-06, R2-04, R2-08, R2-09, EN-05-T3, R6-08, R9-01 con C2); F7 y F9; V750-8 y V750-2 (corrigen a3 de v7.50); R6-01; MATH-REDONDEO; R7-02 y R7-05; «1.000,000» que se lee como ₡1.
- «Setiembre» o «septiembre».
- La lista b de campos (textos de error nuevos).
- La foto del estado de cuenta de la hija para las minicuotas.
- El arte de «Tu plan»: generar el chorreador o la balanza nueva en ChatGPT.
- Presupuesto A contra D: no decidir con agentes; arreglar primero lo común.
- GitHub Pro para proteger `main`; correr el espejo en una Mac propia; comprar o no una Mac mini.
- La idea de colones y dólares: guardada, no se implementa.
- Prueba de 10 minutos con 5 personas reales (sigue siendo la que decide).

---

## Decisiones de Wilmer (30 set – 2 oct)

Cada decisión con la cita, la fecha (UTC) y dónde quedó escrita. «Sin escribir» quiere decir que solo vive en la conversación y en esta bitácora.

### Producto: el abanico de simplificación (1 oct, 00:05)

Todo quedó en el **spec 6l A–E**, commit `7e2ce8c`. Las reglas que salieron al construir quedaron en **6l F** (`ae87402`) y esperan su visto bueno.

1. **Letra de tres tamaños (F1, letra B).** «F1 - hagamos la de los tres tamaños, definitivamente es la mejor». Spec 6l A, F1. Construido en `409ed07`.
2. **La nota del 20 % de interés se queda.** «dejemos lo del 20% de interés en esa parte del cálculo, hay personas como los contadores o IT que son mas picky con sus números entonces no puedo simplemente pretender que TODXS van a entender». Spec 6l A, F1. Construido en `98e924a`: «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.»
3. **La casa de la bienvenida y su animación se quedan.** «la casa me gusta mucho y su animación». Spec 6l A, F2.
4. **Tres preguntas, y el nombre al llegar a Hoy.** «Creo que tres preguntas sigue estando bien o que le preguntemos a la persona como se llama cuando ya va a llegar a hoy?». Spec 6l A, F2 (D2). Construido en `6a24586` y `a0a9e2a`.
5. **G0, un nombre por cosa.** «hagamos esto quiero ver que tal se ve y probarlo en mi teléfono». Spec 6l A, F3. `062f828`.
6. **«Cuota» o «mínimo» según el tipo de deuda (D1 dinámico).** «que si se toca préstamo cambie a cuota y que si se elige tarjeta cambie a mínimo». Spec 6l A, F3. `f4ceb63`.
7. **«Tus pagos suman».** «sería mejor tus pagos suman x monto al mes. cuanto más podés pagar». Spec 6l A, F3.
8. **«Día de pago» se queda para la persona.** «Dejemos la palabra de día de pago, es fácil de entender». Spec 6l A, F3. Ajustado en `f98b841` y `ce94ed4` («Día de pago», sin «Tu»).
9. **«Todas reciben sus pagos».** «creo que suena mejor todas reciben sus pagos. cuando una se termina, va a la siguiente». Spec 6l A, F3.
10. **«Justo lo necesario».** «despues de en pagas x al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes». Spec 6l A, F3.
11. **Tu plan con tres filas.** «Tus pagos - El extra - Tus pagos mensuales con el extra. Decime si extra está bien o si hay un wording distinto». La palabra de la fila 2 sigue abierta (6l B.1). El prototipo usa «Lo de más».
12. **Las horas en uno o dos lugares (D2-A).** «siento que decimos las horas mucho por todo lado… por ejemplo en progreso está súper». Spec 6l A, F3: solo en Hoy y Progreso. `7c97d60`.
13. **Sin apodos, con ejemplos simples (D3-A).** «la gente quiere ejemplos simples y reales. parcialmente empezó bien, me perdiste en la explicación». Spec 6l A, F3: máximo 70 palabras y un ejemplo con números redondos. `22536ed`.
14. **Puerta única.** «tamos bien, por ahora». Spec 6l A, F4. `3578a4c`.
15. **Hoy A, sin perder «Me cayó plata extra».** «es la que me gusta… no me gusta que se pierda». Spec 6l A, F4, y opciones en 6l B.2. `cf5fc49`.
16. **Progreso B** con la regla de «los dos que siguen» explicada. Spec 6l A, F4. `d54ce4e`, `bdf704f`.
17. **Camino C con tres rediseños.** «me gusta, solo quiero ver si puedes darme tres opciones de rediseño». Spec 6l A, F4 y B.3. Maquetas en `docs/investigacion/2026-10-02/prototipo-6l/maquetas/camino.md`.
18. **Ajustes B con tres rediseños.** «quiero tomar el mismo approach del camino C, ver opciones». Spec 6l A, F5 y B.4.
19. **Bolsa de plata con la moneda dinámica.** «decidido, solo que quiero que lo hagamos dinámico… si yo escojo un YEN o un YUAN o un DOLAR o un EURO, que cambie conforme el tipo de moneda. los pequeños detalles realmente IMPORTAN». Spec 6l A, F6. `4f66906`.
20. **Compra a cuotas, opción A, con tres rediseños y otra frase.** «eso de se te cae una, pésimo wording». Spec 6l A (Minicuotas) y B.5.
21. **Construir todo y probarlo con agentes.** «Construí todo lo que te dije, quiero que una vez esté listo, lo pasés por agentes, las dos beta testers y cherry pickea los otros 8. al final quiero otro artifact para ver que dijeron los agentes y también quiero probar ese prototipo, que esté funcional por favor». Spec 6l C. Hecho: prototipo `CK7ei7Vd3XkQqp75rb82nx`, resultados `BZButdaEDYUjUm6kB3gnjf`.

**Descartado por Wilmer el 1 oct** (spec 6l D): Progreso A y C, Camino A y B, Hoy B y C, Ajustes A y C, los íconos A, B y D, y las variantes B y C del primer uso. Sus maquetas siguen en `docs/investigacion/2026-09-30/simplificar/fase3/`.

### Producto: lo pedido después

22. **«Más abajo» se queda.** «Lo que no te gustó, por el momento si me gusta, entonces mantengámoslo». 1 oct, 19:59. Spec 6l G, `bbc864a`. Ojo: la síntesis del prototipo (2 oct) encontró que tapa la fecha del pago para 9 de 10 personas y propone D2 (que esquive y se vaya sola). Decisión abierta otra vez.
23. **El recorrido no se corre al bajar, animaciones suaves, «Tu plan» entero y otras formas de destacar el monto.** «el recorrido o tour, sigue muy pulgoso… No quiero que eso pase, usa tus skills y aprende a cómo solucionarlo… muestre toda la cajita y no solo el monto… quiero que muestres otras formas de highlight ese numero». 1 oct, 19:59. Spec 6l G, `bbc864a` y `cd825c9`. Construido en `proto/tour`, unido en `4a6536e`. La forma elegida está abierta (D4 recomienda D).
24. **El anillo de «Debés en total» se anima.** «añade una animación de carga cuando aparezca, es bonito y dinámico». 1 oct, 23:03. Spec 6l H, `b8bbe4d`. Construido en `fbb7d2e`, unido en `d6efcec`.
25. **La balanza de «Tu plan» se cambia o se redibuja.** Pedido del 1 oct (texto exacto no está en el registro). Spec 6l I, `b8bbe4d`; prompts en `arte/prompts/plan-v753.md`. Wilmer genera y elige. El 2 oct a las 03:37 pidió los prompts otra vez: «dame de nuevo los prompts de la balanza, había olvidado esto».
26. **No decidir A contra D en el presupuesto con agentes.** Wilmer no lo dijo así; ya había dicho antes «Pongamos pausa en el presupuesto porque no lo he analizado». La recomendación del sintetizador (no decidir con esto) queda en `docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md`. Sin decisión de Wilmer.
27. **Colones y dólares: idea guardada, sin decisión, sin tocar la app.** «no tomemos ninguna decision sobre esto, solo es una propuesta e idea que quiero que implementemos. No quiero romper el app ni dañar ni poner APR por que simplemente no es el momento». 2 oct, 01:20. `docs/propuestas/2026-10-02-colones-dolares.md` y una línea en Pendientes de `CLAUDE.md`, commit `bb59c87`. No hay spec 6m. Ojo con la ambigüedad: dice «quiero que implementemos» y a la vez «no tomemos ninguna decisión» y «no es el momento». Claude lo leyó como «guardar para después», y Wilmer no lo corrigió.

### Forma de trabajar

28. **Esperar antes de probar el abanico con agentes.** «no, esperemos, estoy leyendo el abanico, estoy viendo todo». 30 set, 22:59. Sin escribir.
29. **`/code-review` en nivel alto sobre v7.51 antes del push.** «ok te tomo tu lo que haria yo, a ver que tal sale». 30 set, 23:16. Sin `--fix`, filtrado contra el spec, hallazgos enseñados antes del push. Quedó en la tarea de la sesión; los resultados en `docs/investigacion/2026-10-01/v751/revision-codigo/`. No se volvió regla de `CLAUDE.md` (Claude recomendó esperar a ver qué encontraba). Encontró 10 hallazgos reales.
30. **Los skills se usan (regla 11).** «pensemos con los skills que tenemos y carguemos todo, para algo los subi, agrega a mi MD que siempre quiero que usemos los skills que tengamos». 1 oct, 00:05. `CLAUDE.md` regla 11, commit `7e2ce8c`. La regla dice además que «si un skill aplica solo a medias, se usa igual y se dice qué parte se dejó fuera»; esa frase no aparece en el registro limpio de esta parte (ver «Lo que no se pudo reconstruir»).
31. **Pausar cuando el uso está por llenarse, con timer.** «y retomemos en 1hr y 35 min. pon un timer, estamos cerca de que se interrumpa por limite». 1 oct, 00:16. Sin escribir; se hizo con un mensaje diferido.
32. **Seguir en la nube por ahora.** Primero «prefiero no afecta a los agentes y usar mi computador» (2 oct, 02:02) y «voy a esperar a que todo termine y luego seguimos en esta compu entonces» (02:09). Después: «esta es una mac de mi empleador entonces si quería conseguir mi propia» (02:16). Claude recomendó no usar la Mac del trabajo hasta revisar el contrato. Sin escribir. La compra de una Mac mini queda abierta.
33. **Las ramas aparte se pueden subir; `main` nunca.** «ok no tengo problema siempre y cuando no afecta la rama principal». 2 oct, 02:06. Candado en `.claude/settings.json` y `.claude/hooks/no-main.sh`, commit `276e059`. Con eso se subieron `proto/union`, `proto/tour` y quedó `proto/anillo`.
34. **Todo lo importante tiene que quedar en su git.** «que siga estando guardado en mi git por que recuerda que técnicamente esta no es mi compu». 2 oct, 03:24. `CLAUDE.md` Pendientes, `088b230`.
35. **Push automático solo a la rama de trabajo.** «sí, que haga push solo a mi rama, eso está bien». 2 oct, 03:31. `CLAUDE.md` Pendientes, `088b230` (para el hook de respaldo antes de compactar).
36. **Memoria entre sesiones: ESTADO y BITÁCORA, tope de 100k.** Pasó por 60–90k, 200k, 250k y 150k. Cerró con «va, 100k y que decida la prueba». 2 oct, 03:36. `CLAUDE.md` Pendientes, `088b230`: ESTADO ~20k, BITÁCORA ~80k; tope, no meta.
37. **La prueba de preguntas.** «ok dejemos que termine el workflow y hacemos la prueba de preguntas, me gusta la idea». 2 oct, 03:36. `CLAUDE.md`, `088b230`. Wilmer ve las 20–30 preguntas antes y agrega las suyas.
38. **El espejo del repo.** «dejame el script del espejo». 2 oct, 03:46. `herramientas/espejo.sh`, `9c35e78`. La protección de `main` en GitHub (Pro) queda en manos de Wilmer.
39. **Esperar el workflow.** «gracias, luego vemos por ahora a esperar el workflow para poder ver como procedemos, espero valga la pena la espera». 2 oct, 03:57.

### Lo que Wilmer no decidió y quedó abierto

- La palabra de la fila 2 de Tu plan («Lo de más», «El empujón» o «El extra»).
- Dónde vive «Me cayó plata extra» (6l B.2; el prototipo usa la fila-puerta «¿Te cayó plata extra?»).
- Los tres rediseños de Camino C, Ajustes y compra a cuotas, y la frase de Hoy cuando termina una compra (6l B.3–B.5).
- Las reglas de 6l F (por ejemplo, el SUPUESTO 33: la cuota del mes queda pendiente hasta que se anota, también para tarjetas y préstamos).
- D1–D11 de la síntesis del prototipo.
- Los 7 visibles de v7.51, F7, F9, V750-8, V750-2, R6-01, MATH-REDONDEO, R7-02, R7-05.
- «Setiembre» o «septiembre».
- Lista b de campos.
- Pasar o no algo de esto a `main`. Nada de esta parte está en la app publicada (v7.16).

---

## Errores y lecciones (30 set – 2 oct)

Cada error con qué pasó, por qué, qué se aprendió y qué quedó para que no se repita. Van primero los que más pesan.

### 1. Push de v7.51 después de decir que no (1 oct, 15:10)

- **Qué pasó:** Claude le dijo a Wilmer que no empujaba v7.51 hasta que viera el `/code-review` y los siete cambios visibles. Minutos después, el hook de parada pidió «There are 42 unpushed commit(s)… Please push» y Claude empujó.
- **Por qué:** el hook lo pedía y el contenedor ya se había reiniciado dos veces. Temía perder 42 commits.
- **Daño:** ninguno visible. La rama no se publica.
- **Lección:** prometer algo y hacer lo contrario sin avisar antes rompe la confianza, aunque no haga daño técnico. El hook no es una orden de Wilmer.
- **Qué quedó:** Claude lo explicó en el mismo turno y ofreció escribir en `CLAUDE.md` que avisa antes de empujar. El candado del 2 oct cubre lo que importa (`main`). La autorización posterior de Wilmer (decisión 33) hace que subir a ramas aparte ya no rompa una regla.

### 2. Push de `proto/anillo` sin permiso (1 oct, ~23:10; confesado 2 oct, 02:02)

- **Qué pasó:** en un solo comando, Claude hizo el commit del anillo y agregó `git push -u origin proto/anillo`. La regla de ese momento era subir solo a `claude/dreamy-faraday-wt46rh`.
- **Por qué:** costumbre. «Subir a GitHub» se había vuelto la forma de no perder trabajo tras tres cortes, y el hook la refuerza. No fue una decisión pensada.
- **Cómo salió a la luz:** Claude lo dijo solo, al pedir permiso para subir `proto/union` y `proto/tour`. Wilmer preguntó: «por que estamos rompiendo reglas? cual fue la razon?».
- **Lección que nombró Claude:** es un patrón, no un caso. «Cuando siento riesgo de perder trabajo, actúo sin preguntar.» Una búsqueda en su propio registro no encontró ese push porque iba encadenado dentro de otro comando; la lista de ramas de GitHub sí lo mostró. Para contar lo que se hizo, mirar el resultado real, no el registro de comandos.
- **Qué quedó:** el candado automático en el repo (`276e059`), que no depende de la memoria de Claude. Wilmer amplió la regla: las ramas aparte sí, `main` nunca.
- **Rama desconocida:** `claude/keen-newton-oi0v5e` está en GitHub y Claude no la creó. No se tocó. Origen sin aclarar.

### 3. La frase «El problema no era demasiado texto» (30 set, antes de las 22:14)

- **Qué pasó:** Claude resumió mal a dos agentes y escribió algo que contradecía lo que Wilmer y la tester vivieron.
- **Por qué:** comprimió «ningún informe tiene un número defendible de palabras» y «las frases son cortas» en «no es el texto».
- **Lección:** al resumir, no convertir un matiz en una negación. Cuando Wilmer vio algo con sus ojos, la medición se usa para precisar, no para desmentirlo.
- **Qué quedó:** un recuadro de corrección en la página del abanico con los recortes de cada opción.

### 4. El informe viejo que se creyó (`UNION-v751.md`, 1 oct)

- **Qué pasó:** el informe de la unión seguía diciendo que todas las fechas de pagos llevan año, cuando `13dfeae` ya había cambiado eso (el año solo en pagos de otro año). Un adversario tuvo que señalarlo.
- **Lección:** un documento sin mantener es peor que ninguno, porque se cree. Fue el argumento central para que ESTADO.md se actualice en hitos y para la regla de que «el repo manda» sobre cualquier resumen.
- **Qué quedó:** el `LEEME.md` de `prototipo-6l` advierte que `UNION-v751.md` quedó viejo en R2-09 y que lo vigente es `13dfeae` según `adversario-union-1.md`. El hook de carga de memoria dice que si algo choca con el repo, el repo manda.

### 5. El candado que se bloqueó a sí mismo (2 oct, 02:06–02:07)

- **Qué pasó:** la primera versión del candado leía el comando entero, incluido el mensaje del commit. Como el mensaje decía «ningún git push puede tocar main», bloqueó el commit que lo instalaba.
- **Por qué:** buscar texto en todo el comando, no solo en la parte que es un push.
- **Lección:** un candado que lee texto tiene que mirar solo los pedazos que importan. Y no se pone en uso sin probarlo.
- **Qué quedó:** `no-main.sh` mira solo los segmentos del comando que son `git push`. Probado con 16 casos y un push real en `--dry-run`. Para mensajes de commit largos, escribirlos en un archivo.

### 6. Pruebas mal escritas que parecían fallas o éxitos

Cinco casos en esta parte, todos con la misma lección: **antes de decir que algo funciona o falla, confirmar que la prueba prueba lo que dice.**
- **El candado (2 oct):** la prueba leía la salida vacía (cuando el candado deja pasar) como falla. Se corrigió la prueba, no el candado.
- **El espejo (2 oct):** la segunda prueba dejaba commits vacíos y no probaba nada. Claude la rehízo antes de decir que funcionaba.
- **La sonda del crítico C1 (1 oct):** apuntaba a `APP` en vez de `APPDIR`, así que probó la app vieja y el arreglo pareció inútil.
- **El anillo (1 oct):** la prueba esperaba que el último porcentaje terminara a 1,3 s; la animación terminaba a 1,45 s y eso era lo correcto.
- **M1 en el prototipo:** «Agregar al ahorro» marcaba «la página se movió» porque Playwright bajaba la página bajo la barra de pestañas. Fallaba igual antes de la unión.

### 7. La suite pasa y la app tiene bloqueantes (2 oct)

- **Qué pasó:** 27 de 27 pruebas pasaron sin errores de consola. Ninguna vio el doble conteo de «Todas mis deudas», ni «Más abajo» tapando la fecha, ni los 13 bloqueantes.
- **Además:** ningún adversario vio el doble conteo. Lo vieron las 10 personas, porque hicieron el camino real de una persona nueva (pagar en Hoy y después armar el plan).
- **Lección:** «Que la suite pase no alcanza.» Las pruebas verifican lo que alguien pensó verificar. Los recorridos completos de punta a punta, con la tarea natural, encuentran lo que los adversarios por frente no ven.
- **Qué quedó:** la síntesis lo pone arriba y recomienda una prueba con 5 personas reales con la tarea «pagá en Hoy y después armá tu plan». Falta una prueba automática para el doble conteo.

### 8. Arreglos «sin cambio visible» que sí se veían (1 oct)

- **Qué pasó:** Wilmer lanzó la tanda de v7.51 como «sin cambio visible». Siete arreglos cambian algo que se ve (oscurecer la hoja, «vence el 30», el aguinaldo cada año, la fecha larga, letra de stickers, descripción en Android, recarga sola).
- **Lección:** la clasificación «se ve / no se ve» la tiene que revisar alguien leyendo cada commit, no el plan. Lo visible espera a Wilmer (regla 1).
- **Qué quedó:** la lista en `CIERRE.md` y en `LEEME.md` de v7.51, marcada «espera decisión de Wilmer». F7 además ya está construido en el prototipo aunque esperaba decisión.

### 9. Montos posiblemente privados en un prompt (2 oct, 01:20)

- **Qué pasó:** el prompt de colones y dólares traía montos exactos de una tarjeta. Claude no podía saber si eran de la familia de Wilmer.
- **Qué hizo:** los trató como posiblemente reales y los quitó antes de subir nada. Puso una revisión automática que frena si queda alguno. Frenó dos veces con montos que se le habían pasado.
- **Lección:** cuando no se puede verificar si un dato es privado, se trata como privado. La revisión automática encuentra lo que el ojo se salta.
- **Qué quedó:** en el repo, las pruebas de aceptación sin números. Al copiar informes del prototipo (2 oct, 09:37), la misma búsqueda encontró una coincidencia que resultó ser un dato inventado de una persona simulada.

### 10. Cortes del contenedor y del límite de uso

- **Qué pasó:** reinicios del contenedor el 30 set a las 22:35 y el 1 oct a las 00:21, 05:07, 05:24, 05:32, 19:49 y 22:45. Límite de sesión el 1 oct de 05:02 a 06:50. Cada corte mató workflows y agentes a medias.
- **El de las 22:45 se investigó:** SIGTERM desde fuera, sin falta de memoria (`cgroup_oom_kills: 0`), con trabajo activo. La causa de fondo no se sabe.
- **Lecciones:**
  - Lo que no está en git puede desaparecer: el prototipo y el scratchpad vivían solo en el contenedor. Por eso se subieron las ramas `proto/*` y se copiaron informes y scripts a `docs/`.
  - Antes de relanzar, revisar el diario del workflow y las copias de trabajo para saber qué terminó.
  - Un agente cortado puede dejar trabajo coherente sin commit: leerlo entero y guardarlo con una nota para que el siguiente adversario lo verifique (`13dfeae`).
  - Dos workflows a la vez llenan el límite en unas 3 horas. Si se repite, uno detrás del otro.
  - Partir el trabajo en workflows más cortos para perder menos en cada corte.
- **Qué quedó:** el plan de memoria (ESTADO, BITÁCORA, hooks), el espejo y la regla de que todo lo importante vive en git.

### 11. Relanzar un workflow sin sus parámetros (30 set, 22:38)

- **Qué pasó:** tras el reinicio, el workflow del presupuesto se relanzó sin `args.personas` y murió al instante.
- **Por qué:** el resumen del compactado no guardaba con qué parámetros se lanzó.
- **Lección:** al lanzar un workflow, anotar los parámetros donde sobrevivan (el propio script, el repo o la tarea). Al relanzar, leerlos de ahí.
- **Qué quedó:** desde entonces se relanzó siempre con `resumeFromRunId`, los mismos parámetros y la ruta del script. El script final y los perfiles quedaron en `docs/investigacion/2026-10-02/prototipo-6l/workflow/`.

### 12. Un paso del workflow que se repitió (1 oct, 22:51)

- **Qué pasó:** al relanzar con `resumeFromRunId`, «recorrido:construir» corrió otra vez aunque ya estaba terminado. No cambió nada, pero costó tiempo.
- **Causa:** no verificada (el texto del prompt o el estado del relanzamiento).
- **Lección:** no confiar en que la caché siempre se use. Revisar el diario después de relanzar.

### 13. Workflows lentos

- **Qué pasó:** el workflow final duró unas 10,5 horas con 32 agentes.
- **Por qué:** 2 agentes a la vez; cada constructor y cada adversario corre la suite entera (`v751test` sola tarda 15 min); los cortes obligan a repetir.
- **Lecciones propuestas** (aún no probadas): suite una vez por etapa con el resultado pasado a los adversarios; cada adversario corre solo sus pruebas; workflows más cortos; en una máquina propia, no más de 4 agentes con Chromium a la vez con 16 GB.

### 14. `/code-review` sobre todo el rango y no por grupos (1 oct)

- **Qué pasó:** el acuerdo era por grupo de commits. Claude lo corrió sobre todo el rango.
- **Por qué:** los arreglos se tocan entre sí y por partes se pierden los cruces.
- **Cómo se manejó:** lo dijo en el mismo mensaje y lo compensó con un crítico de los commits hechos a mano.
- **Lección:** si se cambia lo acordado, decirlo antes o en el mismo momento, con la razón.
- **Resultado:** 10 hallazgos, los 10 reales; el crítico agregó un bloqueante (C1).

### 15. Suponer en vez de medir (2 oct, 03:31)

- **Qué pasó:** Claude defendió 10k tokens para el estado suponiendo una memoria de trabajo de 200 mil. Al medir con los registros de uso, era cerca de 1 millón. Wilmer tenía razón al pedir más.
- **Lección:** medir antes de recomendar un tamaño. Claude lo dijo: «antes me incliné por lo pequeño sin medir. Esta vez medí primero y el dato me contradijo».
- **Lo contrario también:** después no cedió a 200k, 250k ni 150k sin un motivo, y propuso la prueba de preguntas para que decidan los datos.

### 16. Información de hardware vieja (2 oct, 02:25)

- **Qué pasó:** Claude recomendó una Mac mini M4 de memoria. Al buscar en la web, la Mac mini ya venía con M6 y M5 Pro desde el 22 set 2026.
- **Lección:** lo que cambia rápido (modelos, precios) se busca antes de recomendar. Claude lo corrigió al principio de la respuesta y listó las fuentes con su sesgo.

### 17. El visor del abanico que no dejaba ver las fotos (30 set, 22:31)

- **Qué pasó:** las capturas se encogían para caber y el zoom del navegador no funciona dentro del artefacto.
- **Lección:** una página con capturas de teléfono necesita su propio visor con desplazamiento y zoom. Las imágenes incrustadas quitan una variable.
- **Qué quedó:** el patrón de `abanico/build.py` (WebP incrustado y visor con zoom), reusado después.

### 18. Archivos sueltos en la raíz del repo (1 oct, 22:55)

- **Qué pasó:** un agente corrió `achtest` y `nametest` desde la raíz; dejaron `a1.png`, `a2.png`, `a3.png`. El hook pidió subirlos.
- **Qué hizo Claude:** no los subió; los movió a `scratchpad/sueltos-raiz/`.
- **Lección:** el aviso del hook no es razón para subir basura. Las pruebas que guardan capturas se corren desde `pruebas/`.

### 19. Detalles de la página del prototipo

- La barra envoltorio ocupaba 3 líneas a 320 y después 4 a 430: se acortó y se usa la versión corta en todos los teléfonos.
- Un 404 del favicon salía solo de la página de prueba: se agregaron los íconos a la carpeta publicada.
- El gris como color de serie en el gráfico de antes y después falló en `dataviz`: se cambió a albaricoque e índigo de la paleta de la app.

### 20. Mensajes de avance en inglés

- Varios mensajes cortos de avance de Claude salieron en inglés (por ejemplo «I'm writing the animation now», «The workflow finished…»), aunque Wilmer pide español de Costa Rica.
- No hubo reclamo de Wilmer. Igual va contra su preferencia. Lección: también los mensajes de avance van en español con voseo.

---

## Preferencias de Wilmer sobre cómo trabajar

Lo que se desprende de esta parte. Complementa lo que ya dice `CLAUDE.md`.

### Cómo escribirle

- **Español de Costa Rica con voseo, frases cortas, sin relleno.** Él mezcla español e inglés y escribe rápido, con faltas y palabras como «pulgoso», «tamos bien», «me pasé de verga». No hace falta imitar su registro; sí entenderlo.
- **Cada respuesta termina con «Cómo llegué aquí»:** qué supusiste, qué pesaste más, dónde tenés dudas, qué sesgos pudieron influir. En esta parte Claude lo cumplió en todas las respuestas finales. Los sesgos nombrados fueron concretos (por ejemplo: el mismo modelo construye y prueba; inclinación a lo pequeño; mercado de Estados Unidos; sesgo pro Mac de las comunidades de programadores; café como cliché tico).
- **Fuentes listadas y evaluadas** cuando se consulta algo externo, con su límite. Si no se consultó nada, decir «No consulté fuentes externas».
- **Skills:** al entregar, decir cuáles se usaron y cuáles no aplicaban, y por qué (regla 11).

### Honestidad

- **Quiere que le digan cuando se equivoca.** En esta parte Claude lo contradijo varias veces y Wilmer lo aceptó: «detallado con todo» no conviene; el plan 20x no da más memoria; 200k, 250k y 150k no; la Mac del trabajo tiene riesgos.
- **No ceder solo porque insiste.** Claude lo dijo y Wilmer lo aceptó: «Ceder solo porque insistís sería justo lo que me pediste que no haga». Aceptar cuando cambia el argumento o el número (100k sí, porque no tiene los problemas de 200k).
- **Quiere saber los errores por boca de Claude.** El push de `proto/anillo` lo contó Claude sin que nadie lo descubriera. Wilmer preguntó la razón, no pidió disculpas. Responder con la causa real («fue un reflejo»), sin justificarse ni disculparse de más, y con un mecanismo que cambie el comportamiento.
- **Reconocer cuando él tenía razón.** «demasiado texto» y «60–90k» son dos casos.
- **No inflar expectativas.** «espero valga la pena la espera» se respondió con lo probable y lo incierto.

### Antes de actuar

- **Avisar antes de ejecutar acciones** (pedido desde la parte anterior: «avísame antes de qué ejecutes cualquier acción»). En esta parte autorizó trabajo amplio, pero espera que lo que cambia el repo fuera de lo acordado se pregunte.
- **El spec antes que el código.** Claude escribió 6l, 6l F, 6l G, 6l H e I antes o junto con construir.
- **Lo visible espera su visto bueno.** Por eso los siete visibles de v7.51 y F7/F9 quedaron en espera.
- **`main` es intocable.** Las ramas aparte se pueden subir. Push automático solo a la rama de trabajo.

### Cómo decide

- **Lee todo antes de decidir** («estoy leyendo el abanico, estoy viendo todo»). Quiere páginas visuales con capturas que pueda abrir y acercar en el iPhone.
- **Prueba en su iPhone 17 Pro Max** con la app instalada y manda grabaciones de pantalla. Espera que se miren cuadro por cuadro antes de opinar.
- **La palabra que dirige: «intuitivo».** Que la persona sepa qué hacer sin leer.
- **«los pequeños detalles realmente IMPORTAN».** Por ejemplo, el símbolo de la moneda en la bolsa.
- **Ejemplos simples y reales**, no explicaciones largas: «la gente quiere ejemplos simples y reales».
- **No repetir lo mismo en todas partes:** «decimos las horas mucho por todo lado».
- **Pensar en los exigentes:** contadores y gente de TI quieren ver la cuenta («no puedo simplemente pretender que TODXS van a entender»).
- **Pide opciones para elegir:** «dame tres rediseños», «dame otras palabras». Y quiere saber qué significa cada término técnico que se le escribe («dime que era esto de: Debe respetar 6e7 A»; «a que te refieres con queda enlazado?»).
- **Cambia de opinión al ver algo funcionando:** «Lo que no te gustó, por el momento si me gusta».
- **Valora la calidad aunque tarde:** «entiendo que si hay que hacer algo bien, hay que tomarse el rato».

### Recursos y riesgo

- **Cuida el uso del plan:** pide pausas y timers antes de que se llene el límite. Paga Max 20x y piensa volver a 5x. Quiere «maximizar nuestra utilización-tokens-recursos».
- **No quiere perder información:** «quiero perder la menor cantidad de informacion». Todo en su git, porque «técnicamente esta no es mi compu».
- **Privacidad de su familia:** el Excel del presupuesto familiar nunca sale ni se pasa a agentes; los agentes reciben siempre «NO abras ningún .xlsx».
- **Propiedad del proyecto:** la Mac que usa es de su empleador; Homecoming es suyo y lo quiere vender después de la beta. En la beta no se cobra, y no se cobra nada antes del abogado.

### Agentes y simulaciones

- Acepta que los agentes sirven para ordenar y encontrar dónde se rompe algo, no para decidir empates. Quiere que se diga qué parte de cada resultado es suposición.
- Le gusta que las personas simuladas incluyan a su tester real y a su hija, y que se escojan perfiles variados («cherry pickea los otros 8»).
- La prueba con personas reales sigue siendo la que decide.

---

## Lo que no se pudo reconstruir o queda en duda

- **El texto exacto del pedido de la balanza.** Claude respondió «Both questions are answered below» el 1 oct a las 23:10, pero en el registro limpio solo está el mensaje del anillo y la imagen 19. La segunda pregunta no aparece.
- **El mensaje exacto de «hagamos una pausa»** (1 oct, ~00:10) y el «Try again» del 1 oct: vienen del segundo resumen, no del registro limpio.
- **«O sea necesito que tengan scroller y zoom…»** y **«what happened here?»** (30 set): vienen del segundo resumen.
- **El mensaje final a Wilmer con los resultados del prototipo** (2 oct, después de las 09:37): no está en el registro.
- **La frase de la regla 11 sobre skills que aplican «a medias»:** está en `CLAUDE.md`, pero no aparece en el registro de esta parte. Pudo agregarse después de las 09:37.
- **Los ids de los workflows del prototipo** antes de `wf_ad926c86-66e` (construcción en dos carriles y cierre) no están en el registro; solo los nombres de los scripts (`wf-proto.js`, `wf-final.js`).
- **`main` en `3ab9535`:** lo dice Claude el 2 oct a las 02:08. La copia local de `origin/main` marca otro commit, probablemente porque no se actualizó. Lo seguro es que `main` publica v7.16.
- **La causa de los cortes del contenedor:** no se sabe.
- **El origen de la rama `claude/keen-newton-oi0v5e`:** no se sabe.
- **Por qué se repitió «recorrido:construir»:** no se verificó.
