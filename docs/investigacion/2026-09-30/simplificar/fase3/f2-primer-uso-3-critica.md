# Primer uso · crítica: ¿qué se pierde con cada variante?

2026-09-30. Crítico del frente «Primer uso». Leí la propuesta (`1-propuesta.md`), las dos pruebas (`2-p-mayor.md`, `2-p-hija.md`), la sesión real, el LEEME, M3/V3, R3, R4, R5 y R6, y el spec (4, 6e, 6e2, 6e3, 6e4, 6e8 C). Volví a medir lo que me pareció dudoso: las maquetas a 430×932 y 320×568, día y noche (`../critico-primer-uso/maquetas.py`, capturas en `../critico-primer-uso/capturas/`), y la app real v7.50 con los números de la tester (`app_math.py`, `app_budget0.py`). Cero errores de consola. El repo no se tocó.

La pregunta es una sola: **qué se pierde**. Comprensión, confianza en el número, matemática, regla 7, diseño, spec y estados raros. Y si la variante resuelve lo que le pasó a la tester o solo se ve más limpia.

---

## 0. En corto

| | A · Mínima | B · Primero las horas | C · Guiada |
|---|---|---|---|
| Qué pierde | Casi nada. No gana lo que Wilmer pidió: la tester sigue leyendo «plan» ×3, «horas de tu trabajo» y una nota de 13 px que no lee. | La nota honesta de la tasa (spec 6e) y con ella la confianza en «5 meses»: **para la tester el número está mal por un mes** (medido). Los avisos de seguridad de la pregunta 3. El recorrido y los consejos por pestaña, que a una persona mayor le sirven más que a una joven (R5). | Todo lo de B, más: **un estado nuevo que la app de hoy maneja mal** (deuda sin pago: «Todo lo de este mes está pagado» y «hablá con el banco» a la vez, medido). Contradice 6e, 6e3, 6e4. Depende de Armá tu plan. Con 7 deudas, 7 días. |
| Riesgo | **Bajo** | **Medio** | **Alto** |
| ¿Resuelve lo de la tester? | Los golpes (idioma, recorrido, desplazar): sí. Lo que no entendió: no. | Idioma, desplazar, «salario», «plan»: sí. Al llegar a Hoy: no, la deja igual. | Lo mismo que B y, además, sabe qué tocar en Hoy. Pero cae en el paso 1 de Armá tu plan, que es donde ella dijo «muchas cajas». |
| Lo más honesto que puedo decir | Es un parche seguro. | Es la mejor bienvenida; la pantalla «Así terminás» hay que arreglarla antes de mostrarla. | Es la única intuitiva en Hoy; hoy está a medio diseñar por fuera del primer uso. |

Lo que las tres comparten también pierde algo: **«Más abajo» tapa el último botón a 320 px** (medido en 3 pantallas). Sección 5.

---

## 1. Lo que le pasó a la tester, momento por momento

Los 8 momentos de `00-sesion-beta-tester.md`. «Sí» = la variante lo resuelve; «se ve» = solo se ve más limpia.

| # | Qué pasó | A | B | C |
|---|---|---|---|---|
| 1 | Salió en inglés y no supo cambiarlo | Píldora arriba. Sí, **si la toca** (p-mayor no lo promete). Con D1(b) sí de verdad. | Igual | Igual |
| 2 | «Mínimos», «plan», «qué monto poner», «salario» | «Salario»: sí (texto nuevo). «Plan»: **no**, sigue 3 veces en la bienvenida y en «Tu plan empieza con este número». «Mínimos»: no es de aquí (Deudas). | «Salario» y «plan»: sí. «Qué monto»: «más o menos está bien» y «No lo sé bien». | Igual que B |
| 3 | Leyó una tarjeta, se puso a leer lo de abajo, no vio Saltar, tocó Hoy y volvió a lo mismo | Sí: tarjeta pegada, capa que bloquea, pestañas no cierran, vuelve. Pero siguen 4 tarjetas y a 430 se sigue leyendo «Tus próximos pasos» atenuado (p-mayor). | Sí, quitando el recorrido. Pierde lo que el recorrido daba (sección 3). | Sí: no hay capa. El aviso está en la página. |
| 4 | Los tutoriales de cada pestaña no los entendió | **No los toca.** Quedan los 2 consejos por pestaña (143 palabras) tal cual. | Los quita (6e8 C se elimina). No propone nada en su lugar. | Aviso «Primera vez aquí» en la página. Solo está maquetado en Deudas. |
| 5 | Armá tu plan: «muchas cajas» | No | No | **No, y es la variante que más rápido la lleva ahí** (el botón azul del paso 1). |
| 6 | Letra chica que compite | No | No, pero hay menos (Tus horas: 7 de 28 palabras bajo 14 px contra 36 de 68 en A; medido) | Igual que B |
| 7 | Elegir camino abrumador | No es de aquí | No | No |
| 8 | Progreso enorme | No es de aquí | No | No |

