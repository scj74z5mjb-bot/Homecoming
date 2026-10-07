# F4 · Caminos nuevos y la posición contraria (informe final, con las correcciones del escéptico)

> **Nota de esta versión · 7 oct 2026**
> - **De dónde sale:** `docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/caminos-nuevos.md` (F4, 7 oct 2026, un investigador). Se mantienen sus secciones, la tabla de imágenes, las fuentes evaluadas y los hosts bloqueados.
> - **Quién lo revisó:** el escéptico de F4 (`escepticos/F4-caminos.md`, 7 oct 2026). Examinó 17 afirmaciones: 14 hallazgos y 3 sobre la propia app. Una se sostiene tal cual, 9 con matices, 3 tienen la cifra bien pero la inferencia floja, 3 sobre la app son falsas o verdaderas a medias, y el ranking se sostiene a medias. Acá se corrigieron 16. Se sumaron 10 piezas que el original omitió: 9 a favor de la dirección actual y 1 riesgo (Medina 2021).
> - **Las correcciones más importantes:**
>   1. «Ya pagué» viene con el pago del plan (₡140.000 = ₡55.500 de mínimo + ₡84.500 de «lo de más»), no con el mínimo. El camino 1 se apoyaba en esa premisa.
>   2. El paso 2 de Armá tu plan no abre en «0». El 0 y los «53 meses» salen después de tocar «Nada por ahora». Lo que sí ancla al cero es el texto «poné 0: está bien para empezar».
>   3. «Nueve cifras en la primera pantalla» es falso: a 390 × 844 se ven seis, y la v7.57 ya tenía nueve.
>   4. La informalidad de 36–38 % no es «sin salario fijo»: el INEC cuenta también a asalariados sin seguro del patrono. Los independientes informales serían una quinta parte de los ocupados [I].
>   5. El remedio del camino 1 («opciones que se toquen») no tiene evidencia a favor, y hay dos estudios en contra [NV].
>   6. El ranking se rehizo: 3, 5, 4, 1 (como prueba, no como obra), 2, 6, 7, 8, 9, 10. Y se sumó la evidencia a favor de la dirección actual: Kettle, Berg y Zia, Karlan.
> - **Qué cambia con la app nativa** (Wilmer, 7 oct; `cruces.md` punto 1): casi toda la sección 1 (PWA) queda vieja y se lee como «hoy, en la PWA». Cambian los caminos 3, 6, 8, 9 y 10. No cambia nada de lo que describe a la gente (WhatsApp, SINPE, OCF, informalidad, Keys y Wang, NN/g).
> - **Cruces aplicados:** 1, 2, 4, 7, 8, 9, 10, 11, 12, 13 y 15 de `cruces.md`.
> - **No comprobado en iPhone** ni en Android. Las capacidades de PWA salen de los datos de MDN y de WebKit, no de un teléfono. Lo que se dice de la app salió de correrla en Chromium con reloj fijo.
> - **Cómo leerlo:** ~~así~~ es lo que el escéptico dio por falso, con «[corregido: …]» al lado. Lo que se sostiene con matices está reescrito con el matiz. Donde el escéptico bajó una marca, está bajada. Lo que no tocó queda igual.
> - **Skills y revisión:** no cargué ninguno; el trabajo es aplicar correcciones a un informe en Markdown (los de página, gráfico o documento no aplican; `deep-research` ya lo aplicó el original). Falta pasarlo por `revisor-entrega` antes de mostrárselo a Wilmer (regla 12).

## Avisos del original que se conservan

- **Marcas:** [V] fuente primaria abierta · [V sec.] abierta, pero es prensa o resumen de un tercero · [R] solo el resumen del buscador (la página no abrió) · [I] inferencia · [NV] no verificado · [W] Wikipedia. El escéptico usó [NV] también para lo que solo vio en un resumen del buscador («[NV: solo resumen del buscador]»). Donde él puso esa marca, acá se respeta.
- **Nada se probó en un iPhone ni en un Android reales.** Las capturas de Homecoming son maquetas de `../../2026-10-05/finerd/imagenes/` (Chromium), no la app en un teléfono. El escéptico tampoco comprobó que las capturas salgan del mismo código que corrió.
- **Aviso de método del investigador:** un resumen automático de páginas de MDN dio una tabla de compatibilidad falsa (decía que `share_target` y `shortcuts` van en Safari de iPhone). Se corrigió leyendo los datos de MDN (browser-compat-data 8.1.4, 1 oct 2026). El escéptico bajó esos mismos datos y los reverificó.

---

## 1. ¿Qué es nuevo en 2025–2026 y qué puede hacer de verdad una PWA en iPhone y Android?

> **Cómo se lee esta sección.** Todo lo que sigue es «hoy, en la PWA». Si la app es nativa, casi todo queda viejo. Al final de la sección, en «Qué cambia si la app es nativa», hay una tabla con cada hallazgo.

### Takeaway
Casi todo lo «nuevo» que se ve en apps de plata (botones en la notificación, widgets, Live Activities, IA en el aparato, vibración fina) o no existe para una PWA en iPhone o exige un servidor. Lo que sí está al alcance y es nuevo de verdad: push para apps instaladas (iOS 16.4), push «declarativo» (iOS 18.4), toque físico en interruptores (iOS 18; el elemento `switch` llegó en iOS 17.4) y llaves derivadas de passkeys (iOS 18, con fallas). ~~Todo sitio como app en iOS 26~~ [corregido: en iOS 26 todo sitio agregado a la pantalla de inicio abre como app, pero eso cambia cómo se abre, no qué APIs hay. No «abre la puerta» a más funciones].

