# Hojas de leer · tanda 3 · familia (a)

Inicio 02:50:47Z (13 nov). Fin 05:19:21Z. Maqueta sobre la 7.114: la base final de Vidrio con «una sola hoja» (misma lista de CSS que `tanda2/hojas-sobre-hojas/motor.js`, más `vidrio-aviso.css`; `PANT` suma `yv`, `ahorrar`, `bg`) + `leer.css` de esta carpeta. No hizo falta `leer.js`: ningún nodo se mueve.

## Archivos
- `leer.css` — la regla de la familia (un comentario por regla). Alcance: solo estas hojas, por el `data-n` que la 7.114 pone en `#sheet`.
- `comun.js` (hojas, caminos, datos de prueba), `explorar.js` (inventario y vistazo), `medir.js` (prueba, sale con 1), `armar.js` (capturas: es `medir.js` con `CAPTURAS=1`), `partes.js` (fechas y montos partidos, pedido del hilo que construye), `falla.css`, `copiar.sh`.
- Capturas finales: 1182 (`capturas/<hoja>/`, corrida 04:27–05:10Z) + `capturas/partes/` (8, la hoja de una deuda a 360 y 375).
- Capturas: `capturas/<hoja>/antes-<hoja>-<estado>-<ancho>-<dia|noche>.png` (7.114) y `despues-…` (Vidrio + `leer.css`), `-bajada` cuando la hoja se desliza.
- Datos: `datos/` (`explorar-*.json`, `medir-*.json`, `*.log`).

## Inventario (7.114, leído en `idx-nowebp.html` y abierto en la app; `datos/explorar-app-base-390.json`)

| Hoja (clave `data-n`) | Cómo se abre | Hoja o pantalla | Dibujo en la 7.114 | Estados medidos |
|---|---|---|---|---|
| La hoja de una deuda (`hist`) | Deudas › la fila de la deuda (también desde «Pagos de este mes», «Lo que debés…» e «Historial de pagos») | pantalla completa | `envelope`, escondido por la 7.114 | base, nombre largo, muchos pagos, sin pagos |
| Pagos de este mes (`month`) | Hoy › «Ver los 3 pagos del mes» | pantalla | `calendar`, escondido | base, largo, 6 deudas |
| Pagos hasta el {date} (`month`, `shYp`) | Hoy › tarjeta «¿Ya te pagaron?» › «Sí» o «Anotar». Con datos de ejemplo la tarjeta NO sale (`ypBlocked`: `S.demo`); las pruebas llaman `shYp()` | pantalla | `calendar`, escondido | base, largo |
| Historial de pagos (`pays`) | Progreso › «Historial de pagos» | pantalla | no | base, largo, 40 pagos más |
| Tus intereses (`intereses`) | Progreso › «Tus intereses» | pantalla | no | base, sin pagos |
| Tus cuotas (`cuotas`) | Deudas › «Tus cuotas» (con 2 o más compras a cuotas; ejemplo «Compras a cuotas») | pantalla | `cards`, escondido | ejemplo de cuotas |
| Por día (`perday`) | Tu plata › «Por día» | sube desde abajo | `wallet_mini`, SE VE | base |
| Por quincena (`pfquin`) | Tu plata › «Esta quincena…» (con el PRO y la quincena prendida) | sube | no | PRO + quincena |
| Entradas y salidas (`fundlog`) | Progreso › «Entradas y salidas» | pantalla | `piggy`, escondido | base, 30 movimientos más |
| Cuánto del camino llevás (`way`) | Progreso › «Cuánto del camino llevás» (también desde Hoy) | sube | `lamp`, SE VE | base, sin pagos |
| Gastos del año (`yrlist`) | Tu plata › «Gastos del año» | pantalla | no | base, largo, 12 gastos |

