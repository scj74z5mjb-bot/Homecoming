# Proyección del cobro del PRO: ingresos contra gastos mínimos

Pedido de Wilmer, 14 oct 2026, 1:32 p. m. CR (19:32Z): «quiero tener una proyección y entender que puede ser mejor para nuestro modelo, aparte que hay que saber los gastos vs. que podría terminar ganando para por lo menos cubrir esos gastos mínimos».
Sigue a `docs/tablero/cobro-pro.md` (la recomendación de partida y las fuentes). Las tablas las genera `docs/tablero/proyeccion-pro.py` (solo biblioteca estándar): cambiá los parámetros del script y volvé a correrlo. `python3 docs/tablero/proyeccion-pro.py --prueba` comprueba que su modelo de Netlify da los mismos números que S5 (16 valores; falla si uno no calza). Solo prueba el costo de Netlify; el ingreso y los 3 años los comprobó el revisor con su propio script. **Lo legal e impositivo queda fuera**; el IVA de 13 % es un supuesto que hay que confirmar con un contador.

**Calculadora (14 oct, 2:27 p. m. CR):** https://claude.ai/artifact/MxKPxP4iMWP62xNsBNx5XJ (fuente `docs/tablero/calculadora-pro.html`; pruebas `calculadora-prueba.py` y `calculadora-ejes.py`). Parte de la app nativa cobrando por la tienda (Wilmer, 2:07 p. m.: «va a ser nativa»); esta proyección supone la versión web.

## Qué es y qué no es esto

- Es **una cuenta con supuestos a la vista**, no una predicción. No hay ninguna medición de cuánta gente usará la app ni de cuánta pagaría.
- Lo que sale del repo: el costo de infraestructura (estimación de Diseño, `S5-producto-ley-costo.md` §4.1–4.3; tarifas de Netlify sin confirmar, marcadas [R] en S5; dominio `.cr` de US$70 + IVA al año, sin confirmar) y los precios de los comparables. Los totales de S5 ya traen el dominio.
- **S5 calculó con 4 a 12 versiones al mes, y eso calza con lo medido:** 10 deploys en Netlify del 11 set al 6 oct, unos 12 al mes (`docs/ESTADO.md` de la rama App). Con las mismas tarifas de S5 calculé también **30 al mes como techo** (la fila que eligió S5: en el repo hubo 35 versiones, de v7.16 a v7.51, del 26 set al 2 oct, pero no se sabe cuántas llegaron a Netlify). **El 30 es un supuesto, no una medición.** Con 10.000 personas cuesta el doble (US$171–181 contra US$41–91), porque cada persona baja la app entera en cada versión.
- **Supuestos míos** (marcados SUPUESTO en el script): comisión de 5 % + ₡250 con tarjeta; IVA de 13 %; mensual de ₡2.500 con 6 meses pagados de media; renovación del anual de 50 % y 80 %; conversión de 1 %, 2 % y 5 % (el 2 % sale de un resumen de segunda mano de RevenueCat para apps freemium, sin confirmar).
- **Para los 3 años juntos** supuse una base estable: cada año se va la misma parte de la gente que no renueva (50 % u 80 % se quedan) y llega igual cantidad de gente nueva. Con eso, el anual tiene cada año la misma cantidad de pagadoras, y el pago único, después del año 1, solo le cobra a la gente nueva. **Dos sesgos de ese supuesto:** (1) usa la misma renovación para «sigue pagando el anual» y para «sigue usando la app», como si quien sigue usándola siempre renovara; eso favorece al anual, porque mucha gente se queda con lo gratis; (2) el mensual queda en 6 meses de media con 50 % y con 80 %, y eso lo castiga en la tabla de 80 %.
- **Lo que el modelo NO hace:** supone la **misma conversión a cualquier precio y con cualquier forma de cobro**, y no es cierto: un precio más alto baja la conversión. Por eso las tablas dicen qué conversión *hace falta*; no cuál habrá. No cuenta tu tiempo ni gastos de una sola vez (abogado, marca, contador).

## Qué son los «gastos mínimos»

