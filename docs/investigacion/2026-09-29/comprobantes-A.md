# Leer correos del banco — Ángulo A: correos (Gmail, Outlook, reenvío, IMAP)

Investigación del 2026-09-28 para Homecoming PRO (con servidor). Completa, no repite, `docs/investigacion/2026-09-28/` (sobre todo `1-captura-y-ocr.md` y `6-apps-y-precios.md`) y `docs/PRO-IDEAS.md`. Se apoya en el informe hermano `inv-1001/seguridad-A.md` (cifrado de punta a punta) y no lo repite.

**Límites, dichos primero.**
- La red del entorno bloqueó casi todo lo primario de Google (developers.google.com, support.google.com, appdefensealliance.dev, groups.google.com, discuss.google.dev), Postmark, SendGrid/Twilio, aws.amazon.com (precios), support.apple.com, mizaldo.com, las ayudas de Copilot y Monarch, y casi todos los blogs. Abrí: **Microsoft Learn**, **docs de AWS**, **docs de Cloudflare en GitHub**, y **el código fuente del sitio de Zaldo en GitHub** (incluye su política de privacidad). Lo demás lo vi **solo en el resumen del buscador**, y así lo marco.
- A mitad del trabajo se acabó el cupo de búsquedas de la sesión (200). Dos cosas quedaron sin buscar y las marco como **no verificado**: si Gmail deja configurar el reenvío desde Safari del iPhone en «versión de escritorio», y la regla exacta de Google que exime de la auditoría a las apps que leen Gmail solo en el teléfono.
- Marcas: **verificado** = abrí la fuente y lo dice; **plausible** = lo dice un resumen de buscador o una fuente secundaria; **no encontrado** = lo busqué y no está; **no verificado** = lo sé de memoria o lo deduzco, sin fuente abierta.

---

## Resumen en 10 líneas

1. Hay cuatro caminos para que la app lea los correos del banco: la API de Gmail, Microsoft Graph (Outlook), **reenvío automático a una dirección de la app**, e IMAP con contraseña de aplicación. Los cuatro necesitan servidor. Una PWA sola no lee correo.
2. **API de Gmail con permiso de leer todo el correo (`gmail.readonly`)**: permiso «restringido». Pide verificación de Google más una auditoría de seguridad (CASA) hecha por un laboratorio, **cada 12 meses**. Precio más citado: US$540 a 1.800 al año con TAC Security (plausible). Semanas de trámite. Y el servidor guardaría llaves para leer **todo** el correo de cada persona. No para Homecoming.
3. **Lo que hace Zaldo** (lo leí en el código de su sitio y en su política): no lee tu bandeja sola. Es un **complemento de Gmail que lee solo el correo que tenés abierto**, y vos tocás «Guardar». Ese permiso es «sensible», no «restringido»: verificación gratis y sin auditoría (plausible). Pro cuesta **US$4,99 al mes o US$35,88 al año** (verificado). Su portada dice «Vos no hacés nada»; su política dice «solo cuando lo abrís».
4. Zaldo usa el píxel de Meta y le manda a Meta tu correo cifrado con hash para medir anuncios (verificado, su política). Homecoming no puede hacer eso si promete «no usamos tu información para mercadeo».
5. **Reenvío automático** es lo más barato y lo que no depende de permisos de Google: Cloudflare recibe correo **gratis y sin límite** (verificado) y lo pasa a un Worker (gratis hasta 100.000 al día; US$5 al mes el plan pago). Amazon SES cobra unos US$0,10 por 1.000 (plausible). Postmark y SendGrid ya no tienen plan gratis útil para esto (plausible).
6. El problema del reenvío no es la plata: es **configurarlo**. En Gmail no se puede desde la app del iPhone; hace falta una computadora (plausible). Son dos pasos: agregar la dirección (con confirmación) y crear un filtro. Copilot y Monarch lo usan, pero con público gringo y con computadora.
7. **Outlook/Hotmail con Graph**: `Mail.Read` sirve con cuentas personales (verificado). Verificar al publicador es gratis, pero pide cuenta de socio de Microsoft y dominio propio (verificado). Sin auditoría obligatoria. No encontré cuántos ticos usan Hotmail.
8. **IMAP con contraseña de aplicación**: el peor. Da acceso a todo el correo, el servidor guarda la contraseña, y en Outlook.com ya no funciona para IMAP desde el 16 de septiembre de 2024 (plausible, respuesta del soporte de Microsoft).
9. Riesgos que nadie menciona: los bancos también mandan **códigos de seguridad** por correo (BCR, plausible), y un filtro mal hecho los reenviaría; alguien puede **falsificar** un correo «del banco» hacia la dirección de la app; y reenviar es **la técnica de los que roban cuentas**, así que enseñarlo tiene costo.
10. Recomendación: **primero «Pegar»** (ya en el spec, sin servidor). Después, en PRO, **reenvío a Cloudflare con el correo cerrado con la llave del teléfono**: el servidor no lo lee ni lo guarda abierto, el teléfono saca el monto con el mismo lector de «Pegar», y nada entra sin que la persona lo confirme. API de Gmail completa e IMAP: **no**. Complemento de Gmail y Graph: solo si la prueba con personas dice que el reenvío no se puede configurar.

