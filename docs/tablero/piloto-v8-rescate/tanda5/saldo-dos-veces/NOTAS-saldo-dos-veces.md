# El saldo que baja dos veces · arreglo dibujado (v8) · 14 nov 2026

Maqueta: una capa (`sd.css`, `sd.js`) inyectada con Playwright sobre la v8 real (`wv8/app`, puerto 8201). **No se tocó la app. Nada de git.** Reloj fijo: 14 nov 2026, 10:00, Costa Rica (el día del ejemplo de Dani). Todo es Chromium: **no comprobado en iPhone ni en Safari.**

**Esto es una regla, no solo un dibujo.** Las dos propuestas pintan lo mismo después del «sí»: el mes queda pagado y el saldo no baja. Qué se guarda para lograrlo lo decide el hilo de la app (preguntas al final).

**Recomiendo la arriesgada:** una casilla junto al día, «Ya pagué lo de noviembre», que solo sale cuando ese día ya pasó. Pregunta en el momento en que la persona tiene el dato en la cabeza, sirve igual en Armá tu plan, en la hoja de Deudas y en compras a cuotas, y a quien no ha pagado no le pregunta nada. Su hueco: quien pagó *antes* de su día no ve la casilla (ver crítica).

---

## 1. Diagnóstico

### El ejemplo de Dani, reproducido en la v8 real

Camino real (toques y teclado): bienvenida → Armá tu plan → «Préstamo personal», préstamo, ₡1,800,000, «No la sé» (la app usa 36.48 %), cuota ₡62,000, día 5 → «Empezar mi plan».

| Paso | Lo que dice la app | Captura |
|---|---|---|
| Hoy, el 14 | «TU PRÓXIMO PAGO ₡62,000 · Préstamo personal · Toca pagar el 5 de noviembre.» El 5 pasó hace 9 días; la app no dice atrasado ni pregunta. | `capturas/c-1-hoy-pendiente.png` |
| Toca «Ya pagué» | «BAJÓ LA DEUDA ₡7,280 · HORAS A CASA 2 h · Intereses ₡54,720 · 14 de noviembre de 2026» | `capturas/c-2-ya-pague.png` |
| Toca «Anotar el pago» | Saldo: **₡1,792,720**. Hoy: «Todo lo de este mes está pagado». | `capturas/c-5-deudas-despues.png` |

- **La cuenta:** 1,800,000 × 36.48 % ÷ 12 = **₡54,720** de intereses (`estInterest`, línea 4578 de `idx-v8-leer.html`). 62,000 − 54,720 = **₡7,280** baja el saldo (`payConfirm`, línea 4586; `principalOf`, línea 3154). 1,800,000 − 7,280 = 1,792,720.
- El pago queda guardado con fecha de hoy (14), no del 5: `{total: 62000, interest: 54720, date: '2026-11-14'}`.
- **Por qué pasa:** `vToday` (línea 3474) pinta como pendiente toda fila de `monthPayments()` (línea 3309) sin pago anotado en el mes. Nadie pregunta si el saldo que la persona acaba de escribir ya trae ese pago.
- **La tarjeta «¿Ya pagaste?» no ayuda aquí:** al terminar la bienvenida se guarda su marca y no sale en ese período (spec 6bo.2 regla 8; lo vi: `S.nudge.yp = '2026-11-30'`). Y su «Sí» abre la hoja para anotar con «Ya pagué», que baja el saldo (6bo.1 punto 4).
- **Compras a cuotas: el mismo error con otra cara.** El campo pregunta «¿Cuántas cuotas faltan, contando la de este mes?» (`wz_cuo_left_now_l`). Quien ya pagó la de noviembre y le quedan 8 escribe 8; la app toma noviembre como una de las 8, la deja pendiente, y «Ya pagué» deja 7. Leído en el código y en la pantalla del formulario; no anoté ese pago para ver el 7.

### D1: sí existe, y qué hace

