# Revisión independiente · v7.83.1 · pruebas, textos, guía y spec (31 oct 2026)

Revisor: `revisor-entrega` (otro modelo que el autor), esfuerzo alto. Foco: las pruebas nuevas de `pruebas/v7831/`, las adaptadas, los textos, `app/guia.html` y que spec y código digan lo mismo en 6z.3–6z.10. La lógica de `app/index.html` la mira otro revisor.

Worktree revisado: `/tmp/claude-0/w7831` (rama `proto/v7831`, HEAD 354d96af, ya en `origin`). Base: 5d9c45b9 (v7.83). Copia congelada de la v7.83 usada como «vieja»: `/tmp/claude-0/s7831-base/app` (md5 de `index.html` y `guia.html` iguales a `git show 5d9c45b9:app/…`; `sw.js` dice `homecoming-v7.83`). Chromium 1243, sin WebKit. No toqué el worktree; mis copias y salidas están en `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/corridas/`.

Ojo con las medidas de tiempo: hoy la máquina estuvo cargada (carga 4–7 todo el rato; otro proceso corre pruebas). Lo digo donde importa.

## Veredicto

**Se puede entregar diciendo X**, con un arreglo antes de subir: `pruebas/v7831/ultimo_pago.py` en su modo (A) «tiempo real» falla a veces con la app nueva (3 de 4 corridas completas, 1–2 comprobaciones; y 2 de 2 intentos sueltos de `SOLO=440_dia`). Lo vi en los cuadros guardados: es la prueba la que atribuye mal la caja a cada cuadro, no la app (hallazgo 1). Por la regla del 21 oct (ESTADO 7b: «una prueba que falla una vez se arregla por la causa, sin aflojar el límite») no se puede decir «pasa con la nueva» hasta arreglarlo. Todo lo demás pasa con la nueva y falla con la vieja por el motivo correcto.

## Lo que corrí (resumen)

| Prueba | App nueva | App vieja (v7.83) | Falla por lo correcto |
|---|---|---|---|
| `v7831/consejo.py` | PASA, 102 comprobaciones, 0 errores | FALLA 38 de 102: solo las de la oración nueva, la frase vieja y «texto completo» en ES y EN, diccionario y pantalla; ningún control, `resto_no_cambia` pasa | sí |
| `v7831/logros_raya.py` | PASA, 60 | FALLA 12 de 60: `sin_raya_abajo_estilo` y `_pixeles` en 320/390/440, día y noche; raya de arriba y Ajustes pasan | sí |
| `v7831/cajita_ahorro.py` | PASA, 132 | FALLA 72 de 132: `progreso_activa`, `sin_hoja`, `tarjeta_*`, `la_pagina_bajo` en todas las combinaciones; controles pasan | sí |
| `v7831/candado_pantalla.py` | PASA, 120 | FALLA 36 de 120: `durante_scrollY_igual`, `durante_body_no_fijo`, rueda y dedo; «Ya pagué» (hoja de abajo) y «después» pasan con las dos | sí |
| `v7831/destello.py` | PASA, 32 (luz 229,67 día / 70,33 noche; peor = igual; 13–17 cuadros en A, 31 en B) | FALLA 4 de 32: `no_se_aclara` A y B, día (peor 255 contra tope 235,67) y noche (108 contra 76,33) | sí |
| `v7831/aviso_pago.py` | PASA, 17 (el aviso del pago dura 2600 ms; el logro sale a los 2783–2803 ms, después de irse) | FALLA 6 de 17: el aviso del pago dura 19–31 ms y el logro sale encima | sí |
| `v7831/ultimo_pago.py` | **inestable**: corrida 1 (con carga) FALLA 2 de 84; sola 1 PASA; sola 2 FALLA 1 de 84; ver hallazgo 1. Modo (B) siempre 0 | FALLA 15 de 84: franja y magenta en A y B, 390 y 440, día y noche (peor franja 6337–10014 px, magenta 3388–11313) | (B) sí; (A) no es confiable |
| `tui/u07.py` (adaptada) | PASA; la rama nueva de `fijo_en` sí se ejercitó (`mes_pantalla_completa: true`, `pos: static`, `htmlOverflow: hidden`, scrollY 250 = Y) | PASA (`pos: fixed`, top −250) | n/a (mide T4c) |
| `v764/q03.py`, `v764/q05.py` (adaptadas) | PASAN | FALLAN solo `ahorro_lleva_a_progreso` (q03: 390/375/320) y `lleva_a_progreso` + `la_tarjeta_dice_la_frase` (q05, 12) | sí |
| `v782/aviso_logro.py` (adaptada) | PASA | PASA (era de v7.82; solo cambió la espera) | n/a |
| `tui/u01–u18`, `v7662/k19-atras-consejos.py`, `paso3test.py` (todas las que miran el body fijo) | PASAN con la nueva (20 pruebas) | — | la adaptación del candado no rompe nada viejo |
| `v7662/k2-sin-masabajo.py`, `v770/t70-t01.py` (textos adaptados) | PASAN | — | — |
| `v7661test.py SOLO=T` | PASA | — | — |

