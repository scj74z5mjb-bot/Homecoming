# Plan de pruebas con personas · beta de Homecoming

Para Wilmer · 2026-09-28 · versión final (corregida con dos críticas: método y factibilidad)
App: v7.50 publicada (caché `homecoming-v7.50`). Cuando el plan se escribió era v7.34; entre v7.40 y v7.50 no cambió ningún texto ni el recorrido (R6, 2.10), así que la línea base de abajo mide lo mismo que vio la tester.

**Actualizado 2026-09-30 (A5b).** Después de la sesión con la primera beta tester real (`2026-09-30/simplificar/00-sesion-beta-tester.md`) y del crítico de completitud (`2026-09-30/simplificar/r6-completitud-informe.md`, sección 4, punto 2), el plan mide también el **primer uso**: idioma, las 3 preguntas, Hoy y el recorrido, desplazarse, los consejos de cada pestaña, Armá tu plan, la letra, elegir camino y Progreso. Y graba la pantalla, no solo el audio. Lo nuevo está marcado «2026-09-30» en cada sección: filas 7a–7i de la sección 1; bloques 0b, 2, 4b y las marcas de los bloques 3 y 4 en la sección 6; las 12 palabras en la llamada de cierre (sección 7); la hoja 9d de una página; el criterio 10.7 (sin umbrales); la sección 15 (10 minutos con la tester o con su hija). Nada de lo que ya estaba se quitó; la sesión pasa de unos 40 a unos 45–50 minutos y tu tiempo total sube 2 a 3 horas.

**Lo que decidís vos con esta actualización (6 cosas):**
1. Grabar la pantalla del teléfono de la persona (sección 4 y 5). Si no, la línea base sale solo del cronómetro y de tus ojos, y vale menos.
2. Sesión de 45–50 minutos, o recortar: el dominó y la búsqueda de facturas pueden ir por WhatsApp (bloque «Si se acaba el tiempo»).
3. Las 12 palabras: en la llamada de cierre (propuesto) o limpias en el bloque 1 (+5 min en la sesión).
4. El «con 1 basta» de 10.7 para el recorrido perdido y para «Español» no encontrado.
5. Si la sesión de 10 minutos con la hija cuenta como primera hoja 9d o solo como ensayo (sección 15).
6. Que un agente mida las capturas a la medida del teléfono de la tester (un Pro Max; sección 2, punto 7) antes de comparar sus quejas con lo medido a 390 px.

**Estado: propuesta.** No se ejecuta hasta que lo aprobés. Los criterios de decisión (sección 10) entran al spec **antes** de la primera sesión (regla 1). Así nadie los acomoda después de ver los resultados.

Cuando lo aprobés, este archivo va a `docs/investigacion/PLAN-PRUEBAS-BETA.md` (el spec 6e9 B ya apunta ahí). Las hojas llenas **no** van al repo (sección 11).

---

## 0. En una página

- **Qué:** 5 a 8 personas usan Homecoming delante tuyo, **unos 45 a 50 minutos** (eran 40; lo de más es el primer uso observado con cronómetro y Progreso), en su propio teléfono, con la pantalla grabada si aceptan. Después, dos semanas en su casa y una **videollamada de 25 minutos** al final (eran 20; los 5 de más son las 12 palabras). Aparte, gente que quiera ayudar te manda 3 avisos de su banco, tapados.
- **Para qué:** decidir con lo que hace la gente, no con lo que opinamos:
  1. si el paso 2 de Armá tu plan se entiende o hay que cambiar la pregunta;
  2. si «Lo que te queda», «Por semana» y la lista «Cuando te pagan» se quedan, se cambian o se quitan;
  3. si se construye la fase 2 («¿Te alcanzó esta semana?»);
  4. si ya se puede empezar la fase 3 (Anotar un gasto y «Pegar» el aviso del banco);
  5. datos que faltan: cada cuánto les pagan, rebajos por planilla, facturas electrónicas;
  6. de paso: «la más cara», el dominó y la barra del salario;
  7. **(2026-09-30) la línea base del primer uso:** cuánto tarda, cuántas ayudas pide y dónde se traba una persona nueva en los 8 momentos que trabaron a la tester. Esto **no decide nada por sí solo**: es el «antes» contra el que se compara la reescritura de la fase 3 (`2026-09-30/simplificar/LEEME.md`, sección 4), con la misma hoja y las mismas frases.
- **Regla de oro:** medir lo que la gente **hace**. Lo que **dice** que haría se anota aparte y pesa menos. Los conocidos dicen que sí a todo por cariño.
- **Tu tiempo:** entre **22 y 28 horas**, repartidas en unas 5 semanas (sección 13). Sin contar traslados. (Eran 20 a 25: la grabación de pantalla se ve a 2× y suma unos 25 minutos por persona.)
- **Cuántas personas:** 5 es el mínimo; 8 es mejor. Con 5 se encuentran los problemas grandes de entendimiento. **No** alcanzan para sacar porcentajes ni para saber si algo hace gastar más: para eso solo sirven como alarma.

---

## 1. Qué queremos averiguar y dónde se mide

| # | Pregunta | Cómo se mide | Dónde | Criterio |
|---|---|---|---|---|
| 1a | Paso 2: ¿escriben lo de más o el total? | El número que escriben, sin ayuda; después, cómo lo explican | Sesión, bloque 3 | 10.1 |
| 1b | ¿Qué entienden por «mínimos y cuotas»? ¿Qué palabra usan ellos? | Sus palabras exactas | Sesión, bloque 3 | 10.1 |
| 2a | ¿Entienden «Lo que te queda» (no es lo del banco)? | Qué dicen que es, antes de cualquier pista | Sesión, bloque 4 | 10.2 |
| 2b | ¿«Por semana» les sirve? ¿Les hace gastar más? | Cómo lo explican (sesión) y ejemplos **reales** en dos semanas | Bloque 4 y llamada de cierre | 10.2 |
| 2c | ¿Siguen la lista «Cuando te pagan»? | Qué hacen con la pantalla; si anotaron pagos cerca del día de pago | Bloque 4 y llamada de cierre | 10.2 |
| 2d | ¿Encuentran el ahorro en «Tu plata»? | Dónde lo buscan | Bloque 4 | 10.2 |
| 3 | ¿Usarían «¿Te alcanzó esta semana?»? | Si contestan un recordatorio semanal dos semanas, sin que vos les recordés | Prueba de dos semanas | 10.3 |
| 4a | Avisos del banco para «Pegar» | 15 muestras de 5 bancos, tapadas | Aparte (sección 8) | 10.4 |
| 4b | ¿Cuánto tardan en anotar un número? (meta: menos de 10 s) | Cronómetro | Llamada de cierre | 10.4 |
| 4c | ¿Saben copiar texto de una foto (Live Text o Lens)? | Lo intentan con una foto de un recibo | Llamada de cierre | 10.4 |
| 5 | Cada cuánto les pagan, planilla, facturas electrónicas | Preguntas directas y una búsqueda en su correo | Bloque 5 y encuesta | 10.5 |
| 6a | «La más cara» ¿se lee como «la más grande»? | Qué deuda eligen en una tarjetita | Bloque 1 | 10.6 |
| 6b | El dominó de la bola de nieve | Qué ven y si es bueno o malo | Bloque 1 | 10.6 |
| 6c | Barra del salario | Qué recuerdan después de verla 5 segundos | Llamada de cierre | 10.6 |
| 7a | *(2026-09-30)* Idioma: con el teléfono en inglés, ¿encuentra «Español» sin ayuda? ¿En cuántos segundos? | Grabación de pantalla (segundos) y ayudas contadas en la hoja 9d | Bloque 2 | 10.7, línea base |
| 7b | Las 3 preguntas: segundos, ayudas, en cuál se detiene, qué **tipo** de número pone (salario, renta o pensión, inventado) | Grabación y hoja 9d | Bloque 2 | 10.7 |
| 7c | Hoy y el recorrido: ¿toca «Siguiente», «Saltar», una pestaña o lo atenuado? ¿Cuántas tarjetas ve? ¿En cuántos segundos se desplaza sola? | Grabación y hoja 9d | Bloque 2 | 10.7 |
| 7d | Consejos de cada pestaña: cuánto los deja abiertos, cómo los cierra, si dice qué explicaban | Grabación y hoja 9d | Bloques 3, 4 y 4b | 10.7 |
| 7e | Armá tu plan, paso 1: segundos de la primera deuda, en qué caja se detiene, si encuentra «Ya anoté todas» | Grabación y hoja 9d | Bloque 3 | 10.7 |
| 7f | Letra: cuántas veces acerca el teléfono, entrecierra los ojos, pide letra más grande o se salta lo gris; con el tamaño de letra de su teléfono al lado | Hoja 9d (en vivo) y bloque 0b | Toda la sesión | 10.7 |
| 7g | Elegir camino: segundos hasta elegir, si abre «¿Qué es?», si explica con sus palabras la diferencia | Grabación y hoja 9d | Bloque 3 | 10.7 |
| 7h | Progreso: qué busca, hasta dónde baja, qué dice del historial; y llegar sola a «Ya pagué» (segundos) | Grabación y hoja 9d | Bloque 4b | 10.7 |
| 7i | Las palabras de aquí: qué entiende y cómo le dice a 12 términos (mínimo, cuota, saldo, tasa…) | Sus palabras exactas, del audio | Llamada de cierre (o bloque 1, decidís vos) | 10.7 |

**Qué no se prueba con personas:** la pregunta 3 del spec 6e9 B (si los logros de meses al día se cortan) la decidís vos. La logística de la beta más amplia (8 a 12 personas, dos períodos de pago, por dónde llegan los comentarios; LEEME A1, fila 9) queda fuera de este plan: se decide aparte, con lo que salga de aquí.

---

## 2. Cosas que conviene saber o arreglar antes

1. **«Tarjeta cara» no sirve para probar «la más cara».** Ahí la Tarjeta principal es **a la vez** la más grande y la más cara. Si alguien confunde «cara» con «grande», igual elige bien y no nos enteramos. El ejemplo que sí las separa es **«Dos caminos distintos»**: la más cara es la Tarjeta (₡1,500,000 al 36 %); la más grande es el Préstamo personal (₡2,600,000 al 19 %). El bloque 1 usa esos números en papel.
2. **La guía del tester enseña el error que queremos medir.** `app/guia.html` dice «2. Cuánto podés pagar al mes.», habla de la pestaña «Ahorro» y promete «nadie más los ve» (en la sesión vos sí los ves). **En las sesiones nadie lee la guía.** Se actualiza después de las sesiones.
3. **La encuesta pregunta por un PRO que no existe** («¿Pagarías US$2.99 al mes?»), dice «alpha 6.15», tiene la casilla «Presupuesto» y dice que las respuestas «se mandan solas» (no es así: la persona las manda por WhatsApp, con su nombre). Se arregla antes (sección 12).
4. **La bienvenida pregunta «¿Cuánto pagás al mes, en total, a tus deudas?»** minutos antes del paso 2. Eso puede empujar a escribir el total. No se cambia: es parte de lo que medimos.
5. **«Tu plata» ya está construida.** El día 0 es el día en que se sube el caché a `homecoming-v7.34` y se publica. Sin eso, los teléfonos siguen mostrando v7.33.
6. **«Ya pagué» con intereses en 0 baja la deuda más de lo real** (LEEME A1, fila 3). Si alguien usa la app dos semanas con sus números, puede ver un saldo que no es. Lo mejor es arreglarlo antes del día 0 (2 h). Si no da tiempo, el mensaje del día 0 lo avisa (sección 7).
7. **(2026-09-30) Lo que ya sabemos de la primera tester real** (`2026-09-30/simplificar/00-sesion-beta-tester.md`): iPhone 17 Pro Max, app instalada, teléfono en inglés; no encontró «Español»; no vio «Saltar» ni «Siguiente»; tocó la pestaña Hoy (eso cierra el recorrido sin aviso y no vuelve: M3 y V3 lo midieron); no sabía que la pantalla seguía; «muchas cajas» en Armá tu plan; letra pequeña que compite; elegir camino abrumador; Progreso con la tabla de ejemplo enorme. Nada de eso tiene un número sobre la persona, porque no se grabó (R6, sección 1: 8 de 8 momentos con número sobre la pantalla, 0 de 8 sobre ella). Por eso este plan ahora graba la pantalla y cuenta tiempo y ayudas. Ojo: las mediciones de los agentes se hicieron a 390 px de ancho (y a 320 y 360); un Pro Max es más ancho (ronda los 440 puntos según tablas de desarrolladores; no lo medí) y más alto, así que **lo que se corta abajo en su teléfono no es lo que se corta a 390×797**. Antes de comparar sus quejas con las capturas, un agente tiene que medir a su tamaño.

---

## 3. A quién buscar

### Perfiles

Buscá 5 como mínimo, una de cada fila en negrita. Si conseguís 8, agregá las otras. Una persona puede cubrir dos perfiles.

| Perfil | Por qué | Qué prueba mejor |
|---|---|---|
| **Cobra por quincena** (o por mes con adelanto: sector público, CCSS, MEP) | La app supone un pago al mes | Si escribe lo de una quincena; «Por semana»; la lista |
| **Solo préstamos**, ojalá uno rebajado por planilla (asociación, cooperativa, Popular) | Nunca vio «mínimo» en la app | «Mínimos y cuotas»; si cuenta dos veces el rebajo |
| **Ingreso que cambia** (plataforma, negocio propio, trabajo por día) | No tiene día de pago fijo | «Lo que te queda», «Por semana», la lista |
| **Dos o más tarjetas** | El caso típico de «la más cara» | Paso 2, paso 4 |
| **Más de 55 años**, o alguien que lea despacio | Lee cada palabra | Todo el texto |
| Cobra por semana (construcción, agro) | La app no lo contempla | «Por semana» |
| Vive fuera del Valle Central | Las palabras pueden sonar distinto | Vocabulario |
| Sin deudas, o casi | «Tu plata» es para todos | «Tu plata» sin ruido |

