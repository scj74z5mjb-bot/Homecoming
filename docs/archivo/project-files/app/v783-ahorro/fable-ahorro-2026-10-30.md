Modelo: Claude Fable 5.1. Esfuerzo: medio. Leí el spec 6w.7, el informe de Diseño (§1, §2 y el resto) y las siete fotos, cada una entera. No corrí la app ni toqué código: lo que digo sale de las fotos a 440×956 de día y de los dos textos. Lo que no se puede saber desde ahí, lo digo con esas palabras.

# El ahorro de emergencia en Tu plata y Progreso (v7.82)

Lo que dijo Wilmer: «tenemos dos cajas de ahorro de emergencia iguales tanto en plata como en progreso… siento que estamos un poco enredados».

Respuesta corta: sí, hay duplicación real, y es la parte que más se ve de cada caja. El arreglo recomendado es «todo a Progreso», con dos condiciones. Abajo está el detalle y dos opciones más.

## 1. ¿Hay duplicación real?

Sí. El ahorro de emergencia sale **cuatro veces** entre las dos pestañas (tres en Tu plata, una en Progreso):

| Dónde | Qué dice | Foto |
|---|---|---|
| Tu plata, subtítulo | «Lo que te queda **y tu ahorro**.» | tuplata-pantalla |
| Tu plata, lista «Tu mes» | fila «Ahorro de emergencia · Por apartar · −₡60,000 ›» | tuplata-tu-mes |
| Tu plata, caja | «AHORRO DE EMERGENCIA», chanchito, **₡1,800,000**, «2.2 meses de lo básico», «Agregué», «Usé», «Cómo va tu ahorro ›» | tuplata-caja |
| Progreso, caja | «AHORRO DE EMERGENCIA», **₡1,800,000**, «2.2 meses de lo básico», barra 1-2-3 meses, «Siguiente paso ₡2,400,000 · faltan ₡600,000 · ago. 2027», «Entradas y salidas · 4» | progreso-caja |

Qué se repite **exactamente** entre las dos cajas:

- **Dato:** el saldo ₡1,800,000, en el mismo tamaño grande. Y «2.2 meses de lo básico», misma frase, mismo tamaño.
- **Texto:** el rótulo «AHORRO DE EMERGENCIA», en las mismas mayúsculas y el mismo lugar.
- **Acción:** ninguna se repite. «Agregué» y «Usé» solo están en Tu plata; «Siguiente paso» y «Entradas y salidas» solo en Progreso.

El problema es de orden: los tres primeros renglones de cada caja (rótulo, saldo, meses) son idénticos. La gente lee una caja de arriba hacia abajo y en los primeros dos segundos las dos se ven iguales; la diferencia aparece recién en el cuarto elemento. Encima, la fila «Cómo va tu ahorro ›» de Tu plata lleva a una caja que empieza igual que la que acabás de dejar. Eso es lo que se siente como un rizo.

La fila de «Tu mes» no es duplicado del saldo: trae otro número (los ₡60,000 del mes, no el acumulado) y es del mismo tipo que «Tus deudas · Por pagar». Esa fila está bien donde está.

Dos cosas que las fotos no dicen:
- a dónde lleva el «›» de la fila «Ahorro de emergencia · Por apartar». El spec 6w.7 no lo dice. Importa para las opciones de abajo.
- si la hoja de «Agregué» muestra el saldo al anotar. Si lo muestra, el saldo grande en Tu plata hace todavía menos falta.

## 2. Qué debería mostrar cada pestaña

Regla que propongo: **cada número sale grande en una sola pestaña.** En la otra puede aparecer chiquito, como etiqueta de un enlace (como «Tus logros · 8 de 26 ›»), pero nunca otra vez como titular.

Con eso, el reparto natural según lo que ya dice cada pestaña:

**Tu plata** («a dónde va la plata del mes»): solo la tajada del mes.
- La fila «Ahorro de emergencia · Por apartar −₡60,000 ›» en «Tu mes». Es lo único del ahorro que es «del mes».
- Nada más del ahorro: ni saldo grande, ni «2.2 meses», ni barra.

