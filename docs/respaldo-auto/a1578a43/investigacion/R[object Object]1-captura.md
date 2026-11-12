# Frente 1 · Captura de gastos: OCR y alternativas

Informe para Homecoming (PWA de finanzas personales, Costa Rica). Fecha: 2026-09-28. Autor: subagente de investigación.

Restricciones que respeta cada recomendación: todo vive en el teléfono (localStorage, sin servidor ni cuentas); un solo `index.html` sin frameworks que funciona sin internet; iOS Safari instalada como PWA es el caso principal; público sin educación financiera (una pregunta por pantalla, palabras de la calle); toda mecánica se explica en pantalla con una frase; español de Costa Rica con voseo; la simpleza es el secreto del producto.

Cómo leer los niveles de confianza:
- **[verificado]**: abrí la fuente primaria o lo medí yo (por ejemplo, descargué el paquete y pesé los archivos).
- **[plausible]**: solo vi el resumen del buscador de una fuente primaria o secundaria; el dato es coherente con otras fuentes, pero no lo leí completo.
- **[no encontrado]**: lo busqué y no apareció, o la fuente estaba bloqueada y no hay ruta alterna.

Aviso honesto sobre las fuentes: el proxy de red bloqueó muchos dominios primarios (Apple, MDN, Chrome Developers, chromestatus, caniuse, web.dev, webkit.org, Hacienda, BAC, AWS, Azure, Veryfi, Mindee, Taggun, Hugging Face, arXiv, Wikipedia, ACM). Donde pude, busqué rutas alternas: los datos de compatibilidad salieron del repositorio `mdn/browser-compat-data` en GitHub (raw), los tamaños de bibliotecas los medí con `npm pack`, y varias cifras quedaron con el resumen del buscador. Cada fuente dice si la abrí o no (sección 8).

---

## 1. Resumen en 10 líneas

1. Hoy la app **no registra gastos** y lo dice con honestidad («la app no ve lo que gastás»). Un registro de gastos es una pregunta nueva, no una mejora de las cuatro pantallas. Si entra, cambia el producto. Eso hay que decidirlo antes que la técnica.
2. **OCR en el navegador no es realista para esta app**: Tesseract.js suma unos 4 MB comprimidos solo para español rápido (más que todo `index.html`, 3,1 MB), tarda de varios segundos a decenas en un teléfono, y en recibos térmicos los motores abiertos aciertan alrededor de la mitad de los campos. PaddleOCR en ONNX pesa unos 29 MB; TrOCR es solo inglés y cientos de MB.
3. **La API TextDetector del navegador no existe para el público**: en Chrome Android sigue detrás de una bandera y Safari no la tiene (solo BarcodeDetector, y detrás de una preferencia).
4. **El OCR del sistema ya está en el teléfono, gratis y privado**: Live Text (iPhone XR/XS o más nuevo, iOS 15+, con español) y Google Lens en Android. La app solo necesita ser un buen lugar donde pegar. Costo en código: casi cero. Costo en explicación: una frase y probarla con 5 personas.
5. **OCR en la nube** cuesta poco por imagen (US$0,0015 texto plano; US$0,01 recibos estructurados) pero exige un servidor o una llave expuesta en el navegador, y rompe la promesa «tus datos se quedan en tu teléfono». Nunca para Homecoming.
6. **Lo tico que sí sirve**: los mensajes del banco (SMS o correo) de SINPE Móvil y de compras con tarjeta traen monto, nombre y fecha; el BCCR obliga a notificar en menos de un minuto. Pegar ese texto y sacar el monto con una expresión regular es barato, funciona sin internet y en iPhone. Falta lo más importante: no hay muestras públicas del texto exacto por banco; hay que recolectarlas.
7. **La factura electrónica (XML v4.4)** trae total, fecha, emisor y líneas con CABYS, y se lee en el navegador con `DOMParser` en pocas líneas. Pero el consumidor final casi siempre recibe un tiquete impreso, sin XML; solo quien da su cédula o correo recibe el archivo. En iPhone, compartir un archivo con una PWA toma cinco pasos. Alcance real: desconocido; medirlo antes de construir.
8. **Web Share Target** (recibir texto o archivos desde «Compartir») funciona en Chrome Android 76+ y no existe en iOS (posición de WebKit: neutral). En iPhone el sustituto es un Atajo de iOS que abre la app con el texto en la URL: funciona, pero es para gente que sabe de Atajos.
9. **La entrada manual bien hecha** es la base de todo: una pantalla, el monto primero con teclado numérico, 4 a 6 botones de categoría, fecha de hoy sin preguntar. Estimado con el modelo KLM: 6 a 10 segundos. La evidencia sobre registro manual dice que la gente lo abandona cuando cuesta más de lo que devuelve; en Costa Rica solo el 31 % lleva registro (SUGEF), y de esos el 40 % «de cabeza».
10. **Recomendación**: en la beta, nada de captura de gastos (queda fuera de v7 por diseño). Después de la beta, si la investigación con personas lo pide: entrada manual mínima + botón «Pegar» que entiende mensajes del banco + instrucción para usar Live Text/Lens. Más adelante y solo en Android: Share Target de texto. Nunca: OCR en la nube ni un motor de OCR dentro del archivo.

---

## 2. Hallazgos, con fuente y nivel de confianza

### 2a. OCR en el navegador

**Tesseract.js (motor Tesseract compilado a WebAssembly).**

- Tamaños reales, medidos con `npm pack` el 2026-09-28 **[verificado]** (fuentes S1, S2):
  - `tesseract.js@7.0.0`: `dist/tesseract.min.js` 62.961 bytes (63 KB); `dist/worker.min.js` 111.307 bytes (111 KB).
  - `tesseract.js-core@6.1.2`: `tesseract-core-simd-lstm.wasm` 2.871.377 bytes (2,87 MB); `tesseract-core-lstm.wasm` 2.871.085; `tesseract-core-simd.wasm` 3.469.078 (3,47 MB); `tesseract-core.wasm` 3.468.788. Cada variante trae además su cargador `.js` (unos 125 KB) y una versión `.wasm.js` con el binario embebido (3,95 a 4,75 MB). La biblioteca elige sola una de las cuatro variantes según el dispositivo; la documentación dice que `corePath` debe apuntar a una carpeta con las cuatro, no a un archivo (S3).
  - Datos de idioma español: `tessdata_fast/spa.traineddata` 2,19 MB (1,08 MB comprimido `.gz`, que es lo que se descarga); `tessdata_best/spa` 12,9 MB; `tessdata/spa` (estándar) 17,4 MB (S4, S5, S6, S7) **[verificado]** en las páginas de GitHub.
  - **Suma mínima para español rápido**: 63 KB + 111 KB + 125 KB + 2,87 MB + 1,08 MB (gz) ≈ **4,2 MB de descarga**, que se convierten en unos 5,3 MB en disco. Para comparar: todo `index.html` de Homecoming pesa 3,1 MB y la primera apertura ya tarda unos 4,8 s en 4G (CLAUDE.md). Sería más que duplicar el peso.
  - Con el modelo «best» en español, la descarga sube unos 12 MB más. La documentación oficial habla de ~2 MB por idioma en el caso típico y de ~15 MB en el peor caso (S8) **[verificado]**.
- Sin internet: el archivo de idioma se guarda en IndexedDB después de la primera descarga (S9) **[verificado]**; el núcleo `.wasm` y el worker habría que servirlos desde el mismo origen y cachearlos en `sw.js`. Es posible, pero cada archivo nuevo es otra cosa que puede fallar al actualizar (regla 3 del proyecto).
- Tiempo en un teléfono. No encontré una medición reciente en un iPhone moderno **[no encontrado]**. Lo que hay:
  - Un hilo de Hacker News (2021) cita 2 a 20+ segundos por imagen de 640×640 en un iPhone X según el contenido (S10) **[plausible]**: solo resumen, el sitio está bloqueado.
  - Issue #119 (2017): 1,7 a 4,1 s por imagen en un equipo no especificado, y el tiempo crecía con cada imagen (S11) **[verificado]**.
  - Issue #516 (2021): 5,5 s para reconocer 5 a 10 caracteres en un escritorio potente (Ryzen 3800X), porque la preparación del worker pesa más que el reconocimiento (S12) **[verificado]**. La guía de rendimiento recomienda crear el worker una sola vez y precargarlo (S8).
  - Issue #823 (setiembre de 2023): en iPhone X, XR y 12, las versiones 4.1.1 y 4.1.2 fallaban al compilar el WebAssembly en Safari («WebAssembly.Module doesn't parse…») (S13) **[verificado]**. Issue #510: la promesa de `recognize` no resolvía en móvil (S14) **[plausible]**. Es decir: iOS Safari ha sido el lugar donde Tesseract.js se rompe primero.
