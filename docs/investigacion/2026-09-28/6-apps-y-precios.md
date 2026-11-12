# Frente 6 · Apps comparables y qué cobran

Informe para Homecoming (PWA de finanzas personales, Costa Rica). Fecha: 2026-09-28. Autor: subagente de investigación.

Cómo leer la confianza:
- **[V] verificado**: abrí la fuente primaria hoy (página de la App Store, Google Play o del fabricante) y el dato está ahí.
- **[P] plausible**: solo vi el resumen del buscador, o una fuente secundaria; es coherente con otras fuentes, pero no lo leí completo.
- **[N] no encontrado**: lo busqué y no apareció, o la fuente estaba bloqueada.

Aviso honesto sobre las fuentes. El proxy del contenedor bloqueó casi todos los sitios de las apps (copilot.money, goodbudget.com, spendee.com, monefy.com, nubank, uala, mercadopago ayuda, ayuda.nequi, blog.nu.com.mx, baccredomatic.com, bncr.fi.cr, mizaldo.com, cashup.lat, ezerapp.com, Forbes, La Nación, Ámbito). Sí abrieron: **las páginas de la App Store de Apple** (todas), **Google Play**, ynab.com, nequi.com.co, fintonic.com, budgetbakers.com, delfino.cr, elfinancierocr.com y las guías de Apple para desarrolladores. Por eso los **precios salen de la lista de compras dentro de la app que muestra la App Store de EE. UU. hoy**: es la fuente más dura que hay, pero tiene dos límites: (1) la tienda muestra también planes viejos que siguen vigentes para suscriptores antiguos, y (2) las etiquetas son del fabricante («Premium», «Plus») y a veces no dicen si el precio es mensual, anual o de por vida. Donde no se sabe, lo digo.

---

## 1. Resumen en 10 líneas

1. **Lo que la gente paga en estas apps es la automatización**: conectar el banco (Goodbudget, Spendee, Wallet, Copilot, YNAB). Homecoming no puede ofrecer eso sin servidor, y en Costa Rica no hay banca abierta para una app pequeña. Entonces un PRO de Homecoming **no puede competir en lo que más se cobra**. [V para los precios; P para la banca abierta]
2. **Precios de hoy (App Store EE. UU., 2026-09-28)**: YNAB US$14.99/mes o US$109/año; Copilot US$13/mes o US$95/año; Goodbudget Premium US$9.99/mes o US$79.99/año; Spendee Premium US$5.99/mes o US$35.99/año (de por vida US$44.99); Wallet de US$5.99 a US$49.99 (de por vida US$29.99); Monefy Premium US$59.99. [V]
3. **Lo tico**: Diquis (Android, sin conexión, sin cuenta) cobra **₡499 al mes** por categorías propias [V, El Financiero, junio 2026]. Zaldo lee los correos del banco con un complemento de Gmail y tiene plan Pro con 14 días de prueba; el precio no lo encontré [P/N]. Ninguno de los cuatro bancos grandes tiene un presupuesto; BAC tiene «Mis Finanzas» (12 categorías, 48 subcategorías, automático) [V].
4. **Las billeteras latinas (Nequi, Mercado Pago, Nu, Ualá) son gratis** porque ganan con crédito, comisiones y el dinero depositado. Su patrón útil no es el precio: son **las cajitas con nombre** (Nequi: hasta 10 bolsillos; metas con fecha y aporte automático; «Colchón» con candado) y **apartar el día que te pagan** (Reservas de Mercado Pago programadas a la fecha del salario). [V Nequi; P el resto]
5. **Tres patrones validan lo que 6e9 ya propone**: un número de «cuánto podés gastar» (EZer lo llama «Gasto Seguro»), sobres anuales dentro de lo gratis (Goodbudget: 10 sobres normales + 10 anuales gratis, que son los «gastos del año»), y registrar un gasto escribiendo solo el monto (Monefy). [V]
6. **Lo que expulsa según las reseñas**: horas de configuración inicial (YNAB), la conexión al banco que falla después de pagar (Wallet, Copilot), anuncios con «oferta por tiempo limitado» todos los días (Monefy), lentitud y números que no cuadran en los gráficos (Spendee), rediseños seguidos (YNAB). [V, reseñas en la App Store]
7. **No copiar**: el negocio de préstamos dentro de una app de deudas (Fintonic ya es un comparador de préstamos con «FinScore»), la urgencia falsa, las 48 subcategorías, la cuenta obligatoria (Wallet pide Facebook o correo), y un gratis recortado a una sola billetera (Spendee). [V]
8. **Qué podría ser PRO sin traicionar el producto**: nada de la matemática, el plan, los recordatorios ni el respaldo. Lo honesto es **«Apoyá Homecoming»**: pagar lo que querás por SINPE Móvil, sin desbloquear nada, o con un regalo cosmético a palabra de honor. Cero servidor, cero tienda. Después, si hay demanda medida: un **acompañamiento humano** fuera de la app, pagado aparte.
9. **Si algún día va a la App Store**: Apple exige su compra dentro de la app para desbloquear cualquier cosa (guía 3.1.1: prohíbe llaves de licencia y códigos QR), cobra 15 % (programa de pequeños desarrolladores) más US$99 al año, rechaza «sitios web reempaquetados» (4.2) y pide que las apps de «servicios financieros» las publique una empresa, no una persona (5.1.1 ix). StoreKit 2 verifica la compra en el teléfono, sin servidor propio. [V, guías de Apple, actualizadas 2026-06-08]
10. **Recomendación**: no construir PRO en la beta. Anotar en el spec la regla «lo gratis alcanza para salir de la deuda» y, después de la beta, probar el botón «Apoyá» por SINPE con 5 personas: si nadie lo usa, no hay PRO que valga la pena construir.

