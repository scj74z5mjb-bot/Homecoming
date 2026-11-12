# Frente 4 · «Una cosa grande por pantalla» — crítica: qué se pierde con cada variante

2026-09-30 · sobre `1-propuesta.md`, `2-p-mayor.md` y `2-p-hija.md`, contra v7.50 (`app/index.html`), el spec y los informes m1–m4, r1–r6. No toqué el repo. Todo lo que afirmo del código lo verifiqué con grep en `index.html` (sin abrir la línea del arte); lo que afirmo del spec lleva la sección.

La pregunta única: **¿qué se pierde?** En comprensión, confianza en el número, matemática (regla 10), paridad ES/EN (regla 7), diseño aprobado, spec y estados raros (r6). Y si la variante resuelve lo que le pasó a la tester o solo se ve más limpia.

---

## 0. En corto

| Variante | Qué se pierde (lo más grave) | Riesgo | ¿Resuelve lo de la tester? |
|---|---|---|---|
| **Puerta única** | Nada de fondo. Cambia la «piel» (§6): 15→16 px y `.card-link`. Contraste verificado: 6,9:1 / 8,1:1; sobre la tarjeta azul 5,8:1 / 6,2:1 (no llega a 7:1 para vista mayor, r1). | bajo | Sí: la puerta del paso 4 pasa de 11 px a 16 px. |
| **Hoy A** | La lista del mes y «Me cayó plata extra» quedan a un toque (y «plata extra» no está en Deudas como dice la propuesta: solo existe en Hoy). Contradice §1 en nada; contradice 6e3 (fecha) y 6f (3 pasos, barra «X de 4»). El carrete de las horas baja a 16 px. | medio | Sí a 430 (una pantalla). Al «no sabía que seguía» solo lo alivia; no lo resuelve. |
| **Hoy B** | Lo mismo que A, más: **a 320 «Ya pagué» queda fuera de la pantalla** y lo primero azul es «Ver deuda por deuda» (las dos personas lo vieron). Pone de primero lo que la tester no entiende (horas de trabajo, sin salario). | alto | No para ella: repite el problema con otro número. |
| **Hoy C** | Hoy deja de mostrar horas y «lo que te queda»: **contradice §1** («qué pagar, cuánto queda libre, horas en casa») y **6h** (los carretes de Hoy desaparecen). La invariante «lo que te queda de Tu plata = Hoy = recibo» (6e9 B, `v734test`) pierde una pata. «Me cayó plata extra» no tiene dónde vivir. | medio | Sí para ella (con una deuda: una tarjeta y un botón). Es la que más le calza. |
| **Progreso A** | El álbum entero a un toque: **el sticker que cae (6h) pasa en una hoja que la persona quizá no abre**; la recompensa se esconde. Contradice 6h (presentación) y §1 (barra de capital pagado a un toque). A 320, nada tocable al abrir. | medio | Sí: 568 → 43 palabras, una pantalla. |
| **Progreso B** | «Los 2 que siguen» no tiene regla (7 grupos en paralelo, sorpresas ocultas): decisión de spec, no detalle. Con 0 pagos vuelve a ser «lo que no tenés» (hija). Trae 7 números chicos antes de los pagos (Doña). | bajo | Sí, menos que A y C (1,5 / 2,5 pantallas). |
| **Progreso C** | Elimina «Cuánto del camino llevás» (**§1: barra de capital pagado**). `stk_empty` **no existe en uso** (clave muerta) y dice algo falso: los dos primeros stickers («Mi plan», «Lo básico») llegan antes de las 8 horas. Los 3 stickers de código se ven rotos entre los de Astra (ya sabido). | medio | Sí. Es la que más hace volver (hija), pero la frase de horas es la que peor le va a Doña. |
| **Camino A** | El paso desaparece: **contradice 6g** (paso 4 con los números) y **6e8 A punto 25** (Wilmer pidió «su pago de {min} se suma al de {next}»: la frase nueva quita el monto y el nombre). «Prefiero empezar por…» no dice qué cuesta. La persona no sabe que decidió. 4 claves «Paso N de 4» × 2 idiomas. | medio | Sí para la hija; para la tester con una deuda **el paso ya no salía** (6g). |
| **Camino B** | «Terminás todo en» por opción se va (6g). **«Sugerido = seleccionado al entrar» contradice 6e7 A** (al revisar el plan arranca el camino que ya tenías; si no, «Seguir» le cambia el camino a quien vuelve). Faltan los 4 estados de la recomendación (`wz_rec_snow_cheaper`, `_tiny`, `_equal`). | bajo | A medias: sigue siendo «elegí vos» (Doña). |
| **Camino C** | La otra opción no trae número: quien quiera comparar no puede. «Te ahorra ₡404,354» sin decir «comparado con qué». El estado «la más pequeña también es más barata» (`wz_rec_snow_cheaper`) no está cubierto: el texto propuesto diría algo falso. Mismo problema de 6e7 A que B. | bajo | Sí: un botón, un sí. |