**Teléfonos:** por lo menos 1 con Android (Lens en vez de Live Text).

**No sirven:** gente que trabaja en banca, finanzas o haciendo apps; quien ya vio Homecoming; tu pareja y la familia de la casa. Máximo 1 persona cercana, y solo para el ensayo (no cuenta).

### Cómo reclutar

«Sesgo» aquí quiere decir: la persona te quiere o te conoce y, sin darse cuenta, dice lo que cree que te va a gustar. Y en Costa Rica, un número desconocido que pregunta por plata suena a estafa. Por eso:

1. **Que la persona dé el primer paso.** Le pedís a 3 o 4 conocidos que **reenvíen** un mensaje a 2 o 3 personas. Si les interesa, esas personas te escriben a vos. Así nadie te cuenta nada de nadie (ni quién tiene deudas).
2. **Que quien reenvía diga que sos de confianza.**
3. **Nunca pedís claves, códigos, fotos de tarjetas ni SINPE.** Y lo decís.
4. **No decís qué esperás encontrar.** Nada de «quiero ver si se entiende el paso 2».
5. **Decís que buscás problemas:** «Si algo no se entiende, es culpa de la app, no tuya.»
6. **Agradecés igual a todos:** un café o una merienda, antes de empezar. Nunca un premio por «buena» opinión.

### Mensaje para tus conocidos (WhatsApp)

> Hola, [nombre]. Estoy probando una app para ordenar las deudas y la plata del mes. Busco gente que la use unos 45 minutos mientras yo miro qué se entiende y qué no. Mejor si son personas que yo no conozco mucho. ¿Me ayudás reenviándole el mensaje de abajo a 2 o 3 personas que creás que les puede servir? Si les interesa, que me escriban. No hace falta que me contés nada de ellas. Y si podés, deciles que soy de confianza. ¡Gracias!

### Mensaje para reenviar (va justo debajo, en otro mensaje)

> Hola. Wilmer, un conocido mío, está probando una app gratis para ordenar las deudas y la plata del mes. Busca personas que la usen unos 45 minutos en su propio celular, mientras él mira qué se entiende y qué no. Dos semanas después, una videollamada de 25 minutos. No hay que saber nada de finanzas. Casi todo el mundo tiene alguna tarjeta o algún préstamo; si no, también le sirve. Él nunca pide claves, códigos, fotos de tarjetas ni SINPE. Si te interesa, escribile al [tu número].

### Filtro (cuando te escriben)

> ¡Hola! Gracias por escribirme. Antes de agendar, contestame esto (con una palabra basta):
> 1. ¿Qué celular tenés? (iPhone o Android; si sabés el modelo, mejor)
> 2. ¿Cada cuánto te pagan? (por mes, por quincena, por semana, cambia, no tengo salario)
> 3. ¿Qué deudas tenés? (tarjetas, préstamos, las dos, ninguna) ¿Como cuántas en total?
> 4. ¿Trabajás en un banco, en finanzas o haciendo apps?
> 5. ¿Más o menos qué edad tenés? (menos de 30, de 30 a 55, más de 55)
>
> Nunca te voy a pedir claves, códigos, fotos de tu tarjeta ni que me hagás un SINPE.

(La pregunta del banco se quitó del filtro: suena a estafa y ya no se usa en la sesión.)

---

## 4. Consentimiento y qué se promete

### La frase, al empezar (dicha; si querés, también por WhatsApp)

> «Vas a usar la app y decir en voz alta lo que pensás. Voy a ver tu pantalla y, si me dejás, la grabo con la grabación que trae tu teléfono, para ver después cuánto tarda cada cosa. En la grabación se ven los números que escribás: si preferís, poné números inventados o redondos, para la prueba da igual. Yo anoto lo que hacés y decís, pero no tu nombre ni tus montos. La grabación me la pasás vos al final, la borrás de tu teléfono, y yo la borro en una semana. Podés decirme que no grabe, saltarte algo o parar cuando querás.»

### Lo que se promete (y se cumple)

- **Lo que escribís en la app se queda en tu teléfono.** Yo lo veo durante la sesión, pero no anoto montos ni nombres de deudas, ni tomo fotos de tu pantalla. **La grabación de pantalla sí los muestra** (2026-09-30): por eso te ofrezco números inventados, la grabación se hace en tu teléfono, me la pasás vos por AirDrop, y la borro a más tardar en una semana, también de «Eliminados recientemente». Si decís que no, no se graba y la sesión vale igual: los tiempos salen de mi cronómetro.
- **Mis notas van con un código** (P1, P2…), sin tu nombre. La lista de quién es quién la guardo aparte y la borro al terminar.
- **Audio, solo si decís que sí** (Notas de voz del iPhone; o el micrófono de la grabación de pantalla, que lo deja en el mismo archivo). Lo borro a más tardar en una semana, también de «Eliminadas recientemente». No se lo paso a ninguna inteligencia artificial. La grabación de pantalla, tampoco.
- **Lo que me mandés** (respuestas, avisos del banco, la encuesta) pasa por WhatsApp y lo guardo en mi iPhone, en notas con clave, que se respaldan en mi iCloud. La encuesta me llega con tu nombre.
- **Uso Claude, una inteligencia artificial que corre en internet,** para ordenar mis notas (con código, sin nombres) y, cuando junte los avisos del banco ya tapados, para escribir el código que los lee. Si te arrepentís antes de eso, lo borro. Después, no puedo garantizar que se borre de allá.
- **Nada va a un archivo público** ni al repositorio del código.
- **Al terminar, borro** la lista de códigos, las hojas y los chats de la prueba.

Eso cumple la promesa de la app, «tus datos se quedan en tu teléfono», salvo lo que vos decidás mandar.

### Antes de empezar la primera sesión (una sola vez, 10 min)

- En WhatsApp: Ajustes → Chats → Copia de seguridad → activá la **copia cifrada de extremo a extremo**. Así, si WhatsApp respalda en iCloud, los chats de la prueba van cifrados.
- En Notas: creá una carpeta «Homecoming privado» con notas bloqueadas (mantener el dedo sobre la nota → Bloquear).
- *(2026-09-30)* En Fotos: confirmá que el álbum «Oculto» pide Face ID (Ajustes → Apps → Fotos → «Usar Face ID»; viene encendido de fábrica en iOS 16 o más nuevo, de memoria). Ahí van las grabaciones de pantalla. Las notas bloqueadas no son para videos de 45 minutos.

### Si otra persona hace una sesión sin vos (opcional)

Si alguien de confianza puede hacer 1 o 2 sesiones sin vos en la sala: dice la misma frase, sigue las mismas reglas (código, nada de montos), y la persona sabe de antemano quién va a estar. Si esas sesiones encuentran más problemas que las tuyas, es una **pista** de que con vos la gente se cuida de criticar. Con 1 o 2 sesiones no es prueba.

---

## 5. Qué preparar

### Una sola vez

- [ ] **Ensayo** completo y cronometrado con alguien cercano, **antes de agendar** a nadie. No cuenta en los resultados. Si pasa de 45 minutos, cortá (sección 6, «Si se acaba el tiempo»).
- [ ] La **tarjetita de «la más cara»** (papel o una nota), con esto y nada más:

  | Deuda | Debés | Tasa al año | Pago del mes |
  |---|---|---|---|
  | Tarjeta | ₡1,500,000 | 36 % | ₡65,000 |
  | Préstamo personal | ₡2,600,000 | 19 % | ₡80,000 |
  | Préstamo del celular | ₡900,000 | 14 % | ₡18,000 |

  (Son los números de «Dos caminos distintos». La más cara es la Tarjeta. La más grande y la de pago más alto es el Préstamo personal. La más pequeña es el Préstamo del celular.)
- [ ] El **dominó** (`arte/aprobadas/4-nuevas-v732/domino-day.png`) en tu teléfono, del tamaño en que sale en la app. Las bolinchas y las piedras **no** se hacen ahora (ver 10.6).
- [ ] El **boceto de la barra del salario** en papel (ver la llamada de cierre).
- [ ] Una **foto de un recibo** tico, sin datos de nadie (uno tuyo del súper), por si la persona no tiene uno a mano en la llamada de cierre.
- [ ] La **tarjetita de papel:** «¿Te alcanzó esta semana?  Sí · Justo · Me pasé».
- [ ] La **hoja de bolsillo** impresa (sección 9), una por persona.
- [ ] *(2026-09-30)* La **hoja de primer uso** (sección 9d) impresa apaisada, una por persona, y un lapicero. El cronómetro es el del reloj de tu teléfono.
- [ ] *(2026-09-30)* **Probar la grabación de pantalla y el AirDrop en el ensayo, de punta a punta:** grabar los 45 minutos con micrófono, pasarla a tu iPhone, guardarla en «Oculto», borrarla del otro teléfono. Anotá cuánto pesa y cuánto tarda en pasar: no lo sé de memoria, y decide si hace falta espacio libre o cable.
- [ ] *(2026-09-30)* Las 7 rutas de Ajustes del bloque 0b confirmadas en tu iPhone (2 minutos; las escribí de memoria porque el soporte de Apple está bloqueado desde aquí).

### Antes de cada sesión

- [ ] En tu teléfono, el enlace de la beta (v7.34 publicada).
- [ ] La hoja de bolsillo con el código de la persona (P1, P2…).
- [ ] Notas de voz lista, por si no acepta la grabación de pantalla o su teléfono no la tiene. Cronómetro: sí hace falta ahora (bloque 0b lo arranca; la hoja 9d lleva el minuto de cada momento; los segundos finos salen del video).
- [ ] Pedile que active «No molestar», para que no se vean mensajes suyos (con la pantalla grabada, importa el doble).
- [ ] *(2026-09-30)* En **su** teléfono, antes de abrir la app: «Grabación de pantalla» en el Centro de control y AirDrop encendido (pasos abajo). Si es Android, el grabador de pantalla de los ajustes rápidos (Android 11 o más nuevo).

**Dónde:** en persona es mejor. Si no se puede, videollamada de WhatsApp compartiendo pantalla.

### Grabar la pantalla (2026-09-30; pasos de memoria, confirmalos en tu iPhone antes del ensayo)

1. **Una vez, en su teléfono:** Ajustes → Centro de control → agregar «Grabación de pantalla», si no está.
2. **Al empezar (bloque 0b):** abrir el Centro de control (deslizar desde la esquina superior derecha), **mantener presionado** el botón de grabar, encender el **micrófono** y tocar «Iniciar grabación». Cuenta 3 segundos; arriba queda un indicador rojo. Con el micrófono encendido, el audio va en el mismo archivo y Notas de voz sobra.
3. **Durante:** nada. Si igual entra una notificación suya, queda grabada: la recortás en tu teléfono (Fotos → Editar) antes de guardarla y se lo decís.
4. **Al terminar (bloque 7):** tocar el indicador rojo → Detener. El video queda en Fotos, en **su** teléfono.
5. **Pasarlo, con ella al lado:** Fotos → el video → Compartir → AirDrop a tu iPhone. Lo movés al álbum «Oculto». Después, que ella lo borre de Fotos y de «Eliminados recientemente» (Fotos → Álbumes → al final), con vos mirando. Es parte de la promesa de la sección 4.
6. **Android:** el grabador de los ajustes rápidos tiene la misma opción de micrófono. El archivo pasa por cable o por WhatsApp **como documento** (como video se comprime y se pierde la letra pequeña). Probalo en el ensayo si va a haber un Android.

**Qué da la grabación:** los segundos de cada cosa (hasta «Español», hasta desplazarse, hasta «Confirmar pago»), cuánto tiempo estuvo abierto cada consejo, si el teclado tapó «Siguiente» (R6, hueco 11), hasta dónde bajó en Progreso, y lo que decía mientras tanto. **Qué no da:** el dedo. iOS no dibuja los toques en la grabación (de memoria; lo ves en el ensayo). Por eso te sentás a su lado, del lado de la mano con que toca, y marcás «dónde tocó» en vivo.

---

## 6. Guion de la sesión (unos 45 a 50 minutos; eran 40)

### Reglas para vos (leelas antes de cada sesión)

- **No expliqués la app.** Si pregunta «¿qué pongo aquí?», devolvé: «¿Qué pondrías vos?».
- **No defendás nada.** Si critica: «Gracias, lo anoto», y seguí.
- **Si se traba más de 1 minuto:** «¿Qué harías si yo no estuviera aquí?». A los 2 minutos, ayudá y anotá «con ayuda».
- **Frases que sirven siempre:** «¿Qué estás pensando?» · «¿Qué esperabas que pasara?» · «Contame más» · «¿Por qué?».
- **Frases prohibidas:** «¿Se entiende?» · «¿Te gusta?» · «¿Verdad que es fácil?» · «¿Viste que…?» · leerle la pantalla · decirle «bien» cuando acierta.
- **Las palabras exactas salen del audio,** no de tu lápiz. En vivo, solo marcás la hoja de bolsillo.
- **No anotés montos.** Anotá qué **tipo** de número escribió (lo de más, el total, lo de una quincena…).
- *(2026-09-30)* **Sentate a su lado, no enfrente.** La grabación no muestra el dedo; dónde tocó lo ves vos.
- *(2026-09-30)* **Una ayuda se cuenta con una rayita** en la hoja 9d cada vez que le decís qué tocar, dónde está algo o qué significa, sea porque preguntó o porque pasaron los 2 minutos de la regla de arriba. «¿Qué harías si yo no estuviera?» no es ayuda. Leerle la pantalla sí lo es (y está prohibido: si se te sale, contala).
- *(2026-09-30)* **En vivo, tres gestos y nada más:** rayitas de ayudas, encerrar dónde tocó, y el minuto del cronómetro al empezar cada momento. Los segundos salen del video después.