| Capa | Qué incluye | Número |
|---|---|---|
| A. Operación | Netlify, dominio, correo (Cloudflare) | Con 1.000 personas: US$10–25 al mes (S5, 4–12 versiones) o US$21–31 (30 versiones, cuenta mía con las tarifas de S5). Cloudflare va de US$0 a 5 como en el total de S5 §4.3, aunque S5 §4.2 lo pone en 0 con 1.000 personas |
| B. Cobrar | Comisión de la pasarela o del banco | Supuesto (5 % + ₡250); SINPE a mano: sin comisión, sin comprobar |
| C. Impuestos y papeles | IVA, renta, contador, abogado, marca | **Sin datos**; falta el contador y el abogado |
| D. Herramientas de desarrollo | Claude, Figma, Weave | **US$138 al mes** (tus números, abajo); US$288 este mes |
| E. Tu tiempo | | No incluido |

**Tus herramientas** (Wilmer, 14 oct, 1:55 p. m. CR): «claude este mes $250 pero quiero devolverme al de $100 / Figma fueron 24 y weave 14 creo y de gpt fueron 20 pero ese no cuenta la verdad». La proyección usa **US$138 al mes** (Claude 100, Figma 24, Weave 14; ChatGPT fuera, como dijiste) y, aparte, **US$288** (este mes, con Claude en 250). Weave es «creo»: si es otro número, se cambia en el script. Astra no lo mencionaste; no está sumado. Netlify y el dominio van en la capa A.

**Un piso posible:** con 20 versiones al mes o más, solo los deploys (15 créditos cada uno) llegan a los 300 créditos del plan gratis de Netlify, que **pausa el sitio entero** (S5 §4.1, [R]). Eso pediría el plan de US$9 aunque nadie use la app. Con unas 12 al mes, como hasta ahora, no pasa. El 6 oct la cuenta era la gratis (`docs/ESTADO.md` de App); el 13 oct, 11:14 p. m., dijiste «299 credits», y no sé si son los que quedan.

## Las tablas (salida del script)

### Gastos mínimos por mes

Dos ritmos de versiones: el de S5 (4 a 12 al mes) y 30 al mes, un techo que no está medido (en Netlify se midieron unos 12 al mes del 11 set al 6 oct). Cada versión la baja todo el mundo, así que con más gente cada versión cuesta más. Sin nadie usando la app, 30 versiones al mes ya piden el plan de US$9 (el gratis se pausa a los 300 créditos, 20 versiones).

| Personas que usan la app | Infraestructura, 4–12 versiones | Infraestructura, 30 versiones | 30 versiones + tus herramientas (US$138) | 30 versiones + herramientas de este mes (US$288) |
|---|---|---|---|---|
| 100 | US$1–6 (₡500–3.000) | US$10–15 (₡5.000–7.500) | US$148–153 | US$298–303 |
| 1.000 | US$10–25 (₡5.000–12.500) | US$21–31 (₡10.500–15.500) | US$159–169 | US$309–319 |
| 10.000 | US$41–91 (₡20.500–45.500) | US$171–181 (₡85.500–90.500) | US$309–319 | US$459–469 |

### Cuántas personas tienen que pagar para cubrir los gastos del año (cobro con tarjeta)

Se usa el extremo alto de cada rango. «Neto» = lo que queda de lo que paga una persona en un año, sin IVA ni comisión. Cada celda: pagadoras necesarias con 100 / 1.000 / 10.000 personas usando la app.

| Modelo | Neto por pagadora y año | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$138 | 30 versiones + US$288 |
|---|---|---|---|---|---|
| Anual ₡6.000 | ₡4.760 | 8 / 32 / 115 | 19 / 40 / 229 | 193 / 214 / 403 | 382 / 403 / 592 |
| Anual ₡12.000 | ₡9.769 | 4 / 16 / 56 | 10 / 20 / 112 | 94 / 104 / 196 | 187 / 196 / 289 |
| Anual ₡14.000 | ₡11.439 | 4 / 14 / 48 | 8 / 17 / 95 | 81 / 89 / 168 | 159 / 168 / 246 |
| Anual ₡18.000 | ₡14.779 | 3 / 11 / 37 | 7 / 13 / 74 | 63 / 69 / 130 | 124 / 130 / 191 |
| Mensual ₡2.500 | ₡11.024 | 4 / 14 / 50 | 9 / 17 / 99 | 84 / 92 / 174 | 165 / 174 / 256 |
| Único ₡18.000 | ₡14.779 | 3 / 11 / 37 | 7 / 13 / 74 | 63 / 69 / 130 | 124 / 130 / 191 |
| Único ₡30.000 | ₡24.799 | 2 / 7 / 23 | 4 / 8 / 44 | 38 / 41 / 78 | 74 / 78 / 114 |

