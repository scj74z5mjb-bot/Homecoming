# Informe · Carril 2, paso «F2 · Primer uso» (spec 6l A)

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2` · rama `proto/carril-2`, encima de `3cf4bb1` (último commit del paso «cuotas»). Sin push. No toqué `sw.js` (la versión y el caché van al unir, 6l E). No toqué el spec: 6l A ya decide todo esto. Lo que el spec no dice está marcado **SUPUESTO** abajo.

Es el reintento del paso. La corrida anterior no dejó commits ni carpeta de salida, así que empecé desde `3cf4bb1`. Antes de tocar nada corrí la línea base de las pruebas de mi lista en una copia aparte (`basecopy/`, para no cambiar `index.html` con pruebas corriendo). Todas pasaban.

## 6l A «F2 · Primer uso», punto por punto

| Pide el spec / el encargo | Estado |
|---|---|
| La casa y su animación se quedan | Sin cambios. v740test sigue bien: `house_*`, `fits_320/360`, `recompose_ok`. |
| Español por defecto aunque el teléfono esté en inglés (D1 b) | Está (`27ab514`). |
| Píldora «English»/«Español» arriba, siempre visible en la bienvenida y las tres preguntas; después detrás del engranaje | Está (`27ab514`). También sale en «Tus horas», como en la maqueta A. No sale en Armá tu plan. |
| «Más abajo» cuando la pantalla sigue y hay botones fuera de la vista; se va al bajar; nunca tapa el último botón a 320 | Está (`a5db5c3`). No tapa **ningún** botón en ningún tamaño: en 15 pantallas × 4 tamaños × día/noche, `tapa` sale vacío. |
| Recorrido (6e8 C): no se cierra al tocar una pestaña; la capa bloquea fuera de lo iluminado; «Saltar» y «Siguiente» pegados a lo que iluminan | Está (`46e3364`). |
| Si se cerró a medias, vuelve la próxima vez en el paso donde quedó | Está (`46e3364`). Vale para Hoy y para los consejos de cada pestaña. |
| Pregunta 3: «¿Cuánto te llega al mes?» con «salario, pensión, alquileres o lo que sacás de tu negocio», sin «salario neto» ni «cargas sociales»; los dos avisos de seguridad en una línea corta debajo | Está (`1e9a05c`). Ver SUPUESTO 5. |
| El nombre sale de la bienvenida (D2). El otro carril lo agrega como tarjeta en Hoy, con `S.nameAsked` | Está (`a0a9e2a`). No hay pantalla del nombre. `onbFinish` crea `name:''` y no toca `S.nameAsked`, así que la tarjeta del otro carril sale la primera vez. Hoy se titula «Hola» mientras no haya nombre (ya era así). |
| Medir las palabras de la bienvenida y las preguntas antes y después | Está (tabla abajo). |

## Qué cambié, por archivo y función

### `app/index.html`

**Idioma** (`27ab514`)
- Encabezado: botón nuevo `#langPill` (`data-action="onb-lang"`) entre el tema y el engranaje.
- `renderOnb()`:
  - le pone al `body` la clase `onb-first`;
  - escribe en la píldora el otro idioma (`t('ob_lang_pill')`), con `data-l` y `lang` del idioma de destino.
- `render()` y `renderWiz()` quitan `onb-first`. Así, después de la bienvenida vuelve el engranaje, y en Armá tu plan no hay píldora.
- Se quita el par «Español | English» del final de la bienvenida, con su CSS `.onb-lang`.
- `load()`: un teléfono nuevo arranca con `S.lang='es'`. Antes usaba `navigator.language`.
- Acción `onb-lang`:
  - guarda (`save()`);
  - conserva lo escrito en `#onbIn`;
  - solo acepta `'en'` o `'es'`.
- CSS:
  - `.langpill`: 44 px de alto, borde `--line`, texto `--cta`, 16 px;
  - `body.onb-first`: muestra la píldora y oculta el engranaje con `display:none`, para que la píldora tome su lugar;
  - a menos de 360 px: nombre a 1,3 rem, píldora a 15 px con relleno de 10 px y espacio de 6 px. Así caben sin tocarse (medido a 320: nombre 20–158, tema 174–218, píldora 224–300; `scrollWidth` = 320).

**Nombre fuera de la bienvenida** (`a0a9e2a`)
- `renderOnb()`: se quita la pantalla `onbStep===1`. Los pasos quedan así: 0 bienvenida, 1–3 preguntas de plata, 4 tus horas. «Paso {n} de 3» usa `onbStep`.
- La revelación usa siempre `ob_reveal_worth`, sin nombre.
- `onbNext()`:
  - lee los pasos 1–3;
  - el aviso de ingreso ahora mira el paso 3.
- `onbFinish()`: `name:''`.
- `onbData` ya no tiene `name`.
- Se quitan:
  - la acción `onb-skip`;
  - lo de `onbName` en los manejadores de `keydown` e `input`;
  - el `onbData.name=''` de «Borrar todo».

**Pregunta 3** (`1e9a05c`)
- `renderOnb()`:
  - debajo del título va solo `ob_h3hint` (texto nuevo);
  - la línea `sal_hint` deja de salir aquí (sigue en Ajustes);
  - debajo del campo sale `ob_h3note`, la quincena y el mes flojo;
  - debajo de esa línea siguen los avisos (`#onbErr`).
- CSS `.onb-note3`: 14 px, `--muted`.

