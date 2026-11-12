# Borrador del spec · El tour enseña el deslizar de «Ya pagué»

21 oct 2026, hilo de App. Base: `proto/v770` @ d4dcacb (v7.70). **Borrador: no entra al spec ni al código hasta el sí de Wilmer** (regla 1).

## Lo que pediste hoy

Wilmer, 21 oct, 08:41:30Z (2:41 a. m. hora de Costa Rica), dictado por voz:

> «También necesito que revisemos y agreguemos en el tour, agreguemos la explicación del ya pagué, porque no se entiende. Entonces necesito que el usuario entienda que ese feature está ahí y se lo podemos mostrar por medio de la animación en la que se ve el botoncito y que deslice y le dé ya pagué y se vea cuando colapsa. Y ya después de eso vuelve a su estado original. Aunque a fin, para que el usuario entienda cómo funciona. Entonces, eso sería.»

## Ojo: esto cambia lo que decidiste el 17 oct

- **17 oct, 23:34:26Z (5:34 p. m. CR), hilo de App, P2:** «deslizar, no lo metamos en el tour y sí dejémoslo en la aplicación, pero no lo metamos». Con eso se construyó en la v7.64 una **pista en el lugar**, fuera del tour.
- **Hoy (21 oct, 08:41:30Z):** «agreguemos en el tour… la explicación del ya pagué».

Manda lo de hoy, porque es lo último que pediste. Pero es lo contrario de P2. Antes, en la tanda v7.64 (respuesta 7, 17 oct, 4:16 p. m. CR), habías pedido lo mismo que hoy: «quiero que incluyamos en el tutorial o en el tour». Las dos investigaciones de ese día (`/mnt/project-files/app/tour-investigacion/recomendacion.md`) recomendaron no meterlo en el tour de Hoy, sino en el lugar.

## Lo que hay hoy en la v7.70

- **El deslizar existe solo en la lista de Deudas** (6m.4 e). Deudas arranca en carrusel. La lista sale con «Ver todas en lista ›», y esa fila solo aparece con dos deudas o más. Con una sola deuda no hay lista, así que tampoco hay deslizar.
- **La pista P2 ya está construida** (v7.64: `swHintDue`, `.sw-hint`, `sw_hint`). Sale solo en la lista, al día siguiente de los consejos de Deudas: la fila se corre 44 px y vuelve, con «Deslizá una deuda para anotar su pago.» y «Listo». Como la lista hay que abrirla a mano, **la mayoría nunca la va a ver**. Puede ser por eso que «no se entiende».
- **Los recorridos:**
  - el de Hoy tiene 4 tarjetas, y la 2 («Cuando pagués, tocá aquí») ya ilumina «Ya pagué» en Hoy con el círculo gris;
  - los consejos de Deudas son 2 («Tu plan» y «A cuál le toca primero», o «Probá sin miedo» con una sola deuda);
  - «¿Cómo funciona esta pantalla?» y «Ver el recorrido otra vez» los vuelven a mostrar.
- **Al volver a Deudas desde otra pestaña, vuelve el carrusel.** Comprobado en Chromium con la v7.70.

## Lo que propongo

### 1 · En qué tour y en qué paso (pregunta 1)

- **1A (recomendada): tercer consejo de Deudas**, después de «Tu plan» y «A cuál le toca primero» (o «Probá sin miedo»). Sale la primera vez que abrís Deudas y con «¿Cómo funciona esta pantalla?». Pros:
  - enseña el gesto donde se usa;
  - el tour de Hoy se queda con 4 tarjetas (las investigaciones ya pedían no alargarlo);
  - la persona ya está en Deudas.
- **1B: un paso nuevo en el tour de Hoy**, después del 2 («Cuando pagués, tocá aquí»), y Hoy pasa a 5 tarjetas. El deslizar no existe en Hoy. Habría que dibujar una fila de mentira dentro de la tarjeta y explicar que se hace en otra pestaña. Además alarga lo primero que ve todo el mundo.
- **1C: las dos.**

### 2 · Qué se ve (con 1A)

Paso «3 de 3». Ilumina la lista de «Tus deudas». La demostración corre en la **primera fila con pago pendiente**, que es la fila de verdad. Es solo animación: no hace clic, no abre hojas y no anota nada.

