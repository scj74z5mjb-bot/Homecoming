# Tanda 1 · bienvenida y preguntas de entrada · medidas

12 nov 2026, de 20:21 a 21:40 UTC; arreglo de la escena a 360, de 21:40 a 22:09 UTC (ver «Ronda 2»). Maqueta sobre la 7.114 servida en local (puerto 8121), con la maqueta aprobada de las pestañas debajo (`corredor.css`, `vidrio*.css`, `corredor.js`, `hojas-detalle.js`, `ayuda.js`, `anillo-centro.js`, el mismo orden de `armar10.js`).
Todas las cifras de abajo salen de `datos/armar.json`, `datos/medir.json`, `datos/medir-falla.json` y `datos/medir-casa-sobre-crema.json`.

## Archivos

| Archivo | Qué es |
|---|---|
| `bienvenida.css` | la maqueta. Todo bajo `body.onb-first`, así «Armá tu plan» (que usa las mismas clases `.onb` pero sin `onb-first`) no se toca |
| `bienvenida.js` | agrupa nodos que la app ya pintó en `.bv-franja` y `.bv-bloque`, pone `--cr-glow-h` (como `corredor.js`) y ajusta el tamaño del número de las horas (68 → 36 de 2 en 2) y de lo que se escribe (montos 20/17, nombre 17/15/13). No escribe texto ni cifras |
| `comun.js` | el recorrido por el camino real (botones por nombre, `#onbIn`, `#onbDay`, como `lib.js`, `vacio`) y sus estados |
| `armar.js` | 882 capturas (antes, después y «casa sobre crema») en `capturas/`, y la competencia en `datos/armar.json` |
| `medir.js` | la prueba; sale con 1 si algo falla. `FALLA=1` carga `falla.css`; `CAMINO=casa-sobre-crema` mide la otra bienvenida |
| `falla.css` | 8 fallas a propósito, una por prueba |
| `lado.js` | 14 pares antes/después con la misma caja en `lado/` (`<caso>-antes.png`, `<caso>-despues.png`, `<caso>.json`) |
| `explorar/` | borradores míos de mirar; no son entregables |

Archivos comunes: no se cambió ninguno. `textos-lib.js` se usa tal cual (incluida la versión de las 20:25Z que cuenta dibujos).

## Qué cambia

1. **Bienvenida, recomendada: «Casa sobre la franja índigo».** La barra de arriba va sobre índigo como en las pestañas. La escena de la calle vuelve a ir de borde a borde: la base v8 le ponía 20 px de margen. Debajo, sobre índigo y en blanco, van el título (28/400), la bajada (15/400), la promesa (15/600) y «Empezar», el único albaricoque (56 de alto, píldora). Siguen, en blanco y sin caja, «Ver con datos de ejemplo» (17/600), «Ya uso Homecoming en otro teléfono» (15/500, subrayado) y la línea de privacidad (13). El índigo se funde a crema 32 px después de la última línea.
2. **Bienvenida, segunda opción: «Casa sobre crema».** El índigo queda solo en la barra de arriba (el desvanecido queda tapado por la escena). Después de la escena todo va sobre crema, en tinta, con las acciones de texto en índigo. «Empezar» es el mismo albaricoque.
3. **Las 4 preguntas y el nombre.** La franja índigo lleva «‹ Atrás» (17/600, blanco), «PASO N DE 4» (rótulo 12/600 en mayúsculas), la pregunta (28/400, blanco, como «Hola») y la bajada (15/500). A 32 px empieza un bloque de vidrio, como el primer bloque de Hoy. Adentro van la etiqueta (15/600, sin mayúsculas), el campo (56 de alto, radio 12, monto en 20/700 Bricolage que baja a 17 si no cabe), la nota (13) y el error (15/500 rojo; vacío no ocupa lugar). Abajo, sobre crema, va «Siguiente» en albaricoque, y «Saltar» o «No sé» en texto índigo.
4. **«¿Cuánto te llega al mes?»** El monto y el día siguen en una fila, alineados abajo. El día mide 96 px (lo que mide «Día de pago») y el monto se queda con el resto, para que «1,116,220,000» quepa entero a 320.
5. **«¿Cómo es tu semana de trabajo?»** Las 4 tarjetas y «Otro número» pasan a ser 5 filas de una lista dentro del bloque. Cada fila tiene un aro dibujado a la derecha, y la elegida lleva el punto índigo y «40 h» en índigo. Son los mismos botones, con el mismo `aria-pressed` y el mismo comportamiento. El reloj de arena va en la franja, del mismo tamaño que en la 7.114.
6. **«Tus horas».** El número manda, en 68/700 sobre la franja, como el dato de cada pestaña, y baja de 2 en 2 si no cabe («133,177 h» a 320). Debajo van el rótulo y la línea «₡…, a ₡… la hora». La frase «Tu saldo es información…» y la nota quedan en un bloque de vidrio, y «Entrar» va en albaricoque. La puerta se escala entera: 240 px como máximo y 140 si el alto es menor de 700.
7. **Los números que ruedan** no se tocaron (mismo `slotRoll`, misma duración y forma). Solo cambia el tamaño de letra del contenedor: los carretes están en `em` y escalan enteros. Se agrupa antes de que arranque la animación (el doble `requestAnimationFrame` de `slotRoll`).

