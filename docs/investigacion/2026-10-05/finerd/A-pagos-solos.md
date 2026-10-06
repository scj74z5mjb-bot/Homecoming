# A · Pagos que se anotan solos: qué hace finerd y qué puede hacer Homecoming (veredicto)

6 oct 2026. Síntesis del frente A, escrita por el chat que dirige, sobre A1 (qué es finerd), A2 (iPhone), A3 (Android), A4 (bancos ticos), sus cuatro escépticos (todos aplicados) y el análisis de las capturas que mandó Wilmer (`capturas-wilmer/A-mecanismo.md`). Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado. **No comprobado en iPhone ni en Android:** nada de esto se probó en un teléfono; la lista de §6 es lo que lo cierra.

*Verificado el 6 oct con fuentes que Wilmer abrió (A3-google-verificado.md): 6 cambios.*

*Verificado el 6 oct con fuentes que Wilmer abrió (A2-apple-verificado.md): 15 cambios.*

## 0. Lo que más importa, en diez líneas

1. **finerd no lee el banco por arte de magia.** En iPhone usa la app **Atajos**: la persona instala un atajo listo y una automatización. El disparador es «Transacción» de Wallet (pagos con Apple Pay, desde iOS 17) y, desde iOS 27, «Notificación» (el aviso de la app del banco). [V notas de versión 1.14.0, 1.23.0 y 1.24.0; V capturas de la App Store que mandó Wilmer; V sesión WWDC26 de Apple sobre el disparador de notificación; V guía de Atajos: «Transaction» desde la guía de iOS 17 y «Notification» en la de iOS 27, no en la de iOS 26]
2. Hasta la 1.24.0 (26 set 2026) el atajo **mandaba el pago por correo** a un servidor de finerd; ahora «directo a finerd». El texto crudo del aviso o SMS va a su servidor y a OpenAI. Es función **Pro** (USD 14,99 al mes) y pide iOS 26 o más. [V]
3. **Lo que entra por Wallet** es poco: banco o tarjeta, comercio y monto. Sin fecha, sin tarjeta, sin categoría; eso lo pone finerd en su servidor [I: la imagen 4 es un dibujo de marketing, no prueba qué campos entrega Wallet]. Con el disparador de Wallet solo ve Apple Pay, y la guía de Apple dice «cuando se usa sin contacto» (pagos en línea: [NV]); **no ve SINPE Móvil**, ni la tarjeta física, ni transferencias [I fuerte]. Que entregue comercio y monto, la guía no lo dice [R]; con el aviso del banco (iOS 27) podría ver más: no probado [NV], y la guía no pone ese disparador entre los que corren sin preguntar (puede pedir un toque por aviso [I]). El disparador «Mensaje» (SMS) puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía] y filtra por remitente y contenido [V guía de Atajos]: sirve para los SMS de SINPE Móvil si el banco los manda.
4. **En Costa Rica** Apple Pay existe en BAC, BCR, Promerica, DAVIbank (nov 2021), BN (nov 2023), Davivienda, Coopenae, Coopecaja, BCT, Multimoney (antes de dic 2024) y Popular (jun 2025). La lista de Apple (support.apple.com/es-lamr/109524, 20 jul 2026) nombra 13: BCT, BCR, BN, Popular, Promerica, Coopecaja, Coopenae, Credomatic, Davivienda, Gente mas gente, Impesa, Pay Tech Solutions y «Scotiabank de Costa Rica»; Multimoney no sale con ese nombre [V]. Que un banco tico le mande comercio y monto a Wallet: **[NV]**; sin eso, el atajo se vence sin monto (foro de Apple 765516). [V A4; V foro]
5. **Para Homecoming el problema no es detectar el pago, es entregarlo a la app instalada.** En iPhone, un enlace abierto desde otra app **no** abre la web app instalada (eso solo existe en Mac desde macOS Sequoia); abre Safari, que guarda los datos aparte. [V guía de Atajos: «Open URLs takes any links passed as input and opens them in Safari»; I desde webkit.org 15865 y 17333, que hablan de macOS Sequoia y de iOS 26 sin decir nada de enlaces en iPhone; R la verificación del 28 set; NV en iPhone con iOS 26/27] El esquema `webapp://` no tiene documentación de Apple. [NV]
6. **El único camino sin servidor en iPhone**, y es de tres toques contando el de confirmar (botón «Pegar», globito, confirmar; cuatro si hay que elegir la deuda), no de cero: la automatización **copia** el dato al portapapeles (mejor, lo apunta en una cola en iCloud Drive) y **abre Homecoming** con «Abrir app»; la persona toca «Pegar» y el globito de iOS, y confirma. Que «Abrir app» liste las web apps instaladas sale de **una sola fuente sin prueba** [R]; la guía oficial de Atajos no lo dice (revisada entera: A2-apple-verificado.md). [NV] hasta tu prueba. Es lo primero que hay que probar en tu iPhone.
7. **Cero toques solo con app nativa** (App Intents: US$99 al año, Mac, revisión de Apple, quizá cuenta de empresa por la guía 5.1.1) **o con un servidor que vea montos y comercios sin cifrar** (rompe la promesa de 6j: «nosotros no la podemos abrir»). [V guías de Apple; V spec 6j]
8. **En Android se puede más, sin app nativa:** copiar el SMS o el correo y pegarlo en Homecoming (seguro: la ayuda de Google Mensajes confirma «Copiar» [V, 6 oct]), Web Share Target (compartir el texto a Homecoming) y «abrir una URL con el dato», porque la PWA instalada desde Chrome comparte el almacenamiento con Chrome. Ojo: «Compartir» a otra app desde Mensajes de Google **no está confirmado**: su ayuda solo habla de «Reenviar» a contactos y de «Copiar» [V ayuda; NV que exista otra vía]. Y solo con Chrome y servicios de Google o Samsung Internet; Firefox, Edge y Huawei no. Hoy el `sw.js` manda la consulta de la URL a Netlify: hay que arreglarlo antes (o usar `#`, que no viaja). [V Chrome, web.dev, código de v7.55]
9. **Automático en Android** solo con MacroDroid o Tasker (14–18 toques de configuración, permiso de leer todas las notificaciones) o con una app nativa (TWA + lector de notificaciones; Google Play, US$25; con cuenta personal, prueba cerrada con 12 personas durante 14 días y un Android físico para verificar; una app de finanzas quizá tenga que ir como organización, con D-U-N-S; leer SMS solo con una excepción temporal que Google revisa). No es para el barbero. [V ayuda de Play, 6 oct; NV si Homecoming cuenta como servicio financiero]
10. **Lo que sí sirve ya, en los dos sistemas, sin romper nada:** un botón «Pegar lo del banco» que entienda el correo, SMS o aviso del banco, y una lista «Por confirmar» donde nada se guarda sin un toque. La ley tica ya fija el orden de los datos en el aviso de compra (Reglamento de Tarjetas, art. 18) y el monto se lee **después de la palabra «Monto»** (38 de 38 en el conteo del escéptico de A4 sobre correos de BAC de un repositorio ajeno: una sola plantilla, sin script; A4 anota casos `USD .00` / `CRC .00` que esa regla no resuelve). Falta lo que faltaba el 28 de setiembre: **muestras reales de SMS** (ninguna pública). [V BCCR; V muestra de BAC]

