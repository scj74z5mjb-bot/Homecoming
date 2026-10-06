# Escéptico · D4, sección «Con capturas (6 oct 2026)»

Fecha: 6 oct 2026 (UTC, según el encargo). Reviso la sección «Con capturas» de `D4-sudamerica.md` y lo que tocó en el resto del informe (commit `7dc2668`, comparado con `644d77f`). No cambié el original.
Marcas: [V] fuente primaria leída por mí hoy · [V cap] captura de la tienda vista por mí hoy · [R] solo resumen del buscador · [I] inferencia mía · [I medición] medición mía en píxeles · [NV] no verificado.

## En corto

1. **Lo grande aguanta.** Los 16 recortes existen, pesan 30–61 KB, miden 420 px de ancho y son JPG calidad 80. Bajé otra vez las 16 URL: todas dan 200 y regeneran el recorte (diferencia media 1,0–2,9 por píxel; con otra imagen da 74 y corrido 20 px da 27, así que la prueba sí puede fallar). Los números 63 + 52 = 115 cuadran con las fichas. [V cap]
2. **Casi todo lo que se dice de cada pantalla se ve.** Número grande, ojos, barras, tonos citados, «Reservas», «Cofrinhos», Tasa Plus, apuestas de DaviPlata, set mexicano en la App Store argentina, modo oscuro ausente. Repetí 10 conteos de palabras: 9 dan lo mismo (Mobills no). [V cap]
3. **Dos frases sobre crédito «en el inicio» son falsas.** «Temos 1 oferta para você» está en la pantalla «Empréstimos Nubank» (captura 6), no en el inicio. «Difiere tu compra» de Nu está en una pantalla para diferir una compra (captura 2), tampoco en el inicio. El resto de la lista sí está en inicios. [V cap]
4. **Contradicción interna:** Yape es «el inicio más cargado» con 56 palabras y cifras, y Desdeuda es «la pantalla más densa de todas» con 54. Las dos no pueden ser ciertas. Repetí los dos conteos y dan 56 y 54. [V cap]
5. **Mobills no da 26 palabras.** Dentro del teléfono cuento 20 y 7 cifras (27 → 4). El 26 sale solo si se cuentan los tres sellos «Open Finance», que el mismo informe dice que pone el afiche. La propuesta «Mobills 3 (hoy 2)» en poco texto pasaría a 4. [V cap]
6. **El ojo para ocultar está en las 9, pero no siempre «junto al saldo».** En Nu (Colombia) y Nubank (Brasil) está arriba, en el encabezado morado. «Las 9 apps» cuenta Nu y Nubank aparte y deja fuera a RappiCard y Fintonic; el informe no lo aclara. [V cap]
7. **Contraste: los números se reproducen, el control no.** Con imágenes bajadas otra vez y las mismas cajas (revisé que caen sobre el texto) salen los mismos valores. Pero el control «fondo liso 1,0:1» da 7,17:1 con la caja que trae el script: no es lisa. Y el fondo sale del mismo recorte, no de uno vecino como en `herramientas/contraste.py`; con fondo vecino, QuitaAí sube de 2,56 a 4,97:1 y la tarjeta de Ualá baja de 4,17 a 3,71:1. [I medición]
8. **Las notas nuevas de accesibilidad no tienen regla.** Ualá saca 4 con un texto a 4,17:1 (falla) y Organizze 3 con los montos a 2,95:1, mientras DaviPlata (3,22:1) y Desdeuda (3,06:1) sacan 2. Y la columna mezcla lo medido en afiches con lo declarado (Mercado Pago 5). [I]
9. **Se borraron dos notas de antes** en la Tabla final: «(sin declarar; NuDS [R])» de Nu y «(Caixinhas [P] en 2026-09-28)» de Nubank. Lo demás de las 268 líneas del 5–6 oct sigue igual o ampliado. [V]
10. **Faltó:** las capturas 5–8 de Desdeuda (lo más parecido a Homecoming, ya visto en D2), que Play cambia el set según el idioma (Mobills tiene uno en español con usted y «Salir de la deuda»), que el set de Ualá en la App Store es regional (banderas), y que Play trae video para Desdeuda y Nequi (YouTube bloqueado). [V cap]

