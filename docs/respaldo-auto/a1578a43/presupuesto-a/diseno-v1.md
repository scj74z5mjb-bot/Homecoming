# «Tu plata» con A y tres cosas de D: diseño v1

Fecha: 2026-10-03. Para la decisión de 6l R («la a entonces, a ver qué tal nos va»).
Base: la app de hoy, `proto/l-cambiar @ 241cbc7`, descrita en `u1-tu-plata-hoy.md`. No es el prototipo de la ronda 2.
Regla del diseño: cambia solo lo que pide la decisión, más lo justo para que funcione.

**Maqueta en vivo.** Reemplacé `moneyTop()` y los consejos de la pestaña en la página abierta, sin tocar archivos. La probé en Chromium con el reloj fijo el 3 de octubre de 2026. Corrí 7 estados a 320, 360 y 390 px, y un octavo (decimales) solo a 390; de día y de noche, en español y en inglés: 88 combinaciones. Script: `trabajo-diseno/maqueta.py` y `una.py`. Resultados: `trabajo-diseno/maqueta/resultado.json`. Capturas: `diseno-v1/` (14).
**No comprobado en iPhone ni en Safari.** El aviso «Logro nuevo: Tu plan armado» que sale en algunas capturas lo dispara cargar el ejemplo. No es parte del diseño.

---

## En corto

- Las dos tarjetas de arriba («Lo que te queda» y «Cuando te pagan») pasan a ser **una tarjeta, «Tu mes»**. Es la única cosa de la app que se llama así. La pestaña sigue siendo «Tu plata». El recibo de Hoy no cambia.
- La lista empieza con **«Te llega al mes»** y termina con **«Lo que te queda»** en texto plano: sin cuadrito, sin flecha y sin toque. Así la lista se lee como una cuenta que cuadra con el número grande.
- La línea repetida «Lo que te queda: unos ₡9,000 por semana.» sale de la pantalla. «Por semana» queda una sola vez.
- La tarjeta del ahorro sigue a la vista y casi en el mismo lugar: en la página empieza a 1,314 px; hoy, a 1,311.
- **Un solo texto nuevo:** «Tu mes» / «Your month». Todo lo demás usa claves que ya existen.
- Fallas comunes que entran en esta tanda:
  - (b) la fila del ahorro dice «₡60,000 al mes»;
  - (c) «Tus deudas» abre la hoja del mes sin sacarte a Hoy, con el subtítulo «Al mes, en total»;
  - (d) el aguinaldo de los ejemplos queda vacío. Esta espera tu sí.
- La falla (a), «Toca pagar el 20», es de Hoy y del motor. Recomiendo una tanda propia justo después.
- La página queda del mismo largo: 266 palabras contra 264 de hoy, contadas igual. La tarjeta mide 867 px; hoy, las dos juntas miden 864.

---

## 1. Antes → después, de arriba a abajo

Datos: ejemplo «base», 390 px, 3 de octubre. Las funciones son las de `index.html` @ 241cbc7. «=» quiere decir que no cambia.

### 1.1 Encabezado de la pestaña (sin cambios)

| Elemento | Texto | Clave | Toque |
|---|---|---|---|
| Título | Tu plata | `tab_savings` = | — |
| Bajada | Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia. | `sav_lead` = | — |
| Puerta | ¿Cómo funciona esta pantalla? › | `ct_help` = | Recorrido de 2 consejos (ver 1.4) |

### 1.2 La tarjeta «Tu mes» (`#moneyCard`, arte: la misma billetera)

Hoy son dos tarjetas: `#moneyCard` y `#payOrder`. Pasan a ser una sola `<section id="moneyCard">`. Adentro van dos bloques, `#moneyHead` y `#payOrder` (este pasa a ser un `div`), y al final la puerta. Se conservan los ids para que las pruebas y el recorrido sigan encontrando cada parte.

