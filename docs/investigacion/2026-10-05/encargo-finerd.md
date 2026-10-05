# Encargo para otro chat: finerd.ai, pagos que se anotan solos, idiomas e interfaz (5 oct 2026)

Este archivo es el encargo completo. El chat que lo lea **no tiene la conversación** en la que nació: todo lo que necesita está aquí, en `CLAUDE.md`, en `docs/ESTADO.md`, en `docs/BITACORA.md` y en el spec `docs/HOMECOMING-v7-SPEC.md`. Leelos antes de empezar.

---

## 0. Antes de hacer nada (en este orden)

1. **Rama.** La sesión nueva arranca con una copia del repo que puede estar en `main` (la v7.16, vieja). Lo vigente vive en `claude/dreamy-faraday-wt46rh`. Hacé:
   ```
   git fetch origin claude/dreamy-faraday-wt46rh
   git checkout -B <la rama que te asignó la sesión> origin/claude/dreamy-faraday-wt46rh
   ```
   Trabajá y hacé push **solo** a la rama que te asignó la sesión. **Nunca** a `main`, a `claude/dreamy-faraday-wt46rh` ni a ninguna `proto/*`: otro chat está construyendo ahí al mismo tiempo.
2. **Memoria.** Leé completos `CLAUDE.md`, `docs/ESTADO.md` y `docs/BITACORA.md` (los hooks que los cargan solos no corrieron porque la sesión empezó en otra rama).
3. **Este encargo no toca la app.** Solo se escriben documentos e imágenes en `docs/investigacion/2026-10-05/finerd/`. Las maquetas se hacen en copias en el scratchpad, nunca en `app/`.
4. **Datos privados.** Hay un Excel privado con el presupuesto familiar de Wilmer en otras subidas: **NO abras ningún .xlsx**, no lo pases a agentes, no nombres el archivo. A todo agente: «NO abras ningún .xlsx». Nunca imprimas la línea `const WEBP=` de `app/index.html` (usá `grep -v '^const WEBP='`).

---

## 1. Quién pide y cómo escribirle

**Wilmer**, dueño del producto. Escribile en **español de Costa Rica con voseo**, frases cortas, sin relleno, **la menor cantidad de palabras** (su regla: «siempre me inclino a la menor cantidad de palabras»). Quiere honestidad directa (decí cuando algo está mal, cuando no sabés, cuando él se equivoca), **fuentes listadas y evaluadas** cuando consultes algo externo (quién publica, sesgos, si es primaria), y al final de cada respuesta una sección **«Cómo llegué aquí»** (qué supusiste, qué pesaste más, dónde tenés dudas, qué sesgos pudieron influir). Prueba en su iPhone. Cuando le mostrés algo, **una imagen por cosa con su pregunta**, legible en el iPhone sin zoom.

Reglas de `CLAUDE.md` que pesan aquí: 11 (los skills se usan y se dice cuáles), 12 (nada llega a Wilmer sin revisión independiente con el agente `revisor-entrega`; nombrá supuestos y comprobalos; «no comprobado en X» cuando no se pueda), 8 (el código no dibuja ilustraciones: el arte lo genera un modelo de imagen), las dos paletas de diseño y que los tokens CSS no se cambian sin su aprobación.

---

## 2. Lo que pidió, con sus palabras (5 oct)

> «Tengo una app nueva que vi y quiero que usemos a Fable en ultracode para investigar, que le delegue lo sencillo a Opus y que al final Fable revise todo. Se llama **finerd.ai**. Me interesó muchísimo la forma en la que corre esas **automatizaciones para que los pagos queden registrados en el teléfono**. Quiero que se copie ese feature para nuestra sección de presupuesto, e investiguemos qué otras cosas podemos tomar para agregarlas acá. La app, aunque no compite en CR, nos sirve para traer al país sus funciones. Investiguemos también **cómo lograrlo en Android**. E investigar **cómo hacen para tener la app en tantos idiomas**, para que nosotros a futuro podamos guardar la referencia y hacerlo. Esto tiene un enfoque que me gusta y que estoy buscando: **dejar todo lo aburrido para la aplicación** y que así la gente vea lo sencillo que puede llegar a ser.
> Por último, al ver la interfaz de esta app, podemos investigar si **nuestra app está al nivel de otras apps del mercado nacional e internacional, europeo y de Sudamérica**. Qué más podemos agregar para que se vea más **bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless**. Investiguemos y pensemos en **opciones de interfaces como side quest**.»

