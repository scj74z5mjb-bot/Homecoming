# U1 · «Tu plata» del prototipo, de arriba a abajo (y lo que Hoy repite)

**Qué se describe.** La copia del prototipo `proto/l-cambiar @ 241cbc7` (caché `homecoming-v7.54`) en `presupuesto-a/actual/app/index.html`. Ojo: la rama ya avanzó (hoy está en `cf39c65`); esto describe la copia.
**Cómo.** Leí el código y abrí la app en Chromium a 390×844, de día, sin service worker. Entré con «Explorar con datos de ejemplo» de la bienvenida (solo para pasar a la app), después **Ajustes › Más › Datos de ejemplo › «Tarjeta, préstamo y carro»** (escenario `base`). Reloj real: sábado 3 de octubre de 2026. Para saber qué clave sale en cada pantalla, envolví `t()` y anoté cada clave que se pidió al dibujar. Consola: sin errores (solo el aviso de Playwright por el service worker bloqueado).
**Números de línea.** Son de la copia sin la línea del arte (`const WEBP=`, línea 484); la numeración no cambia. El diccionario `I18N` va de la línea 493 a la 1293 (`es` 494–893, `en` 894–1293).

## 0. Los datos del ejemplo base (`sample()`, línea 1303)

| Dato | Valor |
|---|---|
| Lo que te llega al mes (`S.salary`) | ₡1,450,000 |
| Lo básico (`S.essentials`) | ₡800,000 |
| Pago a deudas (`S.budget`) | ₡520,000 (pagos ₡435,500 + ₡84,500 de más) |
| Ahorro al mes (`S.fund.monthly`) | ₡60,000 |
| Ahorro guardado (`S.fund.balance`) | ₡1,800,000; 4 movimientos (24 jul +60,000; 24 ago +60,000; 2 set −35,000; 24 set +60,000) |
| Gastos del año | Riteve ₡14,500 (marzo), Marchamo ₡210,000 (dic.), Regalos de diciembre ₡120,000 (dic.) |
| Aguinaldo | ₡1,450,000 (igual al salario), sin año (`aguiYear` vacío) |
| Día de pago | 24 → período del 24 de septiembre al 24 de octubre (30 días) |
| Pagos de octubre | ninguno anotado (Tarjeta BAC ₡140,000, Préstamo Popular ₡165,000, Carro ₡215,000) |

## 1. Funciones y dónde están

| Qué | Función | Línea |
|---|---|---|
| Ícono y nombre de la pestaña (bolsa con «¢») | `renderNav`, `curSym` | 1538–1540 |
| Lo que te queda | `freeCash()` = salario − básico − pago a deudas − ahorro al mes − `yearlyMonthly()` | 1496 |
| Gastos del año al mes | `yearlyMonthly()` = suma de `round(monto/12)`; uno «Una sola vez» ya pagado no suma | 1497 |
| Gasto del año ya pagado en este ciclo | `yrNextYear`, `yrMonthsLeft`, `yrDone` | 1499–1501 |
| Período del mes | `paydays()` → último día de pago, el siguiente y los días entre los dos | 1622 |
| Por semana | `weekAmount()` = piso(7 × piso(libre ÷ días) ÷ 1,000) × 1,000 con colones; 0 si no alcanza | 1659 |
| Tarjetas de arriba (lo que te queda, orden, consejo) | `moneyTop()` | 1660–1675 |
| La pestaña entera | `vSavings()` | 1676–1690 |
| Recibo «Hasta que te paguen» | `shUntil()` | 1625–1630 |
| Entradas y salidas del ahorro | `shFundLog()` | 1652–1656 |
| Marcas 1, 2, 3 meses / movimientos | `fundMarks()`, `fundLog()` | 1612–1613 |
| Meses en texto («2.2 meses») | `monthsText()` (trunca a un decimal) | 1408 |
| Consejo del día | `tipOfDay()` y `TIP_T` (56 frases: c = consejo, s = ¿sabías que?, v = para vos; una por día desde el 1 de enero de 2026) | 1567–1568 |
| Meta del mes (para el aguinaldo) | `targetDebt()` | 1483 |
| Pagos del mes (para el ✓ de deudas) | `monthPayments()` | 1487 |
| Recorrido de la pestaña | `TIPS.savings`, `startTour`, `tipsMaybe`, `tipKey` (la clave guardada es `money`) | 1763, 1772, 1942, 1948 |
| Hojas | `shEss` 2471 · `shFund` 2456 · `shYearlyView` 2458 · `shYearly` 2464 · `shBudget` 2422 · `shSetField`/`setSave` 2484/2490 · `shMonth` 1564 | |
| Clics | un solo `switch`: `ess` 2642, `ess-save` 2643, `tab` 2645, `tour` 2665, `more-cue` 2669, `until` 2670, `month` 2671, `set-save` 2699, `budget` 2726, `budget-save` 2727, `fund` 2729, `fund-log` 2730, `fund-undo` 2731, `fund-save` 2732, `yearly` 2734, `yearly-view` 2735, `yearly-paid/unpaid` 2736, `yearly-save` 2737, `yearly-remove` 2738 | 2633–2739 |
| Monto del aguinaldo (al salir del campo) | `change` en `#agui` | 2740 |
| Pasos de Hoy que llevan a Tu plata | `stepsList()`, `stepsHTML()` | 2081–2092 |
| Armá tu plan, paso 3 (misma cuenta de «lo que queda») | `wizFundPreview()` | 2165 |

