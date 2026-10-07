# Escéptico · F7 «App nativa (iOS y Android)»

Fecha: 2026-10-07. Reviso `docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/app-nativa.md` y sus 15 imágenes `f7-*.jpg`, sin cambiarlos. No toqué el repo, no creé cuentas, no pagué, no instalé nada, no abrí ningún `.xlsx` y no imprimí la línea `const WEBP=` de ningún `index.html` (usé `grep -v '^const WEBP='` en un archivo temporal que borré).

**Marcas.**
- **[V]** lo comprobé yo directamente: archivos del repo, comandos que corrí, imágenes que miré.
- **[V\*]** página primaria de Apple, Android, Google u otro sitio abierta con `WebFetch` (toda la lectura web fue así): el texto me lo devuelve un modelo pequeño que resume y cita. Las citas clave las pedí en llamadas separadas y salieron iguales; aun así, no es lo mismo que leer la página entera.
- **[R]** solo resumen del buscador o de un tercero.
- **[I]** inferencia mía.
- **[NV]** no verificado.

**No comprobado en:** iPhone, Android real, App Store Connect, Play Console, Netlify. Ninguna cuenta de desarrollador fue consultada. Todo lo que sigue es lectura de documentación y de fichas públicas de la tienda.

---

## 1. Veredicto general

El informe es honesto con sus límites y **casi todos los hechos técnicos que revisé existen en la fuente**: versiones mínimas, 40–70 recargas, 64 pendientes, 4 y 3 botones, 8 horas de Live Activity, lista de «inapropiados» de Android, 200 % de letra en Android, el permiso de notificaciones de Android 13, el requisito de target 36 de Google Play y la cita de las hojas. Ninguno de los hallazgos que pesan resultó **falso en su hecho**. Lo que hay que corregir es de **alcance y de peso**:

1. **Quién puede publicar (lo que más pesa): no es falso, pero está incompleto en los dos lados.**
   - **Apple.** El informe copia bien 3.2.1(viii) y recorta 5.1.1(ix): se le cayó la segunda cláusula, «**or that require sensitive user information**». Esa cláusula es la que Apple App Review cita en rechazos reales a apps que no son financieras (hallé uno de un juego de preguntas con una cuenta individual). Salario y deudas son justo lo que la etiqueta de privacidad de Apple llama «Other Financial Info». Por otro lado, **hay planificadores de deudas de personas individuales vivos y actualizados en la App Store, uno de ellos en la tienda de Costa Rica** (ver sección 3). El miedo de que 3.2.1(viii) «frene todo» está **mal calibrado**: esa frase se usa en rechazos de apps de préstamos, no de planificadores. El de 5.1.1(ix) es más difícil de descartar.
   - **Google.** El informe dice que Google «recomienda» cuenta de organización. Varias vías independientes ([R], páginas de Google que no pude abrir) dicen que Google **exige** («must register as an Organization») a quien ofrezca «productos y servicios financieros», desde el anuncio del 17 de julio de 2024. Si es cierto, «recomienda» **asusta de menos**. Lo que no sé es si un planificador cae en esa definición. Eso lo decide Google y lo aconseja un abogado.
2. **La cifra «27 scripts de Playwright» es falsa para el repo de hoy.** Hay 24 `.py` en `pruebas/` (23 con Playwright y un corredor), más 38 en `pruebas/v751/`. Total: 62 `.py`, 61 con Playwright.
3. **`mathcheck.py` sirve como oráculo, pero con tres matices:** solo cubre `simulate` y `monthSplit` (de ~186 funciones), no exige «al centavo» (tolera 0,5 colones, y en los 240 escenarios base ni mira los intereses) y los escenarios no se pueden exportar tal como está.
4. **«3,1×» en iOS es la razón del texto «Body», no el máximo.** Los estilos chicos suben hasta ~3,6× en AX5.
5. **La tabla de tecnologías carga el riesgo de Apple sobre Capacitor sin contar lo que lo atenúa**, y le falta lo que más pesa para un equipo de una persona que no programa: la Mac, dónde vive el dato (el sistema puede borrar el `localStorage` de un WebView y un widget no lo puede leer), la migración desde la PWA y el mantenimiento anual obligatorio.
6. **Lo que el informe dejó como [NV] y yo pude cerrar:** iOS 27 (salió el 14 sep 2026) y Android 17 (junio de 2026) no cambian ningún hallazgo clave; sí agregan cosas (sección 4b). Compose Multiplatform en iOS ya figura como estable.
7. **Un punto de método:** lo leído en Play Console por `curl` coincide casi todo con lo que pude comprobar por otra vía, **salvo el punto que más pesa** (organización: «recomienda» contra «must»). Ese punto hay que tratarlo como no resuelto.

Ningún entregable debería salir a Wilmer con «no se sabe si hace falta una sociedad». Lo que se puede decir con evidencia está en la sección 3.

---

## 2. Tabla de hallazgos

Leyenda: **Se sostiene** / **Con matices** / **Falso o incompleto**.

