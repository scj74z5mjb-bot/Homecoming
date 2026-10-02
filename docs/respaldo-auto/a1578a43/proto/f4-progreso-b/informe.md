# F4 · Progreso B («corto a la vista») con la regla de «los dos que siguen» — informe

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, encima de `19ff832` (F4 · Hoy A). Sin push. Siete commits.

> **Ronda 1 (al final):** el tarrito chico queda solo a 320 (ya no en toda pantalla de 760 px de alto o menos), `way_pct` en español pasa a «{pct}%» y en inglés el tarrito nombra su logro como el sticker. Lo de SUPUESTO 1 y la fila `way_pct` de la tabla de claves quedan reemplazados por lo que dice esa sección. Spec: 6l A, «F4 · Progreso B»; ABANICO fila «Progreso B» y §4.

## Spec 6l, punto por punto (HEAD `de1c82d`)

| Pide el spec / la tarea | Estado | Dónde |
|---|---|---|
| Tarrito | Está, igual que antes en pantallas altas (190 px). En pantallas bajas va a la derecha a 104 px (ver SUPUESTO 1) | `vProgress()`, CSS `@media (max-height:760px),(max-width:359px) and (max-height:820px)` |
| Tres stickers: el último ganado y los dos que siguen | Está | `stkPick()` → `stkCardHTML()`, `#stkCard` |
| «Los dos que siguen»: no ganados más cerca de ganarse por `prog` (llevás ÷ pide), sin sorpresas; empate → `ACH_GROUPS` y, dentro del grupo, el más chico | Está | `achAvance()`, `achNext()` |
| Con 0 ganados: los dos que siguen y «Tu primer sticker llega con tu primer pago» | Está (ver «Choca» 1) | `stkCardHTML()`, clave `stk_empty` |
| Con todo ganado: los tres últimos | Está; también con solo sorpresas pendientes | `stkPick()` |
| Los tres últimos pagos con la fecha en palabras («12 de setiembre»; EN «September 12») | Está: «12 de septiembre» (ver SUPUESTO 4), «September 12»; de otro año, con el año | `paysCardHTML()`, `payRow()`, `dateWords()` |
| «Ver los 18 pagos ›» abre la lista completa (hoja) | Está; con 3 pagos o menos no sale (no hay más que ver) | `shPays()`, `{k:'pays'}` en la pila de hojas |
| «Cuánto del camino llevás › 16 %» como fila-puerta que abre lo que hoy muestra esa tarjeta | Está, dentro del tarrito; la hoja es la tarjeta de antes, igual (barra, «₡X pagados de ₡Y · 10% pagado», semanas, pagos, nota) | `puerta('data-action="way"', …)`, `shWay()` |
| El sticker que cae (6h) sigue pasando a la vista en la tarjeta de los tres | Está: cae el último ganado; si un pago trae varios, los otros caen al abrir el álbum (todos caen una vez) | `stkCardHTML()` consume `achDrop` |
| El álbum completo detrás de «Tu álbum › 9 de 26» | Está, en su hoja; tocar un sticker lo abre de cerca y al cerrar vuelve al álbum (6e8) | `shAlbum()`, `achievementsHTML()` |
| A 320 tiene que haber algo tocable al abrir | Está: a 320 × 568 la puerta «Cuánto del camino llevás» queda entera en 405–479 (la barra empieza en 488), en los 8 ejemplos, ES y EN, y con la persona recién llegada | CSS de pantallas bajas (SUPUESTO 1) |
| Puerta única: 17 px azul, flecha, 44 px, se toca la fila | Está: 3 puertas de 44 px (48 a 320 cuando «Cuánto del camino llevás» va en dos renglones) | `.puerta` (la de Hoy A) + `.puerta .val` |

## Qué cambié (por archivo y función)

### `app/index.html`

- **`achAvance(a)`, `achNext(L)`, `achEarnedOrder(L)`, `stkPick()`** (nuevas, después de `achievements()`): la regla. Ver abajo.
- **`vProgress()`** reescrita: `h1`, «¿Cómo funciona esta pantalla?», el tarrito (`#jarHero`) con `137 h`, «horas a casa», «Tu tarrito hacia {name}», la frase de lo que falta y la puerta del camino; `stkCardHTML()`; `paysCardHTML()`. Se quita la frase de arriba (`prog_lead`, «Cada pago que anotás trae horas de vuelta.»): la maqueta B no la tiene y a 320 ocupaba dos renglones (SUPUESTO 2). Se quitan variables que no se usaban (`glow`, `PH`, `prev`).
- **`puerta(act,lab,val)`** (nueva): la fila-puerta de Hoy A (`.puerta`), con un valor a la derecha si lo lleva («Tu álbum › 9 de 26»). En Hoy sigue su `door()` local, sin tocar.
- **`shWay()`** (nueva): «Cuánto del camino llevás» en hoja; el mismo contenido y los mismos números que la tarjeta de antes (`pct.toFixed(0)` igual que la puerta).
- **`paysSorted()`, `payRow()`, `paysCardHTML()`, `shPays()`** (nuevas): los pagos del más nuevo al más viejo (el mismo día: el último anotado primero, como `shHist`); las filas son las de antes (nombre con `esc()`, monto, horas de `payHours()`) con la fecha en palabras; la tarjeta lleva «Deshacer el último pago» (SUPUESTO 3), tres filas y «Ver los N pagos ›»; la hoja lleva todas y se registra en la pila (`{k:'pays'}`) para que el historial de una deuda vuelva a ella.
- **`dateWords(iso)`** (nueva, junto a `fmtDate`): «12 de septiembre» / «September 12» con `date_dm` (ya existía); de otro año, `date_dmy`. Una fecha que no empieza con `AAAA-MM-DD` sale con `esc()` (regla 6).
- **`achProgText(a)`** (nueva): el «4 de 6 meses / 137 de 173 h / 1 de 5» que estaba copiado en `shStk()` y en `achievementsHTML()`; ahora lo usan las dos y la fila de tres.
- **`achievementsHTML()`**: deja de ser una tarjeta (`<section class="card ach"><h2>Logros`) y pasa a ser el contenido de la hoja (`<div class="ach"><h3>Tu álbum`); lo demás igual. **`shAlbum()`** (nueva) la abre con `{k:'album'}`.
- **`stkCardHTML()`** (nueva): `#stkCard`, «Logros», `.stk-tira` con los tres (ganado: el sticker con su rotación y caída, `stickerFR(a,a.i,'t')` para que sus ids no choquen con el álbum ni con la cajita de cerca; «Ya lo tenés». Pendiente: la cajita «homecoming No. NN» y lo que llevás), la frase con 0 ganados y la puerta al álbum.
- **Despachador**: `album`, `pays`, `way`.
- **`TIPS.progress`**: sin pagos, el paso 2 del recorrido ilumina `#stkCard` (antes `#view .ach`, que ya no existe en la pantalla). Con pagos sigue en «Deshacer el último pago».
- **Frase del tarrito** (`e0705a6`): «Faltan {left} h. Cuando se llena, se celebra y empieza el siguiente.» en vez de «{have} de {need} horas. …» (SUPUESTO 5); con una hora, `jar_sub_one`.
- **CSS**: `.puerta .val`; `#jarHero .puerta`; `.stk-tira` (3 columnas), `figure`, `.ach-slot` fluida (`aspect-ratio:96/68`), `figcaption` en 14 px (rótulo; nombre en `--text`, lo que llevás en `--muted`); `#stkCard .stk-empty`; a menos de 360 px de ancho se esconde «homecoming» dentro de la cajita vacía de la fila (66 px de cajita contra 72 de la palabra: queda «No. 12»); `#sheet .ach-list` sin alto máximo ni máscara (la hoja ya se desplaza); el tarrito en pantallas bajas.

### `pruebas/`

Ningún caso ni assert quitado. Lo que cambia de lo que esperaban está escrito en cada commit.

