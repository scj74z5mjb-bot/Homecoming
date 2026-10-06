# Escéptico · D3, interfaz de apps de Europa e internacionales

Fecha: 2026-10-06. Reviso `D3-europa-internacional.md` tal como está hoy (incluye la fila de finerd corregida el 6 oct). No cambié el original.
Marcas: [V] fuente primaria leída por mí hoy · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

## En corto

1. **Las notas de Google Play no son de un país fijo.** Play muestra un promedio distinto según el país (el número de reseñas es el mismo). Las de D3 calzan con la tienda del Reino Unido y el informe no lo dice. En su propio país: **Fintonic 3,6 en España** (D3: 4,7) y **N26 4,2 en Alemania** (D3: 3,6). Se cae «N26, la más baja de las grandes». [V]
2. **La etiqueta de accesibilidad no es «el dato más firme».** Apple dice que por ahora es voluntaria y que la llena el desarrollador. YNAB marca «Larger Text», que Apple reserva para texto de 200 % o el máximo del sistema, pero su propia declaración dice que en iOS llega solo a XXXL: 23 pt contra 17 pt, o sea 135 %. Las dos cosas no calzan. [V Apple, V YNAB · I la contradicción]
3. **El informe se contradice con finerd.** La tabla final ya dice «rótulo y cifra del mismo tamaño, sin cifra grande» (capturas de la tienda). Pero «Lo esencial», la sección de finerd y el patrón 1 siguen diciendo «etiqueta chica arriba, número grande debajo» [V]. Ese patrón solo sale en la imagen de finerd.ai.
4. **«Ninguna» es más débil de lo que suena.** Monarch tiene una pantalla «Debt Pay Down» con gráficos y metas de pago de deuda, y YNAB calcula cuánto interés y tiempo ahorrás con cada dólar extra [V]. Y sí hay apps que pasan gastos a horas de vida: **HourSpend** dice «Every expense in hours of life» y muestra el interés de las cuotas en horas de trabajo [V App Store]. Es chica, pero la idea no es única.
5. **Evidencia vieja usada como de hoy.** La reseña de Revolut «difficult to navigate» es de **nov. 2020**, antes del rediseño Revolut 10. Ese rediseño es de **oct. 2023** [R], no de 2026. La de Fintonic «un poco lío» es de **ago. 2017**. [V fechas en las fichas]
6. **Para Homecoming no aplica la etiqueta de la App Store**: es una PWA y no tiene ficha. La «oportunidad 6» tiene que hablar de probar, no de etiqueta. [I]
7. Lo demás aguanta: calificaciones de la App Store, citas de reseñas, todo lo de YNAB (Home, Card Mode, «plan», declaración), Copilot finalista ADA 2024, mediciones de contraste (2,4:1 y 2,7:1) e imágenes dentro de la regla. [V]

## Tabla: afirmación por afirmación