- Precisión en recibos térmicos. Ninguna fuente con recibos de Costa Rica **[no encontrado]**. Con recibos en inglés (conjunto SROIE, ICDAR 2019):
  - El paper DocOCR-Eval (arXiv 2607.16203, 2026) reporta en SROIE: Tesseract 0,38; EasyOCR 0,35; PaddleOCR 0,51; Google Cloud Vision 0,56 (S15) **[plausible]**: solo resumen; no pude leer la definición exacta de la métrica.
  - Un benchmark de 2026 sobre 361 recibos de SROIE da a EasyOCR una tasa de error por carácter de 0,28 (S16) **[plausible]**.
  - Una guía práctica sobre Tesseract y recibos (S17) y la propia documentación de Tesseract (S18) coinciden en que sin preprocesar (escala de grises, umbral, enderezar, tamaño de letra suficiente) la calidad cae mucho **[plausible]**. Nada de eso es gratis en un archivo único.
  - Lectura honesta: para «sacar el total» de una foto de recibo térmico arrugado, con la luz de una pulpería, un motor abierto acierta el campo poco más de la mitad de las veces. La persona tendría que revisar y corregir casi siempre. Eso es más lento que escribir el número.

**Shape Detection API / TextDetector.**

- La especificación de detección de texto se separó del resto de Shape Detection como documento «informativo», porque la detección de texto no se considera estable entre plataformas ni juegos de caracteres (S19) **[verificado]** en el fuente de la especificación. Dato curioso: la especificación dice que el texto devuelto usa caracteres de ISO-8859-1, que sí cubre las tildes y la ñ.
- Chromium: el ingeniero de Google que abrió la solicitud de posición a WebKit (abril de 2023) escribe que Chromium envió BarcodeDetector al público, pero FaceDetector y **TextDetector siguen detrás de una bandera** (S20) **[verificado]**. La documentación de Chrome dice lo mismo (S21) **[plausible]**, sitio bloqueado.
- Safari/iOS: **no hay TextDetector**. Lo único que existe es BarcodeDetector, en Safari 17, y solo si el usuario activa la preferencia «Shape Detection API» (S22) **[verificado]** en `browser-compat-data`. `TextDetector` ni siquiera tiene entrada en esa base de datos (la ruta devuelve 404) **[verificado]**. WebKit marcó la especificación con «position: support», pero con dudas de duplicación y casos de uso (S20) **[verificado]**; el texto de los comentarios no se cargó.
- Conclusión: no sirve para nadie hoy. Hay que revisarlo en un año.

**Modelos ligeros vía ONNX/WebGPU.**

- PaddleOCR en el navegador (`@gutenye/ocr-browser`, sobre onnxruntime-web). Medido con `npm pack` **[verificado]** (S23, S24):
  - Modelos PP-OCRv4 móviles: detección 4.745.517 bytes (4,7 MB); reconocimiento chino/inglés 10.822.323 (10,8 MB); clasificador de ángulo 578.966 (0,58 MB). Para español haría falta el modelo latino: `latin_PP-OCRv3_mobile_rec`, 9,7 MB según la lista oficial de modelos (S25) **[verificado]**.
  - `onnxruntime-web@1.30.0`: `ort-wasm-simd-threaded.wasm` 14.239.897 bytes (14,2 MB); con WebGPU (`.jsep.wasm`) 28.312.028 (28,3 MB); más el JS (`ort.min.mjs` 368 KB).
  - Suma para español: 14,2 + 4,7 + 9,7 + 0,6 ≈ **29 MB**. Con WebGPU, 43 MB. El propio autor de la biblioteca dice que los modelos v5 «server» (~85 MB cada uno) son demasiado grandes para el navegador y recomienda v4 (S24) **[verificado]**.
  - WebGPU llegó a Safari 26 (iOS 26, setiembre de 2025) y a Chrome Android 121 (S26) **[verificado]**, o sea que en un año o dos la aceleración estará en la mayoría de teléfonos; el peso no cambia.
- TrOCR (Microsoft): variantes de 62 M, 334 M y 558 M de parámetros; los modelos impresos se entrenaron con SROIE en inglés (S27) **[verificado]**. 62 M de parámetros son unos 250 MB en float32 (mi cálculo: 4 bytes por parámetro) y solo inglés. Descartado.
- Conclusión: para un archivo único de 3,1 MB que abre gente en 4G, meter 4 MB (Tesseract) o 29 MB (Paddle) no es una opción. Ni siquiera con carga perezosa: la primera vez que la persona quiera usarlo, esperará minutos.

### 2b. OCR del sistema, sin código

**Live Text (iPhone).**

- Disponible desde iOS 15 en iPhone con chip A12 Bionic o posterior (iPhone XR, XS y todo lo que vino después, 2018 en adelante). Idiomas en iOS 15: inglés, chino, francés, italiano, alemán, portugués y **español**; iOS 16 agregó japonés, coreano y ucraniano (S28, S29, S30) **[plausible]**: los sitios de Apple están bloqueados; tres fuentes secundarias coinciden.
- Cómo se usa: en la Cámara aparece el botón de texto; en Fotos (incluidas capturas de pantalla) se mantiene el dedo sobre el texto, se selecciona y se toca «Copiar». También existe «Escanear texto» desde el propio teclado cuando el cursor está en un campo de texto: la cámara reconoce y escribe directo en el campo. Que esto último funcione dentro de un campo de Safari o de la PWA instalada es **[plausible]**: es una función del teclado del sistema, pero no pude abrir la documentación de Apple. **Probarlo en el iPhone de Wilmer** (2 minutos): tocar el campo de monto, buscar el botón de escanear en el teclado, apuntar a un recibo.
- Qué significa para la app: cero bytes, cero código, los datos no salen del teléfono. La app solo tiene que aceptar lo que se pega (ya lo hace: `num()` limpia ₡, espacios, puntos y comas) y, si se pega un párrafo entero, sacar el monto.

**Google Lens (Android).**

- En Google Fotos, en la app de Lens, en la cámara de muchos teléfonos y en «Rodear para buscar»: «Seleccionar texto» → «Copiar» (S31, S32) **[plausible]**; el sitio de ayuda de Google está bloqueado. Español cubierto.
- Misma conclusión: la app es un destino de pegado.

**¿Qué tan realista es «copiá el total y pegalo»?**

- Ventajas: privado, sin peso, funciona sin internet (Live Text y Lens reconocen en el dispositivo).
- Riesgos reales: (1) mucha gente no sabe que su teléfono hace esto; (2) el gesto (mantener el dedo sobre un número en una foto) no es obvio; (3) hay que salir de la app, ir a Fotos o a la Cámara, volver; (4) en un recibo, «el total» está rodeado de otros números (subtotal, IVA, efectivo, vuelto) y Live Text selecciona por bloques.
- Estimación de tiempo (modelo KLM, ver 2e): 10 a 15 segundos si la persona ya sabe el gesto; la primera vez, minutos. Escribir «3500» toma 2 segundos. **El OCR del sistema no le gana a escribir el total**; le gana a escribir nombres largos o muchas líneas, que esta app no pide.
- Dónde sí brilla: capturas de pantalla de la app del banco (el monto sale grande y limpio) y mensajes que no se pueden copiar como texto.
- No encontré estudios sobre cuánta gente usa Live Text para copiar montos **[no encontrado]**. Hay que probarlo con 5 personas.

### 2c. OCR en la nube

Precios (USD, por 1.000 imágenes o páginas; una foto = una página):

- Google Cloud Vision, `TEXT_DETECTION` y `DOCUMENT_TEXT_DETECTION`: primeras 1.000 al mes gratis; US$1,50 por 1.000 de 1.001 a 5 millones; US$0,60 por 1.000 después (S33) **[verificado]** en la página oficial.
- Google Document AI: OCR empresarial US$1,50 por 1.000 páginas; Expense Parser (recibos con campos) US$0,10 por cada 10 páginas, es decir US$0,01 por recibo (S34) **[plausible]**: la página oficial cargó truncada; el dato viene de resúmenes de terceros que citan la oficial.
- AWS Textract: `DetectDocumentText` US$1,50 por 1.000; `AnalyzeExpense` (recibos y facturas) US$10 por 1.000; nivel gratis de 1.000 páginas al mes durante 3 meses (detección) y 150 al mes para gastos (S35) **[plausible]**: página oficial bloqueada.
- Azure AI Vision / Document Intelligence: Read (OCR) US$1,50 por 1.000 páginas, US$0,60 arriba de 1 millón; modelo preconstruido de recibos US$10 por 1.000 (S36) **[plausible]**.
- Veryfi: 100 documentos al mes gratis; mínimo mensual US$500 (S37) **[plausible]**. Mindee: 250 llamadas al mes gratis según una fuente y prueba de 14 días según otra (S38) **[plausible, contradictorio]**. Taggun: 50 recibos al mes gratis; precios no publicados (S38) **[plausible]**.
- Orden de magnitud: 1.000 personas que suban 30 recibos al mes son 30.000 imágenes: US$45 al mes con OCR plano (que devuelve texto suelto, no «el total») o US$300 con los extractores de recibos.

