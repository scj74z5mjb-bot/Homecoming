# S3 · Correo del banco reenviado a una dirección de Homecoming (iPhone y Android)

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S3-correo-reenviado.md): 16 cambios (12 de «bloquea» y «arreglar», 4 notas). No apliqué el recorte de largo: sigue sobre el tope de palabras.*

6 oct 2026 (`date -u`: 16:43 UTC al empezar; noche del 5 en Costa Rica). Solo investigación y prototipo: no toca app/, servidor/, netlify/ ni el spec. Diseño para (b): el servidor ve el aviso en tránsito y lo guarda sellado con una llave del teléfono; al final, qué cambia con (c). Principio vigente: nada se guarda sin un toque de la persona. Marcas: [V] leído en la fuente primaria o comprobado con un prototipo que corrí (digo cuál) · [R] resumen del buscador · [I] inferencia · [NV] no verificado.

**No comprobado en un iPhone, un Android ni una cuenta real de Gmail, iCloud u Outlook.** Lo de Google y Apple es lo que dicen sus páginas de ayuda. El prototipo corrió en Node 22, workerd local (el motor de los Workers, con `wrangler dev` 4.147.0), Chromium 141 y WebKit 26.6 de Playwright (compilación de Linux, no es Safari de iOS). **No corrió en Cloudflare ni en Netlify reales.** Los correos de prueba son inventados (banco `banco-demo.example`), con los formatos de `A4-bancos-ticos.md` §4.

## Resumen en 8 líneas

1. **Gmail:** las páginas de Google dicen «On your computer» en cada paso de reenvío y filtros, y las ayudas de la app (Android e iPhone) no traen ni reenvío ni filtros [V support.google.com]. Desde el teléfono solo queda el navegador con «sitio de escritorio» [V cómo pedirlo; que Gmail lo acepte: R]. Unos 27 toques sin iniciar sesión ni cambiar de app; con eso, unos 35 o más [I].
2. **Trampa de Gmail:** «reenviar copia» manda toda la bandeja; solo el filtro manda lo del banco [V Google]. El diseño tira lo que no es del banco y la app avisa si llegan muchos.
3. **iCloud:** reenvío y reglas se hacen en iCloud.com [V Apple]. Apple lista Mail para iPhone pero se contradice, y no dice si ahí están los ajustes [V; NV]. En Android: Apple no lo documenta; quizá funcione con «Desktop site» [NV].
4. **Outlook/Hotmail:** una respuesta anónima en Microsoft Community (mar 2025, hilo «Outlook for iOS, For business») dice que no se pueden crear reglas ni ver el reenvío ni en el navegador ni en la app del teléfono [V la cita; NV el autor]; Outlook apaga el reenvío solo a veces [V foro, mar 2026]. Fruto seguro: bajo.
5. **Cloudflare** rechaza el correo que falle el DMARC del remitente y el que no pase SPF **ni** DKIM [V doc en GitHub]. Reenviado sin tocar conserva la firma del banco y pasa; con «Fwd:» falla [V prototipo con mailauth]. Si los bancos ticos firman con DKIM: [NV].
6. **Precisión a la síntesis del 29 set (no a A):** el Worker cabe en el plan gratis si solo pasa los bytes; el CPU en Cloudflare real no está medido [NV], así que la reserva de A («contar con los US$5») sigue [V docs de Cloudflare; comprobantes-A ya lo decía]. Un Worker delgado pasó el correo por `fetch` a una función que lo verificó, lo selló y lo guardó; el teléfono lo abrió en Chromium y WebKit y con otra llave no abrió [V prototipo].
7. **Lector:** en el teléfono, después de abrir el sobre. El servidor solo verifica, decodifica, descarta códigos y sella.
8. **Dominio:** hace falta uno con DNS en Cloudflare [V]; no sé si Wilmer tiene (§5). **Veredicto: no es fruto seguro** (largo, sin prueba con cuentas reales). Solo se justifica si pasa las pruebas de 2 minutos del §9.

## 1. Lo que corrí (y cómo puede fallar)

Carpeta (fuera del repo): `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S3/proto/`. Versiones fijas: mailauth 7.1.1, postal-mime 4.0.4, wrangler 4.147.0, playwright-core 1.56.1.

