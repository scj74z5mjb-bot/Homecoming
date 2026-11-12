# Plan de pruebas con personas · beta de Homecoming

Borrador para Wilmer · 2026-09-28 · v7.33 (paso 2 nuevo ya construido; «Tu plata» fase 1 en construcción)

**Estado: propuesta.** No se ejecuta hasta que lo aprobés. Los criterios de decisión (sección 10) entran al spec antes de la primera sesión (regla 1: el spec va antes). Así nadie los acomoda después de ver los resultados.

---

## 0. En una página

- **Qué:** 5 a 8 personas usan Homecoming delante tuyo, 30 minutos cada una, en su propio teléfono. Después hacen una prueba de dos semanas en su casa y te mandan 3 mensajes de su banco, con los datos tapados.
- **Para qué:** decidir con lo que hace la gente, no con lo que opinamos nosotros:
  1. si el paso 2 se entiende o hay que cambiarle el texto;
  2. si «Lo que te queda», «Por semana» y la lista «Cuando te pagan» se quedan, se cambian o se quitan;
  3. si se construye la fase 2 («¿Te alcanzó esta semana?»);
  4. si ya se puede empezar la fase 3 (Anotar un gasto y «Pegar» el mensaje del banco);
  5. datos que faltan: cómo les pagan, rebajos por planilla, banco, facturas electrónicas;
  6. de paso: «la más cara», el dibujo de la bola de nieve y la barra del salario.
- **Regla de oro:** medir lo que la gente **hace**. Lo que **dice** que haría se anota aparte y pesa menos. Los amigos dicen que sí a todo por cariño.
- **Tu tiempo:** unas 15 a 19 horas repartidas en 3 a 4 semanas (sección 12).
- **Con cuántas personas:** 5 es el mínimo; 8 es mejor. Con 5 personas se encuentran los problemas grandes de entendimiento. **No** alcanzan para medir porcentajes ni para saber si algo hace gastar más o menos: para eso solo sirven como alarma.

---

## 1. Qué queremos averiguar y dónde se mide

| # | Pregunta | Cómo se mide | Dónde | Criterio |
|---|---|---|---|---|
| 1a | Paso 2: ¿escriben lo de más o el total? | Lo que escriben en el campo y cómo lo explican | Sesión, bloque 3 | 10.1 |
| 1b | ¿Qué entienden por «mínimos y cuotas»? ¿Qué palabra usan ellos? | Sus palabras exactas | Sesión, bloque 3 | 10.1 |
| 2a | ¿Entienden «Lo que te queda» (no es lo del banco)? | Qué dicen que es, antes de cualquier pista | Sesión, bloque 4 | 10.2 |
| 2b | ¿«Por semana» les sirve? ¿Les hace gastar más o menos? | Qué harían con el número en un caso concreto, y ejemplos reales en dos semanas | Bloque 4 y prueba de dos semanas | 10.2 |
| 2c | ¿Siguen la lista «Cuando te pagan»? | Qué hacen con la pantalla; en dos semanas, si anotaron sus pagos cerca del día de pago | Bloque 4 y cierre | 10.2 |
| 3 | ¿Usarían «¿Te alcanzó esta semana?»? | Si contestan un recordatorio semanal durante dos semanas, sin que vos les recordés | Prueba de dos semanas | 10.3 |
| 4a | Mensajes del banco para «Pegar» | 15 muestras de 5 bancos, tapadas | Tarea para la casa | 10.4 |
| 4b | ¿Cuánto tardan en anotar un gasto a mano? (meta: menos de 10 s) | Cronómetro | Bloque 7 | 10.4 |
| 4c | ¿Saben copiar texto de una foto (Live Text o Lens)? | Lo intentan con una foto real | Bloque 7 | 10.4 |
| 5 | Cómo les pagan, adelanto, planilla, banco, facturas electrónicas | Preguntas directas y una búsqueda en su correo | Bloque 8 y encuesta | 10.5 |
| 6a | «La más cara» ¿se lee como «la más grande»? | Qué deuda eligen en una tarjetita | Bloque 1 | 10.6 |
| 6b | Dibujo de la bola de nieve: dominó, bolinchas o piedras | Qué ven en cada uno | Bloque 5 | 10.6 |
| 6c | Barra del salario | Qué recuerdan después de verla 5 segundos | Bloque 6 | 10.6 |

---

## 2. Tres cosas que encontré y conviene arreglar antes

1. **«Tarjeta cara» no sirve para probar «la más cara».** El LEEME (A2, fila 11) y el spec (6e7 B) dicen que se pruebe con ese ejemplo. Pero ahí la Tarjeta principal es **a la vez** la más grande (₡5,200,000) y la más cara (36 %). Si alguien confunde «cara» con «grande», igual elige bien, y no nos enteramos. El que sí separa las dos cosas es **«Dos caminos distintos»**: la más cara es la Tarjeta (₡1,500,000 al 36 %) y la más grande es el Préstamo personal (₡2,600,000 al 19 %). El bloque 1 usa esos números en una tarjetita de papel.
2. **La guía del tester enseña el error que queremos medir.** `app/guia.html` dice, en «Armá tu plan»: «2. Cuánto podés pagar al mes.» Eso invita a escribir el total. Además habla de la pestaña «Ahorro» y de v7.11. **En las sesiones, nadie lee la guía antes.** Actualizarla (LEEME A1, fila 4) queda para después de las sesiones, para no ensuciar la prueba.
3. **La encuesta pregunta por un PRO que no existe.** `app/encuesta.html` dice: «PRO va a agregar un asistente el día de pago y el registro automático de tus correos del banco. ¿Pagarías US$2.99 al mes?». El spec no decidió ningún PRO (6e9 C), la app no puede leer correos sin servidor (LEEME B1), y un precio inventado da una respuesta que no sirve. Propongo quitarla (sección 11). También dice «alpha 6.15» y tiene una casilla «Presupuesto» que ya no existe.

Una más, para tener presente: la bienvenida pregunta «¿Cuánto pagás al mes, **en total**, a tus deudas?» minutos antes del paso 2. Eso puede empujar a escribir el total. No se cambia antes de probar: es justamente parte de lo que medimos. En la hoja se anota que la persona pasó por ahí.

---

## 3. A quién buscar

### Perfiles

Buscá 5 como mínimo, uno de cada fila en negrita. Si conseguís 8, agregá las otras. Una misma persona puede cubrir dos perfiles (por ejemplo, cobra por quincena y tiene dos tarjetas).

| Perfil | Por qué | Qué prueba mejor |
|---|---|---|
| **Cobra por quincena** (o por mes con adelanto: sector público, CCSS, MEP) | Nadie sabe cuántos son; la app supone un pago al mes | Si escribe lo de una quincena; «Por semana»; la lista del día de pago |
| **Solo préstamos**, ojalá uno rebajado por planilla (asociación solidarista, cooperativa, Banco Popular) | Nunca vio la palabra «mínimo» en la app | «Mínimos y cuotas»; si cuenta dos veces el rebajo |
| **Ingreso variable** (plataforma, comercio propio, trabajo por día) | No tiene día de pago | «Lo que te queda», «Por semana», la lista |
| **Dos o más tarjetas** | El caso típico de «la más cara» | Paso 2, paso 4, «la más cara» |
| **Más de 55 años**, o alguien que lea despacio | Lee cada palabra; encuentra lo que confunde | Todo el texto |
| Cobra por semana (construcción, agro, peón) | Existe y la app no lo contempla | «Por semana», quincena |
| Vive fuera del Valle Central | Las palabras pueden sonar distinto | Vocabulario |
| Sin deudas, o casi | «Tu plata» es para todos | «Tu plata» sin el ruido de las deudas |

**Teléfonos:** que por lo menos 1 use Android (Lens en vez de Live Text; la beta es para los dos).

