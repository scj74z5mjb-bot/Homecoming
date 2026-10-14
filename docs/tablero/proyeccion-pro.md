# Proyección del cobro del PRO: ingresos contra gastos mínimos

Pedido de Wilmer, 14 oct 2026, 1:32 p. m. CR (19:32Z): «quiero tener una proyección y entender que puede ser mejor para nuestro modelo, aparte que hay que saber los gastos vs. que podría terminar ganando para por lo menos cubrir esos gastos mínimos».
Sigue a `docs/tablero/cobro-pro.md` (la recomendación de partida y las fuentes). Las tablas las genera `docs/tablero/proyeccion-pro.py` (solo biblioteca estándar): cambiá los parámetros del script y volvé a correrlo. `python3 docs/tablero/proyeccion-pro.py --prueba` comprueba que su modelo de Netlify da los mismos números que S5 (16 valores; falla si uno no calza). Solo prueba el costo de Netlify; el ingreso y los 3 años los comprobó el revisor con su propio script. **Lo legal e impositivo queda fuera**; el IVA de 13 % es un supuesto que hay que confirmar con un contador.

## Qué es y qué no es esto

- Es **una cuenta con supuestos a la vista**, no una predicción. No hay ninguna medición de cuánta gente usará la app ni de cuánta pagaría.
- Lo que sale del repo: el costo de infraestructura (estimación de Diseño, `S5-producto-ley-costo.md` §4.1–4.3; tarifas de Netlify sin confirmar, marcadas [R] en S5; dominio `.cr` de US$70 + IVA al año, sin confirmar) y los precios de los comparables. Los totales de S5 ya traen el dominio.
- **S5 calculó con 4 a 12 versiones al mes, y eso calza con lo medido:** 10 deploys en Netlify del 11 set al 6 oct, unos 12 al mes (`docs/ESTADO.md` de la rama App). Con las mismas tarifas de S5 calculé también **30 al mes como techo** (la fila que eligió S5: en el repo hubo 35 versiones, de v7.16 a v7.51, del 26 set al 2 oct, pero no se sabe cuántas llegaron a Netlify). **El 30 es un supuesto, no una medición.** Con 10.000 personas cuesta el doble (US$171–181 contra US$41–91), porque cada persona baja la app entera en cada versión.
- **Supuestos míos** (marcados SUPUESTO en el script): comisión de 5 % + ₡250 con tarjeta; IVA de 13 %; herramientas de trabajo de US$0, 100 y 200 al mes (**no son tus números**); mensual de ₡2.500 con 6 meses pagados de media; renovación del anual de 50 % y 80 %; conversión de 1 %, 2 % y 5 % (el 2 % sale de un resumen de segunda mano de RevenueCat para apps freemium, sin confirmar).
- **Para los 3 años juntos** supuse una base estable: cada año se va la misma parte de la gente que no renueva (50 % u 80 % se quedan) y llega igual cantidad de gente nueva. Con eso, el anual tiene cada año la misma cantidad de pagadoras, y el pago único, después del año 1, solo le cobra a la gente nueva. **Dos sesgos de ese supuesto:** (1) usa la misma renovación para «sigue pagando el anual» y para «sigue usando la app», como si quien sigue usándola siempre renovara; eso favorece al anual, porque mucha gente se queda con lo gratis; (2) el mensual queda en 6 meses de media con 50 % y con 80 %, y eso lo castiga en la tabla de 80 %.
- **Lo que el modelo NO hace:** supone la **misma conversión a cualquier precio y con cualquier forma de cobro**, y no es cierto: un precio más alto baja la conversión. Por eso las tablas dicen qué conversión *hace falta*; no cuál habrá. No cuenta tu tiempo ni gastos de una sola vez (abogado, marca, contador).

## Qué son los «gastos mínimos»

| Capa | Qué incluye | Número |
|---|---|---|
| A. Operación | Netlify, dominio, correo (Cloudflare) | Con 1.000 personas: US$10–25 al mes (S5, 4–12 versiones) o US$21–31 (30 versiones, cuenta mía con las tarifas de S5). Cloudflare va de US$0 a 5 como en el total de S5 §4.3, aunque S5 §4.2 lo pone en 0 con 1.000 personas |
| B. Cobrar | Comisión de la pasarela o del banco | Supuesto (5 % + ₡250); SINPE a mano: sin comisión, sin comprobar |
| C. Impuestos y papeles | IVA, renta, contador, abogado, marca | **Sin datos**; falta el contador y el abogado |
| D. Herramientas de desarrollo | Claude, ChatGPT, Astra, Weave, etc. | **Solo vos sabés el número** (ver abajo) |
| E. Tu tiempo | | No incluido |