## Afirmación por afirmación

| Afirmación | Veredicto | Evidencia |
|---|---|---|
| 115 capturas distintas: 63 de la App Store y 52 de Play | Confirmada (la cuenta); no pude verificar que las haya mirado una por una | Las 12 fichas de la App Store traen 85 capturas de iPhone. Con la regla del informe (4 primeras; todas en Nu BR, MP AR, Ualá, Nequi, DaviPlata, Mobills, Organizze) da 71 archivos. MP AR = MP MX y Nu MX = Nu CO en las 4 primeras (URL idénticas) → 63. Play: 13 × 4 = 52 [V] |
| Los hosts de imágenes responden; no aparecen `is2`, `is5` ni `lh3` | Confirmada | Hoy `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` dan 200. Las 85 URL de iPhone son de `is1`; las 128 de Play que saqué, de `play-lh` [V] |
| Recortes ≤420 px, JPG calidad 80, ≤400 KB, con URL | Confirmada | 16 de 16: 420 px de ancho, 30–61 KB, tabla de cuantización = calidad 80, URL en la tabla. Cada URL regenera su recorte (diferencia 1,0–2,9; controles 74 y 27) [V cap] |
| Movimiento: no se ve; las fichas de la App Store no traen video | Confirmada para la App Store; incompleta para Play | 0 enlaces `.m3u8` o `.mp4` en las 12 fichas. En Play, Desdeuda y Nequi tienen «Reproducir avances» con un video de YouTube antes de las capturas. `www.youtube.com` e `i.ytimg.com`: 403 del proxy → bloqueado [V] |
| Número grande con rótulo chico en Nu, MP (AR y BR), Ualá, Nequi, DaviPlata, Mobills y QuitaAí; Organizze no; Yape lo esconde | Confirmada | Medí el alto de las letras: Mobills cifra 46 px / rótulo 19 px = 2,4×; Nu 51/28 = 1,8×; Organizze 34/28 = 1,2× («casi iguales», bien). Faltan en la lista Nubank BR («Conta» y «R$ 1.356,…» grande; Caixinhas «Total acumulado» chico) y Desdeuda (la fecha y, en la deuda, «$6,219.71») [V cap · I medición] |
| En Nequi, «Disponible» va arriba | Confirmada | `cap-la-nequi-1.jpg`: «Disponible» con ojo tachado, «$ 100.000,00» grande, «Total: $ 1.525.780,67» chico [V cap] |
| Las 9 apps muestran algo para ocultar el saldo; ojo junto al saldo en 8 | Confirmada con matiz | Ojo junto al monto: MP, Ualá, Nequi, DaviPlata, Mobills (debajo), Organizze. En Nu CO y Nubank BR el ojo va arriba, en el encabezado (`cap-la-nu-1.jpg`; App Store BR captura 4). Yape: «Mostrar saldo». «9 apps» = Nu y Nubank aparte, sin RappiCard ni Fintonic [V cap] |
| Yape: 52 palabras y 4 cifras (56); sin banners, 31 y 0 | Confirmada | Mi conteo da 52–53 y 4; sin banners 31 y 0. Ojo: incluye el segundo banner, cortado en el borde [V cap] |
| Desdeuda «es la pantalla más densa de todas (54)» | Refutada | Choca con Yape 56 en el mismo informe. Desdeuda sí es la que más cifras tiene (13). Mi conteo de la captura 1 da 41 + 13 = 54 [V cap] |
| Conteos de Nu (28+2), MP AR (35+6), Ualá (38+2), Nequi (27+2), DaviPlata (38+1), Organizze (24+4), QuitaAí (27+5) | Confirmada | Repetidos en los recortes y, para Nu, Ualá y MP, en la imagen completa; diferencias de ±1 palabra [V cap] |
| Mobills: 26 palabras, 8 cifras (34 → 3) | Refutada | Dentro del teléfono: Março, Saldo em contas, Receitas, Despesas, Contas, Santander, NuConta, Total, Cartão de crédito, Faturas abertas, Faturas fechadas, Santander, Fecha em = 20 palabras; 7 cifras. 20 + 6 («Open Finance» × 3, sellos del afiche) = 26. Sin los sellos: 27 → 4 [V cap] |
| Crédito en el inicio: «Préstamo Propulsor» (Nequi), «Créditos» (Yape), tarjeta, cuotas y «Créditos» (MP AR), «Dinheiro Express… Simular» (MP BR) | Confirmada | Se ven en `cap-la-nequi-1`, `cap-la-yape-1`, `cap-la-mercadopago-1` y `-2` [V cap] |
| Crédito en el inicio: «difiere tu compra» (Nu MX) y «Temos 1 oferta para você» (Nubank) | Refutada | «Controla tus finanzas: difiere tu compra» es una pantalla para diferir una compra (App Store, captura 2, «Para Mexico»): https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/de/ed/2a/deed2a56-48ff-d1ad-0645-9952920ea288/ES-02.png/1170x2532bb.jpg . «Temos 1 oferta para você» está en «Empréstimos Nubank» (App Store BR, captura 6): https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/69/84/14/6984148d-9778-1ad7-0972-1f941eef1b0a/PT-06.png/1170x2532bb.jpg . El inicio de Nubank (capturas 3–4) muestra «Novidade!» y la factura, sin oferta [V cap] |
| DaviPlata pone apuestas deportivas en un afiche | Confirmada | App Store CO, captura 4: «recargues tus apps de apuestas deportivas ¡y más!» https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/7c/fa/1d/7cfa1d8b-4bd3-3127-c50a-b4c4f1e5b2a6/4_IOS_6.9.jpg/1320x2868bb.jpg [V cap] |
| MP Argentina: pestaña «Reservas»; Brasil: «Cofrinhos» con «Reservar» | Confirmada | `cap-la-mercadopago-1.jpg`; App Store BR captura 4 («Cofrinho Mercado Livre», Reservar, Retirar, Configurar) [V cap] |
| Caixinhas: foto, nombre, monto, ganancia y barra | Confirmada en parte | Solo «Entrada do apê» lleva barra; «Viagem de férias» y «Obra do futuro apê» no (miré a 1170 px). «Tres caixinhas con… barra» es falso para dos de tres [V cap] |
| Tasa Plus de Ualá en el inicio; en Play, «Te faltan $250.000 para subir tu tasa» | Confirmada | `cap-la-uala-1.jpg`; Play AR captura 4 [V cap] |
| Ualá mezcla tú y vos en la misma pantalla | Confirmada en la imagen; la conclusión es débil | «Aumentá tu tasa» y «Promos para ti» están en el mismo inicio. Pero el set de la App Store es regional: las capturas 2 a 6 llevan banderas, y la 4, con ese mismo inicio, trae tres (Argentina, México y una amarilla, azul y roja con escudo, probablemente Colombia [I]): https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/dc/a7/a4/dca7a4c0-89c7-d4b0-fe66-2736d6baabed/REG_AppStore_Imagenes_julio26_1242x2688_4.jpg/1242x2688bb.jpg . El set de Play AR es todo vos. Bajar «Tono local» a 4 por una maqueta compartida es [I] |
| En la App Store argentina, MP muestra el set mexicano | Confirmada | Las 9 URL de AR y MX son idénticas; salen CFE, Telcel, «Escanea y paga», «Muéstrale el QR» [V cap] |
| Nu MX y Nu CO comparten set en la App Store; en Play cada país tiene el suyo | Confirmada con matiz | 7 URL idénticas en la App Store. Play MX y Play CO son distintos. Pero Play cambia el set con el idioma: con `gl=BR&hl=es_419`, Nu muestra el set hispano («Para Mexico», «Para Colombia») [V cap] |
| Modo oscuro: ninguna de las 9 lo muestra; QuitaAí es toda oscura | Confirmada | Miré las 85 capturas de iPhone de las 12 fichas y 4–8 de Play por app. Lo único oscuro: el escáner de Nequi (cámara) y fondos de afiche. QuitaAí: sus 8 de teléfono y 2 de computadora, oscuras [V cap] |
| Contraste: DaviPlata 3,22; Organizze 2,95; Desdeuda 3,06; QuitaAí 2,56; Mobills 3,9–4,2; Nu 4,61; Ualá 9,62 / 5,54 / 4,17 | Confirmada la reproducción; el método tiene dos fallas | Con imágenes bajadas otra vez y las cajas de `contraste_d4.py` salen los mismos valores (vi cada caja sobre su texto). (a) El control «fondo liso 1,0:1» no se reproduce: esa caja agarra el borde morado-blanco y da 7,17:1; una caja de verdad lisa da 1,0:1. (b) El fondo sale del mismo recorte, no de un recorte vecino como en `herramientas/contraste.py`. Con fondo vecino: QuitaAí 4,97:1 (falla solo sobre lo más claro del sol), tarjeta de Ualá 3,71:1, el resto casi igual [I medición] |
| MP BR: recuadro verde 1,86:1, «parece atenuado por el afiche» | No pude verificar | El recuadro está dentro de la tarjeta que el afiche resalta (sale del marco del teléfono), no en la parte atenuada de abajo. Puede ser así en la app [I] |
| Tabla final: puntajes nuevos con [V cap] tienen prueba | Confirmada en parte | Cada celda nueva cita su prueba. Fallas: sin regla para «Accesib.» (ver En corto 8); Nequi usa un error de tipeo como razón de accesibilidad; Mobills «Primer uso» va como [V cap] y en la otra tabla como [I]; QuitaAí «Oscuro 4» rompe la regla del propio informe («mostrar claro no prueba nada» vale al revés: mostrar oscuro no prueba que haya modo para elegir) |
| Desdeuda: dibujo de bola de nieve y va por quincena | Confirmada con matiz | Captura 1: loma, pinos, sol, bandera, bola; «Quincena del 1 al 15 de octubre». Pero la captura 3 dice «Pago $260 semanal», y el historial muestra pagos de $564 cada 15 días: datos de venta que no cuadran entre sí [V cap] |
| Desdeuda y QuitaAí: ninguna muestra la deuda en horas | Confirmada en lo visto | Ni en las 8 de Desdeuda ni en las 8 de QuitaAí que miré [V cap] |
| El informe no borró nada de antes | Refutada en dos celdas | Comparé las 268 líneas de `644d77f` con las de hoy. Cambiadas sin conservar lo viejo: Nu · Accesib. «— (sin declarar; NuDS [R])» → «— → 4 [V cap] (…)»; Nubank · Cajitas «— (Caixinhas [P] en 2026-09-28)» → «— → 4 [V cap] (…)». Lo demás quedó igual o ampliado con notas del 6 oct [V] |
| «Lo que no sé» ya no dice que no hay capturas de lo que sí hay | Confirmada con matiz | Cada viñeta vieja lleva una nota del 6 oct debajo. Pero la primera sigue empezando «sin capturas»; igual «Ojo con el alcance» («No hay imágenes») y «Hosts bloqueados» («Por eso no hay imágenes»). Se lee bien solo si se lee la nota [V] |
| Lo visto va con [V cap] y no se confunde afiche con app | Confirmada en lo grande | El informe avisa que son capturas de venta y casi siempre separa titular de pantalla. Fallas: el crédito «en el inicio» (fila de arriba); la mezcla de Ualá sale de una maqueta regional; [V cap], [I medición] y [P] no están en la leyenda de marcas |
| El veredicto de la región no cambia | Confirmada | Nada de lo que vi muestra voseo tico, «te queda» restando lo básico, ni deuda en horas [V cap] |

