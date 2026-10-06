# S2 · Atajos de iPhone que mandan el aviso al buzón

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S2-atajos-iphone.md): 11 cambios (la última corrección llegó cortada y quedó con [NV]).

6 oct 2026 (`date -u`: 16:40 UTC). Solo investigación: no toca la app, el spec ni el servidor. Marcas: [V] leído en la fuente primaria o comprobado con un prototipo que corrí (digo cuál) · [R] resumen del buscador · [I] inferencia · [NV] no verificado. Diseño para (b): el servidor ve el aviso en tránsito y lo guarda sellado con una llave del teléfono. Al final, qué cambia con (c).

**No comprobado en iPhone.** Lo de Apple es lo que dice la guía, no lo que muestra la pantalla. El prototipo corrió en Node 22 y Chromium 141, no en Safari.

## Resumen en 8 líneas

1. La guía de Apple confirma: «Correo», «Mensaje» y «Transacción» pueden correr sin preguntar (hay que activarlo); «Obtener contenido de URL» manda JSON con POST; un atajo se reparte por enlace de iCloud con «preguntas de importación» [V guía].
2. La guía **no dice qué entrega cada disparador** (asunto, cuerpo, remitente, comercio, monto). Todo eso es [R] o [NV]. El diseño no puede depender de ello hasta probarlo en el iPhone.
3. «Notificación» (iOS 27) **no está** en la lista de automatizaciones que corren solas [V guía]: puede pedir un toque por aviso [I].
4. La automatización se arma a mano salvo prueba en contra. La guía dice que en iOS 27 va dentro del atajo y que al sincronizar llega apagada [V]; un proyecto real dice que ninguna app, enlace ni archivo puede crearla [V terceros]; un resumen dice lo contrario [R].
5. Configuración de una vez: unos 26 (iOS 27) a 29 (iOS 26) toques con Mensaje, unos 31 con Correo, en 3 apps y 2 escrituras [I, conteo mío sobre la guía]; unos 15 si viaja armada [NV].
6. El código se le pone al atajo sin escribirlo: pregunta de importación (pegar) o enlace `shortcuts://run-shortcut?…&text=` [V guía; un proyecto real lo usa así]. Un QR no calza: el código está en la misma pantalla.
7. Prototipo del buzón con sellado: 28 pruebas pasan, 2 mutaciones las rompen; Node sella, Chromium abre con la llave derivada de una semilla; con otra llave no abre [V prototipo]. Pero rechaza correos de 9 KB, no rota ni borra el buzón, y su filtro tiene huecos (§4, §5, §6).
8. Fruto seguro en iPhone: ninguno de los cuatro disparadores. Lo es «¿Ya pagaste?» el día del vencimiento (A5, camino 1).

## 1. Qué hace cada disparador (según la guía)

Leí las 95 páginas del índice de la guía de Atajos (119 archivos con variantes; iOS 27, inglés), las páginas en español (iOS 26; la traducción de iOS 27 no está al día) y la sesión WWDC26 310.

| Disparador | Filtros [V guía] | Desde | Corre sin preguntar |
|---|---|---|---|
| «Correo» | Remitente, «El asunto contiene», Cuenta, Destinatario. **No filtra por el cuerpo.** Con varios filtros deben cumplirse todos | Guía de iOS 26 y 27 | Está en la lista [V] |
| «Mensaje» | Remitente, «El mensaje contiene» (una frase) | Igual | Está en la lista [V] |
| «Transacción» («Wallet» desde iOS 26 [R]) | Solo la tarjeta, «cuando use sin contacto» | Guía de iOS 17 [V] | Está en la lista [V] |
| «Notificación» | App y filtro por mensaje, subtítulo o título | Solo guía de iOS 27 | **No está en la lista** [V]. Pide confirmar cada vez, o la lista está vieja (nombra «Do Not Disturb») [I] |

