# Pagos que llegan solos, ahora con servidor: qué construir y en qué orden

*Corregida el 6 oct con la revisión final (escepticos/revisor-sintesis.md): 28 cambios.*

6 oct 2026 (UTC). Para Wilmer. Sale de S1–S6 y sus escépticos. Marcas: [V] leído o probado con algo que corrí · [R] resumen del buscador · [I] inferencia · [NV] no verificado. **Nada se probó en iPhone, Android ni Netlify real.** Diseño para (b): el servidor ve el aviso un instante y lo guarda sellado, hasta 14 días, con una llave de tu teléfono; nada entra al plan sin un toque.

## En corto

1. **Primero lo seguro y sin servidor:** «Por confirmar», «Pegar» y «¿Ya pagaste?» el día que vence. Todo termina ahí.
2. **Con servidor, lo más cercano a «solo» es el atajo de iPhone** («Mensaje» o «Correo») hacia un buzón sellado: una configuración de 26–31 toques, con guía.
3. **Ninguno es fruto seguro hoy:** nadie probó qué entrega el disparador. Tu prueba de 15 minutos con el POST decide si se construye el buzón; sin ella no se empieza.
4. **Android:** pegar (3 (4) toques). Lo automático pide automatizador o app nativa.
5. **El correo reenviado** es lo más caro y menos seguro: dominio, Cloudflare, 27 a 35 toques. Solo Outlook lo arma la app (la regla, 7–10 toques) y no se sabe si dura. Después de la beta.
6. **Con (b) no se puede decir «no lo vemos»:** el texto pasa un instante por el servidor. Con (c) se guarda abierto: más simple, más daño si se filtra.

## Los escenarios con servidor

Reemplaza los seis caminos de A5. **Una regla de toques para los once:** desde que abrís la app o tocás el aviso hasta que el pago queda anotado, con el toque de confirmar; entre paréntesis, si hay que elegir la deuda. Copiar un mensaje, que pasa antes, no cuenta. Cambió «Pegar» (iPhone 4 (5), Android 3 (4) [I]) y el «(3)» del correo reenviado.

| # | Escenario y qué captura | Sistema | Configuración única | Toques | Fruto seguro |
|---|---|---|---|---|---|
| 1 | **«¿Ya pagaste?»** el día del vencimiento, en la app: la cuota que el plan ya conoce | Los dos | Ninguna | 2 | **Sí.** Sin banco ni permisos. Hoy hay «Ya pagué»; la tarjeta «Tu próximo pago» (v7.55) espera tu visto bueno; la pregunta no existe |
| 2 | **«Pegar»** el SMS, correo o aviso a «Por confirmar» | Los dos | Ninguna | 4 (5) iPhone, 3 (4) Android | **Sí,** si la persona lo hace. Lector sin SMS reales [V A4] |
| 3 | **Android:** pegar; compartir a Homecoming | Android | Ninguna | 3 (4) | Pegar sí. Compartir [NV]: Mensajes solo trae «Reenviar» y «Copiar» [V] |
| 4 | **Atajo «Mensaje»:** SINPE Móvil (la ley pide SMS) y SMS de bancos | iPhone | 26–29 toques, 3 apps [I] | 2 (3) | **Medio.** Cero SMS ticos reales; el de más riesgo de códigos |
| 5 | **Atajo «Correo»:** compras y pagos de BAC, SINPE de BAC y BCR; el Popular, SINPE solo por correo [V A4] | iPhone | 28–31 toques; cuenta en Mail de Apple [I] | 2 (3) | **Medio.** Gmail en Mail se revisa cada 15 minutos en el mejor caso; más si está «cada hora» o «manual» [R]; remitente falsificable |
| 6 | **Aviso push:** «Hoy vence…» (los dos, sin buzón) y «Llegó algo por confirmar» (solo con buzón: iPhone, con el atajo; Android, con el correo reenviado, fase 3) | iPhone instalada (iOS 16.4+), Android Chrome | «Avisarme» y permiso (2 toques) | 2 (3) | **Medio.** Permiso en frío 5–10 % [R]; Chrome lo retira si no entrás [V] |
| 7 | **Correo reenviado, Gmail** | Los dos | ~35 toques y 3 pegadas si no tenés sesión de Gmail en Safari (lo común), 27–28 si la tenés; «sitio de escritorio» [I] | 2 (3) | **Bajo** hasta pasar las pruebas. La app de Gmail no trae reenvío [V] |
| 8 | **Correo reenviado, iCloud** | iPhone; Android sin camino documentado | 18–22 toques por regla, una condición [V Apple; I toques] | 2 (3) | **Bajo.** Deja pasar códigos de seguridad [I] |
| 9 | **Correo reenviado, Outlook (la app crea la regla):** Graph la arma sin entrar a Outlook, en cuentas personales y sin administrador [V Microsoft Learn] | iPhone y Android | 7–10 toques, más correo y contraseña o un código [I] | 2 (3) | **Bajo** hasta ver una regla viva una semana: Outlook a veces apaga las reglas de reenvío (otra verificación o destino que rechaza) [V foro] |
| 10 | **Atajo Wallet:** solo compras con Apple Pay; sirve a «Tu mes», no a deudas | iPhone | ~24 toques [I] | 2 (3) | **Bajo** para deudas |
| 11 | **Atajo «Notificación»** (iOS 27) | iPhone | ~24 toques [I] | 2 (3), +1 si pide confirmar | **Bajo:** no está entre las automáticas [V guía] |

