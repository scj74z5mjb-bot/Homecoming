# Punto 3 · No perder datos (propuesta, sin código)

Estado: propuesta para el spec (regla 1). Nada implementado. Código leído: v7.56 en `.claude/worktrees/l-cambiar/app/index.html` (solo lectura).

## Lo corto

- **En iPhone, desde Safari sin instalar, los datos se pueden borrar solos** tras 7 días de uso de Safari sin tocar la app. **Instalada en inicio, no** (tiene su propio contador, que corre solo cuando la usás). Fuente primaria: WebKit.
- **Lo grave que no estaba en el spec con fuerza:** en iPhone, Safari y la app instalada **no comparten datos** (fuentes secundarias, varias; primaria indirecta). Si alguien arma su plan en Safari y después instala, **la app instalada abre vacía**. Por eso la invitación a instalar tiene que ir **antes** de anotar deudas, no después.
- `navigator.storage.persist()` existe en iPhone (Safari 15.2+) y la app ya lo llama (v7.37). WebKit lo concede «con heurísticas como si se abrió desde la pantalla de inicio». **No está documentado que libre de la regla de 7 días.** Ayuda, no alcanza.
- iPhone no tiene botón de instalar (no hay `beforeinstallprompt`). Hay que explicar los pasos. Y los pasos cambian: iOS 26 los movió a «···», y un reporte de iOS 27 dice que el botón de compartir ya no se ve en la barra compacta (no comprobado).
- Android sí tiene `beforeinstallprompt`: se puede poner un botón «Instalar» propio.
- Lo que la app ya tiene: respaldo cifrado (6j, en Ajustes), «Descargar respaldo» y «Restaurar un respaldo» (archivo .json), `persist()` al abrir, y **un solo aviso de instalar**, escondido en el bloque del respaldo en Ajustes (`sy_install`).

**Recomiendo la opción B («Primero en tu inicio»).** Detalle abajo.

---

## (a) Cuándo Safari borra los datos

| Qué | Dónde lo dice | Fecha |
|---|---|---|
| Safari borra **todo lo que guarda el código** (localStorage, IndexedDB, sessionStorage, service worker y su caché) tras **7 días de uso de Safari** sin interacción del usuario con el sitio. | WebKit, «Full Third-Party Cookie Blocking and More» (John Wilander) | 24 mar 2020 |
| «Las apps web agregadas a la pantalla de inicio **no son parte de Safari** y tienen su propio contador de días de uso… que se reinicia al usarlas»; la intención es que sus datos propios no se borren. | Mismo artículo | 24 mar 2020 |
| «El dominio propio de las apps web de pantalla de inicio está **exento** del tope de 7 días.» | WebKit, página «Tracking Prevention» | sin fecha en la página |
| Desde Safari 17 / iOS 17: cuotas nuevas (hasta 60 % del disco por sitio en el navegador; la app instalada tiene **la misma** cuota). Se borra por sitio entero, el menos usado primero, cuando se pasa la cuota, cuando falta espacio, o por falta de interacción (ITP). Se salva el sitio con una página abierta o con almacenamiento **persistente**. | WebKit, «Updates to Storage Policy» (Sihui Liu) | 10 ago 2023 |
| Safari borra de forma proactiva lo de sitios sin toque en los **últimos 7 días de uso del navegador**, si la prevención de rastreo está encendida (lo está por defecto). | MDN, «Storage quotas and eviction criteria» | modificada 5 ene 2026 |
| iOS 26: **todo sitio agregado a inicio abre como app web** por defecto; al agregar sale un interruptor «Abrir como app web». Antes hacía falta manifiesto o `apple-mobile-web-app-capable` (Homecoming ya tiene los dos). | WebKit, «WebKit Features in Safari 26.0» | 15 sep 2025 |
| Safari 27 beta: nada sobre almacenamiento, instalar ni ITP. | WebKit, «News from WWDC26» | 8 jun 2026 |

