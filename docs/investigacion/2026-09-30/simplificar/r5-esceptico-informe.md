# R5 · Escéptico: qué aguanta y qué no de los 8 informes

Revisión del 2026-09-30. Leí los 4 informes de investigación (R1–R4), los 4 de medición (M1–M4) y sus 4 verificaciones (V1–V4). Todo lo comparo contra la única observación real: la sesión con la beta tester (`00-sesion-beta-tester.md`). No toqué el repo. No propongo cómo reescribir la app.

## En corto

1. **Lo mejor apoyado:** la letra chica y gris les cuesta a las personas mayores. Lo dicen cuatro fuentes distintas, lo dijo ella y lo vio Wilmer con vista 20/20. También está bien apoyado que el recorrido se rompe con un toque, sin aviso, y no vuelve (medido 3 de 3 veces). Y que «plan», «mínimos», «tasa» y «saldo» salen antes de explicarse.
2. **Ninguna regla de «cuántas palabras por pantalla» tiene respaldo.** El «110 palabras» de R1 sale de 25 personas muy letradas navegando en computadora en 2005. Mide tiempo, no comprensión. Lo leí en la fuente.
3. **«Sin recorrido al entrar» está mejor apoyado para jóvenes que para ella.** El estudio de NN/g es con apps sencillas y gente de un panel. Para mayores, la evidencia apunta a que quieren que les muestren. Y en la sesión, lo único que funcionó fue que Wilmer le mostrara con datos.
4. **R2 exagera a Medhi.** «48 de 90 no sabían que había algo abajo» son, en su mayoría (40), personas que nunca habían usado un celular. Ella tiene teléfono inteligente.
5. **R4 se apoya en un dato que la verificación tumbó.** «Mínimo» no se explica en 7 pantallas: se explica en 1. En su primer recorrido ella ve 0 explicaciones y 2 menciones. El problema con «mínimos» es que falta, no que se repite.
6. **La «tabla de pagos enorme» no está probada.** Con el ejemplo de la bienvenida, la tabla mide 1 pantalla; lo largo de Progreso es la lista de logros (370 de 467 palabras). Además eran pagos que ella no hizo. Falta saber qué ejemplo cargó Wilmer.
7. **Todas las mediciones usan 844 px de alto (Chromium).** Con el alto aproximado de Safari con su barra (664 px), medí hoy: «Español» queda 160 px abajo en la bienvenida en inglés, «Entrar» queda cortado en «Tus horas», y en Hoy se ven 44 palabras, no 63. «Tus próximos pasos» ya no se ve.
8. **Las 39 «personas simuladas» de M4 no son evidencia.** Son respuestas de un modelo.
9. **Nadie sabe qué teléfono usó ella.** El relato no lo dice. Los informes dan por hecho un iPhone.

## Qué hice

- Leí la sesión, los 12 informes y los textos de fuentes que otros agentes guardaron: 26 páginas de NN/g (una era una página de error), el PDF de Medhi (2011) y el de Andersen (2012). Con eso revisé 9 citas contra el texto original.
- Revisé el código en 4 puntos: el idioma, la letra, la lista de logros y la historia en git.
- Medí una sola cosa nueva: qué cambia con el alto de Safari (`medir.py`, `medidas.json`, 27 capturas). También medí qué letra usa Chromium de verdad (`fuente.py`). Servidor en un puerto al azar, apagado al final. Reloj fijo 2026-09-30. Cero errores de consola.

## 1. Lo que dice la sesión y lo que no

**Lo que sí cuenta el relato:** mujer de más de 60 años con anteojos, sin salario, vive de una renta y tiene una deuda pequeña e informal. Le salió la app en inglés. Hubo confusión con las 3 preguntas y «mucho texto». No vio «Saltar» ni «Siguiente» «arriba». Tocó Hoy y volvió a la misma pantalla. No sabía que se podía bajar hasta ver «próximos pasos» cortado, y preguntó. No entendió los consejos de las pestañas. En Armá tu plan dijo «muchas cajas». Letra que «competía». Elegir camino le pareció abrumador. La tabla de Progreso, con datos de ejemplo, le pareció demasiado grande.

