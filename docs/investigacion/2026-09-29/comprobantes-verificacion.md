# Verificación escéptica — «Leer correos, comprobantes y recibos» (A y B)

Revisión del 2026-09-28/29 de `comprobantes-A.md` (correos y reenvío) y `comprobantes-B.md` (comprobantes, recibos, XML, Apple Pay). Intenté refutar lo que decide algo: cifras, costos, requisitos y compatibilidad. Si dudé, lo marqué en contra.

**Cómo trabajé y qué me limitó.**
- Abrí de nuevo con `leer.py` las fuentes primarias que se podían abrir. Guardé todo en `inv-1001/esc/`.
- **No tuve buscador:** el cupo de la sesión (200 búsquedas) ya estaba gastado. No pude buscar evidencia en contra por buscador. Solo pude abrir páginas conocidas.
- **Todo Google sigue bloqueado** (developers.google.com, support.google.com, appdefensealliance.dev, y también las copias de web.archive.org y r.jina.ai). Tampoco abrieron ftc.gov, precios de AWS y Azure, support.apple.com, privacy.claude.com ni ayudas de Copilot. Hoy el PDF de BAC y el de Hacienda tampoco volvieron a abrir. De esos dos usé la copia que B bajó con HTTP 200 y la leí yo.
- Marcas: **confirmada** = abrí la fuente y dice eso · **refutada** = la fuente dice otra cosa, la afirmación exagera, o choca con el producto · **no pude verificar** = la fuente no abrió y no hubo forma de buscar otra.

---

## Veredicto en 10 líneas

1. **Los números de costo que deciden están bien.** Confirmé Document AI Expense (US$0,10 por documento de 1 a 10 páginas), los precios de Claude (Haiku 4.5: US$1/5; Sonnet 5.5: US$2/10), la regla de visión (cuadros de 28×28; topes de 1.568 y 4.784) y Cloudflare (recibir correo gratis e ilimitado; Workers gratis hasta 100.000 al día o US$5 al mes). Rehice las cuentas por imagen y dan lo mismo.
2. **Lo de Zaldo está bien:** US$4,99, US$35,88 al año, el píxel de Meta y «solo cuando lo abrís». Corrección: un hash no es «cifrado».
3. **Refutada la frase de A «el Worker no lee el correo… no los leemos».** Para revisar el remitente, la firma DKIM y las palabras de códigos, el Worker **tiene que leer** el correo. La promesa tiene que decirlo tal cual.
4. **Riesgo nuevo que A no vio (confirmado):** Cloudflare Email Routing **rechaza el correo que llega si falla la política DMARC de quien lo manda**. Un correo del banco reenviado depende de que la firma DKIM del banco llegue entera. Si no llega entera, se rechaza, y Outlook puede apagar el reenvío (S7 de A). Hay que probarlo con cada banco.
5. **Refutada la fase 1 de A (reenvío) como camino PRO por defecto.** Choca con la regla de que el iPhone es el caso principal. La misma A dice que en Gmail hace falta computadora, y en iCloud hay que entrar a iCloud.com. Los «12–15 toques» son una estimación, no una prueba. Queda como opción solo si 5 personas lo logran solas.
6. **Refutada una idea de B:** el código `02 Tarjeta` del XML **no dice si la tarjeta es de crédito o de débito**. Por el XML no se puede saber si «subió la deuda».
7. **Refutado que el estado de cuenta «resuelve el "Ya pagué" con un dato real».** El estado de cuenta trae los intereses del pago mínimo de ese corte. Si la persona paga otro monto u otro día, la parte de intereses cambia: BAC los calcula por días. Es un estimado mejor, no el dato real.
8. **Choque con el spec que B no dice:** el spec aprobado (6e9 B) dice **«Nunca: … OCR en la nube (la foto sale del teléfono…)»**. No lo dice solo porque faltaba servidor. Por la regla 1 de CLAUDE.md, «Subí tu estado de cuenta» pide cambiar primero el spec y que Wilmer lo apruebe.
9. **Lo de Google (permisos restringidos, auditoría CASA y su precio, el permiso de los complementos, el reenvío que no se puede hacer desde la app del iPhone) no pude verificarlo.** Ninguna página abrió y no tenía buscador. La decisión «no a la API de Gmail completa» no depende del precio exacto, así que se sostiene igual.
10. **Anthropic:** es cierto que puede guardar hasta 2 años el contenido marcado, que los «Covered Models» exigen 30 días y que no entrena sin permiso. **«No retiene por defecto» no pude verificarlo** para una cuenta normal: la página manda a otra política, la comercial, que no abrió. Antes de prometer, hay que leer esa política o pedir retención cero (ZDR).

