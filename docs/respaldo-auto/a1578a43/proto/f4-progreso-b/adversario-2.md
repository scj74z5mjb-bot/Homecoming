# Adversario, verificación 2 · F4 · Progreso B («corto a la vista») con «los dos que siguen»

- **Worktree:** `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`.
- **Commits:** HEAD `55abaef`, que son los 7 commits del paso más los 3 de la ronda 1 (`ce1ccf8`, `dc8f135`, `55abaef`), encima de `19ff832`.
- **No toqué el worktree:** ni commits ni archivos. Corrí todo sobre copias exportadas con `git archive`:
  - `scratchpad/adv2-f4b/head` (`55abaef`)
  - `scratchpad/adv2-f4b/base` (`19ff832`)
  - `scratchpad/adv2-f4b/r0` (`de1c82d`)
- **Dónde está lo mío:** los scripts y las salidas, en `scratchpad/adv2-f4b/`; las capturas, en esta carpeta como `adv2-*.png`.

## Veredicto

Lo que marqué en la verificación 1 quedó bien arreglado:
- **B1 (el tarrito chico):** ahora sale solo a menos de 360 px de ancho.
- **Menor 3 (inglés):** el tarrito y el sticker se llaman igual.
- **Menor 4 («10 %» contra «10%»):** se escribe igual en la puerta y en la hoja.

Las pruebas pasan igual que antes y no se debilitó ninguna, salvo un detalle menor en achtest (M-N2).

**Hay un hallazgo BLOQUEA nuevo (N1): las hojas largas que trae este paso se abren a media altura.**
- **Qué pasa:** «Tu álbum ›» y «Ver los 18 pagos ›» abren sus hojas donde quedó la hoja anterior.
- **Cuándo pasa:** basta con pasar antes por Ajustes, que es justo como Wilmer carga los ejemplos.
- **Qué se ve:** el álbum sin su título ni el «9 de 26», y la lista de pagos sin los más nuevos.
- **De dónde viene:** de `openSheet()`, que nunca vuelve la hoja arriba. Ese defecto ya existía, pero en la base solo corría las hojas entre 60 y 290 px. Con estas dos hojas largas, se corren una pantalla entera o más.
- **Cómo se arregla:** con una línea en `openSheet()`.
- **No lo vi en la verificación 1.**

---

## 1. Lo que marqué en la verificación 1, ¿quedó arreglado?

| # | Hallazgo de la verificación 1 | Estado | Evidencia |
|---|---|---|---|
| **B1** | El tarrito se achicaba en casi todo iPhone en Safari | **Arreglado.** `@media (max-width:359px)`; el resto queda igual a la base | `probe2.py` → `jarW_head`, en px: 430×932, 430×740, 414×736, 393×659, 390×664, 375×667, 375×548, 360×640 y 360×780 dan **190**. 359×740, 340×600, 320×568, 320×480 y 320×700 dan **104**. En la base, 190 en todo. Capturas `adv2-tarrito-430x740-safari.png` y `adv2-tarrito-390x664-safari.png` (el tarrito grande). achtest `tocable_al_abrir`: a 320×568, `ve` true y tarrito 104 en los 4 casos |
| M1 | El aviso dice «Primer pago anotado» y cae otro sticker | Sin cambio; queda para Wilmer. El constructor explica con números por qué cada arreglo de una línea empeora otro caso. Lo acepto | achtest hoy: `toast_after_pay` «Logro nuevo: Primer pago anotado», `drop_in_tira` [s_early] |
| M2 | Con 0 ganados, la frase choca con las cajitas | Sin cambio (Wilmer) | `probe2` → `nueva_es`: cajitas plan y ess, frase «Tu primer sticker llega con tu primer pago.» |
| M3 | En inglés, el tarrito y su sticker se llaman distinto | **Arreglado** (`dc8f135`) | achtest `jar_name_is_sticker_name` []. `nueva_en`: «Your jar toward A full day»; `cards_en`: la cajita dice «A week of work» |
| M4 | «10 %» en la puerta y «10%» en la hoja | **Arreglado** (`55abaef`). Ojo: el spec escribe «› 16 %», con espacio; la app escribe «%» sin espacio en todos lados. Ver M-N5 | achtest `way` {«10%», «… · 10% pagado»}, `way_same_text_ok` true. En los 6 ejemplos, ES y EN, la puerta y la hoja dan el mismo % |
| M5–M9 | Nombres, «septiembre», textos nuevos, hueco, «homecoming» | Sin cambio; son decisiones de Wilmer o cosméticos. Siguen igual | `probe2`, capturas |
| M10 | Detalles de antes del paso | Siguen igual. El aviso «¡Se llenó!» sigue tapando la puerta a 320 mientras dura la celebración | `adv2-jarburst-320-noche-3500ms.png` |

