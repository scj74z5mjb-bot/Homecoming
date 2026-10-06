# Plan A · arreglos 1–11 y stickers que se deslizan (base `proto/l-cambiar` @ 475c08b, v7.55)

Fuentes leídas: spec 6l completa (O, P, Q, F, A-F4), ESTADO §6 y §9, SINTESIS (c) y (e), LEEME, adversarios (nombres, una-cosa, cuotas, recorrido), maquetas/camino.md, imágenes A1–A11 y D5/D7, mensaje D1 §4.
Todo lo de «Hoy» se reprodujo **en v7.55** (no en la unión vieja) con scripts en `plan-lista/trabajo-A/` (copia de la app, puerto al azar): `p1.py`, `p1b.py` (1), `p29.py` (2, 9, 10), `p11.py` (11), `p7.py` (7), `p6.py` (6), `p8.py` (8), `p4.py` (medidas de la tira). Chromium 1194; nada probado en iPhone.

Reglas que valen para todos: spec 6l (nueva sección S) antes del código (regla 1); un commit por arreglo con su prueba, la prueba se ve fallar primero con v7.55 (regla 12); caché `homecoming-v7.56…` por versión (regla 3); primero al enlace de prueba; ninguno toca `simulate`/`rank`, así que `mathcheck.py` no cambia **salvo que en 8 Wilmer elija (b)**.

Interruptores: `SW_DEDO` **ya existe y es del 23** («error de dedo»). Para no chocar: 6 = `SW_APOYADO`, 7 = `SW_BRINCO` (14 es del otro grupo; sugerido `SW_SINSAL`). Mismo bloque de la línea ~481.

---

## 1 · «Tu cuota» en la deuda de la bienvenida

1. **Hoy está mal.** `onbFinish()` (l. ~1524) crea «Todas mis deudas» con `type:'loan'`; `payKey(k,d)` (l. 1454) elige `_loan` → «cuota». Reproducido (`p1.py`, `p1b.py`):
   - Tu plan: fila «Tu cuota ₡150,000» (`row_mins_loan`, l. 1596); EN «Your installment».
   - Tus deudas: «cuota ₡150,000 · 20% · toca pagar el 15» (`min_mo_loan`, l. 1604).
   - «Cuánto va a cada deuda»: «cuota · toca pagar el 15» (`pay_w_loan`, l. 1601).
   - Cambiar mi pago: «Tu cuota es ₡150,000 al mes…» (`sh_budget_sub_one_loan`, l. 2426).
   - Hoja de la deuda: «Cuota del mes» y «Póliza al mes ₡0» (`dv_min_loan`, `dv_ins`, l. 2027); el formulario dice «Cuota al mes» y muestra la póliza (l. 2404–2406); «Ya pagué» muestra Intereses + Póliza (`shPay`, l. 1997).
   - **Lo mismo con «Faltan de anotar»** (K-1) al lado de una deuda propia: «cuota ₡20,000 · 20%», «Cuota del mes», «Póliza ₡0». Es la misma deuda (`isOnbDebt`).
2. **Wilmer:** «1 «Tu cuota»» aprobado (6l O). Regla de fondo 6l A-F3: «Donde se habla de varias deudas juntas, la palabra es «pagos»».
3. **Cambio.** Una sola regla: para `isOnbDebt(d)` no hay «cuota» ni «mínimo».
   - Donde el código usa `one` (una sola deuda viva): si `one` es la de la bienvenida, se trata como «varias» → claves en plural que ya existen (`wz5_row_mins`, `plan_budget`, `plan_budget_short`, `sh_budget_sub`; `wz2_fact` no hace falta: Armá tu plan ya la saca).
   - Filas por deuda: «Tus deudas» → `per_mo_amt` · `due_day` («₡150,000 al mes · toca pagar el 15»; sin el «20%», que ya dice la hoja y la nota «Supuse un 20 %»). «Cuánto va a cada deuda» → solo `due_on` (sin palabra) o `pay_more` sin palabra (ver textos).
   - Hoja, formulario y «Ya pagué»: sin póliza para la de la bienvenida (no se muestra `dv_ins`, `dInsWrap`, `pIns`).
   - Bordes: una deuda (es el caso principal), «Faltan de anotar» + deudas propias, inglés, noche/320 (filas más cortas, no más largas). Un préstamo real sigue con «Tu cuota» (guardia). Respaldo: solo pantalla, no cambia datos.
   - Visto y fuera de este arreglo: el nombre «Todas mis deudas» queda en español si después cambiás a inglés (se guarda al crearla); su día 15 lo inventa la bienvenida.