**Ninguna toca `simulate` ni `mathcheck.py`.** Verificado: las cifras de las maquetas son las de la app con «Tarjeta cara»; las tres de camino usan `recA`/`tie` que ya existen (línea 1682). Lo único nuevo en números es «unos 7 meses de trabajo» (1.268 ÷ 173 = 7,3) y «Faltan 36» (173 − 137): cuentas de pantalla, no del motor. Regla 10 no se rompe con ninguna.

---

## 1. Lo que atraviesa las nueve

### 1.1 Lo que le pasó a la tester, separado de lo que vio con el ejemplo
La propuesta juzga con «Tarjeta cara» (4 deudas, salario). La tester tiene **una deuda y renta**. Con sus datos:
- **Elegir camino no le sale** (6g: se salta con una deuda). Lo que la abrumó fue la demo con «Dos caminos distintos». Las tres variantes de camino cambian la demo y lo que verá la hija; **para ella no cambian nada.** Hay que decirlo así.
- **Hoy con una deuda:** hoy tiene 175–199 palabras; en A/B/C queda una tarjeta más dos compactas (A/B) o sola (C). Eso sí le pega a ella.
- **Progreso:** con 1 pago y 26 cajitas, las tres bajan de 5,9 pantallas a 1–2,5. Le pega.
- **«No sabía que seguía»:** ninguna variante agrega una señal de que la pantalla sigue; lo que hacen es que a 430 quepa todo. Las maquetas se midieron a 932 px de alto; r6 estima el alto útil instalado más bajo (≈797 a 390). Con 1,0 pantallas justas, cualquier barra deja algo cortado. Eso es del frente de primer uso, pero no hay que vender A/B/C como que lo arreglan.

### 1.2 «Textos que ya existen» que no existen o están muertos
- **`stk_empty`** («Tu primer sticker llega a las 8 horas en casa.») está en el diccionario (líneas 617 y 969) y **ningún código lo llama** (grep: solo las dos definiciones). Es una de las 26 claves sin uso que r6 listó. Y es falso: los stickers 01 y 02 (plan armado, lo básico) llegan antes de las 8 horas; la hija con 0 pagos ya tendría 2. Progreso C lo usa como pieza central de la persona nueva. Hay que escribirlo de nuevo.
- **«Me cayó plata extra» «sigue en Deudas»** (Hoy A): **falso.** `data-action="extra"` solo aparece en las dos versiones de la tarjeta azul de Hoy (líneas 1287–1288). Si en A/B se mueve a la hoja de la lista del mes, ese es su único lugar, a un toque, con una puerta que dice «Ver los 4 pagos del mes» (nada de «plata extra»). Y «¿Y si…?» le dice a la persona «anotala con «Me cayó plata extra»» (6e8 B, F): tendría que adivinar dónde está. En C no tiene dónde vivir. **Es decisión de spec, no detalle**; la propuesta lo marca como común, bien, pero parte de una premisa falsa.
- «Todo lo de este mes está pagado» / «Nada más que hacer hasta que te paguen el {payday}» sí existen (`focus_done_t/b`). «Te quedan … hasta el {día}» existe en el recibo (6e8 A). Correcto.