### Bloque 0 · Bienvenida (3 min)

> «Gracias por venir. Estoy probando una app para salir de deudas, y lo que busco son los problemas. Si algo no se entiende, es culpa de la app, no tuya, y me ayudás muchísimo diciéndolo. No hay respuestas buenas ni malas.»

Decí la frase de consentimiento (sección 4). Pedí permiso para grabar la pantalla con el micrófono encendido; si dice que no, solo el audio con Notas de voz; si tampoco, nada, y la sesión vale igual. Explicá **pensar en voz alta**:

> «Mientras la usás, decí en voz alta lo que ves, lo que pensás y lo que vas a tocar, como si hablaras solo. Si te quedás callado, te voy a preguntar qué estás pensando.»

### Bloque 0b · Su teléfono y su letra (2 min) — nuevo, 2026-09-30

Sin esto, las capturas de los agentes no se pueden comparar con lo que la persona vio: a 844, 797 o 664 px de alto se corta distinto (R6, 2.1), y con el zoom del sistema la app se ve como en un teléfono más angosto. Se pide **antes** de abrir la app. Lo lee ella en voz alta; vos no le tomás el teléfono.

> «Antes de empezar, ¿me leés unas cosas de los Ajustes de tu teléfono? Es para saber en qué pantalla viste la app. Yo no toco nada tuyo.»

| # | Qué | Dónde lo lee (iPhone; rutas de memoria, confirmalas en el tuyo) | Anotá en la hoja 9d |
|---|---|---|---|
| T1 | Modelo | Ajustes → General → Información → «Nombre del modelo» | «iPhone 13», «SE»… |
| T2 | Tamaño de letra | Ajustes → Pantalla y brillo → Tamaño del texto. «¿En qué rayita está el puntito, contando desde la izquierda?» De fábrica viene en la 4.ª de 7 (de memoria) | 1 a 7; y «más grande» si activó los tamaños de accesibilidad |
| T3 | Zoom de pantalla | Ajustes → Pantalla y brillo → Zoom de pantalla | Estándar · Ampliado |
| T4 | Aspecto | Ajustes → Pantalla y brillo → Aspecto | Claro · Oscuro · Automático (la app lo sigue: con Oscuro, la ve de noche) |
| T5 | Idioma | Ajustes → General → Idioma y región, el primero de la lista | Español · Inglés · otro |
| T6 | Negrita | Ajustes → Accesibilidad → Pantalla y tamaño del texto → «Texto en negrita» | sí · no |
| T7 | Anteojos | «¿Usás anteojos para leer? ¿Los tenés puestos?» | puestos · los usa y no los trae · no usa |

Android: Ajustes → Pantalla → Tamaño de fuente y Zoom de pantalla; Ajustes → Acerca del teléfono → Modelo.

Ojo con T2: **la app no sigue el tamaño de letra del iPhone** (R1). A quien tiene la letra grande en su teléfono, la app le va a parecer más pequeña de lo que a vos te parece con la tuya. Por eso se anota: no para cambiar nada en la sesión, sino para leer las rayitas de letra (momento 6) con ese dato al lado. No le pidás que cambie nada de su teléfono.

Después: encendé la grabación de pantalla con el micrófono (sección 5), arrancá el cronómetro y decí la hora en voz alta («arranco a las 3:12»). Así el audio, el video y la hoja calzan.

### Bloque 1 · En papel, antes de la app (3 min)

Va primero porque la persona todavía no vio la app: así no aprende la respuesta de la pantalla.

**«La más cara» (tarjetita):**
1. «Imaginá que estas son tus deudas. Una app te dice: "Pagá primero la más cara". ¿Cuál pagarías primero?»
2. «¿Por qué esa?»
3. «¿Y cuál sería "la más pequeña"?»

**El dominó (tu teléfono):**
4. «¿Qué ves en este dibujo?»
5. «Si este dibujo estuviera en una app para salir de deudas, ¿qué te estaría diciendo?»
6. «¿Es algo bueno o malo?»

**Marcá:** 1.1 y 1.2 (qué deuda eligió), 1.3 (dominó: bueno, malo, no sabe).

### Bloque 2 · Instalar y primer uso (8 min, su teléfono; eran 5) — ampliado 2026-09-30

Aquí se miden los momentos 1, 2 y 3 de la hoja 9d. Es lo único de la sesión que **pasa una sola vez**: si te lo perdés, no se repite. Grabación encendida y cronómetro andando desde el bloque 0b.

1. Mandale el enlace por WhatsApp. «Instalala como lo harías vos.» Si en 1 minuto no sabe, ayudá de una vez: hoy no medimos eso. De aquí en adelante, que use **la app instalada** (la de Safari guarda los datos aparte y tiene menos alto de pantalla: R6, 2.1).
2. «Como te dije: podés poner números inventados o redondos. Yo no los anoto.»
3. **Callado.** Anotá el minuto del cronómetro cuando aparece la bienvenida. Si el teléfono está en inglés, la app sale en inglés: **no le digás dónde está «Español»**. Marcá (momento 1) qué toca y cuántas ayudas pide; a los 2 minutos, ayudá y contala. Si su teléfono está en español, el momento 1 es «no aplica».
4. Las 3 preguntas (momento 2): el minuto al entrar; qué toca («Saltar» del nombre, «Siguiente», «‹ Atrás»); si se queda con el teclado abierto sin saber cómo seguir; en cuál se detiene más; qué **tipo** de número pone en la tercera (salario, renta o pensión, inventado, no sabía). Nada de montos.
5. Hoy con el recorrido (momento 3): el minuto al llegar. Marcá qué toca: «Siguiente», «Saltar», «Listo», una pestaña, lo atenuado, fuera de la tarjeta. Si toca una pestaña, el recorrido se cierra sin aviso y no vuelve (M3, V3): **no lo digás**; anotá «lo perdió» y seguí. Fijate cuándo **se desplaza sola** por primera vez. Si a los 2 minutos en Hoy no lo hizo, «¿Qué harías si yo no estuviera?»; a los 2 minutos más, ayudá y contala.
6. Cuando termine el recorrido (o lo pierda) y haya bajado al final de Hoy, o cuando pasen 4 minutos en Hoy, seguí al bloque 3.

**Del video, después:** segundos hasta «Español», hasta desplazarse, cuántas tarjetas del recorrido vio, si el teclado tapó «Siguiente». **Del audio:** qué leyó en voz alta (la tarjeta del recorrido, lo de abajo, nada), dudas en la bienvenida; si en «¿Cuánto te llega al mes?» dudó por la quincena o por un rebajo.

### Bloque 3 · Armá tu plan (12 min) — lo más importante

1. «Ahora armá tu plan de pagos. Anotá hasta 3 deudas; con números aproximados está bien.»
2. **Paso 1 (tus deudas):** solo mirá, con el minuto en la hoja 9d (momento 5, 2026-09-30): cuánto tarda la primera deuda, en qué caja se detiene más, si toca «¿Dónde la encuentro?» o «No la sé», y si encuentra «Ya anoté todas» (está debajo de «Guardar y agregar otra», que es el botón fuerte: V3). Las ayudas, con rayitas.

**Paso 2 (tu pago al mes): primero lo hace sola, después preguntás.**

3. **No digás nada** mientras está en el paso 2. Solo mirá y dejá que piense en voz alta, como en todo lo demás. Fijate si toca «Nada por ahora» y si sale el aviso «¿Escribiste el total?».
4. Cuando toque «Siguiente» y aparezca el paso 3, decí: «Antes de seguir, ¿podés tocar "Atrás" un momento?». Ya de vuelta en el paso 2:
   - «¿Qué tenías que escribir aquí?»
   - «Ese número que escribiste, ¿qué es para vos?»
   - Señalá el número grande de arriba: «Ese número de arriba, ¿qué es?»
   - Si tocó «Nada por ahora»: «¿Qué te preguntaba esta pantalla?»
5. «Gracias. Seguí.»

**Marcá (paso 2):**
- 3.1 Qué escribió: **lo de más** · **el total** · **un total menor que el número de arriba** · **lo de una quincena** · **0 con «Nada por ahora»** · **0 escrito** · **otro**.
- 3.2 El aviso «¿Escribiste el total?»: no salió · salió y corrigió · salió y siguió igual.
- 3.3 «Nada por ahora»: no lo tocó · lo tocó y sabe qué preguntaba la pantalla · lo tocó y **no** sabe qué preguntaba.

(Un total menor que el número de arriba no dispara el aviso. Si pasa, marcalo: el plan le queda armado con un pago que no es el suyo.)

**Paso 3 (ahorro):** solo mirá.

**Paso 4 (el camino), momento 7 (2026-09-30):** el minuto al llegar. Callado hasta que elija. Después: «¿Cuál elegiste? ¿Por qué?» y «Con tus palabras, ¿en qué se diferencian los dos?». Marcá si abrió «¿Qué es?» y si explica la diferencia (sí · a medias · no). Si tiene una sola deuda, el paso no sale (V2): marcá «no salió». (Del audio: la palabra que la trabó. Lo de «cuál eligió» es solo nota: después del bloque 1 ya no es independiente.)

**Así arrancás (el resumen del final):**

6. Señalá «Total al mes»: «¿Qué quiere decir este número?»
7. Señalá «Mínimos y cuotas»: «¿Y este? ¿Qué quiere decir "mínimos y cuotas"?»
8. «Cuando hablás de lo que pagás cada mes de un préstamo, ¿qué palabra usás? ¿Y de una tarjeta?»
9. Que toque «Empezar mi plan». La app pasa a Deudas y salen dos consejos: marcalos como en el momento 4 (cómo los cierra, cuánto los deja abiertos; después, «¿Qué te decían esos cuadritos?»).

**Marcá:** 3.4 «Total al mes» (lo que pago a deudas · lo que me sobra o me queda · otra) · 3.5 «Mínimos y cuotas» (lo explica · a medias · no). Sus palabras para préstamo y tarjeta: del audio.

### Bloque 4 · Tu plata (8 min)

1. «Tocá la pestaña Tu plata.» Al entrar salen dos consejos (momento 4 de la hoja 9d, 2026-09-30): callado mientras los lee o los cierra; marcá cómo los cierra. Cuando se vayan, una sola pregunta: «¿Qué te decían esos cuadritos?» (lo explica · a medias · no). Después: «Contame qué ves.» Dejala hablar 1 minuto. Si no nombra el dibujo de la pestaña, señalalo: «¿Qué es este dibujo?» (la tester dijo «una medusa o una campana»; anotá su palabra).
2. Si le pide lo básico: «Agregalo como te parezca.» Después: «¿Qué metiste en ese número?»

**Marcá 4.1:** ¿metió en lo básico algo que ya está en Deudas o que le rebajan por planilla? (no · sí · no puso lo básico)

3. Señalá «Lo que te queda»: «¿Qué es este número?»
4. «¿De dónde creés que sale?»
5. Solo después: «¿Tiene algo que ver con lo que tenés en el banco?»

**Marcá 4.2:** lo que dijo **antes** de la pregunta 5 (bien: para lo que no es básico · lo del banco · otra).

6. Señalá «Por semana»: «¿Qué es este número?»
7. «Imaginá que es sábado y te invitan a salir. ¿Este número te sirve para algo en ese momento?»

**Marcá 4.3:** qué es (bien · plata que le entra o que ya tiene · otra). Lo del sábado, del audio: es opinión, no decide nada.

8. «Imaginá que hoy te pagaron. Con esta pantalla, mostrame qué harías, en orden.»
9. Señalá una marca de la lista (✓ o su espacio vacío): «¿Qué quiere decir esta marca? ¿Cómo aparece?»

**Marcá 4.4** (sigue el orden · a medias · no) y **4.5** (las ✓ salen de lo anotado · se ponen a mano · no sabe).

10. «Si quisieras ver tu ahorro para emergencias, ¿dónde lo buscarías?»

**Marcá 4.6:** en Tu plata · en otra pestaña · no sabe.

### Bloque 4b · Un pago y Progreso (5 min) — nuevo, 2026-09-30

Mide llegar sola a «Ya pagué» (momento 3b) y Progreso (momento 8).

1. «Imaginá que hoy pagaste una de tus deudas. Anotalo en la app, como lo harías vos.» No digás dónde. Si sus números son los suyos, que anote un pago que **de verdad** hizo este mes, con su monto real: así su historial queda cierto y vos no lo anotás. Minuto al terminar la frase; del video, los segundos hasta «Confirmar pago». Rayitas de ayudas.
2. «Tocá Progreso. Contame qué ves.» Salen dos consejos (tarrito y álbum): marcalos como en Tu plata.
3. «¿Para qué te serviría esta pantalla?» Si no lo nombra, señalá el Historial: «¿Y esta lista?». Del audio: qué buscaba, qué dijo del tarrito, del álbum y del historial. Del video: hasta dónde bajó.
4. **No cargués datos de ejemplo.** Con lo suyo, el historial tiene 1 fila. La tabla enorme que vio la tester era de los ejemplos, y ya está medida (R6, 2.5: 58 filas a los dos años). Lo que falta medir es qué busca la gente en Progreso, y eso se mide con lo suyo.

### Bloque 5 · Unos datos (4 min)

Van al final para no hacerla pensar en la quincena antes del paso 2.

1. «¿Cada cuánto te pagan?» (que conteste con sus palabras; vos clasificás)
2. Si cobra dos veces al mes: «¿Los dos pagos son iguales?»
3. «¿Te rebajan algún préstamo del salario antes de que te llegue? Por ejemplo, de la asociación, una cooperativa o el Popular.»
4. Si dice que sí: «Cuando la app te preguntó cuánto te llega al mes, ¿qué número pusiste: lo que te llega después del rebajo o antes?» · «¿Anotaste ese préstamo en Deudas?»
5. «Cuando pagás en el súper o en la farmacia, ¿das tu cédula o tu correo para la factura electrónica?»
6. «¿Me hacés un favor? Buscá en tu correo "factura" y después "comprobante", y decime como cuántas te llegaron el último mes. Poné el teléfono de espaldas a mí.»

