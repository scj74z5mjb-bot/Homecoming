# F4 · Hoy A (primero el pago) + puerta a «Me cayó plata extra» + el nombre al llegar a Hoy — informe

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, encima de `59f6614` (F3). Sin push. Tocados: `app/index.html` y cinco pruebas. Sin `(?<`, sin tocar `simulate`/`rank`/`mins`/`monthPayments` (mathcheck no aplica: ningún número cambia, solo dónde se muestra). Nada bajo 14 px (el script de capturas lo midió en todos los elementos con texto de Hoy: lista vacía). Paridad I18N: 784 → 792 claves en cada idioma (`invariantes.py`: es 792 / en 792, ok).

## Qué cambié (por archivo y función)

`app/index.html`:

1. **CSS** (bloque nuevo después de «arreglo 2» de la letra B):
   - `.puerta` (puerta única, spec 6l A, F4): fila `display:flex`, 44 px de alto mínimo, color `--accent`, 650 a `--t-lectura` (17 px), flecha `.fl` a la derecha, subtítulo `small` gris a `--t-rotulo` (14 px). Es un `<button>` que ocupa el ancho de la tarjeta: **se toca la fila, no la tarjeta**.
   - `.card.fila` (tarjeta de una sola fila-puerta, para «¿Te cayó plata extra?»).
   - `.focus-card .big`, `.focus-card .linea`, `.focus-card .btn.wide`: el número grande es el pago; debajo nombre y «Toca pagar el 22.» en lectura, un botón de borde a borde.
   - `.dato`: el dato de las tarjetas chicas (17 px, 650, tabular). `#hoursCard .money/.runway` y `#nameCard` ajustan márgenes.
2. **`vToday()`** reescrita (Hoy A):
   - Tarjeta grande: rótulo `eb_next` («Tu próximo pago»), `money(next.amount)` en `.big`, nombre (`esc`) y `focus_body` («Toca pagar el {day}.»), un solo botón `paid_btn` («Ya pagué», `data-action="pay"`, mismo `data-amount` que antes), y debajo la puerta `focus_list` («Ver los N pagos del mes») con subtítulo «N ya pagados» cuando hay pagados. Con todo pagado: `focus_done_t`/`focus_done_b` y la misma puerta. **Con una deuda** (`mp.length===1`): sin puerta a la lista; en su lugar la puerta `rem_btn_one` («Recordármelo en el calendario», `data-action="reminders"`) para que el .ics no se pierda (SUPUESTO 1). Con `justPaid` la tarjeta sigue escondiéndose como antes (la frase del día aparece abajo).
   - Fila-puerta `#extraCard` «¿Te cayó plata extra? ›» (`data-action="extra"`, abre `shExtra()` como siempre) mientras alguna deuda tenga saldo (B.2 opción a).
   - `#hoursCard` chica: rótulo `eb_hours` («Tu deuda, en horas de trabajo»), `.dato` con el carrete (`data-roll`) «1,935 h», la línea `.money` «₡X · a ₡Y la hora de trabajo» (D2-A), la nota del interés supuesto si aplica (F1: se queda a la vista), la fila `.runway` «Horas a casa · N h» (mismo marcado: hoytest y v725test la leen), y la puerta `hours_open` («Ver deuda por deuda», `data-action="total"` → `shTotal()`), solo con deuda.
   - `#untilCard` chica con sus dos estados escritos + el de sin lo básico: `.dato` «Te quedan ₡X hasta el 24» (`until_left`) o «No alcanza por ₡X» (`r_h_short`, ya existía), puerta `until_open` («Ver de dónde sale», `data-action="until"` → `shUntil()`); sin lo básico: `.dato` «Falta anotar lo básico.» (`until_missing`) y puerta `until_add_ess` («Anotar lo básico», `data-action="ess"`). Ya no es `.card-tap` con `role=button`: se toca la fila.
   - `stepsHTML()` después de las dos tarjetas chicas; la lista del mes y el botón de recordatorios salen de la pantalla.
   - Tarjeta chica del nombre `#nameCard` (ver 5).
