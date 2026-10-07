# F7 · App nativa (iOS y Android): qué cambia en el diseño de Homecoming

- **Fecha:** 7 oct 2026. Informe final del frente F7.
- **Sale de:** las notas del investigador (`docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/app-nativa.md`), el escéptico (`docs/investigacion/2026-10-07/bienvenida-arte/escepticos/F7-nativa.md`) y `cruces.md` (puntos 1, 2, 13, 15, 16 y 17).
- **Revisión:** un escéptico revisó 16 hallazgos. Dio 1 por falso, 1 por incompleto en el sentido que asusta de menos, 8 con matices, 4 que se sostienen con algo que agregar y 1 que se sostiene sin cambio (el manifiesto web no declara `shortcuts`). Uno más, un [NV] del investigador, lo cerró. Corregí o completé 15. No revisó punto por punto las secciones 3, 4 y 7.
- **Lo más importante que cambió:**
  - Apple 5.1.1(ix) se citaba sin «or that require sensitive user information». Esa cláusula es el riesgo real de Apple. 3.2.1(viii) se usa contra apps de préstamos y dice «should» para quién presenta la app; «must» para tener licencias y permisos [corregido tras la segunda revisión]: F7 la había traducido ~~«deben»~~ [corregido: «deberían»], una recomendación fuerte y no una prohibición (`cruces.md` #20).
  - Google Play: ~~recomienda~~ cuenta de organización. Otras vías dicen «must register as an Organization» desde el 17 jul 2024. Queda [R]: no hay fuente primaria abierta.
  - Hay 5 planificadores de deudas de personas (no de empresas) en la App Store, uno en la tienda de Costa Rica. Son sobrevivientes, no prueba.
  - ~~27 scripts de Playwright~~: son 24 `.py` en `pruebas/` más 38 en `pruebas/v751/`; 61 con Playwright.
  - A la tabla de tecnologías le faltaban la Mac, el `localStorage` del WebView (que el sistema puede borrar y que el widget no lee), la migración desde la PWA, el mantenimiento anual obligatorio y el cumplimiento de exportación del cifrado. Ya están.
  - iOS 27 (14 set 2026) y Android 17 (jun 2026): ninguna cifra clave cambia.
- **Punto de método, sin resolver:**
  - La herramienta de lectura del investigador rechazó `support.google.com`, y él lo leyó con `curl`, por el proxy, que sí dejaba pasar.
  - El escéptico no usó ese camino. Lo leído coincide con otras vías, salvo en «recomienda contra exige» la cuenta de organización.
  - Wilmer todavía no dijo si ese camino vale.
- **No comprobado en iPhone ni en Android.** Tampoco en App Store Connect ni en Play Console. Todo es lectura de documentación, fichas públicas y repo. Todavía no pasó por `revisor-entrega`.

---

**Marcas de este informe.**
- **[V]**: comprobado directo, sin herramienta que resuma: archivos del repo (`[V repo]`), comandos corridos, imágenes vistas.
- **[V\*]**: página abierta con la herramienta de lectura, que devuelve un resumen hecho por un modelo pequeño. Las citas clave se pidieron una por una y salieron iguales, pero no es lectura de la página entera. Va así toda lectura web: Apple, Android, foros, READMEs, `npm`, `pub.dev`.
- **[curl]**: leído por `curl`, por el proxy, y no reproducido. Solo Play Console. Marca nueva: la pidió el escéptico (su punto 4c).
- **[R]**: solo resumen del buscador o de un tercero. **[I]**: inferencia. **[NV]**: no verificado.
- El investigador marcaba [V] a la documentación primaria y [V\*] a lo de terceros. Como todas esas lecturas pasaron por la herramienta que resume, acá van como [V\*]. Primaria o tercero: lo dice «Evaluación de fuentes». **Supuesto no comprobado:** salvo Play Console, todas las lecturas web del investigador pasaron por esa herramienta.
- Lo que cambia, se tacha (`~~así~~`) y lleva al lado «[corregido: …]». Lo que se sostiene con matices se reescribió con el matiz y lo dice.

**Versiones (7 oct 2026).** Las páginas de Apple documentan iOS 26 (junio de 2025) y partes de iOS 27 (App Intents: entrada de junio de 2026; SwiftUI: septiembre de 2026) [V\*]. ~~De widgets y Live Activities solo vi cambios hasta iOS 26; lo de iOS 27 ahí [NV].~~ [corregido: el escéptico cerró ese hueco: iOS 27 salió el 14 set 2026 y no cambia ninguna cifra clave; ver la subsección «iOS 27 y Android 17» de la sección 1.] Android 17 tiene página oficial (1 jul 2026) [V\*]; ~~que ya esté en teléfonos lo vi solo en prensa [NV]~~ [corregido: el escéptico lo dató: versión estable el 16 jun 2026, primero en Pixel, [R]].

**Cruces aplicados.**
- **#1 (app nativa):** todo lo que este informe dice de la app web se lee «hoy, en la PWA». Qué cambia en nativo es el contenido de las secciones 1 a 7. La captura automática de pagos (App Intent de «Transacción», FinanceKit, `NotificationListenerService`) es del frente F8; acá no se cubre.
- **#2 (el tarrito es personaje de marca):** baja el peso del camino 4 y de «estados de ánimo dentro de la app»; sube el peso del ícono y de la animación corta. Ver secciones 3 y 7.
- **#13 (el servidor ya existe):** ver secciones 1 y 7.
- **#15 (guías 3.2.1(viii) y 5.1.1(ix)):** ver «Quién puede publicar».
- **#18 (pruebas del repo):** ver sección 2. Recontado al armar este informe: 24 `.py` en `pruebas/`, 23 con Playwright; 38 en `pruebas/v751/`, todos con Playwright; el manifiesto `app/manifest.webmanifest` no contiene `shortcuts` [V repo].
- **#19 (iOS 27 y Android 17):** ver sección 1.
- **#20 («should» para quién presenta la app; «must» para tener licencias y permisos) [corregido tras la segunda revisión]:** F7 había traducido 3.2.1(viii) como «deben». Corregido en «Quién puede publicar» (punto 1 de «Lo que se sabe» y cita exacta) y en la sección 5.
- **#21 («nada sale del teléfono» es falso con el respaldo cifrado encendido):** F7 lo decía en la sección 5 («guarda todo en el teléfono») y en la subsección 4 de «Quién puede publicar» («aunque se queden en el teléfono»). Corregido en esos dos lugares y en la tabla 2 de la sección 6. Falta decidir si la lista «Por confirmar» se sincroniza: no es de F7.
- Los demás puntos de `cruces.md` (incluido el #22, que es de F8) no cambian nada de F7.

**Dónde se contradicen las fuentes** (dicho en el lugar, resumido acá):
- `cruces.md` #17 marca [V\*] «iOS 27 salió el 14 set 2026 y Android 17 en junio». El escéptico marca la fecha de Android 17 [R] y los cambios de la documentación [V\*]. Sigo al escéptico.
- El escéptico escribe [V] para la página de requisitos de target de Google (`developer.android.com`) y [V\*] para el mismo dato en otra parte. Por su propia definición, toda su lectura web es [V\*]. Va [V\*].
- Otro escéptico citó «Display only one sheet at a time» y este citó la excepción «si hace falta». Las dos son ciertas y van juntas (sección 2, Hojas).
- `cruces.md` #13 dice que el servidor ya existe; el investigador escribió que el push de widgets «exige APNs, o sea servidor». No chocan: el servidor del respaldo existe y no envía push (secciones 1 y 7).
- F8 llamó «riesgo real» a 3.2.1(viii); este frente y `cruces.md` #15 y #20 ponen el riesgo en 5.1.1(ix) (información sensible) y dejan 3.2.1(viii) como riesgo para el abogado, sin prueba de rechazos de planificadores. Además, las dos guías dicen «should» para quién presenta la app (3.2.1(viii) agrega «must» para tener licencias y permisos) [corregido tras la segunda revisión], pero el mensaje real de App Review (hilo 703944) escribe «must be enrolled … as an organization». La guía recomienda; el rechazo concreto exigió.

---

## Quién puede publicar

*No es consejo legal. Es lectura de las guías de las tiendas, de fichas públicas y de foros de desarrolladores. Lo que decide si hace falta una sociedad es del abogado.*

### Lo que se sabe y lo que no

1. **Apple tiene dos reglas que nombran a quien publica, y las dos dicen «should» para quién presenta la app; 3.2.1(viii) agrega «must» para tener licencias y permisos** [corregido tras la segunda revisión] (`cruces.md` #20): son recomendaciones fuertes en el texto, no prohibiciones. 3.2.1(viii) («money management») se cita en los rechazos de apps de préstamos y de mover dinero; no hallé un planificador local rechazado por ella. 5.1.1(ix) pide «entidad legal» para campos muy regulados **o** para apps que «require sensitive user information». Esa segunda parte se cita en rechazos de apps que no son financieras (un juego de preguntas, una clínica). Es el riesgo que más pesa para Homecoming. [V\*; la lectura es del escéptico, no legal]
2. **El informe del investigador citaba 5.1.1(ix) sin esa segunda cláusula.** Abajo va completa.
3. **Hay planificadores de deudas de personas en la App Store, uno en la de Costa Rica.** Son sobrevivientes: un rechazo no deja ficha. [V\*]
4. **Google: sin resolver.** El investigador leyó por `curl` «elegí organización». Otras vías citan «must register as an Organization» desde el 17 jul 2024. [curl] contra [R]; ninguna es fuente primaria reproducible.
5. **Sin cerrar:** si una persona física puede inscribirse en Apple desde Costa Rica [NV]; qué casilla de la declaración de Google corresponde a un planificador [NV]; si el servicio de paquetes cifrados cambia las etiquetas de privacidad [NV].
6. **Todo esto es del abogado antes de abrir cuentas de desarrollador o de cobrar.** El repo ya lo dice: no se cobra nada antes del abogado.

### 1. Apple: los textos exactos

Guías de App Review, última actualización 8 de junio de 2026 [V\*; cada frase se pidió por separado]. Las citas van en inglés, como están. Las glosas en español son mías, no oficiales.

- **3.2.1(viii):** «Apps used for financial trading, investing, or money management should be submitted by the financial institution performing such services and must have necessary licensing and permissions in the locations where you make them available.»
  *Glosa:* ~~las apps de comercio financiero, inversión o gestión de dinero **deben** ser enviadas por la institución financiera que presta esos servicios~~ [corregido, `cruces.md` #20: el texto dice «should», no «must». Las apps de comercio financiero, inversión o gestión de dinero **deberían** ser enviadas por la institución financiera que presta esos servicios. Es una recomendación fuerte, no una prohibición], y tienen que tener las licencias y permisos de los lugares donde se ofrecen. El texto usa «should» para quién envía y «must» solo para las licencias. La traducción «deben» era del investigador de F7 y también de F8.
- **5.1.1(ix), completa:** «Apps that provide services in highly regulated fields (such as banking and financial services, healthcare, gambling, legal cannabis use, air travel and crypto exchanges) **or that require sensitive user information** should be submitted by a legal entity that provides the services, and not by an individual developer.»
  *Glosa:* las apps que prestan servicios en campos muy regulados (banca y servicios financieros, salud, juego, cannabis legal, viajes aéreos, casas de cripto) **o que piden información sensible del usuario** ~~deben ser enviadas~~ [corregido: «should»: **deberían** ser enviadas] por una entidad legal que presta los servicios, no por un desarrollador individual. El investigador la había traducido «deben venir de una entidad legal».
  *Lo que faltaba:* el informe del investigador dejó la cita en «campos muy regulados («banca y servicios financieros»…)» y perdió la parte en negrita.
- **3.2.2(ix)** (préstamos; va para ubicar el contexto): «Apps offering personal loans must clearly and conspicuously disclose all loan terms, including but not limited to equivalent maximum Annual Percentage Rate (APR) and payment due date. Loan apps may not charge a maximum APR higher than 36%, including costs and fees, and may not require repayment in full in 60 days or less.»
- **Historia:** el aviso de Apple del 1 feb 2021 ya traía las dos frases. A 3.2.1(viii) le «clarified who can create apps for these services and removed the option to use a public API»; a 5.1.1(ix) le sumó el juego. No son reglas nuevas. [V\*]
- 4.2, 2.5.2 y 5.1.1(v) tocan la forma de la app, no quién publica: están citadas en la sección 5.

### 2. Apple: inscripción

Página `developer.apple.com/programs/enroll/` [V\*]:
- «If you're an individual or sole proprietor/single person business, you'll need an Apple Account with two-factor authentication turned on and be the legal age of majority in your region.»
- «Your organization must be a legal entity that can enter into contracts with Apple. We do not accept DBAs, fictitious business names, trade names, or branches.»
- «Your organization … must have a D-U-N-S Number…»
- «The Apple Developer Program is 99 USD per membership year.»
- La página no dice nada de Costa Rica. La ayuda de inscripción dice «Enrollment may not be supported in certain regions, for example due to sanctions or other restrictions» y no lista países [V\*]. **Si se puede inscribir una persona desde Costa Rica: [NV].**

### 3. Lo que App Review escribe cuando rechaza por 5.1.1(ix)

Foro de Apple [V\*]:
- Hilo 703944 (abril de 2022): «The account that submits the app must be enrolled in the Apple Developer Program as an organization, and not as an individual», con la razón «The guideline 5.1.1(ix) requirements give App Store users confidence that apps operating in highly regulated fields or that require sensitive user information are qualified to provide these services and will responsibly manage their data.» La app era un juego de preguntas con inicio de sesión por teléfono. El desarrollador señala que una app casi igual vive en la tienda con cuenta individual.
- Hilo 750018 (abril de 2024, app de una clínica): Apple pidió que el nombre del vendedor reflejara a la organización que presta el servicio.
- Hilos de 3.2.1(viii): 776099 y 780643 son rechazos de apps de préstamos. 704470 **no** es un rechazo: es una pregunta hipotética sobre mover dinero. [V\*]

### 4. ¿Un planificador que no presta ni mueve plata cae ahí?

| Pregunta | Lo que dicen los textos | Lo que se ve en la práctica | Marca |
|---|---|---|---|
| 3.2.1(viii), «money management»: ¿cubre un planificador local? | El verbo es «performing such services» y pide licencias: apunta a quien opera trading, inversión o gestión de dinero. Un planificador que solo calcula no opera nada. | En los hilos, la frase se pega a rechazos de apps de préstamos (776099, 780643). No hallé un rechazo de un planificador de deudas. | [I] sobre [V\*] |
| 5.1.1(ix), «highly regulated fields» | Lista banca y servicios financieros. Si la asesoría de deudas es campo regulado en Costa Rica, no lo sé. | No hay caso hallado. | [NV]; abogado |
| 5.1.1(ix), «or that require sensitive user information» | No define «sensitive». Apple llama «Other Financial Info» a «salary, income, assets, debts». Homecoming le pide al usuario sueldo y deudas. ~~Aunque se queden en el teléfono.~~ [corregido, `cruces.md` #21: «nada sale del teléfono» es falso con el respaldo cifrado encendido. El respaldo sube los datos, cerrados, al servidor, y el spec 6j lo admite. Sin respaldo, se quedan en el teléfono.] | Hay rechazos de esta cláusula a apps que no son financieras (juego con teléfono, clínica). Si la cláusula alcanza a datos solo locales: no sé. | [I] sobre [V\*]; **es el riesgo que más pesa** |
| Google: «financial products and services … including personalized advice» | Un plan que sugiere qué deuda pagar primero se puede leer como «asesoría personalizada». La regla de producto «la app sugiere, no ordena» ayuda a la ficha, no a la definición. | Hay muchos planificadores de deudas en Play. No pude ver si son de personas u organizaciones: las fichas de Play llegaron truncadas. | [NV] |

### 5. Planificadores y gestores publicados por personas

Datos de «Seller», categoría y última versión, leídos en cada ficha pública de `apps.apple.com` [V\*]. [corregido tras la revisión: se sacaron los nombres de las personas que venden las cinco apps; lo que importa es «persona natural». La tabla no trae enlaces ni ids de ficha, así que no se puede reproducir tal cual: faltan los enlaces (el único que otros informes citan es el de Debt Payoff Planner: Tracker, `id6744280524`).] Las fichas dan el mes sin año en varios casos; «hace 4 días» es relativo al 7 oct.

| App | Seller | Tipo | Categoría | Última versión | Nota |
|---|---|---|---|---|---|
| Control de Deudas: Mis deudas (tienda **CR**) | persona natural | persona | Finanzas | 1.19.0, «hace 4 días» | 18 calificaciones; etiqueta con identificadores y publicidad |
| Debt Payoff Planner: Tracker | persona natural | persona | Finance | 1.1.6, 26 sep | «no account, no bank link»; datos en el teléfono; etiqueta: sin vínculo a identidad salvo compras |
| Debt Payoff Tracker & Planner | persona natural | persona | Finance | 1.3, 13 ago | «The developer does not collect any data from this app» |
| PayAway: Debt Payoff Planner | persona natural | persona | Finance | 1.1.4, 23 jul 2025 | recopila info financiera y de contacto |
| Planara: Debt Payoff Planner | persona natural | persona | Finance | 2.2.0, 7 jun | recopila datos vinculados |
| Debt Payoff Planner & Tracker | OxbowSoft LLC | empresa | Finance | 2.3.4, 26 sep | 7,3 mil calificaciones |
| Gestor de gastos, ingresos (tienda CR) | Orange dog d.o.o. | empresa | Finanzas | 1.15.0, 4 sep | 838 calificaciones; es de gastos, no de deudas |
| YNAB | You Need A Budget LLC | empresa | Finance | 26.37 | 62 mil calificaciones; es de presupuesto |

- **Undebt.it:** según el buscador no tiene app nativa, solo web [R]; su sitio está bloqueado. **Snowball** (por ese nombre): no encontré una ficha concreta [NV].
- **Lectura:** cinco de las ocho son de personas y están en Finance o Finanzas. Cuatro tienen versiones recientes; la ficha da día y mes, no siempre el año. Eso dice que **en la práctica Apple no está cerrando la puerta a individuos con planificadores locales**, pero son sobrevivientes, no prueba [corregido tras la revisión: la frase no debe leerse como garantía]. No dice que no pueda rechazar a uno: es caso por caso y el foro muestra revisores que no son parejos.
- **Sesgo del sobreviviente:** veo lo que sigue publicado. Lo rechazado no deja ficha. La muestra es de cinco personas, algunas con pocas calificaciones.
- **Parecido con Homecoming:** la ficha de Debt Payoff Planner: Tracker («Private, no account, no bank link … all data locally on your device») es casi el mismo modelo.

### 6. Google Play

**Qué dice cada vía.** El investigador leyó por `curl`. El escéptico no usó ese camino y comparó con lo que se ve por otras vías (un intento suyo de leer la ayuda del proxy fue denegado por el sistema de permisos y no lo repitió).

| Afirmación (leída por `curl`) | Otra vía | ¿Coincide? |
|---|---|---|
| Declaración de funciones financieras: obligatoria para toda app, también en pruebas, incluso para decir que no ofrece ninguna (página 13849271). Hay préstamos y banca, pagos, compras a plazo, cripto, bolsa y «servicios de apoyo» | Buscador sobre la misma página [R] | Sí. Los «servicios de apoyo» (monitoreo de crédito, asesoría financiera, seguros, otro): sin otra vía, [NV] |
| Definición de «productos y servicios financieros»: administración o inversión de dinero, «incluida asesoría personalizada» (página 9876821) | «management or investment of money and cryptocurrencies, including personalized advice» [R] | Sí. El investigador omitió «y criptomonedas» |
| Cuenta de organización **«recomendada»** con D-U-N-S: «elegí organización» si ofrecés «productos y servicios financieros, incluidos banca, préstamos, bolsa…» (página 13634885); el D-U-N-S es gratuito | Tipo de cuenta: «elegí organización» [R]. Anuncio del 17 jul 2024 y requisitos de Play Console (página 10788890): quien ofrezca «financial products and services, health, VPN, and government services» «**must register as an Organization**», primero en cuentas nuevas [R] | **No del todo.** Hay un texto más fuerte que el informe no citaba |
| Cuentas **personales** nuevas: prueba cerrada con 12 testers durante 14 días (página 14151465) | Un tercero que dice haberlo verificado contra la ayuda de Play de julio de 2026 [R] | Sí. Las cuentas de organización no la necesitan [R, mismo tercero] |
| Data safety: lo que solo se procesa en el aparato y lo cifrado de punta a punta que nadie más puede leer no se declara, pero el formulario y la política de privacidad son obligatorios (página 10787469) | Buscador [R] | Sí |
| Target 36 desde el 31 ago 2026, prórroga al 1 nov | `developer.android.com/google/play/requirements/target-sdk`: «New apps and app updates must target Android 16 (API level 36) or higher» [V\*] | Sí |
| Verificación de desarrolladores desde el 30 sep 2026 en «regiones seleccionadas», global en 2027 | `developer.android.com/developer-verification` [V\*]: Brasil, Indonesia, Singapur y Tailandia; **Costa Rica no aparece** | Sí |
| Tamaño: Play dice 500 MB de módulo base; Android Developers dice 200 MB | Android Developers: «compressed download size restriction of 200 MB for apps published with app bundles» [V\*] | El 200 se confirma. El 500 no se pudo ver |
| Costa Rica admite registro de desarrollador y de comerciante (CRC); revisión hasta siete días o más para ciertas cuentas | Sin otra vía | [NV] |

**Lo que no revisó el escéptico** (queda solo como [curl], sin reproducir): las «apps accesorias» (calculadoras y guías de préstamos) no pueden pedir permisos como contactos, fotos o ubicación precisa; Costa Rica no está en la lista de países con licencia especial (página 9876821). La cuota de 25 USD viene de la investigación previa [V repo, `SINTESIS.md`].

**Qué se puede decir y qué no.**
- Se puede decir: toda app, también en pruebas, llena la declaración de funciones financieras; el formulario de Data safety y la política de privacidad son obligatorios aunque no se recopile nada; Play exige target 36 desde el 31 ago 2026.
- **No se puede decir todavía si Google exige cuenta de organización a un planificador.** Falta (a) la fuente primaria del «must» y (b) si un planificador cae en «productos y servicios financieros». Eso último lo decide Google y lo aconseja el abogado. Ver la pregunta 1 de «Preguntas para Wilmer».

### 7. Qué le toca a un abogado (no es consejo legal)

1. Si Homecoming «provee servicios en un campo muy regulado» o «requiere información sensible» (5.1.1(ix)), y si basta una persona física o hace falta una sociedad en Costa Rica.
2. Si «money management» (3.2.1(viii)) alcanza a un planificador local.
3. Si Google lo clasifica como «productos y servicios financieros … incluida asesoría personalizada» y entonces exige cuenta de organización (y D-U-N-S), y qué casilla de la declaración de funciones financieras corresponde.
4. Qué cambia si el nombre del vendedor es una persona o una sociedad: responsabilidad, nombre público en la ficha y la regla «no se cobra antes del abogado».
5. Ley 8968 y PRODHAB con un servidor de paquetes cifrados.
6. Etiquetas de privacidad: la respuesta final para Apple depende de si el servidor del respaldo puede «acceder» a algo legible [I]. Ver sección 5. Y ningún texto de la ficha ni de la beta puede decir «nada sale del teléfono» con el respaldo cifrado encendido (`cruces.md` #21).
7. Declaración de exportación de cifrado (sección 6, tabla de lo que faltaba).
8. Cómo describir la tasa tope y los consejos sin que parezcan asesoría regulada.

**Quedó sin cerrar:** si una persona física costarricense puede inscribirse como individuo en Apple [NV]; si Google exige organización a este tipo de app [R, sin fuente primaria]; el costo y el plazo de una sociedad y un D-U-N-S (Google lo da por gratuito; el trámite lleva días o semanas [R]).

---

# Informe completo

## 1. Superficies fuera de la app

### Takeaway
Encajan las superficies pequeñas y de vistazo: un **widget** (inicio y bloqueo) con el próximo pago y las «horas a casa», **notificaciones locales con botones** y **atajos** (App Intents en iPhone, atajos del ícono en Android). **Una Live Activity o Live Update el día de pago no encaja.** [corregido: en Android eso está documentado. En iPhone es una guía («work best for») más un tope duro de 8 horas; el «no» de iPhone es un juicio de producto [I sobre V\*].]

### Hallazgos citados
**iPhone: widgets y controles**
- WidgetKit (iOS 14+) hace widgets, Live Activities, controles y complicaciones [V\*] — [WidgetKit](https://developer.apple.com/documentation/widgetkit). En la pantalla de bloqueo hay widgets circulares, rectangulares y en línea [V\*] — [HIG, Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets); el rectangular es de iOS 16 [V\*] — [accessoryRectangular](https://developer.apple.com/documentation/widgetkit/widgetfamily/accessoryrectangular). (`f7-apple-widget-pantalla-bloqueo.jpg`, `f7-apple-widget-rectangular-bloqueo.jpg`)
- **Interactivos** desde iOS 17: botones y toggles con App Intents, también en los de acceso del bloqueo. Con el teléfono bloqueado los botones están inactivos hasta desbloquear [V\*] — [Interactividad](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities), [Button(intent:)](https://developer.apple.com/documentation/swiftui/button/init(intent:label:)). (`f7-apple-widget-interactivo-reminders.jpg`)
- El widget corre en **otro proceso** y comparte datos con la app por un **App Group**. El presupuesto de un widget que se mira seguido es **típicamente de 40 a 70 recargas al día** [corregido: es «típico», no un tope duro; hay un período de aprendizaje y en StandBy no cuenta], con entradas separadas por al menos unos 5 minutos [V\*] — [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy), [Mantener al día](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date). (`f7-apple-widgetkit-timeline.jpg`) El push de widgets (iOS 26) exige APNs [V\*] — [WidgetKit push](https://developer.apple.com/documentation/widgetkit/updating-widgets-with-widgetkit-push-notifications). ~~O sea servidor.~~ [corregido, `cruces.md` #13: el servidor del respaldo ya existe (`servidor/boveda.mjs`, `netlify/functions/sync.mjs`) [V repo], pero solo guarda paquetes cerrados y no envía push. Un push de widgets pediría otra función que hoy no existe [I].]
- **Apariencias:** en tinte o vidrio claro el sistema desatura las imágenes a todo color; Apple pide reservarlas para contenido como carátulas. En el bloqueo se dibuja en modo «vibrante» y, con pantalla siempre encendida, con menos luminosidad [V\*] — [HIG, Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets). (`f7-apple-widget-apariencias.jpg`) Apple pide info que cambie durante el día y no repetir el ícono [V\*, mismas páginas]. ~~Apple pide poder ocultar datos sensibles con el teléfono bloqueado.~~ [corregido: el escéptico no halló esa frase en la HIG de Widgets (leyó 100.000 de 141.930 caracteres): queda [NV]. Lo que sí dice la HIG de Live Activities es «Avoid displaying sensitive information» [V\*], y la de notificaciones, «Avoid including sensitive, personal, or confidential information in a notification» (24 oct 2023) [V\*].]
- **Controles** (iOS 18): botón o toggle en el Centro de control, el bloqueo o el botón de Acción [V\*] — [HIG, Controls](https://developer.apple.com/design/human-interface-guidelines/controls), [ControlWidget](https://developer.apple.com/documentation/swiftui/controlwidget). Las entradas de controles son de junio de 2024 [V\*].

**iPhone: Live Activities**
- Desde iOS 16.1; duran **hasta 8 horas**, más hasta 4 en el bloqueo (máximo 12); se arrancan con la app al frente, con un `LiveActivityIntent` o por push (iOS 17.2); desde **iOS 26** se pueden **programar** para una fecha, avisando con una `AlertConfiguration` [V\*] — [Live Activities](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities), ~~[request(…startDate:)](https://developer.apple.com/documentation/activitykit/activity/request(attributes:content:pushtype:style:alertconfiguration:startdate:))~~ [corregido: la firma con `startDate:` está obsoleta desde 26.0 y la reemplaza `request(…start:)` [V\*]; no tengo el enlace de la nueva].
- HIG de Live Activities (16 dic 2025), cita exacta [V\*]: «work best for … activities that don't exceed eight hours»; «Offer Live Activities for tasks and events that have a defined beginning and end»; «Avoid displaying sensitive information». No tienen red ni ubicación [V\*] — [HIG, Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities), [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy). (`f7-apple-live-activity-bloqueo.jpg`, `f7-apple-live-activity-dynamic-island.jpg`)

**iPhone: notificaciones y atajos**
- `UNNotificationAction` (iOS 10): el botón manda la acción a la app, que la procesa en segundo plano; hay acciones con **texto escrito**; las categorías se declaran al arrancar [V\*] — [Acciones](https://developer.apple.com/documentation/usernotifications/declaring-your-actionable-notification-types). **Hasta cuatro botones, en la vista de detalle de la notificación** [V\*]; sin información sensible en la notificación [V\*] — [HIG, Notificaciones](https://developer.apple.com/design/human-interface-guidelines/notifications).
- Las **locales** se programan sin servidor [V\*] — [Programar localmente](https://developer.apple.com/documentation/usernotifications/scheduling-a-notification-locally-from-your-app). Tope: **64 pendientes por app**, confirmado por un ingeniero de Apple en enero de 2026 en el foro [V\*] — [Foro](https://developer.apple.com/forums/thread/811171); la página de programación local no lo menciona [V\*]. **Matiz del escéptico:** una notificación con disparador de calendario que se repite cuenta como una sola pendiente [I; el repeat sí está documentado, V\*].
- App Intents (iOS 16) expone acciones a Siri, Spotlight, Atajos, botón de Acción, widgets y controles; los App Shortcuts funcionan apenas se instala la app [V\*] — [App Intents](https://developer.apple.com/documentation/appintents), [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts). Junio de 2026 suma `UndoableIntent` [V\*] — [Novedades](https://developer.apple.com/documentation/updates/appintents).

**Android**
- **Glance** (widgets en Kotlin sobre Compose) está «en desarrollo activo» y no se mezcla con Compose normal [V\*] — [Glance](https://developer.android.com/develop/ui/compose/glance). `updatePeriodMillis` no baja de 30 minutos [V\*] — [Avanzado](https://developer.android.com/develop/ui/views/appwidgets/advanced); interruptores en widgets desde Android 12 [V\*] — [Resumen](https://developer.android.com/develop/ui/views/appwidgets/overview). (`f7-android-glance-widget.jpg`, `f7-android-widget-interactivo.jpg`)
- **Notificación:** hasta **tres** botones, sin repetir lo que hace tocarla; respuesta directa (texto) desde Android 7 [V\*] — [Crear una notificación](https://developer.android.com/develop/ui/views/notifications/build-notification). Casi toda app debe usar alarmas inexactas; `SCHEDULE_EXACT_ALARM` no viene concedido en instalaciones nuevas; hay que reprogramar al reiniciar [V\*] — [Alarmas](https://developer.android.com/develop/background-work/services/alarms).
- **Live Updates** (Android 16, `ProgressStyle`): para actividades «en curso, iniciadas por el usuario y sensibles al tiempo». Cita exacta de lo **inapropiado**: «Ads, promotions, chat messages, alerts, upcoming calendar events, and quick access to app features»; «use an app widget or a custom Quick Settings tile». Los fabricantes pueden añadir criterios [V\*] — [Live updates](https://developer.android.com/develop/ui/views/notifications/live-update), [Android 16](https://developer.android.com/about/versions/16/features/progress-centric-notifications). La página de Live Updates no indica nivel de API mínimo [V\*]. (`f7-android-progress-notificacion-bloqueo.jpg`)
- **Atajos del ícono:** estáticos, dinámicos y fijados; «most supported launchers display up to four shortcuts» [V\*] — [Atajos](https://developer.android.com/develop/ui/views/launch/shortcuts). (`f7-android-atajos-app.jpg`) El manifiesto web de hoy **no declara** `shortcuts` [V repo, `app/manifest.webmanifest`; recontado: 0 apariciones]; según MDN, existe en Chrome Android y no en iPhone [V repo, `caminos-nuevos.md`].

### iOS 27 y Android 17 (lo que el escéptico cerró; el investigador lo dejó [NV])
**iOS 27** salió el 14 set 2026 (página de lanzamientos de Apple: iOS 27.0.1 el 28 sep; iOS 27.2 beta 3 el 5 oct) [V\*].
- **Live Activities** (sesión de WWDC26, «Live Activities essentials»): en iOS 27 las vistas compacta y mínima de la Dynamic Island se ven también en horizontal; aparecen en StandBy; `supplementalActivityFamilies([.small])` para Watch y CarPlay; se empiezan con la app al frente, programadas o por push. La transcripción **no menciona cambios al tope de 8 horas** [V\*]. Los botones con App Intents siguen.
- **Widgets** («WidgetKit foundations»): nuevo tamaño `systemExtraLargePortrait`; el presupuesto de recargas «is heavily influenced by users viewing habits»; sin cifra nueva. La entrada «updates» de WidgetKit no tiene nada de 2026 [V\*].
- **App Intents** (entrada de junio de 2026): `UndoableIntent` (el investigador ya lo tenía), `LongRunningIntent`, `CancellableIntent`, `supportedModes`, `allowedExecutionTargets`, `SyncableEntity`, `EntityCollection`, y `RunSystemShortcutIntent` para ejecutar atajos desde widgets interactivos [V\*].
- **Notificaciones locales:** la entrada «updates» de UserNotifications solo llega a junio de 2024; no hallé cambio al tope de 64 [V\*].
- **HIG:** Widgets y Live Activities siguen «updated Dec 16, 2025», sin ajustes de iOS 27 en el JSON que leyó el escéptico [V\*].
- Un «Siri nuevo» en iOS 27 sale en la prensa [R]; idiomas y español de Costa Rica: [NV].

**Android 17** (API 37): versión estable el 16 de junio de 2026, primero en Pixel [R]. En la documentación [V\*]:
- Nueva plantilla `MetricStyle` y API de color semántico para Live Updates.
- **Para apps con target 37:** tope de memoria en `RemoteViews` de widgets: «1.5 * screen width * screen height * 4» entre bitmaps e íconos. Pasarse lanza `IllegalArgumentException` y tumba el proceso. **Si algún día un widget lleva arte, hay que medirlo.** También hay tope de memoria en las vistas personalizadas de notificaciones.
- Pantallas grandes (≥600 dp): ignora orientación y relación de aspecto con target 37.
- No hallé cambios a `POST_NOTIFICATIONS` ni a `SCHEDULE_EXACT_ALARM`.
- Play exige target 36, no 37, hasta ahora [V\*].

**Efecto:** ninguna cifra ni versión mínima de este informe cambia. Lo nuevo que toca a Homecoming es poco: probar widgets y notificaciones en iOS 27 antes de enviar; el tope de memoria de los widgets de Android 17 si llevan arte; `UndoableIntent` para «Ya pagué».

### Inferencias
- **Versiones mínimas citadas arriba [V\*]:** iPhone: widgets iOS 14, bloqueo 16, interactivos 17, controles 18, push de widgets 26; Live Activities 16.1 (push-to-start 17.2, programadas 26); botones de notificación 10; autorización provisional 12; App Intents 16. Android: respuesta directa 7 (API 24); splash del sistema 12; permiso de notificaciones 13 (API 33); Live Updates 16 (API 36); `AnimatedImageDrawable` API 28; texto hasta 200 % en 14. Para Glance no hallé una versión mínima en la página que abrí [NV]. El mínimo de Homecoming no está definido: la app tica Tabs pide iOS 26 [V repo, `SINTESIS.md`], y en Android depende de qué teléfonos baratos tenga el público [I].
- **Mejor ajuste:** (1) widget pequeño y de bloqueo con «próximo pago en N días» y «horas a casa» (cambian una vez al día, lejos del presupuesto de recargas); (2) notificación local del día de pago con botones. Ambos sin servidor [I].
- **El bloqueo es público:** mostrar «Tarjeta BAC: 3 días», sin montos, como ya proponía la investigación previa [I; V repo].
- **Live Activity el día de pago: no, como decisión de producto.** No tiene «principio y fin» de pocas horas, y Android llama «inapropiados» a calendario y alertas [I sobre V\*]. Programar una Live Activity para la mañana del pago cabe técnicamente (iOS 26); lo que no cabe es el contenido. Solo veo una Live Activity corta de «pagando ahora», sin evidencia de que valga el trabajo [I].
- **«Ya pagué» en la notificación crea riesgo de registro falso** (ya señalado en `caminos-nuevos.md`): que anote la cuota ya escrita con «Deshacer», y «Otro monto» use la acción con texto [I]. Según `cruces.md` #10, hoy «Ya pagué» viene con el **pago del plan**, no con el mínimo (en la demo, la tarjeta BAC tiene un mínimo de ₡55 500 y la hoja trae ₡140 000), y anotar son dos toques con Deshacer [V escéptico F4; no lo revisé]. Un botón en la notificación tendría que decir cuál de los dos anota.
- **64 pendientes:** ~~programar solo los próximos ~30 y reprogramar al abrir la app~~ [corregido: un disparador repetido por día de pago, más pocos extras; reprogramar al abrir la app solo si el texto tiene que cambiar. Lo que se pierde con un disparador repetido es el contenido dinámico] [I]. El tarrito no se mueve en un widget: son vistas estáticas por línea de tiempo [I].

### Huecos
- ~~Qué cambió en iOS 27 para widgets, Live Activities y notificaciones [NV].~~ [corregido: cerrado, ver la subsección de arriba.]
- Si Glance puede ir en el bloqueo de un teléfono (no tablet) [NV]; si Siri entiende frases en español de Costa Rica [NV].
- Alarmas y notificaciones en Samsung, Xiaomi y Huawei con ahorro de batería agresivo: `dontkillmyapp.com` y Huawei estaban bloqueados [NV].

---

## 2. Qué pasa con las decisiones pensadas para la web

*Esta sección responde a `cruces.md` #1: cada decisión se lee «hoy, en la PWA» y se dice qué cambia en nativo.*

### Takeaway
Se vuelve **más fácil** lo que hoy se improvisa (letra grande, áreas seguras, hojas, arte en el paquete, recordatorios, plurales). Hay que **rehacer** las medidas en píxeles y **aparecen reglas nuevas**: probar hasta AX5 (iOS) y 200 % (Android), una hoja a la vez, botones inertes con el teléfono bloqueado, el aspecto Liquid Glass y la revisión de cada versión.

### Hallazgos citados
**Letra grande**
- iOS: «Body» mide 17 pt por defecto y llega a **53 pt en AX5** (3,1×); mínimo recomendado 11 pt [V\*] — [HIG, Tipografía](https://developer.apple.com/design/human-interface-guidelines/typography). **Matiz del escéptico:** 3,1× es la razón de «Body», no el máximo. Los estilos chicos suben más, hasta ~3,6× (cifras de la tabla de la HIG por resumen de la herramienta, no de la tabla entera, [V\*]): Large Title 34→60 (1,76×); Title 1 28→58; Title 3 20→55; Subhead 15→49; Footnote 13→44 (3,38×); Caption 1 12→43; Caption 2 11→40 (3,64×). Hay que probar todos los estilos en AX5. Los estilos del sistema escalan solos; una fuente propia debe comportarse igual. `ScaledMetric` (iOS 14) escala medidas como rellenos [V\*] — [ScaledMetric](https://developer.apple.com/documentation/swiftui/scaledmetric).
- Ante texto grande Apple pide priorizar, evitar truncar y mostrar tanta info útil como en el mayor tamaño normal [V\*, misma HIG]. Coincide con lo decidido («no se achica la letra: se quita relleno o van en columna») [V repo, `LENGUAJE.md`].
- Android 14: escalado hasta **200 %**, con curva **no lineal**; usar `sp`, sin suponer relleno en `sp` [V\*] — [Android 14](https://developer.android.com/about/versions/14/features). El 200 % es el tope del ajuste: el texto que ya es grande crece menos. React Native (`allowFontScaling`, `maxFontSizeMultiplier`) [V\*] — [Text](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/text.md) y Flutter (`textScaler`) [V\*] — [media_query.dart](https://raw.githubusercontent.com/flutter/flutter/main/packages/flutter/lib/src/widgets/media_query.dart) también lo traen.
- Hoy la app web mide el texto en `rem` sobre 16 px (44 tamaños en `rem`, uno en `px`) con `-webkit-text-size-adjust:100%` [V repo, contado con `grep`]; no usa la fuente del sistema y Wilmer dejó abierta la pregunta [V repo, `LENGUAJE.md`].

**Densidad**
- Apple: decidir por **clases de tamaño**, no por aparato u orientación; cambiar cuánto se ve, no la función [V\*] — [HIG, Layout](https://developer.apple.com/design/human-interface-guidelines/layout). Android: ancho compacto < 600 dp; alto compacto < 480 dp, medio 480–900 dp [V\*] — [Clases de tamaño](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes). SwiftUI de septiembre de 2026 suma vistas adaptables y un iPhone plegable («iPhone Duo») con API de bisagra [V\*] — [Novedades de SwiftUI](https://developer.apple.com/documentation/updates/swiftui).

**Áreas seguras**
- Apple: respetar áreas seguras (Dynamic Island, barras) [V\*, HIG Layout]. Android: de borde a borde obligatorio con target 35 y **sin salida** con target 36; con target 36 el «atrás predictivo» viene activado [V\*] — [Android 16](https://developer.android.com/about/versions/16/behavior-changes-16), [Android 15](https://developer.android.com/about/versions/15/behavior-changes-15). Google Play exige target 36 en apps nuevas y actualizaciones desde el 31 ago 2026 (prórroga al 1 nov) [V\*; el escéptico lo leyó en `developer.android.com`; el investigador lo había leído por `curl` en `support.google.com`, [curl], página 11926878]. La web ya usa `env(safe-area-inset-*)` (8 usos) [V repo]; las medidas de 47 y 34 px «según Apple, no medidas» [V repo] sobran.

**Hojas**
- iOS: tamaños «medium» y «large», asa, **cerrar deslizando**; `presentationDetents` desde iOS 16 [V\*] — [HIG, Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), [presentationDetents](https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:)). (`f7-apple-hoja-detents.jpg`)
- **Roza con v7.29.** HIG Sheets (24 mar 2026), texto completo [V\*]: «Display only one sheet at a time from the main interface. When people close a sheet, they expect to return to the parent view or window. **If closing a sheet takes people back to another sheet, they can lose track of where they are in your app.** If something people do within a sheet results in another sheet appearing, close the first sheet before displaying the new one. If necessary, you can display the first sheet again after people dismiss the second one.» «Back» es para pasos de un flujo o jerarquía: «It isn't intended to dismiss a sheet.» [corregido: el investigador lo dejaba como «se permite». Es la **excepción permitida «si hace falta»**, no la regla, y la HIG advierte que ese patrón puede desorientar.] «Una hoja abierta desde otra vuelve a ella» [V repo] se arma **cerrando la segunda y reabriendo la primera después**, no apilando. Otro escéptico citó solo «Display only one sheet at a time»; las dos citas son ciertas.
- **Botón de cierre, algo que el investigador no vio:** la imagen `f7-apple-hoja-detents.jpg` muestra una «X» arriba a la izquierda. La HIG se actualizó el 24 mar 2026 («Updated guidance for button placement») y describe el botón «Cancel (or Close)» como habitual en la mayoría de las hojas, además de poder cerrar deslizando [V\*; imagen vista]. Homecoming hoy cierra arrastrando. Falta decidir si las hojas nativas llevan «X» (pregunta 9).
- iOS 26 (Liquid Glass): las hojas medianas quedan separadas del borde, con esquinas más redondas, y a altura completa se vuelven más opacas; no se les pone fondo propio [V\*] — [Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass). El SDK de junio de 2026 suma una transición `crossFade` para hojas [V\*, Novedades de SwiftUI].
- Android: Material 3 tiene hoja **modal** y **estándar**, asa opcional, ancho máximo 640 dp [V\*] — [BottomSheet.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/BottomSheet.md); en Compose, `ModalBottomSheet` [V\*] — [Bottom sheets](https://developer.android.com/develop/ui/compose/components/bottom-sheets). (`f7-m3-hoja-inferior-estandar.jpg`)

**Los 5 MB y el arte**
- `index.html` pesa 5.333.692 bytes; `arte/aprobadas` suma 44 MB de PNG en 80 archivos [V repo, medido]. iOS admite 4 GB sin comprimir [V\*] — [Tamaños](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes). Play dice 500 MB de módulo base [curl; el escéptico no pudo ver el 500] — [Tamaño](https://support.google.com/googleplay/android-developer/answer/9859372) y Android Developers dice 200 MB comprimidos con bundles [V\*; el escéptico confirmó el 200 con la cita «compressed download size restriction of 200 MB for apps published with app bundles»] — [Reducir tamaño](https://developer.android.com/topic/performance/reduce-apk-size): **no coinciden**; sobre 200 MB se avisa a quien instala con datos móviles [curl, Play]. Apple pide incluir los medios en el paquete para que la primera apertura no espere descargas [V\*] — [HIG, Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding). Las tiendas entregan solo la variante de cada aparato [V\*] — [Apple](https://developer.apple.com/documentation/xcode/reducing-your-app-s-size).

**Sin conexión y llaves**
- iCloud Backup incluye los datos de la app [V\*] — [iCloud Backup](https://developer.apple.com/documentation/foundation/optimizing-your-app-s-data-for-icloud-backup). Android Auto Backup: hasta **25 MB** en Google Drive, cifrado con el bloqueo del teléfono (Android 9+) [V\*] — [Auto Backup](https://developer.android.com/identity/data/autobackup). El Secure Enclave crea llaves que no salen y **no importa llaves existentes** [V\*] — [Secure Enclave](https://developer.apple.com/documentation/security/protecting-keys-with-the-secure-enclave); Keystore impide extraer la llave [V\*] — [Keystore](https://developer.android.com/training/articles/keystore); Face ID: `LocalAuthentication` [V\*] — [LocalAuthentication](https://developer.apple.com/documentation/localauthentication/logging-a-user-into-your-app-with-face-id-or-touch-id). Dónde vive el dato si la app envuelve la web: ver sección 6.

**Movimiento reducido**
- SwiftUI: con «Reducir movimiento» evitar animaciones grandes, sobre todo las de tercera dimensión [V\*] — [accessibilityReduceMotion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion). HIG: «hacé el movimiento opcional», no animes lo frecuente, dejá cancelar [V\*] — [HIG, Motion](https://developer.apple.com/design/human-interface-guidelines/motion). Android: `areAnimatorsEnabled()` (API 26) da falso con escala 0 o ahorro de batería [V\*] — [ValueAnimator](https://developer.android.com/reference/android/animation/ValueAnimator); que «Quitar animaciones» ponga esa escala en 0 lo vi solo en artículos de la comunidad [NV]. Flutter expone `reduceMotion` [V\*, media_query.dart]; React Native, `isReduceMotionEnabled` [V\*] — [AccessibilityInfo](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/accessibilityinfo.md).

**Aspecto**
- Apple pide **quitar fondos propios** en barras y definir colores con variante clara, oscura y de **contraste aumentado**; el ícono se arma en **capas** con Icon Composer [V\*, Liquid Glass]. Plurales: catálogos de cadenas de Xcode [V\*] — [String catalogs](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) y cadenas de cantidad de Android [V\*] — [Recursos](https://developer.android.com/guide/topics/resources/string-resource).

### Inferencias
| Decisión web (hoy, en la PWA) | En nativo | Efecto |
|---|---|---|
| Letra grande | La da el sistema si se usan estilos del sistema o `sp` | Más fácil; probar AX5 (los estilos chicos suben hasta ~3,6×) y 200 % |
| Densidad por 700 px / 375 px | Clases de tamaño; el texto cambia en vivo | Rehacer: casi todo teléfono es «ancho compacto» [I] |
| Cajitas 2 × 2, flechitas a 347 px | Puntos/dp; flechita del sistema o símbolo que escala | Rehacer; con texto grande, una columna |
| Hojas que se arrastran | Nativo, con asa y tamaños; la HIG suma el botón «X» | Más fácil; el «volver a la hoja» se arma cerrando y reabriendo |
| Números que ruedan 0,9–1,8 s | Apagar con «Reducir movimiento» | Rehacer: la HIG pide no animar lo frecuente |
| Caché `homecoming-v7.N` | Cada versión pasa revisión | Se pierde el despliegue inmediato |
| ~~27 scripts Playwright~~ [corregido: 24 `.py` en `pruebas/` (23 con Playwright) y 38 en `pruebas/v751/`: 62 `.py`, 61 con Playwright] | No ven vistas nativas | ~~Se reescriben~~ [corregido: en nativo puro, sí. Con Capacitor la capa web sigue corriendo en un navegador y esas pruebas siguen sirviendo. **`mathcheck.py` sigue sirviendo** con matices, abajo] |

- **`mathcheck.py`** reimplementa el motor con 240 + 400 escenarios (120 × 2 métodos y 200 × 2) [V repo]. Un portado a Swift o Kotlin se compara contra él y contra `simulate` [I]. **Matices** (escéptico #13 y `cruces.md` #16):
  - cubre `simulate` y `monthSplit`, 2 de unas 186 funciones declaradas. No cubre `plan`, `monthPayments`, `freeCash`, ahorro, aguinaldo, fechas ni el cifrado del respaldo (WebCrypto: AES-GCM, HKDF, PBKDF2) [V];
  - no exige «al centavo». Tolera 0,5 colones. En los 240 escenarios base solo exige meses y mes de pago de cada deuda; los intereses solo se registran. Los 400 exigen intereses con esa tolerancia [V];
  - corre dentro de Chromium vía Playwright contra la app, y los escenarios se generan con `random.seed` dentro del script: no hay archivo de casos que se pueda llevar a otro lenguaje [V];
  - `split()` usa `round()` de Python (empates al par); Swift o Kotlin redondean distinto en empates [I].
- Las reglas 3 (caché de `sw.js`), 5 (sin `(?<`) y 6 (`esc()`) dejan de aplicar a vistas nativas; `esc()` sigue importando para HTML exportado [I].

### Huecos
- Cómo trata un WebView (si se envuelve la PWA) el tamaño de texto del sistema: `@capacitor/text-zoom` existe [V\*]; si el CSS `font: -apple-system-body` sigue Dynamic Type dentro de un WKWebView: [NV].
- Android sin Google Play Services (Huawei): qué más falla además del push remoto [NV].
- ~~Qué cambia en iOS 27 y Android 17 para hojas, tipografía y movimiento [NV].~~ [corregido: el escéptico no halló cambios de iOS 27 en la HIG de widgets ni de Live Activities; lo de hojas, tipografía y movimiento en iOS 27 y Android 17 sigue [NV].]

---

## 3. Animación del compañero y de la escena de bienvenida

*El escéptico no revisó esta sección punto por punto. Salvo el cambio de marcas, queda como la dejó el investigador.*

### Takeaway
Con arte que dibuja un modelo de imagen (regla 8), lo más barato y seguro son **piezas recortadas con transparencia + movimiento en código** (SwiftUI/Core Animation, Compose), que es como ya se mueve la casa en la web. Lottie y Rive valen solo si alguien va a «armar» el personaje con capas o huesos; el peso lo ponen las imágenes, no el formato.

**Efecto de `cruces.md` #2** [I]: Wilmer aclaró que el tarrito es personaje de marca, no el centro de la app. Pierde peso la animación de «estados de ánimo dentro de la app» y los 8 estados. Gana peso lo de marca: el ícono (en iOS, capas con Icon Composer; en Android 12+, ícono vectorial del lanzamiento) y la animación corta. Producir animación para redes no es de F7.

### Hallazgos citados
- **Ya existe:** la casa se mueve con piezas recortadas de la casa aprobada; el tarrito tiene 7 niveles; la investigación previa propone 8 estados y 3 poses nuevas; las piezas pesan 8–12 KB [V repo, CLAUDE.md, `tarrito-companero.md`, `bienvenida-y-arte.md`].
- **Apple:** Core Animation (iOS 2+) anima con la GPU [V\*] — [Core Animation](https://developer.apple.com/documentation/quartzcore); SwiftUI trae `repeatForever` y, desde iOS 17, `KeyframeAnimator` y `PhaseAnimator` [V\*] — [Animation](https://developer.apple.com/documentation/swiftui/animation), [KeyframeAnimator](https://developer.apple.com/documentation/swiftui/keyframeanimator); SpriteKit (iOS 7+) es un marco 2D con animaciones, física y partículas [V\*] — [SpriteKit](https://developer.apple.com/documentation/spritekit).
- **Android:** Compose anima visibilidad, valores y propiedades «indefinidamente» (`InfiniteTransition`) [V\*] — [Animaciones](https://developer.android.com/develop/ui/compose/animation/introduction); `AnimatedImageDrawable` (API 28) reproduce imágenes animadas tipo GIF decodificando en otro hilo [V\*] — [AnimatedImageDrawable](https://developer.android.com/reference/android/graphics/drawable/AnimatedImageDrawable).
- **Lottie** dibuja de forma nativa animaciones de After Effects exportadas como JSON [V\*] — [lottie-android](https://raw.githubusercontent.com/airbnb/lottie-android/master/README.md), [lottie-ios](https://raw.githubusercontent.com/airbnb/lottie-ios/master/README.md). Su especificación admite **imágenes como recurso**; los formatos «varían según el reproductor» [V\*] — [lottie-spec](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/assets.md). `.lottie` empaqueta animaciones e imágenes comprimidas [V\*] — [dotlottie-web](https://raw.githubusercontent.com/LottieFiles/dotlottie-web/main/README.md). LottieFiles dice que ahorra más cuando hay imágenes (291,4 KB a 24 KB) [NV, cifra de proveedor] — [LottieFiles](https://lottiefiles.com/blog/working-with-lottie-animations/optimize-lottie-files-for-faster-page-load-speeds).
- **Rive:** un núcleo C++ con runtimes para Apple, Android, Flutter, Unity y web; el de iOS pide iOS 14+ [V\*] — [rive-runtime](https://raw.githubusercontent.com/rive-app/rive-runtime/main/README.md), [Package.swift](https://raw.githubusercontent.com/rive-app/rive-ios/main/Package.swift); hay runtime para React Native y Flutter [V\*] — [rive-react-native](https://raw.githubusercontent.com/rive-app/rive-react-native/main/README.md), [pub.dev](https://pub.dev/packages/rive). Que admita **imágenes raster con mallas y huesos** y archivos 10–15 veces menores que Lottie salió solo del buscador y del blog del proveedor [NV] — [Rive, mallas](https://rive.app/blog/intro-to-meshes).
- **Lanzamiento:** en iOS la pantalla de lanzamiento no es «expresión artística» y se parece a la primera pantalla; la bienvenida ilustrada va **después** [V\*] — [HIG, Launching](https://developer.apple.com/design/human-interface-guidelines/launching). En Android 12+ el sistema dibuja el splash (ícono vectorial, animación de ~1.000 ms recomendada) [V\*] — [Splash](https://developer.android.com/develop/ui/views/launch/splash-screen). (`f7-android-splash-secuencia.jpg`)

### Inferencias
- **Formatos que un modelo de imagen y un animador pueden producir [I]:** (a) **piezas PNG/WebP con alfa** movidas por código (el método actual); (b) **Lottie/.lottie con capas de imagen** y fotogramas clave, un «títere de papel» sin vectores; (c) **Rive** con la imagen en una malla con huesos, si lo del proveedor es cierto; (d) **secuencia de cuadros** (hoja de sprites o WebP animado): el punto débil del modelo es la consistencia entre cuadros. Video con transparencia: no revisé [NV].
- **Peso:** con cualquiera, lo pesado son las imágenes: 12 cuadros de 50 KB son ~600 KB [I]; las piezas actuales y los 7 niveles del tarrito (~0,6 MB [V repo]) caben holgados. Lottie o Rive agregan código a la app, no a la imagen [I].
- **Regla 8:** mover piezas del modelo es compatible; redibujar formas en Rive o Lottie no, salvo que solo «arme» el arte aprobado [I].
- El compañero «callado por defecto» se resuelve con SwiftUI/Compose sin librerías; Rive vale si las poses y transiciones crecen (máquinas de estado) [I]. Con movimiento reducido: fundido o pose fija [I].

### Huecos
- Licencia, precio del editor y tamaño de los runtimes de Rive: `rive.app` bloqueado [NV]. Documentación de Lottie (`airbnb.io`) bloqueada: solo README y especificación.
- No probé ningún formato con el arte real.

---

## 4. Onboarding en una app nativa

*El escéptico tocó de esta sección solo el permiso de notificaciones de Android 13 (se sostiene) y el cuestionario de edad de Apple (pasó a la sección 5). Lo demás queda como lo dejó el investigador, con las marcas cambiadas.*

### Takeaway
En nativo, la primera impresión pasa a ser la ficha de la tienda, luego un lanzamiento sin arte y recién entonces la bienvenida con la casa. El permiso de notificaciones se pide **en contexto**, no en la bienvenida; en iPhone existe una vía «provisional» que no pregunta.

### Hallazgos citados
- **En contexto:** Apple dice que es mejor pedir cuando la persona programa su primera tarea que automáticamente al primer arranque [V\*] — [Pedir permiso](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications). La HIG: no pedir al lanzar salvo necesidad; una pantalla previa con **un solo botón** que abra el aviso del sistema y sin llamarlo «Permitir» [V\*] — [HIG, Privacidad](https://developer.apple.com/design/human-interface-guidelines/privacy).
- **Provisional** (iOS 12): notificaciones en silencio, solo en el Centro de notificaciones, con «Mantener» o «Desactivar»; se puede pedir al arrancar sin mostrar aviso [V\*] — [Pedir permiso](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications), [provisional](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/provisional).
- **Android 13+:** notificaciones apagadas en instalaciones nuevas; con target 33+ la app decide cuándo preguntar; se recomienda esperar y pedir tras una acción (por ejemplo tocar una campana) [V\*] — [Permiso](https://developer.android.com/develop/ui/views/notifications/notification-permission). El escéptico confirmó «Android 13 (API level 33)» [V\*]. (`f7-android-permiso-notificaciones-flujo.jpg`)
- **Onboarding:** rápido, **opcional**, enseñar haciendo, no repetirlo si se saltó pero dejarlo en Ajustes, posponer lo no esencial; al reabrir, restaurar el estado [V\*] — [HIG, Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding), [HIG, Launching](https://developer.apple.com/design/human-interface-guidelines/launching).
- **ATT** solo hace falta si se vinculan datos con los de otras empresas para publicidad o se comparten con corredores de datos; el IDFV se usa sin ATT; un SDK de análisis que reutilice datos para publicidad cuenta como seguimiento [V\*] — [Privacidad y uso de datos](https://developer.apple.com/app-store/user-privacy-and-data-use/), [ATT](https://developer.apple.com/documentation/apptrackingtransparency). Los SDK deben traer su **manifiesto de privacidad** [V\*] — [Privacy manifest](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files). Apple pide permitir usar la app sin iniciar sesión si no hay funciones de cuenta significativas (5.1.1(v)) [V\*] — [Guidelines](https://developer.apple.com/app-store/review/guidelines/).

### Inferencias
- Orden razonable: ficha → lanzamiento instantáneo (sin casa) → bienvenida con la casa y el nombre → al poner el día de pago, una pregunta propia («¿Querés que te avise ese día?») que dispara el diálogo del sistema [I].
- Sin SDK de publicidad ni de análisis ajeno no hace falta ATT; cada SDK suma manifiesto y cuestionario [I]. El splash de Android no deja usar la casa [I].

### Huecos
- No medí cuánta gente tica deja encendidas las notificaciones; la encuesta de la beta podría preguntarlo [NV]. No revisé las reglas de Google Play sobre pedir permisos o calificaciones al primer arranque [NV].

---

## 5. Políticas de las tiendas para una app de finanzas personales en Costa Rica

*La parte de quién publica está completa en la sección «Quién puede publicar», arriba. Acá queda lo que rodea.*

### Takeaway
Homecoming no presta, no mueve plata y ~~guarda todo en el teléfono~~ [corregido, `cruces.md` #21: guarda sus datos en el teléfono y, **con el respaldo cifrado encendido, sube paquetes cerrados al servidor** (spec 6j). «Nada sale del teléfono» es falso en ese caso], así que casi nada de la política de préstamos le toca. **Lo que sí puede tocar es quién publica.** ~~Apple pide que las apps de «gestión de dinero» vengan de la institución que presta el servicio (3.2.1(viii)) y que las de campos muy regulados **o que piden información sensible** vengan de una **entidad legal** (5.1.1(ix)).~~ [corregido, `cruces.md` #20: las dos guías dicen «should» para quién presenta la app («must» para tener licencias y permisos, en 3.2.1(viii)) [corregido tras la segunda revisión]: Apple **recomienda con fuerza** que las apps de «gestión de dinero» las envíe la institución que presta el servicio (3.2.1(viii)) y que las de campos muy regulados **o que piden información sensible** las envíe una **entidad legal** (5.1.1(ix)). No es una prohibición escrita; el mensaje real de un rechazo por 5.1.1(ix) sí dijo «must».] ~~Google recomienda cuenta de **organización** (con D-U-N-S) a quien ofrezca «productos y servicios financieros».~~ [corregido: según el anuncio del 17 jul 2024, Google **exige** cuenta de organización a quien ofrezca «productos y servicios financieros» («must register as an Organization») [R]; falta confirmarlo en la fuente primaria y saber si un planificador cae en esa definición.] Si un planificador de deudas cae ahí, es pregunta para el abogado antes de enviar nada. **Lectura matizada del escéptico:** 3.2.1(viii) se usa contra apps de préstamos y de mover dinero; 5.1.1(ix) es el que puede tocar a Homecoming.

### Hallazgos citados
**Apple**
- 3.2.1(viii): las apps de comercio financiero, inversión o **gestión de dinero** ~~deben~~ [corregido: «should», **deberían**] ser enviadas por la institución financiera que presta esos servicios y tener licencias y permisos. ~~5.1.1(ix): las de campos muy regulados («banca y servicios financieros»…) deben venir de una **entidad legal**, no de un individuo.~~ [corregido: la cita estaba recortada. Completa: «highly regulated fields (…) **or that require sensitive user information** should be submitted by a legal entity that provides the services, and not by an individual developer». Texto exacto arriba.] 3.2.2(ix): préstamos personales con APR máximo de 36 % y sin pago total exigido en 60 días o menos [V\*] — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) (actualizadas el 8 jun 2026).
- Los casos del foro bajo 3.2.1(viii) son de apps de préstamos (776099, 780643); 704470 es una pregunta hipotética sobre mover dinero, **no un rechazo**. **No hallé** un planificador local rechazado por eso [V\*] — [776099](https://developer.apple.com/forums/thread/776099), [780643](https://developer.apple.com/forums/thread/780643), [704470](https://developer.apple.com/forums/thread/704470). Un resumen del buscador decía que apps de presupuesto habían sido rechazadas; **los hilos no lo respaldan** [NV]. Y hay planificadores de personas vivos en la tienda (ver «Quién puede publicar», punto 5), con el sesgo del sobreviviente.
- **4.2:** «Your app should include features, content, and UI that elevate it beyond a repackaged website. If your app is not particularly useful, unique, or "app-like," it doesn't belong on the App Store.» **2.5.2:** «Apps should be self-contained in their bundles, and may not read or write data outside the designated container area, nor may they download, install, or execute code which introduces or changes features or functionality of the app, including other apps.» **5.1.1(v):** «If your app doesn't include significant account-based features, let people use it without a login.» [V\*, mismas Guidelines] Un rechazo real de 4.2 a una app hecha con Capacitor, enero de 2026: contenido de un tercero, «not sufficiently differentiated from web browsing», Core Location y compartir «not robust enough» [V\*]. Que haya muchas apps Capacitor en la tienda: solo [R]. **Nada en 2.5.2 prohíbe empaquetar los archivos web dentro de la app.**
- **Privacidad:** política enlazada en la ficha y dentro de la app (5.1.1(i)). La etiqueta «Otra información financiera» incluye «salario, ingresos, activos, **deudas**»; lo que solo se procesa en el aparato **no se considera recopilado**; «recopilar» es sacar datos y guardarlos en forma legible más tiempo del que toma atender la solicitud [V\*] — [Detalles de privacidad](https://developer.apple.com/app-store/app-privacy-details/). El escéptico leyó dos versiones de la definición en la misma página: «transmitting data off the device in a way that allows you and/or your third-party partners to access it for a period longer than what is necessary…» y «…and storing it in a readable form…» [V\*].
- **Cobro:** desbloquear funciones exige compras dentro de la app (3.1.1); 15 % de comisión bajo 1 millón de USD [V\*] — [Small Business Program](https://developer.apple.com/app-store/small-business-program/). **Cuenta:** 99 USD al año, como individuo o como organización (entidad legal, D-U-N-S, sitio web) [V\*] — [Inscripción](https://developer.apple.com/programs/enroll/). TestFlight: hasta 10.000 probadores externos; el primer build pasa revisión [V\*] — [TestFlight](https://developer.apple.com/testflight/). Revisión: ≥50 % en <24 h, 90 % en <48 h [V\*] — [App Review](https://developer.apple.com/distribute/app-review/).
- **Requisitos que cambian cada año (lo que el investigador dejó afuera):** Xcode 26 con el SDK 26 desde el 28 abr 2026; cuestionario de edad de Apple (sistema nuevo, plazo del 31 ene 2026); página de «upcoming requirements» [V\*]. **Cifrado:** Apple pide declarar `ITSAppUsesNonExemptEncryption`; el cifrado «built into the operating system» (por ejemplo HTTPS) está exento de documentación, el propio de la app no; y «you might alternatively be required to submit a year-end self-classification report to the U.S. government» [V\*]. El respaldo cifrado de punta a punta entra acá [I]. Al abogado.

**Google Play** (las lecturas de `support.google.com` son [curl]; detalle en «Quién puede publicar», punto 6)
- Toda app publicada, también en pruebas, llena la **declaración de funciones financieras**, incluso para decir que no ofrece ninguna. Hay préstamos y banca, pagos, compras a plazo, cripto, bolsa y **«servicios de apoyo»: monitoreo de crédito, asesoría financiera, seguros, otro** [curl; coincide con [R]; lo de «servicios de apoyo» sin otra vía, [NV]] — [Declaración](https://support.google.com/googleplay/android-developer/answer/13849271).
- La política define «productos y servicios financieros» como los de **administración o inversión de dinero**, «incluida asesoría personalizada» [curl; coincide con [R]]; las apps de préstamos y las **«accesorias» (calculadoras y guías de préstamos)** no pueden pedir permisos como contactos, fotos o ubicación precisa; Costa Rica **no** está en la lista de países con licencia especial [curl; el escéptico no lo revisó] — [Servicios financieros](https://support.google.com/googleplay/android-developer/answer/9876821).
- **Cuenta:** ~~Google dice «elegí organización» si ofrecés «productos y servicios financieros, incluidos banca, préstamos, bolsa…»; el D-U-N-S es gratuito~~ [corregido: eso es lo que el investigador leyó por `curl` [curl]. Otras vías dicen «must register as an Organization» [R]. Sin resolver. El D-U-N-S gratuito: [curl]] — [Tipo de cuenta](https://support.google.com/googleplay/android-developer/answer/13634885). Las cuentas **personales** nuevas necesitan una prueba cerrada con **12 personas durante 14 días** [curl; coincide con [R] de un tercero] — [Pruebas](https://support.google.com/googleplay/android-developer/answer/14151465). Costa Rica admite registro de desarrollador y de comerciante (CRC) [NV: [curl], sin otra vía] — [Ubicaciones](https://support.google.com/googleplay/android-developer/answer/9306917). La cuota de 25 USD viene de la investigación previa [V repo, `SINTESIS.md`].
- **Data safety:** hay que llenar el formulario con política de privacidad **aunque no se recopile nada**; los datos procesados solo en el aparato **no se declaran**, ni los enviados cifrados de punta a punta que nadie más puede leer [curl; coincide con [R]] — [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469). Revisión: hasta siete días o más para ciertas cuentas [NV: [curl], sin otra vía] — [Estado](https://support.google.com/googleplay/android-developer/answer/6334282). Verificación de desarrolladores: desde el 30 sep 2026 en «regiones seleccionadas», global en 2027 [V\*] — [Android](https://developer.android.com/developer-verification). **El escéptico lo cerró:** las regiones son Brasil, Indonesia, Singapur y Tailandia; Costa Rica no aparece.

### Inferencias
- No presta ni mueve dinero: quedan fuera préstamos y pagos. El riesgo es de **clasificación**: «gestión de dinero» y, sobre todo, «información sensible» en Apple; «asesoría personalizada» en Google [I]. Un texto honesto en la ficha y la declaración correcta ayudan; qué casilla de Play corresponde no lo pude confirmar [NV].
- **El punto de fondo es quién publica.** Si cualquiera de las dos pide entidad legal, Wilmer necesitaría una sociedad y un D-U-N-S antes de publicar: toca la regla «no se cobra antes del abogado» [I sobre V repo, CLAUDE.md].
- **Etiquetas:** la app sola, sin el respaldo encendido, puede declarar «datos no recopilados». Con el respaldo cifrado encendido, el teléfono sube paquetes cerrados al servidor (`cruces.md` #21); por eso la frase «nada sale del teléfono» no vale y la etiqueta depende de lo que sigue. El respaldo cifrado de punta a punta calza con la excepción de Google; en Apple la definición exige guardado «en forma legible», así que el paquete sellado probablemente no cuenta, aunque IP e identificadores del servicio podrían obligar a declarar algo [I]. **Laguna que marcó el escéptico:** Apple no parece tener una excepción explícita de cifrado de punta a punta (una búsqueda de «encrypt» en la página no halló nada; la búsqueda la hizo la herramienta, no él) [V\*]. La respuesta final depende de si el servidor del respaldo puede «acceder» a algo legible. Decidirlo con el abogado.
- Sin cuenta ni login cumple 5.1.1(v) [I]. **Envolver la PWA, tres casos** (el investigador los mezclaba): (a) envoltorio de una URL remota: riesgo alto con 4.2 y con 2.5.2; (b) web empaquetada sin funciones nativas: riesgo medio; (c) web empaquetada más widget, notificaciones locales y atajos: es lo que 4.2 quiere ver [I sobre V\*]. Si algún día se usara un generador comercial de apps, el escéptico remite a 4.2.6 (sin citar el texto) [V\*].
- Cada cambio pasa revisión (Apple ~1–2 días; Google, horas a siete días según la cuenta): «subir el caché y listo» desaparece [I].

### Huecos
- Si Apple Developer Program acepta inscripción desde Costa Rica y con qué documentos: la página no lista países [NV]. Qué opción de la declaración de Google corresponde a un planificador de deudas [NV].
- Ley 8968 y PRODHAB (registro de bases de datos): solo un resumen del buscador; parece excluir bases personales no comercializadas, sin confirmar cómo toca un servicio de paquetes cifrados [NV]. Play Billing: no revisado [NV].

---

## 6. Opciones de tecnología y cuánto se reutiliza

**No decido la tecnología.** Comparo y marco lo que falta.

### Takeaway
En **todas** las opciones los widgets, Live Activities, controles y App Intents de iPhone se escriben en Swift/SwiftUI y los de Android en Kotlin con Glance. Lo que cambia es dónde vive el resto: Capacitor reutiliza casi todo; Swift + Kotlin es lo más fiel y lo más caro; React Native, Flutter y KMP quedan en medio. ~~Capacitor es lo más difícil de defender ante Apple.~~ [corregido: el escéptico dice que el riesgo de Apple estaba mal pesado. Se le anotaba a Capacitor sin contar lo que lo atenúa (empaquetar los archivos y sumar funciones nativas) y no se le anotaba nada a las demás. Ver la fila de Capacitor.] Y la comparación dejaba afuera lo que más pesa para una persona sola que no programa: ver la segunda tabla.

### Hallazgos citados
- **Hoy [V repo, medido]:** `app/index.html` tiene 2.162 líneas y 5,3 MB; `simulate(debts,budget,method,opts)` (línea 1206) es una función pura sobre arreglos con `cents()`; `plan()`, `monthPayments()` y `freeCash()` dependen del estado global `S` y de `localISO()`. El motor tiene oráculo independiente en Python (`mathcheck.py`). Los textos viven en un diccionario `I18N` con paridad ES/EN.
- **Widgets siempre nativos:** «se usa SwiftUI para la interfaz» de widgets y Live Activities; el escéptico confirmó «To create the user interface for each feature, use SwiftUI» [V\*] — [Estrategia](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy). `home_widget` (Flutter) dice que «no permite escribir widgets con Flutter; hay que escribirlos con código nativo» [V\*] — [pub.dev](https://pub.dev/packages/home_widget). `expo-widgets` (iOS) está en alfa [NV: «alfa» salió del buscador; el paquete publicó la 57.0.23 el 6 oct 2026] — [npm](https://registry.npmjs.org/expo-widgets); `@bacons/apple-targets` genera objetivos como widgets [V\*] — [npm](https://registry.npmjs.org/@bacons/apple-targets); `react-native-android-widget` es comunitario [V\*] — [npm](https://registry.npmjs.org/react-native-android-widget).
- **React Native** crea las vistas nativas con componentes de React [V\*] — [Componentes](https://raw.githubusercontent.com/facebook/react-native-website/main/docs/intro-react-native-components.md). **Flutter** dibuja su propia interfaz con Skia o Impeller (según la página de Rive para Flutter) [V\*] — [pub.dev/rive](https://pub.dev/packages/rive). **KMP** comparte lógica y deja la UI nativa o compartida con Compose Multiplatform [V\*] — [KMP](https://kotlinlang.org/docs/multiplatform/kmp-overview.html), [Compose y Jetpack](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-and-jetpack-compose.html). ~~Que Compose en iOS salió **estable** (1.8.0, mayo de 2025) lo vi solo en el título del blog del proveedor [NV].~~ [corregido: el escéptico vio Compose Multiplatform y Kotlin Multiplatform para iOS en «Stable» en la página de plataformas de Kotlin [V\*]. El número 1.8.0 y la fecha siguen sin verificar.]
- **Capacitor 8.5.3** (publicada el 7 oct 2026) [V\*] — [npm](https://registry.npmjs.org/@capacitor/core): «runtime nativo multiplataforma para apps web»; se anima a escribir Swift o Java propios cuando no hay complemento [V\*] — [Introducción](https://raw.githubusercontent.com/ionic-team/capacitor-docs/main/docs/index.md), [Código nativo](https://raw.githubusercontent.com/ionic-team/capacitor-docs/main/docs/main/ios/custom-code.md). ~~Los procesos que Apple documenta para archivar y subir pasan por Xcode en una Mac [V] — [Reducir tamaño].~~ [corregido: la página citada es sobre reducir el tamaño de la app y no dice eso. Ver la fila «La Mac» de la segunda tabla.]

### Inferencias
**Tabla 1. Las opciones**

| Opción | Reutiliza de hoy | Costo para un equipo muy chico | Arte y animación | Riesgo propio |
|---|---|---|---|---|
| **Capacitor** | Casi todo: `index.html`, `simulate`, i18n, arte y CSS. ~~Pruebas: se reescriben.~~ [corregido: **las pruebas de la capa web siguen corriendo** en un navegador] | El más bajo para empezar [I, sin horas]; widgets y atajos igual en Swift y Kotlin. **Más: la Mac, un almacén de datos que no sea `localStorage` y una copia nativa para el widget (tabla 2)** | Se quedan; la letra grande y la hoja nativa **no** vienen gratis [NV]; `@capacitor/text-zoom` existe [V\*] | **Tres casos ante 4.2 y 2.5.2:** (a) envoltorio de una URL remota, riesgo alto; (b) web empaquetada sin funciones nativas, medio; (c) web empaquetada más widget, avisos locales y atajos, lo que 4.2 quiere ver [I sobre V\*]. Si se eligiera esta opción, el escéptico advierte: nunca `server.url` remoto ni bajar JS que cambie funciones. ~~No se ve nativo~~ [corregido: es [I] y el informe lo dejaba [NV] en otra parte; no vale como argumento] |
| **React Native / Expo** | `simulate` y lógica en JS, textos, arte; **no** HTML/CSS ni pruebas | Medio: reescribir toda la UI en un lenguaje [I, sin horas] | `Animated`; Lottie/Rive disponibles | Widgets en alfa o comunitarios |
| **Flutter** | Textos y arte; lógica **portada** a Dart | Medio-alto: otro lenguaje, UI propia [I, sin horas] | Rive con runtime oficial | No nativo; widgets en nativo |
| **KMP (+ Compose MP)** | La lógica se **porta una vez** a Kotlin; textos; arte | Alto al inicio: ~~dos IDE~~ [corregido: «dos IDE» es [I] sin fuente] | UI nativa o Compose compartida | ~~Menos gente con experiencia~~ [corregido: [I] sin fuente]. Compose Multiplatform y KMP para iOS figuran «Stable» [V\*] |
| **Swift + Kotlin** | Spec, escenarios de prueba, textos y arte; el motor se porta **dos veces** | El más alto: dos bases y dos tiendas [I, sin horas] | SwiftUI y Compose a mano | Doble mantenimiento |
| **Mixta: nativo en una plataforma, PWA en la otra** (la sumó el escéptico) | Sin evaluar [NV] | Sin evaluar [NV] | Sin evaluar [NV] | Sin evaluar [NV]. Idea: iPhone nativo primero, por los widgets y los avisos, y la PWA para Android, o al revés. El informe dio la proporción de iPhone (~8 % a ~42 % según la fuente [V repo, `caminos-nuevos.md`]) y no la usaba |

**Tabla 2. Lo que la tabla 1 no traía** (lo dijo el escéptico; vale para todas las opciones salvo donde se indica)

| Tema | A quién toca | Qué hay |
|---|---|---|
| **La Mac** | Toda opción con app de iPhone | Compilar para iPhone exige macOS y Xcode [I: el escéptico lo afirma sin marca ni fuente]. Apple documenta cómo **subir** un build con Xcode, Swift Playground, `altool`, Transporter (app de macOS), la API de App Store Connect (`builduploads`) y Xcode Cloud [V\*]. Xcode Cloud trae 25 horas de cómputo al mes con la membresía [V\*]. Si se puede armar y subir **sin tener** una Mac propia: [NV]. |
| **Dónde vive el dato** | Capacitor y toda opción con WebView; el widget en todas | Hoy los datos están en `localStorage` [V repo, `CLAUDE.md`]; con el respaldo cifrado encendido, además hay una copia cerrada en el servidor (`cruces.md` #21). La guía de almacenamiento de Capacitor dice «The OS will reclaim local storage from Web Views if a device is running low on space» y recomienda Preferences o SQLite [V\*]. Además, **el widget corre en otro proceso y solo ve lo que está en un App Group** (iPhone) [V\*], o en SharedPreferences (Android) [I]: no ve el `localStorage` del WebView. Hay que escribir una **copia nativa**. Esto cambia el costo de Capacitor. |
| **Migración desde la PWA** | Todas | El `localStorage` de Safari o de la PWA instalada no pasa solo a la app nativa [I]. Hay exportación y respaldo cifrado; falta decir que esa es la vía y qué pasa con los usuarios de la beta [I]. |
| **Mantenimiento anual obligatorio** | Todas; no depende del stack | Apple exige Xcode 26 con el SDK 26 desde el 28 abr 2026 [V\*]. Google Play subió a target 36 el 31 ago 2026 [V\*, ver «Dónde se contradicen las fuentes»] y el 37 viene [R]. Cuestionario de edad de Apple y página de «upcoming requirements» [V\*]. Se suma a «cada versión pasa revisión». |
| **Cumplimiento de exportación del cifrado** | Todas | Ver la sección 5: `ITSAppUsesNonExemptEncryption`, exención solo para el cifrado del sistema, posible informe anual de autoclasificación [V\*]. El respaldo de punta a punta (AES-GCM, HKDF, PBKDF2) entra acá [I]. Al abogado. |
| **Letra grande dentro de un WebView** | Capacitor | `@capacitor/text-zoom` existe (`get`, `getPreferred`, `set`) [V\*]. Si el CSS `font: -apple-system-body` sigue Dynamic Type dentro de un WKWebView: la página de WebKit habla de estilos de texto del sistema para contenido web, pero no confirma el escalado [NV]. |
| **Probar sin ser programador** | Todas | XCUITest, Maestro u otros: no se comparan. La regla 12 del repo («una prueba tiene que poder fallar») y la captura de pantalla automática (frente aparte) dependen de esto [I]. |
| **Interoperar el respaldo** | Todas, si la PWA sigue viva | Si la PWA sigue viva (pareja con un iPhone y un Android), el formato del paquete cifrado tiene que ser **idéntico** en Swift y Kotlin. No es solo «la clave de rescate sigue haciendo falta»: es trabajo de portado con vectores de prueba [I]. |
| **Portar el motor con garantía** | Todas salvo Capacitor y React Native | Antes de portar: exportar los casos y las salidas de `sim()` a JSON con un script nuevo, sin tocar el actual; decidir y probar el redondeo en empates; escribir vectores de prueba aparte para el cifrado del respaldo [I, escéptico #13]. |

- **El motor:** salvo Capacitor y React Native hay que portar `simulate`; `mathcheck.py` y sus 640 escenarios verifican cada porte [I], con los matices de la sección 2. Los números son `Double` en JS, Swift, Kotlin y Dart y con las mismas operaciones deberían coincidir al centavo; **no lo probé** [I].
- Las reglas 3 a 6 de CLAUDE.md se reescriben por plataforma; el arte (44 MB de PNG y piezas) viaja bien en todas [I]. ~~Con Capacitor se pierde la sensación nativa y se arriesga la revisión; con dos bases, tiempo [I].~~ [corregido: «se pierde la sensación nativa» es [I] y el riesgo de revisión depende del caso (a), (b) o (c) de la tabla 1.]
- **El costo «más bajo / medio / alto» es [I], sin horas.** No debe leerse como medición.

### Huecos
- No hay horas estimadas ni sé la experiencia de Wilmer con Xcode o Android Studio [NV]. Documentación oficial de React Native, Flutter, Capacitor, Expo y Rive bloqueada (leí README, fuentes y `npm`) [V\*].
- No verifiqué el WebView con el texto del sistema ni su rendimiento en Android barato [NV]; ni si las apps de «gestión de dinero» de individuos pasan 3.2.1(viii) en la práctica [NV: las fichas de la sección «Quién puede publicar» dicen que hoy se publican, no cómo las revisaron].

---

## 7. Caminos nuevos que solo una app nativa permite

*El escéptico revisó de esta sección solo el camino 6. El resto queda como lo dejó el investigador, con los matices de las secciones 1, 2 y 5.*

### Takeaway
Seis caminos. Los tres primeros son baratos y calzan con «abrir la app dos veces al mes» (día que te pagan, día que pagás) de `caminos-nuevos.md`. El cuarto y el quinto piden más decisión. El sexto es un **«no» con evidencia en Android y con juicio de producto en iPhone**: la Live Activity el día de pago.

### Hallazgos citados
**1. Widget «próximo pago» y «horas a casa» (inicio y bloqueo).** *Evidencia:* rectangular en bloqueo (iOS 16+), Glance en Android, recarga diaria dentro del presupuesto típico, App Group [V\*, sec. 1]. Hoy esa info vive en una tarjeta de Hoy [V repo, `LENGUAJE.md`]. *Contra:* Apple desaconseja copiar el ícono y pide info que cambie, y «horas a casa» cambia al anotar un pago, no a diario; el bloqueo es público (sin montos); el arte pierde color en tinte; en teléfonos Android el bloqueo no está documentado [V\*, I]. *Nuevo (escéptico):* el widget no lee el `localStorage` del WebView (tabla 2, sección 6); y con target 37 en Android 17, si el widget lleva arte hay que medir el tope de memoria (sección 1).

**2. Notificación local del día de pago con botones.** *Evidencia:* locales sin servidor; hasta 4 (iOS, vista de detalle) o 3 (Android) botones; texto en iOS y respuesta directa en Android; permiso en contexto [V\*, sec. 1 y 4]. Los recordatorios que nombran un gasto concreto rindieron más en tres bancos de Filipinas, Perú y Bolivia [V repo, `caminos-nuevos.md`]. *Contra:* registro falso con un toque; tope de 64 pendientes en iPhone (**un disparador repetido cuenta como uno**, [I]); Android apaga alarmas al reiniciar y limita las exactas; fabricantes agresivos; sin datos sensibles en la notificación [V\*]. En app nativa los avisos locales no necesitan servidor (`cruces.md` #13).

**3. «Ya pagué» por Siri, Spotlight, botón de Acción y atajos del ícono.** *Evidencia:* App Intents y App Shortcuts sin configurar (iOS 16+), controles y botón de Acción (iOS 18), atajos del ícono (Android, hasta cuatro), `UndoableIntent` para revertir [V\*, sec. 1]. En la PWA no hay `shortcuts` en el manifiesto y no existe Siri [V repo]. *Contra:* Siri en es-CR sin verificar; cada atajo es un camino más para registrar sin pensar [NV, I]; hay que decir cuál monto anota, el del plan y no el mínimo (`cruces.md` #10).

**4. El tarrito fuera de la app (widget con estado y pose).** *Evidencia:* 8 estados y 3 poses propuestos [V repo]; Apple valora widgets con variantes; el arte a color se desatura en tinte [V\*]. *Contra:* cualquiera lo ve en tu pantalla (el ánimo delata el estado de la deuda); no se mueve; no hay estudio de mascotas y deuda [V repo]; contradice el «callado por defecto». **Con `cruces.md` #2, este camino pierde peso:** el tarrito es personaje de marca, no el centro de la app [I]. Decide Wilmer.

**5. Llave y respaldo del sistema.** *Evidencia:* llavero y Secure Enclave, Keystore, Face ID y huella; iCloud Backup y Auto Backup (25 MB, cifrado con el bloqueo) restauran la app en un teléfono nuevo del mismo sistema [V\*, sec. 2]. Reemplaza el camino 10 de `caminos-nuevos.md` (passkey con PRF, de resultado incierto) por algo documentado [V repo; I]. *Contra:* no cruza iPhone y Android ni sirve para «pareja»; la clave de rescate del spec 6j sigue haciendo falta para el servidor; toca el cifrado (reglas 1 y 10); el Secure Enclave no importa llaves [V\*, I]. *Nuevo (escéptico):* si la PWA sigue viva, el formato del paquete cifrado tiene que ser idéntico en Swift y Kotlin, con vectores de prueba; y el cifrado propio pide la declaración de exportación (sección 6, tabla 2) [I].

**6. «No»: Live Activity o Live Update el día de pago.** *Evidencia:* iOS: «work best for … activities that don't exceed eight hours» y «tasks and events that have a defined beginning and end»; Android llama «inapropiados» a alertas y eventos futuros y manda a un widget [V\*, sec. 1]. Programar una Live Activity para una fecha existe (iOS 26), pero el contenido no encaja [V\*, I]. **Veredicto del escéptico:** se sostiene en los hechos; el «no» de iOS es juicio, no regla, y queda como decisión de producto [I]. *Contra del «no»:* una Live Activity corta de «pago en curso» con la fecha límite podría servir; sin evidencia [I].

### Inferencias
- Orden por valor y costo [I]: **2** → **1** → **3** → 5 → 4 → (6 solo si cambia la evidencia). Los tres primeros sirven sin tocar el motor ni montar servidor; el 5 cambia el cifrado y el 4 toca el tono del producto [I]. Los puntajes de valor y costo son del investigador.
- 1, 2 y 3 comparten el principio de «tecnología calmada» ya citado: **menos aperturas, claridad en el momento justo** [V repo]. Ninguno tiene estudio con gente de Costa Rica; las pruebas con cinco personas de `caminos-nuevos.md` siguen valiendo [I].

### Huecos
- No hay datos locales de cuántos usarían widgets o notificaciones [NV]. La proporción de iPhone varía entre ~8 % y ~42 % según la fuente [V repo, `caminos-nuevos.md`]; cada camino solo-Android o solo-iPhone cambia de valor.

---

## Apoyo: hosts bloqueados, evaluación de fuentes, imágenes y cómo llegué aquí

### Hosts bloqueados
Nadie rodeó ningún bloqueo. El investigador usó hosts que el proxy dejó pasar (`raw.githubusercontent.com`, `registry.npmjs.org`, `pub.dev`, `kotlinlang.org`). La herramienta de lectura rechazó `support.google.com`, pero el proxy dejó pasar `curl` a ese host; así leyó el investigador Play Console. **Si eso no es lo que Wilmer quiere, que lo diga** (pregunta 1). El escéptico no usó ese camino. Los bloqueos del escéptico dicen `EGRESS_BLOCKED`.

| Host | Qué se quería verificar | Quién lo encontró |
|---|---|---|
| `rive.app`, `help.rive.app`, `playground.rive.app` | documentación de Rive (imágenes raster con mallas, tamaños, licencia, precio) | investigador |
| `airbnb.io`, `lottiefiles.com`, `lottie.github.io`, `dotlottie.io` | documentación de Lottie y dotLottie | investigador |
| `m3.material.io`, `material.io` | guías de Material 3 (hojas, texto, movimiento) | investigador |
| `capacitorjs.com` | documentación de Capacitor; guía de iOS y consejos de envío a la App Store | investigador y escéptico |
| `ionic.io`, `reactnative.dev`, `react.dev`, `docs.flutter.dev`, `flutter.dev`, `api.flutter.dev`, `docs.expo.dev`, `expo.dev` | documentación de React Native, Flutter y Expo | investigador |
| `blog.jetbrains.com`, `www.jetbrains.com` | anuncio de Compose Multiplatform 1.8.0 estable en iOS (el escéptico vio «Stable» en la página de Kotlin, pero no el número ni la fecha) | investigador |
| `source.android.com`, `dontkillmyapp.com`, `developer.huawei.com` | alarmas y notificaciones con ahorro de batería agresivo | investigador |
| `www.prodhab.go.cr` | Ley 8968 y registro de bases de datos | investigador |
| `github.com` (403, HTML), `api.github.com` (403), `www.npmjs.com` (403), `spine.esotericsoftware.com` | leer repos y paquetes completos; animación 2D con capas | investigador |
| `support.google.com` | bloqueado para la herramienta de lectura de los dos (el investigador lo leyó por `curl`). Páginas: 13634885 (tipo de cuenta), 9876821 y 16597822 (servicios financieros), 13849271 (declaración de funciones financieras), 14993590 (anuncio del 17 jul 2024), 10788890 (requisitos de Play Console), 10787469 (Data safety), 14151465 (prueba cerrada). El texto exacto de «must» o «recomienda» para la cuenta de organización. Las que el investigador leyó y el escéptico no pudo reproducir: 9306917 (ubicaciones), 6334282 (estado de revisión), 9859372 (tamaño), 11926878 (requisitos de target) | investigador y escéptico |
| `play.google` (`/privacy-security-deception/financial-services/`) | la misma política de servicios financieros, con la definición y el texto sobre apps accesorias | escéptico |
| `itunes.apple.com` | la API de búsqueda de la App Store para listar planificadores de deudas y su vendedor (usó las fichas de `apps.apple.com`) | escéptico |
| `orangeoma.zendesk.com` | copia de la política de Play, para confirmar el texto sin tocar Google | escéptico |
| `groups.google.com` | correo de la actualización de política de julio de 2024 | escéptico |
| `bugfender.com` | resumen de cambios de política de Play 2024 | escéptico |
| `www.undebt.it` | si Undebt.it tiene app nativa y quién la opera | escéptico |
| `macrumors.com` | fecha de salida de iOS 27 (usó la página de lanzamientos de Apple) | escéptico |

**Total: 36 dominios distintos.** Son 28 del investigador, `support.google.com` (lo encontraron los dos; el investigador no lo puso en su tabla) y 7 solo del escéptico. `capacitorjs.com` lo encontraron los dos y cuenta una vez.

**Abrieron, pero sin contenido útil** (no cuentan en el total): las fichas de Google Play (`play.google.com/store/apps/details?id=…`) llegaron truncadas al escéptico; no pudo ver el nombre del desarrollador de ningún planificador de Play.

### Evaluación de fuentes
- **Apple Developer** (documentación, HIG, Guidelines, programas): primarias y vigentes (Guidelines del 8 jun 2026; HIG de Widgets y Live Activities del 16 dic 2025; HIG de Sheets del 24 mar 2026). Dicen qué exige Apple, no cómo lo aplican los revisores. Leídas con la herramienta que resume [V\*]. **Android Developers:** primarias, también [V\*]; Google tiene dos cifras de tamaño (200 y 500 MB); los criterios de Live Updates son guía de producto.
- **Play Console Help (`support.google.com`):** primaria, pero el investigador la leyó por `curl` y no se pudo reproducir [curl]; el escéptico solo tuvo resúmenes del buscador y terceros [R]. Pesa menos que Android Developers hasta que se lea con la herramienta normal.
- **Foros de Apple:** reportes de desarrolladores; uno trae respuesta de un ingeniero (64 notificaciones). Los hilos 703944 y 750018 traen el texto que escribe App Review al rechazar.
- **Fichas públicas de la App Store (`apps.apple.com`):** datos públicos de vendedor, categoría y última versión. No muestran apps rechazadas: sesgo del sobreviviente. La ficha da el mes sin año en varios casos.
- **READMEs, `npm`, `pub.dev`, fuentes de Flutter y docs de React Native en GitHub:** primarios de lo que dicen de sí mismos, pero de proveedores; las cifras de tamaño de LottieFiles y Rive son comerciales.
- **Búsquedas:** resúmenes automáticos usados como pista y marcados [R] o [NV]; uno (rechazos de apps de presupuesto) no lo respaldaron los hilos y se descartó. **Terceros sobre Play** (12 testers durante 14 días; anuncio de julio de 2024): [R]. **Repo:** primario para lo que existe.
- **Límites del escéptico:** toda su lectura web pasó por la herramienta que resume; la tabla de Dynamic Type salió de un resumen, no de la tabla entera; su lectura de 5.1.1(ix) y de «money management» no es legal; vino a refutar y puede haber dado menos espacio a lo que el informe acierta.

### Imágenes
Las 15 están en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`, JPG de 400 KB o menos (la mayor pesa 108 KB, medido al armar este informe). El investigador las miró una por una. El escéptico también: coinciden con sus leyendas y ninguna es de una app de finanzas (son de agenda, entregas, clima, deportes y viajes).

| ruta | qué muestra | URL | fecha |
|---|---|---|---|
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-widget-pantalla-bloqueo.jpg` | Bloqueo de iPhone con widgets en línea, rectangular y circular | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-widget-apariencias.jpg` | Un widget a todo color, en vidrio claro y en tinte (montaje de 3 figuras oficiales) | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-widget-interactivo-reminders.jpg` | Widget grande de Recordatorios con círculos que se tocan | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-widget-rectangular-bloqueo.jpg` | Widget rectangular de acceso en el bloqueo | https://developer.apple.com/design/human-interface-guidelines/widgets | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-live-activity-bloqueo.jpg` | Live Activity en el bloqueo (ejemplo de entrega) | https://developer.apple.com/design/human-interface-guidelines/live-activities | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-live-activity-dynamic-island.jpg` | Live Activity compacta y expandida en la Dynamic Island | https://developer.apple.com/design/human-interface-guidelines/live-activities | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-hoja-detents.jpg` | Hoja de iPhone en tamaño medio y grande, con asa y con una «X» de cierre arriba a la izquierda (montaje de 2 figuras oficiales) | https://developer.apple.com/design/human-interface-guidelines/sheets | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-apple-widgetkit-timeline.jpg` | Diagrama de la línea de tiempo de un widget (`atEnd`, `never`) | https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-glance-widget.jpg` | Widget de ejemplo hecho con Jetpack Glance | https://developer.android.com/develop/ui/compose/glance | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-widget-interactivo.jpg` | Widget de Android con interruptores | https://developer.android.com/develop/ui/views/appwidgets/overview | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-progress-notificacion-bloqueo.jpg` | Notificación de progreso de Android 16 en el bloqueo (ejemplo de navegación) | https://developer.android.com/about/versions/16/features/progress-centric-notifications | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-permiso-notificaciones-flujo.jpg` | Flujo recomendado: bienvenida, pantalla «¡Recibí avisos!», diálogo del sistema (SVG de la página, dibujado con Chromium) | https://developer.android.com/develop/ui/views/notifications/notification-permission | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-atajos-app.jpg` | Atajos del ícono (mantener presionado) en un lanzador de Android | https://developer.android.com/develop/ui/views/launch/shortcuts | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-android-splash-secuencia.jpg` | 12 cuadros del lanzamiento en Android 12+: ícono animado, espera y salida | https://developer.android.com/develop/ui/views/launch/splash-screen | 7 oct 2026 |
| `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/f7-m3-hoja-inferior-estandar.jpg` | Hoja estándar de Material 3, colapsada y expandida (montaje de 2 figuras) | https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md | 7 oct 2026 |

### Cómo llegué aquí
**Investigador (original).** Supuse que Wilmer necesita saber **qué cambia en el diseño** y **qué le puede frenar la publicación**, no un manual de cada API; por eso pesé más lo que refuerza o roza decisiones ya tomadas (hojas, letra grande, tarrito, 5 MB) y lo que toca el negocio (quién publica). Dudé de cuatro cosas: (1) si Apple o Google consideran «gestión de dinero» a un planificador de deudas local: los textos son claros, la práctica no la pude ver; (2) qué cambió en iOS 27 y Android 17 [el escéptico lo cerró]; (3) las cifras de LottieFiles y Rive son de proveedores y no las verifiqué; (4) Siri, fabricantes de Android y lo costarricense (Ley 8968, inscripción en Apple) quedaron en [NV]. Mis sesgos: me fío más de documentación en inglés, tiendo a lo barato y medible, y pesé menos cómo vive un iPhone de gama baja o un Android sin servicios de Google. Corregí dos errores míos al revisar: dije que el manifiesto web tenía `shortcuts` (no lo tiene) y que Apple prohíbe volver a una hoja anterior (lo permite «si hace falta»). Pasé del tope de «unas 40 fuentes» (unas 65 páginas distintas, casi todas subpáginas de la documentación de Apple y de Android). Salió más largo de lo pedido.

**Escéptico.** Supuso que lo que una página dice se comprueba abriendo esa página, que las fichas públicas de la App Store muestran el vendedor tal como está inscrito, y que la herramienta de lectura da el texto fiel de las citas cortas. Pesó más lo que pudo abrir en la fuente de Apple y de Android y las fichas de la tienda; pesó menos los resúmenes del buscador. Dudó de: el «must» de Google (lo más importante y quedó solo en resúmenes), el tamaño de la muestra de la App Store (cinco personas) y el sesgo del sobreviviente, las cifras de Dynamic Type (de un resumen) y su propia lectura de 5.1.1(ix), que no es legal. Sesgo posible: vino a refutar, y las fichas que encontró son de apps con vendedor persona, lo que empuja hacia «se puede».

**Armado del informe final.**
- **Supuse** que las correcciones del escéptico son ciertas donde no pude comprobarlas yo. Lo que sí comprobé en el repo: 24 `.py` en `pruebas/` (23 con Playwright), 38 en `pruebas/v751/` (todos con Playwright), 0 apariciones de `shortcuts` en el manifiesto, y que las 15 imágenes existen y pesan menos de 400 KB. No abrí páginas de las tiendas: todo lo demás es lo que dicen el investigador y el escéptico.
- **Pesé más** la regla de no borrar nada en silencio: cada cambio tiene su «[corregido: …]» en el lugar. Y la regla de las marcas: toda lectura web pasó a [V\*], salvo Play Console por `curl`, que lleva su marca propia.
- **Dudas:** (1) bajé a [V\*] todas las lecturas web del investigador sin poder comprobar que todas pasaron por la herramienta que resume; (2) si el escéptico y yo contamos igual los «hallazgos» (conté los 16 de su tabla); (3) la glosa en español de las citas de Apple es mía.
- **Sesgos posibles:** me incliné a conservar el texto del investigador cuando el escéptico no lo tocó (secciones 3, 4 y 7); eso deja sin revisión lo que ninguno de los dos miró.
- **Skills:** revisé la lista. No cargué ninguno: los de página, documento, gráfico y artefacto no aplican a editar una nota Markdown del repo. `deep-research` ya lo usó el investigador para el método. No pasó por `revisor-entrega`: eso viene al final del workflow.

---

## Preguntas para Wilmer

1. **¿Vale leer `support.google.com` por `curl`, por el proxy? ¿Habilitás los dominios bloqueados?** Recomiendo habilitar `support.google.com` y `play.google` (Network access → Allowed domains) y repetir la lectura con la herramienta normal. Por qué: lo que más pesa de Google (cuenta de organización: «recomienda» o «exige») quedó entre una lectura por `curl` que no se reproduce y resúmenes de terceros. Son 36 dominios en total; los de Google y `www.prodhab.go.cr` (Ley 8968) son los que pueden frenar la publicación. Los de documentación de tecnologías pesan menos mientras la tecnología no esté decidida.
2. **¿Cuándo hablás con el abogado?** Recomiendo antes de abrir cualquier cuenta de desarrollador y antes de cobrar, con los ocho puntos de «Quién puede publicar». Por qué: de eso depende si publicás como persona o como sociedad, y eso toca el nombre en la ficha y la cuenta de Google. Este informe no da consejo legal.
3. **¿Tenés una Mac, y has usado Xcode o Android Studio?** Recomiendo contestar antes de comparar costos. Por qué: la tabla de tecnologías no tiene horas, y la Mac y el mantenimiento anual pesan más para una persona sola que el lenguaje. No decido la tecnología.
4. **¿Primero iPhone, primero Android o los dos?** Recomiendo preguntar en la beta qué teléfono usa cada quien antes de decidir. Por qué: la proporción de iPhone varía entre ~8 % y ~42 % según la fuente, y los widgets y los avisos rinden distinto en cada sistema. Existe la opción mixta (nativo en uno, PWA en el otro), sin evaluar.
5. **¿La PWA sigue viva mientras sale la app nativa?** Recomiendo que sí durante la beta, con el respaldo cifrado como puente. Por qué: el `localStorage` no pasa solo a la app nativa, y el formato del paquete tiene que ser idéntico para que una pareja con un iPhone y un Android comparta el plan.
6. **¿Aprobás el «no» a la Live Activity el día de pago?** Recomiendo sí, por ahora. Por qué: Android lo llama «inapropiado», y en iPhone la guía pide actividades de hasta 8 horas con principio y fin. Se reabre si aparece evidencia.
7. **¿Pedimos el permiso de avisos al poner el día de pago y no en la bienvenida?** Recomiendo sí, con una pregunta propia («¿Querés que te avise ese día?») antes del diálogo del sistema. Por qué: Apple y Android recomiendan pedirlo en contexto. En iPhone existe la vía «provisional», que no pregunta.
8. **¿Un botón «Ya pagué» en la notificación?** Recomiendo probarlo primero con las cinco personas de la beta, y que anote el pago del plan con Deshacer. Por qué: un toque puede registrar un pago falso, y el botón tiene que decir cuál monto anota (el del plan, no el mínimo).
9. **¿Las hojas nativas llevan una «X» además de arrastrar?** Recomiendo sí. Por qué: la guía de Apple (24 mar 2026) y su imagen oficial la muestran, y arrastrar para cerrar sigue valiendo.
10. **¿«Volver a la hoja de origen» (v7.29) se queda en nativo?** Recomiendo mantenerlo como excepción, armado cerrando la segunda hoja y reabriendo la primera, y probarlo con las cinco personas. Por qué: la guía lo permite «si hace falta», pero avisa que puede desorientar.
11. **¿El tarrito va en un widget?** Recomiendo que no por ahora. Por qué: es personaje de marca y no el centro, el bloqueo es público y su ánimo delataría el estado de la deuda, y en un widget no se mueve.
12. **¿La app nativa usa la fuente del sistema?** Recomiendo probar las dos con la letra más grande de iPhone (AX5) y con 200 % en Android, y decidir con eso. Por qué: los estilos del sistema escalan solos, y una fuente propia tiene que comportarse igual.
