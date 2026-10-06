# A3 · Lo que dice la ayuda oficial de Google (verificación)

6 oct 2026 (el reloj del entorno marcaba 6 oct, 04:07 UTC; noche del 5 en Costa Rica). Reviso las afirmaciones de `A3-android.md`, de su escéptico (`escepticos/A3-android.md`) y de `A-pagos-solos.md` que dependían de support.google.com, ahora que Wilmer abrió ese host. No cambio los informes: las correcciones van abajo, con el texto exacto.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.
Nada de esto se probó en un teléfono: **no comprobado en Android**. Leí cada página con curl (navegador de escritorio como User-Agent), en inglés (`hl=en`) y en español (`hl=es-419`) cuando Google tenía la traducción. Google dice que la versión en inglés es la oficial para hacer cumplir sus políticas [V 15633622].

## En corto

- **US$25 y 12 personas × 14 días: confirmados** [V]. La cuota es única y no acepta tarjetas prepago. La prueba cerrada aplica a cuentas **personales** creadas después del 13 nov 2023. Si alguien se sale y vuelve, sus 14 días empiezan de cero.
- **Dos requisitos nuevos que A3 no tenía.** Uno: la cuenta personal nueva tiene que verificar con la app Play Console que tiene **un Android físico** (sin root, Android 10 o más). Wilmer usa iPhone. Dos: Play pide cuenta de **organización** a quien da «productos y servicios financieros» (bancos, préstamos, inversión «y otros»). Eso exige número D-U-N-S y, en Costa Rica, documentos de una empresa inscrita [V]. Si un plan de deudas como Homecoming entra ahí: **no lo sé** [NV].
- **La declaración de funciones financieras tenía mal la fecha.** No es «desde el 30 oct 2025»: es desde el **31 ago 2023**. Toda app en Play la llena, también en prueba cerrada y también si no tiene funciones financieras [V].
- **SMS:** la excepción «SMS-based money management» existe [V]. Pero es **temporal**, solo vale si no hay otra forma de dar la función, y la revisión «puede tardar varias semanas». Una app de presupuesto no puede sacar el historial de SMS personales [V].
- **Notificaciones:** Play **no tiene** una sección propia del acceso a notificaciones, ni en la política vigente ni en la que rige desde el 27 ene 2027. La lista de «usos permitidos» que A3 traía del buscador no aparece. Lo que sí dice Play: cuenta como software espía «una app que roba información de las notificaciones de otras apps» [V].
- **Verificación fuera de Play: confirmada en una segunda fuente**, la ayuda del Android Developer Console. Desde el 30 set 2026 solo se verifican instalaciones desde tiendas participantes (Google Play, Galaxy Store y otras cinco). Se amplía a todo el mundo en 2027. ADB sigue. La cuenta gratis de distribución limitada sirve para 20 teléfonos, pero **cada teléfono se autoriza** con un código que se genera en ese teléfono [V].
- **Hallazgo que toca la recomendación de A3:** la ayuda de Mensajes de Google dice que «Reenviar» manda el mensaje «a otros contactos o grupos» y que «Copiar» lo pasa al portapapeles. No habla de compartir a otras apps. El camino «mantener el SMS → Compartir → Homecoming» queda **sin confirmar** en Google Mensajes [V lo que dice la ayuda; NV que exista otra vía]. «Copiar → Pegar» sí está confirmado.
- **Google Wallet en Costa Rica:** hay pago sin contacto, y la ayuda lista 18 entidades ticas. Wallet avisa cada pago con una «notificación de compra» que se puede apagar. Los comercios no siempre mandan todos los detalles. La ayuda **no dice qué texto trae la notificación** [V; NV el texto].
- **Compartir a una app web instalada:** support.google.com no habla de Share Target. La ayuda de Chrome sí separa «Instalar» de «Crear acceso directo» y dice que los accesos directos con el logo de Chrome abren en Chrome [V]. Lo de Share Target sigue apoyado en web.dev y MDN, como en A3.

## Tabla, afirmación por afirmación

«Dónde» usa el número de línea de hoy. «Esc.» es el escéptico de A3.

