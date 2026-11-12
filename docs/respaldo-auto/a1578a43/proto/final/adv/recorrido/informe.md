# Adversario del recorrido, ronda 4: la unión (proto/union @ 17ec9cb)

**Veredicto: NO pasa.** Hay dos bloqueantes nuevos y los dos son del prototipo, no de v7.51:

1. Si el dedo ya está en la pantalla cuando se abre un consejo, la página baja igual. El consejo queda fuera de la pantalla y la persona se queda sin salida.
2. Cuando el recorrido vuelve después de tocar lo iluminado, la página salta arriba de golpe.

Lo demás aguanta: `tourtest` completo, las formas A–E, el doble toque, el teclado, la inercia entre pasos y el iframe del visor.

## Cómo probé

- **Armado:** igual que el artefacto. Visor > página con la barra «Prototipo» > iframe aislado `app.html`, armado desde el árbol de la unión sin service worker ni manifiesto. Para comparar, la v7.51 armada igual (`w/v751app.html`).
- **Material:**
  - scripts en `w/` (`h.py` es el arnés; `p1`…`p9` son las sondas);
  - capturas en `shots/`.
- **Herramientas:** Chromium 1194, toques reales con `Input.dispatchTouchEvent`, reloj fijo (1 oct 2026, 13:53 en Costa Rica). Cada cuadro se mide con `requestAnimationFrame`.
- **`tourtest.py` sobre la unión:** sale con exit 0 y `"malos": []` en todas las partes (pegado, quieto, sigue, animacion, reducir, tuplan, formas, chica, tarrito, final, carretes, aparece, girar, baja). La salida está en `tourtest.out`.

## BLOQUEANTES

### 1. Con el dedo ya apoyado cuando se abre el consejo, la página baja y el consejo se va de la pantalla sin salida

**Qué pasa:** el candado de 6l G («un dedo no baja la página») no alcanza a un gesto que ya empezó. Pasa en dos casos:
- la persona toca una pestaña y enseguida empieza a bajar despacio para leer;
- la persona apoya el dedo y lo deja quieto.

`tourQuieta` espera a que la página quede quieta 120 ms, o como mucho 1,5 s, y abre el consejo con el dedo todavía en la pantalla. El resto del arrastre baja la página con inercia. El marco, lo oscuro y la tarjeta van en la página, así que se van con ella.

**Lo que queda en pantalla:** todo oscuro y ninguna tarjeta.
- Un dedo ya no puede volver: el candado ahora sí funciona.
- Tocar lo oscuro sacude una tarjeta que no se ve.
- Las pestañas quedan debajo del paño (`tourB1`): tocar «Hoy» no hace nada.
- Solo salen el gesto de atrás de Safari o Escape. Dentro del visor de Claude en el iPhone no sé si hay atrás (ver dudas).

**Medido:**

| Caso | Página | Tarjeta | «Siguiente» | Un dedo hacia atrás |
|---|---|---|---|---|
| Deudas, 390×664, arrastre lento (`p8b.py 390 664 debts lento`). El consejo abrió a los 1,9 s con el dedo moviéndose | 0 → 1,080–1,150 | −840 a −688 px | fuera | no la mueve |
| Progreso, 320×568, dedo apoyado 1,6 s y empujón (`p8b.py 320 568 progress apoyado`) | 0 → 866 | −508 a −241 px | fuera | no la mueve |
| Deudas y Progreso, 390, dedo apoyado y arrastre de 350 px (`p8.py`) | 0 → 903 y 0 → 616 | solo asoma la fila de «Saltar / Siguiente» arriba | — | — |

**Capturas:**
- `shots/p8b-debts-390-lento.png`: pantalla oscura, sin tarjeta ni marco.
- `shots/p8-dedo-apoyado.png`: solo los botones asomando.

**Cómo reproducirlo a mano:** tocá «Deudas» por primera vez y, antes de que pase un segundo, poné el dedo y bajá despacio, parando y siguiendo como quien lee.

**Lo que no falla:** empujones que empiezan *después* de que abre el consejo. Con 3, 5 y 7 empujones (`p9.py`) la página no se movió con el consejo abierto. El problema es solo el gesto que ya estaba en curso.

**Lo mismo puede pasar al cerrar una hoja:** `tourBack` usa la misma `tourQuieta`. Si cerrás la hoja de lo iluminado y enseguida empezás a bajar, el recorrido vuelve con el dedo puesto.