## Lo que faltó

- **Las capturas 5–8 de Desdeuda.** D4 bajó solo las 4 primeras. Las siguientes son lo más parecido a Homecoming: «Adiós, Préstamo de mamá · LIQUIDADA» con «Los $500 al mes que le pagabas ahora van a la siguiente»; «Cuatro formas de avanzar» (bola de nieve, avalancha, libera pagos, tu orden); un simulador «¿Qué pasa si abonas un poco más?» por quincena [V cap]. D2 ya las vio (punto 10). D4 dice solo «su capa visual… se parece» [I] y no enlaza a D2. URL: captura 5 https://play-lh.googleusercontent.com/egtu58Uz3Xk9LgXGOTYebS7QOC8n5C1AIqVdb-XVWS1Hqg-PqZ9qcHiTdRicrmY6RooJFkuouy1S-OjW-e3_Qu4=w1440-h3200 · captura 6 https://play-lh.googleusercontent.com/fqtJu1L3wveeuxlMiyHLQEABcK1VG9VrcAMZKSXV-RHHKCyFhySyPyQjkfJIvHBR2jXTDJ3yYdygZKvuNFcmlow=w1440-h3200 · captura 7 https://play-lh.googleusercontent.com/41fH7A5BRJPx21n_e9aqCMFTLyCG6P3yBmwe7BIzC1s1x5_1cEuCW4aZKfiWIx9xUE5Wd_YvY1NRi5WkSWt3IQ=w1440-h3200
- **Play cambia el set según el idioma (`hl`).** Pedí Mobills con `gl=BR&hl=es_419` y salió un set en español: «Soluciones más inteligentes por su dinero», «¿Cuál es su principal objetivo financiero hoy? ¿Qué te trajo a Mobills? Es mucho más fácil administrar sus finanzas…» (usted y tú en la misma pantalla), opciones «Salir de la deuda», «Empezar a ahorrar»; datos de «1 feb. 2022» [V cap]. Le da imagen a la celda «1 en español (traducción)». URL: https://play-lh.googleusercontent.com/A2_uG7t8YJj6wdk9-JDCQKCgBDDJKrAVhaXf-YLmBHV_vnH9Ccr_QwjwJWfbJb-QKe3L6s4RrIcRCe7sSVU8=w1440-h3200 y https://play-lh.googleusercontent.com/vanhnxymXvG5aA8Fcn4sLo5SwhcaPr3Y_W1JvqkpQPkRIP_rE2wKDy9T0Y385IuwVWr7IHss1rfaatWu-rSBiQ=w1440-h3200
- **Más crédito en los afiches** (no en el inicio): Nu Play CO «Haz avances en efectivo a través de cajeros de la red Mastercard»; Ualá Play AR «Pedí un prestamo»; MP Play AR «Cuotas sin Tarjeta para tus compras»; MP Play MX «Tarjeta de crédito con hasta 24 MSI»; Nubank «Pix… em até 12x no cartão de credito» [V cap]. Refuerza «Lo que no copiar».
- **Más errores en la venta:** «Tu tarjeta de credito» (Ualá, App Store, captura 3) y «Pedí un prestamo» (Ualá, Play AR, captura 5), sin tilde; «cartão de credito» (Nubank BR, captura 5); Desdeuda «$260 semanal» con pagos de $564 cada 15 días [V cap].
- **Video en Play.** Desdeuda y Nequi tienen video de venta. YouTube está bloqueado (403), así que el movimiento sigue [NV], pero «en Play no lo busqué» ya tiene respuesta.
- **Los scripts no están en git.** `contraste_d4.py` y `recortes_d4.py` viven en el scratchpad. Si se pierde, nadie puede repetir las mediciones. La lección de CLAUDE.md es «todo lo importante vive en un archivo en git».
- **Regla escrita para «Accesib.»** y separar lo medido en afiches de lo declarado.
- **Revisión independiente:** el informe dice que no la tuvo. Esta es la primera.

