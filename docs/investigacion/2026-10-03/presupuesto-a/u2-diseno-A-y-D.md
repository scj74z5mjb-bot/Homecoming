# Presupuesto: el diseño A y el diseño D del prototipo de la ronda 2, y las tres cosas de D

Fecha: 2026-10-03. Para la decisión de 6l R: «A con tres cosas de D».

**Fuentes.** El prototipo reparado (`scratchpad/prueba/app2.js`, `build2.py`, `prueba2.html`, r2d). Lo abrí con Playwright a 390 px y 130 % de zoom, igual que en la prueba, y saqué capturas de A y de D. También abrí la app actual (`proto/l-cambiar` @ 241cbc7) con el ejemplo «base» y el reloj en el 30 de septiembre de 2026. Leí `SINTESIS-R2.md` (a, b, d, e y la recomendación), `r2-reparacion.md`, los informes T1, T2, P9, P11, P18, P20, P24, P27 y P29, y conté etiquetas en `voces_r2_datos.py`. Las citas extra (P2, P3, P5, P12, P14, P21, P22, P23, P30, P33) salen de buscar en los informes y leer la línea completa.

**Capturas** (en `presupuesto-a/u2/`). Las del prototipo, a 390×844 y largas a 390×3400: `A-plata`, `A-hoy`, `A-hoja-mes`, `A-hoja-basico`, `A-hoja-fondo`, `A-hoja-anual`, `D-plata`, `D-hoja-agui`, `D-hoja-basico`, `D-hoja-fondo`, `D-hoja-mes-desde-hoy`. Las de la app actual: `app-plata-largo`, `app-recibo`, `app-lo-basico`, `app-tus-deudas`, `app-apartá`, `app-gastos-del-año` y `app-hoy-largo`. El texto y los destinos de cada toque están volcados en `trabajo-u2/proto-volcado.json` y `trabajo-u2/app-volcado.json`.

---

## En corto

- **A** es la app con otra piel. Junta en una tarjeta «Tu mes» lo que te queda, una barra de colores y la lista «Cuando te pagan». Además tiene una hoja «Tu mes» y, debajo, el ahorro, los gastos del año y el aguinaldo a la vista.
- **D** cambia el nombre de la pestaña a «Tu mes». La lista empieza con «Te llega al mes». El ahorro, los gastos del año y el aguinaldo quedan detrás de filas.
- **Las tres cosas de D (6l R):**
  1. «Te llega al mes» va como primera fila de la lista.
  2. Un solo «Tu mes».
  3. La fila «Lo que te queda» queda sin cuadrito.

  Dos de las tres usan claves que ya existen. La segunda pide un texto nuevo («Tu mes») y deja una duda: dónde va.
- **Mucho de A no existe en la app:** la barra, los puntos de color, la tarjeta única, la hoja «Tu mes», las cuatro partes de «Lo básico», las hojas que abren las filas y la fila con cuadrito. Nada de eso entra sin decisión.
- **La app ya cambió textos que la prueba criticó** («según el plan», «imprevistos», «Vence»), pero nadie probó los textos nuevos. «Vence el 20» sigue sin mes, ahora como «Toca pagar el 20.». El aguinaldo del ejemplo sigue igual al salario.

---

## 1. A, de arriba a abajo

### Hoy (igual en A y en D)

Es la Hoy de v7.50, no la Hoy A que tiene hoy la app (6l F4). Los botones de acción solo dan el aviso «Eso no está en esta prueba.».

| # | Elemento | Texto exacto | Qué abre |
|---|---|---|---|
| 1 | Título y bajada | «Hola» · «Hoy es miércoles 30 de septiembre.» | — |
| 2 | Tarjeta azul | «LO QUE SIGUE» · «Carro · ₡215,000» · «Vence el 20. Este mes ya pagaste ₡305,000 de ₡520,000.» · botones «Ya pagué» y «Me cayó plata extra» | Los botones: «Eso no está en esta prueba.» |
| 3 | Tarjeta | «TU DEUDA EN HORAS DE TU VIDA» · «1,935 h» · «₡16,220,000 · a ₡8,382 la hora» | No se toca |
| 4 | Tarjeta tocable | «HASTA QUE TE PAGUEN» · «₡41,292» · «Libres después de lo básico, deudas, ahorro y gastos del año, hasta el 24.» · «Ver de dónde sale ›» | **La hoja «Tu mes»** (H1) |
| 5 | Tarjeta | «PAGOS DE ESTE MES» · «Tarjeta BAC · pagado el 5 · ₡140,000 ✓ ›» · «Préstamo Popular · pagado el 15 · ₡165,000 ✓ ›» · «Carro · vence el 20 · ₡215,000 ›» | Cada fila abre la hoja de esa deuda (sus datos y su historial) |