---

## 2. Hallazgos con fuente y confianza

### 2.1 Apps de presupuesto (las que cobran)

**H1. YNAB** [V]
- Precio: US$14.99 al mes o US$109 al año (US$9.08 al mes). Prueba de 34 días en la web, sin tarjeta; 30 días en la App Store. Estudiantes universitarios: un año gratis con comprobante de matrícula. (ynab.com/pricing y ynab.com/college, abiertas; App Store: «YNAB Subscription US$14.99 / US$109.00».)
- No tiene versión gratis: todo va detrás del pago después de la prueba.
- Captura: manual o importando del banco (en EE. UU., Canadá, Reino Unido y parte de Europa; la ficha de la App Store menciona TrueLayer como proveedor regulado en el Reino Unido). [V]
- Número principal: «Ready to Assign» (lo que falta por asignar; la meta es que diga 0). [P]
- Check-in: una reseñadora de 2021 dice que dedica «1 a 3 minutos cada mañana» a revisar lo del día anterior y «unos 10 minutos al mes» a cuadrar cuentas. [V, reseña]
- Enganche honesto que pasa el §9: «Una semana antes de que termine la prueba te mandamos un recordatorio. No hay que cancelar: no se cobra si no te suscribís.» [V, página de precios]
- Lo que expulsa: «al principio toma unas horas armar las categorías y conectar los bancos»; «lo único difícil es entender cómo maneja las compras con tarjeta de crédito»; en 2025, «por favor, bajen la velocidad con los cambios de diseño… la app se siente atiborrada». [V, reseñas]
- Calificación: 4,8 con 61.669 votos (App Store EE. UU.). [V]

**H2. Copilot Money** [V]
- Precio: US$13 al mes o US$95 al año; un mes gratis. Sin versión gratis. [V, compras dentro de la app]
- Solo EE. UU.: «Institutions supported: 10,000+, US only». iPhone, iPad, Mac y web. [V]
- Captura: automática por conexión bancaria; categoriza con aprendizaje automático («Copilot Intelligence»). Sigue suscripciones y cobros repetidos. [V]
- Número principal y check-in: la ficha no lo dice. Otro frente (R3) reporta una «cola de revisión» de transacciones [P].
- Enganche: avisos de sobregiro, gasto raro y **día de pago**; «modo demo» para mostrar la app a otros sin enseñar tus finanzas (versión 7.1.1). [V]
- Lo que expulsa: «cuando pago con American Express a veces no captura la transacción… y la pone en la fecha equivocada; soporte no lo arregla» (reseña de 1 estrella, 2025). [V]
- Calificación: 4,8 con 30.354 votos. [V]

**H3. Goodbudget** (sobres) [V]
- Gratis para siempre y sin anuncios: **10 sobres normales y 10 sobres anuales**, 1 cuenta, 2 aparatos. [V la parte de sobres, App Store; P lo de cuenta y aparatos, reseñas de terceros]
- De pago: sobres y cuentas ilimitados, conexión al banco, 5 aparatos para compartir, 7 años de historial, soporte por correo. [V]
- Precios en la App Store: Premium US$9.99/mes o US$79.99/año. También aparecen «Plus» a US$5.99–7.99/mes y US$49.99–69.99/año. Según terceros, Plus se cerró a clientes nuevos en agosto de 2024 y solo lo conservan los viejos. [V los precios; P el cierre]
- Captura: manual; «programá transacciones y llená los sobres automáticamente» (el ritual del día de pago). Reporte de avance de deudas. [V]
- Se comparte en pareja (necesita su servidor: «tus datos se respaldan en el sitio de Goodbudget»). [V]
- Lo que gusta: «se parece al sistema de sobres en efectivo, estilo Dave Ramsey»; «algunos sobres se vacían cada mes y otros acumulan, como el ahorro». [V, reseñas]
- Calificación: 4,6 con 13.465 votos. [V]

**H4. Monefy** [V]
- Precio: «Monefy Premium» US$59.99 es la única compra listada; la ficha no dice si es anual o de por vida. El Financiero (junio 2026) dice «plan premium de hasta US$59,99». [V el precio; N el periodo]
- Captura: solo manual y muy rápida: «no tenés que llenar nada más que el monto». Calculadora incorporada. [V]
- Categorías: unas 15 por defecto; agregar categorías propias era de pago. [P, reseñas de terceros]
- Número principal: un gráfico de pastel del gasto con el saldo; la reseñadora dice «veo cuando pasa de verde a rojo». [V reseña; P la pantalla]
- **Sin servidor propio**: sincroniza entre aparatos usando **el Google Drive o Dropbox del usuario**. [V]
- Lo que expulsa: «anuncios constantes… al abrir la app, anuncio; después un anuncio de Premium en oferta (una "oferta por tiempo limitado" que sale todos los días y cada vez que abro)» (2023). «No hubo tutorial; no entendí nada los primeros 5 minutos.» [V, reseñas]
- Lo que retiene: «Tengo que ver mi cuenta del banco todos los días y anoto todo… ya salí de la deuda de la tarjeta gracias a esta app.» [V, reseña]
- Calificación: 4,7 con 6.705 votos. [V]