| Momento | Qué pasa |
|---|---|
| 0 – 0,5 s | La fila quieta, mientras aparece la tarjeta. |
| 0,5 – 0,8 s | Aparece el círculo gris sobre la fila: el dedo. Es el mismo círculo del paso 2 de Hoy (círculo A, 6l T5). |
| 0,8 – 1,7 s | La fila se corre a la izquierda lo que mide «Ya pagué» (112 px). El círculo la arrastra y aparece «Ya pagué» en albaricoque. |
| 1,7 – 2,3 s | El círculo va a «Ya pagué» y lo «toca»: se achica y el botón se oscurece un instante. |
| 2,5 – 3,2 s | La fila vuelve y se cierra sobre el botón. Esto es lo que leo como «se vea cuando colapsa». |
| 3,7 s | Todo queda como estaba. |

- **Duración:** 3,7 s en total (0,5 de espera y 3,2 de movimiento).
- **Cuántas veces:** una vez cada vez que se abre el paso, sin repetirse sola (Apple pide no repetir animaciones en bucle).
- **Si la persona toca la fila durante la demo,** la demo se corta y el deslizar funciona de verdad.

### 3 · El texto (pregunta 3)

| Clave | Español | Inglés |
|---|---|---|
| `ct_debts3_t` | Atajo para «Ya pagué» | Shortcut for “I paid” |
| `ct_debts3_b` | En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing. |

Alternativa para el título, si «Atajo» suena raro: «Otra forma de anotar un pago» / «Another way to record a payment». Usa «anotar», la palabra que ya usa la app, pero es más larga. «Deslizar solo no anota nada» está porque la investigación B encontró que la gente teme borrar algo al deslizar a la izquierda. Es una frase entera del diccionario, sin pedazos pegados (regla 7). El inglés lo revisa Marco al final, como los demás textos.

### 4 · La demostración es de mentira

- No hace clic, no abre la hoja «Ya pagué» y no escribe en los datos.
- Lo único que se guarda es lo de siempre del recorrido: los consejos vistos (`S.tips`) y el paso donde quedó (`S.tourStep`).
- Al terminar, la fila vuelve a su estado original: sin la clase de la demo, sin el círculo y cerrada.
- El «Ya pagué» de verdad sigue funcionando durante el paso. Si la persona lo toca, se abre la hoja de siempre, igual que en el paso 2 de Hoy, y el pago solo se anota si la persona lo guarda.
- La prueba compara los datos guardados (deudas, pagos, ahorro, pago al mes, camino, salario, lo básico, gastos del año, día de pago) antes del paso y después de «Listo»: tienen que ser iguales.

### 5 · Reducir movimiento y lector de pantalla

- **Con «reducir movimiento»:** la fila sale abierta y quieta, con «Ya pagué» a la vista y el círculo quieto encima. No se mueve ni se cierra sola. Al terminar el recorrido queda cerrada. Es lo mismo que decía P2 para la pista.
- **Con lector de pantalla:**
  - se lee la tarjeta (título y texto; la tarjeta ya es `aria-live`);
  - la fila y el círculo de la demo están escondidos para el lector (`aria-hidden`), y «Ya pagué» de la fila ya lo estaba desde la v7.64;
  - una página web no puede saber si VoiceOver está prendido, así que la demo corre igual, pero el lector no la anuncia;
  - con VoiceOver, «Ya pagué» está en Hoy y en «Pagos de este mes», fila por fila. El gesto es un atajo, nunca la única forma (6m.4 e).
  - **No comprobado con VoiceOver.**

### 6 · Cuando no hay un pago pendiente

- **El paso no sale** y Deudas queda con sus 2 consejos de hoy. Pasa en tres casos:
  - todo lo de este mes ya está pagado;
  - hay una sola deuda: no hay lista, así que no hay deslizar;
  - lo único pendiente son compras a cuotas agrupadas en «Tus cuotas ›».
- **No hay demo con una fila inventada:** enseñaría algo que la persona no puede probar en ese momento.
- **Si los consejos de Deudas salieron en un mes ya pagado,** el paso sale después con «¿Cómo funciona esta pantalla?» o «Ver el recorrido otra vez», siempre que haya algo pendiente. Lo decide quien construye; lo podés corregir.

### 7 · Carrusel o lista (pregunta 2)

El deslizar solo funciona en la lista, y Deudas arranca en carrusel.

- **2A (recomendada):**
  - durante el paso 3, «Tus deudas» se muestra en lista, así se ve la fila de verdad;
  - al terminar el recorrido, vuelve el carrusel. Es lo que pediste: «vuelve a su estado original»;
  - por eso el texto dice «En la lista».
