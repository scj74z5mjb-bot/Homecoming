# La puerta de la beta y las horas al mes (3 nov 2026)

Para Wil. Pedido de la directora (22:28Z) sobre tu mensaje de las 22:28:00Z. Sale de `docs/PENDIENTES.md` (rama `claude/tablero`), del hilo de App y del spec de `proto/v796`. Tablero no probó nada en el iPhone.

## 1. Qué frena la beta hoy

La puerta está **cerrada con 47 filas abiertas** (`PUERTA_BETA=1 bash tools/pendientes-check.sh`). Las agrupo por quién tiene que hacer lo siguiente. Cada fila sale una sola vez.

### A. Lo tuyo que destraba más (3 cosas)

**A1. Probar la v7.94 en el iPhone, o decir «seguí».** App te lo pidió a las 16:24:39Z, con la lista «probá esto». Es lo que más filas mueve, porque las versiones suben de a una: la siguiente no sube sin tu prueba o tu «seguí» de la anterior (regla del project):

Se cierran con tu prueba de la v7.94:
- **P085** Revisar la app con ai-design-check: menos «cara de AI».
- **P086** Montos que no están centrados («Debés en total» y otros).
- **P087** Maqueta de números con contexto (contra qué comparar).

Después sube la v7.95, y con tu prueba de esa:
- **P088** Dibujos repetidos seguidos en la pila de «Ya pagué»: la regla ya está en la v7.94; los 11 dibujos nuevos van en la v7.95
- **K055** «Un mes de trabajo» con mayúscula a media frase.
- **P014** Captura de los botones de iOS y foto de T4: los pasos nuevos de instalar van en la v7.95, pero la fila cierra con T4, la foto que dejaste pendiente
- **K056** «Tarjeta BAC» en la app nombra un banco real: el ejemplo del campo va en la v7.95 y «Tarjeta» sin marca en la v7.96

Después sube la v7.96:
- **K057** «Pago anotado» tapa el aviso del logro.
- **K058** Etiqueta D del recorrido 5 px más abajo.
- **K059** A 320 px las pestañas tapan «Ya pagué»: elegiste B a las 20:23Z; App ya escribió el spec 6au

**A2. La tarjeta que App te dejó a las 15:43:30Z:** «¿Del 1 al 15 la cajita también toma en cuenta la segunda quincena?» (recomienda A).
- **P083** Hacer la app más sencilla de entender.

**A3. La ronda adversarial grande** (lo que pediste a las 22:28:00Z). Ahora no tenés que contestar nada: la directora te trae la propuesta del tamaño y ahí decidís. Tablero no abrió una fila nueva: es el mismo pedido del 30 oct.
- **P059** Ronda adversarial con agentes (primero 4): la ronda chica de 4 agentes ya se hizo el 2 nov y halló 11 errores reales con unos 1,09 M de tokens; ahora la directora te propone la grande

### B. Lo decidís vos, pero App te tiene que traer la pregunta con foto (12)
- **K001** «No alcanza» falso en la quincena: cambia una regla (N7); App la trae como pregunta
- **K004** Pregunta del gasto del año que sale de más.
- **K005** Leer los textos en inglés antes de la beta: además, decís cómo aprobás los textos en español
- **K017** Fila «A {name}» con ₡0 en la sugerencia.
- **K023** Lo que el revisor de la v7.70.2 pidió decirte: Tablero no sabe si ya te lo dijeron
- **K025** Tamaño del número en la cajita «Por día».
- **K038** Total en «Pagos de este mes»: según el spec 6ak, se pregunta después de la v7.93
- **K040** Pago del 31 cae en la quincena de noviembre: App lo confirma o lo descarta antes de traerlo
- **K053** «El plan no termina» en planes que sí terminan: cambiar solo el texto (recomendado por Revisión) o cambiar la regla
- **P005** Contestá las 4 preguntas de Progreso: puede faltar solo la pregunta 3, «Este mes bajaste {n} h»; App lo confirma
- **P038** Textos de error nuevos de la v7.50.
- **P074** Céntimos en el reparto del pago extra: cómo se muestran los céntimos

