# Revisión independiente · v7.83.1 · lógica de `app/index.html`

**Fecha:** 2026-10-31 · **Revisor:** revisor-entrega (otro modelo que el autor) · **Base:** 5d9c45b9 (v7.83) → HEAD de `proto/v7831` (354d96af) · **Foco:** 6z.6 (candado `LK.m`), View Transitions (6z.5, 6z.8), 6z.7 (`fundMini`, `alto`), 6z.8/6z.9 (cola de avisos), caché de `sw.js`. Otro revisor mira pruebas, textos y guía.

**Veredicto: se puede entregar diciendo X.** No encontré nada que bloquee en Chromium. Hay un desajuste entre el spec y el código (hallazgo 1, se arregla en un minuto) y una lista de riesgos de WebKit iOS que nadie puede comprobar aquí: la v7.83.1 tiene que ir primero al enlace de prueba y Wilmer tiene que repetir el gesto del álbum antes de que toque su enlace.


---

## Hallazgos

### 1 · El spec dice «`overflow:hidden` en `html` y `body`»; el código lo pone solo en `html` — **arreglar antes de subir** (es texto del spec)
- **Dónde:** `docs/HOMECOMING-v7-SPEC.md`, 6z.6, «Arreglo»: «le quita el scroll (`overflow:hidden` en `html` y `body`, clase `lk-oculto`)». Código: `app/index.html:155` → `html.lk-oculto{overflow:hidden}` y el comentario al lado dice por qué **no** va en el body («el body mide 100 % del alto y con overflow:hidden recortaba la página y el scroll caía a 0»).
- **Por qué importa:** regla 1 (el spec es la fuente de verdad y se actualiza antes que el código). Quien lea el spec para escribir la próxima prueba va a buscar `overflow:hidden` en el body y no está. El código es el correcto; hay que corregir la frase del spec.
- **Comprobado:** `getComputedStyle(document.documentElement).overflowY` = `hidden` con el álbum abierto; el body no cambia (`position` vacío). Salida de mi prueba A, caso «album».

### 2 · Con una pantalla completa abierta, cualquier movimiento de la página se deshace al cerrar (cambio de comportamiento sin decir) — **después** (hoy no lo dispara ningún flujo; dejarlo escrito)
- **Dónde:** `app/index.html:2827` (`pgTo`): con `LK.on && LK.m` hace `window.scrollTo(y)` pero **no** actualiza `LK.y`; `app/index.html:2823` (`lockSet(false)`): si `scrollY !== LK.y` vuelve a `LK.y`. En la v7.83 `pgTo` mientras el candado estaba puesto movía `LK.y`, y al cerrar la página quedaba donde `pgTo` la dejó.
- **Escenario:** álbum abierto desde Progreso a 1087 px → algo llama `render()` sin `keep` (hace `pgTo(0)`) → la página de atrás va a 0 → al cerrar el álbum vuelve a 1087. Con la v7.83 quedaba en 0. Lo medí llamando `render()` a mano (prueba C: nuevo `cerrado.y=1087`, base `cerrado.y=0`).
- **Busqué todos los `render()` sin `keep` y los `pgTo` que corren con una pantalla completa abierta:** `home` (3809), `tab` (3812), `demo-load` (3852), `pfToggle` (2310) y restaurar (2538) cierran la hoja **antes** de `render()`, así que llegan a 0 como siempre (medido: `H_home_desde_full` termina en `y=0`; `D_ajustes_mas_demo` igual en las dos versiones). El único `pgTo` que corre con el candado puesto es el de `closeSheet(true)` con Ajustes (`render(true);pgTo(f.y)` en 2799, antes de `navSync`): en modo oculto ese `f.y` se pierde y la página queda a la altura que tenía Ajustes. Hoy solo se nota en los dos casos R4-03 (la deuda o el gasto se quitaron desde otro teléfono mientras pagabas), porque todos los demás llaman `render()` después y van a 0.
- **Qué haría:** una línea en el comentario de `pgTo` («con una pantalla completa abierta, lo que se mueva se deshace al cerrar») o, mejor, que `pgTo` en modo oculto también guarde `LK.y=y`, que es lo que hacía la v7.83. Decisión del autor; no bloquea.