**Progreso** («cómo vas avanzando»): todo lo acumulado y la forma de moverlo.
- Saldo, «{n} meses de lo básico», barra de 1, 2 y 3 meses, «Siguiente paso» (cuánto falta y para cuándo), «Entradas y salidas».
- «Agregué» y «Usé», porque mueven el saldo, y el saldo vive aquí.

Lo que la gente necesita, y dónde queda:
- **Anotar que apartó o usó plata:** en Progreso, en la caja. Desde Tu plata, a un toque (la fila de «Tu mes» lleva a esa caja).
- **Ver el saldo:** en Progreso, grande. En Tu plata no sale, salvo que Wilmer quiera la cifra chiquita en la fila de «Tu mes» (ver opción B).
- **Ver cuánto falta:** en Progreso, «Siguiente paso: faltan ₡600,000». Hoy esto ya está solo en Progreso; en Tu plata no se ve cuánto falta ni con la caja (hay que inferirlo de «2.2 meses», que a alguien sin educación financiera no le dice «te faltan 0.8»).

## 3. El cambio más chico que resuelve lo que ve Wilmer

### Opción A (recomendada): todo a Progreso

**Tu plata:** sale la caja entera (saldo, meses, «Agregué», «Usé», «Cómo va tu ahorro ›», chanchito). Queda solo la fila «Ahorro de emergencia · Por apartar −₡60,000 ›» en «Tu mes».
**Progreso:** la caja de hoy, más «Agregué» y «Usé» y el chanchito. Orden sugerido: rótulo, chanchito, saldo, «2.2 meses», barra, «Agregué» «Usé», «Siguiente paso» y «Entradas y salidas». Los botones van antes de las dos cajitas para que el que viene a anotar no tenga que pasar por lo informativo.

**Dos condiciones para que funcione:**
1. El «›» de la fila de «Tu mes» tiene que llevar a la caja del ahorro en Progreso, igual que hoy lo hace «Cómo va tu ahorro ›» (el spec dice que ese enlace cae «a la tarjeta del ahorro»: se reutiliza ese salto). Si hoy la fila abre otra cosa, hay que decidir qué gana.
2. El subtítulo de Tu plata, «Lo que te queda y tu ahorro.», deja de ser cierto. Pide **un texto nuevo** (ES y EN), por ejemplo «Lo que te queda este mes.». Lo decide Wilmer.

**Texto nuevo:** solo el subtítulo. Todo lo demás ya existe.
**Qué se pierde:** anotar desde Tu plata sin salir de la pestaña (pasa a un toque). El chanchito en Tu plata (se va con la caja; Tu plata queda con la repisa de arriba, que ya tiene un chanchito). Tu plata se acorta más de lo que midió Diseño (bien para el objetivo de 6w.7).
**Riesgo:** Progreso crece una fila de botones (unos 70 px más sobre las 2.27 pantallas que midió Diseño). Progreso pasa de pestaña «para mirar» a pestaña donde también se anota; es un cambio de carácter, pero en Deudas y Hoy ya se anota («Ya pagué»), así que «anotar donde vive la cosa» es coherente con el resto de la app. El día de pago, la persona que tiene la costumbre de abrir Tu plata necesita un toque más; no hay datos de con qué pestaña empieza la gente ese día, eso lo va a decir la beta. Y cambia el 6w.7 recién aprobado: por la regla 1, primero se corrige el spec.

**Por qué esta primero:** es la única que deja **un solo hogar** para el ahorro. Es fácil de explicar en una frase («el ahorro vive en Progreso») y resuelve de raíz lo que Wilmer vio; las otras dos solo lo maquillan.

### Opción B: una caja en Progreso; en Tu plata solo los botones

**Tu plata:** la caja se encoge a rótulo «Ahorro de emergencia», «Agregué» «Usé», y la fila «Cómo va tu ahorro · ₡1,800,000 ›» con el saldo chiquito a la derecha, como «Tus logros · 8 de 26 ›». Sin saldo grande, sin «2.2 meses». La fila de «Tu mes» se queda.
**Progreso:** la caja tal como está en 6w.7.