En la app actual, Hoy es otra pantalla. Dice «TU PRÓXIMO PAGO · ₡215,000 · Carro · Toca pagar el 20.» y tiene los botones «Ya pagué», «Ver los 3 pagos del mes › 2 ya pagados» y «¿Te cayó plata extra? ›». Siguen las horas, «Horas a casa 58 h», «Ver deuda por deuda ›» y «HASTA QUE TE PAGUEN · Te quedan ₡41,292 hasta el 24 · Ver de dónde sale ›».

### Pestaña «Tu plata» (A)

La columna «App hoy» compara con `proto/l-cambiar` @ 241cbc7.

| # | Elemento | Texto exacto (comida = 250,000) | Qué abre | App hoy |
|---|---|---|---|---|
| 1 | Título | «Tu plata» | — | Igual |
| 2 | Bajada | «Lo que te queda, qué hacer cuando te pagan, y tus ahorros.» | — | «…y tu ahorro de emergencia.» |
| — | (no está) | — | — | La app tiene además la puerta «¿Cómo funciona esta pantalla? ›» |
| 3 | Tarjeta: rótulo | «TU MES» (escrito en el código, sin clave del diccionario) | La tarjeta no se toca | «LO QUE TE QUEDA». **«Tu mes» no existe en la app.** |
| 4 | Número grande | «₡41,292» (dibujo: billetera) | — | Igual |
| 5 | Línea | «Por semana: unos **₡9,000**, para lo que no está en lo básico.» | — | Igual |
| 6 | Barra de colores | 5 tramos: naranja (lo básico), azul (deudas), verde (ahorro), morado (gastos del año) y uno blanco con borde (lo que queda). El blanco se ve como una «D» suelta (P16: «¿Qué es eso?») | No se toca | **No existe** |
| 7 | Rótulo | «CUANDO TE PAGAN, EN ESTE ORDEN» | — | Igual, pero en una **tarjeta aparte** |
| 8 | Bajada | «Un orden sencillo para que la plata alcance.» | — | Igual |
| 9 | Fila (punto naranja) | «Lo básico» · «Casa, comida, pasajes, recibos» · «₡800,000 ›» | La hoja «Lo básico» con 4 partes (H2) | Sin punto; dice «Casa, comida, pasajes y recibos»; abre la hoja de **un solo campo** |
| 10 | Fila (punto azul) | «Tus deudas» · «Tu pago del mes, según el plan» · «₡520,000 ›» | Cierra todo, **salta a Hoy** y baja a «Pagos de este mes» | Dice «Tus pagos de este mes»; salta a Hoy y **abre la hoja «Pagos de este mes»** |
| 11 | Fila (punto verde) | «Apartá para imprevistos» · «Apartado ✓» (verde) · «₡60,000 ›» | La hoja del ahorro (H4) | Dice «Apartá tu ahorro de emergencia»; **abre el formulario «Agregué a mi ahorro»** (Monto, Guardar) |
| 12 | Fila (punto morado) | «Gastos del año» · «Una parte cada mes» · «₡28,708 ›» | La hoja de gastos del año (H5) | **Baja a la tarjeta** de gastos del año, sin abrir hoja |
| 13 | Fila con **cuadrito vacío** | «**Lo que te queda**» (negrita) · «₡41,292»; la flecha está escondida | **Nada** (el registro dice «toque sin nada») | **No existe** |
| 14 | Línea | «Lo que te queda: unos **₡9,000** por semana.» | — | Igual |
| 15 | Ayuda gris | «El ✓ aparece solo cuando anotás el pago o lo que apartaste.» | — | Igual |
| 16 | Enlace azul | «Ver tu mes ›» (escrito en el código) | **La hoja «Tu mes»** (H1) | Puerta «Ver de dónde sale ›», que abre el recibo |
| 17 | Tarjeta | «¿SABÍAS QUE…?» · «Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo.» (la frase del 30 de septiembre) | — | Igual |
| 18 | Tarjeta del ahorro | «AHORRO DE EMERGENCIA» · «₡1,800,000» · «**2.2 meses** de gastos básicos» · barra con «1 mes · 2 meses · 3 meses» · «Siguiente paso: tres meses ₡2,400,000» · «Te faltan **₡600,000** para el siguiente paso. Guardando **₡60,000** al mes, llegás en julio 2027.» · botones «Agregué» y «Usé» | Los botones: «Eso no está en esta prueba.» | Dice «2.2 meses de lo básico»; los botones abren formularios; tiene además «Entradas y salidas» |
| 19 | Tarjeta de gastos del año | «UNA VEZ AL AÑO» · «Gastos que vienen una vez al año» · «Apartá **₡28,708** al mes y ninguno te agarra desprevenido.» · filas «Riteve · marzo · ₡14,500 ₡1,208 al mes ›», «Marchamo · diciembre · ₡210,000 ₡17,500 al mes ›», «Regalos de diciembre · diciembre · ₡120,000 ₡10,000 al mes ›» | Cada fila abre la hoja de ese gasto: «GASTO DEL AÑO», el nombre, «SUS DATOS» (Monto, Mes, Apartá al mes) y «Cerrar» | Dice «GASTOS DEL AÑO · Los que llegan una vez al año»; tiene además «+ Agregar un gasto del año» |
| 20 | Tarjeta del aguinaldo | «TU AGUINALDO» · «Tu aguinaldo» · «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» · campo «Monto del aguinaldo» = 1,450,000 · «Con **₡1,450,000**, te sugiero: **₡600,000** a tu ahorro, **₡595,000** a Tarjeta BAC, y **₡255,000** para vos. Diciembre también es para vivir.» | El campo se cambia y el reparto se recalcula al salir | Igual |

