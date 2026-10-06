# Capturas de Wilmer · Escéptico de A, B, D y contraste

6 oct 2026. Solo investigación: no cambié los cuatro análisis, ni `app/`, `pruebas/`, `servidor/` o el spec. Marcas: [V] visto en la imagen o leído en fuente primaria · [I] inferencia · [NV] no verificado.

**No comprobado en iPhone.** Revisé contra tus 4 PNG originales (1320×2868, perfil Display P3), con recortes ampliados en `scratchpad/esc-capturas/`.

---

## En corto

1. **Lo grueso aguanta.** Textos, cifras, sumas, colores y rellenos que citan los cuatro están en las imágenes. Medí las barras con un método mío y dan lo mismo que B. [V]
2. **El contraste está bien medido.** Corrí `contraste.py` en una copia aparte: el JSON sale idéntico byte por byte, la prueba con el CSS da 0,4 % y la prueba mala falla con 92,5 %. Las 66 cajas caen sobre el texto correcto. Los tokens de §6 dan igual con mi cálculo. [V]
3. **Tres inferencias suben a [V] sin derecho:** que la tarjeta de arriba de la imagen 4 sea un **aviso** (B, D, contraste), que el ícono morado sea **Atajos** (A §0.1 y §4, B) y que **la categoría la ponga finerd** (A §0.3 y §4). Tampoco se ve que el rojo de Shopping signifique «te pasaste» (B, D): es [I fuerte]. Nadie puso como [V] «corre callada», «iOS 27» ni «lee la notificación del banco».
4. **D tiene tres errores que cambian la lectura:** «cada tarjeta tiene una cifra que manda» (hay 7 tarjetas sin cifra grande), la razón «3 a 4 veces más palabras» (compara media pantalla de venta con una pantalla entera) y los contrastes de noche de Homecoming (dice 6,2–9,9:1; el CSS da 6,16–12,08:1).
5. **Faltó lo más grande: el carrusel tiene más de 4 imágenes.** La ficha guardada de EE. UU. nombra 8 archivos de captura y la de Costa Rica 10. En los bordes de tus capturas asoman vecinas que no son ninguna de las 4. [V HTML y recortes; I que todas sean de iPhone]
6. **Contradicciones que nadie dice:** D pone la barra por deuda en «Tus deudas» y B la pone en la hoja de cada deuda, no en la pestaña. A dice «para Homecoming no cambia nada», pero su §5 acota el camino (c) de A2. A usa el «80 %» de SINPE que A4 pide no usar.
7. **Nadie copió textos largos de finerd.** La cita más larga tiene 14 palabras y va entre comillas. Ninguna imagen de finerd pasó a `app/`. [V]

---

## Cómo revisé

- Miré las 4 imágenes enteras dos veces y después recortes a resolución completa: tarjeta y fila de la 4, ícono de Wallet, teléfono y datáfono; filas e íconos de la 2; logo, Sankey y borde izquierdo de la 3; bordes de las cuatro. [V]
- Medí los rellenos de la imagen 1 buscando el borde de cada fila y el salto de color del relleno, sin usar el script de B. [V]
- Corrí `contraste.py` en `scratchpad/esc-capturas/`, con la salida redirigida para no pisar la de contraste. Armé hojas de contacto de los 45 recortes de finerd y los 21 de Homecoming. Recalculé con WCAG 2 los tokens de `app/index.html` (líneas 17 a 32, sin tocar la línea `const WEBP=`). [V]
- Leí las notas de versión en el HTML de la ficha, emparejando cada nota con su número dentro del mismo `<li>` (nota primero, número después). [V]
- Crucé con A2, A4, B, D3, el spec y las capturas base de Homecoming (v7.55, Chromium). [V]

---

## Tabla de afirmaciones

