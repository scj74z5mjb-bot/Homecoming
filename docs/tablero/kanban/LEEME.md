# Tablero de Homecoming (el kanban)

Una sola página donde los tres chats (App, Diseño y Tablero) ponen tarjetas y Wilmer contesta con una letra desde el iPhone. Reemplaza las tandas de «Tu turno en Homecoming» de App. Se publica como Artifact de claude.ai **una vez**; después los chats escriben en su base con `ArtifactData` (ver `FORMATO.md`). Esta carpeta solo construye y prueba en local: no publica nada.

## Qué hay

| Archivo | Para qué |
|---|---|
| `plantilla.html` | La página, legible, con `__COPIA__` donde va la copia. Es la fuente: los cambios se hacen aquí. |
| `armar.py` | Revisa los datos, compacta la plantilla (sin sangrías ni comentarios) y escribe la página con la copia adentro. Repetible. Con `--real` se detiene si la copia trae algo de ejemplo. |
| `index.html` | La página armada con los datos de ejemplo (53 KB): es la que usan las pruebas. **No se publica.** Tope: 60 KB (`armar.py` se detiene si lo pasa). |
| `tarjetas.json` | Datos de ejemplo para probar: 9 tarjetas que dicen «Ejemplo», el camino de v7.60 a la beta (del orden de construcción del spec de App) y los chats. |
| `tarjetas-real.json` | Lo que va en la copia que se publica: las tres `meta` reales (el camino con v7.60 en curso y v7.73 flexible, los tres chats de Homecoming, sin choque) y **ninguna tarjeta**. Las tarjetas las siembra Tablero en la base. «Dudas de Claude Code (Wilmer)» no va en «Qué chat abrir»: no es de Homecoming y su título lleva el nombre (K19 revisa que `publicar.html` no diga «Wilmer»). |
| `publicar.html` | La página que se publica (49 KB), armada con `tarjetas-real.json` y `--real`. Está en git a propósito. |
| `FORMATO.md` | Para App y Diseño: cómo se escribe, se mueve y se lee una tarjeta. |
| `prueba/correr.py` | 40 casos (Playwright y `assert`) y 70 sabotajes. |
| `prueba/claude_falso.js` | El `window.claude` falso, estricto, hecho con `claude.d.ts`, `db.d.ts` y `user.d.ts` (contrato 0.2.75). |
| `prueba/capturas/` | 390 claro, 390 oscuro, 320 claro y 1000 claro. |
| `prueba/sabotajes-salida.txt` | La salida completa de la última corrida con copias saboteadas. |

`prueba/relleno/`, `prueba/saboteadas/` y `prueba/xss/` los crea la prueba; no hace falta guardarlos.

## Qué muestra

1. Arriba: «Tablero de Homecoming» y «Al día: 12 oct, 9:45 p. m.» (de `meta/tablero.fecha`, en hora de Costa Rica).
2. Si `meta/tablero.choque` tiene texto, el aviso «Choque entre chats», antes que todo lo demás.
3. Si la base trae tarjetas que la página no pudo leer (`chat` que no existe, como «Diseno» sin ñ; `columna` que no existe; `id` con un carácter que no vale, como el punto; sin `titulo`), una línea de aviso justo debajo del choque: «1 tarjeta no se pudo leer. Tablero la revisa.» o «N tarjetas no se pudieron leer. Tablero las revisa.». Se va sola cuando la tarjeta se arregla o se borra.
4. «El camino a la beta»: una tira con un tramo por versión (se ve entera a 320 px) y debajo las paradas con versión, nombre y estado en palabras, que se deslizan dentro de su caja y abren mostrando la que está en curso. Hecha: llena; en curso: albaricoque con borde; falta: vacía; flexible: punteada.
5. «Qué chat abrir»: una línea por chat, título y para qué es.
6. Las cuatro columnas. En el teléfono, una pestaña por columna con su número; abre en «Te toca» la primera vez y después recuerda la última (en `localStorage`, con `try`). Desde 900 px, las cuatro lado a lado.
7. En «Te toca»: primero las que faltan, por `orden`; abajo, aparte, «Ya contestaste: espera al chat».
8. Cada tarjeta: el chat con su color (App índigo, Diseño albaricoque, Tablero verde: tokens de la app), «Frena v7.61 · PM6», título, contexto, ejemplos, fotos con pie, el botón del enlace, la pregunta, las letras (la recomendada con «Recomendada» y su porqué), la nota con «Guardar nota» y «Guardada · hh:mm».
9. Abajo: «Copiar mis respuestas (n)».

