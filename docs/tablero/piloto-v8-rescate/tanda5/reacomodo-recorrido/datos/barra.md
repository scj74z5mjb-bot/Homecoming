
# Tercera propuesta: «El recorrido en la barra» (`data-reac="recorrido-en-la-barra"`)

Agregada después de las dos de arriba, que no se tocaron (su medición completa es la de arriba; la capa solo ganó código que corre con este valor). Empezada el Sat Nov 14 09:42:56 UTC 2026; última medición completa terminada el Sat Nov 14 10:25:15 UTC 2026.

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


## El viaje, paso a paso (ejemplo «base», 440 × 956, de día)

| Paso | Lugar de la barra | Pantalla de atrás | Qué ilumina | Título | Frase | Palabras ES | Alto de la franja (px) | Alto de la tarjeta de «por paradas» (px) |
|---|---|---|---|---|---|---|---|---|
| 1 | Hoy | Hoy | `#view .focus-card` | Cuando pagués, tocá aquí | La app no ve tu banco. Así baja tu deuda aquí. | 15 | 160 | 198 |
| 2 | Deudas | Deudas | `#view .rc-ruta` | A cuál le toca primero | Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | 17 | 184 | 224 |
| 3 | Anotar | Deudas | el botón «Anotar» de la barra (aro; la página entera queda oscura) | Anotar | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. **(frase nueva, por votar)** | 12 | 184 | 224 |
| 4 | Tu plata | Tu plata | `#view .cr-franja` | Lo que te queda | Lo que te llega, menos lo que sale, es lo que te queda. | 17 | 184 | 224 |
| 5 | Progreso | Progreso | `#jarHero` | Tus horas | Las horas que traés de vuelta a casa. Cada logro trae un sticker. | 15 | 184 | 224 |
| 6 | Progreso | Progreso | `#intCard` | Tus intereses | Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | 16 | 184 | 224 |

## Palabras y toques de una persona nueva

| | Pasos | Palabras ES | Palabras EN | Toques en «Siguiente»/«Listo» | Cambios de pestaña a mano |
|---|---|---|---|---|---|
| v8 de hoy (los cuatro recorridos, de la tabla de arriba) | 14 | 261 | 259 | 14 | 3 |
| «por paradas» | 6 | 92 | (arriba) | 6 | 0 |
| «en la barra» | 6 | 92 | 96 | 6 | 0 |

Las frases son las mismas del viaje de «por paradas» (una sola nueva, `rec_an_b`, sin aprobar). En la barra se puede avanzar también tocando el lugar que sigue: 4 de los 6 toques pueden ser en la barra (los pasos 2, 3, 4 y 5); el paso 6 y «Listo» van con el botón.

## Largo: el alto de la franja contra el de la tarjeta (ejemplo «base», de día; px)

| Pantalla | «por paradas»: tarjeta, alto medio · máximo | «en la barra»: franja, alto medio · máximo |
|---|---|---|
| 440 × 956 | 220 · 224 | 180 · 184 |
| 390 × 844 | 224 · 224 | 184 · 184 |
| 320 × 568 | 211 · 249 | 196 · 208 |

La franja no es tan delgada como suena: los dos botones de 44 px y el riel de 20 px son 64 px fijos. Lo que gana es que no se mueve ni tapa: siempre está en el mismo lugar, pegada a la barra.

## Pruebas (`PROPS=recorrido-en-la-barra node medir.js`, 40 combinaciones: la misma matriz de 40 por propuesta de arriba)

| Regla | Pasan |
|---|---|
| iluminado-existe | 518 de 518 |
| iluminado-en-pantalla | 518 de 518 |
| ventana-cubre-60 | 519 de 519 |
| tarjeta-no-tapa | 518 de 518 |
| toque-44 | 518 de 518 |
| tarjeta-entera | 518 de 518 |
| espacio-8px | 518 de 518 |
| pasos | 626 de 626 |
| llega-al-final | 108 de 108 |
| no-se-pierde | 131 de 131 |
| contraste-texto | 8 de 8 |
| contraste-graficos | 128 de 128 |
| franja-sobre-la-barra (nueva) | 240 de 240 |
| parada-sobre-su-lugar (nueva) | 240 de 240 |
| marca-en-la-barra (nueva) | 240 de 240 |
| sin-errores | 40 de 40 |

Reglas nuevas: **franja-sobre-la-barra** (la franja va fija, a 8 px de la barra, y los cinco lugares de la barra quedan encima de lo oscuro), **parada-sobre-su-lugar** (cada lugar tiene encima sus puntos del riel, a 1,5 px o menos de su centro; un punto por paso) y **marca-en-la-barra** (la parada donde estás es la pestaña elegida o, en «Anotar», lleva el aro y la página queda oscura entera). «tarjeta-no-tapa» es la misma regla de arriba: aquí la «tarjeta» es la franja. El contraste del aro de «Anotar» va en contraste-graficos, calculado de los colores (no de la foto).

## Movimiento (`PROP=recorrido-en-la-barra node cuadros.js`, 440 de día; cuadros en `cuadros-barra/`)