**Para correr sin preguntar:** iOS 26, apagar «Preguntar antes de ejecutar» y tocar «No preguntar»; iOS 27, Editar → Privacidad → «Allow Running When Locked» [V guía].

**Qué entrega cada uno al atajo: la guía no lo dice.** «Shortcut Input» solo aparece en «Variable types», como «applicable for shortcuts that are set to run in another app» [V: busqué en las 119 páginas]. Lo que hay:
- Correo: un archivo cuyo nombre es el asunto y cuyo contenido es el correo, HTML o texto [R, foros]. El remitente: [NV].
- Mensaje: el texto del SMS [R; `archesterr/smsledger` lo manda como `sms=Shortcut Input`, V terceros]. Remitente aparte: [NV].
- Transacción: Tarjeta, Comercio, Monto, Nombre [R]. Moneda: [NV].
- Notificación: una variable con cuerpo y fecha [R]. WWDC26 310 solo pide notificaciones «concisas» para poder filtrarlas [V]; su resumen la llama «iOS 26», la guía dice iOS 27 [V, inconsistencia de Apple].

**¿Sirve Gmail para «Correo»?** El filtro «Cuenta» elige una cuenta [V guía]; la guía no dice de qué app. [I] mira el correo de la app Mail de Apple, no el de la app de Gmail. Y Gmail dentro de Mail usa «Obtener» (15 minutos en el mejor caso), no push [R, Apple Community, 9to5Mac]. Eso rompe el «menos de un minuto» de la ley (A4, art. 18): el aviso al buzón saldría minutos después [I].

## 2. «Obtener contenido de URL» dentro de una automatización

- Con POST aparece «Request Body»: JSON, Form o Archivo [V guía, «Request your first API»]. El encabezado `Authorization`: la guía no lo cita [NV guía; V terceros: smsledger lo usa].
- **¿Corre sin pedir permiso?** La guía dice dos cosas. (1) Algunas automatizaciones personales corren sin preguntar (arriba). (2) La nota exacta: **«You also may need to set individual actions to run automatically»** [V; en español, «también es posible que tengas que establecer acciones individuales para que se ejecuten automáticamente»]. **No dice cuáles acciones**; ninguna se nombra [V: grep en las 119 páginas].
- El diálogo de Privacidad ofrece «Allow Once, Always Allow, Don't Allow» y con «Always Allow» no vuelve [V guía]. Si el POST a un dominio nuevo lo dispara: [NV].
- Entonces el diseño lo cubre con **un paso de prueba con la persona presente**: «Probar» lanza el atajo (`run-shortcut`), la persona toca «Siempre permitir» si sale, y la app se pone en verde cuando llega el aviso de prueba. Un proyecto real hace lo mismo [V terceross]. **Límite:** `run-shortcut` corre el atajo a mano, no la automatización: comprueba el atajo y el permiso del POST, no el disparador ni que corra con el teléfono bloqueado. Ese aviso va con fuente «prueba», guardada sin filtro y con tope 1; hoy un aviso de prueba sin monto sale 202 con `guardado:false` y nunca llega a la app [V prototipo, `ataque.mjs`]; la fuente «prueba» falta [NV: falta en el prototipo]. La automatización queda sin comprobar hasta el primer aviso real; la app avisa si en N días no llega nada [I].

## 3. Cómo llega el atajo, con una configuración

**Repartirlo.** Enlace de iCloud: quien lo toca ve una descripción y «Get Shortcut» lo agrega [V guía, «Share shortcuts»]. En Safari puede salir un botón «Open» para pasar a Atajos [V guía, flujo de «Stop sharing»]: un toque más. Los atajos que llegan de contactos (AirDrop, Mensajes) son «untrusted» y piden «Private Sharing» [V guía]; el enlace de iCloud no se menciona ahí [I: no hace falta]. Un archivo `.shortcut` solo importa si está firmado por un Apple ID; lo firma quien lo publica, una vez, con una Mac o un iPhone, y reparte el enlace [V terceros, smsledger].