3. **`shMonth()`** nueva: la hoja «Pagos de este mes» con las **mismas filas que salían del motor** (`monthPayments()`: nombre con `dhist`, «toca pagar el N» / «pagado el N», monto, «Ya pagué» o ✓), dentro de `<div id="payList">` (el CSS de 389 px y las pruebas siguen encontrando `#payList`), más «Recordármelos en el calendario» y su pista. Se registra con `{k:'month',f:shMonth}`: al anotar un pago desde la hoja, la hoja de pagar se abre encima y al cerrar vuelve a la lista actualizada (mecanismo de 6e8 A).
4. **`stepsHTML()`**: `slice(0,1)` (un paso). **`stepsList()`**: se quita el paso «Pagos de este mes» (`k:'pay'`): el pago ya es lo grande de Hoy. Lo demás igual (bajo el costo, armar el plan, lo básico, ahorro, tasa, gastos del año, aguinaldo).
5. **Nombre al llegar a Hoy** (F2 · D2, solo la parte de Hoy): `vToday()` pinta `#nameCard` cuando `!S.name && !S.nameAsked`: `ob_name_q` en negrita, `ob_name_hint`, campo `#hName` (maxlength 30), botones `name_ok` («Listo») y `name_later` («Ahora no»). Casos nuevos en el despachador: `name-save` (`cleanName(...).slice(0,30)`, `nameAsked=true`) y `name-later` (`nameAsked=true`); Enter en `#hName` guarda (listener de teclado existente). `settings-save` también marca `nameAsked` (si pasaste por Ajustes ya viste el campo). `loadDemo()` conserva `nameAsked` como conserva `name`. `nameAsked` no está en `SH_KEYS`: es local al teléfono, como `name`. **No toqué la bienvenida** (la pregunta sigue ahí; la quita el carril 2).
6. **`case 'tab'`**: la fila «Pagá tus deudas» de «Cuando te pagan» (Tu plata) llevaba a Hoy y bajaba a `#payList`; ahora lleva `data-sheet="month"` y abre `shMonth()` al llegar (solo con más de una deuda; con una, Hoy ya es ese pago).
7. **`TIPS.today`**: el paso 2 del recorrido usa `.focus-card` como respaldo (antes `#payList`, que ya no está en la pantalla).
8. **I18N** (tabla abajo), incluido `wi_extra_how` de ¿Y si…?: dice dónde está «Me cayó plata extra» ahora.

`pruebas/` (cambié lo que esperaban; ningún assert ni caso borrado; casos nuevos agregados):
- `hoytest.py`: `steps_before_until` → `cards_order` (focus-card < extraCard < hoursCard < untilCard; `payList` y `stepsCard` fuera de la pantalla con los datos de ejemplo) + `month_list_in_sheet` (la puerta dice «Ver los N pagos del mes», la hoja trae N filas y el botón de recordatorios); `steps_after_cards_one_step` (sin lo básico: un solo paso, después de las tarjetas chicas).
- `v725test.py`: cinco lugares que leían o tocaban `#payList` en la pantalla ahora abren la hoja (`[data-action=month]` o `shMonth()`) y la cierran; `rev_pay_keeps_scroll` baja a `#untilCard` y paga desde la hoja (sigue verificando que la página no sube).
- `journey.py`: `reminder_button` acepta la puerta de la tarjeta del pago (una deuda) o el botón de la hoja (varias).
- `nametest.py`: cuatro checks nuevos de la tarjeta del nombre en Hoy (sale sin nombre, Enter guarda sin inyectar HTML, «Ahora no» la quita, recargar no la trae de vuelta).
- `botonestest.py`: `shMonth()` entra en `SHEETS` (15 hojas).

## Claves de I18N (ES y EN)

