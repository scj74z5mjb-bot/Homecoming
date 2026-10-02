# El recorrido que se corre al bajar: diagnóstico, cómo lo hacen otros y propuesta (spec 6l G)

Fecha: 2026-10-01. Código leído: worktree `union` (rama `proto/union`, HEAD `e1bc9ed`). Lo que grabó Wilmer es el artefacto armado desde `2d409ae` (`pub/REF`); verifiqué que `tourGeo`…`tourFit`, el CSS del recorrido y `TIPS` son idénticos en las dos (solo cambian los números de línea en +20). Las líneas que cito son de `e1bc9ed`.
Laboratorio (todo en el scratchpad, nada en el repo): `proto/tour/lab/` — `scroll.py` + `rec.js` (medición cuadro por cuadro), `poc.js` / `poc_nolock.js` (prueba de concepto), `plan.py`, `fit.py`, `taps.py`, resultados en `lab/out/*.json` y capturas en `lab/out/*.png`. Código de las librerías clonado en `proto/tour/src/`.

---

## 0. Resumen

1. Hay **dos causas que se suman**, y la segunda no es de Safari: (a) el marco (`#tourHole`), la capa (`#tourB0–3`) y la tarjeta (`#tour`) son `position:fixed` y se recolocan con JavaScript en cada evento `scroll` (línea 1775); en el iPhone el desplazamiento corre en otro hilo y el evento llega tarde, así que el contenido se mueve y el marco se queda; (b) el marco tiene `transition:left .3s,top .3s,width .3s,height .3s` (línea 149), así que **aunque el evento llegue a tiempo**, el marco persigue al contenido con 300 ms de atraso. Medido en Chromium con desplazamiento táctil real: hasta **69 px** de desfase en ~47 % de los cuadros con el código actual; **0 px** solo con quitar la transición.
2. Con eventos atrasados como en iOS (emulado: cada 150 ms) el desfase sube a **83–88 px** y la tarjeta queda encima de lo iluminado en 44–57 cuadros; sin eventos, el marco se queda donde estaba (**370–374 px**, todo lo que se bajó).
3. Además, cada evento vuelve a decidir dónde va la tarjeta y recorta el marco a la pantalla (líneas 1734–1738): cuando lo iluminado sale, el marco se esconde **y con él se va todo el oscurecido** (la sombra de 9999 px es del marco): cuadros b#61–b#69 del video, página clara con la tarjeta arriba tapando.
4. «Tu plan» ilumina solo el monto porque el selector es `#planCard .big` (línea 1710). Pero la tarjeta `#planCard` entera mide **1310 px** a 440 (1573 a 320) y la pantalla del iframe 751 px: **no cabe entera con la tarjeta del recorrido en ningún teléfono**. Lo honesto es iluminarla desde arriba con los bordes que siguen debajo de la tarjeta del recorrido.
5. **Técnica elegida: «quieto y pegado».** Marco, capa y tarjeta van **en el documento** (`position:absolute`, coordenadas de la página, como Intro.js y la tarjeta de Shepherd) y **el paso abierto no deja bajar la página con un dedo** (`touchmove` con `preventDefault` solo mientras el recorrido está abierto, como Shepherd; dos dedos sí, para el zoom). Sin escuchar `scroll`. Medido en la prueba de concepto: **0 px** de desfase en los tres casos (normal, eventos tarde, sin eventos) y la página no se mueve; tocar lo iluminado y la capa sigue funcionando.
6. Las cinco formas de destacar el monto: A subrayado que se dibuja, B resaltador, C crece y vuelve, D etiqueta con flecha, y **E: el monto rueda en carretes** (la animación que la app ya usa para números). D es la más cara: texto nuevo ES/EN y a 320–390 no cabe al lado del monto.

---

## 1. Diagnóstico

### 1.1 Dónde corre lo que grabó Wilmer