**Qué ve el servidor con (b), y costo por mes:**

- **1–3:** nada; costo 0.
- **4–5:** el aviso entero un instante; guarda el sobre ≤14 días; hora, tamaño, IP. Netlify (nota).
- **6:** dirección de push, días y horas **en claro**; sin deuda ni monto; más que (b). Netlify; Apple no pide cuenta de desarrollador [V]; costo directo 0 [I].
- **7–9:** el correo entero; también lo ven tu proveedor de correo y Cloudflare. Cloudflare 0 (US$5 si el CPU pasa 10 ms); dominio: `.cr` ≈ US$6 al mes [R], `.com` ≈ US$1 [NV].
- **10–11:** comercio, monto, tarjeta / lo que muestre la app, un instante; guarda el sobre sellado. Netlify.

**Costo [R, tarifas de Netlify; docs bloqueadas]:** lo nuevo (funciones, Blobs, push) suma 22 / 184 / 1.802 créditos al mes con 100 / 1.000 / 10.000 personas: de US$0,15 a US$18. Todo junto, con 4–12 versiones al mes: US$1–6, 10–25 y 41–91; el dominio (US$1–6) va solo si hay correo reenviado. Con 30 versiones al mes, el ritmo de hoy: unos US$9, 20 y 170 solo de Netlify, casi todo por el peso de la app (3,77 MB comprimida) y los deploys, que ya se pagan hoy [I, `costos.py` de S5].

## Cómo funciona el buzón sellado

1. Al activar, tu teléfono crea un candado (se reparte) y una llave (no sale nunca). Al registrar, el servidor recibe el candado y las huellas de dos códigos: el de depositar va en el atajo; el de recoger lo usa la app al bajar y no se guarda en el servidor.
2. Pegás el código al instalar el atajo, que manda el aviso del banco al servidor.
3. El servidor lo lee un instante, tira lo que parece código de seguridad, lo cierra con el candado y guarda solo el sobre, más la hora, el tamaño y la IP de la llegada. El aviso no queda guardado abierto.
4. Al abrir la app, baja los sobres, los abre con tu llave y lee monto, fecha, comercio y referencia, no el correo entero.
5. Al bajarlo, el teléfono guarda lo leído en «Por confirmar» y el servidor borra el sobre. Vos tocás «Anotar» o «Descartar»; solo con «Anotar» entra al plan. Si el teléfono no lo baja en 14 días, el servidor lo borra. Ojo: quien escriba en el almacén mete sobres que abren bien («Pago aplicado ₡900.000»); solo lo frena tu toque.
6. «Apagar» borra el buzón; hay que borrar también la automatización en Atajos, o el iPhone sigue mandando avisos que nadie guarda.

Probado [V, reproduje 34 en Node y 27 en Chromium]: la llave equivocada y un byte cambiado no abren. **Con (c)** no hay llaves, el lector por banco vive en el servidor y el push puede decir monto; pero quien filtre el almacén lee montos, comercios y últimos 4 dígitos, y pesa más ante la Ley 8968 [R].

## Por fases

**Fase 0, decidir y escribir.** Reescribir 6j («Nosotros no la podemos abrir» vale solo para el respaldo), 6e9 B («Nunca… Atajo de iOS», «No entra: push»; «Solo leemos lo que vos pegás. Nada sale del teléfono.» vale para «Pegar», no para el buzón) y la pantalla «Pagos que llegan solos». *La destraba:* tus decisiones 1–6, 11 y 12.

