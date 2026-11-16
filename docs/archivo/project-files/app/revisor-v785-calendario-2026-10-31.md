# Revisión independiente · v7.85 · recordatorios por suscripción (webcal)

Revisor: agente `revisor-entrega` (otro modelo). Fecha: 2026-10-31. Rama `proto/v785`, commit `32fab6c2` (diff contra `e22f885d`). Spec: 6ab.2, «Decisión de Wilmer (tarjeta, 31 oct 17:26:25Z)», puntos 1–9. Solo leí y probé; no cambié nada.

Cómo probé: `node servidor/local.mjs 8911` con `curl` (22 casos), y Playwright Python con Chromium (UA de iPhone, `window.HC_API` apuntando al servidor local, `fetch` parchado para simular red lenta y sin internet). Script en `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/rev785.py`. Cero errores de consola en todo el recorrido.

## Veredicto

**No se entrega todavía.** Tres cosas van antes de subir a `beta-prueba` (H1, H2, H3) y una se tiene que decir con esas palabras al entregar (H0). Lo demás es para después o espera decisión de Wilmer. La privacidad de los montos (lo que Wilmer decidió) **sí se cumple**: en el calendario que sube no hay montos, saldos, tasas ni salario, y el id y la llave no viajan ni en el respaldo cifrado ni en el archivo.

## Hallazgos

### H0 · Supuesto central sin comprobar: `webcal:` desde la app instalada
- **Severidad:** decir al entregar («no comprobado en iPhone»); si falla, la versión no arregla el error que Wilmer vio.
- **Dónde:** `app/index.html` `calOpenLink()` (`location.href=…webcal:…`), spec 6ab.2 punto 2.
- **Escenario:** el spec dice que en la primera vuelta «ninguna forma abrió el Calendario» desde la app instalada, y que del 9 «sin video». La segunda vuelta se probó en Safari. Nadie comprobó que `location.href='webcal://…'` desde la app instalada (standalone) abra el Calendario del iPhone. En Chromium la navegación a `webcal:` ni siquiera se registra (`A_webcal_nav = []`), así que aquí no se puede saber.
- **Arreglo:** decirlo con esas palabras y que Wilmer lo pruebe en `beta-prueba` (no en su enlace) antes de dar por arreglado 6ab.2. Si no abre, el plan B es copiar el enlace para pegarlo en Safari (ya existe la idea en la segunda vuelta).

### H1 · El servidor acepta un LF o CR suelto que esconde propiedades prohibidas
- **Severidad:** arreglar antes de subir.
- **Dónde:** `servidor/calendario.mjs:30-39` (`valido`). El filtro de caracteres de control deja pasar `\u000A` y `\u000D` sueltos, y el `split('\r\n')` solo corta en CRLF.
- **Escenario (comprobado con curl):** `PUT` con cuerpo `SUMMARY:hola\nATTACH:http://malo.example/x\nURL:http://malo.example` → `{"ok":true}` 200, y el `GET` devuelve el texto con `ATTACH:` y `URL:` en líneas propias. Lo mismo con `\r` solo (`SUMMARY:hola\rORGANIZER:mailto:…` → 200). El spec punto 7 dice «solo las propiedades que la app escribe… Cualquier otra cosa: 400». Un lector de calendario tolerante (la mayoría acepta LF) ve las propiedades escondidas. Quien puede hacerlo es quien tenga una llave, o sea cualquiera que cree su propio calendario: el sitio queda sirviendo texto con enlaces y adjuntos arbitrarios bajo el dominio de Homecoming.
- **Arreglo:** en `valido`, rechazar si alguna línea (ya partida por CRLF) contiene `\r` o `\n`: `if (L.some(x => /[\r\n]/.test(x))) return null;`. También conviene exigir que haya al menos un `BEGIN:VEVENT` y que `BEGIN`/`END` cierren parejos (hoy un calendario sin eventos se guarda). La app nunca manda LF suelto (`icsEsc` lo convierte en `\n` literal), así que no rompe nada.

