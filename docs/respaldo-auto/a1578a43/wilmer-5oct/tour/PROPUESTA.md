# Recorrido: que se mueva solo y se quede quieto (propuesta, 5 oct)

Frente: tour. Base: lo que probaste (prototipo v7.55, `proto/l-cambiar` @ e6f8b37). No toqué la app ni el repo: todo es una copia en el scratchpad.
**Nada de esto está comprobado en iPhone.** Lo único del iPhone son tus dos grabaciones del recorrido.

---

## Para Wilmer (corto)

**Lo que vi en tus videos** (cuadro por cuadro, 8 por segundo):
- **Paso 1 (2:30, del segundo 1,5 al 2,6):** con el dedo, la página se corrió más de media pantalla. El marco siguió pegado a «Tu deuda, en horas», pero se fue para abajo, las pestañas quedaron iluminadas y la tarjeta del paso se salió de la pantalla. Después volvió sola.
- **Paso 2:** solo se ilumina «Ya pagué». El monto y la tarjeta quedan arriba, fuera de la vista. Bajaste con el dedo para verlos (del 5,1 al 5,9) y la página se quedó corrida.
- **«Siguiente» ya mueve la página sola,** pero dura 300 ms. Es tan rápido que casi no se nota.

**Por qué se mueve:** hoy la app le pide al teléfono «no muevas la página» cada vez que el dedo arrastra. Chromium obedece. Tu iPhone, dentro del visor de claude.ai, no obedeció. No sé la causa exacta. Lo más probable es el marco (iframe) en el que el visor mete la app. **La lección: no depender de que el teléfono obedezca. Que no haya nada que mover.**

**Lo que propongo** (prototipo hecho, capturas abajo):
1. **Quieta de verdad.** Al abrir un paso, la página se fija donde está. No hay nada que desplazar, aunque el teléfono ignore el pedido.
2. **Se mueve sola, y se nota.** «Siguiente» lleva la página hasta lo siguiente en 0,45–0,7 s (hoy 0,3). Lo oscuro y el marco viajan con ella. La tarjeta del paso aparece cuando llegó.
3. **«Saltar» aclara.** Lo oscuro y la tarjeta se desvanecen en 0,2 s. La página se suelta sin brinco. En Hoy, después sube despacio hasta arriba, como ya hace. (Si preferís que se quede donde está, es un cambio de una línea.)
4. **Paso 2: la tarjeta entera** de «Tu próximo pago», con el monto. **Un puntito blanco «toca» «Ya pagué»**, como en una grabación con toques: aparece, se hunde, sale un anillo y se va, cada 2,4 s. El botón se hunde con él. Va a la derecha de la palabra, para no taparla.
5. Si tocás «Ya pagué» de verdad, se abre la hoja como hoy. Al cerrarla, el recorrido sigue en el paso 3 **desde donde estás**, sin subir arriba (es el arreglo 7 de la lista, «brinco»).

**Opciones**
- **A (recomendada):** las 5 cosas. El puntito se repite mientras el paso esté abierto.
- **B:** igual, pero el puntito toca 3 veces y se queda quieto encima del botón.
- **C:** solo «quieta de verdad» (1 y 3). Sin tarjeta entera ni puntito.

**Texto nuevo:** ninguno. Opcional, si querés menos palabras en el paso 2 (con el puntito ya se entiende):
- ES: «¿Ya pagaste en el banco? Tocá «Ya pagué».» (hoy: «¿Hiciste el pago en el banco? Tocá «Ya pagué». Así baja tu deuda aquí.»)
- EN: «Paid at the bank? Tap “I paid”.» (hoy: «Made the payment at the bank? Tap “I paid”. That lowers your debt here.»)

**Cómo probarlo en tu iPhone (2 minutos, en el enlace de prueba):** en cada paso intentá bajar con el dedo (no debe moverse); tocá «Siguiente» (la página viaja sola); mirá el puntito del paso 2; tocá «Saltar» (se aclara y ya podés bajar). En el visor de Claude y en la app instalada.

