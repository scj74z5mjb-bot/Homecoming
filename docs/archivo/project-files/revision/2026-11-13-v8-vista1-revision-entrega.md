# Revisión de entrega · v8 vista previa 1 (regla 12)

Rama `claude/project-thread-lni42k`, commit `a9ba2cff`, contra la v7.114 (`b7c29897`). 13 nov 2026.
Solo informo: no edité, no hice commit ni push.

## Veredicto

**Se puede subir con estos arreglos**: el 1 (bloquea) y el 2, 3 y 4 («Arreglar antes»). Tal como está en `a9ba2cff`, no: el punto 1 se ve en Hoy, de día, apenas se paga todo lo del mes.

## Bloquea

**1. `v8/css/01-corredor.css:60` · letra oscura sobre la franja azul, de día, en tres estados. No se lee (1,9:1; la norma pide 4,5:1).**
La regla que pone la letra blanca es `#view .cr-heroe>p.body` (hijo directo). En estos tres casos el párrafo va dentro de `.fr-body`, o es `.focus-body`, y se queda con el color de la app (`app/index.html:620`, `color:var(--text)`, tinta `#252B3A`) sobre `#304DB5`:
- **Hoy, con todo lo del mes pagado** (`app/index.html:3420`): «₡520,000 en total. Nada más que hacer hasta tu día de pago, el 24.» Es el estado al que llega cada persona cada mes después de anotar sus pagos.
- **Tu plata, cuando no alcanza**: «Podés bajar el ahorro o lo de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.» Además sale **arriba** del número y del rótulo «No alcanza por» (no le llega el `order`).
- **Tu plata, sin lo básico anotado** (`app/index.html:3841`): «Anotá lo básico para ver cuánto te queda.» El rótulo «Lo que te queda» queda debajo del botón. Igual en inglés y con el PRO.
De noche se lee bien (la letra es papel). El título «Todo lo de este mes está pagado» y los números sí salen en blanco.
Cómo lo confirmé: **lo corrí**. Primero lo dijo la prueba del proyecto (`sinperdidas.cjs`, ruta «Tu plata › Lo básico › vacío + Guardar», 1,92:1). Después lo vi yo: en Hoy llegué por el camino real (ejemplo base, «Ya pagué» en las tres deudas), y revisé la franja en 9 estados × 4 pestañas, de día y de noche: solo salen estos tres. Capturas: `/tmp/claude-0/revision-v8/fotos/hoy-hecho-light.png`, `plata-pocoSalario.png`, `sinbasico-v8-light.png`.
Arreglo: que la regla de la línea 60 alcance también `.cr-heroe .fr-body p.body` y `.cr-heroe .focus-body` (color y `order`). Es una línea de CSS, pero cambia lo que se ve: va con captura para Wil.

## Arreglar antes

**2. `pruebas/v8/sinperdidas.cjs` no está en verde en `a9ba2cff`, y es la prueba que el spec pone de condición (6v8.5 punto 1).**
La corrí con el ejemplo base, a 390 de día, contra la v7.114: **21 de 39 hojas y pantallas sin pérdidas · 186 de 221 rutas · sale con código 1.** Las 35 rutas con pérdida, por causa:
- 11 · el dibujo de las hojas que suben. Aprobado (fila 15, está en 6v8.6), pero la prueba no lo tiene como permitido.
- 14 · textos con « · » que `13-partes-enteras.js` parte en dos pedazos (Ya pagué, Debés en total, historial, cargar un ejemplo). La prueba los lee como un texto perdido y dos nuevos. No se pierde nada (6v8.8, diferencia 9).
- 5 · Ajustes por grupos (fila 24): filas escondidas al entrar porque los grupos vienen cerrados, ya no salen «Más» ni «Ejemplos, archivos y recorrido», ni la llave. Aprobado en la fila 24, pero **no está en la lista cerrada 6v8.6**, que dice «todo lo demás vuelve a Wilmer».
- 3 · «Homecoming 7.114» contra «Homecoming 8.0-vista1» en «Contanos». Aprobado en 6v8.9.
- 1 · recorrido de Tu plata: las dos sombras de los lados quedan fuera de pantalla porque la franja va de borde a borde. Lo miré: el recorrido se ve y funciona. No es pérdida.
- 1 · la del punto 1. Esa sí es real.
El último cambio a la prueba fue por la fila 26 (`b44c7148`); no se puso al día con las filas 15 y 24, las partes ni el nombre. Con 34 avisos esperados encima, el único real no se veía.
Arreglo: poner al día lo permitido en la prueba y la lista 6v8.6 (lo de Ajustes lo tiene que ver Wil, es su lista), y correrla entera: yo solo corrí un estado, un ancho y de día. Faltan «vacío», los demás estados, 320 y de noche; 6 funciones de hoja no se alcanzaron en mi corrida (`shCuotas`, `shMove`, `shWhy`, `shDebt`, `shBudget`, `shWhatIf`).