### C. Solo vos, sin tarjeta pendiente (5)
- **P016** Respaldo, id de Weave y Android con Marco: no está claro qué se espera de cada parte: aclarás o quitás
- **P039** «Me cayó plata extra» que reparta sola: decís si lo querés
- **K027** Pareja con dos salarios: decís si queda para después de la beta
- **P080** Brinco al volver de repartir lo básico: dónde grabaste el video y qué versión de iOS tenés
- **K046** Teclado abierto: bajar el dedo cierra la hoja: se confirma o se descarta con un video tuyo

### D. App construye o limpia, sin preguntarte (14)
- **K006** Observaciones del revisor de la v7.80.1: la fila dice «Para más adelante»
- **K007** Colores: marcar los usados y ayudar a daltónicos.
- **K012** Dos ramas que no se borraron: limpieza de ramas; no lo ve nadie
- **K060** 17 pruebas viejas atrás del spec.
- **P006** «¿Ya pagaste?» con recordatorio a 3 días.
- **P007** Colores de las deudas en sus barritas.
- **P010** Plan «PRO primero»: v7.72 y v7.74.
- **P013** Tope nuevo de la tasa «No la sé» en diciembre: el tope del BCCR llega en diciembre; no se puede cerrar antes
- **P045** Navegación «Pequeña o grande»: el paquete más grande; App calculó 5 a 7 días, sin base firme, y Tablero no sabe cuánto falta
- **P052** Progreso: A3b con cuenta regresiva, sin la nota: decidiste «todo antes de la beta»
- **P053** Progreso: equilibrio «Todo» entre las pestañas: decidiste «todo antes de la beta»
- **P054** Progreso: fila «Tus logros» y el tarrito: decidiste «todo antes de la beta»
- **P068** Tarjetas apiladas al pagar una deuda.
- **P084** 4 dibujos por tipo de deuda, que roten.

### E. Diseño, directora, Tablero y Narrativa (4)
- **P095** Casas sin canoa en el techo de zinc: Diseño
- **P009** Verificación formal (TLA+ o Lean 4): directora; la fila dice «Arranca después del PRO»
- **P047** Cerrar lo que dejaron abierto los hilos: directora y Tablero
- **P089** Narrativa y diferenciación para redes: Narrativa: las dos preguntas en la encuesta y los plugins

**Cuenta:** A 12, B 12, C 5, D 14, E 4. Total 47. En B y C hay 17 filas que esperan algo tuyo, más las 12 de A (3 acciones tuyas).

### Filas que quizá no deberían frenar la beta

Estas filas no se pueden cerrar esta semana por cómo están escritas, o no las ve nadie que use la app. Tablero no las mueve a «después» sin tus palabras:
- **P013**: el tope nuevo del BCCR llega en diciembre.
- **P009**: la verificación formal; la fila dice «Arranca después del PRO».
- **K006** («Para más adelante») y **K012** (ramas viejas).

Si decís que van a «después», la puerta baja a 43. (K008 ya estaba hecha: Tablero la cerró con los avisos A112 y A113 de App.)

## 2. Qué implica dejar las horas al mes (P089-3, ahora P097) para después

**Qué tiene la app hoy** (spec y código de `proto/v796`):
- Cada pago trae las horas que «vuelven a casa»: lo que bajó la deuda (el pago menos intereses y póliza) ÷ tu hora de trabajo (salario ÷ tus horas al mes; 173 si no las cambiaste). Es el «Pago anotado. 13 horas a casa.».
- La suma de todos los pagos es el tarrito y, desde la v7.94, «{n} h menos desde que empezaste» (spec 6al.4).
- Cada pago guarda su fecha. Los datos para sumar por mes ya están.

