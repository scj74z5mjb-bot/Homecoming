# Reparación r2 del prototipo A contra D (app2.js + build2.py → prueba2.html)

> Este archivo tiene tres rondas: primero la **ronda 4 (r2d, cuatro rechazos de texto)**, después la **ronda 3 (r2c, textos)** y al final la **ronda 2 (r2b, números y filas)**, tal como se entregaron.

# Ronda 4 (r2d) · 2026-09-30, 23:30

El verificador rechazó r2c por cuatro diferencias con la app (`mismatches`; `dead_rows` vacío). Se corrigieron las cuatro con la clave de `I18N.es` y la regla de `app/index.html` (v7.50) que corresponde a cada una. No se tocó el diseño de A ni de D, ni el repo. Copias previas: `app2.js.antes-r2d`, `build2.py.antes-r2d`, `verif2.py.antes-r2d`.

## Antes / después, por punto del rechazo

| # | Antes (r2c) | Después (r2d) |
|---|---|---|
| 1 Escalón del ahorro (tarjeta en A; hoja del ahorro en A y D) | `t(fi.nxtKey) + ': ' + money(...)` → «Siguiente paso: tres meses: ₡2,400,000», con «: » de más. | Como el `runway` de la app (índice ~1410): `<div class="runway"><span>goal_3</span><strong>monto</strong></div>`, dos piezas sin dos puntos: «Siguiente paso: tres meses» a la izquierda y «₡2,400,000» a la derecha. CSS `.runway` en build2.py (flex, `strong` 650), con la regla para dentro de la hoja. |
| 2 D, «Adónde va, en este orden» | Sin `mn_o_rest` ni `mn_o_hint`. | Debajo de las cuatro filas, como `moneyTop()` y como la leyenda de A: `mn_o_rest` «Lo que te queda: unos **₡9,000** por semana.» (solo si lo básico y la semana son > 0) y `mn_o_hint` «El ✓ aparece solo cuando anotás el pago o lo que apartaste.». Con comida 270,000 la semana pasa a ₡4,000. Además, «Te llega al mes» en la lista de D va sin el subtítulo «Salario, el 24» (el recibo de la app no lo tiene). |
| 3 Hoja «Tu mes» (A y D) | Subtítulos inventados: «Salario, el 24», «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más», «Marchamo, Riteve, regalos de diciembre»; ceja «Sale, en este orden». | «Te llega al mes» sin subtítulo (como `brk_income` en el recibo). «Tus deudas» con `mn_o_debts_s` «Tu pago del mes, según el plan» (o `mn_o_debts_done` «Pagadas este mes ✓» cuando toca). «Apartá para imprevistos» con `mn_o_fund_done` «Apartado ✓» (o `mn_o_fund_s` si no se ha apartado). «Gastos del año» con `mn_o_year_s» «Una parte cada mes». La ceja «Sale, en este orden» se quitó; los dos bloques (lo que llega, lo que sale) quedan como diseño de la hoja. |
| 4 Hojas cortas desde la lista (A y D) | «Tus deudas» abría una hoja propia («₡520,000 al mes · Sale de tu plan… tocá «Cambiar mi pago»»). «Lo básico» decía «Tocá una parte para cambiarla.». | **«Tus deudas» hace lo que hace la app** (`data-tab="today" data-scroll="payList"`): cierra las hojas, va a Hoy y deja «Pagos de este mes» a la vista (la tarjeta lleva `id="payList"`). Queda en el log como «a Hoy, Pagos de este mes (Tus deudas)». La hoja `shDeudasD` se borró. **«Lo básico»** usa los textos de `shEss`: título `st_ess_t` «Tus gastos básicos», cuerpo `st_ess_b` «Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda.», ayuda `ess_help` («Por ejemplo: comida de la casa…»), las cuatro partes (diseño del prototipo: la app tiene un solo número) y una fila de texto plano `f_ess` «Gastos básicos al mes» con el total. `ess_help2` no se puso (habla de los regalos de diciembre en los gastos del año y la hoja ya es larga a 390 px; si el verificador la pide, es una línea). |

Claves nuevas en `T` (copiadas de `I18N.es`): `st_ess_t`, `st_ess_b`, `f_ess`, `ess_help`.

## Lo que cambió de la prueba (verif2.py)
- La vuelta por todas las filas tocables trata `deudasD` aparte: no espera hoja, espera pestaña Hoy con `#payList` a la vista, y vuelve a la pestaña.
- La hoja «Tu mes» se comprueba sin los cuatro textos inventados y con «Te llega al mes\n₡1,450,000», «Tus deudas\nTu pago del mes, según el plan», «Apartá para imprevistos\nApartado ✓», «Gastos del año\nUna parte cada mes» (ya no se busca «mínimos ₡435,500 + ₡84,500 más» en la hoja; sigue en «Tu plan» de Deudas, que es donde la app lo dice).
- Nuevo: en A y en D, `mn_o_rest` y `mn_o_hint` en Tu plata / Tu mes, y que no haya «Salario, el» ni «Siguiente paso: tres meses: »; hoja «Lo básico» con `st_ess_t`, `st_ess_b`, `ess_help` y «Gastos básicos al mes\n₡800,000»; hoja del ahorro con «Siguiente paso: tres meses\n₡2,400,000».

