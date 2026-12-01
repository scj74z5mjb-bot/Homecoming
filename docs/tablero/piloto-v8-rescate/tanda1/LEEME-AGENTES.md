# Tanda 1 de la v8: reglas comunes para cada agente que arma maquetas

Sos un agente que arma UNA parte de las maquetas del rediseño v8 de Homecoming (PWA de finanzas para Costa Rica, un solo `app/index.html`). Otros agentes arman otras partes a la vez. El hilo de diseño revisa tu trabajo antes de que lo vea Wil (el dueño).

## Qué es una maqueta acá
CSS (y un JS chico que SOLO mueve o ajusta nodos que ya existen) que se inyecta con Playwright sobre la 7.114 servida en local. No se toca el código de la app. No hay git: no hagás commits ni push.

## Leé primero (en este orden, solo esto)
1. `/mnt/project-files/diseno/v8-piloto/PASE-V8.md` completo: lo aprobado, el sistema, las notas, lo no aprobado.
2. `/mnt/project-files/diseno/v8-piloto/SISTEMA.md`.
3. `lib.js` (arnés), `armar10.js` (modelo de capturas y competencia), `medir10.js` (modelo de prueba que sale con 1 si falla), `lado10.js` (modelo de capturas de antes y después con sus cajas en `.json`), `revisar5.js`, `contraste8.py`, `textos-lib.js` y `textos-prueba.js`.
4. De `MEDIDAS.md` solo la sección «Ronda 10» (buscala con grep; el archivo es largo).
5. Para leer el código de la app: `$HC_SCRATCH/idx-nowebp.html` (la 7.114 sin la línea del arte). NUNCA leás ni imprimás la línea `const WEBP=` de `app/index.html` (pesa megas y te llena el contexto). Si usás grep sobre `w114/app/index.html`, cortá la salida con `cut -c1-300`.

## Cómo correr
```
export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
cd /mnt/project-files/diseno/v8-piloto/ && HC_PUERTO=<tu puerto> bash ./con-servidor-p.sh node tanda1/<tu carpeta>/<script>.js
```
Tu puerto es solo tuyo. No usés `con-servidor.sh` ni el 8114 (lo usa otro agente). Chromium y Playwright ya están; no instalés nada. `require('../../lib')` desde tu carpeta. Tema de día = clase `html.light`.

## Archivos
- TODO lo tuyo va en tu carpeta `tanda1/<tu carpeta>/`: tus `.css`, tus `.js`, `armar.js`, `medir.js`, `lado.js`, `falla.css`, `capturas/`, `lado/`, `datos/`, y `MEDIDAS-<tu carpeta>.md`.
- NO edités ningún archivo fuera de tu carpeta (ni `corredor.css`, ni `vidrio*.css`, ni `lib.js`, ni `MEDIDAS.md`, ni `textos-lib.js`). Si hace falta cambiar uno común, escribí la regla en un archivo tuyo que cargue después y decilo en el informe.
- `/mnt/project-files/` es una carpeta de red: poné la barra final en las rutas, nunca busqués en la carpeta entera, y volvé a leer un archivo unos 10 s después de escribirlo si lo vas a usar.
- No modifiqués `$HC_SCRATCH/w114`.

## Reglas de diseño (de Wil; no se discuten)
- Dirección «Vidrio con crema»: franja índigo arriba con resplandor que se funde a crema; hojas oscuras también de día; bloques de vidrio solo sobre el resplandor.
- Lo que Wil siente que le falta a la app es ORDEN, y le sobra competencia interna. Un dato manda por pantalla. Un solo botón albaricoque por pantalla.
- 7 tamaños de letra (68, 28, 20, 17, 15, 13, 12; más el 22 del título de hoja), 3 radios, 4 pesos, espacios 4·8·12·16·20·24·32. Ningún color nuevo: solo los tokens que ya existen.
- Evitar: degradados morados o azules de adorno, vidrio para todo, tarjetas flotantes para todo, píldoras y radios de más, docenas de cajas iguales, iconos genéricos, emojis como iconos, texto de mercadeo, animación de adorno, cambiar la función para que calce un diseño.
- NINGUNA frase nueva, ninguna cifra nueva, ningún texto cambiado ni quitado. No cambia qué hace cada cosa ni a dónde lleva. Si algo cambia de lugar, anotalo en una lista «qué se mueve» (de dónde a dónde).
- El arte aprobado no se redibuja ni se recorta; se puede escalar entero.
- Zonas de toque de 44 × 44 px o más. Texto 4,5:1 o más (peor píxel, con `contraste8.py`); cosas que no son texto 3:1.

