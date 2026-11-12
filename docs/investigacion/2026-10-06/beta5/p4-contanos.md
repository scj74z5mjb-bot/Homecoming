# Punto 4 · «Contanos», y la guía y la encuesta al día

Propuesta (regla 1). No se implementó nada; no se tocó git ni el repo.
Fecha: 2026-10-06. Base: `proto/l-cambiar` (v7.56, caché `homecoming-v7.56`, solo lectura) y el spec 6l T (lo decidido para v7.57).

---

## 0. En corto, Wilmer

1. **Recomiendo la opción A: «Contanos» abre WhatsApp con el mensaje ya escrito.** La persona escribe qué no entendió, la app agrega una línea con la versión y el tamaño de pantalla, y WhatsApp le muestra todo antes de mandarlo. Sin servidor nuevo, sin costo, sin nada que hacer en Netlify. Es lo mismo que ya hace la encuesta.
2. **De Netlify no necesito nada para la opción A.** Solo si elegís la B (Netlify Forms) tenés que hacer 2 cosas en el panel (sección 3).
3. **Un solo lugar: una fila «Contanos ›» al final de Ajustes**, y solo en la beta. Nada de toque largo. Nada en el recorrido.
4. **La guía y la encuesta están viejas.** La encuesta todavía dice «alpha 6.15», pregunta por un PRO a US$2.99 y dice que «las respuestas se mandan solas». Eso ya estaba en el plan del 28 de setiembre (sección 12) y no se hizo. Además, desde v7.52 cambiaron palabras que la encuesta y el guion preguntan: «mínimos y cuotas» y «Total al mes» **ya no existen en la app**. La lista completa está en las secciones 5, 6 y 7.
5. **Lo que decidís vos (6 cosas)** está en la sección 8.

---

## 1. Qué tiene la app hoy (verificado en v7.56)

- No hay forma de mandar comentarios desde la app. La app no enlaza la guía ni la encuesta. La guía (`app/guia.html`) enlaza la encuesta (`encuesta.html`).
- La encuesta manda por `wa.me` a un número fijo (constante `PHONE` en `encuesta.html`) y tiene «Copiar las respuestas». Solo en español.
- La app no muestra su versión en ningún lado. El número solo está en `sw.js` (`homecoming-v7.56`).
- El service worker no toca los `POST` (`sw.js`, línea 10: `if(r.method!=='GET'…)return`). Un envío a Netlify Forms no chocaría con la caché.
- No hay CSP en `index.html` ni en `netlify.toml`. Hoy nada bloquea un `fetch` a `/`. Si un día se agrega la CSP (pendiente 6j), hay que permitirlo.
- Ajustes (6l Q 16a): una fila por dato, después «Tu respaldo ›» y «Más ›». En v7.57 pasa a pantalla completa con «Atrás» (6l T4d). La pestaña donde estabas está en la variable `tab`.
- La bienvenida promete: «No necesitás cuenta. Tus datos financieros se quedan con vos.» (`ob_privacy`). «Contanos» no puede romper esa frase.

---

## 2. Las opciones

La regla para las tres: **nunca sale un monto ni un dato de deudas sin que la persona lo vea y lo decida.** Lo único que la app agrega sola es una línea técnica:

> Homecoming 7.57 · 390 × 844 · iPhone · instalada · español · noche · Tu plata

Qué lleva y qué no:

| Va | No va |
|---|---|
| Versión (de una constante nueva, ver sección 4) | Montos, saldos, salario, lo básico |
| Ancho × alto de la ventana en puntos (`innerWidth × innerHeight`) | Nombres de deudas, cuántas deudas, tipo de deuda |
| iPhone · Android · otro (grueso, del agente del navegador) | El nombre de la persona (`S.name`) |
| Instalada o en el navegador | El agente del navegador completo (sirve para rastrear) |
| Idioma y tema que se ven (día o noche) | El respaldo, la clave, el código de conexión |
| La pestaña de donde venía | Fechas de pagos, historial |

La persona ve esa línea **antes** de mandar. Se puede quitar con un toque («Quitar esta línea»).

### Opción A · WhatsApp (recomendada)

**Cómo se ve.** Ajustes → «Contanos ›» abre una hoja con:
- una pregunta y un cuadro de texto;
- la línea técnica en gris, con «Quitar esta línea»;
- un botón «Abrir WhatsApp» y uno suave «Copiar».

WhatsApp abre con el mensaje escrito. La persona lo lee, lo cambia si quiere, y lo manda ella. Si no usa WhatsApp, «Copiar» y lo pega donde quiera.