4. **Textos.** Reusa: `wz5_row_mins` «Tus pagos»/«Your payments»; `plan_budget` «Pagás {budget} al mes: {extra} más que tus pagos. Eso de más va a una sola deuda a la vez.»; `plan_budget_short`; `sh_budget_sub` «Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar cada mes, además?»/«Your payments add up to…»; `per_mo_amt` «{amount} al mes»/«{amount} a month»; `due_on`/`due_day` «toca pagar el {day}»/«due on the {day}».
   **Nuevo, por aprobar** (la etiqueta del monto en la hoja y el formulario; «Tus pagos» engaña en «Faltan de anotar», donde tus pagos suman más): ES «Pago al mes» / EN «Payment a month» (`dv_min_all`, `f_min_all`). Sin texto nuevo, la salida es reusar `sh_budget_h` «Cuánto pago al mes»/«What I pay each month» (calza con «Todas mis deudas» sola, menos con «Faltan de anotar»). Para «Cuánto va a cada deuda» con lo de más: sin palabra, solo `due_on`, o clave nueva `pay_more_all` «{min} + {more}» (sin palabras).
5. **Matemática:** no.
6. **Prueba nueva** (`pruebas/tucuotatest.py`): bienvenida 2,500,000/150,000/600,000 → Deudas, Tu plan, hoja, «Cambiar», formulario y «Ya pagué», en ES y EN: ninguna línea de la deuda de la bienvenida dice cuota/installment/mínimo/minimum ni Póliza/Insurance; fila de Tu plan = «Tus pagos». Igual con «Faltan de anotar» + una tarjeta (camino de `p1b.py`). Guardia: un préstamo real dice «Tu cuota». Falla hoy en los tres primeros. Se rompen: ninguna conocida (`v725test` l. 408–410 prueba préstamo real; revisar al correr).
7. Sin interruptor. Depende de K-1 (ya construido). No toca D1.
8. **Medio** (8–9 lugares), riesgo bajo.

## 2 · Día 31 en un mes de 30

1. **Hoy:** «Cuánto va a cada deuda» usa `ordDay(dueThisMonth(d))` (l. 1601) y dice «el 30»; «Tus deudas» (l. 1604), «Tus cuotas» (l. 1605) y la hoja (`dv_due`, l. 2027, dos veces) usan `ordDay(d.due)` y dicen «el 31». Reproducido el 2 nov (`p29.py`): «toca pagar el 30» y «toca pagar el 31» en la misma pantalla; hoja «Día que toca pagar 31».
2. **Wilmer:** «si, solo usa el día que es» (en un mes de 30, todo dice 30). Resuelve también «vence el 30» de v7.51 (ESTADO 6.3).
3. **Cambio:** esas 4 llamadas pasan a `ordDay(dueThisMonth(d))`. El dato guardado sigue en 31 (diciembre vuelve a decir 31). **El formulario («Cambiar») y Ajustes muestran el dato (31)**: si mostraran 30 y la persona guardara, en diciembre diría 30. Lo digo porque es el único lugar donde va a ver 31 en noviembre. El .ics ya está bien (BYSETPOS=-1). Bordes: febrero (28; 2028: 29), inglés («30th»), cuotas.
4. **Textos:** ninguno nuevo.
5. **Matemática:** no.
6. **Prueba:** reloj 2026-11-02 y 2027-02-02, tarjeta y préstamo con día 31: ningún texto de Deudas ni de la hoja dice 31; la hoja dice 30 (28); EN «30th». Falla hoy. No se rompe ninguna conocida (cuotastest usa días 5/20/28).
7. Sin interruptor. Con 10, el formulario muestra 31 en la lista.
8. **Chico**, riesgo bajo.

## 3 · «Seguir con X» cuando tu plan empieza por otra

