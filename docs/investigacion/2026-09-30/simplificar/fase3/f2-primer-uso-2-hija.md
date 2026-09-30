# Primer uso · lo que vio Dani (la hija de la tester)

2026-09-30. Soy un agente haciendo de la hija de la beta tester, según lo que Wilmer contó: 29 años, iPhone en inglés, muy endeudada. Mis números para esta prueba: debo ₡2,400,000 en total (una tarjeta con ₡1,400,000 al 36 % y como ₡1,000,000 repartido en seis minicuotas de Credix y de tiendas, todas a tasa cero); pago ₡220,000 al mes entre la tarjeta y las cuotas; me depositan ₡650,000. Ya hice mi propia bola de nieve en una hoja de Excel. Compro cuando ando mal. Quiero que el teléfono me diga qué hacer, no que me explique. Si una pantalla tiene mucho texto, no la leo: toco lo primero que parece botón.

Qué miré: la app de hoy (v7.50) con mis números, a 430×932 y 320×568, día y noche (`../p-hija/actual/`), y las 28 maquetas de A, B y C con las capturas del proponente más las mías con Playwright a los dos tamaños, día y noche (`../p-hija/maquetas/`, con `medidas.json`: qué botones se ven sin bajar, si sale «Más abajo», si el botón principal cabe). Ojo: las maquetas traen los números de mi mamá (₡80,000, 55 h, doña Marta), no los míos. Donde eso cambia lo que sentiría, lo digo.

La palabra que manda es **intuitivo**: si sé qué tocar sin leer. Por eso cuento primero qué tocaría, y después qué entendí.

---

## 0. En corto

- **Prefiero C**, pero no como está. Es la única en la que, al llegar a Hoy, hay un solo botón azul y dice qué hacer («Anotar una deuda»). Y «¿Qué hago primero?» es literalmente la pregunta que traigo. Lo que la rompe para mí: me dice «Con una basta para empezar. Después seguimos con las otras.» Yo tengo siete. Quiero soltarlas todas hoy, ya, y que la app me las ordene. Si me deja anotar una y me manda a esperar al «día 2», cierro la app.
- **Ninguna de las tres me deja anotar una minicuota como lo que es.** Eso no está en este frente, ya sé, pero es lo primero que me pasa con las tres apenas toco «Anotar una deuda» o «Armá tu plan»: la app me pregunta «Tarjeta» o «Préstamo», «Tasa de interés al año (%)» y «Pago mínimo del mes». Mi Credix no es ninguna de las dos cosas, no tiene tasa y no tiene «mínimo»: tiene una cuota de ₡30,000 y le faltan 4. Y si marco «No la sé» en la tasa, la app me pone 36,48 % a una compra que está al 0 %. Eso me haría desconfiar de todo lo que diga después.
- **B es la mitad buena de C.** Las cuatro pantallas hasta las horas son rápidas y «¿Cuánto debés en total?» dice «cuotas» (me sentí incluida). Pero después de «5 meses» me suelta en el Hoy de siempre, y ahí lo primero azul que veo es «Ya pagué». Lo toco. No he pagado nada.
- **A no me cambia la vida.** Arregla que el recorrido no se cierre y que se vea el idioma. Pero yo el recorrido lo salto de todas formas, y Hoy sigue igual de largo, con el mismo «Ya pagué» azul primero.
- **La trampa de A y B** es esa: para alguien que toca lo primero que parece botón, el primer botón de Hoy tiene que ser lo que hay que hacer primero. En A y B es «Ya pagué». En C es «Anotar una deuda». Esa sola diferencia decide mi voto.

---

## 1. La app de hoy con mis números (para comparar)

Lo que me pasó a 430×932, día, teléfono en español para no trabarme con el idioma (con el mío en inglés me saldría en inglés; a mí no me para, pero a mi mamá sí la paró):

