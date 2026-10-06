# Escéptico · «Vanguardia 3 · El top de Finanzas en las tiendas»

Fecha: 2026-10-06. Reviso `vanguardia/3-top-tiendas.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**Cómo lo revisé.** A las 02:10 UTC bajé de nuevo con curl las gráficas de Finanzas de la App Store de los 9 países y las comparé con la foto que guardó el autor (00:56 UTC). Las leí con un lector mío, no con el suyo. Bajé el top de Play con la misma librería (`google-play-scraper` 10.1.3; no hay otra vía que responda). Abrí 27 fichas de la App Store, 75 páginas del top 100 tico y más de 30 fichas de Play. Agregué India, Corea, Japón, Indonesia y Nigeria para ver lo «mundial». No vi capturas: los servidores de imágenes de las dos tiendas están bloqueados. **Nada comprobado en iPhone.**

---

## En corto

- **Las listas están bien copiadas.** Las 18 tablas de la App Store calzan nombre por nombre y puesto por puesto con la foto de las 00:56. La de Play de Costa Rica sale idéntica a las 02:11 [V]. Los conteos (164 de 270, 85/79, 60 de 135) cuadran.
- **Las cifras de las fichas están bien.** Calificaciones, fechas, citas, vendedores y descargas: confirmé más de 40 datos y no hallé uno malo [V].
- **Lo que no se sostiene:**
  1. **«Pago único, sin suscripción»** como lección de precio. La #1 de pago (Registro Contable) y Money Pro venden suscripción adentro. Spent, que el informe pone como referencia de precio, cobra por mes o por año.
  2. **«SINPE Móvil vía Kash».** Kash no es SINPE: pasa plata entre tarjetas con un «Kashtag».
  3. **«Todas las que suben dicen "sin Excel"».** Lo dicen 6 de 26 fichas. Rocket Money, Finanzguru, Emma y Monarch, no.
  4. **Tabs, «la más parecida de toda la investigación» con marca [V].** Es un juicio. Y D4 ya tenía a Desdeuda, que por funciones se parece más.
  5. **Dos apps ticas de Play tomadas como señal** («Calculadora de préstamos Ultra», «Daily Loan») tienen señales de alerta: vendedor que no calza, millones de descargas en meses, casi sin reseñas.
- **Lo que faltó de fondo:** el informe no le dice a Wilmer que **estas listas miden descargas, no diseño**. En el top 25 de Finanzas de 14 países no hay ni una app con «Editors' Choice». Copilot (finalista ADA 2024) e YNAB ni siquiera están en el top 200 de EE. UU. [V].

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Foto a las 00:57 UTC; en Costa Rica, 5 oct ~18:57 | Confirmada | Archivos guardados a las 00:56–00:57 UTC; Costa Rica es UTC−6 [V]. |
| 2 | `/iphone/charts/6015` trae gratis y de pago: 25 con nombre y 175 números (top 200); la ruta vieja redirige | Confirmada | Mi bajada de las 02:10: 9 países, 2 listas, 25 + 175 [V]. La ruta vieja da 301 [V]. |
| 3 | Las 9 tablas de la App Store (gratis y de pago, 15 primeras) | Confirmada | Calzan con la foto de las 00:56 [V]. Una hora después cambian: 3 de 135 salen del top 15 gratis; 13 de 135 del de pago, y 71 puestos de pago se mueven [V]. |
| 4 | Las 9 tablas de Play gratis, con la librería | Confirmada, con una salvedad nueva | Calzan con la salida guardada; Costa Rica idéntica a las 02:11 [V]. Pero la misma librería, pedida por «más ingresos», devuelve **la misma lista** que «gratis» en 6 de 9 países, y por «de pago» falla [V prueba mía]. No distingue colecciones: el dato de Play es aproximado. |
| 5 | 164 de 270 son bancos o billeteras (61 %); 85/5/13 y 79/1/24 | Confirmada | Recontado fila por fila: 164/270 = 60,7 % [V conteo; tipos I]. |
| 6 | «Apps de presupuesto personal: 3 (Rocket Money, Finanzguru, Parker)» | Confirmada para esa foto; frágil | A las 02:10 Rocket Money ya estaba en el #16: quedan 2 [V]. |
| 7 | «Apps para salir de deudas: 0» | Confirmada a medias | Serasa (#8 Brasil) dice «limpe seu nome» y negocia deudas [V]; el informe la puso como «puntaje». Son 0 las que ayudan a pagar por tu cuenta. |
| 8 | 60 de 135 de pago son de presupuesto | Confirmada a medias | España suma 8 metiendo «Split» (dividir recibos). Sin ella, 59 [V]. |
| 9 | «casi todas de **pago único, sin suscripción**» | **Refutada** | Registro Contable (Remove Ads), la #1 en 3 países, vende «1 Month Subscription» (US$2,49) y «1 Year Subscription» (US$19,99) para sincronizar [V ficha]. Money Pro vende PLUS y GOLD por suscripción [V]. iXpenseIt vende respaldo en línea (US$2,99 y US$17,99) [V]. MoneyStats vende conexión bancaria [V]. Sin compras adentro: HomeBudget, Mis Gastos, Registro Contable Classic, tambo. y Cashtra [V]. |
| 10 | Realbyte entre las 4 primeras de pago en 8 de 9 países | Confirmada | ID 564730202, vendedor Realbyte Inc. [V]. |
| 11 | Realbyte: «la versión de pago solo quita anuncios» | Refutada en parte | También vende la sincronización por suscripción (fila 9) [V]. |
| 12 | En Costa Rica la #1 de pago tiene 3 calificaciones; Cashtra (#1 España) tiene 0 | Confirmada | CalcTape, 3; Cashtra, 0 [V]. |
| 13 | Costa Rica: bancos, clave aparte, billeteras, Trust #1 en las dos tiendas; cripto no entra al top 15 de los otros 8 | Confirmada | [V] listas. |
| 14 | Tabs: voseo («cuánto debés», «Simulá»), «¿y si…?», datos en el teléfono, sin cuenta [V ficha de Play] | Confirmada | Ficha de Play, `gl=CR` [V]. |
| 15 | Tabs «Pro: ₡3 100, pago único [V ficha de Play]» | Confirmada; fuente corrida | Play dice «₡3 100,00 por elemento», no «pago único». «Compra única (sin suscripción)» lo dice la ficha de la App Store: US$6,99, o US$8,99 con Compartir en familia [V]. |
| 16 | Tabs #61 en Costa Rica y en ningún otro de los 9 | Confirmada | Top 200 de los 9 países, a las 00:56 y a las 02:10 [V]. A las 02:10 ya estaba en el #72. |
| 17 | Tabs salió en agosto 2026 (Play 1 ago; iOS 1.0 el 25 ago) | Confirmada | [V] las dos fichas. |
| 18 | Tabs y Spent son de RIP Wallet; vendedor Joseph Murillo en la App Store | Confirmada | Play: «RIP Wallet» con solo esas 2 apps. App Store: «© 2026, RIP Wallet» y soporte en ripwallet.co [V]. |
| 19 | «Es la competencia más parecida a Homecoming que ha salido en toda la investigación [V: no aparece en ningún informe anterior]» | **Refutada como [V]** | Es un juicio: va [I]. D4 se corrigió a las 00:47, antes de este informe (01:15), y ya traía a **Desdeuda**: bola de nieve, avalancha, sin cuenta, datos en el teléfono [V D4]. D-veredicto dice que por funciones Desdeuda se parece más. Tabs es la más parecida por país e idioma. |
| 20 | Tabs: iOS 26 calif., 4,9; Play 1 000+ (≈1 186); tuteo en la App Store; capturas oscuras y un amarillo | Confirmada | [V]. Faltó: la app de iPhone pide **iOS 26 o posterior** [V ficha]. |
| 21 | Reseña de Tabs: «Estar corriendo la pestaña no es preciso» | Confirmada | Play, 16 set 2026, 3 estrellas [V]. |
| 22 | Spent: Play desde feb 2025; 5 000+ (≈7 203); ₡620–₡5 400; iOS 66 calif., 4,5; «No se recopilan datos»; «está muy chiva» | Confirmada | [V]. «Desde» se queda corto: en iPhone dice «© 2023 Joseph Murillo» [V]. |
| 23 | Idea 4: precio de PRO de pago único, con referencia «₡620–₡5 400 (Spent)» | **Refutada** | Spent cobra suscripción: «Mensuales» US$1,39 y «Anuales» US$11,99 en la App Store tica [V]. No es referencia de pago único. |
| 24 | Rocket Money: 396 595 calif., 4,5; Play desde jul 2016; «over 10 million members»; Rowan; reseña de los comerciales | Confirmada | [V]. |
| 25 | Finanzguru: 127 643, 4,7; Play desde feb 2018; Höhle der Löwen; «Kündigungsfunktion per Fingertipp»; rastreo | Confirmada | [V]. |
| 26 | Parker: CO #4, CR #22, ES #141; 1 906, 4,7; 1.0 el 21 nov 2025; citas; «No se recopilan datos» | Confirmada | [V]. «Es de una persona sola» sale del nombre del vendedor (isaac Almanza): va [I]. Faltó: cobra suscripción (Pro Mensual COP 14 900; Pro Anual COP 99 900) [V]. |
| 27 | tricount: 43 259, 4,8; «más de 21 millones»; Play desde jul 2011; reseñas de julio 2024; «sin las barras» | Confirmada | [V]. Faltó: en Play el desarrollador hoy es bunq [V]. |
| 28 | Cashtra: 1.0 en junio 2026; «Límite Seguro para Gastar»; facturas urgentes arriba | Confirmada | 1.0 el 19 jun 2026 [V]. |
| 29 | tambo.: #1 de pago en Argentina, 4 calif., «Sin registrarte ni conectar tu banco» | Confirmada | [V]. |
| 30 | Emma: #32; 26 790; «© 2017»; «award-winning» sin decir cuál; «Too expensive»; «UI is not overly intuitive» | Confirmada | [V]. Ojo: «Bad after update» es de mayo de 2022 [V]. |
| 31 | Monarch: #70; 112 751, 4,9; reseña «NOT FOR YOU!!» de junio 2026 | Confirmada | 2 jun 2026, 3 estrellas [V]. |
| 32 | Pierre, Quanto, Ditch, Digitt, Updraft (#162 RU), Anyfin (#66 DE), Zenfi (#75 MX) | Confirmada | Puestos, calificaciones y citas [V]. Quanto también está en México (#85) y cobra suscripción [V]. |
| 33 | Money Pro: entre las 9 primeras de pago en 6 países; citas; reseña tica | Confirmada | [V]. Pero cobra PLUS y GOLD por suscripción (fila 9). |
| 34 | «sin hoja de cálculo» en 6 fichas | Confirmada en lo que abrí | Parker, Tabs, Spent y Ditch [V]. EveryDollar y Mobills no las abrí. |
| 35 | Esencial 7: «Las que suben lo dicen en la primera línea»; idea 2: «Todas las que suben lo dicen [V]» | **Refutada** | Rocket Money, Finanzguru, Emma, Monarch, Cashtra, Quanto y tambo.: 0 menciones en la descripción [V]. En Parker sale en el segundo párrafo [V]. |
| 36 | Accesibilidad declarada: 0 de 26; Apple dice que es voluntaria | Confirmada | Revisé 16 de las 26: ninguna declara [V]. Apple: «voluntary to start» [V developer.apple.com]. Matiz: YNAB, fuera de las 26, sí declara [V]. |
| 37 | Privacidad: 5 «No se recopilan datos»; 11 con rastreo | Confirmada en lo que abrí | Las 5 [V]. De las 11, confirmé 6: Finanzguru, tricount, Emma, Pierre, Quanto y Ditch [V]. |
| 38 | Vanguardia que dura: «**SINPE Móvil** vía Kash (2019)» | **Refutada** | La ficha de Kash habla de tarjetas de débito y «Kashtag»; «SINPE» no aparece ni una vez [V Play]. El propio informe, en la sección 5, la describe como «enviar plata entre tarjetas de débito». |
| 39 | Fechas «en Play desde» (Venmo 2010, Cash App 2013, Mercado Pago 2014, Nequi 2016, BN SINPE 2017, Kash 2019, Kalshi 2022, Polymarket 2024) | Confirmada; es un piso | [V]. Pero Play da otra fecha según el país: Klarna sale 1 nov 2018 (EE. UU.), 5 mar 2017 (Alemania) y 10 jun 2025 (Costa Rica) [V]. No es la fecha real de salida. |
| 40 | Tabla «Vanguardia que dura», columna «Qué se ve» (saldo arriba, botón de enviar, ✓) | No pude verificar | El informe dice que no vio ni una captura, y esa columna va sin marca. Debe ir [I] o citar D2/D4. |
| 41 | Patrón que dura: «Presupuesto de pago único» | Refutada | Ver fila 9. Además es un precio, no un patrón de interfaz. |
| 42 | Moda: «Estética oscura premium»; 6 de 26 con capturas oscuras; 4 de 6 de 2025–2026 | No pude verificar; base débil | El color de fondo es el color dominante de la imagen de la tienda, con su marco de marketing. Finanzguru sale #3C308F, su morado de marca, no una pantalla oscura [V dato · I lectura]. Emma (2017) y Finanzguru (2018) son viejas. D3 pone el modo oscuro como cosa común. Lo único explícito es Lingot hablando de sí misma: 0 calificaciones, 1.0 el 7 ago 2026 [V]. |
| 43 | Moda: IA que anota; «Sin servidor no hay IA en una PWA [I]» | Confirmada la lista; la inferencia está mal planteada | Homecoming sí tiene servidor: la bóveda del respaldo cifrado (CLAUDE.md). El freno real es la promesa de privacidad, no la falta de servidor [I]. |
| 44 | Moda: Kalshi #1 en las dos tiendas de EE. UU.; Polymarket; «KLS #92 en Costa Rica» | Confirmada | [V]. Ojo: KLS es de Voris B.V., no de Kalshi [V]. Puesta en la fila de Kalshi confunde. |
| 45 | Freecash en el top 15 de Play en 4 países | Confirmada | EE. UU., RU, Alemania, España [V]. |
| 46 | «Designed for the 'gram» (RIP Wallet AI, Nasir Ahmed Khan) | Confirmada | [V]. Tiene 0 calificaciones: no prueba una tendencia. |
| 47 | Tabla de instalaciones en Costa Rica (13 apps: rango, número interno, año) | Confirmada | Fila por fila con `gl=CR` [V]. |
| 48 | BN Móvil no está en el top 50 de Play | Confirmada | 02:11 [V]. |
| 49 | 7 apps de clave en el top 100 tico; Promerica Token «lo publica Promerica de Honduras» | Confirmada | DAVIbank Token #28, Promerica Token #44, Llave Digital #69, Mucap Token #74, BCT Code+ #76, Davivienda Token Virtual #80, Código MiCredix #85 [V]. El enlace del desarrollador dice «banco-promerica-de-honduras-s-a» [V]. |
| 50 | 7 cripto más en el top 100 tico | Confirmada; se quedó corta | OKX #67, Lulubit #73, HashKey #82, Coinbase #84, RedotPay #87, SafePal #88, Cake Wallet #97 [V]. Por el nombre, también Gocrypto (#83) y fomo (#49) [I]. |
| 51 | SINPE-TP: Pasajero, del BCCR, #39 | Confirmada | [V]. |
| 52 | «Calculadora de préstamos Ultra» #12 → «Hay gente buscando "¿cuánto me sale la cuota?"» [I] | Inferencia débil | Salió el 23 mar 2026. Tiene 1 M+ descargas (≈1,55 M) y la librería no le da calificación. Paquete «com.utra.cacu.ksuy», vendedor «Paulo DEV» [V Play]. Esas señales calzan con instalaciones compradas o con una app de préstamo disfrazada [I, sin probar]. No sirve como señal de lo que busca la gente tica. |
| 53 | Play tico, top 50: «Daily Loan (en realidad, un registro de gastos) #30, Money Manager #34, Money Tracker #37, MoneyWise #41» | Puestos confirmados; lectura floja | «Daily Loan – Money Tracker» es de «SUMMIT CITY PROSTHETICS & ORTHOTICS, INC.»: 1 M+ desde enero 2026, 10 243 calificaciones y 4 reseñas. «Money Tracker» es de «FORT COLLINS AFRICAN DRUM AND DANCE COLLECTIVE», del 15 ago 2026 [V Play]. Un vendedor que no calza con la app es señal de alerta [I]. No deberían contarse como apps de presupuesto sin aviso. |
| 54 | «Del 16 al 50, los nombres de 19 a 23 apps prometen "préstamo" o "crédito" en Colombia, México y Argentina» | Refutada en parte | Con «préstamo», «crédito», «credit» o «loan» en el nombre, en la salida guardada: México 20, Argentina 11, Colombia 10 [V nombres]. Para llegar a 19–23 hay que contar nombres que no lo dicen (LanaYa, KrdYA, Voda…) [I]. |
| 55 | «Apple premia lo mismo (Vanguardia 1: grug, "no login. no cloud")» | Confirmada por otro | El escéptico de Vanguardia 1 lo confirmó en la ficha y en la entrevista de Apple [V allá]. Yo no lo abrí. |
| 56 | Idea 3: «¿Y si…?» con número escrito; «cómo está hoy en Homecoming: [NV]» | Ya se puede contestar | En `app/index.html` no hay ningún control deslizante: `type="range"` 0 veces, `role="slider"` 0 veces; los campos de monto usan teclado decimal [V código]. La idea ya está cumplida. No comprobado en iPhone. |

---

## Lo que faltó

1. **«Trending worldwide».** El informe se queda en 9 países de América y Europa. Miré el top gratis de Finanzas de India, Corea, Japón, Indonesia y Nigeria (02:1x UTC): mandan igual las billeteras y los bancos (Google Pay y PhonePe; PayPay; KakaoPay y Toss #9; GoPay; OPay) [V]. Eso refuerza su conclusión, pero no lo dice. Y deja fuera apps que la gente de diseño suele citar, como Toss [I, de memoria general].
2. **Top de descargas no es vanguardia de diseño.** En el top 25 de Finanzas de esos 14 países, **0** apps tienen la marca «Editors' Choice» de Apple [V dato de las gráficas]. Copilot (Editors' Choice, finalista ADA 2024, 30 514 calif.) e YNAB (61 783) **no están en el top 200 gratis de EE. UU.** [V]. Esto tenía que ir en «Lo esencial», con estas palabras: la lista dice qué se descarga, no qué está bien diseñado.
3. **La sección 4 no es de interfaz.** Mezcla categorías (billetera, cuotas, puntaje) y precios («pago único») con patrones. El encargo pedía qué se ve, dónde está el número y qué pasa al tocar. Sin capturas no se puede; el título de la sección debió decirlo.
4. **Cuánto se mueve la foto.** En 73 minutos: Tabs bajó del #61 al #72, Spent del #54 al #60, Rocket Money del #13 al #16 y Cashtra del #1 al #2 de pago [V]. Lo gratis es estable; lo de pago y los puestos de abajo, no.
5. **Suscripciones dentro de las de pago** (filas 9, 11, 23, 33). Cambia la lección de precios para PRO.
6. **Señales de alerta en Play tico** (filas 52–53): vendedor que no calza, descargas enormes en pocos meses, casi sin reseñas. No sé si son préstamos disfrazados [NV]; sí sé que no sirven como señal de demanda.
7. **Desdeuda** (D4) como comparación al lado de Tabs.
8. **Tabs en iPhone pide iOS 26** [V]. Cuánta gente tica queda fuera: [NV]. Homecoming, como PWA, no tiene ese tope [I].
9. **Una reseña de Spent pide un tutorial**: «esta muy chiva, pero necesito un pequeño tutorial de para qué sirve» [V Play, junio 2026]. Hasta lo «chiva» necesita bienvenida [I].
10. **«Fuentes evaluadas»** junta 28 fichas de la App Store en una fila y 21 de Play en otra. El encargo pedía una por una.
11. **Ingresos.** Ni Apple (la página trae solo gratis y de pago) ni la librería de Play dan la lista de más ingresos. Las apps que más cobran por suscripción no se ven así [V · I].

---

## Correcciones concretas

Texto exacto del informe → texto propuesto.

1. Esencial 1: «**Apps para salir de deudas: 0** [V].» → «**Apps que ayuden a pagar deudas por tu cuenta: 0** [V]. Serasa (#8 Brasil) negocia deudas con los acreedores.»
2. Esencial 2: «casi todas de **pago único, sin suscripción** [V conteo].» → «se compran de entrada; pero las dos más vistas, Registro Contable y Money Pro, además venden suscripción adentro [V fichas].»
3. Esencial 4: «(Pro: ₡3 100, pago único)» → «(Pro: ₡3 100 en Play; «compra única, sin suscripción» según la App Store)».
4. Esencial 4: «**Es la competencia más parecida a Homecoming que ha salido en toda la investigación** [V: no aparece en ningún informe anterior].» → «**Es la competencia más parecida por país e idioma** [I]. Por funciones se parece más Desdeuda (D4: bola de nieve y avalancha) [V D4].»
5. Esencial 7: «Las que suben lo dicen en la primera línea.» → «Varias apps chicas lo dicen de entrada (Tabs, Spent) [V].»
6. Agregar a «Lo esencial» un punto 8: «**Estas listas miden descargas, no diseño.** En el top 25 de Finanzas de 14 países no hay ni una app con «Editors' Choice»; Copilot e YNAB no están en el top 200 de EE. UU. [V].»
7. «Cómo lo hice», Google Play: agregar «Ojo: la librería no distingue listas; pedida por «más ingresos» devuelve la misma que «gratis» en 6 de 9 países [V].»
8. Sección 2: «los nombres de 19 a 23 apps prometen «préstamo» o «crédito» en Colombia, México y Argentina [V nombres · I conteo]» → «con «préstamo», «crédito» o «loan» en el nombre hay 20 en México, 11 en Argentina y 10 en Colombia [V nombres]; con nombres que lo sugieren sin decirlo, más [I]».
9. Sección 3, Registro Contable: «la versión de pago solo quita anuncios» → «la versión de pago quita anuncios y además vende la sincronización por suscripción (US$2,49 al mes o US$19,99 al año) [V]». Y «El **modelo de precio** sí: pago único.» → «El precio sirve a medias: la app se compra una vez, pero sincronizar se cobra por mes o por año [V].»
10. Sección 4, tabla que dura: «**Presupuesto de pago único** | Calendario, estadísticas, categorías | Realbyte (2013; 10 M+), Money Pro, HomeBudget, iXpenseIt [V]» → «**Presupuesto que se compra de entrada** | … | Realbyte, Money Pro e iXpenseIt venden además suscripción; HomeBudget no [V]».
11. Sección 4, billetera: «**SINPE Móvil** vía Kash (2019) y BN SINPE Móvil (2017) [V]» → «SINPE Móvil, dentro de cada banco y en BN SINPE Móvil (2017) [V]. Kash (2019) pasa plata entre tarjetas con «Kashtag»; no es SINPE [V ficha]».
12. Sección 4, columna «Qué se ve (según fichas y D2/D4)»: poner [I] al final de cada celda, o la fuente exacta de D2/D4.
13. Sección 4, moda: «Capturas casi todas oscuras en 6 de 26 fichas (…) [V dato · I fechas]» → «No sé si es moda. El color de fondo de las capturas mezcla marco y pantalla (Finanzguru sale con su morado de marca), y Emma y Finanzguru son de 2017–2018 [V dato · I lectura].»
14. Sección 4, moda IA: «Sin servidor no hay IA en una PWA [I]» → «Homecoming usa su servidor solo para el respaldo cerrado; mandar datos a una IA rompería esa promesa [I].»
15. Sección 4, moda apuestas: «KLS #92 en Costa Rica [V]» → «KLS (de Voris B.V., otra empresa) #92 en Costa Rica [V]».
16. Sección 5, punto 5: «Hay gente buscando «¿cuánto me sale la cuota?» [I].» → «Ojo: salió en marzo de 2026, tiene 1 M+ descargas sin calificaciones visibles y un vendedor genérico. Puede ser instalación comprada; no la uso como señal [I].»
17. Sección 5, apps de presupuesto en Play: después de «MoneyWise #41 [V]» agregar «(dos tienen vendedores que no calzan con la app: una empresa de prótesis y un colectivo de danza; no las cuento como señal) [V vendedor · I lectura]».
18. Tabla Tabs y Spent: agregar la fila «iPhone | pide iOS 26 o posterior [V] | —». En «Desde» de Spent: «Play febrero de 2025 [V]» → «Play febrero de 2025; en iPhone, «© 2023» [V]». En «Precio» de Spent: «₡620 a ₡5 400 por compra en Play [V]» → «suscripción: US$1,39 al mes o US$11,99 al año en la App Store; ₡620–₡5 400 en Play [V]».
19. Idea 3: «Antes hay que revisar cómo está hoy en Homecoming: [NV].» → «En el código de Homecoming no hay ningún control deslizante: los montos se escriben [V código; no comprobado en iPhone].»
20. Idea 4: «Referencia local: ₡620–₡5 400 (Spent) y ₡3 100 (Tabs) [V].» → «Referencia local de pago único: ₡3 100 (Tabs) [V]. Spent no sirve: cobra por mes o por año [V].»
21. Idea 2: «Todas las que suben lo dicen [V].» → «Lo dicen 6 de 26 fichas, casi todas chicas; Rocket Money, Finanzguru, Emma y Monarch no [V].»

---

## Imágenes y reglas

- **Imágenes:** el informe no guardó ninguna y lo dice. No hay `van-top-*` en `imagenes/` [V]. Cumple.
- **Voseo y frases cortas:** cumple («Mirá Tabs vos mismo», «vos decidís»).
- **Citas:** cortas y con fuente; la más larga es una reseña de Tabs de 25 palabras. Cumple.
- **Marcas:** dos fallas. Un juicio con [V] (fila 19) y la columna «Qué se ve» sin marca (fila 40).
- **No comprobado en iPhone:** lo dice al principio y al final. Cumple.

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | `apps.apple.com/<país>/iphone/charts/6015`, 9 países, 02:10 UTC | Gráficas de Finanzas de Apple | Algoritmo no público; países chicos se mueven con poco | Sí | Sí, con curl [V] |
| 2 | La misma página para India, Corea, Japón, Indonesia y Nigeria | Apple | Igual | Sí | Sí [V] |
| 3 | Foto del autor de las 00:56 (`scratchpad/charts/as-*.html`) | Copia guardada de la fuente 1 | Puede tener errores de guardado; la leí con mi propio lector | Copia de primaria | Sí [V] |
| 4 | `google-play-scraper` 10.1.3 (npm, no oficial) | Librería que pide a `play.google.com` lo mismo que la página | No distingue listas (fila 4). Es la misma herramienta del autor: mi chequeo de Play no es independiente | Dato primario, herramienta de terceros | Sí [V con salvedad] |
| 5 | Fichas de Play con `gl=CR`: Tabs, Spent, Kash, BAC, BN Móvil, BCR, LAFISE, BN SINPE, EMMA, BCR Clave, BPDC, CCSS, Wink, Monis, Promerica, Registro Contable, Calculadora Ultra, Daily Loan, Money Tracker | Texto del desarrollador y datos de Google | Marketing; descargas en rangos | Sí | Sí, por la librería [V] |
| 6 | Fichas de Play en su país: Venmo, Cash App, Klarna (3 países), Kalshi, Polymarket, Nequi, tricount, Rocket Money, Finanzguru, Splitwise, Serasa | Google | La fecha cambia según el país | Sí | Sí [V] |
| 7 | Reseñas de Play de Tabs (2) y Spent | Usuarios | Pocas | Sí | Sí [V] |
| 8 | Fichas de la App Store: Tabs, Spent, Parker, Rocket Money, Finanzguru, tricount, Cashtra, tambo., Emma, Monarch, Pierre, Quanto, Ditch, Digitt, Money Pro, Registro Contable, Registro Contable Classic, HomeBudget, iXpenseIt, Mis Gastos, MoneyStats, Lingot, RIP Wallet AI, Copilot, YNAB, Updraft, Anyfin | Texto del desarrollador, reseñas que elige Apple, etiquetas | Marketing; las etiquetas las llena el desarrollador | Sí | Sí [V] |
| 9 | 75 páginas de app del top 26–100 de Costa Rica | Apple | Solo leí nombre y vendedor | Sí | Sí [V] |
| 10 | Búsqueda de la App Store («RIP Wallet») | Apple | El orden lo decide Apple; solo para hallar el número de app | Sí | Sí [V] |
| 11 | developer.apple.com, «Overview of Accessibility Nutrition Labels» | Apple | Ninguno relevante | Sí | Sí [V] |
| 12 | D3, D4, D-veredicto, D-interfaz §6 y el escéptico de Vanguardia 1 | Agentes de este proyecto | Pudieron equivocarse | No | Sí |
| 13 | `app/index.html` (solo lectura) | Código de Homecoming | Ninguno | Sí | Sí, con grep [V] |

## Hosts bloqueados

- `rss.applemarketingtools.com` y `itunes.apple.com` (RSS y búsqueda de Apple).
- `is1-ssl.mzstatic.com` (capturas de la App Store) y `play-lh.googleusercontent.com` (capturas de Play).
- `ripwallet.co`, `www.spentapp.co` (RIP Wallet) y `www.parkerai.app` (Parker).

## Lo que no sé

- Cómo se ven por dentro Tabs, Spent, Parker y las demás: sin capturas [NV]. No comprobado en iPhone.
- Si «Calculadora de préstamos Ultra», «Daily Loan» y «Money Tracker» compran instalaciones o son préstamos disfrazados [NV].
- Qué apps de Finanzas ganan más plata: no hay lista de ingresos que responda.
- EveryDollar, Mobills, Fintonic, Serasa y «Gestor de gastos» por dentro de la ficha: no las abrí.
- Si 9 países (o 14) representan «lo mundial».
- Cuánta gente tica tiene iOS 26.

## Cómo llegué aquí

- **Supuestos:** que la foto de las 00:56 que guardó el autor es la que usó; la leí con mi propio código y calzó. Que una hora después la App Store se mueve poco en lo gratis, y lo medí. Que la librería de Play lee bien la lista gratis; lo dudo más después de ver que la de ingresos sale igual.
- **Qué pesé más:** lo que cambia una decisión de Wilmer. El precio de PRO (fila 9 y 23) y la idea de que estas listas dicen algo de diseño (Lo que faltó 2) pesan más que un puesto corrido.
- **Dudas:** mi chequeo de Play usa la misma herramienta del autor, así que no es independiente. Lo de las apps raras del Play tico es lectura mía de señales, no prueba. Lo de Toss es memoria general.
- **Sesgos posibles:** como escéptico, busqué fallas; puedo haber pesado de más detalles chicos. También pesó el sesgo de lo que se puede abrir: las fichas responden y las capturas no, así que todo el análisis (el del autor y el mío) es de texto de marketing.
- **No comprobado en iPhone:** nada de esta revisión.