**Bancos:** entre todas, que aparezcan BAC, BN, BCR, Banco Popular y una cooperativa (Coopenae, Coopeservidores, Coopealianza u otra). Si con las personas de las sesiones no se completan, pedile **solo los mensajes** a otras personas (sección 8): eso no requiere sesión.

**No sirven** para las sesiones: gente que trabaja en banca, finanzas o hacer apps (saben demasiado); quien ya vio Homecoming; tu pareja y tu familia de la casa. Máximo 1 amigo cercano, y solo como sesión de ensayo (no cuenta en los resultados).

### Cómo reclutar sin el sesgo de los amigos

«Sesgo» aquí quiere decir: la persona te quiere y, sin darse cuenta, dice lo que cree que te va a gustar.

1. **Pedí que te presenten, no invités vos.** Escribile a 3 o 4 personas que conocen a mucha gente (una compañera de trabajo, un familiar en otra provincia, alguien de la iglesia o del equipo) y pediles que te pasen a 2 o 3 personas que **vos no conocés bien**.
2. **Usá un filtro corto** (abajo) antes de aceptar a alguien. Así elegís perfiles, no caras conocidas.
3. **No digás qué esperás encontrar.** Nada de «quiero ver si se entiende el paso 2».
4. **Decí que buscás problemas**, con estas palabras en la sesión: «Si algo no se entiende, es culpa de la app, no tuya, y me ayudás muchísimo diciéndolo.»
5. **Agradecé igual a todos**, lo que digan: un café o una merienda, antes de empezar. Nunca un premio por «buena» opinión.
6. Si alguien te puede prestar una hora (tu pareja, un amigo), que haga 1 o 2 sesiones sin vos en la sala. Si esas personas encuentran más problemas que las tuyas, es señal de que con vos la gente se cuida de criticar.

### Mensaje para los que te presentan gente (WhatsApp)

> Hola, [nombre]. Estoy probando una app para ordenar deudas y la plata del mes, y necesito gente que la use media hora mientras yo miro qué se entiende y qué no. Busco personas que yo no conozca mucho. ¿Me pasás el contacto de 2 o 3 personas que tengan tarjetas o préstamos, o a las que les paguen por quincena? No tienen que saber nada de finanzas. Gracias.

### Filtro (WhatsApp, antes de agendar)

> Hola, soy Wilmer. [Nombre] me pasó tu contacto. Estoy probando una app para ordenar deudas y la plata del mes. Son 30 minutos, en tu celular, cuando te quede bien. Si te interesa, contestame esto (con una palabra basta):
> 1. ¿Qué celular tenés? (iPhone o Android)
> 2. ¿Cada cuánto te pagan? (por mes, por quincena, por semana, cambia, no tengo salario)
> 3. ¿Qué deudas tenés? (tarjetas, préstamos, las dos, ninguna)
> 4. ¿Con qué banco o cooperativa trabajás más?
> 5. ¿Trabajás en un banco, en finanzas o haciendo apps?
> 6. ¿Más o menos qué edad tenés? (menos de 30, 30 a 55, más de 55)

---

## 4. Consentimiento y qué se promete

**La frase, al empezar (dicha y, si querés, también por WhatsApp):**

> «Vas a usar la app y decir en voz alta lo que pensás; yo anoto lo que hacés y decís, pero no tu nombre ni tus montos; podés saltarte algo o parar cuando querás, y si algo te incomoda, no lo contestés.»

**Lo que se promete (y se cumple):**

- **Tus datos se quedan en tu teléfono.** Lo que escribís en la app no sale de ahí. Yo veo la pantalla mientras la usás, pero no anoto montos, nombres de deudas ni fotos de tu pantalla.
- **Mis notas van con un código** (P1, P2…), sin tu nombre. La lista de quién es quién la guardo aparte, y la borro cuando termine la prueba.
- **Lo que me mandés por WhatsApp** (las respuestas de la prueba y los mensajes del banco) lo mandás vos, cuando querás. Los mensajes del banco van tapados por vos antes de mandarlos.
- **Uso una herramienta de inteligencia artificial** para ordenar mis notas y para escribir el código que lee los mensajes del banco. Le paso solo notas con código y mensajes ya tapados. Nunca tu nombre ni tu número.
- **Nada tuyo va a internet ni a un archivo público.**
- **Grabar audio, solo si decís que sí** (con Notas de voz del iPhone, para no perder tus palabras). Lo borro apenas paso las notas, a más tardar en una semana.

Eso cumple la promesa de la app: «tus datos se quedan en tu teléfono», salvo lo que vos decidás mandar.

---

## 5. Qué preparar antes de cada sesión

- [ ] En tu teléfono, el enlace de la beta (con «Tu plata» fase 1 publicada).
- [ ] La **tarjetita de «la más cara»** (papel o una nota en tu teléfono), con esto y nada más:

  | Deuda | Debés | Tasa al año | Cuota del mes |
  |---|---|---|---|
  | Tarjeta | ₡1,500,000 | 36 % | ₡65,000 |
  | Préstamo personal | ₡2,600,000 | 19 % | ₡80,000 |
  | Préstamo del celular | ₡900,000 | 14 % | ₡18,000 |

  (Son los números de «Dos caminos distintos». La más cara es la Tarjeta. La más grande y la de cuota más alta es el Préstamo personal. La más pequeña es el Préstamo del celular.)
- [ ] Los **tres dibujos de la bola de nieve**, del tamaño en que salen en la app, cada uno en su propia foto. El dominó ya existe (`arte/aprobadas/4-nuevas-v732/domino-day.png`). Las bolinchas y las piedras en la quebrada hay que generarlas antes en ChatGPT (los prompts están en el chat del 2026-09-28). Si no están listas, probá solo el dominó.
- [ ] El **boceto de la barra del salario** en papel (ver bloque 6).
- [ ] Una **foto de un recibo** tico con el total bien visible y sin datos de nadie (uno tuyo del súper, por ejemplo), lista para mandarla por WhatsApp.
- [ ] Una **tarjetita de papel** con: «¿Te alcanzó esta semana?  Sí · Justo · Me pasé».
- [ ] La **hoja de anotación** impresa o en Notas (sección 9), ya con el código de la persona (P1, P2…).
- [ ] El **cronómetro** del iPhone (app Reloj).
- [ ] El **orden de los dibujos** para esa persona (rotación en el bloque 5).

**Dónde:** en persona es mejor (se ve el teléfono y se toman tiempos). Si no se puede, videollamada de WhatsApp con «Compartir pantalla». Antes pedile que active «No molestar», para que no se vean mensajes suyos.

**Ensayo:** hacé la primera sesión completa con alguien cercano, cronometrada. No cuenta en los resultados. Sirve para ajustar el tiempo.

---

## 6. Guion de la sesión (unos 30 minutos)

### Reglas para vos durante la sesión (leelas antes de cada una)

- **No expliqués la app.** Si te pregunta «¿qué pongo aquí?», devolvé: «¿Qué pondrías vos?».
- **No defendás nada.** Si critica, decí «Gracias, lo anoto» y seguí.
- **Si se traba más de 1 minuto:** «¿Qué harías si yo no estuviera aquí?». A los 2 minutos, ayudá y anotá «con ayuda».
- **Frases que sirven siempre:** «¿Qué estás pensando?» · «¿Qué esperabas que pasara?» · «Contame más» · «¿Por qué?».
- **Frases prohibidas:** «¿Se entiende?» · «¿Te gusta?» · «¿Verdad que es fácil?» · «¿Viste que…?» · leerle la pantalla · decirle «bien» cuando acierta.
- **Anotá las palabras exactas** entre comillas. «Cuota», «mínimo», «lo que pago»: esas palabras deciden los textos.
- **No anotés montos.** Anotá qué **tipo** de número escribió (lo de más, el total, lo de una quincena…).

### Bloque 0 · Bienvenida (2 min)

Decí:

> «Gracias por venir. Estoy probando una app para salir de deudas, y lo que busco son los problemas. Si algo no se entiende, es culpa de la app, no tuya, y me ayudás muchísimo diciéndolo. No hay respuestas buenas ni malas.»

