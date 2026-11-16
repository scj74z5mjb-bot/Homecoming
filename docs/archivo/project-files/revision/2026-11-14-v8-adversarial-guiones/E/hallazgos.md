# Atacante E — Función de recordatorios / calendario (v8)

Área: `servidor/calendario.mjs`, `netlify/functions/cal.mjs`, el cliente en `app/index.html` (`CAL_*`, `remindersICS`, `icsEsc`, `calStart`, `calSync`, `calDelete`), y lo que la app le manda al servidor. Todo en copia local (`servidor/local.mjs 8605` y la app desde `file://` con `window.HC_API`). Nunca contra producción.

Resumen honesto: **la función aguantó casi todo.** La escritura pide llave, la comparación es en tiempo constante (y de huellas SHA-256, no de llaves), el cuerpo .ics se valida bien (CR/LF sueltos, propiedades fuera de lista, parámetros, tope de 64 KB en bytes: todo rechazado), y el cliente escapa los nombres de deuda con `icsEsc` + `icsFold` de forma que **ningún nombre malicioso inyecta propiedades ni rompe el .ics**. Un solo hallazgo, y es un **agravante de S2** (ya asignado), no algo nuevo.

---

## E1 · El validador del cuerpo solo mira NOMBRES de propiedad, no valores ni estructura → agrava S2 (alojar calendarios de engaño/acoso)

**Qué es.** `valido()` (`servidor/calendario.mjs:29-42`) acepta el cuerpo si: empieza en `BEGIN:VCALENDAR`, termina en `END:VCALENDAR`, trae un `VEVENT`, no tiene CR/LF sueltos, cabe en 64 KB y **cada nombre de propiedad está en la lista blanca** (más `ACTION` = `DISPLAY`). No mira el valor ni la estructura. Entonces un `.ics` con solo propiedades permitidas pero contenido de abuso pasa:
- `SUMMARY`/`DESCRIPTION` son texto libre de hasta ~64 KB → mensaje de engaño («Su cuenta fue bloqueada, llame al…», enlaces).
- `METHOD:REQUEST` → el calendario se ve como una invitación real, no como una suscripción.
- `RRULE:FREQ=MINUTELY` o `FREQ=SECONDLY` + varias `VALARM` con `ACTION:DISPLAY` → una alarma que suena sin parar (acoso) a quien se suscriba.
- Estructuras inválidas (`BEGIN:VCALENDAR` anidado, `BEGIN` sin `END`, `BEGIN:VTODO`) también pasan.

Como la creación **no tiene tope** (eso es S2: cualquiera manda `PUT /api/cal/<id>?nuevo=1` con id y llave inventados, sin cuenta), un atacante puede alojar **muchos** de estos calendarios en el origen de Homecoming, servidos como `text/calendar; charset=utf-8`, `Content-Disposition: inline`, y pasarle a una víctima el enlace `webcal://<sitio>/api/cal/<id>.ics`. S2 ya menciona «alojar un .ics ajeno, con su texto y alarmas … sirve para engaños»; esto lo concreta y lo agrava: **spam de alarmas infinito + suplantación de invitación**, no solo «texto y alarmas».

**Pasos (persona).** No hay pasos de usuario de Homecoming: es abuso del servidor abierto. Un tercero sin cuenta crea el calendario y comparte el `webcal://`; la víctima que toca el enlace en iPhone se suscribe y recibe las alarmas/el texto.

**Guion y salida real** (`e6-poc-abuso.mjs`, con `node servidor/local.mjs 8605`):
```
PUT abuso (sin cuenta, id+llave inventados): 200 {"ok":true}
GET lo sirve el servidor: 200 content-type: text/calendar; charset=utf-8 | disposition: inline; filename="homecoming.ics"
¿devuelve el texto de engaño y el RRULE cada minuto tal cual? true
enlace webcal que se le pasaría a la víctima: webcal://<sitio>/api/cal/<id>.ics
```
Y en `e1-servidor-http.mjs` (sección «valor raro»), todos devuelven 200: `RRULE cada minuto`, `RRULE cada segundo`, `TRIGGER cada 1 s, 50 alarmas`, `DESCRIPTION con enlace`, `SUMMARY 60 KB`, `METHOD:REQUEST (invitación)`, `BEGIN:VCALENDAR anidado`, `BEGIN sin END`, `BEGIN:VTODO`.

