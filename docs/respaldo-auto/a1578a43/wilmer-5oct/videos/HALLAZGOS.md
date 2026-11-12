# Videos y capturas del 5 oct: lo que se ve mal

Prototipo que probó Wilmer: v7.55, `proto/l-cambiar` @ e6f8b37, dentro del visor de claude.ai, en su iPhone.
Su pantalla mide 440 × 956 pt (las grabaciones vienen a 1320 × 2868). El área de la app dentro del visor mide unos **440 × 724 px**: con ese tamaño se hicieron las pruebas en Chromium.
Método: cuadros a 6 por segundo de las tres grabaciones; a 30 por segundo en los tramos rápidos (`f30pago/`, `f30tour/`, `f30aj/`). El desplazamiento de la página se midió cuadro a cuadro con `mov.py` (`mov-tour.txt`).
Reproducciones: copia de e6f8b37 con la barra del prototipo (`proto/`), servida en 127.0.0.1, Chromium 1194 con toque (`repro.py`, `repro_pago_video.py`, `repro_tour_video.py`, `repro_saltar.py`, `prueba_pago_vt.py`).
**Nada de esto está comprobado en un iPhone salvo lo que se ve en sus grabaciones.** No hay WebKit en el contenedor (la instalación falló).

## Resumen

| # | Qué se ve | Dónde | ¿Pasa en Chromium? | Gravedad |
|---|---|---|---|---|
| E01 | Hoy se dibuja **encima** de la hoja «Pagos de este mes» después de «Anotar el pago» | grabación 2:31, t=5,00–5,4 s | **Sí** (mismo camino, mismo efecto) | Alta |
| E02 | Al pasar de paso, el marco ilumina lo que pasa por debajo y la tarjeta vieja se encima | grabación 2:30, t=0,5 · 4,2–4,5 · 6,9–7,1 s | **Sí** | Alta (es lo que no le convence) |
| E03 | Con un paso abierto, el dedo mueve la página | 2:30, t=1,7–3,1 · 5,1–6,2 · 8,3–8,6 s | **No** (675 → 675 px, también dentro de un iframe) | Alta |
| E04 | Paso 2 ilumina solo el botón «Ya pagué»; el monto queda fuera | 2:30, t=4,5–6,9 s | Sí (es el diseño) | Media |
| E05 | «Saltar» sube la página de golpe, en un cuadro | 2:30, t=9,97 → 10,00 s | **No** (se desliza en ~300 ms) | Media |
| E06 | Con Ajustes abierto, el dedo sobre la hoja mueve la página de atrás | 2:39, t=3,0–3,8 y 4,0–5,8 s | **Sí** (la página baja 245 px) | Alta |
| E07 | Al arrastrar Ajustes hacia abajo, se mueven la hoja y lo de atrás juntos | 2:39, t=7,3–7,9 s | **No** | Media |
| E08 | Al cerrarse Ajustes, la página salta arriba en un cuadro | 2:39, t=7,90 → 7,93 s | **No** (520 → 520 px) | Media |
| E09 | «Esto pag…» cortada | captura 2:31 | No está cortada: es la ampliación | Ninguna |
| E10 | Tarrito de noche a medio llenar: dos tonos de vidrio y doble contorno | captura 2:34 | Sí (está en el arte) | Media |
| E11 | «Más abajo» tapa texto | 2:39 t=8,2–8,7 s; 2:30 t=10,1 s | Sí (D2, ya conocido) | Media |
| E12 | Dos frases de «tú»: «Agrega a tu calendario», «Con tus deudas, empieza por…» | 2:31; captura 2:37 | Sí (es el texto) | Baja |
| E13 | Ajustes: dato y valor del mismo azul | 2:39 | Sí (es el CSS) | Pedido, no error |
| E14 | El aviso «Logro nuevo» tapa el texto del calendario en la hoja | 2:31, t=5,5–6,7 s | Sí | Baja |
| E15 | La fecha del pago dice «5 Oct 2026» (mes en inglés) | 2:31 | No: es el campo de fecha del iPhone en inglés | Baja |

Imágenes de prueba: `evidencia/E01…E13` (máximo dos teléfonos por imagen, a 440 px).

## Detalle