---

## 1. Ángulo A (correos), afirmación por afirmación

| # | Afirmación de A | Veredicto | Qué encontré |
|---|---|---|---|
| A1 | Cloudflare Email Routing recibe correo **gratis e ilimitado** en los planes Free y Paid. | **Confirmada** | La tabla de precios dice «Inbound emails (Email Routing): Unlimited / Unlimited». Abrí `email-service/platform/pricing.mdx` en GitHub de Cloudflare y era igual a la copia de A. |
| A2 | Máximo 25 MiB por correo; regla «atrapa todo» y direcciones con `+`; se puede mandar a un Worker. | **Confirmada** | `limits.mdx`: «Inbound message size 25 MiB». `email-routing-addresses.mdx`: el atrapa todo puede ir a un Worker; las direcciones con `+` siguen la RFC 5233. |
| A3 | Workers gratis hasta 100.000 al día con 10 ms de CPU; el plan pago cuesta US$5 al mes como mínimo; «mejor contar con los US$5». | **Confirmada** | `workers/platform/pricing.mdx`: «100,000 per day… 10 milliseconds», «minimum charge of $5 USD per month». La página de límites avisa que en el plan gratis un Worker complejo puede fallar con `EXCEEDED_CPU`. |
| A4 | Zaldo cobra US$4,99 al mes o US$35,88 al año; 14 días de prueba; «100+ usuarios». | **Confirmada** | En el `index.html` del repositorio `Roosterfishdev/zaldo-landing-page` (ramas main y master). Ojo: es el código del sitio en GitHub, no el sitio en vivo (mizaldo.com no abre). |
| A5 | La portada de Zaldo dice «Vos no hacés nada» y su política dice «solo cuando lo abrís». | **Confirmada** | Las dos frases están, textuales. |
| A6 | Zaldo usa el píxel de Meta y la API de Conversiones con tu **«correo cifrado con hash»**. | **Confirmada, con corrección** | La política dice «versión hasheada (irreversible) de tu correo». Un hash no es cifrado: un correo con hash se puede comparar con otro para reconocer a la persona. Eso es justo lo que sirve para medir anuncios, y por eso importa para la promesa de Homecoming. |
| A7 | Graph: `Mail.Read` delegado sirve con cuentas personales de Microsoft. | **Confirmada** | En la referencia de permisos de Graph: «The Mail.Read delegated permission is available for consent in personal Microsoft accounts.» |
| A8 | La verificación de publicador de Microsoft es gratis. Pide cuenta del Cloud Partner Program, dominio propio (no `onmicrosoft.com`) y doble factor. | **Confirmada** | En «Publisher verification overview» (Microsoft Learn): «Microsoft doesn't charge…», los requisitos están tal cual, y la regla de noviembre de 2020 también. |
| A9 | Outlook.com: desde el 16 set. 2024, las contraseñas de aplicación no sirven para IMAP ni POP (sí para SMTP). | **Confirmada (fuente débil)** | La fuente es el foro de Microsoft Q&A. Una persona del soporte dice «after 9.16… imap/POP… invalid» y otra respuesta dice que SMTP sigue sirviendo. Es un foro, no documentación. Igual, la conclusión (IMAP descartado) no depende de esto. |
| A10 | Outlook a veces apaga solo el reenvío. | **Confirmada (foro)** | Microsoft Q&A, marzo 2026: la respuesta dice que Microsoft puede apagar la regla si el destino rechaza los correos, y que pide verificar la identidad. |
| A11 | Presupuesto Familiar: pide `gmail.readonly`, lee formatos de BAC, ignora los ₡0,00 y **no cuenta las transferencias enviadas como gasto**; filtra con `from:(baccredomatic.cr OR baccredomatic.com)`. | **Confirmada** | En `appsscript.json` (el permiso), `parser.js` (los formatos, «Autorizaciones de verificación en 0.00») y el README («Las transferencias enviadas no se cuentan como gasto»). |
| A12 | gmail-britta prueba que el formato de filtro tiene `forwardTo`; **«la app podría dar el archivo… idea que baja errores»**. | **Refutada como idea que simplifica** | Es cierto que el formato existe (`single_write_accessor :forward_to, 'forwardTo'`). Pero la herramienta es vieja (usa Travis CI y cita un blog de 2009) y no prueba que Gmail importe hoy un filtro que reenvía. Además, importar suma pasos: bajar un archivo y subirlo en la versión de escritorio de Gmail. Para este público no baja errores; suma uno. |
| A13 | **«El Worker no lee el correo… solo revisa remitente, firma DKIM y palabras de códigos»**; frase propuesta: «No los guardamos abiertos, **no los leemos**…». | **Refutada** | Revisar el remitente, el DKIM y buscar «código» o «clave» es leer. Mostrar el código de confirmación de Gmail también lo es (salvo que se cierre y lo abra el teléfono). Lo honesto sería: «Una máquina nuestra revisa quién lo manda y si trae códigos, y lo cierra con la llave de tu teléfono. Nadie lo guarda abierto ni lo usa para mercadeo.» |
| A14 | Revisar el DKIM del banco protege contra correos falsos. | **Confirmada en parte; riesgo nuevo** | Dato nuevo, confirmado en `email-service/reference/postmaster.mdx`: «For Email Routing, incoming emails are **rejected** if they fail authentication according to the sender's DMARC policy». Si la firma DKIM del banco no llega entera después del reenvío de Gmail u Outlook, Cloudflare rechaza el correo. Entonces no llega nada, y Outlook puede apagar el reenvío (A10). Si llega entera o no, no pude verificarlo: hay que probarlo con BAC, BN, BCR y Popular. |
| A15 | En Gmail, el reenvío y los filtros que reenvían **no se configuran desde la app del iPhone**; hace falta computadora. | **No pude verificar** (Google bloqueado, sin buscador) | Si es cierta, que es lo más probable, **va en contra de la recomendación de A**. El público usa sobre todo el iPhone. Ver §3. |
| A16 | `gmail.readonly` y otros son permisos «restringidos»; piden CASA cada 12 meses; precio US$540–1.800 (TAC). | **No pude verificar** | Todas las fuentes son de Google o de consultoras que venden auditorías, y ninguna abrió. La decisión «no a la API de Gmail completa» se sostiene por lo que sí está verificado: el servidor tendría acceso a todo el correo. |
| A17 | El permiso de complemento que lee solo el correo abierto es «sensible», sin CASA; los complementos funcionan en la app de Gmail del iPhone. | **No pude verificar** | Decide la fase 2 de A. Antes de planear con esto, hay que abrir la doc de Google desde una red que no la bloquee. |
| A18 | Modo de prueba: 100 usuarios y la autorización vence cada 7 días; Project Strobe (2018) con auditorías de US$15.000–75.000. | **No pude verificar** | No decide nada. |
| A19 | Crear una dirección de reenvío por la API solo lo pueden hacer cuentas de servicio de Workspace, no cuentas @gmail.com. | **No pude verificar** | Si es falsa, cambia poco: igual habría que pedir un permiso restringido de Gmail. |
| A20 | Unroll.me: la FTC (2019) obligó a borrar recibos, sin multa. | **No pude verificar** (ftc.gov no abrió) | Es una lección de contexto; no decide costos. |
| A21 | Copilot y Monarch usan reenvío; Yahoo y AOL no sirven con Copilot; Monarch acepta hasta 10 MB y 30 MB. | **No pude verificar** | Las ayudas no abrieron. |
| A22 | «**Ninguna de las grandes** lee la bandeja entera con la API de Gmail». | **Refutada como generalización** | Sale de 4 apps, y de 2 de ellas no se abrió ninguna fuente. No alcanza para decir «ninguna». Además, el mismo A cuenta que Unroll.me leía la bandeja. |
| A23 | Una PWA no puede hablar IMAP. | **No pude verificar con fuente** | Es coherente con cómo funcionan los navegadores (no hay sockets TCP en Safari). No decide nada: IMAP ya está descartado por otras razones. |
| A24 | Costo del reenvío: US$0–5 al mes más el dominio. | **Confirmada para Cloudflare** | Falta sumar dónde se guardan los paquetes cerrados (R2 o KV). A lo da por incluido en «los mismos US$5». Es plausible con poco volumen, pero no lo calculé. |

