# F1 · «Todo a la vista» (E2 + cajitas de E1): notas de la maqueta

> **Ojo (6 oct):** esta nota se escribió **antes** de igualar las tres maquetas. La sección «Igualada el 6 oct», al final, manda donde se contradice con lo de arriba; lo que ya no vale está listado ahí.

Copia: `scratchpad/maq-F1/app/` (base: `maq-E2/app`, que a su vez es la v7.55; `app/` del repo no se tocó). Solo cambió `index.html`; `sw.js` y lo demás quedaron idénticos (lo comprueba `verificar-maq.py F1`). Capturas en `capturas/` (390/360/320 de ancho, 844 de alto, día y noche), `capturas-se/` (375×667, el iPhone SE) y `capturas-568/` (320×568).

**No comprobado en iPhone ni en Safari real.** Casi todo se midió en Chromium para Linux (más unas capturas y una medición en el WebKit de Playwright), con la letra de repuesto del sistema (no San Francisco). Los anchos de los números pueden variar unos píxeles en el teléfono.

## Qué cambió (solo `app/index.html`)
- **CSS**, un bloque al final del `<style>` (líneas 495–527 de la copia, después del de E2). Solo usa tokens que ya existen (`--card`, `--hair`, `--muted`, `--text`, `--t-rotulo`); no toqué `:root` ni hay colores escritos a mano.
  - `.f1h` / `.f1n` / `.f1b` / `.f1u`: la cabecera (rótulo, número de 44 px, texto de 14 px en la misma línea; si no cabe, el texto baja).
  - `.f1-duo` / `.f1-mini`: las dos cajitas (grid de 2 columnas, borde `--hair`, radio 16, número de 22 px que se achica solo para que quepa, bajada de 14 px y chevrón). Sin `subgrid`: los números se alinean porque el rótulo se estira (`flex:1`) y el número y la bajada quedan abajo.
  - `.f1 .lrow.f1d`: la fila de deuda en rejilla (icono, nombre, saldo a 22 px, chevrón; abajo la bajada y la barra de 2 px a todo lo ancho). Usa `display:contents` en el `<span class="lt">` de la fila de E2 para no cambiar el HTML de `lrow()`.
  - `@media (max-width:359px)`: en Hoy se esconde el círculo del icono (si no, «Toca pagar el 5.» y «¿Cómo funciona esta pantalla?» se parten en dos y tres renglones).
  - `@media (max-height:700px)` y `(max-height:600px)`: menos aire, número de 36 px y, a 600 o menos, se esconde la línea gris de bajo el título (la fecha de Hoy). Es lo que permite ver las cajitas en 667 y en 568 de alto.
  - `.f1 .lsw{isolation:isolate}`: **arreglo de un error de E2** (abajo).
- **Ayudantes nuevos** antes de `vToday` (líneas 1627–1629): `f1head()` (cabecera con número) y `f1mini()` (cajita). Solo dibujan; no calculan nada.
- **`vToday`**: orden nuevo. Título y fecha; cabecera «Te faltan 1,935 horas de trabajo para salir» (conserva `id="hoursCard"`, el carrete `data-roll` y la acción `total`); la fila destacada del próximo pago de E2 con su botón «Ya pagué»; las dos cajitas; y al final las filas de E2 que quedan («Ver los 3 pagos del mes», «¿Te cayó plata extra?», «¿Cómo funciona esta pantalla?»). `focus` ya no deja un `<div>` abierto para que lo cierre el `return`.
- **`vDebts`**: «Debés en total» pasa a ser la cabecera tocable de 44 px (abre el anillo, como antes la fila «Ver deuda por deuda», que se quitó); cada deuda con el saldo a 22 px (clase `f1d` en `drow`).
- **`moneyTop`** (Tu plata): arriba, las dos cajitas «Lo que te queda» y «Por semana», y debajo la fila «Ver de dónde sale». El resto de E2 sigue igual.
- Las tres vistas llevan la clase `f1` para que el CSS solo toque estas pantallas.

