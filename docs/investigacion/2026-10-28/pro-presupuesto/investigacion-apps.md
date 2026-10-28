# Cómo muestran otras apps el presupuesto del mes por categoría

Investigación para el rediseño del presupuesto PRO de Homecoming. 28 oct 2026.
Solo investigué; no toqué el repo.

## Cómo leer este informe

- **Visto (página):** leí la página del fabricante yo mismo.
- **Visto (buscador):** no pude abrir la página (dominio bloqueado o no la intenté); sale
  del resumen del buscador. Más débil: puede resumir mal.
- **Inferido:** lo deduzco de los pasos de la ayuda. **No verificado:** sin fuente.

**Ningún conteo de toques lo vi en un teléfono.** Salen de los pasos de la ayuda, un
toque por botón; escribir el monto va aparte («+ dígitos»).

Bloqueados aquí: `www.spendee.com`, `help.spendee.com`, `support.budgetbakers.com`,
`www.monefy.com`. Para leerlos directo hay que permitirlos en la red de la sesión.

## 1. YNAB (EE. UU.)

**Dónde va el monto.** Lista de filas. Cada categoría vive en un grupo («Category Group»).
Cada fila tiene tres columnas: Assigned (lo asignado este mes), Activity (lo gastado) y
Available (lo que queda). En el teléfono, tocar una categoría abre un teclado de números
para escribir lo asignado. El monto se pone **por categoría y por mes**. Los «Targets»
(metas) lo repiten cada mes y alimentan «Auto-Assign». Arriba hay un banner verde
«Ready to Assign»: plata que todavía no tiene categoría.
Fuente: glosario y guía de asignar (visto, página y buscador).

**Gastado contra planeado.** Una pastilla de color en Available y una barra por fila.
- Verde: alcanza; meta al día.
- Amarillo: falta plata para la meta, o se gastó con tarjeta sin tenerla.
- Rojo: se gastó más efectivo del que había. «Red means immediate action is needed».
- Gris: en cero.
- Barra: tono claro = gastado, oscuro = lo que queda; parte roja = lo que se pasó.
- **Lo que sobra pasa al mes siguiente** («Money left in the Available column at the end
  of the month will carry over»). Lo negativo no pasa: se resta de Ready to Assign.
Fuente: «Colors and Icons», «Progress Bars», glosario (visto, página).

**Toques para anotar un gasto.** Botón + (1) → dígitos → Done (2) → elegir categoría
(3–4) → Save (5). La ayuda no dice si el comercio es obligatorio. Atajo: dejar
presionada la categoría en Plan → «Add Transaction». También dejar presionado el ícono
de la app abre la entrada directo. **≈5 toques + dígitos, inferido.**

## 2. Monefy (origen europeo; no verifiqué el país)

**Dónde va el monto.** Casi no hay presupuesto por categoría. La pantalla principal es
una **dona** con los íconos de las categorías alrededor. El «modo presupuesto» se
activa en Ajustes → Balance → Budget mode, y pone **un solo tope para todo el mes**
(o semana). Una guía de Monefy dice que no tiene presupuesto por categoría; un sitio de
terceros dice que sí. Me quedo con la de Monefy, pero queda en duda.
Fuente: centro de ayuda de Monefy (visto, buscador); reseña en Google Play citada por el
buscador (secundaria).

**Gastado contra planeado.** Con el modo presupuesto, la dona muestra un **anillo verde
con el porcentaje que queda**. No encontré qué color usa cuando te pasás.
Fuente: centro de ayuda (visto, buscador). Color al pasarse: no verificado.

**Toques.** Ayuda oficial: botón rojo «−» (1) → dígitos → tocar ícono de categoría (2).
La categoría va **de último** y cierra la entrada. Reseñas: también se puede tocar
primero el ícono alrededor de la dona, escribir el monto y confirmar. La App Store
dice «It's done in one click, because you do not need to fill anything except the
expense amount». **2 toques + dígitos, inferido.** Es la entrada más corta que encontré.
Fuente: App Store (visto, página); ayuda (visto, buscador); Screensdesign y Gerald
(secundarias).

