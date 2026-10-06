# «Tu plata» con A y tres cosas de D: diseño final

Fecha: 2026-10-03. Para 6l R («la a entonces, a ver qué tal nos va»).
Reemplaza a `diseno-v1.md`. Resuelve o rechaza, con motivo, los hallazgos de `critica-fidelidad.md` y `critica-reglas.md` (tabla en la sección 9).
**Base:** la punta de `proto/l-cambiar`, hoy `4d690b8` (v7.55). Ningún commit entre `241cbc7` y la punta toca Tu plata, Hoy ni el recibo.
**Regla del diseño:** cambia lo que pide 6l R, más lo justo para que la cuenta cuadre. Todo lo demás que se ve distinto es una pregunta para Wilmer (sección 8). Se construye con las respuestas, no con las recomendadas.

**Maqueta en vivo.** `trabajo-final/mock.js` reemplaza `moneyTop()`, `vSavings()`, `freeCash()`, `shUntil()` y `TIPS.savings` en la página abierta, sin tocar archivos. `window.__V` elige la opción de cada pregunta. La medí con `trabajo-final/maqueta.py` sobre una copia de la punta, en Chromium, con el reloj fijo el 3 de octubre de 2026:
- 14 estados × 320, 360 y 390 px × día y noche × español e inglés = **168 combinaciones, 0 problemas** (nada se sale, ninguna palabra se parte, los montos en una columna, la cuenta cuadra, el monto del ahorro en 2 renglones).
- Toques, atrás, recorrido y una deuda de verdad, a 390 y 320.
- Controles que tienen que fallar, y fallan (2.5).
- Resultados: `trabajo-final/maqueta.json`. Capturas de trabajo: `trabajo-final/capturas/`.

**No comprobado en iPhone ni en Safari.** No es código construido: es la maqueta.

---

## En corto

- **Siguen dos tarjetas, como hoy.** Arriba, «Lo que te queda», el número y «Por semana…». Debajo, la lista.
- **La lista se llama «Tu mes».** Es el único texto nuevo y el único «Tu mes» de la app. Reemplaza «Cuando te pagan, en este orden» y su bajada. El número de arriba conserva su nombre.
- **La lista es la cuenta del mes:** empieza con «Te llega al mes» y termina con el total «Lo que te queda» en texto plano, con una raya más gruesa arriba. El total no se toca. Sale la línea «Lo que te queda: unos ₡9,000 por semana.».
- **La cuenta siempre cuadra:** una sola función da las partes ya redondeadas a Hoy, al recibo, a Tu plata y al paso 3 de Armá tu plan (P6). Y el pago a deudas deja de restarse cuando ya no hay deudas (P7).
- **Sin «Ver de dónde sale ›» en Tu plata (P2).** La lista ya muestra de dónde sale. Hoy lo conserva.
- **Ahorro:** la fila dice «₡60,000 / al mes» y al tocarla baja a la tarjeta del ahorro (P4). El consejo del día pasa debajo del ahorro: el ahorro empieza a 1,056 px; hoy, a 1,311.
- **«Tus deudas»** abre «Pagos de este mes» encima de Tu plata y dice «Al mes, en total» (P5).
- **Aguinaldo de los ejemplos en 0** (P8).
- **Menos palabras:** la pestaña pasa de 264 a 251 en español y de 267 a 252 en inglés (medido igual que la crítica).

---

## 1. Antes → después, de arriba a abajo

Datos: ejemplo «base», 390 px, 3 de octubre. «=» quiere decir que no cambia. Pn es la pregunta n de la sección 8.

### 1.1 Encabezado (sin cambios)

Título «Tu plata» (`tab_savings`), bajada (`sav_lead`) y «¿Cómo funciona esta pantalla? ›» (`ct_help`).

### 1.2 Tarjeta «Lo que te queda» (`#moneyCard`, billetera)

| Elemento | Antes | Después | Clave |
|---|---|---|---|
| Rótulo | LO QUE TE QUEDA / NO ALCANZA POR | = | `mn_left_eb` / `mn_short` |
| Número | ₡41,292 | = (sale de las partes redondeadas, P6) | `freeCash()` |
| Línea | Por semana: unos ₡9,000, para lo que no está en lo básico. | = | `mn_week` |
| Puerta | Ver de dónde sale › (abre el recibo) | **Se quita (P2).** Si Wilmer dice que no, queda donde está hoy, bajo la línea; no se mueve al final | `mn_see` queda sin uso |
| Sin lo básico | «Anotá lo básico…» y botón «Anotar lo básico» | = | `until_need_ess`, `until_add_ess` |

Mide 178 px de alto; hoy, 234. Sigue siendo «número y una línea», como pidió Wilmer en v7.34, sin el enlace.

### 1.3 Tarjeta «Tu mes» (`#payOrder`, sin arte)