**Poner el código sin escribirlo:**

| Opción | Cómo | Toques | Fuente |
|---|---|---|---|
| A. Pregunta de importación | La app copia el código al tocar «Instalar»; una pregunta «Pegá tu código» lo pide la primera vez que corre el atajo | Campo + «Pegar» = 2 | La guía en español: las preguntas de importación «aparecen cuando el destinatario ejecuta el atajo» [V]; por eso la primera ejecución es «Probar», con la persona presente (fila 7–9). Que salgan también al importar y que admitan el campo URL: [NV] |
| B. `shortcuts://run-shortcut` | «Conectar» abre `shortcuts://run-shortcut?name=…&input=text&text=<código>`; el atajo lo guarda | «Conectar» + «Abrir» + volver = 3 | Esquema: V guía. Guardar en archivo, desde una web app: V terceros. «Storage» de iOS 27: V WWDC26 310; que viaje en un enlace: [NV] |
| C. QR | — | — | **No calza**: sirve si la cámara apunta a otra pantalla; el código está en el mismo teléfono [I] |

**Recomendación [I]:** A; B de respaldo si A no sale al importar.

**El código.** 64 hex: 32 de buzón y 32 de token de escritura, El buzón (32) va en la dirección `https://<sitio>/api/aviso/<id>` y el token de escritura (32) en `Authorization: Bearer`, como `boveda.mjs` (línea 56) y smsledger (README, línea 187; sus registros guardan rutas sin tokens, línea 85) [V terceross]. Con el token en la ruta quedaría en los registros de acceso (qué registra Netlify: [NV]) y quien lo tenga podría llenar el buzón hasta el tope (429) y tapar los avisos reales. **El prototipo todavía lo lleva en la ruta** [V prototipo]; pasarlo al encabezado falta [NV]. Volver a la ruta solo si el encabezado no funciona en el iPhone, sabiendo que el token queda en registros. El servidor guarda solo el SHA-256 del token. El token del atajo **solo escribe**; la app lleva otro, de lectura, que el atajo nunca ve [V prototipo; mismo patrón en smsledger, V terceross].

**¿La automatización viaja en el enlace?** Tres respuestas distintas: la guía de iOS 27 (va dentro del atajo; «will sync to other devices with the automation disabled»; «Personal automation shortcuts are disabled by default during sync») habla de sincronizar entre aparatos tuyos, no de compartir [V]; smsledger (dice cubrir iOS 26–28) afirma que ninguna app, enlace ni archivo la crea [V terceros]; un resumen dice que llega apagada y se prende con un interruptor [R, Beard.fm, no lo leí]. **Hay que probarlo.** Diseño con lo peor: la persona la arma.

**«Atajos no confiables»:** en la guía de iOS 27 no hay un interruptor para atajos de iCloud; hay «Private Sharing» (contactos) y «Allow Running Scripts» (solo con JavaScript, que este atajo no lleva) [V guía].

### Los toques, de «tocá este enlace» a «listo» (disparador «Mensaje»)

Cada toque cuenta uno, escribir cuenta uno. Total [I]: conteo mío sobre pasos de la guía, no probado.