- **Spec:** `HOMECOMING-v7-SPEC.md`, línea 1050 («D1 (e) · Un pago a la deuda de la bienvenida anotado antes de armar el plan»), definiciones en 1221–1222, y línea 1292: «ese pago no bajó el saldo de ninguna deuda en la app».
- **Código:** `d1State`, línea 3298 (comentario en 3290–3297); la marca `pre:1` la pone `payConfirm` (línea 4600) cuando `isOnbDebt(d) && needsPlan()`.
- **Qué hace:** ese pago queda «huérfano» cuando la deuda de la bienvenida se va. Si cubre el mes (`covered`), Hoy dice «Todo lo de este mes está pagado», las fechas corren un mes y la racha cuenta el mes (spec, línea 1057). Si lleva `to` (la respuesta de «¿A qué deuda fue?»), cuenta como el pago de esa deuda este mes. En los dos casos el saldo de las deudas nuevas no se toca.
- **Límite que importa:** D1 **no cubre compras a cuotas** (P1 c; `toOf` las rechaza en la línea 3299). Para ellas «mes pagado sin bajar el saldo» no existe hoy.

### Dónde vive hoy algo parecido (para reusar forma y texto)

| Dónde | Forma | Claves (español / inglés) |
|---|---|---|
| Tarjeta de Hoy, spec 6bo | Pregunta con dos botones | `yp_t` «¿Ya pagaste?» / "Did you pay?" · `yp_yes` «Sí» / "Yes" · `yp_still` «Todavía no» / "Not yet" · `yp_later` «Recordame» / "Remind me" |
| Hoja tras un pago a medias, `shPayAll` (línea 4597) | Título, cajitas, dos botones y una nota | `pa_q` «¿Pagaste todo lo de {name} este mes?» / "Is that everything for {name} this month?" · `pa_yes` «Sí, era todo» · `pa_no` «No, me falta pagar» |
| Armá tu plan, antes del último paso, `wizAsk` (línea 4800) | Un paso con una pregunta | `f_extra_to` «¿A qué deuda fue?» |
| Armá tu plan, paso 1 | Casilla | `wz_rate_unknown` «No la sé» / "I don't know it" |
| Gastos del año | Botón que marca | `yv_paid_btn` «Ya lo pagué» · `yv_unpaid_btn` «Todavía no lo pagué» · `yv_row_paid` «Pagado ✓» |
| Lo que se ve después | — | `focus_done_t` «Todo lo de este mes está pagado» · `focus_list_paid` «{n} ya pagados» · `paid_on` «pagado el {day}» |

---

## 2. Las dos propuestas

Datos: Dani, le llegan ₡520,000. Tres deudas: **Préstamo personal** (₡1,800,000, cuota ₡62,000, día 5), **Tarjeta** (₡680,000, mínimo ₡34,000, día 20) y **Refri**, compra a cuotas (₡25,000 al mes, faltan 8, día 10). Hoy es 14: el 5 y el 10 ya pasaron; el 20 no.

### Ordenada · la pregunta donde dice el hilo de la app

Imágenes: `1-ordenada-arma-tu-plan.png` y `2-ordenada-agregar-deuda.png`. Además: `4-ordenada-noche-320-ingles.png`.

