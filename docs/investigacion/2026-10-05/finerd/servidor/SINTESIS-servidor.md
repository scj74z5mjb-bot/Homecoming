# Pagos que llegan solos, ahora con servidor: qué construir y en qué orden

6 oct 2026 (UTC). Para Wilmer. Sale de S1–S6 y sus escépticos. Marcas: [V] leído o probado con algo que corrí · [R] resumen del buscador · [I] inferencia · [NV] no verificado. **Nada se probó en iPhone, Android ni Netlify real.** Diseño para (b): el servidor ve el aviso un instante y lo guarda sellado con una llave de tu teléfono.

## En corto

1. **Primero lo seguro y sin servidor:** «Por confirmar», «Pegar» y «¿Ya pagaste?» el día que vence. Todo lo demás termina en esa bandeja.
2. **Con servidor, lo más cercano a «solo» es el atajo de iPhone** («Mensaje» o «Correo») hacia un buzón sellado: una configuración, 26–31 toques, una vez, con guía.
3. **Ninguno es fruto seguro hoy:** nadie probó qué entrega el disparador. Tu prueba de 15 minutos decide si se construye el buzón; sin ella no se empieza.
4. **Android:** pegar (4–5 toques). Lo automático pide automatizador o app nativa: no es para el barbero.
5. **El correo reenviado** es lo más caro y menos seguro: dominio, Cloudflare, 27 a 35 toques. Después de la beta.
6. **Con (b) no se puede decir «no lo vemos»:** el texto pasa un instante por el servidor. Con (c) se guarda abierto 14 días: más simple, más daño si se filtra.
7. **Antes de código:** reescribir 6j y 6e9 B, abogado (14 preguntas nuevas) y tus pruebas.
8. **Costo:** sin medir en Netlify real; ver la nota de costo.

## Los escenarios con servidor

Reemplaza los seis caminos de A5. Toques: con el de confirmar; entre paréntesis, si hay que elegir la deuda.

| # | Escenario y qué captura en Costa Rica | Sistema | Configuración única | Toques | Fruto seguro |
|---|---|---|---|---|---|
| 1 | **«¿Ya pagaste?»** el día del vencimiento, en la app: la cuota que el plan ya conoce | Los dos | Ninguna | 2 | **Sí.** Sin banco ni permisos. Hoy hay «Ya pagué» (v7.55, sin aprobar), no la pregunta |
| 2 | **«Pegar»** el SMS, correo o aviso a «Por confirmar» | Los dos | Ninguna | 3–4 iPhone, 4–5 Android | **Sí,** si la persona lo hace. Lector sin SMS reales [V A4] |
| 3 | **Android:** pegar; compartir a Homecoming | Android | Ninguna | 4–5 | Pegar sí. Compartir [NV]: Mensajes solo trae «Reenviar» y «Copiar» [V]. Automático, no |
| 4 | **Atajo «Mensaje»:** SINPE Móvil (la ley pide SMS) y SMS de bancos | iPhone | 26–29 toques, 3 apps [I] | 2 (3) | **Medio.** Cero SMS ticos reales; el de más riesgo de códigos |
| 5 | **Atajo «Correo»:** compras y pagos de BAC, SINPE de BAC y BCR; el Popular, SINPE solo por correo [V A4] | iPhone | 28–31 toques; cuenta en Mail de Apple [I] | 2 (3) | **Medio.** Gmail dentro de Mail llega hasta 15 min tarde [R]; remitente falsificable |
| 6 | **Aviso push:** «Hoy vence…», «Llegó algo por confirmar» | iPhone instalada (iOS 16.4+), Android Chrome | «Avisarme» y permiso (2 toques) | 2 | **Medio.** Permiso en frío 5–10 % [R]; Chrome lo retira si no entrás [V] |
| 7 | **Correo reenviado, Gmail** | Los dos | 27–28 toques y 3 pegadas, con «sitio de escritorio»; 35+ con inicio de sesión [I] | 2 | **Bajo** hasta pasar las pruebas. La app de Gmail no trae reenvío [V] |
| 8 | **Correo reenviado, iCloud y Outlook** | iPhone; Android sin camino documentado | iCloud: 18–22 toques por regla, una condición [V Apple; I toques] | 2 | **Bajo.** Outlook apaga reglas solo [V foro] |
| 9 | **Atajo Wallet:** solo compras con Apple Pay; sirve a «Tu mes», no a deudas | iPhone | ~24 toques [I] | 2 | **Bajo** para deudas |
| 10 | **Atajo «Notificación»** (iOS 27) | iPhone | ~24 toques [I] | 2 (+1) | **Bajo:** no está entre las automáticas [V guía] |

| # | Qué ve el servidor con (b) | Costo por mes | Falta probar |
|---|---|---|---|
| 1–3 | Nada | 0 | Pregunta por construir; muestras reales |
| 4–5 | El aviso entero un instante; guarda el sobre ≤14 días; hora, tamaño, IP | Netlify (nota) | Qué entrega el disparador; si corre sin preguntar |
| 6 | Dirección de push, días y horas **en claro**. Sin deuda ni monto. Más que (b) | Netlify; Apple y Google, 0 [V] | Qué abre el toque; aceptación |
| 7–8 | El correo entero; también lo ven Gmail y Cloudflare | Cloudflare 0 (US$5 si el CPU pasa 10 ms); dominio ≈ US$1–6 [R] | DKIM de los bancos; firma tras reenviar |
| 9–10 | Comercio, monto, tarjeta / lo que muestre la app | Netlify | Qué mandan los bancos ticos [NV] |

