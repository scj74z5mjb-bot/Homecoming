# Verificación adversarial de v7.50 · lente «romper-campos»

Base: rama `claude/dreamy-faraday-wt46rh` en 9666926 (app = v7.50, `homecoming-v7.50`). Commits revisados: 557af4a…cb79a7d (`git show` de cada uno).
Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-68`. No toqué la app. Parche: vacío (`romper-campos.patch`).
Scripts y salidas: `…/scratchpad/v751/verificacion-v750/rc/` (`pA`…`pT`, `.json`). Chromium 1194, reloj fijo 2026-09-30 10:00 (-06:00), es-CR.
Línea base: `campostest.py` y `presupuestotest.py` pasan en este worktree, sin errores de consola.

## Lo corto

- **13 hallazgos confirmados y 3 plausibles.** Ninguno tumba la app ni ejecuta HTML: `esc()` aguantó todo.
- **Una sola regresión de v7.50:** un pago de 21 dígitos ya no se guarda (bien), pero la vista previa sigue prometiendo «Bajan ₡620,000… 74 horas» y «Confirmar» no hace nada, sin mensaje (rc-04).
- **Lo más serio no es nuevo, pero ningún arreglo lo cerró:**
  - **rc-01.** Un carácter invisible pegado junto al monto (U+200E, U+200B, U+202A…) divide entre mil. «₡950.000‎» de salario se lee como ₡950. Con eso se regalan 6 stickers de horas, y se quedan aunque corrijás el salario y recargués. El campo se ve perfecto.
  - **rc-02.** Con 21 dígitos justos, seis campos se llenan solos con «1e+21». Si tocás «Guardar» sin cambiar nada, queda 121. En Lo básico eso regala fund1–fund3 para siempre.
- **Cuatro arreglos dicen más de lo que hacen:**
  - **a2 (rc-03).** Un pago de 22 dígitos sí se guarda si los intereses también tienen 22 dígitos. Regala pay1 y ontime1.
  - **a3 (rc-05, rc-06).** Del archivo y del otro teléfono siguen entrando el mes 13 («Marchamo undefined») y claves que faltan («NaN h»). El plan pedía normalizar payday, due y month, y eso no se hizo.
  - **a7 (rc-09).** No quita los controles C1 ni varios invisibles. Una deuda puede quedar con nombre vacío: «Bajan ₡50,000 de . Eso son…».
  - **a13 (rc-08).** El presupuesto todavía muestra «₡∞» y «NaN %»: un ingreso finito por semana se desborda.

## Hallazgos

Formato: id · severidad · estado · ¿regresión de v7.50? Cada uno trae repro exacto, evidencia y arreglo. Las claves de la evidencia están en `rc/*.json`.

### rc-01 · media · CONFIRMADO (que pase en un iPhone real: PLAUSIBLE) · no es regresión (v7.49 igual)
**Un invisible pegado junto a un monto lo divide entre mil.**
- **Repro:** Ajustes → Salario. Pegá `₡950.000` seguido de U+200E (LRM) → Guardar. Probé fill, type y pegar, a 390 y 320.
- **Evidencia (`pT.json`):**
  - Hoy dice «₡3,320,000 · a ₡5 la hora».
  - `S.earned` pasa de `[pay1,ontime1,h8]` a `[…,h40,h173,h346,h519,h1038,h2076]`.
  - Corregís a 950000 y recargás: los 6 stickers siguen.
  - Lo mismo en Ya pagué: «₡150.000‎» guarda 150 (`pB.json`, 6 combinaciones).
- **Tabla de `num()` (`pA`).** Dan 150 en vez de 150.000: U+200B, U+200E, U+2066/2069, U+202A/202C y U+00AD. Leen bien: U+FEFF, U+202F y U+2009, porque `\s` los cubre.
- **Presupuesto:** `numD` hace lo mismo.
- **De dónde sale:** Android envuelve los números con U+202A/U+202C al copiar, y WhatsApp mete U+200E. Esto último no lo probé en un iPhone.
- **Arreglo sin cambio visible:** en la primera limpieza de `num()` (index.html:1534) y de `numD` (presupuesto.html:144), quitar también `[­​-‏‪-‮⁠-⁤⁦-⁩﻿]`. Es el mismo tipo de arreglo que a4 («¢»). Sin lookbehind.

### rc-02 · media · CONFIRMADO · no es regresión (a9 incompleto)
**Con 21 dígitos justos el campo se llena con «1e+21», y guardar sin tocar deja 121.**
- **Por qué pasa:** `String(1e21)` es «1e+21» y `num()` lo lee como 121. a9 lo arregló solo en `wizFill` y en el aguinaldo.
- **Repro y evidencia (`pB` B3, `pD` D2/D3, `pN`), igual en los 3 modos y en los 2 anchos:**
  - Ajustes → Lo básico = 21 nueves → Guardar. Abrís la hoja «Lo básico» y tocás Guardar sin tocar nada: `essentials` pasa de 1e21 a **121**.
  - Pago al mes (`bAmt`) 21 nueves → reabrir → Guardar: budget queda en mins + **121**.
  - Bienvenida, deuda = 21 nueves → Siguiente → Atrás (el campo dice «1e+21») → Siguiente: `onbData.debt` = **121**.
  - Armá tu plan, paso 2 (`wBudget`) y paso 3 (`wFund`): adelante, atrás, adelante sin tocar → **121**.
  - Ya pagué con un mínimo de 1e21 ya guardado: `pTotal` viene «1e+21» → Confirmar guarda un pago de **₡121**.
- **Sticker regalado (`pS`):** después de la bienvenida, Lo básico de 21 nueves, «Agregué» ₡50.000 al ahorro, y Guardar en Lo básico sin tocar. Eso da fund1, fund2 y fund3. Corregís a 800000 y recargás: siguen.
- **Arreglo sin cambio visible:** escribir los valores con `fmtIn` en `field()` (index.html:1537) y en `value=` de `onbIn`, `wBudget` y `wFund`. Quien escribe bien ve el mismo número.

### rc-03 · media · CONFIRMADO · no es regresión (a2 incompleto; el spec dice lo contrario)
**Un pago de 22 dígitos se guarda si los intereses también tienen 22 dígitos.**
- **Repro:** Ya pagué → Total = 22 nueves, Intereses = 22 nueves → Confirmar.
- **Evidencia (`pD` D1 y `pK`, 3 modos × 390/320):**
  - Se guarda `{total:1e22, interest:1e22, ins:0}` con capital 0.
  - El historial dice «Pagaste en total ₡10,000,000,000,000,000,000,000» y el CSV, `"1e+22"`.
  - En un usuario recién salido de la bienvenida regala **pay1 y ontime1**, y Hoy pone «pagado el 30».
- **El spec dice otra cosa:** nota v7.50 a2: «un pago de 20 dígitos o más (o un IBAN pegado) no se guarda».
- **Arreglo sin cambio visible:** en `payConfirm`, no guardar si `tot`, `i` o `ins` ≥ 1e19, igual que hoy con los otros pagos imposibles. Es lo mismo que el spec ya dice.

### rc-04 · baja · CONFIRMADO · **SÍ es regresión de v7.50**
**Pago rechazado en silencio, con una vista previa que dice otra cosa.**
- **Repro:** Ya pagué → Total = 21 nueves.
- **Lo que pasa (`pB` B1, `pZ`):**
  - La vista previa dice «Bajan ₡620,000 de Tarjeta BAC. Eso son 74 horas a casa».
  - Confirmar no hace nada: la hoja sigue abierta y no hay mensaje.
  - En v7.49 se guardaba; ahora no.
- **Qué decía el plan:** a2 pedía mostrar `pay_bad`. Pero ese texto dice «Los intereses y las pólizas no pueden ser más que el pago.», que no calza.
- **Necesita decisión de Wilmer:** un texto propio, como b2-2 `num_big`. Mientras tanto, sin texto nuevo: que `upd()` use la misma condición que `payConfirm` y deje la vista previa vacía cuando no se va a guardar.

### rc-05 · media · CONFIRMADO · no es regresión (a3 y a14 incompletos)
**Lo que llega de afuera no se normaliza.**
- **Mes del gasto del año.** Con 13, 0 o 2,5, desde un `.json` o desde el otro teléfono (`okShared` → `applyShared`):
  - Tu plata dice «Marchamo **undefined** ₡210,000».
  - La hoja dice «Se paga en **undefined**: faltan 5.5 meses.» (`pE`, `pE3`).
- **Día de pago 15,5 ya guardado** (lo guardaba v7.49; R8-05: «hay teléfonos con payday 15.5»):
  - Hoy dice 15 y el calendario 16 (`pD` D5, `pZ`).
  - Recargar no lo cambia: a14 solo redondea al guardar en Ajustes.
- **Qué decía el plan:** a3 decía «payday, due y month se normalizan (redondear y acotar), no se rechazan». No se hizo.
- **Arreglo sin cambio visible:** normalizar en `load()`, `restoreFromFile`, `applyShared` y `syncJoin`. `month` redondeado entre 1 y 12; `payday` y `due` redondeados entre 1 y 31.
- **Corpus:** un chequeo así rechaza 0 de 481 estados de las 84 versiones (`pR2`). Normalizar es todavía más seguro que rechazar.

### rc-06 · media · CONFIRMADO · no es regresión (a3 incompleto)
**Una clave que falta pasa donde `null` no pasa.**
- **Repro:** un `.json` (o el otro teléfono) con un pago sin la clave `interest`, o sin `ins`.
- **Evidencia (`pE2`, `pE3`):** se aplica.
  - Hoy: «Ya de vuelta en casa **NaN h**».
  - Progreso: «**NaN NaN h** horas en casa».
  - Una deuda sin `balance`: «Son **NaN** horas de tu trabajo».
  - El ahorro sin `balance`: «**NaN** de 3 meses».
- **Qué dice el spec:** a3: «pagos con intereses o póliza en null no entran». Pero ausente no es null: `p0()` acepta `undefined`.
- **Arreglo sin cambio visible:** en `okShared`, exigir `typeof==='number'` en `interest` e `ins` de pagos, `balance`/`min`/`apr`/`due` de deudas, `amount`/`month` de gastos del año y `fund.balance`.
- **Corpus:** contra 481 estados de las 84 versiones de `index.html` (sample, demos y un uso con pago y extra), esa regla rechaza **0** (`pR2.json`).

### rc-07 · baja · CONFIRMADO · no es regresión (sigue abierto, b1-1 / b2-3 / b2-4 / b2-9)
**Infinity y notación científica en pantalla.**
- Ajustes: Salario = 308 nueves + Horas = «0,5» → Hoy dice «a **₡∞** la hora», y el documento mide 6028 px de ancho a 390 y a 320 (`pD` D4).
- Lo mismo con `hours: 5e-324` desde archivo u otro teléfono: `okShared` lo acepta porque es > 0 (`pE`, `pE3`).
- ¿Y si…? → Aumento: «Un 1e+21% son ₡14,500,…», «Un 1e-7%» y «Un 1e+308% son **₡∞**» (`pM`).
- **Nota:** `money()` ahora muestra NaN como «₡0» (v7.49 decía «₡NaN»). Ya no se ve el error, y las pruebas que buscan «NaN» en montos ya no lo encuentran.
- **Necesita decisión de Wilmer:** los topes de b1-1, b2-3, b2-4 y b2-9.

### rc-08 · baja · CONFIRMADO · no es regresión (a13 incompleto)
**El presupuesto todavía muestra ∞ y NaN.**
- **Repro:** «Usar un ejemplo» → Armar → ingreso de Ana = 308 nueves (finito, `numD` lo acepta) → «Cada» = por semana.
- **Evidencia (`pG`, 3 modos × 390/320):**
  - «Te queda **₡∞**».
  - «Su parte de lo de los dos (**NaN %**) **−₡0**».
  - Quincenas y 6 meses con ₡∞.
- **Por qué pasa:** ×52/12, o la suma de dos montos así, se desborda. a13 solo atajaba 400 nueves.
- **Necesita decisión de Wilmer:** es el tope de b1-4. Sin tope no hay arreglo limpio.

### rc-09 · baja · CONFIRMADO · no es regresión (a7 incompleto)
**Nombres «vacíos» con caracteres que `cleanName` no quita.**
- **Repro:** «Cambiar» deuda → Nombre = `\u0085\u0090\u009b` (controles C1), o `⠀ㅤ﻿⁠᠎͏`, o `؜؜`.
- **Evidencia (`pC`, 3 modos × 390/320):**
  - Se guardan tal cual y la fila se ve vacía: «Bajan ₡50,000 de . Eso son 6 horas a casa.».
  - En la bienvenida, el nombre C1 da «**, tu saldo es información…**» y «Hola, » con nada después (`pM`).
  - El `.ics` lleva U+0085 (NEL).
  - Los controles C0 sí se quitan y caen al nombre por defecto. Eso funciona.
- **Arreglo sin cambio visible:** ampliar la clase en `cleanName` e `icsEsc` (index.html:1159 y 1707) y en `presupuesto.html` con `\u007F-\u009F­͏؜ᅟᅠ᠎⁠-⁤ㅤ﻿ﾠ`. U+2800 lo dejaría fuera porque es braille real; eso decide Wilmer.

### rc-10 · baja · CONFIRMADO · no es regresión (al lado de a14)
**El día de pago con coma y 3 o más decimales se lee como miles.**
- **Repro:** Ajustes → Día de pago «15,4999» o «15,499» → `S.payday = 31`. «Cambiar» deuda → día «8,999» → `due = 31` (`pB` B2, 3 modos × 390/320).
- a14 solo cubre «15,5».
- **Arreglo sin cambio visible:** en `sPay` y `dDue`, leer la coma como decimal antes de redondear (un día nunca tiene miles). Los valores raros («a», «15 y 30») siguen en b1-3.

### rc-11 · baja · CONFIRMADO en Chromium; uso real PLAUSIBLE · no es regresión
**«Confirmá tu clave» corta lo pegado en 48 caracteres.**
- **Repro:** pegar «Mi clave de Homecoming: XXXX-…-XXXX» (63 caracteres).
- **Lo que pasa (`pI`):** el campo queda en «…GHJK» y dice «No coinciden. Revisá tu clave.».
- **Arreglo sin cambio visible:** subir `maxlength` de `#syConf` (por ejemplo a 200). `slice(-4)` ya toma lo correcto.

### rc-12 · baja · CONFIRMADO el mecanismo; frecuencia PLAUSIBLE · no es regresión
**Con teléfonos de versiones mezcladas, una deuda real «Todas mis deudas» se puede borrar.**
- **Por qué pasa:** v7.49 borra `onb` al terminar Armá tu plan. Una deuda real con ese nombre que llega sin marca cae al chequeo por nombre.
- **Evidencia (`pP`):** una deuda «Todas mis deudas» de ₡620.000 sin `onb` no aparece en el plan, y al terminar desaparece.
- **Arreglo sin cambio visible (opción):** sin marca, tratarla como de la bienvenida solo si además tiene la forma de la bienvenida (`type:'loan'`, `apr:20`, `due:15`) y ningún pago apunta a ella. Decide Wilmer si vale.

### rc-13 · baja · PLAUSIBLE (el archivo, CONFIRMADO; no abrí Excel ni Numbers) · no es regresión
**El CSV de pagos de la app pasa fórmulas tal cual.**
- **Repro:** deuda llamada `=HYPERLINK("https://ejemplo.invalid","Ver")` → el CSV trae `"=HYPERLINK(""https://…"",""Ver"")"` sin apóstrofo (`pP`).
- `presupuesto.html` ya pone el apóstrofo.
- **Arreglo sin cambio visible:** el mismo `c()` del presupuesto en `csv()` (index.html:1468).

### rc-14 · baja · CONFIRMADO · no es regresión
**`okFile` no revisa `name`.**
- Un `.json` con `"name":{"a":1}` da «Hola, **[object Object]**» (`pE`).
- Con `name` de 6 millones de letras, se aplica en memoria pero `localStorage` no se escribe, y al recargar vuelve lo anterior.
- **Arreglo sin cambio visible:** `okFile` exige que `name` sea texto o no venga, y limpiarlo con `cleanName(...).slice(0,30)` al restaurar.

### Ya conocidos que siguen igual (para que no se pierdan)
- **Nombre de 6.000.000 de letras** en «Cambiar» deuda (fill y pegar, 390/320; `pH`): queda en memoria y `localStorage` no se escribe. El pago que hacés después también se pierde al recargar (memoria 6 pagos, almacenamiento 5). Es g8-A6 → b2-11.
- **«¢-5.000» → ₡5 y «₡1e3» → ₡13** en Ya pagué, 3 modos × 2 anchos. Cinco «Me cayó plata extra» de «¢-5.000» regalan **extra1, s_double y extra5** (`pK`). b1-2 (menos de ₡1) no lo ataja: hace falta b1-1, que rechaza el «-».
- **«¢١٥٠٬٠٠٠» (dígitos árabes):** da 0 y el pago no se guarda, sin aviso. «1٥0.000» da 10. «₡ 1.000.000,999» da 0. Todo eso es b1-1.

## Lo que probé y aguantó

- **a1:** «Todas mis deudas» y «  All my debts  » nuevas sobreviven (lo cubre campostest). Fuera de rc-12, no encontré otra forma de borrarlas.
- **a4 y espacios:** «  ¢ 150.000  », «¢ 150.000» con U+202F y U+2009 → 150000. Nombre solo U+FEFF → se trata como sin nombre.
- **a6:** no apareció «₡-0» ni «-0 h» en las 4 pestañas en ninguna corrida. Sí apareció «−₡0» en el presupuesto, por NaN (rc-08).
- **a8:** nombres `{{hours}} {na{name}me} {amount}{months}{n}`, `$& $1 $\` $' $$`, `{__proto__}{constructor}{toString}`, `\u0001 0 \u0002` y «1». Salen literales en la vista previa de Ya pagué, en Deudas y en el .ics, en 3 modos × 2 anchos.
- **a10:** con un servidor local en un puerto al azar, ya apagado, en 3 modos × 2 anchos:
  - confirmar con las últimas 4 en minúsculas y «l» por 1 → se activa;
  - unirse con la clave de 32 en minúsculas, «o» por 0 e «I»/«l» por 1 → conecta con la misma clave;
  - unirse con el código de 10 en minúsculas, «o» por 0 y « – » en medio → conecta.
- **a12:** sin hallazgos nuevos.
- **a3 contra el corpus:** el `okShared`/`okFile` de v7.50 no rechaza ninguno de 481 estados sacados de las 84 versiones de `app/index.html` (`pR.json`). El commit de a3 no dice si se corrió el corpus de 3.994 que pedía el plan; este corpus es más chico.
- **Anchos:** nombres de 300 «W» en deuda y gasto del año, y tu nombre de 30, a 320 px: ni el documento ni las 7 hojas que abrí se desbordan (`pQ`).
- **Maxlength de tu nombre:** pegar 29 letras y un emoji en «Tu nombre» no parte el emoji: Chromium lo deja fuera entero.

## Skills
No cargué ninguno:
- **docs y artifact-design:** el entregable es un `.md` en una ruta fija para el orquestador; no se publica.
- **code-review:** aplica a medias, porque revisa diffs. No lo corrí porque esta tarea era romper desde afuera con pruebas, y la tarea #44 ya lo corre por grupo de commits; correrlo aquí duplicaba.
- **Los demás (dataviz, pdf, xlsx…):** no aplican.

## Cómo llegué aquí
- **Qué supuse.**
  - Que la versión que vale es la de la rama `claude/dreamy-faraday-wt46rh`. El worktree arrancó en otro commit y lo apunté a esa rama; en `app/` no cambió nada después de cb79a7d.
  - Que «pegar» en Chromium con Ctrl+V se parece a pegar en Safari. `maxlength` y el manejo de invisibles podrían variar en iOS.
- **Qué pesé más.**
  - Datos que se rompen sin que la persona lo vea (rc-01, rc-02), y stickers que se quedan para siempre.
  - Después, lo que contradice lo que el spec dice de v7.50 (rc-03, rc-05, rc-06).
  - Separé con cuidado qué es regresión: comparé los casos clave contra v7.49 (`pZ`). Solo rc-04 es nuevo.
- **Dónde tengo dudas.**
  - Qué tan seguido llega un invisible pegado en un iPhone real (rc-01). Sé que pasa en Android y en WhatsApp, pero no lo medí aquí.
  - Excel y Numbers con el CSV (rc-13): no los abrí.
  - El corpus de 481 estados es más chico que los 3.994 de v7.45. Da confianza, no garantía.
- **Sesgos.**
  - Busqué donde ya sabía que `num()` y `String(número)` fallan. Eso me pudo llevar a darle más peso a los números que a otras rutas.
  - Las entradas de 21+ dígitos son absurdas a propósito. Las marqué medias y no altas por eso, aunque regalan stickers.