## Dónde me aparté del brief, y por qué
1. **Las dos cajitas de Hoy.** El brief dice «Hasta que te paguen» y «Lo que te queda». Son el mismo número: las dos salen de `freeCash()` (la prueba `v734test.py` ya exige que cuadren). Repetirlo era repetir lo de arriba, así que la segunda cajita de Hoy es **«Debés en total» (₡16,220,000, «En 3 deudas.»)**: es lo que se perdió en E1 y E2 (el monto en colones de la deuda). Las dos abren lo mismo que antes («Hasta que te paguen» el recibo; «Debés en total» el anillo).
2. **Tu plata.** El brief dice «las cajitas de E1 arriba»; E1 no tenía cajitas en Tu plata. Puse **«Lo que te queda» (₡41,292, «hasta el 24») y «Por semana» (₡9,000)**, que son los dos números que la pantalla tenía en una frase. «Por semana» no es tocable (no lleva chevrón) y no tiene bajada: no hay una frase del diccionario que sirva sola, y la que existía (`mn_week`, «para lo que no está en lo básico») es larga; esa idea sigue más abajo en «Lo que te queda: unos ₡9,000 por semana» (`mn_o_rest`).
3. **Cabecera tocable en vez de la fila «Ver deuda por deuda».** En Hoy y en Deudas el número grande abre el anillo. Ahorra 64 px y una puerta. Contra: se descubre solo por el chevrón.
4. **Arte.** El brief dice «solo el tarrito en Tu plata, como E2». E2 no usó el tarrito (es el de Progreso) sino el **chanchito de 40 px** en la fila del ahorro de emergencia, y lo dejé igual. A ese tamaño casi no se entiende (ya lo decía E2). No hay arte nuevo ni prompt.
5. **Cajitas con borde.** E1 las quería sin borde. De día `--card` sobre el papel casi no se distingue (era un contra de E1), así que llevan 1 px de `--hair`. Si Wilmer prefiere el aire de E1, es borrar una propiedad.
6. **Pantallas bajas.** La cifra baja de 44 a 36 px a 700 de alto o menos, y a 600 o menos desaparece la fecha de Hoy y la línea gris de bajo el título de Deudas y de Tu plata. Es el precio de ver las cajitas en el SE y en 320×568.
7. **El número de las cajitas no es siempre 22 px.** Se achica para que quepa «₡16,220,000» y las dos cajitas usan el mismo tamaño: 22 px a 390 (en medida, 21,8), 20,6 a 375, 19,4 a 360 y **16,3 a 320**. A 320 podrían ir en una columna a 22 px, pero cada cajita ocuparía una fila y no cabrían las dos sin bajar.

## Un error que ya traía E2 (arreglado aquí, sigue en E2)
En E2, `.lsw .lrow{position:relative;z-index:1}` pinta la fila de deuda **por encima de la barra de pestañas** cuando pasa por debajo de ella. Lo medí con `document.elementFromPoint` en el centro de la barra: en E2 a 375×667 y 320×568 devuelve una fila de deuda en vez de la barra, y no se puede tocar la pestaña. En F1 está arreglado con `isolation:isolate` en `.lsw` y lo comprobé en 45 casos (3 tamaños, 3 pestañas, 5 posiciones de scroll): nada queda por encima de la barra. Si se lleva E2 a la app, hay que llevar este arreglo.

## ¿Qué se ve sin bajar? (Chromium; «entero» = el rectángulo completo queda por encima de la barra de pestañas)
Medido con `sinbajar.py` (en `maq-F1/`): `rect.bottom <= top de la barra`, día y noche dan lo mismo. Entre paréntesis, dónde termina cada cosa y dónde empieza la barra.

