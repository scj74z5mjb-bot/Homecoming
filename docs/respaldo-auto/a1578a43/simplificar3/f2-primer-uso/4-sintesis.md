# Primer uso · síntesis para Wilmer (abanico A / B / C)

2026-09-30. Frente «Primer uso» de simplificar3. Junta la propuesta (`1-propuesta.md`), las dos pruebas simuladas (`2-p-mayor.md`, la tester; `2-p-hija.md`, la hija) y la crítica (`3-critica.md`). Nada del repo se tocó. Son propuestas: el spec cambia primero y lo aprobás vos.

La palabra que manda es **intuitivo**: que la persona sepa qué tocar sin leer. Cada variante se juzga primero por eso.

---

## 0. En una pantalla

| | A · Mínima | B · Primero las horas | C · Guiada |
|---|---|---|---|
| En una frase | Lo mismo de hoy, pero no se rompe | Dos números y ves tus horas; «cuánto pagás» después, y te dice cuándo terminás | Lo de B hasta las horas, y Hoy arranca con una sola tarjeta: «Hoy hacé esto» |
| ¿Sabe qué tocar al llegar a Hoy? | No (las dos pruebas) | No (las dos pruebas) | **Sí (las dos pruebas)** |
| ¿Entiende las preguntas? | A medias | Sí | Sí |
| Palabras antes de hacer nada | 553 → 528 | 553 → 370 | 553 → 203 |
| Tester (mayor, renta) | Solo como parche | Buena hasta «5 meses», después perdida | **La prefiere**, con 4 condiciones |
| Hija (muchas cuotas) | No le cambia nada | El mejor número («terminás en…»), perdida en Hoy | **La prefiere**, con 3 condiciones |
| Qué se pierde (crítica) | Casi nada; tampoco gana lo que pediste | La nota honesta de la tasa; los dos avisos de la pregunta 3; el recorrido sin nada en su lugar | Todo lo de B más un estado nuevo (deuda sin pago) que la app maneja mal; depende de 4 frentes |
| Riesgo | Bajo | Medio | Alto |
| Mueve el diseño | Sí (poco) | Sí | Sí |
| Esfuerzo | Chico | Medio | Grande |
| Mejor captura | `A/capturas/01b-bienvenida-telefono-en-ingles-430-dia.png` | `B/capturas/07-asi-terminas-430-dia.png` | `C/capturas/06-hoy-paso-1-430-dia.png` |

Las tres comparten: píldora de idioma arriba (siempre visible), señal «Más abajo», casa más chica en pantallas bajas. Todo marcado como cambio de diseño que aprobás vos.

---

## 1. Variante A · «Mínima: lo mismo, pero no se rompe»

**Qué cambia.** Todo queda igual (mismas 6 pantallas, mismos textos aprobados, recorrido de 4 tarjetas). Se arreglan cuatro golpes: el idioma pasa a una píldora arriba que siempre se ve; el recorrido se pega a lo que ilumina, no se cierra si tocás una pestaña y vuelve si cerrás la app a medias; aparece «Más abajo» cuando la pantalla sigue; y la pregunta 3 deja de decir «salario neto» («Lo que te entra en un mes normal: salario, pensión, alquileres o lo que sacás de tu negocio»).

**Qué dijo la tester.** Entendió a medias. Lo que sí la ayuda: la píldora «Español» (probablemente la toca, no lo promete), «Más abajo», y que la pregunta 3 la nombre a ella («alquileres»). Lo que sigue igual: «plan» tres veces antes de que exista un plan, «horas de tu trabajo» cuando no trabaja, la nota de la tasa en 13 px que no lee, «Vence el 15» sin haber puesto un día, y al llegar a Hoy «Ya pagué» azul primero sin haber pagado. Si toca afuera del recorrido y no pasa nada, piensa que el teléfono se pegó. «Me sirve como parche esta semana; no me sirve para quedarme sola con la app.»

**Qué dijo la hija.** No le cambia nada: el recorrido lo salta igual; en Hoy el primer botón azul sigue siendo «Ya pagué» y lo toca por reflejo; «01 Armá tu plan» queda abajo. Vio dos detalles: a 320 con el teléfono en inglés la pastilla dice «Más abajo» en español (es de la maqueta; en código va con las dos versiones), y la píldora queda apretada contra el logo a 320.

