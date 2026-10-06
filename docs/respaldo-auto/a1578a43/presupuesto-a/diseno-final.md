# «Tu plata» con A y tres cosas de D: diseño final (v3)

Fecha: 2026-10-03. Para 6l R («la a entonces, a ver qué tal nos va»).
Reemplaza a `diseno-v1.md` y a las v1 y v2 de este archivo (copias en `trabajo-arreglos/diseno-final-v1.md` y `trabajo-arreglos2/diseno-final-v2.md`). Aplica los 12 puntos de la revisión de Opus (sección 9b), resuelve o rechaza, con motivo, los de `critica-fidelidad.md` y `critica-reglas.md` (sección 9a) y, en v3, los de la revisión de Sonnet y la de `revisor-iphone` (sección 9d; lo rechazado, con motivo, al final de `maquetas/LEEME.md`).
**Base:** la punta de `proto/l-cambiar`, `475c08b`. Su `app/` es igual a la de `4d690b8` (v7.55): `475c08b` solo cambia `pruebas/v729test.py` y `pruebas/v734test.py`. Entre `241cbc7` y la punta, `app/index.html` cambia solo Armá tu plan (12.1) y cuatro claves `wz2_*`/`wz_plan_bad` (revisado con `git diff`): nada de Tu plata, Hoy ni el recibo. `money()` está en la línea 1384 de `app/index.html`.
**Personas:** P1–P36, T1 y T2 son **agentes simulados (el mismo modelo), no gente real**. Toda cifra de «personas» en este archivo viene de esa simulación (ronda 2, `docs/investigacion/2026-09-30/presupuesto-r2/`).
**Regla del diseño:** cambia lo que pide 6l R, más lo justo para que la cuenta cuadre. Lo demás que se ve distinto es una pregunta para Wilmer (sección 8, R1–R9; con R para no confundirlas con las preguntas 1–9 de la lista de 6l). Se construye con sus respuestas, no con las recomendadas: sin respuesta a R1, R6 y «Your month» no se empieza; las demás, sin respuesta, quedan como hoy.

**Maqueta en vivo.** `trabajo-final/mock.js` reemplaza `moneyTop()`, `vSavings()`, `freeCash()`, `shUntil()` y `TIPS.savings` en la página abierta, sin tocar archivos. `window.__V` elige la opción de cada pregunta, con las mismas letras. La medí con `trabajo-final/maqueta.py` sobre una copia de `475c08b` (`trabajo-arreglos/punta/`), en Chromium, con el reloj fijo el 3 de octubre de 2026:
- 18 estados × 320, 360 y 390 px × día y noche × español e inglés (con «What comes in each month») = **216 combinaciones**: nada se sale, ninguna palabra se parte, los montos en una columna, la cuenta cuadra, el monto del ahorro en 2 renglones, la parte de deudas sigue la regla de R6 y, sin deudas con saldo, la fila abre el historial. v3 suma tres estados: el pago del mes pasado después del día de pago, sin salario y montos con ,5 exacto.
- **Una diferencia que se acepta:** comparada con la punta en el mismo estado (`trabajo-final/renglones.py`; `maqueta.py` comparaba con «base» y marcó 2 de más), la fila del ahorro tiene un renglón más en 4 de las 216: inglés, 320 px, ahorro de $50 o ₡500. «a month» es más ancho que el monto y «Set aside your emergency savings» pasa de 2 a 3 renglones (103 → 129 px), lo mismo que ya pasa hoy en inglés a 320 con ₡60,000.
- Toques, atrás, recorrido (a 390 y a 320 × 568) y una deuda de verdad, a 390 y 320.
- Controles que tienen que fallar, y fallan (2.5).
- **Línea base corregida:** `ready(mock=False)` ahora recarga la página. Antes medía «la app» con la maqueta todavía puesta (`maqueta.json` decía 256 palabras y el ahorro a 1,112 px). Con la recarga: 264 palabras y el ahorro a 1,311 px en español; 267 y 1,264 en inglés. Son los números que este archivo ya usaba (salían de las capturas, cada una en una página nueva); los demás números no cambian.
- Resultados: `trabajo-final/maqueta.json` y `trabajo-final/maqueta.out`. Imágenes para Wilmer: `maquetas/` (sección 10).

**No comprobado en iPhone ni en Safari.** No es código construido: es la maqueta.

---

## En corto

- **Siguen dos tarjetas, como hoy.** Arriba, «Lo que te queda», el número y «Por semana…». Debajo, la lista.
- **La lista se llama «Tu mes»** (R1, opción a). Es el único «Tu mes» fuera del recorrido. Reemplaza «Cuando te pagan, en este orden» y su bajada. El número de arriba conserva su nombre.
- **La lista es la cuenta del mes:** empieza con «Te llega al mes» y termina con el total «Lo que te queda» en texto plano, con una raya más gruesa arriba. El total no se toca. Sale la línea «Lo que te queda: unos ₡9,000 por semana.» (R8).
- **La cuenta siempre cuadra:** una sola función da las partes ya redondeadas a Hoy, al recibo, a Tu plata y al paso 3 de Armá tu plan. **Va incluido (decime si no lo querés):** con céntimos, el recibo de hoy dice ₡96,817 (la cuenta exacta da 96,816.98) y sus filas restan ₡96,816; con las partes redondeadas dice ₡96,816. No es que hoy diga algo falso: redondea bien el total, pero la resta que se ve no cuadra. Cambia ₡1 en Hoy, el recibo, «por día» y «por semana».
- **Deudas terminadas** (R6): sin deudas con saldo, la parte de deudas es **lo que pagaste desde el último día de pago**; desde el siguiente día de pago, 0. Sin deudas con saldo, «Tus deudas» abre «Historial de pagos» (v3).
- **Sin «Ver de dónde sale ›» en Tu plata** (R2). La pestaña Hoy lo conserva.
- **Ahorro:** la fila dice «₡60,000 / al mes» y al tocarla baja a la tarjeta del ahorro (R4). El consejo del día pasa debajo del ahorro (R9): el ahorro empieza a 1,056 px; hoy, a 1,311.
- **«Tus deudas»** abre «Pagos de este mes» encima de Tu plata y dice «Al mes, en total» (R5).
- **Aguinaldo de los ejemplos en 0** (R7).
- **Recorrido, paso 2:** texto nuevo, porque el de hoy habla de un orden que la lista ya no tiene (sección 4, por aprobar). Ilumina la lista entera, con «TU MES» (v3).
- **Menos palabras:** la pestaña pasa de 264 a 251 en español y de 267 a 255 en inglés (con «What comes in each month»; medido en la página, con la línea base corregida).

---

## 1. Antes → después, de arriba a abajo

Datos: ejemplo «base», 390 px, 3 de octubre. «=» quiere decir que no cambia. «Rn» es la de la sección 8.

### 1.1 Encabezado (sin cambios)

Título «Tu plata» (`tab_savings`), bajada (`sav_lead`) y «¿Cómo funciona esta pantalla? ›» (`ct_help`).

### 1.2 Tarjeta «Lo que te queda» (`#moneyCard`, billetera)

| Elemento | Antes | Después | Clave |
|---|---|---|---|
| Rótulo | LO QUE TE QUEDA / NO ALCANZA POR | = | `mn_left_eb` / `mn_short` |
| Número | ₡41,292 | = (sale de las partes redondeadas) | `freeCash()` |
| Línea | Por semana: unos ₡9,000, para lo que no está en lo básico. | = | `mn_week` |
| Puerta | Ver de dónde sale › (abre el recibo) | **Se quita (R2).** Si Wilmer dice que no, queda donde está hoy | `mn_see` queda sin uso |
| Sin lo básico | «Anotá lo básico…» y botón «Anotar lo básico» | = | `until_need_ess`, `until_add_ess` |

Mide 178 px de alto; hoy, 234. Sigue siendo «número y una línea», como pidió Wilmer en v7.34, sin el enlace.

### 1.3 Tarjeta «Tu mes» (`#payOrder`, sin arte)