| clave | cambio | ES | EN |
|---|---|---|---|
| `eb_next` | cambiada | Lo que sigue → **Tu próximo pago** | Next up → **Your next payment** |
| `focus_body` | cambiada (sin `{paid}`/`{total}`) | Toca pagar el {day}. | Due on the {day}. |
| `focus_list` | nueva | Ver los {n} pagos del mes | See the {n} payments this month |
| `focus_list_paid1` | nueva | 1 ya pagado | 1 already paid |
| `focus_list_paid` | nueva | {n} ya pagados | {n} already paid |
| `extra_door` | nueva | ¿Te cayó plata extra? | Did extra money come in? |
| `hours_open` | nueva | Ver deuda por deuda | See debt by debt |
| `until_left` | nueva | Te quedan {amount} hasta el {payday} | You have {amount} left until the {payday} |
| `until_missing` | nueva | Falta anotar lo básico. | Essentials not added yet. |
| `rem_btn_one` | nueva | Recordármelo en el calendario | Remind me in my calendar |
| `name_ok` | nueva | Listo | Done |
| `name_later` | nueva | Ahora no | Not now |
| `eb_hours` | cambiada | Tu deuda en horas de tu vida → **Tu deuda, en horas de trabajo** | Your debt in hours of your life → **Your debt, in hours of work** |
| `until_open` | cambiada (sin «›»: la flecha la pone la puerta) | Ver de dónde sale | See how it adds up |
| `ct_today3_b` | cambiada | …Tocá «Ver de dónde sale» para ver la cuenta. | …Tap “See how it adds up” to see the math. |
| `wi_extra_how` | cambiada | Si te cae esa plata, anotala en Hoy, debajo de tu próximo pago («¿Te cayó plata extra?»), así, una vez por deuda: {parts}. | If that money comes in, log it in Today, under your next payment (“Did extra money come in?”), once per debt: {parts}. |
| `ns_pay_b`, `ns_pay_done` | borradas | (el paso «Pagos de este mes» ya no existe; `ns_pay_done` no se usaba) | |

Sin cambio pero reutilizadas en Hoy: `ob_name_q`, `ob_name_hint`, `ob_name_label` (tarjeta del nombre), `r_h_short` («No alcanza por {amount}»), `until_add_ess`, `this_month`, `rem_btn`, `rem_hint`, `paid_btn`. `tot_open` («Ver deuda por deuda ›», tarjeta de Deudas) no se tocó: esa puerta es del carril 2.

## Pruebas corridas (valores leídos, no solo el código de salida)

| prueba | resultado |
|---|---|
| `invariantes.py` | 8 invariantes true; i6_leaks []; i18n es 792 / en 792 ok; deshacer ok; confirmación {open: true, still: 3}; recorrido empieza en «Tu deuda, en horas de trabajo» y termina en «Tu plan está en Deudas»; errores [] |
| `hoytest.py` | 34 true, 0 false; `cards_order`, `month_list_in_sheet`, `steps_after_cards_one_step` true; carrete alineado claro y oscuro (reels 0, fila 0); piggy_night_dark_px 2380; errores [] en los 6 contextos |
| `nametest.py` | 25 true, 0 false (incluidos los 4 nuevos `hoy_name_*`); layout []; errores [] |
| `v734test.py` | 41 true, 0 false (`today_same_number`: la tarjeta chica muestra el mismo `freeCash()` que Tu plata y el recibo); errores [] en 7 contextos |
| `v725test.py` | 89 true, 0 false; los 7 escenarios suman 520,000 = budget; horas 132 iguales en piso, Hoy, tarrito y filas; historial n 2 / 280,000 / 29 h; aviso «Pago anotado. 14 horas a casa.» = vista previa; 320 px sin desborde en 5 pantallas; errores [] en 14 contextos |
| `journey.py` | 12 true, 0 false; `reminder_button` true; ics 3 eventos / 5 alarmas; toggle_failures []; errores [] |
| `botonestest.py` (dos veces, la segunda con `shMonth()` en la lista) | 14 claves, solo los dos controles de Ajustes permitidos en «columnas»; fuera [] y cortado [] en todo (4 pestañas, 15 hojas, 6 pasos; 320/360/390; día y noche); errores [] |