**3. `pruebas/tourtest.py:506` · una prueba que ya no puede fallar por tres condiciones.**
Al adaptar la línea, el comentario `# v8 (6v8.4)…` quedó en medio de la expresión y se tragó
`and g['box'][0]>=q['big'][2]-1 and g['box'][1]<q['big'][3] and g['box'][3]>q['big'][1]`.
Desde ahí, `d_bien` ya no revisa que la etiqueta D esté a la derecha del número ni a su altura, en ningún ancho (tampoco a 375 ni 430, donde antes sí).
Cómo lo confirmé: lo leí en el diff y en el archivo, y lo comparé con `git show b7c29897:pruebas/tourtest.py`. Es el único caso (busqué el mismo patrón en todo el diff de pruebas).
Arreglo: pasar el comentario al final de la línea y correr `SOLO=formas python tourtest.py`. `etiquetadtest.py` sigue midiendo «al lado», así que el riesgo real es bajo, pero el «X de Y» de tourtest hoy dice más de lo que mide.

**4. Las 11 pruebas propias de la v8 (`pruebas/v8/*.cjs`) no están en la lista de CLAUDE.md ni las corre `correr_todas.py`.**
El spec 6v8.9 pide «todas las pruebas de CLAUDE.md con X de Y» antes de subir. Esa cuenta no incluye `sinperdidas`, `recorrido`, `atras`, `cifras`, `marca`, `partes`, `copiahoja`, `transparencia`, `espacio-yapague`, `anotar` ni `ajustes`, que son las que miden la capa nueva (6v8.5 puntos 1, 5 y 6). CLAUDE.md no menciona la v8 (0 apariciones de `v8/`, `armar_v8` o `6v8`). Por eso la suite puede salir entera en verde con el punto 1 adentro.
Cómo lo confirmé: leí `correr_todas.py` (la lista sale de las líneas `python …` de CLAUDE.md) y busqué en CLAUDE.md.
Arreglo: correrlas a mano en el commit que se sube y reportar su «X de Y» aparte. Yo corrí tres: `ANCHOS=390 node v8/anotar.cjs` → 64 de 64; `node v8/ajustes.cjs` → 28 casos, 0 fallas; `sinperdidas.cjs` → punto 2.
Ojo con `REANUDAR=1`: toma como hecha cualquier prueba que tenga su `.json` en la carpeta, sin mirar el commit. Si la suite arrancó antes de `a9ba2cff` (que cambió `sw.js`, `APP_V` y 7 pruebas), esos resultados son de otra versión. No pude ver cómo se corrió; lo dejo dicho.

## Después (no frenan la vista previa)