Commits de la ronda 1, revisados uno por uno con `git diff de1c82d..55abaef`. Cada uno trae solo lo que su mensaje dice:
- `ce1ccf8`: la regla de CSS y el comentario.
- `dc8f135`: `ms_8` y `ms_40` en inglés, más una prueba.
- `55abaef`: `way_pct` en español, más una prueba.

Los tres terminan con `Co-Authored-By: Claude Fable 5.1` y `Claude-Session`, y ninguno lleva otros identificadores de modelo.

## 2. Spec 6l (F4 · Progreso B), punto por punto, en HEAD `55abaef`

| Pide el spec o la tarea | Estado |
|---|---|
| Tarrito | Está. Mide 190 px como el aprobado, salvo a menos de 360 px |
| Tres stickers: el último ganado y los dos que siguen | Está (`stkPick`). En los 6 ejemplos: `cards` [h40, h173, ontime6]; `base` [h40, fund3, ontime2]; `small` y `house` [s_early, h173, ontime6]; `tight` [s_early, ontime6, h173]; `split` [h40, h173, ontime6] |
| La regla: no ganados, por `prog`, sin sorpresas; si empatan, `ACH_GROUPS` y después el más chico | Está. Achtest pasa los 6 casos con assert (`siguen_a…f_ok`). Releí `achAvance` y `achNext`: no cambiaron en la ronda 1 |
| Con 0 ganados, los dos que siguen y la frase | Está, con el choque de M2 |
| Con todo ganado, los tres últimos | Está (`siguen_e_todo`), y también cuando solo quedan sorpresas (`siguen_d`) |
| Los tres últimos pagos con la fecha en palabras | Está. Dice «12 de septiembre» y no «setiembre» (M6). En inglés, «September 12» |
| «Ver los 18 pagos ›» abre la lista completa | Abre la lista, **pero a media altura si antes hubo otra hoja (N1)** |
| «Cuánto del camino llevás › 16 %» | Está, con «10%» sin espacio (M-N5) |
| El sticker que cae se ve en la tarjeta de los tres | Está (achtest `drop_in_tira_ok`; stktest `drop_tira` [svg]) |
| El álbum detrás de «Tu álbum › 9 de 26» | Está, **pero se abre a media altura (N1)** |
| A 320 hay algo tocable al abrir | Está: a 320×568 se ve la puerta del camino (achtest y `adv2-cards-320-*-abrir.png`) |
| Puerta única: 17 px, azul, flecha, 44 px | Está (verificación 1); la ronda 1 no lo tocó |
| La función y los casos en achtest | Están, con assert |

## 3. Pruebas que corrí

Corrí todo con Chromium 1194, sobre la copia de `55abaef`, y leí cada valor.