Ninguna variante toca 5, 7 ni 8: son otros frentes. Pero Wilmer dijo que el 7 es «el tipo de situación que quiere eliminar», y C es la que más depende de que esos frentes salgan bien.

---

## 2. Variante A · qué se pierde

**Comprensión.** Nada respecto a hoy, y ahí está el problema: no gana. La tester leyó «plan» sin saber qué era; en A sigue en «Tu ritmo. Tu plan.», «Un plan puede cambiar…» y «Tu plan empieza con este número». La tarjeta 1 del recorrido sigue diciendo «horas de tu trabajo» (D6). Sí pierde una cosa pequeña: el texto nuevo de la pregunta 3 quita la única línea que dice **para qué** se pide el ingreso («Con esto sabemos cuánto vale una hora de tu trabajo», `ob_h3hint` en el código). Después, «55 h» aparece sin que nada haya dicho de dónde sale la hora. Un renglón, pero es el que conecta la pregunta con el número.

**Confianza en el número.** Igual que hoy: la nota de la tasa de 20 % está, en 13 px, y la tester no la lee (p-mayor). No pierde; tampoco arregla.

**Matemática (regla 10).** No cambia nada. Verificado: la deuda que se crea es la misma (`app_math.json`: «Todas mis deudas», 20 %, mín. 20,000, vence el 15).

**Regla 7.** Textos nuevos: la píldora («English»/«Español» son nombres propios, van igual en los dos), «Más abajo», la pregunta 3. Nada armado por pedazos. Ojo: en la maqueta `A/01b` a 320 la página está en inglés y la píldora dice «Más abajo» en español (medido: `cue: Más abajo`). Es de la maqueta, pero en el código tiene que ser una clave con las dos versiones.

**Diseño.** Sin tokens nuevos. Píldora de 44 px con `--line` y `--cta`, botones del recorrido lado a lado a 320 (`min-width:0`), casa a 230 px bajo 640 px de alto. Todo dicho como «aprueba Wilmer». Lo que la propuesta no dice: la maqueta no puede bloquear los toques (`mock.css` lo confiesa: «el bloqueo NO se hace así»); en la app hace falta una capa con recorte. Es código nuevo en el recorrido, no un ajuste.

**Spec.** 6e (posición del idioma, texto de la pregunta 3) y 6e8 C (comportamiento). 6e4 dice «se muestra solo una vez… «Saltar» también cuenta»: A agrega «vuelve si se interrumpe» (`S.tourStep`): es un campo nuevo en `S` que viaja en el respaldo (6j) y en la fusión de tres vías. `okShared` no lo rechaza (revisé: valida solo las claves que conoce), pero hay que decidir si el paso del recorrido se comparte entre teléfonos o no. Es una decisión que la propuesta no lista.

**Estados raros (R6).** Los mismos de hoy: sin deudas, todo pagado («Revisá una tasa» sobre ₡0), 8 deudas (Hoy 5,8 pantallas a 320), nombres largos, 2 años. A no los toca ni los empeora.

**¿Resuelve o se ve más limpia?** Resuelve los tres golpes mecánicos (idioma, recorrido que se cierra, no saber que sigue). No resuelve nada de lo que **no entendió**. p-mayor lo dijo: «me arregla los golpes, pero me deja las mismas palabras». Y D8 (bloquear): «si toco y no pasa nada, creo que el teléfono se pegó». Bloquear sin respuesta es predecible para el código, no para ella.

**Veredicto A:** no pierde nada. Tampoco es lo que Wilmer pidió («intuitivo, mucho menos texto»). Es el parche de esta semana.

---

## 3. Variante B · qué se pierde