- **Bienvenida.** «TU COMPAÑERO FINANCIERO · Tu ritmo. Tu plan. · Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números. · Un plan puede cambiar. Tu valor no.» No leí nada de eso. Toqué «Empezar». (`actual/01-bienvenida-430-dia.png`)
- **Tu nombre.** Puse «Dani». Me dio igual. Si hubiera un «Saltar» grande, lo toco.
- **Pregunta 1, «¿Cuánto debés en total?»** Sé mi número porque tengo el Excel. Sin el Excel, no: son siete saldos. «Un número aproximado sirve» me tranquiliza.
- **Pregunta 2, «¿Cuánto pagás al mes, en total, a tus deudas?»** 220,000. Lo sé de memoria porque me duele. «Tu plan empieza con este número»: ¿cuál plan? Todavía no hay nada.
- **Pregunta 3.** «Tu salario neto: lo que te depositan después de las cargas sociales.» Yo sí tengo salario, así que puse 650,000 y seguí. Las dos líneas de abajo («Si te pagan por quincena, sumá las dos…») no las leí.
- **Tus horas: «639 h».** Ese número sí me llegó. Debajo: «Arrancamos con un solo total y una tasa de 20 % al año.» Eso lo leí a medias y me molestó: la mitad de lo mío está al 0 %. Sentí que la app me estaba cobrando intereses que no debo. (`actual/06-horas-430-dia.png`)
- **Recorrido.** «1 de 4 · Tu deuda, en horas». Toqué «Siguiente» tres veces sin leer y «Listo». En la 4 dice «Tu plan está en Deudas»: si en vez de «Listo» toco la pestaña Deudas, que es lo que me está diciendo, el recorrido se cierra y no pasa nada más. Eso lo probé y calza con lo que le pasó a mi mamá. (`actual/07-recorrido-4-430-dia.png`)
- **Hoy.** Arriba: «LO QUE SIGUE · Todas mis deudas · ₡220,000 · Vence el 15. Este mes ya pagaste ₡0 de ₡220,000.» y dos botones: «Ya pagué» (azul) y «Me cayó plata extra». **«Todas mis deudas» como nombre de una deuda me sonó raro**, y «Vence el 15» es mentira: la tarjeta vence el 20, Credix el 5, Gollo el 12. Lo primero azul es «Ya pagué». Yo lo hubiera tocado por reflejo. Más abajo «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan · Anotá tus deudas una por una y elegí cómo pagarlas. Unos 5 minutos.» Ese «01» es lo que de verdad tengo que hacer, y está debajo de un botón que no. Mide 1,7 pantallas a 430 y 3,7 a 320, y nada dice que sigue. (`actual/09-hoy-completo-430-dia.png`)
- **Armá tu plan, paso 1.** Aquí es donde me trabé de verdad. «Tipo: Tarjeta | Préstamo». «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» Mi Credix es una compra a cuotas: cuota fija, sin intereses, no es del banco. ¿Préstamo? Supongo. Después «Tasa de interés al año (%)» con «No la sé» y «¿Dónde la encuentro?»: para Credix es 0, pero no sé si poner 0 o marcar «No la sé» (que me pondría el tope legal). «Pago mínimo del mes»: no es un mínimo, es la cuota. Y esto es una de siete: **son 8 cajas por deuda, 56 cajas para mí.** El botón para seguir no se ve sin bajar. Aquí mi mamá dijo «muchas cajas»; yo diría «muchas cajas por siete». (`actual/12-arma-paso1-completo-430-dia.png`)

Lo que me confunde de la app de hoy, con las palabras exactas: «Tu plan empieza con este número», «una tasa de 20 % al año», «Todas mis deudas», «Vence el 15», «Tarjeta | Préstamo», «Pago mínimo del mes», «No la sé».

---

## 2. Variante A · «Lo mismo, pero no se rompe»

**Qué creo que es.** La misma app, con el idioma arriba, un recorrido que no se cierra por accidente y una pastillita «Más abajo».

**Qué haría primero.** «Empezar» sin leer. En el recorrido, «Siguiente» × 3 y «Listo». Si en el paso 1 toco una pestaña por impaciencia, ahora no pasa nada (la capa bloquea): tocaría dos veces, me fastidiaría y después tocaría «Siguiente». Es mejor que hoy, pero para mí es un peaje de cuatro tarjetas antes de poder hacer algo. En Hoy, el primer botón azul sigue siendo «Ya pagué» y lo tocaría antes de anotar nada.

**Qué entendí.** Lo mismo que hoy. La píldora «English» arriba sí la veo (mi teléfono está en inglés: vería «Español» y la tocaría; a mí no me hacía falta, a mi mamá sí). «Más abajo» me sirve: en Hoy a 430 está sobre «01 Armá tu plan» cortado, y yo bajaría. (`maquetas/A-09-hoy-430-light.png`)

**Qué no entendí.** Igual que hoy: «Vence el 15», «Todas mis deudas», «tasa de 20 % al año». A sí cambia la pregunta 3 («Lo que te entra en un mes normal: salario, pensión, alquileres o lo que sacás de tu negocio»): a mí me da igual, tengo salario.