## Verificación (390×844, A y D, sin errores ni avisos de consola; salida en r2-verif.json)
- Números iguales que en r2b/r2c antes y después de comida 270,000 (41,292 → 21,292; 9,000 → 4,000; 800,000 → 820,000; 2,400,000 → 2,460,000; 600,000 → 660,000; aguinaldo 600,000/595,000/255,000 → 660,000/553,000/237,000; pagos del mes y deuda total sin cambio).
- Filas tocables por pestaña: A hoy 3, deudas 6, plata 7, progreso 5; D igual salvo plata 5. Todas abren una hoja y cierran, salvo «Tus deudas», que va a Hoy como la app; ninguna con NaN, undefined ni clave faltante; 0 `button.row[data-no]`.
- pasos2.py, T2 por coordenadas: **A** `click 242 806` · `scroll 300` · `click 78 535` · `click 214 411` · `type 270000` · `click 294 797` (la fila Comida subió de 464 a 411 porque «Te llega al mes» ya no lleva subtítulo ni hay ceja). Log: pestaña plata → abrir mes desde tarjeta → editar comida → guardar comida=270000; la hoja muestra «Te quedan ₡21,292», Lo básico ₡820,000, Comida ₡270,000 (r2d-T2-A.png). **D** `click 242 806` · `click 195 513` · `click 195 418` · `type 270000` · `click 294 797` (la fila subió porque la hoja «Lo básico» ahora tiene los textos de shEss); log igual (r2d-T2-D.png). «Tus deudas» en D: `click 242 806` · `click 195 590` → log «a Hoy, Pagos de este mes (Tus deudas)» (r2d-D-deudasD.png).
- Lo que pidió Wilmer (scroll y zoom propios) sigue igual: 130 % → 160 % con dos toques en +, se conserva al recargar, vuelve a 130 % con dos en −; barra de scroll fina (`scrollbar-width: thin`) en la pantalla y en las hojas. Con una hoja abierta el velo tapa la barra de estado (como en la app), así que − y + se tocan con las hojas cerradas.
- Capturas: r2d-T2-A.png, r2d-T2-D.png, r2d-A-plata.png, r2d-A-fondo.png (escalón sin «: »), r2d-A-hojames.png, r2d-D-mes.png (lista con las dos líneas), r2d-D-basico.png, r2d-par.png.