Qué implica para una app sin servidor:

- Llamar a la API desde el navegador exige una llave. Una llave en `index.html` la ve cualquiera. Google recomienda no compartir llaves entre cliente y servidor, restringirlas por referente HTTP y por API, y aun así trata la exposición como algo que se mitiga, no que se evita (S39) **[plausible]**: resumen de la documentación oficial. Con una llave expuesta, alguien puede gastar la cuota de Wilmer. La alternativa es un servidor propio, que es justo lo que el producto no tiene.
- Privacidad: Google dice que las peticiones en línea de Vision se procesan en memoria y no se guardan, que no usa el contenido para entrenar y que registra metadatos (hora, tamaño) (S40) **[plausible]**: resumen de la página oficial. Aunque sea cierto, la foto del recibo sale del teléfono, viaja a Estados Unidos y la promesa «tus datos se quedan en tu teléfono» deja de ser verdad. Habría que decirlo en pantalla con una frase, y esa frase honesta mata la función.
- Sin internet no funciona; la app promete funcionar sin internet.
- Veredicto: nunca, mientras el producto sea lo que es.

### 2d. Lo específico de Costa Rica

**Factura y tiquete electrónicos (Hacienda, versión 4.4).**

- Vigencia: la 4.4 es obligatoria para todos desde el 1 de setiembre de 2025 (resolución MH-DGT-RES-0027-2024 y prórroga MH-DGT-RES-0001-2025) (S41) **[plausible]**. La DGT publicó una revisión de los «Anexos y estructuras» el 2026-04-22 con códigos nuevos obligatorios desde el 2026-11-01, sin cambiar la versión del esquema (S42) **[verificado]** en un issue de GitHub que cita la bitácora.
- Tipos de comprobante: 01 factura electrónica, 04 tiquete electrónico, entre otros (S43) **[verificado]**.
- Qué trae el XML que sirve para un gasto. No pude abrir el XSD oficial (dominio bloqueado); los nombres vienen de la documentación de la 4.3, de bibliotecas que implementan la 4.4 y de resúmenes, y son estables entre versiones **[plausible]**:
  - Raíz `FacturaElectronica` o `TiqueteElectronico`, con espacio de nombres `https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica` (o `…/tiqueteElectronico`); el patrón está confirmado para la 4.3 (S44).
  - `Clave` (50 dígitos), `NumeroConsecutivo`, `FechaEmision` (fecha y hora ISO), `Emisor` con `Nombre`, `NombreComercial` e `Identificacion`, `Receptor` (opcional en el tiquete), `CondicionVenta`.
  - `DetalleServicio` → `LineaDetalle` → `CodigoCABYS` (obligatorio por línea en 4.4), `Cantidad`, `Detalle` (descripción), `PrecioUnitario`, `MontoTotalLinea`.
  - `ResumenFactura` → `CodigoTipoMoneda` (`CodigoMoneda` CRC o USD, `TipoCambio`), `TotalVenta`, `TotalImpuesto`, `TotalComprobante`, y en 4.4 el `MedioPago` se movió del encabezado al resumen (S41, S45).
  - Firma `ds:Signature` al final. El correo suele traer dos XML: el comprobante y la respuesta de Hacienda (`MensajeHacienda`), que hay que ignorar.
- Leerlo en el navegador es fácil **[verificado]** por conocimiento del estándar DOM, no por prueba en esta sesión: `new DOMParser().parseFromString(texto,'application/xml')` y luego `doc.getElementsByTagNameNS('*','TotalComprobante')[0].textContent`. Usar `'*'` como espacio de nombres hace que el mismo código sirva para 4.3 y 4.4. Diez líneas, cero dependencias, sin expresiones regulares con lookbehind. El archivo pesa decenas de KB.
- **¿El consumidor final lo recibe?** Aquí está el problema. El tiquete electrónico existe justo para el consumidor final anónimo y no requiere datos del receptor; la entrega al consumidor final puede ser por correo, consulta web o **impresa** (S46, S47) **[plausible]**: resumen de un documento oficial de Hacienda de junio de 2024 y de fuentes secundarias. Quien da su cédula o correo recibe XML y PDF por correo; quien no, recibe el papel térmico. El comercio no puede negarse a dar factura electrónica a quien la pida (S46) **[plausible]**. No encontré ninguna cifra de qué porcentaje de compras de una persona común termina con un XML en su correo **[no encontrado]**.
- Cómo llegaría el XML a la app: en Android, con Web Share Target de archivos (Chrome 76+), «Compartir» desde el correo directo a la app. En iPhone no hay Share Target: habría que guardar el adjunto en Archivos y luego, desde la app, «Elegir archivo» (`<input type="file" accept=".xml,text/xml">`). Cinco pasos para el público de esta app. TRIBU-CR (la plataforma nueva de Hacienda, que reemplazó a ATV en octubre de 2025) permite entrar a personas físicas (S48) **[plausible]**, pero no encontré que un consumidor pueda descargar allí sus tiquetes recibidos **[no encontrado]**.

**Mensajes de SINPE Móvil y notificaciones del banco.**

- Alcance: más de 2 millones de transacciones al día; ₡11,19 billones y 678,8 millones de operaciones entre el 1 de enero y el 10 de diciembre de 2025; 4,5 millones de cuentas activas; promedio por transacción alrededor de ₡16.000 (S49) **[verificado]** en Teletica citando al BCCR. Es decir: casi todo adulto recibe mensajes de SINPE, y son gastos pequeños, del tipo «hormiga».
- Obligación de notificar: para toda transacción de SINPE Móvil, la entidad debe enviar en menos de un minuto una notificación por SMS o correo (S50) **[plausible]**; el Reglamento del Sistema de Pagos del BCCR exige como mínimo nombre del originador, fecha y hora, tipo de movimiento, cuenta enmascarada y referencia (S51) **[plausible]**: el PDF no cargó, el dato viene del resumen del buscador.
- Formato por banco: BAC avisa por SMS desde 7070-1222 con monto, nombre de la persona, descripción y referencia (S52) **[plausible]**: resumen del Centro de Ayuda de BAC, bloqueado. Banco Popular avisa por correo (S53) **[verificado]**. Para compras con tarjeta, BAC manda correos con asunto «Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM» (S54) **[verificado]** en un repositorio que los procesa. Ese mismo repositorio dice que **no hay muestras públicas** de los mensajes de BNCR, BCR ni Popular, y que los montos aparecen como ₡, CRC, USD, «colones», y tanto `5,000.00` como `5.000,00` (S54) **[verificado]**.
- Texto exacto de un SMS de SINPE (para escribir la expresión regular): **[no encontrado]** en fuentes públicas. Busqué en ayuda de bancos, prensa, foros y GitHub. La única forma seria es pedirle a 5 personas de bancos distintos que peguen sus mensajes (sin datos sensibles) y armar las plantillas a partir de eso.
- ¿Se puede pegar y sacar monto y destinatario con una expresión regular? Sí, con una regla permisiva y confirmación en pantalla. Bosquejo sin lookbehind (regla 5 del proyecto):
  - Monto: `/(?:₡|CRC|colones|USD|\$)?\s*(\d{1,3}(?:[.,]\d{3})*(?:[.,]\d{1,2})?)/i`, y la misma normalización de `num()` que ya existe en `index.html` (línea 1460) para decidir si el punto es de miles o decimal.
  - Nombre: lo que sigue a `de ` o `De:` hasta el punto o el salto de línea; siempre mostrarlo para que la persona lo corrija.
  - La app debe enseñar lo que entendió («Entendí ₡3.500 a Pulpería La Esquina. ¿Está bien?») y nunca guardar sin confirmar. Si no entiende, deja el texto en el campo y listo.