No corrí: `v727test.py` y `v729test.py` (no están en mi lista). Ojo para la unión: las dos hacen `pg.click('#untilCard')` en el centro de la tarjeta y una verifica `role=button` en la tarjeta; con la puerta única se toca la fila, así que hay que cambiar esos clics a `#untilCard .puerta` (cambio de lo que esperan, no de la verificación). `v727test` también lee `#hoursCard [data-roll]`, que sigue ahí.

## Decisiones donde el spec no llegaba (SUPUESTO)

1. **Recordatorios con una deuda.** El .ics vivía en la tarjeta de la lista del mes. Con varias deudas va en la hoja de la lista; con una deuda el spec dice «sin puerta a la lista», así que la puerta de la tarjeta grande es «Recordármelo en el calendario ›». Si Wilmer prefiere que con una deuda no haya ninguna puerta, los recordatorios quedarían solo en… ningún lado (hay que decidir dónde).
2. **Estado «sin lo básico» de la tarjeta chica.** El spec dice «Agregá tus gastos básicos»; G0 (ya decidido en F3) dice «lo básico» y «anotar». Puse «Falta anotar lo básico.» con la puerta «Anotar lo básico ›» (`until_add_ess`, ya existía). Las claves `until_need_ess` de Tu plata y ¿Y si…? no se tocaron.
3. **Dónde va la tarjeta del nombre.** Debajo del saludo y antes del pago grande (es sobre el saludo; sale una sola vez). No compite con «Ya pagué» más que ese primer día.
4. **Dónde va «Tus próximos pasos».** Después de las dos tarjetas chicas (la maqueta no lo tenía). Un paso, con la barra «N de 4 listos» que ya existía.
5. **«Ahora no» de la bienvenida.** Como no toco la bienvenida, quien toque «Saltar» ahí ve la tarjeta en Hoy una vez (el carril 2 quita la pregunta de la bienvenida y entonces solo queda la de Hoy). Pasar por Ajustes también la marca como preguntada.
6. **La hoja de la lista no lleva «Me cayó plata extra».** Construí solo B.2 (a), la puerta en Hoy; la ABANICO sugería también en la hoja de la lista. Un solo lugar es menos cosas.
7. **La línea «₡X · a ₡Y la hora de trabajo»** se queda en la tarjeta chica de horas (D2-A la pide bajo el número; en la maqueta no estaba). Si sobra, es una línea.
8. **`justPaid`**: después de anotar un pago, la tarjeta grande se esconde ese render (conducta de v7.26: la frase del día ocupa el lugar). No lo cambié.

## Capturas (`capturas/`, 2x)

`hoy-{siempre|tarjeta-cara|sin-basico|una-deuda|nombre|no-alcanza|todo-pagado}-{430|320}-{light|dark}.png` (viewport alto de 1700 para que se vea Hoy entero), `hoja-pagos-del-mes-{430|320}-{light|dark}.png`, `ysi-extra-{430|320}-{light|dark}.png` (¿Y si…? con ₡700,000 mostrando dónde anotar). Las miré: nada se sale (medido: 0 elementos fuera a 430 y 320, scrollWidth = ancho), nada bajo 14 px, la puerta larga de una deuda se parte en dos renglones a 320 y sigue de 44 px.

## Qué quedó sin hacer

- `v727test.py` / `v729test.py` no se corrieron ni se adaptaron (fuera de mi lista; ver arriba qué cambiar en la unión).
- El caché de `sw.js` no se sube: las versiones se numeran al unir (spec 6l E).
- Puerta única en Deudas, Tu plata y Progreso: carril 2 (`tot_open` y `.card-link` siguen ahí).

## Commits (encima de `59f6614`)