| | 390×844 (barra en 764) | 375×667 (barra en 587) | 320×568 (barra en 488) |
|---|---|---|---|
| **Hoy: cifra de horas** | sí (termina en 255) | sí (229) | sí (218) |
| **Hoy: próximo pago + «Ya pagué»** | sí (319 y 384) | sí (285 y 343) | sí (274 y 332) |
| **Hoy: las 2 cajitas** | **2 de 2** (502) | **2 de 2** (474) | **2 de 2** (457) |
| **Hoy: filas de abajo** («Ver los 3 pagos», «plata extra», «¿Cómo funciona…?») | **3 de 3** (581, 645, 709) | 1 de 3 (549; faltan 613 y 677) | 0 de 3 (la primera termina en 532) |
| **Hoy: ¿hay que bajar?** | **no** (la página mide 844 = la pantalla) | sí, para las 2 filas de abajo | sí, para las 3 filas de abajo |
| **Deudas: «Debés en total»** | sí (275) | sí (275) | sí (220) |
| **Deudas: deudas enteras con saldo** | **3 de 3** (414, 496, 578) | **2 de 3** (414, 514; la tercera termina en 596: se ve su saldo pero no su barra) | **2 de 3** (359, 459; la tercera 541) |
| **Tu plata: las 2 cajitas** | sí (304) | sí (292) | sí (255) |

Para comparar, **E2** medido con el mismo método: a 375×667 se ve la fila de horas, el pago y el botón, pero «Hasta que te paguen» no; Deudas muestra 1 de 3 deudas. A 320×568 la fila de horas no cabe entera y Deudas muestra 0 de 3.

Dos salvedades:
- Esto es con los datos de ejemplo `loadDemo('base')`. Cuando faltan pasos, Hoy suma debajo «Tus próximos pasos» (`stepsHTML()`), y entonces sí hay que bajar a cualquier tamaño.
- En 390×844 de Deudas la página mide 937: lo que queda abajo es «+ Agregar una deuda» y «Tu plan».

## Pros
- Hoy cabe en una pantalla de 390×844 sin bajar. En el SE y en 320×568 se ve lo que importa: la cifra, el pago con su botón y las dos cajitas.
- Los números son grandes donde le gustó a Wilmer: horas a 44 px (36 en pantallas bajas), «Debés en total» a 44 y el saldo de cada deuda a 22 px, con el monto alineado a la derecha como en los sobres del BCR (idea de orden, no su diseño).
- Mantiene la simpleza de E2 (todo se toca como una fila) y le suma las cajitas de E1 para lo que son dos datos de un vistazo.
- El monto en colones de la deuda vuelve a Hoy (se había perdido en E1 y E2).
- La matemática y los datos no se tocaron: solo CSS y las funciones que dibujan.

## Contras
- **Sin arte en Hoy y en Deudas** (como E2). Es lo que más distingue a Homecoming; sin él se parece a cualquier app de banco.
- La cifra de Hoy es un número sin dibujo: «Te faltan 1,935 horas» pierde el calor de la ventana con el sol.
- La cabecera y las cajitas son botones que no parecen botones salvo por el chevrón. En Hoy, la cabecera de horas abre el anillo en colones («Debés en total»), y la cajita de «Debés en total» abre lo mismo: dos entradas a la misma hoja.
- Las cajitas a 320 llevan el número a 16 px, más chico que la fila de al lado.
- «Tu plan» sigue plegado (heredado de E2): el orden de ataque y «¿Y si…?» no se ven si no se toca.
- Deslizar una deuda para «Ya pagué» sigue siendo un gesto escondido, y no está probado con dedo.
- A 320 los nombres largos de deuda se parten en dos renglones («Préstamo / Popular») porque el saldo a 22 px les quita sitio; no se corta ni se sale, pero la fila crece.
- A 600 de alto o menos se pierde la fecha de Hoy.