**H5. Wallet (BudgetBakers)** [V]
- Compras en la App Store: «Premium» US$5.99, US$14.99, US$24.99 y US$29.99; «Lifetime Premium» US$29.99; «3-Year Premium» US$49.99. Las etiquetas no dicen el periodo de cada una. Terceros: gratis con una billetera; Premium unos US$2.99/mes o US$22.99/año (dato viejo o de otra región, no lo pude confirmar). [V la lista; P la interpretación]
- De pago: conexión a bancos («4.000 bancos» en la App Store; «15.000» en su sitio), cuentas ilimitadas, reportes, acciones, presupuestos flexibles, compartir en grupo. [V]
- Para empezar hay que **entrar con Facebook o con correo**. [V, App Store]
- Su sitio hoy vende conectar tus datos a asistentes de IA (MCP y API). [V]
- Lo que expulsa: «pagué la suscripción porque la versión gratis no conecta al banco, y no pude conectar mi cooperativa»; «tengo de por vida y la sincronización con la web no funciona, me pide empezar de cero». [V, reseñas]
- Error de prensa: El Financiero (junio 2026) le atribuye a Wallet «US$9,08 al mes con plan anual o US$14,99 mensual»; esos son los precios de YNAB. [V]
- Calificación: 4,6 con 5.902 votos. [V]

**H6. Spendee** [V]
- Compras en la App Store: Premium US$5.99/mes, US$6.99/trimestre, US$35.99/año, **de por vida US$44.99**; Plus US$3.99 y US$27.99; otros «Premium account» a US$11.49 y US$28.99 (planes viejos). [V]
- Gratis: una billetera, un presupuesto y una etiqueta. Plus: presupuestos ilimitados y billeteras compartidas, pero manual. Premium: conexión al banco. [P, ayuda de Spendee vía buscador]
- Captura: manual, **escáner de recibos con IA** (nuevo) y banco en Premium. [V]
- Enganche: avisos de cómo vas con el presupuesto. [V]
- Lo que expulsa: «se cae seguido… a veces anotar un gasto tarda 30 segundos»; «un error en los gráficos muestra números incorrectos» (2025). «Para seguir un presupuesto tengo que verlo todos los días… una compra grande me saca del presupuesto» (quiere repartir un gasto grande en varios meses). [V, reseñas]
- Calificación: 4,6 con 6.252 votos. [V]

**H7. Fintonic** (España) [V]
- Hoy se presenta como **comparador de préstamos**: «con una única solicitud accedés a más de 40 entidades»; su número propio es el **FinScore** («la nota de tu perfil crediticio») y «CreditBuilder» con recomendaciones de IA. Conecta tus bancos con banca abierta para calcularlo. [V, App Store España y fintonic.com]
- Gratis para el usuario: «sin coste, sin compromiso»; gana cuando contratás un producto financiero a través de la app. [V «sin coste»; P el modelo]
- Calificación: 4,3 con 25.825 votos (App Store España). [V]
- Lección: una app de finanzas personales gratis terminó siendo un canal de venta de crédito. Para una app de deudas, eso es un conflicto de interés.

### 2.2 Billeteras de América Latina (gratis; ganan con crédito y comisiones)

**H8. Nequi** (Colombia) [V]
- Gratis («sin cuota de manejo»). 29 millones de usuarios según su ficha; 4,8 con 1,44 millones de votos en la App Store de Colombia. [V]
- **Bolsillos**: «ponele nombre y definí cuánta plata le vas a meter; podés crear **hasta 10** y ponerles el nombre que querás: para el bus, para los almuerzos, para comprar un libro». Al enviar plata, elegís si sale del «Disponible» o de un bolsillo. [V, nequi.com.co/personas/usa-tu-plata]
- **Metas**: nombre, **fecha** y, si querés, descuento automático del Disponible. Frecuencia diaria, semanal, **quincenal** o mensual. [V nombre, fecha y automático; P la frecuencia]
- **Colchón**: plata que desaparece del Disponible. «Protección extra» a elegir: **un tiempo límite, pedirle permiso a alguien de confianza o responder preguntas de cultura general**. [V]
- Número principal: el «Disponible». [V]
- Contradicción con R3: R3 decía «hasta 200 bolsillos» (fuente bloqueada). La página oficial de hoy dice **hasta 10**. Me quedo con la oficial.

**H9. Mercado Pago** [P]
- Sin «cajitas». En Argentina se llaman **Reservas** y en México aparecen como **Apartados**. Tienen nombre («Ahorro», «Viaje 2025»), dan rendimiento y siguen disponibles. Se pueden **programar cada mes en una fecha**: «si cobrás el sueldo el 5, programás que se aparte sola una cantidad fija». [P, prensa argentina y mexicana; ayuda oficial bloqueada]
- Modelo: gratis; gana con tarjeta de crédito, meses sin intereses, préstamos, cobros a comercios y la suscripción **Meli+**. [V, App Store]
- 4,8 con 1,44 millones de votos. [V]
- Confirma a R3: «cajitas» es el nombre de Nu, no de Mercado Pago.

**H10. Nu (Nubank)** [V/P]
- México: «Creá Cajitas para separar tu dinero y cumplir tus metas». [V, App Store México] Hasta 10 cajitas; rinden a diario; hay «Ahorro congelado» a plazo fijo y «Cajita Turbo». [P, blog de Nu vía buscador]
- Brasil: «Caixinhas» con nombre, monto meta y plazo. [P]
- Estudio de la propia empresa («Impacto Nu», más de 2.000 clientes): la mitad de quienes usan Cajitas mete plata cada mes. Es una encuesta interesada, no un experimento. [P]
- Gratis; gana con crédito. 4,7 (156.872 votos, México); 4,8 (1,64 millones, Brasil). [V]

