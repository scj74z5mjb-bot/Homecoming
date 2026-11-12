# Crítica «simple como WhatsApp» · propuestas del 5 oct

Lente: tu barbero. No lee instrucciones. Si algo pide pensar, no lo usa.
Leí las 7 propuestas y miré sus maquetas. Comprobé en el código y en Chromium lo que digo como «medido». **Nada está comprobado en iPhone.**

---

## La lista corta

1. **«¿Cuál me conviene?»:** A sí es más simple (de 76 a 45 palabras). Dos retoques: la respuesta primero y la regla sin el monto en colones.
2. **Compra a cuotas:** «Anotala acá solo si no viene en el pago de tu tarjeta», en negrita, está bien. Pero arriba sobran 12 palabras, y los ejemplos («tasa cero, minicuotas, Credix») contradicen la frase.
3. **Tarrito:** el arreglo A está bien. No hace falta pedir imágenes. Es **una** pregunta para vos, no dos.
4. **Ajustes:** blanco a la derecha, sí. «Atrás» sí, pero si borra en silencio lo que escribiste, el usuario tiene que adivinar.
5. **Ajustes a pantalla completa no frena el scroll por sí sola.** Medido: sin el bloqueo, Progreso se corre 618 px detrás y queda corrido al cerrar. Hay que construirla *dentro* de la página, como Armá tu plan, y no encima.
6. **Un solo bloqueo para todo** (recorrido, hojas y Ajustes): el de dejar la página fija («body fijo», el del recorrido). El de Ajustes usa el mismo «no te muevas» que tu iPhone ya ignoró en el recorrido.
7. **Recorrido:** que no viaje con el marco encendido. Que se apague, que la página llegue y que después se ilumine. El puntito blanco a la derecha de «Ya pagué» parece un interruptor.
8. **Recibo repetido:** A es la mejor. Pero tal como está, Hoy y Tu plata siguen viéndose iguales (la misma billetera, el mismo número). Además, «Tu mes» necesita los «−» para que se lea como una resta.
9. **Qué falta:** la línea «poné lo de un mes flojo» **ya existe** en la app. Lo que de verdad le falta al barbero es no tener «día de pago». Antes de todo, una pregunta: ¿cómo le pagan?

---

## 1 · «¿Cuál me conviene?» (textos)

- **¿Más simple o solo distinto?** Más simple. Quita el ejemplo inventado, que era lo largo y lo que se contradecía.
- **Lo que sobra:**
  - el monto «(₡335,260)»: es un número más que hay que entender, y se puede confundir con una deuda;
  - el paréntesis largo «(la que cobra más intereses)».
- **Lo que hay que adivinar:**
  - la hoja se llama «¿Cuál me conviene?», pero la respuesta sale de último;
  - «la más cara» se puede leer como «la que más debo» (hipótesis, no probada con personas). Por eso la definición se queda, solo que más corta.
- **¿La recomendada es la mejor?** A, sí. B repite el paso 4 y C es una forma nueva.
- **Versión más corta que sigue siendo cierta** (45 palabras, igual que A: la ganancia no está en las palabras, sino en el orden y en un número menos):

| | Español | English |
|---|---|---|
| 1 (negrita) | **Tu plan empieza por {name}.** | **Your plan starts with {name}.** |
| 2 | **La más cara primero** (la de más intereses): pagás menos en total. | **Most expensive first** (the most interest): you pay less in total. |
| 3 | **La más pequeña primero:** la ves en cero antes. | **Smallest first:** you see it at zero sooner. |
| 4 | Te sugiero la más cara solo si te ahorra una semana de trabajo o más. | I suggest the most expensive only if it saves you a week of work or more. |
| 4 sin ingreso | Sin lo que te llega al mes, te sugiero la más pequeña. | Without your monthly income, I suggest the smallest. |

- `plan_aval`: la propuesta de textos está bien. «Primero {name}, la que cobra más intereses ({apr} % al año).»

## 2 · Compra a cuotas

- **El hallazgo clave de textos es correcto:** tu «anotala acá» invertía el sentido, y la cuota se contaría dos veces. Que lo hayás leído así prueba que la frase vieja confunde.
- **(a) es la mejor:** «**Anotala acá solo si no viene en el pago de tu tarjeta.**» Tiene un «solo si no», pero el «solo» hace falta. Sin él, nada dice que no la anotés.
- **Lo que sobra:** la mitad de la ayuda de arriba (de 26 palabras a 14). Además, sus ejemplos («tasa cero, minicuotas, Credix») casi siempre vienen *dentro* de la tarjeta. La ayuda te invita a anotar justo lo que la negrita te dice que no.
- **Lo más corto y cierto** (de 42 a 26 palabras):

| | Español | English |
|---|---|---|
| `wz_type_cuo_h` | Pagás lo mismo cada mes hasta que se acaba. Si cobra intereses, es Préstamo. | You pay the same each month until it ends. If it charges interest, it's a Loan. |
| `wz_cuo_note` (negrita) | **Anotala acá solo si no viene en el pago de tu tarjeta.** | **Record it here only if it's not part of your card payment.** |