**Lo que el relato no dice, y los informes suponen:**
- **Qué teléfono usó.** Ni la marca ni el tamaño. R1 escribe que el iPhone «es el teléfono de Wilmer y de la beta»: eso no está en la sesión.
- **Cuánto debe, cuánto paga y cuánto le entra.** Cada informe inventó otros números: ₡80.000 / ₡20.000 / ₡250.000 (M3, R3), ₡300.000 / ₡30.000 / ₡450.000 (M2, R4), ₡350.000 / ₡40.000 / ₡500.000 (M1, R1, M4). «55 h», «115 h» y «121 h» no son de ella.
- **Qué ejemplo cargó Wilmer** en Armá tu plan, en elegir camino y en Progreso.
- **Qué versión usó:** v7.4x, no v7.50. Revisé git: la elección de idioma por el idioma del teléfono está desde el 26 de setiembre, antes de v7.4x. Las 3 preguntas no dicen «mínimo» en ninguna de las 84 versiones (V4). El recorrido actual viene de v7.29 (28 de setiembre). Lo más probable es que ella viera lo mismo, pero no está comprobado línea por línea.
- **Lo que concluye Wilmer**, «si a una persona de 60 años le cuesta, una de 20 o 30 se va a sentir abrumada», es una hipótesis suya. No hay ninguna observación de gente joven.

## 2. La tabla

Veredictos: **sólido** (varias fuentes con datos coinciden, o está medido y verificado); **plausible** (apunta bien, pero con una sola fuente, por resumen o con otra población); **débil** (opinión, inferencia del autor o dato de un vendedor); **no aplica aquí** (la población o la pregunta son otras, o la app ya lo cumple y aun así ella se trabó).

«Leído» quiere decir que yo vi el texto de la fuente. «Resumen» quiere decir que el autor solo vio lo que da el buscador.

### R1 · Personas mayores: letra, contraste y cantidad