## 3. Spendee (República Checa)

**Dónde va el monto.** Lista de presupuestos. Cada uno: una o varias categorías (o
«todos los gastos»), un monto, cada cuánto se repite y qué billeteras cuenta. **Gratis:
solo 1 presupuesto**; los de pago, sin límite.
Fuente: «Budgets – Spendee Help Center» (visto, buscador).

**Gastado contra planeado.** Avisos al 75 % y al 90 %. Dice **cuánto podés gastar por
día** para no pasarte. Reseñas: barras de colores con porcentaje. No encontré si lo que
sobra pasa al otro mes.
Fuente: ayuda (visto, buscador); barras: Wealthrocket y Lifehack (secundarias).

**Toques.** La App Store dice que desde la v6.0 agregar es «a single-screen flow» y que
el widget agrega «in one tap». Cult of Mac (vieja): abrir → «add new» → monto →
categoría. **≈3 toques + dígitos, inferido de una fuente secundaria vieja.**
Fuente: App Store (visto, página); Cult of Mac (secundaria, fecha no clara).

## 4. Wallet de BudgetBakers (República Checa)

**Dónde va el monto.** Presupuestos aparte, en la pestaña Planning (iOS) o el menú
(Android) → Budgets → +. Se arman por **categorías (lo recomendado)**, cuentas o
etiquetas. Piden no traslapar presupuestos. Semanal, mensual o de período propio;
recurrente o de una vez.
Fuente: «Setup Budgets» (visto, buscador); página de Budgets de BudgetBakers (visto,
página).

**Gastado contra planeado.** Cada presupuesto tiene «Overview»: **Spent y Remaining**,
más una proyección de lo que vas a gastar en el período. Avisa cuando te acercás al
tope. El mapa del sitio menciona «rollovers», pero no lo pude confirmar en una página.
Colores: no verificado.
Fuente: «Setup Budgets» (visto, buscador); App Store FR, nota v5.7.3 «Forecasted spend
breakdown» (visto, página); llms.txt de BudgetBakers (visto, página, solo un resumen).

**Toques.** **No verificado.** Ni su ayuda ni su web dicen los pasos de una entrada a
mano. No invento un número.

## 5. Costa Rica (lo que se ve sin cuenta)

**BAC Credomatic – «Mis Finanzas».** Salió en 2021 en Banca Móvil. Clasificaba solo los
movimientos de la tarjeta y la cuenta en **12 categorías y 48 subcategorías**
(alimentación, transporte, hogar, salud, servicios…). Mostraba **gráficos con monto y
porcentaje por categoría**. Era seguimiento, no presupuesto: no encontré un monto
planeado. **Una página de ayuda de BAC dice que la deshabilitaron** de Banca Móvil; la
App Store todavía la menciona. No sé si existe hoy.
Fuente: Delfino.cr 2021 (prensa); tutoriales y ayuda de BAC (visto, buscador).

**BCR – «Sobres electrónicos».** Es lo más cercano a un presupuesto en un banco tico.
Desde BCR Móvil u Oficina Virtual partís el saldo de una cuenta en **sobres con nombre y
categoría** (transporte, salud, educación, súper, viajes…). Los cargás y descargás
cuando querés, sin costo, y ganan intereses. Se puede programar la carga en la Oficina
Virtual. Es **plata apartada de verdad**, no un tope sobre lo gastado: no lleva cuenta
de lo que gastaste en el súper. El BCR también tiene una «Calculadora Presupuesto» web
(vivienda, servicios, alimentación, transporte, salud, entretenimiento, seguros); no
pude ver cómo funciona.
Fuente: blog mibcr.com, La República, Delfino 2025 (visto, buscador). Todo es material
del mismo banco.

**Banco Nacional (BN Móvil).** Solo «gráficas de consumo» de las tarjetas. No encontré
presupuesto. Fuente: App Store (visto, buscador).

