# Síntesis de la ronda 2: A contra D con el prototipo reparado

Fecha: 2026-10-01. Para Wilmer.

**Qué se probó.** El mismo prototipo de la ronda 1, reparado en cuatro pasadas (r2b–r2d) hasta que un verificador independiente lo aprobó contra la app v7.50: números que salen de las mismas funciones de la app, cero filas muertas, textos palabra por palabra de `I18N.es`, consejo del día real, aguinaldo con la regla de la app. Lo que sigue siendo distinto es solo el diseño A/D: en **A** la pestaña se llama «Tu plata» y «Tu mes» es una tarjeta con «Ver tu mes ›»; en **D** la pestaña se llama «Tu mes», la lista empieza por «Te llega al mes», y el ahorro, los gastos del año y el aguinaldo viven detrás de filas.

**Quiénes.** Las 34 personas simuladas de la ronda 1 más dos nuevas: T1 (la tester real de Wilmer, 62 años, renta) y T2 (su hija, 30, minicuotas). 8 tareas en A y en D, cada versión desde cero, orden alternado. Todo es simulación: el mismo modelo haciendo de 36 personas mirando capturas. Lo digo desde el principio y lo repito en (f).

**Archivos.** Datos por persona: `voces_r2_datos.py` (mismo esquema que `voces_datos.py`). Informes: `informe-R2-*.md`. Reparación: `r2-reparacion.md`; verificación: `r2-verificacion.md`.

---

## (a) A contra D: ronda 2 y ronda 1

### Totales

| | Ronda 1 (prototipo con errores) | Ronda 2 (reparado) |
|---|---|---|
| Prefieren **A** | 7 de 39 informes (7 de 34 personas) | **23 de 36** |
| Prefieren **D** | 32 de 39 (27 de 34 personas) | **13 de 36** |
| «Clara» | 35 de 39 | **2 de 36** (P20 y P25, las dos por A) |
| «Por poco» | 4 de 39 | **34 de 36** |

El dato que más pesa no es 23 contra 13. Es que **34 de 36 dijeron «por poco»**, y 11 de los que eligieron una versión dijeron en la misma frase qué rescatarían de la otra (P13, P15, P18, P22, P24, P31: «el nombre Tu mes de D»; P9, P11, P18, P27, P29: «si D me deja el ahorro a la vista, D»). Con el prototipo reparado, A y D se ven casi iguales para casi todos.

### Por grupo

| Grupo | n | Ronda 1 (última corrida por persona) | Ronda 2 |
|---|---|---|---|
| Primera tanda (P1–P5) | 5 | D 5 · A 0 | **A 5 · D 0** |
| Jóvenes (P6–P9) | 4 | D 4 · A 0 | A 1 · **D 3** |
| Como Doña Ligia (P10–P14) | 5 | D 4 · A 1 | **A 3** · D 2 |
| Corporativos (P15–P34) | 20 | D 14 · A 6 | **A 14** · D 6 |
| Reales (T1, T2) | 2 | — | **D 2** |

Los corporativos se dieron vuelta casi exactos (de 14–6 por D a 14–6 por A). La primera tanda pasó de 5–0 por D a 5–0 por A. Los jóvenes y las dos personas reales se quedan con D; «como Doña Ligia» se parte.

### Orden de prueba

Ronda 2: de los 18 que vieron A primero, 11 eligieron A; de los 18 que vieron D primero, 12 eligieron A. No hay efecto del orden visible. (En la ronda 1 el orden se cambió para 24 de las 34 personas; ver la tabla.)

### Quién cambió de preferencia