---

## 1. Hallazgos por camino

### 1.1 API de Gmail con permiso restringido (`gmail.readonly`)

| Dato | Confianza | Fuente |
|---|---|---|
| `gmail.readonly`, `gmail.metadata`, `gmail.modify`, `gmail.compose`, `gmail.insert`, `gmail.settings.*` y `mail.google.com` son permisos **restringidos**. | Plausible | S15, S19 (resúmenes de la doc de Google y de Nylas/Unipile) |
| Un permiso restringido pide **verificación de Google** y además una **evaluación de seguridad CASA** hecha por un laboratorio autorizado. | Plausible | S15, S16 |
| La evaluación se repite **cada 12 meses**, contados desde la fecha de la carta de validación (LOV). El nivel exigido puede subir con más usuarios. | Plausible | S16 |
| Ya no se puede hacer la evaluación «Tier 2» uno mismo (autoescaneo): hay que pagar a un laboratorio. | Plausible | S18 (resumen de deepstrike y del foro de Apps Script) |
| Precio: TAC Security, con descuento negociado por Google, US$540 (básico), US$720 («Premium», reescaneos ilimitados), US$1.800 («Enterprise Tier 2»). Otros laboratorios, US$900 a 1.500+. Tier 3 (prueba de penetración), US$4.500 o más. | Plausible | S17 (resúmenes de switchlabs y deepstrike; ninguna página abrió) |
| Tiempos: la primera respuesta de Google en 3–5 días según Google; hay quejas de 3+ semanas sin respuesta. La evaluación, 1–3 semanas (Tier 2) o 2–6 (Tier 3). | Plausible | S18 (foro de Google Developers, solo resumen) |
| Mientras la app está «en prueba»: máximo **100 usuarios** y la autorización **vence cada 7 días**. | Plausible | S20 |
| Google permite usar el correo para algo que beneficie directo a la persona, **«como llevar sus gastos»**; no para investigación de mercado. A las apps que leen sin que la persona esté mirando (reportes o monitoreo), Google les pide **volver a pedir permiso cada cierto tiempo**. | Plausible | S21 (resumen de la Política de Datos de Usuario) |
| Historia: en 2018 (Project Strobe) Google cerró el acceso a Gmail a apps que «mejoran directamente el correo» y estimó auditorías de **US$15.000 a 75.000**. Hoy el precio bajó mucho (ver arriba). | Plausible | S22 |
| La pantalla de permiso de `gmail.readonly` le dice a la persona que la app podrá **ver todos sus correos**. No hay forma de pedir «solo los del banco». | No verificado (texto exacto) · la falta de un permiso «por remitente» es plausible (S15, S19) |
| Excepción que recuerdo: si la app lee Gmail **solo en el teléfono**, sin pasar los datos por un servidor, la auditoría CASA podría no aplicar (la verificación sí). | **No verificado** (sin cupo de búsqueda; la página de Google no abrió) |

**Qué significa para Homecoming.** Es el camino más «mágico» para la persona (un toque y listo), pero el más caro y el más peligroso para Wilmer: una auditoría al año, semanas de trámite, y un servidor que guarda llaves para leer el correo **entero** de miles de personas. Si ese servidor se cae en manos de otro, no se pierden números: se pierde el correo de todos. Eso choca con la promesa y con el diseño de punta a punta de `seguridad-A.md`.

### 1.2 Complemento de Gmail (lo que hace Zaldo)