| Prueba | Qué comprueba | Caso que debe fallar, y falla |
|---|---|---|
| `dkim-test.mjs` | Banco firmado, reenviado sin tocar: DKIM y DMARC pass aunque SPF no calce | «Fwd:» en el asunto: fail. Monto cambiado: no pasa. Falso firmado por otro dominio: **dkim=pass pero dmarc=fail**. Sin firma: fail |
| `test-sobre.mjs` | Sellar con la llave pública y abrir con la privada (ECDH P-256, HKDF, AES-GCM, solo WebCrypto) | Otra llave, otro buzón o un bit cambiado: no abre |
| `test-buzon.mjs` | 14 puntos de la función: guarda lo del banco, nada legible, descarta falsos, «Fwd:», sin firma, códigos y repetidos; guarda el aviso de Gmail; 401/404/413; vence a 7 días | 4 mutaciones (quitar alineación, filtro de códigos, guardar en claro, quitar el secreto) rompen la prueba, más una de «repetidos» |
| `test-lector.mjs` | 8 formatos de monto y 6 correos de A4 | `1.234`, monto sin moneda, sin monto y enlaces falsos de confirmación: dudan o rechazan |
| `e2e.py` | Correo → Worker (workerd) → función → sellado → «teléfono» en Chromium y WebKit | Secreto equivocado: 500 y 0 guardados; dirección inexistente: el Worker rechaza; llave equivocada: `OperationError` en ambos |

Lo que dejó claro:
- **Hay que exigir alineación, no solo `dkim=pass`**: el falso firmado por su propio dominio da pass y con un chequeo ingenuo entraba [V mutación].
- Tras guardar, el servidor no tenía en claro comercio, monto, asunto ni el código de Gmail [V `e2e.py`].
- Medido aquí: 138 KB empaquetado; importar 0,3 s en frío; verificar un correo 22 ms la primera vez y 5 la segunda, **con DNS de mentira** [V]. Con DNS real y en Netlify: [NV].

## 2. Gmail desde el teléfono (duda 1)

**Lo que dicen las páginas de Google [V, leídas el 6 oct]:**
- Reenvío: «On your computer, open Gmail … See all settings … Forwarding and POP/IMAP … Add a forwarding address … Next, Proceed, OK. A verification message is sent to the forwarding email address. In the other email account, click the verification link in the message.» (answer/10957).
- Filtros: «On your computer, you can manage your incoming mail using Gmail's filters to … automatically forward your mail» (answer/6579). Para reenviar solo lo del banco: «turn off automatic forwarding and set up a filter» (answer/10957).
- La ayuda de Ajustes de la app de Gmail (Android e iOS) no menciona reenvío ni filtros y dice «Some Gmail settings can only be changed on a computer» (answer/6562).
- Solo reenvía lo **nuevo**; la primera semana Gmail muestra «You are forwarding your email to…» (hay que avisar para que no se asusten) [V].

**Camino desde el teléfono:** navegador → gmail.com → sitio de escritorio. Safari: «Request Desktop Website (if available)» [V Apple]. Chrome en Android: ⋮ → «Desktop site» [V Google]. Que Gmail abra así sus ajustes completos: solo [R]. Si empuja a la app o si la ventana emergente de «Proceed» se bloquea en móvil: [NV].

**Código de verificación.** Google dice «verification link», no código [V]. Mi recuerdo es que el correo trae los dos, pero no pude leerlo: [NV]. Diseño: la dirección nueva recibe ese correo; el servidor lo reconoce (firma alineada con el dominio de Google), lo sella como «confirmacion»; la app, abierta y esperando, lo abre y muestra el código grande y un botón «Abrir enlace de Google». **Cuidado, el prototipo es más flojo de lo que decía:** el filtro acepta cualquier página bajo `google.com`, como `google.com/url?q=` (redirección), `sites.google.com` y `docs.google.com/forms` [V ataque del escéptico, `ataque.mjs`]; y la clase «confirmacion» acepta cualquier correo firmado por Google, sin mirar remitente ni momento (una invitación de Calendar o un aviso de Drive reenviados llegarían como «confirmación») [I]. Corrección de diseño: aceptar la confirmación solo de `forwarding-noreply@google.com` y solo mientras la app está en «Esperando el aviso de Google»; el botón abre únicamente el host de Gmail del enlace ([NV] cuál es; `mail.google.com` o `mail-settings.google.com` son suposición) y, si no calza, se muestra solo el código. Sigue rechazando `http` y `google.com.evil.example` [V]. Remitente exacto y texto real del aviso: [NV] (usé un dominio inventado).

