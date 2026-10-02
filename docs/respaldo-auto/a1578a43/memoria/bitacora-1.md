# Bitácora de Homecoming — parte 1 (del inicio al 30 de setiembre de 2026, 22:00 UTC)

Documento de referencia para otra sesión de Claude que necesite entender la historia del proyecto sin la conversación. Cubre desde la primera subida al repositorio (26 de setiembre) hasta el último commit antes de las 22:00 UTC del 30 de setiembre (`6ed1d74`, v7.50 publicada).

## Cómo leer esta bitácora

- **Fuentes.** Solo cuatro: el historial de commits (`git-log.txt` del scratchpad), `CLAUDE.md`, `docs/HOMECOMING-v7-SPEC.md` (secciones 6 a 6k y el registro de la sección 8) y los `LEEME.md` y síntesis de `docs/investigacion/`. No se leyó `app/index.html` ni ningún archivo `.xlsx`.
- **El spec manda.** Si algo de aquí choca con el spec, vale el spec. Esta bitácora resume; el detalle está en la ruta que se cita.
- **Horas.** Los cuatro primeros commits (26 de setiembre) vienen con hora de Costa Rica (UTC−6). Desde el 27 los commits están en UTC. Por eso «la noche del 26» en Costa Rica cae en la madrugada del 27 en UTC.
- **Versiones.** Cada versión sube el caché de `app/sw.js` a `homecoming-v7.N`. Una versión puede tener varios commits (spec, código, prueba y registro, cada uno por separado).
- **Comillas.** Lo que va entre «» con atribución a Wilmer son sus palabras, tal como las copió el spec o el mensaje del commit.
- **Datos privados.** El presupuesto PRO toma la forma de un archivo de Wilmer. Aquí se le dice «el Excel privado del presupuesto familiar». No se copian montos ni nombres de archivos privados.
- **Personas.** La beta tester del 30 de setiembre se describe igual que en `docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`, sin nada que la identifique.

## Glosario mínimo

- **Hoy, Deudas, Tu plata (antes Ahorro), Progreso:** las cuatro pestañas.
- **Armá tu plan:** el asistente de pantalla completa (spec 6g) que arma deudas, pago al mes, ahorro y camino. Tiene pasos 0 a 5.
- **Bienvenida u onboarding:** la primera apertura, con tres preguntas de plata y la revelación de las horas (spec 6e).
- **Horas:** deuda ÷ (salario ÷ 173). «Horas de vuelta a casa» son las que se ganan al pagar capital.
- **Caminos:** «La más pequeña primero» (bola de nieve) y «La más cara primero» (avalancha).
- **Motor:** la función `simulate`. Tiene que dar lo mismo que `pruebas/mathcheck.py`, una reimplementación independiente.
- **Hojas:** paneles que suben desde abajo (formularios, detalles). Se cierran arrastrando.
- **Recorrido:** el tutorial de tarjetas que ilumina partes de la pantalla.
- **Tarrito:** el compañero (un frasco con lentes) que se llena con las horas hacia el siguiente logro.
- **Astra y ChatGPT:** los modelos de imagen que generan el arte. El código no dibuja (regla 8).
- **Revisión adversarial:** un agente busca fallas y otro intenta refutarlas. Solo cuenta lo que sobrevive.
- **ultracode:** nombre que usa el spec para las corridas grandes de revisión con muchos agentes y verificadores.

---

## Antes del repositorio (24 al 26 de setiembre, en el chat de claude.ai)

El repositorio arranca el 26 de setiembre, pero el proyecto ya tenía historia. Lo que sigue sale del spec (secciones 1, 6, 6b, 6c, 8 y 9) y de `docs/DECISIONES.md`.

### De v6 a v7

- v6.15 era la versión anterior. v7 es una **consolidación**: «cero features nuevas», tres preguntas y una pantalla por pregunta (spec §1).
- v7 pasa la interfaz a un diccionario por clave. v6 traducía el DOM buscando frases en inglés y dejaba pedazos sin traducir («1.4 months», «173 hours»). De ahí sale la regla de no armar frases concatenando (spec §4).
- v7 usa un solo modelo de datos `S`. «El DOM nunca es fuente de verdad»: v6 leía campos de la pantalla al guardar y por eso tenía dos pagos mensuales distintos (spec §2).
- Quedan parqueados, no borrados: el tour de 9 pasos, el calendario como pestaña, «Dinero» como pestaña, el Cash Flow Index, la reflexión semanal y otras cosas (spec §1).
- La primera tester de v6 pidió no mostrar la «fecha de libertad». v7 muestra el horizonte cercano: «X queda en cero en unos N meses» (spec §3).

### Decisiones de arte del 24 y 25 de setiembre

Están en `docs/DECISIONES.md`.

- Se conservan la paleta, la tipografía y las tarjetas de v6. No hay rediseño. Un rediseño editorial se rechazó porque «perdimos el aesthetic».
- Logo: el 01 de v6, la «h» índigo con la puerta albaricoque. Se probaron 9 variantes y ninguna lo reemplazó.
- Compañero: el tarrito con anteojos y sonrisa de lado. Se descartaron la moneda, la lámpara y el chanchito con anteojos.
- Monedas: la versión 2 (canto estriado, anillo y ₡). La versión 1 se rechazó por cómo se veía.
- Se rechazaron las mecánicas de casino ocultas: toda mecánica tiene que poder explicarse en pantalla.
- **Se rechazaron todas las tarjetas dibujadas por código** (registro suelto, Facci, pulidas, geométricas, vector limpio, escenas). La causa: el arte de v6 lo generó un modelo de imagen y ningún SVG escrito por código llegó a ese acabado. Esta es la raíz de la regla «el código no dibuja ilustraciones; lo aprendimos en ocho rondas».
- El 25, Wilmer decidió que el lenguaje visual de v6.15 se conserva tal cual: «v7 cambia el esqueleto, no la piel» (spec §6).
- Interacciones aprobadas el 25 (spec 6b): «Ya pagué» con la tarjeta que sale y todo sube; el tarrito que se llena y salta en monedas; controles nativos salvo las confirmaciones destructivas (hoja propia, porque `confirm()` no se traduce); todo lo que se toca mide 44×44 px o más.
- Mecánicas de enganche, qué entra y qué no (spec §9, 25 de setiembre).

### Lo que se hizo el 26 en el chat (v7.6 a v7.16)

Todo esto se construyó en el chat de claude.ai antes de existir el repo. Quedó registrado en la sección 8 del spec. v7.15 y v7.16 se registraron el 27, con las salidas copiadas del chat.

- **Integración del arte (v7.6).** El set aprobado quedó cerrado el 26: 20 piezas (9 de v6 y 11 nuevas: door, calendar, sunrise, umbrella, wallet, wings, piggy, hourglass, key, lamp, house). La única fuente válida es el zip de aprobadas; una carpeta anterior del traspaso no se usa (spec 6c). Las 11 nuevas entraron al mapa `WEBP` a 480×360. `index.html` pasó de 791 KB a 1.413 KB. Las noches se hicieron con conversión automática y, en cuatro piezas, a mano (lámpara, casa, llave, amanecer).
- **v7.7.** Sombrilla en «¿Y si…?», llave en Ajustes, avión de billete en el aguinaldo. Íconos SVG de sol y luna para el tema. El arte pasa a resolución completa (1200×900) como prueba: `index.html` llega a 2.955 KB. Se midió la primera apertura: en 4G, 1,2 s (v7.5), 2,2 s (arte a 480) y 4,8 s (resolución completa). La decisión de peso quedó pendiente y lo sigue estando.
- **Bloqueante de beta (encontrado en v7.7):** v7 no tenía bienvenida. Un tester nuevo veía las deudas de ejemplo como si fueran suyas.
- **v7.8.** Bienvenida y onboarding (spec 6e, aprobado por Wilmer el 26): la casa tica, textos de v6, tres preguntas (lo que debés, lo que pagás al mes, lo que te llega), la revelación de las horas y una sola deuda «Todas mis deudas». También el plural («1 meses» pasa a «1 mes»).
- **v7.9.** Frases aprobadas por Wilmer: Deudas avisa cuando el pago no cubre los intereses del mes; con gastos básicos en 0, «Hasta que te paguen» pide agregarlos en vez de mostrar un monto falso.
- **v7.10** (Wilmer probó v7.9 en su iPhone). Filas de dos campos alineadas abajo; la fecha se salía en iPhone. Tipo de deuda: tarjeta o préstamo; pólizas solo en préstamos. **«Me cayó plata extra»**, marcado como diferenciador: un pago `extra:true` que no cuenta como el pago del mes.
- **v7.11.** Próximos pasos dinámicos (spec 6f) y Armá tu plan (spec 6g), los dos aprobados el 26. Guía del tester reescrita. Primera vez que el motor se compara contra una reimplementación independiente: 240 escenarios, 0 diferencias. «No la sé» usa el tope legal: 36,48 % en colones y 30,11 % en dólares (BCCR, segundo semestre de 2026).
- **v7.12** (grabación de Wilmer en su iPhone). **El botón de tema sacaba de la bienvenida:** guardar el tema creaba datos y la app daba el onboarding por terminado. Arreglo: el estado vive en los datos (`S.onboarded === false`). De aquí sale la línea de CLAUDE.md «tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan». También: doble toque con zoom (`touch-action: manipulation`), recordatorios de calendario `.ics` (v7 los había perdido al portar), «Borrar todo y empezar de cero».
- **v7.13** (segunda grabación). Transiciones (pasos que se deslizan, fundido entre pestañas), revelación centrada, la hoja cerrada que se asomaba 2–4 px en Safari, hojas que se cierran arrastrando, el `.ics` que se abre en Calendario en iPhone, aviso de salario improbable.
- **v7.14.** Logros de colección (spec 6h): 26 logros en 7 grupos y números que ruedan en carretes (0,9–1,8 s), recuperados de v6.
- **v7.15.** Stickers con marco hecho en código. Wilmer: «Están bien pero podrían estar como mi visión, mezclados al estilo Homecoming…». Se reemplazó al día siguiente.
- **v7.16.** Wilmer: «Usemos las formas que tenemos de frutopia… no podemos copiar la forma de chiquita… me gusta que el sticker parezca de verdad…». Seis formas propias estilo Frutopia, brillo, arrugas y esquina levantada, todo en SVG. El grupo «colchón» pasa a celeste. Esta es la raíz de la regla 9 (no copiar el contorno de Chiquita).

---

## 2026-09-26

### Qué pasó en el repo

- **21:48 (hora de Costa Rica)** `a5b90f3` «Add files via upload»: Wilmer sube todo dentro de una carpeta `homecoming/`.
- **21:52** `36faba9` borra esa carpeta. **21:53** `ccc7fa1` vuelve a subir lo mismo en la raíz: `app/` (index.html, sw.js, manifest, íconos, guía y encuesta), `arte/aprobadas/` (las 20 piezas de día y de noche), `arte/referencias-stickers/` (Frutopia y las seis formas), `docs/` (spec y DECISIONES), `pruebas/` (7 scripts), `netlify.toml` y `README.md`.
- **22:22** `f4146a1` sube `CLAUDE.md`. Trae 9 reglas: spec antes que código; no borrar lo que funciona; subir el caché; ediciones exactas; nada de lookbehind `(?<`; paridad ES/EN; el código no dibuja; no copiar Chiquita; la matemática es lo más importante. Trae también una paleta única y 7 pruebas.
- Versión publicada al cierre del día: **v7.16** (`homecoming-v7.16`).

### Versiones

Ninguna versión nueva en el repo. v7.6 a v7.16 se hicieron en el chat (ver arriba).

### Decisiones de Wilmer del día

- Bienvenida y onboarding (spec 6e), próximos pasos (6f) y Armá tu plan (6g): aprobados el 26.
- Set de arte de 20 piezas cerrado el 26 (spec 6c).
- Stickers con formas propias, sin la forma de Chiquita (v7.16).
- Publicación: Netlify está conectado al repo; cada commit se publica solo (README).

### Errores encontrados (que se arreglan el 27)

- Las 7 pruebas del repo traían la URL de la app rota, resto de un `sed` al armar el primer zip. Ninguna corría.
- `CLAUDE.md` decía `CHROME=/ruta`, pero ninguna prueba leía esa variable.
- La paleta de `CLAUDE.md` no coincidía con los tokens del CSS.
- El registro del spec terminaba en v7.14.

---

## 2026-09-27

Día largo: 63 commits, de v7.17 a v7.26. Empieza con una revisión del estado del repo, sigue con los stickers de Astra y tu nombre, y termina con la primera auditoría completa de la matemática y dos revisiones adversariales.

### Mañana: revisión del estado y arreglo de la base (04:24–04:59)