| # | Antes | Después | Clave | De dónde sale | Toque |
|---|---|---|---|---|---|
| 1 | Rótulo «LO QUE TE QUEDA» | Rótulo **«TU MES»** | **`mn_month` NUEVA** | — | — |
| 2 | ₡41,292 (grande) | = ₡41,292 (grande) | — | `freeCash()` | — |
| 2b | No alcanza: rótulo «NO ALCANZA POR» y número grande ₡108,708 | Rótulo «TU MES» y debajo la línea **«No alcanza por ₡108,708»** (letra `.dato`, como en Hoy) | `r_h_short` (ya existe, es la de Hoy) | `−freeCash()` | — |
| 2c | Sin lo básico: «Anotá lo básico para ver cuánto te queda.» y botón «Anotar lo básico» | = (solo cambia el rótulo a «TU MES») | `until_need_ess`, `until_add_ess` | — | `shEss()` |
| 3 | «Por semana: unos ₡9,000, para lo que no está en lo básico.» | = | `mn_week` | `weekAmount()` | — |
| 4 | Puerta «Ver de dónde sale ›» debajo del número | La misma puerta, **al final de la tarjeta** | `mn_see` | — | Recibo `shUntil()` (=) |
| 5 | Otra tarjeta. Rótulo «CUANDO TE PAGAN, EN ESTE ORDEN» | = el mismo rótulo, ahora dentro de «Tu mes» (22 px de aire arriba) | `mn_order_eb` | — | — |
| 6 | «Un orden sencillo para que la plata alcance.» | = | `mn_order_sub` | — | — |
| 7 | (no existe) | **Fila «Te llega al mes · ₡1,450,000 ›»**, sin subtítulo | `brk_income` (ya existe, es la del recibo) | `S.salary` | Hoja chica «Lo que te llega al mes» (`data-action="settings" data-f="sSal"` → `shSetField('sal')`): la misma del «Cambiar» del recibo. Guardar vuelve a Tu plata con todo recalculado (lo medí: 1,500,000 → la fila y el grande pasan a ₡91,292). **Pregunta 1** |
| 8 | «Lo básico · Casa, comida, pasajes y recibos · ₡800,000 ›» | = | `mn_o_ess`, `mn_o_ess_s` | `S.essentials` | `shEss()` (=) |
| 9 | «Tus deudas · Tus pagos de este mes · ₡520,000 ›». Salta a Hoy y abre «Pagos de este mes» | «Tus deudas · **Al mes, en total** · ₡520,000 ›». **Abre «Pagos de este mes» encima de Tu plata.** Al cerrarla o con el atrás, seguís en Tu plata | `mn_o_debts`; subtítulo **`wz5_row_total`** (ya existe; es la fila de Deudas › Tu plan con el mismo número). Hecho: `mn_o_debts_done` = | `S.budget` | `data-action="month"` → `shMonth()`. Si no hay pagos del mes, `shBudget()` (la hoja «Cuánto pago al mes» del recibo) |
| 9b | La fila sale solo si hay deudas con saldo | La fila sale si hay deudas con saldo **o si el pago a deudas es mayor que 0** | — | — | Ver 6, «sin deudas» |
| 10 | «Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000 ›» (verde) | «Apartá tu ahorro de emergencia · Apartado ✓ · **₡60,000 al mes** ›». «al mes» baja debajo del número (`width:min-content` en esa columna) | `mn_o_fund`, `mn_o_fund_done` / `mn_o_fund_s`; monto **`per_mo_amt`** (ya existe; es la de los gastos del año). En 0: `mn_o_fund_any` «lo que puedas» = | `S.fund.monthly` | «Agregué a mi ahorro» `shFund('add')` (=) |
| 11 | «Gastos del año · Una parte cada mes · ₡28,708 ›» | = | `mn_o_year`, `mn_o_year_s` | `yearlyMonthly()` | Baja a la tarjeta de gastos del año (=) |
| 12 | «Lo que te queda: unos **₡9,000** por semana.» (texto) | **Se quita.** Repetía la línea 3 | `mn_o_rest` queda sin uso, como `hero_free` | — | — |
| 13 | (no existe) | **Fila «Lo que te queda · ₡41,292»** en texto plano. No alcanza: «No alcanza por · ₡108,708» | `mn_left_eb` / `mn_short` (ya existen; `mn_left_eb` era el rótulo de arriba) | `freeCash()` | **Ninguno.** Es un `div`: no es botón, no tiene `tabindex`, cuadrito, ✓ ni flecha. La flecha se deja invisible para que el monto quede en la misma columna que los de arriba (6e9 E). Va en negrita con una raya arriba propia (`border-top: var(--hair)`): la regla `.row-btn:last-of-type` le quita la raya de abajo a «Gastos del año». Sale solo si hay lo básico |
| 14 | «El ✓ aparece solo cuando anotás el pago o lo que apartaste.» | = | `mn_o_hint` | — | — |