**Confianza en el número: esto es lo más grave que encontré.** B quita de «Tus horas» la nota «Arrancamos con un solo total y una tasa de 20 % al año…» y después muestra «SI SEGUÍS PAGANDO ₡20,000 AL MES · 5 meses · Terminás en febrero de 2027». Ese «5 meses» sale del 20 % que la persona **no dio**. Lo corrí en la app real con los números de la tester (`app_math.json`):

- tasa 20 % (la de la bienvenida): «queda en cero en unos **5 meses**»;
- tasa 0 % (préstamo de doña Marta, si no cobra intereses, como supone p-mayor): «**4 meses**».

Hoy la app también supone 20 %, pero lo dice al lado del número (spec 6e: «una nota honesta de lo que se asumió»). B lo esconde y pone encima una fecha con mes y año. «Es un cálculo aproximado. Lo afinás en Deudas.» va en 13 px (medido: 8 palabras bajo 14 px en esa pantalla) y no dice **qué** se aproximó. R4 (Kizilcec) dice exactamente esto: cuando el número sorprende, explicar el procedimiento devuelve la confianza. La hija (p-hija) lo sintió al revés: «sin el 20 % ya no me molesta»; pero la mitad de lo suyo está al 0 % y la otra al 36 %: su «13 meses» tampoco sería cierto. **B pierde la honestidad del número justo en la pantalla que más gusta.** Se arregla con una línea del tamaño del texto (no 13 px): «Supusimos 20 % de interés. Si es distinto, cambia.» Pero eso hay que decidirlo antes de mostrar la pantalla.

**Matemática (regla 10).** El motor no cambia. Pero:
- Los dos avisos de la pregunta 3 se pierden si no se mueven: `ob_warn_pay` («Lo que pagás a deudas es más de lo que te llega al mes») y `ob_warn_low` (una hora que valdría menos de ₡500). Están en `onbNext` (línea 1274) y comparan pago con ingreso **en el mismo paso**. En B el pago se pide después de las horas; la propuesta no dice dónde queda el aviso.
- «No lo sé bien» mete un número que la persona no escribió. Con la tester: ₡250,000 → «Menos de ₡300 mil» → la app usa ₡150,000 → **92 h en vez de 55** (calculado, `horas_150k`). La propuesta lo marca «aprox.» y agrega el paso «Afiná cuánto te entra». Bien. Pero el primer corte le queda grande a quien menos sabe (D7, y p-mayor lo vio igual).
- Si la persona toca «Atrás» en «Cuánto pagás» y entra, la deuda queda con mínimo 0 y presupuesto 0. Ver el estado medido en la sección 4: no es bonito.

**Regla 7.** Cinco ayudas según la fuente, «a unos ₡1,445 la hora» (clave aparte, no «unos» metido), los rangos. Todo se puede hacer con claves y plantillas. Lo que sí choca: **los rangos van en colones fijos** («Menos de ₡300 mil») y la app tiene cinco monedas (Ajustes: ₡ $ € £ MX$, línea 1881). Con «$» los cortes no sirven. Y «₡300 mil» no es el formato del spec (sección 4: «₡ + separador de miles con coma», ₡300,000). O los rangos se calculan con `money()` (y entonces dicen «₡300,000»), o son solo para colones. Decisión que falta.

**Comprensión (R4: esconder lo que casi todos necesitan la baja).**
- Se va el recorrido y los 2 consejos por pestaña, y no entra nada en su lugar. R5 (punto 3 y 15): la evidencia contra los recorridos es de apps sencillas y gente joven; para mayores, Leung 2012 dice que quieren instrucciones, y con la tester lo que funcionó fue que le mostraran. B apuesta a que Hoy se explica solo, y Hoy no cambia (174 palabras, «Ya pagué» azul primero). p-hija: «toco «Ya pagué» por reflejo; anota un pago que no hice». Es el mismo Hoy con menos ayuda.
- Se va «¿Cómo funciona esta pantalla?» y «Ver el recorrido otra vez» (6e8 C). Quien quiera la explicación después no tiene puerta.
- La pregunta del ingreso pierde el «para qué» (igual que A).
- «Cada pago trae 14 horas de vuelta a casa»: ni p-mayor ni p-hija lo entendieron al primer golpe. B lo pone en la pantalla del número grande.