**Textos (ES / EN):**

| Clave | Español | English |
|---|---|---|
| `fb_door` | Contanos | Tell us |
| `fb_door_sub` | ¿Algo no se entiende? Escribinos. | Something unclear? Write to us. |
| `fb_h` | Contanos | Tell us |
| `fb_q` | ¿Qué no entendiste o qué te costó? | What didn't make sense, or what was hard? |
| `fb_hint` | Con tus palabras. No hace falta poner montos. | In your own words. No need to include amounts. |
| `fb_auto` | Con tu mensaje va esta línea, para saber en qué pantalla lo viste: | This line goes with your message, so we know what screen you saw it on: |
| `fb_auto_off` | Quitar esta línea | Remove this line |
| `fb_wa` | Abrir WhatsApp | Open WhatsApp |
| `fb_copy` | Copiar | Copy |
| `fb_wa_note` | Se abre WhatsApp con tu mensaje. Lo revisás y lo mandás vos. Le llega a quien hace Homecoming, con tu número. | WhatsApp opens with your message. You check it and send it yourself. It reaches the person who makes Homecoming, with your number. |
| `fb_copied` | Copiado. Pegalo donde querás. | Copied. Paste it wherever you like. |
| `fb_empty` | Escribí algo primero. | Write something first. |
| `fb_msg_h` | Contanos (Homecoming {v}) | Tell us (Homecoming {v}) |

Las piezas de la línea técnica también van al diccionario (`fb_inst` «instalada» / «installed», `fb_web` «en el navegador» / «in the browser», `fb_day` «día» / «day», `fb_night` «noche» / «night», y los nombres de pestaña que ya existen). Ojo con la regla 7: la línea es una lista de datos separados por «·», no una frase armada. Si para vos cuenta como frase armada, se cambia por filas («Versión: 7.57», «Pantalla: 390 × 844»…), que son más largas.

**Costo:** cero. **Netlify:** nada.

**Privacidad:**
- Sale solo lo que la persona escribe, más la línea que ve. WhatsApp cifra el mensaje de punta a punta (dicho por WhatsApp; no lo pude abrir desde aquí).
- **No es anónimo:** vos ves su nombre y su número. En una beta de 5 a 12 personas que conocés, eso ayuda: le podés preguntar «¿en qué paso?». Para gente que no quiere dar la cara, no sirve: para eso está «Copiar» o la opción B.
- Si la persona escribe un monto, lo decidió ella y lo vio. El aviso «No hace falta poner montos» lo dice.

**Riesgos:**
- **En la app instalada en iPhone, no sé si `wa.me` abre WhatsApp o una ventanita del navegador dentro de la app.** Desde iOS 12.2, una app instalada abre los enlaces de afuera en un navegador propio (firt.dev). Lo que pase con `wa.me` ahí: **no comprobado en iPhone.** Se prueba en el enlace de beta antes de darlo. Si falla, se usa `whatsapp://send?…` (abre la app directo, pero falla sin WhatsApp) con `wa.me` de respaldo.
- Los mensajes quedan mezclados con tus chats. Hay que pasarlos a la hoja con código (sección 7, cambio P11).

### Opción B · Netlify Forms (para una beta más grande o anónima)

**Cómo se ve.** La misma hoja, pero el botón dice «Mandar» y el mensaje se envía desde la app, sin salir. Te llega por correo.

**Cómo funciona (de la documentación de Netlify, leída por extractos del buscador; la página no abre desde aquí):**
- Netlify busca formularios en el HTML **al publicar**. Como la hoja de «Contanos» la arma el JavaScript, hay que poner en `index.html` un formulario escondido con el mismo nombre (`data-netlify="true"`, `name="contanos"`) y los mismos campos.
- El envío: `fetch("/", {method:"POST", headers:{"Content-Type":"application/x-www-form-urlencoded"}, body: new URLSearchParams(...)})`, con el campo `form-name=contanos`. JSON no sirve.
- La detección de formularios viene **apagada** en sitios nuevos desde abril de 2023. Hay que encenderla en el panel.
- En los planes con créditos (desde setiembre de 2025), los envíos son **gratis y sin límite** (página de Netlify «Forms usage and billing»). En el plan viejo eran 100 al mes. **No sé en qué plan está tu cuenta:** mirá si el panel habla de «credits».
- Avisos por correo, Slack o webhook: Forms → Submission notifications.