| # | Regla o hallazgo | Informe | Veredicto | Por qué |
|---|---|---|---|---|
| 1 | «Ningún texto de lectura bajo 16 px» | R1 | Plausible | **La dirección está bien apoyada.** NN/g, con 123 personas de 65+ (leído), dice que el texto en apps es «too small and lightly colored». Ella dijo lo mismo. **El número no sale de un estudio.** Sale de Material 3 (leído en un blog) y de Apple (17 por defecto). El «≈20 px» depende de dos supuestos que R1 no verificó. Y los datos de visión que cita no cuadran entre sí: con Calabrèse, 12–13 px ya pasan el tamaño crítico de una persona de 68; con Legge, 16 px apenas llega al tamaño crítico de un lector con vista normal. R1 no lo señala. |
| 2 | «Nada visible bajo 14 px» | R1 | Sólido, en lo peor | Lo de 11–12 px en gris está cerca del tamaño crítico de una persona de 81 y encima tiene menos contraste. Ejemplos: «¿Qué es?» a 11,1 px, «Sugerido» a 11, «No. 01» a 11 y los rótulos en mayúscula a 12. Apple pone 11 como piso absoluto. El corte exacto en 14 es convención. Ojo: Bernard 2001 midió 14 **puntos en una pantalla de escritorio**. En ángulo eso equivale a unos 18 a 21 px en un iPhone, según a qué distancia se lea el monitor (supuesto mío), no a 14. |
| 3 | «Contraste de 7:1 en el texto de lectura» | R1 | Plausible | La WCAG sí dice que 4,5:1 es para una vista 20/40, «típica de unos 80 años», y 7:1 para 20/80. Es norma, no estudio. La app pasa 4,5:1 (6,2–6,6:1). El «4:1» que midió V1 en píxeles promedia el borde suavizado de la letra. No es el método de la WCAG: no se puede decir que la app «no pasa». |
| 4 | «Interlineado de 1,5» | R1 | No aplica aquí | La app casi cumple: 133 de 1.012 palabras quedan fuera. No toca nada de lo que le pasó. |
| 5 | «Ninguna frase de más de 20 palabras» | R1 | No aplica aquí | Ya se cumple: pasan de 20 solo 10 de 1.015 frases. Ella igual se trabó. Matiz: las pocas largas caen donde se trabó, a 13 px. Por ejemplo, «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» (27 palabras, hoja «¿Qué es?»). «Las frases no son el problema» es demasiado absoluto. |
| 6 | «Legibilidad INFLESZ de 65 o más» | R1, M4 | No aplica aquí | Ya se cumple en las 103 pantallas. Ella se trabó en pantallas que dan de 71 a 99 (V4). La fórmula cuenta sílabas; no ve conceptos. |
| 7 | «110 palabras por pantalla o menos» | R1 | No aplica aquí | Leí la fuente. Sale de registros de navegación de **25 usuarios muy letrados, en computadora, con datos de 2005**, suponiendo 250 palabras por minuto. Mide cuánto tiempo alcanzó para leer, no cuánto se entiende. Además, R1 cuenta como visibles las palabras de la lista de logros, que va en una caja con su propio desplazamiento (V1). |
| 8 | «4 párrafos o menos a la vista» | R1 | Débil | Pasar de «4 bloques en la memoria» (Cowan) a «4 párrafos» es inferencia del mismo autor. Él lo dice. |
| 9 | «Señal de que la pantalla sigue hacia abajo» | R1, R2 | Plausible | El «6 de 8 no bajaron» de Flaherty es **un solo sitio web con 8 personas** (leído). Fessenden es en computadora. La sesión la apoya a medias: ella sí vio «próximos pasos» cortado y **aun así tuvo que preguntar**. Una tarjeta cortada no le bastó. R1 dice «ningún degradado en ninguna pantalla», pero la lista de logros sí tiene uno (`.ach-list` con `mask-image` en el código). |
| 10 | «Con la letra al 150 % y 200 % nada se sale» | R1 | Plausible | Está medido y es cierto. Nadie sabe si ella agranda la letra. Donde más puede pesar es en Android: hasta donde sé, Chrome en Android aplica a las páginas el tamaño de letra del sistema. No lo medí. |
| 11 | «La app no sigue el tamaño de letra del iPhone porque fija `font-size:16px`» | R1 | Débil | Que no lo sigue es cierto. La causa está mal puesta: en Safari, ninguna página sigue ese ajuste salvo que use la letra especial del sistema (`-apple-system-body`). No es un defecto raro de esta app. |
| 12 | «El idioma se ve sin bajar a 390×844» | R1, M1, V3 | Débil | Es cierto solo en Chromium con 844 px de alto. Con el alto aproximado de Safari con su barra (664 px), «Español» (781–824 px) queda 160 px abajo (medido hoy). R2 decía lo contrario, «no se ve en ningún tamaño», con un número que V3 corrigió. Nadie lo midió en un iPhone. |
| 13 | «Detrás del recorrido se siguen leyendo 64 palabras» | R1 | Débil el número, sólido el hecho | V1 lo corrigió: son 45–53 a 390 px, con contraste de 2,2 a 3,1:1. Que algo se lee sí es sólido: ella lo leyó, y en la captura se lee «Tus próximos pasos», «01 Armá tu plan» y «Anotá tus deudas una por una y elegí cómo pagarlas. Unos 5 minutos.». |
| 14 | «No vio "Saltar" porque la vista se va a lo iluminado» | R1, R3, M3 | Débil (hipótesis) | Los botones miden 52 px de alto y tienen de 5,8 a 6,5:1 de contraste. Nadie midió la mirada. Hay otras explicaciones igual de posibles: no sabía que la tarjeta se podía tocar, o confundió este «Saltar» con el de la pantalla del nombre, que se ve igual. |

### R2 · Cómo lo hacen otras apps

