# Narrativa para redes: qué decir, contra qué, y cómo

3 nov 2026 (22:48 del 2 nov, hora CR). Pedido de Wil, 3 nov 04:46:07Z: «cómo pelotear la imagen para redes sociales, cuál va a ser la narrativa, cómo podemos diferenciarnos… mucha gente dice… ya Claude puede hacer esto, ya GPT puede hacer esto».

Es un análisis. No se construye ni se publica nada. Los ejemplos de posts son borradores para discutir, no textos aprobados.

**Cambio después de la revisión de Fable (3 nov ~05:00Z).** Fable encontró que mi primera recomendación, «Tu compañero de quincena», prometía algo que la beta no hace: la app trabaja por mes y la quincena completa va después de la beta (spec, línea 529); las cajitas de la quincena son del PRO (línea 1393). Lo comprobé en el spec y tiene razón. Cambié la narrativa A a **«Cuando te pagan»**: el evento de calendario del día de pago y la lista «Cuando te pagan» sí existen (línea 523). También pasé los posts al lenguaje de la app («horas a casa», montos con coma). La opinión de Fable va completa y aparte al final (sección 9), sin fundirla con la mía.

---

## 1. La objeción «ChatGPT o Claude ya hacen esto»

### Qué es cierto

Un chatbot puede hacer la cuenta. Si le das tus deudas, tasas y salario, te arma una bola de nieve o una avalancha, te explica la diferencia y te dice cuánto pagar. Gratis, en la versión sin pago (de memoria, no comprobado hoy). Negarlo sería mentir, y la gente que hace la objeción lo sabe porque lo probó.

### Qué no es cierto

El chatbot contesta. No acompaña. La diferencia está en cinco cosas que se pueden mostrar:

| | Un chatbot | Homecoming |
|---|---|---|
| Quién empieza | Vos. Tenés que saber qué preguntar. | La app. Te hace 3 preguntas. |
| El mes siguiente | Le volvés a escribir tus números, o confiás en lo que recuerde. | Tocás «Ya pagué» y el plan se ajusta solo. |
| El día de pago | No sabe que te pagaron. | Recordatorio en tu calendario; la pantalla Hoy dice qué pagar. |
| La cuenta | Puede equivocarse, y cada respuesta sale distinta. | Misma regla siempre, probada contra una cuenta independiente (240 escenarios, `pruebas/mathcheck.py`). |
| Tus datos | Van a un servidor de una empresa de EE. UU. | Sin cuenta, sin conectar el banco; viven en tu teléfono (versión gratis). |

La frase que resume la diferencia: **el chatbot te contesta si sabés qué preguntar; Homecoming te pregunta a vos y se acuerda.**

### Lo que hay que vigilar

- OpenAI compró en octubre de 2025 a Roi, una app que se vendía como compañero financiero con IA (TechCrunch, 3 oct 2025). Fue para quedarse con el equipo; Roi cerró. No encontré ninguna función de finanzas anunciada en ChatGPT por eso. Pero es una señal: la palabra «compañero» y las finanzas personales son terreno al que va la IA grande. La ventaja de Homecoming no puede ser «hacemos lo que la IA no puede». Tiene que ser «hacemos esto para esta gente, en este país, y lo hacemos fácil».
- **No hay que posicionarse contra la IA.** Hay que hablar de lo que la app hace. La razón principal es de tamaño y de marca: pelear contra ChatGPT te pone a su lado en la comparación. (Primero escribí que también sería hipócrita porque Homecoming se construye con IA. Fable dice que eso exagera, y tiene razón: usar IA para construir no impide decir que un chat no es un plan.)

---

## 2. Tus argumentos, uno por uno

| Argumento de Wil | Fuerza | Por qué |
|---|---|---|
| Ayuda a pagar deudas | **Fuerte** | Es el trabajo central y es concreto. Límite: no se puede prometer un resultado («salí de deudas en X meses») sin pruebas de usuarios reales. |
| Hecho para Costa Rica | **Fuerte, si se muestra** | Dicho así, cualquiera lo dice. Se vuelve fuerte con detalles que un extranjero no pondría: quincena, aguinaldo, marchamo, Riteve, pólizas en préstamos, la tasa tope del BCCR cuando no sabés tu tasa, colones, voseo, un barrio josefino de verdad en el arte. El detalle es la prueba. |
| Es un compañero | **Medio: bien la idea, mala la palabra** | «Companion» es la palabra que usa toda app de IA, Roi incluida. Además, Homecoming no es un chat: si decís «compañero», alguien espera conversar. El compañerismo se muestra con conducta: aparece el día de pago, celebra lo que pagaste, nunca te regaña, no tiene rachas que se rompen (spec §9). El tarrito ya es ese personaje (DECISIONES, línea 281). Mostralo; no lo digas. |
| Recomienda, no ordena | **Medio: es el tono, no la diferencia** | Los chatbots también recomiendan, y por diseño evitan dar órdenes. Contra ChatGPT no diferencia. Contra el banco, el gurú de YouTube y el «dejá el cafecito», sí. Úsalo como voz de la marca, no como argumento. |
| Sale más barato que pagar Claude o GPT | **Débil. Recomiendo no usarlo.** | (1) ChatGPT tiene versión gratis, y casi todos los que hacen la objeción la usan gratis. (2) ChatGPT Go cuesta unos US$8 al mes en EE. UU. y 110 pesos mexicanos en México; una alianza con Rappi lo ofrece en Costa Rica (precio local sin comprobar). Contra US$4,99 la diferencia es poca. (3) Comparar precio te pone en la categoría «un ChatGPT más barato», que es justo la que querés evitar. (4) El plan para salir de deudas en Homecoming es gratis. Ese es el argumento de precio: «el plan es gratis», no «somos más baratos que un chatbot». |

---

## 3. Diferenciación más allá de las horas

En orden de fuerza. Cada una con lo que la respalda hoy.

1. **No hay que saber de finanzas para empezar.** Tres preguntas y un plan. Ni tasa, ni amortización, ni «¿qué le pregunto?». Respaldo: onboarding de 3 preguntas; «No la sé» usa la tasa tope legal. Es la respuesta más honesta a la objeción, porque ataca la caja en blanco del chatbot sin nombrarlo.
2. **Vive al ritmo del pago tico.** Quincena, aguinaldo, marchamo, Riteve, salario escolar. Respaldo: Tu plata reparte el aguinaldo y aparta los gastos del año. Ojo: en la beta la app trabaja por mes; la quincena completa va después (spec, línea 529). Hoy se puede prometer el día de pago, no la quincena.
3. **Se acuerda y aparece.** «Ya pagué», «Me cayó plata extra», recordatorios en el calendario, Progreso. El chatbot olvida el contexto o no lo tiene; esta app es la libreta.
4. **No te regaña y no te engancha con trucos.** Sin rachas que se rompen, sin escasez falsa, sin avisos a la hora de la ansiedad (spec §9). Esto es raro en apps de plata y se puede decir en una frase.
5. **Tus números no salen del teléfono.** Sin cuenta, sin banco conectado. Mint cerró en 2024 y sus usuarios perdieron su historial (de memoria). Ojo: con el respaldo automático del PRO los datos salen cifrados; la frase solo vale para la versión gratis. App tiene que confirmar la frase exacta antes de publicarla.
6. **La cuenta está probada.** Fuerte para la confianza, aburrido para un post. Va en la página de la app y en respuestas a comentarios, no como gancho.

