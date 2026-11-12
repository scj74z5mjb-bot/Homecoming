# Medición antes/después: v7.51 contra el prototipo 6l

Medido el 2026-10-02, con reloj fijo (2026-10-02 10:00), en Chromium con Playwright, tema claro y sin errores de consola en ninguna de las dos versiones.

- **v7.51:** `claude/dreamy-faraday-wt46rh:app/index.html`, caché `homecoming-v7.51`.
- **Prototipo:** `proto/union` en `17ec9cb`, caché `homecoming-v7.52`.

Las dos versiones pasaron por el mismo script con los mismos pasos: `med/medir.py` y `med/tabla.py`. Los datos están en `med/out-*/medidas.json` y `med/resumen.json`, y las capturas en `med/out-*/caps/`. Usé los métodos de M1 (inventario: palabras, px y gris), M3 (camino de la tester, decisiones y botón visible), R4 (cifras) y M2/M4 (nombres).

**Control:** la v7.51 da los mismos números que la fase 1 dio sobre la v7.50. Son 553 palabras antes de hacer nada (276 + 177 + 100), Hoy con 177 palabras y 3,7/4,29 pantallas a 320, Progreso nuevo con 467 palabras, y el camino de la tester con 22 pantallas y 22 decisiones. Eso quiere decir que el script mide lo mismo que la fase 1.

Perfiles:
- **Tester:** debe ₡80,000, paga ₡20,000 al mes y le llegan ₡250,000 de renta. En Armá tu plan anota «Préstamo de doña Marta», con tasa «No la sé», cuota de ₡20,000 y día 15. No pone nada de más ni de ahorro.
- **«Tarjeta cara»:** el ejemplo `cards`, con una tarjeta grande al 36 % y un préstamo familiar sin intereses.

## Tabla