- **2B:** al terminar se queda en lista, para que la persona pruebe ahí mismo. Vuelve el carrusel al salir de Deudas (eso ya pasa hoy).
- **2C:** que también se pueda deslizar en el carrusel. El carrusel ya se mueve de lado con el dedo, así que los dos gestos chocan. Necesita su propio spec. No lo recomiendo.

### 8 · La pista vieja (P2): decidido por quien construye, lo podés corregir

**Se quita.** El paso del tour la reemplaza y no se enseña lo mismo dos veces. En el prototipo queda apagada con `SW_PISTA=false`: el código y `sw_hint` siguen ahí, por si querés volver. Con este cambio deja de aplicar la regla de «no el mismo día de los consejos».

## Cómo se prueba

- **La prueba:** `prueba-typtest.py` en esta carpeta (en el prototipo, `pruebas/tourYP/typtest.py`). Usa los datos de ejemplo de la app, escritos a mano, y reloj fijo: miércoles 21 oct 2026, 10:00 CR.
  - **y1** (440 × 956, español, con movimiento):
    - paso «3 de 3» con el texto de arriba;
    - lista durante el paso;
    - la fila se corre ≥ 100 px y «Ya pagué» se ve;
    - el círculo pasa por encima de «Ya pagué»;
    - la fila vuelve deslizándose, no de golpe;
    - ninguna hoja abierta y los datos iguales;
    - con «Listo» vuelve el carrusel;
    - al día siguiente, en la lista, no sale la pista vieja.
  - **y2:** lo mismo a 320 × 568 en inglés, y además la tarjeta no tapa la fila.
  - **y3:** con «reducir movimiento», la fila sale abierta y quieta, con el círculo, y queda cerrada al terminar.
  - **y4:** con todo pagado y con una deuda, el paso no sale (control: «1 de 2»).
  - **y5:** de noche, «Ya pagué» con contraste ≥ 4,5:1.
- **Falla primero:**
  - con la v7.70 sin cambios fallan y1, y2, y3 e y5 (`ok_hay_paso_3`); y4 pasa, porque es el control;
  - el mutante m1 (la demo toca el «Ya pagué» de verdad) falla en `ok_sin_hoja` y `ok_recorrido_sigue_abierto`;
  - el mutante m2 (la fila vuelve de golpe) falla en `ok_vuelve_deslizando`.
- **Sin esperas fijas para lo nuevo:**
  - todo espera una condición (`wait_for_function`) con un tope de 9 s, y si llega al tope el caso falla;
  - lo que pasa en cada cuadro lo mide un `requestAnimationFrame` dentro de la página;
  - se pide así porque el `tourtest` ya falló una vez por un cuadro medido a los 900 ms.
- **Con el prototipo:**
  - typtest pasa entero con las dos letras (la del contenedor y `letra-angosta.conf`);
  - `v764test` q09, q10, q11, q22, q23, q24, q26 y q27 pasan;
  - `invariantes` pasa (paridad ES/EN 1013 = 1013);
  - `tourtest`: ver «Resultado de tourtest» abajo.
- **Falta (regla 12):**
  - la prueba la escribió el mismo que hizo el prototipo, así que no es independiente. Antes de construir de verdad, otro la escribe desde este borrador;
  - en esta sesión no hubo cómo correr `revisor-entrega` (no había herramienta de agentes);
  - va primero a un enlace de prueba aparte, nunca al tuyo.

### Resultado de tourtest

**No terminó.** Se paró a mano a los ~15 min por el límite de uso, con otras dos corridas de `tourtest` de otras sesiones en la misma máquina, y no imprimió nada. **Falta correrla sola con el prototipo.** Ilumina todos los consejos de Deudas, así que va a medir el paso 3 nuevo: el marco pegado y la tarjeta que no tapa.

## Lo que cambia el prototipo (solo en una copia de trabajo, `prototipo.diff` en esta carpeta)

Archivo `app/index.html`, 30 líneas nuevas y 8 cambiadas. No toca `simulate`, `monthPayments` ni ningún monto.

- **CSS:** `.sw-row.sw-tour` deja ver «Ya pagué» sin transición, y `.sw-tdot` es el círculo gris (46 px, el mismo color que `.tour-tap`).
- **I18N:** `ct_debts3_t` y `ct_debts3_b`, en español y en inglés.
- **`TIPS.debts`:** pasa por `swTour3()`, que agrega el paso 3 solo si `swTourOK()`. Las condiciones son dos deudas o más y una fila de la lista con pago pendiente este mes, las mismas filas que llevan «Ya pagué» escondido.
- **`swTourGo()` / `swTourStop()`:** la demo con Web Animations en la fila, el círculo y el botón. `swTourStop` cancela todo y deja la fila como estaba.
- **`tourStep`:** el paso 3 pone la lista (`dList=true`, `tourDL=true`) y arranca la demo. **`endTour`:** corta la demo y, si el recorrido puso la lista, vuelve el carrusel.
- **`SW_PISTA=false`:** apaga la pista de la v7.64.
- **El deslizar:** un dedo de verdad sobre la fila corta la demo.
- **Sin cambiar:** el caché de `sw.js`. Al construir sube.

