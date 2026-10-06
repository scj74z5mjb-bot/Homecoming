# Escéptico · «Vanguardia 5 · Sistemas de diseño de fintechs y bancos»

Fecha: 2026-10-06. Reviso `vanguardia/5-sistemas-diseno.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**Cómo lo revisé.** Bajé yo mismo de `registry.npmjs.org` los mismos paquetes que cita (Wise 8.26.0, 14.29.4, 46.165.2, 2.14.1; Revolut 14.16.2 y 15.0.0) y además versiones viejas para comprobar fechas (Wise 0.0.3 de 2020, 1.2.0 de 2021 y una búsqueda por versiones; Revolut 4.0.0 de 2019 y 11.7.0 de 2021). Leí las copias de Andes en `raw.githubusercontent.com` y la página de CocoaPods. Bajé 9 fichas de la App Store. Leí 5 páginas de las guías de Apple (HIG) en `developer.apple.com`. Comparé la copia v7.55 con `app/` v7.51 línea por línea. Recalculé todos los contrastes. **El buscador ya estaba en su tope** (200 de 200 búsquedas de la sesión): ningún dato [R] se pudo revisar. **Nada comprobado en iPhone ni en el visor de claude.ai.**

---

## En corto

- **Lo que leyó del código está bien.** Versiones, colores, tamaños, tiempos, el componente `Balance`, la regla de Andes que tumba la app: todo calza [V]. Los contrastes, también (mis cálculos dan lo mismo).
- **Una fecha corrida:** el paquete de tokens de Wise 8.26.0 es del 19 de junio de 2026, no del 5 de octubre.
- **Lo flojo son las comparaciones con Homecoming:**
  1. Mezcla dos versiones. Los 17 px y los tokens de letra son del prototipo v7.55 (scratchpad, no git); en `app/` v7.51 no existen. Y el «cuerpo de 15 px» que le pone a v7.55 está mal: ahí el cuerpo también va a 17 px.
  2. Cita mal a D-interfaz. «Lo propio, chiquito» habla de las horas a 17 px, no de la cifra. D-interfaz pone la cifra de Homecoming **por encima**.
  3. Compara contra kits **web** (Wise 14 px, Revolut 16 px) y no contra Apple. En iPhone, Apple usa 17 pt de cuerpo y 34 pt de título grande [V]. Homecoming ya está ahí.
  4. «Reducir movimiento»: cuenta reglas, no calidad. Wise no apaga la hoja: la cambia por un fundido, como pide Apple. Homecoming apaga todo, fundidos incluidos.
- **La tabla de «moda» rompe su propia regla de 3 años:** el verde lima y la letra propia de Wise están en su código desde finales de 2022 [V]. El negro puro de Revolut parece ser el oscuro del iPhone [I].
- **Faltó Coinbase:** publica su sistema al día (2 oct 2026), con piezas para teléfono, un número que rueda y fundido al reducir movimiento [V]. Es la referencia más actual que se puede leer.
- **Faltó el tamaño de letra del iPhone.** Homecoming fija 16 px en la raíz y probablemente no sigue el «Tamaño del texto» del teléfono [V CSS · I efecto · no comprobado en iPhone].
- **Las 12 marcas de resumen siguen [R].** Bien marcadas; no deben pesar en conclusiones.
- **Sin imágenes.** Coincide con lo que dice el informe: no hay `van-sistemas-*` en `imagenes/`.

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Wise: `neptune-tokens` 8.26.0 «(5 oct 2026)», `neptune-css` 14.29.4, `components` 46.165.2, `formatting` 2.14.1; usuario `npn_ci_wise`; licencias | Confirmada, con **fecha corrida** | 8.26.0 salió el **19 jun 2026**. El 5 oct es la fecha de la última versión «experimental» del paquete (`0.0.0-experimental-a718278`) [V registro npm]. Licencias UNLICENSED, MIT, Apache-2.0, Apache-2.0 y el usuario calzan [V]. |
| 2 | Tokens de Wise «desde junio de 2020» | Confirmada | Creado el 3 jun 2020 [V]. |
| 3 | Revolut 14.16.2 (24 feb 2025, Apache-2.0); 15.0.0 del día siguiente, «Public shim…», vacía; paquete desde feb 2019 | Confirmada | 15.0.0: 7 archivos, 3,4 kB [V]. Creado el 7 feb 2019 [V]. |
| 4 | Andes: AndesUI 3.169.0 en CocoaPods, MIT, «By Mercado Libre»; copias 3.24.0 (iOS) y 2.12.0 (Android) | Confirmada | CocoaPods y `AndesUI.podspec`, `gradle.properties` de las copias [V]. El repositorio oficial (`melisource/fury_andesui-ios`) da 404: es cerrado [V]. |
| 5 | Andes es «el lenguaje de diseño de Mercado Libre» **y de Mercado Pago** [V CocoaPods] | Confirmada a medias | CocoaPods dice «the design language used at Mercado Libre» [V]. Lo de Mercado Pago no sale de ahí; sale de los colores del código [I]. |
| 6 | Wise letra: Inter + Wise Sans; escala 12–32 de 2 en 2; títulos 30/26/22/18/14; cuerpo 14 px al 155 %; número 40 px semibold 110 % | Confirmada | `tokens.css`, `neptune.css`, `.np-text-display-number` en `main.css` [V]. Detalles: el título «grupo» es medium (500), no semibold; el apretado va de −0,006 a −0,021 em. **Faltó:** Wise tiene tres tamaños «display» en Wise Sans de 40, 52 y 64 px [V]. Los 40 px son el estilo de número, no el techo. |
| 7 | Wise color: `#0e0f0c`, `#163300`, `#9fe870`; rojo `#cb272f` / `#ffa8ad`; fondo `#121511`, tarjeta `#1e211d`; cita «a higher risk of deprecation»; 5 sentimientos; 13 temas | Confirmada | Temas `personal` y `personal--dark`, README línea 65, carpetas `sentiment/*/light|dark/base|elevated`, 13 carpetas de temas [V]. |
| 8 | Wise movimiento: 0,15 / 0,35 / 0,2 s / 350 ms; cifra con zoom y fundido de 0,3 s; achique de 0,4 s | Confirmada | `AnimatedNumber.tsx` (zoom 0,01→1, 0,3 s) y `ExpressiveMoneyInput.css` (0,4 s) [V]. |
| 9 | «Con reducir movimiento, esas animaciones duran 0 s o se apagan»; tabla: «reducido = 0» | **Refutada en parte** | La hoja de abajo **no se apaga**: con «reducir movimiento» cambia el deslizamiento por un **fundido de 300 ms**; el cargador cambia a una animación por pasos [V `main.css`, reglas de `.np-bottom-sheet-v2-content` y `.tw-loader`]. Solo la cifra va a 0 s. De las 7 apariciones, 2 son `no-preference` (animar solo si no pidió reducir). Apple pide justo eso: «Replacing transitions in x-, y-, and z-axes with fades» [V HIG, Accessibility]. |
| 10 | `formatMoney(1234.56,'EUR')` → «1,234.56 EUR»; sin decimales si es redondo; `alwaysShowDecimals`; lista sin decimales; el colón no está | Confirmada | README y `formatting.modern.js` [V]. Detalle: HUF es el **forinto** húngaro, no «florín». |
| 11 | El CSS de Wise no usa `tabular-nums` | Confirmada | 0 en `neptune.css` y 0 en el CSS y el JS de `components` [V]. |
| 12 | Botón de Wise de 48 px [I] | Plausible | Relleno 12 px arriba y abajo en el grande [V `Button.css`]. El alto final no lo medí. |
| 13 | Fichas de Wise: EE. UU. 4,6 con 111 mil; Reino Unido 4,8 con 169 mil; sin etiqueta de accesibilidad | Confirmada | 111.395 y 168.857; «not yet indicated» en las dos [V]. |
| 14 | Revolut letra: Inter; Aeonik Pro solo mercadeo; escala 56/44, 32/24/20, 16/14/12/11, 16/14/12 | Confirmada | `styles.css`: `--rui-font-brand: 'Inter'`, `--rui-font-marketing: 'Aeonik Pro'` (archivo «Black-Capitalised»), `--rui-font-size-*` [V]. |
| 15 | Revolut color: blanco y `#191c1f`; oscuro `#000`, elevado `#111112`; 8 acentos extra, uno «invest»; «No sé si el usuario los elige» | Confirmada, con algo que faltó | Valores [V]. **Faltó:** el kit trae `ThemeModePicker` (claro, oscuro, sistema) y `BackgroundPicker` (fondos de noche teñidos: azul, verde, morado, «holo»…) [V]. Los acentos no están en esos selectores; «por sección» queda como [I] razonable. Si la app muestra los selectores: [NV]. |
| 16 | Rojo de Revolut: «danger» 4,2:1, «red» 3,5:1; modo accesible: rojo `#e91f0c` 4,5:1, gris `#505a63` 7,0:1 (antes 4,9) | Números confirmados; **lectura incompleta** | Mis cálculos: 4,24 · 3,51 · 4,50 · 7,04 · 4,87 [I]. Pero el modo accesible cambia «red», **no «danger»**: el rojo de error sigue en 4,2:1 [V `styles.css`]. La tabla «4,2:1 (modo accesible 4,5:1)» mezcla dos colores. **Faltó lo más grande:** el modo accesible sube el grosor de toda la letra (cuerpo 400→500, títulos 800) [V]. De noche el rojo de Revolut sí pasa: 5,8:1 y 6,2:1 sobre negro [I]. |
| 17 | Revolut tiempos 100/200/300/450/900 ms; curva `(0.15, 0.5, 0.5, 1)`; avisos que rebotan | Confirmada | `--rui-duration-*`, `--rui-easing-default`, `--rui-easing-toast` con 1,65 [V]. Hay además 1500 ms para el esqueleto de carga. |
| 18 | Revolut: «En el CSS no hay `prefers-reduced-motion`» | Confirmada, y más fuerte | Tampoco en el JS: 0 apariciones de `reducedMotion`, `useReducedMotion` o `ReduceMotion` en todo el paquete [V]. |
| 19 | `Balance`: decimales chicos; anima solo lo que cambió; parpadeo de 1 s a acento o rosado; `Hideable` difumina; `FitText` achica | Confirmada | `Balance.js` (decimales en estilo H5) y `BlinkingText.js` (1000 ms, `Token.color.pink`) [V]. Detalle: animar es opcional (`animateChanges` viene apagado). |
| 20 | Botones de Revolut de 52, 40 y 30 px | Confirmada | `--rui-size-button-md/sm/xs`: 3,25 / 2,5 / 1,875 rem [V]. |
| 21 | `RewardSticker`: 289 × 362, «foto» de fondo, degradado oscuro abajo | Confirmada; «foto» es [I] | El código acepta cualquier imagen [V]. **Faltó:** el kit también trae `Sticker`, `Story` y `StorySwitcher` con barra de tiempo: historias como las de Instagram, con stickers [V componentes]. Le toca al pedido de Wilmer («como Instagram») [I]. |
| 22 | Andes: letra del sistema; títulos «semibold»; «interlineado 1,25»; título solo en color principal o blanco, si no la app se cae con «You must use an allowed color» | Confirmada en lo grueso | `AndesStyleSheetDefault.swift`: `UIFont.systemFont`, `fatalError(...)` [V]. Detalles: lo «semibold» en el código es `boldSystemFont`; `lineSpacing: 1.25` en iOS son puntos extra entre líneas, no 125 % [I]. Los tamaños 32/28/24/20/18 y 18/16/14/12 no los pude ver (el archivo de tamaños no salió en el listado) [NV]. |
| 23 | Andes: verde `#00A650` 3,2:1, naranja `#FF7733`, rojo `#F23D4F` 3,8:1 | Confirmada | `AndesColor.swift` (`green500`, `orange500`, `red500`) [V]; 3,20 y 3,78 [I]. El naranja da 2,65:1 [I]. |
| 24 | Avisos de Andes de 3, 6 o 10 s | Confirmada | `AndesSnackbarDuration.swift` [V]. |
| 25 | Fichas: Cash App 4,8 con 8,7 M; Robinhood 4,3 con 4,9 M y 6 funciones; Chime 4,8 con 1,6 M; Itaú 4,7 con 3,2 M; Nubank 4,8 con 1,6 M; Monzo 4,9 con 359 mil; las demás sin etiqueta | Confirmada | Fichas del 6 oct [V]. Robinhood: VoiceOver, Larger Text, Dark Interface, Differentiate Without Color Alone, Sufficient Contrast, Reduced Motion. |
| 26 | BBVA México: 4,8 con 5,1 M | No pude verificar | No di con el número de la app; `itunes.apple.com` y el RSS de Apple dan 403. |
| 27 | «3 de 15 fichas declaran funciones: Revolut, Robinhood y Mercado Pago» | Confirmada con lo bajado | Fichas [V] + D3 y D4. Con Coinbase (faltó) serían 4 de 16: declara VoiceOver, Control por voz, texto más grande, interfaz oscura y no solo color [V ficha EE. UU., 4,7 con 1,8 M]. |
| 28 | Cash App: 57 millones de usuarios en 2024 (Wikipedia) | Confirmada | `num_users` en Wikipedia [V secundaria]. |
| 29 | Todo lo [R] de la sección 2 (Nu Sans en marzo 2026 con Blackletra, 32 variantes; principios de Monzo; Evergreen con BUCK; COLLINS y Capsule Sans; JKR y Saans; 90 ingenieros de Rappi; «Fare»; Vasava; BBVA 2018; Flame 2020) | No pude verificar | Buscador agotado; `monzo.com`, `www.chime.com` y `newsroom.aboutrobinhood.com` bloqueados también por WebFetch. Están bien marcados [R]. |
| 30 | «Tokens de la copia v7.55 idénticos a los de `app/` v7.51» | **Confirmada para colores, refutada para letra** | Líneas 17–40 iguales [V diff]. Pero `--t-rotulo/--t-lectura/--t-titulo` (14/17/22 px) **solo existen en la copia** (línea 398, «letra B» de 6l); en `app/` v7.51 hay 0 [V]. `tabular-nums`: 12 en la copia, 9 en `app/`. «Reducir movimiento»: 15 y 11 [V]. La copia vive en el scratchpad, no en git. |
| 31 | Homecoming: «`--t-lectura` 17 px y cuerpo de 15 px»; tabla: «17 px lectura, 15 px cuerpo» | **Refutada** | En v7.55 la regla de la línea 400 pone `.body`, `.lead`, `.focus-body`, filas, botones, campos y casi todo lo que se lee en 17 px; los `.9375rem` (15 px) de antes quedan pisados [V]. 15 px es de `app/` v7.51, donde no hay 17 px. |
| 32 | Contrastes de Homecoming (texto 12,6/13,6; gris 6,2/10,1; tenue 5,3/7,9; botón 6,5/8,2; rojo 5,8/6,3; botón rojo de noche 2,4) | Confirmada | Mis cálculos dan lo mismo [I]. Ojo: el rojo de noche sobre la tarjeta (`#272E3D`) baja a 5,6:1; igual pasa. |
| 33 | «Unos 30 tokens» y tokens de arte; «ninguno de los tres sistemas tiene algo así para ilustraciones» | Confirmada | 30 tokens [V]. 0 tokens de «illustration» en Wise y Revolut [V]; Andes [NV]. |
| 34 | Botón principal de Homecoming de 50 px | Confirmada como mínimo | `min-height:50px` [V]. En v7.55 la letra del botón sube a 17 px: 14 + 14 + 17 × 1,4 ≈ 52 px [I; no comprobado en iPhone]. |
| 35 | Animaciones de Homecoming de 0,26 a 0,45 s; carretes de 0,9 a 1,8 s | Incompleta | También hay de 0,5 a 0,85 s (barra 0,6; tarrito 0,5 a 0,85; sticker 0,7) y dos rebotan (curvas con 1,2 y 1,4) [V CSS]. Calza con «lo largo para festejar», pero la tabla no lo dice. |
| 36 | «Reducir movimiento: 7 reglas y 8 revisiones. Más que Revolut (0) y parejo con Wise (7)» | Números confirmados; **comparación refutada** | 7 `@media` y 8 `matchMedia` [V]. Pero una de las 7 apaga todo: `*{transition:none!important;animation:none!important}` (línea 239), fundidos incluidos [V]. Wise y Coinbase cambian el deslizamiento por un fundido; Apple pide eso [V]. Contar reglas no dice quién lo hace mejor. |
| 37 | «La cifra principal es más chica: ~34 px… D-interfaz ya lo dijo: «lo propio, chiquito»» | **Refutada como cita** | En D-interfaz §6, «Lo propio, chiquito» son **las horas a 17 px en Hoy**. El punto 1 del mismo veredicto pone a Homecoming **por encima** en «una cifra que manda» [V]. Además, 33,6 px es casi el «Large Title» de Apple: 34 pt en el tamaño por defecto [V HIG, Typography]. |
| 38 | Vanguardia: «Cuerpo de 14 a 16 px»; «Homecoming va más grande (17 px)» | **Refutada en el marco** | En iPhone, Apple fija 17 pt de cuerpo por defecto y 11 pt de mínimo [V HIG]. Los 14 px de Wise son de su kit web. Homecoming no «va más grande»: va en el estándar del iPhone. Cómo miden Wise y Revolut dentro de sus apps: [NV]. |
| 39 | Vanguardia: «Colores con nombre de uso… Revolut 2019, Wise 2020…» | **Refutada en parte** | Wise sí: su primera versión (jun 2020) ya traía `--color-text-primary` y `--color-text-negative` [V]. Revolut no: el kit de 2019 (4.0.0) nombraba por tono (`black`, `mediumGrey`, `lightGrey`) y no tenía oscuro [V]. En enero 2021 (11.7.0) ya tenía `foreground`, `background` y modo oscuro [V]. El patrón sí dura (5+ años); la fecha de Revolut es 2021. |
| 40 | «Lo esencial» 2 y §5.1: «[V Wise, Revolut, Andes]» para claro y oscuro, tiempos y botón | **Refutada para Andes** | La propia tabla del informe pone Andes: oscuro [NV], botón [NV], tiempos solo de avisos. De Andes solo están leídos colores, letra y la regla de títulos. |
| 41 | Moda: «Verde eléctrico de marca: Robinhood, Cash App, Wise» | **Refutada para Wise** | Con la regla del propio informe (3+ años): `#9fe870` está en los tokens de Wise desde el **21 nov 2022** (8.0.0) y el fondo `#121511` desde el 19 dic 2022 [V npm]. Robinhood y Cash App: [R]. |
| 42 | Moda: «Letra propia hecha a la medida» | **Refutada como «de este año»** | Wise Sans está en los tokens desde el **29 dic 2022** (8.2.2) [V]. Coinbase trae letras propias (Sans, Display, Text, Mono) en su sistema [V]. Es práctica de marca de años. La conclusión «a Homecoming no le hace falta» sí se sostiene. |
| 43 | Moda: «Negro puro de noche: Revolut» | No pude verificar; tiro a refutada [I] | Los colores de noche de Revolut son `#000`, `#1c1c1e`, rojo 255 69 58, verde 48 209 88, naranja 255 159 10 [V kit]. Calzan con los colores del sistema del iPhone que recuerdo [I de memoria; la página de color de Apple los da en imágenes que no pude leer]. Si es así, el negro puro es el oscuro de iOS desde 2019, no moda de 2024. |
| 44 | «Mercado Pago es la única de las 10 fichas de D4 que declara funciones» | Confirmada | D4 §6 [V]. |
| 45 | «No hay imágenes» | Confirmada | No hay archivos `van-sistemas-*` ni de Wise, Revolut o Andes en `imagenes/` [V]. |
| 46 | Reglas: voseo, frases cortas, citas cortas, «Fuentes evaluadas», «Hosts bloqueados», «Lo que no sé», «Cómo llegué aquí» | Confirmada | Voseo («vos decidís», «necesita tu visto bueno»); citas en inglés de una línea; secciones completas [V]. |