## Lo que no se tocó a propósito
- «mínimos ₡435,500 + ₡84,500 más» sigue en «Tu plan» de Deudas (`plan_budget`), palabra por palabra: es hallazgo sobre la app.
- `r_honest` sigue diciendo «Tocá «Cambiar» en «Lo básico»» y en la hoja no hay botón «Cambiar» (se toca la parte): texto de la app tal cual.
- Los 6 botones de acción con «Eso no está en esta prueba» (Ya pagué, Me cayó plata extra, Cambiar mi pago, ¿Y si…?, Agregué, Usé) siguen igual.
- Las cuatro partes de «Lo básico» (casa, comida, transporte, familia y salud) con sus subtítulos son diseño del prototipo, no de la app, y son lo que permite la tarea T2.

## Cómo llegué aquí (ronda 4)
- Supuse que «igual que la app» es la misma clave y la misma pieza de HTML, no solo la misma frase: por eso el escalón pasó a `runway` con dos piezas y no a una frase con un separador distinto.
- Para «Tus deudas» el verificador dio dos salidas (ir a Hoy, o una hoja con `plan_budget`); elegí ir a Hoy porque es lo que hace la app con esa fila (`data-scroll="payList"`), y una hoja nueva sería otra vez texto que la app no tiene en ese lugar. Dudas: en la hoja «Tu mes» de A, tocar «Tus deudas» cierra la hoja y salta a Hoy; en la app el recibo tiene «Cambiar» (abre el formulario del pago), que no está en esta prueba. Si a las personas les parece brusco, es hallazgo sobre el prototipo.
- Dejé `ess_help2` fuera por largo; es la única omisión consciente frente a `shEss`.
- Sesgo posible: adapté verif2.py en la misma pasada que el código; releí cada aserción nueva contra la captura, no solo contra el texto.

---

# Ronda 3 (r2c) · 2026-09-30, 23:00

El verificador aprobó la matemática y las filas, y rechazó por siete diferencias de texto que el diseño A/D no exige. Se corrigieron las siete tomando cada frase de `I18N.es` y cada regla de `app/index.html` (v7.50). No se tocó el diseño de A ni de D, ni el repo. Copias previas: `app2.js.antes-r2c`, `build2.py.antes-r2c`.

## Antes / después, por punto del rechazo