**Lo que necesito de vos** para cerrar la capa D (una línea cada uno; si no lo sabés, «no sé»): cuánto pagás al mes por (1) tu plan de Claude, (2) ChatGPT, (3) Astra, (4) Weave o Figma, (5) cualquier otra herramienta fija. Netlify y el dominio van en la capa A: no los sumés aquí.

**Un piso posible:** con 20 versiones al mes o más, solo los deploys (15 créditos cada uno) llegan a los 300 créditos del plan gratis de Netlify, que **pausa el sitio entero** (S5 §4.1, [R]). Eso pediría el plan de US$9 aunque nadie use la app. Con unas 12 al mes, como hasta ahora, no pasa. El 6 oct la cuenta era la gratis (`docs/ESTADO.md` de App); el 13 oct, 11:14 p. m., dijiste «299 credits», y no sé si son los que quedan.

## Las tablas (salida del script)

### Gastos mínimos por mes

Dos ritmos de versiones: el de S5 (4 a 12 al mes) y 30 al mes, un techo que no está medido (en Netlify se midieron unos 12 al mes del 11 set al 6 oct). Cada versión la baja todo el mundo, así que con más gente cada versión cuesta más. Sin nadie usando la app, 30 versiones al mes ya piden el plan de US$9 (el gratis se pausa a los 300 créditos, 20 versiones).

| Personas que usan la app | Infraestructura, 4–12 versiones | Infraestructura, 30 versiones | 30 versiones + herramientas de US$100 | 30 versiones + herramientas de US$200 |
|---|---|---|---|---|
| 100 | US$1–6 (₡500–3.000) | US$10–15 (₡5.000–7.500) | US$110–115 | US$210–215 |
| 1.000 | US$10–25 (₡5.000–12.500) | US$21–31 (₡10.500–15.500) | US$121–131 | US$221–231 |
| 10.000 | US$41–91 (₡20.500–45.500) | US$171–181 (₡85.500–90.500) | US$271–281 | US$371–381 |

### Cuántas personas tienen que pagar para cubrir los gastos del año (cobro con tarjeta)

Se usa el extremo alto de cada rango. «Neto» = lo que queda de lo que paga una persona en un año, sin IVA ni comisión. Cada celda: pagadoras necesarias con 100 / 1.000 / 10.000 personas usando la app.

| Modelo | Neto por pagadora y año | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$100 | 30 versiones + US$200 |
|---|---|---|---|---|---|
| Anual ₡6.000 | ₡4.760 | 8 / 32 / 115 | 19 / 40 / 229 | 145 / 166 / 355 | 272 / 292 / 481 |
| Anual ₡12.000 | ₡9.769 | 4 / 16 / 56 | 10 / 20 / 112 | 71 / 81 / 173 | 133 / 142 / 234 |
| Anual ₡18.000 | ₡14.779 | 3 / 11 / 37 | 7 / 13 / 74 | 47 / 54 / 115 | 88 / 94 / 155 |
| Mensual ₡2.500 | ₡11.024 | 4 / 14 / 50 | 9 / 17 / 99 | 63 / 72 / 153 | 118 / 126 / 208 |
| Único ₡18.000 | ₡14.779 | 3 / 11 / 37 | 7 / 13 / 74 | 47 / 54 / 115 | 88 / 94 / 155 |
| Único ₡30.000 | ₡24.799 | 2 / 7 / 23 | 4 / 8 / 44 | 28 / 32 / 68 | 53 / 56 / 93 |

Lo mismo en porcentaje de las 1.000 personas (conversión que hace falta; sale de las pagadoras redondeadas hacia arriba):

| Modelo | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$100 | 30 versiones + US$200 |
|---|---|---|---|---|
| Anual ₡6.000 | 3,2 % | 4,0 % | 16,6 % | 29,2 % |
| Anual ₡12.000 | 1,6 % | 2,0 % | 8,1 % | 14,2 % |
| Anual ₡18.000 | 1,1 % | 1,3 % | 5,4 % | 9,4 % |
| Mensual ₡2.500 | 1,4 % | 1,7 % | 7,2 % | 12,6 % |
| Único ₡18.000 | 1,1 % | 1,3 % | 5,4 % | 9,4 % |
| Único ₡30.000 | 0,7 % | 0,8 % | 3,2 % | 5,6 % |

