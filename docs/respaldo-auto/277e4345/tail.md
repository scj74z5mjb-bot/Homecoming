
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