| # | Lo que decía (dónde) | Marca vieja | Lo que dice Google (cita corta y URL) | Marca nueva |
|---|---|---|---|---|
| 1 | Play cobra US$25 de registro, una vez (A3 l.16 y l.146; A-pagos l.15 y l.63; Esc.: «confirmada solo de rebote») | [V] de rebote (FAQ de Android) · [V parcial, R] | «There is a US$25 one-time registration fee» · «Prepaid cards are not accepted.» Español: «Existe una tarifa de registro única de USD 25». https://support.google.com/googleplay/android-developer/answer/6112435?hl=en | **[V]** directa |
| 2 | Cuentas personales creadas después del 13 nov 2023: prueba cerrada con 12 personas durante 14 días seguidos (A3 l.16 y l.147; A-pagos l.15 y l.63; Esc.: «no pude verificar») | [R] | «must run a closed test for their app with a minimum of 12 testers who have been opted in continuously for at least 14 days». Español: «un mínimo de 12 verificadores que hayan aceptado participar de forma continua durante al menos 14 días». https://support.google.com/googleplay/android-developer/answer/14151465?hl=en | **[V]** |
| 3 | «Eran 20; bajó a 12 en dic 2024» (A3 l.147) | [R] | La ayuda solo da la regla de hoy; no cuenta la historia. | [R], sin cambio |
| 4 | (Nuevo) Salirse reinicia los 14 días; la revisión de producción tarda poco | — | «If a tester opts out and opts back in later, the 14 days must be consecutive» · «Review usually takes seven days or less, but can occasionally take longer.» (misma URL que la fila 2) | [V] |
| 5 | (Nuevo) Hay que tener un Android físico para la cuenta personal | — | «verify that they have access to a real Android mobile device using the Play Console mobile app» · «any non-rooted physical Android mobile device that runs at least the Android 10 operating system». https://support.google.com/googleplay/android-developer/answer/14316361?hl=en | [V] |
| 6 | (Nuevo) Cuenta de organización para servicios financieros | — | «You should choose an organization account if you provide any of the following services: Financial products and services, including but not limited to banking, loans, stock trading, investment funds…» (el español dice «**Debes** elegir»). https://support.google.com/googleplay/android-developer/answer/13634885?hl=en · Definición: «financial products and services to be those related to the management or investment of money». https://support.google.com/googleplay/android-developer/answer/9876821?hl=en · Anuncio del 17 jul 2024: «We're requiring developers providing the following services to register as an Organization: financial products and services…». https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en | [V] la regla · [I] que un plan de deudas «se relaciona con el manejo del dinero» · **[NV] si Play se la aplica a Homecoming** |
| 7 | (Nuevo) Qué pide una organización en Costa Rica | — | Organizaciones: «Certificate of incorporation or registration · Extract from commercial register · Business license · Tax certificate» más cédula o pasaporte del representante. Personas: «Costa Rican government-issued photo ID and proof of address». https://support.google.com/googleplay/android-developer/answer/15633622?hl=en&co=GENIE.CountryCode%3DCR · D-U-N-S: gratis; «The process can take up to 28 days». https://support.google.com/android-developer-console/answer/16561738?hl=en | [V] |
| 8 | «Desde el 30 oct 2025 toda app debe llenar la declaración de funciones financieras» (A3 l.142; Esc.: «no pude verificar») | [R] | «Developers are required to complete the Financial features declaration … by August 31, 2023» · «Even developers with apps that do not offer any financial features must complete this form» · incluye «apps on closed testing, open testing, or production tracks». https://support.google.com/googleplay/android-developer/answer/13849271?hl=en | **Refutada la fecha** → [V] 31 ago 2023 |
| 9 | Leer SMS está prohibido salvo excepciones (A3 l.16 y l.140; «casi prohibido» en A-pagos l.15 y l.63) | [V parcial] · [V/R] | «Only access Call Log or SMS permissions when your app falls within permitted uses and only to enable your app's critical core functionality.» https://support.google.com/googleplay/android-developer/answer/10208820?hl=en | [V] |
| 10 | Excepción «SMS-based money management — apps that track and manage budget», con formulario y revisión (A3 l.140) | [R] | «SMS-based money management · For example, apps that track and manage budget · READ_SMS, RECEIVE_MMS, RECEIVE_SMS, RECEIVE_WAP_PUSH» (sin SEND_SMS) · «Google Play may provide a temporary exception … when … there's currently no alternative method to provide the core functionality.» Español: «excepción temporal», «Administración de dinero a través de SMS». (misma URL que la fila 9) · La revisión «may require up to several weeks to process». https://support.google.com/googleplay/android-developer/answer/9214102?hl=en | [V], con dos matices: es temporal y exige que no haya alternativa |
| 11 | (Nuevo) Límite aun con la excepción | — | «personal loans or budgeting apps may not exfiltrate or share non-financial or personal SMS history of a user.» (misma URL que la fila 9) | [V] |
| 12 | «Tasker fue aprobado por Google para usar SMS (excepción para automatizadores)» (A3 l.105) | [R] | La política sí tiene la categoría: «Device automation · Apps that enable the user to automate repetitive actions across multiple areas of the OS, based on one or more conditions (triggers) set by the user». (misma URL que la fila 9) | [V] la categoría · [R] que Tasker la tenga aprobada |
| 13 | «La política nueva de Permissions and APIs that Access Sensitive Information lista usos permitidos del acceso a notificaciones (relojes, agrupar, mostrarlas en otra interfaz)» (A3 l.141; Esc.: «no pude verificar») | [R; NV] | Ninguna sección trata el acceso a notificaciones: ni la vigente https://support.google.com/googleplay/android-developer/answer/9888170?hl=en ni la vista previa que rige desde el 27 ene 2027 https://support.google.com/googleplay/android-developer/answer/16909972?hl=en. Lo que sí hay: «An application that steals information from other apps' notifications» como ejemplo de software espía. https://support.google.com/googleplay/android-developer/answer/14745000?hl=en | [V] que **no está** en esas páginas · [NV] de dónde salió la lista del resumen; no usarla |
| 14 | «Google revisa que sea función central» al leer notificaciones (A3 l.16) | [R] | La regla de «critical core functionality» está escrita para SMS y registro de llamadas (fila 9), no para notificaciones. | [I] para notificaciones |
| 15 | Android 13+: «Restricted setting» bloquea el acceso a notificaciones de apps de fuera de una tienda hasta desbloquearlo en la info de la app (A3 l.111) | [R] | «some device settings may be restricted when you install an app» · «Some of these steps work only on Android 13 and up» · pasos: Ajustes → Apps → la app → «Más» → «Permitir configuración restringida». https://support.google.com/android/answer/12623953?hl=en | [V] que existe y cómo se desbloquea · [R] que toque justo el acceso a notificaciones y solo a apps de fuera de una tienda (la ayuda no lo dice) |
| 16 | Fuera de Play: desde el 30 set 2026 solo instalaciones desde ciertas tiendas en Brasil, Indonesia, Singapur y Tailandia; APK suelto y ADB todavía no; 2027 en todo el mundo (A3 l.148, ya corregida por el Esc.) | [V] developer.android.com | «Effective September 30, 2026, these new developer verification protections will go live for users in Indonesia, Singapore, and Thailand. To support the introduction of developer verification in these four countries, the system will start by verifying app installations from the following app stores: Google (Google Play) … Samsung (Galaxy Store) …» · «Verification capability will be expanded globally for all apps on certified Android devices in 2027.» · «can still use Android Debug Bridge (ADB)». https://support.google.com/android-developer-console/answer/16561738?hl=en · Ojo: esa página nombra tres países y dice «four»; la línea de tiempo de https://developer.android.com/developer-verification nombra Brasil. | **[V]**, dos fuentes de Google |
| 17 | Distribución limitada: gratis, hasta 20 dispositivos, sin cédula; la completa cuesta US$25 (A3 l.148; Esc.: confirmada) | [V] | «distribute your apps on up to 20 authorized devices» · «you do not need to provide a government ID» · pide «2-Step verification» y «Google payments profile» · «You can only register new package names» · «Shared authorization links expire in 7 days». https://support.google.com/android-developer-console/answer/17131204?hl=en · «You can't change your plan once your Android Developer Console account has been created.» https://support.google.com/android-developer-console/answer/16640817?hl=en · «The $25 fee for a full distribution…» (URL de la fila 16) | [V], con un paso de más: autorizar cada teléfono |
| 18 | «SMS desde Google Mensajes: mantener presionado → Reenviar abre la hoja de compartir de Android; también está Copiar» (A3 l.45 y tabla l.164; A-pagos tabla l.60) | [R 9to5google] | «Forward: Share the selected message with other contacts or groups.» · «Copy: Duplicate the entire message to your clipboard.» Español: «Reenviar: Comparte el mensaje seleccionado con otros contactos o grupos.» https://support.google.com/messages/answer/17499346?hl=en · «Tap and hold a message. Tap More Forward. Choose your contact. Tap Send.» https://support.google.com/messages/answer/6080324?hl=en | [V] lo que dice la ayuda · **[NV] que «Reenviar» abra la hoja de Android**; la ayuda describe otra cosa |
| 19 | Una notificación del banco no se puede compartir desde la cortina (A3 l.10 y l.47) | [I] | La ayuda de notificaciones de Android habla de posponer e historial; no menciona compartir ni copiar. https://support.google.com/android/answer/9079661?hl=en | [I], sin cambio (la ayuda no lo contradice; tampoco lo prueba) |
| 20 | finerd en Android crea transacciones desde las notificaciones de pago de Google Wallet (A-pagos l.30) | [V] Play · [I] el permiso | «When you make a transaction with the Google Wallet, you may get a notification on your phone» · «Turn purchase notifications on or off» · «Sometimes merchants do not share all purchase details with Google Wallet» · «Transaction details may include the method and device used for payment». Español (parece más vieja): «recibes una notificación de compra que indica que tienes una transacción nueva. Para obtener los detalles de la transacción, presiona la notificación.» https://support.google.com/wallet/answer/12059878?hl=en | [V] que la notificación existe y se puede apagar · **[NV] qué texto trae** (comercio, monto) |
| 21 | (Nuevo) Qué datos guarda Wallet de cada pago | — | En el sitio de Wallet se busca por «Business name · Transaction amount · Transaction date or time period · Category». https://support.google.com/wallet/answer/13623624?hl=en | [V] la búsqueda · [I] que esos datos están en cada transacción |
| 22 | (Nuevo) Wallet en Costa Rica | — | Con Costa Rica elegida: «Your country supports tap to pay on phones, smartwatches with Wear OS, and Fitbit devices.» (con Afganistán esa sección no sale). https://support.google.com/wallet/answer/12060037?hl=en&co=ADWORDS.BillingCountryCode%3DCR · Entidades: BAC Credomatic; Banco BCT; Banco de Costa Rica (BCR); Banco Davivienda; Banco Lafise; Banco Nacional de Costa Rica; Banco Popular y de Desarrollo Comunal; Banco Promerica de Costa Rica; BD Finance Costa Rica; Cooperativa Alianza de Pérez Zeledón; Cooperativa Ande N° 1; Cooperativa Nacional de Educadores; Credix World; Financiera Monge; Gente más Gente; Grupo Financiero BNS de Costa Rica; Grupo Mutual Alajuela; Scotiabank de Costa Rica (18). https://support.google.com/wallet/answer/12059326?hl=en&co=GENIE.CountryCode%3DCR · «Your bank decides if its cards work with Google Wallet.» | [V] |
| 23 | Share Target solo con WebAPK; un acceso directo no aparece en Compartir (A3 l.10) | [V] MDN y web.dev · [I] el resto | La ayuda de Chrome separa «Más → Instalar y crear acceso directo → Instalar» de «→ Crear acceso directo», y dice: «Shortcuts with Chrome logo will open in Chrome.» Español: «Los accesos directos con el logotipo de Chrome se abrirán en Chrome.» https://support.google.com/chrome/answer/15085120?hl=en&co=GENIE.Platform%3DAndroid · https://support.google.com/chrome/answer/9658361?hl=en&co=GENIE.Platform%3DAndroid · No dice nada de compartir. | Sin cambio · [V] la diferencia entre instalar y acceso directo |
| 24 | Paso 1 de las pruebas: si aparece en Ajustes → Apps, es WebAPK (A3 l.181) | [I] | Para desinstalar una app web: «Settings Apps See all apps … Uninstall». (URL 9658361, fila 23) | [V] que la app web instalada aparece en Ajustes → Apps |

