# «Tus horas»: tres maquetas vivas (13 nov 2026)

## Cuarta pasada: la salida de «Lo que hay en casa» (`arte=casa`), sin tocar lo demás

La revisión independiente encontró dos defectos que la tercera pasada daba por arreglados. Tenía razón: mi regla
`sin-fantasmas` solo fallaba con Hoy a más de 0,3, y entre 250 y 350 ms las piezas seguían a media opacidad sobre Hoy.
1. Había piezas fantasma (ventana, perrita) encima de Hoy.
2. La perrita, ya agrandada, pasaba encima del mensaje mientras el mensaje se fundía.

**Tiempos nuevos (1,06 s hasta Hoy completo):**
- **0–140 ms:** el mensaje, «Entrar», la barra y «‹ Atrás» se apagan. Las piezas esperan quietas.
- **140–600 ms:** la cámara avanza. Cada pieza crece hasta 3 veces y se aparta en línea recta desde el centro del grupo. La idea
  es la misma de antes.
- **300–540 ms:** las piezas se apagan.
- **560–1060 ms:** llega Hoy, de 0,96 a 1. Solo empieza cuando las seis piezas ya están a 0.
- **«Reducir movimiento»:** la página (piezas y textos) se apaga en 150 ms; Hoy se funde de 160 a 410 ms. Nada se mueve.

**Antes (tercera pasada):** textos 0–220 ms; piezas en movimiento 0–550 y apagándose 100–350; Hoy 250–650 ms.

**Regla nueva en medir.js, cada 20 ms durante la salida,** a 440×956, 390×844, 375×667 y 320×568, de día y de noche:
- `casa-sin-fantasmas`: si Hoy está a más de 0, ninguna pieza está a más de 0 (también con «reducir movimiento»);
- `casa-sin-tocar`: ninguna pieza visible toca la caja del mensaje o de «Entrar» mientras se vean;
- `casa-sale`: a los 1100 ms las piezas están en 0 y Hoy en 1.

**Resultados:**
- Con la salida de la tercera pasada, la regla fallaba en 12 de 12 salidas de casa: 8 por tocar el mensaje (la perrita toca el
  bloque a los 100–140 ms) y 12 por fantasmas.
- Con el arreglo: **588 de 588**.
- Sabotaje `FALLA=15` (vuelven los tiempos de la tercera pasada): 576 de 588; `casa-sin-tocar` 8 y `casa-sin-fantasmas` 12.
- F4 y F10 siguen fallando como deben.

**Capturas nuevas:** `capturas/cuadros/salida-casa-440-{dia,noche}-<ms>.png`, cada 100 ms.

**Lo que queda:**
- Hay un instante vacío, de unos 540 a 620 ms: ni piezas ni Hoy, solo el fondo.
- La perrita está cerca del centro del grupo, así que es la que menos se aparta. Hacia los 400–500 ms queda sola, grande, abajo
  en el centro.
- Las piezas esperan quietas 140 ms después del toque.
- No comprobado en iPhone ni en Safari.
- En la tercera pasada, «sin-fantasmas» daba un arreglo por hecho que no lo estaba. La regla nueva es estricta (más de 0, no más
  de 0,3).


## Tercera pasada: otro arte en la página dos de «Dos páginas» (`o=dos&arte=…`)

Wil votó «Dos páginas». La página uno y los textos no cambian; no hay arte nuevo (el código no dibuja ilustraciones).
`arte=puerta` sigue por defecto, para comparar. «La casita» (C) **no se construyó**: el coordinador la canceló.

### A · «La h es la puerta» (`arte=h`)
- La «h» de «30 h» viaja al centro de la zona de arte y crece mientras se funde con la marca del logo. La marca es la misma de
  la barra (clases `.logo .l-palo .l-pta`), escalada con `--k`. Mide 165 px de alto, o lo que deje su zona.
- La marca es CSS (vector), así que no se ve borrosa a ningún tamaño. En la app vive en `.brand i:before/:after`. No hace falta
  un archivo vector aparte.
- Tiempos: la página uno se funde en 200 ms (menos la «h»); la «h» viaja de 100 a 700 ms; la marca entra de 300 a 600 ms; el
  bloque a los 650 ms; «Entrar» a los 750 ms. No hay deslizamiento.