| # | Dónde | Paso | Marca |
|---|---|---|---|
| 0 | Homecoming | Ajustes → «Pagos que llegan solos» → «Activar» (3, antes del enlace) | [I] diseño nuestro |
| 1 | Homecoming | «Instalar el atajo» (enlace; copia el código) | [V guía] |
| 2 | Safari | «Abrir» en Atajos, si lo pide | [V guía]; siempre: [NV] |
| 3 | Atajos | «Obtener atajo» | [V guía] |
| 4–5 | Atajos | Pregunta «Pegá tu código» (si sale al importar; si no, sale en «Probar»): campo, «Pegar» | [V guía: sale al correr]; al importar [NV] |
| 6 | Atajos | «Agregar atajo» | [NV nombre exacto] |
| 7–9 | Homecoming | «Probar» → «Abrir» → «Siempre permitir»: **primera ejecución, con la persona presente y antes de armar la automatización**; ahí salen las preguntas de importación [V guía en español: «aparecen cuando el destinatario ejecuta el atajo»]. Que salgan también al importar: [NV] | [V esquema]; diálogo [NV] |
| 10 | Atajos | Volver a Atajos desde Homecoming | [I] |
| 11–14 | Atajos iOS 26 | Automatización → «+» → «Crear automatización personal» → «Mensaje» | [V guía en español] |
| 15–17 | Atajos | «Remitente»: tocar, elegir contacto o escribir el número | [V guía] |
| 18–19 | Atajos | «El mensaje contiene»: tocar, escribir una frase | [V guía] |
| 20–22 | Atajos | «Siguiente» → atajo existente → elegir el atajo | [V guía] |
| 23–24 | Atajos | Apagar «Preguntar antes de ejecutar» → «No preguntar» | [V guía iOS 26] |
| 25–26 | Atajos | «Siguiente» → «Listo» (2 toques) | [V guía] |
| 27 | Atajos → Homecoming | Volver a Homecoming | [I] |

**Unos 29 toques** (iOS 26: la tabla suma 27 más los 3 de Ajustes, con el «Probar» contado una vez y el regreso), 2 escrituras, 3 apps. En iOS 27 la guía arma la automatización dentro del atajo (abrir → Editar → Automatización → disparador → Privacidad → «Allow Running When Locked») [V guía]: **unos 26** con Mensaje. Si viniera armada en el enlace [NV]: **unos 15**. Correo agrega elegir la cuenta (2): **unos 31** (iOS 26) y **28** (iOS 27); Wallet, elegir la tarjeta (2); Notificación, elegir la app (2). Si hay push, suma el permiso de notificaciones (1–2) [I].

Es mucho para el barbero. Dos recortes: dejar el remitente vacío y filtrar solo por una frase (3 toques menos, entra más ruido: §5), y una guía dentro de la app, un paso por pantalla, como en el respaldo (6j) [I].

## 4. Qué manda el atajo

```
POST https://<sitio>/api/aviso/<id de 32 hex>
Authorization: Bearer <token de escritura, 32 hex>
Content-Type: application/json
{ "fuente": "sms" | "correo" | "wallet", "texto": "<Shortcut Input>",
  "remitente": "<si el atajo lo puede dar>", "hora": "<fecha actual, ISO>",
  "comercio": "…", "monto": "…" }          ← los dos últimos, solo en «wallet»
```

- Mínimo: token (en el encabezado), texto, remitente, hora. Wallet manda campos sueltos; los otros, texto libre que la app lee por banco (A4: BAC `CRC 22,000.00`, `5.000,00 CRC`, `4,000.00 Colones`).
- «Obtener contenido de URL» arma el JSON con variables [V guía]. Cómo pasa el archivo del correo a texto: [NV]; puede hacer falta una acción de HTML a texto.
- Los correos de bancos son HTML y pesan más de 8 KB. **El prototipo los rechaza**: el 413 corre antes de recortar, y un correo HTML inventado de 9 370 caracteres con «Monto: CRC 22,000.00» da 413 y no se guarda [V prototipo, `ataque.mjs` del escéptico]. Hoy el camino Correo pierde todo aviso grande. Arreglos posibles [NV: ninguno está en el prototipo]: subir el tope (p. ej. 64 KB), quitar etiquetas y recortar antes de sellar, o pasar de HTML a texto dentro del atajo. Falta una prueba en la que un correo de 9 KB con monto se guarde.
- El atajo no cifra: la guía no menciona cifrado, Base64 ni hash [V: grep]. Corrijo a A5 §5, que lo marcó [V guía]: es [R]. La conclusión no cambia: cierra el servidor.
- Hora y remitente los pone el teléfono: no prueban nada [I].

