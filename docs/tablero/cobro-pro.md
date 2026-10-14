# Cobrar el PRO: ¿mensual, anual o un solo pago?

Pedido de Wilmer, 14 oct 2026, 1:08 p. m. CR (19:08Z): «ok algo que si podemos buscar entonces, sería ver que tan conveniente es para nosotros cobrar mensual - anual - one time big fee».
Es una recomendación para el PRO de Homecoming en Costa Rica. **Lo legal (abogado, SUGEF, Hacienda) queda fuera**, para el fin de semana.
Versión 2 (14 oct, tarde): corrige el borrador después de la revisión independiente (ver «Revisión» al final). Lo que cambió: se agregaron dos comparables que ya estaban en el repo (Zaldo y finerd), el costo del servidor que ya estaba estimado, las cifras de SINPE (estaban mal citadas) y la recomendación.

## 1. Lo que ya está decidido y limita la respuesta

- No se cobra nada antes de consultar al abogado (spec 6e9 F, punto 5). En la beta el PRO entra y no se cobra; «cobrar» y «otro teléfono» están fuera de la beta (libro, fila BETA).
- La regla del PRO (Wilmer, 29 set): lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios ni los logros, y no da stickers. El respaldo automático, varios teléfonos y la pareja son PRO porque necesitan un servidor. El respaldo a mano sigue gratis.
- Hoy el PRO es el presupuesto («Anotá lo que gastás», vive en el teléfono, no necesita servidor) y, aparte, lo del servidor (respaldo cifrado, otros teléfonos, pareja). El servidor de respaldo está escrito para Netlify, **pero no se ha probado en Netlify real**.
- La app es una PWA fuera de las tiendas y sin cuentas: eso decide cómo se puede cobrar (sección 3).
- Wilmer pidió no pensar tanto en la fecha del 31 oct (aviso A028).

## 2. Qué cobran los comparables, en colones y en horas de trabajo

Hora de trabajo = salario mínimo 2026 del sector privado («no calificado genérico», ₡373.092,30 al mes; EY y Bloomberg Línea) ÷ 173, la misma regla de la app = **₡2.157 por hora**. Dólar: de esa misma nota sale ₡497 (₡373.092 ≈ US$751); **la tabla usa ₡500 redondeado**. Las horas no cambian al redondear.

| App | Precio | En colones (a ₡500) | Horas de salario mínimo |
|---|---|---|---|
| **Diquis** (tica, Android, sin conexión) | ₡499 al mes | ₡5.988 al año | 2,8 h al año |
| **Zaldo** (tica, lee los correos del banco) | US$4,99 al mes o US$35,88 al año (el anual es 60 % de pagar los 12 meses) | ₡2.495 al mes; ₡17.940 al año | 1,2 h al mes; 8,3 h al año |
| **finerd** (ucraniana; está en la App Store de CR, no conecta ningún banco de CR; es para quien ya sabe de finanzas) | US$14,99 **solo mensual**, 34 días gratis | ₡7.495 al mes | 3,5 h al mes |
| Spendee | US$35,99 al año; de por vida US$44,99 | ₡17.995; ₡22.495 | 8,3 h; 10 h |
| Wallet | de por vida US$29,99 | ₡14.995 | 7 h |
| Goodbudget Premium | US$79,99 al año (US$9,99 al mes) | ₡39.995 | 18 h |
| YNAB | US$109 al año (US$14,99 al mes) | ₡54.500 | 25 h |
| Copilot | US$95 al año (US$13 al mes) | ₡47.500 | 22 h |
| Monefy Premium | US$59,99 (el periodo no se dice) | ₡29.995 | 14 h |

