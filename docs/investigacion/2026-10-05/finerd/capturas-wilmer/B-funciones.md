# B con las capturas de Wilmer · Qué funciones muestran y qué cambia en B

*Corregido el 6 oct con el veredicto del escéptico (`esceptico.md`): 8 correcciones aplicadas, 0 no aplicadas.*

5 oct 2026, noche (hora de Costa Rica). Solo investigación: no toca la app, el spec ni B. Marcas: [V] visto en la imagen o leído en fuente primaria · [I] inferencia mía · [NV] no verificado.

Base: las 4 capturas que Wilmer tomó en su iPhone (5:49–5:50 p. m.) del carrusel de finerd en la App Store, y `../B-funciones.md` **ya corregido** por su escéptico (lo leí dos veces: cambió a las 6:00 p. m. mientras yo trabajaba; todo lo de abajo va contra la versión corregida).

Las capturas son **publicidad**: datos de ejemplo, marcas australianas (Coles, Ampol, Stan, CommBank), filas agrandadas que se salen del teléfono. No muestran la app tal cual. [V lo que se ve; I que la app real se vea distinta]

---

## En corto

1. **Las cinco píldoras de la imagen 2 ya estaban en B.** No cambia ningún veredicto. Un matiz que lo refuerza: para comercios conocidos, finerd mismo reusa tus categorías **sin IA** [V data-and-ai]. Es la idea del ítem 6 de B («recordar nombres»).
2. **Dos patrones que B no vio:** la **barra de avance dentro de la fila** (gastado contra planeado, y la fila entera en rojo al pasarse) y la **etiqueta con ícono bajo el nombre**. [V]
3. **La barra sí sirve en Deudas**, con datos que ya existen: lo pagado de cada deuda contra lo que debías al anotarla (la misma cuenta de «Cuánto del camino llevás», pero por deuda). Costo bajo a medio. Va **después** de «cuadrar con el estado de cuenta» (ítem 3 de B): «Ya pagué» arranca con intereses en 0 y la barra avanzaría de más. [V código; I el orden]
4. **En lo básico no se puede:** Homecoming no anota gastos (spec 6e9 B, fase 1), así que no hay «gastado». Ojo: es justo lo que más pidieron las personas simuladas del presupuesto («Esto es lo que planeé, no lo que gasté», 27 de 36 informes; simulación, no gente real) [V repo]. Traerlo es una decisión de producto, no de diseño. En **«Tu mes»** (6l R, aprobado el 3 oct) Wilmer ya dejó fuera «barra y puntos de color» [V spec]. En **gastos del año**, solo si Wilmer elige el sobre (6e7 B2, opción A). **El rojo al pasarse no:** el spec usa tinta, no rojo, y en deudas y ahorro pasarse es bueno. [V spec; I el juicio]
5. **La etiqueta con ícono:** el lugar bajo el nombre ya existe en Homecoming («mínimo ₡55,500 · 36 %»). Lo nuevo sería solo el ícono por tipo de deuda. Valor chico; lo pondría solo si la prueba con 5 personas muestra que confunden tarjeta y préstamo. [V código; I el juicio]
6. **El Sankey («Cash Flow») y la dona del 81 %: no.** Lo que sirve de eso ya está o ya se aprobó: el recibo de «Lo que te queda» y la lista «Tu mes» (6l R: «Lo que te llega, menos lo que sale, es lo que te queda»). Es el mismo flujo, en una lista. [V captura de v7.55 y spec]
7. **«Let finerd do the boring stuff» sin servidor:** la app puede **preparar** casi todo y la persona **toca una vez**. Cero toques (Apple Pay que se anota solo, correo, recibos en la nube, voz con IA) pide servidor o app nativa. [V A1, A2; I la frase]

---

## 1. Lo que se ve, imagen por imagen

Miré cada imagen entera y después recortes a resolución completa (1320×2868). Medí el largo de las barras en píxeles.

### Imagen 2 · «Let finerd do the boring stuff»

![finerd, lo aburrido](../imagenes/finerd-tienda-2-aburrido.jpg)
*Imagen 2 de la ficha de finerd en la App Store: «Let finerd do the boring stuff» · captura que mandó Wilmer*

- Cinco píldoras en mayúsculas, cada una de un color: «CATEGORISATION» (azul), «ADD BY VOICE» (vino), «ORDERS FROM EMAIL» (verde), «LEARNS FROM EDITS» (morado), «RECEIPT SCANNER» (café). [V]
- Pantalla «Transactions», agrupada por día: «Saturday, 26 September» y «Friday, 25 September». [V] Las fechas calzan con 2026: el 5 oct 2026 es lunes [V captura de Hoy en D1], así que el 26 set es sábado [I, cálculo mío].
- Cada fila: logo redondo del comercio, nombre, monto a la derecha sin signo menos, y debajo la etiqueta. [V]
  - Coles · $84.52 · «Groceries» y «Flowers» (dos etiquetas en la misma fila). [V]
  - Ampol · $71.38 · «Fuel». [V]
  - Stan · $17.99 · «Subscriptions» (la fila sale cortada abajo). [V]
