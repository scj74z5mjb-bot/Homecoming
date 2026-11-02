# Prueba independiente de la v7.89 (spec 6ac, «Cada grupo del PRO puede llevar un emoji, con un selector que se desliza»)

La escribió un agente que no construyó la v7.89 (regla 12), desde el texto de `## 6ac, v7.89` de `docs/HOMECOMING-v7-SPEC.md` (con 6ac.1, 6ac.2 y 6ac.3, y los cambios de 4879fedf y 34a7178b), sin leer el código nuevo. Para llegar a las hojas usa lo que ya existía en la v7.88 (`#bgEdit`, `.bg-cbtn[data-g]`, `.bg-c[data-c]`, `.bg-ci`, `#bgCSample`, `[data-action=bg-c-ok]`, `[data-action=bg-save]`, Ajustes › Más, `#restoreFile`) y lo que 6ac nombra (`S.pro.grp[i].e`, las claves de 6ac.1). El selector nuevo se busca por lo que hace, no por sus clases. `emoji.py` tiene en el docstring lo que mide cada caso y los supuestos S1–S13 que la app tiene que cumplir; `_e789.py` los lectores (un guion que se carga antes que la app) y los gestos con el dedo (CDP).

```
CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v789/emoji.py [carpeta-de-la-app]    # SOLO=e04 corre un caso
cd pruebas && FONTCONFIG_FILE=$PWD/letra-angosta.conf SOLO=e08,e02,e10 python v789/emoji.py ../app            # con la letra angosta
V788=<carpeta>/app                # la v7.88 congelada, para e01 («se ve como en la v7.88») y e05 («la v7.88 abre un archivo con e»)
pruebas/v789/viejas.sh [carpeta]  # las pruebas viejas de la última viñeta de 6ac.3 (LETRA=angosta también corre botonestest y margenestest con la otra letra)
cd pruebas && python v789/rev4.py ../app   # revisión 4 (H-A, H-B, H-C, H-E): un caso por hallazgo, SOLO=h_a; falla con 368f711c y pasa con 13c6ab6a (la escribió otro agente; ver su encabezado sobre el reloj fijo)
```

## La v7.88 que usan e01 y e05

La v7.88 es la carpeta `app/` de `proto/v788` @ `1aa53ed6`. `/tmp/claude-0/w788-fin/app` no sobrevive al contenedor, así que la prueba la busca así: `V788` si está puesta (tiene que tener `index.html`); si no, `/tmp/claude-0/w788-fin/app`; si no, la saca del git del repo (`git archive 1aa53ed6 app` a una carpeta temporal que se borra al terminar). Para rehacerla a mano:

```
mkdir -p /tmp/claude-0/w788-fin && git archive 1aa53ed6 app | tar -x -C /tmp/claude-0/w788-fin    # desde la raíz del repo
```

Si no hay forma de tenerla, **e01 y e05 fallan** (`ok_sin_clave_v788_disponible`, `ok_vacio_v788_disponible`, `ok_v788_disponible`), no se quedan en un `info_`: sin la v7.88, «se ve como en la v7.88» y «la v7.88 abre un archivo con e» no se comprobaron.

## Casos y viñetas de 6ac.3