## Fotos y video

**La carpeta compartida no respondía** (`Input/output error` en `/mnt/project-files`, 21 oct ~09:10–09:30Z). Por eso las tiras, los acercamientos y los videos quedaron en `fotos/`, en esta carpeta del repo, y los 14 cuadros sueltos en el scratchpad. Falta copiarlos a `/mnt/project-files/app/tour-yapague/` cuando vuelva. Con los datos de ejemplo a 440 × 956, de día y de noche:

- `tira-dia.png` y `tira-noche.png`: 7 cuadros, cada uno con su número y lo que pasa.
- `fila-de-cerca-dia.png` y `fila-de-cerca-noche.png`: la misma fila, de cerca, cuadro por cuadro.
- `cuadros/`: cada cuadro solo.
- `demo-dia.webm` y `demo-noche.webm`: la grabación en tiempo real, desde el paso 1 hasta «Listo».

Las tiras, los acercamientos y los dos videos también están en `fotos/`, en esta carpeta del repo. Los cuadros salen de congelar la misma animación en 7 momentos. El guion es `cuadros-y-video.py`, en esta carpeta.

Lo que vi en los cuadros:

- el círculo tapa parte de «pagué» en los cuadros 4 y 5;
- con la fila abierta no se ve el nombre de la deuda: así funciona el deslizar de verdad;
- el marco empieza en la lista y deja afuera el título «Tus deudas».

## Preguntas para Wilmer

1. **¿Dónde va?**
   - **A (te la recomiendo): tercer consejo de Deudas.**
   - B: un paso nuevo en el tour de Hoy, que pasa a 5.
   - C: las dos.
2. **El deslizar solo existe en la lista. ¿Qué pasa con el carrusel?**
   - **A (te la recomiendo): en el paso se ve la lista y al terminar vuelve el carrusel.**
   - B: se queda en lista para que probés.
   - C: deslizar también en el carrusel (otro spec).
3. **¿Aprobás el texto?** «Atajo para «Ya pagué»» y «En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada.»
   - **A (te la recomiendo): sí.**
   - B: título más llano: «Otra forma de anotar un pago» / «Another way to record a payment» (el cuerpo igual).
   - C: lo cambio como me digás.

## No comprobado

- **En iPhone:** la animación con la letra de Apple, que el círculo se lea como un dedo y que deslizar no dispare «atrás» (6m.4 f, viene de antes). Lo mirás vos en un enlace de prueba aparte.
- **Con VoiceOver.**
- **En Safari:** Web Animations con `fill` y `filter` solo se probaron en Chromium.
- **El inglés:** sin revisión de una persona.

## Cómo llegué aquí

- **Qué supuse:**
  - «el tour» puede ser el de Hoy o los consejos de Deudas. Elegí Deudas porque ahí está el gesto;
  - «colapsa» lo leí como la fila que se cierra sobre el botón después del toque. En la app de verdad, tocar «Ya pagué» abre la hoja, y la demo no la abre;
  - «vuelve a su estado original» lo leí también como volver al carrusel.
- **Qué pesé más:**
  - tus palabras de hoy, que mandan sobre P2;
  - que no se toque ningún dato;
  - que no se enseñe algo que en ese momento no se puede hacer (una deuda o nada pendiente).
- **Dudas:**
  - si 3,7 s es mucho o poco;
  - si el círculo se entiende como un dedo;
  - si «Atajo» se entiende.
- **Sesgo:** las investigaciones del 17 oct empujaban a «en el lugar». Pudo hacerme cuidar de más el tour de Hoy.
- **Skills:**
  - cargué `design:ux-copy` para revisar el texto: de ahí sale la alternativa B del título (clara antes que ingeniosa, la misma palabra «anotar» en toda la app). La parte de conectores y guía de marca no aplicó: no hay ninguno conectado;
  - no cargué `design-skills:interaction-design`. La secuencia sigue lo que ya está aprobado en la app (el círculo A, la curva de los pasos);
  - `artifact-design` no aplica porque no hay página publicada.