| # | Antes (r2b) | Después (r2c) |
|---|---|---|
| 1 Consejo (A y D) | «UN CONSEJO» con la frase 48 fija. | `TIP_T` y `tipOfDay()` copiados de la app (línea ~1301), con las 56 frases y las tres cejas. Con el reloj fijo (30 de septiembre = día 272 → frase 49, tipo «s») sale «¿SABÍAS QUE…?» y «Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo.», igual que la app. `__estado().consejo` lo expone. |
| 2 D, fila del ahorro | «Ahorro de emergencia». | `mn_o_fund`: «Apartá para imprevistos» (como la app y como la hoja «Tu mes»). |
| 3 D, subtítulos | Inventados: «Casa, comida, transporte, familia», «Sale de tu plan», «Apartado ✓ · llevás ₡1,800,000», «Marchamo, Riteve, regalos», «Llega en diciembre». | Los de `moneyTop()`: `mn_o_ess_s` «Casa, comida, pasajes, recibos», `mn_o_debts_s` «Tu pago del mes, según el plan» (o `mn_o_debts_done` si ya se pagó todo), `mn_o_fund_done` «Apartado ✓» (o `mn_o_fund_s` si no), `mn_o_year_s` «Una parte cada mes». La fila «Tu aguinaldo» (diseño de D) lleva `agui_sub` como subtítulo. |
| 4 Hoja «Tu mes» (A y D) | Título «Del 24 de septiembre al 24 de octubre»; sin las tres líneas del recibo. | Título `r_h_left` «Te quedan ₡41,292» (o `r_h_short`), debajo `r_lead` «Así sale, con lo que anotaste. Es para todo el mes: del 24 de septiembre al 24 de octubre.». Después del total: `r_day` «Si lo repartís parejo, son unos ₡1,376 por día.» (floor(libre ÷ días del período); ₡709 con comida 270,000), `r_hours` «Tus deudas se llevan 62 de tus 173 horas de trabajo del mes.» (hrs(pago ÷ hora), hrs(horas)) y `r_honest` completa. Las etiquetas «Tus deudas» / «Apartá para imprevistos» quedan como diseño de la hoja (así lo tomó el verificador). |
| 5 Aguinaldo (A y hoja de D) | «Llega a más tardar el 20 de diciembre.» sin campo. | `agui_t` «Tu aguinaldo», `agui_sub` «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» y el campo `agui_amount` «Monto del aguinaldo» con 1,450,000. El campo se puede cambiar (al salir del campo, como en la app) y el reparto sigue la misma regla: con 1,000,000 da 500,000 / 350,000 / 150,000; con 1,450,000 vuelve a 600,000 / 595,000 / 255,000. |
| 6 Deudas, «Tu plan» | Solo la primera frase. | Todo `vDebts` (índice ~1306): segunda frase `plan_snow` «Primero Tarjeta BAC, la más pequeña. Queda en cero en unos 5 meses y libera ₡140,000 al mes para Préstamo Popular.» (con `plan()`, `planPay`, `plan_aval`/`plan_one`/`plan_snow_last` según el caso); «ORDEN DE ATAQUE» con los dos chips, que cambian el camino de verdad (con avalancha la frase pasa a «Primero Tarjeta BAC, la más cara (36% al año)…»); «¿Qué es cada camino? Bola de nieve · Avalancha», que abren la hoja de `shMethod` (textos `sheet_*`, «Con tus deudas, este camino empieza por Tarjeta BAC.», «Entendido»); la comparación (`wz_rec_equal` aquí; `cmp_*` y `firstToFall` para otros datos); «CUÁNTO VA A CADA DEUDA ESTE MES» con las mismas filas de Hoy («pagado el 5», «mínimo · vence el 20», `wz5_min_more` cuando toca) que abren la hoja de la deuda, y «Suman ₡520,000, tu pago del mes. Es la misma lista de «Pagos de este mes» en Hoy.» (`plan_split_*`). |
| 7 A, leyenda «Cuando te pagan» | Sin subtítulos ni frases. | `mn_order_eb` como ceja, `mn_order_sub` «Un orden sencillo para que la plata alcance.», subtítulos de la app en las cuatro filas, y debajo `mn_o_rest` «Lo que te queda: unos ₡9,000 por semana.» y `mn_o_hint` «El ✓ aparece solo cuando anotás el pago o lo que apartaste.». La fila «Lo que te queda ₡41,292» al final de la leyenda es diseño de A y se mantiene. |

CSS (build2.py): `.btn2.on` marca el camino elegido, `.btns.order` pone los dos chips en una fila, `.hint .lnk` para «Bola de nieve · Avalancha» dentro del hint, y el campo del aguinaldo dentro de la tarjeta.

## Lo que cambió de la prueba (verif2.py)
- La hoja «Tu mes» se comprueba con «Te quedan ₡41,292» y «Es para todo el mes: del 24 de septiembre al 24 de octubre.» (antes buscaba «Del 24…» como título) y con las tres líneas del recibo.
- Nuevo: consejo del día (`k: s`, frase 49), textos de la lista de Tu plata en A y en D (y que los inventados ya no estén), aguinaldo con frase completa y campo (A en la pestaña, D en la hoja), «Tu plan» completo, chips que cambian el camino y vuelven, hoja «¿Qué es?», y el campo del aguinaldo con la regla de la app.
- Arreglo de la propia prueba: el «Cerrar» de la hoja «Tu mes» estaba después de los chequeos nuevos y dejaba la hoja abierta; se movió.

