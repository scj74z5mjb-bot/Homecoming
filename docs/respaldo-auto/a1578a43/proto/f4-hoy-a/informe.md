# F4 · Hoy A (primero el pago) + puerta a «Me cayó plata extra» + el nombre al llegar a Hoy — informe

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`. Sin push. Esta es la **segunda pasada** del paso (el workflow se volvió a correr con «Try again»).

## Cómo encontré la rama

El paso ya estaba construido en esta rama desde la primera corrida: `cf5fc49` … `c8cb991` (11 commits, dos rondas de adversario; su informe quedó en `informe-pasada1.md` y los del adversario en `adversario.md` y `adversario-2.md`). Después, la segunda corrida del paso anterior (F3 · nombres) hizo dos rondas más **encima** (`f98b841` … `ce94ed4`). No lo recreé: verifiqué todo contra el spec 6l sobre `ce94ed4`, corrí la línea base (todas las pruebas de mi lista pasaban ahí) y arreglé lo que faltaba o había quedado viejo. Siete commits nuevos (dos se anulan entre sí: una prueba de CSS y su reversión).

## Spec 6l, punto por punto (HEAD final `19ff832`)

| Pide el spec (6l A F4 · Hoy A, B.2 a, F2 · D2 en Hoy) | Estado | Dónde |
|---|---|---|
| Lo grande es el pago que sigue: monto, nombre, «toca pagar el 22» | Está | `vToday()`: `.focus-card` con `.big` = `money(next.amount)`, `esc(next.d.name)`, `focus_body` «Toca pagar el {day}.» |
| Un solo botón «Ya pagué» | Está, y sigue a la vista después de pagar (ronda 1 de la pasada 1) | `paid_btn`, `data-action="pay"` |
| Rótulo «Tu próximo pago» | Está | `eb_next` |
| Fila-puerta «¿Te cayó plata extra? ›» siempre visible mientras haya deuda | Está; con todo en cero desaparece | `#extraCard`, `extra_door`, abre `shExtra()` |
| Horas y «Te quedan ₡X hasta el 15» en dos tarjetas chicas con puerta | Está | `#hoursCard` («Ver deuda por deuda ›» → `shTotal()`), `#untilCard` («Ver de dónde sale ›» → `shUntil()`) |
| «Te quedan» con sus dos estados: «No alcanza por ₡X» y «Agregá tus gastos básicos» | Está. **Pasada 2:** el segundo estado ahora dice «Anotá lo básico para ver cuánto te queda.» (la misma frase que Tu plata; antes «Falta anotar lo básico.») | `r_h_short`, `until_need_ess` + puerta `until_add_ess` |
| Lista del mes a un toque («Ver los 4 pagos del mes ›»); con una deuda, sin puerta a la lista | Está; con una deuda la tarjeta lleva «Recordármelo en el calendario ›» (SUPUESTO 1) | `focus_list` → `shMonth()`; `rem_btn_one` |
| La lista del mes sigue saliendo del motor | Está | `shMonth()` pinta `monthPayments()` sin tocarla |
| «Tus próximos pasos» solo cuando falta algo y con un paso | Está | `stepsHTML()` con `slice(0,1)`; el paso «pay» salió de `stepsList()` |
| Puerta única: 17 px azul, flecha, 44 px, se toca la fila | Está: 4 puertas × 44 px en los 32 contextos de Hoy medidos (48 y 67 px cuando el texto da dos renglones a 320) | `.puerta` (un `<button>` a lo ancho) |
| Números que cuadran con Tu plata y el recibo | Está: `v734test` `today_same_number` true | `freeCash()` en las tres |
| ¿Y si…? dice dónde está «Me cayó plata extra» | Está | `wi_extra_how` |
| (F2 · D2) Tarjeta chica «¿Cómo te gustaría que te llame?», opcional, con «Ahora no», la primera vez que se llega a Hoy sin nombre; `S.nameAsked` no la repite; Hoy se titula «Hola» | Está. **Pasada 2:** ahora sí es chica (211 px a 320, antes ~366–400) | `#nameCard`, `name-save`, `name-later` |
| No quitar la pregunta de la bienvenida (es del carril 2) | Respetado: `renderOnb()` sin tocar | — |