| # | Antes | Después | Clave | Toque |
|---|---|---|---|---|
| 1 | Rótulo CUANDO TE PAGAN, EN ESTE ORDEN | **TU MES** (R1) | **`mn_month` nueva** | — |
| 2 | Un orden sencillo para que la plata alcance. | **Se quita** | `mn_order_sub` queda sin uso | — |
| 3 | (no existe) | **Te llega al mes · ₡1,450,000 ›**, sin subtítulo | `brk_income` (la del recibo; en inglés, «What comes in each month», sección 4) | Hoja chica «Lo que te llega al mes» (`data-action="settings" data-f="sSal"`), la misma del «Cambiar» del recibo (R3). Medido: guardar 1,500,000 te deja en Tu plata y la fila, el número y el total pasan a ₡91,292 |
| 4 | Lo básico · Casa, comida, pasajes y recibos · ₡800,000 › | = | `mn_o_ess`, `mn_o_ess_s` | `shEss()` = |
| 5 | Tus deudas · Tus pagos de este mes · ₡520,000 ›. Salta a Hoy | Con deudas con saldo: Tus deudas · **Al mes, en total** · ₡520,000 ›, y **abre la hoja encima de Tu plata** (R5). Hecho: «Pagadas este mes ✓» = | `mn_o_debts`; subtítulo `wz5_row_total` (el de Deudas › Tu plan para ese número) | `shMonth()`; sin pagos del mes, `shBudget()`. Medido: también con una sola deuda; cerrar y el atrás del navegador te dejan en Tu plata. **Sin deudas con saldo (v3): `shPays()`**, «Historial de pagos» (`data-action="pays"`, la hoja que ya abre «Ver los {n} pagos» en Progreso) |
| 5b | Sale si hay deudas con saldo | Sale **si la cuenta resta algo a deudas** (la parte de deudas > 0). En el período en que terminás (R6 a): el monto es **lo pagado desde el último día de pago**, con «Tus pagos de este mes» (`mn_o_debts_s`, texto de hoy); lleva «Pagadas este mes ✓» solo si lo pagado llega al plan (la misma regla del ✓ de hoy) | — | **Historial de pagos** (v3). Antes abría «Pagos de este mes» o «Cuánto pago al mes», que cuentan por mes del calendario: con el último pago el 28 de setiembre y hoy 3 de octubre, la fila decía ₡50,000 y la hoja «Tus pagos suman ₡0… En total: ₡520,000» (hallazgo 1 de Sonnet). El historial muestra los pagos con su fecha, el del 28 arriba; no suma nada que contradiga la fila |
| 6 | Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000 › | = · **₡60,000 / al mes** (dos renglones) (R4) | `mn_o_fund`, `mn_o_fund_done` / `mn_o_fund_s`; monto `per_mo_amt` con espacio duro (sección 4). En 0: «lo que puedas» = | **Baja a la tarjeta del ahorro** (`data-action="tab" data-scroll="fundCard"`, como «Gastos del año») (R4). Medido: la tarjeta queda a 198 px del borde, con ₡1,800,000 y «Agregué» a la vista |
| 7 | Gastos del año · Una parte cada mes · ₡28,708 › | = | `mn_o_year`, `mn_o_year_s` | Baja a su tarjeta = |
| 8 | Lo que te queda: unos **₡9,000** por semana. | **Se quita** (R8). Lo reemplaza el total. «Por semana» queda una vez, arriba | `mn_o_rest` queda sin uso | — |
| 9 | (no existe) | **Total: Lo que te queda · ₡41,292.** No alcanza: «No alcanza por · ₡108,708». Solo si hay lo básico | `mn_left_eb` / `mn_short` | **Ninguno** |
| 10 | El ✓ aparece solo cuando anotás el pago o lo que apartaste. | = | `mn_o_hint` | — |

**El total no es una fila** (hallazgo I3):
- Es un `div` con id `mnTot`: sin `button`, `tabindex`, `role`, cuadrito, ✓ ni cambio al pasar el dedo.
- Raya de 2 px con el token `--line` arriba. Las filas se separan con 1 px de `--hair`. Se lee como el total de un recibo.
- Etiqueta y monto en negrita. El monto queda en la columna de los de arriba (se reserva el ancho de la flecha, sin dibujarla).
- Medido: tocarlo no abre nada ni cambia de pestaña.

**El monto del ahorro, siempre en dos renglones** (hallazgo 2 de reglas):
- La columna del monto de esa fila se angosta (`width:min-content`). Solo sin monto («lo que puedas» / «what you can») lleva además `min-width:5em`, para que esas palabras no salgan una por renglón (v3, de `revisor-iphone`: con `min-width:5em` siempre, a 320 la columna medía 85 px, «₡60,000» 64, y «Apartá tu / ahorro de / emergencia» salía en 3 renglones, fila de 129 px; ahora 2 renglones y 103 px, como la punta).
- `per_mo_amt` lleva espacio duro entre «al» y «mes».
- Medido: con solo `min-width` sale «₡60,000 al / mes»; con el espacio duro, «₡60,000 / al mes». Igual en inglés, con $50, ₡500 y ₡1,234,567.
- De paso arregla un defecto de hoy (va incluido): a 320 px, con «lo que puedas» y «Apartado ✓», «emergencia» se partía (medido en la app sin maqueta).

**Lo que se ve al abrir (390 × 844):** «LO QUE TE QUEDA», ₡41,292, la semana, «TU MES», «Te llega al mes», «Lo básico» y «Tus deudas». Hoy se ve hasta «Lo básico».

### 1.4 Lo que sigue en Tu plata

| Tarjeta | Cambio |
|---|---|
| «Ahorro de emergencia» (`#fundCard`) | Ninguno por dentro. Sube: empieza a 1,056 px (hoy, 1,311) |
| Consejo del día (`#moneyTip`) | **Pasa debajo del ahorro**, antes de «Gastos del año» (R9). Sin moverlo, el ahorro empezaría a 1,227 px |
| «Gastos del año» (`#yearlyCard`) | Ninguno. «₡17,500 al mes» lleva el espacio duro; no cambia cómo se ve a 320–390 (medido) |
| «Tu aguinaldo» | Ninguno. Solo cambian los ejemplos (R7) |

### 1.5 Recorrido («¿Cómo funciona esta pantalla?», `TIPS.savings`)

| Paso | Antes | Después | Textos |
|---|---|---|---|
| 1 | Ilumina `#moneyCard` | = (la tarjeta se llama «Lo que te queda», como el título del paso) | `ct_mn1_t`, `ct_mn1_b` / `ct_mn1n_b` = |
| 2 | Ilumina `#payOrder .row-btn` (hoy, «Lo básico») | **La lista entera** (`#payOrder`, v3): «TU MES» y las filas. Antes (v2) iluminaba solo «Te llega al mes» y el texto hablaba de toda la lista (hallazgo 4 de Sonnet) | **Texto nuevo, por aprobar:** `ct_mn2_t` «Tu mes» / «Your month»; `ct_mn2_b` «Lo que te llega, menos lo que sale, es lo que te queda.» / «What comes in, minus what goes out, is what you have left.» |

- **Por qué:** hoy el paso 2 dice «Cuando te pagan» y «Seguí este orden. El ✓ sale solo cuando anotás el pago o lo que apartaste.». La lista ya no es un orden sino la cuenta, y se llama «Tu mes». El ✓ lo sigue explicando la línea de abajo de la lista (`mn_o_hint`), así que el paso no lo repite. El cuerpo pasa de 14 a 12 palabras y el título de 3 a 2.
- El título «Tu mes» del paso nombra la misma lista que ilumina: no es un segundo lugar.
- Medido en la maqueta: paso 1 de 178 px. Paso 2 (`maquetas/t1-textos-recorrido.png`): a 390 cabe la lista entera y la tarjeta va debajo; a 360 y a 320 × 568 la app la trata como «muy alta» (spec 6l G): el marco corta entre dos filas (a 320, después de «Tus deudas») y la tarjeta va abajo. En los tres anchos, en español e inglés, «TU MES» y «Te llega al mes» quedan dentro del marco y la tarjeta no tapa «TU MES» (en v2 lo cortaba por la mitad). No se reinicia `S.tips.money`.
- Si Wilmer no aprueba el texto: queda el de hoy y el paso 2 ilumina «Lo básico» (`#payOrder [data-action=ess]`), como en v1.