### Qué se mueve (de dónde a dónde; todo dentro de la misma pantalla, nada cambia de función)

| Qué | De dónde | A dónde |
|---|---|---|
| Título, bajada y promesa de la bienvenida | sobre la calle celeste | sobre la franja índigo (recomendada) o sobre crema (segunda) |
| «Ver con datos de ejemplo» | botón con caja, debajo de «Empezar» | acción de texto, en el mismo lugar |
| «‹ Atrás», «Paso N de 4», pregunta y bajada | sobre crema | sobre la franja índigo, mismo orden |
| Etiqueta, campo, nota y error | sueltos en la página | dentro de un bloque de vidrio, mismo orden |
| Las 4 opciones de horas y «Otro número» | cuadrícula de 2 × 2 más una ancha | lista de 5 filas, mismo orden |
| «Saltar», «No sé» | botones con caja | acciones de texto, mismo lugar |
| «Tus horas»: el número y su rótulo | rótulo arriba, número abajo | número arriba, rótulo abajo (como en las pestañas). En el DOM el rótulo sigue antes: el lector de pantalla los lee igual que hoy |
| «Tus horas»: frase y nota | sueltas | en un bloque de vidrio |

## Ronda 2 (pedido del hilo de diseño): la escena saca las mismas piezas que la 7.114

Arreglo: `.bz-calle` lleva 56 px más abajo (`padding-bottom` de 32 a 88). Por qué: `bzMide` (de la 7.114) le da a la escena lo que sobra después del texto, y el grupo de piezas que sale (cielo, techo, antepecho) depende de ese alto. Con la letra nueva el texto medía 56 px menos (426 contra 482 a 360) y la escena crecía de 229 a 286 px: a 360 salía el grupo del cielo en vez del techo. No se esconde ni se mueve ninguna pieza; se le devuelve a la escena su alto.

Alto de la escena y grupo (de día; de noche igual), 7.114 → maqueta (las dos opciones dan lo mismo):

| Ancho × alto | 7.114 | Maqueta, ronda 1 | Maqueta, ronda 2 |
|---|---|---|---|
| 320 × 568 | 180 techo | 180 techo | 180 techo |
| 360 × 780 | 229 techo | **286 cielo** | **230 techo** |
| 375 × 667 | 180 techo | 180 techo | 180 techo |
| 390 × 844 | 312 cielo | 350 cielo | 294 cielo |
| 393 × 852 | 320 cielo | 358 cielo | 302 cielo |
| 402 × 874 | 342 cielo | 402 cielo | 346 cielo |
| 414 × 896 | 364 cielo | 424 cielo | 368 cielo |
| 430 × 932 | 400 cielo | 478 cielo | 422 cielo |
| 440 × 956 | 424 cielo | 480 cielo | 446 cielo |

(Además, con el arreglo, a 390 y 393 vuelve también el acercamiento lento de la 7.114: `bz-kb` y `bz-arriba`, igual que antes.)