## Verificación (390×844, A y D, sin errores ni avisos de consola; salida en r2-verif.json)
- Números iguales que en r2b antes y después de comida 270,000 (41,292 → 21,292; 9,000 → 4,000; 800,000 → 820,000; 2,400,000 → 2,460,000; 600,000 → 660,000; aguinaldo 600,000/595,000/255,000 → 660,000/553,000/237,000; pagos del mes y deuda total sin cambio).
- Filas tocables por pestaña: A hoy 3, deudas 6 (3 de «Cuánto va a cada deuda» + 3 de «Tus deudas»), plata 7, progreso 5; D igual salvo plata 5. Todas abren una hoja y cierran; ninguna con NaN, undefined ni clave faltante; 0 `button.row[data-no]`.
- pasos2.py, T2 por coordenadas: **A cambió** porque la tarjeta creció con las frases de la app y «Ver tu mes ›» quedó bajo el pliegue: `click 242 806` · `scroll 300` · `click 78 535` · `click 214 464` · `type 270000` · `click 294 797` (captura r2c-T2-A.png, log «guardar comida=270000», la hoja muestra «Te quedan ₡21,292» y Comida ₡270,000). D igual que antes: `click 242 806` · `click 195 533` · `click 195 282` · `type 270000` · `click 294 797` (r2c-T2-D.png).
- Capturas de lo cambiado: r2c-{A,D}-deudas*.png, r2c-{A,D}-plata*.png, r2c-{A,D}-hojames*.png (shots_r2c.py).

## Lo que no se tocó a propósito
- `r_honest` dice «Tocá «Cambiar» en «Lo básico»» y en la hoja del prototipo no hay botón «Cambiar» (se toca la fila). Es el texto de la app palabra por palabra; si a alguien lo confunde, es hallazgo sobre el prototipo, no sobre la app, y hay que anotarlo así.
- Siguen fuera del alcance (el verificador los listó «solo para que conste»): «Ya de vuelta en casa», «Tus próximos pasos», «Recordármelos en el calendario», el «Ya pagué» de la fila, «¿Cómo funciona esta pantalla?», «Entradas y salidas», «+ Agregar…», «Ver deuda por deuda ›», «Revisar mi plan paso a paso», el tarrito y la lista de logros.
- Los 6 botones de acción con «Eso no está en esta prueba» siguen igual (Ya pagué, Me cayó plata extra, Cambiar mi pago, ¿Y si…?, Agregué, Usé).

## Cómo llegué aquí (ronda 3)
- Supuse que «igual que la app» quiere decir la misma clave de I18N y la misma regla de cálculo, no una frase parecida: cada texto lo saqué con grep de `index.html` (sin la línea `const WEBP=`) y lo comparé con el volcado del verificador (`verif/dump.json`, `app_savings`, `app_debts`, `app_recibo`).
- Pesé más que las cosas nuevas no fueran decorado: los chips cambian el camino de verdad y el campo del aguinaldo recalcula; si fueran fijos, contarían como toques perdidos en la ronda siguiente.
- Dudas: (1) la fila «Tu aguinaldo» de D lleva `agui_sub` entero como subtítulo (dos frases); no hay texto de la app para esa fila porque la fila es diseño de D. (2) La frase de comparación con avalancha elegida sigue siendo `wz_rec_equal`, como en la app con estos datos. (3) No probé el zoom ni el scroll otra vez a fondo: la verificación solo pasa por 130 %.
- Sesgo posible: usé el volcado del verificador como referencia de la app en vez de volver a correr la app; lo compensé leyendo el código de `vDebts`, `moneyTop`, `shUntil` y `vSavings` y copiando las reglas, no solo los textos.

---

# Ronda 2 (r2b), tal como se entregó

Fecha: 2026-09-30. Reloj fijo del prototipo: miércoles 30 de septiembre de 2026. Datos: ejemplo «base» de la app (v7.50).
No se tocó el repo. No se cambió el diseño de A ni de D: «Tu mes» sigue siendo tarjeta en Tu plata (A) o la pestaña entera (D).