### 1.6 Hoy y el recibo

| Dónde | Cambio |
|---|---|
| Hoy, `#untilCard` | Ninguno en el diseño. El número sale de las mismas partes redondeadas y sigue la regla de la R6 |
| Recibo `shUntil()` | Título «Te quedan…» y nombres de las filas = (en inglés, «Take-home pay» pasa a «What comes in each month» si se aprueba, sección 4). Usa las mismas partes. Con la R6 (a), «Pago a deudas» muestra lo pagado en el período en que terminás (−₡50,000 en el ejemplo) y no sale cuando esa parte es 0, como ya pasa con «Ahorro» en 0 |
| Armá tu plan, paso 3 (`wizFundPreview`) | «Te quedan {free} al mes…» resta las partes redondeadas. No medido en la maqueta; lo cubre r05 |

### 1.7 Si Wilmer elige otra opción

| Respuesta | Qué cambia | Medido (390, español; todo lo demás recomendado) |
|---|---|---|
| 1 (b), «Tu mes» encima del número | Una sola tarjeta (`#moneyCard` con `#moneyHead` y `#payOrder` adentro); la lista conserva «Cuando te pagan, en este orden» y su bajada; el paso 1 del recorrido ilumina `#moneyHead`. Sin lo básico o si no alcanza, el número sigue bajo «Tu mes» | 261 palabras; ahorro a 1,075 px |
| 2 «no» | La puerta queda bajo la línea de la semana, como hoy | 256 palabras; ahorro a 1,112 px |
| 3 «no» | La fila «Te llega al mes» va sin flecha ni toque | 250 palabras; flecha escondida (ocupa su lugar: los montos siguen en una columna); nada se sale; cuadra |
| 4 (b), solo «al mes» | La fila sigue abriendo «Agregué a mi ahorro» | — |
| 4 (c), como hoy | «₡60,000 ›» y abre «Agregué» | — |
| 5 «no» | La fila salta a Hoy y dice «Tus pagos de este mes», como hoy | 251 palabras; nada se sale; cuadra |
| 6 (b) | Mientras llega esa tanda, la regla de (a), para que la cuenta cuadre | — |
| 9 «no» | El consejo queda entre la lista y el ahorro | 251 palabras; ahorro a 1,227 px |

---

## 2. Cómo se cumplen las tres cosas de D y el ahorro a la vista

**Lo que decidió Wilmer** (spec 6l R, tal cual): «la lista empieza con «Te llega al mes»; una sola pantalla se llama «Tu mes» (el recibo de Hoy conserva «Te quedan…»); la fila «Lo que te queda» deja de tener cuadrito (texto plano). El ahorro se queda a la vista, como tarjeta.»

**Cómo lo leo:** «Tu mes» nombra un solo lugar de la app, la lista de Tu plata, y no una pantalla aparte (ni pestaña, ni hoja, ni enlace «Ver tu mes ›»). En la prueba con agentes simulados, una pantalla aparte llamada «Tu mes» fue un segundo «Tu mes» y confundió a 35 de 36 (SINTESIS-R2, «dostumes»).

1. **«Te llega al mes» abre la lista.** Fila 3, con la clave del recibo. Recomiendo que se toque (R3): todas las demás filas se tocan, y dos agentes simulados (P18 y P29) la tocaron en la prueba para corregir su ingreso.
2. **Un solo «Tu mes».** Es el rótulo de la lista, lo más cercano a D: allá «Tu mes» envolvía la lista y el número se llamaba «Lo que te queda». T1 (simulado) eligió D por esas dos palabras: «‹Tu mes› y ‹Lo que te queda› los entiendo sin pensar».
   - Con «Tu mes» encima del número (v1), tres agentes simulados lo leyeron como el nombre del número (P10 y P18: «Tu mes ₡21,292»; P29: «Tu mes ₡41,292»). Por eso no lo recomiendo.
   - La pestaña sigue «Tu plata» y el recibo sigue «Hasta que te paguen · Te quedan…».
   - **No se probó** como rótulo de una lista dentro de «Tu plata», ni con agentes simulados ni con personas reales. Siguen dos nombres, uno afuera y otro adentro (P8, P28, simulados); el nombre de la pestaña es la pregunta para las personas reales (recomendación 4 de la síntesis).
3. **«Lo que te queda» sin cuadrito.** Es el total (fila 9), con aspecto de total y no de fila. Cierra la cuenta que abre «Te llega al mes».
4. **El ahorro a la vista.** La tarjeta no cambia y sube 255 px. La fila del ahorro lleva a ella (R4): en la prueba, T1 (simulado) encontró sus ₡1,800,000 así, y en D 12 agentes simulados se corrigieron con ese mismo toque.

### 2.5 Los números cuadran (regla 10), medido

Invariante: **«Te llega al mes» − filas con monto = total = número de arriba = Hoy = título y total del recibo.** Una sola función (`parts()` en la maqueta) da las cinco partes, cada una redondeada a la unidad con `Math.round`, igual que `money()`.

**La parte de deudas:**
- Con deudas con saldo: el pago al mes (`S.budget`), redondeado.
- Sin deudas con saldo: la suma de los pagos que no son «extra» desde el último día de pago (`paydays().last`), redondeada. En el período en que terminás es lo que pagaste; desde el siguiente día de pago, 0.
- El ✓ de «Tus deudas» sin deudas con saldo: solo si esa suma llega al pago al mes (−0,5), como el ✓ de hoy con deudas.

| Estado | Lista | Total y Hoy | ¿Cuadra? |
|---|---|---|---|
| base | 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 | ₡41,292 | sí |
| no alcanza (lo básico 950,000) | … | No alcanza por ₡108,708 | sí |
| ahorro en 0 | sin monto en la fila del ahorro | ₡101,292 | sí |
| sin deudas nunca (pago 0) | sin fila de deudas | ₡561,292 | sí |
| terminaste este período pagando el plan (₡520,000 a Carro hoy) | «Tus deudas · Pagadas este mes ✓ · ₡520,000» | ₡41,292 | sí |
| **terminaste este período pagando menos (₡50,000 a Carro hoy)** | «Tus deudas · Tus pagos de este mes · ₡50,000», sin ✓; el recibo, «Pago a deudas −₡50,000» | ₡511,292 | sí |
| terminaste antes (R6 a) | sin fila de deudas; el recibo, sin «Pago a deudas» | ₡561,292 | sí |
| **terminaste con un pago del mes pasado (₡50,000 a Carro el 28 de setiembre; hoy 3 de octubre)** (v3) | «Tus deudas · Tus pagos de este mes · ₡50,000»; tocarla abre «Historial de pagos» con ese pago arriba | ₡511,292 | sí |
| sin salario (v3) | «Te llega al mes · ₡0» | No alcanza por ₡1,408,708 | sí |
| ,5 exacto: salario, lo básico y ahorro terminados en ,50 (v3) | 1,450,001 − 800,001 − 520,000 − 60,001 − 28,708 | ₡41,291 | sí |
| una deuda de verdad | 1 pago en la hoja | ₡41,292 | sí |
| compra a cuotas (`cuotas`) | 750,000 − 430,000 − 195,000 − 10,000 − 5,000 | ₡110,000 | sí |
| planilla ₡452,317.48 + mínimo ₡55,500.50 | 452,317 − 300,000 − 55,501 | ₡96,816 | sí |
| salario .40 + lo básico .60 | 1,450,000 − 800,001 − 520,000 − 60,000 − 28,708 | ₡41,291 | sí |
| dólares | 2,500 − 1,200 − 600 − 50 | $650 | sí |
| montos de 8 cifras | … | ₡685,860 | sí |

