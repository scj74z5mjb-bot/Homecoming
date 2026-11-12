# Informe · Carril 2, paso 1: Puerta única + Ajustes B + bolsa de plata (spec 6l A: F4, F5, F6)

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-2` · rama `proto/carril-2` (base 7e2ce8c). Sin push. No se tocó el caché (`sw.js`): el spec 6l E dice que las versiones se numeran al unir.

## Qué cambié

### `app/index.html`
- **CSS** (bloque junto a `.how`): nueva clase `.door` (fila flex, 44 px mínimo, 17 px / 600, `--accent`, flecha `›` a la derecha en `.chev`, `small` opcional en 14 px gris); `.door.danger` en `--red`; `.card .door` con línea arriba; `.doors` (bloque de puertas al final de una hoja, con líneas entre filas); `.how` ahora solo conserva su margen (la puerta le da el aspecto). Se quitó `.card-link` (ya no la usa nadie); `.card-tap` sigue en CSS y en el manejador de teclado aunque ninguna tarjeta la usa ya (no borro lo que funciona). `.tab svg .sym`: el símbolo de la moneda dentro de la bolsa (9,5 px dentro de un viewBox de 24 → unos 10 px en pantalla; es un glifo dentro del ícono, no texto de lectura).
- **`door(act,label,cls,extra)`** (antes de `renderNav`): arma la fila-puerta `<button class="door" data-action=…><span class="dl">label</span><span class="chev">›</span></button>`.
- **`vToday`**: la tarjeta «Hasta que te paguen» ya no es tocable entera; su puerta es `door('until', until_open)`. «¿Cómo funciona esta pantalla?» es una puerta (`class="door how"`, mismo `data-action="tour"`).
- **`vDebts`**: igual con «Debés en total» (`door('total', tot_open)`) y la puerta de ayuda.
- **`moneyTop`** (Tu plata): «Ver de dónde sale» pasa de `<p class="hint">` a `door('until', mn_see)`; la tarjeta deja de ser tocable entera.
- **`vSavings`, `vProgress`**: puerta de ayuda.
- **`shSettings(fo)`** (Ajustes B): orden nuevo: Idioma, Tema, «Tus números» (nombre + salario/horas + básicos/día de pago + ahorro) con un solo «Guardar», y al final `.doors` con «Tu respaldo ›» (sin estado) y «Más ›» (subtítulo «Moneda, ejemplos, archivos y recorrido»). Ahora abre con `re={k:'settings'}` para que cerrar «Más» o «Tu respaldo» vuelva a Ajustes (6e8: una hoja abierta desde otra vuelve a ella). Los «Cambiar» del recibo (`shSettings('sPay')`, etc.) siguen llegando al campo exacto.
- **`shSync()`** (nueva): hoja «Tu respaldo» con `syncBlock()` tal cual (activar, código o clave; o estado, otro teléfono, ver clave, rotar, apagar, borrar). `syncBlock()` ya no imprime su propio `<h3>`.
- **`shMore()`** (nueva): hoja «Más»: moneda, datos de ejemplo, «Tus datos» (descargar, CSV, restaurar), «Ver el recorrido otra vez» y, de último, «Borrar todo y empezar de cero» como `.door.danger` (texto en `--red`, sin flecha porque abre una confirmación, no una hoja).
- **Acciones**: nuevas `sync-sheet` → `shSync()` y `more` → `shMore()`; `currency` vuelve a `shMore()` (antes `shSettings()`); `sync-stop` y `sync-del` vuelven a `shSync()`.
- **`curSym()`** (nueva, antes de `renderNav`): «¢» si `S.cur` es ₡; si no, el primer carácter que no sea letra (`MX$` → `$`); si no hay, la primera letra. Se escapa con `esc()` al meterlo en el SVG.
- **`renderNav()`**: el ícono de Tu plata es la bolsa amarrada (dos `<path>` de trazo, el mismo `stroke` que los otros tres) con `<text class="sym">` en la panza.

### Pruebas (actualizadas a la conducta nueva, sin quitar ningún caso ni assert)
- `v727test.py` (3 lugares), `v729test.py`, `v734test.py`: tocan `#totalCard .door` / `#moneyCard .door` en vez de la tarjeta entera.
- `synctest.py`: el helper `settings()` abre Ajustes y entra por «Tu respaldo»; `off_block` busca «Tu respaldo»; el caso a 320 abre `shSync()`; «Borrar todo» entra por «Más» (`more()`).
- `nametest.py`, `journey.py`, `onbtest.py`, `v729test.py` (reset desde el recibo): tocan `[data-action=more]` antes de `[data-action=reset]`.
- `v727test.py`: la lista de ejemplos se busca en `shMore()`.
- `seguridadtest.py`: «Ver mi clave» entra por `shSync()`.
- `botonestest.py`, `margenestest.py`: `shSync()` y `shMore()` en la lista de hojas.