| Qué | v7.51 | Prototipo | Diferencia |
|---|---|---|---|
| Palabras antes de hacer nada, tester (bienvenida + Hoy + recorrido), 390 | **553** (276 + 177 + 100; 6 pantallas de bienvenida) | **458** (231 + 126 + 101; 5 pantallas) | −95 (−17 %) |
| Lo mismo con «Tarjeta cara» (pantalla de bienvenida + Hoy + recorrido) | 338 (56 + 176 + 106) | 253 (54 + 88 + 111) | −85 (−25 %) |
| Consejos de las otras 3 pestañas (tester / Tarjeta cara) | 143 / 151 | 144 / 146 | ≈ igual |
| Hasta anotar el primer pago, con Armá tu plan (tester, 320, teléfono en inglés): pantallas / palabras / decisiones | 22 / 1,327 / 22 | 20 / 1,121 / 21 | −2 / −206 (−16 %) / −1 |
| Pantallas donde el botón para seguir no se ve sin bajar | 10 de 21 | 9 de 19 * | −1 |
| Camino corto («Ya pagué» después del recorrido): pantallas / palabras / decisiones | 13 / 650 / 11 | 11 / 496 / 10 | −2 / −154 / −1 |
| Palabras bajo 16 px (58 / 55 pantallas, 390, tester + Tarjeta cara) | **89 %** | **15 %** | −74 puntos |
| Palabras bajo 14 px | **44 %** | **0 %** | −44 puntos |
| Texto gris | **77 %** | **25 %** | −52 puntos |
| Tamaños de letra distintos (todos / con ≥1 % de las palabras / mediana por pantalla) | 17 / 9 / 5 | 7 / 4 / 3 | −10 / −5 / −2 |
| Hoy a 320, pantallas de alto (alto ÷ pantalla / alto ÷ espacio útil): tester | 3.70 / 4.29 | 3.31 / 3.85 con la tarjeta del nombre; 2.91 / 3.39 después de «Ahora no» | −0.4 a −0.9 |
| Hoy a 320: Tarjeta cara | 4.07 / 4.71 | 2.59 / 3.02; 2.19 / 2.55 sin la tarjeta del nombre | −1.5 a −2.2 |
| Cifras que compiten al abrir Hoy, 390 (tester / Tarjeta cara) | 10 / 9 | 2 / 3 con la tarjeta del nombre; 6 / 6 sin ella | −4 a −8 |
| Cifras al abrir Hoy, 320 (tester / Tarjeta cara) | 4 / 4, **ningún número grande** | **0 / 0** con la tarjeta del nombre; 2 / 3 sin ella, con el pago grande (33.6 px) arriba | ver nota |
| Progreso a 320, persona nueva: pantallas (alto ÷ pantalla / ÷ útil), palabras | 3.42 / 3.96, 467 | 1.95 / 2.26, 71 | −1.5 pantallas, −85 % de palabras |
| Progreso a 320, Tarjeta cara | 5.71 / 6.61, 603 | 2.44 / 2.84, 109 | −3.3 pantallas |
| Progreso a 320, ejemplo de la bienvenida («Tarjeta, préstamo y carro») | 4.10 / 4.75, 480 | 2.52 / 2.93, 108 | −1.6 pantallas |
| Paso de elegir por cuál empezar (Tarjeta cara): palabras / grises / pantallas a 320 | 178 / 130 / 2.51 | 59 / 24 / 1.37 | −119 (−67 %) |
| Ese paso con sus explicaciones abiertas | 441 (178 + dos hojas de 131 y 132; 5 tamaños de letra) | 138 (59 + una hoja de 79; 2 tamaños) | −303 (−69 %) |
| Nombres del pago de cada deuda, en lo que se ve (todo lo recorrido) | 6: pago mínimo, mínimo(s), mín., Mínimos y cuotas, Cuota del mes, cuota | 5: pago mínimo, mínimo(s) (solo en tarjetas), Cuota del mes, cuota, «Tus pagos» (el colectivo, nuevo) | −1 |
| Lo mismo, solo para el préstamo de la tester | 6 formas: Cuota del mes, cuota, Mínimos y cuotas, justo los mínimos, mín., Pago mínimo (en la hoja) | 1 palabra en 3 formas: Cuota del mes, Tu cuota, cuota | de 2 palabras a 1 |
| Nombres de las horas, en lo que se ve | 4: de tu vida, de tu trabajo, a casa / de vuelta, tiempo | 3: de tu vida (solo en «Tus horas» de la bienvenida), de trabajo, a casa | −1 |
| Nombres del ahorro, en lo que se ve | 4: de emergencia, ahorro, imprevistos, colchón | 3: de emergencia, ahorro, imprevistos | −1 («colchón») |
| ¿Se ve «Español» sin bajar? (teléfono en inglés) | No a 320×568, 375×667 ni 390×664 (Safari). Sí a 390×844 y 430×932. La app arranca en inglés | **No hace falta:** la app arranca en español en todos los tamaños, y la píldora «English» (17 px, azul) está arriba y se ve en los 5 tamaños | resuelto |
| ¿El recorrido sobrevive a tocar una pestaña? | **No.** Tocar Hoy lo cierra, lo marca como visto y no vuelve al recargar. Tocar Deudas salta a los consejos de Deudas y el de Hoy se pierde. Si se recarga en el paso 2, no vuelve | **Sí.** El toque cae en la capa oscura (`tourB1`) y el recorrido sigue en el paso 1, también después de recargar. Si se recarga en el paso 2, vuelve al paso 2 | resuelto |

\* La comprobación automática dio 13 de 19, pero en el prototipo marcó como «no visibles» los botones «Saltar» y «Siguiente» de las 4 tarjetas del recorrido. Lo hizo porque la tarjeta va encima de las pestañas, que quedan oscuras. En las capturas (`out-proto/caps/camino-06…09.png`) los dos botones se ven enteros. Corregido, da 9 de 19.

## Lo que salió peor o igual en el prototipo

1. **La tarjeta del nombre empuja «Ya pagué» fuera de la pantalla a 320.** La primera vez que se abre Hoy, la tarjeta «¿Cómo te gustaría que te llame?» queda arriba del pago. A 320×568, «Ya pagué» queda en y = 638 y no se ve sin bajar; tampoco se ve ninguna cifra (captura `camino-10.png`). En la v7.51, «Ya pagué» estaba en y = 418 y se veía. Después de «Ahora no» o «Listo», el pago grande y «Ya pagué» vuelven arriba (y = 409). Afecta solo a la primera visita, que es justo la de la persona nueva.
2. **El paso 1 de Armá tu plan creció.** Para un préstamo pasa de 125 a 140 palabras, por el tercer tipo «Compra a cuotas» y su ayuda. Las decisiones siguen en 7. Ningún paso de Armá tu plan muestra el botón para seguir sin bajar a 320, igual que antes.
3. **Las decisiones casi no bajan (22 → 21).** Se va la pantalla del nombre, pero la decisión del nombre pasa a Hoy, donde la conté. Lo que baja es una pantalla en inglés: el prototipo ya arranca en español.
4. **Los consejos de las pestañas no bajaron** (143 → 144 palabras). El recorrido de Hoy tampoco: 100 → 101.

