# Prueba de humo en WebKit · punta 1ab6204 (comparada con Chromium)

No comprobado en: iPhone, Safari de iPhone, visor de claude.ai. Esto es WebKit 26.6 de Playwright en Linux (sin la letra de Apple: usa DejaVu donde el iPhone usa SF y Georgia). Nada se cambió en /home/user/Homecoming.

## Qué se corrió
- Copia de 1ab6204 en `nueva/` (y e6f8b37 en `vieja/` para ver si algo es nuevo). Servida con http.server en puertos al azar 20000–60000.
- `humo.py`: la misma pasada en WebKit 26.6 y Chromium 141 (`/opt/pw-browsers/chromium-1194`), reloj fijo 2026-10-05 10:00 (Costa Rica), es-CR, a 390×844 y 320×568, claro y oscuro (8 pasadas, 114 pasos cada una):
  bienvenida completa con nombre «Wilmer», recorrido de Hoy, Hoy, Deudas, Armá tu plan de punta a punta (tarjeta + compra a cuotas; paso 2 con 0 → «Usar» del 12.1; ahorro; camino; paso 5 con «Faltan de anotar»), Tu plata (lista «Tu mes», cada una de las 4 filas, «Lo básico» guardado), recibo desde Hoy, Progreso, Ajustes (cada fila, su hoja chica y volver), «Ya pagué», «Deshacer», recorrido completo otra vez desde Ajustes › Más, y los 7 datos de ejemplo (cada uno en las 4 pestañas) más «Ver un ejemplo» desde la bienvenida. Al final, recargar.
  En 390 claro el service worker quedó permitido (se activó en los dos motores); en las otras, bloqueado.
- `comparar.py`: textos, números/fechas, desbordes, cajas y píxeles paso por paso. Capturas lado a lado (WebKit | Chromium | dónde cambian los píxeles en rojo) en `lado/wk-ch-<ancho>-<tema>/`; cuatro elegidas en `capturas-clave/`. Datos en `comp/*.json` y `corridas/*/resultado.json`.
- `rtest.py` y `listatest.py` con WebKit: copia en `nueva/pruebas_wk/`; el único cambio es `p.chromium.launch(executable_path=CHROME)` → `p.webkit.launch()` (rtest.py línea 1163; lista6l/_comun.py línea 221). Aserciones sin tocar.

## Resultado corto
- **Consola y excepciones: cero errores en los dos motores**, en las 8 pasadas. Lo único que sale es un aviso «Service Worker registration blocked by Playwright», que pone Playwright cuando la prueba bloquea el service worker (también sale en Chromium; no es de la app). Sin pedidos fallidos, sin diálogos.
- **Números y fechas: idénticos** entre motores en todos los pasos («Hoy es lunes 5 de octubre», «del 30 de septiembre al 30 de octubre», ₡295,000, ₡9,833 por día, 399 h, etc.).
- Textos: iguales salvo el momento en que se tomó la captura de un aviso (detalle en H4).
- 12.1 «Usar» sale y funciona; el paso 5 dice «Faltan de anotar»; 4 filas tocables en «Tu mes»; el recibo abre; recargar vuelve igual. Igual en los dos motores.
- `rtest.py` en WebKit: 27 de 30 pasan; fallan r05, r19 y rc9, todas de ancho a 320 px. Con la letra de Chromium (Liberation) las tres pasan → es la letra, no el motor (H1, H2).
- `listatest.py` en WebKit: 30 de 32 pasan; fallan l22 y l32 («estables» con REPETIR=1). l32 pasa con Liberation → letra (H2). **l22 sigue fallando con Liberation y pasa en Chromium → diferencia real del motor** (H3).
- Base Chromium: l22 y l32 pasan; rtest en Chromium: ver la línea final de este informe.

## Hallazgos (reproducidos)

### H1 · A 320 px la barra de arriba empuja el botón de Ajustes fuera de la pantalla (página de 331 px de ancho) en WebKit/Linux
- Guion: `python3 sondamarca.py http://127.0.0.1:<p>/index.html` (o `humo.py webkit 320 568 light ...`): abrir con «Ver un ejemplo», mirar `.brand`, `.icons` y `scrollWidth` a 320.
- Sale (WebKit): «homecoming» en `--serif` bold mide 178,9 px; la marca 215 px; los íconos quedan en 235–331; `document.documentElement.scrollWidth` = 331 (333 en 7 pasos) → se puede deslizar a lo ancho y el engranaje queda cortado. En **todos** los pasos de las pasadas a 320 (114 de 114). Captura: `capturas-clave/320-claro-hoy.png`.
- Sale (Chromium): texto 131,8 px, íconos en 204–300, ancho 320.
- Debería: nada fuera de pantalla a 320 (regla de diseño de CLAUDE.md).
- Causa: la marca no se encoge (`.brand` flex sin `min-width:0`/`flex-shrink`) y `--serif` es `Georgia,'Iowan Old Style','Palatino Linotype',serif`; aquí no hay Georgia, WebKit cae a DejaVu Serif (muy ancha) y Chromium a Liberation Serif (métricas de Times). Con Liberation en WebKit (`fc/fonts.conf`) desaparece.
- Qué tan real es: **no comprobado en iPhone**. En iPhone la letra será Georgia de verdad, más ancha que Times y más angosta que DejaVu: el hueco disponible para el texto a 320 es ~148 px; Chromium usa 131,8. Es posible que en un teléfono de 320 px quede justo o se pase. **No es nuevo:** e6f8b37 da exactamente lo mismo (mismo CSS de la barra, mismas medidas).