## 2. Tu plata, de arriba a abajo

Página completa: 2,829 px de alto a 390 (unas 3,4 pantallas), **225 palabras**. Captura: `u1/01-tu-plata-completa.png` (sin la barra de pestañas encima) y `u1/01b-tu-plata-primera-pantalla.png` (lo que se ve al entrar).

### 2.1 Encabezado

| Elemento | Texto exacto | Clave | Al tocarlo |
|---|---|---|---|
| Título | Tu plata | `tab_savings` | — |
| Bajada | Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia. | `sav_lead` | — |
| Puerta | ¿Cómo funciona esta pantalla? › | `ct_help` | `startTour('savings')`: dos tarjetas (ver 3.8) |
| Píldora flotante | Más abajo | `more_below` | Baja 60 % de la pantalla; sale solo arriba si la página sigue |

### 2.2 Tarjeta «Lo que te queda» (`#moneyCard`, arte: billetera)

| Elemento | Texto exacto (ejemplo) | Clave | De dónde sale | Al tocarlo |
|---|---|---|---|---|
| Rótulo | LO QUE TE QUEDA | `mn_left_eb` (si no alcanza: «NO ALCANZA POR», `mn_short`) | signo de `freeCash()` | — |
| Número grande | ₡41,292 | — | `abs(freeCash())` = 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 | — |
| Línea | Por semana: unos ₡9,000, para lo que no está en lo básico. | `mn_week` | `weekAmount()`: piso(41,292 ÷ 30) = 1,376 por día; 7 × 1,376 = 9,632 → ₡9,000. No sale si no alcanza | — |
| Puerta | Ver de dónde sale › | `mn_see` | — | Abre el recibo `shUntil()` (3.1) |

Sin lo básico (captura `u1/30-estado-sin-lo-basico.png`): rótulo «LO QUE TE QUEDA», texto «Anotá lo básico para ver cuánto te queda.» (`until_need_ess`) y un **botón** (no puerta) «Anotar lo básico» (`until_add_ess`) que abre `shEss`. No alcanza (`u1/31-estado-no-alcanza.png`, básico ₡950,000): «NO ALCANZA POR ₡108,708», sin línea de semana, con la puerta.

### 2.3 Tarjeta «Cuando te pagan, en este orden» (`#payOrder`, sin arte)

