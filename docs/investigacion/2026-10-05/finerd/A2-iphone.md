# A2 · iPhone: cómo anota finerd los pagos solo, y qué puede hacer Homecoming

5 oct 2026. Solo investigación: no toca la app. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**No comprobado en iPhone:** nada de este informe se probó en un iPhone. La lista del final (§7) es la única forma de cerrar lo [NV].

---

## 0. En corto

*Corregido el 5 oct con el veredicto del escéptico (`escepticos/A2-iphone.md`): «finerd no lee nada solo» acotado a avisos y SMS en iPhone; «Abrir app» con web apps es una sola fuente sin prueba; tres toques contando el de confirmar (cuatro si hay que elegir la deuda); Popular débito solo Visa; sin muestras del SMS de BAC; FinanceKit en Reino Unido; App Intents como posibilidad.*

*Verificado el 6 oct con fuentes que Wilmer abrió (A2-apple-verificado.md): 23 cambios.*

1. **En iPhone, finerd no lee avisos ni SMS por su cuenta** (los bancos sí los conecta por Plaid o Salt Edge, fuera de Costa Rica). Para Apple Pay y avisos usa dos disparadores de la app Atajos que arma la persona: «Transacción» (pagar con Apple Pay) y, desde iOS 27, «Notificación» (aviso de la app del banco). El atajo le pasa el dato a la app de finerd. Hasta la 1.24.0 (26 set 2026) lo mandaba **por correo**, también en iOS 27; en iOS 26 probablemente sigue así [I]. Es función de Pro y la app pide iOS 26.0 o más [V]. [V notas de versión; mecanismo exacto I]
2. **finerd manda el texto crudo del aviso o SMS del banco a OpenAI** para entenderlo («Raw bank email / SMS — the message, exactly as received»). [V finerd.ai/data-and-ai] Homecoming no puede hacer eso sin romper «todo vive en tu teléfono».
3. **Para una PWA el problema no es el disparador, es la entrega.** Atajos puede detectar el pago, pero no puede escribir en el `localStorage` de la web app instalada. «Abrir direcciones URL» abre Safari («Open URLs takes any links passed as input and opens them in Safari», guía de Atajos [V]), que tiene otro almacenamiento [V parcial]. La guía no habla de web apps.
4. **El camino que sí parece posible sin servidor:** el atajo **copia** el dato al portapapeles y **abre Homecoming** con la acción «Abrir app» (que, según **una sola fuente** —un PR de GitHub de set 2026 cuya prueba en teléfono está pendiente—, lista las web apps instaladas desde iOS 16.4 [R, sin prueba]; la guía oficial de Atajos no lo dice: [NV] hasta la prueba de Wilmer, ver A2-apple-verificado.md). En Homecoming la persona toca «Pegar» y iOS muestra su globito «Pegar»: **tres toques contando el de confirmar** (botón «Pegar», globito, confirmar; cuatro si hay que elegir la deuda), no cero. [V WebKit para el globito; R para «Abrir app»]
5. **Automático de verdad (cero toques) solo con app nativa** (App Intents) o con un servidor que vea los montos sin cifrar. Las dos cosas chocan con lo que Homecoming promete hoy o cuestan plata y una empresa.
6. **SINPE Móvil no pasa por Apple Pay** [I fuerte]. Solo entraría por el aviso de la app del banco (iOS 27) o por el SMS (disparador «Mensaje»).
7. **Configurarlo es lo difícil para el barbero:** instalar un atajo y crear una automatización son unos 10 toques en pantallas en inglés técnico. Una vez y listo, pero alguien tiene que acompañarlo.

![Camino portapapeles](imagenes/a2-camino-portapapeles.png)

¿Te sirve un camino de **tres toques por pago** contando el de confirmar (cuatro si hay que elegir la deuda; cuatro por tanda si se pegan varios juntos) si nada sale del teléfono?

---

## 1. Correcciones a lo que ya sabíamos