«Empezar» se ve sin bajar en los 9 anchos. A 360 × 780: escena de 68 a 298, «Empezar» de 488 a 544, la privacidad termina en 692. A 375 × 667: igual que en la ronda 1 (escena 180, «Empezar» 438–494, todo a la vista). A 320 × 568: «Empezar» queda pegado abajo (`bz-pegado`, el comportamiento de la 7.114), de 412 a 468; la privacidad se alcanza deslizando la calle.

Resultado de `medir.js` en la ronda 2: **432 de 432** (recomendada) y **18 de 18** («Casa sobre crema»), código 0 las dos. Capturas de 320, 360, 375 y 390 (las dos opciones) y `lado/` rehechos con el arreglo.

## Ronda 3: «Un plan puede cambiar. Tu valor no.» cortada encima de «Empezar»

**Causa (mía).** Los 56 px de la ronda 2 iban en el `padding-bottom` de `.bz-calle`. Chromium resta ese relleno del área del `sticky`, así que a 320 × 568 «Empezar» se pegaba (412–468) aunque cabía. Además, mi regla de la ronda 1 le quitaba el halo al botón. Quedaba un hueco transparente de 12 px entre el desvanecido (372–400) y el botón, y la promesa (393–412) se veía de la mitad para abajo.

**Qué elegí: el desvanecido cubre parejo hasta el botón**, más quitar la causa:
1. Los 56 px pasan al `padding-bottom` de `.bz-texto`. `bzMide` mide igual (cuenta el alto de `.bz-texto`), así que la escena y su grupo de piezas no cambian (la prueba de dibujos lo confirma en los 9 anchos). Con eso, en ninguno de los 9 anchos «Empezar» queda pegado: la promesa se ve entera.
2. Si igual se pega (pantallas más bajas que las 9), el botón lleva un halo `var(--bv-fondo-calle)` a todo lo ancho, desde 12 px arriba del botón hasta el borde de abajo. Encima va el desvanecido de 28 px de la 7.114, también a todo lo ancho y sin hueco. Ninguna línea queda partida en seco: lo que está bajo la banda se tapa entero y lo de arriba se desvanece.

No apreté espacios de `.bz-texto`: con el arreglo 1 no hacía falta y deja más texto legible (toda la promesa a la vista). No cambié la regla de cuándo se pega, ni las piezas, ni textos.

**Comparación, de día** (px desde arriba hasta el borde de arriba de «Empezar»; las dos opciones dan igual):

| Pantalla | 7.114 | Recomendada | Casa sobre crema | Renglones tapados |
|---|---|---|---|---|
| 320 × 568, con enlace | 472 (pegado) | 438 (no pegado) | 438 (no pegado) | 7.114: «Tu valor no.» (444–464) queda bajo el halo y el desvanecido. Maqueta: ninguno. |
| 320 × 568, sin enlace | 472 (pegado) | 438 | 438 | ídem |
| 375 × 667, con enlace | 442 (no pegado) | 438 | 438 | ninguno en las tres |
| 375 × 667, sin enlace | 459 (no pegado) | 438 | 438 | ninguno en las tres |

Con el CSS de antes de esta ronda, la maqueta a 320 × 568 tenía «Empezar» pegado en 412, con la promesa (393–412) cortada en 400. (La 7.114 sube «Empezar» 34 px menos porque su letra es más grande. En la maqueta la promesa termina en 412 y el botón empieza en 438.)

**Nueva prueba `enParte`** (en `revisar` de `medir.js`). Con el botón `sticky`, arma cuánto tapa cada punto vertical:
- 1 sobre el botón y su halo;
- lineal sobre el `::before`;
- 0 en el resto.

Falla si dentro de una línea de texto (recortada a la calle) la cobertura salta 0,5 o más en 2 px.

**Vista fallar** con `BV_CSS=datos/bienvenida.css.antes-ronda3 SOLO=320`: 4 fallas en la recomendada (`datos/viejo-medir.json`) y 4 en «Casa sobre crema». Son normal y sin enlace, de día y de noche, todas con el mensaje «Un plan puede cambiar. Tu valo (393–412) cortado en 400 [botón 412, halo 0, desvanecido 372–400]».