**Lo que hacés vos en Netlify (solo si elegís B):**
1. Proyecto → **Forms → Enable form detection**.
2. Forms → **Submission notifications** → correo a tu dirección.
3. Después de la primera publicación de la rama `beta`, mirá si aparece el formulario «contanos» en Forms. Si los envíos desde una publicación de rama llegan igual que desde producción: **no comprobado.**

**Textos que cambian respecto de A:**

| Clave | Español | English |
|---|---|---|
| `fb_send` | Mandar | Send |
| `fb_net_note` | Llega sin tu nombre ni tu número. Netlify, el servicio que publica la app, guarda desde qué conexión se mandó. | It arrives without your name or number. Netlify, the service that hosts the app, keeps a record of the connection it came from. |
| `fb_sent` | Listo. Gracias por contarnos. | Done. Thanks for telling us. |
| `fb_offline` | Sin internet no se pudo mandar. Tu mensaje sigue aquí. | It couldn't be sent without internet. Your message is still here. |

**Privacidad:** Netlify guarda con cada envío la dirección IP, el navegador, la página de origen y la hora, y pasa el envío por Akismet (otra empresa) para el spam. No se puede apagar (un issue público de GitHub lo documenta; la página de Netlify sobre spam nombra Akismet). Vos no ves el número de nadie, pero Netlify sí ve la conexión.

**Riesgos:** necesita internet (la hoja tiene que guardar el texto si falla); otro tercero (Akismet); un formulario escondido más en un archivo de 5 MB; probarlo pide la rama publicada. Y no podés contestarle a nadie.

### Opción C · Anotar en la app y mandar después

**Cómo se ve.** «Contanos» guarda la nota en el teléfono con la pantalla donde estaba. En la llamada de cierre, la persona toca «Mandar mis notas» (por WhatsApp o «Copiar»).

**Textos:** `fb_save` «Guardar para después» / «Save for later»; `fb_saved` «Guardada. Tenés {n} notas.» / «Saved. You have {n} notes.»; `fb_send_all` «Mandar mis notas» / «Send my notes».

**Pros:** lo más privado; sirve sin internet. **Contras:** más pantalla y más estado (las notas tienen que entrar o no al respaldo, a «Borrar todo», al archivo); la gente se olvida de mandarlas; vos te enterás tarde, cuando ya no podés preguntar. Para una beta de dos semanas, llega tarde.

### Descartadas

- **Correo (`mailto:`).** En el iPhone abre la app Correo, que mucha gente no tiene configurada (usa Gmail). Falla callado. Sirve solo como «Copiar» y pegar.
- **Google Forms u otro formulario de afuera.** Saca a la persona de la app, la deja en una página de Google con su cuenta abierta y pone los comentarios en otro tercero. Además, rellenar la versión necesita un enlace prellenado: más trabajo que A para lo mismo.
- **Toque largo.** Nadie lo descubre. En el iPhone el toque largo ya selecciona texto y abre menús, y las hojas se cierran arrastrando: chocaría.
- **Una línea al final del recorrido.** El recorrido ya tiene 4 tarjetas en Hoy y 2 por pestaña, y 6l T5 lo está aquietando. Una tarjeta más ensucia lo que más cuidamos. Mejor: la guía y el WhatsApp de bienvenida dicen dónde está «Contanos».

---

## 3. Dónde va

**Recomendado: una fila «Contanos ›» con la bajada «¿Algo no se entiende? Escribinos.», de última en Ajustes, debajo de «Más ›».**
- Misma puerta de siempre (6l A F4): no hay nada nuevo que aprender.
- Fuera de «Más»: ahí está «Borrar todo», y nadie busca comentarios al lado de borrar.
- **Solo en la beta.** Se muestra si la dirección empieza con `beta--` (ver punto 1 del workflow) o con una constante `BETA=true`. En la app pública no sale hasta que decidás. Riesgo: si cambia el nombre del enlace de beta, la fila desaparece sin aviso. Una constante es más segura; la dirección es más cómoda.
- Con Ajustes a pantalla completa (v7.57), la fila queda de última, debajo de lo demás. A 320 px tiene que caber sin «Más abajo»: se mide con `botonestest` y `margenestest`.

**Opcional, si querés la encuesta a mano:** en la hoja de «Contanos», una puerta chica abajo: «¿Tenés 5 minutos? La encuesta ›» / «Got 5 minutes? The survey ›». Mi voto: no, la encuesta se manda por WhatsApp en la llamada de cierre, como dice el plan.

---

## 4. Lo que haría falta en el código (para cuando lo apruebes; no lo hice)

