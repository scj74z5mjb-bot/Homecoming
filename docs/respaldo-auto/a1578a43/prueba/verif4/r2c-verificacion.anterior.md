# Verificación r2c del prototipo (prueba2.html, A y D) contra la app real

Fecha: 2026-09-30. Verificador independiente. Scripts: `verif3/comparar.py` (volcado en `verif3/dump.json`) y `verif3/muertas.py` (`verif3/muertas.json`). Playwright con Chromium 1194, 390×844.
App real: `app/index.html` v7.50 con reloj fijo `2026-09-30T10:00-06:00`, zona America/Costa_Rica, `loadDemo('base')`, `S.toured=true`, `save()`, `render()`. Prototipo: `prueba2.html#A` y `#D` (reloj propio, 30 de septiembre de 2026). Sin errores ni avisos de consola en ninguno de los tres.

## Veredicto: RECHAZADO (cola corta de textos; la matemática y las filas están limpias)

Los siete puntos del rechazo anterior están resueltos. Quedan cuatro diferencias de texto que el diseño A/D no exige. Son pequeñas y todas están en `app2.js`.

## 1. Números: todo cuadra (antes y después de comida 250,000 → 270,000)

| Dónde | App real | A | D |
|---|---|---|---|
| Hoy, lo que sigue | Carro · ₡215,000 · «Vence el 20. Este mes ya pagaste ₡305,000 de ₡520,000.» | igual | igual |
| Hoy, horas | 1,935 h · ₡16,220,000 · a ₡8,382 la hora | igual | igual |
| Hoy, hasta que te paguen | ₡41,292 · «…hasta el 24.» | igual | igual |
| Pagos de este mes | BAC ₡140,000 pagado el 5 ✓ · Popular ₡165,000 pagado el 15 ✓ · Carro ₡215,000 vence el 20 | igual | igual |
| Deudas | ₡16,220,000 · 3 deudas · 1,935 horas · Tu plan ₡520,000, ₡84,500 más que los mínimos · «Primero Tarjeta BAC… 5 meses… ₡140,000… Préstamo Popular» · wz_rec_equal · reparto 140,000 / 165,000 / 215,000 (mínimo · vence el 20) · «Suman ₡520,000…» · lista 620,000 74 h / 6,400,000 763 h / 9,200,000 1,098 h | igual | igual |
| Tu plata | ₡41,292 · por semana ₡9,000 · lista 800,000 / 520,000 / 60,000 / 28,708 · «Lo que te queda: unos ₡9,000 por semana.» · consejo «¿Sabías que…?» frase 49 · ahorro ₡1,800,000, 2.2 meses, siguiente paso tres meses ₡2,400,000, faltan ₡600,000, julio 2027 · anual ₡28,708 (Riteve 1,208, Marchamo 17,500, Regalos 10,000) · aguinaldo 600,000 / 595,000 / 255,000 | igual | igual (ahorro, anual y aguinaldo en sus hojas; diseño D) |
| Recibo / hoja «Tu mes» | «Te quedan ₡41,292» · r_lead 24 de septiembre al 24 de octubre · 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 · «Te quedan hasta el 24 ₡41,292» · ₡1,376 por día · 62 de 173 horas · r_honest | igual | igual |
| Después del cambio | Te quedan ₡21,292 · semana ₡4,000 · básico ₡820,000 · 2.1 meses · meta ₡2,460,000 · faltan ₡660,000, agosto 2027 · ₡709 por día · aguinaldo 660,000 / 553,000 / 237,000 · pagos del mes y deuda sin cambio | igual | igual |

Cambio en la app: hoja de lo básico (`shEss`, campo `eEss` = 820000, Guardar). En el prototipo: A por «Ver tu mes ›» → Comida → 270000 → Listo; D por «Lo básico» → Comida → Listo. Log del prototipo: «guardar comida=270000».

## 2. Mismatches de texto (no exigidos por el diseño)

1. **Escalón del ahorro (A pestaña, hojas del ahorro en A y D):** «Siguiente paso: tres meses: ₡2,400,000». La app pinta `goal_3` y el monto en dos piezas (`<span>` y `<strong>`), sin los dos puntos. El prototipo concatena `t(fi.nxtKey) + ': ' + money(...)`. Quitar el «: » (o ponerlos en dos elementos).
2. **D, lista «Adónde va, en este orden»:** faltan las dos líneas de cierre de la lista de la app: `mn_o_rest` «Lo que te queda: unos ₡9,000 por semana.» y `mn_o_hint` «El ✓ aparece solo cuando anotás el pago o lo que apartaste.». D muestra «Apartado ✓» sin explicar el ✓. El diseño D cambia la ceja y suma la fila del salario y el aguinaldo; no pide quitar esas líneas. (A sí las tiene.)
3. **Hoja «Tu mes» (A y D), subtítulos inventados:** «Salario, el 24» bajo «Te llega al mes», «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más» bajo «Tus deudas», «Marchamo, Riteve, regalos de diciembre» bajo «Gastos del año», y la ceja «Sale, en este orden». Ninguna existe en `I18N.es` (grep: 0 resultados; «Marchamo, Riteve» solo aparece en textos de ejemplo, no como subtítulo). Es el mismo hallazgo del punto 3 del rechazo anterior, que se corrigió en la lista de D pero no en la hoja. Los subtítulos de la app para esas filas son `mn_o_debts_s` «Tu pago del mes, según el plan» y `mn_o_year_s` «Una parte cada mes»; «Te llega al mes» en el recibo no lleva subtítulo. Las etiquetas «Lo básico» / «Tus deudas» / «Apartá para imprevistos» / «Gastos del año» en vez de las del recibo (`r_ess`, `brk_debts`, `brk_fund`, `r_yearly`) las tomo como diseño de la hoja, como el verificador anterior.
4. **Hojas cortas de la lista, textos inventados:** hoja «Tus deudas» (desde la fila de la lista): «₡520,000 al mes · Sale de tu plan: mínimos ₡435,500 + ₡84,500 más. Para cambiarlo, andá a Deudas y tocá «Cambiar mi pago».»; hoja «Lo básico»: «Tocá una parte para cambiarla.». En la app la fila «Tus deudas» lleva a Hoy (`data-tab="today" data-scroll="payList"`) y «Lo básico» abre `shEss`. Si el prototipo necesita una hoja (no puede navegar), que use `plan_budget` («Pagás ₡520,000 al mes, ₡84,500 más que los mínimos…») y `st_ess_b`/`ess_help` en vez de prosa propia.

