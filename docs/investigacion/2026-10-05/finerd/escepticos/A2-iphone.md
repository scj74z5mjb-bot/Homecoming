# Escéptico · A2 iPhone

5 oct 2026. Revisé `A2-iphone.md` sin cambiarlo. Abrí yo mismo lo que respondió: App Store de finerd (copia local), finerd.ai/data-and-ai (copia), blog de WebKit (copias en `scratchpad/a2/`, releídas por palabra), guías de revisión, precio del programa, documentación JSON de FinanceKit, App Intents y UIPasteControl, Banco Popular, los tres hilos del foro de Apple (con WebFetch: con curl hoy dan «Security Verification»), el PR de Trips en GitHub (con WebFetch sí abrió), el README de `smsledger` (raw), `servidor/boveda.mjs`, BITACORA y la copia v7.55.

**No comprobado en iPhone:** nada de esta revisión. Lo que decide el camino recomendado (§7, pasos 1 y 2) solo se cierra en el iPhone de Wilmer.

## Veredicto en corto

El informe es honesto en lo grueso: marca bien casi todo lo de Atajos como [R] o [NV] y no promete cero toques. Pero tiene **cuatro errores que importan**:

1. **«finerd no lee nada solo» es falso dicho así.** finerd sincroniza bancos por Plaid, Flinks, Salt Edge, Monobank y PrivatBank (A1 [V]). Lo correcto: en iPhone no lee avisos ni SMS por su cuenta; los bancos sí los conecta, fuera de Costa Rica.
2. **El camino recomendado se apoya en una sola fuente secundaria que no probó nada.** «Abrir app lista las web apps desde iOS 16.4» sale solo del PR #294 de ErikHardin/Trips (6 set 2026). Lo abrí: lo afirma, pero la línea «On device: … confirm the tap lands in the standalone app» es una **tarea pendiente**, no una prueba hecha. Ningún otro resultado del buscador lo confirma; uno dice que iOS 16.4 solo dejó cambiar el ícono de «Abrir app». Hay que bajarlo de [R] a «una sola fuente, sin prueba».
3. **«Muestras ya en docs/investigacion/2026-09-28/» del SMS de BAC: no existen.** Ahí solo hay un resumen del Centro de Ayuda de BAC, marcado [plausible] porque estaba bloqueado. El remitente 7070-1222 es [R], no [V].
4. **Banco Popular: débito es solo Visa.** La página dice «Crédito Visa y Mastercard» y «Débito Visa». El informe dice «crédito y débito Visa y Mastercard» con [V].

## Tabla