**Veredicto corto:** copiar la idea de finerd se puede; copiar el resultado (cero toques) no, mientras Homecoming sea una PWA sin servidor que vea tus datos. Lo honesto para decirle a la gente: «La app prepara lo aburrido; vos lo confirmás con un toque.»

---

## 1. Cómo lo hace finerd (resumen de A1, A2 y las capturas)

| Pieza | Qué es | Marca |
|---|---|---|
| App | Nativa de iPhone (iOS 26+) y Android; servidor en Azure; IA de OpenAI; sin cifrado de punta a punta («bloquearía la sincronización») | [V] A1 |
| Disparador en iPhone | Atajos: «Transacción» de Wallet (Apple Pay) desde iOS 17; «Notificación» (aviso de una app elegida, con filtro por mensaje, subtítulo o título) desde iOS 27; la guía no la pone entre las que corren sin preguntar | [V] guía de Atajos («Transaction» en la de iOS 17.0; «Notification» en la de iOS 27, no en la de iOS 26); [V] WWDC26 sesión 310 (developer.apple.com) para el disparador de notificación; [V] nota 1.23.0 |
| Entrega | Hasta la 1.24.0: el atajo mandaba un correo a una dirección privada de finerd; desde iOS 27, «directamente a finerd» (acción de la app o envío a su servidor: no lo dicen) | [V] notas; [I] el detalle |
| Qué llega | Banco o tarjeta, comercio y monto (dibujo oficial de la tienda); logo y categoría los agrega finerd | [V] captura 4 |
| Android | «Google Wallet: transactions are now created automatically from Google Wallet payment notifications» (2 oct 2026): lee la notificación con permiso de acceso a notificaciones. Wallet avisa los pagos sin contacto con una «notificación de compra» que la persona puede apagar; los detalles «may include the method and device used for payment» y «Sometimes merchants do not share all purchase details». Costa Rica tiene pago sin contacto con Wallet: la ayuda lista 18 entidades (BAC Credomatic, BCR, BN, Popular, Promerica, Davivienda, BCT, Lafise, Scotiabank, cooperativas y financieras) | [V] Play; [V] ayuda de Wallet, 6 oct; [I] el permiso; [NV] qué texto trae la notificación y si la función de finerd anda con bancos ticos |
| Precio | Pro, USD 14,99 al mes (34 días gratis) | [V] |
| Qué prueba la imagen 4 y qué no | Prueba que Atajos está en el medio y qué datos entran. No prueba la automatización configurada, permisos, si corre callada, ni iOS 27 | [V]/[I] `capturas-wilmer/A-mecanismo.md` |