Y antes, el mismo día, sobre la app: «el enfoque de la aplicación y sus explicaciones tiene que ser algo simple y directo […] que las cosas se conviertan en intuitivas, como WhatsApp, Instagram o Facebook». Habló con su barbero, que quiere usarla: «son personas que mantienen todo en su mente, en un Excel y ya».

**«Copiar el feature» = copiar la idea, no su código, su marca ni sus textos.** Si algo de finerd está protegido o sus términos lo impiden, decilo.

---

## 3. Lo que hay que saber de Homecoming (resumen; el detalle está en CLAUDE.md y el spec)

- **PWA de un solo archivo** (`app/index.html`), sin cuentas ni servidor: todo vive en el teléfono (`localStorage`). El único servidor es el **respaldo cifrado de punta a punta** (spec 6j, `servidor/boveda.mjs`, Netlify): guarda paquetes cerrados que no puede leer.
- **Para quién:** personas sin educación financiera en Costa Rica. Muestra la deuda en horas de trabajo, arma un plan para pagarla y un ahorro de emergencia.
- **Presupuesto:** en construcción en el prototipo (spec 6l R, aprobado el 3 oct): la pestaña «Tu plata» con la lista «Tu mes» (Te llega al mes, Lo básico, Tus deudas, Ahorro, Gastos del año, Lo que te queda). Hay además un borrador de **presupuesto PRO aparte** (spec 6k, `app/presupuesto.html`, no aprobado). Las investigaciones previas del presupuesto están en `docs/investigacion/2026-09-28/` (captura y OCR de gastos, métodos, enganche, contexto tico) y `2026-09-29/`, `2026-09-30/` (A contra D, rondas con personas simuladas). **Leelas antes de repetir trabajo.** En particular, `docs/investigacion/2026-09-28/` ya tiene un informe de captura y OCR.
- **Hoy, anotar un pago es a mano:** «Ya pagué» en Hoy o en Deudas, «Me cayó plata extra», y en Tu plata «Agregué» / «Usé» al ahorro.
- **Idiomas:** español e inglés, con un diccionario `I18N` dentro del archivo y paridad 1:1 que una prueba verifica (regla 7: toda frase visible en los dos; nada armado con pedazos).
- **Lo que una PWA no puede hacer (hipótesis a comprobar, no dato):** leer SMS ni notificaciones del banco, correr en segundo plano sin permiso, recibir datos de otras apps sin un mecanismo explícito (enlaces, compartir, atajos). En iPhone se instala desde Safari; en Android, desde Chrome.

---

## 4. Qué investigar (cinco frentes)

