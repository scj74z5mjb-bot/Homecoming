# V1 · Veredicto del escéptico sobre R1-captura.md (frente 1: captura de gastos)

Fecha: 2026-09-28. Método: prioricé lo que la sección 6e9 del spec usa o cita, y los «verificado» que deciden algo. Abrí fuentes con `leer.py`, medí paquetes con `npm pack` y probé la expresión regular con Node. GitHub (issues), arXiv, Apple, Hacienda, bugs.webkit.org, jsDelivr y StatCounter no abrieron desde este contenedor; lo que depende de ellos queda como «no pude verificar» o se apoya en el resumen del buscador (lo digo en cada caso).

## Lo que la 6e9 usa del frente 1

| # | Afirmación (R1 / spec) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Tesseract.js «suma ~4,2 MB» | **Refutada en el detalle; el orden de magnitud se sostiene** | Medí con `npm pack`: tesseract.min.js 62.961 B, worker.min.js 111.307 B, simd-lstm.wasm 2.871.377 B, cargador 124.752 B (igual que R1). Pero R1 suma el `.wasm` sin comprimir con el idioma comprimido, y usa el modelo «fast», que **no** es el que baja Tesseract.js 7 por defecto: el código (`src/worker-script/index.js`) baja `@tesseract.js-data/spa/4.0.0_best_int` (2.100.190 B en .gz, medido), o `4.0.0` (8.362.819 B) si no se pide solo LSTM, y lo baja **de cdn.jsdelivr.net** si no se configura `langPath`; el núcleo también sale de jsDelivr por defecto (`getCore.js`). Con compresión en el camino (.wasm gz = 1.060.249 B): ≈ 3,4 MB. Sin compresión: ≈ 5,3 MB. Dentro de un solo `index.html` en base64: +33 %. Frase correcta: «3 a 5 MB». |
| 2 | Tesseract.js «ha fallado en iPhone» | **Confirmada como historia, no como hecho actual** | El resumen del buscador confirma el título del issue #823 (v4.1.1–4.1.2, «WebAssembly.Module doesn't parse», iPhone X/XR/12). Es de 2023 y de la versión 4; no encontré prueba de que la 7.0.0 falle hoy. No pude abrir el issue (GitHub bloqueado). |
| 3 | PaddleOCR «~29 MB» | **Confirmada sin comprimir; se exagera la descarga** | Medí: ort-wasm-simd-threaded.wasm 14.239.897 B (3.678.398 B en gz), modelo latino 9,7 MB en la lista oficial de PaddleOCR (abierta en raw). Descarga real ≈ 18 MB con compresión. Sigue siendo inviable; la conclusión no cambia. |
| 4 | OCR abierto «acierta cerca de la mitad en recibos térmicos» | **Refutada** | La única cifra es DocOCR-Eval (arXiv 2607.16203): el paper existe (mayo 2026), pero no lo pude abrir. El resumen del buscador dice que el 0,38 de Tesseract y el 0,56 de Google Vision en SROIE son **ANLS** (similitud de texto normalizada), no «campos acertados». SROIE son recibos **escaneados** en inglés, no fotos de teléfono de recibos ticos. Tesseract (0,38) tampoco es «cerca de la mitad». R1 convirtió un puntaje de similitud en «acierta el campo poco más de la mitad de las veces»: eso no se sigue. El otro dato (EasyOCR CER 0,28) viene de un blog de una empresa que vende extracción. |
| 5 | OCR en la nube: la foto sale del teléfono y hace falta servidor o llave expuesta | **Confirmada** | Precio de Cloud Vision abierto en la página oficial: 1.000 gratis, US$1,50 y US$0,60 por 1.000. Lo de la llave es consecuencia técnica directa. |
| 6 | Live Text / Lens «sirven para copiar y pegar, sin código» (iOS 15+, A12+, español) | **No pude verificar** (Apple bloqueado) | Coincide con lo que sé y con tres fuentes secundarias de R1; no lo subo a verificado. «Escanear texto» desde el teclado dentro de un campo de la PWA instalada: sin ninguna fuente. |
| 7 | SINPE Móvil «más de 2 millones de pagos al día según el BCCR» | **Confirmada con matiz de palabra** | Teletica (abierta): «promedio ligeramente superior a los 2 millones de transacciones diarias», dicho por Francisco Carvajal, director del SINPE; ₡11,19 billones y 678,8 millones de operaciones del 1 ene al 10 dic 2025; ₡16.000 promedio; 4,5 millones de cuentas activas. La fuente dice «transacciones», no «pagos» (incluye transferencias entre personas). |
| 8 | El banco tiene que notificar cada SINPE en menos de un minuto | **Confirmada (fuente de prensa, 2021)** | Teletica, 23 ago 2021 (abierta): «toda transacción realizada por SINPE Móvil debe ser notificada, en menos de un minuto… por mensaje de texto o… correo». El reglamento del BCCR no abrió (404). |
| 9 | «Anotar un gasto» en 6–10 segundos | **Refutada como dato; vale solo como meta** | Es una estimación con KLM (1980, escritorio y ratón), que el mismo R1 dice no poder prometer. El spec la presenta como hecho del producto. Hay modelos para pantalla táctil (por ejemplo, Touch-Level Model, Rice y Lartigue 2014) que R1 no usó. Hay que medirlo con 5 personas. |
| 10 | Botón «Pegar» que entiende el mensaje del banco | **Confirmada la API; refutado el bosquejo de extracción** | `navigator.clipboard.readText()`: Safari 13.1, `safari_ios: mirror` (browser-compat-data abierto). Pero la expresión regular de R1, probada en Node, falla en 3 de 4 casos: «Pagaste 35000» → **350**; «Ref 123456789 … CRC 12,500.00» → **123**; «… 28-09-2026 - 14:32 Monto: CRC 3,500.00» → **28**. Toma el primer número que aparece (fechas, referencias) y corta montos sin separador. «colones» va después del monto en español, así que el prefijo nunca lo ve. Falla en silencio con montos plausibles. |
| 11 | «15 mensajes de muestra de 5 bancos» antes de construir | **Confirmada como necesidad** | No hay muestras públicas. Inconsistencia: el LEEME de la investigación dice que es requisito de la «fase 1» y el spec lo pone en la «fase 3». |

