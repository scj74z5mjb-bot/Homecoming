# Revisión «cajitas y texto» del PRO (v7.70) · 20 oct · versión 2

Wil, esto responde a tu nota de las 16:28Z: «hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle». Revisé una por una las 50 fotos de la tanda, el borrador del PRO (versión 6, con tus respuestas), el spec (6m, 6n.10, 6o.2, 66-Q10), LENGUAJE, el libro de decisiones de Diseño y las fotos de la maqueta Q.

**Versión 2:** la corregí después de una revisión independiente. Cambió esto: los tamaños de los números ahora salen de cómo funciona la app, las palabras las contó un programa, cada propuesta que cambia algo aprobado dice qué cambia, y hay dos hallazgos nuevos (6e y 6f). Lo técnico pasó al anexo del final.

**Nada de esto está decidido.** Cada texto nuevo, cada texto que se acorta y cada forma nueva es una propuesta para vos. **Sin fuente** quiere decir que lo propongo yo, sin una decisión tuya detrás. **Cambia lo aprobado** quiere decir que toca algo que ya aprobaste, y al lado va dónde lo aprobaste. Ninguna propuesta cambia una cuenta: cambian lo que se ve, no cómo se calcula.

## 0. La regla contra la que medí

- **La cajita (6m.2, LENGUAJE 2):** es un botón entero, con «›» arriba a la derecha y sin texto de enlace. El rótulo va arriba y el número debajo, separados 12 px. Van en 2 × 2, y en columna debajo de 360 px. Son blancas en las pestañas y celestes en las hojas. Dentro de una tarjeta van en papel con borde fino (las de la quincena y las del ahorro). En las hojas, las que no abren nada van sin «›» (66-Q6).
- **Simetría (spec l. 1346, tu nota del paso 5):** dos cajitas lado a lado tienen el mismo borde de arriba, la misma altura y el mismo tamaño de rótulo y de número. La regla la escribiste para el paso 5. La aplico a todas las parejas del PRO: eso es **sin fuente**, pero la regla es tuya.
- **Sin rótulo que repite el título** (LENGUAJE 9).
- **Menos texto** (LENGUAJE 19: «siempre me inclino a la menor cantidad de palabras»). Los bloques de 2 a 4 números van en cajitas.
- Las filas («Anotar a mano ›») y los botones («Pegar lo del banco») no tienen que ser cajitas, porque son puertas y acciones. Los cuento como «sí» si siguen la regla de las filas.

**Cómo conté las palabras:** con un programa, sobre los textos de la app y los del borrador, sin montos ni números. Donde dice «a ojo», las conté en la foto.

## 1. Lo que muestra el PRO