| # | Afirmación de D3 | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Calificaciones de la App Store: Revolut 4,9 · 1,1 M (UK), Monzo 4,9 · 359 mil, N26 4,8 · 189 mil (DE), Emma 4,7 · 27 mil, Fintonic 4,3 · 26 mil (ES), YNAB 4,8 · 62 mil, Copilot 4,8 · 31 mil, Monarch 4,9 · 113 mil | confirmada | Bajé las ocho fichas hoy con curl; todas calzan. [V] |
| 2 | finerd «5,0 · 1 (US)» y «Muy pocas reseñas para concluir» | incompleta | App Store de Ucrania: **71 calificaciones, 3,6, puesto 174 en Finanzas** (`as-ua.html`) [V]. A1 ya lo corrigió con su escéptico; D3 no. |
| 3 | Notas de Google Play: Revolut 4,7; Monzo 4,8; N26 3,6; Emma 4,4; Fintonic 4,7; YNAB 4,6 | **refutada como dato fijo** | La nota cambia con el país (`gl=`). Reino Unido: 4,7 / 4,8 / 3,6 / 4,4 / 4,7 / 4,6, igual a D3. EE. UU.: 4,5 / 4,1 / 3,3 / 4,3 / 4,1 / 4,6. Alemania: N26 4,2. España: Fintonic 3,6. El número de reseñas es el mismo en todos (p. ej. N26 163.065). [V] |
| 4 | N26: «Play 3,6: la más baja de las grandes» | **refutada** | En Alemania es 4,2; en EE. UU., 3,3. La más baja en su propio país es Fintonic en España (3,6). [V] |
| 5 | Monarch en Play: «500 mil+ (no leí la nota)» | completada | EE. UU.: **4,8 · 25,6 mil reseñas · 500 mil+**. [V] |
| 6 | Copilot «no tiene ficha en Play (búsqueda sin resultado)» | confirmada, método mal dicho | El archivo de D3 (`gp-copilot.html`) es un «Not Found» de un id adivinado, no una búsqueda. Yo busqué en Play y no aparece. La ficha de Apple dice «Platforms: Web, iOS, macOS, and iPadOS». [V] |
| 7 | Solo Revolut (7 funciones) y YNAB (8, con subtítulos) llenaron la etiqueta; las otras siete dicen «no ha indicado todavía» | confirmada | Texto exacto en las nueve fichas (en alemán para N26, en español para Fintonic). [V] |
| 8 | «El dato más firme… etiqueta» y «La accesibilidad pesa la etiqueta oficial» | **refutada** | Apple: «providing these labels will be voluntary to start»; el desarrollador responde de que sea exacta; App Review «has the ability to contact the developer» si engaña. No hay prueba de Apple. [V developer.apple.com, «Overview of Accessibility Nutrition Labels»]. YNAB se contradice (fila 10). |
| 9 | YNAB: WCAG 2.2 AA, EN 301 549, prueba del 24 jun 2025, apps sin 200 % (XXXL iOS, 150 % Android) | confirmada | ynab.com/accessibility, «Last updated: June 24, 2025». [V] |
| 10 | «YNAB es la más honesta en accesibilidad» | **refutada como dato** (es [I]) | YNAB marca «Larger Text». Apple: «You can indicate that your app supports Larger Text if users can enlarge text to at least 200% or the maximum font size for the system» [V]. XXXL no es el máximo: el Body pasa de 17 pt a 23 pt (135 %), y existen los tamaños AX [V HIG, tabla Dynamic Type]. La etiqueta no calza con su declaración [I fuerte]. La declaración, además, es de jun 2025: antes del rediseño (15 sep 2025) y de Card Mode (22 sep 2026). |
| 11 | YNAB Home como «command center», set. 2025 | confirmada | «The Great YNAB Remodel», 15 sep 2025. [V] |
| 12 | YNAB Home como «tarjetas que el usuario ordena» (patrón 2 y «Lo esencial») | **refutada** | El texto de YNAB describe alertas, «the categories you've chosen as your top priorities», avance de metas y un botón. No dice que se ordene ni que se esconda. [V] |
| 13 | YNAB Card Mode (set. 2026): derecha aprueba, izquierda salta, botones, «one tap to undo» | confirmada | ynab.com/whats-new, 22 sep 2026. [V] |
| 14 | YNAB: «budget» pasó a «plan» «because we're all about intention, not restriction» | confirmada | whats-new, página 3, nota «Pocket Change» de fines de mayo 2025. [V] |
| 15 | YNAB: «Being bad at money isn't a character flaw. It's a skill gap» | confirmada | Página principal de ynab.com, bajada hoy. [V] |
| 16 | YNAB: «trailer» con una planta (mayo 2025) | confirmada | «First Impressions, Reimagined», 27 may 2025. [V] |
| 17 | YNAB: «down to the cent», texto alternativo «savings progress bars for a bike and a Mediterranean cruise», simulador de préstamo | confirmada | ynab.com/features. [V] |
| 18 | YNAB: reseña del iPad «way too kiddy» | confirmada con matiz | Es el título y dice «way to kiddy» (con error). Es del 31 ene 2019. [V] |
| 19 | YNAB: «Frustrated with Constant Design Updates», nov. 2025 | confirmada | 22 nov 2025. [V] |
| 20 | Copilot: finalista del Apple Design Award 2024 en Innovación | confirmada | developer.apple.com/design/awards/2024: «Copilot Money» bajo Innovation, Finalists. [V] |
| 21 | Copilot: «an interface that's a genuine joy to use» (Elección de los editores) | confirmada | Texto de «Editors' Choice» en la ficha. [V] |
| 22 | Revolut: reseñas «difficult to navigate» y «sheer amount of features» | confirmada, **vieja** | La primera es del 19 nov 2020, antes de Revolut 10. La segunda, del 15 ago 2025. D3 las usa juntas para la claridad de hoy sin fecha. [V] |
| 23 | Revolut 10 como patrón «de 2026» | **refutada en la fecha** | Revolut 10 salió el 12 oct 2023. [R revolut.com/news y crowdfundinsider, solo resumen] |
| 24 | Monzo «Edit layout» | confirmada [R] | Blog y ayuda de Monzo, solo resumen. La fecha del rediseño queda [NV]. |
| 25 | Monzo: «Hi, we're Monzo…», «Apps can't shout», «incredibly easy and simple to use» | confirmada | Ficha UK. [V] |
| 26 | Monzo: «Numbers are kind of our thing» (usa cifras como titulares) | **refutada como dato de interfaz** | En la ficha, la frase presenta cifras de la empresa («16 million: how many people bank with us»). No dice nada de cómo se ven los números en la app. [V texto · I lo de D3] |
| 27 | Monzo: alto contraste claro y oscuro | sigue [R] | Según el resumen, salió en «Labs» (prueba), con versiones 5.33 (Android) y 5.36 (iOS). [R community.monzo.com] |
| 28 | Monzo: reseña de Play «barely visible» y «Something's gone wrong» | confirmada | Play UK, 9 ago 2026 y 20 ene 2025. [V] |
| 29 | N26: «überladen und unstrukturiert», «Love your bank», 8 diseños de tarjeta virtual | confirmada | Ficha DE; la reseña es del 23 abr 2024. [V] |
| 30 | Emma: «UI is not overly intuitive», «only 1 is for your budget», «upgrade prompts», v3 quitó cosas, planes Plus/Pro/Ultimate | confirmada | Ficha UK (reseña de 2023) y Play UK (reseña del 15 may 2026). [V] |
| 31 | Fintonic: reseña «thin, pale gray font… impossible for me to use» | confirmada, reciente | Play, 4 ago 2026. [V] |
| 32 | Fintonic: «al principio es un poco lío» | confirmada, **muy vieja** | 23 ago 2017. No sirve para la claridad de hoy. [V] |
| 33 | Fintonic: «700» verde sobre blanco ≈2,4:1 | confirmada, con matiz | Medí el original: #0CC057 sobre blanco = **2,42:1** [V medición]. Pero es un gráfico de marketing pegado sobre una foto (niña con cometa), no una captura de la app. «Lo esencial» dice «su número grande», como si fuera la app. |
| 34 | Fintonic: «Primer uso: pide conectar los bancos» y préstamos «más de 40 entidades» | confirmada | Ficha ES. [V] |
| 35 | finerd: subtítulo gris ≈2,7:1 | confirmada, con matiz | «Eating out, Michael, Anna» 2,69–2,73:1; «Debts» 2,35:1 [V medición en el original de finerd.ai]. En las capturas de la tienda el gris mide ≈5,3:1 (`capturas-wilmer/D-interfaz.md`). |
| 36 | finerd: «Etiqueta gris chica arriba, número grande blanco debajo, en cada tarjeta» y patrón 1 «Número grande, etiqueta chica (finerd, Fintonic, Monzo, Revolut)» | **refutada para la app** | Solo en la imagen de finerd.ai («Net Worth» gris 4,8:1 y «$212,600» grande) [V]. En las 4 capturas de la tienda, rótulo y cifra van del mismo tamaño, lado a lado [V D-interfaz §0.2]. Fintonic es marketing; Monzo y Revolut, [R]. La tabla final ya lo corrigió; el resto del informe no. |
| 37 | finerd: barra de pestañas Dashboard, Transactions, Reports, More | confirmada, con matiz | Sale en la imagen completa de finerd.ai, no en el recorte. La ficha dice que las del medio se eligen («Navigation Tab, where you choose which tabs appear») [V]. |
| 38 | finerd: «AI Finance Management for Control Freaks», «money nerd mode»; prueba de 34 días | confirmada | Título de finerd.ai y ficha [V]; 34 días en A1 y su escéptico [V]. |
| 39 | «Ninguna muestra la deuda en tiempo de vida» [V: fichas] | confirmada solo para las nueve | Fuera de ellas: **HourSpend** (App Store EE. UU., «Every expense in hours of life», «Installment tracker with interest shown in work hours», sin calificaciones visibles) [V]. Time Debt Calculator, Dollars to Time, Work Worth [R]. |
| 40 | «El plan para salir de deudas… Monarch muestra el mínimo de la tarjeta… funciones de segunda fila» [V] | **refutada a medias** | Monarch: «The Debt Pay Down screen…», «Debt paydown charts», metas «Pay Down» (notas de versión en la ficha) [V]. YNAB: «We'll calculate how much interest and time you'll save for every extra dollar» [V ynab.com/features]. «Segunda fila» es [I], no [V]. |
| 41 | «Ninguna funciona sin cuenta y sin servidor» [V: fichas] | probable, pero es [I] | Que las nueve piden cuenta sale de lo que es cada producto, no de una frase de la ficha. Y no es exclusivo: `2026-09-28/6-apps-y-precios.md` encontró Diquis y EZer sin cuenta, y Monefy sin servidor propio. Homecoming tiene servidor para el respaldo cifrado opcional (6j). |
| 42 | «En ninguna ficha vi logros» | confirmada, con matiz | YNAB tiene «Share Your Progress… celebrate your win» en la ficha [V]. La usuaria de Monarch que pide «little challenges, or rewards» dice que otras apps, Mint entre ellas, ya lo hacían [V, reseña del 10 mar 2024]. |
| 43 | Patrón 8: «suscripción paga» como rasgo común | **refutada** | Revolut, Monzo, N26 y Fintonic dicen «Free», «Kostenlos» o «Gratis» en la ficha. Fintonic gana cobrándole a los prestamistas [V]. Pagan: YNAB, Copilot, Monarch, Emma (con versión gratis) y finerd. |
| 44 | Oportunidad 6: «Etiqueta de accesibilidad completa y cumplida» | **no aplica tal cual** | Homecoming es PWA, sin ficha en la App Store; no puede tener esa etiqueta, salvo con la opción G de `6-apps-y-precios.md` (envoltorio nativo) [I]. Probar texto grande, contraste y movimiento sí vale. |
| 45 | Fuentes: reseñas de Play «sin filtrar» | **refutada** | Play muestra las que elige como relevantes, y cambian por país: la reseña de Emma «only 1 is for your budget» sale en la tienda UK y no en la de EE. UU. [V] |
| 46 | Tabla final: Movimiento 5 (YNAB, Copilot), Accesibilidad 5 y Oscuro 5 (Revolut) sin «?» | inconsistente con su regla | D3 dice que «?» es «sin captura vista». No vio el movimiento de nadie y lo de Revolut es autodeclarado. Además pone 2 a apps con etiqueta vacía, pero en «Lo que no sé» admite que vacía no quiere decir mala. [I] |
| 47 | Imágenes: 3 recortes ≤16 KB con fuente | confirmada | `eu-finerd-1.jpg` 15.456 B (300×378, recorte de 839×1267), `eu-finerd-2.jpg` 10.825 B (300×288, de 1000×1000), `eu-fintonic-1.jpg` 7.333 B (220×230, de 1072×928). Las tres URL de origen responden 200. Cumple la regla. [V ls -l] |
| 48 | Reglas de forma | cumple, con detalle | Sin tuteo; casi no usa el «vos» (habla de Wilmer en tercera persona). Palabras en inglés fuera de cita: «widgets», «superapp», «spotlights», «trailer», «Feed». No copia textos de finerd a Homecoming: las citas van marcadas. «No comprobado en iPhone» está donde toca (44 px). |