- **`achtest.py`**: (a) el caso de «reducir movimiento» leía `#hoursCard .big`, que Hoy A cambió por `.dato`: ahora lee `.dato` y verifica que no queden carretes (la prueba se caía antes de imprimir nada en la base). (b) Mide la fila de tres en la pantalla y el álbum en su hoja (nada se sale; lo escrito en la cajita no se sale de ella). (c) Lee el conteo, las sorpresas y el inglés en la hoja del álbum. (d) Nuevo, con assert: los seis casos de «los dos que siguen» (función y pantalla), la caída en la tarjeta de los tres y en el álbum, las tres puertas (álbum con 26 filas y vuelta desde la cajita de cerca; camino con el mismo %; pagos: 3 filas con fecha en palabras, «Ver los 18 pagos», 18 en la hoja, vuelta desde el historial), el tarrito que cuadra con su sticker («137 h», «Faltan 36 h.», «137 de 173 h»), «Falta 1 h» / «1 h to go», la fecha con HTML escapada, `ach_prog_h` con el espacio que no se parte, y algo tocable al abrir en seis tamaños × cuatro casos.
- **`stktest.py`**: reloj fijo (20/9/2026): un pago anotado del 1 al 4 del mes gana la sorpresa «s_early» y `drop_ok` fallaba según el día (hoy, 1 de octubre, fallaba en la base). Las imágenes se leen en el álbum (hoja) y además en la tarjeta (`repo_img_iff_stk_tira`); la caída se lee en la tarjeta y en el álbum (los mismos tres, `drop_tira_one`).
- **`v725test.py`**: las horas de todas las filas se suman en «Ver los N pagos» (en la pantalla quedan tres); p3 se abre desde esa lista; el álbum se abre con «Tu álbum ›» y los clics a stickers van dentro de `#sheet`; después del historial, `closeSheet(true)` (cerrar el historial ahora vuelve a la lista de pagos, 6e8).
- **`botonestest.py`**: mide también `shAlbum()`, `shPays()` y `shWay()` (18 hojas).
- **`seguridadtest.py`**: el caso 3 (fecha con HTML) busca p1 en la pantalla y, si no está entre los tres, en `shPays()`, para que la hoja de la deuda se siga abriendo.

## La regla de «los dos que siguen» (código tal cual)

```js
function achAvance(a){const p=a.prog?a.prog():null,pide=p&&p[1]>0?p[1]:1,llevas=p?Math.min(pide,Math.max(0,+p[0]||0)):0;return {r:llevas/pide,pide};}
function achNext(L){const g=a=>ACH_GROUPS.indexOf(a.g);return (L||achievements()).filter(a=>!a.ok&&!a.secret).map(a=>({a,...achAvance(a)})).sort((x,y)=>y.r-x.r||g(x.a)-g(y.a)||x.pide-y.pide||x.a.i-y.a.i).slice(0,2).map(o=>o.a);}
function achEarnedOrder(L){const ok=(L||achievements()).filter(a=>a.ok),by=new Map(ok.map(a=>[a.id,a])),seen=new Set(),out=[];(S.earned||[]).forEach(id=>{if(by.has(id)&&!seen.has(id)){seen.add(id);out.push(by.get(id));}});ok.forEach(a=>{if(!seen.has(a.id))out.push(a);});return out;}
function stkPick(){const L=achievements(),next=achNext(L),got=achEarnedOrder(L),n=got.length?3-next.length:0;return {got:got.length,last:n>0?got.slice(-n):[],next};}
```

- Avance = `prog()[0] / prog()[1]`, acotado a 0–1. Un logro sin `prog` (plan, ess, pay1, fund0, debt1, debtall) va 0 de 1 (SUPUESTO 6).
- Orden: más avance primero; empate → índice en `ACH_GROUPS`; dentro del grupo, el que pide menos; después, el orden de `ACH`.
- «El último ganado» es el último de `S.earned` (el orden en que se ganaron), no el último en el orden de `ACH`. Uno que ya se cumple pero aún no está en `S.earned` va al final.
- Se muestran los ganados primero (del más viejo al más nuevo) y después los que siguen (el más cerca primero). Si quedan menos de dos por ganar, los últimos ganados completan los tres.

### Casos (en `achtest.py`, con assert y reloj fijo 20/9/2026; todos dan `true`)

| caso | estado | resultado (`stkPick`) | pantalla |
|---|---|---|---|
| a · 0 ganados | recién salida de la bienvenida (sin plan, sin lo básico, sin pagos) | `got 0 · last [] · next [plan, ess]` (los tres de «Para arrancar» van 0 de 1; manda el orden de ACH) | dos cajitas vacías + «Tu primer sticker llega con tu primer pago.» · «Tu álbum › 0 de 26» |
| b · 1 ganado | lo mismo + anotó lo básico | `got 1 · last [ess] · next [plan, pay1]` | ess pegado + dos cajitas · «1 de 26» |
| c · empate entre grupos | 1 deuda, 4 h (₡4,000 a ₡1,000 la hora), un pago este mes (racha 1), ahorro de medio mes; `S.earned = plan, ess, fund0, pay1, ontime1` | `got 5 · last [ontime1] · next [ontime2, fund1]`: ontime2 (1 de 2), fund1 (0,5 de 1) y h8 (4 de 8 h) empatan en 0,5; manda ACH_GROUPS (al día, ahorro, horas) y h8 queda fuera. El último ganado es ontime1 por `S.earned`, aunque en ACH fund0 va después | ontime1 pegado + ontime2 + fund1 |
| d · solo sorpresas pendientes | los 23 que no son sorpresa ganados | `got 23 · last [h2076, debt1, debtall] · next []` | tres pegados, sin cajitas ni frase · «23 de 26» |
| e · todo ganado | los 26 | `got 26 · last [s_early, s_double, s_dec] · next []` | tres pegados · «26 de 26» |
| f · el más chico dentro del grupo (extra) | sin pago este mes, ₡400 pagados (0 h), sin ahorro | `got 3 · last [pay1] · next [ontime1, ontime2]` (todo en 0; dentro de «Al día», 1 mes antes que 2) | pay1 pegado + dos cajitas |

## Claves de I18N (ES y EN)

Paridad: **802 / 802** (`invariantes.py`, `ok: true`; base 797).

| clave | cambio | ES | EN |
|---|---|---|---|
| `pays_all` | nueva | Ver los {n} pagos | See all {n} payments |
| `album_door` | nueva | Tu álbum | Your album |
| `stk_have` | nueva | Ya lo tenés | You have it |
| `way_pct` | nueva | {pct} % (espacio que no se parte) | {pct}% |
| `date_dmy` | nueva | {day} de {month} de {year} | {month} {day}, {year} |
| `jar_sub_one` | nueva | Falta 1 h. Cuando se llena, se celebra y empieza el siguiente. | 1 h to go. When it fills up, it celebrates and the next one begins. |
| `stk_empty` | cambiada (no la usaba nadie y decía algo falso; ABANICO §4) | ~~Tu primer sticker llega a las 8 horas en casa.~~ → Tu primer sticker llega con tu primer pago. | ~~Your first sticker arrives at 8 hours home.~~ → Your first sticker arrives with your first payment. |
| `jar_sub` | cambiada | ~~{have} de {need} horas. …~~ → Faltan {left} h. Cuando se llena, se celebra y empieza el siguiente. | ~~{have} of {need} hours. …~~ → {left} h to go. When it fills up, it celebrates and the next one begins. |
| `ach_prog_h` | espacio que no se parte antes de «h» (se lee igual) | {have} de {need} h | {have} of {need} h |
| `prog_lead` | **borrada** (sin uso) | ~~Cada pago que anotás trae horas de vuelta.~~ | ~~Every payment you write down brings hours back.~~ |

`date_dm` («{day} de {month}» / «{month} {day}») ya existía: se usa la misma. Sin uso nuevo de `history`, `milestones`, `eb_way`, `ach_count`: son las de antes.

## Pruebas (Chromium 1194, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

**Línea base** en `19ff832` (copia exportada, `base/`): `invariantes` i1–i8 true, 797/797; `v725test` 100 true / 0 false; `v729test` 87 / 1 false (`tour_never_covers`, de antes); `botonestest` solo lo permitido; **`achtest` se caía** (`#hoursCard .big` no existe desde Hoy A) y **`stktest` fallaba** `drop_ok` (cuatro stickers por la sorpresa del día 1–4; hoy es 1 de octubre). Los dos se arreglaron en `644c26f` antes de tocar la app.

**Final** en `de1c82d` (`final/`):