**Controles que fallan** (así se sabe que la prueba puede fallar):
- **Diseño anterior con ₡50,000 a Carro** (`__V={terminadas:'a0'}`: restaba el plan entero y ponía ✓ con cualquier pago): la fila dice «Pagadas este mes ✓ · ₡520,000» y el total ₡41,292, pero pagaste ₡50,000. La lista cuadra consigo misma y aun así dice algo falso; lo atrapa la comprobación de la parte de deudas (pide 50,000 y ✓ = no). Con el diseño nuevo, la misma comprobación pasa: ₡50,000, sin ✓, total ₡511,292.
- Planilla con la resta de hoy: la lista da 96,816 y el total ₡96,817. Es lo que hace hoy el recibo de la app (`maquetas/v1-centimos.png`).
- .40/.60 con la resta de hoy: la lista da 41,291 y el total ₡41,292.
- Deudas terminadas antes, restando como hoy y con la fila escondida: 1,450,000 − 888,708 = 561,292, pero el total dice ₡41,292.
- Sin el espacio duro: «₡60,000 al / mes».
- v3 · la fila de deudas de v2 con el pago del 28 de setiembre (`payHist:false`): abre «Cuánto pago al mes» con «Tus pagos suman ₡0». La comprobación pide «Historial de pagos», con ₡50,000 en el primer pago y sin «₡0»: falla con v2 y pasa con v3.
- v3 · la columna del ahorro de v2 a 320 (`oldMo:true`): «Apartá tu ahorro de emergencia» en 3 renglones; la comprobación pide no más renglones que en la punta.

---

## 3. Las cuatro fallas comunes (u3)

| | ¿Entra? | Cómo |
|---|---|---|
| (a) «Toca pagar el 20» sin mes; el pago del mes pasado sin anotar desaparece | **No entra en esta tanda.** No cambia nada ahora; queda anotado para otra | Toca Hoy, «Pagos de este mes», Deudas y el motor (`monthPayments`), y pide textos y una regla para el pago vencido. El total en «Pagos de este mes» (T1, simulado: «tendría que sumarlos») va con eso, porque toca la misma hoja |
| (b) El ₡60,000 se lee como lo ahorrado | **Sí, si Wilmer dice que sí (R4)** | «₡60,000 / al mes» y la fila baja a la tarjeta con ₡1,800,000. «Apartado ✓» en verde queda |
| (c) «Tus deudas» saca a Hoy; «Tus pagos» nombra dos montos | **Sí, si dice que sí (R5)** | Abre la hoja aquí; «Al mes, en total» es lo que Deudas dice de ese mismo número. No dice qué incluye (pagos + lo de más): se mide T3 antes de agregar una línea |
| (d) Aguinaldo de los ejemplos igual al salario | **Sí, si dice que sí (R7)** | `aguinaldo: 0` en los 7 ejemplos. Del 1 de noviembre al 20 de diciembre, Hoy muestra con los ejemplos el paso «Tu aguinaldo», como a una persona nueva (medido el 15 de noviembre: `maquetas/7b-aguinaldo-noviembre.png`) |

---

## 4. Textos

**Para aprobar** (los mismos de `para-wilmer.md`):

| Clave | Dónde | Español | Inglés |
|---|---|---|---|
| `mn_month` (nueva) | Título de la lista | Tu mes | Your month |
| `ct_mn2_t` (cambia) | Recorrido, paso 2, título | Tu mes (hoy «Cuando te pagan») | Your month (hoy «When you get paid») |
| `ct_mn2_b` (cambia) | Recorrido, paso 2 | Lo que te llega, menos lo que sale, es lo que te queda. (hoy «Seguí este orden. El ✓ sale solo cuando anotás el pago o lo que apartaste.») | What comes in, minus what goes out, is what you have left. |
| `brk_income` (solo inglés) | Fila «Te llega al mes» y recibo de Hoy | Te llega al mes (no cambia) | What comes in each month (hoy «Take-home pay») |
| `f_salary` (solo inglés) | Hoja del ingreso | Lo que te llega al mes (no cambia) | What comes in each month (hoy «Take-home pay a month») |

«Take-home pay» es palabra de asalariado y no sirve para pensión, renta ni negocio (6l P, 14); ahora queda a la vista en la lista. La maqueta usa «What comes in each month» en las dos claves con `__V={incomeEn:true}` (medido: la fila, la hoja y el recibo de Hoy lo dicen).

**Con la lista de 6l (`docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`, pregunta 3, D3; `plan-final.md` línea 17 ya anota el choque):**
- v2 proponía «Comes in each month» para la fila; D3 pide «What comes in each month» para «Take-home pay». v3 usa el de D3 (además es una frase con sujeto; hallazgo 10 de Sonnet): un sí vale para las dos. Medido: en inglés la fila ocupa 2 renglones a 320, 360 y 390 (80 px; «Comes in each month» cabía en uno a 390).
- Con R1 (a), el cambio de D3 a «Cuando te pagan, en este orden» (`mn_order_eb`) queda sin efecto: ese texto sale de la app. Con R1 (b), D3 sigue.
- Con el texto nuevo del paso 2, el cambio de D3 a «Cuando te pagan» del recorrido (`ct_mn2_t`) queda sin efecto. Si Wilmer no lo aprueba, D3 sigue.
- Lo demás de D3 (`sav_lead`, «Cuando te paguen, apartá lo que puedas.», calendario, ¿Y si…?) no lo toca 6l R.

**Textos que quedan como están, aunque nombran la lista de antes** (no son falsos; no se cambian sin pedido): `sav_lead` («…qué hacer cuando te pagan…») y `rem_pay_desc`, la descripción del recordatorio del día de pago: «Abrí Homecoming y seguí la lista de Tu plata: primero lo básico y las deudas, después lo que apartás.» La lista sigue en ese orden, pero ya no se llama «en este orden» (hallazgo 8 de Sonnet).

**Cambia sin que se vea:** `per_mo_amt` = «{amount} al mes» / «{amount} a month», con espacio duro entre «al» y «mes» y entre «a» y «month». Hay precedente: `until_left` («hasta el»). Afecta también a «Gastos del año» (medido: igual a la vista).

**Claves que cambian de lugar:** `brk_income` (fila 3), `wz5_row_total` (subtítulo de «Tus deudas»), `per_mo_amt` (fila del ahorro), `mn_left_eb` y `mn_short` (total). `mn_o_debts_s` («Tus pagos de este mes») queda solo para el período en que terminás tus deudas.
**Quedan sin uso** (se limpian aparte, como `hero_free`): `mn_order_eb`, `mn_order_sub`, `mn_o_rest` y, con la R2, `mn_see`. Ninguna frase se arma con pedazos (regla 7).

---

## 5. Lo que no se hace, y por qué

| Idea | Por qué no |
|---|---|
| Una sola tarjeta (A) | Con «Tu mes» en la lista no hace falta; solo con la R1 (b) |
| Barra de colores y puntos (A) | No lo pide la decisión. El tramo blanco se leyó como una «D» (P16, simulado) |
| Hoja «Tu mes» y «Ver tu mes ›» (A) | Serían el segundo «Tu mes» (35 de 36 simulados) |
| Las 4 partes de lo básico (A) | Esperan la decisión de 6e9 B; piden datos nuevos y fusión |
| Hoja propia de «Gastos del año» (A) | Baja a la tarjeta y T6 tuvo 0 fallas (simulado) |
| Pestaña «Tu mes», «Adónde va», tarjeta «También» (D) | Es D, que no se eligió |
| Signos «−» en la lista | Son más marcas; el total con raya ya dice que es una resta |
| «Toca pagar el 20» sin mes y el total en «Pagos de este mes» | Otra tanda (sección 3) |
| Cambiar los nombres del recibo para que sean los de la lista | 6l R deja el recibo. Sin la puerta, ya no está a un toque dentro de Tu plata |
| Línea que diga qué incluye «Al mes, en total» | Texto nuevo; primero se mide T3 |
| «Por semana» contra «por día» | Es la regla de 6e9 B; no la toca esta decisión |
| El ingreso «el 24» y la quincena | Después de la beta (6e9 B) |
| Adónde va la plata al terminar las deudas | Es la R6 (b): texto nuevo y su propia tanda |
| Quitar el botón «Anotar lo básico» de arriba | Lo usa el paso 1 del recorrido sin lo básico (`primerusotest`) |
| Cambiar la bajada «Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia.» | No es de 6l R. Con la lista «Tu mes» queda un poco desfasada («qué hacer cuando te pagan»); se anota en riesgos |