**Dónde.** `servidor/calendario.mjs:34-40` (el `for` que solo chequea `m[1]` contra `PROPS` y `ACTION`), `servidor/calendario.mjs:8-9` (`PROPS`), y `netlify/functions/cal.mjs:85` (`consistency:'strong'`, sin `config` de rate limit).

**Gravedad: después / primera semana.** No toca datos de ningún usuario de Homecoming ni corrompe la app; es abuso de la infraestructura y un vector de ingeniería social contra terceros que se suscriban. No es XSS web (nosniff + `text/calendar` + inline: el navegador no lo ejecuta como HTML). Hereda la urgencia de S2 («primera semana»).

**Arreglo propuesto (corto).** Va con el arreglo de S2 (tope por IP + borrado por inactividad). Adicional barato: acotar `RRULE` a `FREQ=MONTHLY` (lo único que escribe la app), rechazar `METHOD` distinto de `PUBLISH`, y topar `VALARM` por evento (la app pone 2) y `VEVENT` por calendario. Opcional: tope de largo de `SUMMARY`/`DESCRIPTION`.

**Confianza: alta** (del hecho técnico). **Media** sobre cuánto suma a S2 (es agravante, no hallazgo independiente).

---

## Lo que probé y pasó (y aguantó)

**Servidor por HTTP** (`e1-servidor-http.mjs`, 115 casos contra `local.mjs 8605`):
- **Rutas e ids** (21): vacío, `.ics` solo, 3/31/33 hex, MAYÚSCULAS, `../`, `%2e%2e`, `%00`, unicode, `.ics.ics`, barra final, id de 8000 chars, etc. → todos 404 salvo los que el router normaliza (`../ literal`, query, fragmento), que no evaden el `HEX32`. **Path traversal: no.**
- **Métodos × llave** (GET/HEAD/PATCH/POST/OPTIONS/PROPFIND, con/sin/ajena, con y sin `.ics`): coherente. PUT/DELETE a un id **ajeno vivo** con mi llave → 401; no lo reemplazo ni lo borro. GET/HEAD `.ics` sin llave → 200 (por diseño: quien tiene el enlace lee).
- **Formas de la llave**: `bearer` minúscula, doble espacio, MAYÚSCULAS, 63 hex → 401. (La llave cruda sin `Bearer` y con espacio final dan 200 **solo con la llave correcta**: es laxitud del `replace`/trim del transporte, no un bypass.)
- **Inyección .ics** (todas 400): CR solo, LF solo, `ATTACH`, `ORGANIZER`, `URL`, `ATTENDEE`, `ACTION:EMAIL`, `ACTION:AUDIO`, parámetro `TZID`, parámetro en `SUMMARY`, nombre en minúsculas, `X-` propio, pliegue con TAB, U+0001, NUL, DEL, sin `VEVENT`, JSON como cuerpo, vacío, `\n` en vez de `\r\n`. El BOM al principio da 200 pero porque `req.text()` lo descarta: lo guardado empieza en `BEGIN:VCALENDAR` limpio (no es falla).
- **64 KB en bytes**: 65536 B con `ñ` (2 B) y con emoji (4 B) → 200; 65537 B → 400. Tope exacto en bytes UTF-8, no en caracteres. UTF-8 inválido (`0xC3 0x28`) → 400.
- **Content-Type falso** (`application/json`, `text/html`) con cuerpo .ics → 200: el tipo no se mira, pero el cuerpo sí; no cambia nada.
- **Carrera** `?nuevo=1` ×200 (y ×500 con el doble): nunca dos 200, nunca se pierde; gana uno solo.
- **Encabezados**: GET lleva `no-store`, `nosniff`, `referrer-policy: no-referrer`, `x-robots-tag: noindex, nofollow`, `text/calendar; charset=utf-8`. CORS `*` **solo en el servidor local** (para las pruebas desde `file://`); la función real (`cal.mjs`) no pone CORS y es mismo-origen que la app → correcto.
- **Errores**: solo `{"error":"ruta|auth|metodo|cuerpo|cambio|no"}`; no filtran nada interno.