| Afirmación del informe | Veredicto | Evidencia |
|---|---|---|
| §0.1 «finerd no lee nada solo» | **Refutada** (como frase general) | A1 [V]: Plaid (EE. UU.), Flinks, Salt Edge (UE y RU), Monobank, PrivatBank; correo para recibos y facturas. Vale solo para avisos y SMS en iPhone. |
| §0.1 «Antes de iOS 27 lo mandaba por correo» | **Refutada a medias** | Nota 1.24.0 (26 set 2026): «On iOS 27, payments… are now sent directly to finerd instead of going through email». Entre la 1.23.0 y la 1.24.0 iOS 27 **también** iba por correo. Que en iOS 26 siga por correo es [I], no lo dice la nota. |
| §1 Versiones: 1.14.0 (28 jul), 1.23.0 (17 set), 1.24.0 (26 set) | **Confirmada** | Leí el HTML: cada nota va dentro del `<li>` antes de su `<span>` de versión y su `<time>`. Fechas exactas. |
| finerd exige iOS | **Faltó** | App Store: «Requires iOS 26.0 or later» [V]. |
| Cuesta en finerd | **Faltó** | Nota 1.22.0: el seguimiento de Apple Pay es de **Pro** («Pro adds … Apple Pay tracking») [V]. |
| §0.2 texto crudo del aviso o SMS a OpenAI | **Confirmada** | data-and-ai: «Raw bank email / SMS — the message, exactly as received»; la página es la lista de lo que manda por la API de OpenAI (y espejo en Langfuse, EE. UU., que el informe no nombra). |
| §1 web app «not part of Safari» (WebKit 10218) | **Confirmada**, con matiz | La frase existe, pero habla del contador de 7 días de ITP (2020), no del almacenamiento. Lo de almacenamiento separado sigue siendo [I fuerte], como dice. |
| §1 instalar varias veces «para varias cuentas» (13878) | **Confirmada** | «support multiple accounts, separate work vs personal usage». |
| §1 iOS 26: todo sitio agregado abre como web app (17333) | **Confirmada** | Cita exacta. |
| §1 «Abrir URL» manda al navegador [R] (Glide, PR de Trips) | **Confirmada a medias** | El PR habla de **widgets** («iOS hands any https:// URL a widget gives it to the default browser»), no de «Abrir URL» de Atajos. La verificación del 2026-09-28 llegó a lo mismo, también con [R]. |
| §1 y §3 disparador «Notificación» en iOS 27 | **Confirmada como [R]** | Buscador: guía de Apple «Event triggers», MacStories, Beard.fm, TWiT; filtro por título y mensaje roto en beta 1. Más la nota 1.23.0 de finerd [V]. Bien marcada. |
| iOS 27 salió el 14 set 2026 [R] | **Confirmada como [R]** | AppleInsider y 9to5Mac en el buscador (bloqueados). |
| §1 iPhone 17 Pro Max; iOS no anotado | **Confirmada** | BITACORA línea 538 y 1685; grep sin versión de iOS. |
| §2 «Transacción» desde iOS 17 [R] | **Confirmada** (mejor fuente) | El hilo 767596 enlaza la guía de Apple «…/7.0/ios/17.0» del disparador. Sube a casi [V]: es una URL de Apple citada en un foro de Apple. |
| §2 foro 765516: «Hit timeout…», oct 2024–feb 2026, pagos rechazados, Mastercard, sin respuesta de Apple | **Confirmada** | WebFetch del hilo: error textual, primer y último mensaje, rechazados sí, un usuario con 2 Visa bien y la Mastercard siempre mal, sin ingeniero. Lo de «horas después»: el hilo habla de demora, **no pude verificar «horas»**. |
| §2 foro 758053: dejó de andar en iOS 18 (jun 2024–feb 2025) | **Confirmada** | Título «Shortcuts \| Transaction Automation \| IOS 18». Ojo: empezó en junio con la beta. |
| §2 foro 767596: la automatización no aparece (iPhone 13, 17.6.1), Apple mandó al foro de usuarios | **Confirmada** | DTS remitió a Apple Support Community. |
| §2 Banco Popular: «crédito y débito Visa y Mastercard» [V] | **Refutada** | Página del Popular: «Tarjetahabientes de Crédito Visa y Mastercard · Tarjetahabientes de Débito Visa». |
| §2 BAC, BCR, Promerica, Scotiabank desde nov 2021 [R] | **Confirmada como [R]** | Coincide con la verificación del 2026-09-29 (Wikipedia: 2 nov 2021). |
| §2 FinanceKit: «solo Apple Card, Apple Cash y pedidos», cuenta de organización | **Refutada a medias** | La doc dice cuenta de organización y permiso especial [V]. Pero «solo» no lo dice; y el informe del 2026-09-29 (B15, confirmado) dice que en Reino Unido (iOS 18.4+) también trae bancos británicos por banca abierta. Para Costa Rica no cambia: no aplica. |
| §3 «Mensaje» corre callado en iOS 26+ e iOS 27 borra los valores de los «Si» importados | **Confirmada** (fuente de tercero) | README de `smsledger` líneas 32–38, textual. Ojo: su cola en iCloud alimenta un **servidor** (`POST /ingest`), no el portapapeles. |
| §3 «Sirve para el SMS de BAC (7070-1222, muestras ya en 2026-09-28)» | **Refutada** | En 2026-09-28 solo hay: «BAC avisa por SMS desde 7070-1222… [plausible]: resumen… bloqueado». Cero muestras. |
| §3 «BAC dice ofrecerlo» [R] | **No pude verificar** | ayuda.baccredomatic.com bloqueado. |
| §4 manifiesto sin `share_target`; la app no lee el portapapeles | **Confirmada** | Manifiesto v7.55 leído. En `index.html` hay un solo `navigator.clipboard`, y es `writeText` (copiar el código de 6j), no lectura. |
| §4(c) globito con una sola opción «Pegar», se cancela si se toca otra cosa [V 10855] | **Confirmada para 2020** | Cita exacta, pero el artículo es de Safari 13.1 (2020). Safari 27 cambió el pedido («request paste access asynchronously», 18325 [V]). Que la persona vea lo mismo hoy: [NV], no comprobado en iPhone. |
| §4(c) «El aviso del sistema de iOS 16+ es para apps que leen por código» | **Refutada a medias** | UIPasteControl dice que en iOS 16 «programmatic pasting raises a user alert that prompts the user for approval» (un **permiso** que pregunta), no el aviso «X pegó desde Y» de iOS 14. El informe mezcla los dos. |
| §4(c) «Abrir app» lista web apps desde iOS 16.4 [R] | **Débil: una sola fuente sin prueba** | PR #294 de Trips (6 set 2026), abierto por mí: lo afirma; la prueba en el teléfono es una tarea pendiente del PR. El buscador no trae otra fuente. |
| §4(c) «dos toques» | **Refutada a medias** | El esquema dice «Revisás y listo». Si Homecoming muestra lo pegado y pide confirmar (lo que pidió la verificación del 2026-09-28), son **tres**: botón, globito, confirmar. |
| §4(d) bóveda: `v/<id>` con SHA-256, `p/<id>` 10 min y se lee una vez, solo `ct` e `iv` | **Confirmada** | `boveda.mjs` líneas 2, 6, 30, 47–51. |
| §4(g) finerd 1.24.0 usa App Intents, «casi seguro» [I] | **Exagerada** | La nota solo dice «sent directly to finerd». Puede ser un App Intent o un «Obtener contenido de URL» a su servidor: finerd ya manda todo a su servidor y a OpenAI. Debe decir «posible», no «casi seguro». |
| §5 US$99 al año | **Confirmada** | «99 USD per membership year». |
| §5 Guía 4.2 «beyond a repackaged website» (8 jun 2026) | **Confirmada** | Cita exacta; «Last Updated: June 8, 2026». |
| §5 Guía 5.1.1 (ix): las tiene que publicar una empresa | **Confirmada, con matiz de palabra** | Dice «should be submitted by a legal entity that provides the services». Es «debería», y «la entidad que presta el servicio». Bien que mande al abogado. |
| §5 App Clip | **Confirmada** | 2.5.16 (a), cita exacta. |
| §5 UIPasteControl pega sin el aviso | **Confirmada** | «Use this class to paste without a user prompt». |
| §0.6 SINPE no pasa por Apple Pay | **Confirmada como [I]** | Bien marcada. |

## Lo que faltó

- **SINPE ya tiene aviso obligatorio.** La verificación del 2026-09-28 confirmó (Teletica, 2021) que el banco debe avisar cada SINPE Móvil en menos de un minuto **por SMS o correo**. El informe dice «hace falta que el banco mande el aviso» como si fuera incierto.
- **Banco Popular avisa SINPE por correo** [V, 2026-09-29, B17], no por la app. Para el Popular el disparador «Notificación» de la app del banco quizá no sirva; serviría con la app de correo, y eso está [NV].
- **Choque con lo ya decidido:** la síntesis del 2026-09-29 dijo del Atajo con PWA: «no es para este público», y la verificación lo mandó a «fase 3 o nunca». El informe recomienda «portapapeles con cola» para después sin nombrar esa conclusión ni decir por qué cambia.
- **Pegar en un campo de texto** (mantener el dedo → «Pegar» del sistema) sin `readText()`: lo propuso la verificación del 2026-09-28 (punto 3) y evita el cambio de Safari 27. No se compara.
- Qué exige finerd (iOS 26.0) y que el seguimiento de Apple Pay es de Pro.
- Langfuse (EE. UU.) también recibe lo que va a OpenAI.
- Si «Abrir app» funciona con el teléfono bloqueado o desde una automatización que corre callada: [NV], no comprobado en iPhone.
- El informe no pasó por `revisor-entrega` (lo dice; regla 12).

## Correcciones concretas

1. §0.1: cambiar «**finerd no lee nada solo.** Usa dos disparadores…» por «**En iPhone, finerd no lee avisos ni SMS por su cuenta** (los bancos sí los conecta por Plaid o Salt Edge, fuera de Costa Rica). Para Apple Pay y avisos usa dos disparadores…».
2. §0.1: cambiar «Antes de iOS 27 lo mandaba **por correo**.» por «Hasta la 1.24.0 (26 set 2026) lo mandaba **por correo**, también en iOS 27; en iOS 26 probablemente sigue así [I]. Es función de Pro y la app pide iOS 26.0 o más [V].».
3. §0.4 y §4(c): cambiar «(que lista las web apps instaladas desde iOS 16.4 [R])» por «(que, según **una sola fuente** —un PR de GitHub de set 2026 cuya prueba en teléfono está pendiente—, lista las web apps instaladas desde iOS 16.4 [R, sin prueba])».
4. §0.4: cambiar «**dos toques**, no cero» por «**dos o tres toques** (botón, globito y, si la app pide confirmar, «Está bien»), no cero».
5. §2: cambiar «Banco Popular: sí, crédito y débito Visa y Mastercard» por «Banco Popular: crédito Visa y Mastercard, débito solo Visa».
6. §2: cambiar «solo Apple Card, Apple Cash y pedidos» por «Apple Card, Apple Cash y pedidos en EE. UU.; en Reino Unido también bancos por banca abierta (2026-09-29, B15)».
7. §3: cambiar «Sirve para el SMS de BAC (7070-1222, muestras ya en `docs/investigacion/2026-09-28/`)» por «Serviría para el SMS de BAC (remitente 7070-1222 según un resumen de su ayuda, [R]; **no tenemos muestras**)». En §6, fila SMS: «[V tercero]» por «[R]» para lo de BAC.
8. §3, Notificación: agregar «El banco **debe** avisar cada SINPE en menos de un minuto por SMS o correo (2026-09-28, prensa citando al BCCR). El Popular lo hace por correo [V]: ahí el disparador sería de la app de correo [NV].».
9. §4(c): cambiar «El aviso del sistema de iOS 16+ es para apps que leen el portapapeles por código» por «Desde iOS 16 las apps que pegan por código piden **permiso** con una alerta [V UIPasteControl]».
10. §4(c): cambiar «[V webkit.org/blog/10855]» por «[V webkit.org/blog/10855, de 2020; si sigue igual en Safari 27: NV]».
11. §4(g): cambiar «Es casi seguro lo que hace finerd desde la 1.24.0» por «Es una posibilidad; también puede ser un envío directo a su servidor. La nota solo dice "sent directly to finerd"».
12. §6 «Mi lectura»: agregar «Esto contradice lo concluido el 2026-09-29 ("no es para este público"); si se retoma, decir qué cambió.».

## Fuentes evaluadas

1. **App Store de finerd** (Apple, texto de finerd). Primaria sobre lo que finerd dice; sesgo de vendedor. Abierta (copia local `finerd-src/appstore.html`).
2. **finerd.ai/data-and-ai** (finerd). Primaria; le conviene verse transparente. Abierta (copia).
3. **Foros de desarrolladores de Apple 765516, 758053, 767596** (usuarios; Apple modera). Primaria de reportes, no de Apple. Abiertos con WebFetch (resumen de un modelo chico sobre la página completa; curl dio verificación de seguridad).
4. **Blog de WebKit 10218, 10855, 13878, 14403, 17333, 18325** (equipo WebKit de Apple). Primaria; muestra lo bueno. Abiertas (copias locales).
5. **Guías de revisión de la App Store** (Apple, 8 jun 2026). Primaria. Abierta (copia).
6. **Programa de desarrolladores** (Apple). Primaria. Abierta (copia).
7. **Documentación JSON de FinanceKit, App Intents, UIPasteControl** (Apple). Primaria. Abierta (copias).
8. **Banco Popular, Billetera Digital** (el banco). Primaria. Abierta (copia).
9. **PR #294 de ErikHardin/Trips** (desarrollador individual, GitHub, 6 set 2026). Secundaria, sin prueba hecha. Abierta con WebFetch.
10. **README de archesterr/smsledger** (proyecto personal). Secundaria técnica. Abierta (raw).
11. **Buscador: AppleInsider, 9to5Mac (iOS 27), Beard.fm, MacStories, TWiT, guía Apple «Event triggers»**. Solo resumen [R].
12. **Repo de Homecoming**: `servidor/boveda.mjs`, BITACORA, `docs/investigacion/2026-09-28/` (1-captura-y-ocr, verificacion/1-captura), `2026-09-29/` (comprobantes-B, -verificacion, -SINTESIS), A1, copia v7.55. Primaria interna. Abiertos.

## Hosts bloqueados

support.apple.com · discussions.apple.com · ayuda.baccredomatic.com · appleinsider.com · 9to5mac.com · macstories.net · wiki.beard.fm · twit.tv (no los pedí: el encargo ya los da por bloqueados; usé solo el buscador). developer.apple.com/forums con curl devolvió «Security Verification»; con WebFetch respondió. github.com respondió con WebFetch.

## Lo que no sé

- Si «Abrir app» abre la web app instalada en iOS 26/27. No comprobado en iPhone.
- Si Wallet trae monto y comercio con tarjetas ticas. No comprobado en iPhone.
- Qué ve hoy la persona al pegar con `readText()` en Safari 27.
- Cómo entrega finerd el dato desde la 1.24.0.
- Si el resumen de WebFetch de los foros omitió matices (no vi la página cruda).

## Cómo llegué aquí

- **Supuestos:** que las copias locales de WebKit, guías y App Store son fieles a la fuente (las bajó otro agente hoy; las releí por palabra, no las volví a pedir salvo foros, PR y README).
- **Qué pesé más:** lo que decide algo para Wilmer: si el camino recomendado se sostiene («Abrir app»), qué bancos y tarjetas sirven, y qué cuesta finerd. Ahí encontré los errores.
- **Dudas:** los foros los leí por WebFetch, que resume con otro modelo; el PR también (y ese modelo leyó mal «confirm the tap» como prueba hecha; lo corregí leyendo la frase). 
- **Sesgos:** buscaba refutar, así que pude ser duro con matices de palabra (5.1.1, «horas»). Los marqué como matiz, no como refutación.