- **Los comparables que se venden en CR (Diquis, Zaldo, finerd) cobran mensual.** Zaldo además ofrece anual con 40 % menos. Esto pesa contra descartar el mensual sin más.
- Casi todas las apps grandes cobran **la conexión al banco**, que Homecoming no puede dar sin servidor (`docs/investigacion/2026-09-28/6-apps-y-precios.md`). Un PRO de Homecoming no compite en lo que más se cobra.
- Límites de los datos: los precios de Zaldo salen del código de su página en GitHub (el sitio en vivo no abrió, 29 set); los de Diquis, de su fundador en El Financiero (jun 2026), con «medio centenar de usuarios»; los de finerd, de la App Store de CR. Los de YNAB, Copilot, Monefy, Wallet y Spendee no se pudieron repetir en la verificación del 28 set («úsense solo como rango»); los de Goodbudget (App Store de EE. UU.) y YNAB (página del fabricante) sí.
- **De por vida existe** en las apps pequeñas (Spendee, Wallet; PocketGuard US$149,99 contra US$74,99 al año, dato de un comparador sin confirmar). No encontré plan de por vida en YNAB, Copilot ni Monarch.

## 3. Cómo se cobraría desde Costa Rica (sin tienda)

Lo comprobado y lo que no:

- **SINPE Móvil:** al cierre de mayo de 2026 había **4.801.297 suscripciones activas** (CRHoy, 26 jun 2026, según el BCCR); el buscador lo resume como 1,29 por adulto, **eso no lo vi en la nota**. Es el riel más usado. El pago por SINPE Móvil lo manda la persona a mano.
- **Cobro periódico sin tarjeta:** el BCCR tiene el servicio **Débitos Directos** desde diciembre de 2001, para cobros periódicos (mensualidades, membresías) con una orden de domiciliación que firma la persona (página oficial del BCCR). **No comprobado** si un negocio pequeño puede usarlo, ni a través de qué banco, ni la comisión (depende de la entidad).
- **Tarjeta:** 73 % usa débito en compras en persona y 47 % usa tarjetas para compras en línea (Mastercard 2024, estudio de una marca de tarjetas). Hay pasarelas ticas (Tilopay, ONVO Pay) que cobran con tarjeta y SINPE; **no comprobado** si hacen cobros recurrentes ni qué cobran.
- **Stripe:** **no confirmado** que una persona o empresa tica pueda abrir cuenta. La documentación oficial hallada es de impuestos y dice que un negocio ubicado en Costa Rica no está soportado para recaudar impuestos; una guía de terceros dice que sí funciona. Se contradicen.
- **Paddle y Lemon Squeezy** (intermediarios que cobran por uno): **no confirmado** que paguen a Costa Rica. Una reseña de un competidor da la comisión de Lemon Squeezy como 5 % + US$0,50 por cobro; la uso solo como ejemplo del peso de una comisión fija.
- **Tema legal que toca el riel (fuera de este informe):** CRHoy dice que Hacienda prepara un decreto para que quien recibe pagos por SINPE Móvil registre esos números.
- **Falta algo propio de la app:** sin cuentas, hace falta un modo de que la app sepa «este teléfono pagó». Para un pago único basta un código que no caduca; para un plan anual o mensual hace falta además un vencimiento. Es trabajo de App y no se estimó aquí.

## 4. Las opciones contra lo que Homecoming es

Las filas marcadas «razonamiento» no son datos medidos.

| Qué importa | Mensual | Anual | Un solo pago |
|---|---|---|---|
| Se puede cobrar hoy en CR | Con tarjeta en pasarela con cobros recurrentes, o con débito directo (ninguno comprobado) | Tarjeta o SINPE a mano | Tarjeta o SINPE a mano |
| Lo que ya hacen los comparables ticos | **Lo que hacen los tres** | Zaldo | Ninguno de los tres |
| Peso de la comisión fija en un cobro chico (ejemplo de abajo) | Muy alto | Bajo | Bajo |
| Cuota inicial que debe pagar alguien con deudas (razonamiento) | La más chica | Mediana | La más grande |
| Entra plata repetida para el servidor (razonamiento) | Sí | Sí | No |
| Riesgo de que la persona no renueve | 12 decisiones al año (razonamiento) | 1 decisión al año; si paga por SINPE a mano, depende de que se acuerde (razonamiento) | Ninguno |
| Choca con lo que la app enseña (razonamiento) | Un gasto fijo más al mes | Un gasto fijo del año (la app llama «gastos del año» a los de una vez al año) | Poco |
| Trabajo extra en la app | Alto (cobro y vencimiento) | Medio (vencimiento) | Bajo (un código) |

