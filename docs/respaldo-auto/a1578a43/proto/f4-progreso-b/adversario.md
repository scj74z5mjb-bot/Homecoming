# Adversario · F4 · Progreso B («corto a la vista») con «los dos que siguen»

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, HEAD `de1c82d`; el paso son 7 commits encima de `19ff832` (`644c26f` … `de1c82d`). No hice commits ni toqué archivos del worktree. Mis scripts y salidas están en `scratchpad/adv-f4b/`, y las capturas, en esta carpeta como `adv-*.png`.

## Veredicto

Está bien construido. La regla de «los dos que siguen» hace lo que dice el spec. Los números cuadran entre pantallas y no hay inyección ni `(?<`. La paridad ES/EN está completa (802/802), no hay texto HTML bajo 14 px y no se debilitó ninguna prueba.

**Hay un hallazgo BLOQUEA:** el tarrito se achica fuera de lo que pidió la tarea. Arreglarlo es una línea de CSS y un ajuste de achtest. Lo demás es MENOR o una decisión de Wilmer.

---

## 1. Spec 6l (F4 · Progreso B) y tarea, punto por punto

| Pide el spec o la tarea | Estado | Evidencia |
|---|---|---|
| Tarrito | Está. Ver BLOQUEA 1 por el tamaño | `vProgress()`; capturas `adv-cards-430-*`, `adv-cards-320-*` |
| Tres stickers: el último ganado y los dos que siguen | Está | `stkPick()`; probe: `cards` → `h40` ganado, `h173` «137 de 173 h», `ontime6` «4 de 6 meses» |
| «Los dos que siguen»: no ganados, por `prog` (llevás ÷ pide), sin sorpresas; si empatan, primero el orden de `ACH_GROUPS` y dentro del grupo el más chico | Está y es correcto | `achAvance()`/`achNext()`; achtest `siguen_c_empate` (ontime2, fund1 y h8 empatan en 0,5 y gana el orden de grupos) y `siguen_f_mas_chico` (ontime1 antes que ontime2) |
| Con 0 ganados: los dos que siguen y «Tu primer sticker llega con tu primer pago» | Está, pero la frase choca con las cajitas que salen (MENOR 2) | `adv-nueva-320-noche-todo.png`: cajitas «Tu plan armado» y «Tus gastos en orden» con esa frase debajo |
| Con todo ganado: los tres últimos | Está; también cuando solo faltan sorpresas | achtest `siguen_d_sorpresas`, `siguen_e_todo` |
| Los tres últimos pagos con la fecha en palabras | Está. Dice «septiembre», no «setiembre» (MENOR 6). EN «September 12»; de otro año lleva el año («30 de diciembre de 2025», «December 30, 2025») | probe `una_es` / `una_en` |
| «Ver los 18 pagos ›» abre la lista completa | Está (hoja `shPays`). Con 3 pagos o menos no sale (probe `dos_pagos`: `door: null`) | achtest `pays_sheet_rows` 18 |
| «Cuánto del camino llevás › 16 %» como fila-puerta con lo que mostraba la tarjeta | Está. La hoja `shWay` es la tarjeta vieja igual. Con todo en cero dice «100 %» | probe `todo_en_cero` |
| El sticker que cae (6h) sigue pasando a la vista | Pasa con uno solo; los otros del mismo pago caen en el álbum (MENOR 1) | achtest `drop_in_tira` / `drop_in_album`; stktest `drop_tira` [svg] |
| Álbum detrás de «Tu álbum › 9 de 26» | Está; desde la cajita de cerca se vuelve al álbum | achtest `album_sheet_ok`, `album_back_after_zoom` |
| A 320 hay algo tocable al abrir | Está a 320 × 568, pero el cambio alcanza a casi todo iPhone en Safari (BLOQUEA 1) | achtest `tocable_al_abrir` |
| Puerta única: 17 px, azul, flecha, ≥ 44 px, se toca la fila | Está: 3 puertas de 17 px y 44 px de alto (48 cuando el texto va en dos renglones) | probe `edge.py` → `puertas` |
| Función de «los dos que siguen» y 5 casos en el informe y en achtest | Está, con 6 casos y assert | informe del constructor; achtest |

