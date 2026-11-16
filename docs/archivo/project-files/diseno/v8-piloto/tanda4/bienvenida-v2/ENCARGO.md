# Encargo: cuatro opciones VIVAS para la primera pantalla de la bienvenida (v8) · 13 nov 2026

Homecoming es una PWA de finanzas personales para Costa Rica. Wil (el dueño) rechazó en parte la entrega de anoche: las opciones eran dibujos quietos, dos llevaban la casa vieja y una usaba una letra con curvas. Pidió rehacerlas. Vos construís; el hilo de diseño supervisa y decide.

## Lo que dijo Wil (13 nov, textual en lo que va entre comillas)
- La casa y la «bienvenida viva» «ya no tiene cabida» en el estilo nuevo. No van. Tampoco ningún arte viejo de la app.
- El arte nuevo se hace en Weave (modelo de imagen). Ya está hecho: dos juegos de seis objetos. NO generés ni dibujés arte nuevo (regla 8 del repo: el código no dibuja ilustraciones; solo integra).
- Le gustaron «La puerta es el botón», «Bloques de color» («pero tenían que moverse y ser dinámicos») y «Horas en cuadritos». «La app detrás de la hoja» sale.
- Su referencia preferida es Cushion: fondo oscuro que baja a azul, título corto y delgado arriba, pocos objetos sueltos flotando al centro (uno cortado por el borde), dos botones abajo. Su captura: `/mnt/project-files/diseno/v8-direccion-11nov/referencias/cushion/wil-13nov-bienvenida-flotando.png`. Es mezcla, no copia: nada de candado, estrella, abeja, personaje con cara ni emojis.
- Una sola letra: Plus Jakarta Sans para todo (títulos, textos, cifras, el nombre «homecoming»). Bricolage Grotesque «no va». Ninguna otra letra.
- «Hay que tener más visión y profundidad de diseños». Criterio de fondo de la v8: orden, poca competencia interna, todo con su espacio (mínimo 8 px entre piezas).

## Qué entregar
UN archivo `opciones.html` en esta carpeta, autocontenido (CSS y JS dentro; las imágenes de los objetos embebidas en base64 webp; única carga externa permitida: Plus Jakarta Sans de Google Fonts, con respaldo `-apple-system, sans-serif`). Sin librerías. Muestra UNA opción a la vez a pantalla completa (como la vería en el teléfono, 100dvh), y se elige con parámetros de la URL para poder capturar y medir:
`opciones.html?o=flotando|puerta|bloques|cuadritos&tema=dia|noche&juego=suave|brillo&idioma=es|en`
Además expone `window.__opcion` con esos valores y pone `data-o`, `data-tema`, `data-juego` en `<html>`. El hilo de diseño después lo mete en una página con botones; por eso todo el CSS de cada opción vive bajo `html[data-o=…]` y nada depende del tamaño de la ventana por JS (usá unidades de contenedor o `dvh`, `clamp`, `min`).

Nombres exactos (van así en todo: archivos, rótulos, texto):
1. «Objetos flotando» (`flotando`): la de Cushion.
2. «La puerta es el botón» (`puerta`).
3. «Bloques de color» (`bloques`).
4. «Horas en cuadritos» (`cuadritos`).

## Piezas comunes (iguales en las cuatro, mismo orden que la app 7.114)
- Barra de arriba: el logo (dos barras redondeadas: la alta celeste `#B5C6FF` y la puerta albaricoque `#F1B38C`, pegadas abajo; es el Logo 01, ya existe como CSS en la app: miralo en la captura `/mnt/project-files/diseno/v8-piloto/tanda4/cifras-pjs/capturas/despues-hoy-440-dia.png`) y el nombre «homecoming» en Plus Jakarta Sans 700 de 20 px, `letter-spacing:-.02em`. A la derecha, el botón de tema (un ícono simple de sol o luna) y la pastilla de idioma («EN» / «ES»), los dos de 44 px de toque. Sí funcionan: cambian tema e idioma de la página.
- Textos (solo estos; no inventés ninguno):
  - título: «Tu ritmo. Tu plan.» / “Your pace. Your plan.”
  - bajada: «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.» / “Understand your debt, plan around your life, and see your progress. No judgment, whatever your numbers look like.”
  - frase: «Un plan puede cambiar. Tu valor no.» / “A plan can change. Your worth does not.”
  - botón principal: «Empezar» / “Begin”
  - botón secundario: «Ver con datos de ejemplo» / “Explore with sample data”
  - enlace: «Ya uso Homecoming en otro teléfono» / “I already use Homecoming on another phone”
  - línea de privacidad: «No necesitás cuenta. Tus datos financieros se quedan con vos.» / “No account required. Your financial entries stay on this phone.”
