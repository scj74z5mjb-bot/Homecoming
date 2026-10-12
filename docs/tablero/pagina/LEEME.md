> **Reemplazada por el kanban** (`docs/tablero/kanban/`, 12 oct, tarde: Wilmer eligió «Un kanban para todo»). Esta página y `../filas.json` no se publican ni se ponen al día; `filas.json` todavía dice «espera tu sí» del orden de versiones, que ya está aprobado.

# La página del tablero

Una página liviana para Wilmer: qué chat abrir, el aviso «Choque», el camino a la beta con el estado de cada etapa, los carriles (Diseño, App, Tablero, Espera a Wilmer) y los logros. Se publica **una vez**. Después, cada noche se escriben solo las filas en la base de la página; la página no se vuelve a publicar.

## Archivos
- `index.html`: la página. Sin imágenes, sin bibliotecas, sin fuentes externas. Usa los colores de la interfaz de la app (claro y oscuro), no los del arte. Pesa unos 37 KB (tope: 60 KB).
- `../filas.json`: las filas, con la fecha y la hora de arriba. Es la copia en git de lo que hay en la base.
- `armar.py`: mete `filas.json` dentro de `index.html` como copia (`<script type="application/json" id="copia">`).
- `probar.py`: la prueba (ver abajo).

## Cómo se arma
1. Editá `../filas.json` (campos abajo). Fecha y hora con `TZ=America/Costa_Rica date '+%Y-%m-%d %H:%M'`.
2. `python docs/tablero/pagina/armar.py`
3. `python docs/tablero/pagina/probar.py` (tiene que decir `TODO PASA`).

## Cómo se publica (lo hace el chat Tablero, después de `revisor-entrega`)
- Archivo: `docs/tablero/pagina/index.html`, en un enlace nuevo. Título: «Tablero de Homecoming» (va en el `<title>`).
- Capacidad, exacta:
  ```
  capabilities: {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}}
  ```
  Todos los que pueden abrirla la leen; solo el dueño y los editores escriben. La página nunca escribe. `ArtifactData` escribe como Wilmer, que es el dueño, así que la regla no lo frena.
- Después de publicar, sembrar la base con un `ArtifactData` `batch` (ver «Cómo escribe la noche»), leer una vez con `list` la colección `filas`, y abrir la página para ver que dice «Datos del …» y no «Copia guardada…».

## La base: colección y documento
- **Colección `filas`**: un documento por fila. `doc_id` = el `id` de la fila. El cuerpo es la fila tal cual (con su `id`).
- **Documento `meta/tablero`** (colección `meta`, `doc_id` `tablero`): `{"fecha": "AAAA-MM-DD", "hora": "HH:MM"}`, hora de Costa Rica. Es lo que la página muestra como «Datos del 12 oct 2026, 9:45 p. m.». Si no existe, la página usa la `fecha` más nueva de las filas, sin hora.

## Cómo la lee la página
```js
const db = await window.claude.use("db");          // null si aquí no hay base
db.collection("filas").onSnapshot(snap => …, err => …);
db.doc("meta/tablero").onSnapshot(snap => …);
```
- Primero pinta la copia de adentro («Copia guardada en la página, del … Buscando los datos de hoy…») y la cambia por la base cuando llega.
- Se queda con la copia y lo dice cuando:
  - `use("db")` da `null` o no hay `window.claude`: «Aquí la base no está disponible.»;
  - la suscripción da error, o la base no contesta en 12 s: «La base no respondió.»;
  - la colección está vacía (o ninguna fila sirve): «La base está vacía.»
- Lo que llega de la base es dato, no código: todo entra con `textContent`; los enlaces solo si empiezan con `https://`; filas sin `titulo` o con `tipo` desconocido se ignoran.

## Campos de una fila
| Campo | Qué es |
|---|---|
| `id` | Letras, números, `-` y `_`. Es también el `doc_id`. No se cambia. |
| `tipo` | `chat`, `choque`, `etapa`, `paso` o `logro`. |
| `carril` | Pasos: `Diseño`, `App`, `Tablero` o `Espera a Wilmer` (otro nombre abre un carril nuevo al final). Chats: `Chats`. Etapas: `Camino`. Choques: los chats que chocan («App y Diseño»). Logros: el chat que lo logró. |
| `titulo` | Corto. En los pasos del mapa empieza con el número: «06 · …». |
| `estado` | Exacto: `Hecho`, `En curso`, `Falta`, `Espera a Wilmer` o `Logro`. Si no sabés el estado, `Falta`. |
| `detalle` | Una frase corta, con voseo. |
| `enlace` | Opcional, `https://…`. |
| `fuente` | De qué archivo sale. Varias, separadas por «, ». Cada una: `ruta` o `rama:ruta` (archivo de otra rama), y si querés ` · sección`. Sin comas dentro de una fuente. La prueba comprueba que cada archivo exista (las de otra rama, con `git fetch` hecho). |
| `fecha` | `AAAA-MM-DD` del último cambio de la fila. |
| `orden` | Número. Ordena chats, choques y etapas. |
| `grupo` | Solo etapas. Las etapas seguidas con el mismo `grupo` van juntas en una caja punteada (hoy: lo que se construye en el orden del paso 01). |
| `frenan` | Solo etapas. Lista de `id` de pasos; la página los muestra como «Lo frena: 06 · Diseño» mientras no estén `Hecho`. |

