# Tanda única · preguntas de App (v7.62)

Contestá con una letra por pregunta (N1: A o B, y así). Cada foto trae arriba, dibujada, la pregunta y la letra de la opción.
Las fotos de N1 y de N4 a N6 son de la app v7.62 (la de beta-prueba), a 320 × 568 (N1) o 390 × 844 (el resto), de día, con el reloj fijo en el 2 de octubre de 2026. Para mostrar la opción que no es la actual, se cambió solo la copia de prueba, nunca la app. Las de N2 y N3 son **maquetas, no son la app**: el PRO no existe en ella.
Las fotos están en `/mnt/project-files/app/tanda/fotos/`.
No comprobado en iPhone: todo se midió en Chromium con la letra Inter y con Liberation Sans (angosta), no con SF Pro.

---

## N1 · «sep.» o «sept.»

**Pregunta:** ¿Cómo se escribe el mes corto de setiembre en «Terminás» del paso 5 de «Armá tu plan»?

- **A.** «sep. 2027», como está hoy. Cero cambios.
- **B.** «sept. 2027», como dice tu nota («sept y septiembre»). Cambia una palabra del diccionario en español; el inglés («Sep») no cambia.

**Lo que medí a 320 px** (plan que termina en setiembre de 2027, caja «Terminás» de 135 px de ancho; la letra de 17 px; mismo resultado en 360 y 390):

| | Inter | Liberation Sans (angosta) |
|---|---|---|
| «sep. 2027» | 82,3 px de ancho, 1 renglón, 22,7 px de aire hasta el relleno de la caja | 76,6 px, 1 renglón, 28,4 px |
| «sept. 2027» | 88,5 px, 1 renglón, 16,5 px de aire hasta el relleno (31,5 px hasta el borde) | 82,2 px, 1 renglón, 22,8 px |

- Las dos caben sin partirse ni tocar el borde, sin scroll de lado y sin errores de consola.
- Medí también los 12 meses con «2027» (a 320, con Inter): «sept.» es el más ancho de todos (88,5 px; el que sigue es «may.», 86,6). Si «sept.» cabe, caben todos.
- Caso que pasó: **«sept.» cabe igual que «sep.»**.

**Recomendada: B.** Cabe con 16 px de aire en el peor caso, y es lo que dice tu nota.

**Fotos:** `/mnt/project-files/app/tanda/fotos/n1-A.png` · `/mnt/project-files/app/tanda/fotos/n1-B.png`
**Fuente:** `docs/HOMECOMING-v7-SPEC.md`, «Decidido el 15 oct», p24 (línea 1432). El mes corto sale de `monthShort`, que se usa una sola vez (paso 5).

---

## N2 · Las frases de la quincena con gastos anotados (PRO, R10b, ronda 6)

**Pregunta:** Cuando ya anotaste gastos en la quincena de hoy, ¿cuándo sale «Pasá {x} de la otra quincena.»?

