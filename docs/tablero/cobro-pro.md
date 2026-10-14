# Cobrar el PRO: ¿mensual, anual o un solo pago?

Pedido de Wilmer, 14 oct 2026, 1:08 p. m. CR (19:08Z): «ok algo que si podemos buscar entonces, sería ver que tan conveniente es para nosotros cobrar mensual - anual - one time big fee».
Hecho el 14 oct 2026 en el hilo de Tablero (borrador a la 1:13 p. m. CR). Es una recomendación para el PRO en Costa Rica. **Lo legal (abogado, SUGEF, Hacienda) queda fuera**, para el fin de semana.

Estado: **sin revisión independiente todavía** cuando se escribió; el veredicto va al final, en «Revisión».

## 1. Lo que ya está decidido y limita la respuesta

- No se cobra nada antes de consultar al abogado (spec 6e9 F, punto 5). En la beta el PRO es gratis y abierto (spec; libro BETA-PRO: «Entra»).
- La regla del PRO (Wilmer, 29 set): lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios ni los logros, y no da stickers. El respaldo automático, varios teléfonos y la pareja son PRO porque necesitan un servidor que cuesta. El respaldo a mano sigue gratis.
- Hoy el PRO es: el presupuesto («Anotá lo que gastás», que vive en el teléfono y no cuesta servidor) y, aparte, lo del servidor (respaldo cifrado, otros teléfonos, pareja). El servidor de respaldo está escrito para Netlify (funciones y Blobs) pero **no se ha probado en Netlify real** (paquetes 3 y 4 del respaldo).
- La app es una PWA fuera de las tiendas, sin cuentas. Eso decide cómo se puede cobrar (sección 3).
- Wilmer dijo que no se piense tanto en la fecha del 31 oct (14 oct, 04:43Z).

## 2. Qué cobra el mercado (puesto en colones y en horas de trabajo)

Hora de trabajo = salario mínimo del sector privado 2026 para «no calificado genérico», ₡373.092,30 al mes (EY; Bloomberg Línea), dividido entre 173 (la misma regla de la app) = **₡2.157 por hora**. Dólar: ₡497, sacado de esa misma nota (₡373.092 ≈ US$751); es una aproximación.

| App | Precio (App Store de EE. UU., 28 set) | En colones | En horas de salario mínimo |
|---|---|---|---|
| YNAB | US$109 al año (US$14,99 al mes) | ≈ ₡54.500 | 25 h |
| Copilot | US$95 al año (US$13 al mes) | ≈ ₡47.500 | 22 h |
| Goodbudget Premium | US$79,99 al año (US$9,99 al mes) | ≈ ₡40.000 | 18 h |
| Monefy Premium | US$59,99 (el periodo no se dice) | ≈ ₡30.000 | 14 h |
| Spendee | US$35,99 al año (US$5,99 al mes); de por vida US$44,99 | ≈ ₡18.000; ≈ ₡22.500 | 8 h; 10 h |
| Wallet | de por vida US$29,99 | ≈ ₡15.000 | 7 h |
| Diquis (tica, Android, sin conexión) | ₡499 al mes | ₡5.988 al año | 2,8 h |

- Casi todas cobran **la conexión al banco**, que Homecoming no puede dar sin servidor (investigación del 28 set, `docs/investigacion/2026-09-28/6-apps-y-precios.md`). Un PRO de Homecoming no compite en lo que más se cobra.
- La verificación de esa investigación **no pudo repetir** los precios de YNAB, Copilot, Monefy, Wallet y Spendee (la tienda respondió 429): «úsense solo como rango». Los de Goodbudget y YNAB (página del fabricante) sí se confirmaron.
- **De por vida existe** en las apps pequeñas (Spendee, Wallet; PocketGuard US$149,99 contra US$74,99 al año, dato de un comparador sin confirmar). No encontré plan de por vida en YNAB, Copilot ni Monarch.
- El único comparable tico es Diquis, y lo dice su fundador (El Financiero, junio 2026), con «medio centenar de usuarios». No es una prueba de que la gente pague ₡499.