## 2. Pruebas que corrí (Chromium 1194, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

| Prueba | Resultado leído |
|---|---|
| `achtest.py` | Sale con 0 y el assert pasa. `layout` []; errores [] en 390/360/320, `rm` y `siguen`. `siguen_a…f_ok` todos true. `album_sheet` {26, «Tu álbum», «9 de 26»}. `way` {«10 %», «₡954,700 pagados de ₡9,750,000 · 10% pagado»}. `pays_card` [«12 de septiembre», «8 de septiembre», «27 de agosto»] con «Ver los 18 pagos». `jar_cuadra` {137 h, «Faltan 36 h.», «137 de 173 h»}. `date_html_escaped` {img false, texto true, «19 de septiembre»}. `tocable_al_abrir` 24/24. Hoy es 1 de octubre, así que `drop_in_tira` = [s_early] (el pago gana la sorpresa) y `drop_all_fall_once` true |
| `stktest.py` | Sale con 0 y el assert pasa. `repo_img_iff_stk`, `repo_img_iff_stk_tira`, imagen, 288 px, rotación y sombra de día y de noche, todo true. `drop_tira` [svg], `drop` [svg, img, img], `drop_ok` true. Errores [] |
| `invariantes.py` | Sale con 0. i1–i6 e i8 true; i18n es 802 = en 802, `ok` true. Deshacer 6 → 5, saldo 9,200,000. Confirmación {open True, still 3}. Recorrido con `hidden` False. Errores [] |
| `v725test.py` | Sale con 0, 0 false. `hours` {floor 132, payHours 132, hoy 132, jar 132, rows 132}. `hist_ok`, `album_empty_numbered`, `zoom_ok` ({«Para arrancar · No. 01», «Tu plan armado», 960}) true. Errores [] |
| `v729test.py` | Sale con 1: 87 true, **1 false (`tour_never_covers`)**. Lo comparé con mi propio script (`tour.py`) en la base `19ff832` y en HEAD: la lista de fallas es **idéntica**. A 320 × 568 fallan el paso 3 de Hoy (`#untilCard`, ventana de 13 px) y el paso 1 de Tu plata (15 px). Ningún paso de Progreso falla; en el caso sin pagos el paso 2 ilumina `#stkCard` con 66–250 px de ventana. No lo causa este paso. `empty_sticker_opens` true |
| `botonestest.py` | Sale con 0. Lo único que reporta son las `columnas` de antes (idioma y tema en Ajustes; «Bola de nieve»/«Avalancha» a 390 en Deudas, que es del carril 2). Progreso y las 3 hojas nuevas (`shAlbum`, `shPays`, `shWay`) no salen en `fuera` ni en `cortado` a 320/360/390, de día y de noche. Errores [] |
| Extras: `seguridadtest.py` | Sale con 0 y el assert pasa. `3_fecha_hits` [], `3_fecha_rechazado` true. Los dos false (`1_cur_joined`, `5_clave_joined`) son rechazos esperados. `errores_de_pagina` [] |
| Extras: `v727test.py` | Sale con 0, 0 false |

## 3. Intenté romperlo (Playwright, reloj fijo 20/9/2026; scripts en `scratchpad/adv-f4b/`)