## Pruebas del repo que se romperían
Sale de buscar en `pruebas/` los selectores y textos que cambiaron; no las corrí.
- `hoytest.py`, `v725test.py`: `#hoursCard .runway` y la tarjeta «Horas a casa» (ya no están; viene de E1/E2) y `#untilCard` con «Te quedan…».
- `achtest.py`: `#hoursCard`, `.focus-card` y `.big` de Hoy; los carretes.
- `v727test.py`, `v729test.py`: `#totalCard` ya no tiene la puerta «Ver deuda por deuda» ni `.big`; `#untilCard` ahora es una cajita; `.row-btn` y `#planCard`/`#planHead` (E2).
- `v734test.py`: `#moneyCard` ahora es el contenedor de las dos cajitas y ya no existe `#mnWeek` ni `.big`; `#untilCard`.
- `v751/r7-08.py`, `v751/r10-08.py`, `v751/en-10-t1.py`: el texto «Hasta que te paguen» y `#untilCard` como tarjeta.
- `botonestest.py`, `margenestest.py`: botones iguales en columna y márgenes; las cajitas y el borde nuevo de la fila de deuda.
- `journey.py`, `invariantes.py`: el recorrido de Hoy y `.big`.
- `v710.py`, `stktest.py`, `v751/en-03-t1.py`: usan `.focus-card` en Hoy, que ya no existe en F1.
- No deberían cambiar: `mathcheck.py`, `presupuestocheck.py`, `presupuestotest.py`, respaldo y seguridad.
Pruebas nuevas que haría falta escribir: «qué se ve sin bajar» a los tres tamaños (`sinbajar.py` sirve de base), cabecera y cajitas sin desborde a 320/360/390 con números de 11 y de 5 cifras de horas, y que nada quede por encima de la barra de pestañas.

## Textos nuevos (regla 7)
Tres claves, con paridad en `I18N.es` e `I18N.en` (866 y 866):

| clave | ES | EN |
|---|---|---|
| `f1_faltan` | Te faltan | You still need |
| `f1_horas` | horas de trabajo para salir | work hours to get out of debt |
| `f1_week` | Por semana | Per week |

Ojo para llevarlo a la app:
- «Te faltan» y «horas de trabajo para salir» son el rótulo y la unidad de un número, no una frase armada, pero la regla 7 se cumple mejor con una sola clave con `{hours}` («Te faltan {hours} horas de trabajo para salir»). Así también se puede escribir «1 hora» (hoy, con una hora de deuda, diría «1 horas»).
- Quedan sin uso en esta maqueta `eb_hours`, `tot_open` y `mn_week` (y `hours_open`, `hours_sub` y `until_open`, que E2 ya había soltado). La prueba de paridad no se rompe; hay que decidir si se borran.
- Todo lo demás reusa claves: `eb_total`, `eb_until`, `until_to`, `mn_left_eb`, `mn_short`, `debts_hero`, `until_need_ess`, etc.

## Errores de consola y desbordes medidos
- **Consola:** ninguno en Chromium (`shot.py`, `medir-maq.py F1`, `sinbajar.py`, 8 escenarios de estado), de día y de noche.
- **`verificar-maq.py F1`:** la línea `const WEBP=` es idéntica; tokens de `:root` sin cambios (0 cambiados, 0 nuevos); sin `(?<`; `sw.js` y los demás archivos iguales; `I18N` 866/866 sin claves sueltas.
- **`medir-maq.py F1`:** 18 casos (320/360/390 × día/noche × Hoy/Deudas/Tu plata): sin fallas; `scrollWidth <= innerWidth` en todos.
- **Casos raros** (`estados.py`, a 390, 360 y 320, sin desborde ni número cortado): sin lo básico anotado, lo básico más grande que lo que entra («No alcanza por»), una sola deuda, un nombre de deuda larguísimo y sin espacios, todas las deudas en cero, inglés, sin nombre (aparece la tarjeta del nombre), y horas de 5 cifras (46,768).
- **La medición sí puede fallar:** con `--romper` tal como está, **no falla en F1** (inyecta `.big{font-size:90px}` y F1 ya no usa `.big` en estas tres pantallas: es un hallazgo, no un éxito). Con una versión que también agranda `.f1b`, `.f1-mini .num` y `.lamt` (`medir-f1-romper.py`) fallan los 18 casos (`scrollWidth` entre 496 y 712).
- **Carrete:** la cifra de horas rueda dentro de la cabecera sin saltar de alto (82 px antes, durante y después; el botón «Ya pagué» no se mueve). El recorrido de Hoy ilumina bien la cabecera (`#hoursCard`) y las cajitas abren sus hojas.
- **WebKit de Playwright (Linux)**, solo capturas y una medición (`capturas-webkit/`: 390 de día; Hoy y Deudas a 360 y 320): corre y se ve igual de ordenado. Salen los mismos dos errores «Origin null is not allowed by Access-Control-Allow-Origin» que salen en la base y en E1 y E2 (por abrir con `file://`). A 390 y 360 no hay desborde. A 320 `scrollWidth` es 331: viene de la base (el logo con la letra de repuesto empuja los botones de arriba; ya lo había dicho E1). Con esa letra, mucho más ancha que San Francisco (supongo; no comprobado), «₡16,220,000» pasa 7 a 9 px del aire de la cajita sin cortarse (queda a 6–8 px del borde), y a 320 los rótulos y «En 3 deudas.» se parten en dos renglones. Es el peor caso medido, no lo que se vería en el iPhone.