Lo mismo en porcentaje de las 1.000 personas (conversión que hace falta; sale de las pagadoras redondeadas hacia arriba):

| Modelo | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$138 | 30 versiones + US$288 |
|---|---|---|---|---|
| Anual ₡6.000 | 3,2 % | 4,0 % | 21,4 % | 40,3 % |
| Anual ₡12.000 | 1,6 % | 2,0 % | 10,4 % | 19,6 % |
| Anual ₡14.000 | 1,4 % | 1,7 % | 8,9 % | 16,8 % |
| Anual ₡18.000 | 1,1 % | 1,3 % | 6,9 % | 13,0 % |
| Mensual ₡2.500 | 1,4 % | 1,7 % | 9,2 % | 17,4 % |
| Único ₡18.000 | 1,1 % | 1,3 % | 6,9 % | 13,0 % |
| Único ₡30.000 | 0,7 % | 0,8 % | 4,1 % | 7,8 % |

### Cuántas personas tienen que usar la app para cubrir el año (12 versiones al mes, cobro con tarjeta)

Cada celda: personas usando la app (de cien en cien) para que lo que entra en un año cubra los gastos de ese año, con 2 % / 5 % de conversión. Para escalas que no son 100, 1.000 o 10.000, la infraestructura sale de interpolar la fila de 10.000 de S5 (estimación mía).

| Modelo | Solo infraestructura | + tus herramientas (US$138) | + las de este mes (US$288) |
|---|---|---|---|
| Anual ₡6.000 | 2.000 / 400 | 18.300 / 4.800 | 35.900 / 9.600 |
| Anual ₡12.000 | 500 / 100 | 6.200 / 2.100 | 12.300 / 4.200 |
| Anual ₡14.000 | 400 / 100 | 5.000 / 1.800 | 10.000 / 3.500 |
| Anual ₡18.000 | 400 / 100 | 3.700 / 1.400 | 7.300 / 2.700 |
| Mensual ₡2.500 | 500 / 100 | 5.200 / 1.900 | 10.400 / 3.600 |
| Único ₡18.000 | 400 / 100 | 3.700 / 1.400 | 7.300 / 2.700 |
| Único ₡30.000 | 100 / 100 | 2.100 / 800 | 4.200 / 1.600 |

Ojo: para el pago único es solo el año 1; los años siguientes solo paga la gente nueva (ver los 3 años).

### Cuántas personas tienen que usar la app para cubrir el año (30 versiones al mes, cobro con tarjeta)

Cada celda: personas usando la app (de cien en cien) para que lo que entra en un año cubra los gastos de ese año, con 2 % / 5 % de conversión. Para escalas que no son 100, 1.000 o 10.000, la infraestructura sale de interpolar la fila de 10.000 de S5 (estimación mía).

| Modelo | Solo infraestructura | + tus herramientas (US$138) | + las de este mes (US$288) |
|---|---|---|---|
| Anual ₡6.000 | más de 200.000 / 700 | más de 200.000 / 6.800 | más de 200.000 / 13.100 |
| Anual ₡12.000 | 800 / 200 | 9.500 / 2.500 | 19.100 / 4.800 |
| Anual ₡14.000 | 700 / 200 | 7.400 / 2.000 | 14.200 / 3.900 |
| Anual ₡18.000 | 600 / 200 | 4.900 / 1.500 | 9.400 / 3.000 |
| Mensual ₡2.500 | 800 / 200 | 7.600 / 2.100 | 15.300 / 4.200 |
| Único ₡18.000 | 600 / 200 | 4.900 / 1.500 | 9.400 / 3.000 |
| Único ₡30.000 | 200 / 100 | 2.500 / 800 | 4.600 / 1.600 |