- **Los seis ejemplos cargados desde Ajustes** (como lo haría una persona) a 320 × 568 y 430 × 932, de día y de noche (`probe.py`): sin errores de consola, sin desborde (`docW` = ancho) y sin nada fuera de pantalla. En todos, lo primero tocable es «¿Cómo funciona esta pantalla?» y «Cuánto del camino llevás».
- **Los números cuadran entre pantallas.** En «Tarjeta cara»: Deudas dice ₡8,795,300 = ₡9,750,000 − ₡954,700, que es lo que dice la hoja del camino. Las horas del tarrito, de las filas y de Hoy son las mismas (v725 `hours_match`). En la hoja, las horas de cada pago suman las del tarrito. «Faltan N h» = meta − horas, y en los 6 ejemplos da el mismo número que la cajita del logro de horas.
- **Una sola deuda, con nombre largo y HTML (`<u>x</u>`), sin lo básico, un pago de una deuda quitada con `<b>`, en ES y EN:** el texto sale escapado en la pantalla y en la hoja. El único `<b>` dentro de `#view` es el `<b>¢</b>` de las monedas del tarrito, que es de antes. Lo verifiqué aparte con `inj2.py`.
- **Sin salario:** «0 h», las filas dicen «— h» y la puerta dice «10 %». Así era antes del paso.
- **Todo en cero:** la puerta dice «100 %» y el sticker «Llegaste a casa» sale como ganado.
- **Cuatro pagos el mismo día:** salen en orden de anotación, el último primero, y las horas suman 20.
- **Hojas.** Atrás desde la cajita de cerca vuelve al álbum, y otro atrás lo cierra. Atrás desde el historial de una deuda vuelve a la lista de pagos. Tocar el tema con el álbum abierto no lo cierra. Deshacer actualiza «Ver los 18» → «Ver los 17». Recargar con una hoja abierta lleva a Hoy, igual que en la base (`reload.py`): no lo causa este paso.
- **Letra bajo 14 px** (`fs.py`, 430/390/360/320, ES y EN, pantalla y las 3 hojas): solo hay texto SVG de los stickers de código (5,5–11 px), que es dibujo y ya estaba así en el álbum. Todo el HTML mide 14 px o más.
- **Estático:** `(?<` = 0. `prog_lead` borrada en ES y EN, sin usos. En lo agregado por el diff no aparece ninguna palabra que el spec quita (bola de nieve, avalancha, orden de ataque, pago a deudas, salario neto, de tu vida, setiembre).
- **Pruebas debilitadas: ninguna.** Comparé con `git diff 19ff832..de1c82d -- pruebas/`. No se quitó ningún assert ni caso. Los cambios en las pruebas buscan las mismas cosas donde ahora viven (la hoja del álbum, `#paysList`, `closeSheet(true)`). `stktest` pasa a reloj fijo porque en los días 1–4 ganaba la sorpresa y fallaba sin culpa. achtest suma 13 verificaciones con assert.

---

## 4. Hallazgos

### BLOQUEA

**B1. El tarrito se achica en casi cualquier iPhone, no solo a 320.**
- **Qué pasa.** La regla `@media (max-height:760px),(max-width:359px) and (max-height:820px)` (commit `28d2af4`, CSS de `#jarHero`) achica el tarrito de 190 a 104 px y lo manda a la derecha en toda pantalla de 760 px de alto o menos. La tarea pedía «a 320 tiene que haber algo tocable al abrir». Achicar el tarrito, que es arte aprobado, está en ABANICO §4 como **decisión de Wilmer**, y el spec 6l no la tomó. El constructor lo marcó como SUPUESTO 1, pero lo aplicó mucho más allá de 320.
- **Por qué bloquea.** CLAUDE.md, regla 1: todo cambio visual se aprueba antes. Además, Wilmer va a probar el prototipo en el visor del artefacto o en Safari (spec 6l C). Ahí el alto útil es menor de 760 px en todos los iPhone, así que evaluaría Progreso B con un tarrito que no aprobó. Una decisión abierta queda mezclada con la prueba de B.
- **Cómo reproducirlo.** Correr `scratchpad/adv-f4b/jarsize.py`, que mide el ancho del tarrito con «Tarjeta cara»:

  | Pantalla | Base `19ff832` | HEAD |
  |---|---|---|
  | 430 × 932 (Pro Max instalada) | 190 | 190 |
  | 430 × 740 (Pro Max en Safari) | 190 | **104** |
  | 393 × 659 (iPhone 15 en Safari) | 190 | **104** |
  | 390 × 664 (iPhone 14 en Safari) | 190 | **104** |
  | 375 × 548 (SE en Safari) | 190 | **104** |
  | 320 × 568 | 190 | 104 |

  achtest `tocable_al_abrir` da lo mismo: tarrito 104 a 360 × 640, 375 × 667 y 390 × 664.
