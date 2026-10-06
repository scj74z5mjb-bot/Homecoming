# Encargo para otro chat: finerd.ai, pagos que se anotan solos, idiomas e interfaz (5 oct 2026)

Este archivo es el encargo completo. El chat que lo lea **no tiene la conversación** en la que nació: lo que necesita está aquí, en `CLAUDE.md`, en `docs/ESTADO.md` y en los documentos que se nombran abajo. Qué modelos usar lo dice el **mensaje de arranque** que Wilmer pega al abrir el chat (los nombres de modelos no se escriben en archivos del repo).

---

## 0. Antes de hacer nada (en este orden)

1. **Rama.** La sesión nueva puede arrancar en `main` (la v7.16, vieja): ahí no existen `CLAUDE.md`, `ESTADO.md` ni este archivo. Lo vigente vive en `claude/dreamy-faraday-wt46rh`. Hacé exactamente esto (probado en clones de una sola rama y de todas):
   ```
   git fetch origin +refs/heads/claude/dreamy-faraday-wt46rh:refs/remotes/origin/claude/dreamy-faraday-wt46rh
   git checkout -B <la rama que te asignó la sesión> --no-track origin/claude/dreamy-faraday-wt46rh
   git push -u origin HEAD
   ```
   Desde ahí, **push solo con `git push -u origin HEAD`** a tu rama. **Nunca** `--force`, nunca `git push` sin destino, nunca a `main`, a `claude/dreamy-faraday-wt46rh` ni a ninguna `proto/*`: otro chat está construyendo ahí al mismo tiempo.
2. **Los candados no corren en tu sesión.** La sesión empezó sin `.claude/settings.json`, así que no corren los hooks: ni los que cargan la memoria ni los candados (`no-main.sh`, que impide tocar `main`; `enlace-de-wilmer.sh`, que pide permiso antes de publicar en los enlaces de Wilmer). **Vos sos el candado:** no toques `main` y **no publiqués artefactos** (este encargo no publica nada). Si los agentes `revisor-entrega` o `revisor-iphone` no aparecen en tu lista, lanzá un subagente general con el texto de `.claude/agents/revisor-entrega.md` como instrucciones y, si podés elegir, con un modelo distinto al tuyo.
3. **Qué leer (mínimo, en orden):**
   - `CLAUDE.md` completo y `docs/ESTADO.md` completo.
   - Spec `docs/HOMECOMING-v7-SPEC.md`: solo 6e9, 6k y 6l (A, N, R y S; T si ya existe). Es largo: no lo leas entero.
   - `docs/BITACORA.md` solo con búsquedas (`grep`), no entero (pesa unos 200 KB).
   - Lo que ya se investigó y no hay que repetir: §4 «Lo que ya sabemos».
4. **Este encargo no toca la app.** Solo se escriben documentos e imágenes en `docs/investigacion/2026-10-05/finerd/`. Las maquetas se hacen en copias en tu scratchpad, nunca en `app/`. Para tener una copia de la app que Wilmer probó (v7.55):
   ```
   git fetch origin +refs/heads/proto/l-cambiar:refs/remotes/origin/proto/l-cambiar
   git archive e6f8b37 app | tar -x -C <tu scratchpad>/copia
   ```
   (No hagas checkout de `proto/l-cambiar`: se mueve mientras el otro chat construye.) `app/` en la rama de trabajo es la v7.51 y no tiene el presupuesto nuevo: no sirve para comparar la interfaz.
5. **Datos privados.** Hay un Excel privado con el presupuesto familiar de Wilmer en otras subidas: **NO abras ningún .xlsx**, no lo pases a agentes, no nombres el archivo. A todo agente: «NO abras ningún .xlsx». Nunca imprimas la línea `const WEBP=` de `app/index.html` (usá `grep -v '^const WEBP='`).

---

## 1. Quién pide y cómo escribirle

