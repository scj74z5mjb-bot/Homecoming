# S1 · El buzón sellado en nuestro servidor

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S1-buzon-sellado.md): 22 cambios. El informe pasa el tope de unas 3 500 palabras y no se recortó en esta pasada.*

6 oct 2026 (UTC; noche del 5 en Costa Rica). Frente S1 de «el app va a tener que tener un servidor». Diseño para la opción (b), prototipo que corre y qué cambia con (c). No se tocó `app/`, `servidor/`, `netlify/`, `pruebas/` ni el spec. Marcas: [V] leído en la fuente o comprobado con un prototipo que corrí (digo cuál) · [R] resumen del buscador · [I] inferencia · [NV] no verificado. **No comprobado en iPhone, en Safari ni en Netlify real.**

## Resumen en 8 líneas

1. **Diseño (b):** el teléfono crea un par de llaves y registra la pública. Dos caminos: el **atajo** hace un POST con un secreto en el encabezado [NV]; el **correo reenviado** no lleva encabezado, el secreto es la dirección (más un secreto Worker→función, ver S3) y ahí también ven el correo Gmail y Cloudflare. El servidor sella el aviso al instante con la pública y guarda solo el sobre. El teléfono lo baja, lo abre, guarda solo lo leído (monto, fecha, comercio, referencia) y recién entonces lo borra del servidor.
2. **Sellado:** ECDH efímero + HKDF-SHA256 + AES-GCM, todo WebCrypto. **P-256 y no X25519:** P-256 anda en cualquier Safari con WebCrypto; X25519 pide Safari 17 [V datos de MDN]. Cuesta 33 bytes más por aviso. El prototipo prueba las dos.
3. **Funciona entre los dos lados** [V corrido hoy en Node 22.22 y Chromium 141]: Node sella y Chromium abre; Chromium sella y un lector hecho con `node:crypto` abre; un servidor HTTP real recibe el POST de un «atajo». 34 pruebas en Node y 27 en Chromium pasan.
4. **Las pruebas pueden fallar y las vi fallar:** la llave equivocada no abre; un byte cambiado no abre (en cada una de ~2.300 posiciones); otro buzón u otro aviso no abre; 7 averías puestas a propósito en el servidor las notó la prueba.
5. **Medidas:** un correo de 2.190 bytes queda en 2.272 sellado (+82), 3.032 caracteres en base64. Sellar 0,7–1,2 ms en Node; abrir 0,16–0,30 ms en Chromium en mi corrida (el escéptico midió 0,11–0,13 ms). Máquina de pruebas, no un iPhone.
6. **Topes:** aviso de hasta 64 KiB, 100 esperando por buzón si llegan de uno en uno (con avisos a la vez se pasa: 119 con 20 [V escéptico]), 14 días de vida. Sin token no se guarda nada. Si se filtra el token de depósito se cambia sin tocar la llave; el de recoger también borra el buzón y cambia el código del atajo (§4).
7. **Con 6j:** no reusar la clave de rescate; una llave y un buzón **por teléfono**. Confirma el teléfono dueño del buzón; lo confirmado entra al plan como cualquier pago. Si no abre la app, los avisos esperan 14 días.
8. **Honesto:** con (b) el servidor **ve el aviso** un instante (TLS termina en Netlify y el texto está en memoria al sellar); (b) protege lo guardado. Con (c) se guarda en claro hasta 14 días. Dejan de ser ciertas tres frases de 6j (§6).

## 1. Diseño con la opción (b)

### 1.1 Llaves

- **Un par por teléfono**, creado en la app (ECDH P-256). La pública cruda (65 bytes) se registra; la privada queda en el teléfono.
- **Dónde guardar la privada:** recomiendo JWK en `localStorage`, junto a la clave de rescate (donde «Borrar todo» ya limpia y `storage.persist()` ya cubre). Ojo: el JWK queda en texto en `localStorage`, así que «no exportable» no protege de nada ahí. Esta recomendación la probé solo en Node, **no en un navegador** [NV]; en Chromium probé IndexedDB. Una copia no exportable en IndexedDB también anda en Chromium (guardar, recargar, abrir: [V `prueba-chromium.py`]), pero en Safari **no está comprobado** y suma una capa de almacenamiento nueva; la ganancia es chica porque la clave de rescate ya está en `localStorage`. La llave cargada desde JWK sin permiso de exportar abre igual y ya no se deja exportar [V Node].
- **P-256 o X25519.** MDN (datos de compatibilidad, hoy): importar ECDH Safari 7, `deriveBits` Safari 11 (HKDF en Safari: [I]; en `SubtleCrypto.json` no hay entrada propia); X25519 Safari 17, Chrome 133, Firefox 130, Node 16.17 [V]. El repo ya había elegido P-256 por lo mismo (`2026-09-29/seguridad-SINTESIS.md`: «X25519 exige iOS 17») [V]. El primer byte del sobre dice cuál se usó, así que pasar a X25519 después no rompe lo viejo.
- **Validación:** el servidor importa la pública al registrar; un punto fuera de la curva o un largo malo da 400 [V]. (X25519 acepta cualquier 32 bytes; solo se mira el largo.)

