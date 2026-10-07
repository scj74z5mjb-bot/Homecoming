# M · J, K, L e I en una sola copia, con lo que Wilmer decidió el 7 oct (maqueta)

Copia de trabajo: `scratchpad/maq-M/app/` (sale de `maq-I`, con J, K y L juntados encima; la base de todas es la v7.57, `proto/l-cambiar` @ 10ded26). No se tocó `app/`, `pruebas/`, `servidor/` ni el spec del repo. Sin commit ni push de mi parte (el commit `f18d171` del 7 oct, hecho fuera de esta ronda, ya incluyó las imágenes `m-*` que existían en ese momento; las imágenes finales son las que están en la carpeta ahora). La línea `const WEBP=` nunca se imprimió: se buscó y se editó en `maq-M/index.sinwebp.html` y la línea se volvió a poner con el mismo md5 (`843b34cf…`, igual a la de v7.57). `sw.js` sigue en `homecoming-v7.57` (es una maqueta). Guiones, salidas y capturas sueltas: `scratchpad/maq-M/guiones/` y `maq-M/capturas-webkit/` (no están en el repo).

Al lado va `index.html.patch`, de `maq-v757/index.sinwebp.html` a la maqueta sin la línea WEBP: 41 bloques, 203 KB. Comprobado con `patch --dry-run` y con `patch` + `cmp`: da la copia exacta (md5 `55ffd6e5…`). **[corregido tras la revisión: con los arreglos del 7 oct (§10) el parche se rehízo; sigue en 41 bloques y 203 KB y da la copia exacta con md5 `8caaa269…`; también aplica sobre `maq-v757/app/index.html` y da exactamente `maq-M/app/index.html`. El md5 de la línea WEBP es `196524d9…` si se cuenta con su salto de línea y `843b34cf…` sin él: es la misma línea, igual en `maq-M` y en `maq-v757`.]** También aplica limpio sobre `maq-v757/app/index.html` (con la línea) y da exactamente `maq-M/app/index.html`.

## 1. Qué es

La maqueta de todas las pantallas con el lenguaje de `LENGUAJE.md` (puntos 15 a 21), en una sola copia. Lo que ya estaba decidido queda puesto, sin variantes. Lo que Wilmer pidió ver («probemos») viene en clases de `<body>` que están apagadas.

**Imágenes** (`docs/investigacion/2026-10-05/finerd/imagenes/`, 390 × 844 a 2x, reloj fijo 2026-10-05T15:00, `loadDemo('base')`, `S.name='Wilmer'`; «antes» = `maq-v757`, «después» = esta copia; miradas una por una):
`m-deudas.jpg`, `m-gasto-anio.jpg`, `m-ajustes.jpg` (la página entera partida en 3), `m-yapague-opciones.jpg` (la de hoy y los rediseños, en 6 cuadros), `m-yapague-frases.jpg`, `m-barras.jpg`, `m-pagos-mes.jpg`, `m-noche.jpg`.
Las de Ajustes se sacaron «como instalada» (`navigator.standalone`) y con una dirección de respaldo que no existe, para que los botones del respaldo salgan activos y no el aviso «necesita internet». En el teléfono, abierta en Safari sin instalar, sale además el aviso de «agregá a la pantalla de inicio».

## 2. Cómo se juntaron I, J, K y L, y cada choque resuelto

**Método.** Fusión de tres vías con `git merge-file`: base `maq-v757/index.sinwebp.html`, primero I (que ya traía H2 pasado a v7.57), después J, K y L, cada una contra la base. Texto en conflicto: J ninguno; K uno (el final de la hoja de estilos: I y K agregaron CSS en el mismo lugar); L uno (lo mismo). Los dos se resolvieron dejando los dos bloques. Después se buscaron los choques que git no ve: funciones o constantes repetidas (ninguna), claves del diccionario repetidas (ninguna; 985 en español y 985 en inglés) y reglas de CSS que se pisan. Esos fueron los choques de verdad:

| # | Choque | Qué hacía cada lado | Cómo se resolvió |
|---|---|---|---|
| 1 | **Cajitas 2 × 2: cinco definiciones** (`.e1-duo`, `.mini`) | I (de H2): blancas, con flechita, relleno 20, `span 3`. J: `span 2`, celestes con `.sh-duo`. K: celestes, relleno 16, margen propio, `.wide`, `.xx`. L: `.one` y una regla que estira a ancho completo a la última cajita impar | Una sola definición. Si se hubieran dejado las cinco, la regla de K (después de la de I) habría vuelto celestes las cajitas de Hoy, y la de L habría estirado la tercera cajita del camino (K) a ancho completo. Ahora: base blanca de Hoy; **dentro de la hoja (`#sheet`) celestes** con relleno 16; `span 2` solo en el historial de una deuda (sin línea de abajo); la regla de «última impar» solo en las cajitas de L (`.px-duo`); `.xx` (15 cifras o más) y `.ok` (verde) unidos; el hueco de 18 px para la flechita (`:before` de I) solo en las cajitas que llevan flechita (`button.mini`), así «Intereses y pólizas» ya no se parte antes en las que no la llevan |
| 2 | **`hoja-franja`**: dos implementaciones (J con `.card-art.fr` y `--fy`; K con `#sheetBody>.card-art:first-child`, `.set-scr .card-art` y `.a-wallet…a-key`) | Franja de arte en las hojas | Fuera todo: el CSS, la clase `fr`, el `--fy` y las clases de recorte de cada dibujo. Las hojas vuelven a `<span class="card-art">` como en v7.57 (punto 16) |
| 3 | **Tres funciones para la misma clase `menos-texto`**: `px()` (J), `kMT()`+`tm()` (K), `MT()`+`pt()` (L) | Cada una lee `document.body.classList` | Una sola clase en `<body class="menos-texto">`, siempre prendida. Las tres funciones quedan como estaban (juntarlas en una es limpieza para cuando esto pase a `app/`; no la hice porque suma riesgo sin cambiar nada visible) |
| 4 | **«¿Cuál me conviene?»**: L la había acortado (`pt('why_aval_a')`) | Texto corto | Vuelve a `t('why_aval_a')` y se borra `px_why_aval_a` (es y en). Medido: el texto de la hoja es **idéntico** al de v7.57 con el mismo estado |
| 5 | **«Ya pagué» albaricoque**: J lo hacía con `body.yp-alba`; Hoy ya lo tenía por `.e3-hero .btn`; la fila que sale al deslizar en la lista de Deudas (`.lsw-pay`) era azul | Solo en una variante | Fijo: la regla de `#payList .btn.soft` ya no depende de clase y `.lsw-pay` pasa a `--apricot`/`--on-apricot`. Son los únicos tres botones con ese texto |
| 6 | **Barras**: K puso 14 px (camino y ahorro) y 12 px (álbum) | «unos cuantos px más» | Las tres a **14 px** (el álbum sube de 12 a 14). 12 y 18 solo en `m-barras.jpg` (se inyectan al capturar, no hay clase) |
| 7 | **Flechitas de Ajustes**: K las llevó a 347 solo en `.set-rows` | Solo las filas de datos | Ahora todas las puertas y filas de ejemplos de la página de Ajustes (`.set-scr .door`, `.set-scr .demo-list .row-btn`). La regla de `.sheet` (20 px) queda para la hoja de Ajustes que sale durante la bienvenida o Armá tu plan |
| 8 | **«Más»** (`shMore`) y su puerta | Hoja con moneda, ejemplos, archivos, recorrido | Se quitó la función, el `case 'more'` y la puerta (en la página y en la hoja de respaldo de Ajustes). Su contenido está en la página (punto 6 del encargo). `currency` ya no abre la hoja: redibuja la página |
| 9 | **`vSavings`** (K puso `thick` en la barra del ahorro; I cambió la tarjeta de arriba y la fila del final) | Dos cambios en la misma función | No chocaron como texto: git los juntó. Comprobado a ojo y por medida: la barra del ahorro mide 14 px y la franja de «Lo que te queda» sigue como en I (`m-barras.jpg`) |
| 10 | **Cajitas de L que K y J no tenían** (`.result.px-plain`, `.onb-reveal`) | `.result.px-plain .e1-duo{margin:0}` perdía contra la nueva regla de las hojas (más específica) | Pasó a `#sheet .result.px-plain .e1-duo` |
| 11 | **Claves `px_`** de J (17), K (29) y L (71) | Cada ronda puso las suyas | Sin repetidas. 131 en total: 116 de J, K y L (70 de L: se fue `px_why_aval_a`) y 15 nuevas de esta ronda |
| 12 | **Un nombre largo o un monto de 15 cifras en las cajitas** | Ninguna ronda lo había probado en 2 columnas a 360 | La prueba de estrés lo encontró (₡987 mil millones en «Sus datos» del gasto del año a 360). `.mini .num.xx` ahora baja de renglón en vez de salirse de la cajita |

