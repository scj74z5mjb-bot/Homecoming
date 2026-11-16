# Claude Personal Finance contra Homecoming

Hecho el 6 nov 2026, 05:35 UTC (5 nov, 23:35 hora de Costa Rica). Hilo «Comparar Homecoming con Claude finance».

## Conflicto de interés

Soy un modelo de Anthropic. Anthropic hizo este producto. Eso puede empujarme a dos errores: hablar bien del producto, o quitarle peso a la amenaza para no parecer parcial. Por eso cada dato de abajo sale de una página que leí, con su enlace. Donde no comprobé algo, lo digo.

## Qué es, según las fuentes de Anthropic

Nombre oficial: **Personal Finance in Claude**. En septiembre la prensa lo reportó con el nombre «Claude Money» (fuente 5, filtración sin confirmar).

- **Fecha:** anunciado el 5 nov 2026. Beta que se va abriendo de a poco.
- **Quién lo tiene:** solo en Estados Unidos, solo planes pagados Pro, Max y Ultra. No está en Free, Team ni Enterprise.
- **Bancos:** solo bancos de Estados Unidos, por medio de Plaid. Fuera de Estados Unidos, la sección no aparece. La ayuda lo dice así: «You can link US banks only» y «Outside the US […] Personal Finance doesn't appear».
- **Qué lee:** nombre del banco y de cada cuenta, últimos cuatro dígitos, saldos, límites de crédito y hasta dos años de movimientos. Hasta 16 bancos.
- **Qué NO lee:** en préstamos y tarjetas lee el saldo y el límite, **no la tasa ni las condiciones** («not holdings, trades, rates, or terms»).
- **Solo lectura:** no mueve, no paga, no invierte. No da consejo de inversión.
- **Qué hace:**
  - Una página con widgets: gastos, flujo de caja, cuentas, suscripciones, pagos que vienen, presupuestos y frases cortas de Claude.
  - Preguntas libres: «¿en qué se me fue la plata este mes?», «¿cuánto me queda antes del pago?», «¿estoy gastando más de lo que gano?».
  - Encuentra cobros dobles, comisiones y cuentas que suben.
  - Explica términos como la tasa anual (APR) y suma el interés que pagaste este año.
  - Arma gráficos, un calendario de lo que vence o un tablero a pedido.
- **Privacidad:** las conversaciones dentro de la sección no se usan para entrenar. Afuera, valen los ajustes de cada persona. Los datos pasan por Anthropic, sus proveedores de nube y Plaid.
- **Sin anuncios:** no vende tarjetas, préstamos ni cuentas propias.
- **Lo que viene:** Anthropic dice que es «un primer paso» y que explora trabajar con profesionales con licencia y bancos. **No anuncia otros países ni fechas.**

## Punto por punto

| Tema | Claude Personal Finance | Homecoming | ¿Se solapa? |
|---|---|---|---|
| País y moneda | Estados Unidos, dólares, bancos de EE. UU. | Costa Rica, colones (y dólares) | **No.** En Costa Rica no funciona. |
| De dónde salen los datos | Del banco, automático, por Plaid | El usuario los escribe. Todo queda en el teléfono | **No.** Es lo opuesto. |
| Cuenta y servidor | Cuenta de Claude, plan pagado, datos en la nube | Sin cuenta, sin servidor | **No.** |
| «¿En qué se me fue la plata?» | Sí, automático, con dos años de movimientos | Gratis: anotar gastos a mano y «Pegar lo del banco». Lo anotado baja «Lo que te queda» (spec 6ad.1) | **Sí, en la idea.** Ellos lo sacan del banco; en Homecoming lo escribís o lo pegás. |
| «¿Cuánto me queda antes del pago?» | Sí, en el ejemplo del anuncio | Gratis: «Lo básico hasta tu día de pago» y las quincenas «Primera» y «Segunda» (6ad.1) | **Sí, en la idea.** |
| Presupuesto por grupos | Widgets con presupuestos | PRO: lo básico repartido en 5 grupos con monto, color y barritas (6ad.1) | **Parcial.** |
| Calendario de lo que vence | Sí, a pedido | Recordatorios .ics y «¿Ya pagaste?» | **Parcial.** |
| Explicar la tasa y lo que te costó | Sí, en el chat: suma el interés que te cobraron | Tasa «No la sé» con el tope del BCCR. El historial de cada deuda dice «Bajó X · intereses Y» por pago, pero no hay total del año | **Parcial.** Ellos no leen la tasa de los préstamos (lo dice la ayuda). No sé cómo explican la tasa sin leerla; el anuncio no lo dice. |
| Plan para salir de deudas (bola de nieve o avalancha) | **No aparece** en el anuncio ni en la ayuda | Centro del producto, con motor probado contra `mathcheck.py` | **No** como producto. Ver la nota de abajo. |
| Deuda en horas de vida | No | Sí, es la idea central | **No.** |
| Fondo de emergencia en meses | No aparece. Solo «¿cuánto podría ahorrar al mes?» | Sí | **No.** |
| Costa Rica: tope BCCR, microcréditos, minicuotas, aguinaldo, marchamo, quincena por ley | No | Sí | **No.** |
| Logros, stickers, arte tico, para gente sin educación financiera | No. Es un chat | Sí | **No.** |
| Sin anuncios ni productos propios | Sí | Sí | **Sí**, en el mensaje de confianza. |
| Precio | Plan pagado de Claude (no comprobé hoy el precio) | Gratis; PRO a US$4,99 al mes o US$29,99 al año, elegido por Wil el 31 oct (spec 6ad.1). En la beta no se cobra | **No.** |

