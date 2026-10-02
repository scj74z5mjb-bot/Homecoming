# P9 · Sofía, 26, asistente administrativa en Cartago

Gana ₡700,000. Debe ₡1,8 M en tres tarjetas y paga los mínimos. Usé un teléfono de 390×844 a 2× con el contexto en en-US y el reloj fijo el 2026-10-15 a las 10:00 -06:00. Usé el prototipo `.claude/worktrees/union/app/index.html` y no leí el código antes de terminar.

Archivos de esta carpeta:
- `pasos.py`: el servidor que mantiene el navegador abierto y cada paso en el orden en que lo ejecuté.
- `toques.log`: cada toque y cada gesto, con su tarea y si se perdió.
- `NN-*.png`: las capturas.

La consola no mostró ningún error.

**Cómo conté.** Cuento como «toque» un tap. Los deslizamientos van aparte como «gestos». Algunos gestos y toques fallaron por culpa de mi script (un tap fuera de pantalla, o mi primer deslizamiento sintético, que no movía la página). Esos los saqué del log y no los cuento.

## Tabla

| Tarea | Logrado | Toques | Perdidos | Dónde buscó primero | Palabras que trabaron |
|---|---|---|---|---|---|
| T0 Primer uso | sí | 8 | 0 | Botón «Empezar» | «Lo que te llega» (¿bruto o neto?), «tasa de 20 %» |
| T1 Recorrido | sí | 7 | 1 | «Siguiente» | — |
| T2 Hoy sin tocar | a medias | 1 | 0 | Tarjeta «Tu próximo pago» | La píldora «Más abajo» tapa «Todas mis deudas / Toca pagar el 15» |
| T3 Ya pagué | sí | 2 | 0 | Botón «Ya pagué» | «Intereses incluidos», «Pólizas y cargos incluidos» |
| T4 ₡50,000 extra | sí | 3 | 0 | «¿Te cayó plata extra?» en Hoy | «Para un pago extra que ya hiciste» |
| T5 Armá tu plan | a medias | 27 (+18 gestos) | 1 | «Tus próximos pasos 01» en Hoy | «la que cobra más intereses», «Debés ₡90,000 en una tarjeta… y ₡800,000 en un préstamo», «Este mes pagás ₡130,000» |
| T6 Cuota y mínimo | a medias | 1 (+4 gestos) | 1 | La hoja de la deuda BAC | «Tu cuota» (en Deudas, antes del plan, para tarjetas) |
| T7 Compra a cuotas | sí | 7 (+9 gestos) | 0 | «+ Agregar una deuda» | «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte» |
| T8 Día de pago e idioma | sí | 6 (+3 gestos) | 0 | Engranaje | No puedo poner dos días de quincena |
| T9 Dibujito y moneda | sí | 5 (+gestos dentro de Ajustes) | 0 | Engranaje → Más | ¢ en vez de ₡ |
| T10 Progreso | sí | 3 (+2 gestos) | 0 | Tarrito | «Cuánto del camino llevás 5%»: el monto sale solo después de tocarlo |
| T11 Deslizar y resalte | sí | 7 (+19 gestos) | 2 | — | — |

## Por tarea

**T0 · Primer uso.** El contexto estaba en en-US, pero la app salió en **español**. Arriba a la derecha hay un botón «English» bien visible. Sofía es tica, así que no lo toca: el español le sirve.

La bienvenida tiene tres pasos:
- Deuda: ₡1,800,000.
- Pago al mes: ₡65,000.
- Lo que te llega: ₡700,000.

En el paso del ingreso, «Si te pagan por quincena, sumá las dos» calza con su vida. Lo que no dice es si va el bruto o el neto: ella puso el bruto. El campo muestra «1800000» sin separadores mientras escribe.

El resultado fue **445 h**: «₡1,800,000, a ₡4,046 la hora de trabajo». Lo entendió como «horas de trabajo que debo». La cuenta da: 1,800,000 ÷ 4,046 = 444,9.

Hay un detalle que se le escapa: «una tasa de 20 % al año». Sus tarjetas cobran más del 30 %, pero ella no lo sabe.