---

## Lo que faltó

1. **Coinbase Design System (CDS).** Público en npm desde el 30 sep 2025; la versión 9.29.0 es del **2 oct 2026**, con paquete para teléfono (React Native) [V]. Es el sistema de fintech más al día que se puede leer: lo de Revolut tiene año y medio y lo de Andes, años.
   - **Qué trae que le toca a Homecoming** [V código]: `RollingNumber`, un número que rueda cifra por cifra, con opción de cifras del mismo ancho, pulso de color al subir o bajar y un texto aparte para el lector de pantalla (así no lee las cifras girando). `Drawer` que, con «reducir movimiento», cambia el deslizamiento por un fundido. Piezas de `tour` y `coachmark` (recorrido), `stepper` y teclado numérico. Tiempos con nombre de 100 a 500 ms y 1000 ms para lo especial.
   - **Quién lo usa:** la app de Coinbase, 4,7 con 1,8 millones de calificaciones en EE. UU., 5 funciones de accesibilidad declaradas [V ficha].
   - **Ojo:** el paquete no trae licencia. Leer y citar números, no copiar.
   - **¿Le sirve?** Dura: carretes con texto para lector de pantalla y fundido al reducir movimiento. Homecoming ya tiene carretes, recorrido y hojas; esto dice cómo hacerlos más accesibles [I].