| # | Dónde | Foto / borrador | Qué es hoy | ¿Cajitas? | Palabras | Qué propongo |
|---|---|---|---|---|---|---|
| 1 | Tu plata · tarjeta «Lo que te queda» | p1-1; 3a.1 | tarjeta con franja, rótulo y monto | sí | 4 | Nada. |
| 2 | Tu plata · cajita «Por semana · unos ₡430,000 · con lo anotado» | p1-1, p1-3, p1-8; N2 | cajita blanca al lado de la de los días | a medias | 6 (en inglés 7; «with what you logged» va en 2 renglones) | **El número sale más chico que «10 días», el de la cajita de al lado.** No es un descuido de la maqueta. La app achica sola el número de cualquier cajita que tenga 13 caracteres o más: lo pasa de 22 a 16 px. «unos ₡430,000» tiene 13 caracteres y «10 días» tiene 7. La revisión lo midió en la foto en inglés: 14,2 px contra 18,2. El spec de la v7.66 ya lo había visto en «Por día» y lo dejó así (66-Q10). Así que igualarlos no sale gratis. Hay tres caminos: **(a)** Quitar «unos» en las cajitas que lo usan: «₡430,000» debería caber a 22 px, como «10 días» (no lo medí). La hoja ya dice que es redondeado, con el rótulo «Redondeado» (fila 13). El costo: en Tu plata ya no se lee que es redondeado. **Cambia lo aprobado: P1 A** (el texto «unos {monto}»). **(b)** Cambiar la regla de achicar. Toca todas las cajitas de la app. **(c)** Dejarlo así. **Te recomiendo la (a), y te la llevo como pregunta con foto.** Hay otro detalle aparte: los dos números quedan a distinta altura porque el rótulo de al lado va en 2 renglones. Se arregla dejando lugar para 2 renglones de rótulo en las dos cajitas, sin texto nuevo. Las cajitas de la quincena (18,6 px) están bien. |
| 3 | Tu plata · cajita «Hasta tu día de pago · 10 días · hasta el 30» | p1-1 | cajita blanca (ya está en la v7.64) | a medias | 8 | «Hasta tu día de pago» va en 2 renglones a 390 y baja el número (ver la 2). Sin texto nuevo, se arregla igual que la 2. Si querés menos texto: el rótulo «Día de pago», que ya existe y es el de la hoja del ingreso de la v7.66. En inglés, «Payday». **Cambia lo aprobado: el rótulo de 8f 2 (D3).** |
| 4 | Tu plata · la cajita de la 2 cuando faltan menos de 7 días: «Hasta el 30 · unos ₡615,000 · con lo anotado», al lado de la de los días, que termina en «hasta el 30» | p1-3; N2, K15 | dos cajitas blancas | a medias | 6 | «hasta el 30» sale dos veces en la misma fila. Propuesta **sin fuente** (la sugirió la revisión): la de la izquierda se queda con el rótulo «Hasta el 30». Solo en ese caso, la cajita de los días va sin la línea «hasta el 30». No hay texto nuevo. Retiro lo que proponía en la versión 1 (el rótulo «Con lo anotado»): la app muestra el rótulo tal como está escrito, y ese texto empieza en minúscula. **Cambia una cajita que ya está construida** (la de los días, v7.64), y solo en ese caso. |
| 5 | Tu plata · botón «Pegar lo del banco» | p1-1; 3a.1 | botón ancho celeste | sí (es una acción) | 4 | Nada de cajitas. Una duda chica: es la acción principal del PRO y va en el celeste de los botones secundarios. No lo cambio, porque los botones no se cambian sin vos (6m.10). |
| 6 | Tu plata · «Tu mes» con el PRO | p1-1, p1-10, p3-*; 3a.1, N5, K16 | lista de filas con barras de 12 px, dos «Gastaste», la fila «Esta semana anotaste», las dos cajitas de la quincena y la frase del ✓ | a medias | 50 | Ver de la 6a a la 6f. |
| 6a | «Tu mes» · línea «Gastaste ₡35,000» debajo de «Lo que te queda» | p1-1; N5 | línea gris debajo de la barra del total | no | 1 | **En la misma tarjeta salen tres cifras de gasto distintas:** «Gastaste ₡6,450» (de lo básico), «Gastaste ₡35,000» (lo que se resta de lo que te queda) y «Esta semana anotaste ₡41,450». Las tres son ciertas, pero juntas confunden. Propuesta **sin fuente**: quitar la línea «Gastaste» del total. La barra se queda, y el número vive en la hoja «Por semana» como «Lo gastado». La línea «No alcanza por…» se queda para cuando lo anotado pasa de lo que te queda. **Cambia lo aprobado: N5 (P1 A, T22 A).** |
| 6b | «Tu mes» · fila «Esta semana anotaste ₡41,450 ›» | p1-1; N4 | fila con el monto pegado al texto | no | 3 (5 con «1 sin grupo») | Propuesta **sin fuente**: dos cajitas de papel con borde fino, como las de la quincena. Una es «Esta semana · ₡41,450 ›» y abre la hoja «Esta semana». La otra sale solo si hay gastos sin grupo: «Sin grupo · 1 ›», y abre la misma hoja. Sin gastos sin grupo queda una sola cajita ancha. Los dos rótulos ya existen. Se van «Esta semana anotaste…», «1 sin grupo» y «N sin grupo»: tres textos menos y ninguno nuevo. **Cambia lo aprobado: PF-TXT A** (esos tres textos). |
| 6c | «Tu mes» · la frase «El ✓ aparece solo cuando anotás el pago o lo que apartaste.» | p1-1, p1-10, p3-* | párrafo al final de la tarjeta | no | 11 | Con el PRO queda **debajo de la quincena**, lejos de los ✓ que explica. En las fotos de P1 y P3 no hay ningún ✓ a la vista. Propuesta: que vaya justo debajo de «Lo que te queda», antes de las piezas del PRO (sin texto nuevo). Para menos texto: que salga de «Tu mes» y quede solo en el recorrido (**sin fuente**; ver A2). |
| 6d | «Tu mes» · fila «Ahorro de emergencia · Por apartar · lo que puedas» | p1-1 | fila; el monto es «lo que puedas», en negrita y en 2 renglones | a medias | 8 | Es de la app de hoy (v7.65.1), no del PRO. El detalle: «lo que puedas» ocupa 2 renglones en la columna de los montos y desalinea la fila. Ver A2. |
| 6e | «Tu mes» · «Te llega al mes» en inglés: «What comes in each month» | p1-1 en inglés | primera fila de la lista | a medias | 5 (en inglés) | En inglés va en 2 renglones a 390, y es la primera fila de la lista. Propuesta **sin fuente**: «Monthly income» solo en esta fila. El español no cambia, y el campo de Ajustes con el mismo texto tampoco. **Texto nuevo** (solo en inglés). Es de la app de hoy, pero se ve en todas las fotos del PRO. |
| 6f | «₡650,000» repetido | p1-1, p1-2 | el mismo monto en la tarjeta de arriba y al final de «Tu mes». Al abrir «Por semana» sale una tercera vez, en la hoja | — | — | La revisión lo contó tres veces en la misma vista. En la pantalla de Tu plata sola yo lo veo dos veces, y la tercera es la de la hoja, que se abre encima. Propuesta **sin fuente**: la tarjeta es la respuesta y la fila es el resultado de la resta, así que las dos se quedan. La de la hoja se va con la 13. |
| 7 | «Tu mes» · cajitas «Del 1 al 15» y «Del 16 al fin de mes» | p1-1, p1-10, p3-1 a p3-5; N6, N7 | dos cajitas de papel con borde fino | sí, con detalles | 12 (en inglés 14) | Tres detalles. (a) «Del 16 al fin de mes» va en 2 renglones, y su número queda unos 19 px más abajo que el de la izquierda (medido a ojo en la foto). Va contra la simetría. (b) En inglés, «16th to end of month» queda a unos 5 px de la «›» (lo midió la revisión). «Money in and out», en la cajita del ahorro, que es de hoy, también queda muy cerca; esa no la medí. (c) «queda, con lo anotado» sale aunque no hayas anotado nada (foto p3-3; ya estaba dicho en la tanda). Propuesta **sin fuente**: debajo de los dos números, solo «queda». Se va «queda, con lo anotado», que es un texto menos; lo que se restó lo dice la hoja de la quincena. **Cambia lo aprobado: P1 A** (ese texto entró hoy). Si lo preferís, se puede dejar y que salga solo cuando lo anotado ya restó algo (sin texto nuevo). (a) y (b) se arreglan sin texto. |
| 8 | Debajo de la quincena · «Esta quincena no alcanza por ₡50,000.» y «Pasá ₡50,000 de la otra quincena.» | p3-2 (lo que elegiste: P3 1 A y 2 B); N9, N10 | dos frases seguidas, más la del ✓ | no | 10 (21 con la del ✓) | **El mismo monto dos veces, en dos frases, debajo de una cajita que ya dice −₡50,000.** Propuesta: cuando sale «Pasá…», no sale «no alcanza». «Esta quincena no alcanza por…» sale solo cuando la otra quincena tampoco alcanza, y ahí es la única frase. No hay texto nuevo. **Cambia lo aprobado: P3 renglón 1 A**, en ese caso. Vuelve a vos con foto. |
| 9 | Fila «Anotar a mano ›» | p1-1, p2-a; P2 A | fila al final de Tu plata | sí (fila) | 3 | Nada. |
| 10 | Fila «Presupuesto PRO · Activo ›» | p1-1; E3 | fila | sí (fila) | 3 | Nada. |
| 11 | Fila con el PRO apagado, «[PRO] Anotá lo que gastás ›» | p1-9a (de noche); E3, E4 | fila con la etiqueta de 44 | sí (fila) | 5 | Nada de cajitas. El aro de la etiqueta se ve bien de noche (Q9). |
| 12 | Hoja del PRO | p1-9b (de noche); E5 | etiqueta de 72, título, **tres frases**, una caja punteada grande con el precio en 2 renglones, dos botones | no | 40 (con la etiqueta, el título, el precio y los dos botones) | Propuesta **sin fuente**: queda una sola frase, «Anotá lo que gastás y mirá cuánto te queda por semana.». Se van «Tu mes en barras, grupo por grupo.» y «Si te pagan por quincena, lo de cada una.». El precio queda en una línea gris chica, sin la caja punteada, con el mismo texto. De 40 a 24 palabras. **Cambia lo aprobado: los textos (PF-TXT A) y la forma de la pantalla 3 del borrador (3a.3), que es la de la caja punteada.** |
| 13 | Hoja «Por semana» | p1-2 (español e inglés); N3 | 5 cajitas celestes (la quinta, ancha) y **dos frases** debajo; líneas chicas en cuatro cajitas | a medias | 53 (con el título) | Fuentes: S2 (10 oct: «s2a veo demasiado texto, no sé si con cajitas se puede simplificar. Siento que sí.»). También O10b A (13 oct): la hoja «Por día» perdió la frase de arriba, y es la misma idea. (a) La cajita ancha «Por semana» repite el título de la hoja (LENGUAJE 9). (b) «Lo que te queda» repite el número grande de Tu plata (ver 6f). (c) En inglés, «What you have left» y «You have left today» van en 2 renglones y desalinean los números. Propuesta, 2 × 2 parejo: «Lo gastado · −₡35,000» y «Te queda hoy · ₡615,000» arriba; «Por día · ₡61,500 · entre 10 días» y «Redondeado · ₡430,000» abajo. Si no elegís la (a) de la 2, la última dice «unos ₡430,000». «Redondeado» es el rótulo de la hoja «Por día» de la v7.66, así que las dos hojas se leen igual. Se van «de lo que te queda», «por 7, redondeado» y «Lo que te queda en el mes, menos lo gastado, repartido hasta que te paguen.». La otra frase se acorta a «De lo básico solo cuenta lo que te pasés.» / «From your essentials, only what goes over counts.» (**texto nuevo**). De 53 a 22 palabras (en inglés, 21). Costo: la cuenta ₡650,000 − ₡35,000 ya no se ve entera dentro de la hoja. **Cambia lo aprobado: P1 A** (los textos de N3). |
| 14 | Hoja «Esta semana» | p1-7, p2-c; 3a.5 | lista de gastos con **dos botones por fila** («Cambiar» y «Quitar»), sin total arriba, y «Pegar lo del banco» abajo | no | 2 por fila, más 2 botones por fila | Propuesta **sin fuente**: arriba, el total de la semana en grande, como el monto grande de la hoja del gasto. Si hay gastos sin grupo, una cajita celeste «Sin grupo · 1». Cada fila se toca entera, lleva su «›» y abre la hoja del gasto, que ya tiene «Quitar» y el grupo. Se van los dos botones de cada fila: con 5 gastos son 10 botones menos. No hay texto nuevo. Costo: quitar un gasto pide un toque más, y la confirmación sigue. **Cambia lo aprobado: la pantalla 5 del borrador (3a.5: «Cambiar» y «Quitar» en cada fila) y T11 A (cómo se quita y se cambia un gasto).** |
| 15 | Confirmación «¿Quitar este gasto de ₡6,450?» | p1-7; T11 A | hoja chica con «Cancelar» y «Quitar» en rojo | sí | 6 | Nada. |
| 16 | Hoja del gasto | p4-1, p4-2 (y p4-3, p4-4 de C); 3a.4, P4 A | comercio, monto grande, fecha, «Grupo» con 4 botones de ancho distinto, frase, «Quitar» y «Listo» | a medias | 11 con grupo · 19 sin grupo (sin contar la fecha) | (a) Los cuatro grupos van en botones de anchos distintos: 2 + 2 en español, 3 + 1 en inglés. Propuesta: 2 × 2, todos del mismo ancho. (b) La frase queda a unos 10 px de los botones (a ojo): que sean 16 px. (c) Sin grupo, «Ya cuenta. Si no elegís un grupo, queda sin grupo.» pasa a «Ya cuenta, sin grupo.» / «It already counts, without a group.». Es **texto nuevo sin fuente** y baja de 10 a 4 palabras. Con grupo queda «Ya cuenta.», como elegiste. **Cambia lo aprobado: el texto de PF-TXT A y lo que P4 A dejó para el caso sin grupo.** |
| 17 | Hoja «Anotar a mano» | p2-hoja, p1-4, p1-5, p5-b; 3a.6 | título, aviso en negrita cuando aplica, campo, grupos, «Anotar» | sí (es un formulario) | 13 (más 8 o 10 del aviso) | Solo el punto (a) de la 16: los grupos en 2 × 2 parejo. Hoy en inglés quedan «Food · Bus fares or gas · Bills» en un renglón y «Little treats» sola abajo. |
| 18 | Hoja «Pegar lo del banco» (P5 A) | p5-a (de día y de noche) | título, instrucción, cuadro, «Anotar» | sí (es un formulario) | 11 | Nada. |
| 19 | Hoja del ingreso con el PRO | p1-6 (español e inglés); E22, 3a.10 | **la hoja vieja de la v7.65.1**: campo, párrafo largo, la pregunta «¿Cada cuánto te pagan?», campo del 1 al 15, aguinaldo con dos frases, «Guardar» y «Atrás» | no | unas 50 (a ojo) | La foto no muestra lo que se va a construir. En la v7.66 esta hoja ya tiene cajitas y «Cambiar» (H1 A, 6o.2), y se van el párrafo largo y las frases del aguinaldo. Propuesta **sin fuente** sobre esa hoja: con el PRO, una cuarta cajita «Del 1 al 15 · ₡700,000», para que queden 2 × 2: «Cada mes» y «Día de pago» arriba, «Del 1 al 15» y «Aguinaldo» abajo. Para «Cambiar» hay dos opciones, cada una con su foto. **A (la recomiendo):** se queda la pregunta «¿Cada cuánto te pagan?», con «Una vez al mes» y «Por quincena», como la aprobaste hoy. Con «Por quincena» aparece el campo «Lo que te llega del 1 al 15». No hay texto nuevo. Queda el detalle de los dos ingleses de «Por quincena»: «By paycheck» en las cajitas y «Twice a month» en la pregunta. **B (sin fuente):** sin la pregunta, solo el campo «Lo que te llega del 1 al 15». Vacío quiere decir una vez al mes. Son tres textos menos. Lo que cuesta, dicho claro: es una regla escondida. Nada en la pantalla dice que dejarlo vacío es «una vez al mes», y para pasar de quincena a una vez al mes hay que saber que se borra el campo. Es menos claro para gente sin educación financiera, y por eso recomiendo la A. **La línea «Si te pagan por quincena, sumá las dos.»** (aprobada con la hoja de la v7.66, 6o.2 a) se queda en «Cambiar» con las dos opciones, porque dice cómo llenar «Cada mes». Con el PRO y la quincena anotada, propongo que salga de la hoja cerrada, porque la cuarta cajita ya muestra la quincena: 8 palabras menos (**sin fuente**; **cambia lo aprobado: 6o.2 a**, solo en ese caso). **Tiene que verse en foto sobre la hoja de la v7.66.** |
| 20 | Hoja de la quincena | no está en la tanda; foto de la maqueta Q; N8, T20 A | dos bloques de filas (Entra, Sale, Lo gastado, Queda), con «Pasá…» entre los dos | a medias | poco texto (a ojo) | Hay poco texto, pero va sin cajitas y con «Pasá…» metido en el primer bloque. Propuesta **sin fuente**: cada quincena en su caja celeste, con su rótulo («Del 1 al 15», «Del 16 al fin de mes») y sus filas adentro, como la caja de «Cuánto va a cada deuda». «Pasá…» va una sola vez, debajo de las dos (es la misma frase que va debajo de las cajitas, T20 A). No hay texto nuevo. |
| 21 | Recorrido de Tu plata con el PRO | p1-8 | tarjeta del recorrido | no aplica | 32 (36 con el título) | Corrijo la versión 1: la frase corta que proponía perdía «para lo que no está en lo básico», que la v7.66 mantiene en su versión sin el PRO. Hoy las dos ya dicen lo mismo, y solo cambia el final: sin el PRO, «…y cuánto es por día.»; con el PRO, «…y cuánto es por semana con lo que anotaste.». Las dos siguen con «Tu ahorro de emergencia sigue aquí, más abajo.». **A:** dejarlas así, sin cambios (32 y 28 palabras). **B:** quitar la frase del ahorro en las dos (quedan en 24 y 20). **Cambia lo aprobado: O10 A y P1 A.** Me inclino por la A: con el PRO, el ahorro queda todavía más abajo, y esa frase es la que avisa que sigue ahí. |
| 22 | Puerta 11b en «Lo básico» («Anotá lo que gastás ›») | no está en la tanda; 3a.11, T18 A | fila | no la vi | — | No la pude ver. Si es una fila con «›», cumple. |
| 23 | Aviso «Anotado: ₡6,450» | no está en la tanda; N11, T17 A | aviso que se va solo | no aplica | 1 | No lo vi. |