| Persona | Grupo | Ronda 1 | Ronda 2 | Orden R1 / R2 |
|---|---|---|---|---|
| P1 Marta | Primera tanda | D (v1 y v2) | **A** por poco | A→D / A→D |
| P2 Don Rodolfo | Primera tanda | D (v1 y v2) | **A** por poco | D→A / D→A |
| P3 Kevin | Primera tanda | D (v1 y v2) | **A** por poco | A→D / A→D |
| P4 Daniela | Primera tanda | D (v1 y v2) | **A** por poco | D→A / D→A |
| P5 Doña Ligia | Primera tanda | D (v1 y v2) | **A** por poco | A→D / A→D |
| P6 Josué | Jóvenes | D | D por poco | A→D / D→A |
| P7 Valeria | Jóvenes | D | D por poco | D→A / A→D |
| P8 Bryan | Jóvenes | D | **A** por poco | A→D / D→A |
| P9 Sofía | Jóvenes | D | D por poco | D→A / A→D |
| P10 Don Efraín | Como Doña Ligia | D | **A** por poco | A→D / D→A |
| P11 Doña Marielos | Como Doña Ligia | D | D por poco | D→A / A→D |
| P12 Doña Carmen | Como Doña Ligia | D | D por poco | A→D / D→A |
| P13 Don Olman | Como Doña Ligia | A | A por poco | D→A / A→D |
| P14 Doña Rosa | Como Doña Ligia | D | **A** por poco | A→D / D→A |
| P15 Andrea | Corporativos | D | **A** por poco | A→D / A→D |
| P16 Luis | Corporativos | D | **A** por poco | D→A / A→D |
| P17 Natalia | Corporativos | D | **A** por poco | A→D / D→A |
| P18 Carlos | Corporativos | A | A por poco | D→A / A→D |
| P19 Mariana | Corporativos | D | **A** por poco | A→D / D→A |
| P20 Diego | Corporativos | A | A **clara** | D→A / A→D |
| P21 Paola | Corporativos | D | **A** por poco | A→D / D→A |
| P22 Andrés | Corporativos | A | A por poco | D→A / A→D |
| P23 Karla | Corporativos | D | D por poco | A→D / D→A |
| P24 Esteban | Corporativos | D | **A** por poco | D→A / D→A |
| P25 Gabriela | Corporativos | D | **A clara** | A→D / A→D |
| P26 Roberto | Corporativos | A | A por poco | D→A / D→A |
| P27 Silvia | Corporativos | D | D por poco | A→D / A→D |
| P28 Fabián | Corporativos | A | **D** por poco | D→A / D→A |
| P29 Laura | Corporativos | D | D por poco | A→D / A→D |
| P30 Jorge | Corporativos | A | A por poco | D→A / D→A |
| P31 Daniel | Corporativos | D | **A** por poco | A→D / A→D |
| P32 Verónica | Corporativos | D | D por poco | D→A / D→A |
| P33 Alejandro | Corporativos | D | D por poco | A→D / A→D |
| P34 Melissa | Corporativos | D | **A** por poco | D→A / D→A |
| T1 Doña (tester real) | Reales | — | D por poco | — / A→D |
| T2 Hija | Reales | — | D por poco | — / D→A |

Resumen: **17 pasaron de D a A**, 10 siguen en D, 6 siguen en A, **1 pasó de A a D** (P28 Fabián, el de YNAB: «una pestaña con una lista»). De las 34 personas repetidas, 18 cambiaron (53 %). Casi todas las que cambiaron dicen por qué con las mismas palabras: en la ronda 1 A tenía filas que no abrían y el ahorro «al fondo»; ahora que las filas abren, lo que pesa es que **en D el ahorro acumulado no está en ninguna pantalla** y en A sí.

**Ojo con leer esto como «ahora gana A».** Si 18 de 34 personas simuladas cambian de bando al arreglar un prototipo, lo que eso mide es qué tan sensibles son las preferencias simuladas a los errores del prototipo, no qué prefiere la gente. Lo que sí se sostiene en las dos rondas es la lista de tropiezos de (b).

---

## (b) Qué quejas desaparecieron y cuáles siguen

Comparo etiquetas por persona (ronda 1: última corrida de cada una de las 34; ronda 2: las 36). Las etiquetas cambiaron de sentido en dos casos y lo digo en la tabla.