1. **Hoy:** paso 4 en `renderWiz()` (l. 2221–2253): `isSug=same||pick===sug`; si no, título `wz4_mine_h` «Tu plan empieza por {name}» y botón `wz4_keep` «Seguir con {name}», sin mirar si `pick` es lo guardado (`wiz.base.method`, `S.planDone`). Tocar la fila-puerta (`wiz-pick`, l. 2683) llega ahí. Imagen A3: plan guardado por «Préstamo del celular», tocar «Mejor empezar por Tarjeta» → «Tu plan empieza por Tarjeta / Seguir con Tarjeta». Con un plan nuevo pasa igual.
2. **Wilmer:** «3 «Seguir con»» aprobado (6l O). D5 = (b) «frase y dos botones» (sí a la recomendada).
3. **Cambio.** Regla: «Tu plan empieza por / Seguir…» **solo** si `!needsPlan() && pick===wiz.base.method`.
   - **Recomendado: se hace dentro de D5** (otro grupo). En D5 (b) «Mejor la otra» arma el plan con la otra y pasa al paso 5 (maquetas/camino.md), y el título neutro «Empezamos por {name}. ¿Dale?» sirve para cualquier elección; al revisar, «Tu plan empieza por {tuyo}. ¿Seguimos así?» solo con lo guardado. Así el estado falso desaparece sin texto propio. Ojo para D5: al volver con «Atrás» del paso 5 al 4, `wiz.pick` sigue en la otra; el título tiene que seguir la regla de arriba.
   - Si 3 va antes que D5: la regla de arriba + título neutro nuevo (abajo) + botón `wz4_go` «Dale, por esa».
   - Bordes: 6e7 A (revisar arranca con lo tuyo) no cambia; una deuda no tiene paso 4 (6g); `gen`/`prev` (filas «Después de…») siguen la misma regla; inglés.
4. **Textos:** con D5, los de D5. Antes de D5, **nuevo, por aprobar:** ES «Empezás por {name}» / EN «You start with {name}». Reusa `wz4_go` «Dale, por esa»/«OK, that one».
5. **Matemática:** no.
6. **Prueba:** `loadDemo('split')` → «Revisar mi plan» → paso 4 → tocar la fila-puerta: el título no dice «Tu plan empieza por» ni el botón «Seguir con» (o los de D5) mientras lo de arriba no sea lo guardado; plan nuevo igual; guardia 6e7 A: con `S.method='avalanche'` guardado, al revisar sí dice «Tu plan empieza por Tarjeta». Escrita sobre la regla, no sobre el texto exacto, para que sirva con o sin D5. Falla hoy. Se rompen las que esperen «Seguir con» tras la fila-puerta (buscar `wz4_keep`/«Seguir con» en wiztest/cambiartest al construir).
7. Sin interruptor. **Depende de D5.**
8. **Chico**, riesgo bajo–medio (6e7 A).

## 4 · Frase del primer sticker, y la tira que se desliza

### 4a · La frase
1. **Hoy:** `stkCardHTML()` (l. 2392) muestra `stk_empty` «Tu primer sticker llega con tu primer pago.» cuando `k.got===0`. Con 0 ganados, `plan` (`!needsPlan()`) y `ess` se ganan sin pagar (`ACH`, l. 2294–2296), y son justo los dos que muestra (A4). **La frase es falsa siempre que sale**: si el plan estuviera armado ya habría un sticker ganado.
2. **Wilmer:** «4 primer sticker» aprobado.
3. **Cambio (recomendado, menos palabras):** quitar la frase y la clave `stk_empty` (ES/EN). La tarjeta con 0 ganados queda con los dos que siguen y «Tu álbum ›». Corrige el spec 6l A-F4 («y la frase «Tu primer sticker llega con tu primer pago»»). Otra opción, con texto nuevo: «Tu primer sticker: {name}.» — no la recomiendo.
4. **Textos:** se quita `stk_empty` (ES «Tu primer sticker llega con tu primer pago.» / EN «Your first sticker arrives with your first payment.»). Nada nuevo.
6. **Prueba:** recién salida de la bienvenida → Progreso: no hay `.stk-empty` ni la frase. Falla hoy. **Se rompe `achtest.py` l. 91** (espera la frase con 0 ganados): se ajusta en el mismo commit.
8. **Chico**, riesgo bajo.

### 4b · Stickers que se deslizan de lado en la tira de Progreso
1. **Hoy:** `.stk-tira` es una grilla fija de 3 (CSS l. 432; `stkPick()` l. 2366): último ganado + los dos que siguen. No hay más que deslizar (`p4.py`: 3 cajitas de 70/83/93 px a 320/360/390).
2. **Wilmer:** «que se puedan deslizar de forma lateral los stickers» (6l O) → «se deslizan de lado en la tira de Progreso, «que se deslice correcto»» (6l P).
3. **Cambio (propuesta; lo que se ve lo aprueba Wilmer en el enlace de prueba):**
   - **Contenido:** los 26 en una fila: ganados en el orden en que se ganaron (`achEarnedOrder`) → los que siguen en el orden de `achNext` completo (sin cortar a 2) → las sorpresas sin ganar al final, como cajita «Sorpresa» (como el álbum). Recomendado; otra opción: sin las sorpresas sin ganar.
   - **Al abrir, se ve lo mismo que hoy:** el carril arranca con el último ganado a la izquierda y los dos que siguen (con 0 ganados, el principio; con todo ganado, los tres últimos). El sticker que cae (6h) cae en esa vista.
   - **Cómo se desliza:** `overflow-x:auto` + `scroll-snap-type:x mandatory` (cada cajita encaja), inercia nativa, sin barra (`scrollbar-width:none`), `overscroll-behavior-x:contain` (no arrastra la página ni dispara atrás). Las cajitas **conservan su tamaño de hoy**; el carril se extiende hasta el borde interior de la tarjeta (margen −22 px y `scroll-padding` 22 px), así la cuarta asoma ~10 px a la derecha como señal de que hay más, sin texto ni flechas. Tocar sin arrastrar sigue abriendo el sticker. Con «reducir movimiento», el salto inicial es instantáneo. Durante el recorrido, el candado de 6l G ya bloquea el gesto (bien).
   - Bordes: 320/360/390 sin scroll horizontal de la página; noche; inglés (los nombres largos ya se parten); teclado (Tab lleva la cajita a la vista sola); lector de pantalla (botones como hoy).
