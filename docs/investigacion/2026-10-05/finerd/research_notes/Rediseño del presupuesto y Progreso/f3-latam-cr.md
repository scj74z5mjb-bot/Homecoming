# F3 · Cómo presupuestan las apps y los bancos de Latinoamérica y Costa Rica, y qué tiene de distinto la plata tica

Fecha: 2026-10-08. Frente 3 del rediseño del presupuesto. Para el que escribe la síntesis.

**Marcas.** [V] fuente primaria que leí hoy · [V\*] la leí, pero es prensa que resume el dato de otro, o un publirreportaje · [V cap] captura de la tienda que miré con mis ojos · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · [P] dato de un informe anterior del repo, no lo volví a abrir hoy · **[banco vende]** lo dice un banco o una fintech sobre su propio producto · **[nuevo]** no estaba en D2, D4 ni en SINTESIS-R2.

**Encima de qué construyo.** D2 (bancos ticos, Tabs y Desdeuda con capturas), D4 (Nubank, Mercado Pago, Ualá, Nequi, Yape, DaviPlata, Mobills, Organizze, Fintonic: tono, cajitas, accesibilidad) y SINTESIS-R2 (A contra D con personas simuladas). No repito lo que ya dicen; lo cito como [P] cuando hace falta. Lo nuevo lleva **[nuevo]**.

---

## 1. Las apps de la región: cómo presupuestan y qué es gratis

### Takeaway
Las apps grandes de la región (Nu, Mercado Pago, Ualá, Nequi, Klar, Stori, Plata) **no venden «presupuesto»**: venden apartar plata con nombre (cajitas, bolsillos, reservas) que además rinde, y crédito. El presupuesto por categorías con tope vive en apps aparte (Mobills, Organizze), y ahí el tope y la conexión con el banco son **de pago**. Nadie en la región arma el presupuesto alrededor de la quincena, el aguinaldo o el marchamo.

