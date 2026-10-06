# S4 · Avisos push de la app

6 oct 2026 (UTC; noche del 5 en Costa Rica). Frente S4 de «el app va a tener que tener un servidor». Avisos de Web Push para «Llegó un pago, confirmalo» y «¿Ya pagaste la tarjeta?». Diseño para la opción (b) y qué cambia con (c). No se tocó `app/`, `servidor/`, `netlify/`, `pruebas/` ni el spec. Marcas: [V] leído en la fuente o comprobado con un prototipo que corrí (digo cuál) · [R] resumen del buscador · [I] inferencia · [NV] no verificado. **No comprobado en iPhone, en Safari de iPhone, en Android, ni contra Apple (APNs), Google (FCM) o Netlify de verdad.**

## Resumen en 8 líneas

1. **Funciona en los dos sistemas, con límites.** iPhone: solo con la app instalada en la pantalla de inicio, iOS 16.4 o más, y permiso pedido desde un toque [V WebKit 13878, Apple]. Android: Chrome, instalada o no [V MDN, ayuda de Chrome].
2. **Sin botones en iPhone:** el aviso solo se toca (`actions` no existe en Safari [V MDN]). En Android Chrome sí hay botones [V MDN]. El diseño no los necesita: tocar abre la app y la app arma la pregunta.
3. **Qué abre el toque:** en iOS 18.4+ el aviso «declarativo» trae su dirección (`navigate`) y la abre el sistema [V WebKit 16535]. Antes, abrir la dirección exacta tuvo fallas reportadas [R foros 2023]. Por eso la app no depende de la dirección: al abrir, pide lo pendiente.
4. **Corrección a A5 §2:** dice que «en iOS no siempre abre la dirección exacta [V WebKit 13878]». Leí 13878 entero y no lo dice; hay reportes de foros [R] y el diseño de 18.4 [V]. Queda por corregir en A5 (no lo toqué: mi frente escribe solo este archivo).
5. **Privacidad con (b), con prototipo:** (i) aviso sin datos y (ii) texto armado por el service worker con datos del teléfono dejan al servidor sin deudas ni montos. (iii) cifrar de antemano **es viable** [V Node 22, Chromium 141 y WebKit 26.6 de Playwright; `http_ece` y `web-push` como lectores], pero **no aporta más que (ii)**. Recomiendo (i) para «Llegó un pago» y (ii) para «¿Ya pagaste?»; (iii) queda como mejora.
6. **A la hora:** función programada de Netlify (cron en UTC; Costa Rica es UTC−6 [V tzdata], 8 a. m. = 14:00 UTC). Hay reportes de corridas dobles y de funciones que dejan de correr [R foros]: el envío es **repetible** y con ventana de gracia [V prototipo].
7. **El fruto no es seguro** [NV para Homecoming]: avisos de web con permiso en frío rondan 5–10 % [R, vendedores]. Chrome de Android retira el permiso si no visitás el sitio en un tiempo [V ayuda de Chrome]. El calendario (.ics, ya en la app) no pide permiso y sigue.
8. **El spec primero** (regla 1): 6e9 dice que push «no entra», y 6j tiene que sumar a lo que ve el servidor la dirección del push y los días de aviso.

## 1. Qué exige cada sistema