Lo que el disparador de Wallet **no** ve y a nosotros nos importa: SINPE Móvil (lo usa la mayoría de adultos en el país; la cifra del 80 % tiene base dudosa), pagos con tarjeta física, transferencias para pagar la cuota. Para eso finerd ofrece, desde iOS 27, el disparador del aviso del banco y su servidor con IA; si eso cubre SINPE y tarjeta física depende de que el banco avise: no probado [NV].

---

## 2. iPhone: caminos para una PWA instalada

| Camino | Toques por pago | Qué trae | Privacidad | Choca con las promesas | Estado |
|---|---|---|---|---|---|
| A mano (hoy: «Ya pagué» con el monto del plan ya puesto) | 2 | Lo que la persona anota | Total | No | Existe (v7.55, spec 6l F4) [V] |
| «Abrir URL» con el dato | — | Nada útil: abre Safari, otro almacenamiento | — | — | **Descartado** [V guía de Atajos: abre en Safari; I desde webkit.org 15865 y 17333, que hablan de macOS Sequoia y de iOS 26 sin decir nada de enlaces en iPhone; R la verificación del 28 set; NV en iPhone con iOS 26/27] |
| `webapp://` | — | Si pasa la consulta, nada se sabe | — | No | [NV] sin documentación; probar 1 minuto |
| **Portapapeles + «Abrir app» + «Pegar»** | 3 contando el de confirmar (botón «Pegar», globito, confirmar); 4 si hay que elegir la deuda | Apple Pay (si el banco manda el detalle) · con «Notificación» o «Mensaje»: también SINPE y tarjeta física, si el banco avisa | Nada sale del teléfono | No | **El candidato.** Depende de que «Abrir app» liste la web app instalada: una sola fuente, sin prueba [R]; la guía de Apple no lo dice [NV] |
| Cola en iCloud Drive + atajo «Anotar mis pagos» | 4 por tanda contando el de confirmar (ícono del atajo, «Pegar», globito, confirmar) [I] | Igual | Nada sale del teléfono | No | [I]; evita que se pierda un pago si copiaste otra cosa |
| Buzón en el servidor (POST desde el atajo) | 0 al abrir la app | Igual | **El servidor ve comercio, monto, hora e IP** | **Sí, con 6j** | Decisión de Wilmer; necesita texto propio que lo diga |
| Correo a un servidor (lo que hacía finerd) | 0 | Igual | Proveedor de correo y servidor lo ven | Sí | No |
| App nativa o envoltura con App Intents | **0** | Igual | Local, si guarda local | No en datos; sí en costo y en «un solo archivo» | US$99/año, Mac, guías 4.2 y 5.1.1(ix), mudanza de datos de la PWA [V] |