| Caso | Viñeta de 6ac.3 | Qué mide |
|---|---|---|
| e01-sin-emoji | 1 | Sin emoji (grupos sin la clave `e` y con `e:""`): las 5 cajitas de Tu plata y el título de las 5 hojas del grupo dicen lo mismo y tienen el mismo puntito que la v7.88; los 5 círculos de «Cuánto va a cada grupo» y de la hoja de color con «?» blanco y en negrita; la muestra con puntito; la fila abre con «?» en el centro y escogido |
| e02-deslizar | 2 | La fila: 21 botones en el orden de 6ac 5, de borde a borde de la hoja, se desliza, imán (`scroll-snap`), bordes que se desvanecen, círculo fijo violeta (en píxeles: anillo violeta; con «?», blanco en el centro; con un emoji, el emoji encima). Deslizar con el dedo hasta 🍦: **con el dedo todavía abajo** el círculo violeta y la muestra ya dicen lo del centro; al soltar, 🍦 en el centro y escogido, los otros cuatro con «?», el del centro más grande, el «?» de la fila en `--muted`. Soltar entre dos emojis deja uno en el centro. Deslizar hasta «?» lo quita (vuelve el puntito). Tocar 🏠 lo lleva al centro y lo escoge |
| e03-guardar | 3 | «Listo» pone 🍦 en el círculo de «Cuánto va a cada grupo» sin tocar `S`; «Guardar» lo guarda en `S.pro.grp` y localStorage (solo en Gustitos); los 3 lugares y los círculos; después de recargar, igual; el archivo de «Descargar respaldo» lo lleva; deslizar a «?» y guardar lo quita; salir con atrás sin «Guardar» no lo guarda (ni después de recargar) |
| e04-otro | 4 (y 6ac 6, 6ac.2) | «Otro emoji» es un botón; el campo y `bg_emo_f` aparecen entre la fila chica y el selector; rechaza «a», «12», «🦜🦜», «<b>», «©» y «™» (se sacude) y vacío, sin cambiar el emoji ni pintar HTML; acepta 🦜 sin sacudir: entra a la fila después del «?», en el centro y escogido, y la hoja se vuelve a pintar sin el campo (6ac.2); vacío después no lo quita; se guarda; al abrir otra vez 🦜 sigue después del «?» y en el centro; si se escoge 🏠 y se cierra la hoja, al volver 🦜 ya no está; acepta 1️⃣ y 👍🏽 (6ac.2) |
| e05-archivo | 5 (y regla 6) | Restaurar un archivo con `e` = `<img …onerror>`, «ab», «🦜🦜», 7 y `{}`: entra (el nombre del archivo queda), grupos sin emoji, puntitos, «?» en los círculos, sin HTML ni `window.__xss`; con 🦜 y 🏠 entra con los dos. Lo mismo guardado ya en el teléfono. La v7.88 abre los dos archivos sin errores. **La comprobación de la regla 6 no puede fallar por sí sola**: la app filtra el `e` antes de pintarlo (`bgEmoOk`, según el revisor independiente), así que un mutante sin `esc()` en el pintado (`bgMark`) pasa igual. Lo que mide es que lo malo no llegue a la pantalla, no que el pintado escape |
| e06-ejemplo-borrar | 6 (y 6ac.2) | Con emojis puestos (control: se ven en Tu plata): «Datos de ejemplo» deja los grupos sin emoji (en `S`, localStorage y los 5 círculos), conserva nombres y colores (6ac.2); «Borrar todo» no deja ningún emoji en localStorage ni en `S`, tampoco después de recargar |
| e07-lector | 7 | En ES y EN: 21 botones en el árbol del lector; el «?» se llama «Sin emoji» / «No emoji»; cada emoji por su nombre; `[pressed]` solo en el escogido; Tab desde «Otro emoji» entra a la fila; flecha derecha y dos izquierdas mueven el escogido (y el círculo de arriba) |
| e08-anchos | 8 | Las 8 claves de 6ac.1 con el texto exacto en ES y EN; paridad de claves; `bg_edit`, `bg_split_b`, el título, `bg_color_b`, la fila chica, `bg_emo_f` en pantalla; orden de arriba abajo de la hoja de color; la fila chica en un renglón; a 320, 390 y 440, de día y de noche, ES y EN: nada se sale ni se corta y nada se desliza de lado (página, `#sheet`, `#sheetBody`) en «Cuánto va a cada grupo», la hoja de color (con la fila al final, después de arrastrar el dedo de lado sobre el título y con «Otro emoji» abierto), Tu plata y la hoja del grupo; los emojis dentro de los círculos |
| e09-colores | (6ac 2) | Dos grupos con el mismo color: el círculo muestra el del grupo que se edita si es el suyo, si no el primero en el orden de D1; un color sin grupo queda vacío; el círculo del centro es del color del grupo; tocar otro color arriba lo cambia (también en píxeles) sin perder el emoji, y el círculo de ese color muestra lo que se escoge |
| e10-movimiento | (6ac «Reducir movimiento») | Con reducir movimiento, tocar 🍚 lo deja en el centro en menos de 80 ms, medidos de verdad dentro de la página (del click, en fase de captura, al primer cuadro con 🍚 a 2 px o menos del centro; con b6375347: 24 ms, 2 cuadros), y el del centro mide lo mismo que un vecino; sin reducir, el del centro es más grande y el tiempo solo se informa (162 ms, 12 cuadros), porque 6ac no dice cuánto tiene que tardar |
| e11-otro-de-la-fila | (6ac.2 «el campo se cierra y el teclado se va») | Un emoji que ya está en la fila (🏠) escrito en «Otro emoji», a 320 y 390, ES y EN: el campo se cierra (sin campo ni `bg_emo_f`), nada editable con el foco, «Otro emoji» sin `aria-expanded="true"` (6ac no nombra `aria-expanded`; se pide que no diga «abierto»), 🏠 en el centro y escogido, la fila con los 21 de siempre, el círculo violeta y la muestra con 🏠. Falla con 3aafa5e1 (el campo queda abierto, con el foco y `aria-expanded="true"`) y pasa con b6375347 |
| — | 9 | Tiene que fallar con la v7.88: ver abajo |
| — | 10 | Todos los casos fallan con errores de consola o de página (`errores_*`). Las viejas, con `viejas.sh` |

## Con la v7.88 (viñeta 9)

