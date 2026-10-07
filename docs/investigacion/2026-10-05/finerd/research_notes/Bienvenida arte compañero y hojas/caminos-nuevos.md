# Caminos nuevos y posición contraria para el rediseño de Homecoming (F4, 7 oct 2026)

> **Marcas:** [V] fuente primaria abierta en esta sesión · [V sec.] abierta, pero es prensa o resumen de un tercero · [R] solo el resumen del buscador (la página no abrió) · [I] inferencia mía · [NV] no verificado · [W] Wikipedia. **Nada se probó en un iPhone ni en un Android reales.** Las capturas de Homecoming son las maquetas de `../../imagenes/` (Chromium), no la app en un teléfono.
> **Skills:** leí la guía `deep-research` (researcher.md) y cargué `dataviz` para las imágenes propias (el mapa de caminos quedó de un solo color y con el número escrito). Los skills de página o artefacto no aplican a notas en Markdown. **No pasó por `revisor-entrega`** (no tengo esa herramienta): hay que pasarla antes de mostrársela a Wilmer.
> **Un aviso de método:** un resumen automático de páginas de MDN me dio una tabla de compatibilidad falsa (decía que `share_target` y `shortcuts` van en Safari de iPhone). Lo corregí leyendo directamente los datos de MDN (browser-compat-data 8.1.4, del 1 oct 2026). Lo que sigue usa esos datos, no los resúmenes.

---

## 1. ¿Qué es nuevo en 2025–2026 y qué puede hacer de verdad una PWA en iPhone y Android?

### Takeaway
Casi todo lo «nuevo» que se ve en apps de plata (botones en la notificación, widgets, Live Activities, IA en el aparato, vibración fina) o no existe para una PWA en iPhone o exige un servidor. Lo que sí está al alcance y es nuevo de verdad: push para apps instaladas (iOS 16.4), push «declarativo» (iOS 18.4), todo sitio como app en iOS 26, toque físico en interruptores (iOS 18) y llaves derivadas de passkeys (iOS 18, con fallas).