## Qué cambié en esta pasada (por archivo y función)

`app/index.html`:

1. **`vToday()` · tarjeta del nombre** (`e965433`): la pregunta pasa a ser la `<label for="hName">` del campo; se quitan la línea de ayuda (`ob_name_hint`) y la etiqueta «Nombre o apodo» (`ob_name_label`) que repetían lo mismo (las dos claves siguen en uso en la bienvenida). `enterkeyhint="done"`. CSS: `#nameCard label{margin:0 0 10px;font-weight:650}` y `#nameCard .btnrow .btn{min-width:0}` para que «Listo» y «Ahora no» vayan lado a lado a 320. Medido: 366 px → 211 px a 320; a 430, con la tarjeta del nombre arriba, el pago grande y «Ya pagué» ya entran en la primera pantalla.
2. **`vToday()` · «Hasta que te paguen» sin lo básico** (`9bda5dc`): `.dato` usa `until_need_ess` («Anotá lo básico para ver cuánto te queda.»), la misma frase que la tarjeta de Tu plata en ese estado; la puerta sigue siendo «Anotar lo básico ›» (abre `shEss()`). Se borra `until_missing` (ES y EN).
3. **`vDebts()` · Tu plan, «Cuánto va a cada deuda»**:
   - `plan_split_left` (`aca45ec`): decía «podés anotarlos con «Me cayó plata extra»», un nombre que Hoy ya no muestra; ahora dice «podés anotarlos en Hoy, con «¿Te cayó plata extra?»». Es el mismo arreglo que ¿Y si…? (ABANICO, «chocan» 4).
   - `plan_split_sum` (`9543ee4`): decía «Es la misma lista de «Pagos de este mes» en Hoy», que con Hoy A ya no está a la vista; ahora «Es la misma lista que abrís en Hoy con «Ver los {n} pagos del mes».», con `n:split.length` en `t()`. Si la lista tuviera una sola fila (Hoy no muestra esa puerta), `splitKey` elige `plan_split_sum_one` («Suman {total}, tu pago del mes.»).
4. **I18N `until_left`** (`19ff832`): «hasta el {payday}» con espacios que no se parten (`\u00a0` en el texto del diccionario), ES y EN («until the 15th»). A 430 ya no queda «24» solo en la segunda línea; a 320 y 360 sigue en dos líneas (`p2/until-todas.png`, 18 casos).
5. **Probé y revertí** `text-wrap: balance` en `.dato` (`762458e` → `ab01c7b`): con el dibujo flotando a la derecha, a 320 partía «No / alcanza por ₡43,000». Lo vi en las capturas, no en las pruebas.

`pruebas/` (ningún assert ni caso quitado; lo único que cambia de lo que esperaban está anotado):
- `nametest.py`: `hoy_name_card` lee la `label[for=hName]` en vez del `<strong>` (misma verificación del texto); nuevo `hoy_name_card_small_320` / `_ok` (a 320 los dos botones en la misma fila, dentro de la tarjeta, alto ≤ 240, sin desborde).
- `hoytest.py`: nuevo `until_no_ess_same_as_tu_plata` / `until_no_ess_ok` (sin lo básico, Hoy y Tu plata dicen la misma frase y la puerta abre la hoja de lo básico).
- `v725test.py`: nuevos `split_left_says_where` (la frase nombra «¿Te cayó plata extra?» y esa puerta existe en Hoy con los mismos datos) y `split_sum_names_door` (la frase nombra «Ver los 3 pagos del mes» y la puerta de Hoy dice lo mismo).
- `v727test.py`: `payday_real_end` normaliza los espacios que no se parten antes de buscar «hasta el 30» (verifica lo mismo).
- **Las cinco verificaciones nuevas fallan en `ce94ed4` y pasan ahora** (`p2/nuevas-sobre-base/`: `hoy_name_card_small_320` h 366, fila false; `until_no_ess` «Falta anotar lo básico.» ≠ Tu plata; `split_left_says_where` y `split_sum_names_door` false).

