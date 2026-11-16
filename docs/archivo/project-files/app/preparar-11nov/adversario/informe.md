# Adversario · v7.114 (proto/v7114-c1, 5ff75371) contra v7.113

Fecha: 11 nov 2026. No se cambió la app ni el repo. Worktree: `/tmp/claude-0/wadv`. Guiones y capturas: `/tmp/claude-0/adv/`.
Cómo se probó: Chromium 1243 con Playwright, reloj fijo, clics de verdad, estado leído de la pantalla. Todo es Chromium: **no comprobado en iPhone**.

## Resumen

- Fallas altas (cifra mal o se pierde algo): **ninguna encontrada**.
- Fallas medias: **2**.
- Fallas bajas: **3**.
- Errores de consola en todo lo corrido: **0**.

## Fallas medias

### M-1 · Después de «No se pudo guardar» sale un aviso de éxito: «¡Ya tenés una semana de lo básico guardada!»

- **Estado:** lo básico ₡400,000 (una semana = ₡92,308), ahorro ₡50,000, plan armado. `localStorage.setItem` lanza `QuotaExceededError`.
- **Pasos:** Progreso › «Agregué» › 60,000 › «Guardar».
- **Qué dice la app:** a los 0,06 s «No se pudo guardar en este teléfono.»; a los 2,8 s «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.» En inglés igual («You have one week of essentials saved! Next step: one month.»). En el teléfono quedó ₡50,000; la pantalla dice ₡110,000.
- **También** con 1,200,000 (mismo aviso a los 2,8 s). Pasa con y sin «reducir movimiento».
- **Spec 6bq.1:** «Cuando `save()` no puede escribir, sale el aviso «No se pudo guardar en este teléfono.» y NO sale el aviso de éxito de esa acción […] Vale para todo lo que se anota.»
- **Causa (leída en el código):** en `fund-save` el aviso `fund_week_toast` va en un `setTimeout` de 2,800 ms; la ventana que calla avisos dura 1,500 ms y este no es un logro.
- **Capturas:** `/tmp/claude-0/adv/F1_fund_es_a.png`, `/tmp/claude-0/adv/F1_fund_es_b.png`, `/tmp/claude-0/adv/F1_fund_en_b.png`.
- **Las otras 17 acciones que probé no fallan** (lista abajo).

### M-2 · Deshacer un adelanto deja ganado el logro «Dos meses al día»

- **Estado:** `/tmp/claude-0/adv/st_n1.json`. Tres deudas, día de pago 30, noviembre pagado, y el 30 nov se adelantaron los tres pagos de diciembre desde «¿Ya pagaste?» › «Sí».
- **Pasos:** abrir el 1 dic (sale «Logro nuevo: Dos meses al día») › Progreso › Historial de pagos › «Deshacer el último pago» › «Deshacer».
- **Qué dice la app:** la racha baja a 1 mes, pero el logro sigue ganado. El álbum muestra «Dos meses al día» ganado y al lado «Tres meses al día · 1 de 3 meses».
- **Control:** el mismo estado sin adelantos, pagando los tres el 1 dic y deshaciendo uno: el logro se quita (el pago lo trae en `gave`).
- **Spec 6bo.7 regla 8:** adelantar «deja el 1 […] los mismos […] logros» que anotarlo el 1. **6bo.6 punto 8:** «“Deshacer” de cada pago es el de siempre.»
- **Causa:** el logro se gana al abrir la app el día 1, no al anotar; el adelanto guardó `gave: []` el 30 nov, y «Deshacer» solo quita lo que está en `gave`.
- **Alcance:** solo «Al día» (`ontime1` a `ontime12`) y solo si se deshace un adelanto desde el día 1. Ninguna cifra de plata cambia.

## Fallas bajas

### B-1 · Un logro que aparece justo antes de abrir una hoja se queda encima de ella 4 s

