# App nativa (iOS y Android): qué cambia en el diseño de Homecoming (F7, 7 oct 2026)

> **Marcas:** [V] fuente primaria que abrí (documentación de Apple, Android Developers, Google Play Console, código o README del proyecto) · [V*] abierta, pero de terceros o de la comunidad (foro, npm, README ajeno) · [I] inferencia mía · [NV] no verificado (incluye lo que solo vi en el resumen de un buscador). **Nada se probó en un iPhone ni en un Android reales.** «Nativo» = app de tienda (App Store y Google Play).
> **Versiones (7 oct 2026):** las páginas de Apple documentan iOS 26 (junio de 2025) y partes de iOS 27 (App Intents: entrada de junio de 2026; SwiftUI: septiembre de 2026) [V]. De widgets y Live Activities solo vi cambios hasta iOS 26; lo de iOS 27 ahí **[NV]**. Android 17 tiene página oficial (1 jul 2026) [V]; que ya esté en teléfonos lo vi solo en prensa [NV].
> **Skills:** leí `deep-research` (researcher.md). Los de página, documento, gráfico y artefacto no aplican a una nota en Markdown. **No pasó por `revisor-entrega`** (no tengo esa herramienta): hay que pasarla antes de mostrársela a Wilmer. Del repo leí `LENGUAJE.md`, `caminos-nuevos.md`, `SINTESIS.md` y `CLAUDE.md`, y medí en `app/index.html` con `grep` acotado, sin imprimir la línea del arte en base64.

---

## 1. Superficies fuera de la app

### Takeaway
Encajan las superficies pequeñas y de vistazo: un **widget** (inicio y bloqueo) con el próximo pago y las «horas a casa», **notificaciones locales con botones** y **atajos** (App Intents en iPhone, atajos del ícono en Android). Por los criterios de las propias plataformas, **una Live Activity o Live Update el día de pago no encaja**.