4. **Textos:** ninguno.
5. **Matemática:** no.
6. **Prueba nueva** (`stkslidetest.py` o parte de achtest): a 320/360/390, día y noche: el carril tiene las 26 `[data-id]` y `scrollWidth>clientWidth`; la primera cajita entera a la vista es el último ganado (o el primero que sigue con 0); un arrastre táctil de −150 px (CDP `Input.dispatchTouchEvent`) mueve `scrollLeft`, deja `scrollX=0` y `scrollY` igual, y al soltar encaja en múltiplo de (cajita + 12 px) ±1; `documentElement.scrollWidth===innerWidth`; tocar una cajita después de deslizar abre su hoja. Falla hoy (3 cajitas, sin desborde).
   **Se rompen:** `achtest.py` l. 89–91 (`ids==last+next`: pasa a medir las tres visibles) y l. 14–16 (MID marca cajitas fuera de la vista); `botonestest.py` l. 10 marca «fuera de pantalla» los botones del carril → regla nueva: dentro de `.stk-tira` cuenta el borde del carril, no el de la pantalla; probablemente `stktest.py` l. 65 (mira solo las `.on`, revisar).
7. Sin interruptor. Va después de 4a.
8. **Medio**, riesgo medio: el arrastre lateral dentro de una página vertical no está comprobado en iPhone.

## 5 · «Nada más que hacer hasta que te paguen el 24» con pagos antes

1. **Hoy:** `vToday()` (l. 1546) con todo el mes pagado usa `focus_done_b` «{total} en total. Nada más que hacer hasta que te paguen el {payday}.» sin mirar las fechas del mes que viene. Imagen A5: 26 oct, día de pago 24; en noviembre tocan el 5, el 15 y el 20.
2. **Wilmer:** «5 «Nada más que hacer»» aprobado.
3. **Cambio (recomendado, sin texto nuevo):** con todo pagado, si alguna deuda viva tiene su próximo día (mes que viene, `min(due, días del mes)`) **antes** de `paydays().next`, la tarjeta queda solo con «Todo lo de este mes está pagado» y la puerta de la lista; si no, la frase completa sigue (es cierta). Bordes: una deuda (puerta del calendario), cuotas que terminan este mes (en cero no cuentan), día 31, sin salario (no cambia: el día de pago existe igual).
   Otra opción (texto nuevo, por aprobar): «{total} en total. El próximo toca el {day}.» — más útil (Hoy A pide «primero el pago»), más palabras.
4. **Textos:** reusa `focus_done_t` «Todo lo de este mes está pagado»/«Everything for this month is paid». Nuevo solo en la otra opción.
5. **Matemática:** no.
6. **Prueba:** reloj 2026-10-26, `sample()` (te pagan el 24), pagar las tres con «Ya pagué»: Hoy no dice «Nada más que hacer». Control: reloj 21 oct, día de pago 30, todo pagado → la frase sí sale. Falla hoy el primero. Se rompen las que esperen la frase completa en ese estado (buscar «Nada más que hacer» al construir; hoytest probable).
7. Sin interruptor. **Con D1 (e)** «todo pagado» sale más seguido (lo pagado a «Todas mis deudas» cuenta como el mes): conviene hacer 5 antes o junto con D1.
8. **Chico**, riesgo bajo.

## 6 · Dedo apoyado al abrir el consejo (interruptor `SW_APOYADO`)

