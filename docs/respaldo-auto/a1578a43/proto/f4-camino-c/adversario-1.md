# Adversario · Camino C («Te sugiero… ¿dale?») + D3-A sin apodos

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, commits `95aaa4c` y `22536ed` sobre `49fab52`. Solo probé y escribí; no toqué código ni hice commits.

## Veredicto
**Un hallazgo bloqueante** (una frase falsa en plata en un caso real: el mismo primer blanco con órdenes que divergen después). Lo demás está bien: el spec 6l (F4 Camino C y D3-A) está construido punto por punto, la matemática cuadra entre el paso 4, Deudas y el motor, `esc()` está en todo nombre, no hay lookbehind, nada bajo 14 px, paridad I18N 776/776, sin errores de consola, y ninguna prueba quedó debilitada.

## 1. Spec 6l contra el diff (punto por punto)
| Pide el spec | Estado |
|---|---|
| Título «Te sugiero empezar por {name}» | Está (`wz4_sug_h`). |
| Porqué en plata y comparado («Te ahorra ₡… frente a empezar por la más pequeña») | Está (`wz4_why_aval`, cards: «Te ahorra ₡405,021 de intereses frente a empezar por la más pequeña»). **Falla en un caso** (hallazgo B1). |
| Botón «Dale, por esa» | Está (`wz4_go`). |
| Fila-puerta «Mejor empezar por {otra} ›» | Está (`door('wiz-pick')`, 44 px, azul, flecha). Cambia la deuda de arriba y se confirma con el botón (SUPUESTO 1 del constructor; razonable: un botón, un sí). |
| Estado «casi igual» («Da casi igual por cuál empecés. Te sugiero {name}, la más pequeña: la ves en cero antes.») | Está, con texto distinto al literal: «Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}.» bajo el título «Te sugiero empezar por {name}» (SUPUESTO 3). Reproducido: diff ₡1,673, 0 horas → ese texto. Umbral: menos de una hora de trabajo (sin salario, menos de ₡1,000). |
| La más pequeña también es la más barata, sin inventar ahorro | Está y es alcanzable: busqué casos al azar con el motor (3 de 4000) y sale «Es la más pequeña y además te ahorra ₡51,975 de intereses frente a empezar por la más cara»; al cambiar a la cara: «Aun así, empezar por la más pequeña te ahorraría ₡51,975». Correcto. |
| Mismo orden por los dos lados (El de siempre) | «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.», sin fila-puerta. Correcto, no inventa ahorro. |
| 6e7 A: al revisar arranca el tuyo, botón «Seguir con {el tuyo}», la sugerencia a la fila-puerta | Está. Probado con `split` y `S.method='avalanche'`: paso 4 arranca con `data-pick=avalanche`, «Tu plan empieza por Tarjeta», «Seguir con Tarjeta», y al terminar `S.method` sigue `avalanche`. Con `small` y avalancha: la sugerida (Celular a cuotas) baja a la fila-puerta con «Es la que te sugiero». |
| Con una deuda no sale (6g) | Está: del paso 3 pasa al 5 (`[5, false]`). |
| Regla de 40 horas sigue en el motor | `recA=hourly()>0&&dh>=40` sin cambios; `simulate`, `rank`, `mins` sin cambios; `mathcheck` 0 mismatches. |
| D3-A: «bola de nieve», «avalancha», «camino», «Orden de ataque» fuera de pantalla (ES y EN) | Está. Grep de I18N: solo quedan «camino» de recorrido (`eb_way` «Cuánto del camino llevás», `prog_paid` «% del camino», `achh_extra5`, `extra_tip`, `tip25`), que el spec conserva. En EN no queda `path`, `snowball`, `avalanche` ni `attack`. Pestañas Hoy, Deudas, Tu plata, Progreso y Ajustes revisadas en vivo: solo los «camino» de Progreso. |
| Una sola hoja «¿Cuál me conviene?», dos tamaños de letra, una línea por orden + ejemplo con números redondos + «Te sugiero…» con la regla en plata | Está (`shWhy`): tamaños 1.375rem/1.0625rem (2), ejemplo literal del spec, regla «si te ahorra ₡277,457 o más (una semana de trabajo)»; sin salario, en horas. |
| Máximo 70 palabras | **Al límite y depende de cómo se cuente** (ver M1). |
| En Deudas, fila-puerta «¿Por qué este orden? ›» que abre la misma hoja | Está, después de la comparación; el rótulo de los chips pasa a «Cuál va primero». |
| Nombres internos (`snowball`/`avalanche`, `rank`) no cambian | Correcto. |