- **Al terminar Armá tu plan:** un paso antes de «Así arrancás», en el lugar donde hoy vive «¿A qué deuda fue?». Título: «¿Ya pagaste algo de esto este mes?». Debajo, una fila por deuda con la casilla que ese mismo recorrido ya usa («No la sé»): nombre, «cuota» o «mínimo», «toca pagar el 5» y el monto. Un botón: «Siguiente».
- **Con varias deudas se pregunta una sola vez, y se contesta por deuda:** se marca lo que ya se pagó. Con una sola deuda es el mismo paso con una fila. Sin marcar nada, todo queda como hoy.
- **Al guardar una deuda nueva en Deudas:** después de «Guardar» sale la hoja de dos botones que la app ya usa en «¿Pagaste todo lo de {name} este mes?»: el título, una cajita con la deuda y su pago, «Sí» y «Todavía no», y la nota.
- **Compra a cuotas:** entra igual en las dos entradas (es la Refri de las capturas).
- **Si dice «sí»:** Hoy pide solo lo que falta («Tarjeta ₡34,000 · Toca pagar el 20 de noviembre», «2 ya pagados»). Deudas: ₡1,800,000, ₡680,000 y ₡200,000, intactos; «pagado el 5», «pagado el 10».
- **Si dice «no»** (o no marca): igual que hoy. Hoy pide ₡62,000 del préstamo.
- Los toques: cada fila mide 74 px de alto o más (medido); los dos botones de la hoja son los de la app.

### Arriesgada · «La pregunta vive en el día»

Imágenes: `3-arriesgada-en-el-dia.png`. Además: `5-arriesgada-noche-320-ingles.png`.

- No hay paso ni hoja nuevos. En el formulario de cada deuda (el mismo en Armá tu plan y en Deudas), cuando la persona escribe un día que **ya pasó este mes**, aparece debajo una casilla: «Ya pagué lo de noviembre». Si el día todavía no llega, no aparece nada.
- Al marcarla sale la nota: «Lo que ya pagaste queda pagado este mes. Tu saldo no cambia.»
- **Con varias deudas no hay nada que decidir:** cada deuda trae su día, y con él su casilla o ninguna. En las capturas: préstamo (día 5), sale; tarjeta (día 20), no sale; refri (día 10), sale.
- **Compra a cuotas:** con la casilla marcada, la pregunta deja de decir «contando la de este mes» (pasa de `wz_cuo_left_now_l` a `wz_cuo_left_l`, las dos ya existen) y «Termina en» corre un mes, de junio a julio de 2027, con la misma cuenta que usa Deudas cuando el mes ya está pagado (`cuoEnd` con `paid`).
- Después del «sí» se ve lo mismo que en la ordenada.
- Por qué la escojo: la app ya sabe dos cosas, qué día es hoy y qué día toca pagar. Con eso puede preguntar solo cuando la respuesta probable es «sí», y callarse cuando es «no».

### Otras salidas que pensé y no dibujé

- **Que «Ya pagué» pregunte una vez si el saldo ya traía ese pago.** Atrapa el error en el segundo exacto, pero Hoy sigue mostrando un pendiente falso hasta que la persona toque, y la pregunta llega cuando ya no tiene el estado de cuenta a mano.
- **No preguntar: si el día ya pasó, darlo por pagado, con una puerta «Todavía no lo pagué».** Es lo más simple, y es suponer. Es el mismo vicio de la fecha inventada del 15.
- **Pedir el saldo «antes del pago de este mes».** Obliga a hacer una resta que el estado de cuenta no trae.

---

## 3. Texto nuevo · SIN APROBAR

Busqué primero en el diccionario. `pa_q` («¿Pagaste todo lo de {name} este mes?») es la frase más cercana que ya existe.

| # | Dónde sale | Español | Inglés | Propuesta |
|---|---|---|---|---|
| T1 | Título del paso y de la hoja | «¿Ya pagaste algo de esto este mes?» | "Did you already pay any of this this month?" | Ordenada |
| T2 | Nota bajo la pregunta o la casilla | «Lo que ya pagaste queda pagado este mes. Tu saldo no cambia.» | "What you already paid is marked paid for this month. Your balance stays the same." | Las dos |
| T3 | La casilla junto al día (`{month}` = el mes de hoy) | «Ya pagué lo de {month}» | "I already paid for {month}" | Arriesgada |

