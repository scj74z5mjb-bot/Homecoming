# F1 · Letra B («tres tamaños») con los cuatro arreglos y la nota del interés supuesto — informe

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-1` · rama `proto/carril-1` (base `7e2ce8c`). Sin push.

## Qué cambié (por archivo y función)

`app/index.html` (único archivo tocado):

1. **CSS, bloque nuevo al final de `<style>`** («v7.52 · letra B»):
   - Tres variables: `--t-rotulo:.875rem` (14), `--t-lectura:1.0625rem` (17), `--t-titulo:1.375rem` (22).
   - Lectura (17 px): `.lead,.focus-body,.body,.step .c span,.step .c strong,.tour p,.result,.row-btn,.runway,.wz-item,.wz-row,.brk-row,.receipt .brk-row,.card-link,.seg button,.how,.hint,.btn,.btn.small,.onb-back,.ach-t span,.ach-t strong,.stk-empty,.confirm,.chip,.add,label,input,select,.money,.linkbtn,.wz-rm,.wz-help summary,.toast,.onb-err`.
   - Rótulos (14 px): `.eyebrow,.tour-n,.ach-g,.stk-meta,.fundmarks,.step .n,.step .v small,.row-btn .name small,.row-btn .amt small,.ms .h,.tab,.steps-count,.step-no,.ach-t em,.rc-edit,.wz-badge,.slot-wm,.slot-no`; y las etiquetas SVG del anillo `.ring-pct,.ring-sub` a 14 px (antes 11 y 10).
   - Títulos (22 px): `h2,.section-title,.focus-title,.tour h3,.sheet h3,.wz-opt-t`.
   - Gris solo en rótulos: `.lead,.focus-body,.body,.hint,.step .c span,.tour p,.ach-t span,.stk-empty,.brk-lab,.seg button,.chip,.result` pasan a `--text`; `.chip.on,.seg button.on` a `--cta`.
   - Fuera de la regla, a propósito: `h1`, `.big`, `.brand`, `.onb-q`, `.sync-key` (clave de rescate, sigue a 19 px monoespaciada con su `letter-spacing`), `.money` (la cifra bajo el número grande: sube a 17 pero **sigue gris**).
   - Arreglo 1: `.term-q{font-size:inherit;color:var(--accent);font-weight:600}` («¿Qué es?» azul, mismo tamaño que la palabra).
   - Arreglo 2: `.btnrow.col{flex-direction:column}.btnrow.col .btn{width:100%;flex:none}`.
   - Campos: `input,select{padding:11px 12px}` para que midan 48 px como antes y como el campo de fecha (a 17 px medían 50; `margenestest` lo detectó).
2. **`vDebts()` (tarjeta «Tu plan»)**: la fila de «Cambiar mi pago» / «¿Y si…?» pasa de `btnrow` a `btnrow col`. Medido en ES y EN a 320/360/390/430: los dos a todo el ancho (234/274/304/344 px), una sola línea cada uno, 17 px.
3. **`shTotal()` (anillo de «Debés en total»)**: el rótulo del centro (`tot_center`) va en dos `<text>` cuando pasa de 14 caracteres («You owe» / «in total»); en español «Debés en total» sigue en una línea. Sin esto, a 14 px el inglés tocaba el anillo (hueco interior de 106 px, texto de 112).
4. **Nota del interés supuesto**:
   - `aprAssumed(d)` (nueva, junto a `isOnbDebt`): `aprUnknown` («No la sé», tope legal) o la marca `aprAssumed`; un plan viejo sin la marca cuenta por la deuda de la bienvenida con su 20 %.
   - La deuda de la bienvenida (`onbFinish`, `debts:[...]`) se crea con `aprAssumed:true`.
   - `debtSave()`: al cambiar la tasa, `o.aprAssumed=false` (la nota desaparece).
   - `vToday()`: bajo `.money` en la tarjeta de horas, `<p class="body">` con `apr_note` para la primera deuda viva con tasa supuesta.
   - `shHist()` (hoja de la deuda): la misma nota bajo las filas de «Sus datos» cuando `aprAssumed(d)`.
   - `okShared`/`okFile` no cambian: no filtran campos extra, así que la marca viaja en el respaldo y en la fusión (`merge3` por clave).

## Claves I18N

- **Agregada**: `apr_note` — ES «Supuse un {rate} % de interés al año. Si sabés tu tasa, cambiala en Deudas.» · EN «I assumed {rate}% interest a year. If you know your rate, change it in Debts.»
- Quitadas: ninguna. Renombradas: ninguna. Paridad: 780 = 780 (invariantes.py).

## Palabras bajo 16 px, antes y después (script propio `medir_f1.py`, ejemplo «Dos caminos distintos», día; de noche los conteos son iguales)

| pantalla | ancho | palabras | <16 antes | <16 después | <14 antes | <14 después | gris antes | gris después | tamaños antes | después | alto antes | después |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hoy | 430 | 167 | 137 (82 %) | 29 (17 %) | 62 | 0 | 107 | 38 | 10 | 7 | 1658 | 1781 (+7 %) |
| deudas | 430 | 255 | 224 (87 %) | 47 (18 %) | 129 | 0 | 189 | 63 | 9 | 6 | 1971 | 2218 (+12 %) |
| plata | 430 | 260 | 237 (91 %) | 61 (23 %) | 78 | 0 | 193 | 66 | 9 | 6 | 2309 | 2538 (+9 %) |
| progreso | 430 | 517 | 509 (98 %) | 162 (31 %) | 321 | 0 | 304 | 115 | 9 | 6 | 2814 | 2955 (+5 %) |
| camino | 430 | 187 | 167 (89 %) | 8 (4 %) | 27 | 0 | 120 | 7 | 9 | 5 | 1181 | 1389 (+17 %) |
| hoy | 320 | 167 | 137 (82 %) | 29 (17 %) | 62 | 0 | 107 | 38 | 10 | 7 | 2013 | 2292 (+13 %) |
| deudas | 320 | 255 | 224 (87 %) | 47 (18 %) | 129 | 0 | 189 | 63 | 9 | 6 | 2383 | 2717 (+14 %) |
| plata | 320 | 260 | 237 (91 %) | 61 (23 %) | 78 | 0 | 193 | 66 | 9 | 6 | 2724 | 3073 (+12 %) |
| progreso | 320 | 517 | 509 (98 %) | 162 (31 %) | 321 | 0 | 304 | 115 | 9 | 6 | 2874 | 3335 (+16 %) |
| camino | 320 | 187 | 167 (89 %) | 8 (4 %) | 27 | 0 | 120 | 7 | 9 | 5 | 1450 | 1622 (+11 %) |

Tamaño mínimo después: 14 px en las 40 combinaciones (4 anchos × 2 temas × 5 pantallas); ningún desborde horizontal. Las «<16 después» son los rótulos de 14 px (eyebrows, pestañas, líneas chicas de las filas). Hoy tiene 7 tamaños (14, 16, 17, 22 y los tres del número grande/h1); los demás 5–6.

## Pruebas corridas (en el worktree, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

Primera corrida (tras los commits 1 y 2) y segunda corrida completa (tras el commit 3). Logs en `logs/` y `logs2/`.

- **botonestest.py**: exit 0. `fuera` y `cortado` vacíos en 320/360/390 × día/noche, 4 pestañas, 14 hojas y Armá tu plan; `errores` vacíos. `columnas` solo trae los dos grupos que la prueba permite (`PERMITIDO`): `on|>seg` (Ajustes, «Español»/«Claro») y `term|card>hint methods-line» («Bola de nieve»/«Avalancha», texto en línea que se parte). Los dos aparecen igual con la versión base `7e2ce8c` (lo corrí aparte: `botonestest-base.log`); con la letra nueva el de «term» sale a 390 en vez de a 320/360. No son botones apilados.
- **margenestest.py**: primera corrida **falló** (assert): 32 hojas con campos de 48 y 50 px mezclados («Ya pagué», «Me cayó plata extra», gastos del año) y `dos` con 2 px de diferencia. Arreglado con `padding:11px 12px` (commit 3). Segunda corrida: exit 0, `malos` vacío, alturas vistas {48}, márgenes {(22,22)} en todas las hojas, `errores` vacíos en SE/14/ProMax/320 × día/noche.
- **v710.py**: exit 0. `layout_problems: []`, `errors_390/360/320: []`; los nueve `*_insurance_shown: false` son las hojas que no son de préstamo (esperado; `pay_loan`/`debt_loan` true); todo lo demás true. Igual en las dos corridas.
- **invariantes.py**: exit 0. i1–i8 true, `i6_leaks: []`, i18n es 780 / en 780 ok, deshacer ok, confirmación ok, recorrido ok, `errors: []`.
- **hoytest.py**: exit 0. Todos los valores true; `errors_*` vacíos; `reel_aligned` true; `piggy_night_face` true.
- **v727test.py**: exit 0. Todos true, incluidas las hojas a 320 (`receipt_no_overflow_*`, `total_no_overflow_*` para base_390, house_320 y tight_320); `errors_*` vacíos.
- Además, revisión propia `rev.py` (ES y EN, 320/360/390/430): «¿Qué es?» 17 px y azul (`--accent`); clave de rescate 19 px con `letter-spacing` 0,57 px; cajitas del álbum a 14 px sin recorte (`scrollWidth == clientWidth`); la nota de Hoy y de la hoja a 17 px color `--text`; tras cambiar la tasa a 24 % la marca se apaga y la nota desaparece; cero errores de consola.