## Correcciones concretas

Comprobé con un script que cada texto viejo aparece **una sola vez** en `D4-sudamerica.md`. Ninguna corrección borra lo del 5–6 oct; las que tocan celdas viejas solo agregan.

1. **Desdeuda no es la más densa.**
   «Desdeuda es la pantalla más densa de todas (54 palabras y cifras)»
   → «Desdeuda es la segunda pantalla más cargada (54 palabras y cifras; Yape da 56) y la que más cifras tiene (13)»

2. **Crédito que no está en el inicio.**
   ««difiere tu compra» en Nu MX; «Temos 1 oferta para você» en Nubank [V cap]»
   → «y, fuera del inicio, «difiere tu compra» en una pantalla de Nu MX para diferir una compra (App Store, captura 2) y «Temos 1 oferta para você» en la pantalla «Empréstimos Nubank» (App Store BR, captura 6) [V cap]»

3. **Dónde va el ojo** (en «Lo que la gente latina ya espera», punto 4).
   «un ojo junto al saldo en Nu, Nubank, Mercado Pago, Ualá, Nequi, DaviPlata, Mobills y Organizze, y Yape lo esconde de entrada [V cap]. Que el ojo oculte los montos es [I]»
   → «un ojo en Nu y Nubank (arriba, en el encabezado) y junto al saldo en Mercado Pago, Ualá, Nequi, DaviPlata, Mobills y Organizze, y Yape lo esconde de entrada [V cap]. Que el ojo oculte los montos es [I]»

