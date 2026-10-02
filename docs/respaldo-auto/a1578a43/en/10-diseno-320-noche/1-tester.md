# 10-diseno-320-noche · Tester (app en inglés) · v7.49

Área: cómo se ve la app en inglés a 320, 360 y 390 px, de día y de noche. Busqué desbordes, textos cortados, botones que bajan de línea, filas de dos campos, cosas fuera de pantalla y contraste de noche.
Reloj fijo: **miércoles 30 de setiembre de 2026, 10:00 (America/Costa_Rica)** con `page.clock.install`. Chromium 1194 con agente, toque y tamaño de iPhone (no es Safari).
Scripts y capturas: esta carpeta (`sweep.py` + `meas.js`, `pass2.py`, `tour.py`/`tour2.py`/`tour3.py`, `scr*.py`, `wz.py`, `onb.py`, `rows.py`, `fc.py`; capturas en `shots/`, `shots2/` y los mosaicos `m-*.png`).

## Resumen

El inglés entra bien. En 204 vistas (4 pestañas, 21 hojas, 7 pasos de Armá tu plan, confirmación y recorrido × 3 anchos × día/noche) y en la bienvenida (6 pasos × 3 anchos × día/noche):
- `scrollWidth` = ancho de pantalla en todas;
- ningún elemento fuera de pantalla;
- ninguna clave sin traducir (`⟨…⟩`);
- ningún error de consola;
- todas las filas de dos campos (`.two`) con el borde de abajo parejo (0 px de diferencia) y el mismo alto.

Encontré tres cosas nuevas. Dos no son solo del inglés, pero se ven en esta área (320 px).

## Hallazgos

### 10-diseno-320-noche-T1 · media · CONFIRMADO — Una hoja se abre con el desplazamiento de la hoja anterior: el título queda escondido
- **Dónde:** `app/index.html:1498` (`openSheet()`: cambia `sheetBody.innerHTML` y nunca pone `#sheet.scrollTop=0`). Solo `shHist` lo reinicia (línea 1570).
- **Repro (toques reales, `scr2.py`):** a 320×568, en inglés y de noche → engranaje (Settings) → bajar hasta el final (scrollTop 1946) → tocar fuera para cerrar → tocar «Until payday» en Today. La hoja se abre con `scrollTop` 219 (el máximo). «You have ₡41,292 left» queda en y = −105 px, fuera de la vista: se ve la mitad de abajo del recibo sin su título (`scroll-carry-until-320.png`). En español pasa igual (scrollTop 199, título en −85).
- **Alcance medido (`scr3.py`: Settings bajada hasta el final, cerrar y abrir otra):**
  - A 320: se abren corridas Until 219, Total 258, deuda 105, nueva deuda 37, «I paid» 111, «Extra money» 63, movimientos del ahorro 113, «Most expensive first» 136, ¿Y si…? 18. Settings misma se abre en 115.
  - A 375×667 (iPhone SE): Total 111, deuda 16, «I paid» 22, Settings 70.
  - A 360×740: Total 64, Settings 37.
  - A 390×844, con los datos de ejemplo, ninguna hoja pasa de alto, así que ahí no se nota. Con más deudas sería **PLAUSIBLE**.
  - Las hojas con campo quedan menos corridas porque el `focus()` las sube hasta el campo, pero el título sigue escondido.
- **Efecto extra (PLAUSIBLE, por lectura del código):** arrastrar para cerrar solo funciona con `sh.scrollTop===0` (línea 1523). Una hoja que se abre corrida no se cierra arrastrando hasta que la persona la sube.
- **Arreglo:** en `openSheet()`, `$('sheet').scrollTop=0` antes de poner el contenido. Si la hoja se abre desde otra (SH), se puede guardar y devolver el scroll de esa otra al volver. No cambia el diseño: devuelve lo que se espera (toda hoja empieza arriba).
- **Prueba:** en `v729test.py`, abrir Settings, `scrollTop=99999`, cerrar, abrir `shUntil()` a 320×568 y comprobar `#sheet.scrollTop===0`.

