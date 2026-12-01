## Qué es

El mismo viaje de «por paradas» (6 pasos, 5 paradas, sale solo, vuelve a Hoy, el «?» de cada pestaña abre su detalle) con otra forma:

- **No hay tarjeta flotante.** `#tour` es una franja fija, 8 px encima de la barra de abajo: título, la frase, «Saltar» y «Siguiente» (44 px de alto) y, pegado a la barra, el riel. La franja no se mueve, no se apaga y no cambia de lado entre pasos: cambia el texto.
- **Los cinco lugares de la barra son las paradas.** El riel pone un punto encima de cada lugar y los une con la línea del camino (lleno y tramo seguido: ya pasaste; grande con aro: estás aquí; hueco y tramo punteado: falta). Las palabras del riel son las de la barra misma: ya no es un dibujo sin palabras.
- **La barra queda a la vista**, encima de lo oscuro, con el fondo liso que la app ya usa cuando no hay transparencia (`--cr-glass-solid`). **Tocar el lugar que sigue avanza**; tocar cualquier otro lugar no hace nada (la franja se sacude, igual que al tocar lo oscuro). «Saltar» y «Siguiente» siguen ahí para el teclado y el lector de pantalla.
- **Lo iluminado queda siempre arriba de la franja.** La cuenta de la app (`tourGeo`, `tourFit`, `tourLay`) se hace con el borde de arriba de la franja como piso: si lo iluminado no cabe entero ahí, la página lo sube al tope; si ni así cabe, la app lo corta entre dos filas, como ya hace hoy.
- **Paso «Anotar»:** lo iluminado es el botón de la barra, con un aro del color del marco de la ventana (`--cta`). La página entera queda oscura y no hay tarjeta encima del plan.
- **Parada 5 con dos pasos:** el riel lleva un punto por paso; encima de «Progreso» hay dos puntos juntos y la línea avanza del uno al otro.
- **Cambio de pestaña:** la ventana se apaga de una vez, la pestaña cambia a oscuras (oscuro parejo en toda la pantalla), la página va de una vez a su lugar y el paso se enciende. La capa ya no espera el apagado (120 ms) ni el fundido de pestaña (260 ms).
- Con «reducir movimiento» nada se mueve: la pestaña y el paso cambian en el mismo toque.
- Sin texto nuevo fuera de las tres frases que ya estaban por votar (en el viaje sale una: `rec_an_b`). Sin colores nuevos: `--cr-indigo` (riel), `--cta` (aro), `--cr-glass-solid` (barra) y el oscuro de la capa de la app. Sin dibujos: línea y puntos.

<!-- corte -->

## Defectos de «por paradas» que esta propuesta ataca

| Defecto de «por paradas» | En la barra | De dónde sale el dato |
|---|---|---|
| Cambiar de pestaña tarda 0,8 a 1,4 s (la capa agregaba unos 450 ms) | la capa agrega entre 35 y 105 ms en la última corrida (hasta 379 ms en la más lenta de cuatro); los tres cambios quedan encendidos en 600 ms o menos en 3 de 4 corridas (en la otra, uno tardó 693 ms) | tabla «Movimiento» |
| Deudas → Tu plata era el más lento (la app movía la página 14 px en 550 ms) | la página va de una vez a su lugar, a oscuras, antes del paso: la app ya no tiene que moverla | tabla «Movimiento» |
| En el paso «Anotar» la tarjeta tapaba parte del plan | no hay tarjeta: la franja está donde siempre, lo iluminado es el botón de la barra (aro) y la página queda oscura entera | `capturas/barra-base-viaje-3-440-dia.png` |
| La parada 5 tiene dos pasos y la línea no avanzaba | un punto por paso: dos puntos encima de «Progreso», la línea pasa del uno al otro | `capturas/barra-base-viaje-5-440-dia.png` y `-6-` |
| La línea era un dibujo sin palabras y repetía el orden de la barra | el riel va pegado a la barra: las palabras son las de la barra | regla «parada-sobre-su-lugar» |

No se atacan (son de la app o del viaje, igual que en «por paradas»): el gancho «Tu deuda, en horas de trabajo» no abre el viaje; tocar lo iluminado fuera de Hoy deja el viaje a medias hasta la próxima apertura (leído en el código, no medido); a 320 × 568 el camino de Deudas no cabe en la ventana (se ven 2 de 3 paradas; está en `CORTES`).

## Defectos que quedan en esta propuesta