### H2 · «Borrar todo» con una subida en camino deja los nombres en el servidor sin forma de borrarlos
- **Severidad:** arreglar antes de subir.
- **Dónde:** `app/index.html` `calSync` (no guarda la promesa del PUT), `calDelete` (no espera a `calBusy`), caso `'reset'` (`if(CAL)calDelete()` sin esperar). Servidor: `calendario.mjs:63` (`r` nulo → `onlyIfNew` crea el registro de nuevo).
- **Escenario (comprobado con `fetch` retrasado 2,5 s en el PUT):** cambio el nombre de una deuda a «Secreta» → 3 s después arranca el PUT; antes de que llegue, toco «Borrar todo» → el DELETE llega primero (204), `CAL=null`, `localStorage` sin `.cal`. Luego llega el PUT: el servidor no encuentra nada y lo crea con `onlyIfNew` → `GET …/<id>.ics` vuelve a servir «Pagar Secreta» (`F_tras_llegar_PUT_viejo = [true, …]`). El teléfono ya no tiene ni id ni llave: ese calendario queda para siempre, con nombres de deudas, y «Borrar todo» le dijo al usuario que lo borró. En la red real pasa cuando el PUT viaja lento (3G, túnel) y el DELETE va por otra conexión.
- **Arreglo:** (a) en el cliente, que `calDelete` espere la subida en vuelo (guardar la promesa de `calPut` en una variable y `await` antes del DELETE) y que `calSync` no arranque si `CAL.del`; (b) en el servidor, que un PUT a un id que no existe **no** cree nada salvo que venga marcado como creación (por ejemplo, cabecera `x-cal-new: 1` que solo manda `calStart`), así un PUT rezagado no resucita lo borrado. Con (b) solo, el caso ya no deja huérfanos.

### H3 · «Quitar los recordatorios del servidor» sin internet dice «Listo» y no es cierto
- **Severidad:** arreglar antes de subir (es un texto que miente sobre datos del usuario).
- **Dónde:** `app/index.html`, acción `'cal-off'`: `await calDelete();toast(t('cal_off_done'))` sin mirar lo que devolvió.
- **Escenario (comprobado con `fetch` que falla):** toco la fila, confirmo «Borrar» → toast «Listo. Quitá también el calendario…»; `CAL` queda `{del:true}` y el `GET` del servidor sigue devolviendo el calendario (`E_servidor_sigue = true`). Al volver internet sí se borra (`calResume` → `calDelete`, comprobado), pero el usuario ya leyó «Listo».
- **Arreglo:** si `calDelete()` devuelve `false`, mostrar `cal_fail` (o un texto nuevo tipo «Sin internet. Se quita al volver a conectar», que esperaría el sí de Wilmer) y dejar la fila en Ajustes. El spec punto 6 habla de «avisa `cal_off_done`», conviene precisar ahí que es solo cuando el servidor contestó.

### H4 · Un cambio hecho mientras sube el anterior se queda sin subir hasta que la app se esconda y vuelva
- **Severidad:** después (se recupera solo, pero contradice «3 s después del último cambio»).
- **Dónde:** `calSync`: `if(!calOn()||calBusy)return;` sin reintentar; `calSoon` programa una sola vez.
- **Escenario (comprobado con PUT de 6 s):** cambio «Primera» → PUT en vuelo; cambio «Segunda» → a los 3 s `calSync` ve `calBusy` y sale; cuando termina el PUT 1, el servidor tiene «Primera» y `CAL.last` no dice «Segunda» (`D_servidor_tiene = [true,false]`). Queda así hasta `visibilitychange`, `online` o el siguiente `save()` (comprobado que `visibilitychange` lo rescata).
- **Arreglo:** el patrón que ya usa `syncNow` (`syncAgain=true` cuando está ocupado y repetir al terminar).

