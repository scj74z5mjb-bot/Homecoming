# Escéptico · A4 Bancos ticos

6 oct 2026. Reviso `A4-bancos-ticos.md` (no lo cambio). Marcas: [V] fuente primaria leída por mí · [R] solo resumen del buscador o de WebFetch · [I] inferencia mía · [NV] no verificado.

**No comprobado en iPhone:** nada. Lo de Atajos sale de resúmenes.

Método: bajé yo las fuentes que responden (los dos reglamentos del BCCR, los tres repositorios de GitHub en crudo, las páginas del Popular, 13 fichas de App Store, 2 de Google Play, la prensa citada, Chrome y Microsoft). Leí el historial de versiones de las fichas en el HTML, no en el texto aplanado. Conté a mano los 41 correos de BAC con un script. Comparé con `2026-09-28/` y con A2 y A3.

---

## Veredicto corto

1. **Lo legal está bien.** Los dos reglamentos dicen lo que el informe cita, artículo por artículo. Edición 24 (12 dic 2025) y edición 6 (18 dic 2025) confirmadas. [V]
2. **Las versiones de las fichas están corridas en uno.** En App Store, cada nota va *antes* de su número de versión. El informe le pegó la nota a la versión de abajo. BN, BCR y Popular quedan con versión o fecha equivocadas. [V]
3. **Tres «solo» son inferencias vendidas como [V].** Popular «solo correo» en SINPE, BCR «solo promocionales» en push, y Popular «ingresos» (es *iniciar sesión*). De ahí sale la frase «la ley y lo que hacen los bancos no calzan», que no está demostrada.
4. **El costo de leer el correo está inflado.** La auditoría anual de Google (CASA) es, según Google, para apps que tocan los datos desde un servidor propio [R]. Microsoft no pide auditoría [V]. Y desde iOS 17 el disparador «Correo» puede correr sin preguntar [R]. La conclusión («Pegar») igual se sostiene, por la entrega a la PWA (A2), no por el costo.
5. **«El monto viene al final» es falso** como regla de lectura: en 38 de 38 correos de compra de BAC el último número no es el monto (es el teléfono del banco o el año). Buscar después de «Monto» sí funciona. [V, conteo propio]
6. **La muestra de BAC no es «41 correos de compra»:** son 38 compras más 3 de otro remitente (`alerta@baccredomatic.com`), con otro formato de monto (`99,999.99 CRC`). `DEVOLUCION` no está en esa muestra. [V]

---

## Tabla

Orden: lo que decide algo para Wilmer primero.