### 1.3 Regla 7 (paridad ES/EN, nada por pedazos)
Ninguna variante arma frases por pedazos si cada texto nuevo es clave con marcadores. Pero la lista de textos nuevos de la propuesta (§6.5) **omite los plurales y los ceros**, que en esta app van como claves aparte (`wz2_fact` / `wz2_fact_one`):
- «Ver los {n} pagos del mes» → «Ver el pago del mes»; «{n} ya pagados» → «1 ya pagado», «ninguno todavía».
- «{n} anotados · el último, el {fecha}» → «1 anotado», «todavía ninguno» (sin fecha).
- «Son unos {m} meses de trabajo» → «un mes», y con menos de 173 h («unas 3 semanas»? ¿«menos de un mes»?). No hay regla; hay que escribirla.
- «Faltan {n} para «{logro}»» → con 1: «Falta 1». Y el nombre del logro sale del diccionario (no del usuario), así que no hay riesgo de regla 6.
- «Los que faltan · {n}», «Tus {n} stickers» → 0 y 1.
- Camino C: «Te sugiero empezar por {name}» con el nombre del usuario: va con `esc()` (regla 6) y a 320 con «Tasa Cero BAC (tele)» ocupa tres líneas (hija).
Cuento unos **24 textos nuevos con sus variantes**, no los 14 de la lista. En inglés, todos, antes de la prueba de paridad.

### 1.4 6e7 A: qué camino arranca seleccionado
6e7 A (v7.27): «Arranca seleccionado el camino que ya tenías (en «Revisar mi plan paso a paso») o, si el plan no estaba armado, el recomendado.» Lo que la propuesta vio en «Tarjeta cara» («Sugerido» en una, seleccionada la otra) **no es un bug: es esa regla** (el ejemplo viene con bola de nieve). Confunde, sí; pero:
- **Camino B** dice «lo seleccionado y lo sugerido son lo mismo al entrar». Si se aplica a quien vuelve a revisar su plan, «Seguir» le cambia el camino sin que lo note. Hay que mantener 6e7 A o cambiarlo con aprobación.
- **Camino C** («Dale, por esa» = la sugerida) tiene el mismo hueco al revisar.
- **Camino A** («la app arranca con el camino que sugiere») al revisar el plan debe respetar `wiz.method`; la propuesta no lo dice.
Ninguna cambia una cuenta; cambia **cuál camino queda guardado**, y eso sí cambia todos los números de Deudas después. Es el punto donde una «limpieza» toca plata.

### 1.5 Cinco nombres para dos caminos
Las tres de camino sacan «Bola de nieve» y «Avalancha» del paso y dicen «la más pequeña» y «la que cobra más intereses». Deudas sigue diciendo «La más pequeña primero · La más cara primero» y «¿Qué es cada camino? Bola de nieve · Avalancha» (6e7 A). m2 contó 4 nombres; esto suma el quinto («la que cobra más intereses») hasta que el frente de nombres decida. Si se construye antes que nombres, la persona ve un nombre en Armá tu plan y otro en Deudas al día siguiente.

### 1.6 La puerta única
- No cambia tokens (verificado en `_comun/mock.css`). Cambia tamaño (15→16 px, peso 650) y unifica tres aspectos. §6 lo exige aprobado; la propuesta lo dice.
- Contraste, calculado con los tokens de `index.html`: día `--accent` #304DB5 sobre `--card` #FBF8F1 = **6,94:1**; sobre `--accent-soft` #DBE5F1 = **5,78:1**. Noche #B5C6FF sobre #272E3D = **8,08:1**; sobre #343F60 = **6,16:1**. Calza con la propuesta. Sobre la tarjeta azul de día no llega a 7:1 (r1 lo recomienda para 60+): es justo la tarjeta que más se mira.
- **Un riesgo que la propuesta no menciona:** en Hoy A/B la tarjeta azul es tocable entera (`card-tap`) **y** tiene un botón adentro («Ya pagué»). Hoy ninguna tarjeta tocable de la app tiene botón dentro. Tocar al lado del botón abre la hoja de la lista. Para quien «toca lo primero que parece botón» (hija) es un toque perdido; para Doña, una hoja que no pidió. 6e8 B regla 4: «si se ve igual, se porta igual». Mejor que la puerta sea la fila, no la tarjeta, cuando hay botón adentro.

---

## 2. Hoy