**Imágenes** (una por cosa, un teléfono encima del otro, se leen sin zoom):
- `capturas/1-paso1-quieto.png` — Antes: el dedo corre la página (lo de tu video). Después: el mismo dedo, no se mueve.
- `capturas/2-paso2-puntito.png` — Antes: solo «Ya pagué». Después: la tarjeta entera y el puntito.
- `capturas/3-siguiente-1de2.png` y `capturas/4-siguiente-2de2.png` — «Siguiente» en 4 cuadros (cámara lenta ×8 solo para la foto).
- `capturas/5-paso2-320-y-dia.png` — 320 px de noche y 390 de día.
- `capturas/6-recorrido-despues.mp4` — el recorrido de Hoy a velocidad real (16 s, Chromium).

---

## Detalle (para quien construya)

### 1. Qué hace hoy el motor (e6f8b37) y qué no

| Lo que pide Wilmer | e6f8b37 | Falta |
|---|---|---|
| La página se mueve sola hasta lo que explica | Sí. `tourFit` sube lo iluminado y `tourScroll` viaja 300 ms (curva .25,.8,.25,1) | Que se note: 300 ms es muy corto |
| Se oscurece todo menos eso | Sí. 4 paños oscuros (`#tourB0–3`, `rgba(12,15,24,.62)`), esquinas y rayas `--cta`, todo en la página (`position:absolute`, «quieto y pegado», 6l G) | — |
| Quieta, que no se pueda mover | Solo bloquea el dedo: `touchmove` con `preventDefault` (`tourLock`). En Chromium, 0 px. **En el iPhone de Wilmer, no** (video) | Un bloqueo que no dependa del dedo |
| «Saltar» libera y aclara | Libera (`tourLock(false)`). Lo oscuro desaparece de golpe. El de Hoy vuelve arriba deslizándose | El fundido |
| «Siguiente» mueve solo e ilumina | Sí (`tourGo('step')`: marco con `transform` 300 ms, la tarjeta vieja se desvanece y la nueva aparece al llegar) | Más largo |
| Paso 2: toda la tarjeta y un puntito que toca | Ilumina `#view [data-action=pay]` (solo el botón). No hay puntito | Las dos cosas |
| Volver de la hoja de «Ya pagué» | `startTour` hace `render()` y `scrollTo(0)`: la página salta arriba y vuelve a bajar (brinco, medido: pasa por y=0) | 6l S arreglo 7 |

Lo que ya funciona bien y no se toca: el marco pegado a lo iluminado (en los cuadros que miré no se separó), la tarjeta que nunca tapa (debajo, encima, o «muy alto» con la compacta), las pestañas oscurecidas, tocar fuera sacude la tarjeta, el foco en «Siguiente».

### 2. Por qué el iPhone movió la página (hipótesis, no comprobada)
- Lo grabado es Safari → claude.ai → visor → la app en un iframe de otro dominio (la barra «Prototipo» va adentro).
- El bloqueo actual depende de que Safari espere a la app en cada `touchmove` y respete `preventDefault`. Hay reportes de que en iOS eso no siempre alcanza (fuentes 3–5). Con el iframe del visor, en tu iPhone no alcanzó.
- La vuelta sola del paso 1 (2,4–2,6 s) es probablemente la app: un cambio de tamaño (`ResizeObserver` de `#view`) llamó a `tourGo()`, que vio lo iluminado fuera de lugar y lo trajo con `tourScroll`. En el paso 2 lo iluminado seguía a la vista con su tarjeta y por eso la página se quedó corrida. Encaja con los cuadros; no lo puedo medir sin el iPhone.

### 3. El cambio (prototipo: `parche.py` sobre la copia; cada texto reemplazado aparece una vez)

