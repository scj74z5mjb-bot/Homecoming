# A2 · Atajos en la guía oficial de Apple: qué se sostiene

Solo investigación: no toca la app ni cambia los informes. Revisa lo que `A2-iphone.md`, `A-pagos-solos.md`, `escepticos/A2-iphone.md` y `capturas-wilmer/A-mecanismo.md` decían de Atajos en [R] o [NV], ahora que support.apple.com responde. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

**No comprobado en iPhone.** Esto es lo que dice la guía de Apple, no lo que muestra la pantalla. La guía puede ir atrasada respecto del teléfono.

Lectura hecha con el reloj del contenedor en 6 oct 2026, 04:00 UTC (fecha: 6 oct UTC, reloj del contenedor; noche del 5 en Costa Rica).

---

## En corto

1. **«Abrir app» con una web app instalada: la guía no lo dice.** Leí la guía de Atajos entera (95 páginas en inglés para iOS 27 y 101 en español para iOS 26) y la página «Abrir como app web» de la guía del iPhone. «Open App» aparece **una sola vez**, en una lista de acciones que abren otra app. «Web app» o «app web» no aparece en ninguna página de Atajos. Queda **[NV]**: lo cierra el paso 2 de la prueba de Wilmer. La única fuente que lo afirma (PR #294 de GitHub) no se pudo releer: github.com dio 403.
2. **«Abrir direcciones URL» abre Safari: ahora [V].** La guía: «Open URLs takes any links passed as input and opens them in Safari». De web apps no dice nada.
3. **«Notificación» existe y es de iOS 27: [V].** Se elige la app y se filtra por mensaje, subtítulo o título. La guía de iOS 26 no lo trae. **Pero la guía no lo pone en la lista de automatizaciones que corren sin preguntar.** Puede que pida un toque por aviso [I]. Eso debilita el camino «aviso del banco».
4. **«Transacción»: desde iOS 17 [V], y puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía].** Lo único que la guía dice de sus opciones: elegir una tarjeta, «cuando se usa sin contacto». **No dice que entregue comercio ni monto.** Eso sigue [R].
5. **«Mensaje» (SMS):** remitente y «El mensaje contiene»; puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía]. **«Correo»:** remitente, asunto, cuenta y destinatario; no filtra por el cuerpo [V].
6. **«Copiar al portapapeles»** tiene «Local Only» (no pasa a otros aparatos por Handoff) y «Expire At» (se borra solo) [V]. El riesgo del Portapapeles universal tiene arreglo dentro del atajo.
7. **iOS 27 cambió dónde se arma la automatización:** dentro de un atajo (Editar → Automatización), y el interruptor para no preguntar está en Privacidad («Allow Running When Locked») [V]. Los pasos de prueba que dicen «Automatización → +» pueden no calzar en iOS 27.
8. **Los hilos 765516, 758053, 767596, 705889 y 733604 son del foro de desarrolladores** (developer.apple.com/forums), no de discussions.apple.com. Los dos foros mandan a «Security Verification»: bloqueados, no los rodeé. Quedan como los leyó el escéptico el 5 oct.
9. **Extra:** la lista oficial de bancos con Apple Pay en Costa Rica ya se lee [V] (13 entidades; ver fila 29).

**Qué cambia para Wilmer:** poco en el veredicto. El camino «portapapeles + Abrir app» sigue colgado de su prueba en el iPhone. El de «aviso del banco» queda más flojo (posible toque extra por aviso). El de «Transacción» queda igual de incierto en lo que importa: si trae monto.

---

## Qué leí y cómo

- `curl` con User-Agent de Safari de escritorio. El contenido de cada página **viene en el HTML del servidor**: no hace falta JavaScript. El índice también (atributos `data-tocid`).
- **Versiones.** support.apple.com/guide/shortcuts/…/ios sin versión entrega la 10.0 (iOS 27) en inglés; comprobé que es idéntica a la URL explícita `…/10.0/ios/27`. En español de América Latina (`es-lamr`), sin versión entrega la 9.0 (iOS 26). Las URLs en español `…/10.0/ios/27` (es-lamr, es-es, es-mx, es-us) **siguen con el texto de iOS 26**: la traducción no está al día. Por eso el nombre en español de lo nuevo de iOS 27 no sale de la guía.
- Comparé inglés iOS 26 contra iOS 27 en «Event triggers», «Communication triggers», «Share actions», privacidad y automatizaciones; y «Transaction trigger» en 7.0/ios/17.0 y 6.0/ios/16.0.
- Busqué por palabra en las 196 páginas: Open App, Abrir app, web app, app web, sitio web, Home Screen, Safari, Clipboard, portapapeles, Notification, Message, Transaction, Wallet, Apple Pay, Run Immediately, Ask Before Running, privacy, lock, Email, Base64, hash, Get Contents of URL.
- Guía del iPhone: «Open as Web App» (inglés y español), Wallet (dos páginas), Apple Pay, copiar y pegar entre aparatos, Atajos.
- Artículo de Apple 109524 (bancos con Apple Pay), español e inglés.

---

## La tabla, afirmación por afirmación

Abreviaturas: **A2** = `A2-iphone.md` · **AP** = `A-pagos-solos.md` · **Esc** = `escepticos/A2-iphone.md` · **Mec** = `capturas-wilmer/A-mecanismo.md`. «Guía» = Guía de uso de Atajos. Las URLs `…/ios` son la versión de iOS 27 (inglés) o iOS 26 (es-lamr).