### 1.2 Formato del sobre

`[1 byte versión][llave efímera pública: 65 (P-256) o 32 (X25519)][texto cifrado + etiqueta GCM de 16]`.

- Llave y nonce salen de `HKDF-SHA256(secreto ECDH, sal = efímera ‖ pública del teléfono, info = "homecoming-buzon-v1|alg")`. Cada sobre usa una efímera nueva: llave y nonce no se repiten.
- **AAD** = `hc-buzon-v1|<id del buzón>|<número del aviso>` (el número lleva la hora). Un sobre copiado a otro buzón o con otro número no abre [V].
- Es una construcción «tipo HPKE», **no es HPKE**: piezas estándar, compuestas y probadas por mí. **Pide revisión de alguien de criptografía** antes de usarla con gente real [I]. Alternativa estándar: `hpke-js` 1.8.0 (con dependencias `@hpke/*`) [V registro de npm]; no la probé y la app es un solo archivo.
- Sin relleno: el tamaño deja adivinar el largo del correo. Se puede redondear a múltiplos de 256 [I].

### 1.3 Rutas

Todas en una función, `manejar(req, tienda, ahora)`, sin depender de Netlify, como `servidor/boveda.mjs`.

| Ruta | Quién | Qué hace |
|---|---|---|
| `PUT /api/buzon/<id>` | el teléfono | Registra `{ver, pub, dep, rec}`; `dep` y `rec` son las **huellas** SHA-256 de dos tokens (el servidor no los ve al registrar). 201, o 409 si el id o el token ya existen. |
| `POST /api/depositar` | atajo, correo reenviado | `Authorization: Bearer <token de depósito>`; cuerpo ≤ 64 KiB. Busca el buzón por la huella, **sella** y guarda. 202. |
| `GET /api/buzon/<id>/avisos` | el teléfono | Hasta 20 sobres `{n, t, s}` y `mas`. No abre nada. |
| `POST /api/buzon/<id>/borrar` | el teléfono | `{n:[…]}`: borra los que ya guardó. Se puede repetir. |
| `GET /api/buzon/<id>` | el teléfono | Pública y cuántos esperan (para saber si el buzón sigue). |
| `PUT /api/buzon/<id>/dep` | el teléfono | Cambia el token de depósito; el viejo deja de servir al instante. |
| `DELETE /api/buzon/<id>` | el teléfono | Borra el buzón y lo que esperaba. |

Prototipo: `buzon.mjs` 114 líneas, `sellado.mjs` 57. `/api/` ya queda fuera de la caché (`app/sw.js` línea 10) [V]: el service worker no se toca.

### 1.4 Identificador y tokens

- **id:** 16 bytes al azar creados por el teléfono. Va en la URL; no es secreto.
- **Token de depósito (`dep`):** 32 bytes al azar. Es **el único secreto que lleva el atajo**. Propongo el encabezado y no la URL (para que no caiga en registros de rutas) [NV]: S2 lo puso en la URL porque la guía de Apple no cita el encabezado. Si va en la URL, entra en el registro de rutas de Netlify (§1.6). Solo permite **agregar** avisos. Un índice `d/<huella>` → id lo hace posible: la configuración única es **un secreto que pegar, dentro de una configuración de unos 26–29 toques** en 3 apps (S2 y su escéptico) [I]. Que existan «preguntas de importación» [V guía, `A2-apple-verificado.md` fila 17] no prueba que sirvan para un encabezado [NV]; armar el atajo es de otro frente.
- **Token de recoger (`rec`):** 32 bytes al azar que el servidor recibe en cada recogida y no guarda (solo la huella). Baja y borra, y también borra el buzón y cambia el código del atajo.
- El servidor guarda solo huellas, como 6j con su contraseña; con 256 bits al azar la huella simple alcanza.
- **Si se filtra `dep`:** «Cambiar código del atajo» (`PUT …/dep`): el viejo da 401, el nuevo 202 [V caso feliz]; no toca llave ni avisos. **Falla conocida (escéptico, probada):** el prototipo no revisa lo que devuelve `set(onlyIfMatch)`: si la escritura falla responde 200 y los dos códigos dan 401; con dos cambios a la vez dan 200 y 200 y solo uno sirve (quedan 2 índices huérfanos). Arreglo: si no se hizo la escritura del registro, borrar `d/<nuevo>` y responder 409. **Si se filtra `rec`:** buzón nuevo y se borra el viejo; con ese token se bajan sobres cerrados, se borran, se borra el buzón y se cambia el código del atajo (el dueño queda en 401 y el atacante deposita [V escéptico]).