**Una cuarta opción, que sale del propio informe:** el presupuesto no necesita servidor, así que se podría cobrar **un pago único por el presupuesto** y un plan anual solo por lo que sí cuesta (respaldo, otros teléfonos, pareja). No la recomiendo todavía: hoy «otro teléfono» está fuera de la beta y esto duplica las opciones para la persona. Queda anotada.

### La cuenta de la comisión fija

Supuesto: 5 % + ₡250 (US$0,50 a ₡500) por cobro. **Es un ejemplo con un solo dato secundario, no la comisión de nadie en CR.** Si las pasarelas ticas no tienen comisión fija, la diferencia se achica.

| Cobro | Comisión | Se pierde | Entra |
|---|---|---|---|
| Mensual ₡500, ×12 | ₡3.300 en el año | 55 % | ₡2.700 |
| Anual ₡6.000 | ₡550 | 9,2 % | ₡5.450 |
| Anual ₡9.900 | ₡745 | 7,5 % | ₡9.155 |
| Único ₡18.000 | ₡1.150 | 6,4 % | ₡16.850 |
| Único ₡30.000 | ₡1.750 | 5,8 % | ₡28.250 |

## 5. El costo del servidor (ya estaba estimado)

`docs/investigacion/2026-10-05/finerd/servidor/S5-producto-ley-costo.md` §4.3 estima, **con las tarifas de Netlify sin confirmar** (marcadas [R]: salen de resúmenes porque su documentación estaba bloqueada) y con avisos y correo incluidos aunque no estén construidos:

| Personas | Costo total al mes | Por persona al año (a ₡500) |
|---|---|---|
| 100 | US$1–6 | ₡60–360 |
| 1.000 | US$10–25 | ₡60–150 |
| 10.000 | US$41–91 | ₡25–55 |

- Quien lo mueve no es la cantidad de personas sino **las versiones por mes** (los deploys): con 20 versiones nuevas el plan gratis llega a su tope de 300 créditos y pausa el sitio, la app incluida. A Wilmer le quedan 299 créditos (13 oct).
- **Consecuencia para el precio (cuenta mía, con supuestos):** si el costo por persona al año es de ₡60–150 (caso de 1.000 personas) y paga una fracción *c* de las personas:
  - un anual de ₡6.000 cubre el servidor si *c* ≥ 1 a 2,5 %; uno de ₡12.000, si *c* ≥ 0,5 a 1,25 %;
  - un pago único de ₡18.000 cubre el servidor de todas las personas que esa pagadora representa durante 2,4 a 6 años con *c* = 2 %, y 6 a 15 años con *c* = 5 %;
  - a 100 personas el costo por persona es más alto (hasta ₡360 al año) y el pago único dura menos (cerca de 1 año con *c* = 2 %).
- Las cifras de conversión (*c*) **son supuestos míos, no datos**: no hay ninguna medición de cuánta gente pagaría.
- O sea: **el costo del servidor no descarta el pago único** (como decía el borrador); lo que lo hace menos atractivo al principio es que con pocas personas el costo es casi fijo, y que el dinero entra una sola vez.

## 6. Lo que no se sabe y decide la respuesta

1. **Cuánta gente pagaría algo.** No hay ni un dato. Con 5 a 8 personas en la beta no se mide un precio; solo se ve si pagarían algo y cómo.
2. **Si ONVO, Tilopay, el débito directo del BCCR, Stripe, Paddle o Lemon Squeezy** sirven a una persona tica que cobra una suscripción, y qué comisión tienen.
3. **El costo real de Netlify** (la estimación de arriba es [R]) y en qué plan está la cuenta de Wilmer.
4. **Impuestos y cómo se declara lo que entra:** fuera de este informe.
5. **Conversión mensual contra anual:** no hay ningún dato medido en lo que se pudo abrir. El informe de RevenueCat 2026 está tras un formulario; los resúmenes que salieron hablan de otra cosa (muros de pago duros en tiendas, no un PWA con versión gratis).

## 7. Recomendación (para el PRO, pensada para Costa Rica)

