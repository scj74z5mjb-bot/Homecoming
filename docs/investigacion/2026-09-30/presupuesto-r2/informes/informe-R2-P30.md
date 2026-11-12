# Informe R2 — P30: Jorge, 48, auditor interno (sector público)

Quincena; préstamos por planilla. Lee rápido: títulos y números. Versión D primero, después A. Capturas: `r2-P30-D-00..18.png`, `r2-P30-A-00..17.png`.

## Lo que no calza con mi vida (datos de ejemplo)
- «Te llega al mes ₡1,450,000» y «hasta el 24»: a mí me pagan por quincena. El corte del 24 al 24 no es mi mes. [ingreso]
- Préstamo Popular y Carro a mí me los rebajan por planilla: nunca «pago» nada, me llega el neto. El botón «Ya pagué» sobra para esas dos.
- «Vence el 20» y hoy es 30. ¿Está vencido o no lo anoté? Como auditor, eso es una alerta roja sin bandera. [vence20]
- El «¿Sabías que…?» habla de empresa privada. Yo soy público.

## Versión D (pestaña «Tu mes»)

| T | Logró | Toques | Dónde buscó primero |
|---|---|---|---|
| T1 | Sí | 0 | Hoy, tarjeta «Hasta que te paguen»: ₡41,292 |
| T2 | Sí | 5 | Tu mes → Lo básico → Comida → 270,000 → Listo → Cerrar |
| T3 | Sí | 2 | Fila «Tus deudas» en Tu mes (me mandó a Hoy) → pestaña Deudas |
| T4 | Sí | 3 | Progreso (nada) → Tu mes → fila «Apartá para imprevistos» |
| T5 | Sí | 0 | Misma hoja: «Te faltan ₡660,000» |
| T6 | Sí | 2 | Cerrar → fila «Gastos del año» |
| T7 | Sí | 2 | Hoy → «Ver de dónde sale» |
| T8 | Sí | 0 | Hoy, «Lo que sigue» |

**T1.** «₡41,292 libres hasta el 24. Está grande y arriba. Bien.» Después del cambio de comida bajó a ₡21,292: 1,450,000 − 820,000 − 520,000 − 60,000 − 28,708 = 21,292. Cuadra.

**T2.** «Comida, no hay que pensarlo.» La hoja «Cambiar» trae el número ya seleccionado: escribo y listo. Me gustó que el total de lo básico subiera a 820,000 ahí mismo. Lo que no me gustó: «Por semana: unos ₡4,000». 21,292 al mes son casi 5,000 por semana, no 4,000. Antes decía «unos 9,000» para 41,292, que son 9,500. Redondea para abajo siempre. [cuadre]

**T3.** «₡520,000. Según el plan.» Toqué la fila «Tus deudas» esperando el plan y me botó a Hoy, a «Pagos de este mes». Ahí sí: 140 + 165 + 215 = 520. Para saber de dónde sale fui a Deudas: «Pagás ₡520,000 al mes, ₡84,500 más que los mínimos». Eso lo entiendo: mínimos 435,500 más 84,500 de abono. La fila debió llevarme ahí directo.

**T4.** Busqué en Progreso por instinto («progreso = ahorro») y no hay nada del ahorro arriba. Volví a Tu mes. La fila dice «Apartá para imprevistos ₡60,000 — Apartado ✓». Un segundo pensé «¿60,000 es lo que tengo?». No: es lo del mes. Toqué y ahí está: ₡1,800,000, 2.1 meses. Pero 1,800,000 ÷ 820,000 = 2.19. Eso es 2.2, no 2.1. Trunca. [cuadre]

**T5.** «₡660,000 para tres meses (2,460,000). A 60,000 al mes, 11 meses: agosto 2027.» Cuadra.

**T6.** Marchamo: diciembre, ₡210,000. 14,500 + 210,000 + 120,000 = 344,500 ÷ 12 = 28,708. Cuadra. Riteve en marzo y Marchamo en diciembre, correcto para Costa Rica.

**T7.** «Para ver cuánto gasto en cada cosa toco “Ver de dónde sale”.» Abre una hoja titulada «TU MES — Te quedan ₡21,292» con lo mismo que la pestaña Tu mes, pero desglosado. Dos «Tu mes» distintos, mismo contenido. [dostumes] Y ojo: eso es lo planeado, no lo gastado. Si mañana quiero revisar cuánto gasté de verdad en comida, aquí no hay dónde anotarlo ni compararlo. [gastoreal]

**T8.** «Pagá el Carro: ₡215,000, Ya pagué.» Claro. Pero «vence el 20» un 30 de setiembre sin ninguna señal de atraso me quita confianza. [vence20]

**Extra (D).** Abajo en Tu mes hay «Tu aguinaldo ₡1,450,000». Nadie me preguntó cuánto es mi aguinaldo; la app lo supuso igual al salario. Al abrirlo sugiere 660,000 al ahorro, 553,000 a Tarjeta BAC y 237,000 para mí. La suma da 1,450,000. ¿Por qué 553,000 a la tarjeta y no el saldo? No lo explica. Un auditor no acepta un número sin su origen. [desconfianza]

