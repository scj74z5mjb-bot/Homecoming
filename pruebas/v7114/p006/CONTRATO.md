# CONTRATO · lo que las pruebas de «¿Ya pagaste?» (P006) esperan encontrar en la página

Escrito por quien hizo las pruebas, desde el spec 6bo, SIN ver el código. Lo que el spec no fija (nombres de claves, ids, atributos) está marcado **[acordar]**:
es lo que la prueba espera; si el que construye prefiere otro nombre, lo cambia aquí y en `_p006.py` (un solo lugar: `LEER_TARJETA`, `LEER_HOJA`, `GEOM`) antes de correr.
Lo que ya existe en la v7.114 sin P006 no se repite aquí (`monthPayments`, `paydays`, `shMonth`, `.mp-row`, `#mpPay`, `[data-action=pay-confirm]`, `[data-action=pay-all]`, `esc()`, `I18N`, `S`, `save()`).

## 1. Estado (`S`)
| Campo | Qué es | Spec |
|---|---|---|
| `S.nudge.yp` | La marca: `localISO(paydays().next)` al contestar («Sí», «Todavía no»). Una marca que no es `AAAA-MM-DD` cuenta como «no hay marca». Hoy `load()` solo deja pasar `inst`, `bk`, `k36` de `S.nudge`: hay que dejar pasar también `yp`, `ypR`, `ypP`, `ypS` (cada una pasada por el mismo `day()`). | 6bo.2 r6 |
| `S.nudge.ypR` | «Recordame»: hoy + 3 días (fecha del teléfono, `AAAA-MM-DD`). | 6bo.5 r1 |
| `S.nudge.ypP` | «Recordame»: `localISO(paydays().next)` del momento. Si es distinta del siguiente día de pago de hoy, `ypR` se olvida. | 6bo.5 r1 y r4 |
| `S.nudge.ypS` | «Sí»: la fecha de hoy (`AAAA-MM-DD`). Para «Anotar» (el día siguiente, una vez). | 6bo.6 r5 |
| `S.diaOk` | `true` = contestó «¿Te pagan el 30?» (o terminó la bienvenida con su día). Cualquier otro valor se borra en `normPlan`. Está en `SH_KEYS` (`SH_KEYS.includes('diaOk')`). | 6bo.8 b r4, a r4 |
| `p.mes` (en `S.payments[]`) | `'AAAA-MM'`, solo en un pago anotado desde la hoja de «Sí» para una fila del mes siguiente. La fecha del pago es la de hoy (o la que se eligió en «Ya pagué»). Los pagos de siempre no lo traen. Un archivo con `mes` mal formado, de otro año o que no es el mes siguiente al de su fecha: se borra (`cleanPays`/`okFile`), el archivo entra. | 6bo.7 r1, r7 |
| `S.payday` | Al terminar la bienvenida: el día escrito (1 a 31); antes siempre 30. | 6bo.8 a r4 |
| `S.nudge` al terminar la bienvenida | `onbFinish` guarda `S.nudge = {yp: localISO(paydays().next)}` y `S.diaOk = true`. | 6bo.2 r8 |
| «Borrar todo» / restaurar | «Borrar todo» borra `yp`, `ypR`, `ypP`, `ypS`. Restaurar un archivo deja las de este teléfono (como `inst`/`bk`/`k36`); `diaOk` sí viaja. | 6bo.10 |

## 2. La tarjeta de Hoy (`.card.nudge`)
- Es `<section class="card nudge" id="ypCard">` **[acordar el id; la prueba la encuentra por la clase y por el título]**, dentro de `#view`, en Hoy, debajo de la pila del pago y arriba de «Anotar un pago extra».
- **Título** (texto 1): `I18N[lang].yp_t` = «¿Ya pagaste?» (opción Q) **o** `I18N[lang].yp_tU` = «¿Ya pagaste lo que vence hasta el {date}?» (opción U, `{date}` con `date_dm`). La prueba busca la tarjeta por el título (el principio del texto de `yp_t` o de `yp_tU` antes de `{`) y acepta cualquiera de los dos. Elemento: `[data-yp-t]` o el primer `.nudge-q` **[acordar]**.
- **Filas**: una por pago, en orden de fecha, cada una `[data-yp-row="<id de la deuda>"][data-mes="AAAA-MM"]` **[acordar]**. Dentro: `[data-yp-n]` (el nombre, con `esc()`), `[data-yp-d]` (la fecha con `date_dm`, ES «20 de octubre», EN «October 20») y `[data-yp-a]` (el monto con `money()`). Una sola columna de cajitas. A 360 px o más: nombre y fecha a la izquierda, monto a la derecha, todos los montos con el mismo borde derecho; por debajo de 360 px: nombre, monto y fecha en columna y los montos alineados a la izquierda.
- **Botones** (`<button>`, texto exacto, ES): la primera vez **«Sí»** y **«Recordame»**; la segunda vez («por última vez») **«Sí»** y **«Todavía no»**; la forma «Anotar» (una sola vez, el día siguiente al «Sí» cerrado sin anotar) solo **«Anotar»** (`pp_add`, ya existe: «Anotar» / «Log it»). En EN el texto sale de `I18N.en.yp_yes`, `yp_later`, `yp_still`, `pp_add`.
- No sale en: bienvenida, Armá tu plan (abierto o recargado), recorrido abierto o a medias (`tourI >= 0`; `!S.toured && S.tourStep.t==='today'`), `S.demo`, con el aviso del día 1 (`#k36Card`) en pantalla, con «¿Te pagan el 30?» en pantalla, sin deudas con saldo (₡1 o más), con todas las filas pagadas. Mientras sale, las tarjetas de instalar y de copia esperan.