2. **Ant Design** (Ant Group, dueña de Alipay). `antd` desde 2015 y `antd-mobile` desde 2016, MIT, al día (sep 2026) [V npm]. Es el sistema abierto de fintech más viejo [I]. Es para pantallas de empresa: le sirve poco a Homecoming [I]. Al menos nombrarlo.
3. **La referencia que manda en un iPhone es Apple, no un kit web.** Cuerpo 17 pt, mínimo 11, título grande 34; dejar agrandar el texto al menos al 200 %; con «reducir movimiento», fundidos en vez de desplazamientos [V HIG: Typography y Accessibility]. El informe compara a Homecoming con Wise y Revolut en web y saca «por debajo» donde Homecoming está en el estándar.
4. **El tamaño de letra del iPhone.** Homecoming fija `html{font-size:16px}` y no usa `-apple-system-body` [V CSS]. En una PWA, eso probablemente ignora el «Tamaño del texto» que la persona eligió en Ajustes [I, **no comprobado en iPhone**]. Andes también usa tamaños fijos [V]. Robinhood y Coinbase declaran «texto más grande» [V]. Para gente mayor o que ve poco, esto pesa más que 34 contra 40 px.
5. **El modo accesible de Revolut engruesa la letra** (fila 16). Es la idea más barata del kit para el público de Homecoming [I].
6. **Historias con stickers en el kit de Revolut** (fila 21).
7. **Wise «PocketSurface»:** 8 superficies de color nuevas («pocket»), desde el 18 jun 2026 (8.25.0) [V]. Para qué las usa la app: [NV]. Es de este año: no se sabe si dura.
8. **Premios.** Wilmer pidió premios. El informe no dice si alguno de estos sistemas o apps ganó algo. El barrido 4 anota a N26 (UX Design Awards 2024, «IBAN Switch») y a Nubank (Fast Company 2026), los dos [R]. Faltó enlazarlo.
9. **«Cuánta gente lo usa»** falta en Andes/Mercado Pago, Rappi, Ualá, Nequi, Santander y N26 (algunos están en D3 y D4; bastaba citarlos).
10. **Qué Homecoming se comparó.** Decir arriba que es el prototipo v7.55 del enlace de prueba, no `app/` v7.51, y que la copia vive en el scratchpad, fuera de git. Wilmer no la puede abrir.