---

## 6. Riesgos

| Riesgo | Qué medí o qué falta |
|---|---|
| «Tu mes» como rótulo dentro de «Tu plata» | No se probó con nadie. Medir con agentes y después con personas reales: «¿qué es Tu mes?» y «¿qué es ₡41,292?» en Tu plata |
| Sin «Ver de dónde sale» en Tu plata | Se pierden ahí el período («del 24 de septiembre al 24 de octubre»), el «por día» y la frase honesta. Siguen a un toque desde Hoy. Medir si alguien los busca en Tu plata |
| Toques perdidos en el total | Ya no tiene forma de fila, pero sigue en la columna de montos. Medir los toques ahí |
| Céntimos (va incluido; decime si no lo querés) | Cambia ₡1 en Hoy, el recibo, «por día» y «por semana» cuando hay céntimos: hoy el recibo dice ₡96,817 (la cuenta exacta, 96,816.98, bien redondeada) y la resta de sus filas da ₡96,816. Con las partes redondeadas dice ₡96,816: la resta que se ve cuadra, a ₡0.98 de la cuenta exacta. `money()` (línea 1384) redondea con `Math.round`, así que cada fila muestra exactamente la parte que se resta, también con ,5 (medido, v3) y con negativos. No toca `simulate` ni `mathcheck.py`. Es un cambio que se ve (regla 1): va a Wilmer como «decime si no lo querés» |
| Deudas terminadas (R6 a) | El subtítulo dice «este mes» y la cuenta usa el período de pago (24 set.–24 oct.): si la última deuda se pagó el 28 de setiembre y hoy es 3 de octubre, la fila dice «Tus pagos de este mes · ₡50,000». El período es el correcto para la plata (el recibo también llama «mes» al período: «del 24 de septiembre al 24 de octubre»). Se le dice a Wilmer en R6. La hoja que abre la fila ya no cuenta por mes del calendario: es el historial (v3). Deudas › Tu plan sigue diciendo «₡520,000 más que tus pagos» sin deudas: va con «Terminaste tus deudas» (6 b). Los pagos «extra» no cuentan: no salen del salario |
| 320 px, noche, inglés | 216 combinaciones en Chromium: nada se sale; en inglés a 320 con $50 o ₡500, la fila del ahorro tiene un renglón más que hoy (sección inicial). `width:min-content` y el espacio duro deberían comportarse igual en Safari, pero **no comprobado en iPhone** |
| Respaldo entre teléfonos | No hay datos nuevos ni cambia `dataSig()`, `okShared`, `okFile` ni la fusión. Las partes se calculan de `S.payments`, que ya viaja |
| Regla 6 (`esc`) | La lista no muestra texto de la persona |
| Recorrido en iPhone (6l G) | El paso 1 ilumina una tarjeta más baja que hoy (178 px). El paso 2, la lista entera: a 360 y 320 es «muy alta» y el marco se corta entre filas. Medido en Chromium; **no comprobado en iPhone** |
| «Te llega al mes» a 320 | Usa 113 de los 116 px de su columna (`revisor-iphone`). Con la letra del iPhone puede pasar a 2 renglones. **No comprobado en iPhone** |
| La bajada de la pestaña | Sigue diciendo «qué hacer cuando te pagan». No es falsa, pero ya no nombra la lista. No la cambio sin pedido |

---

## 7. Plan de commits y pruebas

Sobre la punta de `proto/l-cambiar`, después de 6l Q. Un commit por cambio; cada uno dice qué prueba vieja cambia a propósito y por qué. Primero en el enlace de prueba aparte.

**0. La base tiene que pasar antes.** Lo corrí en `475c08b` (copia en `trabajo-arreglos/punta/`; salidas en `trabajo-arreglos/*.out`):
- `primerusotest.py` **se cae** en la línea 45: espera `#onbIn` y después de la bienvenida sale la pantalla del nombre (`#onbName`, 6l N). Es la prueba, no la app: hay que pasar la pantalla del nombre.
- `v729test.py` **pasa**: 98 valores, ninguno en `false`, sin errores de consola (lo arregló `475c08b`).
- `v734test.py` **pasa**: 48 valores, todos `true`, también `need_both_paths`; sin errores (lo arregló `475c08b`).
- No corrí el resto de la suite en la punta. Hay que correrla entera y leer cada valor antes de tocar Tu plata.
- Un commit para arreglar `primerusotest`, antes de tocar Tu plata.

**Commits** (con las respuestas recomendadas; si Wilmer elige otra, cambia el commit, no el orden):
1. **Spec 6l R** con el diseño, las respuestas de Wilmer y la nota en 6e9 B (la lista ya no termina en «unos {week} por semana»; la fila del ahorro baja a la tarjeta). Va antes del código (regla 1). Borrador: `spec-6lR-borrador.md`.
2. **`pruebas/rtest.py`**, escrita por un agente que no construye (regla 12). Cada caso falla contra la punta antes de construir, y el agente agrega casos propios.
3. **Partes redondeadas** (va incluido): una función para `freeCash()`, el recibo y el paso 3. Pasan r04 y r05.
4. **Lista «Tu mes»** (R1): `mn_month` ES/EN, sin bajada, fila «Te llega al mes» (R3), total `#mnTot` y textos del paso 2 del recorrido. Pasan r01, r02, r03, r11.
5. **Sin la línea de la semana** (R8). Pasa r06.
6. **Sin «Ver de dónde sale» en Tu plata** (R2). Pasa r14.
7. **Fila del ahorro** (R4): espacio duro en `per_mo_amt`, columna angosta y toque que baja a la tarjeta. Pasan r07 y r15.
8. **«Tus deudas»** (R5): abre la hoja aquí y dice «Al mes, en total». Pasan r08 y r09.
9. **Deudas terminadas** (R6 a): sin deudas con saldo, la parte de deudas es lo pagado desde el último día de pago; la fila, el ✓ y el recibo siguen esa parte. Pasa r10.
10. **Consejo debajo del ahorro** (R9). Pasa r13.
11. **Aguinaldo 0 en los 7 ejemplos** (R7). Pasa r12.
12. **Inglés de «Te llega al mes»** (si lo aprueba).
13. **Cierre:** caché `homecoming-v7.N` en `sw.js`; la suite de CLAUDE.md entera, valor por valor, sin errores de consola; `revisor-entrega` y `revisor-iphone`; el enlace de prueba aparte; y la prueba con agentes (T1, T2 y los 8 agentes simulados) midiendo T3, T4, T7, «¿qué es Tu mes?» y los toques perdidos en el total.

**`rtest.py`** (reloj fijo; 320 y 390; día y noche; español e inglés; `SOLO=` para uno):