| prueba | resultado leído |
|---|---|
| `achtest.py` | exit 0, 45 true / 0 false, assert pasa. `layout` [] (390/360/320, pantalla y álbum); `count_text` «8 de 26» y `secret_hidden` 3 (en la hoja); `drop_in_tira` [s_early] = el último ganado, `drop_in_album` [pay1, ontime1, h8], `drop_all_fall_once` true (sin reloj fijo en ese caso: hoy 1/10 cae la sorpresa, y es la última ganada); `en_ok` «Getting started»; `reduced_motion_plain` «1,935 h» sin carretes; los seis `siguen_*_ok`; `album_sheet` {26 filas, «Tu álbum», «9 de 26»}; `way` {«10 %», «₡954,700 pagados de ₡9,750,000 · 10% pagado»}; `pays_card` [«12 de septiembre», «8 de septiembre», «27 de agosto»], «Ver los 18 pagos», 18 en la hoja, vuelve desde el historial; `jar_cuadra` {137 h, «Faltan 36 h.», «137 de 173 h»}; `jar_one_hour` [«Falta 1 h.», «1 h to go.»]; `date_html_escaped` {img false, texto true, «19 de septiembre»}; `tocable_al_abrir` 24 de 24 (abajo 449–479 a 320 × 568 con barra en 488; 679 en 390 × 844 y 430 × 932 con tarrito de 190); errores [] en todos los contextos |
| `stktest.py` | exit 0, 20 true, assert pasa. `repo_img_iff_stk` y `repo_img_iff_stk_tira` true; día/noche `img_where_expected`, `img_288`, `rotation_kept`, `shadow_kept` true; `drop` [svg, img, img] (`drop_tira` [svg], `drop_tira_one` true), `drop_ok` true; errores [] |
| `invariantes.py` | exit 0. i1–i6 e i8 true, `i6_leaks` []; i18n 802 / 802 `ok: true`; deshacer 6 → 5, saldo 9,200,000; confirmación {open: True, still: 3}; recorrido «Tu deuda, en horas de trabajo» → «Hasta que te paguen», `hidden` False; errores [] |
| `v725test.py` | exit 0, 100 true / 0 false. `hours` {floor 132, payHours 132, hoy 132, jar 132, rows 132} (filas leídas en «Ver los 5 pagos»), `hours_match` true; `hist_ok` true (p3 desde la lista); `album_empty_numbered`, `album_earned_buttons`, `album_secret_numbered`, `zoom_ok`, `zoom_code_ids_unique`, `zoom_en` true; `undo_exact`, `undo_exact_cents`, `rev_undo_keeps_stickers`, `rev2_gave_undone` true; errores [] en los 17 contextos |
| `v729test.py` | exit 1: 87 true / **1 false** (`tour_never_covers`), igual que en la base. `tourcover.py` da la misma lista en `19ff832` y ahora: a 320 × 568, paso 3 de Hoy (`#untilCard`, ventana de 13 px) y paso 1 de Tu plata (15 px). Los pasos de Progreso no aparecen (ni con el tarrito chico). `empty_sticker_opens` (cajita vacía de la fila de tres) true; errores [] |
| `botonestest.py` (Progreso a 320) | exit 0. 320/360/390 × día/noche × 4 pestañas, 18 hojas (con `shAlbum`, `shPays`, `shWay`) y Armá tu plan: `fuera` [] y `cortado` [] en todo; Progreso y las tres hojas nuevas no aparecen en la lista; `columnas` solo lo permitido de antes (idioma/tema de Ajustes; «Bola de nieve»/«Avalancha» a 390); errores [] |

**Extras** (no pedidas; tocan Progreso o pagos): ver la sección «Extras en HEAD» al final (se corrieron en `de1c82d`).

Antes de cada commit releí el diff: sin `(?<` (`grep -c` = 0); el único texto de la persona nuevo en pantalla es el nombre de la deuda en `payRow` (con `esc()`) y la fecha (`dateWords` → `esc()` si no es fecha); cada clave nueva o cambiada en ES y EN; nada nuevo bajo 14 px (en las 40 vistas de captura lo único bajo 14 es el texto dentro de los stickers de código —«1 SEMANA», «homecoming», «No. 16», 5,5–11 px—, que es dibujo y ya estaba así en el álbum); números: la puerta del camino y su hoja dan el mismo % (`pct.toFixed(0)`), las horas de las filas suman las del tarrito y las de Hoy (132), y el tarrito dice lo mismo que su sticker.

## Capturas (`capturas/`, device_scale_factor 2, reloj fijo 20/9/2026)

52 archivos. Progreso en cinco estados, a 430 × 932 y 320 × 568, de día y de noche, en dos cortes (`-abrir`, la primera pantalla; `-todo`, la pantalla entera **con el mismo alto de ventana**, así a 320 se ve el tarrito chico como en el teléfono, sin la barra de pestañas): `progreso-tarjeta-cara-*`, `progreso-siempre-*` (el de siempre), `progreso-nueva-0-ganados-*`, `progreso-todo-ganado-*`, `progreso-ingles-*`. Hojas: `hoja-album-*`, `hoja-pagos-*`, `hoja-camino-*`. Medidas en `capturas-out.json`: `scrollWidth` = ancho en las 40 vistas, 0 elementos fuera, puertas ≥ 44 px, errores [].

Las miré: a 320 × 568 de día y de noche se ve el tarrito chico a la derecha, «137 h», la frase y la puerta «Cuánto del camino llevás › 10 %» entera; a 430 × 932 el tarrito sigue grande y la puerta queda en la primera pantalla; la fila de tres no se sale a 320 (las cajitas vacías dicen «No. 17»); «137 of 173 h» ya no deja la «h» sola en inglés (lo vi en la primera tanda y lo arreglé en `de1c82d`); el álbum en hoja se lee igual que antes.

Medición de palabras y pantallas de Progreso (`palabras.py`, sin carretes ni SVG):

| | Tarjeta cara 430 | el de siempre 430 | recién llegada 430 | Tarjeta cara 320 × 568 | el de siempre 320 | recién llegada 320 |
|---|---|---|---|---|---|---|
| antes (`19ff832`) | 343 palabras, 4,15 pantallas | 306, 2,86 | 323, 2,33 | 343, 8,72 | 306, 5,89 | 323, 4,84 |
| ahora | 77, 1,93 | 74, 1,93 | 57, 1,54 | 77, 3,18 | 74, 3,22 | 57, 2,45 |

## Decisiones donde el spec no llegaba (SUPUESTO)