### E01 · Hoy encima de la hoja (alta, se reproduce)
- **Cuadros:** 30 fps #019–#024 (t=5,00–5,17 s; `hoja30-pago-a.jpg`) y 6 fps c031–c033. Las tarjetas «Tu próximo pago» (con «₡215,000 / Ya pagué» fundiéndose en «Todo lo de este mes está pagado») y «Tu deuda en horas» (con los carretes rodando) se pintan sobre las filas de la hoja. A los ~0,5 s la hoja vuelve a quedar arriba.
- **Causa (comprobada):** `payConfirm()` (index.html l. 2008) hace `closeSheet()`, que vuelve a la hoja madre «Pagos de este mes», y a los 260 ms llama `transition(()=>render(true))` (l. 1573) → `document.startViewTransition`. Las tarjetas con `view-transition-name` (l. 203–204: `.focus-card`, `#hoursCard`, `#untilCard`, `#stepsCard`, `#payList`, `#tipCard`) se animan en la capa de la transición, que va por encima de todo, también de la hoja (`.sheet`, z-index 21). Lo mismo pasa en «Me cayó plata extra» (l. 2025) si se abre desde otra hoja.
- **Chromium:** sí. `repro_pago_video.py` (cuadros c117–c133 de `repro/pago-video/fr/`, ~0,65 s). Prueba que puede fallar: `prueba_pago_vt.py` → con e6f8b37 **falla** (30 cuadros con transición y hoja abierta); con el arreglo aplicado en caliente (`PARCHE=1`) **pasa** (0).
- **Arreglo propuesto (no cambia texto ni diseño):** `transition()` no anima si hay hoja, confirmación o recorrido abiertos (`sheetOpen()||askOpen()||tourI>=0` → `fn()` directo).

### E02 · El marco «vuela» sobre cosas que no son (alta, se reproduce)
- **Cuadros:** 30 fps #127–#130 (paso 1→2: el marco pasa por «¿Te cayó plata extra?» y «Ver los 3 pagos del mes» antes de llegar a «Ya pagué»), #209–#213 (paso 2→3: marco sobre «Ver los 3 pagos», la tarjeta de horas, «Ver deuda por deuda»). La tarjeta del paso que se va se desvanece encima de «Hasta que te paguen»: texto doble (#127–#128, #209–#211). La tarjeta nueva aparece transparente sobre el contenido (6 fps c004, c028).
- **Causa:** es lo que hace el código a propósito (spec 6l G): `tourGo('step')` → `tourLay(sy,anim,vuelo)` (l. 1840) pone la capa fija y anima el marco de la caja vieja a la nueva en 300 ms mientras `tourScroll()` mueve la página por debajo; como las dos cajas quedan arriba en la pantalla, el marco casi no se mueve y lo que cruza por debajo queda iluminado. `tourGhost()` (l. 1826) deja una copia de la tarjeta vieja desvaneciéndose (140 ms) donde estaba.
- **Chromium:** sí, igual (`repro_tour_video.py`, cuadros c143–c146 de `repro/tour-video/fr/`).

### E03 · El dedo mueve la página durante el recorrido (alta, solo en el iPhone)
- **Cuadros:** 30 fps t=1,70–2,13 s: la página se corre ~650 px con inercia (`mov-tour.txt`); en t=2,13 s el hueco iluminado quedó sobre las pestañas (`evidencia/E03`). Vuelve por otro gesto y se detiene justo en la posición del paso (t=3,13 s), que es el fondo de la página porque `tourFit()` agregó relleno abajo: no es el programa trayéndola de vuelta. Pasa otra vez en los pasos 2 y 3.
- **Causa probable:** `tourLock()` (l. 1910) bloquea con `preventDefault()` en `touchmove` sobre `window`. En Chromium funciona (`repro.py tour`: 675 → 675 px con el dedo y con el gesto, en la página y dentro de un iframe). En el iPhone, dentro del visor, no lo respetó. **Hipótesis, sin comprobar**: Safari de iOS no aplica ese bloqueo dentro del marco del visor. E07 apunta a lo mismo.
- **Ojo:** puede que en la app instalada (sin el visor) no pase. No se ha probado.

### E04 · «Cuando pagués, tocá aquí» ilumina solo el botón (media)
- **Cuadros:** 6 fps c029–c030, 30 fps #131+ (t≈4,4–4,7 s). El marco rodea solo «Ya pagué». El monto y el nombre de la deuda quedan cortados arriba, así que no se ve de qué pago es (lo que pide Wilmer).
- **Causa:** `TIPS.today` (l. 1764) apunta a `#view [data-action=pay]`; la tarjeta entera es la alternativa `.focus-card`, que se usa solo si no hay botón.

### E05 · «Saltar» sube de golpe (media, solo en el iPhone)
- **Cuadros:** 30 fps #300 (t=9,97 s, «Saltar» presionado) → #301 (t=10,00 s, ya arriba). El recorrido se cerró en el paso 3 de 4.
- **Chromium:** se desliza: 1113 → 946 → 406 → 149 → 54 → 0 px en ~300 ms (`repro_saltar.py`), como pide 6l G.
- **Causa probable (hipótesis):** al cerrar, `navSync()` (l. 1975) hace `history.go(-1)`. Si dentro del visor de iOS no vale `history.scrollRestoration='manual'` (l. 1988), Safari pone la posición que guardó con esa entrada (arriba, porque `startTour` sube a 0 antes de crearla) y corta el deslizamiento. E08 tiene la misma forma.