En la barra de abajo están «Hoy · Deudas · Tu plata · Progreso». En la app, el ícono de Tu plata es la bolsa con «¢» (6l F6).

Cuando no alcanza: el rótulo sigue siendo «TU MES»; el número va con «Es lo que falta este mes para cubrir todo. Tocá para ver de dónde sale.» y la fila 13 dice «No alcanza por ₡X».

### Las hojas de A

**H1, hoja «Tu mes».** Se abre desde «Ver tu mes ›» en Tu plata y desde «Ver de dónde sale ›» en Hoy. Es la misma hoja.

| Elemento | Texto exacto | Qué abre |
|---|---|---|
| Rótulo | «TU MES» (escrito en el código) | — |
| Título | «Te quedan ₡41,292» | — |
| Ayuda | «Así sale, con lo que anotaste. Es para todo el mes: del 24 de septiembre al 24 de octubre.» | — |
| Bloque 1 | «Te llega al mes · ₡1,450,000» | Nada (P18 y P29 la tocaron para cambiar el salario) |
| Bloque 2, encabezado | punto naranja · «**Lo básico** · ₡800,000» | No se toca |
| Bloque 2, las 4 partes | «Casa · Alquiler o cuota, luz, agua, internet · ₡350,000 ›» · «Comida · Súper, feria, lo de cada día · ₡250,000 ›» · «Transporte · Pasajes o gasolina · ₡120,000 ›» · «Familia y salud · Medicinas, estudio, ayudas · ₡80,000 ›» | Cada una abre H3 |
| Bloque 2 | punto azul · «**Tus deudas** · Tu pago del mes, según el plan · ₡520,000 ›» | Cierra la hoja y salta a Hoy, a «Pagos de este mes» |
| Bloque 2 | punto verde · «**Apartá para imprevistos** · Apartado ✓ · ₡60,000 ›» | H4, encima |
| Bloque 2 | punto morado · «**Gastos del año** · Una parte cada mes · ₡28,708 ›» | H5, encima |
| Total (bloque verde) | «Te quedan hasta el 24 · **₡41,292**» | — |
| Líneas | «Si lo repartís parejo, son unos ₡1,376 por día.» · «Tus deudas se llevan 62 de tus 173 horas de trabajo del mes.» | — |
| Ayuda | «Este número sale de lo que anotaste, no de tu banco. Si lo básico te sale más caro, te va a quedar menos de ₡41,292. Tocá «Cambiar» en «Lo básico» para corregirlo.» (la hoja no tiene ningún «Cambiar») | — |
| Botón | «Cerrar» | — |

**H2, «Lo básico».** Rótulo «LO BÁSICO» y título «Tus gastos básicos». Debajo: «Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda.» y la ayuda «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido. Si la casa o algún préstamo ya están en Deudas, no los sumés aquí.». Siguen las mismas 4 partes de H1, cada una abre H3, y el total «Gastos básicos al mes · ₡800,000». Termina con «Cerrar».

**H3, cambiar una parte.** Rótulo «CAMBIAR» y título con el nombre de la parte (por ejemplo «Comida»). Tiene la etiqueta «Al mes», un campo con el monto ya marcado (250,000) y los botones «Cancelar» y «Listo». Intro equivale a «Listo». Al guardar sale el aviso «Listo. Lo cambiamos.» y todo se recalcula: lo básico, lo que te queda, por semana, la meta y el aguinaldo. Todo esto está escrito en el código del prototipo, no en el diccionario.

**H4, el ahorro.** Es la tarjeta 18 dentro de una hoja: «AHORRO DE EMERGENCIA · ₡1,800,000 · 2.2 meses de gastos básicos · barra · Siguiente paso: tres meses ₡2,400,000 · Te faltan…». «Agregué» y «Usé» no hacen nada. Termina con «Cerrar».