| # | Regla o hallazgo | Informe | Veredicto | Por qué |
|---|---|---|---|---|
| 15 | «Sin recorrido al entrar; ayuda pegada a la cosa» (evidencia «alta») | R2, R3 | Plausible, no «alta» | Es un solo estudio de NN/g: 70 personas de un panel, 4 apps **sencillas**, en iPhone. En éxito no hubo diferencia. La diferencia en «qué tan difícil se sintió» da p = 0,047. NN/g misma lo limita: «particularly in relatively simple mobile apps» (leído). Andersen (45.000 jugadores, leído) encontró que el tutorial sí ayudó en el juego complejo. Ninguno de los dos estudió personas de 60+. Leung 2012: las personas mayores prefieren instrucciones. En la sesión, lo que funcionó fue que Wilmer le **mostrara** con datos. Sirve más para jóvenes impacientes que para ella. |
| 16 | «Una decisión por pantalla» (GOV.UK) | R2, R4 | Plausible | Es una guía de gobierno. Sus pruebas no publican números, y R2 solo leyó el resumen. Calza con «muchas cajas», que sí está medido: el paso 1 tiene 8 cajas (9 para un préstamo) y a 320 px «Ya anoté todas» queda en y = 1.062–1.269 (V3). |
| 17 | «Que la app elija el camino por defecto» | R2 | Débil | Ramsey es marketing. Los estudios de opciones por defecto son de pensiones en Países Bajos y de estados de cuenta en Brasil (este último, sin leer el artículo). R4 cita lo contrario: una sugerencia que no se entiende parece arbitraria. Esto lo decide Wilmer como producto, no la evidencia. Además, ella solo vio este paso con datos inventados. |
| 18 | «Tabla corta y el resto a pedido» (CFPB, máximo 4 columnas) | R2 | Plausible, por analogía | La regla del CFPB es para la tabla que proyecta los pagos de una hipoteca, no para un historial. Y no se sabe qué ejemplo cargó Wilmer. Con el de la bienvenida, la tabla mide 1 pantalla y empieza en y = 1.654. Lo largo de Progreso es la lista de logros: 370 de 467 palabras (V1). Además eran pagos que ella no hizo: «no le encontró sentido» puede ser por eso. |
| 19 | «Medhi: 48 de 90 no sabían que había algo abajo; calza al pie de la letra» | R2 | No aplica aquí | Lo leí en el PDF: de esos 48, **40 nunca habían usado un celular** y 8 solo lo usaban para llamar. Eran teléfonos de botones, de 2008 a 2010. Ella tiene teléfono inteligente. Lo que sí es plausible es la parte de NN/g con personas que leen con esfuerzo: poner lo importante arriba. |
| 20 | «Mostrar el idioma en la primera pantalla» | R2 | Plausible, por la sesión | La literatura que cita es de empresas que venden traducción. Lo que lo sostiene es la sesión y el código: `S.lang=/^en/i.test(navigator.language…)`. |
| 21 | «Letra grande, sin textos chiquitos que compitan» | R2 | Sólido, en la dirección | Lo apoyan NN/g con 123 personas de 65+ en 5 países (leído), una revisión de 132 estudios (por resumen), la sesión y Wilmer con vista 20/20. Cuatro fuentes distintas apuntan igual. |
| 22 | «Voz o lectura en voz alta» | R2 | No aplica aquí | La evidencia (0 de 20 terminaron con texto, 72 % con voz) es de personas que no leen. Ella lee. |
| 23 | «Hace falta una persona al lado» (Medhi) | R2 | Plausible | La población leía mucho menos que ella, pero calza exacto con la sesión: Wilmer tuvo que llevarla pantalla por pantalla. Es la advertencia más incómoda. Puede que ninguna pantalla, por sí sola, alcance para alguien como ella. |
| 24 | «Debt Payoff Planner pide 3 datos por deuda; Homecoming pide 5–6» | R2 | Débil | No hay capturas. La cuenta no incluye el nombre ni el día de pago de la otra app. |
| 25 | «Undebt.it tuvo que crear un modo fácil» | R2 | Débil | La fuente es la ayuda de la propia app. Que exista un modo fácil no prueba que la tabla completa fallara. |

### R3 · Primer uso y recorridos