| Dato | Confianza | Fuente |
|---|---|---|
| El complemento de Zaldo **lee solo el correo que tenés abierto, y solo cuando lo abrís**; no lee, ni indexa, ni guarda tus otros correos. Guarda el registro (comercio, monto, fecha, tarjeta, tipo), no el correo. | **Verificado** | S2 (su política, 3 set. 2026, sección 2.2 y 3) |
| Flujo: llega el correo del banco → lo abrís en Gmail → tocás «Guardar» en el complemento → aparece en su tablero. | **Verificado** | S1 (código de la portada: «Guardás desde Gmail con el Addon y llega a tu dashboard») |
| La portada dice a la vez «Vos no hacés nada» y «tus compras con tarjeta se importan solas». Eso **no calza** con su propia política. | **Verificado** (las dos frases están en S1 y S2) |
| Precio: Gratis (anotar a mano, 2 categorías propias, mes actual). **Pro: US$4,99 al mes, o US$35,88 al año**; el complemento de Gmail es de Pro; 14 días de prueba. | **Verificado** | S1 (sección «Precios») |
| Bancos: BAC, Promerica, BN, BCR, DAVIbank, Davivienda, LAFISE, Wink, Banco General, Credisiman y Credix. | **Verificado** (S1) |
| Empresa: Jaguar Hosting LLC, Sheridan, Wyoming (EE. UU.). Datos en Supabase; pagos con Stripe; correo con Resend. Los datos pueden guardarse fuera de Costa Rica. | **Verificado** (S2) |
| Usa el **píxel de Meta y la API de Conversiones**, con tu correo con hash, para medir anuncios. Dice que no comparte transacciones ni correos con Meta. | **Verificado** (S2, 2.3 y 5) |
| Dice «100+ usuarios satisfechos». | Verificado que lo dice; sin forma de comprobarlo (S1) |
| El permiso de complemento que lee solo el correo abierto (`gmail.addons.current.message.readonly`) es **sensible, no restringido**: verificación gratis (4–6 semanas) y **sin auditoría CASA**. | Plausible | S19 (resumen de Bright Softwares y de la doc de Google) |
| Los complementos de Google Workspace funcionan también en la app de Gmail de iPhone y Android. | Plausible | S19 (resumen de la doc de Google) |
| La pantalla de permiso de la maqueta de Zaldo dice «Ver tus correos bancarios con Zaldo». Google no tiene un permiso «bancario»: es texto de la maqueta, no la pantalla real. | Verificado que es la maqueta (S1); el texto real **no verificado** |

**Qué significa para Homecoming.** Es barato y respetuoso: la app solo ve el correo que la persona elige, en el momento. Pero no es automático (un toque por correo), solo sirve con Gmail, necesita servidor y una cuenta que conecte el complemento con la app, e instalarlo desde el Marketplace probablemente pide computadora (**no verificado**). Para el público de Homecoming, «abrir el correo del banco y tocar Guardar» es casi lo mismo que «copiar y Pegar», que ya está en el spec y no necesita nada de esto.

### 1.3 Script propio en la cuenta de la persona (Apps Script)

Un proyecto tico de código abierto, **Presupuesto Familiar** (S3), lo hace así: la persona crea una hoja de Google, pega un script, le da permiso de leer Gmail, y el script revisa cada hora los correos de BAC y los pasa a la hoja; una app web los lee con un token. Pide `gmail.readonly` (verificado, su manifiesto).

- Sirve como **referencia de formatos**: su lector entiende «Notificación de transacción» (tarjeta), «Notificación de Transferencia SINPE» (recibida y enviada) y «Transferencia Local»; ignora las autorizaciones de ₡0,00; y **no cuenta las transferencias enviadas como gasto**, porque suelen ser el pago de la tarjeta (verificado, S3). Eso último le sirve a «Tu plata».
- Su búsqueda: `from:(baccredomatic.cr OR baccredomatic.com)` con asuntos de transacción o transferencia (verificado). Es la forma correcta de filtrar: remitente **y** asunto.
- `package.json` dice licencia MIT, pero no hay archivo LICENSE (verificado). Si se usa algo, preguntarle al autor. Ojo con la regla 5 de CLAUDE.md: revisar que no haya lookbehind.
- **Para el público de Homecoming no sirve**: pegar código, aceptar la advertencia de «app no verificada» y copiar tokens. Además, enseñar a aceptar esa advertencia es enseñar lo que usan los estafadores.

### 1.4 Microsoft Graph (Outlook, Hotmail, Live)

| Dato | Confianza | Fuente |
|---|---|---|
| `Mail.Read` (delegado) **se puede pedir en cuentas personales de Microsoft** y en cuentas de trabajo. También hay `Mail.ReadBasic` (sin el cuerpo del correo), que no alcanza para sacar montos. | **Verificado** | S5 |
| La verificación de publicador es **gratis** y sin licencia; pide una cuenta del Microsoft AI Cloud Partner Program verificada, la app registrada en Entra con una cuenta de trabajo (no personal), un dominio propio (no `onmicrosoft.com`) y doble factor. | **Verificado** | S4 |
| Desde noviembre de 2020, en organizaciones con consentimiento por riesgo, la gente no puede aceptar apps nuevas de publicadores **sin verificar** que pidan más que el perfil. | **Verificado** | S4 |
| La certificación de Microsoft 365 es un programa **aparte y opcional**; no hay una auditoría obligatoria tipo CASA para leer correo. | Verificado que es aparte (S4); que no hay obligatoria, **plausible** (no encontré una) |
| Outlook.com desactiva solo el reenvío a veces (pide verificar la identidad o el destino rechaza los correos). | **Verificado** (S7, moderador de Microsoft, marzo 2026) |
| Cuántos ticos usan Hotmail/Outlook frente a Gmail. | **No encontrado** (solo cifras mundiales) |