Capturas: `diseno-v1/01-pagina-390.png` (página entera), `02-tarjeta-tu-mes-390.png`, `03-tarjeta-320-noche-en.png`, `04-no-alcanza-320.png`, `05-sin-basico-390.png`, `06-sin-deudas-390.png`, `07-cuotas-320.png`, `13-tarjeta-390-en.png`.

**Lo que se ve al abrir (390 × 844):** «TU MES», ₡41,292, la línea de la semana, el rótulo de la lista, «Te llega al mes» y «Lo básico». Hoy se ve la tarjeta «Lo que te queda» y el principio de la otra. «Más abajo» tapa «Un orden sencillo…», igual que hoy (6l G, Wilmer lo aceptó).

### 1.3 Lo que sigue en Tu plata (sin cambios de diseño)

| Tarjeta | Cambio |
|---|---|
| Consejo del día (`#moneyTip`) | Ninguno |
| «Ahorro de emergencia» (`#fundCard`): ₡1,800,000, meses, escalones, «Agregué», «Usé», «Entradas y salidas» | Ninguno. Sigue a la vista y empieza a 1,314 px (hoy, 1,311) |
| «Gastos del año» (`#yearlyCard`) | Ninguno |
| «Tu aguinaldo» | Ninguno en la pantalla. Solo cambian los datos de ejemplo (falla d, 3.4) |

### 1.4 Recorrido de la pestaña («¿Cómo funciona esta pantalla?», `TIPS.savings`)

| Paso | Antes | Después | Textos |
|---|---|---|---|
| 1 | Ilumina `#moneyCard` (la tarjeta «Lo que te queda» entera) | Ilumina **`#moneyHead`** (rótulo, número y semana; 132 px de alto, medido). Si no está, `#moneyCard` | `ct_mn1_t` «Lo que te queda», `ct_mn1_b` / `ct_mn1n_b` = |
| 2 | Ilumina `#payOrder .row-btn` (la primera fila, «Lo básico») | Ilumina **`#payOrder [data-action=ess]`**. Sin el cambio, la primera fila sería «Te llega al mes», que no es un paso | `ct_mn2_t`, `ct_mn2_b` = |

El título del paso 1, «Lo que te queda», le pone nombre al número de «Tu mes». No se reinicia `S.tips.money`: los dos consejos dicen lo mismo. Capturas: `11-recorrido-1.png` y `12-recorrido-2.png`.

### 1.5 Hoy y el recibo: sin cambios

| Dónde | Texto | Clave | Número |
|---|---|---|---|
| Hoy, `#untilCard` | HASTA QUE TE PAGUEN · Te quedan ₡41,292 hasta el 24 · Ver de dónde sale › | `eb_until`, `until_left`, `until_open` | `freeCash()` |
| Recibo `shUntil` (desde Hoy y desde Tu plata) | HASTA QUE TE PAGUEN · **Te quedan ₡41,292** · filas con «Cambiar» · «Te quedan hasta el 24 ₡41,292» | `eb_until`, `r_h_left`, `r_left`… | `freeCash()` y las mismas cinco partes |

---

## 2. Cómo se cumplen las tres cosas de D y el ahorro a la vista