| # | Regla o hallazgo | Informe | Veredicto | Por qué |
|---|---|---|---|---|
| 26 | «La capa oscura no bloquea. Tocar una pestaña cierra el recorrido, lo marca como visto y no vuelve» | R3, M3 | Sólido | Está medido dos veces con toques reales, 3 de 3 (V3), y está en el código (`case 'tab': if(tourI>=0) endTour();`). Calza con «tocó la pestaña Hoy y volvió a la misma pantalla». |
| 27 | «Recorrido solo para lo que no se descubre usando: la deuda en horas» | R3 | Plausible | Andersen lo apoya bien (leído). Pero choca con la regla 8 del mismo informe: «horas de tu trabajo» es justo lo que no calza para quien no trabaja. |
| 28 | «Máximo 3 o 4 tarjetas» | R3 | Débil | Los datos son de Chameleon, que vende recorridos, y vienen de software de empresa en computadora. El recorrido ya tiene 4 y ella se perdió en la primera. La cantidad no fue el problema observado. |
| 29 | «La ayuda sale cuando la persona llega a la cosa» | R3, R4 | Plausible | Andersen: 40 % más niveles, pero **solo en el juego complejo**; en los otros dos no hubo efecto. Y en uno, el botón de ayuda **bajó** 12 % los niveles y solo 31 % lo usó (leído). Es una advertencia para los «¿Qué es?». |
| 30 | «Salir y seguir tienen que estar donde va la mirada» | R3 | Débil | Sale de estudios del campo visual en personas que manejan. El salto al teléfono es del autor, y él lo dice. |
| 31 | «Lo que parece bloqueado tiene que estarlo; lo que se cierra tiene que poder volver» | R3 | Sólido lo medido, débil lo demás | Que hoy es impredecible está medido. Si conviene bloquear o no, los estudios se contradicen (Kelleher y Pausch contra Andersen). |
| 32 | «Que ninguna pregunta pida cuentas de cabeza» | R3 | Plausible | Peytchev se leyó por resumen. Galesic mide **cuántos abandonan** una encuesta según el tiempo que se anuncia. Ella **no abandonó**: se confundió, se sentó y lo hizo. Los datos de abandono no describen lo que le pasó. |
| 33 | «Aceptar "más o menos" y "no sé"» | R3 | Plausible | Juster y Smith son encuestas a personas mayores de EE. UU. (por resumen). Dato de la sesión: la pregunta 1 ya dice «Un número aproximado sirve» y ella igual «no sabía cuánto poner de aproximado». Decir «aproximado» no alcanzó. |
| 34 | «Preguntar con las palabras de los 4 casos de Costa Rica (salario, negocio, pensión, renta)» | R3 | Sólido el tamaño, débil lo de su caso | «Tu salario neto: lo que te depositan después de las cargas sociales.» no describe a la mayoría de las personas mayores: 44 % tiene pensión contributiva, 17 % no contributiva y ~39 % ninguna (UCR, por resumen). Eso es sólido. Pero R3 dice que «la tester no es un caso raro». Ella vive de una **renta**, no de una pensión. Y las rentas son de 0,5 a 7,6 % del ingreso de los hogares (ENAHO, citado por el mismo R3). Lo común es no tener salario a esa edad; vivir de una renta, no. |
| 35 | Chameleon (72–74 % terminan), Duolingo (+20 %), Vevo (+9,69 %), Baymard | R2, R3 | No aplica aquí | Son vendedores, sin método publicado, con otros productos. Los mismos informes lo advierten. |

### R4 · Mostrar poco a poco

| # | Regla o hallazgo | Informe | Veredicto | Por qué |
|---|---|---|---|---|
| 36 | «Mostrar menos ayuda a entender, más a quien sabe menos» | R4 | Plausible (lo más fuerte del grupo) | Varios estudios apuntan igual: Peters 2007, el CFPB con 858 personas y START en 11 idiomas. El más cercano es Giné: México y Perú, crédito, en español. Pero es un documento de trabajo del Banco Mundial, leído por resumen. Mide elegir entre productos, no manejar la deuda propia, y no separa por edad. |
| 37 | «Esconder lo que casi todos necesitan baja la comprensión» | R4 | Plausible | McDonald (~750 personas, políticas de privacidad) y NN/g (179 personas, menús), los dos por resumen. Importa porque choca con «menos palabras» de R1 y R2. Si se esconde «mínimo» o «plan» detrás de un toque, puede empeorar. |
| 38 | «Un número solo parece arbitrario; necesita una referencia» | R4 | Plausible | Son estudios de laboratorio en EE. UU. (Hsee; Peters 2009). Para ella el problema es otro: «horas de tu trabajo» parte de un salario que no tiene. |
| 39 | «Un número por pantalla» | R4 | Débil | El mismo R4 dice que ningún estudio compara un número contra dos o tres. |
| 40 | «Ni poca ni mucha explicación da confianza» | R4 | Débil | Son estudiantes con notas (103 personas), chistes e inversionistas alemanes. R4 lo dice. |
| 41 | «Explicar una sola vez y después solo nombrar» | R4 | Plausible, con el dato de apoyo mal | R4 se apoya en M2: «mínimo se explica en 7 pantallas». V2 lo bajó a **1**: Armá tu plan, paso 1, «Lo menos que el banco te pide pagar este mes.». En su primer recorrido ella ve **0 explicaciones y 2 menciones**: «Pagás ₡30,000 al mes: justo los mínimos.» y «mín. ₡30,000». Con «mínimo» el problema es que falta. Con las horas sí hay repetición: 6 textos en 5 pantallas. |
| 42 | «Texto que se acorta con el tiempo» | R4 | Débil | No hay nada en apps de plata. Findlater dice que lo que cambia solo confunde. |
| 43 | «Dar información casi no cambia lo que la gente paga» | R4 | Sólido, como advertencia | Seira es un ensayo grande en México. Agarwal usa datos de EE. UU. Miden conducta, no comprensión. Aviso honesto: un texto más claro no garantiza que la gente pague distinto. |
| 44 | «Se nombra antes de explicar: plan, mínimo, tasa, saldo» | R4, M4 | Sólido | Está medido y verificado: los 5 términos más repetidos no se explican donde salen primero (V4). «Tus horas» dice «una tasa de 20 % al año», un número que ella no dio. Matiz de V4: «plan» sí se explica, tarde, en el recorrido. «Póliza» sí se explica, en Armá tu plan. |
| 45 | «El 86 % de los ticos falla una pregunta de interés al 2 %» | R4 | Débil | Sale de la prensa, no del informe de CAF-SUGEF. Es mucho más alto de lo que suelen dar estas encuestas. No usarlo hasta ver el informe. |
| 46 | «Con una sola deuda, Deudas igual muestra "Orden de ataque"» | R4, V2 | Sólido | Está en la captura de V2. La app muestra «Orden de ataque», «La más pequeña primero», «La más cara primero» y «¿Qué es cada camino?», sin decir que con una deuda da igual. |