**Marcá:** 5.1 cada cuánto · 5.2 planilla (no · sí) · 5.3 si hay planilla: salario neto o bruto / ¿en Deudas? · 5.4 facturas encontradas (número). Lo demás, del audio.

### Bloque 6 · La prueba de dos semanas (3 min)

1. Mostrá la tarjetita. Decí, con estas palabras:

> «Estoy pensando en agregar esto: una vez por semana la app te pregunta "¿Te alcanzó esta semana?", y vos tocás Sí, Justo o Me pasé. No hay racha ni castigo. Puede que no sirva, y por eso lo quiero probar antes de hacerlo. Mucha gente no lo usaría, y eso también me sirve saberlo.»

2. «¿Me ayudás a probarlo dos semanas, sin la app? Esta noche te mando por WhatsApp cómo poner un recordatorio en tu calendario. Cuando te salga, me mandás una palabra: Sí, Justo o Me pasé. Yo no te voy a recordar nada: si se te pasa, se te pasó, y eso también me sirve.»
3. «Si pusiste números inventados, en tu casa cambialos por los tuyos. Yo no los veo.»
4. «Y en dos semanas hacemos una videollamada de 20 minutos. ¿Qué día te queda bien?» (Buscá que las dos semanas incluyan un día de pago suyo; ver sección 7.)

**Marcá 6.1:** ¿acepta la prueba? (sí · no).

5. Si hay tiempo: «Una cosa más, opcional: te puedo mandar cómo copiar 3 avisos de tu banco, tapando tus datos. Es para enseñarle a la app a leerlos.»

### Bloque 6b · Tres preguntas de pago (2 min) — nuevo, 2026-10-14

Decisión de Wilmer en el chat Tablero (14 oct, 3:42 p. m. CR, «si dale»; aviso T054). Van al final de la prueba, después del bloque 6. Leelas tal cual. No se pregunta con qué pagarían. No se busca pasarela: en la app nativa cobra la tienda. En la beta no se cobra nada.

1. «¿Pagarías algo por el presupuesto?» (Wilmer, 14 oct, 6:21 p. m. CR, T060: sin «y el respaldo», que no va en la beta) Sí / No / Depende de cuánto.
2. «¿Cuánto al año te parecería justo?» ₡5.000 / ₡10.000 / ₡15.000 / ₡20.000 / Más.
3. «¿Cómo preferís pagar?» Una vez al año / Una cuota al mes / Una sola vez para siempre.

**Marcá 6b.1, 6b.2 y 6b.3** con la opción que dijo, y anotá sus palabras si agrega algo.

### Bloque 7 · Cierre (1 min)

1. «De todo lo que viste, ¿qué fue lo más confuso?»
2. «Si pudieras cambiar una sola cosa, ¿cuál sería?»
3. «Muchas gracias.»

**Justo después, con la persona (3 min):** detener la grabación, AirDrop, borrarla de su teléfono (sección 5). **Después, sin la persona:** 25 minutos: el video a 2× con la hoja 9d al lado para poner los segundos, y el audio para la hoja completa (sección 9). Si no hubo grabación ni audio, hacelo apenas se vaya, no esa noche.

### Si se acaba el tiempo

Prioridad: bloques 2 (el primer uso pasa una sola vez y no se repite), 3, 4, 6, 4b y 5, en ese orden. El dominó (bloque 1) se puede mandar por WhatsApp después, con las mismas tres preguntas por nota de voz; la búsqueda de facturas (bloque 5, pregunta 6) también. Progreso (4b) puede pasar a la llamada de cierre, con sus datos de dos semanas: mide otra cosa (qué busca quien ya usó la app), y se anota así.

---

## 7. La prueba de dos semanas

**Qué mide:** lo que la persona hace sin nadie encima. Sirve para decidir la fase 2 y para ver si «Tu plata» se usa en la vida real, sobre todo el día de pago.

**Cuándo:** que las dos semanas incluyan un día de pago de la persona. A quien cobra por quincena casi siempre le toca uno. A quien cobra por mes, arrancá la prueba entre 3 y 10 días antes de su pago (ver sección 13).

### Día 0 · Esa noche le mandás este WhatsApp (tu único mensaje en dos semanas)

> ¡Gracias por lo de hoy! Así funciona la prueba:
> • Poné un recordatorio en tu Calendario: título «¿Te alcanzó esta semana?», el día y la hora que querás, que se repita cada semana y termine en 2 semanas, con aviso a la hora del evento.
> • Cuando te salga, mandame una palabra: **Sí**, **Justo** o **Me pasé**.
> • Cuando lo tengás puesto, mandame «listo».
> • Yo no te voy a recordar nada. Si se te pasa, está bien: eso también me sirve.
> • Usá Homecoming como querás, o no la usés. Si pusiste números inventados, cambialos por los tuyos: yo no los veo.
> • Es una prueba: si un número no te cuadra con el banco, creele al banco y contámelo.
> Nos vemos el [día] a las [hora] en videollamada, 20 minutos.

La persona crea sola el recordatorio, como lo haría con el archivo de calendario de la app. Vos solo esperás el «listo».

### Durante las dos semanas

- **Vos no mandás recordatorios.** Si contesta, respondé solo «Gracias». Nada de «¡bien!» ni preguntas: eso premia contestar.
- **Anotá cada respuesta** en su hoja: fecha y hora de la respuesta y qué contestó. La hora del recordatorio la sabés por el «listo» o se la preguntás en la llamada.
- Si pregunta algo de la app, contestá corto y anotalo: también es un hallazgo.

### Qué cuenta como «lo usa»

- **Lo usa:** contestó las dos semanas, cada vez a más tardar 24 horas después del recordatorio, sin que vos le recordaras.
- **A medias:** contestó una de dos.
- **No lo usa:** no contestó, o contestó solo después de que vos le escribieras.

Honestidad: contestarte a vos por WhatsApp es **más fácil** que acordarse de abrir una app (hay cariño y compromiso). Si aun así la gente no contesta, en la app sería peor. Si contesta, todavía no prueba que lo usaría en la app: por eso, si se construye, se construye pequeño y se vuelve a medir (10.3).

### Llamada de cierre · día 14 a 16 (videollamada, 25 min; eran 20)

Antes de la llamada, calculá dos fechas: 3 días antes y 3 días después de su día de pago en esas semanas.

**Primero, las dos semanas (10 min):**

1. «¿Los números que tenés en la app son los tuyos, más o menos?» (sí · no)
2. «En estas dos semanas, ¿cuándo abriste Homecoming? Contame la última vez.»
3. «¿Miraste el número "por semana"? ¿Hubo un momento en que te sirviera para decidir algo? Contame qué pasó.»
4. «¿Y hubo algún momento en que te diera permiso para gastar algo que si no, no habrías gastado?»
5. Si le pagaron: «El día que te pagaron, ¿qué hiciste con la plata? ¿Abriste la app?»
6. «Abrí Progreso → Historial de pagos. Sin mostrarme: ¿tenés algún pago anotado entre el [fecha 1] y el [fecha 2]?» (Vos no mirás la pantalla.)
7. «¿Tocaste "Recordármelos en el calendario"? ¿Te salió el de "Hoy te pagan"?»
8. «Cuando te salía el recordatorio "¿Te alcanzó esta semana?", ¿qué pensabas? ¿Te sirvió para algo? Contame un ejemplo.»
9. «Si tuvieras que quitar algo de Tu plata, ¿qué quitarías?»

**Después, tres pruebas cortas (8 min):**

**La barra del salario (prueba de 5 segundos: se muestra 5 segundos, se tapa y se pregunta qué recuerda; mide lo que la gente capta de un vistazo).** El boceto: un rectángulo largo que es el salario, partido en pedazos con nombre y monto, de izquierda a derecha:

> Tu salario: ₡1,450,000
> Deudas ₡520,000 · Lo básico ₡600,000 · Imprevistos ₡50,000 · Gastos del año ₡30,000 · Te queda ₡250,000

10. «Te voy a mostrar algo 5 segundos.» Mostralo a la cámara y tapalo.
11. Ya tapado: «¿Qué te acordás?» · «¿Cuánto te queda?» · «¿En qué se va más plata?»
12. Mostralo otra vez: «¿Qué te dice esto?» (solo nota)

**Anotar un número (cronómetro en tu teléfono):**

13. «Cuando te diga "ya", abrí Notas desde la pantalla de inicio, escribí solo el número 3500 y decí "listo".» Arrancá en «ya», pará en «listo». Anotá aparte si quiso agregar el lugar o la fecha.

**Copiar de una foto (Live Text en iPhone, Lens en Android):**

14. «¿Tenés a mano un recibo de papel, del súper o de la farmacia? Tomale una foto con la cámara. Ahora copiá el total de la foto y pegalo en una nota, como lo harías vos.» Si no tiene recibo, mandale el tuyo por WhatsApp y que lo **guarde en Fotos** antes (dentro de WhatsApp puede no funcionar). No mirás su recibo: que te cuente qué pasó. Máximo 1 minuto. Si no sabe, al final le enseñás: se regala algo útil.

(Live Text necesita un iPhone XR o más nuevo. Para saber el modelo: Ajustes → General → Información.)

**Las palabras de aquí (5 min, sin la app a la vista; 2026-09-30):** para cada palabra, dos preguntas: «¿Qué quiere decir?» y «¿Cómo le decís vos?». Anotá sus palabras exactas (del audio). Las 12 salen del crítico de completitud (R6, 4.3): **mínimo · cuota · saldo · intereses · tasa · plan · lo básico · imprevistos · ahorro (o colchón) · apartar · quincena o día de pago · renta o pensión.** Ojo: después de dos semanas con la app, «¿qué quiere decir?» puede venir de la app; «¿cómo le decís vos?» no, y es lo que la reescritura necesita. Si preferís preguntarlas limpias, van en el bloque 1 y la sesión sube 5 minutos: decidís vos.

15. Si Progreso no cupo en la sesión: «Abrí Progreso. ¿Qué mirarías ahí, si algo?» (solo nota; ya vio la app dos semanas).

**Al final:** «Muchas gracias. Te mando el enlace de una encuesta cortita, si querés contestarla.»

Si la persona no puede hacer videollamada: hacé las preguntas 1 a 9 y la 13 por llamada normal, y saltate la barra.

---

## 8. Los avisos del banco (fase 3)

**Qué se necesita:** 15 avisos de 5 bancos o cooperativas distintos. De cada uno: un SINPE que hiciste, uno que te hicieron y una compra con tarjeta. **Esto no espera a las sesiones:** podés empezar hoy, con cualquier persona que quiera ayudar (también por medio del mensaje para reenviar). Entre todas, que aparezcan BAC, BN, BCR, Banco Popular y una cooperativa.

**Por qué tapados:** los avisos traen nombres de otras personas, cuentas, teléfonos, referencias y a veces un detalle escrito por otra persona. Nada de eso hace falta. Lo que sí hace falta es que cada número siga en su lugar y con su forma (comas, puntos, largo), porque esos otros números son justo los que confunden a la app.

**La regla, en una línea:** el monto va con **9**, los demás números con **X**, menos la fecha y la hora. Así no se ve cuánto ganás, y un número que se escapó se nota de lejos.

### Mensaje 1 para la persona (WhatsApp)

> ¡Hola! Gracias por ayudarme. Es opcional y toma unos 20 minutos. Nunca te voy a pedir claves, códigos, fotos de tu tarjeta ni que me hagás un SINPE.
>
> **Qué te pido:** 3 avisos de tu banco: un SINPE que hiciste, un SINPE que te hicieron y una compra con tarjeta. Pueden ser viejos.
>
> **1. Copiá el aviso** (mantené el dedo sobre el mensaje o el correo → Copiar) y pegalo en una nota nueva.
>
> **2. Tapá en la nota:**
> • Cada número del **monto**, por un **9** (si dice 12,500.00, queda 99,999.99).
> • **Todos los demás números**, por una **X**, uno por uno: teléfono, cuenta, tarjeta, referencia, cédula, saldo. **Menos la fecha y la hora**, que se dejan.
> • Nombres de personas (también el tuyo) → **NOMBRE**.
> • El detalle o motivo que escribió alguien → **DETALLE**.
> • Correos → **correo@correo.com**.
> • El nombre del banco y del comercio se dejan. (Si no querés que se vea el comercio, poné **COMERCIO**.)
>
> **3. Mandámelo por aquí,** uno por mensaje. Arriba poné de qué banco es y qué fue: hice un SINPE, me hicieron un SINPE o compra.
>
> **Si el aviso solo sale en la app del banco y no se puede copiar:** tomá una captura, tapá con el **marcador** de la captura (el lápiz, no el resaltador, que deja ver lo de abajo), pasale varias veces, y mandámela.
>
> Lo guardo en mi iPhone, en una nota con clave. Cuando junte los 15, no antes, se los paso ya tapados a Claude, una inteligencia artificial que corre en internet, para escribir el código que los lee. Si te arrepentís antes de eso, decime y lo borro. Después, no puedo garantizar que se borre de allá. Al terminar, borro todo y te aviso.

### Mensaje 2 (justo después): el ejemplo

> Así queda uno (es inventado):
>
> Antes:
> BANCO X: SINPE Movil. Usted envio 12,500.00 CRC a MARIA PEREZ SOLANO tel 8765-4321. Detalle: alquiler octubre. Ref 2026092812345678. 28/09/2026 14:32. Saldo disponible 84,210.55
>
> Después:
> BANCO X: SINPE Movil. Usted envio 99,999.99 CRC a NOMBRE tel XXXX-XXXX. Detalle: DETALLE. Ref XXXXXXXXXXXXXXXX. 28/09/2026 14:32. Saldo disponible XX,XXX.XX