**Recorrido** (`46e3364`)
- Cuatro franjas transparentes nuevas, `#tourB0–3` (`.tour-block`, z 28, `data-action="tour-nudge"`), alrededor de la ventana. Bloquean los toques fuera de lo iluminado. La tarjeta (z 29) queda encima. Lo iluminado sigue tocable porque `.tour-hole` tiene `pointer-events:none`.
- Funciones nuevas:
  - `tourGeo()`: tope, fondo y alto de las pestañas;
  - `tourBlock()`: pone las franjas;
  - `tourFit(el)`: antes de cada paso, si lo iluminado no se ve con su tarjeta, lo sube al tope. Si la página no da, agrega `padding-bottom` a `#view` mientras dura el recorrido;
  - `tourNudge()`: tocar la capa mueve la tarjeta 7 px a cada lado, una vez, y pone el foco en «Siguiente». Con «reducir movimiento» solo pone el foco.
- `tourPlace()` reescrita. La tarjeta va pegada a lo iluminado, a 10 px:
  - debajo si cabe;
  - si no, encima;
  - si no cabe de ninguna forma, abajo sobre las pestañas, y la ventana se recorta para no quedar debajo de la tarjeta.
  - En el paso de la pestaña Deudas, la tarjeta va encima de las pestañas.
  - La tarjeta nunca sale de la pantalla: se ajusta entre el tope y las pestañas.
- `startTour(tb, from)`: retoma `S.tourStep` si es de esa pestaña. `from=0` empieza desde el primero (lo usan «¿Cómo funciona esta pantalla?» y «Ver el recorrido otra vez», con la acción `tour`).
- `tourStep()`:
  - guarda el paso en `S.tourStep={t,i}` (con `save(true)`, sin respaldo);
  - pasar del último es `endTour(true)`.
- `endTour(done)`:
  - Con `done`, se da por visto: «Saltar», «Listo», o tocar la pestaña que pide el último paso. Sube la página al inicio y borra `S.tourStep`.
  - Sin `done` (atrás, una hoja, una confirmación, Armá tu plan), guarda el paso y marca `tourHold[clave]` para que en esa misma vez no insista.
- Acción `tab`: tocar la pestaña iluminada en el último paso termina el recorrido como visto. Las demás pestañas quedan bajo la capa.
- `tipsMaybe()` respeta `tourHold`.
- Al arrancar: si el recorrido de Hoy quedó a medias (`!S.toured && S.tourStep.t==='today'`), vuelve a los 350 ms, en su paso.
- CSS:
  - `.tour .btnrow .btn{min-width:0}`: «Saltar» y «Siguiente» en la misma fila a 320;
  - `@keyframes tourNudge`.

**«Más abajo»** (`a5db5c3`)
- Botón nuevo `#moreCue` («Más abajo» / «More below», con flecha de trazo SVG), fijo y centrado (`margin:0 auto; width:max-content`, sin `transform`, para que la animación de entrada no lo corra).
- Funciones nuevas: `cueSoon()` (mira dos veces, a los N ms y 900 ms después) y `cueCheck()`. La píldora sale solo si:
  - la página está arriba (`scrollY` ≤ 24);
  - no hay hoja, confirmación ni recorrido abiertos;
  - quedan más de 24 px por ver;
  - algún elemento que se toca termina debajo de lo visible.
- Dónde se pone:
  - empieza 14 px sobre las pestañas;
  - si ahí tapa algo que se toca (botón, campo, enlace, fila con `data-action`), sube de 6 en 6 px hasta un hueco libre en el 40 % de abajo de la pantalla;
  - si no hay hueco, no sale;
  - una tarjeta entera que se toca (no un botón, más de 100 px) no cuenta.
- Se llama desde `render()`, `openSheet()`, `closeSheet()`, `ask()`, `answer()`, `tourStep()` y `endTour()`. También al hacer scroll (bajar la esconde; volver arriba la recalcula), al cambiar el tamaño, en `load` y con un `ResizeObserver` sobre `#view`.
- Acción `more-cue`: baja el 60 % de la pantalla (instantáneo con «reducir movimiento»).

### Pruebas
- **`pruebas/primerusotest.py`** (nueva, `5318fc2`, con assert y reloj fijo). Cubre idioma, nombre, pregunta 3, recorrido, consejos y «Más abajo». El detalle está en el commit. Con la versión anterior falla en idioma, pregunta 3, recorrido y «Más abajo»: lo verifiqué con la copia de `3cf4bb1`.
- **Adaptadas a la conducta nueva.** No se quitó ningún caso ni verificación; cambia lo que esperan:
  - `onbtest.py`:
    - `en_lang` ahora espera español con «English»;
    - nuevos `en_pill_switches`, `no_name_screen` y `q3_text`;
    - `reveal_name` espera el texto sin nombre;
    - `onbStep=4` para la revelación.
  - `journey.py`:
    - `welcome_back_to_es` en lugar del segundo clic al par de botones;
    - `no_name_screen_q1_first` en lugar de `typed_name_kept`.
  - `nametest.py`:
    - las verificaciones de la pantalla del nombre esperan ahora que no esté: `no_name_screen`, `q1_step_count`, `theme_keeps_q1`, `enter_goes_q2`, `back_to_welcome`, `reveal_without_name`, `no_name_saved_yet`, `hola_without_name`, `settings_sets_name`, `no_skip_button`;
    - el nombre raro se pone en Ajustes y Hoy lo escapa;
    - el desborde se mide en la pregunta 1 y el encabezado.
  - `hoytest.py`:
    - sin «Saltar» del nombre;
    - `logo_ends_tour` ahora espera que el logo no haga nada durante el recorrido: la tarjeta se mueve y sigue en el paso 2.
  - `v729test.py`: `back_ends_tips` espera que atrás cierre sin dar por visto y guarde `{t:'money',i:0}`. `tips_once` y `how_link_reopens` siguen igual y pasan.
  - `v727test.py`: el paso de atrás en la bienvenida usa pregunta 1 → 2 en lugar de nombre → pregunta 1.
  - `v734test.py`: la pregunta del ingreso es `onbStep=3`.