- `d17e8c8` y `8120b17`: **revisión del estado de v7.16**, a pedido de Wilmer. Está en `docs/REVISION-2026-09-27.md`, en dos partes (antes y después de leer `CLAUDE.md`). Encontró:
  - Las pruebas no corrían (URL rota). Para correrlas, se copiaron al scratchpad con la ruta corregida. En esa copia las 7 pasaban.
  - Las pruebas imprimen JSON y casi no usan `assert`: «el código de salida 0 no demuestra nada». Hay que leer cada valor.
  - El registro del spec terminaba en v7.14. La sección 2 (modelo de datos) no tenía `onboarded`, `earned`, el tipo de deuda, la marca de «No la sé» ni `extra`.
  - La paleta de `CLAUDE.md` (albaricoque #F2A97E, durazno #F8DCC8) no estaba en el CSS: `--apricot` es #F1B38C. #F2A97E solo aparecía en los colores de los stickers.
  - Los carretes de números se leen mal con VoiceOver («0123456789…»), porque no tenían `aria-label` y no volvían a ser texto.
  - Un comentario viejo del código decía «marco tipo Chiquita».
- `9bee40c`: **pruebas arregladas**. Ruta relativa a la app y `CHROME` opcional.
- `45029bd`: **CLAUDE.md separa dos paletas**. La del arte generado (gobierna los píxeles de ChatGPT y Astra) y la de la interfaz (los tokens CSS que ya están en el código). Además: cómo correr las pruebas en este contenedor (`CHROME=/opt/pw-browsers/...`) y el aviso «Ojo: las pruebas imprimen JSON y casi no usan assert; salir con código 0 no alcanza».
- `ff8f33a`: spec con el registro de v7.15 y v7.16 y la sección 6i nueva.
- `a06caee`: prompt completo de Astra para los 26 stickers, en `arte/prompts/stickers-astra.md`.

### Stickers de Astra (v7.17 a v7.19)

**Decisión de Wilmer (spec 6i, 27 de setiembre):** los stickers dibujados en código se rechazan porque «no se ve nada como un sticker real». Los 26 se generan completos en Astra. El código se queda solo con la lógica de cuándo se gana cada logro, la rotación, la caída y la sombra.

- **v7.17** (`9269397`, 04:58). Sin cambio visible. Carpeta `arte/stickers/`, script `herramientas/integrar_stickers.py` (revisa e integra) y `stickerFR` que usa la imagen `stk_<id>` si existe y el sticker de código si no. Prueba nueva `stktest.py`.
  - La revisión automática pide: PNG cuadrado, transparencia, esquinas transparentes, al menos 10 % transparente, nada del sticker a menos de 16 px del borde. Si un archivo falla, no se integra ninguno.
  - En la app el sticker va a 288×288 webp, una sola versión para día y noche: es un objeto físico.
- **05:16** `5e68d15`. **Decisión de Wilmer:** primero los 26 en español; después un segundo set en inglés. Mientras tanto, la app en inglés muestra los de español.
- **05:38** `64a3bdd` y `783ba58`. Astra entregó 1254×1254, no 1024. El script acepta cuadrados de 1024 o más y tolera restos invisibles en las esquinas (opacidad ≤ 8 de 255).
- **v7.18** (`917762c`, 05:40). Los primeros 4 stickers: 01 MI PLAN, 02 LO BÁSICO, 03 PRIMER PAGO, 04 1 MES AL DÍA. Wilmer los aprobó: «Listas». Unos 25 KB cada uno dentro de `index.html`; los 26 sumarían unos 660 KB.
- **05:45** `01e1332`. **Decisión de Wilmer:** cada sticker puede tener una forma distinta (círculo, óvalo, cuadrado, estrella, hexágono). Reemplaza la regla de una forma por grupo. Se mantienen el borde crema grueso, el brillo, la letra y el pie «homecoming / No. XX».
- **v7.19** (`144e457`, 05:47). Stickers 05 a 08 (2, 3 y 6 meses al día y 52 semanas) y un 03 nuevo con la esquina levantada. Quedan 8 de 26 integrados. `index.html` llega a 3.072 KB.

### Tu nombre (v7.20 a v7.22)

- **06:49** `4d7f702`. **Spec 6e2, aprobado por Wilmer:** preguntar el nombre al inicio, opcional, y saludar en Hoy y en la revelación.
- **v7.20** (`7482688`, 06:54). Pantalla del nombre entre la bienvenida y las tres preguntas. Se guarda en `S.name`; no viaja con los datos de ejemplo; «Borrar todo» lo borra. Prueba nueva `nametest.py` (con `assert`). Error atrapado antes de subir: la clave de idioma `f_name` ya existía (el nombre de una deuda); la nueva se llama `f_myname`.
- **Error encontrado al probar v7.20:** los nombres de deudas y de gastos anuales se ponían en pantalla sin escapar. Con una deuda llamada `<u>BAC</u> & "Q"`, la etiqueta se inyectaba y el campo de edición cortaba el nombre.
- **v7.21** (`aebf5c1`, 07:09). Pregunta «¿Cómo querés que te llamemos?» (pedido de Wilmer) y **todo texto del usuario escapado** con `esc()` antes de ir a pantalla como HTML. No se escapa en CSV, calendario ni texto plano, porque ahí se vería «&amp;». En el mismo momento (`736191b`) **CLAUDE.md suma la regla nueva** (hoy es la regla 6) y las reglas siguientes se renumeran: idioma pasa a 7, arte a 8, Chiquita a 9, matemática a 10.
- **v7.22** (`0764141`, 07:12). **Decisión de Wilmer:** «¿Cómo te gustaría que te llame?», con la línea «Tu nombre o un apodo, para saludarte. Es opcional.», y el campo de Ajustes «Cómo te llamo». La pregunta invita a usar un apodo y habla en singular, más cercana.

### Ajustes de Hoy y arreglos (v7.23 y v7.24)

- **v7.23** (spec 6e3, pedido por Wilmer; `65c25d0`, 07:40).
  - El logo lleva a Hoy desde cualquier pestaña. No hace nada en la bienvenida ni en Armá tu plan, para no sacar a nadie de ahí.
  - El título de Hoy pasa a «Hola, {name}» (o «Hola»), con «Hoy es {date}.» debajo.
  - Orden de Hoy: Lo que sigue · Tu deuda en horas · Tus próximos pasos · Hasta que te paguen · Pagos de este mes.
  - El número que rueda en «Ya de vuelta en casa» bajaba 3,5 px respecto de la «h». Ahora 0 px.
  - **Chanchito de noche:** la conversión automática aclaraba toda la tinta a crema y la cara desaparecía sobre el cuerpo durazno. Nueva noche: dentro del cuerpo la tinta queda como de día; el contorno exterior en crema. Se hace por código desde el arte de día aprobado (`herramientas/noche_chanchito.py`). No se dibuja nada.
  - Prueba nueva `hoytest.py`.
  - El recorrido quedó pendiente: en Chromium el aviso «Logro nuevo» tapaba el texto y la tarjeta resaltada quedaba cortada bajo el encabezado.
- **v7.24** (spec 6e4, pedido por Wilmer; `458f781`, 08:00).
  - **Gastos básicos:** el botón abría Ajustes completo y la persona se perdía. Ahora abre una hoja corta con un solo campo.
  - **Horas alineadas:** en el iPhone de Wilmer la etiqueta y el número quedaban a distinta altura. En Chromium ya medía 0 px, así que no se reproducía. El arreglo quita la dependencia de cómo cada navegador mide la letra: al terminar de rodar, el número vuelve a ser texto normal. Mientras rueda, el número va en `aria-label`. Esto cierra el pendiente de VoiceOver de la revisión de la mañana.
  - **Editar deudas en Armá tu plan:** tocar una deuda de «Ya anotaste» la abre en el formulario («Editá esta deuda»).
  - **Recorrido al entrar:** sale una sola vez, al entrar por primera vez (`S.toured`). El spec anota que no hay investigación en el repo que respaldara haberlo dejado «a pedido»: fue parte de la consolidación de v7.

### La matemática, auditada (v7.25)

**Pedido de Wilmer:** revisar que toda la matemática funcione y cuadre. Además mandó seis pedidos del día: tarrito de noche, historial de pagos por deuda, gastos del año, ahorro de emergencia, la página que subía en Deudas y un álbum de stickers.

- **10:23** `433e753`. **Spec 6e5 y 6e6.** Una auditoría con cálculos independientes encontró **46 problemas (30 distintos)**; cada uno lo confirmó un segundo revisor. El motor viejo fallaba 164 de 320 escenarios nuevos de `mathcheck` (gasto sorpresa, pago bajo los mínimos, deudas en cero).
- Commits de código, uno por tema (10:25–11:08):
  - `2d87b59`: **fechas en hora de Costa Rica**. Antes, después de las 6 p. m. un pago quedaba con la fecha de mañana (la app usaba UTC). También montos con punto de miles («60.000» son sesenta mil), salario en 0 rechazado, deshacer el último anotado y plan sin deudas.
  - `1e34f76`: **los pagos del mes salen del motor y suman el pago mensual** (invariante 1). Antes la lista de Hoy, la de Tu plan y el resultado de Armá tu plan se calculaban por separado. Sin plan si el pago no cubre los mínimos. El gasto sorpresa que no cubre el ahorro ya no se pierde.
  - `add1d49`: horas que cuadran entre pantallas (sin redondear hacia arriba, para no mostrar un logro antes de ganarlo); un pago mayor que el saldo ya no infla horas; los stickers ganados se quedan aunque cambie el salario; el tarrito vuelve a celebrar (se había perdido en v7.7).
  - `3d59d80`: ahorro con marcas de 1, 2 y 3 meses y una hoja de entradas y salidas.
  - `ac22dbd`: la página ya no sube al cambiar el orden de ataque; «Cuánto va a cada deuda» en Tu plan.
  - `f4d17e7`: historial de pagos de cada deuda (pedido 2).
  - `ecad300`: álbum con cajitas «homecoming No. NN» y sticker de cerca. Copias de 960 px en `app/stk/`, fuera de `index.html`, que se piden solo al tocar (pedido 6).
  - `1c77ea1`: tarrito de noche con los lentes oscuros (pedido 1). De noche se aclaraban y parecían monedas.
- Al escribir la prueba `v725test.py` salieron tres errores más: la frase de la suma decía «terminás de pagar todo» con saldos pendientes; «libera» usaba lo pagado y no lo del plan; «Deshacer» dejaba restos de coma flotante en el saldo. Arreglados en `a84eb16` y `b12f21c`.
- **v7.25** (`c8c427d`, 11:10). `v725test.py` usa `assert` y reloj fijo en hora de Costa Rica. Idioma 490 = 490. Motor: 240 + 320 escenarios sin diferencias.
- **Propuesta 6e6 (pendiente de aprobación):** gastos del año con «sobre» (lo apartado, cuota del mes que sube si te atrasás). Se revisa y se corrige el 28.

### Dos revisiones adversariales (v7.26)

- **12:13** `7b6807d`. La primera revisión adversarial del código de v7.25 encontró 45 hallazgos, 42 confirmados, unos 25 distintos. Lo más importante:
  - **Una deuda que debe menos que su mínimo se contaba por el mínimo completo.** Pagar justo lo que pedía Hoy descuadraba la lista y «Ya pagué» guardaba intereses inventados. Regla nueva: el mínimo que cuenta es lo que el banco puede cobrar este mes (saldo + intereses + póliza), hacia arriba a colones enteros (`cf903fb`). El motor anterior fallaba 48 de 80 casos nuevos.
  - Meta del mes ya en cero, pagos de deudas quitadas, céntimos, una sola deuda, pago en 0, pólizas en el aviso (`08a9c37`).
  - Armá tu plan con las mismas filas que Hoy y sin colgarse con todo en cero (`f8e538a`).
  - Fecha vacía o futura, guardar sin subir la página, «Deshacer» que solo quita los stickers de ese pago, montos «60.000,50» (`b67e7dd`).
  - Nombres largos y números de 9 cifras que se partían a 320 px (`9a8c612`).
- **13:09** `b116761`. La segunda revisión, solo sobre los arreglos: 12 hallazgos, 11 confirmados. Mínimo en colones enteros, la frase «suman más» que siempre es cierta, stickers que trae cada pago (`74c4aec`).
- **v7.26** (`c217a9c`, 13:16). Idioma 494 = 494; motor 240 + 400 escenarios sin diferencias; `v725test` con 89 verificaciones.

### Decisiones que quedaron para Wilmer (spec 6e5 D)

Ninguna se tocó. Siguen abiertas al 30 de setiembre salvo donde se dice.
- Gastos del año (propuesta 6e6).
- «Ya pagué» con intereses en 0: hoy, si la persona no cambia el campo, todo el pago cuenta como capital. Propuesta: arrancar con el interés estimado.
- Mostrar o no la fecha de fin (§3 dice que no; Armá tu plan la muestra).
- Horas con el salario de cada pago (si sube el salario, las horas ganadas bajan).
- Aguinaldo: el reparto no está en el spec y no aparta primero lo de diciembre.
- «La siguiente meta son 6»; pólizas en la comparación de caminos; «setiembre» o «septiembre».
- Meta pagada este mes con menos de lo planeado (dos opciones).
- Pago exactamente igual a los intereses (la frase dice «crece» y no crece).
- «La más pequeña» cuando el motor ataca otra.

### Investigaciones del día

- La auditoría de la matemática y las dos revisiones adversariales quedaron resumidas en el spec (6e5 y registro de v7.25 y v7.26). No hay carpeta en `docs/investigacion/` para este día.
- La revisión del estado quedó en `docs/REVISION-2026-09-27.md`.

### Errores y cómo se arreglaron (resumen del día)

| Error | Cómo apareció | Arreglo |
|---|---|---|
| Pruebas sin correr (URL rota) | Revisión del estado | Ruta relativa, `CHROME` opcional (`9bee40c`) |
| Paleta de CLAUDE.md distinta del CSS | Revisión del estado | Dos paletas separadas (`45029bd`) |
| Nombres sin escapar | Prueba de v7.20 | `esc()` y regla nueva (v7.21) |
| Clave `f_name` duplicada | Antes de subir v7.20 | `f_myname` |
| Carretes ilegibles para VoiceOver | Revisión del estado | Texto normal al terminar y `aria-label` (v7.24) |
| Pago con fecha de mañana después de las 6 p. m. | Auditoría | Fecha local (v7.25) |
| Pagos del mes que no sumaban el pago mensual | Auditoría | Salen del motor (v7.25) |
| Mínimo cobrado de más en deudas casi pagadas | Revisión adversarial | Mínimo = lo que el banco puede cobrar (v7.26) |

---

## 2026-09-28

El día con más versiones: de v7.27 a v7.35 (nueve). Wilmer probó la app con varias personas y mandó tres rondas de pedidos. Por la tarde llegó la primera investigación grande con agentes y la decisión de que «Tu plata» reemplaza a Ahorro.

### Madrugada: pedidos del 28 (v7.27, spec 6e7)

**Contexto:** Wilmer probó v7.26 en su iPhone y con varias personas (spec 6e7, `5be90b9`, 00:41). Lo que se construyó (6e7 A):

- **«pequeña» en vez de «chiquita»** en todos los textos, también en `app/guia.html`, la guía de quien prueba (`7b54e9b`, `79dd5ca`).
- **Papel blanco de noche** en el calendario de «Pagos de este mes» y el papelito de la billetera. De noche se veía azul. Script `herramientas/noche_papel.py`: dentro del papel vuelven los píxeles de día (`2d210d2`).
- **Tarrito lleno de noche** con la tinta de día dentro de las monedas, y la animación al llenarse: la tapa salta y cae, rebosan monedas, el tarrito sale y llega uno nuevo (`1fd5955`). Se anima el mismo dibujo; no se dibuja nada nuevo.
- **Filas de «Cuánto va a cada deuda» tocables** (`78e414c`).
- **Datos de ejemplo variados:** cinco escenarios para ver por qué se recomienda cada camino (`00b0710`). Después se corrigieron porque tenían tasas arriba del tope legal y nombres de bancos reales (`c0af580`, `1504d44`).
- **Paso 4 de Armá tu plan, elegir camino:** tocar un cuadro lo selecciona; un solo botón; «Recomendado» como etiqueta. «Bola de nieve» y «Avalancha» llevan «¿Qué es?» y abren una hoja con ejemplo, a favor y en contra (`a9b0633`). Los títulos siguen siendo «La más pequeña primero» y «La más cara primero»: «bola de nieve» es un nombre de EE. UU. y en Costa Rica no hay nieve.
- **Regla de las 40 horas:** se recomienda la más cara primero solo si ahorra una semana de trabajo (40 horas) o más en intereses. El spec dice claro que **es una decisión de producto: ningún estudio da ese número**.
- **Pago al mes sin «extra» confuso** (`265fc86`): varias personas creyeron que «extra» era plata que les sobraba. Desde aquí «extra» queda **solo** para «Me cayó plata extra». Lo de arriba de los mínimos se dice con el monto. Rojo solo para lo que bloquea o hace crecer la deuda.
- **Atrás con el gesto del iPhone y el botón del navegador** (`b0c9bb5`): una entrada del historial por cada cosa abierta. No se programa un gesto propio: con historial, iOS ya lo da, y uno propio iría dos pasos atrás. Si instalada no funciona, se agrega uno como respaldo. Esto sigue sin confirmarse en un iPhone real.
- **Hojas de detalle** (`a7a8e81`): «Hasta que te paguen» abre un recibo (te llega − lo básico − deudas − ahorro − gastos del año = te queda) y «Debés en total» abre un anillo con tabla. El anillo lo pidió Wilmer; la investigación lo apoya para «qué parte del total».
- **Tu plan compara caminos con la misma vara que el paso 4** (menos de una hora de diferencia es «casi lo mismo»; antes usaba 2 horas) (`9c2b02c`).
- **v7.27** (`7a32e1f`, 01:49). Prueba nueva `v727test.py` (58 verificaciones con `assert` y reloj fijo). Idioma 562 = 562.
- **Límite de la investigación:** casi ninguna fuente se pudo leer completa. El proxy del entorno bloqueó la descarga de páginas y todo salió de resúmenes del buscador (registro de v7.27).

**Propuestas con opciones, no construidas (6e7 B):**
- **B1 Recorrido**, opciones 0 a 4. La revisión crítica cambió la recomendación: **esta semana, sin código** (opción 0): para mostrar la app, abrirla en Safari, «Ver con datos de ejemplo» y elegir «Tarjeta cara»; usar la guía como guion. Después, consejos la primera vez que se abre cada pestaña (opción 2). El recorrido por pestaña que Wilmer recordaba no estaba en el repo: desde el 26 ya era el de 3 pasos.
- **B2 Gastos del año:** A (sobre con lo apartado, la 6e6 corregida en ocho puntos), B (solo fecha y ✓) o C (no se recomienda: puede mostrar plata que no existe). Se dice «en 3 meses», no «faltan 3 cuotas»: en Costa Rica «cuota» es palabra de préstamos.

**Decisiones abiertas (6e7 D):** seis colores para el anillo (validados para daltonismo); la barra del salario; «Me cayó plata extra» para lo que queda del pago del mes; «mínimos y cuotas»; probar con 5 personas «la más cara» y «más que los mínimos».

### Revisión adversarial de v7.27 (v7.28, spec 6e7 E)

- Cuatro frentes: matemática, atrás con el historial, interfaz y apego al spec. 14 hallazgos, 12 confirmados (8 distintos). Atrás con el historial: 0.
- **Lo más grave:** la lista de ejemplos seguía en Ajustes después de convertir el ejemplo en datos propios, y **un toque lo reemplazaba todo sin preguntar**. Arreglo: al cargar un ejemplo se guarda una huella; si algo cambió, se pregunta antes (`8ae665a`).
- También: el historial de ejemplo repetía el mismo pago cinco veces sin bajar el saldo (ahora se arma hacia adelante); horas de cada deuda con una sola cuenta por resto mayor (antes 764 h en una pantalla y 763 h en otra); la selección del paso 4 que quedaba vieja; «hasta el 31» en un mes de 30; «Otras N» en el anillo; teclado en los cuadros del paso 4; `noche_papel.py` que se puede correr dos veces sin aclarar otra vez el borde (`d819a1d`, `8ae665a`).
- Una segunda revisión sobre los arreglos encontró uno: «Otras N · 0%». Ahora nunca dice 0 % para plata que se debe (`4bd364a`).
- **Rechazado con razón, para Wilmer:** el botón rojo de las confirmaciones, de noche, tiene contraste 2,4:1. Viene de antes y cambiar el token `--red` requiere su aprobación. Sigue pendiente.
- **v7.28** (`ec00d96`, 03:08). Idioma 565 = 565; `v727test` 73 verificaciones; cada verificación nueva falla con v7.27.

### Mañana: 26 puntos de Wilmer (v7.29 a v7.32, spec 6e8)

**Contexto:** Wilmer probó v7.28 en su iPhone y mandó **26 puntos**. La regla que los une es **cohesión**: «lo mismo se ve y se comporta igual en toda la app, y después de cambiar algo uno vuelve a donde estaba» (spec 6e8).

- **Tanda 1** (`a6366a5`, 07:17):
  - Una hoja abierta desde otra vuelve a la de origen al guardar, cerrar o ir atrás.
  - «Cambiar» lleva al campo exacto (antes abría Ajustes arriba, en tu nombre).
  - **Una sola hoja por deuda**, la misma desde cualquier lugar: «Tu deuda», «Sus datos» con «Cambiar», e historial.
  - Recibo más claro: «Te quedan hasta el {día}» y una nota honesta que dice qué hacer.
  - El dibujo del recorrido salía gigante en pantallas anchas desde que el arte es imagen.
  - «Te recomendamos **pagar** primero…» y el nombre de la deuda que sigue.
- **Tanda 2** (`c935b4d`, 07:43):
  - Cinco reglas de cohesión: una cosa, una hoja; «Cambiar» al campo exacto; volver a la hoja anterior, máximo tres en cadena y sin ciclos; si se ve igual, se porta igual (toda fila que se toca lleva «›»); el texto promete lo que pasa.
  - Las cajitas vacías del álbum también se tocan y dicen cómo se gana.
  - **Gastos del año en una hoja** (la opción B de 6e7 B2, que no cambia la matemática): «Ya lo pagué», «Cada año» o «Una sola vez». El sobre (opción A) sigue pendiente.
  - **«¿Y si…?» con plata de una sola vez:** dice qué deuda queda pagada, a cuál va el resto y cómo anotarlo con «Me cayó plata extra» en dos veces.
  - Puerta blanca de noche en «¿Y si…?».
  - **Ahorro de emergencia por escalones:** una semana de lo básico (lo básico × 12 ÷ 52), un mes, dos, tres. Siempre se muestra el siguiente escalón, para no frustrar.
  - Monedas que rebosan con un signo de moneda de texto en el centro, para que no parezcan huevos.
  - Un sexto ejemplo, «Dos caminos distintos», donde la primera en caer cambia según el camino.
  - **56 frases que rotan** una por día, de tres tipos: consejo, «¿Sabías que…?» (solo datos verificados, con fuente F0 a F7 en el spec 6e8 D) y «Esto es para vos». Revisar cada año `tip05` (topes de interés) y `tip46` (marchamo).
  - **Recorrido nuevo «como la niña Pochita»** (la maestra paciente): 4 tarjetas en Hoy, una vez al entrar, y 2 consejos la primera vez que se abre cada otra pestaña. La tarjeta nunca tapa las pestañas ni lo iluminado. Textos en 6e8 C.
- **Arte nuevo pedido:** prompts para ChatGPT en `arte/prompts/arte-v729.md` (tendedero, dominó, goteras y chanchito con un perezoso) (`0e558ef`).
- **Revisión adversarial de v7.29** (6e8 E, `4468332`): cuatro revisores, 10 confirmados (8 distintos), 1 rechazado. Arreglos: «Borrar todo» con dos hojas abiertas volvía a abrir la de abajo sobre la bienvenida; «¿Y si…?» con lo ya pagado este mes; el recorrido que tapaba lo iluminado (medido a 320, 360 y 390 px); el historial que movía la página; la hoja anterior que ya no existe.
- **v7.29** (`bd6f916`, 08:21). Prueba nueva `v729test.py` (52 verificaciones). Idioma 687 = 687.
- **v7.30** (6e8 F, `df9dade`, 08:56). **Segunda verificación independiente de lo sensible.** Datos (borrar todo, ejemplos, quitar deuda, gastos del año, respaldo): sin hallazgos. «¿Y si…?» con 120 casos por variante, siguiendo la instrucción paso a paso: tres casos no cuadraban (monto exacto para una deuda, varias deudas, todas). Ahora dice cuánto a cada una. Y **«Me cayó plata extra» ya no pierde plata en silencio**: si el monto pasa del saldo, no se guarda y dice cómo repartirlo.
- **v7.31** (`3605553`, 09:08). **Decisión de Wilmer:** el signo de las monedas del tarrito es **¢**, solo en esas monedas. Los montos de la app siguen con ₡. CLAUDE.md lo anota.
- **v7.32** (6e8 G, aprobado por Wilmer el 28; `96bd29c`, `0525628`, 09:44).
  - **Arte nuevo de ChatGPT, aprobado:** tendedero en «Lo que debés, deuda por deuda», calculadora en avalancha, dominó en bola de nieve y el chanchito con un cuadro personalizado de Wilmer (la foto del perezoso con el chanchito). Originales en `arte/aprobadas/4-nuevas-v732/`.
  - **Herramienta nueva `herramientas/noche_nueva.py`:** hace la noche de una pieza nueva sin dibujar. Lee cada píxel como mezcla de dos colores de la paleta y pasa cada color a su valor de noche, medido en las noches aprobadas. Excepciones por pieza (la ropa del tendedero queda celeste; el cuadro con la foto queda como de día). Es idempotente.
  - **El dominó queda mientras se prueban alternativas:** bolinchas o piedras en la quebrada, con 5 personas.
  - **«Datos de ejemplo» siempre en Ajustes** (pedido de Wilmer; reemplaza la regla de 6e7). Con datos propios, avisa que antes conviene «Descargar respaldo» y siempre pregunta.
  - `journey.py` falló una vez corriendo las 13 pruebas en paralelo y pasó sola.

### Tarde: investigación grande y «Tu plata» (spec 6e9)

**Origen** (spec 6e9): feedback de personas reales sobre el paso 2 de Armá tu plan, y el pedido de Wilmer de una pestaña para presupuestar: «regionalización, enfoque de la niña Pochita y ahorros, decirle a la gente qué hacer; sencillo, directo y eficiente; que se enganchen».

- **16:42** `8268f62` y **17:42** `061b552`. **Investigación del 2026-09-28** en `docs/investigacion/2026-09-28/`:
  - Seis informes: captura y OCR, métodos de presupuesto, enganche, contexto tico, paso 2, apps y precios.
  - Un escéptico por informe (`verificacion/`) y dos críticos sobre la versión 1 del spec 6e9 (`criticas/`). Donde un veredicto refuta, manda el veredicto.
  - El `LEEME.md` lista qué cayó y trae dos listas: qué falta para cerrar la beta (A1 antes de repartir, A2 durante, A3 puede esperar) y qué va después o al PRO.
  - Lo que cayó, en corto: Tesseract.js pesa 3–5 MB y baja partes de internet; un Atajo de iOS abre Safari y no la app instalada; el puntito en el ícono no se actualiza sin servidor; ponerle nombre al ahorro de emergencia hace que no se use cuando hace falta; la app sí tenía una racha que se rompe (`onTimeStreak`); «por semana» no tiene estudio a favor (es una apuesta); **los conteos de personas simuladas no son datos**.
  - Primera vez que el proyecto dice por escrito: **el spec no tenía una lista «PRO»; nunca se había decidido cobrar.**
- **16:51** `09fdbc5`. **Decisión de Wilmer: «Tu plata» reemplaza la pestaña Ahorro.**
- **17:41** `6390d74`. Spec 6e9 versión 2, corregida con la revisión adversarial: datos refutados fuera, el puntito en el ícono fuera, los ✓ salen de lo anotado (nunca se marcan a mano), lo básico sin contar dos veces, una quincena honesta y una regla para un PRO.
- **18:22** `941d09a`. **Wilmer aprueba 6e9 A** (el paso 2 nuevo). Lo que queda por defecto mientras decide: al agregar una deuda desde Deudas se mantiene el total, sin aviso.
- **v7.33** (`7e7b50c`, 18:29). **Paso 2 nuevo:** «Entre todas tus deudas, cada mes te toca pagar {mins}. Eso ya va en tu plan.» y «¿Cuánto **más** podés pagar cada mes, además de esos {mins}?». Botón «Nada por ahora». La cuenta (mínimos + lo de más = total) sale una sola vez, en el paso 5. El paso 3 va en una línea. «Cambiar mi pago» habla igual. Aviso cuando el plan no termina nunca. En la versión 1 se había escrito «ya está contado»; se cambió porque «de contado» es un término de tarjeta en Costa Rica. Las pruebas que escribían totales se reescribieron para escribir lo de más.
- **18:37** `a332212`. 6e9 B: qué entra en la fase 1 de «Tu plata» y con qué valores por defecto, que Wilmer aceptó (lo básico en un campo con ejemplos; logros de meses al día como están; sin frase de préstamos por planilla; «por semana» = 7 × el «por día» del recibo, hacia abajo a miles).
- **v7.34**, parte 1 (`585fc6a`, 18:42). **«Tu plata»:** lo que te queda y por semana; «Cuando te pagan, en este orden», con ✓ que salen de lo anotado; un consejo; lo básico con ejemplos; una línea de quincena en la pregunta del salario; el recordatorio del día de pago en el mismo `.ics`; consejos nuevos de la pestaña (clave `money`). Mismo ícono del chanchito para quien buscaba Ahorro. «Presupuesto» no cabía en la barra a 320 px. Prueba nueva `v734test.py`.
- **21:04** `28babdd`. **Plan de pruebas con personas** para la beta, con dos críticas (`docs/investigacion/PLAN-PRUEBAS-BETA.md` y `docs/investigacion/plan-pruebas/`). Espera aprobación de Wilmer.
- **21:22** `880eb10`. **Pedido de Wilmer** con una captura: «demasiado texto, los fonts compiten». La tarjeta «Lo que te queda» queda con el número, una línea y «Ver de dónde sale ›». El resto pasa al recibo.
- **21:28** `910d88e`. `journey.py` da por vistos los consejos de las pestañas, porque con la máquina lenta tapaban el botón de tema. Además, una espera que un comentario se tragaba vuelve a correr.
- **21:32** `c3cabc0` y `96229d7`. **Revisión adversarial de v7.33 y v7.34** (spec 6e9 D): cuatro revisores y un escéptico por hallazgo; 24 confirmados, 11 descartados.
  - **Grave:** después de la bienvenida, Armá tu plan tomaba el pago total de la bienvenida como «lo de más» y **el pago al mes se duplicaba**.
  - **Grave:** recargar (o que iOS recargue la app) dentro de Armá tu plan sacaba a Hoy y perdía lo escrito. Rompía una regla de CLAUDE.md. Ahora el borrador se guarda aparte y no toca los datos hasta «Empezar mi plan».
  - Otros: «Atrás» perdía lo escrito; el {need} del paso 2 pide que terminen los dos caminos; los ✓ solo si lo pagado cubre; «por semana» redondeaba a miles también en dólares.
  - Queda para Wilmer: el ✓ de deudas usa el mes del calendario y el del ahorro, el período de pago.
- **v7.34** (`4b06806`, 21:36). Las 14 pruebas pasan tres veces seguidas con la máquina cargada.
- **21:37** `dfde725`. **Plan de pruebas en una página** (`docs/investigacion/PLAN-PRUEBAS-RESUMEN.md`) y **lista de ideas para un PRO** (`docs/PRO-IDEAS.md`): pareja, respaldo, compra de saldos, cajitas propias, suscripciones, con lo que se puede tomar de la app Spent. Allí queda anotado que **Wilmer descartó el coach humano**.
  - El plan resumido: 7 preguntas, 4 semanas, 5 reglas escritas antes de probar (por ejemplo, «si 2 de 5 escriben el total en el paso 2, cambia la pregunta») y qué no hacer (no mostrar la guía antes, no anotar montos de nadie).

### Noche: pedidos de Wilmer (v7.35, spec 6e9 E)

- **v7.35** (`a974704`, 23:19):
  - «Cambiar» va **antes** del número, para que todos los montos queden en la misma columna.
  - El consejo de Tu plata rota con la frase del día.
  - Papel blanco de noche también en el papelito de los gastos del año y en el avioncito del aguinaldo.
  - **La app sugiere, no ordena** (Wilmer, por la SUGEF): «Te recomendamos…» pasa a «Te sugiero…» y «Recomendado» a «Sugerido», en ES y EN. El aguinaldo dice «Con {amount}, te sugiero: … Diciembre también es para vivir.». El límite legal entre sugerencia y asesoría quedó en investigación.

### Investigaciones del día y dónde quedaron

- `docs/investigacion/2026-09-28/` (seis informes, seis escépticos, dos críticos, `LEEME.md` con las listas de beta y PRO).
- `docs/investigacion/PLAN-PRUEBAS-BETA.md`, `docs/investigacion/plan-pruebas/` (dos críticas) y `docs/investigacion/PLAN-PRUEBAS-RESUMEN.md`.
- `docs/PRO-IDEAS.md`.
- Las revisiones adversariales de v7.27, v7.29 y v7.33–v7.34, resumidas en el spec (6e7 E, 6e8 E y F, 6e9 D).

---

## 2026-09-29

De v7.36 a v7.49 (catorce versiones). Tres frentes a la vez: el respaldo cifrado entre teléfonos (lo más grande hasta ahora), el borrador del presupuesto PRO y el arte (tarrito y casa). Cada frente pasó por revisiones con agentes. Es el primer día en que los arreglos de una revisión traen regresiones que otra verificación atrapa.

### Madrugada: investigación del PRO y decisiones (00:10–02:57)

- **00:10** `712d1c6`. **Investigación para el PRO** en `docs/investigacion/2026-09-29/`. Tres temas, cada uno con dos informes (A y B), un escéptico y una síntesis (los archivos dicen 2026-09-28; se subieron el 29):
  - **Presupuesto guiado, de pareja y con coach** (`presupuesto-SINTESIS.md`). No armar un flujo largo (el informe A tenía 14 pantallas). Lo siguiente es una pregunta al cierre del período, «¿Te alcanzó?». Pareja: probar antes de construir. Coach de reglas en el teléfono, una regla por vez, **sin felicitar** (un estudio en México vio subir la morosidad al felicitar a clientes de bajo riesgo). Repartir según lo que gana cada uno no tiene estudio contra el 50/50. No se encontró ley tica sobre «asesoría financiera personal».
  - **Protección de datos** (`seguridad-SINTESIS.md`). Las fintech no cayeron por el cifrado sino por gente, accesos y promesas exageradas. Lo que más protege cuesta US$0: doble factor fuerte y cero scripts de afuera. Para el PRO: números **cerrados** en el servidor, con una llave que vive en los teléfonos. Lo difícil es recuperar. Detalles técnicos que pesaron después: el enlace de WhatsApp abre Safari (datos aparte de la app instalada), así que mejor un código corto; en Safari los datos se borran tras 7 días sin abrir; sin bibliotecas de cifrado (lo necesario ya viene en Safari). Nunca prometer «nivel bancario» ni «100 % seguro».
  - **Leer correos y comprobantes** (`comprobantes-SINTESIS.md`). En la beta, nada nuevo: «Pegar» el mensaje del banco y juntar muestras reales. Lo más útil no es el recibo del súper sino el estado de cuenta de la tarjeta. Ni la API completa de Gmail ni IMAP. FinanceKit (Apple Pay) no existe en Costa Rica. Choca con el spec 6e9 B, que decía «nunca OCR en la nube».
- **02:57** `86bc41c`. **Decisiones de Wilmer** (spec 6e9 C y F):
  - **Regla PRO reescrita.** Wilmer: «Hay que hacerlo, reescribamos». Queda: «Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios ni los logros, y nada de lo que se paga da stickers ni logros. El respaldo a mano (el archivo) sigue gratis y la app recuerda hacerlo. El respaldo automático, varios teléfonos y la pareja son PRO, porque necesitan un servidor que cuesta. Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis.»
  - **Cifrado de punta a punta con recuperación.** Wilmer: «siempre y cuando podamos recuperar los datos del usuario». Tres formas de recuperar sin que Homecoming tenga la llave: otro teléfono, una clave de rescate o Face ID (solo si funciona instalada). Se descarta por ahora que Homecoming guarde una copia de la llave.
  - **Fotos y comprobantes en la nube:** no se construye ni se anuncia por ahora. Si algún día una foto sale del teléfono, la persona lo acepta antes (Ley 8968).
  - **Prueba con 5 parejas:** sí, pero solo con todo construido y probado (respaldo, invitación, dos teléfonos, clave de rescate, teléfono nuevo, separación).
  - **Abogado y SUGEF o CONASSIF:** Wilmer no consulta todavía. Se construye igual; **no se cobra nada antes de consultar**.

### Tarrito nuevo (v7.36, v7.39 y v7.41)

- **v7.36** (`72e688f`, 04:32). Wilmer generó en ChatGPT un tarrito nuevo, vacío y lleno, con lentes oscuros, nariz y sonrisa. Originales en `arte/aprobadas/tarrito-v736/`. Se llenaba **moneda por moneda**, con la tapa aparte.
- **v7.39** (`92d34ef`, 05:59). Las monedas que rebosan son la moneda sola de ChatGPT, con ¢ encima como texto.
- **07:59** `90231ff`. Se guardan en `arte/pendientes/` las imágenes de niveles que mandó Wilmer, sin integrar.
- **v7.41** (`4ff8bf5`, 08:17). **El tarrito se llena por niveles generados en ChatGPT:** vacío, 7 niveles intermedios (24 a 74 % del vidrio) y lleno. Reemplaza el «moneda por moneda», que Wilmer vio «como tapado con Paint». Cada nivel se alinea con el vacío aprobado moviendo y escalando la imagen entera (`herramientas/tarrito_niveles.py`). Nunca se muestra el lleno antes de llenarse. Faltan un nivel bajo (12 %) y uno alto (87 %).
- **Ronda de cierre del tarrito** (11:27, `98f15f3`, spec 6e9 G). Tres arreglos de código que devuelven lo aprobado: la tapa se corta siguiendo su borde (quedaba una rayita sobre el vidrio); de noche, lo que está sobre una moneda queda como de día (la nariz del 70 % salía mitad crema); el trazo de las monedas sin halo crema. Antes y después en `arte/pendientes/tarrito/antes-despues-v743.png`. **Sigue siendo imagen:** los 7 niveles traen la línea unas 3 veces más gruesa que el vacío y el lleno. Wilmer los tiene que pedir otra vez (prompts en `docs/investigacion/2026-09-29/presupuesto-cierre.md`, sección 3).

### Respaldo cifrado y otros teléfonos (v7.37, spec 6j)

**Decisión de Wilmer:** «sí a la opción B y construyamos inmediato». Es PRO, pero en la beta queda abierto para todos y no se cobra.

- **v7.37** (`1ca90b4` y `aebcf9f`, 04:50).
  - **La llave es la clave de rescate:** 20 bytes al azar, mostrados como 32 letras y números en 8 grupos de 4. De ella salen, con HKDF-SHA256 de WebCrypto (sin bibliotecas), el número de la bóveda, la contraseña del servidor y la llave AES-GCM de 256 bits.
  - **El servidor** guarda solo el paquete cerrado, un número de versión y la huella de la contraseña. No hay cuentas, ni correo, ni nombre. Es una función de Netlify con Netlify Blobs (`servidor/boveda.mjs`, publicado por `netlify/functions/sync.mjs`; `servidor/local.mjs` es la misma lógica en memoria para las pruebas). Se eligió Netlify porque ya estaba conectado; la investigación había comparado Cloudflare y Supabase.
  - **Otro teléfono:** un código de 10 caracteres que vence en 10 minutos y sirve una vez. No se usa un enlace de WhatsApp porque en iPhone abre Safari.
  - **Qué se comparte:** el plan (salario, deudas, pagos, ahorro, gastos del año, aguinaldo, moneda, logros). **Qué no:** idioma, tema, tu nombre, consejos vistos y el recorrido.
  - **Fusión de tres vías** con la última versión común: listas se juntan elemento por elemento; los saldos suman lo que bajó en cada teléfono; en lo demás gana el último.
  - En Ajustes, «Respaldo y otros teléfonos»; en la bienvenida, «Ya uso Homecoming en otro teléfono». Activar pide confirmar los últimos 4 caracteres de la clave.
  - La app pide `navigator.storage.persist()`. En iPhone hay que tener la app instalada.
  - El service worker no guarda `/api`.
  - Prueba nueva `synctest.py` (40 comprobaciones con el servidor local).
  - Falta probar en un iPhone real y en el servidor de Netlify de verdad.

### Presupuesto PRO, borrador aparte (v7.38 y siguientes, spec 6k)

- **05:44** `dec4dea`. **Spec 6k.** Wilmer: «Quiero verlo. Aunque sea un draft. Tiene potencial para el PRO». Es una página aparte, `app/presupuesto.html`, que **no toca la app**: guarda en su propia llave y solo lee los datos de Homecoming para empezar. Solo en español. **No aprobado.** La forma sale del Excel privado del presupuesto familiar de Wilmer, sin sus montos.
  - Solo yo o en pareja; ingresos por mes, quincena o semana; gastos en 6 grupos; de quién es cada gasto y quién lo paga; quincenas; los próximos 6 meses con el sobre de los gastos del año; «Te sugiero» con una sugerencia a la vez y **nunca felicita**; CSV para Excel.
- **v7.38** (`27b6628`, 05:51). **Arreglo del service worker:** abrir otra página (guía, encuesta, presupuesto) se guardaba encima de la app en la caché. Sin internet, la app podía abrir otra página.
- **05:54** `e8570e5`. Filas compactas que se abren al tocarlas.
- **06:42** `1f57918`. **Decisión de Wilmer:** lo de los dos se reparte por porcentaje de lo que gana cada uno, por defecto. Sus palabras: «siempre va a haber disparidad económica y eso es lo único que lo equipara». Opciones: según lo que gana, mitad y mitad, u otro porcentaje.
- **07:58** `d619bdd`. **Prueba independiente** `presupuestocheck.py`: 512 escenarios contra un modelo escrito desde el spec. Ese día fallaba en 3 puntos.
- **09:02** `a8a7dbc`. **Revisión del presupuesto con agentes** (ultracode): 16 hogares, 512 escenarios, cuatro revisiones y tres verificadores por lote. 133 hallazgos, **79 confirmados, 28 problemas**. **La matemática cuadra** (40.869 comparaciones, diferencia ₡0). Los problemas estaban en las sugerencias, en cómo se leen los números escritos y en un toque que se perdía. Síntesis: `docs/investigacion/2026-09-29/presupuesto-revision-SINTESIS.md`. Decisiones D1 a D15 para Wilmer (sección 5 de la síntesis).
  - Ejemplos de lo encontrado: «45000,50» se guardaba como cuatro millones y medio (la página borraba la coma); escribir y tocar «Listo» necesitaba dos toques porque la página se volvía a dibujar; cuando faltaba plata, la sugerencia podía mandar a recortar la pensión alimentaria o el alquiler (eso es D2).
- **09:10** `6eab4a1`. Arreglos sin decisión: montos con decimales como en la app, el primer toque ya no se pierde, un solo porcentaje, colones enteros antes de sumar, «Empezar con mis números» como la app, una columna a 320 px, etiquetas, CSV sin fórmulas. Prueba nueva `presupuestotest.py`.
- **10:37** `ca11cdd`. **Ronda de cierre del presupuesto** (tres verificadores y un cazador de regresiones; `docs/investigacion/2026-09-29/presupuesto-cierre.md`): de 15 arreglos, 12 cierran. «El primer toque» quedó dudoso (en Safari nadie lo probó) y trajo 4 regresiones con una causa. «Colones enteros» y «etiquetas» no cerraban.
- **10:44** `67f1cb4` y `461821c`. Tanda 2: **en pareja, la parte de cada uno de lo compartido se redondea una sola vez** (la de uno al colón; la del otro es el resto), así ya no se va ₡1 entre pantallas (regla 10). Al salir de un campo, todo lo que depende de él se pone al día sin volver a dibujar.
- Dos cambios de pantalla que entraron sin anotarse se anotaron después: la fila automática de gastos del año con borde punteado y «Quitar» con 44 px. Wilmer decide si el punteado queda.

### La casa de la bienvenida se mueve (v7.40, spec 6e9 H)

- **v7.40** (`2745cee`, 06:58). Pedido de Wilmer (punto 9). La mecedora se mece despacio; el arbusto y el agave como con viento suave, sin ir al mismo ritmo. La planta de maceta queda quieta (al moverse se vería el corte). Con «reducir movimiento» no se mueve nada.
- **Cómo se hizo sin dibujar (regla 8):** Wilmer generó en ChatGPT la casa sin mecedora ni plantas. Las piezas se recortan de la casa aprobada, usando la diferencia con la casa sin piezas como molde. Las piezas sueltas que también generó no se usaron (venían más grandes, corridas y cortadas). De noche, el relleno pasa a noche con una tabla de colores aprendida de la pareja día/noche aprobada. `herramientas/casa_v740.py`.
- Prueba nueva `v740test.py`: fondo más piezas reproduce la casa aprobada con el mismo error de compresión de antes.

### Revisión del respaldo con agentes (v7.42 y v7.43)

- **10:04** `2df6066`. **Revisión del respaldo** (ultracode): cinco revisores (cifrado, servidor, fusión, pantallas, arte) y tres verificadores por hallazgo. **37 hallazgos confirmados.** Síntesis: `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`.
  - **Hallazgo central:** con un solo teléfono la matemática cuadra. **Lo que la rompe es el respaldo compartido:** 11 fallas donde el saldo deja de cuadrar con los pagos o un pago se pierde en silencio.
  - Ningún revisor tenía asignada la matemática. Quien sintetizó corrió por su cuenta `mathcheck.py`, `presupuestocheck.py` y las pruebas de escenarios: todo en verde.
  - Dos escenarios nuevos, verificados una sola vez: cargar datos de ejemplo con el respaldo encendido **reemplaza los datos reales en todos los teléfonos** (crítica); restaurar un archivo con el respaldo encendido borra el pago que la pareja anotó después (alta).
  - **Recomendación: no ofrecer «Conectar otro teléfono» a la beta** hasta cerrar los paquetes de la sección 5 de la síntesis.
- **v7.42** (10:04). Arreglos sin cambio visible:
  - `16c8414` **syn-01:** la versión común se guarda apenas se aplica lo del servidor, antes de subir. Si la subida se cortaba (red móvil mala o iOS que suspende la app), lo del otro teléfono se contaba dos veces.
  - **syn-11:** el teléfono se desconecta solo si la bóveda dice que no existe, confirmado con otra consulta. Antes, un 404 de otra página (un deploy sin la función) apagaba el respaldo y borraba la clave.
  - **syn-10:** «Sacar a los otros teléfonos» espera al respaldo en camino.
  - `e476838` **syn-07 y syn-08:** lo que el plan compartido no trae no se queda en este teléfono; los logros se unen en tres vías y uno deshecho no vuelve.
  - `488836c` **art-04 y art-05:** el service worker baja la app una sola vez por versión (antes dos, unos 3,6 MiB de más) y nunca guarda una respuesta de error encima de la app.
  - Prueba nueva `syncfix.py`: cada caso falla con v7.41.
- **v7.43**, tanda 2 (10:18–10:19):
  - `419df29` **syn-05:** Armá tu plan junta al terminar lo que llegó del otro teléfono mientras estaba abierto.
  - `81a1263` **syn-06:** las hojas guardan solo los campos que cambiaste. Antes, cambiar el nombre de una deuda pisaba el pago que acababa de llegar.
  - `62deaec` **syn-13:** lo que llega no vuelve a dibujar Armá tu plan ni borra lo que estás escribiendo.
  - `c7ce38e` **syn-09, regla nueva: lo borrado gana.** Si un teléfono borra una deuda, un pago o un gasto del año y el otro lo cambió a la vez, gana el borrado. Antes, una deuda pagada y borrada volvía con el saldo viejo. **Wilmer puede pedir lo contrario.**
- **11:25** `9e45eba`. **Verificación adversarial de v7.42** (tres verificadores, 720 guiones de red deterministas por versión, 132 corridas de fuzz). La fusión de v7.42 nunca quedó peor que la de v7.41. Pero **salieron dos regresiones**, arregladas en v7.43:
  - `eb0d267`: «Sacar a los otros teléfonos» con un respaldo en camino. v7.42 esperaba antes de guardar la clave nueva: si la app se cerraba, la clave se perdía; si en ese rato tocabas «Apagar» o «Borrar todo», el respaldo se volvía a encender solo. Ahora la clave nueva se guarda al tocar «Confirmar» y, después de esperar, gana lo que hiciste después.
  - `c65d5ef`: el service worker trataba una redirección como error y mostraba la copia guardada. Si el sitio redirige algún día, la app quedaba congelada. Hoy el sitio no redirige (revisado con curl).
  - Dos fallas que ya estaban en v7.41 quedan sin arreglar: si se pierde la respuesta del PUT que crea la bóveda y después anotás un pago, el pago se pierde; si el mismo pago se deshace en los dos teléfonos antes de sincronizar, la cuenta no cuadra.

### Lo que llega de otro teléfono o de un archivo (v7.44 a v7.46)

- **v7.44** (`9ab218b` y `e67b851`, 11:36). **cri-03: la regla 6 ante datos compartidos.** Quien tiene la clave o manda un código puede subir cualquier dato. En v7.43 seis campos (moneda, ids, fechas, camino, aguinaldo y la clave dentro de un código) llegaban a la pantalla como HTML sin `esc()` y **ejecutaban código en el otro teléfono**. Ahora `esc()` va en 34 lugares y una clave con forma rara se rechaza. Con datos válidos el HTML es idéntico byte a byte en las 4 pestañas, 13 hojas y 6 ejemplos. Prueba nueva `seguridadtest.py` (7 inyecciones reales que fallaban en v7.43).
- **v7.45** (`3c4c611` y `6cc7014`, 13:02). **Validar lo que llega** (`okShared` y `okFile`), con los textos de error que ya existen. Un análisis con agentes sacó el esquema de cada campo desde las 60 versiones de git y lo probó contra 3.994 estados reales: 0 rechazos legítimos y 68 casos malos rechazados. Además:
  - Un plan con la clave `__proto__` cambiaba el prototipo del plan fusionado. Ahora se ignora.
  - Un pago sin fecha válida tumbaba la app en los dos teléfonos, también al recargar.
  - Restaurar un archivo con un idioma que no existe tumbaba la app.
  - Un monto de 309 dígitos o más se guardaba como infinito; ahora cuenta como 0.
- **v7.46** (`04a43e2` y `5ae43bf`, 16:31). **Verificación de v7.45** con 21 agentes: 9 hallazgos, ninguno refutado (`docs/investigacion/2026-09-29/v745-verificacion.md`). La validación no rechazaba nada real, pero:
  - **T2:** el tipo de deuda con comillas todavía ejecutaba código en la hoja de la deuda. Ahora se revisa y se escapa.
  - **T1:** un id llamado `constructor` dejaba Hoy, Deudas y Tu plata en blanco. Se rechaza.
  - **B1:** el teléfono revisaba su propia copia común y un dato viejo trababa el respaldo para siempre. Ya no la revisa.
  - **R2:** fechas viejas escritas a mano («29/09/2026», de versiones sin selector de fecha) se aceptan.
  - **R1:** una moneda o un camino de una versión futura se aceptan si son texto corto y seguro.
- **Quedan para Wilmer:** un texto propio para «lo que llegó está dañado», la CSP `connect-src 'self'`, rangos de números y un tope de tamaño del plan. También si los próximos pasos cerrados se comparten entre teléfonos.

### Tarde y noche: botones y márgenes (v7.47 a v7.49)

- **v7.47** (`1bc30e1`, 20:59). Wilmer mandó una captura del iPhone: en «Hasta que te paguen» los «Cambiar» no quedaban en columna, porque cada uno iba pegado a su monto. Ahora los montos tienen el mismo ancho, alineados a la derecha. Prueba nueva `botonestest.py`: todos los botones de la app a 320, 360 y 390 px, de día y de noche (falla con v7.46).
- **v7.48** (`d7e9f1f`, 21:16). Wilmer aprobó con «si dale»: los dos botones de «Orden de ataque» llenan el ancho; a 320 px van uno debajo del otro, del mismo ancho.
- **v7.49** (`fb15e88` y `249e61a`, 22:01). Wilmer pidió revisar formularios y hojas en tamaños de iPhone (SE, 13/14, Pro Max y 320). Las 16 hojas y los 6 pasos de Armá tu plan tienen el mismo margen (22 px por lado). Único desfase: el campo de fecha medía 50 px y los demás 48. Ahora 48. **Nuevo: el agente `revisor-iphone`** (`.claude/agents/revisor-iphone.md`), que corre `margenestest.py` y `botonestest.py`, mira las capturas y compara con las de Wilmer. Solo informa.

### Noche: dónde vive el presupuesto (22:35)

- `6a1d7e0`. Pedido de Wilmer: un prototipo gráfico de dónde meter el presupuesto en la app. Cinco opciones (síntesis en `docs/investigacion/2026-09-29/presupuesto-donde-SINTESIS.md` y tres informes: otras apps, evidencia y mapa de la app):
  - **A:** tarjeta «Tu mes» arriba de Tu plata, que abre una hoja (recomendada para la beta, después de probar con 5 personas).
  - **B:** Tu plata en tres partes.
  - **C:** quinta pestaña (no: a 320 px «Presupuesto» no cabe).
  - **D:** Tu plata pasa a ser «Tu mes» (más adelante, si la beta lo pide).
  - **E:** adentro de Hoy (no como casa del presupuesto).
  - Hallazgo de paso: la quincena confunde a quien cobra al mes (el borrador mostraba un faltante en rojo que no ayuda).
  - Hay una página con maquetas publicada como artifact privado (el enlace está en la síntesis).

### Investigaciones del día y dónde quedaron

- `docs/investigacion/2026-09-29/presupuesto-SINTESIS.md`, `seguridad-SINTESIS.md`, `comprobantes-SINTESIS.md` (con sus informes A, B y verificación).
- `docs/investigacion/2026-09-29/presupuesto-revision-SINTESIS.md` y `presupuesto-cierre.md` (también trae la ronda de cierre del tarrito).
- `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`.
- `docs/investigacion/2026-09-29/v745-verificacion.md`.
- `docs/investigacion/2026-09-29/presupuesto-donde-SINTESIS.md` y sus tres informes.

---

## 2026-09-30 (hasta las 22:00 UTC)

Un día de revisiones grandes y de la primera persona real. Sale una sola versión, v7.50, sin cambio visible. Lo más importante del día no es código: es la sesión de Wilmer con una beta tester real y la palabra que desde entonces dirige el proyecto, **«intuitivo»**.

### Madrugada: presupuesto A contra D y revisión del código (00:36–01:54)

- **00:36** `1c5561d`. **Investigación A contra D** (`docs/investigacion/2026-09-30/presupuesto-A-vs-D-investigacion.md`): ¿el presupuesto es una tarjeta que abre una hoja (A) o la pestaña misma es el presupuesto (D)?
  - Nadie ha comparado esas dos formas en apps de finanzas. Lo que hay son principios (NN/g) y estudios con personas de baja alfabetización en India: **pocos niveles, listas planas y etiquetas claras**.
  - D no esconde menos que A: esconde otras cosas (el ahorro, los gastos del año, el aguinaldo).
  - Reorganizar cuesta más con más usuarios. Si D va a pasar, conviene decidirlo antes de la beta amplia.
  - **Veredicto: híbrido.** Construir A de forma que pasar a D sea cambiar nombre y orden; decidir con la beta pequeña.
  - Muchas fuentes estaban bloqueadas desde el entorno. El informe marca cada dato: [V] leído, [R] solo resumen del buscador, [I] inferencia, [NV] no verificado.
- **00:37** `e442bbc`. `.gitignore` deja fuera `.claude/settings.local.json`.
- **01:54** `3e01769`. **Síntesis del 30** (`docs/investigacion/2026-09-30/SINTESIS-presupuesto-y-revision.md`). Junta tres cosas:
  - **39 personas simuladas** probaron prototipos de A y D: 32 prefirieron D. **El número exagera:** el prototipo tenía errores que perjudicaban sobre todo a A, y «no son personas, son el mismo modelo haciendo de personas». Lo que sí se repitió en A y en D: el ahorro se lee mal («₡60,000» parece lo ahorrado y es lo que se aparta al mes); el ahorro tiene dos nombres; «mínimos», «tu plan» y «+ ₡84,500 más» no se entienden (con préstamos la gente dice «cuota»); «salario» y «el 24» no calzan con quien cobra por quincena, pensión o ingreso variable; quieren una orden con verbo y monto en Hoy; un número que no cuadra quita la confianza en toda la app.
  - **Revisión del código R1–R10 sobre v7.49** (`docs/investigacion/2026-09-30/revision-codigo/`): diez revisores (matemática en todas las pantallas, fechas, estado y guardado, respaldo, seguridad, idioma, hojas y navegación, formularios, PWA y service worker, accesibilidad). **70 hallazgos.**
    - **Salió limpio:** no hay XSS aunque se salte la validación; 779 claves en español y 779 en inglés con los mismos `{x}`; ningún gris baja de 4,5:1; `simulate` coincide con `mathcheck.py`.
    - **Graves que necesitan spec (lista 2a):** un pago cuenta en el mes de su fecha y no en el de la cuota (pagar el 30 la cuota del 5 hace que la app la siga pidiendo); un pago menor que el mínimo cuenta como «pagado» y «a tiempo»; «¢150.000» se guarda como 150; si Safari bloquea el almacenamiento, la app dice «Pago registrado» y pierde todo; datos con forma rara dejan la pantalla en blanco.
    - **Sin cambio visible (lista 2b):** robustez del respaldo, recargar en la bienvenida y en Armá tu plan, atrás, fechas (vence el 31 en meses cortos, el aviso del aguinaldo cada año), frases armadas en el código, accesibilidad. Esta lista se construyó como v7.51, el 1 de octubre (fuera de esta parte).

### Madrugada: la app en inglés y los campos raros (03:30–04:06)

- **03:30** `12b0414`. **Prueba de la app en inglés con 40 agentes** (`docs/investigacion/2026-09-30/ingles/LEEME.md`). Diez áreas; cada una con un tester, un adversario, un crítico y un sintetizador. **100 hallazgos:** 1 alto, 27 medios, 72 bajos. 87 cambian algo visible y los aprueba Wilmer; 13 no.
  - Muchos no son del inglés: pasan igual en español.
  - Temas: montos escritos «a la inglesa» («900K» en el salario se guardaba como ₡900 y regalaba 5 logros); moneda en dólares u otra (diferencias de $1 entre pantallas, «$-0», topes de la otra moneda); **no hay un estado final «libre de deudas»** (Hoy dice a la vez «Nothing else to do» y «Build your plan»); `justPaid` que nunca vuelve a `false`; hojas que abren donde quedó la anterior.
  - Decisión de fondo que queda para Wilmer: ¿la beta ofrece $, € o £, o solo ₡?
- **04:06** `32c56fc`. **Campos con letras y números raros, 25 agentes** (`docs/investigacion/2026-09-30/campos/PLAN.md` y ocho verificaciones por grupo). Ocho grupos intentaron romper los campos.
  - **49 hallazgos confirmados y 2 plausibles.** Ninguno deja la app en blanco ni ejecuta HTML: **`esc()` aguantó en todos**.
  - Lo grave: datos que se pierden sin aviso (una deuda llamada «Todas mis deudas» se borra sola); matemática que se rompe en silencio (una tasa con letras queda en 0 %; «325000+325000» se guarda como 325 mil millones); stickers regalados para siempre que viajan al otro teléfono; un archivo o el otro teléfono pueden meter montos negativos o moneda «9».
  - **Seis causas raíz.** La principal: `num()` adivina. Cuando no entiende un texto devuelve 0 o un número equivocado, y casi ningún «Guardar» revisa si lo entendió.
  - Dos listas: **(a)** sin cambio visible, se hace ya; **(b)** necesita spec y aprobación (mensajes nuevos, topes, largo de nombres).

### Mañana: v7.50 (04:13–05:01)

Catorce arreglos de la lista (a), **un commit por arreglo**, cada uno con su caso en la prueba nueva `pruebas/campostest.py` (cada caso falla con v7.49). Quien escribe bien no nota nada; no hay texto nuevo.

- a1 `557af4a`: una deuda que la persona llamó «Todas mis deudas» ya no se borra al revisar el plan (manda la marca `onb`, no el nombre).
- a2 `9054c8d`: pagos imposibles (20 dígitos, un IBAN pegado) no se guardan; «Deshacer» devuelve el saldo exacto.
- a3 `01e5b7b`: lo que llega de un archivo o del otro teléfono se revisa por rango (montos negativos, horas en 0, monedas con dígitos).
- a4 `f5539a9`: «¢150.000» se lee como ₡150.000.
- a5 `99255aa`: el ahorro ya no dice «undefined NaN» ni un año de 5 cifras.
- a6 `ca42a0b`: nunca «₡-0».
- a7 `8c6861c`: nombres sin caracteres de control ni invisibles (U+202E da vuelta el texto); el `.ics` y el CSV los quitan también de datos viejos.
- a8 `44cebb7`: un nombre con {llaves} o «1 horas» ya no cambia la frase (`t()` en una sola pasada).
- a9 `6d600e7`: editar una deuda en Armá tu plan no corrompe el saldo (ya no se escribe «1e+25»).
- a10 `f698d96`: la clave y el código se pueden pegar tal como los da la app (rayas, puntos, comillas, espacios invisibles, dígitos anchos).
- a11 `47984b5`: el paso 5 no inventa «pagos anotados».
- a12 `96c92f5`: «Deshacer» en el ahorro quita los stickers que dio ese movimiento.
- a14 `ded370a`: el día de pago con decimales se redondea igual en todas partes.
- a13 `5abde4b`: el borrador del presupuesto no muestra ∞ ni saca basura al CSV.
- **v7.50** (`cb79a7d`, 05:01): caché, nota del spec y prueba nueva en CLAUDE.md.
- **Ojo para quien siga:** la verificación de v7.50 (hecha el 1 de octubre, fuera de esta parte) encontró que a1 y a3 tenían defectos. Parte de a3 se deshizo en v7.51 y espera el visto bueno de Wilmer (spec, nota v7.50, correcciones V750-2, V750-8 y V750-9).

### La primera beta tester real (05:59 y 14:50)

- **05:59** `9ae387f`. **Relato de Wilmer** en `docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`. Es la primera observación de una persona real con v7.4x. Lo contó de memoria; no hay grabación.
  - **Quién:** una mujer de más de 60 años, con anteojos, sin salario (vive de una renta), con una deuda pequeña e informal. No es el perfil típico de la beta, pero es una muestra buena.
  - **Qué pasó, en orden:** la app le salió en inglés y no supo cambiarla; en las tres preguntas no entendió «los mínimos», «el plan» ni qué monto poner, y la pregunta del salario no le calzaba; comentó que había **mucho texto**; en Hoy leyó el primer paso del recorrido, no vio «Saltar» ni «Siguiente», tocó la pestaña Hoy y volvió a lo mismo; no sabía que la pantalla seguía hasta ver «próximos pasos» cortado; no entendió los consejos de cada pestaña; Armá tu plan fueron «muchas cajas»; la letra pequeña competía (Wilmer, con vista 20/20, también lo vio confuso); **elegir camino fue lo peor**, «cantidades grandes de texto» con términos confusos; Progreso con los datos de ejemplo era larguísimo.
  - **Lo que Wilmer concluye:** tener que explicar cada pantalla fue frustrante, incluso para él; cuando la app salga él no va a estar al lado; si a una persona de 60 le cuesta, una de 20 o 30 se va a sentir abrumada. Quiere una app que se entienda de forma intuitiva, con mucho menos texto, sin repetir, directa. Acepta varias iteraciones. Sobre elegir camino: **«este es el tipo de situación que quiere eliminar»**.
  - **Qué prueba y qué no:** prueba que el primer uso no se sostiene solo; no prueba cuánto texto sobra ni dónde.
- **14:50** `a7bea48`. **Segunda ronda de respuestas de Wilmer:**
  - Fue en un iPhone 17 Pro Max, con la app instalada (no Safari).
  - Vio «mínimos» en Tu plan y en Deudas, no en las tres preguntas.
  - Usó los ejemplos «Dos caminos distintos» y el de tarjetas.
  - El ícono de Tu plata le pareció una medusa o una campana.
  - Ajustes la confundió entera.
  - **La palabra que dirige el proyecto: «intuitivo».**
  - Preguntó si se pueden meter **minicuotas y tasa cero**. Su hija tiene muchas compras así, se siente abrumada y ya hizo una bola de nieve por su cuenta. Wilmer la describe como **el perfil óptimo de la app**. Hoy la app no tiene forma de anotar una compra a cuotas sin intereses como algo distinto de una tarjeta. Es una decisión de producto que va al spec.

### Simplificar: medir antes de recortar (09:39 y 21:22)

- **07:48** `792bd49`. `presupuestocheck.py` espera 250 ms antes de cada descarga del CSV (la prueba fallaba por tiempo, no por la app).
- **09:39** `4faaafb`. **Simplificar, fases 1 y 2** (`docs/investigacion/2026-09-30/simplificar/LEEME.md`), sobre v7.50. 14 agentes: 4 midieron, 4 volvieron a medir por su cuenta, 4 investigaron, un escéptico y un crítico de completitud. Nadie propuso textos todavía.
  - **Cantidad:** antes de hacer nada, una persona nueva lee **553 palabras**. Hasta anotar el primer pago: unas 1.290 palabras, 22 pantallas y 22 decisiones. Hoy a 320 px mide 3,7–4,3 pantallas y casi no cambia con el uso. Progreso: el 79 % de sus palabras es la lista de 26 logros.
  - **Letra y color:** el **89 %** de las palabras está bajo 16 px; el tamaño más usado es 13 px; la app no sigue el tamaño de letra del iPhone; el 66–80 % del texto es gris (pasa 4,5:1 pero nunca 7:1, lo recomendado para vista mayor).
  - **Palabras:** las frases son cortas y fáciles (7 palabras en promedio). **El problema no es la gramática: es cantidad, tamaño, gris y palabras de banco sin explicar.** «Mínimo» sale en 11 pantallas y se explica en 1. Un préstamo tiene 5 nombres en 4 pantallas. «Plan» tiene 4 significados. Las horas tienen 4 nombres. El ahorro de emergencia, 4. Los dos caminos, 4 o 5. «Día de pago» quiere decir dos cosas.
  - **Lo que le pasó a la tester, explicado con medidas:** «Español» está al final de la bienvenida, en gris de 15 px, y no se ve sin bajar; después de «Begin» no hay forma de cambiar el idioma. La capa del recorrido no bloquea los toques. **Tocar una pestaña cierra el recorrido sin aviso, lo marca como visto y no vuelve nunca.** No hay señal de que la pantalla sigue.
  - **Evidencia filtrada por el escéptico.** Sólido: la letra pequeña y gris les cuesta a los mayores; mostrar menos ayuda a quien maneja poco los números; un número sin referencia es difícil de juzgar. Con cuidado: «sin recorrido al entrar» (no es «quitarlo», es un recorrido corto que no se rompa). **No creer:** «máximo 110 palabras por pantalla» (ningún número de palabras es defendible) y las 39 personas simuladas.
  - Falta una línea base con personas reales y saber cómo le dice la gente de aquí a «mínimo», «cuota», «saldo» y «tasa».
- **21:05** `af47c78`. `.gitignore` deja fuera `.claude/worktrees` (copias aisladas de los agentes).
- **21:22** `6ed1d74`. **Simplificar, fase 3: el abanico** (`docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md`). Seis frentes, cada uno con propuesta y maquetas, dos personas simuladas (la tester y su hija), un crítico y una síntesis, más un informe de minicuotas:
  - **F1 Letra y contraste** (A mínima, B tres tamaños, C sigue al iPhone). Ninguna hace la app más intuitiva por sí sola: dejan leer mejor lo que igual no se entendía.
  - **F2 Primer uso** (A mínima, B «primero las horas», C guiada con «Hoy hacé esto»). Las dos personas simuladas eligen C.
  - **F3 Un nombre por cosa** («cuota» o «mínimo», «horas de trabajo» o «de tu vida», sin apodos de los caminos).
  - **F4 Una cosa grande por pantalla** (Hoy, Progreso y elegir camino).
  - **F5 Ajustes.**
  - **F6 Tu plata: ícono y pestaña** (bolsa, billetera u otros; si lleva ¢).
  - **Minicuotas** (`fase3/minicuotas.md`): hoy se pueden anotar como tarjeta al 0 % y el motor las calcula bien, pero nadie lo adivina. Dos trampas: con «No la sé» la app pone 36,48 % y la compra a tasa cero pasa delante de la tarjeta cara; y el pago mínimo de la tarjeta ya trae las cuotas, así que anotarlas aparte cuenta doble. Ojo con el nombre: en un banco grande, «Minicuotas» sí cobra intereses y «Tasa Cero» no. Opción recomendada: un tercer tipo «Compra a cuotas» con 3 cajas. Antes de todo: ver una foto del estado de cuenta.
  - El abanico separa lo que decide Wilmer, lo que ya está decidido en el spec (y se respeta) y lo que se puede hacer sin él. Trae una **recomendación de paquete** en versiones chicas (v7.51 a v7.62) y una prueba de 10 minutos por persona. **Ojo:** esa numeración era una propuesta. El 1 de octubre v7.51 fue otra cosa (los arreglos de R1–R10) y Wilmer decidió sobre el abanico en el spec 6l. Eso va en la parte 2.

### Investigaciones del día y dónde quedaron

- `docs/investigacion/2026-09-30/presupuesto-A-vs-D-investigacion.md`.
- `docs/investigacion/2026-09-30/SINTESIS-presupuesto-y-revision.md` y `revision-codigo/R1.md` a `R10.md`.
- `docs/investigacion/2026-09-30/ingles/` (LEEME y diez síntesis por área).
- `docs/investigacion/2026-09-30/campos/` (PLAN y ocho verificaciones).
- `docs/investigacion/2026-09-30/simplificar/` (sesión de la tester, LEEME de fases 1 y 2, informes m1–m4 y r1–r6, y `fase3/` con el abanico, las síntesis por frente y minicuotas).
- La carpeta `docs/investigacion/2026-09-30/presupuesto-r2/` se subió el 1 de octubre: no es de esta parte.

### Estado al cierre (30 de setiembre, 22:00 UTC)

- **Versión publicada:** v7.50 (`homecoming-v7.50`).
- **Pruebas:** 23 scripts Python en `pruebas/` (todas las de CLAUDE.md hasta `campostest.py`; todavía no existen `v751test.py` ni `pruebas/v751/`) y una prueba de unidad del servidor (`servidor_unidad.mjs`).
- **Stickers:** 8 de 26 de Astra integrados; los demás son de código.
- **Arte:** 20 piezas del set original, 4 nuevas de v7.32, el tarrito por niveles y la casa que se mueve.
- **Respaldo cifrado:** construido y revisado, pero **no se ofrece a la beta** hasta cerrar los paquetes 3 y 4 de la síntesis del respaldo.
- **Presupuesto PRO:** borrador aparte, no aprobado, con D1–D15 abiertas.
- **Dirección nueva:** simplificar con la palabra «intuitivo», con un abanico de opciones esperando a Wilmer.

---

## Lecciones (hasta el 30 de setiembre)

Cada lección dice qué pasó, qué se aprendió y dónde quedó escrita. Las reglas se citan con el número que tienen hoy en `CLAUDE.md`. Nota sobre la numeración: el `CLAUDE.md` del 26 tenía 9 reglas; el 27 (`736191b`, v7.21) entró la de `esc()` como regla 6 y las de idioma, arte, Chiquita y matemática pasaron a 7, 8, 9 y 10. La regla 11 (skills) es del 1 de octubre y no entra en esta parte.

### 1. El código no dibuja ilustraciones (regla 8)

- **Qué pasó.** Antes del repo se probaron tarjetas dibujadas por código en muchos estilos (registro suelto, Facci, pulidas, geométricas, vector limpio, escenas). Todas se rechazaron: el arte de v6 lo había hecho un modelo de imagen y ningún SVG llegó a ese acabado. En el repo se repitió dos veces más: los stickers de código de v7.15 y v7.16 («no se ve nada como un sticker real») y el tarrito que se llenaba «moneda por moneda» en v7.36, que Wilmer vio «como tapado con Paint».
- **Qué se aprendió.** El arte lo genera ChatGPT o Astra con prompt y referencias. El código solo integra, convierte a noche y verifica. Cuando hace falta algo nuevo (la casa sin piezas, los niveles del tarrito), se pide la imagen y el código la recorta o la alinea.
- **Cómo se convierte a noche sin dibujar.** Scripts que se pueden correr otra vez y no tocan lo que no deben: `noche_chanchito.py` (tinta de día dentro del cuerpo), `noche_papel.py` (papel blanco), `noche_nueva.py` (mezcla de dos colores de la paleta, pasados a sus valores de noche medidos), `tarrito_niveles.py` y `casa_v740.py`.
- **Dónde quedó.** `CLAUDE.md` regla 8 («lo aprendimos en ocho rondas»); `docs/DECISIONES.md` (rechazados); spec 6c («las tarjetas vectoriales de la ronda 7 quedan retiradas»), 6i, 6e8 G, 6e9 G y H.

### 2. Nada de lookbehind `(?<` (regla 5)

- **Qué pasó.** La regla ya estaba en el primer `CLAUDE.md` (26 de setiembre): «rompen Safari viejo y tumban toda la app». El incidente que la originó no está en el repo; es de antes (probablemente de v6).
- **Qué se aprendió.** Una sola expresión regular que el motor de Safari no entiende tumba la app entera, porque todo vive en un archivo. Por eso cada revisión la comprueba (la del 27 confirmó que no había ningún `(?<`), y los planes de arreglo del 29 y 30 escriben «sin lookbehind» al lado de cada expresión nueva (por ejemplo, el `t()` en una sola pasada y `cleanName`).
- **Dónde quedó.** `CLAUDE.md` regla 5; `docs/REVISION-2026-09-27.md`; `docs/investigacion/2026-09-30/campos/PLAN.md`.

### 3. Todo texto del usuario pasa por `esc()` (regla 6), también lo que llega de afuera

- **Qué pasó.** Al probar v7.20 (tu nombre), una deuda llamada `<u>BAC</u> & "Q"` se inyectó como HTML. Se arregló en v7.21 y nació la regla. El 29, con el respaldo entre teléfonos, apareció la segunda cara: quien tiene la clave puede mandar cualquier dato. Seis campos que la persona no escribe (moneda, ids, fechas, camino, aguinaldo, la clave dentro de un código) ejecutaban código en el otro teléfono (cri-03, v7.44). Después hubo que validar la forma de lo que llega (v7.45) y una verificación encontró dos huecos más: el tipo de deuda y los ids con nombres internos de JavaScript (v7.46).
- **Qué se aprendió.** Hay dos capas. Primera: `esc()` en todo lo que va a HTML, venga de donde venga. Segunda: revisar lo que llega antes de aplicarlo, sin rechazar datos reales de versiones viejas o futuras. Y no escapar donde el texto va plano (CSV, calendario, `textContent`), porque ahí se vería «&amp;». La revisión de campos del 30 confirmó que `esc()` aguantó en todos los casos.
- **Dónde quedó.** `CLAUDE.md` regla 6; spec 6e2 (v7.21) y 6j (v7.44 a v7.46); `pruebas/seguridadtest.py`; `docs/investigacion/2026-09-29/v745-verificacion.md`.

### 4. Salir con código 0 no alcanza: hay que leer cada valor

- **Qué pasó.** La revisión del 27 encontró que las pruebas del repo ni siquiera abrían la app (URL rota por un `sed`) y que casi no usaban `assert`. Imprimían JSON y salían con 0 igual.
- **Qué se aprendió.** Leer cada valor contra el spec. Las pruebas nuevas desde v7.20 usan `assert`; muchas usan reloj fijo en hora de Costa Rica. Desde v7.28 la costumbre es que **cada verificación nueva falle con la versión anterior** (si no falla antes, no prueba el arreglo). Lo mismo con `syncfix.py`, `seguridadtest.py`, `botonestest.py`, `margenestest.py` y `campostest.py`.
- **Dónde quedó.** `CLAUDE.md`, sección Pruebas («Ojo: las pruebas imprimen JSON…»); `docs/REVISION-2026-09-27.md`.

### 5. Chromium no es un iPhone

- **Qué pasó.** Varias fallas que Wilmer vio en su iPhone no se reproducían en Chromium: la fecha que se salía del formulario (v7.10), la fila «Ya de vuelta en casa» desalineada (v7.24), la hoja cerrada que se asomaba en Safari (v7.13). El gesto de atrás instalada nunca se pudo probar aquí. El presupuesto tiene un arreglo («el primer toque») que quedó dudoso porque no hay WebKit en el contenedor.
- **Qué se aprendió.** Arreglar quitando la dependencia del navegador (por ejemplo, que el número vuelva a texto normal al terminar de rodar) y dejar escrito qué falta confirmar en un iPhone real. Para formularios y botones se agregaron mediciones a cuatro tamaños de iPhone y un agente revisor que compara con las capturas de Wilmer.
- **Dónde quedó.** `CLAUDE.md` (Pendientes: «Probar en iPhone», «Confirmar en iPhone»; agente `revisor-iphone`); spec registro de v7.10, v7.24 y v7.49.

### 6. Tocar el tema o recargar nunca saca a nadie de donde está

- **Qué pasó.** v7.12: el botón de tema creaba datos y la app daba la bienvenida por terminada. v7.34: recargar (o que iOS recargue la app) dentro de Armá tu plan sacaba a Hoy y perdía lo escrito. Una revisión del 30 (R3 y R7) encontró más casos en la bienvenida.
- **Qué se aprendió.** El estado de «dónde estoy» vive en los datos guardados (`S.onboarded`, un borrador aparte de Armá tu plan), no en la pantalla. Y el borrador no toca los datos de verdad hasta confirmar.
- **Dónde quedó.** `CLAUDE.md`, sección Diseño; spec §8 (v7.12) y 6e9 D.

### 7. La matemática se audita con cálculos independientes, y se vuelve a auditar después de cada arreglo

- **Qué pasó.** La auditoría del 27 encontró 46 problemas (30 distintos) en una app cuyas pruebas pasaban. El motor viejo fallaba 164 de 320 escenarios nuevos. La revisión adversarial siguiente encontró que el mínimo se cobraba de más en deudas casi pagadas, y la segunda revisión, solo sobre los arreglos, encontró 11 más.
- **Qué se aprendió.**
  - Una sola fuente para cada número: la lista del mes, Tu plan y Armá tu plan salen del mismo cálculo del motor.
  - Colones enteros antes de sumar; repartos por resto mayor para que las partes sumen el total; redondear una sola vez y usar ese número en todas las pantallas (lo mismo en el presupuesto, Y1).
  - «Un número que no cuadra quita la confianza en toda la app» (síntesis del 30).
  - Revisar lo sensible con un segundo revisor independiente (v7.30), siguiendo la instrucción de la app paso a paso.
- **Dónde quedó.** `CLAUDE.md` regla 10; spec §5 (invariantes), 6e5 B, 6e8 F, 6k; `pruebas/mathcheck.py` (240 + 400 escenarios), `v725test.py`, `presupuestocheck.py` (512 escenarios).

### 8. Revisar adversarialmente, y verificar también los arreglos

- **Qué pasó.** Desde el 27, cada tanda grande pasa por revisores que buscan fallas y verificadores que intentan refutarlas. El 29 se vio por qué hace falta verificar también los arreglos: v7.42 arregló el respaldo y trajo dos regresiones (rotar la clave con un respaldo en camino; redirecciones en el service worker). El «primer toque» del presupuesto trajo 4 regresiones con una sola causa. v7.45 validó lo que llega y trabó el respaldo en tres casos nuevos.
- **Qué se aprendió.** Solo cuenta lo que sobrevive a la refutación. Después de cada tanda de arreglos, una verificación con un «cazador de regresiones». Cada hallazgo se reproduce con un script.
- **Dónde quedó.** Spec 6e7 E, 6e8 E, 6e9 D, 6j (verificación de v7.42 y de v7.45), 6k (ronda de cierre); síntesis en `docs/investigacion/2026-09-29/`.

### 9. Las personas simuladas no son datos

- **Qué pasó.** Los agentes simularon personas varias veces. El 28 el spec ya advertía que sus conteos no son datos. El 30, 39 personas simuladas prefirieron D por 32 a 7, pero el prototipo tenía errores que perjudicaban a A.
- **Qué se aprendió.** Sirven para encontrar tropiezos obvios y saber qué preguntar a personas reales. No sirven para medir preferencias. Una sola persona real (la beta tester del 30) cambió la dirección del proyecto más que todas las simulaciones juntas.
- **Dónde quedó.** Spec 6e9 (encabezado); `docs/investigacion/2026-09-30/SINTESIS-presupuesto-y-revision.md`; `simplificar/LEEME.md` («No te lo creás»).

### 10. Las palabras del banco confunden; la app sugiere, no ordena

- **Qué pasó.** «Extra» se leía como plata que sobraba (v7.27). «Chiquita» se cambió a «pequeña». «Bola de nieve» es de EE. UU. «Cuota» es palabra de préstamos y no sirve para gastos del año. «De contado» es un término de tarjeta. Por la SUGEF, «Te recomendamos» pasó a «Te sugiero» (v7.35). El 30, la medición mostró que «mínimo» sale en 11 pantallas y se explica en 1, y que casi todo tiene 4 o 5 nombres.
- **Qué se aprendió.** «Extra» queda solo para «Me cayó plata extra». Un nombre por cosa, explicado la primera vez que aparece. Rojo solo para lo que bloquea o hace crecer la deuda. Las cifras de horas y semanas que no tienen estudio se dicen como decisión de producto (40 horas) o como apuesta (por semana).
- **Dónde quedó.** Spec §4, 6e7 A y C, 6e9 A y E; `docs/investigacion/2026-09-30/simplificar/LEEME.md` y `fase3/ABANICO.md` (F3).

### 11. Nunca borrar datos de la persona sin preguntar

- **Qué pasó.** La lista de ejemplos en Ajustes reemplazaba todo de un toque, aunque la persona ya hubiera convertido el ejemplo en sus datos (v7.28, «lo más grave»). El 29 se encontró que, con el respaldo encendido, cargar un ejemplo reemplaza los datos en **todos** los teléfonos. El 30, una deuda que la persona llamó «Todas mis deudas» se borraba sola (v7.50, a1).
- **Qué se aprendió.** Huella de los datos al cargar un ejemplo y pregunta antes de reemplazar. Avisar del respaldo antes. Decidir por una marca guardada, no por un nombre que la persona puede escribir.
- **Dónde quedó.** Spec 6e7 E, 6e8 G, 6j (pendiente: ejemplos y restaurar con el respaldo encendido); nota de v7.50.

### 12. Un servidor trae fallas que un solo teléfono no tiene

- **Qué pasó.** Con un teléfono, la matemática cuadraba. Con el respaldo compartido aparecieron 11 fallas donde el saldo deja de cuadrar o un pago se pierde: subidas cortadas, cambios a la vez, hojas abiertas mientras llega algo, borrados contra ediciones.
- **Qué se aprendió.** Guardar la versión común antes de subir; guardar solo lo que se cambió; «lo borrado gana»; no volver a dibujar mientras la persona escribe; probar con guiones de red deterministas y fuzz. Y no ofrecer «Conectar otro teléfono» a la beta hasta cerrar la subida que se puede repetir y probar el servidor en Netlify real.
- **Dónde quedó.** Spec 6j; `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`; `pruebas/synctest.py` y `syncfix.py`; `CLAUDE.md` Pendientes («Respaldo (6j), antes de ofrecer…»).

### 13. El service worker puede congelar la app

- **Qué pasó.** Tres veces: abrir la guía o el presupuesto se guardaba encima de la app en la caché (v7.38); la app se bajaba dos veces y una respuesta de error podía quedar guardada (v7.42); una redirección se trataba como error y dejaba la app congelada (regresión de v7.42, arreglada en v7.43).
- **Qué se aprendió.** La caché guarda solo la app y solo respuestas buenas; `/api` nunca se guarda; una redirección la sigue el navegador. Y cada versión sube el caché (regla 3), o los teléfonos siguen con la vieja.
- **Dónde quedó.** `CLAUDE.md` regla 3; spec 6j y registro de v7.38; `pruebas/syncfix.py`.

### 14. En iPhone, Safari y la app instalada son dos mundos

- **Qué pasó.** Las investigaciones del 28 y 29 confirmaron que un Atajo de iOS o un enlace de WhatsApp abren Safari, que guarda los datos aparte de la app instalada, y que en Safari los datos se borran tras 7 días sin abrirla.
- **Qué se aprendió.** Para conectar otro teléfono, un código de 10 caracteres que se escribe dentro de la app, no un enlace. El respaldo pide tener la app instalada. Para mostrar la app con datos de ejemplo, usar Safari, que no toca los datos de la app instalada.
- **Dónde quedó.** Spec 6e7 B1 (opción 0), 6e9 B, 6j; `docs/investigacion/2026-09-29/seguridad-SINTESIS.md`.

### 15. Fuentes: decir qué se leyó y qué no

- **Qué pasó.** El 28 el proxy del entorno bloqueó la descarga de casi todas las fuentes; todo salió de resúmenes del buscador. El 30 seguían bloqueados muchos sitios.
- **Qué se aprendió.** Marcar cada dato: [V] leído, [R] o [P] solo resumen, [I] inferencia, [N] o [NV] no encontrado. Un escéptico por informe. Donde el escéptico refuta, manda el escéptico. Y decir cuando una regla es decisión de producto y no ciencia.
- **Dónde quedó.** `docs/investigacion/2026-09-28/LEEME.md`; las síntesis del 29; `presupuesto-A-vs-D-investigacion.md`; `CLAUDE.md` («fuentes listadas y evaluadas»).

### 16. Spec antes que código, y el registro al día (regla 1)

- **Qué pasó.** El 27 el spec terminaba en v7.14 y el código iba por v7.16; la sección 2 describía un modelo de datos que ya no existía. En el presupuesto, dos cambios de pantalla entraron sin anotarse y hubo que anotarlos después.
- **Qué se aprendió.** Cada versión tiene su entrada en la sección 8 del spec, con las pruebas que corrieron. Lo que cambia algo visible espera a Wilmer; lo que no cambia nada visible se separa en una lista aparte («arreglos sin decisión») y se puede hacer ya. Ese patrón (lista a / lista b, bug / decisión) se repite en todas las revisiones del 29 y 30.
- **Dónde quedó.** `CLAUDE.md` reglas 1 y 2; spec §7 y §8; `docs/REVISION-2026-09-27.md`.

### 17. Dos paletas que no se mezclan

- **Qué pasó.** El primer `CLAUDE.md` traía una paleta (la del arte) que no era la del CSS. La revisión del 27 lo encontró: `--apricot` es #F1B38C, no #F2A97E.
- **Qué se aprendió.** La paleta del arte gobierna los píxeles de ChatGPT y Astra. Los tokens de la interfaz son los del código y no se cambian sin aprobación. El contraste del rojo de noche (2,4:1) sigue esperando a Wilmer por esa razón.
- **Dónde quedó.** `CLAUDE.md`, sección Diseño (`45029bd`).

### 18. Un número sin contexto o mucho texto no ayudan a quien no sabe de finanzas

- **Qué pasó.** La tarjeta de «Tu plata» tenía «demasiado texto, los fonts compiten» (v7.34). La beta tester del 30 no supo qué hacer sin alguien al lado.
- **Qué se aprendió.** Lo que trabó a la tester fue orden, tamaño, gris y nombres, no la gramática. Un recorte parejo de palabras no lo arregla. Primero medir, después proponer, después probar con personas reales. La palabra que manda es «intuitivo».
- **Dónde quedó.** Spec 6e9 B (simplificación de v7.34); `docs/investigacion/2026-09-30/simplificar/` (LEEME, sesión y abanico).

### 19. Las pruebas de interfaz también se rompen por la máquina, no por la app

- **Qué pasó.** `journey.py` falló una vez corriendo 13 pruebas en paralelo (v7.32) y otra vez con la máquina lenta, porque los consejos de las pestañas tapaban el botón de tema (v7.34). `presupuestocheck.py` necesitó esperar 250 ms antes de cada descarga del CSV (30 de setiembre).
- **Qué se aprendió.** Cuando una prueba falla, distinguir si falla la app o la prueba. Correrla sola. Dar por vistos los consejos en las pruebas que no los miden. Correr todo tres veces seguidas antes de dar por buena una versión grande.
- **Dónde quedó.** Spec registro de v7.32 y v7.34; commits `910d88e` y `792bd49`.

---

## Huecos y dudas de esta parte

- **Antes del repo.** Lo del 24 al 26 sale del spec y de `docs/DECISIONES.md`, no de commits. No hay registro de las «ocho rondas» de arte una por una, ni de cuándo nació la regla del lookbehind.
- **v7.15 y v7.16** se registraron el 27 con las salidas copiadas del chat; la paridad de idioma de esas corridas no quedó anotada.
- **Horas del 26.** Los cuatro commits de subida vienen con hora de Costa Rica; el resto, en UTC. Si se ordena todo en UTC, la subida cae en la madrugada del 27.
- **Decisiones de Wilmer sin cita textual.** Varias aprobaciones (6e, 6f, 6g, 6e2, 6e3, 6e4, 6e9 A) solo dicen «aprobado por Wilmer» con fecha. Donde el spec copió sus palabras, aquí van entre «».
- **Lo que se construyó y espera aprobación.** Muchos textos están en el código «propuestos; se pueden cambiar» (6e5 C, 6e7 C, las 56 frases, el recorrido nuevo). Esta bitácora no sabe si Wilmer los leyó.
- **Parte 2.** El 1 de octubre llegan v7.51 (38 arreglos de R1–R10, inglés y verificación de v7.50), las decisiones de Wilmer sobre el abanico (spec 6l), el prototipo v7.52–v7.59, la regla 11 de `CLAUDE.md` y la ronda 2 del presupuesto A contra D. Nada de eso está aquí.