Decí la frase de consentimiento (sección 4). Preguntá si podés grabar el audio.

Explicá **pensar en voz alta**:

> «Mientras la usás, decí en voz alta lo que ves, lo que pensás y lo que vas a tocar, como si hablaras solo. Si te quedás callado, te voy a preguntar qué estás pensando.»

### Bloque 1 · Calentamiento: «la más cara» (1 min, tarjetita de papel)

Va primero porque la persona todavía no vio la app: así no aprende la respuesta de la pantalla.

1. Mostrá la tarjetita. «Imaginá que estas son tus deudas. Una app te dice: "Pagá primero la más cara". ¿Cuál pagarías primero?»
2. «¿Por qué esa?»
3. «¿Y cuál sería "la más pequeña"?»

**Anotá:** qué eligió como «la más cara» (Tarjeta = por la tasa · Préstamo personal = por lo que debe o por la cuota · otra) y el porqué con sus palabras. Qué eligió como «la más pequeña».

### Bloque 2 · Instalar y empezar (3 min, su teléfono)

1. Mandale el enlace por WhatsApp. «Instalala como lo harías vos.» Si en 1 minuto no sabe, ayudá de una vez: hoy no medimos eso. Que use **la app instalada** de aquí en adelante (la de Safari guarda los datos aparte).
2. «Podés usar tus números reales o unos parecidos. No hace falta que sean exactos. Yo no los anoto.»
3. Dejá que haga la bienvenida y las 3 preguntas sin comentar.

**Anotá:** dudas en la bienvenida (palabras exactas). Si en «¿Cuánto te llega al mes?» dudó por la quincena o por un rebajo.

### Bloque 3 · Armá tu plan (8 a 10 min) — lo más importante

1. «Ahora armá tu plan de pagos. Anotá hasta 3 deudas; con números aproximados está bien.»
2. **Paso 1 (tus deudas):** solo observá. Anotá dónde se traba (tipo de deuda, tasa, «No la sé»).

**Paso 2 (tu pago al mes).** Arrancá el cronómetro cuando aparezca la pantalla.

3. «Leé esta pantalla en voz alta, por favor.»
4. Antes de que escriba: «¿Qué tenés que escribir aquí?»
5. «Escribí lo que vos pondrías.»
6. Después de que escriba: «Ese número que escribiste, ¿qué es para vos?»
7. Señalá el número grande de arriba: «Ese número de arriba, ¿qué es?»
8. Si aparece una frase debajo del campo: «¿Qué quiere decir esa frase?»
9. Pará el cronómetro cuando toque «Siguiente».

**Anotá (paso 2):**
- Qué escribió: **lo de más** · **el total** · **lo de una quincena** · **0 con «Nada por ahora»** · **0 escrito** · **otra cosa**.
- Si tocó «Nada por ahora»: ¿antes o después de terminar de leer la pregunta?
- Si salió «¿Escribiste el total?»: lo corrigió · siguió igual · no lo leyó.
- Si escribió un total **menor** que el número de arriba (la app no avisa en ese caso): marcalo aparte.
- Qué dijo que es el número de arriba (palabras exactas).
- Tiempo en segundos.

**Paso 3 (ahorro):** solo observá. Anotá si algo lo confunde.

**Paso 4 (el camino):**

10. «¿Cuál vas a elegir? ¿Por qué?»

**Anotá:** cuál eligió, si abrió «¿Qué es?», y el porqué con sus palabras. Si dijo «la más cara» pensando en la más grande.

**Así arrancás (el resumen del final):**

11. Señalá «Total al mes»: «¿Qué quiere decir este número?»
12. Señalá «Mínimos y cuotas»: «¿Y este? ¿Qué quiere decir "mínimos y cuotas"?»
13. «Cuando hablás de lo que pagás cada mes de un préstamo, ¿qué palabra usás? ¿Y de una tarjeta?»
14. Que toque «Empezar mi plan».

**Anotá:** si «Total al mes» lo lee como lo que paga a deudas (bien) o como lo que le sobra o le queda (mal). Qué dijo de «mínimos y cuotas». Sus palabras para préstamo y para tarjeta.

### Bloque 4 · Tu plata (6 min)

1. «Tocá la pestaña Tu plata.» Después: «Contame qué ves.» Dejalo hablar 1 minuto sin interrumpir.
2. Si le pide los gastos básicos: «Agregalos como te parezca.» Después: «¿Qué metiste en ese número?»

**Anotá:** si sumó en lo básico algo que ya está en Deudas (la casa, el carro, un préstamo) · si lo básico incluye un préstamo que le rebajan por planilla.

3. Señalá «Lo que te queda»: «¿Qué es este número?»
4. «¿De dónde creés que sale?»
5. Solo después: «¿Tiene algo que ver con lo que tenés en el banco?»

**Anotá:** qué dijo **antes** de la pregunta 5. Si en algún momento dijo que es lo que tiene en el banco, marcalo.

6. Señalá «Por semana»: «¿Qué es este número?»
7. «Imaginá que es sábado y te invitan a salir. ¿Este número te sirve para algo en ese momento?»
8. «Hay gente a la que un número por semana la hace gastar menos, y hay gente a la que la hace gastar más. ¿A vos qué creés que te pasaría?»

**Anotá:** cómo lo explicó; si lo lee como plata que le va a entrar o que tiene; qué haría el sábado; qué respondió en la 8 (menos · igual · más · no sé) y el ejemplo que dio.

9. «Imaginá que hoy te pagaron. Con esta pantalla, mostrame qué harías, en orden.»
10. Señalá una marca de la lista (✓ o su espacio vacío): «¿Qué quiere decir esta marca? ¿Cómo aparece?»

**Anotá:** si siguió el orden de la lista · si tocó «›» para ir a hacer cada cosa · si cree que la marca se pone a mano (mal) o que sale de lo que anotó (bien).

### Bloque 5 · El dibujo de la bola de nieve (2 min, tu teléfono) — si hay tiempo

Mostrá los dibujos **uno por uno**, en el orden que le toca (así ningún dibujo gana solo por ir primero):

| Persona | Orden |
|---|---|
| P1, P4, P7 | dominó · bolinchas · piedras |
| P2, P5, P8 | bolinchas · piedras · dominó |
| P3, P6 | piedras · dominó · bolinchas |

Con cada uno:
1. «¿Qué ves en este dibujo?»
2. «Si este dibujo estuviera en una app para salir de deudas, ¿qué te estaría diciendo?»
3. «¿Es algo bueno o malo?»

Al final, con los tres a la vista: «Para explicar "pagá primero la deuda más pequeña", ¿cuál usarías?»

**Anotá:** por dibujo, qué vio y si lo leyó como algo bueno o malo (el dominó puede leerse como «todo se cae»). Cuál eligió.

### Bloque 6 · La barra del salario (2 min, papel) — si hay tiempo

El boceto: un rectángulo largo que es tu salario, partido en pedazos con su nombre y su monto, de izquierda a derecha:

> Deudas ₡520,000 · Lo básico ₡600,000 · Imprevistos ₡50,000 · Gastos del año ₡30,000 · Te queda ₡250,000
> (arriba: «Tu salario: ₡1,450,000»)

Es una **prueba de 5 segundos**: se muestra 5 segundos, se tapa, y se pregunta qué recuerda. Mide lo que la gente capta de un vistazo.

1. «Te voy a mostrar algo 5 segundos.» Mostrá y tapá.
2. «¿Qué te acordás?»
3. Mostralo otra vez: «¿Qué te dice esto?» · «¿Cuánto te queda?» · «¿En qué se va más plata?»

**Anotá:** qué recordó · si acertó cuánto le queda · si acertó en qué se va más · si algo lo confundió.

### Bloque 7 · Anotar un gasto y copiar de una foto (3 min)