1. **La lista empieza con «Te llega al mes».** Es la fila 7: la primera fila de la lista, antes de «Lo básico». Usa la clave del recibo, sin texto nuevo. El rótulo de la lista no cambia: «Cuando te pagan» seguido de «Te llega al mes» se lee como lo que pasa cuando te pagan. D usaba «Adónde va», un texto que no existe en la app. Recomiendo que la fila se pueda tocar (pregunta 1).
2. **Un solo «Tu mes».** Es el rótulo de la tarjeta que junta el número y la lista. Busqué en los dos diccionarios: «Tu mes» no está en ningún texto de la app, ni en español ni en inglés. La pestaña sigue «Tu plata» y el recibo sigue «Hasta que te paguen · Te quedan ₡41,292». No hay hoja «Tu mes» ni enlace «Ver tu mes ›».
   **Por qué hay que juntar las tarjetas:** si «Tu mes» quedara en la tarjeta de arriba sola, nombraría un número suelto («Tu mes ₡41,292») y la cuenta que lo explica quedaría en otra tarjeta. En A, «Tu mes» era la tarjeta que juntaba las dos cosas, y así se probó (T1: 0 fallas).
3. **«Lo que te queda» sin cuadrito.** Es la fila 13, texto plano, como el total del recibo. Así la tarjeta dice «lo que te queda» una vez y no tres: el rótulo de arriba pasa a «Tu mes» y la línea 12 se quita. u2 había avisado de esas tres veces.
4. **El ahorro a la vista.** La tarjeta no se toca y queda a la misma altura. La fila del ahorro se lee mejor con «al mes» (3.2).

**Los números cuadran (regla 10).** No hay matemática nueva: todo sale de `freeCash()` y de las mismas cinco partes que ya usa el recibo. Lo medí en la maqueta:

| Comprobación | Resultado (88 combinaciones de ancho, tema, idioma y estado) |
|---|---|
| Número grande = `money(freeCash())` | Sí, en todos los estados con lo básico y que alcanza |
| «Te llega al mes» − filas = «Lo que te queda» (con signo si no alcanza) | Sí, en todos los estados con lo básico. Ejemplo: 1,450,000 − 1,408,708 = 41,292 |
| Hoy y el recibo dicen el mismo número | Sí: «Te quedan ₡41,292 hasta el 24» y «Te quedan ₡41,292 … ₡41,292» |
| Cada fila = su fila del recibo | Sí: 1,450,000 / 800,000 / 520,000 / 60,000 / 28,708 |
| «Tus deudas · Al mes, en total» = Deudas › Tu plan «Al mes, en total» | Sí: los dos dicen ₡520,000 |
| Sin la regla 9b (deudas en 0 con pago a deudas de ₡520,000) | **No cuadra:** las filas suman 888,708 y el total dice 41,292. Es el control que falla; con la regla, cuadra |

---

## 3. Las cuatro fallas comunes (u3)

| | Hoy | ¿Entra en esta tanda? | Cómo |
|---|---|---|---|
| (a) «Toca pagar el 20» sin mes; el 1 de octubre el pago de setiembre sin anotar desaparece sin aviso | Sigue | **No. Recomiendo una tanda propia justo después** (pregunta 3) | Está en Hoy, en la hoja del mes, en Deudas y en el motor (`monthPayments`), no en Tu plata. Pide dos textos (fecha con mes; «ya pasó») y una regla del motor: qué pasa con un pago del mes pasado sin anotar. Eso toca `mathcheck.py` y varias pruebas. Tiene que estar antes de la prueba con personas reales |
| (b) La fila del ahorro se lee como lo ahorrado | Sigue (el nombre ya es uno solo) | **Sí** | El monto dice «₡60,000 al mes» con `per_mo_amt`, sin texto nuevo. La fila sigue abriendo «Agregué» (spec 6e9 B: la fila lleva adonde se hace). La tarjeta con ₡1,800,000 sigue a la vista debajo |
| (c) «Tus deudas» saca a Hoy; la hoja no tiene total; «Tus pagos» nombra dos montos | Sigue en parte | **Sí, el salto y el nombre** | La fila abre la hoja aquí (`data-action="month"`; con una sola deuda también abre la hoja; hoy salta a Hoy sin hoja). El subtítulo pasa a «Al mes, en total», el mismo texto que Deudas usa para ₡520,000; «Tus pagos» queda solo para ₡435,500, como pide la regla de G0 (6l F3). **No se agrega total a la hoja:** lo pagado puede no ser igual al pago del mes y saldría otro número que no cuadra. Necesita su propio diseño |
| (d) Aguinaldo de los ejemplos igual al salario | Sigue (son los datos de ejemplo) | **Sí, si lo aprobás** (pregunta 4) | `aguinaldo: 0` en los 7 ejemplos (`base`, `cards`, `small`, `house`, `tight`, `split`, `cuotas`). La tarjeta sale como para una persona nueva: el campo vacío y sin reparto. No hay texto nuevo. Además, un respaldo viejo sin aguinaldo hereda 0 y no ₡1,450,000 (restaurar hace `Object.assign(sample(), respaldo)`) |