**Diseño.** `mk-opt` de 56 px, una por fila. Sin tokens nuevos. A 320 la quinta opción («De varias cosas») queda fuera y **«Más abajo» tapa la cuarta** («Negocio o trabajo por día», captura `B-03-de-donde-te-entra-320-dia.png`): la píldora se sienta encima del texto del botón. Y a 320 el nombre «homecoming» toca el botón del sol (misma captura). En el Pro Max no pasa.

**Spec.** Cambia textos aprobados de 6e (título, línea, botón de ejemplo, privacidad, la pregunta 3 en dos pantallas, la revelación sin nota); contradice «Monto mayor que cero en las tres» si «Cuánto pagás» se puede saltar; saca 6e2 del primer uso (aprobado hace 3 días); elimina 6e8 C. D1–D5.

**Estados raros.** Hoy no cambia: hereda todo lo de R6. Nuevo: la deuda con presupuesto 0 si se salta «Cuánto pagás» (sección 4).

**¿Resuelve o se ve más limpia?** Hasta «5 meses» resuelve: idioma, «salario», «plan», «qué monto», y da algo propio antes del tercer número. Las dos pruebas coinciden en que esas cuatro pantallas son lo mejor de las tres variantes. En Hoy no resuelve nada, y quita la poca ayuda que había.

**Veredicto B:** pierde la nota honesta y con ella un número que para la tester sale mal. Pierde los avisos de la pregunta 3 si nadie los mueve. Pierde el recorrido sin poner nada. Los rangos no calzan con las monedas ni el formato. Todo eso tiene arreglo; nada de eso está en la propuesta.

---

## 4. Variante C · qué se pierde

Todo lo de B hasta «Tus horas» (sección 3: nota de la tasa, avisos, rangos, «para qué»). Más:

**Un estado nuevo que hoy la app maneja mal.** C no pregunta «cuánto pagás» en la bienvenida. La deuda «Todas mis deudas» nace con mínimo 0 y presupuesto 0 hasta el paso 2 de «Hoy hacé esto». Lo puse en la app real (`app_budget0.py`, salida abajo) y esto es lo que ve quien toque Deudas o baje en Hoy antes de ese paso:

- Hoy, «Lo que sigue»: «**Todo lo de este mes está pagado** · ₡0 en total. Nada más que hacer hasta que te paguen el 30.» (no ha pagado nada).
- Hoy, «Tus próximos pasos», 01: «**Tu pago no cubre los intereses** · Así la deuda crece.» (las dos frases, una encima de la otra).
- Deudas: «Con ₡0 al mes, los intereses (unos ₡1,333) son más que tu pago: así la deuda crece. **Subir el pago o hablar con el banco** cambia eso.» A la tester, con doña Marta.
- Tu plata: «Tu pago del mes, según el plan · ₡0».

La propuesta dice «sin ese número Hoy no tiene «Lo que sigue»» y que «Tus próximos pasos» se reemplaza durante el primer uso. No dice nada de Deudas ni de Tu plata, y las pestañas están abiertas desde el primer segundo (el aviso «Primera vez aquí» va encima de ese texto, no en su lugar). **C crea un estado raro que R6 no midió porque no existía**, y lo deja a otros frentes.

**Confianza en el número.** Además de la tasa: al anotar la primera deuda, «Todas mis deudas» se reemplaza y las horas cambian. Para la tester (una deuda) no pasa nada. Para la hija: de 639 h a 372 h sin que nadie le diga por qué (calculado: 2,400,000 y 1,400,000 sobre ₡650,000). La matemática es correcta; el número que ella vio hace un minuto desaparece. p-hija pidió que «Todas mis deudas» baje conforme anota, no que se reemplace. Es una decisión de Armá tu plan, pero C la provoca en el primer día.

**Matemática (regla 10).** El motor no cambia. Lo que se pierde es la promesa de 6e: «mínimo = lo que pagás, presupuesto = lo que pagás». Entre la bienvenida y el paso 2, el plan no tiene pago y `simulate` dice que la deuda crece. No es un error del motor; es un dato que falta.