> «445 horas… o sea, casi tres meses trabajando nada más para eso. Diay.»

**T1 · El recorrido.** Vio «Saltar» y «Siguiente» grandes y parejos.

A media guía tocó la pestaña Deudas y **no pasó nada visible**: la capa del recorrido se come el toque. En el paso 4, la que se resalta es justo la pestaña Deudas. Tocarla sí funciona: la lleva a Deudas y arranca solo el consejo «Tu plan» (1 de 2).

> «Toqué Deudas y no me hizo caso, entonces le di Siguiente.»

**T2 · Hoy, sin tocar nada.** Arriba ve:
- ₡65,000 en grande.
- Debajo, «Todas mis deudas» y «Toca pagar el 15».

Pero la píldora «Más abajo» queda encima de esas dos líneas y tapa la deuda y la fecha (captura 16). Por eso sabe que la pantalla sigue hacia abajo, pero a costa de no leer bien a qué deuda va el pago y para cuándo. Antes de la píldora hay además un recuadro grande que pregunta «¿Cómo te gustaría que te llame?».

> «₡65,000, eso sí lo veo. ¿Para cuándo? Algo dice abajo del botoncito ese.»

**T3 · Ya pagué.** La hoja ya trae los ₡65,000 y la fecha de hoy. La fecha sale como 10/15/2026, en formato gringo por el locale. Debajo dice: «Bajan ₡65,000 de Todas mis deudas. Eso son 16 horas a casa.»

Los campos «Intereses incluidos» y «Pólizas…» los dejó en 0, aunque en un pago mínimo casi todo es interés.

La app confirmó con «Todo lo de este mes está pagado · Nada más que hacer hasta que te paguen el 30» y con el aviso «Logro nuevo: Primer pago anotado». Ella nunca dijo cuál es su día de pago, y la app supuso el 30.

En la captura 18, tomada a los 0,6 s, la tarjeta «Tu deuda, en horas» queda pintada **encima de la barra de pestañas**, como un fallo de la transición.

> «Listo, me dice que ya está pagado el mes. Y me gané un logro.»

**T4 · ₡50,000 de un trabajo extra.** Buscó primero en Hoy y lo encontró rápido: «¿Te cayó plata extra?». La hoja dice «Para un pago extra que ya hiciste». Sofía todavía no había pagado nada, solo le cayó la plata, así que dudó. Igual lo anotó. Solo se lo confirmó el aviso «Logro nuevo: Primer pago extra», porque las horas (416 h) quedaron fuera de la pantalla.

> «¿Que ya hice? Yo apenas lo recibí… bueno, lo voy a meter a la tarjeta.»

**T5 · Armá tu plan.** Anotó tres tarjetas, todas con «No la sé» (36,48 %):

| Tarjeta | Saldo | Mínimo | Día |
|---|---|---|---|
| BAC | ₡850,000 | ₡30,000 | 15 |
| BCR | ₡600,000 | ₡22,000 | 30 |
| Gollo | ₡350,000 | ₡13,000 | 5 |

En «¿Cuánto más podés pagar?» tocó «Nada por ahora». El ahorro lo dejó vacío.

En el paso 4 la app dijo: **«Te sugiero empezar por Tarjeta Gollo. Es la más pequeña y también la que cobra más intereses.»** Eso es falso con sus datos: las tres tienen la misma tasa supuesta. En Deudas sale la misma idea: «la más pequeña también es la más cara».

La hoja «¿Cuál me conviene?» usa un ejemplo que no es el de ella: «**Debés** ₡90,000 en una tarjeta al 36 % y ₡800,000 en un préstamo al 12 %». Ella no tiene ningún préstamo.

**Elegir la otra:** en el paso 4 no hay forma de hacerlo. Solo existen «Dale, por esa» y «¿Cuál me conviene?». Deslicé buscando otra opción y no había nada. Después, en Deudas, «Cuál va primero» deja escoger el orden, no una deuda en particular.