### Cited Findings
- **Push en iPhone solo si la app está en la pantalla de inicio**, desde iOS 16.4; el permiso se pide tras un toque del usuario; hay insignia en el ícono y respeta los modos de Concentración; usa el servicio de push de Apple [V] — [WebKit, «Web Push for Web Apps on iOS and iPadOS»](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/).
- **Push declarativo (iOS 18.4):** se suscribe y muestra la notificación sin service worker; «más privado y de menos energía»; sigue necesitando un servidor que mande el mensaje. La entrada no documenta botones de acción [V] — [WebKit, «Meet Declarative Web Push»](https://webkit.org/blog/16535/meet-declarative-web-push/).
- **iOS 26:** todo sitio agregado a la pantalla de inicio abre como app por defecto; «cero requisitos de instalabilidad»; ya no hace falta manifiesto para que se vea como app [V] — [WebKit, Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/). (Imagen: `f4-webkit-ios26-agregar-pantalla-inicio.jpg`.)
- **Botones dentro de la notificación («Ya pagué» desde el aviso):** MDN dice que solo valen en notificaciones persistentes [V] — [MDN, Notification.actions](https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions); los datos de MDN dan Chrome Android 53 y Safari iOS **no** [V] — [MDN browser-compat-data 8.1.4](https://cdn.jsdelivr.net/npm/@mdn/browser-compat-data/data.json).
- Con esos mismos datos [V]: **atajos al mantener el ícono** (`shortcuts`): Chrome Android 84, iPhone no; **recibir «Compartir»** (`share_target`): Chrome Android 76 y Samsung 12, iPhone no; **sincronización periódica en segundo plano:** solo Chrome; **insignia en el ícono:** iPhone 16.4 sí, y para Android la tabla se contradice (`setAppBadge` no, `clearAppBadge` desde Chrome 81); **elegir contacto:** solo Chrome Android; **Prompt API (IA en el navegador):** Chrome 148 en escritorio, ni Android ni iPhone; **vibración:** Chrome Android 32, iPhone no. No hay en esos datos ninguna API de avisos programados desde el teléfono [I, por ausencia]. Tabla armada: `f4-pwa-capacidades-ios-android.jpg`.
- **Toque físico en iPhone:** Safari 18.0 da una vibración al tocar `<input type=checkbox switch>`, como los interruptores de Ajustes [V] — [WebKit, Safari 18.0](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/). La API de vibración no existe en iPhone [V, datos de MDN arriba].
- **Llave desde una passkey (extensión PRF):** Safari 18.0 la agrega «para sacar una clave simétrica de una passkey y cifrar datos del usuario» [V, WebKit 18.0 arriba]. Pero los datos de MDN marcan que **al usar** la passkey (no al crearla) no está en Safari de iPhone (error de WebKit 259934) [V, datos de MDN], y un ingeniero de Apple confirmó en un foro que, con el código QR entre aparatos, PRF devolvía valores distintos al del mismo aparato; la mejora seguía pendiente en abril de 2025 [V, foro; ya de hace 18 meses] — [Apple Developer Forums](https://developer.apple.com/forums/thread/774112). Chrome sí lo maneja en los dos flujos (mismo foro).
- **Datos guardados:** las apps de la pantalla de inicio llevan su propio contador del tope de 7 días de Safari, y no se borran mientras se usen [V, de 2020] — [WebKit, ITP](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/); desde Safari 17 la cuota de una app de pantalla de inicio es la misma que en el navegador [V] — [WebKit, políticas de almacenamiento](https://webkit.org/blog/14403/updates-to-storage-policy/); `navigator.storage.persist()` desde iOS 15.2 [V, datos de MDN].
- **Voz:** leer en voz alta (`speechSynthesis`) existe en iPhone desde iOS 7 y en Chrome Android desde el 33 [V, datos de MDN]. El dictado (`SpeechRecognition`) existe con prefijo en los dos, pero «en Chrome el audio se manda a un servicio web» [V] — [MDN, SpeechRecognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition). Las voces en español de Apple listadas para VoiceOver son Argentina, Chile, Colombia y México (y España en macOS); no vi una voz de Costa Rica [R] — [Apple, idiomas de VoiceOver](https://support.apple.com/en-au/111748).
- **Instalar en Android:** Chrome genera un WebAPK que aparece en el lanzador [V] — [web.dev, WebAPKs](https://web.dev/articles/webapks); que necesite los servicios de Google Play y, sin ellos, caiga a un simple acceso directo, lo vi solo en un resumen del buscador de la documentación de Chromium [R] — [Chromium docs](https://chromium.googlesource.com/chromium/src/+/1b1ad5ac6b94de702677ca11e80e759b607eb282/docs/google_play_services.md).
- **IA y voz «conversacional»:** CGAP y los miembros de AFI señalan riesgos: modelos generales rinden peor en idiomas con pocos recursos, sesgo, privacidad [R] — [CGAP, «AI's promise»](https://www.cgap.org/blog/ais-promise-new-era-for-financial-inclusion), [AFI](https://www.fsb.org/uploads/AFI.pdf). Una IA en la nube choca con «todo vive en el teléfono» [I].
- **Tecnología calmada:** Weiser y Brown la definieron en Xerox PARC en 1995 como la que «informa sin exigir nuestra atención»; Amber Case la formalizó en un libro de 2015 [W] — [Wikipedia](https://en.wikipedia.org/wiki/Calm_technology). Es un principio, no una API.
- **Ya sabido en esta carpeta:** widgets, Siri y Live Activities son de apps nativas; «Siri y widgets: imposible en PWA» [V repo] — `docs/investigacion/2026-10-05/finerd/para-wilmer.md`. No abrí la documentación de WidgetKit [NV].

### Inferences
- La superficie más fuerte que tiene una PWA en los dos sistemas es **el calendario** (el `.ics` que Homecoming ya genera): aparece en la pantalla de bloqueo y en los widgets del calendario del sistema, sin servidor y con alarmas [I; no comprobado en un teléfono].
- Un push útil exige el servidor. Homecoming ya tiene uno (la bóveda en Netlify, según CLAUDE.md), pero guardaría la suscripción de cada teléfono: hay que decidirlo con la promesa «no hay servidor ni cuentas» delante.
- En iPhone, todo lo que dependa de botones de acción, atajos, «Compartir hacia Homecoming» o vibración fina no se puede; en Android sí. Wilmer usa iPhone: cualquier función solo-Android no la va a ver él.

### Gaps
- Si el push declarativo existe en Android o Samsung Internet: no lo verifiqué.
- No pude abrir WidgetKit, ni probar que el `.ics` salga en el widget del calendario de iOS.
- Lo de PRF sigue en conflicto (WebKit blog sí, MDN no al usar, foro con fallas en abril de 2025). Hay que probarlo en un iPhone y un Android reales.

---

## 2. ¿Qué ya sabe usar la gente tica, y qué teléfono y qué perfil tiene?

### Takeaway
La gente ya domina dos gramáticas: **WhatsApp** (casi universal, sin diferencia por escolaridad) y **SINPE Móvil** (teléfono como identidad, monto grande, ✓, comprobante). Android es la mayoría del tráfico web (entre un 58 % y un 69 %, según la fuente, el mes y si se mide por sistema o por marca), y el perfil financiero es bajo: poco ahorro, 36 % de conocimiento adecuado, dificultad con intereses. La alfabetización lectora no es el problema (cerca del 97 %): lo es la numeracia.

### Cited Findings
- **WhatsApp:** 98 % de la población con celular lo usa; «no hay diferencia estadística según lugar de residencia, género o nivel educativo» [R] — [CICOM-UCR, informe de apps](https://cicom.ucr.ac.cr/cicom_informe_apps-2025/), [CRHoy](https://crhoy.com/tecnologia/informe-casi-toda-la-poblacion-costarricense-usa-whatsapp/). Facebook, 85 % [R, mismo resumen].
- **SINPE Móvil:** vincula un número de teléfono a una cuenta; más de 3,5 millones de personas suscritas a fines de 2024 y 648 millones de transacciones en 2024; si cambiás de número y no avisás, el número viejo puede pasar a otra persona [V] — [BCCR](https://www.bccr.fi.cr/cr/es/noticias/listado-de-noticias/2025/usuarios-de-sinpe-movil-que-cambien-su-numero-de-telefono-celular-deben-reportarlo-a-su-entidad-fina.html). En 2025: 4,52 millones de suscriptores, 747,5 millones de transacciones, promedio cerca de ₡16.500 [R] — [CRHoy](https://crhoy.com/economia/transacciones-por-medio-de-sinpe-movil-superaron-los-%E2%82%A112-billones-durante-2025). Usuario promedio de 41 años y 51,4 % mujeres; el «80 % de los mayores de 15» ya lo había dejado en duda una verificación previa [V repo] — `docs/investigacion/2026-10-05/finerd/A4-bancos-ticos.md`.
- **Cómo lo explica BAC:** Transferencias → SINPE Móvil → «Seguí los pasos»; solo hace falta el número de teléfono; límite de ₡100.000 al día sin comisión; hace falta la app Código BAC; se cambia de banco con un SMS «INACTIVE» al 7070 1222; el sitio **vosea** («Ingresá», «Seleccioná», «Seguí») [V] — [BAC, SINPE Móvil](https://www.baccredomatic.com/es-cr/personas/landing/sinpe-movil). (Ojo: la investigación previa halló que ningún banco vosea *dentro* de la app; esto es el sitio.)
- **Lo que viene:** el BCCR prepara un SINPE Móvil nuevo para 2028; «de fijo tiene que haber un código QR»; el director de pagos pidió no crear expectativas [V sec.] — [La Nación, 19 ago 2026](https://www.nacion.com/economia/sinpe-movil-cambiara-bccr-prepara-una-nueva/UN4SPSK2FVCQDFSRTD3ZVMP2YA/story/). Banca abierta: Costa Rica la está evaluando desde 2023, sin reglamento hallado [R] — [Fiskil](https://www.fiskil.com/open-finance-tracker/costa-rica).
- **Android contra iPhone:** Android 64,02 % e iOS 35,97 % en agosto de 2026 [R] — [StatCounter](https://gs.statcounter.com/os-market-share/mobile/costa-rica); la investigación previa anotó 69,34/30,66 en setiembre [R repo]; por marca, Apple 42,12 % en julio [R] — [StatCounter, marcas](https://gs.statcounter.com/vendor-market-share/mobile/costa-rica). Entre usuarios de smartphone en una plataforma de anuncios, 92,5 % Android en febrero de 2026, con Huawei Y9 Prime 2019, Galaxy A21s y P30 lite entre los más usados [R] — [Start.io](https://www.start.io/audience/smartphone-users-in-costa-rica). **Las cuatro cifras no concuerdan**; StatCounter mide páginas vistas, no personas, y bloqueó mi acceso.
- **Gama de los equipos:** en Centroamérica, Samsung 41 % de los envíos del segundo trimestre de 2026; los de menos de US$300 fueron 84 % de los envíos de 2025 [R] — [Telecom Lead sobre Omdia](https://telecomlead.com/?p=127573). Costa Rica no viene desglosada.
- **Celulares e internet:** 92,9 % tiene celular propio y 79,9 % accede a internet móvil sin depender de wifi (encuesta MICITT 2024) [R] — [MobileTime](https://mobiletime.la/noticias/26/05/2025/internet-movil-segun-el-micitt/). Entre quienes no contratan internet, 19 % dice no saber para qué o cómo usarlo (ENAHO 2023) [V sec.] — [Delfino](https://delfino.cr/2024/06/sutel-reitera-la-necesidad-de-cerrar-brecha-de-acceso-a-internet-en-el-pais).
- **Edad:** entre mayores de 65 que usan tecnología, 73,9 % manda mensajes, 45 % navega, 21,3 % hace operaciones bancarias en línea y 6,1 % compra en línea (ENAHO 2023) [V sec.] — [Delfino](https://delfino.cr/2024/10/ageco-e-inec-comparten-una-imagen-sobre-estado-actual-de-poblacion-adulta-mayor-en-costa-rica).
- **Alfabetización:** 97,0 % de alfabetismo adulto en 2021 [R, fuente débil] — [Measured World](https://measuredworld.com/countries/costa-rica/education). No hallé una cifra de 2022–2026 con fuente primaria.
- **Capacidad financiera (OCF/Sugef/CAF, 1.170 adultos, junio–julio de 2023):** 55 % no logró ahorrar en 12 meses; 24 % no cubre sus gastos de forma constante; 31 % no tiene un mes de gastos de reserva; 41 % vería «muy difícil» conseguir ₡400.000 en una emergencia; respondieron bien la matemática básica, pero les costó interés e inflación [V sec.] — [Delfino](https://delfino.cr/2024/05/1-de-cada-4-costarricenses-tiene-problemas-para-que-sus-ingresos-lleguen-a-fin-de-mes). «Solo 36 % con conocimiento adecuado» y «29 % con exceso de confianza» [R] — [El Observador](https://observador.cr/29-de-adultos-en-costa-rica-tiene-exceso-de-confianza-sobre-su-conocimiento-en-finanzas-puede-llevar-a-decisiones-equivocadas/).
- **PISA 2022 (estudiantes de 15 años, no adultos):** 43 % bajo el nivel 2 en competencia financiera (OCDE, 18 %); Costa Rica participó por primera vez [R, repetido en dos resúmenes] — [OCDE, ficha de Costa Rica](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv-factsheets_34d60137-en/costa-rica_2a81b07b-en). En matemática, 385 puntos, y «9 de cada 10 estudiantes en los niveles más bajos» según el Estado de la Educación [V sec.] — [Delfino](https://delfino.cr/2025/08/estado-de-la-educacion-estudiantes-de-secundaria-muestran-niveles-de-desempeno-de-primaria-en-pruebas-pisa).
- **Habilidad digital en general (otros países):** de los adultos de 33 países, 26 % no usa computadora, 14 % está bajo el nivel 1 y 29 % en el nivel 1; unos dos tercios no pueden hacer tareas de varios pasos [V, 2016, OECD vía NN/g; no incluye necesariamente a Costa Rica] — [NN/g](https://www.nngroup.com/articles/computer-skill-levels/).
- **Hábitos locales ya documentados en este repo:** quincena, aguinaldo, salario escolar, fiado de la pulpería con cuaderno, intereses «por semana o por mes», solidaristas y cooperativas [V repo] — `docs/investigacion/2026-09-28/4-contexto-tico.md`, `docs/investigacion/2026-10-01/v751/palabras-ticas.md`. No los repito.

### Inferences
- Patrones tomados de SINPE que Homecoming puede reutilizar sin copiar a nadie: monto grande y ✓ (ya está), comprobante que se comparte (ya está en el recibo), el SMS corto como interfaz, y «el teléfono es la identidad» (el código de 10 caracteres del respaldo ya va por ahí).
- Con una mayoría Android y equipos baratos, las pruebas a 320/360/390 de CLAUDE.md están bien de ancho, pero faltan: Chrome en un Samsung de gama baja y **el peso de 5,3 MB** en datos prepago.
- El gran faltante de datos: nadie publica el perfil de edad y escolaridad de quien usa apps de plata en Costa Rica. Lo más cercano (SINPE, 41 años de promedio) es el de pagos, no el de deuda.

### Gaps
- Tamaños de pantalla comunes en Costa Rica: StatCounter bloqueado; no hallé otra fuente. [NV]
- No hallé una encuesta del BCCR de inclusión financiera con edad y escolaridad; el INEC dio 403. No busqué a fondo Global Findex 2025 por país.
- «Cuántos usan Banca Móvil de BAC, BN, BCR o Popular» con una fuente primaria: no.

---

## 3. La posición contraria, con evidencia

### Takeaway
Hay cinco argumentos serios contra la dirección actual, y dos de ellos tocan el núcleo del producto: (1) **el pago «ya pagué» y el paso 2 de Armá tu plan anclan al mínimo**, que es justo lo que la literatura muestra que perjudica, y (2) **las horas de vida y el ÷ 173 suponen un salario mensual fijo**, que no describe a entre 36 y 38 % de los ocupados. Lo de «más arte» y «menos texto» no está tan mal como parece: la evidencia dice que no es ni lo uno ni lo otro, sino **más sencillo** y **con dibujos que expliquen**.

### Cited Findings
**A. Cajitas y cifras de más (la pantalla Hoy nueva).**
- La maqueta de Hoy trae nueve cifras en la primera pantalla (₡140.000, «el 5», «3 pagos», 1.935 h, ₡41.292, «el 24», ₡1.800.000, 2,2 meses, 3 %) [V, conteo mío sobre la maqueta] — `f4-hc-hoy-cajitas-numeros.jpg`.
- Quien tiene poca numeracia entiende menos información numérica y «se queda con información menos completa y menos entendida»; presentar menos números mejora la decisión («less is more», Peters y otros, 2007) [R] — [Chalmers, «Numeracy and decision making»](https://research.chalmers.se/en/publication/82667).
- Un número sin referencia es difícil de evaluar solo («3 %» de qué; «2,2 meses» es bueno o malo): hipótesis de evaluabilidad de Hsee [R] — [Stafforini, Hsee 1996](https://stafforini.com/works/hsee-1996-evaluability-hypothesis-explanation/).
- **Efecto unidad:** las diferencias parecen mayores cuando se dan en una escala con más unidades (kilojulios contra kilocalorías); recordar otra unidad elimina el efecto [V] — [Pandelaere, Briers y Lembregts, JCR 2011](https://ideas.repec.org/a/oup/jconrs/doi10.1086-659000.html). «1.935 h» infla la deuda frente a «11,2 meses de trabajo» (1.935 ÷ 173) [I].
- **Efecto avestruz:** en datos bancarios, la atención baja cuando el saldo pasa a negativo y baja más con más deuda de consumo; los ingresos llevan a abrir la cuenta [V] — [Olafsson y Pagel, NBER 23945](https://www.nber.org/papers/w23945). Un número grande y asustador en la puerta de entrada puede espantar a quien más lo necesita [I].
- *En contra de este argumento:* Wilmer aprobó las cuatro cajitas («esas 4 me gustan»), cada una se toca y el tamaño es grande; ningún estudio que hallé prueba cajitas 2 × 2 contra una lista. Y para Kettle y otros, ver el avance en la cuenta más chica motiva (apoya la bola de nieve y el «cuánto del camino llevás») [R] — [Netspar](https://www.netspar.nl/en/knowledge-hub/repayment-concentration-and-consumer-motivation-to-get-out-debt/).

**B. Más ilustración.**
- **Detalles seductores:** el metaanálisis de Rey (2012) halló efectos negativos medianos sobre recuerdo y transferencia, sobre todo si son visuales [R]; Harp y Mayer (1998) lo mostraron con ilustraciones sin relación [R] — [Learning Scientists](https://www.learningscientists.org/blog/2019/6/20-1).
- **Pero** las imágenes muy ligadas al texto aumentan la atención y el recuerdo, y las personas de baja alfabetización son las que más ganan; la respuesta emocional a la imagen decide si sube o baja la conducta [R] — [Houts y otros 2006, PubMed](https://pubmed.ncbi.nlm.nih.gov/16122896/).
- Para quien no lee, un estudio con 58 personas en India halló que los diseños sin texto se prefieren con fuerza; con texto, 0 de 20 pudo completar la tarea [V, 2009] — [Medhi, Gautama y Toyama, CHI 2009](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/medhi_chi2009.pdf) (`f4-medhi-2009-recomendaciones.jpg`). Pero CGAP advierte que los íconos «son otro alfabeto» y que las fotos literales funcionan mejor que los símbolos [V, 2014] — [CGAP, Lehrer y West](https://www.cgap.org/blog/literacy-hidden-hurdle-to-financial-inclusion), [CGAP, lecciones](https://www.cgap.org/node/1793). Son poblaciones sin lectura; Costa Rica ronda el 97 %.
- **Peso:** `index.html` ~5,3 MB y la primera apertura en 4G no se ha medido [V repo, CLAUDE.md].
- *Lectura:* el dibujo que explica (el tarrito que sube de nivel, la casa) tiene respaldo; el que ambienta (la franja de la ventana en Hoy) no tiene evidencia a favor ni en contra [I].

**C. Menos texto.**
- Quien lee con dificultad lee palabra por palabra y «se queda» en el texto; el reescrito para ellos subió la velocidad de las tareas en 135 % y también ayudó a los que leen bien; recomiendan nivel de sexto grado, una columna y **evitar texto que se mueve o cambia** [V] — [NN/g, lectores de baja alfabetización](https://www.nngroup.com/articles/writing-for-lower-literacy-users/).
- Homecoming tiene 56 frases que rotan, carretes que ruedan números (0,9–1,8 s) y textos que se abrevian [V repo, CLAUDE.md]. Lo que pide NN/g es sencillez y quietud, no brevedad.
- En «Ya pagué», la palabra más difícil es «Intereses incluidos», y la OCF halló que el interés es justo donde falla la gente [V sec., Delfino 2024, arriba]. Quitar la explicación («Tu comprobante los muestra») puede dejarla sola con el concepto más duro.
- *A favor de menos texto:* nueve palabras menos son menos segundos de lectura palabra por palabra. Y reglas cortas ganan a un curso largo en gente de pocas destrezas (camino 4).

**D. Un compañero en una app de deuda.**
- **No hallé estudios revisados por pares** sobre mascotas y pago de deudas; solo blogs de la industria [gap]. Los casos de F2 (Duolingo, Focus Friend) son de otro tema.
- El tarrito que cambia de ánimo con el avance puede darle a quien va atrasado un motivo para no abrir la app (efecto avestruz, arriba) [I]. La respuesta emocional ante la imagen cuenta (Houts, arriba) [R].

**E. Un solo botón destacado: «Ya pagué».**
- La hoja viene con el monto de la cuota ya escrito (140000) y el botón «Anotar el pago» [V maqueta] — `f4-hc-ya-pague-prellenado.jpg`.
- En tarjetas de crédito de EE. UU., 29 % paga siempre en o cerca del mínimo, y entre 9 y 20 % de las cuentas responde más a la fórmula del mínimo que a su liquidez (anclaje, como cota inferior); los avisos de la ley CARD lograron que **menos del 1 %** adoptara el pago sugerido [V] — [Keys y Wang, NBER 22742](https://www.nber.org/papers/w22742). En un experimento, quienes veían el mínimo dijeron que pagarían un 70 % menos [R] — [Stewart 2009, Psychological Science](https://wrap.warwick.ac.uk/id/eprint/2552).
- La acción que más mueve la deuda es pagar más que la cuota; en la pantalla Hoy esa acción es una fila sin resaltar («¿Te cayó plata extra?») [V maqueta] — `f4-hc-hoy-cajitas-numeros.jpg`. «Ya pagué» solo anota; un toque sin pagar produce un registro falso [I].
- **El paso 2 de Armá tu plan** abre con el total de las cuotas («₡435.500 al mes») como titular y pregunta cuánto más, con 0 como valor de entrada [V maqueta] — `f4-hc-paso2-minimo-ancla.jpg`. El anclaje va en la misma dirección que el de las tarjetas [I; no probado aquí].
- *A favor:* Wilmer eligió «además de» para no pedir un total que quedara por debajo del mínimo; «Ya pagué» es el hábito diario; y la hoja de pago registra lo que pasó, no ordena.

**F. Las horas de vida como medida.**
- El divisor 173 supone un salario mensual de 40 horas semanales [V repo, spec]. El empleo informal fue 38,2 % en el primer trimestre de 2026 (824.083 personas) y 36,6 % entre mayo y julio; 25,4 % de los ocupados es independiente [V repo; R] — `docs/investigacion/2026-09-28/4-contexto-tico.md`, [Empresas & Management](https://www.revistaeyn.com/empresasymanagement/casi-800000-personas-estan-en-empleo-informal-en-costa-rica-especialmente-mujeres-FJ31927367).
- En los Financial Diaries de EE. UU., el hogar típico tuvo 2,2 meses de ingreso alto y 2,4 de bajo en el año; solo 2 % no tuvo ninguna oscilación [R] — [SSIR](https://ssir.org/articles/entry/the_closer_you_look_the_worse_it_seems). No es Costa Rica.
- **No hallé ningún estudio** que muestre que expresar un precio o una deuda en horas de trabajo cambie la conducta [gap]. Lo que hay son calculadoras de blogs.
- La pregunta «¿asalariado o independiente?» sigue sin responder en el spec (D3 14) [V repo] — `docs/HOMECOMING-v7-SPEC.md`.

**G. Decide un solo gusto, en un iPhone.**
- Android pesa entre 58 y 69 % del tráfico web [R, arriba]; las maquetas son de Wilmer, y él usa iPhone. El 95 % de los adultos estadounidenses no tiene la destreza técnica común entre diseñadores de UX [V] — [NN/g](https://www.nngroup.com/articles/computer-skill-levels/). CGAP recomienda probar en el terreno, no en un cuarto cerrado [R] — [CGAP, lecciones](https://www.cgap.org/node/1793).

**H. La simpleza es el secreto, pero hay mucho.**
- 26 logros en 7 grupos, álbum, stickers, ¿Y si…?, escenarios, respaldo cifrado con clave de rescate, pareja [V repo, CLAUDE.md]. Medhi pide minimizar jerarquías de menús, evitar entradas que no sean numéricas y evitar menús que obliguen a hacer scroll [V, recomendaciones 1–8, pág. 5] (`f4-medhi-2009-recomendaciones.jpg`).

### Inferences
- Lo más sólido en contra es E y F, porque tienen evidencia fuerte en datos reales (E) o un dato del propio país (F). Lo más débil es D (mascota): no hay evidencia ni a favor ni en contra con método.
- Lo que sí está a favor de la dirección actual: imágenes ligadas al contenido, lenguaje simple (beneficia a todos), contar historias para enseñar (camino 4 y [Berg y Zia](https://ideas.repec.org/a/oup/jeurec/v15y2017i5p1025-1055..html)) y concentrar el pago en la deuda chica (Kettle).
- Cada crítica es probable de probar con cinco personas en una tarde: el mismo texto en horas contra meses; el paso 2 con «cuánto en total»; «Ya pagué» con y sin el monto escrito.

### Gaps
- No hay estudio hallado sobre horas de trabajo como unidad de precio o deuda, ni sobre mascotas y deuda con revisión de pares.
- No pude abrir los textos de Rey 2012, Stewart 2009, Peters 2007 ni Houts 2006: van como [R].
- Ninguna de estas críticas se probó con gente de Costa Rica.

---

## 4. Caminos nuevos (diez), con evidencia, costo en un solo archivo y riesgo

### Takeaway
Los caminos de más valor por menos plata son **dejar de anclar al mínimo (1)**, **preguntar si el ingreso llega igual cada mes (2)** y **recordatorios con la meta, el día que te pagan (3)**; los tres son cambio de textos, una pregunta y un `.ics`. El más riesgoso es **la passkey como llave del respaldo (10)**. Mapa: `f4-mapa-caminos-nuevos.jpg`. Valor, costo y riesgo son criterio mío [I].

### Cited Findings
**1. Salir del mínimo.** *Problema:* el plan y la hoja de pago centran la cuota. *Evidencia:* Keys y Wang [V] y Stewart [R] (sección 3-E); los avisos informativos casi no mueven a nadie (<1 %) [V, Keys y Wang], así que conviene **mostrar opciones que se toquen** («+₡0: 53 meses · +₡20.000: N meses»), no más disclaimers [I]. *Costo en un solo archivo:* muy bajo; es texto y valores de entrada; no toca `simulate` ni `mathcheck` [I]. *Riesgo:* si se pide un total, alguien escribe menos que el mínimo (por eso existe «además de»); más presión puede dar culpa. *Primer paso:* probar con cinco personas tres versiones del paso 2. *Imágenes:* `f4-hc-paso2-minimo-ancla.jpg`, `f4-hc-ya-pague-prellenado.jpg`.

**2. El mes no es la medida de todos (ingreso y deudas).** *Problema:* ÷ 173, «te llega al mes» y «pago mínimo al mes» suponen ingreso fijo y deuda mensual. *Evidencia:* informalidad 36,6–38,2 % [V repo; R], Financial Diaries [R], gota a gota con pagos «de forma diaria, semanal o quincenal» e intereses que se cuentan «por semana» (La Nación, 11 ago 2026, vía `palabras-ticas.md` [V repo]); OIJ: 2.930 denuncias en 2025 y 2.050 en lo que va de 2026 [R] — [Semanario Universidad](https://semanariouniversidad.com/pais/oij-registra-mas-de-2-000-casos-vinculados-a-prestamos-gota-a-gota-en-lo-que-va-de-2026/); OCF: 7,4 % lo ha tomado [V repo, `palabras-ticas.md`]. *Costo:* medio-alto si toca el motor (regla 10, `mathcheck`); **bajo** el primer escalón: una pregunta «¿Te llega igual cada mes?» y, si no, sugerir usar el mes más flojo [I]. *Riesgo:* más complejidad, contra la simpleza; datos de préstamos peligrosos en un teléfono compartido (ocultar montos ayuda). *Primer paso:* responder la pregunta D3 14 del spec.

**3. Recordatorios con la meta, el día que te pagan.** *Problema:* abrir la app solo cuando uno se acuerda; quien tiene deuda abre menos. *Evidencia:* en tres experimentos con bancos de Filipinas, Perú y Bolivia, los recordatorios a clientes nuevos de cuentas de ahorro sirvieron más cuando destacaban un gasto concreto [V] — [Karlan y otros, NBER 16205](https://www.nber.org/papers/w16205); los mensajes que mencionaban la meta y un incentivo rindieron más, y el marco de ganancia o pérdida no cambió nada [R, resumen del buscador del mismo paper]; el ingreso lleva a abrir la cuenta y la deuda baja la atención [V, Olafsson y Pagel]. *Viabilidad:* `.ics` ya existe; se afinan dos alarmas y un título con la meta («Tarjeta BAC: 17 horas a casa», sin monto) [I]. Push en iPhone solo con la app instalada [V, WebKit] y con servidor; sin botones de acción en iPhone [V]. *Riesgo:* el texto en la pantalla de bloqueo lo ve cualquiera; fatiga de permisos; el servidor guardaría la suscripción. *Costo:* bajo con `.ics`; alto con push. *Imagen:* `f4-webkit-declarative-push-notificacion.jpg`.

**4. Reglas del pulgar en vez de explicaciones.** *Problema:* explicar el interés con párrafos a gente que falla en interés (OCF). *Evidencia:* en República Dominicana, enseñar reglas simples a 1.193 clientes de una microfinanciera mejoró prácticas, registros e ingresos, y en quien tenía menos destrezas pesó más que la contabilidad estándar [R] — [Drexler, Fischer y Schoar, AEJ Applied 2014](https://researchonline.lse.ac.uk/id/eprint/33502); en 76 experimentos aleatorios, la educación financiera mejora el conocimiento y las conductas [V] — [Kaiser y otros, NBER 27057](https://www.nber.org/papers/w27057); y una novela de televisión sudafricana con una trama de deuda por compras a plazos redujo el crédito de tienda y el juego [V] — [Berg y Zia, JEEA 2017](https://ideas.repec.org/a/oup/jeurec/v15y2017i5p1025-1055..html). *Costo:* bajo (textos ES/EN en paridad, regla 7); cada regla debe salir del motor. *Riesgo:* simplificar de más; ya existe la «regla de 40 horas». *Uso de arte:* una escena corta por regla, con los personajes que ya existen (regla 8: lo dibuja el modelo de imagen).

**5. «De cada ₡100» para intereses y avance.** *Problema:* «Intereses incluidos» y «3 %» son abstractos. *Evidencia:* las matrices de íconos con frecuencias naturales ayudan a quien tiene poca numeracia [R] — [Galesic, Garcia-Retamero y Gigerenzer 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2775772); referencia y evaluabilidad (3-A). *Costo:* bajo-medio: una cuadrícula de 100 celdas en CSS (es un gráfico, no una ilustración) y un número derivado de `simulate` con prueba aparte [I]. *Riesgo:* redondeo; que sea un número más en una pantalla ya llena (debe reemplazar, no sumar).

**6. Contar con WhatsApp.** *Problema:* la pareja o la familia no abre una app más; ya hay un código de 10 caracteres para conectar. *Evidencia:* WhatsApp 98 %, sin brecha por escolaridad [R]; compartir hacia afuera funciona en iPhone desde 12.2 y en Chrome Android desde 61, con archivos desde iOS 14 [V, datos de MDN]. *Viabilidad:* tarjeta generada en el teléfono («17 horas a casa este mes», sin montos ni nombres) y el código del respaldo por la hoja de compartir [I]. *Riesgo:* exposición y vergüenza; coerción de prestamistas; no hallé estudio sobre rendición de cuentas social en deuda [gap]. *Costo:* bajo.

**7. Escuchar y números en palabras.** *Evidencia:* con voz o multimedia, en India, se completó 72 % y 100 % de las tareas; con texto, 0 % [V, Medhi 2009]; CGAP: el audio falla en lugares ruidosos y exige el idioma y dialecto del usuario [V, CGAP lecciones]; `speechSynthesis` en los dos sistemas [V]; sin voz tica [R]. «Monto en palabras» bajo el campo (₡140.000 = «ciento cuarenta mil colones») sale en sistemas de diseño para evitar ceros de más, pero **no hallé estudio** que lo mida [NV]. *Costo:* bajo. *Riesgo:* bajo; beneficio probablemente chico donde se lee bien [I]. VoiceOver ya cubre parte.

**8. Vigilar SINPE 2028 y la banca abierta (no construir).** *Evidencia:* QR en SINPE en 2028, sin promesa [V sec.]; banca abierta solo en evaluación [R]. *Qué hacer hoy:* nada, salvo que el modelo de datos ya acepte «lo anotó la persona» y, más adelante, «lo confirmó el banco» (la investigación A y B de la carpeta de finerd propone «Por confirmar»). *Riesgo:* ninguno.

**9. Llegar por solidaristas y cooperativas.** *Problema:* es distribución, no interfaz. *Evidencia:* unas 1.400 asociaciones y más de 350.000 afiliados [V sec.] — [Delfino](https://delfino.cr/2024/10/primer-congreso-internacional-solidarista-busca-plantear-reformas-al-sector-para-su-modernizacion); 1.382 y 401.429 en cifras más recientes [R] — [Summa](https://revistasumma.com/costa-rica-primer-congreso-internacional-solidarista-analizara-reformas-al-sector); prestan por planilla [V repo]. *Costo de código:* cero. *Riesgo:* en la beta no se cobra y «no se cobra nada antes del abogado» [V repo, CLAUDE.md]; que se perciba que el patrono ve los datos (no los ve; hay que decirlo).

**10. Passkey como llave del respaldo (y candado con huella o Face ID).** *Problema:* la clave de rescate es una carga para gente sin hábito. *Evidencia:* PRF en Safari 18.0 [V]; conflicto con MDN y con el foro de Apple (sección 1). *Viabilidad:* sirve como **segunda llave** sobre la misma clave de datos, sin quitar la clave de rescate [I]; el candado de pantalla con WebAuthn es solo una barrera de interfaz, no de seguridad, porque corre en el mismo teléfono [I]. *Riesgo alto:* perder datos, iPhone a Android, cambia el cifrado (spec 6j, reglas 1 y 10). *Costo:* medio-alto. Último de la lista.

*Menores:* un «tic» háptico al anotar un pago en iPhone con el interruptor `switch` de iOS 18 [V]; en Android, `navigator.vibrate` [V]. Sin evidencia de efecto [NV].

### Inferences
- **Orden:** primero lo barato con evidencia (1, 3, 4), después lo que cambia el núcleo (2, 5), después lo social o de arte (6, 7), después vigilancia y distribución (8, 9) y al final el riesgo (10). La **2** va segunda por su valor, aunque su costo total es alto: el primer escalón es una pregunta.
- 1, 4 y 5 coinciden en un principio: **menos explicación, más regla y más referencia**; no «menos texto».
- 3 y 8 comparten otro: Homecoming gana si se abre **dos veces al mes** (el día que te pagan, y el día que pagás), no a diario [I].

### Gaps
- No hay estudio hallado de efecto de los recordatorios por calendario frente a push.
- No sé cuántas personas de la beta aceptarían push; hay que preguntarlo.
- Los ratings de valor, costo y riesgo son míos; las horas de cada camino no las estimé.

---

## Apoyo: hosts bloqueados, evaluación de fuentes, imágenes y cómo llegué aquí

### Hosts bloqueados
No rodeé ningún bloqueo. Para habilitar: Network access → Allowed domains.

| Host | Qué quería ahí |
|---|---|
| `gs.statcounter.com` | cuota Android/iOS, marcas y **tamaños de pantalla** en Costa Rica (hoy solo [R]) |
| `www.oecd.org`, `www.oecd-ilibrary.org` | ficha PISA 2022 de Costa Rica (competencia financiera) |
| `inec.cr` (403) | ENAHO: celular, teléfono inteligente, edad, escolaridad |
| `www.sutel.go.cr`, `cicom.ucr.ac.cr`, `mobiletime.la`, `telecomlead.com` | informe anual de SUTEL, informe de apps de la UCR, encuesta MICITT, datos de Omdia |
| `observador.cr`, `crhoy.com`, `diarioextra.com`, `semanariouniversidad.com`, `revistaeyn.com` | notas de prensa citadas como [R] (OCF 36 %, WhatsApp, SINPE 2025, OIJ, informalidad) |
| `datareportal.com` | WhatsApp, velocidad móvil y redes en Costa Rica |
| `www.speedtest.net` | velocidad móvil mediana (para pesar los 5,3 MB) |
| `blogs.worldbank.org`, `povertyactionlab.org`, `dspace.mit.edu`, `researchonline.lse.ac.uk` | Berg y Zia (blog), Drexler, Fischer y Schoar (PDF) |
| `pmc.ncbi.nlm.nih.gov`, `eutils.ncbi.nlm.nih.gov`, `api.crossref.org`, `api.openalex.org`, `www.ebi.ac.uk` | resúmenes de Galesic 2009, Houts 2006, etc. (PubMed devolvió solo el aviso de cookies) |
| `repository.tilburguniversity.edu`, `www.decisionresearch.org`, `warwick.ac.uk`, `wrap.warwick.ac.uk`, `bps.org.uk`, `home.uchicago.edu`, `ssir.org` | unit effect, Peters, Stewart 2009, Atlas y Bartels 2018 (precios periódicos), Financial Diaries |
| `calmtech.com`, `firt.dev`, `open-web-advocacy.org`, `chromium.googlesource.com`, `www.centerforfinancialinclusion.org` | principios de tecnología calmada de Case; notas de compatibilidad de PWA de Firtman; requisito de Play Services de WebAPK; IA generativa e inclusión |

### Evaluación de fuentes
- **WebKit y MDN browser-compat-data:** primarias para capacidades; sesgo: documentan lo que Apple y la comunidad declaran, no lo que hace un iPhone real. El foro de Apple es un reporte de desarrolladores con respuesta de un ingeniero, de abril de 2025.
- **Keys y Wang, Karlan y otros, Olafsson y Pagel, Kaiser y otros:** papers del NBER leídos en su resumen; datos de EE. UU. (Keys, Olafsson), tres bancos de Filipinas, Perú y Bolivia (Karlan), 33 países (Kaiser). Karlan y Kaiser incluyen autores que defienden la educación financiera; Kaiser puede inflar efectos (meta-análisis; el resumen dice «tres veces» los previos).
- **Drexler y otros:** un solo país y microempresarios; resumen vía buscador. Berg y Zia: televisión en Sudáfrica; conocimiento y conducta autodeclarada.
- **NN/g:** consultora; el artículo sobre lectores de baja alfabetización es de 2005 y de EE. UU.; los datos de habilidad digital son de la OCDE (2016) y no sé si incluyen a Costa Rica.
- **Medhi y CGAP:** investigación en India y Pakistán con personas que no leen; mucho más extrema que la de Costa Rica; 2009 y 2014, es decir, viejas.
- **Prensa costarricense (Delfino, La Nación, CRHoy, El Observador):** reportan estudios de OCF, INEC, OIJ, BCCR; resúmenes, no los informes; Delfino abrió, los otros solo por buscador.
- **StatCounter, Start.io, Telecom Lead:** miden cosas distintas (páginas vistas, audiencia de anuncios, envíos); no son comparables.

### Imágenes (en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`, todas JPG ≤ 400 KB)
| archivo | qué muestra | URL de origen | fecha |
|---|---|---|---|
| `f4-webkit-web-push-ios.jpg` | aviso de push de una web app en la pantalla de bloqueo de un iPhone | https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/ | 7 oct 2026 (post de feb 2023) |
| `f4-webkit-declarative-push-notificacion.jpg` | notificación de un push declarativo | https://webkit.org/blog/16535/meet-declarative-web-push/ | 7 oct 2026 (post de 2025) |
| `f4-webkit-declarative-push-seguro.jpg` | esquema de por qué el push declarativo es más privado | https://webkit.org/blog/16535/meet-declarative-web-push/ | 7 oct 2026 (post de 2025) |
| `f4-webkit-ios26-agregar-pantalla-inicio.jpg` | «Add to Home Screen» con «Open as Web App» activado por defecto (iOS 26) | https://webkit.org/blog/17333/webkit-features-in-safari-26-0/ | 7 oct 2026 (post de 2025) |
| `f4-medhi-2009-recomendaciones.jpg` | página 5 del artículo con las 8 recomendaciones de diseño para usuarios que no leen | https://microsoft.com/en-us/research/wp-content/uploads/2016/02/medhi_chi2009.pdf | 7 oct 2026 (CHI 2009) |
| `f4-hc-ya-pague-prellenado.jpg` | hoja «Ya pagué» v7.57 con 140000 escrito y «Intereses incluidos» | `docs/investigacion/2026-10-05/finerd/imagenes/j-ya-pague-390-dia.jpg` (maqueta de Homecoming) | 5–7 oct 2026 |
| `f4-hc-paso2-minimo-ancla.jpg` | Armá tu plan, paso 2: «₡435.500 al mes» y «¿Cuánto más podés pagar…?» | `.../imagenes/l-plan-1.jpg` (maqueta de Homecoming) | 7 oct 2026 |
| `f4-hc-hoy-cajitas-numeros.jpg` | Hoy con el lenguaje nuevo: las cuatro cajitas y la fila «¿Te cayó plata extra?» | `.../imagenes/i-hoy-390-dia.jpg` (maqueta de Homecoming) | 7 oct 2026 |
| `f4-pwa-capacidades-ios-android.jpg` | tabla propia de lo que puede una PWA en iPhone y Android | https://cdn.jsdelivr.net/npm/@mdn/browser-compat-data/data.json (v8.1.4) y blog de WebKit | 7 oct 2026 |
| `f4-contexto-tico-cifras.jpg` | nueve cifras de Costa Rica con su marca de evidencia | fuentes del informe; elaboración propia | 7 oct 2026 |
| `f4-mapa-caminos-nuevos.jpg` | diez caminos con evidencia, valor, costo y riesgo | elaboración propia | 7 oct 2026 |

### Cómo llegué aquí
Supuse que lo útil era contradecir con evidencia, no repetir lo ya hecho (finerd, vanguardia, contexto tico, que leí y cito). Pesé más lo abierto y primario que el resumen del buscador, y por eso muchas cifras quedan en [R] y varios sitios (StatCounter, OCDE, INEC) no pude abrirlos. Dudo de tres cosas: el efecto del anclaje en Homecoming (la evidencia es de tarjetas de EE. UU.), la frescura de los datos de Apple sobre PRF (abril de 2025) y mis puntajes de valor, costo y riesgo. Mis sesgos: me inclino por lo barato y medible, leo mejor en inglés, y puse más peso en estudios de países pobres que a lo mejor no aplican a Costa Rica.