1. **Hoy:** `tourQuieta(f)` (l. 1945) espera 120 ms sin desplazamiento o 1,5 s como mucho, y abre aunque haya un dedo en la pantalla. El candado (`tourLock`, l. 1904) se agrega a mitad del gesto y ese gesto sigue bajando la página. Reproducido en v7.55 (`p6.py`, toques CDP): Progreso 320×568, dedo 1,6 s + empujón → página en 861, tarjeta en −503…−236, «Siguiente» fuera; Deudas 390×664 → la página bajó 467 px con el consejo abierto.
2. **Wilmer:** «intentemos pero dejémoslo fácil de quitar» (6l P); recomendada: la página no se mueve mientras sale el consejo.
3. **Cambio:**
   - Contar dedos en `window` (`touchstart/touchend/touchcancel`, pasivos): `tourQuieta` no abre mientras haya un dedo; el tope de 1,5 s cuenta desde que se levanta; después, los 120 ms sin moverse de siempre. Cubre `tipsMaybe`, `tourBack` y el consejo de cada pestaña.
   - Red de seguridad: al soltar, con un paso abierto y sin que el programa esté moviendo la página (`!tourScB`), si lo iluminado quedó fuera de la vista, `tourGo('step')` lo trae deslizándose.
   - Con `SW_APOYADO=false`, todo como hoy.
   - Así el candado nunca entra a mitad de un gesto, y la duda del adversario (si Safari deja seguir un gesto empezado) deja de importar. Bordes: 320/390/430, noche, reducir movimiento (sin deslizar), dos dedos (zoom) sigue libre.
4. **Textos:** ninguno.
5. **Matemática:** no.
6. **Prueba:** parte nueva `apoyado` en `tourtest.py` (`SOLO=apoyado`), con el guión de `proto/final/adv/recorrido/w/p8b.py`: (a) dedo apoyado 1,6 s + empujón de 560 px, y (b) arrastre lento de 3 s, en Deudas 390×664 y Progreso 320×568. Espera: `tourI<0` mientras hay dedo; al soltar abre; tarjeta y «Siguiente» dentro de la pantalla; `scrollY` sin cambio desde que abre hasta 1 s después. Falla hoy (ver 1). Con el interruptor en false vuelve a fallar (así se prueba el interruptor). Se rompe: la parte `sigue` de tourtest si mide el tiempo de apertura con dedo (revisar).
7. **Interruptor `SW_APOYADO`.** Junto a 7 (los dos tocan `tourQuieta`/`tourBack`): commits separados, 6 primero.
8. **Medio**, riesgo medio: **no comprobado en iPhone**; en Chromium sí se puede medir.

## 7 · Brinco de la página al cerrar la hoja (interruptor `SW_BRINCO`)

1. **Hoy:** `tourBack()` (l. 1955) → `startTour(q.tb,q.i)` (l. 1770), que hace `render()` y `window.scrollTo({top:0,behavior:'instant'})`. Reproducido en v7.55 (`p7.py`): paso 3 de Hoy → «Ver de dónde sale» → cerrar: la página salta 859→0 (390×664) y 901→0 (320×568) en un cuadro.
2. **Wilmer:** «intentemos pero dejémoslo fácil de quitar»; recomendada: al cerrar la hoja te quedás donde estabas.
3. **Cambio:** `startTour(tb,from,seguir)`: solo cuando viene de `tourBack` (tercer argumento, no `from!=null`, porque «¿Cómo funciona esta pantalla?» también pasa `from=0`, l. 2668) y la pestaña es la misma: no `render()` ni `scrollTo(0)`; `tourGo('step')` decide desde el `scrollY` de ahora (desliza si hace falta). Con `SW_BRINCO=false`, como hoy. Bordes: «Ya pagué» desde el paso 2 (render(true) del pago llega antes, a los 260 ms; `tourBack` espera 400 ms), Tu plata consejo 1, reducir movimiento (salto instantáneo pero sin pasar por 0).
4. **Textos:** ninguno.
5. **Matemática:** no.
6. **Prueba:** parte `brinco` en `tourtest.py`: Hoy paso 3 → «Ver de dónde sale» → cerrar; Hoy paso 2 → «Ya pagué» → anotar; Tu plata consejo 1 → la tarjeta → cerrar; a 320×568, 390×664, 430×751: ningún cuadro con más de 60 px de salto en `scrollY` (requestAnimationFrame). Falla hoy (859→0). Con el interruptor en false vuelve a fallar.
7. **Interruptor `SW_BRINCO`.** Después de 6.
8. **Chico**, riesgo bajo–medio.

## 8 · Cuotas: «faltan N», el calendario y «Terminás en» no cuadran