---

## 2. Ángulo B (comprobantes), afirmación por afirmación

| # | Afirmación de B | Veredicto | Qué encontré |
|---|---|---|---|
| B1 | Document AI **Expense parser: US$0,10 por documento de 1 a 10 páginas** (US$0,09 u 0,08 con planes); esto corrige a R1, que decía US$0,01. | **Confirmada** | cloud.google.com/products/document-ai/pricing: «Expense parser (formerly receipt parser) $0.10 / 1 count… 1 count equals up to 10 pages». Enterprise OCR: US$1,50 por 1.000; Form Parser y Custom extractor: US$30 por 1.000. Hay además un «Bank statement parser» a US$0,75 por documento que B no menciona: es 7 veces más caro. |
| B2 | Claude Haiku 4.5: US$1 entrada y US$5 salida; Sonnet 5.5: US$2 y US$10; lotes a mitad de precio. | **Confirmada** | platform.claude.com, página de precios. |
| B3 | Visión: cuadros de 28×28 px = 1 token; nivel estándar hasta 1.568 px y 1.568 tokens; alta resolución (Claude 4.7 y posteriores) hasta 2.576 px y 4.784 tokens; solo JPEG, PNG, GIF y WebP; hasta 8000×8000 px y 10 MB; puede equivocarse con imágenes de menos de 200 px. | **Confirmada** | Página «Vision». No acepta HEIC. |
| B4 | Costo por imagen: foto del iPhone ~US$0,0027 (Haiku), ~0,012 (Sonnet), ~0,007 (Sonnet reducida); captura ~0,0026 / 0,011 / 0,006. | **Confirmada (la recalculé)** | Con 400 tokens de entrada y 150 de salida: Haiku 0,0027; Sonnet con foto 0,0119; reducida 0,0070. La captura en Sonnet me da 0,0102, no 0,011: diferencia chica. Son cuentas sobre precios de lista, no facturas. |
| B5 | A escala: 30.000 imágenes al mes ≈ US$80 con Haiku; ~US$3.000 con Document AI; ~US$300 con Textract o Azure. | **Confirmada para Haiku y Document AI; no pude verificar Textract ni Azure** | Los precios de AWS y Azure no abrieron (a mí tampoco). |
| B6 | Anthropic «no entrena sin permiso y **no retiene por defecto**, salvo contenido marcado (hasta 2 años)». | **No entrenar y los 2 años: confirmados. «No retiene por defecto»: no pude verificar** | La frase está en la página, pero dentro de los principios de ZDR y HIPAA. La misma página dice que la retención normal está en la «commercial data retention policy», y esa no abrió. Tampoco pude confirmar el plazo normal, que de memoria son 30 días. Para la promesa, hay que leer esa política o contratar ZDR. Confirmado aparte: los «Covered Models» (Fable y Mythos) exigen 30 días; B hace bien en evitarlos. |
| B7 | Azure Document Intelligence borra la entrada y el resultado a las 24 horas. | **Confirmada** | Microsoft Learn: «stores submitted input data and analyze results for 24 hours… automatically deletes». |
| B8 | AWS puede usar el contenido para mejorar sus servicios salvo que se configure la exclusión. | **Confirmada (en general)** | En «AI services opt-out policies»: «may use and store customer content for service improvement… model training». No pude abrir la lista de servicios para confirmar que Textract esté en ella. |
| B9 | En Azure, `prebuilt-receipt` (recibos térmicos) tiene español; Textract lee español, la letra a mano solo en inglés, altura mínima 15 px. | **Confirmada** | En las copias de Microsoft Learn y docs.aws que bajó B, con HTTP 200; las leí. |
| B10 | MDPBench: español 83,4 (Gemini 3 Pro), 72,8 (Sonnet 4.6), 71,4 (ChatGPT 5.2), 73,2 (Mistral OCR 4.0); Sonnet 4.6 baja de 85,0 a 69,3 **«en documentos fotografiados en español»**; publicado en **«junio 2026»**. | **Números confirmados; dos errores** | Las cifras están en el README de MDPBench. Pero la bajada de digital a fotografiado es **el promedio de todos los idiomas**, no del español. Y la fecha es otra: salió el 2026-04-01, se actualizó el 2026-07-20 y fue aceptado en NeurIPS 2026. |
| B11 | La 4.4 es voluntaria desde el 1 de abril de 2025 y obligatoria desde el 1 de setiembre de 2025; el Decreto 44739-H es del 8 nov. 2024; existe el «receptor manual». | **Confirmada** | En la presentación de Hacienda (marzo 2025), copia de B con HTTP 200: «Uso obligatorio versión 4.4: 1 de setiembre 2025», «Comprador que no es emisor ni receptor de CE». Hoy la página respondió 400. |
| B12 | Campos del tiquete: `Receptor` opcional; `DetalleServicio` opcional con hasta 1.000 líneas; `MedioPago` hasta 4 y obligatorio salvo ventas a crédito; `TipoMedioPago` 06 = SINPE Móvil, 07 = plataforma digital. | **Confirmada** | En el XSD del tiquete: `Receptor minOccurs="0"`, `LineaDetalle maxOccurs="1000"`, `MedioPago minOccurs="0" maxOccurs="4"`. En los Anexos: «obligatorio en todos los casos, excepto… códigos 02, 08 y 10, correspondientes a créditos». Ojo: la nota 26 de los Anexos dice por error «código 06, Recaudado por terceros»; la tabla y el XSD dicen 05. Un lector tiene que usar el XSD. La copia vino de un paquete npm, no de hacienda.go.cr (B lo dice). |
| B13 | **`MedioPago` sirve para «saber si se pagó con la tarjeta (sube la deuda)»**. | **Refutada** | El código es `02 Tarjeta`, sin separar crédito de débito (Anexos, nota 6). Con débito la deuda no sube. El XML no alcanza para esto: habría que preguntarle a la persona. |
| B14 | Nombres de archivo: `clave.xml`, `clave_respuesta.xml`, `clave.pdf`; `MensajeHacienda` trae `TotalFactura`. | **No la reabrí** | Está en la misma copia de los Anexos. No decide nada. |
| B15 | FinanceKit solo existe en EE. UU. (iOS 17.4+) y Reino Unido (iOS 18.4+); pide app en la categoría Finanzas, en la App Store de esos países, con un permiso especial de Apple. | **Confirmada** | developer.apple.com/financekit. Detalle: la página dice que lo pide el «Account Holder»; no vi escrito que tenga que ser «cuenta de organización». Para Costa Rica no cambia nada: no aplica. |
| B16 | Apple Pay llegó a Costa Rica el 2 de noviembre de 2021. | **Confirmada (fuente secundaria)** | En el texto fuente de Wikipedia, la fila de «November 2, 2021» abarca 3 países: Azerbaiyán, Colombia y Costa Rica. Es Wikipedia, no Apple. |
| B17 | Banco Popular manda por correo cada SINPE Móvil hecho o recibido; deja reenviar el comprobante por correo o WhatsApp. | **Confirmada** | Reabrí `bancopopular.fi.cr/banca-movil-bpdc/sinpe-movil/`: «se le remitirá un mensaje de notificación… al correo electrónico registrado». El reenvío está en `banca-movil-bpdc/`. |
| B18 | Popular: movimientos de 30 días en la app y 90 en la web, en CSV o PDF (la guía dice «SVG»). | **No pude verificar** | No reabrí el PDF. No decide nada. |
| B19 | El estado de cuenta de BAC trae pago de contado, pago mínimo con **la parte que va al capital y la de intereses**, fechas de corte y de pago, y las tasas anuales. | **Confirmada** (en la copia de B; hoy el PDF no abrió) | El folleto, versión 9, dice: «Cuánto del pago mínimo corresponde como aporte al principal y cuánto…» y «Se indicarán las tasas anuales de interés corriente, Tasa de Interés Total Anual y moratoria». B dice además que todo viene «en la primera página»: eso no está en el folleto. Es una suposición. |
| B20 | **Con el estado de cuenta, «Ya pagué» con intereses en 0 se resuelve «con un dato real, no estimado»**. | **Refutada (exagera)** | El folleto muestra que los intereses se calculan por días entre fechas («(deuda real x tasa interés) x días»). El desglose que trae el estado es el del **pago mínimo de ese corte**. Si la persona paga otro monto u otra fecha, la parte de intereses es otra. Es un estimado mucho mejor que el 0, pero no es el dato de su pago. En la pantalla habría que decir «aproximado». |
| B21 | BCR manda el estado de cuenta por el medio electrónico que elija el cliente, dentro de 5 días hábiles después del corte. | **No la reabrí** | La copia es de una sesión anterior. No decide nada. |
| B22 | La automatización «Transacción» de Atajos (iOS 17) le pasa monto, comercio y tarjeta; con una PWA se podría mandar al servidor. | **No pude verificar** | support.apple.com no abrió. Además, **choca con la simpleza**: armar la automatización a mano (ver §3). |
| B23 | En iPhone no hay «Compartir a la app» para una PWA (Web Share Target). | **No la reverifiqué** | La verificó V1 antes. Es coherente con lo que se sabe. |
| B24 | Leer el estado de cuenta a ~US$0,01 al mes por persona; **«se podría dar gratis»**. | **La cuenta, confirmada; la propuesta choca con 6e9 C** | La regla de 6e9 C dice «PRO nunca toca la matemática, el plan…». Leer el saldo y la tasa y cambiar la deuda **toca el plan**. Si pasa a lo gratis, lo gratis necesita servidor y cuenta, y eso cambia la promesa de lo gratis. Lo tiene que decidir Wilmer sabiendo esto. |