| Etiqueta | R1 (de 34) | R2 (de 36) | Qué pasó | De quién es |
|---|---|---|---|---|
| **metaproto** (meta fija del ahorro) | 5 | **0** | Desapareció. | Era del prototipo. |
| **filasA** (filas de A que no hacen nada) | 28 | **10** | Casi desapareció. Las 10 de ahora son **una sola fila**: «☐ Lo que te queda ₡41,292» al final de la leyenda de A, que es diseño de A y no abre nada («¿Y esto para qué tiene cuadrito?», T1; «¿Lo toqué mal?», P12). Más 3 toques a la pestaña con una hoja abierta y 2 a «Te llega al mes» para corregir el salario (P18, P29). | Era del prototipo (las 11 filas muertas). Lo que queda es **diseño de A** (la fila con cuadrito) y una pregunta para la app (¿«Te llega al mes» debería dejar cambiar el salario?). |
| **cuadre** | 20 | 23 | Cambió de sentido. En R1 era «₡305,000 de ₡520,000 no cuadra» y «BAC ₡55,500» (errores del prototipo): desapareció del todo. En R2 son tres cosas de la app: **«2.1 meses»** cuando 1,800,000 ÷ 820,000 = 2.19 (23 informes lo dividen y piden 2.2; la app trunca a un decimal), **«unos ₡4,000 por semana»** cuando 21,292 ÷ 4 ≈ 5,000 (6 informes; la app hace 7 × piso(libre ÷ días del período), redondeado a ₡1,000), y horas que no cuadran entre deudas (P1). Ninguna de las tres rompe una suma; las tres quitan confianza a quien divide. | Lo de R1 era del prototipo. Lo de R2 es **de la app** (reglas de redondeo). |
| **ahorro60** (₡60,000 leído como lo ahorrado) | 15 | **19** | Sigue, y es el tropiezo que más separa A de D. En R2, 19 personas lo dijeron o casi; en D, 5 de ellas solo salieron tocando la fila (P5, P8, P20, P25, P31) y 2 no salieron (P13, P25: contestaron ₡60,000 y se quedaron). En A lo salva la tarjeta grande al bajar. | **De la app:** la fila «Apartá para imprevistos ₡60,000 · Apartado ✓» existe así en Tu plata (`mn_o_fund`, `mn_o_fund_done`). D lo empeora porque quita la tarjeta. |
| **dosnombres** («Apartá para imprevistos» / «Ahorro de emergencia») | 8 | **30** | Creció. Ahora casi todos lo nombran porque el texto es el de la app y la fila abre la hoja: ven los dos nombres uno detrás del otro («Arriba dice imprevistos y aquí emergencia», P12). | **De la app** (`mn_o_fund` y `eb_fund`). |
| **minimos** («según el plan», «mínimos», «+ ₡84,500 más») | 13 | 15 | Sigue igual. Ahora el texto es exacto: «Tu pago del mes, según el plan» (`mn_o_debts_s`) y «₡84,500 más que los mínimos» (`plan_budget`). 11 personas dejaron T3 «a medias» en las dos versiones por esto: dan el 520,000 pero no saben qué es «el plan» ni si son mínimos. Préstamos: «la cuota es la cuota» (P2). | **De la app.** |
| **ingreso** («el 24», «al mes», salario fijo) | 12 | **32** | Creció. En R2 la hoja dice «Te llega al mes ₡1,450,000» y «Te quedan hasta el 24» (textos de la app), y casi todos los perfiles cobran quincenal, semanal, por pensión, renta o comisión. | **De la app** (un solo día de pago, un salario mensual). Parte es de los **datos de ejemplo** (₡1,450,000 el 24 no es de nadie). |
| **vence20** («Vence el 20» con fecha 30) | 18 | **36 de 36** | Todos. «¿Ya se me pasó o es el 20 de octubre?» Nadie lo resolvió; 6 preguntaron si les cobran mora. | **De la app:** `focus_body` «Vence el {day}. Este mes ya pagaste…» no dice el mes ni si está vencido. (El reloj fijo del 30 de setiembre lo hace más visible, pero pasa cada mes después del día de pago.) |
| **dostumes** (dos pantallas «Tu mes») | 6 | **35 de 36** | Casi todos. En A: pestaña «Tu plata», tarjeta «Tu mes», hoja «Tu mes» desde «Ver tu mes ›» y desde «Ver de dónde sale» en Hoy. En D: pestaña «Tu mes» y la misma hoja «Tu mes» desde Hoy. «¿Cuál es el Tu mes de verdad?» (T1). | **Del diseño A/D, no de la app.** «Tu mes» no existe en `index.html`; el recibo de la app se titula «Te quedan ₡41,292». Cualquiera de las dos versiones que se construya tiene que resolver esto: una sola cosa puede llamarse «Tu mes». |
| **desconfianza** (aguinaldo prellenado, datos ajenos) | 7 | **32** | Creció. Lo que más pesa es la tarjeta «Tu aguinaldo ₡1,450,000» con el reparto sugerido: «es mi salario, no mi aguinaldo» (P1), «si adivinan eso, ¿qué más adivinan?» (P22), «para gente con patrón» (P14, P3, P33, P10). En A estorba en medio de la pestaña; en D ocupa el lugar donde esperaban el ahorro. | **De los datos de ejemplo** (`loadDemo('base')` trae `aguinaldo: 1450000`, igual al salario) y del **diseño** (la tarjeta se muestra en setiembre con monto y reparto). La regla del reparto es de la app. |
| **gastoreal** (lo gastado contra lo planeado) | 9 | **26** | Creció, sobre todo en corporativos (18 de 20) y «como Doña Ligia» (4 de 5). «Esto es lo que planeé, no lo que gasté» aparece casi con las mismas palabras en 27 informes. Es la razón de que T7 quede «a medias» en 10 (A) y 7 (D). | **De la app** (decisión de producto: no hay registro de gasto real). No es de A ni de D. |
| **ordenes** (que la app diga qué hacer) | 8 | 15 | Sigue. T8 «a medias» en 15 de 36, igual en A y en D: la app dice «pagá el carro» y nada sobre los ₡21,292 que quedan. | **De la app.** |
| **suma** (sumar a mano) | 4 | 16 | Creció: 250 + 20 para cambiar comida (la app pide el total nuevo) y 140 + 165 + 215 para confirmar los 520,000 cuando «Tus deudas» manda a Hoy sin total. | **De la app** (así funciona la fila «Tus deudas»: `data-scroll="payList"`). |
| **letra** (gris chica junto a los números) | 6 | 11 | Sigue, en los mismos perfiles (mayores y T1, T2). «₡17,500 al mes» junto a «₡210,000». | **De la app.** |