**Fase 1, sin servidor nuevo.** Hoja «Por confirmar», botón «Pegar» con lector por banco, tarjeta «¿Ya pagaste?» en Hoy y `sw.js` arreglado si hay compartir. Pruebas que pueden fallar: lector contra muestras reales, `mathcheck` con el pago anotado y que pegar no cambie saldos hasta anotar. *La destraba:* las 15 muestras de 5 bancos de 6e9 B.

**Fase 2, buzón y atajo de iPhone.** Servidor (7 rutas, tope atómico, barrido) con srv-1 arreglado primero (el servidor responde «guardado» aunque Netlify no haya guardado; el aviso se perdería sin que nadie se entere). Pruebas que fallan con los prototipos [V]: con 100 avisos esperando, 20 depósitos a la vez dejan 119; cambiar código con carrera deja los dos códigos en 401; un correo de 9 KB da 413. *La destraba:* fase 0, tu prueba de 15 minutos con el POST y Netlify real, en enlace aparte (regla 12).

**Fase 3, con compuerta cada una.** *Push:* 3 rutas, 1 función por hora, llave VAPID; compuerta: 5 personas aceptan «Avisarme». *Correo reenviado:* 1 Worker, 6 rutas, dominio, instrucciones por proveedor; rompe «no hay otra cuenta ni otro pago en la beta» (6j): cuenta de Cloudflare y dominio. Para Outlook, antes: una regla de Graph en un Hotmail real, una semana. Compuerta: DKIM PASS, dominio y abogado (N6). Wallet y «Notificación»: recomiendo no construirlos (decisión 3).

## Lo que tenés que decidir

1. **(a), (b) o (c).** Recomiendo **(b):** poco más código que (c) y lo guardado queda cerrado.
2. **Compuerta de la fase 2:** buzón solo si tu prueba de 15 minutos con el POST sale bien.
3. **SMS o correo primero:** el que tu banco avise por cada pago; si los dos, SMS. Recomiendo no construir Wallet ni «Notificación».
4. **Un buzón por teléfono** (llave fuera del respaldo), no por plan: en pareja, uno no recoge lo del otro.
5. **14 días, 100 avisos, sale el más viejo, 64 KiB:** números del autor, no medidos. Lo que sale se pierde sin aviso; S3 propone «Se perdieron N avisos: abrí la app más seguido».
6. **Texto de «Pagos que llegan solos»** y de «Apagar» con la automatización (S1 §6).
7. **Códigos de seguridad:** el código ya salió del teléfono antes de cualquier filtro. Recomiendo filtro en el atajo, en la app y uno estrecho en el servidor, y decirlo: son una capa, no una barrera (huecos en los dos sentidos [V, reproduje]).
8. **Quién cifra el aviso del push:** el servidor (menos piezas; si lo roban, mandan texto falso a un público que confía en la marca) o el teléfono (sube avisos sellados). Se decide en la fase 3; S4 no recomienda ninguna. Mi inclinación, el servidor con texto fijo, es mía [I].
9. **Dominio propio:** ¿tenés uno y dónde está su DNS? Solo el correo reenviado lo pide. No comprar todavía.
10. **Abogado** (14 preguntas nuevas) antes de que alguien externo active el buzón; **plan de Netlify** (si es de antes del 4 set 2025, las tarifas no aplican [R]; al llegar a 300 créditos Netlify pausa la app entera [R]; con 30 versiones al mes el gratis no alcanza); **revisión de criptografía** (sellado armado a mano, no es HPKE).
11. **«Nada se guarda sin un toque» se lee como «nada entra al plan sin un toque»:** el servidor guarda el sobre cerrado y el teléfono guarda lo leído antes de tu toque. ¿Te sirve esa lectura?
12. **¿Te sirve una configuración de 26–31 toques en 3 apps, una vez y con guía?** Si no, el buzón del iPhone queda fuera y quedan «¿Ya pagaste?» y «Pegar».
13. **¿El buzón y el push son gratis o PRO?** Regla de 6e9 C: «Lo gratis alcanza para salir de la deuda. PRO nunca toca… los recordatorios… Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis.» El aviso «Hoy vence…» es un recordatorio, y PRO nunca los toca [I]; el buzón «necesita un servidor que cuesta», como el respaldo automático, ya PRO. Decidís vos.