Ojo: para el pago único es solo el año 1; los años siguientes solo paga la gente nueva (ver los 3 años).

### Resultado del año 1: 1.000 personas, herramientas de US$138 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡1.014.000. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −966 | −919 | −776 |
| Anual ₡12.000 | −916 | −819 | −526 |
| Anual ₡14.000 | −900 | −785 | −442 |
| Anual ₡18.000 | −866 | −718 | −275 |
| Mensual ₡2.500 | −904 | −794 | −463 |
| Único ₡18.000 | −866 | −718 | −275 |
| Único ₡30.000 | −766 | −518 | 226 |

### Resultado de los 3 primeros años juntos, renovación 50 %: 1.000 personas, herramientas de US$138 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡3.042.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −2.899 | −2.756 | −2.328 |
| Anual ₡12.000 | −2.749 | −2.456 | −1.577 |
| Anual ₡14.000 | −2.699 | −2.356 | −1.326 |
| Anual ₡18.000 | −2.599 | −2.155 | −825 |
| Mensual ₡2.500 | −2.711 | −2.381 | −1.388 |
| Único ₡18.000 | −2.746 | −2.451 | −1.564 |
| Único ₡30.000 | −2.546 | −2.050 | −562 |

### Resultado de los 3 primeros años juntos, renovación 80 %: 1.000 personas, herramientas de US$138 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡3.042.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −2.899 | −2.756 | −2.328 |
| Anual ₡12.000 | −2.749 | −2.456 | −1.577 |
| Anual ₡14.000 | −2.699 | −2.356 | −1.326 |
| Anual ₡18.000 | −2.599 | −2.155 | −825 |
| Mensual ₡2.500 | −2.711 | −2.381 | −1.388 |
| Único ₡18.000 | −2.835 | −2.628 | −2.007 |
| Único ₡30.000 | −2.695 | −2.348 | −1.306 |

### Resultado de los 3 primeros años juntos, renovación 50 %: 10.000 personas, herramientas de US$138 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡5.742.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −4.314 | −2.886 | 1.398 |
| Anual ₡12.000 | −2.811 | 120 | 8.912 |
| Anual ₡14.000 | −2.310 | 1.122 | 11.417 |
| Anual ₡18.000 | −1.308 | 3.126 | 16.427 |
| Mensual ₡2.500 | −2.435 | 873 | 10.795 |
| Único ₡18.000 | −2.786 | 170 | 9.037 |
| Único ₡30.000 | −782 | 4.177 | 19.057 |

### Lo que deja cada pagadora nueva con los años (neto, cobro con tarjeta)

Para el anual depende de cuánta gente renueva (SUPUESTO: 50 % y 80 %); el pago único y el mensual se pagan una vez (el mensual, 6 meses de media, SUPUESTO).

| Modelo | Año 1 | Año 2 | Año 3 | Año 5 |
|---|---|---|---|---|
| Anual ₡6.000, renueva 50 % | ₡4.760 | ₡7.140 | ₡8.330 | ₡9.222 |
| Anual ₡6.000, renueva 80 % | ₡4.760 | ₡8.568 | ₡11.614 | ₡16.000 |
| Anual ₡12.000, renueva 50 % | ₡9.769 | ₡14.654 | ₡17.097 | ₡18.928 |
| Anual ₡12.000, renueva 80 % | ₡9.769 | ₡17.585 | ₡23.838 | ₡32.841 |
| Anual ₡14.000, renueva 50 % | ₡11.439 | ₡17.159 | ₡20.019 | ₡22.164 |
| Anual ₡14.000, renueva 80 % | ₡11.439 | ₡20.591 | ₡27.912 | ₡38.455 |
| Anual ₡18.000, renueva 50 % | ₡14.779 | ₡22.169 | ₡25.864 | ₡28.635 |
| Anual ₡18.000, renueva 80 % | ₡14.779 | ₡26.603 | ₡36.061 | ₡49.682 |
| Mensual ₡2.500 | ₡11.024 | ₡11.024 | ₡11.024 | ₡11.024 |
| Único ₡18.000 | ₡14.779 | ₡14.779 | ₡14.779 | ₡14.779 |
| Único ₡30.000 | ₡24.799 | ₡24.799 | ₡24.799 | ₡24.799 |