| Prueba | Resultado leído |
|---|---|
| `achtest.py` | Sale con 0 y el assert pasa. Las 17 claves `*_ok` booleanas dan true. Hay 21 false y todos se esperan: `date_html_escaped.img` (no se inyectó nada) y `tocable_al_abrir.*.ve` en los 20 tamaños de 360–430 × 640–740, donde la puerta queda bajo la barra con el tarrito de 190 px, como en la base. `layout` []. Errores [] en rm, 390, 360, 320 y siguen. `siguen_a` {got 0, next [plan, ess]}; `siguen_c` [ontime1 \| ontime2, fund1]; `siguen_e` [s_early, s_double, s_dec]. `album_sheet` {26, «Tu álbum», «9 de 26»}. `pays_card` [«12 de septiembre», «8 de septiembre», «27 de agosto»] con «Ver los 18 pagos›» y 18 filas en la hoja. `jar_cuadra` {137 h, «Faltan 36 h.», «137 de 173 h»}. `reduced_motion_plain` «1,935 h» |
| `stktest.py` | Sale con 0 y el assert pasa. `repo_img_iff_stk` y `repo_img_iff_stk_tira` true. De día y de noche, `img_where_expected`, `img_288`, `rotation_kept` y `shadow_kept` true. `drop_tira` [svg], `drop` [svg, img, img], `drop_tira_one` y `drop_ok` true. Errores [] |
| `invariantes.py` | Sale con 0. i1–i6 e i8 true; `i6_leaks` []. i18n **802 = 802**, `ok` true. Deshacer 6 → 5 con saldo 9,200,000. Confirmación {open True, still 3}. Recorrido sin `hidden`. Errores [] |
| `v725test.py` | Sale con 0: 100 true, 0 false. `hours` {floor 132, payHours 132, hoy 132, jar 132, rows 132}. `hours_match`, `hist_ok`, `zoom_ok` y `album_empty_numbered` true. Todas las listas de errores vacías |
| `v729test.py` | Sale con 1: 87 true, **1 false (`tour_never_covers`)**. Con `tour2.py`, la lista de fallas es **idéntica** en `19ff832` y en `55abaef`: a 320, el paso 3 de Hoy (`#untilCard`, 13 px) y el paso 1 de Tu plata (15 px). Ningún paso de Progreso falla. **No lo causa este paso** |
| `botonestest.py` (Progreso a 320) | Sale con 0. `fuera` [] y `cortado` [] en las 4 pestañas y las 18 hojas (`shAlbum`, `shPays` y `shWay` incluidas), a 320/360/390, de día y de noche. En `columnas` solo sale lo de antes: idioma y tema en Ajustes, y «Bola de nieve»/«Avalancha» en Deudas a 390, que es del carril 2. Errores [] |
| Extra: `seguridadtest.py` | Sale con 0 y el assert pasa. Todas las listas `*_hits` dan []. Los false son los rechazos que se esperan |
| Extra: `v727test.py` | Sale con 0. Los false de `zero_debt_rows` son datos, y salen igual que en la verificación 1 (diff vacío) |
| Extra: `hoytest.py` | Sale con 0: 40 true, 0 false |

Lo estático:
- `(?<` aparece 0 veces.
- En lo que agrega el paso (`19ff832..55abaef`) no hay `font-size` nuevo bajo 14. El texto bajo 14 px que encontré es solo el SVG de los stickers de código; el HTML de Progreso y de sus 3 hojas, en los 6 ejemplos, ES y EN, 320 px de noche, no tiene nada bajo 14.
- No aparece ninguna de las palabras que el spec quita.
- El motor no se tocó: `simulate`, `rank`, `mins`, `principalOf`, `payHours`, `jarState` y `hoursFloor` siguen igual.
- No hay texto del usuario sin `esc()`.

## 4. Intenté romperlo, ronda 2

Los scripts están en `scratchpad/adv2-f4b/`: `probe2.py`, `words2.py`, `scroll*.py`, `burst.py` y `caps2.py`.

- **Los 6 ejemplos cargados desde Ajustes**, a 320×568 de noche, ES y EN (`probe2.py` → B):
  - Sin errores, sin desborde (`docW` 320) y nada fuera de pantalla.
  - En los 12 casos, lo primero tocable es «¿Cómo funciona…?» y «Cuánto del camino llevás».
  - **Los números cuadran:**
    - En los 6 ejemplos, lo que debés en Deudas (`totalDebt`) es igual a lo inicial menos lo pagado, y eso es lo que dice la hoja del camino. Por ejemplo, en `house`: 52,200,000 − 2,332,110 = 49,867,890.
    - La suma de horas de «Ver los N pagos» es igual a las del tarrito: 58, 137, 159, 168, 112 y 149.
    - «Ver los N» es igual al número de pagos y a «Pagos anotados».
    - El «N de 26» de la puerta es el mismo que el del álbum.
    - «Faltan N h» es la meta menos las horas, y coincide con la cajita del logro de horas.
    - Hoy muestra la deuda en horas (otra cifra), y Tu plata no muestra horas (D2).
