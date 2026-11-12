# Adversario · Carril 2, paso 1: Puerta única + Ajustes B + bolsa de plata (spec 6l A: F4, F5, F6)

Worktree revisado: `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`, commits `3578a4c`, `6bc18a4`, `4f66906` sobre `7e2ce8c`). No hice commits. Solo leí, probé y escribí aquí.

Veredicto corto: **lo construido coincide con el spec 6l punto por punto y se ve bien a 430 y 320, de día y de noche; pero hay tres pruebas de la suite que fallan con el paso (el constructor cambió selectores en ellas sin correrlas) y «Más ›» se abre con el título y «Moneda» escondidos arriba.** Cuatro bloqueantes, todos baratos de arreglar; nada de la matemática ni del respaldo se rompió.

## 1. Spec 6l contra el diff (punto por punto)

| Spec | Estado |
|---|---|
| F4 · Toda puerta a más información igual: 16 (17 con escala B) px, azul, flecha, 44 px, dice qué hay detrás | **Está.** `.door` mide 44 px, 17 px, peso 600, `--accent`, flecha `›` a la derecha dentro de la pantalla a 320/430 (medido en Hoy, Deudas, Tu plata, Ajustes, Más; ES y EN). |
| F4 · Se toca la fila, no la tarjeta entera | **Está.** `#untilCard`, `#totalCard`, `#moneyCard` perdieron `card-tap`/`role=button`; la fila abre el recibo o el anillo. Enter sobre la fila también abre (es `<button>`). |
| F4 · «Ver de dónde sale», «Ver deuda por deuda», «¿Cómo funciona esta pantalla?» como puerta | **Está** en las cuatro pestañas (Progreso solo tiene la de ayuda, correcto: «Cuánto del camino llevás ›» es Progreso B, carril 1). |
| F5 · Idioma y tema arriba | **Está** (a 320 el segmento de idioma queda visible al abrir: top 171 px en una pantalla de 640). |
| F5 · Nombre y tus números con un solo «Guardar» | **Está** (1 botón `settings-save`; `edited()` de v7.43 se conserva; «Cambiar» del recibo sigue llegando al campo y guardar vuelve al recibo). |
| F5 · «Tu respaldo ›» sin estado | **Está** («Tu respaldo›», sin «Apagado»). |
| F5 · «Más ›» (no «Datos»), subtítulo sin «borrar todo» | **Está** («Moneda, ejemplos, archivos y recorrido»). |
| F5 · Más: moneda, ejemplos, archivos, recorrido y de último «Borrar todo» en rojo `--red` como texto | **Está** y es el último botón de la hoja. Contraste medido: 5,61:1 de noche (#F08A82 sobre #272E3D), 6,16:1 de día. El spec dice 5,6:1: cuadra. |
| F5 · Las hojas de 6j siguen igual detrás | **Está.** `syncBlock()` intacto salvo su `<h3>`; `synctest.py` 40/40 `true`, `errors []`. |
| F6 · Bolsa amarrada arriba, trazo SVG en `renderNav()`, mismo stroke | **Está** (1.6 px `currentColor` en los cuatro íconos). |
| F6 · Símbolo dinámico: ¢ con ₡; $, €, £, ¥; «MX$» → $ | **Está.** Medido: ₡→¢, $→$, €→€, £→£, MX$→$, ¥→¥; «Bs»→B (primera letra); `<b>x`→`<` escapado (no entra HTML). |
| F6 · Se lee a 26 px, día y noche, activo y apagado; distinto de la billetera y de las otras pestañas | **Se lee** (capturas `adv-nav-*` y `adv-_collage-nav.png`; el ¢ es un glifo de ~10 px, legible a 2×; en Hoy, apagada, también). La billetera del arte es otra cosa (ilustración con colores); casa, tarjeta y barras no se le parecen. |
| 6l E · caché y versión al unir | Correcto que no tocara `sw.js`. |

Supuestos del constructor (1–8 de su informe): todos razonables y dentro del spec. El 2 («Borrar todo» sin flecha porque abre confirmación, no hoja) me parece la lectura correcta de «fila-puerta» para una acción.

## 2. Pruebas corridas por mí (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), valor por valor

Salidas en `adv-out-*.txt` junto a este informe.

| Prueba | Resultado leído |
|---|---|
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n ES 781 / EN 781 `ok: true`; undo ok; confirm cancel abierto; tour ok; `errors []`. |
| `nametest.py` | 29 claves, ningún `false`, `errors_* []`, `layout []`. |
| `journey.py` | 27 claves, ningún `false`; `reset_label` «Borrar todo y empezar de cero», `after_reset_welcome true`, `toggle_failures []`, `errors []`. |
| `v710.py` | Solo los 9 `*_insurance_shown` en `false` (pólizas solo en préstamos, igual que antes); `layout_problems []`, `errors_390/360/320 []`. |
| `botonestest.py` | Ninguna fila `fuera` ni `cortado`; `columnas` solo las dos de `PERMITIDO` (`methods-line`, `seg` de Ajustes, que ya estaban); `shSync()` y `shMore()` sin hallazgos; `*-errores []`; assert pasa. |
| `synctest.py` | 41 claves, ningún `false`; `off_block`, `key_format`, fusión, sin internet, rotar, `key_fits_320`, `reset_says_copy_stays`, `deleted_on_server` todos `true`; `errors []`. **El respaldo sigue igual detrás de la puerta.** |
| `seguridadtest.py` (cambiada por el constructor) | Pasa el assert. Los `false` son los esperados (`1_cur_joined`, `5_clave_joined` = el plan malo no se conecta; `13_validador.*` = rechazos). Ojo: como `5_clave_joined` es `false`, la rama nueva `shSettings();shSync()` de esa prueba no se ejecuta; no verifica nada nuevo ni nada viejo (igual que antes). |
| `margenestest.py` (cambiada) | 200 claves, `fuera []`, `*-errores []` en todas, incluidas `shSync()` y `shMore()`. |
| `onbtest.py` (cambiada) | Pasa; el único `false` es `after.onb` (fuera de la bienvenida, esperado). |
| **`v729test.py`** (cambiada) | **FALLA.** Timeout en la línea 28–29: `pg.click('#untilCard')` ya no abre el recibo (la tarjeta dejó de ser tocable) y `.receipt .rc-row:nth-child(1) .rc-edit` nunca aparece. En el commit base (`7e2ce8c`, copia en `base/`) ese paso da `income_focuses_salary: true`. |
| **`v734test.py`** (cambiada) | **FALLA** el assert con `['tab_named_tu_plata', 'english_tab']`. Ambas comparan `document.querySelector('.tab.on').textContent.trim()==='Tu plata'` / `'Money'`; ahora el `textContent` de la pestaña es «¢Tu plata» porque el `<text class="sym">` del SVG cuenta como texto. En base ambas dan `true`. |
| **`v727test.py`** (cambiada) | **FALLA.** Timeout esperando `.demo-list [data-k=cards]`: el constructor cambió las líneas 97 y 105 a `shMore()`, pero las líneas 248, 251 y 255 siguen abriendo `shSettings()` y buscando la lista de ejemplos, que ahora vive en «Más». |

Mi guion adversario (`adv_rompe.py`, resultados en `adv-resultados.json`): 320 y 430, día y noche, «de siempre» y «Tarjeta cara», inglés, una deuda, saldo cero, sin gastos básicos, «Pago apretado» (faltante), nombre con HTML, teclado, tour desde «Más», moneda desde «Más», ejemplo desde «Más», atrás del navegador desde «Más», tema e idioma dentro de Ajustes. Sin errores de consola en ninguna corrida. Lo que cuadra: «Te quedan ₡41,292» en Hoy = «Lo que te queda» en Tu plata = total del recibo; «Debés en total ₡16,220,000» = anillo; la puerta aparece con una deuda y desaparece con saldo cero; sin gastos básicos no hay puerta sino «Agregá tus gastos básicos» (correcto); con faltante la puerta sigue. `(?<`: 0. Claves con «›» en el diccionario: solo `sy_install` (Compartir › Agregar, no es puerta). `set_sync_h` ya no existe en ES ni EN.

## 3. Hallazgos

### BLOQUEA

**B1 · `pruebas/v729test.py` falla con el paso (línea 28).** `await pg.click('#untilCard')` seguido de `.receipt .rc-row:nth-child(1) .rc-edit`. Reproducir: `python v729test.py` → `TimeoutError ... waiting for locator(".receipt .rc-row:nth-child(1) .rc-edit")` (`adv-out-v729test.txt`). En base pasa ese paso. Cómo: cambiar a `pg.click('#untilCard .door')` (la conducta nueva del spec: se toca la fila), sin quitar nada. El constructor cambió otros tres lugares de esa prueba (línea 63, 205) y dejó este.

**B2 · `pruebas/v734test.py` falla con el paso: `tab_named_tu_plata` y `english_tab` en `false`.** Reproducir: `python v734test.py` → `AssertionError: ['tab_named_tu_plata', 'english_tab']` (`adv-out-v734test.txt`). Causa: el `<text class="sym">¢</text>` entra en el `textContent` del botón de la pestaña («¢Tu plata», «¢Money»). Esto también es el nombre accesible de la pestaña: VoiceOver anuncia «¢ Tu plata». Cómo: en `renderNav()` poner `aria-hidden="true"` al `<svg>` (o al `<text>`) y, en la prueba, comparar el texto de la pestaña sin el símbolo (por ejemplo, el último nodo de texto del botón, o `innerText` del botón sin el SVG), manteniendo las dos comprobaciones. La pestaña «sigue siendo Tu plata» (spec F6) y la prueba lo debe seguir verificando.

**B3 · `pruebas/v727test.py` falla con el paso (líneas 248–255).** `shSettings()` + `.demo-list [data-k=cards]`: la lista de ejemplos ya está en `shMore()`. Reproducir: `python v727test.py` → `TimeoutError ... waiting for locator(".demo-list [data-k=cards]")` (`adv-out-v727test.txt`). Cómo: abrir `shMore()` en esas tres líneas (como ya hizo en 97 y 105). Las tres pruebas B1–B3 están en la lista de CLAUDE.md («correr después de cada cambio»); el constructor las editó y dijo en su informe que «conviene correrlas en la unión»; con el paso así, la unión arranca con tres rojas.

**B4 · «Más ›» se abre con el título y «Moneda» escondidos arriba.** Reproducir (Playwright, `adv_scroll.py`): abrir Ajustes desde el engranaje, bajar hasta ver «Más ›» (es obligatorio: está al final), tocarlo. `#sheet.scrollTop` se queda en el valor que tenía (168 a 430, 203 a 390, 427 a 320) y el `<h3>Más` queda 50 / 87 / 331 px por encima del borde de la hoja; lo primero que se ve es «Datos de ejemplo» (captura `adv-mas-al-tocar-430.png`, y también `adv-mas-base-*.png`). La persona no ve que cambió de hoja ni encuentra la moneda sin subir. «Tu respaldo» no lo sufre solo porque su contenido es corto (scrollTop se recorta a 0). Causa: `openSheet()` cambia el `innerHTML` y no resetea el scroll del `#sheet`; antes casi ninguna hoja se abría desde el fondo de otra hoja larga, ahora es el camino normal de Ajustes B. Cómo: en `openSheet()`, cuando no hay `fo` (campo al que ir), `$('sheet').scrollTop=0` después de poner el HTML. Al volver de «Más» a Ajustes a 320 también cambia (427 → 82): con el reset quedaría arriba, que es lo esperable al «volver a Ajustes». Marco esto como bloqueante porque rompe la hoja nueva en su uso normal, aunque la línea culpable sea vieja.

### MENOR

- **M1 · `until_gap` dice «Tocá para ver de dónde sale»** (ES/EN «Tap to see where it comes from») en la tarjeta «Hasta que te paguen» cuando no alcanza, y la tarjeta ya no se toca; la puerta está justo debajo. Propuesta de texto (decide Wilmer, regla 1): «Es lo que falta este mes para cubrir todo.» a secas, porque la puerta ya dice «Ver de dónde sale».
- **M2 · El símbolo de la bolsa mide 9,5 px (`.tab svg .sym`)** y el paso toca CSS; la regla de la tarea dice nada bajo 14 px. Es un glifo dentro de un ícono de 26 px (no cabe a 14), se lee en las capturas y el spec F6 lo pide como texto en el SVG. Lo dejo anotado para que la unión no lo cuente como texto de lectura; si se quiere más grande, 10,5–11 px todavía caben en la panza.
- **M3 · «S/»** (sol peruano) daría «/» y una moneda sin símbolo no letra da la primera letra («Bs» → «B»). No está en la lista de monedas de la app (₡, $, €, £, MX$) y `okShared` rechaza monedas futuras (v7.46), así que hoy no pasa; queda como nota si algún día se amplía la lista.
- **M4 · Ajustes abierta desde el engranaje encima de la hoja de una deuda no vuelve a la deuda al cerrar.** Es igual en base (`adv_base_cmp.py`: `settings_over_debt_returns false` en los dos); no es de este paso (shDebt no se registra en el historial de hojas). Lo anoto porque Ajustes ahora sí se registra (`re={k:'settings'}`) y la asimetría se nota más.
- **M5 · El constructor no corrió** `v727test`, `v729test`, `v734test`, `onbtest`, `seguridadtest`, `margenestest` aunque las editó (lo dice su informe). Las tres primeras fallan (B1–B3); las otras tres pasan.

### Lo que revisé y está bien (para que no se vuelva a mirar)
- Ningún assert ni caso quitado en las once pruebas editadas (diff leído línea por línea): solo selectores y el texto «Tu respaldo» en `off_block`.
- `esc()`: el nombre va escapado en `value="${esc(S.name)}"` (probé `<img onerror>`: no corre, no hay `<img>` extra fuera del arte); el símbolo de la moneda va con `esc(curSym())`; las etiquetas de `door()` son claves de I18N.
- Paridad I18N 781/781; `set_sync_h` quitada de los dos lados; las tres claves nuevas tienen ES y EN.
- `tour` y `demo-load` desde «Más» cierran todo (`closeSheet(true)`), el recorrido arranca; `currency` se queda en «Más» y la bolsa cambia al instante (€); atrás del navegador desde «Más» vuelve a Ajustes y otro atrás cierra.
- Tema e idioma dentro de Ajustes no apilan hojas (`SH.length 0`) ni la cierran.
- El recorrido de Hoy (paso 3 señala `#untilCard`) sigue encontrando sus cuatro objetivos.
- No se tocaron `simulate`, `rank`, `mins`; `mathcheck.py` no cambia.
- `.card-tap` queda en CSS y en el manejador de teclado sin usuarios: inofensivo.

## 4. Capturas (en esta carpeta, escala 2×)
`adv-hoy-*`, `adv-deudas-*`, `adv-plata-*` (base y cards × 430/320 × light/dark), `adv-ajustes-*` y `adv-ajustes-fondo-*`, `adv-respaldo-*`, `adv-mas-*` y `adv-mas-fondo-*`, `adv-nav-*` (barra), `adv-mas-al-tocar-{430,390,320}.png` (B4), collages `adv-_collage-*.png` que miré uno por uno.

## Cómo llegué aquí
Supuse que el commit base es `7e2ce8c` (lo dice el informe y el log). Pesé más las pruebas de la suite que mi opinión visual: tres fallas reproducibles valen más que cualquier gusto. B4 lo marqué bloqueante aunque la causa sea anterior porque el spec F5 vive de ese recorrido; si Wilmer prefiere contarlo como menor, el arreglo es el mismo. Donde tengo dudas: si el ¢ a 9,5 px se lee en un iPhone real sin zoom (en Chromium a 2× sí); la regla «nada bajo 14 px» no se escribió pensando en glifos de íconos. Sesgo posible: soy el mismo modelo que el constructor y tiendo a aceptar sus supuestos; por eso corrí las pruebas que él no corrió en vez de fiarme de su tabla.