- **La «etiqueta» no es una píldora:** es un ícono a color (canasta albaricoque, flor morada, bomba rosada, letrero amarillo) y la palabra en gris, **sin fondo**. [V recorte]
- El logo de Coles trae una insignia: círculo celeste con una casita y dos personas. [V] Qué significa: [NV]. Puede ser «familia» o «compartido con la pareja» (finerd Pro trae «family finances» [V ficha de la App Store]) [I]. La nota 1.25.0 habla de «family transactions» y la 1.11.0 de filtros «Family (Me)» y «Family (Partner)» [V ficha]: apoya la idea, no la prueba.
- Las dos etiquetas de Coles pueden ser un movimiento partido por producto («Online orders from email and scanned receipts are split item by item across categories» [V App Store]) o dos etiquetas sueltas. [NV]

### Imagen 1 · «Find where money leaks»

![finerd, presupuesto](../imagenes/finerd-tienda-1-presupuesto.jpg)
*Imagen 1 de la ficha de finerd en la App Store: «Find where money leaks» · captura que mandó Wilmer*

- Arriba, «July 2026» con flechas a los lados y un menú. [V]
- Dona verde con «81%». Al lado: «Planned $6,500», «Spent $5,265», «Remaining $1,235» (este en verde). [V] La cuenta cuadra: 5,265 ÷ 6,500 = 81 % y 6,500 − 5,265 = 1,235. [V aritmética]
- «Expenses», filas con la barra **dentro** de la fila (el relleno va detrás del texto) [V]. Medí dónde termina cada relleno:

| Fila | Dice | Debería llenar | Llena (medido) |
|---|---|---|---|
| Total | $5,265 / $6,500 | 81 % | 81 % |
| Home (casita azul) | $2,850 / $2,900 | 98 % | 98 % |
| Fun (máscaras) | $210 / $350 | 60 % | 60 %, en **naranja** |
| Shopping (bolsa) | $460 / $400 | 115 % | toda la fila en **rojo** |
| Food (cubiertos) | $720 / $1,000 | 72 % | 69 % |

  [V medido en píxeles; Food se desvía 3 puntos, quizá por el dibujo publicitario: I]
- **La fila «Total» repite la dona:** las dos dicen 81 %. [V]
- **El naranja de «Fun» no es un aviso de «casi llegás»:** Home va al 98 % y sigue verde; Fun va al 60 % y es naranja. Es el color de la categoría o un realce de la publicidad. [V los números; I la razón]
- Fun y Shopping están agrandadas y se salen del marco del teléfono: es efecto de la publicidad. [V]
- Ningún texto dice «te pasaste por $60»; solo el rojo y los números. [V]
- Las cuatro categorías que se ven suman $4,240 de $4,650; el total dice $5,265 de $6,500. Hay más filas abajo, fuera de la imagen. [V aritmética; I que estén abajo]
- Esto **contradice** la página de finerd contra Monarch («finerd does not offer category-based budgeting with planned amounts and spending caps» [V copia de la página]): su propia ficha muestra presupuesto por categoría con lo planeado. Si la app de hoy lo tiene: [NV].

### Imagen 3 · «The most automated money tracker»

![finerd, flujo](../imagenes/finerd-tienda-3-flujo.jpg)
*Imagen 3 de la ficha de finerd en la App Store: «The most automated money tracker» · captura que mandó Wilmer*

- Logo de finerd con su mascota (un bicho verde con anteojos que sostiene una tarjeta amarilla con manos azules, delante de la boca). [V] Si la muerde: [I].
- Pantalla «Cash Flow», un diagrama Sankey (bandas que se reparten). [V]
- Columna de la izquierda: «Net Change $21,600» (verde), «Expenses $72,000», «Debts $9,600», «Investments $18,000». [V]
- Columna de la derecha: «Housing $34,800», «Food & Essentials $17,600», «Travel $11,200», «Other $8,400», «Lachie $5,700», «Jack $3,900». [V]
- Housing + Food & Essentials + Travel + Other = $72,000 = Expenses. Lachie + Jack = $9,600 = Debts. [V aritmética] Las bandas de «Debts» van a Lachie y a Jack. [V]
- Adónde va «Investments» no se ve (sale cortado). Las bandas entran desde el borde izquierdo: hay otra columna fuera de la imagen, seguramente lo que entra (salario) [I].
- Lachie y Jack son deudas con personas: finerd arma «friends you owe / who owe you» desde las cuentas de deuda [V data-and-ai]. Si es plata que el usuario les paga o que les prestó: [NV].
- Housing $34,800 = 12 × $2,900 (lo planeado para Home en la imagen 1): el Sankey parece ser de un año [I]. Pero es la única que calza: Food & Essentials $17,600 ≠ 12 × $1,000 y Expenses $72,000 ≠ 12 × $6,500 ($78,000). Indicio débil.

