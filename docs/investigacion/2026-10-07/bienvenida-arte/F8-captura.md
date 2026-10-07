# F8 · Captura automática de pagos en una app nativa (iPhone y Android) para Homecoming, Costa Rica

**Nota de esta versión**

- **Fecha:** 7 oct 2026.
- **De dónde sale:** de las notas del investigador (`docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/captura-nativa.md`, 7 oct 2026) y de los puntos de `cruces.md` que tocan este frente (1, 13, 15, 17, 20, 21 y 22).
- **Lo revisó un escéptico** (`escepticos/F8-captura.md`, 7 oct): 12 hallazgos, más la promesa de la beta, las cuatro pruebas y lo que el informe dejó afuera. De los 12 hallazgos, **9 cambian el informe** y 3 se sostienen con un retoque de redacción. Cada corrección está en su lugar: lo falso va tachado (~~así~~) con «[corregido: …]» al lado; lo que se sostiene con matices está reescrito con el matiz, y dice qué decía el original.
- **Las correcciones más importantes:**
  1. **Dos de las cinco «correcciones a informes anteriores» eran falsas** (cruces 22). Effective Expenses importó Wallet en la 2026.4.0 (20 abr), no en la 2026.7.0. La mejora de notificaciones del BN Móvil es de la 98.1 (18 ago), como decía A4. Lo que corrigió el investigador estaba bien.
  2. **«Nada sale del teléfono» es falso con el respaldo cifrado encendido** (cruces 21). La promesa de la beta se reescribe (§9). Falta decidir si «Por confirmar» se sincroniza.
  3. **«Mensaje»/«Correo» → App Intent propio no tiene ninguna prueba.** Era la «ruta principal» de iPhone; queda como hipótesis [NV] hasta la prueba (b).
  4. **No hay lista de bancos.** No hay un solo SMS ni push real de un banco tico en el repo.
  5. **Las cuatro pruebas «de 5 minutos» no cierran lo que dicen y ninguna dura 5 minutos.** Se suman dos (§10).
  6. **La guía 3.2.1(viii) dice «should» para quién presenta la app; «must» para tener licencias y permisos [corregido tras la segunda revisión]** (cruces 20): riesgo para el abogado, sin prueba de rechazos de planificadores.
  7. **Play:** hay dos apps grandes que leen avisos, no cinco; «temporal» queda sin releer; Accesibilidad no está «prohibida».
  8. **Faltaban** los duplicados que la ley exige, los códigos de un solo uso (OTP) en el mismo remitente, los cambios frecuentes en las apps de los bancos y un Android para probar.
- **No comprobado en iPhone ni en Android.** Nada de esto se probó en un teléfono, ni el investigador ni el escéptico. `support.apple.com` y `support.google.com` estaban bloqueados para el lector del escéptico.
- Las marcas y el modo de leer las correcciones están justo abajo.

---

7 oct 2026. Complementa, sin repetir, `A-pagos-solos.md`, `A1`–`A5`, `A2-apple-verificado.md`, `A3-google-verificado.md` y `servidor/SINTESIS-servidor.md` (en `docs/investigacion/2026-10-05/finerd/`). Esos informes asumían una PWA; acá la pregunta es qué cambia con una app nativa. Homecoming va a ser app nativa (cruces 1): lo que esos informes dicen de los límites de la PWA vale «hoy, en la PWA». Qué stack nativo se usa lo trata F7 y no se decide acá.

**Marcas.**
- **[V]** lo abrió el investigador o el escéptico en la fuente (HTML crudo, texto de un PDF, documentación de Apple en su versión `.md`, hilo de foro completo).
- **[V\*]** el escéptico lo vio en un recorte guardado (`imagenes/`) o lo leyó un informe previo de la investigación del 5 oct, y no pudo releer la fuente (host bloqueado). Prueba que alguien lo vio, no que siga igual. En su informe se llama [V-img] y [V-prev].
- **[R]** solo resumen del buscador o de una fuente secundaria.
- **[I]** inferencia. **[NV]** no verificado.
- Lo que el escéptico no revisó queda con la marca del original.

**Cómo se leen las correcciones.**
- ~~Texto falso~~ [corregido: lo que dice la fuente].
- Lo que se sostiene con matices está reescrito; entre paréntesis dice «el original decía …» cuando el matiz baja la fuerza de la frase.
- Si el escéptico se contradice con otro informe o con `cruces.md`, está dicho en el lugar.

## 1. iPhone nativo: ¿qué recibe un App Intent propio desde la automatización «Transacción»?

### Takeaway
Se puede, sin servidor y sin abrir la app [I: sin servidor, por diseño; sin abrir la app, por la documentación de App Intents]. Un desarrollador recibe comercio y monto en su App Intent desde «Transacción» (foro 797233) y hay dos apps publicadas que dicen hacerlo. Pero:
- «Transacción» corre cuando se toca una tarjeta de Wallet (el original decía «solo ve pagos tocando con una tarjeta de Wallet»; Apple dice «cuando se toca» y no dice «solo»). Pagos en línea o dentro de apps: [NV].
- No sabemos si trae moneda (el original decía «no trae moneda»). En la lista de campos que cuenta un usuario no hay moneda ni fecha [V, un usuario, sin respuesta]. Que Atajos no la entregue de ninguna forma es [I].
- Hay reportes de fallas a ratos de oct 2024 a feb 2026, en iOS 18 (el original decía «lleva un año fallando a ratos desde iOS 18»). No sabemos si siguen en iOS 26 o 27 ni con bancos ticos.
- Que los bancos ticos le manden comercio y monto a Wallet **no está probado** [NV].