No toqué `simulate`, `rank` ni `mins`: mathcheck.py no aplica.

## Capturas

`capturas/` (76): Hoy, Deudas, Tu plata, Progreso, paso 4, hoja de la deuda, «Debés en total», recibo de «Hasta que te paguen», a 430 y 320, día y noche, con «Tarjeta cara» (`cards-*`) y el de siempre (`siempre-*`, `sample()`); además `siempre-*-hoja-clave.png`, `siempre-*-hoy-bienvenida-nota.png` y `siempre-*-hoja-deuda-nota.png`. Las de página completa muestran la barra de pestañas en medio: es un artefacto de la captura larga con la barra fija, no de la app. `caps/revision/` tiene las de la revisión propia y `caps/antes` / `caps/despues` las de la medición. Las miré: nada cortado ni fuera de pantalla; a 320 los rótulos largos («DEBÉS EN TOTAL», «HASTA QUE TE PAGUEN») se parten en dos líneas y en el recibo a 320 «Lo básico (tu cálculo)» ocupa cuatro renglones junto al «Cambiar» (ya se partía a 15 px; ahora más).

## Decisiones donde el spec no llegaba (SUPUESTO)

- **SUPUESTO 1 — «en Hoy la primera vez»**: lo leí como «mientras la tasa siga supuesta»: la nota sale en Hoy desde la primera vez y se va cuando la persona pone su tasa (o la deuda queda en cero). No es un aviso de una sola vez que se cierra: quien no la cambia la sigue viendo. Si Wilmer quería que saliera solo una vez, es una marca más (`S.dismissed`) y una línea.
- **SUPUESTO 2 — una nota, dos casos**: la misma frase sirve para «No la sé» con `{rate}` = tope legal (36.48 %) y para la bienvenida (20 %). El spec solo escribió la de 20 %. El «próximo paso» «Revisá una tasa» y «(el máximo legal)» en las filas siguen como estaban.
- **SUPUESTO 3 — la marca `aprAssumed`** en vez de deducirlo por nombre y tasa: si la persona escribe 20 % a mano, la nota no debe salir; con la marca no sale. Para planes anteriores sin marca, la deuda de la bienvenida con 20 % cuenta como supuesta.
- **SUPUESTO 4 — el anillo**: las etiquetas SVG del anillo también entran en «nada bajo 14» (el spec dice «ninguna pantalla ni hoja»); el rótulo del centro largo va en dos líneas. Las cifras dentro de las monedas del tarrito ya estaban a 14.
- **SUPUESTO 5 — `label` e `.hint` a 17 px y en `--text`**: seguí la variante B de referencia (las etiquetas de campo y las ayudas se leen, no son rótulos). `.step-no` («Ahora no» de los próximos pasos) queda a 14 px gris como en la referencia.
- **SUPUESTO 6 — azul de «¿Qué es?»**: `--accent` (el mismo de la palabra subrayada y de «Ver de dónde sale ›»), no `--cta`. De día son el mismo color; de noche también (#B5C6FF).
- **SUPUESTO 7 — rótulos a 320**: se dejan partir en dos líneas (la síntesis lo señaló como «decidir»); no acorté textos ni bajé tamaño.

## Qué quedó sin hacer y por qué

- No subí el caché de `app/sw.js`: el spec 6l E dice que las versiones (v7.52…) se numeran al unir los carriles.
- No toqué el spec: 6l A ya describe esto; la nota de versión v7.52 se escribe al unir.
- `.btn.soft` mide 54 px y `.btn` 52 en la columna (borde de 1 px del suave): venía de antes (50/52), no lo cambié.
- Progreso con dos años de uso crece (la síntesis lo advirtió): con los datos de ejemplo pasa de 2874 a 3335 px a 320 (+16 %); Progreso B (carril 1, paso 4) es lo que lo recorta.

## Commits (rama `proto/carril-1`)

- `1415ca7` Campos a 48 px con la letra de 17 px: 11 px arriba y abajo, igual que el campo de fecha
- `98e924a` La nota del interés supuesto (spec 6l A, F1): «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.»
- `409ed07` Letra B, «tres tamaños» (spec 6l A, F1): 14 rótulos, 17 lectura, 22 títulos; nada bajo 14 px; gris solo en rótulos


---

## Ronda 1 (arreglos tras el adversario, 2026-10-01)

Carpeta de esta ronda: `r1/` (scripts, logs, capturas). Solo cambió `app/index.html` (CSS y una línea de `shTotal()`); ningún archivo de `pruebas/` se tocó; sin `(?<`; sin claves I18N nuevas ni cambiadas (paridad 780/780).

### Bloqueantes: reproducido → arreglado → demostrado

| | Reproducido (antes) | Cambio | Demostrado (después) |
|---|---|---|---|
| **B1** paso 4 a 320 ES, título bajo el círculo | `adv4.py`: texto termina en x=268, círculo empieza en 260, `overlap:true` | `.wz-opt[role=radio] .wz-opt-t{padding-right:30px}` (solo las opciones con círculo; 22 px de círculo + 16 de borde − 18 de relleno = 20, más 10 de aire) | `adv4.py`: 320 ES «La más pequeña primero» en 2 líneas, termina en x=113, `overlap:false`; 320 EN, 360 ES, 390 EN una línea sin tocar el círculo. Captura `adv-paso4-320-nuevo.png` (regenerada) y `r1/capturas/cards-320-*-paso4.png` |
| **B2** «Pagos de este mes» a 320: nombre en 30–39 px, palabras letra por letra | `r1/pay.py` antes: 320 cards nombre 39/30 px, filas 175–226 px, hasta 6 renglones; 360: 70–79 px, 4 renglones; 375: 85–94 px, 3 renglones; 390: 100–109 px, 2 renglones | `@media (max-width:389px){#payList .row-btn{flex-wrap:wrap;row-gap:4px} .name{flex:1 1 100%} .amt{flex:1;text-align:left}}`: nombre a todo el ancho; debajo, monto a la izquierda y «Ya pagué» (o ✓) a la derecha | `r1/pay.py` después: a 320/360/375 el nombre mide 234/274/289 px, **una línea**, filas de 125–126 px (antes 175–226 a 320), botón pegado al borde derecho de la fila (`btnR==rowR`); a 390 y 430 igual que antes. Fila pagada (`r1/paid.py`, pagando con el botón real): 107 px, ✓ a la derecha, sin errores. Capturas `r1/paylist-*.png`, `r1/paylist-pagada-320-dark.png` |
| **B3** total del anillo a 12 px con ≥ 12 caracteres | `r1/ring.py` antes: «₡248,300,727» 12 px (73 px de ancho); 14 caracteres 12 px; 15 caracteres 12 px | `fsz=tt.length>9?14:16` (se quita el escalón de 12) | `r1/ring.py` después: 12 caracteres → 14 px, 85 px de ancho; 14 → 96 px; 15 («₡24,503,300,727») → 103 px; el hueco del anillo mide 106 (2 × (64 − 11)), así que cabe hasta 15 caracteres sin tocar el aro. Captura `r1/gigante-320-dark-total.png` y `-430-light-` |
| **B4** segunda línea de «Cuánto va a cada deuda» a 17 px `--text` | `adv2.py` antes: `split: 17px --text`, `tus: 14px --muted` | `.wz-row small.hint{font-size:var(--t-rotulo);color:var(--muted)}` | `adv2.py` después: `split` y `tus` las dos `14px rgb(207,210,220)` (noche); alto de Deudas 3048 (antes 3159). Captura `r1/capturas/cards-320-dark-deudas.png` |

### Menores

- **M1 arreglado** (una línea): `.toast{width:max-content}` manteniendo `max-width:90vw`. `adv2.py`: el aviso en inglés a 320 pasa de 160 × 97 a 283 × 46 (una línea). Se ve en `r1/paylist-320-cards-es-light.png` («Logro nuevo: Tu plan armado» en una línea).
- **M7 arreglado** (una línea): `.btn.soft{padding:13px 17px}.btn.soft.small{padding:9px 15px}`, el borde de 1 px va dentro del relleno. `r1/extra.py`: en la columna de Tu plan, `.btn.soft` 52 × 234 y `.btn` 52 × 234 a 320; 52 × 344 a 430 (antes 54/52). `botonestest` sigue sin columnas desparejas.
- **M2** (recorte con «…» en el paso 1): no se cambió; es el mismo `text-overflow:ellipsis` de antes, no desborda, y el paso 1 lo rehace F2/Camino C en el carril 2. Queda anotado.
- **M3** (texto bajo 14 px dentro de los stickers que dibuja el código): no se toca; es arte provisional hasta los de Astra (regla 8). Queda anotado para no contar «nada bajo 14» a ciegas: la regla se cumple en la interfaz, no dentro de esos SVG.
- **M4 y M5** (nota con «No la sé» repite lo del próximo paso; con varias deudas supuestas la nota no dice cuál): decisión de Wilmer; sin cambio. Siguen como SUPUESTO 2 y 3 del informe de arriba.
- **M6** (filas de «Debés en total» a 320 con nombres larguísimos, 10 renglones): sin cambio; cabe y se parte sin desborde (`total_no_overflow_*` en v727test), y la hoja se rehace en F3 (horas en dos lugares) dentro de este carril.

### Palabras bajo 16 px, antes y después de la ronda 1 (`medir_f1.py despues2`, mismo ejemplo y reloj; `medidas-despues2.json`)

| pantalla | ancho | palabras | <16 ronda 0 → 1 | <14 | gris ronda 0 → 1 | tamaños | alto ronda 0 → 1 |
|---|---|---|---|---|---|---|---|
| hoy | 430 | 167 | 29 → 29 | 0 | 38 → 38 | 7 | 1781 → 1777 |
| deudas | 430 | 255 | 47 → 60 | 0 | 63 → 76 | 6 | 2218 → 2200 |
| plata | 430 | 260 | 61 → 61 | 0 | 66 → 66 | 6 | 2538 → 2533 |
| progreso | 430 | 517 | 162 → 162 | 0 | 115 → 115 | 6 | 2955 → 2954 |
| camino | 430 | 187 | 8 → 8 | 0 | 7 → 7 | 5 | 1389 → 1389 |
| hoy | 320 | 167 | 29 → 29 | 0 | 38 → 38 | 7 | 2292 → 2151 (−6 %) |
| deudas | 320 | 255 | 47 → 60 | 0 | 63 → 76 | 6 | 2717 → 2691 |
| plata | 320 | 260 | 61 → 61 | 0 | 66 → 66 | 6 | 3073 → 3065 |
| progreso | 320 | 517 | 162 → 162 | 0 | 115 → 115 | 6 | 3335 → 3333 |
| camino | 320 | 187 | 8 → 8 | 0 | 7 → 7 | 5 | 1622 → 1651 (+2 %, el título del paso 4 en dos líneas) |

Las 13 palabras más de Deudas bajo 16 px son las segundas líneas de «Cuánto va a cada deuda» que vuelven a rótulo (B4): eso era lo que el spec pedía. Mínimo 14 px en las 40 combinaciones (4 anchos × 2 temas × 5 pantallas); 0 desbordes; `errors: []`. Respecto a la base (antes de F1): Hoy 137 → 29, Deudas 224 → 60, Tu plata 237 → 61, Progreso 509 → 162, paso 4 167 → 8.

### Pruebas corridas (worktree, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor (`r1/logs/`)

- **botonestest.py**: exit 0. `fuera` y `cortado` vacíos en 320/360/390 × día/noche; `*-errores` vacíos; `columnas` solo los dos grupos permitidos de siempre (`on|>seg` en Ajustes y `term|card>hint methods-line` a 390).
- **margenestest.py**: exit 0. 184 claves; `malos`, `fuera`, `anchos`, `dos` vacíos en todas; `pad` (22,22) en las 128 hojas y (0,0) en los 48 pasos de Armá tu plan; alturas de campo solo {48} (320 campos); los 8 `*-errores` vacíos.
- **v710.py**: exit 0. `layout_problems: []`; `errors_390/360/320: []`; los únicos `false` son los nueve `*_insurance_shown` de hojas que no son de préstamo (esperado); el resto `true`.
- **invariantes.py**: exit 0. i1–i6 e i8 `true`, `i6_leaks: []`, i18n es 780 / en 780 `ok: true`; deshacer ok (6→5 pagos, saldo 9,200,000); confirmación cancela (`still: 3`); recorrido ok; `errors: []`.
- **hoytest.py**: exit 0. Todas las claves `true`; `errors_*` vacíos; `reel_aligned_light/dark` true; `piggy_night_face` true; orden de Hoy el esperado.
- **v727test.py**: exit 0. 86 claves, ningún `false` ni lista con contenido; incluye `receipt_no_overflow_*_320` y `total_no_overflow_*_320`.
- Además, los scripts del adversario rehechos: `adv4.py` (B1), `adv2.py` (B4, toast, anillo «house» 14 px, paso 1), y los míos `r1/pay.py`, `r1/paid.py`, `r1/ring.py`, `r1/extra.py`: cero errores de consola en todos.

### Capturas de la ronda 1

`r1/capturas/` (76 archivos, mismas pantallas que la ronda 0: Hoy, Deudas, Tu plata, Progreso, paso 4, hoja de la deuda, «Debés en total», recibo, clave y notas; a 430 y 320, día y noche; «Tarjeta cara» y el de siempre; `device_scale_factor=2`; `errores: []` en las 8 combinaciones). Más `r1/paylist-*.png` (B2 a 320/360/375/390/430, EN y «pequeñas»), `r1/paylist-pagada-*.png`, `r1/gigante-*-total.png` (B3). Miré: `paylist-320-cards-es-light`, `paylist-pagada-320-dark`, `gigante-320-dark-total`, `adv-paso4-320-nuevo`, `capturas/cards-320-dark-deudas`.

### SUPUESTOS de la ronda 1

- **SUPUESTO 4 (B2):** el punto de quiebre es 389 px: a 390 (iPhone 13/14) el nombre tiene 109 px y «Préstamo de la cooperativa» cabe en 2 líneas, así que la fila de una línea se queda; a 375 (iPhone SE) ya iba en 3 líneas con 94 px, por eso entra en la regla. Es el único `@media` por ancho de la app (los demás son de movimiento reducido). Hoy A (siguiente paso de este carril) saca esta lista a una hoja; la regla se revisa ahí.
- **SUPUESTO 5 (B2):** debajo del nombre, el monto va a la izquierda y «Ya pagué» a la derecha (el botón queda donde el pulgar lo busca, al borde); la fila pagada deja ✓ a la derecha.
- **SUPUESTO 6 (B3):** con 14 px caben hasta 15 caracteres (₡24,503,300,727) en el hueco de 106 px; no se agregó partición en dos líneas porque ese total no existe en Costa Rica para una persona. Si alguna vez pasa, el número tocaría el aro; lo anoto.
- **SUPUESTO 7 (M7):** se compensó el borde con 1 px menos de relleno en los botones suaves (horizontal también, 17/15 px), en vez de poner borde a todos los botones.

### Qué quedó sin hacer

M2, M3, M4, M5 y M6 por las razones de arriba (dos son decisión de Wilmer; dos los rehace un paso posterior; uno es arte provisional). Nada más pendiente de los hallazgos.

### Commits de la ronda 1 (rama `proto/carril-1`, sobre `1415ca7`)

- `4366e7c` Paso 4: el título de 22 px ya no se mete bajo el círculo de selección a 320 px
- `04cab2e` Tu plan: la segunda línea de «Cuánto va a cada deuda» vuelve a rótulo (14 px, gris), igual que en «Tus deudas»
- `2945d4d` Aviso flotante: ancho según el texto (ya no se encogía a la mitad de la pantalla)
- `77bf3ed` Botones suaves del mismo alto que los llenos (el borde de 1 px va dentro del relleno)
- `0a958cf` «Debés en total»: el total del anillo no baja de 14 px aunque pase de cien millones
- `68f1d83` «Pagos de este mes» bajo 390 px: la fila en dos renglones (nombre a todo el ancho; monto y «Ya pagué» debajo), ya no se parten las palabras letra por letra

Skills: ninguno de los listados aplica a arreglos de CSS en la app (no hay página, gráfico ni documento que entregar; el informe es un .md de la carpeta de trabajo que pidió la tarea).