Nada de lo de I, J, K y L se perdió: todo lo que no estaba en el encargo como cambio queda como lo dejó cada ronda (por ejemplo `atras-arriba` de K y `bienv-1..3` de L, apagadas).

## 3. Lo que quedó puesto (sin variantes)

1. **Menos texto en todas las pantallas de J, K y L** (`<body class="menos-texto">`). Excepción: «¿Cuál me conviene?» como en v7.57 (choque 4).
2. **«Ya pagué» en albaricoque en toda la app**: botón de Hoy, pastillas de «Pagos de este mes» y el botón que sale al deslizar una fila en la lista de Deudas. «Ya lo pagué» (gasto del año) y «Anotar el pago» quedan **azules** (pregunta 2).
3. **Arte chico en todas las hojas; `hoja-franja` ya no existe.** Las hojas que tienen dibujo lo llevan chico a la derecha, como en v7.57: pagos del mes (calendario), «Lo que debés, deuda por deuda» (tendedero), entradas y salidas (chanchito), camino (lámpara), plata extra (alas), historial de una deuda (sobre), ¿Cuál me conviene? (calculadora), ¿Y si…? (paraguas), gasto del año (recibo) y lo básico (cartera). Las que no tenían siguen sin dibujo: Ya pagué, editar una deuda, historial de pagos, cuánto pago al mes, ahorro (agregué y usé), editar un gasto del año, el álbum y su sticker, cada dato de Ajustes y el respaldo. No hay arte para ellas y no se agrega arte nuevo (pregunta 9).
4. **Franja en Deudas.** «Debés en total» lleva el reloj de arena en franja, como «Lo que te queda» (`.e3-hero.e3-reloj`). El velo llega lleno a 114 px de la tarjeta (a 350 de ancho), antes de donde empieza el rótulo (119 px). **[corregido tras la revisión: con ese velo la punta de la llama de la vela se veía como un «^» a la derecha del reloj. Ahora el velo llega lleno al 52 % del dibujo (antes 57 %); la llama empieza al 53 %. Medido en §10.]** Contraste medido píxel por píxel (§5). Para que ₡16,220,000 y montos más grandes quepan se agregó `e3-xlong` (12 caracteres o más).
5. **Cajitas.** Las del historial de una deuda (J), las de entradas y salidas (K) y las de ¿Y si…? (L), ahora siempre. **Nuevo:** «Sus datos» de un gasto del año en 2 × 2 (monto, mes, ¿cada cuánto?, apartá al mes): el título y «Cambiar» arriba, a la vista, y las cuatro cajitas debajo; sin franja, así el bloque sube (`m-gasto-anio.jpg`). En las hojas son celestes (`--accent-soft`); en las pestañas, blancas. Debajo de 360 px van en columna. **También quedaron** las cajitas del camino (K) y las de «Tus horas», paso 2 y paso 3 de Armá tu plan (L), que no estaban en la lista del encargo: reemplazan frases que el menos texto ya quitó (pregunta 1).
6. **Ajustes en una sola página.** De arriba abajo, cada una con su título (`m-ajustes.jpg`):
   - **Tus datos**: nombre, lo que te llega, horas, lo básico, día de pago y ahorro. Cada fila abre su hojita para escribir el valor, igual que antes.
   - **Cómo se ve**: idioma (Español | English), tema (Auto | Claro | Oscuro) y moneda (₡ $ € £ MX$), tocables en la página, sin hoja. Al tocar no sube la página y el foco queda en la opción tocada.
   - **Tu respaldo**: apagado: la explicación y los dos botones («Activar respaldo automático», «Tengo un código o una clave»). Encendido: el estado («Respaldado hoy a las…»), el botón principal («Conectar otro teléfono») y una puerta «Más opciones del respaldo».
   - **Datos de ejemplo**: el aviso (que dice cómo no perder lo tuyo: «Descargar respaldo» y «Restaurar») y la lista de 7 casos.
   - **Archivos**: descargar respaldo, exportar pagos (CSV), restaurar.
   - **El recorrido**: «Ver el recorrido otra vez».
   - **Borrar todo y empezar de cero**, al final, con su confirmación.

   **Qué quedó en hoja y por qué.** Cada dato (escribir un valor), el flujo de activar el respaldo (la clave de rescate y confirmarla), el de «Tengo un código o una clave», «Conectar otro teléfono» (muestra el código), y las cuatro acciones de la puerta «Más opciones del respaldo» (ver mi clave, sacar a los otros teléfonos, apagar, borrar mi copia): son interacciones con su confirmación o con un valor que hay que escribir o leer. Esas cuatro las dejé detrás de una puerta y no en 4 botones más en la página, porque son raras y dos son destructivas; si preferís los 5 botones en la página, es cambiar una línea (pregunta 7). La página se pone al día sola cuando se cierra una hoja del respaldo (probado: apagar desde la hoja deja la página en «apagado»).
7. **Flechitas, letra y botones** como los pidió el encargo (§5). Ver las 3 excepciones de «Cuánto va a cada deuda este mes» (§7).

## 4. Las variantes (para mostrar)

Todas se prenden con una clase en `<body>` y están **apagadas**. `document.body.classList.add('yp-2')` y abrir «Ya pagué».

**«Ya pagué» (`shPay`, punto 21)** — `m-yapague-opciones.jpg`. El de hoy queda por defecto, con su frase («Solo el resto baja la deuda…»). Los rediseños agregan el nombre de la deuda arriba (la hoja de hoy no decía de cuál deuda era), el monto grande y editable (₡ + 36 px) y mueven «Homecoming nunca mueve plata, solo anota.» debajo del botón. Los tres botones de anotar van en **albaricoque** (pregunta 2). Los campos son los mismos (`pTotal`, `pInt`, `pIns`, `pDate`) y la cuenta es la misma: lo comprobé (§5).

| Clase | Idea | Frase | Cómo se ve | Lo que me preocupa |
|---|---|---|---|---|
| `yp-1` | Monto grande arriba; intereses (y pólizas) como hoy; **una frase viva** que escribe la cuenta con los números del momento; las horas a casa en una línea verde | F1 | El cambio más chico respecto a hoy. La cuenta se lee de corrido | Con intereses en 0, F1 dice «Pagaste ₡140,000 y todo baja tu deuda»: afirma más que la hoja de hoy, que solo dice cuánto baja **[corregido tras la revisión: eso salía por defecto, al abrir la hoja, sin que nadie escribiera nada. Ahora F1 no dice nada hasta que la persona toca o escribe en intereses (o en pólizas); ver §10]** |
| `yp-2` | Monto grande arriba y **cajitas que se actualizan al escribir**: el interés se escribe *dentro* de su cajita (para un préstamo, también las pólizas), y las otras dos muestran «Bajó la deuda» y «Horas a casa» | F2 | Se ve la cuenta partida en 4 números, como el historial | Un campo disfrazado de cajita: se puede pensar que no se toca. Lleva el campo blanco adentro para que se note |
| `yp-3` | Monto grande y **dos cajitas** (baja y horas); los intereses y la fecha **a un toque**: «Cambiar intereses o fecha», con un resumen («Intereses ₡17,000 · 5 de octubre de 2026») | F4 (dentro de lo que se abre) | La hoja más corta; el pago y las horas se ven sin escribir más | Si «casi siempre quedan igual», bien; pero el interés de una tarjeta casi nunca es 0 y aquí queda escondido. Es la que más arriesga la honestidad de la cuenta |