**Qué se pierde.** Casi nada respecto a hoy, y ese es el punto: no gana lo que pediste (intuitivo, mucho menos texto). Un detalle: el texto nuevo de la pregunta 3 quita la única línea que dice para qué se pide el ingreso («Con esto sabemos cuánto vale una hora de tu trabajo»). «Más abajo» tapa el último botón a 320 en varias pantallas (arreglo simple: que no se ponga encima de un botón). Bloquear la capa sin respuesta se siente como teléfono pegado (D8). Matemática intacta (verificado).

**Diseño y spec.** Píldora de 44 px, «Más abajo», botones del recorrido lado a lado a 320, casa a 230 px bajo 640 px de alto; sin tokens nuevos. Spec: 6e (idioma, pregunta 3) y 6e8 C (comportamiento del recorrido). Campo nuevo `S.tourStep` que viaja en el respaldo (6j): hay que decidir si se comparte entre teléfonos.

**Esfuerzo: chico.** Textos: 3 claves nuevas ×2 idiomas. Código: la capa con recorte del recorrido es lo único nuevo de verdad.

---

## 2. Variante B · «Primero las horas»

**Qué cambia.** La bienvenida dice una sola cosa («¿Cuántas horas de tu vida debés?»). Con dos números (cuánto debés, cuánto te entra) ya ves tus horas. El ingreso se pregunta primero por su origen (Salario, Pensión, Alquileres, Negocio o trabajo por día, De varias cosas) y acepta «No lo sé bien» con rangos. «Cuánto pagás» va después de las horas y responde con algo tuyo: «5 meses · Terminás en febrero de 2027». Sin recorrido ni nombre (queda en Ajustes). Hoy queda como está.

**Qué dijo la tester.** Entendió todo hasta «5 meses». «¿De dónde te entra la plata?» → Alquileres fue la pantalla más intuitiva de las 28. «Lo que le debés a alguien» y «más o menos está bien» le quitaron el susto. «Terminás en febrero de 2027» es lo que quería saber. Lo que no: «¿Cuántas horas de tu vida debés?» a su edad le dio cosa (prefiere el título de C); «Cada pago trae 14 horas de vuelta a casa» no lo entiende; el rango «Menos de ₡300 mil» le doblaría las horas si lo usara. Y al llegar a Hoy vuelve a estar perdida: «me lleva bien hasta la puerta y me deja ahí».

**Qué dijo la hija.** Cuatro toques y tres números sin pensar: «eso sí es intuitivo». La palabra «cuotas» en la pregunta 1 la hizo sentir incluida. «Así terminás» es «el número que quiero pegar en la refri». Pero en Hoy toca «Ya pagué» por reflejo y anota un pago que no hizo; la deuda que ya dijo la tiene que volver a anotar en pedacitos. A 320 la quinta opción de origen queda cortada.

**Qué se pierde.** Lo más serio: la nota honesta de la tasa. «5 meses» sale de un 20 % que la persona no dio; con 0 % (préstamo familiar sin intereses) la app real da 4 meses. B esconde el supuesto y pone encima una fecha con mes y año; «Es un cálculo aproximado» va en 13 px y no dice qué se aproximó. Se arregla con una línea del tamaño del texto, pero hay que decidirla antes de mostrar la pantalla. También se pierden los dos avisos de seguridad de la pregunta 3 (`ob_warn_pay`, `ob_warn_low`) si nadie los mueve; «No lo sé bien» mete un número que la persona no escribió (tester: 92 h en vez de 55); los rangos van en colones fijos y la app tiene cinco monedas; si se salta «Cuánto pagás» la deuda queda sin pago y la app dice cosas contradictorias. El recorrido se va sin poner nada en su lugar, y para personas mayores la evidencia apunta a que quieren que les muestren (R5).

**Diseño y spec.** Lo de A más botones de opción grandes (56 px); sin tokens nuevos. Spec: cambia textos aprobados de 6e (título, línea, botón de ejemplo, privacidad, pregunta 3 en dos pantallas, «Tus horas» sin nota, pantalla nueva «Así terminás»); 6e2 (el nombre, aprobado el 27) sale del primer uso; 6e8 C se elimina. Decisiones D1–D5, D7.