| Caso | Qué exige | Control que falla |
|---|---|---|
| r01 | La primera fila de la lista es «Te llega al mes» con `money(S.salary)`. Tocarla abre `#sSal` en Tu plata; guardar actualiza la fila, el número y el total | la punta: la fila no existe |
| r02 | Fuera del recorrido, «Tu mes» / «Your month» sale una vez, como palabra entera (no «Your monthly»), en las 4 pestañas, el recibo y las hojas de Tu plata. El recibo dice «Hasta que te paguen» y «Te quedan» | la punta: 0 veces |
| r03 | Primero, que el total exista. Después: no es botón, sin `tabindex` ni `role`, sin ✓ ni flecha visible, raya más gruesa que las de las filas, y tocarlo no abre nada ni cambia de pestaña | la punta: no existe |
| r04 | «Te llega» − filas = total = `freeCash()` en: base, no alcanza, sin salario, ahorro 0, sin deudas, terminadas (pagando el plan, pagando ₡50,000, con un pago del mes pasado, y antes), cuotas, una deuda de verdad, dólares, planilla ₡452,317.48 + mínimo ₡55,500.50, .40/.60 y un ,5 exacto | resta de hoy: 96,816 contra ₡96,817 |
| r05 | El mismo número en Hoy, Tu plata (arriba y total), el recibo (título y total) y el paso 3 de Armá tu plan, con céntimos | el recibo de la punta: ₡96,817 con filas que dan 96,816 |
| r06 | «semana» / «week» sale una vez en Tu plata (contar la palabra, no «per week») | la punta: 2 |
| r07 | Monto del ahorro: 2 renglones; el primero, solo el monto; el segundo, «al mes» / «a month». Con ₡500, ₡60,000, ₡1,234,567, $50 y «lo que puedas»; ninguna palabra partida a 320. Ninguna fila con más renglones que en la punta (a 320, «Apartá tu ahorro de emergencia» en 2 con monto) | sin espacio duro: «₡60,000 al / mes»; con el `min-width` de v2: 3 renglones a 320 |
| r08 | «Tus deudas» abre «Pagos de este mes» con `tab==='savings'`, también con una sola deuda; cerrar y atrás te dejan en Tu plata; sin pagos del mes abre «Cuánto pago al mes» | la punta: salta a Hoy |
| r09 | Subtítulo «Al mes, en total» con el mismo monto que Deudas › Tu plan | la punta: «Tus pagos de este mes» |
| r10 | Sin deudas con saldo: la parte de deudas = pagos no «extra» desde el último día de pago (calculado aparte, en la prueba). Con ₡50,000 a Carro: fila ₡50,000 sin ✓, total ₡511,292, recibo «−₡50,000». Con ₡520,000: fila con ✓. Terminadas antes: sin fila; Hoy = Tu plata = recibo = ingreso − el resto. No afirma ₡520,000 sin deudas. **Pago del mes pasado después del día de pago** (28 de setiembre, reloj 3 de octubre; y 30 de setiembre con día de pago 30): fila ₡50,000; tocarla abre «Historial de pagos» con ese pago primero, en Tu plata; ninguna hoja dice «₡0» | el diseño anterior (`terminadas:'a0'`): ₡520,000 con ✓ habiendo pagado ₡50,000; la punta: Hoy resta ₡520,000 sin deudas; v2 (`payHist:false`): la fila abre «Cuánto pago al mes» con «Tus pagos suman ₡0» |
| r11 | Paso 1 ilumina la tarjeta «Lo que te queda»; paso 2 ilumina la lista (`#payOrder`) con `ct_mn2_t` y `ct_mn2_b` nuevos, en ES y EN; a 390, 360 y 320 × 568, «TU MES» y «Te llega al mes» dentro del marco y la tarjeta sin tapar «TU MES» | la punta: «Cuando te pagan» sobre «Lo básico»; v2: la tarjeta cortaba «TU MES» |
| r12 | Aguinaldo 0 en los 7 ejemplos; el 15 de noviembre, Hoy muestra «Tu aguinaldo» con el ejemplo | la punta: 1,450,000 |
| r13 | El consejo va después del ahorro; el ahorro empieza a menos de 1,100 px a 390 | la punta: 1,311 |
| r14 | Tu plata no tiene `[data-action=until]`; Hoy sí | la punta: lo tiene |
| r15 | La fila del ahorro baja a `#fundCard`: visible, sin hoja, en Tu plata | la punta: abre «Agregué» |

**Pruebas viejas que cambian a propósito:**
- `v734test.py` (líneas de `475c08b`, revisadas con `grep -n pg.click`): cuatro clics. El de la línea 29 en `#moneyCard .door` (`card_opens_receipt`), que con la maqueta espera 30 s y tumba la prueba (R2; medido en v1); los de las líneas 53 y 56 en `#payOrder [data-action=fund]` (`fund_row_opens_add` y el que anota ₡60,000), que pasan al botón «Agregué» de la tarjeta (R4); y el de la línea 62 en `#payOrder [data-tab=today]` (`debts_row_goes_to_today`, R5). Hay que cambiar los cuatro clics, no solo invertir valores (v2 decía «tres» y citaba la línea 57, que no es un clic: hallazgo 9 de Sonnet). `card_simple` y `card_one_font_line` deberían seguir en `true`; confirmarlo.
- `v751/r2-10.py`: compara «₡17,500 al mes» con espacio normal; tiene que aceptar el espacio duro.
- `v751/r2-08.py`, caso 1: supone el ejemplo con aguinaldo (R7).
- Con la R1 (b), además `tourtest.py` «lo que te queda» (`#moneyHead`).
- Ninguna prueba vieja lee `ct_mn2_t` ni `ct_mn2_b` (buscado en `pruebas/`).
- En v1 corrí `v734test`, `hoytest`, `tourtest`, `v725test` y `v751/r2-10` contra una copia de `4d690b8` con la maqueta adentro (sección 9c). No los volví a correr con las maquetas v2 ni v3; el resto de la suite tampoco (ni en la punta ni con la maqueta).

---

## 8. Preguntas para Wilmer (R1–R9)

Las mismas en `para-wilmer.md` y en el borrador del spec. Van con R para no confundirlas con las preguntas 1–9 de `docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`. Imágenes en `maquetas/`, con nombres que cualquier visor ordena igual que esta lista; primero `a-antes.png` y `b-despues.png`.

**Sin respuesta no se empieza:** R1 (dónde va «Tu mes»), R6 (sin ella la lista resta ₡520,000 de deudas que no tenés o no cuadra) y «Your month». **Las demás, sin respuesta, quedan como hoy** (R3 «no»: la fila sin toque; los textos del recorrido y del inglés, los de hoy). **Lo más corto:** «sí a todo lo recomendado» (preguntas y textos).

1. **R1 ¿Dónde va «Tu mes»?** (`r1-tu-mes.png`) (a) Título de la lista; el número sigue «Lo que te queda». **Recomendada:** así funcionó en D, el número no pierde su nombre y la pestaña queda con 10 palabras menos que con (b). (b) Encima del número, con una sola tarjeta (v1); tres agentes simulados lo leyeron como el nombre del número.
2. **R2 ¿Quitamos «Ver de dónde sale ›» de Tu plata?** (`r2-ver-de-donde-sale.png`) **Recomendada: sí.** La lista ya es la cuenta. Hoy lo conserva. En la prueba, 5 agentes simulados perdieron un toque en el enlace que repetía la lista dentro de Tu plata del prototipo («Ver tu mes ›»; T2: «¿Para qué, si es lo mismo?»).
3. **R3 ¿«Te llega al mes» se toca y abre tu ingreso?** (`r3-te-llega-al-mes.png`) **Recomendada: sí.** Sin flecha sería la única fila muerta.
4. **R4 Fila del ahorro.** (`r4a-fila-del-ahorro.png`, `r4b-ahorro-al-tocar.png`) (a) «₡60,000 / al mes» y al tocarla baja a tu ahorro. **Recomendada.** (b) Solo «al mes»; sigue abriendo «Agregué». (c) Como está. 6e9 B decía que la fila abre «Agregué»; (a) lo cambia.
5. **R5 ¿«Tus deudas» abre los pagos del mes sin sacarte a Hoy, y dice «Al mes, en total»?** (`r5a-tus-deudas-antes.png`, `r5b-tus-deudas-despues.png`: la fila, adónde te lleva y la hoja que se abre) **Recomendada: sí.**
6. **R6 Terminaste tus deudas: hoy la app sigue restando ₡520,000.** (`r6a-sin-deudas.png`, `r6b-sin-deudas-ese-mes.png`) (a) Hasta tu siguiente día de pago resta lo que pagaste; después, nada (te quedan ₡561,292). Sin deudas con saldo, «Tus deudas» abre tu historial de pagos. **Recomendada.** (b) La app te pregunta si va a tu ahorro: texto nuevo, otra tanda; mientras tanto, (a). **Ojo:** si la última la pagaste el 28 de setiembre (después del día de pago, el 24), el 3 de octubre la fila todavía dice «Tus pagos de este mes · ₡50,000»: la cuenta va por período de pago, como el recibo.
7. **R7 ¿Aguinaldo de los 7 ejemplos en blanco?** (`r7a-aguinaldo.png`, `r7b-aguinaldo-noviembre.png`) **Recomendada: sí.** 23 informes de agentes simulados nombraron el monto puesto (P22: «si adivinan eso, ¿qué más adivinan?»). Ojo: con los ejemplos, del 1 de noviembre al 20 de diciembre la pestaña Hoy te lo pide.
8. **R8 ¿El total «Lo que te queda ₡41,292» reemplaza la línea «Lo que te queda: unos ₡9,000 por semana.»?** (`r8-total.png`) **Recomendada: sí.** «Por semana» ya está arriba.
9. **R9 ¿El consejo del día pasa debajo del ahorro?** (`r9a-consejo-antes.png`, `r9b-consejo-despues.png`) **Recomendada: sí.** Tu ahorro sube 255 px. Cuatro agentes simulados tropezaron con el consejo puesto antes del ahorro (P6, P10, P19 y T2); P11, con lo que decía.