### A. finerd.ai: qué es y cómo anota los pagos solo
- Qué hace la app, para quién, en qué países, precio, plataformas. Fuentes públicas: su sitio, la App Store y Google Play (descripción, capturas, notas de versión, reseñas), videos, publicaciones de sus creadores. **No crees cuentas ni des datos de nadie.**
- **Las automatizaciones:** cómo logra que un pago quede anotado en el teléfono (¿Atajos de iPhone con la automatización de «Transacción» de Wallet/Apple Pay? ¿lectura de SMS o notificaciones en Android? ¿correo? ¿conexión al banco?). Paso por paso, qué tiene que configurar la persona, qué permisos pide, qué pasa con la privacidad.
- **Cómo traerlo a Homecoming:**
  - **iPhone:** qué se puede con Atajos y una PWA (por ejemplo, un atajo que abre la app con un enlace que trae el monto y el comercio, y la app pregunta «¿Lo anoto?»). Qué datos entrega de verdad la automatización de Wallet en Costa Rica (¿funciona con tarjetas ticas en Apple Pay? ¿con SINPE Móvil? ¿con pagos que no son Apple Pay?).
  - **Android:** qué hay sin app nativa (compartir texto a la PWA con Web Share Target, Tasker/MacroDroid que leen la notificación o el SMS del banco y abren un enlace) y qué exige una app nativa o una TWA. Qué bancos ticos mandan SMS o notificaciones de cada compra y SINPE Móvil (BAC, BCR, BN, Popular, Davivienda, Promerica, Scotiabank si sigue, cooperativas), y qué dicen esos mensajes (formato, si traen comercio y monto).
  - **Correo:** muchos bancos ticos mandan correo por cada compra; ¿hay forma sin servidor que lea correos?
  - Para cada camino: qué tan fácil para el barbero (pasos, una vez y listo, o cada vez), qué tan seguro (qué ve quién), qué tan robusto (si el banco cambia el texto), y si choca con «todo vive en el teléfono» y con el respaldo cifrado.
- Encaje con el presupuesto 6l R y 6k: dónde aparecería en la app, qué se anota (gasto, pago de deuda, ahorro), cómo se corrige, qué pasa con los duplicados.

### B. Qué más traer de finerd (y de apps parecidas)
- Lista de funciones de finerd y de 4–6 apps que «dejan lo aburrido a la app» (por ejemplo Copilot, Rocket Money, Cleo, Emma, Fintonic, Monarch, YNAB, apps de Nubank o Mercado Pago; elegí con criterio y decí por qué). Para cada función: qué problema resuelve, si sirve para el público tico sin educación financiera, esfuerzo en una PWA, y si choca con la privacidad o con «sin cuentas».
- Cruzalo con lo que ya está investigado o decidido (spec 6e9, 6k, 6l; `docs/investigacion/2026-09-28/LEEME.md` tiene listas de beta y PRO) para no repetir.

### C. Idiomas: cómo hacen tantos
- Cómo maneja finerd (y 2–3 apps más) muchos idiomas: herramienta (Lokalise, Crowdin, Phrase, archivos de recursos de iOS/Android, traducción con IA revisada), detección del idioma, formatos de moneda, fecha y número por país, plurales, textos que crecen.
- **Referencia para Homecoming a futuro:** cómo pasar de un diccionario ES/EN dentro del archivo a N idiomas sin romper la regla 7 ni la paridad que verifica la prueba; costo y riesgos; qué hacer ya (si algo) para no cerrarse la puerta. Es referencia: **no se construye**.

### D. ¿Está Homecoming al nivel? (comparación de interfaz)
- Compará la interfaz del prototipo actual (el enlace de prueba está en `docs/ESTADO.md` §4; también podés servir una copia de `app/` del prototipo `proto/l-cambiar` con los datos de ejemplo y capturar) con:
  - **Costa Rica:** apps de bancos y de pagos (BAC, BCR, BN, Popular, SINPE Móvil y lo que se use).
  - **Internacional:** las mejores de finanzas personales (las de B y otras de diseño reconocido).
  - **Europa:** por ejemplo Revolut, Monzo, N26, Emma, Fintonic.
  - **Sudamérica:** por ejemplo Nubank, Mercado Pago, Ualá, y lo que destaque en la región.
- Criterios, con ejemplos concretos y capturas públicas: claridad (¿se entiende sin leer?), cantidad de texto, jerarquía, movimiento, tono, accesibilidad (contraste, tamaño), modo oscuro, primer uso.
- Veredicto honesto: dónde estamos por encima, a la par y por debajo, con evidencia.