## Cómo se arma

```
python3 armar.py                                     # tarjetas.json + plantilla.html -> index.html (para las pruebas)
python3 armar.py --datos otro.json --salida /ruta/otro.html
python3 armar.py --real --datos tarjetas-real.json --salida publicar.html   # la página que se publica
python3 armar.py --real                              # lo mismo: --real usa esos dos por omisión
```

- La copia va en `<script type="application/json" id="copia">`, con cada `<` escrito `<`: un `</script>` dentro de un texto no corta el bloque.
- `armar.py` se detiene si un id no sirve o está repetido, si no empieza con el prefijo de su chat, si una letra no es de la A a la F, si la columna, el chat o el estado del camino no existen, si una foto no empieza con `/_blob/` o `https://`, si un enlace no es `https://`, o si la página pasa de 60 KB.
- **`--real`** arma lo que se publica y se detiene si alguna tarjeta de la copia dice «Ejemplo» (o «ejemplo», salvo en «por ejemplo») en el título o el contexto, o si una foto empieza con `/_blob/ejemplo`: la copia es lo que Wilmer ve si la base no contesta, y esas fotos no existen en el Artifact. `tarjetas.json` se queda como está para las pruebas; con `--real` no pasa. `tarjetas-real.json` ya trae `"tarjetas": []`; si el chat Tablero le agrega tarjetas, tienen que ser reales.
- **Cuando cambie `meta/tablero.fecha`** o el camino en la base, la copia queda vieja: se actualiza `tarjetas-real.json` y se vuelve a armar y a publicar solo si hace falta (la copia solo se ve si la base no contesta).