### Cited Findings
- **Push en iPhone solo si la app está en la pantalla de inicio**, desde iOS 16.4; el permiso se pide tras un toque del usuario; hay insignia en el ícono y respeta los modos de Concentración; usa el servicio de push de Apple [V, reverificado: entrada del 16 feb 2023] — [WebKit, «Web Push for Web Apps on iOS and iPadOS»](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/). **Matices que faltaban:** (a) la persona puede apagar «Open as Web App» al agregar el sitio. (b) Los datos de MDN dicen que `Notification` en iOS está indefinida salvo en web apps con `display` distinto del predeterminado; no se halló si en iOS 26 un sitio sin manifiesto recibe push [NV].
- **Push declarativo (iOS 18.4):** se suscribe y muestra la notificación sin service worker; «más privado y de menos energía»; sigue necesitando un servidor que mande el mensaje. El JSON de ejemplo trae `title`, `body`, `navigate`, `silent` y `app_badge`: **ni una acción** [V, reverificado: entrada del 27 mar 2025] — [WebKit, «Meet Declarative Web Push»](https://webkit.org/blog/16535/meet-declarative-web-push/).
- **iOS 26:** todo sitio agregado a la pantalla de inicio abre como app por defecto; «cero requisitos de instalabilidad»; ya no hace falta manifiesto para que se vea como app [V, reverificado] — [WebKit, Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/). (Imagen: `f4-webkit-ios26-agregar-pantalla-inicio.jpg`.) Ver el matiz (a) de arriba. Esto cambia cómo se abre, no qué APIs hay.
- **Botones dentro de la notificación («Ya pagué» desde el aviso):** MDN dice que solo valen en notificaciones persistentes [V] — [MDN, Notification.actions](https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions). Datos de MDN, reverificados: Chrome Android 53, Samsung 6, Firefox Android 152 (el original no lo mencionaba); Safari iOS **no** [V] — [MDN browser-compat-data 8.1.4](https://cdn.jsdelivr.net/npm/@mdn/browser-compat-data/data.json). Los botones exigen un push o un aviso del service worker, o sea un servidor [I, escéptico].
- Con esos mismos datos [V, reverificados]:
  - **Atajos al mantener el ícono** (`shortcuts`): Chrome Android 84 y Samsung 14; iPhone no.
  - **Recibir «Compartir»** (`share_target`): Chrome Android 76 y Samsung 12; iPhone no.
  - ~~**Sincronización periódica en segundo plano:** solo Chrome~~ [corregido: Chrome Android 80 y Samsung Internet 13, ambos Chromium; iPhone no].
  - **Insignia en el ícono:** iPhone 16.4 sí. Para Android la tabla se contradice: `setAppBadge` no; `clearAppBadge` desde Chrome 81.
  - **Elegir contacto:** Chrome Android. En iPhone existe desde 14.5 **solo detrás de una bandera** (`Contact Picker API`); por eso «solo Chrome Android» es correcto por defecto.
  - **Prompt API (IA en el navegador):** `LanguageModel`, Chrome 148 en escritorio; ni Android ni iPhone.
  - **Vibración:** Chrome Android 32; iPhone no.
  - **Avisos programados desde el teléfono:** no hay ninguna API en esos datos (el escéptico buscó `trigger`, `TimestampTrigger` y `showTrigger`: nada) [I, por ausencia].
  - Tabla armada: `f4-pwa-capacidades-ios-android.jpg`. La tabla corregida está más abajo.
- **Toque físico en iPhone:** el elemento `<input type=checkbox switch>` llegó en Safari 17.4; Safari 18.0 le agrega una vibración al tocarlo, como los interruptores de Ajustes [V, reverificado] — [WebKit, Safari 17.4](https://webkit.org/blog/15695/webkit-features-in-safari-17-4/), [WebKit, Safari 18.0](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/). La API de vibración no existe en iPhone [V, datos de MDN]. Que el toque salga también al activar el interruptor **por código** (por ejemplo al anotar un pago) no está dicho [NV]: la entrada habla de cuando la persona lo toca.
- **Llave desde una passkey (extensión PRF):** Safari 18.0 la agrega «para sacar una clave simétrica de una passkey y cifrar datos del usuario» [V, WebKit 18.0 arriba]. Pero los datos de MDN marcan que **al usar** la passkey (no al crearla) no está en Safari de iPhone (error de WebKit 259934) [V, datos de MDN], y un ingeniero de Apple confirmó en un foro que, con el código QR entre aparatos, PRF devolvía valores distintos al del mismo aparato; la mejora seguía pendiente en abril de 2025 [V, foro; ya de hace 18 meses] — [Apple Developer Forums](https://developer.apple.com/forums/thread/774112). Chrome sí lo maneja en los dos flujos (mismo foro). *El escéptico no revisó esta fila; queda como estaba.*
- **Datos guardados:** las apps de la pantalla de inicio llevan su propio contador del tope de 7 días de Safari, y no se borran mientras se usen [V, de 2020] — [WebKit, ITP](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/); desde Safari 17 la cuota de una app de pantalla de inicio es la misma que en el navegador [V] — [WebKit, políticas de almacenamiento](https://webkit.org/blog/14403/updates-to-storage-policy/); `navigator.storage.persist()` desde iOS 15.2 [V, datos de MDN].
- **Voz:** leer en voz alta (`speechSynthesis`) existe en iPhone desde iOS 7 y en Chrome Android desde el 33 [V, datos de MDN]. El dictado (`SpeechRecognition`) existe con prefijo en los dos, pero «en Chrome el audio se manda a un servicio web» [V] — [MDN, SpeechRecognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition). Las voces en español de Apple listadas para VoiceOver son Argentina, Chile, Colombia y México (y España en macOS); no se vio una voz de Costa Rica [R] — [Apple, idiomas de VoiceOver](https://support.apple.com/en-au/111748).
- **Instalar en Android:** Chrome genera un WebAPK que aparece en el lanzador [V] — [web.dev, WebAPKs](https://web.dev/articles/webapks); que necesite los servicios de Google Play y, sin ellos, caiga a un simple acceso directo, se vio solo en un resumen del buscador de la documentación de Chromium [R] — [Chromium docs](https://chromium.googlesource.com/chromium/src/+/1b1ad5ac6b94de702677ca11e80e759b607eb282/docs/google_play_services.md).
- **IA y voz «conversacional»:** CGAP y los miembros de AFI señalan riesgos: modelos generales rinden peor en idiomas con pocos recursos, sesgo, privacidad [R] — [CGAP, «AI's promise»](https://www.cgap.org/blog/ais-promise-new-era-for-financial-inclusion), [AFI](https://www.fsb.org/uploads/AFI.pdf). Una IA en la nube choca con «todo vive en el teléfono» [I].
- **Tecnología calmada:** Weiser y Brown la definieron en Xerox PARC en 1995 como la que «informa sin exigir nuestra atención»; Amber Case la formalizó en un libro de 2015 [W] — [Wikipedia](https://en.wikipedia.org/wiki/Calm_technology). Es un principio, no una API.
- **Ya sabido en esta carpeta:** widgets, Siri y Live Activities son de apps nativas; «Siri y widgets: imposible en PWA» [V repo] — `docs/investigacion/2026-10-05/finerd/para-wilmer.md`. El original no abrió la documentación de WidgetKit [NV]; F7 sí la abrió (ver la tabla de nativa).

### La tabla de capacidades de la imagen, corregida

La imagen `f4-pwa-capacidades-ios-android.jpg` queda vieja en las filas que se marcan abajo. Las filas «no reverificado» no las tocó el escéptico.

| Qué | iPhone (app instalada) | Android | Qué corrigió el escéptico |
|---|---|---|---|
| Push | iOS 16.4, solo instalada | Chrome 42 | Matices (a) y (b). Chrome 42: no reverificado |
| Push declarativo | iOS 18.4 | sin verificar | JSON sin acciones; sigue necesitando servidor |
| Botones en la notificación | No | Chrome 53, Samsung 6, Firefox 152 | Se suman Samsung y Firefox |
| Aviso programado sin servidor | No | No | Sin API en los datos [I, por ausencia] |
| Insignia | iOS 16.4 | tabla contradictoria | `setAppBadge` no; `clearAppBadge` Chrome 81 |
| Atajos al mantener el ícono | No | Chrome 84, Samsung 14 | Se suma Samsung |
| Recibir «Compartir» | No | Chrome 76, Samsung 12 | Se suma Samsung |
| Compartir hacia WhatsApp | iOS 12.2 | Chrome 61 | No reverificado |
| Sincronización periódica | No | Chrome 80, Samsung 13 | ~~«solo Chrome»~~ [corregido: Chrome y Samsung] |
| Leer en voz alta / dictado | iOS 7 / 14.5 con prefijo | Chrome 33 / 33 con prefijo | No reverificado |
| Vibración o toque físico | API no; `switch` sí (iOS 18) | Chrome 32 | El `switch` es de 17.4; el toque, de 18 |
| Llave desde passkey (PRF) | iOS 18 al crear; al usar, sin confirmar | Chrome 116 | No reverificado |
| Elegir un contacto | No (14.5 solo con bandera) | Chrome 80 | Matiz de la bandera |
| IA en el navegador | No | No (Chrome 148, escritorio) | Verificado |
| Widgets de inicio o bloqueo | No [I] | No [I] | Son de apps nativas |

### Qué cambia si la app es nativa

Fuentes: sección 6 del escéptico [I], `cruces.md` 1 y 13, y las notas de F7 (`app-nativa.md`) y F8 (`captura-nativa.md`). **F7 y F8 todavía no tienen escéptico:** lo que viene de ellas va como [F7] o [F8], sin más marca que la suya.

| Hallazgo de esta sección | Hoy, en la PWA | Si la app es nativa |
|---|---|---|
| Botones en notificaciones, atajos, compartir hacia la app, vibración, insignia, widgets, Live Activities, IA en el aparato, contactos | iPhone: casi nada de esto existe | Son capacidades normales de los dos sistemas [I, escéptico]. [F7] Notificaciones locales con hasta 4 botones en iOS y 3 en Android; widgets de inicio y bloqueo; atajos con App Intents en iPhone y atajos del ícono en Android. Una Live Activity el día de pago no encaja según las propias plataformas |
| Avisos programados sin servidor | No existen | **Es la pieza que más cambia.** [F7] Los avisos locales se programan sin servidor [V]. Tope de 64 pendientes por app en iPhone [V*, foro]. En Android hay que reprogramarlos al reiniciar |
| Push solo con app instalada (16.4), push declarativo (18.4), iOS 26, `switch` | Es lo que hay | Pasan a ser historia de la web. El push remoto nativo sigue necesitando un servidor |
| Servidor | «Push sin servidor» es falso: **el servidor ya existe** (respaldo cifrado, `servidor/boveda.mjs` y `netlify/functions/sync.mjs`) [V escéptico F3; cruces 13] | Para push web faltaría otra función, claves VAPID y el manejador en el service worker. Con avisos locales, nada de eso hace falta |
| Datos guardados (7 días de Safari, cuotas, `storage.persist()`) | Es un riesgo | Otro mundo. «Todo vive en el teléfono (localStorage)» necesita una decisión nueva sobre dónde |
| Peso de 5,3 MB en 4G | Primera apertura | Tamaño de descarga en la tienda |
| Android 64 % / iOS 36 % | «Mirar el gusto de Wilmer» | Hay que decidir qué plataformas se construyen. Un tercio de iPhone no se descarta |
| Llave desde passkey (PRF) | Conflicto entre WebKit, MDN y el foro | El conflicto deja de importar. El riesgo de perder datos no desaparece. [F7] Llavero, Secure Enclave y Keystore, Face ID y huella, iCloud Backup y Auto Backup |
| Distribución (camino 9) | Un enlace | La puerta es una tienda. Las guías 3.2.1(viii) y 5.1.1(ix) de la App Store (apps de «money management» de la institución financiera y de una entidad legal) están como [R] y como pregunta para el abogado hasta que el escéptico de F7 entregue (cruces 15) |
| WebAPK en Android | Chrome genera un acceso en el lanzador | Se reemplaza por la publicación en tienda [I, mío; ni el escéptico ni F7 lo dicen así] |

**No cambia** (es del usuario, no de la tecnología): WhatsApp 98 %, SINPE 2028, OCF, Keys y Wang, Stewart, informalidad, efecto unidad, efecto avestruz, NN/g [escéptico].

### Inferences
- Hoy, en la PWA, la superficie más fuerte es **el calendario** (el `.ics` que Homecoming ya genera): aparece en la pantalla de bloqueo y en los widgets del calendario del sistema, sin servidor y con alarmas [I; no comprobado en un teléfono]. En una app nativa ese lugar lo toman los avisos locales [I].
- Un push web útil exige servidor. Homecoming ya tiene uno, pero guardaría la suscripción de cada teléfono: hay que decidirlo con la promesa «no hay servidor ni cuentas» delante. En nativo, los avisos locales no lo necesitan.
- Hoy, en iPhone, todo lo que dependa de botones de acción, atajos, «Compartir hacia Homecoming» o vibración fina no se puede; en Android sí. ~~Wilmer usa iPhone: cualquier función solo-Android no la va a ver él.~~ [corregido: en una app nativa todo eso es normal en los dos sistemas. El problema ya no es qué funciona en iPhone, sino qué plataformas se construyen y cómo las prueba Wilmer.]

### Gaps
- Si el push declarativo existe en Android o Samsung Internet: no se verificó.
- ~~No se pudo abrir WidgetKit~~ [corregido: F7 lo abrió; ver la tabla de nativa]. Lo que sigue sin probar es que el `.ics` salga en el widget del calendario de iOS.
- Lo de PRF sigue en conflicto (WebKit blog sí, MDN no al usar, foro con fallas en abril de 2025). En nativo deja de importar.
- Si en iOS 26 un sitio sin manifiesto recibe push [NV].

---

## 2. ¿Qué ya sabe usar la gente tica, y qué teléfono y qué perfil tiene?

### Takeaway
La gente ya domina dos gramáticas: **WhatsApp** (casi universal, sin diferencia por escolaridad [NV]) y **SINPE Móvil** (teléfono como identidad, monto grande, ✓, comprobante). Android es la mayoría del **tráfico web** (entre un 58 % y un 69 %, según la fuente, el mes y si se mide por sistema o por marca; no mide personas). El perfil financiero es bajo: poco ahorro, dificultad con intereses, y un 36 % de conocimiento adecuado [NV]. Pero el 85 % ve el ingreso de su hogar como regular y estable [V sec.]. La alfabetización lectora no es el problema (cerca del 97 %): lo es la numeracia.

### Cited Findings
- **WhatsApp:** ~~98 % de la población con celular lo usa~~ [corregido: 98 de cada 100 **personas con teléfono**, no «adultos»; la imagen `f4-contexto-tico-cifras.jpg` dice «adultos» y hay que cambiarla]; «no hay diferencia estadística según lugar de residencia, género o nivel educativo» [NV: solo resumen del buscador; `cicom.ucr.ac.cr` y `crhoy.com` están bloqueados, también para el escéptico] — [CICOM-UCR, informe de apps](https://cicom.ucr.ac.cr/cicom_informe_apps-2025/), [CRHoy](https://crhoy.com/tecnologia/informe-casi-toda-la-poblacion-costarricense-usa-whatsapp/). Facebook, 85 % [NV, mismo resumen]. **Dos dudas sin cerrar:** no se sabe el tamaño de la muestra ni el margen, y no está claro de qué año es: una búsqueda dice «Nuestras apps de cada día **2024**» (así la cita la imagen) y el enlace del original dice **2025**. Que usen WhatsApp no dice que quieran compartir plata por ahí (el camino 6 es [I]).
- **SINPE Móvil:** vincula un número de teléfono a una cuenta; más de 3,5 millones de personas suscritas a fines de 2024 y 648 millones de transacciones en 2024; si cambiás de número y no avisás, el número viejo puede pasar a otra persona [V, reverificado: comunicado del BCCR del 30 abr 2025] — [BCCR](https://www.bccr.fi.cr/cr/es/noticias/listado-de-noticias/2025/usuarios-de-sinpe-movil-que-cambien-su-numero-de-telefono-celular-deben-reportarlo-a-su-entidad-fina.html). En 2025: 4,52 millones de suscriptores, 747,5 millones de transacciones, promedio cerca de ₡16.500 [R] — [CRHoy](https://crhoy.com/economia/transacciones-por-medio-de-sinpe-movil-superaron-los-%E2%82%A112-billones-durante-2025). Usuario promedio de 41 años y 51,4 % mujeres. El «80 % de los mayores de 15» ya lo había dejado en duda una verificación previa [V repo] — `docs/investigacion/2026-10-05/finerd/A4-bancos-ticos.md`. **La imagen `f4-contexto-tico-cifras.jpg` muestra ese «~80 %» con marca [V repo]: hay que sacar la tarjeta o marcarla como dudosa** [escéptico].
- **Cómo lo explica BAC:** Transferencias → SINPE Móvil → «Seguí los pasos»; solo hace falta el número de teléfono; límite de ₡100.000 al día sin comisión; hace falta la app Código BAC; se cambia de banco con un SMS «INACTIVE» al 7070 1222; el sitio **vosea** («Ingresá», «Seleccioná», «Seguí») [V] — [BAC, SINPE Móvil](https://www.baccredomatic.com/es-cr/personas/landing/sinpe-movil). (Ojo: la investigación previa halló que ningún banco vosea *dentro* de la app; esto es el sitio.)
- **Lo que viene:** el BCCR prepara un SINPE Móvil nuevo para 2028; «de fijo tiene que haber un código QR»; el director de Sistemas de Pago pidió no crear expectativas [V sec., reverificado: La Nación, 19 ago 2026] — [La Nación](https://www.nacion.com/economia/sinpe-movil-cambiara-bccr-prepara-una-nueva/UN4SPSK2FVCQDFSRTD3ZVMP2YA/story/). Banca abierta: Costa Rica la está evaluando desde 2023, sin reglamento hallado [R] — [Fiskil](https://www.fiskil.com/open-finance-tracker/costa-rica). **No cambia con la app nativa.**
- **Android contra iPhone:** Android 64,02 % e iOS 35,97 % en agosto de 2026 [NV: solo resumen del buscador; `gs.statcounter.com` bloqueado] — [StatCounter](https://gs.statcounter.com/os-market-share/mobile/costa-rica). La investigación previa anotó 69,34/30,66 en setiembre [R repo]. Por marca, Apple 42,12 % en julio [NV] — [StatCounter, marcas](https://gs.statcounter.com/vendor-market-share/mobile/costa-rica). Entre usuarios de smartphone en una plataforma de anuncios, 92,5 % Android en febrero de 2026, con Huawei Y9 Prime 2019, Galaxy A21s y P30 lite entre los más usados [R] — [Start.io](https://www.start.io/audience/smartphone-users-in-costa-rica). **Las cuatro cifras no concuerdan**; StatCounter mide páginas vistas, no personas. [Corregido: dar el rango como «entre 58 y 69 % del **tráfico web**, no de las personas»; no usar el 92,5 % de Start.io (audiencia de anuncios); y notar que «Apple 42,12 % por marca» contra «iOS 35,97 % por sistema» no pueden estar medidos igual: es ruido.] Un tercio de iPhone no es poco.
- **Gama de los equipos:** en Centroamérica, Samsung 41 % de los envíos del segundo trimestre de 2026; los de menos de US$300 fueron 84 % de los envíos de 2025 [R] — [Telecom Lead sobre Omdia](https://telecomlead.com/?p=127573). Costa Rica no viene desglosada.
- **Celulares e internet:** 92,9 % tiene celular propio y 79,9 % accede a internet móvil sin depender de wifi (encuesta MICITT 2024) [R] — [MobileTime](https://mobiletime.la/noticias/26/05/2025/internet-movil-segun-el-micitt/). Entre quienes no contratan internet, 19 % dice no saber para qué o cómo usarlo (ENAHO 2023) [V sec.] — [Delfino](https://delfino.cr/2024/06/sutel-reitera-la-necesidad-de-cerrar-brecha-de-acceso-a-internet-en-el-pais).
- **Edad:** entre mayores de 65 que usan tecnología, 73,9 % manda mensajes, 45 % navega, 21,3 % hace operaciones bancarias en línea y 6,1 % compra en línea (ENAHO 2023) [V sec.] — [Delfino](https://delfino.cr/2024/10/ageco-e-inec-comparten-una-imagen-sobre-estado-actual-de-poblacion-adulta-mayor-en-costa-rica).
- **Alfabetización:** 97,0 % de alfabetismo adulto en 2021 [R, fuente débil] — [Measured World](https://measuredworld.com/countries/costa-rica/education). No hay una cifra de 2022–2026 con fuente primaria.
- **Capacidad financiera (OCF/Sugef/CAF; 1.170 personas mayores de 18, cara a cara, 7 jun–11 jul 2023, margen 2,9 %):** 55 % no logró ahorrar en 12 meses; ~~24 % no cubre sus gastos de forma constante~~ [corregido: el 24 % dice que «siempre fue un problema» que los ingresos alcanzaran]; 31 % no tiene un mes de gastos de reserva; 41 % vería «muy difícil» conseguir ₡400.000 en una emergencia; respondieron bien la matemática simple, pero con tasa de interés o inflación el acierto «disminuyó drásticamente» [V sec., reverificado] — [Delfino](https://delfino.cr/2024/05/1-de-cada-4-costarricenses-tiene-problemas-para-que-sus-ingresos-lleguen-a-fin-de-mes). **Lo que el original no puso y que juega en su contra** [V sec., mismo artículo]: el **85 %** considera su ingreso del hogar «regular y estable»; el 69 % guarda plata aparte para facturas; el 61 % tiene un plan para su ingreso. «Solo 36 % con conocimiento adecuado» y «29 % con exceso de confianza» [NV: no aparece en el artículo de Delfino ni en las búsquedas del escéptico] — [El Observador](https://observador.cr/29-de-adultos-en-costa-rica-tiene-exceso-de-confianza-sobre-su-conocimiento-en-finanzas-puede-llevar-a-decisiones-equivocadas/).
- **PISA 2022 (estudiantes de 15 años, no adultos):** 43 % bajo el nivel 2 en competencia financiera (OCDE, 18 %); Costa Rica participó por primera vez [R, repetido en dos resúmenes] — [OCDE, ficha de Costa Rica](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv-factsheets_34d60137-en/costa-rica_2a81b07b-en). En matemática, 385 puntos, y «9 de cada 10 estudiantes en los niveles más bajos» según el Estado de la Educación [V sec.] — [Delfino](https://delfino.cr/2025/08/estado-de-la-educacion-estudiantes-de-secundaria-muestran-niveles-de-desempeno-de-primaria-en-pruebas-pisa).
- **Habilidad digital en general (otros países):** de los adultos de 33 países, 26 % no usa computadora, 14 % está bajo el nivel 1 y 29 % en el nivel 1; unos dos tercios no pueden hacer tareas de varios pasos [V, 2016, OECD vía NN/g; no incluye necesariamente a Costa Rica] — [NN/g](https://www.nngroup.com/articles/computer-skill-levels/).
- **Hábitos locales ya documentados en este repo:** quincena, aguinaldo, salario escolar, fiado de la pulpería con cuaderno, intereses «por semana o por mes», solidaristas y cooperativas [V repo] — `docs/investigacion/2026-09-28/4-contexto-tico.md`, `docs/investigacion/2026-10-01/v751/palabras-ticas.md`. No se repiten.

### Inferences
- Patrones tomados de SINPE que Homecoming puede reutilizar sin copiar a nadie: monto grande y ✓ (ya está), comprobante que se comparte (ya está en el recibo), el SMS corto como interfaz, y «el teléfono es la identidad» (el código de 10 caracteres del respaldo ya va por ahí).
- Con una mayoría Android y equipos baratos, las pruebas a 320/360/390 de CLAUDE.md están bien de ancho, pero faltan: Chrome en un Samsung de gama baja y **el peso de 5,3 MB** en datos prepago. En nativo, el peso pasa a ser el tamaño de descarga en la tienda y el equipo de gama baja sigue importando [I].
- El gran faltante de datos: nadie publica el perfil de edad y escolaridad de quien usa apps de plata en Costa Rica. Lo más cercano (SINPE, 41 años de promedio) es el de pagos, no el de deuda.

### Gaps
- Tamaños de pantalla comunes en Costa Rica: StatCounter bloqueado; no se halló otra fuente [NV].
- No se halló una encuesta del BCCR de inclusión financiera con edad y escolaridad; el INEC dio 403. No se buscó a fondo Global Findex 2025 por país.
- «Cuántos usan Banca Móvil de BAC, BN, BCR o Popular» con una fuente primaria: no.
- De dónde sale el 36 % / 29 % de la OCF: sin fuente abierta.

---

## 3. La posición contraria, con evidencia

### Takeaway
Hay cinco argumentos serios contra la dirección actual. El original decía que dos tocaban el núcleo del producto; el escéptico los revisó y **los dos quedan más chicos de lo dicho**:
1. ~~El pago «ya pagué» y el paso 2 de Armá tu plan anclan al mínimo, que es justo lo que la literatura muestra que perjudica.~~ [corregido: «Ya pagué» trae el pago que el plan asigna a esa deuda, no el mínimo. Lo que puede anclar es el paso 2: muestra el total de cuotas y su ayuda dice «Si ahora no podés, poné 0: está bien para empezar», con un botón «Nada por ahora». Es una hipótesis razonable, para probar con cinco personas.]
2. ~~Las horas de vida y el ÷ 173 suponen un salario mensual fijo, que no describe a entre 36 y 38 % de los ocupados.~~ [corregido: describen mal a quien tiene ingreso que cambia, algo así como **una quinta o cuarta parte** de los ocupados (los independientes), no 36–38 %].

Lo de «más arte» y «menos texto» no está tan mal como parece: la evidencia dice que no es ni lo uno ni lo otro, sino **más sencillo** y **con dibujos que expliquen**.

### Cited Findings

**A. Cajitas y cifras de más (la pantalla Hoy nueva).**
- ~~La maqueta de Hoy trae nueve cifras en la primera pantalla (₡140.000, «el 5», «3 pagos», 1.935 h, ₡41.292, «el 24», ₡1.800.000, 2,2 meses, 3 %)~~ [corregido: esas nueve están en la **página entera** (390 × 1160). A 390 × 844 se ven **seis** (₡140.000, «el 5», «3 pagos», 1.935 h, ₡41.292 y «el 24»); el ahorro y el camino quedan debajo de la barra de pestañas. **La v7.57 también tenía nueve** (₡140.000, el 5, 3 pagos, 1.935 h, ₡16.220.000, ₡8.382, 58 h, ₡41.292, el 24). Cambiaron cuáles, no cuántas: salieron tres de la tarjeta de horas y entraron ₡1.800.000, 2,2 meses y 3 %. El rediseño no sumó cifras.] [V escéptico, corrió la maqueta en Chromium; `cruces.md` 11] — `f4-hc-hoy-cajitas-numeros.jpg`.
- Quien tiene poca numeracia entiende menos información numérica y «se queda con información menos completa y menos entendida»; presentar menos números mejora la decisión («less is more», Peters y otros, 2007) [NV, antes R: el escéptico no pudo abrir el texto] — [Chalmers, «Numeracy and decision making»](https://research.chalmers.se/en/publication/82667).
- Un número sin referencia es difícil de evaluar solo («3 %» de qué; «2,2 meses» es bueno o malo): hipótesis de evaluabilidad de Hsee [~~R~~ NV, según el escéptico] — [Stafforini, Hsee 1996](https://stafforini.com/works/hsee-1996-evaluability-hypothesis-explanation/). Lo que sí es cierto: «3 %» y «2,2 meses» **no traen referencia** en la maqueta [V escéptico].
- **Efecto unidad:** las diferencias parecen mayores cuando se dan en una escala con más unidades (kilojulios contra kilocalorías; una garantía de 7 años igual a una de 84 meses); recordar otra unidad elimina el efecto [V, abstract vía RePEc] — [Pandelaere, Briers y Lembregts, JCR 2011](https://ideas.repec.org/a/oup/jconrs/doi10.1086-659000.html). ~~«1.935 h» infla la deuda frente a «11,2 meses de trabajo» (1.935 ÷ 173) [I]~~ [corregido: el efecto es sobre **diferencias entre opciones comparadas**, no sobre cuánto «pesa» un número solo. En Hoy la comparación real es horas contra colones: la v7.57 mostraba «₡16.220.000 · a ₡8.382 la hora» y la maqueta nueva solo «1.935 h»; en colones el número es unas 8.400 veces más grande. Por la misma regla, «17 horas a casa» por pago se ve más grande que «0,1 meses»: **favorece** el eje de horas [I]. Sirve como idea para probar con cinco personas, no como argumento contra las horas.]
- **Efecto avestruz:** ~~en datos bancarios~~ [corregido: en los datos de Meniga, una plataforma de finanzas personales usada por cerca del 20 % de los adultos de Islandia], la atención se correlaciona positivamente con el efectivo y **negativamente con la deuda de consumo**, y sube cuando el saldo pasa de negativo a positivo [V] — [Olafsson y Pagel, NBER 23945](https://www.nber.org/papers/w23945). Los ingresos llevan a abrir la cuenta [V original; el escéptico no lo reverificó]. **Matices:** (a) la plataforma se parece más a Homecoming que «datos bancarios». (b) Es una correlación de entradas a la plataforma; no mide la reacción ante un número grande. «Un número grande y asustador en la puerta de entrada puede espantar a quien más lo necesita» sigue siendo [I]. El remedio plausible es **qué número va primero**: la maqueta nueva ya pone primero el próximo pago (₡140.000), no la deuda total.
- *En contra de este argumento:* Wilmer aprobó las cuatro cajitas («esas 4 me gustan»), cada una se toca y el tamaño es grande; ningún estudio hallado prueba cajitas 2 × 2 contra una lista. Y para Kettle y otros, ver el avance en la cuenta más chica motiva (apoya la bola de nieve y el «cuánto del camino llevás») [V, abstract vía RePEc; el original lo había leído en Netspar como [R]] — [Kettle y otros, JCR 2016](https://www.netspar.nl/en/knowledge-hub/repayment-concentration-and-consumer-motivation-to-get-out-debt/).

**B. Más ilustración.**
- **Detalles seductores:** el metaanálisis de Rey (2012) halló efectos negativos medianos sobre recuerdo y transferencia, sobre todo si son visuales [NV, antes R: el escéptico no pudo abrir el texto]; Harp y Mayer (1998) lo mostraron con ilustraciones sin relación [R] — [Learning Scientists](https://www.learningscientists.org/blog/2019/6/20-1).
- **Pero** las imágenes muy ligadas al texto aumentan la atención y el recuerdo, y las personas de baja alfabetización son las que más ganan; la respuesta emocional a la imagen decide si sube o baja la conducta [NV, antes R: el escéptico tampoco pudo abrir este texto] — [Houts y otros 2006, PubMed](https://pubmed.ncbi.nlm.nih.gov/16122896/).
- Para quien no lee, un estudio con 58 personas en India halló que los diseños sin texto se prefieren con fuerza; con texto, 0 de 20 pudo completar la tarea; con voz, 13 de 18 (72 %); con multimedia, 20 de 20 [V, 2009, PDF abierto por el escéptico] — [Medhi, Gautama y Toyama, CHI 2009](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/medhi_chi2009.pdf) (`f4-medhi-2009-recomendaciones.jpg`). Pero CGAP advierte que los íconos «son otro alfabeto» y que las fotos literales funcionan mejor que los símbolos [V, 2014] — [CGAP, Lehrer y West](https://www.cgap.org/blog/literacy-hidden-hurdle-to-financial-inclusion), [CGAP, lecciones](https://www.cgap.org/node/1793). Son poblaciones sin lectura; Costa Rica ronda el 97 %.
- **Peso:** `index.html` ~5,3 MB y la primera apertura en 4G no se ha medido [V repo, CLAUDE.md]. En nativo, es el tamaño de descarga.
- **Lo que cuesta el arte nuevo** [V escépticos F1 y F5; `cruces.md` 7 y 8]: la casa aprobada mide 1,92:1; a 390 px de ancho son unos 203 px de alto, el 24 % de la pantalla. Una casa más grande necesita arte nuevo con otra proporción. El arte del camino vive hoy en un hueco de 96 × 72 px; uno más grande es cambio de pantalla y va primero al spec.
- *Lectura:* el dibujo que explica (el tarrito que sube de nivel, la casa) tiene respaldo; el que ambienta (la franja de la ventana en Hoy) no tiene evidencia a favor ni en contra [I].

**C. Menos texto.**
- Quien lee con dificultad lee palabra por palabra y «se queda» en el texto; el sitio reescrito para ellos subió la velocidad de las tareas en 135 % y también ayudó a los que leen bien; recomiendan nivel de sexto grado, una columna, poner la idea principal arriba del todo y **evitar texto que se mueve o cambia** («Static text is easier to read») [V, reverificado: 13 mar 2005, EE. UU., páginas web] — [NN/g, lectores de baja alfabetización](https://www.nngroup.com/articles/writing-for-lower-literacy-users/).
- ~~Homecoming tiene 56 frases que rotan, carretes que ruedan números (0,9–1,8 s) y textos que se abrevian. Lo que pide NN/g es sencillez y quietud, no brevedad.~~ [corregido: la cita es exacta; la aplicación era exagerada. La frase del día cambia **por fecha** (`tipOfDay()` usa un índice por día; no hay `setInterval`), así que mientras alguien lee está quieta: **no aplica**. Lo que sí cae en «se mueve» son los **carretes de números** (0,9–1,8 s); ya hay opción de reducir movimiento. No sirve para pedir «menos frases».] [V escéptico, leyó el código]
- En «Ya pagué», la palabra más difícil es «Intereses incluidos», y la OCF halló que el interés es justo donde falla la gente [V sec., Delfino 2024]. Quitar la explicación («Tu comprobante los muestra») puede dejarla sola con el concepto más duro. **Un hueco más** [V escéptico F3; `cruces.md` 12]: los bancos ticos meten comisiones y cargos en el pago de la tarjeta, pero la hoja solo pregunta «Pólizas y cargos» en los préstamos. Una frase como «los intereses no bajan la deuda, lo demás sí» es falsa en una tarjeta con comisión. El BCR dice «amortización» y «capital»; el Popular, «principal».
- *A favor de menos texto:* nueve palabras menos son menos segundos de lectura palabra por palabra. Y reglas cortas ganan a un curso largo en gente de pocas destrezas (camino 4).

**D. Un compañero en una app de deuda.**
- **No se hallaron estudios revisados por pares** sobre mascotas y pago de deudas; solo blogs de la industria [gap]. Los casos de F2 (Duolingo, Focus Friend) son de otro tema.
- **Sí existe una app de deudas con mascota:** Charlie (EE. UU., 2021) tiene un pingüino, arma planes de deuda y quedó en manos de Chime [R: solo resúmenes de buscador de cinco medios bloqueados; escéptico de F2; `cruces.md` 4]. Los resúmenes no coinciden del todo en el final: «comprada por Chime» (F2) contra «la app se cerró en agosto de 2021 y el equipo pasó a Chime» (escéptico de F6). No se contradicen, pero no están verificados. Dave tiene un oso con anteojos, pero es de adelantos de salario. Nadie midió una mascota en una app de deudas: no hay estudio de resultado.
- El tarrito que cambia de ánimo con el avance puede darle a quien va atrasado un motivo para no abrir la app (efecto avestruz, arriba) [I]. La respuesta emocional ante la imagen cuenta (Houts, arriba) [R]. **Con la decisión de Wilmer sobre el tarrito como personaje de marca** (`cruces.md` 2) pierde peso lo de «estados de ánimo dentro de la app», que es donde este riesgo pega; gana peso lo de marca (redes, animación corta, ícono). El riesgo de «motivo para no abrir la app» aplica solo si el ánimo del tarrito vive dentro de la app [I].
- **Lo más cercano a evidencia a favor del compañero** (el escéptico la reubicó desde el camino 4): la novela sudafricana con una trama de deuda redujo el crédito de tienda y el juego; las personas recordaban con fuerza los mensajes del personaje principal, y el estudio habla de «influencias emocionales» [V, abstract vía RePEc] — [Berg y Zia, JEEA 2017](https://ideas.repec.org/a/oup/jeurec/v15y2017i5p1025-1055..html). Es **narrativa con un personaje emocional**, en televisión; no es una mascota en una app.

**E. Un solo botón destacado: «Ya pagué».**
- ~~La hoja viene con el monto de la cuota ya escrito (140000) y el botón «Anotar el pago».~~ [corregido: el monto sí viene escrito, pero **no es la cuota ni el mínimo**. Es lo que el plan asigna a esa deuda este mes (`monthPayments` → `monthSplit` → `simulate(...).alloc`): ₡140.000 = ₡55.500 de mínimo de la tarjeta BAC + ₡84.500 de «lo de más» (presupuesto ₡520.000 menos mínimos ₡435.500), porque la bola de nieve apunta a esa tarjeta. Es el mismo número grande de «TU PRÓXIMO PAGO» en Hoy. El Préstamo Popular (₡165.000) y el Carro (₡215.000) reciben su cuota.] [V escéptico, código y corrida; `cruces.md` 10] — `f4-hc-ya-pague-prellenado.jpg` (es la v7.57).
- **Keys y Wang** [V, resumen y texto completo leídos por el escéptico]: en el **29 % de las cuentas** el pago está en o cerca del mínimo (a menos de US$50) **en la mayoría de los meses** (~~«siempre»~~; y son cuentas, no personas); entre el 9 y el 20 % de las cuentas responde más a los cambios en la fórmula del mínimo que a su liquidez, «una cota inferior» del papel del anclaje (el 29 % mezcla falta de liquidez con ancla; la parte ancla es 9–20 %); menos del 1 % de las cuentas adoptó un pago alternativo sugerido (el pago a tres años de la ley CARD), y ese efecto se desvanece en un tercio en un año — [Keys y Wang, NBER 22742](https://www.nber.org/papers/w22742). **El anclaje ocurre al subir y al bajar el mínimo:** un ancla alta sube lo que la gente paga. El paper **no prueba** que opciones tocables funcionen; solo que un aviso estático no.
- **Stewart 2009:** ~~quienes veían el mínimo dijeron que pagarían un 70 % menos [R]~~ [corregido, NV: solo resumen del buscador: experimento con 413 personas; **entre el 36 % que paga menos del total**, quienes veían un mínimo pagarían en promedio un 70 % menos; más una encuesta con 248 estados de cuenta reales. Son pagos declarados; en datos reales el efecto es de 9–20 % de las cuentas, mucho menor. No se cita junto con Keys y Wang como si fueran el mismo tamaño de efecto] — [Stewart 2009, Psychological Science](https://wrap.warwick.ac.uk/id/eprint/2552).
- La acción que más mueve la deuda es pagar más que la cuota; en la pantalla Hoy esa acción es una fila sin resaltar («¿Te cayó plata extra?») [V maqueta] — `f4-hc-hoy-cajitas-numeros.jpg`. Aclaración del escéptico: el monto escrito en «Ya pagué» ya incluye lo de más que la persona puso en el paso 2. «Ya pagué» solo anota; ~~un toque sin pagar produce un registro falso [I]~~ [corregido: anotar son **dos toques** («Ya pagué» abre la hoja; «Anotar el pago» guarda) y hay «Deshacer» (`payConfirm`, `shPay`)] [V escéptico].
- **El paso 2 de Armá tu plan:** ~~abre con el total de las cuotas («₡435.500 al mes») como titular y pregunta cuánto más, con 0 como valor de entrada~~ [corregido: verdadero a medias. (a) El total sale en dos lugares: el párrafo de arriba («Tus pagos suman ₡435,500 al mes. Eso ya está contado») y el titular. (b) En la demo, el 87,3 % de ese total son dos préstamos de cuota fija (₡165.000 + ₡215.000) y solo el 12,7 % es la tarjeta (₡55.500): casi todo el «ancla» no se puede bajar. (c) **El campo no arranca en 0:** con un plan nuevo está vacío. El «0» y el mensaje «Pagando ₡435,500 al mes, terminás en 53 meses (febrero de 2031)» salen al tocar «Nada por ahora»; la imagen del original está sacada después de eso. Con un plan ya armado, trae lo de más guardado (₡84.500). (d) El original no cita dos cosas que pesan más para su argumento: el texto «**Si ahora no podés, poné 0: está bien para empezar**» y el botón «**Nada por ahora**», la forma más fácil de seguir (un toque). Eso normaliza el cero con más fuerza que el número del mínimo. (e) Al escribir cualquier monto ya sale «Con eso terminás unos N meses antes que pagando solo ₡435,500» (con ₡20.000, «unos 4 meses antes»; con ₡100.000, «unos 14 meses antes»).] [V escéptico, reprodujo la pantalla] — `f4-hc-paso2-minimo-ancla.jpg`. El anclaje va en la misma dirección que el de las tarjetas [I; no probado aquí].
- **«Intereses incluidos» en 0 y la vista previa** [I, cuenta del escéptico; no se corrió en la app]: la hoja trae «Intereses incluidos» en **0** y dice «Bajan ₡140,000 de Tarjeta BAC. Eso son 17 horas a casa». Con la tasa de 36 % sobre ₡620.000, el interés de un mes es unos ₡18.600; lo que baja la deuda sería unos ₡121.400, entre 14 y 15 horas a ₡8.382 la hora. Es un valor de entrada que sesga hacia arriba. Ya figura en las decisiones pendientes (intereses estimados en «Ya pagué», spec 6e5 D). **Cruce con `cruces.md` 12:** la cuenta del escéptico no cuenta comisiones ni cargos, que los bancos ticos meten en el pago de la tarjeta. Entonces los ₡121.400 son, si acaso, un tope [I, mío al cruzar].
- *A favor:* Wilmer eligió «además de» para no pedir un total que quedara por debajo del mínimo; «Ya pagué» es el hábito diario; y la hoja de pago registra lo que pasó, no ordena.

**F. Las horas de vida como medida.**
- El divisor 173 supone un salario mensual de 40 horas semanales [V repo, spec]. El empleo informal fue 38,2 % en el primer trimestre de 2026 (824.083 personas) y 36,6 % entre mayo y julio (799.000); 25,4 % de los ocupados es independiente [NV: solo resumen del buscador del INEC vía prensa; el original los marcó «V repo; R» sin separar cuál cifra era cuál] — `docs/investigacion/2026-09-28/4-contexto-tico.md`, [Empresas & Management](https://www.revistaeyn.com/empresasymanagement/casi-800000-personas-estan-en-empleo-informal-en-costa-rica-especialmente-mujeres-FJ31927367).
- **Definición del INEC** (misma búsqueda del escéptico) [NV]: el empleo informal incluye independientes **y** dependientes (asalariados sin seguridad social financiada por el patrono, pago en especie o por única vez, ayudantes sin pago). De los informales de mayo–julio: unos 438.000 independientes y unos 348.000 asalariados o auxiliares. Un asalariado sin seguro **sigue con un monto fijo mensual**. Con 799.000 ÷ 0,366 son unos 2,18 millones de ocupados; entonces los **independientes informales son ≈ 20 %** de los ocupados [I, cuenta del escéptico]. *Nota mía:* 438.000 + 348.000 suman 786.000, no 799.000; la diferencia no se explicó [NV].
- ~~El ÷ 173 y «te llega al mes» no describen a entre el 36 y el 38 % de los ocupados.~~ [corregido: fallan para quien tiene ingreso que cambia, algo así como **una quinta o cuarta parte** de los ocupados (los independientes). Y el 85 % de la OCF dice que el ingreso de su hogar es «regular y estable» (sección 2)].
- En los Financial Diaries de EE. UU., el hogar típico tuvo 2,2 meses de ingreso alto y 2,4 de bajo en el año; solo 2 % no tuvo ninguna oscilación [NV: el escéptico halló en otra búsqueda 2,5 y 2,6 y «2 % sin variación»; `ssir.org` bloqueado, no pudo decidir] — [SSIR](https://ssir.org/articles/entry/the_closer_you_look_the_worse_it_seems). No es Costa Rica.
- **No se halló ningún estudio** que muestre que expresar un precio o una deuda en horas de trabajo cambie la conducta [gap]. Lo que hay son calculadoras de blogs. (Sobre el efecto unidad, ver A.)
- La pregunta «¿asalariado o independiente?» sigue sin responder en el spec (D3 14) [V repo] — `docs/HOMECOMING-v7-SPEC.md`.

**G. Decide un solo gusto, en un iPhone.**
- Android pesa entre 58 y 69 % del **tráfico web** [NV, arriba]; las maquetas son de Wilmer, y él usa iPhone. El 95 % de los adultos estadounidenses no tiene la destreza técnica común entre diseñadores de UX [V] — [NN/g](https://www.nngroup.com/articles/computer-skill-levels/). CGAP recomienda probar en el terreno, no en un cuarto cerrado [R] — [CGAP, lecciones](https://www.cgap.org/node/1793). **Con app nativa** la pregunta cambia de «mirar el gusto de Wilmer» a «qué plataformas se construyen».

**H. La simpleza es el secreto, pero hay mucho.**
- 26 logros en 7 grupos, álbum, stickers, ¿Y si…?, escenarios, respaldo cifrado con clave de rescate, pareja [V repo, CLAUDE.md]. Medhi pide minimizar jerarquías de menús, evitar entradas que no sean numéricas y evitar menús que obliguen a hacer scroll [V, recomendaciones 1–8, pág. 5] (`f4-medhi-2009-recomendaciones.jpg`). Las recomendaciones 1 y 5 («provide graphical cues» y «avoid requiring non-numeric text input») respaldan lo que ya hay: dibujos ligados a la tarea y campos numéricos.

### Balance del escéptico: ¿la posición contraria se pasa de la raya?

**Sí, en cuatro puntos. Y en uno no.**

Dónde se pasa:
1. **Trasplanta un hallazgo de tarjetas de EE. UU. a una app que arma un plan.** En Keys y Wang el mínimo es el único número saliente de un estado de cuenta, y es un piso con multa. Homecoming no muestra un estado de cuenta: la persona lo escribe, el mínimo es el piso que «ya está contado» y la pregunta es «cuánto **más**». El anclaje es simétrico, así que una ancla «mínimo + más» puede empujar hacia arriba. [V/I]
2. **Dice «Ya pagué ancla al mínimo»** cuando trae el pago del plan. Es el error de más consecuencia, porque sostiene el camino 1.
3. **El remedio («opciones que se toquen con meses») no tiene respaldo; hay evidencia en sentido contrario.** Navarro-Martinez y otros (JMR 2011): mostrar el mínimo baja los pagos, y la información adicional, como el costo futuro de intereses y el tiempo para pagar, **no reduce los efectos negativos** [NV: resumen del buscador]. Hershfield y Roese (2015): con **dos escenarios** (mínimo y tres años) la gente recomendó pagar **menos**, porque infiere que el escenario sugerido es el apropiado [NV: resumen del buscador]. Si el menú del paso 2 ofrece «+₡20.000», puede volverse el ancla nueva. Hay que probar, no asumir.
4. **Exagera el tamaño de varias cifras:** informalidad como falta de salario fijo (F); «siempre» por «la mayoría de los meses» (E); efecto unidad (A).

Dónde no se pasa (hay que dárselo):
- El texto «poné 0: está bien» más el botón «Nada por ahora» es un camino de un toque hacia lo mínimo. Si hay un lugar donde la app puede estar anclando, es ahí. Es una hipótesis razonable para probar con cinco personas, y el original lo propone así [I].
- «Intereses incluidos» es el concepto más difícil y la OCF mide justo esa dificultad [V sec.].
- Nadie probó ninguna de estas cosas con gente de Costa Rica [V: el original lo admite].

### I. Lo que el original dejó afuera: evidencia a favor de la dirección actual, y un riesgo

*Sección nueva, con los hallazgos de la sección 5 del escéptico.*

1. **El monto de «Ya pagué» y de «Tu próximo pago» es el pago del plan, que ya incluye el extra de la persona.** Según el mecanismo de Keys y Wang (números salientes que la gente toma como sugerencia), es un ancla a **favor** del pago mayor [V código; el mecanismo es [I]].
2. **Kettle, Trudel, Blanchard y Häubl (JCR 2016)** [V, abstract abierto vía RePEc]: pagar concentrado en una sola cuenta «tends to boost motivation… leading them to repay their debts more aggressively», y más si es la cuenta más chica, porque la gente infiere avance de la mayor reducción proporcional en una cuenta. Respalda justo el texto del paso 2 («lo que pongás de más va a una sola deuda a la vez») y la bola de nieve. Un estudio de campo y tres experimentos con tarjetas de crédito. Los escépticos de F1 y F2 lo confirmaron por su cuenta; el de F1 agrega que el mecanismo es el **porcentaje de una sola cuenta**, no el conteo de cuentas cerradas, y que con avalancha el primer cierre puede tardar. El original lo usaba solo para defender las cajitas.
3. **Berg y Zia (JEEA 2017)** [V, abstract vía RePEc]: una novela con un personaje fuerte y mensajes sobre deuda redujo el crédito de tienda y el juego. El original la ponía como evidencia de «reglas del pulgar» (camino 4); **lo que mide es narrativa con un personaje emocional**, lo más cercano que se halló a respaldar al compañero. Se cambió de lugar (ver D y camino 4).
4. **Karlan y otros (NBER 16205), texto completo leído por el escéptico** [V]: los recordatorios con una meta concreta rinden el doble, y **no hubo diferencia fuerte entre mensajes escritos por el banco y por el cliente** (el `.ics` lo escribe la propia persona). Pero el efecto total es chico (+3 % de llegar a la meta, +6 % de lo ahorrado), es de **ahorro**, y en uno de los experimentos los recordatorios sin incentivo financiero no movieron el ahorro de forma significativa.
5. **OCF:** 85 % ve el ingreso de su hogar como regular y estable; 69 % aparta plata para facturas; 61 % tiene un plan para su ingreso [V sec.]. Respalda el supuesto de salario mensual y la existencia del hábito de planear.
6. **Pandelaere y otros, leído al revés:** si «más unidades hacen ver mayores las diferencias», convertir ₡16.220.000 en 1.935 h **achica** la cifra [I].
7. **Medhi y otros (CHI 2009), PDF abierto** [V]: las recomendaciones 1 y 5 respaldan dibujos ligados a la tarea y campos numéricos, que es lo que ya hay. Son personas semianalfabetas y sin banco; Costa Rica ronda el 97 %.
8. **NN/g:** la misma nota pide «place the main point at the very top», una sola columna y lectura de sexto grado. La maqueta nueva de Hoy (una cifra grande, un botón, columna única) va en esa dirección [V; la aplicación es [I]].
9. **Lo que ya existe en la app y el original no registra:** vista previa en vivo en el paso 2 («terminás N meses antes»), `wz2_need` («Con X al mes ya empieza a bajar») y el botón «Usar X». El camino 1 está construido en parte.
10. **Riesgo que el original omitió: Medina (RFS 2021)** [V, abstract vía RePEc]: en una plataforma de finanzas de Brasil, los recordatorios de pago de tarjeta bajaron 14 % las multas por mora, pero **subieron 9 % los cargos por sobregiro**; para quienes ya usaban sobregiro, el neto fue +5 % de cargos. Es un hallazgo en **contra** de lo que ya favorece el informe (camino 3). Hay que decirlo y probarlo.

*Houts, Rey, Peters y Galesic:* el escéptico no los pudo abrir (hosts bloqueados). Quedan en [NV]; el original los tenía en [R]. Se bajó la marca en cada lugar donde aparecen.

### Inferences
- ~~Lo más sólido en contra es E y F, porque tienen evidencia fuerte en datos reales (E) o un dato del propio país (F). Lo más débil es D (mascota).~~ [corregido: E y F eran las dos críticas más fuertes, pero la premisa de E («Ya pagué» ancla al mínimo) era falsa y la inferencia de F (36–38 %) es de una quinta o cuarta parte. **Lo que queda en pie del lado contrario:** (1) el cero fácil del paso 2 («poné 0» y «Nada por ahora»); (2) «Intereses incluidos» en 0 por defecto y sin comisiones en tarjetas; (3) Medina contra los recordatorios. D sigue siendo lo más débil: no hay evidencia ni a favor ni en contra con método, salvo Berg y Zia (narrativa).]
- Lo que sí está a favor de la dirección actual: imágenes ligadas al contenido, lenguaje simple (beneficia a todos), contar historias para enseñar (~~camino 4 y Berg y Zia~~ [corregido: Berg y Zia respalda la narrativa con personaje, no las reglas del pulgar]) y concentrar el pago en la deuda chica (Kettle, ahora [V]).
- Cada crítica que queda en pie se puede probar con cinco personas en una tarde: el mismo texto en horas contra meses (idea posible, no hallazgo); el paso 2 en tres versiones («Nada por ahora» como hoy, «cuánto en total» y con opciones tocables); «Ya pagué» con y sin el monto escrito (el monto escrito es el del plan, no el mínimo).

### Gaps
- No hay estudio hallado sobre horas de trabajo como unidad de precio o deuda, ni sobre mascotas y deuda con revisión de pares.
- No se pudo abrir los textos de Rey 2012, Stewart 2009, Peters 2007, Houts 2006 ni Galesic 2009: el original los tenía en [R] y el escéptico los deja en [NV]. Tampoco Navarro-Martinez 2011 ni Hershfield y Roese 2015 (solo resúmenes de buscador) [NV].
- Ninguna de estas críticas se probó con gente de Costa Rica.
- No se corrió en la app la cuenta de «Intereses incluidos» en 0 [I].

---

## 4. Caminos nuevos (diez), con evidencia, costo en un solo archivo y riesgo

### Takeaway
~~Los caminos de más valor por menos plata son dejar de anclar al mínimo (1), preguntar si el ingreso llega igual cada mes (2) y recordatorios con la meta, el día que te pagan (3); los tres son cambio de textos, una pregunta y un `.ics`.~~ [corregido: con las correcciones, los de más valor por menos plata son **recordatorios con la meta, el día que te pagan (3)** y **«de cada ₡100» (5)**. El 4 es barato pero con evidencia floja. El 1 pasa a ser una **prueba de una tarde**, no una obra. El 2 baja de valor.] El más riesgoso sigue siendo **la passkey como llave del respaldo (10)**, que en nativo se reemplaza por el llavero del sistema. El mapa `f4-mapa-caminos-nuevos.jpg` **queda viejo**: muestra el ranking de antes. Valor, costo y riesgo son criterio del investigador [I].

### El ranking de los 10 caminos: antes y después

**Orden.** El original se contradice: la línea «Orden» de sus inferencias dice «primero lo barato con evidencia (1, 3, 4), después lo que cambia el núcleo (2, 5)…», pero la frase siguiente dice «la 2 va segunda por su valor», y el mapa la pone segunda. Acá van las dos versiones de «antes».

| Puesto | Antes · mapa del original | Antes · línea «Orden» del texto | **Después** |
|---|---|---|---|
| 1 | 1 Salir del mínimo | 1 Salir del mínimo | **3 Recordatorios con la meta** |
| 2 | 2 El mes no es la medida | 3 Recordatorios | **5 «De cada ₡100»** |
| 3 | 3 Recordatorios | 4 Reglas del pulgar | **4 Reglas del pulgar** |
| 4 | 4 Reglas del pulgar | 2 El mes no es la medida | **1 Salir del mínimo (como prueba)** |
| 5 | 5 «De cada ₡100» | 5 «De cada ₡100» | **2 El mes no es la medida** |
| 6 | 6 WhatsApp | 6 | 6 WhatsApp |
| 7 | 7 Escuchar | 7 | 7 Escuchar |
| 8 | 8 Vigilar SINPE 2028 | 8 | 8 Vigilar SINPE 2028 |
| 9 | 9 Solidaristas | 9 | 9 Solidaristas |
| 10 | 10 Passkey | 10 | 10 Llave del sistema (antes passkey) |

**Cada camino: lo que tenía, lo que cambió y por qué.** Las notas de valor, costo y riesgo de «antes» salen de la imagen del mapa (1 a 5; costo y riesgo, más alto = peor) y son [I] del investigador. El escéptico no dio números nuevos, así que «después» va en palabras.

| Camino | Antes: evid. y valor/costo/riesgo | Después: qué cambió | Puesto (mapa → después) y por qué | Si la app es nativa |
|---|---|---|---|---|
| 1 Salir del mínimo | V · 5/1/2 | La premisa de «Ya pagué» era falsa; el remedio («opciones que se toquen») no tiene evidencia y hay dos estudios en contra [NV]. Evidencia: Keys y Wang [V], de otra situación; remedio [I]. El valor baja: pasa de «barato y con evidencia» a **hipótesis con premisa a medias**. Sigue costando una tarde | 1 → **4.** Baja tres lugares. Se hace como prueba con cinco personas esta semana, no como obra: cuesta una tarde y decide si hay problema | No cambia (es texto y una pregunta) |
| 2 El mes no es la medida | R/I · 5/4/4 | El argumento de la informalidad es más chico: una quinta o cuarta parte, no 36–38 %; y el 85 % ve su ingreso regular. El valor baja. El primer escalón sigue siendo una pregunta | 2 → **5.** Baja tres lugares por el valor; el primer escalón barato lo mantiene antes de los caminos sociales | No cambia |
| 3 Recordatorios con la meta | V · 4/2/3 | Evidencia sólida, pero de **ahorro**, no de pago de deudas; efecto chico (+3 % y +6 %). **Riesgo sube** por Medina (+9 % de cargos por sobregiro). Costo baja en nativo | 3 → **1.** Sube dos lugares: evidencia con texto completo leído, costo bajo y, en nativo, sin servidor | **Cambia.** Los avisos locales con botones no necesitan servidor ni push; el costo «alto con push» desaparece. Quedan el texto en la pantalla de bloqueo y Medina |
| 4 Reglas del pulgar | R · 4/1/2 | La evidencia más floja de las tres primeras: Drexler [R], Kaiser [V] general. Berg y Zia sale de aquí (es narrativa) | 4 → **3.** Sube un lugar: el 1 y el 2 bajan, aunque el 5 pasa por delante. Nada nuevo lo mejora; con la línea «Orden» del texto queda tercero igual | No cambia |
| 5 «De cada ₡100» | R/I · 4/3/3 | Sin cambios en evidencia ni costo. Ninguna corrección lo toca. Sigue siendo [R]/[I] | 5 → **2.** El escéptico lo pone entre los dos primeros por «evidencia y costo». **No queda claro por qué antes del 4:** su evidencia es [R] y su costo, 3/5, es peor que el del 4. Lo que lo ayuda es que ninguna crítica lo toca y que responde a lo que sí quedó de «nueve cifras»: «3 %» y «2,2 meses» sin referencia [I, mío]. Es el paso menos firme del reordenamiento | No cambia (se dibuja con vistas nativas en vez de CSS) |
| 6 Contar con WhatsApp | R/I · 3/1/3 | La cifra de WhatsApp baja a [NV] (base y año sin cerrar) | 6 → **6.** Sin cambio | Cambia poco: la hoja de compartir sigue; recibir «Compartir» (hoy `share_target`, que iPhone no tiene) sí aparece |
| 7 Escuchar y números en palabras | V/I · 2/1/1 | Sin cambios | 7 → **7.** Sin cambio | No cambia |
| 8 Vigilar SINPE 2028 / banca abierta | V sec. · 3/1/1 | Sin cambios (La Nación reverificada) | 8 → **8.** Sin cambio | **Cambia el contexto:** ver el camino 8 |
| 9 Solidaristas y cooperativas | R · 3/1/3 | Sin cambios | 9 → **9.** Sin cambio | **Cambia la puerta:** tienda y entidad legal; ver el camino 9 |
| 10 Passkey, ahora llave del sistema | V a medias · 3/4/5 | Sin cambios en el riesgo de perder datos | 10 → **10.** El escéptico lo da por bien al final | **Cambia:** ver el camino 10 |

### Cited Findings

**1. Salir del mínimo.** *Problema:* ~~el plan y la hoja de pago centran la cuota~~ [corregido: la hoja «Ya pagué» trae el pago que el plan asigna a esa deuda (que ya incluye el extra de la persona). Lo que puede anclar al cero o al total de cuotas es el paso 2, con «poné 0: está bien para empezar» y «Nada por ahora»]. *Evidencia:* Keys y Wang [V] y Stewart [NV] (sección 3-E, con sus matices); los avisos informativos casi no mueven a nadie (<1 % de las cuentas) [V, Keys y Wang]. ~~Conviene **mostrar opciones que se toquen** («+₡0: 53 meses · +₡20.000: N meses»), no más disclaimers [I]~~ [corregido: eso es una **hipótesis sin evidencia a favor**. La app ya muestra «terminás unos N meses antes» al escribir un monto, y la evidencia disponible dice que mostrar tiempos no corrige el ancla (Navarro-Martinez y otros, 2011) y que un menú de escenarios puede **bajar** lo que la gente paga (Hershfield y Roese, 2015), los dos [NV]. Hay que probar, no asumir]. *Costo en un solo archivo:* muy bajo; es texto y valores de entrada; no toca `simulate` ni `mathcheck` [I]. *Riesgo:* si se pide un total, alguien escribe menos que el mínimo (por eso existe «además de»); más presión puede dar culpa; un menú con «+₡20.000» puede volverse el ancla nueva. *Primer paso:* probar con cinco personas tres versiones del paso 2 (esta semana, antes de tocar nada). *Imágenes:* `f4-hc-paso2-minimo-ancla.jpg` (tomada después de tocar «Nada por ahora»), `f4-hc-ya-pague-prellenado.jpg` (v7.57; ₡140.000 es el pago del plan).

**2. El mes no es la medida de todos (ingreso y deudas).** *Problema:* ÷ 173, «te llega al mes» y «pago mínimo al mes» suponen ingreso fijo y deuda mensual. *Evidencia:* ~~informalidad 36,6–38,2 %~~ [corregido: informalidad 36,6–38,2 % [NV], pero el INEC incluye asalariados sin seguro del patrono; los independientes informales serían ≈ 20 % de los ocupados [I]; y el 85 % de la OCF ve su ingreso regular y estable [V sec.]]; Financial Diaries [NV, cifras sin cerrar]; gota a gota con pagos «de forma diaria, semanal o quincenal» e intereses que se cuentan «por semana» (La Nación, 11 ago 2026, vía `palabras-ticas.md` [V repo]); OIJ: 2.930 denuncias en 2025 y 2.050 en lo que va de 2026 [R] — [Semanario Universidad](https://semanariouniversidad.com/pais/oij-registra-mas-de-2-000-casos-vinculados-a-prestamos-gota-a-gota-en-lo-que-va-de-2026/); OCF: 7,4 % lo ha tomado [V repo, `palabras-ticas.md`]. *Costo:* medio-alto si toca el motor (regla 10, `mathcheck`); **bajo** el primer escalón: una pregunta «¿Te llega igual cada mes?» y, si no, sugerir usar el mes más flojo [I]. *Riesgo:* más complejidad, contra la simpleza; datos de préstamos peligrosos en un teléfono compartido (ocultar montos ayuda). *Primer paso:* responder la pregunta D3 14 del spec. *Valor:* baja (el 5/5 se apoyaba en el 36–38 %).

**3. Recordatorios con la meta, el día que te pagan.** *Problema:* abrir la app solo cuando uno se acuerda; quien tiene deuda abre menos. *Evidencia:* en tres experimentos con bancos de Filipinas, Perú y Bolivia, los recordatorios a clientes nuevos de cuentas de ahorro rindieron el doble cuando destacaban un gasto o una meta concreta, sin diferencia fuerte entre mensajes escritos por el banco y por el cliente [V, texto completo leído por el escéptico] — [Karlan y otros, NBER 16205](https://www.nber.org/papers/w16205). **Pero** el efecto total es chico (+3 % de llegar a la meta y +6 % de lo ahorrado), es de **ahorro** y no de pago de deudas, y en uno de los experimentos los recordatorios sin incentivo no movieron el ahorro de forma significativa. Los mensajes que mencionaban la meta y un incentivo rindieron más, y el marco de ganancia o pérdida no cambió nada [R, resumen del buscador del mismo paper]. El ingreso lleva a abrir la cuenta y la deuda baja la atención [V, Olafsson y Pagel; ver el matiz en 3-A]. **Riesgo que el original no tenía (Medina, RFS 2021)** [V, abstract]: en una plataforma de finanzas de Brasil, los recordatorios de pago de tarjeta bajaron 14 % las multas por mora pero **subieron 9 % los cargos por sobregiro** (+5 % neto para quienes ya usaban sobregiro). *Viabilidad hoy, en la PWA:* `.ics` ya existe; se afinan dos alarmas y un título con la meta («Tarjeta BAC: 17 horas a casa», sin monto) [I]. Push web en iPhone solo con la app instalada [V, WebKit] y con servidor; sin botones de acción en iPhone [V]. El servidor ya existe; faltaría otra función, claves VAPID y el manejador en el service worker [V escéptico F3; `cruces.md` 13]. *Viabilidad si es nativa* [F7, sin escéptico todavía]: avisos locales sin servidor, con hasta 4 botones en iOS y 3 en Android, sin datos sensibles en el aviso («Tarjeta BAC: 3 días», sin montos); contras de F7: tope de 64 pendientes en iPhone, Android apaga alarmas al reiniciar y limita las exactas. **Un botón «Ya pagué» en el aviso sería un solo toque**, y hoy anotar son dos con Deshacer [I, mío al cruzar con F7: el «registro falso con un toque» que F7 lista como contra]. *Riesgo:* el texto en la pantalla de bloqueo lo ve cualquiera; fatiga de permisos; Medina. *Costo:* bajo con `.ics`; ~~alto con push~~ [corregido: alto con push web; en nativo, bajo con avisos locales]. *Imagen:* `f4-webkit-declarative-push-notificacion.jpg` (vale para la PWA).

**4. Reglas del pulgar en vez de explicaciones.** *Problema:* explicar el interés con párrafos a gente que falla en interés (OCF). *Evidencia:* en República Dominicana, enseñar reglas simples a 1.193 clientes de una microfinanciera mejoró prácticas, registros e ingresos, y en quien tenía menos destrezas pesó más que la contabilidad estándar [R] — [Drexler, Fischer y Schoar, AEJ Applied 2014](https://researchonline.lse.ac.uk/id/eprint/33502); en 76 experimentos aleatorios, la educación financiera mejora el conocimiento y las conductas [V] — [Kaiser y otros, NBER 27057](https://www.nber.org/papers/w27057). ~~Y una novela de televisión sudafricana con una trama de deuda por compras a plazos redujo el crédito de tienda y el juego [V] (Berg y Zia)~~ [corregido: Berg y Zia mide narrativa con un personaje emocional, no reglas del pulgar; se movió al compañero (3-D e I)]. Es la evidencia más floja de las tres primeras. *Costo:* bajo (textos ES/EN en paridad, regla 7); cada regla debe salir del motor. *Riesgo:* simplificar de más; ya existe la «regla de 40 horas». *Uso de arte:* una escena corta por regla, con los personajes que ya existen (regla 8: lo dibuja el modelo de imagen); pasa por las salvedades de `cruces.md` 8 y 9 (tamaño del hueco decidido antes; prompts nuevos en español sin prueba).

**5. «De cada ₡100» para intereses y avance.** *Problema:* «Intereses incluidos» y «3 %» son abstractos. *Evidencia:* las matrices de íconos con frecuencias naturales ayudan a quien tiene poca numeracia [NV, antes R: el escéptico no pudo abrir el texto] — [Galesic, Garcia-Retamero y Gigerenzer 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2775772); referencia y evaluabilidad (3-A, Hsee [NV]). El escéptico confirma que «3 %» y «2,2 meses» no traen referencia en la maqueta. *Costo:* bajo-medio: una cuadrícula de 100 celdas en CSS (es un gráfico, no una ilustración) y un número derivado de `simulate` con prueba aparte [I]. *Riesgo:* redondeo; que sea un número más en una pantalla ya llena (debe reemplazar, no sumar).

**6. Contar con WhatsApp.** *Problema:* la pareja o la familia no abre una app más; ya hay un código de 10 caracteres para conectar. *Evidencia:* WhatsApp 98 % de las personas con teléfono, sin brecha por escolaridad [NV]; compartir hacia afuera funciona en iPhone desde 12.2 y en Chrome Android desde 61, con archivos desde iOS 14 [V, datos de MDN]. *Viabilidad:* tarjeta generada en el teléfono («17 horas a casa este mes», sin montos ni nombres) y el código del respaldo por la hoja de compartir [I]. *Riesgo:* exposición y vergüenza; coerción de prestamistas; no se halló estudio sobre rendición de cuentas social en deuda [gap]. *Costo:* bajo. *Nativa:* cambia poco; la hoja de compartir sigue, y recibir «Compartir» (que iPhone no tiene en PWA) sí aparece.

**7. Escuchar y números en palabras.** *Evidencia:* con voz o multimedia, en India, se completó 72 % y 100 % de las tareas; con texto, 0 % [V, Medhi 2009]; CGAP: el audio falla en lugares ruidosos y exige el idioma y dialecto del usuario [V, CGAP lecciones]; `speechSynthesis` en los dos sistemas [V]; sin voz tica [R]. «Monto en palabras» bajo el campo (₡140.000 = «ciento cuarenta mil colones») sale en sistemas de diseño para evitar ceros de más, pero **no se halló estudio** que lo mida [NV]. *Costo:* bajo. *Riesgo:* bajo; beneficio probablemente chico donde se lee bien [I]. VoiceOver ya cubre parte. *Nativa:* no cambia.

**8. Vigilar SINPE 2028 y la banca abierta (no construir).** *Evidencia:* QR en SINPE en 2028, sin promesa [V sec., reverificado]; banca abierta solo en evaluación [R]. *Qué hacer hoy:* nada, salvo que el modelo de datos ya acepte «lo anotó la persona» y, más adelante, «lo confirmó el banco» (la investigación A y B de la carpeta de finerd propone «Por confirmar»). *Riesgo:* ninguno. *Nativa:* **cambia el contexto.** El escéptico escribió «en Android nativo podría leerse el aviso del banco; en iPhone no». **F8, que vino después, lo matiza para iPhone:** el disparador «Transacción» de Atajos puede llamar a un App Intent propio con comercio y monto, sin servidor y sin abrir la app, pero solo ve pagos tocando con una tarjeta de Wallet, no ve SINPE Móvil, y que los bancos ticos le manden comercio y monto a Wallet **no está probado**; en Android, el acceso a notificaciones con un solo permiso [F8, sin escéptico todavía]. Entre las dos, vale F8 (más específico y posterior). Es el tema «pagos solos» de la investigación anterior; este frente no lo toca.

**9. Llegar por solidaristas y cooperativas.** *Problema:* es distribución, no interfaz. *Evidencia:* unas 1.400 asociaciones y más de 350.000 afiliados [V sec.] — [Delfino](https://delfino.cr/2024/10/primer-congreso-internacional-solidarista-busca-plantear-reformas-al-sector-para-su-modernizacion); 1.382 y 401.429 en cifras más recientes [R] — [Summa](https://revistasumma.com/costa-rica-primer-congreso-internacional-solidarista-analizara-reformas-al-sector); prestan por planilla [V repo]. *Costo de código:* cero. *Riesgo:* en la beta no se cobra y «no se cobra nada antes del abogado» [V repo, CLAUDE.md]; que se perciba que el patrono ve los datos (no los ve; hay que decirlo). *Nativa:* **cambia la puerta.** Las cooperativas y solidaristas tendrían que mandar a una tienda, y las guías 3.2.1(viii) y 5.1.1(ix) de la App Store (apps de «money management» de la institución financiera y de una entidad legal) son [R] hasta que el escéptico de F7 entregue (`cruces.md` 15). Si aplican a una app que no mueve plata, no se sabe [NV]; F7 no halló un planificador local rechazado por eso [F7, V*]. Pregunta para el abogado.

**10. Passkey como llave del respaldo (y candado con huella o Face ID).** *Problema:* la clave de rescate es una carga para gente sin hábito. *Evidencia:* PRF en Safari 18.0 [V]; conflicto con MDN y con el foro de Apple (sección 1). *Viabilidad:* sirve como **segunda llave** sobre la misma clave de datos, sin quitar la clave de rescate [I]; el candado de pantalla con WebAuthn es solo una barrera de interfaz, no de seguridad, porque corre en el mismo teléfono [I]. *Riesgo alto:* perder datos, iPhone a Android, cambia el cifrado (spec 6j, reglas 1 y 10). *Costo:* medio-alto. Último de la lista. *Nativa:* **cambia.** El llavero del sistema y la huella son lo normal; el candado deja de ser «solo una barrera de interfaz» [I, escéptico] y el conflicto de PRF en Safari deja de importar. El riesgo de perder datos no desaparece. [F7, sin escéptico todavía] propone reemplazar este camino por llavero y Secure Enclave, Keystore, Face ID y huella, con iCloud Backup y Auto Backup (restauran la app en un teléfono nuevo **del mismo sistema**). Contra, según F7: no cruza iPhone y Android ni sirve para «pareja»; la clave de rescate del spec 6j sigue haciendo falta para el servidor; toca el cifrado (reglas 1 y 10); el Secure Enclave no importa llaves.

*Menores:* un «tic» háptico al anotar un pago en iPhone con el interruptor `switch` de iOS 18 [V]; en Android, `navigator.vibrate` [V]. Sin evidencia de efecto [NV]. Que el `switch` vibre al activarlo por código no está dicho [NV]. En nativo se reemplaza por la API háptica del sistema [I].

### Inferences
- ~~**Orden:** primero lo barato con evidencia (1, 3, 4), después lo que cambia el núcleo (2, 5), después lo social o de arte (6, 7), después vigilancia y distribución (8, 9) y al final el riesgo (10). La 2 va segunda por su valor, aunque su costo total es alto: el primer escalón es una pregunta.~~ [corregido: el orden nuevo está en la tabla de arriba: **3, 5, 4, 1 (prueba), 2, 6, 7, 8, 9, 10**. La línea original también se contradecía sobre el lugar del 2.]
- 1, 4 y 5 coinciden en un principio: **menos explicación, más regla y más referencia**; no «menos texto». *Matiz:* el 1 ya no es ejemplo con evidencia (su remedio es hipótesis) y el 4 es el de evidencia más floja; el principio queda sostenido sobre todo por el 5 y por NN/g.
- 3 y 8 comparten otro: Homecoming gana si se abre **dos veces al mes** (el día que te pagan, y el día que pagás), no a diario [I].
- El 3 y el 10 son los que más cambian con la app nativa; el 6, el 8 y el 9 cambian en el contexto o en la puerta; el 1, el 2, el 4, el 5 y el 7 no.

### Gaps
- No hay estudio hallado de efecto de los recordatorios por calendario frente a push.
- No se sabe cuántas personas de la beta aceptarían push o avisos; hay que preguntarlo.
- Los ratings de valor, costo y riesgo son del investigador; las horas de cada camino no se estimaron. El escéptico no puso números nuevos, y el orden de «después» es su criterio [I].
- Nadie probó con gente de Costa Rica el efecto de un menú de escenarios en el paso 2.
- El escéptico no investigó lo nativo a fondo; lo hacen F7 y F8, todavía sin escéptico.

---

## Registro de lo que cambió (los 17 hallazgos que revisó el escéptico)

| # | Afirmación del original | Veredicto del escéptico | Dónde quedó |
|---|---|---|---|
| 1 | Capacidades de PWA en iPhone y Android | Se sostiene (matices menores) | Sección 1: Samsung en sincronización periódica, Firefox 152, bandera de contacto; tabla corregida |
| 2 | Push en app instalada, push declarativo, iOS 26 | Se sostiene con matices | Sección 1: matices (a) y (b); iOS 26 solo cambia cómo se abre |
| 3 | `switch` con toque físico | Se sostiene con matiz de versión | Sección 1: 17.4 el elemento, 18.0 el toque; por código [NV] |
| 4 | WhatsApp 98 % | Se sostiene con matices; base sin comprobar | Sección 2: «personas con teléfono», [NV], año sin cerrar |
| 5 | SINPE Móvil nuevo en 2028 | Se sostiene | Sección 2: sin cambio; se saca o marca el «~80 %» de la imagen |
| 6 | Android 58–69 % | Se sostiene con matices | Sección 2: «tráfico web, no personas»; sin el 92,5 % |
| 7 | OCF 2023 | Se sostiene (falta un dato en contra) | Sección 2: 24 % corregido; se suma el 85 %, 69 % y 61 %; 36/29 [NV] |
| 8 | Keys y Wang | Se sostiene con matices | 3-E: «la mayoría de los meses», cuentas, 9–20 %, simétrico |
| 9 | Stewart 2009, 70 % menos | Se sostiene con matices | 3-E: experimento de 413 personas, [NV] |
| 10 | Informalidad 36–38 % | Cifras bien; la inferencia no se sostiene | 3-F y camino 2: una quinta o cuarta parte |
| 11 | Efecto unidad contra las horas | El efecto es real; la aplicación no | 3-A: idea para probar; quizá va al revés |
| 12 | Efecto avestruz | Se sostiene con matiz | 3-A: Meniga, correlación, qué número va primero |
| 13 | NN/g y las 56 frases que rotan | La cita es exacta; la aplicación es exagerada | 3-C: la frase cambia por fecha; solo los carretes |
| 14 | Ranking de los 10 caminos | Se sostiene a medias | Sección 4: ranking rehecho |
| 15 | Paso 2: total de cuotas y «0» de entrada | Verdadero a medias | 3-E: el campo no arranca en 0; «poné 0» y «Nada por ahora» |
| 16 | «Ya pagué» viene con la cuota | El monto sí; que sea la cuota o el mínimo, falso | 3-E y camino 1 |
| 17 | Nueve cifras en la primera pantalla | Conteo bien; «primera pantalla» falso | 3-A |

---

## Apoyo: hosts bloqueados, evaluación de fuentes, imágenes y cómo llegué aquí

### Hosts bloqueados
Ni el investigador ni el escéptico rodearon ningún bloqueo. Para habilitar: Network access → Allowed domains.

**Total: 50 dominios.** 36 los halló el investigador y 14 los sumó el escéptico. Siete de los 36 el escéptico también los halló bloqueados (se marcan «investigador y escéptico»).

| Host | Qué se iba a verificar | Quién |
|---|---|---|
| `gs.statcounter.com` | Cuota Android/iOS, marcas y **tamaños de pantalla** en Costa Rica; la cuota 64,02 / 35,97 en la página original (hoy solo [R]/[NV]) | investigador y escéptico (curl: sin respuesta) |
| `www.oecd.org` | Ficha PISA 2022 de Costa Rica (competencia financiera) | investigador y escéptico (curl: sin respuesta) |
| `www.oecd-ilibrary.org` | Lo mismo: ficha PISA 2022 | investigador |
| `inec.cr` (403) | ENAHO: celular, teléfono inteligente, edad, escolaridad | investigador |
| `www.sutel.go.cr` | Informe anual de SUTEL | investigador |
| `cicom.ucr.ac.cr` | Informe de apps de la UCR; base de la cifra de WhatsApp (adultos o personas con teléfono), muestra, método, edición (2024 o 2025) y desglose por escolaridad | investigador y escéptico (WebFetch: EGRESS_BLOCKED) |
| `mobiletime.la` | Encuesta MICITT | investigador |
| `telecomlead.com` | Datos de Omdia (envíos de teléfonos) | investigador |
| `crhoy.com` | WhatsApp y SINPE 2025, notas de prensa citadas como [R] | investigador y escéptico (WebFetch: EGRESS_BLOCKED) |
| `observador.cr` | OCF «36 % conocimiento adecuado / 29 % exceso de confianza» | investigador y escéptico (WebFetch: EGRESS_BLOCKED) |
| `diarioextra.com` | Notas de prensa citadas como [R] (el original no dice cuál) | investigador |
| `semanariouniversidad.com` | OIJ: denuncias de gota a gota | investigador |
| `revistaeyn.com` | Informalidad (INEC vía prensa) | investigador |
| `datareportal.com` | WhatsApp, velocidad móvil y redes en Costa Rica | investigador |
| `www.speedtest.net` | Velocidad móvil mediana (para pesar los 5,3 MB) | investigador |
| `blogs.worldbank.org`, `povertyactionlab.org`, `dspace.mit.edu`, `researchonline.lse.ac.uk` | Berg y Zia (blog); Drexler, Fischer y Schoar (PDF). El original no separa cuál host era para cuál | investigador |
| `pmc.ncbi.nlm.nih.gov`, `eutils.ncbi.nlm.nih.gov`, `api.crossref.org`, `api.openalex.org`, `www.ebi.ac.uk` | Resúmenes de Galesic 2009, Houts 2006 y otros | investigador |
| `repository.tilburguniversity.edu`, `www.decisionresearch.org`, `warwick.ac.uk`, `bps.org.uk`, `home.uchicago.edu` | Efecto unidad, Peters, Stewart 2009, Atlas y Bartels 2018 (precios periódicos) | investigador |
| `wrap.warwick.ac.uk` | El resumen original de Stewart (2009) y su metodología | investigador y escéptico (curl: sin respuesta) |
| `ssir.org` | Financial Diaries: el original dice 2,2 y 2,4 meses; una búsqueda trae 2,5 y 2,6 y «2 % sin variación»; sin poder decidir | investigador y escéptico (curl: sin respuesta) |
| `calmtech.com`, `firt.dev`, `open-web-advocacy.org`, `chromium.googlesource.com`, `www.centerforfinancialinclusion.org` | Principios de tecnología calmada de Case; notas de compatibilidad de PWA de Firtman; requisito de Play Services de WebAPK; IA generativa e inclusión | investigador |
| `www.kellogg.northwestern.edu`, `repository.essex.ac.uk` (proxy: 403) | Hershfield y Roese (2015) y Navarro-Martinez y otros (2011): el abstract original, no el resumen del buscador | escéptico |
| `www.netspar.nl` (proxy: 403) | Kettle y otros: el original lo citó acá; el escéptico lo abrió en RePEc | escéptico |
| `journals.sagepub.com`, `papers.ssrn.com`, `academic.oup.com` (403 o Cloudflare) | Texto de Stewart, de Hershfield y Roese, y de Kettle | escéptico |
| `pubmed.ncbi.nlm.nih.gov` (200, pero pide JavaScript y cookies) | Houts 2006 y Stewart 2009 por PMID. No se intentó pasar la verificación | escéptico |
| `api.semanticscholar.org`, `europepmc.org`, `doi.org`, `openalex.org`, `core.ac.uk`, `www.researchgate.net`, `arxiv.org` (sin respuesta) | Resúmenes alternativos de los mismos estudios. `openalex.org` es el mismo servicio que `api.openalex.org`, con otro nombre de host | escéptico |

### Evaluación de fuentes
- **WebKit y MDN browser-compat-data:** primarias para capacidades; sesgo: documentan lo que Apple y la comunidad declaran, no lo que hace un iPhone real. El foro de Apple es un reporte de desarrolladores con respuesta de un ingeniero, de abril de 2025. **El escéptico reverificó** los datos de MDN 8.1.4 con un script y las entradas de WebKit 13878, 16535, 17333, 15695 y 15865: se sostienen.
- **Keys y Wang, Karlan y otros, Olafsson y Pagel, Kaiser y otros:** papers del NBER. El escéptico leyó **el texto completo** de Keys y Wang y de Karlan, y el abstract de Olafsson y Pagel. Datos de EE. UU. (Keys), tres bancos de Filipinas, Perú y Bolivia (Karlan), datos de una plataforma de Islandia (Olafsson), 33 países (Kaiser). Karlan y Kaiser incluyen autores que defienden la educación financiera; Kaiser puede inflar efectos (meta-análisis; el resumen dice «tres veces» los previos).
- **Kettle, Berg y Zia, Pandelaere, Medina:** abstracts abiertos vía RePEc por el escéptico [V]. Kettle: un estudio de campo y tres experimentos con tarjetas. Medina: una plataforma de finanzas de Brasil.
- **Stewart, Hershfield y Roese, Navarro-Martinez:** solo resúmenes del buscador [NV]; las páginas originales están bloqueadas.
- **Drexler y otros:** un solo país y microempresarios; resumen vía buscador. Berg y Zia: televisión en Sudáfrica; conocimiento y conducta autodeclarada; narrativa, no reglas.
- **NN/g:** consultora; el artículo sobre lectores de baja alfabetización es de 2005 (13 mar) y de EE. UU., sobre páginas web; los datos de habilidad digital son de la OCDE (2016) y no se sabe si incluyen a Costa Rica. Otro escéptico (F1) nota que NN/g 2023 sobre imágenes decorativas es opinión de la consultora, no un estudio; no se usa acá.
- **Medhi y CGAP:** investigación en India y Pakistán con personas que no leen; mucho más extrema que la de Costa Rica; 2009 y 2014, es decir, viejas. El PDF de Medhi lo abrió el escéptico.
- **Prensa costarricense (Delfino, La Nación, CRHoy, El Observador):** reportan estudios de OCF, INEC, OIJ, BCCR; resúmenes, no los informes. Delfino y La Nación abrieron (el escéptico los reverificó); los otros solo por buscador.
- **StatCounter, Start.io, Telecom Lead:** miden cosas distintas (páginas vistas, audiencia de anuncios, envíos); no son comparables. «Apple 42,12 % por marca» e «iOS 35,97 % por sistema» no están medidos igual.
- **Límites del escéptico:** no comprobó que las capturas del original salgan del mismo código que él corrió (`maq-I` y `maq-v757`); su cuenta de «Intereses incluidos» en 0 no se corrió en la app; su «independientes informales ≈ 20 %» mezcla dos fuentes de prensa y es una división suya.

### Imágenes (en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`, todas JPG ≤ 400 KB)

La última columna es nueva: dice cómo quedó cada imagen después de las correcciones.

| archivo | qué muestra | URL de origen | fecha | estado tras el escéptico |
|---|---|---|---|---|
| `imagenes/f4-webkit-web-push-ios.jpg` | aviso de push de una web app en la pantalla de bloqueo de un iPhone | https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/ | 7 oct 2026 (post de feb 2023) | vigente; solo vale para la PWA |
| `imagenes/f4-webkit-declarative-push-notificacion.jpg` | notificación de un push declarativo | https://webkit.org/blog/16535/meet-declarative-web-push/ | 7 oct 2026 (post de 2025) | vigente; solo vale para la PWA |
| `imagenes/f4-webkit-declarative-push-seguro.jpg` | esquema de por qué el push declarativo es más privado | https://webkit.org/blog/16535/meet-declarative-web-push/ | 7 oct 2026 (post de 2025) | vigente; solo vale para la PWA |
| `imagenes/f4-webkit-ios26-agregar-pantalla-inicio.jpg` | «Add to Home Screen» con «Open as Web App» activado por defecto (iOS 26) | https://webkit.org/blog/17333/webkit-features-in-safari-26-0/ | 7 oct 2026 (post de 2025) | vigente; la persona puede apagar «Open as Web App» |
| `imagenes/f4-medhi-2009-recomendaciones.jpg` | página 5 del artículo con las 8 recomendaciones de diseño para usuarios que no leen | https://microsoft.com/en-us/research/wp-content/uploads/2016/02/medhi_chi2009.pdf | 7 oct 2026 (CHI 2009) | vigente |
| `imagenes/f4-hc-ya-pague-prellenado.jpg` | hoja «Ya pagué» v7.57 con 140000 escrito y «Intereses incluidos» | `docs/investigacion/2026-10-05/finerd/imagenes/j-ya-pague-390-dia.jpg` (maqueta de Homecoming) | 5–7 oct 2026 | **leer con cuidado:** el 140000 es el pago del plan, no el mínimo; es la v7.57 |
| `imagenes/f4-hc-paso2-minimo-ancla.jpg` | Armá tu plan, paso 2: «₡435.500 al mes» y «¿Cuánto más podés pagar…?» | `.../imagenes/l-plan-1.jpg` (maqueta de Homecoming) | 7 oct 2026 | **leer con cuidado:** está sacada después de tocar «Nada por ahora»; el «0» y los «53 meses» no son el estado inicial |
| `imagenes/f4-hc-hoy-cajitas-numeros.jpg` | Hoy con el lenguaje nuevo: las cuatro cajitas y la fila «¿Te cayó plata extra?» | `.../imagenes/i-hoy-390-dia.jpg` (maqueta de Homecoming) | 7 oct 2026 | **leer con cuidado:** las nueve cifras son de la página entera; a 390 × 844 se ven seis |
| `imagenes/f4-pwa-capacidades-ios-android.jpg` | tabla propia de lo que puede una PWA en iPhone y Android | https://cdn.jsdelivr.net/npm/@mdn/browser-compat-data/data.json (v8.1.4) y blog de WebKit | 7 oct 2026 | **vieja en parte:** faltan Samsung en atajos, compartir y sincronización periódica; contacto con bandera en iOS 14.5; y casi toda queda vieja si la app es nativa. Ver la tabla corregida en la sección 1 |
| `imagenes/f4-contexto-tico-cifras.jpg` | nueve cifras de Costa Rica con su marca de evidencia | fuentes del informe; elaboración propia | 7 oct 2026 | **corregir:** WhatsApp dice «adultos» (es «personas con teléfono») y debe ir [NV]; «24 % no llega a fin de mes» debe decir que «siempre fue un problema» que el ingreso alcanzara; el «~80 %» de SINPE es dudoso; 36,6–38,2 % no es «sin salario fijo»; 64/36 debe decir «tráfico web» y [NV] |
| `imagenes/f4-mapa-caminos-nuevos.jpg` | diez caminos con evidencia, valor, costo y riesgo | elaboración propia | 7 oct 2026 | **vieja:** muestra el ranking de antes; hay que rehacerla con el orden nuevo |

### Cómo llegué aquí
*Del investigador (se conserva):* Supuse que lo útil era contradecir con evidencia, no repetir lo ya hecho (finerd, vanguardia, contexto tico, que leí y cito). Pesé más lo abierto y primario que el resumen del buscador, y por eso muchas cifras quedan en [R] y varios sitios (StatCounter, OCDE, INEC) no pude abrirlos. Dudo de tres cosas: el efecto del anclaje en Homecoming (la evidencia es de tarjetas de EE. UU.), la frescura de los datos de Apple sobre PRF (abril de 2025) y mis puntajes de valor, costo y riesgo. Mis sesgos: me inclino por lo barato y medible, leo mejor en inglés, y puse más peso en estudios de países pobres que a lo mejor no aplican a Costa Rica.

*Del escéptico (resumen):* corrió la app antes de opinar; los supuestos que no comprobó son que las capturas del original salgan del mismo código y que sus cuentas de intereses e informalidad (hechas por él) estén bien. Buscaba refutar, así que pudo ser duro con matices; los marcó como matices, no como errores. Comparó con una sola versión previa (v7.57).

*De esta versión final:*
- **Qué supuse.** Que el escéptico leyó bien lo que cita (no abrí fuentes nuevas) y que la imagen del mapa es el «antes» del ranking. Leí fragmentos de las notas de F7 y F8 y de los escépticos de F1, F2, F3 y F6 para cruzar; no los reviso.
- **Qué pesé más.** Lo que el escéptico verificó contra el código o una fuente abierta, sobre lo que el original dedujo de resúmenes. Donde él puso [NV] sobre algo que el original tenía en [R], bajé la marca.
- **Dónde dudo.** (1) El ranking «después»: es el orden del escéptico con ajustes míos mínimos, y el segundo lugar del 5 no tiene razón completa en su texto. (2) «16 de 17 corregidos»: el conteo es mío. (3) 786.000 contra 799.000 informales: sin explicar. (4) Entre el escéptico y F8 sobre iPhone, di preferencia a F8 por ser posterior y más específico, pero F8 no tiene escéptico. (5) El «un botón en el aviso es un toque» es mío, cruzando al escéptico con F7.
- **Sesgos.** Tendí a confiar en el escéptico por ser posterior y más verificado, y no lo cuestioné donde tampoco abrí la fuente. Aplicar tantas correcciones puede hacer parecer que el original «estaba mal»: en lo de plataformas y datos de MDN, estaba bien.

---

## Preguntas para Wilmer

1. **¿Hacemos una prueba de una tarde con cinco personas antes de tocar el paso 2?**
   - *Recomendación:* sí. Que incluya: el paso 2 en tres versiones («Nada por ahora» como hoy, «cuánto en total» y opciones tocables); horas contra meses; «Ya pagué» con el monto del plan y con el campo vacío; y si aceptarían avisos.
   - *Porqué:* lo que queda en pie es una hipótesis (el cero fácil), y lo único que hay sobre el remedio apunta en contra [NV]. Cuesta una tarde.
2. **¿«Ya pagué» sigue abriendo con el pago del plan?**
   - *Recomendación:* sí, hasta la prueba.
   - *Porqué:* trae lo de más que elegiste, y el ancla funciona en las dos direcciones: un número alto sube lo que se paga [V código; el mecanismo es I].
3. **¿Decidimos ya lo de los «intereses estimados» y las comisiones en «Ya pagué»?** (Ya estaba pendiente: spec 6e5 D.)
   - *Recomendación:* sí. Estimar el interés cuando queda en 0 y preguntar «Comisiones y cargos» también en las tarjetas.
   - *Porqué:* con 0, la vista previa dice 17 horas cuando bajarían unas 14 o 15 [I, cuenta con la demo], y los bancos ticos meten comisiones y cargos en el pago (`cruces.md` 12). Toca la matemática: pasa por `mathcheck` primero (regla 10).
4. **¿Preguntamos «¿Te llega igual cada mes?» y respondemos la D3 14 del spec («asalariado o independiente»)?**
   - *Recomendación:* sí la pregunta, no el motor.
   - *Porqué:* los independientes informales serían una quinta parte de los ocupados [I], y el 85 % ve su ingreso regular. La pregunta es barata; el motor es caro.
5. **El aviso del día de pago: ¿lleva un botón «Ya pagué» o solo abre la hoja?**
   - *Recomendación:* que abra la hoja, y sin montos en el aviso.
   - *Porqué:* hoy anotar son dos toques con Deshacer; un botón en el aviso sería uno [I]. Y en Brasil, los avisos de pago de tarjeta subieron 9 % los cargos por sobregiro (Medina, 2021).
6. **¿Qué plataformas se construyen primero?**
   - *Recomendación:* preguntar el teléfono en la beta y decidir con eso, no con el tuyo.
   - *Porqué:* ninguna de las cuatro cifras de cuota mide personas (58–69 % Android del tráfico web; 92,5 % en anuncios), y un tercio de iPhone no se descarta.
7. **Solidaristas y cooperativas (camino 9): ¿esperamos la respuesta del abogado sobre las guías 3.2.1(viii) y 5.1.1(ix) de la App Store?**
   - *Recomendación:* sí.
   - *Porqué:* en una tienda la puerta cambia (entidad legal, institución financiera) y no se cobra nada antes del abogado. Esas guías van como [R] hasta que el escéptico de F7 entregue.
8. **¿Sacamos la passkey (PRF) de la lista y miramos el llavero del sistema en su lugar?**
   - *Recomendación:* sí, pero sin tocar el cifrado hasta tener spec.
   - *Porqué:* el conflicto de PRF en Safari deja de importar en nativo, y cambiar el cifrado toca las reglas 1 y 10. F7 lo propone, sin escéptico todavía.