Palabras del paso 4 (texto visible, mi conteo, 430 px): cards nuevo 30, cards revisar 38, base 27, small 33, split 33 (el constructor contó 52/59/40 con otro criterio; en los dos la caída frente a 178 es clara).

## 2. Pruebas que corrí (CHROME=chromium-1194), leídas valor por valor
Salidas en `adv/t-*.txt`.
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0`, exit 0. |
| `invariantes.py` | i1–i8 `true`, i18n 776/776 `ok true`, undo ok, confirm cancel `open true`, tour ok, `errors []`, exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames true`, `recommended snowball`; `result_rows_sum 260000 == result_budget`; `layout_problems []`; `errors_390/360/320 []`. Único `false`: `after.banner` (el aviso desaparece al armar el plan; viene de antes). |
| `v727test.py` | 0 `false`: `cards_recommends_avalanche`, `pick_highlights_card`, `pick_swaps_back`, `method_sheet` (`method_sheet_words 70`), `method_sheet_keeps_pick`, `choose_goes_step5`, `tie_without_badge`, `small_recommends_snowball`, `step4_pick_follows_rec`, `step4_tap_is_kept`, `step4_keyboard_selects`, `method_sheet_matches_plan` `true`; todos los `errors_* []`. |
| `v729test.py` | 0 `false`: `rec_says_pagar`, `aval_sheet_calc_light/dark`, `snow_sheet_domino_light/dark` `true`; `errors_* []`. |
| `botonestest.py` | 320/360/390 × día/noche: `fuera []`, `cortado []` en todo (incluye `wiz:4`); la única `columnas` es la permitida de Ajustes (`on|>seg`, Español/Claro); `*-errores []`. |

### ¿Debilitó pruebas el constructor? (git diff de `pruebas/`)
No. Ningún `assert` ni caso borrado. Lo que cambió: `wiztest` `method_screen` deja de buscar los dos intereses y plazos (ya no se muestran) y verifica diferencia en plata, deuda sugerida, «Te sugiero», fila-puerta y sin apodos; `v727test` lee `data-sug`/`data-pick`, agrega `pick_swaps_back`, `method_sheet_words` y el límite de 70 y 2 tamaños; `v729test` `snow_sheet_domino_*` pasa a verificar la hoja única (calculadora, sin apodos); `botonestest` `PERMITIDO` queda más estricto (quita la excepción de «Bola de nieve · Avalancha»). Un detalle: `pick_highlights_card` antes verificaba que tocar no moviera la página (`y==y0`) y ahora verifica `y==0` (la fila-puerta vuelve a pintar con fundido y sube arriba); es la conducta nueva, no una debilitación.

## 3. Intentos de romperlo (Playwright, `adv/adv.py`, resultados en `adv/adv.json`)
- **320 de noche**, cards nuevo y revisar, base, small, split, house, tight: nada fuera de pantalla (`over []`, `docW 320`), nada bajo 14 px en `.wz-sug` ni en la hoja (`small []`). Capturas `adv-paso4-*-320-dark.png`, `adv-hoja-paso4-320-dark.png`, `adv-deudas-plan-320-dark.png`.
- **Números**: el monto del porqué del paso 4 es el mismo que el `cmp_aval_saves` de Deudas y que `|Sn.interest−A.interest|` del motor en cards (₡405,021), small (₡27,802), split (₡95,651), house (₡174,351), tight (₡8,128); base: ₡0 y «Elegí cualquiera» en Deudas. Hoja: ₡277,457 = 40 × 1,200,000/173.
- **Una sola deuda**: salta al paso 5. **Sin salario y sin gastos básicos**: sugiere la pequeña (regla del motor), el porqué no habla de semanas, la hoja usa `why_rule_nosal`; al revisar con avalancha dice «Tu plan empieza por Tarjeta principal / Seguir con…». 
- **Nombres largos y con HTML** (`<b id="xss">…`, `<img onerror>`): se ven como texto en título, botón, filas-puerta y hoja; `window.__x` no se ejecuta; a 320 nada se sale (captura `adv-paso4-nombres-largos-320-light.png`).
- **Inglés**: paso 4 (nuevo y revisar), hoja y Deudas sin `snowball/avalanche/path/attack`; textos coherentes (`adv-paso4-cards-nuevo-430-light-en.png`, `adv-hoja-430-light-en.png`).
- **Teclado**: cubierto por `step4_keyboard_selects` (la fila-puerta es `<button>`).
- Sin errores de consola en ninguna corrida.

## 4. Hallazgos

