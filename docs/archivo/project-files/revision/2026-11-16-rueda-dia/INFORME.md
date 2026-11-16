# Revisión de dos arreglos de la rueda del día de pago

16 nov 2026. Pedido de Wil por la directora (04:42Z). Solo lectura. Rama `claude/project-thread-lni42k`:
- **21ce6660:** cambiar el tema en Armá tu plan ya no borra el día, y cambiar el día en una hoja cuenta como cambio.
- **802c4f5d:** «Cambiar» lleva el foco a la lista del día.

## Arreglo 1 (21ce6660)

**La prueba nueva puede fallar.** Los 2 casos nuevos de `pruebas/v8/rueda.cjs` fallan con la versión de antes (fa6644be) y pasan con la de ahora:
- con fa6644be, a 390 de día y de noche: 22 de 26. Fallan «al redibujar sigue el 30» (sale vacío) y «Ajustes: con otro día, sí»;
- con 802c4f5d, a 320, 390 y 440: 78 de 78.


**Por el camino real también.** Probé el cambio de tema como pasa en el teléfono: tema «Automático» y el teléfono pasa a oscuro (guion `real.cjs`, a 390). En Armá tu plan, con la versión de antes el día 30 se borra y Armá tu plan lee 0. Con la de ahora sigue el 30 y Armá tu plan lee 30. La prueba sale con 1 antes y con 0 ahora.

**Nota menor:** el comentario del código dice que el día también se perdía en la bienvenida. No es así: con la versión de antes, la bienvenida ya guardaba el 15 al cambiar el tema. El arreglo no le hace daño.

**«¿Salir sin guardar?» ya funcionaba con un toque real.** Con la versión de antes, tocar la lista y elegir otro día ya contaba como cambio, en Ajustes y en la hoja de una deuda (guion `sucio.cjs`, con foco, como en el teléfono). Lo que agrega la capa en `shTyped` sirve cuando el valor cambia sin foco y en la pila de hojas. El caso 6 de `rueda.cjs` prueba la función, no lo que ve la persona. No hace daño.

## Arreglo 2 (802c4f5d)

**La prueba puede fallar.** `pruebas/v751/en-10-t1.py`:
- con 59231e16 (antes del arreglo) falla: el foco queda en la hoja, no en `sPay`;
- con 802c4f5d pasa, sin errores de consola.

El único «Cambiar» que lleva a un día es el de Ajustes (`sPay`). Ningún «Cambiar» lleva a `dDue` ni a `wDue`. El campo viejo le pasa `focus` y `scrollIntoView` a la lista; nada más del campo viejo se usa a los 300 ms.

**No comprobado en iPhone:** en Safari, el foco que llega a los 300 ms no abre la rueda sola. Así era también con el campo de antes y el teclado.

Los cambios a `v760test.py` y `v760b.py` están bien: escribir «1234» en una lista no se puede, y la prueba nueva pide los 31 días.

## El seguro del doble clic (0,7 s)

**Que frene la misma acción en otra deuda está bien.** Cada botón de guardar vive solo en su hoja, con su deuda. Para llegar al mismo botón de otra deuda hay que cerrar la hoja (400 ms, en los que la regla 1 ya frena) y abrir otra. Si se frena, la persona toca otra vez y entra. Separar por deuda no gana nada. `dobleclic.cjs`: 17 de 17, y con MUTANTE=1, 13 de 17.

**Hueco real (no viene de estos dos arreglos): el segundo clic contesta la pregunta del pago a medias.** Guion `medias.cjs`, demo, a 390. Se anota ₡55,500 a una deuda con ₡140,000 en el plan:

| | Pagos nuevos | «¿Pagaste todo lo de … este mes?» |
|---|---|---|
| Un clic (control) | 0 | abierta |
| Doble clic | 1 | se cerró sola |
| Dos toques a 100 ms | 1 | se cerró sola |

Después del primer clic, en el mismo lugar del botón queda «No, me falta pagar» (`pay-all`, fuera del seguro). La respuesta que se cuela es la prudente: el pago se anota y el resto sigue pendiente. Igual, la persona no vio la pregunta. No lo probé en la v7.115 ni en otros anchos.

Arreglo posible, sin texto nuevo y sin cambiar cifras: que el seguro frene también `pay-all` hasta 0,7 s después de `pay-confirm`. Lo decide Wil.

## Veredicto

Los dos arreglos están bien. Cada uno trae una prueba que falla sin él y pasa con él. La regla de 0,7 s por acción está bien. Aparte queda el hueco del pago a medias.

## Cómo llegué aquí

Leí los dos commits, la capa 29 y lo que tocan en la app (`keepView`, `shTyped`, `shDirty`, `openSheet`). Corrí las pruebas del constructor contra la versión de antes de cada arreglo. Escribí tres guiones propios (`real.cjs`, `sucio.cjs`, `medias.cjs`), que están en esta carpeta. Todo en Chromium; nada en iPhone. Sin revisión independiente, porque el uso va en 97 %. El código revisado es el mismo que la punta de la rama (8100dddc no cambia `app/` ni `v8/js/`).