**Anotar un gasto (tiempo).** Todavía no existe en la app. Medimos lo más parecido: abrir una app desde la pantalla de inicio y escribir el gasto.

1. «Cuando te diga "ya", anotá en la app de Notas que gastaste ₡3,500 en la pulpería, como lo harías para acordarte. Empezá desde la pantalla de inicio. Cuando termines, decí "listo".»
2. Arrancá el cronómetro en «ya» y paralo en «listo».

**Anotá:** segundos. Qué escribió exactamente (¿puso el lugar? ¿la fecha?).

(Opción mejor, si la aprobás: una página de prueba aparte con un solo campo de monto y «Guardar», que mide sola el tiempo y no guarda nada. Es 1 hora de código y va al spec primero. Sin ella, la medición con Notas alcanza para saber si 10 segundos es realista.)

**Copiar de una foto (Live Text en iPhone, Lens en Android).**

3. Mandale por WhatsApp la foto del recibo. «En el WhatsApp que te mandé hay una foto de un recibo. Copiá el total y pegalo en una nota, como lo harías vos.»
4. Máximo 1 minuto. Si no sabe, está bien. Al final, si querés, enseñale: se regala algo útil.

**Anotá:** lo hizo solo · con una pista · no · lo escribió a mano (también vale y es información). Cómo lo hizo. Si su iPhone es más viejo que un XR (no tiene Live Text).

### Bloque 8 · Unos datos (3 min)

Van al final para no hacerle pensar en la quincena antes del paso 2.

1. «¿Cada cuánto te pagan?» (dejá que conteste con sus palabras; vos clasificás: por mes · por mes con adelanto · por quincena · por semana · cambia · no tengo salario)
2. Si cobra dos veces al mes: «¿Los dos pagos son iguales?»
3. «¿Te rebajan algún préstamo del salario antes de que te llegue? Por ejemplo, de la asociación, una cooperativa o el Popular.»
4. Si dice que sí: «Cuando la app te preguntó cuánto te llega al mes, ¿qué número pusiste: lo que te llega después del rebajo o antes?» · «¿Anotaste ese préstamo en Deudas?»
5. «¿Con qué banco o bancos te llegan avisos de SINPE Móvil o de compras? ¿Te llegan por mensaje de texto, por correo o en la app del banco?»
6. «Cuando pagás en el súper o en la farmacia, ¿das tu cédula o tu correo para la factura electrónica?»
7. «¿Me hacés un favor? Buscá en tu correo "factura electrónica" y decime como cuántas te llegaron el último mes.» (Ella busca; vos no mirás el correo.)
8. «Hoy, ¿anotás tus gastos de alguna forma?»

**Anotá:** cada respuesta, clasificada. La 7 es un número (lo que encontró, no lo que cree).

### Bloque 9 · «¿Te alcanzó esta semana?» y la prueba de dos semanas (3 min)

1. Mostrá la tarjetita de papel. Decí, con estas palabras:

> «Estoy pensando en agregar esto: una vez por semana la app te pregunta "¿Te alcanzó esta semana?", y vos tocás Sí, Justo o Me pasé. No hay racha ni castigo. Puede que no sirva, y por eso lo quiero probar antes de hacerlo. Mucha gente no lo usaría, y eso también me sirve saberlo.»

2. «En dos semanas, ¿cuántas veces creés que lo contestarías: ninguna, una o dos?»

**Anotá:** la predicción (0, 1 o 2). Después se compara con lo que hizo.

3. «¿Me ayudás a probarlo dos semanas, sin la app? Ponemos un recordatorio en tu calendario, y cuando te salga, me mandás por WhatsApp una palabra: Sí, Justo o Me pasé. Yo no te voy a recordar nada: si se te pasa, se te pasó, y eso también me sirve.»
4. Si dice que sí: «¿Qué día y a qué hora te queda mejor?» Creá con ella el evento (sección 7).

**Anotá:** si aceptó · qué día eligió (¿el día de pago? ¿domingo? ¿lunes?). Esto ayuda a contestar la pregunta 5 del spec: si la semana empieza el día de pago o el lunes.

5. «Una cosa más, si querés: te voy a mandar por WhatsApp cómo copiar 3 mensajes de tu banco, tapando tus datos. Es para enseñarle a la app a leerlos. Es opcional.»

### Bloque 10 · Cierre (1 min)

1. «De todo lo que viste, ¿qué fue lo más confuso?»
2. «Si pudieras cambiar una sola cosa, ¿cuál sería?»
3. «Muchas gracias.»

Justo después, sin la persona: 10 minutos para pasar en limpio la hoja.

### Si se acaba el tiempo

Prioridad: bloques 3, 4, 9 y 8, en ese orden. Los bloques 5 y 6 se pueden hacer después por WhatsApp (mandás los dibujos y el boceto, y hacés las mismas preguntas por nota de voz). El bloque 7 se puede hacer en la llamada de cierre.

### Si «Tu plata» no está lista cuando empiecen las sesiones

Partí la sesión en dos:
- **Ahora (20 min):** bloques 0, 1, 2, 3, 5, 6, 7, 8 y 10. La recolección de mensajes del banco arranca ya.
- **Cuando «Tu plata» esté publicada (15 min):** bloque 4, bloque 9 y arranca la prueba de dos semanas.

---

## 7. La prueba de dos semanas

**Qué mide:** lo que la persona hace sin nadie encima. Sirve para dos cosas: decidir la fase 2 y ver si «Tu plata» se usa en la vida real (sobre todo el día de pago).

**Cuándo:** que las dos semanas incluyan un día de pago de la persona. A quien cobra por quincena casi siempre le toca uno; a quien cobra por mes, arrancá la prueba 3 a 10 días antes de su pago.

### Día 0 (en la sesión)

1. En el Calendario de su teléfono, crean juntos un evento:
   - Título: «¿Te alcanzó esta semana?»
   - Día y hora: los que eligió.
   - Repetir: cada semana. Terminar: en 2 semanas.
   - Aviso: a la hora del evento.
   - Notas: «Mandale a Wilmer una palabra: Sí, Justo o Me pasé.»
2. Esa noche le mandás este WhatsApp (el único mensaje tuyo en dos semanas):

> ¡Gracias por lo de hoy! Así funciona la prueba:
> • Cuando te salga el recordatorio «¿Te alcanzó esta semana?», mandame una palabra: **Sí**, **Justo** o **Me pasé**.
> • Si te pasaste y querés, agregá como cuánto (por ejemplo, «Me pasé, como 10 mil»). Si no, no hace falta.
> • Yo no te voy a recordar nada. Si se te pasa, está bien: eso también me sirve.
> • Usá Homecoming como quieras, o no la usés. No hay respuestas buenas ni malas.
> Te escribo en dos semanas para una llamada de 10 minutos.

### Durante las dos semanas

- **Vos no mandás recordatorios.** Si la persona contesta, respondé solo «Gracias». Nada de «¡bien!» ni preguntas: eso premia contestar y ensucia la medición.
- **Anotá cada respuesta** en su hoja: fecha y hora del recordatorio, fecha y hora de la respuesta, qué contestó, si puso monto.
- Si pregunta algo de la app, contestá corto y anotalo: también es un hallazgo.

### Qué cuenta como «lo usa»

- **Lo usa:** contestó las dos semanas, cada vez a más tardar 24 horas después del recordatorio, sin que vos le recordaras.
- **A medias:** contestó una de dos.
- **No lo usa:** no contestó, o contestó solo después de que vos le escribieras.

Honestidad: contestarte a vos por WhatsApp es **más fácil** que acordarse de abrir una app (hay cariño y compromiso de por medio). Si aun así la gente no contesta, dentro de la app sería peor. Si contesta, todavía no es prueba de que lo usaría en la app: por eso, si se construye, se construye pequeño y se vuelve a medir (sección 10.3).

### Día 14 a 16 · Llamada de cierre (10 min)