**Comprensión.**
- «Anotá una deuda» justo después de «¿Cuánto debés en total?»: las dos pruebas se trabaron ahí («¿otra vez? Ya lo puse»). La propuesta pone la explicación **dentro** de Armá tu plan («Debés ₡80,000 en total…»), no en la tarjeta que la persona ve.
- «Hoy no» no dice que vuelve mañana. La tester ya vivió que algo se fuera para siempre (el recorrido). p-mayor: «lo tocaría con miedo».
- La secuencia se contradice sola: «tres «Hoy no» seguidos lo mandan al final de la lista», pero el paso 2 exige «hay una deuda anotada» y el 3 exige «hay pago del mes». Si el paso 1 va al final, ¿qué tarjeta sale el día 4? Por la tabla, la 4 («¿Tenés otra deuda?», día 2) o la 5 (lo básico, día 3): le pregunta si tiene otra deuda a quien no ha nombrado la primera. No está resuelto.
- Lo que el recorrido y los consejos explicaban (las horas, «Ya pagué», «Hasta que te paguen», las 4 pestañas) queda repartido en 8 días. Quien no vuelve al día 2 no recibe nada más. R4: lo que casi todos necesitan no se esconde; aquí se difiere.

**Regla 7.** Ocho pasos con título, cuerpo y botones: unas 24 claves nuevas ×2 idiomas, más el aviso por pestaña ×3. Es mucho texto nuevo para un frente que quería menos texto; el conteo de la propuesta (203 palabras antes de hacer nada) cuenta solo el día 1. Nada armado por pedazos si se hace con plantillas. Detalle: la maqueta dice «martes 30 de setiembre»; la app real dice «miércoles 30 de septiembre» (medido). El 30 es miércoles; y «setiembre/septiembre» es una decisión pendiente de Wilmer (CLAUDE.md, 6e5 D), no algo que la maqueta deba decidir.

**Diseño.** Usa `.focus-card` y `.tip-card` que ya existen; sin tokens nuevos. A 320: en el paso 1 los botones se apilan y «Hoy no» queda bajo el degradado de «Más abajo» (captura `C-06-hoy-paso-1-320-dia.png`); en el paso 2 **«Guardar» queda debajo de la píldora «Más abajo»** (captura `C-07-hoy-paso-2-320-dia.png`; medido: el botón termina en y = 509, la píldora va de ~440 a 496 y lo tapa). p-mayor dijo «fuera de la vista»; en números está dentro, pero tapado. Con teclado abierto es peor. La tarjeta pide un campo dentro de una `.focus-card`: hoy esa tarjeta no tiene campos; es un patrón nuevo.

**Spec.** Contradice **6e** (tres preguntas, «Monto mayor que cero en las tres», la deuda con mínimo y presupuesto = lo que pagás), **6e2** (el nombre sale de la bienvenida; lo aprobaste el 27), **6e3** (orden de Hoy: «Lo que sigue» ya no va primero), **6e4** («Tus próximos pasos» se reemplaza; el recorrido al entrar desaparece), **6e8 C** (se elimina). Necesita una sección nueva con la secuencia, los días y la regla de «Hoy no». D1–D7.

**Estados raros (R6).**
- **Sin pago** (nuevo): medido arriba.
- **8 deudas:** una por día o «día 2 o después del primer pago» → 8 días para meterlas, o encontrar «+ Agregar otra deuda» en Deudas por su cuenta. Para el «perfil óptimo» (la hija) es lo contrario de lo que pidió: ella quiere las siete hoy y el orden. p-hija: «si me manda a esperar al día 2, cierro la app».
- **Nombres largos:** la fila de la tarjeta de horas usa `.row-btn` con recorte «…» (el mismo que en Armá tu plan corta 5 de 8 nombres a 320, R6 2.6). Se pierde el monto igual.
- **Sin deudas / todo pagado / 2 años:** del día 15 en adelante C es el Hoy de hoy: hereda «Revisá una tasa» sobre ₡0 y todo lo de R6 2.7. No lo empeora; no lo toca.
- **Noche:** nada distinto de día (medido: mismas palabras por tamaño, mismos botones).

**Dependencias que la propuesta reconoce y yo subrayo.** Sin (1) Armá tu plan abriéndose con el total puesto, (2) la deuda «Todas mis deudas» que se reparte y no se reemplaza, (3) un tipo «compra a cuotas» sin tasa ni mínimo (lo de la hija, decisión de producto ya anotada en la sesión), y (4) textos nuevos para el estado sin pago, C queda a medias. Son cuatro frentes distintos.