## 3. Cómo se cobraría desde Costa Rica (sin tienda)

Lo que se pudo comprobar y lo que no:

- **SINPE Móvil:** 4.474.758 suscripciones activas en octubre de 2025 y 745,5 millones de transacciones en 2025 (BCCR, vía prensa). Es el riel más usado, pero **no cobra solo cada mes**: la persona manda el pago a mano. Sirve para un pago único o anual; no sirve para una mensualidad automática.
- **Tarjeta:** el 73 % usa débito para compras en persona y el 47 % usa tarjetas para compras en línea (Mastercard 2024, estudio de una marca de tarjetas). Hay pasarelas ticas (Tilopay, ONVO Pay) que cobran con tarjeta y SINPE; **no se pudo comprobar** si ONVO o Tilopay hacen cobros recurrentes ni sus comisiones.
- **Stripe:** **no confirmado** que una persona o empresa tica pueda abrir cuenta. La documentación oficial hallada (de impuestos) dice que un negocio ubicado en Costa Rica no está soportado para recaudar impuestos, y una guía de terceros dice que sí funciona; se contradicen.
- **Paddle y Lemon Squeezy** (cobran como intermediarios): **no confirmado** que paguen a Costa Rica. Una reseña de un competidor da la comisión de Lemon Squeezy como 5 % + US$0,50 por cobro; la uso solo como ejemplo del peso de la comisión fija.
- **Falta algo propio de la app:** sin cuentas, hace falta un modo de que la app sepa «este teléfono pagó». Para un pago único basta un código que no caduca; para un plan anual o mensual hace falta además una fecha de vencimiento. Eso es trabajo de App y no se pidió ni se estimó aquí.

## 4. Las tres opciones contra lo que Homecoming es

| Qué importa | Mensual | Anual | Un solo pago grande |
|---|---|---|---|
| Se puede cobrar hoy en CR | Solo con tarjeta en pasarela que haga cobros recurrentes (no confirmado) | Tarjeta o SINPE a mano | Tarjeta o SINPE a mano |
| Peso de la comisión fija en un cobro chico | Muy alto (ver cuenta abajo) | Bajo | Bajo |
| Se parece a lo que Homecoming le dice a la gente | Mal: la app enseña a recortar gastos fijos del mes, y esto agrega uno | Regular | Bien: «pagás una vez» |
| Quien más lo necesita puede pagarlo | Sí, cuota chica | Sí si el precio es bajo | **No**: pedirle un pago grande de una vez a alguien con deudas |
| Plata que entra de forma repetida para sostener el servidor | Sí | Sí | **No**: el servidor cuesta cada mes para siempre |
| Trabajo extra en la app | Alto (cobro y vencimiento) | Medio (vencimiento) | Bajo (un código) |
| Riesgo si hay pocos clientes | Muchas bajas (12 oportunidades al año) | Una baja al año | Nada vuelve |

### La cuenta de la comisión fija

Supuesto: comisión de 5 % + ₡250 por cobro (US$0,50) como la de la reseña de Lemon Squeezy. **Es un ejemplo con un solo dato secundario, no la comisión de nadie en CR.**

| Cobro | Comisión | Se pierde | Entra |
|---|---|---|---|
| Mensual ₡500, ×12 | ₡3.300 en el año | 55 % | ₡2.700 |
| Anual ₡6.000 | ₡550 | 9,2 % | ₡5.450 |
| Anual ₡9.900 | ₡745 | 7,5 % | ₡9.155 |
| Único ₡18.000 | ₡1.150 | 6,4 % | ₡16.850 |
| Único ₡30.000 | ₡1.750 | 5,8 % | ₡28.250 |

Un cobro mensual de unos ₡500 deja **la mitad** de lo que deja un cobro anual del mismo total. Si las pasarelas ticas no tienen comisión fija, la diferencia se achica. Eso hay que preguntárselo a ellas.

### Un solo pago: cuánto