**Qué significa para Homecoming:**
- En Safari: alguien que anota sus deudas un lunes y no vuelve a tocar la app en una semana en la que sí usa Safari, **pierde todo**. Es justo nuestro público: abre la app el día de pago, cada 15 días o cada mes.
- Instalada: la regla de 7 días no aplica. Quedan dos riesgos: falta de espacio en el teléfono (si no hay almacenamiento persistente) y que la persona borre el ícono (no comprobado que borrar el ícono borre los datos; es lo esperable).
- **Si apagan «Abrir como app web» en iOS 26**, el ícono abre Safari y vuelve el riesgo de 7 días. La app lo puede detectar (no está en modo standalone).
- **Safari y la app instalada guardan aparte.** Lo dicen varias fuentes de desarrolladores (Netguru; hilos de Hacker News) y lo sugiere WebKit al decir que la app «no es parte de Safari». **No encontré una página de Apple o WebKit que lo diga con esas palabras: no comprobado en fuente primaria. Tampoco comprobado en el iPhone de Wilmer.** La síntesis de seguridad del 29 de setiembre ya lo marcaba como [P fuerte].
- Lo que cambió en iOS 17.4 para la Unión Europea (quitar y devolver las apps web) **no aplica a Costa Rica**; no lo verifiqué de nuevo.

## (b) `navigator.storage.persist()` en iPhone

- **Soporte:** Safari 15.2+ (datos de compatibilidad de MDN; iOS sigue a Safari). `estimate()` desde Safari 17.
- **Cómo decide:** sin preguntarle a la persona. WebKit: «concede según heurísticas, como si el sitio se abrió como app de pantalla de inicio» (ago 2023). MDN: Safari y Chromium aprueban o niegan solos según el historial de uso (ene 2026).
- **Efecto:** el sitio en modo persistente queda fuera del borrado por cuota y por falta de espacio. **Si también lo saca de la regla de 7 días, nadie lo dice.** Lo trato como que **no**.
- **Lo que hace hoy la app** (línea ~2814): llama `persist()` al abrir y **no mira la respuesta**. Propuesta sin cambio visible: guardar el resultado de `persisted()` para la prueba del iPhone (¿da `true` instalada y `false` en Safari?). Eso se puede comprobar en 1 minuto con el inspector de Safari en una Mac, o con una línea de diagnóstico en el enlace de prueba.
- **Android (Chrome):** concede solo si el sitio está instalado, en favoritos, con mucho uso o con notificaciones (web.dev, 2020). Instalar también ayuda ahí.

## (c) Cómo invitar a instalar

**iPhone:**
- No hay `beforeinstallprompt` (Safari: no soportado, según MDN). Solo se puede **explicar los pasos**.
- Pasos según la versión (Safari tiene varias disposiciones de barra, y eso cambia dónde está «Compartir»):
  - iOS 26: «···» → Compartir → bajar → «Agregar a inicio» → dejar «Abrir como app web» encendido → Agregar. (Fuentes secundarias: MacRumors y otras; la de Apple no la pude abrir: **no comprobado en fuente de Apple**.)
  - iOS 27: un PR de un proyecto en GitHub (20 set 2026) dice que la barra compacta ya no muestra «···» ni compartir, y que se entra **dejando apretada la barra de direcciones**; cita a MacStories. **No comprobado.**
  - El nombre exacto en español depende del idioma del iPhone («Agregar a inicio», «Agregar a pantalla de inicio»…). **No comprobado.** El texto de hoy (`sy_install`: «Compartir › Agregar a inicio») **ya puede estar desactualizado en iOS 26 y 27.**
- Por eso propongo textos que no dependan del lugar exacto del botón: «Buscá Compartir» + «Agregar a inicio», y una línea para iOS 27 si se confirma.
- **Chrome, Firefox o Edge en iPhone:** desde iOS 16.4 pueden ofrecer «Agregar a inicio» en su menú de compartir (WebKit, Safari 16.4). Si cada uno lo hace hoy: **no comprobado.** Recomendación simple: «Abrila en Safari».
- **Enlace abierto dentro de WhatsApp, Instagram o Facebook:** esos navegadores internos normalmente no dejan agregar a inicio. **No comprobado** en iOS 26/27. Importa porque la beta se va a repartir por WhatsApp. Hay que probarlo en el iPhone de Wilmer antes de escribir el texto final.