### 1.5 Basura, inundación, vencimiento

| Caso | Qué pasa |
|---|---|
| Sin token o con uno malo | 401; no se guarda nada [V] |
| Aviso de 64 KiB / 64 KiB + 1 byte / vacío | entra / 413 / 413. Se mide en bytes (el tope de 6j cuenta caracteres: srv-6) [V] |
| 10 000 avisos con el token bueno | quedan 100 si llegan de uno en uno [V con 103]; con 20 depósitos a la vez quedaron 119 [V escéptico]: el tope no es atómico y el tope real no está probado [NV]. Peor caso por buzón: ≈ 8,7 MB si se cumpliera; con avisos de 2 KB, ≈ 0,3 MB |
| Más de 14 días | no sale y se borra del almacén (se mira el nombre de la clave, que lleva la hora; no se abre nada) [V] |
| Registros falsos en masa | ~250 bytes cada uno; mismo hueco que crear bóvedas en 6j. Mitigar con barrido a 90 días sin uso y límite de peticiones [NV] |
| Inundación sin token | no llena el almacén, pero cada petición es una invocación y los planes de Netlify son por créditos [R]. Sin defensa probada [NV] |

**Por qué «sale el más viejo» y no «rechazar»:** BAC manda un correo por cada compra (A5 §3) y el disparador «Correo» no filtra por el cuerpo (`A2-apple-verificado.md` fila 18): el buzón recibe compras y pagos mezclados. Con rechazo, un teléfono cerrado dos semanas perdería lo más nuevo. [I]

**Cuánto vive un aviso:** 14 días o hasta que el teléfono confirme que lo guardó. Es un número mío, no medido.

### 1.6 Qué registra Netlify de una función

- **Lo mío:** el código no escribe nada en la consola [V: la prueba captura `console.*` y cuenta cero; un mutante que escribe el aviso la hace fallar]. Ni cuerpo, ni encabezados, ni tokens.
- **Lo de Netlify por defecto:** método, ruta, ID de petición y código de respuesta; la IP si pasó por un proxy de confianza; 24 horas de retención en el plan gratis [R buscador; `docs.netlify.com` no abrió]. Que **no** guarde cuerpos ni encabezados: [I], no pude leerlo.
- **Consecuencia:** Si el token va en la URL, Netlify lo registra con la ruta. Netlify ve **cuándo** llega un aviso, el id al recoger y la IP de quien deposita; es lo que 6j ya dice de «cuándo sincronizás». TLS termina en Netlify [I].

### 1.7 Lo que falta para Netlify de verdad

1. **`list(prefijo)`** en la interfaz de la tienda; `boveda.mjs` no la tiene. Adaptador: `const {blobs} = await s.list({prefix}); return blobs.map(b => b.key)` [V forma de la API, README 11.1.3]. Que sea fuerte con `consistency:'strong'`: [NV]. Sumar a srv-1 los casos de cambiar código (escritura fallida y dos cambios a la vez).
2. **srv-1 de la revisión de 6j** (`respaldo-revision-SINTESIS.md`): `@netlify/blobs` 11.1.1 responde `modified:true` ante casi cualquier estado. Aquí sería un 202 con el aviso **perdido** sin que nadie se entere. Mismo arreglo (confirmar con el etag); **va primero**.
3. **Buzones abandonados.** El README de `@netlify/blobs` no menciona vencimiento [V: busqué «ttl» y «expir»]. Mi purga corre al depositar y al recoger; lo abandonado pide un barrido diario (función programada, ~15 líneas; existen, en UTC, tope de 30 s [R]; el README de GitHub que abrí es de la beta de 2021).
4. **Función y tienda aparte** (`netlify/functions/buzon.mjs`, `getStore('buzon')`) para no tocar `sync.mjs`. Que `config.path` acepte una lista: [NV].
5. **Enlace de prueba aparte** (regla 12), nunca el de Wilmer.