## Qué hace el paso entero (pasada 1, verificado de nuevo en esta)

Resumen; el detalle está en `informe-pasada1.md`.
- **`vToday()`** reescrita: tarjeta grande del pago con un «Ya pagué» y la puerta a la lista del mes (o al recordatorio con una deuda); estado «Todo lo de este mes está pagado» con la misma puerta; `#extraCard`; `#hoursCard` (dato en horas con carrete, «₡X · a ₡Y la hora de trabajo», nota del interés supuesto si aplica, «Horas a casa», puerta a `shTotal()`); `#untilCard` con sus tres estados; `stepsHTML()`; la frase del día debajo cuando `justPaid`.
- **`shMonth()`** nueva: «Pagos de este mes» en hoja, filas de `monthPayments()`, «Ya pagué» por fila, recordatorios; se registra en la pila de hojas (`{k:'month'}`) para volver a ella después de pagar.
- **`stepsList()`** sin el paso «pay»; **`stepsHTML()`** con un paso.
- **Despachador**: `month`, `name-save`, `name-later`; `settings-save` marca `nameAsked`; `loadDemo()` conserva `nameAsked`; la fila «Pagá tus deudas» de Tu plata abre la hoja del mes en Hoy (`data-sheet="month"`).
- **`TIPS.today`**: el paso 2 del recorrido usa `.focus-card` de respaldo.
- **CSS**: `.puerta`, `.card.fila`, `.focus-card .big/.linea/.btn.wide`, `.dato`, `#hoursCard`, `#nameCard`.

## Claves de I18N (ES y EN)

Paridad: 797 / 797 (`invariantes.py`, `ok: true`).

**Esta pasada:**

| clave | cambio | ES | EN |
|---|---|---|---|
| `until_missing` | **borrada** (sin uso) | ~~Falta anotar lo básico.~~ | ~~Essentials not added yet.~~ |
| `until_need_ess` | sin cambio de texto; ahora también en Hoy | Anotá lo básico para ver cuánto te queda. | Add your essentials to see what you have left. |
| `plan_split_left` | cambiada | …los otros {rest} de tu pago del mes podés anotarlos **en Hoy, con «¿Te cayó plata extra?»**. | …you can log the other {rest} of your monthly payment **on Today, with “Did extra money come in?”**. |
| `plan_split_sum` | cambiada (usa `{n}`) | Suman {total}, tu pago del mes. **Es la misma lista que abrís en Hoy con «Ver los {n} pagos del mes».** | They add up to {total}, your monthly payment. **It is the same list you open on Today with “See the {n} payments this month”.** |
| `plan_split_sum_one` | **nueva** | Suman {total}, tu pago del mes. | They add up to {total}, your monthly payment. |
| `wi_extra_how` | solo EN | (igual) | If that money comes in, log it **on** Today, … (antes «in Today») |
| `until_left` | espacios que no se parten | Te quedan {amount} hasta␣el␣{payday} | You have {amount} left until␣the␣{payday} |

**Pasada 1 (siguen así):** `eb_next` «Tu próximo pago» / «Your next payment»; `focus_body` «Toca pagar el {day}.» / «Due on the {day}.»; nuevas `focus_list`, `focus_list_paid1`, `focus_list_paid`, `extra_door` «¿Te cayó plata extra?» / «Did extra money come in?», `hours_open`, `until_left`, `rem_btn_one`, `name_ok` «Listo» / «Done», `name_later` «Ahora no» / «Not now»; cambiadas `eb_hours`, `until_open`, `ct_today3_b`, `wi_extra_how`; borradas `ns_pay_b`, `ns_pay_done`, `extra_btn`. (F3, después, cambió `ct_today3_b`/`ct_today3n_b` a «tu día de pago»; está bien así.)