## 3. Diferencias que el diseño exige (aceptadas)

- **A:** ceja «TU MES» en la tarjeta (la app dice «LO QUE TE QUEDA»), enlace «Ver tu mes ›» (app: «Ver de dónde sale ›»), fila extra «Lo que te queda ₡41,292» al final de la leyenda.
- **D:** título «Tu mes» y lead «Lo que entra, adónde va y lo que te queda.», ceja «ADÓNDE VA, EN ESTE ORDEN», fila «Te llega al mes ₡1,450,000», bloque «TAMBIÉN» con la fila «Tu aguinaldo» (subtítulo `agui_sub`); ahorro de emergencia, gastos del año y aguinaldo viven en hojas, no en la pestaña.
- **Hoja «Tu mes» (A y D):** lo básico partido en Casa/Comida/Transporte/Familia y salud (la app tiene un solo número; la prueba T2 necesita el reparto); las etiquetas de las filas (ver punto 3 arriba).
- **Fuera del alcance declarado (igual que la ronda anterior):** «¿Cómo funciona esta pantalla?», «Ya de vuelta en casa 58 h», «Tus próximos pasos», «Recordármelos en el calendario», «Ya pagué» en la fila de Carro, «Ver deuda por deuda ›», «Revisar mi plan paso a paso», «+ Agregar una deuda», «Entradas y salidas», «+ Agregar un gasto anual». Solo de maquetación: «₡620,000 74 h» en una línea (app: dos líneas), «₡14,500 ₡1,208 al mes» igual.

## 4. Filas muertas (dead_rows): ninguna

Se tocó cada `button.row`, `.tapcard`, `.lnk`, `.leg li[data-open]`, `[data-method]`, `[data-minfo]`, `.btn` y `.btn2` de las cuatro pestañas y de cada hoja que abre una fila (un nivel): **A 74 tocables vivos, D 59**. Todo `button.row`, `.tapcard` y `.lnk` abre una hoja, cambia el camino o cierra. «La más cara primero» cambia a avalancha (la frase pasa a «la más cara (36% al año)»); «Bola de nieve» y «Avalancha» abren la hoja `shMethod`; «Ver de dónde sale ›» y «Ver tu mes ›» abren «Tu mes».

Lo que no abre nada, y no cuenta como fila muerta:
- «La más pequeña primero» ya está elegido: tocarlo no cambia nada, igual que en la app.
- Seis botones de acción con `data-no` (Ya pagué, Me cayó plata extra, Cambiar mi pago, ¿Y si…?, Agregué, Usé) responden con el aviso «Eso no está en esta prueba.». Son formularios de pago, declarados fuera del alcance en r2b. Ojo: `.btn`/`.btn2`, no `.row`. Si en la prueba con personas alguien los toca, el aviso lo dice.

## 5. Lo que dice el reparador y confirmé

Consejo del día (frase 49, «¿SABÍAS QUE…?») igual en app, A y D. Subtítulos de la lista en D iguales a la app. Hoja «Tu mes» con `r_h_left`, `r_lead`, `r_day`, `r_hours`, `r_honest`. Aguinaldo con `agui_t`, `agui_sub` y campo «Monto del aguinaldo» (A en la pestaña, D en la hoja); reparto igual a la app antes y después. «Tu plan» completo con chips, «¿Qué es cada camino?», comparación y reparto por deuda. Leyenda de A con `mn_order_sub`, subtítulos, `mn_o_rest` y `mn_o_hint`.

## Cómo llegué aquí
- Supuse que «igual que la app» es la misma frase de `I18N.es`, no una parecida; cada texto dudoso lo busqué con grep en `index.html` (sin la línea `const WEBP=`).
- Pesé más los números que los textos: corrí la app real con reloj fijo en vez de fiarme del volcado anterior, y leí los mismos valores antes y después del cambio en los tres. Los números salieron idénticos en todo, por eso el rechazo es solo por la cola de textos.
- Dudas: (1) si el reparador o Wilmer consideran los subtítulos de la hoja «Tu mes» parte del diseño de la hoja, los puntos 3 y 4 caen y quedarían solo 1 y 2; lo dejo dicho para que decidan. (2) No comparé la pestaña Progreso ni las hojas de deuda contra la app (no lo pedía la tarea). (3) La prueba de filas muertas espera 120 ms por toque; una hoja que tardara más contaría mal, pero todas abrieron.
- Sesgo posible: ser más estricto con textos inventados que con textos faltantes; intenté cubrir los dos (punto 2 es faltante, 3 y 4 son inventados).
