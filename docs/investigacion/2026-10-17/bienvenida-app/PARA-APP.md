# Para App: la bienvenida con la calle (v7.72) y las cajitas en tarjeta (10A)

Diseño, 17 oct. Pedido de la directora (relay de las 20:37Z): «dejar listo lo que App va a necesitar para la v7.72 (la bienvenida con la calle, nubes y yigüirros, la 1A) y para las cajitas en tarjeta de papel con borde (10A), medido también a 440×956».
Todo está medido solo en Chromium. Nada está comprobado en un iPhone, en Safari de iOS, en WebKit ni en el visor de claude.ai.

## Lo que decidió Wilmer (DECISIONES.md, filas TANDA-17 y CIELO-TEL)
- **1A:** la beta abre con la calle. **2A:** de noche, las luces del dibujo se encienden al entrar, solo en ventanas y puerta, y el código no pinta nada. **3A:** porche con dos columnas, sin mecedora. **4A:** verde solo en las plantas. **5A:** el zaguate echado en las gradas, que respira.
- **6B:** nubes y pájaros. **7A:** cámara acercada 10 % y deslizándose de lado.
- **8B:** el título con desenfoque se prueba en su iPhone. Eso va aparte y no está en este paquete.
- **10A:** las cajitas dentro de una tarjeta van en papel con borde, como en la Q (spec 8e, último punto).
- **«Cielo si cabe»** (17 oct, 18:44:54Z): en pantallas altas, la calle entera con cielo, nubes y yigüirros en el cable. En pantallas bajas, como la Q: de los techos para abajo, con el yigüirro en el techo, en la acera y volando bajo. «El corte entre "alta" y "baja" lo mide App en el spec.» Abajo va la regla que propongo para ese corte, ya medida.

## 1 · Punto de partida: la v7.63 no tiene la calle
`proto/v763:app/index.html` no tiene nada de `onb-barrio`. La bienvenida con la calle vive en la maqueta Q, que se arma desde git: `docs/investigacion/2026-10-13/Q/index.html.patch` y `Q/pub/armar_pub.py` dan la Q publicable `593c911a`. La v7.72 es portar eso más lo de este paquete.
- **`codigo-q-con-cielo.txt`:** el código ya junto, sacado de la Q con cielo. Trae el CSS (líneas 261–333), `renderOnb` (2241–2247) y `bzPon`, `bzVisto`, `bzOlvida`, `bzMide` y `bzArranca` (2257–2286). También dice dónde más la tocan: `renderWiz` y `case 'reset'`. Las líneas se cuentan sin la línea `const WEBP=`. Lo de la v7.72 lleva la marca «v7.72».
- **`cielo_q.py`:** lo que esta versión agrega encima de la Q. Son ediciones exactas: el script sale con error si un texto no aparece las veces que espera.
- **Ojo:** el comentario de la Q, línea 262, dice «la noche del barrio NO está aprobada… el brillo lo pinta el código». Con 2A eso ya no vale: la noche quedó aprobada y el brillo pintado sale.

## 2 · Archivos (`stk/`, 23 archivos, 567 KB)
Los arma `capas.py`, que integra el arte de Weave: recorta, enmascara y escala, y no dibuja (regla 8). Lo que se coloca va en % de la escena (`piezas-app.json`), así sirve a cualquier tamaño.

| Capa | Archivo | Qué es |
|---|---|---|
| frente | `barrio-frente-{dia,noche}.webp` (1400 × 264) | La escena con el cielo transparente. Usa la misma máscara del cielo que la maqueta de bienvenidas y lleva solo el 25 % de arriba, hasta donde bajan las nubes. Va delante de las nubes, así las nubes pasan detrás de cables, postes y techos. |
| luces (2A) | `barrio-luces-noche.webp` (1031 × 667) | La noche con luces de Weave (15 oct). Solo trae las 5 manchas donde cambia: dos ventanas de nuestra casa, la de arriba de la vecina, la puerta, y las gradas con la acera. Va en left 1,571 %, top 19,234 % y width 73,643 %. |
| estrellas | `barrio-estrellas-{a,b}.webp` | Las estrellas de la noche con luces, en discos de 16 px, en los mismos 11 sitios que las capas de la Q. Reemplazan las que pintaba el código. |
| nubes | `barrio-nube-{dia,noche}-{1,2,4,5}.png` | Cuatro nubes, las mismas de la maqueta de bienvenidas. Se mecen ±30 px del mundo de 1600, en 38, 47, 56 y 65 s. |
| yigüirros | `barrio-yig-*.png` | Dos en el cable de día y dos de noche, uno en el techo, uno en el antepecho, uno en la acera, y el que vuela en 4 cuadros. |