**«Casa sobre crema»: el color detrás del desvanecido.** El fondo real encima del botón es el brillo, no crema plana. Medido en la captura de prueba a 320 × 480:
- arriba del desvanecido, ≈ (245, 222, 205);
- la banda, `--vd-base` (246, 241, 231).

La diferencia es de hasta 26 en un canal. Pasa en los 28 px del desvanecido, en degradé, así que no se ve un borde. Como en los 9 anchos no se pega nunca, no la ajusté más.

**Solo como dato (fuera de los 9 anchos)**, 320 × 480, CSS nuevo: «Empezar» se pega en 380–436. La línea 3 del lead (359–378) se desvanece pareja y la promesa queda entera detrás de la banda. Revisado mirando la captura de prueba de las dos opciones (se ven limpias); `enParte` no corrió a ese alto porque `medir.js` solo mide los 9 anchos.

**Resultado de la ronda 3:**
- `medir.js`: **432 de 432** (recomendada, incluye la bienvenida sin enlace en los 18 casos), código 0.
- `CAMINO=casa-sobre-crema medir.js`: **36 de 36** (18 con enlace + 18 sin enlace; desde esta ronda mide también sin enlace), código 0.

**No comprobado en iPhone ni Safari:** si Safari resta igual el relleno del contenedor al `sticky`, y cómo queda la banda con la barra de Safari.

## Ronda 4: el rectángulo alrededor del charco, de noche

**Causa (medida).** La regla `body.onb-first.onb-barrio{--calle:var(--bv-fondo-calle)}` estaba en el body y, de noche, también cambiaba el fondo de `.bz-escena`:
- la 7.114 pinta `.bz-escena` con `var(--calle)`;
- `.bz-fondo` lleva una máscara que se vuelve transparente en el 12 % de abajo, y por ahí se ve ese fondo.

El charco es una pieza aparte (`barrio-calle-noche.png`, `.bz-parche`) que trae pintada la calle de la 7.114 hasta el borde de su caja. Medido a 440 × 956 de noche:

| Versión | Fondo de `.bz-escena` | Bajo el charco: afuera / adentro |
|---|---|---|
| 7.114 | #323D5B | (47, 58, 90) / (48, 60, 92) |
| Índigo | #2F3C6E | (45, 59, 98) / (48, 60, 92) |
| Crema | #1A1E29 | (36, 46, 70) / (48, 60, 92) |

De día no pasaba porque la regla de día de la app (`:root.light body.onb-barrio`) gana por especificidad y la escena seguía con #C7DFF7.

La hipótesis del hilo era casi exacta. La pieza sí trae el color de la calle; lo que pasaba por debajo no era un desvanecido mío sino la máscara de la app, sobre un fondo que yo había cambiado sin querer.

**Arreglo (CSS, una regla).** La variable pasa del body a `body.onb-first #view .bz-texto{--calle:var(--bv-fondo-calle)}`, que es donde están el halo y el desvanecido de «Empezar». Así:
- la escena termina en su propio color de día y de noche, como en la 7.114;
- el fondo nuevo empieza debajo de la escena, igual que ya pasaba de día;
- no se tocó el arte ni las piezas.

**Prueba nueva «escalón»** (en `medir.js`, en la bienvenida):
- Para cada `<img>` de la escena menos `.bz-fondo`, en cada borde de su caja, compara el color 2 px afuera con el de 2 px adentro, un punto cada 4 px, y toma la mediana por canal.
- Solo cuentan los bordes que la pieza pinta: el 80 % o más de los puntos con alfa > 230 en su propio dibujo, leído al revés en las copias en espejo. Un borde transparente no puede dejar rectángulo; el perro o la cola, que tocan su caja a ratos, son dibujo.
- **Qué bordes se miden («costuras»).** Un borde pintado puede ser de dos clases, y la 7.114 de la misma corrida dice de cuál es:
  - **costura:** el dibujo llega hasta la caja con el mismo color de lo que tiene detrás, para no verse. En la 7.114 su escalón es de 5 o menos (mediana de las fotos donde sale pintado). Es lo único que puede dejar un rectángulo, porque si cambia el fondo de atrás, la caja aparece. En la corrida completa salen como costuras los bordes de arriba, de abajo y de la izquierda del charco, de día y de noche.
  - **borde dibujado:** la base plana de una nube, o el perro y la cola tocando su caja. Ya tiene en la 7.114 un escalón grande (22 a 39) que cambia según dónde le pase el cable por detrás. Es dibujo, no caja, y no se cuenta.