**Qué significa.** Técnicamente más fácil que Gmail (sin auditoría anual), pero con el mismo problema de fondo: el servidor guarda llaves para leer el correo entero. Tiene sentido solo si muchos usuarios de Homecoming usan Hotmail y el reenvío no les funciona.

### 1.5 Reenvío automático a una dirección de la app

**Idea.** Cada persona recibe una dirección al azar, por ejemplo `k7q2m9x4@entrada.homecoming.cr`. Crea en su correo una regla: «lo que venga del banco, con asunto de compra o SINPE, reenvialo ahí». El servidor recibe y lo pasa a la app.

**Servicios y costos** (ejemplo: 1.000 personas × 60 correos al mes = 60.000 correos al mes):

| Servicio | Recibir correo | Costo con 60.000 al mes | Confianza |
|---|---|---|---|
| **Cloudflare Email Routing + Worker** | Recibir es **gratis e ilimitado** en los planes Free y Paid. Máximo 25 MiB por correo. Regla «atrapa todo» (catch-all) y subdirecciones con `+`. El Worker se cobra como Workers: gratis hasta 100.000 al día con 10 ms de CPU; Paid, **US$5 al mes** mínimo. | US$0–5 al mes (+ el dominio). Con 10 ms de CPU puede no alcanzar para leer y cifrar el correo; mejor contar con los US$5. | **Verificado** (S9, S10) |
| **Amazon SES** | Recibe en regiones seleccionadas; reglas que guardan en S3 o avisan por SNS; filtra spam y virus. | Unos US$0,10 por 1.000 correos + US$0,09 por 1.000 «pedazos» de 256 KB ≈ US$11 al mes, más S3 y Lambda | Funciones **verificadas** (S11); precio **plausible** (S12) |
| **Postmark Inbound** | Lo convierte en JSON y lo manda a tu servidor. Solo en planes Pro y Platform. | Pro desde US$16,50 al mes por 10.000 correos; no sé si los recibidos cuentan en ese volumen | Plausible (S13, resúmenes de terceros) |
| **SendGrid Inbound Parse** | Igual que Postmark. | El plan gratis se cerró entre mayo y julio de 2025; Essentials desde US$19,95 al mes | Plausible (S14) |

Cloudflare es lo más barato y ya es lo que recomienda `seguridad-A.md` para el servidor (Workers + R2). Todo quedaría en un solo proveedor.

**Cómo lo configura una persona** (lo más honesto que pude armar):

*Gmail* (plausible, S23; no pude abrir la ayuda de Google):
1. **Desde una computadora**: la app de Gmail del iPhone y de Android no deja cambiar el reenvío ni crear filtros que reenvían. Si se puede desde Safari del iPhone pidiendo la versión de escritorio: **no verificado**; hay que probarlo.
2. Configuración → Ver toda la configuración → Reenvío y POP/IMAP → Agregar una dirección de reenvío → pegar la dirección de Homecoming → Siguiente → Continuar.
3. Gmail manda un correo de confirmación **a la dirección de Homecoming**. El servidor lo recibe; la app puede mostrar el código para escribirlo en Gmail. (Que el servidor toque el enlace solo es posible, pero no lo recomiendo: es menos claro para la persona.)
4. Crear el filtro: remitente del banco **y** palabras del asunto («transacción», «SINPE», «transferencia») → «Reenviarlo a» → la dirección de Homecoming. Idea que baja errores: Gmail deja **importar filtros desde un archivo** y el formato tiene la propiedad `forwardTo` (plausible: una herramienta de código abierto, gmail-britta, genera filtros importables con ella, S34; no probé la importación). La app podría dar el archivo con los remitentes de su banco ya puestos.
5. Solo reenvía lo que llega **después**: lo viejo no se reenvía solo (así lo dice Copilot para Venmo, S28, plausible).
6. Gmail muestra un aviso de «estás reenviando tu correo» durante **la primera semana** (plausible, S23). Hay que avisarle a la persona para que no se asuste.
7. Una app no puede hacer esta configuración por la persona: crear una dirección de reenvío por la API solo lo pueden hacer cuentas de servicio con delegación de un administrador de Workspace, no cuentas @gmail.com (plausible, S24).

*iPhone con correo de iCloud*: las reglas que reenvían se hacen en **iCloud.com**, no en la app Mail del iPhone (plausible, S27). Otra vez, computadora.

*Outlook/Hotmail*: Configuración → Correo → Reglas (o Reenvío) en la web. Microsoft a veces lo apaga solo (verificado, S7).

*Yahoo y AOL*: Copilot no los acepta (Yahoo no manda bien la verificación; AOL no reenvía) (plausible, S28).

**Conteo de pasos.** Con computadora y sin ayuda, unos 12–15 toques y dos pantallas de Gmail que la persona nunca vio. Sin computadora, puede que no se pueda. Para el público de Homecoming esto es alto. Hay que medirlo con personas antes de construirlo (ver Preguntas).