**Textos para aprobar:** los de la sección 4 (`t1-textos-recorrido.png`, `t2-textos-ingles.png`). «What comes in each month» es el mismo de D3 en la lista de 6l: un sí vale para las dos.

**Va incluido (decime si no lo querés):** el recibo con céntimos (`v1-centimos.png`): dice ₡96,816 en vez de ₡96,817, para que la resta que se ve cuadre; cambia ₡1 en Hoy, el recibo, «por día» y «por semana». Sin decisión: el espacio duro de «al mes»; «emergencia» ya no se parte a 320 px; de noche y a 320 px no se sale nada (`v2-despues-noche.png`, `v3-despues-320.png`).

---

## 9. Hallazgos → qué hice

### 9a. Críticas de fidelidad y de reglas (v1)

| Hallazgo | Qué hice |
|---|---|
| F-B1 «Ver de dónde sale» al final repite la cuenta | **Resuelto.** No se mueve: se propone quitarla de Tu plata (R2); si Wilmer dice que no, queda donde está hoy |
| F-B2 La pregunta no daba opciones; «TU MES» quita el nombre al número | **Resuelto.** R1 con opciones; recomendada «Tu mes» en la lista |
| F-I1 La fila del ahorro cae en «Agregué» | **Resuelto como pregunta (4).** Recomendada: bajar a la tarjeta, como «Gastos del año» |
| F-I2 Juntar las tarjetas sin pedirlo | **Resuelto.** Siguen dos tarjetas. Solo se juntan con 1 (b) |
| F-I3 El total sigue con forma de fila | **Resuelto en parte.** `div` con raya de 2 px, negrita, sin flecha ni toque. Se queda en la columna de montos a propósito. Se miden los toques |
| F-I4 / R-1 Céntimos: no cuadra por ₡1 | **Va incluido** (revisión de Opus, punto 6): hoy el recibo ya no cuadra por ₡1; es un arreglo de «dice algo falso» (v3: ya no se presenta así; va incluido con «decime si no lo querés», sección 9d, S2) |
| F-I5 / R-4 «Tus deudas ₡520,000» sin deudas | **Resuelto como pregunta (6)**, con la regla corregida: lo pagado en el período en que terminás |
| F-I6 / R-5(iv) (b) y (c) sin preguntar | **Resuelto.** R4 y R5 |
| F-M1 «Te llega al mes» bajo «en este orden» | **Resuelto** con 1 (a) |
| F-M2 / R-5(i) La línea de la semana se quita sin preguntar | **Resuelto.** R8, de sí o no |
| F-M3 El consejo entre la lista y el ahorro | **Resuelto.** R9, de sí o no |
| F-M4 «Al mes, en total» no dice qué incluye; la hoja sin total | **Aceptado en parte.** El total de la hoja va con la falla (a). Una línea que diga qué incluye pide texto: primero se mide T3 |
| F-M5 El aviso tapa la fila; tres renglones en inglés | **Resuelto.** Dos renglones medidos en 180 combinaciones |
| F-M6 «32 de 36» exagera | **Corregido:** 23 informes (simulados) nombran el monto |
| R-2 «₡60,000 / a / month» | **Resuelto** con espacio duro y columna angosta |
| R-3 «TU MES ₡41,292» | **Resuelto** con 1 (a) |
| R-5(ii) La puerta lejos del número | **Resuelto.** Se quita (R2) o queda como hoy |
| R-5(iii) La regla 9b | **Resuelto.** «La fila sale si la cuenta la resta»; lo que se resta lo decide la R6 |
| R-6 La red de pruebas no corre | **Medido en `475c08b`:** solo `primerusotest` se cae. Paso 0 del plan |
| R-7 Las pruebas nuevas no atrapan los fallos | **Resuelto.** r03 exige que el total exista; r04 usa planilla + mínimo; r06 cuenta «week»; r07 cuenta renglones; r02 busca la palabra entera; r10 tiene el caso de ₡50,000; r11 tiene control |
| R-8 El aguinaldo en 0 cambia Hoy | **Resuelto.** Dicho en la R7 y medido en r12 |
| R-9 Dos cuentas con los mismos números y otros nombres | **Resuelto en Tu plata** con la R2. En Hoy el recibo sigue con sus nombres: 6l R lo deja así |
| R-10 «Take-home pay» | **Propuesto** en los textos para aprobar |
| R-11 No bajan las palabras | **Resuelto.** 264 → 251 (ES) y 267 → 252 (EN; 255 con el inglés de v3) |
| R-12 Lo medido no era lo descrito | **Resuelto.** La maqueta tiene la raya y «una deuda» es una sola deuda |

### 9b. Revisión de Opus (v1 → v2)

| # | Hallazgo | Qué hice |
|---|---|---|
| 1 | En el período en que terminás, la parte de deudas era el plan entero (₡520,000) con ✓, aunque pagaras menos | **Arreglado** en 2.5, 1.3, `mock.js` y `maqueta.py`: lo pagado desde el último día de pago; ✓ solo si llega al plan. Caso nuevo `terminadas_periodo_parcial` (₡50,000 a Carro): con el diseño anterior falla la comprobación (₡520,000 con ✓), con el nuevo pasa (₡50,000 sin ✓, total ₡511,292). Imagen `6b-sin-deudas-ese-mes.png` |
| 2 | Estado de pruebas viejo | **Medido en `475c08b`** (paso 0): `primerusotest` se cae (pantalla del nombre); `v729test` y `v734test` pasan, `need_both_paths` en `true`. Quité «si `need_both_paths` es de la app, se para» |
| 3 | Imágenes ilegibles en iPhone | **Rehechas las 19** (sección 10): una columna, como máximo dos teléfonos uno arriba del otro, recortadas a lo que cambia. La letra más chica de la app mide 14 px CSS = 28 px en la imagen; en 828 px de ancho da 13.2 por cada 390 (≥ 11); en las de 320 px, 15.9. Más `antes.png` y `despues.png` |
| 4 | La columna de la app actual se llamaba «Hoy» | **Arreglado:** «Antes» en todas. «Hoy» solo nombra la pestaña |
| 5 | El paso 2 del recorrido habla de un orden | **Propuesto** texto nuevo ES/EN (1.5 y 4), con imagen |
| 6 | P6 no era pregunta; P10 y 1(c) sobraban; «decime si no lo querés» | **Arreglado:** céntimos va incluido; P10 y 1(c) fuera; las dos cosas de «ya incluido» son R8 y R9, de sí o no. Numeración 1–9 igual en los tres archivos |
| 7 | El borrador del spec cambiaba la línea de Wilmer | **Arreglado:** la línea va tal cual y la interpretación debajo |
| 8 | Cifras de personas sin marcar y tres citas mal | **Arreglado:** todas dicen «simuladas»; 5 personas, no 6 (P26, P28, P23, P6 y T2); P11 habló del contenido del consejo, no del lugar; los toques perdidos eran en «Ver tu mes ›» del prototipo |
| 9 | `ready(mock=False)` medía la app con la maqueta puesta | **Arreglado:** recarga la página y comprueba que no queda `parts()` y que el reloj sigue fijo. Línea base rehecha (arriba) |
| 10 | Letras de `label` al revés; `f_salary` en inglés distinto del diseño | **Arreglado:** `label` 'a' = lista, 'b' = encima (sin 'c'); `f_salary` = «What comes in each month» |
| 11 | Línea 5: base vieja y la línea de `money()` | **Arreglado:** base `475c08b`; `money()` en la línea 1384 |
| 12 | m06 no mostraba el recibo real | **Arreglado:** `incluido-centimos.png` (hoy `v1-centimos.png`) muestra el recibo de la app (₡96,817 con filas que dan 96,816) y el de la maqueta (₡96,816) |

