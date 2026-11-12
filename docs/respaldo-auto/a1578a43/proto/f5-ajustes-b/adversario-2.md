# Adversario · verificación 2 · Carril 2, paso 1: Puerta única + Ajustes B + bolsa de plata (spec 6l A: F4, F5, F6)

Worktree revisado: `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`, HEAD `49fab52`; ronda 1 del constructor = `51a6ef6`, `b53ad66`, `ed1b364`, `81002a8`, `49fab52` sobre los tres commits del paso). Árbol limpio. No hice commits; solo leí, probé y escribí aquí.

Veredicto corto: **los cuatro bloqueantes de la verificación 1 quedaron arreglados y no encontré ninguno nuevo. Las nueve pruebas pasan leídas valor por valor; el respaldo sigue igual detrás de «Tu respaldo ›»; nada de la matemática cambió.** Quedan solo menores (dos de ellos esperan decisión de Wilmer o van a la unión con F1).

## 1. Lo que marqué en la verificación 1, revisado primero

| Hallazgo | Arreglo del constructor | Verificado por mí |
|---|---|---|
| **B1** `v729test.py` l. 28 tocaba `#untilCard` | `pg.click('#untilCard .door')` (`51a6ef6`) | `python v729test.py`: 98 valores, 0 `false`, `errors_* []` (`adv2-out-v729test.txt`). **Arreglado.** |
| **B2** `v734test.py` leía «¢Tu plata»; VoiceOver anunciaba el símbolo | `aria-hidden="true"` en el `<svg>` de las cuatro pestañas; la prueba lee `.tab.on.lastChild.textContent` (`b53ad66`) | `python v734test.py`: 48 valores, 0 `false` (`tab_named_tu_plata` y `english_tab` en `true`). Con Playwright: las cuatro `<svg>` tienen `aria-hidden="true"`; el rótulo (`lastChild`) es «Hoy / Deudas / Tu plata / Progreso»; `innerText` de la pestaña sigue trayendo «¢» (visual, correcto) pero ya no es nombre accesible (`adv2-out-extra.txt`, `tab_aria`). **Arreglado.** |
| **B3** `v727test.py` l. 248–255 abría los ejemplos en `shSettings()` | `shMore()` en las tres líneas (`ed1b364`) + tres `#untilCard` más y el caso de teclado que yo no había alcanzado a ver (`49fab52`) | `python v727test.py`: 86 valores, 0 `false` (`demo_*`, `card_keyboard_opens`, `receipt_*_320/390`, `payday_real_end` en `true`), `errors_* []`, el assert pasa. **Arreglado.** Leí el cambio del caso de teclado: `role=button` → `tagName==='BUTTON'` de la puerta; no debilita nada: la puerta es un `<button>` real y la prueba sigue exigiendo que Enter abra el recibo. |
| **B4** «Más ›» abría con el título y «Moneda» escondidos | `openSheet()`: `if(!fo)$('sheet').scrollTop=0` después del `innerHTML` (`81002a8`) | Mi `adv_scroll.py` otra vez: `more_scroll_after_open` 0 / 0 / 0 a 430, 390, 320 (antes 168 / 203 / 427); `titleVisible true` en los tres; «Tu respaldo» en 0 (`adv2-out-scroll.txt`). Captura `adv2-mas-base-320-dark.png`: lo primero que se ve es «Más» y «Moneda». **Arreglado.** |

Efectos colaterales del `scrollTop=0` que busqué y no hay: ninguna hoja se reabre sobre sí misma estando abajo. Las únicas que se llaman a sí mismas son `shMore()` tras `currency` (la moneda está arriba), `shSettings()` tras `lang`/`theme-set` (arriba) y `shSync()` tras apagar o borrar el respaldo (empieza de nuevo). No hay `setInterval` ni refresco periódico de hojas. Las hojas con campo (`fo`) conservan su `scrollIntoView`: «Cambiar» del recibo deja `sSal` a la vista (`receipt_change_salary.visible true`, `scrollTop 78`) y guardar vuelve al recibo. `hoytest`, `v725test`, `achtest`, `wiztest` y `margenestest` las corrió el constructor en su ronda 1 con 0 `false` (`r1-out-*.txt`, leídos); yo no las repetí.

## 2. Spec 6l contra el diff completo (7e2ce8c → 49fab52), punto por punto