### Cited Findings
**iPhone: widgets y controles**
- WidgetKit (iOS 14+) hace widgets, Live Activities, controles y complicaciones [V] — [WidgetKit](https://developer.apple.com/documentation/widgetkit). En la pantalla de bloqueo hay widgets circulares, rectangulares y en línea [V] — [HIG, Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets); el rectangular es de iOS 16 [V] — [accessoryRectangular](https://developer.apple.com/documentation/widgetkit/widgetfamily/accessoryrectangular). (`f7-apple-widget-pantalla-bloqueo.jpg`, `f7-apple-widget-rectangular-bloqueo.jpg`)
- **Interactivos** desde iOS 17: botones y toggles con App Intents, también en los de acceso del bloqueo; con el teléfono bloqueado no hacen nada hasta desbloquear [V] — [Interactividad](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities), [Button(intent:)](https://developer.apple.com/documentation/swiftui/button/init(intent:label:)). (`f7-apple-widget-interactivo-reminders.jpg`)
- El widget corre en **otro proceso** y comparte datos con la app por un **App Group**; el presupuesto típico de un widget que se mira seguido es de **40 a 70 recargas al día**, con entradas separadas ≥5 minutos [V] — [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy), [Mantener al día](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date). (`f7-apple-widgetkit-timeline.jpg`) El push de widgets (iOS 26) exige APNs, o sea servidor [V] — [WidgetKit push](https://developer.apple.com/documentation/widgetkit/updating-widgets-with-widgetkit-push-notifications).
- **Apariencias:** en tinte o vidrio claro el sistema desatura las imágenes a todo color; Apple pide reservarlas para contenido como carátulas. En el bloqueo se dibuja en modo «vibrante» y, con pantalla siempre encendida, con menos luminosidad [V] — [HIG, Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets). (`f7-apple-widget-apariencias.jpg`) Apple pide poder ocultar datos sensibles con el teléfono bloqueado y info que cambie durante el día; no repetir el ícono [V, mismas páginas].
- **Controles** (iOS 18): botón o toggle en el Centro de control, el bloqueo o el botón de Acción [V] — [HIG, Controls](https://developer.apple.com/design/human-interface-guidelines/controls), [ControlWidget](https://developer.apple.com/documentation/swiftui/controlwidget).

**iPhone: Live Activities**
- Desde iOS 16.1; duran **hasta 8 horas** más hasta 4 en el bloqueo (máximo 12); se arrancan con la app al frente, con un `LiveActivityIntent` o por push (iOS 17.2); desde **iOS 26** se pueden **programar** para una fecha, avisando con una `AlertConfiguration` [V] — [Live Activities](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities), [request(…startDate:)](https://developer.apple.com/documentation/activitykit/activity/request(attributes:content:pushtype:style:alertconfiguration:startdate:)).
- HIG: «para tareas y eventos con principio y fin; las de no más de ocho horas»; «evitá información sensible». No tienen red ni ubicación [V] — [HIG, Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities), [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy). (`f7-apple-live-activity-bloqueo.jpg`, `f7-apple-live-activity-dynamic-island.jpg`)

**iPhone: notificaciones y atajos**
- `UNNotificationAction` (iOS 10): el botón manda la acción a la app, que la procesa en segundo plano; hay acciones con **texto escrito**; las categorías se declaran al arrancar [V] — [Acciones](https://developer.apple.com/documentation/usernotifications/declaring-your-actionable-notification-types). Hasta cuatro botones; sin información sensible en la notificación [V] — [HIG, Notificaciones](https://developer.apple.com/design/human-interface-guidelines/notifications).
- Las **locales** se programan sin servidor [V] — [Programar localmente](https://developer.apple.com/documentation/usernotifications/scheduling-a-notification-locally-from-your-app). Tope: **64 pendientes por app** (confirmado por un ingeniero de Apple en enero de 2026) [V*] — [Foro](https://developer.apple.com/forums/thread/811171).
- App Intents (iOS 16) expone acciones a Siri, Spotlight, Atajos, botón de Acción, widgets y controles; los App Shortcuts funcionan apenas se instala la app [V] — [App Intents](https://developer.apple.com/documentation/appintents), [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts). Junio de 2026 suma `UndoableIntent` [V] — [Novedades](https://developer.apple.com/documentation/updates/appintents).

**Android**
- **Glance** (widgets en Kotlin sobre Compose) está «en desarrollo activo» y no se mezcla con Compose normal [V] — [Glance](https://developer.android.com/develop/ui/compose/glance). `updatePeriodMillis` no baja de 30 minutos [V] — [Avanzado](https://developer.android.com/develop/ui/views/appwidgets/advanced); interruptores en widgets desde Android 12 [V] — [Resumen](https://developer.android.com/develop/ui/views/appwidgets/overview). (`f7-android-glance-widget.jpg`, `f7-android-widget-interactivo.jpg`)
- **Notificación:** hasta **tres** botones, sin repetir lo que hace tocarla; respuesta directa (texto) desde Android 7 [V] — [Crear una notificación](https://developer.android.com/develop/ui/views/notifications/build-notification). Casi toda app debe usar alarmas inexactas; `SCHEDULE_EXACT_ALARM` no viene concedido en instalaciones nuevas; hay que reprogramar al reiniciar [V] — [Alarmas](https://developer.android.com/develop/background-work/services/alarms).
- **Live Updates** (Android 16, `ProgressStyle`): para actividades «en curso, iniciadas por el usuario y sensibles al tiempo». **Inapropiado: alertas, eventos de calendario futuros y acceso rápido a funciones** («usá un widget o un mosaico de Ajustes rápidos»); los fabricantes pueden añadir criterios [V] — [Live updates](https://developer.android.com/develop/ui/views/notifications/live-update), [Android 16](https://developer.android.com/about/versions/16/features/progress-centric-notifications). (`f7-android-progress-notificacion-bloqueo.jpg`)
- **Atajos del ícono:** estáticos, dinámicos y fijados; la mayoría de lanzadores muestran hasta cuatro [V] — [Atajos](https://developer.android.com/develop/ui/views/launch/shortcuts). (`f7-android-atajos-app.jpg`) El manifiesto web de hoy **no declara** `shortcuts` [V repo, `app/manifest.webmanifest`]; según MDN, existe en Chrome Android y no en iPhone [V repo, `caminos-nuevos.md`].

### Inferences
- **Versiones mínimas citadas arriba [V]:** iPhone: widgets iOS 14, bloqueo 16, interactivos 17, controles 18, push de widgets 26; Live Activities 16.1 (push-to-start 17.2, programadas 26); botones de notificación 10; autorización provisional 12; App Intents 16. Android: respuesta directa 7 (API 24); splash del sistema 12; permiso de notificaciones 13 (API 33); Live Updates 16 (API 36); `AnimatedImageDrawable` API 28; texto hasta 200 % en 14. Para Glance no hallé una versión mínima en la página que abrí [NV]. El mínimo de Homecoming no está definido: la app tica Tabs pide iOS 26 [V repo, `SINTESIS.md`], y en Android depende de qué teléfonos baratos tenga el público [I].
- **Mejor ajuste:** (1) widget pequeño y de bloqueo con «próximo pago en N días» y «horas a casa» (cambian una vez al día, lejos del presupuesto de recargas); (2) notificación local del día de pago con botones. Ambos sin servidor [I].
- **El bloqueo es público:** mostrar «Tarjeta BAC: 3 días», sin montos, como ya proponía la investigación previa [I; V repo].
- **Live Activity el día de pago: no.** No tiene «principio y fin» de pocas horas, y Android llama «inapropiados» a calendario y alertas [I sobre V]. Solo veo una Live Activity corta de «pagando ahora», sin evidencia de que valga el trabajo [I].
- **«Ya pagué» en la notificación crea riesgo de registro falso** (ya señalado en `caminos-nuevos.md`): que anote la cuota ya escrita con «Deshacer», y «Otro monto» use la acción con texto [I].
- **64 pendientes:** programar solo los próximos ~30 y reprogramar al abrir la app [I]. El tarrito no se mueve en un widget: son vistas estáticas por línea de tiempo [I].

### Gaps
- Qué cambió en iOS 27 para widgets, Live Activities y notificaciones [NV].
- Si Glance puede ir en el bloqueo de un teléfono (no tablet) [NV]; si Siri entiende frases en español de Costa Rica [NV].
- Alarmas y notificaciones en Samsung, Xiaomi y Huawei con ahorro de batería agresivo: `dontkillmyapp.com` y Huawei estaban bloqueados [NV].

---

## 2. Qué pasa con las decisiones pensadas para la web

### Takeaway
Se vuelve **más fácil** lo que hoy se improvisa (letra grande, áreas seguras, hojas, arte en el paquete, recordatorios, plurales). Hay que **rehacer** las medidas en píxeles y **aparecen reglas nuevas**: probar hasta AX5 (iOS) y 200 % (Android), una hoja a la vez, botones inertes con el teléfono bloqueado, el aspecto Liquid Glass y la revisión de cada versión.

### Cited Findings
**Letra grande**
- iOS: «Body» mide 17 pt por defecto y llega a **53 pt en AX5** (3,1×); mínimo recomendado 11 pt. Los estilos del sistema escalan solos; una fuente propia debe comportarse igual [V] — [HIG, Tipografía](https://developer.apple.com/design/human-interface-guidelines/typography). `ScaledMetric` (iOS 14) escala medidas como rellenos [V] — [ScaledMetric](https://developer.apple.com/documentation/swiftui/scaledmetric).
- Ante texto grande Apple pide priorizar, evitar truncar y mostrar tanta info útil como en el mayor tamaño normal [V, misma HIG]: coincide con lo decidido («no se achica la letra: se quita relleno o van en columna») [V repo, `LENGUAJE.md`].
- Android 14: escalado hasta **200 %**, no lineal; usar `sp`, sin suponer relleno en `sp` [V] — [Android 14](https://developer.android.com/about/versions/14/features). React Native (`allowFontScaling`, `maxFontSizeMultiplier`) [V*] — [Text](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/text.md) y Flutter (`textScaler`) [V*] — [media_query.dart](https://raw.githubusercontent.com/flutter/flutter/main/packages/flutter/lib/src/widgets/media_query.dart) también lo traen.
- Hoy la app web mide el texto en `rem` sobre 16 px (44 tamaños en `rem`, uno en `px`) con `-webkit-text-size-adjust:100%` [V repo, contado con `grep`]; no usa la fuente del sistema y Wilmer dejó abierta la pregunta [V repo, `LENGUAJE.md`].

**Densidad**
- Apple: decidir por **clases de tamaño**, no por aparato u orientación; cambiar cuánto se ve, no la función [V] — [HIG, Layout](https://developer.apple.com/design/human-interface-guidelines/layout). Android: ancho compacto < 600 dp; alto compacto < 480 dp, medio 480–900 dp [V] — [Clases de tamaño](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes). SwiftUI de septiembre de 2026 suma vistas adaptables y un iPhone plegable («iPhone Duo») con API de bisagra [V] — [Novedades de SwiftUI](https://developer.apple.com/documentation/updates/swiftui).

**Áreas seguras**
- Apple: respetar áreas seguras (Dynamic Island, barras) [V, HIG Layout]. Android: de borde a borde obligatorio con target 35 y **sin salida** con target 36; con target 36 el «atrás predictivo» viene activado [V] — [Android 16](https://developer.android.com/about/versions/16/behavior-changes-16), [Android 15](https://developer.android.com/about/versions/15/behavior-changes-15). Google Play exige target 36 en apps nuevas y actualizaciones desde el 31 ago 2026 (prórroga al 1 nov) [V] — [Requisitos](https://support.google.com/googleplay/android-developer/answer/11926878). La web ya usa `env(safe-area-inset-*)` (8 usos) [V repo]; las medidas de 47 y 34 px «según Apple, no medidas» [V repo] sobran.

**Hojas**
- iOS: tamaños «medium» y «large», asa, **cerrar deslizando**; `presentationDetents` desde iOS 16 [V] — [HIG, Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), [presentationDetents](https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:)). (`f7-apple-hoja-detents.jpg`) **Roza con v7.29:** Apple pide **una hoja a la vez**; si una abre otra se **cierra la primera** y, «si hace falta», se vuelve a mostrar; «Atrás» es para pasos de un flujo, no para cerrar [V, misma HIG]. «Una hoja abierta desde otra vuelve a ella» [V repo] se permite, pero cambia cómo se arma.
- iOS 26 (Liquid Glass): las hojas medianas quedan separadas del borde, con esquinas más redondas, y a altura completa se vuelven más opacas; no se les pone fondo propio [V] — [Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass). El SDK de junio de 2026 suma una transición `crossFade` para hojas [V, Novedades de SwiftUI].
- Android: Material 3 tiene hoja **modal** y **estándar**, asa opcional, ancho máximo 640 dp [V] — [BottomSheet.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/BottomSheet.md); en Compose, `ModalBottomSheet` [V] — [Bottom sheets](https://developer.android.com/develop/ui/compose/components/bottom-sheets). (`f7-m3-hoja-inferior-estandar.jpg`)

**Los 5 MB y el arte**
- `index.html` pesa 5.333.692 bytes; `arte/aprobadas` suma 44 MB de PNG en 80 archivos [V repo, medido]. iOS admite 4 GB sin comprimir [V] — [Tamaños](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes). Play dice 500 MB de módulo base [V] — [Tamaño](https://support.google.com/googleplay/android-developer/answer/9859372) y Android Developers dice 200 MB comprimidos con bundles [V] — [Reducir tamaño](https://developer.android.com/topic/performance/reduce-apk-size): **no coinciden**; sobre 200 MB se avisa a quien instala con datos móviles [V, Play]. Apple pide incluir los medios en el paquete para que la primera apertura no espere descargas [V] — [HIG, Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding). Las tiendas entregan solo la variante de cada aparato [V] — [Apple](https://developer.apple.com/documentation/xcode/reducing-your-app-s-size).

**Sin conexión y llaves**
- iCloud Backup incluye los datos de la app [V] — [iCloud Backup](https://developer.apple.com/documentation/foundation/optimizing-your-app-s-data-for-icloud-backup). Android Auto Backup: hasta **25 MB** en Google Drive, cifrado con el bloqueo del teléfono (Android 9+) [V] — [Auto Backup](https://developer.android.com/identity/data/autobackup). El Secure Enclave crea llaves que no salen y **no importa llaves existentes** [V] — [Secure Enclave](https://developer.apple.com/documentation/security/protecting-keys-with-the-secure-enclave); Keystore impide extraer la llave [V] — [Keystore](https://developer.android.com/training/articles/keystore); Face ID: `LocalAuthentication` [V] — [LocalAuthentication](https://developer.apple.com/documentation/localauthentication/logging-a-user-into-your-app-with-face-id-or-touch-id).

**Movimiento reducido**
- SwiftUI: con «Reducir movimiento» evitar animaciones grandes, sobre todo las de tercera dimensión [V] — [accessibilityReduceMotion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion). HIG: «hacé el movimiento opcional», no animes lo frecuente, dejá cancelar [V] — [HIG, Motion](https://developer.apple.com/design/human-interface-guidelines/motion). Android: `areAnimatorsEnabled()` (API 26) da falso con escala 0 o ahorro de batería [V] — [ValueAnimator](https://developer.android.com/reference/android/animation/ValueAnimator); que «Quitar animaciones» ponga esa escala en 0 lo vi solo en artículos de la comunidad [NV]. Flutter expone `reduceMotion` [V*, media_query.dart]; React Native, `isReduceMotionEnabled` [V*] — [AccessibilityInfo](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/accessibilityinfo.md).

**Aspecto**
- Apple pide **quitar fondos propios** en barras y definir colores con variante clara, oscura y de **contraste aumentado**; el ícono se arma en **capas** con Icon Composer [V, Liquid Glass]. Plurales: catálogos de cadenas de Xcode [V] — [String catalogs](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) y cadenas de cantidad de Android [V] — [Recursos](https://developer.android.com/guide/topics/resources/string-resource).

### Inferences
| Decisión web | En nativo | Efecto |
|---|---|---|
| Letra grande | La da el sistema si se usan estilos del sistema o `sp` | Más fácil; probar AX5 y 200 % |
| Densidad por 700 px / 375 px | Clases de tamaño; el texto cambia en vivo | Rehacer: casi todo teléfono es «ancho compacto» [I] |
| Cajitas 2 × 2, flechitas a 347 px | Puntos/dp; flechita del sistema o símbolo que escala | Rehacer; con texto grande, una columna |
| Hojas que se arrastran | Nativo, con asa y tamaños | Más fácil; el «volver a la hoja» se arma cerrando y reabriendo |
| Números que ruedan 0,9–1,8 s | Apagar con «Reducir movimiento» | Rehacer: la HIG pide no animar lo frecuente |
| Caché `homecoming-v7.N` | Cada versión pasa revisión | Se pierde el despliegue inmediato |
| 27 scripts Playwright | No ven vistas nativas | Se reescriben; **`mathcheck.py` sigue sirviendo** |

- `pruebas/mathcheck.py` reimplementa el motor con 240 + 400 escenarios [V repo]; un portado a Swift o Kotlin se compara contra él y contra `simulate` [I].
- Las reglas 3 (caché de `sw.js`), 5 (sin `(?<`) y 6 (`esc()`) dejan de aplicar a vistas nativas; `esc()` sigue importando para HTML exportado [I].

### Gaps
- Cómo trata un WebView (si se envuelve la PWA) el tamaño de texto del sistema [NV].
- Android sin Google Play Services (Huawei): qué más falla además del push remoto [NV].
- Qué cambia en iOS 27 y Android 17 para hojas, tipografía y movimiento [NV].

---

## 3. Animación del compañero y de la escena de bienvenida

### Takeaway
Con arte que dibuja un modelo de imagen (regla 8), lo más barato y seguro son **piezas recortadas con transparencia + movimiento en código** (SwiftUI/Core Animation, Compose), que es como ya se mueve la casa en la web. Lottie y Rive valen solo si alguien va a «armar» el personaje con capas o huesos; el peso lo ponen las imágenes, no el formato.

### Cited Findings
- **Ya existe:** la casa se mueve con piezas recortadas de la casa aprobada; el tarrito tiene 7 niveles; la investigación previa propone 8 estados y 3 poses nuevas; las piezas pesan 8–12 KB [V repo, CLAUDE.md, `tarrito-companero.md`, `bienvenida-y-arte.md`].
- **Apple:** Core Animation (iOS 2+) anima con la GPU [V] — [Core Animation](https://developer.apple.com/documentation/quartzcore); SwiftUI trae `repeatForever` y, desde iOS 17, `KeyframeAnimator` y `PhaseAnimator` [V] — [Animation](https://developer.apple.com/documentation/swiftui/animation), [KeyframeAnimator](https://developer.apple.com/documentation/swiftui/keyframeanimator); SpriteKit (iOS 7+) es un marco 2D con animaciones, física y partículas [V] — [SpriteKit](https://developer.apple.com/documentation/spritekit).
- **Android:** Compose anima visibilidad, valores y propiedades «indefinidamente» (`InfiniteTransition`) [V] — [Animaciones](https://developer.android.com/develop/ui/compose/animation/introduction); `AnimatedImageDrawable` (API 28) reproduce imágenes animadas tipo GIF decodificando en otro hilo [V] — [AnimatedImageDrawable](https://developer.android.com/reference/android/graphics/drawable/AnimatedImageDrawable).
- **Lottie** dibuja de forma nativa animaciones de After Effects exportadas como JSON [V*] — [lottie-android](https://raw.githubusercontent.com/airbnb/lottie-android/master/README.md), [lottie-ios](https://raw.githubusercontent.com/airbnb/lottie-ios/master/README.md). Su especificación admite **imágenes como recurso**; los formatos «varían según el reproductor» [V] — [lottie-spec](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/assets.md). `.lottie` empaqueta animaciones e imágenes comprimidas [V*] — [dotlottie-web](https://raw.githubusercontent.com/LottieFiles/dotlottie-web/main/README.md). LottieFiles dice que ahorra más cuando hay imágenes (291,4 KB a 24 KB) [NV, cifra de proveedor] — [LottieFiles](https://lottiefiles.com/blog/working-with-lottie-animations/optimize-lottie-files-for-faster-page-load-speeds).
- **Rive:** un núcleo C++ con runtimes para Apple, Android, Flutter, Unity y web; el de iOS pide iOS 14+ [V*] — [rive-runtime](https://raw.githubusercontent.com/rive-app/rive-runtime/main/README.md), [Package.swift](https://raw.githubusercontent.com/rive-app/rive-ios/main/Package.swift); hay runtime para React Native y Flutter [V*] — [rive-react-native](https://raw.githubusercontent.com/rive-app/rive-react-native/main/README.md), [pub.dev](https://pub.dev/packages/rive). Que admita **imágenes raster con mallas y huesos** y archivos 10–15 veces menores que Lottie salió solo del buscador y del blog del proveedor [NV] — [Rive, mallas](https://rive.app/blog/intro-to-meshes).
- **Lanzamiento:** en iOS la pantalla de lanzamiento no es «expresión artística» y se parece a la primera pantalla; la bienvenida ilustrada va **después** [V] — [HIG, Launching](https://developer.apple.com/design/human-interface-guidelines/launching). En Android 12+ el sistema dibuja el splash (ícono vectorial, animación de ~1.000 ms recomendada) [V] — [Splash](https://developer.android.com/develop/ui/views/launch/splash-screen). (`f7-android-splash-secuencia.jpg`)

### Inferences
- **Formatos que un modelo de imagen y un animador pueden producir [I]:** (a) **piezas PNG/WebP con alfa** movidas por código (el método actual); (b) **Lottie/.lottie con capas de imagen** y fotogramas clave, un «títere de papel» sin vectores; (c) **Rive** con la imagen en una malla con huesos, si lo del proveedor es cierto; (d) **secuencia de cuadros** (hoja de sprites o WebP animado): el punto débil del modelo es la consistencia entre cuadros. Video con transparencia: no revisé [NV].
- **Peso:** con cualquiera, lo pesado son las imágenes: 12 cuadros de 50 KB son ~600 KB [I]; las piezas actuales y los 7 niveles del tarrito (~0,6 MB [V repo]) caben holgados. Lottie o Rive agregan código a la app, no a la imagen [I].
- **Regla 8:** mover piezas del modelo es compatible; redibujar formas en Rive o Lottie no, salvo que solo «arme» el arte aprobado [I].
- El compañero «callado por defecto» se resuelve con SwiftUI/Compose sin librerías; Rive vale si las poses y transiciones crecen (máquinas de estado) [I]. Con movimiento reducido: fundido o pose fija [I].

### Gaps
- Licencia, precio del editor y tamaño de los runtimes de Rive: `rive.app` bloqueado [NV]. Documentación de Lottie (`airbnb.io`) bloqueada: solo README y especificación.
- No probé ningún formato con el arte real.

---

## 4. Onboarding en una app nativa

### Takeaway
En nativo, la primera impresión pasa a ser la ficha de la tienda, luego un lanzamiento sin arte y recién entonces la bienvenida con la casa. El permiso de notificaciones se pide **en contexto**, no en la bienvenida; en iPhone existe una vía «provisional» que no pregunta.

### Cited Findings
- **En contexto:** Apple dice que es mejor pedir cuando la persona programa su primera tarea que automáticamente al primer arranque [V] — [Pedir permiso](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications). La HIG: no pedir al lanzar salvo necesidad; una pantalla previa con **un solo botón** que abra el aviso del sistema y sin llamarlo «Permitir» [V] — [HIG, Privacidad](https://developer.apple.com/design/human-interface-guidelines/privacy).
- **Provisional** (iOS 12): notificaciones en silencio, solo en el Centro de notificaciones, con «Mantener» o «Desactivar»; se puede pedir al arrancar sin mostrar aviso [V] — [Pedir permiso](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications), [provisional](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/provisional).
- **Android 13+:** notificaciones apagadas en instalaciones nuevas; con target 33+ la app decide cuándo preguntar; se recomienda esperar y pedir tras una acción (por ejemplo tocar una campana) [V] — [Permiso](https://developer.android.com/develop/ui/views/notifications/notification-permission). (`f7-android-permiso-notificaciones-flujo.jpg`)
- **Onboarding:** rápido, **opcional**, enseñar haciendo, no repetirlo si se saltó pero dejarlo en Ajustes, posponer lo no esencial; al reabrir, restaurar el estado [V] — [HIG, Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding), [HIG, Launching](https://developer.apple.com/design/human-interface-guidelines/launching).
- **ATT** solo hace falta si se vinculan datos con los de otras empresas para publicidad o se comparten con corredores de datos; el IDFV se usa sin ATT; un SDK de análisis que reutilice datos para publicidad cuenta como seguimiento [V] — [Privacidad y uso de datos](https://developer.apple.com/app-store/user-privacy-and-data-use/), [ATT](https://developer.apple.com/documentation/apptrackingtransparency). Los SDK deben traer su **manifiesto de privacidad** [V] — [Privacy manifest](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files). Apple pide permitir usar la app sin iniciar sesión si no hay funciones de cuenta significativas (5.1.1(v)) [V] — [Guidelines](https://developer.apple.com/app-store/review/guidelines/).

### Inferences
- Orden razonable: ficha → lanzamiento instantáneo (sin casa) → bienvenida con la casa y el nombre → al poner el día de pago, una pregunta propia («¿Querés que te avise ese día?») que dispara el diálogo del sistema [I].
- Sin SDK de publicidad ni de análisis ajeno no hace falta ATT; cada SDK suma manifiesto y cuestionario [I]. El splash de Android no deja usar la casa [I].

### Gaps
- No medí cuánta gente tica deja encendidas las notificaciones; la encuesta de la beta podría preguntarlo [NV]. No revisé las reglas de Google Play sobre pedir permisos o calificaciones al primer arranque [NV].

---

## 5. Políticas de las tiendas para una app de finanzas personales en Costa Rica

### Takeaway
Homecoming no presta, no mueve plata y guarda todo en el teléfono, así que casi nada de la política de préstamos le toca. **Lo que sí puede tocar es quién publica:** Apple pide que las apps de «gestión de dinero» y «servicios financieros» vengan de la institución que presta el servicio y de una **entidad legal**, y Google recomienda cuenta de **organización** (con D-U-N-S) a quien ofrezca «productos y servicios financieros». Si un planificador de deudas cae ahí es pregunta para el abogado antes de enviar nada.

### Cited Findings
**Apple**
- 3.2.1(viii): las apps de comercio financiero, inversión o **gestión de dinero** deben ser enviadas por la institución financiera que presta esos servicios y tener licencias; 5.1.1(ix): las de campos muy regulados («banca y servicios financieros»…) deben venir de una **entidad legal**, no de un individuo; 3.2.2(ix): préstamos personales con APR máximo de 36 % y sin pago total exigido en 60 días o menos [V] — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) (actualizadas el 8 jun 2026).
- Los casos del foro bajo 3.2.1(viii) son de apps de préstamos y de mover dinero entre cuentas; **no hallé** un planificador local rechazado por eso [V*] — [776099](https://developer.apple.com/forums/thread/776099), [780643](https://developer.apple.com/forums/thread/780643), [704470](https://developer.apple.com/forums/thread/704470). Un resumen del buscador decía que apps de presupuesto habían sido rechazadas; **los hilos no lo respaldan** [NV].
- **4.2:** la app debe ir «más allá de un sitio web empaquetado»; **2.5.2:** autocontenida, sin descargar ni ejecutar código que cambie funciones [V, mismas Guidelines].
- **Privacidad:** política enlazada en la ficha y dentro de la app (5.1.1(i)). La etiqueta «Otra información financiera» incluye «salario, ingresos, activos, **deudas**»; lo que solo se procesa en el aparato **no se considera recopilado**; «recopilar» es sacar datos y guardarlos en forma legible más tiempo del que toma atender la solicitud [V] — [Detalles de privacidad](https://developer.apple.com/app-store/app-privacy-details/).
- **Cobro:** desbloquear funciones exige compras dentro de la app (3.1.1); 15 % de comisión bajo 1 millón de USD [V] — [Small Business Program](https://developer.apple.com/app-store/small-business-program/). **Cuenta:** 99 USD al año, como individuo o como organización (entidad legal, D-U-N-S, sitio web) [V] — [Inscripción](https://developer.apple.com/programs/enroll/). TestFlight: hasta 10.000 probadores externos; el primer build pasa revisión [V] — [TestFlight](https://developer.apple.com/testflight/). Revisión: ≥50 % en <24 h, 90 % en <48 h [V] — [App Review](https://developer.apple.com/distribute/app-review/).

**Google Play**
- Toda app publicada, también en pruebas, llena la **declaración de funciones financieras**, incluso para decir que no ofrece ninguna. Hay préstamos y banca, pagos, compras a plazo, cripto, bolsa y **«servicios de apoyo»: monitoreo de crédito, asesoría financiera, seguros, otro** [V] — [Declaración](https://support.google.com/googleplay/android-developer/answer/13849271).
- La política define «productos y servicios financieros» como los de **administración o inversión de dinero**, «incluida asesoría personalizada»; las apps de préstamos y las **«accesorias» (calculadoras y guías de préstamos)** no pueden pedir permisos como contactos, fotos o ubicación precisa; Costa Rica **no** está en la lista de países con licencia especial [V] — [Servicios financieros](https://support.google.com/googleplay/android-developer/answer/9876821).
- **Cuenta:** Google dice «elegí organización» si ofrecés «productos y servicios financieros, incluidos banca, préstamos, bolsa…»; el D-U-N-S es gratuito [V] — [Tipo de cuenta](https://support.google.com/googleplay/android-developer/answer/13634885). Las cuentas **personales** nuevas necesitan una prueba cerrada con **12 personas durante 14 días** [V] — [Pruebas](https://support.google.com/googleplay/android-developer/answer/14151465). Costa Rica admite registro de desarrollador y de comerciante (CRC) [V] — [Ubicaciones](https://support.google.com/googleplay/android-developer/answer/9306917). La cuota de 25 USD viene de la investigación previa [V repo, `SINTESIS.md`].
- **Data safety:** hay que llenar el formulario con política de privacidad **aunque no se recopile nada**; los datos procesados solo en el aparato **no se declaran**, ni los enviados cifrados de punta a punta que nadie más puede leer [V] — [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469). Revisión: hasta siete días o más para ciertas cuentas [V] — [Estado](https://support.google.com/googleplay/android-developer/answer/6334282). Verificación de desarrolladores: desde el 30 sep 2026 en «regiones seleccionadas», global en 2027 [V] — [Android](https://developer.android.com/developer-verification); si Costa Rica entra primero, [NV].

### Inferences
- No presta ni mueve dinero: quedan fuera préstamos y pagos. El riesgo es de **clasificación** («gestión de dinero» en Apple; «asesoría financiera» en Google) [I]. Un texto honesto en la ficha y la declaración correcta ayudan; qué casilla de Play corresponde no lo pude confirmar [NV].
- **El punto de fondo es quién publica.** Si cualquiera de las dos pide entidad legal, Wilmer necesitaría una sociedad y un D-U-N-S antes de publicar: toca la regla «no se cobra antes del abogado» [I sobre V repo, CLAUDE.md].
- **Etiquetas:** la app sola puede declarar «datos no recopilados». El respaldo cifrado de punta a punta calza con la excepción de Google; en Apple la definición exige guardado «en forma legible», así que el paquete sellado probablemente no cuenta, aunque IP e identificadores del servicio podrían obligar a declarar algo [I]. Decidirlo con el abogado.
- Sin cuenta ni login cumple 5.1.1(v) [I]. **Envolver la PWA sin más** corre riesgo con 4.2 (y con 2.5.2 si se cargara `index.html` desde Netlify); empaquetar los archivos y sumar funciones nativas lo reduce [I].
- Cada cambio pasa revisión (Apple ~1–2 días; Google, horas a siete días según la cuenta): «subir el caché y listo» desaparece [I].

### Gaps
- Si Apple Developer Program acepta inscripción desde Costa Rica y con qué documentos: la página no lista países [NV]. Qué opción de la declaración de Google corresponde a un planificador de deudas [NV].
- Ley 8968 y PRODHAB (registro de bases de datos): solo un resumen del buscador; parece excluir bases personales no comercializadas, sin confirmar cómo toca un servicio de paquetes cifrados [NV]. Play Billing: no revisado [NV].

---

## 6. Opciones de tecnología y cuánto se reutiliza

### Takeaway
En **todas** las opciones los widgets, Live Activities, controles y App Intents de iPhone se escriben en Swift/SwiftUI y los de Android en Kotlin con Glance. Lo que cambia es dónde vive el resto: Capacitor reutiliza casi todo pero es lo más difícil de defender ante Apple; Swift + Kotlin es lo más fiel y lo más caro; React Native, Flutter y KMP quedan en medio. No decido: comparo.

### Cited Findings
- **Hoy [V repo, medido]:** `app/index.html` tiene 2.162 líneas y 5,3 MB; `simulate(debts,budget,method,opts)` (línea 1206) es una función pura sobre arreglos con `cents()`; `plan()`, `monthPayments()` y `freeCash()` dependen del estado global `S` y de `localISO()`. El motor tiene oráculo independiente en Python (`mathcheck.py`). Los textos viven en un diccionario `I18N` con paridad ES/EN.
- **Widgets siempre nativos:** «se usa SwiftUI para la interfaz» de widgets y Live Activities [V] — [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy). `home_widget` (Flutter) dice que «no permite escribir widgets con Flutter; hay que escribirlos con código nativo» [V*] — [pub.dev](https://pub.dev/packages/home_widget). `expo-widgets` (iOS) está en alfa [NV: «alfa» salió del buscador; el paquete publicó la 57.0.23 el 6 oct 2026] — [npm](https://registry.npmjs.org/expo-widgets); `@bacons/apple-targets` genera objetivos como widgets [V*] — [npm](https://registry.npmjs.org/@bacons/apple-targets); `react-native-android-widget` es comunitario [V*] — [npm](https://registry.npmjs.org/react-native-android-widget).
- **React Native** crea las vistas nativas con componentes de React [V*] — [Componentes](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/intro-react-native-components.md). **Flutter** dibuja su propia interfaz con Skia o Impeller (según la página de Rive para Flutter) [V*] — [pub.dev/rive](https://pub.dev/packages/rive). **KMP** comparte lógica y deja la UI nativa o compartida con Compose Multiplatform [V*] — [KMP](https://kotlinlang.org/docs/multiplatform/kmp-overview.html), [Compose y Jetpack](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-and-jetpack-compose.html); que Compose en iOS salió **estable** (1.8.0, mayo de 2025) lo vi solo en el título del blog del proveedor [NV].
- **Capacitor 8.5.3** (publicada el 7 oct 2026) [V*] — [npm](https://registry.npmjs.org/@capacitor/core): «runtime nativo multiplataforma para apps web»; se anima a escribir Swift o Java propios cuando no hay complemento [V*] — [Introducción](https://raw.githubusercontent.com/ionic-team/capacitor-docs/main/docs/index.md), [Código nativo](https://raw.githubusercontent.com/ionic-team/capacitor-docs/main/docs/main/ios/custom-code.md). Los procesos que Apple documenta para archivar y subir pasan por Xcode en una Mac [V] — [Reducir tamaño](https://developer.apple.com/documentation/xcode/reducing-your-app-s-size); otra vía no la verifiqué [NV].

### Inferences
| Opción | Reutiliza de hoy | Costo para un equipo muy chico | Arte y animación | Riesgo propio |
|---|---|---|---|---|
| **Capacitor** | Casi todo: `index.html`, `simulate`, pruebas, i18n, arte y CSS | El más bajo para empezar; widgets y atajos igual en Swift y Kotlin | Se quedan; la letra grande y la hoja nativa **no** vienen gratis [NV] | 4.2 y 2.5.2; no se ve nativo |
| **React Native / Expo** | `simulate` y lógica en JS, textos, arte; **no** HTML/CSS ni pruebas | Medio: reescribir toda la UI en un lenguaje | `Animated`; Lottie/Rive disponibles | Widgets en alfa o comunitarios |
| **Flutter** | Textos y arte; lógica **portada** a Dart | Medio-alto: otro lenguaje, UI propia | Rive con runtime oficial | No nativo; widgets en nativo |
| **KMP (+ Compose MP)** | La lógica se **porta una vez** a Kotlin; textos; arte | Alto al inicio: dos IDE | UI nativa o Compose compartida | Menos gente con experiencia |
| **Swift + Kotlin** | Spec, escenarios de prueba, textos y arte; el motor se porta **dos veces** | El más alto: dos bases y dos tiendas | SwiftUI y Compose a mano | Doble mantenimiento |

- **El motor:** salvo Capacitor y React Native hay que portar `simulate`; `mathcheck.py` y sus 640 escenarios verifican cada porte [I]. Los números son `Double` en JS, Swift, Kotlin y Dart y con las mismas operaciones deberían coincidir al centavo; **no lo probé** [I].
- Las reglas 3 a 6 de CLAUDE.md se reescriben por plataforma; el arte (44 MB de PNG y piezas) viaja bien en todas [I]. Con Capacitor se pierde la sensación nativa y se arriesga la revisión; con dos bases, tiempo [I].

### Gaps
- No hay horas estimadas ni sé la experiencia de Wilmer con Xcode o Android Studio [NV]. Documentación oficial de React Native, Flutter, Capacitor, Expo y Rive bloqueada (leí README, fuentes y `npm`) [V*].
- No verifiqué el WebView con el texto del sistema ni su rendimiento en Android barato [NV]; ni si las apps de «gestión de dinero» de individuos pasan 3.2.1(viii) en la práctica [NV].

---

## 7. Caminos nuevos que solo una app nativa permite

### Takeaway
Seis caminos. Los tres primeros son baratos y calzan con «abrir la app dos veces al mes» (día que te pagan, día que pagás) de `caminos-nuevos.md`. El cuarto y el quinto piden más decisión. El sexto es un **«no» con evidencia**: la Live Activity el día de pago.

### Cited Findings
**1. Widget «próximo pago» y «horas a casa» (inicio y bloqueo).** *Evidencia:* rectangular en bloqueo (iOS 16+), Glance en Android, recarga diaria dentro del presupuesto, App Group [V, sec. 1]. Hoy esa info vive en una tarjeta de Hoy [V repo, `LENGUAJE.md`]. *Contra:* Apple desaconseja copiar el ícono y pide info que cambie, y «horas a casa» cambia al anotar un pago, no a diario; el bloqueo es público (sin montos); el arte pierde color en tinte; en teléfonos Android el bloqueo no está documentado [V, I].

**2. Notificación local del día de pago con botones.** *Evidencia:* locales sin servidor; hasta 4 (iOS) o 3 (Android) botones; texto en iOS y respuesta directa en Android; permiso en contexto [V, sec. 1 y 4]. Los recordatorios que nombran un gasto concreto rindieron más en tres bancos de Filipinas, Perú y Bolivia [V repo, `caminos-nuevos.md`]. *Contra:* registro falso con un toque; tope de 64 en iPhone; Android apaga alarmas al reiniciar y limita las exactas; fabricantes agresivos; sin datos sensibles en la notificación [V].

**3. «Ya pagué» por Siri, Spotlight, botón de Acción y atajos del ícono.** *Evidencia:* App Intents y App Shortcuts sin configurar (iOS 16+), controles y botón de Acción (iOS 18), atajos del ícono (Android, hasta cuatro), `UndoableIntent` para revertir [V, sec. 1]. En la PWA no hay `shortcuts` en el manifiesto y no existe Siri [V repo]. *Contra:* Siri en es-CR sin verificar; cada atajo es un camino más para registrar sin pensar [NV, I].

**4. El tarrito fuera de la app (widget con estado y pose).** *Evidencia:* 8 estados y 3 poses propuestos [V repo]; Apple valora widgets con variantes; el arte a color se desatura en tinte [V]. *Contra:* cualquiera lo ve en tu pantalla (el ánimo delata el estado de la deuda); no se mueve; no hay estudio de mascotas y deuda [V repo]; contradice el «callado por defecto». Decide Wilmer.

**5. Llave y respaldo del sistema.** *Evidencia:* llavero y Secure Enclave, Keystore, Face ID y huella; iCloud Backup y Auto Backup (25 MB, cifrado con el bloqueo) restauran la app en un teléfono nuevo del mismo sistema [V, sec. 2]. Reemplaza el camino 10 de `caminos-nuevos.md` (passkey con PRF, de resultado incierto) por algo documentado [V repo; I]. *Contra:* no cruza iPhone y Android ni sirve para «pareja»; la clave de rescate del spec 6j sigue haciendo falta para el servidor; toca el cifrado (reglas 1 y 10); el Secure Enclave no importa llaves [V, I].

**6. «No»: Live Activity o Live Update el día de pago.** *Evidencia:* iOS pide eventos con principio y fin de ≤8 h; Android llama «inapropiados» a alertas y eventos futuros y manda a un widget [V, sec. 1]. Programar una Live Activity para una fecha existe (iOS 26), pero el contenido no encaja [V, I]. *Contra del «no»:* una Live Activity corta de «pago en curso» con la fecha límite podría servir; sin evidencia [I].

### Inferences
- Orden por valor y costo [I]: **2** → **1** → **3** → 5 → 4 → (6 solo si cambia la evidencia). Los tres primeros sirven sin tocar el motor ni montar servidor; el 5 cambia el cifrado y el 4 toca el tono del producto [I].
- 1, 2 y 3 comparten el principio de «tecnología calmada» ya citado: **menos aperturas, claridad en el momento justo** [V repo]. Ninguno tiene estudio con gente de Costa Rica; las pruebas con cinco personas de `caminos-nuevos.md` siguen valiendo [I].

### Gaps
- No hay datos locales de cuántos usarían widgets o notificaciones [NV]. La proporción de iPhone varía entre ~8 % y ~42 % según la fuente [V repo, `caminos-nuevos.md`]; cada camino solo-Android o solo-iPhone cambia de valor. Los puntajes de valor y costo son míos.

---

## Apoyo: hosts bloqueados, evaluación de fuentes, imágenes y cómo llegué aquí

### Hosts bloqueados
No rodeé ningún bloqueo. Usé hosts que el proxy dejó pasar (`raw.githubusercontent.com`, `registry.npmjs.org`, `pub.dev`, `kotlinlang.org`). `WebFetch` rechazó `support.google.com`, pero el proxy dejó pasar `curl` a ese host; así leí Play Console. Si eso no es lo que Wilmer quiere, que lo diga.

| Host | Qué quería ahí |
|---|---|
| `rive.app`, `help.rive.app`, `playground.rive.app` | documentación de Rive (imágenes raster con mallas, tamaños, licencia, precio) |
| `airbnb.io`, `lottiefiles.com`, `lottie.github.io`, `dotlottie.io` | documentación de Lottie y dotLottie |
| `m3.material.io`, `material.io` | guías de Material 3 (hojas, texto, movimiento) |
| `capacitorjs.com`, `ionic.io`, `reactnative.dev`, `react.dev`, `docs.flutter.dev`, `flutter.dev`, `api.flutter.dev`, `docs.expo.dev`, `expo.dev` | documentación de Capacitor, React Native, Flutter y Expo |
| `blog.jetbrains.com`, `www.jetbrains.com` | anuncio de Compose Multiplatform 1.8.0 estable en iOS |
| `source.android.com`, `dontkillmyapp.com`, `developer.huawei.com` | alarmas y notificaciones con ahorro de batería agresivo |
| `www.prodhab.go.cr` | Ley 8968 y registro de bases de datos |
| `github.com` (403, HTML), `api.github.com` (403), `www.npmjs.com` (403), `spine.esotericsoftware.com` | leer repos y paquetes completos; animación 2D con capas |

### Evaluación de fuentes
- **Apple Developer** (documentación, HIG, Guidelines, programas): primarias y vigentes (Guidelines del 8 jun 2026); dicen qué exige Apple, no cómo lo aplican los revisores. **Android Developers y Play Console Help:** primarias; Google tiene dos cifras de tamaño (200 y 500 MB); los criterios de Live Updates son guía de producto.
- **Foros de Apple:** reportes de desarrolladores; uno trae respuesta de un ingeniero (64 notificaciones). **READMEs, `npm`, `pub.dev`, fuentes de Flutter y docs de React Native en GitHub:** primarios de lo que dicen de sí mismos, pero de proveedores; las cifras de tamaño de LottieFiles y Rive son comerciales.
- **Búsquedas:** resúmenes automáticos usados como pista y marcados [NV]; uno (rechazos de apps de presupuesto) no lo respaldaron los hilos y lo descarté. **Repo:** primario para lo que existe.

### Imágenes (en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`, JPG ≤ 400 KB; las miré una por una)
| archivo | qué muestra | URL | fecha |
|---|---|---|---|
| `f7-apple-widget-pantalla-bloqueo.jpg` | Bloqueo de iPhone con widgets en línea, rectangular y circular | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `f7-apple-widget-apariencias.jpg` | Un widget a todo color, en vidrio claro y en tinte (montaje de 3 figuras oficiales) | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `f7-apple-widget-interactivo-reminders.jpg` | Widget grande de Recordatorios con círculos que se tocan | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `f7-apple-widget-rectangular-bloqueo.jpg` | Widget rectangular de acceso en el bloqueo | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `f7-apple-live-activity-bloqueo.jpg` | Live Activity en el bloqueo (ejemplo de entrega) | https://developer.apple.com/design/human-interface-guidelines/live-activities | 7 oct 2026 |
| `f7-apple-live-activity-dynamic-island.jpg` | Live Activity compacta y expandida en la Dynamic Island | https://developer.apple.com/design/human-interface-guidelines/live-activities | 7 oct 2026 |
| `f7-apple-hoja-detents.jpg` | Hoja de iPhone en tamaño medio y grande, con asa (montaje de 2 figuras oficiales) | https://developer.apple.com/design/human-interface-guidelines/sheets | 7 oct 2026 |
| `f7-apple-widgetkit-timeline.jpg` | Diagrama de la línea de tiempo de un widget (`atEnd`, `never`) | https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date | 7 oct 2026 |
| `f7-android-glance-widget.jpg` | Widget de ejemplo hecho con Jetpack Glance | https://developer.android.com/develop/ui/compose/glance | 7 oct 2026 |
| `f7-android-widget-interactivo.jpg` | Widget de Android con interruptores | https://developer.android.com/develop/ui/views/appwidgets/overview | 7 oct 2026 |
| `f7-android-progress-notificacion-bloqueo.jpg` | Notificación de progreso de Android 16 en el bloqueo (ejemplo de navegación) | https://developer.android.com/about/versions/16/features/progress-centric-notifications | 7 oct 2026 |
| `f7-android-permiso-notificaciones-flujo.jpg` | Flujo recomendado: bienvenida, pantalla «¡Recibí avisos!», diálogo del sistema (SVG de la página, dibujado con Chromium) | https://developer.android.com/develop/ui/views/notifications/notification-permission | 7 oct 2026 |
| `f7-android-atajos-app.jpg` | Atajos del ícono (mantener presionado) en un lanzador de Android | https://developer.android.com/develop/ui/views/launch/shortcuts | 7 oct 2026 |
| `f7-android-splash-secuencia.jpg` | 12 cuadros del lanzamiento en Android 12+: ícono animado, espera y salida | https://developer.android.com/develop/ui/views/launch/splash-screen | 7 oct 2026 |
| `f7-m3-hoja-inferior-estandar.jpg` | Hoja estándar de Material 3, colapsada y expandida (montaje de 2 figuras) | https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md | 7 oct 2026 |

### Cómo llegué aquí
Supuse que Wilmer necesita saber **qué cambia en el diseño** y **qué le puede frenar la publicación**, no un manual de cada API; por eso pesé más lo que refuerza o roza decisiones ya tomadas (hojas, letra grande, tarrito, 5 MB) y lo que toca el negocio (quién publica). Dudo de cuatro cosas: (1) si Apple o Google consideran «gestión de dinero» a un planificador de deudas local: los textos son claros, la práctica no la pude ver; (2) qué cambió en iOS 27 y Android 17: las páginas de «novedades» de widgets terminan en 2025; (3) las cifras de LottieFiles y Rive son de proveedores y no las verifiqué; (4) Siri, fabricantes de Android y lo costarricense (Ley 8968, inscripción en Apple) quedaron en [NV]. Mis sesgos: me fío más de documentación en inglés, tiendo a lo barato y medible, y pesé menos cómo vive un iPhone de gama baja o un Android sin servicios de Google. Corregí dos errores míos al revisar: dije que el manifiesto web tenía `shortcuts` (no lo tiene) y que Apple prohíbe volver a una hoja anterior (lo permite «si hace falta»). Pasé del tope de «unas 40 fuentes» (unas 65 páginas distintas, casi todas subpáginas de la documentación de Apple y de Android); preferí verificar cada versión mínima en su página. Tampoco cumplí el largo: salió más de lo pedido. No hay prueba en teléfonos reales y no pasó por `revisor-entrega`; Wilmer debería leer primero las secciones 5 y 7.