---

## Correcciones concretas (texto exacto a cambiar)

1. Línea 26: «`@transferwise/neptune-tokens` 8.26.0 (5 oct 2026)» → «`@transferwise/neptune-tokens` 8.26.0 (19 jun 2026; el 5 oct salió una versión experimental)».
2. Línea 32: «Son idénticos a los de `app/index.html` (v7.51) [V, comparados].» → «Los colores son idénticos a los de `app/index.html` (v7.51) [V, comparados]. Los tres tamaños de letra (14, 17 y 22 px) solo están en la copia v7.55, que vive en el scratchpad y no en git.»
3. Línea 60: «Con «reducir movimiento», esas animaciones duran 0 s o se apagan (7 reglas en el CSS principal más el componente del número).» → «Con «reducir movimiento», la cifra aparece sin animación (0 s) y la hoja de abajo cambia el deslizamiento por un fundido de 300 ms. Es lo que pide Apple [V HIG].»
4. Línea 65: «florín húngaro» → «forinto húngaro».
5. Línea 89: «**Oscuro: fondo negro puro `#000`** (elevado `#111112`).» → «**Oscuro: fondo negro puro `#000`** (elevado `#111112`). El kit trae selectores para elegir claro, oscuro o el del sistema, y un fondo de noche teñido (azul, verde, morado, «holo») [V código · NV si la app los muestra].»
6. Línea 92, al final: agregar «El rojo de error («danger») no cambia: sigue en 4,2:1. Además, el modo accesible engruesa toda la letra (cuerpo 500, títulos 800) [V].»
7. Línea 97: «En el CSS de esta versión no hay `prefers-reduced-motion` (0 apariciones) [V]. Puede que la app nativa sí lo maneje [NV].» → «En esta versión no hay nada para «reducir movimiento», ni en el CSS ni en el JS (0 apariciones) [V]. Puede que la app nativa sí lo maneje [NV].»
8. Línea 110: «con una foto de fondo» → «con una imagen de fondo». Agregar después: «El kit también trae `Sticker`, `Story` y `StorySwitcher`: historias con barra de tiempo, como Instagram [V].»
9. Línea 119: «Andes es «el lenguaje de diseño de Mercado Libre» y de Mercado Pago [V CocoaPods].» → «Andes es «the design language used at Mercado Libre» [V CocoaPods]. El código trae también los colores de Mercado Pago [V].»
10. Línea 123: «Interlineado 1,25.» → «`lineSpacing` 1,25 (en iOS son puntos extra, no 125 %) [I]. Tamaños fijos: no siguen el tamaño de letra del iPhone [V].»
11. Línea 15: «[V Wise, Revolut, Andes · R los demás]» → «[V Wise y Revolut · de Andes solo colores y letra · R los demás]».
12. Línea 214 (Wise): «0,15–0,35 s; reducido = 0» → «0,15–0,35 s; reducido = fundido (hoja) o 0 (cifra)».
13. Línea 215 (Revolut): «4,2:1 (modo accesible 4,5:1)» → «danger 4,2:1 (no cambia); red 3,5:1 (4,5:1 en modo accesible)»; y «sin reducido en el CSS» → «sin reducido en CSS ni JS».
14. Línea 219 (Homecoming): «17 px lectura, 15 px cuerpo» → «17 px lectura y cuerpo (v7.55; `app/` v7.51 usa 15 px)»; y «0,26–0,45 s; carretes 0,9–1,8 s; reducido en 15 lugares» → «0,26–0,45 s; festejos 0,5–0,85 s; carretes 0,9–1,8 s; reducido en 15 lugares (apaga todo, también fundidos)».
15. Línea 231: «Revolut 2019, Wise 2020, BBVA 2018, Andes; NuDS [V/R]» → «Wise jun 2020 [V], Revolut ene 2021 (en 2019 nombraba por tono) [V], BBVA 2018 [R], Andes [V]; NuDS [R]».
16. Línea 233: «Homecoming va más grande (17 px). Para su público, mejor [I]» → «Homecoming usa 17 px: el tamaño por defecto de Apple en iPhone [V HIG]. Los 14–16 px son de kits web.»
17. Línea 234: «Sí. La cifra de Homecoming es más chica (~34 px) [V D-interfaz]» → «Sí. La cifra de Homecoming mide ~34 px, como el título grande de Apple (34 pt) [V HIG]. Los 40–56 px de Wise y Revolut son de sus kits web.»
18. Línea 238: «Animaciones de 0,1 a 0,45 s; «reducir movimiento» | Wise, Revolut [V]» → «Animaciones de 0,1 a 0,45 s; con «reducir movimiento», fundido en vez de deslizar | Wise, Coinbase y Apple [V]; Revolut no lo tiene en su kit [V]».
19. Línea 247: «Nubank 2026, Chime 2024, Robinhood 2024, Cash App [R] | No. Cuesta y es marca [I]» → «Nubank 2026, Chime 2024, Robinhood 2024, Cash App [R]; Wise desde dic 2022 [V]. Es práctica de marca de años, no moda | No. Cuesta y es marca [I]».
20. Línea 248: «Robinhood, Cash App, Wise [R/V]» → «Robinhood, Cash App [R]. (Wise lo usa desde nov 2022 [V]: ya no es de este año)».
21. Línea 249: «Negro puro de noche | Revolut [V] | No. Homecoming usa azul tinta, como Wise y N26 [V/R]» → «Negro puro de noche | Revolut [V], que usa los colores de noche del iPhone [I] | No es moda: parece lo de Apple. A Homecoming no le cambia nada: sigue en azul tinta».
22. Línea 265 (§5.9): «Entre Wise y Revolut, solo Wise apaga animaciones con «reducir movimiento» en su CSS» → «Entre Wise y Revolut, solo Wise responde a «reducir movimiento»: cambia el deslizamiento de la hoja por un fundido y quita la animación de la cifra».
23. Línea 279: «`--t-lectura` 17 px y cuerpo de 15 px, contra 14 px de Wise y 16 de Revolut [V].» → «`--t-lectura` 17 px para todo lo que se lee (prototipo v7.55; `app/` v7.51 todavía usa 15 px). Es el tamaño por defecto de Apple en iPhone [V HIG].»
24. Línea 282: «Más que el kit de Revolut (0) y parejo con Wise (7 en su CSS) [V].» → «Más que el kit de Revolut (0). Pero Homecoming apaga todo, también los fundidos (línea 239). Wise y Apple cambian el deslizamiento por un fundido [V].»
25. Línea 288: «**La cifra principal es más chica:** ~34 px contra 40 (Wise) y 44–56 (Revolut). D-interfaz ya lo dijo: «lo propio, chiquito» [V].» → «**La cifra principal mide ~34 px**, contra 40 (Wise) y 44–56 (Revolut) en sus kits web. Es el título grande de Apple (34 pt) [V HIG]. D-interfaz la pone por encima («una cifra que manda»); lo «chiquito» de D-interfaz son las horas a 17 px.» (Y moverla de «Por debajo» a «Igual o mejor».)
26. Línea 292, agregar debajo: «6. **El tamaño de letra del iPhone:** la raíz está fija en 16 px y no usa `-apple-system-body` [V]; probablemente no sigue el «Tamaño del texto» del teléfono [I, no comprobado en iPhone]. Robinhood y Coinbase declaran «texto más grande» [V].»
27. Línea 300 (idea 3): «**Cifra principal más grande** (40 px o más), como Wise y Revolut. Choca con 6l («simplificar») solo si agrega cosas; agrandar no agrega [I]. Necesita tu visto bueno.» → «**Revisar el tamaño de las horas** (17 px en Hoy, D-interfaz §6), no el de la cifra, que ya va al nivel de Apple [I]. Necesita tu visto bueno.»
28. Agregar idea 6: «**Respetar el tamaño de letra del iPhone** o dar un control propio de 100 a 200 %, como pide Apple [V HIG]. Probar antes en iPhone. Necesita tu visto bueno.»
29. Agregar idea 7: «**Con «reducir movimiento», fundido en vez de nada** (hojas, pasos, pestañas), como Wise, Coinbase y Apple [V]. Necesita tu visto bueno.»
30. Línea 6: «Revisé 15 marcas: …» → agregar al final «Faltó Coinbase, que publica su sistema al día, con piezas para teléfono (ver escéptico).»

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | `registry.npmjs.org`: metadatos y paquetes de Wise (8.26.0, 14.29.4, 46.165.2, 2.14.1; viejos 0.0.3, 1.2.0, 8.0.0, 8.0.1, 8.2.2, 8.25.0) | Código que Wise publica | Ninguno de venta; es web, la app nativa puede variar | Sí | Sí [V] |
| 2 | `registry.npmjs.org`: Revolut `ui-kit` 14.16.2, 15.0.0, 4.0.0 (2019), 11.7.0 (2021) | Código que Revolut publicaba (Apache-2.0) | Viejo (feb 2025); web | Sí | Sí [V] |
| 3 | `registry.npmjs.org`: Coinbase `cds-mobile` y `cds-common` 9.29.0; `cds-web` (metadatos) | Código de Coinbase (sin licencia en el paquete) | Ninguno de venta; es su sistema | Sí | Sí [V] |
| 4 | `registry.npmjs.org`: `antd`, `antd-mobile`, `@shopify/polaris` (solo metadatos) | Ant Group; Shopify | Ninguno | Sí | Solo metadatos [V] |
| 5 | `cdn.jsdelivr.net` (listado de carpetas de la copia de Andes) | CDN que refleja GitHub | Ninguno | No (solo nombres de archivo) | Sí |
| 6 | `raw.githubusercontent.com`: copias `nrostanml/fury_andesui-ios` y `lmadrazo/fury_andesui-android` | Copias públicas de versiones viejas de Andes, subidas por terceros | Viejas; no oficiales | Casi | Sí [V] |
| 7 | `cocoapods.org/pods/AndesUI` | Ficha de la librería | Ninguno | Sí | Sí [V] |
| 8 | Fichas de la App Store: Wise (EE. UU., Reino Unido), Cash App, Robinhood, Chime, Coinbase (EE. UU.), Itaú y Nubank (Brasil), Monzo (Reino Unido) | Apple; datos que llena cada empresa | La etiqueta de accesibilidad es voluntaria | Sí | Sí, con curl [V] |
| 9 | `developer.apple.com` HIG: Typography, Accessibility, Motion, Color, Dark Mode (JSON de la página) | Apple | Apple empuja su manera de hacer las cosas | Sí | Sí [V]; los valores de color vienen en imágenes que no leí |
| 10 | Wikipedia (Cash App, texto crudo) | Enciclopedia | Puede quedar atrás | No | Sí [V secundaria] |
| 11 | El informe revisado, D3, D4 y D-interfaz §6 | Otros agentes de este workflow | Heredan sus límites | No | Sí |
| 12 | Copia v7.55 (scratchpad) y `app/index.html` v7.51 | El código de Homecoming | Ninguno | Sí | Sí [V] |

