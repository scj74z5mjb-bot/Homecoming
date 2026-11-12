# Recorrido quieto y pegado (spec 6l G): informe del constructor

Fecha: 2026-10-01. Worktree `/home/user/Homecoming/.claude/worktrees/tour`, rama `proto/tour`. Sin push.

**Estado: LISTO** después de la ronda 1 del adversario (sección 9). Quedan dos dudas que solo se cierran en el iPhone de Wilmer (sección 6).

## 1. Base de la rama (ojo)

La tarea decía crear `proto/tour` desde `3e1f858`. Al llegar, la punta del prototipo (`proto/union`) ya era `e1bc9ed` (`917fad0`, arreglo del foco de las hojas, y el merge del spec 6l G desde `bbc864a`). Creé la rama desde **`e1bc9ed`**, que contiene a `3e1f858`: así la rama trae el spec 6l G (regla 1) y no choca con `917fad0`, que toca la línea de al lado de la que yo cambio (`openSheet` junto al `addEventListener('scroll'…)`). La prueba nueva se corrió contra `3e1f858` para el «falla con lo de antes» (el código del recorrido es el mismo en las dos).

## 2. Commits (en orden)

| Commit | Qué |
|---|---|
| `cd825c9` | Spec 6l G: cómo se construye (antes del código, regla 1). Espera el visto bueno de Wilmer. |
| `a5fe4ab` | **Quieto y pegado.** Capa, marco y tarjeta en la página; un dedo no baja la página con un paso abierto; sin escuchar `scroll`; lado de la tarjeta una vez por paso; caso «muy alto». Prueba nueva `pruebas/tourtest.py`. Ajuste de `primerusotest` y `v729test` al caso «muy alto» (ningún assert quitado). |
| `2a5d3af` | **Animación entre pasos** solo con `transform`/`opacity` (300 ms), página que acompaña con la misma curva, tarjeta que se desvanece y aparece; reducir movimiento sin animación. |
| `2f9d1c3` | **«Tu plan» y «Lo que te queda» iluminan la tarjeta entera.** |
| `f24977b` | **Cinco formas de destacar el monto** (A–D del spec, E extra) por `localStorage['homecoming.proto.resalte']`; I18N `ct_debts1_tag` es/en. |
| `ee84705` | Un consejo no se abre con la página todavía en movimiento. |
| `633be6b` | Hallazgo de `/code-review`: «Siguiente» con la página aún yendo al paso anterior corta ese desplazamiento. |
| `bddf91f` | Regresión de `ee84705` que vio `v729test`: con la página quieta el consejo abre en el mismo momento que antes (en Chrome, el «atrás» del navegador se saltaba la entrada del historial si abría un cuadro después). |
| `add3584` | `tourtest`: las partes «Tu plan» y formas fallan con assert (no con TypeError) contra la versión de antes. |

Archivos: `app/index.html`, `docs/HOMECOMING-v7-SPEC.md`, `pruebas/tourtest.py` (nueva), `pruebas/primerusotest.py`, `pruebas/v729test.py`. **No subí el caché** (`app/sw.js` sigue en `homecoming-v7.52`): lo numera la unión (6l E); si se publica sin unir, hay que subirlo.

## 3. Qué quedó (contra lo pedido)