Se corrió con `APP=/tmp/claude-0/w788-fin/app` (v7.88 congelada). Fallan los 10 casos por lo que les falta, sin excepciones de la prueba ni errores de consola: no hay fila (e02, e04, e07, e10 y parte de e01), los círculos no tienen «?» (e01, e05, e06), el emoji no se guarda ni se ve (e03, e05, e06), faltan las 8 claves de 6ac.1 y los textos en pantalla (e08), los círculos compartidos no muestran emoji (e09). Lo que la v7.88 ya cumplía pasa: Tu plata y la hoja del grupo con puntito (e01), el archivo con `e` malo entra sin HTML (e05), «la v7.88 abre un archivo con e» (e05), «Borrar todo» (e06), la página no se desliza en «Cuánto va a cada grupo» (e08).

## Mutantes (la prueba tiene que poder fallar)

`mutantes.sh <nombre> '<js>'` hace una copia de la app con un guion pegado antes de `</body>`, en una carpeta nueva por corrida (`mktemp -d`, bajo `/tmp/claude-0` si existe; imprime la ruta de la `app`): dos corridas a la vez no se pisan, y las carpetas viejas se borran a mano. Ninguno lee el código de la v7.89: cambian el CSS, atributos de `#sheet`, localStorage o ponen algo encima. Se corrieron sobre la v7.89 de `proto/v789` (96e2e765), cada uno con el caso que lo tiene que atrapar. Los 11 mueren (M10 y M11 se corrieron con b6375347).

| # | El error | Guion (resumido) | Lo atrapa |
|---|---|---|---|
| M01-sin-iman | sin imán | CSS `#sheet *{scroll-snap-type:none!important}` | e02 (`iman_scroll_snap`, `soltar_entre_dos_queda_uno_en_el_centro`, `deslizar_a_interrogacion`) |
| M02-interrogacion-negra | el «?» negro | CSS `color:#000` en `.bg-ci` y `.bg-cbtn` y lo de adentro | e01 (`*_split_5_con_interrogacion`, `*_color_5_con_interrogacion`) |
| M03-sin-desvanecer | bordes sin desvanecer | CSS `mask-image:none` en `#sheet *` | e02 (`bordes_se_desvanecen`) |
| M04-centro-igual | el del centro del mismo tamaño | CSS `transform:none; font-size:inherit` en los botones de `#sheet` | e10 (`sin_reducir_el_del_centro_mas_grande`) |
| M05-sin-nombre-interrogacion | el «?» sin «Sin emoji» | quita `aria-label` del botón «?» | e07 (`*_lector_interrogacion_se_llama_sin_emoji`) |
| M06-sin-aria-pressed | sin `aria-pressed` en la fila | quita `aria-pressed` en `#sheet` salvo `.bg-c` | e07 (pressed y flechas) |
| M07-no-guarda-e | `e` no llega a localStorage | `Storage.setItem` borra `pro.grp[i].e` | e03 (`guardar_en_S_y_localStorage`, todo `recargado_*`, `respaldo_lo_lleva`) |
| M08-pagina-ancha | la hoja más ancha que la pantalla | CSS `#sheet .bg-cs{min-width:420px}` | e08 (`*_nada_se_sale`, `*_no_se_desliza`, `*_no_mueve_la_hoja`) |
| M10-suave-con-reducir | con reducir movimiento, el salto se desliza suave | CSS `#sheet *{scroll-behavior:smooth!important}` | e10 (`reduce_salta_directo_menos_de_80_ms`: 163 ms) |
| M11-salto-tarde | el salto llega 200 ms tarde | `scrollTo`, `scrollBy` y `scrollIntoView` con `setTimeout` de 200 ms | e10 (`reduce_salta_directo_menos_de_80_ms`: 209 ms) |
| M09-circulo-encima | el círculo del centro tapa los emojis | un círculo violeta fijo encima del centro de la fila | e02 (`pixeles_circulo_violeta_y_interrogacion_blanca`, `pixeles_el_emoji_va_encima_del_circulo`) |

## Contra la v7.89 construida

Con la v7.89 de `proto/v789` (96e2e765) pasan los 10 casos, también con la letra angosta (e02, e08, e10). Se corrió la prueba contra lo construido sin leer su código; cuatro cosas de la prueba se arreglaron después de esa corrida porque estaban mal escritas desde el spec (no por la app): el primer renglón se leía con `innerText` (que parte los hijos flex en renglones) y ahora se mide con `Range`, y el nombre largo puede seguir abajo; lo que es solo para el lector (`.sr`, 1 px) ya no cuenta como «cortado»; «la hoja no se desliza de lado» ahora mira si la caja se puede deslizar (overflow-x) y su `scrollLeft`, no el ancho que sobra de una caja que no se desliza; y e10 tocaba un emoji que quedaba medio afuera (ahora 🍚).

## No comprobado

No se probó en iPhone ni en Safari (WebKit no está en el contenedor): el imán y el arrastre con el dedo son de Chromium (CDP), los emojis son los de Noto Color Emoji, VoiceOver no se probó (el árbol del lector es el de Chromium). Lo que pide 6ac.4 lo mira Wilmer en el teléfono.