- **Evidencia.** `adv-tarrito-chico-430x740-safari-promax.png`. Se ve bien, pero no es el tarrito aprobado ni el de la maqueta B (`simplificar3/.../320-dia-abrir.png`, tarrito grande).
- **Cómo se arregla (cualquiera de las dos):**
  - (a) Dejar la regla solo donde la tarea la pide: `@media (max-width:359px){…}`. En `achtest`, `tocable_al_abrir_ok` pasa a exigir la puerta visible solo a 320 y el tarrito de 190 px en el resto de los tamaños. No se quita el caso: cambia lo que espera.
  - (b) Que Wilmer apruebe por escrito el tarrito chico en pantallas bajas antes de la unión, y anotarlo en el spec (regla 1).

### MENOR (cosmético, opinión o para Wilmer)

1. **El sticker que cae no es el que nombra el aviso.** En el primer pago se ganan `pay1`, `ontime1` y `h8`. El aviso dice «Logro nuevo: Primer pago anotado» (`fresh[0]`), pero en Progreso cae «Una jornada completa» (`h8`, el último en el orden de ACH, de código). El sticker de Astra «Primer pago» no se ve en Progreso hasta abrir el álbum.
   - Reproducir: `probe.py` → `nueva_earned_after_pay` [pay1, ontime1, h8], `nueva_drop_tira` [h8]; stktest `drop_tira` [svg].
   - Arreglo barato: que la fila de tres use el mismo que el aviso (el primero del lote), o que el aviso nombre al que cae. Del 1 al 4 del mes, el que cae es la sorpresa «Madrugador» (achtest de hoy: `drop_in_tira` [s_early]).
2. **Con 0 ganados, la frase contradice las cajitas.** Salen «Tu plan armado» y «Tus gastos en orden», que no se ganan pagando, y debajo «Tu primer sticker llega con tu primer pago.» (`adv-nueva-320-noche-todo.png`). Es el texto literal del spec y el constructor lo dejó como «Choca 1». Lo vería toda persona nueva. Recomiendo su opción (a): con 0 ganados, que una de las dos cajitas sea «Primer pago anotado». Decide Wilmer.
3. **En inglés, el tarrito y su sticker nombran distinto el mismo logro.** Dice «Your jar toward A work week · 8 h to go» y la cajita debajo, «A week of work · 32 of 40 h»; también `ms_8` «A full workday» frente a `ach_h8` «A full day». Las claves son de antes, pero este paso las pone juntas y el commit `e0705a6` justamente busca que el tarrito «cuadre con su sticker». En español sí coinciden.
   - Reproducir: `edge.py` → `en_jar_vs_sticker`.
   - Evidencia: `adv-en-tarrito-vs-sticker-320-noche-abrir.png`.