- `cf5fc49` Hoy A, «primero el pago» (spec 6l A, F4): lo grande es el pago que sigue con un solo «Ya pagué»; rótulo «Tu próximo pago»; la lista del mes en su hoja; fila-puerta «¿Te cayó plata extra?»; horas y «Te quedan» en dos tarjetas chicas con puerta única; «Tus próximos pasos» solo cuando falta algo y con un paso
- `6a24586` El nombre al llegar a Hoy (spec 6l A, F2 · D2): tarjeta chica «¿Cómo te gustaría que te llame?» opcional, con «Listo» y «Ahora no»; S.nameAsked evita repetirla
- `ce0e75d` ¿Y si…? dice dónde está «Me cayó plata extra» ahora: en Hoy, debajo de tu próximo pago («¿Te cayó plata extra?»)
- `1ce72d7` Prueba del nombre al llegar a Hoy (nametest)
- `3768b5e` botonestest: la hoja «Pagos de este mes» (shMonth) entra en la lista de hojas que se miden

## Ronda 1 (arreglos tras el adversario, 2026-10-01)

### B1 · Hoy se quedaba sin próximo pago después de «Ya pagué» — ARREGLADO

Reproducido con `rep1.py` (copia del caso 1 de `adv2.py`, «Tarjeta cara»): antes del arreglo, tras pagar, `.focus-card` no existía (`justPaid` nunca volvía a `false`). Causa confirmada: `const focus=justPaid?'':next?…` en `vToday()`.

Arreglo (`app/index.html`, `vToday()`): la tarjeta grande **ya no se esconde nunca**; con Hoy A es el único lugar con el pago que sigue, su «Ya pagué» y la puerta «Ver los N pagos del mes». La frase del día (`#tipCard`) sigue saliendo debajo cuando `justPaid` está encendido, como antes. Elegí esta opción y no «`justPaid=false` al final de `render()`» porque es la que respeta el spec («lo grande es el pago que sigue») con el cambio más chico y no toca la conducta de los carretes ni del aviso. Nota: `justPaid` sigue sin volver a `false` en la sesión (los carretes de Hoy ruedan en cada render después de un pago y la frase del día se queda): conducta que ya venía de la base (v7.26), fuera del alcance de este paso; anotada para la unión.

Demostración:
- `hoytest.py`, 3 casos nuevos: `pay_two_pending_before`, `after_pay_focus_shows_next` (tras pagar desde Hoy con «Tarjeta cara», `.focus-card [data-action=pay]` sigue con el `data-amount` y el nombre del siguiente pendiente, los pendientes bajan en uno y la puerta `[data-action=month]` sigue), `after_pay_tab_back_still_next` (Deudas → Hoy): los tres **true**. hoytest no fija el reloj, así que el caso pide «al menos dos pendientes» (con «Tarjeta cara» se cumple cualquier día del mes antes del 27).
- Capturas en `capturas-r1/hoy-despues-de-pagar-{cards,base}-{430,320}-{light,dark}.png` (reloj fijo 27 de setiembre, 2,6 s después de confirmar): con «Tarjeta cara» Hoy muestra «₡95,000 · Préstamo personal · Toca pagar el 27.», «Ya pagué», «Ver los 4 pagos del mes · 3 ya pagados», la puerta de plata extra, las dos tarjetas chicas y la frase del día; con el ejemplo de siempre (quedaba uno) sale el estado «todo pagado» con su puerta. `scrollWidth` = ancho en los 8; errores de consola [].
- El efecto secundario del recorrido (saltaba el paso 2) desaparece porque `.focus-card` siempre está.

### B2 · v727test y v729test sin adaptar a la puerta única — ARREGLADO