### Imagen 4 · «Track every Apple Pay tap»

![finerd, Apple Pay](../imagenes/finerd-tienda-4-applepay.jpg)
*Imagen 4 de la ficha de finerd en la App Store: «Track every Apple Pay tap» · captura que mandó Wilmer*

- Arriba, una tarjeta con el logo de CommBank y una insignia con la forma del ícono de Wallet: «CommBank / Coles / $118.36»; en la esquina, un ícono con la forma del de Atajos. [V lo dibujado; I fuerte que sea un aviso y que los íconos sean Wallet y Atajos, como en A]
- Una flecha baja a la fila de finerd: logo de Coles, «Coles», «$118.36», canasta y «Groceries». [V]
- Aquí la palabra «Groceries» va **en color** (albaricoque); en la imagen 2 va en gris. [V]
- Abajo, una mano acerca un iPhone (tarjeta Visa en pantalla) a un datáfono. [V]
- El mecanismo (atajo de Atajos, correo hasta la 1.24.0, iOS 27) está en A2. Para B solo importa que el resultado es **la misma fila con etiqueta**. El seguimiento de Apple Pay es de Pro («Pro adds Financial Plan, family finances, email bills, Apple Pay tracking, AI and more» [V ficha de la App Store]).

---

## 2. Función por función

«¿En B?» = si B ya la trataba. «¿Sirve al barbero?» = al que «mantiene todo en su mente, en un Excel y ya». Todo juicio es [I].

| Lo que se ve | ¿En B? | ¿Cambia el veredicto? | ¿Sirve al barbero? |
|---|---|---|---|
| **CATEGORISATION** | Sí, §1.2 (IA según comercio y monto) | No. Con IA, no; **adaptar** con memoria local (ítem 6). Lo refuerza: finerd usa memoria sin IA para comercios conocidos [V data-and-ai] | Solo cuando anote algo pegado. Hoy Homecoming no anota gastos (6e9 B, fase 1) [V spec]. En Homecoming, «categorizar» sería «¿a qué deuda va este pago?» [I] |
| **ADD BY VOICE** | Sí, §1.1 («Say what you bought») | No. Con IA, no: el audio va en vivo a OpenAI [V data-and-ai]. **Adaptar después** con el dictado del teclado | Quizás (manos ocupadas) [I]. El plan de 6l S dice que lo dictado en un campo de monto se lee entero con `num()` [V spec]; si ya está construido: [NV]. Una frase como «cinco mil de luz» pediría un lector propio [I]. No comprobado en iPhone |
| **ORDERS FROM EMAIL** | Sí, §1.1 (correo) | No. Pide un servidor que lea tu correo [V A1] | No |
| **LEARNS FROM EDITS** | Sí, §1.2 («Fix a category once…») | No. **Adaptar** (ítem 6), local | Igual que la primera fila |
| **RECEIPT SCANNER** | Sí, §1.1 (foto de recibo) | El veredicto (no OCR) se queda. **Propongo corregir la fila de B:** dice «Imposible sin OCR pesado o nube», pero el spec 6e9 B ya decidió que el OCR del teléfono (Live Text) sirve para copiar y pegar [V spec]. Sin servidor, ya hoy. finerd 1.24.0: en iOS 27, la cámara del sistema lee el recibo (Visual Intelligence) [V ficha] | Poco: el barbero no guarda tiquetes [I] |
| Lista agrupada por día, logo, nombre, monto | Logos sí (§1.2, No). Agrupar por día, no | No hace falta: Homecoming no tiene lista de gastos; el historial de pagos trae la fecha en palabras en cada fila [V código] y son pocos pagos al mes [I]. **Logos de bancos, no:** piden una biblioteca en un servidor y son marcas registradas (mismo espíritu de la regla 9) [I] | El historial actual alcanza [I] |
| **Etiqueta con ícono bajo el nombre** | **No** | Nuevo. Ver §3.2 | Poco [I] |
| Un movimiento con dos etiquetas | Sí, §1.2 («Partir un movimiento») | No. Ya está: «Ya pagué» separa intereses y póliza [V B] | — |
| Presupuesto del mes: dona 81 %, «Planned / Spent / Remaining», cambiar de mes | En parte: §1 (contradicción) y §1.3 (alertas por categoría, No) | No. «Remaining» ya está: «Lo que te queda» [V captura v7.55]. La dona, no: repite la fila Total, y una proporción contra un tope se lee mejor como barra o número que como dona [V skill dataviz]. Cambiar de mes: el borrador del presupuesto no guarda meses pasados [V spec 6k] | Lo que le sirve ya está: un número [I] |
| **Barra dentro de la fila y rojo al pasarse** | **No** | Nuevo. Ver §3.1 | La barra en deudas, quizás; el rojo, no [I] |
| Sankey «Cash Flow» | En parte: §1.4 («reportes de caja», No) | No, y con más razones: a 320 px no caben 10 etiquetas [I]; con más de 7 clases conviene tabla y, para partes de un todo, una barra apilada [V skill dataviz]; y pide gastos con categoría, que no hay. Lo que hace (de dónde sale y adónde va la plata) ya lo dice el recibo de «Lo que te queda» (te llega − lo básico − deudas − ahorro − gastos del año = te queda) [V spec, captura] y lo dirá la lista «Tu mes», aprobada en 6l R y en construcción en `proto/l-cambiar` [V spec]. Wilmer ya eligió lista y no gráfico: en «Tu mes» la «barra y puntos de color» no entran [V spec 6l R] | No |
| Deudas con personas (Lachie, Jack) | Sí, §1.5 («Know who owes what») | No. Lo que yo debo ya está (préstamo familiar en el ejemplo) [V B] | Sí, y ya está |
| Apple Pay que se anota solo | Sí, §1.1 (A2/A3) | No | Lo ve A2 |