**Qué le falta para decir «recuperás X horas al mes»:**
1. **Qué es un mes.** El calendario (1 al 30) o de un día de pago al otro, como «Hasta que te paguen». Hoy ya hay filas abiertas justo ahí: K040 (un pago del 31 que cae en noviembre) y K001 (un gasto grande el 30 que da «No alcanza» falso).
2. **Qué pagos cuentan.** ¿Entran «Me cayó plata extra» y los pagos anotados en la bienvenida?
3. **Con qué salario.** Las horas se calculan con el salario de hoy. Si te suben el salario, las horas de meses pasados bajan. Ya era una pregunta abierta tuya (spec 6e5 D, «horas con el salario de cada pago»).
4. **Para el post, otra cuenta.** «Recuperás X horas al mes» le habla a alguien que todavía no usa la app. Sería lo que el plan va a bajar cada mes, no lo que ya pagaste. Cambia de persona a persona y sube con el tiempo, porque los intereses bajan. El post necesitaría una persona de ejemplo, como el «₡4,9 M = 1,400 h» de los reels.

**¿Es matemática nueva?** El motor (`simulate` y `pruebas/mathcheck.py`) no cambia. Pero sí es una regla de cálculo nueva que la gente ve: qué mes le toca a cada pago y qué cuenta. Por las reglas del proyecto va primero al spec, con tu sí explícito (un «dale» suelto no aprueba reglas de cálculo), y después a Revisión.

**Se cruza con P005:** la pregunta 3 de Progreso es «Este mes bajaste {n} h». Si le decís que sí, el total por mes queda en la app, y el post podría usarlo más adelante.

**Qué se pierde con esperar:** nada que frene la beta. Los reels que aprobaste no usan un número por mes: cierran con «empezá a recuperar tus horas», sin número, y usan «De cada 3 días que trabajás, 1 se va en deudas» y el ejemplo de 1,400 h.

**Por qué conviene esperar:**
- Es una regla nueva en una semana con 48 filas abiertas.
- Se apoya en la misma pregunta de «a qué mes cuenta un pago», que todavía tiene errores abiertos (K040 y K001).
- Sumar por mes encima de eso multiplica los lugares donde dos pantallas pueden no cuadrar.

**Cuándo volver:** cuando contestés la pregunta 3 de P005 y se cierren K040 y K001.

## 3. Cómo lo veo, para tu «ojalá esta semana»

- **App es el cuello de botella.** Tiene 14 filas propias (D), las 10 de A1 y la de A2, y tiene que traerte las 12 de B. Las versiones suben de a una y cada una espera tu prueba o tu «seguí». Subieron 9 versiones, de la v7.86 (1 nov 05:50Z) a la v7.94 (3 nov 16:22Z), en unos 2,5 días.
- **Lo más pesado es lo que elegiste antes de la beta.** P045 (navegación; App calculó 5 a 7 días, sin base firme), P052–P054 (Progreso, tres piezas con spec primero) y la ronda adversarial grande (P059), con los arreglos de lo que halle.
- **La ronda grande cuesta.** La chica gastó unos 270 mil tokens por agente y halló unos 3 errores reales por agente. Rindió más en partes poco revisadas (hojas, lo que entra) que en las muy revisadas (fechas). Solo vos ves el % semanal: miralo antes de aprobar el tamaño.

**Lectura de Tablero.** Si todo lo de A–E queda antes de la beta, esta semana es poco probable. Es probable si pasan dos cosas:
- probás cada versión el mismo día;
- movés a «después» lo que no ve el usuario (la lista de arriba) y lo que se pueda de B y C.

Es una estimación desde las filas. Tablero no mide la velocidad de App.

## Cómo llegué aquí
- Los grupos son lectura de Tablero sobre el dueño y la última línea de cada fila. Una fila de B puede ser en realidad de C, si App ya te trajo la pregunta y Tablero no lo vio.
- Del hilo de App comprobé lo de K059 (20:23:26Z) y la tarjeta de las 15:43:30Z. Lo de P014 (07:46:02Z) lo tomé del spec 6ar, sin ver la tarjeta.
- Un revisor independiente revisó este informe; arreglé lo que halló (una regla mal citada, K008 que ya estaba hecha, K001 mal descrita, la cuenta de versiones).
- Skills: ninguno aplicaba; es un informe de la lista, sin gráfico ni página.
- Lo de las horas sale del código de `proto/v796`: `principalOf`, `hoursHome`, `hourly`, y el spec 6al.4. No lo corrí.