- **Persona nueva por la bienvenida real**, en ES y EN, a 320 de noche: el recorrido sale al entrar. Lo primero tocable es la puerta del camino («0%»), el tarrito mide 104 px y no hay errores.
- **120 pagos de ₡12,345,679 con un nombre de 64 letras**, en inglés, a 320:
  - Dice «See all 120 payments»; la hoja tiene 120 filas y el tarrito «564,933 h».
  - Nada se corta (`clip` []) y no hay errores.
- **La celebración del tarrito a 320** (`burst.py`): las monedas salen sobre el tarrito chico, y el burst está bien movido. Durante ~0,3 s la tapa cae cruzando la frase (M-N4).
- **Todos los nombres de logros en la fila de tres** (`words2.py`), a 320/340/360/375/390/430, ES y EN: hay una sola palabra más ancha que su columna, «Madrugador», a 320 y 340 (M-N1).
- **Pruebas debilitadas:** comparé `git diff 19ff832..55abaef -- pruebas/` (achtest, botonestest, seguridadtest, stktest y v725test). No se quitó ningún assert ni caso. El único cambio de lo que espera una prueba es `tocable_al_abrir_ok`, que hice yo al pedirlo en B1 (M-N2).

---

## 5. Hallazgos nuevos

### BLOQUEA

**N1. «Tu álbum ›» y «Ver los 18 pagos ›» abren la hoja a media altura: se pierden el título, el conteo y los pagos más nuevos.**

- **Qué pasa.**
  - `openSheet()` cambia el contenido de `#sheet`, pero no vuelve su `scrollTop` a 0. `#sheet` es el que se desplaza: `overflow-y:auto`, mientras `#sheetBody` queda en `visible`.
  - Una hoja nueva se abre donde quedó la anterior.
  - En la base, las hojas de antes son cortas, así que el navegador las acomoda solas. Como mucho quedaban corridas 60–290 px (`scroll4.py`, base: `shTotal()` en 288 de 885, `shMonth()` 62, `shUntil()` 64).
  - Este paso trae las dos primeras hojas largas, en las puertas de la pantalla: el álbum (2860 px de alto) y los pagos (1479 px). Ahí el corrimiento llega a una pantalla entera o más.
- **Cómo reproducirlo.** Correr `scratchpad/adv2-f4b/scroll2.py`. Es el recorrido de Wilmer:
  1. Ajustes.
  2. Bajar con el dedo (la rueda) hasta «Datos de ejemplo».
  3. «Tarjeta cara».
  4. Progreso.
  5. «Tu álbum ›».
  6. Atrás.
  7. «Ver los 18 pagos ›».

  | | 320×568 | 390×664 |
  |---|---|---|
  | Álbum al abrir: `scrollTop` | **1200** | **1070** |
  | Álbum: ¿se ve el título «Tu álbum · 9 de 26»? | No (top −1111) | No (top −972) |
  | Pagos al abrir: `scrollTop` | **1097** | **882** |
  | Pagos: ¿se ve la primera fila, «Tarjeta principal · 12 de septiembre»? | No (top −976) | No (top −751) |

  - El álbum se abre en el grupo de Ahorro, sin título ni conteo.
  - La lista de pagos se abre en junio y mayo. Los de setiembre, los que la persona busca, quedan arriba, escondidos.
  - Sin entrar a Ajustes también pasa: si se recorre el álbum y después se toca «Ver los 18 pagos», la lista se abre en 882 (`scroll.py`).
- **Evidencia.**
  - Capturas `adv2-B1-album-tras-ajustes-{320,390}-noche.png` y `adv2-B1-pagos-tras-album-{320,390}-noche.png`.
  - Las capturas normales de las hojas (`adv2-hoja-album-*`, `adv2-hoja-pays-*`) también se abrieron corridas, porque el ejemplo se cargó desde Ajustes.
  - Salidas en `scroll.out` y en la consola de `scroll2.py`.