### Cited Findings
- La guía de Apple dice que el disparador «Transacción» corre una automatización «based on your wallet transactions» y que su única opción es elegir una tarjeta «whenever it's tapped». No lista los datos que entrega. La guía en español dice «cuando se usa sin contacto» (A2, «En corto», punto 4). [V\*: el escéptico vio el recorte `imagenes/f8-atajos-transaccion-y-lista-sin-preguntar.jpg`; `support.apple.com` estaba bloqueado para él] — [Guía de Atajos: Transaction triggers](https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/ios)
- Un desarrollador (feb 2025; 0 respuestas, 610 vistas) cuenta que el disparador ofrece como campos sueltos Card or Pass, Merchant, Amount y Name, y que a un `@Parameter` de tipo `String` solo le llega el nombre de la transacción, no el objeto completo. [V, mensaje de un usuario, sin respuesta de Apple] — [Foro de Apple 773797](https://developer.apple.com/forums/thread/773797)
  - **Esto corrige a `A-pagos-solos.md` §0.3 («sin tarjeta»).** La corrección vale con matices [escéptico]: «Card or Pass» es el nombre de la tarjeta, no los últimos 4 [I]. `A-pagos-solos` decía «banco o tarjeta» y «sin tarjeta» en la misma frase; lo que quería decir es «sin últimos 4». Tampoco hay fecha entre los cuatro campos.
- Otro desarrollador recibe en su intent `merchant: String` y `amount: Double`; a veces llegan `" "` y `0.0`. El ingeniero de DTS de Apple contestó que esos valores son «part of the Shortcuts customer-facing features, rather than something specific you configure in your app via an API», y que lo pregunte en la comunidad de soporte. Sin solución hasta oct 2025. [V] — [Foro de Apple 797233](https://developer.apple.com/forums/thread/797233)
  - Matices [escéptico]: el `Double` lo eligió el desarrollador, así que no prueba que Atajos no entregue moneda. Ningún hilo muestra el valor crudo de «Amount» ni una compra en otra moneda. En ese hilo, con acciones integradas (Mensajes) los valores llegaban siempre y con el intent no.
- Confiabilidad: desde iOS 18 el disparador falla con «Hit timeout waiting for transaction» y se dispara también con pagos rechazados. [V, usuarios; Apple no respondió] — [Foro 765516](https://developer.apple.com/forums/thread/765516), [Foro 773745](https://developer.apple.com/forums/thread/773745)
  - Hilo 765516: 15 mensajes, de oct 2024 a feb 2026. Dos reportes de error, FB14035016 (oct 2024) y FB16379100 (ene 2025), sin respuesta de Apple en el hilo (el original decía «siguen abiertos»; Apple no lo confirma).
  - Un caso (iPhone 15 Pro, iOS 18.3.1): un pago de CHF 8,50 fue a las 12:25 y el aviso llegó a Wallet a las 16:00 (el original decía «unas 3 horas»; son unas 3 horas y media).
  - Feb 2026: un usuario notó que dos tarjetas Visa funcionan y una Mastercard falla siempre. Arreglo de julio 2025: apagar «Resumir notificaciones» para Wallet o quitar y volver a poner las tarjetas.
  - Hilo 773745 (feb 2025): «Automation failed». Esa persona corre la automatización tocando el aviso (la tenía en modo «preguntar»).
  - Matices [escéptico]: los usuarios son de Suiza y Brasil (Nubank); ninguno de Costa Rica. «Es el emisor» es la hipótesis de un usuario, no de Apple. No hay conteo de cuánta gente lo tiene funcionando.
- «Transacción» puede correr sin preguntar. En iOS 27: Editar → Privacidad → «Allow Running When Locked». La lista de automatizaciones que corren solas incluye Email, Message y Transaction. Aun así «you also may need to set individual actions to run automatically», y la guía dice «The automation will not notify you when it's triggered». [V\*: el recorte de la lista se corta en «NFC / A…»; según A2 (filas 6, 13, 16 y 18) la lista completa tiene 20 entradas y trae «Do Not Disturb»] — [Guía de Atajos: agregar automatizaciones](https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios)
  - **«Notificación» no está en esa lista, pero la lista está vieja.** «Do Not Disturb» es el nombre anterior a «Focus»: la lista no se actualizó desde iOS 15, así que «no está» puede ser olvido y no una prohibición [I, escéptico]. El original decía que «Notificación» no corre sola; lo que se sabe es que la guía no la lista. iOS 27 salió el 14 set 2026 (cruces 17), así que ya no es una beta.
- Un App Intent puede correr en segundo plano: Apple pide separar intents «background» y «foreground» «without opening the app», y `AppIntent` trae `openAppWhenRun`, `authenticationPolicy` y `supportedModes`. [V] — [WWDC25 sesión 260](https://developer.apple.com/videos/play/wwdc2025/260/), [Documentación de AppIntent](https://developer.apple.com/documentation/appintents/appintent)
- Apps que ya lo usan: [V, HTML crudo y JSON de las fichas de la App Store]
  - **Effective Expenses.** ~~Versión 2026.7.0, 9 jul 2026.~~ [corregido: la importación de Wallet con Atajos y App Intents entró en la **2026.4.0 (20 abr 2026)**: «Added support for automated import of Apple Wallet transactions via Shortcut and App Intents». La 2026.7.0 (9 jul) dice «iPad support. Bugfixes». Hoy es la 2026.9.0 (26 set). Ver §8.] La persona revisa y confirma («You're in control: Review, categorize, and confirm imported transactions»). Etiqueta «Data Not Collected». Pide iOS 26.0; US$0,49 al mes o US$4,99 al año; categoría Finanzas; vendedor con nombre de persona (cuenta individual [I]). — [Effective Expenses](https://apps.apple.com/us/app/id6677000206)
  - **Walletry.** «Added support for App Intents and Shortcuts», «Apple Pay» y «App Intent for tracking transactions via SMS» aparecen desde la 26.0.0 (24 mar 2026). El desarrollador copia la misma lista en las notas de la 26.1.0 y la 26.2.0, así que la fecha exacta de la función no se puede fijar. La 27.0.0 (14 set) exige iOS 27.0. Su etiqueta de privacidad **no** es «Data Not Collected»: «Contact Info: Email Address, Name», ligado a la identidad. Vendedor con nombre de persona. — [Walletry](https://apps.apple.com/us/app/id6458391876)
  - Ninguna de las dos fichas habla de Costa Rica ni de bancos. No hay reseñas de la función en el HTML: no sabemos si funciona bien.
  - Evidencia nueva que el original no usó: las dos están en la categoría Finanzas, con vendedor individual y versiones hasta set 2026. Muestra que apps de seguimiento de gastos de individuos pasan la revisión; no que una de deudas pase (ver §6).
- La app no puede crear la automatización: el hilo «Create automation programmatically» (2022) sigue sin respuesta, y en iOS 27 las automatizaciones sincronizadas llegan apagadas. La vía oficial para repartir un atajo es un enlace de iCloud con «preguntas de importación». [V] — [Foro 713012](https://developer.apple.com/forums/thread/713012); [A2-apple-verificado.md](../../A2-apple-verificado.md) filas 17, 25 y 32
- El simulador no sirve para probarlo (no deja agregar tarjetas): hace falta un iPhone real con pagos reales. [V] — [Foro 746889](https://developer.apple.com/forums/thread/746889)
- Apple Pay existe en 13 entidades ticas (lista de Apple, 20 jul 2026), pero eso no dice qué detalle manda cada banco a Wallet. [V] — [A2-apple-verificado.md](../../A2-apple-verificado.md) fila 29

### Inferences
- [I] Si no llega la moneda (no sabemos si llega), un pago en dólares puede anotarse como colones, o al revés. Hay que preguntar, deducir por la tarjeta o por el monto, o marcarlo «Por confirmar». (El original decía «sin moneda en el intent»; ahora es un «si».)
- [I, escéptico] La fecha tampoco viene entre los campos. Con atrasos de 3 horas, usar «la hora en que corrió el atajo» da una fecha equivocada. Guardarla como «llegó el…» y dejarla editable en «Por confirmar».
- [I] Esta ruta cubre compras con Apple Pay, no cuotas de deudas (SINPE, transferencia, débito automático). Sirve para «Tu mes», no para «Ya pagué».
- [I] El intent tiene que guardar en almacenamiento nativo (App Group o base propia), no en el `localStorage` de una WebView, que un intent en segundo plano no puede escribir. Es trabajo de puente si Homecoming se envuelve.
- La nota 1.22.0 de finerd («track banks we don't support yet through Apple Wallet») no menciona Costa Rica; `A1` la usó como si probara que una tarjeta tica entra. Es [I], no [V]. [V, JSON de la ficha: la 1.22.0 es del 12 set y la frase está al final de «Also in this update»; el escéptico confirma la corrección. Ver §8.]

### Gaps
- [NV] Qué manda cada banco tico a Wallet (comercio, monto, hora, moneda). Sin un iPhone y un pago real no se cierra.
- [NV] Si cubre pagos en línea o dentro de apps; la guía solo dice «tapped». (El «Takeaway» del original no lo decía; sí lo decían sus «Gaps».)
- [NV] Si «Transacción» entrega moneda y fecha.
- [NV] Si hoy (iOS 26.x/27) siguen los tiempos de espera; los hilos llegan hasta feb 2026.
- [NV] Si un atajo compartido por enlace de iCloud trae la automatización armada en iOS 27.

## 2. iPhone nativo: FinanceKit

### Takeaway
FinanceKit no sirve en Costa Rica y no hay señal de que vaya a servir: está limitado a EE. UU. y Reino Unido, y la app tiene que estar en la App Store de uno de esos países. **El escéptico lo confirma sin cambios.**

### Cited Findings
- FinanceKit comparte saldos y movimientos «about eligible accounts in Apple Wallet» con apps de gestión financiera, con consentimiento. [V] — [Apple: Get started with FinanceKit](https://developer.apple.com/financekit/)
- EE. UU.: iOS 17.4 o más; Apple Card (sin Family), Apple Cash (sin Family) y Savings. Reino Unido: iOS 18.4 o más, por open banking, con Barclays, Barclaycard, First Direct, Halifax, HSBC, Lloyds, M&S Bank, MBNA, Monzo, Nationwide, NatWest, Royal Bank of Scotland y Santander. Costa Rica no aparece. [V] — [Apple: FinanceKit](https://developer.apple.com/financekit/)
- La entitlement la pide el Account Holder, se da por bundle ID y exige: categoría Finance en App Store Connect, distribución en la App Store de EE. UU. o Reino Unido, y herramientas de gestión financiera. La **documentación** pide además cuenta de **organización** («organization-level Apple Developer account», entrando como Account Holder). La página `/financekit/` solo dice «Account Holder»; «organización» está en la documentación. El formulario pide iniciar sesión en Apple; no lo abrió nadie. [V] — [Apple: FinanceKit](https://developer.apple.com/financekit/), [Documentación de FinanceKit](https://developer.apple.com/documentation/financekit)
- Los datos salen del almacén del teléfono: «All financial data it accesses is local, on device». Cada `Transaction` trae `merchantName`, `transactionAmount`, `merchantCategoryCode`, `transactionDate`, entre otros. [V] — [WWDC24: Meet FinanceKit](https://developer.apple.com/videos/play/wwdc2024/2023/), [Transaction](https://developer.apple.com/documentation/financekit/transaction)
- La única entrada de la página de novedades de FinanceKit es de junio 2024; la página «What's new in Wallet», que se leyó el 7 oct 2026, solo repite la descripción general y no anuncia países nuevos. [V] — [Updates: FinanceKit](https://developer.apple.com/documentation/updates/financekit), [What's new in Wallet](https://developer.apple.com/wallet/whats-new/)

### Inferences
- [I] Aunque Apple lo abriera, haría falta que los bancos ticos entren a Wallet como cuentas conectadas. Hoy solo hay tarjetas de pago.
- [I] FinanceKit es el modelo de privacidad a imitar: todo en el teléfono y con un selector que la persona controla.

### Gaps
- [NV] Los criterios completos del formulario (detrás del inicio de sesión).
- [NV] Si hay planes para otros países; no se encontró anuncio.

## 3. iPhone nativo: otras rutas (Mensaje, Correo, Notificación, extensiones, cámara)

### Takeaway
Por lo que dicen las páginas de Apple, una app nativa no tiene API para leer SMS, correos ni notificaciones de otras apps en iPhone [I, por ausencia]. Lo que sí hay es el atajo que la persona arma:
- «Mensaje» y «Correo» pueden correr sin preguntar [V\*]. ~~Mensaje y Correo ya entregan su texto a un App Intent propio.~~ [corregido: que lo entreguen es [NV]. Lo único que lo sostiene es un hilo de foro sin respuesta (746890) y una ficha que dice que alguien lo construyó (Walletry).]
- «Notificación» (iOS 27): la guía no la pone entre las que corren solas y esa lista está vieja (ver §1). Se cierra en un iPhone con iOS 27.
- «Correo» solo mira cuentas de la app Mail de Apple (S2, línea 39 [V\*]); Gmail dentro de Mail baja cada ~15 minutos [R]. Quien usa la app de Gmail no tiene esta ruta [I, escéptico].
- Se puede mejorar «pegar» y «compartir» con OCR local: en iPhone, `VNRecognizeTextRequest` [V\*]; en Android no hay fuente [NV] (el original decía «OCR en los dos sistemas»).

### Cited Findings
- «Mensaje» filtra por remitente y por «El mensaje contiene»; «Correo» por remitente, asunto, cuenta y destinatario; los dos pueden correr sin preguntar. [V\*: recorte y A2] — [Guía de Atajos: Communication triggers](https://support.apple.com/guide/shortcuts/communication-triggers-apdd711f9dff/ios)
- Usuarios dicen que, hasta iOS 16.6, un remitente oculto o corto de un banco no se puede elegir como contacto y hay que filtrar por una frase del texto. [V, usuarios; hilo de 2022–2023] — [Foro 705659](https://developer.apple.com/forums/thread/705659). No hay hilo equivalente sobre «Mensaje» y App Intents.
- Un desarrollador (feb 2024, 0 respuestas) anota que el disparador «Correo» ofrece Subject, Sender, Recipients, Attachments, Content y Name como «Shortcut input», y que no sabe los tipos. [V, usuario] — [Foro 746890](https://developer.apple.com/forums/thread/746890)
- «Notificación» (iOS 27): se elige la app y se filtra por mensaje, subtítulo o título. Apple lo presenta como «a notification is received». La sesión WWDC26 310 lo explica con una app propia que manda notificaciones «concisas» para que se puedan interpretar dentro de un atajo. [V] — [Guía: Event triggers (iOS 27)](https://support.apple.com/guide/shortcuts/event-triggers-apd932ff833f/10.0/ios/27), [WWDC26 sesión 310](https://developer.apple.com/videos/play/wwdc2026/310/)
  - **Esa sesión no dice si corre sin preguntar.** Las frases con «automatically» son el deseo del presentador. Una primera pasada del lector resumió «corre sin interacción»; al pedir las frases literales no existe. No citar eso [escéptico].
- Notification Service Extension: solo modifica notificaciones remotas **de la propia app** («modifies the content of a remote notification before it's delivered»; «You can't modify silent notifications»). `UNUserNotificationCenter` también es solo de la app o su extensión. [V] — [UNNotificationServiceExtension](https://developer.apple.com/documentation/usernotifications/unnotificationserviceextension), [UNUserNotificationCenter](https://developer.apple.com/documentation/usernotifications/unusernotificationcenter) (la segunda no la revisó el escéptico)
- Extensión de filtro de mensajes (IdentityLookup): «works only with SMS and MMS messages from unknown senders»; «your Message Filter app extension can't access the network directly»; «also can't write data to containers shared with the containing app». Sirve para clasificar basura, no para anotar pagos. [V] — [SMS and MMS Message Filtering](https://developer.apple.com/documentation/identitylookup/sms-and-mms-message-filtering)
  - **Matiz [escéptico, I].** Un SMS bancario de remitente alfanumérico («BNCR») no está en Contactos, así que el filtro **sí lo ve**. Lo que lo descarta es que no puede escribir ni salir a la red. Pero el sistema puede mandar el mensaje a un servidor asociado de la app (`ILNetworkResponse`): sería una ruta con servidor, **descartada por contraria a la promesa**.
- MailKit (extensiones de Mail) existe solo en macOS 12+. [V] — [MailKit](https://developer.apple.com/documentation/mailkit)
- Lo local que sí hay: `UIPasteControl` (iOS 16+, pega sin el aviso) [V, original; el escéptico no lo revisó], `VNRecognizeTextRequest` (iOS 13+, OCR en el teléfono) [V\*], y la hoja de compartir. finerd ya usa compartir fotos de recibos y la cámara. — [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol), [VNRecognizeTextRequest](https://developer.apple.com/documentation/vision/vnrecognizetextrequest); finerd: [A1-finerd-hechos.md](../../A1-finerd-hechos.md) §5

### Inferences
- [I] Con app nativa, el atajo «Mensaje»/«Correo» llamaría a un App Intent en vez de hacer un POST. **Si esa ruta funciona** (es una hipótesis [NV] hasta la prueba (b)), desaparece el **buzón** en el servidor del plan de `SINTESIS-servidor.md` y su problema con la promesa de 6j. El texto iría de Atajos a la app, dentro del teléfono. **El servidor del respaldo cifrado no desaparece**: ya existe (`servidor/boveda.mjs`, `netlify/functions/sync.mjs`) y sube el plan cerrado (cruces 13 y 21; ver §9). (El original decía «desaparece el buzón»; faltaba el «si funciona».)
- [I] Para SINPE Móvil (la ley **exige** SMS y correo, ver §5; el original decía «pide») esta ruta cubre lo que Wallet no ve. Pero sin un SMS real de banco tico no se puede escribir el filtro «contiene…».
- [I] Una imagen de comprobante SINPE, compartida a Homecoming y leída con OCR local, no depende de ninguna automatización. El original la llamaba «fruto seguro»; eso es [I]: un 5 leído como 6 en un monto es un error de plata, y lo salva solo el toque de confirmar.

### Gaps
- [NV] Qué entrega «Notificación» como entrada (¿el texto completo?) y si pide un toque por aviso.
- [NV] Qué tipos reciben los intents desde «Correo» y «Mensaje» en iOS 27, y si los reciben.
- [NV] Si «Mensaje» dispara con SMS de números cortos en iOS 26/27 (el hilo es de iOS 16.6).
- [NV] Si el filtro «Filtrar remitentes desconocidos» de Mensajes afecta al disparador.

## 4. Android nativo: lector de notificaciones y reglas de Google Play

### Takeaway
En Android se puede capturar casi todo con un solo permiso (acceso a notificaciones), y hay apps en Play que lo hacen: **dos grandes** (Bluecoins y FinArt) y tres pequeñas; el original decía «apps grandes» y mezclaba las cinco. El permiso se apoya en la regla de datos de usuario (aviso destacado y consentimiento). ~~Play no tiene una regla propia para ese permiso.~~ [corregido: es una ausencia que el escéptico no pudo verificar (host bloqueado): [NV]. Una búsqueda suya devolvió, de un blog de terceros que no abrió, que Play tiene «una política restringida» para eso: [NV]. Hay que confirmarlo en la Política de Play (pregunta 6).] SMS y Accesibilidad: ver abajo; el original decía que «no son caminos para esto».

### Cited Findings
- `NotificationListenerService` se declara con `BIND_NOTIFICATION_LISTENER_SERVICE`; recibe cada notificación nueva en `onNotificationPosted`; no funciona en perfiles de trabajo ni en equipos con poca RAM de Android Q o menos; la persona lo enciende en Ajustes (hay una acción para abrir esa pantalla). [V, original. **El escéptico no pudo releer la parte de «perfiles de trabajo», «poca RAM» ni «Android Q»**: la página abre, pero el lector no llegó al texto de la clase (337.000 caracteres, tres intentos).] — [Android: NotificationListenerService](https://developer.android.com/reference/android/service/notification/NotificationListenerService), [Settings](https://developer.android.com/reference/android/provider/Settings)
- **Android 15 y los códigos de un solo uso (OTP).** «Android will stop untrusted apps that implement a `NotificationListenerService` from reading unredacted content from notifications where an OTP has been detected. Trusted apps such as companion device manager associations are exempt». Aplica a **todas** las apps; una app de finanzas normal no figura entre las exentas [I]. [V] — [Android 15](https://developer.android.com/about/versions/15/behavior-changes-all)
  - **Android 17.** El atraso de 3 horas de los SMS con OTP **estándar** vale solo para apps que apuntan a la API 37. El atraso de los formatos WebOTP y SMS Retriever vale para todas. No dice nada de lectores de notificaciones. [V] — [Android 17](https://developer.android.com/about/versions/17/behavior-changes-17). Android 17 salió en junio de 2026 (cruces 17). La página de cambios de Android 16 no menciona OTP ni lectores [V según el lector de páginas; el escéptico no la releyó línea por línea].
  - **La consecuencia que el original subestimó** [escéptico]: quien decide qué es un OTP es el **sistema**, no el filtro de Homecoming. El art. 18 del reglamento de tarjetas obliga a que el aviso lleve «número de autorización» y «número de referencia», que son números de varios dígitos. Si el detector los toma por un OTP, el lector recibiría **texto tachado justo en los avisos de compra** [I]. Si lo hace, [NV]. Se cierra con la prueba (e) de §10. Un aviso de compra no es un OTP, pero el filtro del sistema puede confundirlos (el original decía «un filtro mal hecho podría confundirlos»).
- Play: «Permissions and APIs that Access Sensitive Information» y «User Data» no tienen una sección del acceso a notificaciones [V, original; **la ausencia no se pudo verificar**: `support.google.com` bloqueado para el escéptico]. Como ejemplo de software espía figura «an application that steals information from other apps' notifications» [V, original; el escéptico no lo revisó]. — [Sensitive Information](https://support.google.com/googleplay/android-developer/answer/9888170), [User Data](https://support.google.com/googleplay/android-developer/answer/10144311), [Spyware](https://support.google.com/googleplay/android-developer/answer/14745000)
- Datos de usuario: la información financiera es «personal and sensitive»; si se recoge sin que el usuario lo espere (en segundo plano) hace falta un aviso dentro de la app, en el uso normal (no escondido en menús), que describa los datos y su uso, no mezclado con otros avisos, seguido de una acción afirmativa antes del permiso. Formato sugerido: «[App] collects… to enable… [cuándo]». [V\*: recorte `imagenes/f8-play-aviso-destacado-consentimiento.jpg`] — [User Data](https://support.google.com/googleplay/android-developer/answer/10144311)
- Etiqueta de seguridad: lo que se procesa solo en el teléfono y no sale «does not need to be disclosed»; lo cifrado de punta a punta que nadie más puede leer, tampoco. [V, original; **el escéptico no pudo releer si lo cifrado de punta a punta se exime de la etiqueta**] — [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469). Con el respaldo encendido el plan cerrado sí sale del teléfono; si la exención cubre ese caso es una pregunta para el abogado y para Play.
- **SMS.** `READ_SMS` solo para quien es la app de SMS, teléfono o asistente por defecto. Existe una excepción «SMS-based money management — apps that track and manage budget» (permisos `READ_SMS`, `RECEIVE_MMS`, `RECEIVE_SMS`, `RECEIVE_WAP_PUSH`, sin `SEND_SMS`), «Subject to Google Play review and approval», con formulario, solo si no hay otra forma, y sin sacar del teléfono SMS no financieros. [V\*: recorte `imagenes/f8-play-sms-excepcion-money-management.jpg`] — [SMS or Call Log](https://support.google.com/googleplay/android-developer/answer/10208820)
  - **«Temporal».** El investigador y `A-pagos-solos.md` §0.9 llaman a la excepción «temporal». **El recorte no muestra esa palabra** y el escéptico pide quitarla hasta releerlo. Queda como [NV] hasta que alguien con acceso a `support.google.com` la relea (pregunta 6). Esto contradice a `A-pagos-solos` y a A3, que la dan por [V].
  - La página trae un aviso de cambios desde el 27 ene 2027 (es sobre el registro de llamadas, no sobre esta excepción). [V, original]
  - **En la práctica la excepción se usa:** FinArt (1 M+) y Kake (100+) muestran el permiso «read your text messages (SMS or MMS)» en Play [V, fichas].
- **Accesibilidad.** Las «automation tools» no son herramientas de accesibilidad, y las apps sin `IsAccessibilityTool` «must meet the prominent disclosure and consent requirements». [V\*: recorte `imagenes/f8-play-accesibilidad-automatizacion-no-es-herramienta.jpg`] — [AccessibilityService API](https://support.google.com/googleplay/android-developer/answer/10964491)
  - ~~Lo autónomo está prohibido y hace falta declaración, aviso y consentimiento.~~ [corregido: lo que se ve dice «se puede con aviso y declaración», no «prohibido»; «lo autónomo está prohibido» no aparece en el recorte [NV]. «Accesibilidad descartada» pasa a «desaconsejada: permitida con aviso y declaración, pero la revisión es la más dura» [I, escéptico].]
- Servicios financieros: Play llama «financial products and services» a lo relacionado con «management or investment of money», incluido el consejo personalizado, y toda app llena la declaración de funciones financieras (existe «Financial advice»). [V, original] — [Financial Services](https://support.google.com/googleplay/android-developer/answer/9876821), [Declaración](https://support.google.com/googleplay/android-developer/answer/13849271).
  - **Cuenta de organización** (cruces 15, [R]): varias vías dicen que el anuncio del 17 jul 2024 **exige** cuenta de organización para «productos y servicios financieros» («must register as an Organization»). F7 lo había escrito como recomendación. Es [R] porque `support.google.com` estaba bloqueado para el escéptico de F7. Para el abogado antes de publicar. Los US$25 y la prueba de 12 × 14 están en [A3-google-verificado.md](../../A3-google-verificado.md).
- **Apps en Play que lo hacen** (fichas del 7 oct 2026). Solo dos son grandes. Cuatro leen notificaciones; Kake lee SMS y no notificaciones. [V, HTML de las fichas] El escéptico escribió en su tabla «solo tres de las cinco apps leen notificaciones; dos son pequeñas»; su propio detalle por app suma cuatro que leen notificaciones y tres pequeñas. Sigo el detalle y no la frase resumen.
  - **Bluecoins** (Finanzas, 1 M+, 40.906 calificaciones, 4,29): «log transactions quickly via bank notifications or SMS»; «No data collected»; actualizada el 2 oct 2026. — [Bluecoins](https://play.google.com/store/apps/details?id=com.rammigsoftware.bluecoins)
  - **FinArt** (Finanzas, 1 M+, 6.206 calificaciones): lee SMS, correos y notificaciones de apps; permiso «read your text messages (SMS or MMS)»; «Private Mode… never leaves your device»; **declara datos recopilados: «Personal info, Financial info and 4 others»**. No es «sin datos». — [FinArt](https://play.google.com/store/apps/details?id=com.finart)
  - **PennyWise** (categoría **Productividad**, 50+): auto-captura de notificaciones opcional y apagada de fábrica; cada captura es un borrador que se aprueba («Nothing is logged automatically»); enmascara números; recopila actividad de la app e IDs. — [PennyWise](https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise)
  - **Kake** (Finanzas, 100+): **lee SMS**, no notificaciones («Your Bank SMS Just Became…»; permiso de SMS); SMS procesados en el teléfono. — [Kake](https://play.google.com/store/apps/details?id=com.expensly.app)
  - **Auto Expense Tracker** (Finanzas, 10+): «Grant notification access»; dice «No data collected» y a la vez «may share Device or other IDs». — [Auto Expense Tracker](https://play.google.com/store/apps/details?id=com.wizzed.autoexpensetracker.app)
  - Países que el escéptico pudo ubicar: PennyWise, Pakistán (domicilio en Islamabad); Auto Expense Tracker, Singapur (a nombre de una persona); FinArt, India (según el informe original). Kake: no ubicado. **Ninguna app es de Costa Rica.** El texto del escéptico llama «pequeñas» a tres y nombra FinArt, que por su propia cuenta es 1 M+: lo leo como un error de redacción; las pequeñas son Kake, PennyWise y Auto Expense Tracker.
  - Las reseñas de Bluecoins muestran que la captura por notificación se rompe cuando cambia la app del banco: en jun 2026, «randomly stopped detecting notifications from the Citi banking app»; tras la v13, «Push notification… no longer fills in the amount». [V, escéptico]
- Google Wallet manda una «notificación de compra» que la persona puede apagar y los comercios no siempre mandan todos los datos; finerd en Android crea pagos «from Google Wallet payment notifications». [V] — [A3-google-verificado.md](../../A3-google-verificado.md) filas 20–22; [A1-finerd-hechos.md](../../A1-finerd-hechos.md) §5
- Pruebas con gente: pista interna de Play hasta 100 personas, sin los 12×14 que pide producción. [V] — [Play: pistas de prueba](https://support.google.com/googleplay/android-developer/answer/9845334). Para la beta por la pista interna no aplica el «ajuste restringido» de Android 13+ (ese es para apps fuera de Play) [V\*, A3].

### Inferences
- [I] El lector ve **todas** las notificaciones y Android no deja acotarlo por app. La única barrera real es el código: lista de paquetes permitidos (apps de bancos, mensajes, Gmail, Wallet) y descartar el resto en la primera línea. En Android el filtro por paquete protege de un remitente falso (el nombre de paquete no se falsifica) [I, escéptico].
- [I] Cómo pasaron la revisión esas apps no es público (los formularios de declaración no se publican). ~~El patrón: opcional, apagado de fábrica, procesado en el teléfono, borradores que se aprueban y «no data collected».~~ [corregido: ese patrón es de PennyWise, no de las cinco. «No data collected» aparece en 3 de 5 [escéptico]; FinArt y PennyWise declaran datos recopilados, y una de las tres, Auto Expense Tracker, dice también que puede compartir IDs.]
- [I] Un SMS de banco llega como notificación de la app de mensajes; leerlo ahí evita `READ_SMS` y la excepción. Es el atajo que usan otras apps; el riesgo es que Google lo mire distinto, y no hay un caso público de rechazo ni de aprobación explícita.
- [I] Gmail muestra remitente, asunto y un trozo del cuerpo. En BAC el comercio va en el asunto, pero el monto puede quedar fuera del trozo.
- [I] Algunos fabricantes (Samsung, Xiaomi) matan servicios en segundo plano; hará falta una pantalla «dejá Homecoming sin ahorro de batería» [NV, no se abrió fuente].

### Gaps
- [NV] Si Play trata a Homecoming como «productos y servicios financieros» (cuenta de organización). Cruces 15 dice que Play lo **exige** para esa categoría [R]; no hay regla escrita para una app que no mueve plata.
- [NV] Qué texto trae la notificación de Wallet y las de las apps de los bancos ticos (ver §5).
- [NV] Casos de rechazo por este permiso; no se encontró ninguno público.
- [NV] Si Android 15 o más tacha los números de autorización de los avisos de compra.

## 5. Costa Rica: qué avisan los bancos, qué traen los avisos, banca abierta y SINPE

### Takeaway
La ley obliga a los emisores a avisar cada compra con tarjeta en menos de un minuto, con datos fijos, por al menos un canal gratis. ~~Casi todo banco tico avisa cada compra por al menos un canal (correo en la mayoría, SMS en algunos).~~ [corregido: la obligación no es evidencia de cumplimiento. Lo que hacen los bancos está probado solo para el Popular (su página: correo siempre, SMS en crédito, «tratando de que no supere los 5 minutos»); el BCR lista aviso por correo en un folleto de jun 2024; BAC dice que se puede «solicitar ser notificado en tiempo real» (parece opt-in). De los demás no hay fuente abierta. El contenido y la puntualidad reales son [NV] hasta tener muestras.] Lo que no existe en público es el texto de un SMS ni de un aviso push. No hay banca abierta ni acceso para terceros que no sean participantes regulados, y el SINPE Móvil nuevo (2028) no promete ninguno.

### Cited Findings
- Compras con tarjeta. Art. 18: «Los emisores nacionales deben notificar electrónicamente… en menos de un minuto, todas las transacciones de pago»; los datos van «según corresponda»: afiliado (comercio), ciudad, país, fecha, hora, marca y últimos 4, autorización, referencia, moneda y monto «en el orden antes detallado». Art. 19: al menos un canal gratis (correo, SMS, push u otros); el emisor puede cobrar un canal adicional si el cliente lo elige. [V, texto del PDF] — [BCCR: Reglamento del Sistema de Tarjetas de Pago, arts. 18–19, ed. 6, vigente 18/12/2025](https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistemas-tarjetas-de-pago.pdf)
- Transferencias y SINPE Móvil. [V, texto del PDF] — [BCCR: Reglamento del Sistema de Pagos, ed. 24, vigente 12/12/2025](https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistema-pagos.pdf)
  - Art. 38: notificación electrónica en menos de un minuto **en línea; en lotes, hasta una hora**; datos «según corresponda», sin orden. El original no decía lo de los lotes.
  - Art. 39: gratis al correo, u «otro canal previamente acordado» con costo.
  - Art. 93: avisar movimientos de SINPE Móvil. Art. 97: el participante puede cobrar el SMS. Art. 100 e): origen y destino mandan «un mensaje SMS» **y** correo «informando sobre el resultado de la transacción».
  - La norma complementaria de SINPE Móvil (ed. 7, 24/07/2025) no fija ningún texto ni campos de los mensajes al cliente (el punto 6.9 solo dice «comunicar de manera oportuna»). [V, escéptico]
- Banco Popular: compras con débito y crédito «siempre por correo electrónico», y las de crédito además por SMS «siempre y cuando el cliente tenga red». ~~En menos de 5 minutos.~~ [corregido: dice «plazos casi inmediatos, tratando de que no supere los 5 minutos»; solo transacciones **aprobadas**; es «indispensable que los datos de contacto se encuentren actualizados».] La ley dice 1 minuto y el Popular dice 5. [V] — [Popular: Notificaciones tarjetas](https://www.bancopopular.fi.cr/notificaciones-tarjetas)
- BCR: el folleto de tarjetas (jun 2024; trae comentarios de edición dentro) lista «Notificación de transacciones: reciba notificaciones por correo electrónico cuando realice compras», y dice que los códigos de la app van por el medio elegido (correo o SMS). [V] — [BCR: folleto de tarjetas](https://www.bancobcr.com/wps/wcm/connect/bcr/988e5f3f-02b4-4e98-acce-bf7cd8bce271/Folleto+Explicativo+Tarjetas+de+cr%C3%A9dito.pdf?MOD=AJPERES)
- BAC Costa Rica: su página dice que se puede «solicitar ser notificado en tiempo real». **Ojo:** el PDF «Notificación por transacciones tarjetas BAC» (jul 2026), que habla de alertas por SMS a discreción del banco, cuelga de `/es-ni`: es de **Nicaragua**, no sirve para Costa Rica. [V] — [BAC CR: banca digital](https://www.baccredomatic.com/es-cr/personas/banca-digital), [PDF de Nicaragua](https://www.baccredomatic.com/sites/default/files/2026-07/NI-NotificacionportransaccionestarjetasBAC.pdf). Ningún informe anterior cita ese PDF: es una advertencia, no una corrección (ver §8).
- BN: la ficha de la app lista «Alertas» (sin detalle) y una campana de avisos que muestra productos preaprobados, límites, tarjetas por vencer y registro de dispositivos. [V la ficha] — [BN Móvil en la App Store](https://apps.apple.com/us/app/id1083667456)
  - Historial de versiones [V, HTML y JSON de la ficha]: 98 (4 ago) «nuevo look»; **98.1 (18 ago) «Mejoras en la autenticación y en las notificaciones de transacciones»**; 98.2 (10 set) «mejoras en el proceso de actualización de datos de los clientes»; 98.3 (3 oct) «Mejoras en validaciones de SinpeMovil…».
  - ~~La versión 98.2 (10 set 2026) dice «Mejoras en la autenticación y en las notificaciones de transacciones».~~ [corregido: es la **98.1 (18 ago 2026)**, como decía A4. Ver §8.]
  - Los términos de «BN Alertas Financieras» (SMS con monto mínimo elegible) se vieron solo en un resumen del buscador: el PDF dio 503. [NV]
- Las fichas de Play de BAC (10 M+), BCR (1 M+), BN (1 M+) y Popular (1 M+) no describen avisos push por movimiento (BN solo lista «Alertas»). [V] — [BAC](https://play.google.com/store/apps/details?id=net.bac.sbe.android), [BCR](https://play.google.com/store/apps/details?id=bcr.movil), [BN](https://play.google.com/store/apps/details?id=cr.fi.bncr.bnmovil.bncr), [Popular](https://play.google.com/store/apps/details?id=com.aceptus.banco.popular)
- Formatos de monto, asunto de BAC (`Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM`) y remitentes: ya están en `A4-bancos-ticos.md` §3–4 y §10. El investigador repitió la búsqueda de SMS reales de SINPE Móvil y de bancos: no apareció ninguno. [V ausencia en sus búsquedas]
- Banca abierta: el proyecto de Ley Marco Fintech (exp. 24.429) está «dictaminado» desde el 29 abr 2025; su último movimiento es del 21 abr 2026 (moción de orden para consultar el texto actualizado); no es ley. [V] — [Delfino: expediente 24429](https://delfino.cr/asamblea/proyecto/24429). Una nota de marzo 2025 pregunta si Costa Rica se unirá a las finanzas abiertas y no cita ninguna norma. [V] — [Delfino](https://delfino.cr/2025/03/las-finanzas-abiertas-estan-transformando-el-sector-financiero-global). El presidente del BCCR (ago 2025) habló de fintech y competencia sin mencionar banca abierta. [V] — [La Nación](https://www.nacion.com/economia/presidente-del-bccr-banca-digital-fomentaria/3QD6IYLSGND63CLMFTRDYFQ3KU/story/)
- ~~No hay API de SINPE para terceros.~~ [corregido: «No encontré acceso para terceros que no sean participantes regulados». Es una ausencia: las búsquedas del escéptico devuelven resúmenes y eso no prueba nada. «20 fintech en el sistema» quiere decir que sí hay acceso para participantes regulados; lo que no hay es acceso público para una app de finanzas personales. La norma complementaria habla de «participantes» y de nadie más.] Las páginas del BCCR sobre servicios de SINPE a personas no mencionan APIs ni canales para terceros; el BCCR aclaró (26 ago 2025) que SINPE Móvil no cambia su funcionamiento. [V] — [BCCR: servicios a personas](https://www.bccr.fi.cr/cr/es/sistema-de-pagos/servicios-sinpe/servicios-dirigidos-a-personas.html), [Delfino](https://delfino.cr/2025/08/bccr-aclara-que-sinpe-movil-no-sufrira-cambios-en-su-funcionamiento-como-plataforma-de-pagos)
- SINPE Móvil nuevo: el BCCR lo diseña para 2028 con código QR («de fijo tiene que haber»), analiza pago sin contacto, y el director de sistemas de pago del BCCR dijo «esperamos en menos tiempo, pero no quiero crear expectativas»; hay 20 fintech en el sistema. El texto no trae APIs ni notificaciones. [V] — [La Nación, 19 ago 2026](https://www.nacion.com/economia/sinpe-movil-cambiara-bccr-prepara-una-nueva/UN4SPSK2FVCQDFSRTD3ZVMP2YA/story/)

### Inferences
- [I] Hoy la única «API» para leer movimientos de otros bancos es el aviso que ya llega al teléfono: por eso el lector de notificaciones (Android) y los atajos de Mensaje/Correo (iPhone) son las rutas posibles. Que sean «reales» depende de avisos reales que todavía no tenemos [NV]. (El original decía «las rutas reales».)
- [I] Para SINPE Móvil, la ley ~~asegura~~ [corregido: **exige**; exigir no es cumplir] dos avisos (SMS y correo) a cada lado. El original agregaba «así que alguno llega»: no hay garantía. El art. 38 permite hasta una hora en lotes, el art. 39 permite otro canal acordado con costo, y A4 dice que el Popular avisa SINPE solo por correo [V\*, citado por el escéptico]. Cuál llega a tiempo y con qué texto es lo que falta.
- [I] Una versión 2028 con QR puede cambiar los textos de los avisos y obligar a reescribir los lectores. Hay que poder actualizar los formatos sin pasar por la tienda (por ejemplo, un archivo de reglas firmado), o aceptar el ciclo de revisión. Los formatos ya cambian seguido hoy (ver §11, punto 4).

### Gaps
- [NV] Texto de un SMS o de una notificación push de cualquier banco tico; hace falta la recolección de 5 personas × 3 mensajes de `A4` §9.
- [NV] Términos de BN Alertas Financieras, avisos de Davivienda, DAVIbank y Promerica: sin fuente abierta.
- [NV] Una norma o una hoja de ruta de finanzas abiertas del BCCR o la SUGEF: no se encontró en las páginas que abren. Un resumen del buscador (armor-aml.com, bloqueado) habla de una demanda de empresarios por una norma pendiente; no se pudo abrir.
- [NV] Si agregadores como Belvo o Prometeo cubren Costa Rica.
- [NV] La cuota Android/iOS: un resumen da 64/36 (jun 2026) y `A4` da 69/31 (set 2026), ambos por visitas web de StatCounter, que no se abrió. «Cerca de dos tercios Android» sirve solo como orden de magnitud. **El orden «Android primero» del original se apoyaba en esta cifra** (ver §7).

## 6. Privacidad y confianza: hacerlo en el teléfono, qué mostrar y la ley

### Takeaway
Leer avisos del banco es lo más delicado que la app haría. Se vuelve defendible con tres cosas: el texto del aviso se procesa en el teléfono, solo se leen apps de una lista, y nada entra al plan sin un toque. **Con el respaldo cifrado encendido, lo que entra al plan (incluidos los pagos confirmados) sale del teléfono, cerrado** (spec 6j; §9). La Ley 8968 pesa mucho más si el aviso pasa por un servidor; el texto de la ley no se pudo abrir.

### Cited Findings
- Apple: lo que se procesa solo en el dispositivo «is not "collected"» y no se declara; y su lista de «Financial Info» incluye «salary, income, assets, debts». Google: igual para lo procesado en el teléfono. [V, original; el escéptico no lo revisó] — [Apple: App privacy details](https://developer.apple.com/app-store/app-privacy-details/), [Play: Data safety](https://support.google.com/googleplay/android-developer/answer/10787469). Si Apple o Google cuentan el respaldo cifrado como «recopilado» está sin verificar [NV]; la etiqueta tiene que coincidir con lo que la app hace [I].
- **Reglas de Apple para una app nativa de finanzas** (guías actualizadas el 8 jun 2026). [V\*: recorte `imagenes/f8-apple-guia-3-2-1-viii-money-management.jpg`] — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
  - **3.2.1(viii):** las apps de «financial trading, investing, or money management» «**should** be submitted by the financial institution performing such services and **must** have necessary licensing and permissions». ~~Deben presentarse por la institución financiera.~~ [corregido: la presentación por la institución es «should», una recomendación fuerte, no una prohibición (cruces 20). El «must» es el de tener licencias y permisos.] F7 y F8 la tradujeron como «deben».
  - **5.1.1(ix):** pide entidad legal (no persona individual) para servicios en campos regulados «or that require sensitive user information». Esta cita sí trae la parte «or that require sensitive user information» que el escéptico de F7 dice que F7 omitió (cruces 15). Según ese escéptico, Apple usa esa parte para rechazar apps que no son financieras, y ese es el riesgo real.
  - **Peso que se le da.** F7 no encontró rechazos de planificadores bajo 3.2.1(viii); F8 lo llamó «riesgo real de revisión» [I]. Son pesos distintos para el mismo hecho. La síntesis usa el de F7 y cruces 20: **riesgo para el abogado, sin prueba de rechazos**. El escéptico de F7 pone el riesgo real en 5.1.1(ix); el original de F8 lo ponía en 3.2.1(viii). Las dos reglas van al abogado antes de publicar.
  - En la App Store hay 5 planificadores de deudas publicados por personas, no por empresas; uno está en la tienda de Costa Rica («Control de Deudas»). Son sobrevivientes, no prueba (cruces 15, escéptico de F7). Las dos apps de gastos de §1 también son de vendedores individuales.
- Cuenta de Apple de organización: persona con autoridad legal, entidad legal, número D-U-N-S, sitio web y correo de la organización; US$99 al año. TestFlight: hasta 10.000 externos y 100 internos, el build para externos puede requerir revisión, y los builds duran 90 días. [V, original; el escéptico no lo revisó] — [Apple: enroll](https://developer.apple.com/programs/enroll/), [TestFlight](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview)
- Ejemplo de lo que se le muestra a la persona: PennyWise («Auto-capture is off by default», «Every captured transaction is a draft you approve, edit, or reject», «masked snippet… never stored»). [V] — [Ficha de PennyWise](https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise). Es una app pequeña (50+), de la categoría Productividad.
- Ley 8968, según un diario de 2017 (resumen, no el texto): quien guarda datos personales necesita el consentimiento del titular, «libre, específico, informado, inequívoco e individualizado»; hay que tener medidas mínimas de seguridad; la persona debe autorizar si sus datos se transfieren a terceros; PRODHAB inspecciona y sanciona. [V que el diario lo dice; NV como derecho vigente] — [La República, 2017](https://www.larepublica.net/noticia/el-tratamiento-de-datos-personales-en-costa-rica)
- Otros detalles de la ley que solo se vieron en resúmenes del buscador: consentimiento expreso por escrito físico o electrónico y revocable (art. 5), y el art. 2 que excluye las bases de datos de uso «exclusivamente interno, personal o doméstico» si no se venden ni comercializan. [NV]
- El economista jefe del BCCR sostiene que la información crediticia «no debe ser clasificada como dato sensible, sino como información de interés público» (SUGEF discrepa). [V, prensa] — [Teletica, 22 ago 2023](https://www.teletica.com/nacional/datos-crediticios-no-son-catalogados-como-sensibles-insiste-central-sobre-solicitud-a-sugef_341011)

### Inferences
- [I] Diseño: lista de paquetes permitidos; leer solo el texto necesario; extraer comercio, monto, moneda, fecha y últimos 4; **tirar el texto crudo** en el acto; nunca la base de datos de toda la bandeja. Un nombre de comercio puede revelar salud, religión o política (farmacia, clínica, iglesia): razón de más para no guardar texto. Los avisos de SINPE traen el **nombre de otra persona**: guardar solo monto, fecha y las últimas cifras [I, escéptico].
- [I] Qué mostrar: una pantalla «Qué lee Homecoming y qué no» con las apps elegidas, los últimos avisos leídos (solo los campos), un interruptor para apagar, cómo quitar el permiso, y «Por confirmar» donde nada se anota solo. En Android el aviso va dentro de la app, antes de la pantalla del sistema. En iPhone no hay permiso: la persona arma el atajo y el intent recibe lo que Atajos le pasa.
- ~~Con app local y respaldo cifrado (6j) el análisis legal es el más simple posible: la persona usa su propia información en su propio teléfono.~~ [corregido: eso vale **solo con el respaldo apagado**. Con el respaldo encendido, el paquete cerrado sale del teléfono y el servidor ve la hora de cada sincronización, el tamaño y la conexión (spec 6j). Si eso cambia el análisis bajo la Ley 8968 y su art. 2 es una pregunta para el abogado. Con un buzón en el servidor, el servidor trataría texto bancario en claro y entrarían consentimiento escrito, registro de la base y transferencia: pregunta para el abogado antes de la beta.]
- ~~La regla 3.2.1(viii) de Apple es un riesgo real de revisión para una app de «money management» enviada por una persona o empresa que no es un banco.~~ [corregido: riesgo para el abogado, sin prueba de rechazos de planificadores (cruces 20).] Hay apps así en la tienda (YNAB, Monarch, Copilot —una app de finanzas—: se vieron en las capturas de D3 de esta investigación, no se reabrieron hoy), pero la regla existe y se puede preguntar a App Review antes de enviar.

### Gaps
- [NV] El texto de la Ley 8968 y su reglamento (prodhab.go.cr, sinalevi.go.cr y otros bloqueados): lo que sigue de ella es de segunda mano.
- [NV] Si hay que inscribir la base de datos en PRODHAB y qué significa «uso personal» cuando el desarrollador provee la app.
- [NV] Cómo trata Apple las apps de gestión de deudas bajo 3.2.1(viii) y 5.1.1(ix).
- [NV] Si el texto de la guía 5.1.1 sobre pedir consentimiento antes de leer datos sensibles y la etiqueta «App Privacy» (que debe coincidir con el respaldo) cambian algo: el original no las tocó [escéptico].

## 7. Veredicto y camino recomendado por plataforma

### Takeaway
Una app nativa sí cambia la respuesta. ~~Desaparece el servidor intermedio.~~ [corregido: desaparecería el **buzón** del plan del 5 oct, y solo si «Mensaje»/«Correo» → App Intent funciona [NV]. El servidor del respaldo cifrado ya existe y no desaparece (cruces 13).] El iPhone pasaría de «tres toques con PWA» a «el atajo llama al intent», si esa hipótesis se confirma. Aun así no se logra el «cero toques» de verdad (la confirmación se queda), ni SINPE Móvil por Wallet, y casi todo depende de textos reales que todavía no tenemos.

### Cited Findings
- Reglas que fijan el techo: las automatizaciones de iPhone las arma la persona (sin API) [V, §1]; Android da acceso a todas las notificaciones con un permiso especial [V, §4]; FinanceKit no cubre Costa Rica [V, §2]; la ley fija los avisos pero no se encontró acceso de terceros [V, §5].
- Distribución de la beta: TestFlight hasta 10.000 (cuenta de organización de Apple, US$99/año) y pista interna de Play hasta 100 personas. [V] — [TestFlight](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview), [Play: pistas](https://support.google.com/googleplay/android-developer/answer/9845334)
- Android fuera de Play: ajustes restringidos en Android 13+ y verificación de desarrolladores desde 2027. [V] — [A3-google-verificado.md](../../A3-google-verificado.md) filas 15–17

### Inferences
**Recomendación por plataforma** (tamaño relativo, no horas: sin un plan contra el código no se dan horas; [I]).

| | iPhone | Android |
|---|---|---|
| Ruta principal | ~~App Intent «Anotar pago» llamado por Atajos: primero **Mensaje** y **Correo** (SINPE y avisos de banco), luego **Transacción** (Apple Pay), luego **Notificación** (iOS 27).~~ [corregido: «Mensaje»/«Correo» → App Intent es una **hipótesis [NV]** hasta la prueba (b). Lo que tiene respaldo hoy es «Transacción» → App Intent (hilos 797233 y 773797, con fallas) y dos apps publicadas. «Correo» solo vale con cuentas de la app Mail de Apple. «Notificación»: la guía no la lista entre las que corren solas y la lista está vieja; se cierra en un iPhone con iOS 27.] | `NotificationListenerService` con lista de paquetes: apps de bancos, app de mensajes, Gmail, Google Wallet. Hasta que pase la prueba (e) no prometer «lee los avisos»: el sistema podría tachar los números de autorización. |
| Qué captura | Apple Pay si el banco manda detalle [NV]; SMS y correos que el banco mande [NV: no hay muestras]; recibos por compartir y OCR | Casi todo aviso que llegue al teléfono: push de banco, SMS, correo, Wallet [NV: sin muestras ni prueba del filtro de OTP] |
| Qué no | Tarjeta física y SINPE si el banco no avisa por SMS o correo; moneda y fecha de Wallet [NV]; nada del pasado | Nada del pasado (solo lo que llega); textos truncados; lo que apaguen los fabricantes; duplicados que hay que fundir (§11) |
| Configuración de la persona | ~~10–25 toques por disparador, una vez, con guía y enlace de iCloud [I].~~ [corregido: S2 (informe del 5 oct) cuenta **24–31 toques por disparador** [V\*, citado por el escéptico]; el escéptico usa ~24 en su cálculo de la prueba (a).] | 1 pantalla de aviso + 1 permiso del sistema + quitar ahorro de batería [I] |
| Esfuerzo | Intent: pequeño. Guías, pruebas en teléfonos reales y lector por banco: mediano | Servicio, lista, lector, duplicados y pantallas de privacidad: mediano. Declaraciones de Play: administrativo |
| Riesgo principal | Disparador de Wallet poco confiable (reportes de oct 2024 a feb 2026); guías 3.2.1(viii) y 5.1.1(ix) y cuenta de organización: **para el abogado, sin prueba de rechazos** (~~«regla 3.2.1(viii)»~~ como riesgo real) | Revisión de Play (sin caso público, ni a favor ni en contra); cuenta de organización [R]; fabricantes; cambios de Android (OTP: el sistema podría tachar los avisos) |

- **Orden sugerido** [I], con el juicio del escéptico en cada paso:
  - **(0)** «Por confirmar» nativo con pegar, compartir y OCR local, en los dos sistemas. El escéptico está de acuerdo: es el único paso que no depende de nadie. Matiz: el OCR tiene fuente solo en iPhone [V\*]; en Android [NV]. Necesita una decisión de sincronización antes del paso 1 (§9).
  - **(1)** Android listener. El original decía «mayor cobertura por el mismo costo»; eso descansa en una cuota Android/iOS que el propio informe marca [NV]. Además, Wilmer prueba en iPhone (instrucciones del proyecto) y el escéptico no encontró un Android de prueba en el repo [I]. La regla 12 («comprobalos en el lugar real») pide conseguir uno **antes** de empezar.
  - **(2)** Intent de iPhone con «Mensaje»/«Correo»: hipótesis, no ruta [NV].
  - **(3)** «Transacción» solo como parte de «Tu mes» (la app no anota gastos todavía).
  - **(4)** «Notificación» de iOS 27 cuando se pruebe.
- Un lector por banco se mantiene con un **archivo de reglas** que se actualiza sin pasar por la tienda (cuidando que Play y Apple no lo vean como código descargado: son datos, no código [NV, no se verificó la política en ninguna de las dos tiendas]). El escéptico pide un mínimo: guardar muestras con la versión de la app del banco y una prueba de regresión (§11, punto 4).
- Riesgos: tiendas (Apple 3.2.1(viii) y 5.1.1(ix); Google: declaración financiera, cuenta de organización [R] y aviso destacado), sistema (iOS 18 ya rompió «Transacción»; Android 15 y 17 tocaron OTP) y formatos (el art. 18 fija el orden en tarjetas, no en SINPE; el SINPE de 2028 puede cambiar los textos). Las dos cosas de las tiendas son para el abogado antes de publicar (cruces 15).
- **Qué se puede prometer en la beta:** ver §9. La versión del original quedó tachada allí.
- ~~Pruebas de 5 minutos que cierran lo principal.~~ [corregido: ninguna dura 5 minutos y ninguna cierra lo que dice; ver §10.]

### Gaps
- [NV] Todo lo anterior en un teléfono real; no se instaló ni probó nada.
- [NV] Si Google o Apple objetan el permiso o el intent en este uso; sin casos públicos.
- [NV] Si el archivo de reglas actualizable es aceptable para las dos tiendas.

## 8. Correcciones a informes anteriores

El original dice que corrigió informes anteriores. El escéptico revisó las cinco. **Tres valen y dos son falsas.** (Cruces 22.)

| # | Corrección del original | ¿Vale? | Evidencia del escéptico | Qué queda en el texto |
|---|---|---|---|---|
| 1 | Los campos de «Transacción» (corrige `A-pagos-solos` §0.3, «sin tarjeta») | **Vale, con matices** | Un usuario (foro 773797, iOS 18, feb 2025, sin respuesta) ve Card or Pass, Merchant, Amount y Name. «Card or Pass» no son los últimos 4. No hay fecha. Moneda y pagos en línea: [NV] | Escrito con los matices en §1 |
| 2 | La nota 1.22.0 de finerd («track banks we don't support yet through Apple Wallet») no nombra Costa Rica; `A1` la usó como [V] de que una tarjeta tica entra | **Vale** | [V, JSON de la ficha] la 1.22.0 (12 set) dice la frase al final de «Also in this update»; no nombra Costa Rica. Debe ser [I] | Sin cambios |
| 3 | El PDF «Notificación por transacciones tarjetas BAC» (jul 2026) es de Nicaragua | **Vale el dato; no es una corrección** | [V] el texto cita `www.baccredomatic.com/es-ni` y dice que la alerta SMS es «una decisión discrecional del banco». **Ningún informe anterior cita ese PDF** (el escéptico lo buscó en todo `docs/`): es una advertencia que el investigador se hizo a sí mismo | Se llama «advertencia» (§5) |
| 4 | BN Móvil: «la mejora de notificaciones es la 98.2 del 10 set (no la 98.1 que cita `A4`)» | **FALSA** | [V, HTML y JSON de la ficha] 98 (4 ago) «nuevo look»; **98.1 (18 ago) «Mejoras en la autenticación y en las notificaciones de transacciones»**; 98.2 (10 set) «mejoras en el proceso de actualización de datos de los clientes»; 98.3 (3 oct) «Mejoras en validaciones de SinpeMovil…». `A4` tenía razón | ~~98.2 (10 set)~~ [corregido: 98.1 (18 ago 2026)] |
| 5 | Effective Expenses: «es la versión 2026.7.0 (no 2026.4.0)» | **FALSA** | [V, HTML y JSON de la ficha] 2026.9.0 (26 set); 2026.7.0 (9 jul) «iPad support. Bugfixes»; **2026.4.0 (20 abr) «Added support for automated import of Apple Wallet transactions via Shortcut and App Intents»** | ~~2026.7.0, 9 jul 2026~~ [corregido: 2026.4.0, 20 abr 2026; hoy 2026.9.0] |

- **Causa de los dos errores** [V, escéptico, en el HTML y el JSON de las dos fichas]: en la ficha de la App Store, cada nota va **antes** de su versión y de su fecha dentro del mismo `<li>`. Si se lee el texto aplanado como «versión, fecha, nota», cada nota queda con la versión del renglón de arriba: un lugar corrido. Las dos «correcciones» deshicieron dos datos que estaban bien.
- **Regla nueva:** leer el historial de versiones del JSON de la página (`text` junto a `primarySubtitle`), no del texto aplanado.
- **Pendiente de la coordinación** (no lo hice: esta versión solo escribe este archivo):
  - Agregar la regla al registro de errores de `docs/ESTADO.md`.
  - Revertir (4) y (5) en `captura-nativa.md`, en su «Cómo llegué aquí» y en cualquier síntesis que las copie (`SINTESIS.md`, `para-wilmer.md`, `LEEME.md` de esta ronda).

## 9. La promesa para la beta

**Versión vieja, tachada** (el original, §7):

~~«Homecoming lee, en tu teléfono, los avisos de los bancos de la lista y te propone el pago; vos confirmás con un toque». «Lo probamos con estos bancos». «Nada sale del teléfono».~~

**No prometer** (esto sigue valiendo): cero toques, SINPE Móvil en iPhone, todos los bancos, importar el pasado, que funcione igual en cualquier teléfono.

### Tres hechos que cambian la promesa
1. **El respaldo cifrado sube datos.** [V, `servidor/boveda.mjs` y spec 6j] La bóveda guarda `v/<id> → { h, ver, ct, iv }` y `p/<id> → { ct, iv, vence }`: la huella de la contraseña, un número de versión y el paquete cerrado. Por el spec 6j, el paquete es **todo el plan** (salario, deudas, pagos, ahorro, gastos del año…), cerrado con una llave que solo tienen los teléfonos. «Nosotros no la podemos abrir» es una frase honesta según el código y el spec; **la criptografía no la revisó el escéptico**.
   - Lo que sí sale del teléfono: el paquete cifrado, la hora de cada sincronización (2 s después de guardar), el tamaño y la conexión. El spec lo dice: «El servidor ve: cuándo sincronizás, desde qué conexión… y el tamaño del paquete». Y para «Tus datos»: «hoy dice "Se guardan solo en este celular", que deja de ser cierto». (La IP en los registros de Netlify es del escéptico.)
   - [I] Las copias de seguridad del sistema (iCloud, copia automática de Android) también se llevan los datos de la app. Que no incluyan el texto crudo hay que verificarlo.
   - El spec ya usa la frase «Solo leemos lo que vos pegás. Nada sale del teléfono.» (línea 520, «Pegar», según el escéptico). `SINTESIS-servidor.md` (Fase 0) pide reescribirla para el buzón; **nadie lo pidió para el respaldo**.
2. **No hay lista de bancos verificada.** Cero SMS y cero push reales de un banco tico en el repo. De correo, 38–41 de BAC de un repositorio ajeno (`A4`). Que cada banco mande **comercio y monto** por el canal que lee cada ruta es [NV] para todos, salvo quizá BAC por correo.
3. **Falta decidir si «Por confirmar» se sincroniza** (cruces 21). El spec 6j no define si la lista y lo que salga de ella entran en «Qué se comparte».
   - Si entran, comercios y montos leídos de los avisos viajan (cifrados).
   - Si no entran, el segundo teléfono no ve lo que capturó el primero.
   - En «pareja», si los dos teléfonos reciben el mismo aviso de un pago compartido, se cuenta dos veces.
   - Hay que decidirlo antes de escribir la promesa (pregunta 1).

### Las cuatro frases, una por una [escéptico]

| Frase | ¿Es cierta? | De qué depende |
|---|---|---|
| «lee en tu teléfono» | **Android: sí**, con el permiso. **iPhone: no la app.** Quien lee es Atajos, y solo si la persona arma la automatización (S2 cuenta 24–31 toques por disparador [V\*]). La app recibe lo que el atajo le pasa | En el paso 0 (pegar, compartir, OCR) lo que se lee es lo que la persona manda. Decir cuál de los tres modos es en cada paso |
| «los avisos de los bancos de la lista» | **No hay lista.** En Android, Gmail muestra remitente, asunto y un trozo del cuerpo (el monto puede quedar fuera) [I] | La recolección de 5 personas × 3 mensajes de `A4` §9. **Hasta que exista, escribir «los bancos que probamos» y nombrarlos** |
| «vos confirmás» | **Sí, por diseño** | Con duplicados seguros (§11, punto 3) la lista «Por confirmar» crece el doble y la gente deja de confirmar [I]. Hay que fundir antes de mostrar |
| «nada sale del teléfono» | **Falso con el respaldo encendido.** Verdadero solo para el texto del aviso, y solo si se prueba | Los tres hechos de arriba y la prueba (f) de §10 |

Una promesa que es falsa en una configuración posible choca con la etiqueta de privacidad y con «Data safety» (que tienen que coincidir con lo que la app hace), y es un riesgo en las dos tiendas y ante el abogado [I].

### Texto que sí se puede defender
Solo cuando la prueba de «no queda el texto crudo» (f) pase. **Son borradores del escéptico, no texto aprobado.** Según la regla 1, cualquier texto nuevo va primero al spec y lo aprueba Wilmer. La frase del respaldo y la de la etiqueta de privacidad, además, para el abogado.
- **Paso 0:** «Solo leemos lo que vos pegás o compartís.»
- **Android:** «Homecoming lee, en tu teléfono, los avisos de las apps que vos elegís. Saca el monto, el comercio y la fecha y no guarda el resto. No manda los avisos a ningún servidor. Nada se anota hasta que vos lo confirmás.»
- **iPhone:** «Si armás el atajo, tu iPhone le pasa a Homecoming el aviso del banco. Homecoming no puede leer tus mensajes por su cuenta.»
- **Con respaldo:** «Si activás el respaldo, tus números (incluidos los pagos que confirmaste) se guardan cerrados con una llave que solo tienen tus teléfonos. Nosotros no los podemos abrir.»

## 10. Las pruebas: las cuatro del original y las dos que faltan

El original las llamaba «pruebas de 5 minutos que cierran lo principal». **No lo cierran, y ninguna dura 5 minutos.** Qué tarda cada una está en la tabla. Regla 12: una prueba tiene que poder fallar, y que no la diseñe solo quien hizo el trabajo. Las cuatro primeras las diseñó el investigador y las criticó el escéptico. La (e) y la (f) las nombra el escéptico sin diseñarlas por completo; el diseño que figura acá lo armé yo y todavía no lo revisó nadie más.

| Prueba (original) | ¿Puede fallar? | ¿Cierra lo que dice cerrar? | Problema | Cómo arreglarla | ¿Dura 5 min? |
|---|---|---|---|---|---|
| **(a)** iPhone: atajo «Transacción» → «Mostrar notificación» con Comercio, Monto y Tarjeta; un pago real con Apple Pay con tarjeta tica; captura | **Sí** (no dispara, o llega `" "` y `0.0`) | **Solo parte.** Cierra «¿este banco manda comercio y monto a Wallet?» para **una** tarjeta y **un** pago | (1) El problema documentado es **intermitente**: un éxito no prueba nada. (2) En el hilo 797233 las acciones integradas (Mensajes) recibían los valores siempre y el intent no: la prueba usa justo el camino que sí funciona. (3) No prueba «corre con el teléfono bloqueado y sin preguntar». (4) No prueba moneda ni fecha | 10 pagos en 5 días con 2 tarjetas (crédito y débito), con el teléfono bloqueado y «Allow Running When Locked». Guardar los campos con la hora en una nota y compararlos con la hora real. Una compra en dólares si hay. Dejar el App Intent para cuando exista una compilación. **El criterio de aprobado (cuántos de los 10 tienen que llegar completos) no está escrito: hay que fijarlo antes de empezar** | **No.** Armar el atajo son ~24 toques [I] y la prueba corrida son 5 días |
| **(b)** iPhone: atajo «Mensaje» con una frase del SMS de SINPE → «Mostrar notificación» con la entrada | **Sí** | **No.** Cierra «¿dispara con un remitente alfanumérico?», no «¿entrega el texto a un App Intent?», que es la duda | **Circular:** hace falta el texto del SMS para escribir la frase y no hay SMS ticos públicos: primero se recibe uno y se copia, después se arma, después se recibe otro. Son dos eventos. Y no todos los bancos mandan SMS por SINPE (A4: el Popular, «solo por correo»; el art. 100 e) lo exige, pero ver §5). No prueba el filtro «Filtrar remitentes desconocidos» de Mensajes [NV] | Dos pasos explícitos (copiar el primer SMS; después armar y esperar el segundo). Agregar «¿corre bloqueado y sin preguntar?» y «¿qué entrega: el texto completo?». Escribir el criterio de fallo: «no dispara o pide un toque» | **No.** Dos eventos que no se controlan |
| **(c)** iPhone con iOS 27: «Notificación» de la app de tu banco, y ver si pide un toque | **Sí** (pide un toque, o no deja elegir la app) | **Sí, para «¿corre sola?»**, si se prueba con el teléfono bloqueado y «Allow Running When Locked» | Si la app del banco **no manda push por cada pago** (las fichas de BAC, BCR y Popular en Play no lo describen; BN solo lista «Alertas»), la prueba no falla ni pasa: queda inconclusa. Falta anotar qué campos entrega (título, subtítulo, cuerpo) y si el cuerpo trae el monto | Antes, una **prueba cero**: «¿mi banco manda un push por cada compra y trae el monto?». Registrar los tres campos | **No.** Depende de un pago real y de la prueba cero |
| **(d)** En cada teléfono, capturas (con los números tapados) de las notificaciones de cada banco, para pagos y SINPE | **No** (es recolección: no tiene criterio de fallo) | **No, si se tapan los números.** Cierra «¿existe el texto?» | La regla del monto depende del **formato** de los números (`CRC 22,000.00` frente a `5.000,00 CRC`, `A4`). `A4` §9 pidió «números cambiados por números, no por X». Sin tamaño mínimo ni consentimiento (son datos financieros de otras personas). En Android la notificación colapsada recorta el texto | Cambiar los dígitos por otros dígitos, no taparlos; 5 personas × 3 mensajes; con consentimiento; expandir la notificación antes de capturar; anotar banco, canal, versión de la app del banco y fecha | **No.** Son 15 mensajes de 5 personas |

### Las dos que faltan
El escéptico lista cuatro cosas que las cuatro pruebas no cierran y que el original presentaba como cubiertas. Dos son pruebas que él pide sumar y las agrego como (e) y (f). Las otras dos (duplicados y aceptación de las tiendas) no son pruebas de unos pasos y están debajo. Si preferís otro corte, es una pregunta, no una decisión del escéptico: el corte es mío.

| Prueba nueva | ¿Puede fallar? | Qué cierra | Cómo hacerla | ¿Dura 5 min? |
|---|---|---|---|---|
| **(e)** Android 15 o más, con avisos reales de compra | **Sí.** Falla si el aviso de una compra real llega con su contenido tachado [criterio mío, I] | «¿El sistema tacha el aviso por el número de autorización o de referencia?» (§4, Android 15) | Una compilación mínima del lector, en un Android con 15 o más, con compras reales con tarjeta tica. Mientras no pase, no prometer «lee los avisos» en Android | **No.** Hace falta código y un Android que hoy no hay |
| **(f)** El texto crudo no queda en ningún lado | **Sí**, si aparece el texto de un aviso de prueba en algún lugar de la lista | «Homecoming no guarda el aviso» (la base de la promesa de §9) | El escéptico nombra la prueba y no la diseña. Diseño mío [I], sin revisión independiente todavía: procesar un aviso de prueba con un monto y un comercio inventados y buscar ese texto en los registros de la app, la base local, el paquete del respaldo (descifrado en un entorno de prueba) y una copia de seguridad del sistema | **No.** Necesita una compilación, un respaldo y una copia del sistema |

**Lo que tampoco cierran, y no es una prueba corta:**
1. **Que el aviso llegue dos veces** (SMS y correo, o Wallet y banco) y cómo se funde (§11, punto 3).
2. **Que Apple y Google lo acepten.** Solo se cierra enviando a TestFlight externo (revisión beta) y a la pista interna de Play, y preguntándole a App Review antes de enviar.

## 11. Lo que quedó afuera

El original no lo trató. Lo agrega el escéptico (su §5). Los cuatro primeros son los que cambian el diseño.

1. **Códigos de un solo uso (OTP) en los mismos avisos.** [V\*, `A4`] El BN manda SMS con remitente «BNCR». El BCR dice que los códigos de la app van por correo o SMS (§5). Si los códigos y los avisos de compra salen del mismo remitente, filtrar por remitente no basta.
   - En iPhone, «Mensaje» entregaría el texto completo de cualquier SMS que cumpla el filtro, **código incluido**, al intent [I; la ruta misma es [NV]].
   - En Android el sistema tacha los OTP que detecta (§4), pero no los que no detecta.
   - `SINTESIS-servidor.md` (decisión 7) ya pedía filtros en el atajo y en la app; este informe no lo había retomado.
   - Regla mínima [I, escéptico]: descartar sin guardar cualquier mensaje con un código de 4 a 8 dígitos junto a «código», «clave», «token» o «OTP».
2. **Duplicados seguros, no posibles.** [V] El art. 100 e) exige SMS **y** correo a cada lado de un SINPE Móvil. Popular manda correo **y** SMS en crédito. Wallet manda además la suya. PennyWise tiene una función aparte para fundir «bank app + SMS» [V, ficha]. (El original decía «la ley asegura dos avisos»; **exige**.)
   - Hace falta una llave de fusión: la autorización o la referencia (el art. 18 las trae en tarjetas, «según corresponda»; en SINPE, el art. 38 pide «número de referencia»). Si el SMS la trunca, la fusión falla.
   - El original puso «duplicados» en la columna de esfuerzo y no lo analizó.
   - Un pago anotado a mano y después capturado también choca. `A-pagos-solos` §5 propone guardar la referencia del banco, o un resumen de monto + fecha + comercio, y avisar «Ya anotaste un pago igual hoy».
3. **Los formatos sí cambian seguido, y hay evidencia.** [V] El BN Móvil publicó 6 versiones entre el 4 jun y el 3 oct 2026 (96.8, 97, 98, 98.1, 98.2, 98.3). Tres tocan SINPE o las notificaciones de transacciones: la 97 («seguridad en SINPE Móvil»), la 98.1 («notificaciones de transacciones») y la 98.3 («validaciones de SinpeMovil»). Las reseñas de Bluecoins: dejó de detectar avisos de un banco (jun 2026) y, tras la v13, dejó de llenar el monto. Más el SINPE de 2028.
   - **No hay un archivo de muestras con fecha**, y sin él no se puede medir.
   - El archivo de reglas actualizable que propone el original es [NV] para las dos tiendas.
   - Mínimo: guardar muestras con la versión de la app del banco y una prueba de regresión.
4. **No hay un Android para probar.** El escéptico no encontró uno en el repo [I]. Wilmer prueba en iPhone. La regla 12 exige comprobar en el lugar real; hay que conseguir uno (con Android 15 o más para la prueba (e)) **antes** de empezar el lector.

Los demás puntos del escéptico:

5. **Privacidad de leer todas las notificaciones.** [V\*, §4] Android no deja acotar el permiso por app: concede **todas** (mensajes personales, 2FA, salud). El original lo ve y propone una lista de paquetes. Falta lo demás [I]:
   - el diálogo del sistema que ve la persona es alarmante para el público de Homecoming;
   - el servicio puede, por el mismo permiso, descartar o posponer avisos, no solo leerlos [NV, API conocida; el escéptico no la releyó];
   - basta un registro de errores con el texto del aviso (o una copia de seguridad del sistema) para romper «no guardamos el texto»;
   - los avisos de SINPE traen el **nombre de otra persona**: guardar solo monto, fecha y las últimas cifras.
6. **Suplantación.** [NV] Una búsqueda del escéptico devolvió el título de un comunicado del BCCR de 2021 sobre estafas basadas en SINPE Móvil (`CP-BCCR-026-2021`); no lo abrió. Un nombre de remitente de SMS se falsifica y aparece en el mismo hilo que el banco. En Android el filtro por paquete protege; en iPhone, «El mensaje contiene» no. «Por confirmar» lo frena para plata ya pagada, pero **un aviso falso de «Pago aplicado» no debe nunca cerrar una deuda por sí solo**.
7. **Un evento no es un pago de deuda.** El original nota que Wallet no ve cuotas. Tampoco dice que el lector de Android, con cualquier aviso, tiene que clasificar compra, pago a tarjeta, SINPE enviado o recibido, devolución o rechazo, y asociar cada uno a **una deuda del plan**. Sin una pantalla «esta tarjeta es esta deuda», todo cae en «Por confirmar → elegir deuda» (+1 toque).
   - **Cruces 12:** los bancos ticos meten comisiones y cargos en el pago de la tarjeta, pero la hoja «Ya pagué» solo pregunta «Pólizas y cargos» en los préstamos. El monto de un aviso de pago a tarjeta puede incluir cargos que no bajan la deuda. Cualquier frase del tipo «los intereses no bajan la deuda, lo demás sí» es falsa en una tarjeta con comisión.
   - **Cruces 10:** «Ya pagué» viene con el pago del plan, no con el mínimo (en la demo, mínimo de ₡55.500 y hoja con ₡140.000), y anotar son dos toques con Deshacer. Un monto capturado rellena la hoja con el pago real, no agrega toques.
8. **Fecha y moneda.** Con atrasos de 3 horas en Wallet, «la hora a la que corrió» no es la del pago. La app es en colones; una compra en dólares necesita decisión (ver `docs/propuestas/2026-10-02-colones-dolares.md`: no tocar).
9. **«Correo» en iPhone.** [V\*, S2] Solo ve cuentas de la app Mail de Apple, y Gmail dentro de Mail baja cada ~15 min [R]. Mucha gente usa la app de Gmail: la ruta de «Correo» no les sirve.
10. **El respaldo cifrado y «Por confirmar»** (§9): el spec 6j no dice si se sincroniza. En «pareja», si los dos teléfonos reciben el mismo aviso de un pago compartido, se cuenta dos veces.
11. **Copias de seguridad del sistema** (iCloud, copia automática de Android): [I] no se mencionan en el original.
12. **Android: los fabricantes.** El original lo marca [NV] («dejá Homecoming sin ahorro de batería»). Para la beta por la pista interna de Play no aplica el «ajuste restringido» de Android 13+ [V\*, A3].
13. **Apple pide lo mismo que Google en otro formato.** El texto de la guía 5.1.1 sobre pedir consentimiento antes de leer datos sensibles y la etiqueta «App Privacy» (que debe coincidir con el respaldo) no se tocan en el original [NV].

## Evaluación de las fuentes

1. **developer.apple.com y support.apple.com** (FinanceKit, documentación, WWDC, guías, Atajos): primarias, fuertes. Dicen qué existe y qué exige, no qué pasa en un teléfono; sobre Costa Rica hablan solo por omisión. `support.apple.com` estaba bloqueado para el escéptico: las guías de Atajos las revisó en recortes y en `A2-apple-verificado.md` [V\*]. Las páginas de documentación de `developer.apple.com` se arman con JavaScript y el lector normal devuelve solo el título; el escéptico usó la versión `.md` de la misma documentación, que Apple sirve en el mismo host. **La lista de automatizaciones que corren solas está vieja** (aún dice «Do Not Disturb»): no sirve para probar una ausencia.
2. **Foros de desarrolladores de Apple** (797233, 773797, 765516, 773745, 746889, 746890, 705659, 713012): mensajes de usuarios, con respuesta de DTS en uno. Son evidencia de uso real, no confirmación de Apple. El escéptico los leyó completos. Pocos hilos y de otros países (Suiza, Brasil); la última evidencia es de feb 2026.
3. **Fichas de la App Store y de Play**: lo que el desarrollador dice de sí mismo. Prueban que la app existe publicada, no cómo pasó la revisión. **En la App Store hay que leer el historial de versiones del JSON de la ficha, no el texto aplanado** (§8: por eso salieron dos datos falsos). Las de Play se leyeron en HTML directo.
4. **support.google.com (Play Console Help) y developer.android.com**: primarias, fuertes; cambian seguido (hay avisos desde el 27 ene 2027). `support.google.com` estaba bloqueado para el escéptico: lo de Play se apoya en recortes. Las páginas de Android 15 y 17 las leyó; la clase `NotificationListenerService` no.
5. **BCCR (reglamentos en PDF y página de servicios)**: primaria, la mejor para Costa Rica. El escéptico bajó los PDF y leyó el texto. **Folletos y páginas de bancos** (Popular, BCR, BAC CR): primarias del emisor; el BCR trae comentarios de edición dentro; el PDF de BAC con `es-ni` es de otro país.
6. **Prensa** (La Nación, Delfino, Teletica, La República): secundaria; La Nación es la única fuente del plan 2028 y La República (2017) resume la ley sin ser el texto.
7. **Resúmenes del buscador**: solo [NV]; sirvieron para saber dónde mirar. En esta ronda el lector de páginas se equivocó dos veces (dijo que «Notificación» corre sola y devolvió una versión de BN que no coincidía con el JSON); por eso el escéptico confirmó todo lo importante con dos lecturas distintas.
8. **Informes previos** (`A1`–`A5`, `A2-apple-verificado`, `A3-google-verificado`, `S2`, `SINTESIS-servidor`): ya evaluados allí. ~~El original corrigió tres cosas (campos de «Transacción», la nota 1.22.0 de finerd, el PDF de BAC de Nicaragua).~~ [corregido: eran cinco correcciones; tres valen (una de ellas es una advertencia) y dos son falsas. Ver §8.]
9. **El escéptico** (`escepticos/F8-captura.md`): comprobó más de 40 afirmaciones (8 hilos del foro de Apple, FinanceKit, 3 páginas de documentación de Apple, 4 fichas de la App Store, 5 de Play, 3 páginas de Android, 7 artículos del BCCR, Popular, BCR, BAC, Delfino y La Nación). Nada de lo comprobado resultó inventado. Límites: nada probado en teléfono; `support.apple.com` y `support.google.com` bloqueados; la criptografía del respaldo la tomó del spec.

## Hosts bloqueados

No se rodeó ningún bloqueo. Algunos abrían con `curl` y no con el lector, o al revés. El investigador no separó por host lo que iba a buscar en cada grupo: en las filas de grupo, la columna «qué se iba a verificar» repite lo que dice el grupo.

**Tres avisos antes de la lista:**
- Según `finerd/hosts-bloqueados.md`, Wilmer abrió `support.apple.com`, `discussions.apple.com` y `support.google.com` el 6 oct. El 7 oct el escéptico vio bloqueado `support.apple.com` y `support.google.com`, y el investigador vio bloqueado `discussions.apple.com` (`support.google.com`, con el lector; con `curl` abría). No sé por qué: puede ser que esta ronda de agentes no traiga la lista que Wilmer habilitó. Conviene volver a habilitarlos o confirmar que siguen abiertos.
- `www.delfino.cr` salió bloqueado, pero `delfino.cr` (sin `www`) abre y es el que se usó.
- `idmsa.apple.com` no está bloqueado: pide iniciar sesión en Apple.

**Cómo se abrieron, sin rodear el bloqueo:** el escéptico leyó las páginas de documentación de `developer.apple.com` en su versión `.md`, y bajó con `curl` el HTML de `apps.apple.com` y `play.google.com` (hosts que no estaban bloqueados) para el historial de versiones y las fichas. Un intento suyo de leer la ayuda del proxy fue negado por el sistema de permisos y no lo repitió.

| Host | Qué se iba a verificar | Quién |
|---|---|---|
| `prodhab.go.cr` | Ley 8968 y su reglamento: texto de los arts. 2, 5, 9 y 10; inscripción en PRODHAB | investigador |
| `sinalevi.go.cr` | ídem | investigador |
| `sutel.go.cr` | ídem | investigador |
| `micitt.go.cr` | ídem | investigador |
| `archivonacional.go.cr` | ídem | investigador |
| `tse.go.cr` | ídem | investigador |
| `pgr.go.cr` | ídem | investigador |
| `devmep.mep.go.cr` | ídem | investigador |
| `pwc.com` | ídem | investigador |
| `bufetedecostarica.com` | ídem | investigador |
| `consentstack.io` | ídem | investigador |
| `iapp.org` | ídem | investigador |
| `scielo.sa.cr` | ídem | investigador |
| `www.delfino.cr` | Texto del proyecto 24.429 (sin `www` abrió; no necesita acción) | investigador |
| `proyectos.conare.ac.cr` | Texto del proyecto 24.429 | investigador |
| `d1qqtien6gys07.cloudfront.net` | Texto del proyecto 24.429 | investigador |
| `www.bncr.fi.cr` | Términos de BN Alertas Financieras (503 al lector, bloqueado a `curl`) | investigador |
| `bncontrol.bncr.fi.cr` | Avisos del BN | investigador |
| `promerica.fi.cr` | Avisos de Promerica | investigador |
| `davivienda.cr` | Avisos de Davivienda | investigador |
| `davibank.cr` | Avisos de DAVIbank | investigador |
| `crhoy.com` | Prensa y datos: SINPE 2028, banca abierta, cuota por sistema | investigador |
| `observador.cr` | ídem | investigador |
| `diarioextra.com` | ídem | investigador |
| `elmundo.cr` | ídem | investigador |
| `canaltech.com.br` | ídem | investigador |
| `gs.statcounter.com` | Cuota Android/iOS (StatCounter) | investigador |
| `armor-aml.com` | Demanda de empresarios por una norma de banca abierta pendiente (solo un resumen del buscador) | investigador |
| `fiskil.com` | Prensa y datos: banca abierta | investigador |
| `tilopay.com` | Prensa y datos: banca abierta | investigador |
| `help.finerd.ai` | Apps y Atajos: campos de «Transacción», Bluecoins, Wallet de BudgetBakers | investigador |
| `help.travel-spend.com` | ídem | investigador |
| `getfinny.app` | ídem | investigador |
| `www.idropnews.com` | ídem | investigador |
| `discussions.apple.com` | ídem (hilos de Atajos y Wallet; ver el primer aviso) | investigador |
| `ram.bluecoinsapp.com` | ídem | investigador |
| `new.bluecoinsapp.com` | ídem | investigador |
| `support.budgetbakers.com` | ídem | investigador |
| `apt.izzysoft.de` | ídem | investigador |
| `dontkillmyapp.com` | ídem (el ahorro de batería de los fabricantes sigue [NV]; el original no dice qué buscaba en este host) | investigador |
| `onesignal.com` | ídem | investigador |
| `developers.google.com` | Verificación de ámbitos de Gmail | investigador |
| `support.google.com` | Política de Datos de usuario (10144311), SMS y registro de llamadas (10208820), Accesibilidad (10964491), Información sensible (9888170), «Data safety» (10787469). El escéptico pide: si hay una regla propia para el acceso a notificaciones, la palabra «temporal», «lo autónomo está prohibido» y si lo cifrado de punta a punta se exime de la etiqueta. Abre con `curl` | los dos (el investigador: bloqueado para el lector; el escéptico: `EGRESS_BLOCKED`) |
| `idmsa.apple.com` | Formulario de FinanceKit (inicio de sesión de Apple; no se abrió) | investigador |
| `support.apple.com` | Releer completa la lista «The following automations can be run automatically» (si «Notification» está, el nombre «Do Not Disturb», la versión y la fecha de la guía) y las guías de Transaction, Communication y Event triggers (iOS 27). Quedó apoyado en los recortes y en `A2-apple-verificado.md` | escéptico (`EGRESS_BLOCKED`) |
| `www.androidauthority.com` | Cómo detecta Android 15 los OTP en notificaciones y si hay falsos positivos con avisos bancarios | escéptico (`EGRESS_BLOCKED`) |
| `ptkd.com` | El blog que, según un resumen del buscador, habla de una «política restringida» de Play para el acceso a notificaciones | escéptico (`EGRESS_BLOCKED`) |
| `developer.android.com` (referencia de `NotificationListenerService`) | **No está bloqueado:** abre, pero el lector no llegó al texto de la clase (337.000 caracteres, tres intentos). Faltó verificar «perfiles de trabajo», «poca RAM» y «Android Q» | escéptico |

**Cuenta final:** 47 hosts bloqueados (44 del investigador, 3 que suma el escéptico: `support.apple.com`, `www.androidauthority.com` y `ptkd.com`; `support.google.com` lo vieron los dos y cuenta una vez), más 1 que abre y no se pudo leer entero (`developer.android.com`). De los 47, `www.delfino.cr` no necesita acción (abre sin `www`) y `support.google.com` abre con `curl`.

## Imágenes de referencia

Carpeta `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`: JPG de 33 a 229 KB (todos de 400 KB o menos), recortes del investigador de páginas oficiales y de PDF del BCCR, para consulta interna. Capturas con Chromium el 7 oct 2026; los marcos naranja son del investigador. Un recorte prueba que el investigador lo vio, no que la fuente siga igual.

| ruta | qué muestra | URL | fecha | nota del escéptico |
|---|---|---|---|---|
| `imagenes/f8-financekit-requisitos-us-uk.jpg` | FinanceKit: requisitos, EE. UU., Reino Unido y criterios de la app | https://developer.apple.com/financekit/ | 7 oct 2026 | Confirmado [V]. «Organización» está en la documentación, no en esta página |
| `imagenes/f8-atajos-transaccion-y-lista-sin-preguntar.jpg` | Atajos: «Transaction» solo ofrece «When I tap»; abajo, las automatizaciones que corren sin preguntar (iOS 27) | https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/ios · https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios | 7 oct 2026 | **El recorte de la lista se corta en «NFC / A…». Re-capturar la lista entera.** Con ella no se puede probar que «Notification» no está |
| `imagenes/f8-foro-apple-merchant-amount-vacios.jpg` | Hilo 797233: comercio vacío y monto 0.0; respuesta de DTS | https://developer.apple.com/forums/thread/797233 | 7 oct 2026 (hilo ago–oct 2025) | Hilo leído completo [V] |
| `imagenes/f8-foro-apple-appintent-solo-nombre.jpg` | Hilo 773797: el intent recibe solo el nombre; campos Card, Merchant, Amount, Name | https://developer.apple.com/forums/thread/773797 | 7 oct 2026 (hilo feb 2025) | Leído completo [V]: 0 respuestas, 610 vistas |
| `imagenes/f8-apple-guia-3-2-1-viii-money-management.jpg` | Regla 3.2.1(viii): apps de «money management» | https://developer.apple.com/app-store/review/guidelines/ | 7 oct 2026 (guías del 8 jun 2026) | Muestra «**should** be submitted by the financial institution… and **must** have necessary licensing and permissions» |
| `imagenes/f8-apple-filtro-sms-no-escribe-contenedor.jpg` | Filtro de mensajes: sin red y sin escribir en contenedores compartidos | https://developer.apple.com/documentation/identitylookup/sms-and-mms-message-filtering | 7 oct 2026 | Confirmado [V], con el matiz del servidor asociado |
| `imagenes/f8-play-aviso-destacado-consentimiento.jpg` | Play, Datos de usuario: aviso destacado y consentimiento | https://support.google.com/googleplay/android-developer/answer/10144311 | 7 oct 2026 | [V\*] |
| `imagenes/f8-play-sms-excepcion-money-management.jpg` | Play, SMS: fila «SMS-based money management» | https://support.google.com/googleplay/android-developer/answer/10208820 | 7 oct 2026 | Muestra los permisos y «Subject to Google Play review and approval». **No muestra la palabra «temporal»** |
| `imagenes/f8-play-accesibilidad-automatizacion-no-es-herramienta.jpg` | Play, Accesibilidad: la automatización no es herramienta de accesibilidad | https://support.google.com/googleplay/android-developer/answer/10964491 | 7 oct 2026 | Dice «se puede con aviso y declaración». **No muestra «lo autónomo está prohibido»** |
| `imagenes/f8-android15-otp-notificaciones.jpg` | Android 15: los lectores de notificaciones no ven contenido con OTP | https://developer.android.com/about/versions/15/behavior-changes-all | 7 oct 2026 | Confirmado [V]; aplica a todas las apps |
| `imagenes/f8-android17-sms-otp-tres-horas.jpg` | Android 17: SMS con OTP estándar demorados 3 horas | https://developer.android.com/about/versions/17/behavior-changes-17 | 7 oct 2026 | Confirmado [V]; solo apps con API 37 para el OTP estándar |
| `imagenes/f8-play-pennywise-borradores-notificaciones.jpg` | Ficha de PennyWise: captura desde notificaciones y etiqueta de seguridad | https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise | 7 oct 2026 (ficha del 18 set 2026) | Confirmado [V]; categoría Productividad, 50+ |
| `imagenes/f8-bccr-tarjetas-art18-19.jpg` | Reglamento de Tarjetas de Pago, arts. 18–19 | https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistemas-tarjetas-de-pago.pdf | 7 oct 2026 (ed. 6, 18/12/2025) | Texto del PDF confirmado [V] |
| `imagenes/f8-bccr-pagos-art38-39-y-100e.jpg` | Reglamento del Sistema de Pagos, arts. 38–39 y 100 e) | https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistema-pagos.pdf | 7 oct 2026 (ed. 24, 12/12/2025) | Texto del PDF confirmado [V]; el art. 38 permite hasta una hora en lotes |
| `imagenes/f8-popular-notificaciones-tarjetas.jpg` | Banco Popular: compras siempre por correo, SMS en crédito | https://www.bancopopular.fi.cr/notificaciones-tarjetas | 7 oct 2026 | Confirmado [V]: «tratando de que no supere los 5 minutos» |

No se guardó ejemplo de un SMS ni de un push de banco tico: no hay ninguno público (§5).

## Cómo llegué aquí

**El original (investigador).**
- **Supuse** una app nativa (o envoltura con módulos nativos), almacén local y captura con confirmación, no sin ella. (Con el respaldo cifrado encendido, el plan también va, cerrado, al servidor: §9.)
- **Pesé más** la documentación y las políticas de Apple y Google y las fichas de apps publicadas que los resúmenes del buscador; los foros cuentan como evidencia de uso, no como garantía.
- **Dudo** de tres cosas: que los bancos ticos manden comercio y monto a Wallet; que Google acepte el permiso en una app de finanzas sin cuenta de organización; y toda la parte legal, porque no abrí el texto de la ley.
- **Sesgos**: me inclinan las rutas que se pueden documentar (por eso Android sale con más certeza que iPhone); busqué a propósito lo que frena (foros de fallas, regla 3.2.1).
- ~~Releí el HTML crudo y corregí dos datos: Effective Expenses es la versión 2026.7.0 (no 2026.4.0) y la mejora de notificaciones del BN Móvil es la 98.2 del 10 set (no la 98.1 que cita `A4`).~~ [corregido: **los dos datos corregidos estaban bien antes**: Effective Expenses es la 2026.4.0 y la mejora del BN Móvil es la 98.1 del 18 ago. La causa fue leer el texto aplanado de la ficha, donde cada nota queda corrida un lugar. Ver §8.]
- **Skills**: ninguno aplicaba (notas de investigación en un archivo); seguí el método del skill `deep-research`.

**Del escéptico** (resumido).
- Trató cada [V] como una hipótesis que el HTML crudo o el texto del PDF tenía que confirmar, y pesó más eso que los resúmenes del lector.
- Duda de tres cosas: (a) que la lista de Apple esté vieja se apoya en `A2-apple-verificado.md`, no en una relectura suya; (b) «no hay API de terceros» es una ausencia; (c) la criptografía del respaldo la tomó del spec.
- Sesgo: vino a refutar, y eso lo hace ver agujeros donde el original a veces solo fue prudente (marcó [NV] casi todo lo dudoso). Los dos errores de versión y el «Nada sale del teléfono» son reales; lo del OTP en el número de autorización es una hipótesis suya. Se inclinó a creer los hilos del foro, que son pocos y de otros países.

**Al armar esta versión.**
- **Supuse** que el escéptico acierta donde abrió la fuente, y dejé el original donde no la revisó (queda dicho en el lugar).
- **No abrí ninguna fuente ni ninguna imagen.** Apliqué lo que dicen las notas, el escéptico y `cruces.md`. Solo comprobé que los 15 recortes `f8-*.jpg` existen en `imagenes/` y que pesan 400 KB o menos.
- **Dudo** de tres cosas: (a) la palabra «temporal» de la excepción de SMS: el escéptico no la vio y `A-pagos-solos` y A3 la dan por [V], y quedó sin resolver; (b) cuáles son «las dos pruebas que faltan»: el escéptico lista cuatro cosas, y elegí las dos que él pide como pruebas; (c) la prueba (f): su diseño es mío y nadie lo revisó.
- **Sesgos:** tendí a creer al escéptico donde la evidencia es suya y a no tocar lo que no revisó, aunque a veces eso deje el original con una marca más alta que la que tendría. Tres tensiones las dejé dichas en el lugar: el conteo de apps de Play del escéptico (§4), la palabra «temporal» (§4) y el peso de 3.2.1(viii) frente a 5.1.1(ix) entre el original y el escéptico de F7 (§6).
- **Skills:** ninguno aplicaba (informe en un archivo del repo, sin gráfico ni página). **Falta pasarlo por `revisor-entrega`** antes de que llegue a Wilmer (regla 12); lo hace la coordinación.

## Preguntas para Wilmer

1. **¿«Por confirmar» se sincroniza con el respaldo?**
   - *Recomendación:* que se sincronice solo lo ya confirmado (entra al respaldo como cualquier pago) y que el aviso pendiente se quede en el teléfono que lo capturó [I].
   - *Porque:* lo pendiente trae comercios que no necesitan viajar, evita contar dos veces el mismo aviso en pareja y deja una promesa más fácil de decir con honestidad.
2. **¿Aprobás cambiar «nada sale del teléfono» por una frase para cada modo (pegar, Android, iPhone, respaldo)?** Los borradores están en §9.
   - *Recomendación:* sí, y que el abogado vea la del respaldo.
   - *Porque:* «nada sale del teléfono» es falso con el respaldo encendido y choca con las etiquetas de privacidad de las dos tiendas.
3. **¿Conseguís un Android para probar, con Android 15 o más?**
   - *Recomendación:* sí, antes de escribir el lector.
   - *Porque:* la regla 12 pide comprobar en el lugar real y hoy no hay ninguno; sin él no se puede hacer la prueba (e).
4. **¿Corremos en tu iPhone las pruebas (a) y (b) de §10, empezando por la prueba cero («¿mi banco manda un push por cada compra y trae el monto?»)?** Son 5 días con dos tarjetas ticas, no 5 minutos.
   - *Recomendación:* sí.
   - *Porque:* es lo que más pesa en iPhone y hoy no tiene ninguna prueba.
5. **¿Quién junta las muestras de avisos de banco (5 personas × 3 mensajes, con consentimiento y los dígitos cambiados por otros dígitos)?**
   - *Recomendación:* vos y gente cercana, con bancos distintos, y nombrar en la promesa solo los bancos que se probaron.
   - *Porque:* sin muestras no hay lista de bancos y la promesa dice «los bancos que probamos».
6. **¿Confirmás vos en `support.google.com` tres cosas** (o habilitás el host)?
   - *Qué:* si la Política de Play tiene una sección propia del acceso a notificaciones; si la excepción de SMS dice «temporal»; si lo cifrado de punta a punta se exime de la etiqueta de seguridad.
   - *Recomendación:* confirmarlas esta semana.
   - *Porque:* el escéptico no pudo abrirlas y vos sí; de eso depende la ruta de Android.
7. **¿Con qué seguimos primero?**
   - *Recomendación:* con «Por confirmar» nativo (pegar, compartir, OCR local) en los dos sistemas; después, Android o iPhone según los resultados de (a), (b) y (e).
   - *Porque:* el paso 0 no depende de nadie y el orden «Android primero» se apoyaba en una cuota de uso que es [NV].
8. **¿Mandamos al abogado, antes de la beta, estas preguntas?** Ley 8968 con el respaldo encendido; guías 3.2.1(viii) y 5.1.1(ix) de Apple; cuenta de organización en Apple y en Play; la etiqueta de privacidad frente al respaldo.
   - *Recomendación:* sí.
   - *Porque:* sin consejo legal propio, esto son lecturas de fuentes y resúmenes, y la beta sube datos al servidor.
9. **Un aviso en dólares, ¿cómo se anota?**
   - *Recomendación:* que «Por confirmar» pregunte la moneda y que no se decida el cambio ahora (la propuesta de colones y dólares sigue sin decidirse).
   - *Porque:* no sabemos si Wallet trae la moneda y la app es en colones.