### E06 · Ajustes mueve la página de atrás (alta, se reproduce)
- **Cuadros:** 6 fps c019–c024 (t=3,0–3,8 s: la hoja quieta y atrás pasa del título «Progreso» al tarrito), c025–c036.
- **Causa (comprobada en Chromium):** a 440 × 724 la hoja de Ajustes mide 585 px y **cabe**: no tiene nada que desplazar (`scrollHeight` = `clientHeight` = 584). `overscroll-behavior:contain` (l. 347) solo frena cuando la hoja sí se desplaza; si no, el gesto pasa a la página. El arrastre para cerrar (l. 1991) solo atiende el dedo hacia abajo. Nada bloquea el documento mientras hay una hoja abierta (`inert` no impide desplazar).
- **Chromium:** sí, `repro.py ajustes`: dedo hacia arriba sobre la hoja → la página pasa de 0 a 245 px con la hoja abierta. Pasa con **toda hoja corta**, no solo Ajustes.

### E07 · Hoja y fondo se mueven juntos al arrastrar (media, solo en el iPhone)
- **Cuadros:** 30 fps `hoja30-ajustes-cierre.jpg` #003–#019 (t=7,37–7,90 s): la hoja baja y atrás aparecen «Logros».
- **Causa probable:** el arrastre llama `preventDefault()` solo si el primer movimiento va hacia abajo y el evento se puede cancelar. Si el gesto empezó hacia arriba o el iPhone ya estaba desplazando, la página sigue y la hoja también. En Chromium el arrastre no movió lo de atrás (520 → 520). Misma familia que E03.

### E08 · Al cerrar Ajustes la página salta arriba (media, solo en el iPhone)
- **Cuadros:** 30 fps #019 (t=7,90 s: atrás, «Logros») → #020 (t=7,93 s: arriba de todo, con la hoja todavía saliendo).
- **Chromium:** no salta, ni arrastrando ni con atrás del navegador (520 → 520 px, `repro.py cierre`).
- **Causa probable (hipótesis, como E05):** `closeSheet()` (l. 1960) → `navSync()` → `history.go(-1)` y el iPhone restaura la posición guardada. Otra candidata: el foco vuelve al engranaje (`focTwin(SHFOC).focus({preventScroll:true})`) y el iPhone sube hasta él. Para separarlas hace falta una medición en su iPhone.

### E09 · «Esto pag…» no está cortada (sin error)
- Su captura está ampliada unas 3 veces (la letra de 14 px se ve de ~31 px de alto): se ven unos 140 px de ancho.
- Medido en Chromium, ejemplo «base», «₡520,000»: la etiqueta mide 99 px y termina **113 px antes** del borde del contenido de la tarjeta a 440 (su iPhone), 66 px a 393, 63 a 390, 48 a 375 y 33 a 360. A 320 baja, como dice 6l J. La letra en Chromium no es la SF del iPhone: con SF podría medir unos px distinta, pero sobra espacio.

### E10 · Tarrito de noche: dos tonos (media, está en el arte)
- **Qué se ve:** encima de las monedas el vidrio es azul noche; entre las monedas y el borde queda celeste de día; al lado derecho hay una raya oscura (el contorno de día de la imagen de ChatGPT) por dentro del contorno crema de noche. A la mitad se nota más porque hay mucho vidrio a la vista.
- **Causa:** la conversión a noche de `herramientas/tarrito_niveles.py` deja todo lo que está dentro de la zona de monedas como de día («dentro de las monedas todo queda como de día», criterio de 6e7). Eso incluye el vidrio y el contorno de la imagen nueva, no solo las monedas. El nivel que sale con 118 h es `nivel-70-night` (`JAR_LV` 0,697).
- **No hace falta pedir imágenes nuevas para probar:** se puede volver a convertir y pasar a noche el vidrio celeste y la raya oscura que hay dentro de esa zona, sin tocar las monedas. Eso es convertir, no dibujar (regla 8). Si no queda bien, ahí sí se piden niveles de noche al GPT.

### E11 · «Más abajo» tapa texto (media, D2 conocido)
- En Progreso tapa «horas a casa» (2:39, t=8,2–8,7 s). En Hoy tapa «Toca pagar el 5.» (2:30, t=10,1 s). `cueCheck()` (l. 1914) solo esquiva lo que se toca, no el texto. Es la D2 de ESTADO.

### E12 · Frases de «tú» (baja; cambia texto: spec primero)
- `rem_hint` (l. 593): «**Agrega** a tu calendario…» → «Agregá». En inglés no cambia.
- `why_mine` (l. 692): «Con tus deudas, **empieza** por {name}.» se lee como «tú» → «empezá por» o «tu plan empieza por».