- **Estado:** `st_n1.json`, 1 dic, 320 × 568. Abrir «Cuánto del camino llevás» antes de que salga el logro, cerrarla, y abrir «Ver tus intereses» entre 0,33 y 0,45 s después.
- **Qué pasa:** «Logro nuevo: Dos meses al día» tapa «Con tu plan te ahorrás…» y su monto. Con 0,05–0,25 s y con 0,6 s no pasa.
- **Spec 6bq.3:** «Al abrir una hoja o una confirmación, el aviso que esté a la vista se va.»
- **Causa:** `toastAway()` deja el aviso si tiene menos de 300 ms («uno de la misma acción»). El logro en fila sale 350 ms después de cerrar una hoja, y no es de la acción siguiente.
- **Captura:** `/tmp/claude-0/adv/S3_330.png`.

### B-2 · «Pago anotado» tapa una fila de «Pagos hasta el…» a 320 px

- **Estado:** tres filas en la hoja de «Sí», 320 × 568. Anotar una fila.
- **Qué pasa:** al volver a la hoja, el aviso tapa la fecha y «Por pagar» de la tercera fila durante 2,6 s. El botón «Ya pagué» queda libre.
- **Viene de antes** en «Pagos de este mes» (v7.113 hace lo mismo). 6bq.3 habla de abrir una hoja, no de un aviso que llega con la hoja ya abierta. Lo reporto por si se quiere tratar igual.
- **Captura:** `/tmp/claude-0/adv/L_320_light_es_tras.png`.

### B-3 · El aviso del logro tapa «Sí» y «Recordame» de la tarjeta a 440 × 956

- **Estado:** recorrido real (bienvenida el 11 nov con día de pago 15, plan con Visa y Carro). El 15 nov, «Ya pagué» de Carro: aparece la tarjeta y, 3 s después, «Logro nuevo: Primer pago anotado» cae justo sobre los dos botones.
- **Qué pasa:** 4 s sin ver los botones. Se pueden tocar igual (el aviso no recibe toques).
- **Captura:** `/tmp/claude-0/adv/j2_card.png`.

## Viene de antes (no es de la v7.114; lo anoto porque se ve en la tarjeta nueva)

- Con «Faltan de anotar» (bienvenida ₡850,000, se anotan ₡800,000): al pagar su fila de ₡3,529, su mínimo baja a ₡3,350 y la fila de Visa sube de ₡35,000 a ₡35,179. La tarjeta «¿Ya pagaste?» decía ₡35,000 y la hoja pasa a ₡35,179. Deudas dice «Suman ₡78,708: más que tu pago del mes (₡78,529)». La v7.113 da los mismos números en «Pagos de este mes».
- En una fila de diciembre adelantada el 15 nov, la lista del 1 dic dice «pagado el 15» (es 15 de noviembre). El spec lo acepta para una deuda quitada (6bo.7, bajo la tabla); para las demás no lo dice.

## Lo que probé sin encontrar nada

**1. Recorridos de una persona** (bienvenida › Armá tu plan › tarjeta › «Sí» › anotar › adelanto › recargar › día 1), a 440 × 956 y 320 × 568, día y noche, ES y EN (4 combinaciones en ES y 2 en EN con el idioma cambiado en la bienvenida):
- Nada fuera de pantalla en unas 27 pantallas por recorrido. Sin `NaN`, `undefined`, `₡-0`.
- La tarjeta no sale el día de pago si quedó una fila atrás (Carro del 5): cumple 6bo.2 regla 4.
- Recargar después de «Sí»: la tarjeta no vuelve ese día (6bo.2 regla 10).
- Adelantar no mueve «Terminás» ni la lista ese día (16 meses antes y después; 15 el día 1): 6bo.7 regla 9.
- Adelanto a medias (₡20,000 de ₡40,000) y en dos partes; adelanto de más (₡100,000 con fila de ₡45,000); préstamo con póliza; cambio de año (30 dic › enero); febrero con dos filas de la misma deuda: cifras coherentes.
- Deshacer tres adelantos el mismo día y el día 1: saldos de vuelta.
- Respaldo y restaurar con adelantos: `mes` se conserva; CSV por fecha.