**4 de 4** reglas (✓ capa-600 · ✓ encendido-1500 · ✓ reducir · ✓ franja-quieta).

| «Siguiente» | «por paradas»: lo que agrega la capa · encendido (ms) | «en la barra»: lo que agrega la capa · encendido (ms) | ¿600 ms o menos? |
|---|---|---|---|
| 1 today «Cuando pagués, tocá aquí» → 2 debts «A cuál le toca primero» | 454 · 807 | 105 · 457 | sí |
| 2 debts «A cuál le toca primero» → 3 debts «Anotar» | 0 · 417 | 0 · 342 | sí |
| 3 debts «Anotar» → 4 savings «Lo que te queda» | 458 · 1383 | 91 · 408 | sí |
| 4 savings «Lo que te queda» → 5 progress «Tus horas» | 433 · 826 | 35 · 409 | sí |
| 5 progress «Tus horas» → 6 progress «Tus intereses» | 0 · 479 | 0 · 367 | sí |

Los tiempos dependen de qué tan ocupada esté la máquina (corrían otras pruebas a la vez). En 4 corridas seguidas con la capa final, encendido (ms), de menor a mayor: paso 1→2: 425–693 · paso 2→3: 340–384 · paso 3→4: 406–471 · paso 4→5: 393–439 · paso 5→6: 349–399. En 600 ms o menos: 4 de 5, 5 de 5, 5 de 5, 5 de 5. La tabla es la última corrida.

Encendido en 600 ms o menos: **5 de 5** («por paradas»: 2 de 5). Con «reducir movimiento»: 0 animaciones 50 ms después del toque; la pestaña y el paso cambian en el mismo toque.

## Comportamiento (`BARRA=1 node sale-solo.js`, persona nueva, 440)

**8 de 8** · ✓ sale-solo-en-la-persona-nueva · ✓ despues-de-listo-no-salen-los-de-pestana · ✓ saltar-a-la-mitad · ✓ atras-a-la-mitad-guarda-y-retoma · ✓ tocar-ya-pague-y-seguir · ✓ el-signo-abre-el-detalle · ✓ tocar-el-lugar-que-sigue-avanza · ✓ tocar-otro-lugar-no-hace-nada

| Toque en la barra (desde el paso 1, en Hoy) | Qué pasó |
|---|---|
| «Deudas» (el lugar que sigue) | paso 2, pestaña Deudas |
| «Progreso» (otro lugar) | paso 2, pestaña Deudas |
| «Hoy» (uno ya visto) | paso 2, pestaña Deudas |
| «Anotar» (el que sigue) | paso 3, pestaña Deudas |
| «Anotar» otra vez (el de ahora) | paso 3, pestaña Deudas |
| «Tu plata» (el que sigue) | paso 4, pestaña Tu plata |

## Sabotajes: cada regla nueva se vio fallar

| Sabotaje | Qué rompe | Qué imprimió |
|---|---|---|
| medir.js FALLA=riel | corre el riel 14 px | ✗ parada-sobre-su-lugar 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): 6 puntos para 6 pasos; lugares sin sus puntos encima: [0,1,2,3,4]» · salida 1 |
| medir.js FALLA=flota | sube la franja a 150 px del borde | ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): de la franja a la barra 69.0 px (fixed); lugares de la barra a la vista: 5 de 5» · salida 1 |
| medir.js FALLA=tapada | deja la barra debajo de lo oscuro | ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): de la franja a la barra 8.0 px (fixed); lugares de la barra a la vista: 0 de 5» · salida 1 |
| medir.js FALLA=sinmarca | quita el aro de «Anotar» | ✗ marca-en-la-barra 5 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 3 (an_door): lugar 3: elegida false, aro none 3px, ventana apagada true, otros lugares con aro 0» · salida 1 |
| medir.js FALLA=tapa | sube la franja 140 px (la regla de arriba, sobre la franja) | ✗ tarjeta-no-tapa 11 de 14 · ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 6 (ct_prog_int_t): la tarjeta {"x":14,"y":542.9,"w":412,"h":184.1} pisa 28057 px² de la ventana {"x":1» · salida 1 |
| sale-solo.js BARRA=1 FALLA=sininterceptar | los mismos toques sobre «por paradas» con la barra subida (nadie ataja los toques) | ✗ tocar-el-lugar-que-sigue-avanza · ✗ tocar-otro-lugar-no-hace-nada · salida 1 |
| cuadros.js FALLA=salta | la franja deja de ir fija sobre la barra | ✓ capa-600 · ✓ encendido-1500 · ✓ reducir · ✗ franja-quieta · salida 1 |

## Capturas (`node armar.js barra`): 90 en `capturas/`, con nombre `barra-<caso>-viaje-<paso>-<ancho>-<dia|noche>.png`

Los 6 pasos a 440, 390 y 320, de día y de noche (`barra-base-viaje-1…6-…`); a 440 de día, además: nueva, una, cero, sin-deudas, cuotas, pro, inglés (también a 320) y con «reducir movimiento». Cuadros del cambio de pestaña (cada 100 ms): `cuadros-barra/viaje-<de>-a-<a>-NNNNms.png`.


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