1. **El tarrito en pantallas bajas.** El spec pide algo tocable al abrir a 320 y no dice cómo. Con el tarrito de 190 px, a 320 × 568 lo primero tocable de Progreso quedaba en 687–735 (barra en 488) y ninguna reorganización del texto alcanzaba (el dibujo solo mide ~270 px de alto). En pantallas de 760 px de alto o menos (u 820 a 320 de ancho) el tarrito va a la derecha a 104 px (el mismo dibujo, escalado; no se tocó el arte) con el número y la frase a su lado. ABANICO §4 pone «achicar el tarrito a 320 (arte aprobado)» entre lo que decide Wilmer: **es su decisión**. Si dice que no, se borra una regla de CSS y a 320 vuelve a no haber nada tocable al abrir. Ojo: en Safari (no instalada) casi todos los iPhone tienen menos de 760 px de alto útil (390 × 664 en un 14 con barras), así que ahí también sale chico; instalada en un 14 o un Pro Max sale grande.
2. **Sin la frase de arriba de Progreso** («Cada pago que anotás trae horas de vuelta.», `prog_lead`, borrada): la maqueta B no la tiene, lo mismo lo dicen «horas a casa» y la hoja del camino, y a 320 eran dos renglones que empujaban la puerta debajo de la barra. «¿Cómo funciona esta pantalla?» se queda (el recorrido es del carril 2).
3. **«Deshacer el último pago» se queda a la vista**, arriba de los tres pagos, como antes: la maqueta B no lo tenía, pero el recorrido de Progreso lo señala y ABANICO marcó «Deshacer a un toque más» como defecto de Progreso A. La hoja de todos los pagos no lo repite.
4. **«septiembre», no «setiembre»**: la app usa `month_names` con «septiembre» en todas partes y «setiembre o septiembre» es decisión pendiente de Wilmer (6e5 D). Cambiarlo solo aquí haría dos palabras para lo mismo.
5. **La frase del tarrito** («Faltan 36 h», antes «97 de 133 horas»): con la fila de tres, el logro de horas que sigue sale como «137 de 173 h» a centímetros de «97 de 133 horas», y los dos números de lo mismo no cuadraban a la vista (además «97» bajo «137 h» ya confundía). «Faltan 36 h» cuadra con los tres y es la frase de la maqueta B («Faltan 36 para…»). Es un texto cambiado: Wilmer lo aprueba o se vuelve al de antes (una clave).
6. **Un logro sin `prog` va 0 de 1** (plan, lo básico, primer pago, primer ahorro, deudas saldadas). El spec habla de `prog` y del empate «0 de 1»; no dice qué hacer con los que no tienen `prog`. «Todas mis deudas en cero» (`debtall`) podría medirse por deudas en cero ÷ deudas; no lo hice para no inventar un avance que el álbum no muestra.
7. **«0 ganados», no «0 pagos»**: el spec dice «con 0 pagos no hay último ganado», pero quien armó su plan o anotó lo básico sin pagar ya tiene un sticker. Usé la condición real (0 ganados, como dice la tarea): con un sticker ganado sin pagos, la tarjeta lo muestra y no dice la frase (sería falsa).
8. **El título de la tarjeta sigue siendo «Logros»** (la maqueta decía «Tus stickers · 9 de 26») y el de los pagos «Historial de pagos» (la maqueta decía «Tus pagos»): «Tus pagos» es, desde F3, la fila de Tu plan con los mínimos y cuotas del mes; usarla aquí para los pagos anotados mezcla dos cosas. El conteo vive en la puerta («Tu álbum › 9 de 26»).
9. **Con 3 pagos o menos no sale «Ver los N pagos ›»**: ya están todos a la vista.
10. **Cuando un pago trae varios stickers**, a la vista cae solo el último ganado (la regla dice uno); los otros caen al abrir el álbum, una sola vez.
11. **Bajo cada sticker**: el nombre del logro en 14 px (rótulo) y debajo «Ya lo tenés» o lo que llevás («4 de 6 meses»); a un pendiente sin `prog` no le pongo nada debajo (su pista del álbum está en pasado, «Anotaste lo básico.»). Tocar la cajita abre la hoja de cómo se gana, como antes.
12. **A menos de 360 px**, la cajita vacía de la fila dice solo «No. 12» (la palabra «homecoming» no cabe: 72 px en 66). En el álbum sigue «homecoming No. 12».

## Choca con el spec o queda para Wilmer

1. **«Tu primer sticker llega con tu primer pago» choca con los dos que siguen.** Recién salida de la bienvenida, la regla da «Tu plan armado» y «Tus gastos en orden» (los tres de «Para arrancar» empatan en 0 de 1 y manda el orden de ACH), que se ganan armando el plan o anotando lo básico, no pagando. La tarjeta muestra esas dos cajitas y debajo la frase de que el primero llega con el primer pago (`capturas/progreso-nueva-0-ganados-*`). Lo construí tal cual (texto y regla aprobados). Opciones para Wilmer: (a) con 0 ganados, que los dos que siguen sean el primer pago y el que mande la regla; (b) cambiar la frase («Tu primer sticker llega cuando armés tu plan, anotés lo básico o anotes un pago»); (c) dejarlo.
2. **Achicar el tarrito** (SUPUESTO 1) y **la frase del tarrito** (SUPUESTO 5) son cambios visibles que el spec no escribió.
3. **Los stickers de código** cortan su propio rótulo arriba en algunas formas («ADRUGADOR», «OS DE UNO» en las sorpresas): viene del dibujo de código de v7.15, se ve igual en el álbum; se va cuando lleguen los de Astra.

## Qué quedó sin hacer y por qué

- **`v729test` `tour_never_covers` sigue en false**, igual que en la base y en los dos pasos anteriores; son pasos de Hoy y Tu plata a 320 (del carril 2, F2). Los de Progreso no fallan.
- **Caché de `sw.js`, versión y nota en el spec**: se numeran al unir (spec 6l E).
- **`.puerta` (carril 1) y `.door` (carril 2)**: la unión tiene que dejar una sola; aquí usé `.puerta` y una función `puerta()` con valor a la derecha, que también sirve para «Día de pago › 15» de Ajustes B.
- **El orden del recorrido de Progreso** (tarrito → deshacer o la tarjeta de logros) no cambió; no se probó con personas.

## Commits (rama `proto/carril-1`, encima de `19ff832`)

- `644c26f` Pruebas: achtest lee las horas de Hoy donde viven desde Hoy A y stktest corre con reloj fijo
- `d54ce4e` Progreso B: la regla de «los dos que siguen» (spec 6l A, F4), sin cambiar todavía la pantalla
- `bdf704f` Progreso B, «corto a la vista» (spec 6l A, F4): tarrito, tres stickers, tres pagos y lo demás detrás de una puerta
- `e0705a6` Progreso B: el tarrito dice cuántas horas le faltan («Faltan 36 h»), el mismo número que su sticker
- `28d2af4` Progreso B a 320: algo que se toca al abrir (spec 6l A, F4); el tarrito va a la derecha y más chico en pantallas bajas
- `b8022e5` Pruebas: la fecha de un pago con HTML en Progreso B sale escapada, y seguridadtest llega al pago aunque no esté entre los tres
- `de1c82d` Progreso B: en la fila de tres, «137 de 173 h» no deja la «h» sola en otra línea

## Archivos de trabajo (en esta carpeta)

`capturas.py` (capturas finales), `capturas-out.json`, `palabras.py`, `door.py` y `exp.py` (dónde cae la puerta en cada tamaño), `tourcover.py` (recorrido base contra ahora), `keys.py` (claves nuevas y quitadas), `base/` (pruebas en `19ff832`), `final/` (pruebas en `de1c82d`), `final-otras/` (extras).

## Skills (regla 11)

Revisé la lista. Ninguno aplica a este entregable: es código de la app, pruebas y un informe de trabajo en .md que pidió el workflow (no una página, documento para compartir, gráfico ni deck). `dataviz` no aplica (la barra del camino ya existía y no la cambié); `artifact-design`, `docs` y los de Office no tienen parte que usar; `code-review` y `simplify` los corre la unión (spec 6l E).

## Cómo llegué aquí

- **Supuse** que «Try again» volvía a correr el paso desde cero: la carpeta de salida no existía y la rama no tenía commits de Progreso, así que empecé encima de `19ff832` (Hoy A, segunda pasada). Leí el spec 6l completo, la fila de Progreso B del ABANICO y su §4, el informe de Hoy A y la maqueta con sus capturas, y corrí la base antes de tocar nada (así vi que `achtest` y `stktest` ya fallaban por causas ajenas).
- **Pesé más** lo que el spec escribe literal (la regla, los tres stickers, la frase, «Ver los 18 pagos», la puerta del camino, el sticker que cae a la vista) y el requisito medible de 320. Donde lo literal chocaba con lo que la app hace (la frase con 0 ganados, «0 pagos» contra «0 ganados») lo construí y lo dejé escrito como choque en vez de decidirlo yo.
- **Dudas:** achicar el tarrito es lo más discutible: cumple «algo tocable a 320», pero toca un tamaño aprobado y en Safari sale chico en casi cualquier iPhone. La frase «Faltan 36 h» también es un cambio de texto que nadie pidió, aunque arregla dos números que no cuadraban a la vista.
- **Sesgos:** soy el mismo modelo que escribió las maquetas y los pasos anteriores; tiendo a dar por buena la maqueta. Para compensar, medí en vez de mirar (dónde cae la puerta en ocho tamaños y ocho ejemplos, palabras antes y después), hice que cada verificación nueva dependa del cambio (la mayoría falla en `19ff832`) y miré las capturas: así encontré «homecoming» saliéndose de la cajita a 320, la «h» sola en inglés y la clave `date_dm` que yo había duplicado.

## Extras en HEAD (`de1c82d`, `final-otras/`)