## 5. Riesgos

**Correo falso «del banco».** El filtro compara la dirección que dice el correo, que se falsifica [I]. Lo que logra un correo falso: una tarjeta en «Por confirmar». No cambia el plan ni mueve saldos [I]. Defensas:
1. La app muestra el texto como llegó, con `esc()`, sin enlaces que salgan de él (regla 6) [I].
2. «De: {remitente}» y el monto grande; la persona decide [I].
3. Tope de 200 avisos por buzón y vencimiento a 14 días [V prototipo: 429 y descarte].
4. El token de escritura se rotaría desde la app («Apagar») y el servidor dejaría de aceptarlo [NV: falta en el prototipo]. En `buzon.mjs` no hay ruta para rotar ni para borrar: un segundo `PUT` da 409, el token viejo sigue dando 201 y `DELETE /api/buzon/<id>` da 405 [V prototipo, `ataque.mjs` del escéptico]. Falta un `PUT` autenticado con el token de lectura que cambie la clave pública y el token de escritura, y un `DELETE` del buzón entero, con una prueba en la que el token viejo dé 401.

**Códigos de seguridad (OTP).** Lo que llega al servidor ya salió del teléfono: la barrera que importa es la primera. Capas:
1. Disparador: «El mensaje contiene» admite **una** frase y es de «contiene» [V guía]: sirve para incluir (p. ej. `SINPE`), no para excluir [I].
2. Dentro del atajo, antes del POST: un «Si» con condición «contiene» y «Cualquiera» (código, clave, token, PIN, verificación) → detener [V guía: condiciones de texto y Any/All]. Un proyecto real vio que **iOS 27 borra el valor de la condición al importar** («Please choose a value for each parameter») y lo resolvió con «Coincidir texto» [V terceros, README y `shortcut.py`]. La guía de Apple no lo dice. Probarlo con nuestro atajo: [NV].
3. Servidor, antes de sellar: descartar si trae palabras de código o **si no trae una moneda junto a un número**; no guardar ni anotar el texto [V prototipo: 202 «no guardado» con código sin monto, con monto y con publicidad]. **Es un ejemplo con huecos en los dos sentidos** [V prototipo, textos inventados, `ataque.mjs` del escéptico]: «Ingrese 482913 para autorizar la compra … USD 15.00» y «Su número temporal es 482913 … ₡15.000» pasan y se guardan; un SINPE con «Código de referencia» y un pago con «Verificación de saldo» se botan. Y el código ya salió del teléfono. Faltan esos cuatro casos en las pruebas [NV].
4. Que el servidor no escriba el cuerpo en registros: [I]; qué registra Netlify: [NV], docs bloqueadas.
- **Lo que no se cierra:** si el atajo falla en 1 y 2, el código salió del teléfono hacia nuestro servidor antes de que lo tire. Con (a) eso no pasa. Es el costo real de (b) y (c) [I]. Y la persona puede editar o romper el atajo.
- Sin muestras reales de SMS ticos (A4), las listas de palabras son un borrador; las pruebas usan textos inventados [V prototipo].

**Sin internet.** Con la red caída el POST falla y el atajo se detiene. Si Atajos avisa o calla: [NV]. Un proyecto real lo resuelve con una cola de archivo y una automatización de hora [V terceros]; sumaría ~8 toques. **No lo recomiendo para empezar [I]:** el pago perdido lo recoge «¿Ya pagaste?» el día del vencimiento (A5, camino 1). Variante para después: guardar el aviso en un archivo antes de mandar y mandar lo pendiente con el siguiente aviso, sin automatización nueva [I, no probada]; el servidor ignoraría repetidos (misma hora y texto) [falta en el prototipo].

## 6. Prototipo del buzón con sellado (para (b))