| # | Antes | Después | Clave | Toque |
|---|---|---|---|---|
| 1 | Rótulo CUANDO TE PAGAN, EN ESTE ORDEN | **TU MES** (P1) | **`mn_month` nueva** | — |
| 2 | Un orden sencillo para que la plata alcance. | **Se quita** | `mn_order_sub` queda sin uso | — |
| 3 | (no existe) | **Te llega al mes · ₡1,450,000 ›**, sin subtítulo | `brk_income` (la del recibo) | Hoja chica «Lo que te llega al mes» (`data-action="settings" data-f="sSal"`), la misma del «Cambiar» del recibo (P3). Medido: guardar 1,500,000 te deja en Tu plata y la fila, el número y el total pasan a ₡91,292 |
| 4 | Lo básico · Casa, comida, pasajes y recibos · ₡800,000 › | = | `mn_o_ess`, `mn_o_ess_s` | `shEss()` = |
| 5 | Tus deudas · Tus pagos de este mes · ₡520,000 ›. Salta a Hoy | Tus deudas · **Al mes, en total** · ₡520,000 ›. **Abre la hoja encima de Tu plata** (P5). Hecho: «Pagadas este mes ✓» = | `mn_o_debts`; subtítulo `wz5_row_total` (el de Deudas › Tu plan para ese número) | `shMonth()`; sin pagos del mes, `shBudget()`. Medido: también con una sola deuda; cerrar y el atrás del navegador te dejan en Tu plata |
| 5b | Sale si hay deudas con saldo | Sale **si la cuenta resta un pago a deudas** (la parte de deudas > 0). Con P7 (a), eso es: hay deudas con saldo, o hubo pagos desde el último día de pago. En ese último período lleva ✓ | — | — |
| 6 | Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000 › | = · **₡60,000 / al mes** (dos renglones: el número arriba, «al mes» abajo) (P4) | `mn_o_fund`, `mn_o_fund_done` / `mn_o_fund_s`; monto `per_mo_amt` con espacio duro (sección 4). En 0: «lo que puedas» = | **Baja a la tarjeta del ahorro** (`data-action="tab" data-scroll="fundCard"`, como «Gastos del año») (P4). Medido: la tarjeta queda a 198 px del borde, con ₡1,800,000 y «Agregué» a la vista |
| 7 | Gastos del año · Una parte cada mes · ₡28,708 › | = | `mn_o_year`, `mn_o_year_s` | Baja a su tarjeta = |
| 8 | Lo que te queda: unos **₡9,000** por semana. | **Se quita.** Lo reemplaza el total. «Por semana» queda una vez, arriba | `mn_o_rest` queda sin uso | — |
| 9 | (no existe) | **Total: Lo que te queda · ₡41,292.** No alcanza: «No alcanza por · ₡108,708». Solo si hay lo básico | `mn_left_eb` / `mn_short` | **Ninguno** |
| 10 | El ✓ aparece solo cuando anotás el pago o lo que apartaste. | = | `mn_o_hint` | — |

**El total no es una fila** (hallazgo I3):
- Es un `div` con id `mnTot`: sin `button`, `tabindex`, `role`, cuadrito, ✓ ni cambio al pasar el dedo.
- Raya de 2 px con el token `--line` arriba. Las filas se separan con 1 px de `--hair`. Así se lee como el total de un recibo.
- Etiqueta y monto en negrita. El monto queda en la misma columna que los de arriba (se reserva el ancho de la flecha, sin dibujarla): la resta se lee de un vistazo.
- Medido: tocarlo no abre nada ni cambia de pestaña.

**El monto del ahorro, siempre en dos renglones** (hallazgo 2 de reglas):
- La columna del monto de esa fila se angosta (`width:min-content; min-width:5em`).
- `per_mo_amt` lleva espacio duro entre «al» y «mes» (sección 4).
- Lo medí: con el arreglo que proponía la crítica (solo `min-width`) sale «₡60,000 al / mes»; con el espacio duro, «₡60,000 / al mes». Igual en inglés, con $50, ₡500 y ₡1,234,567.
- De paso arregla un defecto de hoy: a 320 px, con «lo que puedas» y «Apartado ✓», «emergencia» se partía (medido en la app de la punta, sin maqueta). Con la columna angosta, «lo que / puedas» y no se parte nada.

**Lo que se ve al abrir (390 × 844):** «LO QUE TE QUEDA», ₡41,292, la semana, «TU MES», «Te llega al mes», «Lo básico» y «Tus deudas». Hoy se ve hasta «Lo básico».

### 1.4 Lo que sigue en Tu plata

| Tarjeta | Cambio |
|---|---|
| «Ahorro de emergencia» (`#fundCard`) | Ninguno por dentro. Sube: empieza a 1,056 px (hoy, 1,311) |
| Consejo del día (`#moneyTip`) | **Pasa debajo del ahorro**, antes de «Gastos del año» (incluido; P9). Sin mover el consejo, el ahorro empezaría a 1,227 px |
| «Gastos del año» (`#yearlyCard`) | Ninguno. «₡17,500 al mes» lleva el espacio duro; no cambia cómo se ve a 320–390 (medido) |
| «Tu aguinaldo» | Ninguno. Solo cambian los ejemplos (P8) |

### 1.5 Recorrido («¿Cómo funciona esta pantalla?», `TIPS.savings`)

| Paso | Antes | Después | Textos |
|---|---|---|---|
| 1 | Ilumina `#moneyCard` | = (la tarjeta se llama «Lo que te queda», como el título del paso) | `ct_mn1_t`, `ct_mn1_b` / `ct_mn1n_b` = |
| 2 | Ilumina `#payOrder .row-btn` (hoy, «Lo básico») | Ilumina **`#payOrder [data-action=ess]`**. Sin el cambio, iluminaría «Te llega al mes» | `ct_mn2_t` «Cuando te pagan», `ct_mn2_b` «Seguí este orden…» = |