Las reglas que circulan para el plan de por vida dicen entre 3 y 5 veces el anual; datos de RevenueCat citados de segunda mano van de 2 a 12 veces; un desarrollador independiente (Kinopio) usa unas 3 veces y lo explica con cuánto dura un cliente. Son opiniones de gente que vende, no mediciones. Con un anual de ₡6.000 a ₡12.000 (2,8 a 5,6 horas de salario mínimo), un solo pago de 3 veces sería ₡18.000 a ₡36.000 (8 a 17 horas): del tamaño de Spendee de por vida (10 horas) o Wallet (7 horas).

## 5. Lo que no se sabe y decide la respuesta

1. **Cuánto cuesta el servidor por persona.** Sin eso no se puede poner precio a un pago único ni saber si el anual cubre el servidor. Se sabe solo después de probar el respaldo en Netlify real. Los datos de créditos de Netlify son contradictorios en el repo (App dice que el despliegue de rama no cobra; Diseño, que cada subida cuesta 15) y la documentación de Netlify no abre desde este entorno.
2. **Cuánta gente pagaría algo.** No hay ni un dato. Con 5 a 8 personas en la beta no se mide un precio; solo se mide si pagarían algo y cómo.
3. **Si ONVO o Tilopay hacen cobros recurrentes y qué comisión cobran**, y si Stripe, Paddle o Lemon Squeezy pagan a CR.
4. **Cómo declara y cobra impuestos** lo que entra (contador, Hacienda): fuera de este informe.
5. Los datos de conversión de mensual contra anual: **no hay ninguno medido** en lo que se pudo abrir. El informe de RevenueCat 2026 está tras un formulario y los resúmenes que salieron hablan de otra cosa (muros de pago duros en tiendas, no un PWA con versión gratis).

## 6. Recomendación (para el PRO, pensada para Costa Rica)

**Anual, en colones, como plan principal.** No ofrecer mensual al empezar. Un solo pago grande, solo más adelante y solo si se mide que el servidor cuesta poco por persona.

- **Por qué no mensual:** el riel más usado en CR (SINPE Móvil) no cobra solo; la comisión fija se come la mitad de un cobro de ₡500; la app le pide a la gente recortar gastos fijos y esto agrega uno; y no hay datos de que alguien pague una mensualidad.
- **Por qué anual y no un solo pago:** el servidor cuesta cada mes y el pago único no lo cubre si la persona se queda años; el anual es chico para alguien con deudas; y una baja al año duele menos que doce. Un pago grande le pide mucho justo a quien más lo necesita.
- **Precio para probar:** entre ₡6.000 y ₡12.000 al año (2,8 a 5,6 horas de salario mínimo). El techo queda por debajo de Spendee anual (₡18.000) y el piso es lo que cobra Diquis. **Es un rango de partida, no un precio medido.**
- **Un pago único después:** solo con un precio de 3 veces el anual o más, y solo si el costo del servidor por persona resulta bajo. Si se vende a menos, se pierde justo a los clientes que habrían pagado el anual.
- **La regla del spec se respeta en los dos casos:** si el PRO vence, el plan y la matemática siguen gratis, el respaldo a mano sigue y lo que la persona anotó no se borra. Esto es una propuesta de diseño, no está en el spec.
- **Antes de cobrar nada (en este orden):**
  1. Probar el respaldo en Netlify real y sacar el costo por persona (pendiente de App).
  2. Preguntarle a ONVO y Tilopay si hacen cobros recurrentes, qué cobran y si dan factura; mirar si Stripe, Paddle o Lemon Squeezy pagan a CR.
  3. En la beta, una pregunta: «¿Pagarías por esto? ¿Cómo, en qué fecha del año?» y si prefiere pagar una vez al año o una vez para siempre. Con pocas personas sirve para ver razones, no para fijar el precio.
  4. Con el abogado: si «Apoyá Homecoming» por SINPE (que no desbloquea nada) se puede usar para medir si la gente paga, antes de armar el cobro.
  5. Decidir con Wilmer el código «este teléfono pagó» y el vencimiento (trabajo de App).
- **Qué cambiaría mi recomendación:** si ONVO o Tilopay hacen cobros recurrentes sin comisión fija y la beta muestra que la gente prefiere cuota mensual, el mensual sería razonable; si el servidor resulta casi gratis, subiría el peso del pago único; si nadie paga nada en la beta, el precio no importa y no hay PRO que cobrar.