### Cuántas personas tienen que usar la app para cubrir el año (30 versiones, cobro con tarjeta)

Cada celda: personas usando la app (de cien en cien) para que lo que entra en un año cubra los gastos de ese año, con 2 % / 5 % de conversión. Para escalas que no son 100, 1.000 o 10.000, la infraestructura sale de interpolar la fila de 10.000 de S5 (estimación mía).

| Modelo | Solo infraestructura | + herramientas de US$100 | + herramientas de US$200 |
|---|---|---|---|
| Anual ₡6.000 | más de 200.000 / 700 | más de 200.000 / 5.100 | más de 200.000 / 9.400 |
| Anual ₡12.000 | 800 / 200 | 7.500 / 1.900 | 13.600 / 3.400 |
| Anual ₡18.000 | 600 / 200 | 3.700 / 1.200 | 6.800 / 2.100 |
| Mensual ₡2.500 | 800 / 200 | 5.800 / 1.600 | 10.700 / 3.000 |
| Único ₡18.000 | 600 / 200 | 3.700 / 1.200 | 6.800 / 2.100 |
| Único ₡30.000 | 200 / 100 | 1.900 / 700 | 3.300 / 1.200 |

Ojo: para el pago único es solo el año 1; los años siguientes solo paga la gente nueva (ver los 3 años).

### Resultado del año 1: 1.000 personas, herramientas de US$100 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡786.000. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −738 | −691 | −548 |
| Anual ₡12.000 | −688 | −591 | −298 |
| Anual ₡18.000 | −638 | −490 | −47 |
| Mensual ₡2.500 | −676 | −566 | −235 |
| Único ₡18.000 | −638 | −490 | −47 |
| Único ₡30.000 | −538 | −290 | 454 |

### Resultado de los 3 primeros años juntos, renovación 50 %: 1.000 personas, herramientas de US$100 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡2.358.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −2.215 | −2.072 | −1.644 |
| Anual ₡12.000 | −2.065 | −1.772 | −893 |
| Anual ₡18.000 | −1.915 | −1.471 | −141 |
| Mensual ₡2.500 | −2.027 | −1.697 | −704 |
| Único ₡18.000 | −2.062 | −1.767 | −880 |
| Único ₡30.000 | −1.862 | −1.366 | 122 |

### Resultado de los 3 primeros años juntos, renovación 80 %: 1.000 personas, herramientas de US$100 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡2.358.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −2.215 | −2.072 | −1.644 |
| Anual ₡12.000 | −2.065 | −1.772 | −893 |
| Anual ₡18.000 | −1.915 | −1.471 | −141 |
| Mensual ₡2.500 | −2.027 | −1.697 | −704 |
| Único ₡18.000 | −2.151 | −1.944 | −1.323 |
| Único ₡30.000 | −2.011 | −1.664 | −622 |

### Resultado de los 3 primeros años juntos, renovación 50 %: 10.000 personas, herramientas de US$100 al mes, 30 versiones (cobro con tarjeta)

Gasto: ₡5.058.000 (3 años). Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | −3.630 | −2.202 | 2.082 |
| Anual ₡12.000 | −2.127 | 804 | 9.596 |
| Anual ₡18.000 | −624 | 3.810 | 17.111 |
| Mensual ₡2.500 | −1.751 | 1.557 | 11.479 |
| Único ₡18.000 | −2.102 | 854 | 9.721 |
| Único ₡30.000 | −98 | 4.861 | 19.741 |

### Lo que deja cada pagadora nueva con los años (neto, cobro con tarjeta)

Para el anual depende de cuánta gente renueva (SUPUESTO: 50 % y 80 %); el pago único y el mensual se pagan una vez (el mensual, 6 meses de media, SUPUESTO).