1. **Spec primero:** una sección nueva (6m o 6l U) con la opción elegida, los textos y la línea técnica.
2. Constante `APP_V='7.57'`, y una prueba que **falle** si no coincide con `CACHE` en `sw.js`. Así la versión del mensaje no miente.
3. Fila en Ajustes y hoja nueva; claves `fb_*` en ES y EN (paridad: la prueba de idioma la verifica).
4. El texto de la persona va al enlace con `encodeURIComponent`, nunca a la pantalla como HTML. Si alguna vez se muestra (vista previa), con `esc()` (regla 6).
5. El número de WhatsApp en un solo lugar, compartido con `encuesta.html`.
6. Una prueba que mire la URL que se arma y que falle si aparece un monto, el nombre o un nombre de deuda (con datos de ejemplo que los tengan). Que la escriba otro agente, no el que construye (regla 12).
7. Probar en el iPhone, en la app instalada desde el enlace de beta: ¿abre WhatsApp? ¿vuelve a la app?

---

## 5. Cambios a la guía (`app/guia.html`)

No la reescribo; esta es la lista. Lo que hay hoy está entre comillas.

| # | Dónde | Hoy dice | Cambio |
|---|---|---|---|
| G1 | Arriba | «Tus números se quedan en tu celular; nadie más los ve.» | Decir lo cierto: se quedan en el celular; solo sale lo que vos mandás con «Contanos» o la encuesta; y si encendés «Tu respaldo», una copia cerrada que nadie puede leer (si el respaldo va en la beta; lo decide el punto 1). En una sesión, quien te acompaña sí ve tu pantalla. |
| G2 | 2. Empezá | «Respondé tres preguntas…» | Agregar: la app sale en español; «English» está arriba, a un toque. Después de las tres preguntas, «¿Cómo te gustaría que te llame?» (opcional; «Saltar»). Revisar en qué momento sale el nombre en v7.57 antes de escribirlo. |
| G3 | 2. Empezá | «Vas a ver tu deuda en horas de tu vida.» | «horas de trabajo» (6l A, D2-A). |
| G4 | 3. Armá tu plan, paso 1 | «Tus deudas, una por una. Si no sabés la tasa, marcá "No la sé".» | Hay tres tipos: tarjeta, préstamo y **compra a cuotas** (tres cajas, sin tasa). Decir cuándo es compra a cuotas con el texto de T2: «Anotala acá solo si no viene en el pago de tu tarjeta.» |
| G5 | Paso 2 | «Cuánto más podés pagar cada mes, además de los mínimos.» | «además de tus pagos» (6l A F3, D1: «pagos» cuando son varias). |
| G6 | Paso 4 | «La más pequeña primero o la más cara primero. La app te muestra los dos… y te recomienda uno.» | La app te sugiere por cuál empezar y por qué, en plata. «Dale, por esa» o «Mejor empezar por…». «¿Cuál me conviene?» lo explica. Con una sola deuda, este paso no sale. |
| G7 | Paso 5 | (no lo nombra) | Al final ves tu plan: «Tus pagos», «Lo de más» y «Al mes, en total». «Cambiar» te lleva al dato y te devuelve ahí (6l L). |
| G8 | Armá tu plan | «Si salís antes de terminar, no se cambia nada.» | Verificar en v7.57: desde v7.34, recargar no te saca de Armá tu plan. Si queda el borrador, la frase confunde. |
| G9 | 4. Próximos pasos | «máximo tres cosas a la vez» | Verificar que la tarjeta sigue igual en Hoy A (la clave `next_steps` existe y se dibuja; no medí cuántas muestra). |
| G10 | 5. Hoy | «qué pagar este mes… Ya pagué… Me cayó plata extra» | Hoy muestra **«Tu próximo pago»** con «Ya pagué»; debajo, «¿Te cayó plata extra?». Las horas y «Te quedan… hasta que te paguen», en tarjetas chicas. «Ver de dónde sale ›» te lleva a Tu plata (6l T6, v7.57). |
| G11 | 5. Deudas | «qué deuda va primero y "¿Y si…?"» | Se queda. Agregar: las compras a cuotas van en su propio grupo. |
| G12 | 5. Tu plata | «lo que te queda… qué hacer cuando te pagan (en orden, con ✓…)» | La lista se llama **«Tu mes»**: lo que te llega, menos lo básico, tus deudas, tu ahorro y los gastos del año, es lo que te queda. Los ✓ salen cuando anotás. Arriba, «Lo que te queda» y «Por semana». |
| G13 | 5. Progreso | «el tarrito y tu historial (ahí podés deshacer el último pago)» | El tarrito, tres stickers (el último y los dos que siguen), los tres últimos pagos y «Ver los N pagos ›». Deshacer sigue ahí. |
| G14 | (nuevo) | — | Una línea del recorrido: sale una vez en cada pestaña; para verlo otra vez, «¿Cómo funciona esta pantalla?» o Ajustes → Más → «Ver el recorrido otra vez». |
| G15 | 6. Qué probar | lista vieja | Agregar: anotar una compra a cuotas; tocar «Ver de dónde sale»; abrir Tu mes el día que te pagan; instalarla (punto 3). Cambiar «Si algo se ve raro… anotalo» por «…tocá **Contanos** en Ajustes». |
| G16 | 7. Tus datos | «Ajustes → Descargar respaldo… Ajustes → Borrar todo» | **Ajustes → Más** → «Descargar respaldo» y «Borrar todo y empezar de cero». Si «Tu respaldo» va en la beta, una línea. Coordinar con el punto 3 (recordar el respaldo). |
| G17 | Al pie | «Contame qué te pareció →» | Dejar el enlace a la encuesta y agregar: «Para algo puntual, en cualquier momento: Ajustes → Contanos.» |
| G18 | Idioma | Solo español | Decidí si hace falta en inglés. La regla 7 rige la app, no esta página. Si alguien de la beta usa la app en inglés, la guía en español le queda corta. |