## Lo que faltó

- **Qué texto trae la notificación de compra de Wallet.** La ayuda no lo dice. Hace falta un Android con Wallet y una tarjeta tica, o una captura. [NV]
- **Si Play cuenta un plan de deudas como «productos y servicios financieros».** La regla existe; su alcance para una app que no mueve plata no está escrito. Es pregunta para el abogado o para el soporte de Play, antes de crear cualquier cuenta. [NV]
- **Si Google Mensajes tiene un «Compartir» a otras apps.** La ayuda describe «Reenviar» a contactos y «Copiar». Que la ayuda no lo nombre no prueba que no exista. Se cierra en dos minutos con un Android (paso 2 de las pruebas de A3). [NV]
- **La historia de 20 → 12 personas.** No está en la ayuda. [R]
- **Si Tasker tiene la excepción de SMS.** La categoría existe; que Tasker la tenga, no lo dice Google. [R]
- **Share Target y WebAPK:** support.google.com no los trata. Siguen con las fuentes de A3 (web.dev, MDN, Chromium).
- **Mensajes de Samsung:** es de Samsung, no de Google; no está aquí.
- **Gmail y la auditoría CASA** (A-pagos §4): fuera de este encargo; no lo revisé.
- **Fechas de las páginas:** la ayuda de Google no trae la fecha de actualización en el HTML que bajé. Cito todo como leído el 6 oct.
- La ayuda del Android Developer Console no tiene versión en español (con `hl=es-419` sale en inglés). La ayuda de Wallet en español es distinta de la inglesa (más vieja, sin la advertencia de los comercios); me quedo con la inglesa.
- No guardé imágenes: el encargo no indicó nombre, y el texto citado alcanza.