- **Falla** si una costura pasa de 5 en algún canal de la maqueta.
- **Lo medido para fijar el 5:**
  - el charco da 0–2 en la 7.114 y 0–2 en la maqueta arreglada;
  - el rectángulo daba 8 en índigo (canal azul) y 20–23 en crema.
- **Primer intento descartado:** un tope por borde igual a «lo de la 7.114 + 4». Marcaba bases de nube a 390 y 393 que también salían de día, sin rectángulo: era el cable que les pasa por detrás en otro lugar. Por eso quedó la separación entre costura y borde dibujado.

**Vista fallar** con `BV_CSS=datos/bienvenida.css.antes-ronda4 SOLO=320,440`:
- índigo: 4 fallas, «barrio-calle-noche.png abajo: afuera 45,59,98 adentro 47,59,90 (mediana -1,0,8, tope 5; 100 % pintado; 31 puntos)» (`datos/viejo-medir.json`);
- crema: 4 fallas, «afuera 36,46,67 adentro 47,59,90 (mediana -10,-13,-23, tope 5; 100 % pintado; 31 puntos)» (`datos/viejo-medir-casa-sobre-crema.json`);
- son normal y sin enlace, a 320 y a 440, de noche.

Con el CSS nuevo pasa.

**`SOLO` y 0 estados.**
- `SOLO` acepta una lista separada por comas: `SOLO=320,440` mide 2 anchos × 2 temas.
- Un ancho que no está en la lista sale con código 1 y lo dice. Visto con `SOLO=321`: «FALLA: SOLO pide anchos que no están en la lista (321)».
- Si se miden 0 estados, `medir.js` sale con código 1 («se midieron 0 estados»). Esa línea no la vi fallar en una corrida: con la lista nueva ya no hay cómo pedir 0 anchos.
- `N=2` limita cuántos teléfonos corren a la vez (por defecto, 4).

**Resultado de la ronda 4** (corridas completas, puerto 8121, CSS nuevo):
- `medir.js`: **432 de 432**, código 0, en `datos/medir.json`. El contenedor se reinició a las 00:36Z del 13 nov; esta corrida ya había terminado a las 00:35Z.
- `CAMINO=casa-sobre-crema N=2 medir.js`: **36 de 36**, código 0, en `datos/medir-casa-sobre-crema.json`. Esta se perdió en el reinicio y la corrí otra vez.
- En las dos, el peor escalón en una costura es 2, igual que en la 7.114.

**Capturas.** Rehechas con el CSS arreglado, antes del reinicio:
- `armar.js despues`: todas las `despues-*` y `despues-crema-*` de los 9 anchos, de día y de noche (bienvenida normal y sin enlace, y el resto del recorrido);
- `crema-sin-enlace.js`.

**Cómo queda:** con contraste subido ya no hay rectángulo alrededor del charco en ninguna de las dos opciones. La escena termina en su color de calle y abajo empieza el fondo nuevo, en línea recta, igual que de día.
- En índigo, de noche, ese paso casi no se ve: #323D5B contra #2F3C6E.
- En crema, de noche, sí se ve como una línea recta: #323D5B contra #1A1E29, igual que de día (#C7DFF7 contra crema).

**No comprobado en iPhone ni en Safari.**

## Pruebas (`medir.js`)

Los 9 anchos, con el alto del teléfono real (320×568, 360×780, 375×667, 390×844, 393×852, 402×874, 414×896, 430×932, 440×956), de día y de noche. Son 24 estados por ancho y tema, **432 en total**.