- Solo «Horas en cuadritos» cambia textos (ver abajo). Son textos y cifras NUEVOS que Wil todavía no aprobó: llevan `data-texto-nuevo` en el elemento.
- Colores de la interfaz (tokens de la v8; no inventés otros): de día franja índigo `#304DB5`, texto sobre franja `#FFFFFF` y `#DCE3F7`, crema `#F6F1E7`, tinta `#252B3A`, apagado `#53596A`, albaricoque `#F1B38C` con texto `#252B3A`, celeste `#DBE5F1`. De noche: fondo `#202532` y más oscuro, bloque `#272E3D`, franja `#343F60`, texto `#F6F1E7` y `#CFD2DC`, índigo claro `#B5C6FF`, albaricoque igual. El fondo «Vidrio»: un resplandor cálido (albaricoque) que sube desde abajo y se funde; de noche el fondo es casi negro azulado. Nada de degradados morado-azul de plantilla.
- Botón principal: 56 px de alto, radio 999, albaricoque, texto 700 de 17 px. Secundario: 56 px, vidrio (blanco al 12–16 % sobre el fondo, sin borde duro), texto 600. Enlace: texto 600 de 15 px con 44 px de toque. Privacidad: 13/18.
- Título 400 de 34/40 con `letter-spacing:-.02em` (salvo donde la opción diga otra cosa). Bajada 15/22.

## El arte (ya hecho; solo se integra)
`/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/suave/` y `…/brillo/`: `puerta`, `llave`, `reloj`, `moneda`, `chanchito`, `casita` (`.webp` y `.png`, fondo transparente, lado mayor 480 px). `juego=suave` es el recomendado y el que se ve por defecto; `brillo` tiene que poder verse igual. Podés escalar, girar, recortar con una máscara y mover las piezas. NO podés redibujarlas, recolorearlas, ni fabricar piezas nuevas con SVG, canvas o CSS que parezcan ilustración (las formas de interfaz sí: bloques, arcos, círculos, la puerta del logo). Sirven sobre fondo oscuro o índigo; sobre crema las piezas claras no se ven.

## Las cuatro opciones (el diseño lo decide el hilo de diseño; esto es lo que tenés que construir)

### 1. «Objetos flotando»
Composición de Cushion con lo nuestro. Barra arriba. Título y bajada arriba a la izquierda. Al centro, una banda de objetos que corre despacio hacia la izquierda sin fin (dos copias seguidas para que no se vea el corte), cada objeto con su propio vaivén (sube y baja 8–10 px y gira ±4–7°, con duración y desfase distintos). La puerta es la pieza más grande (1,4 veces las demás) porque es el logo. Siempre hay una pieza cortada por un borde. Abajo, la frase, los dos botones, el enlace y la privacidad. Fondo: de noche casi negro que baja a azul con el resplandor; de día índigo con el resplandor albaricoque abajo. Mucho aire: nada más.
Al tocar «Empezar»: las piezas suben y se van (400–600 ms) y vuelven. Es solo la muestra del gesto.

### 2. «La puerta es el botón»
El logo crece hasta ser la pantalla. Una forma alta y redondeada (el palo de la «h», celeste claro de noche `#B5C6FF` al 16–20 % sobre el fondo, de día blanco al 14 %) ocupa el centro; pegada a su derecha y abajo, la puerta albaricoque, grande, con arco arriba: ES el botón «Empezar» (rótulo dentro, abajo a la izquierda, mínimo 8 px a cualquier borde y a la curva). Dentro del palo, recortados por su forma, tres o cuatro objetos suben despacio y sin fin, como por una ventana (llave, reloj, moneda, casita; no la puerta de Weave: la puerta es el botón). La puerta «respira»: un filo de luz cálida en su borde izquierdo que crece y baja (3–4 s). Al cargar, la puerta se entreabre una vez y vuelve (giro en Y de unos 14°, con perspectiva, bisagra a la derecha). Al tocarla se abre del todo (giro de unos 70°), sale luz y vuelve.
Arriba no va el logo pequeño (el grande ya está), pero sí el nombre «homecoming», el tema y el idioma. El título y la bajada van arriba de la forma. «Ver con datos de ejemplo», el enlace y la privacidad, abajo.
Defectos conocidos de la versión de anoche que NO se pueden repetir: el rótulo «Empezar» se salía de la puerta en teléfonos bajos; en pantallas bajas la marca quedaba chica con hueco a la derecha.

### 3. «Bloques de color»
De la referencia Financy, ahora viva. Fondo oscuro de día y de noche (es la única que no usa el índigo de día; decilo en tus notas). Arriba, un mosaico de cuatro bloques de color con formas distintas (un círculo, un arco, un cuadrado de esquinas muy redondas, una pastilla): albaricoque, celeste, índigo `#304DB5`, crema. Dentro de cada bloque, un objeto de Weave grande, recortado por el bloque, elegido para que contraste con su color (por ejemplo el reloj celeste NO va sobre el bloque celeste). El mosaico se mueve: cada 4 s dos bloques cambian de lugar y de forma con una transición suave (600–800 ms), y los objetos flotan un poco dentro. Con cuatro posiciones y un ciclo fijo; sin azar (para poder capturar siempre lo mismo).
Abajo, el título grande y grueso: 700, 40/44 a 440 px y menor en teléfonos angostos; la bajada; los botones. En pantallas bajas el texto NO se puede montar sobre «Empezar» (defecto de anoche a 320×487 y 375×586): el mosaico es lo que se achica.