**¿Resuelve o se ve más limpia?** Es la única donde las dos pruebas dicen «sé qué tocar» al llegar a Hoy. Eso es real y es lo que Wilmer pidió. Pero el botón que sí van a tocar lleva al paso 1 de Armá tu plan de hoy: 8–9 cajas y «tasa». C resuelve el primer minuto y entrega a la persona, con más confianza, a la pared que la tester ya conoció.

**Veredicto C:** pierde más que las otras dos porque cambia más. Lo que pierde tiene arreglo, pero casi nada del arreglo está en este frente.

---

## 5. Lo compartido: píldora, «Más abajo», casa chica

- **Píldora de idioma.** No pierde nada. Solo que no garantiza el momento 1: p-mayor «no promete tocarla». D1(b) sí lo garantiza. Costo de D1(b): quien de verdad quiere inglés tiene un toque más; es el caso menos frecuente aquí.
- **«Más abajo».** Pierde algo que nadie midió: **tapa el último botón a 320 px** en las tres pantallas donde lo revisé (`B/03`: la opción «Negocio o trabajo por día»; `C/06`: «Hoy no» bajo el degradado; `C/07`: «Guardar»). La señal de que hay más abajo esconde lo que está justo ahí. Y se va al primer desplazamiento y no vuelve (p-mayor: «si me distraigo y regreso, ya no está»). Arreglo simple: que la píldora no se ponga encima de un botón (dejar 60 px de espacio o subir el contenido), y que vuelva si la persona sube de nuevo.
- **Encabezado a 320.** Con la píldora, «homecoming» toca el botón del sol (`B-03…-320-dia.png`). No se montan (52 px entre el nombre y la píldora, medido), pero el nombre y el sol sí se tocan. En 360 y 430 no pasa.
- **Casa a 230 px bajo 640 px de alto.** No pierde nada; «Empezar» entra a 320×568. Cambio de diseño chico, bien marcado.

---

## 6. Lo que dijeron las pruebas y qué confirmé

| Lo que dijo | ¿Lo confirmé? |
|---|---|
| p-mayor: en C paso 2 a 320 «Guardar» y «Hoy no» fuera de la vista | **A medias.** Están dentro (y = 459–509 de 568) pero tapados por «Más abajo». El efecto es el mismo. |
| p-mayor: la app supondría ₡150,000 con el primer rango y las horas al doble | **Sí:** 92 h contra 55. |
| p-hija: «Más abajo» en español con el teléfono en inglés (A/01b a 320) | **Sí** (`cue: Más abajo` en la página en inglés). |
| p-hija: píldora pegada al logo a 320 | **Casi:** hay 52 px, pero el nombre toca el botón del sol. |
| p-mayor: «Vence el 15» sin que ella pusiera un día | **Sí**, en A y B (deuda creada: `due: 15`). En C el día lo pone ella. |
| p-mayor: «febrero de 2027» | **A medias.** Con 20 %, 5 meses (la app real lo dice). Con 0 %, 4 meses. La maqueta muestra la primera sin decir por qué. |
| Las dos: en Hoy de A y B el primer botón azul es «Ya pagué» | **Sí** (app real, `hoy_lo_que_sigue`). No es de este frente, pero decide el voto de p-hija. |
| p-hija: «Todas mis deudas» se reemplaza y las horas bajan | No lo pude ver (maquetas estáticas); lo calculé: 639 → 372. |

---

## 7. Las decisiones D1–D8: qué se pierde con cada opción