**Mi lectura (criterio mío, no dato):** yp-1 si querés tocar poco; yp-2 si querés que la cuenta se vea; yp-3 solo si probamos con personas que el interés casi siempre es el que sugerimos (hoy sugerimos 0).

**Las cuatro frases** (`pay_hint`, el «resto») — `m-yapague-frases.jpg`. Cada una con clave `px_pf1…px_pf4`, en español e inglés. Se pueden probar en cualquier versión con `pf-1…pf-4` en `<body>` (la imagen las muestra en la hoja de hoy con los mismos números):

| Frase | Texto | Lo bueno | Lo que le veo |
|---|---|---|---|
| F1 | «Pagaste ₡140,000: ₡17,000 de intereses y ₡123,000 que bajan tu deuda.» (con los números del momento; otras dos frases enteras para «sin intereses» y «intereses y pólizas») | Es la que más se entiende: enseña la cuenta con los números de la persona; no hay palabra rara | No dice «horas a casa» (por eso yp-1 las pone aparte); aparece solo cuando ya escribiste **[corregido tras la revisión: no era cierto. Salía al abrir la hoja, con intereses en 0 («Pagaste ₡140,000 y todo baja tu deuda.»), y con un pago mayor que el saldo contaba lo que sobra como «intereses». Ahora sí es cierto: la frase no sale hasta que la persona toca o escribe en intereses o pólizas, y tampoco sale si el pago pasa del saldo. Ver §10 y la pregunta 10 (b)]** |
| F2 | «Los intereses se van al banco. Lo demás baja tu deuda y trae horas a casa.» | Corta; dice a dónde va cada cosa y trae las horas | «Banco»: un préstamo de cooperativa o de un familiar no es un banco (pregunta 4) |
| F3 | «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.» | Cierra la idea de «resto» sin la palabra | Es la más abstracta; no dice dónde ver los intereses |
| F4 | «Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.» | Dice dónde mirar | «Eso» tiene que adivinarse (los intereses); «lo demás» queda cerca del «resto» que Wilmer no entendía |

Mejoré una cosa sin cambiar la idea: F1 sale en tres versiones completas (con intereses, con intereses y pólizas, y sin intereses) en vez de pegar pedazos. Las otras tres quedaron con tus palabras.

**Otras clases que ya existían y no se tocan** (apagadas): `bienv-1`, `bienv-2` y `bienv-3` (las tres bienvenidas de L, tal cual; todas llevan a «Empezar» y a «Ver con datos de ejemplo»: probado) y `atras-arriba` (K: «‹ Atrás» arriba en el respaldo; probado que con la clase hay botón arriba y sin ella el de abajo; pregunta 6).

**Barras de avance** — `m-barras.jpg`: 12, 14 y 18 px en el camino, el ahorro de Tu plata y el álbum, de día. Quedó **14**. A 12 se pierde en el camino (3 %); a 18 el ahorro con sus marcas de 1, 2 y 3 meses se ve pesado. Mi lectura: 14 (pregunta 5).

## 5. Medidas

Chromium (`/opt/pw-browsers/chromium-1194`, Playwright de Python), reloj fijo, `loadDemo('base')`. **Cada medida se vio fallar una vez** (columna «falla si»). Guiones en `maq-M/guiones/` (`m-desbordes.py`, `m-flechas.py`, `m-contraste.py`, `m-sinbajar.py`, `m-recorrido.py`, `m-paridad.py`, `m-toques.py`, `m-esc.py`, `m-estres.py`, `m-ronda.py`, `m-webkit.py`).

| Medida | Resultado | Cómo se vio fallar |
|---|---|---|
| **Desbordes, letra ≥ 14 px, botones y campos ≥ 44 px** (`m-desbordes.py`): Hoy (844 y 640), Deudas (carrusel y lista), Tu plata, Progreso, Ajustes (apagado y con el respaldo encendido), «Ya pagué» en hoy, yp-1, yp-2 y yp-3 con tarjeta, préstamo y compra a cuotas, las 4 frases, y 21 hojas (pagos del mes, deuda, historial, plata extra, pagos, presupuesto, lo básico, ahorro, entradas y salidas, gasto del año, camino, álbum, dona, respaldo, dos datos, ¿Cuál me conviene?, 4 ramas de ¿Y si…?); 320, 360 y 390; día y noche; español e inglés | **540 casos, 0 fallas** (scroll horizontal, borde fuera, letra, botón, texto de cajita fuera de su cajita). Consola: ninguna **[corregido tras la revisión: «botones ≥ 44, 0 fallas» se cumple en alto, no en ancho: en Ajustes los botones de moneda `$`, `£` y `€` miden 35,5 × 45,5 px y `₡` 38,3 × 45,5. Es igual en la hoja «Más» de la v7.57, no es regresión; ver §10 (d)]** | Con CSS que fuerza el desborde (`--romper`: monto de 70 px, cajitas de 70 px, texto de 11 px, puertas de 30 px): **480 de 540 con falla** |
| **Flechitas** (`m-flechas.py`): `right` de cada `.chev` (Hoy, Deudas en carrusel y en lista, Tu plata, Progreso, Ajustes, Pagos de este mes, historial de pagos) | A 390: **347**; a 360: 317; a 320: 277. Las cajitas de Hoy, a 23 px de su borde. **Excepción: 3 flechitas de «Cuánto va a cada deuda este mes» (Deudas) en 332 / 302 / 262** (§7) | v7.57: **23 flechitas fuera** (370 en «¿Cómo funciona…?» y Ajustes, 367 en el historial de pagos, 351, 332). Con 9 px de más en Ajustes (`--romper`): marca 338 |
| **Contraste de la franja de Deudas** (`m-contraste.py`), píxel por píxel contra lo que hay debajo del texto, 390, 360 y 320 | Rótulo **5,78** de día y **7,26** de noche; monto **11,10** y **10,84**; «En 3 deudas.» **5,49** y **8,08**; «Ver deuda por deuda» 5,78 y 7,26. **0 píxeles bajo 4,5** (de 8 608 del rótulo y 44 786 del monto a 390). Control: Tu plata y Hoy dan 5,78 y 5,73 como en la ronda I | Con el velo que llega lleno mucho más abajo (`--romper`): el rótulo da **1,0** y el monto **1,34** |
| **Hoy con las barras del iPhone** (`m-sinbajar.py`, `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}` a 390 × 844; 390 × 664 y 375 × 667 sin inyectar) | A 390 × 844: «Ya pagué» **477–529**, entero; «Ver los 3 pagos» entero; barra de pestañas desde 730; **0 de 4 cajitas enteras** (la primera fila, 677–835, asoma 53 px). A 390 × 664 y 375 × 667 (densidad compacta): «Ya pagué» 430–482 y 424–475, enteros; 0 de 4 cajitas. Día y noche iguales. v7.57: 0 de 2 tarjetas | Con 260 px bajo «TU PRÓXIMO PAGO» (`--romper`): «Ya pagué» pasa a «no» (735–787) |
| **Recorrido** (`m-recorrido.py`): cada paso encuentra lo que señala; 390 × 844, 390 × 664, 375 × 667, 320 × 568; día y noche | 20 casos, **0 fallas** (4 pasos declarados y 4 encontrados en Hoy; 2 y 2 en las otras). Se cortan a propósito, como en v7.57 y en I, el paso 2 de Tu plata y, a 320 × 568, el de Hoy y el de Deudas | Si un paso apunta a algo que no existe, la medida dice «declarados 4, encontrados 3» (ronda I) |
| **Paridad del diccionario** (`m-paridad.py`) | **985 claves en español y 985 en inglés**, mismos `{marcadores}`, ninguna vacía salvo tres a propósito (`px_dv_eb`, `px_dh_left` de J y `px_ob_name_hint` de L). 131 claves `px_`, 15 de esta ronda (§6). Frente a v7.57 no se perdió ninguna; las 4 sin `px_` (`r_left`, `e3_pct`, `f2_list`, `f2_one`) son de la ronda I | Quitando una clave del inglés, cambiando un marcador y vaciando una: marca las tres |
| **Toques** (`m-toques.py`, usa `assert`): cada fila de Ajustes abre su hoja y vuelve a la página; guardar el día de pago; idioma, tema y moneda en la página (sin subir, con el foco en la opción); descargas de respaldo y CSV; selector de restaurar; ejemplos con su confirmación; recorrido; borrar todo (cancelar y aceptar); «‹ Atrás». **Respaldo con el servidor local** (`servidor/local.mjs`): activar, clave mala, clave buena, conectar otro teléfono (código), ver la clave, sacar teléfonos (confirma), apagar (confirma; la hoja y la página quedan al día), «Tengo un código o una clave» | **80 comprobaciones, 80 pasan** | Con una versión que cambia el interés tecleado: falla la comparación («pagar-yp-2-card-igual-que-hoy») |
| **«Ya pagué»: la matemática** (dentro de `m-toques.py`): tarjeta, préstamo con pólizas y compra a cuotas, con las cuatro versiones | Las cuatro dejan **exactamente** el mismo pago y el mismo saldo con los mismos números; un pago imposible (intereses mayores que el pago) no se guarda y avisa; las 4 frases con los números del momento | (la misma falla de arriba) |
| **`esc()`** (`m-esc.py`): `<img src=x onerror=…>` como nombre de la persona, de las deudas y del gasto del año, en 23 pantallas y hojas, día y noche | **46 casos, 0** elementos inyectados ni `onerror` ejecutado | Sin `esc()` (`--romper`): 46 de 46 inyectados |
| **Estrés** (`m-estres.py`): saldos de 13 cifras, nombre de 50 letras, salario de 13 cifras, pago de 12 cifras; 320 y 360, día y noche | 40 casos, 0 fallas (la primera corrida dio 2: ver choque 12) | — |
| **Lo que vino de las rondas juntadas** (`m-ronda.py`): las 3 bienvenidas (Empezar y datos de ejemplo), la bienvenida de hoy intacta, onboarding completo, Armá tu plan, «¿Cuál me conviene?» idéntica a v7.57, `atras-arriba`, «Pagos de este mes», color de los botones | 24 de 24 | — |
| **WebKit** (`/opt/pw-browsers/webkit-2359`, `m-webkit.py`): Ajustes entera, Deudas y «Ya pagué» en las 4 versiones | Sin scroll horizontal **[corregido tras la revisión: a 390 sí; a 320 hay 11 px de scroll horizontal en todas las pantallas (la píldora «English» y el engranaje del encabezado terminan en 331), igual que en la v7.57]**; flechitas en 347 (Deudas: 332 y 347); `subgrid` y máscaras andan. Se miró la captura de Ajustes, Deudas y yp-2: todo cabe (la letra es más ancha y algunos rótulos bajan de renglón). Única línea de consola: «Origin null is not allowed…» al abrir por `file://` (sale igual con v7.57) | — |
| **Otras** | `:root`: 69 variables en v7.57 y 69 en la maqueta, iguales; ningún `(?<` (0 y 0); `app/` del repo sin cambios; la matemática no se tocó. Consola: sin errores en todas las corridas, salvo un `404` de la primera consulta de una bóveda nueva al activar el respaldo (el navegador lo cuenta como error; **sale igual con v7.57**, medido) | — |

