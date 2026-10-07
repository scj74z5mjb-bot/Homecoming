# G2 · E3 con el arte más bajo: notas de la maqueta

(Antes se llamaba «E3 sin perder información»; el nombre se cambió porque sí pierde cosas de Hoy: ver «Contras».)

Copia: `scratchpad/maq-G2/app/` (sale de `maq-E3/app`, que sale de la v7.55; `app/` del repo no se tocó). Solo cambió `index.html`; `sw.js` y lo demás quedaron igual (`verificar-maq.py` lo confirma y la línea `const WEBP=` tiene el mismo md5). Capturas: `capturas/` (390×844, día y noche, Hoy, Deudas y Tu plata, más `deudas-otro-modo-390-*`: Deudas en lista) y `capturas-se/` (375×667). Parche contra la v7.55: `index.html.patch` (comprobado con `patch --dry-run`: aplicado a la base da exactamente la maqueta).

**Ajuste del 7 oct** (aprobado por Wilmer): en Hoy, «¿Cómo funciona esta pantalla?» baja al final y «¿Te cayó plata extra?» es una fila, como en E1; ver su sección más abajo. Las tablas y números de las secciones anteriores son de antes del ajuste.

**No comprobado en iPhone ni en Safari real.** Todo se midió en Chromium (`color-mix` necesita Safari 16.2 o más nuevo; sin él el velo del arte queda al 100 %, que es justo lo que se ve acá en Hoy).

## Qué es
- Todo es **E3**: el arte de la ventana detrás del pago, el ₡140,000 sobre el arte, «Ya pagué» en albaricoque, el carrusel de deudas como está en E3 y Tu plata con la mesa (y el parallax de 10 px de E3, que no se tocó).
- **Una sola cosa de lo que pediste:** el arte de arriba de Hoy y de Tu plata es más bajo. Se recortó, no se estiró ni se deformó (el ancho del dibujo quedó en 118 %, 96 % y 80 %, igual que en E3; solo cambiaron el recorte de arriba, el aire y el velo). No se dibujó nada (regla 8). No hay bandas que se mueven ni efectos nuevos.
- **Las dos cajitas de E1.** E3 no traía las cajitas de E1: traía las dos tarjetas grandes de siempre (la de las horas, con «₡16,220,000 · a ₡8,382 la hora de trabajo» y «Horas a casa», y la de «Hasta que te paguen» con la billetera). Se cambiaron por las dos cajitas de E1, tal cual: el mismo componente `.mini` (ids `hoursCard` y `untilCard`), el mismo marcado y el mismo CSS, en una fila de dos. A menos de 360 px van en columna.
- **Deudas arranca en el carrusel de E3**, tal cual. Debajo del carrusel, la fila «Ver todas en lista» cambia a **la lista de E2** (las mismas filas: icono, nombre, «toca pagar el 5 · ₡140,000 al mes», saldo, barra de avance, el grupo de cuotas y el deslizar a la izquierda con «Ya pagué»), y «Ver de a una» vuelve. Mecanismo de F2 (`f2_list`, `f2_one`; variable en memoria `dList`; recargar vuelve al carrusel; el foco vuelve a la fila). No se usan los sobres de F2.

## Cuánto bajó el arte (Hoy y Tu plata)
Cada número sale de dos cosas: el aire de arriba del texto (porcentaje del ancho de la tarjeta) y cuánto se recorta el dibujo por arriba (el dibujo es de 4:3 y no se escaló distinto).

| | E3 | G2 | Se ahorra |
|---|---|---|---|
| Hoy, aire de arriba | 43 % del ancho (150 px a 390) | 26 % (91 px a 390) | 59 px |
| Hoy, alto de la tarjeta, 390 | 433 px | 374 px | 59 px |
| Hoy, alto de la tarjeta, 375 | 424 px | 367 px | 57 px |
| Hoy, recorte de arriba del dibujo | −21 % | −36 % (se pierde más de arriba: queda el sol con sus rayos, las montañas y el lago; se va la orilla de la ventana con la taza) | |
| Hoy, velo | de transparente (55 %) a 85 % de `--hero` (74 %) | de transparente (54 %) a `--hero` lleno (69 %) | |
| Tu plata, aire de arriba | 32 % | 24 % | |
| Tu plata, alto de la tarjeta, 390 | 330 px | 302 px | 28 px |
| Tu plata, alto de la tarjeta, 375 | 323 px | 296 px | 27 px |
| Tu plata, a menos de 360 px | aire 24 % | aire 20 % | |