---

## 3. Choques con las restricciones del producto

**iPhone como caso principal.**
- **Reenvío (fase 1 de A):** Gmail pide computadora (A15, no pude verificar). En iCloud hay que entrar a iCloud.com (plausible según A). Importar un archivo de filtro suma pasos. Para alguien que solo tiene el iPhone, **puede que no se pueda**. Por eso la fase 1 de A no sirve como camino principal; como mucho, es una opción para quien tiene computadora. A lo reconoce en sus riesgos, pero lo recomienda igual.
- **«Subí tu estado de cuenta» (B):** si el estado llega como PDF adjunto al correo, en el iPhone hay que guardarlo en Archivos y después buscarlo desde la app: 5 o más pasos (V1). Si trae contraseña, no se sabe. Con una captura de pantalla es más corto, unos 5 toques.
- **HEIC:** que `<input type=file>` o `canvas` de Safari entreguen JPEG no está verificado (B lo dice). Si no, todo lo de fotos falla en el iPhone. Es lo primero que hay que probar.

**Simpleza y gente sin educación financiera.**
- **Apple Pay por Atajo (fase 3 de B):** es armar una automatización a mano en Atajos. Para este público no va. B lo manda a la fase 3, y está bien que quede ahí o en «nunca».
- **Leer el estado de cuenta:** trae varios números parecidos (saldo, pago de contado, pago mínimo, saldo de extrafinanciamiento, colones y dólares). Si la app lee mal y toma el pago de contado como saldo, cambia el plan entero. La pantalla de confirmación de B ayuda, pero es justo donde esta persona no sabe cuál número es el bueno. Hay que probarlo con 5 personas, no solo medir si la máquina acierta.

