# Encargo · el kanban de Homecoming (12 oct 2026, noche)

Lo escribe el chat «Homecoming · Tablero». Lo construye un agente; el chat revisa, hace el commit y publica. **No hagas commit, push ni publiques.**

## Por qué
Wilmer (dueño de Homecoming, app de finanzas personales para Costa Rica) tiene tres chats que le preguntan cosas en páginas distintas. Pidió «así me dan lo que necesiten que revise en orden, bien bonito… tipo kanban, bello bello y económico de tokens» y eligió «Un kanban para todo» (12 oct, 1:15 p. m.): una sola página donde los tres chats ponen tarjetas y él contesta con una letra en la tarjeta. La página «Tu turno en Homecoming» del chat App deja de publicar tandas y manda sus tarjetas aquí. Wilmer la mira en su iPhone.

## Reglas
- Repo `/home/user/Homecoming`, rama `claude/tablero`. Trabajá solo en `docs/tablero/kanban/` (nueva). No toques nada más del repo.
- Español de Costa Rica con voseo, frases cortas. Le habla a Wilmer de vos; no dice «Wilmer» en la página.
- Sin nombres de modelos de IA en archivos. Ningún `.xlsx`. Nada de expresiones regulares con lookbehind `(?<`, ni `?.` ni `??` en el JS de la página (Safari viejo; la página de App ya lo evita).
- Skills (regla 11 del repo): cargá `artifact-design` antes de escribir la página y `artifact-capabilities` antes de escribir el código de la base. Leé con Read los `.d.ts` que ese skill nombra (`claude.d.ts`, `db.d.ts`, `user.d.ts`, `assets.d.ts`): mandan sobre lo que recordés. Si dibujás el camino de versiones como avance, cargá también `dataviz`. Decí cuáles usaste.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. No corras `playwright install`.

## La base: la página de App
App ya tiene una página que funciona en el iPhone de Wilmer, con 25 casos de prueba y sabotajes: `git show origin/claude/dreamy-faraday-wt46rh:docs/investigacion/2026-10-12/pagina-preguntas/<archivo>` (hacé `git fetch origin claude/dreamy-faraday-wt46rh` antes). Leé enteros `LEEME.md`, `plantilla.html`, `armar.py`, `prueba/correr.py`, `prueba/claude_falso.js` y `prueba/sonda_revisor.py`. **Reusá su forma de guardar las respuestas tal cual** (cola por documento, un reintento con `unavailable`, copia local, subir lo pendiente al reabrir, la base más nueva gana, tope de tiempo, «Copiar mis respuestas» con el texto seleccionado si el portapapeles falla, tokens claro y oscuro de la app, 44 px, foco visible, `reduced-motion`). Lo que cambia es de dónde salen las tarjetas.

La página vieja del tablero (`docs/tablero/pagina/`, sin publicar, solo lectura) tiene ideas para el camino y «Qué chat abrir»; no es la base.

## Qué muestra
1. **Arriba:** el nombre «Tablero de Homecoming» y «Al día: 12 oct, 9:45 p. m.» (de `meta/tablero`).
2. **Choque:** si `meta/tablero.choque` tiene texto, un aviso arriba de todo.
3. **El camino de versiones:** una tira de v7.60 a la beta (de `meta/camino`), con el estado de cada una: hecha, en curso, falta, flexible. Se ve entera a 320 px (o se desliza dentro de su propio contenedor, nunca la página).
4. **Qué chat abrir:** los chats de `meta/chats`, una línea cada uno (título y para qué es).
5. **Las cuatro columnas:** «Te toca» (en orden), «En construcción», «Para mirar en el iPhone», «Hecho». En el teléfono, una pestaña por columna con su número («Te toca · 5»), y se abre en «Te toca». Desde unos 900 px, las cuatro lado a lado. Recordá la pestaña elegida en `localStorage` (con `try`).
6. **En «Te toca»:** primero las que no contestó, en `orden`; abajo, aparte, «Ya contestaste: espera al chat» con las contestadas (el chat las mueve cuando lee la respuesta).
7. **Cada tarjeta:** el chat que la puso (App, Diseño o Tablero, cada uno con su color de la interfaz), la versión que frena y el código del libro si los hay; el título; el contexto; la pregunta; las fotos con su pie; las opciones como botones grandes con la letra, la recomendada marcada «Recomendada» y su «porque»; la caja de nota con «Guardar nota»; «Guardada · hh:mm»; y, si tiene `enlace`, un botón «Abrir …» que abre esa página (por ejemplo, una maqueta).
8. **Abajo:** «Copiar mis respuestas (n)».

Sin datos en la base todavía, la página no se ve vacía: dice qué va a aparecer y que las tarjetas las ponen los chats. Además lleva adentro una **copia** de las tarjetas y de `meta` (`<script type="application/json" id="copia">`, armada desde `tarjetas.json` con `armar.py`), que se muestra hasta que llega la base y cuando la base no está («Copia guardada en la página, del …»).