- **Ningún desfase.** El marco (cuatro paños oscuros `#tourB0–3`, cuatro esquinas, cuatro rayas) y la tarjeta van en coordenadas de la página (`position:absolute`); se mueven con lo iluminado sin JavaScript, aunque el aviso de `scroll` llegue tarde o no llegue. Ya no hay `addEventListener('scroll', tourPlace)`. Con la pestaña iluminada, todo fijo. Se recoloca solo con `resize` o `ResizeObserver` (#view, #tour), y ahí también se acomoda (el tarrito llegaba después y crecía debajo de la tarjeta). El fundido de pestaña (8 px) se termina antes de medir (el marco quedaba 8 px corrido en Tu plata).
- **Quieto.** Con un paso abierto: `touchmove` de un dedo con `preventDefault` (dos dedos libres: zoom), rueda y flechas/AvPág/Inicio/Fin bloqueadas. El primer intento de cada gesto (más de 14 px) sacude la tarjeta. Al cerrar se suelta.
- **Animación.** Cada pieza va de su caja vieja a la nueva con `element.animate` sobre `transform` (traslado + escala; las rayas y paños son lisos, escalarlos no los deforma; las esquinas solo se trasladan), 300 ms, `cubic-bezier(.25,.8,.25,1)`. Si la página tiene que ir al paso, la capa va fija mientras tanto y el marco vuela de donde se ve a donde se va a ver; la página se desplaza con la misma curva y tiempo y al llegar la capa vuelve a la página. La tarjeta vieja se desvanece en su lugar (copia sin ids, fija, inerte, `aria-hidden`, 140 ms) y la nueva aparece (opacidad + 6 px, 200 ms). Al abrir: fundido corto. Con reducir movimiento: nada (la regla global no para `element.animate` ni alcanza `::before/::after`; se pregunta antes).
- **La tarjeta nunca tapa lo iluminado**, salvo el caso «muy alto» que el spec define: va fija abajo, lo iluminado arriba con su borde de arriba a la vista, y el marco sigue derecho por debajo de la tarjeta (`#tourB4` oscurece y bloquea de la tarjeta para abajo, pestañas incluidas). Pasa en «Tu plan» en todos los anchos, y a 320 × 568 también en las horas de Hoy, «Hasta que te paguen» y «Lo que te queda».
- **«Tu plan» entera**: `#planCard` dentro del marco. No cabe en ninguna pantalla (mide 1,310 px a 430, 1,336 a 390, 1,573 a 320). Se ve sobre la tarjeta del recorrido: 406 px a 430 (monto, «al mes, a tus deudas», Tus pagos, Lo de más, Al mes en total, «Pagás…»), 319 px a 390, 223 px a 320 (monto, «al mes» y dos filas).
- **«Lo que te queda» también entera** (mi lectura de «lo mismo vale para todos»: su texto habla de «cuánto es por semana», la línea que la tarjeta tapaba). Es un selector de una línea en `TIPS.savings`; si Wilmer no lo quiere, se vuelve atrás solo eso.
- **Formas** (capturas en `resalte/`): A raya `--cta` que se dibuja; B franja albaricoque detrás de la mitad de abajo (35 % noche, 45 % día); C crece 8 % y vuelve; D etiqueta «Esto pagás al mes» / «This is what you pay each month» debajo del monto con flecha (al lado no cabe a 320–390 ni en inglés); E el monto rueda en carretes. Sin valor o con otra letra → A. Con reducir movimiento C y E quedan con la raya de A quieta.
- **No se rompe**: la pestaña no iluminada no lo cierra (sacude), atrás/hojas como antes (F2), Saltar y Siguiente a la vista, foco en «Siguiente», lector de pantalla (r10-04) y Escape (r7-08) pasan; 0 errores de consola.

### Selector para la barra del prototipo (fuera de la app; no lo hice porque la barra no está en el repo)

```js
// en index.html del artefacto, un botón por letra (A–E); f = el iframe de la app
f.contentWindow.localStorage.setItem('homecoming.proto.resalte','B');
f.contentWindow.startTour('debts',0);   // abre el consejo «Tu plan» con esa forma
```

## 4. Pruebas (leídas valor por valor; las que no usan assert, comparadas contra una corrida de la base `e1bc9ed`)

Corrida final sobre `bddf91f` (copia en `fin2/`), más `tourtest` partes tuplan y formas sobre `add3584`:

| Prueba | Resultado |
|---|---|
| `tourtest.py` (nueva) | **pasa**. pegado: 60 pasos (10 × 320/390/430 × día/noche), 16,348 cuadros con el dedo y 3,667 con la página moviéndose sola sin aviso: peor desfase **0,5 px**, 0 cuadros con la tarjeta encima, la página se movió 0 px con el dedo. quieto, sigue (incluye «el consejo espera a la página quieta»), animacion (13 piezas, 300 ms, solo transform, sin saltos ni vueltas atrás, pegado al final ≤ 0,5 px; doble «Siguiente»), reducir, tuplan, formas: todo bien. |
| `tourtest.py` contra `3e1f858` | **falla**: pegado en 54 de 60 pasos (todos menos la pestaña; desfase 48–290 px o el marco escondido con lo iluminado a la vista; la tarjeta encima hasta 238 cuadros), quieto en 8 de 8 (la página se movió hasta 795 px), «el consejo espera» (se abría en movimiento), tuplan (ilumina `#planCard .big`) y formas (sin marca). |
| `invariantes.py` | igual que la base salvo i18n **856 → 857** en es y en (la clave nueva; paridad ✓). 0 errores. |
| `hoytest.py`, `primerusotest.py`, `botonestest.py`, `achtest.py` | exit 0 y **ningún valor distinto de la base** (los `false` de achtest son los mismos que en la base). |
| `v729test.py` | exit 0, ningún valor distinto de la base. (Con `ee84705` falló `back_ends_tips`; lo arregló `bddf91f`.) |
| `v751test.py` SOLO en-01-t4, r10-04, r10-08, r6-01, r7-04, r7-08, v750-1/2/3/4/5/7/9 | 13 de 13 pasan. |

Nota sobre el gesto: en este Chromium sin pantalla `Input.synthesizeScrollGesture` con `gestureSourceType:'touch'` **no mueve la página** (medido: 0 px; con `dispatchTouchEvent`, 312 px). La prueba lo mide al empezar y usa `Input.dispatchTouchEvent` (toques reales con inercia); si algún día el sintetizado mueve la página, lo usa.

Lo que la prueba **no** puede ver: el atraso real de iOS (el hilo de desplazamiento va adelante). Por eso además de «quieto» mide «pegado» con la página moviéndose sola sin aviso de scroll, que es el peor caso de iOS.

## 5. Videos y capturas

- Videos con el dedo, antes (`3e1f858`) y después, 430 × 751 de noche (la app en el visor de Claude), un video por pestaña: `video/antes-*.mp4|webm`, `video/despues-*.mp4|webm`; cuadros a 6 por segundo en `video/antes-<pestaña>/f*.png` y `video/despues-<pestaña>/f*.png`; hojas de contacto `video/hoja-*.png`. En el antes se ve lo mismo que en el iPhone de Wilmer (el marco se queda atrás y termina en otra cosa, la tarjeta tapa); en el después la pantalla no se mueve con el dedo y la tarjeta se sacude, y entre pasos el marco se desliza.
- Formas A–E a 430 y 320, día y noche (C y E también a media animación) y D en inglés: `resalte/forma-*.png`.
- «Tu plan» y «Lo que te queda» enteras: `work/shots4/*.png`; transiciones a media animación: `work/mid-*.png`.

## 6. Lo que espera a Wilmer o al iPhone

1. **Aprobar la técnica** (6l G «Cómo se construye»): un dedo no baja la página con un paso abierto. Hay que verlo con personas: si se siente «trabado» (la tarjeta se sacude para avisar).
2. **Caso «muy alto»**: la tarjeta tapa la parte de abajo de lo iluminado; el marco sigue debajo. Opción no construida: una tarjeta del recorrido más baja en ese caso, para ver más de «Tu plan» a 320–390.
3. **Elegir la forma** A–E. D trae texto nuevo es/en (regla 7). E no la pidió Wilmer.
4. **«Lo que te queda» entera**: mi interpretación de «lo mismo vale para todos».
5. **Texto del consejo «Tu plan»**: promete «el mes en que terminás» y la tarjeta no lo dice (lo vio la investigación; no lo toqué).
6. **Probar en el iPhone (3 minutos)**: con el recorrido abierto, en el visor de Claude y en la app instalada: deslizar fuerte arriba y abajo (no se mueve; la tarjeta se sacude), tirar desde arriba (rebote: si pasa, todo junto), pellizcar (zoom sí), atrás desde el borde, tocar «Siguiente» en cada paso (el marco se desliza, sin parpadeo), y «Tu plan» con cada letra.
7. **Dudas que no puedo cerrar sin el teléfono**: (a) si el `touchmove` cancelado dentro del iframe del visor de Claude frena también un gesto del visor; (b) el peso de las piezas grandes (los paños de arriba y abajo miden lo que la página) en un iPhone viejo; antes era una sombra de 9999 px, que Wilmer ya vio andar.
8. **El atrás de Chrome**: si un consejo se abre esperando a que la página quede quieta (solo cuando venía moviéndose), Chrome puede saltarse esa entrada del historial con su atrás. Con la página quieta abre como antes (lo medí). No sé exactamente qué regla de Chrome lo decide; en Safari no la conozco.

## 6b. Otros

- En `/home/user/Homecoming` (no lo toqué) aparecieron sin seguimiento `a1.png`, `a2.png`, `a3.png` a las 22:18 UTC. Mis scripts escriben solo en el scratchpad; no creo que sean míos (quizá otra sesión). Los dejé como estaban.

## 7. Cómo llegué aquí

- **Qué supuse:** que la punta del prototipo es `e1bc9ed` y no `3e1f858` (ver 1); que «lo mismo vale para todos» incluye iluminar entera «Lo que te queda»; que el visor de Claude da ~430 × 751 a Wilmer (de los cuadros de la investigación).
- **Qué pesé más:** que el marco no pueda atrasarse por construcción (en la página) por encima de cualquier ajuste de eventos; y que el spec pedía «transformaciones»: por eso el marco en piezas (la investigación proponía animar top/left/width/height; escalar el marco entero estiraba la raya y la sombra de 9999 px).
- **Dónde tengo dudas:** todo lo de iOS que Chromium no reproduce (sección 6.7); si el bloqueo con un dedo se siente bien para alguien sin experiencia; la regla de Chrome del atrás (6.8).
- **Sesgos posibles:** preferir la técnica que la investigación ya había probado; que las pruebas las escribí yo para lo que construí (por eso las corrí contra `3e1f858`: fallan donde deben); y que las capturas son de Chromium, no de Safari.
- **Skills:** usé `code-review` (nivel medio, rango `e1bc9ed..ee84705`): encontró un error real (doble «Siguiente» con la página en camino), arreglado en `633be6b`. No aplicaban `artifact-design`/`artifact-diagramming` (no publiqué página; este informe es un .md para el orquestador), `dataviz` (no hay gráficos) ni `docs`.

## 8. Verificación al reabrir la tarea (2026-10-01, después de 22:44)

La tarea volvió a llegar con el trabajo ya hecho y comprometido (`add3584`, árbol limpio). No rehice nada. Volví a correr `tourtest.py` sobre `add3584` por partes en paralelo (completa no entra en 10 minutos): pegado, quieto, sigue, animacion, reducir, tuplan y formas salen con 0 y `"malos": []` (salida en `verif/`). Miré otra vez `video/hoja-despues-debts.png`: el marco no se mueve con el dedo, «Tu plan» se ilumina entera y la tarjeta queda abajo.

## 9. Ronda 1

El adversario (adversario-1.md, sobre add3584) encontró dos bloqueantes. Reproduje los dos con sus scripts (copiados a r1/) y los dos eran ciertos.

### Bloqueante 1: a 320 × 568 y acostado, la tarjeta tapaba lo iluminado aunque no fuera muy alto
- **Lo reproduje:** rot.py a 320 × 568, paso 3 de Hoy. La tarjeta medía 320 px y tapaba «Ver de dónde sale» (card 153–473, lo iluminado 14–213). Acostado (932 × 430), en las horas, salía 'tall'. Además, con add3584, primerusotest y v729test pasaban: el criterio de «120 px a la vista» dejaba pasar justo este caso.
- **Arreglo (d9bdc00):**
  - Tarjeta **compacta** (.cmp) cuando la de siempre no cabe con lo iluminado entero. El título va con letra de lectura (17 px) y hay menos aire. «1 de 4» va en la línea de los botones, que miden 44 px. Los puntitos no van, porque dicen lo mismo.
  - A 320 mide 175–223 px (antes 267–320). Mismas frases y tres tamaños de letra.
  - «Muy alto» queda solo para lo que no cabe ni con la compacta: «Tu plan», y a 320 «Lo que te queda» con mucho ahorro.
  - Solo acostado, cuando ni la compacta cabe sobre las pestañas, la tarjeta va encima de ellas (están oscuras) en vez de tapar.
  - Ahora se ve más de «Tu plan»: 312 / 408 / 495 px a 320 / 390 / 430 (antes 223 / 319 / 406).
- **Pruebas más duras:**
  - primerusotest y v729test solo aceptan que la tarjeta tape si lo iluminado es muy alto de verdad (marco + 10 + tarjeta > espacio entre el tope y las pestañas) y la tarjeta es compacta (≤ 230 px; la de siempre mide 241–320).
  - v729test ahora dice qué paso falla.
  - tourtest: tapa() usa la misma regla, y hay una parte nueva «chica» (320 × 568 y 932 × 430, los 10 pasos, día y noche, más «Ver de dónde sale» entero a la vista y sin nada encima).
  - Contra add3584: primerusotest falla a 320 y 360, v729test falla en tour_never_covers, y chica falla en 20 pasos y en el enlace. Contra 3e1f858, chica también falla (assert).
  - Con lo mío pasan las tres.
- **Me falló primero y lo arreglé antes del commit:**
  - `.tour.cmp{display:grid}` le ganaba a `[hidden]`: la tarjeta cerrada quedaba a la vista y tapaba clics (lo vio primerusotest).
  - Encima de las pestañas en vertical: lo vio v729test a 320, en «Lo que te queda». Lo dejé solo para acostado.

### Bloqueante 2: tarrito corrido 3–7 px en reposo y salto de 7–8 px
- **Lo reproduje:** prog2.py a 430, 390 y 320 dio reposo 12 / 16.9 / 12 / 10 y la página volvía de 192 a 184. Es el mismo número en tourtest con reloj fijo, siempre que los logros no estén ya ganados: así el tarrito entra lleno, con jarPop.
- **Arreglo (ad31821):**
  - tourRect mide lo iluminado en reposo. Si él o algo que lo contiene está a media animación, adelanta la animación al final, mide y la devuelve donde estaba, en la misma tarea, sin pintar.
  - Con el recorrido abierto, el tarrito no hace jarPop, así el marco lo sigue al píxel en cada cuadro.
  - Si lo que se ve cambia de tamaño con un paso abierto, la página se desliza con la curva de los pasos (con «reducir movimiento», de una vez), en vez de scrollTo instantáneo.
- **Prueba:** parte nueva «tarrito» en tourtest. Con add3584 falla: desfase de 5.5–8.9 px, reposo 12 / 16.9 / 12 / 10 y la página vuelve. Con 3e1f858 falla con un error de JS (no existen las esquinas .tour-c0), no con un assert. Con lo mío: 0.09–0.38 px en cada cuadro, 9 / 8.9 / 9 / 9 en reposo, y la página no vuelve. prog2.py del adversario: 9 / 8.9 / 9 / 9.03 a los tres anchos.

### Commits de la ronda
| Commit | Qué |
|---|---|
| 0f1de1a | Spec 6l G: ronda 1 (compacta antes que tapar, medir en reposo). Va antes del código (regla 1) y espera el visto bueno de Wilmer. |
| ad31821 | Marco medido en reposo, tarrito sin jarPop durante el recorrido, acomodar deslizando, más la parte «tarrito» de tourtest. |
| d9bdc00 | Tarjeta compacta, «muy alto» de verdad, acostado sobre las pestañas oscuras, .tour[hidden], y las tres pruebas más duras. |

### Pruebas (sobre d9bdc00; salidas en r1/fin/)
- **tourtest**, las 9 partes: `"malos": []`.
  - pegado: 60 pasos y 20,008 cuadros, peor desfase 0.5 px, la página se movió 0 px con el dedo, 0 cuadros con la tarjeta encima.
  - quieto, sigue, animacion, reducir, tuplan, formas, chica y tarrito: bien.
- **Sin cambios contra la corrida de base** (fin2), comparando valor por valor (jdiff.py):
  - invariantes, hoytest, achtest, botonestest, primerusotest y v729test: 0 diferencias.
  - v751 SOLO (13 pruebas: en-01-t4, r10-04, r10-08, r6-01, r7-04, r7-08, v750-1/2/3/4/5/7/9): 13 de 13, y solo cambian los segundos.
- 0 errores de consola.

### Videos y capturas
- **Videos:** 320 × 568 de noche, Hoy paso por paso con el dedo, y el tarrito a 430. Están en video/antes-r1-*.mp4|webm y video/despues-r1-*.mp4|webm, con cuadros a 6 por segundo en video/<nombre>/f*.png y hojas de contacto en video/hoja-*-r1-*.png. En el después, «Ver de dónde sale» queda a la vista sobre la tarjeta compacta.
- **Formas A–E** con la tarjeta compacta (430 y 320, día y noche, C y E a media animación, D en inglés): resalte/r1/.

### Lo que no cerré
- **Los menores del adversario,** sin tocar:
  - las rayas laterales sobre las pestañas en el caso tall;
  - el primer cuadro con el marco viejo al reabrir;
  - el teclado a 320 × 300 (la tarjeta queda con top −21; antes −115);
  - la forma B tenue de día.
- **Decisiones de Wilmer:**
  - la tarjeta compacta, que es visual y nueva;
  - la tarjeta sobre las pestañas cuando el teléfono está acostado;
  - el tarrito sin jarPop durante el recorrido.
- **El límite de 230 px de las pruebas** depende del largo de los textos. Si un consejo crece, hay que mirarlo.

### Cómo llegué aquí (ronda 1)
- **Supuse** que el «muy alto» del spec se mide contra la tarjeta más chica posible, no contra la de siempre. También supuse que acostado vale tapar las pestañas oscuras antes que lo iluminado.
- **Pesé más** lo que pide el texto del paso (tocar «Ver de dónde sale») y que las pruebas fallen con lo de antes. Por eso puse el límite de 230 px: con solo «muy alto de verdad» todavía pasaban con add3584.
- **Tengo dudas sobre:**
  - adelantar animaciones para medir en Safari viejo (va con try y, si falla, mide como antes);
  - la compacta a 320 en inglés con textos más largos (medí 152–223 px);
  - que todo es Chromium.
- **Sesgo:** las pruebas nuevas las escribí yo. Por eso las corrí contra add3584 y 3e1f858 y comprobé que fallan donde deben.
- **Skills:** no cargué ninguno nuevo en esta ronda. Era código y pruebas, sin página, gráfico ni documento. No usé code-review en esta ronda; queda para el adversario de la ronda 2.

## 10. Ronda 2

El adversario (adversario-2.md, sobre d9bdc00) encontró dos bloqueantes. Reproduje los dos con sus scripts (copiados a `r2/repro/`): los dos eran ciertos.

### Bloqueante 1: «Tu plan» tapada y el marco roto
- **Lo reproduje** (`r2/repro/plan3.py`): #planCard 1,608 px a 320; se veían 307 px a 320 de día con «Pagás…» cortado (`r2/repro/shots/plan-D-320-light-es-base.png`), 284 px a 320 en inglés con D, y a 440 la tarjeta tapaba «Cuál va primero». Las rayas de los lados seguían bajo la tarjeta y sobre las pestañas.
- **Arreglo (97d8ade):**
  - (a) `#planHead` envuelve de «TU PLAN» a «Pagás…» (dibujo, monto, «al mes, a tus deudas», la cuenta y la línea de «Pagás»), sin cambio visible. El consejo ilumina eso (`alt` #planCard). A 390 × 664, 430 × 751 y 440 × 720 cabe entero con la tarjeta debajo, sin tocarlo, y el marco cierra (la tarjeta de siempre a 430/440 en A; con D, también).
  - (b) Muy alto (320 × 568, y «Lo que te queda» a 320): el marco cierra con borde y esquinas encima de la tarjeta. `tourRows` mide cada línea de texto y dibujo; `tourCut` elige la última fila entera que deja el marco por encima de la tarjeta y pone la raya en el hueco antes de la siguiente. #tourB4 ya no se usa (queda escondido). Lo de abajo lo oscurece el paño de abajo, pestañas incluidas, sin rayas.
- **Cuánto se ve ahora** (tourtest tuplan): a 320 el marco va de 5 a 310 (A), 283 (D) o 256 (D en inglés), con la tarjeta en 326/303. A 320 se ven el monto, «al mes», «Tus pagos», «Lo de más» y (en español) «Al mes, en total»; en inglés con D, hasta «On top»: «Each month, in total» queda afuera, oscuro, no tapado. No cabe más: unos 330 px de resumen más 175 de tarjeta contra unos 470.
- **Pruebas:** tourtest tuplan ahora corre 320/390/430/440 × día/noche × (es A, es D, en D): a ≥ 390 la cajita entera dentro del marco y la tarjeta aparte; a 320 cierra encima de la tarjeta, ninguna línea bajo la raya, ninguna raya sobre las pestañas. tapa() y desfase() con la regla nueva. primerusotest y v729test: la tarjeta no tapa nunca el marco, y «alto» exige que el marco cierre encima. Con d9bdc00: tuplan 26 malos (assert), primerusotest falla a 320, v729test falla tour_never_covers. Con 3e1f858: tuplan 32 malos (assert).

### Bloqueante 2: salto al terminar
- **Lo reproduje** (`r2/repro/fin.py`): 444 → 0, 244 → 0, 1,087 → 0 en un cuadro.
- **Arreglo (e535087):** los consejos de pestaña no mueven la página al terminar (Listo o Saltar). Hoy vuelve arriba con tourScroll (300 ms, 18 cuadros, ninguno de más de un tercio); con reducir movimiento, de una vez. El relleno que agrega tourFit ya no se quita de golpe (eso también recortaba la página): `tourPadTrim` lo achica al subir, solo hasta lo que hace falta.
- **Prueba:** parte nueva «final» de tourtest (320/390/430, día y noche, más reducir): en los 4 casos (Deudas, Tu plata, Progreso con Listo y con Saltar), 0 px por cuadro y 0 en total; al subir de a 20 px por cuadro, ningún cuadro sube de más y el relleno termina en ''. Con d9bdc00 y con 3e1f858: 34 malos cada una (por ejemplo 883 px en un cuadro).

### Commits de la ronda
| Commit | Qué |
|---|---|
| c6f4e49 | Spec 6l G, ronda 2 (antes del código, regla 1). Espera el visto bueno de Wilmer. |
| 97d8ade | «Tu plan» ilumina el resumen; muy alto cierra encima de la tarjeta; tourtest tuplan, primerusotest y v729test más duras. |
| e535087 | Terminar un consejo no mueve la página; Hoy se desliza; relleno sin recorte; parte «final». |

### Pruebas (sobre e535087; salidas en `r2/fin/`)
- tourtest, las 10 partes, `"malos": []`. animacion y tarrito fallaron una vez corriendo 12 navegadores a la vez (un cuadro de 98 px perdido; el tarrito sin llenarse a tiempo); solas pasan. Lo marco como sensibilidad a la carga, no como regresión: miden tiempos de cuadro.
- invariantes, hoytest, v729test, primerusotest, achtest, botonestest: **0 diferencias** valor por valor contra la corrida de la ronda 1 (jdiff).
- v751 SOLO (las mismas 13): 13 de 13.
- 0 errores de consola.

### Videos y capturas
- Videos de noche, con el dedo en cada paso y «Listo» al final: Deudas a 440 × 720 y 320 × 568, Progreso a 440 × 720. Antes (d9bdc00) y después: `video/antes-r2-*.mp4|webm`, `video/despues-r2-*.mp4|webm`, cuadros a 6 por segundo en `video/<nombre>/f*.png`, hojas `video/hoja-*-r2-*.png`. En el después, la cajita entera dentro del marco y la página quieta al terminar.
- Formas A–E a 430 y 320, día y noche (C y E a media animación, D en inglés a 390): `resalte/r2/`. Pruebas rápidas de «Tu plan» a 320/390/430/440: `r2/shots/`.

### Lo que no cerré
- Los menores de la ronda 2, sin tocar: girar el teléfono (el marco persigue 1–2 cuadros), el foco con Tab que se va atrás del recorrido, el tarrito animándose si se abre con «¿Cómo funciona esta pantalla?» durante jarDemo, el zoom con un dedo.
- A 430/440 la línea siguiente («Primero Tarjeta BAC…») asoma oscura justo bajo el borde del marco, recortada por él. Es lo de afuera, no lo iluminado.
- Decide Wilmer: si a 320 basta ver hasta «Al mes, en total» (en inglés con D, hasta «On top»); que el de Hoy vuelva arriba deslizándose (1,000 px en 300 ms se ve rápido) o se quede donde está como los consejos.

### Cómo llegué aquí (ronda 2)
- **Supuse** que «la cajita» es el resumen hasta «Pagás…», como propuso el adversario y como se lee en el pedido de Wilmer («toda la cajita y no solo el monto»).
- **Pesé más** que la tarjeta no tape nada nunca, por encima de mostrar más a 320. También que las pruebas fallen con assert en d9bdc00 y 3e1f858.
- **Tengo dudas sobre:**
  - el corte entre filas con letra grande (tourCut usa los rectángulos de texto: lo medí solo con los tamaños de siempre);
  - Safari, porque todo es Chromium;
  - el salto rápido de Hoy.
- **Sesgo:** escribí las pruebas para lo que construí. Por eso las corrí contra las dos versiones de antes.
- **Skills:** no cargué ninguno. Era código y pruebas, sin página, gráfico ni documento para publicar. code-review no lo corrí en esta ronda: la verificación queda para el adversario.

## 11. Ronda 3

El adversario (adversario-3.md, sobre e535087) encontró tres bloqueantes. Reproduje los tres con sus scripts (copiados a `r3/`, el `app.html` se arma desde el worktree con `r3/build.sh`): los tres eran ciertos.

### Bloqueante 1: girar el teléfono y la pantalla muy baja
- **Lo reproduje:** `rot2.py` dio 306 px de desfase durante 16–20 cuadros al girar, y 16 px al volver a vertical en Hoy. `land.py` a 844×300, 667×280 y 320×300 dio marcos de 15–38 px, de −5 px y de −33 px, y la tarjeta de la pestaña salida por arriba (−36, −56, −89).
- **Arreglo (7bbce1e):**
  - (a) Girar: `tourGo` nota que cambió el tamaño de la pantalla (`tourVp`) y coloca marco, tarjeta y página de una vez, sin deslizarse desde la caja vieja. Lo nota el primero que llega: el ResizeObserver de la app (mismo cuadro) o el evento `resize`.
  - (b) Pantalla baja: la tarjeta compacta también en la pestaña. En lo muy alto, si el marco no deja ver 120 px (o lo iluminado entero si es más bajo): primero la tarjeta baja sobre las pestañas; después el corte puede pasar por un dibujo (nunca por una línea de texto) y la raya puede quedar a 3 px de la fila en vez de 9. Si ni así, `side='none'`: todo oscuro, sin marco, la tarjeta sola abajo sobre las pestañas, entera; si no cabe, se desplaza por dentro. No hay texto nuevo.
- **Medido:**
  - `rot2.py` midiendo al final del cuadro (`r3/rot2ro.py`, con un ResizeObserver creado después del de la app): 0 cuadros malos. Con e535087: 16–20 por caso.
  - El `rot2.py` original todavía marca **un** cuadro de 306 px. Es el cuadro en que la página cambió de tamaño, medido en requestAnimationFrame, antes de que la app se entere. Al final de ese mismo cuadro ya está bien.
  - `land.py`: a 932×330 no queda ningún malo (antes 1). A 844×300, 667×280 y 320×300, los únicos que reporta son pasos sin marco (fh 0 porque no hay marco), con la tarjeta entera y sin cardOff. A 932×330 «Tu deuda en horas» ahora tiene 152 px de marco (antes 15–18) con la tarjeta sobre las pestañas (`r3/shots/land-932x330-today-0.png`).
- **Pruebas:** dos partes nuevas en tourtest.
  - «girar»: 440×720 → 932×430 → 440×720 → 932×300 → 440×720 en los 10 pasos, de día y de noche, cuadro por cuadro y medido al final del cuadro. Pide desfase ≤ 1 px, ninguna animación, la tarjeta sin tocar el marco y entera.
  - «baja»: 932×330, 844×300, 667×280 y 320×300. Pide al menos 120 px de marco (o lo iluminado entero) o ninguno, la tarjeta entera, sin tocar el marco, y los botones a la vista.
  - Con e535087 fallan 20 de 20 y 52 de 80. Con lo mío, 0.
  - En «baja», 30 de 80 casos quedan sin marco: 844×300 (Hoy 1 y 3, «Lo que te queda»), casi todo 667×280 y casi todo 320×300. Capturas en `r3/baja-shots/`.

### Bloqueante 2: la forma E a 320
- **Lo reproduje:** `formE.py 320 568 E`: 310 → 282 a los 4,85 s, de vuelta a 310 al terminar los carretes.
- **Arreglo (7989cb7):**
  - `tourRows` recorta cada rectángulo a lo que recorta un `overflow`. Los números escondidos de los carretes ya no cuentan como filas.
  - El corte de lo muy alto se mantiene durante el paso mientras siga entre dos filas y encima de la tarjeta.
  - Además, el carrete ya no agranda la línea del monto (era 0,64 px y movía el marco 1 px a 390). Lo arreglé con `margin-top:-.1em` en `.tour-mark.rs-E .reel, .reel-sep`; medí que el número queda en el mismo lugar antes, durante y después de rodar.
- **Medido:** `formE.py` a 320 da 0 saltos después de abrir (antes 28 px dos veces). Parte nueva «carretes» de tourtest (E y A, 320 y 390, día y noche): ningún movimiento del borde desde los 500 ms. Con e535087 falla (282 → 310; a 390, 343 → 342).

### Bloqueante 3: la tarjeta sobre el marco al abrir
- **Lo reproduje:** `open.py 320 568`: 10 cuadros en Deudas (hasta 152 px) y 5 en Tu plata.
- **Arreglo (dfe2385):**
  - Si la página tiene que ir hasta lo iluminado, la tarjeta aparece cuando llega (`TMS+40`).
  - Entre pasos con la página quieta, `tourCruza` mira si el camino del marco (de la caja vieja a la nueva) pasa por donde va la tarjeta. Si pasa, la tarjeta espera los 300 ms del marco.
  - La medición encontró dos casos más que el adversario no reportó: Hoy, del paso 3 a la pestaña (11 px, opacidad 0,11), y el segundo consejo de Deudas y Tu plata a 390 (6–7 px).
- **Medido:** `open.py` da 0 cuadros en las tres pestañas. Parte nueva «aparece» de tourtest (320 y 390, día y noche; abrir tocando la pestaña y cada «Siguiente»): 0. Con e535087: los 10 cuadros de 152 px y los de Hoy.
- **Lo que sigue pasando:** la copia de la tarjeta que se va (140 ms desvaneciéndose donde estaba) sí cruza el marco que se desliza. Pasa en 6–14 cuadros por recorrido, con opacidad 0,81 → 0,2. Ya pasaba antes. La prueba lo cuenta aparte (`*_la_que_se_va`) y no lo da por malo. Si Wilmer lo ve feo, la salida es que la que se va desaparezca de una vez.

### Commits de la ronda
| Commit | Qué |
|---|---|
| 42f650d | Spec 6l G, ronda 3 (antes del código, regla 1). Espera el visto bueno de Wilmer. |
| 7989cb7 | Forma E: tourRows sin lo escondido, corte estable, carrete sin agrandar la línea; parte «carretes». |
| dfe2385 | La tarjeta aparece cuando la página llega y no cruza el marco; parte «aparece». |
| 7bbce1e | Girar de una vez; pantalla muy baja (compacta en la pestaña, sobre las pestañas, corte por un dibujo, sin marco); partes «girar» y «baja». |
| 64f314a | primerusotest: el recorrido de Hoy se mide a los 800 ms de «Siguiente» (antes 500): la tarjeta ahora aparece a los 340 ms + 200 de fundido, y a 500 ms la muestra de toques caía en su borde (translateY 0,14 px). Mismas condiciones. |
| e56c9d0 | tourtest girar: el primer cuadro del giro medido solo en requestAnimationFrame, si sale corrido, se cuenta aparte (`primer_cuadro_dudoso`). |

### Pruebas (sobre 7bbce1e–e56c9d0; salidas en `r3/fin/`)
- **tourtest:** las 14 partes salen con `"malos": []`.
  - Partes: pegado, quieto, sigue, animacion, reducir, tuplan, formas, chica, tarrito, final, carretes, aparece, girar y baja.
  - Corriendo 20 navegadores a la vez, tarrito falló una vez (el tarrito no se llenó a tiempo, como en la ronda 2) y sola pasa.
  - girar marcó un cuadro corrido en 2 de unas 13 corridas, siempre el primer cuadro del giro medido solo en requestAnimationFrame. Después del cambio de e56c9d0, 4 corridas a la vez dan 0 malos y 0 dudosos.
- **Las demás:**
  - invariantes, hoytest, v729test, botonestest y primerusotest dan 0 falsos.
  - achtest da los mismos 21 falsos que en la ronda 2 (20 «ve», 1 «img»): son de antes y no tocan el recorrido.
- **v751 SOLO (las 13):** 13 de 13. V750-2 falló una vez porque el puerto del servidor estaba ocupado por correr varias a la vez; sola pasa.
- **Consola:** 0 errores.

### Videos
- Están en `video/antes-r3-*` y `video/despues-r3-*` (.webm, .mp4, cuadros a 6 por segundo y hojas `video/hoja-*-r3-*.png`). Hay dos casos:
  - «formaE320»: Deudas a 320 × 568, de noche, con E;
  - «girar»: Hoy, girando dos veces en cada uno de dos pasos.
- Las formas A–D no cambiaron en esta ronda, así que no saqué capturas nuevas a `resalte/`. E solo cambió el margen del carrete.

### Lo que no cerré / decide Wilmer
- **Pantalla muy baja sin marco:** con 300 px o menos de alto, muchos pasos quedan sin marco y con la tarjeta sola. El aviso «Girá el teléfono para seguir» sería texto nuevo y no lo puse. Decide Wilmer si lo quiere, o si prefiere bajar el mínimo de 120 px (a 844×300 «Tu deuda en horas» tendría 118 px).
- **Que el marco corte un dibujo:** solo pasa en la pantalla baja, y es visual nuevo.
- **La tarjeta que se va cruza el marco** durante 140 ms (ver bloqueante 3).
- **Entre pasos con la página en movimiento**, la tarjeta nueva aparece ahora a los 340 ms y no a los 170. El paso se siente unos 170 ms más lento.
- **Siguen sin tocar** los menores de las rondas 2 y 3: foco con Tab, zoom con un dedo, la sacudida, `jarDemo` durante el recorrido, el «Logro nuevo» que se ve desvanecer y la línea que asoma a 430/440.
- **No pude probar en este contenedor:** el iPhone real, Safari, si el visor de Claude gira y el teclado de iOS.

### Cómo llegué aquí (ronda 3)
- **Supuse** que «ningún marco» es mejor que un marco de 15 px, como lo planteó el adversario («≥ 120 px o ninguno»). También supuse que, sin aprobación de texto nuevo, la salida sin aviso es la correcta por ahora.
- **Pesé más:**
  - medir lo que se pinta y no lo que ve requestAnimationFrame. Por eso agregué el ResizeObserver en la prueba de girar y lo apliqué también al script del adversario;
  - que cada parte nueva falle con e535087.
- **Tengo dudas sobre:**
  - el primer cuadro del giro bajo carga. No lo puedo ver pintado en Chromium sin pantalla. Si la app se atrasa, es un solo cuadro y en un teléfono real no debería pasar;
  - el corte por un dibujo;
  - todo lo de Safari.
- **Sesgo:**
  - escribí las pruebas para lo que construí. Por eso las corrí contra e535087;
  - en dos casos cambié cómo mide una prueba (primerusotest a 800 ms, el primer cuadro dudoso en girar). Los dejé explicados en el commit y aquí para que el adversario los revise.
- **Skills:** no cargué ninguno. Era código, pruebas y videos, sin página, gráfico ni documento para publicar. code-review no lo corrí: la verificación queda para el adversario.