| Afirmación del informe | Veredicto | Evidencia |
|---|---|---|
| §0.6 y §8: leer el correo con la API de Gmail «exige… una auditoría que se paga cada año» (CASA, US$540–1.800) | **Refutada en parte** | Resúmenes de la página de Google «Restricted scope verification»: la evaluación anual es para apps que acceden a datos restringidos «desde o a través de» un servidor propio; las apps locales que no los mandan a un servidor pueden quedar exentas [R; developers.google.com bloqueado]. Una PWA que llama a Gmail desde el teléfono quizá no la necesite [I]. La verificación de Google y el permiso de «todo el buzón» sí quedan. El costo: otros resúmenes dan US$15.000–75.000 (GMass, 2022, antes de CASA) [R]. En §0.6 va sin ninguna marca. |
| §8 y veredicto 2: Microsoft = «mismo problema: … revisión de Microsoft»; «API de Gmail/Microsoft con… auditoría anual» | **Refutada** | Microsoft Learn: `Mail.Read` delegado «is available for consent in personal Microsoft accounts», sin consentimiento de administrador [V]. La verificación de editor pide cuenta de socio de Microsoft y pesa en cuentas de trabajo; no hay auditoría anual [V learn.microsoft.com]. |
| §8 Atajos: «Por defecto pregunta antes de correr [R]; si se puede “Ejecutar de inmediato” con correo en iOS 26–27: [NV]» | **No pude verificar, pero hay indicio en contra** | Varios resúmenes (foros de Apple, Automators, Matthew Cassinelli) dicen que desde **iOS 17** las automatizaciones de Correo y Mensaje se pueden poner en «Ejecutar de inmediato», con un aviso obligatorio [R; los tres sitios bloqueados]. El informe pudo dar eso como [R] en vez de [NV]. No comprobado en iPhone. |
| §0.6 «Corrección: Atajos sí tiene un disparador “Correo”» y §1 «“En iPhone, Atajos no lee correos” → Falso» | **Refutada como corrección** | No encontré esa frase en `2026-09-28/` ni en A2 (grep de «Atajo» con «correo»). El 28 sep dijo que **una PWA** no puede leer SMS ni notificaciones, no que Atajos no lea correo. Se corrige algo que nadie dijo. El disparador en sí: [R]. |
| §0.3 «Banco Popular dice que avisa **solo por correo** [V]» (SINPE) | **Refutada como [V]** | La página dice que se avisa «al correo electrónico registrado» [V, `bancopopular.fi.cr/banca-movil-bpdc/sinpe-movil/`, actualizada 5 ago 2026]. No dice «solo». La misma página dice que al afiliarse el aviso llega «tanto por la aplicación como a su correo» [V]. Que no haya SMS ni push por cada SINPE: [I]. |
| §0.3 «La ley y lo que hacen los bancos no calzan» | **No demostrada** | Se apoya en el «solo» del Popular (inferencia) y en una foto de Facebook del BCR sin fecha [R]; el número de esa foto sugiere que es de hace años [I]. Además el art. 39 del mismo reglamento permite correo gratis u «otro canal previamente acordado» [V]: hay tensión dentro del reglamento, no prueba de incumplimiento. Y es reglamento del BCCR, no ley. |
| §3 Popular: «“notificaciones instantáneas” desde oct 2023, para **ingresos** y pines» | **Refutada** | Ficha: 7.10.27 (7 set 2023): «podrá recibir notificaciones instantáneas en su dispositivo». 7.11.51 (30 oct 2024) y 7.11.54 (5 nov 2024): «alertas cada vez que **ingrese a Banca Móvil**… para pedir los pines» [V]. Es aviso de **inicio de sesión**, no de plata que entra. La 7.10.36 (17 oct 2023) habla de seguridad [V]. |
| §3 BN: «La versión 98.2 de BN Móvil (10 sep 2026) dice “mejoras… en las notificaciones de transacciones”» | **Refutada (versión y fecha)** | Es la **98.1, 18 ago 2026** [V ficha]. La 98.2 (10 sep) habla de «actualización de datos de los clientes» [V]. En el HTML cada nota va antes de su `<span>` de versión y su `<time>`. |
| §3 BCR: «Push… solo “promocionales e informativas” (versión 2.34.1, 23 may 2025)» | **Refutada (versión, fecha y «solo»)** | Es la **2.34.0, 9 may 2025** [V ficha]; la 2.34.1 dice «Corrección de incidencias» [V]. La nota anuncia push promocionales; no dice que no haya push por transacción. «Solo» es [I]. |
| §3 y §5 Popular Apple Pay: «desde el 17 jun 2025 (versión 7.13.74)»; tabla «jun 2025» | **Confirmada la fecha; matices** | La nota sale en 7.13.63 y 7.13.74, las dos del 17 jun 2025 [V]. Es «afiliar desde la app con un clic»; el arranque de Apple Pay del Popular está entre dic 2024 (no estaba en la lista [V El Financiero]) y jun 2025 [I]. |
| §0.1 / §4 «El correo real de BAC sigue ese orden al pie de la letra» | **Confirmada con matiz** | Orden comercio → ciudad y país → fecha y hora → tarjeta → autorización → referencia → monto [V JSON]. Pero mete «Tipo de Transacción» antes de «Monto», junta ciudad y país en un campo, y a veces el campo ciudad trae un número de 8 cifras [V]. La muestra (17–30 nov 2025) es **anterior** a la edición 6 (18 dic 2025): cita los art. 18 y 19 de la edición de entonces [V fechas; I que el texto fuera igual]. |
| §0.1 «Eso hace posible una sola lectura para todos los bancos» | **Inferencia sin marca** | El art. 18 es solo para tarjetas; para SINPE el art. 38 no fija orden [V]. Los formatos vistos difieren (BN «TOTAL:», Promerica «CRC:», BCR en tabla sin etiqueta conocida, BAC pago con la moneda detrás) [V código]. |
| §2 «[I]: el monto viene **al final**» | **Refutada** | El propio art. 18 pone **después** del monto «número de teléfono y correo electrónico» del banco [V]. En los 38 correos de compra de BAC el último número nunca es el monto, y el primero tampoco [V, script propio sobre `bac_email_analysis_nov2025.json`]. La regla buena es la otra que da el informe: el número después de «Monto», «TOTAL» o «monto de». |
| §1, §3, §4: «Verificado con 41 correos reales» de compra; remitente `notificacion@notificacionesbaccr.com` | **Confirmada con corrección** | El archivo está en `data/test_fixtures/` del repo [V]. Son 41: **38 compras** (ese remitente) + 2 retiros sin tarjeta + 1 pago de tarjeta, estos 3 desde `alerta@baccredomatic.com` [V]. Tarjetas: 19 VISA y 19 AMEX [V]. |
| §4 «Otros tipos de BAC: `DEVOLUCION`, «Comprobante de Pago de Tarjeta», «Retiro sin tarjeta» [V]» | **Refutada en parte** | En la muestra no hay `DEVOLUCION`; sí hay `QUASI_CASH` (5 de 38 compras), que el informe no menciona [V]. `DEVOLUCION` sale del resumen de WebFetch del PR #301 de `Machillo/J.A.R.V.I.S` [R]. El pago y los retiros escriben el monto con la moneda **detrás** (`999,999.99 CRC`): falta en la lista de formatos [V]. |
| §4 «Hay casos `USD .00` y `CRC .00`»; «Referencia» y «Ciudad» vacías | **Confirmada** | 2 `USD .00` y 1 `CRC .00` [V]. Referencia vacía en 17 [V]. |
| §4 «Ninguno trae datos de nadie: cambié comercio, nombres, **montos** y números» | **Refutada (menor)** | El ejemplo de BAC deja el monto y la hora reales del primer correo publicado [V comparando con el JSON]. No hay nombre ni comercio; el daño es nulo, pero la frase no es cierta. |
| §3 BAC: remitentes 2026 y `sinpe@notificacionesbaccr.com` «[V leído con WebFetch]»; referencia SINPE de 25 dígitos «[V vía WebFetch]»; PDF «[V vía WebFetch]» | **Mal marcadas: son [R]** | WebFetch resume con un modelo; no es lectura de la fuente. Repetí la consulta del PR #301 y el resumen coincide (remitentes, 25 dígitos, `DEVOLUCION`) [R]. El diff crudo está bloqueado. |
| §10 BN «Compra: canal … S «BNCR» [V]» | **Refutada como [V] de compra** | Delfino (8 nov 2022) dice que los SMS del BN salen como «BNCR» [V]. No dice que el BN avise compras por SMS. Eso sigue [R]. |
| §1 «“4,5 millones…” → … cerca del 80 % … [V La Nación]» y §6 | **Confirmada la cita; falta la advertencia del 28 sep** | La Nación (1 dic 2025) dice «cerca del 80% de la población mayor de 15 años» y 4,23 millones de suscripciones; promedio 41,2 años; 51,4 % mujeres [V]. Pero `2026-09-28/verificacion/4-tico.md` fila 13 lo dejó como «base dudosa» y pidió no ponerlo en pantalla. A4 lo presenta como «el dato que faltaba» sin esa nota. |
| §6 «~747 millones de transacciones y ₡12,6 billones» en 2025 | **Confirmada** | Teletica, 26 ago 2026 [V]. El informe 4 del 28 sep dice 745,5 millones (La Nación, 19 ago 2026). No se contradicen, pero A4 no lo concilia. |
| Art. 38, 39, 93, 97 y 100 e) del Reglamento del Sistema de Pagos | **Confirmada** | Texto literal en el PDF, ed. 24, Gaceta 234 del 12 dic 2025 [V]. Art. 93 dice «inactivación», no «desafiliación» (detalle). |
| Art. 18 y 19 del Reglamento de Tarjetas; billeteras avisadas por SMS **y** correo | **Confirmada** | Texto literal, ed. 6, Alcance 163 a La Gaceta 238, 18 dic 2025 [V]. Lo de billeteras es el art. 13 [V]. Ningún transitorio aplaza el art. 18 [V]. |
| Popular compras: «siempre por correo… crédito también SMS… no supere los 5 minutos» | **Confirmada; falta la fecha** | Texto literal [V]. La página es del **15 may 2025**, antes de la edición 6 que pide menos de un minuto [V `dateModified`]. |
| Formatos de BN (Aurum), BCR y Promerica (gcerdas16) | **Confirmada como código** | Mismos archivos, byte por byte [V]. Matices: la fecha de BCR `DD/MM/AAAA` es [I] (la expresión acepta cualquier orden); el orden «TOTAL antes de fecha» del bloque BN es invento de presentación [I]; Aurum convierte los colones de BAC como si fueran `3.525,00`: o BAC cambió el formato en 2026 o Aurum tiene un error [I]. |
| Popular: «De Popular, solo pruebas con texto inventado» | **Confirmada** | El `popular_parser.py` del mismo repo adivina etiquetas genéricas («Comercio», «Establecimiento», «Lugar») [V]. |
| Coopeservidores: resolución 2024, «las tarjetas de CS ya no están vigentes» | **Confirmada** | PDF del Popular, ago 2024, mismo archivo [V]. |
| DAVIbank «dic 2025 [R]»; «se va a unir a Davivienda» (sin marca) | **Confirmada la fecha; lo otro sin fuente** | Ficha: 3.0.0, 3 dic 2025, «Ahora somos DAVIbank» [V]: podía ir [V]. La descripción habla de «integración de las operaciones de… Scotiabank», no de unirse a Davivienda [V]. Eso queda [NV]. |
| Apple Pay 2 nov 2021 (BAC, BCR, Promerica, Scotiabank); Google Wallet 28 feb 2023 (BAC, BCR, Promerica) | **Confirmada** | Delfino nov 2021 y La Nación 28 feb 2023 [V]. Respuesta de BAC en su ficha del 02/11/2021 [V]. |
| Lista de El Financiero (7 dic 2024) y BN Google Wallet 25 nov 2024 | **Confirmada** | [V]. Falta Impesa y Pay Tech Solutions en Apple Pay (detalle). |
| BN Apple Pay 10 nov 2023, Mastercard; «contenido comercial» | **Confirmada** | Teletica [V], marcado «Contenido comercial». |
| BN Pay «dejó de funcionar el 1 ene 2026» | **Confirmada como anuncio** | El Financiero, 26 dic 2025: «dejará de funcionar a partir del 1.º de enero del 2026» [V]. Que de verdad se apagó: [I]. |
| Coopealianza Google Wallet [V ficha]; PDF 2020 | **Confirmada** | Nota de la 4.7.4 (6 jul) y comprobantes PDF en 2.3.0 y 2.4.0 (2020) [V]. No estaba en ninguna lista de dic 2024 [V]: llegó después. |
| Kash «de BAC International Bank [R]» | **Confirmada** | La ficha lo dice: «servicio ofrecido por la sociedad BAC International Bank» [V]. Podía ir [V]. |
| Direct Sockets solo para Isolated Web Apps | **Confirmada** | developer.chrome.com [V]. |
| BAC 10 M+ descargas; reseña de BCR sobre comprobantes de SINPE | **Confirmada** | Google Play [V]. |
| Android 69,34 % · iOS 30,66 % (sep 2026) | **No pude verificar** | Solo resumen [R]; StatCounter bloqueado. El buscador da las mismas cifras. |
| Complemento de Gmail que pide solo el correo abierto [I] | **Confirmada como [R]** | Resúmenes: `gmail.addons.current.message.readonly` es «sensible», no «restringido», y no pide CASA [R]. Pero el informe concluye «Para Homecoming significaría servidor y cuentas»: **no sigue**. Un complemento corre en Apps Script con la cuenta de Google de la persona; no necesita servidor de Homecoming [I]. |
| §8 Android «[V informe 1]» | **Mal marcada** | Un informe propio no es fuente primaria. A3 lo respalda con Chrome [V vía A3] y agrega que en Android abrir una URL sí llega a la PWA (mismo almacenamiento que Chrome) y que MacroDroid/Tasker leen avisos. A4 no lo dice. |
| Reglas del encargo | **Cumple casi todo** | Voseo correcto, sin textos de finerd, sin imágenes propias (las de `imagenes/` son de otros informes; todas pesan menos de 400 KB, la mayor 391.349 B [V `ls -l`]). Falla la promesa de cambiar montos (arriba). |

