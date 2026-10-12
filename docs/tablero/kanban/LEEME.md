# Tablero de Homecoming (el kanban)

Una sola página donde los tres chats (App, Diseño y Tablero) ponen tarjetas y Wilmer contesta con una letra desde el iPhone. Reemplaza las tandas de «Tu turno en Homecoming» de App. Se publica como Artifact de claude.ai **una vez**; después los chats escriben en su base con `ArtifactData` (ver `FORMATO.md`). Esta carpeta solo construye y prueba en local: no publica nada.

## Qué hay

| Archivo | Para qué |
|---|---|
| `plantilla.html` | La página, legible, con `__COPIA__` donde va la copia. Es la fuente: los cambios se hacen aquí. |
| `armar.py` | Revisa `tarjetas.json`, compacta la plantilla (sin sangrías ni comentarios) y escribe `index.html` con la copia adentro. Repetible. |
| `index.html` | La página armada (52 KB). Es lo que se publica. Tope: 60 KB (`armar.py` se detiene si lo pasa). |
| `tarjetas.json` | Datos de ejemplo para probar: 9 tarjetas que dicen «Ejemplo», el camino de v7.60 a la beta (del orden de construcción del spec de App) y los chats. |
| `FORMATO.md` | Para App y Diseño: cómo se escribe, se mueve y se lee una tarjeta. |
| `prueba/correr.py` | 35 casos (Playwright y `assert`) y 60 sabotajes. |
| `prueba/claude_falso.js` | El `window.claude` falso, estricto, hecho con `claude.d.ts`, `db.d.ts` y `user.d.ts` (contrato 0.2.75). |
| `prueba/capturas/` | 390 claro, 390 oscuro, 320 claro y 1000 claro. |
| `prueba/sabotajes-salida.txt` | La salida completa de la última corrida con copias saboteadas. |

`prueba/relleno/`, `prueba/saboteadas/` y `prueba/xss/` los crea la prueba; no hace falta guardarlos.

## Qué muestra

1. Arriba: «Tablero de Homecoming» y «Al día: 12 oct, 9:45 p. m.» (de `meta/tablero.fecha`, en hora de Costa Rica).
2. Si `meta/tablero.choque` tiene texto, el aviso «Choque entre chats», antes que todo lo demás.
3. «El camino a la beta»: una tira con un tramo por versión (se ve entera a 320 px) y debajo las paradas con versión, nombre y estado en palabras, que se deslizan dentro de su caja y abren mostrando la que está en curso. Hecha: llena; en curso: albaricoque con borde; falta: vacía; flexible: punteada.
4. «Qué chat abrir»: una línea por chat, título y para qué es.
5. Las cuatro columnas. En el teléfono, una pestaña por columna con su número; abre en «Te toca» la primera vez y después recuerda la última (en `localStorage`, con `try`). Desde 900 px, las cuatro lado a lado.
6. En «Te toca»: primero las que faltan, por `orden`; abajo, aparte, «Ya contestaste: espera al chat».
7. Cada tarjeta: el chat con su color (App índigo, Diseño albaricoque, Tablero verde: tokens de la app), «Frena v7.61 · PM6», título, contexto, ejemplos, fotos con pie, el botón del enlace, la pregunta, las letras (la recomendada con «Recomendada» y su porqué), la nota con «Guardar nota» y «Guardada · hh:mm».
8. Abajo: «Copiar mis respuestas (n)».

## Cómo se arma

```
python3 armar.py                                     # tarjetas.json + plantilla.html -> index.html
python3 armar.py --datos otro.json --salida /ruta/otro.html
```

- La copia va en `<script type="application/json" id="copia">`, con cada `<` escrito `<`: un `</script>` dentro de un texto no corta el bloque.
- `armar.py` se detiene si un id no sirve o está repetido, si no empieza con el prefijo de su chat, si una letra no es de la A a la F, si la columna, el chat o el estado del camino no existen, si una foto no empieza con `/_blob/` o `https://`, si un enlace no es `https://`, o si la página pasa de 60 KB.
- **Antes de publicar**, el chat Tablero cambia `tarjetas.json` por las tarjetas reales (o la deja con `"tarjetas": []`) y vuelve a armar: la copia es lo que Wilmer ve si la base no contesta. Las fotos de ejemplo (`/_blob/ejemplo-…`) no existen en el Artifact: con la base caída saldrían con «La foto no cargó».