### H5 · Lo que sube y lo que dice `cal_ask` no es lo mismo (decisión de Wilmer)
- **Severidad:** decisión de Wilmer antes de aprobar los textos (los textos ya «esperan su sí»).
- **Dónde:** `remindersICS(true)`; `cal_ask`; spec punto 3 vs punto 8.
- **Qué pasa:** además del nombre y el día de cada deuda, suben (1) el **día de pago** (`SUMMARY:Día de pago`, `BYMONTHDAY=24`) y (2) en compras a cuotas, **cuántas cuotas faltan** (`RRULE:…;COUNT=5`, comprobado). El spec punto 3 lo dice («cuotas que faltan, y el día de pago»), pero el punto 8 y `cal_ask` dicen solo «el nombre de cada deuda y el día que vence». La decisión fue «Nombre y fecha, sin montos»: el número de cuotas que faltan no es nombre ni fecha. Montos: ninguno (comprobado: sin `₡`, sin `%`, sin el salario; los únicos números son fechas, horas y `COUNT`).
- **Arreglo:** o quitar `COUNT` en el calendario por suscripción (el evento se repite hasta que la deuda salga del plan, y entonces la app lo saca sola), o decirlo en `cal_ask` («el nombre de cada deuda, su día, cuántas cuotas faltan y tu día de pago»). Lo decide Wilmer.

### H6 · `webcal:` puede viajar por `http` antes del redireccionamiento (hipótesis)
- **Severidad:** después, salvo que se confirme.
- **Dónde:** `calOpenLink()`.
- **Qué pasa:** `webcal://` históricamente se traduce a `http://`; Netlify redirige a `https` (301), pero la primera petición con el id iría en claro por la red. **No lo comprobé** (no hay iPhone; es una hipótesis desde lo que recuerdo del comportamiento de Apple). Apple acepta `webcals://` como «suscripción por https».
- **Arreglo barato:** probar `webcals:` en `beta-prueba`; si el iPhone lo abre igual, usarlo.

### H7 · El tope de 64 KB se mide en caracteres, no en bytes
- **Severidad:** después.
- **Dónde:** `calendario.mjs:6,31` (`t.length > MAX`), spec punto 7 («hasta 64 KB»).
- **Comprobado:** 40 000 «é» (80 KB en UTF-8) → 200. Igual que `boveda.mjs`, que ya se aceptó así. Si se quiere lo que dice el spec: `new TextEncoder().encode(t).length`.

### H8 · Parámetros de propiedad y valores no se revisan
- **Severidad:** después.
- **Dónde:** `valido`: `^([A-Z-]+)[;:]` mira solo el nombre.
- **Comprobado:** `DESCRIPTION;ALTREP="http://malo.example":hola`, `X-WR-CALNAME:<script>alert(1)</script>` y `ACTION:EMAIL` → 200. Nadie lo pinta como HTML (`text/calendar` + `nosniff`), y la app no manda parámetros salvo `REFRESH-INTERVAL;VALUE=DURATION`. Es profundidad de defensa, no un hueco hoy. Si se quiere cerrar: permitir parámetros solo en `REFRESH-INTERVAL` y `ACTION` solo `DISPLAY`.

### H9 · Sin prueba en el repo que pueda fallar
- **Severidad:** antes de subir a `beta-prueba` (regla 12).
- **Qué hay:** el commit toca tres pruebas viejas solo para el nombre del caché. No hay prueba de `valido()` ni del recorrido (suscribirse, cambiar, idioma, Borrar todo). El humo está en el scratchpad, que es el lugar correcto para un humo, pero no es la prueba. El spec dice «la prueba la escribe otro desde este texto»: falta hacerla, y con los casos de H1–H4 como casos que deben fallar con `32fab6c2`.

### H10 · Abuso de la tienda (riesgo compartido, aceptado desde 6j)
- **Severidad:** después.
- Cualquiera puede crear ids sin límite con 64 KB cada uno (en `boveda.mjs` son 1 MB). No hay cuota ni límite por IP. Es el mismo riesgo que ya tiene el respaldo; aquí el contenido además es legible y se sirve bajo el dominio de la app (ver H1). Netlify cobra por almacenamiento y lecturas de Blobs.