- Cómo llega el texto a la app en iPhone: copiar el SMS (mantener el dedo → Copiar) y en la app tocar «Pegar». `navigator.clipboard.readText()` existe en Safari desde 13.1 y exige un gesto del usuario (S55) **[verificado]** en `browser-compat-data`; si no se está pegando con el gesto del sistema, iOS muestra un globito «Pegar» que la persona tiene que tocar (S56) **[plausible]**: resumen del blog de WebKit. Un botón «Pegar» en la app es honesto: la app no lee el portapapeles sola.
- Leer SMS o notificaciones automáticamente desde una PWA: imposible en iOS y en Android (no hay API web para eso). Solo pegar o compartir.

**Exportaciones de estados de cuenta.**

- BAC: desde Banca en Línea (web, no desde la app) se descargan estados de cuenta eligiendo «Tipo de archivo» (S57) **[plausible]**; un programa de contabilidad documenta la importación de estados de BAC en `.xls/.xlsx` (S58) **[plausible]**, sitio bloqueado. BCR Móvil y Banca Móvil BPDC (Popular) permiten descargar movimientos según sus fichas en las tiendas de apps; el formato no está confirmado (S59) **[plausible]**. Banco Nacional: no encontré documentación del formato **[no encontrado]**.
- Para esta app: entrar a la banca web desde una computadora, exportar, pasar el archivo al teléfono, elegirlo en la app… no es para el público de Homecoming. Además, leer `.xlsx` requiere una biblioteca (SheetJS, cientos de KB) y leer PDF otra (pdf.js, más de 1 MB). CSV sí se lee sin nada. Queda para «después, tal vez nunca».

**Web Share Target.**

- Compatibilidad **[verificado]** en `browser-compat-data`: Chrome Android 76+, Chrome de escritorio 89+, Samsung Internet (sigue a Chrome Android), Edge (sigue a Chrome); **Safari y Safari iOS: no** (bug de WebKit 194593 abierto); Firefox: no (S60). La posición oficial de WebKit es «neutral», con dudas de integración y seguridad (S61) **[verificado]**. El repositorio de la especificación en el W3C se archivó el 30 de junio de 2026 (S62) **[verificado]**; no sé si el trabajo sigue en otro lugar.
- Sirve para recibir texto (un SMS compartido desde la app de Mensajes de Android, una notificación compartida desde la app del banco) y archivos (el XML del correo). Con `method: POST` y `enctype: multipart/form-data`, el service worker tiene que atender la petición; `sw.js` ya existe.
- Sustituto en iPhone: un Atajo de iOS que recibe texto de la hoja de compartir, lo codifica y abre `https://…/?pegar=TEXTO` (S63) **[plausible]**: varios proyectos lo documentan («URL Encode → Open URLs → Show in Share Sheet»). Funciona, pero hay que crear el Atajo una vez y es para gente que sabe. Como opción escondida en Ajustes con instrucciones, no como camino principal.

**«Agregar desde el portapapeles».**

- Es el camino que funciona en los dos sistemas sin nada raro: botón «Pegar» → lectura del portapapeles con gesto → extracción del monto → confirmación. Ver arriba (S55, S56). En Android, además del botón, Share Target de texto hace lo mismo sin copiar.

### 2e. Entrada manual bien hecha

**Teclado numérico.**

- `inputmode="numeric"` pide un teclado de dígitos 0 a 9; `inputmode="decimal"` pide dígitos más el separador decimal del idioma del teléfono (punto o coma) (S64) **[verificado]** en el repositorio de contenido de MDN. La app ya usa `inputmode="decimal"` en montos y `numeric` en enteros **[verificado]** en `app/index.html`.
- Trampa conocida en iOS: con el teléfono en español, el teclado decimal muestra coma, y `<input type="number">` la rechaza; un proyecto grande cerró el reporte como «no planeado» (S65) **[verificado]**. Homecoming ya lo evita: usa `type` de texto con `inputmode`, y `num()` (línea 1460) entiende `5.000,00`, `5,000.00`, `1234,5` y símbolos **[verificado]**. Eso está bien hecho y hay que conservarlo.
- Para colones no hacen falta decimales: la app podría usar `numeric` en gastos, pero `decimal` es más seguro en teléfonos donde `numeric` no muestra separador y alguien quiere escribir «1.500».

**Cuánto tarda anotar un gasto (estimación, no medición).**

- Modelo KLM (Card, Moran y Newell, 1980): tecla o toque K ≈ 0,28 s (usuario promedio), apuntar P ≈ 1,1 s, preparación mental M ≈ 1,35 s, mover la mano H ≈ 0,4 s (S66, S67) **[plausible]**: el paper original está en ACM (bloqueado); los valores coinciden en varios cursos universitarios. El modelo es de escritorio con ratón; en pantalla táctil los toques son algo más lentos que K y no hay H. Lo uso como orden de magnitud, no como cifra exacta.
- Diseño mínimo (una pantalla, monto primero con teclado ya abierto, 5 botones de categoría, fecha de hoy sin preguntar, un botón «Listo»): M (decidir) 1,35 + 4 K (escribir «3500») 1,12 + M 1,35 + P+K (categoría) 1,4 + P+K (Listo) 1,4 ≈ **6,6 s**. Con el teclado que tarda en aparecer y un vistazo de confirmación: **6 a 10 segundos**.
- Si se agregan nombre del comercio (8 a 12 letras), nota y fecha: **20 a 30 segundos**. Cada campo extra duplica el costo y es el primer motivo para dejar de anotar.
- Comparación con los otros caminos, con el mismo modelo: pegar un SMS de SINPE ≈ 6 a 10 s (copiar 3 a 4 s, cambiar de app, «Pegar», confirmar); Live Text desde una foto ≈ 10 a 15 s si se conoce el gesto; foto + OCR en la app ≈ 15 a 40 s (encuadrar, esperar 5 a 20 s, revisar y corregir). **Escribir el total es lo más rápido para montos; pegar el SMS empata y además trae el nombre.**
- Lo que ya hace la app y sirve de molde **[verificado]** en `index.html`: la hoja «Ya pagué» (`shPay`) trae el monto ya escrito, los intereses en 0, la fecha de hoy y una vista previa que dice cuántas horas trae; «Me cayó plata extra» (`shExtra`) trae la deuda sugerida y la fecha de hoy. El principio es el mismo: la app rellena todo lo que puede y la persona solo corrige.

**Qué dice la evidencia sobre registro manual y abandono.**

- Costa Rica: encuesta de la SUGEF a 1.200 personas (segundo semestre de 2019 a febrero de 2020, publicada en noviembre de 2020): solo el **31 %** lleva registro de ingresos y gastos; de ese 31 %, el 43 % lo hace en papel o en una aplicación y el **40 % «de cabeza»** (S68) **[verificado]** en El Financiero. El spec ya usaba este dato como «SUGEF 2021»; la fecha correcta es 2020.
- Epstein y otros, CHI 2016, «Beyond Abandonment to Next Steps»: encuesta a 193 personas y 12 entrevistas sobre por qué se deja de usar herramientas de registro, incluidas las de finanzas; identifica seis motivos (entre ellos, que recolectar el dato cuesta más de lo que devuelve, que ya se aprendió lo que se quería, y que la herramienta no encaja en la vida) (S69) **[plausible]**: resumen de ACM, bloqueado.
- Cordeiro y otros, CHI 2015, «Barriers and Negative Nudges» (registro de comidas, el caso más estudiado de anotar a mano): 141 personas y más de 5.500 mensajes de foros; las barreras son el esfuerzo de anotar, olvidar, no encontrar el ítem, y la vergüenza; una pausa se vuelve abandono (S70) **[plausible]**: resumen.
- Kaye y otros, CHI 2014, «Money Talks»: entrevistas largas; la gente llevaba sus finanzas en papel, hojas de cálculo y de memoria, y con mapas mentales propios (S71) **[plausible]**.
- Afirmaciones que circulan y **no** pude respaldar: «las apps con entrada manual pierden usuarios 3 veces más rápido», «68 % más retención con sincronización bancaria». Aparecen en un issue de GitHub de un proyecto cualquiera que cita «datos de la industria» sin fuente (S72). No las usen.
- Lo que sí se sostiene: anotar cuesta; se abandona cuando cuesta más de lo que devuelve; las pausas matan; y todo lo que reduzca campos, toque de teclas y culpa ayuda. Homecoming ya tiene decisiones alineadas con esto (rachas que no se rompen, sin rojo que asuste, spec §9).

---

## 3. Comparaciones y tablas

### 3a. Tabla comparativa de caminos para meter un gasto