**Cuenta del PRO:** 29 elementos (las 23 filas, más las 6 de la 6a a la 6f).
- **Cumplen:** 1, 5, 9, 10, 11, 15, 18 y 23, más la 17 salvo los grupos.
- **No cumplen o cumplen a medias: 18.** Son la 2, 3, 4, 6a, 6b, 6c, 6d, 6e, 6f, 7, 8, 12, 13, 14, 16, los grupos de la 17, la 19 y la 20.
- La 21 tiene mucho texto, pero no es una pantalla de cajitas. La 22 no la vi.

## 2. Pantallas de la app de hoy que salen en la tanda

| # | Dónde | Foto | Qué es hoy | ¿Cajitas? | Palabras | Qué propongo |
|---|---|---|---|---|---|---|
| A1 | P6 · «Ya pagué» (compra a cuotas, con un pago mayor que el saldo) | p6-hoy, p6-a | título, nombre, «Total pagado» con su campo, aviso rojo, dos cajitas celestes, la frase de lo que pagás por encima de los intereses, fila «Cambiar la fecha / Fecha: 20 de octubre de 2026», botón albaricoque, frase final | sí (las dos cajitas) | unas 35 (a ojo) | (a) La fila de la fecha dice «fecha» dos veces: «Cambiar la fecha» y, debajo, «Fecha: 20 de octubre de 2026». Propuesta: debajo, solo «20 de octubre de 2026», en español y en inglés. Es **un texto que cambia**. **Cambia lo aprobado: el resumen de la fila cerrada, 6n.10 h del spec de la v7.66** (la revisión dice que se decidió el 20 oct; no encontré la hora). (b) Con P6 A, las dos cajitas en «—» y sin esa frase: bien, es menos texto. (c) «Homecoming nunca mueve plata, solo anota.» se queda: da confianza y la aprobaste. |
| A2 | P7 · «Tu mes» sin el PRO | p7-a-por-pagar, p7-a-pagadas-1-de-3, p7-b | lista de 5 filas con su línea chica, el total y la frase del ✓ | no | unas 45 (a ojo) | **Es una pregunta para vos, con dos fotos.** **A, filas recortadas:** se quitan «Casa, comida, pasajes y recibos» (debajo de «Lo básico»), «Una parte cada mes» (debajo de «Gastos del año») y «al mes» debajo de −₡60,000. La frase del ✓ pasa al recorrido. De unas 45 palabras a unas 25 (a ojo). **Cambia lo aprobado: textos que hoy están en la app.** **B, en cajitas** (**sin fuente**): 2 × 2 de papel con «Lo básico», «Tus deudas», «Ahorro de emergencia» y «Gastos del año», «Te llega al mes» arriba y «Lo que te queda» abajo. **Lo que respalda las filas:** PF4 B (12 oct: «no sé si hay que rediseñar tu plata la verdad. vamos bien») y L32 10b (9 oct: «El mes con una barra por grupo…»). Corrijo la versión 1: L32 2c no elige filas. Es tu nota sobre el estado de cada salida y el texto de la fila del ahorro («2c estado en cada salida y cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia»). Y tu nota de hoy la escribiste mirando estas fotos, donde «Tu mes» es el bloque más grande sin cajitas. Por eso no la doy por cerrada. Mi inclinación es la A, y te digo por qué con mis palabras: «Tu mes» es una resta que se lee de arriba abajo (lo que te llega, menos lo que sale, da lo que te queda). En 2 × 2 se pierden el orden de la resta y el signo de cada monto. Pero la decidís vos con las dos fotos. |
| A3 | P8 · Progreso, la tira de logros | p8-hoy-progreso | tira de stickers con su nombre y lo que falta, más la fila «Tu álbum 8 de 26 ›» | sí (es el álbum) | 3 por sticker (a ojo) | La forma está bien. El «faltan ₡1» se arregla con tu P8 A. |
| A4 | P8 · Tu plata, el ahorro en el último paso | p8-hoy-tu-plata | monto grande, barra, «Agregué» y «Usé», cajitas «Tres meses: listo · ₡30,322» y «Entradas y salidas · 3» | sí | 12 (a ojo) | **Se ven dos montos casi iguales: ₡30,321 arriba y ₡30,322 en la cajita.** La tanda explica por qué: la meta se redondea hacia arriba. Igual se ve descuidado. Propuesta **sin fuente**: en el último paso, la cajita dice «Tres meses: listo» con un «✓» de número, sin repetir el monto. No hay texto nuevo. **Cambia lo aprobado: 6n.5 h** («la cajita sigue como hoy»). |
| A5 | Tu plata · «Gastos del año» vacío (sale en las fotos de P1 y P2) | p1-1, p2-a | rótulo, título de 2 renglones, párrafo de 16 palabras, botón «+ Agregar un gasto del año» | no | 31 (con el botón) | Propuesta **sin fuente**: quedan el rótulo «GASTOS DEL AÑO» y el botón. El título «Los que llegan una vez al año» se va, porque dice casi lo mismo que el rótulo (LENGUAJE 9). El párrafo se acorta a «Marchamo, Riteve, clases, regalos de diciembre.» / «Car tax, inspection, school start, December gifts.» (**texto nuevo**). De 31 a 14 palabras. A 320, el «+» del botón queda casi pegado al borde: hay que revisarlo. Con gastos anotados no lo vi. |
| A6 | Tu plata · el subtítulo «Lo que te queda, qué hacer el día de pago, y tu ahorro de emergencia.» | p1-1 | frase debajo del título de la pestaña | no aplica | 15 | Prioridad baja. Con el PRO la pestaña ya es muy larga. Si querés: «Lo que te queda y tu ahorro.» / «What you have left and your savings.» (**texto nuevo sin fuente**, 7 palabras). |