---

## Lo que faltó

- **Los formatos de BAC cambian seguido.** Tres remitentes en un año (nov 2025, jul 2026, ago 2026) [V/R] y dos formatos de HTML en el código de gcerdas16 («nuevo» y «antiguo») [V]. La única muestra completa es de nov 2025, antes del cambio de remitente. Una lectura fija se va a quebrar; hay que pedir muestras de 2026.
- **`QUASI_CASH`** (5 de 38) y el monto con la moneda detrás (`999,999.99 CRC`) en pagos y retiros de BAC [V].
- **El aviso de iOS 27 y el disparador «Mensaje»** (A2) no entran en la tabla banco por banco. Para decidir qué canal sirve hay que cruzar: banco que avisa por push → disparador «Notificación» (iOS 27); por SMS → «Mensaje»; por correo → «Correo».
- **«Ejecutar de inmediato» desde iOS 17** para Correo y Mensaje [R].
- **Un complemento de Gmail sin servidor de Homecoming**, con permiso «sensible» [R]. En Android podría abrir la PWA con el dato (A3); en iPhone choca con Safari (A2). Ni se menciona como opción.
- **Bancos que no aparecen:** Credix (está en el código de gcerdas16, moneda «DOLARES/COLONES» y coma decimal [V]), LAFISE, Wink, Banco General, Mucap, Grupo Mutual. El informe 6 del 28 sep ya nombraba varios por Zaldo.
- **Fecha de cada página del banco:** Popular tarjetas es de may 2025; Popular SINPE de ago 2026 [V]. Sin fecha no se sabe si «5 minutos» sigue.
- **Probar la regla de lectura contra las muestras.** Lo hice con BAC: «último número» falla 38 de 38; «primer número» falla 38 de 38; «después de “Monto:”» acierta en los 38 [V]. Con BCR (tabla sin etiqueta conocida) no se puede probar [I].
- **El formato de fecha de Promerica** (día, mes en letras, año, barra, hora) está en el código y no en el informe [V].
- **Las X de la plantilla de §9 vuelven la prueba fácil.** Cambiar dígitos por X borra justo los números que confundieron a la expresión regular del 28 sep (referencia, fecha, autorización). Así la prueba no puede fallar como en la vida real (regla 12).