## Lo que faltó

- **Decir el país de cada nota de Play**, o dar la del país de cada app. Sin eso, la columna engaña.
- **Fechar las reseñas** que sostienen notas (2017, 2019, 2020). El informe lo admite en general en «Cómo llegué aquí», pero no en las tablas.
- **Contrastar la etiqueta de YNAB con su declaración.** Era el mejor ejemplo de por qué la etiqueta no es «firme».
- **Monarch «Debt Pay Down»** y la frase de YNAB sobre interés y tiempo ahorrados: son lo más parecido al plan de Homecoming entre las nueve.
- **Apps chicas de «horas de vida»** (HourSpend y otras). Wilmer y otros informes (`capturas-wilmer/D-interfaz.md`: «lo que nadie más hace») parten de que nadie lo hace.
- **Cruce con `2026-09-28/`**: Diquis, EZer y Monefy (sin cuenta o sin servidor) y `3-enganche.md`, que dice que la evidencia fuerte es de recordatorios y de ver el progreso, no de logros. D3 arma una «oportunidad» con una sola reseña.
- **Que Homecoming es PWA** al proponer la etiqueta, y que tiene un servidor opcional para el respaldo (6j) al decir «sin servidor».
- **Corregir el resto del informe** después de cambiar la fila de finerd: hoy se contradice en tres lugares.
- Un dato útil que D3 tenía a mano y no usó: YNAB dice que en **iOS 26** se puede pedir el saldo de una categoría por Siri y Atajos (rediseño del 15 sep 2025) [V]. Es de una app nativa; para una PWA no aplica igual [I]. Le sirve a la parte A (iPhone).