| prueba | resultado leído |
|---|---|
| `seguridadtest.py` | exit 0, assert pasa; `3_fecha_hits` [], `3_fecha_rechazado` true; `errores_de_pagina` []; los `false` del JSON son los rechazos esperados (planes malos que no se conectan) |
| `nametest.py` | exit 0, 32 true / 0 false (igual que la base) |
| `journey.py` | exit 0, 12 true / 0 false (igual) |
| `hoytest.py` | exit 0, 40 true / 0 false (igual) |
| `v727test.py` | exit 0, 79 true / 0 false (igual) |
| `v734test.py` | exit 0, 41 true / 0 false (igual) |
| `margenestest.py` | exit 0, assert pasa; errores [] |
| `wiztest.py` | exit 0; `after.banner` false es lo esperado (con el plan armado el aviso no sale), igual que antes |
| `v710.py` | exit 0; los 9 `*_insurance_shown` false son los esperados (hojas que no son de préstamo), igual que en la base |
| `mathcheck.py` | exit 0; 240 escenarios, 0 diferencias, 239 pagados; 400 nuevos sin diferencias; `split_sum_bad` 0 (no toqué el motor) |

---

## Ronda 1 (arreglos del adversario, HEAD `55abaef`)

Informe del adversario: `adversario.md`. Archivos de esta ronda: `r1/` (scripts, salidas de las pruebas en `r1/final/`, capturas en `r1/capturas/`).

### BLOQUEANTE B1 · El tarrito se achicaba en casi todo iPhone en Safari

- **Lo reproduje** con el script del adversario (`r1/jarsize.py`, copia de `adv-f4b/jarsize.py` que guarda su captura en `r1/`). Ancho del tarrito con «Tarjeta cara», base `19ff832` contra `de1c82d`: 430 × 932 → 190 y 190; 430 × 740 → 190 y **104**; 393 × 659 → 190 y **104**; 390 × 664 → 190 y **104**; 375 × 548 → 190 y **104**; 320 × 568 → 190 y 104. El hallazgo es cierto: mi regla iba mucho más allá de lo que pedía la tarea («a 320, algo tocable al abrir»).
- **Arreglo (opción a del adversario), commit `ce1ccf8`:** en `app/index.html`, CSS de `#jarHero`, la regla pasa de `@media (max-height:760px),(max-width:359px) and (max-height:820px)` a `@media (max-width:359px)`. Lo de adentro no cambia. Se reescribió el comentario: el tarrito chico es solo a 320 y achicarlo sigue siendo decisión de Wilmer (ABANICO §4).
- **Demostración:**
  - `r1/jarsize-despues.txt`: después del arreglo, 430 × 932, 430 × 740, 393 × 659, 390 × 664 y 375 × 548 → **190**; solo 320 × 568 → 104. La base da 190 en todo.
  - Captura `r1/r1-tarrito-430x740-safari-promax.png`: el tarrito de 190 px, como el aprobado.
  - `achtest` `tocable_al_abrir_ok` (con assert) ahora exige la puerta visible y el tarrito chico a 320 × 568, y el tarrito de 190 px en **todos** los demás tamaños. Sumé 393 × 659 y 430 × 740 a los tamaños que mide: ahora son ocho tamaños × cuatro casos. No quité el caso; cambia lo que espera. Con `de1c82d` falla (tarrito 104 a 360 × 640).
- **Lo que esto deja a la vista (para Wilmer):** con el tarrito de 190 px, en Safari (360 × 640, 375 × 667, 390 × 664, 393 × 659, 430 × 740) la puerta «Cuánto del camino llevás» queda debajo de la barra al abrir. Termina en 679 (705 en la persona recién llegada) y la barra está en 560–660. Lo único tocable al abrir es «¿Cómo funciona esta pantalla?». Se ve en el JSON de achtest (`ve: false`, `abajo`, `barra`) y en `r1/capturas/progreso-*-390x664-*-abrir.png`. Así era en `19ff832`. El spec solo pide 320, así que no lo toqué. Si Wilmer quiere algo tocable al abrir también en Safari, la regla de antes ya está probada (commit `28d2af4`) y es su decisión.

### Menores

| # | Hallazgo | Qué hice |
|---|---|---|
| 1 | El aviso dice «Logro nuevo: Primer pago anotado», pero en Progreso cae «Una jornada completa» (h8) | **No lo cambié; queda para Wilmer.** Las dos líneas posibles empeoran otro caso, que medí. (a) Que los ganados de un mismo lote se anoten al revés en `S.earned` en `checkAchievements()`: así el último sería `fresh[0]`, el que nombra el aviso. En el primer pago caería «Primer pago» (el sticker de Astra). Pero al cargar un ejemplo desde Ajustes se ganan todos de un golpe (`loadDemo` no llena `S.earned`), y la fila de tres mostraría «Tu plan armado» como el último ganado de un ejemplo con 18 pagos. Hoy muestra «Una semana de trabajo» (medido: `earned_last` h40, aviso «Logro nuevo: Tu plan armado»). (b) Que el aviso nombre al que cae (`fresh[fresh.length-1]`): el primer pago diría «Logro nuevo: Una jornada completa», y del 1 al 4 del mes, la sorpresa «Madrugador». Una solución sin esos costos necesita guardar cuál es el «titular» de cada lote: es un campo nuevo que viaja en el respaldo, y no es de una línea. |
| 2 | Con 0 ganados, «Tu primer sticker llega con tu primer pago» contradice las cajitas «Tu plan armado» y «Tus gastos en orden» | **Sin cambio.** Es el texto literal del spec y la regla aprobada. Ya estaba anotado como «Choca 1», con tres opciones. El adversario recomienda la (a): que una de las dos cajitas sea «Primer pago anotado». Decide Wilmer. |
| 3 | En inglés, el tarrito y su sticker nombran distinto el mismo logro | **Arreglado, commit `dc8f135`.** `I18N.en.ms_8` pasa de «A full workday» a «A full day» y `ms_40` de «A work week» a «A week of work»: lo mismo que `ach_h8` y `ach_h40`, el nombre del sticker. En español ya coincidían todos. Estas dos claves solo se usan en el tarrito («Your jar toward {name}») y en su aviso de lleno («Full! You earned: {name}.»), que nombra el sticker. Prueba nueva con assert: `achtest` `jar_name_is_sticker_name`, que verifica que ms_N = ach_hN en ES y EN para los 7 logros de horas. Con `de1c82d` da [en:h8, en:h40]; ahora []. Captura `r1/capturas/progreso-ingles-32h-*`: con 32 h dice «Your jar toward A week of work» encima de la cajita «A week of work · 32 of 40 h». SUPUESTO R1-1: gana el nombre del sticker porque es el que se ve en el álbum; Wilmer puede preferir el otro. |
| 4 | «10 %» en la puerta y «10% pagado» en su hoja | **Arreglado, commit `55abaef`.** `I18N.es.way_pct` pasa de «{pct}\u00a0%» a «{pct}%», igual que `prog_paid` y los demás porcentajes con número de la app (`dv_apr_v`, `tot_row`, `plan_aval`, `min_mo_card`, `wi_raise_r`). En inglés ya era así. Es una clave de este paso. Prueba nueva con assert: `achtest` `way_same_text_ok`, que verifica que lo que dice la puerta aparece tal cual en la hoja seguido de « pagado». Con `de1c82d` da false; ahora true («10%» / «₡954,700 pagados de ₡9,750,000 · 10% pagado»). SUPUESTO R1-2: sin espacio, como el resto de la app. La RAE pide «10 %», con espacio, pero cambiar eso es para toda la app y lo decide Wilmer. |
| 5 | Tres nombres para lo mismo: «Logros», «Tu álbum», «sticker» | **Sin cambio; para Wilmer y la prueba con personas.** Es SUPUESTO 8. Elegir uno cambia textos de la tarjeta, la puerta y el recorrido. |
| 6 | «septiembre» y no «setiembre» | **Sin cambio.** Es SUPUESTO 4; la decisión sigue pendiente (6e5 D). |
| 7 | Textos que el spec no escribió: «Faltan 36 h» y `prog_lead` borrada | **Sin cambio; para que Wilmer los apruebe.** Son SUPUESTO 5 y 2. Volver atrás es cambiar una clave por cada uno. |
| 8 | Con 0 ganados, la cuadrícula de tres lleva dos cajitas y queda un hueco | **Sin cambio.** Se podría centrar el par con una línea de CSS (`:has`), pero la frase de debajo va alineada a la izquierda y el par centrado encima se ve peor. Además, si Wilmer elige una opción de Choca 1, este estado cambia. |
| 9 | A menos de 360 px, la cajita vacía pierde «homecoming» | **Sin cambio.** Es SUPUESTO 12: la palabra mide 72 px y la cajita 66. En el álbum sigue completa. |
| 10 | De antes: los stickers de código cortan su rótulo; «Your jar toward A month of work» lleva mayúscula a media frase; el recorrido a 320 ilumina solo la tapa; «¡Se llenó!» tapa la puerta unos segundos a 320 | **Sin cambio: todo viene de antes de este paso.** La mayúscula viene de usar el nombre del logro dentro de la frase. Arreglarlo es cambiar `jar_l` o los nombres en inglés: es un texto y lo decide Wilmer. |