## Pruebas (Chromium 1194, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

Línea base en `ce94ed4` (`p2/antes/`): hoytest 39 true / 0 false, v734test 41/0, v725test 98/0, journey 12/0, invariantes i1–i8 true y 797/797, nametest 29/0, botonestest sin fuera ni cortado; errores de consola [] en todas. Todo pasaba antes de tocar nada.

Final en `19ff832` (`logs-final2/`):

| prueba | resultado leído |
|---|---|
| `hoytest.py` | 40 true / 0 false, exit 0. `orden` H1 · lead · how · focus-card · extraCard · hoursCard · untilCard; `cards_order`, `month_list_in_sheet`, `after_pay_focus_shows_next`, `after_pay_tab_back_still_next`, `steps_after_cards_one_step` true; **nuevo** `until_no_ess_same_as_tu_plata` {hoy: «Anotá lo básico para ver cuánto te queda.», plata: la misma} y `until_no_ess_ok` true; carretes alineados (reels 0, fila 0) de día y de noche; `tour_until_says_payday`, `settings_says_your_payday` true; errores [] en los 8 contextos |
| `v734test.py` | 41 true / 0 false, exit 0. `today_same_number` true (Hoy = Tu plata = recibo), `left_equals_freecash`, `receipt_same_number`, `debts_row_goes_to_today` true; `no_overflow_320_dark` true; errores [] en los 7 contextos |
| `v725test.py` | 100 true / 0 false, exit 0 (98 de la base + 2 nuevas: `split_left_says_where`, `split_sum_names_door`); `inv1_ok` true (la lista del mes suma el pago del mes en los 7 escenarios); horas iguales en Hoy, tarrito y piso (132); errores [] en los 17 contextos |
| `journey.py` | 12 true / 0 false, exit 0. `reminder_button` true; .ics 3 eventos, 5 alarmas, líneas ≤ 73 octetos; `toggle_failures` []; `errors` [] |
| `invariantes.py` | exit 0. i1–i6 e i8 true, `i6_leaks` []; i18n es 797 / en 797 `ok: true`; deshacer ok (6 → 5, saldo 9,200,000); confirmación {open: True, still: 3}; recorrido «Tu deuda, en horas de trabajo» → «Hasta que te paguen», `hidden` False; errores [] |
| `nametest.py` | 32 líneas true / 0 false, exit 0 (29 de la base + `hoy_name_card_small_320_ok` + `fila` y `dentro` del diccionario de medidas). `hoy_name_card_small_320` {h: 211, fila: true, dentro: true, ancho: 320}; `hoy_name_card_saves` (Enter guarda «<i>Ana</i>» como texto, sin inyectar), `hoy_name_later_hides`, `hoy_name_later_sticks` true; `layout` []; errores [] |
| `botonestest.py` | exit 0. 320/360/390 × día/noche × 4 pestañas, 15 hojas y Armá tu plan: `fuera` [] y `cortado` [] en todo; **Hoy no aparece en la lista** (no tiene nada que reportar a ninguna medida, incluida 320); `columnas` solo los dos controles permitidos de Ajustes y «Bola de nieve» / «Avalancha» a 390 en Deudas (de antes; D3-A, carril 2); errores [] |
| `v710.py` (extra) | exit 0. `extra_button_on_focus`, `extra_lowers_balance`, `extra_not_monthly`, `extra_flag`, `done_state_extra`, `next_step_honest` true; vista previa «Bajan ₡100,000 de Tarjeta BAC. Eso son 12 horas a casa.»; los 9 `*_insurance_shown` false son los esperados (hojas que no son de préstamo) y salen igual en la base; `layout_problems` []; errores [] |
| `v727test.py` (extra) | 79 true / 0 false, exit 0; `payday_real_end` true con los espacios normalizados; errores [] |
| `v729test.py` (extra) | 87 true / **1 false** (`tour_never_covers`), exit 1, **igual que en `59f6614` y `ce94ed4`** (ver «Qué quedó sin hacer»); errores [] |
| `wiztest.py` (extra) | exit 0; `layout_problems` []; errores []; `after.banner` false es lo esperado (con el plan armado el aviso no sale) |
| `mathcheck.py` (extra; no toqué el motor) | exit 0. 240 escenarios, 0 diferencias, 239 pagados; 400 nuevos sin diferencias; `split_sum_bad` 0 |