**H11. Ualá** (Argentina, México, Colombia) [V/P]
- Cuenta con rendimiento diario, tarjeta, inversiones, préstamos; en México «reserva a plazo». Gratis; gana con crédito, inversiones y cobros a comercios. [V]
- Análisis de gastos automático por categorías con la tarjeta: una reseña de 2017 dice «te presenta análisis súper útiles sobre tus datos». [V la reseña; P el detalle de categorías]
- 4,7 con 81.896 votos (Argentina). [V]

### 2.3 Costa Rica

**H12. Bancos** [V]
- **BAC, «Mis Finanzas»** (desde agosto 2021): categoriza sola en 12 categorías y 48 subcategorías; deja repartir un movimiento, excluir movimientos y crear hasta 50 reglas para que lo que viene del mismo comercio caiga siempre en la misma subcategoría. Solo ve lo que pasa por BAC. También «Objetivos de ahorro» (BAC Objetivos). [V, Delfino 2021 y ficha de la App Store]
- **BCR Móvil, BN Móvil, Banca Móvil BPDC**: en sus fichas no hay presupuesto ni análisis de gastos; hay ahorro programado (BN) y planes de ahorro (Popular). BN tuvo «BNControl», que limita el uso de la tarjeta (cuándo, cuánto, dónde); según reseñas, parece abandonada. [V las fichas; P BNControl]
- Calificaciones en la App Store de Costa Rica: **BAC 4,5** (4.445), **BCR 3,4** (1.975), **BN 2,9** (4.296), **BPDC 2,9** (976). [V]

**H13. Apps de finanzas personales ticas o dirigidas a Costa Rica** [V/P]
- **Diquis** (Cachollo Labs, Kenny Ramos, Ciudad Cortés): Android desde el 13 de mayo de 2026, iPhone «antes de terminar 2026». «No pide correo, teléfono ni acceso a cuentas bancarias… arquitectura 100 % offline»; respaldo opcional en el Google Drive del usuario; la única conexión es para el tipo de cambio. **Gratis la versión básica; ₡499 al mes (US$0,99 en EE. UU.)** para elegir tus categorías y personalizar. Unos 50 usuarios en junio. [V, El Financiero, 13 de junio 2026]
- **Zaldo** (mizaldo.com): complemento de Gmail que lee las notificaciones de compra de BAC, Promerica, BN, BCR, Davibank, Davivienda, LAFISE, Wink, Banco General, Credisiman y Credix, y las guarda con un toque. Plan gratis «para siempre» y Pro con importación automática y 14 días de prueba. **Precio no encontrado.** Tiene servidor y cuenta. [P, resumen del buscador; sitio bloqueado]
- **CashUp** (cashup.lat; Play: «gabrielcoding»): presupuesto por categoría, metas, compartir en familia; el sitio dice que importa de Gmail y Outlook. En Google Play dice «No se recopilan datos» y trae respaldo cifrado. Precio no encontrado. [V Play; P el sitio]
- **EZer**: se anuncia como «la app de gastos más privada de Costa Rica», sin cuenta, sin nube, sin anuncios, sin conexión. **No es tica**: la dirección del desarrollador en Google Play está en Kanchipuram, India, y tiene páginas iguales para 76 países. Tiene **«Gasto Seguro»: cuánto podés gastar hoy después de facturas, presupuestos y metas**. Plus «cuesta menos que un café» (presupuestos, metas y cuentas ilimitadas); precio no encontrado. [V Play]
- **UPEE** (noviembre 2024): app de descuentos en 700 pymes con «educación financiera»; gratis. No es de presupuesto. [V, Delfino]
- Contexto útil (El Financiero, citando la Encuesta Actualidades 2025 de la UCR, al INEC, a Cefsa y a la Sugef): el endeudamiento abruma a más de la mitad de los hogares; el saldo promedio de deuda por persona casi se duplicó, a más de ₡10 millones, entre 2014 y 2024; la deuda de tarjetas pasaba de ₡4 millones por persona a fines de 2024. [V que El Financiero lo dice; no abrí las fuentes originales]

### 2.4 Reglas para cobrar (tiendas de apps)

**H14. Apple** [V, developer.apple.com, guías actualizadas el 8 de junio de 2026]
- **3.1.1**: para desbloquear funciones o contenido (suscripción, versión completa) hay que usar la compra dentro de la app de Apple. «Las apps no pueden usar mecanismos propios para desbloquear contenido, como **llaves de licencia** o **códigos QR**.» Las **propinas** al desarrollador también van por compra dentro de la app.
- **4.2**: la app tiene que ir «más allá de un sitio web reempaquetado».
- **5.1.1 (ix)**: las apps de campos muy regulados, «como banca y servicios financieros», deben publicarlas una empresa que presta el servicio, no una persona. Homecoming no presta servicios financieros, pero un revisor podría leerlo así. [V el texto; P la interpretación]
- **Comisión**: 15 % en compras y suscripciones para quien gana menos de US$1 millón al año (programa de pequeños desarrolladores). [V] Membresía: US$99 al año. [P, varias fuentes coinciden; la página oficial no la abrí]
- **StoreKit 2** verifica en el teléfono las transacciones firmadas por Apple; no hace falta servidor propio. [P, documentación de Apple y foros vía buscador]
- **Una PWA que no está en la App Store no cae bajo estas reglas**: puede recibir un SINPE y no tiene que pagar comisión. [P, deducción; las guías hablan de apps de la tienda]