Archivos (no están en el repo): `…/scratchpad/servidor-proto/S2/proto/{buzon.mjs,test.mjs,navegador.py}`. Corre con `node test.mjs` y `python3 navegador.py` (con `CHROME`).

**Diseño [V prototipo].** La app tiene una semilla de 32 bytes (en producción, HKDF de la clave de rescate, como ya hace 6j; **supuesto: el buzón exige el respaldo encendido**, porque ese respaldo es opcional y se apaga; sin respaldo hace falta una semilla propia guardada en el teléfono. En pareja, dos teléfonos con la misma clave de rescate sacan la misma llave y uno recoge y borra los avisos del otro: ¿buzón propio o compartido? lo decide Wilmer) y de ella sale un par X25519: Node y Chromium obtienen la misma clave pública desde la misma semilla. `PUT /api/buzon/<id>` registra la clave pública y los SHA-256 de los dos tokens. El atajo hace `POST /api/aviso/<id+token>` (el prototipo lleva el token en la ruta; el diseño lo pasa al encabezado); el servidor revisa el token, filtra, trunca y **sella** (X25519 efímera + HKDF-SHA256 + AES-GCM-256, con el id del buzón como dato asociado) y guarda `{epk, iv, ct}`. La app hace `GET /api/buzon/<id>` con el token de lectura, abre con su llave y `DELETE` lo recogido.

**28 pruebas pasan. Las que tienen que fallar:**

| Caso | Resultado |
|---|---|
| Token de escritura equivocado; buzón inexistente; leer con el token de escritura; leer sin token | 401 |
| Código de seguridad (sin monto y con monto) y publicidad | 202, no se guarda |
| Cuerpo de 9 KB / que no es JSON / fuente desconocida | 413 / 400 / 400. **El 413 de 9 KB es un defecto para el correo de banco** (§4), no una virtud |
| Registrar dos veces el mismo buzón | 409 |
| Buzón lleno (tope 5 en la prueba; 200 en el diseño) | 429 |
| Lo guardado contiene «SINPE», el monto o el comercio | No |
| Abrir con la llave de otro teléfono | **No abre** (`OperationError` en Chromium) |
| Sobre con un byte alterado; el mismo sobre como de otro buzón | No abre |
| No recogido en 14 días | Se descarta |

**Las pruebas pueden fallar.** La primera corrida falló por un error mío en la ruta (404 en vez de 204) y lo arreglé. Dos mutaciones del servidor (guardar el texto en claro junto al sobre; quitar el filtro de códigos) hacen fallar la prueba que corresponde [V]. Las pruebas las escribí yo: la regla 12 pide revisión independiente.

**No prueba:** Safari (X25519 en WebCrypto: Safari 17 en MDN, iOS figura como «mirror» de Safari [V MDN browser-compat-data]; no lo corrí en iOS; un iPhone con iOS anterior al 17 no la tendría [I]); Netlify real; que Atajos mande exactamente ese JSON; la derivación de la semilla dentro de `index.html`. Respaldo si X25519 falla en un iOS: ECDH P-256 con el par guardado dentro del paquete cerrado de 6j [I]. El prototipo no corrió P-256 [NV]; la corrección del escéptico sobre este punto llegó cortada, y dejo esta frase con [NV].

## 7. Qué cambia con (c)

El atajo es **idéntico** en (a), (b) y (c): no cifra y manda lo mismo. Cambia el servidor y la promesa:
- (c) quita el par de llaves, el registro de clave pública, el sellado y la apertura: la mitad del prototipo (unas 40 líneas más derivar la semilla) [I].
- (c) deja al servidor **leer los bancos por la persona**: el lector por banco (A4: «cambian sin avisar») se corrige sin nueva versión de la app, y un push puede llevar el monto. Con (b) lo lee la app y un cambio de formato espera a una versión [I].
- (c) guarda texto en claro hasta que la app lo recoge: un descuido de registro o de copia lo expone. Con (b) lo guardado no se abre sin la llave del teléfono [V prototipo].
- «Sacar a los otros teléfonos» y «Borrar mi copia» (6j) tienen que rotar o borrar también el buzón; si no, la clave pública vieja queda sin forma de volver a registrarse y quien tenía la clave vieja sigue pudiendo abrir. Va al spec antes que al código (regla 1).
- En ambos el servidor ve el aviso al llegar. «Nosotros no la podemos abrir» (6j) deja de valer para el buzón; va al spec antes que al código (regla 1).

