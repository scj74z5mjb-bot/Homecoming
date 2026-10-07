# H2 · G2 con cuatro cajitas y la dona más grande: notas de la maqueta

Copia: `scratchpad/maq-H2/app/` (sale de `maq-G2/app`, que sale de la v7.55 con el ajuste del 7 de octubre; `app/` del repo no se tocó). Solo cambió `index.html`; `sw.js` y los demás archivos quedaron iguales (`verificar-maq.py H2`: tokens de `:root` iguales a la base, 0 nuevos; `I18N` 865 = 865 sin claves nuevas; sin `(?<`; la línea `const WEBP=` con el mismo md5). Capturas: `scratchpad/maq-H2/capturas/`. Parche contra la v7.55 sin la línea `const WEBP=`: `index.html.patch` (comprobado con `patch --dry-run`; aplicado a la base da exactamente la maqueta, `cmp` sin diferencias). Guiones y salidas: `scratchpad/maq-H1/guiones/` (los mismos de H1; `h-todo.sh` rehace y mide las dos copias; no están en el repo).

## 1. Qué es (solo lo pedido)
Dos cosas. Deudas **no cambia**: G2 ya arrancaba en carrusel y sigue así (probado: carrusel → lista → carrusel con toques, y recargar vuelve al carrusel). Los textos son los que ya existían (cero claves nuevas, 865 y 865).

**a) Hoy: cuatro cajitas en 2 × 2** en vez de las dos de G2, en este orden: `eb_hours`, `eb_until`, `eb_fund`, `eb_way`. Mismas cajitas que en H1, con los mismos ids (`hoursCard`, `untilCard`, `fundMini`, `wayMini`), el mismo marcado y el mismo CSS (ver `H1/NOTAS.md` §1 para el cuadro de números, acciones y `aria-label`).

- Cada cajita es un `<button class="card mini">` entero con `aria-label`, sin el texto de enlace, con la flecha «›» de las puertas (mismo carácter, tamaño, color y opacidad que `.door .chev`) **arriba a la derecha, dentro del relleno**. Por qué: no le quita ancho al número ni al rótulo (a 360 px el ₡1,800,000 mide 109 de los 112 px útiles), queda en la misma esquina en las cuatro y es donde el ojo busca la flecha en las filas.
- Acciones: 1 `total`, 2 `until` (`ess` si no hay lo básico), 3 `fund-log`, 4 `way`. **Ojo con la 3:** en G2 «Tu plata» es la de E3 (una tarjeta con `.big` y `.money`, no una fila). El número (₡1,800,000) y la línea («2.2 meses de lo básico») de la cajita son los de esa tarjeta, y `fund-log` es el `data-action` del botón «Ver movimientos» de la misma tarjeta (el único `fund-log` que tiene). El de Progreso (`way`, 3 %) es el mismo.
- **Normal** (relleno 20, espacio 12, número 22 px) y **compacta** (`body.h-compacta`: relleno 14 × 16, espacio 8, número 20 px, rótulo con interlineado 1,35 y 8 px de aire a la derecha). Ninguna letra baja de 14 px ni botón de 44 px. La copia queda en normal.
- Casos de borde, iguales que en H1 y probados en esta copia: sin lo básico, con la deuda en ₡0, con ahorro ₡0, con ahorros de 7 a 10 cifras.

**b) La dona de «Debés en total», más grande**, la misma de H1 pasada igual (el mismo bloque; las seis capturas de la hoja salen **idénticas píxel a píxel** en H1 y H2). Aro de 280 px a 390 (antes 150), trazo de 41 sobre radio de afuera de 140 (29 %, como antes), total del centro de 26 px (30 con 9 caracteres o menos; antes 14 y 16), % de 18 px (antes 14), `body.dona-adentro` para poner los % adentro.

## 2. Archivo y líneas tocadas
Solo `app/index.html` de la copia. Líneas de la copia **sin** la línea `const WEBP=` (las del parche).
- **CSS de la dona:** 309 (`.ring-wrap`, `.ring` de 366 de ancho con `overflow:visible`, mostrar u ocultar los % de adentro y de afuera), 311 (`@keyframes ringDraw` de `0 420` a `0 800`: el aro ahora mide 751), 404 (`.ring-pct` 18 px, `.ring-sub` 17,5 px).
- **CSS de las cajitas:** 530–536 (reglas de G2 editadas en su lugar; `.mini .door` se quitó por no usarse; variante `body.h-compacta`).
- **`hoyCajitas(free,th,hasDebt)`:** 1646–1656 (función nueva antes de `vToday()`).
- **`vToday()`:** 1657; la llamada a `hoyCajitas(...)` reemplaza el marcado de las dos cajitas, en 1670. Lo demás de Hoy (arte, pago, «¿Te cayó plata extra?» como fila, «¿Cómo funciona esta pantalla?» al final) queda igual.
- **`shTotal()`:** 1754; el bloque del aro en 1761–1771 (el mismo texto que en H1).
- `let dList=false` (1633) no se tocó. Sin cambios en la matemática, los datos, `sw.js` ni `:root`. Sin `(?<`. Las cajitas no llevan texto del usuario; el `aria-label` va con `esc()`.