| Elemento | Texto exacto (ejemplo) | Clave | De dónde sale | Al tocarlo |
|---|---|---|---|---|
| Rótulo | CUANDO TE PAGAN, EN ESTE ORDEN | `mn_order_eb` | — | — |
| Bajada | Un orden sencillo para que la plata alcance. | `mn_order_sub` | — | — |
| Fila 1 | **Lo básico** · Casa, comida, pasajes y recibos · ₡800,000 › | `mn_o_ess`, `mn_o_ess_s` | `S.essentials`. Sin básico: «Anotar lo básico» (`until_add_ess`) y «—» | Hoja de lo básico `shEss` (3.2). Nunca lleva ✓ |
| Fila 2 | **Tus deudas** · Tus pagos de este mes · ₡520,000 › | `mn_o_debts`, `mn_o_debts_s`; hecho: «Pagadas este mes ✓» (`mn_o_debts_done`) y fila verde | Monto = `S.budget`. ✓ = todos los pagos de `monthPayments()` anotados y su suma ≥ pago a deudas | **Salta a Hoy** y abre «Pagos de este mes» (`shMonth`, 3.7) si hay más de un pago. No sale sin deudas con saldo |
| Fila 3 | **Apartá tu ahorro de emergencia** · Apartado ✓ · ₡60,000 › (verde) | `mn_o_fund`, `mn_o_fund_done`; sin hacer: «En otra cuenta o en un bolsillo de tu banco» (`mn_o_fund_s`) | Monto = `S.fund.monthly`, o «lo que puedas» (`mn_o_fund_any`) si es 0. ✓ = lo agregado desde el último día de pago ≥ ahorro al mes (aquí: +60,000 el 24 set.) | Hoja «Agregué a mi ahorro» `shFund('add')` (3.3), la misma del botón «Agregué» |
| Fila 4 | **Gastos del año** · Una parte cada mes · ₡28,708 › | `mn_o_year`, `mn_o_year_s` | `yearlyMonthly()` = 1,208 + 17,500 + 10,000. No sale si es 0 | Baja a la tarjeta «Gastos del año» de esta misma pestaña |
| Texto | Lo que te queda: unos **₡9,000** por semana. | `mn_o_rest` | `weekAmount()` (el mismo de 2.2). Texto plano, no fila. No sale sin básico o si no alcanza | — |
| Nota | El ✓ aparece solo cuando anotás el pago o lo que apartaste. | `mn_o_hint` | — | — |

Ahorro en cero y sin aporte (`u1/32-estado-ahorro-cero.png`): la fila 3 dice «lo que puedas» con la bajada «En otra cuenta o en un bolsillo de tu banco».

### 2.4 Tarjeta del consejo (`#moneyTip`, sin arte, sin acción)

| Elemento | Texto exacto (hoy) | Clave | De dónde sale |
|---|---|---|---|
| Rótulo | ¿SABÍAS QUE…? | `tip_eb_s` (consejo: «Un consejo», `mn_tip_eb`; para vos: «Esto es para vos», `tip_eb_v`) | tipo de la frase en `TIP_T` |
| Frase | Con firma digital, podés ver tu reporte del CIC en la página de la SUGEF, sin ir al banco. | `tip52` (rota `tip01`–`tip56`) | `tipOfDay()`: cambia cada día |

### 2.5 Tarjeta «Ahorro de emergencia» (`#fundCard`, arte: chanchito)

| Elemento | Texto exacto (ejemplo) | Clave | De dónde sale | Al tocarlo |
|---|---|---|---|---|
| Rótulo | AHORRO DE EMERGENCIA | `eb_fund` | — | — |
| Número grande | ₡1,800,000 | — | `S.fund.balance` | — |
| Línea | 2.2 meses de lo básico | `sav_months` + `n_months` | `monthsText(1,800,000 ÷ 800,000 = 2.25)` → trunca a 2.2. En cero: «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.» (`sav_hero_zero`) | — |
| Barra | (verde al 75 %) | — | min(100, ahorro ÷ (3 × básico)) | — |
| Marcas | 1 mes · 2 meses · 3 meses | `one_month`, `n_months` | verdes las alcanzadas | — |
| Fila | Siguiente paso: tres meses ₡2,400,000 | `goal_3` (también `goal_w` «Primer paso: una semana», `goal_1`, `goal_2`, `goal_done` «Tres meses: listo») | escalones: básico × 12 ÷ 52 (₡184,616), 1, 2 y 3 meses; sale el primero que falta | — |
| Texto | Te faltan **₡600,000** para el siguiente paso. Guardando **₡60,000** al mes, llegás en agosto 2027. | `sav_goal` + `date_my_plain`; sin aporte: `sav_goal_nomo` («…Cuando te paguen, apartá lo que puedas.»); con 3 meses: `sav_goal_done` («Ya tenés 3 meses cubiertos. La siguiente meta son 6.») | falta = techo(2,400,000 − 1,800,000); meses = techo(600,000 ÷ 60,000) = 10, desde el 1 de octubre | — |
| Botón | Agregué | `sav_add` | — | `shFund('add')` (3.3) |
| Botón | Usé | `sav_use` | — | `shFund('use')` (3.3). Sale aunque el ahorro esté en 0 |
| Botón ancho | Entradas y salidas | `fl_open` | sale si hay movimientos o ahorro | `shFundLog()` (3.4) |