**5. El color de arriba no calza con el `theme-color` · mirar en el iPhone.**
De día la página empieza en índigo `#304DB5`, pero `<meta name="theme-color">` sigue en papel `#F6F1E7` (`applyTheme`, `app/index.html:5483`) y el fondo de `body` también es papel. En Ajustes de día arriba hay `#2A3040` y el meta sigue en papel. De noche: `#2F3C6E` contra `#202532`.
Qué puede verse: una franja crema sobre el encabezado índigo en Safari, y crema al jalar la página hacia abajo.
Cómo lo confirmé: medí el píxel de arriba y el meta en Chromium. **No lo vi en iPhone**: es una inferencia de cómo Safari pinta la barra de estado. Si Wil lo ve, el arreglo es chico pero es un cambio visual.

**6. `v8/js/08-arma-tu-plan.js:44` y `v8/js/07-bienvenida.js:44` · el resplandor se encoge con una hoja abierta.**
`brillo()` suma `scrollY`; con el candado de las hojas `scrollY` vale 0. En Armá tu plan a 320 px, con la página deslizada 90 px y una hoja abierta, `--cr-glow-h` pasó de 196 a 106 px: el título «Vamos paso a paso» quedó en letra blanca sobre crema, detrás del oscurecido. Al cerrar la hoja vuelve a 196.
Cómo lo confirmé: lo corrí (abrí la hoja con `openSheet` de la app, no con un botón del paso) y miré la captura. `01-corredor.js:49–54` ya lo resuelve midiendo contra `.app`. Lo halló el skill `code-review`.

**7. `v8/js/13-partes-enteras.js:9` · «cada parte entera» se pierde al escribir.**
En «Ya pagué», `#ypSum` («Intereses ₡18,600 · 13 de noviembre de 2026») sale en 2 partes al abrir; después de escribir un monto la app lo vuelve a pintar y queda en 0 partes, porque `data-pt` ya estaba puesto. Solo cambia dónde se parte el renglón (queda como en la 7.114). Ningún texto ni cifra cambia.
Cómo lo confirmé: lo corrí a 320 px. Lo halló el skill `code-review`.

**8. `v8/css/29-ajustes-grupos.css:20` · «Borrar todo y empezar de cero» no lleva el estilo de fila.**
La regla es `.aj-grupo>.aj-borrar`, pero el botón termina dentro de `.aj-cuerpo`. Medido a 390: 44 px de alto, relleno 6 px, peso 600; las demás filas, 52 px, 14 px y 500. El rojo y la raya sí están. Cumple los 44 px de toque y 4,64:1 de día.
Cómo lo confirmé: lo corrí y leí el CSS. Decide diseño si así se queda.

**9. `v8/css/05-vidrio-ayuda.css` · una regla con `:has()` junto a otras dos.**
`body:has(#sheet.open) .cr-ayuda, body.set-mode .cr-ayuda, body.onb-mode .cr-ayuda{visibility:hidden}`: en Safari anterior al 15.4 se cae la regla entera. El JS igual quita el «?» fuera de las pestañas, así que el efecto es chico. La app base ya usa `:has()` en 2 lugares; la capa v8, en 25. Solo lo leí.

**10. Limpieza.** `v8/css/01-corredor.css:26` todavía nombra `'Bricolage v8'` primero en `--cr-num` (lo tapa `32-cifras-pjs.css:4`, sin efecto a la vista). CSS sin uso: `.an-oculto` (`27-anotar.css:6`) y el círculo albaricoque de `31-anotar-barra.css:12`. Ganchos de prueba que viajan a la app: `window.AJ_ABIERTOS`, `window.__centro*`. Solo lo leí.

## Notas