- Anual ₡6.000 con 50 % de renovación: nunca pasa al único ₡18.000 (tope por pagadora: ₡9.519).
- Anual ₡6.000 con 80 % de renovación: pasa al único ₡18.000 en el año 5 (tope por pagadora: ₡23.799).
- Anual ₡12.000 con 50 % de renovación: pasa al único ₡18.000 en el año 3 (tope por pagadora: ₡19.539).
- Anual ₡12.000 con 80 % de renovación: pasa al único ₡18.000 en el año 2 (tope por pagadora: ₡48.847).
- Anual ₡14.000 con 50 % de renovación: pasa al único ₡18.000 en el año 2 (tope por pagadora: ₡22.879).
- Anual ₡14.000 con 80 % de renovación: pasa al único ₡18.000 en el año 2 (tope por pagadora: ₡57.197).
- Anual ₡14.000 con 50 % de renovación: nunca pasa al único ₡30.000 (tope por pagadora: ₡22.879).
- Anual ₡14.000 con 80 % de renovación: pasa al único ₡30.000 en el año 3 (tope por pagadora: ₡57.197).


## Lo que dicen las tablas

1. **La operación sola es barata, pero depende de cuántas versiones se suben.** Con 1.000 personas cuesta US$10–25 al mes con 4 a 12 versiones y US$21–31 con 30. Con un anual de ₡14.000 la cubren **14 a 17 pagadoras (1,4 a 1,7 % de las 1.000)**. Con 20 versiones al mes o más hay un piso de US$9 aunque nadie use la app (arriba).
2. **Tus herramientas son las que cambian todo.** Con US$138 al mes y 1.000 personas hacen falta **41 a 214 pagadoras (4,1 a 21,4 %)**, según el modelo: **89 (8,9 %) con el anual de ₡14.000**, 104 (10,4 %) con ₡12.000 y 69 (6,9 %) con ₡18.000. Es mucho más que el 2 % de referencia.
3. **Dicho al revés, cuánta gente tiene que usar la app.** Con 2 % de conversión y el anual de ₡14.000, cubrir operación y herramientas pide **unas 5.000 personas** si se suben 12 versiones al mes (lo medido) y **unas 7.400** con 30. Con lo de este mes (US$288), 10.000 y 14.200. Con 10.000 personas, 2 % y 50 % de renovación, el anual de ₡14.000 deja **₡1.122.000 en 3 años** (unos ₡374.000 al año) después de operación y herramientas (sin contador ni impuestos).
4. **A igual conversión, el precio mueve el equilibrio más que el tipo de cobro.** Si se suben 30 versiones al mes, un anual de ₡6.000 con 2 % de conversión **nunca** cubre ni la infraestructura: deja unos ₡95 al año por persona que usa la app, y cada persona cuesta unos ₡99 al año (unos ₡91 en bajar las versiones nuevas y ₡8 en peticiones). Con 12 versiones al mes cuesta unos ₡45 y sí alcanza. Ese costo baja si se suben menos versiones o si la app pesa menos (pendiente «Peso» de `CLAUDE.md`).
5. **El año 1 favorece al pago único; los años siguientes, no siempre.** En el año 1 un único de ₡18.000 deja lo mismo que un anual de ₡18.000. En 3 años, con 1.000 personas y 2 %:
   - con 50 % de renovación, el anual de ₡12.000 y el único de ₡18.000 quedan casi iguales (−₡2.456.000 contra −₡2.451.000), y el anual de ₡14.000 queda mejor que los dos (−₡2.356.000);
   - con 80 %, el único de ₡18.000 queda atrás (−₡2.628.000), porque la gente que se queda no vuelve a pagar.
   Por pagadora: el anual de ₡14.000 pasa al único de ₡18.000 en el **año 2**, con 50 % y con 80 % de renovación. **Cuanta más gente se queda, peor le va al pago único.**