**Texto nuevo:** ninguno.
**Qué se pierde:** el saldo grande y los meses en Tu plata.
**Riesgo:** siguen siendo dos cajas con el mismo rótulo, y en Tu plata el ahorro sigue saliendo tres veces (subtítulo, fila, caja). Una caja con solo dos botones se ve vacía. Creo que Wilmer la seguiría viendo doble: resuelve lo «iguales», no lo «dos».

### Opción C: las dos cajas se quedan, pero cada una dice otra cosa

**Tu plata:** la caja como hoy (saldo grande, «2.2 meses», «Agregué», «Usé», «Cómo va tu ahorro ›»).
**Progreso:** la caja cambia de rótulo a «Cómo va tu ahorro» (texto que ya existe, y es justo a donde apunta el enlace de Tu plata), y sin el saldo grande: el titular pasa a ser «2.2 meses de lo básico» con la barra debajo, y luego «Siguiente paso» y «Entradas y salidas». Los colones quedan en «faltan ₡600,000».

**Texto nuevo:** ninguno (el rótulo ya existe como enlace; habría que confirmar que sirve como título de caja en EN).
**Qué se pierde:** el saldo en colones en Progreso.
**Riesgo:** sigue habiendo dos cajas del ahorro, aunque ya no empiecen igual. El saldo en colones queda solo en Tu plata y el «cuánto falta» solo en Progreso: la persona tiene que ir y venir para tener la foto completa, que es el enredo de hoy con otra cara. Es el cambio de código más chico, pero no el que resuelve lo que dijo Wilmer.

### Algo mejor que no estaba sobre la mesa

No veo nada claramente mejor que A. Una variante de A que vale considerar al construir: que el «›» de la fila «Por apartar» abra directo la hoja de «Agregué» con los ₡60,000 ya escritos, en vez de saltar a Progreso. Ahorraría un toque el día de pago. Pero es trabajo nuevo y una hoja nueva de texto; no lo propongo para v7.83. Se puede probar con personas después.

## Notas sueltas de las fotos (fuera de las tres preguntas)

- progreso-pantalla.png: el carrete de horas quedó a medio rodar («55 h» con un dígito fantasma debajo). Es la animación, no un error; aviso por si la foto se le enseña a alguien.
- La caja de Progreso no tiene chanchito y la de Tu plata sí. Con la opción A el chanchito se muda y la caja queda reconocible.
- Solo miré fotos de día a 440 px. De noche y a 320 px, no comprobado.

## Cómo llegué aquí

- **Supuse** que «Tu plata» significa lo del mes y «Progreso» lo acumulado, porque así los describe el pedido y así los leen los títulos («Lo que te queda», «Cómo va»). Si Wilmer piensa Tu plata como «todo lo que es plata mía», la opción A pierde fuerza.
- **Supuse** que el salto «a la tarjeta del ahorro» en Progreso ya existe (lo dice el 6w.7) y se puede reutilizar desde la fila de «Tu mes». No lo comprobé en el código.
- **Pesé más** la frase de Wilmer («dos cajas iguales») que la carga medida por Diseño. Por eso A, que agranda Progreso, va antes que C, que es menos código.
- **Dudas:** no sé a dónde lleva hoy el «›» de la fila «Por apartar», ni si la hoja de «Agregué» muestra el saldo, ni si todavía existe la lista «Cuando te pagan, en este orden» con el ✓ del ahorro (no sale en las fotos). No tengo datos de personas: lo del día de pago es razonamiento, no evidencia.
- **Sesgos posibles:** favorecer «un solo hogar» porque es la regla de simpleza más fácil de defender; y leer el enojo de Wilmer como preferencia por A, cuando él solo describió el síntoma.
- **Skills:** cargué `design:design-critique` y usé su lente de primera impresión, orden de lectura y usabilidad; dejé fuera su formato de tabla con emojis y la parte de contraste y tamaños de toque, que no eran la pregunta.