## 3. Claves del diccionario (ES y EN, paridad 1:1, mismos `{marcadores}`)
| Clave | ES | Texto del spec |
|---|---|---|
| `yp_t` y/o `yp_tU` | «¿Ya pagaste?» / «¿Ya pagaste lo que vence hasta el {date}?» | 1 (Q / U) |
| `yp_yes` | «Sí» | 2 |
| `yp_later` | «Recordame» | 3 |
| `yp_ok` | el aviso corto de «Recordame» (la prueba solo exige que, tras tocar «Recordame», `document.body` lo contenga: toast o línea) | 4 |
| `yp_still` | «Todavía no» | 5 |
| `yp_sheet` | «Pagos hasta el {date}» (`{date}` con `date_dm`: el día antes del siguiente día de pago) | 6 |
| `yp_d30` | «¿Te pagan el 30?» | 7 **[acordar: el spec no numera cuál es]** |
Ya existen y se usan sin cambio: `pp_add`, `r_change`, `f_payday`, `wz_err_due`, `ob_err`, `paid_btn`, `rem_btn`, `mp_to_pay`, `pa_paid`, `save`.

## 4. La hoja de «Sí» («Pagos hasta el {date}»)
- Se abre en `#sheet` (`.open`), con `<h3>` = `yp_sheet`. Es la hoja de `shMonth` con las filas de la ventana: `#mpHero` con «Por pagar» y «Pagaste» (en ese orden: los dos montos de `money()`), `.mp-row[data-id][data-mes]` (las pagadas con `.done`; en una fila de un mes siguiente cuya deuda tiene una fila de este mes sin pagar, el selector `.mp-pick` va `disabled`), `#mpPay` con `data-id` y `data-mes` de la fila elegida, `[data-action=reminders]` («Recordármelos en el calendario»).
- «Ya pagué» desde una fila del mes siguiente guarda `mes`; la fecha elegida manda la fecha guardada, no el mes; los intereses y la póliza son los de ese mes (no cambian al cambiar la fecha).
- Tocar «Sí» guarda `yp` y `ypS` **antes** de abrir la hoja; cerrar la hoja (tocar afuera, arrastrar, atrás) sin anotar no guarda nada más.

## 5. «¿Te pagan el 30?» (solo con el PRO: `S.pro.on === true`)
- `<section class="card nudge" id="diaOkCard">` **[acordar]** en Hoy y en Tu plata (`savings`), con `[data-yp-t]` = `yp_d30` y dos botones: «Sí» (`yp_yes`) y «Cambiar» (`r_change`). «Cambiar» abre una hoja con el campo de `f_payday` (label con ese texto y `for`) y el botón «Guardar» (`save`).
- «Sí» (o guardar, aunque sea el 30) → `S.diaOk = true`; las dos tarjetas se van; mientras está, la de «¿Ya pagaste?» espera.

## 6. La bienvenida: el campo «Día de pago»
- En el paso «¿Cuánto te llega al mes?» (`onbStep === 4`), junto a `#onbIn`, un `<input>` con `<label for>` cuyo texto es `I18N[lang].f_payday` («Día de pago» / «Payday») **[acordar el id; la prueba lo encuentra por el rótulo]**. No filtra lo que se escribe (la prueba escribe «-5», «1e1», « 7 », «15,5» y mira lo que quedó en el campo).
- Vale `/^[0-9]{1,2}$/` y 1 a 31 (sin `num()`); si no, `#onbErr` dice `wz_err_due` y `onbStep` sigue en 4; con el monto mal también, sale primero `ob_err`.
- El día va al borrador (`localStorage[KEY+'.onb']`, `d.day` **[acordar]** como número). Recargar retoma el día; un día fuera de 1 a 31 o que no es número en el borrador se descarta y vuelve al paso del monto con el campo vacío.