### Claves de I18N en esta ronda

Sin claves agregadas ni quitadas: la paridad sigue en **802 / 802**.

| clave | ES | EN |
|---|---|---|
| `way_pct` | ~~{pct}\u00a0%~~ → {pct}% | sin cambio ({pct}%) |
| `ms_8` | sin cambio (Una jornada completa) | ~~A full workday~~ → A full day |
| `ms_40` | sin cambio (Una semana de trabajo) | ~~A work week~~ → A week of work |

### Pruebas (HEAD `55abaef`, Chromium 1194; salidas en `r1/final/`), leídas valor por valor

| prueba | resultado leído |
|---|---|
| `achtest.py` | Sale con 0 y el assert pasa; los 18 `*_ok` dan true. Hay 21 false en el JSON y todos son los esperados: `date_html_escaped.img` (no se inyectó nada) y `tocable_al_abrir.*.ve` en los 20 casos de 360–430 × 640–740 (la puerta queda abajo con el tarrito de 190). `tocable_al_abrir` a 320 × 568: `ve` true, tarrito 104, abajo 453–479 y barra 488. En los otros siete tamaños, tarrito 190. `layout` []. Errores [] en rm/390/360/320/siguen. `count_text` «8 de 26», `secret_hidden` 3, `drop_in_tira` [s_early] (hoy es 1 de octubre: el pago gana la sorpresa y queda última), `drop_in_album` [pay1, ontime1, h8], `toast_after_pay` «Logro nuevo: Primer pago anotado». `album_sheet` {26, «Tu álbum», «9 de 26»}. `way` {«10%», «… · 10% pagado»}. `pays_card` [«12 de septiembre», «8 de septiembre», «27 de agosto»], «Ver los 18 pagos›», 18 en la hoja. `jar_cuadra` {137 h, «Faltan 36 h.», «137 de 173 h»}. `jar_name_is_sticker_name` []. `reduced_motion_plain` «1,935 h» |
| `stktest.py` | Sale con 0 y el assert pasa: 20 true, 0 false. `drop_tira` [svg], `drop` [svg, img, img]. Errores [] en repo/light/dark/drop |
| `invariantes.py` | Sale con 0. i1–i6 e i8 true; `i6_leaks` []; i18n 802 = 802, `ok` true. Deshacer 6 → 5, saldo 9,200,000. Confirmación {open True, still 3}. Recorrido «Tu deuda, en horas de trabajo» → «Hasta que te paguen», `hidden` False. Errores [] |
| `v725test.py` | Sale con 0: 100 true, 0 false. `hours` {floor 132, payHours 132, hoy 132, jar 132, rows 132}; `hours_match`, `hist_ok`, `album_empty_numbered` y `zoom_ok` true. Sin errores |
| `v729test.py` | Sale con 1: 87 true, **1 false (`tour_never_covers`)**, igual que en la base. `r1/tourcover.txt` da la misma lista en `19ff832` y en `55abaef`: a 320, el paso 3 de Hoy (`#untilCard`, 13 px) y el paso 1 de Tu plata (`#moneyCard .big`, 15 px). Ningún paso de Progreso falla. `empty_sticker_opens` true. Sin errores |
| `botonestest.py` (Progreso a 320) | Sale con 0. `fuera` [] y `cortado` [] en todo. En `columnas` solo sale lo de antes: idioma y tema de Ajustes a 320/360/390, y «Bola de nieve»/«Avalancha» en Deudas a 390. Progreso y sus tres hojas no aparecen. Errores [] |
| extra: `seguridadtest.py` | Sale con 0 y el assert pasa. Las listas `*_hits` dan []; `errores_de_pagina` []. Los false (`1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring`, `moneda_html`) son los rechazos esperados |

Antes de cada commit releí el diff: `(?<` = 0. No hay texto de la persona nuevo. Cada clave cambiada va en ES y EN, y la paridad no cambió. No hay letra nueva bajo 14 px: en las 24 vistas de captura, lo único bajo 14 es el texto SVG de los stickers de código, como antes.

### Capturas de esta ronda (`r1/capturas/`, device_scale_factor 2, reloj fijo 20/9/2026)

- Progreso con «Tarjeta cara», el de siempre y en inglés, a 430 × 932, 320 × 568 y 390 × 664 (iPhone 14 en Safari), de día y de noche, en dos cortes (`-abrir` y `-todo`). Medidas en `r1/capturas-out.json`: `scrollWidth` igual al ancho, 0 elementos fuera, puertas de 44 px (48 a 320, en dos renglones) y errores [].
- La hoja del camino: `hoja-camino-*`.
- El tarrito en inglés con 32 h: `progreso-ingles-32h-*`, de `r1/en40.py`.

Las miré. A 390 × 664 el tarrito es el de 190 px y la puerta del camino queda bajo la barra. A 320 × 568 sigue el tarrito chico con la puerta «Cuánto del camino llevás › 10%» entera. La hoja del camino dice «10% pagado», igual que la puerta. En inglés, el tarrito y la cajita dicen los dos «A week of work».

### Commits de esta ronda

- `ce1ccf8` Progreso B: el tarrito se achica solo a 320, no en toda pantalla baja (ronda 1 del adversario, B1)
- `dc8f135` Progreso B en inglés: el tarrito nombra su logro igual que el sticker («A week of work», «A full day») (ronda 1 del adversario, menor 3)
- `55abaef` Progreso B: la puerta del camino escribe el porcentaje como su hoja («10%», no «10 %») (ronda 1 del adversario, menor 4)

### Qué quedó sin hacer y por qué

- Los menores 1, 2, 5, 6, 7, 8 y 9 esperan una decisión de Wilmer (ver la tabla), y el 10 viene de antes de este paso.
- Algo tocable al abrir en Safari fuera de 320 tampoco está, porque el spec solo lo pide a 320 y achicar el tarrito lo decide Wilmer.
- `tour_never_covers` de v729test es de antes y del carril 2 (Hoy y Tu plata a 320).

### Skills (regla 11)

Revisé la lista y ninguno aplica. Esta ronda es CSS, dos textos, pruebas y un informe .md que pidió el flujo. `dataviz` no aplica porque no hay gráfico nuevo. `artifact-design`, `docs` y los de Office no aplican porque no hay página ni documento para compartir. `code-review` y `simplify` los corre la unión (spec 6l E).

### Cómo llegué aquí (ronda 1)

- **Supuse** que la opción (a) del adversario es la única que puedo hacer sin Wilmer: la (b) necesita su aprobación por escrito.
- **Pesé más** reproducir primero el hallazgo y que el arreglo se pudiera comprobar antes y después: con el script del adversario y con una verificación de achtest que falla en `de1c82d`.
- **De los menores** solo arreglé los que son de una línea y sin costo para otro caso (3 y 4). El 1 parecía de una línea, pero al medirlo cada arreglo empeoraba otro caso, así que lo dejé descrito con números en vez de elegir yo.
- **Dudas:**
  - Con el tarrito de 190 px, en Safari no queda nada de Progreso tocable al abrir, salvo «¿Cómo funciona esta pantalla?». Es lo que el spec pide, pero puede no ser lo que Wilmer quiere al probar.
  - Cambiar dos nombres en inglés también es tocar texto. Lo hice porque es una traducción que se contradecía a sí misma, no un texto nuevo.