---

## 4. Textos nuevos

Uno solo.

| Clave | Español | Inglés | Alternativa |
|---|---|---|---|
| `mn_month` | **Tu mes** | **Your month** | «This month». No la recomiendo: choca con «This month's payments», el título de la hoja del mes en inglés |

**Claves que ya existen y cambian de lugar:** `brk_income` (fila 7), `wz5_row_total` (subtítulo de la fila 9), `per_mo_amt` (monto de la fila 10), `mn_left_eb` y `mn_short` (fila 13), `r_h_short` (número de arriba cuando no alcanza).
**Salen de la pantalla:** `mn_o_rest` y `mn_o_debts_s`. Se quedan en el diccionario sin uso, como `hero_free`, hasta una limpieza aparte. No se arma ninguna frase con pedazos (regla 7): cada texto sale entero de su clave.

---

## 5. Lo que no se hace, y por qué

| Del prototipo o de la ronda 2 | Por qué no |
|---|---|
| Barra de colores y puntos de color (A) | La decisión no los pide. El tramo blanco se leyó como una «D» suelta (P16) y suma ruido |
| Hoja «Tu mes» y enlace «Ver tu mes ›» (A) | Habría dos «Tu mes» (35 de 36 lo marcaron). El recibo se queda como está (6l R) |
| Las 4 partes de «Lo básico» y su hoja (A) | Siguen pendientes de tu decisión (6e9 B). Piden datos nuevos (`essParts`), respaldo y fusión. La tarea T2 que salió bien se midió con las partes y no dice nada del campo único |
| Que la fila del ahorro abra una hoja con el ahorro (A) | 6e9 B dice que la fila lleva a «Agregué». La falla (b) era de lectura y se ataca con «al mes». Medir T4 con esto antes de cambiar el toque |
| Hoja propia para «Gastos del año» (A) | Hoy baja a la tarjeta y T6 tuvo 0 fallas |
| Pestaña «Tu mes», «Adónde va, en este orden», tarjeta «También», aguinaldo detrás de una fila (D) | Es el diseño D, que no se eligió. El nombre de la pestaña es la pregunta para las personas reales (recomendación 4 de la síntesis) |
| Signos «−» en la lista | La lista es un orden de pasos y D, sin signos, se leyó «como una cuenta» (P33). El recibo con signos queda a un toque. Si en la prueba alguien suma todo, se agregan: no piden texto |
| Total en «Pagos de este mes» | Saldría otro número que no siempre es ₡520,000 (ver 3c) |
| Unir los nombres del recibo («Pago a deudas», «Ahorro», «Lo básico (tu cálculo)») con los de la lista | La decisión deja el recibo como está. Queda anotado para después |
| Quitar el botón «Anotar lo básico» de arriba cuando no hay lo básico (la fila hace lo mismo) | Es ruido menor. Si se quita, el paso 1 del recorrido ilumina un bloque sin botón y `primerusotest` pierde su caso (`consejos_iluminado_sigue`). Lo dejo como está |
| Subir la tarjeta del ahorro antes del consejo | La decisión pide el ahorro «a la vista» y ya lo está, a la misma altura que hoy |
| Cambios en Hoy | Ninguno. La clave `hero_free` sin uso se limpia aparte |