Cómo los usa la página:
- **Choque:** el aviso sale arriba si hay al menos una fila `choque` que no esté `Hecho`. Para cerrarlo, `Hecho` o borrar la fila.
- **Chats:** los que no están `Hecho`, en `orden`. El primero lleva el borde de color.
- **Camino:** las etapas en `orden`; la última es el destino (la beta).
- **Carriles:** cada carril ordena por estado (Espera a Wilmer, En curso, Falta, Hecho) y después por `orden`. El de Wilmer suma, al final, los pasos de otros carriles que están en «Espera a Wilmer».
- **Pasos por estado:** cuenta solo los `paso`; «Logro» cuenta los `logro`.

## Cómo escribe la noche
1. `ArtifactData` `list` de `filas` (con `query.limit` 200): trae cada documento con su `version`.
2. Un solo `batch` (hasta 50 escrituras) con:
   - `update` de cada fila que cambió, con `if_version` de lo que leíste;
   - `set` de cada fila nueva (sin `if_version`);
   - `delete` de la que ya no va, con `if_version`;
   - `set` o `update` de `meta/tablero` con la fecha y la hora de esa noche.
3. Lo mismo en `../filas.json` (fecha y hora de arriba incluidas) y `python docs/tablero/pagina/armar.py`. No se vuelve a publicar: la copia de adentro de la página publicada se queda con su fecha, y eso está bien.
4. Commit y push a `claude/tablero`.

Primera siembra (después de publicar): un `batch` con un `set` por cada fila de `filas.json` y uno de `meta/tablero`. Hoy son 45 filas más `meta`: 46 escrituras, cabe en uno.

## Cómo se prueba
```
pip install playwright
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome   # en el contenedor de la web
python docs/tablero/pagina/probar.py              # todo; sale con 1 si algo falla
python docs/tablero/pagina/probar.py --romper     # daña cada cosa que mide y confirma que falla
SHOTS=/carpeta python docs/tablero/pagina/probar.py   # además guarda capturas
```
- Envuelve la página en el mismo esqueleto que agrega la publicación (meta viewport con `viewport-fit=cover`, `[hidden]`) y simula la base con un `window.claude` falso: con filas, sin choque, con error, vacía, que no contesta (reloj adelantado 13 s), `use` que da `null` y sin `window.claude`.
- Mide a 320, 360, 390 y 414 px, de día y de noche: nada de lado; fondo de noche; cada fila dice su estado con palabras, visible y con contraste de 4,5:1 o más; el aviso «Choque» sale con filas de choque y no sale sin ellas; la copia sale con su fecha cuando la base falla; el tema elegido a mano gana; textos con HTML y enlaces `javascript:` que lleguen de la base no se ejecutan; el peso; que la copia sea igual a `filas.json`; que cada fila tenga sus campos y fuentes que existan; sin nombres de modelos ni la línea de las imágenes; sin errores de consola.
- **Roturas que se vieron fallar (12 oct):** ancho fijo de 500 px → `sin_scroll_lateral`; aviso que nunca sale → `choque_sale`; aviso que sale siempre → `choque_no_sale`; sin copia → `copia_si_falla`; estado solo con color → `estado_en_texto`; más de 60 KB → `peso`; sin colores de noche → `noche`; copia vieja → `copia_igual_a_filas`; textos como HTML → `datos_raros_no_se_ejecutan`. Las 9 fallaron donde debían. Además, la prueba vio fallar el doble punto de «12:50 p. m..» y una fuente mal escrita, antes de arreglarlos.

## Lo que no está comprobado
- **El visor de claude.ai.** La base real no se probó: la prueba usa una base falsa escrita según el contrato de la capacidad (0.2.75). La primera lectura real es la del paso «Cómo se publica».
- **El iPhone de Wilmer y Safari.** Solo Chromium. Las letras del sistema (San Francisco y Georgia) se ven distinto en el iPhone.
- **Los enlaces a los chats** (`https://claude.ai/code/session_…`): no sé si abren el chat en la app del iPhone.
- **Que la noche pueda escribir sin que Wilmer apruebe** cada `batch`: depende de los permisos de esa sesión.
- **El estado de cada fila** es el de los archivos al 12 oct, 12:52 p. m. Donde un archivo no decía en qué iba algo, quedó «Falta».

## Una diferencia con el skill de capacidades, a propósito
El skill dice que las filas de la base no van en el HTML. Aquí van como copia porque el encargo lo pide: si la base no responde, Wilmer igual ve el tablero, con su fecha.