| Lo que decía el encargo | Lo que encontré |
|---|---|
| «1.23.1: atajo listo…»; «1.25.0: directo a finerd» | **Las versiones están corridas.** En el HTML de la App Store cada nota va **antes** de su número dentro del mismo `<li>`. El atajo listo y los avisos del banco son de la **1.23.0 (17 set 2026)**; «directo a finerd» es de la **1.24.0 (26 set 2026)**. El seguimiento de Apple Pay empezó en la **1.14.0 (28 jul 2026)**. A1 llegó a lo mismo. [V appstore.html] |
| «Abrir URL» abre Safari y la app instalada tiene `localStorage` aparte | **Se sostiene, con mejor fuente.** WebKit: «Web applications added to the home screen are not part of Safari and thus have their own counter of days of use» [V webkit.org/blog/10218]. iOS 16.4: se puede instalar la misma web app **varias veces con identidades distintas** «para varias cuentas» [V webkit.org/blog/13878], cosa que exige almacenamiento separado [I fuerte]. Que «Abrir URL» mande a Safari: [V] guía de Atajos («Open URLs takes any links passed as input and opens them in Safari»). La guía no menciona web apps. El bug WebKit 181849 sigue sin abrir (bugs.webkit.org bloqueado). |
| iOS 26: todo sitio agregado abre como web app | **Confirmado** [V webkit.org/blog/17333]: «By default, every website added to the Home Screen opens as a web app». No dice nada de enlaces ni de Atajos. |
| `webapp://` abre la web app instalada pero ignora la ruta y la consulta | **Sin fuente primaria.** Solo foros de Glide [R] (bloqueado). Unos dicen que abre; otros, «Safari cannot open the page because the address is invalid». Ni Apple ni WebKit lo documentan [I: no aparece en las notas de Safari 16.4, 17, 26 ni 27, que sí leí]. [NV] |
| iOS 27 agregó el disparador «Notificación» | **Confirmado** [V]: la guía de Atajos para iOS 27 (en inglés) trae «The Notification trigger…» con app y filtro por Message, Subtitle o Title; la de iOS 26 no. Ojo: la guía no lo pone entre las automatizaciones que corren sin preguntar. Concuerdan el título de la guía de Apple «Add automations… /ios/27» y la de «Event triggers» en el buscador, MacStories, 9to5Mac, TWiT y Beard.fm [R todos, bloqueados]. Y la nota de finerd 1.23.0 (bank notifications en iOS 27) [V] lo apoya de forma independiente. |

**Qué iOS tiene Wilmer:** el repo dice **iPhone 17 Pro Max** con la app instalada [V BITACORA, líneas 538 y 1685]. La versión de iOS **no está anotada** en ningún lado [V grep]. El 17 salió con iOS 26 [I]; iOS 27 salió el 14 set 2026 [R]. Si no actualizó, no tiene el disparador «Notificación». [NV]

---

## 2. Disparador «Transacción» (Wallet / Apple Pay)

- **Desde:** iOS 17 [V: la guía de Atajos para iOS 17.0 trae «Transaction triggers»; la de iOS 16 no]. Un hilo dice 17.4 [R Threads]; la guía no separa versiones menores.
- **Qué entrega:** la guía de Apple no lo dice. Su única opción es «When I tap: Select a card to trigger an automation whenever it's tapped» (en español, «Cuando use sin contacto») [V]. Comercio y monto con «Recibir transacción como entrada», y filtros por categoría o comercio: [R Cassinelli], sin respaldo de la guía. Moneda y tipo: [NV]. Si dispara con Apple Pay en línea o dentro de apps: [NV].
- **Puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía]:** «Transaction» está en la lista de automatizaciones que «can be run automatically», en la guía de iOS 26 y en la de iOS 27 [V]. En iOS 26 se apaga «Preguntar antes de ejecutar»; en iOS 27, Editar → Privacidad → «Allow Running When Locked» [V guía]. «Ejecutar de inmediato» no aparece en la guía [NV qué dice la pantalla]. La guía avisa: «You also may need to set individual actions to run automatically» [V].
- **Limitaciones con fuente:**
  - **Se vence esperando el dato.** «Hit timeout waiting for transaction with identifier». Wallet a veces recibe el detalle horas después y el atajo ya se rindió. Reportes de oct 2024 a feb 2026, sin respuesta de Apple; un usuario dice que pasa sobre todo con Mastercard. [V foro 765516]
  - **Se dispara también con pagos rechazados.** [V foro 765516]
  - **Dejó de andar en iOS 18 para algunos** (jun 2024 – feb 2025). [V foro 758053]
  - **A veces la automatización ni aparece** (iPhone 13, iOS 17.6.1); Apple mandó al foro de usuarios. [V foro 767596]