---

## 6. Riesgos

| Riesgo | Qué medí o qué falta |
|---|---|
| **320 px** | Medido a 320, 360 y 390: nada se sale de la pantalla ni de la tarjeta, todos los montos van en una columna y ninguna palabra se parte. **La prueba falló primero:** con «₡60,000 a month» en una línea, a 320 se partía «emerge-ncy» (lo vi en la captura de la primera corrida); con el monto en una línea y un tope del 50 %, se partía «emergenci-a». Con `width:min-content`, «al mes» baja debajo del número y ya no se parte nada. No comprobado en iPhone |
| **Noche** | Capturas de noche a 320 y 390: se lee bien. La fila 13 usa los tokens de siempre (`--hair`, texto). No pasé `botonestest` ni `margenestest` (todavía no hay código) |
| **Inglés** | «YOUR MONTH», «Take-home pay», «Each month, in total», «₡60,000 / a month», «What you have left» en dos líneas a 320. Sin desbordes |
| **Sin salario** | Ajustes no deja poner 0 (`qtest ok_sal0`). Si llega un 0 de un archivo, la fila dice ₡0 y el total «No alcanza por»: cuadra. «Te llega al mes» sirve para pensión, renta o negocio (6l P, 14) |
| **Sin deudas** | `freeCash()` resta ₡520,000 aunque todas las deudas estén en 0: `S.budget` no se borra al terminar. Por eso existe la regla 9b, y con ella la lista cuadra. **Hallazgo aparte, de antes de este diseño:** quien termina todas sus deudas sigue viendo ₡520,000 restados en Hoy, en el recibo y ahora en la lista. ¿Pasa a 0, o al ahorro? Es una decisión de producto para otra tanda |
| **Una deuda** | Medido a 320: la fila abre la hoja con 1 pago y te quedás en Tu plata (`10-una-deuda-320.png`). Hoy salta a Hoy sin hoja |
| **Compra a cuotas** | Ejemplo `cuotas`: cuadra (750,000 − 640,000 = 110,000). La lógica del ✓ no cambia |
| **Decimales (6l M)** | Cada fila redondea por su lado. En la prueba (salario 1,450,000.6; básico 800,000.6; ahorro 60,000.6) cuadró, pero con otros montos puede faltar o sobrar ₡1–2. Ya pasa hoy en el recibo. La prueba nueva lo cubre con un caso; si falla, se decide aparte |
| **Respaldo entre teléfonos** | No hay datos nuevos ni cambia `dataSig()`, `okShared`, `okFile` ni la fusión. Solo cambian los datos de ejemplo, que no viajan |
| **Recorrido y consejos (`tips.money`)** | Cambian los dos selectores (1.4). No hay texto nuevo y no se reinicia nada |
| **Regla 6 (`esc`)** | La tarjeta no muestra texto de la persona: los nombres de deudas están en la hoja, que ya usa `esc` |
| **Toque perdido en «Ver de dónde sale»** | En A, «Ver tu mes ›» fue un toque perdido para T2 («¿Para qué, si es lo mismo?»). Aquí el recibo trae otras cosas («Cambiar», el período, el «por día» y la frase honesta; 6e9 B, v7.34). Hay que medirlo en la prueba con agentes |
| **Pruebas que se rompen (a propósito)** | `v734test.py`: `card_simple` y `card_one_font_line` (pasan a medir `#moneyHead`), `debts_row_goes_to_today` (se invierte). `tourtest.py`: «lo que te queda» espera `#moneyCard` (pasa a `#moneyHead`). `v751/r2-08.py`, caso 1: supone el ejemplo con aguinaldo (solo con la falla d) |
| **Pruebas que deberían seguir pasando y hay que leer** | `primerusotest.py` (el botón de lo básico sigue en la cabeza), `hoytest.py` (el primer `.body` de `#moneyCard` sigue siendo el de la cabeza), `v725test.py`, `v729test.py` (`savings_tips_auto`: 2 pasos), `invariantes.py` (paridad de `mn_month`), `botonestest.py`, `margenestest.py`, `journey.py`, `campostest.py`, `seguridadtest.py`, `nametest.py`, `qtest.py`, `ntest.py`. No corrí la suite: no hay código todavía |