## Claves I18N (ES y EN, paridad **828 / 828** según invariantes; antes 825)
- **Agregadas (3):**
  - `ob_lang_pill`: «English» / «Español»;
  - `ob_h3note`: «Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo.» / «If you are paid every two weeks, add both. If it changes, use a slow month.»;
  - `more_below`: «Más abajo» / «More below».
- **Cambiadas (3):**
  - `ob_h3hint`: «Lo que te llega al mes: salario, pensión, alquileres o lo que sacás de tu negocio.» / «What reaches you each month: salary, pension, rent you collect, or what you take from your business.»;
  - `ob_warn_pay`: «Pagás más de lo que te llega. Si está bien, tocá «Ver mis horas» otra vez.» / «You pay more than what reaches you. If it is right, tap “See my hours” again.»;
  - `ob_warn_low`: «Eso da {hourly} por hora. Si está bien, tocá «Ver mis horas» otra vez.» / «That comes to {hourly} an hour. If it is right, tap “See my hours” again.».
- **Quitadas o renombradas:** ninguna.
- **Sin uso en este carril:** `ob_name_hint`, `ob_name_label`, `ob_skip`, `ob_reveal_worth_name`, y `ob_name_q`, que usa la tarjeta de Hoy del carril 1. Las dejé por la regla 2; que la unión decida.

## Palabras de la bienvenida y las preguntas (`medir.py`, `innerText` de `#view` + la píldora; carretes contados como su número)

| | Bienvenida | Nombre | P1 | P2 | P3 | Hasta P3 | Tus horas | Con tus horas |
|---|---|---|---|---|---|---|---|---|
| ES antes | 49 | 20 | 26 | 35 | 67 | **197** | 64 | 261 |
| ES después | 48 | — | 27 | 36 | 48 | **159** (−38, −19 %) | 65 | 224 (−37) |
| EN antes | 49 | 25 | 31 | 39 | 60 | **204** | 60 | 264 |
| EN después | 48 | — | 32 | 40 | 50 | **170** (−34) | 61 | 231 (−33) |

La píldora suma una palabra en cada pantalla. En la bienvenida reemplaza las dos del par de idiomas. «Más abajo» no se cuenta: está fuera de `#view` y en estas pantallas solo sale a 320/360. Los archivos son `palabras-antes.json` y `palabras-despues.json`.

## Pruebas corridas (HEAD `5318fc2`, `CHROME=chromium-1194`), leídas valor por valor (`final/*.txt`)

| Prueba | Leído |
|---|---|
| `onbtest.py` (pedida) | Todo `true`, incluidos `no_name_screen`, `q3_text`, `en_lang` y `en_pill_switches`. `reveal_hours` 1,432 h = 1,432 h. `after`: deuda «Todas mis deudas:12000000:400000», `budget` 400000 = `sum` 400000. El único `false` es `after.onb` (esperado: ya salió de la bienvenida). `errors_*` []. Exit 0. |
| `journey.py` (pedida) | 13 `true`, 0 `false`: `welcome_back_to_es`, `no_name_screen_q1_first`, `typed_value_kept`, `reload_after_theme_still_welcome`, `after_reset_welcome`, `demo_survives_reload`. `pay_gt_salary_warned` = «Pagás más de lo que te llega. Si está bien, tocá «Ver mis horas» otra vez.». `toggle_failures` [], `errors` []. El .ics igual que antes. Exit 0. |
| `v729test.py` (pedida) | 88 `true`, 0 `false`. Recorrido: `today_tour_4`, `tips_pending_after_today`, `savings_tips_auto`, `back_ends_tips`, `tips_once`, `how_link_reopens`, `sheet_ends_tour` y `tour_never_covers` (320×568, 360×640, 390×664, las 4 pestañas) en `true`. `errors_*` []. Exit 0. |
| `nametest.py` (pedida, adaptada) | 28 `true`, 0 `false`, `layout` [] (390/360/320 con la píldora). `errors_*` []. Exit 0 (assert). |
| `v740test.py` (pedida) | `house_light/dark`, `house_theme_switch_*`, `reduced_motion_still`, `fits_320`, `fits_360` y `recompose_ok` en `true` (5,7 de diferencia media, igual que antes). `errors_*` []. Exit 0. |
| `invariantes.py` (pedida) | i1–i6 e i8 `true`, `i6_leaks` [], i18n 828/828 `ok`. Deshacer ok (6 → 5, 9,200,000). Confirmación `open True`. El recorrido va de «Tu deuda, en horas» a «Hasta que te paguen» con `hidden False`. `errors` []. Exit 0. |
| `botonestest.py` (pedida) | 320/360/390, día y noche: `fuera` [] y `cortado` []. La única `columnas` es la permitida de Ajustes (`on\|>seg`). `*-errores` []. Igual a la línea base. Exit 0. |
| `primerusotest.py` (nueva) | 58 `true`, 0 `false`, `*errores*` []. Exit 0 (assert). |
| Extra: `hoytest` | 32 `true`, 0 `false`, incluido `logo_ends_tour` (ahora «bloqueado»). Exit 0. |
| Extra: `v727test` | 98 `true`, 0 `false`. Exit 0. |
| Extra: `v734test` | 41 `true`, 0 `false` (`onb_salary_hint` true). Exit 0. |
| Extra: `v725test` | 89 `true`, 0 `false`. Exit 0. |
| Extra: `wiztest` | Exit 0, `layout_problems` [], `errors_390/360/320` []. El único `false` es `after.banner`, igual que en la línea base. |
| Extra: `v710` | Exit 0. Los 9 `false` son `*_insurance_shown`, los mismos de la línea base: lo esperado, las pólizas no salen donde no van. |
| Extra: `campostest` | Exit 0. Los `false` son `okShared`/`malo`/`dice_ya_anotaste`, idénticos a la línea base. |
| Extra: `seguridadtest` | Exit 0. Los 6 `false` son rechazos esperados, idénticos a la línea base. |
| Extra: `margenestest`, `achtest`, `cuotastest`, `synctest`, `syncfix`, `presupuestocheck`, `presupuestotest` | Exit 0 (assert). Sin `false` ni errores. |
| Extra: `mathcheck` | 240/0, 400 sin diferencias, 88 cuotas/0, hits 0. No toqué el motor. Exit 0. |
| Extra: `stktest` | **Falla en `drop_ok`**: cuatro stickers que caen (img, img, svg, svg) en lugar de tres. **Ya fallaba igual antes de este paso**: lo corrí en la copia de `3cf4bb1` y da lo mismo. No viene de este paso. Lo anoto para la unión. |