---

## 6. Cambios a la encuesta (`app/encuesta.html`)

**Primero, lo que el plan ya pedía el 28 de setiembre y sigue sin hacer** (verificado en v7.56):

| # | Hoy | Cambio |
|---|---|---|
| E1 | Encabezado del mensaje «Encuesta Homecoming (alpha 6.15)» | La versión de verdad. Mejor: la app abre la encuesta con `encuesta.html?v=7.57` y la encuesta la pone. Si no hay `?v=`, «beta». |
| E2 | «las respuestas se mandan solas» | La frase de la sección 12 del plan: «Las respuestas me llegan por WhatsApp, con tu nombre. Si preferís que no, tocá "Copiar las respuestas"…». |
| E3 | Pregunta del PRO a US$2.99 | Quitar. |
| E4 | «¿Cómo te pagan?» (4 opciones) | La pregunta 1 de la sección 12 (6 opciones). Ahora con el barbero: verificar que «Cambia: no tengo un día fijo» calce con el punto 5 (ingreso sin día de pago). |
| E5 | Casilla «Presupuesto» | «Tu mes (en Tu plata)». |
| E6 | Casilla «¿Te alcanza?» | «Hasta que te paguen (en Hoy)». |
| E7 | Las preguntas nuevas 1–12 de la sección 12 | Agregarlas **y agregar cada una a `LABELS`**; si no, se pierden sin aviso. |

**Después, lo que cambió desde v7.52 y deja preguntas viejas:**

| # | Pregunta | Problema | Cambio |
|---|---|---|---|
| E8 | Nueva 7: «¿qué quiere decir "mínimos y cuotas"?» | **La app ya no dice «mínimos y cuotas»** (0 apariciones en v7.56). Ahora dice «Tus pagos», con «mínimo» en tarjetas y «cuota» en préstamos. | «Con tus palabras, ¿qué quiere decir "Tus pagos"?», o preguntar por «Lo de más», que es la palabra que Wilmer todavía elige (6l B.1). |
| E9 | Nueva 8: «Cuando la app dice "la más cara"…» | Con T1 A, «¿Cuál me conviene?» dice «la que cobra más intereses». «La más cara» sigue en el paso 4 («Empezar por la más cara te ahorraría…»). | Mantenerla, porque la palabra sigue en la app; anotar que ahora sale en un solo lugar. |
| E10 | Nueva 6: el paso 2 | El texto calza con v7.56 («¿Cuánto más podés pagar cada mes, además de esos {mins}?»). | Sin cambio. |
| E11 | Nueva 11: «Sí, y seguí la lista» | La lista ya no es «Cuando te pagan, en este orden»: es «Tu mes», que es una cuenta, no un orden. | «El día que te pagaron, ¿abriste "Tu mes"?» — Sí · No · No me han pagado desde que la tengo. |
| E12 | «Cuando viste tu deuda en horas…» | Ahora «horas de trabajo», y solo en Hoy y Progreso. | Cambiar la palabra. |
| E13 | Casillas de «¿Qué usaste?» | Faltan cosas nuevas. | Agregar: «Compra a cuotas», «¿Y si…?», «¿Te cayó plata extra?», «Álbum de stickers», «Contanos». Quitar «Explorar» (no dice nada). |
| E14 | «¿Algún número se vio mal…?» | Invita a escribir montos. | Ayuda: «No hace falta el monto: decinos cuál número y en qué pantalla.» |
| E15 | (nueva, punto 3) | — | «¿La pusiste en la pantalla de inicio?» — Sí · No · No sabía cómo. Y «¿Descargaste un respaldo?» — Sí · No · No sabía que existía. |
| E16 | (nueva, «Contanos») | — | «¿Usaste "Contanos" en Ajustes?» — Sí · No · No lo vi. Sirve para saber si la fila se encuentra. |
| E17 | Número de WhatsApp | El mismo `PHONE` va a estar en dos archivos. | Un solo lugar, o una prueba que verifique que los dos son iguales. |
| E18 | Idioma | Solo español; la app es bilingüe. | Igual que G18: decidís vos. |