### H2 · A 320 px (y 360 en inglés) el recibo y la fila del ahorro se aprietan con letras anchas
- Guion: `listatest.py` SOLO=l32 con WebKit; `rtest.py` r05 con WebKit. Captura `capturas-clave/320-oscuro-recibo.png`.
- Sale (WebKit/DejaVu): en «Hasta que te paguen» los rótulos quedan de una palabra por renglón («Te / llega / al / mes»), los «Cambiar» no quedan en columna y los montos se salen hasta 23 px (es) y 35 px (en); a 360 en inglés, 7,5 px. En r05 la fila «Apartá tu ahorro de emergencia» pasa de 3 a 4 renglones y «emergencia» se parte. r19/rc9 fallan por el mismo ancho de 331 de H1.
- Sale (Chromium, y WebKit con Liberation): pasa todo.
- Debería: lo que piden l32/r05 (montos dentro, «Cambiar» en columna, sin palabras partidas).
- Qué tan real es: depende de la letra; **no comprobado en iPhone**. Muestra que a 320 hay poco margen: una letra un poco más ancha ya lo rompe.

### H3 · En WebKit la rueda del ratón/trackpad no baja la página (l22 falla)
- Guion: `nueva/pruebas_wk/lista6l/sonda_l22.py` (mismo estado que l22, Deudas a 390×664) y la página mínima `sondarueda.py`.
- Sale (WebKit): `mouse.wheel(0,300)` deja `scrollY = 0` y la píldora «Más abajo» no se esconde. Con `window.scrollBy(0,300)` baja a 300 y la píldora se esconde; con PageDown baja a 531 y se esconde. En una página vacía la rueda baja 300; **con solo agregar `html,body{overscroll-behavior-y:none}` deja de bajar en WebKit (0) y en Chromium sigue bajando (300)**.
- Sale (Chromium): la rueda baja; l22 pasa.
- Debería: bajar con la rueda.
- Qué significa: la regla `html,body{overscroll-behavior-y:none}` de la app bloquea la rueda en WebKit de Linux. En iPhone se baja con el dedo, no con la rueda: **no comprobado en iPhone ni en Safari de Mac** (en Mac la rueda/trackpad sí importa; vale una prueba de 1 minuto en Safari de Mac). La lógica de la píldora está bien (con scrollBy y teclado se esconde). **No es nuevo:** la misma regla está en e6f8b37.
- La prueba l22 no se puede pasar en WebKit sin cambiar cómo baja (rueda → scrollBy o teclado); no la cambié.

### H4 · Diferencias de texto que son solo el momento de la captura (no son errores)
- «Logro nuevo: Tus gastos en orden», «Tu plan está listo.» y «¡Se llenó! Ganaste…» aparecen en la captura de un motor y no del otro; en Progreso de algunos ejemplos uno muestra las monedas «¢» saliendo y el otro ya no.
- `sondatarrito.py` (10 s, cada 250 ms, ejemplo «tight»): la secuencia es la misma en los dos motores (logro → «¡Se llenó!» → 16 monedas durante ~1,5 s → se van), con unos 250 ms de diferencia. No es un fallo.

### H5 · Diferencias de dibujo por la letra (no por el motor)
- Todos los pasos tienen cajas distintas (hasta 35 px de alto) y 12–60 % de píxeles distintos: WebKit usa DejaVu Sans/Serif y Chromium Liberation. Con eso cambia dónde queda el recorrido (p. ej. `capturas-clave/390-claro-recorrido-3.png`: la tarjeta del paso 3 va abajo en Chromium y arriba en WebKit, las dos válidas), los cortes de renglón y el alto de las tarjetas. A 390 no hay nada fuera de pantalla en ningún motor; tema oscuro sin diferencias propias del motor.

## Lo que no se pudo
- No hay Georgia ni SF en el contenedor; bajar una letra con métricas de Georgia no fue posible. H1/H2 quedan como riesgo a medir en un teléfono de 320 px.
- No se probó el gesto de deslizar del iPhone ni el teclado de iOS (Playwright WebKit de Linux no los tiene).
- `rtest.py` y `listatest.py` se adaptaron solo cambiando el lanzador; `iniciotest` y el resto de la suite no se corrieron con WebKit.

## Archivos
- `humo.py`, `comparar.py`, `sonda320.py`, `sondamarca.py`, `sondaletra.py`, `sondatarrito.py`, `sondarueda.py`, `nueva/pruebas_wk/lista6l/sonda_l22.py`
- `corridas/<motor>-<ancho>-<tema>/` (capturas y resultado.json), `comp/`, `lado/`, `capturas-clave/`
- `rtest_webkit.json`, `rtest_webkit_liberation.json`, `rtest_chromium.json`, `listatest_webkit.json`, `listatest_webkit_lib.json`, `listatest_chromium_l22l32.json`
- rtest.py en Chromium (base, misma copia): 30 de 30 pasan, «TODO PASA», código 0.