## Lo que no se sabe

Lo responde la prueba 3 [NV]: qué entrega cada disparador, si el envío corre sin preguntar y si acepta un encabezado `Authorization` (si el envío del atajo no lo acepta, el código va en la dirección y queda en los registros de Netlify [NV]). Además: Netlify real, Safari y la ley (de segunda mano).

## Pruebas en tu teléfono

1. **2 min:** tu versión de iOS (Ajustes → General → Información).
2. **2 min:** ¿tu banco avisa **cada pago** por SMS, correo o los dos, y en cuánto tiempo? Captura sin montos.
3. **15 min:** atajos con disparador «Mensaje» y «Correo» y «Mostrar notificación» con la entrada. ¿Qué entregan? ¿Corren bloqueados y sin preguntar? ¿El enlace de iCloud trae la automatización y sale la pregunta de importación? Después, la misma automatización con «Obtener contenido de URL» (POST, texto fijo «prueba», sin nada del banco) a un enlace de prueba aparte (regla 12): ¿pide permiso la primera vez, también con el teléfono bloqueado? ¿Acepta un encabezado `Authorization`? Si el envío del atajo no acepta un encabezado de autorización, el código va en la dirección y queda en los registros de Netlify [NV]. Ese enlace todavía no existe: esa parte queda [NV] y la compuerta no se cierra solo con «Mostrar notificación».
4. **2 min:** Safari → gmail.com → sitio de escritorio: ¿se ve «Reenvío y POP/IMAP»? En Gmail de escritorio, «Mostrar original» de un correo del banco: ¿DKIM PASS?
5. **1 min, con Android:** mantené un SMS: ¿hay «Compartir» a otras apps?

## Errores y contradicciones entre informes

- **A5 camino 5** («una regla», fruto alto) vs S3 y S6: manda S3/S6. Gmail personal no tiene vía automática [V API]; ~35 toques si no tenés sesión de Gmail en Safari, 27–28 si ya la tenés (S6 contaba ~24, desde computadora) [I]. S3 decía medio-bajo y S6 «no»; queda bajo.
- **A5 §2** («iOS no siempre abre la dirección exacta [V WebKit 13878]») vs S4: 13878 no lo dice; es [R] de foros.
- **A5 camino 2** («el correo es el canal gratis por ley») vs A4 y S5: art. 38–39 cubren transferencias; en compras el banco elige un canal gratis, quizá SMS o push (art. 18–19); manda A4/S5. Fruto de ese atajo: A5 medio-alto, S2 medio; manda S2.
- **Llave:** S1 por teléfono, S2 derivada de la clave de rescate, S3 dentro del respaldo. Manda S1: P-256 anda en cualquier iOS con WebCrypto (MDN: `deriveBits` desde Safari 11), X25519 pide iOS 17 [V MDN]. Sin la llave no se borra el buzón viejo [I].
- **Límites:** S1 100 avisos, 14 días, 64 KiB; S3 50 y 7; S2 200 y 8 KB. Manda S1: con 8 KB se rechaza todo correo de banco [V, reproduje].
- **Toques:** S1 26–29, S5 «24»; manda S2: 26–31. iCloud: S3 dudaba del iPhone; manda S6 (guía de Apple).

## Fuentes

- **Primarias o del vendedor** (Apple, Google, Microsoft Learn, Cloudflare, AWS, BCCR): dicen cómo se usa, no qué pasa en un teléfono; el foro de Microsoft, respuestas anónimas. **Código de terceros** (un autor; compras, no deudas), **buscador [R]** y **prototipos S1–S5 con mis re-corridas** (Node 22.22, Chromium 141; sin Safari, iPhone ni Netlify).

Hosts bloqueados: no abrí ninguno; los frentes no pudieron abrir `docs.netlify.com`, `developers.cloudflare.com` ni `support.microsoft.com`, entre otros (ver cada informe).

## Cómo llegué aquí

- **Supuse** que «una configuración única» se mide en toques (decisión 12) y que el barbero no tiene computadora.
- **Pesé más** lo que un escéptico reprodujo.
- **Dudo** de los conteos de toques, del fruto «medio» y de la criptografía, probada por quien la escribió.
- **Sesgos:** me inclinan lo que se puede correr, la privacidad y los informes de la casa. La revisó otro modelo (escepticos/revisor-sintesis.md: 2 bloquean, 11 arreglar, 15 notas); se aplicaron todas.