6. **El pago único de ₡30.000 sale primero en casi todas las tablas, y no me lo creo.** Sale primero porque el modelo supone que a ₡30.000 paga la misma gente que a ₡14.000. Es 14 horas de salario mínimo de una sola vez, para gente con deudas.
7. **Mensual:** su resultado depende de un número inventado (6 meses de media). Mientras no haya una medición, no se puede decir que sea mejor ni peor.

## El precio: ₡14.000 al año

Wilmer, 14 oct, 1:55 p. m. CR: «anual creo que 14 mil me suena, es como un intermedio». Antes yo había elegido ₡12.000, con ₡18.000 como segundo precio para probar. **Estoy de acuerdo con ₡14.000 como precio central.** Por qué:

- **Lo que puede pagar este público.** ₡14.000 son 6,5 horas de salario mínimo al año, entre las 5,6 de ₡12.000 y las 8,3 de ₡18.000 (lo de Zaldo y Spendee). Supongo que a más horas, menos gente paga, y no sé cuánto menos.
- **Necesita menos gente que ₡12.000, si a los dos precios paga la misma gente (no lo sé):** 89 pagadoras de 1.000 en vez de 104, y unas 5.000 personas usando la app en vez de 6.200 (2 %, 12 versiones al mes).
- **Los gastos se repiten cada mes** (herramientas, Netlify). Un cobro que se renueva calza con eso. El anual de ₡14.000 pasa al único de ₡18.000 en el año 2.

**Esto es un juicio, no sale de las tablas.** Con la misma conversión, ₡18.000 y el único de ₡30.000 dejan más que ₡14.000, porque las tablas suponen que a cualquier precio paga la misma gente.

**Donde podemos estar equivocados:** la app es para salir de deudas. Si la gente se va cuando termina de pagar (renovación menor a 50 %), un pago único gana. Y si a ₡18.000 paga casi la misma gente que a ₡14.000, ₡18.000 gana. No hay forma de saberlo sin medir. Por eso las preguntas de cuánto y cómo pagar van en la beta.

Lo que no cambia con ningún modelo: **con unas 1.000 personas, ningún modelo cubre tus US$138 al mes en 3 años, ni con 5 % de conversión.** En el año 1, solo el único de ₡30.000 con 5 % los cubre. Para cubrirlos hacen falta miles de personas usando la app. Si después de la beta Claude baja a un plan de US$20 (herramientas de US$58), con ₡14.000 y 2 % harían falta unas 2.400 personas con 12 versiones al mes y 3.400 con 30 (cuenta aparte con `personas_necesarias` del script; no sé si ese plan te sirve para trabajar).

## Lo que sigue (propuesto, sin sí tuyo todavía)

1. **Una pregunta para la beta** (necesita tu visto bueno antes de usarla; con 5 a 8 personas sirve para razones, no para fijar un precio):
   - «¿Pagarías algo por tener el presupuesto y el respaldo? Sí / No / Depende de cuánto».
   - «¿Cuánto al año te parecería justo? ₡5.000 / ₡10.000 / ₡15.000 / ₡20.000 / Más». Escalones parejos de ₡5.000, sin ₡14.000 a propósito: si el precio que nos gusta va en el medio, la gente tiende a elegirlo y la beta solo confirmaría lo que ya pensamos.
   - «¿Cómo preferís pagar? Una vez al año / Una cuota al mes / Una sola vez para siempre».
   - «¿Con qué pagarías? SINPE Móvil / Tarjeta / Otro».
2. Confirmar con el banco si el débito directo sirve (ver `cobro-pro.md`), para saber si el mensual y la comisión del cobro son los del modelo.
3. Un contador: IVA y renta sobre lo que entre.

## Cómo llegué aquí