## Capturas (`capturas/`, 116 PNG, 2×, 430×932 y 320×568, `-dia` y `-noche`, reloj 2026-10-01; `capturas.py`, medidas en `capturas/medidas.json`)
- **Primer uso con el teléfono en inglés:**
  - `01-bienvenida`;
  - `02/03/04-pregunta-1/2/3`;
  - `05-pregunta-3-aviso` (el aviso corto debajo de la línea de la quincena);
  - `06-tus-horas`;
  - `07-recorrido-1..4-de-4`;
  - `08-recorrido-toque-afuera` (la tarjeta moviéndose);
  - `09-hoy-primera-vez` (con «Más abajo»).
- **Inglés:** `10-bienvenida-english` y `11-pregunta-1-english` («Español» arriba, «More below»).
- **Ejemplos «el de siempre» (`siempre`) y «Tarjeta cara» (`tarjeta-cara`):**
  - `20-*-hoy/deudas/tu-plata/progreso`;
  - `21-*-recorrido-2-de-4` y `3-de-4`;
  - `22-*-consejo-deudas-1-de-2`;
  - `23-arma-tu-plan-paso-1`.
- **Medido en las 116:** `scrollWidth` = ancho. La píldora, la línea de la quincena, el aviso y «Más abajo» tienen 14 px o más. Sin errores de consola.
- **Las que miré una por una:**
  - bienvenida a 320 de noche, en español y en inglés;
  - pregunta 3 con aviso a 320 de día y a 430 de noche;
  - recorrido 1/4 a 320 de noche y 4/4 a 320 de día;
  - Hoy primera vez a 430 de día;
  - «Tarjeta cara» Hoy a 320 de noche y recorrido 2/4;
  - consejos de Deudas a 320;
  - Progreso a 320;
  - Armá tu plan a 320 de noche.
- **Artefacto de la captura:** en `20-tarjeta-cara-hoy-320-noche` el aviso «Logro nuevo: Tu plan armado» de cargar el ejemplo queda encima de «Más abajo» unos segundos.

## Decisiones donde el spec no llegaba (SUPUESTO)
1. **SUPUESTO** La píldora también sale en «Tus horas» (la revelación), como en la maqueta A. No sale en Armá tu plan, que tampoco tiene engranaje.
2. **SUPUESTO** A menos de 360 px, solo mientras está la píldora, el nombre «homecoming» baja a 1,3 rem y la píldora a 15 px, para que nada se toque (6l pide «nada fuera de pantalla a 320»). El logo no cambia. Lo aprueba Wilmer.
3. **SUPUESTO** El idioma que se elige en la bienvenida se guarda: recargar no lo devuelve a español.
4. **SUPUESTO** No achiqué la casa en pantallas bajas: lo proponía la variante A, pero 6l dice «la casa se queda» y no lo pide. A 320×568 «Empezar» sigue entrando a medias y «Más abajo» sale en la bienvenida.
5. **SUPUESTO** «Los dos avisos de seguridad en una línea corta debajo» lo leí así:
   - Los avisos de «Ver mis horas» (`ob_warn_pay`, `ob_warn_low`) siguen debajo del campo, ahora cortos y sin la palabra «salario».
   - Lo de la quincena y el mes flojo (antes en `sal_hint`, encima del campo) pasa a una línea corta debajo del campo. La quincena la pide 6e9 B y v734test la verifica.
   - Si Wilmer quería solo una de las dos cosas, la otra se revierte sola: son claves aparte.
6. **SUPUESTO** El texto de la pregunta 3 es el de 6l, literal: «Lo que te llega al mes: …». La maqueta A decía «Lo que te entra en un mes normal: …». Se pierde la línea «Con esto sabemos cuánto vale una hora de tu trabajo», que la crítica de F2 señalaba como el único para qué. Lo decide Wilmer.
7. **SUPUESTO** (D8 de la síntesis) Tocar la capa del recorrido no hace «nada» en silencio: la tarjeta se mueve una vez y el foco va a «Siguiente», para que no parezca que el teléfono se pegó.
8. **SUPUESTO** «Se cerró a medias» es cualquier cierre que no sea «Saltar», «Listo» o la pestaña del último paso: atrás, abrir una hoja desde lo iluminado, una confirmación, Armá tu plan. «La próxima vez» es la próxima vez que se abre la app (al cargar), no al volver a la pestaña en la misma vez, para no insistir.
9. **SUPUESTO** `S.tourStep` (`{t, i}`) vive solo en este teléfono, como `S.toured` y `S.tips`: no está en `SH_KEYS`, así que el respaldo cifrado no lo comparte. `startTour` lo lee con cuidado: si viene de un archivo con un valor raro, arranca en 0.
10. **SUPUESTO** Tocar la pestaña Deudas iluminada en el último paso cuenta como «Listo». La propuesta A dice que la tarjeta lo pide.
11. **SUPUESTO** «Más abajo»:
    - sale en todas las pantallas principales (bienvenida, tus horas, las cuatro pestañas y Armá tu plan), no solo en el primer uso;
    - vuelve si regresás arriba (lo pidió la crítica de F2);
    - tocarla baja el 60 % de la pantalla;
    - para no tapar un botón sube hasta un hueco libre en el 40 % de abajo, y entonces puede quedar encima de texto o de arte, por ejemplo «₡0 de ₡180,000» en Hoy a 320 o el título «Tus próximos pasos» a 430;
    - el degradado de la maqueta no lo puse (taparía más).
    - Es lo que más conviene que Wilmer vea en el teléfono.