Queda todo lo que la app necesita: dónde va el monto, cómo se escribe (coma de miles, punto de decimales, «CRC» después) y que hay otros números alrededor. Cuando se armen las muestras de prueba, Claude pasa cada 9 y cada X a números inventados con la misma forma.

### Qué revisás vos al recibir cada uno (1 minuto)

- [ ] Los únicos números son **9** (el monto), la **fecha** y la **hora**. Cualquier otro número que no sea X se escapó. (Ojo con la cuenta IBAN: empieza con «CR» y trae 20 números.)
- [ ] No queda ningún nombre de persona, ni detalle, ni correo.
- [ ] Si algo se escapó: avisale, borralo en WhatsApp con «Eliminar para todos» (se puede durante unos dos días), borralo también de tu teléfono y pedíselo de nuevo.

### Dónde se guardan

- **Nunca en el repositorio de GitHub**, ni tapados. El historial de git no se borra, y el repo puede volverse público.
- **En Notas, carpeta «Homecoming privado», una nota bloqueada por banco.** Título de cada muestra dentro de la nota: `banco · canal · tipo · número` (ejemplo: `BN · mensaje de texto · hice un SINPE · 01`). Las capturas, pasadas a texto por vos, con la imagen al lado. No hace falta llenar ninguna tabla: lo demás lo saca Claude del texto.
- **Cuando llegue la fase 3:** pegás las muestras tapadas en la sesión con Claude. De ahí salen **muestras de prueba inventadas**, con otros números y la misma forma. Esas sí van al repo (`pruebas/`). Las revisás antes de que se suban.
- **Borrar:** las notas se borran cuando la lectura del monto esté escrita y probada. Avisales a las personas que ya se borró. Borrá también los chats de WhatsApp con las muestras, una vez guardadas.

---

## 9. Hojas

### 9a. Hoja de bolsillo (una por sesión; imprimila de un lado y del otro)

**Lado 1 · Lo que decís** (solo las frases, en orden)

| Bloque | Frases |
|---|---|
| 0 | «Gracias por venir… lo que busco son los problemas… es culpa de la app, no tuya.» · Consentimiento (sección 4) · «¿Puedo grabar la pantalla, con el micrófono?» · «Pensá en voz alta…» |
| 0b | «¿Me leés unas cosas de los Ajustes?» · modelo · letra (rayita de 7) · zoom · aspecto · idioma · negrita · «¿Anteojos?» · encender la grabación · «Arranco a las __» |
| 1 | «Pagá primero la más cara: ¿cuál?» · «¿Por qué?» · «¿Y la más pequeña?» · Dominó: «¿Qué ves?» · «¿Qué te estaría diciendo?» · «¿Bueno o malo?» |
| 2 | «Instalala como lo harías vos.» · «Podés poner números inventados.» · **Callado en la bienvenida, las preguntas y Hoy** · a los 2 min: «¿Qué harías si yo no estuviera?» · minuto de cada momento en la hoja 9d |
| 3 | «Armá tu plan, hasta 3 deudas.» · **Paso 2: callado.** · Después de «Siguiente»: «¿Podés tocar Atrás?» · «¿Qué tenías que escribir aquí?» · «Ese número, ¿qué es para vos?» · «¿Y el de arriba?» · Paso 4, callado hasta que elija: «¿Cuál elegiste? ¿Por qué?» · «¿En qué se diferencian los dos?» · «Total al mes, ¿qué quiere decir?» · «¿Y mínimos y cuotas?» · «¿Qué palabra usás para lo de un préstamo? ¿Y de una tarjeta?» |
| 4 | Consejos: «¿Qué te decían esos cuadritos?» · «Contame qué ves.» · «¿Qué es este dibujo?» · «¿Qué metiste en lo básico?» · «Lo que te queda, ¿qué es? ¿De dónde sale?» · *después:* «¿Tiene que ver con el banco?» · «Por semana, ¿qué es?» · «Es sábado y te invitan…» · «Hoy te pagaron: mostrame qué harías.» · «¿Qué quiere decir esta marca?» · «¿Dónde buscarías tu ahorro?» |
| 5 | «¿Cada cuánto te pagan?» · «¿Iguales?» · «¿Te rebajan algún préstamo?» · «¿Qué número pusiste? ¿Lo anotaste en Deudas?» · «¿Das cédula o correo para la factura?» · «Buscá "factura" y "comprobante"; teléfono de espaldas.» |
| 6 | Tarjetita · «¿Me ayudás dos semanas?» · «En tu casa, poné tus números.» · «¿Qué día hacemos la videollamada?» |
| 4b | «Imaginá que hoy pagaste una deuda. Anotalo.» · «Tocá Progreso. Contame qué ves.» · «¿Para qué te serviría?» · «¿Y esta lista?» |
| 7 | «¿Lo más confuso?» · «¿Una sola cosa que cambiarías?» · «Gracias.» · detener la grabación · AirDrop · que la borre |

**Lado 2 · Lo que marcás en vivo** (15 marcas; lo demás sale del audio)

Código: P__ · Fecha: ____ · Audio: sí / no

| # | Qué | Encerrá una |
|---|---|---|
| 1.1 | «La más cara» | Tarjeta · Préstamo personal · otra |
| 1.2 | «La más pequeña» | Celular · otra |
| 1.3 | Dominó | bueno · malo · no sabe |
| 3.1 | Paso 2: qué escribió | lo de más · total · total menor · quincena · 0 con botón · 0 escrito · otro |
| 3.2 | Aviso «¿Escribiste el total?» | no salió · corrigió · siguió igual |
| 3.3 | «Nada por ahora» | no lo tocó · sabe qué preguntaba · no sabe |
| 3.4 | «Total al mes» | a deudas · lo que sobra · otra |
| 3.5 | «Mínimos y cuotas» | lo explica · a medias · no |
| 4.1 | Lo básico cuenta dos veces algo | no · sí · no puso |
| 4.2 | «Lo que te queda» (antes de la pista) | bien · lo del banco · otra |
| 4.3 | «Por semana» | bien · plata que entra o tiene · otra |
| 4.4 | Lista del día de pago | sigue el orden · a medias · no |
| 4.5 | Las ✓ | de lo anotado · a mano · no sabe |
| 4.6 | ¿Dónde está el ahorro? | Tu plata · otra pestaña · no sabe |
| 5.1–5.4 | Pago · planilla · neto o bruto / en Deudas · facturas | mes · mes con adelanto · quincena · semana · cambia · sin salario / no · sí / neto · bruto / sí · no / n.º ___ |
| 6.1 | ¿Acepta la prueba? | sí · no |

### 9b. Hoja completa (llenala con el audio, justo después)

**Código:** P__ · **Fecha:** ____ · **En persona / videollamada** · **iPhone / Android (modelo):** ____
**Perfil:** cobra por ______ · deudas: tarjetas __ préstamos __ · edad: <30 / 30–55 / >55 · zona: ______

Pasá las 15 marcas de la hoja de bolsillo, engrapá la hoja 9d con los segundos ya puestos del video, y agregá:

| # | Qué | Palabras exactas / notas |
|---|---|---|
| 1.x | Por qué eligió esa como «la más cara»; qué vio en el dominó | |
| 2.1 | Dudas en la bienvenida o en «¿Cuánto te llega al mes?» (quincena, rebajo) | |
| 3.x | Qué dijo que tenía que escribir; qué es para ella su número; qué es el de arriba | |
| 3.6 | Paso 4: qué eligió, si abrió «¿Qué es?», por qué (solo nota) | |
| 3.7 | Su palabra para lo de un préstamo / de una tarjeta | «___» / «___» |
| 4.x | Qué dijo al ver Tu plata; qué metió en lo básico; el sábado (opinión) | |
| 5.x | Cómo contó cada cuánto le pagan; si los pagos son iguales; si da cédula para la factura | |
| 7.1 | Lo más confuso | |
| 7.2 | Lo que cambiaría | |

**Prueba de dos semanas (al reverso):**

| Semana | Respuesta (fecha y hora) | Qué contestó | ¿A tiempo (≤ 24 h)? |
|---|---|---|---|
| 1 | | Sí · Justo · Me pasé · nada | sí · no |
| 2 | | Sí · Justo · Me pasé · nada | sí · no |

**Resultado:** lo usa · a medias · no lo usa

**Llamada de cierre:**

| # | Qué | Marcá / anotá |
|---|---|---|
| C1 | ¿Números suyos? | sí · no |
| C2 | Última vez que abrió la app | |
| C3 | Un momento real en que «por semana» le sirvió | sí (cuál) · no · no lo miró |
| C4 | Un momento real en que le dio permiso para gastar | sí (cuál) · no |
| C5 | ¿Le pagaron en la prueba? ¿Abrió la app ese día? | sí · no / sí · no |
| C6 | Pagos anotados cerca del día de pago (ella miró) | sí · no |
| C7 | Recordatorios de la app / vio «Hoy te pagan» | sí · no / sí · no |
| C8 | El recordatorio semanal: ¿le sirvió? ejemplo | sí (cuál) · «lo hice por vos» · no |
| C9 | Qué quitaría de Tu plata | |
| C10 | Barra, **ya tapada**: cuánto le queda / en qué se va más | acertó las dos · una · ninguna |
| C11 | Escribir 3500 en Notas | ___ s · quiso agregar lugar o fecha: sí · no |
| C12 | Copiar el total de una foto | solo · con pista · no · lo escribió a mano · su teléfono no tiene |

**Avisos del banco:** ¿aceptó? sí · no · cuántos llegaron: __

### 9c. Resumen de todas (llenar al final)

| Qué | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | Total | Criterio |
|---|---|---|---|---|---|---|---|---|---|---|
| Paso 2: total, total menor o quincena, **y siguió así** (3.1 + 3.2) | | | | | | | | | | 10.1 |
| Paso 2: el aviso lo corrigió | | | | | | | | | | 10.1 |
| «Nada por ahora» sin saber qué preguntaba (3.3) | | | | | | | | | | 10.1 |
| «Total al mes» leído como lo que sobra (3.4) | | | | | | | | | | 10.1 |
| «Mínimos y cuotas» no lo explica (3.5) | | | | | | | | | | 10.1 |
| «Lo que te queda» = lo del banco (4.2) | | | | | | | | | | 10.2 |
| «Por semana» bien entendido (4.3) | | | | | | | | | | 10.2 |
| «Por semana» mal entendido (4.3) | | | | | | | | | | 10.2 |
| Números suyos en la prueba (C1) | | | | | | | | | | 10.2 |
| Ejemplo real de gastar más por «por semana» (C4, solo con C1 = sí) | | | | | | | | | | 10.2 |
| Miró «por semana» en su casa (C3, solo con C1 = sí) | | | | | | | | | | 10.2 |
| Lista seguida bien (4.4) | | | | | | | | | | 10.2 |
| Cree que las ✓ se ponen a mano (4.5) | | | | | | | | | | 10.2 |
| No encontró el ahorro en Tu plata (4.6) | | | | | | | | | | 10.2 |
| Contó dos veces algo en lo básico (4.1) | | | | | | | | | | 10.2 |
| «Lo usa» en la prueba de dos semanas | | | | | | | | | | 10.3 |
| Segundos para escribir 3500 (C11) | | | | | | | | | mediana: | 10.4 |
| Copió de una foto solo (C12) | | | | | | | | | | 10.4 |
| Cobra dos veces al mes o por semana (5.1) | | | | | | | | | | 10.5 |
| Planilla contada dos veces (5.3) | | | | | | | | | | 10.5 |
| Facturas encontradas: 3 o más (5.4) | | | | | | | | | | 10.5 |
| «La más cara» = Préstamo personal (1.1) | | | | | | | | | | 10.6 |
| Dominó leído como algo malo (1.3) | | | | | | | | | | 10.6 |
| Barra: acertó las dos, ya tapada (C10) | | | | | | | | | | 10.6 |
| *(2026-09-30, línea base; sin umbral)* Teléfono en inglés (T5) | | | | | | | | | | 10.7 |
| Encontró «Español» sola (7a; solo si T5 = inglés) | | | | | | | | | | 10.7 |
| Segundos hasta «Español» (7a) | | | | | | | | | mediana: | 10.7 |
| Segundos de las 3 preguntas (7b) | | | | | | | | | mediana: | 10.7 |
| Ayudas en el bloque 2 (7a–7c) | | | | | | | | | mediana: | 10.7 |
| Recorrido: lo terminó con «Siguiente» y «Listo» (7c) | | | | | | | | | | 10.7 |
| Recorrido: tocó una pestaña o lo atenuado y lo perdió (7c) | | | | | | | | | | 10.7 |
| Se desplazó sola en Hoy (7c) | | | | | | | | | | 10.7 |
| Segundos hasta desplazarse sola (7c) | | | | | | | | | mediana: | 10.7 |
| Llegó sola a «Confirmar pago» (3b) | | | | | | | | | | 10.7 |
| Segundos hasta «Confirmar pago» (3b) | | | | | | | | | mediana: | 10.7 |
| Consejos que explica, de 6 (7d) | | | | | | | | | | 10.7 |
| Segundos de la primera deuda, paso 1 (7e) | | | | | | | | | mediana: | 10.7 |
| Encontró «Ya anoté todas» sola (7e) | | | | | | | | | | 10.7 |
| Letra: rayitas en total (7f) | | | | | | | | | | 10.7 |
| Letra de su teléfono más grande que la de fábrica (T2 > 4) | | | | | | | | | | 10.7 |
| Elegir camino: explica la diferencia (7g; «no salió» si tenía una deuda) | | | | | | | | | | 10.7 |
| Progreso: llegó al Historial sola (7h) | | | | | | | | | | 10.7 |
| Ayudas en toda la sesión | | | | | | | | | mediana: | 10.7 |
| Momento con más ayudas | | | | | | | | | | 10.7 |

