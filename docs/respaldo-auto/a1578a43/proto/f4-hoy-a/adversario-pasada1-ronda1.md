# Adversario · F4 · Hoy A (primero el pago) + puerta a «Me cayó plata extra» + el nombre al llegar a Hoy

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, commits `cf5fc49`, `6a24586`, `ce0e75d`, `1ce72d7`, `3768b5e` encima de `59f6614`. Solo probé; no toqué nada del worktree. Reloj fijo 2026-09-27 (hora de Costa Rica), Chromium 1194, device_scale_factor 2. Scripts: `adv.py` (11 escenarios × 430/320 × día/noche, medidas y números), `adv2.py` (conductas). Capturas: `adv-hoy-*.png`, `adv-hojames-*.png`, `adv-cards-despues-de-pagar-390-light.png`, `adv-hoy-una-pendiente-320-light.png`, `adv-ysi-390-light.png`, `adv-tour-step2-390.png`. Salidas: `adv-out.json`, `adv-log-*.txt`.

## Veredicto

**Dos hallazgos que bloquean** (uno de conducta en la app, uno de pruebas del suite). Lo demás está bien hecho: el spec 6l A F4 / B.2 (a) / F2 (parte de Hoy) está construido punto por punto, los números cuadran en todas las pantallas, nada se sale a 320 ni de noche, ninguna puerta baja de 44 px ni de 17 px, no hay texto bajo 14 px, no hay `(?<`, la paridad I18N es 792/792 y ningún assert ni caso de prueba se quitó.

## BLOQUEA

### B1. Después de «Ya pagué», Hoy se queda sin próximo pago, sin botón y sin puerta a la lista hasta recargar

`justPaid` se pone en `true` en `pay-confirm` (línea ~1595) y **nunca vuelve a `false`** (la única asignación a `false` es la declaración, línea ~1297). Eso ya era así antes, pero antes no importaba: la tarjeta grande se escondía un render y la lista del mes seguía en Hoy con sus «Ya pagué». Con Hoy A, la tarjeta grande es **el único lugar de Hoy** con el próximo pago, el botón «Ya pagué» y la puerta «Ver los N pagos del mes». Resultado: anotás un pago y Hoy queda así para el resto de la sesión (cambiar de pestaña, tocar el logo, volver: sigue igual; solo recargar lo arregla).

Reproducir (`adv2.py`, caso 1), ejemplo «Tarjeta cara», que tiene dos pagos pendientes (22 y 27):
```
cards_pend_before: [["Préstamo familiar",22],["Préstamo personal",27]]
→ tocar «Ya pagué» de la tarjeta grande y confirmar
cards_pend_after:  [["Préstamo personal",27]]        ← queda uno por pagar
hoy_after_pay:        {focus:false, pay:false, month:false, justPaid:true}
hoy_after_tab_switch: {focus:false, pay:false, month:false, justPaid:true}   (Deudas → Hoy)
hoy_after_tab_click:  {focus:false, pay:false, justPaid:true}                 (Progreso → Hoy tocando pestañas)
hoy_after_reload:     {focus:true, next:"Préstamo personal · Toca pagar el 27."}
```
Captura: `adv-cards-despues-de-pagar-390-light.png` (Hoy arranca en «¿Te cayó plata extra?»; el pago del 27 no está en ningún lado de Hoy). Lo mismo con el ejemplo de siempre (`adv-hoy-justpaid-390-light.png`). Efecto secundario: el recorrido en ese estado salta el paso 2 («1 de 3»; `tour_justpaid_step2`), y los carretes ruedan en cada render porque `justPaid` queda encendido.

Contradice el spec 6l A F4 («lo grande es el pago que sigue», «la lista del mes a un toque») y el camino más común de la beta: pagar dos deudas el mismo día.