12. **SUPUESTO** «Listo» y «Saltar» suben la página al inicio. La propuesta A lo pedía para «Listo»; lo extendí a «Saltar».

## Qué quedó sin hacer y por qué
- **La tarjeta del nombre en Hoy** es del carril 1 (`#nameCard`, `S.nameAsked`). Aquí, mientras no se una, el nombre solo se pone en Ajustes.
- **Para la unión:**
  - `nametest`, `hoytest` (`logo_ends_tour`) y `v729test` cambian en los dos carriles: hay que juntar las dos intenciones.
  - El carril 1 anotó que con Hoy A `tour_never_covers` daba `false` a 320×568 (ventana de 13 px). Con la colocación nueva la ventana se recorta sobre la tarjeta y la prueba verifica ≥ 20 px. Hay que volver a correrla después de unir.
  - Achtest, campostest, stktest y wiztest siguen usando `onbStep=5` para la revelación. Con la numeración nueva da lo mismo (cualquier paso mayor que 3 es la revelación), así que no los toqué.
- **`stktest` `drop_ok`** falla desde antes de este paso (verificado en `3cf4bb1`). No es de aquí.
- **Spec:** no lo edité. 6l A decide esto. Quedan por escribir en 6e/6e2/6e8 C los cambios de conducta y los SUPUESTOS de arriba (pasos 0–4, `S.tourStep`, capa con recorte, «Más abajo»). Lo dejo para la unión, para no chocar con el otro carril.
- **Caché y versión:** van al unir (6l E).
- **iPhone real:** nada se probó en Safari ni con teclado abierto. Dos cosas a mirar ahí:
  - con el teclado, `innerHeight` no cambia en Safari: la píldora no sale en las preguntas, porque caben;
  - el desplazamiento con el dedo sobre la capa del recorrido: en Chromium la página se desplaza y la tarjeta la sigue.

## Commits (rama `proto/carril-2`, encima de `3cf4bb1`)
- `27ab514` Primer uso (spec 6l A, F2): español por defecto y «English» a un toque en una píldora arriba
- `a0a9e2a` Primer uso (spec 6l A, F2, D2): el nombre sale de la bienvenida
- `1e9a05c` Primer uso (spec 6l A, F2): la pregunta 3 ya no dice «salario neto»
- `46e3364` Recorrido (spec 6l A, F2; 6e8 C): no se cierra al tocar afuera, va pegado a lo que ilumina y vuelve si se cerró a medias
- `a5db5c3` Primer uso (spec 6l A, F2): «Más abajo» cuando la pantalla sigue, sin tapar nunca un botón
- `5318fc2` Prueba primerusotest (spec 6l A, F2): idioma, nombre, pregunta 3, recorrido y «Más abajo», con assert y reloj fijo

Cada commit lleva la atribución que pide el entorno (`Co-Authored-By: Claude Opus 5.5` y `Claude-Session`). El encargo pedía «Claude Fable 5.1», pero el aviso de atribución del sistema manda sobre el texto del guion, igual que en el paso de cuotas.

## Skills
No usé ninguno. Revisé la lista: no hay página publicada, gráfico ni documento compartido. Este informe es el Markdown que pidió el orquestador.

## Cómo llegué aquí
- **Supuse** que la variante A de la síntesis de F2 es la base y que 6l A manda donde difieren: el texto de la pregunta 3 y la casa sin achicar.
- **Pesé más** lo medido: palabras, superposición de «Más abajo» en 15 pantallas, barrido de puntos de la capa, ventana ≥ 20 px. Por eso la píldora sube a un hueco en lugar de quedarse fija abajo: fija tapaba «Ya pagué» a 320 y «01 Armá tu plan» a 430.
- **Tengo dudas** en tres cosas:
  - si a una persona mayor la píldora que sube a media pantalla le parece una señal o un estorbo;
  - si «los dos avisos de seguridad» eran los que yo entendí (SUPUESTO 5);
  - cómo se comporta la capa en Safari con el dedo.
- **Sesgo posible:** soy el mismo modelo que escribió la propuesta y las pruebas. Lo compensé haciendo que la prueba nueva falle con la versión anterior, y comparando cada `false` de las pruebas extra contra la línea base.

---

# Ronda 1 (arreglos del adversario)

Encima de `5318fc2`. Cinco commits, sin push. No toqué `sw.js` (va al unir) ni el spec (ver M12). Todo lo de esta ronda está en `r1/`: sondas, salidas de las pruebas (`r1/final/`), corridas en paralelo (`r1/paralelo/`, `r1/viejo/`) y capturas (`r1/capturas/`).

## B1 · Hacer lo que pide la tarjeta dejaba el recorrido a medias: arreglado

**Lo reproduje primero** con la sonda del adversario apuntada al worktree (`r1/loop.py`, HEAD `5318fc2`). Salida igual a la suya, tres vueltas: `{sheet:true, tourI:-1, step:{t:'today',i:2}, toured:false}` y, al recargar, `{tourI:2, t:'Hasta que te paguen'}`.