### Hoy A · «Primero el pago»
**Se pierde:**
- **La lista del mes a la vista.** r4: esconder lo que casi todos necesitan baja la comprensión. La hija (7 deudas, 4 fechas) dice que la lista es su herramienta; con 3 pagos el día 12, la tarjeta le muestra uno y los otros dos están a un toque. Ella misma lo acepta («hoy bajo cuatro pantallas»). Para 1–2 deudas no se pierde nada.
- **«Este mes ya pagaste ₡115,000 de ₡260,000»** se vuelve «2 ya pagados»: se pierde el monto del avance del mes (queda en la hoja). Bajo.
- **La fecha** («Hoy es …»): contradice 6e3 (v7.23, pedido de Wilmer). Es de él decidir; la propuesta lo lista.
- **«Tus próximos pasos» con un solo paso y sin barra:** contradice 6f («máximo 3», «X de 4 listos»). La barra es lo único de Hoy que hoy «se achica sola» (r6 3.4). Con un paso por vez, quien tiene tres pendientes los descubre uno a uno; no es peor, es distinto. Decisión de spec.
- **«₡8,795,300 · a ₡6,936 la hora»** se va a la hoja: la tester no entendió «la hora de qué»; perderlo de la vista no le quita comprensión. Pero es **la única referencia de dónde sale el número de horas** (r4 4.3: «dice de dónde sale, no si es mucho»); queda a un toque en «Ver deuda por deuda». Aceptable.
- **El carrete de las horas** (6h: rueda en Hoy «Tu deuda en horas de tu vida» y «Ya de vuelta en casa») pasa a 16 px en «1,268 h · 137 ya en casa». A ese tamaño el carrete casi no se ve; la propuesta no dice si sigue rodando. Es diseño aprobado (CLAUDE.md: «números que ruedan en carretes»).
- **Estados que la maqueta no cubre:** «Hasta que te paguen» sin gastos básicos (hoy: «Agregá tus gastos básicos…» con botón) y **«No alcanza por ₡70,000»** (r6 2.7, el perfil de la tester). La fila compacta «Te quedan ₡93,750 hasta el 15» necesita esas dos versiones; los textos existen (`until_need_ess`, `brk_short`, `until_gap`), pero hay que decir cómo se ven en una fila.
- **El ₡ grande sin explicación** (hija): «₡79,250» para un Credix de ₡8,000. A no lo empeora ni lo arregla; hoy tampoco lo explica. Lo anoto porque **el número grande nuevo es justo ese**, y ponerlo grande hace más visible la duda.
**No se pierde:** ninguna cuenta; «Ya pagué» sigue con `data-amount` del plan; la confirmación de «Ya pagué» y «Deshacer» siguen; §1 se cumple (los tres datos están). 6b («Ya pagué» saca la tarjeta azul y todo sube) sigue funcionando.
**¿Resuelve lo de ella?** Con una deuda: la tarjeta azul y dos compactas que no le hablan («horas de tu trabajo», «hasta que te paguen»), pero que ya no compiten. Sí, con reservas.

### Hoy B · «Primero las horas»
**Se pierde:** todo lo de A, más:
- **La acción a 320 queda fuera de la pantalla** (`hoy-B-primero-las-horas/320-dia-abrir.png`, lo vi: se ve «1,268 h», la referencia, «Ver deuda por deuda ›» y el nombre partido en tres líneas; «Ya pagué» no). Es exactamente el problema de la sesión (lo que hay que hacer, abajo del borde) con otro número arriba.
- Lo grande es lo que **la tester no entiende** (sin salario, «horas de tu trabajo» no tiene referencia propia; r4 4.3). Las dos personas la ponen de última.
- «Son unos 7 meses de trabajo»: es la referencia que r4 pide (Peters 2009) y a la hija le sirve. Pero es una cuenta nueva (÷173) que **no está en el motor ni en `mathcheck.py`**; si se construye, entra a las invariantes o queda sin prueba. Y para quien tiene < 173 h no hay texto.
**¿Resuelve lo de ella?** No. A 430 sí sabe qué tocar; a 320 (y en cualquier alto menor a 932) no.