**¿Prototipo o v7.51?** Prototipo. En v7.51 no había candado: el marco se quedaba atrás (la queja de Wilmer), pero con un dedo siempre se podía volver.

**Cómo arreglarlo:**
- (a) Contar los dedos en `window` (`touchstart`/`touchend`/`touchcancel`, pasivos). `tourQuieta` no abre mientras haya un dedo en la pantalla, y el tope de 1,5 s cuenta desde que se levanta el dedo. Lo mismo para `tipsMaybe` y `tourBack`.
- (b) Una red de seguridad: con un paso abierto y sin que el programa esté moviendo la página (`!tourScB`), si al soltar lo iluminado quedó fuera de la vista, `tourGo()` lo trae de vuelta deslizándose.
- (c) Agregar a `tourtest` una parte nueva: dedo apoyado antes de que abra el consejo, después un arrastre. La tarjeta y «Siguiente» tienen que quedar en la pantalla.

### 2. Al volver el recorrido después de tocar lo iluminado, la página salta arriba en un cuadro

**Qué pasa:** el recorrido mismo pide tocar lo iluminado. El paso 3 de Hoy dice «Tocá "Ver de dónde sale"»; el paso 2 ilumina «Ya pagué»; el primer consejo de Tu plata ilumina «Lo que te queda». Al cerrar la hoja, `tourBack` llama a `startTour(tb,i)`, que hace `render()` y `window.scrollTo({top:0,behavior:'instant'})`. La página va arriba en un solo cuadro, y si el paso siguiente está abajo, vuelve a bajar deslizándose. Es el «vuelve de golpe» del video de Wilmer y el «Sin saltos» de 6l G.

**Medido** con `p2.py` y `p1.py`, contando los cuadros en que la página se mueve más de 60 px de una vez:

| Caso | Página antes | Salto en un cuadro | Después |
|---|---|---|---|
| Hoy, paso 3 → «Ver de dónde sale» → cerrar, 390×664 | 1,063 | 1,063 → 0 | queda en 0 (el paso 4 es la pestaña, fija: no hacía falta mover nada) |
| Hoy, el mismo caso, 430×751 | 577 | 577 → 0 | — |
| Hoy, paso 2 → «Ya pagué» → anotar el pago, 390×664 | 577 | 577 → 0 | baja deslizándose hasta 1,074 en 300 ms para el paso 3 |
| Tu plata, consejo 1 → la tarjeta → cerrar, 390×664 | 244 | 244 → 0 | baja hasta 608 |

**Captura:** `shots/p2-until-tira.png`. Cuatro cuadros a 150 ms: Hoy arriba de golpe, con el paso 4.

**¿Prototipo o v7.51?** Prototipo. `tourBack` es de 6l A (F2). En v7.51, tocar lo iluminado cerraba el recorrido y no volvía.

**Cómo arreglarlo:**
- Cuando `startTour` viene de `tourBack` (con `from` dado y `tab===tb`), no subir a 0 ni volver a dibujar. Que `tourGo('step')` decida desde el `scrollY` de ahora: `tourFit` y `tourScroll` ya deslizan si hace falta, y el paso de la pestaña no mueve nada.
- Agregarlo a `tourtest`: tocar lo iluminado, cerrar la hoja, y ningún cuadro con más de 60 px de salto.

## MENORES

**Del prototipo:**
- **El nombre a medio escribir se pierde.** Pasa en Hoy, en la tarjeta «¿Cómo te gustaría que te llame?»: si escribís «Ana» y tocás «¿Cómo funciona esta pantalla?», `startTour` vuelve a dibujar y el campo queda vacío (`p4.py`, `"nombre": ""`). Con el teclado el marco queda pegado y la tarjeta no tapa nada (desfase de 0,1–0,4 px, también cuando el teclado se va en 4 pasos), a 390 y a 320.
- **«Tu plan» se corta a media frase en otras pantallas** (`p5.py`; captura `shots/p5-375x553-es-A.png`):
  - Pasa en el iPhone SE en Safari (375×553) en las dos formas medidas (A y D), en español y en inglés, y a 360×640 en inglés con D.
  - Queda iluminado «Pagás ₡520,000 al mes: ₡84,500» y lo que sigue («más que tus pagos…») queda oscuro.
  - Cumple el spec (corta entre filas, nunca a media línea), pero el spec solo nombra 320×568. Se lee como una frase incompleta.
  - Va entera a 360×640 (salvo inglés con D), 375×667, 390×664, 414×715, 430×751 y 440×720, con A y con D, en español y en inglés.
