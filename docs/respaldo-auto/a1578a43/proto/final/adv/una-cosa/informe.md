# Adversario del frente «una cosa»: Hoy A, Progreso B, Camino C y puerta única

Prototipo: `.claude/worktrees/union/app/index.html` (rama proto/union). Para comparar: `v751.html` (de claude/dreamy-faraday-wt46rh).
Scripts (Playwright, Chromium 1194): `explora.py`, `camino.py`, `camino2.py`, `dirigido.py`, `dirigido2.py`, `tarde.py` y `v751c.py`, todos en esta carpeta. Los JSON con lo que midieron: `explora.json`, `camino.json`, `camino2.json` y `dirigido.json`.
Escenarios: una deuda, seis deudas, todo pagado (saldos en 0), 0 pagos, pago apretado («No alcanza»; `tight` con lo básico en ₡600,000), compras a cuotas y los ejemplos `split`, `cards`, `house`, `small` y `tight`. Los anchos: 320×568 y 320×548 de noche, 375×667, 390×664, 390×844 y 414×736. No hubo errores de consola en ninguna corrida.

## BLOQUEA

### B1. Camino C: después de tocar la fila-puerta, dice «Tu plan empieza por X» y «Seguir con X», pero tu plan no empieza por X (es del prototipo)
- **Cómo reproducirlo:** `loadDemo('split')`, que guarda el plan por la más pequeña (Préstamo del celular). Abrí «Revisar mi plan» y andá al paso 4: arranca bien, con «Te sugiero empezar por Préstamo del celular», como pide 6e7 A. Tocá «Mejor empezar por Tarjeta ›». El encabezado pasa a **«Tu plan empieza por Tarjeta»** y el botón a **«Seguir con Tarjeta»**. Tu plan guardado sigue empezando por Préstamo del celular. «Seguir» le dice a la persona que no cambia nada, y al tocarlo le cambia el orden y toda la plata de Deudas.
- Lo mismo pasa con un plan nuevo (`planDone=false`): «Seguir con» algo que nunca tuviste. Pasa también con `small`, `tight`, `cards` (en inglés: «Keep going with…») y `house` («Después de…»).
- **Causa:** `wz4_mine_h` y `wz4_keep` salen cada vez que `pick !== sug`, sin mirar si lo elegido es lo que estaba guardado (`wiz.base.method` o `S.method`).
- **Captura:** `camino-split_revisar_320_dark-swap.png` y `proto-g-plan-nuevo-otra.png`.
- **Arreglo sugerido:** «Tu plan empieza por / Seguir con» solo cuando `pick` es el método que ya tenías y el plan ya estaba armado. Si no, hace falta un texto neutro («Empezar por {name}» / «Sí, por esa»), que es texto nuevo y lo aprueba Wilmer. Eso lleva una entrada nueva en I18N, en español y en inglés.

### B2. Progreso B, sin nada ganado: los dos que siguen son «Tu plan armado» y «Tus gastos en orden», y debajo dice «Tu primer sticker llega con tu primer pago» (es del prototipo)
- **Cómo reproducirlo:** el estado de alguien recién salido de la bienvenida: plan sin armar (`needsPlan()`), lo básico en 0, sin pagos ni ahorro, `S.earned=[]`. Andá a Progreso. La tarjeta muestra No. 01 «Tu plan armado» y No. 02 «Tus gastos en orden», y la frase `stk_empty` dice que el primero llega con el primer pago. Es falso: los dos que la misma tarjeta muestra se ganan sin pagar nada. El sticker del primer pago (No. 03) ni siquiera aparece.
- La frase solo sale con 0 ganados (`k.got===0`). Así que sale justo cuando lo que sigue es armar el plan o anotar lo básico, y nunca en el caso que el spec describe (0 pagos con el plan armado): ahí ya hay stickers ganados y la tarjeta no la muestra (`explora.json`, escenario `cero`).
- **Captura:** `proto-d-sticker-vacio.png`.
- En la v7.51 la frase era «llega a las 8 horas en casa» y la tarjeta era otra, así que esta contradicción es nueva.
- **Arreglo sugerido:** que la frase hable del primero de `achNext()`, o quitarla cuando ninguno de los dos que siguen es `pay1`. Si cambia el texto, decide Wilmer.