| # | Dónde | Lo que decía | Marca | Lo que dice la fuente | Marca nueva |
|---|---|---|---|---|---|
| 1 | A2 §0.4, §4(c), §6; AP §0.6, §2; Esc | «Abrir app» lista las web apps instaladas desde iOS 16.4 | [R], una sola fuente sin prueba | Única mención en toda la guía: «Share actions that launch content in another app include Open URLs, Open App, Open In» (https://support.apple.com/guide/shortcuts/share-actions-apdaf74d75a5/ios). Ninguna página de Atajos dice «web app» ni «app web». La guía del iPhone sobre web apps: «the website opens just like an app. You can receive notifications from the web app and quit the web app like you would any app» (https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/ios); no nombra Atajos. | **La guía no lo dice. [NV]** hasta la prueba de Wilmer |
| 2 | A2 §0.3, §1, §4(a), §6; AP §0.5, §2; Esc | «Abrir URL» abre Safari (otro almacenamiento) | [R] / [I] | «Open URLs takes any links passed as input and opens them in Safari. Open URLs also supports URL schemes provided by other apps you’ve installed.» (inglés, iOS 26 y 27; https://support.apple.com/guide/shortcuts/share-actions-apdaf74d75a5/ios). La guía también acepta esquemas de URL de apps instaladas; el esquema `webapp://` sigue en [NV] en A (no documentado por Apple). No leí la versión en español de esta página: [NV]. | **[V] que abre en Safari.** Que no abra la web app instalada: [I fuerte] (la guía no habla de web apps). Paso 4 de A2 §7 lo cierra |
| 3 | A2 §1, §3; AP §0.1, §1; Esc | Existe el disparador «Notificación» desde iOS 27 | [R] (+ V nota de finerd y WWDC26) | «The Notification trigger has the following options: App: Specify the app a notification will be received from. Add Filter: Specify the Message, Subtitle, or Title to filter for a notification event» (https://support.apple.com/guide/shortcuts/event-triggers-apd932ff833f/10.0/ios/27). La misma página en `…/9.0/ios/26` no lo trae | **[V] iOS 27** |
| 4 | AP, Fuentes #2 | La numeración iOS 26/27 del disparador queda [R] | [R] | Igual que la fila 3 | **[V] iOS 27** |
| 5 | A2 §3 | Atajos → Automatización → «Notificación» → app → «Agregar filtro» por título, subtítulo o mensaje | [R] | Filtro: [V] (fila 3). Ruta en iOS 27: «Tap an existing shortcut or create a new shortcut. Tap Edit, then Automation. Choose a trigger» (https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios) | **[V] filtro; ruta distinta en iOS 27 [V]**; nombre en español [NV] (guía sin traducir) |
| 6 | A2 §3; AP §2 (tabla) | «Notificación» corre callada con «Ejecutar de inmediato»; permiso aparte [NV] | [R] / [NV] | «The following automations can be run automatically:» y una lista de 20: Time of Day, Alarm, Sleep, Arrive, Leave, CarPlay, Email, Message, Transaction, Wi-Fi, Bluetooth, Apple Watch Workout, NFC, App, Airplane Mode, Do Not Disturb, Low Power Mode, Battery Level, Charger, Sound Recognition. **Notification no está** (misma URL que fila 5) | **[V] que la guía no la lista; [NV] si corre sin preguntar.** [I]: o pide un toque por aviso, o la lista está vieja (dice «Do Not Disturb», nombre anterior a «Focus») |
| 7 | A2 §3 | Le pasa al atajo partes del aviso como entrada | [R getfinny] | La guía no describe qué entrega ningún disparador. «Shortcut Input» solo dice «applicable for shortcuts that are set to run in another app» (https://support.apple.com/guide/shortcuts/variable-types-apdd2b316022/ios) | **La guía no lo dice. Sigue [R]** |
| 8 | A2 §3 | Filtro roto en la beta 1 de iOS 27 | [R] | La guía no habla de betas | Sigue [R] |
| 9 | A2 §3 | ¿«Notificación» sirve con Mensajes o Mail? | [NV] | «App: Specify the app…», sin excepciones ni lista | **La guía no lo dice. [NV].** Para SMS y correo hay disparadores propios (filas 16 y 18) |
| 10 | A2 §2; AP §0.1; Esc | «Transacción» desde iOS 17; un hilo dice 17.4 | [R] (Esc: casi [V]) | La página «Transaction triggers» existe en `…/7.0/ios/17.0` (https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/7.0/ios/17.0). En `…/6.0/ios/16.0` esa página manda a la portada, mientras «Communication triggers» sí existe en 6.0/ios/16.0 | **[V] desde la guía de iOS 17.** 17.0 o 17.4: la guía no separa versiones menores [NV] |
| 11 | A2 §2; AP §0.3; Mec §0.2, §4 | Entrega tarjeta, comercio y monto; «Recibir transacción como entrada»; filtros por tarjeta, categoría y comercio | [R] (+ dibujo de finerd) | «Use a transaction trigger to run an automation based on your wallet transactions.» Única opción: «When I tap: Select a card to trigger an automation whenever it's tapped» (https://support.apple.com/guide/shortcuts/transaction-trigger-apd65c67538a/ios). Español: «Cuando use sin contacto: selecciona una tarjeta…» (https://support.apple.com/es-lamr/guide/shortcuts/apd65c67538a/ios). Igual en iOS 17, 26 y 27 | **Filtro por tarjeta [V]. Comercio, monto, entrada y filtros por categoría o comercio: la guía no lo dice. Siguen [R]** |
| 12 | A2 §2; AP §0.3 | Solo ve pagos con Apple Pay en ese iPhone | [I fuerte] | «whenever it's tapped» / «cuando se usa sin contacto» (fila 11) | **[V] pagos tocando con una tarjeta de Wallet.** Apple Pay en línea o dentro de apps: la guía no lo dice [NV]; [I] la redacción apunta solo a sin contacto |
| 13 | A2 §2; Mec §4 | Corre sin preguntar: «Ejecutar de inmediato» | [R] | «Transaction» está en la lista de iOS 26 y de iOS 27 (fila 6). Interruptor en iOS 26: «Turn off Ask Before Running, then tap Don't Ask»; en español, «Desactiva Preguntar antes de ejecutar y luego toca No preguntar» (https://support.apple.com/es-lamr/guide/shortcuts/apd602971e63/ios). En iOS 27: «Tap Privacy then enable Allow Running When Locked. The automation will not notify you when it's triggered» (fila 5). Y: «You also may need to set individual actions to run automatically» | **[V] que puede.** El nombre «Ejecutar de inmediato» no está en la guía [NV qué dice la pantalla] |
| 14 | A2 §2 (clave CR) | El monto y el comercio los manda el banco a Wallet | [I] | Guía del iPhone: «On a supported card, scroll down to see recent activity» (https://support.apple.com/guide/iphone/manage-passes-cards-and-keys-iphbea35dbc4/ios) | **[V] que la actividad en Wallet depende de la tarjeta.** Que el disparador dependa de eso: sigue [I] |
| 15 | A2 §2 | Con Apple Watch | [NV] | La guía no lo dice | [NV] |
| 16 | A2 §3; AP §2 (tabla) | «Mensaje»: remitente y frase; corre callado en iOS 26+; desde iOS 17 «todas las automatizaciones pueden correr de inmediato» | [V tercero] / [R] | «Sender: … Message Contains: …» (https://support.apple.com/guide/shortcuts/communication-triggers-apdd711f9dff/ios); español «Remitente» y «El mensaje contiene». «Message» está en la lista de iOS 26 y 27. La guía de iOS 26 en español agrega: «La automatización siguiente no puede ejecutarse automáticamente: Antes de ir al trabajo» | **[V] opciones y que corre sin preguntar. «Todas» es falso según la guía:** hay una lista cerrada |
| 17 | A2 §3 | iOS 27 borra los valores de los «Si» al importar un atajo | [V tercero] | La guía no lo menciona. Ofrece «preguntas de importación»: «If an import question is present for a field, your personal information is not shared—that field is cleared when the shortcut is shared» (https://support.apple.com/guide/shortcuts/add-import-questions-to-shared-shortcuts-apdf330fd3a0/ios) | Sigue [V tercero]. Nuevo [V]: la vía oficial para que la persona ponga su remitente al instalar |
| 18 | AP §4 | Disparador «Correo» con asunto y contenido; desde iOS 17 corre sin preguntar | [R] | «Sender», «Subject Contains», «Account», «Recipient» (fila 16, misma URL). «Email» está en la lista de las que corren sin preguntar (iOS 26 y 27) | **[V] filtros (sin el cuerpo) y que puede correr sin preguntar (hay que activarlo, y quizá también cada acción).** «Contenido» como filtro: no está. «Desde iOS 17»: sigue [R] |
| 19 | A2 §4(c) | El portapapeles viaja a la Mac por Portapapeles universal | [I] | «Choose the Local Only option to prevent sharing Clipboard contents to other services via Handoff. Enter a time in the Expire At field to have content erased from the Clipboard at a specific time» (https://support.apple.com/guide/shortcuts/about-actions-in-complicated-shortcuts-apd081d9d61f/ios). Portapapeles universal pide Handoff, la misma cuenta y «within 30 feet (10 meters)» (https://support.apple.com/guide/iphone/copy-and-paste-between-devices-iph220ea8dca/ios) | **[V] que puede pasar y que se evita con «Local Only»** |
| 20 | A2 §4(c) | Existe «Copiar al portapapeles» | (sin marca) | «Use the Copy to Clipboard action…» (fila 19). Español: «Copiar al portapapeles» y, en otra página, «Copiar en el portapapeles» | **[V]** |
| 21 | A2 §4(h) | «Mostrar notificación»: tocarla abre Atajos | [R/I] | «The Show Notification action creates a system notification» (https://support.apple.com/guide/shortcuts/use-the-show-notification-action-apd2175adcab/ios). Qué abre al tocarla: no lo dice | Existe [V]; qué abre: sigue [R/I] |
| 22 | A2 §4(d) | «Obtener contenido de URL» manda el dato a un servidor (buzón); Atajos tiene Base64 y hash | (sin marca) / [R] | «When the Get Contents of URL action is switched to POST, PUT, or PATCH, a new parameter called Request Body is added. Request Body allows you to send JSON, a Form, or a File» (https://support.apple.com/guide/shortcuts/request-your-first-api-apd58d46713f/ios). Base64 y hash: no aparecen | **[V] el envío.** Base64 y hash: siguen [R] |
| 23 | A2 §4(e) | «Enviar correo» puede salir sin mostrar la hoja | [R] | La guía no lo dice | Sigue [R] |
| 24 | Esc, «Lo que faltó» | «Abrir app» con el teléfono bloqueado o desde una automatización callada | [NV] | «When your device is locked and you run a shortcut that opens an app, Siri asks to unlock your device before continuing» (https://support.apple.com/guide/shortcuts/run-shortcuts-with-siri-apd07c25bb38/ios). iOS 27: «Allow Running When Locked» (fila 13) | **[V] con Siri pide desbloquear.** Con una automatización: la guía no lo dice [NV]; [I] casi seguro igual |
| 25 | A2, «Lo que no sé» | Si un atajo listo trae la automatización armada | [NV] | iOS 27: «You can add automations to shortcuts…»; «Automation shortcuts are specific to a device. The automation will be backed up to iCloud but will sync to other devices with the automation disabled» (https://support.apple.com/guide/shortcuts/intro-to-automation-shortcuts-apd690170742/ios). «Personal automation shortcuts are disabled by default during sync» (https://support.apple.com/guide/shortcuts/sync-shortcuts-apdb3a4240b0/ios) | **[V] en iOS 27 la automatización va dentro del atajo y por sincronización llega apagada.** Si viaja al compartir el atajo: la guía no lo dice [NV] |
| 26 | Mec §7 n.º 6 | Privacidad del atajo: Detalles o ⓘ → Privacidad (nombres de memoria) | [I] | «tap on a shortcut, then tap to open Details. Tap Privacy. Note: If you don't see the Privacy tab, the shortcut does not have access to your data.» Diálogo: «Allow Once, Always Allow, or Don't Allow» (https://support.apple.com/guide/shortcuts/adjust-privacy-settings-apd961a4fc65/ios) | **[V]** |
| 27 | Mec §7 n.º 3 | La lista de automatizaciones está en Atajos → Automatización | [I] | iOS 27: «In the Shortcuts app on your iPhone or iPad, tap Automation», con filtro «Turned On» / «Turned Off» (fila 5) | **[V]** |
| 28 | Mec §6, pregunta 1 | ¿El atajo de finerd usa «Transacción» o «Notificación»? | [NV] | La guía no puede decirlo | [NV] (captura de Wilmer) |
| 29 | A2 §2; AP §0.4 | Bancos ticos con Apple Pay; la lista de Apple (109524) estaba bloqueada | [R] | «Bancos participantes que aceptan Apple Pay en América Latina, Canadá y Estados Unidos», publicada el 20 jul 2026 (https://support.apple.com/es-lamr/109524). Costa Rica: Banco BCT S. A., Banco de Costa Rica, Banco Nacional de Costa Rica, Banco Popular, Banco Promerica de Costa Rica S. A., Coopecaja, Coopenae, Credomatic de Costa Rica, S. A., Davivienda, Gente mas gente, S.A., Impesa, Pay Tech Solutions, Scotiabank de Costa Rica S. A. La versión en inglés (27 jul 2026) trae los mismos 13 | **[V].** «Multimoney» y «DAVIbank» no salen con esos nombres; Impesa y Pay Tech Solutions no estaban en los informes |
| 30 | A2 §2; Esc; Mec §2 | Foros 765516 (vencimientos, rechazados), 758053 (iOS 18), 767596 (no aparece), 705889, 733604 | [V] (Esc, con WebFetch) | `developer.apple.com/forums/thread/<n>` → `verify-human` («Security Verification») para los cinco | **Bloqueado. Sin cambio de marca:** quedan como los leyó el escéptico el 5 oct |
| 31 | Ninguno (faltó) | Homecoming podría lanzar un atajo y recibir su resultado | — | `shortcuts://x-callback-url/run-shortcut?name=…&x-success=…`; «If a shortcut is run, a parameter named result is appended to the URL and contains the textual output of the shortcut» (https://support.apple.com/guide/shortcuts/use-x-callback-url-apdcd7f20a6f/ios) | **[V] que existe. [I] no resuelve la entrega:** `x-success` abre una URL, y según la fila 2 las URL abren en Safari |
| 32 | Ninguno (faltó) | Cómo se reparte un atajo listo | — | Por enlace de iCloud: «When the recipient taps Get Shortcut, the shortcut is added». Por archivo: «Anyone: … Apple will receive a copy of your shortcut for validation» o «People Who Know Me» (https://support.apple.com/guide/shortcuts/share-shortcuts-apdf01f8c054/ios). Los recibidos de contactos son «untrusted» y piden encender «Private Sharing» (fila 26, misma URL) | **[V].** [I] un enlace de iCloud de Homecoming no pide «Private Sharing» |

---

## Lo que faltó

- **«Abrir app» no tiene página propia.** La guía no documenta acción por acción. Sin la lista de acciones en un iPhone no hay forma de ver qué apps ofrece.
- **Ninguna página dice qué datos entrega un disparador** (ni «Transacción» ni «Notificación»). Lo de comercio y monto sigue colgado de Cassinelli [R] y del dibujo de finerd.
- **La guía puede ir atrás de la pantalla.** La de iOS 26 describe «Create Personal Automation» y «Ask Before Running». Hasta donde sé (junio 2026), desde iOS 17 la pantalla dice otra cosa («Run Immediately», «Run After Confirmation») [I]. Lo que ve Wilmer manda.
- **La guía en español para iOS 27 no está traducida.** El nombre en español de «Notification» y de «Allow Running When Locked» no se puede citar.
- **Foros, hilos de discussions.apple.com y el PR #294 de GitHub: bloqueados** (ver abajo). No pude releer la única fuente de la fila 1.
- No comprobado en iPhone.
- Este informe no pasó por `revisor-entrega` (regla 12); queda para el cierre del workflow, como los demás.

---

## Correcciones concretas

Cada «Exacto» aparece una sola vez en su archivo (lo comprobé con un script). No cambié los informes.

*Nota del 6 oct: los bloques «Exacto/Nuevo» de abajo son la historia de cada corrección. Citan frases viejas («2 toques por tanda», «corre sin preguntar») como el texto que había que reemplazar; ya están superados por la regla de toques (siempre contando el de confirmar) y por «puede correr sin preguntar (hay que activarlo…)» de más arriba. No son afirmaciones vigentes.*

### Para `A2-iphone.md`

1. §0.3
   - Exacto: `«Abrir URL» abre Safari, que tiene otro almacenamiento. [V parcial + R]`
   - Nuevo: `«Abrir direcciones URL» abre Safari («Open URLs takes any links passed as input and opens them in Safari», guía de Atajos [V]), que tiene otro almacenamiento [V parcial]. La guía no habla de web apps.`

2. §0.4
   - Exacto: `lista las web apps instaladas desde iOS 16.4 [R, sin prueba])`
   - Nuevo: `lista las web apps instaladas desde iOS 16.4 [R, sin prueba]; la guía oficial de Atajos no lo dice: [NV] hasta la prueba de Wilmer, ver A2-apple-verificado.md)`

3. §1, fila «Abrir URL»
   - Exacto: `Que «Abrir URL» mande al navegador: [R] (Glide, PR de Trips en GitHub).`
   - Nuevo: `Que «Abrir URL» mande a Safari: [V] guía de Atajos («Open URLs takes any links passed as input and opens them in Safari»). La guía no menciona web apps.`

4. §1, fila «Notificación»
   - Exacto: `**Muy probable, sin fuente de Apple abierta.**`
   - Nuevo: `**Confirmado** [V]: la guía de Atajos para iOS 27 (en inglés) trae «The Notification trigger…» con app y filtro por Message, Subtitle o Title; la de iOS 26 no. Ojo: la guía no lo pone entre las automatizaciones que corren sin preguntar.`

5. §2, «Desde»
   - Exacto: `- **Desde:** iOS 17 [R: AppleInsider, Cassinelli, varias]. Un hilo dice 17.4 [R Threads].`
   - Nuevo: `- **Desde:** iOS 17 [V: la guía de Atajos para iOS 17.0 trae «Transaction triggers»; la de iOS 16 no]. Un hilo dice 17.4 [R Threads]; la guía no separa versiones menores.`

6. §2, «Qué entrega»
   - Exacto: `- **Qué entrega:** tarjeta o pase, comercio y monto, con «Recibir transacción como entrada» [R Cassinelli]. Filtros: tarjeta, categoría de pago, comercio [R]. Moneda y tipo: [NV].`
   - Nuevo: `- **Qué entrega:** la guía de Apple no lo dice. Su única opción es «When I tap: Select a card to trigger an automation whenever it's tapped» (en español, «Cuando use sin contacto») [V]. Comercio y monto con «Recibir transacción como entrada», y filtros por categoría o comercio: [R Cassinelli], sin respaldo de la guía. Moneda y tipo: [NV]. Si dispara con Apple Pay en línea o dentro de apps: [NV].`

7. §2, «Corre sin preguntar»
   - Exacto: `- **Corre sin preguntar:** sí, «Ejecutar de inmediato» [R; guía de Apple bloqueada].`
   - Nuevo: `- **Corre sin preguntar:** sí. «Transaction» está en la lista de automatizaciones que «can be run automatically», en la guía de iOS 26 y en la de iOS 27 [V]. En iOS 26 se apaga «Preguntar antes de ejecutar»; en iOS 27, Editar → Privacidad → «Allow Running When Locked» [V guía]. «Ejecutar de inmediato» no aparece en la guía [NV qué dice la pantalla]. La guía avisa: «You also may need to set individual actions to run automatically» [V].`

8. §2, lista de bancos
   - Exacto: `- Lista más larga (BN, Davivienda, Coopenae, Coopecaja, BCT, Multimoney, Gente más Gente…) [R El Financiero, 7 dic 2024, y la lista de Apple support.apple.com/es-lamr/109524; las dos bloqueadas o con muro].`
   - Nuevo: `- Lista de Apple (support.apple.com/es-lamr/109524, publicada el 20 jul 2026) [V]: Banco BCT, Banco de Costa Rica, Banco Nacional, Banco Popular, Promerica, Coopecaja, Coopenae, Credomatic de Costa Rica, Davivienda, Gente mas gente, Impesa, Pay Tech Solutions y Scotiabank de Costa Rica. Multimoney no sale con ese nombre [NV]. El Financiero (7 dic 2024) sigue con muro [R].`

9. §3, Notificación, ruta y filtro
   - Exacto: `- Atajos → Automatización → «Notificación» → elegís la **app** → «Agregar filtro» por **título, subtítulo o mensaje** [R guía de Apple vía buscador].`
   - Nuevo: `- Se elige la **app** y «Add Filter» por **Message, Subtitle o Title** [V guía de Atajos, iOS 27, en inglés]. En iOS 27 la guía arma la automatización desde un atajo: abrir o crear un atajo → Editar → Automatización → elegir el disparador [V]. El nombre en español no está en la guía: las versiones en español para iOS 27 siguen con el texto de iOS 26 [V].`

10. §3, Notificación, correr callado
    - Exacto: `- «Ejecutar de inmediato»: varias fuentes dicen que corre callado [R]. Permiso aparte: [NV].`
    - Nuevo: `- **Correr sin preguntar: dudoso.** La guía de iOS 27 lista las automatizaciones que «can be run automatically» y «Notification» **no está** (sí Email, Message, Transaction y App) [V]. O pide confirmar cada vez, o la lista no está al día [I]. Varias fuentes dicen que corre callado [R]. Se cierra en el iPhone [NV].`

11. §3, Mensaje
    - Exacto: ``- Se elige el remitente y una frase que contenga el texto. Corre callado («Run Immediately») en iOS 26 y siguientes [V de un tercero: README de `archesterr/smsledger`, un proyecto que lo usa con bancos de Irán]. Desde iOS 17 «todas las automatizaciones pueden correr de inmediato» [R Cassinelli].``
    - Nuevo: ``- Opciones «Sender» y «Message Contains» («Remitente» y «El mensaje contiene») [V guía de Atajos]. «Message» está en la lista de las que corren sin preguntar, en la guía de iOS 26 y en la de iOS 27 [V]; el README de `archesterr/smsledger` dice lo mismo [V de un tercero]. Lo de «todas las automatizaciones» desde iOS 17 [R Cassinelli] no calza con la guía, que da una lista cerrada [V].``

12. §3, Mensaje, atajo importado
    - Exacto: `- Mismo README: iOS 27 **borra los valores escritos en los «Si» de un atajo importado** («Please choose a value for each parameter»). Un atajo que regalemos se puede romper al importarlo. [V de un tercero]`
    - Nuevo: `- Mismo README: iOS 27 **borra los valores escritos en los «Si» de un atajo importado** («Please choose a value for each parameter»). Un atajo que regalemos se puede romper al importarlo. [V de un tercero; la guía no lo menciona] La guía ofrece «preguntas de importación» para que la persona ponga sus datos al instalar, por ejemplo el remitente [V].`

13. §4(c), «Cómo»
    - Exacto: `«Abrir app» lista las web apps instaladas desde iOS 16.4 [R: PR «Open the PWA, not Safari» en GitHub y otros; no abrí el original].`
    - Nuevo: `Que «Abrir app» liste las web apps instaladas desde iOS 16.4 sale de una sola fuente sin prueba [R: PR «Open the PWA, not Safari» en GitHub; github.com dio 403 al releerlo]. La guía de Atajos solo nombra «Open App» entre las acciones que «launch content in another app» y no dice nada de web apps [V: la guía no lo dice]. [NV] hasta la prueba de Wilmer.`

14. §4(c), riesgo del portapapeles
    - Exacto: `  - El portapapeles lo pueden leer otras apps (con aviso) y viaja a la Mac con Portapapeles universal [I].`
    - Nuevo: `  - El portapapeles lo pueden leer otras apps (con aviso) [I]. Pasa a otros aparatos por Handoff, salvo que el atajo use la opción «Local Only» de «Copiar al portapapeles»; con «Expire At» se borra solo a la hora fijada [V guía de Atajos].`

15. §4(h)
    - Exacto: `- Atajos tiene «Mostrar notificación». Tocarla abre Atajos, no la web app [R/I].`
    - Nuevo: `- Atajos tiene «Mostrar notificación»: «creates a system notification» [V guía]. Qué abre al tocarla, la guía no lo dice: sigue [R/I].`

16. §6, fila «Aviso del banco»
    - Exacto: `| Igual, con disparador «Notificación» y filtro | 2 toques por tanda |`
    - Nuevo: `| Igual, con disparador «Notificación» y filtro | 2 toques por tanda, más uno por aviso si iOS pide confirmar (la guía no pone «Notificación» entre las que corren sin preguntar) |`

17. §7, paso 3
    - Exacto: `3. **¿Existe «Transacción»?** Atajos → Automatización → **+**.`
    - Nuevo: `3. **¿Existe «Transacción»?** Atajos → Automatización → **+** (en iOS 27, según la guía: abrir o crear un atajo → Editar → Automatización).`

18. §7, paso 6
    - Exacto: `6. **¿Existe «Notificación»?** (solo iOS 27) Automatización → **+** → ¿aparece «Notificación»? Elegí la app de tu banco. ¿Sale «Agregar filtro» con Título / Mensaje?`
    - Nuevo: `6. **¿Existe «Notificación»?** (solo iOS 27) Abrí o creá un atajo → Editar → Automatización → ¿aparece «Notificación»? Elegí la app de tu banco. ¿Sale el filtro con Título / Subtítulo / Mensaje? ¿Te deja correrla sin preguntar? (la guía no la pone en esa lista)`

19. §7, paso 7
    - Exacto: `7. **¿Hay «Mensaje»?** Automatización → **+** → «Mensaje» → ¿te deja elegir el remitente 7070-1222 (o el de tu banco) y «Ejecutar de inmediato»?`
    - Nuevo: `7. **¿Hay «Mensaje»?** Automatización → **+** (en iOS 27: atajo → Editar → Automatización) → «Mensaje» → ¿te deja elegir el remitente 7070-1222 (o el de tu banco) y que corra sin preguntar? Anotá el nombre exacto del interruptor.`

20. Fuentes evaluadas, n.º 12
    - Exacto: `12. **Guías de Atajos de Apple** (support.apple.com: Transacción, Event triggers, Add automations iOS 27). Serían primarias. **Bloqueadas**: solo títulos y fragmentos del buscador [R].`
    - Nuevo: `12. **Guía de uso de Atajos de Apple** (support.apple.com). Primaria. Leída entera después de que se abrió el host: ver A2-apple-verificado.md.`

21. Hosts bloqueados
    - Exacto: `support.apple.com · www.apple.com · discussions.apple.com · bugs.webkit.org`
    - Nuevo: `support.apple.com (abierto después; ver A2-apple-verificado.md) · www.apple.com · discussions.apple.com (la portada abre; hilos y buscador piden «Security Verification») · bugs.webkit.org`

22. Lo que no sé, atajo listo
    - Exacto: `- Si iOS 27 permite que un atajo listo traiga la automatización armada (finerd dice «ready-made shortcut»; puede que la persona igual cree la automatización). [NV]`
    - Nuevo: `- Si iOS 27 permite que un atajo listo traiga la automatización armada (finerd dice «ready-made shortcut»; puede que la persona igual cree la automatización). La guía de iOS 27 dice que la automatización va dentro del atajo y que al sincronizar llega apagada [V]; si viaja al compartir, no lo dice [NV].`

23. Cómo llegué aquí, dudas
    - Exacto: `- **Dudas:** casi todo lo de Atajos viene de resúmenes del buscador porque support.apple.com está bloqueado.`
    - Nuevo: `- **Dudas:** casi todo lo de Atajos venía de resúmenes del buscador porque support.apple.com estaba bloqueado; después se leyó la guía oficial (A2-apple-verificado.md), que confirma «Notificación» y «Abrir direcciones URL → Safari», no dice nada de «Abrir app» con web apps ni de qué entrega «Transacción».`

### Para `A-pagos-solos.md`

1. §0.1
   - Exacto: `V sesión WWDC26 de Apple sobre el disparador de notificación]`
   - Nuevo: `V sesión WWDC26 de Apple sobre el disparador de notificación; V guía de Atajos: «Transaction» desde la guía de iOS 17 y «Notification» en la de iOS 27, no en la de iOS 26]`

2. §0.3
   - Exacto: `Con el disparador de Wallet solo ve Apple Pay: **no ve SINPE Móvil**, ni la tarjeta física, ni transferencias [I fuerte]`
   - Nuevo: `Con el disparador de Wallet solo ve Apple Pay, y la guía de Apple dice «cuando se usa sin contacto» (pagos en línea: [NV]); **no ve SINPE Móvil**, ni la tarjeta física, ni transferencias [I fuerte]. Que entregue comercio y monto, la guía no lo dice [R]`

3. §0.4
   - Exacto: `**En Costa Rica** Apple Pay existe en BAC, BCR, Promerica, DAVIbank (nov 2021), BN (nov 2023), Davivienda, Coopenae, Coopecaja, BCT, Multimoney (antes de dic 2024) y Popular (jun 2025).`
   - Nuevo: `**En Costa Rica** Apple Pay existe en BAC, BCR, Promerica, DAVIbank (nov 2021), BN (nov 2023), Davivienda, Coopenae, Coopecaja, BCT, Multimoney (antes de dic 2024) y Popular (jun 2025). La lista de Apple (support.apple.com/es-lamr/109524, 20 jul 2026) nombra 13: BCT, BCR, BN, Popular, Promerica, Coopecaja, Coopenae, Credomatic, Davivienda, Gente mas gente, Impesa, Pay Tech Solutions y «Scotiabank de Costa Rica»; Multimoney no sale con ese nombre [V].`

4. §0.5
   - Exacto: `abre Safari, que guarda los datos aparte. [I desde webkit.org 15865 y 17333`
   - Nuevo: `abre Safari, que guarda los datos aparte. [V guía de Atajos: «Open URLs takes any links passed as input and opens them in Safari»; I desde webkit.org 15865 y 17333`

5. §0.6
   - Exacto: `Que «Abrir app» liste las web apps instaladas sale de **una sola fuente sin prueba**. [R]`
   - Nuevo: `Que «Abrir app» liste las web apps instaladas sale de **una sola fuente sin prueba** [R]; la guía oficial de Atajos no lo dice (revisada entera: A2-apple-verificado.md). [NV] hasta tu prueba.`

6. §1, fila «Disparador en iPhone»
   - Exacto: `«Notificación» (aviso de cualquier app, con filtro por título o mensaje) desde iOS 27 | [R] guía de Apple bloqueada;`
   - Nuevo: `«Notificación» (aviso de una app elegida, con filtro por mensaje, subtítulo o título) desde iOS 27; la guía no la pone entre las que corren sin preguntar | [V] guía de Atajos («Transaction» en la de iOS 17.0; «Notification» en la de iOS 27, no en la de iOS 26);`

7. §2, fila «Abrir URL»
   - Exacto: `**Descartado** [I desde webkit.org 15865 y 17333`
   - Nuevo: `**Descartado** [V guía de Atajos: abre en Safari; I desde webkit.org 15865 y 17333`

8. §2, fila del candidato
   - Exacto: `Depende de que «Abrir app» liste la web app instalada: una sola fuente, sin prueba [R]`
   - Nuevo: `Depende de que «Abrir app» liste la web app instalada: una sola fuente, sin prueba [R]; la guía de Apple no lo dice [NV]`

9. §4, correo
   - Exacto: `Atajos tiene disparador «Correo» con asunto y contenido, y desde iOS 17 puede correr sin preguntar [R].`
   - Nuevo: `Atajos tiene disparador «Correo» con filtros por remitente, asunto, cuenta y destinatario (no por el cuerpo) y puede correr sin preguntar [V guía de Atajos, iOS 26 y 27]; «desde iOS 17» [R].`

10. §6, paso 4
    - Exacto: `4. Atajos → Automatización → +: ¿aparece «Transacción»? ¿«Notificación»? (solo iOS 27) ¿«Mensaje» con remitente 7070-1222?`
    - Nuevo: `4. Atajos → Automatización → + (en iOS 27, según la guía: abrir o crear un atajo → Editar → Automatización): ¿aparece «Transacción»? ¿«Notificación»? (solo iOS 27) ¿«Mensaje» con remitente 7070-1222? ¿Cuáles dejan correr sin preguntar? (la guía no pone «Notificación» en esa lista)`

11. Fuentes evaluadas, n.º 2
    - Exacto: `la prensa y finerd hablan de iOS 27: la numeración exacta queda [R]; que el disparador existe, [V].`
    - Nuevo: `la prensa y finerd hablan de iOS 27. La guía de Atajos lo cierra: «Notification» está en la de iOS 27 y no en la de iOS 26 [V, A2-apple-verificado.md].`

12. Hosts bloqueados
    - Exacto: `support.apple.com, discussions.apple.com, bugs.webkit.org,`
    - Nuevo: `support.apple.com (abierto después; ver A2-apple-verificado.md), discussions.apple.com (hilos con «Security Verification»), bugs.webkit.org,`

13. Lo que no sé
    - Exacto: `- Si «Abrir app» abre la web app instalada (una sola fuente, sin prueba).`
    - Nuevo: `- Si «Abrir app» abre la web app instalada (una sola fuente, sin prueba; la guía de Apple no lo dice).`

14. Cómo llegué aquí, dudas
    - Exacto: `La numeración iOS 26/27 del disparador de notificación no la pude cerrar con Apple.`
    - Nuevo: `La numeración iOS 26/27 del disparador de notificación la cerró después la guía de Atajos: iOS 27.`

15. Cómo llegué aquí, sesgos
    - Exacto: `Mis fuentes sobre Atajos son resúmenes porque Apple bloquea su soporte desde aquí.`
    - Nuevo: `Mis fuentes sobre Atajos eran resúmenes porque Apple bloqueaba su soporte desde aquí; después se leyó la guía oficial (A2-apple-verificado.md).`

---

## Fuentes evaluadas

1. **Guía de uso de Atajos** (support.apple.com/guide/shortcuts; Apple). Primaria oficial. Inglés 10.0 (iOS 27) y 9.0 (iOS 26); español de América Latina 9.0 (iOS 26); páginas sueltas de 7.0 (iOS 17) y 6.0 (iOS 16). Sesgo: explica cómo usar, no qué falla; el texto puede ir atrás de la pantalla (la de iOS 26 parece describir un flujo viejo [I]). Abierta: 196 páginas enteras más 21 variantes de versión.
2. **Guía de uso del iPhone** (support.apple.com/guide/iphone; Apple). Primaria. «Abrir como app web», Wallet, Apple Pay, copiar y pegar entre aparatos, Atajos. Abierta.
3. **«Bancos participantes que aceptan Apple Pay…» (109524)** (support.apple.com; Apple). Primaria para qué entidades tienen Apple Pay; no dice qué datos manda cada banco a Wallet. Abierta en español (20 jul 2026) e inglés (27 jul 2026).
4. **Foros de desarrolladores de Apple** (developer.apple.com/forums), hilos 765516, 758053, 767596, 705889, 733604. Usuarios y desarrolladores; Apple modera. **Bloqueados** hoy con «Security Verification». Uso lo que dejó el escéptico.
5. **discussions.apple.com**. Comunidad de usuarios. Portada abierta; hilos y buscador **bloqueados**.
6. **PR #294 de ErikHardin/Trips** (github.com). Desarrollador individual; única fuente de la fila 1. **403**: no releído.
7. **Los cuatro informes del repo** (A2, A-pagos-solos, escéptico de A2, A-mecanismo). Internos; de ahí salen las afirmaciones.

## Hosts bloqueados

- `developer.apple.com/forums/thread/{765516, 758053, 767596, 705889, 733604}`: responde 200 pero manda a `verify-human` («Security Verification»). Cuenta como bloqueo. No usé otro lector para pasarlo.
- `discussions.apple.com`: la portada responde; cualquier hilo y el buscador mandan a `verify-human`. `hosts-bloqueados.md` lo da como abierto: lo está la portada, no los hilos.
- `github.com`: 403 (PR #294). `hosts-bloqueados.md` lo da como abierto; hoy no me respondió.
- `support.apple.com/en-us/search?q=…`: 404. No es bloqueo; esa dirección del buscador no existe.
- Respondieron sin problema: `support.apple.com` (guía de Atajos, guía del iPhone, 109524).

## Cómo llegué aquí

- **Supuestos:** que la guía en inglés `…/ios` es la de iOS 27 (lo comprobé contra `…/10.0/ios/27`); que si una página de la guía de iOS 26 no trae «Notification» y la de iOS 27 sí, es nuevo en iOS 27; que la página de «Transacción» de iOS 16 no existe porque su URL manda a la portada mientras otra página del mismo libro sí existe en 6.0/ios/16.0.
- **Qué pesé más:** lo que decide el camino de Homecoming: «Abrir app» con web apps y «Abrir URL». Por eso leí la guía entera y no solo las páginas de automatizaciones, y busqué por palabra en las dos lenguas.
- **Dudas:** «la guía no lo dice» no es «no se puede». La guía no documenta acciones una por una. La lista de «corren sin preguntar» puede estar vieja (nombra «Do Not Disturb»): lo de «Notificación» puede ser un olvido de la guía, no una regla del sistema. El interruptor de iOS 27 («Allow Running When Locked» para no preguntar) se lee raro; lo cito tal cual.
- **Sesgos posibles:** buscaba cerrar [R] con [V], y eso empuja a leer de más una cita. Lo compensé citando corto y marcando aparte lo que la guía no dice. Mi conocimiento llega a junio de 2026: de iOS 27 sé lo que leí hoy.
- **Fecha:** el reloj del contenedor dice 6 oct 2026, 04:00 UTC; noche del 5 en Costa Rica. Usé lo que vi y no puse día en las correcciones.
- **Imágenes:** ninguna. El encargo no dio un nombre de archivo y el texto de la guía alcanza.
- **Skills:** ninguno aplicaba (informe en archivo del repo, sin página, gráfico ni documento compartido). No usé `artifact-design`, `dataviz` ni `docs`.