**Costo [R, tarifas de Netlify; docs bloqueadas]:** lo nuevo suma 22 / 184 / 1.802 créditos al mes (100 / 1.000 / 10.000 personas); todo junto, US$1–6, 10–25 y 41–91. Lo que más pesa ya se paga hoy: la app de 3,77 MB y cada deploy; 20 deploys agotan el plan gratis.

## Cómo funciona el buzón sellado

1. Al activar, tu teléfono crea un candado (se reparte) y una llave (no sale nunca). El servidor recibe solo el candado y un código para depositar, que va en el atajo; otro para recoger se queda en el teléfono.
2. Pegás el código al instalar el atajo. Cuando llega el aviso del banco, el atajo lo manda al servidor.
3. El servidor lo lee un instante, tira lo que parece código de seguridad, lo cierra con el candado y guarda solo el sobre. Nada legible queda guardado.
4. Al abrir la app, baja los sobres, los abre con tu llave, lee monto, fecha, comercio y referencia, y los pone en «Por confirmar». Guarda eso, no el correo entero.
5. Vos tocás «Anotar» o «Descartar». Solo ahí entra al plan; el servidor borra el sobre. Si no abrís la app, se borra a los 14 días.
6. «Apagar» borra el buzón. Hay que borrar también la automatización en Atajos: si no, el iPhone sigue mandando avisos que nadie guarda.

Probado [V, reproduje 34 de 34]: Node sella y Chromium abre; la llave equivocada y un byte cambiado no abren. **Con (c)** no hay llaves ni caso «perdí la llave», el lector por banco vive en el servidor (arreglos sin versión nueva) y el push puede decir monto. A cambio, quien filtre el almacén lee montos, comercios y últimos 4 dígitos, y pesa más ante la Ley 8968 [R].

## Por fases

**Fase 0, decidir y escribir.** Reescribir 6j («Nosotros no la podemos abrir» vale solo para el respaldo), 6e9 B («Nunca… Atajo de iOS», «No entra: push») y la pantalla «Pagos que llegan solos». Tus pruebas, abogado, plan de Netlify. *La destraba:* tus decisiones 1–6.

**Fase 1, sin servidor nuevo.** Hoja «Por confirmar» (anotar, descartar, elegir deuda); botón «Pegar» con lector por banco; tarjeta «¿Ya pagaste?» en Hoy; arreglar `sw.js` si hay compartir. Pruebas que pueden fallar: lector contra muestras reales (`1.234` pregunta; transferencia recibida no es pago); `mathcheck` con el pago anotado; pegar no cambia saldos hasta anotar. *La destraba:* las 15 muestras de 5 bancos que ya pide 6e9 B.

**Fase 2, buzón y atajo de iPhone.** Servidor: 7 rutas (registrar, depositar, listar, borrar avisos, estado, cambiar código, borrar buzón) en función y tienda aparte; `list` por prefijo; arreglar primero srv-1; cambiar código con 409; tope atómico; barrido. App: 6 funciones, 1 sección en Ajustes con guía, «Probar», textos ES y EN, `DELETE` en «Borrar todo» y «Borrar mi copia». Atajo firmado una vez, por enlace de iCloud. Pruebas que fallan con los prototipos [V]: 20 depósitos a la vez pasan el tope (119, S1); cambiar código con carrera deja los dos códigos en 401 (S1); un correo de 9 KB con monto da 413 (S2); de cuatro textos de código, dos pasan y dos caen mal (S2). *La destraba:* fase 0, tu prueba de 15 minutos y Netlify real, en enlace aparte (regla 12).

**Fase 3, con compuerta cada una.** *Push:* 3 rutas, 1 función por hora, llave VAPID, 1 fila en Ajustes, 2 manejadores en `sw.js` y espejo en IndexedDB con idioma, unas 6 frases ES/EN. Compuerta: 5 personas aceptan «Avisarme». *Correo reenviado:* 1 Worker, 6 rutas, dominio, instrucciones por proveedor. Compuerta: DKIM PASS, dominio y abogado (N6). Wallet y «Notificación» no se construyen.

## Lo que tenés que decidir