**H5, gastos del año.** Es la tarjeta 19 dentro de una hoja. Sus filas abren la hoja de cada gasto. Termina con «Cerrar».

---

## 2. D, de arriba a abajo

Hoy es igual a la de A, letra por letra. La pestaña y su botón en la barra de abajo se llaman «Tu mes», con el mismo ícono.

| # | Elemento | Texto exacto | Qué abre | ¿Está en la app? |
|---|---|---|---|---|
| 1 | Título | «Tu mes» | — | No |
| 2 | Bajada | «Lo que entra, adónde va y lo que te queda.» | — | No (inventada) |
| 3 | Tarjeta | «LO QUE TE QUEDA» · «₡41,292» · «Por semana: unos ₡9,000, para lo que no está en lo básico.» · billetera · la misma barra de colores de A | No se toca | Sí, sin la barra |
| 4 | Tarjeta, rótulo | «ADÓNDE VA, EN ESTE ORDEN» | — | No (inventado; la app dice «Cuando te pagan, en este orden») |
| 5 | **Primera fila** | «**Te llega al mes** · ₡1,450,000». Sin punto (queda el hueco), sin subtítulo, sin flecha | **Nada** | Solo en el recibo, con «Cambiar» |
| 6 | Filas | Lo básico, Tus deudas, Apartá para imprevistos y Gastos del año: los mismos textos, montos y destinos que A (filas 9–12) | Las mismas hojas de A; «Tus deudas» salta a Hoy | Ver la tabla de A |
| 7 | Líneas | «Lo que te queda: unos **₡9,000** por semana.» · «El ✓ aparece solo cuando anotás el pago o lo que apartaste.» | — | Sí |
| — | (no está) | No hay fila «Lo que te queda» ni enlace «Ver tu mes ›» | — | — |
| 8 | Tarjeta | «TAMBIÉN» · fila «**Tu aguinaldo** · Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés. · ₡1,450,000 ›» | La hoja del aguinaldo: es la tarjeta 20 de A, con su campo y «Cerrar» | No (en la app el aguinaldo es una tarjeta a la vista) |
| 9 | Tarjeta | «¿SABÍAS QUE…?» · la misma frase de A | — | Sí |

En la pestaña de D **no hay tarjeta del ahorro ni de gastos del año**. Solo se llega tocando las filas «Apartá para imprevistos» (abre H4) y «Gastos del año» (abre H5). La hoja «Tu mes» (H1) sigue existiendo en D: se abre desde Hoy, «Ver de dónde sale ›». Por eso D también tiene dos «Tu mes»: la pestaña y la hoja.

---

## 3. Las tres cosas de D que pasan a A

Lo de 6l R: «la lista empieza con «Te llega al mes»; una sola pantalla se llama «Tu mes» (el recibo de Hoy conserva «Te quedan…»); la fila «Lo que te queda» deja de tener cuadrito (texto plano). El ahorro se queda a la vista, como tarjeta.» El ahorro a la vista es de A y la app ya lo tiene.

### Cosa 1. La lista empieza con «Te llega al mes»

- **Qué y dónde.** Una fila nueva, la primera dentro de la tarjeta «Cuando te pagan, en este orden». Va debajo de «Un orden sencillo para que la plata alcance.» y antes de «Lo básico».
- **Texto.** La clave `brk_income` ya existe: «Te llega al mes» / «Take-home pay». El monto es el ingreso (`S.salary`), sin signo. **No hay texto nuevo.**
- **Cómo era en D.** No se tocaba. No llevaba punto, subtítulo ni flecha.
- **A favor.** 10 personas lo nombraron:
  - P3: «Al menos sé de dónde empieza la cuenta.»
  - P5: «en la D la lista de Tu mes empieza con "Te llega al mes" y ahí uno entiende mejor de dónde sale todo.»
  - P9: «eso me gusta, aunque no sea mi plata.»
  - P11: «Así se entiende: entra esto, sale esto.»
  - P18: «Esto sí me gusta, entra, sale, queda.»
  - P20 (eligió A, clara): «Lo único que me gustó de D fue ver "Te llega al mes" arriba. Pónganlo en A y listo.»
  - P23: en A falta, y hay que abrir la hoja para ver la resta completa.
  - P27: «Me gusta ver la cuenta completa.»
  - P29: «Eso es más honesto: entra tanto, va a tanto.»
  - P33: «Esto se lee como una cuenta.»
- **En contra.**
  - 32 de 36 marcaron **ingreso**: «₡1,450,000 el 24» no es de nadie. T1: «otra vez ese millón que no es mío». Poner el ingreso arriba lo deja más a la vista.
  - P18 y P29 tocaron la fila para corregir el salario y no pasó nada. P29: «Si me enseñás el ingreso en la lista, dejame cambiarlo ahí.»