Lo que **cambiaría** esta recomendación: que ONVO, Tilopay o el débito directo permitan cobros mensuales sin comisión fija y que la beta muestre que la gente prefiere una cuota chica por mes (entonces el mensual sería razonable, como lo hacen Zaldo, finerd y Diquis); o que el costo de Netlify salga mucho más bajo de lo estimado (entonces sube el peso del pago único); o que nadie quiera pagar nada en la beta (entonces el precio no importa).

- **Por qué anual:** con pocas personas el costo del servidor es casi fijo y hace falta plata que vuelva; el anual cuesta menos al empezar que un pago grande; una baja al año duele menos que doce; y es lo que Zaldo ofrece junto al mensual (a 60 % de los 12 meses). Estas razones son de lógica, no medidas.
- **Por qué no mensual todavía:** el riel más usado (SINPE Móvil) no cobra solo, y el cobro automático (tarjeta recurrente o débito directo) está sin comprobar para un negocio como este. **Los tres comparables ticos cobran mensual**, así que si ese riel resulta posible, hay que volver a mirarlo.
- **Por qué no un pago único todavía:** con pocas personas el costo del servidor es casi fijo y el dinero entra una sola vez; un pago único de ₡18.000 a ₡30.000 es mucho de una vez para quien está endeudado; y si se vende a menos de 3 veces el anual se pierde a quien habría pagado el anual (la regla de 3 a 5 veces viene de vendedores de herramientas y de un desarrollador independiente, no de mediciones). Un pago único a 3 veces el anual o más es **razonable después**, con más de 1.000 personas y el costo medido.
- **Precio para probar: entre ₡6.000 y ₡18.000 al año** (2,8 a 8,3 horas de salario mínimo). El piso es lo que cobra Diquis y el techo es lo que cobran Zaldo y Spendee. **Es un rango de partida, no un precio medido.**
- **La regla del spec se respeta:** si el PRO vence, el plan y la matemática siguen gratis, el respaldo a mano sigue y lo que la persona anotó no se borra. Es una propuesta de diseño, no está en el spec.
- **Antes de cobrar nada (en este orden):**
  1. Probar el respaldo en Netlify real y medir el costo por persona (pendiente de App).
  2. Preguntarle a ONVO y Tilopay si hacen cobros recurrentes, qué cobran y si dan factura; mirar el débito directo con un banco; mirar si Stripe, Paddle o Lemon Squeezy pagan a CR.
  3. En la beta, una pregunta: «¿Pagarías por esto? ¿Cuánto y cada cuánto?». Con pocas personas sirve para ver razones, no para fijar el precio.
  4. Con el abogado: si «Apoyá Homecoming» por SINPE (que no desbloquea nada) sirve para medir si la gente paga antes de armar el cobro.
  5. Decidir con Wilmer el código «este teléfono pagó» y el vencimiento (trabajo de App).

**En una frase: el PRO se cobra una vez al año, en colones, entre ₡6.000 y ₡18.000; no se cobra por mes ni un pago grande hasta tener medido el costo del servidor y cuánta gente paga.**

## Cómo llegué aquí

- Supuse que «PRO» es lo que dice el spec y el libro hoy (presupuesto, respaldo automático, otros teléfonos, pareja) y que el público es el de la beta: gente con deudas, sin educación financiera.
- La comparación de precios sale de la investigación del 28 set y de las del 29 set y 5 oct del repo; no repetí sus precios. El borrador de hoy no las había leído todas: la revisión me lo marcó.
- Mis mayores dudas: no hay ningún dato propio de cuánto pagaría la gente; la estimación del servidor es [R]; la comisión de 5 % + US$0,50 es un ejemplo. La elección «anual» se apoya en razonamiento y en que Zaldo lo ofrece, **no en una medición**; con otros supuestos podría salir mensual o pago único.
- La primera versión recomendaba lo mismo pero por razones peores (decía que el servidor era de costo desconocido y que el mensual era claramente malo); la revisión independiente las corrigió.
- Sesgo de mi entrenamiento: las reglas de precios que conozco son de EE. UU. y de tiendas de apps; en CR pueden pesar más el SINPE y pagar una vez al año (el marchamo). No consideré el estatus de la persona más allá del salario mínimo.
- Skills: cargué `asodev-skills:monetization-strategy`; aplica a medias (está escrito para tiendas de apps y suscripciones de la App Store; Homecoming es una PWA fuera de la tienda). De ahí tomé la regla de no inventar conversión ni benchmarks y de rotular supuestos. El resto de la lista no aplicaba a un informe de investigación.