Estados: bienvenida con y sin el enlace del respaldo. Nombre: normal, enfocado y 30 letras sin espacio. Debés: normal, enfocado, vacío tocado y ₡1,116,220,000. Pagás: normal, vacío tocado y largo. Te llega: normal, enfocado, vacío tocado, día 32, aviso «Pagás más de lo que te llega» y largo. Semana: normal, sin elegir tocado, «Otro número» con 200 y elegida. Horas: normal, y con nombre y monto largos («133,177 h»).

| Prueba | Resultado |
|---|---|
| No se pierde nada (`textos-lib.js`, 7.114 contra maqueta, permitidos: **ninguno**) | ronda 1: 430 de 432 (fallaba la escena a 360); **ronda 2: 432 de 432** |
| Nada fuera, sin desliz de lado | 432 de 432 |
| Nada cortado | 432 de 432 (el nombre de 30 letras a 320 cabe en 13 px; antes de ese arreglo, 270 > 254 px) |
| Nada encimado | 432 de 432 |
| Toque de 44 × 44 o más | 432 de 432 |
| Contraste de texto (`contraste8.py`, peor píxel) | 506 de 506 fotos. El peor es «Poné un monto mayor que cero.» de noche, **4,61:1** (mínimo 4,5) |
| Contraste de lo que no es texto (borde de campos, aros, punto elegido) | 1114 de 1114. El peor es el aro de «20 h» de día, **4,75:1** |
| Errores de consola | 0 |
| Capas con desenfoque a la vez | 1 como máximo |
| «Casa sobre crema» (`CAMINO=casa-sobre-crema`) | ronda 1: 16 de 18; **ronda 2: 18 de 18**. El peor texto da 5,92:1 |

Salida de `medir.js` en la ronda 2: **código 0** en las dos opciones. Las cifras de abajo son de la ronda 1, salvo donde se dice; en la ronda 2 el contraste de texto suma 508 fotos (peor 4,61:1, igual) y lo que no es texto 1114 (peor 4,75:1, igual).

**Lo que fallaba a 360 × 780 en la ronda 1 (arreglado en la ronda 2).** Es la escena. `bzMide` (de la 7.114) calcula el alto de la escena con el alto del texto de abajo. Con la letra nueva el texto es más bajo, y la escena pasa de 229 px (7.114) a 286. Con ese alto entra el cielo, y la regla de la app («cielo si cabe») muestra el grupo del cielo en vez del grupo del techo.
- De día faltan 2 yigüirros posados (techo y antepecho) y sobran los 2 del cable y 4 piezas más del grupo del cielo.
- De noche no falta nada; sobran 6 piezas del cielo.

Lo decide el código de la escena, no el CSS: no hay piezas escondidas ni movidas. A 320, 375 y desde 390 sale el mismo grupo que en la 7.114. Arreglado en la ronda 2 dándole a la escena su alto de la 7.114 (arriba).

**Cómo se comparan los dibujos.** Antes de listar lo visible, en la 7.114 y en la maqueta por igual, `medir.js` deja quietas en su primer cuadro las animaciones que se repiten y termina las de una sola vez. Sin eso, el cuadro del aleteo del yigüirro depende del milisegundo de la foto, y dos fotos de la misma 7.114 no dan la misma lista. No cambia qué se cuenta.

**Contraste medido solo donde se ve.** A 320 la calle se desliza. Para el contraste, un renglón que pasa por debajo del borde de arriba de la calle se mide solo en la parte que se ve, porque la calle lo recorta. Antes de ese arreglo se medía contra la escena y daba 1,35:1 sin estar a la vista.

### Ver fallar (`FALLA=1 SOLO=390`, `datos/medir-falla.json`): sale con 1 y 254 fallas