## 2. El prototipo

**Dónde:** `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S1/` (no está en el repo).
**Cómo correrlo:** `./correr.sh` (Node 22 y Python con Playwright; `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`). O `node prueba-node.mjs`, `./mutantes.sh`, `python3 prueba-chromium.py`.

Archivos: `sellado.mjs` (el mismo corre en Node y en el navegador), `buzon.mjs`, `muestra.mjs` (correo de 2.000 caracteres con la forma de A4, **datos inventados**), `prueba-node.mjs` (34 pruebas), `mutantes.sh`, `prueba-chromium.py` (27).

**Qué demuestra [V, corrido hoy]:**

- **Node sella y Chromium abre; Chromium sella y Node abre.** Para que no sea un espejo de mi código, el lector de Node en el sentido inverso usa `node:crypto` (`createECDH`, `hkdfSync`, `createDecipheriv`), sin WebCrypto ni `sellado.mjs`. P-256 y X25519.
- **Recorrido por HTTP:** el navegador crea llaves y registra; un «atajo» en Python hace el POST; el almacén **no contiene** «Monto», «SUPER MERCADO» ni «BAC Credomatic»; el navegador baja el sobre, lo abre (idéntico a lo enviado), lo borra y no queda nada.

**Lo que falla a propósito (y falla):**

- Llave privada equivocada, con la pública propia y con la ajena. Cortar el final. Otro AAD. Sobre movido a otro buzón o número. Pública fuera de la curva: 400.
- **Un byte cambiado**, en cada posición: 2.122 y 2.089 en Node (P-256, X25519), 2.355 y 2.322 en Chromium. Ninguna abre.
- La prueba «no hay texto legible en el almacén» tiene un **control**: el mismo detector sí ve el texto cuando se guarda en claro. Sin eso no sabría si el detector sirve.
- **7 mutantes, 7 notados:** guardar en claro (fallan 3 pruebas), no purgar vencidos (2), sin tope de cantidad (1), escribir el aviso en consola (1), el token viejo sigue sirviendo (2), recoger sin token de recoger (4), depositar sin buscar el token (3). Un mutante equivalente no cambiaba nada y lo quité.

**Límites:** la prueba la escribí y la corrí yo; la regla 12 pide que la revise otro. El lector de `node:crypto` es independiente de WebCrypto pero no de mi lectura del formato. Chromium no es Safari: **no comprobado en Safari ni en iPhone**. No hay TLS (HTTP local).

**Medidas** (correo sintético, 2.190 bytes de JSON; 3 corridas de Node, 2 de Chromium):

| | P-256 | X25519 |
|---|---|---|
| Sobre | **2.272 B** (+82 = 1 + 65 + 16) | 2.239 B (+49) |
| En base64 | 3.032 caracteres (≈ 3,04 KB guardados) | 2.988 |
| Sellar, Node 22 | 0,7–1,2 ms | 0,6–0,9 ms |
| Abrir, Node 22 | 0,5–0,9 ms | 0,35–0,65 ms |
| Abrir, Chromium 141 | 0,16–0,25 ms | 0,13–0,30 ms |

Lo que importa en la práctica es el arranque en frío de la función y la red del teléfono: **[NV] no medidos**.

## 3. Relación con 6j

**¿Se reusa la llave del respaldo?** No.
- El buzón necesita llave **asimétrica** (el servidor sella, solo el teléfono abre). La clave de rescate es simétrica y de ella salen la contraseña y la llave de la bóveda; ponerle al servidor algo que también abre sería peor.
- Se podría **derivar** un par desde la clave de rescate (otra etiqueta HKDF; con X25519, desde una semilla) [I, no probado]. No lo recomiendo: «Sacar a los otros teléfonos» tendría que rotar también el buzón, y el atajo igual se arma por teléfono.
- Una llave por teléfono no se respalda (entra en lo que **no** se comparte) y el teléfono nuevo hace su buzón nuevo, que es la misma configuración que su atajo.