**Lo más grave de esta tarea** es cómo se juntan los pagos viejos con las deudas nuevas:
- Los ₡65,000 y los ₡50,000 que anotó contra «Todas mis deudas» siguen apareciendo en «Cuánto va a cada deuda este mes» como una cuarta fila fantasma: «Todas mis deudas · pagado el 15 · ₡65,000».
- La app dice entonces **«Este mes pagás ₡130,000»**, el doble de lo que paga de verdad.
- Ese pago de ₡65,000 *eran* los mínimos de las tres tarjetas, pero ahora BAC (que vence el 15, hoy) vuelve a aparecer como pendiente.

> «Me dice Gollo porque es la más cara… ¿cómo sabe, si yo puse que no sé la tasa? Y ¿₡130,000? Yo pago 65.»

**T6 · Cuota y mínimo.** Solo lo dice el paso 1 de Armá tu plan: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» Abajo agrega «Lo menos que el banco te pide pagar este mes».

Ni en la hoja de cada deuda ni en Deudas lo vuelve a explicar. Antes de armar el plan, Deudas llamaba «Tu cuota» a los ₡65,000 de sus tarjetas, y eso confunde. La hoja de BAC además dice «cambiala en Deudas» cuando ella ya está en Deudas.

Para cerrar la hoja, primero deslizó sobre el fondo gris y no pasó nada. Desde la rayita sí cerró.

> «Mínimo es lo menos que me cobran, cuota es de un préstamo… creo. Eso lo leí al principio, después ya no lo vi.»

**T7 · Compra a cuotas.** Fue a «+ Agregar una deuda», escogió «Compra a cuotas» y llenó «Tele». Las tres cajas se entienden:
- ¿Cuánto pagás al mes? ₡20,000.
- ¿Cuántas cuotas faltan, contando la de este mes? 10.
- ¿Qué día te la cobran? 30.

Abajo aparece al momento: «Te faltan ₡200,000. Termina en julio de 2027.» Muy claro.

Después aparece en Deudas, en «TUS CUOTAS · ₡20,000 AL MES», y en «Cuánto va a cada deuda este mes» como «cuota». Hoy suma «Más ₡200,000 en compras a cuotas, sin intereses: no entran en estas horas».

La frase «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte» la frenó: no sabe si su tele a tasa cero con BAC ya viene incluida.

> «Ah, qué tuanis, me dice cuándo termino de pagar la tele.»

**T8 · Día de pago e idioma.** Encontró el engranaje arriba, pero el encabezado no se queda fijo: tuvo que subir toda la pantalla de Deudas. Cambió «Día de pago» de 30 a 15 y tocó «Guardar». Al volver estaba en 15.

A ella le pagan por quincena (15 y 30) y solo cabe un día. Pasó a «English» y volvió a «Español» sin problema, y la hoja se tradujo al instante.

> «Me pagan el 15 y el 30, ¿cuál pongo?»

**T9 · El dibujito de «Tu plata».** Es una **bolsita de plata con un ¢**. Ella lo leyó como «la bolsita de la plata». El símbolo es el de centavo (¢), no el de colón (₡), pero no lo notó.

En Ajustes → «Más» (que está al final de la hoja) cambió a **$**. El dibujito pasó a una bolsita con **$** (capturas 47 y 51), y todos los montos cambiaron a $. Al lado sale «Solo cambia el símbolo. No se convierte nada.»

Después volvió a ₡.

> «Es una bolsa de plata. Cuando puse dólares, la bolsita también cambió.»

**T10 · Progreso.** Lo que encontró:
- **Horas de vuelta:** 28 h a casa.
- **Próximo sticker:** «Una semana de trabajo» (No. 16), con 28 de 40 h y «Faltan 12 h». También «Cinco pagos extra», 1 de 5.
- **Cuánto ha pagado:** la pantalla solo dice «5%». Tocándolo aparece «₡115,000 pagados de ₡2,115,000 · 5% pagado».

Además, el consejo del tarrito salió solo y tapaba el número 28 h.

> «28 horas, y me falta poquito para el sticker de la semana. Pagado… 5 %, ¿5 % de qué? Ah, ya, ₡115 mil.»