### 10-diseno-320-noche-T2 · baja · CONFIRMADO — A 320×568 el recorrido de Hoy tapa el número que está explicando
- **Dónde:** `tourPlace()`/`tourStep()` en `app/index.html:1479-1489`. La prueba actual (`v729test.py`, «tour_never_covers») solo pide una ventana de ≥ 20 px. No mira cuánto se ve de lo iluminado.
- **Repro (`tour3.py`):** datos `base`, `startTour('today')`, tocar Next. Porcentaje de lo iluminado que queda a la vista dentro de la ventana:

  | Tarjeta del recorrido | 320×568 EN | 320×568 ES | 360×640 EN/ES | 375×667 |
  |---|---|---|---|---|
  | «Your debt, in hours» | **34 %** (76 de 222 px) | 42 % (76 de 181) | 82 % | 100 % |
  | «Until payday» | **34 %** (77 de 227) | 21 % (50 de 245) | 73 % | 100 % |

  Captura `shots2/tourreal-320-en-0.png` (y el mosaico `m-tour-320.png`): la ventana muestra solo «YOUR DEBT IN HOURS OF YOUR LIFE». «1,935 h», que es de lo que habla la tarjeta («It is what you owe, counted in hours…»), queda debajo de las pestañas. En «Until payday» apenas asoma la parte de arriba de «₡41,292».
  Pasa igual en Progress, «Your jar», a 320 (`tour2.py`: ventana de 407 a 490 sobre un tarrito de 413 a 681).
- **Lo que pone el inglés:** a 320 el rótulo «YOUR DEBT IN HOURS OF YOUR LIFE» ocupa dos líneas (en español «TU DEUDA EN HORAS DE VIDA» ocupa una), así que la tarjeta mide 222 px en vez de 181. Además, a 320 y 360 «Skip» y «Next» van uno encima del otro (en los dos idiomas), y la tarjeta del recorrido sube a unos 314 px de 568.
- **Arreglo (visual, decide Wilmer):**
  - (a) a ≤ 360 px, «Skip» y «Next» en la misma fila, como a 375 y más, lo que ahorra unos 60 px;
  - (b) si lo iluminado no cabe entero, correr la página para que quede a la vista lo de arriba hasta el número grande (`.big`), no solo el rótulo;
  - (c) en la prueba, pedir que se vea ≥ 60 % de lo iluminado, o su `.big`, a 320×568.

### 10-diseno-320-noche-T3 · baja · CONFIRMADO — Armá tu plan, paso 1, a 320: «Préstamo Popular · ₡6,…» corta el monto
- **Dónde:** la lista «Already written down:» del paso 1 (`renderWiz`, botón `.wz-ed` con `text-overflow:ellipsis`, línea 237 del CSS).
- **Repro (`wz.py`, `sweep.json`):** a 320, datos de ejemplo, Settings → «Review my plan step by step» → Next. La fila dice «Préstamo Popular · ₡6,…». Mide 211 px de texto en 178 px de caja (mosaico `m-wiz-320-dark.png`, 2.ª captura). Lo que se pierde es el **monto**, no el nombre.
- **Lo que pone el inglés:** «Remove» mide 62 px y «Quitar» 49. En español la caja es de 191 px y también se corta (211 > 191), pero menos. A 360, 375 y 390 no se corta en ningún idioma.
- **Arreglo (visual, decide Wilmer):** que se corte el nombre, con el monto en un `<span>` `flex:none; white-space:nowrap`. O el monto en una segunda línea, como en Debts.