- **Por qué bloquea.**
  - Rompe las dos puertas nuevas en el recorrido con que Wilmer y las personas-agente van a probar el prototipo (spec 6l C: «Datos de ejemplo a mano»).
  - El spec 6l pide que la persona «sepa qué hacer sin leer», y que la puerta «diga qué hay detrás»: «Ver los 18 pagos» promete la lista desde el más nuevo, y lo que se ve es mayo.
  - La causa es vieja, pero quien la vuelve visible es este paso, y en su propio entregable.
- **Cómo se arregla.**
  - **Mínimo**, en `openSheet()`, justo después de `$('sheetBody').innerHTML=html;` (ese texto aparece una sola vez): `if(!SHPOP)$('sheet').scrollTop=0;`. Así, toda hoja nueva abre arriba.
  - **Mejor:** guardar `SHCUR.y=$('sheet').scrollTop` antes del `SH.push(SHCUR)` y devolverlo en `closeSheet()` después de `r.f()`. Así, volver de la cajita de cerca o del historial de una deuda deja la lista donde estaba (ver M-N3).
  - El mismo arreglo corrige `shTotal`, `shMonth` y `shUntil`, que vienen de antes.
  - **Prueba en achtest, con assert:**
    1. Bajar Ajustes hasta el fondo, cerrar y abrir «Tu álbum ›»: el `h3` tiene que verse.
    2. Bajar el álbum, cerrar y abrir «Ver los 18 pagos ›»: la primera fila tiene que verse.

  Con `55abaef` falla, como medí arriba.
- **Lo que no sé:** no lo probé en Safari de iPhone. Que `scrollTop` sobreviva al cambio de contenido es el comportamiento estándar, y el código no lo toca, así que espero lo mismo.

### MENOR

- **M-N1. A 320 y 340 px, «Madrugador» se parte a media palabra: «Madrugad / or».**
  - **Cuándo se ve.** La fila de tres mide 70 px por columna a 320, y «Madrugador» en 14 px (peso 650) mide 81. `overflow-wrap:break-word` la corta sin guion.
    - Sale cada vez que la sorpresa «Madrugador» es el último sticker ganado: un pago anotado del 1 al 4 del mes.
    - También sale en 3 de los 6 ejemplos de Ajustes (`small`, `house`, `tight`).
    - Es la única palabra de los 26 nombres, en ES y EN, que no cabe (`words2.py`). A 360 px o más, cabe.
  - **Evidencia.** `adv2-tira-s_early-es-320-noche.png`.
  - **Arreglo barato.** `.stk-tira figcaption{-webkit-hyphens:auto;hyphens:auto}`: `render()` ya pone `lang="es"` o `"en"` en `<html>`, así que quedaría «Madru-gador». Otra opción es achicar el `gap` a 320.
  - **Por qué es menor.** Es cosmético y solo pasa a 320 y 340 px. Igual lo arreglaría antes de la unión, porque se ve en ejemplos que Wilmer va a abrir.
- **M-N2. achtest `tocable_al_abrir_ok` dejó de exigir la puerta visible a 390×844 y a 430×932, donde sí se ve.**
  - **Qué cambió.** Antes exigía `ve` en todos los tamaños; ahora solo a 320×568.
  - **De dónde viene.** Lo pedí yo en B1 («exigir la puerta visible solo a 320»), y fue de más: en las pantallas altas la puerta sigue a la vista (abajo 679, barra 764 y 852).
  - **Arreglo.** Sumar `and all(v['ve'] for k,v in T320.items() if k.startswith(('390x844','430x932')))`. No es un caso quitado: la verificación existe y es del mismo paso. Por eso es menor.
- **M-N3. Volver de una hoja a la lista no la deja donde estaba.**
  - Desde la cajita de cerca, atrás devuelve el álbum arriba (`scrollTop` 1500 → **0**).
  - Desde el historial de una deuda, atrás devuelve «Ver los N pagos» en otra altura (600 → **414**).
  - Evidencia: `scroll3.py`.
  - Cumple 6e8 («vuelve a ella»), pero se pierde el lugar. Se arregla con la versión «mejor» de N1.