Total: la encuesta pasa de 14 preguntas a unas 27. Es larga para «cinco minutos». Si querés recortar, yo quitaría primero E16 y la nueva 4 (facturas, que ya se pregunta en la sesión).

---

## 7. Cambios al plan de pruebas (`PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`)

**PLAN-PRUEBAS-BETA.md**

| # | Sección | Cambio |
|---|---|---|
| P1 | Encabezado | «App: v7.50 publicada» → la versión del enlace de beta (v7.57 o la que salga). Decir que entre v7.50 y v7.57 **sí** cambiaron textos y el recorrido (6l), así que la línea base de la tester (v7.50) ya no mide lo mismo. |
| P2 | §1, fila 1b | «¿Qué entienden por "mínimos y cuotas"?» → «Tus pagos» / «Lo de más» (ver E8). |
| P3 | §1, fila 7a y bloque 2.3 | La app ahora sale en **español** con «English» arriba (6l A F2). El momento 1 («¿encuentra "Español"?») queda «no aplica» casi siempre. Cambiarlo por: con el teléfono en inglés, ¿le molesta que salga en español? ¿Ve la píldora? |
| P4 | §1, fila 7c y bloque 2.5 | «Si toca una pestaña, el recorrido se cierra sin aviso y no vuelve»: **ya no pasa** (6l A F2: no se cierra al tocar una pestaña y vuelve si quedó a medias). Medir otra cosa: ¿ve el círculo sobre «Ya pagué» (T5)? ¿Termina las 4 tarjetas? |
| P5 | §2, puntos 2, 3, 5 y 7 | Poner al día: la guía y la encuesta se arreglan **antes** de la beta (Wilmer: «bien construido»), no después; «Tu plata ya está construida» y «caché v7.34» → la versión del enlace de beta; lo de la tester (recorrido que se pierde, «Español», «muchas cajas») se marca como lo que 6l intentó arreglar. |
| P6 | Bloque 3, paso 1 | Agregar: ¿elige bien entre tarjeta, préstamo y compra a cuotas? ¿Qué hace con una minicuota (T2)? |
| P7 | Bloque 3, paso 4 | «Si abrió "¿Qué es?"» → «¿Cuál me conviene?». Ahora es «Te sugiero… / Dale, por esa / Mejor empezar por…» (Camino C). Medir si toca «Dale» sin leer. |
| P8 | Bloque 3, preguntas 6–8 y marcas 3.4–3.5 | «Total al mes» y «Mínimos y cuotas» **ya no existen**. El resumen dice «Tus pagos», «Lo de más» y «Al mes, en total». Cambiar las preguntas y las marcas, y la hoja de bolsillo 9a. |
| P9 | Bloque 4 | «Cuando te pagan, en este orden» → «Tu mes». Pregunta 8 («mostrame qué harías, en orden») ya no calza: «Imaginá que hoy te pagaron. ¿Qué te dice esta lista?». La 9 (✓) sigue: los ✓ siguen saliendo de lo anotado (`mn_o_hint`). El dibujo de la pestaña ahora es una bolsa con «¢» (6l A F6): la pregunta «¿Qué es este dibujo?» sigue, y ahora mide eso. |
| P10 | Bloque 4b y llamada, pregunta 6 | «Progreso → Historial de pagos» → «Progreso → Ver los N pagos». |
| P11 | §11 (dónde queda cada cosa) | Fila nueva: **mensajes de «Contanos»**. En WhatsApp, pasados a la hoja de la persona con su código y la frase exacta; se borran del chat con los demás chats. Al repo, solo frases sin perfil. Nunca a una IA con el número. |
| P12 | §1, nota final | «por dónde llegan los comentarios… queda fuera» → por «Contanos» (y cómo se cuentan: cada mensaje es un hallazgo, no un voto). |
| P13 | §9c (resumen) | Una fila: cuántos mensajes de «Contanos», de cuántas personas, en qué pantallas (de la línea técnica). |
| P14 | Bloque 6 o 7 | Al cierre: «Si algo no se entiende en tu casa, en Ajustes está "Contanos".» Y una marca: ¿lo usó en las dos semanas, sin que vos le recordaras? Dice si la fila se encuentra. |
| P15 | §13 (calendario) | Las fechas (día 0 = v7.34, sesiones del 5 al 18 de octubre, decisión el 7 de noviembre) ya pasaron o no calzan. Rehacerlo desde el día en que el enlace de beta esté publicado. Agregar a «Lo que necesitás del código»: «Contanos», la encuesta nueva y la guía al día. |
| P16 | §15 | «"Borrar todo" (Ajustes)» → «Ajustes → Más → Borrar todo». |
| P17 | §12 | Reemplazar por la lista de la sección 6 de este informe (o sumarle E8–E18). |
| P18 | Bloque 0b, T2 | «La app no sigue el tamaño de letra del iPhone»: verificar que siga siendo cierto en v7.57 (la escala de 6l F1 cambió los tamaños, no si sigue la letra del sistema). |