Revisé el diff de esta pasada antes de cada commit: sin `(?<` (`grep -c` = 0), texto de usuario con `esc()` (no agregué ninguno nuevo), cada clave nueva o cambiada en ES y EN, nada bajo 14 px (medido en los 40 contextos de captura: `chicos` []), y los números de Hoy, Tu plata y el recibo siguen saliendo de `freeCash()` y `monthPayments()`.

## Medición: palabras y pantallas de Hoy (`p2/palabras.py`, reloj 20/9/2026, sin contar las tiras de dígitos de los carretes)

| | «Tarjeta cara» 430 | «Tarjeta cara» 320 | el de siempre 320 |
|---|---|---|---|
| antes de F4 (`59f6614`) | 165 palabras, 2,02 pantallas | 165 palabras, 4,07 pantallas, «Ya pagué» **fuera** de la primera | 152 palabras, 3,80 pantallas |
| ahora (`19ff832`) | 75 palabras, 1,22 pantallas | 75 palabras, 2,16 pantallas, «Ya pagué» en la primera | 74 palabras, 2,16 pantallas |

La maqueta decía 56 palabras; la diferencia son las líneas que el spec agregó después (la cuenta «₡X · a ₡Y la hora de trabajo» de D2-A, «Horas a casa», el título «Hola, Wilmer» y la fecha).

## Capturas (`capturas-final/`, device_scale_factor 2, reloj 20/9/2026)

84 archivos. Hoy en ocho estados, cada uno a 430 y 320, de día y de noche, en dos cortes (`-abrir`, la primera pantalla; `-todo`, la pantalla entera con la ventana alta, sin la barra de pestañas cruzada): `hoy-tarjeta-cara-*`, `hoy-siempre-*` (el ejemplo de siempre), `hoy-no-alcanza-*` («Pago apretado»: «No alcanza por ₡43,000»), `hoy-sin-basico-*` («Anotá lo básico para ver cuánto te queda.»), `hoy-una-deuda-*` (sin puerta a la lista; «Recordármelo en el calendario ›»), `hoy-nombre-*` (la tarjeta chica del nombre), `hoy-todo-pagado-*`, `hoy-ingles-*`. Hojas: `hoja-pagos-del-mes-*`, `hoja-plata-extra-*` (la que abre «¿Te cayó plata extra?»), `ysi-extra-*` (¿Y si…? con ₡700,000, bajado hasta la frase que dice dónde anotar). Tu plan: `tu-plan-suman-*` («…abrís en Hoy con «Ver los 3 pagos del mes»») y `tu-plan-sobra-*` («…anotarlos en Hoy, con «¿Te cayó plata extra?»»).

Medido en las 40 vistas (`p2/capturas-final-out.json`): `scrollWidth` = ancho, 0 elementos fuera, 0 textos bajo 14 px, todas las puertas ≥ 44 px (48 y 67 cuando el texto da dos renglones a 320), errores de consola []. Las miré: a 320 de noche el pago, su «Ya pagué» y la puerta a la lista entran en la primera pantalla; con la tarjeta del nombre, a 430 se ve el pago grande con «Ya pagué» y a 320 queda justo debajo (se ve el rótulo); «No alcanza por / ₡43,000» y «Te quedan ₡301,292 / hasta el 24» se parten bien. En `p2/until-todas.png` están las 18 variantes de «Hasta que te paguen» (430/360/320 × seis casos, incluido ₡97,591,292 e inglés).