### 3 · Dos logros seguidos salen al revés — **después**
- **Dónde:** `app/index.html:3423–3424` (`achToast`, `achFlush`). Cada aviso que espera tiene su propio `setTimeout` que vuelve a mirar cada 400 ms si hay un aviso a la vista; cuando el del pago se va, gana el temporizador que caiga primero, no el más viejo.
- **Escenario medido (E2, 440×956, noche, tres «Ya pagué» con «Sí, todo»):** pago 2 gana «Dos de un solo» (3,28 s), pago 3 gana «Un mes al día» (5,55 s). Salen: «Un mes al día» a 8,36 s, «Dos de un solo» a 11,25 s. Nada se pierde (lo esperé 12 s; `achLater` queda vacío), pero el orden es el contrario al de los logros. Con la v7.83 cada logro tapaba al del pago al instante (el error de 6z.9), así que esto es mejor que antes; solo que el spec no dice nada del orden.
- **Bucles:** no hay. Cada aviso dura 2,6 s por temporizador (`toast`, 2848) y no existe ningún aviso que se quede encendido sin tiempo, así que la espera de 400 ms siempre termina. Un aviso que cae con una hoja abierta vuelve a `achLater` y sale al cerrar (`navSync` → `achFlush`), como antes.

### 4 · 6z.5 dice «Sin otro cambio», pero la tarjeta «Tu próximo pago» tampoco se funde cuando aparece sin tarjeta vieja — **después** (cosmético, raro)
- **Dónde:** `app/index.html:274`, `::view-transition-new(vt-focus){animation:none}`. Cuando hay vieja y nueva, es lo que dice el spec (la vieja se va encima con `vtOut`, no se suman). Cuando solo hay nueva (la tarjeta aparece en una transición donde antes no existía `.focus-card`), el navegador la fundía 0,25 s y ahora entra de golpe. Solo pasa en un `transition()` de Hoy que haga aparecer la tarjeta; hoy los casos que la crean (Armá tu plan, cargar ejemplo) no pasan por `transition()`. Lo digo porque el spec dice «sin otro cambio» y no es exacto.

### 5 · Riesgos en WebKit iOS que no se pueden comprobar aquí — **antes de que toque el enlace de Wilmer, probar en su iPhone**
El spec ya dice «No comprobado en iPhone». Lo que yo agregaría a esa lista, por lectura del código:
- **a) La causa es «probable», no medida.** 6z.6 explica el blanco de 3 s con `ViewGestureControllerIOS.mm` y reconoce que no sabe por qué el tope entero. Si la causa real es otra (por ejemplo, que la página no pinta un cuadro nuevo a tiempo después del `popstate`), el arreglo no cambia nada y el blanco sigue. La prueba es la de siempre: Progreso abajo → «Tus logros» → gesto del borde, en el enlace de prueba.
- **b) `html{overflow:hidden}` y el dedo.** Safari iOS históricamente ignoró `overflow:hidden` en el documento para el scroll con el dedo (por eso existe el `body` fijo de T4c). Con una pantalla completa encima no importa: la hoja tapa todo, es `position:fixed` y tiene `overscroll-behavior:contain` (438). Sí importa en dos casos raros donde el modo oculto queda puesto **sin** pantalla completa encima: (1) una pantalla completa que se vuelve a dibujar en el lugar como hoja de abajo (mismo `k` o sin `re`), y (2) una confirmación que sigue abierta cuando la pantalla completa ya se cerró. En los dos, el candado no cambia de modo (`lockSet` solo decide al pasar de 0 a 1, 2823) y la página de atrás queda con `overflow:hidden` en vez de fija. En Chromium no se mueve (lo medí con rueda y con el dedo por CDP en la prueba del autor). En iPhone no lo sé. Un sticker sobre el álbum no entra aquí: la foto del álbum queda debajo (`keepU`, 2798), medido en A: `full:false`, `SH:1`, `LK.m:true`, `scrollY` igual.
- **c) Pantallas completas con campos.** La hoja de una deuda (`shDebt`, 3465, `k:'debt:…'`, en `PANT`) es una pantalla completa con campos de texto. Con el `body` fijo (lo que Wilmer vio y aprobó), al abrir el teclado el documento no tenía adónde moverse. Con `html{overflow:hidden}` iOS puede mover el documento de atrás para «mostrar» el campo que está dentro de la hoja fija; al cerrar, `lockSet(false)` lo devuelve a `LK.y` (2823), así que no queda mal parado, pero lo que pase mientras el teclado está abierto no está comprobado. Probar: Deudas abajo → una deuda → «Cambiar» → escribir → cerrar.
- **d) iOS < 16** no tiene `overscroll-behavior`: el scroll del álbum, al llegar al final, puede pasar al documento. Entonces `scrollY` cambia, Safari no usa la foto (el mismo error de hoy, no uno nuevo) y al cerrar la página vuelve a su lugar. No empeora; tampoco arregla.
- **e) Transiciones:** Safari tiene View Transitions desde la 18; en iOS 17 `transition()` cae a `fn()` (2042) y nada de 6z.5/6z.8 aplica ni rompe. `overflow:clip` existe en Safari 16+.