## No comprobado
- En iPhone ni en Safari real (letra San Francisco, barras de Safari, gesto táctil).
- En Safari real: uso `cqi` y `container-type` (Safari 16 en adelante), `isolation`, `:only-child` y `display:contents` en un `<span>` dentro de un `<button>`; en el WebKit de Playwright funcionan, pero no es el Safari del teléfono. No uso `subgrid` ni `(?<`. En un iOS más viejo que el 16 el número de las cajitas no se achicaría.
- Lectores de pantalla: la cabecera y las cajitas son `<button>` con el texto dentro; no probé qué lee VoiceOver.
- Los tamaños de letra de verdad en el teléfono: la letra de repuesto de Linux puede ser más angosta o más ancha que San Francisco, y «₡16,220,000» a 22 px es lo más justo de toda la maqueta.

## Costo para llevarlo a la app (estimación mía, sin medir)
Entre 25 y 35 horas: lo de E2 (22–32 h, que ya cuenta el gesto de deslizar y las pruebas) más unas 3 h de cabecera, cajitas, la clave con `{hours}` y las pruebas de «sin bajar». Antes de eso, spec y visto bueno de Wilmer, y probarlo en su iPhone.

## Archivos
- `maq-F1/app/` (la copia), `capturas/`, `capturas-se/`, `capturas-568/`, `capturas-webkit/`, `estados/` (capturas de los casos raros), `interac/` (carrete, hojas y recorrido).
- Herramientas, solo en el scratchpad: `f1edit.py` (primera tanda de ediciones exactas; después hice a mano, con la misma regla de «una sola aparición», los arreglos que salieron de mirar las capturas), `sinbajar.py`, `estados.py`, `interac.py`, `zindex.py` y `zindex2.py`, `medir-f1-romper.py`.
- En el repo: `docs/investigacion/2026-10-05/finerd/maquetas/F1/index.html.patch` (contra la v7.55 sin la línea `const WEBP=`; comprobado con `patch --dry-run` y aplicado sobre una copia, da exactamente la maqueta) y este `NOTAS.md`.

## Igualada el 6 oct
Se le aplicaron a F1, F2 y F3 los **mismos 8 cambios** (decididos por el modelo que dirige) para que la comparación sea justa. El resumen de los tres, la tabla única «qué se ve sin bajar», el contraste de F3 y las pruebas están en [`../F-comparacion.md`](../F-comparacion.md). Todo se hizo con un solo guion de ediciones exactas (`../igualar/igualar.py`; cada texto a cambiar aparece una sola vez o para) sobre la copia de antes (`scratchpad/bak-igualar/`). **No comprobado en iPhone ni en Safari real**; 375×647 y 390×664 son alturas supuestas.