*«0» toques = se anota sin que nadie confirme: rompe «nada se guarda sin un toque» (6j). Los demás caminos cuentan siempre el toque de confirmar.*

Detalles que deciden: en iPhone, `navigator.clipboard.readText()` exige un toque y muestra un globito «Pegar» (WebKit 2020; Safari 27 cambió cómo lo pide: [NV] qué ve la persona hoy). Pegar en un campo de texto con el menú del sistema (mantener el dedo → Pegar) evita la API y funciona desde siempre; es la opción más simple para el barbero. [V/I A2 y su escéptico]

---

## 3. Android: caminos para una PWA instalada

| Camino | Toques | Qué trae | Privacidad | Estado |
|---|---|---|---|---|
| Pegar (botón o menú del sistema) | 4 (5 si hay que elegir la deuda), contando el de confirmar | Lo que copió | Total | Igual que iPhone |
| **Web Share Target** (compartir el SMS o el correo a Homecoming) | 4 (5), contando el de confirmar: mantener el mensaje, Compartir, Homecoming, confirmar (en Google Mensajes la ayuda solo trae «Reenviar» a contactos y «Copiar» [V]; si hay un «Compartir» a otras apps: [NV]) | El texto del mensaje | Total **después** de arreglar `sw.js` (hoy la consulta viaja a Netlify) o con POST atendido en el service worker | Solo WebAPK: Chrome con servicios de Google o Samsung Internet; Firefox, Edge, Opera y Huawei no. El repositorio del estándar en el W3C se archivó en junio de 2026 [V/R] |
| Abrir URL con `#pegar=…` desde un automatizador | automático (abre la app en cada aviso) | Texto del aviso | Total con `#` | Funciona si el navegador por defecto es Chrome; en Samsung con Samsung Internet por defecto, no [I]. Android 12+: si abre la PWA o una pestaña, [NV] |
| MacroDroid o Tasker leyendo la notificación del banco | automático | Texto del aviso | Un tercero lee todas tus notificaciones | 14–18 toques de configuración, anuncios o ₡2.200; no es para gente común [R/I] |
| TWA + lector de notificaciones (app nativa) | automático | Texto del aviso | Local | Google Play US$25 y, con cuenta personal, 12 personas × 14 días y un Android físico [V]; quizá cuenta de organización por ser de finanzas [NV]; Play no tiene reglas propias del acceso a notificaciones, solo la de software espía [V]; SMS solo con una excepción temporal revisada [V]; otro producto que mantener [I] |

---

## 4. Los avisos de los bancos ticos (de A4)