## 8. Tabla final por disparador

Toques por pago: abrir la app (1) y «Anotar» en «Por confirmar» (2); +1 si hay que elegir la deuda [I]. Con un push después sigue siendo 2. Menos que «Pegar» (3–4, A2).

| Disparador | Qué captura en Costa Rica | Configuración (una vez) | Toques por pago | Fruto seguro |
|---|---|---|---|---|
| **Correo** | Compras de BAC, un correo por cada una [V A4, 41 correos]; pago de tarjeta de BAC desde `alerta@baccredomatic.com` [V A4]; SINPE de BAC y BCR [V código de terceros]; el Popular avisa SINPE **solo** por correo [V A4] | Cuenta del banco en **Mail de Apple** [I]; atajo + automatización; ~31 toques | 2 (3) | **Medio.** Gmail llega tarde [R]; HTML grande; remitente falsificable |
| **Mensaje (SMS)** | SINPE Móvil: la ley pide SMS y correo a ambos lados (art. 100 e) [V A4]; BAC desde 7070-1222 [R]; BN con remitente «BNCR» [V A4]; Popular crédito [V A4] | Atajo + automatización con remitente y frase; ~29 | 2 (3) | **Medio.** Cero muestras reales de SMS ticos [V A4]; el de más riesgo de OTP |
| **Transacción / Wallet** | **Solo compras con Apple Pay** («sin contacto») [V guía]; 13 entidades con Apple Pay en CR [V Apple 109524]. **No son pagos de deuda**: sirven para «Tu mes» (6l) | Atajo + automatización con tarjeta; ~24 | 2 (3) | **Bajo** para deudas. Comercio y monto: [R]; se vence esperando el dato [V A2, foro 765516] |
| **Notificación** (iOS 27) | Lo que muestre la app del banco [I]: BAC dice dar push por transacción [R A4]; BN 98.1 «notificaciones de transacciones» [V A4]; SINPE [NV] | Atajo + automatización con app y filtro; ~24 | 2 (3), +1 por aviso si pide confirmar [I] | **Desconocido.** Solo iOS 27; la guía no la lista como automática |

**Orden que me sale [I]:** primero «¿Ya pagaste?» (A5, camino 1): fruto seguro, cero configuración. Después, si Wilmer abre el buzón: **SMS** (lo que la ley hace obligatorio para SINPE, sin Mail ni retraso de Gmail) con las barreras de §5, y **correo** si la prueba de su teléfono muestra un correo por cada pago. Wallet y notificación, no para deudas.

## Lo que no se sabe

- Qué entrega cada disparador al atajo. [NV]
- Si «Obtener contenido de URL» pide permiso y cuándo; qué acciones hay que poner «a correr solas». [NV]
- Si la automatización viaja en el enlace de iCloud (§3). [NV]
- Si las preguntas de importación salen también al importar (la guía dice que salen al correr el atajo) y admiten el campo URL; qué hace iOS 27 con las condiciones del «Si» en nuestro atajo. [NV]
- Si Mail de Apple dispara con cuentas de Gmail y cuánto tarda. [NV; R: 15 min]
- Qué iOS tiene Wilmer (A2 §1: no está anotado). «Notificación» pide iOS 27.
- Si iOS abre `shortcuts://` desde la web app instalada sin pedir nada. [NV; V terceros lo usa así]
- Qué registra Netlify de una petición y cuánto cuesta cada aviso. [NV, docs bloqueadas]