Sin lo básico: no hay línea de meses ni barra; dice «Anotá lo básico para saber cuántos meses te cubre tu ahorro de emergencia.» (`sav_need_ess`) y el botón «Anotar lo básico».

### 2.6 Tarjeta «Gastos del año» (`#yearlyCard`, arte: recibo)

| Elemento | Texto exacto (ejemplo) | Clave | De dónde sale | Al tocarlo |
|---|---|---|---|---|
| Rótulo | GASTOS DEL AÑO | `eb_yearly` | — | — |
| Título | Los que llegan una vez al año | `yearly_h` | — | — |
| Texto | Apartá **₡28,708** al mes y ninguno te agarra desprevenido. | `yearly_sub`; sin gastos: `yearly_empty` («Marchamo, Riteve, entrada a clases, regalos de diciembre. Anotalos y te decimos cuánto guardar al mes.») | `yearlyMonthly()` | — |
| Filas (por mes) | Riteve · marzo · ₡14,500 · ₡1,208 al mes › / Marchamo · diciembre · ₡210,000 · ₡17,500 al mes › / Regalos de diciembre · diciembre · ₡120,000 · ₡10,000 al mes › | nombre (del usuario, `esc`), mes, `per_mo_amt`; pagado: «Pagado ✓» (`yv_row_paid`); una sola vez ya pagado: «Una sola vez» (`yv_once`) y fila apagada | `round(monto ÷ 12)` | Hoja del gasto `shYearlyView` (3.5) |
| Botón | + Agregar un gasto del año | `add_yearly` | — | `shYearly('')` (3.6) |

### 2.7 Tarjeta «Tu aguinaldo» (sin id, arte: avioncito)

| Elemento | Texto exacto (ejemplo) | Clave | De dónde sale | Al tocarlo |
|---|---|---|---|---|
| Rótulo | TU AGUINALDO | `agui_h` | — | — |
| Título | Tu aguinaldo | `agui_t` (mismo texto que el rótulo) | — | — |
| Texto | Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés. | `agui_sub` | — | — |
| Campo | Monto del aguinaldo · «1450000» | `agui_amount` | `fmtIn(S.aguinaldo)`: **sin separador de miles** | Al salir del campo guarda el monto y el año, y redibuja |
| Texto | Con **₡1,450,000**, te sugiero: **₡600,000** a tu ahorro, **₡595,000** a Tarjeta BAC, y **₡255,000** para vos. Diciembre también es para vivir. | `agui_plan` | ahorro = min(lo que falta para 3 meses, 50 % del aguinaldo); deuda = min(saldo de la meta del mes, 70 % de lo que sobra); vos = el resto. Solo si hay monto | — |

La tarjeta sale todo el año. Con básico en 0 la regla da ₡0 al ahorro (la meta de 3 meses es 0): «₡0 a tu ahorro, ₡620,000 a Tarjeta BAC, y ₡830,000 para vos» (`u1/30-estado-sin-lo-basico.png`).

## 3. Lo que se abre desde Tu plata

### 3.1 Recibo «Hasta que te paguen» (`shUntil`, 1625) — `u1/11-recibo-ver-de-donde-sale.png`
Es **la misma hoja** que abre Hoy (3.9). 90 palabras.

