# Lenguaje de diseño de Homecoming (borrador, 7 oct)

Lo que Wilmer fue decidiendo en las rondas de maquetas E, F, G y H, con sus palabras. Es la base de los encargos de las pantallas que faltan. **No es el spec:** cada punto pasa al spec (`docs/HOMECOMING-v7-SPEC.md`) antes de tocar la app (regla 1).

## Decidido

1. **Hoy es H2.** Arriba va el arte de la ventana, reducido a una franja, dentro de la tarjeta del próximo pago. La tarjeta lleva el monto grande, «Ya pagué» y «Ver los 3 pagos del mes» adentro. Debajo va «¿Te cayó plata extra?» como fila. «¿Cómo funciona esta pantalla?» va al final.
   - «g2 el arte reducido se ve top».
   - «h2 es mi gallo».
2. **Cajitas de información en 2 × 2.**
   - Toda la cajita se toca. Lleva «›» arriba a la derecha y no lleva texto de enlace.
   - En Hoy van cuatro: horas de trabajo, hasta que te paguen, ahorro de emergencia y cuánto del camino llevás.
   - Debajo de 360 px de ancho, van en columna.
   - «es más el aspecto de ponerle flechas para que el usuario lo tome».
   - «esas 4 me gustan».
3. **Densidad dinámica.**
   - Siempre normal. Con pantalla pequeña (menos de 700 px de alto o de 375 de ancho) se compacta sola.
   - Se decide al abrir y al girar el teléfono, no al bajar.
   - A quien tiene letra grande no se le achica la letra: solo se quita relleno, o las cajitas van en columna.
   - «hagámoslo dinámico, siempre normal, si detectamos letra grande del usuario o pantalla pequeña, que se compacte».
4. **Listas con dos vistas.** Deudas arranca en carrusel y cambia a lista con un toque.
   - «si me gustó la opción de verlas en lista o carrusel».
   - «que arranque en carrusel».
5. **Gráficos grandes y claros.**
   - La dona de «Debés en total» ocupa cerca del 72 % del ancho, con el total en el centro.
   - Los porcentajes van afuera, en tinta. El color del pedazo va al lado del número, nunca debajo de la letra.
   - «quiero que sea más grande como finerd».
   - «si perfecto todo».
6. **El arte lo dibuja el modelo de imagen** (regla 8). En las tarjetas va recortado en franja. De noche tiene su propia versión, por ejemplo la ventana con luna (`prompt-ventana-luna.md`, por generar).
   - «podríamos generar una imagen de noche igual pero con la luna en vez del sol».
7. **En pantallas pequeñas se baja, y está bien.** Lo que importa es que el pago y «Ya pagué» se vean sin bajar.
   - «en iphone se pues que tengan que scrollear, no?».
8. **Rótulos (7 oct).** Los de las cajitas («Tu deuda, en horas de trabajo», «Hasta que te paguen») van en minúscula: solo la primera letra de la frase en mayúscula. «TU PRÓXIMO PAGO» sigue en mayúscula. Los demás rótulos de tarjetas y hojas quedan como están.
   - «cajitas como tu deuda o hasta que te paguen, ese tipo de cajitas, en minuscula, solo la primera letra de la primera palabra de la oración en mayuscula, el resto no».
   - «en tu proximo pago si en mayuscula».
9. **Sin rótulos que repiten el título.** La hoja de la dona pierde «DEBÉS EN TOTAL» arriba de «Lo que debés, deuda por deuda».
   - «remueve el texto de debes en total, ya se entiende con lo que debes».
10. **Íconos en filas: solo en «¿Cómo funciona esta pantalla?»** (el «?»). Las demás filas van sin ícono.
    - «solo dejale el signo a como funciona la pantalla, a te cayó una plata no me atrae».
11. **Flechitas «›» alineadas.** En cada columna, todas las flechitas terminan en la misma línea: a 347 px del borde izquierdo en una pantalla de 390, que es el borde de adentro de las tarjetas. Las filas que no están dentro de una tarjeta se meten hasta esa línea. Las cajitas llevan la flechita a la misma distancia de su borde derecho. En H2 terminaban en 348, 370 y 362: eso es lo que Wilmer vio desalineado.
    - «revisa la alineación de las flechitas».
12. **Botón principal: albaricoque solo en «Ya pagué» de Hoy.** El resto de los botones principales sigue azul (opción A). Consecuencia aceptada: la hoja que abre «Ya pagué» tiene «Anotar el pago» en azul.
    - «hoy - a».