## Lo que está bien (comprobado)

- **Privacidad de montos:** `remindersICS(true)` no escribe `money()` en ninguna línea; `cal_desc` sin monto; el día de pago sin monto (comprobado en el `.ics` servido: sin `₡`, `%`, ni el salario).
- **El id y la llave no viajan:** viven en `homecoming.v7.proto.cal`, fuera de `S`; el archivo (`JSON.stringify(S,restOut)`) y el respaldo cifrado (`shared()` sobre `SH_KEYS`) salen de `S` (`B_S_tiene_id_o_llave = false`).
- **Servidor:** GET sin `.ics` 404; PUT/DELETE sin llave o con llave ajena 401; DELETE a `.ics` 405; POST 405; id en mayúsculas 404; llave corta 401; HEAD sirve cabeceras sin cuerpo; `no-store`, `nosniff`, `noindex`, `referrer-policy`; comparación de la huella en tiempo constante (misma `igual()` de `boveda.mjs`); `onlyIfMatch`/`onlyIfNew` como en la bóveda; 70 000 caracteres → 400; HTML → 400; línea doblada con tabulador → 400; doblada con espacio queda dentro de `SUMMARY` (no esconde nada). La caché de CDN no aplica a una función con `no-store` (no comprobado en Netlify real, igual que `sync.mjs`: ESTADO lo tiene pendiente para el respaldo también).
- **Cliente:** TDZ bien (`var CAL`, funciones con nombre; recargar con `.cal` guardado y `S` nuevo: sin errores, sube al abrir); idioma: cambiar a inglés vuelve a subir («Pay Tarjeta BAC») en 3 s; tocar otra vez no crea otro id y vuelve a subir (spec punto 4); sin deudas, tocar dice «Primero anotá tus deudas» y el calendario queda solo con el día de pago; `sw.js` no toca `/api/`; la hoja `cal` solo tiene textos del diccionario (regla 6 no aplica, nada del usuario); 8 claves nuevas ES = EN, sin frases concatenadas (regla 7); sin `(?<` (regla 5); caché `v7.85` y las tres pruebas del caché al día en el mismo commit (regla 3); spec antes que código (`e22f885d` → `32fab6c2`, regla 1).
- **Spec y código:** puntos 1, 2, 4, 5, 6 y 7 coinciden, con las salvedades H3 (punto 6: «Listo» sin confirmación del servidor), H5 (punto 8 vs punto 3) y H7 (64 KB).

## Lo que no pude comprobar

- Nada en iPhone ni en Safari/WebKit (no hay WebKit en el contenedor): si `webcal:` abre el Calendario desde la app instalada (H0), si el iPhone respeta `REFRESH-INTERVAL` 12 h, qué pasa al tocar el enlace con la suscripción ya hecha (el spec punto 9 ya lo lista), si «Quitar alertas» viene encendido, y si `webcal` va por http primero (H6).
- Netlify real: que `config.path='/api/cal/*'` tome `<id>.ics`, que `@netlify/blobs 11.1.1` devuelva `{modified}` con `onlyIfMatch` (lo mismo que ya asume `sync.mjs`, que según ESTADO tampoco está probado en Netlify real), y si los registros de Netlify guardan la ruta con el id.
- El coste de las lecturas: cada iPhone suscrito lee el `.ics` cada 12 h o lo que decida; no medí nada.

## Cómo llegué aquí

Supuse que el spec 6ab.2 es la fuente de verdad y comparé punto por punto. Pesé más lo que pude reproducir (curl y Playwright con red simulada) que lo que recuerdo del iPhone; H6 lo marco como hipótesis por eso. Dudas: la gravedad de H1 depende de cuánto importe que el dominio sirva texto ajeno (hoy ya se puede con `SUMMARY`, el LF solo amplía a `ATTACH`/`URL`), y la de H2 de cuán seguido llega un PUT después de un DELETE en 4G real (no lo medí; lo reproduje con un retraso artificial de 2,5 s). Sesgo posible: vengo de leer `boveda.mjs`, así que puede que haya dado por buenas cosas que comparten (tope en caracteres, abuso de la tienda) por estar «ya revisadas».