- **Decide Wilmer.**
  - (a) Una fila que no se toca, como en D. Es lo que se probó.
  - (b) Que abra el cambio del ingreso, como ya hace el «Cambiar» del recibo, que lleva a Ajustes, fila «Lo que te llega al mes» (6l Q). Evita el toque perdido, pero no se probó.
  - Además: con una fila que no es un paso, «Cuando te pagan, en este orden» se lee raro. D usaba «Adónde va, en este orden», que no existe en la app. Recomiendo dejar el rótulo de la app y no sumar texto.

### Cosa 2. Una sola cosa se llama «Tu mes»

- **Hoy en A hay dos:** el rótulo de la tarjeta («TU MES») y el rótulo de la hoja («TU MES»), y además el enlace «Ver tu mes ›». En D también hay dos: la pestaña y la hoja. **En la app no hay ninguno.**
- **Lectura literal de 6l R.**
  - El recibo pierde «Tu mes» y queda como en la app: rótulo «HASTA QUE TE PAGUEN» y título «Te quedan ₡41,292».
  - «Tu mes» queda en un solo lugar de Tu plata: el rótulo de la tarjeta de arriba, en lugar de «LO QUE TE QUEDA».
  - El enlace dice lo que ya dice la app, «Ver de dónde sale ›», y no «Ver tu mes ›». Si no, vuelven a ser dos.
- **Texto.** «Tu mes» **no existe en la app**. Es un texto nuevo en ES y EN (propuesta EN: «Your month», por aprobar). Es el único texto nuevo de las tres cosas.
- **Lo que no está claro.** 6l R dice «pantalla», pero la pestaña sigue siendo «Tu plata». La única pantalla que se podría llamar «Tu mes» sería la hoja, y el mismo 6l R dice que la hoja conserva «Te quedan…». Lo que queda es la tarjeta. Además, la evidencia a favor del nombre «Tu mes» era sobre **la pestaña**. Que funcione como rótulo de una tarjeta, debajo de una pestaña «Tu plata», **no se probó**.
- **A favor.**
  - Casi todos marcaron **dostumes**: 35 de 36 (todos menos P14).
  - T1: «¿Cuál es el Tu mes de verdad?».
  - T2, en A, sobre «Ver tu mes ›»: «¿Para qué, si es lo mismo?» (toque perdido).
  - P21: «Pestaña «Tu plata» + tarjeta «Tu mes» + hoja «Tu mes»: tres nombres.»
  - P18: «Hasta que te paguen» es «un tercer nombre para el mismo número».
  - A favor del nombre: P24, «"Tu mes" me dice más que "Tu plata". Si a A le ponen el nombre de D, listo.». Entre los que eligieron A, dicen lo mismo P13, P14, P15, P16, P17, P22 y P31. Entre los que eligieron D, T1, T2, P27 y P29.
- **En contra.** P11, en D: «la pestaña se llama "Tu mes" como la hoja, no me enreda».
- **Decide Wilmer.**
  - (a) «Tu mes» como rótulo de la tarjeta: un texto nuevo.
  - (b) Ningún «Tu mes», y la tarjeta sigue con «Lo que te queda» como en la app: cero textos nuevos, pero no cumple 6l R al pie de la letra.

### Cosa 3. La fila «Lo que te queda» sin cuadrito

- **Cómo es en A.** Es la última fila de la lista. Lleva un cuadrito vacío con borde, el texto «Lo que te queda» en negrita y «₡41,292». La flecha está escondida, pero la fila va en la misma lista que las filas con flecha. Tocarla no hace nada.
- **En D y en la app.** Esa fila **no existe**. Hacerla en la app es agregar una fila que hoy no está. Viene del diseño de A, sin el cuadrito.
- **Texto plano, con precisión.**
  - Sin cuadrito, sin punto y sin flecha.
  - Sin aspecto de botón: no se toca, no tiene `role="button"` y no cambia al pasar el dedo.
  - Se ve como un renglón de total; por ejemplo, con una raya arriba, como «Te quedan hasta el 24» en el recibo.
- **Texto.** La clave `mn_left_eb` ya existe: «Lo que te queda» / «What you have left». Cuando no alcanza, `mn_short`: «No alcanza por» / «Short by». **No hay texto nuevo.**
- **A favor.** 10 personas marcaron **filasA**, y casi todos los toques perdidos de A fueron en esta fila:
  - P2: «¿Y ese cuadrito qué es? ¿Lo marco yo?» y «quítenlo o que sirva».
  - P4 y P10: «parece tocable y no hace nada».
  - P12: «¿No hace nada? ¿O lo toqué mal?» Para ella es «dañé algo».
  - P14: «¿Y esto? No hace nada.»
  - P18: «parece casilla».
  - P21: «¿Ese cuadrito es para marcar algo?»
  - P29: toque perdido.
  - P30: «Lo toqué pensando que se marcaba o abría algo.»
  - T1: «¿Y esto para qué tiene cuadrito?»