**Wilmer**, dueño del producto. Escribile en **español de Costa Rica con voseo**, frases cortas, sin relleno, **la menor cantidad de palabras** («siempre me inclino a la menor cantidad de palabras», ESTADO). Quiere honestidad directa (decí cuando algo está mal, cuando no sabés, cuando él se equivoca), **fuentes listadas y evaluadas** cuando consultes algo externo (quién publica, sesgos, si es primaria), y al final de cada respuesta una sección **«Cómo llegué aquí»** (qué supusiste, qué pesaste más, dónde tenés dudas, qué sesgos pudieron influir). Prueba en su iPhone. Cuando le mostrés algo, **una imagen por cosa, en orden y con su pregunta** (él lo pidió el 3 oct: «dame una foto por cosa», «dame las imágenes en orden y con su respectiva pregunta»), legible en el iPhone sin zoom.

Reglas de `CLAUDE.md` que pesan aquí: 11 (los skills se usan y se dice cuáles), 12 (nada llega a Wilmer sin revisión independiente; nombrá supuestos y comprobalos; «no comprobado en X» cuando no se pueda), 8 (el código no dibuja ilustraciones: el arte lo genera un modelo de imagen), las dos paletas de diseño y que los tokens CSS no se cambian sin su aprobación.

---

## 2. Lo que pidió (5 oct), transcrito de su mensaje

Puntuación agregada; lo que va entre corchetes es mío. La parte sobre qué modelos usar está en el mensaje de arranque.

> «También tengo una app nueva que vi y quiero que [la investiguemos], se llama finerd.ai. Me interesó muchísimo la forma en la que corre esas automatizaciones para que los pagos queden registrados en el teléfono. Quiero que se copie ese feature para nuestra sección de presupuesto, e investiguemos qué otras cosas podemos tomar para agregarlas acá. La app, aunque no compite en CR, nos sirve para traer al país sus funciones. Investiguemos también cómo lograrlo en Android. E investigar cómo hacen para poder tener la app en tantos idiomas, para que nosotros a futuro podamos guardar la referencia y hacerlo. Esto tiene un enfoque que me gusta y que estoy buscando: dejar todo lo aburrido para la aplicación y que así la gente vea lo sencillo que puede llegar a ser.
> Por último, al ver la interfaz de esta app, podemos investigar si nuestra app está al nivel de otras apps del mercado nacional e internacional y europeo y Sudamérica. Qué más podemos agregar para que se vea más bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless. Investiguemos y pensemos en opciones de interfaces como side quest.»

Ese mismo día, sobre la app (`docs/investigacion/2026-10-05/comentarios-wilmer.md`): «el enfoque de la aplicación y sus explicaciones tiene que ser algo simple y directo», «que las cosas se conviertan en intuitivas», como WhatsApp, Instagram o Facebook. Habló con su barbero: «ellos están dispuestos a utilizarlo, pero […] son personas que mantienen todo en su mente, en un Excel y ya».

**«Copiar el feature» = copiar la idea, no su código, su marca ni sus textos.** Si algo de finerd está protegido o sus términos lo impiden, decilo.

---

## 3. Lo que hay que saber de Homecoming (resumen; el detalle está en CLAUDE.md y el spec)

- **PWA de un solo archivo** (`app/index.html`), sin cuentas ni servidor: todo vive en el teléfono (`localStorage`). El único servidor es el **respaldo cifrado de punta a punta** (spec 6j, `servidor/boveda.mjs`, Netlify): guarda paquetes cerrados que no puede leer.
- **Para quién:** personas sin educación financiera en Costa Rica. Muestra la deuda en horas de trabajo, arma un plan para pagarla y un ahorro de emergencia.
- **Presupuesto:** en construcción en el prototipo (spec 6l R, aprobado el 3 oct): la pestaña «Tu plata» con la lista «Tu mes» (Te llega al mes, Lo básico, Tus deudas, Ahorro, Gastos del año, Lo que te queda). Hay además un borrador de **presupuesto PRO aparte** (spec 6k, `app/presupuesto.html`, no aprobado).
- **Hoy, anotar un pago es a mano:** «Ya pagué» en Hoy o en Deudas, «Me cayó plata extra», y en Tu plata «Agregué» / «Usé» al ahorro.
- **Idiomas:** español e inglés, con un diccionario `I18N` dentro del archivo y paridad 1:1 que una prueba verifica (regla 7: toda frase visible en los dos; nada armado con pedazos).
- **El otro chat está investigando en paralelo** (no lo repitas en B ni en E): la explicación de «¿Cuál me conviene?», la ayuda de compra a cuotas, Ajustes (pantalla completa o hoja), el recorrido, el tarrito, el recibo repetido en Hoy y Tu plata, y una lista de «qué falta». Si al terminar existe `docs/investigacion/2026-10-05/` con esos resultados en `claude/dreamy-faraday-wt46rh`, miralos.