| # | Hallazgo del informe | Veredicto | Evidencia | Corrección propuesta |
|---|---|---|---|---|
| 1 | Apple 3.2.1(viii) y 5.1.1(ix): «gestión de dinero» y «servicios financieros» deben venir de la institución y de una entidad legal | **Con matices** (el texto de 3.2.1(viii) está bien; 5.1.1(ix) está recortado) | Textos exactos en la sección 3 [V\*]. 3.2.1(viii) usa «should» y exige licencias. 5.1.1(ix) dice «highly regulated fields **or that require sensitive user information**». En los hilos del foro, la frase de 3.2.1(viii) aparece en rechazos de apps de **préstamos** (776099, 780643) [V\*]; 704470 no es un rechazo, es una pregunta hipotética sobre mover dinero [V\*]. 5.1.1(ix) sí aparece en rechazos: un juego de preguntas con cuenta individual (hilo 703944, abril de 2022) y una app de salud (750018, abril de 2024) [V\*]; el texto de App Review: «The account that submits the app must be enrolled in the Apple Developer Program as an organization, and not as an individual» [V\*]. | Copiar 5.1.1(ix) completo, con la cláusula de «información sensible». Decir que 3.2.1(viii) en la práctica se cita contra préstamos y mover dinero, y que 5.1.1(ix) es el que puede tocar a Homecoming. Pasar la pregunta al abogado (sección 3). |
| 2 | «No hallé un planificador local rechazado por eso» | **Se sostiene, y hay evidencia en contra del miedo** | Yo tampoco lo hallé [V\*]. Además hallé **cinco planificadores de deudas con vendedor persona natural en Finanzas**, uno en la tienda de Costa Rica, cuatro con versiones recientes (la ficha da día y mes, no siempre el año) (tabla de la sección 3) [V\*]. Sesgo: veo lo que sobrevivió; lo rechazado no aparece. | Agregar la tabla de casos y la salvedad «sobrevivientes, no prueba de que Apple no rechace». |
| 3 | Google «recomienda» cuenta de organización con D-U-N-S a quien ofrezca «productos y servicios financieros» | **Incompleto, probablemente subestima** | La página de tipo de cuenta (13634885) dice «elegí organización» según el buscador [R]. El anuncio de política del 17 jul 2024 y «Play Console Requirements» (10788890) dicen, según el buscador, que quien ofrezca «financial products and services, health, VPN, government» «**must register as an Organization**» [R]. La definición de la política de servicios financieros: «management or investment of money and cryptocurrencies, including personalized advice» [R]. `support.google.com` y `play.google` están bloqueados para mí. | Cambiar «recomienda» por «según el anuncio de julio de 2024 exige, [R], falta confirmar en la fuente». Marcar [R]. Preguntar al abogado si una app que sugiere un orden de pago es «asesoría personalizada». |
| 4 | Versiones mínimas: widgets iOS 14, bloqueo 16, interactivos 17, controles 18; permiso de notificaciones Android 13; Live Updates Android 16 | **Se sostiene** | WidgetKit: iOS 14.0 [V\*]; `accessoryRectangular`: iOS 16.0 [V\*]; `Button(intent:)`: iOS 17.0 [V\*]; interactividad: «iOS 17 introduced…» y con el teléfono bloqueado los botones están inactivos [V\*]; controles: entradas de junio de 2024 [V\*]; ActivityKit: iOS 16.1 [V\*]; POST_NOTIFICATIONS: «Android 13 (API level 33)» [V\*]; Live Updates: «Android 16 introduces progress-centric notifications» [V\*]. Matiz: la firma `request(…startDate:)` que el informe cita para programar Live Activities **está marcada como obsoleta en 26.0** y reemplazada por `request(…start:)` [V\*]. | Citar `request(…start:)`. Todo lo demás, dejarlo. |
| 5 | Límites: 40–70 recargas al día, 64 notificaciones pendientes, 4 botones (iPhone) y 3 (Android) | **Se sostiene, con tres matices** | 40–70: «a daily budget typically includes from 40 to 70 refreshes» para un widget que el usuario mira seguido; entradas separadas «at least about 5 minutes»; hay período de aprendizaje; en StandBy no cuenta [V\*]. 64: lo dice un ingeniero de Apple en el foro, enero de 2026 [V\*]; la página de programación local no lo menciona [V\*]. Botones: iOS «up to four buttons» en la vista de detalle de la notificación [V\*]; Android «up to three action buttons» [V\*]. Matices: (a) 40–70 es «típico», no tope duro; (b) **una notificación con disparador de calendario que se repite cuenta como una sola pendiente** [I; el repeat sí está documentado, V\*]: un recordatorio mensual no necesita ~30 programadas; lo que se pierde es el contenido dinámico; (c) los 4 botones valen para la vista expandida. | Cambiar la regla «programar ~30 y reprogramar al abrir» por «un disparador repetido por día de pago, más pocos extras; reprogramar al abrir si el texto debe cambiar» [I]. |
| 6 | Live Activities: Apple las limita a hasta 8 horas; Android llama «inapropiadas» a las alertas y a los eventos de calendario futuros; por eso «Live Activity el día de pago: no» | **Se sostiene en los hechos; el «no» de iOS es juicio, no regla** | ActivityKit: «can be active for up to eight hours»; después sale de la isla y queda hasta 4 h más en el bloqueo, máximo 12 [V\*]. HIG (16 dic 2025): «work best for … activities that don't exceed eight hours», «Offer Live Activities for tasks and events that have a defined beginning and end», «Avoid displaying sensitive information» [V\*]. Programar para una fecha existe (iOS 26) [V\*]. Android: «Inappropriate uses: Ads, promotions, chat messages, alerts, upcoming calendar events, and quick access to app features»; «use an app widget or a custom Quick Settings tile»; los fabricantes pueden sumar criterios [V\*]. | Decir: en Android está documentado; en iPhone es guía («work best») más tope duro de 8 h; programar una para la mañana de pago cabe técnicamente, solo que no es «una tarea con principio y fin». El «no» queda como decisión de producto [I]. |
| 7 | Capacitor: Apple rechaza «sitios empaquetados» (4.2) y apps que descargan código que cambia funciones (2.5.2) | **Con matices; el riesgo está bien nombrado y mal pesado** | Textos exactos en la sección 3. 4.2: «elevate it beyond a repackaged website»; 2.5.2: «may not download, install, or execute code which introduces or changes features or functionality» [V\*]. Un rechazo real de 4.2 a una app Capacitor, enero de 2026: contenido de un tercero, «not sufficiently differentiated from web browsing», Core Location y compartir «not robust enough» [V\*]. Que hay muchas apps Capacitor en la tienda: solo [R]. Nada en 2.5.2 prohíbe empaquetar los archivos web dentro de la app. | Separar tres casos: (a) envoltorio de una URL remota: riesgo alto; (b) web empaquetada sin funciones nativas: riesgo medio; (c) web empaquetada más widget, notificaciones locales y atajos: es lo que 4.2 quiere ver [I]. Nunca `server.url` remoto ni bajar JS que cambie funciones. Si se usa un generador comercial de apps, mirar 4.2.6 [V\*]. |
| 8 | Dynamic Type hasta 3,1× en iOS (AX5) y hasta 200 % en Android | **Con matices** | Body: 17 pt a 53 pt = 3,12× [V\*, HIG tipografía]. Otros estilos (tabla de la HIG, por resumen de herramienta, [V\*]): Large Title 34→60 (1,76×), Title 1 28→58, Title 3 20→55, Subhead 15→49, Footnote 13→44 (3,38×), Caption 1 12→43, Caption 2 11→40 (3,64×). Android 14: «font scaling up to 200%» con «nonlinear scaling curve»; usar `sp` y no suponer relleno en `sp` [V\*]. | Escribir «hasta ~3,6× en el texto chico; probar todos los estilos en AX5». En Android el 200 % es el tope del ajuste: el texto grande crece menos. |
| 9 | Etiquetas de privacidad: con todo en el teléfono y respaldo cifrado de punta a punta, la app puede declarar «datos no recopilados» | **Se sostiene, con una laguna** | Apple: «Collect … transmitting data off the device in a way that allows you and/or your third-party partners to access it for a period longer than what is necessary…»; otra versión en la misma página: «…and storing it in a readable form…»; «Data that is processed only on device is not "collected"»; ejemplo: un IP que no se retiene no se declara [V\*]. «Other Financial Info» = «salary, income, assets, debts» [V\*]. Apple **no** parece tener una excepción explícita de cifrado de punta a punta: una búsqueda de «encrypt» sobre la página no halló nada [V\*; la búsqueda la hizo la herramienta, no yo]. Google: lo que solo se procesa en el aparato y lo cifrado de punta a punta que nadie más puede leer no se declara, pero el formulario y la política de privacidad igual son obligatorios [R]. Apple pide política de privacidad en la ficha y en la app (5.1.1(i)) [V\*]. | Dejar el informe como está y sumar: la laguna es **el cumplimiento de exportación de cifrado** (sección 4d). La respuesta final para Apple depende de si el servidor del respaldo puede «acceder» a algo legible [I]; al abogado. |
| 10 | Hojas: Apple permite una hoja que vuelve a otra «si hace falta»; otro escéptico citó «Display only one sheet at a time» | **Las dos son ciertas; el informe es generoso** | HIG Sheets (24 mar 2026), texto completo [V\*]: «Display only one sheet at a time from the main interface. When people close a sheet, they expect to return to the parent view or window. **If closing a sheet takes people back to another sheet, they can lose track of where they are in your app.** If something people do within a sheet results in another sheet appearing, close the first sheet before displaying the new one. If necessary, you can display the first sheet again after people dismiss the second one.» «Back» es para pasos de un flujo o jerarquía: «It isn't intended to dismiss a sheet.» | Citar el párrafo completo. «Volver a la hoja de origen» (v7.29) es **la excepción permitida «si hace falta»**, no la regla; y la HIG advierte que ese patrón puede desorientar. Implementar: cerrar la segunda, y reabrir la primera después, no apilar. |
| 11 | Repo: `app/manifest*` no tiene `shortcuts` | **Se sostiene** | `app/manifest.webmanifest` es el único; no contiene la palabra `shortcuts`; claves: name, short_name, start_url, display, orientation, scope, theme_color, background_color, description, lang, categories, icons [V]. | Nada. |
| 12 | Repo: «27 scripts Playwright» | **Falso** | `pruebas/`: 24 `.py` en la raíz (23 importan Playwright; `v751test.py` solo corre los de `v751/`), 38 `.py` en `pruebas/v751/` (todos con Playwright), 1 `.mjs`. Total 62 `.py`, 61 con Playwright. Las instrucciones del proyecto (raíz del repo) listan 24 comandos. Hay un «27 de 27 pruebas» en la síntesis del 2 oct (suite vieja); quizá de ahí salió el 27 [I]. | Escribir «24 scripts en la raíz (23 con Playwright) y 38 en `v751/`». El argumento («no ven vistas nativas») se mantiene, pero **sí siguen sirviendo para la capa web si se elige Capacitor**: la tabla del informe se contradice. |
| 13 | Repo: `mathcheck.py` sirve como oráculo para un motor reescrito en otro lenguaje | **Con matices** | Reimplementa en Python las reglas (`sim`, `rank`, `due_min`, `split`) y las compara con `simulate` y `monthSplit` de la app **dentro de Chromium vía Playwright**. 120 escenarios × 2 métodos = 240; 200 extras × 2 = 400 ✓ [V]. Matices: (a) cubre 2 de unas 186 funciones declaradas (contadas con `grep` sin la línea del arte); no cubre `plan`, `monthPayments`, `freeCash`, ahorro, aguinaldo, fechas ni el cifrado del respaldo (WebCrypto: AES-GCM, HKDF, PBKDF2) [V]; (b) los 240 base solo exigen meses y mes de pago de cada deuda, **los intereses solo se registran**; los 400 exigen intereses con tolerancia de 0,5 colones, no «al centavo» [V]; (c) los escenarios se generan con `random.seed` dentro del script, no hay archivo de casos; (d) `split()` usa `round()` de Python (empates al par) y Swift o Kotlin redondean distinto en empates [I]. | Antes de portar: exportar los casos y las salidas de `sim()` a JSON (script nuevo, sin tocar el actual); decidir y probar el redondeo en empates; escribir vectores de prueba aparte para el cifrado del respaldo. |
| 14 | Tabla de tecnologías y de cuánto se reutiliza | **Con matices** (sesgo moderado y huecos) | Sección 4a. | Ver 4a. |
| 15 | «Qué pasó en iOS 27 y Android 17: [NV]» | **Cerrable** | Sección 4b. Ninguna cifra clave cambia. | Reemplazar [NV] por la lista de 4b. |
| 16 | Play Console leído por `curl` | **Con matices** | Sección 4c. | Etiquetar como «no reproducido» y resolver el punto de la organización. |