## Claves I18N (ES / EN)
- **Quitadas**: `set_sync_h` («Respaldo y otros teléfonos» / «Backup and other phones»): la hoja ahora se titula como la puerta.
- **Agregadas**: `set_sync_door` («Tu respaldo» / «Your backup»); `set_more` («Más» / «More»); `set_more_sub` («Moneda, ejemplos, archivos y recorrido» / «Currency, samples, files and tour»).
- **Cambiadas** (solo se les quitó la flecha «›», que ahora la pone la puerta): `until_open`, `tot_open`, `mn_see` en ES y EN.
- Paridad: 781 / 781 (`invariantes.py`, `i18n.ok: true`).

## Pruebas corridas (todas con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor
| Prueba | Resultado |
|---|---|
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n 781/781 ok; undo ok; confirm cancel abierto; tour ok; `errors []`. |
| `nametest.py` | 27 valores `true`, `errors_* []`, `layout []`. |
| `journey.py` | todo `true`; `reset_label` «Borrar todo y empezar de cero», `reset_confirm` correcto, `after_reset_welcome true`, `toggle_failures []`, `errors []`. |
| `v710.py` | 11 `*_insurance_shown` como antes, `layout_problems []`, `errors_390/360/320 []`. |
| `botonestest.py` | Ninguna fila con `fuera` o `cortado`; las únicas `columnas` son las dos permitidas de antes (`methods-line`, `seg`); `shSync()` y `shMore()` sin hallazgos; `*-errores []`; el assert pasa. |
| `synctest.py` | 40 valores `true` (activar, clave, código, fusión, sin internet, rotar, 320, borrar), `errors []`. El respaldo sigue igual detrás de la puerta. |

Las salidas están en `out-*.txt` junto a este informe. No toqué `simulate`, `rank` ni `mins`: `mathcheck.py` no cambia.

## Capturas (`capturas/`, 430 y 320 px, día y noche, ejemplos «de siempre» (`base`) y «Tarjeta cara» (`card`), escala 2×)
`hoy-*`, `deudas-*`, `plata-*`, `ajustes-*` (al abrir y `-final` al fondo), `respaldo-*`, `mas-*` (al abrir y `-final`), `capturas/nav/` (barra a 4× con ₡, $, €, MX$, día y noche, activa y apagada; `nav-todas.png` las junta). `_revision-1.png` y `_revision-2.png` son collages que miré. Lo que vi: las puertas se leen igual en las tres tarjetas y en la ayuda; a 320 nada se sale; «Borrar todo» rojo y de último; la bolsa se distingue de la casa, la tarjeta y las barras, y el símbolo se lee a 26 px en los cuatro casos, de día y de noche, activa y apagada; la billetera dibujada arriba de Tu plata no se parece (es ilustración de otra paleta).

## Decisiones donde el spec no llegaba (SUPUESTO)
1. **SUPUESTO** La puerta mide 17 px (la escala B de F1, carril 1) aunque F1 todavía no está unido; el spec dice «16 (17 con la escala B)» y la tarea pidió 17.
2. **SUPUESTO** «Borrar todo» va como fila roja **sin flecha**: no abre una hoja sino una confirmación; la flecha prometería «más adentro».
3. **SUPUESTO** Subtítulo de «Más ›»: «Moneda, ejemplos, archivos y recorrido» (el spec solo prohíbe «borrar todo» en el subtítulo).
4. **SUPUESTO** La hoja del respaldo se titula «Tu respaldo» (igual que la puerta) y se quita «Respaldo y otros teléfonos»; el contenido de 6j no cambia.
5. **SUPUESTO** Ajustes ahora recuerda que está abierta (`re`), así cerrar «Más» o «Tu respaldo» vuelve a Ajustes. Cerrar la clave de rescate sin confirmar vuelve a «Tu respaldo» (antes cerraba todo).
6. **SUPUESTO** El ícono muestra el símbolo con `esc()` aunque `S.cur` viene de una lista fija: por si llega de un archivo o de otro teléfono.
7. **SUPUESTO** No toqué «¿Qué es?» del paso 4 (es `<details>`, no abre hoja; el spec lo lista en F1, carril 1) ni el enlace «Ya uso Homecoming en otro teléfono» de la bienvenida (F2, más adelante en este carril). Los `.step` de «Próximos pasos» y las filas `row-btn` ya tienen su flecha y son listas, no puertas a «más información».
8. **SUPUESTO** No subí el caché: 6l E dice que la versión y el caché van al unir.