Por qué el velo de Hoy llega lleno (E3: 85 %): con el texto más arriba, la taza y la orilla de la ventana quedaban como fantasma detrás del ₡140,000. Así el dibujo se recorta limpio por abajo; en Tu plata se dejó el 85 % de E3 porque ahí el fantasma no cae detrás del número. Se probaron las dos versiones de Hoy; la de velo lleno se ve más limpia, pero es una decisión de gusto de Wilmer (cambiar a 85 % es un valor: `HOY_ALFA` en `scratchpad/g-build.py`).

## Qué cambió respecto de E3 (`index.html`; líneas de la copia sin la línea WEBP, ver el parche)
- **CSS del arte**, líneas 459–471 y 490: los valores de arriba, editados en las reglas de E3 (no hay reglas nuevas).
- **CSS nuevo**, líneas 492–537: las reglas de las filas de E2 (`.lst`, `.lrow`, `.lico`, `.lbar`, `.lsw`…, sin las `.lstv`) y el CSS de las cajitas de E1 (`.e1-duo`, `.mini`) con el rótulo en minúscula como en E1 (el resto de E3 lleva los rótulos en mayúscula: se nota la diferencia). `:root` no cambió y no hay colores nuevos.
- **`vToday()`** (1642; cajitas en 1655): las dos tarjetas grandes se cambiaron por `<div class="e1-duo">…</div>`.
- **`vDebts()`** (1669; carrusel en 1696 y lista en 1699): el carrusel de E3 queda como `carC`; la lista de E2 se arma con la `drow` de E2 (`lstC`); la sección «Tus deudas» muestra una o la otra según `dList`, con la fila «Ver todas en lista» / «Ver de a una» debajo y «+ Agregar una deuda» al final.
- **Ayudantes de E2** antes del oyente de scroll de E3 (1629–1641): `let dList=false`, `LICO`, `lico()`, `lrow()` y `debtPct()` (copiados de E2).
- **Deslizar** de E2 (2758) y **clic** `case 'dmode'` (2767).
- **Sin cambios** en la matemática, los datos ni `sw.js`.

## Textos nuevos (regla 7), en español y en inglés (paridad 1:1: 865 y 865 claves)
- `f2_list` y `f2_one` (de F2): «Ver todas en lista» / «See all as a list» y «Ver de a una» / «See one at a time». `e3_pct` ya estaba en E3.

## Qué se ve sin bajar (E3 contra G2)
Mismo guion para E2, E3, G1 y G2: `scratchpad/g-sinbajar.py`. Un elemento cuenta («sí») si su rectángulo entero queda dentro de la pantalla y por encima de la barra de pestañas (`nav.tabs`); «en parte» si asoma. La barra empieza en y=764 (844 de alto) y en y=587 (667 de alto). Día y noche dan lo mismo.

**Hoy · E3 y G2** (día; de noche da igual)

| Elemento | E3 390×844 | G2 390×844 | E3 375×667 | G2 375×667 |
|---|---|---|---|---|
| título «Hola, Wilmer» | sí | sí | sí | sí |
| pago que sigue: cifra ₡140,000 | sí | sí | sí | sí |
| botón «Ya pagué» | sí | sí | sí | sí |
| puerta «Ver los 3 pagos del mes» | sí | sí | no | sí |
| «¿Te cayó plata extra?» | sí | sí | no | no |
| «Tu deuda en horas» (cajita o fila) | no | en parte | no | no |
| «Hasta que te paguen» (cajita o fila) | no | en parte | no | no |
| «¿Cómo funciona esta pantalla?» | sí | sí | sí | sí |

**Deudas · E3 y G2 (arranque)** (día; de noche da igual)