### E13 · Ajustes todo azul (pedido de Wilmer)
- Toda la fila es una `.door` con `color:var(--accent)` (l. 141). El valor (`.door .val`) no tiene color propio. Cambiarlo es CSS, sin tocar tokens: el valor con `var(--text)`.

### E14 y E15 (baja)
- E14: el aviso «Logro nuevo: Un mes al día» queda ~1,3 s encima del texto del calendario (6 fps c034–c041; también en `evidencia/E12`, izquierda).
- E15: «5 Oct 2026» es como el iPhone dibuja el campo de fecha con el teléfono en inglés (su menú dice «Copy», «Search with Google»). La app no lo controla. Los montos sin coma («215000») ya están decididos en 6l M, falta construirlos.

## Opciones y recomendación
1. **E01 primero.** Es un cambio de una línea en `transition()`, no se ve distinto y ya tiene una prueba que falla y pasa. Recomendado.
2. **Recorrido (E02–E05), en la línea de lo que pidió Wilmer:**
   - a) Bloqueo de verdad. Además del JS: `touch-action:none` en la capa y la tarjeta, y `overflow:hidden` en `html` mientras haya un paso abierto.
   - b) Cambio de paso **sin marco volando**: se apagan el marco y la tarjeta, la página se mueve sola, y el marco aparece ya en su lugar (fundido de 200 ms).
   - c) Paso 2 ilumina la tarjeta entera del pago, con un puntito de toque que late sobre «Ya pagué».
   - Recomiendo a+b+c. Hay que probarlo **en su iPhone**, dentro del visor y fuera de él.
3. **Hojas (E06–E08):**
   - a) Mientras haya una hoja abierta, la página de atrás no se mueve: `overflow:hidden` en `html` o el truco de `body` fijo con `top:-scrollY` (se devuelve al cerrar). Sirve para todas las hojas.
   - b) Ajustes a pantalla completa (la idea de Wilmer): atrás no queda nada.
   - Recomiendo **a para todas** y **b como prototipo** para comparar en su iPhone.
4. **Antes de arreglar E03, E05, E07 y E08 (solo iPhone):** una versión de diagnóstico, solo en el enlace de prueba, con una línea en pantalla: posición de la página, `scrollRestoration`, si el `touchmove` se pudo cancelar y qué pasó al cerrar. Wilmer graba 20 segundos y sabemos la causa sin adivinar (lección del 2 oct). Preguntar también si en la app instalada pasa lo mismo.
5. **E10:** volver a convertir a noche el vidrio de la zona de monedas antes de pedir imágenes nuevas.
6. **E12 y E13:** al spec y a Wilmer (regla 1). E09 no se toca.

## Archivos
- Evidencia: `evidencia/E01…E13-*.png`; cuadros sueltos en `cuadros/`; hojas de contacto `hoja-*.jpg` (6 fps) y `hoja30-*.jpg` (30 fps).
- Reproducciones: `repro.py` (pago, ajustes, cierre, tour, etiqueta), `repro_pago_video.py`, `repro_tour_video.py`, `repro_saltar.py`, `prueba_pago_vt.py` (falla con e6f8b37, pasa con `PARCHE=1`), `mov.py` y `mov-tour.txt`. Salidas en `repro/`.
- Copia probada: `app-e6f8b37/` (git archive de e6f8b37) y `proto/` (con la barra del prototipo; servidor en el puerto de `port`).

## Lo que no está comprobado
- Todo lo que dice «solo en el iPhone» (E03, E05, E07, E08): la causa es una hipótesis. No se reprodujo en Chromium y no hay WebKit aquí.
- Si estos fallos pasan también en la app instalada, fuera del visor de claude.ai.
- E09: la medida es en Chromium, con otra letra que la del iPhone.
- Esto no pasó por el revisor de entregas (`revisor-entrega`): este agente no puede lanzarlo. Lo tiene que hacer quien lo reciba antes de mostrárselo a Wilmer.

## Cómo llegué aquí
- **Supuse** que el área de la app en el visor mide 440 × 724. Lo medí en las grabaciones (barras de Safari y del visor), no en el visor mismo.
- **Pesé más** lo que se reproduce en Chromium con una prueba que falla: E01 y E06. Lo que solo se ve en el iPhone lo dejé como hipótesis.
- **Dudas:** la causa de E03 y E07 (que el iPhone no respete `preventDefault` dentro del visor) y la de E05 y E08 (historial o foco). Las dos explican lo que se ve, pero ninguna está medida.
- **Sesgos:** leí el código antes de mirar todos los cuadros, y eso empuja a ver lo que el código predice. Para compensar, el desplazamiento de E03 lo medí cuadro a cuadro (`mov-tour.txt`) en vez de suponerlo. El regreso a la posición del paso parecía obra del programa, y la medida mostró que era el fondo de la página.
