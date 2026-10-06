# S4 · Avisos push de la app

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S4-avisos-push.md): 12 cambios.*

6 oct 2026 (UTC; noche del 5 en Costa Rica). Frente S4 de «el app va a tener que tener un servidor». Avisos de Web Push para «Llegó un pago, confirmalo» y «¿Ya pagaste la tarjeta?». Diseño para la opción (b) y qué cambia con (c). No se tocó `app/`, `servidor/`, `netlify/`, `pruebas/` ni el spec. Marcas: [V] leído en la fuente o comprobado con un prototipo que corrí (digo cuál) · [R] resumen del buscador · [I] inferencia · [NV] no verificado. **No comprobado en iPhone, en Safari de iPhone, en Android, ni contra Apple (APNs), Google (FCM) o Netlify de verdad.**

## Resumen en 8 líneas

1. **Funciona en los dos sistemas, con límites.** iPhone: solo con la app instalada en la pantalla de inicio, iOS 16.4 o más, y permiso pedido desde un toque [V WebKit 13878, Apple]. Android: Chrome, instalada o no [V MDN, ayuda de Chrome].
2. **Sin botones en iPhone:** el aviso solo se toca (`actions` no existe en Safari [V MDN]). En Android Chrome sí hay botones [V MDN]. El diseño no los necesita: tocar abre la app y la app arma la pregunta.
3. **Qué abre el toque:** en iOS 18.4+ el aviso «declarativo» trae su dirección (`navigate`) y la abre el sistema [V WebKit 16535]. Antes, abrir la dirección exacta tuvo fallas reportadas [R foros 2023]. Por eso la app no depende de la dirección: al abrir, pide lo pendiente.
4. **Corrección a A5 §2:** dice que «en iOS no siempre abre la dirección exacta [V WebKit 13878]». Leí 13878 entero y no lo dice; hay reportes de foros [R] y el diseño de 18.4 [V]. Queda por corregir en A5 (no lo toqué: mi frente escribe solo este archivo).
5. **Privacidad con (b), con prototipo:** el servidor no ve deuda ni monto, **pero sí en claro los días de pago y cuántos avisos hay, ligados a una dirección de APNs o FCM que no cambia** (más que lo que definió Wilmer en (b); va al spec). Un aviso vacío no dice de qué clase es, y el prototipo no tiene ruta ni prueba de la clase A: con el `sw.js` de hoy, un aviso vacío de clase A sale con el texto de la clase B [V `claseA.mjs` del escéptico]. Recomiendo para A y B un **aviso declarativo genérico** (iOS 18.4+) que el service worker reemplaza con el texto del espejo; hay que decidir **quién cifra el genérico** (§2). (iii) cifrar de antemano **es viable** [V Node 22, Chromium 141 y WebKit 26.6 de Playwright; `http_ece` y `web-push` como lectores] y es la única forma que se muestra sin service worker en 18.4+ [V WebKit 16535].
6. **A la hora:** función programada de Netlify (cron en UTC; Costa Rica es UTC−6 [V tzdata], 8 a. m. = 14:00 UTC). Hay reportes de corridas dobles y de funciones que dejan de correr [R foros]: el envío es **repetible** y con ventana de gracia [V prototipo].
7. **El fruto no es seguro** [NV para Homecoming]: avisos de web con permiso en frío rondan 5–10 % [R, vendedores]. Chrome de Android retira el permiso si no visitás el sitio en un tiempo [V ayuda de Chrome]. El calendario (.ics, ya en la app) no pide permiso y sigue.
8. **El spec primero** (regla 1): 6e9 B (propuesta sin aprobar) deja el push fuera y se reescribe antes del código; 6j tiene que sumar a lo que ve el servidor la dirección del push y los días de aviso.

## 1. Qué exige cada sistema