| Camino | Peso extra en la app | iOS Safari (PWA instalada) | Chrome Android | Sin internet | Privacidad | Precisión del monto | Tiempo estimado por gasto | Costo | Complejidad para el producto |
|---|---|---|---|---|---|---|---|---|---|
| Entrada manual mínima (monto + categoría) | 0 | Sí | Sí | Sí | Total | La que escriba la persona | 6 a 10 s | 0 | Baja, pero es una pregunta nueva |
| Pegar mensaje del banco (SINPE, compra) + regex | ~1 KB | Sí, con botón «Pegar» y globito de iOS | Sí | Sí | Total (nada sale) | Alta si hay plantillas por banco; sin muestras, media | 6 a 10 s | 0 | Media: recolectar formatos, mantenerlos |
| Web Share Target (texto) | ~0 (manifest + SW) | **No existe** | Sí (Chrome 76+, Samsung) | Sí | Total | Igual que pegar | 4 a 6 s | 0 | Media |
| Atajo de iOS que abre la app con el texto | 0 | Sí, si la persona crea el Atajo | No aplica | Sí | Total | Igual que pegar | 5 a 8 s | 0 | Alta para la persona, baja en código |
| OCR del sistema (Live Text / Lens) y pegar | 0 | Sí (iPhone XR/XS+, iOS 15+) | Sí | Sí | Total | Media: elige bloques, hay que escoger el total | 10 a 15 s (si se sabe el gesto) | 0 | Baja en código; alta en explicación |
| XML de Hacienda (DOMParser) | ~2 KB | Elegir archivo desde Archivos (5 pasos) | Compartir desde el correo (Share Target de archivos) | Sí | Total | Exacta (total, fecha, emisor, líneas) | 15 a 40 s en iOS; 5 a 8 s en Android | 0 | Media; alcance desconocido |
| Tesseract.js (español rápido) | **≈ 4,2 MB de descarga** (5,3 MB en disco) + caché en `sw.js` | Ha fallado en iPhone (compilación WASM 2023, promesas colgadas); lento | Sí, lento | Sí, tras primera descarga | Total | ~40 a 50 % de campos en recibos (SROIE) | 15 a 40 s | 0 | Alta |
| PaddleOCR en ONNX (WASM) | **≈ 29 MB** (43 MB con WebGPU) | Posible en iOS 26 con WebGPU; peso inviable | Posible; peso inviable | Tras primera descarga | Total | ~50 % de campos en recibos | 10 a 30 s | 0 | Muy alta |
| TrOCR | Cientos de MB | No | No | — | — | Solo inglés | — | 0 | Descartado |
| TextDetector (navegador) | 0 | **No existe** | Detrás de bandera | — | — | — | — | 0 | No disponible |
| OCR en la nube (Vision, Textract, Azure Read) | ~1 KB | Sí, con internet | Sí | **No** | La foto sale del teléfono | Texto plano: alta; «el total» hay que buscarlo | 5 a 10 s + revisión | US$1,50 por 1.000 | Alta: llave expuesta o servidor |
| Extractores de recibos en la nube (Document AI Expense, Textract AnalyzeExpense, Azure receipt, Veryfi, Mindee, Taggun) | ~1 KB | Sí, con internet | Sí | **No** | La foto sale del teléfono | Campos estructurados; español variable | 5 a 10 s | US$10 por 1.000 (Veryfi: mínimo US$500 al mes) | Alta |
| Importar estado de cuenta (CSV/XLSX/PDF) | 0 (CSV) a >1 MB (PDF) | Elegir archivo | Elegir archivo | Sí | Total | Exacta | Minutos (banca web en computadora) | 0 | Alta para la persona |

### 3b. Pesos medidos (bytes), 2026-09-28

| Archivo | Bytes | Fuente |
|---|---|---|
| `tesseract.js@7.0.0` `dist/tesseract.min.js` | 62.961 | medido (S1) |
| `tesseract.js@7.0.0` `dist/worker.min.js` | 111.307 | medido (S1) |
| `tesseract.js-core@6.1.2` `tesseract-core-simd-lstm.wasm` | 2.871.377 | medido (S2) |
| `tesseract.js-core@6.1.2` `tesseract-core-simd.wasm` | 3.469.078 | medido (S2) |
| `tesseract.js-core@6.1.2` `tesseract-core-simd-lstm.js` (cargador) | 124.752 | medido (S2) |
| `tessdata_fast/spa.traineddata` | 2,19 MB (1,08 MB `.gz`) | GitHub (S4, S7) |
| `tessdata_best/spa.traineddata` | 12,9 MB | GitHub (S5) |
| `tessdata/spa.traineddata` | 17,4 MB | GitHub (S6) |
| `onnxruntime-web@1.30.0` `ort-wasm-simd-threaded.wasm` | 14.239.897 | medido (S23) |
| `onnxruntime-web@1.30.0` `ort-wasm-simd-threaded.jsep.wasm` (WebGPU) | 28.312.028 | medido (S23) |
| `@gutenye/ocr-models@1.4.2` `ch_PP-OCRv4_det_infer.onnx` | 4.745.517 | medido (S24) |
| `@gutenye/ocr-models@1.4.2` `ch_PP-OCRv4_rec_infer.onnx` | 10.822.323 | medido (S24) |
| `@gutenye/ocr-models@1.4.2` `ch_ppocr_mobile_v2.0_cls_infer.onnx` | 578.966 | medido (S24) |
| `latin_PP-OCRv3_mobile_rec` (necesario para español) | 9,7 MB | lista oficial de PaddleOCR (S25) |
| `app/index.html` de Homecoming (referencia) | ~3,1 MB | CLAUDE.md |

### 3c. Soporte de APIs del navegador (de `mdn/browser-compat-data`, leído en crudo)

| API | Safari / iOS | Chrome Android | Firefox | Nota |
|---|---|---|---|---|
| `TextDetector` | No | Detrás de bandera | No | Sin entrada en BCD; especificación informativa (S19, S20, S22) |
| `BarcodeDetector` | Safari 17, detrás de preferencia | 83 | No | Experimental (S22) |
| `share_target` (manifest) | **No** (bug 194593) | 76 | No | Chrome escritorio 89 (S60) |
| `navigator.clipboard.readText()` | 13.1, con gesto del usuario | 66, con permiso | 125, con gesto | iOS muestra globito «Pegar» (S55, S56) |
| WebGPU (`GPU`) | 26 (iOS 26) | 121 | 141 parcial | (S26) |
| `<input type="file" accept="image/*">` | Sí: abre Cámara o Fototeca | Sí | Sí | **[plausible]**; `getUserMedia` en PWA instalada ha tenido bugs (iOS 18.1, arreglado en 18.1.1) (S73). Para fotos, usar `input type=file`, no la cámara en vivo |

### 3d. Costos en la nube por 1.000 imágenes (USD)

| Servicio | Texto plano | Recibo con campos | Gratis | Confianza |
|---|---|---|---|---|
| Google Cloud Vision | 1,50 (0,60 arriba de 5 M) | — | 1.000 al mes | verificado (S33) |
| Google Document AI | 1,50 | 10,00 (Expense Parser) | — | plausible (S34) |
| AWS Textract | 1,50 | 10,00 (AnalyzeExpense) | 1.000 al mes por 3 meses; 150 al mes para gastos | plausible (S35) |
| Azure Read / Document Intelligence | 1,50 (0,60 arriba de 1 M) | 10,00 (receipt) | — | plausible (S36) |
| Veryfi | — | por documento; mínimo US$500 al mes | 100 al mes | plausible (S37) |
| Mindee | — | ~0,01 por página | 250 al mes o prueba de 14 días (contradictorio) | plausible (S38) |
| Taggun | — | no publicado | 50 al mes | plausible (S38) |

---

## 4. Recomendación por fases

**Primero, la pregunta de producto.** El spec v7 contesta cuatro preguntas en cuatro pantallas y dice en la pantalla del recibo: «Este número sale de lo que anotaste, no de tu banco.» Un registro de gastos abre una quinta pregunta («¿en qué se me fue la plata?») y trae consigo listas, categorías, totales por mes y la culpa de no anotar. El spec ya parqueó «gastos hormiga» para después de la beta. **Mi recomendación es respetar eso**: nada de captura de gastos en la beta. Si Wilmer decide que sí entra, que entre como lo que es, una pregunta nueva, con su pantalla y su frase de explicación, y no como un botón más en Hoy.