También revisé, y se sostienen: cuenta de Apple de 99 USD como persona o como organización (entidad legal con D-U-N-S; «We do not accept DBAs, fictitious business names, trade names, or branches») [V\*]; TestFlight con hasta 10.000 probadores externos y primer build aprobado por App Review [V\*]; Google Play target 36 desde el 31 ago 2026, prórroga al 1 nov [V\*]; en Android 16 no se puede salir del borde a borde con target 36 y el «atrás predictivo» viene activado [V\*]; Auto Backup de 25 MB cifrado con el bloqueo (Android 9+) [V\*]; atajos del ícono, «most supported launchers display up to four shortcuts» [V\*]; Glance «in active development» y «not directly interoperable» con Compose [V\*]; las 15 imágenes `f7-*` coinciden con sus leyendas (las miré una por una; ninguna es de una app de finanzas: son de agenda, entregas, clima, deportes y viajes).

---

## 3. Quién puede publicar

### 3.1 Los textos exactos

**Apple, App Review Guidelines (última actualización 8 de junio de 2026)** [V\*, página `developer.apple.com/app-store/review/guidelines/`; cada frase pedida por separado].

- **3.2.1(viii):** «Apps used for financial trading, investing, or money management should be submitted by the financial institution performing such services and must have necessary licensing and permissions in the locations where you make them available.»
- **5.1.1(ix):** «Apps that provide services in highly regulated fields (such as banking and financial services, healthcare, gambling, legal cannabis use, air travel and crypto exchanges) or that require sensitive user information should be submitted by a legal entity that provides the services, and not by an individual developer.»
- **3.2.2(ix)** (préstamos, para ubicar el contexto): «Apps offering personal loans must clearly and conspicuously disclose all loan terms, including but not limited to equivalent maximum Annual Percentage Rate (APR) and payment due date. Loan apps may not charge a maximum APR higher than 36%, including costs and fees, and may not require repayment in full in 60 days or less.»
- **4.2:** «Your app should include features, content, and UI that elevate it beyond a repackaged website. If your app is not particularly useful, unique, or "app-like," it doesn't belong on the App Store.»
- **2.5.2:** «Apps should be self-contained in their bundles, and may not read or write data outside the designated container area, nor may they download, install, or execute code which introduces or changes features or functionality of the app, including other apps.»
- **5.1.1(v):** «If your app doesn't include significant account-based features, let people use it without a login.»
- **Historia:** el aviso de Apple del 1 feb 2021 ya traía las dos frases. A 3.2.1(viii) le «clarified who can create apps for these services and removed the option to use a public API»; a 5.1.1(ix) le sumó el juego [V\*]. No son reglas nuevas.

