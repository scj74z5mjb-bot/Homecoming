# Muestra: intereses del año y lo que te ahorrás con tu plan (spec 6bf)

Es una maqueta, no la función. Nada de esto está en la app ni en git. Se armó sobre una copia de la app (v7.106 de trabajo) con los «Datos de ejemplo» y el reloj fijo en el 6 de noviembre de 2026. La fila y la hoja se meten con Playwright usando las mismas piezas de la app: la fila de «Tus logros», el número grande con el rótulo debajo (como el Historial de pagos, 6bb.3), las filas con raya (6ba.9) y el título de sección del historial de una deuda. Sin cajitas.

**No comprobado en el iPhone.** Las fotos salen de Chromium con la letra del contenedor (Inter), no con la de Apple.

## Las fotos
- `progreso-440-dia.jpg`, `progreso-440-noche.jpg`: Progreso. La fila nueva «Intereses en 2026 › ₡331,949» va justo debajo de la tarjeta «Historial de pagos» y arriba de «¿Cómo funciona esta pantalla?». Tiene el mismo estilo que «Tus logros».
- `progreso-440-en.jpg`: lo mismo en inglés («Interest in 2026»).
- `progreso-320-dia.jpg`: a 320 la fila va en dos renglones («Intereses / en 2026»). «en» y «2026» van pegados para que el año no quede solo.
- `hoja-440-dia.jpg`, `hoja-440-noche.jpg`: la hoja «Lo que pagaste en intereses». Arriba, el total del año en grande con «en intereses este año, de lo que anotaste» debajo. Después, una fila por deuda. Después, «Lo que te ahorrás con tu plan»: el ahorro en grande con «menos en intereses que pagando solo el mínimo» debajo, y las filas «Con tu plan», «Solo el mínimo» y «Terminás». Al final, la nota en gris.
- `hoja-320-dia.jpg` (y `-completa`), `hoja-320-noche.jpg` (y `-completa`): la misma hoja a 320. Es más alta que la pantalla; la «completa» muestra todo de un solo.
- `hoja-440-en.jpg`, `hoja-320-en.jpg` (y `-completa`): la hoja en inglés.
- `borde-no-termina.jpg` (y `-320`): con solo el mínimo, una deuda no termina. En vez del ahorro va la frase «Con solo el mínimo, Tarjeta Davivienda no termina: los intereses le ganan al pago.» No se muestran las filas de la comparación.
- `borde-sin-pagos.jpg` (y `-320`, `-320-completa`): no hay pagos anotados este año. Arriba, ₡0 con «Todavía no anotaste pagos este año.», sin filas por deuda. La parte del ahorro sigue igual, porque sale de las deudas de hoy y no de los pagos.

## De dónde salen los números
Todos salen de `numeros.json`, la cuenta aparte de `pruebas/v7106intereses_ref.py` (otro agente, escrita solo desde el spec). Yo no calculé ninguno ni los saqué de la app.
- Caso «ejemplo» (los Datos de ejemplo): este año ₡331,949 (Tarjeta ₡47,705, Préstamo Popular ₡195,044, Carro ₡89,200). Con tu plan ₡4,125,247 en 41 meses; solo el mínimo ₡6,465,262 en 63 meses; te ahorrás ₡2,340,015.
- `borde-no-termina` usa el caso «minimo_no_termina» entero: este año ₡30,000, una fila (Tarjeta Davivienda ₡30,000) y la frase con ese nombre.
- `borde-sin-pagos` es el ejemplo con ₡0 arriba (como si los pagos fueran de otro año). La parte del ahorro es la del ejemplo.
- Los montos van con `money()` de la app, nada más para el formato.

## Lo que cambié del encargo y hay que decidir
- **«Terminás» va con cuánto falta, no con mes y año.** `numeros.json` trae meses (41 y 63), no fechas. Pasar meses a fecha depende de si el pago de este mes ya cuenta, y eso no lo quise adivinar. Por eso dice «en 3 años y 5 meses» y «en 5 años y 3 meses», con la misma función de «Tu lista» (`tlIn`). Si preferís mes y año, la app lo puede calcular al construir.
- **«Terminás» lleva sus dos líneas debajo** («Con tu plan … / Solo el mínimo …»). Probé las dos fechas a la derecha del rótulo y a 320 en inglés se partía todo.
- **En inglés a 320**, «in 3 years and 5 months» va en dos renglones, alineado a la derecha. No se sale de la hoja.
- **El título de la hoja** va en dos renglones en la barra de arriba a 320 («Lo que pagaste en / intereses»).
- **Sin terminar con el mínimo**, el título «Lo que te ahorrás con tu plan» queda arriba de una frase que dice que no hay ahorro que mostrar. Se puede cambiar el título en ese caso. La nota «Desde hoy hasta terminar…» también queda; se puede quitar ahí.
- **El ahorro de ₡0** (6bf.2: «el plan paga lo mismo que el mínimo») no tiene texto en el encargo y no se muestra aquí.

## Medidas (Chromium, letra del contenedor)
- Nada se sale a 320 ni a 440: `scrollWidth` = `clientWidth` en la página (320/320, 440/440), en la hoja (320/320, 440/440) y en su contenido (276/276, 396/396), de día, de noche, en español y en inglés, y en los dos bordes.
- Ningún elemento de la hoja pasa del borde derecho del contenido. El guion lo revisa elemento por elemento, y sí lo atrapó en una versión anterior (inglés a 320: «in 5 years and 3 months» llegaba a 339 px en una hoja de 320).
- Entre el rótulo y el número de cada fila hay al menos 12 px (lo más justo: inglés a 320, en «Terminás»).
- En Progreso, la fila queda a 18 px de la tarjeta, como «Tus logros», y «¿Cómo funciona esta pantalla?» a 6 px debajo, como antes.
- Sin errores de consola.

## Cómo se repite
`guion/muestra.py` (con `guion/num.json`, los números copiados de `numeros.json`). Lo que midió está en `guion/res.json`.