- **Toques en la franja entre el marco y la tarjeta:** a 430 y 440 la línea «Primero Tarjeta BAC…» asoma oscura entre el marco y la tarjeta (ya estaba en la ronda 3). Sigue igual en la unión.

**Ya pasaba en v7.51:**
- **El aviso del pago dura casi nada.** «Pago anotado. 17 horas a casa.» lo pisa «Logro nuevo: Madrugador» a los 65 ms (prototipo) o 120 ms (v7.51) (`p7b.py`). Con el recorrido que vuelve después del pago, el de logro también se esconde a los 150 ms y sale al terminar el recorrido. «Pago anotado» no vuelve a salir.

## Lo que aguanta (medido)

- **Doble toque en «Siguiente»** a 120, 200, 300, 450 y 700 ms, en todos los pasos de las cuatro pestañas, a 320×568, 390×664 y 430×751 (`p6.py`): 0 casos en que el segundo toque abra una hoja, una confirmación o Armá tu plan, o se salte un paso. El segundo toque cae en lo oscuro o en la tarjeta.
- **Formas A–E del monto** (`p3.py`):
  - Probé ₡12,500,000 a 320 de noche y ₡520,000 a 390 en inglés de día.
  - El monto queda dentro del marco y la C, al crecer 8 %, no se sale. El monto no choca con el dibujo de la balanza y la tarjeta no lo tapa en ningún cuadro. Sin scroll de lado.
  - D: «Esto pagás al mes» y «This is what you pay each month» se ven enteras.
  - Capturas: `shots/p3-formas-390-en-light.png` y `shots/p3-D-320-es-12500000-dark-25.png`.
- **Pagar desde el paso 2** (`p1.py`): el recorrido vuelve en el paso 3. Desfase ≤ 0,3 px, la tarjeta no tapa nada y aparece cuando la página llega (opacidad 0 mientras se desliza). El único problema es el salto del bloqueante 2.
- **Empujones con inercia después de abrir** (`p9.py`): la página no se mueve con el consejo abierto.
- **La cabecera** (inicio, tema, idioma, Ajustes) queda bajo lo oscuro durante el recorrido: no se puede tocar.
- **Consola:** 0 errores de la app en todas las sondas.

## Dudas

- **iOS:** no sé si Safari del iPhone también deja seguir un arrastre cuando el `touchmove` no pasivo se agrega a mitad del gesto. En Chromium lo deja (medido). Las listas de toque de WebKit se arman al tocar, así que es probable, pero no lo puedo cerrar aquí. Si en iOS el candado sí frena el gesto empezado, el bloqueante 1 baja a menor en el iPhone, pero sigue en Android.
- **La salida en el visor:** no sé si el visor de Claude en el iPhone tiene un gesto de atrás que llegue al iframe. Es la única salida del bloqueante 1.
- **Memoria:** con páginas muy largas, los cuatro paños miden W × alto de la página y son capas que se animan. No medí la memoria en un iPhone viejo.

## Cómo llegué aquí

- **Qué supuse:**
  - que la ronda 4 tenía que buscar caminos que las rondas 1–3 no tocaron;
  - que las personas tocan lo que el recorrido les pide tocar, y que empiezan a bajar apenas tocan una pestaña.
- **Qué pesé más:** que alguien se quede sin salida, y los saltos, que son la queja de Wilmer con sus palabras. Pesaron más que lo común que sea el caso.
- **Dónde tengo dudas:** todo es Chromium. El bloqueante 1 depende de cómo Safari trata un listener agregado a mitad del gesto.
- **Sesgos:** como adversario busqué romperlo. Por eso dejé escrito lo mucho que aguanta.
- **Skills:** no cargué ninguno. Era medición en el navegador y un informe en archivo para el orquestador, sin página, gráfico ni documento para Wilmer. `code-review` no aplica a romper el recorrido en el navegador.
- **Commits:** no hice ninguno ni toqué el repo. Todo quedó en el scratchpad.