Las horas siguen siendo el mejor **gancho**: una cifra que nadie te dio antes. Pero no son la diferencia de fondo. La diferencia es 1 + 2 + 3.

---

## 4. Tres narrativas

### A (recomendada). «Cuando te pagan» (antes: «Tu compañero de quincena»)

**Idea:** el día de pago, Homecoming te dice en una frase qué hacer con esa plata. Vos decidís. Las horas son el gancho; el día de pago es la promesa. La palabra «quincena» se usa como escena («llegó la quincena»), nunca como función, hasta que la app la tenga.

**Por qué primero:** es local, concreta y repetible (hay un momento cada pago para publicar). Contesta la objeción sin nombrar a la IA. Y la fecha calza: el marchamo 2027 salió al cobro el 2 de noviembre y el aguinaldo llega a más tardar el 20 de diciembre. La beta sale justo en la temporada de más plata y más presión del año.

**Riesgo:** el aviso del día de pago es un evento de calendario, no una notificación de la app. Solo llega si la persona agregó el calendario. Los posts no pueden insinuar que la app «te avisa sola».

Posts de ejemplo:

> **Facebook, imagen + texto**
> Llegó la quincena.
> Ya salió el alquiler, la luz y el súper.
> Te quedan ₡85,000 y tenés tres deudas.
> ¿A cuál le pagás primero?
> Homecoming te lo dice en una frase. Vos decidís.
> El plan es gratis.

> **Reel / TikTok, 15 s** (escena: parada de bus en Desamparados, 6:10 p. m., block pintado y verja de lanzas atrás)
> Cuadro 1: alguien ve su calendario: «Hoy te pagan. Abrí Homecoming y seguí la lista.»
> Cuadro 2: abre Homecoming. Pantalla Hoy: qué pagar este mes.
> Cuadro 3: toca «Ya pagué». El tarrito se llena. «Pago registrado. 11 horas a casa.»
> Texto final: «Cuando te pagan, Homecoming te dice qué sigue.»

> **Diciembre, carrusel de 3**
> 1. «El aguinaldo llega una vez al año. Las deudas, cada mes.»
> 2. «Homecoming te muestra cuánto apartar para el marchamo y cuánto podría ir a la deuda.»
> 3. «Vos decidís cuánto. El resto también es tuyo.»

### B. «Las horas que te devolvés»

**Idea:** tu deuda no se mide en colones; se mide en horas de tu vida trabajando para el banco. Cada pago te devuelve horas. *Homecoming* = volver a casa.

**Por qué no primero:** es el gancho más fuerte, pero solo. Una vez que entendiste la cifra, la idea se agota. Y puede sentirse como culpa: a alguien con mucha deuda, «1.300 horas» le puede dar vergüenza en vez de ganas. Siempre va con la salida al lado.

**Lo bueno:** explica el nombre en inglés, que para buena parte del público necesita explicación.

> **Facebook / Instagram, imagen con un número grande**
> Tu tarjeta no te cuesta ₡1,200,000.
> Si ganás ₡600,000, te cuesta 346 horas de trabajo.
> Cada pago trae horas a casa.
> Homecoming las cuenta por vos.

> **TikTok, 20 s** (alguien en la cocina de una casa de block con techo de zinc, sacando la cuenta en una libreta)
> «Hice la cuenta. Le debo 346 horas a la tarjeta.»
> «Este mes pagué ₡25,000 de más. Son 7 horas a casa.»
> Texto final: «Homecoming. Volver a casa.»

### C. «Sin saber de finanzas»

**Idea:** no tenés que saber qué es una tasa ni una amortización. Respondés tres preguntas y tenés un plan.

**Por qué tercera:** es la más honesta contra la objeción de la IA, pero es fría como campaña. Sirve mejor como respuesta fija en comentarios y en la página de la app.

> **Post corto**
> No sabés tu tasa de interés. No pasa nada: casi nadie la sabe.
> Homecoming te hace 3 preguntas y arma tu plan.
> Si no sabés la tasa, la app usa la más alta que permite la ley. Así tu plan no se queda corto.

> **Respuesta lista para el comentario «eso lo hace ChatGPT»**
> Sí, ChatGPT te hace la cuenta si sabés qué preguntarle y le volvés a escribir tus números cada mes. Homecoming te pregunta a vos, se acuerda de lo que pagaste, te avisa el día de pago y la cuenta está revisada. Y el plan es gratis. Son cosas distintas: una contesta, la otra acompaña.

---

## 5. Reglas para cualquier post

1. **Costa Rica real (ARTE-SIN-POSTAL).** Barrio josefino: block pintado, casas pegadas, techo de zinc, verja de lanzas, parada de bus, pulpe, feria, SINPE. Nada de playa, palmeras, perezosos, tucanes ni «pura vida» de folleto turístico. Ni pobreza ni lujo.
2. **No atacar a la IA ni nombrar marcas.** Ni ChatGPT, ni Claude, ni bancos (BAC, BN, Popular) en anuncios. Riesgo legal de marca y riesgo de verse chiquito.
3. **No prometer resultados.** Nada de «salí de deudas en 12 meses» hasta tener casos reales con permiso.
4. **No decir «asesoría financiera».** Decir «plan» y «cuenta». Si dar recomendaciones sobre deudas está regulado en Costa Rica no está comprobado; ya está en la lista para el abogado antes de lanzar.
5. **Toda cifra se puede comprobar en la app.** Si un post dice 346 horas, la app tiene que dar 346 con esos datos.
6. **El tono es el de la app.** Recomienda, no regaña. Nada de «dejá el cafecito».

---

## 6. Lo que falta antes de publicar

- **Prueba barata con la beta:** mostrarles las tres frases (A, B, C) a 10 personas de la beta y preguntarles dos cosas: cuál entienden sin explicación y cuál le mandarían a alguien por WhatsApp. Eso decide mejor que este documento.
- **Testimonios con permiso:** pedir en la encuesta de la beta si se puede citar a la persona (con nombre de pila o sin nombre).
- **Dónde publicar:** Facebook sigue siendo la red más grande en Costa Rica, y WhatsApp es por donde se comparte. No pude comprobar cifras de TikTok ni de Instagram para 2026 (el sitio de DataReportal está bloqueado en esta sesión). No decidir plataforma con mis datos; con los de la beta.
- **El nombre en inglés.** «Homecoming» necesita explicación para parte del público. La narrativa B lo explica; la A no. No propongo cambiarlo, pero hay que decidir dónde se explica.

---