## 6. Textos nuevos

Todos con clave `px_` en español y en inglés. De esta ronda hay **15**; los otros 116 vienen de J, K y L (tablas con el texto de hoy y el porqué de cada uno en `J/NOTAS.md §4`, `K/NOTAS.md §4` y `L/NOTAS.md §4`; abajo van los textos tal como están en la maqueta). Los marcadores `{x}` son los que el código rellena.

**De esta ronda (M):**

| Dónde | Clave | Español | Inglés |
|---|---|---|---|
| Ajustes, título de sección | `px_set_look` | Cómo se ve | How it looks |
| Ajustes, título de sección | `px_set_files` | Archivos | Files |
| Ajustes, título de sección | `px_set_tour` | El recorrido | The tour |
| Ajustes, respaldo encendido (puerta) | `px_sync_more` | Más opciones del respaldo | More backup options |
| Ya pagué, frase F1 (con intereses) | `px_pf1` | Pagaste {total}: {interes} de intereses y {baja} que bajan tu deuda. | You paid {total}: {interes} in interest and {baja} that lowers your debt. |
| Ya pagué, F1 (intereses y pólizas) | `px_pf1_ins` | Pagaste {total}: {interes} de intereses y pólizas y {baja} que bajan tu deuda. | You paid {total}: {interes} in interest and insurance and {baja} that lowers your debt. |
| Ya pagué, F1 (sin intereses) | `px_pf1_0` | Pagaste {total} y todo baja tu deuda. | You paid {total} and all of it lowers your debt. |
| Ya pagué, frase F2 | `px_pf2` | Los intereses se van al banco. Lo demás baja tu deuda y trae horas a casa. | Interest goes to the bank. The rest lowers your debt and brings hours home. |
| Ya pagué, frase F3 | `px_pf3` | Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa. | What you pay above the interest lowers your debt and brings hours home. |
| Ya pagué, frase F4 | `px_pf4` | Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí. | Your receipt shows how much was interest. That does not lower the debt; the rest does. |
| yp-3, fila que abre intereses y fecha | `px_yp_more` | Cambiar intereses o fecha | Change interest or date |
| yp-3, compra a cuotas (no hay intereses) | `px_yp_more_cuo` | Cambiar la fecha | Change the date |
| yp-3, resumen debajo de la fila | `px_yp_sum` | Intereses {interes} · {date} | Interest {interes} · {date} |
| yp-3, resumen con pólizas | `px_yp_sum_ins` | Intereses y pólizas {interes} · {date} | Interest and insurance {interes} · {date} |
| yp-3, resumen de una compra a cuotas | `px_yp_sum_cuo` | Fecha: {date} | Date: {date} |

Lo que **no** necesitó texto nuevo: las secciones «Tus datos», «Tu respaldo» y «Datos de ejemplo» usan `set_data`, `set_sync_door` y `set_demo_h`; las cajitas de «Sus datos» del gasto del año usan `yv_amount`, `yv_month`, `yv_repeat` y `yv_monthly`; el nombre de la deuda en «Ya pagué» es el que escribió la persona (con `esc()`). Claves de v7.57 que quedaron sin uso: `set_more` y `set_more_sub` (la puerta «Más» ya no existe; borrar claves es cosa de la app).

**De J (17), tal como están en la maqueta:**

| clave | español | inglés |
|---|---|---|
| `px_apr_note` | Supuse {rate} % al año. Si sabés tu tasa, tocá «Cambiar». | I assumed {rate}% a year. If you know your rate, tap "Change". |
| `px_dh_left` | *(vacío a propósito)* | *(vacío a propósito)* |
| `px_dh_row` | Bajó {principal} · intereses {cost} | Lowered {principal} · interest {cost} |
| `px_dh_row_extra` | Pago extra: todo a la deuda | Extra payment: all to the debt |
| `px_dh_row_ins` | Bajó {principal} · intereses y pólizas {cost} | Lowered {principal} · interest and insurance {cost} |
| `px_dv_eb` | *(vacío a propósito)* | *(vacío a propósito)* |
| `px_extra_tip` | Te sugiero {name}: terminás antes. | I suggest {name}: you finish sooner. |
| `px_f_due` | Día que toca pagar | Day the payment is due |
| `px_f_total` | Total pagado | Total paid |
| `px_pay_hint` | Están en tu comprobante. Solo el resto baja la deuda. | They're on your receipt. Only the rest lowers the debt. |
| `px_pay_hint_cuo` | Sin intereses: todo lo que pagás baja la deuda. | No interest: everything you pay lowers the debt. |
| `px_pay_preview` | Bajan **{principal}** de {name}: **{hours} h** a casa. | **{principal}** comes off {name}: **{hours} h** home. |
| `px_rem_hint` | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día que te pagan. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. |
| `px_sh_extra_sub` | Pago extra que ya hiciste. Guardar para lo básico también vale. | Extra payment you already made. Keeping it for essentials is fine too. |
| `px_sh_pay_sub` | Homecoming nunca mueve plata, solo anota. | Homecoming never moves money, it only records. |
| `px_wz_cuo_note` | **Anotala solo si no viene en el pago de tu tarjeta.** | **Add it only if it's not in your card payment.** |
| `px_wz_type_cuo_h` | Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo. | You pay the same each month until it ends. With interest, it's a Loan. |