## Decisiones donde el spec no llegaba (SUPUESTO)

1. **Recordatorios con una deuda** (pasada 1): el .ics vivía en la tarjeta de la lista del mes; con una deuda no hay puerta a la lista, así que la puerta de la tarjeta grande es «Recordármelo en el calendario ›». Si Wilmer prefiere ninguna puerta, los recordatorios se quedan sin lugar en Hoy.
2. **El estado sin lo básico** (pasada 2): el spec escribe «Agregá tus gastos básicos»; G0 (F3, ya decidido) dice «lo básico» y «anotar». Usé «Anotá lo básico para ver cuánto te queda.», que es la frase que Tu plata ya dice en ese estado: una frase para una cosa.
3. **La tarjeta del nombre arriba del pago** (pasada 1, se queda): se lee como conversación («Hola» → «¿Cómo te gustaría que te llame?») y es lo primero que se toca el primer día en vez de «Ya pagué» por reflejo (lo que hicieron la tester y su hija, ABANICO F2). Para que no tape el pago la hice chica (pasada 2): sin la línea de ayuda ni la etiqueta repetida. «Ahora no» ya dice que es opcional.
4. **«Tus próximos pasos» después de las dos tarjetas chicas** (pasada 1), con la barra «N de 4 listos».
5. **«Me cayó plata extra» solo en Hoy** (B.2 a): la hoja de la lista del mes no lo lleva.
6. **La cuenta «₡X · a ₡Y la hora de trabajo»** se queda en la tarjeta chica de horas (D2-A la pide bajo el número; la maqueta no la tenía).
7. **`plan_split_sum` y `plan_split_left`** (pasada 2): el spec solo pidió que ¿Y si…? dijera dónde está «Me cayó plata extra»; Tu plan tenía las mismas dos frases que apuntaban a cosas que Hoy A movió («Pagos de este mes» y «Me cayó plata extra»). Las arreglé con la misma regla.
8. **«hasta el 24» sin partir** (pasada 2): cosmético; con espacios que no se cortan dentro del texto, no con CSS (la prueba con CSS salió mal y la revertí).

## Qué quedó sin hacer y por qué

- **`v729test` `tour_never_covers` sigue en false**, igual que antes de F4 (`59f6614`), en la base (`ce94ed4`) y ahora: a 320×568 el paso 3 del recorrido de Hoy (`#untilCard`) deja la ventana de 13 px y el paso 1 de Tu plata 15 px (`p2/tourcover.py`, misma salida en las tres versiones). No viene de este paso; el recorrido es del carril 2 (F2: «Saltar» y «Siguiente» pegados a lo que iluminan). Para la unión.
- **El orden del recorrido de Hoy** sigue siendo horas → pago → «Hasta que te paguen» → Deudas (6e8 C). Con Hoy A el pago es lo primero en la pantalla, así que el recorrido baja, sube y vuelve a bajar. Propuesta para Wilmer, no construida (regla 1): pago → horas → «Hasta que te paguen» → Deudas, con los mismos textos.
- **Sin deudas**, la tarjeta grande dice «Tu próximo pago · Todo lo de este mes está pagado · ₡0 en total». Viene de antes; el spec no dice qué muestra Hoy cuando ya no hay deuda. Decide Wilmer.
- **`justPaid`** queda encendido el resto de la sesión después de un pago (la frase del día fija y los carretes que ruedan en cada render). Viene de v7.26.
- **`hero_pay_done`** («Lo que sigue: …») es clave muerta desde antes de F4; no la borré (regla 2; F3 tampoco borró las suyas).
- **Puerta única en el resto de la app**: aquí es la clase `.puerta`; el carril 2 hace la suya (`.door`). La unión tiene que dejar una sola.
- **Caché de `sw.js` y nota de versión del spec**: se numeran al unir (spec 6l E).

## Commits del paso (rama `proto/carril-1`)

