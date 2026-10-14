# Proyección del cobro del PRO: ingresos contra gastos mínimos

Pedido de Wilmer, 14 oct 2026, 1:32 p. m. CR (19:32Z): «quiero tener una proyección y entender que puede ser mejor para nuestro modelo, aparte que hay que saber los gastos vs. que podría terminar ganando para por lo menos cubrir esos gastos mínimos».
Sigue a `docs/tablero/cobro-pro.md` (la recomendación de partida y las fuentes). Las tablas las genera `docs/tablero/proyeccion-pro.py` (solo biblioteca estándar): cambiá los parámetros del script y volvé a correrlo. `python3 docs/tablero/proyeccion-pro.py --prueba` comprueba que su modelo de Netlify da los mismos números que S5 (16 valores; falla si uno no calza). Solo prueba el costo de Netlify; el ingreso y los 3 años los comprobó el revisor con su propio script. **Lo legal e impositivo queda fuera**; el IVA de 13 % es un supuesto que hay que confirmar con un contador.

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