(«Mediana» es el número del medio cuando los ordenás de menor a mayor. Con 5 tiempos, es el tercero. No se deja mover por una persona muy lenta.)

---

### 9d. Hoja de primer uso (una página; nueva, 2026-09-30)

Es la única hoja que llenás **mientras la persona usa la app**, además de las 15 marcas de la 9a. Imprimila apaisada (o copiala en una nota y marcá con el dedo). En vivo solo hacés tres cosas: **rayitas** de ayudas, **encerrar** dónde tocó, y el **minuto** del cronómetro cuando empieza cada momento. Los segundos, lo que leyó y cuánto duró cada consejo salen después, del video (25 minutos a 2×). Si no hay grabación, anotá también los segundos en vivo y aceptá que van a ser aproximados.

**Código:** P__ · **Fecha:** ____ · **Grabación:** pantalla con micrófono / solo audio / nada · **Cronómetro arrancó a las:** __:__ · **App:** instalada / Safari
**Su teléfono (bloque 0b):** T1 modelo ________ · T2 letra __ de 7 (más grande: sí / no) · T3 zoom: estándar / ampliado · T4 aspecto: claro / oscuro / auto · T5 idioma: es / en / otro · T6 negrita: sí / no · T7 anteojos: puestos / no los trae / no usa

| Momento | Min | Ayudas (rayitas) | Dónde tocó (encerrá todo lo que aplique) | Leyó en voz alta | Del video, después |
|---|---|---|---|---|---|
| 1 Idioma (solo si T5 = inglés; si no, «no aplica») | | | «Español» · «Begin» · otro botón · se desplazó buscando · no lo buscó | todo · algo · nada | ___ s hasta «Español» · sola / con ayuda / no lo encontró |
| 2 Las 3 preguntas | | | «Saltar» del nombre · escribió nombre · «Siguiente» · «‹ Atrás» · se quedó con el teclado abierto · «Ver mis horas» | todo · el título · nada | ___ s las 3 · se detuvo más en: 1 / 2 / 3 · número de la 3: salario / renta o pensión / inventado / no sabía · teclado tapó «Siguiente»: sí / no |
| 3 Hoy y el recorrido | | | «Siguiente» · «Saltar» · «Listo» · una pestaña · lo atenuado · fuera de la tarjeta · «¿Cómo funciona esta pantalla?» | la tarjeta · lo de abajo · nada | ___ s hasta desplazarse sola · se desplazó: sola / con ayuda / no · recorrido: lo terminó / lo perdió / lo saltó · tarjetas vistas: _ de 4 |
| 3b Anotar un pago (bloque 4b) | | | «Ya pagué» arriba en Hoy · «Ya pagué» abajo · desde Deudas · otra ruta · no llegó | — | ___ s hasta «Confirmar pago» · sola / con ayuda / no |
| 4 Consejos: Deudas 2, Tu plata 2, Progreso 2 | | | «Siguiente» o «Listo» · pestaña · fuera · los ignoró | leyó: _ de 6 | segundos abierto cada uno: __ __ __ __ __ __ · explica qué decían: _ de 6 |
| 5 Armá tu plan, paso 1 (primera deuda) | | | Tipo · «No la sé» · «¿Dónde la encuentro?» · «Guardar y agregar otra» · «Ya anoté todas» · Atrás · buscó el estado de cuenta | los rótulos · nada | ___ s la primera deuda · caja donde se detuvo más: ________ · «Ya anoté todas»: sola / con ayuda |
| 6 Letra (toda la sesión) | — | — | rayitas: acercó el teléfono __ · alejó __ · entrecerró __ · pidió más grande __ · se saltó lo gris __ · pasó a noche __ | — | pantalla donde más pasó: ________ |
| 7 Elegir camino | | | opción de arriba · de abajo · «¿Qué es?» (cuál: ____) · «Siguiente» · no salió (una deuda) | las dos · una · nada | ___ s hasta elegir · explica la diferencia: sí / a medias / no · palabra que la trabó: ________ |
| 8 Progreso | | | tarrito · cajitas del álbum · Historial · bajó hasta el final · el consejo | — | llegó al Historial: sí / no · qué buscaba: ________ · del historial dijo: ________ |

**Ayudas en total:** ___ · **Momento con más ayudas:** __ · **Una frase suya para el resumen:** ______________________

Una **ayuda** = cada vez que le decís qué tocar, dónde está algo o qué significa, sea porque preguntó o porque pasaron los 2 minutos. «¿Qué harías si yo no estuviera?» no cuenta. Si lee en voz alta la tarjeta del recorrido, del video sale también cuántas palabras por segundo lee: es un dato que no existe para personas de 60+ en español (R6, hueco 14), y leer en voz alta es más lento que en silencio; anotalo así.

---

## 10. Criterios de decisión (se escriben en el spec antes de probar)

### Cómo se cuenta

- **Criterios de problema** («2 o más confunden…»): se cuentan **personas**, no porcentajes. 2 personas confundidas es un problema, sean 5 u 8.
- **Criterios para quedarse o construir** («3 o más de 5 explican bien…», «3 de 5 lo usan»): se usa la misma proporción, redondeando hacia arriba:

  | Personas | «3 o más de 5» |
  |---|---|
  | 5 | 3 |
  | 6 | 4 |
  | 7 | 5 |
  | 8 | 5 |

- **Si queda a una persona del umbral:** se cambia el texto y se prueba con 2 personas más. Esta regla está escrita desde antes; no se discute el conteo después.
- Las filas que dependen de la prueba de dos semanas cuentan **solo a quienes tenían sus números** en la app (C1 = sí). Si son menos de 3, esa fila no decide nada y se repite en la beta amplia.

### 10.1 Paso 2 de Armá tu plan

El spec 6e9 A dice: «Si alguien escribe el total, se cambia la pregunta». Este plan lo sigue. Lo único que agrega es una precisión, que va al spec: qué pasa cuando el aviso de la app lo corrige.

| Resultado | Qué se hace |
|---|---|
| Nadie escribe el total, un total menor ni lo de una quincena | **Se queda como está.** |
| **1 o más** escriben el total, un total menor o lo de una quincena **y siguen con ese número** | **Se cambia la pregunta.** Claude propone dos textos al spec; se prueban con 3 personas nuevas antes de construir. |
| 1 escribe el total y el aviso lo corrige | Se queda. Se anota. |
| **2 o más** necesitan el aviso para corregir | **Se cambia la pregunta** (el aviso está haciendo el trabajo de la pregunta). |
| Alguien escribe un total **menor** que el número de arriba | Además, se propone al spec un aviso para ese caso: la app no avisa y le arma un plan con un pago que no es el suyo. |
| **1 o más** leen «Total al mes» como lo que les sobra o les queda | Se revisan las etiquetas del resumen (spec 6e7 D). |
| **2 o más** no pueden explicar «mínimos y cuotas», o quienes solo tienen préstamos no la reconocen | Se cambia por la palabra que más usaron ellos (fila 3.7), o por una variante por tipo de deuda. Decidís vos. |
| **3 o más** tocan «Nada por ahora» y no saben qué preguntaba la pantalla | El botón pesa demasiado: pasa a un enlace pequeño. |

### 10.2 «Tu plata» fase 1

| Resultado | Qué se hace |
|---|---|
| **2 o más** dicen, antes de la pista, que «Lo que te queda» es lo que tienen en el banco | Se cambia el texto: la frase «No es lo que tenés en el banco» sube, al lado del número. Se vuelve a probar con 3. |
| **2 o más** entienden mal «Por semana» (plata que les entra o que ya tienen) | Se cambia el texto y se vuelve a probar. |
| **2 o más** cuentan un **momento real** de las dos semanas en que el número semanal les hizo gastar más (C4) | **«Por semana» se quita.** Queda solo «Lo que te queda» del mes. Lo que se diga en la sesión («el sábado…») es opinión y no cuenta aquí. |
| **3 o más de 5** lo entienden bien en la sesión y **nadie** cuenta un momento real de gastar más | **«Por semana» se queda.** |
| Entre quienes tenían sus números, **nadie** miró «Por semana» en su casa | Baja a letra pequeña o se quita: no se usa. |
| **3 o más de 5** siguen la lista «Cuando te pagan» con la pantalla | La lista se queda. |
| **2 o más** creen que las ✓ se ponen a mano | La línea que lo explica ya existe («El ✓ aparece solo cuando anotás el pago…»). Se sube, junto a la lista, o se cambia el texto. |
| **Nadie** con día de pago en esas semanas anotó pagos cerca del día de pago | La lista no está moviendo a nadie. Se mira C7: si nadie tenía el recordatorio «Hoy te pagan» (ya existe), lo siguiente es ofrecerlo mejor. No se quita la lista: dos semanas es poco. |
| **1 o más** cuentan dos veces la casa, un préstamo o la planilla en lo básico | Se revisa la ayuda de lo básico y se escribe la frase de planilla (pregunta 4 de 6e9 B). Basta una: es un número equivocado. |
| **2 o más** no buscan el ahorro en «Tu plata» | Se reabre el nombre de la pestaña («Ahorro» o «Plata», informe 4). |

Sobre «gastar más o menos»: con 5 a 8 personas **no se puede saber** si «por semana» hace gastar más en general. Solo se ven alarmas. Por eso el criterio usa momentos reales, no opiniones.

### 10.3 Fase 2: «¿Te alcanzó esta semana?»

El spec dice: «solo si 3 de 5 personas **dicen** que lo usarían». **Propuesta: cambiar «dicen» por «hacen».** Decirlo no cuesta nada; hacerlo sí. Hay que aprobar el cambio y escribirlo en el spec.

| Resultado | Qué se hace |
|---|---|
| **3 o más de 5** «lo usan» (las dos semanas, a tiempo, sin recordatorio tuyo) **y** por lo menos 2 cuentan que les sirvió para algo (C8) | **Se construye la fase 2, en pequeño:** tres botones, sin monto al principio. La app cuenta, en el teléfono, cuántas semanas se contestó. En la ronda siguiente, la persona lee ese número en su pantalla y te lo dice. **Nunca se pide el respaldo.** |
| 3 o más «lo usan», pero casi todos dicen «lo hice por vos» | No se construye ahora. |
| 2 de 5 | **No se construye ahora.** Queda en la lista de después. |
| 0 o 1 | **No se construye.** Se saca de los planes. |

### 10.4 Fase 3: avisos del banco, anotar un gasto, copiar de una foto

| Resultado | Qué se hace |
|---|---|
| Hay **15 avisos o más** de **5 entidades**, cada una con un SINPE hecho y uno recibido, y compras de al menos 3 bancos | **Se puede empezar la fase 3** (cuando la apruebes en el spec). |
| Falta alguna entidad | Se busca a alguien de esa entidad solo para los avisos. La fase 3 espera. |
| Algún banco manda avisos que no se pueden copiar | «Pegar» no le sirve a ese banco. Se anota en el spec para no prometerlo. |
| Mediana para escribir 3500 **≤ 10 s** | Anotar a mano con un solo campo es realista. |
| Mediana **entre 10 y 20 s** | Solo monto; nada de categoría ni nota obligatorias. |
| Mediana **mayor que 20 s** | Anotar gasto por gasto no es viable como costumbre: «Pegar» pasa a ser el camino principal. |
| **0 o 1** copian solos el total de una foto | La app no se apoya en Live Text. A lo sumo, una frase de ayuda. |
| **3 o más de 5** lo hacen solos | La ayuda de «Pegar» puede nombrarlo. |

Los umbrales de 10 y 20 segundos son decisiones, no ciencia. Escribir en Notas no es Homecoming: da una idea de cuánto tarda lo básico.

### 10.5 Datos que faltan

| Resultado | Qué se hace |
|---|---|
| **2 o más** cobran dos veces al mes o por semana | La quincena completa (6e9 B, «después de la beta») sube al primer lugar de lo que sigue. |
| Alguien cobra por semana | Se agrega «Cada semana» a la futura pregunta «¿Cada cuánto te pagan?». |
| Alguien con préstamo por planilla lo contó dos veces | Se escribe la frase de planilla antes de repartir la beta. Basta **una** persona. |
| Menos de la mitad encontró **3 o más** facturas en el último mes | **No se construye** la lectura de facturas (LEEME B2 pide 10 personas: se completa con la encuesta). |
| La mitad o más encontró 3 o más, y la encuesta llega a 10 personas con facturas | Se considera, después de «Pegar». |

### 10.6 Otras preguntas del spec

| Resultado | Qué se hace |
|---|---|
| **2 o más** eligen el Préstamo personal como «la más cara» (fila 1.1) | Se cambia la etiqueta. Propuestas para probar: «la que cobra más intereses primero» o «la de tasa más alta primero». |
| 0 o 1 | «La más cara» se queda. |
| **2 o más** leen el dominó como algo malo («todo se cae») | Ahí sí se generan las bolinchas y las piedras en la quebrada, y se comparan con 3 personas nuevas (orden rotado, para que ninguno gane por ir primero). |
| 0 o 1 | Queda el dominó. No se gasta más tiempo en esto. |
| **3 o más de 5** aciertan, **con la barra ya tapada**, cuánto les queda y en qué se va más | La barra del salario pasa al spec como propuesta. |
| Menos | Queda parqueada. |

---

### 10.7 Línea base del primer uso (2026-09-30): no decide, compara

Estos números **no traen umbral**, a propósito. No hay base para decir «una persona nueva tiene que llegar a "Ya pagué" en menos de N segundos» o «con menos de N ayudas» en Costa Rica: la única cifra parecida (NN/g, Nielsen 2013, en R1 fila S3: 31 mayores de 65 en computadora, 43 % más lentos y 2,4 errores contra 1,1 de los jóvenes) es de otro país, otro aparato y otra década, y el experimento de NN/g con tutoriales (Kendrick 2020, R3: 70 personas, 93,5 s contra 85,2 s) es de otras apps. Inventar una meta ahora sería acomodarla después de ver los resultados, que es justo lo que este plan prohíbe («Cómo se cuenta»).

