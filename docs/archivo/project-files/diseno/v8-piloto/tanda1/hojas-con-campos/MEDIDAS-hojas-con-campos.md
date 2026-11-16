# Hojas con campos · tanda 1 · «Anotar un pago extra» y «Ya pagué»

Inicio 20:28:11Z (12 nov). Maqueta sobre la 7.114: la config final de `armar10.js` + `vidrio-titulo-hojas.css` (común, del hilo de diseño) + lo de esta carpeta.
Las dos hojas suben desde abajo (no están en `PANT`; no son `#sheet.full`). «Ya pagué» no tiene dibujo en la 7.114; «Anotar un pago extra» tiene `wings` (avión de papel y libros).

## Archivos
- `hc-campos.css` — la regla de la familia. `hc-campos.js` — solo baja la letra del monto de «Ya pagué» a 28 (y 20) si a 36 no cabe (`₡1,116,220,000` a 320 se cortaba).
- `hc-dibujo-al-lado.css` (recomendada) · `hc-dibujo-arriba.css` · «Sin dibujo» = la maqueta de hoy.
- `comun.js`, `recorrido.js` (estados por toques reales), `medir.js` (prueba, sale con 1), `armar.js` (competencia y texto de ejemplo), `dibujo.js` + `dibujo.py` (parte 2), `bordes.py` (lo que no es texto), `partes.py` (texto por parte), `lado.js`, `falla.css`.
- Capturas: `capturas/extra/`, `capturas/pago/` (antes = 7.114 y `al-lado-…`, 9 anchos, día y noche, cada estado, `-bajada` si desliza; 924 archivos, 235 MB), `capturas/opciones/` (las 5 versiones a 320×568, 375×667, 390×844, 440×956), `lado/` (11 cambios, antes|después con la misma caja, `.json` al lado).
- Datos: `datos/*.json` y `*.log`. Fotos de contraste: `tmp-al-lado*/` (intermedias; se pueden borrar).

## La regla de la familia (para las otras hojas con campos)
1. Dentro de la hoja oscura se vuelven a poner los tokens que la app calcula en `:root` con valor de día: `--cta`→`--cr-indigo` de la hoja, `--accent-soft`→`--cr-hair`, `--faint`→`--cr-muted`, `--red-text`/`--cr-red`→#F47C7C (rojo de noche), `--line`→`--cr-field`.
2. Título: el de `vidrio-titulo-hojas.css` (22/600 desde 390, 17/600 abajo). La frase bajo el título, 15/20 tinta suave; las frases bajo un campo, 13/18 tinta suave.
3. Manda el monto que escribís: 68 en «Ya pagué» (aprobado), 28/700 Bricolage en los demás montos principales; su rótulo en rótulo (12/600, mayúscula). Los demás rótulos de campo, 15/600 en la tinta de la hoja, sin mayúscula.
4. Todo campo y menú: 52 de alto, relleno `--cr-block`, borde 1,5 `--cr-field`, radio 12, de borde a borde. Filas de dos campos: grid 1fr 1fr, gap 12, alineadas abajo.
5. Foco: borde `--cr-indigo` + anillo 3 px `--cr-hair`. Error: borde del campo en `--red-text` mientras su aviso existe; el texto del aviso en `--cr-ink` 13/600 (ver «contraste»).
6. Controles nativos con `color-scheme:dark` (flecha, lista); la fecha con `color-scheme:light` y el calendario invertido (si no, el pedazo marcado sale crema sobre celeste, 1,55:1).
7. Lo que da la cuenta (cajitas «Bajó la deuda»/«Horas a casa») va en filas como en «Ya pagué»: línea punteada arriba, rótulo + cifra 20/700, horas en verde.
8. Un solo botón albaricoque (el que guarda), 56 de alto, píldora. Botones suaves (`.btn.soft`): relleno `--cr-block`, letra `--cr-ink`, borde `--cr-field`.
9. Dibujo de la 7.114 (si la hoja lo tiene): 64 × 48, a la derecha en la línea del título; lo que sigue va debajo de borde a borde (`clear:right`).
10. Nada se mueve de nodo; ningún texto nuevo.