Dos cosas más que no tienen etiqueta y se repiten:

- **«Tus deudas» salta a Hoy sin aviso** (29 informes lo mencionan: «me sacó de la pantalla», «me botó a Hoy»). Es lo que hace la app con esa fila. Hallazgo sobre la app.
- **El campo del aguinaldo y «Te llega al mes» no se pueden corregir desde la lista** (P18, P29): querían poner su salario real.

**En corto:** lo que era del prototipo se fue (metaproto, filas muertas, el ₡305,000 que no cuadraba, el período «del 24 al 23»). Lo que sigue son **tres cosas de la app** que valen igual para A y para D (el ahorro con dos nombres y la fila de ₡60,000; «según el plan» / «mínimos»; «Vence el 20» sin mes), **dos del diseño del prototipo** que hay que resolver antes de construir cualquiera (dos «Tu mes»; la fila «Lo que te queda» con cuadrito en A) y **dos de los datos de ejemplo** (aguinaldo igual al salario; «₡1,450,000 el 24» que no calza con nadie).

---

## (c) La tester real (T1) y su hija (T2)

Las dos son **personas simuladas construidas a partir de la nota de Wilmer** (`00-sesion-beta-tester.md`). No son la señora ni su hija. Lo que coincide con la sesión real vale algo; lo que no, es suposición del modelo.

### T1, «Doña» (62, renta, préstamo familiar)

Eligió **D por poco**. Logró T1, T2, T5, T6 y T7 en las dos; T3, T4 y T8 a medias en las dos. **Contestó ₡60,000 como ahorro en A y en D**: en A porque no bajó la pantalla («no sabía que seguía»); en D porque no hay dónde verlo.

Citas:
- «₡41,292. Dice hasta el 24. A mí nadie me paga el 24, la renta me cae cuando me cae.»
- «₡520,000. ¿Según cuál plan? Yo no hice ningún plan. ¿Qué son los mínimos?»
- «₡60,000. Ahí dice apartado, con chulito. … ¡Ah no, entonces es un millón ochocientos! ¿Y los 60,000 qué son?»
- «¿Y esto para qué tiene cuadrito?» (A, fila «Lo que te queda»)
- «Me muestra números. Yo quiero que me diga: hoy guardá tanto, hoy pagá tanto.»
- «La D, por poquito. ‹Tu mes› y ‹Lo que te queda› los entiendo sin pensar. ‹Tu plata› suena a todo y a nada. Pero en la D el ahorro no aparece en ninguna pantalla.»

Lo que pidió: que la app pregunte cómo le entra la plata y no hable de salario, el 24, aguinaldo ni horas si no aplica; «le debo a mi hermana» sin tasa ni mínimos; poner «20,000 más» sin sumar; un solo nombre para el ahorro; «vence el 20» con mes; letra más grande.

**Dónde se parece a la sesión real:**
- «Mínimos» y «plan» la frenan. Real: Wilmer dice que los vio en Tu plan y en Deudas y no los entendió. Simulado: igual, en la fila «Tus deudas» y en Tu plan.
- No sabe que la pantalla sigue hacia abajo. Real: no vio «próximos pasos» cortado hasta que preguntó. Simulado: por eso contestó ₡60,000 en A sin llegar a la tarjeta del ahorro.
- Letra pequeña que compite. Real: con anteojos, textos pequeños que competían. Simulado: «₡17,500 al mes» gris junto a «₡210,000»; «Al mes» en el campo.
- Sin salario. Real: la pregunta del salario no le calzaba. Simulado: «hasta el 24», «te llega al mes», «horas de trabajo» no son suyos.
- No toca cuando no entiende. Real: pregunta o se detiene. Simulado: en D se quedó con ₡60,000 hasta que «tocó por la flechita». **El propio informe lo advierte:** sola quizá no habría tocado y T4–T6 serían «no logró».
- «Tu plata» no le dice nada. Real: el ícono le pareció una medusa o una campana. Simulado: «suena a todo y a nada».