Sacadas o no alcanzadas:
- **El recibo de «Hasta que te paguen» no es una hoja en la 7.114.** La cajita de Hoy se llama «Hasta tu día de pago» y su «Ver de dónde sale» (`data-action=until`) lleva a la pestaña Tu plata, donde el recibo es parte de la pestaña (`#mnTop`). No entra en esta familia; sale de la lista.
- **Vacía no existe** en «Historial de pagos», «Entradas y salidas» ni «Gastos del año»: sin pagos, movimientos o gastos la 7.114 no muestra el acceso (corrida `datos/medir-leer-prueba-1.json`: el toque no encuentra el botón). Vacías medidas: la deuda sin pagos, «Tus intereses» sin pagos y «Cuánto del camino llevás» sin pagos.
- Ninguna de la lista tiene campos (0 campos en las 11; `explorar`). «Pagos de este mes» y «Pagos hasta el…» tienen filas que se eligen y el botón albaricoque «Ya pagué»: se quedan en esta familia.
- Otras hojas que solo se leen y NO medí (no están en la lista; falta tiempo): «Lo que te llega al mes» en modo ver (`ing`, pantalla, con «Cambiar»), «Siguiente paso: tres meses» (`savnext`), «Qué podés mover» (`move`), un grupo del PRO y su lista (`bg`, `bgl`), un gasto del PRO (`pf-g`), «Tu álbum» y la hoja de un sticker. Las propongo para una tanda 3b con esta misma regla.
- Hoja sobre hoja: ninguna de estas se abre encima de otra con la regla de la fila 18 (la prueba mira `SH` vacío en cada caso). Desde «Pagos de este mes», «Historial de pagos» y «Lo que debés…» la «›» de una fila abre la hoja de la deuda EN REEMPLAZO (no la medí desde ahí: la abro desde Deudas).
- Datos de ejemplo de la app con marca (no los cambio: es texto de la app): «Préstamo Popular» (ejemplo base) y «Celular en Gollo» (ejemplo «Compras a cuotas») salen en estas capturas.

## La regla de la familia (para que Wil la apruebe)
1. Hoja oscura, título 22/600 (17/600 bajo 390) en una línea, margen 24 px (20 bajo 360).
2. Arriba, una sola cifra manda: 28/700 con su rótulo en mayúscula chica (12) y una frase de 15 debajo. Si la hoja es una lista sin total, manda el título.
3. Todo lo demás va en filas con línea fina: nombre a la izquierda (17), cifra a la derecha (17/500, números del mismo ancho), lo chico debajo (13, tinta suave).
4. Cajita solo para el dato que importa (una por hoja, o ninguna). Las listas van en filas directo sobre la hoja, sin bloque: ni «Sus datos», ni el historial, ni las quincenas llevan caja. Ninguna caja clara: lo elegido se marca con blanco al 12 %; los botones que no son el principal van con borde, sin color de fondo. (Tanda 3b: lo prueba `medir.js` con `VER=deuda2`, «regla 4».)
5. Un solo botón albaricoque («Ya pagué») o ninguno. Verdes y colores de deuda, en su tono de noche.
6. Sin dibujo. Todo con su espacio: 8 px o más entre cada cosa y un texto. Ningún texto, cifra ni lugar cambia.

## Qué cambió, hoja por hoja (contra la 7.114 con la base Vidrio)
La base Vidrio ya les daba el fondo oscuro y el título. `leer.css` cambia lo de la tabla. «Vidrio sin leer.css» falla en 48 de 48 casos a 390 (día y noche, `datos/medir-base.log`): 138 fallas.