1. «En estas dos semanas, ¿cuándo abriste Homecoming? Contame la última vez.»
2. «¿Miraste el número "por semana"? ¿Hubo un momento en que te sirviera para decidir algo? Contame qué pasó.»
3. «¿Y hubo algún momento en que te diera permiso para gastar algo que si no, no habrías gastado?»
4. Si le pagaron en esas semanas: «El día que te pagaron, ¿qué hiciste con la plata? ¿Abriste la app?»
5. «¿Me mostrás el historial de pagos? Solo miro las fechas.» (En la app: Progreso → Historial de pagos. En videollamada, que comparta pantalla.)
6. «Cuando te salía el recordatorio, ¿qué pensabas?»
7. «Si tuvieras que quitar algo de Tu plata, ¿qué quitarías?»
8. Mandale el enlace de la encuesta (sección 11).

**Anotá:** respuestas y ejemplos concretos. De la 5: si hay pagos anotados entre 3 días antes y 3 días después de su día de pago.

---

## 8. Los mensajes del banco (fase 3)

**Qué se necesita:** 15 mensajes de 5 bancos o cooperativas distintos. De cada uno: un SINPE Móvil que mandaste, uno que recibiste y una compra con tarjeta. Esto **no espera** a las sesiones: podés empezar hoy, con cualquier persona que quiera ayudar.

**Por qué tapados:** los mensajes traen nombres de otras personas, números de cuenta, teléfonos y referencias. Nada de eso hace falta para que la app aprenda a encontrar el monto. Sí hace falta que los números sigan en su lugar y con la misma forma, porque son justo los que confunden a la app (una fecha o una referencia se pueden leer como un monto).

### Mensaje para la persona (WhatsApp)

> ¡Hola! Gracias por ayudarme con esto. Es opcional y toma unos 10 minutos.
>
> **Qué te pido:** 3 avisos de tu banco: un SINPE que mandaste, un SINPE que recibiste y una compra con tarjeta. Pueden ser viejos.
>
> **1. Copiá el aviso.**
> • Si es un mensaje de texto: mantené el dedo sobre el mensaje → **Copiar**.
> • Si es un correo: mantené el dedo sobre el texto, seleccioná todo el aviso → **Copiar**.
> • Pegalo en una nota nueva (app Notas).
>
> **2. Tapá tus datos en la nota, así:**
> • Nombres de personas → escribí **NOMBRE APELLIDO**. Tu nombre → **MI NOMBRE**.
> • Teléfonos, números de cuenta, de tarjeta, referencias, cédulas y el saldo → cambiá **cada número por un 1**, sin quitar ni agregar puntos, comas, guiones ni espacios.
> • El monto: dejalo, o cambialo por otro con la misma forma (si dice 12,500.00, poné por ejemplo 47,300.00).
> • Fecha, hora, nombre del banco y del comercio: dejalos. (Si no querés que se vea el comercio, poné **COMERCIO**.)
>
> **3. Mandámelo por aquí**, uno por mensaje, con una primera línea así: *Banco · mensaje de texto o correo · SINPE que mandé / SINPE que recibí / compra*.
>
> **Si el aviso solo sale en la app del banco y no se puede copiar:** tomá una captura, tapá los datos con el **marcador** de la captura (el lápiz, no el resaltador, que deja ver lo de abajo), pasale varias veces, y mandámela. Contame que es captura.
>
> Solo leo lo que vos me mandás. Lo guardo en una carpeta privada, lo uso para enseñarle a la app a leer estos avisos y lo borro cuando termine. Si te arrepentís, decime y lo borro.

### Ejemplo de cómo tapar (mensaje inventado, no es de ningún banco real)

Antes:

```
BANCO X: SINPE Movil. Usted envio 12,500.00 CRC a MARIA PEREZ SOLANO tel 8765-4321.
Ref 2026092812345678. 28/09/2026 14:32. Saldo disponible 84,210.55
```

Después:

```
BANCO X: SINPE Movil. Usted envio 47,300.00 CRC a NOMBRE APELLIDO tel 1111-1111.
Ref 1111111111111111. 28/09/2026 14:32. Saldo disponible 11,111.11
```

Se mantiene todo lo que la app necesita: dónde va el monto, cómo se escribe (coma de miles, punto de decimales, «CRC» después), y que hay otros números alrededor (teléfono, referencia, fecha, hora, saldo).

### Qué revisás vos al recibir cada uno (1 minuto)

- [ ] No queda ningún nombre de persona.
- [ ] Ningún teléfono, cuenta (incluida la cuenta IBAN, que empieza con «CR» y trae 20 números), tarjeta, cédula ni referencia con números distintos de 1.
- [ ] El saldo está tapado.
- [ ] Si algo se escapó: avisale, borralo en WhatsApp con «Eliminar para todos» (se puede durante unas horas) y pedíselo de nuevo.

### Dónde se guardan

- **Nunca en el repositorio de GitHub**, ni tapados. El historial de git no se borra, y el repo puede volverse público.
- **Muestras tapadas:** en una carpeta **privada** de tu iCloud Drive, por ejemplo `Homecoming-privado/muestras-banco/`, sin compartir. Un archivo de texto por muestra, con este nombre: `banco-canal-tipo-NN.txt` (ejemplo: `bn-sms-sinpe-enviado-01.txt`). Las capturas, pasadas a texto por vos, con la imagen al lado.
- **Para escribir la lectura del monto:** cuando llegue la fase 3, pegás las muestras tapadas en la sesión con Claude. De ahí salen **muestras de prueba inventadas**, con otros nombres y números pero la misma forma. Esas sí van al repo, en `pruebas/`, para la prueba automática. Las revisás antes de que se suban.
- **Borrar:** la carpeta privada se borra cuando la lectura del monto esté escrita y probada. Avisale a las personas que ya se borró.
- **Borrá también los chats de WhatsApp** con las muestras, una vez guardadas en la carpeta.

### Hoja de muestras (una fila por mensaje)

| # | Banco o cooperativa | Canal (texto, correo, app, WhatsApp del banco) | Tipo (SINPE mandado, SINPE recibido, compra crédito, compra débito, otro) | Remitente (número corto o correo del banco) | Moneda y cómo se escribe (₡, CRC, colones, $, USD) | Forma del monto (12,500.00 · 12.500,00 · 12500) | ¿Monto antes o después de la palabra clave? ¿Cuál palabra? | Otros números (fecha, hora, ref., cuenta, teléfono, saldo, últimos 4 de la tarjeta) | ¿Trae nombre de persona o comercio? ¿Dónde? | Idioma y tildes | ¿Se pudo copiar como texto? | iPhone o Android |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | |

---

## 9. Hoja de anotación

### Por persona (una hoja por sesión)

**Código:** P__ · **Fecha:** ____ · **En persona / videollamada** · **iPhone / Android (modelo):** ____ · **Audio grabado:** sí / no
**Perfil:** cobra por ______ · deudas: tarjetas __ préstamos __ · edad: <30 / 30–55 / >55 · zona: ______