## 6b. La imagen (qué se ve)

Fable marcó que esto quedó corto. Mi propuesta, para discutir:
- **La cara de la marca es el tarrito** (ya es el compañero en la app). La casa tica es el escenario, no el protagonista.
- **Dos tipos de pieza:** ilustración del barrio con el tarrito para el gancho, y capturas reales de la app para la prueba («esto es lo que ves»). Nunca una captura retocada que la app no muestre.
- **Formatos:** vertical 9:16 para reels y TikTok; 4:5 para el feed de Facebook e Instagram; una imagen cuadrada simple que se lea bien reenviada por WhatsApp.
- El arte sale de un modelo de imagen con prompt y referencias, como el resto de la app (regla 7 de CLAUDE.md). Diseño haría los prompts cuando elijás la narrativa.

## 7. Lo que recomiendo

Narrativa A, «Cuando te pagan», con las horas como gancho de los posts y la respuesta de C fija para los comentarios sobre la IA. Sacar del discurso el argumento «más barato que Claude o GPT» y cambiarlo por «el plan es gratis». Mostrar el compañerismo con lo que la app hace, no con la palabra. Antes de invertir en arte o en anuncios, probar las tres frases con 10 personas de la beta.

---

## Cómo llegué aquí

- **Leí:** spec §1, §2 y §9 (`claude/dreamy-faraday-wt46rh`); DECISIONES y las verificaciones del 28 set sobre contexto tico y apps (`claude/investigacion-finerd`); el informe de Tricount del 31 oct; la memoria del project (PRO, ARTE-SIN-POSTAL, simpleza).
- **Supuse:** que la versión gratis no manda datos fuera del teléfono; que la quincena se resuelve antes del lanzamiento; que el plan para salir de deudas sigue gratis (regla del 29 set). Las tres hay que comprobarlas con App antes de publicar.
- **Dudas:** no tengo datos de cómo reacciona el público tico a cada frase. Todo el capítulo 4 es criterio, no evidencia.
- **Sesgo occidental:** las ideas de «posicionamiento», «gancho» y «categoría» vienen del marketing de startups de EE. UU. Pueden no calzar con cómo se recomienda algo en Costa Rica, que probablemente es de boca en boca y por WhatsApp. Tampoco tengo oído tico para saber si un post suena forzado: eso lo juzgan Wil y la beta.
- **Conflicto de interés:** soy Claude, y la objeción nombra a Claude. Anthropic vende Claude Pro. Traté de conceder lo que los chatbots hacen bien, pero mi juicio sobre este punto no es neutral. Por eso la revisión de Fable va aparte.

## Fuentes

| Fuente | Qué dice | Evaluación |
|---|---|---|
| TechCrunch, 3 oct 2025, compra de Roi por OpenAI | Compra para quedarse con el equipo; Roi cierra | Prensa tecnológica de EE. UU., confiable en hechos de empresas. Leí solo el resumen del buscador. La lectura de que ChatGPT va a dar consejos financieros es especulación de Engadget, no de OpenAI. |
| Guías de precio de ChatGPT Go (glbgpt.com, cometapi.com, geotoolbox.ai) | Go ~US$8/mes en EE. UU. | **Poco confiables:** son revendedores de acceso a IA, con interés comercial. No es la página de OpenAI. Solo como orden de magnitud. |
| Merca2.0 (alianza Rappi–ChatGPT Go) | Go en 9 países con Costa Rica; México desde 110 MXN | Prensa de mercadeo mexicana. No vi precio para Costa Rica. Sin comprobar en la fuente primaria. |
| NapoleonCat, set 2026 | 4,69 millones de usuarios de Facebook en CR (86,4 % de la población) | Herramienta comercial que cuenta audiencias de anuncios, no personas. La cifra está inflada por cuentas duplicadas. Sirve para decir «Facebook es grande», no para un número. |
| DataReportal 2025 (resumen del buscador) | 3,83 millones de identidades en redes en enero 2025 | Kepios, metodología pública, pero ellos mismos avisan que no son personas únicas. El informe 2026 no abrió (red bloqueada). |
| Verificación 4-tico (28 set 2026), interna | Marchamo al cobro el 2 nov 2026; aguinaldo a más tardar el 20 dic | Basada en La República y La Nación; algunas notas de La Nación llevan la marca «nota ia». Cifras cruzadas en la verificación. |
| Verificación 6-apps (28 set 2026), interna | Datos de deuda de hogares (El Financiero, 13 jun 2026) | La misma nota de El Financiero tiene errores de precios de apps; sus cifras de deuda vienen de UCR, INEC y Sugef, que no se abrieron. |
| De memoria, sin comprobar hoy | ChatGPT gratis; Claude Pro US$20; Mint cerró en 2024 | Lo marco así porque no lo abrí. |

---

## 9. La opinión de Fable, aparte y completa

Revisor independiente: Fable, contexto nuevo, esfuerzo high, 3 nov 2026 ~04:52–04:55Z. Primero escribió su opinión sin leer este documento; después lo revisó. Va tal cual, sin editar. Sus puntos 1, 2, 4, 5 y 6 ya se aplicaron arriba; el 3 se aplicó en parte (la conclusión se mantiene, el argumento de la hipocresía se quitó).

### Su opinión propia (antes de leer el documento)

(a) La objeción es medio válida. Un chat sí calcula horas de vida y arma una bola de nieve si uno sabe pedirlo. El punto es que este público no sabe pedirlo, no vuelve cada mes solo y el chat no guarda las deudas ni avisa. Respuesta honesta: «un chat te explica; Homecoming te acompaña con tu plan guardado». No negar que alguien disciplinado con ChatGPT llega al mismo lugar.

(b) Fuerte: hecho para Costa Rica (aguinaldo, marchamo, tope BCCR, colones), estado + recordatorios, no da órdenes. Débil: «sale más barato que Claude/GPT», porque ChatGPT gratis existe y además mete a los chatbots en la conversación, que es lo que Wil no quiere. «Construida con IA» no le importa al usuario y puede restar confianza.

(c) Diferenciación: el calendario tico, privacidad (nada en servidor), 3 preguntas, tono sin culpa (sin rachas, tarrito).

(d) Narrativa: no mencionar ChatGPT/Claude. Hablar del problema en lenguaje de barrio. Post 1: «¿Cuántas horas de tu vida le debés a la tarjeta? Metés el salario, metés lo que debés, y te lo dice en horas. Gratis, sin cuenta, todo queda en tu teléfono.» Post 2: «En diciembre cae el aguinaldo. Homecoming te dice cuánto se lleva la tarjeta y cuánto te queda si pagás primero la más chiquitica.» No prometer «salís de deudas».

### Veredicto

Se puede entregar diciendo X: el análisis es sólido y honesto, pero la narrativa recomendada (A, «compañero de quincena») promete algo que la app gratis no hace hoy. Hay que entregarlo con esa advertencia arriba, no escondida en un «riesgo».

### Dónde no estuvo de acuerdo (del más grande al más chico)