| Hoja | Qué cambió (7.114 → después) | Dato que manda |
|---|---|---|
| Una deuda (tanda 3, `leer.css`, queda como «despues-viejo») | margen 22 → 24; cifras de «Sus datos» con números tabulares | «₡280,000 Pagaste en total» (28). No calzaba: el saldo iba en una fila de 17 |
| Una deuda, «saldo arriba» (3b, + `leer-deuda.css` + `leer-deuda.js`) | «Sus datos» sin bloque (rótulo y «Cambiar» a la derecha, filas sobre la hoja); la fila «Saldo» pasa a la única cajita: rótulo 12/600 mayúscula, «₡620,000» 28/700 (mismo nodo, mismo lugar); historial sin bloque; «₡280,000 / Pagaste en total» 28 → 20/700; fechas y partes con «·» enteras (espacios duros) | «Saldo ₡620,000» (28) |
| Pagos de este mes / hasta el {date} | cifra 33,6 → 28; «Por pagar» 14/650 → rótulo 12/600; cifras de fila 16/700 → 17/500; fila elegida celeste claro (letra ilegible, 1,13:1) → blanco 12 % con borde; «Recordármelos en el calendario» celeste → borde; margen 24 | «Por pagar ₡520,000» |
| Historial de pagos | 33,6 → 28; cifras de fila 17/650 → 17/500; margen 24 | «₡825,000 Pagaste en total» |
| Tus intereses | 33,6 → 28; **la segunda cifra grande («Con tu plan te ahorrás en intereses ₡2,340,015») baja a 20/700** para que mande una; su rótulo 14/650 → 12/600; margen 24 | «₡331,949» |
| Tus cuotas | la cajita «Al mes» celeste (letra 1,14:1) → bloque de la hoja, cifra 28; «Entendido» índigo lleno → botón con borde; cifras 17/650 → 17/500; margen 24 | «Al mes ₡115,000» |
| Por día | 31,2 → 28; «Redondeado» 14/650 → rótulo 12; cifras de fila tabulares; dibujo sale (fila 14, ya lo hacía la base) | «₡1,300 por día» |
| Por quincena | «Del 1 al 15» a 7,0 px de la raya de su fila → 12 px; dos cajas de papel con letra crema (1:1, no se leían) → dos bloques de la hoja con filas; «Del 1 al 15» rótulo 12; cifras 17/650 → 17/500 | ninguno (dos bloques iguales): no calzaba |
| Por quincena, sin cajas (3b, + `leer-quincena.css`) | los dos bloques se van: cada quincena es su rótulo (12/600 mayúscula) y tres filas sobre la hoja; «Queda» 17/700; 24 px entre las dos | ninguno: lista de dos grupos, manda el título |
| Entradas y salidas | dos cajitas celestes (letra ilegible) → «Lo que ya tenías» en fila y «Tenés hoy» en bloque con 28; «+₡60,000» verde de día (1,9:1) → verde de la hoja; «Deshacer el último» → borde; margen 24 | «Tenés hoy ₡1,800,000» |
| Cuánto del camino llevás | cifras de la frase 17/650 → 17/600; barra verde de día (1,15:1 contra el riel) → verde de la hoja; la frase a 6,3 px de la raya de la primera fila → margen 16; dibujo sale | ninguno de texto: manda la barra; **no calza del todo** |
| Gastos del año | margen 24; cifras 17/650 → 17/500 tabulares | lista: manda el título |

Qué se mueve: nada. En «Entradas y salidas» «Lo que ya tenías» deja de ser cajita y pasa a fila en el mismo lugar (arriba de «Tenés hoy»); no cambia el orden.

## Pruebas
Corrida final `armar.js` (= `medir.js` con capturas), 04:27–05:10Z, `datos/medir-leer.json` y `datos/armar-final.log`: **PASA, 432 de 432 casos** (11 hojas, 6 grupos de datos, 9 anchos, día y noche; 168 de ellos también deslizados hasta abajo). Cada prueba, X de Y casos:

| Prueba | Resultado |
|---|---|
| 1 nada fuera, cortado ni encimado (revisar5.js), arriba y deslizada; 0 errores de consola; ninguna hoja debajo | 432 de 432 |
| 2 toques de 44 × 44 | 432 de 432 |
| 3 título en una línea, 22/600 desde 390, 17/600 abajo | 432 de 432 |
| 4 un albaricoque o ninguno | 432 de 432 |
| 5 el dato es el único texto más grande (sin dato: el título) | 432 de 432 |
| 6 letra del sistema (tamaños y pesos) | 432 de 432 |
| 7 margen 24 (20 bajo 360) | 432 de 432 |
| 8 cifras de fila tabulares y a la derecha (≤ 44 px del borde de su fila, el lugar de la «›») | 432 de 432 |
| 9a contraste del texto, peor píxel (600 fotos) | 600 de 600; peor 5,59:1 («Por pagar», «Pagos hasta el…», largo, 320, día, deslizada) |
| 9b lo que no es texto ≥ 3:1 | 432 de 432; peor 3,95:1 (borde de la fila elegida, «Pagos de este mes», 320, día) |
| 10 no se pierde nada (permitidos vacía) | 432 de 432; aparte, 54 casos con «dibujo que Wil aprobó quitar» (los de «Por día» y «Cuánto del camino llevás», las dos que suben y traían dibujo) |
| 11a todo con su espacio, `espacio-lib.js` común | 432 de 432 con 2 permisos (abajo) |
| 11b todo con su espacio, rayas de un borde y relleno (de esta carpeta) | 432 de 432 |