| Elemento | E3 390×844 | G2 390×844 | E3 375×667 | G2 375×667 |
|---|---|---|---|---|
| «Debés en total»: cifra | sí | sí | sí | sí |
| «Ver deuda por deuda» | sí | sí | sí | sí |
| saldo de la primera deuda | sí | sí | en parte | en parte |
| «+ Agregar una deuda» | sí | en parte | no | no |

- E3 390x844: 1 enteras, 1 asoman, de 3
- G2 390x844: 1 enteras, 1 asoman, de 3
- E3 375x667: 0 enteras, 2 asoman, de 3
- G2 375x667: 0 enteras, 2 asoman, de 3

- **El objetivo no se logra solo con el arte.** A 375×667 G2 muestra entero el pago, «Ya pagué» (476–527) y «Ver los 3 pagos del mes» (537–581; en E3 estaba fuera), pero «¿Te cayó plata extra?» y las dos cajitas quedan abajo de la barra: las cajitas empiezan en y=699 y terminan en 933, con la barra en 587 (faltan 346 px). **Medido sin dibujo alguno** (solo 22 px de aire arriba del texto), las cajitas empezarían en y=634: ni siquiera arriba cabrían. A 390×844 las cajitas asoman (706–939 contra 764). Lo que ocupa el lugar es lo de E3 que no se tocó: «¿Cómo funciona esta pantalla?» arriba (58 px con su aire), el pago (367 px), «¿Te cayó plata extra?» (62 + 20 px) y las cajitas (234 px, porque las puertas se parten en dos renglones). Palancas medidas, que no se aplicaron porque no estaban pedidas: bajar «¿Cómo funciona esta pantalla?» al final como en E1 y E2 (58 px), y que «¿Te cayó plata extra?» sea fila como en E1 (hoy es una tarjeta de 62 px).
- **Carrusel de Deudas, como en E3:** a 390×844 se ve una tarjeta entera y la segunda asoma; a 375×667 ninguna está entera (el saldo de la primera asoma: 577–615 contra la barra en 587). La fila «Ver todas en lista» cuesta 44 px más: en E3 «+ Agregar una deuda» estaba entero a 390×844 y ahora asoma.

## Ajuste del 7 oct (aprobado por Wilmer): «¿Cómo funciona esta pantalla?» al final y «¿Te cayó plata extra?» como fila
Solo Hoy. Nada más cambió (Deudas, Tu plata, el arte, las cajitas, el carrusel y la matemática quedan igual; las tablas de arriba son de **antes** del ajuste).

**Qué se movió** (las piezas salen de `maq-E1/app`, tal cual):
- **«¿Cómo funciona esta pantalla?»** sale de debajo de «Hoy es lunes…» y baja al final de la pestaña, después de las cajitas (`door('tour',…,'how e1-end',' data-tt="today"')`; regla `.how.e1-end{margin:4px 0 0}`). Sigue siendo la misma puerta: tocarla abre el recorrido de Hoy (probado con un toque real). Las demás pestañas no se tocaron: ahí sigue arriba.
- **«¿Te cayó plata extra?»** deja de ser `<section class="card fila">` (62 px) y pasa a `<div class="e1-row" id="extraCard">` con la fila-puerta de texto con chevrón de E1 (44 px, sin fondo ni borde; reglas `.e1-row{margin:-4px 0 16px}.e1-row .door{padding:8px 0}`). Tocarla abre la hoja de siempre (probado). La regla vieja `.card.fila` quedó sin uso, como en E1 (no se borró).
- **Dónde quedó** (`index.html` de la copia sin la línea WEBP): CSS nuevo en 538–539, `vToday()` en 1644 (fila extra en 1656, puerta del recorrido en 1662), `vDebts()` en 1672. Cuatro ediciones exactas, cada una sobre texto que aparecía una sola vez. Sin textos nuevos (las claves ya existían: 865 y 865).

**Qué se ve entero sin bajar en Hoy** (mismo guion `g-sinbajar.py`; día y noche dan lo mismo; arriba de la barra de pestañas, que empieza en y=764 a 844 de alto y en y=587 a 667). Cada celda: antes → después.