| Falla a propósito (`falla.css`) | La prueba la vio | Ejemplo de lo que imprimió |
|---|---|---|
| la promesa con `display:none` | sí, 4 | `faltan ["txt: Un plan puede cambiar. Tu valor no."]` |
| la puerta escondida | sí, 4 | `faltan ["dibujo: img | 90663-1fjmyrx"]` |
| el bloque al 120 % | sí, 46 | `fuera [".bv-bloque 20→440", …, "la página se desliza de lado: 440 > 390"]` |
| el monto en 40 px | sí, 2 | `cortado ["#onbIn «1,116,220,000» 292>270"]` |
| la bajada 30 px arriba | sí, 46 | `encima ["¿Cuánto te llega al mes? ✕ Salario, pensión, alquile"]` |
| «Saltar» y «No sé» de 30 px | sí, 14 | `toque < 44 [{"n":"No sé","w":350,"h":30}]` |
| etiqueta en `--cr-hair` | sí, 36 | `«Monto (₡)» 1.02 (mín 4.5) #DDD6C8/#CED3F2` |
| borde del campo en `--cr-hair` | sí, 102 | `borde del campo onbIn 1.25 #DDD6C8/#F5EDEC` |

En la primera corrida también falló de verdad, y se arregló:
- el borde de los campos y los aros en `--cr-field` daba 2,2–2,9:1 sobre el vidrio; pasó a `--cr-muted`;
- el rótulo «Paso N de 4» de día salía oscuro sobre índigo, porque `#view .eyebrow` de `corredor.css` le ganaba; se arregló con `#view` en mis selectores.

## Competencia (de día; lo que se ve sin bajar; antes → después)

### 440 × 956

| Pantalla | (a) tamaños | (b) rellenos | (c) negrita o color | (d) acciones | (e) mayor ÷ siguiente |
|---|---|---|---|---|---|
| bienvenida | 3 → 5 | 4 → 2 | 6 → 5 | 6 → 6 | 34,4 ÷ 26,4 = 1,30 → 28 ÷ 20 = 1,40 |
| bienvenida, casa sobre crema | → 5 | → 2 | → 6 | → 6 | → 1,40 |
| nombre | 3 → 4 | 2 → 1 | 6 → 6 | 7 → 7 | 1,12 → 1,40 |
| debés (vacío tocado) | 4 → 5 | 1 → 1 | 7 → 7 | 6 → 6 | 1,12 → 1,40 |
| pagás | 4 → 5 | 1 → 1 | 6 → 6 | 6 → 6 | 1,12 → 1,40 |
| te llega (monto largo) | 4 → 6 | 1 → 1 | 6 → 9 | 7 → 7 | 1,12 → 1,40 |
| semana (elegida) | 5 → 5 | 4 → 2 | 12 → 11 | 11 → 11 | 1,12 → 1,40 |
| horas | 4 → 5 | 2 → 2 | 7 → 7 | 5 → 5 | 33,6 ÷ 26,4 = 1,27 → **68 ÷ 20 = 3,40** |

### 320 × 568

| Pantalla | (a) | (b) | (c) | (d) | (e) |
|---|---|---|---|---|---|
| bienvenida | 3 → 4 | 4 → 2 | 5 → 5 | 5 → 6 | 1,65 → 1,35 |
| nombre | 3 → 4 | 2 → 1 | 6 → 6 | 7 → 7 | 1,42 → 1,35 |
| debés (vacío tocado) | 4 → 5 | 1 → 1 | 7 → 7 | 6 → 6 | 1,42 → 1,35 |
| pagás | 4 → 5 | 1 → 1 | 6 → 6 | 6 → 6 | 1,42 → 1,35 |
| te llega (monto largo) | 4 → 7 | 1 → 1 | 6 → 9 | 7 → 7 | 1,42 → 1,35 |
| semana (elegida) | 5 → 5 | 2 → 1 | 10 → 7 | 8 → 8 | 1,42 → 1,35 |
| horas | 4 → 5 | 1 → 1 | 6 → 6 | 4 → 4 | 1,62 → 3,27 |

Lectura:
- **Rellenos.** Bajan o se quedan: de cuatro cajas a dos en la bienvenida y en las horas.
- **Horas.** El número pasa a mandar con claridad.
- **Tamaños.** Suben 1 o 2, porque entran el rótulo de 12 y la nota de 13 de la escala. Todos siguen dentro de los 7 del sistema.
- **(e) a 320.** Baja de 1,42 a 1,35: la 7.114 tenía la pregunta en 29,6 y la maqueta la pone en 28, el tamaño de título del sistema. El «siguiente» de 20,8 es la «›» o la letra de 20 de la app, no un texto mío.
- **(c) en «te llega».** Sube de 6 a 9 por las dos etiquetas en 600 y los montos en 700.
- **Acciones.** No cambian, salvo una más a 320 en la bienvenida: el enlace del respaldo, que en la 7.114 quedaba más abajo.