---

## 7. Plan de construcción

Sobre la punta de `proto/l-cambiar`, después de 6l Q, como pide 6l R. Un commit por cambio, en este orden. Cada commit arregla las pruebas viejas que rompe a propósito y lo dice en el mensaje.

0. **Spec 6l R:** este diseño en corto, las decisiones de Wilmer y la nota en 6e9 B (la lista ya no termina en «unos {week} por semana»). Va antes del código (regla 1).
1. **Prueba nueva `pruebas/rtest.py`**, escrita por un agente distinto del que construye (regla 12). Corre con el reloj fijo, a 320 y 390, en español y en inglés, de día y de noche, con `SOLO=` para correr un caso. Cada caso tiene que **fallar contra la punta actual** antes de construir:
   - r01: la lista empieza con «Te llega al mes» = `S.salary`. Al tocarla abre `#sSal`; guardar vuelve a Tu plata con la fila y el número nuevos.
   - r02: «Tu mes» sale una sola vez, mirando las 4 pestañas, el recibo y las hojas de Tu plata. El recibo dice «Hasta que te paguen» y «Te quedan».
   - r03: la fila «Lo que te queda» no es botón: sin `tabindex`, ✓, cuadrito ni flecha visible. Tocarla no abre nada.
   - r04: ingreso − filas = total, en 8 estados (base, no alcanza, sin lo básico, ahorro 0, deudas en 0, cuotas, una deuda, decimales).
   - r05: el mismo número en Hoy, en Tu plata (grande y fila) y en el recibo (título y total).
   - r06: «por semana» sale una vez en Tu plata.
   - r07: la fila del ahorro dice «al mes» y ninguna palabra de la tarjeta se parte a 320 en los dos idiomas. El control de la maqueta (`«emergenci-a»`) muestra que puede fallar.
   - r08: «Tus deudas» abre «Pagos de este mes» con `tab==='savings'`, también con una deuda. Cerrar y el atrás del navegador te dejan en Tu plata.
   - r09: subtítulo «Al mes, en total» con el mismo monto que Deudas › Tu plan.
   - r10: deudas en 0 con pago a deudas: la fila sale y la lista cuadra. Control: sin la regla falla (888,708 contra 41,292).
   - r11: el paso 1 del recorrido ilumina `#moneyHead` y el paso 2, «Lo básico».
   - r12: aguinaldo 0 en los 7 ejemplos (solo con tu sí).
2. **Una tarjeta «Tu mes»:** se juntan `#moneyCard` y `#payOrder`, entra la clave `mn_month` en español e inglés, la puerta va al final y cambian los selectores del recorrido. Pasan r02 y r11.
3. **Fila «Te llega al mes»** (tocable o no, según tu respuesta). Pasa r01.
4. **Fila «Lo que te queda»** en texto plano, sale la línea repetida de la semana y entra la regla 9b. Pasan r03, r04, r05, r06 y r10.
5. **«₡60,000 al mes»** (falla b). Pasa r07.
6. **«Tus deudas» abre la hoja aquí y dice «Al mes, en total»** (falla c). Pasan r08 y r09.
7. **Aguinaldo de los ejemplos en 0** (falla d, con tu sí). Pasa r12; se ajusta `v751/r2-08.py`.
8. **Cierre:**
   - versión y caché `homecoming-v7.N` en `sw.js`;
   - la suite de CLAUDE.md completa, leída valor por valor, sin errores de consola;
   - `revisor-entrega`, y `revisor-iphone` para márgenes y botones;
   - se publica primero en el **enlace de prueba aparte**, no en el de Wilmer;
   - después, la prueba con agentes: T1, T2 y las 8 personas, midiendo T4 («¿cuánto llevás ahorrado?»), T7 y los toques perdidos en «Ver de dónde sale» y en la fila «Lo que te queda».