Letra angosta (`FONTCONFIG_FILE=letra-angosta.conf`): **no corrí** ninguna con ella (las nuevas no miden medidas de letra, salvo las que miran píxeles; queda dicho).

## Hallazgos

### 1 · `pruebas/v7831/ultimo_pago.py`, modo (A) «tiempo real»: inestable con la app nueva — **arreglar antes de subir**
- **Dónde:** `pruebas/v7831/ultimo_pago.py:75-77` (`ATRAS, ADELANTE = 60, 20`), `:262-275` (a cada cuadro se le da «la caja más grande de los registros entre −60 y +20 ms»), `:252-256` (el retraso del screencast se mide con un solo cuadro).
- **Escenario:** `cd pruebas && APP_DIR=/tmp/claude-0/w7831/app python v7831/ultimo_pago.py`. Corrida 1 (máquina con carga 5–7): `ok_390_dia_tiempo_real_consejo_no_tapa_las_pestanas` (cuadro ms 195: 6807 px cambiados en la franja, 4274 en el consejo) y `ok_390_noche_tiempo_real_ya_pague_viejo_dentro_de_la_tarjeta` (ms 257: 2639 px magenta fuera, caja [20,180,370,443]). Corrida sola 1: PASA (84). Corrida sola 2: `ok_440_dia_tiempo_real_consejo_no_tapa_las_pestanas` (ms 157: 1309 px, 1296 en el consejo). `SOLO=440_dia` con `CUADROS=`: intento 1 falla el control `retraso_del_screencast_medido` (162 ms > 150); intento 2 falla `ya_pague_viejo_dentro_de_la_tarjeta` (ms 274: 2730 px magenta fuera de [20,180,420,456]).
- **Lo que vi en los cuadros guardados** (`corridas/cuadros_2/440_dia_tiempo_real_0176.png`, `_0250`, `_0274`, `_0297`, `_cajas.json`): en todos los cuadros de 42 a 323 ms la tarjeta de arriba ya muestra «Todo lo de este mes está pagado» y, debajo de ella, asoma la parte de abajo de la **imagen vieja** (el botón magenta y «Ver los 3 pagos del mes · 2 ya pagados») dentro de la caja que se va encogiendo (556 → 426). Eso es lo que el spec 6z.8 describe («la tarjeta se encoge y lo de abajo sube con ella»): la imagen nueva se pinta encima de la vieja y la vieja solo se ve por debajo, recortada por la caja. El problema es que la caja que la prueba le atribuye a cada cuadro va **atrasada respecto de lo pintado**: en el cuadro 176 se ve contenido viejo hasta y≈520 con caja registrada 456 (64 px de desfase), con «retraso del screencast» medido en 35 ms. Los registros por `requestAnimationFrame` y las marcas de tiempo del screencast no van al mismo paso cuando la máquina está cargada; la ventana de −60/+20 ms a veces no alcanza. El modo (B) (animaciones pausadas, caja y foto leídas en el mismo instante) dio 0 px fuera en las 4 corridas, y es el que de verdad mide el recorte.
- **El fallo de la franja** (consejo sobre las pestañas, 390_dia ms 195 y 440_dia ms 157): **no comprobado con cuadros guardados**. Pasó 2 veces en corridas completas con carga (una con tres lotes a la vez, otra con carga 4,2) y 0 de 8 en bucle `SOLO=390_dia CUADROS=…` (`corridas/franja_1..8`). Hipótesis (no es certeza): mismo desfase de reloj; en los dos casos la caja atribuida era la vieja entera (543 y 550: cuadros «tempranos»), o sea cuadros cuyo contenido es de antes o del arranque de la transición, cuando la hoja de «Ya pagué» todavía puede estar bajando sobre la franja. El modo (B) dio 0 px en la franja en las 4 corridas, en los 33 pasos de 0 a 640 ms, así que el consejo no se dibuja sobre las pestañas en ningún instante de la animación. Si al arreglar (A) vuelve a salir, hay que guardar ese cuadro antes de decir nada.
- **Por qué importa:** la regla del 21 oct (ESTADO 7b, `tourtest`): «una prueba que falla una vez se arregla por la causa (sin aflojar el límite)»; y CLAUDE.md: «Todas deben pasar… antes de proponer un commit». Tal como está, la suite queda en rojo intermitente en la versión que se va a subir, y la afirmación del docstring («Falla con la v7.83», «pasa con la nueva») no es reproducible para (A).
- **Qué haría:** no subir `MAXMAG`/`MAXPX` ni ensanchar la ventana a ojo. O (A) pasa a ser informativo (`info_*`) y la puerta queda en (B), o (A) lee la caja del propio cuadro (por ejemplo, una marca pintada en el borde de la tarjeta, como ya hace con el botón) en vez de atribuirla por reloj. El control del retraso (≤ 150 ms) también cae con carga: mismo tratamiento.

