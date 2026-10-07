# F8 · Captura automática de pagos en una app nativa (iPhone y Android) para Homecoming, Costa Rica

7 oct 2026. Complementa, sin repetir, `A-pagos-solos.md`, `A1`–`A5`, `A2-apple-verificado.md`, `A3-google-verificado.md` y `servidor/SINTESIS-servidor.md` (en `docs/investigacion/2026-10-05/finerd/`). Esos informes asumían una PWA; acá la pregunta es qué cambia con una app nativa. Marcas: [V] leído en una fuente primaria que abrí hoy · [I] inferencia mía · [NV] no verificado (incluye lo que solo vi en un resumen del buscador). **Nada se probó en un teléfono** (ni iPhone ni Android). Las fuentes se evalúan al final; los hosts bloqueados, también.

## 1. iPhone nativo: ¿qué recibe un App Intent propio desde la automatización «Transacción»?

### Takeaway
Sí se puede, sin servidor y sin abrir la app: Atajos llama a un App Intent tuyo con comercio y monto, y ya hay apps en la App Store que lo hacen. Pero solo ve pagos tocando con una tarjeta de Wallet, no trae moneda, lleva un año fallando a ratos desde iOS 18, y que los bancos ticos le manden comercio y monto a Wallet **no está probado**.

### Cited Findings
- La guía de Apple dice que el disparador «Transacción» corre una automatización «based on your wallet transactions» y que su única opción es elegir una tarjeta «whenever it's tapped». No lista los datos que entrega. [V] — [Guía de Atajos: Transaction triggers](https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/ios)
- Un desarrollador (feb 2025) cuenta que el disparador ofrece como campos sueltos Card or Pass, Merchant, Amount y Name, y que a un `@Parameter` de tipo `String` solo le llega el nombre de la transacción, no el objeto completo. Nadie respondió. Esto corrige a `A-pagos-solos.md` §0.3 («sin tarjeta»): la tarjeta sí es un campo. [V, mensaje de un usuario, sin respuesta de Apple] — [Foro de Apple 773797](https://developer.apple.com/forums/thread/773797)
- Otro desarrollador recibe en su intent `merchant: String` y `amount: Double`; no hay campo de moneda. A veces llegan `" "` y `0.0`. El ingeniero de DTS de Apple contestó que esos valores los pone Atajos («Personal Automations»), que no es una API de la app, y que lo pregunte en la comunidad de soporte. Sin solución hasta oct 2025. [V] — [Foro de Apple 797233](https://developer.apple.com/forums/thread/797233)
- Confiabilidad: desde iOS 18 el disparador falla con «Hit timeout waiting for transaction», se dispara también con pagos rechazados, y dos reportes de error siguen abiertos (FB14035016, FB16379100). Un caso: el pago fue a las 12:25 y el aviso llegó a Wallet unas 3 horas después. En feb 2026 un usuario notó que 2 tarjetas Visa funcionan y 1 Mastercard falla siempre. Un arreglo de julio 2025: apagar «Resumir notificaciones» para Wallet o quitar y volver a poner las tarjetas. [V, usuarios; Apple no respondió] — [Foro 765516](https://developer.apple.com/forums/thread/765516), [Foro 773745](https://developer.apple.com/forums/thread/773745)
- Transacción puede correr sin preguntar. En iOS 27: Editar → Privacidad → «Allow Running When Locked»; la lista de automatizaciones que corren solas incluye Email, Message y Transaction, y no incluye Notification. Aun así «you also may need to set individual actions to run automatically». [V] — [Guía de Atajos: agregar automatizaciones](https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios)
- Un App Intent puede correr en segundo plano: Apple pide separar intents «background» y «foreground» «without opening the app», y `AppIntent` trae `openAppWhenRun`, `authenticationPolicy` y `supportedModes`. [V] — [WWDC25 sesión 260](https://developer.apple.com/videos/play/wwdc2025/260/), [Documentación de AppIntent](https://developer.apple.com/documentation/appintents/appintent)
- Ya hay apps que lo usan: Effective Expenses (versión 2026.7.0, 9 jul 2026: «automated import of Apple Wallet transactions via Shortcut and App Intents»; la persona revisa y confirma; etiqueta «Data Not Collected») y Walletry (iOS 27+; «Apple Pay tracking» y «App Intent for tracking transactions via SMS»). [V, fichas de la App Store] — [Effective Expenses](https://apps.apple.com/us/app/id6677000206), [Walletry](https://apps.apple.com/us/app/id6458391876)
- La app no puede crear la automatización: el hilo «Create automation programmatically» (2022) sigue sin respuesta, y en iOS 27 las automatizaciones sincronizadas llegan apagadas. La vía oficial para repartir un atajo es un enlace de iCloud con «preguntas de importación». [V] — [Foro 713012](https://developer.apple.com/forums/thread/713012); [A2-apple-verificado.md](../../A2-apple-verificado.md) filas 17, 25 y 32
- El simulador no sirve para probarlo (no deja agregar tarjetas): hace falta un iPhone real con pagos reales. [V] — [Foro 746889](https://developer.apple.com/forums/thread/746889)
- Apple Pay existe en 13 entidades ticas (lista de Apple del 20 jul 2026), pero eso no dice qué detalle manda cada banco a Wallet. [V] — [A2-apple-verificado.md](../../A2-apple-verificado.md) fila 29

### Inferences
- [I] Sin moneda en el intent, un pago en dólares puede anotarse como colones (o al revés). Hay que preguntar, deducir por la tarjeta o por el monto, o marcarlo «Por confirmar».
- [I] Esta ruta cubre compras con Apple Pay, no cuotas de deudas (SINPE, transferencia, débito automático). Sirve para «Tu mes», no para «Ya pagué».
- [I] El intent tiene que guardar en almacenamiento nativo (App Group o base propia), no en el `localStorage` de una WebView, que un intent en segundo plano no puede escribir. Es trabajo de puente si Homecoming se envuelve.
- [I] La nota 1.22.0 de finerd («track banks we don't support yet through Apple Wallet») no menciona Costa Rica; `A1` la usó como si probara que una tarjeta tica entra. Es [I], no [V].
- [I] Es la ruta más barata en código (un intent de pocas líneas) y la más cara en instrucciones y en pruebas.

### Gaps
- [NV] Qué manda cada banco tico a Wallet (comercio, monto, hora, moneda). Sin un iPhone y un pago real no se cierra.
- [NV] Si cubre pagos en línea o dentro de apps; la guía solo dice «tapped».
- [NV] Si hoy (iOS 26.x/27) siguen los tiempos de espera; los hilos llegan hasta feb 2026.
- [NV] Si un atajo compartido por enlace de iCloud trae la automatización armada en iOS 27.

## 2. iPhone nativo: FinanceKit

### Takeaway
FinanceKit no sirve en Costa Rica y no hay señal de que vaya a servir: está limitado a EE. UU. y Reino Unido, y la app tiene que estar en la App Store de uno de esos países.

### Cited Findings
- FinanceKit comparte saldos y movimientos «about eligible accounts in Apple Wallet» con apps de gestión financiera, con consentimiento. [V] — [Apple: Get started with FinanceKit](https://developer.apple.com/financekit/)
- EE. UU.: iOS 17.4 o más; Apple Card (sin Family), Apple Cash (sin Family) y Savings. Reino Unido: iOS 18.4 o más, por open banking, con Barclays, Barclaycard, First Direct, Halifax, HSBC, Lloyds, M&S Bank, MBNA, Monzo, Nationwide, NatWest, Royal Bank of Scotland y Santander. Costa Rica no aparece. [V] — [Apple: FinanceKit](https://developer.apple.com/financekit/)
- La entitlement la pide el Account Holder, se da por bundle ID y exige: categoría Finance en App Store Connect, distribución en la App Store de EE. UU. o Reino Unido, y herramientas de gestión financiera. La documentación pide además cuenta de **organización**. El formulario pide iniciar sesión en Apple; no lo abrí. [V] — [Apple: FinanceKit](https://developer.apple.com/financekit/), [Documentación de FinanceKit](https://developer.apple.com/documentation/financekit)
- Los datos salen del almacén del teléfono: «All financial data it accesses is local, on device». Cada `Transaction` trae `merchantName`, `transactionAmount`, `merchantCategoryCode`, `transactionDate`, entre otros. [V] — [WWDC24: Meet FinanceKit](https://developer.apple.com/videos/play/wwdc2024/2023/), [Transaction](https://developer.apple.com/documentation/financekit/transaction)
- La única entrada de la página de novedades de FinanceKit es de junio 2024; la página «What's new in Wallet», que leí el 7 oct 2026, solo repite la descripción general y no anuncia países nuevos. [V] — [Updates: FinanceKit](https://developer.apple.com/documentation/updates/financekit), [What's new in Wallet](https://developer.apple.com/wallet/whats-new/)

### Inferences
- [I] Aunque Apple lo abriera, haría falta que los bancos ticos entren a Wallet como cuentas conectadas. Hoy solo hay tarjetas de pago.
- [I] FinanceKit sirve para saber qué hace Apple con datos del lector local y es el modelo a imitar en privacidad (todo en el teléfono, con selector).

### Gaps
- [NV] Los criterios completos del formulario (detrás del inicio de sesión).
- [NV] Si hay planes para otros países; no encontré anuncio.

## 3. iPhone nativo: otras rutas (Mensaje, Correo, Notificación, extensiones, cámara)

### Takeaway
Una app nativa no puede leer SMS, correos ni notificaciones de otras apps en iPhone. Lo que sí puede es recibirlas por Atajos (Mensaje y Correo ya; Notificación en iOS 27 con dudas), y mejorar el «pegar»/«compartir» con OCR local.

### Cited Findings
- «Mensaje» filtra por remitente y por «El mensaje contiene»; «Correo» por remitente, asunto, cuenta y destinatario; los dos pueden correr sin preguntar. [V] — [Guía de Atajos: Communication triggers](https://support.apple.com/guide/shortcuts/communication-triggers-apdd711f9dff/ios)
- Usuarios dicen que, hasta iOS 16.6, los remitentes ocultos o cortos de los bancos no se pueden elegir como contacto y hay que filtrar por una frase del texto. [V, usuarios] — [Foro 705659](https://developer.apple.com/forums/thread/705659)
- Un desarrollador anota que el disparador «Correo» ofrece Subject, Sender, Recipients, Attachments, Content y Name como «Shortcut input», y que no sabe los tipos. Sin respuesta. [V, usuario] — [Foro 746890](https://developer.apple.com/forums/thread/746890)
- «Notificación» (iOS 27): se elige la app y se filtra por mensaje, subtítulo o título. Apple lo presenta como «a notification is received» y no lo pone en la lista de las que corren solas. La sesión WWDC26 310 lo explica con una app propia que manda notificaciones «concisas» para que se puedan interpretar dentro de un atajo. [V] — [Guía: Event triggers (iOS 27)](https://support.apple.com/guide/shortcuts/event-triggers-apd932ff833f/10.0/ios/27), [WWDC26 sesión 310](https://developer.apple.com/videos/play/wwdc2026/310/)
- Notification Service Extension: solo modifica notificaciones remotas **de la propia app** («when your app receives a remote notification»). `UNUserNotificationCenter` también es solo de la app o su extensión. [V] — [UNNotificationServiceExtension](https://developer.apple.com/documentation/usernotifications/unnotificationserviceextension), [UNUserNotificationCenter](https://developer.apple.com/documentation/usernotifications/unusernotificationcenter)
- Extensión de filtro de mensajes (IdentityLookup): solo ve SMS/MMS de remitentes desconocidos, no tiene red directa y «can't write data to containers shared with the containing app». Sirve para clasificar basura, no para anotar pagos. [V] — [SMS and MMS Message Filtering](https://developer.apple.com/documentation/identitylookup/sms-and-mms-message-filtering)
- MailKit (extensiones de Mail) existe solo en macOS 12+. [V] — [MailKit](https://developer.apple.com/documentation/mailkit)
- Lo local que sí hay: `UIPasteControl` (iOS 16+, pega sin el aviso), `VNRecognizeTextRequest` (iOS 13+, OCR en el teléfono), y la hoja de compartir. finerd ya usa compartir fotos de recibos y la cámara. [V] — [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol), [VNRecognizeTextRequest](https://developer.apple.com/documentation/vision/vnrecognizetextrequest); finerd: [A1-finerd-hechos.md](../../A1-finerd-hechos.md) §5

### Inferences
- [I] Con app nativa, el atajo «Mensaje»/«Correo» llama a un App Intent en vez de hacer un POST: **desaparece el buzón en el servidor** del plan de `SINTESIS-servidor.md` y su problema con la promesa de 6j. El texto va de Atajos a la app, dentro del teléfono.
- [I] Para SINPE Móvil (la ley pide SMS y correo, ver sección 5) esta ruta cubre lo que Wallet no ve. Pero sin un SMS real de banco tico no se puede escribir el filtro «contiene…».
- [I] Una imagen de comprobante SINPE, compartida a Homecoming y leída con OCR local, es un «fruto seguro» que no depende de ninguna automatización.

### Gaps
- [NV] Qué entrega «Notificación» como entrada (¿el texto completo?) y si pide un toque por aviso.
- [NV] Qué tipos reciben los intents desde «Correo» y «Mensaje» en iOS 27.
- [NV] Si «Mensaje» dispara con SMS de números cortos en iOS 26/27 (el hilo es de iOS 16.6).

## 4. Android nativo: lector de notificaciones y reglas de Google Play

### Takeaway
En Android sí se puede capturar casi todo con un solo permiso (acceso a notificaciones), y hay apps grandes en Play que lo hacen. Play no tiene una regla propia para ese permiso; manda la de datos de usuario (aviso destacado y consentimiento). SMS y Accesibilidad no son caminos para esto.

### Cited Findings
- `NotificationListenerService` se declara con `BIND_NOTIFICATION_LISTENER_SERVICE`; recibe cada notificación nueva en `onNotificationPosted`; no funciona en perfiles de trabajo ni en equipos con poca RAM de Android Q o menos; la persona lo enciende en Ajustes (hay una acción para abrir esa pantalla). [V] — [Android: NotificationListenerService](https://developer.android.com/reference/android/service/notification/NotificationListenerService), [Settings](https://developer.android.com/reference/android/provider/Settings)
- Android 15 oculta a los lectores «no confiables» el contenido de notificaciones con códigos OTP. Android 17 retrasa 3 horas los SMS con OTP estándar para apps que apuntan a la API 37 y leen SMS. Un aviso de compra no es OTP, pero un filtro mal hecho podría confundirlos. [V] — [Android 15](https://developer.android.com/about/versions/15/behavior-changes-all), [Android 17](https://developer.android.com/about/versions/17/behavior-changes-17)
- Play: ni «Permissions and APIs that Access Sensitive Information» ni «User Data» tienen una sección del acceso a notificaciones; como ejemplo de software espía figura «an application that steals information from other apps' notifications». [V] — [Sensitive Information](https://support.google.com/googleplay/android-developer/answer/9888170), [User Data](https://support.google.com/googleplay/android-developer/answer/10144311), [Spyware](https://support.google.com/googleplay/android-developer/answer/14745000)
- Datos de usuario: la información financiera es «personal and sensitive»; si se recoge sin que el usuario lo espere (en segundo plano) hace falta un aviso dentro de la app, en el uso normal (no escondido en menús), que describa los datos y su uso, no mezclado con otros avisos, seguido de una acción afirmativa antes del permiso. Formato sugerido: «[App] collects… to enable… [cuándo]». [V] — [User Data](https://support.google.com/googleplay/android-developer/answer/10144311)
- Etiqueta de seguridad: lo que se procesa solo en el teléfono y no sale «does not need to be disclosed»; lo cifrado de punta a punta que nadie más puede leer, tampoco. [V] — [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469)
- SMS: `READ_SMS` solo para quien es la app de SMS, teléfono o asistente por defecto; existe una excepción **temporal** «SMS-based money management — apps that track and manage budget» (sin `SEND_SMS`), con formulario, solo si no hay otra forma, y sin sacar del teléfono SMS no financieros. La página trae un aviso de cambios desde el 27 ene 2027 (es sobre el registro de llamadas, no sobre esta excepción). [V] — [SMS or Call Log](https://support.google.com/googleplay/android-developer/answer/10208820)
- Accesibilidad: las «automation tools» no son herramientas de accesibilidad; lo autónomo está prohibido y hace falta declaración, aviso y consentimiento. [V] — [AccessibilityService API](https://support.google.com/googleplay/android-developer/answer/10964491)
- Servicios financieros: Play define «financial products and services» como lo relacionado con «management or investment of money», incluido el consejo personalizado; toda app llena la declaración de funciones financieras (existe «Financial advice»; también «My app doesn't provide any financial features»). [V] — [Financial Services](https://support.google.com/googleplay/android-developer/answer/9876821), [Financial features declaration](https://support.google.com/googleplay/android-developer/answer/13849271). La regla de cuenta de organización, los US$25 y la prueba de 12 personas × 14 días ya están en [A3-google-verificado.md](../../A3-google-verificado.md).
- Apps en Play que lo hacen (fichas del 7 oct 2026): **Bluecoins** (1 M+; «log transactions quickly via bank notifications or SMS»; etiqueta «No data collected»), **FinArt** (1 M+, India; lee SMS, correos y notificaciones de apps; «Private Mode… never leaves your device»; declara datos financieros recogidos), **PennyWise** (50+; auto-captura opcional y apagada de fábrica; cada captura es un borrador que se aprueba; enmascara números), **Kake** (100+; SMS procesados en el teléfono) y **Auto Expense Tracker** (10+; «Grant notification access»). [V, fichas] — [Bluecoins](https://play.google.com/store/apps/details?id=com.rammigsoftware.bluecoins), [FinArt](https://play.google.com/store/apps/details?id=com.finart), [PennyWise](https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise), [Kake](https://play.google.com/store/apps/details?id=com.expensly.app), [Auto Expense Tracker](https://play.google.com/store/apps/details?id=com.wizzed.autoexpensetracker.app)
- Google Wallet manda una «notificación de compra» que la persona puede apagar y los comercios no siempre mandan todos los datos; finerd en Android crea pagos «from Google Wallet payment notifications». [V] — [A3-google-verificado.md](../../A3-google-verificado.md) filas 20–22; [A1-finerd-hechos.md](../../A1-finerd-hechos.md) §5
- Pruebas con gente: pista interna de Play hasta 100 personas, sin los 12×14 que pide producción. [V] — [Play: pistas de prueba](https://support.google.com/googleplay/android-developer/answer/9845334)

### Inferences
- [I] El lector ve **todas** las notificaciones y Android no deja acotarlo por app. La única barrera real es el código: lista de paquetes permitidos (apps de bancos, mensajes, Gmail, Wallet) y descartar el resto en la primera línea.
- [I] Cómo pasaron la revisión esas apps no es público (los formularios de declaración no se publican). Lo que se ve en las fichas es el patrón: opcional, apagado de fábrica, procesado en el teléfono, borradores que se aprueban y «no data collected».
- [I] Un SMS de banco llega como notificación de la app de mensajes; leerlo ahí evita `READ_SMS` y la excepción temporal. Es el atajo que usan otras apps; el riesgo es que Google lo mire distinto, y no encontré un caso público de rechazo ni de aprobación explícita.
- [I] Gmail muestra remitente, asunto y un trozo del cuerpo. En BAC el comercio va en el asunto, pero el monto puede quedar fuera del trozo.
- [I] Los fabricantes (Samsung, Xiaomi, etc.) a veces matan servicios en segundo plano; hay que contar con una pantalla de «dejá Homecoming sin ahorro de batería» [NV, no abrí fuente].

### Gaps
- [NV] Si Play trata a Homecoming como «productos y servicios financieros» (cuenta de organización); no hay regla escrita para una app que no mueve plata.
- [NV] Qué texto trae la notificación de Wallet y las de las apps de los bancos ticos (ver sección 5).
- [NV] Casos de rechazo por este permiso; no encontré ninguno público.
- [NV] Apps de Brasil (Organizze, Mobills) que importan notificaciones de bancos: solo las vi en un resumen del buscador.

## 5. Costa Rica: qué avisan los bancos, qué traen los avisos, banca abierta y SINPE

### Takeaway
Casi todo banco tico avisa cada compra por al menos un canal (correo en la mayoría, SMS en algunos), y la ley los obliga a hacerlo en menos de un minuto. Lo que no existe en público es el texto de un SMS ni de un aviso push. No hay banca abierta ni API de SINPE para terceros, y el SINPE Móvil nuevo (2028) no promete ninguna.

### Cited Findings
- Compras con tarjeta: el emisor avisa **todas** en menos de un minuto, con comercio, ciudad, país, fecha, hora, marca y últimos 4, autorización, referencia, moneda y monto «en el orden antes detallado»; por al menos un canal gratis (correo, SMS, push u otros). [V] — [BCCR: Reglamento del Sistema de Tarjetas de Pago, arts. 18–19, ed. 6, vigente 18/12/2025](https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistemas-tarjetas-de-pago.pdf)
- Transferencias: notificación electrónica en menos de un minuto (art. 38), gratis al correo o por otro canal acordado (art. 39); SINPE Móvil: avisar movimientos (art. 93), el banco puede cobrar el SMS (art. 97), y origen y destino mandan «un mensaje SMS» **y** correo (art. 100 e). [V] — [BCCR: Reglamento del Sistema de Pagos, ed. 24, vigente 12/12/2025](https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistema-pagos.pdf)
- Banco Popular: compras con débito y crédito «siempre por correo electrónico», y las de crédito además por SMS, en menos de 5 minutos. [V] — [Popular: Notificaciones tarjetas](https://www.bancopopular.fi.cr/notificaciones-tarjetas)
- BCR: el folleto de tarjetas (jun 2024) lista «Notificación de transacciones: reciba notificaciones por correo electrónico cuando realice compras», y dice que los códigos de la app van por el medio elegido (correo o SMS). [V] — [BCR: folleto de tarjetas](https://www.bancobcr.com/wps/wcm/connect/bcr/988e5f3f-02b4-4e98-acce-bf7cd8bce271/Folleto+Explicativo+Tarjetas+de+cr%C3%A9dito.pdf?MOD=AJPERES)
- BAC Costa Rica: su página dice que se puede «solicitar ser notificado en tiempo real». **Ojo:** el PDF «Notificación por transacciones tarjetas BAC» (jul 2026), que habla de alertas por SMS a discreción del banco, cuelga de `/es-ni`: es de **Nicaragua**, no sirve para Costa Rica. [V] — [BAC CR: banca digital](https://www.baccredomatic.com/es-cr/personas/banca-digital), [PDF de Nicaragua](https://www.baccredomatic.com/sites/default/files/2026-07/NI-NotificacionportransaccionestarjetasBAC.pdf)
- BN: la ficha de la app lista «Alertas» (sin detalle), una campana de avisos que muestra productos preaprobados, límites, tarjetas por vencer y registro de dispositivos, y la versión 98.2 (10 set 2026) dice «Mejoras en la autenticación y en las notificaciones de transacciones». Los términos de «BN Alertas Financieras» (SMS con monto mínimo elegible) los vi solo en un resumen del buscador: el PDF dio 503. [V la ficha; NV los términos] — [BN Móvil en la App Store](https://apps.apple.com/us/app/id1083667456)
- Las fichas de Play de BAC (10 M+), BCR (1 M+), BN (1 M+) y Popular (1 M+) no describen avisos push por movimiento (BN solo lista «Alertas»). [V] — [BAC](https://play.google.com/store/apps/details?id=net.bac.sbe.android), [BCR](https://play.google.com/store/apps/details?id=bcr.movil), [BN](https://play.google.com/store/apps/details?id=cr.fi.bncr.bnmovil.bncr), [Popular](https://play.google.com/store/apps/details?id=com.aceptus.banco.popular)
- Formatos de monto, asunto de BAC (`Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM`) y remitentes: ya están en `A4-bancos-ticos.md` §3–4 y §10. Hoy repetí la búsqueda de SMS reales de SINPE Móvil y de bancos: no apareció ninguno. [V ausencia en mis búsquedas]
- Banca abierta: el proyecto de Ley Marco Fintech (exp. 24.429) está «dictaminado» desde el 29 abr 2025 y su último movimiento es del 21 abr 2026; no es ley. [V] — [Delfino: expediente 24429](https://delfino.cr/asamblea/proyecto/24429). Una nota de marzo 2025 pregunta si Costa Rica se unirá a las finanzas abiertas y no cita ninguna norma. [V] — [Delfino](https://delfino.cr/2025/03/las-finanzas-abiertas-estan-transformando-el-sector-financiero-global). El presidente del BCCR (ago 2025) habló de fintech y competencia sin mencionar banca abierta. [V] — [La Nación](https://www.nacion.com/economia/presidente-del-bccr-banca-digital-fomentaria/3QD6IYLSGND63CLMFTRDYFQ3KU/story/)
- Las páginas del BCCR sobre servicios de SINPE a personas (SINPE Móvil, Pagos Inmediatos, etc.) no mencionan APIs ni canales para terceros. [V] — [BCCR: servicios a personas](https://www.bccr.fi.cr/cr/es/sistema-de-pagos/servicios-sinpe/servicios-dirigidos-a-personas.html)
- SINPE Móvil nuevo: el BCCR lo diseña para 2028 con código QR («de fijo tiene que haber»), analiza pago sin contacto y dijo «esperamos en menos tiempo, pero no quiero crear expectativas»; hay 20 fintech en el sistema. El texto no trae APIs ni notificaciones. [V] — [La Nación, 19 ago 2026](https://www.nacion.com/economia/sinpe-movil-cambiara-bccr-prepara-una-nueva/UN4SPSK2FVCQDFSRTD3ZVMP2YA/story/)
- El BCCR aclaró (26 ago 2025) que SINPE Móvil sigue igual y que los cambios son de factura electrónica; sin detalles de API. [V] — [Delfino](https://delfino.cr/2025/08/bccr-aclara-que-sinpe-movil-no-sufrira-cambios-en-su-funcionamiento-como-plataforma-de-pagos)

### Inferences
- [I] Hoy la única «API» para leer movimientos de otros bancos es el aviso que ya llega al teléfono: por eso el lector de notificaciones (Android) y los atajos de Mensaje/Correo (iPhone) son las rutas reales.
- [I] Para SINPE Móvil, la ley asegura dos avisos (SMS y correo) a cada lado, así que alguno llega. Cuál es el que llega a tiempo y con qué texto es lo que falta.
- [I] Una versión 2028 con QR puede cambiar los textos de los avisos y obligar a reescribir los lectores. Hay que poder actualizar los formatos sin pasar por la tienda (por ejemplo, un archivo de reglas firmado), o aceptar el ciclo de revisión.

### Gaps
- [NV] Texto de un SMS o de una notificación push de cualquier banco tico; hace falta la recolección de 5 personas × 3 mensajes de `A4` §9.
- [NV] Términos de BN Alertas Financieras, avisos de Davivienda, DAVIbank y Promerica: sin fuente abierta.
- [NV] Una norma o una hoja de ruta de finanzas abiertas del BCCR o la SUGEF: no la encontré en las páginas que abren. Un resumen del buscador (armor-aml.com, bloqueado) habla de una demanda de empresarios por una norma pendiente; no la pude abrir.
- [NV] Si agregadores como Belvo o Prometeo cubren Costa Rica; no lo encontré.
- [NV] La cuota Android/iOS: un resumen da 64/36 (jun 2026) y `A4` da 69/31 (set 2026), ambos por visitas web de StatCounter, que no abrió. Usá «cerca de dos tercios Android» solo como orden de magnitud.

## 6. Privacidad y confianza: hacerlo en el teléfono, qué mostrar y la ley

### Takeaway
Leer avisos del banco es lo más delicado que la app haría. Se vuelve defendible con tres cosas: todo se procesa en el teléfono, solo se leen apps de una lista, y nada entra al plan sin un toque. La Ley 8968 pesa mucho más si el aviso pasa por un servidor; el texto de la ley no lo pude abrir.

### Cited Findings
- Apple: lo que se procesa solo en el dispositivo «is not "collected"» y no se declara; y su lista de «Financial Info» incluye «salary, income, assets, debts». Google: igual para lo procesado en el teléfono. [V] — [Apple: App privacy details](https://developer.apple.com/app-store/app-privacy-details/), [Play: Data safety](https://support.google.com/googleplay/android-developer/answer/10787469)
- Reglas de Apple para una app nativa de finanzas: 3.2.1(viii) dice que las apps de «financial trading, investing, or money management» deben presentarse por la institución financiera que presta el servicio y tener «licensing and permissions»; 5.1.1(ix) pide entidad legal (no persona individual) para servicios en campos regulados «or that require sensitive user information». Guías actualizadas el 8 jun 2026. [V] — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Cuenta de Apple de organización: persona con autoridad legal, entidad legal, número D-U-N-S, sitio web y correo de la organización; US$99 al año. TestFlight: hasta 10.000 externos y 100 internos, el primer build externo se revisa, los builds duran 90 días. [V] — [Apple: enroll](https://developer.apple.com/programs/enroll/), [TestFlight](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview)
- Ejemplos de lo que se le muestra a la persona: PennyWise («Auto-capture is off by default», «Every captured transaction is a draft you approve, edit, or reject», «masked snippet… never stored»); Bluecoins (el lector solo mira notificaciones de bancos, según su guía, que no pude abrir). [V PennyWise] — [Ficha de PennyWise](https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise); [NV Bluecoins]
- Ley 8968, según un diario de 2017 (resumen, no el texto): quien guarda datos personales necesita el consentimiento del titular, «libre, específico, informado, inequívoco e individualizado»; hay que tener medidas mínimas de seguridad; la persona debe autorizar si sus datos se transfieren a terceros; PRODHAB inspecciona y sanciona. [V que el diario lo dice; NV como derecho vigente] — [La República, 2017](https://www.larepublica.net/noticia/el-tratamiento-de-datos-personales-en-costa-rica)
- Otros detalles de la ley que solo vi en resúmenes del buscador: consentimiento expreso por escrito físico o electrónico y revocable (art. 5), y el art. 2 que excluye las bases de datos de uso «exclusivamente interno, personal o doméstico» si no se venden ni comercializan. [NV]
- El economista jefe del BCCR sostiene que la información crediticia «no debe ser clasificada como dato sensible, sino como información de interés público» (SUGEF discrepa). [V, prensa] — [Teletica, 22 ago 2023](https://www.teletica.com/nacional/datos-crediticios-no-son-catalogados-como-sensibles-insiste-central-sobre-solicitud-a-sugef_341011)

### Inferences
- [I] Diseño: lista de paquetes permitidos; leer solo el texto necesario; extraer comercio, monto, moneda, fecha y últimos 4; **tirar el texto crudo** en el acto; nunca la base de datos de toda la bandeja. Un nombre de comercio puede revelar salud, religión o política (farmacia, clínica, iglesia): razón de más para no guardar texto.
- [I] Qué mostrar: una pantalla «Qué lee Homecoming y qué no» con las apps elegidas, los últimos avisos leídos (solo los campos), un interruptor para apagar, cómo quitar el permiso en Ajustes, y «Por confirmar» donde nada se anota solo. En Android el aviso previo al permiso va dentro de la app, antes de la pantalla del sistema. En iPhone no hay permiso: lo que hay es el atajo que la persona arma, y lo que el intent recibe es lo que Atajos le pasa.
- [I] Con app local y respaldo cifrado (6j) el análisis legal es el más simple posible: la persona usa su propia información en su propio teléfono. Con un buzón en el servidor, el servidor trata texto bancario en claro y entran consentimiento escrito, registro de la base y transferencia: pregunta para el abogado antes de la beta.
- [I] La regla 3.2.1(viii) de Apple es un riesgo real de revisión para una app de «money management» enviada por una persona o empresa que no es un banco. Hay apps así en la tienda (YNAB, Monarch, Copilot: las vi en las capturas de D3 de esta investigación, no las reabrí hoy), pero la regla existe y se puede preguntar a App Review antes de enviar.

### Gaps
- [NV] El texto de la Ley 8968 y su reglamento (prodhab.go.cr, sinalevi.go.cr y otros bloqueados): lo que sigue de ella es de segunda mano.
- [NV] Si hay que inscribir la base de datos en PRODHAB y qué significa «uso personal» cuando el desarrollador provee la app.
- [NV] Cómo trata Apple las apps de gestión de deudas bajo 3.2.1(viii).

## 7. Veredicto y camino recomendado por plataforma

### Takeaway
Una app nativa sí cambia la respuesta: desaparece el servidor intermedio, y el iPhone pasa de «tres toques con PWA» a «el atajo llama al intent». Aun así no se logra el «cero toques» de verdad (la confirmación se queda), ni SINPE Móvil por Wallet, y casi todo depende de textos reales que todavía no tenemos.

### Cited Findings
- Reglas que fijan el techo: las automatizaciones de iPhone las arma la persona (sin API) [V, sección 1]; Android da acceso a todas las notificaciones con un permiso especial [V, sección 4]; FinanceKit no cubre Costa Rica [V, sección 2]; la ley fija los avisos pero no hay API de terceros [V, sección 5].
- Distribución de la beta: TestFlight hasta 10.000 (cuenta de organización de Apple, US$99/año) y pista interna de Play hasta 100 personas. [V] — [TestFlight](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview), [Play: pistas](https://support.google.com/googleplay/android-developer/answer/9845334)
- Android fuera de Play: ajustes restringidos en Android 13+ y verificación de desarrolladores desde 2027. [V] — [A3-google-verificado.md](../../A3-google-verificado.md) filas 15–17

### Inferences
**Recomendación por plataforma** (tamaño relativo, no horas: sin un plan contra el código no doy horas; [I]).

| | iPhone | Android |
|---|---|---|
| Ruta principal | App Intent «Anotar pago» llamado por Atajos: primero **Mensaje** y **Correo** (SINPE y avisos de banco), luego **Transacción** (Apple Pay), luego **Notificación** (iOS 27) | `NotificationListenerService` con lista de paquetes: apps de bancos, app de mensajes, Gmail, Google Wallet |
| Qué captura | Apple Pay si el banco manda detalle; SMS y correos que el banco mande; recibos por compartir y OCR | Casi todo aviso que llegue al teléfono: push de banco, SMS, correo, Wallet |
| Qué no | Tarjeta física y SINPE si el banco no avisa por SMS o correo; moneda de Wallet; nada del pasado | Nada del pasado (solo lo que llega); textos truncados; lo que apaguen los fabricantes |
| Configuración de la persona | 10–25 toques por disparador, una vez, con guía y enlace de iCloud [I] | 1 pantalla de aviso + 1 permiso del sistema + quitar ahorro de batería |
| Esfuerzo | Intent: pequeño. Guías, pruebas en teléfonos reales y lector por banco: mediano | Servicio, lista, lector, duplicados y pantallas de privacidad: mediano. Declaraciones de Play: administrativo |
| Riesgo principal | Disparador de Wallet poco confiable (iOS 18+); regla 3.2.1(viii); cuenta de organización | Revisión de Play (sin caso público, ni a favor ni en contra); OEM; cambios de Android (OTP) |

- Orden sugerido [I]: (0) «Por confirmar» nativo con pegar, compartir y OCR local, en los dos sistemas (fruto seguro, no depende de nadie); (1) Android listener, que tiene la mayor cobertura por el mismo costo; (2) intent de iPhone con «Mensaje»/«Correo»; (3) «Transacción» solo como parte de «Tu mes» (la app no anota gastos todavía); (4) «Notificación» de iOS 27 cuando se pruebe.
- Un lector por banco se mantiene con **archivo de reglas** que se actualiza sin pasar por la tienda (cuidando que Play y Apple no lo vean como código descargado: son datos, no código [NV, no verifiqué la política]).
- Riesgos de la tienda: Apple (3.2.1(viii) y 5.1.1(ix), cuenta de organización); Google (declaración financiera, organización, aviso destacado). Cambios del sistema: iOS 18 ya rompió «Transacción»; Android 15 y 17 tocaron OTP. Cambios de formato de los bancos: el art. 18 fija el orden en tarjetas, pero no para SINPE; el SINPE de 2028 puede cambiar los textos.
- **Qué se puede prometer en la beta** [I]: «Homecoming lee, en tu teléfono, los avisos de los bancos de la lista y te propone el pago; vos confirmás con un toque»; «lo probamos con estos bancos»; «nada sale del teléfono». **No prometer**: cero toques, SINPE Móvil en iPhone, todos los bancos, importar el pasado, que funcione igual en cualquier teléfono.
- Pruebas de 5 minutos que cierran lo principal [I]: (a) iPhone: atajo «Transacción → Mostrar notificación con Comercio, Monto y Tarjeta», un pago real con Apple Pay con tarjeta tica, captura; (b) iPhone: atajo «Mensaje» con una frase del SMS de SINPE, «Mostrar notificación» con la entrada; (c) iPhone con iOS 27: «Notificación» de la app de tu banco, y ver si pide un toque; (d) en cada teléfono, capturas (con los números tapados) de las notificaciones de cada banco para pagos y SINPE.

### Gaps
- [NV] Todo lo anterior en un teléfono real; no se instaló ni probó nada.
- [NV] Si Google o Apple objetan el permiso o el intent en este uso; sin casos públicos.
- [NV] Si el archivo de reglas actualizable es aceptable para las dos tiendas.

## Evaluación de las fuentes

1. **developer.apple.com** (FinanceKit, documentación, WWDC, guías): primaria, fuerte. Dice qué existe y qué exige; no dice qué pasa en un teléfono. Para Costa Rica, solo por omisión.
2. **support.apple.com, guía de Atajos**: primaria. Explica el uso, no lo que cada disparador entrega.
3. **Foros de desarrolladores de Apple** (797233, 773797, 765516, 773745, 746889, 746890, 705659, 713012): mensajes de usuarios, con respuesta de DTS solo en uno. Muy útiles como evidencia de uso real; no son confirmación de Apple. Leí cada hilo con el lector de páginas (un resumen del contenido), porque el HTML crudo pide verificación; dos hilos (797233 y 773797) los vi además en pantalla con Chromium y coinciden.
4. **Fichas de la App Store y de Play** (Effective Expenses, Walletry, Bluecoins, FinArt, PennyWise, Kake, Auto Expense Tracker, apps de bancos): lo que el desarrollador dice de sí mismo; prueban que existe y está publicado, no cómo pasó la revisión. Las de Play las leí en HTML directo.
5. **support.google.com (Play Console Help) y developer.android.com**: primarias, fuertes. Leídas en HTML directo. Cambian seguido (hay avisos de cambios desde el 27 ene 2027).
6. **BCCR (reglamentos en PDF, página de servicios)**: primaria, la mejor para Costa Rica. Texto leído del PDF.
7. **Páginas y folletos de bancos** (Popular, BCR, BAC CR): primarias del emisor; el PDF de BAC `es-ni` es de otro país.
8. **Prensa** (La Nación, Delfino, Teletica, La República): secundaria; La Nación es la fuente del 2028. La República (2017) resume la ley sin ser el texto.
9. **Resúmenes del buscador**: solo [NV]; los usé para saber dónde mirar.
10. **Reportes propios anteriores** (`A1`–`A5`, `A2-apple-verificado`, `A3-google-verificado`): ya evaluados allí; corregí tres cosas (campos de «Transacción», nota 1.22.0 de finerd, el PDF de BAC de Nicaragua).

## Hosts bloqueados

Para la red de este entorno (los dos primeros grupos se bloquearon al leerlos; algunos abrían con `curl` y no con el lector, o al revés):
- **Leyes y reguladores ticos**: `prodhab.go.cr` (la ley 8968 y su reglamento), `sinalevi.go.cr`, `sutel.go.cr`, `micitt.go.cr`, `archivonacional.go.cr`, `tse.go.cr`, `pgr.go.cr`, `devmep.mep.go.cr`, `bufetedecostarica.com`, `pwc.com`, `consentstack.io`, `iapp.org`, `www.delfino.cr` (con www; sin www abrió), `proyectos.conare.ac.cr` y `d1qqtien6gys07.cloudfront.net` (texto del proyecto 24.429), `transparencia.munigoicoechea.go.cr`, `formatos.inamu.go.cr`, `scielo.sa.cr`, `bioethics.miami.edu`. Quería el texto de los arts. 2, 5, 9 y 10 de la Ley 8968 y la inscripción en PRODHAB.
- **Bancos**: `www.bncr.fi.cr` (503 al lector y bloqueado para `curl`; quería los términos de BN Alertas Financieras), `bncontrol.bncr.fi.cr`, `promerica.fi.cr`, `davivienda.cr`, `davibank.cr`.
- **Prensa y datos**: `crhoy.com`, `observador.cr`, `diarioextra.com`, `elmundo.cr`, `canaltech.com.br` (SINPE 2028 y Organizze), `gs.statcounter.com` (cuota por sistema y versión de iOS), `armor-aml.com` (estado de la ley Fintech), `fiskil.com` (banca abierta CR), `tilopay.com` (API de SINPE para empresas).
- **Apps y Atajos**: `help.finerd.ai`, `help.travel-spend.com`, `getfinny.app`, `www.idropnews.com`, `discussions.apple.com`, `ram.bluecoinsapp.com`, `new.bluecoinsapp.com`, `support.budgetbakers.com`, `apt.izzysoft.de`, `dontkillmyapp.com`, `onesignal.com`.
- **Google**: `developers.google.com` (verificación de ámbitos de Gmail y ML Kit) y `support.google.com` (bloqueado para el lector, abierto con `curl`).
- **Detrás de inicio de sesión**: el formulario de FinanceKit (`idmsa.apple.com`): no lo abrí.

## Imágenes de referencia

Carpeta: `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/` (JPG, todas ≤ 400 KB; recortes propios de páginas oficiales y de PDFs del BCCR, para consulta interna). Capturas hechas el 7 oct 2026 con Chromium; los resaltados naranja los puse yo.

| archivo | qué muestra | URL | fecha |
|---|---|---|---|
| `f8-financekit-requisitos-us-uk.jpg` | Requisitos y disponibilidad de FinanceKit (EE. UU., Reino Unido) y criterios de la app | https://developer.apple.com/financekit/ | 7 oct 2026 |
| `f8-atajos-transaccion-y-lista-sin-preguntar.jpg` | Guía de Atajos: «Transaction» solo ofrece «When I tap»; abajo, automatizaciones que corren sin preguntar (iOS 27) | https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/ios · https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios | 7 oct 2026 |
| `f8-foro-apple-merchant-amount-vacios.jpg` | Hilo 797233: intent con comercio vacío y monto 0.0; respuesta de DTS | https://developer.apple.com/forums/thread/797233 | 7 oct 2026 (hilo de ago–oct 2025) |
| `f8-foro-apple-appintent-solo-nombre.jpg` | Hilo 773797: el App Intent solo recibe el nombre; campos Card, Merchant, Amount, Name | https://developer.apple.com/forums/thread/773797 | 7 oct 2026 (hilo de feb 2025) |
| `f8-apple-guia-3-2-1-viii-money-management.jpg` | Regla 3.2.1(viii): apps de «money management» y la institución financiera | https://developer.apple.com/app-store/review/guidelines/ | 7 oct 2026 (guías del 8 jun 2026) |
| `f8-apple-filtro-sms-no-escribe-contenedor.jpg` | Filtro de mensajes: sin red y sin escribir en contenedores compartidos | https://developer.apple.com/documentation/identitylookup/sms-and-mms-message-filtering | 7 oct 2026 |
| `f8-play-aviso-destacado-consentimiento.jpg` | Play, Datos de usuario: requisitos de aviso destacado y consentimiento | https://support.google.com/googleplay/android-developer/answer/10144311 | 7 oct 2026 |
| `f8-play-sms-excepcion-money-management.jpg` | Play, SMS: fila «SMS-based money management» de la tabla de excepciones | https://support.google.com/googleplay/android-developer/answer/10208820 | 7 oct 2026 |
| `f8-play-accesibilidad-automatizacion-no-es-herramienta.jpg` | Play, Accesibilidad: las herramientas de automatización no son de accesibilidad; requisitos de aviso | https://support.google.com/googleplay/android-developer/answer/10964491 | 7 oct 2026 |
| `f8-android15-otp-notificaciones.jpg` | Android 15: los lectores de notificaciones no ven el contenido con OTP | https://developer.android.com/about/versions/15/behavior-changes-all | 7 oct 2026 |
| `f8-android17-sms-otp-tres-horas.jpg` | Android 17: SMS con OTP estándar demorados 3 horas | https://developer.android.com/about/versions/17/behavior-changes-17 | 7 oct 2026 |
| `f8-play-pennywise-borradores-notificaciones.jpg` | Ficha de Play de PennyWise: captura desde notificaciones y etiqueta de seguridad | https://play.google.com/store/apps/details?id=app.taaqat.expense_tracker_penny_wise | 7 oct 2026 (ficha del 18 set 2026) |
| `f8-bccr-tarjetas-art18-19.jpg` | Reglamento de Tarjetas de Pago, arts. 18–19: aviso de cada compra y canales | https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistemas-tarjetas-de-pago.pdf | 7 oct 2026 (ed. 6, 18/12/2025) |
| `f8-bccr-pagos-art38-39-y-100e.jpg` | Reglamento del Sistema de Pagos: arts. 38–39 y 100 e) (SMS y correo en SINPE Móvil) | https://www.bccr.fi.cr/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistema-pagos.pdf | 7 oct 2026 (ed. 24, 12/12/2025) |
| `f8-popular-notificaciones-tarjetas.jpg` | Banco Popular: compras por correo siempre y SMS en crédito | https://www.bancopopular.fi.cr/notificaciones-tarjetas | 7 oct 2026 |

No guardé ejemplos de un SMS ni de un push de banco tico: no hay ninguno público (ver sección 5).

## Cómo llegué aquí

- **Supuse** que Homecoming será una app nativa o una envoltura con módulos nativos, que el almacén sigue siendo local, y que Wilmer quiere captura con confirmación, no sin ella. Si el plan es 100 % nativo, el análisis de almacenamiento cambia poco.
- **Pesé más** lo que Apple y Google escriben (documentación y políticas) y las fichas de apps reales publicadas, sobre los resúmenes del buscador. Los hilos de foros pesan como evidencia de uso, no como garantía.
- **Dudo** de tres cosas: que los bancos ticos manden comercio y monto a Wallet; que Google acepte este permiso en una app de finanzas sin cuenta de organización; y la parte legal, porque no abrí el texto de la ley.
- **Sesgos**: me gustan las rutas que se pueden documentar (por eso Android sale con más certeza que iPhone); busqué activamente lo que frena (foros de fallas, reglas de Apple 3.2.1) para compensar. Corregí datos con una segunda lectura del HTML crudo: la versión de Effective Expenses es 2026.7.0 y no 2026.4.0 (como decía un resumen), y la mejora de «notificaciones de transacciones» del BN Móvil es la 98.2 (10 set), no la 98.1 que cita `A4`.
- **Skills**: ninguno aplicaba (notas de investigación en un archivo); usé el método del skill `deep-research`.
