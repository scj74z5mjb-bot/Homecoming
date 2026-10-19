# Para App: la bienvenida con la calle (v7.72) y las cajitas en tarjeta (10A)

Diseño, 17 oct. Pedido de la directora (relay de las 20:37Z): «dejar listo lo que App va a necesitar para la v7.72 (la bienvenida con la calle, nubes y yigüirros, la 1A) y para las cajitas en tarjeta de papel con borde (10A), medido también a 440×956».
Medido en Chromium y en WebKit de Linux. Nada está comprobado en un iPhone, en Safari de iOS ni en el visor de claude.ai.

## Lo que decidió Wilmer (DECISIONES.md, filas TANDA-17 y CIELO-TEL)
- **1A:** la beta abre con la calle. **2A:** de noche, las luces del dibujo se encienden al entrar, solo en ventanas y puerta, y el código no pinta nada. **3A:** porche con dos columnas, sin mecedora. **4A:** verde solo en las plantas. **5A:** el zaguate echado en las gradas, que respira.
- **6B:** nubes y pájaros. **7A:** cámara acercada 10 % y deslizándose de lado. La opción que eligió la escribió Diseño y decía «Corta un poco más los techos» (`tanda/index.html`, línea 153); no son palabras de Wilmer.
- **8B:** el título con desenfoque se prueba en su iPhone. Eso va aparte y no está en este paquete.
- **10A:** las cajitas dentro de una tarjeta van en papel con borde, como en la Q (spec 8e, último punto).
- **«Cielo si cabe»** (17 oct, 18:44:54Z): «En pantallas altas (como iPhone 13, 390 × 844) la bienvenida muestra la calle entera, con cielo, cables, nubes y yigüirros en el cable. En pantallas bajas (iPhone SE, 375 × 667) queda como la Q: de los techos para abajo, con el yigüirro en el techo, la acera y volando cerca; los botones no bajan. El corte entre "alta" y "baja" lo mide App en el spec.» **Ojo: con las alturas calculadas (no medidas en un iPhone), el iPhone 13 instalado no muestra cielo, y el SE con movimiento no lleva el yigüirro del techo sino el del antepecho** (secciones 6 y 8).

## 1 · Punto de partida: la v7.63 no tiene la calle
`proto/v763:app/index.html` no tiene nada de `onb-barrio`. La bienvenida con la calle vive en la maqueta Q, que se arma desde git: `docs/investigacion/2026-10-13/Q/index.html.patch` y `Q/pub/armar_pub.py` dan la Q publicable `593c911a`. La v7.72 es portar eso más lo de este paquete.
- **`codigo-q-con-cielo.txt`:** el código ya junto, sacado de la Q con cielo en su versión «techo» (`ARRIBA=techo`; sección 4), ya con lo que pidió Wilmer al verla (VIVA-17, secciones 5b y 5c): `fc649292` con la línea WEBP, `57433990` sin ella (19 oct en la noche: la calle con el hueco, el carro inclinado, la cámara quieta y una vez por minuto). Con el carro grande en el charco grande, `b180117d`. Antes de VIVA-17 era `549d8ee1`; con el vuelo, las nubes y la línea pero sin la colita, `abcf9cb8`; con la colita y sin el carro, `cb55f63f`; con el carro chico en el hueco nuevo (lo que Wil vio el 19 oct y pidió cambiar), `b153c8db`. Es la que va a la app. Lo arma `extraer_codigo.py`, que corta por marcas. Trae el CSS, `renderOnb` y `bzPon`, `bzVisto`, `bzOlvida`, `bzMide` y `bzArranca`, y dice dónde más la tocan (`renderWiz` y `case 'reset'`). Las líneas se cuentan sin la línea `const WEBP=`. Lo de la v7.72 lleva la marca «v7.72».
- **`cielo_q.py`:** lo que esta versión agrega encima de la Q. Son ediciones exactas: el script sale con error si un texto no aparece las veces que espera.
- **No se portan:** `.bz-brillo`, `.bz-ventanas`, `bzCalor` y la parte de `.bz-brillo` de reducir movimiento. Eran las luces y las estrellas que pintaba el código, y ya no hay imágenes con esas clases.
- **Ojo:** el comentario de la Q que abre el CSS dice «la noche del barrio NO está aprobada… el brillo lo pinta el código». Con 2A eso ya no vale.

## 2 · Archivos (`stk/`, 38 archivos, 837 KB)
Los arma `capas.py`, que integra el arte de Weave: recorta, enmascara y escala, y no dibuja (regla 8). Se puede volver a correr y da los mismos archivos. Lo que se coloca va en % de la escena (`piezas-app.json`), así sirve a cualquier tamaño.

| Capa | Archivo | Qué es |
|---|---|---|
| frente | `barrio-frente-{dia,noche}.webp` (1400 × 264) | La escena con el cielo transparente. Usa la misma máscara del cielo que la maqueta de bienvenidas y lleva solo el 25 % de arriba, hasta donde bajan las nubes. Va delante de las nubes, así las nubes pasan detrás de cables, postes y techos. |
| luces (2A) | `barrio-luces-noche.webp` (1031 × 667) | La noche con luces de Weave (15 oct), solo donde cambia: las tres ventanas y la puerta. Lleva también el halo que esa luz echa en la pared (y en los bajantes que toca) y su luz en las gradas y la acera. Va en left 1,571 %, top 19,234 % y width 73,643 %. Calza sin corrimiento y sin costuras (lo midió la revisión). |
| estrellas | `barrio-estrellas-{a,b}.webp` | Las estrellas de la noche con luces, en los mismos 11 sitios que las capas de la Q. Solo trae los píxeles que brillan más que el cielo, así no hay halo. Reemplazan las que pintaba el código. |
| nubes | `barrio-nube-{dia,noche}-{1,2,4,5}.png` | Cuatro nubes. Las de día son nuevas (VIVA-17): más esponjosas y de línea más clara. Las de noche, las mismas de la maqueta de bienvenidas. |
| colita (VIVA-17) | `barrio-cola-{dia,noche}.png` | La cola de la perrita, que Weave dibujó sobre la misma escena de día y de noche. Va encima del perro y gira sobre donde sale del cuerpo (`transform-origin` en `piezas-app.json`, `cola`). |
| calle (VIVA-17, 19 oct) | `barrio-calle-{dia,noche}.png` (1400 de ancho: 501 × 93) | La calle sin el charco grande y con el hueco de antes, más adelante (x 1650 de 2400). De noche, con la luna reflejada en el agua del hueco. Va encima del fondo (`bz-parche`, en `piezas-app.json`, `capas.calle`) y lleva ya el desvanecido de abajo de la Q. PNG sin pérdida: el labio del carro sale del mismo compuesto y así calza. |
| carro (VIVA-17) | `barrio-carro-{labio,pozo,cuerpo,rueda-del,rueda-tras,salpica-1..4}.png` (274 KB) | El carro que cae en el hueco (19 oct: el hueco de antes, en el parche de la calle; antes, el charco grande), solo de día. `pozo`: el relleno oscuro de los arcos; `cuerpo`: la carrocería; las ruedas van entre los dos. `salpica-1..4`: los 4 cuadros de la salpicada. `labio`: un pedazo del mismo fondo que pinta la Q (`escena-dia.webp` de 1400, en sus píxeles enteros), desde 2 px debajo del piso, solo donde baja la llanta (x 1650 a 2010 de 2400); lleva ya mezclado el desvanecido de abajo de `.bz-fondo` (`mask-image` desde el 88 %) sobre el color de `.bz-escena` de día, rgb(199, 223, 247). Va delante de las ruedas para que se hundan en el agua, y se ve solo mientras alguna llanta baja (`bzLabio`). **Si App cambia el color de `.bz-escena`, la máscara de `.bz-fondo` o el fondo, hay que rehacer el labio** (`capas.py`, `mascara=`): si no, al pasar el carro se ve un rectángulo sobre el charco. Todo en `piezas-app.json`, `carro`; `carro.zona` dice dónde baja la llanta. |
| yigüirros | `barrio-yig-*.png` | Dos en el cable de día y dos de noche, uno en el techo, uno en el antepecho, uno en la acera, y el que vuela en 7 cuadros (`barrio-yig-aleteo-{1..7}.png`; reemplazan a `barrio-yig-vuelo-{1..4}.png`, que ya no se usan). Los de día llevan la línea más suave (VIVA-17); los de noche no cambian. |