Cómo arreglarlo (una línea, sin tocar números): poner `justPaid=false` al final de `render()` después de usarlo para los carretes (o en `vToday()` tras leerlo), de modo que esconda la tarjeta solo en el render que sigue al pago, como era la intención de v7.26; o, mejor para Hoy A, no esconder la tarjeta grande nunca y dejar que la frase del día (`tipCard`) salga debajo: con el pago siguiente a la vista, «un solo botón» sigue valiendo. Hay que agregar un caso en `hoytest.py` o `v725test.py`: pagar desde Hoy con dos pendientes y verificar que `.focus-card [data-action=pay]` sigue en Hoy con el monto del siguiente.

### B2. `v727test.py` pasaba en `59f6614` y con este paso falla en 5 casos; `v729test.py` ahora se cae antes de llegar a sus casos

El constructor lo anotó en su informe pero no lo adaptó. Son pruebas del suite de CLAUDE.md («todas deben pasar antes de proponer un commit»). Lo verifiqué corriendo las dos en la base (`adv-log-base-v727.txt`: 0 false, exit 0; `adv-log-base-v729.txt`: 4 false, pre-existentes de F1/F3) y en el worktree (`adv-log-v727test.txt`: `AssertionError: ['receipt_base_390','receipt_house_320','receipt_tight_320','payday_real_end','card_keyboard_opens']`; `adv-log-v729test.txt`: `TimeoutError` en la línea 29 esperando `.receipt`, porque `pg.click('#untilCard')` ya no abre nada).

La causa es exactamente la puerta única: la tarjeta ya no es `role=button`; se toca la fila. Probé una copia de las dos pruebas con tres cambios de lo que esperan (carpeta `patched/`, el worktree no se tocó):
```
pg.click('#untilCard')  → pg.click('#untilCard .puerta')       (v727: 3 lugares; v729: 1)
pg.focus('#untilCard')  → pg.focus('#untilCard .puerta')
getElementById('untilCard').getAttribute('role')==='button' → querySelector('#untilCard .puerta').tagName==='BUTTON'
```
Resultado: `v727test` **pasa entera** (`adv-log-patched-v727.txt`, exit 0, 0 false) y `v729test` vuelve a sus **mismos 4 fallos de la base** (`debt_view_has_data`, `whatif_small_says_interest`, `tour_never_covers`, `p5_sum_rows`; `adv-log-patched-v729.txt`), o sea, este paso no agrega nada más ahí. Ningún assert se quita; cambia lo que la prueba toca, no lo que verifica. Va en el worktree en un commit propio («Pruebas a la puerta única de «Hasta que te paguen»»).

## MENOR

1. **`extra_btn`** («Me cayó plata extra» / «Extra money came in») quedó definida en ES y EN pero ya no se usa en ningún lado (2 apariciones = las dos definiciones). Clave muerta; la paridad no se rompe. Quitarla o dejar nota.
2. **Paso 5 de Armá tu plan** (`plan_split_left`, ES y EN) sigue diciendo «podés anotarlos con «Me cayó plata extra»». La hoja todavía se llama así (`sh_extra_h`), así que no es texto huérfano, pero la persona ahora llega por la puerta «¿Te cayó plata extra?»; valdría decir dónde está, como se hizo en `wi_extra_how`. Es texto: decisión de Wilmer.
3. **Sin deudas**, la tarjeta grande dice «Tu próximo pago · Todo lo de este mes está pagado · ₡0 en total» (`adv-hoy-sindeudas-*.png`). Conducta de antes (el `focus_done` salía igual cuando no había `next`); con el rótulo nuevo «Tu próximo pago» suena más raro. Fuera del alcance del paso; anotar para la unión.
4. **Estado «sin lo básico»**: el spec escribe «Agregá tus gastos básicos»; el constructor puso «Falta anotar lo básico.» + puerta «Anotar lo básico ›» siguiendo G0 (SUPUESTO 2 de su informe). Coherente con F3; lo decide Wilmer.
5. **Doble pregunta del nombre** mientras el carril 2 no quite la de la bienvenida: quien toca «Saltar» en la bienvenida ve la tarjeta otra vez en Hoy. Transitorio y documentado por el constructor (SUPUESTO 5).
6. En las capturas los carretes salen a medio rodar (es la animación, no un defecto); si se quieren capturas limpias hay que esperar ~1,8 s.

