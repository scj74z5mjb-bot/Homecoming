# Proyección del cobro del PRO: ingresos contra gastos mínimos

Pedido de Wilmer, 14 oct 2026, 1:32 p. m. CR (19:32Z): «quiero tener una proyección y entender que puede ser mejor para nuestro modelo, aparte que hay que saber los gastos vs. que podría terminar ganando para por lo menos cubrir esos gastos mínimos».
Sigue a `docs/tablero/cobro-pro.md` (la recomendación de partida y las fuentes). Las tablas las genera `docs/tablero/proyeccion-pro.py` (solo biblioteca estándar): cambiá los parámetros del script y volvé a correrlo. **Lo legal e impositivo queda fuera**; el IVA de 13 % es un supuesto que hay que confirmar con un contador.

## Qué es y qué no es esto

- Es **una cuenta con supuestos a la vista**, no una predicción. No hay ninguna medición de cuánta gente usará la app ni de cuánta pagaría.
- Lo que sale del repo: el costo de infraestructura (estimación de Diseño, `S5-producto-ley-costo.md` §4.3; tarifas de Netlify sin confirmar; dominio `.cr` de US$70 al año, sin confirmar) y los precios de los comparables.
- **Supuestos míos** (marcados SUPUESTO en el script): comisión de 5 % + ₡250 con tarjeta; IVA de 13 %; herramientas de trabajo de US$0, 100 y 200 al mes (**no son tus números**); mensual de ₡2.500 con 6 meses pagados de media; renovación del anual de 50 % y 80 %; conversión de 1 %, 2 % y 5 % (el 2 % sale de un resumen de segunda mano de RevenueCat para apps freemium, sin confirmar).
- **Lo que el modelo NO hace:** supone la **misma conversión a cualquier precio**, y no es cierto: un precio más alto baja la conversión. Por eso las tablas dicen qué conversión *hace falta*; no cuál habrá. Tampoco modela crecimiento mes a mes: las personas son las que usan la app durante el año. No cuenta tu tiempo ni gastos de una sola vez (abogado, marca, contador).

## Qué son los «gastos mínimos»

| Capa | Qué incluye | Número |
|---|---|---|
| A. Operación | Netlify, dominio, correo (Cloudflare), si hace falta | Estimado en el repo: US$16–31 al mes con 1.000 personas |
| B. Cobrar | Comisión de la pasarela o del banco | Supuesto (5 % + ₡250); SINPE a mano: sin comisión, sin comprobar |
| C. Impuestos y papeles | IVA, renta, contador, abogado, marca | **Sin datos**; falta el contador y el abogado |
| D. Herramientas de desarrollo | Claude, ChatGPT, Astra, Weave, Netlify si pasa a pago, etc. | **Solo vos sabés el número** (ver abajo) |
| E. Tu tiempo | | No incluido |

**Lo que necesito de vos** para cerrar la capa D (una línea cada uno; si no lo sabés, «no sé»): cuánto pagás al mes por (1) tu plan de Claude, (2) ChatGPT, (3) Astra, (4) Weave o Figma, (5) el plan de Netlify de la cuenta y si ya pagás dominio, (6) cualquier otra herramienta fija.

## Las tablas (salida del script)

### Gastos mínimos por mes

| Personas que usan la app | Infraestructura (US$/mes) | Con herramientas de US$100 | Con herramientas de US$200 |
|---|---|---|---|
| 100 | US$7–12 (₡3.417–5.917) | US$107–112 (₡53.417–55.917) | US$207–212 (₡103.417–105.917) |
| 1.000 | US$16–31 (₡7.917–15.417) | US$116–131 (₡57.917–65.417) | US$216–231 (₡107.917–115.417) |
| 10.000 | US$47–97 (₡23.417–48.417) | US$147–197 (₡73.417–98.417) | US$247–297 (₡123.417–148.417) |

### Cuántas personas tienen que pagar para cubrir los gastos del año (cobro con tarjeta)

Se usa el extremo alto de la infraestructura de cada escala. «Neto» = lo que queda de lo que paga una persona en el año 1, sin IVA ni comisión. Cada celda: pagadoras necesarias con 100 / 1.000 / 10.000 personas usando la app.