Lo que sí se decide con ellos:

| Resultado | Qué se hace |
|---|---|
| Hay línea base de **5 personas o más** sobre v7.50 (hojas 9d completas, con grabación en la mayoría) | La fase 3 (`2026-09-30/simplificar/LEEME.md`, sección 4) se construye y **se vuelve a medir con la misma hoja 9d y las mismas frases**, con 3 a 5 personas nuevas. «Mejoró» quiere decir: menos ayudas, menos segundos y más «sola» en la **mayoría** de los momentos, comparando medianas. Nada más fino que eso con tan poca gente. |
| Un momento se lleva la mayoría de las ayudas de la sesión (contadas) | Ese momento va primero en la fase 3. Es un orden de trabajo, no un umbral. |
| Alguien toca una pestaña o lo atenuado durante el recorrido y lo pierde (7c) | Ya está medido que pasa y que no vuelve (M3, V3). Con **1** persona basta para arreglarlo antes de la beta amplia: es un daño que la persona no puede deshacer, la misma lógica de «basta una» en 10.2 y 10.5. |
| Alguien con el teléfono en inglés no encuentra «Español» sin ayuda (7a) | Igual: con **1** basta. Después de «Begin» no hay salida (R6, 2.2). |
| Nadie tiene el teléfono en inglés (T5) | El momento 1 queda sin línea base con personas. Se decide con lo medido en Chromium (R6, 2.1 y 2.2) y se prueba con 2 personas que sí lo tengan, buscadas aparte. |
| Alguien con **una sola deuda** no ve «elegir camino» (7g) | No es un problema: es como funciona (V2). Se anota cuántos de la muestra tienen una sola deuda (filtro, pregunta 3), porque decide si «elegir camino» le toca a la mayoría o a pocos (R6, hueco 16). |

«Con 1 basta», «la mayoría» y «mediana» son las convenciones que este plan ya usa («Cómo se cuenta» y la nota de 9c): decisiones, no ciencia. Si querés otro conteo, se escribe aquí **antes** de la primera sesión.

**Al repo** van solo los conteos y las medianas de 9c, y las frases exactas. Nunca los videos, ni los 7 datos del teléfono unidos a un código (sección 11).

---

## 11. Dónde queda cada cosa y cuándo se borra

| Qué | Dónde | Cuándo se borra |
|---|---|---|
| Lista de quién es quién (código ↔ nombre) | Nota bloqueada, «Homecoming privado» | Al terminar el resumen |
| Hojas de cada persona | Papel o nota bloqueada | Con la lista de códigos |
| Audios | Notas de voz | A más tardar en una semana; también de «Eliminadas recientemente» |
| *(2026-09-30)* Grabaciones de pantalla | En su teléfono solo mientras dura la sesión; después, por AirDrop, en tu iPhone, en el álbum «Oculto» de Fotos (con Face ID) | A más tardar en una semana, también de «Eliminados recientemente», en los dos teléfonos. Nunca a Claude ni a ninguna inteligencia artificial. Si le recortaste una notificación, ese recorte también. |
| *(2026-09-30)* Los 7 datos de su teléfono y su letra (bloque 0b) | En la hoja 9d, con código | Con las hojas. Al repo van solo conteos sueltos («3 de 6 en inglés», «2 con la letra más grande»), sin unirlos entre sí ni con nada más. |
| Chats de WhatsApp (prueba, encuesta, avisos) | WhatsApp | Al terminar, una vez pasado lo que sirve |
| Avisos del banco tapados | Nota bloqueada por banco | Cuando la lectura del monto esté escrita y probada |
| **Lo que va al repo** | `docs/investigacion/` | No se borra: solo **conteos** («2 de 5») y **frases exactas**, sin perfil de nadie (ni edad, zona, banco, planilla ni cuántas tarjetas). En un círculo chico, esa mezcla dice quién es quién. |

A Claude le pasás notas con código y frases exactas. Nunca el audio ni su transcripción completa.

---

## 12. Encuesta (`app/encuesta.html`): texto exacto en español

El código escribe después el inglés. Mismo formato de hoy. Todas opcionales.

**Cambios a lo que ya está:**
- **Quitar** la pregunta del PRO y US$2.99 (el spec no decidió ningún PRO; la app no puede leer correos sin servidor).
- **Cambiar** «¿Cómo te pagan?» por la pregunta 1 de abajo.
- **Cambiar** la casilla «Presupuesto» por «Tu plata», y «¿Te alcanza?» por «Hasta que te paguen».
- **Cambiar** «Encuesta Homecoming (alpha 6.15)» por la versión de la beta.
- **Cambiar** «las respuestas se mandan solas» por: «Las respuestas me llegan por WhatsApp, con tu nombre. Si preferís que no, tocá "Copiar las respuestas" y mandalas desde otro lado, o no contestés las que no querás.»

**Para el código (importante):** `collect()` solo manda las preguntas que están en la lista `LABELS`. Una pregunta nueva que no se agregue ahí **se pierde sin avisar**. Agregar cada una y probar mandando la encuesta completa a tu número.

**Nuevas, en «Sobre vos»:**

1. «¿Cada cuánto te pagan?» — Una vez al mes · Por mes, con adelanto a la quincena · Cada quincena · Cada semana · Cambia: no tengo un día fijo · No tengo salario
2. «¿Te rebajan algún préstamo del salario antes de que te llegue? (asociación, cooperativa, Banco Popular u otro)» — Sí · No · No sé
3. «¿Con qué banco te llegan los avisos de SINPE Móvil o de compras? (marcá todos)» — BAC · BN · BCR · Banco Popular · Una cooperativa · Otro · No me llegan
4. «En el último mes, ¿cuántas facturas o comprobantes electrónicos te llegaron al correo?» — Ninguno · 1 o 2 · De 3 a 10 · Más de 10 · No sé qué es eso
5. «Los números que pusiste en la app, ¿son los tuyos?» — Sí, más o menos · No, son inventados

**Nuevo grupo: «Armá tu plan»**

6. «En el paso 2 («¿Cuánto más podés pagar cada mes…?»), ¿qué escribiste?» — Lo que puedo pagar además de lo que ya pago · Todo lo que pago al mes, junto · Lo de una quincena · Nada (0) · No me acuerdo
7. «Con tus palabras, ¿qué quiere decir «mínimos y cuotas»?» — cuadro de texto
8. «Cuando la app dice «la más cara», ¿cuál deuda es?» — La que más debo · La que cobra más intereses · La que tiene el pago del mes más alto · No sé

**Nuevo grupo: «Tu plata»**

9. «¿Qué es «Lo que te queda»?» — Lo que tengo en el banco ahora · Lo del mes para lo que no es básico · Lo que tengo que ahorrar · No sé
10. «¿Miraste el número «por semana» para decidir un gasto?» — Varias veces · Una vez · No · No lo vi
11. «El día que te pagaron, ¿abriste Homecoming?» — Sí, y seguí la lista · Sí, pero no seguí la lista · No · No me han pagado desde que la tengo
12. «¿Sabés copiar un número de una foto o de una captura (mantener el dedo sobre el texto y tocar Copiar)?» — Sí, lo hago · Sé que se puede, pero no lo hago · No sabía · No sé

**Cómo leerlas:** la 6 es lo que la gente cree que hizo: pesa menos que lo observado. La 8 y la 9 muestran la respuesta correcta entre las opciones: miden si la reconocen, no si la entienden, y van a salir mejor de lo real. La 1, la 2 y la 4 sí son datos: son hechos de la vida de la persona. La 5 sirve para leer la 10 y la 11. Todo esto sirve para ver si la beta amplia se parece a las 5 a 8 personas.

---

## 13. Calendario y tu tiempo

**Día 0 = el día en que v7.34 está publicada** (caché subido). Fechas de ejemplo, si el día 0 fuera el jueves 1 de octubre:

| Cuándo | Qué | Quién | Tu tiempo |
|---|---|---|---|
| lun 28 set – mié 30 set | Aprobar este plan. Los criterios (sección 10) entran al spec, con «dicen → hacen» y la precisión del paso 2 | Vos, después código | 1 h |
| 28 – 30 set | Subir el caché a v7.34 y publicar; encuesta nueva (sección 12); si da tiempo, arreglar «Ya pagué» con intereses en 0 | Código, vos aprobás | 30 min |
| Desde hoy | Pedir avisos del banco a quien quiera ayudar (no espera a nada) | Vos | 30 min |
| Desde hoy | Mandar el mensaje a tus conocidos; contestar a quienes escriban (filtro). **No agendés todavía.** | Vos | 2 h, repartidas |
| 29 set – 2 oct | WhatsApp cifrado, carpeta privada en Notas, tarjetitas, boceto de la barra, imprimir hojas | Vos | 1,5 h |
| Esta semana | *(2026-09-30)* **10 minutos con la tester o con su hija** (sección 15): probar la hoja 9d, la grabación y el AirDrop; cerrar los datos de su teléfono (R6, fila 1) y las 3 capturas del teclado (fila 11) | Vos | 30 min (10 con ella, 20 de AirDrop y video) |
| sáb 3 oct | **Ensayo** con alguien cercano, cronometrado, con la grabación de pantalla de punta a punta. Ajustá el guion si pasa de 50 min | Vos | 2 h |
| Desde el 4 oct | Agendar sesiones | Vos | (incluido arriba) |
| 5 – 18 oct | 5 a 8 sesiones, en tardes y fines de semana. Primero quienes cobran por quincena (así su prueba incluye el 15 o el 30) | Vos | 1 h 15 cada una (45–50 min + 25 de notas con el video y el audio) |
| Desde cada sesión, 14 días | Anotar respuestas de WhatsApp | Vos | 5 min por día |
| Mientras llegan | Revisar y guardar avisos del banco | Vos | 1 min por aviso; ~1 h en total |
| 19 oct – 6 nov | Llamadas de cierre (con las 12 palabras) y enlace de la encuesta | Vos | 35 min cada una (25 + 10 de notas) |
| sáb 7 nov | Llenar el resumen; aplicar los criterios; sesión con Claude para los cambios al spec | Vos + Claude | 2 h |

**Quien cobra por mes a fin de mes:** si su sesión es la semana del 5, la prueba no llega a su pago del 30. Hacé igual la sesión y arrancá su prueba (el WhatsApp del día 0) entre el 20 y el 27 de octubre, para que incluya el 30. Su llamada de cierre cae en la primera semana de noviembre.

**Regla del corte:** el resumen del 7 de noviembre se hace con todas las que terminaron hasta el 6. Si alguna termina después, se anota, pero no cambia las decisiones ya tomadas.

**Tu tiempo total:** entre **22 y 28 horas**, sin traslados (eran 20 a 25; lo de más es el video y las palabras):
- Preparación, ensayo y reclutamiento: unas 6 a 7 horas (el ir y venir por WhatsApp toma más de lo que parece).
- Sesiones: de 6 a 10 horas (con el video a 2×).
- Durante la prueba: unas 2 horas.
- Llamadas de cierre: de 3 a 4,5 horas.
- Avisos del banco: 1,5 horas.
- Resumen y decisiones: 2 horas.

**Lo que necesitás del código antes de empezar:** v7.34 publicada; la encuesta nueva. **Muy recomendado:** «Ya pagué» con intereses estimados. **Opcional:** una página de prueba aparte, con un solo campo de monto y «Guardar», que mide sola el tiempo y no guarda nada (1 hora; va al spec primero; si existe, reemplaza la prueba de Notas). **Después de las sesiones:** la guía del tester al día.

---

## 14. Límites, dichos de frente

- **5 a 8 personas no son una encuesta.** Sirven para encontrar lo que confunde y ver alarmas. No sirven para decir «el 60 % de los ticos…».
- **Vos sos el dueño de la app.** Aunque sigás el guion, la gente se va a cuidar de criticarte. Por eso se mide lo que hacen y se busca gente que no conocés bien.
- **La prueba de dos semanas por WhatsApp no es la app.** Contestarte a vos es más fácil que acordarse de abrir la app. Si falla ahí, fallaría en la app. Si pasa, hay que volver a medir dentro de la app.
- **Escribir en Notas no es anotar en Homecoming.** Da una idea de cuánto tarda lo básico.
- **Dos semanas es poco** para saber si la gente sigue la lista del día de pago.
- **Con números inventados, la prueba en casa no mide «Tu plata».** Por eso se pregunta y solo cuentan quienes tenían sus números.
- **Los umbrales son decisiones, no ciencia.** Están escritos antes para que el resultado no se acomode después. Si algo sale raro, el cambio de criterio se escribe en el spec con fecha.
- *(2026-09-30)* **La grabación de pantalla no muestra el dedo.** «Dónde tocó» sale de tus ojos, no del video. Sentate a su lado.
- *(2026-09-30)* **Los tiempos de la sesión no son los de su casa.** Con vos al lado, pensando en voz alta y con la letra que tiene la app (no la de su teléfono), la gente va más despacio o más rápido que sola. Sirven para comparar antes y después con la misma hoja, no para decir «la gente tarda N».
- *(2026-09-30)* **La línea base no tiene meta.** Se compara con la misma hoja después de la fase 3 (10.7). Si alguien te propone una meta en segundos, pedile la fuente.

---

## 15. Lista de 10 minutos: la próxima sesión con la tester o con su hija (nueva, 2026-09-30)

Es para esta semana, antes de las sesiones del plan. Sirve para **probar la hoja 9d, la grabación y el AirDrop** con alguien que ya está dispuesta, y para cerrar lo que el crítico pide de la tester (R6, sección 5, filas 1, 11 y 12). **No cuenta en el resumen 9c** si es la tester (ya vio la app y ya le explicaste todo). Si es su hija, que nunca la vio, cuenta como ensayo y, si querés, como la primera hoja 9d: decidís vos (es familia de la tester, no tuya; el plan solo excluye a tu pareja y a la familia de tu casa).