---

## Correcciones concretas

Texto exacto del informe → texto propuesto.

1. §0, punto 1. Cambiar «El correo real de BAC sigue ese orden al pie de la letra y cita el artículo. [V muestra en GitHub] Eso hace posible **una sola lectura para todos los bancos**, con etiquetas distintas.» por «El correo real de BAC (nov 2025, antes de esta edición) sigue ese orden, con «Tipo de Transacción» antes de «Monto», y cita los art. 18 y 19 [V muestra en GitHub]. Eso ayuda a leer compras con tarjeta con una regla común: el número después de «Monto» o «TOTAL» [I]. No vale para SINPE: el art. 38 no fija orden.»
2. §0, punto 2. Cambiar «En la práctica, **el correo es el canal que más se repite**: BAC, BCR, BN, Popular y Promerica mandan correo por compra. [V Popular; V código de terceros para los otros]» por «Lo que más se ve en público es el correo: hay código de terceros que lee correos de compra de BAC, BCR, BN y Promerica [V código], y el Popular lo dice en su página [V]. Si es el canal que más usa la gente: [NV]. El código público lee correo porque es lo único que un servidor puede leer [I].»
3. §0, punto 3. Cambiar «Pero Banco Popular dice que avisa **solo por correo** [V], y BCR anunció que los SINPE que llegan de otros bancos se avisan **solo por correo** [R]. La ley y lo que hacen los bancos no calzan.» por «El Popular dice que avisa al correo [V] y no menciona SMS [I]. El BCR publicó en Facebook, sin fecha visible, que los SINPE que llegan de otros bancos se avisan «únicamente por correo electrónico» [R]. Si eso choca con el reglamento: [NV]; el art. 39 permite correo u otro canal acordado.»
4. §0, punto 6. Cambiar «Se puede sin servidor propio solo con la API de Gmail o de Microsoft desde el navegador, y eso exige permiso de «leer todo tu correo», revisión de Google y una auditoría que se paga cada año. Corrección: **Atajos sí tiene un disparador «Correo»** que entrega asunto y contenido [R], pero el problema de entregarle el dato a la PWA es el mismo de A2.» por «Sin servidor propio, solo con la API de Gmail o de Microsoft desde el navegador [I]. Gmail pide permiso de «leer todo tu correo» y la revisión de Google; la auditoría anual es para apps que pasan los datos por un servidor propio, así que quizá no aplique [R]. Microsoft no pide auditoría [V]. Atajos tiene un disparador «Correo» con asunto y contenido, y desde iOS 17 puede correr sin preguntar [R, no comprobado en iPhone]; el problema de entregarle el dato a la PWA es el mismo de A2.»
5. §1, fila «En iPhone, Atajos no lee correos». Borrar la fila, o cambiar la primera columna por «(nota nueva; nadie lo había dicho)» y «**Falso.**» por «Existe:».
6. §2, último párrafo. Cambiar «el monto viene **al final**, después de la palabra «Monto» o de la moneda.» por «el monto viene **después de la palabra «Monto»** (o «TOTAL», «monto de»), pero **no al final**: el art. 18 pone después el teléfono y el correo del banco, y en los 38 correos de compra de BAC el último número nunca es el monto.»
7. §3 BAC. Cambiar «[V 41 correos reales, nov 2025]» por «[V 38 correos de compra de una muestra de 41, nov 2025]» y «[V leído con WebFetch]» por «[R, resumen de WebFetch del PR #301]». Agregar: «Pagos de tarjeta y retiros sin tarjeta salen de `alerta@baccredomatic.com` [V].»
8. §3 BAC, SINPE. Cambiar «hasta abril 2026 [V vía WebFetch]» por «hasta abril 2026 [R, WebFetch]». En exportar, cambiar «[V vía WebFetch]» por «[R, WebFetch]».
9. §3 BCR. Cambiar «**Push de la app:** solo «promocionales e informativas» (versión 2.34.1, 23 may 2025) [V ficha].» por «**Push de la app:** la versión 2.34.0 (9 may 2025) agregó «Notificaciones push promocionales e informativas» [V ficha]. Push por transacción: [NV].»
10. §3 BN. Cambiar «La versión 98.2 de BN Móvil (10 sep 2026) dice «mejoras… en las notificaciones de transacciones» [V ficha]» por «La versión 98.1 de BN Móvil (18 ago 2026) dice «Mejoras en la autenticación y en las notificaciones de transacciones» [V ficha]».
11. §3 BN. Cambiar «BN Pay (su billetera propia en Android) dejó de funcionar el 1 ene 2026» por «el BN anunció que BN Pay (su billetera propia en Android) dejaba de funcionar el 1 ene 2026».
12. §3 Popular, compra. Agregar después de la cita: «(página del 15 may 2025, antes de la edición 6) [V]».
13. §3 Popular, SINPE. Cambiar «Solo correo, aunque el art. 100 e) pide SMS también.» por «La página solo habla de correo (5 ago 2026) [V]; que no haya SMS ni push es [I]. Al afiliarse, el aviso llega «tanto por la aplicación como a su correo» [V].»
14. §3 Popular, push. Cambiar «**Push de la app:** «notificaciones instantáneas» desde oct 2023, para ingresos y pines [V ficha]. Por compra: [NV].» por «**Push de la app:** «notificaciones instantáneas» desde la 7.10.27 (7 set 2023); en oct–nov 2024 agregaron alertas «cada vez que ingrese a Banca Móvil» (inicio de sesión) y para pedir pines [V ficha]. Por compra o por SINPE: [NV].»
15. §3 Popular, Apple Pay. Cambiar «(versión 7.13.74)» por «(versiones 7.13.63 y 7.13.74, mismo día)».
16. §4. Cambiar «Ninguno trae datos de nadie: cambié comercio, nombres, montos y números por marcadores» por «Ninguno trae nombres ni comercios: los cambié por marcadores, igual que tarjeta y autorización; en el ejemplo de BAC el monto y la hora son los del correo publicado».
17. §4. Cambiar «Otros tipos de BAC: `DEVOLUCION`, «Comprobante de Pago de Tarjeta», «Retiro sin tarjeta» [V].» por «Otros tipos en la muestra: `QUASI_CASH` (5 de 38 compras), «Comprobante de Pago de Tarjeta» y «Retiro sin tarjeta», estos dos con la moneda detrás (`99,999.99 CRC`) [V]. `DEVOLUCION`: resumen del PR #301 [R].» Agregar `99,999.99 CRC` a la lista de formatos de monto.
18. §4. Cambiar «La referencia de SINPE tiene 25 dígitos y es la misma en los dos bancos [V vía WebFetch].» por «… [R, WebFetch].»
19. §5. Cambiar «| Popular | jun 2025 [V ficha] |» por «| Popular | entre dic 2024 y jun 2025; desde la app, 17 jun 2025 [V ficha] |».
20. §1, última fila. Cambiar «Scotiabank pasó a ser DAVIbank y se va a unir a Davivienda.» por «Scotiabank pasó a ser DAVIbank el 3 dic 2025 [V ficha]; que se una a Davivienda: [NV].»
21. §6. Después de «[V La Nación, investigación del BCCR]» agregar: «Ojo: la verificación del 28 sep dejó la base de ese 80 % como dudosa (suscripciones son teléfonos, no personas); no usarlo en pantalla. El informe 4 del 28 sep da 745,5 millones para 2025.»
22. §8 Gmail. Cambiar «para salir de prueba exige verificación de Google y una **auditoría de seguridad CASA que se repite cada año** (US$540–1.800 según un resumen) [R].» por «para salir de prueba exige verificación de Google; la **auditoría CASA anual** es para apps que tocan esos datos desde un servidor propio [R], así que una PWA sin servidor quizá no la necesite [I]. Costos según resúmenes: de US$540–1.800 hasta US$15.000–75.000 [R].»
23. §8 Microsoft. Cambiar «mismo problema: leer todo el correo y revisión de Microsoft [I].» por «el permiso da todo el correo; no pide administrador ni auditoría anual [V learn.microsoft.com].»
24. §8 complemento. Cambiar «Para Homecoming significaría servidor y cuentas.» por «Un complemento propio no necesita servidor de Homecoming: corre en Apps Script con la cuenta de Google de la persona, y el permiso del correo abierto es «sensible», sin CASA [R]. Los datos pasan por Google, y en iPhone la entrega a la PWA choca con lo de A2 [I].»
25. §8 Atajos. Cambiar «Por defecto pregunta antes de correr [R]; si se puede «Ejecutar de inmediato» con correo en iOS 26–27: [NV].» por «Desde iOS 17 se puede poner en «Ejecutar de inmediato», con un aviso que no se apaga [R]. Si sigue igual en iOS 26–27: [NV].»
26. §8 Android. Cambiar «[V informe 1]» por «[V Chrome, vía A3]. En Android, abrir una URL sí llega a la PWA, y MacroDroid o Tasker leen avisos (A3).»
27. §9, plantilla. Cambiar «nombres → XXXX; últimos 4 dígitos → XXXX; autorización y referencia → la misma cantidad de X.» por «nombres → XXXX; en tarjeta, autorización y referencia cambiá cada número por otro número (no por X), así la app sigue viendo números que confunden.»
28. §10, fila BN. Cambiar «C [V]; S «BNCR» [V]; P ?» por «C [V código]; S para compras [R] (sus SMS salen como «BNCR» [V]); P ?».