**Fase 0. Beta (ahora): nada nuevo.** Lo que ya existe (gastos básicos como un solo número al mes, gastos del año, «¿Y si…?» con gasto sorpresa) cubre lo que la app promete. Dos ajustes chiquitos que sí caben porque no agregan pantallas: (a) conservar `inputmode` y `num()` tal como están (funcionan con coma y punto); (b) anotar en la guía o en un consejo que se puede copiar el monto desde la app del banco o desde una foto, si Wilmer quiere probar qué tanta gente lo entiende.

**Fase 1. Después de la beta, si 5 personas dicen que lo necesitan: entrada manual mínima + «Pegar».**
- Una hoja: «¿Cuánto gastaste?» con el teclado numérico ya abierto; debajo, 4 a 6 botones de categoría con palabras de la calle (comida, pasajes, casa, salud, gustos, otro); la fecha es hoy y se cambia solo tocando «Fue otro día»; un botón «Listo». Sin nombre del comercio obligatorio, sin nota. Meta: 6 a 10 segundos.
- Un botón «Pegar» que lee el portapapeles con el gesto, saca el monto (y el nombre, si aparece) del mensaje del banco, y pregunta «¿Está bien?». Frase en pantalla: «Solo leemos lo que vos pegás. Nada sale del teléfono.» Se cumple la regla de §9: explicable en una frase.
- Antes de programar el «Pegar»: pedir a 5 personas de bancos distintos (BAC, BN, BCR, Popular, una cooperativa) que peguen 3 mensajes cada una (SINPE recibido, SINPE enviado, compra con tarjeta) tapando datos personales. Con eso se escriben las plantillas. Sin eso, la regex adivina y frustra.
- Una instrucción de dos líneas para el OCR del sistema: «¿Tenés el recibo en papel? Tomale una foto, mantené el dedo sobre el total y tocá «Copiar». Después, «Pegar» aquí.» Probar con 5 personas si la entienden; si 3 no, quitarla.
- Nada de gráficos de categorías al inicio. Solo el total del mes y, si Wilmer quiere, «esto son N horas de tu trabajo», que es el lenguaje de la app.

**Fase 2. Más adelante, solo si la fase 1 se usa.**
- Android: `share_target` de texto en el manifest para recibir el mensaje compartido desde la app del banco o de Mensajes, sin copiar. Cuesta poco (manifest + un `fetch` en `sw.js`).
- iPhone: en Ajustes, escondido, «Compartir desde otras apps (avanzado)» con el Atajo listo para instalar. Solo para quien sabe.
- XML de Hacienda: primero medir. Preguntar a 10 personas del público objetivo cuántas facturas electrónicas tienen en el correo del último mes. Si son pocas, no construir. Si son muchas, `share_target` de archivos en Android y «Elegir archivo» en iOS, con `DOMParser` y `getElementsByTagNameNS('*', …)` para `TotalComprobante`, `FechaEmision`, `Emisor/Nombre` y, opcional, `LineaDetalle/Detalle`. Ignorar `MensajeHacienda`.

**Nunca (mientras el producto sea este).**
- OCR en la nube, de cualquier proveedor: rompe «tus datos se quedan en tu teléfono», no funciona sin internet, y exige servidor o llave expuesta.
- Tesseract.js, PaddleOCR o cualquier motor dentro del archivo: 4 a 29 MB extra, lentitud en teléfonos, historial de fallos en iOS Safari y precisión de alrededor de la mitad en recibos térmicos. Ni con carga perezosa.
- TextDetector: no existe para el público. Revisar en setiembre de 2027 si Safari lo trae.
- Importar estados de cuenta en PDF o Excel: para este público, no.

---

## 5. Riesgos

**Privacidad.**
- La nube saca la foto del teléfono. Aunque Google diga que no la guarda ni entrena con ella, la promesa del producto se rompe y hay que decirlo en pantalla. Una llave de API en `index.html` es pública: cualquiera puede gastar la cuota.
- El botón «Pegar» toca el portapapeles, que puede tener cualquier cosa (una contraseña). Leer solo con gesto, mostrar lo que se leyó, no guardar nada sin confirmar, y no mandar nada a ningún lado. En iOS el sistema avisa cuando una app lee el portapapeles: eso protege al usuario, pero también asusta si la app no explicó antes qué va a hacer.
- Los mensajes del banco traen nombres y referencias. Si la app guarda el nombre del destinatario, hay que escaparlo con `esc()` (regla 6) y pensar si vale la pena guardarlo.

**Peso del archivo.**
- `index.html` ya pesa 3,1 MB por el arte. Tesseract.js duplicaría la descarga; Paddle la multiplicaría por 10. La regla de oro debería ser: ninguna función de captura puede agregar más de unos KB.

**iOS.**
- No hay Share Target y WebKit está «neutral»: no esperen que llegue.
- `readText()` exige gesto y muestra un globito «Pegar»; hay que diseñar con eso, no contra eso.
- Para tomar fotos, usar `<input type="file" accept="image/*">` (abre la Cámara o la Fototeca); `getUserMedia` en la PWA instalada ha tenido bugs (iOS 18.1). Igual, la app no debería procesar fotos.
- Live Text solo desde iPhone XR/XS (2018); quien tenga un iPhone 8 o anterior no lo tiene.
- Todo esto hay que confirmarlo en el iPhone de Wilmer: el botón «Pegar», el globito, «Escanear texto» desde el teclado dentro de la PWA instalada.

**Fragilidad de las plantillas de mensajes.**
- Veinte bancos y cooperativas, formatos distintos, cambios sin aviso (varios bancos cambiaron cosas de SINPE en 2025 y 2026), montos con `₡`, `CRC`, `colones`, y separadores al revés. Sin muestras, la regex falla en silencio. Con muestras, hay que mantenerla. La app debe fallar bien: si no entiende, deja el texto y pide el monto.

**Complejidad y el alma del producto.**
- Un registro de gastos trae categorías, listas largas, «¿y este gasto de hace 3 días?», editar, borrar, deshacer, exportar, y el CSV y el respaldo crecen. Cada una es una pantalla y unas 20 claves ES/EN. La simpleza es el secreto: si entra, que entre con una sola pregunta y sin totales por categoría al principio.
- Riesgo conductual: la evidencia dice que anotar a mano se abandona, y que una pausa se vuelve abandono. Si la app muestra «llevás 5 días sin anotar», mata la motivación (spec §9 lo prohíbe). Si no lo muestra, el total del mes queda incompleto y el recibo de «Hasta que te paguen» puede prometer más de lo que hay. Hay que decidir qué hace la app con un mes a medio anotar.

**Precisión del OCR (si algún día entra).**
- Recibos térmicos: motores abiertos, alrededor de la mitad de los campos; la nube, algo más. El «total» compite con subtotal, IVA, efectivo y vuelto. La persona corrige casi siempre; el OCR se vuelve un paso más, no uno menos.

---

## 6. Preguntas abiertas

1. **De producto, antes que nada:** ¿entra un registro de gastos en Homecoming? ¿Cuál es la pregunta que contesta y en qué pantalla vive? ¿Qué pasa con «Hasta que te paguen» cuando el mes está a medio anotar?
2. ¿Cuántas personas del público objetivo saben copiar texto de una foto (Live Text o Lens)? Probar con 5.
3. ¿Cuál es el texto exacto de los mensajes de SINPE Móvil y de compra con tarjeta en BAC, BN, BCR, Popular y una cooperativa? Recolectar 15 muestras anonimizadas. Sin esto, la fase 1 no arranca.
4. ¿Qué porcentaje de las compras de una persona común termina con un XML de Hacienda en su correo? ¿Y cuántas de esas personas revisan el correo? Preguntar a 10.
5. ¿«Escanear texto» del teclado de iOS funciona dentro de un campo de la PWA instalada? Probar en el iPhone de Wilmer.
6. ¿El globito «Pegar» de iOS aparece siempre con `readText()` o solo cuando no hay gesto? Probar en la PWA instalada y en Safari.
7. ¿TRIBU-CR permite a una persona física ver o descargar los tiquetes que recibió? No lo encontré.
8. ¿Cuál es la métrica exacta del 0,38 de Tesseract en SROIE (DocOCR-Eval)? No pude leer el paper.
9. Si Wilmer quiere Android como segundo objetivo real, ¿vale la pena `share_target` de texto ya en la fase 1? Cuesta poco y quita el paso de copiar.
10. ¿Qué hace la app con montos en dólares pegados desde el banco (`USD 12.50`)? Hoy el modelo solo tiene colones.

---

## 7. Cómo llegué aquí