El título del paso 2 no es un nombre: dice cuándo se usa la lista. Medido: paso 1 de 178 px, paso 2 en «Lo básico». No se reinicia `S.tips.money`.

### 1.6 Hoy y el recibo

| Dónde | Cambio |
|---|---|
| Hoy, `#untilCard` | Ninguno en el diseño. El número sale de las mismas partes redondeadas (P6) y deja de restar el pago a deudas cuando ya no hay deudas (P7) |
| Recibo `shUntil()` | Título «Te quedan…» y nombres de las filas =. Usa las mismas partes. Con P7 (a), la fila «Pago a deudas» no sale cuando esa parte es 0, como ya pasa con «Ahorro» en 0 |
| Armá tu plan, paso 3 (`wizFundPreview`) | «Te quedan {free} al mes…» resta las partes redondeadas. No medido en la maqueta; lo cubre r05 |

### 1.7 Si Wilmer elige otra opción

| Respuesta | Qué cambia | Medido (390, español) |
|---|---|---|
| P1 (b), «Tu mes» encima del número | Una sola tarjeta (`#moneyCard` con `#moneyHead` y `#payOrder` adentro); la lista conserva «Cuando te pagan, en este orden» y su bajada; el paso 1 del recorrido ilumina `#moneyHead`. Sin lo básico o si no alcanza, el número sigue bajo «Tu mes» (no se cambia por una frase) | 261 palabras; ahorro a 1,075 px |
| P1 (c), sin «Tu mes» | La lista conserva su rótulo y su bajada. Cero textos nuevos | 263 palabras; ahorro a 1,117 px |
| P2 «no» | La puerta queda bajo la línea de la semana, como hoy | 256 palabras; ahorro a 1,112 px |
| P4 solo «al mes» | La fila sigue abriendo «Agregué a mi ahorro» | — |
| P9 «no» | El consejo queda entre la lista y el ahorro | ahorro a 1,227 px |

---

## 2. Cómo se cumplen las tres cosas de D y el ahorro a la vista

1. **«Te llega al mes» abre la lista.** Fila 3, con la clave del recibo. Recomiendo que se toque (P3): todas las demás filas se tocan, y P18 y P29 la tocaron en la prueba para corregir su ingreso.
2. **Un solo «Tu mes».** Es el rótulo de la lista, lo más cercano a D: allá «Tu mes» envolvía la lista y el número se llamaba «Lo que te queda». T1 eligió D por esas dos palabras: «‹Tu mes› y ‹Lo que te queda› los entiendo sin pensar».
   - Con «Tu mes» encima del número (v1), la gente lo leyó como el nombre del número (P10, P18 y P29: «Tu mes ₡21,292»). Por eso no lo recomiendo.
   - No hay hoja «Tu mes» ni enlace «Ver tu mes ›». La pestaña sigue «Tu plata» y el recibo sigue «Hasta que te paguen · Te quedan…».
   - **No se probó** como rótulo de una lista dentro de «Tu plata». Siguen dos nombres, uno afuera y otro adentro (P8, P28); el nombre de la pestaña es la pregunta para las personas reales (recomendación 4 de la síntesis).
   - Ya no hace falta juntar las tarjetas (hallazgo I2). El dato «T1: 0 fallas» de v1 era de Hoy y no se usa.
3. **«Lo que te queda» sin cuadrito.** Es el total (fila 9), con aspecto de total y no de fila. Cierra la cuenta que abre «Te llega al mes».
4. **El ahorro a la vista.** La tarjeta no cambia y sube 255 px. La fila del ahorro lleva a ella (P4): en la prueba, T1 encontró sus ₡1,800,000 así, sin bajar la pantalla, y en D 12 personas se corrigieron con ese mismo toque.

### 2.5 Los números cuadran (regla 10), medido

Invariante: **«Te llega al mes» − filas con monto = total = número de arriba = Hoy = título y total del recibo.** Una sola función (`parts()` en la maqueta) da las cinco partes, cada una redondeada a la unidad de la moneda con `Math.round`, igual que `money()`.

| Estado | Lista | Total y Hoy | ¿Cuadra? |
|---|---|---|---|
| base | 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 | ₡41,292 | sí |
| no alcanza (lo básico 950,000) | … | No alcanza por ₡108,708 | sí |
| ahorro en 0 | sin monto en la fila del ahorro | ₡101,292 | sí |
| sin deudas nunca (pago 0) | sin fila de deudas | ₡561,292 | sí |
| deudas terminadas este período | «Tus deudas · Pagadas este mes ✓ · ₡520,000» | ₡41,292 | sí |
| deudas terminadas antes (P7 a) | sin fila de deudas; el recibo, sin «Pago a deudas» | ₡561,292 | sí |
| una deuda de verdad | 1 pago en la hoja | ₡41,292 | sí |
| compra a cuotas (`cuotas`) | 750,000 − 430,000 − 195,000 − 10,000 − 5,000 | ₡110,000 | sí |
| planilla ₡452,317.48 + mínimo ₡55,500.50 | 452,317 − 300,000 − 55,501 | ₡96,816 | sí |
| salario .40 + lo básico .60 | 1,450,000 − 800,001 − 520,000 − 60,000 − 28,708 | ₡41,291 | sí |
| dólares | 2,500 − 1,200 − 600 − 50 | $650 | sí |
| montos de 8 cifras | … | ₡685,860 | sí |