---

## Fuentes evaluadas

1. **BCCR, Reglamento del Sistema de Pagos**, PDF ed. 24 (Gaceta 234, 12 dic 2025). Regulador; sin interés comercial. Primaria. **Abierta y leída** (art. 38, 39, 92–100).
2. **BCCR, Reglamento del Sistema de Tarjetas de Pago**, PDF ed. 6 (Alcance 163, Gaceta 238, 18 dic 2025). Regulador. Primaria. **Abierta y leída** (art. 13, 17–19, transitorio I).
3. **GitHub `sebascrugu/finanzas-email-tracker`**: `data/test_fixtures/bac_email_analysis_nov2025.json`, `src/finanzas_tracker/parsers/bac_parser.py`, `popular_parser.py`, README. Proyecto personal; el autor publicó sus propios correos. Muestra real de una sola persona. **Abiertos en crudo** (raw.githubusercontent), idénticos byte a byte a los del informe.
4. **GitHub `Leiner117/Aurum`**, rama `master`, `gmail-addon/Parser.gs`. Proyecto personal; formatos en comentarios. **Abierto en crudo.**
5. **GitHub `gcerdas16/expense-tracking-dashboard-`**, `src/lib/email-processor.ts`. Proyecto personal; formatos dentro de expresiones regulares. **Abierto en crudo.**
6. **GitHub PR #301 de `Machillo/J.A.R.V.I.S` y PR #738 de `memogrg/Compound-Ascend`.** Proyectos personales. **Solo resumen de WebFetch** (pasa por un modelo). El #738 muestra un asunto de BAC de sep 2026 con el mismo formato.
7. **Banco Popular**: notificaciones de tarjetas (15 may 2025), SINPE móvil (5 ago 2026), servicios SINPE, billetera en Apple (20 jun 2025), billetera TD Visa (5 ago 2025), PDF de Coopeservidores (ago 2024). El banco sobre sí mismo: describe lo que promete. Primarias. **Abiertas**; fechas sacadas del `dateModified` de cada página.
8. **App Store Costa Rica**: Banca Móvil BPDC, BCR Móvil, BN Móvil, BN SINPE Móvil, Banca Móvil BAC, Davivienda, Promerica Móvil, DAVIbank, Coopealianza Virtual, Coopealianza SINPE, Kash. Notas escritas por cada banco (marketing). Primarias para fechas y versiones. **Abiertas**; historial leído en el HTML.
9. **Google Play**: BAC y BCR. Igual. **Abiertas.**
10. **La Nación** (28 feb 2023; 1 dic 2025). Prensa; la segunda cita una investigación del BCCR. **Abiertas.**
11. **El Financiero** (7 dic 2024; 26 dic 2025). Prensa económica, marcadas de pago pero el texto venía en la página. **Abiertas.**
12. **Teletica** (10 nov 2023, contenido pagado; 26 ago 2026). **Abiertas.**
13. **Delfino** (nov 2021; 8 nov 2022; 16 jun 2025). Prensa. **Abiertas.** La de 2025 no habla de avisos por correo.
14. **developer.chrome.com, Direct Sockets.** Google, interés en su plataforma. Primaria. **Abierta.**
15. **learn.microsoft.com**: referencia de permisos de Graph y verificación de editor. Microsoft. Primarias. **Abiertas.**
16. **Buscador sobre Atajos** (foros de Apple, Automators, Matthew Cassinelli, iDownloadBlog). Usuarios y blogs; Cassinelli trabajó en Atajos. **Solo resumen.**
17. **Buscador sobre permisos de Google y CASA** (resúmenes de la página de Google, GMass, Unipile, Bright Softwares, Nylas). Varios venden integraciones: interesados. **Solo resumen.**
18. **Buscador sobre StatCounter y la foto de Facebook del BCR.** **Solo resumen.**
19. **Informes propios**: `2026-09-28/1-captura-y-ocr.md`, `4-contexto-tico.md`, `verificacion/1-captura.md`, `verificacion/4-tico.md`; A2 y A3 de hoy. Contexto, no fuente primaria.