## 3. Medidas con números (Chromium; ninguna prueba del repo corrió)

**Los números del encargo, confirmados o corregidos:** en G2 las cajitas empiezan en 630 a 390 × 844 (623 a 375 × 667): **igual**. Sin el enlace cada cajita mide **159** px (158 + 1 de borde); con el espacio de 12 las dos filas van de 630 a 959, o sea **195 px** bajo la barra (764) a 390 × 844.

**Cajitas enteras sobre la barra** (criterio de `g-sinbajar.py`; día y noche dan lo mismo; con G2 de referencia, que tiene 2)

| Variante | 390 × 844 (barra 764) | 390 × 664 (barra 584) | 375 × 667 (barra 587) |
|---|---|---|---|
| G2 (2 cajitas) | 0 de 2 (asoman 134 de 234 px) | 0 de 2 | 0 de 2 |
| **H2 normal** | **0 de 4** (la fila de arriba, 630–788, asoma 134 de 159 px) | 0 de 4 | 0 de 4 |
| **H2 compacta** | **2 de 4** (la fila de arriba, 630–761, entera; la de abajo, 769–900, queda bajo la barra) | 0 de 4 | 0 de 4 |

A 390 × 664 y 375 × 667 las cajitas empiezan en 630 y 623, **debajo** de la barra (584 y 587): no se ve ninguna, ni el rótulo.

**El pago y «Ya pagué» siguen enteros sin bajar** en las tres pantallas, en las dos variantes, de día y de noche (36 de 36 combinaciones medidas: G1, G2 y las cuatro variantes × tres pantallas × día y noche; en H2 «Ya pagué» va de 430 a 482 a 390 × 844 y de 424 a 475 a 375 × 667). La medición puede fallar: con `--romper` (60 px de margen bajo cada rótulo) G2 sigue en 0 de 2 y H2 compacta pasa de 2 de 4 a 0 de 4.

**Desbordes, letra y botones** (`h-desbordes.py`; 144 casos entre H1 y H2: 320, 360 y 390 × día y noche × español e inglés × Hoy normal y compacta, Deudas, Tu plata y la hoja de la dona afuera y adentro): **0 fallas**, 0 errores de consola. Letra más chica en las cajitas: 14 px; en la dona, con la escala del dibujo, 14,06 px (a 320). Cada cajita mide al menos 44 px de alto (131 la más baja). Con `--romper` da **48 fallas**. Números largos de ahorro: caben en 320, 360 y 390 en las dos variantes (0 de 48 mal). El guion compartido `medir-maq.py H2` (18 casos): 0 desbordes y 0 errores; marca 6 «cortados» y es a propósito: son las tarjetas 2 y 3 del carrusel de Deudas (igual que en E3 y G2).

**Toques reales** (`h-acciones.py`, con `assert`): cada cajita abre exactamente la misma hoja que la función de su fila; Enter en una cajita enfocada la abre; el número y la línea de las cajitas 3 y 4 son los de Tu plata (la tarjeta de E3) y Progreso; en inglés los rótulos y los `aria-label` salen bien; Deudas: carrusel → lista → carrusel, y recargar vuelve al carrusel.

**Dona** (idéntica a la de H1; detalle en `H1/NOTAS.md` §3). Tamaño a 390 / 360 / 320: aro 278 / 256 / 225 px, hueco 197 / 181 / 159, total del centro 25,9 / 23,7 / 20,9 px, % 17,9 / 16,4 / 14,5 px. El total de 15 caracteres (el límite del código) mide 192 de los 198 del hueco, la misma proporción de antes. Contraste de cada pedazo contra el mejor texto entre los tokens que ya existen (en negrita, los que llegan a 4,5:1 y van **adentro**; los demás van **afuera**):

| Pedazo | Día | contraste | Noche | contraste |
|---|---|---|---|---|
| 1 `--ring-1` | #304DB5 con `--card` | **6,94** | #4F72E8 con `--text` | 3,80 |
| 2 `--ring-2` | #DC6E36 con `--text` | 4,26 | #D66A33 con `--ink` | 4,35 |
| 3 `--ring-3` | #0E9A7C con `--text` | 3,99 | #16997B con `--ink` | 4,28 |
| 4 `--ring-4` | #9B4F96 con `--card` | **5,01** | #B25CA8 con `--text` | 3,74 |
| 5 `--ring-5` | #B98510 con `--text` | 4,33 | #BA870F con `--ink` | **4,78** |
| 6 `--ring-6` | #C2578F con `--card` | 3,92 | #C95C94 con `--ink` | 3,97 |
| Otras (`--line`) | #9D9FAD con `--text` | **5,38** | #657084 con `--text` | 4,44 |

Con las 3 deudas del ejemplo: de día solo el 57 % (azul) queda adentro; de noche, ninguno. Geometría (160 dibujos al azar): 0 choques, 0 pisando el aro, 0 saliéndose del aro adentro; margen mínimo de un % adentro, 1,1 unidades (aro de 41, «57%» de 36): entra pegado. Con `--romper`, 164 fallas. Con «reducir movimiento»: 0 animaciones y los % salen enteros. El arreglo de `ringDraw` (de `0 420` a `0 800`) hacía falta: con 420, a media animación sale un pedazo de aro de más.