**H15. Google Play** [P]
- Registro: US$25 una sola vez. Suscripciones: 15 %. Las cuentas personales nuevas deben probar la app con 12 personas durante 14 días antes de publicarla (varias fuentes secundarias; la ayuda de Google estaba bloqueada).

---

## 3. Tablas

### 3.1 Tabla comparativa

| App | Qué es | Cómo entra el gasto | Categorías | Número que pone primero | Check-in | Enganche y si pasa el §9 | Qué aburre o expulsa (reseñas) | Precio y modelo (2026-09-28) |
|---|---|---|---|---|---|---|---|---|
| **YNAB** | Presupuesto base cero | Manual o banco (EE. UU./UE/RU) | Las que armés (muchas) [P] | «Ready to Assign» [P] | Diario, 1–3 min; cuadre mensual [V reseña] | Aviso antes de que venza la prueba: **pasa** | Horas para configurar; tarjetas de crédito confusas; rediseños seguidos | US$14.99/mes o US$109/año; sin gratis; universitarios 1 año gratis [V] |
| **Copilot** | Rastreador automático | Solo banco, EE. UU. | Automáticas con IA | [N] | Cola de revisión [P] | Avisos de sobregiro y día de pago; modo demo: **pasa** | Transacciones que no entran o con fecha mala | US$13/mes o US$95/año; sin gratis [V] |
| **Goodbudget** | Sobres | Manual; banco en Premium | 10 sobres + 10 anuales gratis | Saldo de cada sobre [P] | Llenar sobres el día de pago [V] | El ritual del sobre: **pasa** | Poca queja en las reseñas visibles | Gratis real; Premium US$9.99/mes o US$79.99/año [V] |
| **Monefy** | Registro rápido | Manual, solo monto | ~15 [P] | Pastel con saldo [P] | El usuario anota a diario | Anuncios y «oferta por tiempo limitado» diaria: **no pasa** | Anuncios; sin tutorial | Gratis con anuncios; Premium US$59.99 (periodo no dicho) [V] |
| **Wallet** | Todo en uno | Manual; banco en Premium | Muchas, con subcategorías [P] | Saldo y gráficos [P] | [N] | Reportes; cuenta obligatoria | Banco que no conecta después de pagar; sincronización rota | Gratis con 1 billetera [P]; de US$5.99 a US$49.99; de por vida US$29.99 [V] |
| **Spendee** | Presupuesto y billeteras | Manual, recibo con IA; banco en Premium | Estándar | Resumen de la billetera [P] | Avisos de cómo vas | Avisos de límite: pasa | Lento, se cae, gráficos con números malos | Gratis 1/1/1 [P]; Premium US$5.99/mes, US$35.99/año, US$44.99 de por vida [V] |
| **Fintonic** | Hoy, comparador de préstamos | Banca abierta (España) | Automáticas | **FinScore** (nota de crédito) [V] | Mensual (FinScore) [V] | Nota que empuja a pedir préstamo: **no pasa** en una app de deudas | [N] | Gratis; gana con los préstamos que contratás [V/P] |
| **Nequi** | Billetera | Pagás con ella | — | «Disponible» [V] | — | Bolsillos (10), metas con fecha y automático, Colchón con candado: **pasa** | Fallas al abrir en iPhone (reseñas viejas) | Gratis; gana con crédito y servicios [V] |
| **Mercado Pago** | Billetera | Pagás con ella | — | Saldo que rinde | — | Reservas con nombre, programadas al día del salario: **pasa** [P] | [N] | Gratis; crédito, cobros, Meli+ [V] |
| **Nu** | Banco digital | Pagás con ella | — | Saldo y rendimiento | — | Cajitas con nombre (10), ahorro congelado: **pasa** [P] | [N] | Gratis; crédito [V] |
| **Ualá** | Billetera | Pagás con ella | Automáticas [P] | Saldo que rinde | — | Rendimiento que sube «si usás más la app» | [N] | Gratis; crédito, inversiones [V] |
| **BAC Mis Finanzas** | Función del banco | Automático, solo BAC | **12 y 48 subcategorías** [V] | Gastos e ingresos del mes | — | Gastos hormiga; reglas | [N] (app 4,5) | Gratis para clientes [V] |
| **BCR / BN / Popular** | Banca móvil | — | — | Saldos | — | Ahorro programado | Apps con 2,9 a 3,4 | Gratis; sin presupuesto [V] |
| **Diquis** (CR) | Registro sin conexión | Manual | Elegibles en pago | Proyecciones con gráficos [V] | [N] | Privacidad | Muy nueva (~50 usuarios) | Gratis; **₡499/mes** [V] |
| **Zaldo** (CR) | Lee correos del banco (Gmail) | Correo del banco, un toque | [N] | «En qué se te va la plata» | Al abrir el correo | Automatización | [N] | Gratis + Pro (precio [N]); 14 días de prueba [P] |
| **EZer** (India, páginas para CR) | Registro sin conexión | Manual, plantillas, 3 toques | Por presupuesto | **«Gasto Seguro»: cuánto podés gastar hoy** [V] | Avisos antes de pasarte | Privacidad | [N] | Gratis + Plus («menos que un café», [N]) [V] |