**De K (29):**

| clave | español | inglés |
|---|---|---|
| `px_budget_freed` | Incluye {freed} de {name}, que ya está en cero. Bajarlo alarga el plan. | It includes {freed} from {name}, now at zero. Lowering it makes the plan longer. |
| `px_budget_freed_many` | Incluye {freed} de deudas que ya están en cero. Bajarlo alarga el plan. | It includes {freed} from debts now at zero. Lowering it makes the plan longer. |
| `px_budget_sub` | Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar? | Your payments add up to {mins} a month. How much more can you pay? |
| `px_budget_sub_one_card` | Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar? | Your minimum payment is {mins} a month. How much more can you pay? |
| `px_budget_sub_one_loan` | Tu cuota es {mins} al mes. ¿Cuánto más podés pagar? | Your installment is {mins} a month. How much more can you pay? |
| `px_demo_base_b` | La más pequeña es también la más cara. | The smallest is also the most expensive. |
| `px_demo_cards_b` | Una tarjeta al 36 % y un préstamo sin intereses: primero la más cara. | A card at 36% and an interest-free loan: most expensive first. |
| `px_demo_cuotas_b` | Una tarjeta al 36 % y cuatro compras a cuotas sin intereses. | A card at 36% and four interest-free installment purchases. |
| `px_demo_hint` | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan. Lo que cambiaste en el ejemplo se reemplaza. | You are looking at sample data. Pick another case to see how the plan changes. Whatever you changed in the sample is replaced. |
| `px_demo_hint_own` | Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo. Con «Restaurar un respaldo» volvés a lo tuyo. | Loading a sample replaces your data: first tap “Download backup”, below. With “Restore a backup” you get yours back. |
| `px_demo_house_b` | Con pólizas y un microcrédito al 51,5 %. | With insurance and a microloan at 51.5%. |
| `px_demo_small_b` | Cinco deudas pequeñas: la más pequeña primero da victorias rápidas. | Five small debts: smallest first gives quick wins. |
| `px_demo_split_b` | El orden cambia cuál cae primero. Miralo en «Revisar mi plan». | The order changes which one falls first. See it in “Review my plan”. |
| `px_demo_tight_b` | Apenas alcanza para los pagos. | It barely covers the payments. |
| `px_ess_b` | Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda. | Home, food, transport, bills, health, school and childcare. With that we know what you have left. |
| `px_ess_help` | Lo que ya está en Deudas, no lo sumés aquí. | Whatever is already in Debts, do not add it here. |
| `px_ess_help2` | Lo de vez en cuando va en los gastos del año. | Once-in-a-while costs go in your yearly costs. |
| `px_fl_empty` | Nada anotado todavía. | Nothing logged yet. |
| `px_fl_start_sub` | Antes de anotar | Before logging |
| `px_fund_use_sub` | Para eso está. | That is what it is for. |
| `px_prog_sub` | Solo cuenta lo que baja tu saldo, sin intereses ni pólizas. | Only what lowers your balance counts, not interest or insurance. |
| `px_sy_install` | En iPhone, agregá Homecoming a tu pantalla de inicio: en Safari, Compartir › Agregar a inicio. | On iPhone, add Homecoming to your Home Screen: in Safari, Share › Add to Home Screen. |
| `px_sy_na` | Necesita internet y abrir la app desde su dirección web. | It needs internet and opening the app from its web address. |
| `px_sy_off_hint` | Tus números se guardan cerrados en nuestro servidor; la llave solo la tienen tus teléfonos y nosotros no podemos abrirlos. Sirve si perdés el teléfono, usás dos o llevan las cuentas en pareja. | Your numbers are stored locked on our server; only your phones have the key and we cannot open them. It helps if you lose your phone, use two, or keep the accounts as a couple. |
| `px_way_of` | de {total} · {pct}% | of {total} · {pct}% |
| `px_way_paid` | Pagado | Paid |
| `px_yv_paid_once` | Pagado ✓ el {date}. Ya no hay que apartar. | Paid ✓ on {date}. Nothing more to set aside. |
| `px_yv_paid_year` | Pagado ✓ el {date}. Volvés a apartar desde {month}. | Paid ✓ on {date}. You start setting aside again from {month}. |
| `px_yv_start` | Si empezás hoy de cero: {amount} al mes hasta {month}. | If you start from zero today: {amount} a month until {month}. |

**De L (70; «¿Cuál me conviene?» ya no tiene la suya):**