### 2 · `pruebas/v782/aviso_logro.py:30`: espera fija de 3,6 s en vez de esperar la condición — **después**
- La regla del 3 oct (ESTADO 7b, «q39 cayó con la máquina cargada»): «Esperar la condición (el código), no un tiempo». Con 6z.9 el aviso del logro sale ~2,8 s después del de guardar (en `aviso_pago.py` medí 2783–2803 ms desde el aviso del pago); el margen es ~0,8 s. Hoy pasó, pero es el patrón que ya falló. Mejor `wait_for_function` sobre `__t` con tope, y dejar la espera larga solo como tope.

### 3 · Pruebas viejas puestas al día en commits aparte y después del código — **después** (la rama ya está en `origin`; no reescribir, anotar en ESTADO 7b)
- 88ddfb73 (pruebas) va aparte de 02c65b7a (código 6z.3), mismo minuto; 3ae7d444 (aviso_logro) 1 h después de c0534829 (6z.9); 354d96af (tui, q03, q05) 2,5 h después de a619e7fc (6z.6) y 4ed4f81e (6z.7). Entre medio, `tui/u07`, `q03`, `q05` y `aviso_logro` estuvieron en rojo. Regla del 3, 19 y 20 oct: «la prueba se pone al día en el mismo commit». Spec antes que código sí se cumplió en los seis puntos (cada spec commit va antes de su código).

### 4 · Spec 6z.6 y código no dicen lo mismo sobre `lk-oculto` — **después** (corregir el spec)
- Spec: «le quita el scroll (`overflow:hidden` en `html` y `body`, clase `lk-oculto`)». Código (`app/index.html:155`): `html.lk-oculto{overflow:hidden}` **solo en `html`**, y el comentario del CSS explica por qué («el body mide 100 % del alto y con overflow:hidden recortaba la página y el scroll caía a 0»). La prueba `candado_pantalla.py` y `_tui.fijo_en` miran `html` (bien). Hay que poner la razón en el spec.

### 5 · Spec 6z.7 no dice los 8 px ni cómo se calcula — **después**
- dcd138d0 dejó «la tarjeta alta se busca por su lugar en la página (sin el transform de entrada), con 8 px de aire arriba» (`app/index.html:3812`, `scrollTo({top:Math.max(0,y-8)})`, con `offsetTop` encadenado); el spec 6z.7 solo dice «con el borde de arriba a la vista». Medido con la nueva a 320: borde de arriba a 7,7 px, tarjeta de 585 px (con ahorro) y 552 (sin), como dice el spec.

### 6 · Las siete pruebas nuevas no están listadas en ningún lado ni tienen corredor — **después**
- CLAUDE.md lista cómo correr cada prueba (la v7.83 agregó `v783test.py`, CLAUDE.md:123); las de `pruebas/v7831/` no aparecen y no hay `v7831test.py`. `docs/ESTADO.md` no existe en `proto/v7831` (la última en git es del 28 oct, v7.70.4). Regla de CLAUDE.md: «Actualizá ESTADO.md en cada hito». Y para la próxima subida, la regla del 28 oct (`comm -23` entre `ls pruebas/*test.py` y lo corrido) no cubre estas siete por no ser `*test.py`.