- iPhone 17 Pro Max (440 pt de ancho), modo oscuro, app de Claude → visor de artefactos → página `index.html` con la barra «Prototipo» → **`<iframe src="app.html">`** con la app. O sea, la app está **dentro de un iframe dentro de un WKWebView**. Los cuadros (330×717, escala 0,75) dan un iframe de ~440×750 CSS px; en el laboratorio usé 440×800 con la misma envoltura (iframe de 751 px).
- En iOS, desde iOS 13 los iframes se desplazan solos con desplazamiento acelerado (WebKit, fuente 2): el desplazamiento lo hace el proceso de la interfaz, no el hilo de JavaScript. Los elementos `position:fixed` del iframe los mantiene quietos ese mismo sistema; lo que se mueve con JavaScript llega después.
- No hay barra de direcciones dentro del iframe (en el visor de Claude); `visualViewport` no participa en el video (no hay zoom ni teclado). Sí aparece el **rebote** arriba (b#5–b#17: la casa «homecoming» baja y queda un hueco arriba) aunque la app tiene `html,body{overscroll-behavior-y:none}` (línea 308): dentro de este iframe el rebote igual pasa. No sé si es WebKit en subframes o el WKWebView de Claude; queda como duda (sección 5).

### 1.2 Síntoma por síntoma

| Síntoma en el video | Cuadros | Causa en el código |
|---|---|---|
| El marco se queda atrás mientras el contenido pasa por debajo; después se desliza o salta a su lugar | a#21–a#24 (el marco de «Tu deuda, en horas» queda en el mismo sitio y por dentro pasan «Ver los 3 pagos del mes» y «¿Te cayó plata extra?»), a#37–a#45, b#43–b#50 | (1) `position:fixed` en `.tour-hole` (149), `.tour` (150) y `.tour-block` (154) + `addEventListener('scroll',…tourPlace)` (1775): en iOS el contenido ya se movió cuando corre `tourPlace`. (2) `transition:left .3s,top .3s,width .3s,height .3s` (149): cada recolocación se anima 300 ms, así que el marco persigue aunque el evento llegue a tiempo (medido abajo). |
| El marco termina alrededor de otra cosa | a#22 («Ver los 3 pagos del mes»), a#37 («Horas a casa», solo esa fila), b#58 («Tus pagos»), b#70 («Todo lo que estás pagando») | Lo mismo, más el recorte a la pantalla: `y0=Math.max(r.top-P,0)`, `y1=Math.min(r.bottom+P,innerHeight-tbh)` y el recorte contra la tarjeta (1736): cuando lo iluminado está en el borde, el marco se encoge a la tajada visible, y con el atraso queda alrededor de lo que ahora está ahí. |
| La tarjeta del recorrido tapa lo que explica | a#25–a#36, a#62–a#72, b#61–b#69 | Cada evento vuelve a decidir arriba/abajo y la aprieta contra los bordes: `ct=…:bot0-ch` y `ct=Math.max(Math.min(top0,bot0-ch),Math.min(ct,bot0-ch))` (1734–1735). Si lo iluminado se va de la pantalla, la tarjeta queda pegada arriba o abajo encima de otra cosa. |
| Todo se aclara y la tarjeta queda sola arriba | b#61–b#69 (se ve «Cuál va primero», «Cuánto va a cada deuda» sin oscurecer) | `open=y1-y0>=8` (1737) y `h.hidden=!open` (1738): con lo iluminado fuera, el marco se esconde y el oscurecido es su `box-shadow` de 9999 px, así que desaparece todo el oscurecido; `tourBlock(0,0,0,0)` deja un bloque transparente que tapa toda la pantalla. |
| Al soltar vuelve de golpe | a#43–a#45 (el marco salta otra vez a «Tu deuda…»), b#7–b#17 (rebote arriba con la tarjeta y el marco quietos) | El último evento `scroll` llega al terminar la inercia/rebote y `tourPlace` coloca todo de una vez (y la transición de 300 ms lo hace deslizar). Los `setTimeout(tourPlace,120)` y `(…,420)` de `tourStep` (1763) vuelven a mover al rato. |
| «Tu plan» ilumina solo «₡520,000» y la tarjeta tapa el resto del plan | b#31–b#42 | `TIPS.debts` usa `sel:'#planCard .big'` (1710). Debajo del monto la tarjeta del recorrido (241 px) cabe, así que va justo debajo y tapa «al mes, a tus deudas», «Tus pagos», «Lo de más», etc. |
| (nuevo) El texto promete algo que la tarjeta no dice | — | `ct_debts1_b`: «Cuánto pagás al mes **y el mes en que terminás**, si seguís así.» Revisé el texto entero de `#planCard` con el ejemplo: **no hay ningún mes de fin** (solo «Queda en cero en unos 5 meses» para la primera deuda). Es una decisión de texto de Wilmer (regla 7, ES/EN), no de este arreglo. |
| (menor) El aviso «Logro nuevo: Tu plan armado» queda debajo del oscurecido | b#19–b#31 | `endTour` suelta los avisos guardados (1769) y 700 ms después `tipsMaybe` (1774) abre los consejos de Deudas; `startTour` lo vuelve a guardar, pero se alcanza a ver desvaneciéndose bajo la capa. |

Lo que funcionó bien, y confirma el diagnóstico: el paso «Tu plan está en Deudas» (b#11–b#17) ilumina la pestaña, que es `position:fixed`; el marco fijo **no se corre** aunque la página rebote, porque los dos son fijos. El problema es solo con lo que está dentro del contenido que se desplaza.

### 1.3 Medición en Chromium (laboratorio)

Montaje: la misma envoltura del artefacto (barra + iframe), 440×800, `is_mobile`, toque real con CDP `Input.dispatchTouchEvent` (dedo que arrastra 350 px y suelta con velocidad: Chromium sigue con inercia), y vuelta en sentido contrario. `rec.js` guarda en cada `requestAnimationFrame` dónde están lo iluminado, el marco y la tarjeta. «Corrido» = borde del marco a más de 2 px de donde debe estar. Tres casos: *normal* (eventos cada cuadro), *lento* (los eventos `scroll` llegan cada 150 ms, como Safari bajo carga) y *sin eventos* (peor caso).

| Código | Caso | Cuadros con el marco corrido | Peor desfase | Cuadros con la tarjeta encima |
|---|---|---|---|---|
| Actual | normal (Hoy 1, Hoy 2, Deudas 1) | 168/354, 164/349, 165/349 | **68–69 px** | 24, 0, 0 |
| Actual sin la transición de 0,3 s | normal | 0 | 0 px | 17, 0, 0 |
| Actual | lento | 164–168 | **83–88 px** | 57, 44, 46 |
| Actual | sin eventos | 174 | **370–374 px** | 169, 80, 75 |
| Prueba de concepto: en el documento, sin bloqueo | los tres | 0 | **0 px** | 16–17 en Hoy 1 *solo* cuando el `scroll` vuelve a decidir el lado; 0 sin eventos |
| Prueba de concepto: en el documento **y** quieto | los tres | 0 | **0 px** | 0 (la página no se movió: 0→0 y 804→804) |

Lecturas:
- La transición de 300 ms sola explica el «se queda atrás y se desliza» **también en Chromium**; el atraso de iOS lo empeora.
- Con todo en el documento, el marco no depende de ningún evento: queda pegado aunque el `scroll` no llegue nunca.
- Si se vuelve a decidir arriba/abajo mientras la página se mueve, la tarjeta puede quedar encima (las 16–17 de la fila sin bloqueo). Regla: **el lado de la tarjeta se decide una vez por paso** (y al cambiar el tamaño de la pantalla o del contenido), nunca por desplazamiento.
- `taps.py` con la prueba de concepto: tocar la capa oscura mueve la tarjeta y el recorrido sigue; tocar lo iluminado («Ya pagué») abre la hoja y al cerrarla el recorrido sigue en el paso siguiente (paso 3); al terminar, la página se vuelve a bajar normal (el bloqueo se quita). Sin errores de consola.

Límite de esta medición: `requestAnimationFrame` lee lo que sabe el hilo principal. El atraso real de iOS (el hilo de desplazamiento va adelante) no se ve en Chromium; los casos *lento* y *sin eventos* son la mejor imitación. La prueba final es en el iPhone (sección 4.9).

---

## 2. Cómo lo resuelven otros

| | Desplazamiento | Marco | Tarjeta | Cómo evita el salto | Animación | Lo iluminado más alto que la pantalla |
|---|---|---|---|---|---|---|
| **driver.js** (código, 2026-07) | Deja desplazar por defecto; `allowScroll:false` pone `overflow:hidden` en `body` | SVG `position:fixed` de toda la pantalla con un recorte (`path`), recalculado en `requestAnimationFrame` después de cada `scroll` y `resize` | `position:fixed`, recalculada igual | No lo evita: es exactamente el patrón que se atrasa en iOS | El recorte se interpola en JS 400 ms (`easeInOutQuad`); la tarjeta aparece a la mitad | `scrollIntoView` con `block:'start'` si es más alto; si no cabe en ningún lado, la tarjeta va abajo a 10 px del borde |
| **Shepherd** (código, 2026-10) | **Bloquea**: `touchmove` con `preventDefault` en `window` (`passive:false`) mientras el paso está abierto | SVG `position:fixed`, recalculado **cada cuadro** con un ciclo de `requestAnimationFrame` | **`position:absolute`** (Floating UI `strategy:'absolute'`, `autoUpdate`, `flip`, `shift`) | Bloqueo + tarjeta en el documento | Transición CSS de opacidad 0,3 s del oscurecido | `flip()` y `shift()`; prueba en Cypress que la distancia tarjeta–objetivo es igual en dos desplazamientos |
| **Intro.js** (código, 2026-09) | No bloquea | **`position:absolute` en el documento** (`getOffset` = rect + `scrollY`), oscurecido con `box-shadow … 0 0 0 5000px`; si el objetivo está dentro de algo fijo, usa `position:fixed` (`isFixed`) | `position:absolute`; fija si el objetivo es fijo | **No escucha `scroll`** (solo `resize`): todo se mueve con el contenido | `transition: all .3s ease-out` en top/left/width/height | Orden `bottom, top, right, left`; si no cabe en ninguno, «floating» en el centro |
| **Reactour** (código, 2026-05) | Recomienda bloquear con `body-scroll-lock` (`afterOpen`/`beforeClose`); su propio sitio lo apaga en móvil | Máscara SVG `position:fixed`, recalculada en `resize` y con observadores | `position:fixed` | Sin bloqueo, la máscara queda vieja al desplazar | Por estado de React | `smoothScroll` + `scrollIntoView` |
| **Popper / Floating UI** | — | — | — | Su mantenedor documentó que en Safari la posición `absolute` se atrasa en el borde de la pantalla y `fixed` en el otro; en 2023 siguen reportes de «bailan al desplazar en móvil» | — | — |
| **iOS nativo** (popover de UIKit, TipKit, Instructions) | El popover es **modal**: lo de atrás no recibe toques salvo `passthroughViews` | El recorte es parte de la jerarquía de vistas | Pegado a su vista ancla | Mientras el popover está, no se desplaza | Fundido | `arrowEdge` / orientación de la flecha |
| **Android** (Material «feature discovery», TapTargetView) | Modal; se descarta tocando afuera o deslizando | Círculo sobre el objetivo, elevado | Al lado del objetivo | — | Aparece y desaparece animado | En móvil, el objetivo cerca del borde va directo encima |

Lo que comparten los que no se rompen: **o no se mueve nada mientras el paso está abierto (nativo, Shepherd), o el marco vive en el documento y se mueve con el contenido (Intro.js, la tarjeta de Shepherd)**. Nadie que funcione bien en iOS recoloca un `position:fixed` con el evento `scroll` sin bloquear.

Cómo prueban: driver.js corre en jsdom (sin diseño: solo revisa clases como `driver-no-scroll`); Intro.js y Shepherd usan Cypress en un navegador real, comparan capturas o la distancia tarjeta–objetivo después de `cy.scrollTo` con espera de 250 ms. **Ninguno mide cuadro por cuadro ni usa toque con inercia**; por eso la prueba que propongo (4.9) va más allá.

### 2.1 Fuentes y qué tan confiables son

1. **Mozilla, «Scroll-linked effects»** (documentación oficial de Firefox; el sitio estaba bloqueado, la leí del fuente en GitHub): https://firefox-source-docs.mozilla.org/performance/scroll-linked_effects.html — explica exactamente el síntoma: con desplazamiento asíncrono el efecto «se mueve con el desplazamiento y después salta a su lugar cuando corre el manejador». **Alta.**
2. **WebKit, «New WebKit Features in Safari 13»**: https://webkit.org/blog/9674/new-webkit-features-in-safari-13/ — los subframes ya no se estiran y se desplazan con desplazamiento acelerado. **Alta** (oficial), aunque no habla de eventos.
3. **WebKit bug 206228**: https://bugs.webkit.org/show_bug.cgi?id=206228 — bugs.webkit.org estaba bloqueado; la cita viene del resumen del buscador: «los eventos de scroll son asíncronos por spec… nunca hay que depender de ellos para reposicionar cosas», y menciona a Popper. **Media**: no la pude abrir ni ver quién la escribió.
4. **web-platform-tests/interop #788** (octubre 2024): https://github.com/web-platform-tests/interop/issues/788 — `overflow:hidden` en `body` no bloquea en iOS cuando la barra está recogida, en modo app instalada, con teclado o con zoom. **Media-alta** (repositorio oficial de interop, pero es un reclamo, no una respuesta de WebKit). Por eso no confío en `overflow:hidden` y uso `touchmove`.
5. **Popper #937** (mantenedor, enero 2020): https://github.com/popperjs/popper.js/issues/937 — Safari atrasa la posición `absolute` en el borde de la pantalla; `fixed` lo mitiga y causa lo contrario. **Media** (vieja, de un caso con recolocación por JS; con el marco en el documento sin recolocar, no aplica).
6. **Floating UI #2530** (septiembre 2023): https://github.com/floating-ui/floating-ui/issues/2530 — los flotantes «bailan» al desplazar en móviles aun con `animationFrame:true`. **Media-baja** (reporte; no pude leer las respuestas).
7. **driver.js**, código (commit `010fb13`): `overlay.ts`, `events.ts`, `driver.css`, `utils.ts`, `position.ts`, `tests/scroll.test.ts` — https://github.com/kamranahmedse/driver.js — **Alta** (es el código).
8. **Shepherd**, código (commit `c7ce988`): `components/shepherd-modal.ts` (ciclo rAF, `touchmove` bloqueado), `utils/floating-ui.ts` (`strategy:'absolute'`, `flip`, `shift`), `test/cypress/integration/positioning-strategy.cy.js` — https://github.com/shipshapecode/shepherd — **Alta**.
9. **Shepherd #1717** (diciembre 2021): https://github.com/shipshapecode/shepherd/issues/1717 — el bloqueo de `touchmove` también impide desplazar dentro de lo iluminado. **Media**; confirma el costo del bloqueo.
10. **Intro.js**, código (commit `5b12889`): `styles/introjs.scss` (capa `absolute`, `box-shadow 5000px`, `introjs-fixedTooltip`), `util/getOffset.ts`, `util/positionRelativeTo.ts`, `packages/tooltip/tooltipPosition.ts` — https://github.com/usablica/intro.js — **Alta**.
11. **Reactour**, código (commit `f38832f`): `packages/mask/styles.tsx`, `packages/tour/hooks.tsx`, `apps/docs/.../scroll-lock.tsx`, `apps/web/pages/index.tsx` — https://github.com/elrumordelaluz/reactour — **Alta**.
12. **caniuse touch-action** (iOS 13+): https://caniuse.com/css-touch-action — **Media-alta** (agregador).
13. **caniuse overscroll-behavior** (Safari/iOS 16+): https://caniuse.com/css-overscroll-behavior — **Media-alta**; el video muestra rebote igual dentro del iframe.
14. **UIPopoverPresentationController.passthroughViews** (espejo de la documentación de Apple en Microsoft Learn): https://learn.microsoft.com/en-us/dotnet/api/uikit.uipopoverpresentationcontroller.passthroughviews?view=xamarin-ios-sdk-12 — los popovers son modales salvo las vistas listadas. **Media** (espejo, no developer.apple.com).
15. **Instructions** (coach marks en Swift): https://github.com/ephread/Instructions — toques dentro del recorte opcionales; la marca va arriba o abajo según la flecha. **Media**.
16. **Material Design 1, Feature discovery**: https://m1.material.io/growth-communications/feature-discovery.html — bloqueado; resumen del buscador: se descarta deslizando o tocando afuera, el objetivo cerca del borde va directo encima. **Baja-media** (no lo pude abrir).
17. **TapTargetView**: https://github.com/KeepSafe/TapTargetView — `cancelable`, `transparentTarget`; no sigue vistas que se mueven. **Media**.
18. **CSS anchor positioning en Safari 26** (resumen del buscador, blog de WebKit 26.2): https://webkit.org/blog/17640/webkit-features-for-safari-26-2/ — existe `position-try-fallbacks` con volteo; **no sirve hoy** porque los teléfonos con iOS 18 o menos no lo tienen. **Media**.
19. **View Transitions en Safari 18** (resumen del buscador): https://webkit.org/blog/16301/webkit-features-in-safari-18-2/ — **Media**.
20. **Mis mediciones** (Chromium 1194, `lab/out/*.json`) — **Alta para Chromium, indirecta para iOS.**

---

## 3. Propuesta

### 3.1 Qué técnica: comparación

| | A. Bloquear el desplazamiento | B. Todo en el documento | **C. Las dos («quieto y pegado»)** |
|---|---|---|---|
| Qué es | Mientras el paso está abierto, un dedo no baja la página | Marco, capa y tarjeta `position:absolute` en coordenadas de la página; se mueven con el contenido sin JS | B + A |
| Desfase medido | 0 (no se mueve) | 0 px aun sin eventos | 0 px y no se mueve |
| Lo que dijo Wilmer: «que las cajas no se muevan tanto» | Sí | Se mueven, pero juntas | Sí |
| Si algo igual mueve la página (rebote que se cuela, `scrollTo` del programa, el contenido que cambia de alto, zoom, la inercia de antes de abrir el paso) | **Se rompe igual** que hoy | Sigue pegado | Sigue pegado |
| Costo | `overflow:hidden` no es confiable en iOS (fuente 4) → hay que usar `touchmove` con `passive:false`, y eso bloquea también desplazar dentro de lo iluminado (fuente 9) | Si la persona baja, la tarjeta se va con el contenido y tiene que subir para ver «Siguiente» | Lo de A, que en esta app no pesa: el paso ya sube lo iluminado al tope con `tourFit` |
| Rendimiento | Un `touchmove` no pasivo hace esperar al desplazamiento: **solo** mientras el recorrido está abierto | Nada en cada cuadro | Igual que A |

**Elijo C.** B es la garantía de fondo (por construcción no se puede quedar atrás, ni en iOS ni en ningún lado: lo que demostraron Intro.js y la medición), y A da la calma que pidió Wilmer y quita las situaciones raras (tarjeta fuera de pantalla, rebote). Sin B, A falla en las excepciones de iOS; sin A, B deja que la tarjeta se vaya de la vista.

Descartadas: recolocar en `requestAnimationFrame` cada cuadro (Shepherd lo hace con el oscurecido, pero en iOS el hilo principal sigue atrás del desplazamiento; además gasta batería); `position:sticky` para la tarjeta (posible, pero complica y no hace falta con el bloqueo); CSS anchor positioning (solo iOS 26+).

### 3.2 Diseño concreto (sin librerías, en `app/index.html`)

**CSS** (reemplaza 149, 150 y 154; regla 4: cada texto a reemplazar aparece una vez):
- `.tour-hole{position:absolute;…}` **sin** `transition`; `.tour-hole.fx{position:fixed}` para la pestaña.
- `.tour{position:absolute;bottom:auto;…}`; `.tour.fx{position:fixed}` (pestañas y caso «muy alto»).
- `.tour-block{position:absolute;…}`; `.tour-block.fx{position:fixed}`.
- `body` y `html` son `static` (lo revisé): `absolute` se mide desde el inicio del documento, `top = rect.top + scrollY`.

**JS:**
- `tourPlace()` (1732–1738): mide `getBoundingClientRect()` **una vez**, suma `scrollY` (o 0 si lo iluminado está dentro de `.tabs`, que es fija) y pone marco, capa y tarjeta en esas coordenadas. El marco abraza **todo** lo iluminado, sin recortarlo a la pantalla (el oscurecido sigue siendo la sombra del marco, y como el marco está en el documento, la sombra cubre la pantalla aunque se mueva).
- `tourBlock()` (1730–1731): los cuatro bloques en coordenadas del documento; el de abajo llega hasta `max(scrollHeight, scrollY+innerHeight)` para tapar también las pestañas (`.tabs` tiene `z-index:auto`, los bloques 28).
- **Se borra** `addEventListener('scroll',()=>{if(tourI>=0)tourPlace();})` (1775). Queda `resize` y se agrega un `ResizeObserver` sobre `#view` y sobre lo iluminado (los carretes, las fuentes y las imágenes cambian el alto). Se borran los `setTimeout(tourPlace,120)` y `(…,420)` de 1763: el observador los reemplaza.
- **Bloqueo** (solo con `tourI>=0`): al abrir un paso, `addEventListener('touchmove',f,{passive:false})`, `wheel` igual, y `keydown` para flechas/AvPág/Inicio/Fin si el foco no está en un campo; al cerrar (`endTour`) se quitan. `f` hace `preventDefault()` solo con **un dedo** (`e.touches.length===1`: el zoom con dos dedos sigue, regla de accesibilidad) y no dentro de `#sheet`. El primer intento de deslizar en cada gesto llama a `tourNudge()` (la tarjeta se mueve: «el teléfono no se pegó»).
- **No abrir un paso con la página en movimiento**: `tipsMaybe` (1774) y `tourBack` esperan dos cuadros seguidos con el mismo `scrollY` antes de `startTour`; si la inercia de antes sigue, el marco igual va pegado (B), pero así la tarjeta no aparece fuera de la vista.
- Probado en la prueba de concepto (`lab/poc.js`, 40 líneas): es el diseño de arriba sin la animación entre pasos. `lab/lock2.py`: con el bloqueo puesto, un dedo cancela 7 de 7 `touchmove`, dos dedos 0 de 7 (el zoom queda libre), y el programa sí puede desplazar (`scrollTo` instantáneo +200 px y suave +150 px).

### 3.3 Dónde va la tarjeta (se decide una vez por paso, después de `tourFit`)

1. **Debajo** de lo iluminado, si cabe antes de las pestañas (como hoy).
2. Si no, **encima**, si cabe debajo del encabezado.
3. Si no cabe en ningún lado (**muy alto**): `tourFit` sube lo iluminado al tope; la tarjeta va **fija abajo**, sobre las pestañas; el marco sigue derecho hacia abajo y **su borde inferior queda escondido debajo de la tarjeta** (no se cierra cortando el contenido, que hoy da la idea de una caja que termina donde no termina). Las pestañas quedan oscurecidas.
4. Lo iluminado en las pestañas: marco fijo, tarjeta fija encima de las pestañas (como hoy; no se rompía).
- Nunca se vuelve a decidir por desplazamiento (ver 1.3). Horizontal: como hoy (14 px de margen, máx. 520 px).

### 3.4 Cómo se anima entre pasos

- Al tocar «Siguiente»: la tarjeta se desvanece (opacidad 120 ms); si hay que subir o bajar, `scrollTo({behavior:'smooth'})` (el bloqueo no impide los desplazamientos del programa; lo medí); el marco va de su rectángulo viejo al nuevo en **300 ms** (`ease-out`) y, como está en el documento, viaja con la página; la tarjeta aparece en su lugar nuevo (opacidad 0→1 y 6 px de subida, 180 ms).
- **Por qué no con `transform: scale` sobre el marco**, aunque el spec dice «transformaciones»: escalar estira el aro de 3 px y el radio de 18 px (de un monto de 52 px a una tarjeta de 1310 px el aro se vería de 0,1 px al empezar), y promover a capa un elemento con una sombra de 9999 px puede pedirle al iPhone una capa gigante. Lo que propongo: **animar top/left/width/height con la Web Animations API** (es lo mismo que hace Intro.js con `transition: all .3s`): un solo elemento posicionado, costo mínimo. La tarjeta sí usa solo opacidad y `transform`. Si en el iPhone se viera trabado, la alternativa es oscurecer con los cuatro bloques y que el marco sea solo el aro (sin sombra), movido con `translate`. Esto contradice la letra de 6l G («transformaciones»): lo tiene que aprobar Wilmer.
- **Ojo con «reducir movimiento»**: la regla global `*{transition:none!important;animation:none!important}` (línea 201) **no detiene** las animaciones hechas con `element.animate()`. Hay que preguntar `matchMedia('(prefers-reduced-motion: reduce)')` antes de animar. Con reducir movimiento: el marco salta, la tarjeta aparece sin fundido, el desplazamiento es instantáneo y `tourNudge` no sacude (el foco ya va a «Siguiente»).
- View Transitions (la app ya las usa en la línea 1518): no para esto. Fotografían toda la página, bloquean los toques durante la transición y en iOS 17 no existen; para un marco y una tarjeta es demasiado.

### 3.5 «Tu plan» con la tarjeta entera

- Cambio: `TIPS.debts` primer paso `sel:'#planCard'` (sin `.big`).
- Medido (`lab/plan.py`, prueba de concepto con la regla «muy alto»; capturas `lab/out/plan-entera-*.png`):

| Ancho (iframe) | Alto de `#planCard` | Se ve iluminado hasta | Lo que se lee |
|---|---|---|---|
| 440 (751) | 1310 px | 420 px | «Tu plan», el monto, «al mes, a tus deudas», Tus pagos / Lo de más / Al mes en total, «Pagás…» y el inicio de «Primero Tarjeta BAC…» |
| 390 (651) | 1336 px | 320 px | Lo mismo hasta la mitad de «Pagás…» |
| 320 (511) | 1573 px | 180 px | «Tu plan», el monto, «al mes, a tus deudas» y la primera fila |

- Honestidad: **la tarjeta entera no cabe nunca**; a 440 se ve lo que Wilmer llama «la cajita» (el resumen); a 320 solo la cabeza. Si a 390 o menos se quiere ver todo el resumen, la opción es una **tarjeta del recorrido compacta** en el caso «muy alto» (sin los puntitos, que repiten «1 de 2»; ~50 px menos). Es cambio visual: decide Wilmer.
- La alternativa de iluminar solo la cabeza (del título hasta «Al mes, en total», 256 px) cierra el aro, pero no es «toda la cajita». No la recomiendo.

### 3.6 Cinco formas de destacar el monto (con la tarjeta entera iluminada)

Todas usan tokens de la interfaz, no la paleta del arte. Contrastes calculados con los tokens de la línea 18 en adelante:

| | Qué hace | Noche | Día | Reducir movimiento | Texto nuevo | Cabe a 320 |
|---|---|---|---|---|---|---|
| **A** Subrayado que se dibuja | Raya de 3 px bajo el monto, `--cta`, `scaleX(0→1)` desde la izquierda, 450 ms, una vez | `--cta` sobre tarjeta 8,08:1 | 6,94:1 (no usar albaricoque de día: 1,71:1, no pasa 3:1) | Raya entera, quieta | No | Sí |
| **B** Resaltador | Franja albaricoque detrás de la mitad de abajo de los números, como marcador; puede «pasarse» una vez (`background-size` 0→100 %, 400 ms) | 35 %: banda #6E5D59, letra 5,53:1 | 45 %: banda #F6D9C4, letra 10,53:1 | Franja quieta | No | Sí |
| **C** Crece y vuelve | `scale(1→1,08→1)` con origen a la izquierda, 600 ms, una vez | — | — | **No hace nada** → necesita respaldo: A quieta | No | Sí (crece 10 px a la derecha) |
| **D** Etiqueta con flecha | Píldora «Esto pagás al mes» con flecha hacia el monto | — | — | Quieta | **Sí**: `ES «Esto pagás al mes»` / `EN «This is what you pay each month»` (regla 7, aprobación) | **No al lado**: libre a la derecha del monto antes del dibujo: 135 px a 440, 85 a 390, 55 a 360, 15 a 320; va encima del dibujo de la balanza, en dos líneas a 320 y en inglés. Además repite «al mes, a tus deudas», que está justo debajo |
| **E** (mía) El monto rueda | El monto entra rodando en carretes (0,9–1,8 s), igual que las horas; reusa `slotRoll` (línea 2176) con el formato de `money()` en vez de `hrs()` | — | — | `slotRoll` ya pone el número quieto; agregar A quieta | No | Sí |

Mi orden: **E y A** primero (E es el idioma de movimiento que la app ya tiene —CLAUDE.md: «números que ruedan en carretes»—; A es la más clara y la más barata), B si se ve bien de noche en el teléfono, C solo con su respaldo, D al final por texto nuevo y espacio. Ninguna dibuja arte (regla 8).

**Selector para probar (6l G lo pide):** lo pondría en la barra «Prototipo» de `index.html` (fuera de la app): «Destacar: A B C D E» que guarda la letra en `localStorage` (mismo origen que el iframe) y vuelve a abrir el consejo de Deudas (`contentWindow.startTour('debts',0)`). Así la app no lleva un selector de prueba ni frases solo para el prototipo. A 320 la barra ya está llena: una segunda fila solo en el prototipo.

### 3.7 A 320/390/430, de día y de noche

- Las reglas de 3.3 no dependen del ancho; el caso «muy alto» aparece en «Tu plan» en todos y en otros pasos solo a 320 (lo verifica la prueba).
- El oscurecido (`rgba(12,15,24,.62)`) y el aro `--cta` ya funcionan en los dos temas (captura de día a 320: `lab/out/plan-entera-320-light.png`).
- Visto en las capturas, aparte: de día a 320 «Siguiente» sale con anillo naranja de foco porque `tourStep` le pasa el foco; en el video de noche no se ve. No es de este arreglo.

### 3.8 Cómo se prueba (nueva `pruebas/tourtest.py`, con `assert`)

Hallazgo técnico: en este Chromium (1194, sin pantalla) **`Input.synthesizeScrollGesture` con `gestureSourceType:'touch'` no desplaza nada** (0 px; con `'mouse'` sí, 300 px). **`Input.dispatchTouchEvent`** (inicio, 20–30 movimientos cada 16 ms, fin) sí desplaza con inercia (300 px de dedo → 317 px). Hay que usar ese. `lab/scroll.py` ya lo hace.

1. **Pegado:** en cada paso de las cuatro pestañas, a 320/360/390/430 × día/noche, con el bloqueo apagado a propósito (variable de prueba) y en los casos *normal*, *lento* (eventos cada 150 ms) y *sin eventos*: en cada `requestAnimationFrame`, `|marco − (lo iluminado ± 6 px)| ≤ 1 px`. Con el código actual falla (69/88/374 px); con el nuevo pasa.
2. **Quieto:** con el paso abierto, deslizar sobre la capa, sobre la tarjeta y dentro de lo iluminado → `scrollY` no cambia; con dos dedos el `touchmove` no se cancela (`defaultPrevented===false`).
3. **Se suelta:** después de «Saltar», «Listo», atrás, una hoja o Armá tu plan, deslizar sí baja la página.
4. **No tapa:** tarjeta ∩ marco = ∅, salvo el caso «muy alto», donde la tarjeta es fija, está sobre las pestañas y el borde de arriba del marco se ve.
5. **Tu plan entero:** el marco contiene los bordes izquierdo, derecho y de arriba de `#planCard` y el monto; cada letra A–E pone su clase; con `emulate_media(reduced_motion='reduce')`, `document.getAnimations()` no tiene nada corriendo y queda la marca quieta.
6. **Entre pasos:** la animación del marco dura 250–350 ms (`getAnimations()[0].effect.getTiming().duration`); ningún cuadro de más de 50 ms durante el cambio (diferencias entre `requestAnimationFrame`).
7. **Pestañas tapadas:** `elementFromPoint` en el centro de una pestaña que no es la del paso da un `.tour-block`.
8. **Las de antes:** `v729test` (`today_tour_4`, `tour_never_covers`) suponen el marco recortado y `hidden`; hay que ajustarlas al marco entero. `botonestest` y `margenestest` igual.
9. **En el iPhone (Wilmer, 3 minutos):** con el recorrido abierto, en el visor de Claude y en la app instalada: deslizar fuerte arriba y abajo (no se mueve; la tarjeta se sacude), tirar desde arriba (sin rebote o, si rebota, todo junto), pellizcar para zoom (sí deja), deslizar desde el borde izquierdo (cierra el recorrido como hoy), y en Safari con la barra de abajo.

---

## 4. Lo que esto cambia del spec y espera a Wilmer

- Elegir C («quieto y pegado»): 6l G deja la elección a la investigación; igual hay que anotarlo.
- Animar el marco con top/left/width/height en vez de «transformaciones» (razón en 3.4).
- Marco que sigue debajo de la tarjeta en el caso «muy alto» (hoy se cierra encima de la tarjeta).
- «Tu plan» no cabe entero: se ve desde arriba; tarjeta compacta opcional.
- Texto del consejo «Tu plan»: promete «el mes en que terminás» y la tarjeta no lo dice.
- D trae texto nuevo ES/EN.
- Selector A–E en la barra del prototipo.

## 5. Dudas

- No probé nada en un iPhone: el atraso de iOS lo imité. Lo que más confío: que el marco en el documento no puede atrasarse (lo dice Mozilla, lo hace Intro.js y lo medí sin eventos). Lo que menos: el rebote dentro del iframe del visor de Claude pese a `overscroll-behavior-y:none` (b#5–b#17), y si el `touchmove` cancelado dentro de un iframe frena también el gesto del visor de Claude (cerrar el artefacto). Eso solo se sabe en el teléfono.
- La cita de WebKit 206228 y lo de Material los saqué del buscador; las páginas estaban bloqueadas.
- La medición de «tarjeta encima» en Hoy 1 con el código actual (24 cuadros en *normal*) incluye el tiempo en que la tarjeta se recoloca por la transición; es indicativa, no exacta.

## 6. Cómo llegué aquí

- **Qué supuse:** que lo grabado es `2d409ae` (dice `pub/REF`) y que su recorrido es igual al de `e1bc9ed` (lo verifiqué con diff); que el iframe del visor mide ~440×750 (de los cuadros; usé 440×800 con la barra); que la página de Wilmer es la misma con el ejemplo `base`.
- **Qué pesé más:** el código de las cuatro librerías (es lo que de verdad hacen, no lo que dicen sus páginas) y mis mediciones, por encima de blogs y reportes. La transición de 300 ms la encontré midiendo, no leyendo: no la esperaba.
- **Dónde tengo dudas:** todo lo de iOS que no se puede medir en Chromium (sección 5); si el bloqueo se siente «trabado» para alguien sin experiencia (lo mitiga la sacudida de la tarjeta, pero hay que verlo con personas).
- **Sesgos posibles:** preferir la solución que yo mismo probé (C) sobre las que no armé; preferir E porque es mía; y que la emulación «lento» (150 ms) es un número que elegí, no uno medido en el iPhone.
- **Skills:** revisé la lista. No cargué ninguno: el pedido era un archivo `.md` para el orquestador, no una página (artifact-design), ni un documento compartido (docs), ni un gráfico (dataviz). Si este informe se publica para Wilmer, ahí aplican artifact-design y artifact-diagramming (un diagrama de «fijo vs. en el documento» ayudaría).