- Salida tipo portal. La marca crece con el origen en el centro de su bloque albaricoque hasta cubrir la pantalla (× 1,08,
  650 ms). El plano albaricoque, a pantalla completa, se funde de 500 a 650 ms. Hoy, de 650 a 1050 ms.

### B · «Lo que hay en casa» (`arte=casa`)
- Seis piezas de `juego-v8/`: ventana, cuadro, chorreador, planta, perrita y mecedora.
  - Composición suelta, sin fila ni cuadrícula, con giros y un vaivén de ±4 px y ±1,5°.
  - En pantallas de 700 px de alto o menos quedan tres: ventana, perrita y mecedora.
  - Ninguna pieza pasa de un tercio de su ancho natural.
- Entrada: las piezas esperan fuera de la pantalla mientras se desliza la página. Entran desde su lado, escalonadas: 380 ms +
  40 ms por pieza, en 450 ms.
  - **Arreglo de esta pasada:** antes salían a los 150 ms y el cuadro y la planta pasaban encima del «30 h». Lo agarra la
    prueba `entrada-sin-cruce`.
- Salida: la cámara avanza. Cada pieza crece hasta 3 veces y se va en línea recta desde el centro del grupo, así ninguna se
  cruza con otra. Las piezas se apagan entre 100 y 350 ms. Hoy llega de 250 a 650 ms y crece de 0,96 a 1.
  - **Arreglo de esta pasada:** antes se apagaban hasta los 400 ms y quedaban fantasmas sobre Hoy. Lo agarra la prueba
    `sin-fantasmas`.

### «Luz al fondo» (`arte=libre`, del diseñador sin contexto, construida tal cual)
- Cuatro cuadrados anidados.
  - Inset de 1,5u arriba, 1u a los lados y 0,5u abajo; u = lado ÷ 10.
  - Lado = mín(260, alto de la zona − 40), redondeado hacia abajo a un múltiplo de 20. Con menos de 120 se quita C1.
  - Punto de fuga en (lado ÷ 2, 7,5u).
- Colores.
  - De día: C1 #4D68C2 y C2 #7991D4.
  - De noche: C1 #1D2953 (35 % de índigo sobre el fondo real #12151E) y C2 #304DB5.
  - Siempre: C3 #F1B38C y C4 #F8DCC8.