- **Ojo, más grande que el texto:** si casi todas las compras a cuotas sin interés vienen en la tarjeta, este tipo casi nunca se debería anotar. La foto del estado de cuenta de tu hija lo decide. Si se confirma, lo más simple es que este tipo no exista.

## 3 · Tarrito

- **Más simple:** sí. Un solo tono, y es lo que pediste (lo miré en `antes-despues-tarrito-cerca.png` y en `antes-despues-progreso-noche.png`).
- **Lo que sobra en la propuesta:** el prompt para pedir imágenes nuevas. No arregla esto y te hace pensar en algo que no pediste. Dejalo para después.
- **Para vos, una sola pregunta:** «¿Arreglo los dos tonos de noche, también en el tarrito lleno?» Sí o no.
- Queda un escalón de 1–2 px donde una moneda toca el borde: en pantalla mide menos de 1 px.

## 4 · Ajustes: blanco y «Atrás»

- **Blanco a la derecha:** sí. Que sea una regla para toda la app, «lo que vos escribiste, en blanco», también en las filas de Progreso.
- **«Atrás» bajo «Guardar»:** pedido tuyo y sin texto nuevo. Bien. Pero hay algo que adivinar: si cambiaste el número y tocás «Atrás», se pierde sin avisar. En el iPhone, «Atrás» en Ajustes guarda. El barbero va a creer que guardó.
  - **Recomiendo** que pregunte solo si cambiaste algo: «¿Salir sin guardar?» / «Leave without saving?», con «Salir» y «Seguir» (`sy_go`, que ya existe). Es una línea nueva en ES y EN.
  - **«Cancelar», no.** Es lo habitual en un iPhone, pero aquí en Costa Rica «cancelar» también quiere decir «pagar», y esta es una app de deudas.
- **Lo que sobra:** en la hoja de un dato, el título y el rótulo dicen lo mismo («Lo que te llega al mes» dos veces). Ajustes ya lo vio; hay que quitar el rótulo de la vista.
- **«Atrás» al final de «Más»** queda justo debajo de «Borrar todo» en rojo. Borrar igual pregunta antes, así que pasa, pero conviene medirlo con el dedo.

## 5 · ¿Ajustes en hoja o a pantalla completa?

- **Pantalla completa es más simple:** sí. Es un lugar con título y «‹ Atrás», como WhatsApp.
- **Pero así como está construida, no arregla el scroll.** El prototipo la pone *encima* de la página (`position:fixed`). Como Ajustes cabe entero, el dedo pasa a Progreso, que queda detrás. Medido en Chromium, imitando un teléfono que ignora el bloqueo (`critica/pantalla_sin_guardia.py`):

| | Con el bloqueo | Sin el bloqueo |
|---|---|---|
| Pantalla completa, 440×700 | 0 px | **304 → 618 px**, y queda en 618 al cerrar |
| Hoja, 440×700 | 0 px | 295 → 598 px |

  Ninguna de las dos opciones arregla el scroll sin el bloqueo.
- **La versión más corta y robusta:** Ajustes como pantalla *dentro* de la página, igual que Armá tu plan. Detrás no queda nada que se mueva.

## 6 · Un solo bloqueo (recorrido, hojas y Ajustes)

- **Ajustes propone** `overflow:hidden` en `html` más un `touchmove` con `preventDefault`.
- **El recorrido de hoy usa ese mismo `touchmove`** (`tourLock`), y en tu video del 2:30 la página se movió igual (E03; la causa es una hipótesis). Lo de Ajustes da 0 px en Chromium, pero eso no dice nada de tu iPhone.
- **El recorrido propone dejar la página fija** («body fijo» con `top:-Y`). Así no hay nada que desplazar, obedezca o no el teléfono. Al soltar midió 0 px de brinco.
- **Recomiendo una sola pieza:** congelar y soltar con un contador (el recorrido abre «Ya pagué», y esa hoja no puede soltar la página antes de tiempo), usada por las hojas, el recorrido y la confirmación.
- **Con esto sobra la «versión de diagnóstico»** de videos. Si Progreso no se mueve detrás, el salto al cerrar (E08) probablemente desaparece solo: ya volvía a donde estabas antes de abrir. Si sigue, ahí sí diagnóstico.

## 7 · Recorrido

- **Más simple:** sí. La página quieta y que viaje sola es justo lo que pediste.
- **Lo que todavía confunde:**
  - **El marco viaja encendido.** En `tour/capturas/3-siguiente-1de2.png`, a mitad del viaje el marco abraza «¿Te cayó plata extra?», que no es el paso. Vos dijiste «que se mueva sola… y haga el highlight». La versión más corta y cierta: al tocar «Siguiente», todo oscuro sin marco, la página llega y después se enciende el marco con su tarjeta (fundido de 0,2 s). Es la (b) de videos. Y es menos código: no hay que animar el marco.
  - **El puntito parece un interruptor.** Es un círculo blanco y opaco en la punta derecha de «Ya pagué» (`tour/capturas/2-paso2-puntito.png`), y así se ven los interruptores del iPhone (hipótesis). Mejor un círculo gris translúcido **encima de la palabra**, como «mostrar toques» en las grabaciones. Que deje de latir apenas tocás algo.