**Cuenta de la app de hoy:** 6 elementos. **5 no cumplen o les sobra texto** (A1, A2, A4, A5, A6). La A3 cumple.

**Total: 23 de 35 elementos fallan** (18 del PRO y 5 de la app de hoy).

## 3. Qué cuesta cada propuesta

Ninguna cambia una cuenta: las pruebas de la matemática no cambian. Lo que cambia es lo que miden las pruebas de pantalla. El detalle técnico está en el anexo.

| Propuesta | Textos nuevos o cambiados | Textos que se van | Qué prueba cambia | ¿Cambia lo aprobado? |
|---|---|---|---|---|
| 2, 3, 7a, 7b · simetría y «›» | 0 | 0 | una nueva: mismo borde, alto, tamaño y línea de números en cada pareja, en 4 anchos, español e inglés, día y noche, con las dos letras; vista fallar con la maqueta de la tanda | no (es tu regla) |
| 2 (a) · sin «unos» | 0 | 1 («unos {monto}») | la de la cajita «Por semana» y la de la hoja | sí, P1 A |
| 3 · «Día de pago» | 0 | 0 | las que miran el rótulo de Tu plata | sí, 8f 2 |
| 4 · sin «hasta el 30» repetido | 0 | 0 | la foto 3 de P1 y su caso | sí, la cajita de la v7.64 |
| 6a · sin «Gastaste» en el total | 0 | 0 | el caso del total | sí, N5 |
| 6b · cajitas «Esta semana» y «Sin grupo» | 0 | 3 | los casos de N4 | sí, PF-TXT A |
| 6c · la frase del ✓ | 0 | 0 (1 si sale) | el orden de «Tu mes» (probable; no lo corrí) | no |
| 6e · «Monthly income» | 1 (solo en inglés) | 0 | la del idioma | no |
| 7c · solo «queda» | 0 | 1 | el caso de N7 | sí, P1 A |
| 8 · una sola frase bajo la quincena | 0 | 0 | los casos de P3 | sí, P3 1 A |
| 12 · hoja del PRO más corta | 0 | 2 | la foto de la hoja | sí, PF-TXT A y 3a.3 |
| 13 · «Por semana» en 2 × 2 | 1 | 3 | los casos de N3 | sí, P1 A |
| 14 · «Esta semana» sin botones por fila | 0 | 0 | quitar y cambiar desde la hoja | sí, 3a.5 y T11 A |
| 16 · grupos parejos y «Ya cuenta, sin grupo.» | 1 | 0 | el caso de P4 | sí, PF-TXT A y P4 A |
| 19 · cuarta cajita (A) o sin la pregunta (B) | 0 | 0 con A · 3 con B | los casos de E22 | con B, sí (P1 A); la línea de la quincena, 6o.2 a |
| 20 · hoja de la quincena en cajas | 0 | 0 | el caso de N8 (solo la forma) | no |
| 21 · recorrido (A igual, B corto) | 0 con A · 2 con B | 0 | la del recorrido | con B, sí (O10 A y P1 A) |
| A1 · la fecha sin «Fecha:» | 1 | 0 | la de «Ya pagué» que lea esa fila (probable) | sí, 6n.10 h |
| A2 · «Tu mes» (A filas recortadas, B cajitas) | 0 | 2 o 3 con A | el orden de «Tu mes» (probable) | sí, textos de hoy |
| A4 · «✓» en el último paso | 0 | 0 | el caso de P8 | sí, 6n.5 h |
| A5 · «Gastos del año» vacío | 1 | 1 | la del idioma | no (es de hoy, sin decisión de forma) |
| A6 · subtítulo | 1 | 0 | la del idioma | no |