1. **Hoy:** la fila (`cuo_row`, l. 1605), la hoja (`dv_left`, l. 2027), el .ics (`COUNT`, l. 2279) y el «Termina en» de los formularios (`cuoCalc`→`cuoEnd`, l. 2118) cuentan `cuoLeft(d)=ceil(saldo/cuota)`. El motor, por 6l D1 («si solo quedan compras a cuotas, lo de más sí va a la más chica»), les mete lo de más cuando ya no queda deuda con intereses, y «Terminás todo» (`planEndLabel`) sale del motor. Reproducido (`p8.py`, caso A8): Celular «faltan 9», .ics COUNT=9, motor en cero en el mes 4; «Terminás todo en 4 meses». En el ejemplo «Compras a cuotas» cuadran (la tarjeta termina de última).
2. **Wilmer:** «necesito que matcheen» («faltan N», el calendario y «Terminás en» cuentan igual).
3. **No se puede cerrar sin una decisión**, porque arreglarlo de un lado rompe otra cuenta:
   - **(a) Recomendada, sin cambiar la matemática:** «faltan N», el .ics (COUNT) y el «Termina en» del formulario de Deudas salen del motor (`R.payoff[d.id]` si `R.ok`; si no, `cuoLeft`), igual que «Terminás todo». En el paso 1 de Armá tu plan sigue la cuenta de la tienda (todavía no hay pago al mes). «Sus datos» y el campo «¿Cuántas cuotas faltan?» siguen con el número de la tienda (es el dato que «Cambiar» edita). Costo, dicho claro: en el caso A8 la fila diría «₡40,000 al mes · faltan 4» al lado de «₡360,000» (4 × 40,000 ≠ 360,000) y la hoja «Cuotas que faltan 9»; quien «corrija» 9 → 4 baja el saldo a ₡160,000.
   - **(b) Cambia la matemática:** el motor nunca le pone lo de más a una compra a cuotas (deshace la segunda mitad de 6l D1). Todo cuenta las cuotas de la tienda y cuadra solo. Cambian `simulate`/`rank` y `mathcheck.py` en el mismo commit (regla 10), y falta decidir qué pasa con lo de más cuando solo quedan compras a cuotas (el pago baja solo, o va al ahorro). Grande.
   - Mi recomendación es (a) por tamaño y porque respeta lo que Wilmer ya decidió; (b) es la que de verdad «cuadra con la mate» en todas las cuentas. Que elija Wilmer.
   - Bordes (a): cuota de este mes ya anotada (el motor ya corre el mes, igual que `debtEndLabel`), última cuota a medias (6l F), plan que no termina (`!R.ok` → `cuoLeft`), una sola compra, dólares, respaldo (solo pantalla).
4. **Textos:** ninguno nuevo en (a) ni en (b).
5. **Matemática:** (a) no; (b) sí, `simulate`/`rank` + `mathcheck.py`.
6. **Prueba:** al azar (≥200 planes con tarjeta + 1–6 compras a cuotas y lo de más 0–200k; y solo compras a cuotas): para cada compra, N de la fila = COUNT del .ics (+1 si su día ya pasó sin anotar) = meses del motor, y el mes de la última ≤ «Terminás todo». Falla hoy (caso A8). Se rompen en (a): asserts de `cuotastest.py` con lo de más y solo compras (l. 237–241, 278–297: revisar uno por uno al construir; los del ejemplo «cuotas» no cambian).
7. Sin interruptor. **Depende de D7** (otro grupo: «la próxima termina en…» de 5c tiene que usar la misma función).
8. (a) **medio**, (b) **grande**; riesgo medio.

## 9 · Pago de más guardado como «Intereses»

1. **Hoy:** `payConfirm()` (l. 2002, la cuenta en l. 2005): `interest: i + pr − min(pr, saldo)`. Reproducido (`p29.py`): Zapatos debe ₡15,000, «Ya pagué» ₡30,000 → se guarda `interest:15000`; el aviso no dice nada; la hoja dice «Una compra a cuotas no cobra intereses».
2. **Wilmer:** «9 pago de más como «Intereses»» aprobado.
3. **Cambio:** si la deuda no cobra intereses (`type==='cuotas'` o `!(apr>0)`) y lo que baja pasa del saldo (+0,005), la vista previa (`upd`, l. 2000) muestra el aviso de «Me cayó plata extra» y «Anotar el pago» no guarda (como hoy con `pay_bad`). Tarjetas y préstamos con tasa siguen como en v7.25 (lo que pasa del saldo son los intereses del mes que la persona no separó). Bordes: dólares (`money()`), 320 (el aviso es largo, se parte), inglés, «Deshacer» sin cambio, pagos ya guardados así no se tocan, respaldo: un teléfono viejo todavía puede mandar uno así.
4. **Textos:** reusa `extra_over` «{name} debe {balance}. Anotá {balance} aquí y los otros {rest} en otra deuda.» / «{name} owes {balance}. Log {balance} here and the other {rest} on another debt.» Nada nuevo.
5. **Matemática:** no (`payConfirm` no es el motor).
6. **Prueba:** Zapatos ₡15,000, escribir ₡30,000 → se ve el aviso, no se guarda nada (pagos y saldo iguales); ₡15,000 → se guarda con `interest:0`. Guardia: tarjeta con saldo ₡100,000, pagar ₡103,000 con intereses en 0 → se guarda con ₡3,000 de intereses (como hoy). Falla hoy. Se rompen: ninguna conocida (revisar `campostest` «pagos imposibles» y `cards` con el préstamo al 0 %).
7. Sin interruptor.
8. **Chico**, riesgo bajo.