### B3. «Todo lo de este mes está pagado… Nada más que hacer hasta que te paguen el 24» cuando hay pagos que vencen antes del 24 (ya pasaba en la v7.51; el prototipo lo deja más a la vista)
- **Cómo reproducirlo:** reloj fijo el 26/10/2026, `sample()` (te pagan el 24). Pagá las tres de octubre con «Ya pagué» en Hoy. La tarjeta grande dice «₡520,000 en total. Nada más que hacer hasta que te paguen el 24.» El día de pago que sigue es el 24 de noviembre, pero Tarjeta BAC toca el 5, Préstamo Popular el 15 y Carro el 20 de noviembre: tres pagos antes de esa fecha.
- **v7.51:** el mismo texto, después de recargar (`v751-c-mes-pagado-26oct.png`; con el rótulo «Lo que sigue»). **Prototipo:** `proto-c-mes-pagado-26oct.png`. En la v7.51 la tarjeta se escondía justo después de pagar (`justPaid`). En Hoy A se queda siempre y es la tarjeta principal de la pantalla, así que la frase falsa sale más seguido.
- Lo dejo como BLOQUEA porque dice algo falso. No lo metió el prototipo.

## MENOR

### M1. Primera llegada a Hoy: la tarjeta del nombre empuja «Ya pagué» abajo de la pantalla (es del prototipo; F2, D2)
- Sin la tarjeta del nombre, «Ya pagué» se ve sin bajar en todos los escenarios y anchos que probé: a 320×568 de noche termina en 461–486 px y las pestañas empiezan en 488. Con seis deudas y un nombre largo quedan solo 2 px.
- Con la tarjeta del nombre (`nameAsked=false`), el botón termina en 690 px:
  - 320×568 y 320×548, español e inglés: no se ve ni el botón ni el monto (571 px).
  - 375×667 (iPhone SE 2/3) y 390×664 (iPhone 13 en Safari): no se ve el botón; el monto sí.
  - 390×844 y 414×736: se ve.
- Encima, el aviso «Logro nuevo» tapa el comienzo de la tarjeta del pago.
- Es solo la primera vez y «Ahora no» lo resuelve. Pero es justo la primera impresión de Hoy A («primero el pago»).
- **Capturas:** `proto-a-nombre-es-320x568-noche.png`, `proto-a-nombre-375x667.png` y `proto-a-nombre-390x664.png`.

### M2. Con un pago vencido: «Tu próximo pago … Toca pagar el 5.» el 26 del mes (el rótulo es del prototipo; que no avise del atraso ya pasaba en la v7.51)
- Reloj fijo el 26/10, `sample()` sin pagos de octubre. Hoy dice «Tu próximo pago · ₡140,000 · Tarjeta BAC · Toca pagar el 5.» y en inglés «Due on the 5th.». No dice que se pasó la fecha.
- La v7.51 decía «Lo que sigue · Vence el 5», igual de callada. Con «próximo» y «toca pagar» suena todavía más a algo por venir.
- **Captura:** `proto-h-vencido-26oct-es.png`.

### M3. Todo pagado: la tarjeta dice «Tu próximo pago / Todo lo de este mes está pagado / ₡0 en total…» (es del prototipo: el rótulo)
- Con todas las deudas en ₡0 no hay próximo pago, y Hoy no dice que ya no debés nada.
- En la v7.51 el rótulo era «Lo que sigue».
- **Captura:** `hoy-pagado_320_dark.png`.
- Cuando el mes está pagado pero quedan deudas, Hoy A tampoco dice cuál es el pago que sigue (el del mes que viene) ni cuándo toca. «Primero el pago» se queda sin el pago.