- **Supuse** que la pregunta de fondo no es «cuál OCR» sino «cómo meter un gasto sin que la persona deje de usar la app», y por eso pesé más el tiempo por gasto y el abandono que la precisión de cada motor. También supuse que iOS Safari manda, como dice CLAUDE.md.
- **Pesé más** lo que pude medir (tamaños con `npm pack`, compatibilidad en `browser-compat-data`, precios en la página oficial de Google) que lo que solo vi resumido. Donde el dato viene de un resumen, lo marqué.
- **Dudas:** los tiempos por gasto son estimaciones con un modelo de 1980 pensado para ratón y teclado; sirven para comparar caminos, no para prometer segundos. Los nombres de elementos del XML 4.4 son de la 4.3 y de bibliotecas que implementan la 4.4; el XSD oficial estaba bloqueado. No tengo ni una muestra real de SMS de SINPE. La precisión de OCR en recibos es de conjuntos en inglés; los recibos ticos pueden ser peores (papel térmico, tildes) o mejores (números claros).
- **Sesgos posibles:** vengo con la idea del proyecto de que «la simpleza es el secreto» y eso me inclina a decir «no» a todo lo pesado; traté de compensarlo midiendo en vez de opinar. También tiendo a confiar en que «pegar» es fácil porque para mí lo es; por eso insisto en probarlo con 5 personas.
- **Qué me sorprendió:** que el OCR del sistema (Live Text y Lens) vuelve casi innecesario cualquier OCR propio; que el repositorio de Web Share Target en el W3C se archivó en junio de 2026; y que nadie ha publicado el texto de un SMS de SINPE.

---

## 8. Fuentes evaluadas, una por una

Formato: qué es · quién la publica · sesgo o interés posible · si la abrí o solo vi el resumen.