- Llegada, reposo y salida según su especificación.
  - La salida crece desde el centro de C4: a los 820 ms C4 cubre la pantalla. De noche, C4 pasa al fondo de noche de Hoy
    (#1A1E29) entre 560 y 820 ms. Hoy entra de 820 a 1100 ms.
  - Con «reducir movimiento», fundidos de 200 ms.
- Supuestos míos, porque la especificación no los decía:
  - las escalas van en cada cuadrado anidado y se multiplican (en reposo C4 llega a unas 1,085 en total);
  - el «fondo de noche de Hoy» es #1A1E29.

### Las tres
- «‹ Atrás» deshace la llegada y vuelve la página uno con «30 h».
- Un segundo toque en «Entrar» no hace nada.
- Con «reducir movimiento», nada crece.
- Arreglo común: en la vuelta de la maqueta (2,5 s), casa y libre ya no muestran un destello del plano celeste.
- Andamiaje: el registro `ARTE[nombre]` (`medir`, `pagina`, `pintar`, `salida` portal o propia, `preparar`, `limpiar`,
  `reducido`). Una variante nueva se suma con su entrada en `ARTE`, su nombre en `ARTES_OK` y su zona `.arte-<nombre>`.

### Pruebas (`node medir.js`): 588 de 588
- Casos normales: 384 (la página dos con los 4 artes). Reducidos: 48. Salidas: 72 (cada 20 ms). «Atrás»: 48. «Siguiente»: 12.
  Viaje: 24.
- Reglas nuevas:
  - separación de 8 px del arte contra el texto, medida en 8 momentos de 7,7 s;
  - `nitidez` (≤ ancho natural ÷ 3);
  - h: `plano-90`, `portal-tapado`, `portal-cubre`, `panel-700`;
  - casa: `sin-cruces`, `sin-fantasmas`, `hoy-antes`, `casa-sale`, `sin-plano`;
  - libre: `hoy-antes`, `luz-cubre-820`, `color-820`, `hoy-1100`, `sin-plano`;
  - las tres: `entrada-sin-cruce` y `atras-deshace`.
- Sabotajes (cada uno tiene que hacer fallar su regla):

| FALLA | Qué rompe | Casos que pasan | Reglas que fallan |
|---|---|---|---|
| 8 | ventana de 150 px | 534 de 588 | nitidez 54 |
| 9 | plano albaricoque desde el toque | 580 de 588 | plano-90 8, portal-tapado 8 |
| 10 | una pieza de casa sale hacia adentro | 580 de 588 | sin-cruces 8 |
| 11 | el grupo de libre crece a la mitad | 580 de 588 | luz-cubre-820 8, color-820 8 |
| 12 | «Atrás» no hace nada | 540 de 588 | atras-deshace 48 |
| 13 | perrita 60 px más abajo | 535 de 588 | separacion-8 89 |
| 14 | la entrada de antes en casa (solo `SOLO=dos`) | 366 de 378 | entrada-sin-cruce 12 |

  Los sabotajes 1–7 de antes siguen fallando con los artes (por ejemplo, F4: reducido-sin-escala 24, segundo-toque 72).
- Capturas:
  - `capturas/dos-pag2-{h,casa,libre}-{440,320}-{dia,noche}.png`;
  - cuadros cada 100 ms de 0 a 1100 a 440, de día y de noche: `capturas/cuadros/entrada-<arte>-…` y `salida-<arte>-…`.

### Crítica y defectos que quedan
- **A (h)**: la idea se entiende mejor que las otras: la «h» de tus horas se vuelve la casa de la marca. La salida es la más
  limpia. Defectos:
  - a 320 la marca de 165 px queda grande frente al bloque;
  - a mitad del viaje (400–500 ms) la «h» blanca y la marca se ven encimadas, como doble exposición;
  - Hoy se funde sobre albaricoque y se ve teñido mientras dura el fundido (650–1050 ms).
- **B (casa)**: la más cálida y la que más «casa» dice, pero la más cargada: seis objetos compiten con el texto y a 320 quedan
  tres chicos. La salida (piezas que salen volando) se lee como explosión más que como entrar.
- **Libre**: la más sobria. La salida de «entrar por la luz» funciona y es la que mejor llena la pantalla. Defectos:
  - de noche, C4 a medio camino hacia el fondo (unos 700 ms) se ve barroso, gris café;
  - la barra y «‹ Atrás» siguen visibles hasta que los tapan los cuadrados (la especificación solo apaga textos y botón);
  - en la llegada, la página uno se funde encima de C1 por unos 80 ms;
  - lo abstracto no dice nada de la app: parece un cuadro de Albers.
- **No comprobado** en iPhone ni en Safari (todo en Chromium). Tampoco pasó por `revisor-entrega` (no uso subagentes en este
  encargo).


## Segunda pasada: tres arreglos de la revisión independiente (lo demás quedó igual)

### 1. La salida (igual en las tres)
Antes un rectángulo celeste crecía más rápido que la puerta y se veía como una tarjeta pegada encima. Ahora:
- **0–220 ms.** Todo menos la puerta se funde a 0: barra, «‹ Atrás», número, rótulo, monto, bloque y botón.
- **0–650 ms.** Crece la puerta ENTERA, marco y hoja.
  - Es una copia de la misma imagen, puesta fuera del medio para que nada la recorte; la del medio se esconde.
  - Crece con el origen en el centro del vano y se traslada para que ese centro llegue al centro de la pantalla.
  - Termina en máx(ancho ÷ ancho del vano, alto ÷ alto del vano) × 1,08, medido sobre el vano por dentro (72–314 × 115–784 de la pieza, donde todo es celeste).
  - La curva es suave: arranca lento, acelera y frena en los últimos ms, que ya quedan bajo el celeste.
  - El marco y la hoja salen solos por los bordes. A 440 de noche, a los 400 ms el vano ya llena casi todo y a la derecha queda una franja del marco.
- **500–650 ms.** El plano celeste, siempre a pantalla completa (sin recorte, solo opacidad), se funde. A los 500 ms el vano ya cubre la pantalla.
- **650–1050 ms.** Hoy se funde sobre el celeste. Total: 1,05 s.
- **Vuelta de la maqueta.** A los 2,5 s, con un fundido de 300 ms: la pantalla de antes ya está debajo.
- **«Reducir movimiento».** El fundido simple de antes, nada crece.
- **Segundo toque.** No hace nada.

### 2. «Dos páginas»: «Siguiente» ya no deja saltarse el número
Un toque mientras el número rueda solo lo deja en su cifra final. El toque siguiente avanza.

### 3. «Las horas salen de la puerta»: el color sale de la geometría
Ya no hay mezcla de colores por tiempo.
- **Dentro del vano** se ve una copia del número en tinta, recortada al vano por dentro (rueda igual).
- **Debajo de toda la pieza** se ve el número en el color del texto, recortado a lo que queda abajo del pie de la pieza.
- **Entre el borde de abajo del vano y el pie de la pieza** (el umbral, unos 26 px a 440) no se ve ninguno: el número pasa por detrás del umbral y sale del otro lado. Nunca hay tinta sobre el índigo ni blanco sobre el celeste.
- La revisión de esta pasada encontró un defecto real: cuando el número ya estaba entero arriba del pie, el recorte dejaba una fila de 1 px en blanco sobre el celeste. Ahora en ese caso no se pinta.

### Pruebas nuevas
- **Salida, cuadro por cuadro cada 25 ms de 0 a 700:**
  - `plano-90`: el plano tiene opacidad 0 mientras el vano cubre menos del 90 %.
  - `plano-entero`: el plano, cuando se ve, mide la pantalla y no tiene recorte.
  - `texto-300`: a los 300 ms todo el texto está a menos de 0,05.
  - `vano-cubre`: a los 650 ms el vano cubre la pantalla.
  - `puerta-tapada`: antes de eso ni el plano ni Hoy se ven, y en el centro de la puerta lo de arriba es la puerta.
  - `vuelta-fundido`: a los 2650 ms la vuelta va por la mitad.
  - Siguen las de antes: celeste completo a los 700 ms, Hoy a los 1500, segundo toque, vuelve, sin escala con «reducir movimiento».
- **`siguiente`** («Dos páginas», 6 tamaños × 2 temas):
  - el primer toque a los 400 ms se queda en la página uno con «30 h» entero;
  - el segundo toque pasa a la dos;
  - si a los 400 ms el número ya no rodaba, la prueba lo marca como inválida.
- **`viaje`** («Las horas salen de la puerta», 6 tamaños × 2 temas × normal y largo):
  - cada 50 ms de 0 a 1300, cada píxel lleno de una cifra contra lo que tiene detrás (captura con y sin el número), 3:1 o más;
  - dentro del vano vale tinta o el color del texto (si el blanco se cuela ahí, falla); fuera, solo el color del texto;
  - no cuentan los cuadros del fundido de entrada (0–250 ms, opacidad menor que 0,99): son 120 de 648;
  - el peor cuadro medido da 6,53:1.

**342 de 342**: normales 240/240, reducir movimiento 30/30, salida 36/36, siguiente 12/12, viaje 24/24.

| Sabotaje | Resultado | Qué falla |
|---|---|---|
| `FALLA=1` | 120 de 342 | boton-48 222, texto-cortado 4, dentro 4, sin-deslizar 4, separacion-8 5 |
| `FALLA=2` | 48 de 342 | contraste 2296 líneas, viaje-contraste 451 cuadros |
| `FALLA=3` | 114 de 342 | diccionario 264, numero-final 120, siguiente-rueda 12 (el número termina en 31) |
| `FALLA=4` | 306 de 342 | ahora: plano desde el toque, texto sin fundir, segundo toque que reinicia, puerta que crece con reducir movimiento. Fallan plano-90 24, puerta-tapada 24, texto-300 24, segundo-toque 36, vuelta-fundido 36, vuelve 36, reducido-sin-escala 12 |
| `FALLA=5` | 212 de 342 | separacion-8 135 |
| `FALLA=6` (nuevo) | 330 de 342 | «Siguiente» avanza con el número rodando: siguiente-rueda 12 |
| `FALLA=7` (nuevo) | 318 de 342 | sin la copia en tinta ni el recorte: viaje-contraste en los 24 casos, peor 1,5:1 |

`FALLA=4` y `FALLA=6` usan banderas dentro de la página (`__SAB_SALIDA`, `__SAB_SIG`). `FALLA=7` es solo CSS desde afuera.

### Capturas
`capturas/cuadros/salida-<opción>-<ancho>-<tema>-<ms>.png`: las tres opciones cada 100 ms de 0 a 1100, a 440 de noche, a 440 de día y a 320 de día (108 cuadros). Además, `puerta-viaje-*` ahora va cada 100 ms entre 200 y 800. Los cuadros de la salida de la primera pasada quedaron en `capturas/cuadros/primera-pasada/`.

### Defectos que quedan
- **El arte se ve borroso al final de la salida.** Para que el vano cubra la pantalla, la pieza se agranda mucho: unas 7,9 veces a 440 en «Dos tiempos» y unas 18 veces a 320×568, donde la puerta mide 72 px. Entre 300 y 500 ms el arte ampliado se ve blando. Lo tapa el celeste a partir de 500 ms. No se ve en las capturas a 2x, pero sí se notaría en un 3x.
- **Píxeles de tinta fuera del vano.** La prueba del viaje no busca tinta fuera del vano: los píxeles del borde suavizado de las cifras blancas se parecen a la tinta y daban falsos errores.
- **El viaje en pantallas bajas.** A 320×568 y 375×667 la puerta sigue siendo chica, como en la primera pasada.

---

## Primera pasada

Lo pidió el hilo de diseño. Es la última pantalla de la bienvenida: el número en horas, la puerta y «Entrar». Hay tres opciones en un solo archivo, `opciones.html` (316 KB). Todo va adentro: la puerta de Weave en WebP tal cual, Hoy de día y de noche en WebP y Plus Jakarta Sans variable (latin y latin-ext).

## Cómo se usa
`opciones.html?o=dos|tiempos|puerta&tema=dia|noche&idioma=es|en`. Otros parámetros:
- `&pag=1|2` en «Dos páginas».
- `&t=1|2` en «Dos tiempos».
- `&pausa=1` congela el reloj en el estado final, o en el tiempo o la página que se pidió.
- `&largo=1` pone el caso largo (133,177 h, ₡1,116,220,000, ₡8,382).

`html[data-listo]` aparece cuando la página está lista. `window.__tiempo(ms)` pone el reloj. Todo el movimiento sale de un solo reloj en JS, así que cualquier cuadro se puede repetir.

Archivos:
- `plantilla.html`: el código, sin arte.
- `armar.py`: arma `opciones.html` (`python3 -I armar.py`).
- `medir.js`: las pruebas.
- `cap.js`: las capturas.
- `capturas/`: los estados finales a 440 y 320, de día y de noche, a 2x.
- `capturas/cuadros/`: el viaje del número, los dos tiempos, la salida, el deslizamiento y el caso largo a 320.
- `datos/`: lo que dio cada corrida.

## Lo común
- **Fondo.** Es el de pantalla completa de la primera pantalla (`bv2`, «Objetos flotando»), en las tres opciones:
  - De día: índigo con un resplandor albaricoque abajo, un poco más bajo que en bv2.
  - De noche: casi negro que baja a azul.
  - No usé la franja índigo que se funde a crema. Así la pantalla sigue a la primera, y el bloque de vidrio lleva letra clara de día y de noche, sin cambiar a tinta a media pantalla.
- **Bloque de vidrio.**
  - Fondo blanco al 14 % de día y al 8 % de noche, con una línea interior blanca. Radio 24, relleno 20 (16 a menos de 360 de ancho).
  - La frase va en 17/24. La nota va en 13/18: en blanco de día, porque `#DCE3F7` sobre el resplandor quedaba justo, y en `#CFD2DC` de noche.
- **Barra de arriba.**
  - Logo, tema (48×48) y la píldora de idioma: «English» o «Español», borde de 1 px, 17/600, 48 de alto.
  - A menos de 375 de ancho, el nombre baja a 18 px (17 a menos de 340) y la píldora a 15 px. Si no, «Español» quedaba a 0–5 px del sol.
- **«‹ Atrás»** está arriba, debajo de la barra: 17/600, 48 de alto. Toques de 48 en todo.
- **El número.** Plus Jakarta Sans 700, interlineado 1,06, −0,035 em, cifras tabulares. Baja de 2 en 2 hasta que cabe.
- **Carretes.** Cada cifra gira una vuelta completa más su valor y frena (curva cúbica). Duran 0,9 s la primera y 0,15 s más cada una, con tope de 1,8 s («30 h»: 0,9 y 1,05 s; «133,177 h»: de 0,9 a 1,65 s).
- **Puerta.**
  - Vaivén de ±4 px en 6,4 s, solo vertical, sin giro. Nada más se mueve en reposo.
  - El código no la retoca: solo la coloca, la escala y la mueve.
- **Salida al tocar «Entrar».**
  1. La puerta crece hasta 2,8 veces, con el centro del vano quieto.
  2. A la vez, un panel liso del celeste del vano (`#B0C8EE`, leído de la pieza: 176, 200, 238) se abre desde el vano agrandado hasta cubrir la pantalla en 600 ms, con `p²` (arranca suave y acelera).
  3. De 600 a 1000 ms, Hoy aparece fundiéndose sobre el celeste.
  4. A los 2,5 s todo vuelve, de golpe, a la pantalla como estaba antes del toque.
  - Un segundo toque no hace nada: hay una guarda en el código, y además el panel y la capa de Hoy tapan los toques.
  - Con «reducir movimiento», el panel entero se funde en 300 ms, Hoy en 400 ms y la puerta no crece.
- **Hoy** es la captura fija `despues-hoy-440-{dia,noche}.png`, escalada al ancho y pegada arriba. Abajo lleva el fondo de Hoy.

## Las tres opciones

### Dos páginas (`o=dos`)
- **Página 1.** El número a 112 px (96 si la pantalla mide 720 de alto o menos) baja hasta caber. Abajo van el rótulo y la línea del monto, centrados un poco arriba del medio, y «Siguiente» abajo.
  - A 320 el caso largo baja a unos 64 px.
- **Página 2.** Entra deslizándose en 420 ms con una curva suave de ida y vuelta. Lleva la puerta, el bloque y «Entrar».
  - La puerta llega a 197 × 292 px (nítida en 3x); 175 px de ancho a 375×667 y 131 a 320×568.
  - Hay 32 px hasta el bloque (24 si la pantalla es baja).
- «‹ Atrás» en la página 2 vuelve a la 1. En la página 1 no hace nada en la maqueta.

### Una página, dos tiempos (`o=tiempos`)
- **Tiempo 1.** Solo el número (rodando), el rótulo y el monto, centrados en el medio.
- **Tiempo 2.** Empieza al terminar de rodar, más 350 ms.
  - El grupo del número sube a su lugar en 700 ms.
  - La puerta aparece desde 200 ms (sube 16 px y se funde), el bloque desde 350 ms y «Entrar» desde 500 ms. Todo dura 1,1 s.
- Si se toca antes, salta al estado final.
- **Estado final** (como el aprobado):
  - Puerta de 148 × 220 px arriba; 97 px de ancho a 375×667 y 72 a 320×568.
  - Número en 68 (60 si la pantalla mide 720 de alto o menos, 52 si mide 600 o menos), el rótulo, el monto, el bloque y «Entrar».

### Las horas salen de la puerta (`o=puerta`)
- **Estado final.** La puerta llega a 236 × 350 px a 430 y 440 de ancho, y a 218 a 390×844. **Pasa de 197**: en un 3x se ve un poco blanda. Hace falta arte de unos 710 px de ancho.
  - A 360×780 mide 159 px, a 375×667 97 y a 320×568 72.
- **El viaje.**
  - El número aparece de 0 a 250 ms dentro del vano, a 0,2–0,45 de su tamaño, en tinta (se lee sobre el celeste).
  - De 300 a 1250 ms baja a su lugar, debajo de la puerta, creciendo hasta 1 mientras rueda.
  - Del 25 al 60 % del viaje pasa de tinta al color del texto.
  - Después aparecen el rótulo y el monto, luego el bloque y al final «Entrar». Todo termina a los 1,95 s.
- Tocar antes salta al final.
- **Se ve limpio.** No hay saltos y el número no se corta: los carretes muestran cifras a medio girar, como en la app. Ver `capturas/cuadros/puerta-viaje-*.png`.

### Pantallas bajas
**Las tres caben sin deslizar en los seis tamaños**, con el caso largo y en EN. La prueba falla si el medio necesita deslizarse.

El precio está en la puerta: en «Dos tiempos» y en «Las horas salen de la puerta» cede primero. A 375×667 queda en 97 px de ancho y a 320×568 en 72.

## Pruebas (`node medir.js`, Chromium)
**306 de 306**:

| Grupo | Casos | Pasan |
|---|---|---|
| Normales: 5 estados × 6 tamaños × día y noche × ES y EN × normal y largo | 240 | 240 |
| Reducir movimiento: 5 estados × 6 tamaños | 30 | 30 |
| Salida: 3 opciones × 4 tamaños × 2 temas, más 12 con reducir movimiento | 36 | 36 |

Lo que se revisa:
- Sin deslizar, dentro de la pantalla.
- 8 px o más entre cajas vecinas. La puerta cuenta su ancho real y el vaivén de ±4 px.
- Botones de 48 de alto o más.
- Texto sin cortar, Plus Jakarta Sans.
- Contraste leído de la captura: 4,5:1 para el texto y 3:1 para el número.
- Textos iguales al diccionario. Se leen de `idx-nowebp.html`, no de la página.
- El número que se ve en los carretes dice «30 h» o «133,177 h».
- Lo que cada estado muestra y esconde. En el tiempo 1 el grupo está centrado.
- Con «reducir movimiento»: el estado final de una vez, dos capturas iguales y ninguna animación corriendo.
- La salida:
  - el celeste cubre el 99,9 % o más a los 700 ms (sin la capa de Hoy);
  - Hoy se ve a los 1500 ms (la esquina tiene el índigo de Hoy y hay menos de 5 % de celeste);
  - un segundo toque a los 200 ms no cambia el inicio;
  - todo vuelve a los 2600 ms;
  - con «reducir movimiento», la puerta queda a escala 1 en 100, 300, 500 y 700 ms.

Peor contraste: rótulo 5,74, frase 5,29, nota 5,02. Número, monto, «Atrás» e idioma: 7,36.

**Nitidez 3x (dato)**, ancho pintado de la puerta contra 197:

| Opción | 440 | 430 | 390 | 360 | 375×667 | 320 |
|---|---|---|---|---|---|---|
| dos (pág. 2) | 196,8 | 196,8 | 196,8 | 196,8 | 175,2 | 130,7 |
| tiempos | 148,3 | 148,3 | 148,3 | 148,3 | 96,6 | 72 |
| puerta | **235,8** | **235,8** | **218,3** | 159 | 96,6 | 72 |

### Sabotajes (cada uno hace fallar una regla distinta)

| | Qué rompe | Resultado |
|---|---|---|
| `FALLA=1` | monto en una línea y botones de 40 px | 84 de 306 (boton-48 222, texto-cortado 4, dentro 4, sin-deslizar 4, separacion-8 5) |
| `FALLA=2` | nota y número con poco contraste | 36 de 306: los 270 casos con texto fallan (2296 líneas); la salida no mide contraste |
| `FALLA=3` | rótulo con otra palabra y el número que termina en 31 | 90 de 306 (diccionario 264, numero-final 120) |
| `FALLA=4` | el panel se queda en 60 %, el segundo toque reinicia y la puerta crece con reducir movimiento | 270 de 306: los 36 de salida fallan (segundo-toque 36, panel-700 24, vuelve 36, reducido-sin-escala 12) |
| `FALLA=5` | el bloque a 2 px de lo de arriba | 176 de 306 (separacion-8 135) |

`FALLA=4` usa una bandera dentro de la página (`window.__SAB_SALIDA`). No hay otra forma de quitar la guarda desde afuera. En uso normal nunca se pone.

## Defectos que veo
- **La puerta se encoge en pantallas bajas.** En «Dos tiempos» y «Las horas salen de la puerta» queda en 72 px de ancho a 320×568 y en 97 a 375×667. En «Las horas salen de la puerta», la idea (la puerta manda) se pierde ahí: el viaje del número sale de un vano de unos 30 px.
- **El panel de la salida es un rectángulo.** El vano de la pieza es un trapecio leve (la puerta está en perspectiva). En los primeros 150 ms el panel tapa unos px del marco arriba y abajo.
- **La vuelta a los 2,5 s es de golpe.** No tiene fundido.
- **«‹ Atrás» en la página 1** de «Dos páginas» no hace nada: en la app iría a la pregunta anterior.
- **Con `pausa=1`**, tocar «Entrar» no anima (el reloj está congelado). Para verla hay que abrir sin `pausa`.
- **El número en tinta** dentro del vano es un cambio de color que la app no tiene hoy. Lo hice para que se lea sobre el celeste.

## No comprobado
- No comprobado en el iPhone ni en Safari: `clip-path: inset(... round)` animado cada cuadro, `100dvh`, `text-wrap: balance` y la letra variable embebida.
- No grabé video.
- No pasó por el agente `revisor-entrega`.
- Las pruebas las diseñé yo mismo, el mismo que hizo el trabajo.
- Hoy es una imagen fija a 440. En otros tamaños es la misma imagen escalada al ancho, no la pantalla real.