### 3.2 Qué ponen detrás del pago

| Qué se cobra | Quién lo cobra | ¿Homecoming podría ofrecerlo sin servidor? |
|---|---|---|
| Conexión al banco | Goodbudget, Spendee, Wallet, Copilot, YNAB, Zaldo | **No.** Necesita servidor y un agregador; en CR no hay banca abierta para esto [P] |
| Más sobres, billeteras o presupuestos | Goodbudget, Spendee, EZer | Sí, pero sería recortar el gratis a propósito. **No.** |
| Compartir en pareja o en varios aparatos | Goodbudget (5 aparatos), Wallet, Spendee | Solo con servidor, o con la nube del usuario (Monefy) |
| Historial largo | Goodbudget (7 años) | Ya es local e ilimitado |
| Categorías propias, íconos | Monefy, Diquis | Sí; es cosmético |
| Quitar anuncios | Monefy | Homecoming no tiene anuncios |
| Todo (sin gratis) | YNAB, Copilot | Contradice «lo gratis alcanza» |
| Soporte humano | Goodbudget, Copilot | Sí, fuera de la app (correo o WhatsApp) |

### 3.3 Rango de precios (para calibrar, no para copiar)

| Tipo | Rango de hoy |
|---|---|
| Mensual | US$3.99 (Spendee Plus) a US$14.99 (YNAB) |
| Anual | US$27.99 (Spendee Plus) a US$109 (YNAB) |
| De por vida | US$29.99 (Wallet) a US$44.99 (Spendee); Monefy US$59.99 si es de por vida |
| Tico | ₡499 al mes (Diquis) |

---

## 4. Recomendación

### 4.1 Ocho patrones que valen la pena (app de un archivo, sin servidor)

1. **Cajitas con nombre y para qué** (Nequi, Nu, Mercado Pago, Goodbudget). Homecoming ya tiene tres (deudas, imprevistos, gastos del año). Agregar solo el nombre opcional del ahorro (`fund.name`, ya en 6e9 B). No más cajitas: Nequi deja 10, pero su público mueve plata real dentro de la app.
2. **Apartar el día que te pagan** (Reservas programadas al día del salario; Metas automáticas de Nequi; «llenar los sobres» de Goodbudget). Homecoming no mueve plata, así que es la lista «Cuando te pagan, en este orden» y el recordatorio .ics del día de pago. Confirma 6e9 B punto 2.
3. **Un número para gastar** («Gasto Seguro» de EZer). Es el «Por semana: unos {week}» de 6e9 B. Lo nuestro es mejor: por semana en vez de por día (R1-métodos) y dice que es un cálculo.
4. **Sobres anuales en lo gratis** (Goodbudget da 10 sobres anuales sin cobrar). Los «gastos del año» son eso. Nunca pasarlos a PRO.
5. **Anotar solo el monto** (Monefy: «no tenés que llenar nada más que el monto»). Para la fase 3 de 6e9: monto + un botón de categoría, nada más.
6. **Respaldo en la nube del propio usuario** (Monefy con Google Drive o Dropbox; Diquis con Google Drive). En una PWA, lo más cercano sin servidor es que «Descargar respaldo» abra la hoja de compartir del iPhone para guardarlo en iCloud Drive o mandarlo por WhatsApp a uno mismo. Hay que probar en iPhone que la PWA instalada comparte archivos [P].
7. **Mostrar la app sin mostrar tus números** (el «modo demo» de Copilot). Homecoming ya tiene «Datos de ejemplo»; vale decirlo así en Ajustes: «Para enseñarle la app a alguien sin enseñar tus números.»
8. **Recordar antes de cobrar y decir la privacidad en una frase** (YNAB avisa una semana antes de que termine la prueba; EZer, Diquis y Copilot dicen qué hacen con tus datos en la primera pantalla). Si algún día hay cobro: aviso antes y nada automático. La frase de privacidad ya existe en espíritu; ponerla una vez en la bienvenida o en Ajustes: «Tus datos no salen de este teléfono.»

Patrón adicional, para después: **reglas que recuerdan el comercio** (BAC: hasta 50 reglas). Si llega «Pegar el mensaje del banco», la app puede recordar «Automercado → Comida de la casa» en el teléfono.

### 4.2 Cinco que no

1. **Urgencia falsa y anuncios** (Monefy: «oferta por tiempo limitado» todos los días). Viola el §9.
2. **Vender crédito desde la app de deudas** (Fintonic y su FinScore; las billeteras que ganan prestando). Homecoming no puede recomendar ni comparar préstamos: destruye la confianza.
3. **Muchas categorías y configuración larga** (BAC 12/48; Wallet con subcategorías; YNAB «unas horas»). Contra la simpleza. En 6e9 B, cinco partes de lo básico y opcionales es el techo.
4. **Cuenta obligatoria y automatización frágil como producto principal** (Wallet con Facebook o correo; bancos que no conectan después de pagar; Copilot que pierde transacciones). Si la promesa principal falla, la gente se va enojada.
5. **Un gratis recortado para empujar al pago** (Spendee: una billetera, un presupuesto, una etiqueta) y **rediseños seguidos** (YNAB). En Homecoming, lo gratis es el producto completo y la interfaz cambia poco.