Permisos de «todo con su espacio» (`medir.js`, `PERMITIDO_ESPACIO` y `PERMITIDO_BAJADA`): (1) `i | i`, los dos pedazos de la barra de proporción de «Pagaste en total» (`.mx-split`, 2 px entre colores, igual en la 7.114): es un dibujo, no dos cosas; 96 veces. (2) Solo con la hoja deslizada: la barra de arriba de las pantallas completas («‹ Atrás») es opaca y se queda pegada; lo de abajo pasa por debajo a propósito. Arriba, sin deslizar, no se permite.

Fallas a propósito (`falla.css`, 390, día; `datos/medir-falla.log`): sale con 1, **50 fallas en 23 de 24 casos** (corrida con la prueba final, 05:15Z). Cada renglón se ve: «Por pagar» escondido → «NO IGUAL A LA 7.114: faltan txt: Por pagar (×3)»; cifras sin tabular → «cifras de fila sin tabular… tab:false»; dos cifras de 28 en «Tus intereses» → «el dato «₡331,949» (28) no es el único más grande»; tinta de día en «Cuánto del camino» → contraste 1,74–1,79; filas de 30 px → «zonas de toque chicas yearly-view 342×30» y encimado; margen 12 → «margen 12/24»; borde casi transparente → «no-texto bajo 3:1 borde Deshacer el último 1.2»; 31 px → «letra fuera del sistema 31/700»; título angosto → «título en 3 líneas»; cuadrito de color pegado a «Azul» → «espacio-lib: span.dc-dot | «Azul» -6 px h encimado» y la de esta carpeta ««Azul» / .dc-dot encima». Antes de los arreglos de espacio, `medir.js` falló de verdad (6 de 48 casos, `SUFIJO=espacio2`): «· 2% pagado» a 6,3 px y «Del 1 al 15» a 7,0 px.
La base Vidrio sin `leer.css` (390, día y noche, `datos/medir-base.log`): FALLA, 138 fallas en 48 de 48 casos.

## Todo con su espacio (Wil, 13 nov)
- Cuadritos de color al lado de nombres: en la hoja de una deuda («Color ● Azul») el cuadrito de 12 × 12 queda a 8 px de «Azul» en 7.114 (14 × 14), base y después, a 390 y 320 (`datos/cuadritos.log`). Los puntos de «Bajó la deuda» / «Intereses» del historial son `::before` con `gap:8px` (CSS de la 7.114): ninguna de las dos comprobaciones mide pseudo-elementos (`espacio-lib` tampoco); lo leí en el CSS, no lo medí. «Pagos de este mes» no tiene cuadritos.
- Arreglados en `leer.css` (regla 6): «Cuánto del camino llevás» 6,3 → ≥ 8 (margen 16) y «Por quincena» 7,0 → ≥ 8 (12 bajo el rótulo).
- Lo que `espacio-lib.js` no ve y la de esta carpeta sí: rayas de un solo borde entre filas (los dos casos de arriba eran texto contra la raya de la fila siguiente). Se lo paso al hilo de diseño, sin tocar la librería.