**Esfuerzo: medio.** Unas 15 claves nuevas ×2 (5 ayudas por origen, rangos, «Así terminás», «a unos … la hora»), reordenar `onbNext`, mover los avisos, guardar el origen del ingreso.

---

## 3. Variante C · «Guiada: hoy hacé esto»

**Qué cambia.** Las cuatro pantallas cortas de B hasta las horas, con el botón «¿Qué hago primero?». Hoy arranca con una sola tarjeta, «Hoy hacé esto», con una acción y «Hoy no»: anotá una deuda → ¿cuánto podés pagar? → tocá «Ya pagué» → ¿otra deuda? → lo básico → tu nombre → imprevistos → gastos del año. Cada dato se pide el día que sirve. La primera vez en cada pestaña, un aviso en la página con «Entendido», nunca una capa encima.

**Qué dijo la tester.** «Es la única de las tres donde, si Wilmer no estuviera al lado, yo no me quedaría quieta.» Una tarjeta, un botón azul, «Hoy no»; a 430 cabe entera sin bajar. «¿Qué hago primero?» es su pregunta con sus palabras. El aviso «Primera vez aquí» en Deudas no la tapa ni se va solo. Condiciones: que el paso 1 no diga «Anotá una deuda» como si repitiera lo que ya puso (propone «¿A quién le debés los ₡80,000? Ponele nombre»); que «Hoy no» diga que vuelve mañana; que a 320 «Guardar» y «Hoy no» del paso 2 se vean; y que detrás del botón no esté el paso 1 de Armá tu plan con nueve cajas y «tasa».

**Qué dijo la hija.** «Aquí no dudé ni un segundo»: el primer botón azul es lo que hay que hacer primero. Pero se le cae en el segundo toque: «Anotar una deuda» la lleva al paso 1 de hoy, donde su Credix no es tarjeta ni préstamo, no tiene tasa ni mínimo, y «No la sé» le pondría 36 % a una compra al 0 %. Y «una deuda por día» no le sirve: tiene siete y las quiere adentro hoy; si «Todas mis deudas» se reemplaza por la primera, las horas bajan de mentira (639 → 372). Pide un loop «¿Otra? / Ya están todas», un tipo «Compra a cuotas», y la fecha de fin de B en la misma tarjeta al guardar cuánto paga.

**Qué se pierde.** Todo lo de B hasta las horas, más un estado nuevo que la app de hoy maneja mal: sin «cuánto pagás» en la bienvenida, la deuda nace con pago 0 hasta el paso 2. Medido en la app real: Hoy dice «Todo lo de este mes está pagado · ₡0» y «Tu pago no cubre los intereses · Así la deuda crece» a la vez; Deudas dice «hablá con el banco»; Tu plata «₡0». Las pestañas están abiertas desde el primer segundo y la propuesta solo reescribe Hoy. La secuencia se contradice («tres Hoy no lo mandan al final», pero los pasos 2 y 3 exigen el 1). Lo que el recorrido explicaba se reparte en 8 días: quien no vuelve no recibe nada. Unas 24 claves nuevas ×2 más 3 avisos. Depende de cuatro frentes: Armá tu plan con el total ya puesto, deuda que se reparte y no se reemplaza, tipo «compra a cuotas», textos para el estado sin pago. Es la única intuitiva al llegar a Hoy, y la que más rápido lleva a las «muchas cajas» del paso 1.

**Diseño y spec.** Usa `.focus-card` y `.tip-card` que ya existen; sin tokens nuevos; campo dentro de una focus-card es patrón nuevo. Spec: 6e (tres preguntas, «monto mayor que cero en las tres», la deuda con pago = lo que pagás), 6e2, 6e3 (orden de Hoy), 6e4 («Tus próximos pasos»), 6e8 C se elimina, y una sección nueva con la secuencia, los días y la regla de «Hoy no». Decisiones D1–D7.

**Esfuerzo: grande.** Todo lo de B más la tarjeta con 8 pasos y su estado, los avisos por pestaña, y no sirve sin el frente de Armá tu plan.

---

## 4. Las dos pruebas prefieren lo mismo, por razones distintas

Las dos eligen **C**, y las dos por lo mismo en el fondo: es la única en la que, al llegar a Hoy, el primer botón visible es lo que hay que hacer primero. En A y B es «Ya pagué», y las dos lo tocan sin haber pagado.