Con todo lo de arriba:
- **Textos nuevos o cambiados:** 6, u 8 con la B del recorrido.
- **Textos menos:** entre 11 y 18, según lo que elijas en la 6c, la 19 y la A2.

Cada texto nuevo va en español y en inglés a la vez (regla 7).

## 4. Lo que no pude ver, y las dudas

- **No vi:**
  - la hoja de la quincena con el PRO de la v7.70 (solo la de la maqueta Q);
  - la puerta 11b en «Lo básico» y el aviso «Anotado»;
  - Tu plata con el PRO apagado, de día;
  - «Gastos del año» con gastos anotados;
  - la hoja del ingreso de la v7.66, que todavía no está construida;
  - «Tu mes» con el PRO y deudas pagadas a medias.
- **No comprobado en iPhone, ni en Safari, ni en el visor de claude.ai.** Todo sale de capturas de Chromium con la letra Inter a 390 px, y algunas a 320. Con la letra del iPhone, los renglones que se parten pueden ser otros.
- **Los tamaños de los números** salen de cómo la app achica los números largos. La medida en la foto (14,2 contra 18,2 px) y los 5 px de la «›» son de la revisión, no míos. Los 19 px de la 7 y los 10 px de la 16 los medí a ojo.
- **«₡650,000» tres veces:** la revisión lo vio tres veces en la misma vista. En la pantalla de Tu plata sola yo cuento dos; la tercera sale cuando se abre la hoja «Por semana».
- **El arte de la billetera en las hojas,** de noche, se ve con los colores de día (p5-a-vacia-noche, p5-b-noche). Puede ser que ese dibujo no tenga versión de noche; no lo revisé.
- **Duda de fondo, «Por día» en la hoja «Por semana»:** sin el PRO, «Por día» (v7.66) reparte entre los días del período y redondea a la centena. En la hoja del PRO reparte entre los días que faltan y no redondea. Es la misma palabra con dos cuentas. No lo arreglo aquí; lo dejo dicho.
- **«Tu mes» en cajitas (A2, B)** no tiene ninguna decisión tuya detrás.
- **Lo que vi del PRO es una maqueta:** la v7.65.1 con las piezas de la maqueta Q. No es la app.