- **Ojo.** Con la fila, la misma tarjeta diría «lo que te queda» tres veces: el número grande de arriba, la fila y la línea «Lo que te queda: unos ₡9,000 por semana.». La regla de Wilmer es la menor cantidad de palabras. **Pregunta:** ¿fila plana y línea de la semana, o solo una de las dos?
- **Inferencia mía, sin probar.** El cuadrito vacío está justo encima de «El ✓ aparece solo cuando anotás…». Por eso se lee como una casilla para marcar.

### Las siete personas del «tercer diseño» no piden lo mismo

La síntesis dice que P9, P11, P18, P20, P24, P27 y P29 piden «la lista de D con el ahorro a la vista». Al leerlos:

| Persona | Qué pide |
|---|---|
| P9 | «Si en D el ahorro se viera como en A, D fácil.» (ahorro a la vista) |
| P11 | Ahorro a la vista: «Si me arreglan eso en D, D clarito.» |
| P18 | «Si D me pusiera el ahorro y los gastos del año abajo, como A, me quedaría con D.» (ahorro a la vista) |
| P29 | Ahorro a la vista: «el ahorro acumulado no se ve si no tocás». |
| P20 | **«Te llega al mes» en A**, no el ahorro |
| P24 | **El nombre «Tu mes» en A**, no el ahorro |
| P27 | **Que la fila se llame «Ahorro de emergencia» en vez de «imprevistos»**: «D gana claro.» |

El diseño que describen existe, pero lo arma la síntesis juntando pedidos distintos.

---

## 4. Lo que A tiene y la app no (no entra sin decisión)

**Diseño del prototipo A:**

1. **Una sola tarjeta** que junta lo que te queda y la lista «Cuando te pagan». En la app son dos tarjetas: `#moneyCard` y `#payOrder`.
2. **La barra de colores** de 5 tramos. El tramo blanco se ve como una «D» suelta (P16).
3. **Los puntos de color** en cada fila (naranja, azul, verde y morado), que hacen juego con la barra.
4. **«Tu mes»** como rótulo de la tarjeta y de la hoja, y **el enlace «Ver tu mes ›»** (ver cosa 2).
5. **La fila «☐ Lo que te queda»** (ver cosa 3).
6. **La hoja «Tu mes» del prototipo**, que no es el recibo de la app:

   | Hoja «Tu mes» del prototipo | Recibo de la app hoy |
   |---|---|
   | Va en bloques | Una lista de filas |
   | «Lo básico» partido en 4 | «Lo básico (tu cálculo) −₡800,000» |
   | Las filas abren otras hojas | Cada fila tiene un botón **«Cambiar»** |
   | El total va en un bloque verde | — |
   | Línea de horas: «Tus deudas se llevan 62 de tus 173 horas…» | Sin esa línea: la app la quitó en v7.52 (6l A, D2: horas solo en Hoy y Progreso) |
   | Ningún «Cambiar» | Filas: «Te llega al mes · Cambiar · ₡1,450,000», «Lo básico (tu cálculo) · Cambiar · −₡800,000», «Pago a deudas · Cambiar · −₡520,000», «Ahorro · Cambiar · −₡60,000», «Gastos del año (una parte cada mes) · Cambiar · −₡28,708» y el total «Te quedan hasta el 24 · ₡41,292» |

7. **Las cuatro partes de «Lo básico»**, con nombres, subtítulos y montos inventados (Casa 350,000; Comida 250,000; Transporte 120,000; Familia y salud 80,000), y la hoja para cambiar una parte («CAMBIAR», «Al mes», «Cancelar», «Listo», «Listo. Lo cambiamos.»).
   - La app tiene **un solo número**: «Lo básico al mes» con «Guardar».
   - El spec 6e9 B lo deja para Wilmer («Decide Wilmer si además se ofrecen las partes una por una»).
   - **La tarea T2, que nadie falló, se midió con estas partes.** No dice nada de cómo funciona el campo único de la app. Aun con las partes, 16 personas marcaron «sumar a mano», sobre todo 250 + 20.
   - Además, «Casa: Alquiler o cuota» choca con la ayuda «Si la casa… ya está en Deudas, no los sumés aquí».
