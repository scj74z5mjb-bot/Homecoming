# Noche del 6 al 7 de noviembre: lo que hice y lo que espera tu sí

## Lo que subió a beta-prueba (en orden)
- **v7.104** (06:20Z): la frase de K053 («la deuda no empieza a bajar») y las partes con céntimos que suman exacto (P074). Lista: `v7104-proba-esto.md`.
- **v7.105** (08:25Z): el fondo bajo la hoja con el teclado de iOS 26, el recorrido del PRO apenas lo prendés y el lápiz del nombre del grupo. Lista: `v7105-proba-esto.md`.
- **v7.107** (09:55Z): la hoja «¿Querés ahorrar? Acá te ayudo» y el consejo tip37. Lista: `v7107-proba-esto.md`.
- En cada una comprobé lo mismo: la app en línea es idéntica a la rama, cargan todos los archivos, las pruebas pasan con las dos letras y hubo dos revisiones aparte.
- **No comprobado en el iPhone.**

## Lo que necesita tu sí

**1. Intereses del año y «tu plan frente al mínimo» (P111 y P113).**
- Está programado y revisado. La Revisión xhigh hizo dos vueltas y `mathcheck` da 0 diferencias.
- En la beta está escondido, porque pediste ver la muestra primero.
- Muestra con la app real a 440×956: `intereses-muestra/v7107/LEEME.md`. Ahí también están tres notas de la Revisión (C3, C5 y C8).
- Con tu sí, quito una línea y sube.

**2. K038: «Pagado» de Tu mes contra «Pagos de este mes».**
- Hoy, en 1.9 % de los casos con céntimos, las dos pantallas difieren por ₡1.
- La Revisión encontró algo que cambia la pregunta. La opción que te recomendé (C2) muestra los mismos números que 6bd.4, la que retiraste. Pero la v7.105 ya tiene ese mismo margen de ₡0,50 por fila, solo que en otra fila. Ninguna versión es exacta al céntimo.
- Opciones:
  - **D.** Tu mes toma los números de la hoja (C2) y arreglo el caso de las fechas futuras (abajo, punto 4). Así todas las pantallas dicen lo mismo, pero cada fila puede llevar hasta ₡0,50 de redondeo.
  - **E.** Mostrar céntimos cuando existen. Es lo único exacto en todo, pero es un proyecto aparte: toca el motor, `mathcheck` y el diseño. Son varios días.
  - **F.** Dejarlo como está hoy.
- Recomiendo **D** ahora y **E** después de la beta.
- Detalle: `k038-medicion.md` (con la corrección arriba) y `revision/k038-revision-xhigh-2026-11-06.md`.

**3. Hallazgo nuevo, está en vivo: el reparto del mes puede pedir menos que el mínimo del banco.**
- El reparto redondea hacia abajo la parte de cada deuda. Si el mínimo es ₡67,089.25, la fila dice ₡67,089.
- Si pagás lo que dice la app, le quedan debiendo céntimos al banco y la fila sale con ✓.
- Pasa en cerca del 18 % de los casos donde los mínimos traen céntimos.
- Arreglarlo es matemática nueva, así que espera tu sí.
- Propuesta: la parte de cada deuda nunca baja de su mínimo redondeado hacia arriba, y lo que falte se toma de lo de más.

**4. Defecto en vivo: pagos con fecha futura.**
- La app no deja anotarlos. Pero pueden llegar de un archivo, de otro teléfono o de un reloj adelantado.
- Cuando llegan, Tu mes y la hoja difieren por el pago entero: hasta ₡426,248 en la muestra de la Revisión.
- ~~Propuesta: un pago con fecha después de hoy no cuenta en ninguna pantalla hasta su fecha, igual que ya hace la hoja.~~ **Corrección (13:30Z):** me equivoqué. La hoja, Hoy y el saldo sí cuentan ese pago; solo Tu mes lo deja afuera. La propuesta correcta es que Tu mes también lo cuente (opción G de la tarjeta en el hilo de App).

**5. Detalles chicos, para cuando los veás:**
- La distancia del lápiz y las notas H5, H6 y H7 están en `v7105-proba-esto.md`.
- Con un ahorro al mes de ₡0.40 (solo puede llegar de un archivo), Tu mes deja la columna vacía, y la hoja de ahorro y Ajustes dicen ₡0.

## Lo que cerré sin vos (K063, tu garantía)
- Inventario de 79 cifras visibles, cada una con la prueba que la cubre: `k063-inventario.md`. Corrí 137 cambios a propósito para ver qué pruebas fallan.
- Las 7 cifras que ninguna prueba vigilaba ya tienen prueba nueva (`k063test.py`, de otro agente). Falla con los 16 cambios a propósito y pasa con la v7.107.
- Una prueba vieja de «Intereses incluidos» estaba en rojo. Era la prueba, no la app: la diferencia visible era ₡0. Ya está arreglada.
- Encontré un error mío antes de que llegara a vos: un comentario del código salía como texto en la hoja de intereses. Esa hoja estaba escondida, así que nunca se vio. Ya está arreglado, y una prueba nueva revisa que ninguna pantalla muestre texto de código, «NaN» ni «undefined».