- Las piezas van al tamaño justo: 1,25 px de imagen por px del mundo de 1600. Eso alcanza para 3× en la escena más ancha (643 px de CSS, con `--bz-vis` hasta 560).
- **Salen de la Q:** `barrio-ventanas-brillo.png` y `barrio-estrellas-{a,b}.png` (95 KB).
- **Se quedan de la Q:** `barrio-escena-{dia,noche}.webp` y `barrio-perro-{dia,noche}.png`.
- Una de las estrellas cambia de forma al titilar: en la noche de antes tiene cinco puntas y en la de luces, cuatro. Viene del arte.

## 3 · Orden de las capas (dentro de `.bz-camara`, una `.bz-capa` por modo)
- **Día:** escena → nubes → frente → perro → colita → yigüirros posados → el que vuela → carro (pozo, rueda de atrás, rueda de adelante, carrocería) → salpicadas → labio.
- **Noche:** escena → estrellas → nubes → frente → luces → perro → yigüirros del cable.
- **De noche no vuela ninguno** y, sin cielo, no hay yigüirros (como en la maqueta).

## 4 · «Cielo si cabe»: la regla que propongo para el spec
- La Q ya decide el alto de la escena: `E = min(480, max(180, alto visible − texto))`. La cámara mide `C = max(E, ancho × 1045/1400)` y va pegada abajo, así que lo que se recorta es el cielo.
- **f** es la parte de arriba de la escena que no se ve:
  - **sin acercar:** f = (C − E) / C;
  - **con el acercamiento de 7A** (la Q lo pone con `bz-kb`, cuando la escena casi no tiene para dónde deslizarse; origen abajo a la izquierda): f = 1 − E / (1,1 C).
- **Grupos** (`BZU` en el código; los umbrales salen de las piezas, con 1 % de margen):
  - **Con cielo**, si f ≤ 0,0829: nubes, yigüirros en el cable y el que vuela alto. Lo más alto de los yigüirros del cable está al 9,29 % del alto de la escena.
  - **Techo**, si f ≤ 0,3607: el del techo (su cabeza está al 37,07 %), el de la acera y el que vuela bajo.
  - **Antepecho**, con más recorte: el del antepecho de la ventana de la derecha (57,4 %) en vez del del techo, más el de la acera y el que vuela bajo.
  - **Este grupo es nuevo de este paquete y Wilmer no lo vio.** La opción «Cielo si cabe» que eligió Wilmer (texto de Diseño, no palabras suyas) dice que el SE queda «con el yigüirro en el techo». El 17 oct a las 22:19Z él dijo «me gusta que cielo solo si cabe». Con el acercamiento de 7A, a 375 × 667 el techo queda cortado (f 0,415) y sale el del antepecho. Con reducir movimiento sí sale el del techo, pero por 1 px: f = (279,91 − 180) / 279,91 = 0,3569 contra el umbral 0,3607; con 1 px más de cabecera pasa a antepecho. Wilmer sí vio en la tanda que en el SE «acercarla corta un poco más» (`tanda/index.html`, línea 151); lo nuevo para él es que el yigüirro del techo se cambie por el del antepecho. **Arreglado con la versión «techo»** (sección 4): ahí el SE con movimiento sale en techo, con el yigüirro del techo, como decía la opción.
- **Además, cada yigüirro sin cielo sale solo si cabe entero** (`data-t` y `data-b` en fracción de la escena, clase `bz-no-cabe`).
  - Hace falta en pantallas muy bajas y con el teléfono acostado. A 430 × 660 no sale el que vuela bajo; a 844 × 390 solo queda el de la acera.
  - En la versión anterior, ahí se cortaban (lo halló la revisión).
- **`bz-arriba`: decide Wilmer.** Toca lo que aprobó en 7A (la opción decía «Corta un poco más los techos»).
  - **Qué hace (modo 1; el modo «techo» se explica abajo):** cuando la Q acerca la cámara y, acercando desde arriba, el cielo cabe ((C − E) / (1,1 C) ≤ 0,0829), el acercamiento recorta abajo y no arriba. Abajo está la calle, que ya se funde (máscara del 88 %), y el perro sigue entero.
  - Es `transform-origin: 0 0`, clase `bz-arriba`. Con eso f = (C − E) / (1,1 C) y se ve hasta el 90,9 % de abajo.
  - **Por qué importa:** en el 17 Pro Max instalado (unos 440 × 860, calculado y no medido en su iPhone) la escena cabe entera. Con `bz-arriba` sale el cielo; sin él, el acercamiento se lo come (f = 0,091) y queda techo. Lo mismo a 440 × 830.
  - **Quitarlo** no es borrar una línea: el JS también lo usa. `ARRIBA=0 python3 -I cielo_q.py …` arma la versión sin él, con el CSS y el JS juntos (`BZU.a=0`). Las dos versiones pasan `medir.py` en Chromium. En WebKit, la versión sin `bz-arriba` da las mismas 12 fallas de «scroll de lado» que la otra (`salidas/medir-sinarriba-webkit.txt`).