## Correcciones concretas

Cada «texto exacto» aparece **una sola vez** en su archivo. Lo comprobé con un script (`unicos.py`, en el scratchpad de esta sesión) que cuenta cada texto. Lo hice fallar a propósito con un texto repetido (`[V]` aparece 15 veces en A3): marcó FALLA. Las 22 de abajo dieron 1.

*Nota del 6 oct: los bloques «Texto exacto/Texto nuevo» de abajo son la historia de cada corrección. Citan frases viejas («3–4 toques») como el texto que había que reemplazar; ya están superados por la regla de toques (Android: 4, o 5 si hay que elegir la deuda, contando el de confirmar) y por la nota de que «Reenviar» va a contactos y no es un camino. No son afirmaciones vigentes.*

### En `A3-android.md`

1. **Línea 16 (Lo esencial, app nativa).**
   Texto exacto: «Cuenta de Google Play US$25 una vez; cuentas personales nuevas necesitan **12 personas probando 14 días** antes de publicar. Leer SMS está prohibido salvo excepciones (hay una para «manejo de plata por SMS») con formulario; leer notificaciones pide «acceso a notificaciones» y Google revisa que sea función central. [V parcial, R el resto]»
   Texto nuevo: «Cuenta de Google Play US$25 una vez; las cuentas personales creadas después del 13 nov 2023 necesitan **12 personas probando 14 días seguidos** y verificar un Android físico (Android 10 o más) antes de publicar. Ojo: Play pide cuenta de **organización** (número D-U-N-S y documentos de empresa) a quien da «productos y servicios financieros»; si un plan de deudas entra ahí, no lo sé. Leer SMS está prohibido salvo excepciones temporales (hay una para «manejo de plata por SMS») con formulario y una revisión que puede tardar semanas; leer notificaciones pide «acceso a notificaciones»; Play no tiene reglas propias para eso, pero cuenta como software espía robar información de las notificaciones de otras apps. [V ayuda de Play, 6 oct; NV si Homecoming cuenta como servicio financiero]»