**Apple, inscripción** [V\*, `developer.apple.com/programs/enroll/`]:
- «If you're an individual or sole proprietor/single person business, you'll need an Apple Account with two-factor authentication turned on and be the legal age of majority in your region.»
- «Your organization must be a legal entity that can enter into contracts with Apple. We do not accept DBAs, fictitious business names, trade names, or branches.»
- «Your organization … must have a D-U-N-S Number…»
- «The Apple Developer Program is 99 USD per membership year.»
- La página no dice nada de Costa Rica. La ayuda de inscripción dice «Enrollment may not be supported in certain regions, for example due to sanctions or other restrictions» y no lista países [V\*]. **Si se puede inscribir una persona desde Costa Rica: [NV].**

**Lo que Apple App Review escribe cuando rechaza por 5.1.1(ix)** [V\*, foro de Apple, hilo 703944, abril de 2022]: «The account that submits the app must be enrolled in the Apple Developer Program as an organization, and not as an individual», con la razón «The guideline 5.1.1(ix) requirements give App Store users confidence that apps operating in highly regulated fields or that require sensitive user information are qualified to provide these services and will responsibly manage their data.» En ese hilo la app era un juego de preguntas con inicio de sesión por teléfono; el desarrollador señala que una app casi igual vive en la tienda con cuenta individual. En el hilo 750018 (abril de 2024, app de una clínica) Apple pidió que el nombre del vendedor reflejara a la organización que presta el servicio [V\*].