**Antes, sin ella (5 min):** hoja 9d impresa; tu iPhone con AirDrop y el álbum «Oculto»; las 7 rutas de Ajustes confirmadas en tu iPhone.

| Min | Qué | Con la tester (ya vio la app) | Con su hija (primera vez) |
|---|---|---|---|
| 0–2 | Bloque 0b: los 7 datos y la letra; encender la grabación con micrófono; decir la hora en voz alta | Igual. Esto cierra R6 fila 1 (modelo, letra, zoom, aspecto, idioma). Preguntá además: «Aquel día, ¿la app la viste de noche o de día?» | Igual |
| 2–3 | Abrir la app instalada desde cero. Si su teléfono está en inglés, la app sale en inglés: callado | Su app ya está en español: saltalo. Preguntá solo: «Aquel día, ¿dónde buscaste para cambiar el idioma?» | Momento 1 con cronómetro; si su teléfono está en español, «no aplica» |
| 3–6 | Las 3 preguntas y Hoy con el recorrido. Callado. Momentos 2 y 3: qué toca, cuándo se desplaza sola, ayudas con rayitas | «Borrar todo» (Ajustes) y empezar de nuevo, si acepta: lo que tiene es de ejemplo y no vale nada. Fijate si ahora ve «Siguiente». Después preguntá: «¿Cuál era "la primera pregunta" que te confundió? ¿Y "la segunda pantalla"?» (R6, fila 12: la segunda pantalla de la app es el nombre, no la pregunta 2) | Momentos 2 y 3 completos. Si tiene minicuotas a tasa cero, fijate en la pregunta 1 qué suma: ¿las cuenta como deuda? |
| 6–8 | Armá tu plan, paso 1, una sola deuda. Minuto y rayitas (momento 5) | Su préstamo, otra vez, sin que le mostrés nada. ¿Dónde se detiene ahora? | Una minicuota: ¿tarjeta o préstamo? ¿qué pone en tasa y en cuota? Es la decisión de producto pendiente (`00-sesion-beta-tester.md`, segunda ronda); lo que haga sola es el mejor dato que vas a tener |
| 8–9 | Tres capturas con el teclado abierto (R6, fila 11): pregunta 1, paso 1 de Armá tu plan, «Ya pagué». **En tu iPhone**, con números inventados, no en el de ella | Igual (o hacelo antes, solo) | Igual |
| 9–10 | Cuatro palabras, sin la app a la vista: «mínimo», «cuota», «lo básico», «plan». Dos preguntas cada una: «¿Qué quiere decir?» y «¿Cómo le decís vos?» | Igual. Anotá que ya oyó tus explicaciones: no es una primera vez | Igual. Las otras 8 (sección 7) quedan para otra vez |

**Después, sin ella (20 min):** detener la grabación, AirDrop, que la borre de su teléfono; el video a 2× con la hoja 9d para poner los segundos. **Anotá qué de la hoja no pudiste marcar en vivo:** eso se corrige antes de la primera sesión real. Es el dato más útil de estos 10 minutos.

Si solo hay 10 minutos con **una** de las dos, elegí a la hija: es un primer uso de verdad y el perfil que el proyecto quiere (`00-sesion-beta-tester.md`, segunda ronda). Lo de la tester (fila 1 de R6) se puede pedir por WhatsApp con las 7 rutas del bloque 0b.

---

## Qué cambió desde el borrador (resumen)

| Cambio | Por qué |
|---|---|
| Paso 2: la persona lo hace sola; las preguntas van después, volviendo con «Atrás». Sin cronómetro ni criterio de 60 s | Leer en voz alta y preguntar antes escondía el error que buscamos y no dejaba ver «Nada por ahora» |
| Criterio del paso 2: «1 o más» (como dice el spec), con la precisión del aviso | El borrador aflojaba el spec sin decirlo |
| Frases de privacidad corregidas: «voy a ver tu pantalla», WhatsApp, iCloud y Claude dichos de frente; nunca pedir el respaldo; la persona mira su historial, vos no | Tres promesas no eran ciertas |
| Tapar avisos: una regla (monto con 9, lo demás con X, menos fecha y hora), más detalle y correos; ejemplo como segundo mensaje; «unos 20 minutos» | Se escapaban datos, y la regla vieja era difícil de seguir y de revisar |
| Reclutamiento: la persona escribe primero; sin pregunta del banco; «nunca te pido claves…» | No contar deudas ajenas; no sonar a estafa |
| «Por semana»: solo cuentan momentos reales y a quienes tenían sus números | Se decidía con opiniones y con números inventados |
| Notas: escribir solo «3500» | Medía otra tarea |
| Sesión de unos 40 min; barra, Notas y foto pasan a la videollamada de cierre (20 min); sin predicción ni «¿gastarías más?» | La sesión duraba unos 50 min |
| Hoja de bolsillo de 15 marcas; lo demás del audio | 43 filas no se llenan en vivo |
| Solo el dominó; las otras dos se generan si el dominó falla | Menos trabajo y comparación más justa |
| Calendario: sesiones del 5 al 18 de octubre, decisión el 7 de noviembre, 20–25 h | El borrador apretaba todo en una semana |
| Sin monto en «Me pasé»; conteos por personas; barra preguntada ya tapada; hojas fuera del repo; facturas y comprobantes; foto del recibo desde Fotos o la cámara; nueva pregunta del ahorro | Arreglos menores de las dos críticas |
| **2026-09-30 (A5b):** bloque 0b (7 datos del teléfono y la letra); bloque 2 con cronómetro y marcas del primer uso; marcas en los bloques 3 y 4 (paso 1, consejos, elegir camino, el dibujo de Tu plata); bloque 4b (un pago y Progreso); hoja 9d de una página; grabación de pantalla con micrófono y su promesa; filas 7a–7i en la sección 1 y en el resumen 9c; 10.7 sin umbrales; 12 palabras en la llamada de cierre; sección 15 (10 minutos con la tester o su hija); modelo y número de deudas en el filtro; sesión de 45–50 min y 22–28 h en total | La sesión con la primera tester real no dejó ningún número sobre la persona, y el crítico de completitud (R6, 4.2) marcó que este plan no medía recorrido, desplazamiento, idioma, letra ni Progreso, y guardaba solo audio |

---

## Cómo llegué aquí

- **Qué supuse.** Que v7.34 se publica esta semana (el código ya está en el commit 585fc6a). Que las sesiones son con conocidos de conocidos, en el Valle Central casi todas, y que hay audio en la mayoría. Que «Atrás» en el paso 3 vuelve al paso 2 con el número escrito (el botón existe; no lo probé con el dedo).
- **Qué pesé más.** Que cada medida pueda cambiar la decisión que dice tomar, que cada promesa de privacidad sea literalmente cierta, y que vos lo podás correr solo. Casi todo se arregló cortando.
- **Qué verifiqué en el repo.** Los números de «Dos caminos distintos»; los textos de «Tu plata», la línea de las ✓ y el recordatorio «Hoy te pagan»; que el caché sigue en v7.33; lo que dicen la guía y la encuesta (incluida la lista `LABELS`); el criterio del spec para el paso 2 y la fase 2.
- **Dónde tengo dudas.** Si Live Text funciona dentro de WhatsApp (por eso la foto va desde la cámara o desde Fotos). El límite de «Eliminar para todos» (unos dos días) lo cito de memoria. Los minutos por bloque son estimados: el ensayo los confirma. Los umbrales (1, 2, 3 personas; 10 y 20 s) son razonables pero inventados.
- **Sesgos posibles.** Tiendo a planes largos; lo compensé con la hoja de bolsillo. Al juntar dos críticas que chocaban (dejar o cambiar el monto), elegí una tercera vía (el 9); puede que te parezca un símbolo de más.

---

## Qué no se cambió

| Sugerencia | Qué hice | Por qué |
|---|---|---|
| Método G5: «cambiá siempre el monto por otro con la misma forma» / Factibilidad G6: «el monto se deja» | Ni una ni otra: el monto va con **9** | Las dos tenían razón a medias. Dejar el monto deja ver el salario de alguien conocido; cambiarlo por «otro cualquiera» es otra regla más. Con 9 se tapa, se ve dónde está el monto y la regla sigue siendo una. |
| Factibilidad G1 y N4: el dominó por WhatsApp después | Queda en la sesión (bloque 1), en papel, antes de la app | Dura 1 minuto, y el dominó sale en la app (hoja de bola de nieve). Si se pregunta después, la persona ya lo vio en contexto y la respuesta se contamina. |
| Factibilidad G1: los bloques 6 y 7 del borrador por WhatsApp | Van a la videollamada de cierre, no por mensaje | La barra necesita mostrarse 5 segundos y taparse, y el tiempo de Notas necesita cronómetro: por mensaje no se puede. |
| Método G2, opción b: proponer «2 o más» como cambio al spec | Se siguió el spec («1 o más» que siguen con ese número) | Es lo que ya aprobaste en 6e9 A. Lo único nuevo es qué pasa cuando el aviso corrige, y se dice como precisión. |
| Borrador y críticas: criterio «tocó "Nada por ahora" antes de terminar de leer» | No se quitó: se cambió cómo se ve (tocó el botón y no sabe qué preguntaba la pantalla) | Sin cronómetro ni lectura en voz alta, «antes de terminar de leer» no se observa bien; «no sabe qué preguntaba» sí. |
| Método N6: arreglar «Ya pagué» con intereses en 0 antes del día 0 | Recomendado, no obligatorio; si no da tiempo, va la frase en el WhatsApp del día 0 | Es una decisión tuya pendiente (6e5 D) y 2 h de código. La frase protege a la persona igual. |
| Método N7: sesiones sin vos | Se dejaron, opcionales, con las reglas y dichas como pista | No cuestan nada si alguien se ofrece; no se usan para concluir. |
| Borrador: la página de prueba de 1 hora para medir el tiempo de anotar | Sigue opcional | Va al spec primero y no es necesaria para decidir; Notas con «3500» alcanza para una primera idea. |
| Factibilidad N5: quitar la hoja de muestras de 13 columnas | Aplicado, pero se dejó el título de cada muestra (banco · canal · tipo · número) | Sin eso, dentro de un mes no se sabe de dónde vino cada aviso. |
| Factibilidad N13: probar «Ahorro» o «Plata» como nombre | Solo una pregunta (4.6) y un criterio que reabre el nombre | Probar tres nombres alarga la sesión; primero ver si hay problema. |
| Encuesta: la 5 del borrador («¿qué escribiste en el paso 2?») | Se quedó (ahora es la 6), marcada como opinión | En la beta amplia no hay sesión: es lo único que da una pista del paso 2 con más gente. |

---

## Cómo llegué aquí (actualización 2026-09-30, A5b)

- **Qué supuse.** Que la grabación de pantalla del iPhone no dibuja los toques y que las rutas de Ajustes son las que escribí: van de memoria porque el proxy bloquea el soporte de Apple (`support.apple.com`), y por eso cada una dice «confirmalo en tu iPhone». Que un Pro Max ronda los 440 puntos de ancho (tablas de desarrolladores, de memoria). Que la hija de la tester nunca vio la app. Que el tamaño de letra de fábrica es la 4.ª rayita de 7.
- **Qué pesé más.** Lo que el crítico pidió con nombre (R6, 4.2: seis marcas y grabar la pantalla) y que vos podás llenarlo en vivo con una mano: por eso la hoja 9d se reduce a rayitas, encerrar y el minuto, y los segundos salen del video. Después, no inventar metas: donde el plan usa «con 1 basta» o «la mayoría», lo tomé de las convenciones que el plan ya tenía y lo digo. Después, la honestidad con el tiempo: la sesión sube a 45–50 minutos y lo escribí en el encabezado, en el mensaje de reclutamiento y en el calendario, en vez de esconderlo en un bloque.
- **Qué verifiqué en el repo.** Que cada texto de botón que nombra la hoja existe una vez en el diccionario de `app/index.html` v7.50 («Ya anoté todas», «Nada por ahora», «¿Cómo funciona esta pantalla?», «Guardar y agregar otra», «¿Qué es?», «Ver con datos de ejemplo», «Historial»); que el caché publicado es `homecoming-v7.50`; que entre v7.40 y v7.50 no cambió ningún texto (R6, 2.10); que «Empezar mi plan» lleva a Deudas con dos consejos (V3, pantallas 19–20); que con una sola deuda «elegir camino» no sale (V2); que el botón fuerte del paso 1 es «Guardar y agregar otra» (V3). La app no muestra la versión en Ajustes: por eso la hoja no la pide.
- **Dónde tengo dudas.** El tiempo: 45–50 es estimado, el ensayo manda, y las dos críticas anteriores ya habían recortado de 50 a 40. Si la grabación de pantalla espanta a alguien (por eso se puede decir que no y la sesión vale igual). El peso del video y el AirDrop de 45 minutos: no lo sé, sale del ensayo. Las 12 palabras en la llamada de cierre vienen contaminadas por dos semanas de app; lo dejé como opción tuya. La hoja 9d apaisada en una página con letra pequeña: hay que imprimirla y ver.
- **Sesgos posibles.** Tiendo a agregar: agregué un bloque, una hoja, una sección y unos 10 minutos a un plan que dos críticas habían recortado. Lo compensé con la lista de «Si se acaba el tiempo» y con seis decisiones tuyas al principio, no con menos marcas. Soy el mismo tipo de modelo que escribió el plan y los informes: si todos pasamos por alto lo mismo, esto también.
- **Qué no hice.** No toqué ningún umbral que ya existía (10.1 a 10.6). No inventé metas en segundos ni en ayudas. No cambié el spec (regla 1: esto es una propuesta; cuando la aprobés, los criterios 10.7 entran al spec con los demás). No toqué la encuesta ni la guía del tester.