**Toques** (conteo mío sobre esas páginas [I]):

| Dónde | Pasos | Toques |
|---|---|---|
| Homecoming | Ajustes → «Correos del banco» → «Crear mi dirección» → «Copiar» | 4 |
| Navegador | abrir, escribir gmail.com, menú → sitio de escritorio | 3 + 1 escritura |
| Gmail | engranaje, «Ver todos los ajustes», pestaña de reenvío, «Agregar dirección», pegar (2), «Siguiente», «Continuar», «Aceptar» | 9 |
| Código | tocar el enlace o escribir el código | 2 |
| Gmail | refrescar; búsqueda avanzada, pegar el filtro (la app lo copia hecho), «Crear filtro», «Reenviarlo a», elegir dirección, «Crear filtro» | 9 |
| **Total** | | **~27 a 28 y 3 pegadas, sin iniciar sesión en Gmail desde Safari (correo, contraseña, segundo paso), sin ~4 cambios de app y sin confirmar cada pago. Con eso, unos 35 o más [I]. Después, cada pago: abrir la app y confirmar, unos 2 toques o más.** |

**Riesgo grande:** marcar «Forward a copy of incoming mail to» manda **toda** la bandeja [V Google]; la persona solo debe crear el filtro. Defensa: el servidor tira sin guardar todo lo que no sea de un banco de la lista (contador por buzón, sin contenido) y la app avisa «Están llegando correos que no son del banco. Revisá que no estés reenviando todo» desde 3 en un día [V prototipo]. Aun así, esos correos pasaron en tránsito por Cloudflare y por nuestra función antes de tirarse.

## 3. iCloud y Outlook (duda 2)

**iCloud Mail.** iCloud.com/mail → engranaje → Settings → Mail Forwarding → «Forward my email to» (todo). Solo lo del banco: Settings → Rules → «+»; «you can only use one forwarding address for each rule» [V Apple, guide/icloud mm6b1a3960 y mm6b1a3f8a]. No aparece en la app Mail del iPhone [I].
- ¿Desde el iPhone? support.apple.com/en-us/105119 lista **Mail** entre lo que se ve en iCloud.com desde un iPhone, pero la frase de arriba solo nombra Fotos, Notas y Recordatorios [V; se contradice]. Un resumen del buscador dijo que Mail no está en iPhone: lo contradice la página primaria [R refutado]. Que Settings y Rules existan en esa vista: [NV].
- Android: la frase «computadora o tablet» de 105119 es sobre quien no tiene ningún aparato de Apple y la página no habla de teléfonos Android [V 105119]. Apple no lo documenta; quizá funcione con «Desktop site», como Gmail [NV; no lo probé]. Prueba que falta: pedir también «Solicitar sitio de escritorio» en iCloud.com desde el iPhone.
- Si verifica la dirección destino y si conserva la firma del banco al reenviar: [NV]. Unos 20 toques con el inicio de sesión [I].

**Outlook.com / Hotmail** (support.microsoft.com bloqueado; esto es Microsoft Q&A, no documentación; la respuesta de 2025 la firma «Anonymous», solo la de 2026 es de «Microsoft External Staff»):
- «Currently, you cannot set rules or view automatic forwarding settings in either the browser or Outlook software on the mobile side» (respuesta anónima, mar 2025; autor [NV]; la pregunta está etiquetada «Outlook for iOS … For business», puede no valer para cuentas personales) [V]. Su sugerencia: un navegador de terceros en modo PC [V; no probado].
- Escritorio: Settings → Mail → Forwarding → «Enable forwarding», o Rules → «Forward to» [V una respuesta del mismo foro, mar 2026; el resto R].
- «Forwarding can sometimes switch off if Microsoft asks for an extra sign-in verification step or if the destination mailbox rejects forwarded messages» (mar 2026) [V]. Un correo que Cloudflare rechace por DMARC podría hacer que Outlook apague el reenvío [I].
- «Forward to» como regla manda un correo nuevo y rompe la firma del banco [I; no probé Outlook, solo el efecto de cambiar el asunto]. «Forward as attachment» [R] llevaría el original con su firma adentro; el lector de hoy no lo abre.

## 4. Recibir el correo de nuestro lado (duda 3)

### 4.1 Cloudflare: DMARC, SRS y Workers