- **Qué pagos ve:** solo los que pasan por Apple Pay en ese iPhone [I fuerte]. **No** ve tarjeta física, SINPE Móvil, transferencias, débitos automáticos ni efectivo [I fuerte]. Con Apple Watch: [NV].
- **Clave para Costa Rica [I]:** el monto y el comercio los manda **el banco** a Wallet. Si un banco tico no manda ese detalle, el disparador se vence sin monto (es justo el error del foro 765516). Que BAC, BCR o BN lo manden: **[NV], no comprobado en iPhone.** Se ve en 10 segundos: después de pagar con Apple Pay, abrí Wallet → la tarjeta → ¿aparece el monto y el comercio?
- **Bancos ticos en Apple Pay:**
  - Banco Popular: crédito Visa y Mastercard, débito solo Visa, desde su app («Afiliar a Apple Pay») o desde Wallet. [V bancopopular.fi.cr]
  - BAC, BCR, Promerica y Scotiabank desde nov 2021 [R Observador, Delfino, Monumental].
  - Lista de Apple (support.apple.com/es-lamr/109524, publicada el 20 jul 2026) [V]: Banco BCT, Banco de Costa Rica, Banco Nacional, Banco Popular, Promerica, Coopecaja, Coopenae, Credomatic de Costa Rica, Davivienda, Gente mas gente, Impesa, Pay Tech Solutions y Scotiabank de Costa Rica. Multimoney no sale con ese nombre [NV]. El Financiero (7 dic 2024) sigue con muro [R].
  - Scotiabank Costa Rica pasa a Davivienda (acuerdo de ene 2025) [R].
- **FinanceKit** (la API buena para leer Wallet): Apple Card, Apple Cash y pedidos en EE. UU.; en Reino Unido también bancos por banca abierta (2026-09-29, B15); pide cuenta de **organización** y permiso especial de Apple [V developer.apple.com/documentation/financekit]. No aplica a Costa Rica.

---

## 3. Disparador «Notificación» (iOS 27) y «Mensaje» (SMS)

**Notificación** [R todo, salvo lo marcado]:
- Se elige la **app** y «Add Filter» por **Message, Subtitle o Title** [V guía de Atajos, iOS 27, en inglés]. En iOS 27 la guía arma la automatización desde un atajo: abrir o crear un atajo → Editar → Automatización → elegir el disparador [V]. El nombre en español no está en la guía: las versiones en español para iOS 27 siguen con el texto de iOS 26 [V].
- Le pasa al atajo partes del aviso como entrada [R getfinny.app, que vende una app de gastos: sesgo].
- En la beta 1 de iOS 27 el filtro por título y mensaje estaba roto [R MacStories]. Si ya se arregló: [NV].
- **Correr sin preguntar: dudoso.** La guía de iOS 27 lista las automatizaciones que «can be run automatically» y «Notification» **no está** (sí Email, Message, Transaction y App) [V]. O pide confirmar cada vez, o la lista no está al día [I]. Varias fuentes dicen que corre callado [R]. Se cierra en el iPhone [NV].
- **¿Sirve con la app del banco?** finerd dice que sí, en general [V nota 1.23.0]. Con apps ticas (BAC, BCR, BN, Popular): [NV]. Hace falta que el banco **mande** el aviso de cada compra o SINPE: BAC dice ofrecerlo [R, baccredomatic bloqueado].
- **¿Sirve con Mensajes o Mail?** [NV]. No hallé fuente que lo diga para un lado ni para el otro.
- **Ojo:** si la persona tiene «Resumir notificaciones» o un Enfoque que calla al banco, puede fallar [I, por el consejo del foro 765516 sobre Wallet].

**Mensaje** (SMS, existe desde antes de iOS 17):
- Opciones «Sender» y «Message Contains» («Remitente» y «El mensaje contiene») [V guía de Atajos]. «Message» está en la lista de las que corren sin preguntar, en la guía de iOS 26 y en la de iOS 27 [V]; el README de `archesterr/smsledger` dice lo mismo [V de un tercero]. Lo de «todas las automatizaciones» desde iOS 17 [R Cassinelli] no calza con la guía, que da una lista cerrada [V].
- Mismo README: iOS 27 **borra los valores escritos en los «Si» de un atajo importado** («Please choose a value for each parameter»). Un atajo que regalemos se puede romper al importarlo. [V de un tercero; la guía no lo menciona] La guía ofrece «preguntas de importación» para que la persona ponga sus datos al instalar, por ejemplo el remitente [V].
- Serviría para el SMS de BAC (remitente 7070-1222 según un resumen de su ayuda, [R]; **no tenemos muestras**) y quizá para SINPE. **Nadie ha visto un SMS real de SINPE Móvil** (sigue igual). El banco **debe** avisar cada SINPE en menos de un minuto por SMS o correo (2026-09-28, prensa citando al BCCR; A4: art. 100 e del Reglamento del Sistema de Pagos). El Popular lo hace por correo [V]: ahí el disparador sería de la app de correo [NV].

---

## 4. Cómo entregarle el dato a la PWA instalada: una por una

Contexto técnico de Homecoming: un solo `index.html`, datos en `localStorage`, manifiesto `display: standalone` sin `share_target` [V copia v7.55, `manifest.webmanifest`]. La app de hoy no lee el portapapeles en ningún lado [V grep].