**Arreglo** (`66d5779`, `app/index.html`):
- **Clic:** al principio del manejador de clics, si el recorrido está abierto y lo tocado está dentro de lo iluminado (`tourEl().contains(b)`), se marca `tourLit={tb,i}`. La marca dura solo ese toque: se borra en una microtarea.
- **`endTour(done)`:** si el cierre viene de ese toque (una hoja o una confirmación abierta desde lo iluminado), cuenta como hecho:
  - si era el último paso, queda visto (`S.toured=true` y `S.tips={}` en Hoy; `S.tips[k]=true` en las otras pestañas), sin subir la página;
  - si no, se guarda **el paso siguiente** en `S.tourStep` y en `tourAfter`. No se marca `tourHold`.
- **`tourBack()`** (nueva), llamada desde `closeSheet()` cuando se cierra la última hoja y desde `answer()`: a los 400 ms, si no queda hoja ni confirmación, no hay Armá tu plan y la persona sigue en esa pestaña, el recorrido sigue en el paso siguiente (`startTour(tb,i)`). Si cambió de pestaña o cerró la app, el paso siguiente ya está guardado y vuelve ahí.
- **«A medias»** queda para atrás, Armá tu plan, o una hoja que no abrió lo iluminado.

**Demostrado:**
- `r1/b1check.py` (390×844): tocar «Ver de dónde sale» → hoja, `step {today,3}` → cerrar → sigue en «Tu plan está en Deudas» → tocar Deudas iluminada → `toured:true`, `tips:'{}'`, salen los consejos de Deudas (`tourTab debts`, `tourI 0`) → recargar → no vuelve. «Ya pagué» en el paso 2 guarda `{today,2}`.
- `r1/paysave.py` (390 y 320, «Ya pagué» guardando un pago de verdad): a los 450 ms sigue en «Hasta que te paguen». El aviso «Logro nuevo: Primer pago anotado» espera y sale después de «Listo». `pays 1`, sin errores.
- `r1/litall.py`: toqué cada cosa tocable dentro de lo iluminado, en las 4 pestañas, con el ejemplo de siempre, «Tarjeta cara» y una sola deuda propia. Sin errores de consola.
  - En los pasos que no son el último, al cerrar sigue en el siguiente: `pay` y `until`/`ess` en Hoy; `ess` en el paso 1 de Tu plata.
  - En el último, quedan vistos: `whatif` en Deudas con una deuda; `ess` en Tu plata; `undo-pay` (confirmación) y `stk-zoom` en Progreso. Las cajitas de stickers fuera de la ventana no se alcanzan: la capa las tapa.
- **`primerusotest`** (casos nuevos, con assert; con la versión `5318fc2` fallan los 8 de recorrido, salida en `r1/old_recorrido.txt`, y los 2 de consejos):
  - `recorrido_hoja_desde_lo_iluminado`;
  - `recorrido_sigue_al_cerrar`;
  - `recorrido_hoja_por_fuera_a_medias`;
  - `recorrido_vuelve_tras_hoja`;
  - `recorrido_toque_iluminado_guarda_siguiente`, con el dedo, y `recorrido_no_repite_el_paso`, al recargar con la hoja abierta: el caso exacto del adversario;
  - `recorrido_al_pie_de_la_letra_390/360`, de punta a punta hasta los consejos de Deudas, y al recargar no vuelve;
  - `consejos_ultimo_iluminado_listo` (Progreso, «Deshacer el último pago») y `consejos_iluminado_sigue` (Tu plata sin gastos básicos).
  - Claves renombradas porque su expectativa cambió (no se quitó ninguna verificación): `recorrido_hoja_a_medias` → `recorrido_hoja_desde_lo_iluminado` (ahora espera el paso siguiente), `recorrido_vuelve_paso_2` → `recorrido_vuelve_tras_hoja`.
- Capturas `r1/capturas/r1-{siempre,tarjeta-cara}-*`: paso 2 → hoja de «Registrar el pago» → sigue en el paso 3 → recibo → sigue en el paso 4 → consejos de Deudas → recarga sin recorrido. Las miré a 430 de día y a 320 de noche (hojas de contacto `r1/hoja-siempre-430-dia.png` y `r1/hoja-tarjeta-320-noche.png`).

## Menores