## Correcciones concretas

Texto exacto que hoy está en `D3-europa-internacional.md` (aparece una sola vez; lo revisé con grep) → texto propuesto.

1. «Lo esencial», viñeta 1.
   - Dice: `Solo vi imágenes de **finerd** (desde finerd.ai) y de **Fintonic** (desde fintonic.com).`
   - Que diga: `Solo vi imágenes de **finerd** (desde finerd.ai y, el 6 oct, 4 capturas de la App Store que mandó Wilmer) y de **Fintonic** (un gráfico de marketing sobre una foto, no una captura de la app).`
2. «Lo esencial», viñeta 2.
   - Dice: `El dato más firme que encontré es la **etiqueta de accesibilidad de la App Store** [V].`
   - Que diga: `El dato más parejo para comparar es la **etiqueta de accesibilidad de la App Store** [V]. Ojo: es voluntaria y la llena el desarrollador, sin prueba de Apple [V Apple]; la de YNAB no calza con su propia declaración.`
3. «Lo esencial», viñeta 3.
   - Dice: `- **YNAB es la más honesta en accesibilidad**: su declaración dice que sus apps **no llegan al 200 % de texto** (XXXL en iOS, 150 % en Android) [V].`
   - Que diga: `- **YNAB admite por escrito** que sus apps **no llegan al 200 % de texto** (XXXL en iOS, unos 135 %; 150 % en Android; declaración del 24 jun 2025) [V]. Aun así marca «Larger Text», que Apple reserva para 200 % o el máximo del sistema [V Apple · I la contradicción].`