**Android:**
- `beforeinstallprompt` en Chrome, Edge y Samsung Internet (MDN; no en Firefox ni Safari). Se guarda el evento con `preventDefault()` y se muestra un botón propio «Instalar»; `prompt()` sirve una sola vez.
- Chrome pide manifiesto con nombre, íconos 192 y 512, `start_url`, `display: standalone` (Homecoming los tiene), HTTPS, al menos un toque y 30 s en la página (web.dev, set 2024).
- En Android la app instalada y Chrome **comparten** los datos del mismo sitio (no comprobado con fuente primaria; es lo que dicen las mismas fuentes secundarias). Instalar tarde no pierde nada.

**Cómo no molestar (web.dev, 2019):** fuera del recorrido principal, después de una señal de interés, con forma de cerrarlo y recordando que la persona dijo que no.

## (d) Qué ya tiene la app (v7.56)

- **Respaldo cifrado (spec 6j):** en Ajustes; clave de rescate, código para otro teléfono, estado «Respaldado el {date}». Quedan pendientes los paquetes 3–4 de la síntesis antes de ofrecer «Conectar otro teléfono» a la beta (CLAUDE.md, Pendientes). **No es la protección de base de la beta todavía.**
- **Archivo:** «Descargar respaldo» (.json, `downloadFile` con `<a download>`), «Exportar pagos (CSV)», «Restaurar un respaldo» (valida con `okFile`). Solo en Ajustes. **La app no guarda cuándo se bajó la última copia.**
- **Bajar un archivo desde la app instalada en iPhone:** el código usa un camino especial para el calendario en iPhone, pero no para el respaldo. Que «Descargar respaldo» funcione **instalada** en iOS 26/27: **no comprobado.** Alternativa a probar: `navigator.share({files})` (Safari 14+ según MDN), que abre la hoja de compartir y deja guardarlo en Archivos o mandarlo por WhatsApp a uno mismo.
- **`persist()`:** se llama al abrir, sin mirar la respuesta.
- **Aviso de instalar:** uno solo, `sy_install`, dentro del bloque del respaldo en Ajustes, si no está instalada. Nadie lo ve en el primer uso.
- **Detección:** `matchMedia('(display-mode: standalone)').matches || navigator.standalone` (ya en `syncBlock`). `display-mode: standalone` funciona en Safari iOS desde 12.2 (MDN). `navigator.standalone` es propio de Apple y no está en MDN. Con el manifiesto en `standalone`, las dos funcionan en iOS 26.
- **Spec 6j** ya dice: «En iPhone hay que tener la app instalada… en Safari los datos se borran tras 7 días sin abrirla. La hoja lo dice cuando no está instalada.» Corrección menor: son 7 días **de uso de Safari** sin tocar la app, no 7 días calendario.

---

## Opciones

En las tres:
- **Detectar:** `inst = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true`. iPhone: `/iP(hone|ad|od)/` en el agente, o `MacIntel` con pantalla táctil (iPad). Android: guardar el `beforeinstallprompt`; `appinstalled` para saber que se instaló.
- **Nunca** encima de la bienvenida a medias, de Armá tu plan, del recorrido, de una hoja o de una confirmación. Un solo aviso por vez y como mucho uno por semana.
- **Respaldo cifrado encendido y al día (menos de 14 días):** no se recuerda el archivo.
- Guardar `S.bkAt` (fecha de la última copia en archivo) y `S.nudge` (cuándo dijo «Ahora no»). Se respaldan con el resto.

### Opción A · «Mínimo»: un aviso en Hoy y el archivo cada mes

- **Instalar (iPhone, en Safari):** tarjeta pequeña arriba en Hoy, desde la segunda vez que abre la app. «Ahora no» la esconde 7 días. Tocarla abre una hoja con los pasos.
- **Instalar (Android):** la misma tarjeta con botón «Instalar» (usa el evento guardado). Solo si llegó `beforeinstallprompt`.
- **Copia:** si no hay respaldo cifrado, tarjeta en Hoy cada 30 días desde la última copia, solo si hay al menos una deuda anotada.
- **A favor:** poco código, nada nuevo en la bienvenida.
- **En contra:** **en iPhone llega tarde.** Cuando la ve, los datos ya están en Safari; si instala, la app abre vacía y tiene que pasar los datos con un archivo. Mucho para nuestro público.

### Opción B · «Primero en tu inicio» (recomendada)

1. **En la bienvenida (iPhone, en Safari, sin datos):** antes de la primera pregunta, una pantalla. No bloquea: se puede seguir en Safari.
   - Botón principal: «Ya la agregué» → muestra «Ahora abrila desde el ícono. Esta pestaña ya no hace falta.»
   - Botón secundario: «Seguir aquí por ahora».