**Un buzón por teléfono, no por plan.**
- El atajo vive en **un** iPhone con **su** correo del banco: el aviso llega ahí. **Por plan** exigiría compartir la privada o un «Por confirmar» dentro del plan (otra colección en la fusión): cambia 6j [I].
- **Confirma el teléfono dueño del buzón.** «Por confirmar» es de ese teléfono. Lo confirmado entra al plan como un pago normal y viaja por 6j; la fusión no cambia.
- **Mismo aviso en dos teléfonos** (cuenta conjunta): se evita el pago doble con la referencia del banco, o monto + fecha + comercio (`A-pagos-solos.md` §5).
- **Dedupe:** el teléfono guarda los últimos 200 `n` vistos. Si se cae entre guardar y borrar, o el servidor repite un sobre, no hay fila doble.

**Si el teléfono no abre la app en días:** los avisos esperan sellados 14 días. La app recoge al abrir y al volver al frente (como 6j sincroniza). Pasado ese plazo se pierden; el plan sigue con su «¿Ya pagaste?» del día del vencimiento (camino 1 de A5), que no depende de ningún aviso. Un aviso de empuje («llegó un pago») es posible después, pero pide guardar suscripciones en el servidor (A5 §2): no está aquí.

**Si el teléfono pierde la llave** (datos del sitio borrados, Safari sin instalar tras 7 días): los sobres no abren. La app lo nota y ofrece un buzón nuevo con código nuevo, pero **no puede borrar el viejo**: el id y el token de recoger se perdieron con los datos del sitio y `DELETE` da 401. El buzón viejo sigue recibiendo y el servidor sigue viendo los correos hasta un barrido [NV]; la persona tiene que borrar el atajo viejo. **«Borrar todo» y el «Apagar» del buzón** (no el del respaldo de 6j, que deja la copia a propósito) tienen que hacer `DELETE`; 6j hoy no tiene ese paso. Frente a S2 y S3: aquí 100 avisos y 14 días, llave por teléfono fuera del respaldo; S3 usa 50 y 7 días con la llave en el respaldo, y S2 la deriva de la clave de rescate. La síntesis tiene que escoger uno.

## 4. Modelo de amenazas

| Quién | ¿Lee un aviso? | Qué lo impide, o qué no |
|---|---|---|
| **Nosotros, con otro código** | **Sí, los futuros:** con (b) el servidor ya ve el texto al sellar; otro código podría guardarlo o cambiar la pública registrada. Los ya sellados, no | Nada técnico. Solo que el código sea el de este repo, y la persona no lo puede verificar. Por eso el texto tiene que decirlo (§6) |
| **Netlify** (empleado o falla) | **Sí, en el instante:** TLS termina ahí y el texto pasa por la memoria de la función. En el almacén solo hay sobres. Ve hora, IP e id [R] | Contrato y reputación. (b) no lo evita |
| **Quien filtra el almacén** | No: solo sobres de ≤ 14 días; abrir pide la privada [V] | AES-GCM con llave de ECDH efímero; la privada no está en el servidor |
| **Token de depósito filtrado** | No lee. Puede **meter** avisos falsos o basura | Tope de 100 y 64 KiB; cambiar el código. Un aviso falso solo hace una fila «Por confirmar»: nada se guarda sin un toque |
| **Token de recoger filtrado** | No abre. Puede bajar y **borrar** sobres, **borrar el buzón y cambiar el código del atajo** (el dueño queda en 401 y el atacante deposita) [V escéptico]. Vive junto a la privada | Buzón nuevo. Sin la privada solo ve tamaños y horas |
| **Quien escribe en el almacén** | No lee, pero mete avisos que abren bien (sella con la pública de `b/<id>`); el AAD no lo frena | Solo el toque de la persona |
| **Alguien en la red, o que sabe solo el id** | No | TLS; sin token no hay depósito ni recogida |
| **Alguien con el teléfono desbloqueado** | Sí: ve la app y la llave, como ve todo | Bloqueo del teléfono; protección de datos de iOS para esta llave: [NV] |
| **Servidor que repite un sobre ya borrado** | Nada nuevo | AAD con el número de aviso y lista de `n` vistos |

## 5. Qué cambia con (c)

(c) = el servidor guarda el aviso **en claro** hasta que la app lo recoge.