**Controles que fallan** (así se sabe que la prueba puede fallar):
- Planilla con la resta de hoy: la lista da 96,816 y el total ₡96,817.
- .40/.60 con la resta de hoy: la lista da 41,291 y el total ₡41,292.
- Deudas terminadas antes, sin P7 y con la fila escondida como hoy: 1,450,000 − 888,708 = 561,292, pero el total dice ₡41,292.
- Sin el espacio duro: «₡60,000 al / mes».

---

## 3. Las cuatro fallas comunes (u3)

| | ¿Entra? | Cómo |
|---|---|---|
| (a) «Toca pagar el 20» sin mes; el pago del mes pasado sin anotar desaparece | **No. Tanda propia justo después** (P10) | Toca Hoy, «Pagos de este mes», Deudas y el motor (`monthPayments`). Pide textos y una regla para el pago vencido. El total en «Pagos de este mes» (T1: «tendría que sumarlos») va en esa tanda, porque toca la misma hoja |
| (b) El ₡60,000 se lee como lo ahorrado | **Sí, si Wilmer dice que sí (P4)** | «₡60,000 / al mes» y la fila baja a la tarjeta con ₡1,800,000. «Apartado ✓» en verde queda. Se mide con T4 en la prueba con agentes |
| (c) «Tus deudas» saca a Hoy; «Tus pagos» nombra dos montos | **Sí, si dice que sí (P5)** | Abre la hoja aquí; «Al mes, en total» es lo que Deudas dice de ese mismo número. No dice qué incluye (pagos + lo de más): se mide T3 en la prueba con agentes antes de agregar una línea |
| (d) Aguinaldo de los ejemplos igual al salario | **Sí, si dice que sí (P8)** | `aguinaldo: 0` en los 7 ejemplos. Del 1 de noviembre al 20 de diciembre, Hoy muestra con los ejemplos el paso «Tu aguinaldo», como a una persona nueva (lo midió la crítica: `v751/r2-08` cae el 15 de noviembre) |

---

## 4. Textos

**Nuevo (uno):**

| Clave | Español | Inglés |
|---|---|---|
| `mn_month` | Tu mes | Your month |

**Cambia sin que se vea:** `per_mo_amt` = «{amount} al mes» / «{amount} a month», con espacio duro entre «al» y «mes» y entre «a» y «month». Hay precedente: `until_left` («hasta el»). Afecta también a las filas de «Gastos del año» (medido: igual a la vista).

**Inglés propuesto (P11, baja prioridad):** «Take-home pay» es palabra de asalariado y no sirve para pensión, renta ni negocio (6l P, 14). Ahora queda a la vista en la lista.

| Clave | Español (no cambia) | Inglés hoy | Inglés propuesto |
|---|---|---|---|
| `brk_income` | Te llega al mes | Take-home pay | Comes in each month |
| `f_salary` | Lo que te llega al mes | Take-home pay a month | What comes in each month |

**Claves que cambian de lugar:** `brk_income` (fila 3), `wz5_row_total` (subtítulo de «Tus deudas»), `per_mo_amt` (fila del ahorro), `mn_left_eb` y `mn_short` (total).
**Quedan sin uso** (se limpian aparte, como `hero_free`): `mn_order_eb`, `mn_order_sub`, `mn_o_rest`, `mn_o_debts_s` y, con P2, `mn_see`. Ninguna frase se arma con pedazos (regla 7).

---

## 5. Lo que no se hace, y por qué

| Idea | Por qué no |
|---|---|
| Una sola tarjeta (A) | Con «Tu mes» en la lista no hace falta; solo si Wilmer elige P1 (b). u2 recomendó no hacerlo |
| Barra de colores y puntos (A) | No lo pide la decisión. El tramo blanco se leyó como una «D» (P16) |
| Hoja «Tu mes» y «Ver tu mes ›» (A) | Eran el segundo «Tu mes» (35 de 36) |
| Las 4 partes de lo básico (A) | Esperan la decisión de 6e9 B; piden datos nuevos y fusión |
| Hoja propia de «Gastos del año» (A) | Baja a la tarjeta y T6 tuvo 0 fallas |
| Pestaña «Tu mes», «Adónde va», tarjeta «También» (D) | Es D, que no se eligió |
| Signos «−» en la lista | No piden texto, pero son más marcas; el total con raya ya dice que es una resta. Si en la prueba alguien no entiende la cuenta, se agregan |
| Total en «Pagos de este mes» | Va con la falla (a), que cambia esa hoja (sección 3) |
| Cambiar los nombres del recibo para que sean los de la lista | 6l R deja el recibo. Sin la puerta, ya no está a un toque dentro de Tu plata |
| Línea que diga qué incluye «Al mes, en total» | Texto nuevo; primero se mide T3 |
| «Por semana» contra «por día» (T1: 709 × 7) | Es la regla de 6e9 B; no la toca esta decisión |
| El ingreso «el 24» y la quincena | Después de la beta (6e9 B, «quincena completa») |
| Adónde va la plata al terminar las deudas | Es P7 (b): texto nuevo y su propia tanda |
| Quitar el botón «Anotar lo básico» de arriba | Lo usa el paso 1 del recorrido sin lo básico (`primerusotest`) |

---

## 6. Riesgos