## Qué quedó sin hacer
- Nada del paso. Pendiente para la unión: regla 3 (caché) y la nota de versión en el spec (regla 1: el spec 6l ya describe esto; falta la línea de «Estado» cuando se numere).
- No corrí la suite completa (solo las seis pedidas); `v727test`, `v729test`, `v734test`, `onbtest`, `seguridadtest`, `margenestest` cambiaron de selector y conviene correrlas en la unión.

## Commits (rama `proto/carril-2`)
- `3578a4c` Puerta única (spec 6l, F4): fila azul de 44 px con flecha en Hoy, Deudas, Tu plata y «¿Cómo funciona esta pantalla?»
- `6bc18a4` Ajustes B (spec 6l, F5): idioma y tema arriba, tus números con un solo «Guardar», y dos puertas: «Tu respaldo» y «Más»
- `4f66906` Bolsa de plata (spec 6l, F6): el ícono de Tu plata es una bolsa amarrada con el símbolo de tu moneda en la panza

## Ronda 1 (arreglo de los bloqueantes del adversario, 2026-10-01)

### Qué cambié
| Hallazgo | Archivo y lugar | Cambio |
|---|---|---|
| B1 | `pruebas/v729test.py` línea 28 | `pg.click('#untilCard')` → `pg.click('#untilCard .door')`. Ningún assert ni caso quitado. |
| B2 | `app/index.html`, `renderNav()` | El `<svg>` de cada pestaña lleva `aria-hidden="true"`: VoiceOver ya no dice «¢ Tu plata»; el nombre accesible es solo el rótulo. |
| B2 | `pruebas/v734test.py` líneas 23 y 128 | `tab_named_tu_plata` y `english_tab` leen el rótulo con `.tab.on.lastChild.textContent` (el nodo de texto después del SVG). Las dos verificaciones se mantienen. |
| B3 | `pruebas/v727test.py` líneas 248, 251, 255 | `shSettings()` → `shMore()` (la lista de ejemplos vive en «Más»). |
| B3 bis (mío) | `pruebas/v727test.py` líneas 168, 211, 260–261 | El adversario no llegó a verlas porque la prueba moría antes en B3: tres `pg.click('#untilCard')` más (recibo a 390/320 y día de pago real) y el caso de teclado (`focus('#untilCard .door')` + Enter; la comprobación de `role=button` pasa a `tagName==='BUTTON'` de la puerta, que es la conducta nueva: la puerta es un `<button>` real). Ningún caso quitado. |
| B4 | `app/index.html`, `openSheet()` | Después de poner el `innerHTML`, si no hay campo al que ir (`fo`), `$('sheet').scrollTop=0`. Con `fo` se conserva el `scrollIntoView` del campo. |

Reproducción y demostración:
- B1–B3: antes, `v729test` moría por timeout en el `.rc-edit`, `v734test` fallaba el assert con `['tab_named_tu_plata','english_tab']` y `v727test` moría en `.demo-list [data-k=cards]` (salidas del adversario `adv-out-*.txt`). Ahora las tres pasan (`r1-out-v729test.txt`, `r1-out-v734test.txt`, `r1-out-v727test.txt`: 0 `false`, `errors_* []`).
- B4: el guion del adversario `adv_scroll.py` corrido otra vez: `more_scroll_after_open` 0 a 430, 390 y 320 (antes 168 / 203 / 427), `titleVisible true` en los tres, y «Tu respaldo» también en 0. Capturas `r1-mas-{430,320}-{light,dark}.png`: lo primero que se ve es «Más» y «Moneda». Las miré.

### Claves de I18N
Ninguna agregada, quitada ni renombrada en esta ronda (ES 781 / EN 781, `invariantes.py`).