## 10 · El día que viene en «1» → lista 1–31 (rueda nativa del iPhone)

1. **Hoy:** `shDebt()` (l. 2399) arranca una deuda nueva con `due:1` y el campo es `<input inputmode="numeric">` (l. 2404); al tocar y escribir 20 queda «120», y `debtSave` lo corta en silencio a 31 (l. 2409). Reproducido (`p29.py`: valor inicial «1», después «120»). Armá tu plan (`wDue`, l. 2213) arranca vacío y Ajustes (`sPay`, 16a) también es campo de texto.
2. **Wilmer:** «¿qué tal si al tocarlo usamos el scroller nativo?» y 10.1 «para donde se usan fechas, usamos el scroller nativo» (6l O). Las fechas ya usan `type="date"`.
3. **Cambio:** un `<select>` 1–31 con una función (`dayField(id,label,val)`) para los tres campos de día del mes: día de la deuda en Deudas (`dDue`), en el paso 1 (`wDue`) y día de pago de Ajustes (`sPay`; **recomendado incluirlo**, es el mismo tipo de dato; por confirmar con Wilmer). Deuda nueva: primera opción vacía, sin día inventado; guardar sin elegir muestra el error que ya existe (hoy Deudas lo pone en 1 sin decir nada). Deuda guardada: su día marcado. Escuchar `change` además de `input` (vista previa de cuotas). `edited()` ya sabe leer un `select` (l. 1992); `num()` lee su valor. Ya hay `select` con el mismo estilo (`yMon`, `xDebt`). Bordes: 320 en fila de dos (mismo alto de 48 en Chromium), noche, inglés, respaldo (el dato sigue siendo un número 1–31).
4. **Textos:** reusa `wz_err_due` «El día que toca pagar va del 1 al 31.» / «The day the payment is due goes from 1 to 31.» y las etiquetas de hoy. Opcional, por aprobar: quitar «(1–31)» de `f_due` (con la lista sobra).
5. **Matemática:** no.
6. **Prueba:** Deudas «+ Agregar deuda»: `#dDue` es SELECT con 1–31 y sin día elegido; elegir 20 → se guarda 20; sin elegir → error y no se guarda; paso 1 y Ajustes igual; 320 de noche: la fila de dos queda pareja. Falla hoy. **Se rompen muchas** (usan `fill` en el campo y Playwright no llena un `select`): cambiar `fill('#wDue'|'#dDue'|'#sPay', X)` por `select_option(...)` en cambiartest, campostest (l. 283 «15,5»), cuotastest, iniciotest, journey, ntest, qtest (l. 390–391 `ok_dia45`/`ok_dia0` quedan sin sentido: se reemplazan por «la lista solo tiene 1–31»), wiztest, `v751/en-06-t6` (pide `inputmode=numeric`: pasa a pedir SELECT), en-10-t1, r7-01, v750-1, v750-4, v750-7, v750-9; `syncfix` asigna `.value` (funciona). ~17 archivos, cambio mecánico, en el mismo commit.
7. Sin interruptor. Con 2: el formulario muestra el dato (31).
8. **Medio**, riesgo medio: la rueda y el alto del `select` en iPhone no están comprobados.

## 11 · «La que cobra más intereses» con tasas iguales