**La promesa y el spec.**
- El spec aprobado (6e9 B, fase 3 y «Nunca») dice: **«Solo leemos lo que vos pegás. Nada sale del teléfono.»** y **«Nunca: … OCR en la nube (la foto sale del teléfono y hace falta servidor)»**. B habla del descarte de R1 como si hubiera sido solo por falta de servidor. No es así: el spec también da como razón que la foto sale del teléfono. **Por la regla 1, nada de esto se construye sin cambiar antes el spec con la aprobación de Wilmer.**
- «No usamos tu información para mercadeo ni ventas» es compatible con las dos propuestas. «Nadie más que vos lo puede leer» (el cifrado de punta a punta de PRO-IDEAS) **no lo es**: tanto el reenvío como la lectura de fotos pasan por el servidor y por el proveedor abiertos. A y B lo dicen, pero la frase de A «no los leemos» es falsa (A13).
- Zaldo, que sería la competencia directa, usa el píxel de Meta (confirmado). Es un punto de diferencia real para Homecoming, pero solo si Homecoming de verdad no lo usa, tampoco en la página de PRO.

---

## 4. Qué queda en pie

- **Sí:** «Pegar» primero, sin servidor. Juntar muestras en la beta: correos, capturas, estados de cuenta y tiquetes. Medir con 30 comprobantes reales antes de cobrar. Nunca guardar sin que la persona confirme. No usar la API de Gmail completa ni IMAP. No usar Document AI Expense a US$0,10. Y el proveedor que se elija tiene que tener la exclusión activada (AWS) o que no retenga (Azure 24 h; Anthropic, con ZDR o después de leer su política comercial).
- **Solo con prueba:** reenvío a Cloudflare, con 5 personas **que tengan solo iPhone**, más una prueba de DMARC con cada banco. Si pasa, sigue con la frase honesta corregida.
- **Corregir en los informes:** A6 (el hash), A12, A13, A22, B10, B13 y B20, y agregar el choque con el spec «Nunca» (§3).