### Mediciones que no hay que sobrecreer

| # | Hallazgo | Informe | Veredicto | Por qué |
|---|---|---|---|---|
| 47 | «17 de 39 personas simuladas no entendieron "mínimos"; 7 de 39 se quejaron de la letra» | M4 | No aplica aquí (no es evidencia) | Son respuestas de un modelo, no de personas. V4 además encontró que la etiqueta «mínimos» junta tres cosas: 3 personas citan «mínimo», 4 «plan» y 5 «más». |
| 48 | «Su teléfono mide unos 390 px, porque el corte de "próximos pasos" sale a 390×844» | V3 | Débil | Con el alto de Safari (≈664 px), el corte cae en la tarjeta de horas, no en «Tus próximos pasos» (medido hoy). Ella usó v7.4x. Y no se sabe si el teléfono era suyo ni si era iPhone. |
| 49 | «Progreso es la pantalla más densa» | M1 | Corregido por V1 | Es la más larga: de 8 a 10 pantallas a 320 px, contando la caja de logros. No es la más densa. |

## 3. Reglas que se contradicen entre informes

1. **El recorrido.** R2 y R3 dicen que se aprende usando, sin recorrido. R4 cita a Leung: las personas mayores prefieren instrucciones. La sesión va con R4: le sirvió que Wilmer le mostrara. Ninguna fuente separa jóvenes de mayores en la misma prueba.
2. **Menos texto contra esconder texto.** R1 y R2 empujan a menos palabras. R4 muestra que lo escondido casi no se abre y que, si es necesario, baja la comprensión. No se contradicen si lo que se esconde es secundario. Pero ningún informe dice qué es secundario en Homecoming.
3. **El idioma a 390 px.** R1 dice que se ve. R2 dice que no se ve en ningún tamaño. V3 dice que en Chromium sí se ve. Mi medición con el alto de Safari dice que no. La respuesta depende del alto real de la pantalla, y nadie lo midió en un iPhone.
4. **Cuántas palabras.** R1 pone un tope de 110. R2 dice que no hay ningún número defendible. R4 dice que no hay prueba de «un número por pantalla».
5. **Quién elige el camino.** R2 dice que decida la app. R4 dice que una sugerencia que no se entiende parece arbitraria, y cita a Amar: la gente prefiere pagar primero la más pequeña aunque cueste más.
6. **Las horas.** R3 dice que es lo único que merece recorrido. R3 mismo (regla 8) y R4 dicen que «horas de tu trabajo» no calza con quien no trabaja.
7. **El «¿Qué es?».** R2 y R4 lo ven como buena revelación progresiva. Andersen, citado por R3, encontró que un botón de ayuda bajó el progreso en un juego, y solo el 31 % lo usó.
8. **El tamaño de letra.** R1 pone 16 px de piso y dice que ella probablemente necesita de 17 a 20. Sus propios datos de visión (Calabrèse) ponen 12–13 px por encima del tamaño crítico de una persona de 68.

## 4. Donde la medición verificada contradice a la investigación (y al revés)