8. **La fila del ahorro abre la hoja del ahorro.** En la app abre el formulario «Agregué a mi ahorro». Esto importa para T4: en A, varios encontraron los ₡1,800,000 tocando esa fila (T1 entre ellos). En la app, el mismo toque cae en un campo «Monto».
9. **La fila «Gastos del año» abre una hoja.** En la app baja a la tarjeta.
10. **«Cerrar» en cada hoja.** En la app las hojas se cierran deslizando o tocando afuera.
11. **Andamio de la prueba:** botones muertos («Eso no está en esta prueba.»), el zoom 130 % con «−» y «+», y el reloj fijo.

**Diseño inventado de D** (por si alguien lo propone): el título «Tu mes», la bajada «Lo que entra, adónde va y lo que te queda.», el rótulo «Adónde va, en este orden», la tarjeta «También», la fila «Tu aguinaldo» (con las dos frases como subtítulo y el monto) y la hoja del aguinaldo. Ninguno existe en la app.

**Lo que la app tiene y el prototipo no:** «¿Cómo funciona esta pantalla? ›», «Entradas y salidas», «+ Agregar un gasto del año», la Hoy A nueva, la letra B (6l F1) y el ícono de bolsa.

**Textos del prototipo (v7.50) que la app ya cambió** (6l F3, G0). Se construye con los de la app, no con los del prototipo.

| Clave | Prototipo (lo que vieron las personas) | App hoy (241cbc7) |
|---|---|---|
| `mn_o_fund` | «Apartá para imprevistos» | «Apartá tu ahorro de emergencia» |
| `mn_o_debts_s` | «Tu pago del mes, según el plan» | «Tus pagos de este mes» |
| `mn_o_ess_s` | «Casa, comida, pasajes, recibos» | «Casa, comida, pasajes y recibos» |
| `sav_lead` | «…y tus ahorros.» | «…y tu ahorro de emergencia.» |
| `sav_months` | «{months} de gastos básicos» | «{months} de lo básico» |
| `eb_yearly` / `yearly_h` | «Una vez al año» / «Gastos que vienen una vez al año» | «Gastos del año» / «Los que llegan una vez al año» |
| `st_ess_t` / `st_ess_b` / `f_ess` | «Tus gastos básicos» / «Alquiler, comida, recibos y transporte…» / «Gastos básicos al mes» | «Lo básico» / «Casa, comida, pasajes y recibos…» / «Lo básico al mes» |
| `focus_body` / `due_on` | «Vence el {day}. Este mes ya pagaste…» / «vence el {day}» | «Toca pagar el {day}.» / «toca pagar el {day}» |
| `eb_next` | «Lo que sigue» | «Tu próximo pago» |

---

## 5. Quejas que se repitieron en A y en D

Los números son de 36 personas, contados en `voces_r2_datos.py` y en la síntesis. La última columna dice qué tiene hoy la app (241cbc7) y si «A con tres cosas de D» lo toca.

| Queja | Cuántas | Dónde pega más | Una cita | App hoy · ¿la toca A+3D? |
|---|---|---|---|---|
| **Dos «Tu mes»** | **35** (todos menos P14) | Igual. A: tarjeta y hoja; D: pestaña y hoja | T1: «¿Cuál es el Tu mes de verdad?» | La app no tiene ninguno. **Aparece si se construye la cosa 2**: tiene que quedar en un solo lugar |
| **El ahorro con dos nombres** | **30** | Igual | P12: «arriba dice imprevistos y aquí emergencia. Son dos nombres para lo mismo.» | Cambió (G0): lista «Apartá tu ahorro de emergencia», tarjeta «Ahorro de emergencia». Pero el recibo dice «Ahorro» y el formulario «Agregué a mi ahorro». **Sin probar.** A+3D no lo toca |
| **La fila de ₡60,000 leída como lo ahorrado** | **19**. T4 falla en 9 con A y en 14 con D; P13 y P25 se quedaron con ₡60,000 en D | Más en D | T1: «₡60,000. Ahí dice apartado, con chulito.» | La fila dice «Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000». **Hipótesis mía:** con el nombre del ahorro pegado a los ₡60,000, puede leerse peor. Sin probar. A+3D no lo toca (la síntesis propone «Apartás ₡60,000 al mes», texto por aprobar) |
| **«Según el plan» / «mínimos»** | **15**. T3 queda a medias en 11 con A y en 11 con D | Igual | T2: «Según el plan… ¿cuál plan? Yo no armé ninguno.» | Cambió (G0): «Tus pagos de este mes»; «plan» solo cuando existe. Sin probar. A+3D no lo toca |
| **El aguinaldo del ejemplo** (igual al salario y ya puesto) | Desconfianza en **32**, que incluye los datos ajenos. El monto puesto lo nombran **23 informes**. La frase del día sobre el aguinaldo molestó a 6 (P6, P8, P10, P11, P34, T2) | Más en D: la fila «Tu aguinaldo» está donde buscaban el ahorro | P22: «Es una adivinanza. Si adivinan eso, ¿qué más adivinan?» | **Igual**: `sample()` sigue con aguinaldo 1,450,000 = salario, y la tarjeta muestra monto y reparto. A+3D no lo toca |
| **«Vence el 20» sin mes** | **36 de 36** | Igual | P30: «Como auditor, eso es una alerta roja sin bandera.» | Cambió el verbo, no el problema: «Toca pagar el 20.» sigue sin mes y sin decir si ya pasó. El reloj fijo del 30 lo agrava, pero pasa cada mes después del día 20. A+3D no lo toca |
| **«Tu plata» no dice qué hay, o suena a banco** | **13** según la síntesis. Verifiqué 10 en el texto: P5 («suena a la que tengo en el banco»), P12 («Eso suena a banco»), P10 (le «sonó a plata guardada»), P2, P14, P23 y P24 (no dice que ahí están los gastos del mes), P34, T1 («plata es todo, no sé qué hay ahí») y T2 («¿Eso es gastos o ahorros?») | Solo A | T1: «‹Tu plata› suena a todo y a nada.» | La pestaña sigue «Tu plata», con la bolsa «¢». 6l R la deja así. El nombre es la pregunta abierta (recomendación 4 de la síntesis) |