**Qué me sobra.** Toda la bienvenida («TU COMPAÑERO FINANCIERO», «Tu ritmo. Tu plan.», «Un plan puede cambiar. Tu valor no.»). El nombre. Las cuatro tarjetas del recorrido: la 1 me explica un número que ya vi en la pantalla anterior; la 3 («Hasta que te paguen · Anotá tus gastos básicos…») me habla de algo que todavía no existe.

**Dónde me trabo.** En Hoy, igual que hoy: el botón azul es el equivocado para el primer día, y «01 Armá tu plan» queda abajo. Y en Armá tu plan, con las minicuotas (sección 1).

**Detalles que vi en las maquetas.**
- Con el teléfono en inglés, a 320, la página está en inglés («Begin», «Explore with sample data») pero la pastilla dice **«Más abajo»** en español. (`maquetas/A-01b-bienvenida-telefono-en-ingles-320-light.png`, `medidas.json`: cue = «Más abajo»)
- A 320, con la píldora, «homecoming» queda pegado al botón del tema. Lo veo en la captura; no medí que se monten.
- A 320 el recorrido 1 de 4 queda bien pegado a la tarjeta de horas; los botones «Saltar | Siguiente» sí van lado a lado. (`maquetas/A-07-recorrido-1-de-4-320-light.png`)

**¿Sabría qué hacer?** A medias. Sé cómo salir del recorrido. No sé qué hacer después.

---

## 3. Variante B · «Primero las horas»

**Qué creo que es.** Una calculadora rápida: dos números y me dice cuántas horas debo, un tercero y me dice cuándo termino. Después me deja en la app.

**Qué haría primero.** «Empezar». Luego, sin pensar: 2400000 → «Siguiente» → «Salario» (un toque, avanza solo, bien) → 650000 → «Ver mis horas». Cuatro toques y tres números. **Eso sí es intuitivo.** Después «Seguir» → 220000 → «Siguiente» → «Entrar».

**Qué entendí.**
- «¿Cuántas horas de tu vida debés?» Me enganchó. Es una pregunta, y quiero saber la respuesta.
- «Más o menos está bien. Tarjetas, préstamos, **cuotas**, lo que le debés a alguien: todo junto.» Es la primera vez en las tres variantes (y en la app de hoy) que aparece la palabra «cuotas». Sentí que la app sabía que existo.
- «¿De dónde te entra la plata?» → «Salario». Fácil. Para mí es una pantalla de más, pero no estorba: es un toque.
- «Tus horas: 55 h» limpio, sin la nota de la tasa. Con mis números sería «639 h». Sin el «20 % al año» ya no me molesta.
- «SI SEGUÍS PAGANDO ₡20,000 AL MES · 5 meses · Terminás en febrero de 2027.» Con lo mío sería «unos 13 meses · terminás en octubre de 2027». **Ese número lo quiero pegar en la refri.** Es lo único que ninguna app me ha dicho así de directo. «Cada pago trae 14 horas de vuelta a casa» no lo entendí al primer golpe, pero no me estorbó. (`B/capturas/07-asi-terminas-430-dia.png`)

**Qué no entendí.** «Es un cálculo aproximado. Lo afinás en Deudas.» ¿Afinar qué? Y en Hoy, lo mismo de siempre: «LO QUE SIGUE · Todas mis deudas · ₡20,000 · Vence el 15» y «Ya pagué» azul primero. B me da el mejor número y me deja en la peor pantalla. (`maquetas/B-08-hoy-430-light.png`: los primeros botones visibles son «Ya pagué», «Me cayó plata extra», después «01 Armá tu plan»)

**Qué me sobra.** Nada antes de Hoy. Bien.

**Dónde me trabo.** En Hoy. Toco «Ya pagué» por reflejo; anota un pago que no hice. Después bajo, veo «01 Armá tu plan · Unos 5 minutos», entro, y son las 56 cajas de la sección 1. Y la deuda que ya dije (₡2,400,000) la tengo que volver a anotar en pedacitos: la app no me la descuenta.

**Detalles que vi.** A 320, en «¿De dónde te entra la plata?», la quinta opción («De varias cosas») queda cortada y sale «Más abajo». (`maquetas/B-03-de-donde-te-entra-320-light.png`) A 320 de noche, la píldora «English» también queda pegada al logo.

**¿Sabría qué hacer?** Hasta «Entrar», sí, sin leer. En Hoy, no: haría lo equivocado.

---