---

## 3. Los dos patrones que B no vio

### 3.1 La barra de avance dentro de la fila

**Qué hace finerd** [V imagen 1]: cada categoría es una fila; un relleno detrás del texto llega hasta donde va lo gastado contra lo planeado; Shopping ($460 / $400) va llena y en rojo [V]; que el rojo signifique «te pasaste» es [I fuerte]: las dos filas de color (Fun naranja al 60 % y Shopping) son las dos agrandadas. Los números «$460 / $400» van siempre escritos.

**Qué ya tiene Homecoming** [V código v7.55]: una barra fina de 8 px (pista `--hair`, relleno `--green`) en el ahorro de emergencia, en «Cuánto del camino llevás», en los próximos pasos y en los logros. Siempre **debajo** del texto, nunca detrás.

**Dónde serviría, uno por uno:**

| Lugar | ¿Hay datos? | ¿Sirve? | Qué cuesta |
|---|---|---|---|
| **Deudas: lo pagado contra lo que debías** | **Sí.** Lo que debías = saldo + capital pagado de esa deuda. Es la cuenta de `startingDebt()` (que hoy usa «Cuánto del camino llevás» para el total), hecha por deuda [V código]. No hace falta un campo nuevo | **Sí** [I]: dice «voy avanzando» sin leer números; calza con «intuitivo» (6l) | Bajo a medio. La barra ya existe. El texto «{paid} pagados de {total} · {pct}% pagado» ya está en español y en inglés (`prog_paid`) [V]. Falta: spec y visto bueno, una prueba de que el % cuadra con el historial y con «Cuánto del camino llevás» (regla 10), 320/360/390 y noche |
| Compras a cuotas | Sí: «faltan N» ya sale en la fila (`cuo_row`) [V] | Sí, es la más natural («cuota 4 de 12») [I] | Igual que la de arriba |
| Tu plata: **lo básico** | **No.** El spec dice «guía; no se marca», y la app no anota gastos (6e9 B, fase 1) [V] | No hoy. Es lo que más pidieron las 36 personas simuladas de la ronda 2 del presupuesto: «Esto es lo que planeé, no lo que gasté» casi igual en 27 informes; y «anotar gasto real» sale entre las condiciones para usarla [V `2026-09-30/presupuesto-r2/SINTESIS-R2.md`; simulación, no gente real] | Pide anotar gastos: fase 2 o 3 de 6e9 B, o el presupuesto PRO (6k, borrador). Es una decisión de producto que Wilmer no ha tomado, no un detalle de diseño [I] |
| Tu plata: «Tus deudas» y «Apartá…» de la lista (hoy «Cuando te pagan»; con 6l R, «Tu mes») | Sí: lo anotado este mes [V spec] | **No**: 6l R (aprobado) dice que en «Tu mes» no entran «barra y puntos de color» [V spec]. Esa era una barra apilada del reparto del mes, no una de avance [V `2026-10-03/presupuesto-a/diseno-final.md`], pero meter otra barra ahí va contra esa decisión [I]. El ✓ ya lo dice | — |
| **Gastos del año** | **Solo con el sobre** (6e7 B2, opción A: guardar lo apartado). Hoy cada gasto tiene monto y mes, nada más [V spec] | Sí, si Wilmer elige A [I] | La opción A ya propone «₡140,000 de ₡210,000» con barra en la hoja [V spec]. Llevarla a la fila es poco más. Sin A, no hay qué medir |