2. **Si siguió en Safari:** tarjeta en Hoy desde la segunda visita (no en la primera, para no tapar el plan recién armado). «Ahora no»: 7 días. Si la persona ya tiene datos, la hoja agrega cómo pasarlos: «Guardá una copia aquí» → en la app instalada, «Ya uso Homecoming» → «Tengo un archivo» (el «Restaurar» que ya existe, llevado a la bienvenida).
3. **Android:** sin pantalla en la bienvenida (los datos se comparten). Tarjeta en Hoy con «Instalar» al terminar Armá tu plan, si llegó `beforeinstallprompt`. «Ahora no»: 30 días.
4. **Copia en archivo:** igual que A (cada 30 días, con al menos una deuda, sin respaldo cifrado al día). «Ahora no»: 30 días. Si el respaldo cifrado está encendido y no sube hace más de 14 días, la tarjeta dice eso en lugar de pedir el archivo.
5. **Si apagó «Abrir como app web»** (ícono que abre Safari): se trata como Safari.
- **A favor:** ataca el problema en el único momento en que no cuesta nada (antes de anotar). Es una pantalla, solo en iPhone en Safari.
- **En contra:** suma un paso a la bienvenida para quien entra por Safari. Hay gente que no va a saber hacerlo; por eso «Seguir aquí por ahora» y la tarjeta después. Los pasos cambian con cada iOS: hay que revisarlos cada setiembre.

### Opción C · «Respaldo primero»

- El aviso principal es encender el respaldo cifrado (6j) al terminar Armá tu plan; instalar va como nota.
- **A favor:** protege también si se pierde el teléfono.
- **En contra:** **no está listo para la beta** (faltan los paquetes 3–4; servidor en Netlify real sin probar). Pide guardar una clave de rescate: mucho para el primer día de alguien sin educación financiera. Y sin instalar, en iPhone los datos del teléfono igual se pueden borrar. Queda para después de la beta.

---

## Textos (opción B)

Pocas palabras. Claves propuestas; van al diccionario I18N en los dos idiomas.

| Clave | Español | English |
|---|---|---|
| `ins_h` | Primero, ponela en tu inicio | First, add it to your Home Screen |
| `ins_b` | Así tus datos no se borran. | So your data doesn't get erased. |
| `ins_s1` | 1. Tocá Compartir (o «···» y después Compartir). | 1. Tap Share (or «···», then Share). |
| `ins_s2` | 2. Tocá «Agregar a inicio». | 2. Tap «Add to Home Screen». |
| `ins_s3` | 3. Dejá encendido «Abrir como app web» y tocá Agregar. | 3. Keep «Open as Web App» on and tap Add. |
| `ins_done` | Ya la agregué | I added it |
| `ins_later` | Seguir aquí por ahora | Continue here for now |
| `ins_open` | Ahora abrila desde el ícono. Esta pestaña ya no hace falta. | Now open it from the icon. You can close this tab. |
| `ins_card` | Ponela en tu inicio para que no se borren tus datos. | Add it to your Home Screen so your data isn't erased. |
| `ins_how` | Cómo | How |
| `ins_move` | ¿Ya anotaste algo aquí? Guardá una copia y abrila en la app. | Already added things here? Save a copy and open it in the app. |
| `ins_safari` | Abrí este enlace en Safari para ponerla en tu inicio. | Open this link in Safari to add it to your Home Screen. |
| `ins_android` | Instalar | Install |
| `ins_card_and` | Instalala: abre más rápido y cuida tus datos. | Install it: it opens faster and keeps your data safe. |
| `bk_card` | Guardá una copia de tus datos. | Save a copy of your data. |
| `bk_btn` | Guardar copia | Save copy |
| `bk_sync_old` | Tu respaldo no se guarda desde el {date}. | Your backup hasn't saved since {date}. |
| `nudge_no` | Ahora no | Not now |