| Elemento | 390×844 | 375×667 |
|---|---|---|
| título «Hola, Wilmer» | sí → sí (91–131) | sí → sí (91–131) |
| pago que sigue: cifra ₡140,000 | sí → sí (346–411 → 294–359) | sí → sí (343–405 → 291–353) |
| botón «Ya pagué» | sí → sí (482–534 → 430–482) | sí → sí (476–527 → 424–475) |
| puerta «Ver los 3 pagos del mes» | sí → sí (544–588 → 492–536) | sí → sí (537–581 → 485–529) |
| «¿Te cayó plata extra?» | sí → sí (626–688 → 570–614) | **no → en parte** (619–681 → 563–607) |
| «Tu deuda en horas» (cajita) | en parte → en parte (706–939 → 630–863) | no → no (699–933 → 623–857) |
| «Hasta que te paguen» (cajita) | en parte → en parte (706–939 → 630–863) | no → no (699–933 → 623–857) |
| «¿Cómo funciona esta pantalla?» | **sí → no** (174–218 → 883–927) | **sí → no** (174–218 → 877–921) |

- **Enteros:** a 390×844 de 6 a 5 de 8 (se va «¿Cómo funciona…?», a propósito) y a 375×667 de 5 a 4 de 8 (igual). Todo lo demás de Hoy subió 76 px (52 de la puerta que se fue de arriba, 18 de la fila más baja y 6 de aire).
- **Las cajitas siguen sin verse enteras sin bajar.** A 390×844 asoman 134 px de 233 (antes 58 de 233; barra en 764). A 375×667 empiezan en y=623 con la barra en 587: no se ve ni el rótulo (antes 112 px debajo de la barra, ahora 36). El ajuste las acerca, no las trae. «¿Te cayó plata extra?» a 375×667 asoma (563–607 contra 587: se ven 24 de 44 px, la puerta cortada).
- **Deudas no cambió** (mismas medidas que arriba: 1 entera, 1 asoma, de 3 a 390×844; 0 enteras, 2 asoman a 375×667).

**Medido de nuevo con el ajuste (Chromium; ninguna prueba del repo corrió):**
- `verificar-maq.py G2`: igual que antes (tokens de `:root` iguales a la base, `I18N` 865 = 865, sin `(?<`, `WEBP` con el mismo md5, `sw.js` y demás archivos iguales).
- `medir-maq.py G2` (18 casos): 0 errores de consola; Hoy y Tu plata sin nada cortado y 0 desborde horizontal en los 18. **Marca 6 «cortados» y es a propósito, igual que antes:** son las tarjetas 2 y 3 del carrusel de Deudas («Préstamo Popular» y «Carro»), 2 por caso en los 6 casos de Deudas (320, 360 y 390 × día y noche): están a la derecha dentro del contenedor que se desliza. No se escondió ni se cambió la medición.
- Con toques reales a 390 y 320 px: el orden de Hoy es título, frase, pago, fila extra, cajitas, «¿Cómo funciona…?»; al final del scroll la puerta queda entera encima de la barra (732 contra 764 a 390×844); tocarla abre el recorrido y tocar la fila extra abre su hoja; 0 errores de consola.
- Capturas rehechas (`capturas/`, `capturas-se/`, `deudas-otro-modo` incluido): las cuatro de Hoy cambiaron y se miraron una por una; las de Deudas y Tu plata salieron idénticas píxel a píxel a las de antes (comparadas con las anteriores). Parche `index.html.patch` rehecho (`patch --dry-run` contra la v7.55 sin la línea WEBP, y aplicado da exactamente la maqueta). Imágenes comparativas rehechas: `g-hoy-390-dia.jpg`, `g-hoy-375x667-dia.jpg` y `g-hoy-390-noche.jpg` (mismos rótulos; el de G2 sigue diciendo «E3 con arte más bajo + cajitas»).
- **No comprobado en iPhone ni en Safari real.** `scratchpad/g-build.py` no se actualizó: si se vuelve a correr, rehace G2 sin este ajuste.
- **Pruebas del repo que además se tocan:** `#extraCard` ya no es una tarjeta (`.card`) sino una fila, y «¿Cómo funciona esta pantalla?» de Hoy ya no es el primer elemento después de la frase (lo que busque eso en `iniciotest`, `v729test` o `hoytest` se puede romper; no se corrieron ni se revisó cuáles lo buscan).