4. **Dónde va el ojo** (en «Qué cambia», punto 3).
   «un ojo junto al saldo en Nu, Nubank, Mercado Pago, Ualá, Nequi, DaviPlata, Mobills y Organizze, y Yape lo esconde de entrada [V cap]. Que el ojo oculte los montos es lo normal»
   → «un ojo en Nu y Nubank (arriba, en el encabezado) y junto al saldo en Mercado Pago, Ualá, Nequi, DaviPlata, Mobills y Organizze, y Yape lo esconde de entrada [V cap]. Que el ojo oculte los montos es lo normal»

5. **Qué son «las 9 apps».**
   «vi 115 capturas de venta de las 9 apps, más Desdeuda y QuitaAí»
   → «vi 115 capturas de venta de 9 apps (Nu MX/CO y Nubank BR por separado; sin RappiCard ni Fintonic), más Desdeuda y QuitaAí»

6. **Conteo de Mobills.**
   «26 palabras, 8 cifras (34 → 3)»
   → «20 palabras y 7 cifras sin los tres sellos «Open Finance» del afiche (27 → 4); con los sellos, 26 y 8 (34 → 3)»
   y en la nota de la Tabla final:
   «Mobills 3 (hoy 2)» → «Mobills 4 (hoy 2; 3 si se cuentan los sellos «Open Finance» del afiche)»