| | (b) sellado | (c) en claro |
|---|---|---|
| En el almacén | solo sobres | **texto del banco hasta 14 días** (últimos 4, comercio, montos) |
| Si se filtra el almacén | no se lee nada | **se lee lo que esperaba** |
| Piezas | par de llaves, registro de pública, `sellado.mjs`, abrir y guardar la llave en la app, caso «perdí la llave» | nada de eso |
| Lo que se puede decir | «guardado cerrado con la llave de tu teléfono» | «guardado abierto hasta que abrás la app» |
| El instante en el servidor | lo ve | lo ve |
| Dónde vive el lector por banco | solo en la app | **también puede vivir en el servidor** y arreglarse sin versión nueva |

- La diferencia **de código** es poca (~57 líneas más el manejo de la llave); la de **daño si se filtra** es grande. En ninguna de las dos se puede decir «el servidor no ve el aviso».
- **Variante (c2), no probada:** el servidor saca monto, fecha, comercio y referencia y guarda solo eso. Guarda menos, pero **lee**, y mantener un lector por banco en producción es el «trabajo para siempre» de `comprobantes-SINTESIS.md` [I].
- **Con (b) cabe un filtro antes de sellar** (descartar códigos de seguridad). Eso es **leer** un instante y el texto tiene que decirlo: «no los leemos» ya quedó refutada en esa síntesis [V repo].
- **(a) «nada»** no la diseñé: es «Pegar» y el camino 1 de A5.

## 6. Qué texto de 6j deja de ser cierto, y una propuesta

**Propuestas**: el spec lo aprueba Wilmer (regla 1).

**Deja de ser cierto**, para quien active los pagos que llegan solos:
1. «**Nosotros no la podemos abrir.**» Vale para el **respaldo**, no para el buzón.
2. «**El servidor ve: cuándo sincronizás, desde qué conexión y el tamaño del paquete. No ve números ni nombres.**» (Límites dichos). Con el buzón ve el texto del aviso al llegar.
3. «**No guarda correo, nombre ni nada legible.**» Sigue cierto de lo **guardado** con (b); con (c), no.
4. «Todo vive en el teléfono… no hay servidor» (CLAUDE.md) ya estaba viejo desde 6j. «Sin cuentas» sigue cierto: el buzón no pide nombre ni correo.

**Pantalla «Pagos que llegan solos»** (b):

> **Pagos que llegan solos.** Tu banco te avisa y Homecoming prepara el pago; vos lo confirmás con un toque. Para eso, el aviso del banco pasa un instante por nuestro servidor: una máquina lo lee, lo cierra con la llave de tu teléfono y lo guarda cerrado hasta que abrás la app (máximo 14 días). Nadie lo guarda abierto ni lo usa para otra cosa. Nada se anota sin tu toque.

- **Línea corta:** «El servidor ve el aviso un instante y lo guarda cerrado con la llave de tu teléfono.»
- **Apagar:** «Se borra tu buzón y los avisos que esperaban. El atajo deja de funcionar. Borrá también la automatización en Atajos: si no, tu iPhone sigue mandando los correos del banco a nuestro servidor, que ya no los guarda. Tu respaldo y tus pagos siguen igual.»
- **Camino del correo reenviado:** el texto tiene que nombrar al servicio de correo (Gmail) y a Cloudflare como quienes también ven el aviso [I].
- **Cambiar código del atajo:** «Se crea un código nuevo y el viejo deja de servir. Pegá el nuevo en el atajo.»
- **Con (c)**, la frase del medio: «…lo guardamos tal cual hasta que abrás la app (máximo 14 días) y después lo borramos.» Más corta y más honesta; asusta más.
- **Respaldo:** «Nosotros no la podemos abrir» pasa a «**Tu respaldo** lo cierra una llave que solo tienen tus teléfonos. Nosotros no lo podemos abrir.» Y «Qué no se comparte» suma «el buzón de avisos y sus llaves».

## 7. Esfuerzo, en piezas

- **Costo (conteo sobre `buzon.mjs`):** unas 3 invocaciones y ~7 operaciones de Blobs por aviso, más una invocación por cada apertura de la app; precio por invocación y por operación [NV], no hay ninguna cuenta.
- **Servidor (bajo):** el núcleo ya existe y está probado (171 líneas). Faltan el adaptador con `list` y el arreglo de srv-1, el barrido y la ruta en `local.mjs`.
- **App (medio):** 6 funciones (crear y guardar el par, registrar, recoger, abrir con dedupe, borrar, estado), 1 sección en Ajustes, textos ES y EN, y el `DELETE` en «Borrar todo». «Por confirmar» y el lector por banco son de otros frentes.
- **Pruebas (medio):** falta `pruebas/buzontest.py` y la prueba en Netlify real y en iPhone; eso es lo que lo hace medio.