### 1.6 IMAP con contraseña de aplicación

| Dato | Confianza | Fuente |
|---|---|---|
| Una PWA no puede hablar IMAP (no abre conexiones de ese tipo): la contraseña tendría que vivir **en el servidor**. | No verificado (lo sé por cómo funcionan los navegadores; no busqué fuente) |
| En Gmail, la contraseña de aplicación exige verificación en dos pasos; el acceso con la contraseña normal («apps menos seguras») se cerró. | Plausible (S25) |
| En Outlook.com, desde el **16 de septiembre de 2024**, las contraseñas de aplicación **ya no sirven para IMAP ni POP** (sí para enviar por SMTP). | Plausible alto: abrí la respuesta del soporte de Microsoft en su foro oficial (S6) y la confirman resúmenes (S26) |
| Una contraseña de aplicación da acceso a **todo** el buzón (leer, borrar y, con SMTP, enviar como la persona). | No verificado (conocido; sin fuente abierta) |

**Conclusión:** descartado. Es el acceso más amplio, con la configuración más difícil, y en Outlook ni funciona.

---

## 2. Cómo lo hacen otras

| App | Cómo entra el correo | Qué hace la persona | Confianza |
|---|---|---|---|
| **Zaldo** (CR) | Complemento de Gmail que lee **solo el correo abierto** | Abre el correo del banco y toca «Guardar» | Verificado (S1, S2) |
| **Presupuesto Familiar** (CR, código abierto) | Script en la cuenta propia con `gmail.readonly`, cada hora | Pega código, acepta permisos, copia un token | Verificado (S3) |
| **Spent** (iPhone) | **No lee correo.** Con Apple Pay, un Atajo de iOS (automatización «Transacción», iOS 17+) le pasa monto, tarjeta y comercio | Arma la automatización una vez | Plausible (S31; App Store dio error 429; la ficha la leyó otra sesión en `PRO-IDEAS.md`) |
| **Copilot** (EE. UU.) | Conexión al banco (agregador). Para Venmo, **reenvío con filtro de Gmail** a una dirección suya; para Amazon, entrar con la cuenta de Amazon | Configura el filtro; lo viejo se reenvía a mano | Plausible (S28, S29) |
| **Monarch** (EE. UU.) | Conexión al banco. Para recibos, **reenviar a `receipts@my.monarch.com`** desde un correo verificado; IA saca comercio, monto y fecha y lo junta con la transacción; hasta 10 MB por adjunto y 30 MB por correo | Reenvía cada recibo a mano | Plausible (S30) |

Lo que se repite: **ninguna de las grandes lee la bandeja entera con la API de Gmail** para esto. Usan reenvío (Copilot, Monarch), un complemento que ve un correo a la vez (Zaldo), o nada de correo (Spent). La única que lee todo es el script casero, porque vive en la cuenta de la misma persona.

**La lección de Unroll.me.** Una app para limpiar suscripciones del correo le pasaba los recibos de compra de sus usuarios a su empresa madre (Slice), que vendía datos de compras a clientes como Uber. La FTC la obligó en 2019 a dejar de mentir, avisar a los afectados y borrar los recibos guardados; no hubo multa (plausible, S32). Los recibos del correo valen plata para otros. Por eso la promesa de Homecoming tiene que estar escrita en la política y hecha en el diseño: que el servidor **no pueda** leerlos.

---

## 3. Comparación

| | API de Gmail (todo el correo) | Complemento de Gmail | Graph (Outlook) | **Reenvío** | IMAP |
|---|---|---|---|---|---|
| ¿Automático? | Sí | No (un toque por correo) | Sí | Sí, después de configurarlo | Sí |
| Configurar (persona) | 1 toque de permiso | Instalar (¿computadora?) + 1 toque por correo | 1 toque de permiso | 12–15 pasos, con computadora | Crear contraseña de app (difícil) |
| Qué ve el servidor | **Todo el correo, siempre** | Solo el correo que la persona abre | **Todo el correo, siempre** | Solo lo que la regla reenvía | **Todo el correo, y puede enviar** |
| Costo fijo para Wilmer | CASA US$540–1.800+/año (plausible) + semanas | Verificación gratis (plausible) | Gratis (verificado) | US$0–5/mes + dominio (verificado) | Bajo |
| Correos que cubre | Gmail | Gmail | Outlook/Hotmail | Gmail, Outlook, iCloud (no Yahoo ni AOL) | Gmail (Outlook ya no) |
| Riesgo si roban el servidor | Leen el correo de todos | Poco | Leen el correo de todos | Poco, si se guarda cerrado | Leen y envían correo de todos |
| ¿Cabe en «no usamos tu info para mercadeo»? | Cabe, pero nadie lo cree con «ver todos tus correos» | Sí | Igual que Gmail | Sí | No |

---

## 4. Privacidad y riesgos de cada camino