| Elemento | Texto exacto | Clave | Al tocarlo |
|---|---|---|---|
| Rótulo | HASTA QUE TE PAGUEN | `eb_until` | — |
| Título | Te quedan ₡41,292 | `r_h_left` (no alcanza: «No alcanza por {amount}», `r_h_short`) | — |
| Bajada | Así sale, con lo que anotaste. Es para todo el mes: del 24 de septiembre al 24 de octubre. | `r_lead` + `date_dm` | — |
| Fila | Te llega al mes · [Cambiar] · ₡1,450,000 | `brk_income`, `r_change` | Hoja chica «Lo que te llega al mes» (3.1a) |
| Fila | Lo básico (tu cálculo) · [Cambiar] · −₡800,000 | `r_ess` | Hoja «Lo básico» (3.2) |
| Fila | Pago a deudas · [Cambiar] · −₡520,000 | `brk_debts` | Hoja «Cuánto pago al mes» (3.1b) |
| Fila (si hay aporte) | Ahorro · [Cambiar] · −₡60,000 | `brk_fund` | Hoja chica «Ahorro al mes» (3.1c) |
| Fila (si hay gastos) | Gastos del año (una parte cada mes) · [Cambiar] · −₡28,708 | `r_yearly` | Cierra la hoja, va a Tu plata y baja a «Gastos del año» (`u1/11e-…png`) |
| Total | Te quedan hasta el 24 · ₡41,292 | `r_left` (no alcanza: «No alcanza por», `brk_short`) | — |
| Texto | Si lo repartís parejo, son unos ₡1,376 por día. | `r_day` (no alcanza: `r_short_b`) | — |
| Texto | Este número sale de lo que anotaste, no de tu banco. Si lo básico te sale más caro, te va a quedar menos de ₡41,292. Tocá «Cambiar» en «Lo básico» para corregirlo. | `r_honest` (no alcanza: `r_honest_short`) | — |

Sin lo básico, «Ver de dónde sale» abre directo la hoja de lo básico. Cada hoja hija, al guardar o cerrar, vuelve al recibo (pila de hojas).

- **3.1a «Lo que te llega al mes»** (`shSetField('sal')`) — `u1/11a-…png`: título y campo «Lo que te llega al mes» (`f_salary`) con 1450000; ayuda «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.» (`sal_hint`); «Guardar» (`save`).
- **3.1b «Cuánto pago al mes»** (`shBudget`) — `u1/11c-…png`: «Tus pagos suman ₡435,500 al mes. ¿Cuánto más podés pagar cada mes, además?» (`sh_budget_sub`); campo «Lo de más, al mes» (`f_budget`) con 84500; «En total: **₡520,000** al mes.» (`sh_budget_total`, se actualiza al escribir); «Guardar». Guarda pago = pagos + lo de más.
- **3.1c «Ahorro al mes»** (`shSetField('fund')`) — `u1/11d-…png`: título y campo «Ahorro al mes» (`f_fundm`) con 60000; «Guardar».

### 3.2 «Lo básico» (`shEss`, 2471) — `u1/11b-…png` y `u1/12a-…png` (iguales)
Se abre desde la fila 1, desde «Cambiar» del recibo y desde «Anotar lo básico». Título «Lo básico» (`st_ess_t`); «Casa, comida, pasajes y recibos. Con eso sabemos cuánto te queda.» (`st_ess_b`); «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido. Si la casa o algún préstamo ya están en Deudas, no los sumés aquí.» (`ess_help`); «¿Y lo de vez en cuando? Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.» (`ess_help2`); campo «Lo básico al mes» (`f_ess`) con 800000, con el foco puesto; «Guardar». Un solo total; no hay partes.

### 3.3 «Agregué a mi ahorro» / «Usé mi ahorro» (`shFund`, 2456) — `u1/13a`, `13b`, `13c`, `12c`
- Agregué: título «Agregué a mi ahorro» (`sh_fund_add`), campo vacío «Monto» (`f_amount`), «Guardar». Aviso al guardar: «Ahorro actualizado: {fund}.» (`fund_toast_add`); si cruzó una semana de lo básico: «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.» (`fund_week_toast`).
- Usé: título «Usé mi ahorro» (`sh_fund_use`) y «Para eso está. No es un retroceso.» (`sh_fund_use_sub`). Con más de lo ahorrado: «No podés usar más de lo que tenés ahorrado (₡1,800,000).» (`sav_use_over`, en rojo). Aviso: «Anotado. Te quedan {fund}.» (`fund_toast_use`).
- Cada movimiento queda en el historial con la fecha de hoy y los stickers que trajo (para Deshacer).