1. Narrativa A promete quincena; la app trabaja por mes. Spec líneas 513, 529 y 1393. Recomienda «día de pago» o «cuando te pagan», que sí existe (línea 523), o mezclar B + C: horas como gancho, 3 preguntas como promesa.
2. «Aparece cuando te pagan» es más de lo que hay: la app no manda notificaciones; manda un .ics al calendario.
3. Sesgo Claude, suave pero está: el argumento de la hipocresía protege a la IA más de lo necesario. La tabla de la sección 1 es justa. «Yo también soy Claude y también concluí que no hay que comparar precios; desconfiá de los dos en ese punto y que Wil lo decida con la beta.»
4. Los posts no usaban el lenguaje de la app: el toast real dice «Pago registrado. {hours} horas a casa.» y la app escribe los montos con coma (₡90,000). «Horas a casa» además explica el nombre sin decirlo en inglés.
5. Suenan a Costa Rica, con dos excepciones: «usa el tope legal del BCCR para no quedarse corto» (sujeto ambiguo) y «Lo demás es tuyo. Disfrutalo.» (puede leerse como permiso para gastar).
6. «Cómo pelotear la imagen» quedó corto: no decía qué se ve (tarrito o casa, capturas o ilustración, formatos).

### Dónde estuvo de acuerdo (verificado por Fable)

Spec §9 (sin rachas que se rompen ni escasez falsa); Tu plata con aguinaldo y gastos del año; el tarrito como compañero (DECISIONES, línea 281); la cuenta del post B (346 h y 7 h); «más barato que Claude/GPT» es débil y «el plan es gratis» es mejor; las fuentes están bien evaluadas; el sesgo occidental está declarado y la prueba con 10 personas de la beta lo compensa.

### Lo que Fable no pudo revisar

Qué es la tarjeta A/B/C de la quincena y si sigue abierta; precio de ChatGPT Go en CR y cifras de redes (no lo intentó); si el marchamo 2027 salió al cobro el 2 de noviembre; cómo suena cada frase a un tico de a pie.

---

## 10. Correcciones al armar las maquetas (3 nov ~06:00Z)

Al sacar capturas reales de la v7.93 (`beta-prueba`, 747701c8) y con la revisión independiente de las maquetas, salieron errores en este documento:

1. **La bienvenida hace 4 preguntas, no 3** (más el nombre, que es opcional): cuánto debés, cuánto pagás al mes, cuánto te llega y cómo es tu semana. Todo post de C dice «cuatro».
2. **El evento del calendario se llama «Día de pago»** y su texto es «Abrí Homecoming y seguí la lista de Tu plata…». La frase «Hoy te pagan. Abrí Homecoming y seguí la lista.» salió del spec (línea 523), pero no está en el código. También se la pasé a Fable como si fuera un hecho.
3. **El aviso real de «Ya pagué» es «Pago anotado. N horas a casa.»**, no «Pago registrado». La sección 9 cita lo que Fable creyó.
4. **La bienvenida arranca con una tasa de 20 %**, no con el tope del BCCR. El tope solo se usa con «No la sé» en el formulario de una deuda. El post de C que lo mezclaba ya no se usa.
5. **La frase de privacidad es «Tus datos financieros se quedan con vos».** La palabra «financieros» importa: con el calendario sincronizado, el nombre de cada deuda y su día van al servidor.
6. **La quincena:** la v7.93 ya pregunta «¿Cada cuánto te pagan?». La premisa de la sección 4A («la app trabaja por mes») hay que confirmarla con App antes de publicar nada de A.
7. **«A ciegas» fue a medias:** a Fable le pasé hechos de la app, «horas a casa» entre ellos. Por eso su narrativa D se llama igual que B.

Maquetas: https://claude.ai/artifact/B2KVhdRmTB5x37scfYKdCh

## 11. Qué sirve de los skills de marketingskills (3 nov ~07:45Z)