## 8. Decisiones para Wilmer

1. **(a), (b) o (c).** Recomiendo (b): cuesta poco más que (c) y lo guardado queda cerrado. Con (b) o (c) hay que reescribir §6.
2. **Un buzón por teléfono** (recomendado) o por plan.
3. **14 días y 100 avisos**, «sale el más viejo». Números míos.
4. **Qué texto de §6** va a la pantalla.
5. **Revisión de criptografía** del sellado, o pasar a `hpke-js`.
6. **Probar en Netlify real y en Safari** antes de ofrecerlo (srv-1, `list`, tiempos, llave en el teléfono).
7. **Dónde vive el lector por banco:** con (b) solo en la app.

## Lo que no se sabe

- Cómo se porta `@netlify/blobs` real con `onlyIfNew`, `list` y etags (srv-1 y srv-7 siguen sin probarse en Netlify).
- Qué registra Netlify de verdad: solo un resumen del buscador.
- Arranque en frío, límite de tiempo, `rateLimit` y costo por petición.
- Safari e iPhone: ECDH P-256 (MDN dice que sí), JWK, IndexedDB con llaves, tiempos.
- Qué entrega el disparador «Correo» al atajo y si el POST corre sin preguntar (A5 §7). Que se pueda poner un encabezado `Authorization`: [I]; la guía solo confirmó el cuerpo JSON.
- Si una persona real logra pegar el código del atajo sin ayuda.

## Fuentes evaluadas

1. **Datos de compatibilidad de MDN** (`mdn/browser-compat-data`, `api/SubtleCrypto.json`, raw.githubusercontent.com, hoy) y **MDN `deriveBits`**. Primarias; dicen qué soporta el motor, no si anda en un iPhone.
2. **README de `@netlify/blobs` 11.1.3** (registro de npm). Primaria del paquete; no dice límites ni registros de la plataforma.
3. **Registro de npm de `hpke-js`**: versión y dependencias; no lo probé.
4. **WebSearch sobre registros de Netlify y funciones programadas** [R]. Las páginas de `docs.netlify.com` salieron en la lista y no las abrí. **README de `netlify/labs`**: primaria pero de la beta de 2021.
5. **Del repo:** `servidor/boveda.mjs`, `netlify/functions/sync.mjs`, spec 6j, `respaldo-revision-SINTESIS.md`, `seguridad-SINTESIS.md`, `comprobantes-SINTESIS.md`, `A5-camino-por-correo.md`, `A-pagos-solos.md`, `A2-apple-verificado.md`. Internas; lo que citan de terceros no lo releí.
6. **El prototipo propio** (§2): vale para lo que probé, en Node 22.22 y Chromium 141.

## Hosts bloqueados

`docs.netlify.com` (registros de funciones, funciones programadas, límites de Blobs: lo necesité y no lo abrí); `rfc-editor.org` y `datatracker.ietf.org` (HPKE; no los cité). Copias en GitHub: `raw.githubusercontent.com/netlify/docs` dio 404 y `netlify/primitives/packages/functions/README.md` también.

## Cómo llegué aquí

- **Supuse** que Wilmer va a elegir (b) si no pide el aviso en claro, que el atajo puede mandar un POST con encabezado (la guía lo confirma para el cuerpo; el encabezado es [I]), que la persona pega **un** secreto al instalar (dentro de unos 26–29 toques de configuración), y que el correo de BAC de A4 es el aviso típico.
- **Pesé más** que no complique al barbero (un secreto que pegar, dentro de unos 26–29 toques) y que cada afirmación de seguridad tenga una prueba que pueda fallar: por eso el control del detector y los mutantes.
- **Dudo** de tres cosas: Netlify real (`list`, srv-1, registros), Safari (llaves y JWK) y mi composición criptográfica, que **escribí y probé yo solo**. Los 14 días y los 100 avisos son números míos.
- **Sesgos:** me gusta lo que puedo correr, y eso dio más peso al sellado, que se verifica, que al atajo, el iPhone y Netlify, que no. Quise cerrar la puerta de lo guardado en claro y eso me empujó a (b) aunque (c) sea más simple. Elegí P-256 por compatibilidad y descarté X25519 aunque sea el estándar más nuevo.