## Ya reportado, visto en inglés en más lugares (no lo cuento como nuevo)
- **07-ajustes-respaldo-T5 / 02-hoy-T6:** hay una causa común que no está dicha. `button{text-align:left}` (línea 37) y `.btn` (línea 69) centra con flex pero no pone `text-align:center`. Todo botón ancho que baja de línea queda con el texto a la izquierda. Además de Settings, a 320 se ve en Today, «Remind me in my calendar» (2 líneas), y en Debts, «Review my plan step by step» (2 líneas), en los dos idiomas (`m-tabs-320-dark-0.png`). La sangría de 8 px de «Extra money came in» (02-hoy-T6) también sale en español a 320 y a 360 (`fc.py`: 31 px contra 23). Arreglo común: `.btn{text-align:center}` y `.focus-card .btn+.btn{margin-left:0}` con `gap` en el contenedor.
- **Contraste de noche:** lo único bajo 4,5:1 en las 204 vistas es el botón rojo de la confirmación, «Erase» (blanco sobre #F08A82, **2,42:1**, `m-tour-confirm.png`). Ya está en Pendientes de CLAUDE.md. En inglés es igual.
- R6-03 / 02-hoy-T1 (ejemplo con nombres en español), 05-progreso-T11 (sticker «MI PLAN» en el álbum en inglés), 08-textos-ingles-T2 («Your jar toward A month of your life»), 04-tu-plata-T2 («by 20 December»), 03-deudas-plan-T2 («minimum» en préstamos) y 06-hojas-formularios-T5 («That is 0 hours home.»): los vi en las capturas y no los repito.

## Qué revisé sin defecto
- Largo del inglés contra el español en botones (`pass2.py`, 3 anchos × 2 temas, 4 pestañas y 18 hojas): los botones que bajan de línea en inglés también bajan en español. Solo es del inglés «Erase everything and start over» a 320, que ocupa 2 líneas y se ve bien. Y «Export payments (CSV)» a 360, que ocupa 3 líneas, ya está en 07-T5.
- Filas de Today «Pagos de este mes» (`rows.py`): en inglés son igual de altas o más bajas que en español.
- Filas de dos campos: «Current balance / Annual rate %», «Minimum payment a month / Due day (1–31)» (la etiqueta de la izquierda ocupa 2 líneas a 320 y el campo igual calza abajo), «Amount / Month it is paid», «Interest included / Insurance», paso 1 de Armá tu plan. Diferencia de borde de abajo: 0 px en todas.
- Bienvenida en inglés a 320, 360 y 390, día y noche (`onb.py`): sin desborde ni errores. El «125» cortado que marca el script es el carrete del número, a propósito.
- Encabezado, pestañas («Today / Debts / Money / Progress») y logo: caben a 320 en los dos temas.

## No cubierto
- Safari de verdad y el zoom de texto (R10-01/02 ya lo miden en español).
- Los ejemplos que no son `base` (`cards`, `small`, `house`, `tight`, `split`) en todas las hojas. Solo usé `base` y `sample()`. Con más deudas, T1 a 390 queda PLAUSIBLE.
- Respaldo encendido (hojas de clave y conectar con datos reales del servidor).

## Cómo llegué aquí
- **Supuse** que «320 px» es un iPhone SE de primera generación (320×568). Por eso usé ese alto. A 390 usé 844.
- **Pesé más** lo que se mide (scrollWidth, cajas, porcentaje visible) que la impresión en captura. El detector de botones «envueltos» y el de contraste son aproximados: marcan filas enteras como botones y no ven el arte. Por eso revisé a ojo cada cosa antes de contarla, y descarté casi todo lo que marcaron.
- **Me equivoqué una vez y lo corregí:** en la primera pasada puse un `Date.now` propio además de `page.clock`, y la app dijo «Thursday, October 1». Lo quité y usé solo `page.clock` con la zona de Costa Rica: da «Wednesday, September 30».
- También descarté un falso positivo: llamando `startTour('savings')` por código, la primera tarjeta salía sin ventana. Con el toque real en la pestaña (`tour2.py`) sale bien, así que no lo reporto.
- **Dudas:** T1 lo encontré porque mis capturas en serie salían corridas. Lo confirmé después con toques reales. El efecto sobre el arrastre es lectura del código, no lo medí.
- **Sesgos posibles:** busqué sobre todo diferencias entre inglés y español. Por eso dos hallazgos (T1 y T2) son de los dos idiomas: los dejo porque son de esta área (320 px), no del idioma.