Su documentación se movió: `email-routing/…` da 404; ahora está en `src/content/docs/email-service/` de `cloudflare/cloudflare-docs` (rama `production`), abierta por raw.githubusercontent.com [V].
- «For Email Routing, incoming emails are **rejected** if they fail authentication according to the sender's DMARC policy.» «The email must either pass SPF or be correctly signed with DKIM. Emails that fail both checks are rejected.» «Due to the nature of email forwarding, restrictive DMARC policies might make forwarded emails fail to be delivered.» [V `reference/postmaster.mdx`].
- SRS: Cloudflare lo aplica **al reenviar** a otra dirección [V]; nosotros recibimos en un Worker y no reenviamos, así que no nos toca.
- ARC: Cloudflare lo soporta y «Google also support[s] ARC» [V], pero la doc no dice que lo use para aceptar un correo con la firma rota: no contés con ARC [NV].
- Qué hace Gmail con la firma al reenviar: Google solo documenta lo que deben hacer los reenviadores hacia Gmail («Modifying the Subject … can cause forwarded messages to fail DKIM», answer/175365) [V]. De Gmail como reenviador no dice nada [NV]. Sin tocar, mi prueba pasa por DKIM [V]. **Se prueba con un correo real de cada banco.**
- Que los bancos ticos firmen con DKIM y su política DMARC: [NV] (sin DNS en este entorno).

**Worker → función de Netlify con `fetch`: sí.** Free permite 50 subrequests por correo y esperar el `fetch` no cuenta como CPU [V `workers/platform/limits.mdx`]. Mi Worker (20 líneas) no lee el correo: pasa los bytes con un secreto compartido y el destinatario, y rechaza con 550. **Defecto del prototipo [V código, `worker/src/index.mjs` línea 12]:** rechaza con 550 ante cualquier 404, no solo ante «la dirección no existe». Un 404 de Netlify por una ruta mal publicada haría rebotar todo como error permanente y Outlook puede apagar el reenvío (§3) [I]; es el error de 6j («404 que no es de la bóveda», v7.42). Corrección: 550 solo si el 404 trae `{"error":"direccion"}`; cualquier otro 404 es fallo temporal. Falta sumar esa prueba. Corrió en workerd local contra mi función en 127.0.0.1 [V]. En Cloudflare real: [NV].

**Costos [V docs]:** recibir con Email Routing, ilimitado en Free y Paid; Workers Free: 100.000 solicitudes al día y 10 ms de CPU por invocación; Paid: US$5 al mes. 1.000 personas × 60 correos al mes son 2.000 al día (los «60 al mes» son un supuesto mío [I], sin fuente). **Solo cuenta Cloudflare.** Netlify: ~1 invocación y entre 8 y 58 operaciones de Blobs por correo, porque la limpieza lee todos los sobres del buzón, y 1 invocación y hasta 50 lecturas cada vez que la app recoge [I, conteo sobre `buzon.mjs`]; precio [NV, docs.netlify.com bloqueado]. Dominio: precio [NV]. La doc avisa que en Free un manejador pesado puede dar `EXCEEDED_CPU`; por eso el Worker no parsea nada [I que quepa; no medí CPU].

### 4.2 Comparación

| | Recibir sin servidor de correo propio | Costo | Qué guarda el proveedor | Copia de su doc | Verifica la firma |
|---|---|---|---|---|---|
| **Cloudflare Email Routing + Worker** | Sí: MX a Cloudflare, el Worker llama a nuestra función [V] | Gratis; dominio aparte [V] | La doc no dice que guarde el cuerpo; el registro llega a 30 días y la vista previa es de lo **enviado** (~7 días) [V]; cuerpo de lo recibido: [NV] | **Sí**, GitHub [V] | Rechaza por DMARC y por «ni SPF ni DKIM»; no da veredicto al Worker, pero el registro de actividad (30 días) y la API de analítica muestran SPF, DKIM y DMARC, con remitente y dirección [V `logs.mdx`]: decirlo en el texto de privacidad |
| **Amazon SES** | Sí: MX a `inbound-smtp.<región>.amazonaws.com`; reglas a S3, SNS o Lambda [V] | [R] centavos por 1.000; precios bloqueados | Entrega por Lambda, SNS o S3; guarda solo si elegís S3 [V] | **Sí**, docs.aws.amazon.com [V] | **Sí**: el aviso trae `dkimVerdict`, `spfVerdict`, `dmarcVerdict` [V]; Lambda síncrona: 30 s [V] |
| Postmark inbound | Sí, a JSON y URL [R] | Desde el plan Pro, US$16,50 al mes [R] | 45 días por defecto, de 7 a 365 [R] | **No** (bloqueado; solo README en npm) | NV |
| Mailgun Routes | Sí [R] | Free: 1 ruta, sin copias, bitácora de 1 día; Basic US$15, 5 rutas [R, blogs] | Con plan pago, 5 a 30 días [R] | **No** (bloqueado) | NV |
| SendGrid Inbound Parse | Sí [R] | Sin plan gratis desde 2025 [R] | NV | **No**: la copia de GitHub dejó de mantenerse en 2021 [V] | NV |