| Modelo | Neto por pagadora | Solo infraestructura | Con herramientas de US$100 | Con herramientas de US$200 |
|---|---|---|---|---|
| Anual ₡6.000 | ₡4.760 | 15 / 39 / 123 | 141 / 165 / 249 | 268 / 291 / 375 |
| Anual ₡12.000 | ₡9.769 | 8 / 19 / 60 | 69 / 81 / 121 | 131 / 142 / 183 |
| Anual ₡18.000 | ₡14.779 | 5 / 13 / 40 | 46 / 54 / 80 | 86 / 94 / 121 |
| Mensual ₡2.500 | ₡11.024 | 7 / 17 / 53 | 61 / 72 / 108 | 116 / 126 / 162 |
| Único ₡18.000 | ₡14.779 | 5 / 13 / 40 | 46 / 54 / 80 | 86 / 94 / 121 |
| Único ₡30.000 | ₡24.799 | 3 / 8 / 24 | 28 / 32 / 48 | 52 / 56 / 72 |

En porcentaje de las 1.000 personas (conversión que hace falta, cobro con tarjeta):

| Modelo | Solo infraestructura | Con herramientas de US$100 | Con herramientas de US$200 |
|---|---|---|---|
| Anual ₡6.000 | 3.9 % | 16.5 % | 29.1 % |
| Anual ₡12.000 | 1.9 % | 8.0 % | 14.2 % |
| Anual ₡18.000 | 1.3 % | 5.3 % | 9.4 % |
| Mensual ₡2.500 | 1.7 % | 7.1 % | 12.6 % |
| Único ₡18.000 | 1.3 % | 5.3 % | 9.4 % |
| Único ₡30.000 | 0.7 % | 3.2 % | 5.6 % |

### Resultado del año 1 con 1.000 personas, herramientas de US$0 al mes (cobro con tarjeta)

Gasto del año: ₡185.000. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | -137 | -90 | 53 |
| Anual ₡12.000 | -87 | 10 | 303 |
| Anual ₡18.000 | -37 | 111 | 554 |
| Mensual ₡2.500 | -75 | 35 | 366 |
| Único ₡18.000 | -37 | 111 | 554 |
| Único ₡30.000 | 63 | 311 | 1.055 |

### Resultado del año 1 con 1.000 personas, herramientas de US$100 al mes (cobro con tarjeta)

Gasto del año: ₡785.000. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | -737 | -690 | -547 |
| Anual ₡12.000 | -687 | -590 | -297 |
| Anual ₡18.000 | -637 | -489 | -46 |
| Mensual ₡2.500 | -675 | -565 | -234 |
| Único ₡18.000 | -637 | -489 | -46 |
| Único ₡30.000 | -537 | -289 | 455 |

### Resultado del año 1 con 10.000 personas, herramientas de US$100 al mes (cobro con tarjeta)

Gasto del año: ₡1.181.000. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).

| Modelo | Conversión 1 % | 2 % | 5 % |
|---|---|---|---|
| Anual ₡6.000 | -705 | -229 | 1.199 |
| Anual ₡12.000 | -204 | 773 | 3.704 |
| Anual ₡18.000 | 297 | 1.775 | 6.209 |
| Mensual ₡2.500 | -79 | 1.024 | 4.331 |
| Único ₡18.000 | 297 | 1.775 | 6.209 |
| Único ₡30.000 | 1.299 | 3.779 | 11.218 |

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

- El anual de ₡6.000 con 50 % de renovación llega como máximo a ₡9.519 por pagadora; nunca alcanza al único de ₡18.000.
- El anual de ₡6.000 con 80 % de renovación llega como máximo a ₡23.799 por pagadora; alcanza al único de ₡18.000 en el año 5.


## Lo que dicen las tablas