## Cómo se prueba

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome   # en el contenedor de la web; no hace falta playwright install
python3 prueba/correr.py                 # 35 casos contra index.html, y las 4 capturas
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
| K02–K04 | Tocar una letra escribe `{letra, nota, fecha, titulo}` en `respuestas/{id}`; recargar y otro teléfono la traen; «Guardar nota» (también en tarjetas sin pregunta). |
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
| K19 | `armar.py`: escapa `<`, es repetible, rechaza 8 clases de datos malos y lo que pasa de 60 KB; `index.html` al día. |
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

### Cada caso se vio fallar

`--sabotajes` hace 60 copias de la plantilla con un daño cada una (y una de `armar.py`) y corre los casos que deberían romperse. Se detiene con error si algún caso nunca falla. El resultado está en `prueba/sabotajes-salida.txt`; la tabla de qué sabotaje hace fallar cada caso está al final de ese archivo.

## Cómo se publica (lo hace el chat Tablero, después de `revisor-entrega`)

1. `tarjetas.json` con lo real, `python3 armar.py`, `python3 prueba/correr.py` (35 de 35).
2. Artifact `publish` de `docs/tablero/kanban/index.html`, en un enlace nuevo, con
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
- **Meta que falta en la base.** Sin `meta/camino` o `meta/chats`, se quedan los de la copia. Sin `meta/tablero`, «Al día» usa la `fecha` más nueva de las tarjetas y no hay choque.
- **Si la suscripción muere después de haber llegado**, la página se queda con lo último y lo dice («La base dejó de contestar: volvé a abrir la página para ver lo nuevo.»). No se vuelve a suscribir sola.
- **Respuestas:** una lectura al abrir (`collection("respuestas").limit(1000).get()`), con la misma lógica de App por documento. No son en vivo: otro teléfono las ve al recargar.
- **Hecho** se dibuja igual que las otras columnas (con su nota): los chats deciden qué ponen.
- **Hora.** «Al día» en hora de Costa Rica (UTC−6, calculada sin `Intl`). «Guardada · hh:mm» en la hora del teléfono, como App. Meses abreviados con «set» (setiembre).
- **Colores.** Cada chat con un token de la app: App `--accent`, Diseño `--apricot`, Tablero `--green` (agregué `--green`, `--green-soft` y `--line` con los valores de `app/index.html`). El camino no usa colores de chat: llena, a medias (albaricoque con borde), vacía, punteada, y el estado en palabras.
- **Textos míos:** «Choque entre chats», «El camino a la beta», «n de m hechas · ahora: …», «Qué chat abrir», «Frena v7.61», «Tu nota (opcional)» (tarjetas sin pregunta), los vacíos de cada columna, «No te queda nada por contestar.», «Todavía no hay tarjetas…», «Buscando lo de hoy…», «Aquí la base no está disponible.», «La base no respondió.», «Tus respuestas se guardan aquí y cada chat lee las suyas.», «Abrir el enlace» (enlace sin texto). La línea de «Copiar» empieza con «Tablero de Homecoming (fecha)» en vez de «Tu turno en Homecoming».
- **Límites:** título 200, contexto 1500, pregunta 400, opción 300, pie 300 caracteres; 8 fotos, 12 ejemplos, 60 versiones, 12 chats. La página no exige el prefijo del id (lo exige `armar.py`); acepta ids de hasta 120 caracteres con letras, números, `-` y `_`.
- **Peso.** La plantilla legible pesa 55 KB; `armar.py` la compacta (sangrías y comentarios) y la página armada queda en 52 KB con las 9 tarjetas de ejemplo. Caben unas 10 a 15 tarjetas más en la copia antes del tope.

## No comprobado

- **iPhone, Safari y el visor real de claude.ai.** Todo se probó en Chromium (Linux) con un `window.claude` falso que sigue los `.d.ts`, no el real.
- **`onSnapshot` real:** cuándo llega la primera entrega, si la primera viene de la caché vacía, cada cuánto refresca sin tiempo real. El falso pregunta cada 120 ms.
- **`Query.get()` real con `limit(1000)`** para leer las respuestas, y qué devuelve sin documentos.
- **El `url` que devuelve subir una foto** con `asset: true`: la página acepta `/_blob/…` y `https://…`; no vi cuál da la herramienta. Una foto `https://` de otro sitio la bloquea el visor (CSP).
- **`color-mix()`** (fondo de las columnas a 900 px o más): Safari viejo lo ignora y usa `--hair`.
- **Que los chats puedan escribir sin que Wilmer apruebe** cada `batch`: depende de los permisos de cada sesión.
- **Revisión independiente:** la página y las pruebas las hizo el mismo agente. Falta `revisor-entrega` (regla 12), antes de mostrarla.