Mi lectura [I]: **Cloudflare** si se quiere gastar cero en el correo (sin contar Netlify ni el dominio); **SES** si importa que otro dé el veredicto de la firma (una cuenta de AWS más, configuración más larga). Postmark, Mailgun y SendGrid no: pago, retención de su lado y doc inaccesible. Con (b), que el proveedor guarde 45 días el contenido choca con la idea.

## 5. Dominio (pregunta para Wilmer)

Cloudflare: «You must be using Cloudflare DNS to use Email Service» [V `get-started/route-emails.mdx`]. Una zona admite hasta 30 dominios de correo, contando el principal, así que sirve `entrada.<dominio>` [V `limits.mdx`]. `workers.dev` no recibe correo [I].
- **¿Homecoming tiene dominio propio?** En el repo no hay ninguno (busqué en ESTADO.md, spec y síntesis) [V ausencia]; `entrada.homecoming.cr` fue solo un ejemplo del 29 set.
- Si lo tiene: ¿dónde está su DNS? Cloudflare lo exige; el sitio puede seguir en Netlify con registros en Cloudflare [I].
- Si no: comprar uno solo para el correo, sin tocar lo actual. Precio: [NV].
- SES no pide mover el DNS, pero sí verificar el dominio, publicar un MX y dar permisos [V `receiving-email-setting-up.html`, según el escéptico].

## 6. Leer el correo y comprobar que es del banco

**¿Servidor o teléfono?** Partido:
- **Servidor** (en tránsito, antes de sellar): firma y remitente, decodificar MIME a texto, descartar códigos, evitar repetidos. Genérico y estable.
- **Teléfono** (con el sobre ya abierto): monto, moneda, tipo y comercio. `lector.mjs` corrió igual en Node, Chromium y WebKit: JavaScript simple, sin lookbehind. Lee BAC compra `CRC 22,000.00`, BAC transferencia `5.000,00 CRC`, BAC pago de tarjeta `99,999.99 CRC`, BN `CRC 3525,00`, Promerica `CRC: 1,234.00`; BCR sin moneda lo pregunta [V sobre texto inventado con esos formatos, no sobre correos reales].
- Por qué en el teléfono: con (b) el servidor no debería guardar ni procesar lo leído; el lector viaja con la app y se prueba con muestras; lo que no entiende cae a «Pegar» y a preguntar. **Costo:** cada cambio de formato exige publicar la app y el servidor no se entera de qué falla; quedan contadores sin contenido (`banco`, `codigo`, `no-verificado`, `repetido`). Un contador de «el lector no entendió» lo tendría que reportar el teléfono: decisión de privacidad aparte [I].
- Reglas de A4: el monto es el número que sigue a «Monto» o «TOTAL», **nunca el último**; `1.234` es ambiguo y se pregunta; una **transferencia recibida** es entrada, no pago de deuda; solo «pago de tarjeta» y pagos a un banco o préstamo son candidatos a «Ya pagué». Todo pasa por «Por confirmar».

**Correos falsos.**
- Cuenta la **alineación**: firma DKIM válida cuyo dominio es el del «From» (o su subdominio), y ese dominio está en la lista de bancos. Un falso firmado por otro dominio da `dkim=pass` y `dmarc=fail` [V].
- El reenvío debe conservar la firma. Si llega rota (asunto cambiado, cuerpo re-codificado), se tira y se cuenta. Sigue pendiente la alerta «hace 10 días no llega nada de tu banco» (la pidió A).
- La dirección es un secreto de 100 bits (20 letras y números). El mismo `Message-ID` no entra dos veces **en 7 días; después sí** [V ataque C]. Un correo sin `Message-ID` nunca se revisa como repetido y la fecha del correo no se compara con la de hoy [V código]: corrección, rechazar lo que traiga un `Date` de hace más de 7 días o venga sin `Message-ID`. Un buzón guarda hasta 50 sin leer y vencen a los 7 días [V prototipo]. **Pasado 50, lo nuevo se pierde:** el aviso 51 recibe 202 y se tira sin que ningún contador lo registre, y `d/` se escribe antes de revisar el tope [V ataque D]. Corrección: contar «lleno» en el buzón y que la app diga «Se perdieron N avisos: abrí la app más seguido».
- No confiar en un `Authentication-Results` que venga en el correo: lo puede escribir cualquiera; verificamos nosotros con la firma [I].
- Lista de dominios (de código de terceros en A4, algunos cambian por fecha): `notificacionesbaccr.com`, `baccredomatic.cr`, `baccredomatic.com`, `bancobcr.com`, `bncr.fi.cr`, `promerica.fi.cr`, `bancopopular.fi.cr` [V código de terceros, no de los bancos].