| Punto | iPhone | Android (Chrome) |
|---|---|---|
| Dónde corre | Solo app **en la pantalla de inicio** y manifiesto con `display` no por defecto; en Safari común `Notification` ni existe [V MDN]. Desde 16.4 [V WebKit 13878]. El manifiesto de Homecoming ya dice `standalone` [V repo] | Pestaña o instalada, desde Chrome 42 [V MDN] |
| Permiso | Solo «como respuesta a una interacción directa», por ejemplo un botón; iOS muestra su pregunta [V WebKit 13878]. `subscribe` en el mismo manejador del toque [V Apple] | Pregunta de Chrome; con «mensajes más callados» solo sale un aviso bajo la barra [V ayuda de Chrome] |
| Servicio de push | APNs, sin cuenta de desarrollador; permitir `*.push.apple.com` si se limita la salida [V Apple] | FCM [I; no lo abrí] |
| Aviso silencioso | **No existe.** «Safari revoca el permiso» si no se muestra algo al recibir [V Apple]; también antes de 18.4 [V WebKit 12945] | Chrome pone un aviso genérico [I; no lo abrí] |
| Botones | **No.** `actions` y `maxActions`: Safari «false» [V MDN BCD] | **Sí**, Chrome 53 [V MDN BCD] |
| Al tocar | iOS 18.4+: el sistema navega a `navigate` [V WebKit 16535]. Camino viejo (`openWindow`): reportes de que abre la dirección de inicio [R foros Apple y firebase-js-sdk #7698, iOS 16.4–16.6]; 18.4+: [NV] | `openWindow` desde Chrome 40 [V MDN BCD] |
| Insignia del ícono | `setAppBadge` desde 16.4, con el permiso de avisos, y **se puede cambiar desde el service worker al recibir un push** [V WebKit 13878]; el declarativo trae `app_badge` [V WebKit 16535] | `setAppBadge` en Chrome de Android: «false» [V MDN BCD] |
| Silencios y duración | Foco «retrasa la entrega»; Resumen programado; vistas previas configurables [V guía de iPhone]. `TTL` hasta 30 días [V Apple] | Silenciar; permiso retirado por abuso o por no visitar [V ayuda de Chrome]. `Urgency: high` [V web.dev] |

**Si el aviso no sale o no abre la dirección,** la app al abrirse pide lo pendiente (S1). El push avisa; no es el canal.

## 2. Las dos clases de aviso y qué ve el servidor

**A. «Llegó un pago, confirmalo».** Lo dispara un depósito en el buzón (S1). El servidor ya sabe que llegó algo, así que el contenido no le cuenta nada nuevo. **Pero el aviso necesita un marcador de clase:** un push vacío no dice si es A o B, y el `Topic` no llega al service worker [V `claseA.mjs`: sale «Hoy puede vencer algo. ¿Ya pagaste?»]. El marcador pide un cuerpo cifrado: o el servidor tiene `p256dh` y `auth`, o el teléfono sube sellados de antemano los dos genéricos (A y B). Falta una ruta y una prueba de clase A que falle con el `sw.js` de hoy [NV].

**B. «¿Ya pagaste la tarjeta BAC? ₡45 000».** Lo dispara una fecha. El servidor tiene que saber a quién avisar y cuándo; hoy solo guarda paquetes cerrados (6j).

| | (i) Aviso vacío | (ii) El service worker arma el texto | (iii) El teléfono cierra el texto de antemano |
|---|---|---|---|
| Servidor guarda | Dirección del push y horas de envío | Igual | Igual **más** bytes cerrados por aviso (hasta 4 096) |
| Ve del contenido | Nada | Nada | Nada: no recibe `p256dh` ni `auth` [V prototipo]. Esas llaves no dejan leer; dejan cifrar |
| Si roban el servidor | Solo avisos vacíos | Solo avisos vacíos | Con llave VAPID y tienda robadas, sin `p256dh`/`auth` no se cifra: solo vacíos. Si el servidor las tiene, puede mandar **cualquier texto** a la pantalla de bloqueo [I] |
| Se le escapa igual | Hora, cantidad, dirección (Apple o Google), IP al registrar, patrón de días | Igual | Igual **más el tamaño** (relleno abre y pesa más [V prototipo]; dejar todos del mismo largo: sin diseñar [NV]) |
| Texto | Fijo en la app | Del teléfono, al recibir: **fresco** | Del teléfono, al armar la cola: **viejo** hasta que la app la vuelva a subir |
| Pide en la app | 2 manejadores en `sw.js` | Eso **más** un espejo en IndexedDB (el service worker no ve `localStorage` [V prototipo: `typeof localStorage` = `undefined`]) | Módulo de cifrado (53 líneas), subir la cola en cada cambio, rehacerla si la suscripción cambia |
| Si iOS borra datos del sitio | Sin service worker no hay aviso en ningún iOS: el aviso vacío no es declarativo (WebKit 16535 pide JSON con `web_push` 8030 y un `title`) [V] | Igual; sin espejo sale el texto fijo [V prototipo] | En 18.4+ el declarativo se muestra solo [V WebKit 16535] |
| Veredicto | No sirve solo: no marca clase | Sirve para B, con el espejo | **Base del genérico declarativo** que el service worker reemplaza desde el espejo; si falla, se muestra el genérico y no cuenta como aviso silencioso [V WebKit 16535] |

Tres cosas que importan:

- **Apple y Google tampoco ven el texto en ninguna forma:** el cuerpo del push siempre va cifrado para la suscripción [V Apple: «build and encrypt the payload»; web.dev]. La diferencia entre las tres formas es solo **qué ve nuestro servidor**.
- **El espejo lleva el idioma** (el service worker no ve `localStorage` ni el diccionario); las frases del aviso van en I18N, no fijas en `sw.js` (regla 7; el prototipo las tiene en español: no cumple todavía).
- **No se puede callar un aviso.** Con la tarjeta ya pagada en la app, el service worker igual muestra algo [V Apple; prototipo: sale el texto fijo, sin monto]. Para no mandar un «¿Ya pagaste?» inútil, la app **quita el aviso de la cola** cuando se entera (pago confirmado, deuda editada). Si se pagó fuera de la app y la app no abrió, el aviso sale: ese es su trabajo.
- **Pantalla de bloqueo:** por defecto **sin** monto («Hoy vence la tarjeta BAC. ¿Ya pagaste?»); mostrarlo, una casilla [I]. El prototipo lo hace y lo prueba.

**Qué cambia con (c)** (el servidor ve el aviso en claro):
- **Con (c) el servidor sí cifra el genérico**, sin cola sellada.
- **Más simple:** el servidor guarda `{deuda, monto, día}` y arma el texto en la función programada: sin espejo, sin cifrado. «Llegó un pago» podría decir comercio y monto.
- **Más caro en promesa:** el servidor tendría un expediente legible por persona (deudas, montos, fechas), no solo «llegó algo». Las frases de 6j sobre qué ve el servidor hay que reescribirlas. La Ley 8968 puede pedir al abogado [I; no es consejo legal; mismo tema que la síntesis de comprobantes].
- **La pantalla de bloqueo** no cambia: cambia qué guarda el servidor.
- **Mi lectura [I]:** el declarativo con espejo (ii) deja el expediente en casa; (c) no ahorra nada que valga esa diferencia. La decisión de fondo es quién cifra el genérico: el servidor (necesita `p256dh`/`auth`, y el robo de la tienda más la llave VAPID permitiría texto falso) o el teléfono, subiendo los genéricos sellados.

## 3. El prototipo

**Dónde:** `scratchpad/servidor-proto/S4/` (fuera del repo; 435 líneas): `cifrado-push.js` (RFC 8291 `aes128gcm`, WebCrypto puro), `avisos.mjs` (servidor: 3 rutas, cola, VAPID, reloj), `push-falso.mjs`, `sw.js`, `pagina.html`, `nodo.mjs`. Correr: `node prueba-node.mjs`, `./mutantes.sh`, `python3 prueba-navegador.py chromium|webkit`.

**Qué demuestra [V corrido hoy]:**
- **Totales:** 37 pruebas en Node, 17 en Chromium y 9 en WebKit, todas pasan; 8 de 8 fallos puestos a propósito se notan.
- **Entre los dos lados:** el navegador cierra y `http_ece` abre (texto con tildes, ₡ y JSON idéntico); `web-push` cierra y el navegador abre.
- **Falla cuando debe:** `auth` equivocado, llave privada de otro receptor, un bit cambiado en la llave efímera, la sal o el texto, y un punto fuera de la curva. Se probó un bit por byte: en el tamaño de registro (bytes 16–19) abren 31 de 32 cambios y el que lo deja en 0 no abre («too small») [V `rs.mjs` del escéptico, con `http_ece`]; en el resto, ninguno abre. No deja leer nada.
- **Medidas:** el sobre pesa **103 bytes** más que el texto. Máximo de texto **3 993** bytes: el sobre mide justo 4 096, el mínimo que un servicio de push debe aceptar [V web.dev]; 3 994 se rechaza. Sellar 60 avisos: 16 ms en Chromium, 710 ms en WebKit de Linux (no es un iPhone).
- **El servidor no ve contenido ni llaves:** lo guardado no trae el texto, `p256dh` ni `auth` [V; control: el mismo detector sí ve el texto si se guarda en claro].
- **Servidor y reloj:** a las 8:00 salen los que tocan; uno de hace 20 h se descarta (gracia de 6 h); una segunda corrida no repite; 503 no pierde el aviso y el reintento usa el mismo `Topic`; 410 borra el teléfono y su cola; VAPID equivocada → 403, el aviso **no se pierde**; el JWT se reusa (Apple pide no renovarlo más de una vez por hora [V Apple]).
- **SSRF:** el servidor solo le habla a servicios de push conocidos. Sin esa lista, quien tenga el token haría que el servidor pida cualquier dirección: `http://169.254.169.254/…` y `localhost` dan 400 [V].
- **Fallos puestos a propósito:** sin lista de servicios, sin token, sin tope, enviar antes de hora, sin gracia, no borrar lo enviado, `aud` malo, JWT nuevo en cada envío: los 8 se notan (el último no lo notaba la primera versión de las pruebas; lo agregué).
- **Service worker (solo Chromium; el mensaje lo entrega DevTools, no Apple ni Google):** sin espejo sale el aviso fijo; con espejo, «Hoy vence la tarjeta BAC»; sin «mostrar montos», no sale el monto; mensaje roto o IndexedDB borrado → aviso fijo; un aviso con texto propio se usa. Dos fallos puestos a propósito (otro nombre de base; no mostrar el aviso fijo) hacen fallar 1 y 5 pruebas.

**Lo que no prueba:** suscribirse de verdad; que APNs o FCM acepten el sobre [NV]; el toque y lo que abre; nada de iOS real; la clase A. La prueba la escribí y corrí yo: la regla 12 pide otra revisión.

## 4. Mandar a una hora

- **Función programada:** `config.schedule` con cron; no puede llevar `path`, así que va en **otro archivo**, no en `sync.mjs` [V tipos de `@netlify/functions` 6.0.2, leí el `.d.ts`]. El README de ese paquete es de la beta de 2021 y sigue diciendo «beta» [V].
- **Zona y límites:** UTC [V README de netlify/labs, 2021]. Mínimo un minuto y tope de 30 s por ejecución, no configurable [R buscador sobre la doc actual; `docs.netlify.com` bloqueado].
- **Hora de Costa Rica:** UTC−6 en julio y en octubre [V `TZ=America/Costa_Rica date`]. «8 a. m.» = `0 14 * * *`.
- **Recomiendo una corrida por hora** (`0 * * * *`) con cada aviso a su hora en punto: alcanza para «8 a. m. del día que vence» y deja elegir otra hora. Con una corrida diaria, si falla, se pierde el día.
- **Fiabilidad:** hay reportes de funciones programadas que dejan de correr o corren dos veces [R foros]; por eso el envío es repetible, con `Topic` fijo y gracia [V prototipo].
- **Solo deploys publicados:** en la beta de 2021 no corrían en vistas previas [V README de netlify/labs]; el enlace de prueba aparte tiene que ser otro sitio publicado [I].
- **Lista de claves:** hace falta `list(prefijo)` en la tienda (S1 §1.7). El prototipo guarda `dia/AAAAMMDD/<id>` para listar solo hoy y ayer [V en memoria; con Blobs reales: NV].
- **Salir a Apple y Google:** una función de Netlify hace `fetch` a `*.push.apple.com` y a FCM [I; no probado en Netlify]. La **llave privada de VAPID** va como variable secreta; si se pierde o cambia, todas las suscripciones dejan de servir, porque la pública tiene que coincidir con la de `subscribe` [V Apple].

**Sin servidor que empuje** la app no puede despertarse: `periodicSync` no existe en Safari [V MDN BCD]. Queda abrir y pedir lo pendiente (S1) y el calendario (.ics).

**Lo mínimo para B [I]:** dirección, hora y «aviso 3» para poder quitarlo; ni monto ni nombre.

## 5. Qué tan seguro es el fruto

- **Cuánta gente acepta:** en web con permiso en frío, 5–10 % [R, blogs de vendedores; sesgo comercial; miden marketing]; web app instalada de finanzas: [NV].
- **Lo que quita avisos.** *Android:* Chrome puede quitar el permiso de sitios no visitados [V ayuda de Chrome]. *iPhone:* no encontré una regla documentada de «dejan de llegar si no abrís la app» [NV]; ITP borra datos de sitios de Safari no visitados, service workers incluidos [V WebKit 16535]; las web apps de inicio llevan su propio conteo [V WebKit 10218, 2020]. La persona también puede apagar el permiso o mandarlo a un Resumen programado [V guía de iPhone].
- **Qué hace que el fruto no dependa del push:** el calendario existe; «Por confirmar» se llena igual. La clase B repite lo que el calendario ya dice, con la pregunta lista. **La clase A gana más:** sin ella, un pago que llegó solo no se ve hasta que se abra la app.

## 6. Tabla final: aviso × sistema

| Aviso | Sistema | ¿Funciona? | Forma | Qué ve el servidor (b) | Configuración | Fruto |
|---|---|---|---|---|---|---|
| **«Llegó un pago, confirmalo»** (A) | iPhone | Sí, instalada y 16.4+ [V]; al tocar abre la app, la dirección exacta no está garantizada antes de 18.4 [R] | Declarativo genérico con marcador de clase (cifrado: ver §2); el service worker lo reemplaza; la app pide el buzón al abrir | Que llegó algo, cuándo, la dirección del push. Nada del pago (cerrado en S1) | «Avisarme» + «Permitir» del sistema. Requiere el atajo de S2 | **Medio**: permiso [NV] y atajo |
| | Android | Sí, Chrome [V]; botones posibles, no hacen falta | Genérico con marcador de clase | Igual | «Avisarme» + «Permitir» de Chrome. Requiere el camino de S3 (reenvío) | **Medio**: permiso [NV] y S3 |
| **«¿Ya pagaste la tarjeta?»** (B) | iPhone | Sí; sin botones. Antes de 18.4 el toque puede abrir la dirección de inicio, así que la app arma la pregunta sola con la fecha de hoy: «¿Ya pagaste? [Sí, pagué] [Otro monto]»; son 2 toques (el aviso y «Sí, pagué»). Hoy ya muestra el próximo pago con «Ya pagué» (spec 6l F4 [V B-funciones]); la pregunta con «Sí / Otro monto» sería nueva | Declarativo genérico que el service worker reemplaza (ii), sin monto por defecto | Dirección, hora en punto, cuántos avisos. **No** deuda ni monto | Igual: un toque, un permiso | **Medio**: repite el calendario con la pregunta lista |
| | Android | Sí; se pueden sumar botones «Sí, pagué» y «Otro monto» [V MDN] | (ii) | Igual | Igual | **Medio**, con riesgo de permiso retirado si no se visita [V] |
| Con (c) | Ambos | Igual | Servidor arma el texto | **Todo**: deuda, monto, día; aviso en claro | Igual | Igual; más simple, más caro en promesa |

**Atajo de S2 contra push (clase A, iPhone):** el mismo atajo puede mostrar un aviso local sin permiso de la web app (S2 l.183), pero ese aviso abre Atajos, no Homecoming [I]. El push gana en Android (S3) y porque el toque lleva a la app.

**Esfuerzo (piezas, no horas): medio.** Servidor: 3 rutas, 1 función programada, `list` en la tienda, la llave VAPID como secreto. App: 1 fila en Ajustes («Avisos»), pedir permiso y suscribirse, subir dirección y días, 2 manejadores en `sw.js` (`push`, `notificationclick`; hoy el service worker solo cachea), 1 escritura del espejo en IndexedDB, unas 6 frases en español y en inglés, pruebas. Probar en un iPhone y en un Android reales es parte del trabajo.

## 7. Lo que tiene que decidir Wilmer

1. **Spec:** 6e9 B (propuesta sin aprobar) deja fuera el push y la insignia («iPhone la pide como permiso de notificaciones mientras la app dice que no manda avisos»). Con servidor, eso cambia: se reescribe **antes** de tocar código.
2. **(b) o (c).** Con (b): declarativo genérico para A y B, que el service worker reemplaza desde el espejo. **Quién cifra el genérico:** el servidor (guarda `p256dh`/`auth`; si lo roban con la llave VAPID, puede mandar cualquier texto) o el teléfono (sube los genéricos sellados; el servidor solo manda avisos que no puede leer ni inventar).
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

1. **WebKit 13878** (Web Push 16.4; primaria): qué hizo Apple, no fallas. **WebKit 16535** (Declarative Web Push, 2025; ingeniero de WebKit): `navigate`, `app_badge`, ITP. **12945** y **10218**: primarias, anteriores al push en iOS.
2. **Apple, «Sending web push notifications…»** (primaria; JSON de developer.apple.com) y **guía del iPhone** (support.apple.com).
3. **MDN browser-compat-data** (datos comunitarios): qué implementan los motores, no qué pasa en un teléfono. **Ayuda de Chrome para Android** (primaria).
4. **web.dev «Web push protocol»** (Google; parte sigue el borrador viejo; usé TTL, Topic, Urgency y 4 096 bytes).
5. **`@netlify/functions` 6.0.2** (tipos) y **netlify/labs** (README 2021; vendedor; viejo).
6. **Foros de Apple, firebase-js-sdk #7698 y foros de Netlify** (resúmenes [R], 2023). **Blogs de vendedores de push** (resumen del buscador; sesgo comercial).
7. **`http_ece` y `web-push`** (npm): lectores independientes del prototipo; mismo estándar, no un tercero sobre RFC 8291 [I]. **S1, S2, A5, B-funciones y el spec** (6j, 6e9, 6l): citados. **Escéptico** (`claseA.mjs`, `rs.mjs`): corridas suyas.

## Hosts bloqueados

- `bugs.webkit.org` (403): quería el bug 259212 de `openWindow` en iOS.
- `docs.netlify.com`, `developers.cloudflare.com`, `research.google`; `raw.githubusercontent.com/netlify/docs/...` (404 en cinco rutas) y `api.github.com` (403).
- `WebFetch` a `support.apple.com` y `support.google.com` dijo «bloqueado»; con `curl` respondieron.

## Cómo llegué aquí

- **Supuse** que a Wilmer le importa que el aviso sirva sin sumar configuración; que (b) es la opción a diseñar; que «la app prepara, vos confirmás» significa que el aviso nunca guarda nada, solo lleva a la app; que una web app instalada ya tiene service worker; y que la persona acepta el permiso si primero ve el valor.
- **Pesé más** lo que pude leer en Apple, WebKit y MDN y correr; menos los foros.
- **Dudo** de tres cosas: que el toque abra lo pedido en un iPhone real (el diseño no depende de eso); que el fruto sea «medio» y no «bajo» (no hay dato propio); y quién debe cifrar el genérico, que depende de cuánto service worker pierde ITP y del riesgo de robo del servidor, y eso no lo pude medir. El escéptico me corrigió que (iii) «no aporta más que (ii)»: era falso.
- **Sesgos:** me inclino por lo que puedo probar aquí (cifrado, servidor, service worker), y eso hace parecer más sólido lo que se prueba que lo que decide el fruto (el permiso y el toque en un teléfono real). Prefiero lo que deja menos datos en el servidor, y eso me llevó a (ii) y no a (c). Escribí el prototipo y las pruebas yo; falta una revisión de otro.