1. **Hoy:** con dos «No la sé» (36.48 % las dos), `rank` desempata por saldo y los dos órdenes coinciden (`plain`, `same`); `wizWhy()` (l. 2181–2186) dice `wz4_why_first` + `wz4_why_either`: «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.» Deudas dice `cmp_equal` «…la más pequeña también es la más cara. Elegí cualquiera.» (l. 1588). Reproducido (`p11.py`). Lo vieron P5, P6, P9, P12, P14.
2. **Wilmer:** sí, «Da casi igual por cuál empezar» (frase que ya existe), sin texto nuevo (6l O y P).
3. **Cambio:** «empate arriba» = otra deuda viva (no compra a cuotas) con la misma tasa máxima (±0,005). En el paso 4, rama `same` con empate → `wz4_why_equal` (o `_cuo`). En Deudas, órdenes iguales con empate → `cmp_same`. Sin empate, nada cambia (guardia). Con tasas iguales el interés total casi no depende del orden, así que «Da casi igual» es cierto. Sin salario: igual (`tiny` usa ₡1,000).
   **Resto que no cubre:** empate arriba con otra deuda más barata (3+ deudas, ramas `nx`/`gen`): sigue «…y también la que cobra más intereses. Después de A, …» (reproducido). Para eso hace falta una frase: **por aprobar** ES «Es la más pequeña.» / EN «It is the smallest.» (o dejarlo así hasta la prueba con personas).
4. **Textos:** reusa `wz4_why_equal` «Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}.» / «It hardly matters which one you start with. It is the smallest: you see it at zero in {m}.» y `cmp_same` «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.» / «With your debts, both orders cost about the same in interest.» Ojo: el texto real es «empecés», no «empezar».
5. **Matemática:** no (`rank` solo se lee).
6. **Prueba:** dos deudas con «No la sé» → paso 4 sin «cobra más intereses»/«charges the most» y con «Da casi igual»; Deudas sin «la más cara»/«most expensive»; guardia: la más pequeña con tasa estrictamente mayor sigue diciendo `wz4_why_first`. Falla hoy. Se rompen: las que esperen `cmp_equal` con tasas iguales (buscar al construir).
7. Sin interruptor. Toca el mismo paso 4 que 3/D5: construir 11 antes de D5 o dentro (las frases del porqué siguen en D5).
8. **Chico**, riesgo bajo.

---

## Orden sugerido y decisiones pendientes

Orden (cada uno: spec 6l S → prueba que falla → arreglo → suite): 2 → 5 → 11 → 9 → 1 → 4a → 7 → 6 → 10 → 4b → 3 (con D5) → 8 (cuando Wilmer elija).
Versiones sugeridas: v7.56 = 2, 5, 11, 9, 1, 4a (texto y lógica); v7.57 = 7, 6 (recorrido, con interruptores); v7.58 = 10, 4b (controles nuevos); 3 y 8 con D5/D7.

**Decisiones de Wilmer que este grupo necesita:**
- **8:** (a) cuentas del motor sin tocar la matemática (recomendada) o (b) lo de más nunca va a compras a cuotas (cambia 6l D1 y `mathcheck`).
- **Textos por aprobar:** 1 «Pago al mes»/«Payment a month» (o reusar «Cuánto pago al mes»); 3 «Empezás por {name}»/«You start with {name}» solo si 3 va antes que D5; 11 «Es la más pequeña.»/«It is the smallest.» para el empate parcial (opcional); 10 quitar «(1–31)» (opcional).
- **4b:** las 26 o sin las sorpresas sin ganar; la cuarta que asoma como señal (lo ve en el enlace de prueba).
- **10:** si el día de pago de Ajustes también va en lista (recomendado).
- **2:** confirmar que en «Cambiar» se vea 31 (el dato) aunque el mes tenga 30.

## Cómo llegué aquí
- **Supuse** que «aprobado» en 6l O cubre el arreglo sin cambiar textos; donde el arreglo pide una frase que no existe, la marqué «por aprobar» en vez de inventarla. Supuse que la lista 1–31 aplica a los tres campos de día porque 6l O 10 habla de «el día de pago» y la imagen A10 muestra el de la deuda.
- **Pesé más** lo que miente con plata o fechas (1, 2, 5, 8, 9, 11) y lo que deja sin salida (6). Reproduje cada uno en v7.55 antes de planearlo, porque el código cambió desde la unión donde los vieron los adversarios.
- **Dudas:** 8 no tiene arreglo limpio sin decidir qué significa «faltan»; 4b y 10 dependen de cómo se sienten en el iPhone (no comprobado); en 6 la medida es solo de Chromium.
- **Sesgos:** soy el mismo modelo que construyó el prototipo; tiendo a preferir arreglos que reusan textos (por la regla de Wilmer de menos palabras), y eso puede esconder que un texto reusado no calza del todo (por ejemplo `extra_over` en «Ya pagué»).
- **Skills:** ninguno aplica a un plan en .md para el orquestador (no es página, documento, gráfico ni revisión de un diff).
