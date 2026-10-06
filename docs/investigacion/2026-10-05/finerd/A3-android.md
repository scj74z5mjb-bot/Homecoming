# A3 · Android: qué se puede sin app nativa y con ella

Fecha: 2026-10-05. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.
Nada de esto se probó en un Android real. Wilmer usa iPhone; todo lo de abajo es **no comprobado en Android** y, cuando toca Safari, **no comprobado en iPhone**.

## Lo esencial (1 minuto)

*Corregido el 5 oct con el veredicto del escéptico (`escepticos/A3-android.md`): Share Target no puede usar `#`; la verificación de desarrolladores fuera de Play; Samsung Internet como navegador por defecto; marcas [V]/[I] afinadas.*

*Verificado el 6 oct con fuentes que Wilmer abrió (A3-google-verificado.md): 16 cambios.*

- **Compartir a Homecoming se puede en Android sin app nativa**, con Web Share Target, si la app de origen ofrece «Compartir» a otras apps (Mensajes de Google: no confirmado; su ayuda solo trae «Reenviar» a contactos y «Copiar» [V]; ver §5). Y solo si la PWA quedó instalada «de verdad» (WebAPK): Chrome con servicios de Google o Samsung Internet en un Samsung. Firefox, Edge, Opera o Chrome sin servicios de Google (Huawei, por ejemplo) solo ponen un acceso directo y **no aparecen en Compartir**. [V MDN y web.dev que solo WebAPK recibe; V BCD para Firefox; I para Edge, Opera y Huawei; BCD dice que Opera Android sí lo soporta desde la 63, sin probar]
- Lo que llega al compartir un SMS es **solo texto** (campo `text`). El campo `url` llega vacío en Android. [V Chrome]
- **Una notificación del banco no se puede «compartir»** desde la cortina de notificaciones de Android. Habría que abrir el SMS en Mensajes (o la app del banco) y compartir desde ahí. Muchas apps de banco comparten el comprobante como **imagen**, no como texto. [I]
- **Riesgo de privacidad que ya existe en el código:** el `sw.js` de v7.55 pide la página a la red primero. Si el texto del banco viene en la dirección (`?text=…` o `?pegar=…`), **ese texto viaja a Netlify** antes de que la app lo lea. Choca con «todo vive en el teléfono». Se arregla en el service worker o usando `#` en vez de `?`. Vale igual para el Atajo de iPhone. [V del código; I la consecuencia]
- **Abrir una URL con el dato** sirve en Android aunque abra en una pestaña de Chrome y no en la PWA: la PWA instalada y Chrome **comparten el mismo almacenamiento** (localStorage incluido). [V web.dev] Que el enlace abra la PWA y no Chrome en Android 12 o más nuevo: **no lo sé** (ver punto 2). [NV] Ojo: eso vale si el navegador por defecto es Chrome. En un Samsung con Samsung Internet por defecto, el enlace abre ahí, con otro almacenamiento, y la PWA de Chrome no lo ve. [I] Probar.
- **Automático de verdad** (sin tocar nada) solo con un automatizador (MacroDroid, Tasker) o con una app nativa. Los automatizadores leen la notificación del banco con «acceso a notificaciones». Funcionan, pero **no son para gente común**: unos 14–18 toques de configuración (estimado, sin medir), permisos con advertencias del sistema, y en MacroDroid gratis máximo 5 macros con anuncios. [R los límites de MacroDroid ([V] Play); I los toques]
- **App nativa (TWA con Bubblewrap + un servicio que lee notificaciones):** posible. Cuenta de Google Play US$25 una vez; las cuentas personales creadas después del 13 nov 2023 necesitan **12 personas probando 14 días seguidos** y verificar un Android físico (Android 10 o más) antes de publicar. Ojo: Play pide cuenta de **organización** (número D-U-N-S y documentos de empresa) a quien da «productos y servicios financieros»; si un plan de deudas entra ahí, no lo sé. Leer SMS está prohibido salvo excepciones temporales (hay una para «manejo de plata por SMS») con formulario y una revisión que puede tardar semanas; leer notificaciones pide «acceso a notificaciones»; Play no tiene reglas propias para eso, pero cuenta como software espía robar información de las notificaciones de otras apps. [V ayuda de Play, 6 oct; NV si Homecoming cuenta como servicio financiero]
- Recomendación honesta: en Android, lo seguro hoy es copiar y pegar (4 toques, 5 si hay que elegir la deuda, contando el de confirmar). **Share Target por GET con el service worker arreglado** (Share Target no puede usar `#`; el `#` sirve solo para Atajo y automatizadores), o por POST atendido en el service worker, es lo único barato y con las promesas intactas, si Mensajes de Google ofrece «Compartir» a otras apps [NV]. Lo automático se deja para después de la beta, y solo si la gente lo pide.