### 3.4 «Entradas y salidas» (`shFundLog`, 1652) — `u1/13d`, `13e`
Título «Entradas y salidas» (`fl_h`); «Lo que agregaste y lo que usaste de tu ahorro de emergencia.» (`fl_sub`). Filas de la más nueva a la más vieja: «Agregué · 24 de septiembre de 2026 · +₡60,000» (verde), «Usé · 2 de septiembre de 2026 · −₡35,000», «Agregué · 24 de agosto de 2026 · +₡60,000», «Agregué · 24 de julio de 2026 · +₡60,000» (`sav_add`/`sav_use` + `date_long`). Después «Lo que ya tenías · Antes de empezar a anotar · ₡1,655,000» (`fl_start`, `fl_start_sub`; = ahorro − suma de movimientos). «Tenés hoy · ₡1,800,000» (`fl_now`). Botón «Deshacer el último» (`fl_undo`) → pregunta «¿Deshacer +₡60,000? El ahorro vuelve a como estaba.» (`fl_undo_confirm`) con «Cancelar» / «Deshacer» (`cancel`, `undo`). Sin movimientos: «Todavía no anotaste entradas ni salidas.» (`fl_empty`).

### 3.5 Hoja de un gasto del año (`shYearlyView`, 2458) — `u1/14a` (Riteve), `14b` (Marchamo), `14c` (Regalos)
Rótulo «GASTO DEL AÑO» (`yv_eb`); título = nombre; estado «Se paga en marzo: faltan 5 meses.» (`yv_due`; también `yv_due_now` «Se paga este mes.», `yv_paid_year`, `yv_paid_once`). Caja «Sus datos» (`dv_data`) con «Cambiar» (`r_change`) → 3.6; filas «Monto ₡14,500», «Mes marzo», «¿Cada cuánto? Cada año», «Apartá al mes ₡1,208» (`yv_amount`, `yv_month`, `yv_repeat`, `yv_yearly`/`yv_once`, `yv_monthly`). Texto «Si empezás hoy de cero, necesitás ₡2,417 al mes hasta marzo.» (`yv_start` = techo(monto ÷ (meses que faltan + 1)); sale solo si es más que lo de al mes). Botón «Ya lo pagué» (`yv_paid_btn`) → guarda la fecha, aviso «Listo: Regalos de diciembre pagado ✓.» (`yv_paid_toast`) y el estado pasa a «Pagado ✓ el 3 de octubre de 2026. Desde enero se empieza a apartar para el próximo.» con botón «Todavía no lo pagué» (`yv_unpaid_btn`) — `u1/14f`. (Lo revertí después de la captura.) Un gasto «Cada año» ya pagado **sigue sumando** en `yearlyMonthly()`; solo deja de sumar uno «Una sola vez» pagado.

### 3.6 «Gasto del año» (agregar o cambiar, `shYearly`, 2464) — `u1/14e` (cambiar), `14g` (agregar)
Título «Gasto del año» (`sh_yearly_h`); «Nombre» (`f_name`, tope 40); en una fila «Monto» (`f_amount`) y «Mes en que se paga» (`f_month`, lista de meses; arranca en diciembre); «¿Cada cuánto?» con «Cada año» / «Una sola vez» (`yv_yearly`, `yv_once`); «Guardar». Al cambiar uno existente: «Quitar de mi plan» (`remove`, en rojo, sin pregunta).

### 3.7 «Pagos de este mes» (`shMonth`, 1564) — `u1/12b-orden-tus-deudas.png`
Sale al tocar «Tus deudas»: **la app cambia a Hoy** y abre la hoja encima. Título «Pagos de este mes» (`this_month`); filas «Tarjeta BAC › · toca pagar el 5 · ₡140,000 · [Ya pagué]», «Préstamo Popular › · toca pagar el 15 · ₡165,000», «Carro › · toca pagar el 20 · ₡215,000» (`due_on`, `paid_btn`; el nombre abre la hoja de la deuda); botón «Recordármelos en el calendario» (`rem_btn`) y la ayuda `rem_hint`. **No muestra el total** (₡520,000): quien quiere confirmar la fila tiene que sumar.

### 3.8 «¿Cómo funciona esta pantalla?» (recorrido de 2 tarjetas) — `u1/10a`, `10b`
1. Ilumina la tarjeta «Lo que te queda». «1 de 2» (`tour_count`), «Lo que te queda» (`ct_mn1_t`), «Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana. Tu ahorro de emergencia sigue aquí, más abajo.» (`ct_mn1_b`; sin básico: `ct_mn1n_b`). «Saltar» / «Siguiente» (`tour_skip`, `tour_next`).
2. Ilumina la fila «Lo básico». «Cuando te pagan» (`ct_mn2_t`), «Seguí este orden. El ✓ sale solo cuando anotás el pago o lo que apartaste.» (`ct_mn2_b`). «Saltar» / «Listo» (`tour_done`).