1. **Códigos de seguridad en el correo.** BCR puede mandar por SMS **o correo** el código para compras en línea (plausible, S33). Un filtro «todo lo del banco» los reenviaría. Defensa: filtro por remitente **y** asunto (como hace S3); y en el servidor, descartar sin guardar cualquier correo con palabras como «código», «clave», «OTP», «token» o «verificación».
2. **Correos falsos.** Cualquiera que sepa la dirección puede mandar un «correo del BAC» falso. Defensa: direcciones al azar y largas; revisar la firma DKIM del dominio del banco; y nada entra al plan sin que la persona lo confirme.
3. **Enseñar a reenviar.** Las reglas de reenvío son una técnica conocida de quien roba cuentas; Microsoft tiene una guía para borrar reenvíos que uno no creó (verificado, S8). Si Homecoming enseña a crear una, un estafador puede copiar la guía con su propia dirección. Defensa: la dirección siempre termina en el dominio de Homecoming, y la app lo dice en grande: «Solo reenviá a una dirección que termine en @…homecoming…».
4. **Datos de otras personas.** Un SINPE recibido trae el nombre de quien lo mandó. Eso es dato personal de un tercero (Ley 8968). Queda para el ángulo legal.
5. **La promesa.** Con reenvío, el correo **pasa** por el servidor aunque sea un momento. La frase honesta no puede decir «nadie ve tu correo». Propuesta: «Los correos que reenviás pasan por nuestro servidor, que los cierra con la llave de tu teléfono al llegar. No los guardamos abiertos, no los leemos y no los usamos para mercadeo ni ventas. Podés apagarlo cuando querás.»
6. **Que Microsoft o Google lo apaguen.** Outlook apaga el reenvío solo a veces (verificado, S7). Si deja de llegar, la app tiene que notarlo («hace 10 días no llega nada de tu banco») y no quedarse callada.
7. **Estados de cuenta.** Suelen venir en PDF; leer PDF en el teléfono pesa más de 1 MB de biblioteca (ya dicho en `1-captura-y-ocr.md`). Si vienen con contraseña: **no encontrado**. Dejarlo fuera de la primera versión.

---

## 5. Recomendación por fases

**Fase 0 — ya, en la beta, sin servidor (lo que ya dice el spec 6e9 B, fase 3).**
- «Pegar» el texto del mensaje del banco. El lector se escribe con muestras reales.
- Sumar a la recolección de muestras **correos**, no solo SMS: remitente exacto, asunto y cuerpo, con datos tapados, de 5 bancos. El proyecto Presupuesto Familiar (S3) ya muestra los formatos de BAC.
- Dos preguntas a la encuesta: «¿Tu banco te avisa de cada compra por correo, por mensaje o en su app?» y «¿Qué correo usás (Gmail, Hotmail, iCloud, otro)? ¿Tenés computadora?».

**Fase 1 — PRO, cuando haya servidor y «Pegar» funcione con 15 muestras.**
- **Reenvío a Cloudflare** (Email Routing con catch-all + un Worker). Una dirección al azar por persona.
- El Worker **no lee el correo**: lo cierra con la llave pública del teléfono (como en `seguridad-A.md`) y guarda solo el paquete cerrado. Antes de cerrarlo, solo revisa remitente, firma DKIM y palabras de códigos de seguridad (para botarlo).
- El teléfono baja el paquete, lo abre y saca el monto con **el mismo lector de «Pegar»**. Se muestra como «¿Anoto esto?»: nunca entra solo.
- Configuración guiada, con computadora, en 3 pantallas: agregar la dirección, escribir el código que la app muestra, e importar el archivo de filtro que la app da. Antes de construir: probar con 5 personas si lo logran solas.
- Costo: US$0–5 al mes más el dominio, con los mismos US$5 del resto del servidor.

**Fase 2 — solo si la prueba de la fase 1 dice que no se puede configurar.**
- Complemento de Gmail con el permiso de «solo el correo abierto» (sin auditoría anual). Es lo de Zaldo. Pero antes, preguntarse si es mejor que «Pegar»: para la persona es casi igual.
- Graph para Outlook, solo si más de 1 de cada 4 usuarios usa Hotmail y el reenvío les falla.

**No, por ahora y probablemente nunca:**
- API de Gmail con `gmail.readonly` en el servidor: auditoría cada año, semanas de trámite, «ver todos tus correos» en la pantalla de permiso, y un servidor que se vuelve la presa más valiosa. Choca con la promesa.
- IMAP con contraseña de aplicación: acceso total y en Outlook ya no funciona.
- Pedirle a la persona que pegue un script en su cuenta de Google.
- Píxel de Meta o cualquier medidor de anuncios en la app o en la página de PRO, si la promesa es «no usamos tu información para mercadeo».

---

## 6. Riesgos de la recomendación