**Cuatro ojos con la barra de Deudas:**

1. **«Lo que debías» no es el préstamo original del banco:** es lo que la persona anotó más lo que pagó desde entonces. El texto tiene que decirlo así («desde que la anotaste») o confunde a quien sacó el préstamo hace años. [I]
2. **Intereses en 0:** «Ya pagué» arranca con «Intereses incluidos 0» [V captura D1, código según el escéptico de B]. Quien no los llena baja la deuda con el pago entero, y la barra avanzaría más rápido que el estado de cuenta. Por eso va después del ítem 3 de B (cuadrar). [I]
3. **Al empezar, todas vacías:** una persona nueva vería tres barras en 0 %. Puede desanimar. Una salida: mostrarla desde el primer pago de esa deuda. Hay que probarlo. [I]
4. **Ruido:** Wilmer sacó las horas de las filas de Deudas («decimos las horas por todo lado», 6l D2-A) [V spec]. Una barra en cada fila vuelve a llenar. Empezaría en la hoja de cada deuda y en «Lo que debés, deuda por deuda», no en la pestaña. [I]

**El estilo de finerd (relleno detrás del texto), no:**

- Con los tokens de Homecoming, un relleno suave detrás del texto casi no se distingue de la tarjeta: `--green-soft` contra `--card` da **1,15:1** de día y **1,25:1** de noche. Para gráficos se pide 3:1 (WCAG 1.4.11; no abrí la norma hoy: [NV]). El texto encima sí se lee (11,6:1 y 9,7:1). [V cálculo con los tokens de v7.55]
- La barra fina actual sí cumple: verde contra la pista 4,69:1 de día y 5,31:1 de noche. [V cálculo]
- El skill de gráficos: los rellenos saturados son para marcas chicas, no para bloques grandes [V skill dataviz]. Las filas enteras en naranja y rojo de finerd son de publicidad.

**El rojo al pasarse, no:**

- En Homecoming, pasarse en deudas o en ahorro es **bueno**. Solo un gasto puede pasarse, y no se anota. [I]
- El spec ya eligió tinta, no rojo: «No alcanza por», «en tinta (no rojo)» (6e7) y «la frase no va en rojo» (6l Q); y «la app no pinta "Debés"» (6l Q). [V spec] La fase 2 de 6e9 B («¿Te alcanzó esta semana? Sí · Justo · Me pasé») es la versión de Homecoming del «te pasaste», **sin categorías y sin castigo** [V spec].
- Si algún día hay un estado «te pasaste», que lo diga con palabras. Verde contra rojo, con daltonismo protán, queda en el límite (ΔE 8,3 de día; la meta es 8) [V validador del skill dataviz; es para paletas de gráficos y aquí solo lo usé para medir esa distancia]: el color solo no alcanza.

### 3.2 La etiqueta con ícono bajo el nombre

**Qué hace finerd** [V imágenes 2 y 4]: bajo el nombre, un ícono a color y la palabra en gris; hasta dos por fila. En la imagen 4 la palabra va en color.

**Qué ya tiene Homecoming** [V código y capturas v7.55]: el renglón bajo el nombre **ya existe** en casi todas las filas: «mínimo ₡55,500 · 36 %» o «cuota … · 18 %» en deudas, «{cuota} al mes · faltan N» en compras a cuotas, el mes en gastos del año, «Casa, comida, pasajes y recibos» en lo básico. Lo único nuevo sería el **ícono**.

| Lugar | ¿Sirve? | Qué cuesta |
|---|---|---|
| **Deudas: ícono por tipo** (tarjeta, préstamo, compra a cuotas) | Algo: se ve el tipo de un vistazo y acompaña la regla de 6l («mínimo» en tarjeta, «cuota» en préstamo). Pero «mínimo» y «cuota» ya dicen el tipo [I] | Bajo: tres íconos de trazo SVG (son interfaz, como la bolsa de Tu plata, 6l F6; la regla 8 lo permite) [V spec]. Sin texto nuevo: «Tarjeta», «Préstamo» y «Compra a cuotas» ya están en los dos idiomas [V]. Pruebas a 320 px y de noche |
| Lo básico | No: es un solo campo [V spec]. Si Wilmer pide las partes (`essParts` en el modelo de datos del spec) [V], ahí sí | — |
| Gastos del año | No: pediría una categoría por gasto o adivinar por el nombre [I] | — |
| Logos de bancos o comercios | No: servidor y marcas registradas [I] | — |