### Hoy C · «Solo el pago»
**Se pierde:**
- **§1 del spec:** Hoy «Una frase con tres datos: qué pagar, cuánto queda libre, horas en casa». C deja uno. Es la contradicción más directa del frente; hay que reescribir §1.
- **6h:** los carretes de Hoy («Tu deuda en horas de tu vida», «Ya de vuelta en casa») desaparecen de Hoy. Solo quedan el del onboarding y el del tarrito. Diseño aprobado por Wilmer; decide él.
- **La invariante de Tu plata** (6e9 B: «lo que te queda de Tu plata = el de Hoy = el del recibo», probada en `v734test.py`). No es matemática del motor, pero es una prueba que se cae y una regla que pierde un lugar. La hija además dice que «Te quedan ₡X hasta el 15» es lo que la frena en una compra, y que **no abre Tu plata** («su ícono sigue siendo una medusa»). Se pierde lo que a ella más le sirve, en la pestaña que sí abre.
- **«Me cayó plata extra»**: no tiene dónde vivir (ver 1.2). La propuesta lo deja como decisión común, pero C es la única donde no hay hoja de lista donde meterlo.
- **Con una sola deuda, sin lista**: lo que más le gusta a Doña. Bien. Pero **con todo pagado** la tarjeta dice «Todo lo de este mes está pagado» y la lista lo repite con ✓ (hija): sobra una. Y **sin deudas** (r6 2.7) Hoy queda en «Todo lo de este mes está pagado · ₡0 en total», que ya hoy es engañoso; en C es lo único en pantalla.
- **A 320 con nombres largos** la lista parte letra por letra («Présta / mo»); viene de la app (overflow-wrap:anywhere + botón en la fila), pero C es la que la deja a la vista y la hija dice «me parece rota». Con 8 deudas (r6 2.6) la lista mide más de una pantalla a 320; mejor que hoy (segunda, no cuarta).
**No se pierde:** nada de la matemática; la lista con «Ya pagué» por fila respeta r4.
**¿Resuelve lo de ella?** Sí, es la que más. Pero cuesta §1, 6h y la pata de Tu plata: es la variante donde «más limpio» y «menos producto» se parecen más. Si las horas son la cara del producto (CLAUDE.md: «muestra la deuda en horas de vida»), C saca esa cara de la pantalla que se abre todos los días. Decisión de Wilmer, no técnica; la propuesta lo dice y tiene razón.

---

## 3. Progreso

Común a las tres: contradicen **6h «Presentación»** (lista con scroll interno de 460 px, contador «X de 26» con barra, grupos con título) y la primera fila de §1 (Progreso: «Barra de capital pagado. Logros. Historial.»). Es lo que se propone cambiar; va al spec. Ninguna toca cómo se gana un logro ni `S.earned`. Ninguna crece con el tiempo: r6 2.5 (12–15 pantallas a 2 años) queda resuelto en las tres.

### Progreso A · «El tarrito y tres puertas»
**Se pierde:**
- **El momento del sticker.** 6h: «al ganarse un logro, el sticker cae y se asienta (700 ms) la próxima vez que se abre Progreso». Con el álbum a un toque, la caída pasa dentro de una hoja que la persona abre solo si toca «Tu álbum». El aviso «Logro nuevo» sigue; la recompensa visual se esconde. r4: lo escondido se ve la mitad. La propuesta lo marca como riesgo; yo lo subo: es lo único que da ganas de volver (hija) y queda detrás de una puerta que Doña «no sabe de qué es».
- **A 320 no hay nada tocable al abrir** (`progreso-A-tarrito-y-puertas/320-dia-abrir.png`, lo vi: tarrito, «137 h», dos líneas; las filas quedan debajo). Es el mismo «no sé que sigue» de la sesión. A 430 cabe. El tarrito ocupa 60 % del alto a 320; achicarlo es cambio de arte aprobado (tarrito de ChatGPT, se llena por niveles).
- **«Deshacer el último pago»** pasa dentro de «Tus pagos». Un toque más para la válvula de seguridad después de un «Ya pagué» equivocado. Bajo: «Ya pagué» ya confirma.
- «Cuánto del camino llevás · 10 %» como puerta: detrás hay una barra, «Semanas con pagos» y «Pagos registrados» que casi nadie pide (hija: «la abriría una vez»). Si lo que hay detrás no vale el toque, sobra la puerta.
- «Faltan 36 para «Un mes de tu vida»»: Doña no sabe qué son las comillas. Es el nombre del logro; con «stickers»/«álbum» son tres nombres que no le dicen nada. Es del frente de nombres; aquí solo se hereda.
**No se pierde:** el historial completo (a un toque), la matemática, el tarrito.

### Progreso B · «Corto a la vista»
**Se pierde:**
- Poco de lo que casi todos miran (es la que más respeta r4). Pero **la regla de «los 2 que siguen» no existe**: hay 7 grupos en paralelo (al día, colchón, horas, plata extra…), tres sorpresas que no pueden ser «las que siguen», y nada dice si «siguiente» es el más cercano en %, el del mismo grupo o el de menor número. Sin esa regla no se puede construir ni probar. Va al spec.
- «Llevás 10 % del camino» pegado a «137 horas a casa»: dos medidas de lo mismo (horas y capital); hoy están separadas. Junta lo que m2 pide separar.
- Con **0 pagos** (persona nueva): tres cajitas grises «0 de 1», «0 de 8 h» y lista vacía. Es la pantalla de «no tenés nada» más corta, pero igual (hija).
- A 320 la tira de 3 se aprieta y los nombres se parten; funciona. Con nombres largos de deuda las filas de pagos van a dos líneas.
**No se pierde:** fechas en palabras (mejora; ojo con «setiembre/septiembre», pendiente de Wilmer), el historial a un toque, el % del camino como frase.