4. «Lo esencial», viñeta 4.
   - Dice: `- Patrón de inicio en 2026: **número grande arriba con etiqueta chiquita, y debajo tarjetas que el usuario ordena** (Revolut 10, Monzo «Edit layout», Monarch arrastrar y soltar, YNAB pestaña Home) [V/R].`
   - Que diga: `- Patrón de inicio (2023 a 2026): **tarjetas que el usuario ordena** (Revolut 10, oct. 2023 [R]; Monzo «Edit layout» [R, fecha NV]; Monarch «Customize your dashboard» [V ficha]). YNAB Home es fijo [V]. El «número grande con etiqueta chica» solo lo vi en la imagen de finerd.ai; en sus capturas de la App Store, rótulo y cifra van del mismo tamaño [V].`
5. «Lo esencial», viñeta de Fintonic.
   - Dice: `Su número grande (FinScore «700 de 900») en verde sobre blanco mide ~2,4:1 en su imagen de marketing [I].`
   - Que diga: `En su web, el «700» verde de un gráfico de marketing (no una captura de la app) mide 2,4:1 sobre blanco [I medición].`
6. «Lo esencial», última viñeta.
   - Dice: `- **Ninguna** muestra la deuda en tiempo de vida, ninguna pone el plan para salir de deudas en el centro y ninguna funciona sin cuenta y sin servidor [V: fichas].`
   - Que diga: `- De estas nueve, **ninguna** muestra la deuda en horas de trabajo [V fichas]; fuera de ellas sí hay apps chicas que lo hacen (HourSpend: «Every expense in hours of life») [V App Store]. Monarch tiene una pantalla «Debt Pay Down» y YNAB un planificador de préstamos [V], pero en ninguna es la pantalla principal [I]. Las nueve piden cuenta [I]; otras no (Diquis, EZer, Monefy: ver 2026-09-28/6-apps-y-precios.md).`
7. Debajo de la tabla de tiendas.
   - Dice: `Todo [V], de las fichas.`
   - Que diga: `Todo [V], de las fichas. Ojo: la nota de Google Play cambia por país; el número de reseñas no. Las de esta tabla son de la tienda del Reino Unido. En su país: N26 4,2 (Alemania), Fintonic 3,6 (España). En EE. UU.: Monzo 4,1, N26 3,3, Fintonic 4,1.`
8. Fila de Monarch.
   - Dice: `| Monarch | 4,9 · 113 mil (US) | 500 mil+ (no leí la nota) | No |`
   - Que diga: `| Monarch | 4,9 · 113 mil (US) | 4,8 · 25,6 mil · 500 mil+ (US) | No |`
9. Fila de finerd en la tabla de tiendas.
   - Dice: `| finerd | 5,0 · 1 (US) | 3,0 · 43 · 500+ | No |`
   - Que diga: `| finerd | 5,0 · 1 (US); 3,6 · 71 (Ucrania, su base) | 3,0 · 43 · 500+ | No |`