Costo estimado: 3–5 horas con pruebas, sin contar la tanda de la falla (a).

---

## 8. Preguntas para Wilmer

1. **¿«Te llega al mes» se puede tocar?**
   - (a) **Sí, abre la hoja chica del ingreso** que ya usa el recibo. Es la recomendada: todas las otras filas de la lista se tocan, P18 y P29 la tocaron para corregir su ingreso, y no pide texto nuevo.
   - (b) No se toca y no lleva flecha, como en D. Es lo que se probó, pero sería la única fila muerta de la lista: el mismo problema del cuadrito.
2. **El texto nuevo:** «Tu mes» / «Your month», como rótulo de la tarjeta de arriba de Tu plata. Es el único lugar de la app con ese nombre.
   - (a) **Así**, recomendada.
   - (b) En inglés, «This month». No la recomiendo: choca con «This month's payments».
3. **«Toca pagar el 20» sin mes (falla a):**
   - (a) **Una tanda propia justo después de esta**, con su diseño. Es la recomendada: toca Hoy, Deudas y el motor, y pide decidir qué pasa con un pago del mes pasado sin anotar.
   - (b) Meterla en esta tanda. Esta crece y tarda más en llegar a tu teléfono.
4. **Aguinaldo de los 7 ejemplos:**
   - (a) **Vacío (0)**, recomendada: la tarjeta se ve como la ve una persona nueva y nadie siente que la app adivina («si adivinan eso, ¿qué más adivinan?», P22).
   - (b) Dejarlo igual al salario. Así los ejemplos muestran el reparto sugerido, pero sigue la desconfianza que marcaron 32 de 36.

**Hallazgo aparte, para otra tanda:** al terminar todas las deudas, el pago a deudas sigue restando en «lo que te queda» (6, «sin deudas»). Es de antes de este diseño.

---

## Cómo llegué aquí

- **Supuse** que «A» es la Tu plata de la app de hoy y no la piel del prototipo. Así lo dice el pedido. Tomé de A solo la tarjeta que junta el número y la lista, porque sin eso «Tu mes» nombra un número suelto. Supuse que «una sola pantalla se llama Tu mes» quiere decir esa tarjeta: la pestaña sigue «Tu plata» y el recibo sigue «Te quedan». Igual lo dejo como pregunta 2.
- **Lo que más pesé:** que los números cuadren (regla 10) y la menor cantidad de palabras. Por eso la fila del total reemplaza la línea repetida, y por eso solo hay una clave nueva. También pesó no romper lo que funciona: ids, puertas y hojas existentes.
- **Lo comprobé en una maqueta en vivo, no en código:** 88 combinaciones medidas, más los toques, el atrás, el recorrido y una deuda. Dos pruebas fallaron antes de pasar: la palabra partida a 320 y la lista sin la regla 9b. Eso dice que las dos pruebas pueden fallar. **No comprobado en iPhone, en Safari ni con la suite.**
- **Dudas:** si una fila «Te llega al mes» tocable confunde a quien solo quiere leer; si «Al mes, en total» se entiende sin ver Deudas; y si «Ver de dónde sale» al final vuelve a ser un toque perdido. Ninguna se probó con personas.
- **Sesgos posibles:** quería un diseño corto y pude subestimar lo que cuesta juntar las tarjetas en el recorrido de iPhone (6l G). Leí las síntesis hechas por el mismo sistema; contrasté con el código y la maqueta, no con personas.
- **Skills:** revisé la lista. `artifact-design` y `docs` no aplican: el pedido es un `.md` en una ruta fija, como insumo del paso siguiente. `dataviz` tampoco: no hay gráfico. No pasé este archivo por `revisor-entrega`: aquí no lo tengo. Lo decide el orquestador.
- **No toqué nada dentro de `/home/user/Homecoming`.** Leí la rama con `git log` y `git show`; todo lo que escribí está en `presupuesto-a/`.