**Página quieta (tres capas, de la más fuerte a la más débil):**
1. `tourFreeze()` al abrir cada paso: `body{position:fixed;top:-Y;left:0;right:0;width:100%}`. El documento queda del alto de la pantalla: **no hay nada que desplazar**, obedezca o no el teléfono. `tourThaw()` en `endTour`: quita el estilo y `scrollTo(Y)` en el mismo cuadro (medido: 0 px de brinco). Solo `endTour` pone `tourI=-1` (revisado), así que todo cierre pasa por ahí.
2. `html.tour-lock body{touch-action:pinch-zoom}`: el dedo no arrastra; dos dedos sí hacen zoom. Si un iPhone viejo no entiende `pinch-zoom`, se ignora y queda la capa 1.
3. `overscroll-behavior:none` en `html` y `body` (Safari 16+) y el `touchmove` de hoy (`tourLock`), que se quedan.

**Una Y propia:** con el body fijo, `scrollY` vale 0. El recorrido usa `pgY()` (la Y fijada o `scrollY`), `pgSet(y)` (mueve el `top` o hace `scrollTo`) y `pgMax()`. Cambian `tourGeo`, `tourScroll`, `tourLay`, `tourFit`, `tourGo` (solo lecturas de `scrollY` y `scrollTo`). Las coordenadas de la capa no cambian: el body fijo es su nuevo bloque contenedor y está corrido −Y, así que `rect.top + pgY()` cae en el mismo lugar.

**Se mueve sola:** con la página fija, `tourScroll` anima el `top` del body con `element.animate` (la misma curva), creada en la misma tarea que las animaciones del marco: mismo reloj, mismo comienzo. Duración `tourDur` = 380 ms + 0,35 ms por px, entre 450 y 700 ms (el paso 1→2 de Hoy da 514 ms); el marco usa el mismo `tourDur`. Ya no hace falta el «vuelo» (capa fija mientras viaja): la capa va dentro del body que se mueve. Si «Siguiente» corta un viaje a medias, la página se queda donde iba (lee el `top` animado) y sale de ahí. Con «reducir movimiento»: salta, sin viaje (como hoy).
- Lección del prototipo: la primera versión movía la página con `requestAnimationFrame` y el marco con `element.animate`. Arrancaban con un cuadro de diferencia y el borde del marco retrocedía hasta 34 px al empezar (`tourtest` «animacion», a 320 en Tu plata). Con los dos en `element.animate`: 0 retrocesos.

**Nunca queda trabada:** `try/catch` en `tourStep` (si algo falla con la página fija, `endTour` la suelta) y un vigilante en `visibilitychange` y `pageshow`. `falla.py` fuerza un error a mitad del paso: sin esto la página quedaba fija y sin paso; con esto, suelta.

**Saltar aclara:** `tourFade()` al empezar `endTour`: una copia de la capa y de la tarjeta (sin ids ni acciones, inerte, sin toques) se desvanece en 220 ms donde estaba; lo real se esconde de una vez como hoy. Con «reducir movimiento», nada.

**Paso 2:** `TIPS.today[1]` = `{sel:'#view .focus-card', alt:'#view [data-action=pay]', tap:'[data-action=pay]', …}`. La tarjeta entera cabe con la tarjeta del recorrido a 390 y 430. A 320 entra la regla «muy alto» que ya existe: el marco cierra bajo «Ya pagué» y «Ver los 3 pagos del mes» queda en lo oscuro (captura 5).

**El puntito (`tourTapDot`):** un `<i id="tourTap">` dentro de la capa (viaja con la página), `pointer-events:none`, `aria-hidden`. Círculo de 44 px blanco al 80 % con borde oscuro (`rgba(12,15,24,.45)`) y sombra: se ve sobre el botón lila de noche y el índigo de día. Un anillo (`::after`) que crece 1,7×. Keyframes de 2,4 s: aparece (1,35→1), se hunde (0,8), vuelve, se va. El botón real recibe `.tour-press` (escala 0,96 y un poco más oscuro) en el mismo momento. Empieza `tourDur + 450 ms` después de abrir el paso (cuando la página llegó y la tarjeta ya se ve). Va a la derecha de la palabra del botón (mide el texto con un `Range`), al menos al 70 % del ancho. Con «reducir movimiento»: el círculo y el anillo quietos y visibles, sin animación (la regla `*{animation:none}` no alcanza a `::after`: tiene su propia regla). Es un control de la interfaz, como el marco: **no es una ilustración** (regla 8), no usa la paleta del arte ni cambia tokens.