13. **«¿Cómo funciona esta pantalla?» va al final de cada pestaña.** En Hoy lo aprobó Wilmer (ajuste de G2). En las otras pestañas se aplica por coherencia, y hay que confirmarlo con él.
15. **«Ya pagué» en albaricoque en toda la app** (reemplaza al 12): es el único botón con resaltado. Los demás botones principales siguen azules.
    - «el boton de ya pague en albaricoque me gusta, mantengamoslo system wide, es el unico con un highlight».
16. **En las hojas, el arte va chico, nunca en franja.** «Hoja» (en inglés *bottom sheet*) es lo que sube desde abajo, como «Ya pagué» o «Lo básico». La franja se queda solo en las tarjetas grandes de las pestañas.
    - «innecesario poner las imagenes tan grandes en estos toast o tabs».
17. **Franja también en Deudas,** en la tarjeta «Debés en total», como en Tu plata. Con el velo lleno donde empieza el texto, para que el contraste llegue a 4,5:1.
    - «me gusta esto de la imagen, entonces podríamos agregarlo a deudas también que veo que no lo aplicaste».
18. **Cajitas aprobadas en las hojas:**
    - el historial de una deuda: «esa otra de la deuda me gusta mucho como se ve»;
    - entradas y salidas: «todo bien»;
    - ¿Y si…?: «me encanta como se ve».
    
    En las hojas van celestes (`--accent-soft`); en las pestañas, blancas. Además, «Sus datos» de un gasto del año pasa a cajitas: «la cajita de marchamo está muy para abajo no sigue el diseño de cajitas».
19. **Menos texto aprobado en todas las hojas, la bienvenida y Armá tu plan**, salvo «¿Cuál me conviene?», que queda como en la v7.57.
    - «los textos reducidos todos queda super».
    - «la de cual me conviene no necesita cambios».
20. **Ajustes en una sola página.** Lo de «Más» (moneda, datos de ejemplo, archivos, recorrido) va adentro de Ajustes. Solo sale a una hoja lo que pide interacción directa: escribir un valor, el flujo de la clave del respaldo o confirmar un borrado. Ajustes en grande, como está.
    - «todo lo de ajustes debería de quedar a una sola página, excepto si hay necesidad de una interacción directa con lo principal».
    - «ajustes queda bien así en grande».
21. **La hoja «Ya pagué» se rediseña** («hay algo que no me cierra… intentemoslo y si no lo dejamos como tal»). Además, «el resto» se cambia por una frase más clara: «solo el resto no es muy claro ni para mí». Es el único «resto» de la app (`pay_hint`).
23. **Barras de avance a 18 px** (camino, ahorro de Tu plata, álbum). Reemplaza el «14 por defecto» de la ronda M.
    - «y la barra de 18px queda aprobada».
24. **«Ya pagué»: el rediseño yp-3** (monto grande, dos cajitas «Bajó la deuda» y «Horas a casa», intereses y fecha detrás de «Cambiar intereses o fecha»). La frase sigue sin elegir hasta resolver las comisiones (síntesis del research, R1).
    - «yp-3 es la que me gusta pero lo mismo con las cajitas celestes, opciones?».
25. **Deudas: «Tu plan» y «Cuánto va a cada deuda este mes» en dos tarjetas separadas.** Lo demás de Deudas en M, aprobado.
    - «en lo que quedó puesto me gusta, solo que sí quiero que dividamos en dos cajitas tu plan y cuánto va a deuda este mes, porque está muy largo».
26. **Ajustes en una página se queda, pero más corta.** «Datos de ejemplo» pasa a ser una fila que abre su propia pantalla. Wilmer abre la puerta a rediseñar Ajustes para acortarla.
    - «pantalla completa es la que vive pero siento que es demasiado largo, como podemos reducirlo? creo que los datos de ejemplo me quedaría mejor que los metas en una de las opciones de ajustes y yo tocarlo para que me abra otra pantalla, así me puedes mejorar y rediseñar esos ajustes».
27. **Cajitas de las hojas: buscar otro color.** El celeste de «Sus datos» del gasto del año y de yp-3 «no me mata»; quiere opciones. En el gasto del año, «Cambiar» choca con las cajitas.
    - «gasto del año me gusta pero podemos buscar otras opciones de colores para las cajas, no me mata y el botón de cambiar está chocando».
    - → Resuelto en el punto 29: al ver las opciones, se queda el celeste.
28. **Flechitas en filas con botón** («Pagos de este mes»): se ven raras arriba de la pastilla. Wilmer pregunta cómo lo hacen otras apps: «¿no debería ser en la misma línea del texto pero a la derecha?».
    - → Resuelto en el punto 29: al ver las opciones, se quedan como en M.