Notas de los textos:
- `ins_s1`–`ins_s3` dependen de la versión de iOS y del idioma del teléfono. **Antes de aprobarlos, Wilmer los sigue en su iPhone** y se copian los nombres tal cual salen en español latinoamericano. Si iOS 27 sí escondió «Compartir», `ins_s1` cambia a «Dejá apretada la barra de arriba (la dirección) y tocá Compartir.» (no comprobado).
- `ins_b` y `ins_card` dicen «se borran», no «7 días»: más corto y no asusta con un número que la persona no puede controlar. Si Wilmer quiere el número: «Safari borra los datos si no la abrís en una semana.» (más exacto sería «una semana de usar Safari», pero es largo).
- `ins_safari` sale si la app detecta un navegador dentro de WhatsApp, Instagram o Facebook (detección por agente: **no comprobada**).
- Reemplaza a `sy_install` en Ajustes (mismo mensaje, pasos nuevos).

## Cuándo y cada cuánto (opción B)

| Aviso | Quién | Cuándo aparece | Si dice «Ahora no» | Se va para siempre |
|---|---|---|---|---|
| Pantalla «Primero, ponela en tu inicio» | iPhone en Safari, sin datos | En la bienvenida, antes de la primera pregunta | Sigue a la bienvenida | Al abrir instalada |
| Tarjeta «Ponela en tu inicio» | iPhone en Safari | Hoy, desde la segunda visita | 7 días | Al abrir instalada |
| Tarjeta «Instalar» | Android con `beforeinstallprompt` | Hoy, al terminar Armá tu plan | 30 días | `appinstalled` o modo standalone |
| Tarjeta «Guardá una copia» | Sin respaldo cifrado al día, con ≥1 deuda | 30 días después de la última copia (o del primer plan) | 30 días | Nunca (vuelve cada 30 días) |
| Tarjeta «Tu respaldo no se guarda…» | Respaldo cifrado sin subir hace >14 días | Hoy | 7 días | Al subir |

Reglas para no molestar:
- Una tarjeta por vez. Instalar gana sobre la copia.
- Nunca dos días seguidos.
- No en la primera visita, salvo la pantalla de la bienvenida.
- Ni con la bienvenida, Armá tu plan, el recorrido, una hoja o una confirmación abiertos.
- No en los datos de ejemplo.

## Lo que hay que probar antes de escribir el spec

1. En el iPhone de Wilmer, con iOS actual: armar algo en Safari, agregar a inicio, abrir el ícono. ¿Abre vacía? (confirma la separación).
2. `navigator.storage.persisted()` en Safari y en la app instalada.
3. Los pasos exactos para agregar a inicio y los nombres en español.
4. Abrir el enlace desde WhatsApp: ¿qué navegador abre y deja agregar a inicio?
5. «Descargar respaldo» desde la app instalada: ¿dónde queda el archivo? Si falla, probar `navigator.share({files})`.
6. Un Android con Chrome: que salga `beforeinstallprompt` y que el botón instale.

## Fuentes