**Banco Popular, Davivienda CR.** No encontré nada de presupuesto que se vea sin cuenta.
Un artículo de La República menciona un «simulador de presupuesto» del Banco Popular,
pero el medio es colombiano y no queda claro de cuál Banco Popular habla. No verificado.

**Zaldo (mizaldo.com, app tica).** Web, no app de tienda. Lee los avisos que tu banco te
manda a Gmail (BAC, BN, BCR, Promerica, Davivienda…), los categoriza por comercio y
compara con **«el presupuesto que definiste»** en colones y dólares. También acepta
entradas a mano. No encontré cómo se ve el presupuesto. Fuente: mizaldo.com y su
complemento de Gmail (visto, buscador). Es el sitio del propio vendedor.

**Cooperativas.** No encontré herramientas de presupuesto de cooperativas ticas.

## 6. Latinoamérica y Asia

**Mobills (Brasil).** El presupuesto es un «Planejamento Mensal»: primero ponés el
**ingreso del mes y cuánto querés ahorrar**, después **repartís el resto entre
categorías**. Si queda plata sin repartir aparece «Categorias restantes». Si las
subcategorías suman más que el total, no te deja crear el plan. Seguimiento: **barra por
categoría** y aviso cerca del tope. Toques para un gasto: + (1) → «Despesa» (2) →
dígitos → «concluído» (3) → categoría (4–5) → guardar (6). **≈6 toques + dígitos,
inferido de fuentes secundarias.**
Fuente: Zendesk de Mobills (visto, buscador); blog de Mobills; Canaltech (secundaria).

**Organizze (Brasil).** «Limite de gastos»: un + al lado de **cada categoría o
subcategoría**, con monto **por mes**. En Android hay un botón «Adicionar limite de
gastos» en la pantalla de inicio. El total suma las categorías. Avisa cuando te
acercás. Las metas salen en la pantalla principal. Colores y toques: no verificados.
Fuente: ayuda.organizze.com.br (visto, buscador).

**Money Lover (Vietnam).** El que mejor documenta la barra. Presupuesto por categoría de
gasto, semanal, mensual, trimestral o propio; se renueva solo. Cada uno muestra
**Spent, Left y Overspent**. Barra: **gris** sin movimientos; **verde** debajo del 75 %;
**naranja** del 75 % al tope; **rojo** al llegar o pasarse. Avisos al 50, 80 y 100 %.
Toques: no verificados.
Fuente: note.moneylover.me (visto, buscador). Es el blog del vendedor.

**Walnut / Axio (India).** Lee los SMS del banco, categoriza solo; presupuesto mensual y
gasto por categoría. Solo blogs (Freefincal, Cardtrail, Getfinny); lo de Axio no está
confirmado. Pide leer SMS, de los permisos más amplios de Android.

**Fintonic (España, también México y Chile).** Se conecta al banco, categorías fijas.
Europea y depende de conectar cuentas: aporta poco. (Ahorraseguros, El Imparcial.)

## 7. Los sobres

Repartís el efectivo del mes en sobres con nombre (comida, pasajes, recibos). Cuando un
sobre se vacía, no se gasta más de eso. El Diario (Ecuador, 2026) lo describe como
práctica de hogar, que involucra a toda la familia y frena las compras por impulso. Pero
**«presenta limitaciones»** cuando casi todo se paga con tarjeta o SINPE. NerdWallet en
español coincide.

En apps: **Goodbudget** (la app de sobres) te hace «llenar» los sobres con cada ingreso
o el día 1, y elegís **«Set»** (cada mes arranca en lo planeado; lo que sobró se pierde)
o **«Add»** (lo que sobró se suma). Fuente: goodbudget.com/help (visto, buscador).
**YNAB** es la misma idea con otro nombre; el **BCR** separa plata real. La quincena
encaja natural: cada pago llena una parte.

## 8. Patrones que sirven para Homecoming