- **Que casi nadie tenga computadora.** Si el público no tiene, el reenvío no se puede configurar y la fase 1 no sirve. No encontré el dato de INEC (el sitio no abrió). Medirlo antes de construir.
- **Que los bancos avisen más por SMS o por su app que por correo.** Banco Nacional empuja los avisos a su app (plausible, S33). Si es así, el correo cubre poco y «Pegar» (que sirve para SMS) vale más.
- **Mantenimiento de lectores.** Cada banco cambia su correo sin avisar. Un lector por banco, con pruebas de muestras, como hace S3. Es trabajo para siempre.
- **Correo que pasa por el servidor.** Aunque se cierre al llegar, el servidor lo vio. Si se escribe mal el Worker (por ejemplo, un registro de errores que guarda el cuerpo), se rompe la promesa. Revisión externa del Worker antes de abrirlo.
- **Soporte.** «No me llegan los gastos» va a ser el reclamo más común (reenvío apagado, filtro mal puesto, banco que cambió el remitente).

---

## 7. Preguntas abiertas

1. ¿Qué porcentaje del público de Homecoming tiene computadora? ¿Y cuántos usan Gmail, Hotmail o iCloud? (No encontrado.)
2. ¿Cada banco tico avisa de compras y SINPE por correo, por SMS, por su app, o por varias? ¿Se puede escoger?
3. ¿Gmail deja agregar una dirección de reenvío desde Safari del iPhone con «versión de escritorio»? (Probar en el iPhone de Wilmer: 5 minutos.)
4. ¿Gmail importa un filtro con `forwardTo` si la dirección ya está confirmada? (Probar.)
5. ¿La regla de Google exime de la auditoría a una app que lee Gmail solo en el teléfono? Si sí, hay un camino más: «Buscar en mi Gmail» desde la app, sin servidor, con un toque cada vez. (No verificado.)
6. ¿Los estados de cuenta llegan en PDF con contraseña? ¿Cuál?
7. ¿El nombre de quien te manda un SINPE, guardado en tu plan, pide algo especial bajo la Ley 8968? (Para el ángulo legal.)
8. ¿El autor de Presupuesto Familiar deja reusar su lector (MIT sin archivo de licencia)?

---

## 8. Fuentes, una por una