| # | Qué mirar | Marcá una | Palabras exactas / notas | Tiempo |
|---|---|---|---|---|
| 1.1 | «La más cara» en la tarjetita | Tarjeta · Préstamo personal · otra | | |
| 1.2 | «La más pequeña» | Celular · otra | | |
| 2.1 | Dudas en la bienvenida / en «¿Cuánto te llega al mes?» | ninguna · quincena · rebajo · otra | | |
| 3.1 | Paso 2: qué contestó a «¿Qué tenés que escribir aquí?» | lo de más · el total · no sabe | | |
| 3.2 | Paso 2: qué escribió | lo de más · el total · total menor al número de arriba · lo de una quincena · 0 con botón · 0 escrito · otro | | |
| 3.3 | «Nada por ahora» | no lo tocó · lo tocó después de leer · lo tocó antes de terminar de leer | | |
| 3.4 | Aviso «¿Escribiste el total?» | no salió · salió y corrigió · salió y siguió · salió y no lo leyó | | |
| 3.5 | Qué es el número de arriba | lo relaciona con sus mínimos o cuotas · otra cosa · no sabe | | |
| 3.6 | Frase debajo del campo | la entiende · no · no salió | | |
| 3.7 | Tiempo del paso 2 | | | ___ s |
| 3.8 | Paso 4: qué eligió y por qué | pequeña · cara · confundió cara con grande | | |
| 3.9 | «Total al mes» | lo que pago a deudas · lo que me sobra o me queda · otra | | |
| 3.10 | «Mínimos y cuotas» | lo explica · a medias · no | | |
| 3.11 | Su palabra para préstamo / para tarjeta | | «___» / «___» | |
| 4.1 | Lo básico: ¿contó dos veces algo de Deudas o de planilla? | no · sí (qué) · no metió básicos | | |
| 4.2 | «Lo que te queda», antes de la pista | bien (para lo que no es básico) · lo del banco · otra | | |
| 4.3 | «Por semana»: qué es | bien · plata que le entra o que tiene · otra | | |
| 4.4 | El sábado: ¿le sirve? | sí, para frenarse · sí, para gastarlo · no · no sabe | | |
| 4.5 | ¿Gastaría más o menos? | menos · igual · más · no sabe | | |
| 4.6 | Lista «Cuando te pagan» | sigue el orden · a medias · no | | |
| 4.7 | Las marcas ✓ | salen de lo anotado · se ponen a mano · no sabe | | |
| 5.1 | Dominó: qué ve / ¿bueno o malo? | bueno · malo · no sabe | | |
| 5.2 | Bolinchas | bueno · malo · no sabe | | |
| 5.3 | Piedras en la quebrada | bueno · malo · no sabe | | |
| 5.4 | Cuál usaría | dominó · bolinchas · piedras | | |
| 6.1 | Barra: qué recordó en 5 s | | | |
| 6.2 | Barra: cuánto le queda / en qué se va más | acertó las dos · una · ninguna | | |
| 7.1 | Anotar ₡3,500 en Notas | | qué escribió: | ___ s |
| 7.2 | Copiar el total de una foto | solo · con pista · no · lo escribió a mano · su teléfono no tiene | | |
| 8.1 | Cada cuánto le pagan | mes · mes con adelanto · quincena · semana · cambia · sin salario | | |
| 8.2 | Si son dos pagos, ¿iguales? | sí · no · no sabe | | |
| 8.3 | Préstamo por planilla | no · sí | | |
| 8.4 | Si hay planilla: qué puso como salario / ¿lo anotó en Deudas? | neto · bruto / sí · no | | |
| 8.5 | Bancos y canal de los avisos | | | |
| 8.6 | ¿Da cédula o correo para la factura? | sí · a veces · no | | |
| 8.7 | Facturas electrónicas encontradas en su correo (último mes) | | número: ___ | |
| 8.8 | ¿Anota gastos hoy? | no · en la cabeza · papel · Excel · otra app | | |
| 9.1 | Predicción: veces que contestaría en 2 semanas | 0 · 1 · 2 | | |
| 9.2 | ¿Acepta la prueba? Día elegido | no · sí: día de pago · domingo · lunes · otro | | |
| 10.1 | Lo más confuso | | | |
| 10.2 | Lo que cambiaría | | | |

**Prueba de dos semanas (misma hoja, al reverso):**

| Semana | Recordatorio (fecha y hora) | Respuesta (fecha y hora) | Qué contestó | ¿Monto? | ¿A tiempo (≤ 24 h)? |
|---|---|---|---|---|---|
| 1 | | | Sí · Justo · Me pasé · nada | sí · no | sí · no |
| 2 | | | Sí · Justo · Me pasé · nada | sí · no | sí · no |

**Resultado:** lo usa · a medias · no lo usa · **Cierre:** ¿le pagaron en la prueba? sí/no · pagos anotados cerca del día de pago: sí/no · ejemplo de «por semana» (frenó / se dio permiso / ninguno): ________

**Mensajes del banco:** ¿aceptó? sí/no · cuántos llegaron: __ · banco(s): ________

### Resumen de todas (llenar al final)

| Qué | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | Total | Criterio (10) | Decisión |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Paso 2: escribió el total (o total menor) o lo de una quincena | | | | | | | | | __ de __ | 10.1 | |
| «Total al mes» leído como lo que sobra | | | | | | | | | | 10.1 | |
| «Mínimos y cuotas» no lo explica | | | | | | | | | | 10.1 | |
| Tocó «Nada por ahora» antes de terminar de leer | | | | | | | | | | 10.1 | |
| «Lo que te queda» = lo del banco | | | | | | | | | | 10.2 | |
| «Por semana» mal entendido | | | | | | | | | | 10.2 | |
| Ejemplo de gastar más por «por semana» | | | | | | | | | | 10.2 | |
| Lista seguida bien | | | | | | | | | | 10.2 | |
| Cree que las ✓ se ponen a mano | | | | | | | | | | 10.2 | |
| «Lo usa» en la prueba de dos semanas | | | | | | | | | | 10.3 | |
| Predicción vs lo que hizo (dijo / hizo) | | | | | | | | | | 10.3 | |
| Segundos para anotar un gasto | | | | | | | | | mediana: | 10.4 | |
| Copió de una foto solo | | | | | | | | | | 10.4 | |
| Cobra dos veces al mes o por semana | | | | | | | | | | 10.5 | |
| Planilla contada dos veces | | | | | | | | | | 10.5 | |
| Facturas electrónicas (número) | | | | | | | | | | 10.5 | |
| «La más cara» = la más grande | | | | | | | | | | 10.6 | |
| Dibujo elegido | | | | | | | | | | 10.6 | |
| Barra: acertó las dos | | | | | | | | | | 10.6 | |

(«Mediana» es el número del medio cuando los ordenás de menor a mayor. Con 5 tiempos, es el tercero. No se deja mover por una persona muy lenta.)

---

## 10. Criterios de decisión (se escriben antes de probar)

Escritos para 5 personas. Con más, usá esta equivalencia (misma proporción, redondeando a favor de cambiar):

| Personas | «2 o más de 5» | «3 o más de 5» |
|---|---|---|
| 5 | 2 | 3 |
| 6 | 3 | 4 |
| 7 | 3 | 5 |
| 8 | 4 | 5 |

Una persona sola no decide nada, salvo cuando el criterio lo dice (casos que hacen escribir un número equivocado). Si un resultado queda justo en el borde, se decide con las palabras exactas, no con el conteo.

### 10.1 Paso 2 de Armá tu plan

| Resultado | Qué se hace |
|---|---|
| Nadie escribe el total, lo de una quincena ni un total menor | **Se queda como está.** |
| 1 escribe el total y el aviso lo atrapa y corrige | Se queda. Se anota. |
| 1 escribe un **total menor** que el número de arriba (la app no avisa) | Se propone al spec un aviso para ese caso, aunque sea una sola persona: le arma un plan con un pago que no es el suyo. |
| **2 o más** escriben el total, un total menor o lo de una quincena | **Se cambia la pregunta** (regla que ya pone el spec 6e9 A). Claude propone dos textos al spec; se prueban con 3 personas nuevas antes de construir. |
| 1 o más leen «Total al mes» como lo que les sobra o les queda | Se revisan las etiquetas del resumen (spec 6e7 D: «si alguna todavía cree…»). |
| **2 o más** no pueden explicar «mínimos y cuotas», o quienes solo tienen préstamos no la reconocen | Se cambia por la palabra que más usaron ellos (fila 3.11), o por la variante por tipo de deuda. Decide Wilmer. |
| **3 o más** tocan «Nada por ahora» antes de terminar de leer la pregunta | El botón pesa demasiado: pasa a un enlace pequeño. |
| Mediana del paso 2 mayor que 60 s | Se busca qué frase los frena (con las palabras anotadas). Ojo: este umbral es inventado; sirve para comparar después, no como verdad. |