### Progreso C · «Lo ganado a la vista»
**Se pierde:**
- **«Cuánto del camino llevás» entero** (barra, %, semanas, pagos registrados). §1 lo pone en Progreso. Es el único lugar donde la app dice **capital pagado de capital total**, que es la cifra que un banco entendería y que da confianza en que «esto baja». Las horas en casa miden lo mismo con otra unidad, así que no se pierde información, se pierde **la unidad en colones**. Decisión de Wilmer; la propuesta lo dice.
- **`stk_empty` no sirve** (ver 1.2): clave muerta y falsa. La persona nueva de C necesita un texto nuevo y una regla: ¿tablero vacío con frase, o los 2 primeros stickers (plan, lo básico) que ya tiene?
- La frase «Ya pasaste una semana de trabajo (40 h). A las 173 completás un mes.»: tres números, dos frases, y «trabajo» para quien no trabaja. Doña la pone como lo peor de la variante. Con la frase de A («Ya trajiste 137 horas a casa.» + «Faltan 36…») C queda mejor para las dos personas.
- Los **3 stickers de código** (01 ahorro, 15 «8 horas», 16 «1 semana») se ven de otra familia y con letra cortada entre los de Astra, sin nombre al lado que los excuse. Ya se sabe; en C es más visible porque el tablero es lo único.
- **A 320 nada tocable al abrir** (igual que A).
- **6e8 B (2), «cada sticker, ganado o no, abre su hoja»**: los no ganados quedan a dos toques («Los que faltan ›» y después el sticker). Cabe en «máximo tres hojas en cadena». Bajo.
**No se pierde:** el sticker que cae se ve (cae en el tablero), la matemática, el historial.

---

## 4. Elegir camino (paso 4)

Común a las tres: (a) **empate → no preguntar.** Hoy con `tie` la app pregunta igual («Elegí cualquiera», `wz_rec_equal`, con «base»). Saltarlo no cambia ninguna cuenta: `tie` exige mismo orden y diferencia < ₡1, así que el resultado es idéntico por definición. Bien. (b) **Una deuda → se salta** (ya es así, 6g). (c) Sacar «Bola de nieve»/«Avalancha»: ver 1.5. (d) **6e7 A (qué arranca seleccionado): ver 1.4; las tres lo omiten.** (e) Los cuatro estados de la recomendación en el código (línea 1685): `wz_rec_aval`, `wz_rec_equal`, `wz_rec_snow_cheaper` (la más pequeña **también es más barata**, pasa por el orden de los rollovers), `wz_rec_snow_tiny` (diferencia < 1 hora), `wz_rec_snow`. Las maquetas cubren dos.

### Camino A · «La app elige; cambiás después»
**Se pierde:**
- **6g** («Paso 4, el método, con los números del usuario») y la cuenta de pasos: 4 claves `wzN_eb` × 2 idiomas, más lo que diga «4 pasos» en el recorrido y en la bienvenida de Armá tu plan (no lo conté; hay que grep).
- **6e8 A, punto 25 (pedido de Wilmer, v7.29):** «Ahí su pago de {min} se suma al de {next}» con el nombre de la deuda que sigue. La frase nueva («Cuando quede en cero, lo que le pagabas pasa a la siguiente») **quita el monto y el nombre**. Y en la versión avalancha quita «en N meses». Es lo que Wilmer pidió con nombre y apellido hace dos días; hay que decirle que se va.
- **La persona no sabe que había decisión.** Para la hija (ya hace bola de nieve, la app le sugiere bola de nieve) calza. Para quien la app pone la tarjeta al 36 % primero y quería su bola de nieve, la salida es un enlace subrayado que **no dice qué cuesta** elegirlo, y a 320 queda a 2,2 pantallas (hija). Doña: «con miedo, no lo toco».
- Evidencia: la de opciones por defecto es de pensiones y tarjetas (la propuesta lo advierte). No hay dato de bola de nieve contra avalancha por defecto.
**No se pierde:** ninguna cuenta (usa `recA` y `wiz.method` que ya existen); el resultado sigue saliendo de `simulate`; «Prefiero…» recalcula ahí mismo (el mismo `monthSplit`).
**¿Resuelve lo de ella?** A ella nunca le salió. Resuelve la demo y a la hija. Y **elimina** la pantalla que Wilmer quiere eliminar: es la única que lo hace literal.