- **S1** `tesseract.js@7.0.0` en el registro de npm (`registry.npmjs.org/tesseract.js/latest`) y el paquete descargado con `npm pack`. Paquete oficial del proyecto naptha. Sin sesgo relevante para tamaños. **Abierta y medida.**
- **S2** `tesseract.js-core@6.1.2` en npm, descargado con `npm pack`; páginas de GitHub de `naptha/tesseract.js-core` para dos `.wasm`. Oficial. **Abierta y medida.**
- **S3** `naptha/tesseract.js`, `docs/local-installation.md`. Documentación oficial sobre `workerPath`, `corePath`, `langPath` y las cuatro variantes del núcleo. **Abierta.**
- **S4** GitHub `tesseract-ocr/tessdata_fast/blob/main/spa.traineddata` (2,19 MB). Repositorio oficial de Tesseract. **Abierta** (solo la ficha del archivo).
- **S5** GitHub `tesseract-ocr/tessdata_best/blob/main/spa.traineddata` (12,9 MB). Oficial. **Abierta.**
- **S6** GitHub `tesseract-ocr/tessdata/blob/main/spa.traineddata` (17,4 MB). Oficial. **Abierta.**
- **S7** GitHub `naptha/tessdata` (rama `gh-pages`), `4.0.0_fast/spa.traineddata.gz` (1,08 MB). Es lo que Tesseract.js descarga por defecto. **Abierta.**
- **S8** `naptha/tesseract.js`, `docs/performance.md`. Oficial; recomendaciones de rendimiento y tamaños típicos. **Abierta.**
- **S9** `naptha/tesseract.js`, `docs/faq.md`. Oficial; caché en IndexedDB. **Abierta.**
- **S10** Hacker News, hilo «Tesseract.js – A Javascript port…» (id 28105850, 2021). Comentarios de usuarios; anecdótico. **Solo resumen del buscador** (dominio bloqueado).
- **S11** GitHub `naptha/tesseract.js` issue #119 (2017). Reporte de usuario con tiempos. Anecdótico y viejo. **Abierta.**
- **S12** GitHub `naptha/tesseract.js` issue #516 (2021). Reporte de usuario en escritorio. **Abierta** (los comentarios no cargaron).
- **S13** GitHub `naptha/tesseract.js` issue #823 (setiembre de 2023). Fallo de WebAssembly en iPhone. **Abierta.**
- **S14** GitHub `naptha/tesseract.js` issue #510. Promesa que no resuelve en móvil. **Solo resumen.**
- **S15** arXiv 2607.16203, «DocOCR-Eval» (2026). Paper académico; comparación de motores en SROIE. **Solo resumen** (arXiv y espejos bloqueados). La métrica no la pude confirmar.
- **S16** imagetotable.ai, «Traditional OCR vs Document Parsing VLMs: Receipt Benchmark (2026)». Blog de una empresa que vende extracción de recibos: interés en mostrar que lo tradicional falla. **Solo resumen.**
- **S17** Label Studio, blog «Improve OCR quality for receipt processing with Tesseract». Empresa de etiquetado de datos; interés en vender su herramienta, pero los consejos técnicos son estándar. **Solo resumen.**
- **S18** Documentación de Tesseract, «Improving the quality of the output» (tesseract-ocr.github.io). Oficial. **Solo resumen** (bloqueada).
- **S19** WICG, `shape-detection-api/text.bs` (fuente de la especificación de detección de texto), leído en crudo desde GitHub. Especificación en incubación; sin sesgo comercial. **Abierta.**
- **S20** GitHub `WebKit/standards-positions` issue #174, «Accelerated Shape Detection in Images» (abierto por Google en abril de 2023). Registro oficial de posiciones de WebKit; la descripción la escribió Google. **Abierta** (etiquetas y descripción; los comentarios no cargaron).
- **S21** Chrome for Developers, «The Shape Detection API». Documentación de Google; interés en promover sus APIs. **Solo resumen** (bloqueada).
- **S22** `mdn/browser-compat-data`, `api/BarcodeDetector.json` (leído en crudo). Base de datos comunitaria de compatibilidad, la misma que usa MDN. `api/TextDetector.json` no existe (404). **Abierta.**
- **S23** `onnxruntime-web@1.30.0` descargado con `npm pack`. Paquete oficial de Microsoft. **Abierta y medida.**
- **S24** `@gutenye/ocr-models@1.4.2` descargado con `npm pack`, y README de `gutenye/ocr` en GitHub. Proyecto de un desarrollador independiente que empaqueta PaddleOCR para JS. **Abierta y medida.**
- **S25** GitHub `PaddlePaddle/PaddleOCR`, `docs/version2.x/ppocr/model_list.en.md`. Lista oficial de modelos con tamaños. **Abierta.**
- **S26** `mdn/browser-compat-data`, `api/GPU.json` (WebGPU), en crudo. **Abierta.**
- **S27** GitHub `microsoft/unilm`, `trocr/README.md`. Oficial de Microsoft. **Abierta.**
- **S28** BGR, «New iPhone feature Live Text in iOS 15…». Prensa de tecnología. **Solo resumen.**
- **S29** Beebom, «What is Live Text in iOS 15…». Prensa de tecnología. **Solo resumen** (bloqueada).
- **S30** MacRumors, «All of the Live Text updates in iOS 16». Prensa especializada en Apple, bien informada. **Solo resumen** (bloqueada). Las páginas de Apple (support.apple.com, apple.com/ios/feature-availability) estaban bloqueadas.
- **S31** Techloy, «How to use Google Lens to scan text on Android». Blog. **Solo resumen.**
- **S32** iDownloadBlog (2025), «How to copy text from an image on Android». Blog. **Solo resumen** (bloqueada). La ayuda oficial de Google estaba bloqueada.
- **S33** Google Cloud, «Cloud Vision API pricing» (cloud.google.com/vision/pricing). Oficial. **Abierta.**
- **S34** Google Cloud, «Document AI pricing» (cargó truncada) y resúmenes de terceros (flowwright, pmthetechguy) que la citan. Los terceros venden alternativas. **Parcial / resumen.**
- **S35** AWS, «Amazon Textract pricing» (bloqueada) y resúmenes de calculadoras de terceros (factualminds, cloudburn, lenscopy). **Solo resumen.**
- **S36** Azure, precios de AI Vision (bloqueada) y DocuOCR, «Azure AI Document Intelligence Pricing 2026», que dice verificar contra la API oficial de precios. Tercero con interés comercial. **Solo resumen.**
- **S37** Veryfi, página de precios y centro de ayuda (bloqueadas); resúmenes de comparativas. **Solo resumen.**
- **S38** Mindee y Taggun, páginas de precios (bloqueadas); resúmenes de comparativas (invoicedataextraction, receiptocr.ai, receiptextraction.com), todas de empresas competidoras. Datos contradictorios en Mindee. **Solo resumen.**
- **S39** Google Cloud, «Best practices for managing API keys» (docs.cloud.google.com, bloqueada) y ayuda de la consola de APIs. Oficial. **Solo resumen.**
- **S40** Google Cloud, «Data Usage FAQ, Cloud Vision API» (bloqueada). Oficial; interés en tranquilizar al cliente. **Solo resumen.**
- **S41** Blogs de proveedores de facturación (Alegra, Softland, KMSoft, SmartFactura, CoreSistemas, Facturele, Avantix) sobre la versión 4.4, y Gosocket sobre la resolución MH-DGT-RES-0027-2024. Todos venden facturación; los datos técnicos coinciden entre ellos. **Solo resumen** (varios bloqueados).
- **S42** GitHub `monsterwhat/Mercurius` issue #3, sobre la revisión de anexos 4.4 del 2026-04-22 y códigos obligatorios desde el 2026-11-01. Proyecto independiente que cita la bitácora oficial. **Abierta.**
- **S43** GitHub `bigstarlee058/factura-electronica` (README). Biblioteca PHP para la 4.4; códigos de tipo de documento y campos. **Abierta.**
- **S44** royrojas.com, «Encabezados del XML para factura y tiquete electrónico (4.3)» y el PDF de diferencias 4.2→4.3 de apis.gometa.org. Desarrolladores locales. **Solo resumen** (bloqueados). El XSD oficial en `hacienda.go.cr` y `atv.hacienda.go.cr` estaba bloqueado.
- **S45** Ministerio de Hacienda, «Comprobantes Electrónicos y Versión 4.4» (PDF, marzo de 2025) y «Anexos y estructuras v4.4». Oficiales. **Solo resumen** (dominio bloqueado).
- **S46** Ministerio de Hacienda, «¿Qué debo tener presente para emitir y entregar un comprobante electrónico?» (PDF, junio de 2024). Oficial. **Solo resumen** (bloqueada): entrega por correo, consulta web o impresa para consumidor final.
- **S47** Siempre al Día, «Tiquete electrónico vs factura electrónica» y «¿En qué casos se puede emitir?». Medio de contenido tributario de una empresa de software. **Solo resumen** (bloqueada).
- **S48** Siempre al Día y Hacienda sobre TRIBU-CR y la Oficina Virtual (OVi). **Solo resumen.**
- **S49** Teletica, «Banco Central prevé un alza del 25 % en SINPE Móvil…» (diciembre de 2025), con cifras del BCCR. Medio de prensa; cifras oficiales citadas. **Abierta.**
- **S50** La Nación / El Financiero / Teletica sobre estafas con SINPE Móvil, citando al BCCR: obligación de notificar en menos de un minuto. Prensa. **Solo resumen.**
- **S51** BCCR, «Reglamento del Sistema de Pagos» (PDF). Oficial. **No cargó** (404 en la URL encontrada); el dato de los campos mínimos viene del resumen del buscador.
- **S52** BAC Credomatic, Centro de Ayuda, «Recibir transferencias vía SINPE Móvil». Oficial del banco. **Solo resumen** (bloqueada).
- **S53** Banco Popular, página de SINPE Móvil. Oficial del banco. **Abierta.**
- **S54** GitHub `memogrg/Compound-Ascend` PR #738, «plantilla genérica de bancos de Costa Rica». Proyecto independiente que procesa notificaciones bancarias ticas; útil por su honestidad sobre la falta de muestras. **Abierta.**
- **S55** `mdn/browser-compat-data`, `api/Clipboard.json`, en crudo. **Abierta.**
- **S56** WebKit, blog «Async Clipboard API» (2020) y foros de Apple sobre el menú «Pegar». Oficial de WebKit. **Solo resumen** (bloqueada).
- **S57** BAC Credomatic, Centro de Ayuda, «Ver estados de cuenta de cuentas bancarias». Oficial. **Solo resumen** (bloqueada).
- **S58** Banana Contabilidad, «Banco Credomat: importar estado de cuenta (.xls/.xlsx)». Empresa de software; documenta el formato que recibe. **Solo resumen** (bloqueada).
- **S59** Fichas de App Store y Google Play de BCR Móvil y Banca Móvil BPDC. Descripciones de marketing de los bancos. **Solo resumen.**
- **S60** `mdn/browser-compat-data`, `manifests/webapp/share_target.json`, en crudo. **Abierta.**
- **S61** GitHub `WebKit/standards-positions` issue #11, «Web Share Target API». Registro oficial de WebKit. **Abierta** (etiqueta «neutral» y preocupaciones).
- **S62** GitHub `w3c/web-share-target` (repositorio archivado el 30 de junio de 2026). Oficial del W3C. **Abierta.**
- **S63** GitHub `bivysh/bivy` PR #960 y `gio-del/sumisura` issue #186: Atajo de iOS como sustituto de Share Target. Proyectos independientes. **Solo resumen.**
- **S64** `mdn/content`, `files/en-us/web/html/reference/global_attributes/inputmode/index.md`, en crudo. Documentación de MDN. **Abierta.**
- **S65** GitHub `home-assistant/frontend` issue #28521, «Decimal input not working on iOS when locale uses comma». Proyecto grande; caso real. **Abierta.**
- **S66** Card, Moran y Newell (1980), «The keystroke-level model for user performance time with interactive systems», Communications of the ACM. Paper original. **No abierto** (ACM bloqueado).
- **S67** Kieras, «Using the Keystroke-Level Model to Estimate Execution Times» (Michigan) y páginas de cursos (Michigan Tech, Auckland, usabilitybok.org) con la tabla de operadores. Material docente. **Solo resumen** (PDF bloqueados).
- **S68** El Financiero, «Población tiene una pobre educación financiera y escaso control presupuestario» (encuesta SUGEF 2019–2020). Prensa citando a la SUGEF. **Abierta.**
- **S69** Epstein y otros (2016), «Beyond Abandonment to Next Steps», CHI. Paper académico. **Solo resumen** (ACM, eScholarship y Semantic Scholar bloqueados).
- **S70** Cordeiro y otros (2015), «Barriers and Negative Nudges», CHI. Paper académico. **Solo resumen** (UW y PubMed bloqueados).
- **S71** Kaye y otros (2014), «Money Talks: Tracking Personal Finances», CHI. Paper académico. **Solo resumen.**
- **S72** GitHub `Nautilus-Techlabs/expense_tracker` issue #9 y blogs de apps de gastos (pocketclear, tefteri). Fuentes sin respaldo; cifras «de la industria» sin origen. **Solo resumen. No usar.**
- **S73** Foros de desarrolladores de Apple (hilos 724683, 769203) y `andreheck/pwa-camera-test` sobre la cámara en PWA instalada. Reportes de desarrolladores. **Resumen / README abierto sin resultados.**
- **S74** Homecoming, `app/index.html` (líneas 1460 a 1490: `num()`, `field()`, `shPay`, `shExtra`) y `docs/HOMECOMING-v7-SPEC.md`. Código y spec del proyecto. **Abiertos.**

Dominios que el proxy bloqueó y no tuvieron ruta alterna: support.apple.com, apple.com, developer.mozilla.org, developer.chrome.com, chromestatus.com, caniuse.com, whatwebcando.today, web.dev, webkit.org, bugs.webkit.org, wicg.github.io (usé el fuente en GitHub), hacienda.go.cr, atv.hacienda.go.cr, ayuda.baccredomatic.com, mucap.fi.cr, aws.amazon.com, azure.microsoft.com, veryfi.com, faq.veryfi.com, mindee.com, taggun.io, huggingface.co, arxiv.org, alphaxiv.org, en.wikipedia.org, dl.acm.org (403), api.semanticscholar.org, pubmed.ncbi.nlm.nih.gov, escholarship.org, personalinformatics.org, washington.edu, homes.cs.washington.edu, cs.umd.edu, cefns.nau.edu, sciencedirect.com (403), css-tricks.com, html.spec.whatwg.org, data.jsdelivr.com, cdn.jsdelivr.net, unpkg.com, api.github.com (403), news.ycombinator.com, macrumors.com, beebom.com, textora.app, idownloadblog.com, support.google.com, docs.cloud.google.com, labelstud.io, tesseract-ocr.github.io, imagetotable.ai, receiptocr.ai, invoicedataextraction.com, ameliarueda.com, crhoy.com, costaricaconsejos.com, siemprealdia.co, blog.alegra.com, gosocket.net, kmsoftcr.com, smartfacturacr.com, facturelo.com, royrojas.com, banana.ch, firt.dev, pwc.com, medium.com.