- **La ley fija el contenido del aviso de compra con tarjeta** (Reglamento del Sistema de Tarjetas de Pago, art. 18, ed. 6, dic 2025): comercio, ciudad, país, fecha, hora, marca y últimos 4, autorización, referencia, moneda y monto, en ese orden, en menos de un minuto; gratis por al menos un canal (art. 19). Para SINPE Móvil, el Reglamento del Sistema de Pagos (art. 100 e) pide SMS **y** correo a los dos lados; el art. 39 deja correo u otro canal acordado. [V BCCR]
- **Lo que se ve en público es el correo:** hay código de terceros que lee correos de compra de BAC (38 reales de nov 2025, en ese repositorio ajeno, no en este repo), BCR, BN y Promerica; el Popular lo dice en su página. Si es el canal que más usa la gente: [NV]. [V]
- **SMS:** ningún texto real público de ningún banco. BAC 7070-1222 para SINPE [R]; BN «BNCR» [V]. Sigue haciendo falta la recolección de 5 personas × 3 mensajes (plantilla en A4 §9, con números cambiados por números, no por X).
- **Formatos de monto distintos hasta en el mismo banco:** `CRC 22,000.00`, `5.000,00 CRC`, `4,000.00 Colones`, `99,999.99 CRC`, `CRC 3525,00`, `CRC: 1,234.00`. La regla que funciona: el número **después** de «Monto», «TOTAL» o «monto de»; nunca «el primero» ni «el último». [V muestra de BAC; V código de terceros]
- **El correo no lo puede leer una PWA sola:** IMAP no existe en el navegador; la API de Gmail pide permiso de «leer todo tu correo» y verificación de Google (la auditoría CASA quizá no aplique a una app sin servidor [R]); Microsoft no pide auditoría [V]; Atajos tiene disparador «Correo» con filtros por remitente, asunto, cuenta y destinatario (no por el cuerpo) y puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía de Atajos, iOS 26 y 27]; «desde iOS 17» [R]. El problema vuelve a ser la entrega a la PWA.

---

## 5. Cómo encajaría en Homecoming (con 6l R y 6k)

**Qué se anota y dónde** [I, con el spec]:
- **Pago de una deuda** (transferencia o SINPE a la tarjeta o al préstamo, débito automático): es un «Ya pagué». Hoy la hoja ya trae el monto del plan; lo pegado solo la rellenaría con el monto real y la fecha, y la deuda se elige por el nombre guardado («BAC» → Tarjeta BAC) o se pregunta. Es lo que más le sirve al barbero: el pago de la cuota.
- **Gasto con Apple Pay o tarjeta** (el súper, la gasolina): Homecoming **no anota gastos** (6e9 B, fase 1); «Tu mes» (6l R) muestra lo básico como guía, no como lo gastado. Un gasto pegado no tiene dónde caer hasta la fase 2 o 3 de 6e9 B, o el presupuesto PRO (6k). Decirlo claro: la automatización de Apple Pay de finerd, hoy, **no tiene destino** en Homecoming.
- **Plata que entra** (SINPE recibido, salario): no se anota; a lo sumo, «Me cayó plata extra» si la persona quiere.

**Flujo propuesto** (patrón «Por confirmar», B §3): lo que llega por pegar o compartir va a una lista «Por confirmar» en Hoy; cada fila dice «Entendí ₡140,000 a Tarjeta BAC el 5 de octubre. ¿Está bien?» con «Sí» y «No es así» (abre «Ya pagué» con lo que entendió). Nada se guarda sin un toque. Si no entiende el texto: «No entendí este aviso: escribí el monto», sin anotar nada.

**Duplicados:** guardar con cada pago la referencia del banco (o un resumen de monto + fecha + comercio) y no aceptar dos veces la misma; si no hay referencia, avisar «Ya anotaste un pago igual hoy». Un pago anotado a mano y después pegado también choca: la lista «Pagos de este mes» con ✓ lo muestra, y «Deshacer» ya existe (6e5).

**Corregir:** lo confirmado entra como un pago normal: se edita o se deshace como hoy. Lo rechazado no deja rastro.