## Qué cambia (lo que Wil va a ver)
- «Anotar un pago extra»: título 22/700 serif → 22/600 (17/600 bajo 390); la frase 17 → 15 tinta suave; «Monto» pasa a rótulo en MAYÚSCULA (estilo; la prueba no lo cuenta); el monto escrito pasa de 17 a 28/700; «¿A qué deuda fue?» y «Fecha» 17/550 → 15/600; las dos cajitas celestes pasan a dos filas (antes en la maqueta de hoy eran celeste de día con letra crema, ~1,1:1); el botón pasa de índigo a albaricoque; el dibujo vuelve (más chico, al lado del título).
- «Ya pagué»: título 28/400 → 22/600 (común); campos de la parte «Cambiar intereses o fecha» con la misma regla; el monto largo baja a 28 a 320 en vez de cortarse. «TOTAL PAGADO» ya venía en mayúscula de la base v8.
- Avisos de error: de rojo a crema 600, con el borde del campo en rojo.
- Qué se mueve: nada (ningún nodo cambia de lugar). Observación: en «Anotar un pago extra» el aviso de error sale debajo de «Fecha», lejos de «Monto» (así lo pone la app); moverlo sería un cambio de lugar y no lo hice.

## Parte 2 · el dibujo en «Anotar un pago extra»
Px desde arriba de la pantalla, como abre (`datos/dibujo.json`; día y noche iguales):

| | 320×568 campo / botón (abajo) | 375×667 | 390×844 | 440×956 | botón a la vista sin deslizar |
|---|---|---|---|---|---|
| 7.114 | 277 / 833 | 260 / 701 | 377 / 822 | 489 / 934 | no a 320 ni 375; sí a 390 y 440 |
| «Sin dibujo» (maqueta de hoy, referencia, no recomendable) | 216 / 753 | 226 / 674 | 368 / 820 | 480 / 932 | igual |
| regla sin dibujo (control) | 202 / 692 | 212 / 702 | 330 / 820 | 442 / 932 | igual |
| «Dibujo al lado del título» (64×48) | 214 / 704 | 224 / 714 | 330 / 820 | 442 / 932 | igual |
| «Dibujo arriba, como hoy» (96×72, la frase lo rodea) | 222 / 712 | 232 / 722 | 330 / 820 | 442 / 932 | igual |

- Al lado: 12 px más abajo que sin dibujo a 320 y 375; 0 a 390 y 440 (la hoja crece hacia arriba). Arriba: 20 px; la frase pasa a 3 líneas a 320 y 375. En ninguna el dibujo toca texto ni campos; el título va en 1 línea en todas.
- El botón no se ve sin deslizar a 320×568 ni 375×667 en ninguna versión (tampoco en la 7.114).
- Contraste del dibujo (`dibujo.py`). En la hoja oscura de día se ve la **versión de día** (la app elige por tema, `isDark()`). Se lee por los rellenos: 54 % de sus píxeles llegan a 3:1 (al lado; 53 % arriba), contra 55 % en la 7.114 de día sobre crema y 59–60 % en la 7.114 de noche. Lo que se pierde es la línea de tinta #252B3A: 1,18:1 contra la hoja (en la 7.114 de día 11,98:1). Es lo mismo que ya pasa en la 7.114 de noche (tinta 1,29:1). Solo como dato: la versión de noche puesta de día daría 58 % (tinta 1,19); no la armé.
- **Recomiendo «Dibujo al lado del título»**: devuelve el dibujo que el spec dice que se queda y baja el primer campo solo 12 px (0 desde 390), contra 20 px y una línea más de frase con «arriba». Además deja la frase de borde a borde, como las demás hojas.

Prueba de «no se pierde nada» (`textos-lib.js`) en la recomendada: igual a la 7.114 en los 342 casos, con la lista de permitidos vacía (el dibujo cuenta). Con `falla.css` (que vuelve a esconder el dibujo) lo ve: «faltan dibujo: img | 94711-ev4tjv».

### Hojas de la 7.114 con dibujo (leído en `idx-nowebp.html`; solo la lista)
Se ve hoy (hoja que sube desde abajo): «Anotar un pago extra» (wings) · «Por día» (wallet_mini) · «Qué podés mover» (coins_move) · «¿Querés ahorrar? Acá te ayudo» (piggy) · la siguiente meta del ahorro, `shSavNext` (piggy) · «Cuánto del camino llevás» (lamp) · «¿Cuál me conviene?» (calc) · un gasto del año, «¿De cuál {mes}…?» y «Ya anotaste…» (receipt, 3 hojas) · «Lo básico» (wallet_mini). Son 12 hojas.
Lo traen en el código pero la 7.114 lo esconde (pantallas completas, `#sheet.full .card-art{display:none}`, spec 6af): «Pagos de este mes» y «Pagos hasta el {fecha}» (calendar) · «Tus cuotas» (cards) · «Lo que debés, deuda por deuda» (tendedero) · «Entradas y salidas» (piggy) · historial de una deuda (envelope) · «¿Y si…?» (umbrella) · «Ajustes» (key). Fuera de hojas: la pantalla de Ajustes (key), tarjetas de Hoy, Deudas y Tu plata, bienvenida y Armá tu plan.