**Dónde no se parece o no se puede comparar:**
- La sesión real tropezó en la **bienvenida en inglés, las 3 preguntas, el recorrido, Armá tu plan, Progreso y Ajustes**. Nada de eso estaba en las 8 tareas; el prototipo abre en Hoy con datos cargados. La parte más dura de la sesión real no se probó aquí.
- Los datos: ella usó «Dos caminos distintos» (préstamo familiar); el prototipo traía tarjetas y carro. Varias quejas de «no calza con mi vida» vienen de eso.
- El prototipo corre al 130 % de zoom; su teléfono no se sabe.
- La preferencia D «por poquito» se apoya en dos palabras («Tu mes», «Lo que te queda»). Ella misma dice: «Si no, me da igual: son casi la misma cosa.»

### T2, la hija (30, minicuotas y tasa cero, abrumada)

Eligió **D por poco**. Casi todo en las dos; T3, T4 y T8 a medias en las dos; T7 a medias en A («¿Tu plata? ¿Eso es gastos o ahorros?»). Dijo «60 mil» primero en las dos.

Citas:
- «60 mil.» … «¡¿1.8 millones?! Ah no, lo de 60 es lo que aparto al mes.»
- «Según el plan… ¿cuál plan? Yo no armé ninguno.»
- «¿Y por qué me cambió de pestaña?» (fila «Tus deudas»)
- «Que pague el carro, 215 mil. Pero no me dice qué hago con los 21 mil que me quedan. Yo quiero que me diga.»
- «Tu plata no sé si es ahorro o gasto. Tu mes sí me dice qué hay ahí.»
- «Mi vida son 8 cuotitas de Credix, Gollo, el Walmart… y aquí solo veo tres deudas grandes de otra persona.»
- «Vence el 20 y hoy es 30. ¿Estoy atrasada? Me da ansiedad y no me dice.»

Lo que pidió: meter compras a cuotas sin intereses como lo que son, muchas y chiquitas; una orden para hoy («Metele 15 mil a Credix»); que tocar una fila no la mande a otra pestaña; «hoy pagá esto» con fecha real.

**Dónde se parece a lo que contó Wilmer:** quiere que el teléfono le diga qué hacer (T8 «a medias» y la cita de los 21 mil); minicuotas y tasa cero que la app no sabe anotar (ya está en la nota como decisión de producto); poca paciencia con el texto («mucha letra, yo voy a la fila»: no leyó los dos párrafos de «Tus gastos básicos»).

**Dónde es suposición:** de la hija real solo se sabe lo de la nota. Que sea asalariada con pago fijo (por eso no marcó «ingreso»), que no tenga carro ni ahorro grande, que dude entre «Tu plata» y «Progreso», que el aguinaldo le parezca anuncio: todo es del modelo. Y el informe reconoce que una persona impaciente real tocaría más veces fuera de lugar de lo que él contó.

**Lo que las dos comparten y pesa más que A/D:** las dos contestaron ₡60,000; las dos no saben qué es «el plan»; las dos quieren una orden para hoy; las dos tropiezan con «vence el 20». Las dos eligen D por el nombre, y las dos dicen que D les esconde el ahorro. Para estas dos, la diferencia A/D es menor que lo que falla en ambas.

---

## (d) Las 8 tareas: dónde falla la gente

Ronda 2, 36 personas. «Falla» = «a medias» o «no». (No comparo con la ronda 1: allí 19 personas hicieron 5 tareas y 20 hicieron 8, con el prototipo con errores.)