Lo que se repite: **en todas las apps con presupuesto por categoría, lo planeado y lo
gastado de cada categoría van en la misma fila**, y el gasto que anotás cae solo en esa
fila. (Wallet y Spendee tienen los presupuestos en su propia pantalla, pero la fila igual
muestra lo gastado.) En Homecoming hoy el presupuesto PRO está por un lado y «Lo básico»
y «Anotar a mano» por otro, con grupos distintos (según el encargo; no revisé el código). Eso
podría explicar lo que Wilmer no encuentra.

**Patrón A. Lista de filas con barra y «te quedan ₡X»** (YNAB, Money Lover, Organizze,
Mobills, Spendee). Una fila por grupo: nombre, barra, «te quedan ₡X de ₡Y».
- A favor: es lo más conocido y crece sin rediseñar. Homecoming ya lo tiene en «Tu mes».
- En contra: hay que leer dos números por fila. El color no puede ser la única señal
  (daltonismo). Con más de 6–8 filas se vuelve una hoja de cálculo.

**Patrón B. Sobres que se llenan con cada pago** (Goodbudget, BCR, la idea de YNAB).
- A favor: es como ya se hace en las casas. La quincena calza. «Este sobre se vació» se
  entiende sin saber de finanzas.
- En contra: agrega un paso: llenar los sobres cada vez que te pagan. Y hay que decidir
  qué pasa con lo que sobra (Set o Add), que es otro concepto.

**Patrón C. Primero el total, después repartir** (Mobills, «Ready to Assign» de YNAB).
- A favor: el salario arriba y «te falta repartir ₡X» abajo evita prometer más de lo que
  entra. Calza con las 6 filas del Excel de Wilmer.
- En contra: obliga a armar todo el mes de una vez. Si alguien no sabe cuánto gasta en
  comida, se traba.

**Patrón D. Un solo tope con anillo** (Monefy).
- A favor: lo más simple que hay.
- En contra: **no muestra las categorías**, que es justo lo que Wilmer no encuentra.
  Descartado como presupuesto; sirve como resumen arriba.

**Entrada de un gasto (aparte de los cuatro).** La más corta es de Monefy: tocar el
grupo y escribir el monto. Son 2 toques + dígitos, contra ≈5–6 en YNAB o Mobills. YNAB
también deja anotar desde la fila de la categoría.

### Lo que yo elegiría

**A + B: la lista de «Tu mes» como sobres.** Una fila por grupo con su monto del mes,
barra y «te quedan ₡X». Tocar la fila abre «¿Cuánto gastaste?» con el grupo ya puesto
(2 toques + dígitos, como Monefy). Con quincena, la fila dice cuánto le toca a cada
pago. Arriba, una línea del patrón C: «De tu salario, te falta repartir ₡X».

Por qué: usa piezas que ya existen (la lista de «Tu mes», «Anotar a mano», la
quincena). Junta en un lugar lo que hoy está partido. Habla en sobres, que la gente ya
conoce. Y no exige armar todo antes de anotar el primer gasto.

Lo que sobra al cerrar el mes: arrancaría como «Set» de Goodbudget (cada mes empieza
limpio). Llevar lo que sobró al mes siguiente, como YNAB, es más justo pero es un
concepto más. Esto lo decide Wilmer.

Antes hay que resolver una cosa: **un solo juego de grupos.** Hoy hay dos: Comida,
Pasajes o gasolina, Recibos, Gustitos (en «Tu mes») y Casa, Comida, Transporte, Familia
y salud, Deudas, Ahorro (en el Excel). Las apps traen categorías de fábrica (BAC usaba
12). Seis filas caben en una pantalla de teléfono sin bajar; doce no.

## Cómo llegué aquí

- Supuse que lo que el buscador resume de una página de ayuda refleja esa página. Para
  Spendee, Wallet y Monefy no pude abrirlas; ahí la evidencia es más débil.
- Los toques salen de la ayuda, no de un teléfono. Las apps cambian seguido (YNAB avisa
  que Android está cambiando la entrada). Probar en el iPhone antes de citar números.