### (a) «Abrir URL» con `https://…/?pegar=…`
- **Veredicto: no sirve.** Abre el navegador [R], cuyo almacenamiento es otro [V parcial, §1]. El dato cae en una copia vacía de Homecoming dentro de Safari, que además se borra a los 7 días sin uso [V webkit.org/blog/10218].
- En iOS 26/27, con todo sitio agregado como web app, ¿cambió? Ninguna fuente lo dice [NV]. Probarlo cuesta un minuto (§7, paso 4).

### (b) Esquema `webapp://`
- **Veredicto: no confiable.** Sin documentación de Apple ni de WebKit. Foros: a veces abre, a veces da error, y la consulta `?pegar=` no llega [R]. Aunque abra, si no pasa la consulta, no entrega nada. [NV]
- Solo tendría sentido con la app instalada [I].

### (c) Copiar al portapapeles + «Abrir app» + tocar «Pegar» en Homecoming ← **el mejor sin servidor**
- **Cómo:** acción «Copiar al portapapeles» con monto y comercio (o el texto del aviso) → acción «Abrir app» con Homecoming. Que «Abrir app» liste las web apps instaladas desde iOS 16.4 sale de una sola fuente sin prueba [R: PR «Open the PWA, not Safari» en GitHub; github.com dio 403 al releerlo]. La guía de Atajos solo nombra «Open App» entre las acciones que «launch content in another app» y no dice nada de web apps [V: la guía no lo dice]. [NV] hasta la prueba de Wilmer. En Homecoming, un botón «Pegar lo del banco» llama a `navigator.clipboard.readText()`.
- **Qué hace iOS [V webkit.org/blog/10855, de 2020; si sigue igual en Safari 27: NV]:** leer el portapapeles sin un toque falla de una. Con un toque, si el texto no lo escribió la misma página, iOS muestra un **globito con una sola opción, «Pegar»**. Si se toca cualquier otra cosa, se cancela. Así que son **dos toques** para pegar (el botón y el globito) y **tres** con el de confirmar. Safari 27 cambió cómo pide ese acceso («request paste access asynchronously») [V webkit.org/blog/18325]; si cambia lo que ve la persona: [NV].
- **¿Sale el aviso «Homecoming pegó desde Atajos»?** Desde iOS 16 las apps que pegan por código piden **permiso** con una alerta [V developer.apple.com/documentation/uikit/uipastecontrol]. El globito de WebKit es un pegado que la persona elige, así que probablemente no sale ese aviso [I]. [NV, no comprobado en iPhone]
- **Variante mejor:** el atajo **agrega** cada pago a un archivo en iCloud Drive (cola). Un segundo atajo, «Anotar mis pagos» (ícono en la pantalla de inicio o botón de acción), copia la cola entera, la vacía y abre Homecoming. Así son cuatro toques **por tanda** contando el de confirmar (el ícono del atajo, «Pegar», el globito, confirmar) [I], no por pago, y no se pierde nada si la persona copió otra cosa en el medio [I]. Lo usa `smsledger` con su cola en iCloud [V de un tercero].
- **Riesgos:**
  - Abrir Homecoming en la caja del súper, justo después de pagar, molesta [I]. Por eso la cola es mejor.
  - Si la persona copia otra cosa antes de abrir Homecoming, se pierde ese pago (sin cola) [I].
  - El portapapeles lo pueden leer otras apps (con aviso) [I]. Pasa a otros aparatos por Handoff, salvo que el atajo use la opción «Local Only» de «Copiar al portapapeles»; con «Expire At» se borra solo a la hora fijada [V guía de Atajos].
- **Privacidad:** nada sale del teléfono. Cumple «todo vive en el teléfono» y no toca 6j (el pago anotado se respalda cifrado como cualquier otro).
- **Robustez:** con «Transacción», los campos vienen sueltos (monto, comercio): robusto. Con «Notificación» o «Mensaje» viene texto libre: Homecoming tiene que reconocer el formato de cada banco en JavaScript (sin `(?<`, regla 5). Si el banco cambia el texto, falla; la app debe mostrar «No entendí este aviso: escribí el monto» en vez de anotar mal [I].
- **Para el barbero:** una vez instalar el atajo y crear la automatización (§7, pasos 2 y 3). Después, tres toques por pago contando el de confirmar (cuatro si hay que elegir la deuda), o cuatro por tanda.