| # | Fuente | Quién | Fecha | Primaria | Evaluación |
|---|---|---|---|---|---|
| 1 | https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ | Equipo WebKit (Apple), John Wilander | 24 mar 2020 | Sí | Base de la regla de 7 días y de la excepción de la app instalada. Vieja, pero la página de abajo la sostiene. |
| 2 | https://webkit.org/tracking-prevention/ | WebKit | sin fecha | Sí | Dice la excepción en una frase. Sin fecha: no sé si está al día con iOS 27. |
| 3 | https://webkit.org/blog/14403/updates-to-storage-policy/ | WebKit, Sihui Liu | 10 ago 2023 | Sí | Cuotas, borrado, `persist()` con heurísticas. No aclara si persistente salva de los 7 días. |
| 4 | https://webkit.org/blog/17333/webkit-features-in-safari-26-0/ | WebKit | 15 sep 2025 | Sí | Todo sitio en inicio abre como app web; interruptor «Abrir como app web». No da los nombres exactos de los botones. |
| 5 | https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/ | WebKit | 8 jun 2026 | Sí | Beta; nada sobre el tema. La versión final pudo cambiar. |
| 6 | https://webkit.org/blog/13966/webkit-features-in-safari-16-4/ | WebKit | marzo 2023 (fecha no leída en la página) | Sí | Otros navegadores pueden ofrecer «Agregar a inicio». |
| 7 | https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria | MDN (Mozilla y comunidad) | mod. 5 ene 2026 | Secundaria seria | Resume bien a WebKit; no es Apple. |
| 8 | https://github.com/mdn/browser-compat-data (StorageManager, Window, Navigator, media) | MDN | leído 6 oct 2026 | Datos de compatibilidad | `persist` Safari 15.2; `beforeinstallprompt` no en Safari ni Firefox; `display-mode` iOS 12.2; `share` con archivos Safari 14. Mantenido por voluntarios: puede tener errores. |
| 9 | https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeinstallprompt_event | MDN | mod. 28 jul 2026 | Secundaria seria | Uso del evento. |
| 10 | https://web.dev/learn/pwa/installation-prompt | Google (Chrome) | 9 mar 2022 | Primaria para Chrome | Viejo; dice que Chrome en iOS no instala, lo que la fuente 6 contradice en parte. Sesgo: promueve las PWA. |
| 11 | https://web.dev/articles/promote-install | Google | 4 jun 2019 | Guía | Buenas prácticas para no molestar. Viejo. |
| 12 | https://web.dev/articles/persistent-storage | Google | 12 may 2020 | Primaria para Chrome | Cómo Chrome concede `persist()`. Viejo. |
| 13 | https://web.dev/articles/install-criteria | Google | 19 sep 2024 | Primaria para Chrome | Requisitos para instalar en Android. |
| 14 | https://www.netguru.com/blog/how-to-share-session-cookie-or-state-between-pwa-in-standalone-mode-and-safari-on-ios | Netguru (agencia) | sin fecha leída | No | Safari y la app instalada guardan aparte. Solo vi el resumen del buscador: no leída completa. |
| 15 | https://news.ycombinator.com/item?id=22686602 | Hilo de Hacker News | 2020 | No | Desarrolladores sobre la regla de 7 días. Opiniones; solo vi el resumen del buscador. |
| 16 | https://github.com/henemm/kotoba_line/pull/263 | Un proyecto en GitHub | 20 sep 2026 | No | iOS 27 sin «···» ni compartir en la barra compacta; cita MacStories. Una sola fuente, no comprobada. |
| 17 | MacRumors, «iOS 26: Add Web App or Bookmark to iPhone Home Screen» (https://www.macrumors.com/how-to/save-safari-bookmark-web-app-iphone-home-screen/) | Prensa de tecnología | 2025 | No | Pasos de iOS 26. No la pude abrir (bloqueada); solo el resumen del buscador. |
| 18 | Apple, «Turn a website into an app in Safari on iPhone» (https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/ios) | Apple | — | Sí | **No la pude abrir** (bloqueada en este contenedor). Es la que hay que leer para los nombres exactos. |

Lo que no pude abrir o comprobar: la guía de Apple (18), MacRumors (17), el blog de Michael Tsai sobre apps web en iOS 26, el comportamiento real en iPhone (todo el bloque «Lo que hay que probar»).

---

## Cómo llegué aquí

- **Supuse** que la beta se reparte por WhatsApp y que la mayoría abre el enlace en iPhone o Android sin saber qué es «instalar». No tengo datos de cuántos usan iPhone en la beta.
- **Supuse** que Safari y la app instalada no comparten datos en iPhone. Es lo que más pesa en mi recomendación y **no tiene fuente primaria directa**; lo apoyan varias fuentes de desarrolladores y la frase de WebKit «no son parte de Safari». Si la prueba 1 dice que sí comparten, la opción A alcanza y B sobra.
- **Pesé más** no perder datos que sumar una pantalla a la bienvenida. Choca con «la simpleza es el secreto»; lo resolví con una sola pantalla, que se puede saltar y que solo ve quien entra por Safari en iPhone.
- **Dudas:** si `persist()` saca de la regla de 7 días (nadie lo dice); los nombres exactos en español de los botones de iOS 26/27; si bajar un archivo funciona desde la app instalada; los navegadores internos de WhatsApp e Instagram; los 7/30/14 días de los recordatorios son criterio mío, no salen de un estudio.
- **Sesgos posibles:** las guías de Google empujan a instalar PWA; WebKit describe su intención, no siempre lo que pasa en cada versión. Yo tiendo a proponer más avisos de los necesarios cuando el tema es «perder datos»; por eso puse topes (uno por vez, nunca dos días seguidos).
- **No usé skills:** este entregable es un informe en Markdown pedido como archivo de trabajo; los de artefactos y documentos no aplicaban.