---

## Lo que revisé y está bien (con la prueba)

**6z.6 · candado `LK.m`** (`lockOculto` 2822, `lockSet` 2823, `pgH/pgY/pgTo` 2825–2827; pruebas A, B, C, H a 390×844):
- Álbum desde Progreso a 1087 px: `html.lk-oculto` puesto, `body.style.position` vacío, `scrollY` 1087 durante, `LK={on:true,y:1087,m:true}`. Al cerrar con `history.back()`: clase quitada, `scrollY` 1087, `LK.on=false`. `pageshow` y `visibilitychange` después no cambian nada. Con la v7.83: `body fixed`, `top:-1087px`, `scrollY 0` durante.
- No queda puesto: el modo se elige en `lockSet(true)` y se limpia en `lockSet(false)`; las dos ramas quitan la clase antes de cualquier otra cosa y no pueden tirar excepción; `visibilitychange`/`pageshow` → `lockSync` lo repasan. No encontré camino que deje `lk-oculto` con `LK.on=false`.
- Sticker sobre el álbum (hoja de abajo encima de pantalla completa): el modo no cambia (`m:true`), `scrollY` igual, atrás vuelve al álbum y después a Progreso en 1087.
- Confirmación sobre pantalla completa («Quitar esta deuda» desde la hoja de la deuda): `ask` abre con `m:true`, «Seguir aquí» deja todo igual, confirmar cierra la hoja y la página queda en 400 (la de Deudas se acorta de 2048 a 1981 y no salta).
- Recorrido: `lockOculto` lo excluye; `openSheet` termina el recorrido antes de abrir (2798) y `tourBack` lo retoma después de `navSync` (2799), así que el recorrido siempre cae en el candado fijo de T4c, como antes.
- `pgH`/`pgY` en modo oculto leen el documento de verdad; `pgTo` mueve con `scrollTo` (ver hallazgo 2).
- La hoja de abajo («Ya pagué» de Hoy) sigue fijando el body: lo mide la prueba del autor `candado_pantalla.py`, que leí; no la repetí.

**View Transitions** (`app/index.html:251–252, 272–275`; prueba E a 440×956, día y noche):
- Nombres en la pantalla de Hoy: `root:1, vt-focus:1, vt-hours:1, vt-until:1, vt-tabs:1` (recorrí todos los elementos con `getComputedStyle(...).viewTransitionName`). `vt-pay`, `vt-steps` y `vt-tip` nacen de ids únicos (`#payList`, `#stepsCard`, `#tipCard`) y `.tabs` existe una sola vez en el HTML (`<nav class="tabs">`, 759; ningún `classList.add('tabs')`). La copia de pantalla `scrCopy` clona `#sheet` (2793), no `#view` ni la nav, así que no duplica `vt-tabs`.
- Las tres transiciones de los tres «Ya pagué» terminan en `ready` (envolví `startViewTransition`); ninguna se salta por nombre duplicado; cero errores de consola fuera del aviso del service worker bloqueado por Playwright.
- Orden de capas: `nav.tabs` es `position:fixed` y va después de `<main id="view">` en el DOM, así que su grupo se pinta encima de `vt-focus`/`vt-tip`, que son hijos no posicionados de `#view`. El aviso (`.toast`, `bottom:100px`, 245) no entra en la franja de 80 px de las pestañas; lo confirman los cuadros de mi prueba E3.
- 6z.8 cuadro por cuadro **no lo medí yo**: mi intento de frenar las animaciones con CDP (`Animation.setPlaybackRate`) no alcanzó la transición. Lo cubre `pruebas/v7831/ultimo_pago.py` (otro agente, con screencast y con `currentTime` pausado, 390 y 440, día y noche, falla con la v7.83); leí su cabecera y el método es sólido. Lo evalúa el otro revisor.