| Tarea | A: fallan | D: fallan | Qué pasa |
|---|---|---|---|
| T1 ¿Cuánto te queda hasta que te paguen? | 0 | 0 | Todos la ven en Hoy. La duda es «¿hasta el 24?». |
| T2 ₡20,000 más en comida | 0 | 0 | Todos. 5 toques en las dos. Hay que sumar 250 + 20 (16 lo dicen). |
| T3 ¿Cuánto a las deudas y de dónde sale? | **11** | **11** | Las mismas 11 en las dos. Dan 520,000 pero no saben qué es «según el plan» ni si son mínimos. «Tus deudas» salta a Hoy. |
| T4 ¿Cuánto llevás ahorrado? | **9** | **14** (12 a medias, **2 no**) | La única tarea donde A y D se separan. En A, 9 dicen ₡60,000 y se corrigen al bajar. En D, 14: 12 se corrigen tocando la fila; **P13 y P25 se quedan en ₡60,000**. 5 personas la logran en A y no en D (P5, P8, P20, P25, P31). |
| T5 ¿Cuánto falta para 3 meses? | 0 | 1 | Casi todos, porque llegan desde la hoja del ahorro. La que falla en D (P13) es porque no llegó a la hoja. |
| T6 ¿Cuándo y cuánto el Marchamo? | 0 | 0 | Todos. «₡17,500 al mes» gris hace dudar a 4. |
| T7 Mañana, ¿qué tocás para ver cuánto gastás? | **10** | **7** | Casi siempre «a medias» por la misma razón: tocan el lugar correcto pero dicen que ahí está lo planeado y no lo gastado. 4 fallan en A y no en D (P6, P24, P28, T2): dudan de «Tu plata». |
| T8 ¿Qué te dice la app que hagás? | **15** | **15** | Las mismas 15. «Pagá el carro» y nada sobre lo que queda. |

Por grupo (fallas A / D en T3, T4, T7, T8):
- Primera tanda (5): T3 3/3 · T4 1/2 · T7 0/0 · T8 3/3.
- Jóvenes (4): T3 2/2 · T4 3/4 · T7 1/0 · T8 1/1.
- Como Doña Ligia (5): T3 3/3 · T4 3/3 · T7 1/1 · T8 1/1 (más T5 0/1).
- Corporativos (20): T3 1/1 · T4 0/3 · T7 7/6 · T8 8/8.
- Reales (2): T3 2/2 · T4 2/2 · T7 1/0 · T8 2/2.

Los perfiles sin educación financiera fallan T3 y T4 (vocabulario y ahorro); los corporativos fallan T7 y T8 (quieren gasto real y una orden). **T4 en D** es el único punto donde el diseño cambia el resultado.

**Toques perdidos:** A 36 en total, D 62. 19 personas perdieron más en D, 8 más en A, 9 igual. Nadie llegó a 4 perdidos en A; en D llegaron P5 (4), P13 (4) y P25 (7), las tres buscando el ahorro. Los perdidos de A son casi todos la fila «Lo que te queda» con cuadrito.

**¿La usarían?** 36 de 36 «quizá». Nadie «sí», nadie «no». Las condiciones se repiten: que calce con su quincena o ingreso, anotar gasto real, sus deudas de verdad, y que un número no deje de cuadrar.

---

## (e) Qué cambia respecto al veredicto «híbrido» y qué no

El veredicto de `presupuesto-A-vs-D-investigacion.md` fue: construir A de modo que pasar a D sea renombrar y reordenar; probar las dos con 5–8 personas reales; pasar a D solo si (1) 2 o más no encuentran el desglose en A **y** (2) 3 de 5 abren el mes cada semana; no pasar si 2 o más no encuentran el ahorro en D o D les pesa.

**Lo que esta ronda apoya (con la salvedad de que es simulación):**
- **«D no esconde menos que A; esconde otras cosas.»** Es exactamente lo que pasó: 0 personas dejaron de encontrar el desglose en A (T2 y T7 se logran) y 14 tropezaron con el ahorro en D, 2 sin salir. La ronda 1 no lo mostraba porque las filas muertas de A tapaban todo lo demás.
- **La condición «no pasar a D si 2 o más no encuentran el ahorro»** se cumpliría de sobra con estas personas simuladas (2 no lo encontraron, 12 solo tocando una fila que dice otra cosa). Si personas reales se parecen en esto, D tal como está diseñado pierde.
- **El ahorro, los gastos del año y el aguinaldo con hoja propia desde ya** (pieza 4 del híbrido): la ronda 2 ya lo tenía y funcionó; nadie se quejó de las hojas del Marchamo ni del ahorro una vez adentro.
- **El nombre se queda «Tu plata» con «Tu mes» como título de la tarjeta** (condición 3): aquí la ronda **contradice a medias**. las 13 que eligieron D lo hicieron sobre todo por el nombre y por «Te llega al mes» arriba, y 6 de las que eligieron A dijeron que el nombre o la lista de D es mejor (P13, P15, P18, P22, P24, P31: «si a A le ponen el nombre de D, listo»). «Tu plata» les suena a ahorro o a banco (P12, P24, T1, T2). Pero «Tu mes» en la pestaña **y** en la hoja del recibo confundió a 35 de 36. El nombre no está resuelto en ninguna de las dos.