- **Ojo con «algo» (T1).** Si la persona pagó la mitad de la cuota y dice «sí», el mes queda pagado y no es cierto. La frase que ya existe pregunta por «todo». Para la hoja de una sola deuda se puede usar `pa_q` tal cual y no hace falta texto nuevo; decide Wil.
- Todo lo demás ya existe: `yp_yes`, `yp_still`, `ob_next`, `due_day`, `wz_cuo_left_l`, y «cuota» o «mínimo» de `payWord`.
- En las imágenes, el rótulo dice «texto nuevo, sin aprobar» donde aparece.

---

## 4. Es regla: preguntas para el hilo de la app

**Cómo lo hice en la maqueta, para que se sepa qué es retoque.** Al decir «sí», la capa guarda un pago con la forma de D1: `{pre:1, to: <la deuda>, total: el pago del mes, interest: total}` y un `debt` que no existe. Con eso el motor real pinta el mes pagado y no toca el saldo (lo vi: `monthPayments()` da «pagado» y los saldos siguen en 1,800,000, 680,000 y 200,000). Para la compra a cuotas guardé un pago del mes sin tocar las cuotas que faltan, porque D1 no las cubre. **Es un retoque para la captura; al construirlo cambia la regla de qué se guarda cuando el mes está pagado y el saldo ya lo trae.** No decidí la regla: escogí lo que pintaba bien.

1. **¿Qué se guarda?** ¿Un pago marcado como el de D1, o una marca en la deuda («noviembre ya venía pagado»)? Un pago aparece en el historial y en el CSV; una marca no.
2. **¿Con qué monto y qué fecha?** La app no sabe cuánto pagó ni cuándo. En la maqueta puse el pago del plan y el día de la deuda. ¿Se pregunta, o se guarda sin monto?
3. **Historial de la deuda:** ¿sale una fila? ¿Qué dice, si no bajó la deuda ni hay intereses que mostrar?
4. **Horas de Progreso («horas a casa»):** ese pago no trae horas, porque el saldo que la persona anotó ya las descuenta. En la maqueta lo guardé con capital 0 para que no sume. Si se guarda con capital, Hoy dice «8 h menos desde que empezaste» por la cuota de la refri: lo vi en una primera pasada.
5. **«Tus intereses» del año:** si el pago se guarda con intereses, suma plata que la app no vio. ¿Queda fuera?
6. **Logros y racha:** D1 dice que la racha cuenta el mes. ¿Aquí también? ¿Cuenta para «Tu primer pago»? Para la persona sí pagó; para la app no lo anotó ella.
7. **«Deshacer»:** ¿se puede quitar la marca? ¿Desde dónde, si no pasó por «Ya pagué»? Si «Deshacer» actúa sobre el último pago, este no debería ser «el último».
8. **Las fechas corren un mes.** Con el mes marcado, Tu plan pasó de «en 36 meses» a «unos 37 meses» (visto en Deudas). Es lo correcto para Dani, pero el paso «Así arrancás» que ve justo antes todavía decía 36: en la maqueta la marca se aplica al terminar. Al construirlo, ese paso tiene que saberlo.
9. **Compras a cuotas:** D1 las deja fuera. ¿«Sí» guarda un pago del mes sin bajar las cuotas, o guarda la compra con una cuota más y esa cuota pagada? Y `cuoEnd` del formulario tiene que dar el mismo mes que Deudas (spec 6bs.8).
10. **Pago a medias:** si «sí» quiere decir «pagué algo», ¿cuánto falta? Choca con P6 («lo que falta del pago del mes»).
11. **Dos teléfonos y archivos:** si es un pago con `pre` y `to`, ya pasa por `okShared`. Si es un campo nuevo, tiene que entrar ahí.
12. **Mes siguiente:** ¿la pregunta o la casilla salen también al agregar una deuda en diciembre? Sí deberían: es la misma situación cada vez que se anota un saldo.
13. **La tarjeta «¿Ya pagaste?» de Hoy** (6bo) hace una pregunta casi igual con otro efecto: su «Sí» baja el saldo. Dos preguntas parecidas con resultados distintos se van a confundir.

---

## 5. Crítica propia