**Códigos de seguridad.** BCR puede mandar por correo el código de compras en línea [R, comprobantes-A]. El servidor lo reconoce por palabras (código, clave, contraseña, OTP, PIN, token, verificación) y **lo tira sin guardar** [V prototipo]. Cautelas: lo ve en tránsito y hay que decirlo; **tal como está, puede tirar todos los avisos de un banco si su pie usa «clave», «código de autorización», «token» o «PIN»:** la expresión revisa el asunto y todo el cuerpo, y los formatos de A4 §4 vienen recortados con «…» justo donde va el pie, así que «A4 no lo activa» no prueba nada [V ataque B del escéptico, con pies que inventé]. La persona solo vería «0 avisos». Corrección antes de construir: filtrar por el asunto y por frases de código («su código es», «código de verificación») en las primeras líneas, no por palabras sueltas en todo el texto; contar los descartes por banco; sumar el caso a `test-buzon.mjs`; probarlo con correos reales completos de cada banco. El aviso de confirmación de Gmail se salta el filtro a propósito, solo si viene de `forwarding-noreply@google.com` con firma alineada y mientras la app lo espera (§2).

## 7. Diseño para (b) y qué cambia con (c)

**Piezas (contadas):**
- **Una función de Netlify** `/api/correo/*` junto a `sync.mjs`, con la forma de `boveda.mjs`: `PUT/DELETE /m/<id>` (registrar y borrar el buzón), `GET/DELETE /c/<id>` (recoger y borrar), `POST /entrada` (solo el Worker, con secreto). Dos dependencias nuevas. La tienda necesita `list` por prefijo; Netlify Blobs lo trae [V README de @netlify/blobs 11.1.3]. Su README no menciona vencimiento [I: lo hace la función al recibir y al recoger].
- **Un Worker** (1 archivo) y su ruta en el dominio.
- **En la app:** un par ECDH P-256 que genera el teléfono; la privada va dentro del **paquete cerrado del respaldo** (6j) para que otro teléfono con la clave de rescate también abra; una pantalla «Correos del banco» (crear dirección, instrucciones por proveedor, estado); el lector; «Por confirmar» (propuesto en A5).
- **Esfuerzo:** servidor, **medio** (6 rutas, 2 piezas de Cloudflare, pruebas ya escritas en el prototipo). Lector e instrucciones por banco y por proveedor: **alto**, y no termina.

**Qué ve el servidor con (b):** el correo entero mientras lo revisa (igual que Cloudflare en tránsito); cuándo llega, de qué dominio, el tamaño y los contadores. **Qué no:** nada guardado en claro ni lo que el teléfono lee; lo guardado solo lo abre una llave que no tenemos [V prototipo].

**Para el spec 6j (antes del código):** «Nosotros no la podemos abrir» vale para el respaldo, **no** para el buzón. Frase propuesta (de la síntesis del 29 set): «Una máquina nuestra revisa quién lo manda y si trae códigos, y lo cierra con la llave de tu teléfono. Nadie lo guarda abierto ni lo usa para mercadeo.» Y «Activar», «Conectar otro teléfono», «Sacar a los otros teléfonos» y «Borrar mi copia» tocan esa llave: al rotar la clave hay que abrir lo pendiente antes [I]. Además, «Apagar» y «Borrar todo» borran el buzón y la app dice: «Borrá también el filtro en Gmail: si no, Gmail sigue mandando los correos de tu banco a nuestra dirección (que ya no los guarda)». Si no, el filtro sigue mandando y el Worker rebota con 550 o el correo se guarda [I; 6j deja la copia en el servidor tras «Borrar todo»].