| Modelo | Año 1 | Año 2 | Año 3 | Año 5 |
|---|---|---|---|---|
| Anual ₡6.000, renueva 50 % | ₡4.760 | ₡7.140 | ₡8.330 | ₡9.222 |
| Anual ₡6.000, renueva 80 % | ₡4.760 | ₡8.568 | ₡11.614 | ₡16.000 |
| Anual ₡12.000, renueva 50 % | ₡9.769 | ₡14.654 | ₡17.097 | ₡18.928 |
| Anual ₡12.000, renueva 80 % | ₡9.769 | ₡17.585 | ₡23.838 | ₡32.841 |
| Anual ₡18.000, renueva 50 % | ₡14.779 | ₡22.169 | ₡25.864 | ₡28.635 |
| Anual ₡18.000, renueva 80 % | ₡14.779 | ₡26.603 | ₡36.061 | ₡49.682 |
| Mensual ₡2.500 | ₡11.024 | ₡11.024 | ₡11.024 | ₡11.024 |
| Único ₡18.000 | ₡14.779 | ₡14.779 | ₡14.779 | ₡14.779 |
| Único ₡30.000 | ₡24.799 | ₡24.799 | ₡24.799 | ₡24.799 |

- Anual ₡6.000 con 50 % de renovación: nunca pasa al único ₡18.000 (tope por pagadora: ₡9.519).
- Anual ₡6.000 con 80 % de renovación: pasa al único ₡18.000 en el año 5 (tope por pagadora: ₡23.799).
- Anual ₡12.000 con 50 % de renovación: pasa al único ₡18.000 en el año 3 (tope por pagadora: ₡19.539).
- Anual ₡12.000 con 80 % de renovación: pasa al único ₡18.000 en el año 2 (tope por pagadora: ₡48.847).
- Anual ₡12.000 con 50 % de renovación: nunca pasa al único ₡30.000 (tope por pagadora: ₡19.539).
- Anual ₡12.000 con 80 % de renovación: pasa al único ₡30.000 en el año 4 (tope por pagadora: ₡48.847).


## Lo que dicen las tablas

1. **La operación sola es barata, pero depende de cuántas versiones se suben.** Con 1.000 personas cuesta US$10–25 al mes con 4 a 12 versiones y US$21–31 con 30. Con un anual de ₡12.000 la cubren **16 a 20 pagadoras (1,6 a 2,0 % de las 1.000)**. Con 20 versiones al mes o más hay un piso de US$9 aunque nadie use la app (arriba).
2. **Las herramientas son las que cambian todo.** Con herramientas de US$100 al mes y 1.000 personas hacen falta **32 a 166 pagadoras (3,2 a 16,6 %)**, según el modelo: 81 (8,1 %) con el anual de ₡12.000 y 54 (5,4 %) con el anual o el único de ₡18.000. Es mucho más que el 2 % de referencia. Dicho al revés: con 2 % de conversión, cubrir US$100 de herramientas pide **unas 7.500 personas usando la app** con el anual de ₡12.000, 3.700 con ₡18.000 y 5.800 con el mensual.
3. **A igual conversión, el precio mueve el equilibrio más que el tipo de cobro.** Si se suben 30 versiones al mes, un anual de ₡6.000 con 2 % de conversión **nunca** cubre ni la infraestructura: deja unos ₡95 al año por persona que usa la app, y cada persona cuesta unos ₡99 al año (unos ₡91 en bajar las versiones nuevas y ₡8 en peticiones). Con 12 versiones al mes cuesta unos ₡45 y sí alcanza. Ese costo baja si se suben menos versiones o si la app pesa menos (pendiente «Peso» de `CLAUDE.md`).
4. **El año 1 favorece al pago único; los años siguientes, no siempre.** En el año 1 un único de ₡18.000 deja lo mismo que un anual de ₡18.000. En 3 años, con 1.000 personas y 2 %:
   - con 50 % de renovación, el anual de ₡12.000 y el único de ₡18.000 quedan casi iguales (−₡1.772.000 contra −₡1.767.000);
   - con 80 %, el único de ₡18.000 queda atrás (−₡1.944.000), porque la gente que se queda no vuelve a pagar.
   Por pagadora: el anual de ₡12.000 pasa al único de ₡18.000 en el **año 3** con 50 % de renovación y en el año 2 con 80 %. **Cuanta más gente se queda, peor le va al pago único.**
