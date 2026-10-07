# F · Las tres maquetas, igualadas para compararlas (6 oct 2026)

Un revisor de otro modelo encontró que F1, F2 y F3 no se podían comparar: las cajitas de Hoy no coincidían ni en contenido ni en alto, la píldora «Más abajo» seguía tapando cosas en F2 y F3, cada una escondía cosas distintas con poca altura, y el «Ya pagué» de F3 era de otro color. Se aplicaron los **mismos 8 cambios** a las tres copias (`scratchpad/maq-F1/app`, `maq-F2/app`, `maq-F3/app`), una después de la otra, con un solo guion de ediciones exactas (`igualar/igualar.py`: cada texto a cambiar aparece una sola vez o para). Lo demás de cada maqueta quedó como estaba.

**No comprobado en iPhone ni en Safari real.** Todo se midió en Chromium para Linux (Playwright, reloj fijo, `loadDemo('base')`, español, letra de repuesto del sistema, que es más ancha que San Francisco: en el teléfono algunos renglones caben en uno menos). Las pantallas 375×647 y 390×664 son **supuestas** (la SE instalada con barra de estado y el 13/14 con las barras de Safari); no se midieron en un teléfono.

## Los 8 cambios, tal como quedaron

| # | Cambio | Cómo quedó (igual en las tres, salvo donde dice) |
|---|---|---|
| 1 | Las mismas dos cajitas en Hoy | **«Hasta que te paguen»** (₡41,292, «hasta el 24», clave `until_to`; en F3 hubo que agregar `until_to` al diccionario, F1 y F2 ya la tenían) y **«Debés en total»** (₡16,220,000 en colones, «En 3 deudas.»). Ninguna lleva «Horas a casa»: en F2 y F3 ya no existe `#homeCard`. «hasta el 24» va en un `<span class="nw">` con `white-space:nowrap`: no se parte (probado en español y en inglés a 390, 375, 360 y 320). |
| 2 | La misma cajita | El bloque de F1 (`F1-CAJITA`, CSS y funciones `f1mini` y `f1cajas`) copiado **tal cual** en F2 y F3: un `<button>` que se toca entero, con «›» a la derecha, sin puerta de texto. La prueba compara el texto del bloque en las tres (idéntico) y mide el resultado: mismo ancho, alto, aire, radio, borde y tamaño de cifra a 390, 375, 360 y 320 (144 comparaciones, todas iguales). Cifra: 21,8 px a 390, 20,6 a 375, 19,4 a 360 y 16,3 a 320 (se achica igual en las tres para que quepa ₡16,220,000). Alto de la cajita: 103 px a 390; 120, 119 y 115 px a 375, 360 y 320 (el rótulo «Hasta que te paguen» baja a dos renglones, en las tres). |
| 3 | F3 usa los sobres de F2 | Se copiaron `F2-SOBRE` (CSS y `f2Sobre`/`f2Deudas`, con «Ver todas en lista» / «Ver de a una», puntitos y «1 de 3») y `F2-LISTA` tal cual; la prueba compara los bloques con los de F2 y la función `f2Sobre` de F3 difiere de la de F2 **solo** en el arte chico (`f3Art`: tarjeta, recibo o calendario, el mismo que F3 ya tenía dentro de su sobre). Se borró el carrusel propio de F3 (`.dcar*`, `f3List`, `f3-list`, `dcarDots`, las claves `f3_list` y `f3_one`). |
| 4 | «Más abajo» se va sola a los 6,5 s | spec 6l D2: el reloj arranca la primera vez que sale en esa pantalla, bajar y subir no lo reinicia, no vuelve en esa pantalla; salir de la pantalla y volver cuenta de nuevo; con una hoja abierta que se cumple, al cerrarla ya no sale. Antes de los 6,5 s, bajar la esconde y subir la trae, como hoy. Lo mismo en las tres (`cueCheck`, ver NOTAS). **Capturas:** se sacaron esperando 7,5 s después de dibujar cada pantalla (`ESPERA=7500 python3 shot.py ...`), cuando la píldora ya se fue. |
| 5 | Pantallas bajas: una sola regla | Con **menos de 700 px** de alto (`max-height:699.98px`) se esconde la fecha de Hoy; **nada más se esconde por la altura**. Antes: F1 escondía la fecha **y** la línea de bajo el título de Deudas y de Tu plata a 600 o menos; F2 escondía la ventanita del pago a 600 o menos; F3 escondía la fecha de Hoy, la de Tu plata y la frase de Deudas a 700 o menos. Ahora Deudas y Tu plata siempre muestran su frase y F2 siempre muestra la ventanita (se midió lo que eso cuesta). La prueba lista **todos** los elementos con `display:none` a 844, 700, 699 y 568 de alto, en Hoy, Deudas y Tu plata, a 390, 375 y 320: lo único que aparece escondido por la altura es la fecha de Hoy y solo con menos de 700 (81 comprobaciones). **Lo que sí sigue apretándose con poca altura** (menos aire, cifras más chicas; no esconde nada) es de cada maqueta, ver «Lo que sigue distinto». |
| 6 | Una sola frase para las horas, con plural | Claves nuevas `hrs_left` («Te faltan {hours} horas de trabajo para salir» / «You have {hours} hours of work left to get out of debt») y `hrs_left_1` («Te falta {hours} hora de trabajo para salir» / «You have {hours} hour of work left to get out of debt»); la función `hrsFrase` elige la clave por el número que muestra la cifra. **Desvío:** la clave de una hora lleva `{hours}` (que vale 1) en vez de un «1» fijo, para que la cifra siga yendo en su `<span>` grande y con carrete; el texto que se ve es el mismo. Probado con 1,2 h → «Te falta 1 hora…», 2,4 h → «Te faltan 2 horas…», 1,935 → «Te faltan 1,935 horas…», y en inglés (18 casos). Borradas `f1_faltan`, `f1_horas`, `f2_falta`, `f2_salir` (y `f3_list`, `f3_one`); `I18N` queda en 866/866 (F1), 868/868 (F2) y 868/868 (F3). |
| 7 | «Ya pagué» del mismo color | El botón normal (`--cta`) en todos lados; en F3 el de la tarjeta del pago deja de ser albaricoque. Se comparó el color calculado de **todos** los «Ya pagué» de Hoy y Deudas, de día y de noche, contra `--cta` (12 casos, iguales; con la F3 de antes, 2 fallaban). |
| 8 | F3, contraste de la banda a medio encoger | Calculado con los tokens y el CSS ya resuelto por el navegador (no con píxeles): **antes 2,56:1 en el peor caso del día** (rótulo azul `--cta` #304DB5 sobre el velo, con la tinta del arte debajo; 3,09:1 sobre el índigo del arte, que es lo que se parece a lo que midió el revisor con la captura, 3,6–3,8) y **ahora 5,86:1 en el peor caso del día** (5,86 es el mínimo de todo el barrido, de 10 % a 100 % de encogida, en 3 pantallas y en español e inglés; a la mitad exacta es 5,86 en inglés a 390 y 6,4 en español). Qué cambió: la letra de la frase es de tinta (`--text`) en vez de azul; el velo de izquierda a derecha ya no empieza a aclararse en el 30 % del ancho sino en el 75 %; y la caja del texto se angosta con `--p` hasta ese 75 %, porque la frase nueva es más larga que el rótulo de antes. Lo mismo con la banda de Tu plata (la mesa), que tiene el mismo velo y su rótulo «Lo que te queda» también era azul: pasa a tinta; peor caso del día **4,91:1** en todo el barrido (en reposo, con la tinta del arte debajo) y 6,07 a la mitad; antes 2,53 en el barrido y 2,98 a la mitad. De noche, con el mismo método, el peor caso es 4,21:1 en Hoy y 3,42:1 en Tu plata (en reposo) **suponiendo papel puro debajo del texto** (el arte de noche no tiene eso ahí; no era lo pedido: queda como número honesto, no como garantía). |

## ¿Qué se ve sin bajar? Una sola tabla (mismo guion para las tres)

Un elemento cuenta como visible si su rectángulo **entero** queda por encima de la barra de pestañas. Cada celda dice **F1 / F2 / F3**. Hoy y Deudas con los datos de ejemplo (`loadDemo('base')`), en español, de día (de noche da lo mismo). El guion es `igualar/medir-igual.py`; los datos crudos, `igualar/medidas-igual.json`.

| Elemento (entero, sin bajar) · F1 / F2 / F3 | 390x844 | 375x667 | 375x647 | 390x664 | 320x568 |
|---|---|---|---|---|---|
| *Las pestañas empiezan en (y)* | 764 | 587 | 567 | 584 | 488 |
| **HOY** | | | | | |
| La frase de las horas con su cifra | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí |
| El próximo pago (fila o tarjeta) | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / no / sí |
| «Ya pagué» del pago | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí |
| Caja «Hasta que te paguen» | sí / sí / sí | sí / no / sí | sí / no / sí | sí / no / sí | sí / no / no |
| Caja «Debés en total» | sí / sí / sí | sí / no / sí | sí / no / sí | sí / no / sí | sí / no / no |
| «¿Te cayó plata extra?» | sí / sí / sí | sí / no / no | no / no / no | sí / no / no | no / no / no |
| *Cuántos de esos 6 se ven enteros* | 6 / 6 / 6 de 6 | 6 / 3 / 5 de 6 | 5 / 3 / 5 de 6 | 6 / 3 / 5 de 6 | 5 / 2 / 3 de 6 |
| **DEUDAS** | | | | | |
| «Debés en total» (cabecera) | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí |
| La primera deuda entera (F1: fila; F2 y F3: sobre) | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / no / no |
| El saldo de la primera deuda | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí | sí / sí / sí |
| «Ya pagué» de la primera deuda (F1 no tiene botón a la vista: se desliza la fila) | — / sí / sí | — / sí / sí | — / sí / sí | — / sí / sí | — / no / no |
| Deudas enteras de 3 (F1: filas; F2 y F3: el 2.º sobre solo asoma) | 3 / 1 / 1 de 3 | 2 / 1 / 1 de 3 | 2 / 1 / 1 de 3 | 3 / 1 / 1 de 3 | 1 / 0 / 0 de 3 |
| Los puntitos y «1 de 3» | — / sí / sí | — / sí / sí | — / no / sí | — / sí / sí | — / no / no |
| «Ver todas en lista» | — / sí / sí | — / no / no | — / no / no | — / no / no | — / no / no |
| «+ Agregar una deuda» | sí / sí / sí | no / no / no | no / no / no | no / no / no | no / no / no |

Dónde termina cada cosa (y en px), para ver los márgenes. Las pestañas empiezan en 764, 587, 567, 584 y 488:

| Dónde termina (y) · F1 / F2 / F3 | 390x844 | 375x667 | 375x647 | 390x664 | 320x568 |
|---|---|---|---|---|---|
| Hoy · caja «Debés en total» | 500 / 668 / 645 | 443 / 639 / 557 | 443 / 639 / 557 | 408 / 623 / 540 | 437 / 634 / 611 |
| Hoy · «Ya pagué» | 383 / 494 / 445 | 312 / 448 / 349 | 312 / 448 / 349 | 294 / 448 / 349 | 312 / 448 / 435 |
| Deudas · saldo de la 1.ª deuda | 370 / 409 / 416 | 370 / 434 / 416 | 370 / 434 / 416 | 345 / 409 / 390 | 370 / 424 / 428 |
| Deudas · «Ya pagué» del 1.er sobre | — / 512 / 519 | — / 538 / 519 | — / 538 / 519 | — / 512 / 494 | — / 512 / 516 |


**Lectura corta**
- **390×844:** las tres muestran todo lo de Hoy (las 6 cosas) y en Deudas el total, una deuda entera con saldo y su botón (F1, tres filas; F2 y F3, un sobre con el siguiente asomando).
- **375×667 (iPhone SE):** F1 y F3 muestran en Hoy la frase, el pago con su botón y las dos cajitas (F3 con 30 px de sobra; antes 8). F2 no: la tarjeta del pago es grande y las cajitas quedan 52 px más abajo de las pestañas. En Deudas las tres muestran el total y la primera deuda con su saldo (F2 y F3, también su botón «Ya pagué»; F1 no tiene botón a la vista y muestra dos filas enteras); solo F2 y F3 muestran los puntitos.
- **375×647 y 390×664 (supuestas):** F1 y F3 siguen mostrando el pago y las dos cajitas; F2 no. F3 a 375×647 termina las cajitas en 557 con las pestañas en 567 (el revisor había medido que no cabían; con la cajita igual a la de F1 ya caben). F1 a 375×647 pierde solo la fila «¿Te cayó plata extra?».
- **320×568:** F1 muestra frase, pago con botón y las dos cajitas; F3, frase y pago con botón (cajitas no); F2, frase y «Ya pagué» (la tarjeta del pago se corta). En Deudas, F1 muestra el total y una fila entera (la segunda asoma); F2 y F3 muestran el total y el saldo del primer sobre, **sin** su botón. Aquí cuesta no esconder la frase de Deudas (cambio 5): con la regla vieja F1 mostraba dos filas enteras y ahora una; en Hoy, F2 ya no cabía antes y sigue sin caber.

## Lo que sigue distinto entre las tres (a propósito: es el diseño de cada una)
- **La frase de las horas:** F1, «Te faltan» y la cifra de 44 px en una fila, el resto abajo, y toda la cabecera se toca (abre el anillo); F2, tres renglones en columna (cifra de 44 px) y no se toca; F3, dentro de la banda con el arte, cifra de 56 px que se achica a 25 px al bajar, y se toca.
- **El pago:** F1, una fila con su botón debajo; F2, tarjeta grande con la ventanita (cifra de 40 px); F3, tarjeta compacta con el botón al lado (cifra de 32 px).
- **Lo que queda debajo de las cajitas:** F1, tres filas con icono; F2 y F3, dos filas de texto.
- **Cómo se aprieta con poca altura** (nada de esto esconde nada): F1 a 700 o menos, menos aire y cifra de 36 px; F2 a 600 o menos, sobre más bajo (botón de 44 px); F3 a 700 o menos, título de 26 px, banda de 160 px y tarjeta del pago más apretada, y lo mismo en Deudas. Si se quiere una comparación aún más justa, falta igualar también esto.
- **Deudas:** F1, filas con barra fina y el saldo a 22 px, sin botón a la vista (el «Ya pagué» se desliza); F2 y F3, sobres con el saldo a 40 px y «Ya pagué» adentro, «Ver todas en lista» con filas de círculo e icono; F3 suma el arte chico en cada sobre. La cabecera de «Debés en total» es propia de cada una.
- **Tu plata** no se tocó: F1 con dos cajitas (la misma cajita), F2 como E1, F3 con la banda de la mesa.
- **En la lista de F2 y F3 no hay «Ya pagué»** (se paga desde el sobre o desde Hoy).
- Sin tocar y ya dicho en las NOTAS de cada una: las tres sacan de Hoy el aviso de tasa supuesta y el de compras a cuotas.

## Pruebas y verificaciones de esta tanda
- **`verificar-maq.py F1 F2 F3`:** línea `const WEBP=` idéntica en las tres; ningún token de `:root` cambiado; sin `(?<`; `sw.js` y los demás archivos iguales; `I18N` con ES y EN iguales (866, 868 y 868). F3 lista 13 «tokens_nuevos» que ya tenía (medidas locales de la banda, ningún color).
- **Desborde y errores de consola:** F1 con `medir-maq.py`: 18 casos, 0 fallas; F2 y F3 con `medir-carrusel.py` (el medidor que entiende el carrusel; ahora sirve para las dos porque F3 usa los sobres de F2; `medir-f3.py` ya no sirve): 18 casos cada una, 0 fallas, sin errores de consola. **Puede fallar:** `--romper` falla en F2 y F3 (`scrollW` hasta 491); en F1 el `--romper` de siempre no falla porque F1 ya no usa `.big` (se sabía), con `medir-f1-romper.py` (que ahora también agranda la cifra de la frase) fallan los 18 casos.
- **`igualar/pruebas-igualar.py`:** 35 pruebas, **485 comprobaciones, todas pasan**, sin errores de consola (cajitas iguales, una línea en «hasta el 24», píldora, plural, color, regla de altura, las cajitas y los sobres abren lo que tienen que abrir, bloques de código iguales). **Contra las copias de antes** (`ORIG=1`): 24 pruebas, 291 comprobaciones, **133 fallan** con el error que buscan (cajitas distintas, «hasta el 24» partido, píldora a los 7 s, «1 horas», «Ya pagué» albaricoque, cosas escondidas por la altura, claves viejas).
- **Recorrido** (`igualar/recorrido-igual.py`): Hoy, Deudas y Tu plata a 390×844, 375×667 y 320×568, de día y de noche, en las tres: cada paso encuentra lo que ilumina; sin errores de consola. F3 con `tourtest` de la v7.55 (partes `pegado`, `quieto`, `sigue` y `tuplan`): `malos: []` en las cuatro. **No se corrió la parte `chica`** (busca «Ver de dónde sale» en la cajita, que desde F1 ya no la tiene).
- La píldora **solo sale en 4 de los 9 casos medidos** (Deudas a 390×844 en las tres y Hoy de F3 a 320×568); en los demás no hay un hueco libre para ponerla y no sale nunca. En los 9, a los 7 s no está.

## Archivos
- En el repo: `maquetas/F{1,2,3}/index.html.patch` (contra la v7.55 sin `const WEBP=`; `patch --dry-run` limpio y aplicado da la maqueta byte por byte), cada `NOTAS.md` (sección «Igualada el 6 oct»), `maquetas/igualar/` (guiones y salidas de esta tanda), `maquetas/shot.py` (ahora con `ESPERA`), `imagenes/f-comparar-*.jpg` y las sueltas.
- En el scratchpad: `maq-F{1,2,3}/app/`, `capturas/` y `capturas-se/` (390/360/320 y 375×667, día y noche, Hoy, Deudas y Tu plata, ya sin la píldora), `capturas-568/` (320×568), `maq-F3/capturas-reducir/`; lo de antes del 6 oct quedó en `maq-F{n}/antes-6oct/`.