### 9c. Pruebas viejas contra la maqueta v1 (copia de `4d690b8` con `mock.js` v1 adentro, sin el aguinaldo en 0; salidas en `trabajo-final/sim-*.out`)

| Prueba | Resultado | ¿Lo predice el diseño? |
|---|---|---|
| `hoytest` | Pasa; ningún valor en `false` | Sí |
| `v725test` | Pasa; ningún valor en `false` | Sí |
| `tourtest` (parte de Tu plata) | Igual que la punta | Sí |
| `v734test` | Se cae en la línea 29: espera 30 s el clic en `#moneyCard .door` | Sí (R2) |
| `v751/r2-10` | Falla: «₡17,500 al\xa0mes» contra «₡17,500 al mes» | Sí: el espacio duro |

---

### 9d. Revisión de Sonnet y de `revisor-iphone` (v2 → v3)

Lo rechazado o dejado como está, con su motivo, va en la tabla final de `maquetas/LEEME.md`.

| Hallazgo | Qué hice |
|---|---|
| S1 R6: la cuenta va por período de pago y la hoja de la fila por mes del calendario (pago del 28 set., hoy 3 oct.: la hoja decía «Tus pagos suman ₡0») | **Arreglado:** sin deudas con saldo, la fila abre «Historial de pagos». Estado nuevo `terminadas_cruza_mes` en la maqueta, con control que falla con v2; caso en r10; dicho en R6 |
| S2 Céntimos como arreglo de algo «falso» | **Arreglado:** sin «falso»; «va incluido, decime si no lo querés», con lo que cambia (₡1 en Hoy, el recibo, «por día» y «por semana») y la cuenta exacta (96,816.98) |
| S3 Choque con la lista de 6l (números 1–9, D3, inglés) | **Arreglado:** R1–R9; qué cambios de D3 quedan sin efecto (sección 4); inglés igual al de D3; dicho que `brk_income` cambia también el recibo de Hoy |
| S4 El paso 2 ilumina una fila y habla de la lista; la tarjeta corta «TU MES» | **Arreglado:** ilumina `#payOrder` entero; medido a 390, 360 y 320, ES y EN |
| S5 `para-wilmer.md`: sin «Cómo llegué aquí», sin «sí a todas», sin marcar lo indispensable | **Arreglado** (las 9 preguntas siguen: ver LEEME) |
| S6 `9-consejo.png` no mostraba el consejo; `5-tus-deudas.png` no mostraba la hoja | **Arreglado:** `r9a`/`r9b` y `r5a`/`r5b` |
| S7 Imágenes altas, chicas en Fotos | **Arreglado:** todas caben en la pantalla con la letra a 11 pt o más (supuesto de 724 pt de alto); y «ampliala con dos dedos» |
| S8 `rem_pay_desc` no anotado | **Anotado** en la sección 4; no se cambia (no es falso) |
| S9 `v734test`: cuatro clics, no tres; la línea 57 no es un clic | **Corregido** en la sección 7 |
| S10 `maquetas/v1/` en la carpeta de Wilmer; «Comes in each month» sin sujeto; skills sin nombrar | **Arreglado:** v1 en `trabajo-arreglos/maquetas-v1/`; inglés de D3; skills en «Cómo llegué aquí» |
| I1 A 320, «Apartá tu / ahorro de / emergencia» en 3 renglones | **Arreglado** con el `min-width` solo sin monto; control que falla con v2 |
| I2 La tarjeta del recorrido corta «TU MES» | **Arreglado** (S4) |
| I3–I5 Recortes: «Gastos del año» pegado al borde, «TU MES» partido en R3, franja y esquinas grises en los recibos | **Arreglado:** los recortes empiezan en la primera fila entera o en el contenido de la hoja |
| I6 Marcas apretadas en 4b y 9 | **Arreglado:** encierran la tarjeta entera |
| I7 Inglés en 2 renglones a 320 y 360 | **Se queda** (ver LEEME): ahora es «What comes in each month», 2 renglones en los tres anchos |
| I8 Lo que ya estaba así en la punta (7a, recibo a 320, «LO QUE TE QUEDA» en 2 renglones a 320, campo sin comas) | **No se toca aquí** (ver LEEME) |
| Lo que Sonnet no pudo revisar: sin salario, ,5 exacto, las «no» de R3 y R5 | **Medido** en la maqueta v3 (sección 2.5 y 1.7) |

---

## 10. Imágenes (`maquetas/`, en el orden en que Wilmer las ve)

`a-antes.png`, `b-despues.png`, `r1-tu-mes.png`, `r2-ver-de-donde-sale.png`, `r3-te-llega-al-mes.png`, `r4a-fila-del-ahorro.png`, `r4b-ahorro-al-tocar.png`, `r5a-tus-deudas-antes.png`, `r5b-tus-deudas-despues.png`, `r6a-sin-deudas.png`, `r6b-sin-deudas-ese-mes.png`, `r7a-aguinaldo.png`, `r7b-aguinaldo-noviembre.png`, `r8-total.png`, `r9a-consejo-antes.png`, `r9b-consejo-despues.png`, `t1-textos-recorrido.png`, `t2-textos-ingles.png`, `v1-centimos.png`, `v2-despues-noche.png`, `v3-despues-320.png`. Cómo se hicieron y qué es real: `maquetas/LEEME.md`. Las de v1 y v2 están fuera de esa carpeta (`trabajo-arreglos/maquetas-v1/`, `trabajo-arreglos2/maquetas-v2/`).

---

## Cómo llegué aquí

- **Supuse** que «una sola pantalla se llama Tu mes» se cumple con un solo lugar llamado así; la lista es lo más cercano a D, y no lo probó nadie. Supuse que, en el período en que terminás, los pagos «extra» no cuentan, porque no salen del salario. Supuse que Wilmer abre las imágenes en el iPhone ajustadas al ancho o enteras en la pantalla, con unos 724 pt de alto útil (el supuesto de Sonnet).
- **Pesé más** la regla 10 (la cuenta a la vista dice la verdad) y la de menos palabras. Por eso el texto nuevo del recorrido deja el ✓ a la línea de la lista, y sin deudas la fila abre el historial (muestra los pagos que suma) y no una hoja que cuenta por mes del calendario.
- **Lo comprobé** en una maqueta sobre `475c08b`, no en código: 216 combinaciones, toques, atrás, recorrido a 390 y 320, una deuda, el pago del mes pasado y controles que fallan con v2; corrí `primerusotest`, `v729test` y `v734test` en la punta sin maqueta. Miré las 21 imágenes una por una después de rehacerlas. **No comprobado en iPhone, en Safari ni con la suite entera.**
- **Dudas:** si «Tu mes» como rótulo se entiende; si alguien extraña el recibo en Tu plata; si el total con raya se toca igual; si «Tus pagos de este mes» se entiende el período en que terminás, sobre todo si pagaste a fin del mes anterior; si «What comes in each month» en 2 renglones molesta en inglés.
- **Sesgos posibles:** soy el mismo tipo de modelo que hizo v1, las críticas y los agentes simulados. Los dos revisores de v2 (Sonnet y `revisor-iphone`) usaron Chromium, como yo: lo que Chromium no muestra igual que Safari se nos puede escapar a todos.
- **Skills (regla 11):** revisé la lista y no cargué ninguno. `dataviz` no aplica: no hay gráficos de datos, son capturas de la app. `artifact-design` y `artifact-diagramming` no aplican: no publico una página; si el orquestador la publica, los carga él. `docs`, `docx` y `pdf` no aplican: el entregable son archivos `.md` y `.png` en el scratchpad que el orquestador le pasa a Wilmer. `theme-factory` y `brand-guidelines` no aplican: las imágenes usan los colores de la app, que no se cambian.
- **Regla 12:** desde este agente no puedo lanzar `revisor-entrega`; lo tiene que correr el orquestador antes de mostrárselo a Wilmer.
- **No toqué nada dentro de `/home/user/Homecoming`.**