- Las piezas van al tamaño justo: 1,25 px de imagen por px del mundo de 1600. Eso alcanza para 3× en la escena más ancha (643 px de CSS, con `--bz-vis` hasta 560).
- **Salen de la Q:** `barrio-ventanas-brillo.png` y `barrio-estrellas-{a,b}.png` (95 KB), que eran la opción C de la pregunta 2.
- **Se quedan de la Q:** `barrio-escena-{dia,noche}.webp` y `barrio-perro-{dia,noche}.png`.

## 3 · Orden de las capas (dentro de `.bz-camara`, una `.bz-capa` por modo)
- **Día:** escena → nubes → frente → perro → yigüirros posados → el que vuela.
- **Noche:** escena → estrellas → nubes → frente → luces → perro → yigüirros del cable.
- **De noche no vuela ninguno** y, sin cielo, no hay yigüirros (como en la maqueta).

## 4 · «Cielo si cabe»: la regla que propongo para el spec
- La Q ya decide el alto de la escena: `E = min(480, max(180, alto visible − texto))`. La cámara mide `C = max(E, ancho × 1045/1400)` y va pegada abajo, así que lo que se recorta es el cielo.
- Con eso, **f** es la parte de arriba de la escena que no se ve:
  - **sin acercar:** f = (C − E) / C;
  - **con el acercamiento de 7A** (la Q lo pone cuando la escena casi no tiene para dónde deslizarse, `bz-kb`): f = 1 − E / (1,1 C).
- Umbrales, sacados de las piezas con 1 % de margen (`BZU` en el código):
  - **Con cielo**, si f ≤ 0,0829: nubes, yigüirros en el cable y el que vuela alto. Lo más alto de los yigüirros del cable está al 9,29 % del alto de la escena.
  - **Sin cielo**, si f ≤ 0,3607: el del techo (su cabeza está al 37,07 %), el de la acera y el que vuela bajo.
  - **Más recortado:** en vez del del techo va el del antepecho de la ventana de la derecha (57,4 %). Así nunca sale un yigüirro sin cabeza.
- **Un cambio a 7A que propongo (decide App, o Wilmer si lo ve como cambio de lo aprobado):** si el cielo cabe sin acercar pero la Q acerca la cámara (`bz-kb`), el acercamiento recorta abajo y no arriba. Es `transform-origin: 0 0`, clase `bz-arriba`. Abajo está la calle que ya se funde (máscara del 88 %), y el perro sigue entero.
  - Sin esto, a 440 × 830 (el Pro Max en Safari con barras, más o menos) la escena cabe entera, 326 de 328 px, pero el acercamiento se come el cielo: f = 0,098 y los yigüirros del cable se cortan.
  - Con esto, f = 0,007 y sale el cielo. La cámara sigue acercada y deslizándose.
  - Para quitarlo se borra una línea de CSS, y la cuenta de f vuelve a la de arriba.
- Se calcula en `bzMide`, que ya corre al abrir y con cada cambio de tamaño. El grupo cambia solo con `display`: no hay salto ni texto nuevo.

## 5 · Movimiento
- **Nubes:** se mecen de lado, `ease-in-out`, ida y vuelta. Arrancan con `bz-fin`, como la cámara y el perro.
- **El que vuela:**
  - Aletea en cuadros 1-2-3-2-1-4-4, 90 ms cada uno (630 ms la vuelta, `step-end`), alineados en el pico.
  - Cruza de −7,5 % a 107,5 % del ancho en 9 s y vuelve a pasar cada 16 s, en un arco que sube 2,8 % (alto) o 3,3 % (bajo) del alto de la escena.
  - Es todo CSS: no lleva `requestAnimationFrame`.
- **Luces (2A):** se encienden una sola vez al entrar (clase `bz-prende`, la misma vez que la entrada de la Q). Van de 0 a 1 en 1,2 s, con 0,9 s de espera, después de que entra la escena.
  - Si se vuelve a la bienvenida en la misma sesión, o se toca el tema, ya están prendidas.
  - Si la bienvenida se abre de día, el fundido corre igual pero no se ve.
- **Estrellas:** titilan como en la Q (`bzTitila`, 5 y 7,3 s), ahora con píxeles del arte.
- **Reducir movimiento:** todo quieto.
  - Las luces están prendidas desde el principio.
  - El que vuela alto queda a mitad de pasada (43 %), en el cuadro 1.
  - El que vuela bajo no sale.
  - La cámara no se acerca, así que f se calcula sin acercar.

