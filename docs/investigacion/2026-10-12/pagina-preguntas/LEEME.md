# Tu turno en Homecoming

Una página para que Wilmer vea en qué trabaja Claude y conteste preguntas con una letra desde el iPhone. Se publica como Artifact de claude.ai. Esta carpeta solo construye y prueba en local: no publica nada.

## Qué hay

| Archivo | Para qué |
|---|---|
| `datos.json` | El contenido. Para una tanda nueva solo se cambia este archivo. |
| `plantilla.html` | La página, con `__DATOS__` donde van los datos. |
| `armar.py` | Mete `datos.json` en la plantilla y escribe `index.html`. Revisa que los datos sirvan. |
| `index.html` | La página armada (30 KB, sin contar fotos). Es lo que se publica. |
| `fotos/` | Las capturas que cita `datos.json`. Las trae otro agente. |
| `prueba/correr.py` | Las pruebas (Playwright y `assert`). |
| `prueba/claude_falso.js` | El `window.claude` falso, hecho con `claude.d.ts`, `db.d.ts` y `user.d.ts`. |
| `prueba/hacer_relleno.py` | Imágenes de relleno en `prueba/relleno/` (nunca en `fotos/`). |
| `prueba/capturas/` | 4 capturas: 390 claro, 390 oscuro, 320 claro y modo sin guardado (390). |
| `prueba/sabotajes-salida.txt` | La salida completa de la corrida con copias saboteadas. |

## Cómo se arma

```
python3 armar.py            # datos.json + plantilla.html -> index.html
python3 armar.py --datos otro.json --salida /ruta/otro.html
```

- Los datos van en `<script type="application/json" id="datos">`. Cada `<` se escribe `<`, así que `</script>` o `<!--` dentro de un texto no pueden cortar el bloque. `JSON.parse` devuelve el texto original.
- `armar.py` se detiene si un `id` no sirve como ruta de la base (letras, números y `_ - . ~ : @ +`), si hay ids o letras repetidos, o si falta un campo. Avisa si falta un archivo de `fotos/`.
- Cada tanda usa ids nuevos (`p3-...`). Las respuestas viven en la base del Artifact por id: si repetís un id, la página muestra la respuesta vieja.
- El campo `tanda` de `datos.json` no se usa.

## Cómo se prueba

```
python3 prueba/correr.py                  # 25 casos contra index.html, y saca las 4 capturas
python3 prueba/correr.py --solo C02 C13   # algunos casos
python3 prueba/correr.py --sabotajes      # cada caso tiene que FALLAR con alguna copia saboteada
python3 prueba/correr.py --sabotaje S06   # una sola copia saboteada
python3 prueba/correr.py --relleno        # fotos de relleno en vez de las de fotos/
```