Fuente: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), licencia MIT, actualizado el 31 oct 2026. Leí cuatro `SKILL.md`: `product-marketing`, `copywriting`, `social` y `marketing-psychology`. No instalé nada. Estado de las narrativas (maquetas en el lienzo https://claude.ai/artifact/B2KVhdRmTB5x37scfYKdCh): Wil sigue con E (junta A, C, D y D2: gancho «No tenés que saber de finanzas», horas como pregunta, escena del pago) y E2 (firma «Tus horas tienen dueño. Traelas a casa.»); F quedó descartada. «740 h» es el ejemplo de las capturas: ₡1,850,000 de deuda, ganando ₡2,500 la hora. Donde digo «de ahí saco», la idea es mía a partir del skill, no una regla del skill.

**Sesgo de la fuente:** está escrito para software de EE. UU. que se vende a empresas. Algunas tácticas no sirven para gente endeudada; por ejemplo «Don't miss out», escasez o urgencia. Esas no las uso.

### 11.1 `product-marketing`: nos falta el documento base

El skill arma un documento de contexto que leen todos los demás. Nosotros no lo tenemos. Las partes que más nos sirven son estas:
- **Lenguaje del cliente:** frases textuales de la gente de la beta. Hoy usamos frases nuestras.
- **Objeciones con respuesta:** «ChatGPT ya hace esto», «no quiero poner mis datos», «me da vergüenza ver el número».
- **Las cuatro fuerzas para cambiar:**
  - Empuje: no sé por dónde empezar.
  - Atracción: ver la deuda en horas y que la app sugiera el orden.
  - Hábito: el cuaderno, Excel o no hacer nada.
  - Miedo: la privacidad y la vergüenza.
- **Aprendizajes:** una tabla con lo que gana cada prueba. Sirve para la prueba de la beta.

### 11.2 `copywriting`: tres preguntas para cada frase

Cada frase pasa por tres preguntas:
1. ¿Se puede imaginar?
2. ¿Se puede probar si es verdad o mentira?
3. ¿Podría decirla un competidor tal cual?

| Frase | Imaginar | Probar | Solo nuestra | Lectura |
|---|---|---|---|---|
| ¿Cuántas horas de tu vida les debés a tus deudas? | sí | sí (la app la calcula) | sí | La que más pasa las tres. Va justo después del gancho. Ojo: «a tus deudas» suena raro; con un ejemplo de una sola tarjeta, mejor tu frase «a tu tarjeta». |
| Tus horas tienen dueño. Traelas a casa. | a medias | no | sí | Sirve de firma. El skill pide uno o dos golpes fuertes por pieza, no más. |
| No tenés que saber de finanzas | no | sí | **no** | Es tu gancho y se queda. Aviso: sola, cualquier app para principiantes la podría decir. Por eso siempre va seguida del hecho concreto: «Con 4 preguntas ves tus horas, y después te sugiere por cuál deuda empezar» (las 4 preguntas son la bienvenida; la sugerencia sale después, en «Armá tu plan»). |
| Bajó la deuda ₡26,000 · Horas a casa 10 h | sí | sí | sí | Es la mejor imagen de prueba que tenemos. |

El skill también prohíbe algunas formas que delatan texto hecho por una IA. Encontré dos en nuestras maquetas:
- **Lista de negaciones.** «Sin cuenta, sin banco.» (D2) son dos ausencias seguidas. El skill permite una sola, junto al llamado. Arreglo con la frase de la app: «No necesitás cuenta.»
- **Fragmentos.** El skill permite uno por pieza. El final del feed de E suma «Gratis en la beta, sin cuenta. Costa Rica.»; «Costa Rica.» suelto sobra.

### 11.3 `social`: el reel y la cuenta

- **Los primeros 3 segundos.** Hay que mostrar algo, decir algo y escribir algo, todo a la vez. E y E2 abren con una escena de bus y solo texto. Mejor abrir con el «740 h» rodando, la pregunta en pantalla y una voz que la lea.
- **Subtítulos.** Máximo 2 líneas, de 3 a 5 palabras cada una. Nuestras bandas tienen 3 líneas y hasta 10 palabras. Hay que partirlas.
- **Llamado al final.** `social` pide un llamado; `copywriting` da la fórmula: verbo más lo que la persona recibe. «Homecoming · gratis en la beta» no es un llamado. Propuesta: «Abrí Homecoming y mirá tus horas.»
- **Temas fijos de la cuenta.** El ejemplo del skill pone solo el 5 % en promoción. De ahí saco, para nosotros:
  - Las horas: una deuda común pasada a horas.
  - Cómo funciona: por cuál empezar.
  - Pagos reales y horas a casa, con permiso de la persona.
  - Costa Rica real.
  - Promoción, poca.

### 11.4 `marketing-psychology`: qué principios usamos sin decirlo

- **Aversión a la pérdida.** «Tus horas tienen dueño» funciona por el miedo a perder. En gente endeudada puede dar vergüenza. Por eso siempre cierra con la ganancia: «Traelas a casa».
- **Efecto del gratis** (lo gratis atrae más de lo que su precio haría pensar). De ahí saco: «gratis» va adelante, si de verdad lo es.
- **Efecto meta cerca** (la gente se esfuerza más cuando ve que está cerca de una meta). De ahí saco: los logros de la app («40 horas de vuelta a casa») dan para una serie de posts de hitos.
- **Admitir una debilidad.** Decir «es una beta» puede dar más confianza.
- **Maldición del conocimiento** (quien sabe del tema ya no ve lo que confunde a los demás). Lo que a nosotros nos parece obvio confunde a quien no sabe de finanzas. Confirma la prueba con gente de la beta antes de pagar arte.

### 11.5 Cambios que propongo para E y E2 (sin aplicar todavía)

1. Se queda tu gancho «No tenés que saber de finanzas» de titular. La pregunta de las horas va justo después.
2. Cierre: «[Gratis / Gratis en la beta]. No necesitás cuenta.» El primer pedazo depende de si la app base va a ser gratis siempre; eso lo decidís vos. Quitar «Costa Rica.» suelto y «sin cuenta, sin banco».
3. «No tenés que saber de finanzas» siempre seguido de «Con 4 preguntas ves tus horas, y después te sugiere por cuál deuda empezar».
4. Reel: abrir con el 740 h rodando, bandas de máximo 2 líneas y terminar con el llamado «Abrí Homecoming y mirá tus horas» y la firma «Tus horas tienen dueño. Traelas a casa.».
5. Antes de la beta, escribir el documento de contexto (11.1) con frases reales de 5 a 10 personas de la beta.

## 12. Reels animados de E y E2 (primera iteración, 3 nov de madrugada)

Pedido de Wil (07:45Z): darle movimiento a E y E2, «algo hermoso y catchy y dinámico», con permiso de usar los créditos de Weave y Figma.

- **Dónde están.** Arriba del lienzo de maquetas (tablero «Reels animados · E y E2») y en `/mnt/project-files/narrativa/reels/` (`reel-E.mp4`, `reel-E2.mp4`, `motor-reels.tgz` con el código para volver a sacarlos).
- **Formato.** 1080×1920, 30 cuadros por segundo, 18,5 s, música incluida.
- **Arte.** Tres escenas nuevas con modelo de imagen (calle de block al atardecer, parada de bus, corredor con café), siguiendo ARTE-SIN-POSTAL, y animadas con modelo de video. El resto es arte y capturas de la app. El código no dibuja: solo mueve, recorta y compone.
- **Cómo se hizo.** Una página HTML con una función `render(t)` que dibuja cada cuadro sin depender del reloj; Playwright saca 555 capturas y ffmpeg las une. Así cada cuadro sale igual cada vez.
- **Revisión independiente.** Encontró: llamado final ilegible (pasó de 15 a 18,5 s), titulares que se encimaban, monedas sobre el «10 h», frases muy cortas en pantalla, puntos de pasos que no coincidían con la pantalla, una frase suelta («Lo que pagás por encima de los intereses» → «La mitad se fue en intereses.») y textos muy pegados al borde de arriba. Todo corregido. Arte: pasa la regla.
- **Créditos de Weave gastados.** 30 (imágenes) + 246 (video) + 10 (música) = 286.
- **Pendiente.** Oír la música (no la pude oír), decidir si va voz en off, y probar los dos reels en el iPhone.

## 13. Reels, segunda vuelta (3 nov 15:30–16:20Z)

Correcciones de Wil (15:30Z), todas aplicadas:

- Se quitó «Gratis en la beta». Queda «No necesitás cuenta.».
- Pregunta nueva: «¿Cuántas horas de tu vida se llevan tus deudas?» (ya no se repite «debés… deudas»).
- Se quitó «La mitad se fue en intereses».
- Deudas del ejemplo: «Tarjeta de crédito» y «Préstamo de la asociación» (no «del súper»).
- Ejemplo nuevo, verificado en la app (beta-prueba v7.93): ₡4,900,000 (tarjeta ₡1,300,000 al 34 %, asociación ₡3,600,000 al 14 %), salario ₡605,500 = ₡3,500 la hora → 1,400 h. Pago de ₡85,000 → bajó ₡48,167 → 13 h a casa.
- Arte rehecho: gente en la acera de la parada, con audífonos o viendo el teléfono; bus que dice SABANA; una sola verja (la de afuera) con perspectiva recta; sin intercomunicador; ella llega y entra por el portón, de espaldas.

Gancho de «ajá» con datos de Costa Rica (pedido 15:33Z). **Wil eligió (16:20Z): «De cada 3 días que trabajás, 1 se va en deudas.»** Pie en pantalla: «Promedio entre quienes pagan deudas. Encuesta de Endeudamiento, OCF 2025.» (34 % del ingreso a deudas en promedio). Quedan descartados «Tu aguinaldo todavía no llega y ya tiene dueño» y «1,400 h = 8 meses».

- **Archivos.** `/mnt/project-files/narrativa/reels/reel-E-v2.mp4` (21,7 s) y `reel-E2-v2.mp4` (22 s), ya con ese gancho; `motor-reels.tgz` con el código. También en el lienzo de maquetas.
- **Revisión independiente.** Arreglados: portón que se movía al final, rótulo SABANA cortado, pie de la encuesta muy pequeño y corto, destello del llavero, tarjeta fantasma. Queda menor: el anillo del toque se corta un poco al crecer.
- **Créditos de Weave de esta vuelta.** ~346.
- **Pendiente.** El cable del poste a la pared en la parada es una acometida real; se puede quitar si Wil quiere (otra animación). Probar los reels en el iPhone.

## 14. Reels, tercera vuelta (3 nov 16:51–18:25Z)

Pedidos de Wil y lo hecho:

- **Sol e idioma (16:51Z).** Se quitaron el botón del tema y el de idioma de las capturas de la app dentro del teléfono. **Wil eligió (16:52Z): solo en los reels.** La app beta los conserva hasta la versión nativa.
- **Más fluidez al caminar (16:51Z).** Los videos venían a 24 cuadros por segundo y en cámara lenta se veían a saltos. Parada y corredor: interpolación con ffmpeg a 75 cuadros por segundo (sin problemas en la revisión). Calle: la interpolación con ffmpeg dejaba pies y barrotes fantasma, así que se rehizo con Topaz en Weave a 50 cuadros por segundo (176 créditos). Ahora cada cuadro del reel es distinto. El video de la calle se congela en su último cuadro limpio, porque el original emborrona el portón al final.
- **Llamado final (16:53Z, texto de Wil).** «Abrí Homecoming y empezá a recuperar tus horas.» en E y E2. Queda quieto unos 2,4 s; los reels duran 22,6 s.
- **Archivos.** `/mnt/project-files/narrativa/reels/reel-E-v3.mp4` y `reel-E2-v3.mp4`; `motor-reels.tgz` (código y videos fuente). También en el lienzo de maquetas.
- **Revisión independiente (dos pasadas).** Primera: fantasmas en la calle y llamado final corto; se arreglaron los dos. Segunda: sin bloqueos ni arreglos pendientes; queda un rastro leve bajo el zapato en 4 cuadros (0,13 s).
- **Créditos de Weave de esta vuelta:** 176.

## 15. Reels, cuarta vuelta (3 nov 18:52–19:35Z)

Pedidos de Wil (18:52–18:54Z) y lo hecho:

- **«h» del contador.** Estaba 53 px más alta que los números; ahora comparte la línea base (medido al píxel en E y E2).
- **Bolsito con el logo viejo.** Imagen nueva del colgador con el logo vigente (la «h» abstracta de la app), en crema y albaricoque sobre el bolso azul.
- **Frase «Con 4 preguntas ves tus horas».** Consulta con Fable: «¿qué horas?» ya lo responde el contador; «¿qué preguntas?» no, porque solo se ve una. Propuesta recomendada: «Decís cuánto debés y cuánto ganás.», y el teléfono muestra también la pregunta del salario (605,500). Segunda opción: «Cuatro preguntas que ya sabés contestar.» Tarjeta a Wil; los reels v4 llevan la recomendada mientras tanto.
- **Caminata lenta y hacia la derecha; sin muro con el vecino.** Imagen de la calle con un muro y un pilar entre su casa y la de la izquierda; animación nueva (Kling) donde camina derecho a su puerta y la abre, a velocidad real; interpolada a 30 cuadros por segundo con Topaz.
- **Canción de E2.** Nueva, en el estilo de la de E.
- **Error encontrado por la revisión.** El motor redondeaba mal el tiempo de los videos y repetía o saltaba la mitad de los cuadros. Era la causa principal de que se viera poco fluida desde la primera versión. Arreglado (0 cuadros repetidos). La música de E se pasaba de volumen y terminaba 1 s antes; arreglada (−14,7 LUFS, pico −1,0 dBTP).
- **Archivos.** `/mnt/project-files/narrativa/reels/reel-E-v4.mp4` y `reel-E2-v4.mp4`.
- **Créditos de Weave de esta vuelta:** unos 340 (dos animaciones, Topaz, cinco imágenes, dos canciones).

## 16. Reels, quinta vuelta: cambio de música (3 nov 20:22–20:40Z)

- **Frase de las preguntas.** **Wil eligió (20:22Z): «Decís cuánto debés y cuánto ganás.»** Es la que ya llevaban los reels v4.
- **Música (pedido de Wil, 20:22Z).** «cambia la canción del video E al E2 y al E dale otra canción». La canción que tenía E pasa a E2. E lleva una canción nueva (Lyria en Weave). La imagen no cambia: es la misma de la cuarta vuelta.
- **Niveles.** E: −14,9 LUFS, pico −3,1 dBTP. E2: −14,7 LUFS, pico −1,0 dBTP. Nadie del equipo puede oír las canciones; solo se midieron niveles. Wil decide si suenan bien.
- **Archivos.** `/mnt/project-files/narrativa/reels/reel-E-v5.mp4` y `reel-E2-v5.mp4`. También en el lienzo de maquetas.
- **Wil (20:22Z): «creo que con eso estaríamos».** Falta que los pruebe en el iPhone y diga si quedan aprobados.
- **Revisión independiente.** Cinco chequeos en verde: imagen idéntica a v4, la canción de E2 es exactamente la de E v4, la de E es otra, dura los 22,6 s sin huecos, niveles sin saturar.
- **Créditos de Weave de esta vuelta:** 5 (una canción).

## 17. Reels, sexta vuelta: los 4 pasos, el cierre y las canoas (3 nov 20:31–21:15Z)

Pedidos de Wil (20:31–20:33Z) y lo hecho:

- **Pasos del teléfono.** Wil escribió «metamos el paso 3»; el teléfono mostraba los pasos 1, 3 y 4. En la tarjeta eligió (20:33Z) «Paso 2: cuánto pagás al mes» y luego escribió «quiero meter, los 4 pasos». Ahora se ven los 4 pasos de la bienvenida: deuda 4,900,000; pago al mes 149,000 (65,000 + 84,000 de los mínimos del ejemplo); ingreso 605,500; semana «40 h». Después sigue «Te sugiero empezar por Tarjeta de crédito». A esa pantalla se le quitó la etiqueta «Paso 4 de 4 · Cómo pagar», porque «Paso 4 de 4» salía dos veces (es de otra parte de la app, «Armá tu plan»). Los reels duran 24,8 s (2,2 s más).
- **Cierre (20:31–20:32Z).** Solo el logo, centrado (medido: centro en 539,5 de 1080 px). Texto: «Descargá Homecoming y empezá a recuperar tus horas.» y «No necesitás cuenta.».
- **Canoas (20:33Z).** El techo de zinc tenía bajantes pero no canoa. Calle de E: imagen nueva con canoa a lo largo de todo el techo; animación nueva donde camina derecho a su puerta y entra. Casita de «Ya pagué» en E: versión con canoa solo para el reel. **Ojo:** la ilustración de la casa en la app (`arte/aprobadas/1-nuevas-11-dia/house-day.png`) tiene el mismo problema; no se tocó.
- **Música.** Las mismas canciones de la quinta vuelta, alargadas a 24,8 s. En E2 la canción arranca 2,2 s antes para que siga cayendo igual con la imagen.
- **Revisión independiente.** Sin bloqueos ni arreglos obligatorios. Encontró que la música de E2 estaba corrida 0,45 s respecto de v5; se corrigió. Niveles: E −14,9 LUFS, pico −3,1 dBTP; E2 −14,9 LUFS, pico −1,7 dBTP.
- **Archivos.** `/mnt/project-files/narrativa/reels/reel-E-v6.mp4` y `reel-E2-v6.mp4`. También en el lienzo de maquetas.
- **Créditos de Weave de esta vuelta:** 30 (tres imágenes) + 246 (tres animaciones) + 118 (Topaz) = 394.
- **Respuestas de Wil (21:42Z).** Sí al arreglo de la canoa de la casita de la app: pasó al hilo de Diseño. «Descargá» se queda: estos reels son para cuando la app esté en la tienda, no para la beta web.
- **Aprobados (Wil, 22:15Z):** «si ya quedaron». Los reels v6 de E y E2 son los finales, para cuando la app esté en la tienda.

## 18. Prueba de plugins y pie del gancho (4 nov 04:31–06:05Z)

- **Plugins.** Wil pidió probarlos («probemos a ver que», 05:06Z). `content-research-and-sourcing` (Social Media Skills) sirve: obliga a buscar la fuente original. `positioning-messaging` (Product Marketing) sirve solo como lista de control: está hecho para ventas entre empresas. Informe completo: `/mnt/project-files/narrativa/prueba-plugins-2026-11-04.md`.
- **Hallazgo.** El pie del gancho decía «Promedio entre quienes pagan deudas.». Ninguna nota de prensa sobre la Encuesta Nacional de Endeudamiento 2025 de la OCF dice sobre qué base sale el 34 %. El gancho («De cada 3 días que trabajás, 1 se va en deudas.») sí está respaldado.
- **Fuente original.** El sitio de la OCF es `www.ocf.fi.cr` (no `ocf.go.cr`). La encuesta de 2025 no está publicada ahí. La OCF es «una instancia privada de autorregulación» con convenio con las entidades financieras. La nota de la UCR (13 feb 2026) tampoco da la base del 34 %.
- **El «52 % en 2020».** Lo repite CRHoy, pero choca con lo publicado en 2021 (52 % de los encuestados debía menos del 30 % de su ingreso). No usarlo.
- **Pie nuevo (Wil, 05:56Z: «pegalo»).** «En promedio, el 34% del ingreso va a deudas.» / «Encuesta de Endeudamiento, OCF 2025.» El porcentaje va pegado, igual que en la app desde la v7.65.
- **Reels v7.** Solo cambia el pie: difieren los cuadros de 2,1 a 3,9 s; el resto, la música y los niveles son los de v6. Sin créditos. Archivos: `/mnt/project-files/narrativa/reels/reel-E-v7.mp4` y `reel-E2-v7.mp4`.

## 19. Reels v8 y v9: pago de ₡206,000 y más tiempo para leer (4 nov 06:10–06:50Z)

- **Pago al mes (Wil, 06:10Z: «149 se aleja de la realidad costarricense»).** ₡149,000 era el 25 % del salario y chocaba con el 34 % del gancho. **Wil eligió ₡206,000** (34 % de ₡605,500). Motor de la app (beta v7.93, plan con extra de ₡57,000): a la tarjeta ₡122,000, intereses ₡36,833, bajó ₡85,167, 24 h a casa. Capturas nuevas de «Ya pagué» sacadas de la app.
- **Parada de bus.** Wil pidió poner a la señora de traje en la parada y luego paró (06:16Z: «DETENTE Y SOLO ARREGLA LOS NUMEROS»). No se gastó ningún crédito. La señora de traje es de E y la muchacha de la parada es de E2.
- **Ritmo (06:20–06:25Z).** Cuatro personas dijeron que iba muy rápido y con mucha información. Wil eligió «menos ideas y más tiempo» y aprobó el guion de 5 momentos («me gusta dale»): gancho; horas (1,400 h); «No tenés que saber de finanzas.» con dos pasos (4,900,000 y 206,000); el pago (E: «Ya pagué» +24 h; E2: «Tus horas tienen dueño. Traelas a casa.»); cierre.
- **Se quitó:** «₡4,900,000 a ₡3,500 la hora de trabajo», «Decís cuánto debés y cuánto ganás.», los pasos del salario y de «40 h», y «Después te sugiere por cuál empezar.».
- **Duración:** 30,6 s cada uno (la canción no da para más). Regla de lectura: palabras ÷ 3 + 1 s quieto en pantalla. La cumplen todos los textos principales. Quedan cortos el pie del gancho, el texto chico de las pantallas del teléfono y «No necesitás cuenta.» (0,3–0,7 s).
- **Revisión independiente:** dos pasadas; la segunda LISTO. Niveles: E −15,1 LUFS, pico −3,9 dBTP; E2 −15,2 LUFS, pico −1,5 dBTP.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v9.mp4` y `reel-E2-v9.mp4`. Lienzo actualizado. Sin créditos de Weave.

## 20. Reels v10: las horas como pregunta abierta (4 nov 07:02–07:20Z)

- **Pedido de Wil (07:02Z y 07:03Z).** «1,400 h» salía del ejemplo de ₡4,900,000, pero la v9 ya no muestra ese cálculo. Wil propuso dejar la pregunta abierta con horas de ejemplo (100, 200, 500, 1000).
- **Opinión de Fable.** La idea vale a medias: cuatro números juntos parecen una lista de precios y suman información. Propuso un solo carrete que para en «¿?», o dejar 1,400 con la línea «Ejemplo: ₡4,9 millones de deuda».
- **Wil eligió (07:04Z):** carrete que rueda 100 h → 200 h → 500 h → 1,000 h y para en «¿?». El rótulo «Tu deuda en horas de tu vida» y la duración no cambian. Lo único nuevo en pantalla es «¿?».
- **Tiempos.** Cada valor queda unos 0,4 s y «¿?» queda quieto unos 2 s antes del teléfono. En E2 el carrete arranca después de que la tarjeta se asienta.
- **Revisión independiente.** E: LISTO en la primera pasada. E2: el 100 h quedaba quieto 0,1 s; se corrió 0,25 s y se volvió a revisar. Fuera del momento 2, los cuadros son iguales a v9 (PSNR ≥ 47 dB). Mismo audio que v9.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v10.mp4` y `reel-E2-v10.mp4`. Sin créditos de Weave.

## 21. Reels v11: cada número quieto 0,8 s (4 nov 15:02–15:20Z)

- **Pedido de Wil (15:02Z).** El carrete pasaba muy rápido. Mismos valores (100, 200, 500 y 1,000 h, luego «¿?»), pero cada uno quieto unos 0,8 s en vez de unos 0,4 s.
- **Cómo.** Se insertaron 2,1 s en el segundo momento. El resto de la escena queda quieto mientras corre el carrete; en E2 el bus sigue moviéndose. Después de ese momento, todo es igual a v10, 2,1 s más tarde.
- **Duración:** 32,7 s. La canción dura 30,8 s, así que se estiró igual en todo el reel (6 % más lenta, mismo tono).
- **Tiempos medidos.** E: 0,80 / 0,83 / 0,80 / 0,80 s y «¿?» 1,47 s. E2: 0,80 / 0,87 / 0,87 / 0,83 s y «¿?» 1,13 s.
- **Revisión independiente.** LISTO. En E2, el primer valor quedaba en 0,63 s; se corrigió y se revisó otra vez. Los cuadros fuera del momento 2 son idénticos a v10. Audio: E −15,1 LUFS y pico −3,0 dBTP; E2 −15,2 LUFS y pico −1,3 dBTP.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v11.mp4` y `reel-E2-v11.mp4`. Sin créditos de Weave.

## 22. Reels v12: vuelve la pantalla de la sugerencia (4 nov 15:27–16:10Z)

- **Wil (15:27Z):** «desapareció la pantalla más importante la que contiene la recomendación de por cual deuda empezar! esa no puede irse!». Se había quitado en la v9 al recortar a 5 momentos. Fue un error: era el valor central de la app.
- **Qué vuelve (igual que en la v6).** Después de los dos pasos (4,900,000 y 206,000), el teléfono se desliza a «Te sugiero empezar por Tarjeta de crédito». El título cambia a «Después te sugiere por cuál empezar.» (texto ya aprobado en la v6). Dos anillos y un toque en «Por Tarjeta de crédito». La pantalla no tiene montos, así que sirve con el ejemplo nuevo.
- **Tiempos:** se insertaron 4,0 s. El 206,000 queda quieto igual que en v11, y el título queda quieto 2,9–3,0 s (regla de lectura: 3,0 s).
- **Duración:** 36,7 s. La canción (30,8 s) va estirada pareja: 17 % más lenta que la original y con el mismo tono. Sin artefactos medibles; falta oírla.
- **Revisión independiente:** primera pasada ARREGLAR (el título quedaba 2,4 s, el 206,000 se recortaba a 0,9 s y los anillos se salían de la pantalla). Se arreglaron los tres puntos y la segunda pasada dio LISTO. Fuera del inserto, los cuadros son idénticos a v11. Audio: E −15,2 LUFS y pico −3,9 dBTP; E2 −15,2 LUFS y pico −1,5 dBTP.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v12.mp4` y `reel-E2-v12.mp4`. Sin créditos de Weave.

## 23. Reels v12.1: dos canciones nuevas (4 nov 22:44–23:10Z)

- **Wil (22:44Z):** la música de la v12 «sí se siente en efecto más arrastrada»; se mantiene la v12 y se hace una v12.1 con otras dos canciones.
- **Por qué canciones nuevas.** Las cuatro canciones que había duran 30,8 s; cualquiera quedaba estirada a 36,7 s. Wil aprobó 18 créditos de Weave (tarjeta, 22:44:55Z). Lyria 3 Pro hizo dos de unos 73 s; se usan los primeros 36,7 s con fundido. Quedan unos 546 créditos.
- **E:** canción nueva a 100 BPM, piano, glockenspiel y guitarra. **E2:** canción nueva a 105 BPM, piano, guitarra punteada y palmas. Las dos van a tempo normal, sin estirar (la v12 medía 83 y 90 BPM).
- **Imagen:** idéntica a la v12 (PSNR infinito en los 1.101 cuadros).
- **Revisión independiente:** LISTO. Sin voces (medido por espectro), sin clics, true peak bajo −1 dBTP. Se aplicaron sus dos notas opcionales: quitar los 77 ms de silencio del inicio del mp3 y cerrar el fundido de E2 antes de un golpe final. Niveles: −14,9 LUFS; pico E −1,7 dBTP, E2 −1,9 dBTP.
- **Ojo en E2:** la canción hace una pausa de 0,5 s a los 8,7 s (parte del arreglo) y entra fuerte a los 9,2 s. Cae durante el carrete de horas.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v12.1.mp4` y `reel-E2-v12.1.mp4`; canciones completas en la misma carpeta. La v12 se mantiene.

## 24. Reels v12.2: la música termina con la imagen (5 nov 00:00–00:40Z)

- **Wil (4 nov 23:57Z):** las canciones nuevas le gustan, pero al final «el video se detiene y la música está siguiendo». En v12.1 la imagen de E quedaba quieta desde 34,6 s y la llave de E2 desde 33,2 s, hasta 36,7 s.
- **Arreglo.** Los dos reels duran 36,2 s y la música termina con el último cuadro. En E, el fondo de la calle hace un acercamiento lento hasta el final; en E2, la llave crece despacio hasta el final. Ya no queda ningún tramo quieto al cerrar.
- **Lectura del cierre:** E 3,7 s, E2 3,3 s. Un primer intento a 35,3 s dejaba solo 2,4–2,8 s y se descartó.
- **Revisión independiente:** LISTO. Sin cortes secos; true peak E −1,7 dBTP, E2 −1,9 dBTP; −14,9 LUFS. El fundido se oye corto, de unos 0,7 s. Hasta los 32 s todo es igual a v12.1.
- **Pendiente:** el portón de la escena del café (tarjeta a Wil). Wil prefiere la canción vieja que pasó de E a E2 (m1, «uplifting»); por ahora se quedan las nuevas.
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E-v12.2.mp4` y `reel-E2-v12.2.mp4`.

## 25. E2 v12.3: la verja sin portón (5 nov 01:32–01:55Z)

- **Wil (01:32Z):** en la escena de la muchacha con el café, quitar el portón que está a su derecha y que la verja siga por ese lado. El caminito de concreto se queda.
- **Cómo.** Nano Banana 2.1 editó la imagen del corredor (10 créditos): sin portón, la verja de lanzas sigue continua. Kling 3 volvió a animar la escena con el mismo guion (82 créditos). El paso a 75 cuadros por segundo se hizo con ffmpeg, gratis, igual que antes. Quedan unos 454 créditos.
- **Revisión independiente:** LISTO. No hay portón ni hueco en ningún cuadro, ni saltos. La mano y la taza se deforman un poco a los 28–29 s, pero se leen. Fuera de la escena, E2 es idéntico a la v12.2; el audio también. El sol se ve un poco más pequeño que antes.
- **E no cambia** (la v12.2 sigue vigente).
- **Archivos:** `/mnt/project-files/narrativa/reels/reel-E2-v12.3.mp4` y la imagen `corredor-sin-porton.png`.
- **Uso (coordinadora, Wil 01:46Z «mantente como vamos»):** no hay más renders hasta que Wil vea los reels en el iPhone y los pida.