7. **Barras de las Caixinhas** (cinco lugares).
   - «tres caixinhas con foto, ganancia y barra» → «tres caixinhas con foto y ganancia; solo la primera lleva barra»
   - «cada caixinha con foto, nombre, monto y ganancia en verde a la derecha, y barra de avance» → «cada caixinha con foto, nombre, monto y ganancia en verde a la derecha; la primera, con barra de avance»
   - «Las Caixinhas de Nubank Brasil se ven con foto, nombre, monto, ganancia y barra» → «Las Caixinhas de Nubank Brasil se ven con foto, nombre, monto, ganancia y, en una, barra»
   - «foto, nombre, monto, ganancia y barra; botón «Criar Caixinha»» → «foto, nombre, monto, ganancia y, en una de tres, barra; botón «Criar Caixinha»»
   - «— → 4 [V cap] (Caixinhas con foto, monto, ganancia y barra)» → «— (Caixinhas [P] en 2026-09-28) → 4 [V cap] (Caixinhas con foto, monto y ganancia; barra en una de tres)» *(también devuelve la nota borrada)*

8. **Nota borrada de Nu.**
   «— → 4 [V cap] (gris 4,6:1, justo; saldo y botones grandes)»
   → «— (sin declarar; NuDS [R]) → 4 [V cap] (gris 4,6:1, justo; saldo y botones grandes)»

