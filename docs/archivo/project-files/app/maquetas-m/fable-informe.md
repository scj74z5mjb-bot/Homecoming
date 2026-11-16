# Informe de Fable (11 nov, ~03:45Z): color con más de 6 deudas y maquetas M

Copia del informe que entregó el revisor (no lo pudo escribir él: sus reglas no lo dejan crear archivos).

## Parte 1 · Color
- El gris sale solo en la tabla bajo el anillo (deudas que van en «Otras», index.html:2402). En el carrusel, Tu lista y el historial, la 7.ª repite uno de los 6.
- La regla 11 la puso el constructor, no Wil.
- La misma deuda cambia de color según la pantalla (con 8 deudas, «Tarjeta» azul en su tarjeta y gris en la tabla).
- «Otras» sale por tamaño (más de 6), no por falta de colores. Ese pedazo sigue gris con cualquier opción: suma varias deudas.
- El sistema del emoji existe solo en el PRO («Color y emoji de {grupo}», shBgColor): fila deslizable de 20 emojis + «?» + «Otro emoji». El color ahí son 5 fijos en cuadrícula. No hay carrusel de colores ni selector libre.

Opciones:
1. Seis colores, ninguna gris: cada fila de la tabla con su color, también las de «Otras». Medido: contraste 3,08–6,94 de día, 3,18–4,25 de noche; botón 87×118 a 320; el nombre va al lado siempre. Riesgo: dos puntos del mismo color.
2. Más colores fijos (9–12): pares que se confunden, más con daltonismo simulado; la hoja a 320 ya pide deslizar. La 13.ª repite igual. Corrección (11 nov, revisión de las maquetas I): con la claridad fija por tema, el contraste ya no es el problema de I2 (3,62–4,31 de día, 5,16–5,84 de noche) ni de I3 (3,61–4,35 / 5,13–5,87). El problema es que se parecen entre sí y que cambian los 6 colores aprobados.
3. Selector libre: deja elegir colores sin contraste y sin nombre para el lector; cambia `d.color` y la validación. Se evitaría fijando la claridad por tema (solo tono), pero eso es una paleta de muchos pasos con vecinos iguales.
4. Color + emoji como los grupos (después de la beta): marcas sin límite, no depende del color. Función nueva.

Recomendación (opinión): la 1. Lo que molesta es el gris; se quita sin tokens ni texto nuevo. Lo que distingue es el nombre. Si se quiere marca propia, el camino es el emoji.
Ojo medido: el gris de «Otras» (--line) mide 2,48/2,72 contra la tarjeta; Naranja y Mostaza 2,95/2,90 contra el fondo de página (importa si el color sale fuera de tarjeta, como en M1).

## Parte 2 · Maquetas M (veredicto: no se entregan todavía)
1. Alta: M1 sin el color aprobado (base sin proto/v7114-color); elegir M1 sacaría el color de Deudas y la imagen no lo dice.
2. Media: M1 alarga la pantalla (2.038→2.089 a 440; 2.149→2.288 a 320); cada deuda suma 78–145 px; se va el «% pagado».
3. Media: M4 dice «una línea» y son 3; «Un consejo:» es texto nuevo sin marcar.
4. Media: M3 no dice dónde queda el tema (Ajustes, 3 toques; en la bienvenida no hay engranaje).
5. Media: M2 no dice cuáles cajitas quita ni que siguen en Progreso.
6. Media: M5 solo Hoy; hay 5 dibujos en 4 pestañas.
7–10. Bajas: alcance (solo día, ES, 440, Chromium); «Hoy:» confunde con la pestaña (usar «Ahora:»); alineación de M4; la carpeta no existía.

Guiones de Fable: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/ (contraste.py, tono.py, rev1–4.py y capturas).