**6l S arreglo 7 (SW_BRINCO) va adentro:** `startTour(tb, from, keep)`; `tourBack` pasa `keep=true`, y si la pestaña es la misma no hace `render()` ni `scrollTo(0)`: el recorrido arranca donde está la página y viaja al paso 3.

**Interruptores:** como pidió Wilmer en 6l P («fácil de quitar»): `SW_QUIETA` (capas 1–2, Y propia), `SW_VIAJE` (450–700 ms), `SW_ACLARA` (fundido), `SW_PUNTITO` (tarjeta entera y puntito). Un commit cada uno. El prototipo no los tiene todavía.

### 4. 320 px, noche, día y las otras pestañas
- **320 × 568:** paso 2 «muy alto»: tarjeta compacta, marco cortado entre filas, puntito a la vista (captura 5). `tourtest` «chica» pasa (320 × 568 y acostado 932 × 430, día y noche, todos los pasos).
- **Noche y día:** el puntito blanco con borde oscuro se ve en los dos (captura 2 y 5). El oscurecido no cambia. A mirar en el teléfono: de día lo oscuro se ve gris (ya era así).
- **Deudas, Tu plata, Progreso:** el mismo motor. Medido con el bloqueo del dedo apagado (como tu iPhone): 0 px en los 6 consejos a 390 y a 320; el body se suelta al cerrar cada uno. El puntito sale solo en pasos con `tap` (hoy solo el paso 2 de Hoy). Se puede agregar al paso 3 («Tocá «Ver de dónde sale»») y al 4 (la pestaña Deudas); recomiendo esperar a ver el 2 con personas.

### 5. Medido (Chromium 1194, 390 × 664, el tamaño del visor; `quieto.py`, `otras.py`, `fade.py`)

| Prueba | Antes (e6f8b37) | Después |
|---|---|---|
| Dedo con el bloqueo del dedo apagado (imita tu iPhone), paso 1 | se corre **343 px** | **0 px** |
| Igual, paso 2 | **342 px** | **0 px** |
| Con el bloqueo puesto (Chromium) | 0 px | 0 px |
| Brinco al soltar (cerrar el recorrido) | 0 px | 0 px |
| Después de cerrar, el dedo baja la página | sí | sí |
| Volver de la hoja de «Ya pagué» | pasa por **y = 0** (brinco) | sale de 422 y viaja; nunca pasa por 0 |
| «Saltar» | desaparece de golpe | fundido 220 ms (a 90 ms: opacidad 0,28) |
| «Reducir movimiento», paso 2 | — | puntito visible (opacidad 1), 0 animaciones corriendo |
| Otras pestañas, 6 consejos × 390/320 | — | 0 px; body suelto al cerrar |
| Error forzado a mitad del paso (`falla.py`) | — (no fija nada) | primera versión: queda fija; final: se suelta |
| Errores de consola | 0 | 0 |

La prueba del dedo **falla con Antes y pasa con Después** (se vio fallar); `falla.py` falla con la primera versión del prototipo y pasa con la final. Las diseñé yo, igual que el cambio: falta que las revise otro (regla 12).

`tourtest.py` (la de 6l G) contra el prototipo final (`proto2`), por partes (`tourtest/resumen-final.txt`): **quieto, sigue, chica, tuplan, reducir, aparece y pegado pasan** (0 malos). **«animacion» falla, y es lo pedido:** el viaje dura 450–700 ms (la prueba espera 250–350) y cuenta los 2,4 s del puntito como una pieza del marco; **0 saltos**. La primera versión (`proto`, `tourtest/resumen.txt`) tenía además retrocesos del marco de hasta 34 px: de ahí salió el viaje sincronizado. No corrí el resto de la suite (~64 min; hay 18 pruebas más que abren el recorrido, entre ellas `hoytest`, `v729test`, `journey` e `invariantes`): falta antes de construir.