**Doble de `@netlify/blobs`** (`e2-blobs-double.mjs`): escribí un `getStore` que imita la API documentada de la v11 (`getWithMetadata→{data,etag,metadata}`; `setJSON(k,v,{onlyIfNew|onlyIfMatch})→{modified,etag}`; `delete`), con latencia al azar antes de un compare-and-set atómico (como `consistency:'strong'`). Resultados: carrera `nuevo=1` ×500 → siempre uno; actualización concurrente ×500 → `onlyIfMatch` nunca pierde una escritura (los «dos 200» son lecturas encadenadas, confirmado en `e5-tiempo.mjs` (b): 0 lost-updates reales en 2000); reemplazar/borrar calendario **vivo** ajeno → 401; subida rezagada sin `?nuevo` tras borrar → 404 (no revive); `?nuevo=1` con otra llave sobre un id vivo → 401 (no lo pisa). *Supuesto declarado en el guion:* que `setJSON` con `onlyIfNew`/`onlyIfMatch` es atómico bajo `strong`, según la doc de Netlify.

**Lado de la app** (`e3-app-ics.cjs`, 13 nombres maliciosos; `e4-app-valida.cjs`, 7 calendarios reales): nombres con CRLF, `\n`, `\r`, `;`, `,`, `\`, emojis, U+2028, U+0085, `"><img>`, 10 000 caracteres, e «inyecta END:VEVENT» → **ningún** `.ics` resultante trae propiedad fuera de lista ni CR/LF suelto: `icsEsc` (`app/index.html:5225`) borra controles y escapa `\ ; , \n`, e `icsFold` (`:5226`) dobla por bytes. Los calendarios reales de los dos ejemplos (`base`, `cuotas`) y con nombres de 40 (tope del input) suben con 200. Un nombre con U+2028 crudo haría que el servidor rechace (400) y la subida quede en silencio, pero U+2028 casi no llega por el input de una línea; es borde.

**Tiempo** (`e5-tiempo.mjs`): `igual()` recorre los 64 chars sin corto-circuito (medianas ~59–69 µs, sin diferencia por posición del error). Además compara **huellas SHA-256**, no llaves: un sesgo no sería explotable (no se puede fijar una huella con prefijo elegido).

Pantallas/superficie: 1 app recorrida desde `file://`, 2 ejemplos × 2 tipos de deuda; 115 + 500 + 2000 + 13 + 7 casos de servidor/carrera/nombre. 2 navegadores (uno a la vez), cerrados; servidor local matado por PID.

## Lo que no pude probar
- El **iPhone de verdad**: si se suscribe al `webcal`, si «Quitar alertas» viene encendido, cada cuánto relee, y cómo el Calendario de iOS trata un `RRULE:FREQ=SECONDLY` o `METHOD:REQUEST` (el impacto real del acoso por alarmas depende de iOS; no hay WebKit ni iPhone aquí).
- **Netlify Blobs real**: usé un doble según la documentación; no corrí `netlify dev` (pide cuenta/red). Si la atomicidad de `onlyIfNew`/`onlyIfMatch` bajo `strong` no fuera como la doc dice, las carreras podrían diferir.
- **Rate limit / costo real** en Netlify (eso es S2).
- Respuestas del servidor **500/413/HTML/60 s** desde el cliente: por lectura del código, `calPut` solo mira `r.ok` → fallo silencioso con reintento (`calSoon`/`calResume`), sin bloquear la UI (no se `await`ea en `save`) y sin corromper datos; no lo reproduje con un servidor mutante.