---

## 5. Fuentes que abrí yo en esta verificación

| Fuente | Quién la publica | Sesgo | ¿Abrió? |
|---|---|---|---|
| Document AI pricing (cloud.google.com/products/document-ai/pricing) | Google | Vendedor; precios de lista | Sí |
| Claude: Pricing, Vision, API and data retention (platform.claude.com) | Anthropic | Vendedor; **y es mi fabricante** | Sí |
| privacy.claude.com (retención comercial) | Anthropic | — | **No** (el proxy la bloquea) |
| Cloudflare docs en GitHub: email-service pricing, limits, email-routing-addresses, reference/postmaster; workers/platform/pricing | Cloudflare | Vendedor | Sí |
| Microsoft Learn: Graph permissions reference; Publisher verification overview; Document Intelligence data privacy | Microsoft | Vendedor | Sí |
| Microsoft Q&A (contraseñas de aplicación; reenvío apagado) | Foro oficial; responde personal de Microsoft | Semioficial | Copias de A con HTTP 200, leídas |
| AWS: AI services opt-out policies; Textract data protection | Amazon | Vendedor | Sí (la lista de servicios, no) |
| developer.apple.com/financekit | Apple | Vendedor | Sí |
| Wikipedia «Apple Pay» (HTML y texto fuente) | Comunidad | Secundaria | Sí |
| README de MDPBench (GitHub de Yuliang-Liu/MultimodalOCR) | Grupo académico (HUST) | Académico; mide documentos, no recibos | Sí |
| Zaldo: `index.html` y `privacy-policy.html` (GitHub de Roosterfishdev) | Zaldo | Publicidad y documento legal propio | Sí |
| Presupuesto Familiar (`parser.js`, `appsscript.json`, README) | Persona (CR) | Código abierto | Copias de A, leídas |
| gmail-britta (README y `filter.rb`) | Desarrollador independiente | Vieja | Sí |
| Banco Popular, página de SINPE Móvil | Banco | Primaria | Sí |
| Anexos 4.4 y XSD del tiquete (copia en npm `@facturacr/atv-sdk`) | Hacienda (vía tercero) | Primaria, copia no oficial | Copia de B, leída |
| Presentación 4.4 de Hacienda (marzo 2025) | Hacienda | Primaria | Copia de B (200); hoy devuelve 400 |
| Folleto de tarjeta de BAC v9 | BAC | Primaria del banco | Copia de B (200); hoy no abrió |
| Google (scopes, CASA, ayuda de Gmail), ftc.gov, precios de AWS y Azure, support.apple.com, ayuda de Copilot | — | — | **No abrieron** |
| Spec (§1 y 6e9) y PRO-IDEAS.md | Este proyecto | Interna | Sí |

---

## Cómo llegué aquí

- **Supuse** que lo que decide es: el costo, si funciona en el iPhone sin computadora, y si cabe en la promesa. Revisé primero esas afirmaciones y dejé de lado los datos de contexto (Unroll.me, Project Strobe).
- **Pesé más** lo que pude reabrir hoy. Cuando la página no abrió pero había una copia con HTTP 200 de otra sesión, la leí y lo digo. No trato eso igual que haberla abierto yo.
- **Dudas:** sin buscador, no pude buscar evidencia en contra fuera de las páginas que ya conocía. Lo de Google queda entero sin verificar, y es justo lo que decide si el reenvío o el complemento son posibles en el iPhone. La retención normal de Anthropic tampoco quedó clara.
- **Sesgos:** soy Claude. Confirmé los precios de Anthropic y no pude abrir los de OpenAI, Gemini, AWS ni Azure. La comparación de costos sigue cargada hacia Claude, y eso no dice que Claude sea mejor. Además, como el encargo era refutar, pude haber sido duro con frases que en el fondo apuntan bien (A13, B20). Las marqué refutadas porque dicen más de lo que se puede prometer, no porque la idea sea mala.