## Medido (Chromium; ninguna prueba del repo corrió)
- `verificar-maq.py G2`: tokens de `:root` iguales a la base, `I18N` 865 = 865 sin claves sueltas, sin `(?<`, `WEBP` con el mismo md5, `sw.js` y demás archivos iguales.
- `medir-maq.py G2` (320, 360 y 390 × día y noche × Hoy, Deudas y Tu plata, 18 casos): 0 errores de consola y 0 desborde horizontal (`scrollWidth` = ancho en los 18). **Marca 6 «cortados» y es a propósito**, igual que en E3: las tarjetas 2 y 3 del carrusel («Préstamo Popular» y «Carro») están a la derecha de la pantalla, dentro del contenedor que se desliza. No se escondió ni se cambió la medición.
- Deudas en el otro modo (lista), a 320, 360 y 390 × día y noche: 0 desbordes, 0 botones cortados y 0 errores (`scratchpad/g-otro-desborde.py`).
- Interacciones con toques reales (`scratchpad/g-interaccion.py`, con `assert`): arranca en el carrusel; un toque en «Ver todas en lista» pasa a la lista y el foco queda en la fila; otro toque vuelve; recargar vuelve al carrusel; tocar una deuda abre su hoja; «Ya pagué» abre la hoja del pago; las puertas de las dos cajitas abren sus hojas; 0 errores de consola.
- Capturas a 320 y 360 de Hoy y Tu plata, día y noche, miradas una por una: el rótulo «LO QUE TE QUEDA» roza el borde de la billetera a 320 (queda detrás del velo y se lee), nada se corta.
- Inglés a 320 px: las cajitas, la fila del cambio y «28% paid» salen bien, sin desborde.

## Pros
- Se queda lo que a Wilmer le gustó de E3: el realce del arte, el número sobre el dibujo y el carrusel con los números grandes.
- El pago con «Ya pagué» y su puerta caben enteros a 375×667 (en E3 la puerta quedaba abajo de la barra y «Ya pagué» justo en el borde, 584 contra 587).
- La lista de E2 está a un toque para quien quiera comparar las deudas de un vistazo.

## Contras (honestos)
- **No se cumple que se vean las cajitas sin bajar** (ver arriba): hace falta tocar otra cosa de Hoy además del arte.
- El arte queda como una tira de unos 90 px: el sol y las montañas se ven, pero ya no «manda» tanto como en E3, y el marco de la ventana y la taza se pierden. El arte definitivo (prompt en las notas de E3) tendría que pensarse para esa tira.
- Los rótulos de las cajitas van en minúscula (E1) y los de las demás tarjetas de E3 en mayúscula: se ven dos estilos en la misma pantalla.
- Se pierde de Hoy lo que traían las tarjetas grandes de E3: «₡16,220,000 · a ₡8,382 la hora de trabajo», «Horas a casa» con su carrete, los avisos de tasa supuesta y de compras a cuotas y la billetera de «Hasta que te paguen». Sigue un toque más allá, en «Ver deuda por deuda». **Ojo:** el aviso de tasa supuesta es información honesta que antes se veía sin tocar nada.
- El carrusel de E3 no trae «₡140,000 al mes» ni el grupo de cuotas; la lista de E2 sí.
- El cambio no se recuerda (solo en memoria, como se pidió).
- Se heredan los contras de E3: el parallax de 10 px casi no se ve y en iPhone un oyente de scroll puede trabarse; el carrusel no sigue el foco del teclado ni dice «2 de 3» al lector de pantalla; el velo necesita Safari 16.2.

## Costo y pruebas del repo
No se estimó ni se corrió ninguna prueba del repo. Rompe lo mismo que E3 (`botonestest` por las tarjetas del carrusel fuera de pantalla, `v727test`, `v729test`, `cuotastest`, `iniciotest`, `qtest`, `v751/r2-04`: ver las notas de E3) y se suman `#hoursCard` y `#untilCard`, que ahora son cajitas.