### 6. Cómo encaja con 6l S (arreglos 6 y 7, previstos para v7.57)
- **7 · SW_BRINCO:** queda resuelto aquí (punto 3). Un solo interruptor; si ya se construyó aparte en v7.57, se usa ese y se quita la parte de `startTour` del prototipo.
- **6 · SW_APOYADO** (el consejo no abre con el dedo apoyado; abre al soltar o a los 6 s): **sigue haciendo falta y va antes.** SW_APOYADO decide *cuándo* abre; esto decide *cómo* se queda quieto. Juntos: si el consejo abriera con el dedo encima, fijar la página corta la inercia de golpe (no hay qué desplazar) y se siente trabado; SW_APOYADO lo evita. Su «si al soltar lo iluminado quedó fuera, se trae» es el mismo viaje de aquí (`tourFit` + `tourScroll`).
- Orden sugerido: 6 → quieta → viaje → aclara → puntito, cada uno con su commit, interruptor y prueba que falle antes.

### 7. Riesgos
1. **Página fija para siempre** si algo falla entre fijar y soltar (la peor falla posible: no se puede bajar nunca). En el prototipo: `try/catch` en `tourStep` y vigilante en `visibilitychange` y `pageshow` (`falla.py` lo fuerza y pasa). Falta: el vigilante también en `render` y revisar cualquier camino nuevo que abra o cierre el recorrido.
2. **Safari sin instalar:** fijar el body puede mostrar u ocultar la barra de Safari y cambiar el alto; el recorrido ya se recoloca al cambiar el tamaño (girar). No medido.
3. **Visor de claude.ai:** con la app quieta, un arrastre podría rebotar la página de Claude entera (eso es de Claude, no de la app). `touch-action` debería evitarlo. Solo se sabe en el iPhone.
4. **Lo que lee `scrollY` mientras el recorrido está abierto** ve 0. Revisado: «Más abajo» está apagado con el recorrido; `tourPadTrim` no corre con un paso abierto; `tourMovio` solo cuenta movimiento. Igual hay que correr la suite completa.
5. **El puntito** puede distraer o parecer un botón. No se puede tocar (el toque va al botón). Probar con 5 personas; la opción B lo calma.
6. **Pruebas que esperan 300 ms** (`tourtest` «animacion») cambian a 450–700: cambio pedido, no regresión.
7. Las tres rondas anteriores del recorrido tuvieron bloqueantes al construir. Esto toca el mismo motor: revisión adversarial, `revisor-entrega` y `revisor-iphone` **antes** del enlace de prueba.
8. **Lo mismo pasa en Ajustes:** «el scroll en Ajustes también scrollea la pantalla de atrás» tiene la misma causa (el iPhone mueve la página de atrás de la hoja). `tourFreeze`/`tourThaw` sirven igual para las hojas (con `overscroll-behavior:contain` en `#sheet`). Avisar al frente de Ajustes para hacer una sola pieza.