## Hosts bloqueados

- Probados por mí: `itunes.apple.com` (403), `rss.applemarketingtools.com` (403), `trunk.cocoapods.org` (403), `codeload.github.com` (403), `data.jsdelivr.com` (403), `monzo.com`, `www.chime.com` y `newsroom.aboutrobinhood.com` (bloqueados también por WebFetch).
- El repositorio oficial de Andes en `raw.githubusercontent.com` da 404 (es cerrado, no un bloqueo).
- WebSearch: tope de 200 búsquedas por sesión ya alcanzado. No es un host, pero me impidió revisar los [R].
- Respondieron: `registry.npmjs.org`, `cdn.jsdelivr.net`, `raw.githubusercontent.com`, `cocoapods.org`, `apps.apple.com`, `developer.apple.com`, `en.wikipedia.org`.
- No rodeé ningún bloqueo.

## Lo que no sé

- Si los datos [R] de la sección 2 son ciertos (Nu Sans, Monzo, Cash App, Robinhood, Chime, Rappi, Ualá, Nequi, BBVA, Santander). No pude buscar.
- La calificación de BBVA México.
- Si el negro puro de Revolut es exactamente el del iPhone: lo digo de memoria [I].
- Si Homecoming instalada en iPhone sigue o no el «Tamaño del texto» del teléfono. **No comprobado en iPhone.**
- Cuánto mide de verdad el botón de Homecoming en pantalla (calculé ~52 px en v7.55; no lo medí).
- Si Wise y Revolut usan dentro de sus apps los mismos tamaños de sus kits web.
- Para qué usa Wise sus superficies «pocket».

## Cómo llegué aquí

- **Supuestos:** que «refutar» pide abrir lo mismo que abrió el otro agente y además buscar contraejemplos con su propia regla (3+ años). Que la referencia justa para una PWA en iPhone es Apple, no un kit web.
- **Lo que pesé más:** el código bajado por mí, las fichas y las guías de Apple. Para las fechas, las versiones viejas de npm: muestran desde cuándo existe algo, no solo cuándo se creó el paquete.
- **Dudas:** la fila 43 (negro puro) depende de mi memoria de los colores de Apple. La fila 34 (botón de ~52 px) es cálculo, no medida. Coinbase lo encontré porque supe buscarlo; puede haber otros sistemas públicos de fintech que tampoco vi.
- **Sesgos:** como escéptico, busqué fallas; el informe tiene mucho más bien que mal en lo que leyó del código. También pude favorecer a Apple como vara: es la plataforma de Wilmer, pero Homecoming también corre en Android.
- **Skills:** ninguno aplicaba a un informe en Markdown con ruta fija (los de artefactos son para páginas; el de documentos, para Claude Docs). **No pasó por `revisor-entrega`:** queda para el cierre del workflow.
- No cambié el informe original. No copié código de terceros a Homecoming; las citas en inglés son de una línea.
