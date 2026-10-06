# Vanguardia 3 · El top de Finanzas en las tiendas, hoy, por país

Fecha: 2026-10-06. Barrido 3 de «vanguardia de UI/UX». Para Wilmer.
*Corregido el 6 oct con el veredicto del escéptico (`escepticos/top-tiendas.md`): las listas y cifras calzan; lo que cambió: «pago único» no es lección de precio (las dos de pago más vistas venden suscripción adentro; Spent cobra por mes o año); Kash no es SINPE; «sin Excel» lo dicen 6 de 26; Tabs es la más parecida por país e idioma [I], Desdeuda por funciones; dos apps ticas de Play con señales de alerta ya no cuentan como señal; y lo que faltaba de fondo: estas listas miden descargas, no diseño (0 «Editors' Choice» en el top 25 de 14 países; Copilot e YNAB fuera del top 200 de EE. UU.).*

Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Hora de la foto: App Store, 2026-10-06 00:57 UTC; Google Play, 00:59 UTC. En Costa Rica era el **5 de octubre, ~18:57**. Los tops cambian todos los días: esto es una foto de una noche.
No instalé ninguna app. **No vi ni una captura**: las imágenes de las dos tiendas están bloqueadas. Lo de la interfaz sale del texto de las fichas y de las reseñas. **Nada de esto está comprobado en iPhone.**

---

## Lo esencial (1 minuto)

1. **Arriba mandan bancos y billeteras.** En los 15 primeros gratis de 9 países y 2 tiendas (270 puestos), 164 son bancos o billeteras (61 %) [V conteo]. Apps de presupuesto personal: **3** (Rocket Money, Finanzguru, Parker). Gastos compartidos: 3 puestos más (Splitwise, tricount dos veces). **Apps que ayuden a pagar deudas por tu cuenta: 0** [V]. Serasa (#8 Brasil) negocia deudas con los acreedores.
2. **En la lista de pago es al revés.** 60 de 135 puestos (44 %) son apps de anotar gastos o de presupuesto, se compran de entrada; pero las dos más vistas, Registro Contable y Money Pro, además venden suscripción adentro [V fichas]. Registro Contable / Money Manager (Realbyte) está entre las 4 primeras de pago en 8 de los 9 países [V]. Ojo: en Costa Rica la #1 de pago tiene 3 calificaciones; unas pocas compras mueven esa lista [I].
3. **Costa Rica, hoy:** bancos (BAC, BN, BCR, Popular, Davivienda, Promerica, LAFISE), **una app de clave aparte** (BCR Clave Virtual, #5–6), billeteras (Kash, Monis, Wink, BN SINPE Móvil, Google Wallet) y **cripto en el #1 de las dos tiendas** (Trust) [V]. Ninguna app de presupuesto entre las 15 primeras [V].
4. **Hallazgo nuevo: Tabs, una app tica para salir de deudas.** Habla de vos («cuánto debés», «Simulá»), cobra en colones (Pro: ₡3 100 en Play; «compra única, sin suscripción» según la App Store), guarda todo en el teléfono, no pide cuenta y trae una calculadora «¿y si…?» [V ficha de Play]. Está en el #61 de Finanzas en la App Store de Costa Rica y **en ningún otro de los 9 países** [V]. Salió en agosto de 2026 [V]. Es de RIP Wallet, los mismos de Spent; que sean de San José sale del buscador [R] y del voseo y los colones [I]. **Es la competencia más parecida por país e idioma** [I]. Por funciones se parece más Desdeuda (D4: bola de nieve y avalancha) [V D4].
5. **Lo que tienen en común las de presupuesto que suben:** prometen «sin hoja de cálculo» (6 de las fichas lo dicen), anotar en segundos (atajo, voz o foto), pocas cifras en la pantalla principal, y las peores reseñas son por cobros y por rediseños que quitan cosas [V]. **Ninguna de las 26 fichas declara accesibilidad** [V].
6. **Vanguardia que dura** (3+ años y sigue arriba): billetera por número de teléfono, gastos compartidos, presupuesto de pago único, buscar suscripciones olvidadas. **Moda de 2025–2026:** apuestas de predicción (Kalshi #1 en EE. UU.), IA que anota por vos (foto, PDF, voz) y estética oscura «premium» [V listas · I juicio].
8. **Estas listas miden descargas, no diseño.** En el top 25 de Finanzas de 14 países no hay ni una app con «Editors' Choice»; Copilot e YNAB no están en el top 200 de EE. UU. [V escéptico].
7. **Para Homecoming** [I]: la pelea no es contra los bancos; es contra el Excel y la cabeza de la gente. Varias apps chicas lo dicen de entrada (Tabs, Spent) [V]. Homecoming ya tiene lo que se está volviendo tendencia en apps chicas: sin cuenta, sin banco, datos en el teléfono.

---

## Cómo lo hice

- **App Store:** bajé con curl `https://apps.apple.com/<país>/iphone/charts/6015` para los 9 países. La ruta vieja (`/charts/iphone/finance-apps/6015`) redirige ahí [V]. Cada página trae las dos listas (gratis y de pago): 25 con nombre y 175 números de app más, o sea el top 200 [V]. La API RSS de Apple está bloqueada.
- **Google Play:** la página de la categoría responde, pero la lista del top no viene en el HTML (la pide aparte); `/collection/topselling_free` llegó vacía [V]. Usé `google-play-scraper` 10.1.3 (librería abierta de npm, no oficial), que le pide a `play.google.com` lo mismo que pide la página. Marco esos datos [V] con esa salvedad. Ojo: la librería no distingue listas; pedida por «más ingresos» devuelve la misma que «gratis» en 6 de 9 países [V escéptico]. La lista de Costa Rica sale tica (BAC, BCR, Kash, Monis): el país sí se respeta [I].
- **Apps de presupuesto en el top 200:** busqué en la App Store de cada país «presupuesto», «gastos», «deudas» y «finanzas personales» (y sus equivalentes en inglés, alemán y portugués) y crucé los resultados con el top 200 [V]. Es un **piso**: una app de presupuesto con otro nombre se me escapa.
- **Fichas:** leí 26 fichas de la App Store (más 2 sueltas: Lingot y la otra «RIP Wallet») y 21 de Google Play, sobre todo de Costa Rica [V].
- **Tipos:** los puse yo con el nombre, el subtítulo y la ficha [I]. «Préstamos» incluye compra a cuotas, tarjetas de crédito de tienda y adelantos de salario.
- **El color de fondo de las capturas** lo da Apple en los datos de la ficha. No es ver la pantalla; sirve para saber si las capturas son claras u oscuras [V dato · I lectura].

## Imágenes

No guardé ninguna. Las capturas de las tiendas viven en `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com`, bloqueados. Las páginas de gráficas no tienen otra imagen útil. Todo va descrito con palabras.

---

## 1. País por país

Tipos: banco · billetera (pagos, enviar plata, cuenta digital) · presupuesto · inversión · cripto · préstamos · gobierno · seguros · clave (token o confirmación) · puntaje (de crédito) · predicciones (apuestas sobre eventos) · otro.
Debajo de cada tabla, los 15 primeros **de pago** de la App Store (los de pago de Play no los bajé).

### Estados Unidos (`us`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Kalshi | predicciones | Kalshi | predicciones |
| 2 | Capital One Mobile | banco | Cash App | billetera |
| 3 | Cash App | billetera | PayPal | billetera |
| 4 | Venmo | billetera | Freecash (plata por jugar) | otro |
| 5 | Trump Accounts | inversión | Venmo | billetera |
| 6 | PayPal | billetera | OnePay | banco |
| 7 | Polymarket | predicciones | Chime | banco |
| 8 | Chase Mobile | banco | Capital One Mobile | banco |
| 9 | OnePay | banco | Google Wallet | billetera |
| 10 | Chime | banco | Chase Mobile | banco |
| 11 | Progressive | seguros | Polymarket | predicciones |
| 12 | Klarna | préstamos | ebtEDGE | gobierno |
| 13 | **Rocket Money** | **presupuesto** | Grant Cash Advance | préstamos |
| 14 | Fidelity Investments | inversión | Testerup (encuestas) | otro |
| 15 | Wells Fargo Mobile | banco | Propel EBT & SNAP | gobierno |

**De pago:** 1 Money Manager (presupuesto) · 2 US Debt Clock (otro) · 3 10bii (calculadora) · 4 FX Replay (inversión) · 5 SEE Finance 3 (presupuesto) · 6 MilitaryRetire (calculadora) · 7 CalcTape (calculadora) · 8 BA Financial Calculator (calculadora) · 9 Simple Register (presupuesto) · 10 My Currency Converter (conversor) · 11 HP 12c (calculadora) · 12 Road Trip MPG (otro) · 13 DataMan (otro) · 14 Finget (conversor) · 15 Accounts 3 Checkbook (presupuesto)

### Reino Unido (`gb`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Lloyds | banco | Lloyds | banco |
| 2 | Monzo | banco | Google Wallet | billetera |
| 3 | HMRC (impuestos) | gobierno | Monzo | banco |
| 4 | Revolut | banco | Revolut | banco |
| 5 | Trading 212 | inversión | PayPal | billetera |
| 6 | Klarna | préstamos | Freecash | otro |
| 7 | Hastings Direct | seguros | HMRC | gobierno |
| 8 | Creation Finance | préstamos | Hastings Direct | seguros |
| 9 | PayPal | billetera | Klarna | préstamos |
| 10 | Zable | préstamos | Trading 212 | inversión |
| 11 | Testerup | otro | Zable | préstamos |
| 12 | Barclays | banco | Barclays | banco |
| 13 | Starling | banco | Nationwide | banco |
| 14 | Circuit Go (lavandería) | otro | Santander | banco |
| 15 | Experian | puntaje | NatWest | banco |

**De pago:** 1 FX Replay (inversión) · 2 HP 12c (calculadora) · 3 ForcesClaims (negocio) · 4 Money Manager (presupuesto) · 5 Mortgage Mentor (calculadora de hipoteca con abonos extra) · 6 BA Financial Calculator (calculadora) · 7 10bII PRO (calculadora) · 8 mySubTracker (presupuesto) · 9 Crypto Analyzer (inversión) · 10 GoldLedger (inversión) · 11 Road Trip MPG (otro) · 12 Money Monitor Pro (presupuesto) · 13 Profit & Margin (calculadora) · 14 Milometry (otro) · 15 UK Tax Tool (calculadora)

### Alemania (`de`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | PayPal | billetera | Google Wallet | billetera |
| 2 | S-pushTAN | clave | PayPal | billetera |
| 3 | Revolut | banco | S-pushTAN | clave |
| 4 | Sparkasse | banco | Freecash | otro |
| 5 | Klarna | préstamos | Sparkasse | banco |
| 6 | Trade Republic | inversión | Klarna | préstamos |
| 7 | ElsterSecure (impuestos) | gobierno | VR Banking | banco |
| 8 | CHECK24 (comparador) | otro | CHECK24 | otro |
| 9 | **Finanzguru** | **presupuesto** | Trade Republic | inversión |
| 10 | VR SecureGo plus | clave | Revolut | banco |
| 11 | My WebID | gobierno | POSTIDENT | gobierno |
| 12 | VR Banking | banco | Scalable Capital | inversión |
| 13 | Trading 212 | inversión | Mobiles Bezahlen | billetera |
| 14 | **Splitwise** | **presupuesto** (compartido) | ElsterSecure | gobierno |
| 15 | Chase (ahorro) | banco | VR SecureGo plus | clave |

**De pago:** 1 DataMan (otro) · 2 Banking4 Home (presupuesto) · 3 Money Manager (presupuesto) · 4 MoneyStats (presupuesto) · 5 Bruno Pro (calculadora de salario) · 6 MarkMoney3 (calculadora) · 7 FX Replay (inversión) · 8 Das Kassenbuch (presupuesto) · 9 ETF Rechner (calculadora) · 10 Rechnung Direkt (negocio) · 11 EÜR (negocio) · 12 CalcTape (calculadora) · 13 HomeBudget (presupuesto) · 14 Weple Money (presupuesto) · 15 Währungsrechner (conversor)

### España (`es`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Revolut | banco | Trade Republic | inversión |
| 2 | Trade Republic | inversión | Revolut | banco |
| 3 | Santander | banco | Google Wallet | billetera |
| 4 | BBVA | banco | Bizum Pay | billetera |
| 5 | Bizum Pay | billetera | Santander | banco |
| 6 | **tricount** | **presupuesto** (compartido) | imagin | banco |
| 7 | Klarna | préstamos | CaixaBankNow | banco |
| 8 | CaixaBankNow | banco | Waylet (pagos) | billetera |
| 9 | imagin | banco | BBVA | banco |
| 10 | Sabadell | banco | **tricount** | **presupuesto** (compartido) |
| 11 | PayPal | billetera | PayPal | billetera |
| 12 | Waylet | billetera | Plazo | préstamos |
| 13 | MyInvestor | inversión | Klarna | préstamos |
| 14 | Cetelem | préstamos | Remitly | billetera |
| 15 | Bankinter | banco | Freecash | otro |

**De pago:** 1 Cashtra (presupuesto y deudas) · 2 MoneyStats (presupuesto) · 3 Registro Contable (presupuesto) · 4 FX Replay (inversión) · 5 Money Pro (presupuesto) · 6 Mis Gastos (presupuesto) · 7 Escáner de Recibos (otro) · 8 Split (gastos compartidos) · 9 EasySEPA (otro) · 10 iXpenseIt (presupuesto) · 11 Road Trip MPG (otro) · 12 Calculadora Financiera (calculadora) · 13 DataMan (otro) · 14 HomeBudget (presupuesto) · 15 IBEX Bolsa (inversión)

### Brasil (`br`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Mercado Pago | billetera | Nubank | banco |
| 2 | Nubank | banco | Mercado Pago | billetera |
| 3 | InfinitePay | billetera | PicPay | billetera |
| 4 | CAIXA | banco | InfinitePay | billetera |
| 5 | PicPay | billetera | Cartão Pernambucanas | préstamos |
| 6 | Inter | banco | CAIXA | banco |
| 7 | FGTS | gobierno | Inter | banco |
| 8 | Serasa (puntaje y negociar deudas) | puntaje | CAIXA Tem | billetera |
| 9 | Itaú | banco | Bolsa Família | gobierno |
| 10 | CAIXA Tem | billetera | Bradesco | banco |
| 11 | Revolut | banco | Itaú | banco |
| 12 | Santander | banco | CréditoLeve | préstamos |
| 13 | Bradesco | banco | Facio (adelanto de salario) | préstamos |
| 14 | BB | banco | FGTS | gobierno |
| 15 | C6 Bank | banco | Serasa | puntaje |

**De pago:** 1 Gestão do Orçamento Pessoal (presupuesto) · 2 Float (presupuesto) · 3 CalcTape (calculadora) · 4 HP 12c (calculadora) · 5 Anoteí (presupuesto) · 6 Happy Buckets (presupuesto) · 7 12Calc (calculadora) · 8 Money Manager (presupuesto) · 9 Money Pro (presupuesto) · 10 Finget (conversor) · 11 Fuel Monitor (otro) · 12 BIlls (presupuesto) · 13 Minhas despesas (presupuesto) · 14 Vicinno (calculadora) · 15 HP 12C Platinum (calculadora)

### México (`mx`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Mercado Pago | billetera | Mercado Pago | billetera |
| 2 | BBVA México | banco | DiDi Finanzas | préstamos |
| 3 | Plata | banco | Banco Plata | banco |
| 4 | Nu | banco | BBVA México | banco |
| 5 | DiDi Finanzas | préstamos | Kueski | préstamos |
| 6 | Banco del Bienestar | gobierno | Mi Clip | billetera |
| 7 | CFE Contigo | gobierno | Nu | banco |
| 8 | Revolut | banco | Banco Azteca | banco |
| 9 | Santander | banco | Uno | billetera |
| 10 | Spin by OXXO | billetera | Spin by OXXO | billetera |
| 11 | Banco Azteca | banco | Banco del Bienestar | gobierno |
| 12 | Banamex | banco | Coppel | préstamos |
| 13 | AforeMóvil | gobierno | CFE Contigo | gobierno |
| 14 | Klar | préstamos | BanCoppel | préstamos |
| 15 | SAT Móvil | gobierno | Credmex | préstamos |

**De pago:** 1 Registro Contable (presupuesto) · 2 Money Pro (presupuesto) · 3 DataMan (otro) · 4 Convertidor de Moneda (conversor) · 5 EasySEPA (otro) · 6 MoneyStats (presupuesto) · 7 Calc+ Interés Compuesto (calculadora) · 8 BA II Plus (calculadora) · 9 CalcTape (calculadora) · 10 Gem (presupuesto) · 11 金十数据 (inversión) · 12 Mis Gastos (presupuesto) · 13 HomeBudget (presupuesto) · 14 iXpenseIt (presupuesto) · 15 Registro Contable Classic (presupuesto)

### Colombia (`co`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Nu | banco | Nequi | billetera |
| 2 | Nequi | billetera | Nu | banco |
| 3 | Mi Bancolombia | banco | Addi (compra a cuotas) | préstamos |
| 4 | **Parker** (Finanzas personales) | **presupuesto** | Mi Bancolombia | banco |
| 5 | Addi | préstamos | Uno | billetera |
| 6 | ARQ (antes DolarApp) | billetera | DaviPlata | billetera |
| 7 | Davivienda | banco | Davivienda | banco |
| 8 | Sistecrédito | préstamos | Midatacrédito | puntaje |
| 9 | DaviPlata | billetera | Solventa | préstamos |
| 10 | Banco de Bogotá | banco | Google Wallet | billetera |
| 11 | PayPal | billetera | PlaKi | préstamos |
| 12 | BBVA | banco | LuckyPlata | préstamos |
| 13 | Nequi Negocios | billetera | Dinerbacano | préstamos |
| 14 | IQ Option | inversión | Banco de Bogotá | banco |
| 15 | Midatacrédito | puntaje | Rapid Crédito | préstamos |

**De pago:** 1 Registro Contable (presupuesto) · 2 Money Pro (presupuesto) · 3 My Budget Book (presupuesto) · 4 iXpenseIt (presupuesto) · 5 WifiMan (otro) · 6 HappyCont (presupuesto) · 7 Mis Gastos (presupuesto) · 8 HomeBudget (presupuesto) · 9 Registro Contable Classic (presupuesto) · 10 Calculadora Financiera (calculadora) · 11 Road Trip MPG (otro) · 12 Vicinno (calculadora) · 13 Convertidor de Moneda (conversor) · 14 CalcTape (calculadora) · 15 HP 12c (calculadora)

### Argentina (`ar`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Nueva BNA+ | banco | Mercado Pago | billetera |
| 2 | Mercado Pago | billetera | Naranja X | billetera |
| 3 | ARQ (antes DolarApp) | billetera | BNA+ | banco |
| 4 | Naranja X | billetera | Nueva App Macro | banco |
| 5 | Nueva App Macro | banco | GOcuotas | préstamos |
| 6 | Claro Pay | billetera | Personal Pay | billetera |
| 7 | Galicia | banco | ARQ | billetera |
| 8 | GOcuotas | préstamos | Claro Pay | billetera |
| 9 | BNA+ | banco | BilleTech | préstamos |
| 10 | Personal Pay | billetera | Ualá | billetera |
| 11 | Cuenta DNI | billetera | Galicia | banco |
| 12 | Ualá | billetera | Pitage | préstamos |
| 13 | Santander | banco | ToCredi | préstamos |
| 14 | BBVA | banco | Supervielle | banco |
| 15 | MODO | billetera | Prex | billetera |

**De pago:** 1 tambo. (presupuesto) · 2 Registro Contable (presupuesto) · 3 AndroMoney (presupuesto) · 4 Mis Gastos (presupuesto) · 5 Money Pro (presupuesto) · 6 iXpenseIt (presupuesto) · 7 HomeBudget (presupuesto) · 8 Registro Contable Classic (presupuesto) · 9 Vicinno (calculadora) · 10 CalcTape (calculadora) · 11 Road Trip MPG (otro) · 12 HP 12C Platinum (calculadora) · 13 Convertidor de Moneda (conversor) · 14 DataMan (otro) · 15 Calculadora Financiera (calculadora)

### Costa Rica (`cr`)

| # | App Store gratis | tipo | Google Play gratis | tipo |
|---|---|---|---|---|
| 1 | Trust (billetera cripto) | cripto | Trust | cripto |
| 2 | Banca Móvil BAC | banco | Google Wallet | billetera |
| 3 | Binance | cripto | Banca Móvil BAC | banco |
| 4 | BN Móvil | banco | BCR Móvil | banco |
| 5 | BCR Móvil | banco | BCR Clave Virtual | clave |
| 6 | Clave Virtual (BCR) | clave | Kash | billetera |
| 7 | PayPal | billetera | Binance | cripto |
| 8 | Banca Móvil BPDC (Popular) | banco | Monis | billetera |
| 9 | Davivienda Costa Rica | banco | BN SINPE Móvil | billetera |
| 10 | Kash | billetera | Banca Móvil BPDC | banco |
| 11 | Promerica Móvil | banco | PayPal | billetera |
| 12 | Treinta (cuentas de negocio) | otro | Calculadora de préstamos Ultra | otro |
| 13 | Wink (Coopenae) | billetera | Davivienda | banco |
| 14 | BN SINPE Móvil | billetera | TOHKN | inversión |
| 15 | MultiMoney | préstamos | LAFISE Digital | banco |

**De pago:** 1 CalcTape (calculadora) · 2 WifiMan (otro) · 3 Registro Contable (presupuesto) · 4 Mis Gastos (presupuesto) · 5 HomeBudget (presupuesto) · 6 Money Pro (presupuesto) · 7 Registro Contable Classic (presupuesto) · 8 Road Trip MPG (otro) · 9 Calculadora Financiera (calculadora) · 10 iXpenseIt (presupuesto) · 11 TDC Tipo de Cambio CR (conversor) · 12 Vicinno (calculadora) · 13 Convertidor de Moneda (conversor) · 14 HP 12c (calculadora) · 15 MoneyStats (presupuesto)

---

## 2. Cuántas son de presupuesto o deudas, contra bancos y billeteras

Top 15 de cada lista [V conteo; tipos I]:

| País | App Store gratis: banco + billetera / presupuesto / préstamos | Play gratis: banco + billetera / presupuesto / préstamos | App Store de pago: presupuesto | Presupuesto o deudas en el top 200 gratis de App Store (piso) · la mejor |
|---|---|---|---|---|
| EE. UU. | 8 / 1 / 1 | 8 / 0 / 1 | 4 | 5 · Rocket Money #13 |
| Reino Unido | 6 / 0 / 3 | 9 / 0 / 2 | 3 | 6 · Emma #32 |
| Alemania | 5 / 2 / 1 | 6 / 0 / 1 | 6 | 6 · Finanzguru #9 |
| España | 10 / 1 / 2 | 10 / 1 / 2 | 8 | 13 · tricount #6 |
| Brasil | 13 / 0 / 0 | 9 / 0 / 3 | 8 | 8 · Pierre #25 (sin contar Serasa) |
| México | 9 / 0 / 2 | 8 / 0 / 5 | 8 | 8 · Zenfi #75 |
| Colombia | 10 / 1 / 2 | 8 / 0 / 6 | 8 | 13 · Parker #4 |
| Argentina | 14 / 0 / 1 | 11 / 0 / 4 | 8 | 14 · tricount #23 |
| Costa Rica | 10 / 0 / 1 | 10 / 0 / 0 | 7 | 14 · Parker #22 |
| **Total** | **85 / 5 / 13** de 135 | **79 / 1 / 24** de 135 | **60 de 135** | — |

Lo que dice la tabla:
- **Gratis:** 6 de 270 puestos son de presupuesto, y la mitad son para dividir cuentas entre amigos. **De deudas, ninguna** [V].
- **De pago:** casi la mitad son de anotar gastos [V]. La gente sí paga por eso, una vez [I]. Pero las cuentas de calificaciones son chicas (Cashtra, #1 de pago en España, tiene **0**), así que pocas ventas las mueven [V cifras · I lectura].
- **Deudas cerca del top:** solo apps que **venden algo** (Serasa negocia deudas, Brasil #8; Digitt refinancia tarjetas, México #138; Anyfin, Alemania #66) o apps chicas (Ditch, EE. UU. #159; Updraft, Reino Unido #162; **Tabs, Costa Rica #61**) [V].
- **Préstamos en Play latino:** del 16 al 50, con «préstamo», «crédito» o «loan» en el nombre hay 20 en México, 11 en Argentina y 10 en Colombia [V nombres]; con nombres que lo sugieren sin decirlo, más [I]. En Costa Rica, casi ninguna (EMMA, crédito de tienda de Unicomer) [V]. D4 ya advirtió de esto.

---

## 3. Las de presupuesto que están arriba, una por una

Todo «qué se ve» sale de la ficha o de reseñas. **No vi la pantalla de ninguna.** Calificaciones: las de la tienda de ese país.

**Rocket Money** · EE. UU. #13 gratis (Play #26) · 396 595 calif., 4,5 · en Play desde julio de 2016 [V].
- Interfaz: un tablero con lo que entra y lo que viene («the dashboard & quick looks at what's coming & going», reseña [V]); buscar y cancelar suscripciones olvidadas; asistente con IA, «Rowan» [V].
- Por qué arriba: «over 10 million members» [V ficha]. Conecta el banco.
- ¿Le sirve a Homecoming? La idea de «cobros que vuelven» sí (ya está en PRO-IDEAS). Conectar banco, no: en Costa Rica no hay cómo [I]. Queja típica: «most of the stuff you highlight on your commercials isn't free» [V].

**Finanzguru** · Alemania #9 (Play #24) · 127 643 calif., 4,7 · en Play desde febrero de 2018 [V].
- Interfaz: todas las cuentas juntas, estadística de gastos, alarma de contratos y «Kündigungsfunktion per Fingertipp» (cancelar con un toque) [V].
- Por qué arriba: salió en el programa de TV «Die Höhle der Löwen» [V ficha].
- ¿Le sirve? El «cancelar con un toque» no aplica en Costa Rica [I]. Rastrea al usuario según su etiqueta de privacidad [V].

**Parker** · Colombia #4, Costa Rica #22, España #141 · 1 906 calif., 4,7 · versión 1.0 el 21 de noviembre de 2025 [V].
- Interfaz: «En la pantalla principal, puedes ver tu saldo, tus ingresos y un desglose por categorías»; «tres números fáciles de leer (hoy, semana y mes)»; categorías con emoji; atajo en la pantalla de inicio para anotar sin abrir la app [V].
- Por qué arriba: una reseña cuenta «Encontre esta app en tiktok» [V]. Es de una persona sola (Isaac Almanza) [V]. «No se recopilan datos» [V].
- ¿Le sirve? **Sí, como idea**: pocas cifras y anotar rápido. El atajo no se puede: una PWA en iPhone no tiene widgets [I, no comprobado en iPhone]. Quejas: «No dan ni una versión gratuita» y «entré a la app y todo estaba vacío» [V]. Lo segundo es justo lo que el respaldo de Homecoming evita.

**tricount** · España #6 (Play #10), Argentina #23 · 43 259 calif., 4,8 · «© tricount, 2012-2026»; en Play desde julio de 2011 [V].
- Interfaz: «balances claros de quién debe a quién», calculadora para ver cuánto paga cada uno [V].
- Por qué arriba: «más de 21 millones de personas» [V ficha].
- Lección para Homecoming: en julio de 2024 un rediseño quitó funciones y llovieron estrellas bajas. Una dice: «el balance sin las barras es bastante menos intuitivo» [V]. Lo mismo que D3 vio en Monzo y YNAB: **cambiar las cosas de lugar se castiga**.

**Splitwise** · Alemania #14 · en Play desde septiembre de 2011 [V]. Gratis, con Pro para recibos y categorías [V]. Duradero, pero no es el problema de nuestro público [I].

**Registro Contable / Money Manager (Realbyte)** · #1 de pago en EE. UU., México y Colombia; #2 Argentina; #3 Alemania, España y Costa Rica; #4 Reino Unido; #8 Brasil. La gratis está en Play desde marzo de 2013, con 10 M+ descargas [V].
- Interfaz: calendario, estadísticas por semana, mes y año, presupuesto semanal, mensual o anual, cambiar el día en que empieza el mes, varias monedas [V ficha]. Capturas claras (gris #f4f4f4) [V dato].
- Por qué arriba: la versión de pago quita anuncios y además vende la sincronización por suscripción (US$2,49 al mes o US$19,99 al año) [V]; el subtítulo presume «20M+» descargas [V].
- ¿Le sirve? El precio sirve a medias: la app se compra una vez, pero sincronizar se cobra por mes o por año [V]. La interfaz es de contador; para nuestro público es demasiado [I].

**Money Pro** · entre las 9 primeras de pago en 6 países [V].
- Interfaz: «calendario de gran tamaño» con las fechas de vencimiento; «Vista del día actual» con las facturas pendientes, y aprobar una transacción rápido [V].
- Una reseña tica: «falta soporte de Bancos para otras áreas, en este caso Costa Rica» [V]. ¿Le sirve? La vista «hoy con lo que vence» se parece a Hoy de Homecoming. Va por buen camino [I].

**Cashtra** · #1 de pago en España con 0 calificaciones · versión 1.0 en junio de 2026 [V].
- Interfaz: «Límite Seguro para Gastar», un presupuesto diario que se ajusta; «Las facturas urgentes se mantienen en la parte superior hasta que las marques como pagadas» [V]. Capturas casi todas oscuras [V dato].
- ¿Le sirve? Lo de «lo urgente arriba hasta que lo marcás» es concreto y claro [I]. Es nueva y sin reseñas: moda o no, no se sabe.

**tambo.** · #1 de pago en Argentina (4 calif.) [V]. «Anotá tus gastos, entendé en qué se va tu plata»; «Sin registrarte ni conectar tu banco»; pago único [V]. Misma filosofía que Homecoming, en voseo argentino [I].

**Emma** · Reino Unido #32 · 26 790 calif. · «© 2017» [V]. Se presenta como «award-winning», sin decir qué premio [V]. Reseñas: «Too expensive», porque pasaron el presupuesto al plan de pago; «UI is not overly intuitive» [V]. Capturas oscuras [V dato].

**Monarch** · EE. UU. #70 · 112 751 calif., 4,9 [V]. Tablero que el usuario arma [V]. Una reseña de junio de 2026 se titula **«If you're paying off debt, NOT FOR YOU!!»** [V]. Hasta la mejor calificada deja la deuda de lado.

**Pierre** · Brasil #25 · 8 262 calif. · de CloudWalk (InfinitePay) [V]. «Agentes de IA» que leen tus cuentas [V]. Una reseña: «não tem como fazer planejamento» [V]. Moda de 2026 [I].

**Quanto** · Costa Rica #32, Colombia #36, Argentina #54, España #67 [V]. Anota con IA: foto del recibo, PDF del estado de cuenta, voz; «no se conecta a tu banco» [V]. En Costa Rica tiene **4 calificaciones**: el puesto 32 no es masivo [V cifra · I lectura].

**Ditch** (deudas) · EE. UU. #159 · 3 226 calif. [V]. Manda el redondeo de cada compra a tus préstamos; IA [V]. Una reseña: «turned paying off my debt into something that actually feels fun, almost like a game»; otra se queja de que obliga a suscribirse desde el inicio [V].

### Lo que tienen en común [V salvo donde digo]

1. **El enemigo es el Excel.** Parker: «sin necesidad de hojas de cálculo». Tabs: «Olvídate de la hoja de cálculo interminable». Spent: «Olvidate de las apps que parecen una hoja de cálculo interminable». EveryDollar: «Replace your money journal, spreadsheets». Mobills: «Livre-se da planilha de gastos e do caderninho». Ditch: «no spreadsheets». Es exactamente donde vive el público de Wilmer («en la mente, en un Excel y ya») [I].
2. **Anotar en segundos.** Atajo en la pantalla de inicio (Parker, Spent), voz (Quanto, MonAi), foto (Quanto), «solo es necesario rellenar el importe» (Monefy).
3. **Pocas cifras en la pantalla principal**: Parker con tres; Lingot, «en una sola pantalla clara». Monarch va al revés: un tablero que el usuario arma.
4. **El cobro es la queja n.º 1.** Emma, Mobills («tudo te induz a ter uma conta paga»), Ditch y Parker. Las de la lista de pago se compran **una sola vez** (Realbyte, HomeBudget, tambo., Cashtra «sin suscripciones»), y Tabs cobra su Pro igual.
5. **El rediseño que quita cosas se castiga**: tricount (2024), Emma («Bad after update»), Spent (sobres que se desordenaron, julio de 2026).
6. **Accesibilidad declarada: 0 de 26** fichas («El desarrollador aún no ha indicado…»). Apple dice que la etiqueta es voluntaria (D2), así que no prueba que no la tengan [I].
7. **Privacidad partida en dos:** 11 de 26 dicen «Datos usados para rastrearte» (EveryDollar, Emma, Finanzguru, tricount, Fintonic, Quanto, Pierre, Mobills, Serasa, Ditch, «Gestor de gastos»). **5 dicen «No se recopilan datos»**, todas chicas: Parker, Cashtra, Spent, Tabs, tambo. [V conteo].
8. **La deuda casi nunca es el centro.** Las de deuda que suben venden un préstamo (Digitt: «Si solo estás pagando el mínimo, tu deuda puede durar años» y te refinancia). Las que solo ayudan a pagar son chicas (Ditch, Tabs).

---

## 4. Vanguardia que dura y moda de este año

### Vanguardia que dura (3+ años y sigue arriba hoy)

| Patrón | Qué se ve (según fichas y D2/D4) | Quién y desde cuándo | ¿Le sirve a Homecoming? |
|---|---|---|---|
| **Billetera por número de teléfono** | Saldo arriba, botón de enviar, comprobante, ✓ de listo | Venmo (Play, 2010; 15 M calif. en iOS EE. UU.), Cash App (2013), Mercado Pago (2014; #1 Brasil y México), Nequi (2016), SINPE Móvil, dentro de cada banco y en BN SINPE Móvil (2017) [V]. Kash (2019) pasa plata entre tarjetas con «Kashtag»; no es SINPE [V ficha] | Como **lenguaje** sí: comprobante y ✓ ya son conocidos (D2). Como función, no: Homecoming no mueve plata [I] |
| **Gastos compartidos** | Quién le debe a quién, en un balance | tricount (2011–2012; 21 M), Splitwise (2011) [V] | A medias: la pareja ya comparte el plan con el respaldo (6j) [I] |
| **Presupuesto que se compra de entrada** | Calendario, estadísticas, categorías | Realbyte (2013; 10 M+), Money Pro e iXpenseIt venden además suscripción; HomeBudget no [V] | El precio sirve a medias como referencia para PRO (la app se compra una vez, sincronizar se cobra por mes o año); la interfaz es de contador [I] |
| **Cobros que vuelven** | Lista de suscripciones, aviso antes, cancelar | Rocket Money (2016), Finanzguru (2018) [V] | Sí, como idea; Homecoming ya tiene «gastos del año» y lo de suscripciones está en PRO-IDEAS [I] |
| **Compra a cuotas** | Pagar en partes desde la app | Klarna (2018; top 15 en 4 países), Addi, GOcuotas, Plazo [V] | **No copiar**: empuja a endeudarse [I] |
| **Puntaje de crédito** | Un número de 0 a 1000 con consejos | Serasa (806 528 calif.), Experian, Midatacrédito, Zenfi [V] | Ahora no. En el top tico no hay app de puntaje [V listas] |

### Moda de 2025–2026

| Patrón | Qué es | Quién | ¿Le sirve? |
|---|---|---|---|
| **Apuestas de predicción** | Comprar «sí» o «no» sobre un partido o una elección | Kalshi #1 en las dos tiendas de EE. UU. (Play desde 2022); Polymarket (Play desde 2024); KLS (de Voris B.V., otra empresa) #92 en Costa Rica [V] | No. Es apuesta con cara de finanzas [I] |
| **IA que anota por vos** | Foto del recibo, PDF del banco, voz; «agentes» que responden | Quanto, MonAi, Pierre, Rocket Money «Rowan», Ditch [V] | A medias. Homecoming usa su servidor solo para el respaldo cerrado; mandar datos a una IA rompería esa promesa [I]; «pegar el mensaje del banco» ya está en PRO-IDEAS |
| **Estética oscura «premium»** | Fondo casi negro, acentos de color | Lingot lo dice: «Una estética oscura y premium» [V]. No sé si es moda. El color de fondo de las capturas mezcla marco y pantalla (Finanzguru sale con su morado de marca), y Emma y Finanzguru son de 2017–2018 [V dato · I lectura] | No hace falta: Homecoming ya tiene claro y oscuro |
| **Ganar plata jugando o con encuestas** | «Gana dinero jugando» | Freecash en el top 15 de Play en 4 países; Testerup [V] | No. Es ruido en la categoría [I] |
| **Tarjetas para compartir el progreso** | Una imagen del avance para redes, «con o sin cifras» | Lingot [V]; RIP Wallet (otra empresa) «Designed for the 'gram» [V] | Tal vez. Ya se habló de celebrar (D3) [I] |

**Nuevo y con pinta de durar** [I]: «sin cuenta, sin banco, tus datos en tu teléfono». Lo dicen 5 apps chicas de 2025–2026 (arriba), y Apple premia lo mismo (Vanguardia 1: grug, «no login. no cloud»). **Homecoming ya está ahí.**

---

## 5. Costa Rica

### Lo que la gente tica tiene instalado de verdad

Los tops miden **descargas recientes**, no lo que la gente ya tiene. BN Móvil no está ni en el top 50 de Play, y tiene «1 M+» descargas (el número interno de la página dice ~4,2 millones) [V]: ya casi todos los que lo usan lo tienen [I]. Para lo instalado sirven mejor las descargas de Play. En Costa Rica Android pesa ~69 % y iPhone ~31 % (StatCounter, por resumen [R], citado en A4).

| App | Qué es | Descargas en Play (rango oficial) | Número de la página (aprox.) | En Play desde | Puesto hoy: Play / App Store |
|---|---|---|---|---|---|
| Banca Móvil BAC | banco (6 países) | 10 M+ | 12,2 M | 2012 | 3 / 2 |
| BN Móvil | banco | 1 M+ | 4,2 M | 2016 | fuera del 50 / 4 |
| Kash | enviar plata entre tarjetas de débito | 1 M+ | 4,3 M | 2019 | 6 / 10 |
| BCR Móvil | banco | 1 M+ | 3,1 M | 2015 | 4 / 5 |
| LAFISE Digital | banco (regional) | 1 M+ | 2,1 M | 2025 | 15 / — |
| BN SINPE Móvil | SINPE Móvil del BN | 1 M+ | 1,9 M | 2017 | 9 / 14 |
| EMMA (Unicomer) | crédito de tienda | 1 M+ | 1,8 M | 2020 | 20 / — |
| BCR Clave Virtual | clave para confirmar | 1 M+ | 1,3 M | 2019 | 5 / 6 |
| Banca Móvil BPDC | banco Popular | 1 M+ | 1,2 M | 2016 | 10 / 8 |
| CCSSmóvil | CCSS | 500 mil+ | 676 mil | 2020 | 19 / — |
| Wink (Coopenae) | billetera | 500 mil+ | 501 mil | 2017 | 16 / 13 |
| Monis (Teledolar) | billetera con tarjeta VISA | 100 mil+ | 350 mil | 2017 | 8 / 46 |
| Promerica Móvil (nueva) | banco | 100 mil+ | 133 mil | 2024 | — / 11 |

[V] fichas de Play con `gl=CR`. El «número de la página» es un dato interno de Play: cuenta instalaciones, no personas, y suma reinstalaciones y teléfonos viejos [I]. BAC, LAFISE y EMMA sirven a varios países [V].

**SINPE Móvil** no es una app: va dentro de cada banco (D2). Alrededor de 747 millones de movimientos en 2025 y más de 2 millones al día (A4, con su fuente). El «80 % de la población» quedó en duda en la verificación del 28 de setiembre: no usarlo en pantalla.

### Lo que muestran los tops ticos

1. **Banco + SINPE + clave + billetera**: así es el teléfono financiero tico [I con las listas [V]].
2. **Apps de clave aparte**: BCR Clave Virtual (#5–6), y en el top 100 de la App Store, 7 más: DAVIbank Token, Promerica Token (lo publica Promerica de Honduras), Llave Digital (Caja de ANDE; que sea de clave lo deduzco del nombre [I]), Mucap Token, BCT Code+, Davivienda Token Virtual y Código MiCredix [V]. D2 vio que la gente las odia [V]. Homecoming no pide claves: **ventaja real** [I].
3. **Cripto arriba**: Trust #1 en las dos tiendas, Binance #3 y #7; en el top 100 hay 7 más (OKX, Lulubit, RedotPay, SafePal, Coinbase, Cake Wallet, HashKey) [V]. En los otros 8 países, cripto no entra al top 15 [V]. **No sé por qué** [NV].
4. **Tocar para pagar**: Google Wallet #2 en Play [V]. Según A4, Apple Pay llegó con BAC, BCR y Promerica el 2 de noviembre de 2021, y Google Wallet el 28 de febrero de 2023; BN y Popular entraron después (2023–2025).
5. **Calcular el préstamo**: «Calculadora de préstamos Ultra» está en el #12 de Play [V]. Ojo: salió en marzo de 2026, tiene 1 M+ descargas sin calificaciones visibles y un vendedor genérico. Puede ser instalación comprada; no la uso como señal [I].
6. **Pagar el bus con SINPE**: «SINPE-TP: Pasajero», del BCCR, #39 en la App Store [V]. No sé desde cuándo [NV].

### Apps de presupuesto y deudas en Costa Rica

En la App Store tica (top 200 gratis): Parker #22, Quanto #32, Gestor de gastos #35, Wallet (BudgetBakers) #51, **Spent #54**, Monefy #57, **Tabs #61**, Registro Contable #75, Lingot #79 (de España, por el idioma [I]), Control de gastos #99 [V]. En Play (top 50): Daily Loan (en realidad, un registro de gastos) #30, Money Manager #34, Money Tracker #37, MoneyWise #41 [V] (dos tienen vendedores que no calzan con la app: una empresa de prótesis y un colectivo de danza; no las cuento como señal) [V vendedor · I lectura]. **Ninguna llega al top 15.** Los puestos ticos se mueven con poco: Tabs, en el #61, tiene 26 calificaciones; Quanto, en el #32, tiene 4 [V].

### Tabs y Spent: competencia local

| | **Tabs: Deudas & patrimonio** | **Spent: controla tus gastos** |
|---|---|---|
| Qué hace (ficha) | «agrega tus deudas, y Tabs te dice cuánto falta para terminar de pagarlas»; tasa y plazo; fecha de fin «según tu ritmo actual»; calculadora «¿y si...?» para abonar extra; patrimonio con gráfica mes a mes; «Desbloqueá niveles y metas»; recordatorios que no anotan solos («siempre sos vos quien confirma»); varias monedas con tipo de cambio [V Play] | Sobres que se reinician; cómo pagaste cada gasto; metas de ahorro; avisos [V]. PRO-IDEAS (28 sep.) ya la reseñó |
| Puesto | Costa Rica #61; en ningún otro de los 9 países [V] | Costa Rica #54; en ningún otro [V] |
| Gente | iOS 26 calif., 4,9; Play 1 000+ (≈1 186) [V] | iOS 66 calif., 4,5; Play 5 000+ (≈7 203) [V] |
| Desde | Play 1 de agosto de 2026; iOS 1.0 el 25 de agosto [V] | Play febrero de 2025; en iPhone, «© 2023» [V] |
| iPhone | pide iOS 26 o posterior [V] | — |
| Precio | Gratis; Pro ₡3 100 en Play; «compra única (sin suscripción)» según la App Store: US$6,99, o US$8,99 con Compartir en familia [V] | suscripción: US$1,39 al mes o US$11,99 al año en la App Store; ₡620–₡5 400 en Play [V] |
| Datos | «se guarda localmente en tu dispositivo. No necesitás crear una cuenta ni conectar tu banco» [V] | «No se recopilan datos» [V] |
| Tono | Voseo en Play; tuteo en la App Store [V] | Tuteo y voseo mezclados; una reseña dice «está muy chiva» [V] |
| Capturas | Casi todas oscuras, con un amarillo (#F5DC47) [V dato] | Verde claro (#79EE9E) [V dato] |

Quién es: el vendedor en la App Store es **Joseph Murillo**; en Play, **RIP Wallet**, que solo tiene estas dos apps [V]. El buscador dice que es de San José y que tiene 67,1 mil seguidores en TikTok como @ripwallet.cr [R]. No pude abrir su sitio (bloqueado). Ojo: «RIP Wallet - AI Track Spending» de la App Store es **de otro vendedor** (Nasir Ahmed Khan) [V]; no confundirlas.

**Tabs al lado de Homecoming** [I, desde la ficha; no vi la app]:
- **Igual:** deudas con fecha de fin, «¿y si…?», datos en el teléfono, sin cuenta, voseo, colones.
- **Tabs tiene y Homecoming no:** patrimonio e inversiones, varias monedas con tipo de cambio (la idea de colones y dólares que está pendiente), presencia en las tiendas y en TikTok.
- **Homecoming tiene y Tabs no dice:** horas de vida, bola de nieve o avalancha, ahorro de emergencia, Tu plata, arte propio y stickers, claro y oscuro. Que Tabs no lo tenga adentro: [NV].
- **Público distinto:** Tabs habla de «patrimonio neto» y «ROI». Apunta a quien ya sabe algo de finanzas. Homecoming apunta a quien no sabe [I].
- **Una reseña de Tabs** (setiembre de 2026): «En Simular Abono Extra... Debería existir la posibilidad de ingresar el número exacto de forma manual. Estar corriendo la pestaña no es preciso» [V]. Un control que se arrastra no alcanza para montos exactos.

### Qué patrón visual ya conoce la gente tica

D2 ya lo detalló; aquí va en corto, más lo nuevo de este barrido:
- Del banco: comprobante tipo tiquete y «Reenviar» por WhatsApp; ✓ verde de «con éxito»; montos con ₡; saludo con el nombre; barra abajo con un botón grande al centro; el saldo a la derecha de cada fila (D2, [V]).
- Nuevo [I]: **confirmar con otra app** (clave o token) es parte del día a día, y la gente lo aguanta de mala gana. **La tarjeta en pantalla y tocar para pagar** (Google Wallet, Monis con VISA). **El saldo grande con lista de monedas** de las billeteras cripto (Trust, Binance). Esto último es de memoria general [NV]: no vi sus pantallas.

---

## 6. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Mirá Tabs vos mismo** en tu iPhone (es gratis). Yo no puedo instalar apps. Preguntas: ¿cómo muestra la fecha de fin?, ¿se entiende sin saber finanzas?, ¿qué pasa al tocar una deuda?, ¿qué trae el «¿y si…?»?
2. **Decir «sin Excel» desde el primer momento**: en la bienvenida, en la página que se comparta y en una ficha si un día hay tienda. Lo dicen 6 de 26 fichas, casi todas chicas; Rocket Money, Finanzguru, Emma y Monarch no [V]. Textos nuevos: ES y EN, con tu visto bueno.
3. **«¿Y si…?» con número escrito**, no solo arrastrando. En el código de Homecoming no hay ningún control deslizante: los montos se escriben [V código; no comprobado en iPhone].
4. **Precio de PRO**: pago único en colones. Referencia local de pago único: ₡3 100 (Tabs) [V]. Spent no sirve: cobra por mes o por año [V].
5. **Declarar la accesibilidad en palabras**: 0 de 26 lo hacen [V]. Es una diferencia fácil (D3 y D4 ya lo dijeron).
6. **No mover las cosas de lugar sin aviso**: lo de tricount en 2024 [V].

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | `apps.apple.com/<país>/iphone/charts/6015` (9 países) | Gráficas de Finanzas de Apple, gratis y de pago, top 200 | El algoritmo de Apple no es público; en países chicos pocas descargas mueven la lista | Sí | Sí, con curl [V] |
| 2 | Google Play, top gratis de Finanzas (9 países), con `google-play-scraper` 10.1.3 | Datos de `play.google.com` leídos con una librería abierta, no oficial | Puede leer mal una lista si Google cambia la página. La lista tica coincide con la App Store en 7 apps [I] | Dato primario, herramienta de terceros | Sí [V con salvedad] |
| 3 | `play.google.com/store/apps/category/FINANCE` y `/collection/topselling_free` | Páginas de Play | La primera trae recomendaciones de varios países, no el top | Sí | Sí; no traían la lista |
| 4 | Búsqueda de la App Store (`/iphone/search`) | Resultados de Apple | El orden lo decide Apple; solo la usé para hallar números de app | Sí | Sí [V] |
| 5 | 28 fichas de la App Store | Texto del desarrollador, reseñas que elige Apple, etiquetas de privacidad y accesibilidad | Marketing; las etiquetas las llena el desarrollador | Sí | Sí [V] |
| 6 | 21 fichas de Google Play (sobre todo de Costa Rica) | Descargas, fecha, precio, descripción | Descargas en rangos; el número interno es aproximado | Sí | Sí [V] |
| 7 | Reseñas de Play de Spent y Tabs | Usuarios | Pocas (12 y 2) | Sí | Sí [V] |
| 8 | Página de desarrollador: App Store (Joseph Murillo) y Play (RIP Wallet) | Apple y Google | Ninguno | Sí | Sí [V] |
| 9 | Buscador: «RIP Wallet Spent app Costa Rica Joseph Murillo» | Resumen automático; enlaces a Instagram, Facebook y TikTok @ripwallet.cr | El resumen puede inventar o mezclar | No | Solo resumen [R] |
| 10 | Informes previos D2, D3, D4, A4, Vanguardia 1, PRO-IDEAS | Agentes anteriores de este proyecto | Pudieron equivocarse; respeté sus marcas | No | Sí |
| 11 | StatCounter (Android/iPhone en Costa Rica), vía A4 | Tráfico web | Mide páginas vistas, no personas | No | No [R] |

## Hosts bloqueados

- `rss.marketingtools.apple.com`, `rss.applemarketingtools.com`, `itunes.apple.com`: RSS y búsqueda de Apple (CONNECT 403).
- `is1-ssl.mzstatic.com`: capturas e íconos de la App Store.
- `play-lh.googleusercontent.com`: capturas de Play.
- `amp-api-edge.apps.apple.com`: la API interna de la App Store (no la iba a usar; la probé solo para listarla).
- `ripwallet.co` (curl y WebFetch: EGRESS_BLOCKED) y `www.spentapp.co`: sitios de RIP Wallet.
- `www.google.com`.

## Lo que no sé

- **Cómo se ven por dentro** todas estas apps: no vi ni una captura. Todo «qué se ve» es texto de la ficha. No comprobado en iPhone.
- **Por qué hay cripto arriba en Costa Rica** y en ningún otro de los 9 países.
- **Cuántas descargas mueven un puesto en Costa Rica.** Apple y Google no lo publican. Que el #32 tenga 4 calificaciones sugiere que son pocas [I].
- **Si esta noche es típica.** Es una sola foto; los tops cambian a diario.
- **Si RIP Wallet es tica de verdad**: lo dice el buscador [R] y lo sugieren el voseo, los colones, «chiva» y que solo aparezca en el top tico [I]. No abrí su sitio ni sus redes.
- **Cuánta gente usa cada app en Costa Rica.** Play da instalaciones, no personas, y BAC, LAFISE, EMMA, Davivienda y Treinta son regionales.
- **Apps de presupuesto en otras categorías** (Productividad, Estilo de vida): no las conté. Y el cruce con la búsqueda es un piso.
- **Qué hace Tabs por dentro** más allá de su ficha (bola de nieve, ahorro, explicaciones).

## Cómo llegué aquí

- **Supuestos:** que el top de Finanzas en las tiendas refleja lo que «está arriba» hoy. Mide descargas recientes, no uso ni calidad. Que la librería de Play lee bien las listas: lo crucé con la App Store y con lo que ya sabíamos de Costa Rica.
- **Qué pesé más:** los datos de las propias tiendas sobre cualquier blog. Contar sobre opinar. Costa Rica sobre los demás países. Y lo que se parece a Homecoming (presupuesto y deudas) sobre bancos y billeteras.
- **Dudas:** los tipos los puse yo y algunas apps caben en dos (Revolut es banco y billetera; Klarna, cuotas y pagos). Los tops de pago se mueven con muy pocas compras. La interfaz la deduzco de textos de marketing.
- **Sesgos posibles:** buscar parecidos con Homecoming me hizo fijarme más en Tabs y en lo de «sin Excel». Puedo estar sobrevalorando una app con 26 calificaciones. También pesa el sesgo de supervivencia: veo lo que está arriba, no lo que funcionó y no se descarga. Y el de Apple: la App Store es la mitad de la foto, y en Costa Rica la menor.
- **No comprobado en iPhone:** nada de este informe.