**Google Play.**
- Política de servicios financieros, definición: «financial products and services … related to the management or investment of money and cryptocurrencies, including personalized advice» [R; la página está bloqueada].
- Anuncio del 17 jul 2024 y requisitos de Play Console: quien ofrezca «financial products and services, health, VPN, and government services» «**must register as an Organization**», primero para cuentas nuevas [R; bloqueado].
- Tipo de cuenta: «elegí organización» si ofrecés «productos y servicios financieros, incluidos banca, préstamos, bolsa…» [R].
- Cuentas **personales** creadas desde noviembre de 2023: prueba cerrada con 12 testers durante 14 días antes de producción; las de organización no la necesitan [R, tercero que dice haberlo verificado contra la ayuda de Play de julio de 2026].
- Todo desarrollador llena la declaración de funciones financieras, incluso para decir que no ofrece ninguna [R].
- Target 36 desde el 31 ago 2026: «New apps and app updates must target Android 16 (API level 36) or higher», prórroga al 1 nov 2026 [V, `developer.android.com/google/play/requirements/target-sdk`].

### 3.2 ¿Un planificador que no presta ni mueve plata cae ahí?

| Pregunta | Lo que dicen los textos | Lo que se ve en la práctica | Marca |
|---|---|---|---|
| 3.2.1(viii), «money management», ¿cubre un planificador local? | El verbo es «performing such services» y pide licencias: apunta a quien opera trading, inversión o gestión de dinero. Un planificador que solo calcula no opera nada. | En los hilos, la frase se pega a rechazos de apps de préstamos (dominios del soporte, 776099 y 780643). No hallé un rechazo de un planificador de deudas. | [I] sobre [V\*] |
| 5.1.1(ix), «highly regulated fields» | Lista banca y servicios financieros. Si la asesoría de deudas es campo regulado en Costa Rica, no lo sé. | No hay caso hallado. | [NV]; abogado |
| 5.1.1(ix), «or that require sensitive user information» | No define «sensitive». Apple llama a «salary, income, assets, debts» «Other Financial Info». Homecoming le pide al usuario sueldo y deudas, aunque se queden en el teléfono. | Rechazos reales de esta cláusula hay a apps que no son financieras (juego con teléfono, clínica). Que la cláusula alcance a datos solo locales: no sé. | [I] sobre [V\*]; **es el riesgo que más pesa** |
| Google, «financial products and services … including personalized advice» | Un plan que sugiere qué deuda pagar primero se puede leer como «asesoría personalizada»; la regla de producto «la app sugiere, no ordena» ayuda a la ficha, no a la definición. | Hay muchos planificadores de deudas en Play de cuentas desconocidas [R]; no pude ver si son personales u organizaciones (las fichas de Play me llegaron truncadas). | [NV] |

### 3.3 Casos reales en la App Store (fichas públicas)

Datos de «Seller», categoría y última versión leídos en cada ficha [V\*]. Las páginas dan el mes sin año en varios casos; «hace 4 días» es relativo a hoy.

| App | Seller | Tipo | Categoría | Última versión | Nota |
|---|---|---|---|---|---|
| Control de Deudas: Mis deudas (tienda **CR**) | David Serrano Canales | persona | Finanzas | 1.19.0, «hace 4 días» | 18 calificaciones; etiqueta con identificadores y publicidad |
| Debt Payoff Planner: Tracker | Linas Nutautas | persona | Finance | 1.1.6, 26 sep | «no account, no bank link»; datos en el teléfono; etiqueta: sin vínculo a identidad salvo compras |
| Debt Payoff Tracker & Planner | Alona Nesterenko | persona | Finance | 1.3, 13 ago | «The developer does not collect any data from this app» |
| PayAway: Debt Payoff Planner | Jack Maloney | persona | Finance | 1.1.4, 23 jul 2025 | recopila info financiera y de contacto |
| Planara: Debt Payoff Planner | Charles Jack Miller | persona | Finance | 2.2.0, 7 jun | recopila datos vinculados |
| Debt Payoff Planner & Tracker | OxbowSoft LLC | empresa | Finance | 2.3.4, 26 sep | 7,3 mil calificaciones |
| Gestor de gastos, ingresos (tienda CR) | Orange dog d.o.o. | empresa | Finanzas | 1.15.0, 4 sep | 838 calificaciones |
| YNAB | You Need A Budget LLC | empresa | Finance | 26.37 | 62 mil calificaciones |

- **Undebt.it:** según el buscador no tiene app nativa, solo web [R]; su sitio está bloqueado para mí. **Snowball** (por ese nombre): no encontré una ficha concreta [NV].
- **Lectura:** cinco de las ocho apps de la tabla son de personas, están en «Finance» o «Finanzas» y varias recibieron versiones hace pocas semanas o días. Eso dice que **en la práctica Apple no está cerrando la puerta a individuos con planificadores locales**. No dice que no pueda rechazar a uno (es caso por caso y el foro muestra revisores que no son parejos).
- **Parecido con Homecoming:** la ficha de Linas Nutautas («Private, no account, no bank link … all data locally on your device») es casi el mismo modelo.