- **Ordenada: es un paso más** en un recorrido que ya tiene cuatro, y la mayoría no ha pagado nada... o sí: no sé cuánta gente instala la app después de su día de pago.
- **Ordenada: «de esto» no dice de qué** hasta que se leen las filas. Y el paso es una lista de casillas con título de pregunta de sí o no: la forma y la pregunta no calzan del todo.
- **Ordenada: la hoja interrumpe** justo después de «Guardar», cuando la persona cree que ya terminó.
- **Ordenada: son dos formas distintas** (paso con casillas y hoja con botones) para la misma pregunta.
- **Arriesgada: no ve a quien pagó antes de su día** (día 20, pagó el 10, hoy es 14). A esa persona le vuelve a pasar lo de Dani. Salida: mostrar la casilla siempre; cuesta una casilla más en cada deuda.
- **Arriesgada: una casilla que aparece al escribir el día mueve lo de abajo** («Pólizas», el botón). Puede sentirse como un salto.
- **Arriesgada: en la hoja de Deudas el día viene con un 1 ya escrito**, así que la casilla sale desde que se abre, antes de que la persona diga nada. Depende de arreglar ese 1 (hallazgo de la fecha inventada).
- **Arriesgada: el día igual a hoy** (día 14, hoy 14) lo traté como «ya pasó». Es una frontera a ojo.
- **Las dos: «Tu saldo no cambia» pide entender por qué.** A quien no pensó en el problema, la nota le puede sonar a que el pago no cuenta.
- **Las dos: no arreglan a quien ya anotó el pago doble.** Para eso está «Deshacer».

## 6. No comprobado

- **iPhone y Safari: nada.** Todo es Chromium con tacto simulado.
- Con personas: ninguna de las dos.
- Anchos entre 360 y 430. Vi 440 de día y de noche, y 320 de día.
- El paso de la pregunta con «‹ Atrás», recargar a medio paso, salir de Armá tu plan sin terminar.
- La arriesgada al **editar** una deuda que ya existe (solo la probé al crearla).
- Progreso, el historial de la deuda, el CSV, el calendario y los logros después del «sí»: no los abrí. Solo miré Hoy, «Pagos de este mes» y Deudas.
- El caso de las cuotas que quedan en 7: leído, no reproducido.
- Lector de pantalla y teclado en las filas con casilla.
- Contraste medido con herramienta: no. Usé las clases y tokens de la app.
- No corrí `medir.js` ni la prueba de espacios de 8 px.
- Revisión independiente (`revisor-entrega`): no pasó; trabajé solo.

## Archivos

- Imágenes: `1-ordenada-arma-tu-plan.png`, `2-ordenada-agregar-deuda.png`, `3-arriesgada-en-el-dia.png`, `4-ordenada-noche-320-ingles.png`, `5-arriesgada-noche-320-ingles.png`.
- Capa: `sd.css`, `sd.js` (`<html data-sd="o|r">`). Arnés: `h.js` (puerto 8201, reloj del 14 nov), `camino.js`.
- Scripts: `como-esta.js`, `propuestas.js` (`corrida.json` guarda lo que imprimió), `imagenes.sh`. `explora.js` y `prueba1.js` son de exploración.
- Capturas sueltas: `capturas/` (`c-` como está, `o-` ordenada, `r-` arriesgada, `x-` exploración).
- Skills: `design:design-critique` (cargado en el encargo anterior) para la crítica.

## Cómo llegué aquí

Supuse que el día ya pasado es una buena señal de «ya pagó»; es una apuesta, no un dato. Supuse que D1 es el modelo que quiere el hilo de la app y lo usé en la maqueta, pero vi que no cubre compras a cuotas. Mi duda más grande: si «mes pagado sin bajar el saldo» se guarda como un pago, toca historial, horas, intereses y logros, y cada uno es una decisión. Sesgo: la arriesgada es mía y la ordenada me la dieron hecha.