## Contraste dentro de la hoja oscura (recomendada, 9 anchos, día y noche, cada estado, arriba y deslizada)
Texto, peor píxel (`partes.py`, ver `datos/partes-texto.json`): peor caso por parte, día / noche: título 7,03 / 8,81; rótulo de campo 9,14 / 11,44; texto en el campo 7,78 / 8,04; frase pequeña 4,79 / 5,82; aviso de error 4,55 / 5,42; rótulo de fila 8,36 / 9,67; «Cambiar…» 10,58 / 12,65; montos 6,56 / 8,23; botón 7,79 / 7,79. Todo ≥ 4,5:1. Antes: fecha enfocada 1,55:1 (arreglada; 36 de 36 pasan) y aviso rojo 4,27:1 (arreglado a crema). La corrida nueva de avisos quedó a medias (320 y 360 hechos, 0 fallas; 375 a 440 sin correr), así que el 4,55 de 390 puede venir de la corrida vieja con letra roja. Margen corto: se mira en iPhone.
Lo que no es texto (`bordes.py`, 1086 medidas, peor):

| | día | noche |
|---|---|---|
| borde del campo | 3,88 | 4,19 |
| borde enfocado | 3,98 | 4,33 |
| borde con error | 5,29 | 6,48 |
| flecha del menú | 8,00 | 9,97 |
| calendario de la fecha | 6,05 | 7,33 |
| texto de ejemplo (placeholder, «0» puesto solo para medir) | 6,72 | 8,50 |

Botones de elegir (los que se marcan): no hay en estas dos hojas. Enlaces: no hay; la fila «Cambiar intereses o fecha» va en la tinta de la hoja.
Ojo: el foco cambia poco el borde contra la hoja (3,98 vs 3,88); lo que más se nota es el color (índigo claro) y el anillo.

## Competencia (440 y 320, de día, como abre; `datos/armar.json`)
| | a | b | c | d | e |
|---|---|---|---|---|---|
| Extra 7.114 440 / 320 | 3 / 2 | 4 / 1 | 6 / 1 | 1 / 0 | 22÷17 = 1,29 (título) |
| Extra hoy 440 / 320 | 3 / 3 | 6 / 4 | 6 / 3 | 1 / 0 | 1,29 / «—» 22 ÷ título 17 |
| Extra recomendada 440 / 320 | 6 / 5 | 5 / 4 | 9 / 6 | 1 / 0 | título 22 ÷ «—» 20 = 1,10 / «—» 20 ÷ título 17 = 1,18 |
| Pago 7.114 440 / 320 | 5 / 5 | 3 / 2 | 11 / 9 | 2 / 1 | 36÷32 = 1,13 |
| Pago recomendada (= hoy) 440 / 320 | 7 / 6 | 3 / 2 | 12 / 11 | 2 / 1 | 68÷28 = 2,43 / 60÷28 = 2,14 |

Lo honesto: en «Anotar un pago extra» vacío, lo más grande es el «—» de las filas (20), que a 320 le gana al título (17). Cuando escribís, manda el monto (28). Suben los tamaños distintos (3 → 6) y las negritas (6 → 9) por los rótulos en mayúscula y las filas.

## Pruebas
- `medir.js` (VER=al-lado, 9 anchos × día/noche, 19 estados por ancho y tema: 342 casos; arriba y deslizada): revisión, toques, altos, filas de dos, borde a borde, un albaricoque, título, monto manda, dibujo, textos, menú. 0 fallas fuera de contraste. Contraste: 14 fallas, 13 del pedazo de fecha (arreglado; `medir-enfocado.log`: PASA 36/36) y 1 aviso rojo (arreglado; corrida `medir-avisos.log`).
- `VER=arriba` en «abre» y «largo»: `medir-arriba.log`.
- Fallas a propósito (`FALLA=1`, 390, día y noche): 226 fallas; cada renglón de `falla.css` se ve: dibujo que falta (textos), frase escondida (textos), rótulos #53596A (contraste 1,85–2,49), fecha a 40 px (alto y toque), borde del menú (1,8:1), filas fuera (revisión y borde a borde), botón de 36 (toque).
- Menú con un nombre de 30 letras a 320: no cabe (246 > 222 px), igual que en la 7.114 (249 > 224); el menú nativo no parte líneas.