## Re-verificación · `ad7bc652` (31 oct, después de los arreglos)

Diff revisado: `32fab6c2..ad7bc652` en `servidor/calendario.mjs`, `app/index.html`, el spec (puntos 6, 7, 8 y textos aprobados por Wilmer a las 17:41:06Z) y la prueba nueva `pruebas/v785/calendario.py` (51fbdf99). Sondas: `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/rever785.py`, corridas contra la copia vieja (`git archive 32fab6c2`) y contra `ad7bc652`, cada una con su propio `servidor/local.mjs`.

| Sonda | 32fab6c2 | ad7bc652 |
|---|---|---|
| H1 · LF suelto que esconde `ATTACH:` → 400 | falla (200) | pasa |
| H1 · CR suelto que esconde `ORGANIZER:` → 400 | falla (200) | pasa |
| H1b · calendario sin `VEVENT` → 400 | falla (200) | pasa |
| H7 · 40 000 «é» (80 KB UTF-8) → 400; control 60 000 «a» → 200 | falla (200) / control ok | pasa / control ok |
| H8 · `DESCRIPTION;ALTREP="http://…"` → 400 | falla (200) | pasa |
| H8 · `ACTION:EMAIL` → 400; control `REFRESH-INTERVAL;VALUE=DURATION`, `RRULE` con `;`, `ACTION:DISPLAY` → 200 | falla (200) / control ok | pasa / control ok |
| H2 servidor · PUT a un id borrado sin `?nuevo=1` → 404 y no crea; con `?nuevo=1` crea; `?nuevo=1` con llave ajena a uno que existe → 401 | falla (200, crea) | pasa |
| H2 cliente · «Borrar todo» con PUT en camino (retraso 2,5 s): el servidor queda borrado y sin «Pagar Secreta»; `CAL` queda `{del:true}` hasta que termina y después `null` | falla (huérfano con «Pagar Secreta») | pasa |
| H3 · «Quitar los recordatorios» sin internet | «Listo. Quitá también…» | «No se pudo conectar. Probá otra vez con internet.»; al volver internet se borra y `CAL=null` |
| H4 · segundo cambio durante un PUT de 6 s llega al servidor sin esconder y volver | falla («Primera» queda) | pasa («Segunda» llega sola) |
| Controles (sin regresión) · suscribirse, cambio en 3 s, inglés en 3 s, tocar otra vez con el servidor vacío recrea con el mismo id (`calPut` → 404 → `?nuevo=1`), hoja después de «Borrar todo» | — | todos pasan; cero errores de página |

Reglas: sin `(?<` en `index.html` ni en `calendario.mjs`; las 8 claves `cal_*` siguen 1:1 ES/EN; el EN de `cal_ask` dice “Erase everything”, igual que el botón `set_reset` en inglés (antes decía “Delete everything”, que no existía). Spec y código coinciden en los puntos 6, 7 y 8 nuevos.

Lo que vi en el diff y no es error, pero conviene saber:
- `calStart` con suscripción hace dos PUT si no hay internet (el normal y el de `?nuevo=1`, los dos fallan); solo cuesta una petición de más.
- La navegación a `webcal:` ocurre **después** de un `await fetch` (en `calStart`). En Chromium sin gesto sale «a user gesture is required» (en mi sonda porque llamé a la función desde código, no por un toque). En Safari el permiso del gesto para abrir otra app puede caducar con un `await` de por medio; la «Prueba cal» que le funcionó a Wilmer era un enlace directo, no un enlace después de una subida. **No comprobado en iPhone**; si en la app no abre el Calendario, el arreglo es abrir el enlace primero (o en el mismo toque) y subir después, o mostrar un botón «Abrir el calendario» cuando termine la subida.
- `pruebas/v785/calendario.py` tiene **cambios sin commit** en el árbol de `/tmp/claude-0/w785` (168 líneas más, 38 menos, respecto a 51fbdf99: comillas tipográficas de los textos, `?nuevo=1`, etc.). Lo que se corre no es lo que está en git hasta que se haga el commit. No corrí esa prueba; sí mis sondas.
- H5 queda como lo decidió el coordinador (spec punto 8 lo dice y se lo dice a Wilmer); H6 sigue con `webcal://` porque es lo que le funcionó: de acuerdo, es una hipótesis mía sin comprobar.