## Spec 6l, punto por punto

| Pide el spec | Estado |
|---|---|
| Lo grande es el pago que sigue, un solo botón «Ya pagué» | Está (`.focus-card .big` = `money(next.amount)`; un botón; `data-amount` = el mismo número; la hoja de pagar llega con `pTotal` = 215000) |
| Rótulo «Tu próximo pago» | Está (`eb_next`) |
| «toca pagar el 22» (G0) | Está (`focus_body` «Toca pagar el {day}.») |
| Fila-puerta «¿Te cayó plata extra? ›» siempre visible mientras haya deuda (B.2 a) | Está (`#extraCard`, solo con `live`; sin deudas no sale; abre «Me cayó plata extra») |
| Horas y «Te quedan ₡X hasta el 15» en dos tarjetas chicas con puerta | Está (`#hoursCard` → «Ver deuda por deuda», `#untilCard` → «Ver de dónde sale») |
| «Te quedan» con sus dos estados: «No alcanza por ₡X» y sin lo básico | Está («Pago apretado»: «No alcanza por ₡43,000»; sin lo básico: «Falta anotar lo básico.» + «Anotar lo básico ›», texto distinto al literal del spec, ver MENOR 4) |
| Lista del mes a un toque, «Ver los 4 pagos del mes ›» | Está (`shMonth()`, mismas filas de `monthPayments()`, suma = `S.budget` en los 4 ejemplos; subtítulo «N ya pagados») — **pero desaparece después de pagar (B1)** |
| Con una deuda, sin puerta a la lista | Está (una deuda pendiente: sin `[data-action=month]`; en su lugar «Recordármelo en el calendario ›», SUPUESTO 1) |
| «Tus próximos pasos» solo cuando falta algo y con un paso | Está (`slice(0,1)`; con los datos de ejemplo no sale; sin lo básico sale un paso después de las tarjetas chicas; el paso «Pagos de este mes» se quitó) |
| Puerta única: 17 px azul, flecha, 44 px, se toca la fila | Está (todas las puertas de Hoy miden 44 px, `17px`, `--accent`, `<button>`, con «›», a 430 y 320; contraste sobre la tarjeta azul 5,78:1 de día y 6,16:1 de noche; sobre tarjeta normal 6,94 / 8,08) |
| Números cuadran con Tu plata y el recibo | Está (`freeCash()` = tarjeta chica = `#moneyCard .big` = recibo en siempre/cards/small/tight/una; `v734test` 41/41) |
| La lista del mes sigue saliendo del motor | Está (`v725test` 89/89, los 7 escenarios suman el presupuesto) |
| ¿Y si…? dice dónde está «Me cayó plata extra» | Está: «Si te cae esa plata, anotala en Hoy, debajo de tu próximo pago («¿Te cayó plata extra?»), así, una vez por deuda: ₡620,000 a Tarjeta BAC y ₡80,000 a Préstamo Popular.» (`adv-ysi-390-light.png`) |
| Nombre al llegar a Hoy (F2 · D2): tarjeta chica, opcional, «Ahora no», una sola vez; «Hola» sin nombre | Está (`#nameCard` cuando `!S.name && !S.nameAsked`; Enter guarda; en blanco guarda `''` y marca; 30 caracteres máximo; `<i>Ana</i>` no se ejecuta; `loadDemo` conserva `nameAsked`; Ajustes también marca; `okFile` acepta un respaldo con `nameAsked`; la bienvenida no se tocó, como pedía la tarea) |
| Tu plata «Pagá tus deudas» → la lista | Está (abre `shMonth` con varias deudas; con una va a Hoy sin hoja) |
| Historial / atrás | Está (atrás cierra la hoja del mes; desde la hoja de pagar o del historial, atrás vuelve a la lista) |
| Recorrido de Hoy | Está (paso 2 ilumina «Ya pagué», `adv-tour-step2-390.png`) salvo en el estado de B1 |