### (d) «Obtener contenido de URL» (POST a un servidor: un «buzón»)
- **Qué guarda hoy la bóveda** [V `servidor/boveda.mjs`]: `v/<id>` con huella SHA-256 de la contraseña, versión y paquete cerrado (`ct`, `iv`); `p/<id>` con un código cerrado que vence en 10 min y se lee una vez. Solo acepta cuerpos con `ct` e `iv`. **No hay ningún lugar para texto abierto.**
- **Un buzón implicaría:** una ruta nueva (por ejemplo `b/<id>`) que acepte texto **sin cifrar** desde el atajo, con un token metido en el atajo; Homecoming lo pide al abrir y lo borra.
- **Atajos no tiene AES.** Tiene «Codificar en Base64» [R] y «Generar hash» [R]. Base64 no es cifrado: cualquiera lo lee. Un hash no sirve: los montos son pocos y se adivinan probando [I].
- **Veredicto: choca con 6j.** 6j dice: «El servidor guarda solo: el paquete cerrado… No guarda correo, nombre ni nada legible» y «Nosotros no la podemos abrir» [V spec 6j]. El buzón vería comercio, monto, hora y la IP de cada compra. Ganaría que Homecoming los anote al abrir **sin tocar «Pegar»**, pero igual hay que abrir la app. Sería una decisión tuya, con texto propio que lo diga.

### (e) Mandar un correo (lo que hacía finerd antes de iOS 27)
- «Enviar correo» puede salir sin mostrar la hoja de redactar [R]. finerd lo mandaba a una dirección propia y su servidor lo leía (con IA) [V nota 1.24.0 + data-and-ai; I el detalle].
- **Veredicto: no sirve.** Homecoming no tiene servidor de correo ni cuentas, y el correo lo vería Apple Mail, el proveedor y nosotros. Rompe «todo vive en el teléfono».

### (f) Guardar en iCloud Drive / Notas / Recordatorios y que la PWA lo lea
- Una PWA en Safari no puede leer un archivo sin que la persona lo **elija** con «Elegir archivo» cada vez [I fuerte; la API de acceso a archivos no existe en Safari, R]. Notas y Recordatorios no tienen ninguna puerta para la web [I fuerte].
- **Veredicto: no sirve solo.** Sirve como **cola** detrás de (c).

### (g) App Intents
- Es la forma oficial de que Atajos llame acciones de una app: «The Shortcuts app helps people configure workflows that include your app's actions» [V developer.apple.com/documentation/appintents]. **Solo apps nativas.** Una PWA no puede ofrecer acciones [I fuerte].
- Es una posibilidad para lo que hace finerd desde la 1.24.0 (el atajo llama una acción de su app y por eso «hay que reinstalar el atajo»); también puede ser un envío directo a su servidor: la nota solo dice «sent directly to finerd» [I].

### (h) Notificación local con el monto («Tocá para anotar»)
- Atajos tiene «Mostrar notificación»: «creates a system notification» [V guía]. Qué abre al tocarla, la guía no lo dice: sigue [R/I]. Las notificaciones de la propia PWA (Web Push) exigen servidor y no siempre abren la dirección pedida en iOS [V webkit.org/blog/13878 para el servidor; R foros 733604 y Progressier para el enlace].
- **Veredicto: no ayuda.** Lo útil es «Abrir app» de (c). `webapp://` desde una notificación: [NV].

---

## 5. App nativa o envoltura (Capacitor / WKWebView)

**Qué cuesta:**
- Programa de desarrollador de Apple: **US$99 al año** [V developer.apple.com/programs/whats-included].
- Una Mac para compilar (ya estás viendo comprar una, BITACORA) [V repo].
- **Guía 4.2:** la app tiene que ir «beyond a repackaged website» [V guías, 8 jun 2026]. Una envoltura sin nada nativo corre riesgo de rechazo. Con App Intents, widgets y avisos locales, es más defendible [I].
- **Guía 5.1.1 (ix):** apps de campos regulados «such as banking and financial services» **o que piden información sensible** las tiene que publicar **una empresa**, no una persona [V guías]. Homecoming no presta servicios financieros, pero maneja deudas y salario: un revisor puede pedir cuenta de empresa [I]. Habla con el abogado antes.
- **App Clip no sirve:** «App Clip features and functionality must be included in the main app binary» [V guías]. Necesita la app completa.

**Qué gana:**
- **App Intents:** una acción «Anotar pago» (monto, comercio) que la automatización llama **sin abrir la app** y que guarda directo. Cero toques [I fuerte por la documentación].
- Avisos locales programados sin servidor (los recordatorios de pago que hoy van por `.ics`) [I].
- Botón de pegar del sistema (`UIPasteControl`) que pega sin el aviso [V documentación UIPasteControl].

**Qué pasa con las promesas:**
- «Todo vive en el teléfono» se sigue cumpliendo si la app guarda local [I].
- El respaldo cifrado 6j funciona igual: WebCrypto existe dentro de WKWebView [I].
- **Mudanza:** la envoltura tiene **su propio almacenamiento**, distinto del de la PWA instalada [I fuerte, como §1]. Pasar los datos sería con el archivo de respaldo o con el código de 6j.
- Sería una segunda app que mantener y revisar en cada versión [I].