### 3.4 Qué le toca a un abogado (no es consejo legal)

1. Si Homecoming «provee servicios en un campo muy regulado» o «requiere información sensible» (5.1.1(ix)), y si basta una persona física o hace falta una sociedad en Costa Rica.
2. Si «money management» (3.2.1(viii)) alcanza a un planificador local.
3. Si Google lo clasifica como «productos y servicios financieros … incluida asesoría personalizada» y entonces exige cuenta de organización (y D-U-N-S), y qué casilla de la declaración de funciones financieras corresponde.
4. Qué cambia si el nombre del vendedor es una persona o una sociedad (responsabilidad, nombre público en la ficha, «no se cobra antes del abogado»).
5. Ley 8968 y PRODHAB con un servidor de paquetes cifrados.
6. Declaración de exportación de cifrado (sección 4d).
7. Cómo describir la tasa tope y los consejos sin que parezcan asesoría regulada.

**Quedó sin cerrar:** si una persona física costarricense puede inscribirse como individuo en Apple [NV]; si Google exige organización a este tipo de app [R, sin fuente primaria]; el costo y el plazo de una sociedad y un D-U-N-S (Google lo da por gratuito; el trámite lleva días o semanas [R]).

---

## 4. Lo que el informe dejó afuera

### 4a. Tabla de tecnologías y de cuánto se reutiliza

**Qué está bien:** en todas las opciones los widgets, Live Activities y atajos de iPhone se escriben en SwiftUI y los de Android en Kotlin con Glance [V\*: «To create the user interface for each feature, use SwiftUI»]. El informe no decide y lo dice.

**Qué está mal o desparejo:**

1. **Peso desparejo del riesgo de Apple.** A Capacitor se le anota «4.2 y 2.5.2; no se ve nativo» como riesgo propio, y a las demás no se les anota nada. Pero el mismo informe (sección 5) dice que empaquetar los archivos y sumar funciones nativas reduce el riesgo. 2.5.2 no toca archivos empaquetados (sección 2, fila 7). «No se ve nativo» es [I] y el informe lo marca [NV] en otra parte, pero igual lo usa como argumento.
2. **Contradicción con las pruebas.** La tabla de «qué pasa con las decisiones» dice que los scripts de Playwright «se reescriben», pero en Capacitor la capa web sigue corriendo en un navegador y siguen sirviendo. Y el número de scripts es otro (fila 12).
3. **«Dos IDE» para Kotlin Multiplatform y «menos gente con experiencia»** son [I] sin fuente. Lo que el informe dejó en [NV] ya figura: Compose Multiplatform y Kotlin Multiplatform para iOS están en «Stable» en la página de plataformas de Kotlin [V\*].
4. **Falta lo que más pesa para una persona que no programa y trabaja con un asistente de código:**
   - **La Mac.** Compilar para iPhone exige macOS y Xcode. Apple documenta cómo **subir** un build: Xcode, Swift Playground, `altool`, Transporter (app de macOS), la API de App Store Connect (`builduploads`) y Xcode Cloud [V\*]. Xcode Cloud viene con 25 horas de cómputo al mes con la membresía [V\*]. Si se puede armar y subir **sin tener** una Mac propia, no lo verifiqué [NV]. El informe cita para «necesita Mac» una página sobre reducir el tamaño de la app, que no dice eso.
   - **Dónde vive el dato.** Hoy es `localStorage`. La guía de almacenamiento de Capacitor dice «The OS will reclaim local storage from Web Views if a device is running low on space» y recomienda Preferences o SQLite [V\*]. Además, **el widget corre en otro proceso y solo ve lo que está en un App Group** (o en SharedPreferences en Android), no el `localStorage` del WebView: hay que escribir una copia nativa. Esto cambia el costo de Capacitor y no está en el informe.
   - **Migración de la PWA.** El `localStorage` de Safari o de la PWA instalada no pasa solo a la app nativa. Hay exportación y respaldo cifrado; falta decir que esa es la vía y qué pasa con los usuarios de la beta [I].
   - **Mantenimiento obligatorio todos los años:** Apple exige Xcode 26 con el SDK 26 desde el 28 abr 2026 [V\*]; Google Play subió a target 36 el 31 ago 2026 y el 37 viene [V; R]. Esto no depende del stack y no figura entre los costos.
   - **Probar sin ser programador.** XCUITest, Maestro u otros: no se comparan. La regla 12 del repo («una prueba tiene que poder fallar») y la captura de pantalla automática (frente aparte) dependen de esto.
   - **Letra grande dentro de un WebView.** `@capacitor/text-zoom` existe (`get`, `getPreferred`, `set`) [V\*]; el informe lo dejó en [NV] y no lo menciona. Que el CSS `font: -apple-system-body` siga a Dynamic Type dentro de un WKWebView: la página de WebKit habla de estilos de texto del sistema para contenido web, pero no confirma el escalado [NV].
   - **Una opción que falta:** solo iPhone nativo primero (por los widgets y las notificaciones) y mantener la PWA para Android, o al revés. El informe da la proporción de iPhone (~8 % a ~42 %) y no la usa.
5. **Costo «el más bajo / medio / alto»** es [I], sin horas. El informe lo admite; conviene que no se lea como medición.

### 4b. Novedades de junio a octubre de 2026 (iOS 27 y Android 17)