9. **Control de contraste.**
   «Controles: fondo liso 1,0:1; negro sobre blanco 21:1.»
   → «Control: negro sobre blanco 21:1. El «fondo liso» que trae `contraste_d4.py` no es liso (agarra el borde entre el morado y el blanco) y da 7,17:1; con una caja de verdad lisa da 1,0:1 (lo midió el escéptico).»

10. **Método de contraste.**
    «con el método de `herramientas/contraste.py` (texto = el 5 % más alejado del fondo; fondo = mediana)»
    → «con un método parecido al de `herramientas/contraste.py` (texto = el 5 % más alejado del fondo; fondo = mediana del mismo recorte, no de un recorte vecino como allá; con fondo vecino, QuitaAí da 4,97:1 en vez de 2,56:1 y la tarjeta de Ualá 3,71:1 en vez de 4,17:1)»

11. **Recuadro verde de Mercado Pago BR** (dos lugares).
    - «En Mercado Pago BR, el recuadro verde parece atenuado a propósito por el afiche.» → «En Mercado Pago BR, el recuadro verde está dentro de la tarjeta que el afiche resalta, no en la parte atenuada; no se sabe si en la app es así de pálido [I].»
    - «El texto del recuadro verde en BR mide 1,86:1, pero parece atenuado por el afiche [I].» → «El texto del recuadro verde en BR mide 1,86:1. Está en la parte que el afiche resalta; si la app lo tiene así, no se sabe [I].»

12. **Regla de «Accesib.»** (nota de la Tabla final).
    «*6 oct: las celdas con [V cap] se puntuaron con las capturas (ver «Con capturas»).»
    → «*6 oct: las celdas con [V cap] se puntuaron con las capturas (ver «Con capturas»). En «Accesib.», las celdas nuevas miden contraste en imágenes de venta y las viejas (Mercado Pago 5) miden lo declarado: no es la misma escala. Tampoco hay regla escrita: Ualá saca 4 con un texto a 4,17:1 y Organizze 3 con los montos a 2,95:1, mientras DaviPlata (3,22:1) y Desdeuda (3,06:1) sacan 2. Queda para decidir.»
    y en la celda de Nequi:
    «letra grande; un monto mal escrito en Metas)» → «letra grande; el monto mal escrito en Metas es error de tipeo, no de accesibilidad)»

13. **Primer uso de Mobills.**
    «— → 3 [V cap] (una pregunta de objetivo con 5 opciones; lo demás no se ve)»
    → «— → 3 [V cap · I] (una pregunta de objetivo con 5 opciones; que sea el primer uso es [I]; lo demás no se ve)»

14. **Oscuro de QuitaAí.**
    «4 [V cap] (las 4 oscuras; no sé si hay claro)»
    → «— (las 4 oscuras [V cap]; no sé si hay claro ni si se puede elegir; con la regla de esta tabla, mostrar oscuro no prueba un modo oscuro)»

15. **Tono de Ualá** (dos lugares).
    - ««Tono local» de Ualá bajaría a 4: mezcla tú y vos en la misma pantalla.» → ««Tono local» de Ualá bajaría a 4: mezcla tú y vos en la misma pantalla. Ojo: esa pantalla sale en un set de la App Store con banderas de varios países; el de Play AR es todo vos, así que la baja es débil [I].»
    - «**Tono:** Ualá mezcla tú y vos en la misma pantalla.» → «**Tono:** Ualá mezcla tú y vos en la misma pantalla, pero es una maqueta que la App Store usa para varios países (banderas en las capturas 2 a 6); en Play AR todo va con vos.»