**Qué cambia con (c)** (el servidor guarda el aviso en claro hasta que la app lo recoge):
- Se va todo lo de llaves: sin par ECDH, sin sellar, sin meter la privada en el respaldo, sin rotarla. Es lo más simple.
- El lector puede ir en el servidor y entregar solo `{monto, moneda, comercio, fecha}`; el servidor ve qué formatos se rompen y los arregla sin publicar la app.
- A cambio, lo guardado lo lee quien tenga acceso a Netlify (Wilmer, Netlify, una fuga): montos, comercios, últimos 4 dígitos. El texto de privacidad se reescribe y «el servidor no ve números ni nombres» deja de valer para el buzón. Un código de seguridad que se escape quedaría en claro.
- No cambia: Cloudflare, el Worker, el dominio, la verificación de firma ni los toques de la persona.

## 8. Tabla final: ¿se puede configurar desde el teléfono?

| Correo | Teléfono | ¿Desde el teléfono? | Toques [I] | Qué falla | Fruto seguro |
|---|---|---|---|---|---|
| Gmail | iPhone | Solo en Safari con «sitio de escritorio» [V cómo pedirlo; que Gmail lo acepte: R]; la app no puede [V] | ~27 + 3 pegadas | «Reenviar todo» marcado sin querer; ventana «Proceed» en móvil [NV]; firma del banco tras el reenvío [NV]; aviso de la primera semana [V] | **Medio-bajo** hasta probarlo |
| Gmail | Android | Chrome con «Desktop site» [V]; la app no puede [V] | ~27 + 3 pegadas | Igual | **Medio-bajo** |
| iCloud | iPhone | iCloud.com/mail: Apple lo lista para iPhone y se contradice; reglas en el teléfono [NV] | ~20 | Que no existan los ajustes en esa vista; firma tras el reenvío [NV] | **Bajo-medio** |
| iCloud | Android | Apple no lo documenta; quizá con «Desktop site» [NV] | — | Sin camino documentado | **Bajo** |
| Outlook / Hotmail | iPhone | No, según una respuesta anónima: «cannot set rules or view automatic forwarding settings» en navegador ni app [V cita; autor NV] | — | Navegador de terceros en modo PC (no probado); Outlook apaga el reenvío [V foro] | **Bajo** |
| Outlook / Hotmail | Android | Igual | — | Igual | **Bajo** |

«Fruto seguro» mide si el camino termina en un pago anotado para una persona típica con una sola configuración. El reenvío tiene una sola, pero larga, desigual por proveedor y **sin prueba con una cuenta real**. **Corrige a A5, camino 5:** no es «una regla» de reenvío sino unos 27 toques (35 o más con inicio de sesión y cambios de app [I]) en modo escritorio para Gmail, y no hay camino documentado en Outlook; fruto seguro **medio-bajo**, no alto. Sigue valiendo la síntesis: es para después de la beta; antes, «Pegar» (3 toques, sin servidor) y «¿Ya pagaste?» (A5, camino 1).

## 9. Lo que no se sabe y pruebas de 2 minutos

**Lo que no se sabe (por orden de daño):**
1. Si los bancos ticos firman con DKIM, con qué dominio y qué política DMARC.
2. Si el correo, reenviado por el filtro de Gmail o la regla de iCloud, llega a Cloudflare con la firma entera.
3. Si Gmail en Safari abre los ajustes completos y deja crear el filtro; si «Proceed» funciona en móvil.
4. Si el aviso de confirmación de Gmail trae código y enlace, de qué remitente y con qué texto.
5. Si en iPhone existen Settings y Rules en iCloud.com/mail.
6. Qué guarda Cloudflare del correo que pasa por el Worker, y cuánto tiempo.
7. Cómo reintenta Cloudflare si el Worker lanza un error, y cuánto cuerpo y tiempo acepta Netlify (docs.netlify.com bloqueado).
8. Si el banco avisa por correo **cada pago de deuda** o solo cada compra (viene de A5).
9. Lo que Gmail marca como spam no se reenvía [V Google 10957, línea 28]: un aviso del banco en spam no llega.