### 7 · 6z.4: la raya de abajo se fue, pero debajo sigue una línea (el borde de la tarjeta pegada) — **info para Wilmer**
- Con los datos de ejemplo, debajo de «Tus logros» va `#paysCard` («Historial de pagos») con separación 0 px (`logros_raya` lo anota en `info.siguiente_*`). Fotos: `corridas/logros_nueva_light.png` contra `logros_vieja_light.png` (y `_dark`): antes dos líneas (la raya y el borde de la tarjeta), ahora una (el borde redondeado de la tarjeta). Es lo que Wilmer pidió literal («que la línea abajo se quite»); si lo que quería era «sin líneas», hay que decidirlo (él mismo dijo «tal vez dejarlo sin líneas, creo que a ese punto da igual»). La prueba, con razón, no mira el borde de la tarjeta.

### 8 · Adaptaciones de pruebas viejas: no debilitan — **bien**
- `tui/_tui.py:190-200`: `fijo_en` acepta la forma «sin body fijo» **solo** si `#sheet.open.full` está puesto o la escena empezó con una pantalla completa (`pantalla=True`), y aun así exige `html overflow:hidden` **y** `scrollY ≈ y`. Con la vieja (body fijo) sigue por la rama de siempre. `suelto_en` quedó **más** estricta (también pide `html` sin `overflow:hidden`). u07 con la nueva pasó por la rama nueva (ver tabla) y no vacía. Las 18 `tui/u*`, `k19` y `paso3test` pasan con la nueva.
- `q03`/`q05`: cambian lo que el spec 6z.7 cambió (de «abre Entradas y salidas» a «lleva a Progreso con `#fundProg` a la vista»); fallan con la vieja solo en eso.
- `v766/_v766.py`, `v766/mutantes.py`, `v7661test.py`, `v770/t70-t01.py`, `v780/_textos780.py`, `k2-sin-masabajo.py`: cambian la oración por la de 6z.3; `k2` y `t70-t01` pasan con la nueva.

### 9 · Textos (6z.3 y paridad) — **bien**
- En el diccionario de la app nueva (leído en Chromium): `I18N.es` 1072 llaves, `I18N.en` 1072, ninguna solo en un idioma, ninguna vacía; ninguna llave con «está abajo» ni «further down». Las tres llaves (`ct_mn1_b`, `ct_mn1n_b`, `pp_ct_mn1_b`) terminan en «Tu ahorro de emergencia está en Progreso.» / «Your emergency savings are in Progress.» y el resto no cambió (consejo.py `resto_no_cambia` pasa con la vieja y con la nueva). No hay otra frase visible nueva ni cambiada en `index.html` (el diff solo toca esas tres llaves, CSS, el candado, `achToast`, la cajita y el acceso con `data-scroll`). El spec 6z.3 nombra `pp_ct_mn1_b`; 6p.6 y 6r.2 quedaron con la nota.

### 10 · `app/guia.html` (6z.10) — **bien, con tres cosas dichas**
- Visto en Chromium a 390×844 y 320×568 (`corridas/guia_390_full.png`, `guia_320_full.png`): sin desborde horizontal (scrollWidth = clientWidth), letra 21 px, 7 tarjetas, 214 palabras (el spec dice «unas 230»), enlace a `encuesta.html` (existe). `sw.js` sube el caché y trae `guia.html` en CORE: la guía nueva llega.
- Todo nombre de botón/pestaña que cita está literal en el diccionario ES de hoy: «Empezar» y «Ver con datos de ejemplo» (los dos botones de la bienvenida), «Armá tu plan» (en Hoy, `wz0_eb`), «Ya pagué» y «Anotar un pago extra» (en Hoy con datos de ejemplo), «¿Y si…?» (Deudas), «Instalar» (`inst_android`), «Más» (fila de Ajustes, `data-action=more`), «Descargar respaldo» y «Borrar todo y empezar de cero» (dentro de la hoja «Más», `shMore`), «Precio en colones: por definir» (`pp_off_price`), «Agregar a inicio» y «Abrir como app web» (`inst_s2`, `inst_s3`). Ajustes es el engranaje arriba a la derecha (x 326–370 de 390, y 12). La tarjeta del PRO dice «En la beta no se cobra nada» ✓.
- Lo que no es literal o depende: (a) «Android: en Hoy, tocá Instalar»: la tarjeta sale solo cuando llegó `beforeinstallprompt`, con plan terminado, sin datos de ejemplo y sin «Ahora no» en 30 días (`nudgeCard`); si no está, queda el menú ⋮, que la guía da como alternativa; (b) «Instalar app» del menú de Chrome y «Abrir como app web» de iOS: **no comprobado en teléfono** (el spec lo dice); (c) «Si salís antes de terminar, no se cambia nada»: cierto para los datos (`wizFinish` es el único que escribe el plan), pero el borrador se guarda (`wizPause`, `KEY+'.wizPausa'`) y se retoma al volver; la frase no lo dice y está bien así.