- **Dos frases siguen mandando a un botón que ya no se ve en Hoy** (`wi_extra_how` y `plan_split_left`: «…en Hoy, en «Anotar un pago extra»…»). Está anotado en el spec como diferencia conocida (filas 23 y 26). Wil lo va a ver en ¿Y si…? y en Tu plan.
- **Con el PRO, la fila «Lo básico» de «Anotar» no abre hoja**: lleva a Tu plata y baja a la tarjeta del presupuesto. Es lo mismo que hace su botón en la 7.114 (`case 'ess'`, `app/index.html:5535`). Lo corrí.
- **Pruebas neutralizadas por un cambio aprobado** (ya no pueden fallar en esa parte, y está bien que así sea, pero cuentan menos): `v7661test.py:216` (grupo I: devuelve `before:'none'`, `textoIzq:0`, `margen:0` fijos cuando el «?» está en la barra; solo queda medir el texto), `rtest.py:935` (r16 pasa con solo existir el consejo). Las 12 pruebas que ahora tocan «Anotar un pago extra» o «Anotar a mano» con un clic de JS ya no prueban el camino del usuario; ese camino solo lo mide `v8/anotar.cjs` con el ejemplo base. Yo lo corrí en 13 estados (abajo).
- **Más laxas, con razón escrita**: `etiquetadtest.py:38` y `tourtest.py:469` aceptan la etiqueta al lado a 320 (6l J: «a la derecha si cabe»); `margenestest.py:63` compara márgenes por ancho (6v8.8); `lista6l/l32.py:69` espera `0px`; `primerusotest.py:90` baja la nota a 13 px (6v8.8 diferencia 4); `syncfix.py:337` y `v764/q24.py:94` aceptan `homecoming-v` en vez de `homecoming-v7.`.
- `background-attachment:fixed` en el fondo de Ajustes: Safari de iPhone lo trata como fondo que se desliza. No debería romper nada; el brillo se va con la página. No comprobado en iPhone.

## Lo que revisé y está bien

1. **Reglas de CLAUDE.md en la capa v8.** `esc()` en lo que pinta `11-anotar.js` (probé un nombre de deuda con `<img onerror>` y `<b>`: sale como texto, no corre). Sin `(?<` (además `armar_v8.py` lo rechaza). Textos nuevos en ES y EN con paridad: `an_door`, `an_h`, `an_yearly`, `an_hand`, `aj_num`, `aj_app`, `aj_help`, `set_demo_hint_own`. Ninguna frase literal en el JS ni en `content:` del CSS. Leído y corrido.
2. **Matemática.** `app/index.html` solo cambia en la etiqueta `<html>`, `APP_V` y los dos bloques entre marcas. La capa no escribe en `S` ni en `localStorage` (busqué `save(`, `localStorage`, `S.x=`: nada). Lo que envuelve (`render`, `scrCopy`, `shMore`, `TIPS.savings`, `PANT`) no calcula montos, horas ni fechas. `armar_v8.py --comprobar` dice que está al día. Leído.
3. **Filas 23 a 27.** Barra con cinco lugares; «Anotar» sin `data-action`, nunca elegido; la pestaña elegida sigue en píldora (999 px): el radio de 12 px no se construyó. Hoja con los nombres de la fila 26 y línea chica solo en «Ya pagué». Ajustes: cuatro grupos en orden, solo «Tus números» abierto al entrar, lo abierto se mantiene al cambiar idioma y tema, sin la llave, «Datos de ejemplo» con solo su frase, los 7 ejemplos y «Atrás». `set_demo_hint_own` cambia solo «más abajo» por «en Ajustes» (y «below» por «in Settings»). Bricolage ya no va embebida. Corrido.
4. **Robustez.** Cada fila de «Anotar» abre lo suyo en 13 estados: los 7 ejemplos, sin deudas, sin deudas ni lo básico, sin lo básico, PRO, PRO sin deudas, sin salario y todas pagadas; también con una sola deuda, un solo gasto del año, doble toque, y con movimiento y dedo. Sin errores de consola. En reposo hay 0 mutaciones en 2 s en las cuatro pestañas (no hay bucle); una pasada de la capa tarda de 0,05 a 1 ms. Con el recorrido corriendo, la capa tapa «Anotar» y un toque no hace nada. Con una hoja abierta la barra queda inerte; en Ajustes, bienvenida y Armá tu plan la barra no sale. El foco después de «Cambiar» en la hoja de una deuda y de un gasto del año es el mismo que en la 7.114.
5. **Lo escondido.** `[data-action=extra]` y `[data-action=pf-hand]`: `display:none`, `aria-hidden="true"`, `tabindex=-1`. Con Tab en Hoy no se pasa por ellos. «Anotar» abre con Intro, Escape cierra y el foco vuelve al botón. Contraste de la barra, la hoja y Ajustes entre 4,64:1 y 15:1; todo de 44 px o más. Corrido. (La franja azul es aparte: punto 1.)
6. **Nombre.** `sw.js` dice `homecoming-v8.0-vista1` y `APP_V='8.0-vista1'`; `APP_V` solo se usa en la línea técnica de «Contanos». Nada más muestra «7.114» (index, guía, encuesta, manifiesto). Leído.