| clave | español | inglés |
|---|---|---|
| `px_b2_a_l` | Para empezar | To start |
| `px_b2_a_n` | 3 preguntas | 3 questions |
| `px_b2_b_l` | Tarda | Takes |
| `px_b2_b_n` | 2 minutos | 2 minutes |
| `px_b2_c_l` | Cuenta | Account |
| `px_b2_c_n` | No hace falta | Not needed |
| `px_b2_d_l` | Tus datos | Your data |
| `px_b2_d_n` | En tu teléfono | On your phone |
| `px_b3_b` | Tres preguntas y lo sabés. | Three questions and you will know. |
| `px_b3_h` | ¿Cuántas horas de tu vida debés? | How many hours of your life do you owe? |
| `px_ob_h1hint` | Tarjetas, préstamos, todo junto. Aproximado sirve. | Cards, loans, everything together. A rough number works. |
| `px_ob_h2hint` | Todas juntas, en un mes normal. | All together, in a normal month. |
| `px_ob_h3hint` | Salario, pensión, alquileres o tu negocio. | Salary, pension, rent or your business. |
| `px_ob_h3note` | Quincena: sumá las dos. Si cambia, poné un mes flojo. | Paid every two weeks: add both. If it changes, use a slow month. |
| `px_ob_name_hint` | *(vacío a propósito)* | *(vacío a propósito)* |
| `px_ob_name_q` | ¿Cómo te llamo? | What should I call you? |
| `px_ob_q2` | ¿Cuánto pagás al mes a tus deudas? | How much do you pay toward your debts each month? |
| `px_ob_reveal_hint` | Empezamos con un solo total y una tasa de 20 % al año. Después lo separás en Deudas. | We start with one total and a 20% yearly rate. You can split it later in Debts. |
| `px_ob_reveal_worth` | Tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | Your balance is information, not your worth. Every payment brings hours back home. |
| `px_ob_reveal_worth_name` | {name}, tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | {name}, your balance is information, not your worth. Every payment brings hours back home. |
| `px_priv` | Sin cuenta. Tus datos se quedan en tu teléfono. | No account. Your data stays on your phone. |
| `px_rev_hour` | Tu hora de trabajo | Your hour of work |
| `px_sh_whatif_sub` | Nada se guarda. | Nothing is saved. |
| `px_wi_all` | Quedan pagadas todas tus deudas. | All your debts get paid off. |
| `px_wi_all_rest` | Los otros **{rest}** son tuyos: ponelos en tu ahorro. | The other **{rest}** is yours: put it in your savings. |
| `px_wi_cover` | Tu ahorro cubre | Your savings cover |
| `px_wi_cover_t` | Tu ahorro lo cubre entero. El plan no se mueve. | Your savings cover it all. The plan does not move. |
| `px_wi_extra_how` | Anotalo en Hoy, en «¿Te cayó plata extra?», una vez por deuda: {parts}. | Log it on Today, under “Did extra money come in?”, once per debt: {parts}. |
| `px_wi_goes` | Va a **{name}**. | It goes to **{name}**. |
| `px_wi_int` | Menos intereses | Less interest |
| `px_wi_job_sub` | lo básico y tus pagos | essentials and your payments |
| `px_wi_job_t` | Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options. |
| `px_wi_lasts` | Alcanzan para | Enough for |
| `px_wi_later` | Terminás después | You finish later |
| `px_wi_left` | Te quedan | You have left |
| `px_wi_more` | Más al mes | More a month |
| `px_wi_of_ess` | de lo básico | of essentials |
| `px_wi_paid1` | **{name}** queda pagada. | **{name}** gets paid off. |
| `px_wi_paidn` | Quedan pagadas **{names}**. | **{names}** get paid off. |
| `px_wi_plan` | Va al plan | Goes to the plan |
| `px_wi_rest` | Sale de tus pagos | Comes out of your payments |
| `px_wi_same` | El mes en que terminás todo no cambia. | The month you finish everything stays the same. |
| `px_wi_sooner` | Terminás antes | You finish sooner |
| `px_wi_spill` | Los otros **{rest}** van a **{next}**. | The other **{rest}** goes to **{next}**. |
| `px_wi_yours` | Para vos | For you |
| `px_wz0_b` | 4 pasos, unos 5 minutos. | 4 steps, about 5 minutes. |
| `px_wz0_need` | Tené a mano tu estado de cuenta. | Keep your statement at hand. |
| `px_wz0_safe` | Si salís antes, no se cambia nada. | If you leave early, nothing changes. |
| `px_wz1_sub` | Una por una. Redondeado sirve. | One at a time. Rounded is fine. |
| `px_wz2_b` | Va a una sola deuda a la vez y terminás antes. Si ahora no podés, poné 0. | It goes to one debt at a time, so you finish sooner. If you can't right now, enter 0. |
| `px_wz2_b_nz` | Va a una sola deuda a la vez y terminás antes. | It goes to one debt at a time, so you finish sooner. |
| `px_wz2_b_one` | Baja tu deuda más rápido. Si ahora no podés, poné 0. | It pays your debt down faster. If you can't right now, enter 0. |
| `px_wz2_b_one_nz` | Baja tu deuda más rápido. | It pays your debt down faster. |
| `px_wz2_counted` | al mes, ya está contado | a month, already counted |
| `px_wz2_h` | ¿Cuánto más podés pagar cada mes? | How much more can you pay each month? |
| `px_wz3_b` | Plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco; cero también vale. | Money kept for a surprise, so it does not turn into new debt. Start small; zero is fine too. |
| `px_wz4_why_aval` | Cobra más intereses ({apr} % al año). Ahorrás {amount} de intereses frente a empezar por la más pequeña. | It charges the most interest ({apr}% a year). You save {amount} in interest compared with starting with the smallest. |
| `px_wz4_why_aval_costs` | Cobra más intereses ({apr} % al año), pero empezar por la más pequeña te ahorraría {amount} de intereses. | It charges the most interest ({apr}% a year), but starting with the smallest would save you {amount} in interest. |
| `px_wz4_why_aval_tiny` | Cobra más intereses ({apr} % al año). Da casi igual por cuál empecés. | It charges the most interest ({apr}% a year). It hardly matters which one you start with. |
| `px_wz4_why_equal` | Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}. | It hardly matters which one you start with. It is the smallest: you see it at zero in {m}. |
| `px_wz4_why_first` | Es la más pequeña y la que cobra más intereses. | It is the smallest and the one that charges the most interest. |
| `px_wz4_why_snow` | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest, less than a week of your work. |
| `px_wz4_why_snow_cheaper` | Es la más pequeña y además te ahorra {amount} de intereses frente a la más cara. | It is the smallest and it also saves you {amount} in interest compared with the most expensive. |
| `px_wz4_why_snow_costs` | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest. |
| `px_wz5_change` | Todo se cambia después, en Deudas. | You can change all of this later in Debts. |
| `px_wz_bal_h` | Aparece como «saldo actual» o «saldo total». | It shows as “current balance” or “total balance”. |
| `px_wz_list_edit_h` | Tocá una para editarla. | Tap one to edit it. |
| `px_wz_min_card_h` | El mínimo que te piden este mes. | The minimum they ask this month. |
| `px_wz_min_loan_h` | Tu cuota de cada mes. | Your installment each month. |
| `px_wz_type_h` | Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses. | Card: minimum payment. Loan: fixed installment. Installment purchase: no interest. |

## 7. Lo que no se pudo

- **Revisión independiente (regla 12):** no pasó por el agente `revisor-entrega`. Esta ronda se hizo con un solo agente y sin subagentes, como se pidió. Las pruebas las escribí yo, lo que pesa menos que si las hubiera escrito otro; por eso cada una se vio fallar una vez (§5) y las rondas I, J y K ya traían las suyas revisadas.
- **«Cuánto va a cada deuda este mes» (Deudas, tarjeta «Tu plan»):** sus 3 flechitas terminan 15 px adentro (332 / 302 / 262 a 390 / 360 / 320) porque van dentro de una caja con borde y relleno propios. Ya estaban así en v7.57 y la pregunta de la ronda I (quitar el borde y el relleno o dejarlas) sigue sin respuesta; no lo toqué (pregunta 8). Es la única excepción a «347».
- **Cajitas sin bajar en Hoy:** 0 de 4 enteras en las tres pantallas (el pago y «Ya pagué» sí se ven enteros). Es lo que ya decían H2 e I.
- **Hojas sin dibujo:** siguen sin dibujo (lista en el punto 3 de §3).
- **Respaldo:** probado con `servidor/local.mjs` (la misma lógica de la función de Netlify, en memoria). No probado con Netlify real.
- **Pruebas del repo (`pruebas/`)** no se corrieron: tocan textos y marcado que cambian (Ajustes sin «Más», `hoytest`, `journey`, `nametest`, `v725test`, `v729test`, `v734test`, `v751/*`). Si esto pasa a `app/`, hay que actualizarlas.
- **Inglés:** las 15 frases nuevas y las 116 de J, K y L en inglés no las revisó una persona.
- **Código por limpiar al pasar a `app/`:** las tres funciones de `menos-texto` (choque 3); los helpers `kMT()`, `MT()` y `px()` con la clase siempre prendida son código que se podría reducir.
- **Skills (regla 11):** ninguno aplicaba (maquetas HTML en una copia, imágenes JPG con Pillow; no se publicó página, informe ni gráfico). No usé Artifact.
- **No hice:** commit, push, abrir ningún `.xlsx`, ni tocar el spec ni `app/`. Sin nombres de modelos en los archivos. Sin arte nuevo ni dibujado con código (el reloj de arena es el que ya estaba).

## 8. Preguntas para Wilmer