### Qué cambió en F1 (`app/index.html`)
1. **Dos cajitas en Hoy:** ya eran «Hasta que te paguen» y «Debés en total». Ahora «hasta el 24» va en `<span class="nw">` con `white-space:nowrap` (no se parte, ES y EN a 390/375/360/320). El CSS de la cajita (`.f1-duo`…`.f1-mini .sub .chev`) quedó entre las marcas `F1-CAJITA`, y las funciones `f1mini` y la nueva `f1cajas(free)` (que arma las dos cajitas) también; F2 y F3 copian esos bloques tal cual.
2. **La cajita:** sin cambios de diseño (es el modelo: `<button>` entero, «›», sin puerta). Medida: 169×103 px a 390, cifra de 21,8 px; igual en F2 y F3.
3. *(no aplica: F1 no tiene sobres)*
4. **«Más abajo»:** `cueCheck` con el reloj de 6,5 s de la spec 6l D2 (`cueK`, `cueGone`, `cueArm`, `cueKey()`).
5. **Pantallas bajas:** `@media (max-height:600px){.f1 .lead{display:none}}` pasó a `@media (max-height:699.98px){.f1-hoy .lead{display:none}}`: solo la fecha de Hoy y con menos de 700. Deudas y Tu plata ya no pierden la frase de bajo el título. La compactación a 700 o menos (menos aire, cifra de 36 px, fila y botón más bajos) no se tocó.
6. **La frase de las horas:** `f1hours()` + `hrsFrase()` (una clave, con plural); «Te faltan» y la cifra de 44 px van en una fila (`.f1p`, flex con salto) y el resto de la frase baja si no cabe: la cabecera mide lo mismo que antes. Claves: `hrs_left`, `hrs_left_1`; **borradas** `f1_faltan` y `f1_horas`. `f1_week` se queda.
7. «Ya pagué» ya era el botón normal; comprobado.
8. *(no aplica: es de F3)*

### Lo de arriba que ya no vale
- «Qué cambió»: `f1head()` ya no dibuja la cabecera de horas (la dibuja `f1hours()`); `f1head()` sigue en «Debés en total» de Deudas.
- «Dónde me aparté», punto 6, y el CSS de `@media (max-height:600px)`: ya no valen. La fecha de Hoy se esconde a menos de 700 y nada más se esconde por la altura.
- La tabla «¿Qué se ve sin bajar?» de arriba: la reemplaza esta, medida con el mismo guion que F2 y F3 (`../igualar/medir-igual.py`):

| Entero sin bajar | 390x844 | 375x667 | 375x647 | 390x664 | 320x568 |
|---|---|---|---|---|---|
| *Pestañas empiezan en (y)* | 764 | 587 | 567 | 584 | 488 |
| **Hoy** | | | | | |
| La frase de las horas | sí | sí | sí | sí | sí |
| El próximo pago | sí | sí | sí | sí | sí |
| «Ya pagué» del pago | sí | sí | sí | sí | sí |
| Caja «Hasta que te paguen» | sí | sí | sí | sí | sí |
| Caja «Debés en total» | sí | sí | sí | sí | sí |
| «¿Te cayó plata extra?» | sí | sí | no | sí | no |
| **Deudas** | | | | | |
| «Debés en total» (cabecera) | sí | sí | sí | sí | sí |
| Fila 1 entera | sí | sí | sí | sí | sí |
| Saldo de la fila 1 | sí | sí | sí | sí | sí |
| Fila 2 entera | sí | sí | sí | sí | no |
| Fila 3 entera | sí | no | no | sí | no |
| «+ Agregar una deuda» | sí | no | no | no | no |

  A 320×568, Deudas pasó de 2 filas enteras a 1: ya no se esconde la frase de bajo el título.
- «Textos nuevos»: ahora son `hrs_left`, `hrs_left_1` y `f1_week` (las dos primeras, con la cifra en un `<span>`; la de una hora lleva `{hours}` en vez de un «1» fijo). `I18N` queda en 866 y 866.
- «Errores de consola y desbordes»: `verificar-maq.py F1` da `WEBP` igual, 0 tokens cambiados, sin `(?<`, `I18N` 866/866; `medir-maq.py F1`: 18 casos, 0 fallas, sin errores de consola. El `--romper` de siempre sigue sin fallar en F1 (ya no usa `.big`); `medir-f1-romper.py` (ahora también agranda la cifra de la frase) falla los 18 casos.
- Las pruebas nuevas (`../igualar/pruebas-igualar.py`: 485 comprobaciones pasan, con las copias de antes fallan 133), el recorrido (los pasos de Hoy, Deudas y Tu plata a 3 tamaños, día y noche) y `invariantes`/`journey` de la v7.55 (JSON igual al de la base salvo la cuenta de claves) pasan con F1.
- Capturas nuevas (con «Más abajo» ya ida, esperando 7,5 s): `capturas/`, `capturas-se/` y `capturas-568/` en el scratchpad; las de antes están en `antes-6oct/`.