### 4. «Horas en cuadritos»
La idea la tuvo un agente sin contexto; ahora va con nuestra letra y nuestros colores. Es la única que dice lo que hace distinta a la app: tu deuda en horas de trabajo. Sin objetos de Weave, o como mucho el reloj, pequeño, junto al rótulo de la tarjeta (probá las dos y dejá la que tenga más orden; decí cuál).
Textos (nuevos, sin aprobar; copialos tal cual):
- título: «Recuperá tus horas.» / “Get your hours back.”
- bajada: «Mirá tu deuda en horas de trabajo, armá un plan a tu ritmo y recuperá esas horas una por una. Sin juicios, sean como sean tus números.» / “See your debt in hours of work, build a plan at your pace, and get those hours back one by one. No judgment, whatever your numbers look like.”
- tarjeta: «Si ganás ₡519 000 al mes, una deuda de ₡360 000 son» · «120» · «horas de trabajo» · «42 recuperadas» · «78 por recuperar» / “If you earn ₡519,000 a month, a ₡360,000 debt is” · “120” · “hours of work” · “42 recovered” · “78 to go”. Ojo: en español de Costa Rica la app escribe los montos con coma: «₡519,000» y «₡360,000». Usá coma.
- La cuenta: ₡519,000 ÷ 173 h = ₡3,000 por hora; ₡360,000 ÷ ₡3,000 = 120 h. 42 + 78 = 120. Tiene que haber exactamente 120 cuadritos, 42 encendidos al final.
Movimiento: al cargar, los 120 cuadritos aparecen apagados y se encienden de uno en uno hasta 42 (unos 2,5 s en total), y el número «42» cuenta a la par; después queda quieto unos 4 s, se apagan y repite. Cuadritos apagados: blanco al 14–18 %; encendidos: albaricoque. La tarjeta es de vidrio oscuro. Abajo, la frase y las acciones comunes.
Debe decir en algún lugar visible de la tarjeta que es un ejemplo SOLO si cabe sin texto nuevo; si no cabe, no agregués nada y anotalo en tus notas (que «42 recuperadas» se puede leer como dato de la persona).

## Reglas para todas
- Tamaños: 320×568, 360×780, 375×667, 390×844, 393×852, 402×874, 414×896, 430×932, 440×956, y cada uno también con 81 px menos de alto (áreas seguras del iPhone). De día y de noche. Español e inglés.
- En todos: nada se sale de la pantalla ni se monta sobre otra cosa; «Empezar» y «Ver con datos de ejemplo» se ven enteros SIN deslizar; toques de 44 px o más; 8 px o más entre piezas vecinas; ningún texto cortado; contraste del texto 4,5:1 o más contra lo que tiene debajo (medido en el peor momento de la animación, no solo al final).
- `prefers-reduced-motion: reduce`: nada se mueve; cada opción queda en una composición quieta y completa (en «Horas en cuadritos», los 42 ya encendidos).
- Movimiento solo con `transform` y `opacity` (y `clip-path` si hace falta); nada de animar `width`, `top`, sombras ni desenfoques. `?pausa=1` congela todas las animaciones en un cuadro fijo y determinista (para capturas y medidas): implementalo con `animation-play-state` y `animation-delay` negativo, o con una clase.
- Sin emojis. Sin marcas. Sin datos privados. Ningún nombre de modelo de lenguaje en los archivos.
- `/mnt/project-files/` es una carpeta de red: poné la barra final en las rutas, no busqués en toda la carpeta, y esperá unos 10 s antes de releer algo recién escrito.

## Pruebas que entregás (tienen que poder fallar)
- `medir.js` (Playwright; Chromium ya está instalado, `require('playwright')` funciona): para las 4 opciones × 18 tamaños × día y noche × español e inglés, con `?pausa=1` y también en dos o tres momentos de la animación, comprueba las reglas de arriba y sale con 1 si algo falla. Imprime «X de Y». `FALLA=1` mete tres fallas a propósito (un texto que se sale, un toque de 30 px, dos piezas a 2 px) y tiene que verse fallar en las tres.
- `contraste.js` (o dentro de `medir.js`): color del texto contra el fondo leído de la captura, no del CSS.
- `cap.js`: capturas a 440×956 y 320×568, día y noche, con `?pausa=1`, en `capturas/`, con nombres `<opcion>-<ancho>-<dia|noche>.png`. Y un video corto de cada opción (Playwright `recordVideo`, 6–8 s, 440×956, de noche), convertido con `ffmpeg` (está en `/usr/bin/ffmpeg`) a mp4 H.264 sin audio, en `video/`.
- `NOTAS.md`: qué hiciste, qué decidiste vos y por qué, los resultados «X de Y» con el nombre del archivo de datos, lo que NO comprobaste (iPhone, Safari), y los defectos que ves vos mismo en cada opción. Sé duro: es mejor encontrar fallas que entregar algo malo.

Mirá tus propias capturas antes de dar nada por terminado. Si una opción se ve como plantilla o desordenada, arreglala o decilo. Cuando termines, devolvé un resumen de menos de 300 palabras: resultados, defectos que quedan y dudas.