- **El texto del paso 2 repite el título** («tocá aquí» y «Tocá «Ya pagué»»). La versión corta de tour quita el porqué. Esta lo deja y es igual de corta:

| | Español | English |
|---|---|---|
| título (igual) | Cuando pagués, tocá aquí | When you pay, tap here |
| cuerpo | La app no ve tu banco: así baja tu deuda aquí. | The app can't see your bank: this is how your debt goes down here. |

- **¿La recomendada (A) es la mejor?** Sí, con los dos cambios de arriba.

## 8 · Recibo repetido

- **¿A es más simple?** Sí. Una sola cuenta y 102 palabras menos.
- **Pero no resuelve del todo «se ve repetido»:** Hoy («Hasta que te paguen · Te quedan ₡41,292») y Tu plata («Lo que te queda · ₡41,292») siguen siendo dos tarjetas con la **misma billetera**. Lo más corto: **quitar la billetera de la tarjeta de Hoy**. Así Hoy es el resumen y Tu plata el detalle. Sin texto nuevo.
- **Lo que hay que adivinar en «Tu mes»:** la entrada y las salidas se ven iguales (`₡1,450,000`, `₡800,000`, `₡520,000`…). Con el recibo afuera, «Tu mes» es la única cuenta. Hacen falta los «−» en las salidas, como tenía el recibo. Sin texto nuevo.
- **Tres nombres para el mismo número:** «Hasta que te paguen», «Te quedan» y «Lo que te queda». Más adelante conviene uno solo.
- **Consejo de cuando no alcanza:** el más corto, y que no mande al banco a quien le prestó un familiar (eso lo encontró «qué falta»):

| Español | English |
|---|---|
| Podés bajar el ahorro o lo de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | You can lower your savings or the extra, or review your essentials. If it still falls short, talk to whoever lent you the money before you fall behind. |

- «El ✓ aparece solo cuando…» (12 palabras) explica la pantalla en vez de ser obvia. Se puede quitar después.

## 9 · Videos (hallazgos)

- **E01** (Hoy se dibuja encima de la hoja): de acuerdo, ya, sin cambio visible.
- **E12:** «Agrega» → «Agregá». «Con tus deudas, empieza por…» se va con el punto 1.
- **E14** (el aviso de logro tapa texto): menor.
- **E15** (fecha en inglés): no es nuestro.
- **E03, E05, E07, E08:** se cubren con el bloqueo único del punto 6. Diagnóstico solo si persisten.

## 10 · Qué falta

- **Error en la lista:** la idea 12 propone «Si te entra distinto cada mes, poné lo de un mes flojo». **Ya está en la app** (`ob_h3note`, `sal_hint`, ES y EN).
- **Lo que de verdad le falta a alguien que cobra por día:** la app supone un salario con «día de pago». Lo dicen «Hasta que te paguen el 24», «Día de pago» en Ajustes y el recorrido («lo que te queda de tu salario hasta tu día de pago»). Primero, preguntale al barbero: ¿le pagan por día, por semana o tiene salario?
- **15 cosas es mucho para decidir.** Las 5 que importan, en orden:
  1. dirección de beta;
  2. «Ya pagué» con el interés del mes (regla 10: hoy la deuda baja de más);
  3. no perder datos (instalar y recordar el respaldo);
  4. botón «Contanos»;
  5. ingreso sin día de pago, si el barbero lo confirma.

  Después, Armá tu plan más corto.

---

## No comprobado

- Nada en iPhone. «Sin el bloqueo» imita un teléfono que lo ignora; no es Safari.
- Que «la más cara» se lea como «la que más debo» y que el puntito parezca un interruptor son hipótesis. Se prueban con 5 personas (el barbero y sus colegas).
- No pasó por `revisor-entrega`: desde aquí no puedo lanzar agentes.
- Skills: revisé la lista; ninguno aplica (es un .md para el workflow, no se publica).

## Archivos

- Esta crítica: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/wilmer-5oct/critica-simple.md`
- Medición de Ajustes: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/wilmer-5oct/critica/pantalla_sin_guardia.py` y `pantalla_sin_guardia.json`

## Cómo llegué aquí

- **Supuse** que el barbero no lee párrafos y que confía en lo que ve (colores, signos, el lugar del botón) más que en lo que lee.
- **Pesé más** lo que obliga a adivinar (un «Atrás» que pierde, una cuenta sin «−», un marco encendido sobre otra tarjeta) que el conteo de palabras.
- **Dudas:**
  - si «cancelar» confunde de verdad en esta app;
  - si el body fijo trae problemas con la barra de Safari (el recorrido ya lo nombra como riesgo).
- **Sesgos:** soy el mismo modelo que escribió las propuestas. Puede que vea lo que yo habría hecho distinto y no lo que el barbero ve.