**Reglas si se hace** [V skill dataviz y spec; I aplicarlas aquí]:
- Ícono en tinta, **no** en colores por deuda: los seis colores del anillo son solo para «Debés en total» (spec 6e7 D).
- La palabra nunca en color (lo que hace la imagen 4): el texto va en los tokens de texto.
- El ícono nunca solo: siempre con la palabra; `aria-hidden` en el ícono.
- **La palabra en gris chico, no:** en la ronda 2 del presupuesto, 11 de 36 personas simuladas tropezaron con la «letra gris chica junto a los números» (sobre todo mayores, la tester y su hija) [V SINTESIS-R2; simulación]. Y 6l F1 deja el gris solo para rótulos [V spec]. La etiqueta de finerd es exactamente eso: gris y chica.
- En lo básico no hay partes que etiquetar: 6l R dejó fuera «partes de lo básico» [V spec].

**Mi juicio** [I]: valor chico. Lo pondría solo si la prueba con 5 personas muestra que confunden tarjeta y préstamo.

---

## 4. «Let finerd do the boring stuff»: qué se puede sin servidor

La frase de Wilmer: «dejar todo lo aburrido para la aplicación». La de finerd no se copia: sus términos dicen que el diseño, el «look and feel», los eslóganes y las frases son de finerd, y prohíben usar lo de su app para dar un servicio que compita [V copia de los términos]. La de Wilmer es suya.

| Lo aburrido | Cómo lo hace finerd | Sin servidor, en Homecoming | Estado |
|---|---|---|---|
| Anotar el pago del mes | Atajo de Apple Pay → su app; en algunos movimientos, descripción, monto y fecha van a OpenAI para categorizar [V data-and-ai]. El texto crudo va a OpenAI con correos o SMS del banco («Raw bank email / SMS») [V data-and-ai] | Hoy muestra «Tu próximo pago» con «Ya pagué», y la hoja viene llena con el monto [V captura D1] | **Ya está** (dos toques). Un «Sí» de un toque es posible, pero deja intereses en 0 [I] |
| Anotar un aviso del banco | Atajo + servidor + IA [V A2] | Pegar el aviso y «Por confirmar» (ítem 1 de B) | Propuesto; dos o tres toques [V A2]; no comprobado en iPhone |
| Ponerle categoría | IA en algunos; memoria sin IA para comercios conocidos [V data-and-ai] | Memoria local: «BAC → Tarjeta BAC» al pegar (ítem 6 de B) | Propuesto |
| Aprender de lo que corregís | IA y memoria [V] | La misma memoria local | Propuesto |
| Anotar con la voz | Audio en vivo a OpenAI [V data-and-ai] | Dictado del teclado en el campo; `num()` lo lee [V plan de 6l S; construido: NV] | Casi gratis para números; frases, no [I]. No comprobado en iPhone |
| Leer recibos | Foto a OpenAI [V data-and-ai] | Live Text del iPhone para copiar y pegar [V spec 6e9 B] | Decidido en el spec; nunca OCR dentro de la app |
| Pedidos del correo | Servidor que lee tu correo entero [V data-and-ai] | — | **Imposible** sin romper «todo vive en tu teléfono» |
| Que el saldo cuadre | Banco conectado [V escéptico de B] | Preguntar «¿Cuánto dice el estado de cuenta?» una vez al mes (ítem 3 de B) | Propuesto |
| Ver cómo vas | Presupuesto por categoría, dona, Sankey [V imágenes] | Un número («Lo que te queda»), el recibo, la lista «Tu mes» (6l R) y, si se aprueba, la barra por deuda | Ya está lo central |
| Ver cuánto gastaste de verdad | Bancos conectados y categorías [V imágenes, A1] | Solo si la persona anota sus gastos (fase 2 o 3 de 6e9 B) | **Decisión de producto pendiente.** Las personas simuladas lo piden [V SINTESIS-R2]; anotar gastos es justo lo aburrido que la app no puede hacer sola sin banco [I] |

**Lo que no se puede sin servidor o app nativa:** cero toques. Apple Pay que se anota solo, correo, recibos en la nube, voz con IA, logos de comercios, bancos conectados. [V A1, A2; I el resumen]

**La versión honesta para Homecoming** [I]: «La app prepara lo aburrido; vos lo confirmás con un toque.» No «la app lo hace sola».

---

## 5. Propuesta de cambios a la tabla de 8 ítems de B

**No edité B.** Esto es lo que propongo cambiar en su §3, sobre la versión corregida.