---

## 1. Web Share Target

### Cómo se declara

En el manifiesto (`app/manifest.webmanifest`) va un `share_target`. Hay un solo `share_target` por manifiesto. [V Chrome]

```json
"share_target": {
  "action": "./",
  "method": "GET",
  "params": { "title": "title", "text": "text", "url": "url" }
}
```

- `method`: `GET` (por defecto) o `POST`. Con `GET`, el navegador abre una ventana en `action` con la consulta armada: `?title=…&text=…`. [V Chrome]
- `POST` exige `enctype`; para archivos, `multipart/form-data` y una lista `files` con `name` y `accept` (tipo y extensión). [V Chrome, MDN]
- Con `POST`, la página no puede leer los datos: el **service worker** los atrapa en `fetch`, saca `formData()` y responde con una redirección 303. [V Chrome, MDN]
- Requisito: la app tiene que cumplir los criterios de instalación de Chrome **y estar agregada a la pantalla de inicio** antes de que aparezca en Compartir. [V Chrome]
- Ojo de Chrome, textual: «on Android, the url field will be empty because it's not supported in Android's share system. Instead, URLs will often appear in the text field, or occasionally in the title field.» [V Chrome]

Las páginas de Chrome son viejas: la de Share Target es de 2019-11-08 y la de WebAPK de 2017-05-21. Lo confirmé con el código actual de Chromium (abajo). [V]

### Qué llega cuando se comparte un SMS o una notificación

- **SMS desde Google Mensajes:** mantener presionado el mensaje muestra «Reenviar» y «Copiar». Según la ayuda de Google, «Reenviar» comparte el mensaje «con otros contactos o grupos» (se elige un contacto y se envía) y «Copiar» lo pasa al portapapeles; no menciona la hoja de compartir de Android. [V ayuda de Mensajes de Google, 6 oct] Si hay un «Compartir» que lleve a otras apps: [NV], probar en un Android. Lo que llega a la PWA es el cuerpo del mensaje en `text`. [I, por cómo arma Chromium el intento `SEND` con `text/plain`]
- La plantilla del WebAPK en Chromium registra, por cada `share_target`, un `intent-filter` con `android.intent.action.SEND` y `text/plain` (o los tipos de archivo si se declaran). [V Chromium, `shell_apk/AndroidManifest.xml`]
- **Notificación del banco:** Android no trae botón «Compartir» en las notificaciones. Hay que abrir el SMS o la app. [I] Si la app del banco comparte el comprobante, casi siempre es una imagen; recibir imágenes obliga a `POST` + `multipart/form-data` y no sirve sin leer la imagen (OCR), que el informe 2026-09-28 ya descartó. [I]

### Qué haría `sw.js`

- **Con GET (recomendado):** nada nuevo para recibir. La navegación a `./?text=…` cae en la regla de `sw.js` que trata `/` como `./index.html`. [V código v7.55, línea 11]
- **El problema:** esa misma regla hace `fetch(r)` primero (red primero; la copia guardada sale a los 3 s). Es decir, la dirección completa, con el texto del SMS, **se pide a Netlify**. [V código v7.55, líneas 13–16] Si Netlify guarda la consulta en sus registros: no lo sé. [NV] Dos arreglos posibles, cada uno con su prueba que falle antes:
  1. En `sw.js`, si la navegación trae consulta, pedir a la red `./` sin consulta (o servir la copia guardada) y dejar la consulta solo para la página. [I]
  2. Que la página lea `location.hash` (`#pegar=…`): lo que va después de `#` no viaja en la petición HTTP. Sirve para el Atajo de iPhone y para MacroDroid/Tasker. **Share Target por GET no puede usar `#`**: siempre arma `?`. [I]
- Después de leer, la página debería borrar el texto de la dirección con `history.replaceState`, para que no quede en el historial. [I]
- **Con POST:** hoy `sw.js` deja pasar todo lo que no es GET (`if(r.method!=='GET'…)return;`), así que un POST iría a Netlify, que sirve archivos estáticos. Habría que atenderlo en el service worker. Más código y más riesgo; no vale la pena para texto. [V código; I la conclusión]

### WebAPK contra «agregar a inicio»

- web.dev: Share Target «is currently available on Android with WebAPK and ChromeOS, and it works only after the user has installed your PWA». [V web.dev learn/pwa/os-integration]
- MDN: en Android **solo** Chrome con servicios de Google (GMS) y Samsung Internet en Samsung instalan WebAPK. «Firefox, Edge, Opera, and other browsers including Chrome on devices where GMS is not present, instead add a browser-badged home-screen shortcut that opens the site in the browser.» [V MDN]
- Con acceso directo no hay `intent-filter`, entonces **no hay Share Target**. [I, consecuencia directa de lo anterior y de la plantilla de Chromium]