## Cómo llegué aquí

- Supuse que «PRO» es lo que dice el spec y el libro hoy (presupuesto, respaldo automático, otros teléfonos, pareja) y que el público es el de la beta: gente con deudas, sin educación financiera.
- La comparación de precios sale de una investigación del 28 set, con sus propios límites; no la repetí.
- Mis mayores dudas: no hay ningún dato propio de cuánto pagaría la gente ni de cuánto cuesta el servidor, y la comisión de 5 % + US$0,50 es un ejemplo, no un dato de CR. «Mensual es peor» sale de la cuenta de la comisión y de que SINPE no cobra solo; «anual mejor que un solo pago» sale de que el servidor tiene un costo repetido, y eso es un razonamiento, no una medición.
- Sesgo de mi entrenamiento: las apps y las reglas de precios que conozco son de EE. UU.; en CR los hábitos de pago (SINPE, pagar anual el marchamo) pueden pesar más de lo que puse. No consideré el estatus de la persona más allá del salario mínimo.

## Fuentes (evaluadas)

- `docs/investigacion/2026-09-28/6-apps-y-precios.md` y `verificacion/6-apps.md` (rama App). Investigación propia con confianza por dato; los precios de EE. UU. de cinco apps quedaron sin repetir.
- [Salario mínimo 2026, EY](https://www.ey.com/es_ce/technical/tax/tax-alerts/costa-rica-salario-minimo-2026) y [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/costa-rica/salario-minimo-2026-en-costa-rica-nuevos-montos-para-el-sector-privado/). Cifras oficiales repetidas por una firma de impuestos y un medio; confiables. Solo vi el resumen del buscador, no la tabla oficial.
- [SINPE Móvil, CRHoy](https://crhoy.com/economia/transacciones-por-medio-de-sinpe-movil-superaron-los-%E2%82%A112-billones-durante-2025) y [El Financiero](https://www.elfinancierocr.com/finanzas/sinpe-movil-sigue-creciendo-y-tres-bancos-lideran-volumen-de-transacciones/633VRFN2JNDEXF3O2IVPBWPKXM/story). Prensa que cita al BCCR; las dos difieren en el total anual (¢12 y ¢12,6 billones). No abrí el BCCR.
- [Mastercard 2024, preferencias de pago](https://www.mastercard.com/news/latin-america/es/sala-de-prensa/comunicados-de-prensa/pr-es/2024/junio/pagos-digitales-superan-al-efectivo-como-el-metodo-de-pago-preferido-por-los-costarricenses-revela-investigacion-de-mastercard). Estudio de una marca de tarjetas: tiene interés en que se use tarjeta. Solo vi el resumen.
- [Stripe, impuestos en Costa Rica](https://docs.stripe.com/tax/supported-countries/latin-america-and-caribbean/costa-rica). Oficial, pero es de impuestos; no responde si se abre cuenta.
- [Reseña de Lemon Squeezy, Dodo Payments](https://dodopayments.com/blogs/lemonsqueezy-review). **Es de un competidor**: sesgado; la uso solo para el ejemplo de la comisión.
- [Plan de por vida, Kinopio](https://kinopio.club/blog/posts/lifetime-plan/) y [glosario de Pricepush](https://pricepush.app/glossary/lifetime-purchase). Un desarrollador independiente y un vendedor de herramientas de precios: opiniones, sin mediciones; solo vi resúmenes.
- [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps). Informe grande, tras formulario; no lo abrí. No sostiene nada de lo de arriba.
- [Costbench, precios de apps de presupuesto](https://costbench.com/software/personal-finance). Sitio comparador con estilo de afiliados; sus precios chocan con los de la tienda. **No lo usé para decidir.**
- No abrieron desde este entorno: sitios de Stripe, Paddle, Lemon Squeezy, Netlify, el Registro Nacional, BCCR y las páginas de Tilopay y ONVO (la red lo bloquea).

## Revisión

(pendiente)