**Nota honesta sobre el plan de deudas.** Cualquier persona puede escribirle a Claude o a ChatGPT «armame una bola de nieve con estas deudas» y recibir algo. Eso ya pasaba antes del 5 nov. Lo que no hay es un producto que lo haga con un motor fijo y probado, en colones, con las reglas de Costa Rica. Esa es la diferencia real, no la idea en sí.

## Lo que Claude hace y Homecoming no

1. **Datos automáticos del banco.** Es la mayor ventaja de ellos. Homecoming le pide al usuario escribir todo.
2. **Detectar cosas raras:** cobros dobles, comisiones, suscripciones olvidadas.
3. **Preguntas libres** sobre dos años de historial.

El punto 1 confirma que la gente quiere no escribir a mano. Homecoming ya tiene un paso en esa dirección: «Pegar lo del banco» está construido y es gratis (spec 6ad.1; en `beta-prueba` el interruptor `HC_PEGAR` está en `true`). Lo que queda para después es probar la lectura con 15 avisos reales de 5 bancos (P057).

## Lo que vos sentís y lo que dicen las fuentes

Decís que hicieron públicas muchas cosas que ibas a lanzar. Con lo que leí, eso es cierto solo para una parte: «ver en qué se te va la plata», presupuestos y «cuánto me queda antes del pago». Esa parte es real: es justo lo que Homecoming hizo gratis el 31 oct. Lo que hace distinto a Homecoming no está en el anuncio: la deuda en horas, el plan de pago, el fondo en meses, Costa Rica, sin cuenta ni banco, y el diseño para gente sin educación financiera.

El riesgo real no es este producto hoy, porque en Costa Rica no funciona. El riesgo es que el «preguntale a una IA por tu plata» se vuelva normal. Eso le sube la vara a Homecoming en una cosa: tiene que ser más simple y más confiable que abrir un chat. Según TechCrunch, OpenAI sacó algo parecido en mayo; no lo comprobé en una fuente primaria.

## Recomendación para la beta (semana del 10 nov)

1. **No cambiar el alcance de la beta.** Nada de lo anunciado obliga a mover una fila de PENDIENTES.md. Meter conexión con bancos ahora rompería «todo vive en el teléfono». Además, Claude solo conecta bancos de EE. UU. No comprobé si Plaid llega a bancos de Costa Rica.
2. **Usar la diferencia en la narrativa**, sin nombrar a Anthropic ni a Claude: «Sin conectar tu banco. Sin cuenta. En colones. Para salir de deudas, no solo para mirarlas.» Nombrar a otra marca en publicidad necesita consulta legal primero.
3. **Anotar para después de la beta** (fila nueva en Tablero, si querés): un total de «cuánto te costó en intereses este año», porque es la pregunta que Anthropic eligió para su anuncio. Hoy la app tiene el dato pago por pago en el historial, pero no el total (0 coincidencias en `app/index.html` de `beta-prueba`). Es matemática nueva: va con pregunta.

## Cómo llegué aquí

- Leí el anuncio y la página de ayuda de Anthropic completos. Son la fuente primaria. Los artículos de prensa solo los vi como resultados de búsqueda.
- No pude abrir la documentación de Plaid (el proxy la bloqueó). Que no haya bancos de Costa Rica lo saco de la ayuda de Anthropic («US banks only»), no de Plaid.
- No comprobé el precio actual del plan Pro.
- Lo de Homecoming sale del spec de `beta-prueba` (v7.103) y de PENDIENTES.md (rama de Tablero), leídos hoy con `git show`. La primera versión usó el spec de la rama de App, que estaba viejo (20 oct). El revisor lo encontró y lo corregí.
- Revisión independiente: un agente del grande, effort high, 6 nov 05:37 UTC. Encontró 1 falla grave (el spec viejo) y 7 menores; todas corregidas.
- Sesgo: soy de Anthropic (ver arriba). Además, las fuentes son en inglés y del mercado de Estados Unidos; no encontré cobertura de Costa Rica.

## Fuentes

1. **Anthropic, «Introducing Personal Finance in Claude»**, 5 nov 2026. https://claude.com/resources/articles/introducing-personal-finance-in-claude · Primaria. Es marketing de la empresa: muestra el mejor caso. Aun así nombra límites (errores, solo lectura).
2. **Anthropic Help Center, «Use Personal Finance in Claude»**. https://support.claude.com/en/articles/18185620-use-personal-finance-with-claude · Primaria y la más confiable para los límites (solo EE. UU., no lee tasas, hasta 16 bancos). Puede cambiar sin aviso; leída el 6 nov 05:30 UTC.
3. **TechCrunch**, 5 nov 2026. https://techcrunch.com/2026/11/05/claude-can-now-analyze-your-spending-with-its-new-personal-finance-tool/ · Secundaria, medio de tecnología serio. Solo vi el resumen de la búsqueda; de ahí sale lo de OpenAI en mayo, sin comprobar.
4. **MacRumors** y **9to5Mac**, 5 nov 2026. https://www.macrumors.com/2026/11/05/claude-personal-finance/ · https://9to5mac.com/2026/11/05/anthropic-upgrades-claude-with-new-personal-finance-feature/ · Secundarias, de noticias de Apple. Solo confirman la fecha; no las leí.
5. **TestingCatalog** y **BleepingComputer** (septiembre, filtración de «Claude Money»). https://testingcatalog.com/anthropic-prepares-claude-money-for-personal-finance · https://bleepingcomputer.com/news/artificial-intelligence/anthropic-wants-claude-to-analyze-your-bank-account-and-financial-data · Antes del lanzamiento; las reemplazan las fuentes 1 y 2. No las uso para ningún dato.
6. **Plaid, lista de bancos**. https://plaid.com/docs/institutions/ · No la pude abrir (bloqueo del proxy, error 403).