## 5. Lo que funciona

- Las cajitas de la quincena y las del ahorro, en papel con borde fino, se leen bien de día y de noche (p1-10, p8).
- «Ya pagué», con sus dos cajitas celestes y en «—» con P6 A, es la pantalla más limpia de la tanda.
- Las hojas de formulario («Anotar a mano», «Pegar lo del banco») tienen poco texto y un solo botón.

## 6. Lo más importante primero

1. **«Tu mes» con el PRO** (6a, 6b, 6c, 6f y 8): tres cifras de gasto distintas, dos frases con el mismo monto, la frase del ✓ fuera de lugar y ₡650,000 repetido. Es lo que más se ve y lo que más confunde.
2. **«Tu mes» sin el PRO, ¿filas o cajitas?** (A2): es una pregunta para vos, con dos fotos (A, filas recortadas; B, cajitas). Me inclino por la A, por la resta de arriba abajo. Pero tu nota de hoy la escribiste mirando este bloque, que es el más grande sin cajitas.
3. **La hoja del ingreso** (19): la foto es del diseño viejo. Lo que se construya tiene que verse sobre la hoja con cajitas de la v7.66, con las dos opciones de «Cambiar» en foto. Recomiendo la A, porque la B esconde una regla.
4. **La hoja «Por semana»** (13): 53 palabras, un rótulo que repite el título y 5 cajitas disparejas. En 2 × 2 queda en 22.
5. **La hoja «Esta semana»** (14): dos botones por gasto y sin total.
6. **La simetría de las parejas de cajitas** (2, 3 y 7): el número chico de «Por semana» lo achica la app sola. La salida que recomiendo es quitar «unos», y va como pregunta con foto.