## La primera pantalla a 375 × 667 (la más bajita, recomendada)

- Escena: 180 px, el mínimo de `bzMide`, de 68 a 248. Título a 272, «Empezar» de 438 a 494, la línea de privacidad termina en 642.
- **Todo se ve sin bajar.** Queda `bz-apretado` (la calle se puede deslizar), pero «Empezar» no queda pegado: está en su sitio.
- En la 7.114 (`lado/bienvenida-375x667-dia-antes.png`) la última línea de privacidad queda contra el borde de abajo.
- De noche da igual (mismas medidas).
- A 320 × 568, «Empezar» se ve sin bajar y la privacidad queda debajo (se desliza).

## Solo como dato (no cuenta para la salida)

- **Albaricoque contra lo que tiene alrededor**, 406 casos con el botón a la vista. El texto del botón da 9:1 o más.
  - En la bienvenida recomendada (sobre índigo): 4,05:1 (320 de día) a 5,81:1 (de noche).
  - En las preguntas de día, sobre crema: **1,32:1**. El borde del botón casi no se separa del fondo.
- **El botón albaricoque no se ve sin bajar** en «semana» (6 de 18 anchos y temas) y en «horas» con nombre y monto largos (4 de 18). Lo mismo pasa en la 7.114 en pantallas bajitas.

## Dudas

1. **Albaricoque sobre crema en las preguntas: 1,32:1 de borde, de día.** WCAG 1.4.11 no lo exige, porque el texto identifica el botón. Pero es la primera vez que el albaricoque va sobre crema: en las pestañas aprobadas siempre va sobre índigo o sobre la hoja oscura. Alternativa: llevar «Siguiente» dentro de la franja, lo que obliga a poner el campo sobre índigo, y el error rojo no pasa 4,5:1 sobre índigo. Recomiendo dejarlo y que Wil lo mire en el iPhone.
2. **Los yigüirros a 360**: arreglado en la ronda 2. Al construir, la regla es que el texto de la bienvenida reserve el mismo alto que en la 7.114, para que la escena y sus piezas salgan iguales. Los 56 px vacíos quedan bajo la línea de privacidad.
3. **El brief decía «mecedora, arbusto, agave».** Esa es la casa de la v7.40. Desde la v7.98 la bienvenida de la 7.114 es la calle (casa, perro, cola, nubes, yigüirros, carro). Trabajé con la calle, sin redibujarla ni recortarla. `v740test.py` pone la casa vieja aparte y no la mira la bienvenida.
4. **«Ya uso Homecoming en otro teléfono»** solo sale con `window.HC_RESPALDO === true`. Las capturas lo prenden (`comun.js`) y también se mide la bienvenida sin él (estado «sin-enlace»).
5. **Los rótulos en mayúsculas** («PASO 1 DE 4», «TU DEUDA EN HORAS DE TU VIDA») son CSS, como en las pestañas: el texto no cambia y la prueba de textos no los marca. Las etiquetas de los campos quedan sin mayúsculas, porque `textos-lib` las lee con `innerText` y porque son el nombre del campo.

## No comprobado

- **No comprobado en iPhone ni en Safari:** todo. Medidas, cortes de línea, tinta y contraste son de Chromium. Lo que más importa probar ahí:
  - el teclado abierto sobre el campo;
  - `backdrop-filter` del bloque;
  - `bzMide` con la barra de Safari.
- **No comprobado en inglés:** solo se midió en español.
- **No comprobado con «reducir movimiento» ni «menos transparencia»** (hay regla opaca para el bloque, sin medir).
- **No comprobado:** la app instalada (`display-mode: standalone`, 48 px arriba en la barra).
- **No comprobado:** el desenfoque en teléfonos reales.