**Otras que se repiten y A+3D tampoco toca:**
- «Tus deudas» te saca a Hoy: 29 informes. En la app sigue cambiando de pestaña, aunque ahora abre la hoja «Pagos de este mes».
- El ingreso «el 24 / al mes»: 32.
- Gasto real contra lo planeado: 26.
- «2.1 meses» cuando da 2.19, y «₡4,000 por semana»: 23.
- Sumar a mano: 16.
- Que la app diga qué hacer: 15.
- Letra gris junto a los números: 11.

---

## 6. Lo que Wilmer tiene que decidir antes de las maquetas

1. **«Te llega al mes»:** ¿una fila que no se toca, o que abra el cambio del ingreso? ¿El rótulo de la lista se queda como en la app?
2. **«Tu mes»:** ¿va como rótulo de la tarjeta de arriba (un texto nuevo ES/EN), o no va en ningún lado?
3. **«Lo que te queda»:** ¿fila plana y además la línea de la semana, o solo una?
4. **Del diseño de A, ¿entra algo?** La barra, los puntos de color, la tarjeta única, las partes de «Lo básico», la hoja del ahorro desde la fila. Mi recomendación: nada de esto en esta tanda. Si la fila «Apartá…» sigue abriendo «Agregué», hay que saberlo para T4.

---

## Cómo llegué aquí

- **Supuse** que «la app» es `proto/l-cambiar` @ 241cbc7, la copia que me dieron, y no `main`. Por eso comparo con los textos de G0 y no con los de v7.50. La prueba se hizo contra v7.50. Las quejas sobre «imprevistos», «según el plan» y «Vence» son contra textos que ya cambiaron, y los textos nuevos **no se probaron con nadie**.
- **Comprobé** cada texto de A y de D abriendo `prueba2.html` en Chromium a 390 px y 130 %, y volcando el texto y el destino de cada toque. Comprobé la app abriéndola con el ejemplo «base» y el reloj en el 30 de septiembre, y tocando las cuatro filas y «Ver de dónde sale». No comprobé nada en iPhone ni de noche. La primera carga de A dio un 404 de un recurso que no investigué; no cambió nada de lo que se ve.
- **Lo que más pesé:** separar lo que es de A como diseño de lo que es de la app. Lo que las personas aplaudieron o sufrieron muchas veces era del prototipo: las cuatro partes, la barra, la fila con cuadrito, la hoja del ahorro desde la fila.
- **Dudas:**
  - (1) Qué quiere decir «pantalla» en 6l R. Di la lectura literal y la marqué como decisión.
  - (2) Los conteos de citas (10 por «Te llega al mes», 23 por el aguinaldo, 10 por «Tu plata») salen de buscar en el texto y leer cada línea. Puede faltar alguna persona que lo dijo con otras palabras.
  - (3) Leí completos 9 informes; de los otros solo las líneas citadas.
- **Sesgos posibles:** la síntesis la escribió el mismo sistema que yo, y busqué contradecirla donde el texto lo pedía (los siete del «tercer diseño»). Todas las personas son simuladas; el informe lo repite porque decide poco.
- **Skills:** revisé la lista. `artifact-design` y `docs` no aplican: el orquestador pidió un .md en una ruta fija, como insumo del paso siguiente. `dataviz` tampoco: no hay gráfico. No pasé este archivo por `revisor-entrega`; eso lo decide el orquestador.