### M4. Camino C: cuando la sugerida queda arriba, la fila-puerta no dice que la otra es la tuya (es del prototipo)
- Con el plan guardado por la más cara (`split`, `S.method='avalanche'`), al revisar arranca bien: «Tu plan empieza por Tarjeta / Seguir con Tarjeta», con la sugerida en la fila-puerta.
- Si tocás la fila-puerta, arriba queda «Te sugiero… Dale, por esa» y abajo «Mejor empezar por Tarjeta ›», sin ningún «es la de tu plan». Quien solo vino a revisar pierde de vista cuál era la suya.
- **Captura:** `proto-e-revisar-aval-es-puerta.png`.

### M5. Con una deuda, la puerta de la tarjeta del pago descarga un archivo (es del prototipo)
- «Recordármelo en el calendario ›» tiene la misma forma que las puertas «a más información» (F4: «dice qué hay detrás»), pero no abre nada: descarga un `.ics`.
- A 320 se parte en dos líneas y mide 58 px; las otras puertas miden 44.
- **Captura:** `hoy-una_320_dark.png`.

## Lo que intenté romper y aguantó
- **Las puertas:** las toqué todas en Hoy y en Progreso, en los 7 escenarios, a 320 de noche y a 390 de día. Todas abren su hoja o, la del calendario, descargan. Ninguna lleva a nada vacío. La de recorrido no la toqué (la cubre `tourtest`).
- **Mismo estilo:** las puertas de Hoy, Progreso, Deudas, Tu plata y el paso 4 tienen la misma letra (17 px, 600), el mismo color y 44 px de alto. La de «Cuánto del camino llevás», con su porcentaje, mide 46.
- **6e7 A:** al revisar arranca el camino que ya tenías (`split` y `cards` con `snowball` guardado, `split` con `avalanche` guardado). Recargar en el paso 4, o ir atrás y adelante, conserva lo elegido.
- **Pasos que no salen:** con una deuda, y con una tarjeta más cuatro compras a cuotas, el paso 4 no sale (6g y 6l D1). Con todo en cero sale «no hay plan que armar», con «Atrás».
- **El botón del paso 4:** «Dale» o «Seguir con…» se ve sin bajar a 320×568 en todos los casos, también con nombres largos y en inglés.
- **La regla de 40 horas en plata:** coincide entre el paso 4 y la hoja «¿Cuál me conviene?» (₡335,280 = 40 × ₡8,382; ₡208k con el ejemplo `split`).
- **Números iguales entre pantallas:** «No alcanza por ₡193,000» dice lo mismo en Hoy, en su hoja y en Tu plata. Las horas a casa de Hoy y del tarrito coinciden (58, 148 y 100 h). El monto del pago de Hoy coincide con la hoja del mes.
- **Progreso B:** con todo ganado salen los tres últimos (24, 25 y 26). Con solo las sorpresas pendientes también salen los tres últimos, sin mostrar sorpresas. Con 0 pagos, «Tu primer pago anotado empieza el historial.» y sin puerta «Ver los N pagos».
- **Bordes:** a 320 no hay nada desbordado ni letra de menos de 14 px en Hoy.

## Cómo llegué aquí
- **Supuestos:** que alguien recién salido de la bienvenida tiene el plan sin armar y lo básico en 0 (B2). Lo deduje de `ACH` (`plan` = `!needsPlan()`, `ess` = `S.essentials>0`); no recorrí la bienvenida con clics. Los estados los armé con `evaluate`, no tocando todo a mano. Los pagos de B3 sí los hice con «Ya pagué».
- **Lo que pesé más:** lo que dice algo falso con la plata o el plan de la persona (B1, B3), por encima de lo visual.
- **Dudas:** B1 se puede leer como «tu plan» = el que estás armando. Aun así, «Seguir con» contradice 6l («Seguir con {el tuyo}»). Dejé M1 como MENOR porque es solo la primera vez. Sesgo posible: al buscar fallas, tiendo a subir la gravedad.
- **Skills:** no cargué ninguno. Ninguno de la lista sirve para pruebas con Playwright ni para un informe en archivo; el entregable es este .md que pidió el orquestador.