### Menores
- **M1** (texto `until_gap` «Tocá para ver de dónde sale» cuando la tarjeta ya no se toca): es cambio de texto visible, regla 1: lo decide Wilmer. Propuesta: «Es lo que falta este mes para cubrir todo.» (ES) / «This is what's missing this month to cover everything.» (EN). No lo cambié.
- **M2** (símbolo de la bolsa a 9,5 px): es un glifo dentro de un ícono de 26 px, no texto de lectura; se lee a 2× en las capturas. Anotarlo como excepción a «nada bajo 14 px» en la unión. No lo cambié.
- **M3** (`curSym()` con «S/» o «Bs»): hoy la lista de monedas es fija y `okShared` rechaza otras; queda como nota por si se amplía.
- **M4** (Ajustes sobre la hoja de una deuda no vuelve a la deuda): igual en base, no es de este paso.
- **M5**: esta ronda corrí todas las pruebas que había editado (tabla abajo).

### Pruebas corridas (CHROME=chromium-1194), leídas valor por valor; salidas en `r1-out-*.txt`
| Prueba | Resultado |
|---|---|
| `v729test.py` | 0 `false`, `errors_receipt/debt/visual/step5/tanda2/tour/fixes729/paso2/art732_* []`. |
| `v734test.py` | 0 `false` (incluye `tab_named_tu_plata` y `english_tab` en `true`), `errors_* []`. |
| `v727test.py` | 0 `false` (incluye `receipt_base_390`, `receipt_house_320`, `receipt_tight_320`, `payday_real_end`, `card_keyboard_opens`, `demo_*`), `errors_* []`, assert pasa. |
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n 781/781 `ok true`, `errors []`. |
| `nametest.py` | 0 `false`, `errors_1/2/escape []`. |
| `journey.py` | 0 `false`, `errors []`. |
| `v710.py` | Solo los 9 `*_insurance_shown` en `false` (pólizas solo en préstamos, igual que antes), `layout_problems []`, `errors_390/360/320 []`. |
| `botonestest.py` | `fuera []` y `cortado []` en todas; `columnas` solo las dos permitidas (`methods-line`, `seg`); assert pasa. |
| `synctest.py` | 39 `true`, 0 `false`, `off_block true`, `key_fits_320 true`, `deleted_on_server true`, `errors []`. El respaldo sigue igual detrás de «Tu respaldo ›». |
| `hoytest.py`, `v725test.py`, `achtest.py` | 0 `false`, `errors_* []` (regresión por el cambio en `openSheet`). |
| `wiztest.py` | Solo `after.banner false` (el aviso de Armá tu plan desaparece al terminar el plan: esperado), `errors_* []`. |
| `onbtest.py` | Solo `after.onb false` (fuera de la bienvenida: esperado), `errors_* []`. |
| `margenestest.py` | `fuera []` en las 192 filas, assert pasa. |

No toqué `simulate`, `rank` ni `mins`; `mathcheck.py` no cambia. `(?<`: 0. Sin errores de consola en ninguna prueba.

### Decisiones (SUPUESTO)
9. **SUPUESTO** El reset del scroll en `openSheet()` se aplica a toda hoja sin `fo`, no solo a «Más»: es lo que una persona espera al cambiar de hoja; las hojas que van a un campo (`fo`) conservan su `scrollIntoView`. Las pruebas de hojas (v725, v727, v729, hoytest, achtest, margenestest, botonestest) pasan.
10. **SUPUESTO** `aria-hidden` va en el `<svg>` entero (no solo en el `<text>`): los otros tres íconos tampoco aportan nombre.

### Qué quedó sin hacer
- M1 (texto) espera a Wilmer. Caché y versión al unir (6l E).

### Commits de la ronda 1 (rama `proto/carril-2`)
- `51a6ef6` Prueba v729test: se toca la puerta de «Hasta que te paguen», no la tarjeta (spec 6l, F4)
- `b53ad66` Bolsa de plata: el símbolo del ícono no entra en el nombre de la pestaña (aria-hidden) y la prueba lee el rótulo sin el símbolo
- `ed1b364` Prueba v727test: los ejemplos se abren desde «Más», no desde Ajustes (spec 6l, F5)
- `81002a8` Hojas: al abrir una hoja desde el fondo de otra, el contenido empieza arriba («Más» ya no esconde su título ni «Moneda»)
- `49fab52` Prueba v727test: el recibo se abre desde la puerta de «Hasta que te paguen», también con el teclado (spec 6l, F4)

Skills: ninguno de los disponibles aplicaba a esta ronda (arreglos de pruebas y dos líneas de código; sin página, informe publicado, gráfico ni documento). No usé `code-review` ni `simplify` porque el cambio son dos líneas en `index.html` y selectores en pruebas.
