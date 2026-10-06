# A4 · Bancos ticos: qué avisan por cada compra y por cada SINPE Móvil, y por dónde

5 oct 2026. Es solo investigación: no toca la app. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**No comprobado en iPhone:** nada de este informe se probó en un teléfono. No vi ni un solo SMS real de un banco tico.

---

## 0. En corto

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/A4-bancos.md`): versiones de las fichas, «solo correo» como inferencia, el monto no viene al final, muestra de BAC (38 compras + 3), costo de leer el correo, marcas [R] para lo leído con WebFetch.*

1. **La ley ya fija qué trae el aviso de una compra con tarjeta, y en qué orden.** Reglamento del Sistema de Tarjetas de Pago, art. 18: comercio, ciudad, país, fecha, hora, marca y últimos 4 dígitos, autorización, referencia, moneda y monto, «en el orden antes detallado», en menos de un minuto. [V BCCR, vigente desde el 18 dic 2025] El correo real de BAC (nov 2025, antes de esta edición) sigue ese orden, con «Tipo de Transacción» antes de «Monto», y cita los art. 18 y 19 [V muestra en GitHub]. Eso ayuda a leer compras con tarjeta con una regla común: el número después de «Monto» o «TOTAL» [I]. No vale para SINPE: el art. 38 no fija orden.
2. **Canal de la compra con tarjeta: el banco escoge uno gratis** (correo, SMS, push u otro); los demás puede cobrarlos (art. 19). [V] Lo que más se ve en público es el correo: hay código de terceros que lee correos de compra de BAC, BCR, BN y Promerica [V código], y el Popular lo dice en su página [V]. Si es el canal que más usa la gente: [NV]. El código público lee correo porque es lo único que un servidor puede leer [I].
3. **SINPE Móvil: la ley pide SMS y correo a los dos lados** (art. 100 e del Reglamento del Sistema de Pagos). [V] El Popular dice que avisa al correo [V] y no menciona SMS [I]. El BCR publicó en Facebook, sin fecha visible, que los SINPE que llegan de otros bancos se avisan «únicamente por correo electrónico» [R]. Si eso choca con el reglamento: [NV]; el art. 39 permite correo u otro canal acordado.
4. **Muestras públicas nuevas:** ya hay texto real del correo de compra de BAC (noviembre 2025), y formatos de correo de BAC (SINPE recibido y transferencia), BN, BCR y Promerica sacados de código de terceros. **Siguen sin aparecer SMS reales** de ningún banco.
5. **Los montos cambian de formato hasta dentro del mismo banco:** BAC escribe `CRC 22,000.00` en compras, `5.000,00 CRC` en transferencias y `4,000.00 Colones` en SINPE recibido. BN escribe `CRC 3525,00`. [V código de terceros]
6. **Una PWA no puede leer el correo sola.** Sin servidor propio, solo con la API de Gmail o de Microsoft desde el navegador [I]. Gmail pide permiso de «leer todo tu correo» y la revisión de Google; la auditoría anual es para apps que pasan los datos por un servidor propio, así que quizá no aplique [R]. Microsoft no pide auditoría [V]. Atajos tiene un disparador «Correo» con asunto y contenido, y desde iOS 17 puede correr sin preguntar [R, no comprobado en iPhone]; el problema de entregarle el dato a la PWA es el mismo de A2.
7. **Coopeservidores ya no existe como opción:** entró en resolución en 2024, el Popular compró su cartera y sus tarjetas ya no sirven. [V PDF del Popular] Scotiabank ahora se llama **DAVIbank** (dic 2025). [R]

¿Querés que las 15 muestras se pidan ya (plantilla en §9), antes de decidir nada sobre «Pegar»?

---

## 1. Correcciones a lo que ya sabíamos (2026-09-28)

| Lo que decía el informe 1 o su verificación | Lo que encontré |
|---|---|
| «El reglamento del BCCR no abrió (404)» y los campos mínimos venían del buscador | **Ya abrió.** El PDF vigente está en otra dirección (`/content/dam/bccr/sobre-bccr/gobierno-corporativo/reglamentos/reglamento-sistema-pagos.pdf`, edición 24, vigente desde el 12 dic 2025). El art. 38 confirma los campos. [V] |
| «Notificar por SMS **o** correo en menos de un minuto» (Teletica 2021) | Para SINPE Móvil el art. 100 e) dice SMS **y** correo, a la entidad que envía y a la que recibe. El art. 39 (general) pide correo gratis o el canal que se acuerde. El art. 97 deja cobrar el costo del SMS. [V] |
| Solo se hablaba de SINPE | **Las compras con tarjeta tienen su propio reglamento** (art. 18 y 19 del Reglamento del Sistema de Tarjetas de Pago), con orden de campos fijo y aviso en menos de un minuto. [V] |
| «BAC avisa por SMS desde 7070-1222» | Se sostiene **para SINPE Móvil** (desde ahí se mandan y reciben avisos y comandos «PASE», «SALDO», «ÚLTIMOS») [R]. Para compras con tarjeta, BAC manda **correo** [V muestra]; push en la app [R]. |
| «Popular avisa por correo» | Se sostiene y se precisa: compras con débito y crédito **siempre por correo**; con crédito **además SMS**; meta «que no supere los 5 minutos» (la ley dice menos de 1). SINPE Móvil enviado y recibido: **solo correo**. [V bancopopular.fi.cr] |
| «Correos de BAC con asunto "Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM"» (no se pudo verificar) | **Verificado** con 41 correos reales de noviembre 2025 en un repositorio público. Remitente entonces: `notificacion@notificacionesbaccr.com`. Otro repositorio dice que desde agosto 2026 sale de `NotificacionBAC@baccredomatic.cr`. [V; el segundo leído con WebFetch] |
| «No hay muestras públicas de BNCR, BCR ni Popular» | Hay **formatos** (no textos completos) de BN, BCR y Promerica dentro de código de terceros que dicen leer correos reales. De Popular, solo pruebas con texto inventado. [V código] |
| «4,5 millones de cuentas activas» | 4,23 millones de suscripciones a dic 2024 [V La Nación]; ~4,6 millones a marzo 2026 [R]. Y el dato que faltaba: **cerca del 80 % de la población mayor de 15 años usaba SINPE Móvil** a dic 2024 (investigación del BCCR). [V La Nación] |
| «Zaldo necesita servidor y permiso de leer todo el correo» | **A medias.** Un complemento de Gmail que se abre al ver un correo puede pedir permiso **solo para el correo abierto** [I por cómo funcionan los complementos; no abrí la ficha de Zaldo]. Lo que sí necesita servidor es guardar y la «importación automática» del plan Pro. |
| (nota nueva; nadie lo había dicho así: el 28 set dijo que una PWA no lee SMS ni notificaciones) | Existe: hay un disparador «Correo» (por remitente, asunto, cuenta) y la entrada trae asunto y contenido. [R: guía de Apple y foros, sitios bloqueados] Por defecto pide confirmación antes de correr [R]. No comprobado en iPhone. |
| Lista de bancos del encargo con Coopeservidores y Scotiabank | Coopeservidores salió (resolución 2024). Scotiabank pasó a ser DAVIbank el 3 dic 2025 [V ficha]; que se una a Davivienda: [NV]. |

---

## 2. Lo que manda la ley (BCCR)

**Reglamento del Sistema de Pagos** (edición 24, vigente desde el 12 dic 2025, publicado en La Gaceta 234). [V]

- **Art. 38:** toda transacción sobre una cuenta se notifica electrónicamente; si se liquida en línea, **en menos de un minuto** (en lotes, máximo una hora). Datos mínimos «según corresponda»: nombre de quien origina, fecha (día, mes, año, hora y minuto), tipo (cobro o pago), cuenta enmascarada, referencia, moneda y monto, teléfono y correo para consultas.
- **Art. 39:** notificar **gratis al correo**, o por otro canal acordado, que se puede cobrar.
- **Art. 93:** en SINPE Móvil se avisa la suscripción, la desafiliación y cada movimiento.
- **Art. 97:** el banco puede pasarle al cliente el costo del SMS de cada aviso.
- **Art. 100 e):** «tanto la entidad origen como la entidad destino deberán enviar un mensaje SMS al número de teléfono móvil y al correo electrónico de sus respectivos clientes».

**Reglamento del Sistema de Tarjetas de Pago** (edición 6, vigente desde el 18 dic 2025). [V]

- **Art. 18:** el emisor avisa **todas** las compras, en menos de un minuto, con: «nombre del afiliado o nombre del cajero automático; ciudad; país; fecha; hora; marca de la tarjeta y número de la tarjeta (enmascarada, últimos 4 dígitos); número de autorización; número de referencia; moneda y monto; **en el orden antes detallado**».
- **Art. 19:** gratis por **al menos un canal** (correo, SMS, push u otro); otro canal adicional se puede cobrar si la persona lo elige.
- Agregar una tarjeta a Apple Pay o Google Wallet se avisa en menos de un minuto **por SMS y por correo**.

Qué significa para Homecoming [I]: el monto viene **después de la palabra «Monto»** (o «TOTAL», «monto de»), pero **no al final**: el art. 18 pone después el teléfono y el correo del banco, y en los 38 correos de compra de BAC el último número nunca es el monto. Eso arregla el error que encontró la verificación (la expresión regular agarraba la fecha o la referencia): hay que buscar el número que sigue a «Monto», «TOTAL» o «monto de», no el primer número.

---

## 3. Banco por banco

Orden: lo que se avisa por compra, por SINPE Móvil, billeteras, formato conocido, exportar.

### BAC Credomatic
- **Compra con tarjeta:** correo por cada compra. Asunto `Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM`. [V 38 correos de compra de una muestra de 41, nov 2025] Remitentes vistos: `notificacion@notificacionesbaccr.com` (2025) [V]; `notificacion@baccredomatic.cr` (jul–ago 2026) y `NotificacionBAC@baccredomatic.cr` (desde ago 2026) [R, resumen de WebFetch del PR #301]. Pagos de tarjeta y retiros sin tarjeta salen de `alerta@baccredomatic.com` [V]. Push en la app «cada vez que hay una transacción» si se activa [R]. Elegir: en Banca en Línea, «Administrar notificaciones de compras con sus tarjetas» [R]; otro resumen dice que eso no está disponible en Banca en Línea para Costa Rica [R]. **Contradicción sin resolver.**
- **SINPE Móvil:** SMS desde **7070-1222** al recibir, con monto, nombre, descripción y referencia [R]. Correo: hubo remitente `sinpe@notificacionesbaccr.com` hasta abril 2026 [R, WebFetch]. Dos formatos de correo de transferencia en código de un tercero (ver §4). [V código]
- **Apple Pay:** desde el 2 nov 2021 [V respuesta de BAC en su ficha de App Store; V Delfino]. **Google Wallet:** desde el 28 feb 2023 [V La Nación].
- **Exportar:** en Banca en Línea (web) los movimientos salen en CSV, QIF, RBS, texto, MT940, PDF o Excel (XLS) [R]. Estados de cuenta en PDF: un proyecto los lee por etiquetas [R, WebFetch]. En la app: [NV].
- Otros: la app se usa en toda Centroamérica (10 M+ descargas en Play [V]); «más de 1,6 millones» de clientes la usan en Costa Rica [R].

### Banco de Costa Rica (BCR)
- **Compra:** correo desde `bcrtarjestcta@bancobcr.com`, en tabla con fecha `DD/MM/AAAA HH:MM`, monto `1,234.00` y comercio [V código de tercero]. SMS para compras: [NV].
- **SINPE Móvil:** correo desde `mensajero@bancobcr.com`, con «Nombre cliente Destino:», «Esta transacción fue realizada el DD/MM/AAAA a las…» y «Monto: 1,234.00» [V código]. BCR publicó que los SINPE que **llegan de otras entidades** se notifican «únicamente por correo electrónico» [R, publicación de Facebook, fecha desconocida].
- **Push de la app:** la versión 2.34.0 (9 may 2025) agregó «Notificaciones push promocionales e informativas» [V ficha]. Push por transacción: [NV].
- **Apple Pay:** 2 nov 2021 [V Delfino]. **Google Wallet:** 28 feb 2023 [V La Nación].
- **Exportar:** la app ofrece «descarga de movimientos» de cuentas y de tarjetas [V ficha]; formato [NV]. Una reseña de 2025 dice que descargar comprobantes de SINPE «no funciona siempre» [V reseña en Play].

### Banco Nacional (BN)
- **Compra:** correo desde `@bncr.fi.cr`: «comprobante de Compra realizada en {COMERCIO} el {D} de {Mes} de {AAAA}», «TOTAL: CRC 3525,00» o «USD 3.39», fecha `Ago 29, 2026 - 08:28` [V código de un complemento de Gmail tico]. Se puede elegir SMS o correo [R]. Los SMS del BN salen con remitente **«BNCR»**, no desde un número [V Delfino 2022]. La versión 98.1 de BN Móvil (18 ago 2026) dice «Mejoras en la autenticación y en las notificaciones de transacciones» [V ficha]: puede que ya haya push por compra [I].
- **SINPE Móvil:** canal exacto [NV]. Tiene app aparte «BN SINPE Móvil» con bandeja de notificaciones (2019) [V ficha].
- **Apple Pay:** Mastercard desde el 10 nov 2023 [V Teletica, contenido comercial]; Visa y Mastercard hoy [R]. **Google Wallet:** desde el 25 nov 2024 [V El Financiero]. el BN anunció que BN Pay (su billetera propia en Android) dejaba de funcionar el 1 ene 2026 [V El Financiero].
- **Exportar:** la app tiene «Historial de comprobantes» y «Gráficas de consumo» [V ficha]; exportar movimientos [NV].

### Banco Popular
- **Compra:** «Se notificará **siempre por correo** electrónico y para tarjetas de crédito **también** se notifica con un mensaje SMS», «tratando de que no supere los 5 minutos». [V bancopopular.fi.cr/notificaciones-tarjetas] (página del 15 may 2025, antes de la edición 6) [V] Remitente: `infopersonal@bancopopular.fi.cr` aparece en pruebas de un tercero [NV: no sé si es real].
- **SINPE Móvil:** «Cuando el cliente… realiza o recibe una transferencia por SINPE móvil, se le remitirá un mensaje de notificación… al correo electrónico registrado». [V] La página solo habla de correo (5 ago 2026) [V]; que no haya SMS ni push es [I]. Al afiliarse, el aviso llega «tanto por la aplicación como a su correo» [V].
- **Push de la app:** «notificaciones instantáneas» desde la 7.10.27 (7 set 2023); en oct–nov 2024 agregaron alertas «cada vez que ingrese a Banca Móvil» (inicio de sesión) y para pedir pines [V ficha]. Por compra o por SINPE: [NV].
- **Apple Pay:** desde la app desde el 17 jun 2025 (versiones 7.13.63 y 7.13.74, mismo día) [V ficha]; el Popular no estaba en la lista de Apple de dic 2024 [V El Financiero]. **Google Wallet:** sí (Mastercard crédito, Visa crédito y débito) [V página del Popular; V El Financiero dic 2024].
- **Exportar:** «Descargar el estado de cuenta y los movimientos del mes» en la app [V ficha]; los estados de cuenta solo de meses vencidos; movimientos del mes en Cuentas → movimientos [V preguntas frecuentes]. Formato [NV].

### Davivienda
- App nueva «App Davivienda Costa Rica» con «método de autorizar transacciones PUSH Notifications» [V ficha]. Un resumen dice que con push activo se mantienen las alertas por correo, y si falla el push llegan por SMS [R; puede ser de Davivienda Colombia].
- SINPE Móvil: [NV]. **Apple Pay y Google Wallet:** sí (dic 2024) [V El Financiero]; Google Pay con Evertec [R].
- Exportar: [NV].

### DAVIbank (antes Scotiabank)
- Cambio de nombre en dic 2025; mismas tarjetas, claves y app [R]. La app ofrece «Pago con Apple Pay» [V ficha]. Google Wallet: Scotiabank estaba en la lista [V El Financiero dic 2024].
- Avisos por compra y SINPE: [NV].

### Promerica
- **Compra:** correo desde `info@promerica.fi.cr` con «Comercio», «Fecha/hora» y «Monto» en negrita `CRC: 1,234.00` [V código de tercero]. Aviso instantáneo al celular por cada transacción de débito [R].
- SINPE Móvil: [NV]. **Apple Pay:** 2 nov 2021 [V]. **Google Wallet:** 28 feb 2023 [V].
- La app nueva «Promerica Móvil» habla de «Wallets» y de «mejoras en… notificaciones» [V ficha]. Exportar: [NV].

### Coopenae
- Apple Pay y Google Wallet (dic 2024) [V El Financiero]. Tiene la app Wink [R]. Avisos y exportar: [NV].

### Coopeservidores (CS)
- **Fuera.** En resolución desde 2024; el Banco Popular compró créditos y tarjetas; «las tarjetas de CS ya no están vigentes» [V preguntas frecuentes del Popular, ago 2024]. Sus clientes ahora reciben los avisos del Popular [I].

### Coopealianza
- La app deja escoger qué movimientos avisar y por cuál canal; SMS en tiempo real [R]. Comprobantes en PDF (2020) [V ficha]. Google Wallet sí [V ficha]; Apple Pay [NV] (no estaba en la lista de dic 2024). App aparte de SINPE Móvil [V].

### Kash
- Servicio de BAC International Bank para mandar plata entre personas con tarjeta de débito o SINPE Móvil, en toda Centroamérica [R]. Avisos: [NV]. No es banco: sus movimientos también salen en el aviso del banco de la tarjeta [I].

---

## 4. Formatos de texto que se conocen

Ninguno trae nombres ni comercios: los cambié por marcadores, igual que tarjeta y autorización; en el ejemplo de BAC el monto y la hora son los del correo publicado. Dejé igual las palabras fijas, los separadores y el orden.

**BAC, compra con tarjeta (correo, nov 2025)** [V 41 correos reales en `sebascrugu/finanzas-email-tracker`]
```
Asunto: Notificación de transacción {COMERCIO} 30-11-2025 - 09:09
Comercio: {COMERCIO}   Ciudad y país: {CIUDAD o vacío}, Costa Rica
Fecha: Nov 30, 2025, 09:09   VISA ***********1234   Autorización: 000000
Referencia: {número o vacío}   Tipo de Transacción: COMPRA
Monto: CRC 22,000.00
… Este comprobante de su transacción hace referencia al artículo 18 y 19 del
reglamento del sistema de tarjetas de pago establecidos por el BCCR.
```
- Monto siempre `CRC` o `USD` antes del número, coma de miles y punto decimal. Hay casos `USD .00` y `CRC .00` [V]: puede ser un cargo de verificación o un error del extractor [I].
- «Referencia» puede venir vacía; «Ciudad» también [V].
- Otros tipos en la muestra: `QUASI_CASH` (5 de 38 compras), «Comprobante de Pago de Tarjeta» y «Retiro sin tarjeta», estos dos con la moneda detrás (`99,999.99 CRC`) [V]. `DEVOLUCION`: resumen del PR #301 [R].

**BAC, transferencia recibida (correo)** [V docstring del mismo repositorio; texto completo no visto]
```
BAC Credomatic le comunica que {REMITENTE} realizó una transferencia electrónica a su cuenta N° *****1234.
La transferencia se realizó el día DD-MM-AAAA a las HH:MM:SS horas; por un monto de 5.000,00 CRC,
por concepto de: {DETALLE}  El número de referencia es {NÚMERO}
```
**BAC, SINPE recibido (correo)** [V mismo repositorio]
```
… recibió una transferencia SINPE con el número de referencia {N} a su cuenta IBAN {…}
por un monto de 4,000.00 Colones por concepto {DETALLE}, … el día DD/MM/AAAA a las HH:MM PM.
```
Ojo: **mismo banco, dos separadores** (`5.000,00` y `4,000.00`) y dos formatos de fecha. La referencia de SINPE tiene 25 dígitos y es la misma en los dos bancos [R, WebFetch].

**BN, compra (correo)** [V código de `Leiner117/Aurum`, complemento de Gmail tico]
```
… comprobante de Compra realizada en {COMERCIO} el 29 de Agosto de 2026 …
TOTAL: CRC 3525,00        (o USD 3.39)
Ago 29, 2026 - 08:28
```
**BCR, compra (correo de `bcrtarjestcta@bancobcr.com`)**: tabla con `DD/MM/AAAA HH:MM`, monto `1,234.00`, comercio que termina en «CR». **BCR, SINPE Móvil (correo de `mensajero@bancobcr.com`)**: «Nombre cliente Destino:», «Esta transacción fue realizada el DD/MM/AAAA a las», «Monto: 1,234.00». [V código de `gcerdas16/expense-tracking-dashboard-`]

**Promerica, compra (correo de `info@promerica.fi.cr`)**: filas «Comercio», «Fecha/hora», «Monto» con `CRC: 1,234.00`. [V mismo código]

**SMS:** ningún texto real público de ningún banco. [búsqueda en prensa, foros, GitHub y tiendas: nada]

Formatos de monto vistos en total: `CRC 22,000.00` · `USD 44.52` · `99,999.99 CRC` (pagos y retiros de BAC) · `5.000,00 CRC` · `4,000.00 Colones` · `CRC 3525,00` · `CRC: 1,234.00` · `₡25,000.00` (este último en una prueba inventada [NV]). Fechas: `30-11-2025 - 09:09` · `Nov 30, 2025, 09:09` · `DD/MM/AAAA a las HH:MM PM` · `29 de Agosto de 2026` · `Ago 29, 2026 - 08:28`.

---

## 5. Apple Pay y Google Wallet

| Entidad | Apple Pay | Google Wallet |
|---|---|---|
| BAC | 2 nov 2021 [V] | 28 feb 2023 [V] |
| BCR | 2 nov 2021 [V] | 28 feb 2023 [V] |
| Promerica | 2 nov 2021 [V] | 28 feb 2023 [V] |
| Scotiabank / DAVIbank | 2 nov 2021 [V] | sí, antes de dic 2024 [V] |
| BN | 10 nov 2023, Mastercard [V]; Visa después [R] | 25 nov 2024 [V] |
| Popular | entre dic 2024 y jun 2025; desde la app, 17 jun 2025 [V ficha] | sí, antes de dic 2024 [V] |
| Davivienda | sí, antes de dic 2024 [V] | sí [V] |
| Coopenae | sí [V] | sí [V] |
| Coopecaja, BCT, Multimoney | sí [V] | BCT y Multimoney sí [V] |
| CoopeAnde | [NV] | sí [V] |
| Coopealianza | [NV] | sí [V ficha] |

Fuente de «sí, antes de dic 2024»: El Financiero, 7 dic 2024, que cita la página de Apple y la app de Google [V]. La lista oficial de Apple está en support.apple.com (bloqueado).

Por qué importa [I]: el disparador «Transacción» de Atajos (A2) solo ve pagos con Apple Pay. **No ve SINPE Móvil ni compras con la tarjeta física.**

---

## 6. Cuántos usan qué

- **Android 69,34 % · iOS 30,66 %** en Costa Rica, septiembre 2026, por páginas vistas [R StatCounter; el sitio no abrió]. Mide tráfico web, no personas [I].
- **SINPE Móvil:** cerca del **80 %** de la población mayor de 15 años lo usaba a dic 2024; 4,23 millones de suscripciones; usuario promedio de 41 años; 51,4 % mujeres [V La Nación, investigación del BCCR]. Ojo: la verificación del 28 sep dejó la base de ese 80 % como dudosa (suscripciones son teléfonos, no personas); no usarlo en pantalla. El informe 4 del 28 sep da 745,5 millones para 2025. En 2025: ~747 millones de transacciones y ₡12,6 billones; hoy más de 2 millones al día [V Teletica, ago 2026]. El BCCR prepara una versión nueva con códigos QR [V Teletica]: los textos de los avisos podrían cambiar [I].

---

## 7. Exportar movimientos

| Entidad | Desde la app | Formato |
|---|---|---|
| BAC | [NV] | Web: CSV, QIF, RBS, texto, MT940, PDF, XLS [R] |
| BCR | «Descarga de movimientos» de cuentas y tarjetas [V] | [NV] |
| BN | Historial de comprobantes [V] | [NV] |
| Popular | Movimientos del mes y estados de cuenta [V] | [NV] |
| Coopealianza | Comprobantes [V] | PDF [V] |
| Resto | [NV] | [NV] |

Sigue en pie lo del 28 sep: es un camino de computadora, no para el público de Homecoming. Si algún día se usa, CSV es lo único que se lee sin bibliotecas.

---

## 8. El correo como canal

**Qué bancos mandan correo por compra:** BAC, BCR, BN, Popular (siempre) y Promerica [V Popular; V código de terceros para los otros]. Por SINPE Móvil: BAC, BCR y Popular [V código / V Popular]. Es el canal más parejo entre bancos, y la ley obliga a que el correo sea gratis (art. 39 de pagos).

**¿Puede una PWA leer esos correos sin servidor?**

- **IMAP desde el navegador: no existe.** Una página web no puede abrir conexiones TCP crudas. Chrome tiene «Direct Sockets», pero **solo para Isolated Web Apps** (apps empaquetadas, de escritorio y Chrome OS), no para PWAs ni Safari. [V developer.chrome.com]
- **API de Gmail desde el navegador: técnicamente sí, sin servidor propio**, con inicio de sesión de Google en la página [I; la documentación de Google no abrió]. Pero `gmail.readonly` es un permiso «restringido»: da **todo** el buzón; para salir de prueba exige verificación de Google; la **auditoría CASA anual** es para apps que tocan esos datos desde un servidor propio [R], así que una PWA sin servidor quizá no la necesite [I]. Costos según resúmenes: de US$540–1.800 hasta US$15.000–75.000 [R]. En modo prueba: máximo 100 personas y hay que volver a dar permiso cada 7 días [R]. Y Google sigue viendo todo. Rompe la simpleza y el «todo vive en tu teléfono».
- **Outlook/Hotmail (Microsoft Graph):** el permiso `Mail.Read` existe para cuentas personales [V learn.microsoft.com]; el permiso da todo el correo; no pide administrador ni auditoría anual [V learn.microsoft.com].
- **iCloud Mail** (lo normal en iPhone): solo IMAP. Desde una página web, nada. [I]
- **Complemento de Gmail tipo Zaldo:** corre en servidores de Google (Apps Script), no en el teléfono. Si es de los que se abren al ver un correo, puede pedir solo ese correo [I]. Zaldo además guarda en su propio servidor y tiene cuentas [R, informe 6]. Un complemento propio no necesita servidor de Homecoming: corre en Apps Script con la cuenta de Google de la persona, y el permiso del correo abierto es «sensible», sin CASA [R]. Los datos pasan por Google, y en iPhone la entrega a la PWA choca con lo de A2 [I].
- **Reglas que reenvían el correo:** ¿a dónde? Una PWA no tiene buzón. Haría falta un servidor que reciba el correo y vea los montos. Igual que finerd antes de iOS 27 (A1, A2).
- **Atajos en iPhone:** hay disparador «Correo» con remitente y asunto, y la entrada trae «Asunto» y «Contenido» [R]. Desde iOS 17 se puede poner en «Ejecutar de inmediato», con un aviso que no se apaga [R]. Si sigue igual en iOS 26–27: [NV]. Y entregarlo a la PWA choca con lo mismo de A2: «Abrir URL» abre Safari, con otro almacenamiento; lo único que queda es **copiar y abrir la app** para que la persona pegue. No comprobado en iPhone.
- **Android:** una PWA no puede leer notificaciones, SMS ni correo. Solo recibir lo que la persona comparte (Web Share Target) [V Chrome, vía A3]. En Android, abrir una URL sí llega a la PWA, y MacroDroid o Tasker leen avisos (A3).

**Veredicto (5 líneas)**
1. El correo es el canal más completo y parejo: todos los grandes lo mandan y la ley fija el orden de los datos.
2. Una PWA no lo puede leer sola: o servidor nuestro, o API de Gmail/Microsoft con permiso de leer todo y auditoría anual.
3. Las dos rompen «todo vive en tu teléfono» y la simpleza; no las recomiendo.
4. Lo que sí sirve: que la persona **copie el correo o el SMS y toque «Pegar»**, con una lectura que confíe en «Monto»/«TOTAL» y pregunte si duda.
5. Atajos con disparador «Correo» podría ahorrar el copiar, pero no el pegar; y nadie lo probó con bancos ticos.

---

## 9. Muestras reales que faltan y cómo pedirlas

**Faltan:** todo SMS (BAC 7070-1222, BN «BNCR», crédito del Popular, Promerica, Coopealianza); el texto completo del correo de SINPE de BN, Popular, Davivienda y DAVIbank; el aviso push de cualquier app tal como sale en la pantalla bloqueada del iPhone (sirve para A2); si el SMS de SINPE llega en los dos lados como pide la ley.

**Cómo pedirlas:** 5 personas, cada una de un banco distinto (BAC, BN, BCR, Popular y Promerica o Davivienda). 3 mensajes cada una: una compra con tarjeta, un SINPE que mandó y un SINPE que recibió. Texto para mandarles:

> Hola. Estoy probando una app de finanzas que lee el aviso del banco cuando uno lo pega. ¿Me ayudás con 3 avisos tuyos: una compra con tarjeta, un SINPE que mandaste y uno que recibiste?
> Copiá el texto tal cual (SMS, correo o notificación) y cambiá los datos privados por X, **sin borrar letras, puntos ni comas**: nombres → XXXX; en tarjeta, autorización y referencia cambiá cada número por otro número (no por X), así la app sigue viendo números que confunden.
> Decime también: de qué número o correo llegó, por cuál canal (SMS, correo o la app), y a qué hora fue la compra contra la hora del aviso.
> Si es notificación de la app, mandá una captura de la pantalla bloqueada, con tus datos tapados.

Para la prueba: guardar cada muestra en un archivo de pruebas, escribir la lectura contra ellas, y **que otra persona escriba 5 muestras más** que la lectura no vio (regla 12: que la prueba pueda fallar).

---

## 10. Tabla Banco × canal × dato

C = correo · S = SMS · P = push de la app · — = no hay · ? = no sé

| Entidad | Compra: canal | Compra: formato | SINPE enviado | SINPE recibido | Apple Pay | Google Wallet | Exportar |
|---|---|---|---|---|---|---|---|
| BAC | C [V]; P [R]; S ? | Orden art. 18; `CRC 22,000.00` [V] | ? | S 7070-1222 [R]; C [V] | 2021 [V] | 2023 [V] | Web CSV/XLS/PDF… [R] |
| BCR | C [V]; S ? | Tabla, `1,234.00` [V] | C [V] | C solo, de otros bancos [R] | 2021 [V] | 2023 [V] | App, formato ? |
| BN | C [V código]; S para compras [R] (sus SMS salen como «BNCR» [V]); P ? | `TOTAL: CRC 3525,00` [V] | ? | ? | 2023 [V] | 2024 [V] | ? |
| Popular | C siempre; S en crédito [V] | ? | C solo [V] | C solo [V] | 2025 [V] | sí [V] | App, formato ? |
| Davivienda | P y C [R] | ? | ? | ? | sí [V] | sí [V] | ? |
| DAVIbank | ? | ? | ? | ? | sí [V] | sí [V] | ? |
| Promerica | C [V]; S o P [R] | `CRC: 1,234.00` [V] | ? | ? | 2021 [V] | 2023 [V] | ? |
| Coopenae | ? | ? | ? | ? | sí [V] | sí [V] | ? |
| Coopealianza | S, se elige [R] | ? | ? | ? | ? | sí [V] | PDF comprobantes [V] |
| Coopeservidores | — (pasó al Popular) [V] | — | — | — | — | — | — |
| Kash | ? | ? | ? | ? | — | — | ? |

---

## Fuentes evaluadas

1. **BCCR, Reglamento del Sistema de Pagos**, PDF, edición 24, vigente desde el 12 dic 2025. Regulador. Sin interés comercial. Primaria. **Abierta y leída** (art. 38, 39, 93, 97, 100).
2. **BCCR, Reglamento del Sistema de Tarjetas de Pago**, PDF, edición 6, vigente desde el 18 dic 2025. Regulador. Primaria. **Abierta y leída** (art. 18, 19, billeteras). La lista de reglamentos salió del JSON de la página de reglamentos del BCCR.
3. **Banco Popular, «Notificaciones» de tarjetas, «SINPE móvil», «Servicios SINPE», preguntas frecuentes de Banca Móvil, «Billetera Digital en Apple»**. El banco, sobre su propio servicio; puede describir lo ideal y no lo real. Primarias. **Abiertas.**
4. **Banco Popular, preguntas frecuentes de la compra de cartera de Coopeservidores** (PDF, ago 2024). El banco comprador. Primaria. **Abierta.**
5. **Fichas de App Store (Costa Rica)** de Banca Móvil BAC, BCR Móvil, BN Móvil, BN SINPE Móvil, Banca Móvil BPDC, App Davivienda, DAVIbank, Promerica Móvil, Coopealianza Virtual y SINPE Móvil, Kash. Las escribe cada banco (marketing) y las reseñas son de usuarios. Primarias para notas de versión y respuestas del banco. **Abiertas.**
6. **Fichas de Google Play** de BAC, BCR Móvil y BN Móvil. Igual que arriba. **Abiertas.**
7. **GitHub `sebascrugu/finanzas-email-tracker`**: archivo `bac_email_analysis_nov2025.json` (41 correos reales de BAC, remitentes y cuerpos) y `bac_parser.py` (formatos de transferencia y SINPE). Proyecto personal tico; el autor publicó sus propios correos (con tarjeta enmascarada). Es la muestra real más dura que hay, pero de una sola persona y de tarjetas AMEX y VISA de BAC. **Abiertos en crudo** (raw.githubusercontent).
8. **GitHub `Leiner117/Aurum`**, `gmail-addon/Parser.gs` (BAC y BN). Proyecto personal; formatos en comentarios del código, sin muestras completas. **Abierto en crudo.**
9. **GitHub `gcerdas16/expense-tracking-dashboard-`**, `src/lib/email-processor.ts` (BCR, BAC, Promerica, Credix). Proyecto personal; remitentes y etiquetas dentro de expresiones regulares. **Abierto en crudo.**
10. **GitHub `Machillo/J.A.R.V.I.S` PR #301** (remitentes de BAC por fecha, referencia de 25 dígitos). Proyecto personal. **Leído con WebFetch**, que pasa el texto por un modelo que resume: puede haber errores de copia.
11. **GitHub `memogrg/Compound-Ascend` PR #738** (4 sep 2026). Proyecto personal; confirma el asunto de BAC y la falta de muestras. **Leído con WebFetch.**
12. **GitHub `vortizleon/budget-tracker` PR #18** (lee estados de cuenta PDF de BAC). **Leído con WebFetch.**
13. **El Financiero**, «¿Cuáles bancos… billeteras de Google y Apple?» (7 dic 2024) y «guía… fin de BN Pay» (26 dic 2025). Prensa económica; la primera cita a Apple y Google. Secundaria seria. **Abiertas.**
14. **La Nación**, Google Wallet en Costa Rica (28 feb 2023) y perfil de usuarios de SINPE Móvil (1 dic 2025, cita investigación del BCCR). Prensa. **Abiertas.**
15. **Teletica**, BN habilita Apple Pay (10 nov 2023, **contenido comercial**: lo paga el anunciante) y cambios a SINPE Móvil (26 ago 2026, cifras del BCCR). **Abiertas.**
16. **Delfino**, Apple Pay llega (2 nov 2021), consejos del BN con remitente «BNCR» (2022), cambios del BCR en SINPE (16 jun 2025). Prensa. **Abiertas.**
17. **developer.chrome.com, Direct Sockets.** Google. Primaria sobre Chrome. **Abierta.**
18. **learn.microsoft.com, permisos de Graph (`Mail.Read`).** Microsoft. Primaria. **Abierta.**
19. **BAC: Facebook (7070-1222), Centro de Ayuda (notificaciones, SINPE, estados de cuenta), PDF de alertas.** El banco. Primarias, pero **solo resumen** (sitios bloqueados).
20. **BCR: publicación de Facebook** sobre SINPE entrante solo por correo. El banco. **Solo resumen**; fecha desconocida.
21. **StatCounter**, cuota de sistemas en Costa Rica (sep 2026). Empresa de analítica; mide páginas vistas en sitios con su código. **Solo resumen** (no abrió).
22. **Guías de Apple de Atajos (disparadores de comunicación)** y foros de Automators. Apple es primaria, pero **solo resumen** (bloqueado); el foro es de usuarios.
23. **Resúmenes sobre CASA y `gmail.readonly`** (issues de GitHub de otros proyectos, blogs de empresas que venden integraciones). Interesados; **solo resumen**. Las cifras de costo son orientativas.
24. **Resultados del buscador sobre Promerica, Davivienda, Coopealianza, DAVIbank, Kash, Zaldo, nopasanada.** **Solo resumen.**

## Hosts bloqueados

- baccredomatic.com, ayuda.baccredomatic.com, comunicados.baccredomatic.com (403 o sin respuesta)
- bancobcr.com, bncr.fi.cr, promerica.fi.cr, davivienda.cr, davibank.cr (no probé todos: el encargo ya los daba por bloqueados)
- coopealianza.fi.cr, coopenae.fi.cr, coopeservidores.fi.cr / cs.fi.cr, scotiabankcr.com, kashcr.com (sin respuesta)
- gs.statcounter.com (sin respuesta)
- developers.google.com (sin respuesta: documentación de la API de Gmail y de permisos)
- developer.apple.com/forums (pide verificación de navegador; WebFetch sacó solo la pregunta)
- github.com (403 con curl; raw.githubusercontent.com sí; WebFetch sí leyó los PR)
- itunes.apple.com (búsqueda de apps, no devolvió JSON)
- crhoy.com, observador.cr, ameliarueda.com, monumental.co.cr, semanariouniversidad.com, monedly.com, elmundo.cr (sin respuesta)
- support.apple.com, support.google.com, facebook.com (no los intenté rodear)

## Lo que no sé

- El texto exacto de **cualquier SMS** de banco tico, de compra o de SINPE.
- Si BAC, BN y Promerica mandan **push por compra** en la app, y qué dice ese push en la pantalla bloqueada.
- Si de verdad llegan SMS **y** correo por cada SINPE como pide el art. 100 e), o solo correo (Popular, BCR).
- Qué cobra cada banco por el SMS (art. 97) y si eso hace que la gente lo apague.
- El formato de exportación de las apps de BCR, BN y Popular.
- Si el remitente de Popular es `infopersonal@bancopopular.fi.cr` (solo lo vi en pruebas de un tercero).
- Si la fecha de BAC sale con meses en inglés (`Nov`, `Sep`) siempre, o en español (`Ago`) a veces.
- Si el disparador «Correo» de Atajos puede correr sin preguntar en iOS 26–27. No comprobado en iPhone.
- Si la cuota 69/31 de StatCounter refleja personas; puede haber más iPhone entre quienes navegan mucho.

## Cómo llegué aquí

- **Supuestos:** que los repositorios de terceros reflejan correos reales (uno trae los correos mismos; los otros solo expresiones regulares que dicen venir de correos reales). Que lo que dice un banco en su página es lo que hace, aunque Popular y BCR muestran que la ley y la práctica difieren. Que las fichas de las tiendas, escritas por los bancos, son fiables para fechas de versiones.
- **Qué pesé más:** los dos reglamentos del BCCR (primarios, recientes) y la muestra de 41 correos de BAC, porque coinciden entre sí: el correo sigue el orden del art. 18 y lo cita. Después, las páginas del Popular. Lo de los buscadores lo usé solo para llenar huecos y lo marqué.
- **Dudas:** casi todo lo de SMS y push es [R] o [NV]. Los formatos de BN, BCR y Promerica salen de una sola fuente cada uno y pueden estar viejos. Las cifras de CASA vienen de blogs interesados. Lo de los complementos de Gmail que leen solo el correo abierto es inferencia mía.
- **Sesgos:** me atrajo la muestra de BAC porque es la única completa; eso puede hacerme creer que todos los bancos escriben igual. La ley empuja hacia el mismo orden, pero no hacia las mismas etiquetas ni el mismo formato de monto. También tengo sesgo a favor de «Pegar» porque fue la conclusión de A2 y del informe 1; traté de compensarlo revisando de nuevo si había un camino sin servidor (encontré la API de Gmail desde el navegador, que es real pero cara y riesgosa).
- **Imágenes:** no hice ninguna. Las capturas de las tiendas no traen avisos de bancos, y no quise inventar uno.