## Anexo · para quien construye

Wilmer, esto no hace falta que lo leás: es para el chat que construye la v7.70.

**Del código de la v7.65.1:**
- `cajita()` le pone clase `xl` (1rem = 16 px) a todo número de 13 caracteres o más, y `lg` (1.125rem = 18 px) a los de 11 o 12. El número normal es 1.375rem (22 px). Después, `fitCajitas()` vuelve a medir: quita `lg`/`xl` y los pone si el número no cabe. Con la (a) de la 2, «₡430,000» (8 caracteres) no lleva clase y debería quedar a 22 px si cabe en la media columna; no lo medí.
- `.cajita .eyebrow` tiene `text-transform:none` y no hay `::first-letter`. El rótulo sale tal como está en el diccionario; por eso `pp_logged` («con lo anotado») no sirve de rótulo.
- 66-Q10 del spec de `proto/v766` ya anotó lo de `fitCajitas` en «Por día».

**Claves por propuesta:**
- 2 (a): sale `px_wk_about` de la cajita y de la hoja.
- 3: `eb_until` → `f_payday` («Día de pago», la misma de la hoja del ingreso de 6o.2).
- 4: la cajita de los días esconde `until_day` cuando la de al lado usa `pp_until`.
- 6a: `pp_spent_amt` sale solo del total; se queda en lo básico.
- 6b: salen `pf_week`, `pf_nog_1` y `pf_nog_n`; se usan `pf_wk_h` y `pf_nog`.
- 6c: `mn_o_hint`.
- 6e: `brk_income` en inglés; `f_salary` no cambia.
- 7c: sale `pf_q_left_log`; se queda `pf_q_left`.
- 8: `pf_q_short` solo cuando no sale `pp_move`.
- 12: salen `pp_off_2` y `pp_off_3`; `pp_off_price` sin la caja.
- 13: salen `pp_spent_sub`, `pp_x7` y `pp_s2a_b`. `pp_s2a_n` cambia de texto. `mn_left_eb` sale de la hoja (la clave se sigue usando). Se reusa `day_round`.
- 16: `pf_a_hint` cambia de texto.
- 19: `pp_q1` como cuarta cajita y `pp_q_first`. Con B salen `pp_q_ask`, `pp_q_m` y `pp_q_q`. `ing_quin` se queda en «Cambiar».
- 21: `ct_mn1_b` (v7.66) y `pp_ct_mn1_b`.
- A1: `yp_sum_cuo` pasa de «Fecha: {date}» a «{date}».
- A2 (A): `mn_o_ess_s`, `mn_o_year_s` y, si se va, `mn_o_hint`.
- A5: `yearly_empty` cambia de texto; sale `yearly_h` si nadie más la usa.
- A6: `sav_lead`.