---

## 4. Lo que ya sabemos (volvé a comprobarlo; decí qué es nuevo)

Ya hay investigación sobre capturar gastos y sobre otras apps. **Leela primero y no la repitas**; tu trabajo es decir qué cambia o qué es nuevo:
- `docs/investigacion/2026-09-28/1-captura-y-ocr.md` y su verificación `verificacion/1-captura.md`:
  - **Refutado:** un Atajo de iPhone que abre la app con un enlace (`https://…/?pegar=…`) **no sirve**: «Abrir URL» de Atajos abre Safari, no la app instalada, y la app instalada tiene su propio `localStorage`, separado del de Safari (verificación, fila «Atajo de iOS…»; solo resumen del buscador). El dato caería en una copia vacía de Homecoming.
  - **Abierto:** las automatizaciones de Atajos por «Transacción» de Wallet (iOS 17+) tienen el mismo problema de Safari, y no se sabe si Apple Pay/Wallet trae montos de bancos ticos («Lo que faltó», punto 6).
  - **Confirmado:** Web Share Target funciona en Chrome Android 76+ y no existe en Safari/iOS. Una PWA no puede leer SMS ni notificaciones.
  - Hay muestras de SMS de BAC (7070-1222) y de correos de BAC y Popular; **nadie halló un SMS real de SINPE Móvil**.
- `docs/investigacion/2026-09-28/6-apps-y-precios.md` (YNAB, Copilot, Goodbudget, Spendee, Monefy, Nequi, Mercado Pago, Nu, Ualá, Fintonic, Zaldo) y `docs/investigacion/2026-09-29/presupuesto-donde-1-otras-apps.md` (YNAB, Monarch).
- `docs/investigacion/2026-09-28/LEEME.md`: listas de lo que va a la beta y al PRO.

---

## 5. Qué investigar (cinco frentes)

### A. finerd.ai: qué es y cómo anota los pagos solo (lo que más le importa a Wilmer)
- Qué hace la app, para quién, en qué países, precio, plataformas. Fuentes públicas: su sitio, la App Store y Google Play (descripción, capturas, notas de versión, reseñas), videos, publicaciones de sus creadores. **No crees cuentas, no instales apps, no pagues.**
- **Fuentes bloqueadas:** Wilmer habilitó `finerd.ai` en la red del entorno el 5 oct (respondió 200); `www.finerd.ai` seguía dando 403. `apps.apple.com`, `play.google.com`, `developer.apple.com` y `developer.chrome.com` respondían. Si tu sesión ve otra cosa, decilo. **No rodeés un bloqueo.** Listá los hosts bloqueados, marcá `[R]` lo que venga solo de resúmenes del buscador, y **pedile a Wilmer capturas o una grabación de cómo configuró las automatizaciones de finerd en su iPhone** (él la tiene instalada). Puede que sea la mejor fuente que tengás.
- **Las automatizaciones:** cómo logra que un pago quede anotado (¿Atajos de iPhone con «Transacción» de Wallet? ¿una app nativa que recibe el dato? ¿lectura de SMS o notificaciones en Android? ¿correo? ¿conexión al banco?). Paso por paso, qué configura la persona, qué permisos pide, qué pasa con la privacidad.
- **Cómo traerlo a Homecoming.** Ojo: la vía «Atajo que abre un enlace» ya se refutó (§4). Buscá **otra** forma de entregar el dato a la app instalada, o decí con evidencia que no la hay sin app nativa.
  - **iPhone:** qué se puede de verdad con Atajos y una PWA instalada; qué datos entrega la automatización de Wallet en Costa Rica (¿tarjetas ticas en Apple Pay? ¿SINPE Móvil? ¿pagos que no son Apple Pay?). Si hace falta una app nativa (o una envoltura nativa de la PWA), decí qué implica: costo, cuenta de desarrollador, revisión de Apple, y qué pasa con «todo vive en el teléfono».
  - **Android:** qué hay sin app nativa (Web Share Target, Tasker/MacroDroid que leen la notificación o el SMS del banco y comparten el texto) y qué exige una app nativa o una TWA. Qué bancos ticos mandan SMS o notificaciones por cada compra y por SINPE Móvil (BAC, BCR, BN, Popular, Davivienda, Promerica, cooperativas) y qué dicen (formato, si traen comercio y monto).
  - **Correo:** muchos bancos ticos mandan correo por cada compra; ¿hay forma sin servidor que lea correos?
  - Para cada camino: qué tan fácil para el barbero (pasos, una vez y listo, o cada vez), qué tan seguro (qué ve quién), qué tan robusto (si el banco cambia el texto) y si choca con «todo vive en el teléfono» y con el respaldo cifrado.