10. Copilot en Play.
    - Dice: `Copilot no tiene ficha en Play (búsqueda sin resultado) [V].`
    - Que diga: `Copilot no tiene ficha en Play: su ficha de Apple dice «Web, iOS, macOS, and iPadOS» y una búsqueda en Play no la encuentra [V].`
11. N26, reseñas.
    - Dice: `| Reseñas de la interfaz | Play 3,6: la más baja de las grandes. | [V] |`
    - Que diga: `| Reseñas de la interfaz | Play: 3,6 en el Reino Unido, 4,2 en Alemania, 3,3 en EE. UU.; depende del país. | [V] |`
12. Revolut, claridad: al final de la celda, antes de `| [V] reseñas App Store UK |`, agregar ` (la primera es de nov. 2020, antes de Revolut 10; la segunda, de ago. 2025)`.
13. Fintonic, claridad.
    - Dice: `| Claridad | Reseña: «al principio es un poco lío». | [V] App Store ES |`
    - Que diga: `| Claridad | Reseña de 2017: «al principio es un poco lío». Muy vieja para juzgar la app de hoy. | [V] App Store ES |`
14. Monzo, números.
    - Dice: `| Números | Ficha: «Numbers are kind of our thing» (usa cifras como titulares). | [V] |`
    - Que diga: `| Números | No visto. La ficha dice «Numbers are kind of our thing», pero habla de cifras de la empresa, no de la app. | [NV] |`
15. YNAB, accesibilidad: al final de la celda que termina en `las apps no llegan al 200 %** (XXXL en iOS, 150 % en Android). | [V] |`, antes de `| [V] |`, agregar ` La etiqueta igual marca «Larger Text», que Apple reserva para 200 % o el máximo del sistema; XXXL es 23 pt contra 17 pt (135 %) [V Apple · I la contradicción].`
16. finerd, jerarquía (texto que propone `capturas-wilmer/D-interfaz.md` §7).
    - Dice: `| Jerarquía | Etiqueta gris chica arriba, número grande blanco debajo, en cada tarjeta. | [V] |`
    - Que diga: `| Jerarquía | Web: etiqueta chica arriba y número grande. Tienda: rótulo gris y cifra blanca del mismo tamaño, lado a lado; manda el color. | [V] |`
17. finerd, reseñas.
    - Dice: `| Reseñas de la interfaz | Muy pocas reseñas para concluir. | [V] |`
    - Que diga: `| Reseñas de la interfaz | 71 calificaciones en la App Store de Ucrania (3,6) y 43 en Play (3,0), casi todas de usuarios de Saldo (ver A1). Ninguna habla de la interfaz en detalle. | [V] |`
18. Tabla final.
    - `| Revolut | 3 | 2 | 3? | ? | 3 | 5 | 5 | 2 |` → `| Revolut | 3 | 2 | 3? | ? | 3 | 5? | 5? | 2 |`
    - `| YNAB | 4 | 3 | 4 | 5 | 5 | 5 | 5 | 4 |` → `| YNAB | 4 | 3 | 4 | 5? | 5 | 4 | 5 | 4 |`
    - `| Copilot | 4? | 4? | 4? | 5 | 4 | 2 | 4? | 4 |` → `| Copilot | 4? | 4? | 4? | 5? | 4 | ? | 4? | 4 |`
    - `| N26 | 3 | 3 | 3? | 3? | 3 | 2 | 4? | 3 | reseña «überladen»; Play 3,6 |` → `| N26 | 3 | 3 | 3? | 3? | 3 | ? | 4? | 3 | reseña «überladen» (2024); Play 3,6 RU, 4,2 DE |`
    - `| Emma | 3 | 2 | 2 | ? | 3 | 2 | 4? | 2 |` → `| Emma | 3 | 2 | 2 | ? | 3 | ? | 4? | 2 |`
19. Debajo de la tabla final.
    - Dice: `La accesibilidad pesa la etiqueta oficial más que lo que dicen las empresas en su web.`
    - Que diga: `La accesibilidad pesa la etiqueta de la App Store (voluntaria, la llena el desarrollador) y las quejas de las reseñas. Una etiqueta vacía cuenta como «?», no como mala nota.`