- **Versión «techo» (`ARRIBA=techo`, `BZU.a=2`): la que recomiendo para la app.** `bz-arriba` se pone también cuando, recortando abajo, sale un grupo mejor que recortando arriba: cielo antes que techo, techo antes que antepecho. Así el SE con movimiento queda con el yigüirro del techo (f 0,325 con `bz-arriba`; sin eso, 0,415 y antepecho), como dice «Cielo si cabe».
  - Con `BZU.a=2`: `bzG=x=>x<=BZU.c?0:x<=BZU.t?1:2` y `cieloArriba=!!BZU.a&&zoom&&bzG((C-E)/(1.1*C))<bzG(1-E/(1.1*C))`.
  - Cambia también 390 × 664 con movimiento (de antepecho a techo). Lo demás queda igual que con `bz-arriba` (`salidas/medir-techo.txt`).
  - `medir.py` hace la misma cuenta por su lado: 0 fallas en Chromium. En WebKit, las mismas 12 fallas de «scroll de lado» de la cabecera de la Q y nada más (`salidas/medir-techo-webkit.txt`).
  - **Ojo, posible salto (no medido, no comprobado en Safari de iOS):** con `a:2`, `bz-arriba` se prende o se apaga cerca de los altos del SE y de Safari con barras. Si la barra de Safari cambia el alto, la cámara salta unos 0,1 C (~28 px en el SE), porque `transform-origin` no tiene transición. App lo tiene que mirar en el iPhone. Con la condición vieja puesta en esa copia (`7b3bbcc6`) da 4 fallas, en el SE y a 390 × 664 con movimiento (`salidas/medir-techo-mal.txt`).
  - Las copias `a61c0326` y `55c554e7` salen iguales byte por byte con el `cielo_q.py` nuevo.
  - **Si Wilmer dice que no a `bz-arriba`,** el SE vuelve a antepecho: entonces sí hay que preguntarle (sección 8).
- Se calcula en `bzMide`, que ya corre al abrir y con cada cambio de tamaño. El grupo cambia solo con `display`: no hay salto ni texto nuevo.

## 5 · Movimiento (solo se animan transform y opacity)
- **Cámara (19 oct):** quieta, al centro (sin `bzDeriva` ni `bzKB`; con el acercamiento de 1,1 quieto donde aplica). Ver 5c.
- **Nubes:** se mecen ±90 px del mundo de 1600 (±30 hasta el 19 oct), en 76, 94, 112 y 130 s la vuelta completa. Arrancan en su sitio cuando entra `bz-fin`, sin salto.
- **El que vuela:**
  - (Hasta el 19 oct; lo de ahora, en 5c.) Aletea en 7 cuadros, 50 ms cada uno, en este orden: 1-2-3-4-5-6 dos veces y luego el 7 (alas cerradas) ocho veces. La vuelta dura 1 s (`step-end`, una animación `bzF1`…`bzF7` por cuadro). Los cuadros vienen alineados en el pico.
  - La ráfaga sube un poco y la pausa baja (`bzOla`, en `.bz-ave`): sube 12 % del ancho del vuelo hasta el 60 % de la vuelta (el primer paso de alas cerradas) y vuelve. `.bz-ave` lleva `aspect-ratio:1`, así el % de `translateY` se mide sobre el ancho.
  - Cruza de −7,5 % a 107,5 % del ancho en 9 s, cada 16 s, en un arco que sube 2,8 % (alto) o 3,3 % (bajo) del alto de la escena.
  - Arranca 1,5 s después de `bz-fin`, entrando por la izquierda; antes aparecía en medio de la escena.
  - Es `translate` en % de una caja del tamaño de la escena. No usa `left` ni `top`, ni `requestAnimationFrame`.
- **La colita (VIVA-17):** gira sobre su raíz con `bzCola`, 11 s la vuelta, 3 s de espera después de `bz-fin`. Quieta el 74 % de la vuelta; después sube hasta −16° en 1 s, se queda un momento, baja y se asienta con un rebote de 1° (los pasos están en `piezas-app.json`, `cola.giro`). Siempre igual: el CSS no sortea. Con reducir movimiento, quieta en su sitio (la regla propia sobra en la Q, que ya tiene `*{animation:none!important}`; queda por si la app no la tiene).
- **El carro (VIVA-17):** (hasta el 19 oct; lo de ahora, en 5c) cruza cada 25 s, 4 s después de `bz-fin`, en 6,7 s, solo de día. El labio tiene su propia animación de 25 s (`bzLabio`, solo opacity): de 0 a 1 en 0,1 s, 0,15 s antes de que la llanta de adelante empiece a bajar, y de vuelta a 0 0,15 s después de que la de atrás sale; el resto del ciclo no está. Mide 30 % del ancho de la escena (720 px de 2400: unos 3,3 m con la puerta y el perro de regla, unos 2,7 m con la bici, que está dibujada más grande). Cuatro animaciones de 25 s con los mismos tiempos: `bzCarro` (avanza), `bzCarroC` (la carrocería baja, rebota y cabecea sobre el punto del piso entre las ruedas), `bzRuedaD` y `bzRuedaT` (cada rueda baja en el charco, en x 1720 a 1940 de 2400, y gira según lo que avanza). Los fotogramas salen de una simulación (`../viva-wil/carro_anim.py`): 20 por segundo en la calle lisa y 60 por segundo cerca de cada caída. Con cada caída, 4 cuadros de salpicada de 90 ms (`bzSal11`…`bzSal24`, solo opacity). Antes de pasar y al terminar, el carro está fuera de la escena. Con reducir movimiento no se muestra (regla propia: `.bz-carro,.bz-salpica{display:none!important}`); el charco es de la escena y queda siempre.
- **Luces (2A):** se encienden una sola vez, la primera vez que se abre la bienvenida en la sesión (clase `bz-prende`, junto con la entrada de la Q).
  - El fundido arranca cuando la escena ya está lista (`.bz-prende.bz-listo`): 0,9 s de espera y 1,2 s de 0 a 1.
  - Si las capas tardan en llegar, las luces esperan apagadas. En la versión anterior la escena aparecía con las luces ya prendidas.
  - Si se vuelve a la bienvenida en la misma sesión, o se toca el tema, ya están prendidas. Si la bienvenida se abre de día, el fundido corre igual pero no se ve.
- **Estrellas:** titilan como en la Q (`bzTitila`, 5 y 7,3 s), con píxeles del arte.
- **Reducir movimiento:** todo quieto.
  - Las luces están prendidas desde el principio.
  - El que vuela alto queda a mitad de pasada (43 %), en el cuadro 1.
  - El que vuela bajo no sale.
  - La cámara no se acerca, así que f se calcula sin acercar.