- Encaje con el presupuesto 6l R y 6k: dónde aparecería, qué se anota (gasto, pago de deuda, ahorro), cómo se corrige, qué pasa con los duplicados.

### B. Qué más traer de finerd (y de apps parecidas)
- Lista de funciones de finerd y de las apps que «dejan lo aburrido a la app». Partí de los dos informes de apps de §4 y agregá solo lo nuevo (con criterio: decí por qué elegiste cada app). Para cada función: qué problema resuelve, si sirve para el público tico sin educación financiera, esfuerzo en una PWA, y si choca con la privacidad o con «sin cuentas».

### C. Idiomas: cómo hacen tantos
- Cómo maneja finerd (y 2–3 apps más) muchos idiomas: herramienta (Lokalise, Crowdin, Phrase, archivos de recursos de iOS/Android, traducción con IA revisada), detección del idioma, formatos de moneda, fecha y número por país, plurales, textos que crecen.
- **Referencia para Homecoming a futuro:** cómo pasar de un diccionario ES/EN dentro del archivo a N idiomas sin romper la regla 7 ni la paridad que verifica la prueba; costo y riesgos; qué hacer ya (si algo) para no cerrarse la puerta. Es referencia: **no se construye**.

### D. ¿Está Homecoming al nivel? (comparación de interfaz)
- Compará la interfaz del prototipo que Wilmer vio (v7.55, la copia de §0.4 servida con los datos de ejemplo, capturada a 390 px de día y de noche) con:
  - **Costa Rica:** apps de bancos y de pagos (BAC, BCR, BN, Popular, SINPE Móvil y lo que se use).
  - **Internacional:** las mejores de finanzas personales.
  - **Europa:** por ejemplo Revolut, Monzo, N26, Emma, Fintonic.
  - **Sudamérica:** por ejemplo Nubank, Mercado Pago, Ualá.
- Criterios, con ejemplos concretos y capturas públicas: claridad (¿se entiende sin leer?), cantidad de texto, jerarquía, movimiento, tono, accesibilidad (contraste, tamaño), modo oscuro, primer uso.
- Veredicto honesto: dónde estamos por encima, a la par y por debajo, con evidencia.

### E. Side quest: opciones de interfaz (menor prioridad que A)
- Dos o tres direcciones de interfaz que sean **bonitas, sencillas, directas, intuitivas, dinámicas, modernas y que no pasen de moda**, aprendiendo de D.
- Respetá lo que no se cambia sin aprobación: las dos paletas (arte e interfaz), el logo, la regla 8 (si una dirección pide arte nuevo, escribí el prompt para el modelo de imagen y no lo dibujés), y que todo funcione de día y de noche a 390, 360 y 320 px.
- **Maquetas en una copia, no en `app/`**: pocas pantallas (Hoy, Deudas, Tu plata) por dirección, de día y de noche, una imagen por cosa, legibles en iPhone. Pros y contras de cada una, cuánto costaría y qué rompería.

---

## 6. Cómo trabajar

