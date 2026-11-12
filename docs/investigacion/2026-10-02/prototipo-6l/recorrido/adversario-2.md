# Adversario del recorrido, ronda 2 (proto/tour @ d9bdc00)

Veredicto: **NO pasa**. Hay dos bloqueantes. El arreglo de fondo (quieto y pegado) aguanta todo lo que le tiré. Lo que falla es lo que Wilmer va a ver primero: «Tu plan» y el salto al terminar un consejo.

Material en `adv-r2/`:
- `probe.py`: la matriz, ahora a 320×568, 390×664 y 440×720. 440×720 es lo que medí de los cuadros de Wilmer: el visor de Claude en el 17 Pro Max deja la app en unos 440×720.
- `plan.py`: «Tu plan» con las formas A–E. `fin.py`: el final de cada consejo. `rot.py`: girar el teléfono y el teclado. `focus.py`: Tab. `prog.py` y `jar*.py`: el tarrito.
- Capturas en `adv-r2/shots/`.
- Todo corre igual que el artefacto: visor > página con la barra «Prototipo» > iframe aislado `app.html` (armado desde HEAD sin service worker ni manifiesto).

Antes de probar miré los cuadros de Wilmer: hoja a-01, el marco se queda atrás al bajar; hoja b-02, «₡520,000» iluminado con la tarjeta tapando el resto.

## Lo que aguanta (medido con requestAnimationFrame, cuadro por cuadro)
- **Matriz de 18 casos**: 3 tamaños × día y noche × «El de siempre», «Tarjeta cara» y persona nueva (una deuda, la tarjeta del nombre arriba). En cada paso de los 4 recorridos:
  - 4 arrastres táctiles con inercia (rápido, lento, muy rápido, hacia abajo);
  - `synthesizeScrollGesture` táctil y de ratón;
  - rueda.
- **Resultado de la matriz:**
  - La página se movió **0 px** en todos los pasos.
  - Desfase entre el marco y lo iluminado en reposo: **≤ 0,5 px**. La única excepción es la del tarrito (menores).
  - La tarjeta no tapó nada en los pasos below, above y tab.
  - Sin scroll horizontal.
- **«Siguiente» con un arrastre a los 90 ms de la animación**: llega pegado, ≤ 0,5 px, sin tapar.
- **Pruebas que corrí yo**: `tourtest` partes tuplan, chica, tarrito, quieto y formas. Las cinco salen con `"malos": []` y exit 0.
  - `primerusotest` y `v729test` solo aflojan para el caso «muy alto» de verdad, con la tarjeta compacta (≤ 230 px), como dice el spec. No veo otra prueba debilitada.
- **Teclado** (320×300): la tarjeta queda dentro (top 6). Al quitarlo vuelve a below, pegada.
- **Formas A–E**: se ven de día y de noche. B sigue tenue de día.
- **Consola**: 0 errores de la app. El único 404 es el favicon de mi servidor.
- **«Más abajo»**: escondido durante el recorrido.

## BLOQUEANTES

### 1. «Tu plan»: la tarjeta del recorrido sigue tapando la tarjeta del plan, y el marco se ve roto
Es la misma queja de Wilmer («la tarjeta tapa el resto de la tarjeta del plan»), ahora con la tarjeta entera iluminada.
- **Cuánto se ve** (`plan.json`):
  - #planCard mide 1,310–1,672 px.
  - Se ven 459 px a 440, 403 a 390 y 307 a 320. El resto va debajo de la tarjeta del recorrido.
  - A 320 de día, «Pagás ₡520,000 al mes…» queda **cortado a media línea** bajo el borde de la tarjeta (`shots/plan-D-320-light-es-base.png`).
  - A 320 en inglés con la forma D, la etiqueta ocupa dos líneas y **«Monthly total» queda tapado** (`shots/plan-D-320-dark-en-base.png`).
  - A 440 se ve hasta «Primero Tarjeta BAC…», y la tarjeta tapa «Cuál va primero» (`shots/plan-A-440-dark-es-base.png`).
- **El marco no cierra**: las dos rayas de los lados siguen por debajo de la tarjeta y **por encima de la barra de pestañas hasta el borde de la pantalla**. Se lee como un marco roto, que es justo lo que Wilmer se quejó.
- El spec 6l G permite el caso «tall». Wilmer pidió otra cosa: «que muestre toda la cajita».
- **Cómo arreglarlo:**
  - (a) Iluminar «la cajita»: el resumen de TU PLAN hasta «Al mes, en total» y «Pagás…», envuelto en su propio elemento. A 390 y 440 cabe entero con la tarjeta compacta debajo, sin tapar, y el marco cierra.
  - (b) Donde ni eso cabe (320×568: unos 330 px de resumen + 28 + 175 de tarjeta, contra unos 470 disponibles), cerrar el marco con su borde de abajo justo encima de la tarjeta, con las esquinas redondas. Que las rayas no bajen sobre las pestañas. Y cortar lo iluminado en el límite de una fila, no a media línea.
  - Ajustar `tourtest` tuplan y el caso «alto» de primerusotest y v729test a eso.