- **M-N4. A 320, en la celebración del tarrito, la tapa cae cruzando la frase.** Pasa unos 0,3 s, porque ahora la frase está al lado del tarrito chico, y no debajo. Es cosmético. Evidencia: `adv2-jarburst-320-noche-2250ms.png`.
- **M-N5. El spec escribe «› 16 %» y la app «16%».** Al cerrar M4, el constructor eligió quitar el espacio (SUPUESTO R1-2), como en el resto de la app (`prog_paid`, `dv_apr_v`…). Es coherente. Si Wilmer quiere el espacio de la RAE, se cambia en toda la app de una vez, no solo aquí.

Lo de la verificación 1 que espera a Wilmer (M1, M2, M5–M9) sigue igual, y el constructor lo dejó escrito en su informe.

## 6. Capturas

Todas están en esta carpeta, con device_scale_factor 2. Las tomé con reloj fijo el 20/9/2026, salvo `adv2-jarburst-*`, que se tomó con el reloj real (1/10/2026).

- **Ejemplos cargados desde Ajustes, después de la celebración** (en las `-todo`, sin la barra de pestañas):
  - «Tarjeta cara»: `adv2-cards-{430,320}-{dia,noche}-{abrir,todo}.png`
  - El de siempre: `adv2-base-{430,320}-{dia,noche}-{abrir,todo}.png`
- **Hojas:** `adv2-hoja-{album,pays,way}-{430,320}-{dia,noche}.png`. Las del álbum y los pagos salen corridas por N1.
- **N1:**
  - `adv2-B1-album-tras-ajustes-{320,390}-noche.png` y `adv2-B1-pagos-tras-album-{320,390}-noche.png`
  - `adv2-scroll-album-tras-ajustes-390x664.png` y `adv2-scroll-pagos-tras-album-390x664.png`
- **B1, ya arreglado:** `adv2-tarrito-430x740-safari.png` y `adv2-tarrito-390x664-safari.png`, con el tarrito de 190 px.
- **M-N1:** `adv2-tira-s_early-{es,en}-320-noche.png`
- **Celebración a 320:** `adv2-jarburst-320-noche-{2050,2250,3150,3500,4400}ms.png`
- **Otros ejemplos a 320 de noche:**
  - `adv2-small-{es,en}-*`, `adv2-split-en-*`, `adv2-house-es-*`, `adv2-tight-es-*` y `adv2-muchos-en-*`. En las `-todo` de estos, la barra de pestañas sale en el medio: es un efecto de la captura de página entera.
  - Persona nueva: `adv2-nueva-{es,en}-320-noche-{abrir,recorrido}.png`

Las miré:
- A 430 el tarrito grande queda entero, con la puerta del camino en la primera pantalla.
- A 320 la puerta se ve al abrir, de día y de noche.
- La fila de tres no se sale, salvo «Madrugad / or».
- La hoja del camino dice lo mismo que la puerta.

## 7. Skills (regla 11)

Revisé la lista y ninguno aplica a esta revisión, que es un informe .md que pidió el flujo:
- `code-review` y `simplify` los corre la unión (spec 6l E).
- `dataviz` no aplica: no hay gráfico nuevo.
- `artifact-design`, `docs` y los de Office no aplican: no hay página ni documento para compartir.

## Cómo llegué aquí

- **Supuse** que «Try again» pedía repetir la verificación 2 desde cero. Por eso volví a correr todo en vez de usar las salidas del constructor (`r1/final/`).
- **Pesé más** dos cosas:
  - Medir contra la base cada cosa sospechosa. Así separé lo que causa el paso de lo que viene de antes, por ejemplo `tour_never_covers` y el `scrollTop` heredado.
  - Hacer los recorridos como los hace una persona: el ejemplo cargado desde Ajustes, bajando con el dedo. Así apareció N1, que con `loadDemo()` desde la consola no se ve.
- **Dudas:**
  - N1 se puede discutir como BLOQUEA, porque su causa es vieja. Lo dejo así porque rompe justo las puertas de este paso en el recorrido de prueba de Wilmer, y porque se arregla con una línea.
  - No lo probé en un iPhone real.
- **Sesgos:**
  - Soy el mismo modelo que escribió el paso y la verificación 1, y en la verificación 1 no vi N1 ni «Madrugad / or».
  - En la verificación 1 medí desbordes contra la pantalla, pero no la altura de las hojas al abrirse ni las palabras partidas. Esta vez busqué esos dos huecos a propósito.