| Archivo | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| A | «CommBank» y «Coles» en negrita, «$118.36» en letra normal | confirmada | Recorte de la tarjeta: las dos primeras van en seminegrita y el monto en peso normal. [V] |
| A | Ícono chiquito de Wallet: bolsillo gris con tarjetas azul, amarilla, verde y roja | confirmada | Recorte ampliado ×4: de arriba abajo, azul, amarilla, verde y roja, y el bolsillo gris. [V] |
| A | Debajo asoma otra tarjeta igual | confirmada | Se ve el borde de una segunda tarjeta debajo. [V] |
| A | No se ve hora ni nombre de app | confirmada | [V] |
| A | «la esquina donde iría la hora la tapa el ícono de Atajos» [V] | no se ve en la imagen | Que ahí iría una hora es suposición. Se ve el ícono encima de la esquina, nada más. [I] |
| A | Ícono morado = Atajos: §1 dice [I fuerte]; §0.1 y §4 dicen «[V] imagen» | refutada la marca | La forma calza con Atajos [V], pero ningún texto lo dice. El mismo A lo marca [I fuerte] en §1 y en «Cómo llegué aquí». |
| A | «La categoría y el logo los pone finerd, no Wallet» [V imagen] | no se ve en la imagen | Se ve que la tarjeta de arriba no trae logo de comercio ni categoría y que la fila de abajo sí [V]. Quién los pone no se ve. [I fuerte] |
| A | Flecha curva de la tarjeta a la fila; ni correo ni nube en medio | confirmada | [V] |
| A | Fila de abajo: círculo rojo «coles», «Coles», «$118.36», canasta y «Groceries» en anaranjado | confirmada | [V] Ojo: su fondo es gris casi negro (#121212), no el verde oscuro de la lista de la imagen 2 (#132421). [V medido] La fila está redibujada para el anuncio. |
| A | Mano, iPhone con tarjeta azul «VISA», datáfono blanco con el símbolo sin contacto, sin monto | confirmada | Recorte del teléfono. El texto borroso, bien marcado como [I]. [V] |
| A | Barra de estado 5:49, 4G, 42 %, ✕ y vecinas asomando | confirmada | [V] |
| A | La imagen 4 no dice «finerd» en ningún lado | confirmada | [V] |
| A | Notas 1.14.0 (28 jul), 1.21.0 (8 set, Pro), 1.22.0 (12 set), 1.23.0 (17 set), 1.24.0 (26 set) y sus citas | confirmada | Las cinco citas están, letra por letra, en la nota que va antes de cada número. [V `appstore.html`] |
| A | El escéptico de A2 puso el Pro en la 1.22.0; es la 1.21.0 | confirmada | `escepticos/A2-iphone.md`, línea 24, dice 1.22.0; el HTML lo pone en la 1.21.0. [V] |
| A | El 26 set 2026 cae sábado | confirmada | [V calendario] También cae sábado en 2015 y 2020: la fecha no fija el año. |
| A | Australia no está entre las regiones que conecta | confirmada | Ficha: «US, Canada, the UK, Norway and the EU». [V] |
| A | data-and-ai: emparejar y categorizar «Always on»; comercios conocidos sin IA | confirmada | [V copia de data-and-ai] |
| A | SINPE Móvil «lo usa cerca del 80 % de los adultos [V A4]» | refutada como se usa | A4 dice que la base de ese 80 % es dudosa («suscripciones son teléfonos, no personas») y «no usarlo en pantalla». [V A4, línea 194] |
| A | iPhone ≈31 % del tráfico web [R A4] | confirmada | A4: iOS 30,66 % de páginas vistas, solo resumen de StatCounter. [V A4] |
| A | «Para Homecoming no cambia nada» | refutada a medias | Su §5 dice que un toque de Apple Pay es un gasto y serviría para «Anotar un gasto» (fase 3). Hoy Homecoming no anota gastos (spec 6e9 B, fase 1) [V spec]: el camino (c) de A2 no tendría dónde caer. Eso sí cambia A2, y A no lo dice. [I] |
| B | Cinco píldoras: azul, vino, verde, morado, café | confirmada | [V] |
| B | Coles $84.52 (Groceries, Flowers), Ampol $71.38 (Fuel), Stan $17.99 (Subscriptions, cortada) | confirmada | [V] |
| B | La etiqueta es un ícono de color y la palabra gris, sin fondo (canasta albaricoque, flor morada, bomba rosada, letrero amarillo) | confirmada | Recortes ampliados. El letrero amarillo dice «SUBS». [V] |
| B | Insignia celeste con una casita y dos personas sobre el logo de Coles | confirmada | [V] Significado [NV]. La nota 1.25.0 habla de «family transactions» y la 1.11.0 de filtros «Family (Me)» y «Family (Partner)»: apoya la [I] de B, no la prueba. [V ficha] |
| B | Rellenos: Total 81, Home 98, Fun 60 (naranja), Shopping toda roja, Food 69 | confirmada | Mi medición: 81,3 %, 98,2 %, 59,9 %, fila llena, 69,6 %. Food no calza con 72 %. [V] |
| B | Las 4 categorías visibles suman $4,240 de $4,650 | confirmada | [V aritmética] |
| B | Sankey: cifras, sumas (72,000 y 9,600), bandas de «Debts» a Lachie y Jack | confirmada | Recorte del Sankey: de «Debts» salen dos bandas, una a Lachie y otra a Jack. [V] |
| B | «Housing $34,800 = 12 × $2,900: el Sankey parece ser de un año» [I] | refutada como indicio | Es la única que calza. Food & Essentials $17,600 ≠ 12 × $1,000; Expenses $72,000 ≠ 12 × $6,500 = $78,000. [V aritmética] Queda [I débil]. |
| B | Mascota: «bicho verde con anteojos que muerde una tarjeta» [V] | no se ve en la imagen | Recorte ×3: cara verde con anteojos que sostiene una tarjeta amarilla con manos azules, delante de la boca. Si la muerde, no se ve. [V lo demás] |
| B | «Arriba, un aviso … y el ícono de la app Atajos» [V] | no se ve en la imagen | Que sea un aviso y que el ícono sea Atajos son [I fuerte], como los marca A. |
| B | «Groceries» va en color en la 4 y en gris en la 2 | confirmada | [V] |
| B | «si te pasás, la fila entera se pinta de rojo» [V imagen 1] | no se ve en la imagen | Se ve Shopping llena y roja con $460 / $400 [V]. Que el rojo signifique «te pasaste» es [I fuerte]: las dos filas de color (Fun naranja al 60 % y Shopping) son justo las dos agrandadas para el anuncio. El mismo B duda del naranja. |
| B | Tokens: `--green-soft` contra `--card` 1,15 y 1,25; texto encima 11,6 y 9,7; verde contra pista 4,69 y 5,31 | confirmada | Mi cálculo con las líneas 17 a 32 de `app/index.html`. [V] |
| B | `prog_paid` en español e inglés; `startingDebt()` = deuda total + capital pagado | confirmada | [V copia v7.55 sin la línea WEBP] |
| B | Spec: Live Text para copiar y pegar; «barra y puntos de color» fuera de Tu mes; «en tinta (no rojo)»; horas solo en Hoy y Progreso | confirmada | Spec, líneas 521, 984, 277 y 751. [V] |
| B | 27 informes con «lo que planeé, no lo que gasté»; 11 de 36 con la letra gris chica | confirmada | `SINTESIS-R2.md`, líneas 105 y 108. Son personas simuladas, como dice B. [V] |
| B | «Atajo de Apple Pay → su app; texto del aviso a OpenAI» [V A1, A2] | refutada en parte | data-and-ai dice «Raw bank email / SMS», no «aviso». Y en un toque de Apple Pay lo que puede ir a OpenAI es el categorizado de algunos movimientos (descripción, monto, fecha), no el texto de un aviso. [V data-and-ai] |
| D | 3 y 4 a las 5:49; 1 y 2 a las 5:50 | confirmada | [V] La batería dice 43 % en la 3 y 42 % en las otras. |
| D | La 3 parece la primera del carrusel | confirmada | A su izquierda no asoma nada; en las otras tres sí. [V; I el orden] |
| D | Conteos: 10 palabras y 15 cifras (1), 12 y 5 (2), 14 y 10 (3), 4 y 2 (4); fuera del teléfono 4, 18, 5 y 5 | confirmada | Conté de nuevo: da igual. [V] |
| D | «Homecoming tiene 3 a 4 veces más palabras» | refutada como comparación | El conteo está bien, la razón no. En la 2 se ve ≈48 % del alto del teléfono; en la 1, ≈93 %; la 3 sale cortada abajo. [V medido; I la proporción de un iPhone, 2,09] Compara media pantalla de venta con una pantalla entera de Homecoming. |
| D | «Cada tarjeta tiene una cifra que manda: 33,6 px» | refutada | En las capturas base no tienen cifra grande «Tu deuda, en horas de trabajo» (1,935 h a 17 px), «Hasta que te paguen», «Cuando te pagan», «¿Sabías que…?», «Gastos del año», «Tu aguinaldo» ni «Tus deudas». La tienen 5: Tu próximo pago, Debés en total, Tu plan, Lo que te queda y Ahorro. [V] |
| D | «En las cuatro de finerd … rótulo gris a la izquierda, cifra blanca a la derecha, del mismo tamaño» | refutada en parte | Eso solo pasa en el resumen de la 1. En la 3 el rótulo va arriba de la cifra («Net Change» / «$21,600»); en la 2, nombre y monto van en blanco; en la 4 no hay rótulos grises. Lo de «no hay cifra grande» sí se sostiene. [V] |
| D | «Medí los rellenos y calzan: Total 81 %, Home 98 %, Fun 60 %» | confirmada, incompleta | Esos tres calzan [V]. Deja fuera Food, que no calza (≈70 % contra 72 %), y que B sí reporta. |
| D | Homecoming: gris 6,6 / 9,1; índigo 5,9 / 6,2; cifras 11,3–13,4 / 9,2; pestaña 6,3 / 9,9; §5: «5,9–13,4 de día y 6,2–9,9 de noche» | refutada | Con el CSS exacto: gris 6,59 / 9,00; índigo 5,78 / 6,16; cifras 11,10–13,33 de día y 9,21–12,08 de noche; pestaña 6,21 / 10,13. El rango de noche es 6,16–12,08 (13,60 sobre el fondo). Contraste corrigió algunos, no el de noche. [V cálculo con tokens] |
| D | finerd: gris 5,2–5,5; blanco 15–17 («Coles» de ejemplo); rojo 10,6; anaranjado 7,7; verde 14,5 | refutada en el borde | Gris 5,10–5,54 («Groceries» y «Flowers» dan 5,10 de las dos formas); «Coles» 14,89; rojo 10,09 en P3 y 10,31 leído como sRGB. Anaranjado y verde calzan con la lectura sRGB. Ningún veredicto cambia. [V JSON] |
| D | Daltonismo: el rojo y el verde pasan de una diferencia de ~80 a ~26–35 | confirmada | Mi cálculo con las matrices de Machado: 79,6 → 26,5–35,7. Falta decir que es distancia RGB. [V] |
| D | Colores de fondo (#082020, #001010, #183848) y de pastillas (#103860, #380010…) | confirmada, aproximada | Mis medianas: pantalla #0C241F arriba y #04100E al centro; piso #183F4C; pastillas #163C62, #3A0517, #173F21, #2C0B3D, #3D2E09. Los de D vienen redondeados. [V] |
| D | «un aviso «CommBank / Coles / $118.36»» y «aviso, flecha, fila» [V] | no se ve en la imagen | «Aviso» es el [I fuerte] de A. [V lo dibujado] |
| D | «Debts va a dos personas, Lachie y Jack» [V] | confirmada a medias | Las bandas sí van a Lachie y Jack [V]. Que sean personas sale de los nombres y de data-and-ai («friends you owe»). [I] |
| D | Solo se ve modo oscuro; la ficha no dice «light mode» ni «dark mode»; «Appearance» trae modo compacto y «Hide amounts» | confirmada | Notas 1.22.0 y 1.24.0; búsqueda en el texto de la ficha sin resultados. [V] |
| D | Ficha de Costa Rica: «Control de Gastos» | confirmada | `<title>` de `as-cr.html`. [V] España, «finanzas modo friki»: no está en el scratchpad y no lo comprobé. [NV para mí] |
| D | «Más abajo» tapa 0 palabras en Hoy | dudosa | En la captura base la burbuja corta el borde de abajo de «a ₡8,382 la hora de». Se lee, pero no está libre. [V captura base] |
| D | Idea 1: «Una barra por deuda en «Tus deudas»» | contradice a B sin decirlo | B propone empezar en la hoja de cada deuda y en «Lo que debés, deuda por deuda», no en la pestaña, por ruido (Wilmer ya sacó las horas de esas filas, spec 6l D2-A). [V B §3.1] |
| D | Idea 2: «Las horas más grandes en Hoy» | ya está en el spec | 6l D2-A dice que las horas van en «el número grande de Hoy». La copia v7.55 las muestra a 17 px [V captura]. No es idea nueva: es un desfase entre el spec y la copia, o 6l sin construir. [I] |
| contraste | El script se reproduce: 0,4 % con el método bueno y 92,5 % con el malo | confirmada | Mi corrida en una copia: JSON idéntico byte por byte. [V] |
| contraste | Las capturas traen perfil Display P3 | confirmada | ImageCms: «Display P3» en las 4. [V] |
| contraste | Cajas de texto y fondo bien puestas (45 + 21 pares) | confirmada | Hojas de contacto: cada caja magenta cae sobre su texto y cada caja celeste sobre fondo limpio. [V] |
| contraste | Conversión de P3 a sRGB (p. ej. #80FAB0 → #3FFDA9) | confirmada | La calculé a mano con la matriz P3 → sRGB: da #3FFDA9. [V] |
| contraste | Tabla §6 de tokens (`--text`, `--muted`, `--faint`, `--accent`, `--red`, `--line`, `--hair`; blanco sobre `--red` de noche 2,42) | confirmada | Los 56 valores, igual con mi cálculo. [V] |
| contraste | APCA: gris de finerd Lc ≈ 40 (60 px a peso 400); Homecoming Lc 80 / 75 | confirmada | JSON: F01 −40,1 → 60 px; H06 80,1 y −74,7. Viene del código oficial de `apca-w3`. [V] |
| contraste | «los chips grises «Groceries» y «Flowers»» | refutada la palabra | No son chips: no tienen fondo, solo ícono y palabra. Lo vio B y se ve en el recorte. [V] El número (5,10) está bien. |
| contraste | F42: «CommBank» blanco «sobre la notificación» | no se ve en la imagen | «Notificación» es [I fuerte]. El contraste no cambia. |
| contraste | Diferencias con D «de hasta 5 %», explicadas por P3 y percentil | confirmada, incompleta | Las que lista están bien. Faltan las de noche de D (rango 6,2–9,9 contra 6,16–12,08; cifras 9,2 contra 9,21–12,08), que pasan del 20 %. [V] |
| todos | Ningún texto largo de finerd copiado | confirmada | Citas de 3 a 14 palabras, entre comillas y con fuente. [V] |

---

## Lo que faltó

1. **El carrusel no son 4 imágenes.** [V] La ficha guardada de EE. UU. nombra 8 archivos (`Screen_1` a `Screen_8`) y la de Costa Rica 10 (`01` a `10`). Cuántos ve tu iPhone y cuáles son de iPad: [NV]. Los bordes de tus capturas lo confirman [V recortes; I la lectura]:
   - A la derecha de la 4 y a la izquierda de la 2 asoma una pieza blanca redondeada a media altura (y ≈ 1490–1630 px). Ninguna de las 4 tiene nada blanco en el borde a esa altura.
   - A la derecha de la 2 asoman dos piezas oscuras con borde rojo (y ≈ 2260–2690 px). Las filas de color de la 1 están más arriba (2046–2490) y la primera es naranja: no es la 1. [I]
   - Lo que sí se ve: la 3 va primero y después la 4. A la izquierda de la 4 asoma el verde del titular de la 3, y a la derecha de la 3, la punta blanca del datáfono de la 4.
   - Consecuencia: las notas de D (y la fila corregida de D3) puntúan la tienda de finerd con la mitad de sus imágenes. **Pedirte el resto** (deslizar hasta el final y capturar cada una).
2. **La nota 1.15.0 (3 ago 2026):** «Budget alerts — know when a category goes over budget (or is about to)». [V ficha] Responde en parte el «si finerd avisa antes de pasarse» que B deja [NV]. Y es otra contradicción con la página contra Monarch, que B principal ya cita.
3. **La nota 1.24.0:** en iOS 27, apuntar la cámara a un recibo para anotarlo (Visual Intelligence). [V ficha] Es lo de la píldora «RECEIPT SCANNER». B no lo conecta.
4. **«Family transactions»** (nota 1.25.0; la 1.11.0 trae filtros «Family (Me)» y «Family (Partner)») para la insignia de Coles. Sube la [I] de B y D, sin llegar a [V].
5. **La fila de la imagen 4 no es la de la app tal cual:** fondo gris casi negro (#121212) en vez del verde oscuro de la imagen 2 (#132421), y la categoría en color. [V medido] A y B dicen «misma forma» o «la misma fila»: la forma sí, el color no.
6. **Cuánto teléfono se ve:** ≈48 % en la 2 y ≈93 % en la 1 (con la proporción de un iPhone, [I]). Pesa en cualquier conteo de «texto por pantalla».
7. **Spec 6l D2-A** para las horas en Hoy (D), y **6l** («simplificar») para la «densidad útil» que D marca como flojera. Más densidad choca con «la simpleza es el secreto del producto». D no lo dice.
8. **Ninguno de los cuatro pasó por `revisor-entrega`** (cada uno lo dice). La regla 12 sigue pendiente, también para este informe.

---

## Correcciones concretas

Texto exacto que hoy está en cada archivo → texto propuesto. No lo cambié.

### `A-mecanismo.md`

1. Línea 13: «[V imagen + V notas 1.23.0 y 1.24.0]» → «[I fuerte el ícono de la imagen + V notas 1.23.0 y 1.24.0]».
2. Línea 15: «no Wallet. [V imagen]» → «no Wallet. [I fuerte: en el dibujo solo la fila de abajo trae logo y categoría]».
3. Línea 18: después de «**Para Homecoming no cambia nada.**», agregar: «Un matiz (§5): un toque de Apple Pay es un gasto, y hoy Homecoming no anota gastos (spec 6e9 B, fase 1). El camino (c) de A2 no tendría dónde caer hasta la fase 3.»
4. Línea 29: «(la esquina donde iría la hora la tapa el ícono de Atajos). [V]» → «[V] Si ahí iría la hora y la tapa el ícono de Atajos: [I].»
5. Línea 32, al final de la celda «Es una fila de movimientos…», agregar: «Su fondo es gris casi negro (#121212), no el verde de la imagen 2 (#132421): está redibujada. [V medido]»
6. Línea 43: «El 26 set 2026 cae sábado» → «El 26 set 2026 cae sábado (también en 2015 y 2020)».
7. Línea 84: «[V] notas + [V] imagen oficial con el ícono» → «[V] notas + [I fuerte] ícono en la imagen oficial».
8. Línea 89: «finerd le pone categoría y logo al pago de Apple Pay. [V imagen]» → «finerd le pone categoría y logo al pago de Apple Pay. [I fuerte; el dibujo lo sugiere]».
9. Línea 112: «SINPE Móvil (lo usa cerca del 80 % de los adultos [V A4])» → «SINPE Móvil (muy usado; A4 da «cerca del 80 %», pero dice que la base es dudosa y que no se use en pantalla)».

### `B-funciones.md`

1. Línea 38: después de «Qué significa: [NV]. Puede ser «familia»…», agregar: «La nota 1.25.0 habla de «family transactions» y la 1.11.0 de filtros «Family (Me)» y «Family (Partner)» [V ficha]: apoya la idea, no la prueba.»
2. Línea 69: «(un bicho verde con anteojos que muerde una tarjeta). [V]» → «(un bicho verde con anteojos que sostiene una tarjeta amarilla con manos azules, delante de la boca). [V] Si la muerde: [I].»
3. Línea 76: después de «el Sankey parece ser de un año [I].», agregar: «Pero es la única que calza: Food & Essentials $17,600 ≠ 12 × $1,000 y Expenses $72,000 ≠ 12 × $6,500 ($78,000). Indicio débil.»
4. Línea 82: «Arriba, un aviso con el logo de CommBank (con la insignia de Wallet): «CommBank / Coles / $118.36», y el ícono de la app Atajos en la esquina. [V]» → «Arriba, una tarjeta con el logo de CommBank y una insignia con la forma del ícono de Wallet: «CommBank / Coles / $118.36»; en la esquina, un ícono con la forma del de Atajos. [V lo dibujado; I fuerte que sea un aviso y que los íconos sean Wallet y Atajos, como en A]».
5. Línea 116: «si te pasás, la fila entera se pinta de rojo.» → «Shopping ($460 / $400) va llena y en rojo [V]; que el rojo signifique «te pasaste» es [I fuerte]: las dos filas de color (Fun naranja al 60 % y Shopping) son las dos agrandadas.»
6. Línea 179: «Atajo de Apple Pay → su app; texto del aviso a OpenAI [V A1, A2]» → «Atajo de Apple Pay → su app; en algunos movimientos, descripción, monto y fecha van a OpenAI para categorizar [V data-and-ai]. El texto crudo va a OpenAI con correos o SMS del banco («Raw bank email / SMS») [V data-and-ai]».
7. Fila «RECEIPT SCANNER» (§2): agregar «finerd 1.24.0: en iOS 27, la cámara del sistema lee el recibo (Visual Intelligence) [V ficha]».
8. Línea 245: «Si finerd avisa antes de pasarse. [NV]» → «La nota 1.15.0 dice que avisa «when a category goes over budget (or is about to)» [V ficha]; si el naranja de Fun es ese aviso: [NV].»

### `D-interfaz.md`

1. Línea 11: después de «Los teléfonos dibujados de finerd: 10 a 14. [V conteo]», agregar: «Ojo: no es parejo. En la 2 se ve ≈48 % del alto del teléfono y en la 1 ≈93 %; la 3 sale cortada. La razón compara media pantalla de venta con una pantalla entera. [V medido; I la proporción]»
2. Línea 12: «Cada tarjeta tiene una cifra que manda: 33,6 px contra 17 px del texto, casi el doble.» → «Las tarjetas principales tienen una cifra que manda (Tu próximo pago, Debés en total, Tu plan, Lo que te queda, Ahorro): 33,6 px contra 17 px. Otras siete no tienen ninguna.»
3. Línea 12: «rótulo gris a la izquierda, cifra blanca a la derecha, del mismo tamaño.» → «en el resumen de la 1, rótulo gris a la izquierda y cifra blanca a la derecha, del mismo tamaño; en el Sankey, el rótulo va arriba de la cifra.»
4. Línea 13: «Medí los rellenos y calzan: Total 81 %, Home 98 %, Fun 60 %.» → «Medí los rellenos: Total 81 %, Home 98 % y Fun 60 % calzan; Food llena ≈70 % y dice 72 %.»
5. Línea 14: «el de Homecoming, 6,6:1 de día y 9,1:1 de noche. [I medición]» → «el de Homecoming, 6,59:1 de día y 9,00:1 de noche. [V CSS]».
6. Línea 32: «No hay pantalla de finerd: un aviso «CommBank / Coles / $118.36»» → «No hay pantalla de finerd: una tarjeta dibujada como aviso [I fuerte, A], «CommBank / Coles / $118.36»».
7. Línea 44: «Y el antes y después de Apple Pay (4): aviso, flecha, fila. [V]» → «Y el antes y después de Apple Pay (4): tarjeta, flecha, fila. [V]».
8. Línea 46: ««Debts» va a dos personas, «Lachie» y «Jack», sin explicar. [V]» → ««Debts» va a «Lachie» y «Jack» [V], que parecen personas [I], sin explicar.»
9. Líneas 91 a 93: «5,2–5,5:1 (pasa 4,5:1)» → «5,1–5,5:1 (pasa 4,5:1)»; «15–17:1» → «14,9–17:1»; «10,6:1 y 7,7:1» → «10,1:1 y 7,6:1 (en P3; 10,3 y 7,6 leído como sRGB)».
10. Línea 96: después de «la diferencia baja de ~80 a ~26–35», agregar «(distancia RGB)».
11. Líneas 148 a 151: «| 6,6:1 | 9,1:1 |» → «| 6,59:1 | 9,00:1 |»; «| 5,9:1 | 6,2:1 |» → «| 5,78:1 | 6,16:1 |»; «| 11,3–13,4:1 | 9,2:1 |» → «| 11,10–13,33:1 | 9,21–12,08:1 |»; «| 6,3:1 | 9,9:1 |» → «| 6,21:1 | 10,13:1 |».
12. Línea 157: «| Hoy | 42 | 7 | 49 | 0 |» → «| Hoy | 42 | 7 | 49 | 0 enteras (corta el borde de «a ₡8,382 la hora de») |».
13. Línea 178: «Homecoming: 5,9–13,4:1 de día y 6,2–9,9:1 de noche» → «Homecoming: 5,78–13,33:1 de día y 6,16–12,08:1 de noche».
14. Línea 189: «1. **Una cifra que manda** por tarjeta (casi el doble del texto).» → «1. **Una cifra que manda** en las tarjetas principales (casi el doble del texto); otras siete no tienen.»
15. Línea 203: al final de «2. **Densidad útil**: …», agregar: «Ojo: más densidad choca con 6l (simplificar) y con «la simpleza es el secreto del producto». Es un dato, no una meta.»
16. Línea 239: «1. Una barra por deuda en «Tus deudas»: cuánto llevás pagado.» → «1. Una barra por deuda: cuánto llevás pagado. B propone empezar en la hoja de cada deuda y en «Lo que debés, deuda por deuda», no en la pestaña. Hay que elegir.»
17. Línea 240: «2. Las horas más grandes en Hoy. [I]» → «2. Las horas más grandes en Hoy: el spec 6l D2-A ya dice que son «el número grande de Hoy», y la copia v7.55 las muestra a 17 px. Revisar si 6l está construido. [V spec y captura]».
18. «Lo que no sé», «El orden real del carrusel»: agregar «y cuántas imágenes tiene (la ficha nombra 8 en EE. UU. y 10 en Costa Rica; vimos 4)».

### `contraste.md`

1. Línea 13: «los chips grises «Groceries» y «Flowers»» → «las etiquetas grises «Groceries» y «Flowers» (no son chips: no tienen fondo)».
2. Líneas 70 y 71: «Chip «Groceries» gris sobre la tarjeta» → «Etiqueta «Groceries» gris sobre la tarjeta»; «Chip «Flowers» gris sobre la tarjeta» → «Etiqueta «Flowers» gris sobre la tarjeta».
3. Línea 84: ««CommBank» blanco sobre la notificación» → ««CommBank» blanco sobre la tarjeta de arriba (dibujada como aviso, [I])».
4. Línea 91: «En el chip «Groceries»» → «En la etiqueta «Groceries»».
5. Línea 164: «Chips grises «Groceries» / «Flowers»» → «Etiquetas grises «Groceries» / «Flowers»». Línea 171: «Chips: 10,6–11,1 pt» → «Etiquetas: 10,6–11,1 pt».
6. Línea 291, párrafo «Diferencia con `D-interfaz.md`…»: agregar «También el rango de noche de Homecoming en D (6,2–9,9) contra 6,16–12,08 del CSS, y «cifras de noche 9,2» contra 9,21–12,08. Esas sí pasan del 20 %.»

---

## Fuentes evaluadas

| Fuente | Qué es | Sesgo | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| Tus 4 PNG (`scratchpad/wilmer/tienda-*.png`, 1320×2868, Display P3) | Carrusel de la ficha de finerd, desde tu iPhone, 5:49–5:50 p. m. | Publicidad: datos de ejemplo, filas agrandadas; la tienda las achica | Sí, de lo que muestra la tienda | Sí: enteras dos veces y 10 recortes ampliados |
| `contraste.py`, `contraste.json`, `pares/` | Script y salida de contraste | Lo diseñó el mismo que midió | No (método) | Sí: lo corrí en una copia; JSON idéntico |
| `finerd-src/appstore.html` (EE. UU.) y `as-cr.html` | Ficha de la App Store guardada el 5 oct | Texto del vendedor | Sí | Sí: notas por `<li>`, regiones, nombres de las capturas |
| `finerd-src/data-and-ai.html.txt` y `monarch.html.txt` | Páginas de finerd | Le conviene verse transparente | Sí | Sí: las filas citadas |
| `app/index.html`, líneas 17 a 32; copia v7.55 sin la línea WEBP | Tokens de color; `prog_paid`, `startingDebt` | Interno | Sí | Sí. No imprimí la línea WEBP |
| Capturas base de Homecoming (`scratchpad/base/*-390-dia.png`) | v7.55 en Chromium | No es un iPhone; página completa | Sí, de la copia | Sí: Hoy, Deudas y Tu plata de día |
| Spec (`docs/HOMECOMING-v7-SPEC.md`) | Fuente de verdad | Interno | Sí | Sí: líneas 277, 515–521, 751, 921, 929 y 984 |
| A2, A4, B, D3 y `escepticos/A2-iphone.md` | Informes de hoy | Internos; pueden arrastrar errores | No | Sí: resúmenes, tablas y las líneas citadas |
| `SINTESIS-R2.md` | Prueba con personas simuladas | Simulación, no gente real | No | Sí: líneas 105 y 108 |

No usé internet. No instalé nada. No abrí ningún .xlsx.

## Lo que no sé

- Cuántas imágenes ve tu iPhone en el carrusel y en qué orden. La ficha guardada nombra 8 (EE. UU.) y 10 (Costa Rica); unas pueden ser de iPad. [NV]
- Qué hay en las vecinas que asoman (la pieza blanca y las piezas con borde rojo). [NV]
- Si el rojo de Shopping y el naranja de Fun son estado o color de categoría. [NV]
- Si la mascota muerde la tarjeta o solo la sostiene. [NV]
- La validación de B con el validador de `dataviz` (ΔE 8,3 con daltonismo protán): no la corrí. [NV]
- Si la copia v7.55 tiene construido 6l D2-A. Solo vi que las horas van a 17 px en la captura. [NV]
- La ficha de España («finanzas modo friki»): no hay copia en el scratchpad. [NV]

## Cómo llegué aquí

- **Supuestos:** que tus PNG son lo que mostró tu iPhone (el perfil P3 y la barra de estado lo apoyan). Que el teléfono dibujado guarda la proporción de un iPhone (2,09) para estimar cuánto se ve. Que las capturas base de Homecoming son la misma v7.55 que midieron D y contraste.
- **Qué pesé más:** lo que se ve en el recorte, por encima de lo que cada análisis dice que vio. Una afirmación con [V] tenía que poder señalarse en la imagen; si no, la marqué «no se ve». En contraste, que la prueba se repitiera y que la prueba mala fallara.
- **Dudas:** lo del carrusel con más imágenes es lo más nuevo y lo menos cerrado. Los nombres de archivo del HTML son [V], pero no sé cuáles ve tu iPhone. Las vecinas que no calzan son [V] y la lectura es [I]. Mis rellenos dan 69,6 % para Food: un píxel de borde mueve medio punto.
- **Sesgos:** un escéptico tiene ganas de encontrar errores. Para compensarlo, puse también todo lo que confirmé (la mayoría de la tabla). Soy el mismo tipo de modelo que escribió los análisis: puedo compartir sus puntos ciegos. Por eso este informe también tiene que pasar por `revisor-entrega` (regla 12).
- **Skills:** revisé la lista. No apliqué ninguno: es un `.md` del repo, no un Artifact ni un documento del conector, y no hay gráfico (`dataviz` no aplica). `artifact-design` y `docs` tampoco.
- **Lo que no toqué:** los cuatro análisis, `app/`, `pruebas/`, `servidor/` y el spec. No hice git. Corrí `contraste.py` en `scratchpad/esc-capturas/` para no pisar su salida.