### Camino B · «Una pregunta, dos botones»
**Se pierde:**
- «Primera en caer», «Terminás todo en» e «Intereses» por opción (6g las exige). Se queda un número por opción. Quien compara pierde «cuándo termino» (puede diferir meses entre caminos). Es el recorte más honesto (r4: no esconde la razón), pero cuesta 6g.
- **6e7 A** (ver 1.4): «sugerido = seleccionado» le cambia el camino a quien revisa su plan. **Este es el hueco que sí toca plata**, en B y en C.
- Sigue siendo «elegí vos» (Doña: «sensación de examen»). Si la meta es intuitivo para ella, B no la alcanza; para la hija, sí.
- «Pagás ₡404,354 menos de intereses: unas 58 horas de trabajo»: dos números para una idea (hija) y «trabajo» (Doña). Con uno alcanza. La regla de 40 horas dicha (6e7) ya no se dice; queda en «¿Cómo funciona esto?».
- Falta cubrir `wz_rec_snow_cheaper` y `_tiny`.
**No se pierde:** nada del motor; los dos cuadros siguen siendo radio (6e7: Espacio/Enter). A 320 cabe casi todo.

### Camino C · «Te sugiero… ¿dale?»
**Se pierde:**
- **La comparación.** El enlace de la otra opción no trae número. Para quien no sabe lo que quiere, no hay con qué comparar (hija lo dice; Doña no lo necesita). r4 4.2: si la razón de la otra es algo que «pocos necesitan», está bien esconderla; no hay dato de cuántos.
- **«Te ahorra ₡404,354»** sin «comparado con empezar por la más pequeña» puede leerse como ahorro absoluto. Confianza en el número: si después Deudas dice otra cosa, cae (Dietvorst, r4 4.4).
- **`wz_rec_snow_cheaper`**: cuando la más pequeña es también la más barata, el texto propuesto («Empezar por la que cobra más intereses ahorraría solo ₡X») **diría algo falso** (ahorraría negativo). Hay que escribir ese caso y el `_tiny`.
- **6e7 A** (ver 1.4).
- «Dale, por esa»: voseo tico; a Doña «Sí, por esa». Bajo.
- Título con nombre largo a 320: tres líneas (hija).
**No se pierde:** nada del motor. Cabe en una pantalla a 320 y 430, día y noche (vi la de noche: contraste bien).
**¿Resuelve lo de ella?** Para la demo y la hija, sí: un botón, un sí. Es la que más calza con «intuitivo» sin eliminar la decisión.

---

## 5. Estados raros (r6), por variante

| Estado | Hoy A / B / C | Progreso A / B / C | Camino A / B / C |
|---|---|---|---|
| **Sin deudas** | «Todo pagado · ₡0» (hoy ya es engañoso). C: es lo único en pantalla. | «0 h», «Faltan 8 para «Una jornada completa»». C: tablero con 0–2 stickers y `stk_empty` falso. | `wz_nothing` (existe). Sin cambio. |
| **Todo pagado** | `focus_done`. C: tarjeta y lista dicen lo mismo. A/B: «1,268 h» → «0 h · 137 ya en casa» bien. | A: «100 %» en la puerta. C: se pierde el «100 % del camino». | No aplica. |
| **8 deudas** | A/B: Hoy deja de crecer (la lista está a un toque): de 5,8 pantallas a 320 (r6) a ~1,7. C: lista de 8 a la vista, > 1 pantalla a 320. | Sin cambio. | B: dos cuadros, igual. C: título con nombre largo. |
| **Nombres largos** | A/B: bajo el número grande, bien. C: «Présta / mo». | B: filas de pagos a dos líneas. | C: tres líneas en el título. |
| **2 años de uso** | Igual (Hoy no crece hoy tampoco). | **Las tres lo resuelven** (hoy 12–15 pantallas). | No aplica. |
| **No alcanza / no cubre lo básico** | A/B: la fila «Te quedan…» necesita las versiones «No alcanza por…» y «Agregá tus gastos básicos» (no están en la maqueta). C: no lo muestra. | Sin cambio. | `wz_plan_bad` sigue. A: sin paso 4, el resultado es donde se avisa; bien. |
| **Sin salario (renta)** | «Horas de tu trabajo» sigue sin referencia (nombres). B lo pone de primero. | C: «semana de trabajo» de primero. | La regla de 40 h se apoya en `hourly()`; con salario 0 nunca sugiere avalancha (ya hoy). |