| Riesgo | Qué medí o qué falta |
|---|---|
| «Tu mes» como rótulo dentro de «Tu plata» | No se probó con nadie. Medir en la prueba con agentes: «¿qué es Tu mes?» y «¿qué es ₡41,292?» en Tu plata, no en Hoy |
| Sin «Ver de dónde sale» en Tu plata | Se pierden ahí el período («del 24 de septiembre al 24 de octubre»), el «por día» y la frase honesta. Siguen a un toque desde Hoy. Medir si alguien los busca en Tu plata |
| Toques perdidos en el total | Ya no tiene forma de fila, pero sigue en la columna de montos. Medir los toques ahí |
| Céntimos (P6) | Cambia ₡1 en Hoy y el recibo cuando hay céntimos. `money()` ya redondea con `Math.round` (línea 1385 sin la línea del arte), así que cada fila muestra exactamente la parte que se resta, también con ,5 y con negativos: la duda de la crítica sobre `Intl` no aplica. No toca `simulate` ni `mathcheck.py` |
| Deudas terminadas (P7 a) | El ✓ de «Tus deudas» usa el mes del calendario y la resta usa el período de pago. Si la última deuda se pagó el 28 de setiembre y hoy es 3 de octubre, la fila dice «Pagadas este mes ✓» y resta, aunque setiembre ya pasó: el período (24 set.–24 oct.) es el correcto para la plata. Lo cubre r10. Deudas › Tu plan sigue diciendo «₡520,000 más que tus pagos» sin deudas: va con «Terminaste tus deudas» |
| 320 px, noche, inglés | 168 combinaciones sin problemas, en Chromium. `width:min-content` y el espacio duro deberían comportarse igual en Safari, pero **no comprobado en iPhone** |
| Respaldo entre teléfonos | No hay datos nuevos ni cambia `dataSig()`, `okShared`, `okFile` ni la fusión. Las partes se calculan |
| Regla 6 (`esc`) | La lista no muestra texto de la persona |
| Recorrido en iPhone (6l G) | El paso 1 ilumina una tarjeta más baja que hoy (178 px). El paso 2, la misma fila. Lo revisa `revisor-iphone` |

---

## 7. Plan de commits y pruebas

Sobre la punta de `proto/l-cambiar`, después de 6l Q. Un commit por cambio; cada uno dice qué prueba vieja cambia a propósito y por qué. Primero en el enlace de prueba aparte.

**0. La base tiene que pasar antes.** Lo corrí en la punta `4d690b8` (copia en `trabajo-final/punta/`):
- `primerusotest.py` se cae en la línea 45: espera `#onbIn` y volvió la pantalla del nombre (6l N).
- `v729test.py` se cae en la línea 205: busca `[data-action=more]` y Ajustes ya es corto (16a).
- `v734test.py` falla `need_both_paths`. En `241cbc7` pasaba (crítica de reglas). Hay que ver si es la prueba o la app (12.1 o el 22).
- No corrí el resto de la suite en la punta. `ntest` n03, `campostest` a1 y `v751` R6-01, R7-08 y V750-9 tienen arreglos en `378d536`, `a02ff88` y `4d690b8`: confirmarlo corriendo la suite entera y leyendo cada valor.
- Un commit por prueba arreglada, antes de tocar Tu plata. Si `need_both_paths` es de la app, se para y se le pregunta a Wilmer.

**Commits** (con las respuestas recomendadas; si Wilmer elige otra, cambia el commit, no el orden):
1. **Spec 6l R** con el diseño y las respuestas de Wilmer, y la nota en 6e9 B (la lista ya no termina en «unos {week} por semana»; la fila del ahorro baja a la tarjeta). Va antes del código (regla 1). Borrador: `spec-6lR-borrador.md`.
2. **`pruebas/rtest.py`**, escrita por un agente que no construye (regla 12). Cada caso falla contra la punta antes de construir, y el agente agrega casos propios.
3. **Partes redondeadas** (P6): una función para `freeCash()`, el recibo y el paso 3. Pasa r04 y r05.
4. **Lista «Tu mes»** (P1): `mn_month` ES/EN, sin bajada, fila «Te llega al mes» (P3), total `#mnTot`, sale la línea de la semana, selector del paso 2. Pasan r01, r02, r03, r06 y r11.
5. **Sin «Ver de dónde sale» en Tu plata** (P2). Pasa r14.
6. **Fila del ahorro** (P4): espacio duro en `per_mo_amt`, columna angosta y toque que baja a la tarjeta. Pasan r07 y r15.
7. **«Tus deudas»** (P5): abre la hoja aquí y dice «Al mes, en total». Pasan r08 y r09.
8. **Deudas terminadas** (P7 a): la parte de deudas es 0 sin deudas con saldo y sin pagos desde el último día de pago; la fila y el ✓ siguen esa parte; el recibo esconde «Pago a deudas» en 0. Pasa r10.
9. **Consejo debajo del ahorro** (P9). Pasa r13.
10. **Aguinaldo 0 en los 7 ejemplos** (P8). Pasa r12.
11. **Inglés de «Te llega al mes»** (P11, si lo aprueba).
12. **Cierre:** caché `homecoming-v7.N` en `sw.js`; la suite de CLAUDE.md entera, valor por valor, sin errores de consola; `revisor-entrega` y `revisor-iphone`; el enlace de prueba aparte; y la prueba con agentes (T1, T2 y las 8 personas) midiendo T3, T4, T7, «¿qué es Tu mes?» y los toques perdidos en el total.