| # | Opción | Qué se pierde |
|---|---|---|
| D1 | (a) idioma del teléfono | La tester sigue viendo inglés primero; depende de que toque la píldora. |
| | (b) siempre español | Quien quiere inglés toca una vez más. Nada más. |
| D2 | Nombre fuera de la bienvenida | «Rosa, tu saldo es información…» y «Hola, Rosa» el primer día. Es opcional; la pérdida es de calidez, no de función. 6e2 se reescribe. |
| D3 | «Ver un ejemplo» | Nada. «Ver con datos de ejemplo» avisa que son datos; «un ejemplo» también. |
| D4 | «¿Cuántas horas de tu vida debés?» | A una persona mayor le puede sonar a «lo que te queda» (p-mayor). La afirmación pierde el gancho. Probar con gente, no decidir aquí. |
| D5 | (a) antes de las horas | Nada: es hoy. |
| | (b) después, en la bienvenida | Los avisos `ob_warn_pay` y `ob_warn_low` hay que moverlos. El estado «sin pago» si se salta. |
| | (c) en Hoy, paso 2 | El estado «sin pago» existe siempre hasta el paso 2 (sección 4). |
| D6 | «de tu vida» | Nada. Es una palabra y calza con el resto de la app. |
| D7 | Cortes en 300/600/1000 mil | Quien vive de menos de ₡300,000 (la tester, y quien más usaría los rangos) queda en ₡150,000: horas al doble. Cortes con el salario mínimo (≈ ₡365,000 en 2026, no verificado aquí) y la mediana del INEC serían mejores. |
| D8 | Bloquear del todo | Tocar y que nada pase se siente como teléfono pegado (p-mayor). Si se bloquea, que la tarjeta responda (un movimiento, o señalar «Siguiente»). |
| | Dejar tocar sin cerrar | Se puede abrir «Ya pagué» en medio del recorrido; hoy eso lo cierra sin aviso (R3). Habría que decidir qué pasa con la hoja abierta y el recorrido detrás. |

---

## 8. Archivos

- Este informe: `f2-primer-uso/3-critica.md`.
- `../critico-primer-uso/maquetas.py` → `maquetas_medidas.json` y `capturas/` (10 pantallas × 430/320 × día/noche: botones a la vista, píldora, «Más abajo», palabras por tamaño de letra).
- `../critico-primer-uso/app_math.py` → `app_math.json`: la app real con 80,000 / 20,000 / 250,000: revelación, Hoy, Deudas con 20 % y con 0 %.
- `../critico-primer-uso/app_budget0.py`: la app real con la deuda sin mínimo ni presupuesto (el estado de C antes del paso 2).
- Servidores apagados al terminar. Cero errores de consola en todas las corridas.

---

## Cómo llegué aquí

**Qué supuse.** Que la matemática de referencia es la de la app real (v7.50), no la de las maquetas: por eso corrí los números de la tester en la app y no confié en el «5 meses» de la propuesta (que dice «no pasé el caso por mathcheck»). Que doña Marta no cobra intereses es una suposición de p-mayor, no un hecho de la sesión; la usé porque es el caso típico del préstamo familiar y porque muestra que un número sin su supuesto puede estar mal para la única persona real que tenemos. Que «intuitivo» se juzga primero por «sé qué tocar» y después por «entiendo lo que veo»; por eso C gana en lo primero y pierde en lo segundo.

**Qué pesé más.** Lo que medí (el estado sin pago, «Más abajo» tapando botones, 5 contra 4 meses) por encima de lo que las pruebas simuladas sintieron. Entre las pruebas, pesé más donde las dos coinciden (las cuatro pantallas de B, el primer botón de Hoy, «Anotá una deuda» después de dar el total). Del spec, pesé 6e porque es la fuente de la deuda de la bienvenida y de la nota honesta; de la investigación, R4 (esconder lo necesario baja la comprensión) y R5 (la evidencia contra los recorridos no es para personas como ella).

**Dónde tengo dudas.** No probé nada en un iPhone ni con teclado; las maquetas son estáticas, así que la secuencia de C («Hoy no», días, reemplazo de la deuda) la juzgué por lo escrito. El salario mínimo que cito en D7 no lo verifiqué. Que la píldora de idioma se toque o no, nadie lo sabe sin gente. Si el recorrido de A, arreglado, le sirve a una persona mayor, tampoco: la sesión solo prueba que el de hoy no sirvió.

**Sesgos posibles.** Soy el mismo modelo que escribió la propuesta y las dos pruebas; eso empuja a que todo cuadre. Lo compensé buscando lo que ninguno midió (el estado sin pago, los rangos con otras monedas, los avisos de la pregunta 3, «Más abajo» encima de los botones). Como crítico tiendo a encontrar pérdidas; por eso en A dije claro que no pierde nada, y en B y C separé lo que se pierde de lo que tiene arreglo. También tiendo a defender el spec porque lo escribí en parte: donde una variante lo contradice, lo cité, pero el spec cambia antes que el código si Wilmer lo aprueba.