29. **Lo que eligió Wilmer en el panel de la maqueta N** (8 oct, captura del panel):
    - **Cajitas de las hojas: celeste, como en M.** El arreglo de «Cambiar» del gasto del año (44 px de alto, 6 px hasta las cajitas) se queda.
    - **Ajustes: aj-2, la más corta.** «El recorrido» pierde su título; las filas van en una lista sin títulos; el estado del respaldo se ve al entrar.
    - **Flechitas en «Pagos de este mes»: como en M.**
    - **«‹ Atrás» arriba en la pantalla del respaldo: sí.**
    - **Bienvenida: la de hoy** hasta el research nuevo (punto 30).
    - «para lo de mis selecciones, es correcto lo que decís, cambié de opinión al verla».
30. **Bienvenida nueva: research** (8 oct; encargo en `docs/investigacion/2026-10-08/bienvenida-viva/encargo.md`). Una escena que siempre esté corriendo, con cosas que pasan en loop, para renovar la bienvenida. Un carrito tico de los 90 que llega y se parquea, genérico, sin marca.
    - «La B no me mata, pensemos en algo similar y dinámico. sería bueno que sea siempre un loop de cosas que pasen, como para que siempre esté corriendo. recordá que es para renovar».
    - «lo del tercel podés hacerlo más genérico, todo bien así no hay issues, inspirarse en algo no es delito».
31. **Bienvenida: el loop largo (6b), unas 8 cosas** (8 oct, en la página de preguntas). Las otras siete preguntas siguen abiertas. Lo que hace falta para que se vea natural: `docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md`.
    - «6b creo que es el camino a elegir, revisa como con nuestros skills o si hay que buscar me confirmas, todo lo que necesitamos para que se vea natural y fluida la animación».