Sin cambios respecto de la tabla de la verificación 1: F4 (`.door` 44 px, 17 px, `--accent`, flecha, se toca la fila; puertas en Hoy, Deudas, Tu plata y la ayuda de las cuatro pestañas), F5 (idioma y tema arriba, un «Guardar», «Tu respaldo ›» sin estado, «Más ›» con moneda, ejemplos, archivos, recorrido y «Borrar todo» rojo de último, hojas de 6j intactas) y F6 (bolsa con `<text>` dinámico, mismo stroke, `aria-hidden` nuevo) **están**. Medido otra vez en inglés a 320: las puertas miden 44 px, 17 px, `right` 277–300 < 320; dentro de `.door` nada bajo 14 px (`en_*_small []`). Símbolo: ₡→¢, $→$, €→€, £→£, MX$→$ y la bolsa cambia al instante al tocar la moneda en «Más» (`currency_switch`). `(?<`: 0. I18N 781/781 `ok true`. `set_sync_h` no existe en ES ni EN; no quedan «Respaldo y otros teléfonos», «Apagado» en la puerta, «Datos» como puerta ni `.card-link`. `esc()`: el nombre con `<img onerror>` no corre (`pwn` nulo en los dos guiones; la única `<img>` de la hoja es el arte de la llave). Motor: 0 líneas del diff tocan `simulate`, `rank`, `mins`, `wizMins`, `dueMin`; `mathcheck.py` sin cambios (regla 10 no aplica).

## 3. Pruebas corridas por mí (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), valor por valor

Salidas en `adv2-out-*.txt` junto a este informe. Conté cada valor con un lector de JSON (`false` y listas no vacías).

| Prueba | Resultado leído |
|---|---|
| `botonestest.py` | 76 valores, 0 `false`; `fuera []` y `cortado []` en todas las anchuras y temas; `columnas` solo las dos `PERMITIDO` de antes (`methods-line`, `seg`); `*-errores []`; assert pasa. |
| `nametest.py` | 29 valores, 0 `false`; `errors_1/2/escape []`. |
| `journey.py` | 38 valores, 0 `false`; `toggle_failures []`, `errors []`. |
| `v710.py` | Solo los 9 `*_insurance_shown` en `false` (pólizas solo en préstamos, igual que en la base); `layout_problems []`, `errors_390/360/320 []`. |
| `invariantes.py` | i1–i8 `true`, `i6_leaks []`, i18n ES 781 / EN 781 `ok true`; undo ok; confirm cancel `open True, still 3`; tour ok; `errors []`. |
| `synctest.py` | 40 valores, 0 `false`; `off_block`, `key_fits_320`, `reset_says_copy_stays`, `deleted_on_server` `true`; `errors []`. **El respaldo sigue igual detrás de la puerta.** |
| `v729test.py` | 98 valores, 0 `false`, `errors_* []` (B1). |
| `v734test.py` | 48 valores, 0 `false`, `errors_* []` (B2). |
| `v727test.py` | 86 valores, 0 `false`, `errors_* []`, assert pasa (B3). |

Guiones míos: `adv_scroll.py` (B4), `adv_rompe.py` de la verificación 1 corrido otra vez sobre el HEAD nuevo (`adv2-out-rompe.txt`: `func-errors []`, todo igual que antes, `name-esc.pwn true` significa «no se ejecutó»: es `window.__pwn===undefined`) y `adv2_extra.py` nuevo (`adv2-out-extra.txt`): nombre accesible de las pestañas; Enter en la puerta abre el recibo y la puerta enfocada tiene `outline auto 1px`; «Cambiar» del recibo con el campo a la vista y guardar vuelve al recibo; idioma dentro de Ajustes (hoja abierta, scroll 0, título «Settings», nombre con HTML sin ejecutar); cinco monedas desde «Más» sin salir de «Más»; atrás del navegador «Más» → Ajustes (con «Guardar») → cerrado; «Tu respaldo» a 320 de noche sin desbordes (`sync_320_over []`) y con los dos botones de 6j; «Borrar todo» desde «Más» pregunta y vuelve a la bienvenida; en inglés con «Tarjeta cara» a 320: «Te quedan» de Hoy = «Lo que te queda» de Tu plata = recibo (₡93,750) y «Debés en total» = anillo (₡8,931,138). Sin errores de consola en ninguna corrida (`errors_1/2/3 []`).

## 4. Pruebas no debilitadas