---

## 6. Qué no pierde nada

- **La puerta única**: nada, salvo aprobación de §6 y el contraste 5,8:1 en la tarjeta azul. Es lo mejor del frente y sirve aunque no se elija ninguna variante.
- **Empate → no preguntar**: nada. Idéntico por definición.
- **Fechas en palabras** en el historial (Progreso B): nada; arregla algo que r4 y r6 midieron («2026-09-15»).
- **«Tus próximos pasos» solo cuando falta algo**: 6f ya lo hace (desaparece sin pendientes); lo que cambia es 3 → 1 y la barra.
- **Progreso B** es la que menos pierde de las de Progreso (recorta sin esconder); su costo es que sigue apretada a 320 y le falta la regla de «los que siguen».
- **Hoy A** es la que menos pierde de las de Hoy: cumple §1, mantiene los tres datos, y lo que esconde (lista, plata extra) queda con puerta grande. Su costo real es 6e3, 6f y el carrete chico.

---

## 7. Lo que le diría a Wilmer en una línea por pantalla

- **Hoy:** A no pierde producto; C pierde §1, 6h y la pata de Tu plata, pero es la que a ella le calza. Si querés C, hay que decidir antes dónde vive «Me cayó plata extra» (hoy solo está ahí) y aceptar que Hoy deja de mostrar horas.
- **Progreso:** A esconde el sticker que cae; C elimina el capital pagado y usa un texto muerto y falso; B necesita una regla que no existe. Ninguna está lista para spec sin esas tres decisiones.
- **Camino:** A elimina la pantalla (lo que pediste), pero quita la frase con monto y nombre que pediste en v7.29 y cambia 6g. C es el punto medio. Las tres tienen que decir qué pasa al **revisar** un plan ya armado (6e7 A), porque ahí sí cambia qué camino queda guardado.
- Y para ser justos con lo que le pasó a ella: **el paso 4 no le sale con sus datos; Hoy y Progreso sí**. Lo que abrumó en la demo fue el ejemplo.

---

## Cómo llegué aquí

- **Supuse** que «se pierde» incluye lo que contradice el spec aunque sea a propósito: el spec es la fuente de verdad y Wilmer tiene que ver qué frase suya se va (6e3 fecha, 6f tres pasos, 6e8 A punto 25, 6e7 A selección, 6g, 6h, §1). Donde la propuesta ya lo listaba, lo confirmé con la sección; donde no (6e7 A, 6e8 A 25, `stk_empty`, «plata extra» en Deudas), lo agregué.
- **Pesé más** lo verificado en el código (grep en `index.html`: `data-action="extra"` solo en Hoy; `stk_empty` sin uso; `tie`/`recA` en la línea 1682; `monthPayments` por día de vencimiento; tokens y contraste calculados) que lo que dicen las personas simuladas, que son el mismo modelo. De las personas tomé solo lo que vi en las capturas (Hoy B a 320 sin botón; Progreso A a 320 sin nada tocable).
- **Dudas:** (1) no medí el alto real instalado en el Pro Max; si es menor a 932, las «1,0 pantallas» de las maquetas cortan algo, y eso pesa contra todas por igual. (2) No sé cuántas veces se da `wz_rec_snow_cheaper` con datos reales; lo marqué porque el texto de C sería falso ahí, no porque sea frecuente. (3) Lo del sticker que cae en una hoja (Progreso A) es razonamiento sobre 6h, no una prueba: habría que ver si `checkAchievements` dispara la caída dentro de una hoja. (4) No conté cuántos textos dicen «4 pasos» fuera de `wzN_eb`.
- **Sesgos:** soy el mismo modelo que escribió la propuesta, las dos pruebas y buena parte de los textos de la app. Eso empuja a dos cosas: a defender los textos actuales (por eso puse primero lo que contradice el spec y no lo que «me gusta») y a encontrar problemas en todo (soy el crítico). Para compensar, la sección 6 dice explícito qué no pierde nada. No elegí por Wilmer.
