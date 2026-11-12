## 2. El choque: ¿la página aparte del presupuesto o anotar gastos en Tu plata?

**Lo que apunta a la página aparte (`app/presupuesto.html`, spec 6k: 6 grupos, pareja, quincenas, 6 meses):**
- **BETA-PRO, 12 oct** (`DECISIONES.md`, fila 48): «el pro y el presupuesto creo que es algo bueno de medir, quisiera aunque sea meter el presupuesto que quede listo para testers, ya el modo pro creo que puede pasar a flexibles, opiniones?». Ahí separa «el presupuesto» (lo quiere listo para testers) de «el modo pro» (que podía ir a flexibles). Después contestó «Entra», sin decir cuál de los dos.
- **14 oct, 6:02 p. m. CR** (`para-el-libro.md` de `claude/tablero`, cerca de la línea 299): «el pro incluye el presupuesto? es que si quiero que puedan verlo, o sea es algo que si me atrae para terminar de shippear el beta pero no sé si lo ponemos con agentes para que cada uno de ellos puedan dividirse la carga y así unir todo? eso podría ser la pomada canaria».
- **14 oct, 6:08 p. m.** Tablero recomendó (00:05Z) que el PRO entre «en fila y en una sola versión, con lo que la gente necesita ver (anotar un gasto y ver cuánto te queda), sobre el borrador `app/presupuesto.html` y su prueba de matemática». Wilmer: «ok sigamos entonces y veámos como nos da» (T058).
- **14 oct, 6:21 p. m.** (cerca de la línea 308): «si pero si quiero que intentemos lo del presupuesto en una fila como dijiste, o sea, que sea un intento siguiendo el diseño de cajitas». El «como dijiste» remite a la recomendación de las 6:08, que nombra `app/presupuesto.html`.
- Ese mismo día, la pregunta de pago 1 de la beta pasó a «¿Pagarías algo por el presupuesto? Sí / No / Depende de cuánto» (T060).
- De ahí sale la fila v7.70 del spec: «sobre el borrador `app/presupuesto.html` y su prueba… siguiendo el diseño de cajitas (maqueta Q)… PF1 a PF4 y la matemática del presupuesto (6k)».

**Lo que apunta a anotar gastos en Tu plata (la Q):**
- La recomendación que aceptó a las 6:08 dice qué tiene que ver la gente: «anotar un gasto y ver cuánto te queda». Lo comprobé en el código: `app/presupuesto.html` **no tiene cómo anotar un gasto**. Es un plan del mes (`calc`, `quincenas`, `months`). La recomendación misma junta las dos cosas: ahí nace el choque.
- Todas las decisiones con pantalla son sobre Tu plata: PF1 C (fila al final de Tu plata, 12 oct), PF2 (cómo llega un gasto), PF3 A, PF4 B, Q1–Q9 (13 y 14 oct). La P dice: «`app/presupuesto.html` no se usó».
- T060: Tablero leyó «el diseño de cajitas» como «el lenguaje de cajitas del rediseño y la maqueta Q».
- La v7.57 sacó `presupuesto.html` de `beta-prueba` (U1). Lo comprobé: no está en `origin/beta-prueba` y sí en `origin/proto/v761`.
- Las dos quincenas cuentan distinto. En la página aparte, cada ingreso entra entero en la quincena de su día, y el ahorro va según el día de pago. En la Q, la persona escribe lo que le llega del 1 al 15, y el ahorro va siempre en la segunda. Con las dos en la beta, la misma quincena tendría dos «Queda» (regla 10).

**Lo que no dice el libro:** P1 (12 oct) no elige entre las dos. Ahí Wilmer contestó con capturas de la P, y el libro anota: «Ni A tal cual ni B tal cual: rediseño (PF1–PF6)». La B de P1 era rehacer la P como la eligió en L32, no la página aparte.

**Qué hace falta:** que Wilmer diga qué quiso decir. Es la pregunta P1 de la sección 4. **No se resuelve sola con la regla de las 24 horas:** no es elegir una forma, es qué quiso decir él.

**Mi recomendación, débil:** A, anotar gastos en Tu plata (la Q).
- Es lo que eligió viendo pantallas, durante dos días.
- Es lo único de las dos cosas que hace lo que la recomendación aceptada dice que la gente tiene que ver.
- Deja un solo número para cada cosa.

**Lo que pesa contra A:**
- Sus palabras dicen «presupuesto» tres veces, y el 12 oct separó «el presupuesto» del «modo pro».
- La página aparte ya tiene la matemática probada (512 escenarios, 0 diferencias). Eso cabe mejor en una versión que una cuenta nueva.

Si elige A, la fila v7.70 del spec pasa a «sobre la maqueta Q y su prueba», sin «la matemática del presupuesto (6k)». La página aparte sigue fuera de la beta, como en la v7.57. Si elige B o C, las reglas R1–R17 de abajo no se usan tal cual: hay que escribir las de la página aparte en cajitas.