1. **La operación sola es barata.** Con 1.000 personas usando la app cuesta US$16–31 al mes (₡8.000–15.000). Para cubrirla con un anual de ₡12.000 hacen falta unas **19 pagadoras, 1,9 % de las 1.000**; con el mensual de ₡2.500, 17 (1,7 %); con un único de ₡18.000, 13 (1,3 %). Con 100 personas son 8 pagadoras con el anual de ₡12.000.
2. **Los gastos de herramientas son los que cambian todo.** Con herramientas de US$100 al mes, las mismas 1.000 personas necesitan **54 a 165 pagadoras (5,3 a 16,5 %)**, según el modelo: mucho más que el 2 % de referencia. A 1.000 personas, la app cubre su operación, pero **no** cubre un presupuesto de herramientas de US$100 al mes salvo con conversión alta o con un precio alto. Con 10.000 personas y 2 % de conversión, el anual de ₡12.000 deja ₡773.000 al año después de herramientas de US$100 al mes.
3. **El precio mueve el equilibrio más que el tipo de cobro.** A igual neto por pagadora, el anual de ₡12.000, el mensual de ₡2.500 (con 6 meses) y el único de ₡18.000 cubren la operación con 13 a 19 pagadoras de 1.000. Un anual de ₡6.000 necesita 39 (3,9 %) solo para la operación; **₡12.000 es un punto de prueba central más razonable que ₡6.000** (la recomendación de `cobro-pro.md` dejaba el rango de ₡6.000 a ₡18.000). Pero esto supone la misma conversión a cualquier precio: sin medir, no se sabe si ₡12.000 convierte igual que ₡6.000.
4. **Lo que importa para anual contra pago único es cuánta gente renueva**, y no se sabe. Con 50 % de renovación, un anual de ₡6.000 nunca llega a lo que deja un único de ₡18.000; con 80 %, llega en el año 5. Un anual de ₡12.000 con 50 % de renovación pasa a un único de ₡18.000 en el año 2. Si se espera que la gente se vaya pronto, conviene el pago único (o un anual caro); si se espera que se quede años, el anual.
5. **Mensual:** su resultado depende de un número inventado (6 meses de media). Mientras no haya una medición, no se puede decir que sea mejor ni peor.
6. **La escala pesa más que el modelo.** De 1.000 a 10.000 personas, la cantidad de pagadoras necesarias para cubrir la operación pasa de 19 a 60, pero el porcentaje baja de 1,9 % a 0,6 %. El crecimiento de personas que usan la app, gratis, es lo que más mueve que alcance.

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

- Supuse que los gastos «mínimos» son operación más herramientas, y que el costo de infraestructura estimado en el repo (con tarifas sin confirmar) es el extremo alto de cada escala.
- Lo más débil: no hay datos de conversión ni de renovación propios, y el modelo usa la misma conversión a todos los precios. Las capas B, C y D son supuestos o están vacías. Con otros supuestos, las cifras cambian mucho; lo que sí se sostiene es el orden de magnitud: la operación sola se cubre con pocas decenas de pagadoras, y las herramientas son las que piden escala.
- Sesgo: las referencias de conversión (RevenueCat) son de apps en tiendas de EE. UU. y pueden no valer para una PWA en CR.
- Skills: ninguno aplicaba a esto más allá de `asodev-skills:monetization-strategy` (ya cargado en `cobro-pro.md`; de ahí la regla de rotular supuestos).

## Fuentes (evaluadas)

- Repo: `docs/investigacion/2026-10-05/finerd/servidor/S5-producto-ley-costo.md` §4.1–4.3 (costo de infraestructura; tarifas de Netlify sin confirmar, marcadas [R]); `docs/tablero/cobro-pro.md` (precios, comparables, fuentes externas ya evaluadas allí).
- [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps): el 2,1 % de freemium salió de un resumen de prensa de segunda mano; el informe está tras un formulario y **no lo abrí**. Es de apps de tiendas, no de un PWA.
- La comisión de 5 % + US$0,50 es de una reseña de un competidor ([Dodo Payments](https://dodopayments.com/blogs/lemonsqueezy-review)); un ejemplo, no el dato de ninguna pasarela de CR.
- El IVA de 13 % es de mi memoria (tarifa general de Costa Rica); **no lo comprobé** en una fuente.

## Revisión

(pendiente)