**iOS 27** salió el 14 de septiembre de 2026 (página de lanzamientos de Apple: iOS 27.0.1 el 28 sep, iOS 27.2 beta 3 el 5 oct) [V\*].
- **Live Activities** (sesión de WWDC26, «Live Activities essentials»): en iOS 27, las vistas compacta y mínima de la Dynamic Island se ven también en horizontal; aparecen en StandBy; `supplementalActivityFamilies([.small])` para Watch y CarPlay; empezar con la app al frente, programada o por push. La transcripción **no menciona cambios al tope de 8 horas** [V\*]. Los botones con App Intents siguen.
- **Widgets** («WidgetKit foundations»): nuevo tamaño `systemExtraLargePortrait`; el presupuesto de recargas «is heavily influenced by users viewing habits»; sin cifra nueva [V\*]. La entrada «updates» de WidgetKit no tiene nada de 2026 [V\*].
- **App Intents** (entrada de junio de 2026): `UndoableIntent` (el informe lo tenía [V]), `LongRunningIntent`, `CancellableIntent`, `supportedModes`, `allowedExecutionTargets`, `SyncableEntity`, `EntityCollection`, y `RunSystemShortcutIntent` para ejecutar atajos desde widgets interactivos [V\*].
- **Notificaciones locales:** la entrada «updates» de UserNotifications solo llega a junio de 2024 [V\*]; no hallé cambio al tope de 64.
- **HIG:** Widgets y Live Activities siguen «updated Dec 16, 2025», sin ajustes de iOS 27 en el JSON que leí [V\*].
- Un «Siri nuevo» en iOS 27 sale en la prensa [R]; idiomas y español de Costa Rica: [NV].

**Android 17** (API 37): versión estable el 16 de junio de 2026, primero en Pixel [R]. En la documentación [V\*]:
- Nueva plantilla `MetricStyle` y API de color semántico para Live Updates.
- **Para apps con target 37:** tope de memoria en `RemoteViews` de widgets: «1.5 * screen width * screen height * 4» entre bitmaps e íconos; pasarse lanza `IllegalArgumentException` y tumba el proceso. **Si algún día un widget lleva arte, hay que medirlo.** Tope de memoria también en vistas personalizadas de notificaciones.
- Pantallas grandes (≥600 dp): ignora orientación y relación de aspecto con target 37.
- No hallé cambios a `POST_NOTIFICATIONS` ni a `SCHEDULE_EXACT_ALARM`. La página de Live Updates no indica nivel de API mínimo.
- Play exige target 36, no 37, hasta ahora [V\*].

**Efecto sobre el informe:** ninguna cifra ni versión mínima cambia. Lo nuevo que sí toca a Homecoming es poco: probar los widgets y las notificaciones en iOS 27 antes de enviar, el tope de memoria de los widgets de Android 17 si llevan arte, y `UndoableIntent` para «Ya pagué» (el informe ya lo tenía).

### 4c. Un punto de método: lo que el informe leyó por `curl` en `support.google.com`

Mi `WebFetch` rechazó `support.google.com` (`EGRESS_BLOCKED`) y `play.google`. No usé `curl` ni ningún otro rodeo (un intento mío de leer la ayuda del proxy fue denegado por el sistema de permisos y no lo repetí). Comparé lo que el informe dice haber leído con lo que se ve por otras vías:

| Afirmación del informe (leída por `curl`) | Otra vía | ¿Coincide? |
|---|---|---|
| Declaración de funciones financieras obligatoria para toda app, también en pruebas, incluso para decir que no | Buscador sobre la página 13849271 [R] | Sí |
| Definición de «productos y servicios financieros … asesoría personalizada» | Buscador [R] | Sí (omite «y criptomonedas») |
| Cuenta de organización **«recomendada»** con D-U-N-S | Tipo de cuenta: «elegí organización» [R]; anuncio del 17 jul 2024 y requisitos: «**must** register as an Organization» [R] | **No del todo.** Hay un texto más fuerte que el informe no cita |
| 12 testers durante 14 días en cuentas personales | Tercero que dice verificar contra la ayuda de Play (jul 2026) [R] | Sí |
| Data safety: lo local y lo cifrado de punta a punta no se declara | Buscador [R] | Sí |
| Target 36 desde el 31 ago 2026, prórroga al 1 nov | `developer.android.com` abierto [V\*] | Sí |
| Verificación de desarrolladores desde el 30 sep 2026 en regiones elegidas, global en 2027 | `developer.android.com/developer-verification` [V\*]: Brasil, Indonesia, Singapur y Tailandia; Costa Rica no aparece | Sí |
| Tamaño: Play dice 500 MB, Android Developers 200 MB | Android Developers: «compressed download size restriction of 200 MB for apps published with app bundles» [V\*] | El 200 se confirma; el 500 no lo pude ver |
| Costa Rica admite registro de desarrollador y comerciante; «servicios de apoyo»; revisión hasta 7 días | Sin otra vía | [NV] |

**Conclusión del punto:** el método **no produjo errores de hecho que yo pueda mostrar**, y el informe fue honesto al contarlo. Pero (1) el hallazgo más pesado de Google (organización) quedó más débil que lo que dicen otras vías; (2) lo leído así no se puede reproducir con la herramienta de lectura del proyecto, así que **debería llevar una marca propia («leído por curl, no reproducido»)** y no [V]. Si Wilmer no quiere que se use ese camino, lo que depende de él es la sección 3.1 de Google.

### 4d. Otras omisiones que pesan