**Veredicto de la re-verificación:** H1, H2, H3, H4, H7 y H8 arreglados y comprobados (fallan con `32fab6c2`, pasan con `ad7bc652`); sin regresión en lo que probé. Queda H0 (decir «no comprobado en iPhone» por la app instalada y por el `await` antes del `webcal:`), el commit de la prueba, y H9 solo se cierra cuando esa prueba corra en verde contra `ad7bc652` y en rojo contra `32fab6c2`.

## Vuelta 3 · `07cb9809` (enlace directo y listener)

Comprobado (sonda `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/rev3.py`): tras subir, `#calGo` pasa a `<a class="btn wide">` con el mismo texto, mismo ancho, alto, letra y posición que el botón de antes y que «Cancelar» (344×52 px a 390), `href` escapado con `esc()` y igual a `webcal://<sitio>/api/cal/<id>.ics`; la hoja del calendario se cierra cuando la app se esconde; con «Más» abierta en vez de la del calendario, al esconderse no la cierra; el listener se quita solo al disparar y a los 60 s. Spec puntos 2 y 4 dicen lo mismo que el código. **Hallazgo que bloquea (ya estaba en `ad7bc652`, se me pasó):** tocar otra vez con suscripción → `calStart` hace el PUT fuera de `calBusy`/`calRun`; si en medio llega «Borrar todo» (o «Quitar los recordatorios»), `calDelete` no espera ese PUT, el DELETE pasa, el PUT contesta 404 y el `calPut(c,ics,true)` de respaldo **revive el calendario** con los nombres y `CAL=null`: huérfano otra vez (reproducido con PUT retrasado 2,5 s: `4_revivido_por_nuevo = true`, `4_CAL_final = null`). Arreglo: que el PUT de «tocar otra vez» pase por `calBusy`/`calRun` (o lo reutilice `calSync` forzado) y que el respaldo con `?nuevo=1` solo corra si `CAL===c && !c.del`. Menor: tocar otra vez sin internet ya no avisa `cal_fail` (abre el Calendario y la subida falla en silencio); y `render(true)` del listener corre aunque `#calGo` no exista: mejor dentro del `if`, para no redibujar sobre un campo que el usuario esté escribiendo (no reproducido: no encontré el campo con mi selector).

**Vuelta 4 · `a24f78bb`.** Caso 4 (tocar otra vez con PUT lento + «Borrar todo»): con `07cb9809` el `?nuevo=1` revive el calendario (`4_revivido_por_nuevo=true`, `CAL=null`); con `a24f78bb` «Borrar todo» espera la subida (`CAL` queda `{del:true}` mientras), el servidor queda borrado y no revive (`false`), `CAL=null` al final; H2, H3 y H4 siguen pasando y los controles (suscribir, cambio en 3 s, inglés, tocar otra vez recrea con el mismo id, enlace `<a>` escapado, hoja cerrada al irse, otra hoja no se cierra) también; cero errores de página salvo los de mi sonda (404 provocado y «user gesture» por llamar desde código).
Menor, sin arreglar: tocar otra vez sin internet y sin cambios no avisa `cal_fail` (`last` ya coincide y la subida fallida no se nota; el calendario igual está al día), y si justo hay una subida en curso con un cambio nuevo, el aviso puede salir aunque la subida siguiente lo arregle 3 s después. Sigue H0 (no comprobado en iPhone) y H9 (la prueba en `ec432725` no la corrí).