**Lo que cambia:**
- **El riesgo «el presupuesto no se encuentra en A» (alto, en la tabla de riesgos) no apareció.** En la ronda 2, con la tarjeta mostrando el número y «Ver tu mes ›», todos llegaron. Lo que sí apareció en A es ruido: dos «Tu mes», el aguinaldo en medio, la fila con cuadrito, «Tu plata» que no dice qué hay. Son arreglables sin cambiar de A a D.
- **El riesgo «D se siente como contabilidad» (medio-alto) tampoco apareció.** Nadie dijo que D le pese; al contrario, «más limpia», «una lista y punto» (P32, P28). Lo que le reprochan a D es concreto: el ahorro escondido y la tarjeta del aguinaldo donde esperaban el ahorro.
- **Hay un tercer diseño que casi todos describen sin que nadie se lo pida:** la lista de D («Te llega al mes» arriba, las cuatro filas, lo que te queda) **con la tarjeta del ahorro a la vista debajo**, y una sola cosa llamada «Tu mes». P9, P11, P18, P20, P24, P27, P29 lo piden con esas palabras. La investigación lo llamó híbrido en el sentido técnico (A preparada para D); las personas lo piden en el sentido de pantalla.
- **La prueba con personas reales se puede acortar.** De las 8 tareas, T1, T2, T5 y T6 no discriminan nada (0 fallas); T3 y T8 fallan igual en A y en D (son de la app). Lo que separa A de D son **T4 (el ahorro) y T7 (qué tocás)**. Con 5–8 personas reales, esas dos tareas y el nombre de la pestaña es lo que hay que medir; lo demás ya se sabe que falla.

**Lo que no cambia:**
- **No hay dato de frecuencia de uso** (condición 2 del veredicto: 3 de 5 abren el mes cada semana). Una simulación de 20 minutos no puede darlo. Sigue siendo lo que decide si D vale la pena, y sigue sin medirse.
- **Los umbrales son criterio del investigador** y siguen sin probarse con nadie real.
- **Las tres fallas de la app** (ahorro con dos nombres y fila de ₡60,000; «según el plan» / «mínimos»; «Vence el 20» sin mes) son previas a A/D y la ronda 2 las confirma con texto exacto de la app. Van al spec como hallazgos aparte de esta decisión.

---

## (f) Lo que sigue siendo simulación y no dato

- **Las 36 personas son el mismo modelo** leyendo capturas y escribiendo en primera persona. Lee interfaces mejor que cualquier persona real de 62 años y peor que nadie en «no sé si tocar». Los informes de T1 y T2 lo dicen ellos mismos: los toques son un piso, no un techo; sola, T1 quizá no habría tocado la fila y habría fallado T4–T6.
- **18 de 34 cambiaron de bando entre rondas.** Eso mide qué tan frágil es la «preferencia» simulada, no una preferencia.
- **El 23–13 no es una proporción de nada.** Los grupos no son una muestra; 20 de 36 son corporativos porque así se armó la ronda 1. Entre los perfiles de la beta (sin educación financiera: primera tanda, jóvenes, como Doña Ligia, reales) el conteo es **A 9, D 7**: empate.
- **Las dos personas reales no son reales.** T1 y T2 salen de una nota de memoria de Wilmer, sin grabación. Lo que coincide con la nota (mínimos, plan, bajar la pantalla, letra, salario) vale como «el prototipo reproduce lo que Wilmer vio»; lo demás es relleno del modelo.
- **Los datos de ejemplo distorsionan.** «₡1,450,000 el 24», carro, Marchamo y un aguinaldo igual al salario no son de nadie; 32 de 36 lo dijeron. Con los números propios de cada persona, «desconfianza» e «ingreso» bajarían; no se sabe cuánto.
- **El reloj fijo (30 de setiembre)** hace que «Vence el 20» salga en pasado para todos. En la app pasa cada mes después del 20, pero la intensidad (36 de 36) es del reloj.
- **Lo que no se probó:** bienvenida, 3 preguntas, recorrido, Armá tu plan, Progreso, Ajustes, Ya pagué, Me cayó plata extra, Cambiar mi pago, ¿Y si…?. Lo que más le costó a la tester real queda fuera.
- **Lo que sí es dato:** que los textos y números del prototipo son los de la app v7.50 (verificado contra la app con reloj fijo, `r2-verificacion.md`). Así que cuando 36 personas simuladas tropiezan con «Vence el 20», con «según el plan» o con los dos nombres del ahorro, el tropiezo es con texto que hoy está en la app.

---

## Recomendación (mía, aparte; decide Wilmer)