---

## 6. Caminos en iPhone

| Camino | Qué configura la persona | Automático o toques | Qué trae (Apple Pay · SINPE · compra sin Apple Pay) | Privacidad | Robustez | Choca con las promesas | Esfuerzo en código | Marca |
|---|---|---|---|---|---|---|---|---|
| **A mano (hoy)** | Nada | Escribe monto | Todo, si se acuerda | Total | Total | No | Ya está | [V] |
| **«Abrir URL» `?pegar=`** | Atajo + automatización | — | Nada útil: cae en Safari | — | Nula | — | — | [R] |
| **`webapp://?pegar=`** | Atajo + automatización | — | Nada si se pierde la consulta | — | Desconocida | No | Poco | [NV] |
| **Portapapeles + «Abrir app» (por pago)** | Atajo + automatización «Transacción» | 3 toques por pago contando el de confirmar (4 si hay que elegir la deuda); la app puede abrirse sola al pagar (hay que activarlo en el atajo, y quizá también cada acción) [V guía] | Apple Pay sí (si el banco manda el detalle) · SINPE no · física no | Nada sale del teléfono | Media: depende de Wallet; vencimientos de espera | No | Bajo: botón «Pegar» + leer 3 campos | [R]/[NV] |
| **Portapapeles con cola en iCloud** | Atajo + automatización + atajo «Anotar mis pagos» | 4 por tanda contando el de confirmar (ícono del atajo, «Pegar», globito, confirmar) [I] | Igual que arriba; con «Notificación» o «Mensaje», también SINPE y tarjeta física si el banco avisa | Nada sale del teléfono (iCloud de la persona) | Media; con texto libre, baja si el banco cambia el formato | No | Medio: lector de formatos por banco, sin lookbehind | [I]/[NV] |
| **Aviso del banco (iOS 27) + cola** | Igual, con disparador «Notificación» y filtro | 4 por tanda contando el de confirmar, más uno por aviso si iOS pide confirmar (la guía no pone «Notificación» entre las que corren sin preguntar) | Lo que el banco avise: compras con cualquier tarjeta del banco y quizá SINPE | Nada sale del teléfono | Baja-media: texto libre, beta con filtros rotos | No | Medio | [R]/[NV] |
| **SMS (disparador «Mensaje») + cola** | Igual, con remitente 7070-1222 y frase | 4 por tanda contando el de confirmar | Lo que el banco mande por SMS (BAC según su ayuda [R]; SINPE sin muestra) | Nada sale del teléfono | Baja-media: texto libre | No | Medio | [V tercero el disparador]/[R]/[NV] |
| **Buzón en el servidor** | Atajo con token + automatización | Abrir la app, 0 toques extra | Igual que el disparador elegido | **El servidor ve monto, comercio, hora, IP** | Media | **Sí, con 6j** | Medio-alto: ruta nueva, tokens, borrado | [I] |
| **Correo** | Atajo + automatización + servidor de correo | 0 toques | Igual | Lo ven proveedor de correo y servidor | Media | **Sí** | Alto | [I] |
| **App nativa (App Intents)** | Instalar app + automatización (o atajo listo) | **0 toques** | Igual que el disparador elegido | Local | Alta en la entrega | No, si guarda local | Muy alto: US$99/año, Mac, revisión, ¿empresa?, mudanza de datos | [V costos]/[I] |

**Mi lectura [I]:** para la beta, nada de esto. Ojo: la síntesis del 2026-09-29 concluyó que el Atajo «no es para este público»; lo que cambia aquí es que el atajo ya no abre una URL (refutado) sino que copia y abre la app, y que finerd demostró que un atajo listo para instalar se puede repartir; sigue siendo para quien lo configure con ayuda. Para después, el único camino que respeta las promesas y se puede hacer en la PWA es **portapapeles con cola**. Antes de diseñarlo hay que cerrar en tu iPhone los pasos de abajo. Si «Abrir app» no abre la web app, o Wallet no trae montos de bancos ticos, el camino se cae entero.

---

## 7. Para probar en el iPhone de Wilmer en 5 minutos

Antes: Ajustes → General → Información → **Versión de iOS**. Anotala (decide si tenés «Notificación»).