- **Sesgos:** soy el mismo modelo que hizo el paso y la maqueta. Por eso medí contra la base en lugar de confiar en mi informe anterior, y por eso acepté el bloqueante en vez de defender la regla.

---

## Ronda 2 (arreglos del adversario, verificación 2; HEAD `c64aaac`)

Informe del adversario: `adversario-2.md`. Lo de esta ronda está en `r2/`: scripts, salidas de las pruebas en `r2/final/` y capturas en `r2/capturas/`. Para medir lo de antes usé `r2/old/`, una copia de `55abaef` sacada con `git archive`.

### BLOQUEANTE N1 · «Tu álbum ›» y «Ver los 18 pagos ›» abrían su hoja a media altura

**Lo reproduje** con `r2/scroll2.py`, que es una copia del `scroll2.py` del adversario apuntando a mi worktree. El recorrido es el de Wilmer:
1. Ajustes.
2. Bajar con la rueda hasta «Datos de ejemplo».
3. «Tarjeta cara».
4. Progreso.
5. «Tu álbum ›».
6. Atrás.
7. «Ver los 18 pagos ›».

En `55abaef` (`r2/scroll2-antes.out`):

| | 320 × 568 | 390 × 664 |
|---|---|---|
| Álbum al abrir: `scrollTop` | 1200 | 1070 |
| Título del álbum | top −1111, no se ve | top −972, no se ve |
| Pagos al abrir: `scrollTop` | 1097 | 882 |
| Primera fila de pagos | top −976, no se ve | top −751, no se ve |

El hallazgo es cierto y es lo que el adversario midió.

**Arreglo (commit `887d590`).** Hice la versión «mejor» del adversario. Va en `app/index.html`, en `openSheet()` y `closeSheet()`, con ediciones exactas: cada texto reemplazado aparecía una sola vez.

`openSheet()` decide dónde abre la hoja:
- **Una hoja distinta abre arriba** (`#sheet.scrollTop=0`). Eso pasa en tres casos:
  - la hoja estaba cerrada;
  - la hoja de abajo se apila;
  - llega una hoja con `k` sobre una sin `k`.
- **La misma hoja que se vuelve a dibujar no se mueve.** Es la misma hoja cuando tiene el mismo `k`, o cuando no tiene `k` y lleva el mismo título (`h3`). Pasa, por ejemplo:
  - con `shYearlyView` después de «Ya lo pagué»;
  - con `shFundLog` después de deshacer;
  - con `shSettings` después de apagar el respaldo.
- **Antes de apilar** la hoja de abajo, guarda dónde estaba (`SHCUR.y`).

`closeSheet()`: al volver a una hoja de la pila, la deja en `r.y`, donde estaba.

Con esto también queda arreglado **M-N3**:
- de la cajita de cerca, atrás devuelve el álbum a donde estaba;
- del historial de una deuda, atrás devuelve «Ver los N pagos» a donde estaba.

**Lo demostré de cinco formas:**
- **`r2/scroll2-despues.out`.** A 320 y a 390, el álbum abre con `scrollTop` 0 y el título se ve (top 89 y 98). Los pagos abren en 0 y la primera fila se ve: «Tarjeta principal · 12 de septiembre», top 121 y 131. Errores [].
- **`r2/scroll3-antes.out` → `r2/scroll3-despues.out` (M-N3).** El álbum, al volver de la cajita, pasa de 1500 → 0 a 1500 → **1500**. La lista, al volver del historial, pasa de 600 → 414 a 600 → **600**.
- **`r2/scroll4.out`.** Las hojas de antes también abren arriba después de dejar Ajustes abajo:

  | Hoja | `55abaef` | Ahora |
  |---|---|---|
  | `shTotal` | 288 | 0 |
  | `shMonth` | 62 | 0 |
  | `shUntil` | 64 | 0 |
  | Ajustes otra vez | 86 | 0 |

- **achtest, con assert: cuatro claves nuevas**, medidas a 320 × 568 y a 390 × 664. El recorrido es el de una persona: la rueda para bajar y un toque en las puertas.
  - `hoja_arriba_album_ok`: Ajustes abajo (2334 y 2016), cerrar, tocar «Tu álbum ›». El `h3` tiene que verse con `scrollTop` 0.
  - `hoja_arriba_pagos_ok`: el álbum abajo (2823 y 2263), cerrar, tocar «Ver los 18 pagos ›». La primera fila tiene que verse con `scrollTop` 0.
  - `hoja_vuelve_ok`: la cajita de cerca y atrás deja el álbum en 2000; el historial y atrás deja la lista en 600.
  - `hoja_redibujada_ok`: Ajustes y el álbum dibujados otra vez quedan donde estaban. Verifica que no se rompió lo que ya funcionaba.

  Corrí el achtest nuevo sobre `r2/old` (`55abaef`) y falla en `hoja_arriba_album_ok`, `hoja_arriba_pagos_ok` y `hoja_vuelve_ok`. En esa versión los pagos abren en 1097 y 882 y la lista vuelve a 644 y 348 (`r2/achtest-viejo.log`). Con `c64aaac`, las cuatro dan true (`r2/final/achtest.out`).
- **Capturas** en `r2/capturas/`, con el mismo recorrido por Ajustes:
  - `r2-album-tras-ajustes-{cards,base}-{430,320}-{dia,noche}.png`
  - `r2-pagos-tras-album-{cards,base}-{430,320}-{dia,noche}.png`

  Las miré: en las 16, la hoja abre con su título arriba. El álbum muestra «Tu álbum · 9 de 26» y la lista empieza en el pago más nuevo: «12 de septiembre» en «Tarjeta cara» y «15 de septiembre» en el de siempre. En `r2/capturas.out`, las 8 combinaciones dan `y` 0 y `ve` true, con errores [].

### Menores

| # | Hallazgo | Qué hice |
|---|---|---|
| M-N1 | A 320 y 340, «Madrugad / or» en la fila de tres | **Arreglado, commit `c64aaac`.** Puse un guion suave en `I18N.es.ach_s_early`: «Madru­gador». Donde la palabra cabe no se ve nada: el álbum, la cajita de cerca, el aviso y las etiquetas de voz. Donde no cabe, se parte «Madru- / gador». **SUPUESTO R2-2:** no usé `hyphens:auto`, lo que proponía el adversario, por dos razones. El Chromium de las pruebas no trae diccionarios de guiones: lo probé en `r2/hy.html` y no parte nada, así que no se podía verificar. Y en Safari también partiría a media palabra los otros nombres de la fila, cosa que no puedo ver desde aquí. El código ya controla los cortes con caracteres especiales en I18N (los ` ` de `ach_prog_h` y `until_left`). Agregué una prueba con assert, `tira_cortes_ok`: pone cada uno de los 26 nombres, en ES y en EN, en la primera cajita de la fila a 320, 340 y 360, y busca letra por letra dónde cambia de renglón. Solo vale después de un espacio, un guion o un guion suave. Con `55abaef` da `es:s_early:Madrugad\|or` a 320 y `Madrugado\|r` a 340; ahora da [] (`r2/cortes.py`). Capturas: `r2/capturas/r2-tira-madrugador-{320,430}-{dia,noche}.png` y `r2/r2-tira-{antes,despues}-{320,340,360}-noche.png`. A 430 dice «Madrugador» entero. Ojo: el rótulo del sticker de código, «MADRUGADOR», se sale de su borde. Eso viene de antes (menor 10 de la ronda 1) y no lo toqué |
| M-N2 | achtest dejó de exigir la puerta visible a 390 × 844 y 430 × 932 | **Arreglado, commit `34c6233`.** `tocable_al_abrir_ok` suma `all(v['ve'] …)` para esos dos tamaños, en los cuatro casos. En la corrida final dan los ocho true. No se quitó nada |
| M-N3 | Al volver de una hoja, la de antes perdía su lugar | **Arreglado con N1** (`887d590`), con assert (`hoja_vuelve_ok`) |
| M-N4 | A 320, en la celebración del tarrito, la tapa cruza la frase unos 0,3 s | **Sin cambio.** No es de una línea: habría que cambiar el recorrido de la tapa o el orden de capas en la animación, y eso es un cambio visual de la celebración. Lo anoto para Wilmer. Captura del adversario: `adv2-jarburst-320-noche-2250ms.png` |
| M-N5 | El spec escribe «› 16 %» y la app «16%» | **Sin cambio.** Es coherente con el resto de la app (SUPUESTO R1-2). Si Wilmer quiere el espacio, se cambia en toda la app de una vez |
| — | Lo que sigue esperando a Wilmer | **Sin cambio:** el aviso nombra «Primer pago anotado» y cae otro sticker; con 0 ganados, la frase choca con las cajitas; «Logros», «Tu álbum» y «sticker» nombran lo mismo; «septiembre» o «setiembre»; los textos nuevos del tarrito; el hueco con 0 ganados; «homecoming» a menos de 360 px. De antes del paso: `tour_never_covers` de v729test (Hoy y Tu plata a 320), y «¡Se llenó!» tapa la puerta a 320 mientras dura |