- **V2 contra R4:** «mínimo» se explica en 1 pantalla, no en 7, y ella no ve ninguna explicación en su primer recorrido. Las horas tienen 4 nombres, no 10.
- **V3 contra R2:** en Chromium, a 390×844, «Español» sí se ve. R2 copió el dato de M3 antes de la verificación. También copió «1.252–1.313 palabras» (son 1.230–1.291), «399–408 en letra de menos de 14 px» (son 377–386) y «111–154 palabras en el paso 1» (se ven 89–132, porque «¿Dónde la encuentro?» abre cerrado).
- **V1 contra R1:** Progreso es largo por una caja con su propio desplazamiento, y esa caja tiene degradado. Detrás del recorrido se leen 45–53 palabras, no 64, y con poco contraste.
- **V1 contra R2 y la sesión:** lo que hace larga a Progreso es la lista de logros, no el historial. Con el ejemplo de la bienvenida, el historial tiene 5 filas y mide 1 pantalla.
- **V4 contra M4:** «plan» y «póliza» sí se explican en alguna parte. R4 ya lo tenía bien para «plan».
- **V4 y la sesión:** en ninguna de las 84 versiones las 3 preguntas dicen «mínimo». «No entendió los mínimos en las 3 preguntas» no puede ser literal. Probablemente lo vio en Deudas, o es memoria mezclada.
- **Al revés, el código contra R1:** R1 dice «ningún degradado»; la lista de logros sí lo tiene.

## 5. Un supuesto que ningún informe midió: el alto de la pantalla

Todos midieron en Chromium con 844 px de alto a 390 de ancho. En Safari de un iPhone de ese ancho, con la barra del navegador abierta, el alto útil es de unos 664 px. **Ese número es de memoria; no lo medí en un iPhone.** Instalada como app, el alto se acerca más a 844. Medí lo mismo con los dos altos, con los datos de M3 (₡80.000 / ₡20.000 / ₡250.000):

| Pantalla | 390×844 (lo que midieron todos) | 390×664 (aprox. Safari con barra) |
|---|---|---|
| Bienvenida en inglés: «Español» (781–824 px) | Se ve entero | No se ve: faltan 160 px |
| Bienvenida en español: «Español» (735–777 px) | Se ve | No se ve: faltan 113 px |
| «Tus horas»: «Entrar» (627–677 px) | Se ve | Cortado, faltan 13 px |
| Hoy, persona nueva: palabras a la vista | 63 de 177 | 44 de 177 |
| Hoy: «Tus próximos pasos» (698–726 px) | Se ve, y ahí se corta | No se ve; el corte cae en la tarjeta «Tu deuda en horas de tu vida» |
| Recorrido, paso 1: palabras legibles fuera de la tarjeta | 51 | 27 |
| «Saltar» y «Siguiente» (188–241 px) | Se ven | Se ven |

**La letra.** Revisé qué letra dibuja Chromium aquí: Liberation Sans (con las medidas de Arial) para el texto y Liberation Serif (medidas de Times) para los títulos. El iPhone usa San Francisco y Georgia, que es más ancha que Times. En el iPhone, los títulos pueden partirse en más renglones. No lo medí.

**Qué significa:** los números de «se ve sin bajar» a 390 son el caso optimista. Sirven para comparar pantallas entre sí, no para decir qué ve una persona en Safari. Nadie midió a 360 px, el ancho típico de un Android barato.

## 6. Lo que Wilmer NO debería creerse

1. **Que hay un número de palabras por pantalla con respaldo.** El «110» es de gente navegando en computadora en 2005, y mide tiempo, no comprensión.
2. **Que la evidencia contra los recorridos es «alta» para gente como ella.** Es de apps sencillas y gente de un panel. Para mayores apunta más bien a que quieren que les muestren, y eso fue lo que funcionó con ella.
3. **Que Medhi prueba que ella no sabía desplazarse.** Eran personas que nunca habían usado un celular.
4. **Que las 39 personas simuladas son datos.** Son un modelo hablando.
5. **Que «mínimo» se explica de más.** Se explica una vez, en Armá tu plan, a 13 px. En su primer recorrido, ninguna.
6. **Que la tabla de pagos es lo que hace larga a Progreso.** Con el ejemplo de la bienvenida, lo largo es la lista de logros. Decí qué ejemplo cargaste.
7. **Que a 390 px el idioma se ve.** En Chromium con 844 px de alto, sí. Con la barra de Safari, probablemente no.
8. **Que su caso es común en Costa Rica.** Lo común a esa edad es no tener salario. Vivir de una renta no es común.
9. **Que «si a una de 60 le cuesta, a una de 20 la abruma» está probado.** Es una hipótesis tuya. No hay ninguna observación de gente joven, y lo que dicen los estudios con jóvenes es que se saltan todo, no que se confunden leyendo.
10. **Que 16 px o 20 px son números de la ciencia.** La dirección sí lo es («más grande y más oscuro»). El número, no.
11. **Los números con decimales (1.313 palabras, 92,5 %, 55 h).** Salen de Chromium en Linux, con otra letra, otro alto y datos inventados. Sirven para comparar, no como lo que ella vio.