1. **¿Wallet trae el monto?** Pagá algo con Apple Pay con tu tarjeta tica. Abrí Wallet → la tarjeta. ¿Sale el comercio y el monto? Captura.
2. **¿«Abrir app» abre Homecoming instalada?** Atajos → **+** → buscá «Abrir app» → tocá «App». ¿Aparece **Homecoming** en la lista? Si sí, elegila, tocá ▶. ¿Abre la app instalada (sin barra de Safari) o Safari?
3. **¿Existe «Transacción»?** Atajos → Automatización → **+** (en iOS 27, según la guía: abrir o crear un atajo → Editar → Automatización). ¿Aparece «Wallet» o «Transacción»? Entrá: ¿te deja elegir tu tarjeta y «Ejecutar de inmediato»? (No hace falta guardarla.)
4. **¿«Abrir URL» sigue yendo a Safari?** Atajo nuevo: «Abrir URL» con la dirección de tu enlace de Homecoming instalado + `?x=1`. ▶. ¿Abre Safari o la app instalada?
5. **¿`webapp://` existe?** Igual que el 4, pero con `webapp://` + la dirección sin `https://`. ¿Abre la app, Safari o da error?
6. **¿Existe «Notificación»?** (solo iOS 27) Abrí o creá un atajo → Editar → Automatización → ¿aparece «Notificación»? Elegí la app de tu banco. ¿Sale el filtro con Título / Subtítulo / Mensaje? ¿Te deja correrla sin preguntar? (la guía no la pone en esa lista)
7. **¿Hay «Mensaje»?** Automatización → **+** (en iOS 27: atajo → Editar → Automatización) → «Mensaje» → ¿te deja elegir el remitente 7070-1222 (o el de tu banco) y que corra sin preguntar? Anotá el nombre exacto del interruptor.
8. **¿Cómo se ve el globito?** (solo si el paso 2 dio «sí»; necesita una página de prueba que yo haría aparte, no en tu enlace.) Atajo: «Texto» `₡5.000 Prueba` → «Copiar al portapapeles» → «Abrir app» Homecoming. En la página de prueba, tocar «Pegar»: ¿sale el globito «Pegar»? ¿Sale algún aviso de Atajos?

Mandá captura o grabación de cada paso. Con eso se cierran casi todos los [NV].

---

## Fuentes evaluadas

1. **App Store, ficha e historial de finerd** (apps.apple.com, publica Apple con texto de finerd Inc.). Primaria para lo que finerd dice de sí misma; sesgo de vendedor. Abierta (copia local `appstore.html`). Usé la estructura HTML para fechar las notas.
2. **finerd.ai/data-and-ai** (finerd). Primaria sobre qué datos manda a OpenAI. Sesgo: le conviene verse transparente. Abierta (copia local).
3. **Foros de desarrolladores de Apple, hilos 758053, 765516, 767596, 705889** (developer.apple.com; los escriben usuarios y desarrolladores, Apple modera). Primaria de reportes reales, no de Apple; sin respuesta de ingenieros salvo DTS en 767596 que remite a soporte. Abiertos.
4. **Blog de WebKit**: 10218 (ITP y web apps de la pantalla de inicio, 2020), 13878 (Web Push e iOS 16.4, feb 2023), 13966 (Safari 16.4), 14445 (Safari 17), 14403 (política de almacenamiento), 10855 (portapapeles), 17333 (Safari 26), 17967 y 18325 (Safari 27 beta y final, 17 set 2026). Lo publica el equipo de WebKit de Apple: primaria; sesgo de mostrar lo bueno, no habla de Atajos. Abiertas y buscadas por palabra.
5. **Guías de revisión de la App Store** (developer.apple.com, 8 jun 2026). Primaria. Abierta.
6. **Programa de desarrolladores, precio** (developer.apple.com/programs/whats-included). Primaria. Abierta.
7. **Documentación de Apple: App Intents, FinanceKit, UIPasteControl** (developer.apple.com, JSON de la documentación). Primaria. Abierta.
8. **Banco Popular, «Billetera Digital en Apple»** (bancopopular.fi.cr). Primaria para ese banco. Abierta.
9. **README de `archesterr/smsledger`** (raw.githubusercontent.com; proyecto personal). Uso real de «Mensaje» y de colas en iCloud; no es Apple. Secundaria con detalle técnico. Abierta.
10. **El Financiero, 7 dic 2024** (La Nación S.A.). Prensa seria; muro de pago, no vi la lista. Solo el encabezado.
11. **Observador, Delfino, Monumental, Pulso Capital (2021)**. Prensa tica sobre el lanzamiento de Apple Pay. Solo resumen [R].
12. **Guía de uso de Atajos de Apple** (support.apple.com). Primaria. Leída entera después de que se abrió el host: ver A2-apple-verificado.md.
13. **MacStories (reseña iOS 27), 9to5Mac, TWiT, Beard.fm, Gadget Hacks, Geeky Gadgets, iGeeksBlog**. Prensa y blogs de Apple; buenos en general, a veces copian notas de prensa. Bloqueados: [R].
14. **getfinny.app, skwad.app, Spent, CashJot, walletpalapp** (blogs de apps de gastos). Sesgo: venden lo mismo. Bloqueados: [R].
15. **Glide Community, PR «Open the PWA, not Safari» de ErikHardin/Trips, Progressier, foros 733604**. Desarrolladores contando lo que vieron; sin respaldo de Apple. Bloqueados o no abiertos: [R].
16. **Matthew Cassinelli, AppleInsider, Graham Haley** (Transacción en iOS 17). Cassinelli trabajó en Atajos; fiable. Bloqueados: [R].
17. **Repo de Homecoming**: `servidor/boveda.mjs`, spec 6j, BITACORA, `6-apps-y-precios.md` §2.4, copia v7.55 (`manifest.webmanifest`, `index.html` sin la línea WEBP). Primaria interna. Abiertos.