### BLOQUEA
**B1 · Cuando las dos órdenes empiezan por la misma deuda pero divergen después, el porqué dice algo falso.**
Datos: `Tarjeta chica` ₡200,000 al 40 % (mín 12,000), `Préstamo mediano` ₡900,000 al 30 % (mín 30,000), `Préstamo grande` ₡600,000 al 12 % (mín 20,000), pago ₡150,000, salario 1,200,000. `rank` pequeña = [0,2,1], cara = [0,1,2]; diferencia real ₡53,990 (8 horas). La Tarjeta chica es a la vez la más pequeña y la más cara.
- Plan sin armar (sugiere la pequeña): «Es la más pequeña: la ves en cero en 3 meses. **Empezar por la más cara te ahorraría ₡53,990**» — pero «la más cara» es la misma Tarjeta chica; el ahorro viene de la segunda deuda, no de empezar por otra.
- Tocando la fila-puerta (orden caro): «Es la que cobra más intereses (40 % al año). **Te ahorra ₡53,990 de intereses frente a empezar por la más pequeña**» — la más pequeña es ella misma. Falso.
- La fila-puerta sí lo resuelve («Después de Tarjeta chica, mejor seguir por Préstamo grande ›», SUPUESTO 4 del constructor), pero el porqué no se adaptó, y el subtítulo «Es la que te sugiero» bajo esa fila se lee como si Préstamo grande fuera la sugerida para empezar.
Por qué bloquea: es una afirmación de plata que contradice lo que la persona ve (CLAUDE.md regla 10, «sin inventar» del spec 6l). No es un caso raro: pasa siempre que la deuda más pequeña tenga la tasa más alta y haya tres o más deudas con el resto en otro orden.
Cómo arreglar (sugerencia): en `wizWhy`, cuando `wizTarget(other)===me`, usar frases propias con `{next}` («Te ahorra {amount} de intereses frente a seguir por {next}» / «Seguir por la más cara después te ahorraría {amount}») y un subtítulo distinto para la fila «Después de…» («Es el orden que te sugiero»). Claves nuevas ES y EN; actualizar `v727test` con un caso.
Evidencia: `adv-paso4-mismo-primero-430-light.png`, `adv-paso4-mismo-primero-swap-430-light.png`; `adv/adv.json` → `same_first_diverge*`.

### MENOR
- **M1 · Las 70 palabras de la hoja.** Con el ejemplo cards, la explicación visible tiene 73 palabras en ES y 72 en EN; da 70/69 solo contando el nombre de la deuda («Préstamo de la cooperativa») como una palabra; con título y «Entendido» son 77/79. El spec dice «Máximo 70 palabras en total». Decisión de Wilmer sobre cómo se cuenta; si cuenta todo, hay que recortar (candidata: «Con tus deudas, empieza por {deuda}.», 6 palabras, aunque `method_sheet_matches_plan` la verifica).
- **M2 · «Casi igual»** no usa el literal del spec («Te sugiero {name}, la más pequeña: la ves en cero antes»): queda «Es la más pequeña: la ves en cero en {m}» bajo el título. Razonable (evita repetir); que Wilmer lo vea.
- **M3 · Deudas:** `cmp_aval_saves` sigue diciendo «(58 horas)» y la fila de cada deuda sus horas; es D2-A del carril 1, no de este paso. Lo anoto para la unión.
- **M4 · Tocar la fila-puerta sube la página arriba** (re-render con fundido). A 320×568 la pantalla mide 697 px y la fila queda a 509 px, visible; no molesta hoy, pero si el paso 4 crece habrá salto.
- **M5 · Capturas del constructor y mías** traen el aviso «Logro nuevo» porque el guion cambia `planDone`; no es de la pantalla.

## 5. Capturas (2×)
`adv-paso4-cards-nuevo-{430,320}-{light,dark}.png`, `adv-paso4-cards-revisar-*`, `adv-paso4-{base,small,split,house,tight}-nuevo-*`, `adv-paso4-{small,split,house,tight}-revisar-320-dark.png`, `adv-hoja-paso4-*`, `adv-hoja-deudas-*`, `adv-deudas-plan-*`, `adv-paso4-nombres-largos-320-light.png`, `adv-paso4-mismo-primero-430-light.png`, `adv-paso4-mismo-primero-swap-430-light.png`, `adv-paso4-cards-nuevo-430-light-en.png`, `adv-hoja-430-light-en.png`. Las miré: el título de dos o tres líneas, el botón y las filas-puerta caben a 320 de noche; la hoja se lee en dos tamaños; en Deudas la fila «¿Por qué este orden? ›» queda bajo la comparación.

Skills: ninguno aplicaba (revisión adversarial con Playwright e informe en Markdown para el orquestador; `code-review` lo corre la unión 6l E).