### 11 · Spec y código, 6z.3–6z.10 — **dicen lo mismo, salvo 4 y 5**
- 6z.3 ✓ (tres llaves; dos comentarios del CSS quitados; caché `homecoming-v7.83.1`). 6z.4 ✓ (`#stkCard.logros-row .door{border-bottom:0}`; la raya de arriba de `.doors` sigue; Ajustes sigue con la suya). 6z.5 ✓ (`::view-transition-new(vt-focus){animation:none}`; el destello medido en la vieja: 229,67 → 255 de día, 70,33 → 108 de noche, como dice el spec «116 a 177» en su medida). 6z.6: ver 4; «el candado elige el modo al cerrarse y no lo cambia hasta soltarse» ✓ (`LK.m` se fija en `lockSet(true)`). 6z.7 ✓ (`fundMini` con `data-tab="progress" data-scroll="fundProg"`; ver 5). 6z.8 ✓ (`.tabs{view-transition-name:vt-tabs}`; `::view-transition-group(vt-focus){overflow:clip}`; hay una sola `.tabs`). 6z.9 ✓ (`achToast` espera si `#toast.on`; `toast` dura 2600 ms). 6z.10 ✓.
- Riesgo que el spec nombra y yo no puedo medir: 6z.6 depende de que Safari use su foto; además, en iOS Safari `overflow:hidden` en `html` históricamente no frena el scroll por toque; aquí lo tapa todo una pantalla `position:fixed` con `overscroll-behavior:contain` (`.sheet`), así que no debería importar en iOS 16+. Supuesto, **no comprobado en iPhone**.

## Reglas de CLAUDE.md (punto 4 del rol)
- Spec antes que código: sí en los seis puntos. Un commit por cambio: sí, salvo lo dicho en 3. Caché nuevo: sí (`homecoming-v7.83.1`, y `v760b`, `v760test`, `q24` al día). Sin `(?<`: el diff no agrega regex. `esc()`: no entra texto del usuario nuevo. Paridad: ver 9. Matemática: no se toca. Skills: no aplican a una revisión de pruebas; no cargué ninguno. Datos privados: nada en el diff ni en las pruebas (reloj fijo y datos de ejemplo). Nombres de modelos en commits/pruebas: ninguno.

## Lo que no pude revisar
- iPhone/Safari: el gesto y la foto (6z.6), la transición de vistas (6z.5, 6z.8) y la guía en el teléfono. Solo Chromium 1243, sin WebKit.
- Letra angosta: no corrí con `FONTCONFIG_FILE`.
- La lógica de `index.html` más allá de lo que el spec pide (lo mira el otro revisor).
- El modo (A) de `destello.py` tiene el mismo tipo de atribución por reloj que `ultimo_pago` (A); hoy pasó 4 de 4 con carga, pero no lo sometí a bucle.

## Cómo llegué aquí
- Supuse que la copia congelada era la v7.83 y lo comprobé con md5 contra `git show 5d9c45b9`. Supuse que «falla con la vieja por el motivo correcto» = fallan solo las `ok_*` que el docstring nombra y ningún control; lo leí en cada JSON, no en el código de salida.
- Pesé más los cuadros guardados que las cifras: la decisión sobre ultimo_pago sale de ver `0176.png` y `0274.png` contra `_cajas.json`.
- Dudas: no puedo descartar del todo que en un iPhone la imagen vieja sí se salga de la caja (el recorte `overflow:clip` en Safari no lo medí); y la causa de la franja en 390_dia es la que digo en 1 solo si el bucle la reproduce con cuadros (ver ese punto).
- Sesgo posible: la máquina cargada me hace atribuir a la carga todo lo intermitente; por eso guardé cuadros antes de concluir.
