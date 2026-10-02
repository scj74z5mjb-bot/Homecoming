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