1. **Cumplimiento de exportación de cifrado.** Apple pide declarar `ITSAppUsesNonExemptEncryption`; el cifrado «built into the operating system» (por ejemplo HTTPS) está exento de documentación, el propietario no; y «you might alternatively be required to submit a year-end self-classification report to the U.S. government» [V\*]. El respaldo cifrado de punta a punta (AES-GCM, HKDF, PBKDF2) entra aquí. Al abogado.
2. **Cuestionario de edad de Apple** (sistema nuevo, plazo del 31 ene 2026) y requisitos que cambian cada año: la página de «upcoming requirements» de Apple [V\*].
3. **Interoperar el respaldo.** Si la PWA sigue viva (pareja con un iPhone y un Android), el formato del paquete cifrado tiene que ser idéntico en Swift y Kotlin. El informe lo ve como «clave de rescate sigue haciendo falta», pero no como trabajo de portado con vectores de prueba [I].
4. **Hojas de Apple con botón de cierre.** La imagen `f7-apple-hoja-detents.jpg` muestra una «X» arriba a la izquierda (guía actualizada el 24 mar 2026: «Updated guidance for button placement»). Homecoming cierra arrastrando; la HIG pide que se pueda deslizar para cerrar y describe el botón «Cancel (or Close)» como habitual en la mayoría de las hojas [V\*; imagen vista]. Falta decidir si las hojas nativas llevan «X».
5. **«Apple pide poder ocultar datos sensibles con el teléfono bloqueado»** (sección 1, widgets): no hallé esa frase en la HIG de widgets (leí 100.000 de 141.930 caracteres) [NV]. La HIG de Live Activities sí dice «Avoid displaying sensitive information» [V\*]. La HIG de notificaciones («Avoid including sensitive, personal, or confidential information in a notification») es del 24 oct 2023 [V\*].
6. **Citas y fechas del informe que revisé y están bien:** `UndoableIntent` en junio de 2026; guías del 8 jun 2026; HIG de Tipografía (11 pt mínimo, 17 pt por defecto); 4 botones de Apple y 3 de Android; atajos hasta 4; Auto Backup 25 MB; privacidad; 5.1.1(v).

---

## 5. Hosts bloqueados

`EGRESS_BLOCKED`; no rodeé ninguno. Qué iba a verificar en cada uno:

| Host | Qué iba a verificar |
|---|---|
| `support.google.com` | Páginas 13634885 (tipo de cuenta), 9876821 y 16597822 (servicios financieros), 13849271 (declaración de funciones financieras), 14993590 (anuncio del 17 jul 2024), 10788890 (requisitos de Play Console), 10787469 (Data safety), 14151465 (prueba cerrada): el texto exacto de «must» o «recomienda» para la cuenta de organización |
| `play.google` (`/privacy-security-deception/financial-services/`) | La misma política de servicios financieros, con la definición y el texto sobre apps accesorias |
| `itunes.apple.com` | La API de búsqueda de la App Store para listar planificadores de deudas y su vendedor (usé las fichas de `apps.apple.com`) |
| `orangeoma.zendesk.com` | Copia de la política de Play, para confirmar el texto sin tocar Google |
| `groups.google.com` | Correo de la actualización de política de julio de 2024 |
| `bugfender.com` | Resumen de cambios de política de Play 2024 |
| `www.undebt.it` | Si Undebt.it tiene app nativa y quién la opera |
| `capacitorjs.com` | Guía de iOS y consejos de envío a la App Store |
| `macrumors.com` | Fecha de salida de iOS 27 (usé la página de lanzamientos de Apple) |

**Abrieron pero sin contenido útil:** las fichas de Google Play (`play.google.com/store/apps/details?id=…`) llegaron truncadas; no pude ver el nombre del desarrollador de ningún planificador de Play.

---

## Cómo llegué aquí

- **Supuse** que lo que una página dice se comprueba abriendo esa página; que las fichas públicas de la App Store muestran el vendedor tal como está inscrito (persona natural o empresa); y que `WebFetch` me da el texto fiel de las citas cortas. Para las guías clave pedí cada frase por separado y la comparé con el aviso de Apple de 2021 y con los mensajes de App Review en el foro: coinciden.
- **Pesé más** lo que pude abrir en la fuente de Apple y de Android (documentación, HIG, sesiones de WWDC26) y las fichas de la tienda. Pesé menos los resúmenes del buscador [R], que uso como pista.
- **Dudas:** (1) el «must» de Google es lo más importante y quedó solo en resúmenes; (2) el tamaño de la muestra de la App Store (cinco personas, algunas con pocas calificaciones) y el sesgo del sobreviviente; (3) las cifras de la tabla de Dynamic Type vienen de un resumen de la página, no de la tabla entera; (4) la lectura de 5.1.1(ix) y de «money management» es mía y no legal.
- **Sesgos posibles:** vine a refutar, así que busqué errores y casos que contradicen el miedo, y puedo haber dado menos espacio a lo que el informe acierta (casi todo). Las fichas de la tienda que encontré son de apps con vendedor persona, y eso empuja hacia «se puede»; un rechazo no deja ficha.
- **Skills:** revisé la lista. No cargué ninguno. `deep-research` pide coordinar subagentes y yo soy un agente final sin esa herramienta (parte dejada fuera: la coordinación). Los de página, documento, gráfico y artefacto no aplican a una nota en Markdown en una ruta fija.
- **Este informe no pasó por `revisor-entrega`** (regla 12); lo hace el flujo después. No hay prueba en iPhone, Android, App Store Connect ni Play Console.