### 8. Fuentes (y cuánto confío)
1. Mis mediciones en Chromium (este informe y `docs/investigacion/2026-10-02/prototipo-6l/recorrido/INVESTIGACION.md`). **Alta para Chromium; indirecta para iOS.**
2. Tus grabaciones del 5 oct, a 8 cuadros por segundo (`cuadros/a-hoja0.jpg`, `a-hoja1.jpg`, `zoom-a12-22.jpg`). **Alta** para qué pasó; no dicen por qué.
3. W3C public-webevents (2011): Safari sigue desplazando si un `touchmove` posterior no se cancela — https://lists.w3.org/Archives/Public/public-webevents/2011AprJun/0070.html . **Media-baja**: viejo; resumen del buscador.
4. React #20999: `preventDefault` en `onTouchMove` no frena el desplazamiento en iOS; con `addEventListener` y `passive:false` sí — https://github.com/facebook/react/issues/20999 . **Media**: reporte, otro contexto.
5. body-scroll-lock (README): en iOS bloquea con `touchmove`; no usa el body fijo porque «reinicia el desplazamiento» (aquí se evita guardando Y y volviendo con `scrollTo`) — https://github.com/willmcpo/body-scroll-lock . **Media-alta**: es código usado; leído con un resumidor.
6. Técnica del body fijo con `top:-Y` para iOS (resúmenes del buscador; las páginas estaban bloqueadas): https://www.jayfreestone.com/writing/locking-body-scroll-ios/ , https://css-tricks.com/prevent-page-scrolling-when-a-modal-is-open/ , https://pqina.nl/blog/how-to-prevent-scrolling-the-page-on-ios-safari/ . **Media**: no las pude abrir.
7. `overscroll-behavior` desde Safari 16 — https://webkit.org/blog/13691/webkit-features-in-safari-16-3/ y https://caniuse.com/css-overscroll-behavior . **Alta** (oficial y agregador).
8. `touch-action` completo desde iOS 13 — https://caniuse.com/css-touch-action ; un bug viejo de WebKit dice que solo `manipulation` (https://bugs.webkit.org/show_bug.cgi?id=133112). **Media**: se contradicen; por eso es la capa 2, no la 1.

### 9. Archivos (todo en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/wilmer-5oct/tour/`)
- `PROPUESTA.md` (este)
- `parche.py` — el cambio completo sobre la copia de e6f8b37 (escribe `proto/app/index.html`); `parche2.py` es el mismo y escribe `proto2/app/index.html`.
- `app-e6f8b37/` — la app que probaste (Antes). **`proto2/app/index.html` — el prototipo final (Después)**, del que salen las capturas y el video. `proto/app/index.html` quedó con la primera versión (sin fundido, sin viaje sincronizado, sin seguro): es la que corrió `tourtest` «proto-*».
- `capturas/1…5*.png`, `capturas/6-recorrido-despues.mp4`; capturas sueltas en `crudas/`.
- Pruebas: `quieto.py` y `quieto2.py` (Antes contra Después; fallan con Antes), `otras.py`/`otras2.py`, `fade.py`, `falla.py`, `correr-tourtest.sh` y `correr-final.sh` → `tourtest/` (`resumen.txt`, `resumen-final.txt`).
- Cuadros de tus videos: `cuadros/a/`, `cuadros/b/` y hojas `cuadros/*.jpg`.

### 10. Cómo llegué aquí
- **Supuse** que lo grabado a las 2:30 es e6f8b37 dentro del visor de claude.ai en Safari (barra «Prototipo», `claude.ai` arriba, barra de Safari abajo) y que el movimiento del 1,5 al 2,6 s es tu dedo (no hay marcas de toque en la grabación). Que la vuelta sola es la app (`ResizeObserver` → `tourGo`) es deducción, no medida.
- **Pesé más** tus cuadros que la investigación del 1 oct: esa midió «quieto» en Chromium y el video dice que en tu iPhone no se quedó quieto. Por eso elegí una técnica que no necesita que el teléfono obedezca.
- **Dudas:** todo lo de iOS (si `touch-action:pinch-zoom` se respeta, si el visor rebota, si la barra de Safari cambia el alto al fijar el body). La duración 450–700 ms y el puntito cada 2,4 s son mi criterio, no medidos con personas.
- **Sesgos:** preferir la solución que yo armé y probé; diseñé la prueba del dedo y el cambio yo mismo (falta otro revisor); la imitación del iPhone (apagar el bloqueo del dedo) es una aproximación, no Safari.
- **Skills:** revisé la lista. No cargué ninguno: el entregable es un `.md` para el orquestador con capturas PNG. `artifact-design` aplica si esto se publica como página para Wilmer; `dataviz` no (no hay gráfico).