1. **La frase queda lejos de lo iluminado.** La app pega la tarjeta a lo iluminado (spec 6l A, F2); aquí la franja va siempre abajo y lo iluminado casi siempre arriba: en un teléfono alto hay que bajar la vista media pantalla. Es el precio de que la franja no se mueva. No probado con personas.
2. **La barra se ve viva pero solo un lugar responde.** Tocar un lugar que no es el que sigue no hace nada (la franja se sacude). Puede sentirse como que la app se pegó. No probado con personas.
3. **La franja no es delgada**: ver la tabla de alto. Los botones (44 px) y el riel (20 px) son fijos.
4. **El aro de «Anotar» queda a menos de 8 px de lo que lleva adentro**: 6 px de la palabra a cada lado, 4 px por abajo y 4 px del dibujo por arriba (`aro.js`, a 320 y a 440; en inglés, 8,9 px a los lados). Es un aro por dentro del botón; la barra no tiene más aire. El marco de la ventana de la app usa 9 px, que aquí no caben.
5. **Dos puntos juntos encima de «Progreso»**: no se probó que se entienda como «aquí hay dos pasos».
6. **El texto de la franja cambia de golpe** entre pasos (no se funde). Con «reducir movimiento» es lo que se pide; con movimiento se ve seco.
7. **Al cambiar de pestaña la pantalla queda oscura pareja un momento** (menos de 0,5 s): ya no se ve la pestaña entrar con su fundido.
8. El riel se vuelve a dibujar si cambia el ancho de la pantalla (girar el teléfono): escrito, no probado.
9. **En los 8 px entre la franja y la barra se ve la página de atrás**, oscura; si ahí cae algo de color (un sticker de «Tu lista», de noche) se nota como una rayita (`capturas/barra-base-viaje-5-440-noche.png`).

## Para construcción (es de la app, no de una capa)

- La capa envuelve desde afuera `tourGeo`, `tourFit`, `tourLay` (vía `tourGeo`) y `tourFd`, y sujeta la franja con `!important`. En la app tiene que ser un modo propio de `tourLay` («tarjeta fija sobre las pestañas»), no un parche.
- Lo que sigue tardando en cada paso es de la app (`tourViaje`): apagar la ventana 120 ms y encenderla 200 ms. Con la franja fija ya no hace falta apagar para viajar: se podría encender directo.
- El viaje de página de 550 ms fijo (`TMV`), aunque sean 14 px: la capa lo esquiva moviendo la página antes; en la app debería durar según la distancia.
- Los toques en la barra durante el viaje los ataja la capa en la fase de captura; en la app van en el manejador de la barra. Igual la barra encima de lo oscuro (`z-index`) y su fondo liso mientras dura el viaje.
- Si un paso tiene `tap` (tocar lo iluminado) y está fuera de Hoy, `tourBack` no retoma el viaje: sigue igual que en «por paradas».

## No probado

- **iPhone ni Safari**: nada. Todo en Chromium (Playwright).
- El hueco de abajo del iPhone (`env(safe-area-inset-bottom)`): la franja se pone según dónde quedó la barra, pero no se midió con ese hueco.
- El teclado y el lector de pantalla sobre la barra durante el viaje (los botones de la barra quedan alcanzables; «Enter» sobre un lugar hace lo mismo que el toque: escrito, no probado).
- Un dedo de verdad sobre la barra (se midió con clics en el centro de cada lugar).
- Girar el teléfono a la mitad del viaje y teléfono acostado.
- Con personas: nada. No se sabe si se entiende tocar la barra para seguir, ni si se lee bien la frase abajo y lo iluminado arriba.
- Los casos que no son «base», en anchos intermedios (se midieron a 320 y 440).
- Hoy y Progreso con sus propuestas nuevas.

## Un tropiezo de la medición

A las 10:24Z corrí `cuadros.js` unos 40 segundos mientras todavía terminaba `medir.js` (dos navegadores a la vez; el encargo pide uno). La medición completa terminó bien (todo pasa) y la corrida de movimiento que se cruzó quedó anotada en `datos/cuadros-corridas-en-la-barra.json` (10:25:01Z); las dos de después corrieron solas.

Otro: al final comprobé las dos primeras propuestas con la capa final en la matriz corta (`node medir.js --rapido`, 8 combinaciones: todo pasa; no se repitió su matriz completa de 80). Esa corrida pisó `datos/contraste.json` (el detalle del contraste de la corrida completa de las dos primeras; los «X de Y» de `medir.json` no se tocaron). Ya está arreglado: la matriz corta escribe `contraste-rapido.json`.

## Crítica

- **Queda mejor que «por paradas» con nombre.** No se mueve, nunca tapa lo iluminado, los cambios de pestaña bajan de 0,8–1,4 s a 0,4–0,5 s (0,7 s en la corrida más lenta de cuatro), y las palabras del riel son las de la barra (ya no hace falta la variante con nombre).
- **Lo que pierde:** la frase queda lejos de lo iluminado (arriba la ventana, abajo el texto) y la barra parece viva cuando solo un lugar responde. Las dos cosas se resuelven o se caen probando con 5 personas; sin esa prueba no la daría por ganadora.
- **Cuesta más construirla:** pide un modo nuevo en la colocación del recorrido de la app (hoy es un parche por fuera con cuatro funciones envueltas). «Por paradas» con nombre casi no toca la app.