2. **Línea 45 (§1, SMS desde Google Mensajes).**
   Texto exacto: «**SMS desde Google Mensajes:** mantener presionado el mensaje → «Reenviar» (o los tres puntos) abre la hoja de compartir de Android; también está «Copiar». [R 9to5google, 2026-10-01]»
   Texto nuevo: «**SMS desde Google Mensajes:** mantener presionado el mensaje muestra «Reenviar» y «Copiar». Según la ayuda de Google, «Reenviar» comparte el mensaje «con otros contactos o grupos» (se elige un contacto y se envía) y «Copiar» lo pasa al portapapeles; no menciona la hoja de compartir de Android. [V ayuda de Mensajes de Google, 6 oct] Si hay un «Compartir» que lleve a otras apps: [NV], probar en un Android.»

3. **Línea 105 (tabla de automatizadores, Tasker).**
   Texto exacto: «Tasker fue aprobado por Google para usar SMS (excepción para automatizadores) [R XDA, Android Authority]»
   Texto nuevo: «la política de Play tiene una excepción de SMS para «Device automation» [V ayuda de Play]; que Tasker la tenga aprobada: [R XDA, Android Authority]»

4. **Línea 111 (Android 13+, configuración restringida).**
   Texto exacto: «el acceso a notificaciones queda bloqueado («Restricted setting») hasta que la persona lo desbloquee en la info de la app. MacroDroid y Tasker desde Play no tienen ese problema. [R]»
   Texto nuevo: «el acceso a notificaciones queda bloqueado («Restricted setting») hasta que la persona lo desbloquee en la info de la app (Ajustes → Apps → la app → Más → «Permitir configuración restringida», Android 13 o más [V ayuda de Android]). Que toque justo el acceso a notificaciones y solo a apps de fuera de una tienda: la ayuda no lo dice [R]. MacroDroid y Tasker desde Play no tienen ese problema. [R]»

5. **Línea 140 (§4, excepción de SMS).**
   Texto exacto: «Entre las excepciones aparece «SMS-based money management — apps that track and manage budget», con un formulario de declaración y revisión. [R; support.google.com bloqueado]»
   Texto nuevo: «Entre las excepciones aparece «SMS-based money management» («For example, apps that track and manage budget»), con permiso para leer y recibir SMS pero no para mandarlos. Es una excepción **temporal**, solo si «there's currently no alternative method to provide the core functionality», con el formulario de declaración de permisos y una revisión que «may require up to several weeks». Aun con la excepción, una app de presupuesto no puede sacar ni compartir el historial de SMS personales o que no sean financieros. [V ayuda de Play, 6 oct]»

6. **Línea 141 (§4, notificaciones en Play).**
   Texto exacto: «**Notificaciones en Play:** la política nueva de «Permissions and APIs that Access Sensitive Information» lista usos permitidos del acceso a notificaciones (relojes, agrupar notificaciones, mostrarlas en otra interfaz). Si «anotar gastos desde avisos del banco» entra: **no lo sé**. [R; NV]»
   Texto nuevo: «**Notificaciones en Play:** la política «Permissions and APIs that Access Sensitive Information» no tiene una sección del acceso a notificaciones, ni la vigente ni la vista previa que rige desde el 27 ene 2027; la lista de usos permitidos (relojes, agrupar, mostrarlas en otra interfaz) que traía el resumen no está ahí. [V ayuda de Play, 6 oct; NV de dónde salió el resumen] Lo que sí dice Play: cuenta como software espía «An application that steals information from other apps' notifications», y el acceso a datos sensibles pide aviso destacado y consentimiento. [V] Si «anotar gastos desde avisos del banco» pasa la revisión: **no lo sé**. [NV]»

7. **Línea 142 (§4, declaración de funciones financieras).**
   Texto exacto: «Desde el 30 oct 2025 toda app debe llenar la «declaración de funciones financieras» en Play Console. [R]»
   Texto nuevo: «Desde el 31 ago 2023 toda app en Play debe llenar la «declaración de funciones financieras» en Play Console, también en prueba cerrada y también si no tiene funciones financieras. [V ayuda de Play, 6 oct; la fecha del 30 oct 2025 era un error]»