16. **Desdeuda, lo que faltó ver.**
    «su capa visual (dibujo, quincena, tasa estimada) se parece a la idea de Homecoming [I].»
    → «su capa visual (dibujo, quincena, tasa estimada) se parece a la idea de Homecoming [I]. Las capturas 5–8, que aquí no se bajaron, se parecen más: «Adiós, Préstamo de mamá · LIQUIDADA», «Cuatro formas de avanzar» (bola de nieve, avalancha…) y un simulador «¿Qué pasa si abonas un poco más?» [V cap, escéptico]. Ver D2, punto 10.»

17. **Más errores en la venta.**
    «A las grandes también se les pasan.»
    → «A las grandes también se les pasan. Hay más: «Tu tarjeta de credito» (Ualá, App Store) y «Pedí un prestamo» (Ualá, Play AR), sin tilde; «cartão de credito» (Nubank BR); en Desdeuda, la deuda dice «$260 semanal» y el historial muestra pagos de $564 cada 15 días [V cap, escéptico].»

18. **«Lo que no sé» y leyenda.**
    - «- Cómo se ven y se mueven las pantallas por dentro: sin capturas, sin videos, sin instalar. **No comprobado en iPhone.**» → «- (5–6 oct) Cómo se ven y se mueven las pantallas por dentro: sin capturas, sin videos, sin instalar. **No comprobado en iPhone.**»
    - «Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.» → «Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · [V cap] captura de la tienda vista (6 oct) · [I medición] medición en píxeles · [P] dato de un informe anterior, sin verificar ese día.»

19. **Scripts.**
    «no están en git.» → «copiados a `herramientas/` para que se puedan repetir.» *(Solo si alguien los copia de verdad. Yo no los copié: no era mi tarea.)*

Pendiente de Wilmer, no corrección: si «Poco texto» cuenta los banners de promoción de Yape (con banners 56 → 1; sin banners 31 → 3).

## Cómo llegué aquí

- **Qué hice.** Miré con mis ojos los 16 recortes. Bajé otra vez las 12 fichas de la App Store (las 85 capturas en miniatura y unas 20 a resolución completa) y 13 de Play (las primeras 4–8 de cada una), regeneré cada recorte desde su URL, repetí 10 conteos de palabras, medí el alto de las letras en 3 apps y el contraste en 7 textos, y comparé el informe línea por línea contra `644d77f`. Mis scripts y descargas quedan en `scratchpad/d4esc/` (no van a git). No guardé imágenes en el repo: no se me pidió ningún nombre.
- **Supuestos.** Que el orden de las capturas en el JSON de la App Store y en el HTML de Play es el del carrusel. Que la App Store da la misma imagen aunque yo pida otro tamaño (las diferencias de 1–3 por píxel dicen que sí). Que la bandera con escudo de Ualá es de Colombia: no lo pude asegurar.
- **Qué pesé más.** Lo que se lee en la pantalla del teléfono sobre lo que dice el titular. Y las contradicciones internas, porque no dependen de mi criterio.
- **Dudas.** Los conteos de palabras son a mano: cuánto cuenta un «R$», una fecha o un texto cortado en el borde mueve ±2. El contraste de Play sale de PNG y el de la App Store de JPG; no traen perfil de color. Pedí Play con `hl=es_419` y el autor con portugués en Brasil: por eso vi sets distintos de Mobills y Nu BR; no es un error suyo, es algo que el informe no dice.
- **Sesgos.** Busqué errores, así que noto más lo que falla que lo que aguanta: la mayoría de lo que dice el informe se ve tal cual. También conozco Homecoming y Desdeuda me llamó la atención por lo parecida; puedo estar dándole más peso del que tiene.
- **Lo que no comprobé.** Que el autor haya mirado las 115 una por una. Las capturas de Play del autor en portugués, más allá de Nu BR y Mobills. Nada de esto en iPhone.
- **Skills.** Ninguno aplicaba: es un informe en Markdown, sin gráfico ni página.