## Lo que no se puede comparar tal cual

- **La pantalla del nombre ya no existe.** En la v7.51 el nombre se pregunta en la bienvenida (6 pantallas). En el prototipo se pregunta en una tarjeta de Hoy (5 pantallas de bienvenida). Las palabras de esa tarjeta quedaron dentro de Hoy (126 contra 117 sin ella).
- **El idioma está en otro lugar.** El selector de la v7.51 está dentro de la página y cuenta 2 palabras. La píldora del prototipo está en el encabezado, que M1 no mide; la sumé a mano (+1 palabra por pantalla de bienvenida).
- **El camino de la tester no tiene los mismos pasos.** Con el teléfono en inglés, la v7.51 tiene una pantalla más (encontrar «Español»). El prototipo no, porque siempre arranca en español. Es un cambio de comportamiento, no solo de texto.
- **Progreso es otra pantalla.** Progreso B (tarrito, tres stickers, tres pagos y puertas) no se compara pieza por pieza con el álbum de 26 cajitas y la tabla completa. Solo se comparan el total y el alto. El historial completo y el álbum siguen existiendo detrás de una puerta, y no los medí.
- **Elegir por cuál empezar también es otra pantalla.** Son dos tarjetas de opción (v7.51) contra una sugerencia con un botón (Camino C). La hoja de explicación es una sola en el prototipo y dos en la v7.51, y el conteo de la v7.51 suma las dos.
- **Los nombres no los revisé a mano.** M2 clasificó los nombres a mano, y la verificación V2 los bajó a 5 (mínimo), 4 (horas) y 4 (ahorro). Aquí los conté con expresiones fijas sobre el texto que se ve en las pantallas recorridas, iguales para las dos versiones. Sirve para comparar entre versiones, pero no reemplaza el conteo curado. «Tus pagos» del prototipo es un nombre nuevo para varias deudas juntas, como dice 6l D1, y lo conté como nombre.
- **Las palabras se cuentan de dos formas.** M1 cuenta pedazos separados por espacio y lo usé para «antes de hacer nada», la letra y el gris. M3 cuenta pedazos con letra o número y lo usé para el camino. Dentro de cada fila de la tabla se usa la misma forma en las dos versiones.
- **El total de palabras cambia entre versiones.** Los porcentajes de letra y de gris se calculan sobre 5,571 palabras en la v7.51 y 3,595 en el prototipo, en el mismo recorrido de pantallas. Un porcentaje más bajo con menos texto es una mejora doble, pero no son la misma base.
- **Es Chromium, no un iPhone.** No mide Safari, ni la letra del sistema, ni la app instalada, ni el modo oscuro. Hoy y Progreso se midieron en reposo, después de que terminan las animaciones.
- **«Cuántas cifras compiten» depende del estado.** El número cambia mucho según si la tarjeta del nombre sigue abierta. Doy los dos estados.

## Cómo llegué aquí

- **Qué supuse.**
  - Que «antes de hacer nada» sigue siendo bienvenida + Hoy + recorrido de Hoy. Esto vale aunque en el prototipo el nombre se pregunte dentro de Hoy.
  - Que el camino largo de M3 (con Armá tu plan) es la cifra que hay que comparar, porque el LEEME usa esa (unas 1.290 palabras, 22 pantallas). El camino corto va aparte.
  - Que «Tarjeta cara» es el ejemplo `cards`.
- **Qué pesé más.** Que el script diera en la v7.51 los mismos números que la fase 1 diera en la v7.50. Sin eso, la diferencia no valdría nada.
- **Dudas.**
  - La corrección del botón visible en el recorrido la confirmé con 4 capturas, no con una regla general.
  - Los nombres los conté con expresiones automáticas.
  - No medí de noche ni en inglés.
- **Sesgos.** Soy el mismo modelo que construyó el prototipo, y eso me empuja a ver mejoras. Por eso busqué a propósito lo que empeoró, y lo puse arriba: la tarjeta del nombre a 320, el paso 1 más largo y las decisiones que casi no bajan.