Donde se separan es en **qué le piden a C**:
- La tester (una deuda, sin prisa) quiere que la tarjeta le diga que ya tiene su número y que «Hoy no» prometa volver mañana. Una deuda por día le va bien.
- La hija (siete deudas, quiere orden ya) quiere anotar todas el mismo día en un loop, un tipo «Compra a cuotas», y la fecha de fin en la tarjeta. «Una deuda por día» la hace cerrar la app.

Eso no es un desacuerdo sobre la variante; es que la secuencia de C está pensada para una deuda y el perfil que vos llamaste óptimo tiene muchas. Se resuelve con «¿Tenés otra?» inmediatamente después de la primera (no el día 2), y con el tipo «compra a cuotas» (decisión de producto ya anotada en la sesión).

Segunda opción de cada una si C no se puede: la tester dice B (acepta que Hoy sigue siendo la pared) y A solo como parche; la hija dice B por el número «terminás en…».

---

## 5. Textos: qué existe completo en español y qué falta

Revisé el texto visible de las 28 maquetas y la propuesta.

**Existe completo en español (en las maquetas):** las 10 pantallas de A; las 9 de B (incluida la ayuda de Alquileres y los 4 rangos); las 9 de C (bienvenida, paso 1 y paso 2 de «Hoy hacé esto», aviso de Deudas).

**Existe solo en la propuesta (`1-propuesta.md`), no en maqueta:** las otras 4 ayudas por origen (Salario, Pensión, Negocio, De varias cosas); «a unos ₡1,445 la hora»; el paso «Afiná cuánto te entra»; la frase del paso 1 dentro de Armá tu plan («Debés ₡80,000 en total. Si es una sola deuda, ponele nombre y listo.»); los títulos de los pasos 3–8 de «Hoy hacé esto» (solo título, sin cuerpo ni botones).

**No existe todavía (lo pidieron las pruebas o la crítica; hay que escribirlo antes de construir):**
- C, paso 1 con el número ya puesto (tester): «¿A quién le debés los ₡80,000? Ponele nombre.» (propuesta de ella, sin aprobar).
- «Hoy no» que avise (tester): «Mañana te lo vuelvo a preguntar.»
- B y C, «Así terminás» con el supuesto a la vista (crítica): «Supusimos 20 % de interés. Si es distinto, cambia.»
- C, loop de deudas (hija): «¿Otra? · [Anotar otra] [Ya están todas]».
- Avisos «Primera vez aquí» para Tu plata y Progreso (solo está el de Deudas).
- Textos del estado sin pago (Hoy, Deudas, Tu plata antes del paso 2 de C).
- Cuerpos y botones de los pasos 3–8 de «Hoy hacé esto».
- «Hasta que te depositen», «Hasta que te paguen el alquiler», «Hasta fin de mes» (otros frentes, según el origen).

Ojo con dos detalles de maqueta: «martes 30 de setiembre» (el 30 es miércoles; «setiembre/septiembre» es decisión tuya pendiente), y en A/01b a 320 la pastilla «Más abajo» sale en español sobre la página en inglés (en código es una clave con dos idiomas, regla 7).

---

## 6. Decisiones que tenés que tomar (resumen de D1–D8)

| # | Decisión | Lo que dijeron | Mi lectura |
|---|---|---|---|
| D1 | Idioma por defecto | Tester: siempre español, «English» a un toque. Crítica: (b) es lo único que garantiza el momento 1. | (b). Costo: quien quiere inglés toca una vez más. |
| D2 | El nombre | Las dos: fuera de la bienvenida, les da igual. Pérdida: calidez, no función. | Sacarlo del inicio; en C como paso 6, en B en Ajustes. |
| D3 | «Ver un ejemplo» | Las dos: mejor. Nada se pierde. | Cambiar. |
| D4 | Título de B | Tester: «¿Cuántas horas de tu vida debés?» le dio cosa; prefiere el de C. Hija: la enganchó. | Probar con 5 personas; no decidir aquí. |
| D5 | Dónde va «cuánto pagás» | Tester y hija: en Hoy como paso 2, pero con la fecha de fin ahí mismo. | (c) con lo de B dentro de la tarjeta. Exige mover los avisos y textos para el estado sin pago. |
| D6 | «horas de tu trabajo» → «de tu vida» | Tester: la excluye. Crítica: nada se pierde. | Cambiar (una palabra; aplica en A). |
| D7 | Rangos de «No lo sé bien» | Tester y crítica: el primer corte le queda grande a quien menos tiene (₡250 mil → ₡150 mil → horas al doble). Colones fijos chocan con 5 monedas. | Bajar el primer corte; calcular los rangos con `money()` o limitarlos a colones. |
| D8 | Bloquear la capa del recorrido (A) | Tester: si toco y no pasa nada, creo que se pegó. | Si A: bloquear pero que la tarjeta responda al toque. Si C: no aplica. |