**Privacidad y respaldo:** el texto pegado no se guarda; solo el pago que salió de él. Viaja cifrado en el respaldo (6j) como cualquier pago. Si Wilmer eligiera el buzón en el servidor, el spec 6j y el texto «Nosotros no la podemos abrir» dejan de ser ciertos y hay que reescribirlos.

**Costo:** sin un plan contra el código no doy horas (regla del 3 oct). Orden de magnitud, mío y sin plan: el botón «Pegar» y la lista «Por confirmar» son días con pruebas; el lector de formatos por banco depende de tener las muestras; el atajo de iPhone y el Share Target de Android son chicos en código y grandes en pruebas en teléfonos reales.

---

## 6. Lo que decide todo: tres pruebas de 3 minutos en tu iPhone (y tres que piden algo más)

Antes de diseñar nada, estas pruebas (A2 §7 y `capturas-wilmer/A-mecanismo.md` §7), con captura de cada una. **Las 1, 2 y 4 son 3 minutos y se pueden hacer ya.** La 3 pide pagar algo con Apple Pay; la 5 pide una página de prueba aparte que **todavía no existe** (hay que construirla, nunca en tu enlace) y solo sirve si la 2 da «sí»; la 6 es mirar finerd con calma. **Ojo con los toques:** hoy «Ya pagué» ya son 2 toques (la hoja viene llena; «Anotar el pago»), contando el de confirmar de esa hoja, no el de los caminos nuevos; ninguno de estos caminos ahorra toques, lo que traen es el monto real, la fecha y los pagos que no son la cuota.
1. Ajustes → General → Información: **versión de iOS**.
2. Atajos → + → acción «Abrir app» → ¿aparece **Homecoming** en la lista? Si sí, ▶: ¿abre la app instalada o Safari?
3. Después de pagar algo con Apple Pay con tu tarjeta tica: Wallet → la tarjeta → ¿sale comercio y monto?
4. Atajos → Automatización → + (en iOS 27, según la guía: abrir o crear un atajo → Editar → Automatización): ¿aparece «Transacción»? ¿«Notificación»? (solo iOS 27) ¿«Mensaje» con remitente 7070-1222? ¿Cuáles dejan correr sin preguntar? (la guía no pone «Notificación» en esa lista)
5. Un atajo «Texto: ₡5.000 Prueba → Copiar al portapapeles → Abrir app Homecoming»: en la app (en una página de prueba aparte, no en tu enlace), ¿sale el globito «Pegar»?
6. En finerd (ya la tenés instalada): More → Apple Wallet, la lista de automatizaciones, la automatización abierta y las acciones del atajo: qué disparador usa, si dice «Ejecutar de inmediato», si manda correo, llama una acción de finerd o hace una petición a una URL.

Si el paso 2 falla, no hay camino sin servidor en iPhone y la decisión es: buzón (rompe 6j), app nativa (plata y tiempo) o quedarse con «Pegar».

---

## Fuentes evaluadas