**T11 · Deslizar durante el recorrido y los consejos.** Durante la guía de Hoy (pasos 1 a 4) y el consejo «Tu plan» de Deudas deslicé con eventos táctiles reales, hacia abajo y hacia arriba. **La página no se mueve nada**: scrollY se quedó fijo en todos los casos. No hubo saltos raros ni nada que se tapara después. El bloqueo es limpio.

Lo que sí se tapa desde el inicio:
- En el paso 2, el monto del pago queda fuera de la pantalla, arriba del botón «Ya pagué» resaltado.
- En «Tu plan», la burbuja corta la línea «Primero Tarjeta Gollo…».
- En el paso 3, debajo queda un gran espacio gris vacío.

Al volver a ver la guía de Hoy con «¿Cómo funciona esta pantalla?», el consejo de Deudas **salió otra vez solo** al entrar a la pestaña. Intenté deslizar y no se movía: cuento 2 gestos perdidos.

**El número del pago al mes en el consejo «Tu plan»** es ₡85,000. Las cuatro formas, con localStorage y el consejo abierto otra vez (capturas 61-A…D y 62):
- **A:** raya azul debajo del monto. Es la de por defecto.
- **B:** fondo durazno detrás del monto.
- **C:** en mis cuadros a 0 s y a 1 s no se ve ningún resalte. Probablemente es un pulso animado que no capturé.
- **D:** etiqueta azul «Esto pagás al mes» con una flechita hacia el monto.

Sin leer, entiende **D**, porque te dice qué es el número. A y B solo marcan que ese número importa, sin decir por qué. C no la vio.

> «La de la etiquetita: ahí me dice "esto pagás al mes", no tengo que adivinar.»

## Lo mejor
Las hojas se explican solas con un número vivo: «Bajan ₡65,000… son 16 horas a casa» y «Te faltan ₡200,000. Termina en julio de 2027». Ya pagué y plata extra salen con poquísimos toques.

## Lo peor
Hay dos fallos de lógica que le hacen perder la confianza:
1. Después de Armá tu plan, los pagos que anotó contra el total de la bienvenida quedan como una deuda fantasma y la app le dice que este mes paga ₡130,000.
2. Con las tres tasas en «No la sé», la app asegura que Gollo «es la que cobra más intereses».

Además, la píldora «Más abajo» tapa justo la deuda y la fecha del próximo pago.

## Calificación
Intuitivo: 4/5. ¿La usaría? Quizá. Le gusta el tono y lo de las horas, pero el ₡130,000 la haría dudar de los números.

## Fuera del personaje

**Qué es suposición del modelo:**
- Los números de Sofía: los mínimos, el reparto entre BAC, BCR y Gollo, el día de pago, que haya puesto el bruto y que no supiera ninguna tasa.
- Sus reacciones y citas, y cuánto lee.
- Que no tocara «English» ni la caja del nombre.
- La lectura del dibujito: yo leí ¢ en la captura; ella quizá ni lo mire.

**Qué vi que una persona real probablemente no vería:**
- La captura a 0,6 s donde la tarjeta queda sobre la barra de pestañas.
- La cuenta exacta (₡115,000 de ₡2,115,000).
- Que scrollY no cambia durante la guía.
- Que la tasa es igual en las tres deudas y por eso «la más cara» es falsa.

**Qué puede ver una persona real y yo no:**
- El teclado de iOS tapando campos en Armá tu plan.
- El desplazamiento real en iPhone (aquí usé eventos táctiles de CDP).
- Si la forma C del resalte se nota en movimiento.
- Si el toque sobre la capa del recorrido da alguna señal: «tour-nudge» probablemente sacude la burbuja, pero mi captura a 1,5 s ya no lo muestra.

**Cuidado al leer los conteos de gestos:**
- En T5, T7 y T9 incluyen deslizamientos de mi función para llevar cada campo a la vista, así que están inflados.
- Los primeros deslizamientos con `synthesizeScrollGesture` no movían la página en ningún caso. Por eso las conclusiones de T11 vienen solo de la segunda prueba, con eventos táctiles que sí desplazan la página fuera de la guía.