8. **Línea 146 (§4, cuota).**
   Texto exacto: «Play cobra **US$25** de registro, una vez. [V, citado en la FAQ de verificación de Android: «similar to Play's $25 registration fee»]»
   Texto nuevo: «Play cobra **US$25** de registro, una vez; no acepta tarjetas prepago. [V ayuda de Play, «Get started with Play Console», 6 oct]»

9. **Línea 147 (§4, prueba cerrada).**
   Texto exacto: «Cuentas personales creadas después del 13 nov 2023: **prueba cerrada con 12 personas durante 14 días seguidos** antes de pedir acceso a producción (eran 20; bajó a 12 en dic 2024). [R; support.google.com bloqueado]»
   Texto nuevo: «Cuentas personales creadas después del 13 nov 2023: **prueba cerrada con 12 personas durante 14 días seguidos** antes de pedir acceso a producción; si alguien se sale y vuelve, sus 14 días empiezan de cero; la revisión «usually takes seven days or less». Además, verificar con la app Play Console un Android físico, sin root, con Android 10 o más (Wilmer usa iPhone). [V ayuda de Play, 6 oct] Que antes eran 20: [R]. Ojo: Play pide cuenta de **organización** a quien da «productos y servicios financieros» (bancos, préstamos, inversión «y otros»), con número D-U-N-S y documentos de una empresa inscrita [V]; si un plan de deudas entra: [NV]. Con cuenta de organización la prueba de 12 × 14 no aplicaría, porque es para cuentas personales [I].»

10. **Línea 148 (§4, distribución limitada; solo la última frase).**
    Texto exacto: «Para una beta de 5–20 personas, la limitada alcanza. [I]»
    Texto nuevo: «La ayuda del Android Developer Console agrega: pide verificación en dos pasos y perfil de pagos de Google (nombre legal y dirección), solo sirve con nombres de paquete nuevos, **cada teléfono se autoriza** con un código que se genera en ese teléfono (el enlace para hacerlo vence a los 7 días y la persona confirma que conoce al desarrollador), y el plan no se cambia después. [V ayuda de Android Developer Console, 6 oct] Para una beta de 5–20 personas, la limitada alcanza, con ese paso de más por persona. [I]»

11. **Línea 164 (tabla §5, Web Share Target por GET).**
    Texto exacto: «| 3–4 toques: mantener SMS, Reenviar, Homecoming |»
    Texto nuevo: «| 3–4 toques: mantener SMS, Reenviar, Homecoming (si Google Mensajes ofrece compartir a otras apps: la ayuda dice que «Reenviar» va a contactos [V]; el resto [NV]) |»

12. **Línea 172 (tabla §5, TWA + NotificationListenerService).**
    Texto exacto: «| Alto: código Android, US$25, 12 personas × 14 días | [V] API; [R] política |»
    Texto nuevo: «| Alto: código Android, US$25, 12 personas × 14 días y un Android físico (cuenta personal) o D-U-N-S (cuenta de organización) | [V] API; [V] cuota y prueba; [NV] si Play acepta leer avisos del banco |»

13. **Línea 173 (tabla §5, app nativa con SMS).**
    Texto exacto: «| Baja en Play: exige formulario y excepción «money management» | Igual | Alto | [R] |»
    Texto nuevo: «| Baja en Play: exige formulario, la excepción temporal «SMS-based money management» y que no haya otra forma | Igual | Alto | [V] política |»

14. **Línea 212 (Fuentes evaluadas, n.º 17).**
    Texto exacto: «Primaria de Google, pero **solo resumen** (bloqueado).»
    Texto nuevo: «Primaria de Google. **Abierta el 6 oct** (ver `A3-google-verificado.md`).»

15. **Línea 219 (Hosts bloqueados).**
    Texto exacto: «- support.google.com (política de Play, SMS, prueba cerrada) → [R]»
    Texto nuevo: «- support.google.com (política de Play, SMS, prueba cerrada) → abierto el 6 oct; lo verificado está en `A3-google-verificado.md`»

16. **Lo que no sé (agregar dos líneas después de esta).**
    Texto exacto: «- Si Google Play acepta el acceso a notificaciones para «anotar gastos desde avisos del banco».»
    Texto nuevo: «- Si Google Play acepta el acceso a notificaciones para «anotar gastos desde avisos del banco».
    - Si Play cuenta un plan de deudas como «productos y servicios financieros» (cuenta de organización, D-U-N-S).
    - Si Google Mensajes deja compartir un SMS a otra app (la ayuda solo trae «Reenviar» a contactos y «Copiar»).»

### En `A-pagos-solos.md`

1. **Línea 15 (§0, punto 9).**
   Texto exacto: «o con una app nativa (TWA + lector de notificaciones; Google Play, US$25, prueba cerrada con 12 personas; leer SMS casi prohibido). No es para el barbero. [V/R A3]»
   Texto nuevo: «o con una app nativa (TWA + lector de notificaciones; Google Play, US$25; con cuenta personal, prueba cerrada con 12 personas durante 14 días y un Android físico para verificar; una app de finanzas quizá tenga que ir como organización, con D-U-N-S; leer SMS solo con una excepción temporal que Google revisa). No es para el barbero. [V ayuda de Play, 6 oct; NV si Homecoming cuenta como servicio financiero]»

2. **Línea 30 (§1, fila Android).**
   Texto exacto: «| Android | «Google Wallet: transactions are now created automatically from Google Wallet payment notifications» (2 oct 2026): lee la notificación con permiso de acceso a notificaciones | [V] Play; [I] el permiso |»
   Texto nuevo: «| Android | «Google Wallet: transactions are now created automatically from Google Wallet payment notifications» (2 oct 2026): lee la notificación con permiso de acceso a notificaciones. Wallet avisa los pagos sin contacto con una «notificación de compra» que la persona puede apagar; los detalles «may include the method and device used for payment» y «Sometimes merchants do not share all purchase details». Costa Rica tiene pago sin contacto con Wallet: la ayuda lista 18 entidades (BAC Credomatic, BCR, BN, Popular, Promerica, Davivienda, BCT, Lafise, Scotiabank, cooperativas y financieras) | [V] Play; [V] ayuda de Wallet, 6 oct; [I] el permiso; [NV] qué texto trae la notificación y si la función de finerd anda con bancos ticos |»

3. **Línea 60 (§3, Web Share Target).**
   Texto exacto: «| 3–4: mantener el mensaje, Compartir, Homecoming |»
   Texto nuevo: «| 3–4: mantener el mensaje, Compartir, Homecoming (en Google Mensajes la ayuda solo trae «Reenviar» a contactos y «Copiar» [V]; si hay un «Compartir» a otras apps: [NV]) |»

4. **Línea 63 (§3, TWA + lector de notificaciones).**
   Texto exacto: «Google Play US$25, 12 personas × 14 días, política de notificaciones [NV]; SMS casi prohibido; otro producto que mantener [V/R]»
   Texto nuevo: «Google Play US$25 y, con cuenta personal, 12 personas × 14 días y un Android físico [V]; quizá cuenta de organización por ser de finanzas [NV]; Play no tiene reglas propias del acceso a notificaciones, solo la de software espía [V]; SMS solo con una excepción temporal revisada [V]; otro producto que mantener [I]»

5. **Línea 121 (Hosts bloqueados).**
   Texto exacto: «ayuda.baccredomatic.com, support.google.com, tasker, macrodroid (lista completa en A2, A3 y A4).»
   Texto nuevo: «ayuda.baccredomatic.com, tasker, macrodroid (lista completa en A2, A3 y A4). support.google.com se abrió el 6 oct: lo verificado está en `A3-google-verificado.md`.»

6. **Lo que no sé (agregar dos líneas después de esta).**
   Texto exacto: «- Si Netlify guarda la consulta de la URL en algún registro.»
   Texto nuevo: «- Si Netlify guarda la consulta de la URL en algún registro.
   - Si Google Mensajes deja compartir un SMS a otra app (la ayuda solo trae «Reenviar» a contactos y «Copiar»).
   - Si Play cuenta un plan de deudas como «productos y servicios financieros» (cuenta de organización).»

Nota para quien aplique: la recomendación de A3 («Share Target por GET con el service worker arreglado») no cambia de fondo, pero su camino principal (compartir el SMS desde Google Mensajes) queda en [NV]. Si la prueba en un Android da que no hay «Compartir», en Google Mensajes el camino real es «Copiar → Pegar», que ya está en la tabla.

## Fuentes evaluadas

Todas son de Google (support.google.com), primarias para lo que Google exige o hace. Interés: Google escribe sus propias reglas y las presenta como protección; no dicen cómo las aplica caso por caso. Ninguna página mostró su fecha de actualización en el HTML; las cito como leídas el 6 oct.

1. **Ayuda de Play Console, «App testing requirements for new personal developer accounts»** (14151465), en inglés y español. La mejor para 12 × 14. Abierta.
2. **«Get started with Play Console»** (6112435), en y es. Cuota de US$25, tarjetas, verificación de identidad. Abierta.
3. **«Device verification requirements for new developer accounts»** (14316361), en. Android físico. Abierta.
4. **«Choose a developer account type»** (13634885), en y es. Organización para servicios financieros. El inglés dice «should», el español «Debes». Abierta.
5. **Política «Financial Services»** (9876821), en. Definición de servicios financieros. Abierta.
6. **«Provide information for the Financial features declaration»** (13849271), en y es. Fecha del 31 ago 2023. Abierta.
7. **«Use of SMS or Call Log permission groups»** (10208820), en y es. Excepciones de SMS. Avisa un cambio del 27 ene 2027 que solo toca el registro de llamadas. Abierta.
8. **«Declare permissions for your app»** (9214102), en. Revisión de varias semanas. Abierta.
9. **«Permissions and APIs that Access Sensitive Information»** (9888170) y su **vista previa** (16909972), en. Para comprobar que no hay sección de notificaciones. Abiertas.
10. **«Understanding Google Play's Spyware policy»** (14745000), en. Notificaciones de otras apps. Abierta.
11. **Anuncios de políticas de Play** (13412212), en. Anuncio del 17 jul 2024 (organización). Abierta.
12. **«Google Play Developer Verification: Required documents by country and region»** (15633622), en, con Costa Rica elegida. Abierta.
13. **Páginas de Play sobre la verificación de Android** (16984799, 16761053, 16762390, 10788890), en. Solo hablan de registrar paquetes en Play; no dan fechas para el APK suelto. Abiertas.
14. **Ayuda del Android Developer Console**: «Understanding Android developer verification» (16561738), «Choose a distribution» (16640817), «Limited distribution accounts» (17131204), en (no hay español). Abiertas. La 16561738 tiene un error propio: tres países y «four».
15. **developer.android.com/developer-verification** (Google, para desarrolladores). Para contrastar la fila 16. Abierta (ver Hosts).
16. **Ayuda de Google Wallet**: «View transactions on the Google Wallet app» (12059878, en y es), «View transactions on the Google Wallet website» (13623624), «Supported countries for Google Wallet & tap to pay» (12060037, con Costa Rica y con Afganistán para comparar), «Find supported payment methods» (12059326, con Costa Rica, en y es). Abiertas. La lista de bancos la arma Google con lo que dicen los bancos; puede ir atrasada.
17. **Ayuda de Mensajes de Google**: «Touch and hold to access quick actions» (17499346, en y es) y «Send & read text & voice messages» (6080324, en y es). Abiertas. Describe la app de Google; los Samsung pueden traer Mensajes de Samsung.
18. **Ayuda de Android**: «Learn about restricted settings» (12623953, en y es) y «Control notifications on Android» (9079661, en). Abiertas.
19. **Ayuda de Chrome**: «Use web apps» (9658361, Android, iPhone; en y es) y «Create shortcuts for websites in Chrome» (15085120, Android; en y es). Abiertas.

## Hosts bloqueados

- `play.google.com` (`/console/about/`): 000 (el proxy respondió 403 al abrir el túnel). No se intentó otra vía.
- `support.google.com`: abierto; 200 en todas las páginas de arriba.
- `developer.android.com/developer-verification`: sin cookies da un bucle de redirecciones (302 a una página de inicio de sesión automático, hasta 50 saltos). Con un archivo de cookies, como hace cualquier navegador, respondió 200 y la página se leyó. No es un 403 ni un 000 del proxy; lo digo para que Wilmer juzgue si eso cuenta como rodear algo.

## Cómo llegué aquí

- **Supuestos:** que la ayuda en inglés manda cuando choca con la española (Google lo dice en 15633622); que una página que no menciona algo no prueba que no exista (por eso lo de Google Mensajes y lo de notificaciones quedan en [NV], no en «refutado»); que la página de Wallet con `co=...CR` muestra lo de Costa Rica (lo comprobé comparando con Afganistán: cambia la sección de pago sin contacto).
- **Qué pesé más:** lo que decide plata o camino para Wilmer. Por eso subí al principio el Android físico y la cuenta de organización, aunque nadie los preguntó. Después, lo que cambia la recomendación de A3: el «Reenviar» de Google Mensajes.
- **Dudas:** si Play trata a Homecoming como servicio financiero; la definición («management or investment of money») es amplia y no hay ejemplos de apps de presupuesto. Qué muestra la notificación de Wallet. La fecha: 6 oct UTC, reloj del contenedor; noche del 5 en Costa Rica.
- **Sesgos:** quería encontrar algo nuevo y lo encontré; pude darle más peso del que merece al requisito de organización, que en inglés dice «should». Como escéptico de mis propias fuentes, también pude ser duro con el [R] de 9to5google: la ayuda de Google puede ir atrasada respecto de la app.
- **Comprobaciones:** cada cita en inglés salió del texto bajado (las comparé con un script contra los archivos guardados). Las 22 correcciones se comprobaron como únicas, y el script se vio fallar con un texto repetido.
- **Skills:** revisé la lista; ninguno aplica a un informe en Markdown dentro del repo (no hay página, gráfico, documento de Office ni hoja de cálculo).
- **Revisión independiente (regla 12):** este informe **no pasó por `revisor-entrega`**: desde aquí no tengo cómo lanzar ese agente. Lo tiene que hacer quien dirige antes de mostrárselo a Wilmer.