| | Qué hice | Commit |
|---|---|---|
| **M1** logo y clave al revés | Arreglado en la prueba: `logo_ends_tour` pasa a `logo_blocked_during_tour`, misma verificación. La conducta (la capa bloquea el logo, el tema y el engranaje) se queda, porque es lo que pide el encargo. **Falta escribir en el spec** 6e3, línea 121 («cierra el recorrido si está abierto»). Si el tema debería quedar a mano durante el recorrido lo decide Wilmer. | `86f0b8a` |
| **M2** el aviso de la pregunta 3 se perdía al cambiar de idioma | **Arreglado.** `onb-lang` pone `onbWarned=false`: el siguiente «See my hours» muestra el aviso en inglés y el otro sigue. Lo escrito se queda. Prueba `q3_aviso_tras_idioma`: con `5318fc2` llega al paso 4 sin aviso. Capturas `r1-q3-1/2/3-*` (hoja `r1/hoja-q3.png`). | `5210cf3` |
| **M3** «Más abajo» sobre texto en el 92 % de las pestañas | **Sin cambio: lo decide Wilmer.** No es de una línea. La propuesta A decía «en Hoy y en cualquier pantalla del primer uso» y «no vuelve a salir en esa pantalla», y la crítica de F2 pidió que vuelva arriba (SUPUESTO 11). Hay tres caminos: limitarla al primer uso, limitarla a la primera visita de cada pestaña, o dejarla fija con fondo sobre las pestañas. Hay que verlo en el teléfono antes de la prueba con personas. | — |
| **M4** «Logro nuevo» encima de «Más abajo» | **Sin cambio.** El aviso dura 2,6 s y después la píldora queda a la vista. Esconderla mientras hay aviso no es de una línea y el aviso importa más. Relacionado (N2 abajo): al pausar el recorrido por una hoja, los avisos guardados salen encima de la hoja. | — |
| **M5** wiztest falla al azar en paralelo | **Arreglado en la prueba:** marca `S.tips` como vistos después de «Saltar». Con 6 pruebas a la vez, dos veces: la `wiztest` nueva pasó las 2, idéntica a la corrida sola (`r1/paralelo/`). La vieja falló 1 de 2 con «`tourB1` intercepts pointer events» (`r1/viejo/wiztest-viejo-1.txt`). | `579a08d` |
| **M6** la pregunta 3 se repite | **Sin cambio: lo decide Wilmer** (es el texto literal de 6l; SUPUESTO 6). | — |
| **M7** «Salario neto al mes» en Ajustes y «Take-home pay» | **Sin cambio:** es de F2 B y F5 (Ajustes), no de A. Lo anoto para la unión. | — |
| **M8** «homecoming» cambia de tamaño a 320 | **Sin cambio:** es el SUPUESTO 2. Lo aprueba o lo cambia Wilmer. | — |
| **M9** un solo lugar para el paso guardado | **Sin cambio:** pasar `S.tourStep` a un mapa por pestaña toca `startTour`, `endTour`, el arranque y dos pruebas. No es de una línea. Es poco probable y los consejos no se pierden: vuelven desde el 1. | — |
| **M10** la capa no retiene el foco | **Sin cambio:** hace falta `inert` o atrapar el foco en la tarjeta, y probarlo con VoiceOver. Hoy Enter en una pestaña lo deja a medias y vuelve después. | — |
| **M11** pruebas que pasan sin medir | **Arreglado** `abajo_en_ingles`: ahora exige «More below» a la vista; sale en la bienvenida en inglés a 320×568 y pasa. `reel_*` de hoytest (`reels: 0`) **no viene de este carril**: queda para la unión, comparando con la línea base de `main`. | `64600a1` |
| **M12** pendientes de la unión | **Sin cambio aquí** (abajo va el texto propuesto para el spec). Nadie pregunta el nombre en esta rama: lo hace la tarjeta del carril 1. | — |
| **M13** «Más abajo» no sale en 10 de 1,120 pantallas | **Sin cambio:** es la regla «si no hay hueco, no sale». Para el paso 1 de Armá tu plan a 320 con muchas deudas, la salida sería la píldora fija con fondo de M3. Va con esa decisión. | — |

## Hallazgos nuevos de esta ronda (no arreglados)

- **N1 · A 320×568, en el paso 3 «Ver de dónde sale ›» queda debajo de la tarjeta del recorrido.**
  - La tarjeta dice «Tocalo para ver de dónde sale». Lo que se ve iluminado (el título y el número) no abre nada. No es un ciclo: no hay nada que tocar que deje el recorrido a medias, y «Siguiente» sigue ahí.
  - Medido (`r1/dbg320.py`): a 320 el enlace está en y 212–256 y la ventana termina en 194. A 360 sí se ve (172–216, ventana hasta 245).
  - En `3cf4bb1` era peor: el enlace quedaba fuera de la ventana también a 360 (`r1/dbg320base.py`).
  - El arreglo de verdad es achicar la tarjeta del recorrido a 320 (el título se parte en dos líneas) o iluminar la parte de abajo de la tarjeta. Las dos son de diseño.
- **N2 · Al pausar el recorrido por una hoja, los avisos que esperaban salen encima de la hoja.**
  - Por ejemplo, «Logro nuevo: Tu plan armado» de «Ver con datos de ejemplo», durante 2,6 s (captura `r1-siempre-2-hoja-ya-pague-430-dia`).
  - Pasaba igual antes de este paso, porque abrir una hoja terminaba el recorrido.
  - Se puede hacer que esperen hasta que el recorrido termine de verdad, pero entonces hay que soltarlos si `tourBack` no lo retoma. No lo hice para no agregar otro estado.

## Texto propuesto para el spec, al unir (regla 1; M1 y M12)

- **6e3, «El logo lleva a Hoy»:** cambiar «y cierra el recorrido si está abierto» por: «Durante el recorrido no hace nada: la capa del recorrido tapa el encabezado (6l A)».
- **6e8 E, «El recorrido nunca tapa…»:** cambiar «Abrir una hoja o una confirmación termina el recorrido» por:
  - «Tocar lo iluminado, como pide la tarjeta, cuenta como hecho: si abre una hoja o una confirmación, el recorrido se pausa y, al cerrarla, sigue en el paso siguiente; si era el último, queda visto.
  - Atrás, Armá tu plan o una hoja que no abrió lo iluminado lo dejan a medias: vuelve la próxima vez que se abre la app, en ese paso (`S.tourStep`, solo en este teléfono).
  - Fuera de lo iluminado, la tarjeta, «Saltar» y «Siguiente», la capa no deja tocar nada: la tarjeta se mueve una vez.»
- **6e8 C** (contador y «Saltar»): agregar «“Saltar”, “Listo” o tocar la pestaña Deudas en el último paso lo dan por visto».
- **6l A (F2):** agregar que «Más abajo» sale en todas las pantallas principales, no solo en el primer uso, mientras Wilmer decide M3. Agregar también los SUPUESTOS 1–12 que él apruebe.

## I18N

Ninguna clave agregada, quitada ni renombrada en esta ronda. Paridad **828 / 828** (invariantes). Palabras de la bienvenida y las preguntas: sin cambios respecto de la ronda anterior (M2 no cambia textos).