---

## 7. Recomendación (separada; podés ignorarla)

**Confianza: media.**

Recomiendo **C, pero por etapas, y con una condición dura**: no se construye el Hoy guiado hasta que el frente de Armá tu plan tenga (1) el paso 1 abriéndose con el total ya puesto, (2) «Todas mis deudas» que baja conforme anotás en vez de reemplazarse, y (3) el tipo «Compra a cuotas». Sin eso, C entrega a la persona, con más confianza, a la misma pared de «muchas cajas» que vio la tester.

Orden que propongo:
1. **Esta semana, lo compartido de A** (píldora de idioma con D1(b), «Más abajo» que no tape botones, casa chica) más la pregunta 3 sin «salario neto» y D6. Es barato, no toca decisiones de texto grandes, y quita tres de los ocho golpes de la sesión.
2. **Las cuatro pantallas de B hasta «Tus horas»** (cuánto debés, de dónde te entra, cuánto te entra, horas). Las dos pruebas y la crítica coinciden en que son lo mejor de las 28 maquetas. Con el supuesto de la tasa dicho en letra normal, no en 13 px.
3. **El Hoy de C** cuando Armá tu plan esté listo, con las correcciones de las pruebas: el paso 1 dice que ya tiene tu número; «Hoy no» dice que vuelve mañana; «¿Tenés otra?» inmediatamente, en loop; la fecha de fin al guardar cuánto pagás; botones a la vista a 320.

Por qué C y no B: las dos pruebas dicen que B las deja perdidas en Hoy tocando el botón equivocado. El primer uso no termina en «Tus horas»; termina cuando la persona sabe qué hacer sin vos al lado, y eso solo lo logra C.

Por qué la confianza es media y no alta: las dos «pruebas» son el mismo modelo que escribió la propuesta, y el perfil de la hija calza justo con C. La única persona real es la tester, y nadie ha visto C con ella. La crítica encontró un estado nuevo (deuda sin pago) que nadie había medido y que C crea desde el primer segundo. Y C depende de cuatro frentes que todavía no existen.

Si querés bajar el riesgo antes de decidir: las maquetas son HTML, se abren en Safari. Mostrale a la tester y a su hija la C (paso 1 de Hoy) y la B («Así terminás») y preguntales «¿qué tocarías?». Es media hora y vale más que estas cuatro simulaciones.

---

## Cómo llegué aquí

- **Qué supuse.** Que «intuitivo» se mide primero por «sé qué tocar» y después por «entiendo lo que veo»; con ese orden C gana aunque pierda más. Que la hija es el perfil óptimo (lo dijiste vos) y por eso sus condiciones pesan tanto como las de la tester. Que los frentes de Armá tu plan y de Hoy van a existir; si no, la recomendación cambia a B.
- **Qué pesé más.** Lo que las dos pruebas dicen igual (el primer botón de Hoy, las cuatro pantallas de B, «Anotá una deuda» que parece repetir) por encima de lo que dice una sola. Lo medido por la crítica (5 contra 4 meses, el estado sin pago, «Más abajo» tapando botones) por encima de lo sentido.
- **Dónde tengo dudas.** No sé si a una persona mayor real «Hoy hacé esto» le parece ayuda o mando. No sé si la píldora de idioma se toca; por eso empujo D1(b). Los días de la secuencia de C y los rangos de D7 son inventados. Nada se probó en iPhone ni con teclado.
- **Sesgos posibles.** Soy el mismo modelo que escribió los cuatro documentos y buena parte de los textos de hoy: todo tiende a cuadrar. Lo compensé poniendo primero los datos y la recomendación al final, aparte, y diciendo dónde C se cae. También tiendo a preferir la variante más nueva porque se ve más limpia en captura; por eso la condición dura y el orden por etapas.