## Cómo se prueba

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome   # en el contenedor de la web; no hace falta playwright install
python3 prueba/correr.py                 # 40 casos contra index.html, y las 4 capturas
python3 prueba/correr.py --solo K27 K28  # algunos casos
python3 prueba/correr.py --sabotajes     # cada caso tiene que FALLAR con alguna copia saboteada (unos 10 minutos)
python3 prueba/correr.py --sabotaje S32  # una sola copia saboteada
```

- Servidor local en un puerto al azar. Sirve la página dentro del mismo esqueleto que agrega la publicación, las fotos `/_blob/<nombre>` (imágenes de relleno hechas con Pillow) y la «base» (`/__db/*`), que sobrevive a recargas y que Python cambia en vivo para probar `onSnapshot`. Nada sale a internet: lo de otro sitio se anota y contesta 404.
- El falso es estricto: un miembro que no está en los `.d.ts` (`db.leerTodo`), `onSnapshot` sin función de error, más de 64 suscripciones, `limit` fuera de 1..1000, dos escrituras a la vez al mismo documento o un `update`/`delete` de la página son violaciones, y cada caso termina exigiendo cero violaciones y cero errores de consola. Las instantáneas llegan congeladas. Modos: `ok`, `nulo`, `sinclaude`, `falla` (con `codigo`), `lectura`, `lento`; suscripciones `snap: error | mudo | cache-vacio`; lectura de respuestas `get: rechaza | cuelga`; `set: cuelga`.

### Los casos

| Caso | Qué comprueba |
|---|---|
| K01 | Título, «Al día», camino, chats, pestañas con su número, cada tarjeta con todos sus campos, en orden; «Copiar» al final. |
| K02–K04 | Tocar una letra escribe `{letra, nota, fecha, titulo, chat}` en `respuestas/{id}` (con el chat de la tarjeta, para que cada chat pida solo las suyas); recargar y otro teléfono la traen; «Guardar nota» (también en tarjetas sin pregunta). |
| K05 | Sin `db` (`null` o sin `window.claude`): la copia, «Copia guardada en la página, del 12 oct, 9:45 p. m. Aquí la base no está disponible.», el aviso y el texto de «Copiar». |
| K06–K07 | Escritura rechazada: aviso, copia local, un solo reintento con `unavailable`, ninguno con otro código. |
| K08 | Sin desplazamiento horizontal y con margen de 16 px a 320, 390 y 700, en cada pestaña. |
| K09 | Claro, oscuro y `data-theme` en las dos direcciones. |
| K10 | Un recorrido completo sin errores; cuatro suscripciones, ni una más. |
| K11 | HTML y `</script>` en `tarjetas.json` (la copia) salen como texto. |
| K12 | Una foto que no carga deja el pie y un aviso. |
| K13 | Una escritura a la vez por documento, solo si algo cambió. |
| K14 | Con `use()` sin contestar se ve la copia y «Conectando…»; lo tocado entretanto se guarda y le gana a la base. |
| K15 | `can("data.write")` = `false` no escribe; `null` sí. |
| K16 | `localStorage` que lanza: guarda, cambia de pestaña y copia igual. |
| K17 | Lo que no llegó a la base se sube al reabrir; si la base es más nueva, gana la base. |
| K18 | Contrato del visor, < 60 KB, sin `?.`, `??` ni lookbehind, tokens claro y oscuro iguales a los de la app, colores solo por tokens, sin nombres de modelos en los archivos, sin `.xlsx`, sin «Wilmer» en la página. |
| K19 | `armar.py`: escapa `<`, es repetible, rechaza 8 clases de datos malos y lo que pasa de 60 KB; `index.html` y `publicar.html` al día; `--real` acepta «por ejemplo» y rechaza «Ejemplo» en título o contexto, una foto `/_blob/ejemplo` y `tarjetas.json` entero (también desde la línea de comandos); `tarjetas-real.json` sin tarjetas y con el camino pedido. |
| K20–K22 | 44 px, anillo de foco, `reduced-motion`. |
| K23 | «Copiar mis respuestas (n)»: `writeText` dentro del clic; si falla, el texto seleccionado. |
| K24 | Respuestas raras en la base (letra Z o F que la tarjeta no tiene, HTML, nota de 100 000, fecha rota): no marcan nada, no se ejecutan, y la Z no vuelve a la base al guardar una nota. |
| K25 | Cuatro pestañas con número («Te toca» cuenta lo que falta y baja al contestar); una columna visible a la vez; a 1000 y 1280 px, las cuatro lado a lado. |
| K26 | «Te toca» por `orden`; las contestadas abajo bajo «Ya contestaste: espera al chat»; la que contestás ahora no salta aunque la página se vuelva a pintar; al reabrir, baja. |
| K27 | Una tarjeta nueva por `onSnapshot` aparece sin recargar, en su lugar; `meta/tablero` cambia «Al día» en vivo; sin suscripciones de más. |
| K28 | Una tarjeta que cambia de columna se mueve; una que cambia se rehace; el borrador y el foco de otra no se pierden; una borrada se va. |
| K29 | Letra Z, `javascript:` y `http:` en el enlace, fotos de otro sitio, `data:` o relativas, HTML, columna o chat inventados, sin título, id con espacio, textos enormes, orden raro, meta rota y 500 tarjetas: nada se ejecuta ni rompe. |
| K30 | Sin base, con error, sin respuesta (12 s), vacía (el vacío explicado, no la copia) y con una primera entrega vacía de la caché (no borra la copia). |
| K31 | El camino a 320 px: la tira entera, las paradas se deslizan dentro de su caja con la de ahora a la vista, la página quieta, cuatro dibujos distintos. |
| K32 | Pestañas con flechas, Inicio y Fin, foco visible; la elegida se recuerda; sin `localStorage` abre en «Te toca». |
| K33 | De día y de noche, 20 tipos de texto con contraste de 4,5:1 o más y un color por chat. |
| K34 | El choque sale arriba, antes del camino, y se va en vivo cuando se vacía. |
| K35 | Lectura de respuestas que rechaza o no contesta, escritura que no contesta: la página no se queda pegada (tope de 8 s) y sube lo pendiente. |
| K36 | Una URL, una ruta o 300 letras (también 300 «W») seguidas en cada campo de texto (título, contexto, pregunta, opciones y su «porque», ejemplos, pie, texto del enlace, versión, código, choque, chats y camino), a 320, 390 y 1000 px, en las cuatro columnas: sin desplazamiento horizontal y con margen de 16 px. |
| K37 | 100 000 espacios en medio de un contexto y de una nota: la página abre en menos de 2 s (el recorte con `/^\s+\|\s+$/` tardaba 17 s). |
| K38 | `user.can()` que nunca contesta: la tarjeta no se queda en «Guardando…» ni arriba en «Conectando…»; pasado el tope sigue como con `null` y escribe. |
| K39 | Una respuesta que quedó sin subir de una tarjeta que ya no está se sube con su título y su chat (los guarda la copia local). |
| K40 | Tarjetas de la base que no se pueden leer (`chat: "Diseno"`, `columna: "te toca"`, id `app-v7.61-x`): la buena sale, la línea dice «3 tarjetas no se pudieron leer. Tablero las revisa.», va debajo del choque y antes del camino; al arreglar una baja a 2, con una sola dice «1 tarjeta no se pudo leer. Tablero la revisa.», al borrar la última se va sin recargar; sin la base (copia) no sale; a 320 px de día y de noche sin desplazamiento horizontal, con margen de 16 px y contraste de 4,5:1; si todas son malas (12) sale el vacío explicado y además la línea; ids `__proto__` y `constructor` se descartan, se cuentan y no rompen nada. |

### Cada caso se vio fallar

`--sabotajes` hace 70 copias de la plantilla con un daño cada una (y dos de `armar.py`: S23 y S66) y corre los casos que deberían romperse. Se detiene con error si algún caso nunca falla. El resultado está en `prueba/sabotajes-salida.txt`; la tabla de qué sabotaje hace fallar cada caso está al final de ese archivo. Ese archivo es de la corrida con 69: S70 (quita la línea de las tarjetas que no se pudieron leer; solo K40 lo ve) se corrió aparte con `--sabotaje S70` y falla K40; falta volver a correr `--sabotajes` entero para ponerlo en el archivo.

## Cómo se publica (lo hace el chat Tablero, después de `revisor-entrega`)

1. `python3 armar.py --real` (arma `publicar.html` con `tarjetas-real.json` y se detiene si queda algo de ejemplo), `python3 armar.py` y `python3 prueba/correr.py` (40 de 40; K19 revisa que `index.html` y `publicar.html` estén al día).
2. Artifact `publish` de `docs/tablero/kanban/publicar.html` (**no** `index.html`, que trae las tarjetas de ejemplo), en un enlace nuevo, con
   `capabilities: {"db": {}, "user": {}, "assets": {}}` e `icon: "board"`.
   - `db`: las reglas por omisión (lee quien puede abrirla; escribe Contributor o más). Wilmer es el dueño y `ArtifactData` escribe como él.
   - `user`: la página solo usa `user.can("data.write")`, que no necesita la declaración; se deja porque el encargo lo pide y no cambia nada.
   - `assets`: para que los chats suban fotos; la página no lo usa. **Ojo:** según `assets.d.ts`, una página que lo declara queda dentro de la organización y no se puede compartir por enlace público.
3. Sembrar con un `batch`: un `set` por tarjeta en `tarjetas`, y `meta/tablero`, `meta/camino`, `meta/chats`.
4. Una lectura (`list` de `tarjetas` y de `respuestas`) y abrir la página: tiene que decir «Al día: …», no «Copia guardada…».
5. Poner el enlace en `FORMATO.md` (`<URL>`) y avisar a App y a Diseño.

## Decisiones que tomé donde el encargo no decía

- **Orden dentro de la tarjeta.** El encargo enumera pregunta, fotos, opciones…, enlace. Dejé la pregunta justo encima de los botones (como en «Tu turno», probado en el iPhone) y el botón del enlace después del contexto y las fotos, antes de la pregunta: primero abrís la maqueta, después contestás.
- **La tarjeta no salta bajo el dedo.** Al contestar en «Te toca», la tarjeta se queda donde está en esa visita (marcada y con «Guardada»); baja a «Ya contestaste» la próxima vez que abrás la página. El número de la pestaña sí baja enseguida.
- **«Te toca · n» cuenta lo que falta contestar**; las otras pestañas cuentan todas sus tarjetas.
- **Contestada** = tiene una letra válida para esa tarjeta, o una nota guardada si la tarjeta no tiene botones. Una nota sola en una tarjeta con botones no la manda abajo.
- **Base vacía ≠ base caída.** Si la base contesta sin tarjetas, sale el vacío explicado («Todavía no hay tarjetas. Las ponen los chats…»), no la copia. La copia sale mientras la base no contesta, sin `db`, con error o pasados 12 s. Una primera entrega vacía «de la caché» (`fromCache`) no borra la copia.
- **Tarjetas que no se pueden leer (A2 de la revisión; Wilmer eligió «A» el 12 oct, 5:06 p. m.).** `recibirTarjetas` cuenta las tarjetas de la base que descarta y `pintarCabecera` muestra la línea (`#aviso-tarjetas`, con `textContent`) justo debajo del choque. Solo cuenta lo que entrega la base: no la copia guardada en la página (eso lo revisa `armar.py`), ni un documento borrado (ya no viene en la lista). Un id como `__proto__` o `constructor` pasa la regla del id pero la página siempre lo descartó; ahora también se cuenta. Si todas son malas, sale el vacío explicado de siempre y además la línea. Mientras la base no contesta, la línea no sale. Usa el estilo que ya tenía el estado «falla» de la línea de guardado (fondo `--apricot-soft`, círculo «!» con `--apricot`): sin CSS ni colores nuevos. Los dos textos los aprobó Wilmer tal cual. No cuenta una tarjeta que se lee pero está a medias (con `opciones` y sin `pregunta`: sale sin botones).
- **Meta que falta en la base.** Sin `meta/camino` o `meta/chats`, se quedan los de la copia. Sin `meta/tablero`, «Al día» usa la `fecha` más nueva de las tarjetas y no hay choque.
- **Si la suscripción muere después de haber llegado**, la página se queda con lo último y lo dice («La base dejó de contestar: volvé a abrir la página para ver lo nuevo.»). No se vuelve a suscribir sola.
- **Respuestas:** una lectura al abrir (`collection("respuestas").limit(1000).get()`), con la misma lógica de App por documento. No son en vivo: otro teléfono las ve al recargar. Cada respuesta que escribe la página lleva también `chat` (el de la tarjeta), para que App, Diseño y Tablero lean solo las suyas con `where` (ver `FORMATO.md`).
- **Hecho** se dibuja igual que las otras columnas (con su nota): los chats deciden qué ponen.
- **Hora.** «Al día» en hora de Costa Rica (UTC−6, calculada sin `Intl`). «Guardada · hh:mm» en la hora del teléfono, como App. Meses abreviados con «set» (setiembre).
- **Colores.** Cada chat con un token de la app: App `--accent`, Diseño `--apricot`, Tablero `--green` (agregué `--green`, `--green-soft` y `--line` con los valores de `app/index.html`). El camino no usa colores de chat: llena, a medias (albaricoque con borde), vacía, punteada, y el estado en palabras.
- **Textos míos:** «Choque entre chats», «El camino a la beta», «n de m hechas · ahora: …», «Qué chat abrir», «Frena v7.61», «Tu nota (opcional)» (tarjetas sin pregunta), los vacíos de cada columna, «No te queda nada por contestar.», «Todavía no hay tarjetas…», «Buscando lo de hoy…», «Aquí la base no está disponible.», «La base no respondió.», «Tus respuestas se guardan aquí y cada chat lee las suyas.», «Abrir el enlace» (enlace sin texto). La línea de «Copiar» empieza con «Tablero de Homecoming (fecha)» en vez de «Tu turno en Homecoming».
- **Límites:** título 200, contexto 1500, pregunta 400, opción 300, pie 300 caracteres; 8 fotos, 12 ejemplos, 60 versiones, 12 chats. La página no exige el prefijo del id (lo exige `armar.py`); acepta ids de hasta 120 caracteres con letras, números, `-` y `_`.
- **Peso.** La plantilla legible pesa 55 KB; `armar.py` la compacta (sangrías y comentarios) y `index.html` queda en 53 KB con las 9 tarjetas de ejemplo; `publicar.html`, sin tarjetas, en 49 KB. Caben unas 10 a 15 tarjetas más en la copia antes del tope.

## No comprobado

- **iPhone, Safari y el visor real de claude.ai.** Todo se probó en Chromium (Linux) con un `window.claude` falso que sigue los `.d.ts`, no el real.
- **`onSnapshot` real:** cuándo llega la primera entrega, si la primera viene de la caché vacía, cada cuánto refresca sin tiempo real. El falso pregunta cada 120 ms.
- **`Query.get()` real con `limit(1000)`** para leer las respuestas, y qué devuelve sin documentos.
- **Las fotos subidas en el iPhone:** la subida real (12 oct, 4:40 p. m.) devolvió `"/_blob/" + id` como `url`, y la foto quedó en la tarjeta `tab-mirar-tablero`. Que se vea en el visor del iPhone no está comprobado: esa tarjeta le pide a Wilmer que avise si no carga. Una foto `https://` de otro sitio la bloquea el visor (CSP).
- **`color-mix()`** (fondo de las columnas a 900 px o más): Safari viejo lo ignora y usa `--hair`.
- **Que los chats puedan escribir sin que Wilmer apruebe** cada `batch`: el chat Tablero sembró 8 documentos en un `batch` sin que se pidiera aprobación (modo automático). En App y Diseño depende de los permisos de cada sesión.
- **La línea de tarjetas que no se pudieron leer, en el visor real.** Se probó con el `window.claude` falso: ahí un documento borrado desaparece de la lista de `onSnapshot`. Que el visor real haga lo mismo (y no entregue un documento sin datos) no está comprobado; tampoco el aspecto en el iPhone (en Chromium, 390 px, de día y de noche, se ve igual de legible que la línea de guardado).
- **Revisión independiente:** `revisor-entrega` revisó la primera versión (a42ebce); los arreglos los hizo un agente del modelo rápido y los revisaron el chat Tablero y `revisor-entrega` otra vez antes de mostrársela a Wilmer (`docs/tablero/revisiones/2026-10-12-kanban-2.md`).
- **Lectura con `where` en la base real (12 oct):** `query` con `[["chat","==","Tablero"],["fecha",">",…]]` devolvió las 5 tarjetas de Tablero; con la fecha igual a la de las tarjetas, 0 (el `>` es estricto); con `chat == "App"`, 0; sobre `respuestas` con `"Diseño"` (con ñ), 0 sin error. Falta verla con respuestas de verdad.

## Pendiente (espera decisión de Wilmer)

Nada por ahora. La única que había, A2 de la revisión (una tarjeta mal escrita desaparecía sin avisar), Wilmer la resolvió el 12 oct con la opción «A» y quedó hecha (ver «Tarjetas que no se pueden leer» arriba). `FORMATO.md` sigue diciendo solo que la página ignora la tarjeta; falta que diga también que arriba sale la línea (no se tocó en esta tanda).