## 7. Lo que sí está bien apoyado (para ser justo)

- **Letra chica y gris para mayores:** cuatro fuentes, la sesión, Wilmer, y está medido (de 89 a 93 % de las palabras bajo 16 px; dos tercios en gris).
- **El recorrido se cierra con un toque, sin aviso, y no vuelve:** medido 3 de 3 y está en el código.
- **Palabras de banco antes de explicarse:** «Tu ritmo. Tu plan.» y «Tu plan empieza con este número.» antes de que haya plan; «justo los mínimos» sin explicar; «una tasa de 20 % al año» que ella no dio.
- **«Tu salario neto… cargas sociales» no calza** con quien no tiene salario. Datos oficiales más la sesión.
- **Las fórmulas de legibilidad no ven el problema.** Lo dicen R1, M4, V4 y la sesión.
- **«Muchas cajas» es medible:** 8 a 9 cajas, de 2,2 a 2,6 pantallas de alto, y el botón para seguir nunca se ve sin bajar a 320 px.
- **Mostrar menos y lo clave primero ayuda más a quien sabe menos.** Varios estudios; el más cercano es de México y Perú.

## Archivos (en esta carpeta)

- `medir.py` → `medidas.json`: la bienvenida en inglés y en español, «Tus horas» y Hoy (con el recorrido y sin él), a 390×844, 390×664 y 320×568.
- `fuente.py`: qué letra dibuja Chromium de verdad (Liberation Sans y Liberation Serif).
- `capturas/`: `bienv-en-*`, `hoy-*` y `tour1-*` con `-base`. Las que terminan en `-lib` o `-dejavu` son de una primera corrida con la misma letra y dan lo mismo; el nombre «dejavu» era un supuesto mío que `fuente.py` desmintió.

## Cómo llegué aquí

- **Qué supuse.**
  - Que la sesión es un relato de memoria y que cada frase de Wilmer puede tener un detalle corrido. Por eso separé lo que ella hizo de lo que Wilmer concluye.
  - Que las verificaciones valen más que los informes que verifican, cuando se contradicen. Revisé que cada verificación mostrara su captura o su número.
  - El alto de Safari (664 px) lo tomé de memoria. Puede estar corrido unos 20 a 80 px según el modelo y si la barra está chica o grande.
- **Qué pesé más.**
  - Las fuentes que pude leer en su texto: NN/g, Medhi, Andersen y el artículo de las 111 palabras. Ahí encontré los tres errores más grandes (Medhi, 111 palabras, el límite de NN/g a apps sencillas).
  - El código y git, por encima de lo que dicen los informes del código.
  - Lo que le pasó a ella, por encima de cualquier regla general.
- **Dónde tengo dudas.**
  - No pude abrir las fuentes bloqueadas, igual que los otros agentes. Los veredictos sobre Giné, GOV.UK, UCR, INEC y CAF-SUGEF dependen de resúmenes.
  - Lo de Chrome en Android y el tamaño de letra del sistema lo sé de memoria; no lo medí.
  - «Sólido» y «plausible» son juicio mío. Otra persona podría mover 5 o 6 filas un escalón.
- **Sesgos que pudieron influir.**
  - Me pidieron ser escéptico, y eso empuja a bajar veredictos. Para compensar, dejé una sección de lo que sí está bien apoyado y marqué «sólido» donde había datos.
  - Soy el mismo tipo de modelo que escribió los informes. Puedo pasar por alto lo mismo que ellos.
  - Una sola persona real guía todo, y es una persona fuera del perfil típico. Eso vale para los informes y vale para mí.