### E. Side quest: opciones de interfaz
- Dos o tres direcciones de interfaz para Homecoming que sean **bonitas, sencillas, directas, intuitivas, dinámicas, modernas y que no pasen de moda**, aprendiendo de D.
- Respetá lo que no se cambia sin aprobación: las dos paletas (arte e interfaz), el logo, la regla 8 (el código no dibuja ilustraciones; si una dirección pide arte nuevo, escribí el prompt para el modelo de imagen y no lo dibujés), y que todo funcione de día y de noche a 390, 360 y 320 px.
- **Maquetas en una copia, no en `app/`**: pocas pantallas (Hoy, Deudas, Tu plata) por dirección, de día y de noche, una imagen por cosa, legibles en iPhone. Pros y contras de cada una, cuánto costaría y qué rompería.

---

## 5. Cómo trabajar (modelos y revisión)

- **Ultracode con Fable dirigiendo:** usá workflows. **Fable** hace lo difícil (las automatizaciones y su viabilidad en iPhone y Android, la síntesis, el veredicto de D, las direcciones de E) y **revisa todo al final**. **Opus** hace lo sencillo y mediano (juntar fuentes, capturas, tablas, maquetas, borradores de lista). En los workflows, Opus con `model: 'opus'`; lo de Fable sin `model` si la sesión corre con Fable, o con `model: 'fable'`.
- **Calidad:** para cada afirmación importante sobre finerd o sobre lo que permite iOS/Android, una fuente primaria (documentación de Apple, de Android/Chrome, de la app o del banco) o «no verificado». Un escéptico por frente que intente refutar lo encontrado. Muchas fuentes pueden estar bloqueadas desde el contenedor: marcá cada dato como en las investigaciones anteriores (`[V]` leído, `[R]` solo resumen del buscador, `[I]` inferencia, `[NV]` no verificado).
- **Antes de entregar:** pasá el resultado por el agente `revisor-entrega` (`.claude/agents/revisor-entrega.md`; corre con otro modelo a propósito). Las imágenes, si las hay, por `revisor-iphone`.
- **Límite de uso:** el sábado 3 oct se acabó el límite semanal a media construcción. Hoy (5 oct) el uso semanal está bajo y Fable tiene su propia cuota, pero el otro chat también está construyendo. Empezá con algo del tamaño de 10–20 agentes y crecé solo si hace falta. Si ves que el uso sube rápido, avisale a Wilmer.

---

## 6. Qué entregar

En `docs/investigacion/2026-10-05/finerd/`:
- `LEEME.md`: qué hay en la carpeta.
- Un informe por frente (A–E), con fuentes evaluadas al final de cada uno.
- `SINTESIS.md`: lo esencial, con recomendaciones y lo que no se sabe.
- `para-wilmer.md`: **muy corto**. Primero lo que más le importa: si se puede copiar lo de anotar pagos solo en iPhone y en Android, cómo y cuánto cuesta. Después qué más traer (máximo 8 ítems), idiomas en tres líneas, el veredicto de D en cinco líneas, y las direcciones de E con sus imágenes (una por cosa, con su pregunta). Cerrá con «Cómo llegué aquí».
- Las maquetas e imágenes en `finerd/imagenes/`.
- **Un borrador para el spec** (`spec-borrador.md`) solo si algo ya está listo para que Wilmer decida. No toques el spec en `claude/dreamy-faraday-wt46rh`: el otro chat lo pasa después de que Wilmer decida.

Hacé commit y push a **tu** rama después de cada informe terminado (los contenedores se reciclan). Mensajes de commit en español; sin nombres de modelos fuera de las líneas de atribución que pide la sesión.

---

## 7. Lo que NO hacer

- No tocar `app/`, `pruebas/`, `servidor/` ni el spec.
- No hacer push a `main`, `claude/dreamy-faraday-wt46rh` ni `proto/*`.
- No crear cuentas, no instalar apps de terceros con datos de nadie, no pagar nada.
- No copiar código, marca, textos ni imágenes de finerd ni de otras apps a Homecoming. Las capturas públicas solo sirven de referencia en el informe, con su fuente.
- No abrir ningún .xlsx.