**`rtest.py`** (reloj fijo; 320 y 390; día y noche; español e inglés; `SOLO=` para uno):

| Caso | Qué exige | Control que falla |
|---|---|---|
| r01 | La primera fila de la lista es «Te llega al mes» con `money(S.salary)`. Tocarla abre `#sSal` en Tu plata; guardar actualiza la fila, el número y el total | la punta: la fila no existe |
| r02 | «Tu mes» / «Your month» sale una vez, como palabra entera (no «Your monthly»), en las 4 pestañas, el recibo y las hojas de Tu plata. El recibo dice «Hasta que te paguen» y «Te quedan» | la punta: 0 veces |
| r03 | Primero, que el total exista. Después: no es botón, sin `tabindex` ni `role`, sin ✓ ni flecha visible, raya más gruesa que las de las filas, y tocarlo no abre nada ni cambia de pestaña | la punta: no existe |
| r04 | «Te llega» − filas = total = `freeCash()` en: base, no alcanza, sin salario, ahorro 0, sin deudas, terminadas (este período y antes), cuotas, una deuda de verdad, dólares, planilla ₡452,317.48 + mínimo ₡55,500.50, .40/.60 y un ,5 exacto | resta de hoy: 96,816 contra ₡96,817 |
| r05 | El mismo número en Hoy, Tu plata (arriba y total), el recibo (título y total) y el paso 3 de Armá tu plan, con céntimos | resta de hoy en el paso 3 |
| r06 | «semana» / «week» sale una vez en Tu plata (contar la palabra, no «per week») | la punta: 2 |
| r07 | Monto del ahorro: 2 renglones; el primero, solo el monto; el segundo, «al mes» / «a month». Con ₡500, ₡60,000, ₡1,234,567, $50 y «lo que puedas»; ninguna palabra partida a 320 | sin espacio duro: «₡60,000 al / mes» |
| r08 | «Tus deudas» abre «Pagos de este mes» con `tab==='savings'`, también con una sola deuda; cerrar y atrás te dejan en Tu plata; sin pagos del mes abre «Cuánto pago al mes» | la punta: salta a Hoy |
| r09 | Subtítulo «Al mes, en total» con el mismo monto que Deudas › Tu plan | la punta: «Tus pagos de este mes» |
| r10 | Terminadas este período: fila con ✓ y la resta. Terminadas antes: sin fila, Hoy = Tu plata = recibo = ingreso − el resto. No afirma ₡520,000 sin deudas | la punta: Hoy resta ₡520,000 sin deudas |
| r11 | Paso 1 ilumina la tarjeta «Lo que te queda»; paso 2, «Lo básico» | la lista con «Te llega al mes» y el selector de hoy ilumina «Te llega al mes» |
| r12 | Aguinaldo 0 en los 7 ejemplos; el 15 de noviembre, Hoy muestra «Tu aguinaldo» con el ejemplo | la punta: 1,450,000 |
| r13 | El consejo va después del ahorro; el ahorro empieza a menos de 1,100 px a 390 | la punta: 1,311 |
| r14 | Tu plata no tiene `[data-action=until]`; Hoy sí | la punta: lo tiene |
| r15 | La fila del ahorro baja a `#fundCard`: visible, sin hoja, en Tu plata | la punta: abre «Agregué» |

**Pruebas viejas que cambian a propósito:**
- `v734test.py`: `card_opens_receipt` y el clic de la línea 29 en `#moneyCard .door`, que con la maqueta espera 30 s y tumba la prueba (P2; medido); `fund_row_opens_add` y el clic de la línea 57, que pasa al botón «Agregué» de la tarjeta (P4); `debts_row_goes_to_today` y el clic de la línea 62 (P5). No basta con invertir valores: hay que cambiar los tres clics. `card_simple` y `card_one_font_line` deberían seguir dando `true` (la tarjeta tiene menos); confirmarlo cuando la prueba llegue ahí.
- `v751/r2-10.py`: compara «₡17,500 al mes» con espacio normal; tiene que aceptar el espacio duro.
- `v751/r2-08.py`, caso 1: supone el ejemplo con aguinaldo (P8).
- Con P1 (b), además `tourtest.py` «lo que te queda» (`#moneyHead`).
- Corrí `v734test`, `hoytest`, `tourtest`, `v725test` y `v751/r2-10` contra una copia de la punta con la maqueta adentro: resultados al final de la sección 9.

---

## 8. Preguntas para Wilmer

Las imágenes son las de `para-wilmer.md` (m01–m11).

1. **¿Dónde va «Tu mes»?** (m01)
   - (a) **Como rótulo de la lista**, en lugar de «Cuando te pagan, en este orden». El número sigue «Lo que te queda». Recomendada: así funcionó en D, el número no pierde su nombre, y la pestaña queda con 10 palabras menos que con (b) y 12 menos que con (c).
   - (b) Encima del número, con una sola tarjeta (v1). En la prueba se leyó como el nombre del número.
   - (c) En ningún lado. Cero textos nuevos, pero no cumple 6l R al pie de la letra.