## Pruebas corridas (valores leídos)

| prueba | resultado |
|---|---|
| `hoytest.py` | 34 true / 0 false; `cards_order`, `month_list_in_sheet`, `steps_after_cards_one_step` true; errores [] en los 6 contextos; exit 0 |
| `v734test.py` | 41 true / 0 false; `today_same_number` true; errores [] × 7; exit 0 |
| `v725test.py` | 89 true / 0 false; errores [] × 14; exit 0 |
| `journey.py` | 12 true / 0 false; `reminder_button` true; `toggle_failures` []; exit 0 |
| `invariantes.py` | 8 invariantes true; `i6_leaks` []; i18n es 792 / en 792 ok; deshacer ok; confirmación {open: True, still: 3}; recorrido «Tu deuda, en horas de trabajo» → «Tu plan está en Deudas»; errores []; exit 0 |
| `nametest.py` | 29 true / 0 false (incluye `hoy_name_card`, `hoy_name_card_saves`, `hoy_name_later_hides`, `hoy_name_later_sticks`); errores []; exit 0 |
| `botonestest.py` | 14 claves (320/360/390 × día/noche × pestañas, 15 hojas, Armá tu plan); `fuera` [] y `cortado` [] en todas; `columnas` solo los controles permitidos de Ajustes y, a 390 en Deudas, «Bola de nieve»/«Avalancha» (términos de Deudas, no de Hoy; los quita D3-A en el carril 2); errores []; exit 0 |
| `v727test.py` (no estaba en la lista del paso; la corrí porque el constructor avisó) | **falla**: 5 casos (B2); en la base pasaba |
| `v729test.py` (ídem) | **se cae** en la línea 29 (B2); en la base ya fallaban 4 casos ajenos a este paso |
| copias adaptadas a `#untilCard .puerta` | v727 pasa entera; v729 vuelve a los mismos 4 fallos de la base |

## Pruebas del constructor: ¿debilitadas?

No. `git diff 59f6614..3768b5e -- pruebas/`: ningún `assert` quitado, ningún caso borrado. `hoytest`: `steps_before_until` → `cards_order` (verifica el orden nuevo y que la lista y los pasos no estén en pantalla con los datos de ejemplo) + 2 casos nuevos. `v725test`: abre la hoja antes de leer `#payList` y la cierra; `rev_pay_keeps_scroll` sigue midiendo que la página no sube. `journey`: `reminder_button` acepta la puerta de una deuda o el botón de la hoja (sigue exigiendo que exista). `nametest`: 4 casos nuevos. `botonestest`: `shMonth()` entra en la lista (15 hojas).

## Otras verificaciones

- `(?<`: 0. `esc()` en `next.d.name`, en las filas de la hoja y en el `id`; la tarjeta del nombre no pinta texto del usuario; el saludo ya usaba `esc`.
- Tamaños: ningún elemento con texto bajo 14 px en Hoy ni en la hoja del mes (11 escenarios × 2 anchos × 2 temas).
- Desbordes: `scrollWidth` = ancho y 0 elementos fuera en todos los escenarios, incluidos nombres de 62 caracteres a 320 de noche (`adv-hojames-largo-320-dark.png`) y la tarjeta del nombre a 320.
- Errores de consola: [] en todos los contextos de `adv.py` y `adv2.py`.
- Textos viejos: «Lo que sigue» / «Next up» y «horas de tu vida» / «hours of your life» no quedan en pantalla (solo en comentarios del código).