20. Patrón 1.
    - Dice: `1. **Número grande, etiqueta chica.** Cada tarjeta: palabra gris arriba, cifra grande debajo (finerd, Fintonic, Monzo, Revolut). [V/R]`
    - Que diga: `1. **Número grande, etiqueta chica.** Visto en la imagen de finerd.ai y en un gráfico de marketing de Fintonic [V]; Monzo y Revolut, solo [R]. Las capturas de la App Store de finerd no lo usan: rótulo y cifra del mismo tamaño [V].`
21. Patrón 8.
    - Dice: `8. **Conectar el banco e IA para categorizar**, y suscripción paga.`
    - Que diga: `8. **Conectar el banco e IA para categorizar**. Cobran suscripción YNAB, Copilot, Monarch, Emma y finerd; Revolut, Monzo, N26 y Fintonic son gratis en la ficha (planes aparte o préstamos).`
22. Oportunidad 1.
    - Dice: `1. **Deuda en horas de vida.** Ninguna traduce un monto a tiempo de trabajo. [V: no aparece en ninguna ficha]`
    - Que diga: `1. **Deuda en horas de vida.** Ninguna de estas nueve traduce un monto a tiempo de trabajo [V fichas]. No es una idea única: HourSpend (App Store EE. UU.) dice «Every expense in hours of life» y muestra en horas el interés de las cuotas [V]; hay otras calculadoras así [R]. Son chicas y no arman un plan de pago [I].`
23. Oportunidad 2.
    - Dice: `2. **El plan para salir de deudas como pantalla principal.** YNAB tiene un simulador de préstamo y Monarch muestra el mínimo de la tarjeta, pero son funciones de segunda fila. [V]`
    - Que diga: `2. **El plan para salir de deudas como pantalla principal.** YNAB calcula cuánto interés y tiempo ahorrás con cada dólar extra, y Monarch tiene una pantalla «Debt Pay Down» con gráficos y metas [V]. En ninguna es la pantalla principal [I].`
24. Oportunidad 3.
    - Dice: `3. **Sin cuenta, sin servidor, sin banco.** Todas piden cuenta o conectar bancos;`
    - Que diga: `3. **Sin cuenta, sin banco.** Las nueve piden cuenta o conectar bancos [I]; fuera de ellas, Diquis, EZer y Monefy no piden cuenta (2026-09-28/6-apps-y-precios.md). Homecoming usa servidor solo para el respaldo cifrado opcional (6j);`
25. Oportunidad 5.
    - Dice: `Una usuaria de Monarch los pide [V].`
    - Que diga: `Una usuaria de Monarch los pide y cuenta que Mint ya lo hacía [V]; YNAB tiene «Share Your Progress» para celebrar el patrimonio [V]. Una reseña no prueba que la gente lo quiera: 2026-09-28/3-enganche.md dice que lo que más sirve es recordar y ver el progreso.`
26. Oportunidad 6.
    - Dice: `6. **Etiqueta de accesibilidad completa y cumplida.**`
    - Que diga: `6. **Accesibilidad probada y dicha en palabras simples** (la etiqueta de la App Store no aplica: Homecoming es PWA y no tiene ficha).`
27. Fuentes evaluadas.
    - Dice: `| Fichas Google Play (7 apps + finerd) | Nota, descargas, reseñas | Reseñas sin filtrar, pocas visibles |`
    - Que diga: `| Fichas Google Play (7 apps + finerd) | Nota, descargas, reseñas | Reseñas que elige Google; la nota y las reseñas cambian por país (aquí, Reino Unido) |`
28. YNAB, frase de la reseña del iPad.
    - Dice: `una reseña vieja del iPad decía «way too kiddy»`
    - Que diga: `una reseña del iPad de 2019 se titulaba «way to kiddy» [sic]`

## Fuentes evaluadas