## Lo que corrí

Guiones propios en `/tmp/claude-0/revision-v8/` (Chromium 1243, Playwright): `filas.cjs`, `bordes.cjs`, `mov.cjs`, `ajustes.cjs`, `ayuda.cjs`, `foco.cjs`, `costo.cjs`, `color.cjs`, `costura.cjs`, `skill.cjs`, `a11y.cjs`, `borrar.cjs`, `carrera.cjs`, y para el punto 1: `sinbasico.cjs`, `heroe.cjs`, `hecho.cjs`, `negativo.cjs`, `tourplata.cjs`. Del proyecto: `v8/anotar.cjs` (390) y `v8/ajustes.cjs`.
`V7=<index de la v7.114> ESTADOS=base CONF=390-light node v8/sinperdidas.cjs`: 21 de 39, 186 de 221 rutas, código 1 (punto 2). El detalle quedó en `/tmp/claude-0/revision-v8/sinperdidas.json`.
No corrí la suite completa (la corre otro proceso) ni `tourtest`, `recorrido.cjs`, `atras.cjs`, `cifras.cjs`, `marca.cjs`, `partes.cjs`.

## Skills

Usé `code-review` (nivel bajo, sobre `v8/js`): dio tres hallazgos; corrí dos y los confirmé (puntos 6 y 7); el tercero (`02-ayuda.js:24`, falla si no existe `#view`) no puede pasar en la app y lo dejé fuera. Usé `design:accessibility-review` como lista para «Lo escondido» y para el punto 1 (contraste, teclado, toque, nombre y rol); dejé fuera el lector de pantalla real y el zoom al 200 %. No aplicaban: los de seguridad de servidor, marketing, Figma y documentos.

## Cómo llegué aquí

- **Qué supuse.** Que la suite completa la corre y la lee otro; yo me concentré en lo que esa suite no mide: la capa v8 en estados que `anotar.cjs` no toca y las pruebas adaptadas.
- **Qué pesé más.** Que nada se pierda ni cambie de número (el código de la app no cambió fuera de las marcas), y que una prueba adaptada no quede incapaz de fallar.
- **Dónde tengo dudas.** Todo lo de iPhone: no hay Safari ni la letra de Apple aquí. El punto 5 es una inferencia. Medí con Chromium, casi todo con «reducir movimiento» y a 390 y 320 px. No revisé línea por línea el CSS de bienvenida, Armá tu plan y hojas con campos (filas 16, 18 y 22): confié en sus pruebas.
- **Sesgos.** Miré más «Anotar» y Ajustes porque el encargo los nombraba; puede haber fallas en familias que miré menos. Prueba de eso: el punto 1 no lo hallé yo mirando; lo dijo `sinperdidas.cjs` cuando la corrí al final, y de ahí lo confirmé y hallé los otros dos estados. Sin esa corrida este informe habría dicho «no hallé nada que bloquee». Un hallazgo mío del camino (el aviso «Logro nuevo» encima de la hoja) resultó ser del reloj fijo de mi guion, no de la app; lo descarté.