## Fechas y montos partidos (pedido del hilo que construye, `partes.js`, `datos/partes.log`)
- (1) «Historial de pagos» y «Pagos de este mes»/«…hasta el…»: filas directo sobre la hoja, SIN bloque (en la 7.114 y en la maqueta). **La hoja de una deuda sí**: su «Historial de pagos» va dentro de un bloque de vidrio (`.cr-bloque` de la base Vidrio, no de `leer.css`).
- (2) En esa hoja, con la maqueta: a 320 se parten «5 de setiembre de 2026» y «5 de agosto de 2026» y queda solo «intereses ₡25,569»; a 360 se parte «5 de setiembre de 2026» y quedan solas «intereses ₡22,136» e «intereses ₡25,569»; a 375 quedan solas las dos «intereses…». Desde 390 nada. En la 7.114 (sin bloque) también pasa a 320 y a 360 («intereses ₡25,569»), menos. Captura: `capturas/partes/leer-deuda-360-bajada.png` (y 375; `app-…` es la 7.114). Las demás hojas: nada partido en los 9 anchos.
- **Hecho en la tanda 3b** (abajo). Lo que decía antes: sacar las filas del historial de la deuda del bloque y `white-space:nowrap` por parte, con el «·» al final de la primera. Ojo: «por parte» en CSS necesita un nodo por parte; hoy «Bajó ₡117,864 · intereses ₡22,136» es UN nodo de texto, así que eso es cambio de marcado en la app (o un `leer.js` que parta el nodo, que no hice).

## Tanda 3b · la hoja de una deuda «saldo arriba» y «Por quincena» sin cajas (05:21:46Z – 06:15Z)
Archivos nuevos: `leer-deuda.css`, `leer-deuda.js`, `leer-quincena.css` (van después de `leer.css`; versión `deuda2` en `comun.js`), `armar2.js` (capturas y altos), `falla2.css`. `leer.css` no cambió: la versión de la tanda 3 sigue como «despues-viejo».

**Pruebas** (`medir.js`, `VER=deuda2 SOLO='deuda-|quincena-'`, 9 anchos, día y noche, las 4 de la deuda y la quincena con el PRO; `datos/medir-deuda2.log` y `.json`): **PASA, 90 de 90 casos**, las 11 pruebas de arriba más tres nuevas: «regla 4» (deuda: 1 cajita como mucho; quincena: 0), «Queda» en 17/700 y 24 px entre las quincenas. «No se pierde nada» con la lista de permitidos vacía. `espacio-lib` con sus 4 px entre dos partes de un mismo control y mi revisión de rayas. Peor contraste de texto: 7,55:1 («Saldo» 12 px, 320, día).
- Fallas a propósito (`FALLA=1 FALLA_CSS=falla2.css`, 390, día; `datos/medir-falla2.log`): **5 fallas en 2 de 2 casos**: «regla 4: 2 cajas (máx 1) dv… runway «Saldo₡620,000»»; «el dato «₡620,000» (17) no es el único más grande (máx 22)»; «sin su espacio: «Sus datos» a 0.0 px del borde left de .dv…»; ««Queda» no va en 17/700 [400/17px…]»; «entre las dos quincenas 80 px (debe 24)».
- Altos (`armar2.js`, `datos/armar2.log`, `datos/altos2.json`; `scrollHeight` de `#sheetBody`, igual de día y de noche). Antes = 7.114 · viejo = tanda 3 · después = 3b:

| Hoja, estado | 440 y 390 | 360 | 320 |
|---|---|---|---|
| Deuda base y nombre largo | 791 · 888 · **851** | 812 · 944 · **847** | 858 · 968 · **907** |
| Deuda muchos pagos | 2031 · 2056 · **2019** | 2220 · 2448 · **2015** | 2485 · 2688 · **2411** |
| Deuda sin pagos | 380 · 476 · **479** | 406 · 499 · **502** | 406 · 499 · **502** |
| Por quincena | 299 · 474 · **434** | 299 · 470 · **430** | 299 · 470 · **430** |

  «Por quincena» queda 40 px más baja que la de la tanda 3 en los 8 casos (la prueba pide no más alta: PASA; con `falla2.css` FALLA: «490 > 474 px», `datos/armar2-falla.log`). Sigue más alta que la 7.114 (299), que tenía letra más chica y filas sin rayas. La deuda sin pagos queda 3 px más alta que la tanda 3 (la cajita del saldo con su margen ocupa más que la fila que era).