1. **(a), (b) o (c).** Recomiendo **(b):** poco más código que (c) y lo guardado queda cerrado.
2. **Compuerta de la fase 2:** buzón solo si tu prueba de 15 minutos sale bien.
3. **SMS o correo primero:** el que tu banco avise por cada pago; si los dos, SMS (no depende de Mail ni de Gmail).
4. **Un buzón por teléfono** (llave fuera del respaldo), no por plan: en pareja, uno no recoge lo del otro.
5. **14 días, 100 avisos, sale el más viejo, 64 KiB.** Números del autor, no medidos.
6. **Texto de «Pagos que llegan solos»** y de «Apagar» con la automatización (S1 §6).
7. **Códigos de seguridad:** el código ya salió del teléfono antes de cualquier filtro. Recomiendo filtro en el atajo, en la app y uno estrecho en el servidor, y decirlo.
8. **Quién cifra el aviso del push:** el servidor (menos piezas; si lo roban, mandan texto falso) o el teléfono (sube avisos sellados). Recomiendo el servidor, con texto fijo [I]; se decide en la fase 3.
9. **Dominio propio:** ¿tenés uno y dónde está su DNS? Solo el correo reenviado lo pide. No comprar todavía.
10. **Abogado** antes de que alguien externo active el buzón; **plan de Netlify** de la cuenta (si es de antes del 4 set 2025, las tarifas no aplican [R]); **revisión de criptografía** del sellado (armado a mano, no es HPKE).

## Lo que no se sabe

Qué entrega cada disparador; si el envío corre sin preguntar y acepta un encabezado `Authorization` (si no, el token va en la ruta y queda en registros de Netlify); si la automatización viaja en el enlace; si tu banco avisa cada pago [NV]. Netlify real y Safari. La ley, de segunda mano.

## Pruebas en tu teléfono

1. **2 min:** tu versión de iOS (Ajustes → General → Información).
2. **2 min:** ¿tu banco avisa **cada pago** por SMS, correo o los dos, y en cuánto tiempo? Captura sin montos.
3. **15 min:** atajos con disparador «Mensaje» y «Correo» y «Mostrar notificación» con la entrada. ¿Qué entregan? ¿Corren bloqueados y sin preguntar? Compartilos por enlace de iCloud: ¿trae la automatización? ¿sale la pregunta de importación?
4. **2 min:** Safari → gmail.com → sitio de escritorio: ¿se ve «Reenvío y POP/IMAP»? En Gmail de escritorio, «Mostrar original» de un correo del banco: ¿DKIM PASS?
5. **1 min, con Android:** mantené un SMS: ¿hay «Compartir» a otras apps?

## Errores y contradicciones entre informes

- **A5 camino 5** («una regla», fruto alto) vs S3 y S6: manda S3/S6. Gmail personal no tiene vía automática [V API]; 24–35 toques [I]; fruto bajo.
- **A5 §2** («iOS no siempre abre la dirección exacta [V WebKit 13878]») vs S4: 13878 no lo dice; es [R] de foros. La app arma la pregunta sola.
- **A5 camino 2** («el correo es el canal gratis por ley») vs A4 y S5: art. 38–39 cubren transferencias; en compras el banco elige un canal gratis, quizá SMS o push (art. 18–19). Manda A4/S5, que leyeron el reglamento.
- **Llave:** S1 (por teléfono), S2 (derivada de la clave de rescate), S3 (dentro del respaldo). Manda S1: P-256 anda desde iOS 16.4, X25519 pide iOS 17 [V MDN]; S2 admite que en pareja uno recoge lo del otro. Costo: sin la llave no se borra el buzón viejo [I].
- **Límites:** S1 100 avisos, 14 días, 64 KiB; S3 50 y 7; S2 200 y 8 KB. Manda S1: con 8 KB se rechaza todo correo de banco [V, reproduje].
- **Filtro de códigos** (S2, S3): huecos en los dos sentidos [V, reproduje]; es una capa, no una barrera.
- **Toques:** S1 26–29, S5 «24»; manda S2: 26–31. Gmail: S3 ~27 (teléfono), S6 ~24 (computadora). iCloud: S3 dudaba del iPhone; manda S6 (guía de Apple: Ajustes → iCloud → Mail → Reglas).

## Fuentes

- **Apple** (Atajos, iPhone, iCloud, WWDC26 310, WebKit) y **Google** (Gmail, Cloud, Play, Wallet, Chrome): primarias; dicen cómo se usa, no qué pasa en un teléfono.
- **Microsoft** (Learn primaria; Q&A foro, respuesta de 2025 anónima), **Cloudflare, AWS, `@netlify/blobs`** (vendedor), **BCCR** (reglamentos; primarias; no hay banca abierta).
- **Código de terceros** (smsledger, 41 correos de BAC): un autor; compras, no deudas. **Buscador [R]:** tarifas de Netlify, Ley 8968, aceptación del push (blogs de vendedores).
- **Prototipos S1–S5 y mis re-corridas** (Node 22.22, Chromium 141): sin Safari, iPhone ni Netlify.

Hosts bloqueados: no abrí ninguno; los frentes no pudieron abrir `docs.netlify.com`, `developers.cloudflare.com` ni `support.microsoft.com`.

## Cómo llegué aquí

- **Supuse** que «una configuración única» se mide en toques y que el barbero no tiene computadora.
- **Pesé más** lo que un escéptico reprodujo. Reproduje ataques de S1, S2 y S3.
- **Dudo** de los conteos de toques, del fruto «medio» de los atajos y de la criptografía, probada por quien la escribió.
- **Sesgos:** me inclinan lo que se puede correr, la privacidad y los informes de la casa. Falta la revisión independiente (regla 12).