## Otros «verificado» que deciden algo

| Afirmación | Veredicto | Evidencia |
|---|---|---|
| SUGEF: 31 % lleva registro; de esos, 40 % «de cabeza»; fecha 2020, no 2021 | **Confirmada, pero vieja e incompleta** | El Financiero, 20 dic 2020 (abierta): 1.200 personas, 2.º semestre 2019 a feb 2020, publicada a fines de nov 2020. Hay una encuesta más nueva que R1 no vio: Capacidades Financieras 2023 (OCF + SUGEF + CAF, 1.170 personas, jun–jul 2023), según Delfino (abierta): **61 % «crea un plan para manejar sus ingresos y gastos»**, 69 % guarda plata para facturas aparte del gasto diario, 60 % anota recibos por vencer. Son preguntas distintas, pero «solo el 31 %» ya no puede ir solo. No pude abrir el PDF original. |
| Web Share Target: Chrome Android 76+, Safari/iOS no | **Confirmada** | browser-compat-data (raw): chrome_android 76; safari false (webkit.org/b/194593); safari_ios mirror. WebKit standards-positions (summary.json): «neutral», concerns security e integration. |
| TextDetector no existe en Safari; BarcodeDetector en Safari 17 tras preferencia | **Confirmada** | browser-compat-data: `TextDetector.json` 404; BarcodeDetector safari 17 con flag «Shape Detection API». WebKit: «support» para Shape Detection, con dudas de duplicación y casos de uso. |
| WebGPU en Safari 26 y Chrome Android 121 | **Confirmada** | browser-compat-data `api/GPU.json`. |
| Datos de idioma: fast 2,19 MB, best 12,9 MB, fast gz 1,08 MB | **Confirmada en bytes** (2.294.433 / 13.570.187 / 1.137.561 B por content-length en raw) | Pero «es lo que Tesseract.js descarga por defecto» es **falso** para la v7 (ver fila 1). |
| Atajo de iOS que abre `https://…/?pegar=TEXTO` como sustituto de Share Target | **Refutada** | En iPhone, «Abrir URL» de Atajos abre Safari, no la app instalada, y la app instalada tiene su propio localStorage, separado del de Safari (bug WebKit 181849 y varias fuentes; solo resumen del buscador, sitios bloqueados). El texto caería en una copia vacía de Homecoming dentro de Safari. Aunque funcionara, es para gente que sabe de Atajos. |
| «Casi todo adulto recibe mensajes de SINPE, y son gastos pequeños tipo hormiga» | **Refutada** | 4,5 millones son cuentas, no personas. El promedio es ₡16.000 por transacción: no es «hormiga». Es inferencia de R1, no dato. |
| Factura electrónica 4.4 obligatoria desde 1 set 2025 | **No pude verificar en primaria** (Hacienda devolvió 400) | Varias secundarias coinciden (Deloitte, Siempre al Día, Gosocket). No lo usa la 6e9. |
| Correos de BAC «Notificación de transacción {COMERCIO} DD-MM-AAAA - HH:MM» | **No pude verificar** (GitHub bloqueado) | No lo usa la 6e9. |

## Contra las restricciones duras