| Fuente | Qué es · quién | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| Fichas de la App Store de las 8 apps (UK, DE, ES, US) | Apple publica; texto, notas y etiqueta del desarrollador; reseñas destacadas por Apple | Marketing; Apple elige las reseñas; etiqueta autodeclarada | Sí | Sí, bajadas hoy con curl |
| Fichas de finerd en la App Store (US, UA, CR) | Las bajó otro agente el 5 oct (`finerd-src/appstore.html`, `as-ua.html`, `as-cr.html`) | Marketing | Sí | Las leí del disco, no las volví a bajar |
| Fichas de Google Play de las 8 apps, por país (gl=gb, us, de, es, cr, mx, ua) | Google; nota, descargas, reseñas | Google elige las reseñas visibles; nota por país | Sí | Sí, hoy |
| Búsqueda en Google Play «copilot money budget» | Google | El orden lo decide Google | Sí | Sí |
| developer.apple.com: «Overview of Accessibility Nutrition Labels» y «Larger Text evaluation criteria» | Apple, ayuda de App Store Connect | Apple promueve su sistema; es la regla oficial | Sí | Sí |
| developer.apple.com: Human Interface Guidelines, Typography (JSON) | Apple | Ninguno relevante | Sí | Sí |
| developer.apple.com/design/awards/2024 | Apple, finalistas y ganadores | Premia lo que usa sus tecnologías | Sí | Sí |
| ynab.com: accessibility, whats-new (páginas 1 y 3), the-great-ynab-remodel, features, página principal | YNAB | Marketing; la declaración admite fallas | Sí | Sí, hoy |
| Imágenes de finerd.ai (`product/mobile.png`, `shared/feature-debts-tracking.png`) y fintonic.com (`finscore-section.png`) | Marketing de cada empresa, datos de ejemplo | Marketing; no son la app real | Sí, de la empresa | Comprobé que las URL responden 200; medí sobre las copias que bajó D3 |
| App Store: HourSpend | Ficha del desarrollador (Gencay ALLA) | Marketing propio; app chica, sin calificaciones | Sí | Sí |
| App Store: Time Debt Calculator | Ficha | — | Sí | No: la página llegó vacía dos veces; solo [R] |
| Resúmenes del buscador: Revolut 10 (revolut.com/news, crowdfundinsider, financemagnates), Monzo «Edit layout» (blog y ayuda de Monzo), Monzo alto contraste (community.monzo.com), YNAB «plan» (GitHub toolkit-for-ynab, Reddit citado), apps de horas (Dollars to Time, Work Worth) | Varios | Notas de prensa y comunidad | Algunas sí, sin abrir | Solo resumen [R] |
| Informes internos: A1 y su escéptico, `capturas-wilmer/D-interfaz.md`, `2026-09-28/6-apps-y-precios.md`, `2026-09-28/3-enganche.md` | Otros agentes de este proyecto | Pueden tener los mismos sesgos que D3 | No | Sí |

## Hosts bloqueados

- `monzo.com` (connect_rejected por el proxy).
- `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` (capturas de las tiendas; connect_rejected). Confirma lo que dice D3.
- No usé WebFetch. No intenté rodear ningún bloqueo.
- `apps.apple.com` respondió vacío para Time Debt Calculator: no parece bloqueo, pero no lo pude leer.

## Lo que no sé

- Cómo se ven hoy Revolut, Monzo, N26, Emma, YNAB, Copilot y Monarch: tampoco vi capturas. No comprobado en iPhone.
- Si YNAB llega hoy a 200 % en iOS: su declaración es de jun 2025 y la app cambió después. La contradicción con la etiqueta es con lo que ellos mismos escriben.
- Por qué el promedio de Play cambia tanto por país (¿reseñas por país, por idioma, por aparato?). Solo vi que cambia.
- La fecha del rediseño del inicio de Monzo.
- Si alguna de las nueve tiene logros adentro: solo leí fichas.
- Cuánta gente usa HourSpend y las otras apps de horas. La ficha no muestra calificaciones.

## Cómo llegué aquí

- **Supuestos:** que «refutar» es abrir yo las mismas fuentes, no leer los archivos que bajó D3. Bajé de nuevo las ocho fichas de Apple, las de Play y las páginas de YNAB. Solo usé copias de D3 para medir imágenes que ya sé que vienen de URL que responden.
- **Qué pesé más:** lo que puede cambiar una decisión de Wilmer. Por ejemplo, creer que «horas de vida» o «plan de deuda» son únicos, o que la etiqueta de Apple sirve como prueba de accesibilidad. Pesé menos las citas: casi todas estaban bien.
- **Dudas:** lo de YNAB y «Larger Text» es una inferencia. Las dos fuentes son primarias, pero Apple podría aceptar la etiqueta si la mayoría de las tareas crecen bien. «Unos 135 %» es para el texto Body según la tabla de Apple; otros estilos crecen distinto.
- **Sesgos:** como escéptico, busqué lo que falla. Puede que haya sido duro con detalles chicos (el «way to kiddy», el método de Copilot). También me pudo influir querer que Homecoming no se crea única. HourSpend existe, pero es chica y no arma un plan de pago.
- **Skills:** revisé la lista. Ninguno aplicaba: el encargo pide un archivo .md en el repositorio, escrito con Write, y no una página ni un documento. No pasé el veredicto por `revisor-entrega`: eso queda para el cierre del workflow.