2. **¿Quitamos «Ver de dónde sale ›» de Tu plata?** (m02) Recomendada: sí. La lista ya es la cuenta, y seis personas tocaron el enlace que repetía la cuenta: «¿Para qué, si es lo mismo?» (T2). Hoy lo conserva.
3. **¿«Te llega al mes» se toca y abre tu ingreso?** (m03) Recomendada: sí. Sin flecha sería la única fila muerta.
4. **Fila del ahorro: «₡60,000 / al mes», y al tocarla baja a tu ahorro.** (m04) (a) Las dos, recomendada. (b) Solo «al mes»; sigue abriendo «Agregué». (c) Como hoy. 6e9 B decía que la fila abre «Agregué»; (a) lo cambia.
5. **«Tus deudas» abre los pagos del mes sin sacarte a Hoy y dice «Al mes, en total».** (m05) Recomendada: sí.
6. **Céntimos: ¿restamos los montos ya redondeados?** (m06) Así la cuenta siempre cuadra. Cambia ₡1 en algunos casos, también en Hoy. Recomendada: sí.
7. **Terminaste todas tus deudas: ¿qué pasa con los ₡520,000?** (m07) Hoy la app los sigue restando.
   - (a) Desde el siguiente día de pago dejan de restarse: te quedan ₡561,292. Recomendada.
   - (b) La app te pregunta si van a tu ahorro. Texto nuevo, otra tanda. Mientras tanto, la fila se ve para que la cuenta cuadre.
8. **Aguinaldo de los 7 ejemplos en blanco.** (m08) 23 informes nombraron el monto puesto (P22: «si adivinan eso, ¿qué más adivinan?»). Ojo: con los ejemplos, del 1 de noviembre al 20 de diciembre Hoy te pide el aguinaldo. Recomendada: sí.
9. **Ya incluido; decí si no lo querés:**
   - El total «Lo que te queda ₡41,292» reemplaza la línea «Lo que te queda: unos ₡9,000 por semana.» (m09).
   - El consejo del día va debajo del ahorro; el ahorro sube 255 px (m10). Cinco personas tropezaron con el consejo ahí (P6, P10, P11, P19 y T2).
10. **«Toca pagar el 20» sin mes:** tanda propia, justo después de esta, con el total en «Pagos de este mes». ¿Va?
11. **Inglés:** «Take-home pay» → «Comes in each month» (m11). Baja prioridad.

---

## 9. Hallazgos de las críticas → qué hice

| Hallazgo | Qué hice |
|---|---|
| F-B1 «Ver de dónde sale» al final repite la cuenta | **Resuelto.** No se mueve: se propone quitarla de Tu plata (P2); si Wilmer dice que no, queda donde está hoy. Sale de los riesgos «por medir» |
| F-B2 La pregunta 2 no daba opciones; «TU MES» quita el nombre al número | **Resuelto.** P1 con tres opciones; recomendada la (b) de la crítica: «Tu mes» en la lista. El número conserva «Lo que te queda»; sin la frase nueva cuando no alcanza |
| F-I1 La fila del ahorro cae en «Agregué» | **Resuelto como pregunta (P4).** Recomendada: bajar a la tarjeta, como «Gastos del año». Medido |
| F-I2 Juntar las tarjetas sin pedirlo | **Resuelto.** Siguen dos tarjetas. Solo se juntan con P1 (b). Quité «T1: 0 fallas» como argumento |
| F-I3 El total sigue con forma de fila | **Resuelto en parte.** `div` con raya de 2 px `--line`, negrita, sin flecha ni toque. Se queda en la columna de montos a propósito, para leer la resta. Se miden los toques en la prueba con agentes |
| F-I4 / R-1 Céntimos: no cuadra por ₡1 | **Resuelto como pregunta (P6).** Una función de partes redondeadas para Hoy, el recibo, Tu plata y el paso 3. Medido con planilla + mínimo y .40/.60; r04 usa esos casos y falla con la resta de hoy |
| F-I5 / R-4 «Tus deudas ₡520,000» sin deudas | **Resuelto como pregunta (P7).** La fila sale solo si se resta. Recomendada (a): deja de restarse desde el siguiente día de pago. Con ✓ en el período en que terminaste. r10 no afirma ₡520,000 sin deudas |
| F-I6 / R-5(iv) (b) y (c) sin preguntar | **Resuelto.** P4 y P5 |
| F-M1 «Te llega al mes» bajo «en este orden» | **Resuelto** con P1 (a): ese rótulo sale |
| F-M2 / R-5(i) La línea de la semana se quita sin preguntar | **Resuelto.** Está en «Ya incluido» (P9) con su imagen |
| F-M3 El consejo entre la lista y el ahorro | **Resuelto.** Va debajo del ahorro, en «Ya incluido» (P9). Medido: 1,311 → 1,056 px |
| F-M4 «Al mes, en total» no dice qué incluye; la hoja sin total | **Aceptado en parte.** El total de la hoja va con la falla (a), que cambia esa hoja. Una línea que diga qué incluye pide texto: primero se mide T3 |
| F-M5 El aviso tapa la fila; tres renglones en inglés | **Resuelto.** Las maquetas van sin el aviso. Dos renglones medidos en 168 combinaciones, con el monto solo en el primero |
| F-M6 «32 de 36» exagera | **Corregido:** 23 informes nombran el monto (P8) |
| R-2 «₡60,000 / a / month» | **Resuelto, y corregí el arreglo.** Con solo `min-width:5em` sale «₡60,000 al / mes» (medido). Con espacio duro en `per_mo_amt` y la columna angosta, «₡60,000 / al mes». r07 cuenta renglones y mira qué va en cada uno |
| R-3 «TU MES ₡41,292» | **Resuelto** con P1 (a) |
| R-5(ii) La puerta lejos del número | **Resuelto.** No se mueve: se quita (P2) o queda como hoy |
| R-5(iii) La regla 9b | **Resuelto.** Ahora es «la fila sale si la cuenta la resta», y lo que se resta lo decide P7 |
| R-6 La red de pruebas no corre | **Aceptado y medido en la punta** (`4d690b8`, no `a02ff88`, que ya quedó atrás): `primerusotest` (línea 45), `v729test` (línea 205) y `v734test` (`need_both_paths`) fallan. Paso 0 del plan. Los clics de las líneas 57 y 62 de `v734test` se cambian |
| R-7 Las pruebas nuevas no atrapan los fallos | **Resuelto.** r03 exige que el total exista; r04 usa planilla + mínimo; r06 cuenta «week»; r07 cuenta renglones; r02 busca la palabra entera; r11 tiene control; faltaban sin salario, una deuda real y el 15 de noviembre: están. El agente que escribe `rtest.py` agrega casos propios |
| R-8 El aguinaldo en 0 cambia Hoy | **Resuelto.** Dicho en P8 y medido en r12 |
| R-9 Dos cuentas con los mismos números y otros nombres | **Resuelto en Tu plata** con P2. En Hoy el recibo sigue con sus nombres: 6l R lo deja así |
| R-10 «Take-home pay» | **Propuesto** (P11): «Comes in each month» / «What comes in each month» |
| R-11 No bajan las palabras | **Resuelto.** 264 → 251 (ES) y 267 → 252 (EN), medido igual que la crítica |
| R-12 Lo medido no era lo descrito | **Resuelto.** La maqueta tiene la raya y «una deuda» es una sola deuda (el ejemplo `small` tenía 4), en las 168 combinaciones |
| (nuevo) «emergencia» se parte a 320 con «lo que puedas» | Defecto de hoy, medido en la punta. Lo arregla la columna angosta de la fila del ahorro |