### 2. Salto al terminar cada consejo
Al tocar «Listo» en el último paso de Deudas, Tu plata o Progreso, la página **salta de golpe a arriba en un solo cuadro**:
- Deudas: 444 → 0.
- Tu plata: 244 → 0.
- Progreso: 1,087 → 0.

Viene de `endTour`: `if(done&&!lit)window.scrollTo({top:0,behavior:'instant'})`, y además se quita el `paddingBottom` que puso `tourFit`. Ya estaba antes de este arreglo. Aun así es justo el «vuelve de golpe» del video y el «sin saltos» del spec G, y Wilmer lo va a ver en cada pestaña.

**Cómo arreglarlo**: en los consejos de pestaña, dejar la página donde está. Para Hoy, si hace falta volver arriba, que sea con la misma curva de 300 ms (`tourScroll`). Quitar el relleno de abajo solo cuando no mueva la página. Agregar a `tourtest` una parte «final» que mida que `scrollY` no cambie más de 2 px por cuadro al terminar.

## Menores / decisiones
- **Girar el teléfono**: al pasar de 430 a 932×430 (y de vuelta a media animación), el marco queda **316 px corrido 1–2 cuadros** y después se desliza 300 ms hasta lo iluminado (`rotrec.json`). En el iPhone la animación de giro probablemente lo tape, pero es un marco que persigue. Mejor colocarlo de una vez en el `resize` y deslizar solo la página.
- **Foco con Tab (teclado o lector de pantalla)**: el foco entra al contenido de atrás. La página va a 0 o a 804, lo iluminado y la tarjeta del recorrido quedan **fuera de la pantalla**, y las flechas y la rueda están bloqueadas. Solo se sale con Tab o Escape (`focus.py`). Arreglo: con un paso abierto, devolver el foco a la tarjeta si se va fuera de ella y de lo iluminado (por ejemplo, con `inert` en lo demás).
- **Tarrito en movimiento bajo el marco**: si el recorrido de Progreso se abre mientras corre `jarDemo` (el tarrito se llena, rebosa, sale a la derecha y cae otro), el tarrito **sale del marco** y el marco queda **vacío** unos 0,6 s; la tarjeta llega a tapar 4–6 px (`shots/prog-hoja.png`). Por el camino normal (tocar la pestaña) no pasa, porque abrir el consejo vuelve a dibujar y corta la animación (`jarP.py`, 0 cuadros malos). Pasa si se abre con «¿Cómo funciona esta pantalla?» durante la animación. Arreglo: al abrir el recorrido, terminar `jarDemo` (dejar el nivel final) o esperar a que termine.
- **La sacudida en cada intento de bajar**: Wilmer pidió «que las cajas no se muevan tanto». Que lo decida él en el teléfono.
- **Zoom**: con dos dedos se puede acercar, pero después un dedo no mueve la vista acercada mientras haya un paso abierto. Hay que alejar con dos dedos.
- **Forma D en inglés a 320**: la etiqueta va en dos líneas y empuja la cuenta debajo de la tarjeta (ver bloqueante 1).
- **Del iPhone, sin poder cerrarlo aquí**: si `preventDefault` en `touchmove` dentro del iframe anidado del visor de Claude frena el gesto en iOS (ni el desplazamiento táctil sintetizado ni el de ratón de Chromium mueven la página, así que la prueba usa `dispatchTouchEvent`).
- El constructor dejó commits en `proto/tour` (d9bdc00 y anteriores). Yo no hice ninguno.

## Cómo llegué aquí
- **Supuse**:
  - que el visor de Wilmer mide unos 440×720 (lo medí de sus cuadros: la app va de unos 184 pt a unos 904 pt en una pantalla de 440 pt);
  - que «la cajita» es el resumen de la tarjeta del plan, no sus 1,300 px.
- **Pesé más** lo que Wilmer dijo con sus palabras sobre lo que el spec permite («tall»), y que cada salto que se ve cuenta, aunque viniera de antes.
- **Dudas**:
  - Todo esto es Chromium, no Safari.
  - El arreglo (b) a 320 es un compromiso: a 320×568 no cabe el resumen y la tarjeta juntos.
  - El tarrito solo choca por un camino poco común.
- **Sesgo**: como adversario busqué romperlo. Por eso dejé escrito lo que aguanta, que es casi todo lo del desplazamiento.
- **Skills**: no cargué ninguno. Era revisión y medición, sin página, gráfico ni documento. `code-review` no aplicaba a la tarea de romper en el navegador.