### Cited Findings
**Qué ofrece cada una (fichas de App Store bajadas hoy con `curl`, texto del propio desarrollador):**
- **Nu México** (4,7; 158 mil): «Crea Cajitas para separar tu dinero y cumplir tus metas» y «Elige tu fecha límite de pago». La palabra «presupuesto» no aparece en la ficha [V] **[banco vende] [nuevo]**. — [App Store MX](https://apps.apple.com/mx/app/nu-haz-m%C3%A1s-con-tu-dinero/id814456780)
- **Nu México en sus capturas**: «Controla tus finanzas: difiere tu compra», con «¿Cuánto quieres diferir? $2,500.00» y «18 meses de $473.10». **«Controlar» se vende como pasar una compra a cuotas** (`f3-nu-mx-difiere.jpg`) [V cap] **[banco vende] [nuevo]**. — misma ficha
- **Nubank Brasil** (4,8; 1,65 millones): la ficha dice «Controlando gastos, transações…»; no menciona «orçamento» [V] **[nuevo]**. Categorías automáticas y etiquetas con «#» para armar las propias, según tutoriales de terceros [R]. No hallé un lanzamiento de presupuesto mensual de Nubank; quien sí lanzó topes por categoría con aviso fue **Itaú** (marzo 2025) [R]. — [App Store BR](https://apps.apple.com/br/app/nubank-conta-cart%C3%A3o-e-mais/id814456780); [Mercado & Consumo sobre Itaú](https://mercadoeconsumo.com.br/24/03/2025/economia/itau-unibanco-cria-ferramenta-de-controle-de-gastos-no-superapp/amp/)
- **Mercado Pago** (MX 4,9; AR 4,8, con 1,4 millones de reseñas): la ficha habla de rendimiento, tarjeta, meses sin intereses, préstamo y un «asistente de IA». Nada de presupuesto [V] **[nuevo]**. «Reservas» en Argentina y «Cofrinhos» en Brasil ya los vio D4 en capturas [P]. — [App Store MX](https://apps.apple.com/mx/app/mercado-pago-cuenta-digital/id925436649)
- **Ualá**: México tiene «Reserva a plazo: aparta tu dinero desde $10…» y Argentina «Cuenta remunerada: más usás la app, más rinden tus pesos». Ni presupuesto ni categorías [V] **[nuevo]**. — [App Store AR](https://apps.apple.com/ar/app/ual%C3%A1/id1279808159)
- **Nequi** (4,8; 1,45 millones): «más de 29 millones de personas en Colombia usan Nequi pa’ todo» [V]. Bolsillos (hasta 10), Colchón y Metas están en D4 [P]. — [App Store CO](https://apps.apple.com/co/app/nequi-colombia/id1075378688)
- **Klar** (México; 4,7; 44 mil) y **Stori** (México; 4,8; 193 mil): tarjeta de crédito, cuenta con rendimiento e inversión. Ninguna función de presupuesto en la ficha [V] **[banco vende] [nuevo]**. — [Klar](https://apps.apple.com/mx/app/klar-tarjeta-de-cr%C3%A9dito-y-m%C3%A1s/id1472755899); [Stori](https://apps.apple.com/mx/app/stori-cr%C3%A9dito-y-ahorro/id1486481718)
- **Plata** (México; 4,8; 350 mil): «Con Plata Bolsillos y Plata CDT, organiza tu dinero separándolo por objetivos o necesidades», más cashback «en las categorías que elijas cada mes» [V] **[banco vende] [nuevo]**. En sus capturas, «Tus movimientos siempre a la mano» muestra «Abril · $14,157 Gastos» repartidos en **Transferencias 48 %**, Supermercados 21 %, Taxi 16 % y Viajes (`f3-plata-gastos-abril.jpg`) [V cap] **[nuevo]**. — [App Store MX](https://apps.apple.com/mx/app/plata/id6443932656)
- **Mobills** (Brasil; 4,7; 169 mil): «configura seu orçamento», «metas personalizadas», «dashboard personalizado» y «Livre-se da planilha de gastos e do caderninho». La integración automática con bancos es de Mobills Premium [V] **[nuevo]**. En las capturas: al empezar pregunta «Qual seu principal objetivo?» con cinco respuestas (entender mis movimientos, saber qué me perjudica, prever gastos futuros, crear un plan, juntar todo en un solo lugar) (`f3-mobills-objetivo.jpg`); categorías con subcategorías (Alimentação → Almoço, Açaí, Pizza; Educação → Curso, Faculdade, Livros); y una pestaña «Planejamento» en la barra de abajo (`f3-mobills-categorias.jpg`) [V cap] **[nuevo]**. — [App Store BR](https://apps.apple.com/br/app/mobills-controle-de-gastos/id921838244)
- **Fintonic** (España; 4,3; 26 mil): la ficha de 2026 es de préstamos, FinScore y «CreditBuilder… gratuita», más recomendaciones con IA. No menciona presupuestos [V] **[nuevo]**. D4 ya había visto que no está en la App Store de México [P]. — [App Store ES](https://apps.apple.com/es/app/fintonic-ahorra-y-fin%C3%A1nciate/id672220319)
- **Organizze**: su sitio está bloqueado (403). Según Serasa, quien paga Serasa Premium recibe gratis el plan «Manual» y descuento en el «Conectado». Trae tope de gasto por categoría y avisos de cuentas por pagar [R]. — [Serasa](https://www.serasa.com.br/ajuda/outros-servicos/parceria-organizze-serasa-premium)

**Qué es gratis y qué es de pago:**
- **Mobills Premium**: la App Store de Brasil lista compras dentro de la app de R$ 14,90 a R$ 199,90 [V] **[nuevo]**. El resumen del buscador da R$ 99,90 al año en la página de planes, y un cupón de agosto 2024 que bajaba el plan anual de R$ 159,90 a R$ 111,90 [R]. Los presupuestos con aviso aparecen en la oferta Premium [R]. — [App Store BR](https://apps.apple.com/br/app/mobills-controle-de-gastos/id921838244)
- **Nu, Mercado Pago, Ualá, Nequi, Klar, Stori y Plata**: separar plata es gratis. El negocio es el crédito y la plata que se queda en la cuenta: rendimientos de «hasta 15 %» (Plata, Stori, Klar) [V] **[banco vende]**.
- **Fintonic** gana cuando la persona saca un préstamo [P, D4].

### Inferences
- [I] En la región, «controlar tu plata» casi siempre quiere decir **separar en cajitas o pasar a cuotas**, no topes por categoría. Un presupuesto por categorías sería de nicho; uno de «lo que te llega, lo que sale, lo que te queda» no compite con nadie.
- [I] El patrón que la gente de la región ya conoce es **apartar con nombre** (cajita, bolsillo, reserva, sobre). En Costa Rica lo tienen BCR y BN, y BAC no (pregunta 2). Calza con el tarrito y con «gastos del año» de Homecoming.
- [I] **«Transferencias 48 %» en Plata** es la versión mexicana de lo que pasa aquí con SINPE Móvil: la categoría más grande es una caja negra. Un presupuesto tico que categorice solo no sabrá qué fue cada sinpe. Otra razón para no categorizar movimientos y quedarse con montos que la persona dice.
- [I] Mobills pregunta **«¿qué querés lograr?» antes de mostrar números**. Es lo más parecido a la pregunta de entrada que podría usar un PRO.
- [I] Copiar el «controla tus finanzas: difiere tu compra» de Nu sería lo contrario de Homecoming. Sirve como ejemplo de qué no hacer.

### Gaps
- No abrí ninguna app. No sé si Nu, Mercado Pago o Plata tienen adentro un presupuesto que la ficha no menciona.
- Precio actual y qué trae gratis Organizze: sitio bloqueado.
- No vi capturas de los Bolsillos de Plata ni de las Cajitas de Nu por dentro. Las de Nequi, Mercado Pago y Nubank BR están en D4.
- Fintonic tuvo presupuestos en otros años; si los sigue teniendo dentro de la app, no lo sé.

---

## 2. Los bancos ticos (BAC, BCR, BN, Popular) y Tabs y Desdeuda

### Takeaway
En Costa Rica ya hay **sobres de verdad**: plata que se aparta dentro de la cuenta, en BCR (más de cinco años, app y web) y en BN (web desde 2023; mejoras en la app en 2025), gratis y en colones o dólares. BAC no tiene sobres, y desde 2024 hay clientes que los piden; tiene «Mis finanzas», que clasifica lo gastado sin topes, y «BAC Objetivos» para ahorrar. Popular no muestra nada de presupuesto en su ficha. Ninguno arma un presupuesto del mes completo.

### Cited Findings
- **BCR · Sobres electrónicos.** Ficha de la app: «Sobres: crear, cargar, descargar, eliminar y movimientos» [V] **[nuevo]**. Cada sobre lleva nombre y categoría (transporte, salud, viajes, educación, supermercado…). Se carga y descarga a cualquier hora, la carga se programa desde la Oficina Virtual, no hay límite de sobres y crear uno no cuesta. BCR dice que los ofrece desde hace «más de cinco años» y que fue el primero del mercado [V\*] **[banco vende]**. Es un publirreportaje de Delfino (30 oct 2024) con la etiqueta «En colaboración con» y el logo de BCR. — [App Store CR](https://apps.apple.com/cr/app/bcr-m%C3%B3vil/id583646267); [Delfino 2024](https://delfino.cr/2024/10/separar-ordenar-y-ahorrar-es-mas-sencillo-con-los-sobres-electronicos-del-bcr)
- BCR en 2026 empuja juntos Ahorro Automático, Sobre Electrónico y CDP. También es publirreportaje («En colaboración con», 20 ene 2026) [V\*] **[banco vende] [nuevo]**. — [Delfino 2026](https://delfino.cr/2026/01/ahorrar-en-2026-es-mas-sencillo-con-las-herramientas-del-bcr). Notas de versión de la app: mejoras en la creación de ahorros automáticos (ene. y may. 2024) [V].
- Los sobres de BCR, vistos en capturas viejas de la tienda, con «Saldo del sobre ₡100.000,00» (`cap-cr-bcr-2.jpg`) [P, D2].
- **BN · Sobres.** Nota de Delfino del 22 ago 2023 (firmada, con datos del banco; no es comunicado). Están en Banca en Línea (Cuentas → Sobres), en colones o dólares, **pagan intereses**, se retiran sin comisión y la asignación se puede programar. Ejemplos de etiquetas: «comida, restaurantes, recibos, hipoteca». La tarjeta de débito sigue cobrando del saldo principal, no del sobre. El banco los describe como «ideales para la planificación de gastos y ahorros fijos, variables y discrecionales» [V\*] **[banco vende] [nuevo]**. — [Delfino 2023](https://delfino.cr/2023/08/banco-nacional-habilita-sistema-de-sobres-electronicos-para-que-clientes-administren-su-dinero)
- **BN en la app**: notas de versión 88.3 (3 jul 2025), «mejoras en las opciones de menú para producto de BN Sobres», y 88.4, 92 y 92.1 (jul–sep 2025), «Mejoras en transacciones relacionadas a sobres». Además, «Ahorro programado (consulta y retiro)» y «Gráficas de consumo» de tarjetas [V] **[nuevo]**. → Los sobres de BN ya están en la app. — [App Store CR](https://apps.apple.com/cr/app/bn-m%C3%B3vil/id1083667456)
- **BAC · Mis finanzas.** Clasifica los movimientos de cuentas y tarjetas en categorías y subcategorías. Deja cambiar la categoría, partir un cargo entre varias y ver el porcentaje y el monto de cada una. **No tiene topes ni presupuesto.** La página vosea: «Visualizá tus ingresos y gastos con Mis Finanzas» [V] **[nuevo]**. La maqueta de la página (`f3-bac-mis-finanzas.jpg`, archivo de mayo 2021) muestra una dona con «Gastos $2050.00» y las filas Alimentación 22 %, Compras 20 %, Entretenimiento 18 % y Hogar 15 %, más barras de «Últimos 6 meses» con el mes escrito «SET» [V cap] **[nuevo]**. — [BAC CR](https://www.baccredomatic.com/es-cr/personas/banca-digital/mis-finanzas)
- **BAC en la ficha**: «Mis Finanzas: Revise los gastos e ingresos… Recategorice los pagos» y «Objetivos de ahorro: … cree nuevos Objetivos… Haga ahorros extraordinarios a sus BAC Objetivos» [V] **[nuevo]**. Reseña del 15 jul 2024: «Hola! Para cuando los sobres?». BAC respondió sin contestar la pregunta [V] **[nuevo]**. D2 ya había visto que piden sobres y modo oscuro [P]. — [App Store CR](https://apps.apple.com/cr/app/banca-m%C3%B3vil-bac/id465508552)
- **Popular (BPDC)**: la ficha trae Cuentas Naranja, Planes Naranja y Ahorros a Plazo. Ni sobres, ni categorías, ni presupuesto [V] **[nuevo]**. — [App Store CR](https://apps.apple.com/cr/app/banca-m%C3%B3vil-bpdc/id1127658009)
- **Coopenae** tiene «Sobres de ahorro» en capturas de 2021 [P, D2].
- **Tabs y Desdeuda** (competencia cercana, ya vistos en D2) [P]. Tabs: lista de deudas, dos fechas («Si continúas así» / «Si dejas los abonos extra»), solo modo oscuro y tú. Desdeuda: «Mi plan» con la fecha de libertad grande, **«ESTA QUINCENA»** y una lista para marcar cada pago, cuatro métodos y tú. Usa $ y no parece tica. Ninguna de las dos tiene un presupuesto de gastos del mes, al menos en las capturas.

### Imágenes de referencia (solo uso interno; miradas con Read)
| Archivo | Qué muestra | Autor | URL | Fecha |
|---|---|---|---|---|
| `imagenes/f3-bac-mis-finanzas.jpg` | BAC «Mis finanzas»: dona de gastos en $, cuatro categorías con %, barras de 6 meses con «SET» | BAC Credomatic (material de su página) | https://www.baccredomatic.com/sites/default/files/styles/rectangle_650x750/public/2021-05/mockupMisFinanzas.png.webp?itok=5id1q1Ow (página: https://www.baccredomatic.com/es-cr/personas/banca-digital/mis-finanzas) | archivo de mayo 2021; datos de ejemplo de abr–ago 2020; bajada el 8 oct 2026 |
| `imagenes/f3-mobills-objetivo.jpg` | Mobills: «Qual seu principal objetivo?» con cinco respuestas | Mobills (captura de venta) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/5d/de/45/5dde4585-d056-5b52-190f-ef83220afff6/04_1242X2688_2503_ASO_PFM_AUTOMATICO_AR.jpg/392x848bb.jpg (ficha BR id921838244) | bajada el 8 oct 2026; el nombre del archivo sugiere marzo 2025 [I] |
| `imagenes/f3-mobills-categorias.jpg` | Mobills: categorías con subcategorías y pestaña «Planejamento» | Mobills (captura de venta) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/77/11/9c/77119cf4-0dbe-e24b-dc70-d3653388f098/05_1242X2688_2503_ASO_PFM_AUTOMATICO_AR.jpg/392x848bb.jpg | igual que la anterior |
| `imagenes/f3-nu-mx-difiere.jpg` | Nu México: «Controla tus finanzas: difiere tu compra», 18 meses | Nu México (captura de venta) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/de/ed/2a/deed2a56-48ff-d1ad-0645-9952920ea288/ES-02.png/392x848bb.jpg (ficha MX id814456780) | bajada el 8 oct 2026; fecha de la captura desconocida |
| `imagenes/f3-plata-gastos-abril.jpg` | Plata: «Abril · $14,157 Gastos», Transferencias 48 %, Supermercados, Taxi, Viajes | Banco Plata (captura de venta) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/a3/63/f9/a363f9f9-a1bc-a9e1-3a9a-13613146dce7/iOS_6.5___U21164.jpg/392x848bb.jpg (ficha MX id6443932656) | bajada el 8 oct 2026; fecha de la captura desconocida |

Las cinco miden 420 px de ancho o menos y pesan 28–44 KB. No se copia nada de esto a Homecoming.

### Inferences
- [I] **«Sobre» ya es palabra de banco tico**, de BCR, BN y Coopenae, y los clientes de BAC la piden. Para un tico, «sobre» es plata que de verdad se separa en el banco. Si Homecoming dice «sobre» para un monto que solo se anota, puede confundir (lo mismo advertía la spec 6e6: «el sobre es un registro, no plata separada»). «Apartado», «tarrito» o «lo de…» se evitan ese choque.
- [I] Los bancos ticos solo **clasifican lo ya gastado** (BAC Mis finanzas, gráficas de BN) o **apartan plata** (sobres, objetivos, ahorro programado). El hueco es el mismo que en la región: nadie dice cuánto te queda este mes ni hasta cuándo.
- [I] En la maqueta, BAC pone categorías genéricas en dólares (Compras, Entretenimiento, Hogar). Las etiquetas de ejemplo de BN («recibos», «hipoteca») y las categorías de BCR («supermercado», «transporte») suenan más a casa tica.

### Gaps
- No vi por dentro los sobres de BN en la app (solo las notas de versión) ni los de BCR en una captura nueva.
- Cuánta gente usa los sobres de BCR o BN: ninguna fuente da cifras.
- Popular puede tener algo en la app que la ficha no diga.
- `ayuda.baccredomatic.com` (videos de Mis finanzas) seguía bloqueado en D2; no lo volví a probar.

---

## 3. Lo tico de la plata: qué tiene que respetar un presupuesto

### Takeaway
Un presupuesto tico no es «mes con categorías». Tiene que aguantar: plata que llega **por quincena o tarde**; **meses que traen plata extra** (aguinaldo en diciembre, salario escolar en enero, solo para algunos); **meses con gastos grandes** (marchamo a fin de año, entrada a clases); **SINPE Móvil** como forma de pagar casi todo, con montos chiquitos (₡16.500 en promedio, según el buscador) y sin categoría; **deudas en colones y dólares**; **préstamos de la familia y de la tienda**; y la cuota de la casa o el alquiler. Varias de estas cosas son de un grupo (asalariado formal, sector público, dueño de carro), no de todos.

### Cited Findings
**Quincena y plata que llega tarde**
- El Código de Trabajo, art. 168: pago por quincena para trabajo manual y por mes para trabajo intelectual y servicio doméstico [P, `docs/investigacion/2026-09-29/presupuesto-A.md`].
- OCF 2025: **«1 de cada 3 hogares tiene meses en que la plata llega tarde»**, y eso los obliga a endeudarse. Danilo Montero, director de la OCF: «La estabilidad financiera de muchas familias sigue dependiendo de que su salario llegue a tiempo» [V\*] **[nuevo]**. — [Delfino, 22 oct 2025](https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion)
- OCF, SUGEF y CAF 2023: el 85 % dice que el ingreso de su hogar es «regular y estable» [P, escéptico F4 del 7 oct].
- Hasta los textos oficiales hablan en quincenas: el salario escolar privado «será entregado durante la primera quincena de enero» [V] **[nuevo]**. — [CRHoy, 12 ene 2026](https://crhoy.com/economia/cuando-depositan-el-salario-escolar/)
- Desdeuda organiza el plan por «ESTA QUINCENA» [P, D2].

**Aguinaldo**
- No hallé una encuesta tica de 2025–2026 sobre en qué se usa el aguinaldo. La única que apareció es de Unimer, de 2015: ahorrar 44 %, regalos 39 %, pagar deudas 32 %, carro o marchamo 30 %, viajar 29 % [R, vieja].
- Que se paga en diciembre y cómo lo calcula la app ya está en la spec (MTSS, folleto del aguinaldo en la empresa privada) [P].

**Salario escolar** **[nuevo]**
- **Sector público**: Hacienda lo pagó el viernes 23 ene 2026. Es el 8,33 % de lo bruto del año anterior, «aproximadamente un salario mensual». Existe desde 1994, no paga renta y no se puede embargar, salvo por pensión alimentaria. Lo reciben el Gobierno Central, la Asamblea (sin los diputados), la Defensoría, la Contraloría, el TSE y el Poder Judicial [V]. — [CRHoy](https://crhoy.com/economia/cuando-depositan-el-salario-escolar/)
- **Sector privado**: es un ahorro **voluntario**. El trabajador pide que le rebajen entre 4,16 % y 8,33 % cada mes. El dato es de BDS Asesores, una firma de asesoría, citada por CRHoy [V\*].
- Unas 167.238 personas recibieron unos ₡168.627 millones en enero 2026 [R].
- La revisión de setiembre ya había notado que la app no tiene dónde anotar el salario escolar [P, `presupuesto-revision-SINTESIS.md`].

**Marchamo** **[nuevo]**
- Multa de unos ¢60 mil por andar sin él, y retiro de placas o del vehículo. El seguro obligatorio (SOA) es el 25 % del total y subió para 2026. Hay 2.242 puntos de cobro. Del marchamo 2025 quedaban 142.093 dueños sin pagar [V]. — [La República, 5 nov 2025](https://www.larepublica.net/noticia/marchamo-costa-rica-2026-todo-lo-que-necesita-saber)
- El cobro del marchamo 2026 se abrió el 3 nov 2025 y vencía el 31 dic. Se cobraron 1.943.587 derechos de circulación por unos ₡335.000 millones; dividido, da **unos ₡172.000 por vehículo** (la cuenta es del buscador). Tiendas como Gollo, La Curacao e Instacredit lo financian hasta en 12 cuotas [R].
- Solo aplica a quien tiene carro o moto. Según la ENFIHO, el 48,9 % de los hogares tiene vehículo (dato de abajo).

**SINPE Móvil y efectivo** **[nuevo]**
- En 2025, según datos del BCCR: «4,52 millones de suscriptores realizaron 747,51 millones de transacciones por un valor de ₡12,53 billones», más que el Presupuesto Nacional de 2025 [V]. — [Semanario Universidad, 8 jul 2026](https://semanariouniversidad.com/?p=385712)
- La misma nota da los usos de todos los días: «hacer un sinpe» a los hijos para el pasaje del bus, o devolver «los ₡1.000» que un amigo prestó [V]. → «Hacer un sinpe» es verbo tico, y el sinpe mezcla gastos, préstamos y devoluciones.
- Hacienda prepara un decreto (en consulta) para que quien cobra por SINPE registre esos números. Va a mirar los que reciben más de 100 transacciones al mes. Algunos usuarios y comercios piensan volver al efectivo, pero solo **2 de cada 10 ticos prefieren pagar en efectivo** (McKinsey, citado por Teletica) [V\*]. — [Teletica, 20 jul 2026](https://www.teletica.com/calle-7/volver-al-efectivo-monitoreo-de-sinpe-movil-genera-dudas-entre-usuarios-y-comercios_413797)
- El sinpe promedio es de unos ₡16.500, y el efectivo en circulación bajó a 3,1 % del PIB en 2025 [R].
- Sin costo: hasta ₡100.000 al día para enviar [P, D2, BCCR].

**Dólares**
- En 2022 la SUGEF contó **777.123 personas** con préstamos en dólares sin ganar en dólares, por ₡5,5 billones; **582.113** de ellas eran de alto riesgo. El 36 % de todos los préstamos del país era en dólares [V, **dato de jul. 2022**] **[nuevo]**. — [CRHoy, 7 jul 2022](https://crhoy.com/economia/sugef-confirma-alto-endeudamiento-de-ticos-con-creditos-en-dolares/)
- En enero 2025, el 69,29 % de la cartera en dólares era de deudores que ganan en colones (personas y empresas juntas) [R].
- BN deja abrir sobres en dólares [V\*]. Hay una propuesta en el repo sobre colones y dólares que espera decisión de Wilmer (`docs/propuestas/2026-10-02-colones-dolares.md`) [P].

**Préstamos entre familia, tienda y fiado** **[nuevo]**
- OCF 2025 (encuesta telefónica, 1.200 personas): **25 % debe a prestamistas informales, familiares o amigos** (en 2023 era 47 %); 22 % a almacenes, cooperativas o asociaciones solidaristas; 18 % se financia con tarjeta; 47 % tiene préstamo de vehículo [V\*]. — [Delfino, 22 oct 2025](https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion)
- ENFIHO 2022 (INEC): **20,3 % de los hogares debe a almacenes**. En los hogares de ingreso bajo, el 26,4 % debe fuera del sistema regulado (familia, amigos, casas de empeño, prestamistas, fiado) y solo el 2,6 % tiene hipoteca; en los de ingreso alto, el 31,7 % tiene hipoteca [V\*]. — [Delfino, 18 may 2023](https://delfino.cr/2023/05/inec-1-de-cada-3-hogares-asegura-tener-ingresos-insuficientes-para-cubrir-sus-gastos)
- La tester simulada T1 lo dice así: «le debo a mi hermana», sin tasa ni mínimo [P, SINTESIS-R2; es simulación].

**Casa y alquiler** **[nuevo]**
- ENAHO 2025, según un estudio del CENFI con la Universidad Hispanoamericana: el 66 % de las viviendas está completamente pagada y el 19 % es alquilada. El alquiler creció en 21.537 viviendas en 2025, sobre todo en la región Chorotega y en el tercer quintil de ingreso [V\*]. — [CRHoy, 13 ago 2026](https://crhoy.com/economia/vivienda-acelero-su-crecimiento-durante-2025/)
- ENFIHO 2022: el 68 % de los hogares tiene casa propia y el 11,4 % paga hipoteca [V\*].

**Categorías y palabras que ya usan los ticos (con fuente)**
- Sobres de BCR: «transporte, salud, viajes, educación, supermercado» [V\*].
- Sobres de BN: «comida, restaurantes, recibos, hipoteca» [V\*].
- Bancos y prensa: «hacer un sinpe», «pasaje del bus» [V]; «la cuota», «quincena» [V].
- Homecoming ya usa «marchamo, Riteve, regalos de diciembre, entrada a clases». El análisis de lectura del 30 set notó que «marchamo» sale como palabra rara en las listas de frecuencia, aunque todo tico la conoce [P, `simplificar/m4-lectura-informe.md`].
- ENFIHO y OCF usan «almacenes», «fiado», «casas de empeño» y «prestamistas» [V\*].

### Inferences
- [I] **El período del presupuesto lo elige la persona**: mes, quincena o «cuando me cae». Lo apoyan el art. 168, el «1 de cada 3 hogares con plata que llega tarde» y la quincena de Desdeuda. Pero el 85 % dice que su ingreso es estable: cambiar el período no puede ser obligatorio.
- [I] **Meses distintos**: diciembre (aguinaldo y marchamo, que se cancelan en parte) y enero (salario escolar y entrada a clases, igual). Un presupuesto que muestre los 12 meses iguales le miente al asalariado formal. A quien no recibe aguinaldo ni salario escolar (informales, independientes) le estorban esas filas. Hay que preguntarlas, no darlas por hechas.
- [I] **SINPE no es una categoría, es un medio.** Si el presupuesto pide «¿en qué gastaste?», el sinpe lo vuelve imposible de reconstruir. Mejor preguntar montos de una vez («¿cuánto se te va en comida al mes?») que anotar movimientos.
- [I] **«Le debo a mi hermana»** tiene que caber como deuda sin tasa ni mínimo. Uno de cada cuatro tiene una deuda así (OCF 2025); en los hogares de ingreso bajo, una de cada cuatro deudas es fuera del sistema (ENFIHO).
- [I] **Lista tentativa de categorías con palabras ticas**, para probar con personas, no para dar por buena: Comida (súper, feria, pulpe); Pasajes o gasolina; Recibos (luz, agua, internet, cel); Casa (alquiler o cuota); Cuotas de la tienda; Lo de los güilas o el cole; Salud y farmacia; Lo que mando a la familia; Gustitos. «Pulpe», «güilas», «gustitos» y «lo que mando a la familia» **no tienen fuente**: son mi propuesta.
- [I] **Neto, no bruto**: el presupuesto debe partir de lo que cae en la cuenta. Las deducciones de CCSS y Banco Popular salieron solo en un resumen del buscador [NV].

### Gaps
- No hay un dato público de cuántos ticos cobran por quincena, por mes o por semana (igual que el 29 set). La ENAHO tiene la variable; el sitio del INEC no lo abrí.
- No hay encuesta reciente de en qué se usa el aguinaldo (la de Unimer es de 2015).
- No encontré el porcentaje de **hogares** endeudados en dólares en 2025, solo cifras de 2022 y de toda la cartera.
- Monto promedio del alquiler en 2025: no lo encontré.
- Palabras de categorías dichas por ticos (no por bancos): no hallé una fuente. Hay que probarlas con personas.
- Si las tandas o rifas entre conocidos pesan en CR: no busqué.

---

## 4. Datos: cuánta gente presupuesta en Costa Rica y qué la hace dejarlo

### Takeaway
La cifra oficial más dura es la de la **ENFIHO 2022 del INEC: el 60 % de los hogares no hace presupuesto**. Las encuestas de la OCF (financiada por el sector financiero) dan números que parecen chocar (61 % «hace un plan» en 2023), pero miden otra cosa, a otra unidad (personas, no hogares) y con otra pregunta. Sobre **por qué la gente deja el presupuesto** no hay un dato tico directo. Lo más cercano: los imprevistos (51 %) y las deudas (47 %) rompen los planes de ahorro, y uno de cada tres hogares tiene meses con la plata atrasada.

### Cited Findings
- **ENFIHO 2022 (INEC)**: 2.321 hogares y 5.424 adultos, cara a cara, de febrero a junio de 2022. «El 60% de los hogares no realiza un presupuesto para sus gastos». Al 16,4 % le alcanza y ahorra; al 48,7 %, «lo justo»; al 34,9 % no le alcanza (21,1 % con algunas dificultades y 13,8 % con grandes). El 49,6 % de los hogares tiene deudas. El 26,8 % paga en deudas más del 30 % de su ingreso, y el 11,8 % más de la mitad. El 20,6 % usa tarjeta, pero solo el 5,9 % arrastra saldo. El 48,9 % tiene vehículo [V\*: Delfino resume el informe del INEC] **[nuevo]**. — [Delfino, 18 may 2023](https://delfino.cr/2023/05/inec-1-de-cada-3-hogares-asegura-tener-ingresos-insuficientes-para-cubrir-sus-gastos); también [El Observador](https://observador.cr/la-mitad-de-los-hogares-en-costa-rica-tiene-deudas-y-6-de-cada-10-no-preparan-un-presupuesto/) [R]
- **SUGEF, encuesta 2019–2020**: el 31 % registra ingresos y gastos [P, spec 6e6].
- **OCF, SUGEF y CAF 2023** (1.170 personas, metodología OCDE/INFE): el 61 % hace un plan para sus ingresos y gastos, el 69 % aparta plata para los recibos, el 60 % anota los recibos por vencer, el 24 % siempre tiene problemas para llegar a fin de mes y el 55 % no ahorró en 12 meses [P, verificado el 29 set y el 7 oct por Delfino y CRHoy].
- **OCF 2024**: unos 4 de cada 10 tienen una meta de ahorro, casi siempre la casa o el lote. La OCF recomienda «anotar en qué se gasta el dinero», ir con lista y «detectar los gastos hormiga» [V\*] **[nuevo]**. — [Delfino, 28 oct 2024](https://delfino.cr/2024/10/ocf-insta-a-fomentar-el-ahorro-como-el-primer-paso-para-el-bienestar-financiero-personal-y-familiar)
- **OCF 2025, Tercera Encuesta Nacional de Endeudamiento** (telefónica, 3–29 jul 2025, 1.200 personas de 18 a 70 años, ±2,8 %): en promedio, el 34 % del ingreso se va en deudas (38 % en 2023, 52 % en 2020). Con ingresos de menos de ₡500.000, el 58,3 %. El 87 % tiene alguna deuda. El 60 % de los hogares cubre sus gastos con regularidad [V\*] **[nuevo]**. — [Delfino](https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion)
- **OCF 2026, «El Ecosistema Financiero del Hogar costarricense»** (telefónica, jun–jul 2026, 1.200 adultos, patrocinada por la OCF):
  - Más del 90 % cree que ahorrar es importante, pero **solo la mitad de los hogares ahorra de manera constante**, casi siempre entre el 5 % y el 10 % del ingreso.
  - **Qué lo impide**: el 71 % ahorraría con más ingreso, al **51 % los imprevistos le rompen el plan de ahorro** y al 47 % el pago de deudas.
  - Para qué ahorran: 28 % para la vejez y 28 % para emergencias.
  - Cuatro perfiles: «ahorradores consolidados» 20,6 %; **«organizados bajo presión» 20,2 %** («presupuestos más limitados», «control estricto», tres de cada cuatro ahorran); «aspiracionales» 27 % (sobre todo jóvenes; solo el 38 % ahorra); «vulnerables financieros» 32,2 % (2 de cada 10 ahorran).
  - Montero: las dificultades «no pueden explicarse simplemente por una falta de disciplina o de interés» [V\*] **[nuevo]**. — [CRHoy](https://crhoy.com/economia/deudas-imprevistos-e-ingresos-bajos-truncan-intencion-de-ahorro-de-los-ticos/). El resumen del buscador daba 29 % para la jubilación; uso el 28 % de CRHoy, que leí.
- **UCR, Encuesta de Actualidades 2025**: ante un gasto imprevisto de ₡500.000, el 47,4 % pediría un crédito y el 33,8 % lo cubriría con ingresos o ahorros [R]. — [El Observador](https://observador.cr/casi-la-mitad-de-los-costarricenses-acudiria-a-un-prestamo-para-cubrir-un-gasto-inesperado-de-500-000/)
- **BCCR**: no encontré un estudio del BCCR sobre presupuesto personal en 2025–2026 [NV].

**Las cifras que chocan.** La ENFIHO dice que el 40 % de los hogares presupuesta; la OCF 2023, que el 61 % de las personas «hace un plan»; la SUGEF 2019–2020, que el 31 % registra. No se contradicen del todo: miden hogar contra persona, «presupuesto» contra «plan» contra «registro», y van de una entrevista cara a cara del INEC a encuestas de una oficina que financia el sector. Para Homecoming, la más fuerte es la del INEC [I].

### Inferences
- [I] Entre un tercio y dos tercios de los ticos dicen planear de alguna forma. Pero «planear» no es anotar: solo el 31 % registra (SUGEF). Un presupuesto que exija anotar cada gasto se queda con la minoría que ya anota.
- [I] **Por qué lo dejan**, armado con lo que hay: no alcanza (34,9 % ENFIHO; 71 % OCF), los imprevistos (51 %), las deudas (47 %; 34 % del ingreso en promedio) y la plata que llega tarde (1 de cada 3). Son razones de **plata, no de disciplina**, y la misma OCF lo dice. Un presupuesto que regañe por «pasarse» culpa a la persona de algo que no controla.
- [I] Los «organizados bajo presión» (20 %) son la gente que más se parece al público de Homecoming: poca plata y mucho control. Ellos sí ahorran. El diseño puede hablarles a ellos.
- [I] Los «vulnerables financieros» (32 %) casi no ahorran. Para ellos, un ahorro de emergencia con meta de 3 meses puede verse imposible. Conviene pasos chiquitos (la semana, ₡5.000).

### Gaps
- No hay un dato tico de **cuánta gente empieza un presupuesto y lo abandona**, ni de por qué.
- No abrí el informe del INEC ni los de la OCF: todo viene de prensa (Delfino, CRHoy). Infobae (que también cubrió la OCF 2026) dio 403.
- El BCCR tiene programas de educación financiera, pero no hallé datos suyos sobre presupuesto.
- No tengo el cuestionario de la ENFIHO: no sé si «realiza un presupuesto» quiere decir escrito, mental o con app.

---

## 5. El tono: cómo le hablan a la gente de su plata, y qué funciona

### Takeaway
Dentro de las apps, los bancos ticos hablan de **usted** y venden de **vos** (D2). La OCF escribe de **usted**, con tono de compañía y no de regaño, y en 2026 dijo en público que no ahorrar no es falta de disciplina. En la región, el habla local vende (vos en Argentina, «pa’ todo» en Colombia). Pero «controlar» se usa para vender crédito («difiere tu compra»). Lo que funciona con gente sin educación financiera no está medido en Costa Rica. Lo que hay apunta a: pregunta antes de números, verbos de la calle, nada de culpa.

### Cited Findings
- **Bancos ticos**: dentro de la app, ninguno de los 8 vosea en lo que se ve; BN y Promerica vosean en la ficha y en los anuncios. BCR vosea en su guía de 2026 [P, D2].
- La página de **Mis finanzas de BAC** vosea: «Visualizá tus ingresos y gastos», «Ayudanos a mejorar Mis Finanzas». La ficha de BAC dice «Revise», «Recategorice» [V] **[nuevo]**.
- **OCF**: de usted («Asuma el compromiso de cumplirla»), con infinitivos («anotar en qué se gasta el dinero», «detectar los gastos hormiga»). Tono de consejo práctico [V\*] **[nuevo]**. — [Delfino, 28 oct 2024](https://delfino.cr/2024/10/ocf-insta-a-fomentar-el-ahorro-como-el-primer-paso-para-el-bienestar-financiero-personal-y-familiar)
- **OCF 2026, sin culpa**: Montero dice que las dificultades para ahorrar «no pueden explicarse simplemente por una falta de disciplina o de interés» [V\*] **[nuevo]**. — [CRHoy](https://crhoy.com/economia/deudas-imprevistos-e-ingresos-bajos-truncan-intencion-de-ahorro-de-los-ticos/)
- **Prensa tica**: habla de la plata con ejemplos de casa («hacer un sinpe» para el pasaje del bus) [V] **[nuevo]**. — [Semanario Universidad](https://semanariouniversidad.com/?p=385712)
- **Región**: tú en México, Colombia y Perú; vos en Argentina (Ualá: «más usás la app, más rinden tus pesos» [V]); jerga en Nequi («pa’ todo») [P, D4, y V en la ficha de hoy].
- **Nu México** usa «Controla tus finanzas» como título para diferir una compra a 18 meses [V cap] **[nuevo]**.
- **Mobills**: arranca preguntando el objetivo, en primera persona («Entender minhas movimentações», «Descobrir o que mais prejudica minhas finanças») [V cap] **[nuevo]**. Las reseñas en español se quejan de la mala traducción [P, D4].
- **SINTESIS-R2** (simulación, no gente real): la tester simulada pide «hoy guardá tanto, hoy pagá tanto»; 15 de 36 quieren que la app les diga qué hacer; «mínimos» y «según el plan» frenan a 15 [P].

### Inferences
- [I] El voseo de Homecoming va a sonar como los anuncios de los bancos y no como sus pantallas. Eso puede ayudar (cercano) o restar seriedad. Se prueba con personas, no se decide aquí.
- [I] Un tono que funcionaría, armado con lo de arriba: **compañía sin culpa** (como la OCF 2026), **verbos de la calle** (DaviPlata «Mete Plata», «hacer un sinpe»), **preguntar antes de mostrar** (Mobills) y **decir qué hacer con un número** (lo que pide R2).
- [I] Palabras que hay que vigilar: «controla» (en la región suena a crédito), «sobre» (en CR es plata separada en el banco), «presupuesto» (el 60 % no lo hace; puede sonar a tarea). «Tu mes» y «lo que te queda» no chocan con nada que haya visto.
- [I] Riesgo de sesgo: la evidencia de tono viene de bancos, de la OCF y de fintechs, que hablan para vender o para educar, no de cómo hablan de plata los ticos entre ellos.

### Gaps
- No hay un estudio tico que compare usted, vos o tú, ni regaño contra compañía, en apps de plata.
- Los textos de educación financiera del BCCR no los revisé (no salieron en la búsqueda).
- Cómo hablan de plata los ticos de clase baja o rural, con sus propias palabras: no hay fuente en lo que encontré.

### Fuentes evaluadas
| Fuente | Quién | Interés o sesgo | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| Fichas de App Store (CR: BAC, BCR, BN, Popular; MX: Nu, Mercado Pago, Klar, Stori, Plata; BR: Nubank, Mobills; AR: Mercado Pago, Ualá; CO: Nequi; ES: Fintonic) | Apple; el texto lo escribe cada empresa | Venden su producto | Sí, para lo que declaran | Sí, HTML completo con `curl` (8 oct) |
| Capturas de Mobills, Nu MX y Plata | Cada empresa | Venta: camino feliz, datos de ejemplo | Sí, para cómo se ve | Sí, con Read |
| Página Mis finanzas de BAC CR | BAC | Vende; imágenes de 2021 | Sí | Sí |
| Delfino 2024 y 2026 sobre BCR | Delfino «En colaboración con» BCR | **Publirreportaje** pagado | No | Sí |
| Delfino 2023 sobre BN Sobres | Delfino (nota firmada, datos del banco) | Repite al banco | No | Sí |
| Delfino 2023 sobre la ENFIHO | Delfino sobre el INEC | Bajo; dato oficial | No (resume al INEC) | Sí |
| Delfino 2025 sobre la OCF 2025 | Delfino sobre la OCF | La OCF la financian las entidades financieras | No | Sí |
| CRHoy 2026 sobre la OCF 2026 | CRHoy | Igual | No | Sí, con `curl` |
| CRHoy 2026 sobre el salario escolar | CRHoy (cita a Hacienda y a BDS Asesores) | BDS es una firma de asesoría | No | Sí |
| Semanario Universidad 2026 sobre SINPE | Periódico de la UCR (datos del BCCR) | Crítico del decreto | No | Sí |
| Teletica 2026 sobre SINPE y efectivo | Teletica (cita a Hacienda y a McKinsey) | McKinsey es consultora | No | Sí |
| La República 2025 sobre el marchamo | Periódico (datos del INS) | Bajo | No | Sí |
| CRHoy 2022 sobre los dólares | CRHoy (datos de la SUGEF a una diputada) | Vieja (2022) | No | Sí |
| CRHoy 2026 sobre vivienda | CRHoy sobre CENFI-UH (ENAHO) | CENFI es del negocio inmobiliario | No | Sí |
| Delfino 2024 sobre la OCF (tono) | Delfino «En Tendencia» con material de la OCF | La OCF educa y la paga el sector | No | Sí |
| Resúmenes del buscador (Mobills, Organizze, salario escolar público, SINPE 2025, marchamo, dólares 2025, Unimer 2015, UCR 2025) | Buscador | Puede resumir mal | No | No: [R] |

### Hosts bloqueados (en un solo bloque)
- `www.mobills.com.br`: 403 en el CONNECT (con `curl`); WebFetch: ENOTFOUND.
- `www.organizze.com.br`: 403 en el CONNECT.
- `www.infobae.com`: 403 en el CONNECT; WebFetch: ENOTFOUND.
- `www.revistaeyn.com`: 403 en el CONNECT.
- `ticotimes.net`: 403 en el CONNECT.
- `semanariouniversidad.com` y `crhoy.com`: WebFetch dio ENOTFOUND, pero `curl` los abrió (200) y los usé así.
- `apps.apple.com/{país}/search?term=`: 404 (la página no existe; no es un bloqueo). Los IDs salieron del buscador.
- No apareció ningún captcha. No leí `robots.txt`. Dejé al menos 1 s entre pedidos.

### Cómo llegué aquí
- **Supuestos:** que lo que dice la ficha de la tienda es lo que la empresa quiere que se vea (no todo lo que la app hace); que una nota de Delfino o CRHoy resume bien los informes del INEC o la OCF; que «último año» en Semanario Universidad (julio 2026) es 2025.
- **Qué pesé más:** la ENFIHO del INEC, sobre las encuestas de la OCF, porque es oficial y cara a cara. Lo que leí en fichas y capturas, sobre los resúmenes del buscador.
- **Dudas:** las cifras de la OCF chocan con la ENFIHO por diseño, no por error. El dato de dólares es de 2022. Lo del salario escolar privado viene de una firma de asesoría. La lista de categorías ticas es mía.
- **Sesgos:** busqué desde afuera y el buscador me devolvió plantillas de EE. UU. cuando pregunté por «presupuesto familiar» (la descarté). Casi toda la prensa es del Valle Central. La OCF la financia el sector financiero, y BCR pagó las notas de sus sobres. Tiendo a favorecer lo que calza con Homecoming (apartar con nombre, sin culpa). Marqué lo que es de un grupo: el aguinaldo es de asalariados formales; el salario escolar, del sector público (y del privado que se apunta); el marchamo, de quien tiene carro (48,9 % de los hogares); la hipoteca, sobre todo de ingresos altos.
- **Skills:** leí `deep-research/references/researcher.md`, como pedía el encargo. No apliqué `artifact-design`, `dataviz` ni `artifact-diagramming`: son notas en Markdown para la síntesis, sin página ni gráfico.
- **Revisión independiente:** no corrió sobre estas notas. Queda para la síntesis (regla 12).