- Casi todo lo de bancos ticos es material del mismo banco. Puede que BAC, Popular y
  Davivienda tengan algo adentro de la app con cuenta; no lo vi.
- Sesgo: la mitad de las fuentes primarias son de EE. UU. o Europa. De Latinoamérica solo
  encontré bien documentadas dos apps brasileñas y lo del BCR.

## Fuentes

| Fuente | Qué aporta | Evaluación |
|---|---|---|
| support.ynab.com: «How to Add Transactions», «Colors and Icons in Your Plan», «Progress Bars», «YNAB Glossary» | Entrada móvil, colores, barras, lo que pasa al otro mes | Vendedor, al día, EE. UU. Leídas directo. |
| support.ynab.com «Assigning Your Money» (móvil) | Teclado al tocar la categoría | Vendedor. Vía buscador. |
| apps.apple.com Monefy (id1212024409) | «one click», dona | Texto de venta del vendedor; reseñas de usuarios del Reino Unido. |
| monefy.com/help-center | Modo presupuesto, pasos «−» | Vendedor. Bloqueado: solo vía buscador. |
| Screensdesign, Gerald (Monefy) | Tocar la categoría primero | Secundarias; Gerald vende otro producto. |
| apps.apple.com Spendee (id635861140) | Entrada en una pantalla, widget | Notas de versión del vendedor. Leída directo. |
| help.spendee.com «Budgets» (art. 131) | 1 presupuesto gratis, avisos 75/90 %, por día | Vendedor. Bloqueado: vía buscador. |
| Cult of Mac; Wealthrocket y Lifehack (Spendee) | Pasos de entrada; barras con porcentaje | Secundarias; Cult of Mac probablemente de hace años; Wealthrocket es reseña con afiliados. |
| support.budgetbakers.com «Setup Budgets» | Por categoría, Spent/Remaining, proyección | Vendedor. Bloqueado: vía buscador, texto cortado. |
| budgetbakers.com Budgets y llms.txt; App Store FR de Wallet | Períodos; menciona rollovers; notas v5.6 y v5.7.3 | Vendedor, página de venta y notas de versión. Leídas directo. |
| Delfino.cr 2021 (BAC Mis Finanzas) | 12 categorías, 48 subcategorías | Prensa tica que repite el comunicado de BAC. Vieja. |
| baccredomatic.com tutoriales y ayuda | Gráficos; función deshabilitada | Banco. Vía buscador; ayuda de unos 4 años. |
| mibcr.com, La República, Delfino 2025 (BCR) | Sobres electrónicos | Material del banco y prensa que lo repite. CR, 2024–2026. |
| App Store BN Móvil | Solo gráficas de consumo | Vendedor. Vía buscador. |
| mizaldo.com y complemento de Gmail | App tica que lee avisos de bancos | Vendedor, CR, 2026. Vía buscador. |
| mobills.zendesk.com «Planejamento Mensal» | Total primero, después categorías | Vendedor, Brasil. Vía buscador; pasos de iOS. |
| Blog de Mobills, Canaltech | Botón + y pasos | Blog del vendedor y prensa brasileña; versiones viejas. |
| ajuda.organizze.com.br «Limite de gastos» | Tope por categoría y mes | Vendedor, Brasil. Vía buscador. |
| note.moneylover.me (presupuestos) | Spent/Left/Overspent, colores 75 % | Blog del vendedor, Vietnam. Vía buscador. |
| Freefincal, Cardtrail, Getfinny (Walnut); Ahorraseguros, El Imparcial (Fintonic) | SMS y presupuesto mensual; categorías fijas | Blogs indios con afiliados (débiles); prensa mexicana 2019–2024. |
| goodbudget.com/help | Llenar sobres, Set o Add | Vendedor de sobres, EE. UU. Vía buscador. |
| El Diario (Ecuador) 2026 | Los sobres en el hogar y sus límites | Prensa latinoamericana; cita «especialistas» sin nombre. |
| NerdWallet en español | Qué son los sobres | Secundaria, EE. UU., con afiliados. |