## Hosts bloqueados

support.apple.com (abierto después; ver A2-apple-verificado.md) · www.apple.com · discussions.apple.com (la portada abre; hilos y buscador piden «Security Verification») · bugs.webkit.org · www.macstories.net · 9to5mac.com · twit.tv · wiki.beard.fm · apple.gadgethacks.com · www.geeky-gadgets.com · www.igeeksblog.com · www.ithinkdiff.com · www.apfelpatient.com · tech.yahoo.com · macmost.com · matthewcassinelli.com · appleinsider.com · grahamhaley.co.uk · getfinny.app · skwad.app · techtiff.substack.com · walletpalapp.github.io · community.glideapps.com · www.derekseaman.com · mjtsai.com · www.heise.de · www.idownloadblog.com · initialcharge.net · www.monterail.com · www.mobiloud.com · technofino.in · observador.cr · ayuda.baccredomatic.com · api.github.com (pide add_repo; no lo usé). raw.githubusercontent.com sí respondió.

## Lo que no sé

- Si «Abrir app» de Atajos abre de verdad la web app instalada en iOS 26/27. [NV, no comprobado en iPhone]
- Si los bancos ticos mandan monto y comercio a Wallet. [NV]
- Qué versión de iOS tiene Wilmer.
- Qué datos exactos entrega «Notificación», si filtra bien fuera de la beta, y si sirve con Mensajes o Mail. [NV]
- Si BAC, BCR, BN y Popular mandan aviso de la app por cada compra y por cada SINPE, y con qué texto. [NV]
- Si sale algún aviso del sistema al pegar con el globito en una web app instalada. [NV]
- Si iOS 27 permite que un atajo listo traiga la automatización armada (finerd dice «ready-made shortcut»; puede que la persona igual cree la automatización). La guía de iOS 27 dice que la automatización va dentro del atajo y que al sincronizar llega apagada [V]; si viaja al compartir, no lo dice [NV].
- Cómo exactamente entrega finerd el dato desde la 1.24.0 (App Intent, supongo). [I]
- No pasé este informe por `revisor-entrega` (regla 12); queda para el cierre del workflow.

## Cómo llegué aquí

- **Supuestos:** que lo que dice WebKit sobre web apps «not part of Safari» y sobre varias instalaciones implica almacenamiento separado en iOS 26/27; que «Abrir app» con web apps (iOS 16.4) sigue igual; que SINPE Móvil no toca Apple Pay porque es una transferencia desde la app del banco.
- **Qué pesé más:** las fuentes de Apple y WebKit que pude abrir, y el texto de finerd (es la única prueba primaria de que el disparador por avisos existe en iOS 27). Pesé mucho las promesas de Homecoming (6j, «todo vive en el teléfono»): por eso descarté el buzón y el correo aunque son lo más automático.
- **Dudas:** casi todo lo de Atajos venía de resúmenes del buscador porque support.apple.com estaba bloqueado; después se leyó la guía oficial (A2-apple-verificado.md), que confirma «Notificación» y «Abrir direcciones URL → Safari», no dice nada de «Abrir app» con web apps ni de qué entrega «Transacción». El camino recomendado depende de dos cosas sin comprobar (paso 1 y 2 de §7). Si fallan, no hay camino sin servidor en iPhone.
- **Sesgos posibles:** quería encontrar un camino que funcione (Wilmer lo quiere mucho); lo compensé marcando [NV] y diciendo que son tres toques contando el de confirmar (cuatro si hay que elegir la deuda), no cero. Muchas fuentes secundarias son blogs de apps de gastos que venden esto mismo. Mi conocimiento llega a junio 2026: de iOS 27 sé solo lo que leí hoy.
- **Skills:** ninguno aplicaba de lleno (es un informe en archivo, no una página ni un gráfico). No usé `dataviz` ni `artifact-design`: el esquema es un diagrama simple hecho con Pillow, no arte (regla 8 habla de ilustraciones).