## Decisiones para Wilmer

1. **(b) o (c).** El atajo no cambia. (b) cuesta más código y protege lo guardado; (c) deja leer los bancos desde el servidor. Recomiendo (b) [I].
2. **Prueba de 15 minutos en tu iPhone** que cierra casi todo lo [NV]: un atajo con disparador «Mensaje» y «Mostrar notificación» con el texto de entrada; compartilo por enlace de iCloud, abrilo, y mirá si trae la automatización y si sale la pregunta de importación. Después, un POST a un enlace de prueba nuestro, no al que usás.
3. **¿Aceptás unos 26–31 toques una vez**, con guía paso a paso en la app? Si no, el buzón del iPhone queda fuera y quedan «¿Ya pagaste?» y «Pegar».
4. **Qué disparador primero**, SMS o correo: depende de qué avisa tu banco por cada pago (A5 §6, prueba 1).
5. **Texto de la promesa** del buzón: reescribir lo que 6j dice de «nosotros no la podemos abrir» y qué decimos de los códigos de seguridad.

## Fuentes evaluadas

1. **Guía de uso de Atajos** (support.apple.com/guide/shortcuts). Primaria. 95 páginas del índice (119 archivos con variantes) en inglés (iOS 27) y páginas en español (iOS 26). Dice cómo se usa, no qué lleva cada disparador; puede ir atrás de la pantalla.
2. **WWDC26, sesión 310** (developer.apple.com). Primaria. Habla a desarrolladores; no dice qué entrega el disparador de notificación.
3. **README y `ledger/shortcut.py` de `archesterr/smsledger`** (raw.githubusercontent.com). Proyecto personal de un solo autor, con iPhone iOS 26–28 [según su README]; el único que hace en serio lo que queremos. Su afirmación sobre las automatizaciones puede ir atrás de iOS 27.
4. **MDN browser-compat-data** (raw.githubusercontent.com). Primaria para X25519; iOS es «mirror» de Safari de escritorio.
5. **Prototipo propio** (Node 22, Chromium 141). Prueba el buzón, no iOS.
6. **WebSearch.** [R]: qué entrega cada disparador, «Wallet» desde iOS 26, Gmail con «Obtener» en Mail, «Always Allow». Aparecieron Apple Community, Automators Talk, 9to5Mac, Beard.fm, MacStories; algunas venden apps.
7. **A2, A2-apple-verificado, A4, A5, spec 6j y `servidor/boveda.mjs`.** Internos; citados, no repetidos.

## Hosts bloqueados

`dev.to` (reenvío de SMS), `talk.automators.fm` (contenido del correo), `www.macstories.net`, `wiki.beard.fm`, `grahamhaley.co.uk` (iOS 27 y Wallet). Bloqueados de antemano y no tocados: `docs.netlify.com`, `netlify.com` (por eso registros y costo de Netlify quedan [NV]). No los rodeé.

## Cómo llegué aquí

- **Supuse:** que el toque de confirmar sigue; que el sellado (b) usa una semilla derivada de la clave de rescate (por tanto el buzón exige el respaldo encendido); que el barbero no escribe 64 caracteres; que la guía en inglés de iOS 27 es la vigente.
- **Pesé más:** la guía de Apple y smsledger, el único proyecto que hace en serio lo que queremos con un iPhone (firma, token de solo escritura, OTP, conexión). Desconfié de los resúmenes del buscador.
- **Dudas:** nada de lo que entrega un disparador está en la guía; la automatización «viajera» tiene tres respuestas; el permiso del POST es lo que más pesa y no tiene fuente.
- **Sesgos:** me gusta lo que puedo probar, y el prototipo ocupó más espacio del que pesa en la decisión, que depende de los toques y de lo que no se sabe. Las pruebas las escribí yo; falta revisión independiente. Mi conocimiento llega a junio de 2026: de iOS 27 sé lo que leí hoy.