Las mismas dos tarjetas salen solas la primera vez que alguien entra a Tu plata, si ya terminó el recorrido de Hoy (`tipsMaybe`). Con datos de ejemplo cargados desde Ajustes **no salen solas** (`loadDemo` deja `S.tips` vacío); eso lo vi en la corrida, no es de diseño.

## 4. Lo que Hoy repite de Tu plata

Captura: `u1/20-hoy-completa.png`; tarjeta: `u1/21-hoy-tarjeta-hasta-que-te-paguen.png`; recibo desde Hoy: `u1/22-hoy-recibo.png`.

| En Hoy (`vToday`, 1542) | Texto exacto | Clave | Qué repite |
|---|---|---|---|
| Tarjeta `#untilCard` (arte: la misma billetera) | HASTA QUE TE PAGUEN | `eb_until` | El rótulo del recibo |
| | Te quedan ₡41,292 hasta el 24 | `until_left` | El número grande de «Lo que te queda» (`freeCash()`) y el total del recibo |
| | Ver de dónde sale › | `until_open` | Abre **el mismo recibo** `shUntil` (3.1). Mismo texto en español que `mn_see`, otra clave; en inglés difieren («See how it adds up» / «See where it comes from») |
| Estado no alcanza (`u1/33-…png`) | No alcanza por ₡108,708 | `r_h_short` | Igual que el título del recibo |
| Estado sin básico (`u1/34-…png`) | Anotá lo básico para ver cuánto te queda. · Anotar lo básico › | `until_need_ess`, `until_add_ess` | Igual que Tu plata, pero aquí es **puerta** y en Tu plata es **botón** |
| Recibo desde Hoy | (igual a 3.1) | | Su fila «Gastos del año» lleva de Hoy a Tu plata |
| Consejo después de «Ya pagué» (`#tipCard`, solo mientras sigás en Hoy) | la misma frase del día | `tipOfDay()`; rótulo de consejo «Un consejo, ya que hay espacio» (`tip_eb`) | La tarjeta del consejo de Tu plata (allá el rótulo es «Un consejo», `mn_tip_eb`) |
| Tarjeta «Todo lo de este mes está pagado» | «{total} en total. Nada más que hacer hasta que te paguen el {payday}.» | `focus_done_b` | El día de pago del recibo |
| Pasos de Hoy (sale uno, el primero que falte) | «Lo básico» → `shEss`; «Empezá tu ahorro de emergencia» → «Agregué a mi ahorro»; «Gastos del año» → agregar gasto; «Tu aguinaldo» (1 nov.–20 dic.) → baja a la tarjeta del aguinaldo en Tu plata | `st_ess_t`, `st_fund_t`, `st_year_t`, `st_agui_t` | Las mismas hojas que abre Tu plata. Con el ejemplo base no sale ninguno |
| «Ver los 3 pagos del mes ›» en la tarjeta del próximo pago | | `focus_list` | Abre `shMonth`, el destino de la fila «Tus deudas» |

La clave `hero_free` («Después de eso, de lo básico y de tu ahorro, te quedan…») está en el diccionario pero **ningún código la usa**.

## 5. Lo que se repite o choca (para el diseño A+3D)

**El mismo número con cinco nombres.** ₡41,292 se llama «Lo que te queda» (tarjeta de Tu plata), «Hasta que te paguen» / «Te quedan ₡41,292 hasta el 24» (Hoy), «Te quedan ₡41,292» (título del recibo) y «Te quedan hasta el 24» (total del recibo). Su versión semanal sale dos veces en Tu plata: «Por semana: unos ₡9,000…» (`mn_week`) y «Lo que te queda: unos ₡9,000 por semana.» (`mn_o_rest`).

**Otros números que salen en dos o tres lugares de la misma pestaña:**
- ₡800,000: fila «Lo básico» y recibo.
- ₡520,000: fila «Tus deudas», recibo y (sin total) «Pagos de este mes».
- ₡60,000: fila «Apartá tu ahorro…», recibo («Ahorro») y texto del ahorro («Guardando ₡60,000 al mes»).
- ₡28,708: fila «Gastos del año», texto de la tarjeta de gastos y recibo.
- «Agregué a mi ahorro»: se abre desde la fila 3 y desde el botón «Agregué».
- «Tu aguinaldo»: rótulo y título iguales.