## 5b · Lo que cambió con VIVA-17 (Wilmer, 17 oct, 22:19:27Z, hilo Diseño)
- Sus palabras: «quiero es que sea un volado más natural. Es que se ve como muy clap, clap, clap, clap… agregarle más cuadros y se vea más fluido»; «si quiero suavizar un poco las líneas de los pájaros, de noche se ve precioso»; «de día sí podrían ser las nubes un poquito más, menos marcadas… más esponjositas. De noche se ven perfectas».
- **Vuelo:** 7 cuadros de Weave, todos ediciones del mismo lienzo, así el cuerpo no se mueve entre cuadros (los picos quedan a menos de 5 px). El ritmo de ráfaga y pausa sale de cómo vuelan los zorzales (`../viva-wil/NOTAS.md`, con fuentes). El cuerpo mide lo mismo que en el cuadro 1 de antes.
- **Nubes de día:** nuevas de Weave, las mismas cinco formas, casi del mismo tamaño y en el mismo sitio. `NUBES=viejas` en `capas.py` deja las de antes.
- **Línea de los yigüirros de día:** `../viva-wil/linea_suave.py` cambia de color la tinta del arte (#252B3A) hacia un café oliva oscuro, más cuanto más tinta es. No dibuja ni mueve nada; la transparencia queda igual. `LINEA=vieja` la deja como estaba. `../viva-wil/chk_linea.py` lo comprueba contra la versión de antes: de día la línea se aclara y de noche los píxeles son los mismos (`../viva-wil/salidas/linea-suave.txt`, 26 piezas, 0 fallas; al revés, 22 fallas en `linea-suave-mal.txt`).
- `VUELO=viejo NUBES=viejas LINEA=vieja` en `capas.py` da los mismos `stk/` de antes de VIVA-17 (commit cf844b2). Su `piezas-app.json` solo suma `"ola": 0` y una frase en la nota, y con él `cielo_q.py` da las mismas copias byte por byte (`a61c0326`, `55c554e7`, `549d8ee1`).
- **Colita:** su juego (`jogolandro-pinolillo`, `src/limon/titere.ts` y `main.ts`) mueve la cola como una pieza aparte que gira en su pivote con un resorte. Aquí es igual, pero con pasos fijos en CSS y no con un resorte en JS. Weave la dibujó sobre la escena entera, de día y de noche (la de noche con la de día de referencia, para que sea la misma cola). `../viva-wil/cola_pieza.py` la saca por diferencia con la escena, fuera de la perrita, y le ajusta el color al pelo de la perrita original (la edición sale un poco más clara). `COLA=no` en `capas.py` la quita. Con `COLA=no CARRO=no`, el `piezas-app.json` sale igual al de antes de la colita (0f0eaa4), byte por byte; con `COLA=no` solo, el carro sigue.
  - Ojo, de cerca: entre la cadera y la raíz de la cola queda una rayita clara de 1 px de 2400 (el borde del escalón). A tamaño de teléfono no la vi; no comprobado en un iPhone.
- **Carro:** su pedido: «¿Qué pasó con el carro?… Aquel imitación de Toyota Tercel… que se iba en el hueco. Que eso sí, hay que crear muchos cuadros… para que sea natural». Es un carro genérico tipo Tercel, sin marca (Wilmer, antes: «lo del tercel podés hacerlo más genérico»). Primero Weave hizo un hueco con agua al centro de la calle, porque el charco grande queda en parte fuera de la pantalla en su Pro Max, y el carro medía 460 px. Wilmer, 19 oct, al verlo: «ese carro es sumamente pequeño, no es tamaño proporcional a las casas, perro, calle, nada. Y pasa encima de un hueco nuevo al que ya estaba. Podemos usar el que ya está…? Para tomarlo en cuenta para la vista de noche por que la luna se refleja en el». Ahora mide 720 px y cae en el tercio izquierdo del charco que ya estaba (x 1830), que sí se ve en el Pro Max (muestra hasta 2016 de 2400) y en los otros tamaños (hasta 2182). `CHARCO=nuevo LARGO=460` en `capas.py` rehace lo de antes: las imágenes salen iguales byte por byte a las del commit 5b551a1, y `piezas-app.json` solo agrega `carro.zona` (comprobado el 19 oct). Cómo se armó y por qué: `../viva-wil/NOTAS.md`, sección del carro. `CARRO=no` en `capas.py` lo quita (el `piezas-app.json` sale igual al de antes del carro, byte por byte).
- No cambian: la cuenta de f, los grupos, los umbrales, las luces y las estrellas. De noche cambia solo la colita.

## 5c · Lo que cambió el 19 oct en la noche (Wilmer, hilo Diseño)
- Sus palabras: «cambialo que vaya de izq a derecha, mové el hueco más adelante. que el carro vaya en sentido de la calle, ahorita está pasando en línea recta… el pájaro se ve como que flota, agrega más cuadros. más movimiento natural» (21:34Z); «que el pájaro, solo pase cada minuto, no a cada rato, al igual que el carro» (21:35Z); «quitemos ese hueco grande y usemos el hueco que habías creado antes, se ve más natural» (21:36Z); «es mejor que se deje de mover las casas y lo que se vaya moviendo sea el cielo» (21:37Z); «en ese hueco nuevo también quiero ver la luna reflejada» (21:37Z).
- **La calle (`../viva-wil/calle_hueco.py`):** el charco grande se tapa con la calle lisa de la misma escena, copiada de 700 px más a la izquierda y 48 más abajo (a lo largo de la calle). El hueco es el que Weave dibujó el 17 oct (`hueco-escena-1.png`), recortado por diferencia y movido de x 1356 a 1650, y 20 px más arriba para seguir la calle. De noche, cada color del hueco toma el que ese color tenía de noche en el charco grande (los dos fondos calzan píxel por píxel), y la luna es la del charco grande de noche, recortada, al 80 % y puesta en el agua del hueco. Todo es recortar, mover, escalar y cambiar de color arte de Weave: el código no dibuja (regla 8). No gasté créditos en esto.
- **El carro:** sigue de izquierda a derecha. Sube con la calle (3,9°: la raya del cordón, y = 1566,6 − 0,0681·x en la escena de 2400) y va inclinado igual: `bzCarro` lleva `translate(x %, y %) rotate(−3,896°)` sobre el punto del piso entre las ruedas. Cae en el hueco nuevo; las llantas apoyan 7 px debajo del centro del agua, como antes en ese hueco. El labio es el fondo con el parche puesto, y su borde de arriba sigue la misma línea inclinada (transparente arriba). Pasa una vez por minuto (`CICLO=60`; la primera vez sigue a los 4 s), en 6,7 s.
- **El que vuela:** cruza en 4,5 s (antes 9: a esa velocidad parecía que flotaba) y pasa una vez por minuto (primera vez a los 1,5 s, como antes). Vuela a saltos, como un zorzal: tres aletazos seguidos y 200 ms de alas cerradas; sube al aletear y baja un poco con las alas cerradas (ola 10 % del ancho del vuelo). Cada aletazo dura 240 ms (antes 300): con los 6 cuadros de ahora, 40 ms cada uno. Si llegan los 6 cuadros intermedios de Weave (esperan el sí de Wilmer, 21 créditos), `capas.py` los toma solos de `/mnt/project-files/diseno/weave-19oct-vuelo/recortes/` y el aletazo pasa a 12 cuadros de 20 ms.
- **La cámara:** quieta y al centro, donde ya la dejaba reducir movimiento: `.bz-camara{transform:translateX(calc((var(--bz-vis) - var(--bz-ancho))/2))}`; con el acercamiento de 7A, `translateX(calc(var(--bz-kbx) / 2)) scale(1.1)`, también al centro. `CAMARA=mueve` en `cielo_q.py` deja la de antes. Lo que se mueve: las nubes (±90 px del mundo, antes ±30), los yigüirros, la colita y el carro.
- **Ojo:** a 375 × 667, 360 × 780 y 320 × 568 la Q no muestra el cielo con nubes (se ve el grupo del techo o del antepecho), así que ahí, con la cámara quieta, del cielo solo se mueve el que vuela bajo. En el Pro Max de Wilmer las nubes sí se ven.
- `CHARCO=escena CICLO=25 DERIVA=30 CAMARA=mueve VUELO=7 PASADA=9` no rehace exactamente lo de antes del 19 oct: el ritmo del aleteo nuevo (3 aletazos, 40 ms) no tiene interruptor. Lo de antes está en el commit c723ca4.

## 6 · Medido (`medir.py`; salidas en `salidas/`, con el md5 de cada copia en `salidas/md5.txt`)
- **19 oct en la noche (qc6, `fc649292`, `ARRIBA=techo` como qc5: la calle con el hueco, el carro inclinado, la cámara quieta y los ciclos de 60 s):**
  - `chk_carro.py`: 0 fallas en Chromium y en WebKit (`carro.txt`, `carro-webkit.txt`). Con la calle inclinada mide además que carguen los dos parches, que el carro gire −3,896° como la calle (−3,896 medido), que un minuto después vuelva a pasar y a los 25 s no; la línea del piso de todas las medidas sube con la calle. Las ruedas tocan esa línea a 1 px de pantalla o menos (0,62 a 0,97); la de adelante se hunde 27,7 a 27,8 px de la escena en Chromium y 26,9 a 29,4 en WebKit (pide 21).
  - Las copias rotas de `romper_carro.py` (desde qc6) fallan: `recta` (el carro en línea recta, como antes) 5 casos, por el giro y porque las ruedas se despegan hasta 21 px de la calle; `sinparche` (sin la calle nueva) 5; `cada25` (cada 25 s) 5; `mal` 10, `rev` 5, `rev2` 5, `rev3` 5 (`carro-recta.txt`, `carro-sinparche.txt`, `carro-cada25.txt`, `carro-mal*.txt`; solo Chromium).
  - `chk_cielo.py` (nuevo): 0 fallas en Chromium y en WebKit (`cielo.txt`, `cielo-webkit.txt`): la cámara con el mismo transform a los 0, 10, 35 y 70 s y al centro; las nubes van y vienen 82 a 90 px del mundo (donde se ven); el que vuela está a mitad de pasada, no a los 30 s, sí un minuto después, cruza en 4,5 s y cada cuadro dura 40 ms. Con qc5 (lo de antes) falla en los 10 casos (`cielo-viejo.txt`).
  - `medir.py`: 0 fallas en Chromium; en WebKit las mismas 12 de antes, todas «scroll de lado» de la cabecera a 320 (`medir-calle.txt`, `medir-calle-webkit.txt`). `chk_cola.py`: 0 y 0 (`cola-qc6*.txt`).
  - `labio_residuo.py`: el labio puesto a la fuerza con el carro fuera se aparta de 2,5 a 5,8 de promedio (`labio-residuo.txt`): son bordes de la tinta del hueco escalados un poco distinto. A 375, ampliado, se ve igual que sin labio; solo está puesto los 2 s de la caída. No comprobado en el iPhone.
  - Mientras pasa el carro, el labio se aparta del fondo 2,6 a 6,0 de promedio en Chromium y 1,1 a 3,1 en WebKit (tope 8); al principio, con el parche en WebP, daba 12 a 16 y fallaba: por eso el parche va en PNG sin pérdida.
14 tamaños × día y noche × con y sin reducir movimiento: 56 casos, más una carga lenta.
- **Qué mide:**
  - sin scroll de lado, sin errores, todas las imágenes cargan, y ninguna capa pintada por el código;
  - el grupo, `bz-arriba` y f son los de la cuenta, hecha en la prueba con los umbrales de `piezas-app.json` y el E y el C que pone la página;
  - ningún yigüirro visible, ni el perro, se corta arriba o abajo (el que vuela se recorre entero, cada 200 ms), y de cada nube se ve al menos la mitad;
  - nada salta cuando arranca el movimiento;
  - las luces apagadas a 0,5 s y prendidas a 2,6 s, y prendidas desde el principio con reducir movimiento;
  - con la escena de noche demorada 2,5 s en un servidor local, las luces están apagadas cuando aparece la escena;
  - «Empezar» entero.
- **Resultados:**
  - Con `bz-arriba` (`a61c0326`): 0 fallas en Chromium.
  - Sin `bz-arriba` (`55c554e7`): 0 fallas.
  - En WebKit de Linux: 12 fallas, todas «scroll de lado» a 320, 360 y 375 de ancho, con movimiento y con reducir movimiento, de día y de noche. Es la cabecera de la Q: lo que se sale es `DIV.icons` (324 > 320, 378 > 360, 378 > 375). `ancho_webkit.py` da exactamente lo mismo con la Q `593c911a` sin tocar y con la Q con cielo (`salidas/ancho-webkit-q-sin-tocar.txt` y `ancho-webkit-qc.txt`), así que no viene de este paquete. App lo tiene que revisar en la cabecera de la app. **Ojo, cambia la cuenta:** en WebKit la cabecera también es más alta. A 360 × 740 da E 196 y f 0,337 (Chromium: E 236, f 0,202): sigue en techo, pero a unos 6 px de pasar a antepecho. Si en el iPhone la cabecera se parte igual, el grupo puede cambiar. No comprobado en Safari de iOS.
  - Con VIVA-17 (`abcf9cb8`, `ARRIBA=techo`): 0 fallas en Chromium (`salidas/medir-vuelo-nuevo.txt`); en WebKit, las mismas 12 de la cabecera y nada más (`medir-vuelo-nuevo-webkit.txt`).
  - Con la colita (`cb55f63f`): igual, 0 en Chromium y las mismas 12 de la cabecera en WebKit (`medir-cola.txt`, `medir-cola-webkit.txt`).
  - Con el carro grande en el charco y el labio arreglado (`b180117d`, qc5): igual, 0 en Chromium y las mismas 12 de la cabecera en WebKit, con los mismos anchos (`medir-carro.txt`, `medir-carro-webkit.txt`). La colita sigue en 0 fallas en los dos motores (`cola-qc5.txt`, `cola-qc5-webkit.txt`).
  - `chk_carro.py` (el carro, a 440 × 956, 390 × 844, 375 × 667, 360 × 780 y 320 × 568, día y noche, con y sin reducir movimiento): 0 fallas en Chromium y en WebKit (`carro.txt`, `carro-webkit.txt`, qc5; a 3 píxeles por px, como el iPhone). Mide:
    - que carguen las 13 imágenes, que la zona del charco donde baja la llanta y la línea del piso caigan enteras en la pantalla, y que no haya pieza de hueco;
    - que el carro mida de 27 % a 33 % del ancho de la escena (da 30 %; el chico de antes, 19 %, falla: `carro-chico.txt`);
    - que el carro empiece y termine fuera;
    - que las ruedas toquen el piso en la calle lisa: se separan 0,09 px como mucho en Chromium y 0,21 px en WebKit; falla con más de 2;
    - que la rueda de adelante se hunda sobre la zona: de 27,8 a 27,9 px de la escena de 2400 en los dos motores; falla con menos de 21 (tres cuartos de los 28 de `carro.zona.hondo_px`);
    - que se vean la salpicada y el labio, y que el labio vaya después del carro en la página, cubra la zona de lado a lado y empiece justo debajo del piso;
    - que, mientras pasa el carro, el labio sea el fondo: en el primer momento en que está entero (3,75 s, antes de que baje la llanta), la captura con el labio y sin él se aparta 8 o menos de promedio y ninguna fila pasa de 60. Da de 0,42 a 1,48 de promedio, salvo Chromium a 360 y 320 (4,09 y 5,71). Es un tope grueso: atrapa un labio de otro color (la segunda REV-U le puso un rectángulo rojo y la prueba de antes pasaba; ahora falla en los cinco tamaños, de 60 a 203: `carro-labio-rojo.txt`, misma página con otro `barrio-carro-labio.png`), no la línea fina de abajo. Tampoco atrapa la costura de la primera REV-U: un labio cortado de la escena de 2400 sin el desvanecido da de 5 a 7 y pasa a 440, 390 y 375 en Chromium y en los cinco tamaños en WebKit (lo armó la tercera REV-U). Esa costura la atrapa solo la medida en reposo, si el labio queda puesto; si alguien rehace el labio sin `fondo=` ni `mascara=`, ninguna prueba lo ve: hay que correr `labio_residuo.py` y comparar con `salidas/labio-residuo.txt`;
    - que el labio no esté puesto en reposo: con el carro fuera, la captura con el labio y sin él se aparta 1 o menos de promedio y ninguna fila pasa de 3. Da 0,00 (no está). Se agregó el 19 oct: la REV-U halló una costura fija sobre el charco en qc4 (el labio salía de la escena de 2400, siempre puesto, y la Q pinta un webp de 1400 que se desvanece abajo); la prueba de antes no la veía. Con qc4 falla en los cinco tamaños, de 5,8 a 9,6 (`carro-costura.txt`). Puesto a la fuerza con el carro fuera, el labio nuevo se aparta de 0,4 a 1,5 de promedio, y en Chromium a 360 y 320 de 4,0 a 5,7, con una línea en el borde de abajo del charco (el navegador escala distinto el pedazo y el fondo; `labio_residuo.py` sobre `b180117d`, `salidas/labio-residuo.txt`): eso solo se ve los 2 s en que el labio está puesto (de 3,66 a 5,66 s de la pasada), al lado de la llanta; a 320 el borde de abajo del charco sube cerca de 1 px y queda un escalón en el borde derecho del labio (lo vio la segunda REV-U cuadro a cuadro). A 440 casi no se nota. No comprobado en el iPhone;
    - que las ruedas giren según lo que avanzan: se apartan 0,017 rad como mucho en Chromium y 0,021 en WebKit; falla con más de 0,15;
    - que la carrocería siga los fotogramas en los 1,4 s después del golpe, cada 0,05 s: su translateY (en % de su caja, sin el zoom de la escena) y su cabeceo se apartan como mucho 0,045 % y 0,00° en los dos motores; falla con más de un cuarto de lo más grande que traen (1,29 % y 1,04°). Compara el CSS con la misma simulación de la que salen los fotogramas, así que un fotograma mal calculado no lo ve;
    - de noche, que no se vea; con reducir movimiento, que no se muestre.
  - Las copias rotas las arma `romper_carro.py` desde qc5 (md5 en `salidas/md5.txt`; estas salidas, y `carro.txt` y `carro-webkit.txt` de qc5, se reemplazaron el 19 oct en la noche por las de qc6: las de qc5 están en git, commit c723ca4); corrieron en Chromium y en WebKit (`*-webkit.txt`), con el mismo resultado:
    - `mal`: el labio al 85 % (no tapa la zona), el carro 1 % más arriba y sin la regla de reducir movimiento; 10 casos fallan (`carro-mal.txt`);
    - `rev`: la carrocería quieta, las ruedas sin girar y el labio invisible (sin `bzLabio`); 5 fallas, cada una por las tres cosas (`carro-mal-revision.txt`);
    - `rev2`: la carrocería al revés y el labio detrás del carro; 5 fallas por esas dos (`carro-mal-revision2.txt`);
    - `rev3`: solo el cabeceo al revés; 5 fallas, se aparta 8,27° (`carro-mal-revision3.txt`);
    - el carro chico en el hueco nuevo (qc3, `b153c8db`, sin tocar): 5 fallas, por el tamaño, la pieza de hueco, las 14 imágenes, porque no baja en el charco y por la costura del labio (`carro-chico.txt`).
  - Las medidas del giro, la carrocería y el labio se agregaron el 18 oct. Tres revisiones mostraron que la prueba de antes pasaba con la copia `rev`, que la de la carrocería medía con el zoom y que, comparando solo lo más grande, el cabeceo al revés pasaba (los fotogramas van a los dos lados: +5,2° y −5,34° con el carro de 460; +4,16° y −4,11° con el de 720). Ahora compara la serie entera. Cada salida dice arriba el md5 de lo que midió. La serie empieza cuando la rueda de adelante está más honda (4,11 s); el comienzo de la caída, unos 0,05 s antes, no se compara (lo marcó la última revisión; queda así). Lo que la prueba no dice es si se ve natural: eso lo dice el ojo de Wilmer.
  - `chk_cola.py` (la colita, a 440 × 956, 390 × 844 y 320 × 568, día y noche, con y sin reducir movimiento): 0 fallas en Chromium y en WebKit (`cola.txt`, `cola-webkit.txt`). Mide que cargue, que gire sobre la cadera, que llegue a −16° y vuelva a 0°, y que no se mueva con reducir movimiento.
- **La vi fallar:**
  - `chk_cola.py` sobre una copia con la colita de día corrida 5 %, sin `barrio-cola-noche.png` y sin la regla propia de reducir movimiento (`qk-mal` en `md5.txt`): 12 fallas, el giro fuera de la cadera y la imagen que no carga (`salidas/cola-mal.txt`). La regla de reducir movimiento quitada no falla porque la Q la cubre con `*{animation:none!important}`: está bien que no falle.
  - La misma copia sin `barrio-yig-aleteo-3.png` da 56 fallas, una por caso: imagen rota y error de consola (`salidas/medir-vuelo-nuevo-mal.txt`).
  - `ROMPER=1` (`efd3370d`) da 38 fallas: grupos que no cuadran, yigüirros cortados, el que vuela cortado, las luces que no se encienden y la carga lenta.
  - La versión anterior de este paquete (`475cdad7`, el commit 2cdf2d3) da 20 fallas: nubes que saltan, el que vuela en medio, las luces con la carga lenta, cortes y grupos.

| Pantalla | E / C (px) | f con movimiento | Grupo con movimiento | Sin `bz-arriba` | Con reducir movimiento |
|---|---|---|---|---|---|
| 320 × 568 | 180 / 239 | 0,315 | techo | igual | techo |
| 360 × 740 | 236 / 269 | 0,202 | techo | igual | techo |
| 375 × 667 (SE) | 180 / 280 | 0,415 | antepecho; **techo con la versión «techo»** (f 0,325) | igual | techo |
| 390 × 844 (13, ventana entera) | 340 / 340 | 0 | cielo | igual | cielo |
| **390 × 763 (13 instalado, sin áreas seguras)** | **259 / 291** | **0,191** | **techo** | igual | techo |
| 430 × 932 | 428 / 428 | 0 | cielo | igual | cielo |
| **440 × 956 (17 Pro Max, ventana entera)** | **452 / 452** | **0** | **cielo** | igual | cielo |
| **440 × 860 (17 Pro Max instalado, aprox.)** | 356 / 356 | 0 (`bz-arriba`) | cielo | **techo** (f 0,091) | cielo |
| 440 × 830 (Pro Max con barras de Safari, aprox.) | 326 / 328 | 0,007 (`bz-arriba`) | cielo | techo (f 0,098) | cielo |
| 390 × 664 (Safari con barras) | 180 / 291 | 0,438 | antepecho; techo con la versión «techo» (f 0,347) | igual | antepecho |
| 430 × 660 y 414 × 640 | 180 / 321 y 309 | 0,49 y 0,47 | antepecho, sin el que vuela bajo | igual | antepecho |
| 844 × 390 y 667 × 375 (acostado) | 180 / 418 | 0,609 | solo el de la acera | igual | igual |

- **Lo que esto quiere decir para Wilmer:**
  - El iPhone 13 que él puso de ejemplo muestra cielo solo con la ventana entera (390 × 844). Instalado, restando las áreas seguras (47 arriba y 34 abajo, la cuenta de ESTADO, no medida en un iPhone), queda de los techos para abajo.
  - En su 17 Pro Max instalado (calculado, no comprobado en su iPhone) sale el cielo solo con `bz-arriba`.
  - En Safari con barras depende del alto real, que no conozco y no tengo de una fuente. 440 × 830 es una suposición mía.
  - Para saberlo hay que medir `innerHeight` en su teléfono, en Safari y con la app instalada.
- **Un detalle de la Q, que no es nuevo:** `bzMide` mide una vez al abrir y con cada cambio de tamaño. Si algo arriba de la escena cambia de alto después, la escena queda medida con el alto viejo hasta el próximo cambio de tamaño. En la app la cabecera no cambia, pero conviene saberlo.

## 7 · 10A: las cajitas de la quincena dentro de «Tu mes»
- **Antes, App tiene que portar el «Tu mes» del PRO desde la Q** (va con el PRO, v7.70): `proto/v763` no tiene `.pf-qm`.
- **La regla de la Q** (línea 842 de la Q `d2b07e0a`, sin la línea WEBP):
```
#view[data-tab="savings"] .pf-qm .e1-duo>.card{border-color:var(--hair);background:var(--ink);padding:12px 8px 12px 10px}
.pf-qm .e1-duo>.card .chev{top:10px;right:8px}
.pf-qm .mini .eyebrow{padding-right:14px}
```
- **Fondo:** es `--ink`, el color de la página. De día es el papel (#F6F1E7) y de noche #202532. El borde es de 1 px en `--hair`. No hay token nuevo.
- **Medido** con `cajitas_10a.py` en la Q con el «Ejemplo del PRO», reloj fijo, a 440 × 956, 390 × 844 y 320 × 568, de día y de noche: 6 de 6 bien.
  - El fondo es el de la página y el borde es 1 px de `--hair`.
  - Las dos cajitas caben en la tarjeta, sin texto que se salga y sin scroll de lado.
  - A 440 cada cajita mide 171 × 123 px, una al lado de la otra. A 320 van una debajo de la otra, de 234 × 90 (la regla de menos de 360 px).
  - Con `QUITAR=1` (la regla borrada) fallan las 6. Salidas en `salidas/cajitas-10a.txt` y `cajitas-10a-quitar.txt` (Q `d2b07e0a`).
  - Ojo: la prueba en buena parte comprueba que el estilo calculado sea el de la regla. Lo que se ve, hay que mirarlo en las capturas.
- **Contraste:** el borde contra el papel da 1,39 de día y 1,77 de noche. El papel contra la tarjeta da 1,06 y 1,13. El borde es de adorno: la cajita se reconoce por el texto y el «›». No llega a 3:1 (WCAG 1.4.11), igual que en la Q que Wilmer eligió.
- Capturas en `/mnt/project-files/diseno/bienvenida-app-17oct/10a-*.jpg`.

## 8 · Lo que queda abierto
- **Para Wilmer:**
  - si acepta que el iPhone 13 instalado quede sin cielo (sección 6);
  - si va `bz-arriba` (sección 4). Con la versión «techo» el SE queda con el yigüirro del techo, como decía la opción que eligió; pero ahí se corta menos techo que sin acercamiento (f 0,325 contra 0,357), al revés de lo que decía 7A («Corta un poco más los techos»): las dos opciones chocan en el SE y la tarjeta lo tiene que decir. Si dice que no a `bz-arriba`, el SE con movimiento pasa al del antepecho y hay que preguntarle eso. Si no contesta, queda la versión «techo»;
  - medir `innerHeight` en su teléfono;
  - el tamaño de los yigüirros: en la maqueta de bienvenidas vio «real» y «al doble», y no eligió. Aquí van a tamaño real. Al doble es otra corrida de `capas.py` con los anchos ×2.
- **Su frase del 17 oct, 18:45:27Z**, completa: «siento que they pop up a little bit más allá en que toda la imagen, pero vamos a ver qué tal». Hay dos lecturas y no sé cuál es. Una: que nubes y yigüirros resaltan sobre el resto del dibujo (`nubes-yiguirro/NOTAS.md` lo deja en condicional: «Si resaltan, se puede bajar la saturación o adelgazar la línea con código, sin otra corrida»). Otra: que aparecen de golpe; la revisión halló dos saltos al arrancar (las nubes, y el que vuela aparecía en medio de la escena), que ya no están. Yo me inclino por la primera, por «más allá en que toda la imagen». Quiere verlos en la bienvenida antes de decidir: que él diga cuál.
- **2A dice «solo en ventanas y puerta».** La capa de luces lleva también la luz que esas ventanas y esa puerta echan alrededor: el halo en la pared y la luz en las gradas y la acera. Es como en la foto que vio en la tanda (`luces-zoom.jpg`). Si se quiere solo el vidrio y el marco, es recortar más la máscara.
- **Las estrellas:** tomarlas del arte en vez de pintarlas fue decisión mía, para que 2A («el código no pinta nada») valga también en el cielo. Si se prefieren quietas, se quitan las dos capas de estrellas.
- **El nombre del archivo de las luces** (`noche-luces-nano.png`, en `/mnt/project-files/`) lleva un pedazo del nombre del modelo de imagen. Ya estaba así en `2026-10-15/weave/NOTAS.md`. No lo renombré, porque otros archivos lo citan.
- **El carro existe solo de día.** El hueco está de día y de noche (el parche de la calle), así que cambiar el tema no hace aparecer ni desaparecer nada de la calle. Va como pregunta para Wilmer: ¿carro también de noche?
- **El hueco y el carro grande:** el hueco de antes se hizo para el carro de 460 px; el de ahora mide 720. La llanta (124 px de 2400) cabe en el agua (unos 280), pero el hueco se ve chico al lado del carro. Si Wilmer lo quiere más grande, es escalar la pieza (no comprobado cómo se ve).
- **El carro en el iPhone:** las ruedas giran con `rotate` en fotogramas a 20 o 60 por segundo con `linear` entre ellos; en Chromium y WebKit de Linux se ven bien. No comprobado en Safari de iOS.
- **No comprobado:** iPhone, Safari de iOS y el visor. En particular, WebP con transparencia necesita iOS 14 o más. `var()` dentro de `@keyframes` anda en WebKit de Linux.

## 9 · Cómo se corre
```
python3 -I capas.py <esta carpeta>                     # rehace stk/ y piezas-app.json (lee /mnt/project-files/diseno/weave-17oct, weave-17oct-viva y weave-15oct; VUELO=viejo NUBES=viejas LINEA=vieja COLA=no CARRO=no deja lo de antes de VIVA-17)
python3 -I cielo_q.py <copia de la Q publicable>/index.html  &&  cp stk/* <copia>/stk/     # ARRIBA=0 sin bz-arriba; ROMPER=1 la copia rota
python3 -I extraer_codigo.py <copia>/index.html         # rehace codigo-q-con-cielo.txt
python3 -I medir.py <copia>/index.html [capturas]       # sale con 1 si algo falla; MOTOR=webkit para WebKit
python3 -I chk_cola.py <copia>/index.html               # la colita; MOTOR=webkit para WebKit
python3 -I chk_carro.py <copia>/index.html              # el carro; MOTOR=webkit para WebKit
python3 -I chk_cielo.py <copia>/index.html              # 19 oct: cámara quieta, nubes que van y vienen, el que vuela una vez por minuto y rápido; MOTOR=webkit
python3 -I ../viva-wil/calle_hueco.py <carpeta>         # solo la calle con el hueco, y una vista calle-vista.png (capas.py ya la hace)
python3 -I labio_residuo.py <copia>/index.html          # cuánto se aparta el labio del fondo si se viera con el carro fuera; solo informa
python3 -I romper_carro.py mal|rev|rev2|rev3|recta|sinparche|cada25 <copia>/index.html <otra>/index.html   # las copias rotas del carro (copiar stk/ e icons/ al lado)
python3 -I ancho_webkit.py <copia>/index.html           # scroll de lado en WebKit y qué elemento se sale
QAPP=<carpeta de la Q> python3 -I cajitas_10a.py docs/investigacion/2026-10-13/Q/guiones [capturas]
```

## 10 · Salidas y skills
- `salidas/md5.txt`: qc = la Q con cielo (`cielo_q.py` normal, la que corrió en Chromium y en WebKit); qa = `ARRIBA=0`; qr = `ROMPER=1`; qv = el `cielo_q.py` del commit 2cdf2d3. Todas sobre la Q publicable `593c911a`, que también está en `md5.txt` como «q». `cajitas-10a*.txt` corrió sobre la Q vigente `d2b07e0a` (la Q con la línea WEBP, ESTADO punto 35), también en `md5.txt`. `ancho_webkit.py` imprime arriba el md5 de lo que mide. qt = `ARRIBA=techo` (`medir-techo.txt`); qn = `ARRIBA=techo` con VIVA-17 sin colita (`medir-vuelo-nuevo*.txt`); qk = qn con la colita (`medir-cola*.txt`, `cola*.txt`); qc5 = qk con el carro grande en el charco y el labio arreglado (`medir-carro*.txt`, `carro.txt`, `carro-webkit.txt`, `cola-qc5*.txt`); qc5-mal, qc5-rev, qc5-rev2 y qc5-rev3 = sus copias rotas de `romper_carro.py` (sus salidas se reemplazaron el 19 oct en la noche por las de qc6); qc6 = qk con la calle con el hueco, el carro inclinado, la cámara quieta y los ciclos de 60 s (`carro*.txt`, `cielo*.txt`, `medir-calle*.txt`, `cola-qc6*.txt`, `labio-residuo.txt`); qc6-mal, -rev, -rev2, -rev3, -recta, -sinparche y -cada25 = sus copias rotas (`carro-mal*.txt`, `carro-recta.txt`, `carro-sinparche.txt`, `carro-cada25.txt`); qc4 = el carro grande con el labio de antes, siempre puesto (`carro-costura.txt`); qc4-mal… = sus copias rotas, ya reemplazadas; qc3 = qk con el carro chico en el hueco nuevo (`carro-chico.txt`; sus salidas de antes se reemplazaron); qc3-mal = qc3 con el hueco al 85 %, el carro en `top:76.5%` y sin la regla de reducir movimiento del carro (`carro-mal.txt`); qc3-rev, qc3-rev2 y qc3-rev3 = las copias rotas `rev`, `rev2` y `rev3` de `romper_carro.py` (`carro-mal-revision*.txt`); qc3-mal se rehace con `romper_carro.py mal`; qm = qt con la condición vieja, rota a propósito (`medir-techo-mal.txt`): se rehace cambiando en qt `cieloArriba=!!BZU.a&&zoom&&bzG((C-E)/(1.1*C))<bzG(1-E/(1.1*C))` por `cieloArriba=!!BZU.a&&zoom&&(C-E)/(1.1*C)<=BZU.c` (deja `bzG` definido).
- `medir-bien.txt` (qc), `medir-sinarriba.txt` (qa), `medir-roto.txt` (qr), `medir-viejo.txt` (qv), `medir-webkit.txt` (qc en WebKit), `medir-sinarriba-webkit.txt` (qa en WebKit; termina en «FIN-WK» y no guardó el código de salida, pero trae «fallas: 12»), `ancho-webkit-*.txt` y `cajitas-10a*.txt`.
- **La prueba se valida en parte sola:** `medir.py` toma de la página E, C, `bz-kb` y `BZU.a`, y los umbrales de `piezas-app.json`. Atrapa un grupo que no cuadra con f, cortes, saltos y luces a destiempo (se vio fallar: 38 con `ROMPER=1`, 20 con la versión vieja). No atrapa una fórmula de E o una decisión de `bz-kb` mal hechas: esas vienen de la Q, ya revisada.
- **Skills (VIVA-17):** usé `image-generation` para los encargos a Weave del aleteo, las nubes, la colita, el carro, la salpicada y el hueco (`../viva-wil/prompts-cuadros.json` y `../viva-wil/prompts-cola-carro.json`). Los de Figma no aplicaban: Weave se usó por su conexión, sin archivo de Figma.
- **Skills (antes de VIVA-17):** no cargué ninguno para este paquete. Los de imagen y Figma no aplicaban porque no se generó arte nuevo (solo recortes y máscaras del arte de Weave); los de paleta no aplicaban porque no cambian colores. `handoff` aplicaba a medias (este archivo es para otro chat) y no lo cargué: este archivo no es un pase de chat, y el formato de handoff pide foco, en curso y auditoría de decisiones, que aquí no van. `diagnosing-bugs` aplicaba a medias al desborde de WebKit y no lo cargué: solo lo medí y lo dejé a App, sin arreglarlo.