**PLAN-PRUEBAS-RESUMEN.md**

| # | Cambio |
|---|---|
| R1 | Pregunta 2: «En Tu plata, ¿"por semana"…?» sigue. Agregar: ¿entienden «Tu mes» como la cuenta del mes? |
| R2 | Pregunta 4 («la más cara») sigue, con la nota de E9. |
| R3 | Pregunta 6 (PRO) choca con la encuesta, que ya no pregunta por PRO (E3). Aclarar: PRO se pregunta en la sesión, no en la encuesta. |
| R4 | Tabla de cuatro semanas: fechas desde la publicación de la beta (P15). Semana 0: guía, encuesta y «Contanos» listos. |
| R5 | Agregar una línea: «Lo que no entiendan en su casa llega por "Contanos" (Ajustes). Vos solo contestás "Gracias".» Igual que la regla de las dos semanas: no premiar. |
| R6 | «Qué NO hacer»: agregar «No le pidás a nadie que use "Contanos": si no lo encuentra sola, eso también es un dato.» |

---

## 8. Lo que decidís vos

1. **A, B o C.** Yo: A para esta beta. B si después hay gente que no conocés.
2. **¿Qué número de WhatsApp?** El de la encuesta (el tuyo, supongo) o uno aparte para la beta. Con el tuyo, los mensajes se mezclan con tu vida.
3. **«Contanos» solo en la beta** (recomendado) o también en la app pública.
4. **La línea técnica:** ¿va? ¿con «Quitar esta línea»? Yo: sí y sí.
5. **¿Guía y encuesta en inglés?** (G18, E18).
6. **¿La encuesta crece a ~27 preguntas o se recorta?**

---

## 9. Fuentes