1. **Cajitas que no estaban en tu lista (punto 18) y quedaron:** las del camino («Pagado», «Semanas con pagos», «Pagos anotados») y las de «Tus horas», paso 2 y paso 3 de Armá tu plan. Reemplazan frases que el menos texto ya quitó («Tus pagos suman…», «Te quedan… para todo lo demás»). Si no las querés, vuelven las frases de hoy en esas pantallas. ¿Se quedan?
2. **Botones azules y albaricoque:** «Ya lo pagué» (gasto del año) y «Anotar el pago» quedan azules en la hoja de hoy, como pediste. En los tres rediseños de «Ya pagué» puse «Anotar el pago» en albaricoque porque es la misma acción. ¿Lo dejamos así solo en el rediseño que elijas, en todas las hojas de pago, o azul?
3. **«Ya pagué»:** ¿yp-1, yp-2, yp-3 o la de hoy (con la frase que elijas)? Yp-3 esconde los intereses detrás de «Cambiar intereses o fecha»: ¿probamos con 5 personas si lo cambian?
4. **Frases:** ¿F1, F2, F3 o F4 (o una mezcla)? F2 dice «banco»; un préstamo de cooperativa o de un familiar no lo es: ¿«a quien te prestó»? La hoja de hoy sigue con «Solo el resto baja la deuda» hasta que elijas.
5. **Barras:** quedaron en 14 (el álbum subió de 12 a 14). ¿Está bien o preferís 18?
6. **«‹ Atrás» arriba en el respaldo** (`atras-arriba`, de K): quedó apagado porque el encargo no lo dijo. ¿Lo prendemos?
7. **Ajustes, respaldo encendido:** dejé el estado, «Conectar otro teléfono» y una puerta «Más opciones del respaldo» para ver la clave, sacar teléfonos, apagar y borrar. ¿Preferís los 5 botones en la página?
8. **«Cuánto va a cada deuda este mes»:** ¿quitamos el borde y el relleno de esa caja para que sus flechitas terminen en 347?
9. **Hojas sin dibujo** (Ya pagué, editar una deuda, historial de pagos, cuánto pago al mes, ahorro, álbum): ¿alguna lleva un dibujo chico de los que ya existen? Va al research del arte.
10. **Reloj de arena en franja:** el recorte muestra la tapa, las patas y la parte de arriba del reloj; la base y la vela quedan debajo del velo. **[corregido tras la revisión: la vela no quedaba del todo debajo del velo: la punta de su llama asomaba como un «^» (156, 133 y 103 px de rastro a 390, 360 y 320, de día; 184, 152 y 121 de noche). Con el velo al 52 % el rastro da 0 en las seis combinaciones.]** Si preferís verlo entero, la tarjeta tiene que ser más alta (y baja todo lo de abajo). ¿Así?
11. **Pendientes de I, J, K y L que el encargo no resolvió** (siguen valiendo): I 1, 2 y 4 a 8 (`r_left`, «¿Cómo funciona…?» al final de Deudas, Tu plata sin lo básico, cajitas en Tu plata y Progreso, cajitas sin bajar, los 16 px bajo «Progreso», avisos que salieron de Hoy); J 1, 2, 4, 5, 6 y 7 (flechitas más grandes en las filas de las hojas, «Pagos de este mes» en dos líneas, «TU DEUDA» y el saldo quitados del historial, «(1–31)», «Cambiar» a 44 px de alto, una cajita en el recuadro de «Ya pagué»); K 1, 5, 6, 7, 8, 10 y 11 (camino en 3 o 4 cajitas, «‹ Atrás» arriba, ejemplos de lo básico, «No es un retroceso», el álbum, Ajustes a 320, cajitas en «Cuánto pago al mes»); L 1 a 6 y 8 a 13 (cuál bienvenida, el lema, «2 minutos», la privacidad, cajitas que no se tocan, las frases del paso 1 y del paso 4, la tasa supuesta, «Cambiar» del paso 5, la cajita del paso 2). Están en `I/`, `J/`, `K/` y `L/NOTAS.md`. Las que esta ronda resolvió con tus palabras (franja en las hojas, color de las cajitas, grosor de las barras, «Ya pagué» en pagos del mes) ya no cuentan.

## 9. No comprobado en iPhone ni en Safari de iOS

Todo se midió en Chromium, más las capturas de control del WebKit de Playwright para Linux, que no es Safari ni usa la letra del iPhone. **No comprobado en iPhone ni en Safari real:**
- la letra de San Francisco (más angosta; cambia dónde parten los rótulos, el nombre de la deuda en el monto grande y los títulos de las secciones de Ajustes);
- `grid-template-rows:subgrid` de las cajitas (Safari 16 o más; en iOS 15 las cajitas de una fila no igualarían su alto, y la fila de «Pagos de este mes» de J se desarmaría);
- `color-mix` del velo de las franjas (Safari 16.2) y las máscaras;
- `<details>` con el resumen como fila de yp-3 y la flechita que gira;
- el campo de 36 px del monto (el iPhone no debería acercar la pantalla con 16 px o más; no lo vi) y el foco que vuelve a la opción tocada de idioma, tema y moneda con VoiceOver;
- que la descarga del respaldo y del CSV, el selector de restaurar y el recorrido desde Ajustes se comporten igual instalada que en Safari;
- `navigator.standalone` para sacar los avisos del respaldo (se usó solo en las capturas);
- los valores de las áreas seguras (47 y 34 px son los de Apple, no medidos en un teléfono);
- el gesto de atrás y el toque con el dedo en las pastillas de «Pagos de este mes»;
- la estimación «2 minutos» y las 131 frases nuevas: no las vio ninguna persona;
- el visor de artefactos de la web (la maqueta no se publicó).

## 10. Revisión independiente (7 oct)

Informe completo: [`REVISION.md`](REVISION.md) (otro agente, con sus propios guiones; no cambió nada del repo). Veredicto: «no se entrega todavía»; faltaban dos cosas baratas (la llama de la vela y decirle a Wilmer que las frases dicen algo falso en algunos casos). Esta sección dice qué encontró, qué se arregló y qué queda como pregunta.

**Qué encontró** (de más a menos grave; el detalle y los números están en `REVISION.md`):
1. F1 «Pagaste {total} y todo baja tu deuda.» salía por defecto, con intereses en 0 y sin que nadie escribiera. NOTAS decía lo contrario.
2. F1 con un pago mayor que el saldo contaba lo que sobra como «intereses» («₡280,000 de intereses»).
3. F2, F3 y F4 son falsas en un préstamo con pólizas (el campo viene lleno); F2 dice «banco» y F4 «comprobante»; las cuatro son falsas en una tarjeta con comisión.
4. La punta de la llama de la vela asomaba como un «^» en la franja de Deudas (320, 360 y 390; día y noche; Chromium y WebKit).
5. «Tu plan» quedó 407 px más abajo en Deudas (de 458 a 865 a 390), debajo del carrusel.
6. NOTAS decía «WebKit: sin scroll horizontal»; a 320 hay 11 px (encabezado), igual que en la v7.57.
7. Flechitas que no terminan en 347: yp-3 en 374,3 (4 px más allá del borde de la hoja), «Cuánto va a cada deuda este mes» en 332, la dona en 367.
8. Los botones de moneda `$`, `£` y `€` miden 35,5 px de ancho (`₡` 38,3); NOTAS decía «botones ≥ 44, 0 fallas».
9. Cosas que no estaban en el encargo (cajitas del camino y de «Tus horas», la puerta «Más opciones del respaldo», `e3-xlong`, el nombre de la deuda arriba en «Ya pagué»): ya declaradas o razonables.
10. Regla 11 (skills): NOTAS decía «ninguno aplicaba» y el revisor no pudo verificarlo.
11. Las imágenes tienen la letra pequeña a 3 columnas (unos 4 a 5 pt al ancho de un iPhone, cálculo del revisor): se leen con zoom.

**Qué se arregló** (medidas con los guiones del revisor, en `scratchpad/rev-M/`, para que no las diseñe quien hace el arreglo; los míos están en `scratchpad/maq-M/guiones/f_*.py`):