**SUPUESTO R2-1 (qué es «la misma hoja»).** Una hoja con `k` es la misma si trae el mismo `k`. Una sin `k` es la misma si trae el mismo título (`h3`). Si cambia el título, la hoja es otra y abre arriba: Ajustes → la clave de rescate, o la hoja de una deuda → «Ya pagué».

Revisé quién vuelve a dibujar su propia hoja sin `k`: `shSettings`, después de apagar el respaldo, y `shFundLog`, después de deshacer. Las dos conservan el título. `shHist` ya se ponía en 0 sola y después baja al pago marcado; eso no cambió.

Si algún día una hoja cambia su título al volver a dibujarse, va a subir arriba. No encontré ninguna que lo haga.

### Claves de I18N en esta ronda

No agregué ni quité ninguna clave: la paridad sigue en **802 / 802** (invariantes `i18n.ok` true).

| Clave | ES | EN |
|---|---|---|
| `ach_s_early` | ~~Madrugador~~ → Madru­gador (se ve igual; solo cambia dónde se puede partir) | Sin cambio (Early bird) |

### Pruebas (HEAD `c64aaac`, Chromium 1194; salidas en `r2/final/`), leídas valor por valor

| Prueba | Resultado leído |
|---|---|
| `achtest.py` | Sale con 0 y el assert pasa. Las 22 claves `*_ok` booleanas dan true, incluidas las nuevas `hoja_arriba_album_ok`, `hoja_arriba_pagos_ok`, `hoja_vuelve_ok`, `hoja_redibujada_ok` y `tira_cortes_ok`. `en_ok` es texto, no booleano, como antes. Los false son los 21 de siempre: `date_html_escaped.img`, y `tocable_al_abrir.*.ve` en 360–430 × 640–740. A 390 × 844 y 430 × 932, `ve` da true en los 8 casos. Comparé valor por valor con la ronda 1 (`r1/final/achtest.out`): todo lo de antes es igual y solo hay claves nuevas (`hojas_al_abrir`, `hoja_*`, `tira_*`). `layout` []. Errores [] en rm, 390, 360, 320 y siguen |
| `v725test.py` | Sale con 0: 100 true, 0 false. Comparé con la ronda 1 y no hay ninguna diferencia |
| `v729test.py` | Sale con 1: 87 true y 1 false, `tour_never_covers`, igual que en la ronda 1 y en la base. Comparé con la ronda 1 y no hay ninguna diferencia |
| `stktest.py` | Sale con 0: 20 true, 0 false. Comparé con la ronda 1 y no hay ninguna diferencia |
| `invariantes.py` | Sale con 0. La salida es idéntica a la de la ronda 1 (`diff` vacío): i1–i6 e i8 true, `i6_leaks` [], i18n 802 = 802, deshacer 6 → 5 con saldo 9,200,000, confirmación {open True, still 3}, recorrido sin `hidden`, errores [] |
| `botonestest.py` (Progreso a 320) | Sale con 0. La salida es idéntica a la de la ronda 1 (`diff` vacío): `fuera` y `cortado` vacíos en todo; en `columnas` solo lo de antes (idioma y tema en Ajustes; Deudas a 390); errores [] |
| Extra (cambié `openSheet`): `v727test.py` | Sale con 0: 85 true. Los false son los `zero_debt_rows` de siempre, que son datos. Errores [] |
| Extra: `hoytest.py` | Sale con 0: 40 true, 0 false |
| Extra: `journey.py` | Sale con 0: 14 true, 0 false. `toggle_failures` [], errores [] |
| Extra: `seguridadtest.py` | Sale con 0. Igual a la ronda 1, salvo el código al azar. Los `*_hits` dan []. Los false son los rechazos que se esperan |
| Extra: `campostest.py` | Sale con 0: 42 true. Comparé valor por valor con `55abaef` y no hay ninguna diferencia. Los false son rechazos que se esperan |
| Extra: `synctest.py` | Sale con 0: 39 true, 0 false |
| Extra: `margenestest.py` | Sale con 0. 184 casos: `fuera`, `anchos` y `dos` vacíos. Todas las hojas tienen el mismo margen (22) y todos los campos miden 48 de alto. Errores [] |

Antes de cada commit releí el diff:
- `(?<` aparece 0 veces.
- No hay texto nuevo de la persona.
- No hay CSS nuevo.
- No toqué el motor.

### Commits de esta ronda

- `887d590` Hojas: una hoja nueva abre arriba y al volver a la de antes queda donde estaba (ronda 2 del adversario, N1 y M-N3)
- `34c6233` Pruebas: achtest vuelve a exigir la puerta del camino a la vista al abrir en 390 × 844 y 430 × 932 (ronda 2 del adversario, M-N2)
- `c64aaac` Progreso B: «Madrugador» se parte «Madru-gador» en la fila de tres a 320 y 340, no «Madrugad / or» (ronda 2 del adversario, M-N1)

### Qué quedó sin hacer y por qué

- **M-N4 (la tapa cruza la frase durante la celebración, a 320):** no es de una línea y cambia la animación. Decide Wilmer.
- **M-N5 y la lista que espera a Wilmer:** ver la tabla de arriba.
- **Lo que no pude ver desde aquí:**
  - No probé en Safari de iPhone. Que el `scrollTop` sobreviva al cambio de contenido es el comportamiento estándar, y ahora el código lo fija explícitamente, así que espero lo mismo allá.
  - No pude ver cómo parte Safari el guion suave, pero el guion suave es estándar desde hace años en WebKit.

### Skills (regla 11)

Revisé la lista y ninguno aplica:
- Esta ronda es JS de las hojas, un texto, pruebas y el informe .md que pidió el flujo.
- `dataviz` no aplica: no hay gráfico.
- `artifact-design`, `docs` y los de Office no aplican: no hay página ni documento para compartir.
- `code-review` y `simplify` los corre la unión (spec 6l E).

### Cómo llegué aquí (ronda 2)

- **Supuse** que «Try again» pedía hacer otra vez la ronda de arreglo entera. Por eso reproduje N1 desde cero en mi worktree, en lugar de fiarme de las salidas del adversario.
- **Pesé más tres cosas:**
  - Que el arreglo de N1 no rompiera lo que ya funcionaba. Una hoja que se vuelve a dibujar después de «Ya lo pagué» o de deshacer no tiene que saltar arriba. Por eso no hice el arreglo mínimo, que pone toda hoja en 0, e hice el «mejor» con la regla de «la misma hoja».
  - Que cada prueba nueva falle con la versión anterior. La primera versión de mi prueba no fallaba en los pagos, porque la cajita de cerca se metía en medio. La reordené hasta que falló en `55abaef`.
  - Correr más pruebas que las pedidas, porque toqué `openSheet`, que usan todas las hojas.
- **Dudas:**
  - La regla del título (SUPUESTO R2-1) es una heurística. Si una hoja sin `k` cambia su título al volver a dibujarse, va a subir arriba.
  - El guion suave es un carácter invisible dentro de un texto. Si un día alguien busca «Madrugador» en el texto de la pantalla, no lo va a encontrar tal cual.
- **Sesgos:**
  - Soy el mismo modelo que hizo el paso y las dos rondas.
  - Tiendo a preferir lo que puedo medir. Por eso elegí el guion suave sobre `hyphens:auto`: puede que en Safari `hyphens:auto` se viera bien, pero aquí no lo podía comprobar.