| Fuente | Quién | Fecha | ¿Primaria? | Evaluación |
|---|---|---|---|---|
| [Forms setup](https://docs.netlify.com/manage/forms/setup/) | Netlify | sin fecha visible | Sí | **No pude abrirla:** la red del contenedor bloquea `docs.netlify.com`. Uso el extracto del buscador: `fetch("/")`, `application/x-www-form-urlencoded`, `form-name`, «no JSON». Coincide con lo que sé del servicio. Confirmar al construir. |
| [Forms usage and billing](https://docs.netlify.com/manage/forms/usage-and-billing/) | Netlify | sin fecha visible | Sí | Mismo bloqueo. Extracto: «Forms are free and unlimited» en planes con créditos. Netlify tiene interés en venderse, pero esto es a su favor. **Tu plan no lo vi.** |
| [Form notifications](https://docs.netlify.com/manage/forms/notifications/) | Netlify | sin fecha visible | Sí | Extracto del buscador: correo, webhook o Slack desde Forms → Submission notifications. |
| [Spam filters](https://docs.netlify.com/manage/forms/spam-filters/) y [blog de Akismet, 2019](https://www.netlify.com/blog/2019/02/12/improved-netlify-forms-spam-filtering-using-akismet/) | Netlify | 2019 y sin fecha | Sí | Que los envíos pasan por Akismet. Solo extractos. |
| [Forms detection now off by default](https://answers.netlify.com/t/forms-detection-now-off-by-default/90414) | Foro oficial de Netlify | abril de 2023 | Casi (anuncio del equipo, por el extracto) | Bloqueado aquí. Que la detección viene apagada en sitios nuevos. Puede haber cambiado después: mirá el panel. |
| [Issue #404, philippstorl/philipp.fyi](https://github.com/philippstorl/philipp.fyi/issues/404) | Una persona, en su repositorio | sin fecha verificada | No | Dice que Netlify Forms guarda IP, navegador y página de origen sin poder apagarlo. Fuente secundaria y de una sola persona; calza con que Akismet necesita esos datos. **No comprobado** en la documentación de Netlify. |
| [Netli.fyi, límites del plan gratis 2026](https://netli.fyi/blog/netlify-free-plan-limits-2026) | Blog de terceros | 2026 | No | Dice 300 créditos al mes y el cambio de setiembre de 2025. Solo para cruzar fechas; no lo uso para cifras que decidan algo. |
| [firt.dev, PWA tips](https://firt.dev/pwa-design-tips/) y [What's new on iOS 12.2 for PWAs](https://medium.com/@firt/whats-new-on-ios-12-2-for-progressive-web-apps-75c348f8e945) | Maximiliano Firtman, especialista en PWA | 2019 y después | Secundaria con buena reputación | Que desde iOS 12.2 las apps instaladas abren enlaces externos en un navegador propio. Es viejo: iOS cambió mucho. Por eso «no comprobado en iPhone». |
| [WhatsApp, chatear con un clic](https://faq.whatsapp.com/5913398998672934) | WhatsApp (Meta) | sin fecha | Sí | **No pude abrirla** (bloqueada). El formato `wa.me/<número>?text=` ya está en `encuesta.html`. |
| `encuesta.html`, `guia.html`, `index.html`, `sw.js` de v7.56 | Repo | 2026-10-05 | Sí | Leídos con grep por partes. Lo citado está verificado ahí. |
| Spec 6l A, R, T y `PLAN-PRUEBAS-BETA.md` | Repo | 2026-09-28 a 10-06 | Sí | Lo que v7.57 va a cambiar sale del spec, no del código: v7.57 todavía no existe. |

---

## Cómo llegué aquí

- **Qué supuse.** Que la beta es de 5 a 12 personas que vos conocés o que te llegan por conocidos. Con eso, que no sea anónimo pesa menos que poder preguntarles. Que el número de `encuesta.html` es el tuyo (no lo confirmé y no lo copié aquí). Que v7.57 trae lo de 6l T tal como está escrito (Ajustes a pantalla completa, «Ver de dónde sale» hacia «Tu mes», el círculo del recorrido). Que el enlace de beta empieza con `beta--`, como propone el punto 1.
- **Qué pesé más.** La regla de los montos: con A, WhatsApp ya es la vista previa, así que la persona ve todo antes de mandar sin que la app agregue un paso. Después, no sumar terceros ni servidores. Después, no ensuciar la app: una fila, solo en la beta.
- **Qué verifiqué.** En v7.56: que «mínimos y cuotas» y «Total al mes» no aparecen (0 veces); que «Tu mes», los ✓ de lo anotado y «Por semana» sí; que «Cuando te pagan, en este orden» está en el diccionario pero ya no se dibuja; que el service worker deja pasar los `POST`; que no hay CSP; que la app no muestra su versión; que la encuesta sigue con «alpha 6.15», PRO y «se mandan solas».
- **Dónde tengo dudas.** Si `wa.me` abre WhatsApp desde la app instalada en iPhone (no comprobado en iPhone). Todo lo de Netlify sale de extractos del buscador: la red bloquea las páginas de Netlify y de WhatsApp. No sé en qué plan está tu cuenta de Netlify. G8 y G9 (borrador de Armá tu plan, próximos pasos) los marqué para verificar. No sé si la fila de «Contanos» cabe a 320 px con Ajustes a pantalla completa: hay que medirla.
- **Sesgos posibles.** Prefiero lo que ya existe (la encuesta usa WhatsApp) y eso empuja hacia A. Tiendo a agregar preguntas: la encuesta crece de 14 a ~27, y por eso te dejo la decisión de recortar. Soy el mismo tipo de modelo que escribió el spec y el plan: si leí mal un cambio de 6l, lo leímos mal todos.
- **Skills.** Revisé la lista. Ninguno aplica: el entregable es un `.md` de trabajo que pidió el workflow, no una página ni un documento para compartir. Ni `docs` ni `artifact-design`.