- Chromium en `/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Un navegador a la vez.
- Servidor local en un puerto al azar entre 20000 y 60000. Sirve el esqueleto del visor (`<!doctype html>...<body>` + `index.html` + `</body></html>`, con el reset que describe el contrato de Artifact) y guarda la «base» en el servidor, para que sobreviva a recargas y a «otro teléfono» (contexto nuevo).
- Los casos cuentan preguntas, opciones, ejemplos y fotos desde `datos.json`. El caso de guardar usa `p2-reglas-montos` (la otra pregunta es `p0-prueba`). Para otra tanda: `TTH_ID_GUARDAR=... TTH_ID_PRUEBA=... python3 prueba/correr.py`. Esa pregunta necesita opciones A y B, 2 fotos y 1 ejemplo; si no, la prueba se detiene y lo dice.
- Con las fotos que ya hay en `fotos/` la prueba usa esas. `prueba/relleno/` solo entra si falta el archivo o con `--relleno`.

### El `window.claude` falso

Estricto a propósito. Si la página llama algo que el contrato no tiene, la prueba falla:

- `window.claude` solo trae `use`, congelado. `use("db")` y `use("user")` dan un espacio de nombres congelado; cualquier otro nombre da `null`.
- Leer un miembro que no existe (`db.leerTodo`) anota una violación y cada caso termina exigiendo cero violaciones.
- `doc()` lanza `TypeError` con rutas de número impar o caracteres no permitidos.
- `set()` exige un objeto plano, JSON puro (sin `undefined`) y menos de 256 KiB. Dos escrituras a la vez al mismo documento son una violación. Los rechazos son `{code, message}`, no `Error`.
- Modos: `ok`, `nulo` (`use` da `null`), `falla` (`set` rechaza; `codigo` elige el código, por omisión `unavailable`). Agregué tres: `lectura` (`user.can("data.write")` da `false`), `lento` (`use` no contesta hasta que la prueba lo suelta) y `sinclaude` (no existe `window.claude`). También se puede fijar `can: null`, un portapapeles que rechaza o no existe, y un `localStorage` que lanza `SecurityError`.

## Los 25 casos

Todos pasan contra `index.html`.

| Caso | Qué comprueba |
|---|---|
| C01 | Preguntas, opciones, ejemplos, fotos, pies y listas salen de `datos.json`, en orden; «Lo que sigue» es `<ol>`; «Copiar mis respuestas» va al final. |
| C02 | Tocar A escribe `{letra, nota, fecha ISO, titulo}` en `respuestas/{id}`, marca el botón y dice «Guardada · hh:mm». |
| C03 | Recargar deja la A marcada y no escribe de nuevo. Un contexto sin copia local la trae de la base. |
| C04 | «Guardar nota» guarda la nota con o sin letra; vuelve al recargar; sin nada que guardar avisa. |
| C05 | Con `use()` en `null`, o sin `window.claude`: aviso arriba, «No se guardó aquí…» en la tarjeta, y la copia trae la respuesta con el formato pedido. |
| C06 | Con la escritura rechazada: aviso en la tarjeta y arriba, copia local intacta, un solo reintento. |
| C07 | Un rechazo que no es `unavailable` no se reintenta. |
| C08 | Sin desplazamiento horizontal a 320 y 390; margen de 16 px; ejemplos apilados (lado a lado desde 480); fotos dentro. |
| C09 | El fondo del `body` cambia entre claro y oscuro, y `data-theme` gana sobre el sistema. |
| C10 | Un recorrido completo no deja errores de consola. |
| C11 | `<img onerror>` y `</script>` en cada texto de `datos.json` salen como texto. |
| C12 | Una foto que da 404 deja el pie y un aviso corto, sin ícono roto. |
| C13 | Tres toques en el mismo instante dan una sola escritura; repetir la letra o «Guardar nota» sin cambios no escribe. |
| C14 | Con `use()` sin contestar la página ya se ve («Conectando…»); lo tocado entretanto se guarda y le gana a la base. |
| C15 | `can("data.write")` = `false` no intenta escribir; `null` sigue guardando. |
| C16 | Con `localStorage` que lanza, la página guarda y copia igual. |
| C17 | Lo que no llegó a la base se sube al reabrir; si la base tiene algo más nuevo, gana la base. |
| C18 | Contrato del visor (sin `doctype`/`html`/`head`/`body`, título primero, menos de 60 KB, sin `alert`/`innerHTML`/recursos externos), tokens claro y oscuro iguales a los de la app. |
| C19 | `armar.py` escapa `<`, es repetible, rechaza datos malos, e `index.html` está al día. |
| C20 | Todo botón y campo mide 44 px o más a 320 y 390. |
| C21 | Con teclado, cada parada tiene anillo de foco. |
| C22 | Con `prefers-reduced-motion` no hay transiciones. |
| C23 | `writeText` corre en la tarea del clic; si rechaza o no existe, el texto sale seleccionado con «Mantené el dedo sobre el texto y tocá Copiar». |
| C24 | Letras inventadas, notas de 100 000 caracteres, fechas rotas y HTML que vengan de la base no se ejecutan ni se aceptan. |
| C25 | «Contestaste X de Y» cuenta las preguntas de `datos.json`. |

## Cada caso se vio fallar

Con `--sabotajes` se hacen 31 copias de la plantilla con un daño cada una (sin escribir en la base, `innerHTML`, `localStorage` sin `try`, botones de 30 px, etc.). Cada copia corre los casos que debería romper. La prueba se detiene con error si algún caso nunca falla. Resultado de la última corrida (`prueba/sabotajes-salida.txt`):

| Caso | Falla con |
|---|---|
| C01 | S20 preguntas en orden inverso |
| C02 | S01 no escribe en la base · S26 llama algo que no existe en `db` |
| C03 | S01 |
| C04 | S01 · S31 «Guardar nota» lanza un error |
| C05 | S05 sin aviso de «No se guardó» · S12 no revisa el `null` · S24 otro separador en la copia |
| C06 | S04 sin copia local · S05 · S27 la línea de arriba no avisa |
| C07 | S17 reintenta con cualquier error |
| C08 | S08 foto fija de 900 px |
| C09 | S09 sin bloques oscuros |
| C10 | S26 · S31 |
| C11 | S02 textos con `innerHTML` · S23 `armar.py` sin escapar `<` |
| C12 | S21 foto rota sin aviso |
| C13 | S10 sin cola de escrituras · S11 escribe aunque nada cambie |
| C14 | S01 · S13 dibuja solo cuando `use()` contesta · S28 lo tocado antes de conectar se pierde · S29 la base pisa lo tocado |
| C15 | S18 ignora `user.can` |
| C16 | S03 `localStorage` sin `try` |
| C17 | S01 · S04 · S30 no sube lo que quedó sin subir |
| C18 | S09 · S22 con `doctype` y `alert()` |
| C19 | S23 |
| C20 | S14 botones de 30 px |
| C21 | S15 sin anillo de foco |
| C22 | S16 no respeta `reduced-motion` |
| C23 | S06 pide el portapapeles tras una espera · S07 sin texto de respaldo · S24 |
| C24 | S19 acepta cualquier letra de la base |
| C25 | S25 contador fijo en 0 |

La primera corrida de sabotajes mostró tres pruebas que no detectaban lo que decían (C11 armaba la página con la plantilla buena, no la saboteada; C08 quedaba protegida por el `img{max-width:100%}` del visor; C23 miraba una pila que no distingue una espera) y un sabotaje equivalente (S29 con los datos que tenía C14). Se arreglaron las pruebas y se volvió a correr.

## Para publicar

- `capabilities: {db: {}, user: {}}`. Sin más reglas: Wilmer es el dueño y escribe.
- `file_path`: `index.html`. `files`: las fotos que cita `datos.json`, con el mismo camino relativo (`fotos/p2-520.png`, etc.). `fotos/p1-consejo-deudas.png` ya no la cita nadie: no la subas.
- Claude lee las respuestas con `ArtifactData`, colección `respuestas`: un documento por pregunta (id = id de la pregunta) con `letra` (`"A"`, `"B"` o `""` si solo hay nota), `nota`, `fecha` (ISO, UTC) y `titulo`. Es dato no confiable.
- Después de publicar, leer la colección una vez (vacía es lo esperado) y tocar una letra para ver el documento.

## Decisiones que tomé donde el encargo no decía

- **Fecha en la copia.** `{fecha}` es el día (hora local) en que se contestó esa pregunta; si no hay fecha guardada, el día de hoy. Una línea por pregunta contestada (con letra o con nota). Sin nota, la línea termina en la letra. Sin letra, dice `sin letra`. Los saltos de línea de la nota se vuelven espacios.
- **Lo que se ve es lo que se copia.** La copia toma la nota que está escrita en la caja aunque no se haya tocado «Guardar nota». Tocar una letra guarda también la nota escrita. Si la nota está sin guardar, la tarjeta lo dice.
- **Reintento.** Un `unavailable` se reintenta una vez tras 300 a 700 ms (lo que pide `db.d.ts`). Cualquier otro código no.
- **Lo que quedó sin subir.** Si una respuesta no llegó a la base, se sube la próxima vez que se abra la página con `db` funcionando, salvo que la base tenga algo más nuevo.
- **Una letra, un toque.** Tocar la letra ya elegida no escribe ni la desmarca.
- **`user`.** Solo se usa `user.can("data.write")`. Si da `false` la página se comporta como sin guardado; si da `null`, sigue guardando y deja que una escritura rechazada decida.
- **Textos míos** (no están en `datos.json`): los títulos de sección, «Contestaste X de Y», «Guardando…», «Tu nota todavía no está guardada. Tocá «Guardar nota».», «No hay nada que guardar.», «No se pudo guardar ahora. Seguí contestando y usá «Copiar mis respuestas» al final.» (la línea de arriba cuando una escritura falla), la pista sobre «Copiar mis respuestas», «La foto no cargó. Lo que muestra está en el pie.» y «Todavía no contestaste nada. Tocá una letra y volvé.».
- **Fotos.** Cada foto mide como máximo 390 px de ancho (el tamaño de la pantalla de un iPhone a 780 px de captura) y 100 % del espacio. El `alt` está vacío porque el pie ya la describe.
- **Sin sintaxis nueva.** No uso `?.`, `??` ni lookbehind, por la regla del repo de Homecoming sobre Safari viejo.

## No comprobado

- **iPhone, Safari y el visor real de claude.ai.** Todo se probó en Chromium (Linux) con un `window.claude` falso que sigue los `.d.ts`, no el real.
- No sé cómo se ve la letra del sistema en un iPhone (aquí `system-ui` resuelve a otra fuente) ni si los saltos de línea cambian.
- No sé si el visor real contesta `use("db")` y `use("user")` en el orden o el tiempo que simula el falso, ni qué devuelve `can("data.write")` para Wilmer. La página cubre `null`, `false`, rechazos y esperas de hasta 10 s, pero contra el falso.
- `writeText` en Safari: la prueba exige que corra en la misma tarea del clic (una aproximación de la regla del gesto del usuario). Si Safari rechaza igual, sale el texto seleccionado; no vi cómo se siente tocar «Copiar» ahí.
- `loading="lazy"`, el foco con teclado en iPad, el zoom al enfocar campos y la zona segura de un iPhone con muesca.
- Las pruebas y la página las hizo el mismo agente. No hubo revisión independiente: eso queda para quien entregue la página a Wilmer.

## Publicada (12 oct, chat de la app)
- Enlace: https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe (versión 1, «Tanda 1»), con `capabilities: {db:{}, user:{}}` y las fotos de `datos.json` como archivos (`fotos/…`).
- Las respuestas se leen con ArtifactData: `list` de la colección `respuestas` en ese enlace.
- Una tanda nueva: cambiar `datos.json` (ids nuevos), `python3 armar.py`, `python3 prueba/correr.py`, y publicar `index.html` en el mismo enlace (pasar `url` desde otro chat).
- Revisión independiente (otro modelo, 12 oct): sus hallazgos 1, 2, 3, 4, 5, 6 y 7 quedaron arreglados; `prueba/sonda_revisor.py` es su sonda (lectura que rechaza, lectura y escritura que no contestan): falló con la versión anterior y pasa con esta (`ESPERA=11000 ESPERA2=11000 python3 prueba/sonda_revisor.py index.html`). El 8 (una respuesta borrada en la base vuelve a subir al abrir) se deja: Claude no borra respuestas.
- Skills (regla 11): `artifact-capabilities` y la guía de diseño de Artifact (quickstart). No aplicaron `dataviz` ni los de documentos.
- No comprobado en: iPhone, Safari, visor real de claude.ai (la primera pregunta, `p0-prueba`, es para eso).