`pruebas/v727test.py` (4 lugares) y `pruebas/v729test.py` (1): `pg.click('#untilCard')` → `pg.click('#untilCard .puerta')`, `pg.focus('#untilCard')` → `pg.focus('#untilCard .puerta')`, y `card_keyboard_opens` verifica que la fila sea un `<button>` en vez de `role=button` en la tarjeta. Ningún assert ni caso se quitó. Resultado: v727test **76 true / 0 false, exit 0**; v729test vuelve a los **mismos 4 fallos de la base 59f6614** (`debt_view_has_data`, `whatif_small_says_interest`, `tour_never_covers`, `p5_sum_rows`; comparado contra `adv-log-base-v729.txt`): son de F1/F3, no de este paso, y ya no se cae en la línea 29.

### Menores

- `extra_btn` (ES y EN) quitada: clave muerta. Paridad 791/791.
- `plan_split_left` («anotarlos con «Me cayó plata extra»»): texto, decisión de Wilmer; no lo toqué.
- Sin deudas la tarjeta grande dice «Tu próximo pago · Todo lo de este mes está pagado · ₡0»: conducta de antes, anotada para la unión.
- «Falta anotar lo básico.» vs «Agregá tus gastos básicos» del spec: lo decide Wilmer (SUPUESTO 2 de arriba).
- Doble pregunta del nombre hasta que el carril 2 quite la de la bienvenida: transitorio.
- «Bola de nieve»/«Avalancha» en columna a 390 en Deudas: del carril 2 (D3-A).
- Ojo para la unión: `pruebas/v710.py` (`extra_button_on_focus`, `done_state_extra`) espera `.focus-card [data-action=extra]`, que con B.2 (a) vive en `#extraCard`; no está en mi lista y no la toqué.

### Pruebas corridas en la ronda 1 (valores leídos; logs en `r1-*.log`)

| prueba | resultado |
|---|---|
| `hoytest.py` | 37 claves, 0 false; 3 casos nuevos true; errores [] en los 6 contextos; exit 0 |
| `v734test.py` | 41 true / 0 false; errores [] × 7; exit 0 |
| `v725test.py` | 89 true / 0 false; errores [] × 14; exit 0 |
| `journey.py` | 14 true / 0 false; errores []; exit 0 |
| `invariantes.py` | i1–i8 true; i6_leaks []; i18n es 791 / en 791 ok; confirmación {open: true, still: 3}; exit 0 |
| `nametest.py` | 29 true / 0 false; errores []; exit 0 |
| `v727test.py` | 76 true / 0 false; errores []; exit 0 |
| `v729test.py` | los mismos 4 false de la base (ajenos a F4); errores []; exit 1 como en la base |
| `botonestest.py` | 14 claves (320/360/390 × día/noche × 4 pestañas, 15 hojas, Armá tu plan): `fuera` [] y `cortado` [] en todas, incluida Hoy a 320; `columnas` solo los dos controles permitidos de Ajustes y «Bola de nieve»/«Avalancha» a 390 en Deudas (carril 2); errores [] × 6; exit 0 |

### Commits de la ronda 1

- `b76ebf1` I18N: se quita la clave extra_btn («Me cayó plata extra»), que ya no se usa desde que la puerta de Hoy es «¿Te cayó plata extra?» (ES y EN, paridad intacta)
- `619de23` Pruebas a la puerta única de «Hasta que te paguen» (v727test y v729test): se toca la fila «Ver de dónde sale», que es un botón, no la tarjeta entera; nada de lo que verifican cambia
- `29d94a2` Hoy: la tarjeta grande no se esconde después de «Ya pagué» (ronda 1 del adversario, F4): con Hoy A es el único lugar con el pago que sigue, su botón y la puerta a la lista del mes; la frase del día sale debajo. hoytest verifica que al pagar con dos pendientes el siguiente queda a la vista, también al cambiar de pestaña

Sin push. Solo `app/index.html`, `pruebas/hoytest.py`, `pruebas/v727test.py`, `pruebas/v729test.py`. Sin `(?<`; `simulate`/`rank`/`mins` sin tocar (mathcheck no aplica). Skills: ninguno aplicaba a un arreglo de código y pruebas (dataviz, artifact-*, docs: no son de este entregable).