**Nombres del ahorro:** «Apartá tu ahorro de emergencia» (fila), «Ahorro de emergencia» (tarjeta), «Ahorro» (recibo), «Ahorro al mes» (hoja chica y Ajustes). «Imprevistos» ya no se usa como nombre; queda solo en frases que explican para qué es (`st_fund_b`, `wz3_b`, `tip07`).

**Saltos de pestaña:** «Tus deudas» saca de Tu plata a Hoy; «Gastos del año» del recibo saca de Hoy a Tu plata.

**Controles distintos para lo mismo:** «Anotar lo básico» es botón en Tu plata y puerta en Hoy. Los «Cambiar» del recibo son píldoras; las demás entradas son puertas.

## 6. Lo que la ronda 2 encontró «de la app» y cómo está hoy en la copia

| Hallazgo de `SINTESIS-R2.md` | En esta copia |
|---|---|
| «Apartá para imprevistos» y «Ahorro de emergencia» (dos nombres) | Cambió: la fila dice «Apartá tu ahorro de emergencia». Quedan «Ahorro» (recibo) y «Ahorro al mes» |
| ₡60,000 leído como lo ahorrado | Sigue igual: «Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000» |
| «Tu pago del mes, según el plan» | Cambió a «Tus pagos de este mes» |
| «Vence el 20» sin mes | Cambió a «Toca pagar el {día}.» |
| «2.1 meses» que no cuadra al dividir | La regla sigue (trunca a un decimal). Con básico ₡800,000 da 2.2 (2.25) |
| «Por semana» = 7 × piso(libre ÷ días), a miles | Sigue igual |
| «Tus deudas» salta a Hoy sin aviso | Sigue saltando; ahora abre «Pagos de este mes» encima, sin total |
| Aguinaldo prellenado igual al salario | Sigue en el ejemplo base (₡1,450,000) y la tarjeta sale en octubre con reparto |
| «Te llega al mes» no se puede corregir | Ya se puede desde el recibo (Cambiar → hoja chica). La lista «Cuando te pagan» no tiene esa fila |
| Fila «Lo que te queda» con cuadrito (diseño A) | En la app ya es texto plano (`mn_o_rest`, sin cuadrito ni toque) |
| «Tu mes» | No existe en la app |

## 7. Capturas (`presupuesto-a/u1/`, 780 px de ancho = 390 a 2×)

01 página completa · 01b primera pantalla · 03–08 cada tarjeta · 10a–10b «¿Cómo funciona?» · 11 recibo · 11a–11e los cinco «Cambiar» del recibo · 12a–12d las cuatro filas de «Cuando te pagan» · 13a–13e Agregué, Usé, Usé con error, Entradas y salidas, Deshacer · 14a–14c hojas de los tres gastos · 14e Cambiar gasto · 14f Ya lo pagué · 14g agregar gasto · 20 Hoy completo · 21 tarjeta «Hasta que te paguen» · 21b «¿Te cayó plata extra?» · 22 recibo desde Hoy · 30–32 Tu plata sin básico, sin alcanzar y con ahorro en cero · 33–34 tarjeta de Hoy sin alcanzar y sin básico.

Los estados 30–34 los armé cambiando los datos en memoria (sin guardar) y los devolví al ejemplo base.

## Supuestos y límites

- Todo se vio en Chromium de escritorio con tamaño de iPhone. **No comprobado en iPhone ni en Safari.** Tampoco de noche ni en inglés.
- El reloj es el real (3 oct. 2026). Con otra fecha cambian el período, «faltan N meses», la frase del día y el mes de «llegás en».
- Las líneas de código son aproximadas a ±1 (líneas muy largas con varias funciones).
- Lo que dice «de dónde sale» lo leí en el código y lo crucé con las capturas: los números de la pantalla coinciden con la cuenta a mano (41,292; 9,000; 1,376; 2.2; 600,000; agosto 2027; 2,417; 70,000; 1,655,000; 600,000 / 595,000 / 255,000).
- Scripts y datos crudos (claves por pantalla, textos): `presupuesto-a/trabajo-u1/` (`capturas.py`, `capturas.json`, `claves.txt`, `i18n.json`).