- **Modelos:** los dice el mensaje de arranque. Si tu sesión no tiene workflows, usá subagentes y decilo. Antes de lanzar algo grande, probá con una corrida chica que el nombre de modelo que vas a pedir funciona.
- **Actualización 6 oct:** Decisión de Wilmer (6 oct 2026, por el consumo; niveles como en la regla de modelos del 2 oct, sin nombres en el repo): «volvemos a [el grande] comandando y [el rápido] haciendo». Desde ahora el grande dirige (decide, da los briefs, lee el diff y hace la revisión final) y el rápido ejecuta (escribe, edita, verifica). Reemplaza la regla del 3 oct «cuando la sesión corre con el más grande». La revisión independiente (regla 12) sigue siendo de otro modelo que el autor del texto: lo que escribe el rápido lo revisa el grande, y lo que escribe el grande lo revisa el rápido (`revisor-entrega`, como hasta hoy); esto último es lectura del autor para no romper la regla 12 y Wilmer la confirma. La sesión ya abierta sigue con el modelo con que se abrió (el más grande) hasta que Wilmer lo cambie en la app.
- **Calidad:** para cada afirmación importante sobre finerd o sobre lo que permiten iOS y Android, una fuente primaria (documentación de Apple, de Android/Chrome, de la app o del banco) o «no verificado». Un escéptico por frente que intente refutar lo encontrado. Marcá cada dato: `[V]` leído, `[R]` solo resumen del buscador, `[I]` inferencia, `[NV]` no verificado.
- **WebKit:** el entorno ya permite instalar el WebKit de Playwright (motor de Safari, no iPhone): `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD= python3 -m playwright install webkit && python3 -m playwright install-deps webkit` (unos 500 MB de disco). Sirve para ver diferencias de motor; no reproduce el táctil, el teclado ni los gestos del iPhone.
- **Antes de entregar:** revisión independiente (§0.2). Las maquetas también: revisalas una por una a 390, 360 y 320 px (el agente `revisor-iphone` corre pruebas sobre `app/` y no sirve para maquetas aparte).
- **Límite de uso:** el sábado 3 oct se acabó el límite semanal a media construcción, y el otro chat está construyendo ahora. Empezá con algo del tamaño de 10 a 20 agentes y crecé solo si hace falta. Si ves que el uso sube rápido, avisale a Wilmer.

---

## 7. Qué entregar

En `docs/investigacion/2026-10-05/finerd/`:
- `LEEME.md`: qué hay en la carpeta.
- Un informe por frente (A–E), con fuentes evaluadas al final de cada uno.
- `SINTESIS.md`: lo esencial, con recomendaciones y lo que no se sabe.
- `para-wilmer.md`: **muy corto**. Primero lo que más le importa: si se puede copiar lo de anotar pagos solo en iPhone y en Android, cómo y cuánto cuesta. Después qué más traer (máximo 8 ítems), idiomas en tres líneas, el veredicto de D en cinco líneas, y las direcciones de E con sus imágenes (una por cosa, con su pregunta). Cerrá con «Cómo llegué aquí».
- Imágenes en `finerd/imagenes/`: **máximo 400 KB por imagen, sin videos**. De apps de terceros, guardá recortes chicos y el enlace a la fuente, no copias a resolución completa.
- **Un borrador para el spec** (`spec-borrador.md`) solo si algo ya está listo para que Wilmer decida. No toques el spec: el otro chat lo pasa después de que Wilmer decida.

Hacé commit y push a **tu** rama (`git push -u origin HEAD`) después de cada informe terminado (los contenedores se reciclan). Mensajes de commit en español; sin nombres de modelos fuera de las líneas de atribución que pide la sesión.

**Cómo vuelve el resultado:** el otro chat trae la carpeta a la rama de trabajo con `git checkout <tu rama> -- docs/investigacion/2026-10-05/finerd/`. No dependas del historial de `claude/dreamy-faraday-wt46rh`: puede reescribirse si Wilmer lo decide.

---

## 8. Lo que NO hacer

- No tocar `app/`, `pruebas/`, `servidor/` ni el spec.
- No hacer push a `main`, `claude/dreamy-faraday-wt46rh` ni `proto/*`; nunca `--force`.
- No publicar artefactos.
- No instalar apps, no crear cuentas, no pagar.
- No copiar código, marca, textos ni imágenes de finerd ni de otras apps a Homecoming. Las capturas públicas solo sirven de referencia en el informe, con su fuente.
- No abrir ningún .xlsx.