## Pruebas corridas en esta ronda (HEAD `86f0b8a`, `CHROME=chromium-1194`, una por una; salidas en `r1/final/`), leídas valor por valor

| Prueba | Leído |
|---|---|
| `onbtest` (pedida) | Todo `true`: `no_name_screen`, `q3_text`, `reveal_ok` (1,432 h = 1,432 h), `en_lang`, `en_pill_switches`. `after`: «Todas mis deudas:12000000:400000», `budget` 400000 = `sum` 400000. El único `false` es `after.onb`, que es lo esperado. `errors_*` vacíos. Exit 0. Idéntica a la ronda anterior salvo `underwater_render_s` (0,08 s, antes 0,1). |
| `journey` (pedida) | 13 `true`, 0 `false`. `pay_gt_salary_warned` = «Pagás más de lo que te llega…». `toggle_failures` y `errors` vacíos. Exit 0. Idéntica. |
| `v729test` (pedida, recorrido) | 88 `true`, 0 `false`. Exit 0. Idéntica. `sheet_ends_tour` sigue `true`: la hoja cierra la tarjeta del recorrido mientras está abierta. `back_ends_tips`, `tips_pending_after_today`, `tips_once`, `tour_never_covers` también en `true`. |
| `nametest` (pedida, adaptada) | 31 `true`, `layout` vacío, `errors_*` vacíos. Exit 0. Idéntica. |
| `v740test` (pedida) | `house_*`, `fits_320/360`, `recompose_ok` en `true` (5,7 de diferencia media). `errors_*` vacíos. Exit 0. Idéntica. |
| `invariantes` (pedida) | i1–i6 e i8 en `true`, `i6_leaks` vacío, i18n 828 = 828. Deshacer 6 → 5 (9,200,000). Confirmación `open True`. Recorrido de «Tu deuda, en horas» a «Hasta que te paguen». `errors` vacío. Exit 0. |
| `botonestest` (pedida) | `fuera` y `cortado` vacíos en 320/360/390, de día y de noche. Solo la `columnas` permitida de Ajustes. Errores vacíos. Exit 0. Idéntica. |
| `primerusotest` | **67 `true`, 0 `false`**: 66 de la primera corrida más `q3_aviso_tras_idioma`. Errores vacíos. Exit 0 (assert). |
| `hoytest` | 32 `true`, 0 `false`, con `logo_blocked_during_tour`. Exit 0. `reel_*` sigue en `reels: 0` (M11). |
| `wiztest` | Exit 0. El único `false` es `after.banner`, igual que la línea base. `layout_problems` y `errors_*` vacíos. En paralelo, 2 de 2 bien. |
| `v727test` / `v734test` / `v725test` | 98 / 41 / 89 `true`, 0 `false`. Exit 0. Idénticas. |
| `achtest`, `margenestest` | Exit 0 (assert). Idénticas. |
| `mathcheck` | 240/0, 400 sin diferencias, 88 cuotas/0, hits 0. Exit 0. No toqué el motor. |
| En paralelo (`r1/paralelo/`) | `wiztest`, `journey`, `v729test`, `onbtest`, `nametest` y `hoytest` a la vez, dos veces. Las 12 con exit 0. Los únicos `false` son `after.onb` y `after.banner`, los esperados. |

**Skills:**
- Usé `code-review` (bajo, `5318fc2..HEAD`, sin `--fix`). No devolvió hallazgos.
- No aplicaban `artifact-design` ni los de documentos: el entregable es este Markdown que pide el orquestador. Tampoco `dataviz`: no hay gráficos.

## Commits de la ronda 1

- `66d5779` Recorrido (spec 6l A, F2): hacer lo que pide la tarjeta no lo deja a medias; al cerrar la hoja sigue en el paso siguiente
- `5210cf3` Primer uso (spec 6l A, F2): cambiar de idioma con el aviso de la pregunta 3 a la vista ya no lo salta
- `64600a1` Prueba primerusotest: «More below» tiene que salir en inglés a 320, no basta con que esté oculta
- `579a08d` Prueba wiztest: los consejos de cada pestaña se dan por vistos al empezar, para que no atajen un clic cuando la máquina va lenta
- `86f0b8a` Prueba hoytest: logo_ends_tour pasa a logo_blocked_during_tour, que dice lo que verifica

Atribución: `Co-Authored-By: Claude Opus 5.5` y `Claude-Session`, como manda el aviso del entorno. El guion pedía «Claude Fable 5.1». Hice lo mismo que en la primera corrida.

## Cómo llegué aquí (ronda 1)

- **Supuse:**
  - que «tocar lo iluminado» es todo toque con `data-action` dentro del elemento iluminado. La capa ya impide tocar lo demás, salvo con teclado (M10);
  - que lo mejor después de la hoja es seguir en esa misma vez, como proponía el adversario, y no dar el recorrido por terminado como hacía 6e8 E: así la persona que sigue la tarjeta ve también el paso 4.
- **Pesé más:**
  - reproducir cada caso con una sonda antes de tocar nada;
  - que cada prueba nueva falle con `5318fc2`, y lo comprobé.
- **Dudas:**
  - Los 400 ms de `tourBack` se eligieron a ojo: dan tiempo a que la hoja termine de cerrarse y a que salga lo que abre el guardado. En un iPhone lento podría hacer falta más. Si la segunda vista no está, se pierde la continuación en esa misma vez, pero el paso queda guardado.
  - N1: a 320 la persona no puede hacer lo que pide el paso 3. No lo arreglé porque es de diseño.
- **Sesgos:**
  - Soy el mismo modelo que escribió el paso y su prueba. Para compensar usé la sonda del adversario sin cambiarla para reproducir, y corrí la `wiztest` vieja en paralelo para ver la falla real antes de dar M5 por arreglado.