32. **Presupuesto y Progreso: lo que eligió Wilmer en la página de decisiones** (9 oct; https://claude.ai/artifact/NXcC4Q7Tum8U1AKPwxK2kp; informe `finerd/reports/Rediseño del presupuesto y Progreso.md`). Sus palabras:
    - «1b · 2c · 3a · 4b · 5c · 6b · 7c · 8c · 9b · 10b · 11b · 12b · 13b · 14b · 15a».
    - «1b franja y dos cajitas».
    - «2c estado en cada salida y cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia».
    - «3a mayúscula en todas».
    - «4b ahorro con dos cajitas, subir las cajitas de agregué y usé y si en la cajita de siguiente paso no alcanzará la explicación con palabras y monto pero reducida? o sea algo similar? es que ese siguiente paso y los 2,4M se ven muy abajo, mucho espacio arribita del monto principal».
    - «5c la hoja rediseñada, un solo botón, se pierde el calendario y las hojas? por que en ese caso si me confunde un poco».
    - «6b tres puertas» · «7c aguinaldo y salario escolar» · «8c PRO que anota lo gastado» · «9b quincena en el PRO, sin rojo».
    - «10b El mes con una barra por grupo pero tal vez con menos px para las barras y que los colores matcheen los colores que tienen en el carrusel no?».
    - «11b puerta en contexto» · «12b una frase con lo que falta y la barra en la fila».
    - «13b lo que falta, en minúscula y recordar que se puedan mover los stickers en carrusel».
    - «14b deshacer al final y sin stickers» · «15a al final, con el «?»».
    - Lo que cambia de lo recomendado: 1b, 2c, 3a, 4b, 5c, 7c, 8c y 10b; 14b va **sin** el sticker del pago que cierra una deuda. Texto aprobado por Wilmer: la fila «Apartá tu ahorro de emergencia» pasa a «Ahorro de emergencia» (falta su inglés).
    - Respuestas a las dudas (9 oct, en la ventanita): 4b, la cajita «Siguiente paso» con una línea, «faltan ₡600,000 · ago 2027», y Agregué/Usé suben debajo de la barra; 5c, tocar una fila la selecciona para «Ya pagué» y la flechita del nombre abre la hoja de esa deuda; el calendario se queda; con 5c, «Ya lo pagué» (gasto del año) y «Anotar el pago» van los dos en albaricoque. 10b: barras de 12 px para empezar, con los colores del carrusel de Deudas.
    - Maqueta: «Opcion uno y el abogado puede esperar al final, todo bien» (9 oct). Tu plata y Progreso ahora (maqueta O, encargo `presupuesto-rediseno/maqueta-O-brief.md`); el PRO después del domingo 12, cuando se renueva su plan. Le quedaban 30 USD de saldo extra.
22. **Rechazado:**
   - Las horas como cifra gigante en Hoy (ronda F).
   - Los «sobres» del BCR como dirección de diseño: fue un comentario, no un pedido.
   - Los porcentajes dentro del aro de la dona: con los colores de ahora no se leen.

## Abierto (decide Wilmer)

- **Avisos que salieron de Hoy:**
  - la tasa supuesta;
  - las compras a cuotas;
  - lo que vale tu hora.
  
  Hoy solo están en la hoja de cada deuda o en ninguna parte.
- **Cajita de ahorro con ₡0:** hoy abre una lista vacía.
- ~~**Barras de avance:** 12, 14 o 18~~ → decidido: 18 px (punto 23).
- **¿«Ya lo pagué» (gasto del año) y «Anotar el pago» (la hoja de «Ya pagué») también en albaricoque?**
- **Bienvenida:** opina después del research. «me gustó es ver la casa más grande, tengo el sentimiento que le falta mas arte». → Research nuevo en curso (punto 30).
- **El tarrito como compañero de la persona**, el arte nuevo del camino («el del hoodie creo que no promete tanto… algo tico no suena mal») y el dibujo chico de las hojas («hay arte muy lindo que no me gustaría perder»): van al research.
- **¿Cajitas 2 × 2 también en Tu plata y Progreso?** Por ejemplo «Lo que te queda» y «Por semana» en Tu plata. No se han hecho: hay que preguntar.
- **El tarrito de Progreso** sigue grande; no se recorta en franja, porque es arte aprobado y se llena por niveles.
- **Rótulos de las demás tarjetas** (LO QUE TE QUEDA, TU MES, AHORRO DE EMERGENCIA…): siguen en mayúscula hasta que Wilmer diga otra cosa.
- **Letra del iPhone (tamaño de texto):** hoy la app no lo sigue. ¿Debería?

### Del inventario de v7.57 (7 oct; `imagenes/inventario-v757-1..4.jpg`)
Con las reglas decididas, a las hojas y pantallas que faltan les toca poco: sobre todo alinear las flechitas. El cambio grande depende de estas preguntas:
- **Datos en cajitas:** los bloques de 2 a 4 números, como los totales del historial de una deuda, el camino o «Tenés hoy» del ahorro. ¿Van en cajitas 2 × 2, como en Hoy? Recomendado: sí en esos. «Sus datos», que se edita con «Cambiar», sigue como lista.
- **Arte en las hojas:** ¿sigue chico, arriba a la derecha, o va en franja como en Hoy? Recomendado: chico. Las hojas son tareas, y la franja empuja los campos hacia abajo.
- **Barras de avance** (camino, álbum, ahorro): ¿más grandes, como la dona?
- **«Ya pagué» en «Pagos de este mes»:** son pastillas azul claro con las mismas palabras que el botón albaricoque de Hoy. Recomendado: albaricoque, porque es la misma acción con las mismas palabras.
- ~~**«Atrás»**~~ → decidido para el respaldo: arriba (punto 29). Ajustes y Armá tu plan lo llevan arriba («‹ Atrás»); la hoja del respaldo lo lleva abajo, como botón grande. Recomendado: «‹ Atrás» arriba en todas.
- **Flechitas en «Pagos de este mes»:** van pegadas al nombre de la deuda («Tarjeta BAC ›»), no en la línea de 347.

## Cómo se mide (aprendido)

- **iPhone con la app instalada:** 47 px arriba (barra de estado) y 34 abajo (rayita), según los valores de Apple; no medidos en un teléfono. Las capturas sin esas barras se rotulan como tales. Para simularlas: `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}`. Con `html{…}` y sin `!important` no se mueve nada.
- **Base de las maquetas nuevas:** la versión más nueva del prototipo, v7.57 en `proto/l-cambiar`, no la v7.55. En v7.57:
  - Tu plata trae «Tu mes».
  - «Hasta que te paguen» lleva a Tu plata, a «Cuando te pagan, en este orden». El recibo se fue.
  - Ajustes es una pantalla.
- **Para los agentes:** se les da una copia de `index.html` sin la línea `const WEBP=` y solo buscan ahí.
- **Cada medida tiene que poder fallar:** se muestra fallando una vez.

## Pantallas (v7.57) y su estado

| Pantalla | Estado |
|---|---|
| Hoy | H2 decidido, sobre v7.55: hay que pasarlo a v7.57 |
| Deudas y la dona | Decidido, sobre v7.55: hay que pasarlo a v7.57 |
| Tu plata (`vSavings`, con «Tu mes») | Falta |
| Progreso (`vProgress`: camino, tarrito, logros) | Falta |
| Hojas de todos los días: «Ya pagué» (`shPay`), pagos del mes (`shMonth`), una deuda (`shDebt`, `shHist`), plata extra (`shExtra`) | Falta |
| Armá tu plan (5 pasos, `wiz*`) | Falta |
| Bienvenida y primeras preguntas (`onb*`; la casa animada ya está aprobada) | Falta alinear |
| Ajustes (`vSettings`), respaldo (`shSync*`), gastos del año (`shYearly*`), ¿Y si…? (`shWhatIf`), álbum (`shAlbum`, `shStk`), lo básico (`shEss`), ahorro (`shFund`, `shFundLog`), camino (`shWay`) | Falta |

33. **Respuestas de Wilmer a las preguntas de la maqueta O** (9 oct, noche; página https://claude.ai/artifact/9BvTK4AHMHyUr5kZ4MwQMJ). Sus palabras: «O1a · O2c · O3c · O4c · O5a · O6c / 1 dos renglones · 2 cuenta con los días que faltan · 3 carrusel grande · 4 Por apartar · 5 dentro de las cajitas · 6 a tus deudas para el lunes».
    - **O1a:** «faltan ₡600,000» y debajo «ago 2027», sin punto (como quedó).
    - **O2c:** «Por semana» con los días que faltan hasta que te paguen. **Cambia la matemática:** va primero al spec (regla 1). Ojo de la coordinación: «lo que te queda» es el del mes entero, no lo que queda hoy; dividirlo entre los días que faltan da más por semana (₡15,000 contra ₡9,000 en el ejemplo) aunque ya se haya gastado parte. Cuadra solo si se sabe lo gastado (el PRO, 8c). Decidir con Wilmer antes de construirlo así en la app. **Wilmer (9 oct): «ok entonces no la caguemos con la 02c… pensemos en opciones que sí se puedan calcular bien y mostrar bien en ese espacio de ese tema».** O2c queda en pausa hasta que elija entre las opciones que cuadran.
    - **O3c:** carrusel con los stickers del tamaño de antes y el cuarto asomado.
    - **O4c:** «Por apartar» (inglés «To set aside») en la fila del ahorro cuando no apartaste.
    - **O5a:** el espacio era el de dentro de las cajitas (ya arreglado).
    - **O6c:** «Lo de más, a tus deudas» en vez de «Lo de más, al mes» (con su inglés de la página).

34. **Respuestas de Wilmer del 10 oct** (página «Por semana» y lista de pendientes). Sus palabras: «S1b · S2a / 1 por día · 2 con lo gastado»; «Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado. Con lo del texto pensá que el app va a ir nativa a futuro y va procesar o por lo menos ver lo que la gente gasta con su apple pay»; «s2a veo demasiado texto, no sé si con cajitas se puede simplificar»; «w14 que la bici este solo apoyada en la pared y que pase otro carro y se vaya en un hueco que está en la calle. pon lo del hueco en datos»; «w17 lo del codigo no dibuja es claude no sos el mejor haciendo imagenes, conectarse a figma o algun plugin o skill ayudaria o mejor seguir usando a gpt astra»; «w23 se arregla ya, es algo pequeño»; «necesito que arreglemos el artifact… mejor que haya una caja de texto para yo responder y así al final solo copio todo».
    - **El hueco en la calle (datos):** en la escena de la bienvenida, otro carro pasa y cae en un hueco de la calle; la bici queda apoyada en la pared, quieta. Arte de ChatGPT (regla 8).
    - **Textos:** «redondeado» en vez de «hacia abajo a la centena»; nada de «la app no ve lo que gastás» como si fuera para siempre (la app nativa podrá ver gastos).

35. **Bienvenida viva: lo que eligió Wilmer** (10 oct; página https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR). Sus palabras: «1b · 2b · 3b · 4b · 5b · 6b · 7abcdef · 8a / 7: Yigüirro, Nube, Bici del panadero, Zaguate, Cortina, Luz de ventana». Según el encargo de esa página (se confirma contra la página publicada): 1b casa al 93 % con franja de calle; 2b el carrito pasa de largo; 3b de noche sin luces, igual que de día; 4b al tocar «Empezar» la escena se acerca a la puerta y aparece el logo; 5b cielo de color detrás; 6b loop largo, unas 8 cosas; 7 las seis: yigüirro, nube, bici del panadero, zaguate, cortina, luz de ventana; 8a el carrito solo en la bienvenida por ahora. Con W14 (LENGUAJE 34) la bici queda apoyada en la pared, quieta, y un carro cae en un hueco de la calle (por confirmar si es el mismo carrito). Con T1: casas vecinas, calle, acera y cables eléctricos ticos (pájaros en los cables), y probar la casa de lado y de frente.