También dudoso: el «Colchón» de Nequi con preguntas de cultura general para sacar la plata. Es ingenioso, pero en Homecoming el ahorro de imprevistos «es para usarlo» (Sussman y O'Brien 2016, en 6e9 B). Una traba para anotar una salida iría contra eso.

### 4.3 Qué podría ser PRO en Homecoming

Regla que propongo escribir en el spec antes de cualquier cobro: **«Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios, el respaldo ni los logros. Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis.»**

| Opción | Qué es | Qué exige | Choca con | Mi opinión |
|---|---|---|---|---|
| **A. «Apoyá Homecoming» por SINPE Móvil** | Un botón en Ajustes: «Homecoming es gratis y lo seguirá siendo. Si te ayudó, podés apoyar con lo que querás por SINPE Móvil al {número}.» No desbloquea nada. | Nada técnico. Un número SINPE y revisar con un contador cómo declarar esos ingresos [N]. | Nada. Solo funciona fuera de la App Store (en la tienda, las propinas van por compra de Apple). | **La mejor para después de la beta.** Mide si la gente valora la app sin romper nada. |
| **B. Regalo cosmético a palabra de honor** | Con A: «¿Ya apoyaste? Tocá aquí» y aparece un sticker o un tema de color extra. Sin verificar. | Nada. | Riesgo de que se sienta como juego (§9); hay que decir en una frase que es un gracias, no un premio. | Aceptable si se dice claro. Algunos lo usarán sin pagar; está bien. |
| **C. Acompañamiento humano** (el «coach» del spec §7) | Una sesión por WhatsApp o videollamada; la persona manda su respaldo si quiere. Se paga por SINPE. | Tiempo de alguien; guion; aviso de privacidad. Fuera de la app. | No choca con «sin servidor». Hay que confirmar si en CR la asesoría sobre deudas está regulada (Sugef o Sugeval) [N]. | Es lo único que las apps cobran y Homecoming podría dar mejor, porque es humano y tico. Probar con 5 personas antes de ponerle precio. |
| **D. Categorías propias y temas** (como Diquis a ₡499) | Nombres propios para las partes de lo básico, colores. | Un desbloqueo: en la PWA, código firmado a mano por Wilmer; en la App Store, compra de Apple. | Poco valor; recorta simpleza. | No. |
| **E. Dos teléfonos o pareja** | Compartir plan y pagos. | Servidor y cuentas, o la nube del usuario con permisos de Google/Apple. | Rompe «no hay servidor ni cuentas». | No, mientras esa sea la promesa. |
| **F. «Pegar el mensaje del banco»** | Anotar gastos rápido. | Nada de servidor (se hace en el teléfono). | Si es la única forma cómoda de usar «Tu plata», cobrarla deja el presupuesto a medias. | Gratis, cuando llegue. |
| **G. Versión en la App Store con compra única** | «Homecoming completo» o «Apoyo» por compra de Apple. | Envoltorio nativo (WKWebView o Capacitor), cuenta de Apple de US$99 al año, 15 % de comisión, revisión (4.2 y 5.1.1 ix), StoreKit 2 (verifica en el teléfono, sin servidor propio). Probablemente una empresa a nombre de Wilmer. | «Un solo index.html» pasa a tener un proyecto nativo al lado; dos versiones que mantener. | Solo si la tienda trae personas que Safari no trae. No para la beta. |

---

## 5. Riesgos

- **Precios cambian y la App Store mezcla planes viejos.** Wallet y Spendee tienen varias líneas con el mismo nombre. Uso los precios como rango, no como tarifa exacta.
- **Solo EE. UU. y alguna tienda regional.** No vi los precios en la App Store de Costa Rica (Apple la cobra en dólares, pero los montos pueden variar por región [P]).
- **Reseñas visibles = pocas y elegidas por Apple.** Leí entre 3 y 6 reseñas por app, no una muestra. Sirven para ejemplos de queja, no para medir cuánta gente se queja.
- **Datos de las billeteras vienen de prensa y blogs de las propias empresas** (Nu, Mercado Pago) con sesgo comercial. Lo que abrí de primera mano es Nequi (página oficial) y las fichas de la App Store.
- **Las apps ticas son muy nuevas** y sus datos vienen de notas de prensa (El Financiero, Delfino) que cuentan lo que dice el fundador.
- **Riesgo de producto**: un botón de «Apoyá» puede sentirse como pedir plata a gente endeudada. La frase tiene que dejar claro que no cambia nada y ponerse lejos del flujo de deudas (en Ajustes, no en Hoy).
- **Riesgo legal no revisado**: recibir SINPE de desconocidos (declaración ante Hacienda) y la asesoría sobre deudas (¿regulada?). No lo investigué.
- **Mi sesgo**: el encargo pide «qué podría ser PRO», y eso empuja a encontrar algo. Mi lectura honesta es que Homecoming no tiene hoy nada que valga una suscripción sin traicionar su promesa.

---

## 6. Preguntas abiertas

1. ¿Wilmer quiere ganar plata con Homecoming, o solo cubrir costos (dominio, Netlify, arte)? La respuesta cambia todo lo de PRO.
2. ¿«Apoyá por SINPE» con el número personal de Wilmer, o con uno de una empresa? ¿Qué dice un contador?
3. ¿La asesoría sobre deudas a personas está regulada en Costa Rica?
4. ¿Cuánto cobran Zaldo Pro, CashUp y EZer Plus? (Sitios bloqueados.)
5. ¿La PWA instalada en iPhone puede compartir el archivo de respaldo a iCloud Drive o WhatsApp con la hoja de compartir? Probar en el iPhone de Wilmer.
6. ¿Hay banca abierta o algún agregador en Costa Rica al que una app pequeña pueda conectarse? (Probablemente no; lo cubre R1-captura.)
7. En la prueba con 5 personas de la beta: «Si esta app costara ₡1,000 al mes, ¿la pagarías? ¿Qué tendría que tener?». Si nadie dice que sí, no hay PRO.

---

## 7. Fuentes evaluadas, una por una

Todas consultadas el 2026-09-28.

**Tiendas de apps (primarias; describen el producto real; el texto lo escribe el fabricante, con sesgo de venta; las compras dentro de la app las pone Apple)**
1. App Store EE. UU., YNAB (id1010865877). Abierta. Precios, reseñas, calificación.
2. App Store EE. UU., Copilot (id1447330651). Abierta. Precios, «US only», reseñas.
3. App Store EE. UU., Goodbudget (id471112395). Abierta. Sobres gratis, precios, reseñas.
4. App Store EE. UU., Monefy (id1212024409). Abierta. Precio, sincronización con Drive/Dropbox, reseñas de anuncios.
5. App Store EE. UU., Wallet (id1032467659). Abierta. Precios, inicio con Facebook o correo, reseñas.
6. App Store EE. UU., Spendee (id635861140). Abierta. Precios, escáner con IA, reseñas.
7. App Store España, Fintonic (id672220319). Abierta. Comparador de préstamos, FinScore.
8. App Store Colombia, Nequi (id1075378688). Abierta. 29 millones, calificación.
9. App Store Argentina, Ualá (id1279808159). Abierta.
10. App Store Argentina, Mercado Pago (id925436649). Abierta; mostró la descripción de México (Meli+, meses sin intereses).
11. App Store México y Brasil, Nu (id814456780). Abiertas. «Creá Cajitas».
12. App Store Costa Rica: Banca Móvil BAC (id465508552), BCR Móvil (id583646267), BN Móvil (id1083667456), Banca Móvil BPDC (id1127658009). Abiertas. Funciones y calificaciones.
13. Google Play, EZer (com.ezer.personal_finance). Abierta. «Gasto Seguro», dirección en India.
14. Google Play, CashUp (com.gabrielcoding.cashup). Abierta.
15. Google Play, YNAB. Abierta, sin datos nuevos.
- Nota: el historial de versiones de algunas fichas de EE. UU. terminaba en diciembre de 2025, mientras la de Nequi mostraba una versión del 18 de setiembre. Puede ser caché. Los precios pueden tener ese mismo atraso.

**Sitios de los fabricantes (primarios, con sesgo de venta)**
16. ynab.com/pricing. Abierta. Precios, prueba de 34 días, aviso antes de cobrar.
17. ynab.com/college. Abierta. Año gratis para universitarios.
18. nequi.com.co/personas/usa-tu-plata. Abierta. Bolsillos (hasta 10), Colchón con protección, Metas.
19. fintonic.com (España). Abierta. Préstamos «sin coste», FinScore.
20. budgetbakers.com/en/products/wallet. Abierta. Gratis manual; Premium con banco; de por vida; MCP y API.
21. Ayuda de Spendee, soporte de BudgetBakers, blog de Goodbudget, ayuda de Nequi, blog de Nu México. **Bloqueadas**; solo resúmenes del buscador. Plausibles.

**Prensa (secundaria)**
22. El Financiero CR, «Esta app le ayuda en la gestión de sus finanzas personales y respeta su privacidad» (13 de junio de 2026). Abierta. Diquis y ₡499. Sesgo: cuenta lo que dice el fundador; se equivoca en el precio de Wallet.
23. Delfino.cr, «Bac Credomatic habilita herramienta Mis Finanzas» (agosto 2021). Abierta. Es casi un comunicado de BAC; de 2021, puede haber cambiado.
24. Delfino.cr, «UPEE» (noviembre 2024). Abierta. Tono de comunicado.
25. La Nación, Ámbito, El Cronista, iProfesional, Telediario (Reservas y Apartados de Mercado Pago). **Bloqueadas**; resúmenes. Prensa con notas de servicio, a veces patrocinadas.
26. Forbes Advisor, The College Investor, FinCompareLab, Finny, CostBench (reseñas de Copilot, Goodbudget, YNAB, Wallet). Solo resúmenes; sitios con afiliados y sesgo comercial. Los uso solo para datos que la App Store no da (cierre de Plus en Goodbudget, gratis de Wallet y Spendee).

**Reglas de las tiendas (primarias)**
27. Apple, App Review Guidelines (actualizadas el 8 de junio de 2026). Abierta. 3.1.1, 4.2, 5.1.1 (ix).
28. Apple, App Store Small Business Program. Abierta. 15 %.
29. Apple, documentación de StoreKit y foros (verificación en el teléfono). Solo resúmenes. Plausible.
30. Google Play (registro de US$25, 15 %, 12 probadores). Solo fuentes secundarias; la ayuda de Google estaba bloqueada.

**Otros informes de esta misma investigación (para no contradecir)**
31. R1-métodos y R3-enganche (mismo equipo, hoy). R3 decía «hasta 200 bolsillos» en Nequi; la página oficial dice 10. R3 y este informe coinciden en que «cajitas» es de Nu, no de Mercado Pago.
32. `docs/investigacion/2026-09-28/LEEME.md`, sección B3 (ideas de PRO sin precios). Este informe la completa con precios.