- Supuse que los gastos «mínimos» son operación más herramientas. Para la operación usé el extremo alto de cada rango de S5, y además un techo de 30 versiones al mes (supuesto, no medido) con las tarifas de S5, que S5 no pudo confirmar.
- Lo más débil: no hay datos propios de conversión ni de renovación, y el modelo usa la misma conversión a todos los precios y con todas las formas de cobro. Las capas B y C son supuestos o están vacías; la D ya tiene tus números (Weave con «creo»). Lo que sí se sostiene es el orden de magnitud: la operación sola se cubre con pocas decenas de pagadoras, y las herramientas piden miles de personas.
- Para escalas entre 1.000 y 10.000 (la tabla de personas necesarias) interpolé la fila de 10.000 de S5; es una estimación mía.
- Sesgo: las referencias de conversión (RevenueCat) son de apps en tiendas de EE. UU. y pueden no valer para una PWA en Costa Rica.
- Skills: `asodev-skills:monetization-strategy` (cargado para `cobro-pro.md`; de ahí rotular cada supuesto y no inventar conversión ni renovación). Los demás no aplicaban.

## Fuentes (evaluadas)

- Repo: `docs/investigacion/2026-10-05/finerd/servidor/S5-producto-ley-costo.md` §4.1–4.3 (costo de infraestructura; tarifas de Netlify sin confirmar, marcadas [R]); `docs/tablero/cobro-pro.md` (precios, horas de salario, comparables y fuentes externas ya evaluadas allí); `docs/tablero/para-el-libro.md` («299 credits», 13 oct, 11:14 p. m.); `docs/ESTADO.md` de la rama App (cuenta gratis y 10 deploys, 6 oct).
- [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps): el 2,1 % de freemium salió de un resumen de prensa de segunda mano; el informe está tras un formulario y **no lo abrí**. Es de apps de tiendas, no de un PWA.
- La comisión de 5 % + US$0,50 es de una reseña de un competidor ([Dodo Payments](https://dodopayments.com/blogs/lemonsqueezy-review)); un ejemplo, no el dato de ninguna pasarela de Costa Rica.
- El IVA de 13 % es de mi memoria (tarifa general de Costa Rica); **no lo comprobé** en una fuente.

## Revisión

- Versión 1 (commit `f5b0289`): revisión independiente (otro agente, con su propio script), 14 oct, 19:35–19:38Z: «no se entrega todavía». Hallazgos: el dominio se contaba dos veces; S5 usa 4–12 versiones y no el ritmo real; el año en que el anual de ₡12.000 pasa al único de ₡18.000 era el 3, no el 2; el rango de pagadoras con herramientas estaba mal; «a igual neto» debía ser «a igual conversión»; las tablas del año 1 favorecían al pago único; Netlify se contaba en dos capas; faltaba elegir una opción; porcentajes sin redondear igual que las pagadoras y con punto decimal. Esta versión 2 los atiende.
- Versión 2 (commit `6e8616e`): verificación del mismo revisor con un script nuevo, 14 oct, 19:44–19:47Z: todas las celdas calzan; «no se entrega todavía» por tres frases (lo de las herramientas sin decir «con 2 %»; el ritmo de 30 al mes dicho como medido; la elección presentada como si saliera de las tablas) y dos sesgos de la base estable sin declarar. También: la prueba `--prueba` solo cubre el costo de Netlify (el ingreso y los 3 años solo los comprobó su script). Esta versión 3 los atiende.
- Versión 3 (commit `a0d32bd`): los arreglos de texto no tuvieron otra revisión.
- Versión 4 (commit `ca553b1`): con tus herramientas (US$138 y US$288) y el anual de ₡14.000, más la tabla de personas necesarias con 12 versiones al mes. Verificación del mismo revisor, 14 oct, 19:57–19:59Z: todas las celdas y cifras calzan, también la de US$58; ninguna frase contradice las tablas; «se entrega» diciendo que la pregunta de la beta con ₡14.000 en el medio empujaba hacia ese precio. Dos menores: un argumento usaba la misma conversión a todo precio sin decirlo, y «después de pagar todo» dejaba fuera la capa C.
- Versión 5: escala de la pregunta de precio pareja (₡5.000 a ₡20.000) y los dos menores arreglados; sin otra revisión.