### 10.2 «Tu plata» fase 1

| Resultado | Qué se hace |
|---|---|
| **2 o más** dicen, antes de la pista, que «Lo que te queda» es lo que tienen en el banco | Se cambia el texto: la frase «No es lo que tenés en el banco» sube, al lado del número. Se vuelve a probar con 3. |
| **3 o más** explican bien «Por semana» y **nadie** da un ejemplo de gastar más por él | **«Por semana» se queda.** |
| **2 o más** lo entienden mal (plata que les entra, o que ya tienen), pero sin ejemplos de gastar más | Se cambia el texto y se vuelve a probar. |
| **2 o más** dan un ejemplo concreto de gastar más por el número semanal («como tengo 20 mil esta semana, me los gasto»), en la sesión o en la prueba de dos semanas | **«Por semana» se quita.** Queda solo «Lo que te queda» del mes. |
| En la prueba de dos semanas **nadie** miró ni recordó «Por semana» | Se quita o baja a letra pequeña: no se usa. |
| **3 o más** siguen la lista «Cuando te pagan» con la pantalla | La lista se queda. |
| **2 o más** creen que las ✓ se ponen a mano | Se agrega una línea que diga de dónde salen. |
| En la prueba, **nadie** con día de pago en esas semanas anotó sus pagos cerca del día de pago | La lista no está moviendo a nadie. Antes de agregarle cosas, se prueba el evento de calendario del día de pago (6e9 B, enganche). No se quita todavía: dos semanas es poco. |
| Aviso aparte: **1 o más** cuentan dos veces la casa, un préstamo o la planilla en lo básico | Se revisa la ayuda de lo básico y se escribe la frase de planilla (pregunta 4 de 6e9 B). |

Sobre «gastar más o menos»: con 5 a 8 personas **no se puede saber** si «por semana» hace gastar más en general. Solo se pueden ver alarmas (ejemplos concretos). Por eso el criterio usa ejemplos, no opiniones.

### 10.3 Fase 2: «¿Te alcanzó esta semana?»

El spec dice: «solo si 3 de 5 personas dicen que lo usarían». **Propuesta: cambiar «dicen» por «hacen».** Decirlo no cuesta nada; hacerlo sí. Hay que aprobar el cambio y escribirlo en el spec.

| Resultado | Qué se hace |
|---|---|
| **3 o más de 5** «lo usan» (contestaron las dos semanas, a tiempo, sin que les recordaras) | **Se construye la fase 2, en pequeño:** tres botones, sin monto al principio. La app cuenta, en el teléfono, cuántas semanas se contestó; en la siguiente ronda se revisa con el respaldo o en persona. |
| 2 de 5 «lo usan» | **No se construye ahora.** Queda en la lista de después. |
| 0 o 1 | **No se construye.** Se saca de los planes. |
| Muchos «dijeron» 2 en la predicción y «hicieron» 0 o 1 | Confirma que la opinión no sirve para decidir. Se anota para las próximas pruebas. |
| Varios «lo usan» pero en el cierre dicen «lo hice por vos» | Se construye solo si también hay por lo menos 2 ejemplos de que les sirvió para algo. |

### 10.4 Fase 3: mensajes del banco, anotar un gasto, copiar de una foto

| Resultado | Qué se hace |
|---|---|
| Hay **15 mensajes o más** de **5 entidades**, cada entidad con un SINPE mandado y uno recibido, y compras de al menos 3 bancos | **Se puede empezar la fase 3** (cuando Wilmer la apruebe en el spec). |
| Falta alguna entidad | Se busca a alguien de esa entidad solo para los mensajes. La fase 3 espera. |
| Algún banco manda avisos que no se pueden copiar (solo en la app) | «Pegar» no le sirve a ese banco. Se anota en el spec para no prometerlo. |
| Mediana para anotar un gasto **≤ 10 s** | Anotar a mano con un solo campo es realista. |
| Mediana **entre 10 y 20 s** | Solo monto; nada de categoría ni nota obligatorias. |
| Mediana **mayor que 20 s** | Anotar gasto por gasto no es viable como costumbre: «Pegar» pasa a ser el camino principal. |
| **0 o 1** copian solos el total de una foto | La app no se apoya en Live Text. A lo sumo, una frase de ayuda. |
| **3 o más** lo hacen solos | La ayuda de «Pegar» puede nombrarlo. |

### 10.5 Datos que faltan

| Resultado | Qué se hace |
|---|---|
| **2 o más de 5** cobran dos veces al mes o por semana | La quincena completa (6e9 B, «después de la beta») sube al primer lugar de lo que sigue a la beta. |
| Alguien cobra por semana | Se agrega «Cada semana» a la pregunta futura de «¿Cada cuánto te pagan?». |
| Alguien con préstamo por planilla lo contó dos veces (salario neto y además en Deudas o en lo básico) | Se escribe la frase de planilla (pregunta 4 de 6e9 B) antes de repartir la beta. Basta **una** persona: es un número equivocado en el plan. |
| Menos de la mitad encontró **3 o más** facturas electrónicas en su correo del último mes | **No se construye** la lectura de facturas (LEEME B2 pide 10 personas: se completa con la encuesta). |
| La mitad o más encontró 3 o más, y la encuesta llega a 10 personas con facturas | Se considera, después de «Pegar». |
| Bancos | Solo sirve para saber a quién pedirle mensajes. No decide nada. |

### 10.6 Otras preguntas del spec

| Resultado | Qué se hace |
|---|---|
| **2 o más** eligen el Préstamo personal (la más grande o la de cuota más alta) como «la más cara» | Se cambia la etiqueta. Propuestas para probar: «la que cobra más intereses primero» o «la de tasa más alta primero». |
| 0 o 1 | «La más cara» se queda. |
| Un dibujo lo describen **3 o más** como algo pequeño que lleva a algo grande, y como algo bueno | Ese dibujo queda. |
| **2 o más** leen el dominó como algo malo («todo se cae») y otro dibujo no tiene ese problema | Se cambia por ese otro. |
| Ninguno llega a 3 | Queda el dominó (el que ya está). No se gasta más tiempo en esto. |
| **3 o más** aciertan, después de verla, cuánto les queda y en qué se va más | La barra del salario pasa al spec como propuesta. |
| Menos de 3 | Queda parqueada. |

---

## 11. Preguntas para `app/encuesta.html` (texto exacto en español)

El código escribe después el inglés. Van en el mismo formato de hoy (botones redondos, o cuadro de texto donde se indica). Todas son opcionales.

**Cambios a lo que ya está:**
- **Quitar** «PRO va a agregar un asistente el día de pago y el registro automático de tus correos del banco. ¿Pagarías US$2.99 al mes por eso?» (ver sección 2).
- **Cambiar** «¿Cómo te pagan?» por la pregunta 1 de abajo.
- **Cambiar** la casilla «Presupuesto» por «Tu plata», y «¿Te alcanza?» por «Hasta que te paguen».
- **Cambiar** «Encuesta Homecoming (alpha 6.15)» por la versión de la beta.

**Nuevas, en «Sobre vos»:**

1. «¿Cada cuánto te pagan?» — Una vez al mes · Por mes, con adelanto a la quincena · Cada quincena · Cada semana · Cambia: no tengo un día fijo · No tengo salario
2. «¿Te rebajan algún préstamo del salario antes de que te llegue? (asociación, cooperativa, Banco Popular u otro)» — Sí · No · No sé
3. «¿Con qué banco te llegan los avisos de SINPE Móvil o de compras? (marcá todos)» — BAC · BN · BCR · Banco Popular · Una cooperativa · Otro · No me llegan
4. «En el último mes, ¿cuántas facturas electrónicas te llegaron al correo?» — Ninguna · 1 o 2 · De 3 a 10 · Más de 10 · No sé qué es eso

**Nuevo grupo: «Armá tu plan»**

