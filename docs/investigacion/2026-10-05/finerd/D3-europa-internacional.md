# D3 · Interfaz de apps de finanzas de Europa e internacionales

Fecha: 2026-10-05. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Apps: Revolut, Monzo, N26, Emma, Fintonic, YNAB, Copilot, Monarch, finerd.

## Lo esencial (para leer en 1 minuto)

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/D3-europa-intl.md`): notas de Play por país, la etiqueta de accesibilidad es voluntaria, YNAB se contradice, el patrón «número grande» solo en la web de finerd, HourSpend y Monarch «Debt Pay Down», reseñas viejas fechadas.*

*Ampliado el 6 oct con capturas reales de las tiendas (Wilmer abrió los hosts): ver la sección «Con capturas». Corregido el 6 oct con el escéptico de las capturas (escepticos/D3-capturas.md): 44 cambios.*

- *(5–6 oct; superado el 6 oct, ver la nota al final de esta viñeta)* **No pude ver las capturas de las tiendas.** Las páginas de App Store y Google Play abren, pero las imágenes viven en `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com`, y el proxy las bloquea (403). Solo vi imágenes de **finerd** (desde finerd.ai y, el 6 oct, 4 capturas de la App Store que mandó Wilmer) y de **Fintonic** (un gráfico de marketing sobre una foto, no una captura de la app). Lo visual de las otras siete viene de textos: fichas de las tiendas [V], reseñas [V], páginas de YNAB [V] y resúmenes del buscador [R]. **Las notas de lo visual valen menos de lo que parece.** *6 oct: ya se ven (ver «Con capturas»); lo de esta viñeta queda como estaba el 5–6 oct.*
- El dato más parejo para comparar es la **etiqueta de accesibilidad de la App Store** [V]. Ojo: es voluntaria y la llena el desarrollador, sin prueba de Apple [V Apple]; la de YNAB no calza con su propia declaración. Solo **Revolut** y **YNAB** la llenaron: VoiceOver, Control por voz, texto al 200 %, modo oscuro, no depender solo del color, contraste suficiente y reducir movimiento. Monzo, N26, Emma, Fintonic, Copilot, Monarch y finerd: «El desarrollador no ha indicado todavía…» [V].
- **YNAB admite por escrito** que sus apps **no llegan al 200 % de texto** (XXXL en iOS, unos 135 %; 150 % en Android; declaración del 24 jun 2025) [V]. Aun así marca «Larger Text», que Apple reserva para 200 % o el máximo del sistema [V Apple · I la contradicción].
- Patrón de inicio (2023 a 2026): **tarjetas que el usuario ordena** (Revolut 10, oct. 2023 [R]; Monzo «Edit layout» [R, fecha NV]; Monarch «Customize your dashboard» [V ficha]). YNAB Home es fijo [V]. El «número grande con etiqueta chica» solo lo vi en la imagen de finerd.ai; en sus capturas de la App Store, rótulo y cifra van del mismo tamaño [V]. *6 oct, con las capturas de las tiendas: sí aparece en Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic; Copilot y Monarch, a medias (la cifra mide 1,3–1,5 veces la letra de la lista); Emma no en la App Store, sí en el puntaje de crédito de su set de Play del Reino Unido [V cap · I medición del alto de dígito, escéptico D3-capturas].*
- **Tono**: Monzo y YNAB hablan como personas («Apps can't shout», «budget» pasó a «plan» «porque somos de intención, no de restricción») [V].
- **Movimiento** que sirve: YNAB «Card Mode» (set. 2026): revisar movimientos deslizando una tarjeta a la vez, con botones para quien no desliza y **Deshacer de un toque** [V].
- **Fintonic**, la única en español: una reseña de Play dice que con «fondo blanco y letra gris delgada y pálida» no la puede usar alguien con baja visión [V]. En su web, el «700» verde de un gráfico de marketing (no una captura de la app) mide 2,4:1 sobre blanco [I medición]. *6 oct: dentro de la captura de la app, el FinScore «548» usa el mismo verde (#0DC057, 2,42:1) [V cap · I medición].*
- De estas nueve, **ninguna** muestra la deuda en horas de trabajo [V fichas]; fuera de ellas sí hay apps chicas que lo hacen (HourSpend: «Every expense in hours of life») [V App Store]. Monarch tiene una pantalla «Debt Pay Down» y YNAB un planificador de préstamos [V], pero en ninguna es la pantalla principal [I]. Las nueve piden cuenta [I]; otras no (Diquis, EZer, Monefy: ver 2026-09-28/6-apps-y-precios.md). En ninguna ficha vi logros ni premios [NV adentro de la app]; una usuaria de Monarch pide justo eso: «little challenges, or rewards» [V].

## Cómo comparé

Mismos criterios para todas: claridad, cantidad de texto, jerarquía, movimiento, tono, accesibilidad (contraste, tamaño, 44 px), modo oscuro, primer uso; más pantalla de inicio, números, progreso, qué ilustran y qué dicen las reseñas.

Fuentes por app: ficha de App Store (texto, reseñas destacadas, etiqueta de accesibilidad) y ficha de Google Play (calificación, descargas, reseñas), bajadas con curl el 2026-10-05. Tiendas: Revolut, Monzo y Emma de Reino Unido; N26 de Alemania; Fintonic de España; YNAB, Copilot y Monarch de EE. UU.; finerd de EE. UU. (ya bajada). Copilot no tiene ficha en Play: su ficha de Apple dice «Web, iOS, macOS, and iPadOS» y una búsqueda en Play no la encuentra [V].

| App | App Store | Google Play | Etiqueta de accesibilidad |
|---|---|---|---|
| Revolut | 4,9 · 1,1 M (UK) | 4,7 · 4,15 M · 50 M+ | Sí: 7 funciones |
| Monzo | 4,9 · 359 mil (UK) | 4,8 · 184 mil · 10 M+ | No |
| N26 | 4,8 · 189 mil (DE) | 3,6 · 163 mil · 10 M+ | No |
| Emma | 4,7 · 27 mil (UK) | 4,4 · 9,5 mil · 1 M+ | No |
| Fintonic | 4,3 · 26 mil (ES) | 4,7 · 81 mil · 1 M+ | No |
| YNAB | 4,8 · 62 mil (US) | 4,6 · 25 mil · 1 M+ | Sí: 8 funciones (con subtítulos) |
| Copilot | 4,8 · 31 mil (US) | no está | No |
| Monarch | 4,9 · 113 mil (US) | 4,8 · 25,6 mil · 500 mil+ (US) | No |
| finerd | 5,0 · 1 (US); 3,6 · 71 (Ucrania, su base) | 3,0 · 43 · 500+ | No |

Todo [V], de las fichas. Ojo: la nota de Google Play cambia por país; el número de reseñas no. Las de esta tabla son de la tienda del Reino Unido. En su país: N26 4,2 (Alemania), Fintonic 3,6 (España). En EE. UU.: Monzo 4,1, N26 3,3, Fintonic 4,1.

## Imágenes

Solo dos apps, porque las demás estaban bloqueadas. Recortes chicos (≤16 KB), para referencia. No van a Homecoming.

| Archivo | Qué es | Fuente |
|---|---|---|
| `imagenes/eu-finerd-1.jpg` | finerd, «Dashboard»: etiqueta chica gris («Net Worth»), número grande, gráfico de línea; abajo «Expenses this month» con dona y montos redondeados a «k» | https://finerd.ai/home/product/mobile.png (imagen de marketing de finerd, no captura de la tienda) |
| `imagenes/eu-finerd-2.jpg` | finerd, deudas entre personas: tarjeta roja «Owes me $103.44» y lista con logo, comercio, subtítulo gris y monto a la derecha | https://finerd.ai/home/shared/feature-debts-tracking.png |
| `imagenes/eu-fintonic-1.jpg` | Fintonic, anillo del FinScore «700 de 900» en verde | https://www.fintonic.com/src/images/es-ES/finscore-section.png (marketing de Fintonic) |

![finerd Dashboard](imagenes/eu-finerd-1.jpg)
*finerd, «Dashboard» · imagen de marketing de finerd, no captura de la tienda*

![finerd deudas](imagenes/eu-finerd-2.jpg)
*finerd, deudas entre personas · finerd.ai*

![Fintonic FinScore](imagenes/eu-fintonic-1.jpg)
*Fintonic, anillo del FinScore · marketing de Fintonic*

*6 oct: se suman 13 recortes de las capturas de las tiendas (`imagenes/cap-eu-*.jpg`); la lista con su fuente está en «Con capturas».*

## App por app

*6 oct: lo que estas tablas marcan [R] o [NV] en jerarquía, números, ilustración, modo oscuro y pantalla de inicio ya se puede mirar en «Con capturas». Las tablas quedan como estaban el 5–6 oct.*

### Revolut (Reino Unido, banco y «superapp»)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseñas: «I find it really difficult to navigate the app. It's just taken me half an hour to make a payment to a new person»; otra: «a little hard to navigate sometimes… the sheer amount of features» (la primera es de nov. 2020, antes de Revolut 10; la segunda, de ago. 2025). | [V] reseñas App Store UK |
| Cantidad de texto | La ficha es larga y vende muchos productos (cuenta, ISA, cripto, viajes, IA). | [V] ficha |
| Jerarquía | Revolut 10: inicio con cambio de cuentas «más limpio», widgets que el usuario elige, fondos y temas propios. | [R] nota de prensa de Revolut |
| Movimiento | Sin datos que haya podido ver. | [NV] |
| Tono | Corporativo-vendedor; la respuesta a reseñas es plantilla («leave us a private message on Facebook, X or Instagram»). | [V] |
| Accesibilidad | Declara VoiceOver, Control por voz, texto 200 %+, interfaz oscura, no solo color, contraste suficiente, reducir movimiento. Dice cumplir WCAG 2.2 AA. | [V] etiqueta App Store · [R] declaración en help.revolut.com |
| Modo oscuro | Sí, sigue al sistema o se elige en Ajustes > Apariencia. | [V] etiqueta · [R] ayuda |
| Primer uso | Varias reseñas se quejan de verificación de identidad rechazada sin explicación. | [V] reseñas Play |
| Pantalla de inicio | Saldo de la cuenta arriba, accesos rápidos, widgets configurables. | [R] |
| Números | No visto. | [NV] |
| Progreso | No visto. | [NV] |
| Ilustración | Fondos y tarjetas personalizables; no supe de ilustraciones narrativas. | [R] |
| Reseñas de la interfaz | Calidad alta, pero demasiadas funciones. | [V] |

### Monzo (Reino Unido, banco)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña: «The app is incredibly easy and simple to use». | [V] App Store UK |
| Cantidad de texto | Ficha corta y en frases simples («Hi, we're Monzo – a bank that lives on your phone»). | [V] |
| Jerarquía | Rediseño del inicio: cuentas y «Pots» arriba, una sola lista de movimientos, «Edit layout» para ordenar. Reseña de Play: el total quedó «in the top corner, which is barely visible». | [R] blog de Monzo · [V] reseña Play |
| Movimiento | Deslizar hacia abajo en el inicio muestra «spotlights» (saldo, gasto, metas). | [R] |
| Tono | Guía pública de tono: palabras normales («help» en vez de «assistance»), voz activa, humor que no se burla. En la tienda: «If there's something new, we'll shout about it. (Not literally. Apps can't shout)». | [R] monzo.com/tone-of-voice · [V] notas de versión |
| Accesibilidad | Sin etiqueta en la tienda. Temas de alto contraste claro y oscuro; tamaño de texto del sistema. | [V] etiqueta vacía · [R] comunidad y declaración |
| Modo oscuro | Sí. | [R] |
| Primer uso | Reseña de Play: no pudo abrir cuenta por un mes («Something's gone wrong»). | [V] |
| Pantalla de inicio | Tarjetas de cuentas apiladas y lista de movimientos. | [R] |
| Números | No visto. La ficha dice «Numbers are kind of our thing», pero habla de cifras de la empresa, no de la app. | [NV] |
| Progreso | Metas por «Pot». | [R] |
| Ilustración | No visto. | [NV] |
| Reseñas de la interfaz | Muy buenas; las malas son por caídas y por mover cosas de lugar. | [V] |

### N26 (Alemania, banco)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña: «wirkt die App mittlerweile etwas überladen und unstrukturiert… auf der Entdecken-Seite etwas unübersichtlich chaotisch». (Se siente recargada y desordenada.) | [V] App Store DE |
| Cantidad de texto | Ficha larga, mucho producto (cuentas premium, crédito, cripto). | [V] |
| Jerarquía | Saldo arriba y «Spaces» (subcuentas) en tarjetas. | [R] |
| Movimiento | Arrastrar y soltar plata entre Spaces. | [R] |
| Tono | «Love your bank»; cercano pero de banco. | [V] |
| Accesibilidad | Sin etiqueta. | [V] |
| Modo oscuro | Sí; grises oscuros en vez de negro y colores que se oscurecen, no se invierten. Más del 40 % lo probó. | [R] blog de diseño de N26 en Medium |
| Primer uso | Reseña: cuenta abierta en 5 minutos. Otras: cuenta negada sin razón. | [V] |
| Pantalla de inicio | Saldo grande y lista de movimientos. | [R] |
| Números | No visto. | [NV] |
| Progreso | Meta de ahorro por Space. | [R] soporte N26 |
| Ilustración | 8 diseños nuevos para la tarjeta virtual. | [V] notas de versión |
| Reseñas de la interfaz | Play: 3,6 en el Reino Unido, 4,2 en Alemania, 3,3 en EE. UU.; depende del país. | [V] |

### Emma (Reino Unido, presupuesto)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña: «UI is not overly intuitive, takes some time to work out where things are». Los blogs la alaban por colores y gráficos. | [V] App Store · [R] blogs |
| Cantidad de texto | Ficha larga con muchas funciones y tres planes pagos. | [V] |
| Jerarquía | Reseña de Play: «Of the 5 buttons along the bottom, only 1 is for your budget, the others are selling you stuff». | [V] |
| Movimiento | No visto. | [NV] |
| Tono | Amable, pero con muchas ventas dentro («upgrade prompts», lo admite el desarrollador). | [V] respuesta en Play |
| Accesibilidad | Sin etiqueta. | [V] |
| Modo oscuro | Sí: perfil > Preferencias > Apariencia. | [R] ayuda de Emma |
| Primer uso | Reseña: cobra el año completo al terminar la prueba; cuesta cancelar. | [V] |
| Pantalla de inicio | «Feed»: saldos y resumen de gasto. | [R] |
| Números | Gráficos de pastel y línea de tiempo del flujo de plata. | [V] ficha |
| Progreso | Presupuesto contra gasto del mes. | [V] ficha |
| Ilustración | No visto. | [NV] |
| Reseñas de la interfaz | Gusta el diseño; molesta el cobro y que la versión 3 quitó cosas. | [V] |

### Fintonic (España, agregador y préstamos)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña de 2017: «al principio es un poco lío». Muy vieja para juzgar la app de hoy. | [V] App Store ES |
| Cantidad de texto | Ficha casi toda sobre préstamos («accedes a más de 40 entidades»). | [V] |
| Jerarquía | El inicio nuevo pone el **FinScore** (0 a 900) como lo principal. O sea: el número grande sirve para venderte un préstamo. | [R] prensa · [I] |
| Movimiento | No visto. | [NV] |
| Tono | Español de España, cercano («controla tus finanzas sin líos»). | [V] |
| Accesibilidad | Sin etiqueta. Reseña de Play: «the combination of a white background with a thin, pale gray font makes it completely impossible for me to use». El «700» verde sobre blanco de su imagen mide ~2,4:1 (falla el 3:1 de texto grande). | [V] reseña · [I] medición mía en su imagen de marketing |
| Modo oscuro | No encontré. | [NV] |
| Primer uso | Pide conectar los bancos para calcular el FinScore. | [V] ficha |
| Pantalla de inicio | Anillo con puntaje y saldos de cuentas. | [R] · ver `eu-fintonic-1.jpg` |
| Números | Puntaje grande dentro de un anillo, «de 900» pequeño debajo. | [V] imagen |
| Progreso | Anillo del FinScore y seguimiento mensual. | [V] |
| Ilustración | Fotos de personas en la web, no en la app (no lo vi). | [V] web · [NV] app |
| Reseñas de la interfaz | Duplica movimientos, categorías que no aprende. | [V] |

### YNAB (EE. UU., presupuesto por método)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña: «well designed, reliable, and easy to use». Otra: «fiddly… if you're a busy mum». | [V] |
| Cantidad de texto | El método pide aprender; ellos mismos lo admiten («there's a LOT to learn when you start»). | [V] respuesta en Play |
| Jerarquía | Set. 2025: pestaña **Home** como «command center»: alertas, categorías prioritarias, avance de las metas del mes, botón para agregar rápido. | [V] ynab.com «The Great YNAB Remodel» |
| Movimiento | Set. 2026: **Card Mode**: deslizar a la derecha aprueba, a la izquierda salta; botones para quien no desliza; «one tap to undo». | [V] ynab.com/whats-new |
| Tono | Juguetón y sin culpa: «budget» pasó a «plan» «because we're all about intention, not restriction»; «Being bad at money isn't a character flaw. It's a skill gap». | [V] |
| Accesibilidad | Etiqueta con 8 funciones. Declaración: WCAG 2.2 AA y EN 301 549; prueba del 24 jun. 2025; **las apps no llegan al 200 %** (XXXL en iOS, 150 % en Android). La etiqueta igual marca «Larger Text», que Apple reserva para 200 % o el máximo del sistema; XXXL es 23 pt contra 17 pt (135 %) [V Apple · I la contradicción]. | [V] |
| Modo oscuro | Sí. | [V] etiqueta y declaración |
| Primer uso | Mayo 2025: un «trailer» corto que explica la idea (incluye comprar una planta). Reseña: no deja ver la app sin elegir suscripción. | [V] |
| Pantalla de inicio | Tarjetas: alertas, prioridades, avance. | [V] |
| Números | «down to the cent» en informes. | [V] |
| Progreso | Barras de ahorro por meta (texto alternativo de su web: «savings progress bars for a bike and a Mediterranean cruise»); simulador de pago de préstamo. | [V] |
| Ilustración | Usa ilustración y emoji; una reseña del iPad de 2019 se titulaba «way to kiddy» [sic]. | [V] |
| Reseñas de la interfaz | Molestan los cambios de diseño seguidos («Frustrated with Constant Design Updates», nov. 2025). | [V] |

### Copilot (EE. UU., solo Apple y web)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Elección de los editores de Apple: «an interface that's a genuine joy to use». | [V] App Store |
| Cantidad de texto | Poco; los gráficos hacen el trabajo. | [R] |
| Jerarquía | Gráficos como interfaz principal. | [R] |
| Movimiento | Finalista del Apple Design Award 2024 en **Innovación**. Gráficos animados nativos. | [V] developer.apple.com · [R] |
| Tono | Tranquilo: «clear instead of chaotic». | [V] ficha |
| Accesibilidad | Sin etiqueta. | [V] |
| Modo oscuro | Fondo azul marino muy oscuro como base. | [R] |
| Primer uso | Reseña: «Within minutes I had a clear picture». | [V] |
| Pantalla de inicio | Panel de gráficos (gasto, presupuesto, patrimonio). | [R] |
| Números | Colores fijos por categoría en barras y gráficos. | [R] |
| Progreso | Barras por categoría contra presupuesto; marca las que están en riesgo. | [R] |
| Ilustración | Emoji o Genmoji por categoría, elegidos por el usuario. | [R] |
| Reseñas de la interfaz | Bonita; quejas de exportar y de buscar por fecha. | [V] |

### Monarch (EE. UU., presupuesto en pareja)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Reseña: «very simple, very clean». | [V] |
| Cantidad de texto | Mucha función; una reseña habla de «a bit of a learning curve». | [V] |
| Jerarquía | Panel que el usuario arma arrastrando tarjetas (patrimonio, movimientos, presupuesto, inversiones, próximos gastos). | [V] ficha · [R] reseñas |
| Movimiento | «Swipe to Review» movimientos. | [R] |
| Tono | Neutral y claro. | [V] |
| Accesibilidad | Sin etiqueta. El rediseño reciente cambió paletas claras y oscuras «to improve contrast». | [V] etiqueta · [R] blog de Monarch |
| Modo oscuro | Sí, con paleta nueva. | [R] |
| Primer uso | Conectar cuentas y categoriza sola. | [V] ficha |
| Pantalla de inicio | Tarjetas apiladas configurables. | [V] |
| Números | Calendario o lista de próximos pagos con mínimo a pagar de tarjetas. | [V] ficha |
| Progreso | Barras por meta; las metas se rediseñaron en 2026. | [R] |
| Ilustración | No visto. | [NV] |
| Reseñas de la interfaz | Una usuaria con TDAH dice que le ayudó; otra pide «little challenges, or rewards». | [V] |

### finerd (EE. UU. y Ucrania)

| Criterio | Lo que hay | Marca |
|---|---|---|
| Claridad | Tarjetas con etiqueta y número; denso. | [V] imagen de finerd.ai |
| Cantidad de texto | Mucho: patrimonio, gráfico, gasto, dona, tarjetas, en una sola pantalla. | [V] `eu-finerd-1.jpg` |
| Jerarquía | Web: etiqueta chica arriba y número grande. Tienda: rótulo gris y cifra blanca del mismo tamaño, lado a lado; manda el color. | [V] |
| Movimiento | No visto. | [NV] |
| Tono | Para expertos: «AI Finance Management for Control Freaks», «money nerd mode». | [V] |
| Accesibilidad | Sin etiqueta. El subtítulo gris de la lista («Eating out, Michael, Anna») mide ~2,7:1 en su imagen de marketing (falla el 4,5:1). | [V] etiqueta · [I] medición mía |
| Modo oscuro | Las imágenes son oscuras (verde petróleo); no supe si hay modo claro. | [V] imágenes · [NV] claro |
| Primer uso | Prueba de 34 días y conectar bancos (ninguno de Costa Rica, ver A1). | [V] A1 |
| Pantalla de inicio | Tarjetas apiladas con barra de pestañas flotante abajo (Dashboard, Transactions, Reports, More). | [V] |
| Números | Redondeo a «k» en la dona ($3.2k); flecha verde con % de cambio; rojo para lo que te deben. | [V] |
| Progreso | Gráfico de línea del patrimonio. | [V] |
| Ilustración | Logos de comercios y fotos de contactos; no ilustra. | [V] |
| Reseñas de la interfaz | 71 calificaciones en la App Store de Ucrania (3,6) y 43 en Play (3,0), casi todas de usuarios de Saldo (ver A1). Ninguna habla de la interfaz en detalle. | [V] |

## Tabla final: app × criterio (1 a 5)

5 = mejor. «?» = poca evidencia (sin captura vista). En «Texto», 5 = poco texto. *6 oct: [V cap] = puntuado con las capturas de las tiendas; «antes → ahora».*

| App | Claridad | Texto | Jerarquía | Movimiento | Tono | Accesibilidad | Oscuro | Primer uso | Evidencia principal |
|---|---|---|---|---|---|---|---|---|---|
| Revolut | 3 | 2 | 3? → 4 [V cap] | ? | 3 | 5? → 4 [V cap] | 5? → 5 [V cap] | 2 | etiqueta de 7 funciones; reseñas «difficult to navigate»; quejas de verificación · cap. 6 oct: «£5,120» grande con rótulo chico, botones con nombre, gris ≥5,4:1 pero «House deposit» sobre la foto 3,1:1 [I medición, escéptico], todo oscuro |
| Monzo | 4 | 4 | 3 | 3? | 5 | 4? → 3 [V cap] | 5? | 3 | guía de tono; reseña «barely visible»; alto contraste [R] · cap. 6 oct: «£1,234.56» es lo más grande del inicio, con «Balance» chico; gris 4,6:1 y muy chico, verde sobre verde pálido 1,5:1, montos verdes sobre blanco 2,2:1 y «Balance» sobre rojo 2,8:1 [I medición, escéptico]; capturas claras |
| N26 | 3 | 3 | 3? → 4 [V cap] | 3? | 3 | ? → 3 [V cap] | 4? | 3 | reseña «überladen» (2024); Play 3,6 RU, 4,2 DE · cap. 6 oct: «DEIN KONTOSTAND» chico sobre «8.873,26 €» grande; botones y pestañas solo con ícono; capturas claras |
| Emma | 3 | 2 | 2 | ? | 3 | ? → 2 [V cap] | 4? | 2 | «only 1 [button] is for your budget»; cobro anual · cap. 6 oct: barra Feed, Save, Pay, Invest, Credit (App Store UK); montos de colores 2,1–2,4:1 (celeste, verde azulado, rosado) y pestañas 2,2:1; capturas claras |
| Fintonic | 3 | 3 | 2 | ? | 4 | 1 | ? | 3 | reseña de letra gris pálida; puntaje para préstamos · cap. 6 oct: el «548» verde mide 2,42:1 dentro de la captura de la app y la fecha gris 3,9:1; 2 de 3 capturas de iPhone venden financiación; capturas claras (el oscuro sigue «?») |
| YNAB | 4 | 3 | 4 | 5? | 5 | 4 | 5 | 4 | Home, Card Mode con Deshacer, declaración honesta · cap. 6 oct: «$4,000.00» grande con «Cost to Be Me» chico; avance con palabra; billetes dibujados; mezcla claro y oscuro |
| Copilot | 4? → 4 [V cap] | 4? → 3 [V cap] | 4? → 3 [V cap] | 5? | 4 | ? → 3 [V cap] | 4? → 4 [V cap] | 4 | finalista ADA Innovación; sin etiqueta · cap. 6 oct: «$477 left» con rótulo chico, pero la cifra mide ≈1,5 veces la letra de la lista y el título «Copilot» es más grande [I medición, escéptico]; 27 palabras y 5 cifras; «View all» 3,1:1 y pestañas sin elegir 2,3:1; todo azul marino |
| Monarch | 4 | 3 | 4 | 3? | 4 | 3? → 3 [V cap] | 4? | 4 | panel armable; contraste mejorado [R] · cap. 6 oct: gris 4,6:1 sobre blanco y 4,2:1 sobre crema; letras diminutas en el diagrama de flujo; barras con palabra; capturas claras |
| finerd | 3 | 3 | 3 | ? | 2 | 3? → 2 [V cap] (set de EE. UU.; con el de Wilmer sería 3) | 4 | 2 | 4 capturas de la App Store (Wilmer, 5 oct) y 2 de finerd.ai: 10–14 palabras y 5–15 cifras por pantalla; rótulo y cifra del mismo tamaño, lado a lado, sin cifra grande; gris ≈5,3:1 en la tienda pero ~2,4–3,3:1 en finerd.ai; «se pasó» solo en rojo, sin palabra; solo se ve oscuro; el movimiento no se ve en imágenes fijas · cap. 6 oct (App Store EE. UU.): otro set, con «$4,620» más grande que el resto y subtítulo gris de 1,8:1 |

La accesibilidad pesa la etiqueta de la App Store (voluntaria, la llena el desarrollador) y las quejas de las reseñas. Una etiqueta vacía cuenta como «?», no como mala nota.

*Fila de finerd corregida el 6 oct con las 4 capturas de la App Store que mandó Wilmer (`capturas-wilmer/D-interfaz.md`, §7); las demás filas siguieron sin capturas hasta el 6 oct; desde entonces, ver la sección «Con capturas».*

*6 oct: las celdas con [V cap] se puntuaron con 3 capturas de la App Store y 3 de Google Play por app (Copilot, solo App Store). Movimiento y primer uso siguen sin verse. Las celdas sin «?» no las cambié, pero las capturas dicen otra cosa en algunas (queda para decidir): con la regla de conteo de «Con capturas», Texto daría Revolut 3 (hoy 2), Monzo 1 (hoy 4: su inicio es el más cargado, 37 palabras y 15 cifras), N26 5 (hoy 3; la cuenta de ahorro da 15 y el inicio, leído a 1290 px en la captura 1 del iPhone, 13), Emma 3 (hoy 2), Fintonic 4 (hoy 3), Monarch 2 (hoy 3), finerd 4 (hoy 3); YNAB queda igual. Fintonic «Jerarquía 2»: el inicio está ordenado y lo grande es el FinScore, no la plata; daría 3. Fintonic «Accesibilidad 1»: las capturas lo apoyan (verde 2,42:1, gris 3,9:1). Monzo, N26, Emma, Fintonic y Monarch solo muestran claro: su «Oscuro» sigue sin verse.*

*6 oct, escéptico de las capturas (`escepticos/D3-capturas.md`): Revolut Accesibilidad 5 → 4 («House deposit» blanco sobre la foto, 3,1:1); Copilot Jerarquía 4 → 3 (su cifra mide ≈1,5 veces la letra de la lista; la de Monzo, ≈2,4, y Monzo tiene 3); finerd Accesibilidad «2–3» → 2 (era un rango; 2 con el set de EE. UU., 3 con el de Wilmer). Queda para decidir [I]: Monarch tiene Jerarquía 4 (sin «?», no se tocó) aunque su cifra es todavía más chica (≈1,3 veces).*

## Lo que estas apps tienen en común (2026)

1. **Número grande, etiqueta chica.** Visto en la imagen de finerd.ai y en un gráfico de marketing de Fintonic [V]; Monzo y Revolut, solo [R]. Las capturas de la App Store de finerd no lo usan: rótulo y cifra del mismo tamaño [V]. *6 oct [V cap]: sí lo usan Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic; Copilot y Monarch, a medias; Emma no en la App Store (sí en el puntaje de crédito de su set de Play del Reino Unido). El set de finerd de la App Store de EE. UU. trae «$4,620» más grande que el resto.*
2. **Inicio armado con tarjetas que el usuario ordena o esconde**: Revolut 10, Monzo «Edit layout», Monarch arrastrar y soltar, YNAB Home. [V/R]
3. **Lista de movimientos con logo del comercio**, subtítulo gris y monto a la derecha (verde lo que entra). [V finerd · R demás] *6 oct: visto en siete de las nueve [V cap]; Copilot usa nombre, etiqueta con emoji y monto, y Fintonic, logo y monto sin subtítulo.*
4. **Color por categoría** repetido en barras y gráficos, a veces con emoji (Copilot, Emma, finerd). [R/V] *6 oct [V cap]: emoji por categoría en YNAB y Copilot; Emma pinta cada monto de un color.*
5. **Modo oscuro de serie**, con grises oscuros más que negro (N26 lo explica). [R] *6 oct [V cap]: en las capturas, solo Revolut, Copilot y finerd se muestran oscuras; Monzo, N26, Emma, Fintonic y Monarch, claras; YNAB mezcla. Mostrar claro no prueba que no haya oscuro [I].*
6. **Revisar deslizando**: YNAB Card Mode, Monarch «Swipe to Review». [V/R]
7. **Tono de persona, no de banco**: Monzo y YNAB lo tienen escrito. [V/R]
8. **Conectar el banco e IA para categorizar**. Cobran suscripción YNAB, Copilot, Monarch, Emma y finerd; Revolut, Monzo, N26 y Fintonic son gratis en la ficha (planes aparte o préstamos). Las peores reseñas son por cobros y ventas dentro de la app (Emma, YNAB, Revolut). [V]

## Lo que ninguna hace (oportunidades para Homecoming)

1. **Deuda en horas de vida.** Ninguna de estas nueve traduce un monto a tiempo de trabajo [V fichas]. No es una idea única: HourSpend (App Store EE. UU.) dice «Every expense in hours of life» y muestra en horas el interés de las cuotas [V]; hay otras calculadoras así [R]. Son chicas y no arman un plan de pago [I].
2. **El plan para salir de deudas como pantalla principal.** YNAB calcula cuánto interés y tiempo ahorrás con cada dólar extra, y Monarch tiene una pantalla «Debt Pay Down» con gráficos y metas [V]. En ninguna es la pantalla principal [I].
3. **Sin cuenta, sin banco.** Las nueve piden cuenta o conectar bancos [I]; fuera de ellas, Diquis, EZer y Monefy no piden cuenta (2026-09-28/6-apps-y-precios.md). Homecoming usa servidor solo para el respaldo cifrado opcional (6j); Fintonic necesita tus datos para darte el puntaje. Una reseña de Fintonic se queja justo de eso: «my info is storage somewhere and not in my phone». [V]
4. **Español para quien no sabe de finanzas.** Fintonic es la única en español y su centro es pedir préstamos. [V/I]
5. **Celebrar con algo propio y cálido.** En ninguna ficha encontré logros ni stickers [V: fichas]; no puedo descartar que alguna los tenga adentro [NV]. Una usuaria de Monarch los pide y cuenta que Mint ya lo hacía [V]; YNAB tiene «Share Your Progress» para celebrar el patrimonio [V]. Una reseña no prueba que la gente lo quiera: 2026-09-28/3-enganche.md dice que lo que más sirve es recordar y ver el progreso.
6. **Accesibilidad probada y dicha en palabras simples** (la etiqueta de la App Store no aplica: Homecoming es PWA y no tiene ficha). Siete de nueve no la llenaron, y YNAB admite que no llega al 200 %. Homecoming podría probar texto grande, contraste y reducir movimiento, y decirlo en palabras simples. [V/I]
7. **Ilustración narrativa local.** Fotos de modelos (Fintonic) o logos y gráficos (finerd, Copilot); nadie cuenta una historia con dibujos de su país. [V/I] *6 oct [V cap]: la única con dibujo propio es YNAB (billetes verdes que vuelan); Revolut, Monzo, N26 y Fintonic usan fotos; Emma, Monarch, Copilot y finerd, logos y gráficos. Ninguna cuenta una historia.*

Para Homecoming [I]: lo que vale imitar sin copiar es el número grande con etiqueta chica, el Deshacer de un toque al deslizar (como YNAB), y el tono escrito en una guía. Lo que hay que evitar: gris pálido y delgado (la queja de Fintonic), ventas en la barra de abajo (la queja de Emma) y cambiar las cosas de lugar seguido (las quejas de Monzo y YNAB).

## Con capturas (6 oct 2026)

Wilmer abrió los hosts de imágenes de las tiendas. Bajé con curl la ficha de cada app y las 3 primeras capturas de iPhone y de Android: 27 de la App Store (Reino Unido: Revolut, Monzo, Emma; Alemania: N26; España: Fintonic; EE. UU.: YNAB, Copilot, Monarch, finerd) y 24 de Google Play (pedidas como Reino Unido para Revolut, Monzo y Emma; Alemania para N26; España para Fintonic; EE. UU. para YNAB, Monarch y finerd). Las miré una por una [V cap]. Las URL de la App Store salen del JSON incrustado de la ficha (`serialized-server-data`, `product_media_phone_`); las de Play, de las imágenes «Screenshot» del HTML.

Ojo antes de leer las tablas:

- Son **capturas de venta** con datos de ejemplo, casi siempre dentro de un afiche con titular. Muestran lo que la empresa quiere mostrar, no la app con los datos de alguien.
- La primera captura no siempre es la app: en Revolut y Fintonic es una foto o una tarjeta, y en N26 el teléfono sale chico y torcido. Conté la primera pantalla que se puede leer. (Escéptico: a 1290 px la captura 1 del iPhone sí se lee y es el inicio: «DEIN KONTOSTAND» sobre «8.873,26 €» grande, lista «Finanzen», 2 botones y 5 pestañas solo con ícono; 8 palabras y 5 cifras.)
- **Movimiento:** no se ve en imágenes fijas. **Primer uso:** ninguna de las 51 capturas muestra la bienvenida. Lo que sí se ve es lo que la app empuja desde el inicio: «Upgrade» (Monzo), «Get £15» (Emma), «Conectar banco» (Fintonic).
- iPhone y Android traen casi el mismo set (Monarch, idéntico); cambian titulares o alguna captura. Dos excepciones: Emma en Play sale en dólares y con otra barra de abajo si se pide con inglés genérico (hl=en), aunque el país sea Reino Unido; con inglés británico (hl=en_GB) sale en libras y con la barra Feed, Save, Invest, Credit; finerd en la App Store de EE. UU. trae otro set que el que vio Wilmer, y en Play las pantallas están en ucraniano.
- Copilot sigue sin ficha en Play: la busqué otra vez («copilot money budget», 6 oct) y no sale [V].
- **Contraste:** medido en píxeles de la captura con el método de `herramientas/contraste.py` (texto = el 5 % más alejado del fondo; fondo = mediana) [I medición]. Seis a resolución completa (1242–1290 px de ancho: Monzo, Emma, Fintonic, Copilot, Monarch, finerd). Revolut, N26 y YNAB, en copias de 600–720 px, que dan de menos (en Monzo la copia chica dio 2,9:1 y la grande 4,6:1); por eso van con «≥». A tamaño completo (la tienda las sirve a 1242–1290 px) los «≥» aguantan: Revolut 5,9–7,2:1, N26 12,9–16,3:1 en texto oscuro, YNAB 8,9–9,0:1 [I medición, escéptico]. Es la imagen de venta, no la app en un teléfono.
- **Texto:** conté palabras y cifras dentro del teléfono, en la captura de la pantalla principal, sin la hora ni el titular del afiche. Para puntuar: hasta 20 en total → 5; 21–30 → 4; 31–40 → 3; 41–50 → 2; más de 50 → 1 [I regla mía].

Todo lo de las dos tablas es [V cap] (visto en las capturas), salvo los juicios de claridad [I] y las mediciones de contraste [I medición].

### Lo que se ve en la pantalla principal

| App · captura que conté | Claridad | Texto en el teléfono | Jerarquía y número grande | Barra de abajo |
|---|---|---|---|---|
| Revolut · App Store UK, captura 2 (una cuenta, «House deposit»; no sé si es el inicio) | Clara: un número, 4 botones redondos con nombre, 2 movimientos, 2 recuadros. | 25 palabras, 7 cifras | Sí: «House deposit» chico arriba y «£5,120» grande, blanco sobre la foto de una sala. Montos a la derecha (+£0.56, +£150). | No sale en las 3 capturas. |
| Monzo · App Store UK, captura 1 (inicio) | Ordenada pero cargada: tarjeta roja con saldo, botones y 8 movimientos. | 37 palabras, 15 cifras (la más cargada de las nueve) | Sí: «£1,234.56» es lo más grande del inicio (alto de dígito ≈2,4 veces el de los nombres de la lista y 1,6 veces el de los montos), con «Balance» chico debajo [I medición]. Montos a la derecha, céntimos más chicos; lo que entra, en verde. | 4 pestañas con ícono y nombre: Home, Trends, Payments, Help. |
| N26 · Play DE, captura 3 (cuenta de ahorro; en las de iPhone el teléfono sale chico o torcido; a 1290 px el escéptico sí leyó la captura 1 del iPhone: es el inicio) | Muy limpia: un número, 4 botones, 3 tarjetas. | 12 palabras, 3 cifras (el inicio de la captura 1 del iPhone: 8 palabras, 5 cifras) | Sí: «DEIN KONTOSTAND» en mayúsculas chicas y «8.873,26 €» grande. Monto en píldora verde a la derecha («–50,96 €» con signo menos bajo «Verdiente Zinsen»: parece un error de la venta) [V cap · I]. | 5 íconos sin nombre. |
| Emma · App Store UK, capturas 1 y 2 (una sola imagen partida: inicio «Feed», con el teléfono inclinado) | Lista de saldos y movimientos; se lee mal por la inclinación. | 26 palabras, 11 cifras | No hay número grande: rótulo a la izquierda y monto a la derecha del mismo tamaño, cada uno de un color. Arriba, botón morado «Get £15». | 5 pestañas: Feed, Save, Pay, Invest, Credit. En Play con inglés genérico (hl=en), otra: Feed, Networth, Budgeting, Recurring, Groups; con inglés británico (hl=en_GB), Feed, Save, Invest, Credit. |
| Fintonic · App Store ES, captura 2 (inicio; la 1 es una foto) | Ordenada: bancos, ingresos y gastos, seguros, FinScore. | 16 palabras, 10 cifras | Montos a la derecha. El número más grande es el FinScore «548» en verde con «/900» chico: un puntaje, no plata. | No se ve (el teléfono se corta abajo en todas sus capturas); menú de tres rayas arriba. |
| YNAB · App Store US, capturas 1 (Home) y 3 (plan) | Clara: tarjetas con acción («Review», «Assign») y prioridades con emoji. | Home: 26 palabras y 6 cifras visibles (el teléfono va inclinado y corta) | Home: montos en píldora verde a la derecha. «Edit Plan» (captura 2): «$4,000.00» grande con «Cost to Be Me» chico debajo. Plan: barra verde «$1,000.00 Ready to Assign» y barra de avance por categoría con palabra («Funded», «Fully Spent»). | Pestañas con ícono y nombre (se leen «Spending», «Acco…», «Reflect») y botón flotante «+ Transaction». |
| Copilot · App Store US, captura 1 (Dashboard) | Clara pero chica: gráfico, 2 movimientos, 5 anillos. | 27 palabras, 5 cifras, más 5 anillos con emoji | A medias: «$477 left» con «out of $4,120 budgeted» chico debajo, pero la cifra mide ≈1,5 veces la letra de la lista y el título «Copilot» es más grande que ella [I medición]. Montos a la derecha. | No se ve; pestañas de texto arriba (Investments, Dashboard, Transactions). |
| Monarch · App Store US, captura 1 (Accounts) | Clara pero con muchas cifras. El informe (captura 2, diagrama de flujo) trae letras diminutas. | 25 palabras, 18 cifras | A medias: «$748,606» algo más grande, con el cambio en verde chico debajo; el rótulo es la pestaña «NET WORTH». Montos a la derecha. | No se ve (la captura corta antes); menú de tres rayas y campana arriba. |
| finerd · App Store US, captura 1 («Expenses») | Dona con 9 porcentajes; densa. | 10 palabras, 16 cifras | «$4,620» más grande que todo, con «↘ 2%» en verde; sin rótulo pegado (el rótulo es el título «Expenses»). Montos a la derecha. | No se ve en las 3; botón flotante «+». |

### Tono, accesibilidad, claro u oscuro, ilustración

| App | Tono | Accesibilidad visible | Claro u oscuro | Ilustración |
|---|---|---|---|---|
| Revolut | Venta en inglés: «Change the way you money», «Your money's safe space – 24/7». | Subtítulos grises ≥5,4:1 sobre gris oscuro (pasa); botones con nombre; pero «House deposit», blanco sobre la foto, mide 3,1:1 (falla en letra chica); la letra legal del afiche, diminuta. | Las 6 oscuras (negro). | Fotos (una sala de fondo en la cuenta), tarjeta en 3D, sellos de premios. Sin dibujo. |
| Monzo | Cercano: «Download your new favourite bank»; en la app, una nota «Thanks for dinner!». | Subtítulos grises 4,6:1 (pasa justo) y muy chicos; el «+1,992.03» verde sobre fondo verde pálido mide 1,5:1; los montos verdes sobre blanco («+12.00», «+8.40»), 2,2:1; «Balance» sobre la tarjeta roja, 2,8:1. | App clara; solo la tarjeta de negocios es oscura. | Fotos de personas y tarjetas, chispitas dibujadas, emoji. |
| N26 | De «du» (tú): «Hol dir die Karte…», «Du hast diesen Monat 2 kostenlose Abhebungen…». | Texto oscuro sobre crema ≥11,9:1; pero botones y pestañas son solo íconos, sin nombre. | Las 6 claras (crema). | Fotos (mano, llaves, tarjeta, confeti) y una palabra gigante de fondo («Bank», «Save»). |
| Emma | Directo: «Cancel wasteful subscriptions», «Take control of your money». | Montos de colores sobre blanco: celeste 2,1:1, verde azulado 2,3:1 y rosado 2,4:1 (solo el morado pasa, 6,0:1); nombres de las pestañas 2,2:1. | App clara sobre afiche morado oscuro. | Logos de comercios y de prensa (The Guardian, Forbes) y el osito de la marca. Sin dibujo. |
| Fintonic | De tú, de España: «Mejora tu salud financiera», «¿Cuánto quieres?». 2 de las 3 primeras de iPhone hablan de financiación o préstamos. | El «548» verde mide 2,42:1 (#0DC057, el mismo verde de la web); «Actualizado 05/09/25», gris claro, 3,9:1 (falla en letra chica); «últimos 30 días» 6,9:1. | Todas las pantallas que se ven, claras (la captura 1 es una foto). | Foto de una pareja; logos de bancos y aseguradoras. |
| YNAB | Personal: «Never worry about money again», «Find your "Cost to Be Me"», «Make a plan for your spending». | Grises ≥6,9:1 («Funded»); el avance va con palabra además del color. Una captura de Play dice «$4,0000» (error en la venta). | Mezcla: Home claro con degradé, «Edit Plan» oscuro, plan claro. | La única con dibujo propio: billetes verdes que vuelan y trazos; emoji por categoría. |
| Copilot | Sobrio: «Private. Safe. Smart.», «powered by AI». | «out of $4,120 budgeted» 4,8:1 (pasa); «View all» y «Categories» 3,1:1 (fallan); pestañas sin elegir («Investments») 2,3:1; rótulos en mayúscula diminutos. | Las 3 oscuras (azul marino). | Píldoras de categoría flotando, emoji en los anillos, sellos de premios. |
| Monarch | Calmo, con letra con serifa: «Your entire financial life. One clear view.», «A budget that flexes with your life.». | Grises 4,6:1 sobre blanco (pasa) y 4,2:1 sobre crema («CASH», «1 month»: falla); verde del cambio 4,3:1; etiquetas del diagrama de flujo diminutas; barras con palabra («spent», «remaining»). | Las 6 claras (crema y blanco). | Ninguna: logos de bancos y gráficos. |
| finerd | Para expertos: «The nerdiest way to track your money»; en Play, «The most obsessive finance tracking app». | Subtítulo gris («Electronics», «Fuel or Charging») 1,8:1 en el set de EE. UU. (falla); en las capturas de Wilmer, 5,1–5,5:1 (el peor par medido en `capturas-wilmer/contraste.md` da 5,10:1). | Las 6 oscuras (verde petróleo). | Logos de comercios, foto de un recibo, fondo de cuadrícula; la mascota solo en el logo. |

### Qué cambia respecto a lo que se había dicho por texto

1. **Número grande con rótulo chico.** Antes: solo en finerd.ai y en un gráfico de Fintonic [V]; Revolut y Monzo, [R]. Ahora: sí en Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic, dentro de la captura de la app [V cap]; Copilot y Monarch, a medias (cifra ≈1,3–1,5 veces la letra de la lista) [I medición]. Es más común de lo que decía el informe.
2. **Lista con logo o ícono, subtítulo gris y monto a la derecha:** en siete de las nueve [V cap]. Copilot no la muestra: su lista es nombre, etiqueta de categoría con emoji y monto. Fintonic, a medias en las capturas vistas: logo y monto, sin subtítulo. Antes era [R] salvo finerd.
3. **«Modo oscuro de serie»** [R] no aguanta en las capturas: solo Revolut, Copilot y finerd se muestran oscuras; Monzo, N26, Emma, Fintonic y Monarch, claras; YNAB mezcla [V cap]. Mostrar claro no prueba que no haya oscuro [I].
4. **Emma:** la reseña «only 1 [button] is for your budget» calza con la barra de la App Store del Reino Unido: Feed, Save, Pay, Invest, Credit; Save, Pay, Invest y Credit son productos [V cap · I]. En Play, la ficha en inglés británico trae Feed, Save, Invest, Credit (tampoco «Budgeting»); la barra con «Budgeting» es la de la ficha en inglés genérico [V cap].
5. **Fintonic:** la letra gris pálida y el verde de 2,4:1 ya no son solo de la web. Dentro de la captura de la app, el «548» usa el mismo verde (2,42:1) y la fecha gris mide 3,9:1 [V cap · I medición]. Y la tienda empuja financiación en 2 de 3 capturas de iPhone.
6. **Contraste:** los grises de Monzo y Monarch sobre blanco pasan con lo justo (4,6:1), pero no todo pasa: en Monzo, los montos verdes sobre blanco miden 2,2:1 y «Balance» sobre rojo 2,8:1; en Monarch, el gris sobre crema baja a 4,2:1 [I medición]. Emma (montos de colores 2,1–2,4:1 y pestañas 2,2:1), Copilot («View all», 3,1:1; pestañas sin elegir, 2,3:1), Revolut («House deposit» sobre la foto, 3,1:1), Fintonic (punto 5; además el enlace azul «+ Información», 3,9:1), finerd EE. UU. (1,8:1) y el verde de Monzo sobre verde pálido (1,5:1) fallan en algo visible [I medición; el celeste de Emma, las pestañas de Copilot, Revolut y el enlace de Fintonic los midió el escéptico]. Antes no había medición de ninguna, salvo Fintonic (web) y finerd (web y capturas de Wilmer, ≈5,3:1).
7. **Ilustración:** antes «no visto» en Monzo, Emma y Monarch. Ahora: Monzo, fotos y chispitas; Emma, logos y el osito; Monarch, nada. YNAB es la única con dibujo propio (billetes que vuelan). Ninguna cuenta una historia con dibujos [V cap].
8. **finerd tiene más de un set.** El de la App Store de EE. UU. (marcas de EE. UU., «$4,620» grande, gris 1,8:1) no es el que vio Wilmer (marcas australianas, rótulo y cifra del mismo tamaño, gris 5,1–5,5:1). En Play salen pantallas en ucraniano con el sello «Від розробників Saldo Finance» («de los creadores de Saldo Finance») [V cap]. Lo que se diga de la jerarquía de finerd depende del set. El set cambia con el idioma de la ficha: la App Store de Costa Rica en inglés muestra el de Australia y Reino Unido (el que vio Wilmer); en español muestra otro, con marcas mexicanas (BBVA, Soriana, OXXO Gas) [V cap, escéptico].
9. **N26:** botones y pestañas solo con íconos, sin nombre [V cap]. No se sabía.
10. **YNAB:** una captura de Play dice «$4,0000» [V cap]; a ellos también se les pasan errores en la venta.

### Imágenes nuevas

Recortes chicos (≤420 px de ancho, JPG calidad 80), solo para referencia. No van a Homecoming.

| Archivo | Tamaño | Qué es | Fuente |
|---|---|---|---|
| `imagenes/cap-eu-revolut-1.jpg` | 420×867 · 43 KB | Revolut: «House deposit» chico sobre «£5,120» grande, encima de una foto; 4 botones con nombre; 2 movimientos; «Saved this month». App Store UK, captura 2. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/06/a0/62/06a06208-b26d-33a1-628b-819e6c343fd6/Screen_2_1242x2208.jpg/600x1299bb.jpg |
| `imagenes/cap-eu-monzo-1.jpg` | 411×865 · 48 KB | Monzo: inicio claro, tarjeta roja con «£1,234.56», «Activity» con logos y montos a la derecha, barra Home/Trends/Payments/Help. App Store UK, captura 1. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/85/c6/0b/85c60b55-5881-e161-1dc6-9a2cb09df1f8/iOS_1284x2778_01.jpg/600x1298bb.jpg |
| `imagenes/cap-eu-n26-1.jpg` | 420×562 · 28 KB | N26: «DEIN KONTOSTAND» chico sobre «8.873,26 €»; 4 botones y 5 pestañas solo con ícono; 3 tarjetas. Google Play DE, captura 3. | https://play-lh.googleusercontent.com/w-Gpc2zf6VgUKa0iUf31m4MzxB-o8TvQ4suPzOPfdE7H8eGdIkAwhpmk32qyY4bzP2HiadOeaKFDi1HLxnkj_g=w720-h1600 |
| `imagenes/cap-eu-emma-1.jpg` | 420×531 · 30 KB | Emma: inicio «Feed» inclinado, saldos de colores a la derecha, «Get £15», barra Feed/Save/Pay/Invest/Credit; a la izquierda asoma el final del titular del afiche. App Store UK, capturas 1 y 2 unidas. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/fa/6e/5f/fa6e5fe1-ff7d-2696-82df-5bba7594f1cd/s1__U00282_U0029.png/600x1299bb.jpg y https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bd/0e/67/bd0e679d-32be-73c0-b40f-69c81f6cf597/s2__U00281_U0029.png/600x1299bb.jpg |
| `imagenes/cap-eu-emma-2.jpg` | 420×724 · 29 KB | Emma: «Subscriptions», logos, montos y fechas a la derecha, «Cancel», recordatorio con interruptor. App Store UK, captura 3. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/05/18/df/0518dfe7-ce53-c787-f704-dfa730066335/s3.jpg/600x1299bb.jpg |
| `imagenes/cap-eu-fintonic-1.jpg` | 420×691 · 29 KB | Fintonic: inicio claro, bancos, ingresos y gastos, seguros, FinScore «548/900» en verde. App Store ES, captura 2. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/7b/b9/98/7bb99812-d981-3215-17f1-57b285ca39fb/2A.png/600x1298bb.jpg |
| `imagenes/cap-eu-fintonic-2.jpg` | 420×521 · 25 KB | Fintonic: «El mejor préstamo en la palma de tu mano», «¿Cuánto quieres?» con montos de 2000 € a 24.000 €. App Store ES, captura 3. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bb/10/99/bb1099c0-445a-2bbf-7115-b67fb3ce9fd2/3A.png/600x1298bb.jpg |
| `imagenes/cap-eu-ynab-1.jpg` | 420×778 · 45 KB | YNAB: plan de agosto, barra «$1,000.00 Ready to Assign», categorías con emoji, montos en píldora verde y avance con palabra. App Store US, captura 3. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/cc/35/96/cc3596e9-f620-aba4-4666-88ddc245cb05/iPhone69_USD_3.png/600x1300bb.jpg |
| `imagenes/cap-eu-ynab-2.jpg` | 420×819 · 48 KB | YNAB: «Edit Plan» oscuro, «$4,000.00» grande con «Cost to Be Me» chico, barras de metas, billetes dibujados. App Store US, captura 2. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/d7/6d/29/d76d2967-78df-9575-8af1-bb8c68c7f5f3/iPhone69_USD_2.png/600x1300bb.jpg |
| `imagenes/cap-eu-copilot-1.jpg` | 420×721 · 29 KB | Copilot: Dashboard oscuro, «$477 left», gráfico de línea, «To review», 5 anillos con emoji. App Store US, captura 1. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/55/68/9a/55689aba-de62-73c5-edab-0c061f353b2e/4.1.jpg/600x1298bb.jpg |
| `imagenes/cap-eu-monarch-1.jpg` | 376×670 · 27 KB | Monarch: «Accounts» claro, «$748,606», gráfico de área, cuentas con logos de bancos. App Store US, captura 1. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4b/ed/3e/4bed3e57-9102-9dca-f510-34b59f343870/Frame_1400002678.jpg/600x1299bb.jpg |
| `imagenes/cap-eu-finerd-1.jpg` | 420×727 · 30 KB | finerd, set de EE. UU.: «Expenses» oscuro, «$4,620» con «↘ 2%», dona con 9 porcentajes. App Store US, captura 1. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/82/1f/0a/821f0a1e-17d4-47da-e5d8-cfa7aa83f0f9/Screen_1.jpg/600x1298bb.jpg |
| `imagenes/cap-eu-finerd-2.jpg` | 420×750 · 29 KB | finerd, set de EE. UU.: «Transactions», logos, comercio, categoría en gris muy oscuro (1,8:1) y monto a la derecha. App Store US, captura 2. | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/10/0d/06/100d0679-5f8d-3d8e-b0a4-d2b42b8670fd/Screen_2.jpg/600x1298bb.jpg |

![Revolut](imagenes/cap-eu-revolut-1.jpg)
*Revolut, inicio con «House deposit» · captura de la tienda App Store UK*

![Monzo](imagenes/cap-eu-monzo-1.jpg)
*Monzo, inicio claro con tarjeta roja · captura de la tienda App Store UK*

![N26](imagenes/cap-eu-n26-1.jpg)
*N26, «Dein Kontostand» · captura de la tienda Google Play DE*

![Emma](imagenes/cap-eu-emma-1.jpg)
*Emma, inicio «Feed» · capturas 1 y 2 de la tienda App Store UK*

![Emma](imagenes/cap-eu-emma-2.jpg)
*Emma, «Subscriptions» · captura de la tienda App Store UK*

![Fintonic](imagenes/cap-eu-fintonic-1.jpg)
*Fintonic, inicio con FinScore · captura de la tienda App Store ES*

![Fintonic](imagenes/cap-eu-fintonic-2.jpg)
*Fintonic, «¿Cuánto quieres?» · captura de la tienda App Store ES*

![YNAB](imagenes/cap-eu-ynab-1.jpg)
*YNAB, plan de agosto · captura de la tienda App Store US*

![YNAB](imagenes/cap-eu-ynab-2.jpg)
*YNAB, «Edit Plan» oscuro · captura de la tienda App Store US*

![Copilot](imagenes/cap-eu-copilot-1.jpg)
*Copilot, Dashboard oscuro · captura de la tienda App Store US*

![Monarch](imagenes/cap-eu-monarch-1.jpg)
*Monarch, «Accounts» · captura de la tienda App Store US*

![finerd](imagenes/cap-eu-finerd-1.jpg)
*finerd, «Expenses» oscuro · captura de la tienda App Store US*

![finerd](imagenes/cap-eu-finerd-2.jpg)
*finerd, «Transactions» · captura de la tienda App Store US*

Fichas de donde salen (bajadas con curl el 6 oct): apps.apple.com/gb (Revolut id932493382, Monzo id1052238659, Emma id1270062373), /de (N26 id956857223), /es (Fintonic id672220319), /us (YNAB id1010865877, Copilot id1447330651, Monarch id1459319842, finerd id6743011710); play.google.com: com.revolut.revolut, co.uk.getmondo, com.emmaprod (gl=gb), de.number26.android (gl=de), com.fintonic (gl=es), com.youneedabudget.evergreen.app, com.monarchmoney.mobile, com.finerd.app (gl=us).

## Fuentes evaluadas

| Fuente | Qué es · quién | Sesgo | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| Fichas App Store (8 apps + finerd) | Texto del desarrollador, reseñas destacadas por Apple, etiqueta de accesibilidad declarada por el desarrollador | Marketing; reseñas elegidas por Apple; la etiqueta es autodeclarada | Sí | Sí (HTML con curl) |
| Fichas Google Play (7 apps + finerd) | Nota, descargas, reseñas | Reseñas que elige Google; la nota y las reseñas cambian por país (aquí, Reino Unido) | Sí | Sí |
| Capturas de las tiendas | Imágenes de las apps | Marketing | Sí | **No: host bloqueado** (5–6 oct; el 6 oct sí, ver las filas de abajo) |
| finerd.ai, imágenes `/home/...` | Imágenes de marketing de finerd | Marketing, datos de ejemplo | Sí (de la empresa) | Sí |
| fintonic.com/es-ES/inicio e imágenes | Web de Fintonic | Marketing | Sí | Sí |
| ynab.com: features, accessibility, whats-new, «The Great YNAB Remodel», «First Impressions, Reimagined» | Web de YNAB | Marketing, pero la declaración de accesibilidad admite fallas | Sí | Sí |
| developer.apple.com/design/awards/2024 | Apple, finalistas | Apple premia lo que usa sus tecnologías | Sí | Sí |
| Blog de Monzo (inicio nuevo), guía de tono, comunidad | Monzo | Marketing propio | Sí, pero sin abrir | Solo resumen [R] |
| Revolut: nota de Revolut 10, ayuda de accesibilidad | Revolut | Marketing propio | Sí, pero sin abrir | Solo resumen [R] |
| Medium «Insiden26» (modo oscuro de N26) | Equipo de N26 | Propio | Casi primaria | Solo resumen [R] |
| Ayuda de Emma (modo oscuro) | Emma | Propio | Sí, sin abrir | Solo resumen [R] |
| Blog de Monarch (rediseño, modo oscuro, metas) | Monarch | Propio | Sí, sin abrir | Solo resumen [R] |
| blakecrosley.com, reseñas de Copilot (Forbes, Penny Hoarder, Money with Katie) | Terceros | Afiliados; algunos cobran por recomendar | No | Solo resumen [R] |
| Blogs de reseñas de Emma, Monarch (Experian, finder, otros) | Terceros | Afiliados | No | Solo resumen [R] |
| racheleditullio.com (accesibilidad de YNAB Home) | Especialista independiente | Bajo | No | **No: bloqueado** |
| Prensa de Fintonic (Rankia, esferaiphone, todoandroid) | Terceros | Notas de prensa recicladas | No | Solo resumen [R] |
| Mediciones de contraste mías | Píxeles de imágenes de marketing | Antialias; la imagen no es la app real | No | Sí [I] |
| Capturas de la App Store, 9 apps (UK, DE, ES, US), 6 oct | Imágenes de venta de cada empresa en is1-ssl.mzstatic.com; URL sacadas del JSON incrustado de la ficha | Marketing, datos de ejemplo, afiches con titular | Sí (de la empresa) | Sí, 27 (3 por app) [V cap] |
| Capturas de Google Play, 8 apps (gl=gb, de, es, us), 6 oct | Imágenes de venta en play-lh.googleusercontent.com, del HTML de cada ficha | Marketing; el set lo decide el idioma pedido (hl), no solo el país: Emma con hl=en salió en dólares y con hl=en_GB, en libras | Sí (de la empresa) | Sí, 24 (3 por app) [V cap] |
| Revisión del escéptico de las capturas (`escepticos/D3-capturas.md`), 6 oct | Capturas completas de la App Store (1242–1290 px) y de Play (1284 px); Emma en Play con hl=en_GB; finerd en la App Store de Costa Rica en español y con ?l=en-GB; capturas 4–6 de Copilot y Fintonic | Busca fallas; repite el método de contraste del informe | Sí (imágenes de cada empresa) | Las abrió el escéptico; las URL están en ese archivo [V cap] |
| Búsqueda en Google Play «copilot money budget», 6 oct | Google | El orden lo decide Google | Sí | Sí: Copilot no sale |
| Mediciones de contraste en las capturas de las tiendas, 6 oct | Píxeles de imágenes de venta (6 a resolución completa, 3 reducidas; el escéptico repitió las nueve a tamaño completo y midió el alto de dígito) | Compresión; las reducidas dan de menos; no es la app en un teléfono | No | Sí [I medición] |

## Hosts bloqueados

*6 oct: `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` ya responden (los abrió Wilmer) y de ahí salen las capturas; no hubo que rodear nada. Los demás de esta lista no los volví a probar; según `hosts-bloqueados.md`, `monzo.com`, `www.revolut.com` y `n26.com` siguen cerrados.*

- `is1-ssl.mzstatic.com` (capturas de App Store) · 403
- `play-lh.googleusercontent.com` (capturas de Play) · 403
- `cdn.prod.website-files.com`, `www.ynabassets.com` (imágenes de YNAB) · sin conexión
- `static.fintonic.com` (imágenes; las de `www.fintonic.com/src/images` sí bajaron)
- `itunes.apple.com` (búsqueda de apps) · sin conexión
- `copilot.money`, `www.copilot.money`, `monarch.com`, `www.monarchmoney.com`, `help.monarchmoney.com`
- `monzo.com`, `www.revolut.com`, `n26.com` (más los que ya venían en la lista: emma-app.com, etc.)
- `blakecrosley.com`, `racheleditullio.com` (WebFetch: EGRESS_BLOCKED)
- `medium.com`, `dribbble.com`, `mobbin.com`, `behance.net`, `figma.com`, `web.archive.org`, `upload.wikimedia.org`, `images.ctfassets.net`, `cdn.sanity.io`

## Lo que no sé

- *(5–6 oct; superado el 6 oct, ver abajo)* Cómo se ven de verdad Revolut, Monzo, N26, Emma, YNAB, Copilot y Monarch hoy: no vi una sola captura de ellas. Movimiento, números y progreso de esas apps son de resúmenes [R] o quedan [NV].
  - *6 oct: ya vi 3 capturas de la App Store y 3 de Google Play por app (Copilot, solo App Store). Jerarquía, números, claro u oscuro e ilustración ya tienen [V cap]. Siguen sin verse el movimiento, la bienvenida y la app con los datos de una persona: son capturas de venta.*
- Si los botones miden 44 px: no lo pude medir en ninguna. No comprobado en iPhone.
  - *6 oct: las capturas no sirven para medirlo: vienen escaladas y metidas en afiches.*
- Las mediciones de contraste de finerd y Fintonic son sobre imágenes de marketing, no sobre la app.
  - *6 oct: ahora hay mediciones en capturas de las tiendas de las nueve. Siguen siendo imágenes de venta, no la app en un teléfono; y el gris de finerd cambia según el set (1,8:1 en EE. UU., 5,1–5,5:1 en las de Wilmer).*
- La nota de Monarch en Play: la página no la mostró en el lugar de siempre.
- Si Fintonic tiene modo oscuro.
  - *6 oct: sus 6 capturas son claras; sigue sin saberse.*
- Si las etiquetas de accesibilidad «vacías» significan que la app es mala o solo que no llenaron el formulario. Monzo, por ejemplo, tiene temas de alto contraste [R] y no llenó la etiqueta.
- *(6 oct)* Por qué finerd muestra sets distintos según la tienda (EE. UU., el que vio Wilmer, Play en ucraniano) y cuál se parece más a la app de hoy. *Respuesta parcial del escéptico: cambia con el idioma de la ficha (Costa Rica en inglés = set de Australia y Reino Unido; Costa Rica en español = set con marcas mexicanas). Cuál se parece más a la app de hoy sigue sin saberse.*

## Cómo llegué aquí

- **Supuesto**: que la ficha de la tienda y las reseñas reflejan la app actual. Las reseñas que muestra Apple pueden tener años (hay de 2017 a 2025).
- **Lo que pesé más**: la etiqueta de accesibilidad de la App Store y los textos del propio YNAB, porque son primarios y verificables. Pesé poco los blogs de reseñas: muchos viven de afiliados.
- **Dudas**: las notas 1 a 5 de lo visual (jerarquía, movimiento, oscuro) son débiles en siete apps; las marqué con «?». Si Wilmer quiere decidir algo visual con esto, hace falta ver capturas reales en un teléfono o con un host que sí deje pasar las imágenes. *(5–6 oct; el 6 oct se vieron las capturas de las tiendas, ver «Con capturas»; en un teléfono, todavía no.)*
- **Sesgos**: YNAB sale mejor en parte porque su web abría y tenía mucho que leer; las apps con webs bloqueadas salen con menos evidencia y quizá peor de lo que son. También me pudo influir buscar lo que le sirve a Homecoming (deuda, simpleza, accesibilidad) en vez de juzgar cada app por lo que pretende ser: Revolut y N26 son bancos, no apps de presupuesto.
- No copié textos ni imágenes a Homecoming. Las citas en inglés o alemán son textuales y van marcadas.
- **6 oct, capturas.** Supuse que las 3 primeras capturas muestran lo que cada empresa considera su pantalla principal; en Revolut y Fintonic la primera es una foto y en N26 el teléfono no se lee, así que conté la primera pantalla legible (a 1290 px el escéptico sí la leyó: es el inicio). Pesé más lo que se ve dentro del teléfono que los titulares del afiche. Dudas: el contraste se midió en imágenes de venta comprimidas (tres reducidas, que dan de menos; a tamaño completo los «≥» aguantan, según el escéptico); los conteos de palabras dependen de qué pantalla eligió cada empresa; la regla de conteo para puntuar «Texto» es mía. Sesgo: busqué «número grande» y «gris pálido» porque ya los buscaba el informe. Los recortes son solo referencia; no copié nada a Homecoming.
- **6 oct, escéptico de las capturas.** Juzgué «mediano» y «grande» a ojo; el escéptico midió el alto de los dígitos y revisó el idioma de cada ficha. Eso pasó a Monzo a «sí», dejó a Copilot y Monarch «a medias», mostró que la lista con subtítulo no está en Copilot y en Fintonic solo a medias, sumó fallas de contraste que no había anotado y explicó por qué Emma y finerd cambian de set. Lección [I]: medir antes de clasificar y anotar con qué idioma se pidió cada ficha. La regla del alto tampoco es un estándar: no dice dónde se corta entre «sí» y «a medias».