### Samsung Internet y Firefox

- Datos de compatibilidad de MDN (archivo crudo `manifests/webapp/share_target.json`): Chrome Android 76; Opera Android 63; **Samsung Internet: «mirror»** (copiado de Chrome, no probado aparte); **Firefox Android: no** («The property parses, but has no effect»); **WebView: no**; Safari iOS: no. Estado: experimental. [V BCD]
- Samsung Internet: un reporte abierto del 2026-04-10 dice que en Android 14+ la instalación de PWA desde Samsung Internet se bloquea con «Blocked dangerous app… built for an older version of Android», porque su servidor arma el WebAPK con un `targetSdkVersion` viejo. Sin respuesta de Samsung. [V GitHub SamsungInternet/support #123; es un reporte de un usuario, no confirmado por Samsung]
- Ojo: el resumen de la página de MDN que me dio la herramienta decía «WebView: sí». El archivo crudo dice que no. Me quedo con el crudo. [V]

---

## 2. WebAPK y enlaces

### ¿Los enlaces abren la PWA en vez de Chrome?

- web.dev (2017): al instalar, la PWA «will register a set of intent filters for all URLs within the scope of the app. When a user clicks on a link that is within the scope of the app, the app will be opened, rather than opening within a browser tab.» [V]
- Excepción documentada: escribir la dirección en la barra de Chrome abre Chrome, no la app. [V web.dev]
- El código actual de Chromium confirma el filtro: `<intent-filter android:autoVerify="true">` con `VIEW`, `DEFAULT`, `BROWSABLE` y el `https` + host + `pathPrefix` del alcance. [V Chromium]
- **Lo que no sé:** desde Android 12, «a generic web intent resolves to an activity in your app only if your app is approved for the specific domain… If your app isn't approved for the domain, the web intent resolves to the user's default browser app instead». [V Android 12, cambios de comportamiento] El WebAPK pide verificación automática (`autoVerify`), pero no encontré cómo la consigue un WebAPK (lo firma Google, con un nombre de paquete que el sitio no conoce). Así que **no sé si un enlace que abre MacroDroid o Tasker abre la PWA o una pestaña de Chrome en Android 12+**. [NV] Esto se resuelve en cinco minutos con un Android real.

### ¿Pasa la consulta `?pegar=…`?

- El filtro compara esquema, host y comienzo de la ruta (`pathPrefix`); el filtro del WebAPK no compara la consulta (Android 15 agregó `android:query`, pero el WebAPK no lo usa), y el intento lleva la dirección entera. [V Android, elemento `<data>`; I que la consulta llega intacta]
- Con `#pegar=…` también llega entero. [I]

### ¿Comparte el almacenamiento con Chrome?

- Sí. web.dev: «Chrome uses the current profile to store any data, and it will not be segregated away… Cookies are shared and active, any client side storage is accessible and the service worker is installed and ready to go.» [V]
- Consecuencia: aunque el enlace abra una **pestaña de Chrome** y no la PWA, si la página guarda en `localStorage`, la PWA lo ve después. [I fuerte, de la cita]
- Riesgo: «if the user clears their Chrome profile, or chooses to delete site data, that will apply to the WebAPK as well.» [V web.dev] Y si la persona desinstala Chrome, pierde la app y los datos. [I]
- Comparación con iPhone: en iOS la PWA instalada **no** comparte almacenamiento con Safari, y web.dev dice «It's impossible to capture URLs on PWAs installed on iOS and iPadOS from Safari». [V web.dev] Por eso «abrir URL con el dato» sirve en Android y no en iPhone.

---

## 3. Automatizadores sin programar: MacroDroid y Tasker

Sitios oficiales bloqueados (macrodroid.com, wiki.macrodroid.com, tasker.joaoapps.com). Lo de Play lo leí; lo demás es [R].

| | MacroDroid | Tasker |
|---|---|---|
| Precio en Costa Rica | Gratis con anuncios, **máximo 5 macros**; Pro con «una pequeña tarifa única» [V Play] | **₡2.200** una vez (o en Play Pass) [V Play CR] |
| Descargas | 10 M+, 4,5★, actualizada 8 set 2026 [V Play] | 1 M+, 4,8★, actualizada 24 feb 2026 [V Play] |
| Disparador por notificación del banco | Sí: «Notification» (filtra por app y por texto); variables `{notification}`, `{not_title}` [R wiki] | Sí: evento «Notification» o el complemento AutoNotification (`%antext`) [R] |
| Permiso | «Acceso a notificaciones» (pantalla del sistema con advertencia) [R; V que el acceso se da en Ajustes, NotificationListenerService] | Igual [R] |
| Disparador por SMS | «SMS Received», pide permiso de SMS [R wiki] | «Received Text»; la política de Play tiene una excepción de SMS para «Device automation» [V ayuda de Play]; que Tasker la tenga aprobada: [R XDA, Android Authority] |
| Entregar el texto | Abrir sitio web, «HTTP Request», «Send Intent», portapapeles [R] | «Browse URL», «HTTP Request», «Send Intent», «Set Clipboard» [R] |

Notas:
- **No hace falta el permiso de SMS:** los SMS de Google Mensajes también salen como notificación; con el disparador de notificaciones filtrando por la app de Mensajes y por «SINPE» o el número del banco alcanza. [I] Evita la advertencia de SMS.
- **Android 15:** apps no confiables que leen notificaciones reciben el contenido **tapado** cuando el sistema detecta un código de un solo uso (OTP). [V Android 15] Un aviso de compra no debería traer OTP; uno de SINPE con código de verificación, sí. [I]
- **Android 13+ con apps instaladas fuera de una tienda:** el acceso a notificaciones queda bloqueado («Restricted setting») hasta que la persona lo desbloquee en la info de la app (Ajustes → Apps → la app → Más → «Permitir configuración restringida», Android 13 o más [V ayuda de Android]). Que toque justo el acceso a notificaciones y solo a apps de fuera de una tienda: la ayuda no lo dice [R]. MacroDroid y Tasker desde Play no tienen ese problema. [R]
- En equipos con poca RAM y Android 10 o anterior, las apps no pueden recibir acceso a notificaciones. [V NotificationListenerService]

**Qué acción sirve para Homecoming:**
- **Abrir URL** `https://…/#pegar={notification}`: la mejor. El texto no sale del teléfono (con `#`), cae en el mismo almacenamiento. Pero **abre la app en pantalla cada vez** que llega un aviso, interrumpiendo. Si MacroDroid codifica bien el texto para la URL: [NV].
- **HTTP Request** a un servidor: **rompe la promesa**. El servidor de respaldo de Homecoming solo acepta paquetes cifrados con la clave de la persona; MacroDroid no puede cifrar así. El texto del banco quedaría en claro en un servidor. Descartado. [I]
- **Compartir (Send Intent)** al Share Target: el nombre del paquete del WebAPK es generado; dirigirlo exige saberlo. Frágil. [I]
- **Portapapeles:** escribir sí; después la persona abre Homecoming y toca «Pegar». Tres toques contando el de confirmar (abrir la app, «Pegar», confirmar; cuatro si hay que elegir la deuda) [I], sin interrupción, pero pisa lo que la persona tenía copiado. [I]

**Pasos para el barbero (MacroDroid, estimado):** instalar MacroDroid → abrirla y saltar la guía → «Agregar macro» → disparador «Notificación» → «recibida» → elegir la app del banco o Mensajes → poner el texto a buscar → aceptar → ir a Ajustes y dar «Acceso a notificaciones» (advertencia del sistema) → volver → acción «Abrir sitio web» → pegar la dirección con `{notification}` → aceptar → nombrar y guardar → probar. **14 a 18 toques y escribir una dirección con llaves.** [I] Tasker: más (perfiles, tareas, variables), y cuesta.

**Honestidad:** esto no es para la gente que Homecoming busca. Es para gente que ya disfruta configurando el teléfono. Se podría ofrecer escondido en Ajustes con una guía, como el Atajo de iPhone. Con plantillas para importar (MacroDroid las tiene) bajaría a unos 6 toques, pero habría que publicar y mantener la plantilla y explicar el permiso. [I]

---

## 4. App nativa o TWA (Bubblewrap)

### Qué es una TWA

- «Trusted Web Activity is a new way to open your web-app content such as your Progressive Web App (PWA) from your Android app using a protocol based on Custom Tabs.» La pinta el navegador de la persona, a pantalla completa. [V Chrome, 2020-02-04]
- El dueño del sitio y de la app tienen que ser el mismo: se verifica con Digital Asset Links (`/.well-known/assetlinks.json` en el dominio). [V Chrome]
- «The host app doesn't have direct access to web content in a Trusted Web Activity or any other kind of web state, like cookies and localStorage. Nevertheless, you can coordinate with the web content by passing data to and from the page in URLs (e.g. through query parameters and intent URIs).» [V Chrome]
- Cada pantalla es o toda web o toda Android. [V Chrome]
- Bubblewrap arma el proyecto Android desde el manifiesto; trae `shareTarget`, `enableNotifications`, `fallbackType` (`customtabs` o `webview`) y funciones opcionales (ubicación, cobros de Play). **No trae lectura de notificaciones**: eso es código Android a mano. [V Bubblewrap README]
- Ojo con `fallbackType: webview`: en WebView el almacenamiento **no** es el de Chrome; los datos quedarían separados. [I]

### Leer notificaciones o SMS desde la app

- **Notificaciones:** `NotificationListenerService`, declarado con el permiso `BIND_NOTIFICATION_LISTENER_SERVICE`. La persona lo enciende en Ajustes del sistema; la app no puede darse el permiso sola. [V Android] El texto viene en los extras de la notificación. [V Android] OTP tapados en Android 15. [V]
- **SMS:** Google Play limita los permisos de SMS y registro de llamadas: la app tiene que ser la de SMS por defecto, «unless your app satisfies one of the exception cases that appear in the Play Console Help Center». [V Android, «Permissions used only in default handlers»] Entre las excepciones aparece «SMS-based money management» («For example, apps that track and manage budget»), con permiso para leer y recibir SMS pero no para mandarlos. Es una excepción **temporal**, solo si «there's currently no alternative method to provide the core functionality», con el formulario de declaración de permisos y una revisión que «may require up to several weeks». Aun con la excepción, una app de presupuesto no puede sacar ni compartir el historial de SMS personales o que no sean financieros. [V ayuda de Play, 6 oct]
- **Notificaciones en Play:** la política «Permissions and APIs that Access Sensitive Information» no tiene una sección del acceso a notificaciones, ni la vigente ni la vista previa que rige desde el 27 ene 2027; la lista de usos permitidos (relojes, agrupar, mostrarlas en otra interfaz) que traía el resumen no está ahí. [V ayuda de Play, 6 oct; NV de dónde salió el resumen] Lo que sí dice Play: cuenta como software espía «An application that steals information from other apps' notifications», y el acceso a datos sensibles pide aviso destacado y consentimiento. [V] Si «anotar gastos desde avisos del banco» pasa la revisión: **no lo sé**. [NV]
- Desde el 31 ago 2023 toda app en Play debe llenar la «declaración de funciones financieras» en Play Console, también en prueba cerrada y también si no tiene funciones financieras. [V ayuda de Play, 6 oct; la fecha del 30 oct 2025 era un error]

### Cuenta, revisión y distribución

- Play cobra **US$25** de registro, una vez; no acepta tarjetas prepago. [V ayuda de Play, «Get started with Play Console», 6 oct]
- Cuentas personales creadas después del 13 nov 2023: **prueba cerrada con 12 personas durante 14 días seguidos** antes de pedir acceso a producción; si alguien se sale y vuelve, sus 14 días empiezan de cero; la revisión «usually takes seven days or less». Además, verificar con la app Play Console un Android físico, sin root, con Android 10 o más (Wilmer usa iPhone). [V ayuda de Play, 6 oct] Que antes eran 20: [R]. Ojo: Play pide cuenta de **organización** a quien da «productos y servicios financieros» (bancos, préstamos, inversión «y otros»), con número D-U-N-S y documentos de una empresa inscrita [V]; si un plan de deudas entra: [NV]. Con cuenta de organización la prueba de 12 × 14 no aplicaría, porque es para cuentas personales [I].
- **Fuera de Play (APK suelto):** desde el 30 set 2026 la verificación se exige solo para instalar desde ciertas tiendas en Brasil, Indonesia, Singapur y Tailandia; el APK suelto y ADB todavía no [V FAQ, 15 jul 2026]; **en 2027 se amplía a todo el mundo** (incluye Costa Rica). Hay cuenta de «distribución limitada» gratis para compartir con **hasta 20 dispositivos** sin identificación; la completa cuesta US$25. [V developer.android.com/developer-verification, FAQ actualizada 2026-06-18] La ayuda del Android Developer Console agrega: pide verificación en dos pasos y perfil de pagos de Google (nombre legal y dirección), solo sirve con nombres de paquete nuevos, **cada teléfono se autoriza** con un código que se genera en ese teléfono (el enlace para hacerlo vence a los 7 días y la persona confirma que conoce al desarrollador), y el plan no se cambia después. [V ayuda de Android Developer Console, 6 oct] Para una beta de 5–20 personas, la limitada alcanza, con ese paso de más por persona. [I]

### ¿Choca con «todo vive en el teléfono» y con el respaldo cifrado?

- Si la app nativa **solo** escucha la notificación, la guarda en el teléfono y se la pasa a la PWA (por la dirección con `#`, o cola local que la PWA pide al abrir), **nada sale del teléfono**. La TWA corre en el navegador que la soporte (normalmente Chrome) y usa el almacenamiento de ese navegador. [I, apoyado en V Chrome]
- El respaldo cifrado no cambia: el gasto entra al plan dentro de la PWA y viaja cifrado como todo lo demás. [I]
- Lo que sí cambia: hay **un segundo producto** que mantener (Android Studio, firmas, Play, reseñas, política de privacidad, actualizaciones de `targetSdk` cada año), y el permiso de leer **todas** las notificaciones del teléfono, que asusta y es un blanco si la app tuviera un error. [I]
- Pasar el dato por la dirección abre la app cada vez; una cola silenciosa exige que la PWA pregunte a la parte nativa, y una TWA no expone un puente JavaScript a la página. [V «no direct access»; I que la única vía es la dirección al abrir]

---

## 5. Caminos en Android

| Camino | Qué configura la persona | Automático o un toque | Qué datos trae | Privacidad | Robustez | Choca con las promesas | Esfuerzo en código | Marca |
|---|---|---|---|---|---|---|---|---|
| Pegar (botón «Pegar» + portapapeles) | Nada | 4 toques (5 si hay que elegir la deuda), contando el de confirmar: copiar SMS, abrir, Pegar, confirmar | Texto que copió | Total | Alta; depende de la regex por banco | No | Bajo (ya estudiado en 2026-09-28) | [I] |
| Web Share Target por GET | Instalar la PWA desde Chrome o Samsung Internet | ~~3–4 toques: mantener SMS, Reenviar, Homecoming~~ **No es un camino:** según la ayuda de Google, «Reenviar» va a contactos [V]. Solo si Google Mensajes ofreciera «Compartir» a otras apps [NV] serían 4 (5) toques, contando el de confirmar | Texto del SMS (`text`); `url` vacío | **Hoy no:** el texto va a Netlify por la regla de red primero. Con `sw.js` arreglado: total | Media: no aparece con Firefox, Edge, Huawei ni acceso directo; Samsung Internet con un reporte de bloqueo en Android 14+ | Solo si no se arregla el service worker | Bajo: manifiesto + leer `?text` + arreglo en `sw.js` + pruebas | [V] mecanismo; [I] toques |
| Web Share Target por POST (texto o archivos) | Igual | Igual | Texto o archivos (imagen del comprobante, XML) | Total si el service worker lo atiende | Media-baja: más código en `sw.js`, que ya tuvo regresiones | No | Medio | [V] mecanismo |
| Abrir URL con el dato (`#pegar=`) desde otra app | Depende de quién abra la URL (automatizador) | — | Texto | Total con `#` | Alta en almacenamiento (compartido con Chrome); si abre PWA o pestaña en Android 12+: [NV] | No | Bajo: leer `location.hash` | [V] almacenamiento; [NV] destino |
| MacroDroid: notificación → Abrir URL | Instalar MacroDroid, acceso a notificaciones, macro con dirección (14–18 toques) | **Automático**, pero abre la app en cada aviso | Texto de la notificación del banco o de Mensajes | Total con `#`; MacroDroid ve todas las notificaciones (app de terceros con anuncios) | Media: Android mata apps en segundo plano, OTP tapados en Android 15, cambia si el banco cambia el aviso | No en Homecoming; sí suma un tercero que lee todo | Bajo para Homecoming; alto para la persona | [R] |
| MacroDroid: notificación → portapapeles | Igual | Automático para copiar; 3 toques para anotar contando el de confirmar (4 si hay que elegir la deuda) [I] | Igual | Igual | Igual; pisa lo copiado | No | Bajo | [R] |
| Tasker | Pagar ₡2.200, perfil + tarea + variables | Automático | Igual | Igual | Igual | No | Bajo para Homecoming; muy alto para la persona | [V] precio; [R] resto |
| Automatizador → HTTP a un servidor | Igual + servidor | Automático, sin abrir nada | Texto | **No**: el texto del banco queda en claro en un servidor | Media | **Sí** («no hay servidor que vea tus datos») | Alto | [I] |
| TWA (Bubblewrap) sin nada nativo | Instalar desde Play | Igual que Share Target | Igual que Share Target | Total | Alta; si no hay Chrome cae a pestaña o WebView (WebView = otros datos) | No, pero suma una tienda | Medio: Play, firmas, `assetlinks.json` | [V] |
| TWA + `NotificationListenerService` | Instalar desde Play o APK, acceso a notificaciones | **Automático** | Texto de la notificación | Total si solo pasa el texto a la PWA | Media: OTP tapados, poca RAM con Android ≤10, revisión de Play incierta | No en datos; sí en «la simpleza» y en mantener dos productos | Alto: código Android, US$25, 12 personas × 14 días y un Android físico (cuenta personal) o D-U-N-S (cuenta de organización) | [V] API; [V] cuota y prueba; [NV] si Play acepta leer avisos del banco |
| App nativa con permiso de SMS | Igual + aceptar permiso de SMS | Automático | Texto del SMS | Igual | Baja en Play: exige formulario, la excepción temporal «SMS-based money management» y que no haya otra forma | Igual | Alto | [V] política |

---

## Para probar en un Android real

Hace falta: un Android con Chrome y servicios de Google (ideal Android 14 o 15; uno Samsung para probar Samsung Internet), un SMS de banco real (o uno de mentira enviado desde otro teléfono con el mismo formato), y una copia de prueba publicada **en un enlace aparte** (nunca el de Wilmer), con un `share_target` por GET que solo muestre lo que llega, sin guardar.

1. Instalar desde Chrome. Revisar que aparezca en el cajón de apps y en Ajustes → Apps (eso dice que es WebAPK y no acceso directo).
2. En Google Mensajes: mantener un SMS → Reenviar/Compartir → ¿aparece Homecoming? ¿Qué llega en `title`, `text`, `url`? Copiar el valor exacto.
3. Lo mismo desde la app del banco (si tiene compartir) y desde Samsung Mensajes. ¿Texto o imagen?
4. Con la red cortada (modo avión): ¿abre igual y muestra el texto? Con red: mirar en Netlify (registro de funciones o analítica) si la consulta llegó. Debe **no** llegar después del arreglo; ver la prueba fallar antes.
5. Desde otra app (Notas o Mensajes) tocar un enlace `https://…/#pegar=prueba`: ¿abre la PWA o una pestaña de Chrome? Repetir en Android 11 y en 12+. Después abrir la PWA: ¿ve lo guardado?
6. Instalar desde Samsung Internet en un Samsung con Android 14+: ¿sale «Blocked dangerous app»? ¿Aparece en Compartir?
7. Firefox: confirmar que solo pone acceso directo y no aparece en Compartir.
8. MacroDroid gratis: armar la macro de notificación → Abrir sitio web. Contar toques reales. ¿Codifica bien tildes, «₡» y espacios? ¿Llega con la pantalla apagada? ¿Sigue funcionando al día siguiente (ahorro de batería)?
9. Si alguna vez se hace la TWA: probar la verificación de `assetlinks.json` y qué pasa sin Chrome.
10. Con una persona del público (no técnica): pedirle que comparta un SMS a Homecoming sin ayuda. Medir si lo encuentra.

---

## Fuentes evaluadas

1. **Chrome for Developers, «Receiving shared data with the Web Share Target API»** (developer.chrome.com). Google, equipo de Chrome. Interés: promover su API. Primaria. **Abierta** (con curl y leída entera). Fechada 2019-11-08: vieja.
2. **web.dev, «WebAPKs on Android»**. Google (Pete LePage). Primaria para el comportamiento de Chrome. **Abierta.** Fechada 2017-05-21: anterior a Android 12; por eso no resuelve lo de los enlaces.
3. **web.dev, «OS Integration» (Learn PWA)**. Google. Primaria. **Abierta** (vía resumen de WebFetch; las citas textuales las tomé de ahí, riesgo de que el resumen las acomode; el escéptico confirmó las citas con curl). Actualizada 2022-04-15.
4. **Chromium, `chrome/android/webapk/shell_apk/AndroidManifest.xml` y `README.md`** (raw.githubusercontent.com). Código fuente actual de Chrome. Primaria, la mejor de este informe. **Abierta.**
5. **MDN, «share_target»** y **«Making PWAs installable»**. Mozilla y comunidad. Primaria secundaria (documentación curada, neutral). **Abierta** vía resumen; el resumen se equivocó en WebView.
6. **mdn/browser-compat-data, `manifests/webapp/share_target.json`**. Mozilla y comunidad. Datos crudos. **Abierta.** «mirror» en Samsung significa que no se probó aparte.
7. **Android Developers, `NotificationListenerService`**. Google. Primaria. **Abierta** (descargada y leída).
8. **Android Developers, cambios de Android 12 y de Android 15**. Google. Primaria. **Abierta.**
9. **Android Developers, elemento `<data>`** y **«Permissions used only in default handlers»**. Google. Primaria. **Abierta.**
10. **Android Developers, verificación de desarrolladores y su FAQ**. Google. Primaria, actualizada 2026-06-18 y 2026-09-30. **Abierta.** Interés: justificar el cobro y el control.
11. **Bubblewrap README** (GitHub, GoogleChromeLabs). Google. Primaria. **Abierta.**
12. **Google Play, fichas de Tasker, MacroDroid y Automate** (CR, español). Escritas por los desarrolladores: interés en vender. Primarias para precio y descargas. **Abiertas.**
13. **GitHub SamsungInternet/support #123**. Reporte de un usuario, sin respuesta de Samsung. No es primaria de Samsung. **Abierta.**
14. **Código de Homecoming v7.55** (`copia/app/sw.js`, `manifest.webmanifest`). Primaria. **Abierto.**
15. **Wiki de MacroDroid** (trigger Notification, SMS Received, HTTP Request). Del desarrollador. Solo **resumen del buscador** (bloqueado).
16. **XDA y Android Authority sobre Tasker y permisos de SMS** (2018–2019). Prensa tecnológica, viejo. Solo **resumen**.
17. **Play Console Help: permisos sensibles, prueba con 12 personas, SMS** (support.google.com). Primaria de Google. **Abierta el 6 oct** (ver `A3-google-verificado.md`). Blogs que repiten la regla de 12 × 14: interés comercial (venden testers).
18. **9to5Google, menú de Google Mensajes (2026-10-01)**. Prensa. Solo **resumen**.
19. **Notas de prensa sobre «Restricted settings» de Android 13** (XDA, 9to5Google). Solo **resumen**.
20. **Informe propio 2026-09-28 (`1-captura-y-ocr.md`)**. Base de contexto. Confirmado: Chrome Android 76+, sin Safari. Corregido: «Samsung Internet sigue a Chrome» es un «mirror» de datos, no una prueba; y Share Target exige WebAPK, no basta «agregar a inicio» en cualquier navegador. Corregido también: la línea 148 de ese informe decía que una notificación se puede compartir desde la app del banco; Android no trae Compartir en notificaciones [I]. Y su tabla decía privacidad total: con el `sw.js` de v7.55 no, cuando hay red.

## Hosts bloqueados

- support.google.com (política de Play, SMS, prueba cerrada) → abierto el 6 oct; lo verificado está en `A3-google-verificado.md`
- play.google (redirección de play.google.com/about) → [R]
- chromium.googlesource.com (lo leí por el espejo raw.githubusercontent.com)
- wiki.macrodroid.com, macrodroidforum.com → [R]
- tasker.joaoapps.com → [R]
- www.xda-developers.com, www.androidauthority.com → [R]
- api.github.com (403; raw.githubusercontent.com y github.com por WebFetch sí respondieron)
- developer.chrome.com/docs/android/webapk dio 404 (la página ya no existe; usé web.dev)

## Lo que no sé

- Si en Android 12+ un enlace abierto desde otra app (MacroDroid, Notas) abre la PWA instalada o una pestaña de Chrome. El almacenamiento es el mismo igual, pero cambia la experiencia.
- Si Netlify guarda la consulta de la dirección en algún registro visible.
- El texto exacto que llega al compartir un SMS desde Google Mensajes y desde Samsung Mensajes (¿solo el cuerpo? ¿con remitente?).
- Si Google Play acepta el acceso a notificaciones para «anotar gastos desde avisos del banco».
- Si Play cuenta un plan de deudas como «productos y servicios financieros» (cuenta de organización, D-U-N-S).
- Si Google Mensajes deja compartir un SMS a otra app (la ayuda solo trae «Reenviar» a contactos y «Copiar»).
- Si MacroDroid codifica el texto para una dirección (tildes, ₡, espacios, `&`).
- Si el bloqueo de Samsung Internet en Android 14+ sigue hoy.
- Cuántos Android en Costa Rica no tienen servicios de Google (Huawei) y quedan sin Share Target.
- Si el archivo del repositorio W3C de Web Share Target (30 jun 2026) anuncia que Chrome dejará la API.
- La primera apertura sin service worker activo también manda la consulta a Netlify; el arreglo en `sw.js` no la cubre (lo señaló el escéptico).
- Todo lo anterior: **no comprobado en Android**. Lo de iPhone citado: **no comprobado en iPhone**.

## Cómo llegué aquí

- **Supuestos:** que el público de Homecoming no va a instalar automatizadores; que la promesa «todo vive en el teléfono» pesa más que la comodidad; que en Costa Rica la gran mayoría de Android trae Chrome con servicios de Google.
- **Qué pesé más:** el código fuente de Chromium y el `sw.js` real, por encima de páginas de Google de 2017–2020. El hallazgo del service worker salió de leer el código, no de la documentación; es lo más útil del informe y lo marco como [V] del código e [I] en la consecuencia, porque no medí una petición real.
- **Dudas:** lo de los enlaces en Android 12+ y la política de Play sobre notificaciones; las dos piden un teléfono o una fuente que no pude abrir.
- **Sesgos:** tiendo a preferir lo simple y sin servidor porque es lo que Homecoming promete; eso pudo hacerme más duro con MacroDroid y la app nativa de lo que merecen. También me apoyé en resúmenes de WebFetch para algunas citas; donde el resumen contradijo el dato crudo (WebView), gané con el crudo, pero puede haber otros deslices que no detecté.
- No usé imágenes: ninguna captura aportaba algo que el texto no diga.