**Pruebas:**
- La de simetría va en `v770test.py`. Corre a 320, 360, 390 y 440, en español e inglés, de día y de noche, con la letra del contenedor y con `FONTCONFIG_FILE=$PWD/letra-angosta.conf`. Se ve fallar con la maqueta de la tanda.
- Otras que pueden cambiar (probable; no las corrí):
  - el rótulo de Tu plata: `v764test.py`, `hoytest.py`;
  - el orden de «Tu mes»: `rtest`, `v734test`;
  - el resumen de «Ya pagué»: `v765test`.
- Cada texto nuevo entra al I18N en español e inglés en el mismo commit; la prueba de paridad lo verifica.
- `mathcheck.py` y `procheck.py` (los dos que nombra el borrador; `procheck.py` y `v770test.py` todavía no existen) no cambian.

**Conteo de palabras:**
- El script está en `/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/cuenta/cuenta.py`.
- Lee el diccionario de `proto/v766` y de la v7.65.1 (sin la línea del arte), los textos de `ed_p.py` y la tabla 3b del borrador.
- No cuenta montos, números ni `{marcadores}`.

## Skills

- **Usé el de crítica de diseño:** primera impresión, jerarquía, consistencia, lo que funciona y prioridades.
- **Dejé fuera su parte de accesibilidad:** no medí contrastes ni tamaños de toque. No era lo que pediste, y con las fotos no se miden bien.
- **El de textos de interfaz aplicaba a medias:** no lo cargué. Los textos propuestos los escribí con las reglas de la app: voseo, menos palabras y nada de frases armadas con pedazos.

## Cómo llegué aquí

- **Qué supuse:**
  - que tu nota vale para todo lo que muestra el PRO, también para las piezas de hoy que salen en las fotos;
  - que la regla de simetría del paso 5 vale para cualquier pareja de cajitas;
  - que una fila o un botón no tienen que ser cajitas.
- **Qué pesé más:** tus palabras de LENGUAJE (2, 9, 18 y 19) y la nota de hoy. Por eso casi todo quita texto en vez de agregarlo. Donde pude, usé textos que ya existen.
- **Qué corregí de la versión 1:**
  - medí a ojo lo que la app decide en código (el tamaño del número);
  - propuse un rótulo que en la app saldría en minúscula;
  - cité mal la 2c;
  - conté palabras a ojo y con errores (la hoja del PRO y la de «Por semana» tenían más palabras de las que dije);
  - no marqué varias propuestas que cambian lo que ya aprobaste.
- **Dónde tengo dudas:**
  - «Tu mes» en filas o en cajitas: es tuya, con fotos;
  - si quitar «unos» se entiende sin la palabra «redondeado» en Tu plata;
  - si quitar textos que aprobaste hoy te parece bien: por eso cada uno vuelve a vos.
- **Sesgos:**
  - al revisar busco fallas, así que pude contar como «a medias» cosas que en el iPhone se ven bien;
  - todas las fotos son de Chromium;
  - también pesó que la revisión ya traía varias propuestas, y las adopté (la de la 2 y la de la 4). Las comprobé en el código antes de escribirlas.