**WebKit** (Playwright, Linux): la captura de control se hizo en H1 (`maq-H1/capturas-webkit/`); H2 usa el mismo CSS de cajitas y el mismo bloque de la dona, pero **no** se capturó Hoy de H2 en WebKit.

## 4. Lo que no cabe o no se pudo
- **Con el arte arriba, las cajitas no se ven sin bajar:** normal 0 de 4 y compacta 2 de 4 a 390 × 844; en 390 × 664 y 375 × 667, ninguna (empiezan bajo la barra). La compacta ahorra 28 px por fila, pero el arte y el pago ya ocupan 630 px. Meterlas sobre la barra exigiría tocar otra cosa de Hoy (arte, pago, la fila de «¿Te cayó plata extra?»), y eso no estaba pedido.
- **Menos de 360 px:** las cajitas van en columna, como en G1 y E1 (a 320 serían de 94 px de ancho útil). No probé un 2 × 2 a 320.
- **Línea de la cajita 3 sin ahorro:** la de la app («Todavía no tenés ahorro de emergencia. Empezá con lo que puedas…») no cabe; con ₡0 la cajita queda con el número y sin línea. **Cajita 4:** Progreso no tiene línea de abajo; no inventé otra.
- **Dona adentro:** casi todos los % quedan afuera por el contraste (ver tabla); con los colores actuales es un híbrido. Los que van adentro entran apretados.
- **Dona más grande dentro de la hoja:** el dibujo mide 366 y la hoja deja 346 útiles a 390; se sale 10 px a cada lado dentro del relleno de la hoja (22 px); los % de los costados llegan a 13 px de la orilla de la pantalla.
- **Se hereda de G2:** los rótulos de las cajitas van en minúscula (E1) y los de las demás tarjetas de E3 en mayúscula; el arte de Hoy no se tocó (de noche sigue el sol; la luna no existe todavía).
- **Pruebas del repo, no corridas, que se tocan:** `achtest`, `hoytest`, `v725test`, `v727test`, `v729test`, `v734test` y `v751/r7-08` usan `#hoursCard` o `#untilCard` (ahora botones); `v727test` y `v729test` usan el anillo.
- `sw.js` no se subió (es una maqueta).

## 5. Preguntas para Wilmer
Las de la dona y las cajitas son las mismas que en `H1/NOTAS.md` §5 (contraste de los % adentro, grosor del aro para esa variante, tamaño de 280 px, lector de pantalla en las cajitas 1 y 2, columna bajo 360 px, cajitas 3 y 4 sin línea). Las propias de H2:
1. **¿Subimos las cajitas?** Con el arte arriba empiezan en 630. ¿Querés que pruebe bajar más el arte, o quitar algo de arriba, para que se vean sin bajar? No lo hice porque no estaba pedido.
2. **Normal o compacta:** en H2 la compacta es la única que muestra una fila entera (2 de 4); la normal, ninguna. La decisión es tuya.

## 6. No comprobado en iPhone ni en Safari real
Todo se midió en Chromium (y una captura de control en WebKit de Playwright para Linux, hecha en H1: ni es Safari ni usa la letra del iPhone). No comprobado en iPhone: la letra de San Francisco (más angosta que la de acá: cambia dónde se parten los rótulos y cuánto sobra en el aro), el botón con subcuadrícula en iOS 16, `overflow:visible` en el dibujo, `getComputedStyle` de las variables para el contraste, el velo del arte (`color-mix`, Safari 16.2) y el toque con el dedo.

## 7. Densidad dinámica (7 oct, decidido por Wilmer)

«h2 es mi gallo, hagámoslo dinámico, siempre normal, si detectamos letra grande del usuario o pantalla pequeña, que se compacte». Se hizo solo lo de la pantalla; la letra del iPhone es una decisión aparte, porque hoy la app no la sigue.

- **Qué cambió:** antes de `hoyCajitas()` (l.1648) hay un JS de una línea que pone o quita `body.h-compacta` con `innerHeight < 700 || innerWidth < 375`. Corre al abrir y en `resize` solo si cambió el ancho, o sea al girar. Así, cuando Safari esconde sus barras al bajar, las cajitas no saltan. Primero se probó con un `@media (max-height…)`, pero se cambió por ese riesgo. Parche aparte: `dinamico.patch`, que va de H2 antes a H2 dinámica, sin la línea WEBP, y aplicado da la copia exacta.
- **Medido** (Chromium, `scratchpad/tmpg/dinamico.py`):
  - normal a 390 × 844 y 430 × 932;
  - compacta a 390 × 664, 375 × 667, 360 × 740 y 320 × 568;
  - de día y de noche, sin desborde ni errores de consola.
  
  Además:
  - 390 × 664 → alto 750 (Safari esconde las barras) sigue compacta;
  - 390 × 844 → alto 664 sigue normal;
  - al girar se recalcula.
- **La prueba falla con la versión anterior:** 11 fallas.
- **No comprobado en iPhone ni en Safari real.**