5. «En el paso 2 («¿Cuánto más podés pagar cada mes…?»), ¿qué escribiste?» — Lo que puedo pagar además de lo que ya pago · Todo lo que pago al mes, junto · Lo de una quincena · Nada (0) · No me acuerdo
6. «Con tus palabras, ¿qué quiere decir «mínimos y cuotas»?» — cuadro de texto
7. «Cuando la app dice «la más cara», ¿cuál deuda es?» — La que más debo · La que cobra más intereses · La que tiene la cuota más alta · No sé

**Nuevo grupo: «Tu plata»**

8. «¿Qué es «Lo que te queda»?» — Lo que tengo en el banco ahora · Lo del mes para lo que no es básico · Lo que tengo que ahorrar · No sé
9. «¿Miraste el número «por semana» para decidir un gasto?» — Varias veces · Una vez · No · No lo vi
10. «Ese número por semana, ¿te hizo gastar…?» — Más · Igual · Menos · No sé
11. «El día que te pagaron, ¿abriste Homecoming?» — Sí, y seguí la lista · Sí, pero no seguí la lista · No · No me han pagado desde que la tengo
12. «Si una vez por semana la app te preguntara «¿Te alcanzó esta semana?» (Sí · Justo · Me pasé), ¿cuántas veces creés que la contestarías en un mes?» — 0 · 1 · 2 · 3 · 4
13. «¿Sabés copiar un número de una foto o de una captura (mantener el dedo sobre el texto y tocar Copiar)?» — Sí, lo hago · Sé que se puede, pero no lo hago · No sabía · No sé

Notas para leer las respuestas: la 5, la 10 y la 12 son opiniones (lo que la gente cree que hizo o haría). Pesan menos que lo observado en las sesiones. Sirven para ver si la beta más amplia se parece a las 5 a 8 personas. La 4 y la 1 sí sirven como dato: son hechos de la vida de la persona.

---

## 12. Calendario y tu tiempo

**Día 0 = el día en que «Tu plata» fase 1 está publicada en el enlace de la beta.** Si ese día fuera el viernes 2 de octubre, las fechas quedan como en la última columna.

| Cuándo | Qué | Quién | Tu tiempo | Ejemplo |
|---|---|---|---|---|
| Ya (antes del día 0) | Aprobar este plan; los criterios de la sección 10 entran al spec (con el cambio «dicen» → «hacen») | Wilmer, luego código | 1 h | lun 28 – mié 30 set |
| Ya | Empezar a pedir mensajes del banco (no espera a nada) | Wilmer | 30 min | desde el 28 set |
| Ya | Mandar el mensaje a quienes te presentan gente; filtro; agendar | Wilmer | 1,5 h | 28 set – 2 oct |
| Ya | Generar bolinchas y piedras en ChatGPT; boceto de la barra; tarjetitas; imprimir hojas | Wilmer | 1,5 h | 29 set – 1 oct |
| Ya | Encuesta con las preguntas nuevas (sección 11) | Código, Wilmer aprueba | 15 min | 29 set – 1 oct |
| Día 1 | Sesión de ensayo con alguien cercano (no cuenta) | Wilmer | 45 min | sáb 3 oct |
| Días 2 a 8 | 5 a 8 sesiones: 1 o 2 por día. Primero quienes cobran por quincena (así su prueba incluye el 15). A quien cobra por mes a fin de mes, agendalo más tarde (ver abajo) | Wilmer | 45 min cada una (30 + 15 de notas) | 5 – 10 oct |
| Días 2 a 22 | Pruebas de dos semanas: anotar respuestas de WhatsApp | Wilmer | 5 min por día | 5 – 24 oct |
| Días 2 a 15 | Revisar y guardar mensajes del banco | Wilmer | 1 min por mensaje; unos 30 min en total | 5 – 17 oct |
| Días 16 a 22 | Llamadas de cierre (10 a 15 min) y encuesta | Wilmer | 15 min cada una | 19 – 24 oct |
| Día 23 | Llenar el resumen; aplicar los criterios; sesión con Claude para los cambios al spec | Wilmer + Claude | 2 h | lun 26 oct |

**Quien cobra por mes a fin de mes:** si su sesión es la semana del 5, la prueba de dos semanas no llega a su día de pago del 30. Opción simple: hacé igual la sesión esa semana y arrancá su prueba el 19 o el 20 de octubre, para que incluya el 30. Eso corre el cierre a inicios de noviembre solo para esas personas. La decisión de la fase 2 se puede tomar igual con las primeras 5 que terminen.

**Tu tiempo total:** entre **15 y 19 horas** en unas 4 semanas.
- Preparación: unas 5 horas.
- Sesiones: de 4 a 6 horas (5 a 8 personas).
- Durante la prueba: unas 2 horas (5 minutos al día).
- Cierres: de 1,5 a 2 horas.
- Mensajes del banco: 1 hora.
- Resumen y decisiones: 2 horas.

Traslados no incluidos. Con videollamadas bajan.

**Lo que necesitás del código antes de empezar:** «Tu plata» fase 1 publicada; la encuesta con las preguntas nuevas. **Opcional:** la página de prueba para medir el tiempo de anotar un gasto (1 hora; va al spec primero). **Después de las sesiones:** la guía del tester al día (para no ensuciar el paso 2 antes de probarlo).

---

## 13. Límites, dichos de frente

- **5 a 8 personas no son una encuesta.** Sirven para encontrar lo que confunde y para ver alarmas. No sirven para decir «el 60 % de los ticos…».
- **Vos sos el dueño de la app.** Aunque sigás el guion, la gente se va a cuidar de criticarte. Por eso se mide lo que hacen y se buscan personas que no conocés bien.
- **La prueba de dos semanas por WhatsApp no es la app.** Contestarte a vos es más fácil que acordarse de abrir la app. Si falla ahí, fallaría en la app. Si pasa, hay que volver a medir dentro de la app.
- **Anotar en Notas no es anotar en Homecoming.** Da una idea de cuánto tarda lo básico (abrir y escribir); no mide el diseño final.
- **Dos semanas es poco** para saber si la gente sigue la lista del día de pago. Para quien cobra por mes, puede que ni siquiera le toque un día de pago.
- **Los umbrales son decisiones, no ciencia.** Están escritos antes para que el resultado no se acomode después. Si algo sale raro, se discute con las palabras de la gente, y el cambio de criterio se escribe en el spec con fecha.

---

## Cómo llegué aquí

- **Qué supuse.** Que «Tu plata» fase 1 va a estar publicada en días (por eso la sesión es una sola, con plan B partido en dos). Que las sesiones son en el Valle Central y en persona. Que el ejemplo de 88×66 de los dibujos se puede mostrar en tu teléfono al tamaño de la app.
- **Qué pesé más.** Medir conductas y no opiniones, porque es tu pedido y porque los veredictos de la investigación refutaron casi todo lo que venía de opiniones o de «personas simuladas». Proteger la promesa de privacidad: nada de montos en las notas y ninguna muestra en el repo.
- **Dónde tengo dudas.** Los umbrales (60 s, 10 y 20 s, «2 o más») son razonables pero inventados. No sé si 30 minutos alcanzan con gente mayor: el ensayo lo va a decir. La prueba de dos semanas por WhatsApp puede inflar el uso; lo dije y lo compensé con la regla de «construir pequeño y volver a medir». No verifiqué que el «Escanear texto» del teclado del iPhone funcione dentro de la app (sigue pendiente de tu prueba de 2 minutos).
- **Qué encontré de paso.** «Tarjeta cara» no separa «cara» de «grande»; la guía del tester enseña a escribir el total; la encuesta pregunta por un PRO que no existe.
- **Sesgos posibles.** Tiendo a planes completos y largos; lo compensé marcando qué se puede cortar. También tiendo a proteger lo que ya está en el spec (el dominó, la lista): por eso cada criterio dice también qué resultado lo quita.