## Versión A (pestaña «Tu plata»)

| T | Logró | Toques | Dónde buscó primero |
|---|---|---|---|
| T1 | Sí | 0 | Hoy: ₡41,292 |
| T2 | Sí | 5 | Tu plata → Lo básico → Comida → 270,000 → Listo → Cerrar |
| T3 | Sí | 2 | Fila «Tus deudas» (a Hoy) → Deudas |
| T4 | Sí | 1 | Tu plata, bajar: «Ahorro de emergencia ₡1,800,000» |
| T5 | Sí | 0 | Misma tarjeta: ₡660,000 |
| T6 | Sí | 1 | Fila «Gastos del año» |
| T7 | Sí | 2 | Hoy → «Ver de dónde sale» |
| T8 | Sí | 0 | Hoy, «Lo que sigue» |

Hoy es idéntico en A y D. Las hojas de lo básico, de las deudas y de gastos del año también. Lo que cambia es la pestaña del medio.

**T2.** Igual que D. Mismo «unos ₡4,000 por semana» que no cuadra con 21,292. [cuadre]

**T3.** La fila «Tus deudas» también me manda a Hoy. Mismo rodeo.

**T4.** Aquí sí: bajé una vez y el ahorro está a la vista con su barra de 1, 2 y 3 meses. Un toque. Eso es lo que esperaba de un «Tu plata». Mismo «2.1 meses» truncado.

**Fila que no hace nada.** Al final de la lista hay «☐ Lo que te queda ₡21,292» con un cuadrito. Lo toqué pensando que se marcaba o abría algo. Nada. [filasA]

**Nombres.** La pestaña se llama «Tu plata», la tarjeta de arriba «Tu mes» y la hoja de «Ver de dónde sale» también «Tu mes». Tres rótulos para dos cosas. [dostumes]

**T7 y T8.** Igual que D. Lo mismo del gasto real: no está. [gastoreal]

## ¿A o D?
**A, por poco.** En mi voz: «Las dos me dan los mismos números y los números cuadran, salvo el redondeo por semana y los meses de ahorro. A me enseña el ahorro sin tocar; en D lo escondieron detrás de una fila que dice ₡60,000 y por un segundo creés que eso es todo lo que tenés. D me pone un aguinaldo que yo nunca le di. Eso, en mi trabajo, se llama dato sin fuente.»

## ¿La usaría?
Quizá. Para las tarjetas sí. Para lo de planilla no me sirve: el Popular y el carro me los rebajan antes de que la plata llegue. Necesito decirle «este me lo rebajan» y que me enseñe el neto por quincena, no un mes del 24 al 24.

## Qué le falta a alguien como yo
- Quincena de verdad: dos cortes, no uno.
- Deudas por planilla marcadas como «rebajado», sin «Ya pagué».
- Gasto real contra lo planeado, aunque sea un número al mes por categoría.
- Que un pago vencido se vea vencido.
- Que cada número sugerido (553,000 a la tarjeta, 4,000 por semana) tenga su «así lo saqué».

## 3 problemas más graves
**D**
1. El ahorro total está escondido detrás de una fila que muestra ₡60,000: invita a leer mal.
2. «Tu aguinaldo» prellenado con el salario y repartido sin explicar el porqué de cada monto.
3. La fila «Tus deudas» manda a Hoy, no al plan; y dos pantallas se llaman «Tu mes».

**A**
1. «☐ Lo que te queda» parece tocable y no hace nada.
2. Tres nombres (Tu plata, Tu mes, Tu mes) para la misma plata.
3. La fila «Tus deudas» manda a Hoy, no al plan.

**Las dos**
- «Unos ₡4,000 por semana» para 21,292; «2.1 meses» para 2.19. Redondeos que un lector de números nota.
- «Vence el 20» un 30 sin aviso.
- El mes del 24 al 24 no es una quincena.

## Etiquetas que pasaron de verdad
ingreso, vence20, cuadre, dostumes, filasA, desconfianza, gastoreal.
No pasaron: ahorro60 (dudó un segundo, no lo contestó), suma (la app sumó), minimos, letra, ordenes, dosnombres.

## Nota fuera del personaje: límites de la simulación
- Soy un modelo mirando capturas, no una persona con prisa real. La «impaciencia» y el «instinto de ir a Progreso» son suposiciones razonables para un auditor, no observación.
- No hubo teclado real ni gestos; «type» y «click» siempre aciertan. Un dedo real podría fallar en «Comida» o cerrar la hoja sin querer.
- Las capturas muestran el aviso «Listo. Lo cambiamos.» pegado en varias pantallas; asumo que es por la velocidad del guion, no un defecto, pero no lo verifiqué.
- Los toques que cuento son los que Jorge habría dado; además hice capturas exploratorias (scrolls, Progreso, aguinaldo) que no cuento como toques de tarea, salvo las que anoté como rodeo.
- La preferencia por A es débil: el ahorro a la vista pesó más que el aguinaldo de D. Otra persona con el mismo perfil podría preferir D justamente por el aguinaldo.
- Lo de «redondea para abajo» lo deduzco de dos casos (9,000 y 4,000); no revisé el código.