5. **El pago único de ₡30.000 sale primero en casi todas las tablas, y no me lo creo.** Sale primero porque el modelo supone que a ₡30.000 paga la misma gente que a ₡12.000. Es 14 horas de salario mínimo de una sola vez, para gente con deudas.
6. **Mensual:** su resultado depende de un número inventado (6 meses de media). Mientras no haya una medición, no se puede decir que sea mejor ni peor.

## Mi elección

**Anual de ₡12.000 como precio central, con ₡18.000 como el otro precio que se prueba.** El mensual se agrega al lado cuando haya cobro automático comprobado, como dice `cobro-pro.md`.

**Esta elección es un juicio mío, no sale de las tablas.** Con la misma conversión, el anual de ₡18.000 le gana al de ₡12.000 en todas las tablas, y el único de ₡30.000 le gana en todas las de 3 años, también con 80 % de renovación. Las tablas no pueden elegir el precio, porque suponen que a cualquier precio paga la misma gente. Mi juicio sale de tres cosas:

- **Lo que puede pagar este público.** ₡12.000 son 5,6 horas de salario mínimo al año; ₡18.000, 8,3 horas (lo de Zaldo y Spendee); ₡30.000 de una vez, 14 horas, para gente con deudas. Supongo que a más horas, menos gente paga, y no sé cuánto menos. Por eso ₡18.000 va como segundo precio que se prueba, y ₡30.000 queda fuera hasta medir.
- **Los gastos se repiten cada mes** (herramientas, Netlify). Un cobro que se renueva calza con eso. El único de ₡18.000 empata con el anual de ₡12.000 a los 3 años con 50 % de renovación y queda atrás con 80 %.
- **₡6.000 se queda corto.** Con la misma conversión necesita el doble de pagadoras que ₡12.000, y con 30 versiones al mes no cubre ni lo que cuesta cada persona. Aquí uso el mismo supuesto de igual conversión que no le acepto al ₡30.000; la diferencia es que bajar de ₡12.000 a ₡6.000 es bajar de 5,6 a 2,8 horas, y no creo que eso duplique a la gente que paga. Tampoco lo sé.

**Donde puedo estar equivocado:** la app es para salir de deudas. Si la gente se va cuando termina de pagar (renovación menor a 50 %), el único de ₡18.000 gana. Y si a ₡18.000 o ₡30.000 paga casi la misma gente que a ₡12.000, esos precios ganan. No hay forma de saberlo sin medir. Por eso las preguntas de cuánto y cómo pagar van en la beta.

Lo que no cambia con ningún modelo: **con unas 1.000 personas y 2 % de conversión, la app cubre su operación, pero no US$100 de herramientas al mes.** (Con 5 %, solo el único de ₡30.000 los cubre.) Para eso hace falta más gente (miles) o más conversión. Tu lista de herramientas (arriba) dice cuánto falta de verdad.

## Lo que sigue (propuesto, sin sí tuyo todavía)

1. **Tu lista de gastos de herramientas** (arriba) para correr el modelo con tus números.
2. **Una pregunta para la beta** (necesita tu visto bueno antes de usarla; con 5 a 8 personas sirve para razones, no para fijar un precio):
   - «¿Pagarías algo por tener el presupuesto y el respaldo? Sí / No / Depende de cuánto».
   - «¿Cuánto al año te parecería justo? ₡3.000 / ₡6.000 / ₡12.000 / ₡18.000 / Más».
   - «¿Cómo preferís pagar? Una vez al año / Una cuota al mes / Una sola vez para siempre».
   - «¿Con qué pagarías? SINPE Móvil / Tarjeta / Otro».
3. Confirmar con el banco si el débito directo sirve (ver `cobro-pro.md`), para saber si el mensual y la comisión del cobro son los del modelo.
4. Un contador: IVA y renta sobre lo que entre.

## Cómo llegué aquí

- Supuse que los gastos «mínimos» son operación más herramientas. Para la operación usé el extremo alto de cada rango de S5, y además un techo de 30 versiones al mes (supuesto, no medido) con las tarifas de S5, que S5 no pudo confirmar.
- Lo más débil: no hay datos propios de conversión ni de renovación, y el modelo usa la misma conversión a todos los precios y con todas las formas de cobro. Las capas B, C y D son supuestos o están vacías. Lo que sí se sostiene es el orden de magnitud: la operación sola se cubre con pocas decenas de pagadoras, y las herramientas piden miles de personas.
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
- Versión 3: los arreglos de texto no tuvieron otra revisión.