- Fechas y montos partidos (`partes.js`, `VERS=app,leer,deuda2 HOJAS=deuda DESDE=360`, `datos/partes-deuda2.log`): `deuda2` **nada partido de 360 a 440**, historial sin bloque. **A 320 queda partida «5 de setiembre de 2026», entre palabras** («…de / 2026»; no se le ponen espacios duros a 320 porque no cabe al lado del monto y la regla `overflow-wrap:break-word` de `#sheet` la partía dentro del año, «202 / 6»). Las partes con «·» quedan enteras a 320. La prueba sale con 1 por la versión de la tanda 3 (360: fecha y dos «intereses…»; 375: dos «intereses…»).
- Sin `leer-deuda.js` (`SIN_PARTES=1`, `datos/partes-falla.log`): de 360 a 440 tampoco se parte nada con estos datos (lo que lo arregla ahí es sacar el bloque, que da más ancho); a 320 se parten la fecha y las dos «intereses ₡22,136» / «intereses ₡25,569». O sea: el JS solo se nota a 320 con estos datos. Con montos más largos podría hacer falta antes; no lo medí.
- Capturas (`armar2.js`, 440, 390, 360 y 320, día y noche; pantalla y `-completa` con todo el alto): `capturas/deuda2/` (192: antes, despues-viejo y despues × 4 estados) y `capturas/quincena2/` (48).
- **Cómo se hizo el «·» y por qué así.** En la maqueta, `leer-deuda.js` cambia, dentro del MISMO nodo de texto, los espacios de cada parte por espacios duros (U+00A0) y el espacio antes del «·» también: el «·» queda pegado al final de la primera parte y la línea solo puede bajar después del «·». No envuelve partes en nodos nuevos porque eso cambiaría la lista de «no se pierde nada»; `textos-lib` trata el espacio duro como espacio. **En la app es cambio de marcado** (un nodo por parte con `white-space:nowrap`), ya hecho en la rama del hilo que construye (prueba `v8/partes.cjs`).

## Lo que habría que cambiar en la app de verdad (no es solo CSS; no lo arreglé)
- 3b: el saldo en cajita es solo CSS (`#dvRows .runway:first-child`); en la app conviene una clase propia en esa fila en vez de depender de que sea la primera. Las partes con «·» y la fecha entera: marcado (arriba).
- Nada de esta familia necesita mover nodos: todo es estilo. En la app conviene una clase por familia en vez de `data-n` y `:is()`.
- `.sheet.full` trae 22 px de la 7.114: pasa a 24 (20 bajo 360) en TODAS las pantallas completas (ya decidido en el PASE §6).
- Dentro de la hoja oscura hay que redefinir los tokens que la app calcula con valor de día: `--green` (lo usan `.ok` y `.bar i`), `--accent-soft` (fila elegida, `.cajita`, `.btn.soft`), `--cta` (el «Entendido» de «Tus cuotas», `.btn` sin clase), el papel de `.pf-qbox`. Es la misma lección de `hc-campos.css` regla 1.
- Ojo al construir: `font:` con `!important` pone `font-variant-numeric` en `normal`; las cifras perdían lo tabular sin que se viera (lo halló la prueba).
- «Pagos hasta el {date}» no se puede ver con datos de ejemplo (la tarjeta está bloqueada con `S.demo`); para probarla en la app hace falta un estado sin `demo`.

## No comprobado
- No comprobado en iPhone ni en Safari (`:is()`, desenfoque, números tabulares de la fuente).
- Lo que no es texto se mide con los colores declarados mezclados sobre el color sólido de la hoja, no por píxel (el brillo de la hoja lo cambia poco).
- «Pagos hasta el…» abierta llamando `shYp()`, no tocando la tarjeta.
- La hoja de la deuda abierta desde otras hojas (en reemplazo), y las hojas de la lista «no medí» de arriba.
- Competencia (a–e) no medida en esta tanda (el encargo no la pide).
- Las capturas y medidas usan la fuente embebida en Chromium; el ancho de las fechas en iPhone puede cambiar dónde se parten.