**Pruebas de 2 minutos para Wilmer:**
- **Gmail de escritorio, 1 minuto:** abrir un correo de su banco → ⋮ → «Mostrar original». Anotar `DKIM: PASS con el dominio …` y `DMARC: PASS` (captura tapando datos). Responde el punto 1 sin servidor.
- **iPhone, 2 minutos:** Safari → `gmail.com` → AA → «Solicitar sitio web de escritorio» → engranaje → «Ver todos los ajustes». ¿Se ve la pestaña «Reenvío y POP/IMAP»? Y `icloud.com/mail`: ¿hay engranaje con «Settings» y «Rules»? Sin crear nada.
- **Preguntas:** ¿tiene dominio, y dónde está su DNS? ¿Qué correo usa su familia?

## Fuentes evaluadas

1. Ayuda de Gmail (support.google.com/mail: 10957, 6579, 6562 Android e iOS, 175365) y de Chrome para Android (chrome/answer/13514529): primarias, leídas con curl el 6 oct. Explican la interfaz; no dicen qué hace Gmail con la firma al reenviar.
2. Guía de iCloud (support.apple.com/guide/icloud: mm6b1a3960, mm6b1a3f8a, mm6b1a17e3) y 105119: primarias; 105119 se contradice entre párrafo y lista. Guía de iPhone, Safari (iphb3100d149): primaria.
3. Microsoft Q&A (learn.microsoft.com/answers 4711391 y 5827249): foro oficial; no es documentación; la de 2025 es anónima y de «Outlook para iOS, empresas»; solo la de 2026 es de personal de Microsoft.
4. Docs de Cloudflare en GitHub (`cloudflare/cloudflare-docs`, `production`, `email-service/…` y `workers/platform/…`): del vendedor, abierta y vigente. Armé la lista de páginas probando rutas; puede haber otras que no vi.
5. Docs de AWS SES (docs.aws.amazon.com/ses y general/ses): del vendedor, primaria. Precios: no abrieron.
6. README de `@netlify/blobs` 11.1.3 (npm): del vendedor. De Netlify Functions no hay doc.
7. WebSearch, solo para Postmark, Mailgun y SendGrid [R]: incluye blogs de reseñas con incentivo comercial; un resumen dijo algo falso de iCloud en iPhone (lo corregí con la fuente primaria).
8. Del repo: `comprobantes-A.md`, `comprobantes-verificacion.md`, `A4-bancos-ticos.md`, `A5-camino-por-correo.md`, `S2-atajos-iphone.md`, spec 6j, `servidor/boveda.mjs`. Sobre bancos sigue siendo código de terceros.
9. Prototipo propio (mailauth, postal-mime, wrangler, Chromium 141, WebKit 26.6). Sesgo: lo escribí y lo probé yo; con dominios y correos inventados. Muestra la lógica, no a los bancos.

## Hosts bloqueados

Los necesité y no abrieron (no los rodeé): `support.microsoft.com`, `developers.cloudflare.com`, `postmarkapp.com`, `documentation.mailgun.com`, `help.mailgun.com`, `www.twilio.com` (docs de SendGrid), `d2w67tjf43xwdp.cloudfront.net`, `aws.amazon.com` (precios de SES), `docs.netlify.com`, `api.github.com`, `dns.google` y `cloudflare-dns.com` (DNS de los bancos); sin DNS en el entorno ni `dig`. Abrieron sin estar en la lista: `learn.microsoft.com` y `docs.aws.amazon.com`. La herramienta de GitHub negó `cloudflare/cloudflare-docs`; usé `raw.githubusercontent.com`.

## Cómo llegué aquí

- **Supuse** que «iPhone y Android» incluye a quien solo tiene teléfono, que el correo del banco llega a un Gmail, iCloud o Hotmail, y que la firma del banco sobrevive al reenvío. Lo último es lo más frágil: lo probé con firmas mías, no con las de los bancos.
- **Pesé más** las páginas primarias de Google y Apple y la documentación de Cloudflare que los resúmenes del buscador (que se equivocó con iCloud). Pesé menos mi recuerdo del correo de confirmación de Gmail: por eso está como [NV].
- **Dudo** del conteo de toques (es mío), de la contradicción de Apple, de que Microsoft hable de «For business», del CPU de mi Worker en Cloudflare real (no lo medí) y de lo que acepta Netlify.
- **Sesgos:** construí el prototipo y me inclino a verlo viable; lo contrapesé con el veredicto de «no es fruto seguro». Prefiero lo que un script puede probar, y eso favorece a Cloudflare (tiene doc en GitHub) sobre SES y los demás. Diseñé el lector con formatos conocidos, no con correos reales: el riesgo de que falle más de lo que muestra es alto.