## Qué tenés que entregar
1. La maqueta (tus `.css` y, si hace falta, un `.js` que solo mueve nodos).
2. `armar.js`: capturas de «antes» (7.114 sin v8) y «después» de CADA pantalla o paso de tu parte, en los 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440), de día y de noche, y con sus estados (vacío, con error de validación, con un campo enfocado, con montos largos como ₡1,116,220,000, con un nombre largo). Nombres de archivo claros.
3. `medir.js`, que sale con código 1 si algo falla, en los 9 anchos, día y noche y cada estado: nada fuera de pantalla ni cortado, nada encimado, zonas de toque, contraste, y la prueba de «no se pierde nada»: `textos-lib.js` comparando la 7.114 contra tu maqueta en el mismo estado. La lista de permitidos empieza vacía; cada renglón que agregués lleva su porqué en tus MEDIDAS.
4. Ver fallar cada prueba con una falla a propósito (`falla.css`) y decir qué imprimió.
5. La competencia (a) tamaños, (b) rellenos, (c) negritas o color, (d) acciones, (e) dato principal ÷ texto que le sigue, antes y después, a 440 y a 320.
6. `lado.js`: por cada cambio que Wil tiene que ver, la captura de antes y la de después con la misma caja de recorte (en `lado/<nombre>.json`, en px de CSS), recortadas a la zona que cambia. El hilo de diseño arma con eso la imagen «Antes | Después».
7. `MEDIDAS-<tu carpeta>.md`: tablas cortas con los números, la lista «qué se mueve», lo que no pudiste comprobar con las palabras «no comprobado en X» (iPhone y Safari siempre van ahí), y las dudas.
8. Informe final (tu último mensaje), corto y en español: qué cambiaste, qué decisiones necesitan a Wil (máximo 2, con la opción que recomendás), qué pruebas pasaron con «X de Y», qué no comprobaste, y la hora de inicio y de fin (`date -u` al empezar y al terminar). No inventés números: cada cifra sale de un script.

## Si te trabás
Decilo en el informe. No bajés el nivel de una prueba para que pase. No inventés texto para llenar un hueco.

## Nombres sin marca (Wil, 13 nov 2026, fila P130)
En los datos que inventés para una maqueta (deudas, gastos, ejemplos) NO usés nombres de bancos, tiendas ni marcas. Usá nombres como «Tarjeta», «Tarjeta oro», «Préstamo del carro», «Tarjeta de crédito de la tienda». Los datos de ejemplo que ya trae la app no se cambian en la maqueta (cambiarlos es texto de la app y lo decide Wil); si una foto muestra uno con marca, decilo en tu informe.

## Todo con su espacio (Wil, 13 nov 2026)
Wil vio en «Ya pagué» el cuadrito de color pegado al título (4 px) y dijo: «Quiero que todo tenga siempre su espacio, por más pequeño que sean los píxeles, siempre un pequeñito espacio». Regla que se mide: ninguna cosa con fondo, borde o dibujo (cuadrito, caja, campo, botón, ficha, imagen) queda a menos de 8 px de un texto o de otra cosa distinta, ni arriba ni abajo ni a los lados, en los 9 anchos, de día y de noche. Medí la tinta, no solo la caja. Modelo de prueba: `tanda1/hojas-con-campos/espacio.js` (sale con 1 si algo mide menos de 8). Si encontrás un caso que ya viene así de la 7.114, corregilo en tu CSS y ponelo en tu informe con el antes y el después.

Comprobación general ya hecha (13 nov 04:15Z): `espacio-lib.js` en la raíz de `v8-piloto/` (no la cambiés). Uso: `const { pegados } = require('../../espacio-lib'); const r = await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 });` y `r.pares` trae cada par a menos de 8 px, con «pegado» o «encimado». Ejemplo completo: `tanda1/hojas-con-campos/espacio-todo.js`. Corré esto en cada estado de cada hoja, arriba y con la hoja deslizada hasta abajo. Lo que sea a propósito (por ejemplo una insignia encima de una foto) va en una lista de permitidos con su razón escrita.
Cambio en `espacio-lib.js` (13 nov 04:53Z, compatible): dos partes del MISMO control (el dibujo y el rótulo de un mismo botón, enlace o fila que se toca) son una unidad y su mínimo es 4 px (`minUnidad`); entre cosas distintas sigue en 8 px. Motivo: en la barra de pestañas el dibujo y su rótulo van a 4 o 5 px y eso es correcto.