| Punto | iPhone | Android (Chrome) |
|---|---|---|
| Dónde corre | Solo app **en la pantalla de inicio** y manifiesto con `display` no por defecto; en Safari común `Notification` ni existe [V MDN]. Desde 16.4 [V WebKit 13878]. El manifiesto de Homecoming ya dice `standalone` [V repo] | Pestaña o instalada, desde Chrome 42 [V MDN] |
| Permiso | Solo «como respuesta a una interacción directa», por ejemplo un botón; iOS muestra su pregunta [V WebKit 13878]. `subscribe` en el mismo manejador del toque [V Apple] | Pregunta de Chrome; con «mensajes más callados» solo sale un aviso bajo la barra [V ayuda de Chrome] |
| Servicio de push | APNs, sin cuenta de desarrollador; permitir `*.push.apple.com` si se limita la salida [V Apple] | FCM [I; no lo abrí] |
| Aviso silencioso | **No existe.** «Safari revoca el permiso» si no se muestra algo al recibir [V Apple]; también antes de 18.4 [V WebKit 12945] | Chrome pone un aviso genérico [I; no lo abrí] |
| Botones | **No.** `actions` y `maxActions`: Safari «false» [V MDN BCD]; un foro (2023) cuenta que solo sale «View» [R] | **Sí**, Chrome 53 [V MDN BCD]; cuántos: [NV] |
| Al tocar | iOS 18.4+: el sistema navega a `navigate` [V WebKit 16535]. Camino viejo (`notificationclick` + `openWindow`): reportes de que abre la dirección de inicio, sobre todo con la app cerrada [R foros Apple y firebase-js-sdk #7698, iOS 16.4–16.6]; si 18.4+ lo arregló: [NV] | `openWindow` desde Chrome 40 [V MDN BCD]; sin reportes leídos [NV] |
| Insignia del ícono | `setAppBadge` desde 16.4, con el permiso de avisos, y **se puede cambiar desde el service worker al recibir un push** [V WebKit 13878]; el declarativo trae `app_badge` [V WebKit 16535] | `setAppBadge` en Chrome de Android: «false» [V MDN BCD] |
| Silencios y duración | Foco «retrasa la entrega»; Resumen programado; «Mostrar vistas previas» siempre/desbloqueado/nunca [V guía de iPhone]. «Time Sensitive» solo «si la app lo soporta»: web app, [NV]. `TTL` hasta 30 días y cantidad guardada limitada [V Apple] | Silenciar; permiso retirado por abuso o por no visitar el sitio [V ayuda de Chrome]. `Urgency: high` pide entrega ya [V web.dev] |

**Lo que no depende de nada de esto:** si el aviso no sale o no abre la dirección, la app igual, al abrirse, pide al servidor lo pendiente (S1). El push avisa; no es el canal.

## 2. Las dos clases de aviso y qué ve el servidor

**A. «Llegó un pago, confirmalo».** Lo dispara un depósito en el buzón (S1). El servidor ya sabe que llegó algo. El texto puede ser fijo («Llegó algo por confirmar»). **No le cuenta nada nuevo al servidor.**

**B. «¿Ya pagaste la tarjeta BAC? ₡45 000».** Lo dispara una fecha. El servidor tiene que saber a quién avisar y cuándo; hoy solo guarda paquetes cerrados (6j).

| | (i) Aviso vacío | (ii) El service worker arma el texto | (iii) El teléfono cierra el texto de antemano |
|---|---|---|---|
| Servidor guarda | Dirección del push y horas de envío | Igual | Igual **más** bytes cerrados por aviso (hasta 4 096) |
| Ve del contenido | Nada | Nada | Nada: no recibe `p256dh` ni `auth` [V prototipo] |
| Se le escapa igual | Hora, cantidad, dirección (Apple o Google), IP al registrar, patrón de días | Igual | Igual **más el tamaño** (se tapa con relleno [V prototipo]) |
| Texto | Fijo en la app | Del teléfono, al recibir: **fresco** | Del teléfono, al armar la cola: **viejo** hasta que la app la vuelva a subir |
| Pide en la app | 2 manejadores en `sw.js` | Eso **más** un espejo en IndexedDB (el service worker no ve `localStorage` [V prototipo: `typeof localStorage` = `undefined`]) | Módulo de cifrado (53 líneas), subir la cola en cada cambio, rehacerla si la suscripción cambia |
| Si iOS borra datos del sitio | Sin service worker no hay aviso (antes de 18.4) | Igual; sin espejo sale el texto fijo [V prototipo] | Igual; en 18.4+ el declarativo se muestra solo [V WebKit 16535] |
| Veredicto | Clase A | **Clase B** | Viable; no hace falta al inicio |

Tres cosas que importan:

- **Apple y Google tampoco ven el texto en ninguna forma:** el cuerpo del push siempre va cifrado para la suscripción [V Apple: «build and encrypt the payload»; web.dev]. La diferencia entre las tres formas es solo **qué ve nuestro servidor**.
- **No se puede callar un aviso.** Con la tarjeta ya pagada en la app, el service worker igual muestra algo [V Apple; prototipo: sale el texto fijo, sin monto]. Para no mandar un «¿Ya pagaste?» inútil, la app **quita el aviso de la cola** cuando se entera (pago confirmado, deuda editada). Si se pagó fuera de la app y la app no abrió, el aviso sale: ese es su trabajo.
- **Pantalla de bloqueo:** otra persona la lee. Propongo que por defecto **no** salga el monto («Hoy vence la tarjeta BAC. ¿Ya pagaste?») y que mostrarlo sea una casilla [I]. El prototipo lo hace así y lo prueba.

**Qué cambia con (c)** (el servidor ve el aviso en claro):
- **Más simple:** el servidor guarda `{deuda, monto, día}` y arma el texto en la función programada: sin espejo, sin cifrado. «Llegó un pago» podría decir comercio y monto.
- **Más caro en promesa:** el servidor tendría un expediente legible por persona (deudas, montos, fechas), no solo «llegó algo». Las frases de 6j sobre qué ve el servidor hay que reescribirlas. La Ley 8968 puede pedir al abogado [I; no es consejo legal; mismo tema que la síntesis de comprobantes].
- **La pantalla de bloqueo** no cambia: cambia qué guarda el servidor.
- **Mi lectura [I]:** (ii) cuesta un espejo en el teléfono y deja el expediente en casa. (c) no ahorra nada que valga esa diferencia.

## 3. El prototipo

**Dónde:** `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S4/` (fuera del repo; 435 líneas). **Correr:** `node prueba-node.mjs`, `./mutantes.sh`, `CHROME=… python3 prueba-navegador.py chromium|webkit`. **Piezas:** `cifrado-push.js` (RFC 8291 `aes128gcm`, WebCrypto puro; corre igual en Node, Chromium y WebKit), `avisos.mjs` (servidor: 3 rutas, cola, VAPID, reloj; sin Netlify), `push-falso.mjs` (un «Apple» de mentira que verifica la firma VAPID con `jws`), `sw.js`, `pagina.html`, `nodo.mjs` (`http_ece` 1.2.0 y `web-push` 3.6.7).

**Qué demuestra [V corrido hoy]:**
- **Totales:** 37 pruebas en Node, 17 en Chromium y 9 en WebKit, todas pasan; 8 de 8 fallos puestos a propósito se notan.
- **Entre los dos lados:** el navegador cierra y `http_ece` abre (texto con tildes, ₡ y JSON idéntico); `web-push` cierra y el navegador abre.
- **Falla cuando debe:** `auth` equivocado, llave privada de otro receptor, un bit cambiado en la llave efímera, la sal o el texto, y un punto fuera de la curva. De las 225 posiciones de un sobre, cambiar un bit impide abrir en todas **menos los 4 bytes del tamaño de registro (16–19)** [V]; sería porque el tamaño no va autenticado [I]. No deja leer nada.
- **Medidas:** el sobre pesa **103 bytes** más que el texto. Máximo de texto **3 993** bytes: el sobre mide justo 4 096, el mínimo que un servicio de push debe aceptar [V web.dev]; 3 994 se rechaza. Sellar 60 avisos: 16 ms en Chromium, 710 ms en WebKit de Linux (no es un iPhone).
- **El servidor no ve contenido ni llaves:** lo guardado no trae el texto, `p256dh` ni `auth` [V; control: el mismo detector sí ve el texto si se guarda en claro].
- **Servidor y reloj:** a las 8:00 salen los que tocan y no los de después; un aviso de hace 20 h se descarta (gracia de 6 h); una segunda corrida no repite; 503 no pierde el aviso y el reintento usa el mismo `Topic` (el servicio junta los dos si el primero sí llegó [V web.dev]); 410 borra el teléfono y su cola; llave VAPID equivocada → 403, nada sale y el aviso **no se pierde**; el JWT de VAPID se reusa (Apple pide no renovarlo más de una vez por hora [V Apple]).
- **SSRF:** el servidor solo le habla a servicios de push conocidos. Sin esa lista, quien tenga el token haría que el servidor pida cualquier dirección: `http://169.254.169.254/…` y `localhost` dan 400 [V].
- **Fallos puestos a propósito:** sin lista de servicios, sin token, sin tope, enviar antes de hora, sin gracia, no borrar lo enviado, `aud` malo, JWT nuevo en cada envío: los 8 se notan. Uno (JWT nuevo) **no** lo notaba la primera versión de las pruebas; agregué la comprobación. **Un error mío que las pruebas cazaron:** la caché del JWT usaba solo el servicio como llave y con otra llave VAPID mandaba el JWT viejo.
- **Service worker (solo Chromium; el mensaje lo entrega DevTools, no Apple ni Google):** sin espejo sale el aviso fijo; con espejo, «Hoy vence la tarjeta BAC»; sin «mostrar montos», no sale el monto; mensaje roto o IndexedDB borrado → aviso fijo; un aviso con texto propio se usa. Dos fallos puestos a propósito (otro nombre de base; no mostrar el aviso fijo) hacen fallar 1 y 5 pruebas.

**Lo que no prueba:** suscribirse de verdad; que APNs o FCM acepten el sobre (formato estándar, abierto por dos bibliotecas, pero **no lo mandé a Apple ni a Google** [NV]); si rechazan un sobre repetido (el diseño nunca repite [NV]); el toque y lo que abre; nada de iOS real. La prueba la escribí y corrí yo: la regla 12 pide que otro la revise.

## 4. Mandar a una hora

- **Función programada:** `config.schedule` con cron; no puede llevar `path`, así que va en **otro archivo**, no en `sync.mjs` [V tipos de `@netlify/functions` 6.0.2, leí el `.d.ts`]. El README de ese paquete es de la beta de 2021 y sigue diciendo «beta» [V].
- **Zona y límites:** UTC [V README de netlify/labs, 2021]. Mínimo un minuto y tope de 30 s por ejecución, no configurable [R buscador sobre la doc actual; `docs.netlify.com` bloqueado].
- **Hora de Costa Rica:** UTC−6 en julio y en octubre [V `TZ=America/Costa_Rica date`]. «8 a. m.» = `0 14 * * *`.
- **Recomiendo una corrida por hora** (`0 * * * *`) con cada aviso a su hora en punto: alcanza para «8 a. m. del día que vence» y deja elegir otra hora. Con una corrida diaria, si falla, se pierde el día. Costo en créditos: [NV].
- **Fiabilidad:** foros de Netlify cuentan funciones programadas que dejaron de correr y una que corrió dos veces en minutos [R]. Por eso el servidor del prototipo borra al recibir 201, usa `Topic` fijo y descarta lo muy tardío [V prototipo].
- **Solo deploys publicados:** en la beta de 2021 no corrían en vistas previas [V README de netlify/labs]. Si sigue así, el **enlace de prueba aparte** (regla 12) tiene que ser otro sitio publicado, no una vista previa de rama [I]. A confirmar.
- **Lista de claves:** hace falta `list(prefijo)` en la tienda (S1 §1.7). El prototipo guarda `dia/AAAAMMDD/<id>` para listar solo hoy y ayer [V en memoria; con Blobs reales: NV].
- **Salir a Apple y Google:** una función de Netlify hace `fetch` a `*.push.apple.com` y a FCM [I; no probado en Netlify]. La **llave privada de VAPID** va como variable secreta; si se pierde o cambia, todas las suscripciones dejan de servir, porque la pública tiene que coincidir con la de `subscribe` [V Apple].

**«Que el teléfono no programe nada y solo pida el aviso».** Sin servidor que empuje, la app no puede despertarse: `periodicSync` no existe en Safari (solo Chrome 80+ [V MDN BCD]) y no hay API usable de avisos locales programados [I]. Queda lo que ya hay: al abrir, la app pide lo pendiente (S1), y el calendario (.ics) avisa el día de pago sin permiso.

**Lo mínimo que se le cuenta al servidor para B [I]:** ni monto ni nombre; alcanza con la dirección, la hora y «este es el aviso 3» para poder quitarlo. **Opción más corta:** mandar solo los **días del mes** (5 y 20) y que el servidor avise cada mes: no se rehace la cola al cambiar montos y el servidor ve menos; no se puede quitar un mes ya pagado sin avisarle.

## 5. Qué tan seguro es el fruto

- **Cuánta gente acepta:** en web con permiso en frío, 5–10 % [R, blogs de vendedores como Mobiloud y MoEngage; sesgo comercial; miden marketing, no finanzas]; apps nativas ~56 % en iPhone [R]. **Web app instalada con un botón «Avisarme» después de ver el plan: [NV].**
- **Medirlo sin rastrear:** el servidor ya cuenta direcciones registradas contra buzones (S1): un conteo, no un perfil [I].
- **Lo que quita avisos con el tiempo.** *Android:* «Chrome puede quitar el permiso de sitios que no has visitado en un tiempo» y avisa [V ayuda de Chrome]; bloquea los marcados como abusivos [V]. *iPhone:* no encontré una regla documentada de «dejan de llegar si no abrís la app en semanas» [NV]. Lo documentado: ITP borra datos de sitios de Safari no visitados, incluidos service workers [V WebKit 16535]; las web apps de la pantalla de inicio llevan su propio conteo de días de uso y «no esperamos» que se les borre [V WebKit 10218, de 2020, antes del push]. Si se perdiera el service worker, en 18.4+ el declarativo se mostraría igual y antes no llegaría nada [V WebKit 16535 y lectura mía]. La persona también puede apagar el permiso o mandarla a un Resumen programado [V guía de iPhone].
- **Qué hace que el fruto no dependa del push:** el calendario existe; «Por confirmar» se llena igual. La clase B repite lo que el calendario ya dice, con la pregunta lista. **La clase A gana más:** sin ella, un pago que llegó solo no se ve hasta que se abra la app.

## 6. Tabla final: aviso × sistema

| Aviso | Sistema | ¿Funciona? | Forma | Qué ve el servidor (b) | Configuración | Fruto |
|---|---|---|---|---|---|---|
| **«Llegó un pago, confirmalo»** (A) | iPhone | Sí, instalada y 16.4+ [V]; al tocar abre la app, la dirección exacta no está garantizada antes de 18.4 [R] | (i) texto fijo; la app pide el buzón al abrir | Que llegó algo, cuándo, la dirección del push. Nada del pago (cerrado en S1) | «Avisarme» + «Permitir» del sistema. Requiere el atajo de S2 | **Medio**: permiso [NV] y atajo |
| | Android | Sí, Chrome [V]; botones posibles, no hacen falta | (i) | Igual | «Avisarme» + «Permitir» de Chrome. Requiere el camino de S3 (reenvío) | **Medio**: permiso [NV] y S3 |
| **«¿Ya pagaste la tarjeta?»** (B) | iPhone | Sí; sin botones: el toque abre la app con «¿Ya pagaste? [Sí, pagué] [Otro monto]». Hoy ya muestra el próximo pago con «Ya pagué» (spec 6l F4 [V B-funciones]); la pregunta con «Sí / Otro monto» sería nueva | (ii) texto del service worker, sin monto por defecto | Dirección, hora en punto, cuántos avisos. **No** deuda ni monto | Igual: un toque, un permiso | **Medio**: repite el calendario con la pregunta lista |
| | Android | Sí; se pueden sumar botones «Sí, pagué» y «Otro monto» [V MDN] | (ii) | Igual | Igual | **Medio**, con riesgo de permiso retirado si no se visita [V] |
| Con (c) | Ambos | Igual | Servidor arma el texto | **Todo**: deuda, monto, día; aviso en claro | Igual | Igual; más simple, más caro en promesa |

**Esfuerzo (piezas, no horas): medio.** Servidor: 3 rutas, 1 función programada, `list` en la tienda, la llave VAPID como secreto. App: 1 fila en Ajustes («Avisos»), pedir permiso y suscribirse, subir dirección y días, 2 manejadores en `sw.js` (`push`, `notificationclick`; hoy el service worker solo cachea), 1 escritura del espejo en IndexedDB, unas 6 frases en español y en inglés, pruebas. Probar en un iPhone y en un Android reales es parte del trabajo.

## 7. Lo que tiene que decidir Wilmer

1. **Spec:** 6e9 descarta push y la insignia («iPhone la pide como permiso de notificaciones mientras la app dice que no manda avisos»). Con servidor, eso cambia: se reescribe **antes** de tocar código.
2. **(b) o (c).** Con (b): (i) para la clase A y (ii) para la B.
3. **¿Monto en la pantalla de bloqueo?** Recomiendo que por defecto no.
4. **Insignia con la cantidad de «Por confirmar»:** solo iPhone [V]; pide el permiso de avisos.
5. **Hora del aviso:** ¿8 a. m. fija o elegible? La corrida por hora ya alcanza.
6. **Probar con 5 personas** si aceptan «Avisarme» antes de construir B.

## Lo que no se sabe

- Si APNs o FCM aceptan el sobre de `cifrado-push.js`, y qué hace iOS con un push sin cuerpo (Apple deja omitir `Content-Encoding` con cuerpo vacío [V Apple]; que despierte el service worker: [NV]).
- Qué abre el toque en un iPhone real, con la app cerrada, antes y después de 18.4.
- Si una web app puede mandar avisos «Time Sensitive»; cuántos botones acepta Chrome de Android.
- Cuánta gente acepta el permiso en una web app instalada de finanzas; si iOS deja de entregar avisos tras semanas sin abrir.
- Los límites actuales de Netlify (créditos, 30 s, mínimo un minuto) salen de resúmenes; si `list` de Blobs lee lo recién escrito (S1 §1.7).

## Fuentes evaluadas

1. **WebKit 13878** (Web Push en 16.4, 2023; primaria): dice qué hizo Apple; no cuenta fallas.
2. **WebKit 16535** (Declarative Web Push, 2025; primaria, de un ingeniero de WebKit): `navigate`, `app_badge`, ITP y service workers.
3. **WebKit 12945** (2022) y **10218** (ITP, 2020): primarias, anteriores al push en iOS.
4. **Apple, «Sending web push notifications in web apps and browsers»** (primaria; copia JSON de developer.apple.com): requisitos del servidor.
5. **Guía del iPhone** (`support.apple.com/guide/iphone/…`; primaria): Resumen programado, vistas previas, Foco.
6. **MDN browser-compat-data** (GitHub; datos comunitarios revisados): dicen qué implementan los motores, no qué pasa en un teléfono.
7. **Ayuda de Chrome para Android** (`support.google.com/chrome/answer/3220216`; primaria de Google).
8. **web.dev «Web push protocol»** (Google; parte sigue el borrador viejo del cifrado; usé solo TTL, Topic, Urgency y el mínimo de 4 096 bytes).
9. **`@netlify/functions` 6.0.2** (tipos leídos; README viejo) y **netlify/labs** (README de la beta de 2021; vendedor; viejo).
10. **Foros de Apple y firebase-js-sdk #7698** (resúmenes con WebFetch; reportes de desarrolladores, 2023 [R]) y **foros de Netlify** (solo resúmenes del buscador [R]).
11. **Blogs de vendedores de push** (Mobiloud, MoEngage, otros; resumen del buscador; sesgo comercial).
12. **`http_ece` y `web-push`** (npm): lectores independientes del prototipo; implementan el mismo estándar que mi código, no son un tercero sobre RFC 8291 [I].
13. **S1, S2** de esta investigación, A5, B-funciones y el spec (6j, 6e9, 6l): las cité.

## Hosts bloqueados

- `bugs.webkit.org` (403): quería el bug 259212 de `openWindow` en iOS.
- `docs.netlify.com`, `developers.cloudflare.com`, `research.google` (sin conexión).
- Rutas de la doc de Netlify en `raw.githubusercontent.com/netlify/docs/...` (404 en las cinco que probé) y `api.github.com` (403: sin acceso de GitHub a ese repositorio en la sesión).
- `WebFetch` a `support.apple.com` y `support.google.com` dijo «bloqueado»; con `curl` sí respondieron. Usé `curl`.
- `developer.chrome.com/docs/web-platform/notifications`: 404 (no es bloqueo).

## Cómo llegué aquí

- **Supuse** que a Wilmer le importa que el aviso sirva sin sumar configuración; que (b) es la opción a diseñar; que «la app prepara, vos confirmás» significa que el aviso nunca guarda nada, solo lleva a la app; que una web app instalada ya tiene service worker; y que la persona acepta el permiso si primero ve el valor.
- **Pesé más** lo que pude leer en Apple, WebKit y MDN y lo que pude correr. Pesé menos los foros (reportes de 2023, en resumen).
- **Dudo** de tres cosas: que el toque abra lo pedido en un iPhone real (por eso el diseño no depende de eso); que el fruto sea «medio» y no «bajo» (no hay dato propio); y si (iii) de verdad no vale la pena, porque depende de cuánto service worker pierde ITP y eso no lo pude medir.
- **Sesgos:** me inclino por lo que puedo probar aquí (cifrado, servidor, service worker), y eso hace parecer más sólido lo que se prueba que lo que decide el fruto (el permiso y el toque en un teléfono real). Prefiero lo que deja menos datos en el servidor, y eso me llevó a (ii) y no a (c). Escribí el prototipo y las pruebas yo; falta una revisión de otro.