## 4. Variante C · «Guiada: hoy hacé esto»

**Qué creo que es.** Una app que me da una orden por día. Eso es lo que pedí.

**Qué haría primero.** «Empezar» → los mismos toques de B hasta «639 h» → botón «¿Qué hago primero?». Lo toco con ganas: es mi pregunta. Hoy: una tarjeta azul, «HOY HACÉ ESTO · Anotá una deuda», botón «Anotar una deuda». Lo toco. **Aquí no dudé ni un segundo.** A 430 la pantalla cabe entera: tarjeta, horas, y nada más. A 320 sale «Más abajo» y los botones «Anotar una deuda» / «Hoy no» se apilan, pero los dos se ven. (`maquetas/C-06-hoy-paso-1-430-light.png`, `-320-light.png`)

**Qué entendí.** «Salí de tus deudas, un paso a la vez.» Me habló a mí. «Te preguntamos dos cosas y te decimos qué hacer hoy.» Lo que promete, lo cumple: dos números (bueno, tres toques y dos números) y una orden. La tarjeta «Hoy hacé esto» con un botón azul y un «Hoy no» es exactamente cómo quiero que me hablen. Paso 2 («¿Cuánto podés pagar al mes? · A todas tus deudas juntas, en un mes normal.») con el campo adentro de la tarjeta y «Guardar»: bien, no me manda a otra pantalla. En Deudas la primera vez, «PRIMERA VEZ AQUÍ · Aquí ves a cuál pagar primero y cuándo terminás. Tocá una deuda para ver sus datos. · Entendido»: corto, no tapa nada, y «Entendido» es el único botón. Y abajo hay «+ Agregar otra deuda», que es lo que yo andaría buscando.

**Qué no entendí / dónde me trabo.**
1. **«Con una basta para empezar. Después seguimos con las otras.»** ¿Después cuándo? Según la propuesta, «¿Tenés otra deuda?» sale el día 2 o después del primer pago. Yo tengo siete y las quiero adentro hoy. Es justo lo que hice en el Excel. Si anoto la tarjeta y me quedo con «Préstamo de doña Marta · anotada hoy · ₡80,000» (en mi caso: «Tarjeta BAC · ₡1,400,000») y las horas bajan de 639 a 372 porque «Todas mis deudas» se reemplazó por una sola, pienso «¿y mis cuotas?». Lo que espero al guardar la primera: «¿Otra? · [Anotar otra] [Ya están todas]». Un loop, no un día por deuda. El «+ Agregar otra deuda» de Deudas me salva si lo encuentro, pero la tarjeta de Hoy no me manda ahí.
2. **Al tocar «Anotar una deuda» caigo en el mismo paso 1 de hoy** (la propuesta lo dice: depende del frente de Armá tu plan). Y ahí vuelven «Tarjeta | Préstamo», «Tasa de interés al año (%)», «No la sé», «Pago mínimo del mes». Con la tarjeta paso; con la primera Credix me quedo: no es tarjeta, no es préstamo, no tiene tasa, no tiene mínimo. **Si la app no me deja anotar mis minicuotas como lo que son, C se me cae en el segundo toque.** Lo que necesito en ese formulario es un tercer tipo, algo como «Compra a cuotas», con dos campos: cuánto es la cuota y cuántas faltan. Sin tasa, sin mínimo.
3. **«Hoy no».** Está bien que exista, pero a mí, que compro cuando ando mal, «Hoy no» es la salida fácil. No lo quitaría; solo aviso que lo voy a tocar más de lo que Wilmer cree, y que «tres “Hoy no” seguidos lo mandan al final de la lista» me puede dejar sin la deuda anotada nunca.
4. **Los días.** Lo básico el día 3, imprevistos el día 7, gastos del año el día 14. Para mí es lento: quiero orden ya. Pero prefiero lento y claro a todo de una y perdida. Lo que sí quiero desde el día 1 es la fecha en que termino (lo de B, «Así terminás»); en C no aparece hasta Deudas («TU PLAN · 5 meses»).
5. «Ya de vuelta en casa · 0 h» debajo de las horas: no supe qué era hasta la segunda mirada. No me estorbó.

**Qué me sobra.** Casi nada. «Todo se queda en tu teléfono» no lo leí, pero es corto.

**¿Sabría qué hacer?** Sí, en cada pantalla, sin leer. Por eso es la única que me sirve. Pero solo hasta que me pide anotar una minicuota.

---

## 5. Cuál prefiero y por qué