## Hosts bloqueados

- developers.google.com y support.google.com (403): permisos de Gmail y CASA.
- talk.automators.fm y matthewcassinelli.com (403): «Ejecutar de inmediato».
- developer.nylas.com (403).
- gs.statcounter.com (403).
- patch-diff.githubusercontent.com (403): diffs de los PR.
- api.github.com: «acceso al repositorio no habilitado». github.com con curl: 403 (WebFetch sí entra).
- support.apple.com y facebook.com: no los intenté (el encargo ya los daba por bloqueados).

## Lo que no sé

- Si BAC sigue escribiendo `CRC 22,000.00` en 2026 o cambió a `22.000,00` (Aurum lo sugiere; puede ser un error de Aurum).
- Si el Popular manda SMS o push por cada SINPE.
- La fecha de la foto de Facebook del BCR.
- Si la auditoría CASA aplica a una PWA que llama a Gmail sin servidor: la página de Google no abrió.
- Si «Ejecutar de inmediato» con Correo funciona igual en iOS 26 y 27. No comprobado en iPhone.
- Si la edición anterior del reglamento de tarjetas tenía el mismo art. 18.

## Cómo llegué aquí

- **Supuestos:** que en App Store cada nota va antes de su número de versión. Lo comprobé en el HTML (cada `<li>` trae nota, versión y `<time>`) y con un caso conocido: «Ahora somos DAVIbank» cae en la 3.0.0 del 3 dic 2025, que calza con el cambio de nombre. Que el JSON de BAC es real: es el mismo archivo que bajó el autor, en la carpeta de pruebas del repo.
- **Qué pesé más:** lo que pude abrir yo. Los reglamentos salen limpios; donde más fallas hay es en lo que deciden las fichas y en los «solo».
- **Dudas:** lo de CASA, Microsoft-en-la-práctica y Atajos depende de resúmenes. Puedo estar leyendo de más el «desde o a través de un servidor» de Google.
- **Sesgos:** como escéptico, busco fallas y puedo inflar errores chicos. Los de versión no cambian la conclusión «Pegar». Usé WebFetch para los PR, la misma herramienta del autor: mi «coincide» no es independiente.
- **Skills:** ninguno aplicaba (es un informe en Markdown dentro del repo, no página, gráfico ni documento compartido).