**Pruebas viejas contra la maqueta** (copia de la punta con `mock.js` adentro, sin el aguinaldo en 0; salidas en `trabajo-final/sim-*.out`):

| Prueba | Resultado | ¿Lo predice el diseño? |
|---|---|---|
| `hoytest` | Pasa; ningún valor en `false` | Sí: el primer `.body` de `#moneyCard` sigue siendo la semana |
| `v725test` | Pasa; ningún valor en `false` | Sí |
| `tourtest` (parte `tuplan`, la de Tu plata) | Igual que la punta: 8 de 8 casos «lo que te queda» bien; 1 px de diferencia en una medida del gesto | Sí: la tarjeta de arriba sigue siendo `#moneyCard`. No corrí las otras partes |
| `v734test` | Se cae en la línea 29: espera 30 s el clic en `#moneyCard .door` | Sí (P2). Se cambian los clics de las líneas 29, 57 y 62 |
| `v751/r2-10` | Falla: «₡17,500 al\xa0mes» contra «₡17,500 al mes» | Sí: el espacio duro. La prueba tiene que aceptarlo |

No corrí `primerusotest` ni `v729test` con la maqueta: ya se caen en la punta. Tampoco el resto de la suite.

---

## Cómo llegué aquí

- **Supuse** que «A» es la Tu plata de la app y no la piel del prototipo, como v1 y las dos críticas. Supuse que «una sola pantalla se llama Tu mes» se cumple con un solo lugar llamado así; la lista es lo más cercano a D, y no lo probó nadie.
- **Pesé más:** la regla 10 (la cuenta a la vista tiene que cuadrar siempre), la regla 1 (todo lo que se ve distinto es pregunta) y la de menos palabras. Por eso propongo quitar la puerta y no juntar tarjetas.
- **Lo comprobé** en una maqueta sobre la punta `4d690b8`, no en código: 168 combinaciones, toques, atrás, recorrido, una deuda y controles que fallan. Corrí `primerusotest`, `v729test` y `v734test` en la punta sin maqueta, y `hoytest`, `v725test`, `tourtest` (Tu plata), `v734test` y `v751/r2-10` con la maqueta adentro. **No comprobado en iPhone, en Safari ni con la suite entera.**
- **Dudas:** si «Tu mes» como rótulo se entiende; si alguien extraña el recibo en Tu plata; si el total con raya se toca igual; si `need_both_paths` es de la prueba o de la app; y la frontera mes/período del ✓ con P7.
- **Corregí a la crítica en un punto:** su arreglo de los renglones deja «al» con el número. Lo medí antes de decirlo.
- **Sesgos posibles:** soy el mismo tipo de modelo que hizo v1 y las críticas; pude inclinarme por sus propuestas. Quería menos palabras y pude subestimar lo que se pierde al quitar la puerta (el período y la frase honesta).
- **Skills:** revisé la lista. `artifact-design`, `docs` y `dataviz` no aplican: el pedido es un `.md` en una ruta fija, sin gráficos. No pasé esto por `revisor-entrega`: lo decide el orquestador.
- **No toqué nada dentro de `/home/user/Homecoming`.** Leí la rama con `git` y la copié con `git archive` a `trabajo-final/punta/`.