Las de A1–A4 y de `capturas-wilmer/A-mecanismo.md`, ya evaluadas allí, más las que abrí yo:
1. **webkit.org**, entradas 15865 (Safari 18: «Now, when a user clicks a link, if it matches the scope of a web app, that link will open in the web app»: solo macOS Sequoia), 13878 y 13966 (iOS 16.4: web apps con identidad propia, Enfoques, varias copias) y 17333 (Safari 26: todo sitio agregado abre como web app). Equipo de WebKit de Apple; primarias; muestran lo bueno. Abiertas.
2. **developer.apple.com**, sesión WWDC26 310 «What's new in Shortcuts» (transcripción): «the notification automation, which runs when a notification is received from a specific app», con filtro por palabra. Primaria. Abierta. Ojo: la transcripción dice «In iOS 26, Automations are easier to discover…»; la prensa y finerd hablan de iOS 27. La guía de Atajos lo cierra: «Notification» está en la de iOS 27 y no en la de iOS 26 [V, A2-apple-verificado.md].
3. **developer.apple.com/forums**, hilo 758053 (Transacción deja de andar en iOS 18; sin respuesta de Apple). Usuarios; abierto.
4. **Las cuatro capturas de la App Store que mandó Wilmer** (5 oct). Marketing de finerd; primarias de lo que finerd dice. Vistas.
5. **`servidor/boveda.mjs` y spec 6j**. Internas. Leídas: la bóveda solo acepta paquetes cerrados (`ct`, `iv`).
6. **`copia/app/sw.js` (v7.55)**: navegación red primero con la URL completa. Leído.
7. **Guía de uso de Atajos** (support.apple.com/guide/shortcuts; Apple). Primaria. Leída el 6 oct (ver `A2-apple-verificado.md`). Sostiene los [V guía]. Explica cómo usar, no qué falla.
8. **Ayuda de Google Play y de Mensajes de Google** (support.google.com; Google). Primaria. Leída el 6 oct (ver `A3-google-verificado.md`; «Reenviar» y «Copiar»: support.google.com/messages/answer/17499346). Sostiene lo de Play y de Mensajes.

## Hosts bloqueados
support.apple.com (abierto después; ver A2-apple-verificado.md), discussions.apple.com (hilos con «Security Verification»), bugs.webkit.org, community.glideapps.com, walletpalapp.github.io, matthewcassinelli.com, macstories, 9to5mac, ayuda.baccredomatic.com, tasker, macrodroid (lista completa en A2, A3 y A4). support.google.com se abrió el 6 oct: lo verificado está en `A3-google-verificado.md`.

## Lo que no sé
- Si «Abrir app» abre la web app instalada (una sola fuente, sin prueba; la guía de Apple no lo dice).
- Si los bancos ticos mandan comercio y monto a Wallet, y cómo escriben los colones.
- Qué ve la persona al pegar en Safari 27 (globito o alerta).
- El texto de cualquier SMS de banco tico.
- Qué disparador y qué acciones usa el atajo listo de finerd (lo cierra una captura de Wilmer).
- Si Netlify guarda la consulta de la URL en algún registro.
- Si Google Mensajes deja compartir un SMS a otra app (la ayuda solo trae «Reenviar» a contactos y «Copiar»).
- Si Play cuenta un plan de deudas como «productos y servicios financieros» (cuenta de organización).
- Todo lo de iPhone y Android: no comprobado en un teléfono.

## Cómo llegué aquí
- **Supuestos:** que las promesas del producto (todo en el teléfono, respaldo que no se puede abrir, sin cuentas) pesan más que la comodidad de cero toques; por eso el buzón y el correo quedan como decisión de Wilmer y no como recomendación. Que Wilmer quiere la idea («lo aburrido lo hace la app»), no el mecanismo exacto de finerd.
- **Qué pesé más:** las fuentes de Apple y WebKit que abrieron (deciden qué puede una PWA), los reglamentos del BCCR y la muestra real de BAC (deciden qué se puede leer), y los escépticos: donde refutaron, mandan ellos.
- **Dudas:** el camino recomendado descansa en «Abrir app» con una sola fuente sin prueba. Si falla en tu iPhone, el frente A cambia de respuesta. La numeración iOS 26/27 del disparador de notificación la cerró después la guía de Atajos: iOS 27.
- **Sesgos:** quería un camino que funcione; lo compensé diciendo «tres toques (cuatro si hay que elegir la deuda), no cero» y poniendo primero la prueba que lo puede tumbar. Mis fuentes sobre Atajos eran resúmenes porque Apple bloqueaba su soporte desde aquí; después se leyó la guía oficial (A2-apple-verificado.md).
- **Skills:** ninguno aplicaba a este informe (archivo en el repo, sin gráfico ni página). Este informe lo revisa `revisor-entrega` antes de llegar a Wilmer (regla 12), junto con la síntesis.