| # | Qué (de B) | Cambio que propongo | Por qué |
|---|---|---|---|
| 1 | «Por confirmar» | Agregar: en Homecoming, «categorizar» es «¿a qué deuda va?»; el ítem 6 va pegado a este | Las píldoras CATEGORISATION y LEARNS FROM EDITS lo muestran como lo central del «aburrido» [V imagen 2] |
| 2 | Ya está en v7.55 | Agregar el ojo: un «Sí» de un toque deja «Intereses incluidos» en 0; si se hace, que el ítem 3 vaya antes o junto | [V captura D1] |
| 3 | Cuadrar con el estado de cuenta | **Subirlo** junto al 1. La barra nueva (9) depende de que el saldo sea creíble | §3.1, ojo 2 |
| 4 | Ocultar montos | Agregar: las barras no muestran montos, pero sí proporción. Decidir si se tapan (el escéptico ya sumó horas y tarrito) | [I] |
| 5 | «Cómo se paga» | Sin cambio | — |
| 6 | Recordar nombres | Agregar la fuente: finerd usa memoria sin IA para comercios conocidos [V data-and-ai]. Aclarar que hoy no hay categorías de gasto: sirve primero para lo pegado | [V] |
| 7 | Pegar la lista de deudas | Sin cambio | — |
| 8 | Atajos del ícono en Android | Sin cambio | — |
| **9** | **Nuevo: barra de avance por deuda** | «{paid} pagados de {total}» con la barra de 8 px que ya existe; primero en la hoja de cada deuda y en «Lo que debés, deuda por deuda»; compras a cuotas incluidas. Esfuerzo bajo a medio. Después del 3. Prueba de que el % cuadra (regla 10) | §3.1 |
| **10** | **Nuevo, condicionado: ícono por tipo de deuda** | Solo si la prueba con 5 personas muestra confusión entre tarjeta y préstamo. Esfuerzo bajo | §3.2 |

**Agregar a «No traer»:** el Sankey, la dona, la fila entera en rojo al pasarse, barras en las filas de «Tu mes» (6l R), el presupuesto por categoría con barras (hasta que haya gastos anotados: fase 2 o 3 de 6e9 B, o PRO), logos de bancos y comercios, y la etiqueta en gris chico o en color.

**Agregar a «Lo que no sé» de B, como pregunta para Wilmer:** ¿se anota el gasto real algún día? Es lo que destraba la barra de lo básico y lo que más pidieron las personas simuladas; también es lo más aburrido de todo. [I]

**Corregir en B §1.1, fila «Foto de recibo»:** el esfuerzo no es «imposible sin OCR pesado o nube» para todo: Live Text del iPhone ya está decidido en el spec como la forma sin servidor (copiar y pegar).

**Orden que propongo:** 1 y 3 juntos, 9, 4, 5, 6 (pegado al 1), 7, 8, y 10 solo si la prueba lo pide.

---

## Fuentes evaluadas

1. **Las 4 capturas de Wilmer** (`scratchpad/wilmer/tienda-*.png`, 1320×2868, 5 oct 2026, 5:49–5:50 p. m.). Primarias para lo que finerd muestra en su ficha. Publicidad: datos de ejemplo, filas agrandadas, números elegidos. Las miré enteras y en recortes; medí las barras en píxeles. Copias chicas en `../imagenes/` (no las toqué).
2. **finerd, ficha de la App Store** (copia en el scratchpad, del 5 oct). Del fabricante, con sesgo de venta. Primaria para las frases de cada píldora: «finerd categorizes every transaction by context…», «Fix a category once…», «Online orders from email and scanned receipts are split item by item…», «Paid cash? Say what you bought…».
3. **finerd.ai/data-and-ai** (copia). Del fabricante, rara por lo franca. Primaria para qué va a OpenAI: memoria sin IA para comercios conocidos, voz en vivo, recibos, correo entero, deudas con nombres de personas.
4. **finerd.ai home y pricing** (copias). Del fabricante. «Learns from every correction», «Extracts receipt details», «Turn receipts into transactions».
5. **`../B-funciones.md`** (las dos versiones) y **`../escepticos/B-funciones.md`**. Del repo, de otros agentes. Base de este informe; el escéptico, para no repetir errores ya corregidos.
6. **`../A1-finerd-hechos.md`, `../A2-iphone.md` (resumen) y `../escepticos/A1-finerd-hechos.md`**. Para Pro, Apple Pay, términos.
7. **`../D1-capturas-prototipo.md` y sus capturas de v7.55** (Hoy, «Ya pagué», Deudas, Tu plata entera, Progreso). Primarias para lo que ya existe. Tomadas en Chromium, no en iPhone.
8. **`../D3-europa-internacional.md`**: Copilot también usa barras por categoría [marcado como resumen del buscador allá; aquí NV]. Solo para saber que el patrón no es solo de finerd.
9. **Spec** (`docs/HOMECOMING-v7-SPEC.md`): 6e6, 6e7 B2 y D, 6e9 B (Tu plata, cómo entra un gasto, Live Text, modelo de datos), 6k, 6l (F1, F4, F6, D2-A, Q, **R**). Fuente de verdad. La sección R (presupuesto en la app, «Tu mes») la encontré tarde y corregí el informe con ella.
10. **`docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md`** y **`docs/investigacion/2026-10-03/presupuesto-a/diseno-final.md`**. Del repo. La primera es una prueba con 36 personas **simuladas** (el mismo modelo haciendo de personas): sirve como señal, no como evidencia de gente real. La segunda dice qué barra se rechazó en «Tu mes».
11. **Copia de la app v7.55** (`scratchpad/idx-nowebp.txt`, sin la línea `const WEBP=`): `.bar`, `startingDebt()`, `principalOf()`, `.row-btn .name small`, `type_*`, `tot_row`, `min_mo_*`, `cuo_row`, `prog_paid`, tokens de color.
12. **Skill `dataviz`** (forma, medidores, antipatrones) y su validador `validate_palette.js`, corrido con los tokens de Homecoming. Guía de diseño, no evidencia de usuarios.
13. **Contrastes**: los calculé yo con la fórmula de WCAG 2 sobre los tokens de v7.55. El umbral de 3:1 para gráficos es de WCAG 1.4.11; no abrí la norma hoy [NV].