| Hallazgo | Arreglo | Antes | Después |
|---|---|---|---|
| 4 · llama de la vela | `.e3-hero.e3-reloj .e3-art:after`: `transparent 42%,var(--hero) 57%` pasa a `…52%` (arreglo A del revisor; sin recurso nuevo) | Píxeles de rastro de la llama a 390 / 360 / 320: **156 / 133 / 103** de día, **184 / 152 / 121** de noche (`rev-M/llama.py`) | **0** en las seis combinaciones (desvío máximo 2 de 255). Contraste píxel por píxel (`rev-M/contraste.py`): rótulo 5,78 día y 7,26 noche; monto 11,10 y 10,84; «En 3 deudas.» 5,49 y 8,08; «Ver deuda por deuda» 5,78 y 7,26; **0 píxeles bajo 4,5**, igual que antes. El reloj se desvanece un poco antes (`m-deudas.jpg`) |
| 1 y 2 · F1 | F1 no muestra nada hasta que la persona toca (foco) o escribe en intereses (o en pólizas, si es préstamo), y tampoco si el pago es mayor que el saldo. Sin texto nuevo: antes de tocar, el lugar de la frase queda vacío. Solo cambia cuándo se muestra la frase; la matemática del pago no se tocó. La compra a cuotas sigue diciendo su frase («Sin intereses: todo lo que pagás baja la deuda.»: no hay campo de intereses y es verdad). F2, F3 y F4 no cambian | Con la versión anterior, `f_f1.py` marca **20 fallas** (10 por idioma): F1 al abrir en las 5 formas de probarla (`yp-1`, `yp-1 pf-1`, `yp-2 pf-1`, `yp-3 pf-1`, `pf-1`), al cambiar solo el total, con pago de ₡900,000 sobre un saldo de ₡620,000 (3 casos) y en el préstamo al abrir | **0 fallas** en español y en inglés; sin errores de consola. Anotar el pago deja el mismo estado que la v7.57 en los 7 casos de la revisión × 4 variantes: **28 comparaciones, 0 distintas** (`rev-M/yapague_mate.py`); el control (1 colón más de interés) sí marca diferencia |
| 7 · flechita de yp-3 | `.yp-more .chev`: caja cuadrada de 1 em, `margin-right:20px`, `text-align:right`, para que gire sin pasar de la línea | 390: cerrada **367**, abierta (girada) **374,3**; 320: 297 y 304,3 | **347 a 390, 317 a 360 y 277 a 320**, cerrada y abierta, tarjeta y préstamo, día y noche, español e inglés (24 de 24; `f_chev_yp3.py`). Sin scroll horizontal |
| Imágenes | Regeneradas con `f_imagenes.py` (reloj fijo 2026-10-05T15:00:00, `loadDemo('base')`, `S.name='Wilmer'`, recorrido y consejos vistos, `.toast{display:none}`, 2x): `m-deudas.jpg` (sin el «^»; panel nuevo «Después · página entera (390)» en dos partes, con dónde queda «Tu plan»: a los 865 px; la barra de pestañas, que es fija, se ocultó solo en esa captura), `m-noche.jpg`, `m-yapague-frases.jpg` («F1 con intereses en 0» pasa a «F1 al abrir (sin tocar intereses)», que sale vacía) y, porque la flechita de yp-3 cambió de lugar, `m-yapague-opciones.jpg` (no estaba en el encargo; sin ella quedaba una imagen vieja). Miradas una por una | `m-deudas.jpg` y `m-noche.jpg` mostraban el «^» | Sin «^»; consola sin errores |
| Parche | Rehecho contra `maq-v757/index.sinwebp.html` | md5 de la copia `55ffd6e5…` | `patch --dry-run` limpio, `patch` + `cmp` igual (md5 `8caaa269…`), también sobre la base con la línea WEBP; la línea WEBP tiene el mismo md5 (`196524d9…` con su salto de línea) en `maq-M` y en `maq-v757`; sin `(?<` |

Lo que no se tocó porque no se pidió: la matemática de «Ya pagué» (`confirm_pay`), `shWhy`, el diccionario (no hay claves nuevas ni cambiadas: se sigue en 985 y 985).

**Medido otra vez, solo en lo que se tocó** (Deudas y «Ya pagué» en sus cuatro variantes, tarjeta y préstamo; además F1 ya escrita; 320, 360 y 390; día y noche; español e inglés; `f_medidas.py`, que es el guion del revisor con dos escenas más; en el mismo corrido, la v7.57 como control):

| Medida | Resultado en M (102 casos por idioma: 17 pantallas, hojas y variantes × 320, 360 y 390 × día y noche) | La v7.57, de control |
|---|---|---|
| Scroll horizontal del documento, de la página o de la hoja; elemento fuera de pantalla | **0** en español y **0** en inglés. Incluye Deudas (carrusel y lista), Hoy, Tu plata, Progreso, Ajustes, «Ya pagué» de hoy, yp-1, yp-2 y yp-3 con tarjeta y con préstamo, yp-1 con los intereses ya escritos (la frase a la vista) y «Sus datos» del gasto del año. No contradice lo de WebKit a 320 (§5): son motores distintos; en Chromium el encabezado cabe, los 11 px son de WebKit | 0 |
| Letra de menos de 14 px | Solo lo que ya traía la v7.57: `¢` de 9,5 px, «1 SEMANA» / «1 WEEK», «No. 16», «homecoming» de Progreso. Nada nuevo en Deudas ni en «Ya pagué» | Los mismos |
| Botones de menos de 44 px | Solo los de moneda de Ajustes (`$`, `£`, `€`: 35,5 × 45,5; `₡`: 38,3 × 45,5). Nada en Deudas ni en «Ya pagué» (la flecha de yp-3 y su fila miden ≥ 44 de alto) | «Cambiar» de «Sus datos» del gasto del año, 74 × 25,6 (ya arreglado en M); los botones de moneda no estaban en este recorrido (están en la hoja «Más») |
| Consola | Sin errores, en los dos idiomas | — |
| Control (la medida tiene que poder fallar) | Con CSS roto a propósito a 320 (`f_control.py`): Deudas marca 120 px de scroll horizontal, 9 elementos fuera, 4 letras y 3 botones; «Ya pagué» marca 134 px de hoja desbordada, 1 letra y 1 botón. Los otros controles (contraste con el velo corrido, rastro de la llama con el velo viejo, F1 con la versión anterior, la comparación de la matemática con 1 colón más) están arriba | — |

**Qué queda como pregunta para Wilmer** (se suman a las de §8; las 1 a 11 de §8 siguen valiendo):
- **(a) «Tu plan».** En Deudas, «Tu plan» quedó 407 px más abajo, debajo del carrusel (de 458 a 865 a 390; imagen: `m-deudas.jpg`, panel «página entera»). Viene de E3, H2 e I; nunca se le preguntó. Wilmer aprobó el carrusel («que arranque en carrusel»), no que «Tu plan» baje. ¿Se queda debajo, o «Tu plan» va antes del carrusel?
- **(b) Las frases.** F2, F3 y F4 son falsas en un préstamo con pólizas, porque el campo de pólizas viene lleno: con pago ₡215,000 e intereses ₡88,000 bajan ₡109,000 y la frase dice que baja «lo demás» (₡127,000). F2 dice «banco», que no vale con una cooperativa ni con un familiar. F4 dice «comprobante»: Popular y BCR muestran el desglose en el estado de cuenta. Las cuatro son falsas en una tarjeta con comisión, porque la hoja solo pregunta «Pólizas y cargos» en préstamos. La síntesis del research recomienda no elegir ninguna hasta resolver las comisiones: `docs/investigacion/2026-10-07/bienvenida-arte/SINTESIS.md`, R1. Arreglar eso pide texto nuevo (por ejemplo «intereses, comisiones y cargos» en tarjeta), y eso es decisión de Wilmer. Con el arreglo de esta ronda F1 ya no dice nada falso por defecto, pero **tocar el campo de intereses sin escribir nada** (queda en 0) muestra «Pagaste ₡140,000 y todo baja tu deuda.» con el 0 a la vista: ¿alcanza «tocar», o la frase debería esperar a que la persona escriba?
- **(c) Las flechitas de las hojas.** Quedan sin un criterio común: «Pagos de este mes» e «Historial de pagos» en 347, yp-3 ahora en 347, la dona de «Debés en total» en 367 y «Cuánto va a cada deuda este mes» en 332 (esta última es la pregunta 8). ¿Todas en 347?
- **(d) Las monedas de 35,5 px de ancho.** `$`, `£` y `€` en Ajustes miden 35,5 × 45,5 px (`₡` 38,3). Menos de 44 de ancho; igual que en la hoja «Más» de la v7.57. ¿Se ensanchan a 44?
- **(e) Las barras del carrusel de Deudas** miden 4 px y no entraron en la comparación de 12, 14 y 18 px. ¿Se quedan en 4 o suben a 14 como las demás?

**Lo que no se pudo** (de esta ronda): no comprobado en iPhone ni en Safari de iOS (todo fue Chromium; el revisor usó además el WebKit de Linux, que no es Safari; yo no lo corrí esta ronda); no comprobado en el visor de claude.ai (no se publicó nada); las pruebas del repo (`pruebas/`) no se corrieron; el inglés no lo revisó una persona; el foco de `pInt` en iOS al tocar el campo (el arreglo de F1 depende de `focus`) no se vio en un teléfono. **Skills (regla 11):** esta ronda editó un HTML de maqueta, un parche, notas y cuatro JPG con Pillow; de la lista de skills de la sesión ninguno aplicaba (no se hizo página, informe ni gráfico para publicar) y no se cargó ninguno. **Revisión independiente (regla 12):** la hizo el revisor de `REVISION.md`; estos arreglos los midió con sus guiones quien los hizo (los míos solo para lo que él no tenía: F1 y la flechita de yp-3, cada uno visto fallar con la versión anterior) y **no pasaron por una segunda revisión**.