**6z.7 · `fundMini` y `alto`** (`app/index.html:2005, 3812`; prueba G a 320×568, 390×844, 440×956, con y sin «reducir movimiento»):
- La cajita sale como `<button class="cajita" id="fundMini" data-action="tab" data-tab="progress" data-scroll="fundProg">` con su `›` (el `ex` entra dentro de la etiqueta, igual que `UNT` de la cajita «Hasta que te paguen»). Tocarla deja `tab='progress'`, ninguna hoja abierta.
- A 320 la tarjeta mide 585 px (> 568 − 80): entra la rama `alto` y queda con `top=8` (los 8 px de aire del spec), `bottom=593`. A 390 y 440 cabe y se centra (`top` 190–251). Con «reducir movimiento», igual (en el centro difiere 6 px por el `translateY(8px)` de `softIn`, 428, que la rama `alto` ya esquiva con `offsetTop`; no se ve).
- La suma de `offsetTop` por `offsetParent` termina en el body con `position` estática (la hoja ya se cerró antes de `render()`), así que `y` es la altura real en la página.

**6z.9 · cola de avisos** (prueba F): pago extra que gana «Primer pago extra»: «Pago anotado. 1 hora a casa.» de 1,0 s a 3,6 s (2,6 s a la vista), «Logro nuevo: Primer pago extra» de 3,8 s a 6,4 s. Con la v7.83 el del logro tapaba al del pago 27 ms después. No se pierde ninguno (hallazgo 3 para el orden).

**`sw.js`:** `const CACHE='homecoming-v7.83.1'` (línea 2). Las menciones a «v7.83» que quedan en `index.html` son comentarios.

**Otros puntos del rol:** sin lookbehind nuevo; sin texto del usuario nuevo en pantalla (`esc()` no aplica a este diff de lógica); paridad ES/EN y textos los mira el otro revisor; un commit por cambio, cada uno con su spec antes (lo vi en el log: `spec 6z.N` precede a `v7.83.1 · spec 6z.N`); nada en `main`; sin datos privados en el diff.

---

## Lo que no pude revisar y por qué
- Nada de Safari iOS: ni el gesto del borde, ni la foto, ni el teclado sobre `overflow:hidden`. Aquí no hay WebKit. Lo dice el spec y lo repito: esta versión va al enlace de prueba y Wilmer repite el video del álbum antes de que toque su enlace.
- 6z.8 cuadro a cuadro (ver arriba): me apoyo en la prueba del otro agente.
- 6z.4 (raya de «Tus logros»), 6z.3 (textos) y 6z.10 (guía): no eran mi foco; solo vi que la regla CSS `#stkCard.logros-row .door{border-bottom:0}` (559) tiene más peso que `.doors .door` (189) y no toca otras filas.

## Cómo llegué aquí
- Supuse que el patrón de las pruebas del repo (datos de ejemplo con `loadDemo('base')`, reloj fijo, sin service worker) representa el uso real; copié ese montaje para no inventar otro.
- Pesé más lo que pude medir en Chromium que lo que leí de WebKit: por eso los riesgos de iOS van como «probar», no como «falla».
- Dudas: si el blanco de 3 s tiene otra causa, no lo voy a saber desde aquí; y no probé el modo oculto con un teclado real.
- Sesgos posibles: leí el spec antes que el código, así que pude buscar lo que el spec dice y no lo que no dice; para compensar, busqué todos los `render()` y `pgTo` que corren con el candado puesto en vez de confiar en la frase «el candado elige el modo al cerrarse».