## La base (lo que escriben los chats)
Todo lo que llega de la base es dato no confiable: `textContent` siempre; letras solo A a F; enlaces solo `https://`; fotos solo si `src` empieza con `/_blob/` o `https://`; ids con letras, números, `-` y `_`; tarjetas sin `titulo`, con `columna` o `chat` desconocidos, se ignoran; textos largos se cortan.

- **Colección `tarjetas`**, un documento por tarjeta (`doc_id` = `id`):
  ```
  { "id": "app-p6-paso5-empate",            // prefijo del chat: app-, dis- o tab-
    "chat": "App",                           // "App" | "Diseño" | "Tablero"
    "columna": "te-toca",                    // "te-toca" | "construccion" | "iphone" | "hecho"
    "orden": 10,                             // menor primero dentro de la columna
    "titulo": "Paso 5 cuando dos compras a cuotas terminan el mismo mes",
    "contexto": "…",                         // opcional
    "pregunta": "¿Cómo queda?",              // opcional (sin pregunta, no hay botones)
    "opciones": [ {"letra":"A","texto":"…","recomendada":true,"porque":"…"}, {"letra":"B","texto":"…"} ],
    "fotos": [ {"src":"/_blob/<id>","pie":"…"} ],   // las sube el chat al almacén de la página
    "enlace": {"url":"https://claude.ai/artifact/…","texto":"Abrir la maqueta"},   // opcional
    "version": "v7.61",                      // opcional: qué versión frena
    "codigo": "PM6",                         // opcional: código del libro o paso del mapa
    "fecha": "2026-10-12T21:00:00Z" }        // última vez que el chat la cambió
  ```
  Es el formato de `datos.json` de App (`id`, `titulo`, `contexto`, `pregunta`, `opciones`, `fotos` con `pie`), más `chat`, `columna`, `orden`, `enlace`, `version`, `codigo` y `fecha`. Si App tiene `ejemplos` u otro campo que la plantilla usa, mantenelo.
- **Colección `respuestas`**, la escribe la página: `respuestas/{id de la tarjeta}` = `{letra, nota, fecha, titulo}`, igual que en la página de App, para que los lectores de App sigan sirviendo.
- **`meta/tablero`** = `{ "fecha": "<ISO>", "choque": "" }`.
- **`meta/camino`** = `{ "versiones": [ {"v":"v7.61","nombre":"Tu plan","estado":"falta"} , … ] }` con `estado` en `hecha | en-curso | falta | flexible`.
- **`meta/chats`** = `{ "chats": [ {"titulo":"Homecoming · App","para":"La app: código, versiones, beta-prueba"} , … ] }`.
- Capacidades al publicar: `{"db": {}, "user": {}, "assets": {}}` (`assets` es para que los chats suban fotos; la página no lo usa). Si `artifact-capabilities` dice que algo de esto no sirve, decilo.

## Archivos que entregás en `docs/tablero/kanban/`
- `plantilla.html` e `index.html` (la página armada, menos de 60 KB).
- `armar.py`: mete `tarjetas.json` en la copia. Repetible.
- `tarjetas.json`: datos de ejemplo para probar, **marcados como ejemplo** en el texto de cada tarjeta. La siembra real la hace el chat.
- `FORMATO.md`: para App y Diseño, corto: cómo se escribe una tarjeta con `ArtifactData` (`batch` con `set` en `tarjetas/<id>`), cómo se sube una foto (Artifact `publish` con `url`, `asset: true` y `file_path`; se guarda el `url` que devuelve, tal cual, en `src`), cómo se leen las respuestas (`list` de `respuestas`), cómo se mueve una tarjeta (`update` de `columna`), qué prefijo usa cada chat, y que cada chat solo toca sus tarjetas. Con un ejemplo completo de una tarjeta.
- `prueba/correr.py` y `prueba/claude_falso.js`: partí de los de App. El falso tiene que dar `collection().onSnapshot`, `doc().onSnapshot`, `get`, `set` y lo que la página use según `db.d.ts`, estricto (si la página llama algo que el contrato no tiene, falla). Casos nuevos, además de los de App que apliquen: las cuatro columnas y su número; el orden en «Te toca»; contestadas abajo; una tarjeta nueva que llega por `onSnapshot` aparece sin recargar; una tarjeta que se mueve de columna se mueve; datos malos de la base (letra Z, `javascript:` en el enlace, `src` de otro sitio, HTML en el título, columna inventada, 500 tarjetas) no se ejecutan ni rompen; sin base se ve la copia y lo dice; el camino a 320 px sin desplazar la página; pestañas con teclado; día y noche. **Cada caso lo ves fallar** con una copia saboteada (`--sabotajes`, como App) antes de darlo por bueno.
- `LEEME.md`: cómo se arma, se prueba y se publica, y qué no está comprobado.

## Qué me devolvés
Corto: lista de archivos y tamaños; la salida final de la prueba y de los sabotajes (cada caso con el sabotaje que lo hace fallar); 4 capturas (390 claro, 390 oscuro, 320 claro, 1000 claro) guardadas en `docs/tablero/kanban/prueba/capturas/`; skills que usaste; lo que decidiste donde este encargo no decía; y lo no comprobado, dicho así: «no comprobado en X».