## 6 · Medido (`medir.py`, Chromium, sin la barra de la maqueta, como en la app)
8 tamaños × día y noche × con y sin reducir movimiento: 32 casos, 0 fallas.
- **Qué mide:**
  - sin scroll de lado, sin errores de consola, todas las imágenes cargan, y ninguna capa pintada por el código;
  - un solo grupo, y que cuadre con f;
  - ningún yigüirro visible, ni el perro, se corta arriba o abajo de la escena (el que vuela se recorre entero, cada 200 ms);
  - las luces apagadas a los 0,5 s y prendidas a los 2,6 s;
  - «Empezar» entero.

| Pantalla | E / C (px) | f con movimiento | Grupo con movimiento | Con reducir movimiento |
|---|---|---|---|---|
| 320 × 568 | 180 / 239 | 0,315 | techo | techo |
| 360 × 740 | 236 / 269 | 0,202 | techo | techo |
| 375 × 667 (SE) | 180 / 280 | 0,415 | antepecho | techo |
| 390 × 844 | 340 / 340 | 0 | cielo | cielo |
| 430 × 932 | 428 / 428 | 0 | cielo | cielo |
| **440 × 956 (17 Pro Max)** | **452 / 452** | **0** | **cielo** | **cielo** |
| 440 × 830 (Pro Max con barras de Safari, aprox.) | 326 / 328 | 0,007 (`bz-arriba`) | cielo | cielo |
| 390 × 664 | 180 / 291 | 0,438 | antepecho | antepecho |

- **La vi fallar.** `ROMPER=1 python3 -I cielo_q.py …` saca el cielo con 15 % más de recorte, pone el del techo aunque no quepa y no enciende las luces. Además probé una copia sin la línea de `bz-arriba`.
  - Con `ROMPER=1`: 15 casos fallan. En 9 hay yigüirros cortados, en 8 las luces no se encienden al entrar y en 1 se corta el que vuela.
  - Sin la línea de `bz-arriba`: falla 440 × 830 de día con movimiento. Los dos yigüirros del cable quedan cortados arriba (0,8 y 2,4 px). De noche no falla, porque los del cable de noche están más abajo.
- **Ojo con las alturas reales:** las de arriba son la ventana entera, sin barras.
  - En el iPhone, Safari con sus barras deja menos alto.
  - Instalada, el área segura de arriba también resta.
  - No sé cuánto mide de verdad el alto visible del 17 Pro Max en Safari. Uso 830 como aproximación, sin comprobar.
- **Un detalle de la Q, que no es nuevo:** `bzMide` mide una vez al abrir y con cada cambio de tamaño. Si algo arriba de la escena cambia de alto después (en la maqueta, la barra de la Q), la escena queda medida con el alto viejo hasta el próximo cambio de tamaño. En la app la cabecera no cambia, pero conviene saberlo.

## 7 · 10A: las cajitas de la quincena dentro de «Tu mes»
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
  - Con `QUITAR=1` (la regla borrada) fallan las 6.
- **Contraste:** el borde contra el papel da 1,39 de día y 1,77 de noche. El papel contra la tarjeta da 1,06 y 1,13. El borde es de adorno: la cajita se reconoce por el texto y el «›». No llega a 3:1 (WCAG 1.4.11), igual que en la Q que Wilmer eligió.
- Capturas en `/mnt/project-files/diseno/bienvenida-app-17oct/10a-*.jpg`.

## 8 · Lo que queda abierto
- **Tamaño de los yigüirros:** Wilmer vio en la maqueta de bienvenidas «real» y «al doble», y no eligió. Aquí van a tamaño real (`DENS` y los anchos de `variantes.json`). Al doble es otra corrida de `capas.py` con los anchos ×2. El yigüirro del techo, al doble, no cabe a 375 px (por eso existe el del antepecho).
- **Su frase del 17 oct, 18:45:27Z:** «siento que they pop up a little bit». Hay que revisarla con él en la bienvenida real.
- **Las estrellas:** tomarlas del arte en vez de pintarlas fue decisión mía, para que 2A («el código no pinta nada») valga también en el cielo. Si se prefieren quietas, se quitan las dos capas de estrellas.
- **`bz-arriba`:** es mi propuesta (sección 4).
- **No comprobado:** iPhone, Safari de iOS, WebKit y visor. En particular, `var()` dentro de `@keyframes` (la Q ya lo usa en `bzDeriva`) y WebP con transparencia, que necesita iOS 14 o más.

## 9 · Cómo se corre
```
python3 -I capas.py <esta carpeta>                     # rehace stk/ y piezas-app.json (lee /mnt/project-files/diseno/weave-17oct y weave-15oct)
python3 -I cielo_q.py <copia de la Q publicable>/index.html  &&  cp stk/* <copia>/stk/
python3 -I medir.py <copia>/index.html [capturas]       # sale con 1 si algo falla
QAPP=<carpeta de la Q> python3 -I cajitas_10a.py docs/investigacion/2026-10-13/Q/guiones [capturas]
```
