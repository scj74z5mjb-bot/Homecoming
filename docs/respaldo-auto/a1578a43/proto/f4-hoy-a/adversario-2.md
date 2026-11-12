# Adversario · verificación 2 · F4 · Hoy A (primero el pago) + puerta a «Me cayó plata extra» + el nombre al llegar a Hoy

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`. Ronda 1 del constructor: `b76ebf1`, `619de23`, `29d94a2` encima de `3768b5e` (la base del paso sigue siendo `59f6614`). Solo probé; no toqué nada del worktree. Reloj fijo 2026-09-27 (Costa Rica), Chromium 1194, device_scale_factor 2. Scripts nuevos: `adv3.py` (conductas: pagar desde Hoy y desde la hoja, todo pagado, una deuda, sin lo básico, inglés, «Pago apretado», «Muchas deudas pequeñas», nombre, Tu plata, puerta de plata extra de noche a 320) y `adv4.py` (deshacer, primera llegada, fechas, capturas). Salidas `adv3-out.json`, `adv4-out.json`, logs `adv2-log-*.txt`. Capturas `adv2-hoy-{base|cards|cards-tras-pagar|nombre|una}-{430|320}-{light|dark}.png`, `adv2-todopagado-tras-pagar-390-light.png`, `adv2-hoja-extra-320-dark.png`, `adv2-primera-vez-nombre-recorrido-390-light.png`.

## Veredicto

**Un hallazgo que bloquea**, del mismo tipo que el B2 de la ronda anterior: `pruebas/v710.py` pasaba en la base y con este paso se cae por el selector viejo del botón «Me cayó plata extra». El constructor lo anotó («Ojo para la unión») pero no lo adaptó, igual que pasó con v727/v729 en la ronda 1. Es un cambio de dos selectores; la copia adaptada pasa entera.

Los dos bloqueantes de la ronda 1 **quedaron arreglados** y verificados. Todo lo demás del spec 6l A F4 / B.2 (a) / F2 (parte de Hoy) sigue construido punto por punto; los números cuadran; nada se sale a 320 ni de noche; ninguna puerta baja de 44 px; nada bajo 14 px; `(?<` 0; paridad I18N 791/791; ningún assert ni caso quitado.

## Lo de la ronda 1: ¿quedó arreglado?

### B1 (Hoy se quedaba sin próximo pago después de «Ya pagué») — ARREGLADO

`29d94a2` quita el `justPaid?'':` de la tarjeta grande. Verificado con `adv3.py` caso 1 («Tarjeta cara», dos pendientes) y `adv4.py`:
```
c1_before:      big ₡40,000 · Préstamo familiar · Toca pagar el 22 · month true   pend [familiar 40000, personal 95000]
c1_after_pay1:  big ₡95,000 · Préstamo personal · Toca pagar el 27 · month true · tipCard al final   pend [personal 95000]
c1_after_tab:   igual (Deudas → Hoy tocando la pestaña)
c1_tour_step2:  i 1 de 4, sel «#view [data-action=pay]», «Cuando pagués, tocá aquí»   ← ya no salta el paso 2
c1_after_pay2_all: focus true, pay null, «Todo lo de este mes está pagado ₡420,000 en total … Ver los 4 pagos del mes · 4 ya pagados ›»
u_after_undo (Deshacer el último pago desde Progreso): vuelve ₡40,000 · Préstamo familiar · pend 2
c2 (pagar desde la hoja del mes): la hoja vuelve sola con la fila en ✓ (3 done + 1 pendiente); al cerrar, Hoy muestra ₡95,000 · el 27
```
Capturas `adv2-hoy-cards-tras-pagar-{430,320}-{light,dark}.png` (miradas: el pago del 27 grande, «Ya pagué», «Ver los 4 pagos del mes · 3 ya pagados ›», plata extra, dos tarjetas chicas, la frase del día al final, aviso «Pago anotado. 6 horas a casa.»; nada cortado a 320 de noche). Errores de consola: [].

Queda lo que el constructor anotó: `justPaid` sigue encendido el resto de la sesión (frase del día fija y carretes que ruedan en cada render). Viene de v7.26, fuera del paso.

### B2 (v727test / v729test sin adaptar) — ARREGLADO

`619de23` es exactamente el parche que probé en la ronda 1 (`diff patched/ pruebas/`: solo cambia la línea `APP=` que yo había fijado al worktree). Corrido en el worktree: `v727test` 76 claves, 0 false, errores [], exit 0 (`adv2-log-v727test.txt`); `v729test` los **mismos 4 false que en la base** `59f6614` (`debt_view_has_data`, `whatif_small_says_interest`, `tour_never_covers`, `p5_sum_rows`; comparado con `adv-log-base-v729.txt`), ya no se cae en la línea 29.

### Menor 1 (`extra_btn` muerta) — quitada en `b76ebf1`; paridad 791/791.

## BLOQUEA

### B3. `pruebas/v710.py` pasaba en la base y con este paso se cae en la línea 33

`v710.py` (en la lista de CLAUDE.md; «hojas y formularios») hace `pg.click('.focus-card [data-action=extra]')` (líneas 32, 33, 40). Con B.2 (a) el botón vive en `#extraCard`, así que el clic espera 30 s y la prueba muere con `TimeoutError` **antes** de sus últimos 8 casos (`extra_lowers_balance`, `extra_not_monthly`, `extra_flag`, `done_state_extra`, `next_step_honest`, `legacy_types`, `errors_*`, `layout_problems`): se pierde la cobertura del pago extra entero.

Evidencia: `adv2-log-v710.txt` (worktree: `playwright._impl._errors.TimeoutError: Page.click: Timeout 30000ms exceeded. waiting for locator(".focus-card [data-action=extra]")`); `adv2-log-base-v710.txt` (base `59f6614`: exit 0, `extra_button_on_focus` true … `layout_problems` []). El constructor lo sabía (informe, «Menores»: «Ojo para la unión: pruebas/v710.py … no está en mi lista y no la toqué»). La regla de la tarea es adaptar la prueba a la conducta nueva sin quitar la verificación, y CLAUDE.md pide que todas pasen antes de proponer un commit; es el mismo caso que B2 de la ronda 1.

Cómo arreglarlo (lo probé en `patched/v710.py`, el worktree no se tocó): `.focus-card [data-action=extra]` → `#extraCard [data-action=extra]` en las tres líneas. `done_state_extra` sigue verificando que con todo pagado hay puerta de plata extra y no hay «Ya pagué». Resultado de la copia contra la app del worktree (`adv2-log-patched-v710.txt`): exit 0, mismos valores que la base (`extra_preview` «Bajan ₡100,000 de Tarjeta BAC. Eso son 12 horas a casa.», `extra_lowers_balance`/`extra_not_monthly`/`extra_flag`/`done_state_extra`/`next_step_honest` true, `legacy_types` card,loan,loan, errores [] × 3, `layout_problems` []). Los `*_insurance_shown` false son los esperados para las hojas que no son de préstamo y salen igual en la base. Un commit propio: «v710: la prueba del pago extra toca la puerta «¿Te cayó plata extra?» de Hoy».

## MENOR

1. **`wiztest.py`** pasa (exit 0, `layout_problems` [], errores []) pero sus listas impresas `steps_after_plan`, `after_ess`, `yearly_step`, `after_dismiss` ahora traen un paso (`["ess"]`, `["rate"]`, `["yearly"]`, `[]`) donde la base traía `["pay","ess","rate"]`, `["pay","rate","yearly"]`, `["pay","yearly"]`, `["pay"]`. Es la conducta del spec (un paso; el paso «pay» ya no existe) y no hay assert sobre esas listas, pero quien lea el JSON contra la referencia vieja va a creer que se perdieron pasos. Valdría una nota en el comentario de la prueba o leer `stepsList()` entero además de lo pintado.
2. **`cleanName` no junta espacios internos**: «  ana   maría  » queda «ana   maría» y el saludo dice «Hola, ana   maría» (`c4_enter`). Es la misma función de Ajustes y la bienvenida (viene de antes), no de este paso; anotado por si se toca.
3. **Comentario impreciso en `hoytest.py`** (`pay_two_pending_before`: «se cumple cualquier día del mes antes del 27»): verifiqué con reloj al 30 de setiembre y al 29 de octubre y «Tarjeta cara» sigue teniendo ≥ 2 pendientes (los pagos del ejemplo tienen fecha fija y los vencidos siguen pendientes), así que la prueba **no** es frágil por fecha; solo el comentario está mal.
4. Siguen las menores de la ronda 1 que esperan decisión de Wilmer: `plan_split_left` («anotarlos con «Me cayó plata extra»»), «Falta anotar lo básico.» vs «Agregá tus gastos básicos», sin deudas «Tu próximo pago · Todo lo de este mes está pagado · ₡0», doble pregunta del nombre hasta que el carril 2 quite la de la bienvenida, `hero_pay_done` («Lo que sigue: …») es clave muerta desde antes de este paso (2 apariciones en la base también).
5. Con una deuda y su pago ya anotado, la tarjeta grande dice «Todo lo de este mes está pagado» + «Recordármelo en el calendario ›» (`adv2-hoy-una-320-dark.png`, puerta de 48 px por los dos renglones); coherente con el SUPUESTO 1 del constructor, decide Wilmer.

## Spec 6l, punto por punto (estado después de la ronda 1)

| Pide el spec | Estado |
|---|---|
| Lo grande es el pago que sigue, un solo «Ya pagué» | Está, **también después de pagar** (B1 cerrado) |
| Rótulo «Tu próximo pago» / «toca pagar el 22» | Está (`eb_next`, `focus_body`) |
| Fila-puerta «¿Te cayó plata extra? ›» mientras haya deuda | Está; con todos los saldos en cero desaparece (`c7_zero`: extra false); abre «Me cayó plata extra» de noche a 320 sin desborde; atrás vuelve a Hoy |
| Horas y «Te quedan ₡X hasta el 15» en dos tarjetas chicas con puerta | Está; «Pago apretado»: «No alcanza por ₡43,000» / EN «Short by ₡43,000»; sin lo básico: «Falta anotar lo básico.» + «Anotar lo básico ›» (texto distinto al literal del spec, MENOR 4) |
| Lista del mes a un toque; con una deuda sin puerta a la lista | Está (`c3_una`: month false) |
| «Tus próximos pasos» solo cuando falta algo y con un paso | Está (`steps` true solo en sinbasico y tight) |
| Puerta única 17 px azul, flecha, 44 px, se toca la fila | Está: 4 puertas × 44 px en los 20 contextos de `adv4` (48 en la de dos renglones a 320) |
| Números cuadran con Tu plata y el recibo; lista del mes del motor | Está: `until .dato` = `freeCash()` = `#moneyCard .big` en una/en/tight/small (`c3n_*`); `v734test` 41/41; `v725test` 89/89; la hoja del mes son las filas de `monthPayments()` |
| ¿Y si…? dice dónde está «Me cayó plata extra» | Está (verificado en la ronda 1, `wi_extra_how` sin cambios desde entonces) |
| Nombre al llegar a Hoy (F2 · D2) | Está: tarjeta antes del pago grande, Enter guarda, «Ahora no» marca `nameAsked` y recargar no la trae (`c4_*`, `f_later`); `nametest` 29/29 |

## Pruebas corridas en el worktree (valores leídos)

| prueba | resultado |
|---|---|
| `hoytest.py` | 37 true / 0 false; `after_pay_focus_shows_next`, `after_pay_tab_back_still_next`, `pay_two_pending_before`, `cards_order`, `month_list_in_sheet` true; errores []; exit 0 |
| `v734test.py` | 41 true / 0 false; `today_same_number` true; errores []; exit 0 |
| `v725test.py` | 89 true / 0 false; errores []; exit 0 |
| `journey.py` | 12 true / 0 false; `reminder_button` true; `toggle_failures` []; exit 0 |
| `invariantes.py` | i1–i8 true; `i6_leaks` []; i18n es 791 / en 791 ok; deshacer ok; confirmación {open: True, still: 3}; recorrido «Tu deuda, en horas de trabajo» → «Hasta que te paguen»; errores []; exit 0 |
| `nametest.py` | 29 true / 0 false; errores []; exit 0 |
| `botonestest.py` | 320/360/390 × día/noche: `fuera` [] y `cortado` [] en todo (Hoy a 320 incluida); `columnas` solo Ajustes y «Bola de nieve»/«Avalancha» a 390 en Deudas (carril 2); errores []; exit 0 |
| `v727test.py` | 76 true / 0 false; errores []; exit 0 (antes fallaba: B2 cerrado) |
| `v729test.py` | los mismos 4 false de la base; ya no se cae en la línea 29 |
| `v710.py` | **se cae** en la línea 33 (B3); en la base pasa; copia adaptada pasa entera |
| `wiztest.py` | exit 0; `layout_problems` []; errores []; `banner` false igual que la base; listas de pasos de un elemento (MENOR 1) |

## ¿Pruebas debilitadas?

No. `git diff 59f6614..HEAD -- pruebas/`: 40 líneas agregadas, 11 quitadas; las tres `R[...]` quitadas son reemplazos con la misma verificación o más (`steps_before_until` → `cards_order`; `reminder_button` acepta puerta o botón de la hoja pero sigue exigiendo que exista; `card_keyboard_opens` verifica `<button>` en la fila en vez de `role=button` en la tarjeta). Ningún `assert` quitado; casos nuevos: 3 en hoytest (ronda 1) + 2 (ronda 0), 4 en nametest.

## Otras verificaciones

- `(?<`: 0. `esc()` en el nombre de la deuda de la tarjeta grande, las filas de la hoja y los `id`; la tarjeta del nombre no pinta texto del usuario (`<i>Ana</i>` ya probado en nametest).
- Texto bajo 14 px: ninguno en Hoy en los 20 contextos de `adv4` (`chicos` []); CSS sin cambios en la ronda 1.
- Desbordes: `scrollWidth` = ancho y 0 elementos fuera en los 20 contextos y en la hoja de plata extra a 320 de noche.
- Textos viejos en pantalla: «Lo que sigue»/«Next up» solo quedan en la clave muerta `hero_pay_done` (de antes); «horas de tu vida» solo en `ob_reveal_eb` de la bienvenida (carril 2).
- Inglés (`c3_en*`): «Your next payment · ₡215,000 · Carro · Due on the 20th. · I paid · See the 3 payments this month · 2 already paid · Did extra money come in? · Your debt, in hours of work · You have ₡41,292 left until the 24th · Essentials not added yet. · Add essentials»; sin español mezclado.