No consulté nada nuevo en internet: todo salió de las imágenes, del repo y de copias ya bajadas.

## Lo que no sé

- Qué significa la insignia del logo de Coles (casita con dos personas). [NV]
- Si Coles con dos etiquetas es un movimiento partido o dos etiquetas. [NV]
- Si el naranja de «Fun» es el color de la categoría o un aviso. La nota 1.15.0 dice que avisa «when a category goes over budget (or is about to)» [V ficha]; si el naranja de Fun es ese aviso: [NV].
- Qué hay a la izquierda del Sankey, adónde va «Investments», y si Lachie y Jack reciben o deben. [NV]
- Si estas pantallas son iguales en la app real. [NV]
- Si el barbero lee una barra como «lo que llevo» o como «lo que me falta». Si tres barras vacías desaniman a quien empieza. Hay que probarlo con personas. [NV]
- Si la gente real pide «lo gastado contra lo planeado» tanto como las personas simuladas. [NV]
- Por qué «Food» llena 69 % y no 72 %. [NV]
- **No comprobado en iPhone:** el dictado en el campo, Live Text, la barra a 320 px y de noche.

## Cómo llegué aquí

- **Supuestos:** que las capturas son publicidad y no la app. Que «lo aburrido» es escribir montos, elegir categorías y revisar que los números cuadren (como B). Que una idea vale si no pide servidor, cuenta ni datos afuera.
- **Qué pesé más:** lo que vi y medí en los recortes, por encima de lo que finerd dice de sí. El spec y el código de v7.55, por encima de mi gusto. Las decisiones que Wilmer ya tomó: simplificar (6l), sacar las horas de las filas, tinta y no rojo.
- **Dudas:** que la barra por deuda le sirva al barbero es inferencia; puede ser ruido. El orden de la tabla es juicio mío. El valor del ícono por tipo es chico y lo dejé condicionado. Leí la sección 6l R del spec después de escribir el primer borrador: había puesto una barra posible en las filas de Tu plata, que Wilmer ya había dejado fuera de «Tu mes». Lo corregí; puede haber otra decisión reciente que no vi.
- **Sesgos:** las imágenes están hechas para vender y son bonitas; pude sobrevalorar la barra por lo bien que se ve. Conozco el código de Homecoming y eso me empuja a decir «ya está». Soy un modelo de Anthropic; nada de esto toca a Anthropic.
- **Un error mío:** al buscar en qué línea está `const WEBP=` en `app/index.html`, imprimí sus primeros 40 caracteres en mi terminal (no van en este informe). Después usé solo la copia sin esa línea.
- **Skills:** usé `dataviz` a medias: la elección de forma (dona, Sankey, medidor), las reglas de color y texto, y su validador con los tokens de Homecoming. Dejé fuera lo de construir un gráfico (paleta categórica, capa de hover, leyendas), porque no hice ninguno. `artifact-design` y `docs` no aplicaban: el encargo pide un archivo en el repo y no publicar. No pasé el informe por `revisor-entrega`: lo hace el cierre del workflow (tarea 6).