**2. Adelantar contra pagar el día 1** (6bo.7 regla 8): 16 estados al azar (1 a 3 deudas, tarjeta, préstamo con póliza, cuotas, «Faltan de anotar», céntimos, colones y dólares, bola de nieve y avalancha, día de pago 1 a 31, nov, dic y ene). 10 con tarjeta (6 sin ella, por las fechas): las 4 pestañas y «Pagos de este mes» iguales. Única diferencia: «Intereses en {año}» en el cambio de año (ya está en el spec, regla 6).

**3. La cuenta de la tarjeta no ensucia lo demás:** 8 estados con y sin tarjeta; Hoy, Deudas, Tu plata, Progreso y 6 hojas iguales.

**4. Colores:** 7 y 13 deudas (la 13.ª repite el primero); quitar y agregar (toma el color libre); elegir y salir sin «Listo» (no cambia, y al reabrir marca el guardado); archivo de la v7.113 con 13 deudas; `color` 12, −1, 2.5, «"3"» y `null` (se reponen; el archivo entra); «Borrar todo»; hoja de color a 320 de noche.

**5. Aguinaldo:** orden de pasos el 31 oct, 1 nov, 20 dic y 21 dic con «no cubre», «sin plan», los dos, sin deudas, aguinaldo anotado y de otro año: cumple 6bn.8 b. El ejemplo de 6bn.9 da ₡300,000 / ₡94,500 / ₡205,500 y, con «A tu ahorro», ₡415,500 / ₡94,500 / ₡90,000, «Podés ahorrar ₡115,500»; ES a 440 y EN a 320 de noche.

**6. «No se pudo guardar»:** además de M-1, 17 acciones solo muestran ese aviso y ningún logro: Ya pagué, pago extra, pago extra que salda, usar ahorro, gasto del año, «Ya lo pagué», lo básico, cambiar mi pago, deuda nueva, color, aguinaldo, deshacer, «Recordame», pago desde la hoja de «Sí», terminar Armá tu plan, anotar a mano, tema. Al terminar la bienvenida el aviso sale después del recorrido. El control con guardado bueno da el aviso de siempre.

**7. Atrás, adelante y recargar** con la hoja de «Sí», «Ya pagué» dentro de ella, color, aguinaldo («¿Salir sin guardar?»), y una confirmación abierta (atrás, Escape, tocar afuera): vuelve a donde toca y la app no queda trabada.

**8. Cifras entre pantallas:** «Lo que te queda» igual en Hoy y Tu plata en cada estado (₡362,500; ₡307,500 tras el adelanto de más). v7.113 contra v7.114 en 8 estados × 4 fechas: los números nuevos son solo los de la lista de Deudas (tasa y mínimo, M1).

**9. Otros:** «¿Te pagan el 30?» con PRO en Hoy y Tu plata; quitar todas las deudas (Hoy sin «Tu próximo pago», 6bq.2); recorrido de las 4 pestañas en 3 estados a 320 y 440 (ningún paso apunta a algo quitado).

## Lo que no probé

- iPhone real, Safari, app instalada.
- Dos teléfonos (respaldo apagado en la beta).
- Las dos letras: solo la del contenedor.
- La variante del azar con filas de este mes sin pagar no llegó a generar adelantos (día de pago muy temprano): no cuenta como prueba.

## Cómo llegué aquí

- **Supuse** que el estado escrito a mano tiene la forma que guarda la app; lo comprobé con un recorrido hecho solo con clics y copié de ahí.
- **Pesé más** lo que cruza piezas nuevas (adelanto con deshacer, aviso de no guardar con avisos tardíos) que repetir las pruebas del repo.
- **Dudas:** M-2 puede verse como baja (no toca plata). B-2 y B-3 son de 2,6 a 4 s.
- **Sesgo:** busqué donde el código tenía temporizadores y excepciones; puede haber fallas de dibujo que no miré foto por foto (vi 8 capturas de unas 90).
- **Skills:** no cargué ninguno; el encargo era probar, no un entregable de diseño.

---