## Antes / después, por error confirmado

| # | Antes (ronda 1, app.js) | Después (app2.js) |
|---|---|---|
| 1 | «Pagos de este mes» fijo: Tarjeta BAC · pagado el 5 · ₡55,500. | Sale de `monthPayments()` copiada de la app (simulate + monthSplit + dueMin + monthRegular): BAC ₡140,000 ✓ (pagado el 5), Popular ₡165,000 ✓ (pagado el 15), Carro ₡215,000 (vence el 20). Suma ₡520,000; «Este mes ya pagaste ₡305,000 de ₡520,000» cuadra. |
| 2 | Aguinaldo fijo: ₡600,000 / ₡595,000 / ₡255,000. | Regla de la app (index.html, línea ~1406): `toFund = min(max(0, meta − fondo), round(ag·0,5))`, `toDebt = min(saldo de la meta, round((ag − toFund)·0,7))`, resto para vos. Con comida 250,000 da 600,000 / 595,000 / 255,000; con 270,000 da 660,000 / 553,000 / 237,000. |
| 3 | 20 `data-no`; 11 eran filas `.row` con flechita que no hacían nada (deudas, historial, gastos del año, filas de «Tu mes»). | 0 filas muertas. Deuda → hoja mínima (saldo, tasa, mínimo, día de pago, póliza si es préstamo, historial con horas; «Cerrar»). Gasto del año → hoja (monto, mes, apartá al mes). Historial → hoja de la deuda con ese pago resaltado. Lo que en la app no se toca («Te llega», «Te quedan», las filas de «Sus datos») es `div` sin flechita. Quedan 6 `data-no`, todos botones de acción que en la app abren un formulario (Ya pagué, Me cayó plata extra, Cambiar mi pago, ¿Y si…?, Agregué, Usé): responden «Eso no está en esta prueba» y quedan en el log; un formulario de pago no es lo que se prueba. **Quitadas de D y de la hoja «Tu mes»: «Por quincena», «Los próximos 6 meses» y «En pareja PRO»**, que no existen en la app. |
| 4 | Período escrito a mano («Del 24 de setiembre al 23 de octubre»). | Con `paydays()` y `date_dm` de la app: «Del 24 de septiembre al 24 de octubre» (la app dice «septiembre»: `month_names`). Fila del total con `r_left` tal cual: «Te quedan hasta el 24». Fila de ingreso con `brk_income`: «Te llega al mes». En Hoy, `until_body` («…hasta el 24.») y `focus_body` de la app. |
| 5 | Te queda 41,292, por semana 9,000, lo básico 800,000, meta 2,400,000, horas: fijos. | `freeCash`, `weekAmount` (7 × floor(libre ÷ días del período), a ₡1,000), `essentials`, meta = 3 × lo básico con escalones (semana, 1, 2, 3 meses), `debtHours`/`payHours`/`hoursFloor` con redondeo de restos, `mins()` con `dueMin`. Todo se recalcula al editar comida. |

## Lo que pidió Wilmer aparte: scroll y zoom propios

«Necesito que tengan scroller y zoom, porque si lo hago con el navegador no sirve.» El teléfono llena la ventana (`.ph{position:fixed;inset:0}`), así que el zoom del navegador solo reacomoda y la barra de scroll estaba escondida (`scrollbar-width:none`).
- **Zoom propio:** botones − y + en la barra de estado (donde iba la batería), de 80 % a 250 % en pasos de 15 %, arranca en 130 % (el de siempre, así las coordenadas de pasos2.py siguen valiendo). Se guarda en el navegador (`localStorage`, con try/catch) y sobrevive a recargar. Los toques en − y + quedan en el log como «zoom N», no como toque de la prueba.
- **Scroll visible:** barra fina en la pantalla (`.scr`) y dentro de las hojas (`.sh-in`), color de línea del tema.
Ninguno de los dos cambia A ni D: es andamio del prototipo.