| # | Fuente | Quién la publica | Tipo y sesgo | ¿La abrí? |
|---|---|---|---|---|
| S1 | Sitio de Zaldo, `index.html` en github.com/Roosterfishdev/zaldo-landing-page | Zaldo (Jaguar Hosting LLC) | Primaria del producto; es publicidad, exagera («Vos no hacés nada») | **Sí** (código fuente por raw.githubusercontent) |
| S2 | Política de privacidad de Zaldo (`privacy-policy.html`, act. 3 set. 2026), mismo repositorio | Zaldo | Primaria legal; la escribe la empresa, pero la compromete | **Sí** |
| S3 | Presupuesto Familiar, github.com/kgodinezc/presupuesto (README, `parser.js`, `Main.js`, `appsscript.json`, `package.json`) | Persona (proyecto personal, CR) | Código abierto; no sé si está en uso; útil por los formatos de BAC | **Sí** |
| S4 | «Publisher verification overview», Microsoft Learn | Microsoft | Documentación oficial | **Sí** |
| S5 | «Microsoft Graph permissions reference» (Mail.Read), Microsoft Learn | Microsoft | Documentación oficial | **Sí** |
| S6 | Microsoft Q&A, «Are app passwords being discontinued?» (2024) | Foro oficial; responde personal de soporte de Microsoft | Semioficial; foro | **Sí** |
| S7 | Microsoft Q&A, «My auto forwarding keeps getting turned off» (19 mar. 2026) | Foro oficial; moderadora de Microsoft | Semioficial | **Sí** |
| S8 | «Disabling unauthorized forwarding in Outlook.com» (2017), archivo de blogs en Microsoft Learn | Empleado de Microsoft (tzink) | Oficial pero viejo | **Sí** |
| S9 | Cloudflare Email Service: índice, precios, límites, direcciones y catch-all (github.com/cloudflare/cloudflare-docs) | Cloudflare | Documentación oficial del vendedor | **Sí** |
| S10 | Cloudflare Workers, precios (mismo repositorio) | Cloudflare | Oficial del vendedor | **Sí** |
| S11 | «Email receiving with Amazon SES», docs.aws.amazon.com | AWS | Oficial | **Sí** (sin precios) |
| S12 | Precios de Amazon SES (aws.amazon.com/ses/pricing) y blogs que los copian | AWS / terceros | Oficial, pero leída por resumen | **No**, solo resumen |
| S13 | Precios de Postmark (sequenzy, costbench, saaspricepulse) | Terceros | Secundarias; pueden estar viejas | **No**, solo resumen |
| S14 | Twilio changelog, «Changes coming to SendGrid's Free Plan», y ayudas que lo citan | Twilio / terceros | Oficial por resumen | **No**, solo resumen |
| S15 | «Restricted scope verification», developers.google.com; Nylas y Unipile | Google / vendedores de APIs de correo | Oficial por resumen; los vendedores tienen interés en que suene difícil (venden la salida) | **No**, solo resumen |
| S16 | «Annual Recertification» y «Security Assessment», ayuda de Google Cloud | Google | Oficial por resumen | **No**, solo resumen |
| S17 | Precios de CASA: switchlabs.dev y deepstrike.io | Consultoras de seguridad | Secundarias; deepstrike vende auditorías | **No**, solo resumen |
| S18 | «Tier 2 self scan no longer an option»; foro de Apps Script; foro de Google Developers | Terceros y foros | Secundarias | **No**, solo resumen |
| S19 | Permisos de complementos de Workspace (Google) y Bright Softwares | Google / blog de desarrollador | Oficial por resumen + blog | **No**, solo resumen |
| S20 | Modo de prueba: 100 usuarios y 7 días (Unipile; issues de GitHub) | Vendedor y desarrolladores | Secundarias, coinciden entre sí | **No**, solo resumen |
| S21 | «Google API Services User Data Policy» y «Workspace API user data and developer policy» | Google | Oficial por resumen | **No**, solo resumen |
| S22 | Android Police (oct. 2018) y blog de Google sobre Project Strobe | Prensa / Google | Histórica | **No**, solo resumen |
| S23 | Ayuda de Gmail, reenvío automático (answer 10957) y foros de la comunidad | Google | Oficial por resumen | **No**, solo resumen |
| S24 | Gmail API, `users.settings.forwardingAddresses.create` | Google | Oficial por resumen | **No**, solo resumen |
| S25 | Contraseñas de aplicación de Gmail (ayuda de Google, Nylas, guías) | Google / terceros | Mezcla | **No**, solo resumen |
| S26 | Fin de la autenticación básica en Outlook.com, 16 set. 2024 (SmarterTools, Slipstick) | Terceros que citan a Microsoft | Secundarias; coinciden con S6 | **No**, solo resumen |
| S27 | Reglas de iCloud Mail (Apple Support, AppleInsider) | Apple / prensa | Oficial por resumen | **No**, solo resumen |
| S28 | Copilot, «Venmo Integration FAQ» y «Disabling Venmo Forwarding» | Copilot | Oficial del producto por resumen | **No**, solo resumen |
| S29 | Copilot, «Amazon Integration» | Copilot | Oficial por resumen | **No**, solo resumen |
| S30 | Monarch, «Importing Receipts into Monarch» y notas de julio | Monarch | Oficial por resumen | **No**, solo resumen |
| S31 | Spent en la App Store (id6449729260); guía de WalletPal sobre Atajos | Apple / terceros | Ficha oficial por resumen; la leyó otra sesión | **No** (error 429) |
| S32 | FTC, acuerdo con Unroll.me (ago. y dic. 2019) y bufetes que lo resumen | FTC / bufetes | Oficial por resumen | **No**, solo resumen |
| S33 | Ayuda de BAC «Configurar notificaciones y alertas»; folleto de tarjetas del BCR | Bancos | Oficiales por resumen | **No**, solo resumen |
| S34 | gmail-britta, `filter.rb` (github.com/antifuchs/gmail-britta) | Desarrollador independiente | Código abierto; prueba que el formato existe, no que la importación funcione hoy | **Sí** |
| S35 | Informes previos del repo (`1-captura-y-ocr.md`, `6-apps-y-precios.md`, `LEEME.md`) e `inv-1001/seguridad-A.md` | Este proyecto | Internas, ya revisadas por escépticos (menos `seguridad-A`) | **Sí** |

---

## Cómo llegué aquí

- **Supuse** que el público de Homecoming no sabe de tecnología y usa sobre todo el iPhone, como dice CLAUDE.md. Por eso pesé más «cuántos pasos da la persona» que «qué tan automático es».
- **Pesé más** lo que abrí: el código y la política de Zaldo cambiaron la foto del informe anterior (no es importación automática; y el precio sí existe). Lo de Google lo vi solo en resúmenes, porque todo google.com estaba bloqueado; los precios de CASA salen de consultoras que venden auditorías.
- **Dudas grandes:** si hay computadora en la casa de la gente (sin dato), si Gmail deja reenviar desde Safari del iPhone (sin probar), y la excepción de Google para apps que leen solo en el teléfono (de memoria).
- **Sesgos posibles:** vengo de un informe hermano que recomienda punta a punta, y eso me empuja a preferir el reenvío con el correo cerrado. También tengo sesgo contra la API de Gmail porque sus riesgos son fáciles de contar; su ventaja (un toque) es real, y si la prueba con personas muestra que el reenvío es imposible, habría que volver a pesarla con números de costo reales.