- **Atajo de iOS** (fase 2 de R1): rompe la (3) en la práctica (abre Safari, no la PWA, y el almacenamiento es otro) y la (4) (exige saber de Atajos).
- **XML de Hacienda en iPhone** («Elegir archivo» desde Archivos, cinco pasos): choca con la (4) y la (7).
- **Tesseract.js / PaddleOCR**: por defecto cargan núcleo e idioma de cdn.jsdelivr.net (rompe la 2: sin internet y un solo archivo); si se sirven locales, son archivos aparte o +3–5 MB (+33 % en base64) dentro de `index.html`. R1 ya los descarta.
- **OCR en la nube**: rompe la (1). R1 ya lo descarta.
- **«Anotar un gasto» con categorías** (fase 3): no rompe nada por sí sola, pero es una pregunta y una pantalla nuevas; hay que medirla contra la (7).

## Lo que faltó

1. Encuesta de Capacidades Financieras 2023 (OCF, SUGEF, CAF): más nueva que la de 2020 y con cifras que chocan con «solo el 31 %».
2. Almacenamiento separado entre Safari y la PWA instalada en iOS: cambia qué caminos de «compartir» sirven de verdad.
3. Pegar sin la API del portapapeles: un campo de texto donde la persona mantiene el dedo y toca «Pegar» (gesto nativo) evita `readText()` y su globito extra. R1 no lo comparó.
4. Cuota de Android e iOS en Costa Rica (StatCounter): decide cuánto vale Share Target en Android. No abrió.
5. Modelos de tiempo para pantalla táctil (no solo KLM de escritorio).
6. Automatizaciones de Atajos por «Transacción» de Wallet (iOS 17+): tienen el mismo problema de Safari; no verificado si Apple Pay/Wallet trae montos de bancos ticos.
7. Muestras reales de SMS de SINPE: sigue sin haber; R1 lo dice bien.

## Correcciones concretas a la 6e9

1. «Tesseract.js suma ~4,2 MB y ha fallado en iPhone» → «Tesseract.js suma de 3 a 5 MB y por defecto baja partes de internet; en 2023 falló en iPhone (versión 4)».
2. «PaddleOCR ~29 MB» → «PaddleOCR ~18 MB comprimido (29 MB sin comprimir)».
3. «aciertan cerca de la mitad en recibos térmicos» → quitar. Si se quiere un dato: «en recibos escaneados en inglés, el texto de Tesseract se parece al real un 38 % (ANLS); no hay pruebas con recibos ticos ni con fotos de teléfono».
4. «“Anotar un gasto” en 6–10 segundos» → «“Anotar un gasto” (meta: menos de 10 segundos, estimada; se mide con 5 personas)».
5. «el botón “Pegar” que entiende el mensaje del banco» → agregar: «la lectura del monto se escribe con los 15 mensajes de muestra y se prueba con ellos; si hay más de un número posible, la app pregunta cuál es».
6. «SINPE Móvil mueve más de 2 millones de pagos al día según el BCCR» → «SINPE Móvil registra un poco más de 2 millones de transacciones al día (BCCR, diciembre de 2025)».
7. Fase 3, «cuando haya 15 mensajes de muestra de 5 bancos»: alinear con el LEEME (que dice «fase 1»).
8. En 6e5/§ línea 263, «según SUGEF 2021, solo el 31 % anota ingresos y gastos» → «según la SUGEF (encuesta 2019–2020, publicada en 2020), el 31 % registra ingresos y gastos; en la encuesta OCF–SUGEF–CAF de 2023, el 61 % dice que hace un plan para manejar ingresos y gastos».

## Fuentes que abrí o consulté en esta revisión

- npm: `tesseract.js@7.0.0`, `tesseract.js-core@6.1.2`, `@tesseract.js-data/spa@1.0.0`, `onnxruntime-web@1.30.0` (descargados y medidos; código leído). Oficiales. Abiertos.
- raw.githubusercontent: `mdn/browser-compat-data` (Clipboard, BarcodeDetector, TextDetector 404, GPU, share_target); `WebKit/standards-positions/summary.json`; tamaños de `tessdata_fast`, `tessdata_best`, `naptha/tessdata`; `PaddleOCR/model_list.en.md`. Primarias. Abiertas.
- Google Cloud, Vision pricing. Oficial. Abierta.
- Teletica, «Banco Central prevé un alza del 25 % en SINPE Móvil…» (dic 2025) y «Banco Central alerta sobre estafas con SINPE Móvil» (ago 2021). Prensa citando al BCCR. Abiertas.
- El Financiero, «Población tiene una pobre educación financiera…» (dic 2020). Prensa citando a SUGEF. Abierta.
- Delfino, «1 de cada 4 costarricenses tiene problemas…» (may 2024), sobre la encuesta OCF–SUGEF–CAF 2023. Prensa. Abierta. PDF original no abrió.
- arXiv 2607.16203 (DocOCR-Eval): existe; solo resumen del buscador (métrica ANLS). No abrió.
- GitHub issue naptha/tesseract.js #823: solo título por buscador. No abrió.
- Bug WebKit 181849 y blogs sobre almacenamiento separado Safari/PWA: solo resumen. No abrieron.