## No comprobado
- No comprobado en iPhone ni en Safari: fecha y menú nativos (en iPhone abren su propio selector; `color-scheme`, `::-webkit-calendar-picker-indicator` e `invert` no medidos ahí), `:has()`, desenfoque.
- El estado «¿Pagaste todo?» (botones de elegir) no se alcanzó.
- La letra del monto de «Ya pagué» baja en pasos de 4 (corredor.js: 68, 64…40); 64, 60, 52, 48, 44, 40 no son tamaños del sistema. Viene de la base v8.
- Las capturas con `clip` de Playwright pintan mal el desenfoque (se ve lo de atrás); por eso `lado.js` y `dibujo.js` recortan de la foto entera.

## Después del voto de Wil (hilo de diseño, 13 nov 2026)
- Wil votó «Sin dibujo en ninguna hoja» (13 nov 01:41:50Z). El punto 9 de «La regla de la familia» (dibujo de 64 × 48 al lado del título) YA NO VALE: las hojas van sin dibujo. La versión que se construye es `campos-sin-dibujo` (solo `hc-campos.css` + `hc-campos.js`).
- Corrida completa `VER=campos-sin-dibujo SUFIJO=voto` (01:57–02:20Z, `datos/medir-campos-sin-dibujo-voto.json`): 342 casos; 162 fallas, todas «faltan dibujo: img», una por cada caso de «Anotar un pago extra». Ninguna otra falla. Es la pérdida que Wil aprobó.
- Corrida `VER=al-lado CAPTURAS=1` (01:26–01:55Z, `datos/medir-al-lado.json`): 342 de 342.
- `FALLA=1 VER=al-lado ANCHOS=390` otra vez con la prueba y el CSS de hoy (02:48Z, `datos/medir-falla-13nov-0248Z.log`): sale con 1, 226 fallas.
- Nombres sin marca (Wil, P130): `NOMBRE_LARGO` de `comun.js` pasó de «Tarjeta del Banco Nacional Oro» a «Tarjeta de crédito de la tienda» (02:22Z). Las dos corridas de arriba usaron el nombre viejo. Con el nuevo, `SOLO=nombre SUFIJO=nombre` (`datos/medir-campos-sin-dibujo-nombre.json`): 36 casos, 18 fallas, todas el dibujo.
- La frase bajo el título queda en 15/20 y `.yp-note` no cambia: la fila «Ayuda bajo un campo 17 → 13» de la página vale solo para la ayuda bajo un campo.
- Página para Wil: `pagina/` (`campos.json`, `TARJETA.md`).

## Todo con su espacio (13 nov 2026, después del voto)
Wil, 13 nov 03:30:33Z: en «Ya pagué» «el cuadrito está pegando con el texto de arriba… Quiero que todo tenga siempre su espacio».
- Medido antes: 4 px entre el título y el cuadrito de color, en los 9 anchos, de día y de noche (`espacio.js`, FALLA: 18; capturas del antes solo en el scratchpad, la salida de texto del antes no se guardó).
- Arreglo: última regla de `hc-campos.css` (`h3+.yp-n{margin-top:12px}`). Después: 12 a 13 px, PASA (`datos/espacio-despues-13nov.txt`).
- `medir.js` con `VER=campos-sin-dibujo SOLO=pago` después del arreglo: PASA, 180 casos, 0 fallas (03:58Z).
- Wil vio el antes y el después: «Quedó apenas, super» (03:59:16Z).
- Comprobación general `espacio-todo.js` (usa `../../espacio-lib.js`): las dos hojas, 8 estados más «Cambiar intereses o fecha» abierto, 9 anchos, día y noche, arriba y deslizada: **396 casos, 0 pares a menos de 8 px** (`datos/espacio-todo-13nov.txt`, 04:51Z). Vista fallar con `SIN_ARREGLO=1`: «4 px · pegado · span.cr-ficha | «Ya pagué»». Los pares más justos miden 8 px (rótulo contra su lista; «₡» contra su campo).
- Límites: no mide el relleno de un texto contra el borde de su propia caja ni las rayas de un solo borde entre filas. La escribió el mismo que hizo el arreglo. No comprobado en iPhone.