## Fuentes (evaluadas)

- Repo, rama App: `docs/investigacion/2026-09-28/6-apps-y-precios.md` y `verificacion/6-apps.md` (precios y reglas de las tiendas; con confianza por dato, cinco precios de EE. UU. sin repetir); `docs/investigacion/2026-09-29/comprobantes-verificacion.md` (Zaldo). Repo, rama Diseño: `docs/investigacion/2026-10-05/finerd/A1-finerd-hechos.md` (finerd) y `servidor/S5-producto-ley-costo.md` (costo del servidor, con las tarifas de Netlify sin confirmar).
- [Salario mínimo 2026, EY](https://www.ey.com/es_ce/technical/tax/tax-alerts/costa-rica-salario-minimo-2026) y [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/costa-rica/salario-minimo-2026-en-costa-rica-nuevos-montos-para-el-sector-privado/). Cifras oficiales repetidas por una firma de impuestos y un medio; confiables. Solo vi resúmenes del buscador, no la tabla oficial.
- [SINPE Móvil, CRHoy, jun 2026](https://crhoy.com/economia/transacciones-por-medio-de-sinpe-movil-superaron-los-%E2%82%A112-billones-durante-2025). Prensa que cita al BCCR; la revisión independiente la abrió y encontró la cifra de mayo 2026; no abrí la fuente del BCCR. (Una nota de El Financiero que usé en el borrador era de 2016 y la quité.)
- [Débitos Directos, BCCR](https://www.bccr.fi.cr/cr/es/sistema-de-pagos/servicios-sinpe/servicios-dirigidos-a-personas/debitos-directos.html). Fuente oficial; solo vi el resumen del buscador.
- [Mastercard 2024, preferencias de pago](https://www.mastercard.com/news/latin-america/es/sala-de-prensa/comunicados-de-prensa/pr-es/2024/junio/pagos-digitales-superan-al-efectivo-como-el-metodo-de-pago-preferido-por-los-costarricenses-revela-investigacion-de-mastercard). Estudio de una marca de tarjetas: tiene interés en que se use tarjeta. Solo vi el resumen.
- [Stripe, impuestos en Costa Rica](https://docs.stripe.com/tax/supported-countries/latin-america-and-caribbean/costa-rica). Oficial, pero es de impuestos; no responde si se abre cuenta.
- [Reseña de Lemon Squeezy, Dodo Payments](https://dodopayments.com/blogs/lemonsqueezy-review). **Es de un competidor**: sesgado; la uso solo para el ejemplo de la comisión.
- [Plan de por vida, Kinopio](https://kinopio.club/blog/posts/lifetime-plan/) y [glosario de Pricepush](https://pricepush.app/glossary/lifetime-purchase). Un desarrollador independiente y un vendedor de herramientas de precios: opiniones sin mediciones; solo vi resúmenes. Las reglas de «3 a 5 veces» y «2 a 12 veces» vienen de aquí.
- [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps). Informe grande tras formulario; no lo abrí. No sostiene nada de lo de arriba.
- [Costbench](https://costbench.com/software/personal-finance). Comparador con estilo de afiliados; sus precios chocan con los de la tienda. Solo un dato (PocketGuard) viene de ahí y va marcado sin confirmar.
- No abrieron desde mi herramienta de búsqueda: Stripe, Paddle, Lemon Squeezy, Netlify, Registro Nacional, BCCR, Tilopay y ONVO (la red los bloquea).

## Revisión

- Versión 1 (commit `67ddedc`): revisor independiente, 14 oct 19:13–19:17Z, veredicto «no se entrega todavía». Hallazgos: faltaban Zaldo y finerd; el costo del servidor ya estaba estimado; las cifras de SINPE estaban mal citadas; tipo de cambio inconsistente; la recomendación se pasaba de los datos; no mencionaba el débito directo de SINPE; la respuesta no iba al final. Esta versión 2 los atiende.
- Versión 2: **revisión pendiente** (ver el commit siguiente).