Pasada 2 (esta, encima de `ce94ed4`):
- `e965433` Hoy: la tarjeta del nombre es chica de verdad (spec 6l A, F2 · D2) …
- `9bda5dc` Hoy: sin lo básico, «Hasta que te paguen» dice «Anotá lo básico para ver cuánto te queda.» …
- `aca45ec` Tu plan dice dónde anotar lo que sobra del pago del mes (spec 6l B.2 a, como ya lo dice ¿Y si…?) …
- `9543ee4` Tu plan: «Cuánto va a cada deuda» dice dónde está esa lista en Hoy ahora que vive detrás de una puerta …
- `762458e` Hoy: el dato de las dos tarjetas chicas se parte en líneas parejas (text-wrap: balance) …
- `ab01c7b` Revierte «text-wrap: balance» en el dato de las tarjetas chicas de Hoy (762458e) …
- `19ff832` Hoy: «hasta el 24» no se parte en «Te quedan ₡X hasta el 24» …

Pasada 1 (encima de `59f6614`):
- `cf5fc49` Hoy A, «primero el pago» (spec 6l A, F4) …
- `6a24586` El nombre al llegar a Hoy (spec 6l A, F2 · D2) …
- `ce0e75d` ¿Y si…? dice dónde está «Me cayó plata extra» ahora …
- `1ce72d7` Prueba del nombre al llegar a Hoy …
- `3768b5e` botonestest: la hoja «Pagos de este mes» (shMonth) entra en la lista de hojas que se miden …
- `29d94a2` Hoy: la tarjeta grande no se esconde después de «Ya pagué» (ronda 1 del adversario, F4) …
- `619de23` Pruebas a la puerta única de «Hasta que te paguen» (v727test y v729test) …
- `b76ebf1` I18N: se quita la clave extra_btn …
- `9fcb9fd` v710: la prueba del pago extra toca la puerta «¿Te cayó plata extra?» de Hoy …
- `5c7a42c` wiztest: nota de que con Hoy A «Tus próximos pasos» pinta un solo paso …
- `c8cb991` hoytest: comentario de pay_two_pending_before corregido …

## Skills (regla 11)

Revisé la lista. Ninguno aplica a este entregable: es código de la app, pruebas y un informe de trabajo en .md que pidió el workflow (no una página, documento para compartir, gráfico ni deck). `artifact-design`, `dataviz`, `docs` y los de archivos de Office no tienen parte que usar aquí; `code-review` y `simplify` los corre la unión según el spec 6l E.

## Cómo llegué aquí

- **Supuse** que «Try again» volvía a correr el workflow entero y que mi trabajo era verificar y completar lo que ya estaba en la rama, no rehacerlo (la tarea dice «seguí encima, no lo recrees»). Leí el spec 6l completo, la fila de Hoy A del ABANICO, el informe de la pasada 1 y los dos del adversario, y corrí la línea base antes de tocar nada.
- **Pesé más** lo que el spec escribe literal («tarjeta chica», los dos estados de «Te quedan», «¿Y si…? dice dónde») y lo que mide la intención de Hoy A (que a 320 se vea el pago con «Ya pagué»). Por eso achiqué la tarjeta del nombre y arreglé las dos frases de Tu plan que apuntaban a lo que Hoy A movió.
- **Dudas:** dejé la tarjeta del nombre arriba del pago; abajo también tenía sentido. El orden del recorrido lo dejé como propuesta porque es conducta aprobada (6e8 C) y lo toca el otro carril. La nota de ABANICO decía 56 palabras; quedan 75 porque el spec sumó líneas después.
- **Sesgos:** soy el mismo modelo que construyó la pasada 1 y que escribió las maquetas, así que tiendo a dar por bueno lo que ya estaba. Para compensar, comparé con la base y con `59f6614`, hice que cada verificación nueva fallara en la versión anterior, y miré las capturas cuadro por cuadro; así encontré el «No / alcanza» que yo mismo había metido y lo revertí.