## Verificación (verif2.py, usa assert; salida en r2-verif.json)

A 390×844, A y D, sin errores ni avisos de consola:
- Estado inicial: pagosMes = [BAC 140,000 ✓, Popular 165,000 ✓, Carro 215,000], pagado 305,000 de 520,000; te queda 41,292; por semana 9,000; lo básico 800,000; meta 2,400,000; mínimos 435,500; deuda 16,220,000 = 1,935 h a ₡8,382 la hora; aguinaldo 600,000 / 595,000 / 255,000; período 24 de septiembre al 24 de octubre.
- Todas las filas tocables (button.row y la leyenda de A) abren una hoja y se cierran; ninguna con NaN, undefined ni clave faltante. Filas por pestaña: A hoy 3, deudas 3, plata 7, progreso 5; D igual salvo plata 5.
- T2 (comida 250,000 → 270,000) en A (Tu plata → Ver tu mes › → Comida → Listo) y en D (Tu mes → Lo básico → Comida → Listo): lo básico 820,000, te queda 21,292, por semana 4,000, meta 2,460,000, te faltan 660,000, aguinaldo 660,000 / 553,000 / 237,000. Pagos del mes y deuda total no cambian (no dependen de lo básico). Hoy muestra ₡21,292 y sigue diciendo «₡305,000 de ₡520,000».
- pasos2.py con la misma secuencia por coordenadas: A `click 242 806` · `click 78 663` · `click 214 468` · `type 270000` · `click 294 797`; D `click 242 806` · `click 195 533` · `click 195 282` · `type 270000` · `click 294 797`. Capturas r2-T2-A.png y r2-T2-D.png; el log muestra «guardar comida=270000».
- Zoom: 130 % → 160 % con dos toques, se conserva al recargar, vuelve a 130 % con dos toques; sin errores. Capturas r2-zoom-A.png y r2-zoom-D.png.

## Lo que no se tocó a propósito (hallazgos legítimos sobre la app)
«mínimos ₡435,500 + ₡84,500 más», los dos nombres del ahorro («Apartá para imprevistos» y «Ahorro de emergencia»), «Vence el 20» en pasado, y el consejo 48. Vienen tal cual de I18N.es.

## Archivos
- app2.js, build2.py (copias previas a esta pasada: app2.js.antes-r2b, build2.py.antes-r2b; la ronda 1 sigue en app.js / prueba.html).
- prueba2.html regenerado (121,285 bytes). verif2.py, r2-verif.json, r2-T2-*.png, r2-zoom-*.png.

## Cómo llegué aquí
- Supuse que la mayor parte de la reparación r2 ya estaba en app2.js (el archivo traía las cuentas de la app y verif2.py, pero no había informe ni corrida final). Verifiqué con verif2.py antes de tocar nada: pasaba. Mi pasada agregó los textos palabra por palabra del recibo («Te llega al mes», «Te quedan hasta el 24»), el zoom y el scroll visible.
- Pesé más que los números salieran de las mismas funciones de la app que de una lectura bonita: cada cuenta la comparé con la línea de index.html (monthPayments 1238, aguinaldo 1406, weekAmount 1383, shUntil 1349).
- Dudas: (1) dejé 6 botones de acción con «no está en esta prueba»; si en la ronda 3 cuentan como toque perdido, habría que darles una hoja mínima de formulario. (2) Puse la frase r_lead y la quité porque repetía el período debajo del título; el título ya dice lo mismo que la app. (3) El zoom con `zoom` CSS en html funciona en Chromium y Safari; no lo probé en Firefox.
- Sesgo posible: confiar en la verificación heredada (verif2.py) escrita por la pasada anterior; la releí completa y la volví a correr, pero no la reescribí desde cero.