Diff completo de las 10 pruebas editadas leído línea por línea (base 7e2ce8c → HEAD): mismo número de `R[...]` y `assert` en cada una (botonestest 5/5, journey 22/22, margenestest 5/5, nametest 30/30, onbtest 14/14, seguridadtest 41/41, synctest 42/42, v727test 72/72, v729test 86/86, v734test 50/50). Solo cambian selectores (`#untilCard .door`, `shMore()`, `shSync()`, `[data-action=more]` antes de `reset`), el texto «Tu respaldo» en `off_block`, el rótulo sin símbolo en v734test y `tagName==='BUTTON'` en el caso de teclado de v727test. Ningún caso borrado.

## 5. Hallazgos

### BLOQUEA
Ninguno.

### MENOR
- **M1 (sigue, espera a Wilmer)** · `until_gap` dice «Tocá para ver de dónde sale» / «Tap to see where it comes from» en la tarjeta «Hasta que te paguen» cuando no alcanza, y la tarjeta ya no se toca: la puerta está justo debajo. Es texto visible (regla 1). Propuesta del constructor: «Es lo que falta este mes para cubrir todo.» / «This is what's missing this month to cover everything.»
- **M2 (sigue)** · El símbolo dentro de la bolsa mide 9,5 px (`.tab svg .sym`). Es un glifo de ícono, no texto de lectura; se lee a 2× de día y de noche, activa y apagada (`adv2-_collage-nav.png`). Anotarlo en la unión como excepción a «nada bajo 14 px».
- **M6 (nuevo, viene de la base)** · En Ajustes y «Más» hay textos de 13 px: la ayuda del salario («Si te pagan por quincena…»), «Solo cambia el símbolo…», las descripciones de los cinco ejemplos y «Se guardan solo en este celular…». Todos son `.hint{font-size:.8125rem}`, idéntico en 7e2ce8c; este paso no los tocó. Los sube F1 (letra B, carril 1); que la unión lo verifique en estas dos hojas.
- **M7 (nuevo, opinión)** · Al volver de «Más» o «Tu respaldo» a Ajustes, Ajustes queda arriba (scroll 0), y las dos puertas están al final: quien quiera tocar la otra baja otra vez. Es el reverso del arreglo de B4 y lo di por esperable en la verificación 1; lo dejo escrito por si Wilmer prefiere que al volver se recuerde la posición (sería guardar `scrollTop` en `re` antes de abrir la hija).
- **M4 (sigue, viene de la base)** · Ajustes abierta desde el engranaje encima de la hoja de una deuda no vuelve a la deuda al cerrar; igual en 7e2ce8c.

## 6. Capturas (en esta carpeta, escala 2×; las miré una por una)
`adv2-hoy-*`, `adv2-deudas-*`, `adv2-plata-*` (base y Tarjeta cara × 430/320 × día/noche), `adv2-ajustes-*` y `adv2-ajustes-fondo-*`, `adv2-mas-*` y `adv2-mas-fondo-*`, `adv2-respaldo-*`, `adv2-respaldo-320-dark.png`, `adv2-mas-320-dark.png`, `adv2-mas-fondo-320-dark.png`, `adv2-hoy-en-320-light.png` (inglés), `adv2-nav-*` y el collage `adv2-_collage-nav.png`. Lo que vi: «Más» abre con «Más» y «Moneda» arriba a 320 de noche; «Borrar todo y empezar de cero» rojo, de último, con línea arriba y abajo; «Tu respaldo» con sus dos botones de 6j; la bolsa amarrada con «¢» legible en los ocho casos y distinta de la casa, la tarjeta y las barras. En `adv2-hoy-cards-320-dark.png` hay un aviso «Logro nuevo: Tu plan armado» tapando «Me cayó plata extra»: es la tostada de cargar el ejemplo, pasa a los 2 s y es de antes.

## Cómo llegué aquí
Primero rehíce mis propios guiones de la verificación 1 sobre el HEAD nuevo y recién después busqué lo nuevo, para no dar por arreglado lo que solo cambió de forma. Pesé más las pruebas de la suite (nueve corridas, cada `false` contado por programa) que la lectura del diff. Donde tengo dudas: M7 es opinión, no defecto, y puede que el reset del scroll sea justo lo que quiere la mayoría; y sigo sin poder medir el «¢» de 9,5 px en un iPhone real. Sesgo posible: soy el mismo modelo que el constructor y ya conocía su informe; por eso no me fié de su tabla de la ronda 1 y repetí las tres pruebas que fallaban más el guion de B4.