- **A.** Hasta el 15, «Pasá…» se calcula con lo que de verdad queda en la primera quincena (q1') y la segunda del plan (q2), y sale solo si q1' alcanza. Desde el 16, con el plan. Nunca contradice la cajita de al lado.
- **B.** «Pasá…» siempre con el plan, aunque contradiga la cajita de al lado.

**La cuenta** (R10 y R10b):

- Llegan ₡1,000,000, ₡700,000 del 1 al 15: a1 = ₡700,000 y a2 = ₡300,000.
- Lo básico ₡400,000: e1 = e2 = ₡200,000. Ahorro ₡200,000, todo en la segunda. Sin deudas ni gastos del año.
- Sale: s1 = ₡200,000 y s2 = ₡200,000 + ₡200,000 = ₡400,000.
- El plan: q1 = ₡500,000, q2 = −₡100,000, y q1 + q2 = ₡400,000 = lo que te queda del mes.
- La frase del plan: q2 < 0 y q1 alcanza, así que sale «Pasá ₡100,000 de la otra quincena.».
- Hoy es 10 de octubre, así que h = 1 y la cajita de hoy es «Del 1 al 15». Gh = Qh + máx(0, Bh − e1) y q1' = q1 − Gh.

Hoy es 10 de octubre y anotaste ₡450,000 de Gustitos (el caso de la ronda 6):

- Gh = ₡450,000 + 0 = ₡450,000 y q1' = ₡500,000 − ₡450,000 = **₡50,000**.
- **A:** q1' (₡50,000) no alcanza para pasar ₡100,000, así que no sale ninguna frase.
- **B:** sale «Pasá ₡100,000 de la otra quincena.» con la cajita diciendo ₡50,000. Se contradicen.
- Con ₡520,000 de Gustitos: q1' = −₡20,000. Sale «Esta quincena no alcanza por ₡20,000.» en las dos opciones; con B, además, «Pasá ₡100,000…».
- Lo que A no arregla (lo dice el mismo R10b): desde el 16, «Pasá…» puede pedir plata que los gastos de la primera ya se comieron.

**Recomendada: A** (la de quien escribió las reglas). La frase nunca contradice la cajita que tiene al lado.

**Fotos (maqueta, no es la app):** `/mnt/project-files/app/tanda/fotos/n2-A.png` · `/mnt/project-files/app/tanda/fotos/n2-B.png`
**Fuente:** `docs/propuestas/2026-10-15-pro-reglas.md`, R10b, «Abierto para la tanda única, con foto (ronda 6)», «Pasá {x}…» y «Esta quincena no alcanza por…».

---

## N3 · Lo que deja de cuadrar (PRO, R10b)

**Pregunta:** La cajita de la quincena de hoy cuenta desde el 1 o desde el 16, y «Te queda hoy» cuenta desde el día de pago. Por eso las cajitas y «Te queda hoy» no siempre suman lo mismo. ¿Qué hacemos?

- **A.** Dejarlo así. Cada número responde lo suyo, y la hoja de la quincena dice desde cuándo cuenta (fila «Lo gastado» con «desde el 1» o «desde el 16»). Texto nuevo: `pf_q_since_1` y `pf_q_since_16`; en inglés, «since the 1st» y «since the 16th». No agrega cuentas.
- **B.** Lo básico contra lo acumulado del mes (la opción 2 de pro-reglas): en la segunda quincena, la parte de lo básico de Gh pasa a ser máx(0, lo básico del 1 a hoy − lo básico del mes). Es una cuenta más. Con B, las cajitas y «Te queda hoy» sí suman igual en el ejemplo de abajo.

La opción 3 (que «Por semana» también cuente por quincena) no entra en la beta: es la quincena con su propio día de pago, que quedó para después de la primera tanda. No lleva letra.

**Ejemplo 1** (foto A; día de pago 30, hoy 20 de octubre):

- Llegan ₡1,450,000 (₡700,000 del 1 al 15), lo básico es ₡800,000. free = ₡650,000, q1 = ₡300,000 y q2 = ₡350,000.
- Gastos: 2 oct Gustitos ₡20,000; 5 oct Comida ₡380,000; 17 oct Comida ₡60,000; 18 oct Gustitos ₡15,000.
- «Te queda hoy» (R7): G = ₡35,000, así que ₡615,000.
- La cajita de hoy (h = 2, desde el 16): Bh = ₡60,000 y Qh = ₡15,000, así que Gh = ₡15,000 y q2' = ₡335,000.
- Las cajitas suman ₡300,000 + ₡335,000 = ₡635,000. «Te queda hoy» dice ₡615,000. Diferencia ₡20,000: los Gustitos del 2 de octubre.
- Con B, este ejemplo da lo mismo (lo básico del mes, ₡440,000, no pasa de ₡800,000). B solo cambia cuando el mes se pasa de lo básico.

**Ejemplo donde B sí cambia** (foto B): los mismos datos, con una Comida de ₡450,000 el 3 oct y otra de ₡380,000 el 18 oct; hoy 20 oct.

- «Te queda hoy»: lo básico del mes es ₡830,000, ₡30,000 sobre los ₡800,000, así que G = ₡30,000 y queda ₡620,000.
- Con A: Bh = ₡380,000 < ₡400,000, Gh = 0, la cajita dice ₡350,000 y las dos suman ₡650,000 (₡30,000 más que «Te queda hoy»).
- Con B: Gh = ₡30,000, la cajita dice ₡320,000 y suman ₡620,000: calza.
- Con B, el rótulo de la fila «Lo gastado» no está definido; en la maqueta puse «lo básico, contado desde el 1» como ejemplo. Sería texto nuevo.

**Recomendada: A.** No agrega cuentas y el número que ves siempre responde una sola pregunta.

**Fotos (maqueta, no es la app):** `/mnt/project-files/app/tanda/fotos/n3-A.png` (ejemplo 1, con la fila «Lo gastado · desde el 16») · `/mnt/project-files/app/tanda/fotos/n3-B.png` (ejemplo donde B cambia; foto de más, para que veas B)
**Fuente:** `docs/propuestas/2026-10-15-pro-reglas.md`, R10b, «Lo que deja de cuadrar» (ejemplos 1 a 3 y opciones para la tanda única).

---

## N4 · «A cuál le toca primero» con lo de más en ₡0

**Pregunta:** Cuando el pago del mes es igual a los mínimos (lo de más en ₡0), ¿sale el paso 2 del recorrido de Deudas, «A cuál le toca primero»?

- **A.** No sale sin lo de más, como ya pasa con solo compras a cuotas. El recorrido de Deudas queda en un solo paso, «Tu plan».
- **B.** Dejarlo como está. Sale, pero ilumina solo la línea «Terminás todo en unos 36 meses.», que no habla de a cuál le toca primero.

**Lo que comprobé:** con dos deudas y ₡140,000 de pago (mínimos ₡45,000 + ₡95,000, lo de más ₡0), el recorrido sale en 2 pasos y el segundo ilumina «Terminás todo en unos 36 meses.». La foto A es la misma app con el paso 2 quitado de la copia de prueba (el recorrido queda «1 de 1»).

**Recomendada: A.** Un paso que se llama «A cuál le toca primero» y alumbra una frase que no dice eso confunde.

**Fotos:** `/mnt/project-files/app/tanda/fotos/n4-A.png` · `/mnt/project-files/app/tanda/fotos/n4-B.png`
**Fuente:** `docs/HOMECOMING-v7-SPEC.md`, punto 8c, primera viñeta (línea 1361).

---

## N5 · El aire del marco del recorrido

**Pregunta:** Los 20 px de aire debajo de «Tu plan» y del tarrito están siempre, no solo durante el recorrido. ¿Los quitamos cuando no hay recorrido?

- **A.** Quitar ese aire fuera del recorrido (queda solo mientras el marco está encendido).
- **B.** Dejarlo.

**Lo que se ve y lo que medí** (390 × 844, sin recorrido):

- Deudas: hoy hay 20 px entre «Pagás ₡160,000 al mes…» y «Lo de más va a Tarjeta BAC.». Sin el aire, esas dos partes quedan pegadas, como un solo bloque de texto.
- Progreso: entre el tarrito y «20 h» hay 20 px hoy y 6 px sin el aire. El número sube 14 px.
- Se nota: Deudas mueve 20 px todo lo que sigue, y Progreso mueve 14 px.
- Ninguna de las dos se ve mal en las fotos. Con A, en Deudas se pegan «Pagás…» y «Lo de más va a…» como un solo bloque. A además pide código para que el aire salga solo con el marco encendido, y el marco puede saltar al encenderse.

**Recomendada: B.** La pantalla de hoy se lee más suelta, y A agrega código y un riesgo para ganar 20 px.

**Fotos:** `/mnt/project-files/app/tanda/fotos/n5-A-deudas.png` · `/mnt/project-files/app/tanda/fotos/n5-A-progreso.png` · `/mnt/project-files/app/tanda/fotos/n5-B-deudas.png` · `/mnt/project-files/app/tanda/fotos/n5-B-progreso.png`
**Fuente:** `docs/HOMECOMING-v7-SPEC.md`, punto 8c, segunda viñeta (línea 1362), y punto 12 de «Decidido el 12 oct (noche)» (línea 1254). CSS: `#planHead{margin-bottom:20px}#jarHero .jar-r{margin-bottom:20px}`.

---

## N6 · «el mes en que terminás» en el recorrido

**Pregunta:** El paso 1 del recorrido de Deudas dice «Cuánto pagás al mes y el mes en que terminás, si seguís así.», pero la tarjeta de Tu plan ya no muestra el mes (solo «Terminás todo en unos N meses», y debajo de lo iluminado). ¿Cambiamos el texto?

- **A.** Quitar «y el mes en que terminás». Español: «Cuánto pagás al mes, si seguís así.» Inglés: «How much you pay each month, if you keep going.» Texto nuevo (`ct_debts1_b`, en las dos lenguas).
- **B.** Dejarlo.

**Lo que comprobé:** el texto de la tarjeta iluminada no trae ningún mes (leí su `innerText`: «TU PLAN … Terminás todo en unos 29 meses.»); la foto muestra que esa línea ni siquiera cae dentro del marco. La foto A es la copia de prueba con el texto cambiado.

**Recomendada: A.** El texto promete algo que la tarjeta no muestra.

**Fotos:** `/mnt/project-files/app/tanda/fotos/n6-A.png` · `/mnt/project-files/app/tanda/fotos/n6-B.png`
**Fuente:** `docs/HOMECOMING-v7-SPEC.md`, punto 8c, tercera viñeta (línea 1363); texto en `app/index.html` (`ct_debts1_b`).

---

## N7 · Deshacer sobre un monto en «0» se come un cero

**Pregunta:** Escribir «500», dejar el campo en «0» y tocar Deshacer deja «50» en vez de «500». ¿Lo arreglamos?

- **A.** Arreglarlo, sin cambio visible: la regla D3 de `amtEdit` (escribir delante del «0») no se aplica al deshacer ni al rehacer.
- **B.** Dejarlo.

**Lo que comprobé:** reproducido en la v7.62 con Chromium (campo «¿Cuánto debés?» de «Agregar una deuda»): escribir «500», seleccionar todo y escribir «0» deja «0»; Ctrl+Z deja «50». (Con Borrar hasta vaciar, el campo queda vacío y no se ve.) No comprobado en iPhone (agitar o deslizar con tres dedos).

**Recomendada: A.** Es un arreglo de código, sin texto nuevo ni cambio visible.

**Sin foto: no se ve.**
**Fuente:** `docs/HOMECOMING-v7-SPEC.md`, punto 8c, quinta viñeta (línea 1366).