4. **«10 %» en la puerta y «10% pagado» en su hoja:** `way_pct` lleva espacio y `prog_paid`, que es de antes, no. Es el mismo número escrito de dos formas, una pantalla debajo de la otra.
5. **Tres nombres para lo mismo:** la tarjeta dice «Logros», la puerta y la hoja «Tu álbum», la frase «sticker», y el recorrido ilumina `#stkCard` con el título «Tu álbum». La maqueta decía «Tus stickers». ABANICO anotó que la tester no entiende «álbum» ni «sticker». Para la prueba con personas.
6. **«septiembre» y no «setiembre» como escribe el spec.** Es coherente con `month_names` y la decisión sigue pendiente (6e5 D). Está bien que no se cambie solo aquí; Wilmer tiene que saberlo.
7. **El texto del tarrito cambió** («97 de 133 horas» → «Faltan 36 h»; SUPUESTO 5) y se quitó `prog_lead` (SUPUESTO 2). Las dos cosas acercan la pantalla a la maqueta B que Wilmer aprobó, pero el spec no escribió esos textos: que los apruebe.
8. **Con 0 ganados la fila lleva dos cajitas en una cuadrícula de tres**, y el tercer hueco queda vacío a la derecha. Cosmético.
9. **A menos de 360 px, la cajita vacía de la fila pierde «homecoming»** y queda «No. 17». La cajita aprobada es «homecoming No. NN»; en el álbum sigue completa. Cosmético; para Wilmer si le importa.
10. **Lo que viene de antes y este paso deja a la vista:**
    - Los stickers de código cortan su rótulo («I SEMANA», en `adv-cards-320-noche-todo.png`).
    - En inglés, «Your jar toward A month of work» lleva mayúscula a media frase.
    - El recorrido a 320 ilumina solo la tapa del tarrito, igual que en la base.
    - Al cargar un ejemplo, el aviso «¡Se llenó!…» tapa unos segundos la puerta del camino a 320.

## 5. Capturas (device_scale_factor 2, reloj fijo 20/9/2026; en esta carpeta)

En las capturas `-todo`, la pantalla entera se tomó con el mismo alto de ventana y la barra de pestañas escondida.

- **«Tarjeta cara»:** `adv-cards-{430,320}-{dia,noche}-{abrir,todo}.png`
- **El de siempre:** `adv-base-{430,320}-{dia,noche}-{abrir,todo}.png`
- **Persona recién llegada, 0 ganados:** `adv-nueva-320-{dia,noche}-{abrir,todo}.png` (sale el recorrido de Progreso)
- **«Muchas deudas pequeñas»:** `adv-small-320-{dia,noche}-*`
- **Una deuda con nombre largo, en inglés y sin lo básico:** `adv-una-larga-en-320-{dia,noche}-*`
- **Hojas:** `adv-hoja-{album,pays,way}-320-{dia,noche}.png`
- **Casos de borde:** `adv-borde-{sin_salario,dos_pagos,todo_en_cero}-320-noche-todo.png`
- **Hallazgos:** `adv-en-tarrito-vs-sticker-320-noche-abrir.png` y `adv-tarrito-chico-430x740-safari-promax.png`

Las miré. A 430 el tarrito grande y la puerta del camino quedan en la primera pantalla. A 320, la fila de tres no se sale, las filas de pagos con nombres largos se parten bien y de noche todo se lee.

## 6. Skills (regla 11)

Revisé la lista y ninguno aplica a una revisión adversarial con un informe .md que pidió el flujo:
- `code-review` y `simplify` los corre la unión (spec 6l E).
- `dataviz` no aplica: no hay gráfico nuevo; la barra del camino es la de antes.
- `artifact-design`, `docs` y los de Office no aplican: no es una página ni un documento para compartir.

## Cómo llegué aquí

- **Supuse** que el spec 6l manda sobre la maqueta, y que la tarea («a 320 tocable») autoriza un cambio solo a 320. Por eso el resto de los tamaños lo juzgué con la regla 1.
- **Pesé más:**
  - Medir contra la base `19ff832` en lugar de confiar en el informe. Así confirmé que `tour_never_covers` es de antes y que el tarrito chico es nuevo en 430 × 740.
  - Entrar como entra una persona: el ejemplo cargado desde Ajustes y la bienvenida real.
- **Dudas:**
  - B1 se puede discutir. El tarrito chico se ve bien y el constructor lo avisó. Lo marco BLOQUEA porque cambia el arte aprobado en casi todos los contextos donde Wilmer va a probar, y porque la tarea solo pedía 320.
  - El alto real del visor del artefacto en iPhone no lo medí: lo estimo menor de 760 px.
- **Sesgos:** soy el mismo modelo que escribió las maquetas y este paso. Tiendo a dar por buena la lógica que se parece a la mía; por eso busqué casos (aviso contra sticker, inglés junto al tarrito) en vez de releer el código.