1. **No decidir A contra D con esto.** Confianza alta en que no hay que decidirlo con esto: 34 de 36 «por poco», 18 cambiaron de bando al arreglar el prototipo, y entre los perfiles de la beta queda 9–7.
2. **Antes de cualquier prueba con personas reales, arreglar en la app lo que falla igual en A y en D** (confianza alta en que son de la app; media en el orden): (a) «Vence el 20» con mes y, si ya pasó, decirlo; (b) un solo nombre para el ahorro y que la fila del mes no se lea como el total (por ejemplo «Apartás ₡60,000 al mes»; texto por aprobar); (c) «según el plan» con una línea que diga qué es (mínimos + lo de más) o que la fila «Tus deudas» abra el plan y no Hoy; (d) el aguinaldo del ejemplo «base» no igual al salario, y la tarjeta sin monto hasta que la persona lo ponga. Son hallazgos del spec, no de esta decisión.
3. **Si se construye algo ahora, que sea A con tres cambios de D** (confianza media): la lista empieza por «Te llega al mes»; una sola pantalla se llama «Tu mes» (el recibo de Hoy conserva «Te quedan ₡41,292»); y se quita la fila «Lo que te queda» con cuadrito o se vuelve texto plano. El ahorro se queda como tarjeta a la vista: es lo único donde D perdió de verdad (2 no lo encontraron, 12 lo adivinaron). Esto es el híbrido de la investigación, con la pantalla que las personas describieron.
4. **El nombre de la pestaña es la pregunta abierta** (confianza baja en cualquier respuesta): «Tu plata» no dice qué hay adentro para 13 de 36; «Tu mes» en la pestaña choca con «Hoy» y con la hoja del recibo. Es lo que vale la pena preguntar a las 5–8 personas reales, junto con T4 (¿cuánto llevás ahorrado?) y T7 (¿qué tocás mañana?). Las otras cinco tareas ya no discriminan.
5. **Lo que no puede salir de ninguna simulación:** si la gente abre el mes cada semana. Si Wilmer quiere decidir D algún día, el contador local en Ajustes (opción b de la investigación) sigue siendo la única medida; decide él.

---

## Cómo llegué aquí

- **Fuentes:** los 36 resultados estructurados que me pasó el orquestador (preferencia, fuerza, logros por tarea, toques, etiquetas, citas), los informes completos de T1 y T2 (los leí enteros), la estructura de los demás informes (solo para confirmar el orden A/D), `voces_datos.py` (ronda 1), `personas_r2.json`, `r2-reparacion.md`, `r2-verificacion.md`, la sección 1 de la síntesis del 30 y el veredicto de la investigación, y la nota de la sesión real. Para decir qué es «de la app» busqué cada texto en `app/index.html` sin la línea de `WEBP`: `focus_body`, `mn_o_fund`, `mn_o_fund_done`, `eb_fund`, `mn_o_debts_s`, `plan_budget`, `tab_savings` «Tu plata», `aguinaldo: 1450000` en el ejemplo base, y comprobé que «Tu mes» no existe en la app.
- **Qué pesé más:** el «por poco» (34 de 36) y la tabla de cambios de bando, por encima del 23–13. Y las tareas donde A y D se separan (T4, T7) por encima de las que fallan igual.
- **Supuse** que la última corrida de la ronda 1 (v2 para P1–P5) es la preferencia «de ronda 1» de esas cinco personas; en las dos corridas dijeron D, así que no cambia nada. Supuse que las citas del resultado estructurado son textuales de los informes: las de T1 y T2 las comprobé; las otras 34 no las releí una por una.
- **Dudas:** (1) Las etiquetas «cuadre» y «filasA» cambiaron de sentido entre rondas; lo anoté, pero la comparación por conteo es floja en esas dos. (2) No releí los 34 informes largos; si un informe matiza su propia preferencia más de lo que dice el resumen, no lo vi. (3) El efecto de los datos de ejemplo sobre «desconfianza» e «ingreso» no lo puedo separar del diseño.
- **Sesgos posibles:** la ronda 1 la hizo y sintetizó el mismo sistema que ahora revisa su propia reparación; hay incentivo a leer la ronda 2 como «ahora sí». Lo compensé diciendo que 18 cambios de bando desacreditan la medida, no la confirman. También pude inclinarme al «híbrido» porque es el veredicto previo; por eso separé lo que la ronda apoya, lo que contradice y lo que no toca.
- **Skills:** no cargué ninguno. Revisé la lista: `dataviz` no aplica (no hay gráfico, el entregable son dos archivos de texto); `docs` y `artifact-design` no aplican porque el orquestador pidió rutas fijas en el scratchpad, no una página ni un documento compartido.