**C, con tres condiciones.** Sin ellas, prefiero B (por el número de «Así terminás») aunque B me deje perdida en Hoy.

1. Que «Anotá una deuda» sea un loop: al guardar, «¿Otra?» hasta que diga «Ya están todas». Y que la deuda «Todas mis deudas» no se reemplace por la primera sino que vaya bajando conforme anoto (si anoté ₡1,400,000 de ₡2,400,000, que quede «Lo que falta por separar: ₡1,000,000»). Así las horas no me bajan de mentira.
2. Que el formulario de deuda tenga «Compra a cuotas» (o «Minicuotas», que es como le decimos) con cuota y cuotas que faltan, sin tasa ni mínimo. Y que «No la sé» no le ponga 36 % a una compra al 0 %. Esto es del frente de Armá tu plan, pero C no funciona sin eso, y la propuesta lo reconoce.
3. Que la primera vez que guardo «cuánto podés pagar» me diga en la misma tarjeta lo de B: «Si seguís así, terminás en octubre de 2027». Es lo que me haría volver mañana.

Lo que se lleva de A: la píldora de idioma y «Más abajo» (ya vienen en las tres). El recorrido de A no lo quiero: cuatro tarjetas que voy a saltar.

**Si ninguna:** las tres, tal cual, me dejan en el mismo paso 1 de Armá tu plan de hoy, y ahí está mi problema real. Este frente no lo arregla y no tiene por qué. Pero que Wilmer sepa que para mi perfil el primer uso termina ahí, no en Hoy.

---

## 6. Lo que le pediría a Wilmer que revise (fuera de mi voto)

- «Más abajo» en español con el teléfono en inglés (A/01b a 320).
- La píldora de idioma pegada al logo a 320 (A, B y C; día y noche).
- En Hoy de A y B, el orden de los botones: «Ya pagué» azul antes de que exista un pago que hacer. Es de otro frente, pero es lo que me hace tocar mal.
- «Vence el 15» para «Todas mis deudas»: un vencimiento inventado para una deuda inventada.
- Probar C con dos o tres personas como yo (muchas cuotas) y no solo con personas como mi mamá (una deuda). Las decisiones D2 (el nombre: que salga, me da igual), D3 («Ver un ejemplo» mejor), D5 (cuánto pagás: en Hoy como paso 2 está bien, pero con la fecha de fin ahí mismo).

---

## Cómo llegué aquí

**Qué sale de la sesión real (lo que contó Wilmer):** que la hija tiene muchas minicuotas y tasa cero (Credix, tiendas), que está abrumada, que hizo su propia bola de nieve y que confía en el teléfono para que le diga qué hacer. Que la app hoy no tiene forma de anotar una compra a cuotas como algo distinto de una tarjeta. Que la tester tocó una pestaña y el recorrido se cerró; que no vio que la pantalla seguía. Todo eso lo comprobé en la app de hoy con mis capturas.

**Qué es suposición mía:** los números (₡2,400,000, siete deudas, ₡650,000 de salario); que su teléfono está en inglés; que toca «Ya pagué» por reflejo; que quiere anotar las siete deudas el mismo día; que «Hoy no» la tienta. Esto último sale del perfil («gastos emocionales», «poca paciencia») que me dieron, no de algo observado. Que marcaría «No la sé» en la tasa de una minicuota es una suposición; lo que sí es un hecho del código es que «No la sé» pone el tope legal (CLAUDE.md, pendientes).

**Qué pesé más:** «intuitivo» como «sé qué tocar sin leer». Por eso conté qué botón es el primero visible en cada Hoy (medido en `medidas.json`), y eso decidió el voto más que las palabras.

**Dudas:** las maquetas son estáticas y con los números de la tester; no pude tocar «Anotar una deuda» en C para ver a dónde caigo, así que asumí (como dice la propuesta) que cae en el paso 1 de hoy. Lo de «Todas mis deudas se reemplaza por la deuda anotada» lo leí en la propuesta, no lo vi. El choque del logo con la píldora a 320 lo vi en la captura; mi medida de cajas dio 0, así que puede ser solo visual. Todo en Chromium, no en iPhone.

**Sesgos:** me dieron un perfil que calza justo con C («confía en el teléfono para que le diga qué hacer»), y eso me empuja a preferir C. Lo compensé diciendo dónde C se me cae (una deuda por día, minicuotas). También tiendo a hablar de las minicuotas porque el encargo me lo pidió; puede que le dé más peso del que tendría una persona real en los primeros cinco minutos.
