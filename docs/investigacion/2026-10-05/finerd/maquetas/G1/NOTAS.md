# G1 · E2 con las cajitas de E1: notas de la maqueta

Copia: `scratchpad/maq-G1/app/` (sale de `maq-E2/app`, que sale de la v7.55; `app/` del repo no se tocó). Solo cambió `index.html`; `sw.js` y lo demás quedaron igual (la prueba `verificar-maq.py` lo confirma, y la línea `const WEBP=` tiene el mismo md5). Capturas: `capturas/` (390×844, día y noche, Hoy, Deudas y Tu plata, más `deudas-otro-modo-390-*`: Deudas en carrusel) y `capturas-se/` (375×667). Parche contra la v7.55: `index.html.patch` (comprobado con `patch --dry-run`: aplicado a la base da exactamente la maqueta).

**No comprobado en iPhone ni en Safari real.** Todo se midió en Chromium. `color-mix` no se usa acá, pero el carrusel de E3 usa `scroll-snap` y no se probó con dedo.

## Qué es
Solo piezas que Wilmer ya vio, sin agregar nada propio:
- Hoy, Deudas y Tu plata son **E2** tal cual (la fila destacada del próximo pago con ₡140,000, «Ya pagué» y las filas).
- Las dos filas de E2 «Tu deuda, en horas de trabajo» y «Hasta que te paguen» se cambian por **las dos cajitas de E1**, en una fila de dos, debajo del pago: el mismo componente `.mini` (ids `hoursCard` y `untilCard`), el mismo marcado y el mismo CSS de E1, copiados con un script que exige que cada texto aparezca una sola vez. Contenido igual que en E1: «Tu deuda, en horas de trabajo · 1,935 h · Ver deuda por deuda» y «Hasta que te paguen · ₡41,292 · Te quedan hasta el 24 · Ver de dónde sale» (el rótulo es la clave `eb_hours`, que dice «Tu deuda, en horas de trabajo»). A menos de 360 px van en columna, como en E1.
- **Deudas arranca en la lista de E2.** Debajo de la lista hay una fila «Ver de a una» que cambia al **carrusel de E3** (las mismas tarjetas de E3: franja del color del anillo, saldo, «toca pagar el 5», barra, «28% pagado», puntitos), y en el carrusel una fila «Ver todas en lista» que vuelve. El mecanismo es el de F2 (`f2_list` «Ver todas en lista» / «See all as a list», `f2_one` «Ver de a una» / «See one at a time»; una variable en memoria, `dList`; recargar vuelve a la lista; el foco vuelve a la fila después del cambio). No se usan los sobres de F2.

## Qué cambió respecto de E2 (`index.html`; líneas de la copia sin la línea WEBP, ver el parche)
- **CSS**, líneas 495–522: un bloque al final del `<style>` con el CSS de las cajitas (E1: `.e1-duo`, `.mini`), el CSS del carrusel (E3: `.dcar*`, `.e3-deudas`) y tres ajustes que hacen falta por estar dentro de la lista de E2: `.lstv .e1-duo>.card` (si no, `.lstv .card` las deja planas y sin fondo), `.lstv .mini .eyebrow` (el rótulo con el mismo peso que en E1) y `.lstv .e1-duo{margin:16px 0 20px}`; y `.lstv .lst.dm-l` (quita la doble raya entre la última deuda y la fila del cambio). `:root` no cambió y no hay colores nuevos.
- **`vToday()`** (1625, cajitas en 1641): las dos filas se cambiaron por `<div class="e1-duo">…</div>`. La tira de filas se cierra antes de las cajitas y se abre otra para «¿Cómo funciona esta pantalla?», que sigue al final, como en E2.
- **`vDebts()`** (1657; carrusel en 1686 y cambio en 1687): el marcado del carrusel se copió de E3 (`rk`, `rc`, `pp`, `ord`, `carC`); el bloque «Tus deudas» muestra la lista de E2 (sin tocar, con el grupo de cuotas) o el carrusel, según `dList`, y debajo la fila del cambio (solo con más de una deuda).
- **Antes de `vToday()`** (1621–1624): `let dList=true` y el oyente de scroll de los puntitos del carrusel (sacado del de E3; el parallax de E3 no se trajo porque en G1 no hay arte de fondo).
- **Clic** (2757): `case 'dmode'`.
- **Sin cambios** en la matemática, los datos ni `sw.js`.

## ¿Quedó algo repetido?
Nada quedó repetido dentro de Hoy, así que no quité nada de E2. Dos cosas que sí cambian, para que lo sepas:
- Se pierde de Hoy el «₡16,220,000» que E2 traía de bajada en la fila de las horas (la cajita de E1 no lo trae). El monto sigue en Deudas («Debés en total»).
- En el carrusel de Deudas no están «₡140,000 al mes» ni el grupo de cuotas con su total; en la lista sí (es lo que ya perdía E3).

## Textos nuevos (regla 7), en español y en inglés (paridad 1:1: 866 y 866 claves)
- `until_to` (ya estaba en E2): «hasta el {payday}» / «until the {payday}». Ahora no se usa en Hoy (la cajita usa `r_left`) pero se dejó.
- `e3_pct` (de E3): «{pct}% pagado» / «{pct}% paid».
- `f2_list` y `f2_one` (de F2): «Ver todas en lista» / «See all as a list» y «Ver de a una» / «See one at a time».

## Qué se ve sin bajar (E2 contra G1)
Mismo guion para E2, E3, G1 y G2: `scratchpad/g-sinbajar.py`. Un elemento cuenta («sí») si su rectángulo entero queda dentro de la pantalla y por encima de la barra de pestañas (`nav.tabs`); «en parte» si asoma. La barra empieza en y=764 (844 de alto) y en y=587 (667 de alto). Día y noche dan lo mismo.

**Hoy · E2 y G1** (día; de noche da igual)

| Elemento | E2 390×844 | G1 390×844 | E2 375×667 | G1 375×667 |
|---|---|---|---|---|
| título «Hola, Wilmer» | sí | sí | sí | sí |
| pago que sigue: cifra ₡140,000 | sí | sí | sí | sí |
| botón «Ya pagué» | sí | sí | sí | sí |
| puerta «Ver los 3 pagos del mes» | sí | sí | sí | sí |
| «¿Te cayó plata extra?» | sí | sí | sí | sí |
| «Tu deuda en horas» (cajita o fila) | sí | sí | sí | en parte |
| «Hasta que te paguen» (cajita o fila) | sí | sí | en parte | en parte |
| «¿Cómo funciona esta pantalla?» | sí | en parte | no | no |

**Deudas · E2 y G1 (arranque)** (día; de noche da igual)

| Elemento | E2 390×844 | G1 390×844 | E2 375×667 | G1 375×667 |
|---|---|---|---|---|
| «Debés en total»: cifra | sí | sí | sí | sí |
| «Ver deuda por deuda» | sí | sí | sí | sí |
| saldo de la primera deuda | sí | sí | sí | sí |
| «+ Agregar una deuda» | sí | no | no | no |

- E2 390x844: 3 enteras, 0 asoman, de 3
- G1 390x844: 3 enteras, 0 asoman, de 3
- E2 375x667: 1 enteras, 1 asoman, de 3
- G1 375x667: 1 enteras, 1 asoman, de 3

- Con 390×844, G1 muestra enteras las dos cajitas y todo lo de E2; solo «¿Cómo funciona esta pantalla?» pasa de «sí» a «en parte» (baja de y=609 a y=730, 121 px, porque las cajitas miden 234 px de alto contra 128 de las dos filas; las puertas se parten en dos renglones, igual que en E1).
- Con 375×667, G1 muestra el pago, «Ya pagué», «Ver los 3 pagos» y «¿Te cayó plata extra?» enteros; las cajitas asoman (112 de 234 px: se ve el rótulo y el número, no las puertas). Para verlas enteras faltan 122 px (la parte de abajo de las cajitas está en y=709 y la barra en 587).
- Deudas arranca igual que E2 (la lista es la misma). El cambio de modo cuesta una fila de 64 px debajo de las deudas: a 390×844 la fila queda a 1 px de verse entera (701–765 contra la barra en 764); a 375×667 no se ve.
- Deudas en el otro modo (carrusel), a 390×844: se ve una tarjeta entera y la siguiente asoma; la fila «Ver todas en lista» y «+ Agregar una deuda» quedan enteras. A 375×667 asoman dos tarjetas y ninguna está entera.

## Medido (Chromium; ninguna prueba del repo corrió)
- `verificar-maq.py G1`: tokens de `:root` iguales a la base (0 cambiados, 0 nuevos), `I18N` 866 = 866 sin claves sueltas, sin `(?<`, `WEBP` con el mismo md5, `sw.js` y los demás archivos iguales.
- `medir-maq.py G1` (320, 360 y 390 × día y noche × Hoy, Deudas y Tu plata, 18 casos): 0 desbordes, 0 botones cortados, 0 errores de consola. La medición falla cuando debe: con `--romper` da 6 fallas.
- Deudas en el otro modo (carrusel), a 320, 360 y 390 × día y noche: 0 desbordes y 0 errores (`scratchpad/g-otro-desborde.py`).
- Interacciones con toques reales (`scratchpad/g-interaccion.py`, con `assert`): arranca en lista; un toque en «Ver de a una» pasa al carrusel y el foco queda en la fila; otro toque vuelve; recargar vuelve a la lista; tocar una deuda abre su hoja; «Ya pagué» abre la hoja del pago; las puertas de las dos cajitas abren sus hojas; 0 errores de consola.
- Inglés a 320 px: las cajitas, la fila del cambio («See one at a time», «See all as a list») y «28% paid» salen bien, sin desborde.

## Pros
- Es la simpleza de E2 con lo que a Wilmer le gustó de E1: las dos cajitas dan los números grandes sin perder la lista.
- A 390×844 todo Hoy cabe, cajitas incluidas.
- Deudas deja elegir: la lista (se comparan las deudas de un vistazo) o el carrusel (se ven los números grandes y el avance de cada una).

## Contras (honestos)
- Hoy queda más alto que E2 (las cajitas miden 234 px contra 2 filas de 64): a 375×667 las cajitas no se ven enteras y «¿Cómo funciona esta pantalla?» queda fuera a los dos tamaños.
- Las puertas de las cajitas se parten en dos renglones («Ver deuda / por deuda», «Ver de dónde / sale») y «Te quedan hasta el 24» se parte antes del «24»; es lo mismo que ya tenía E1.
- Las cajitas son tarjetas dentro de una pantalla de filas: es la mezcla que Wilmer pidió, pero se nota (de día, `--card` sobre el fondo casi no se distingue, igual que en E1).
- El cambio lista ⇄ carrusel no se recuerda: recargar vuelve a la lista (es lo que se pidió: solo en memoria).
- Se heredan los contras de E2 (gesto de deslizar escondido, «Tu plan» plegado) y los del carrusel de E3 (falta que el carrusel siga al foco del teclado y diga «2 de 3» al lector de pantalla).
- Las animaciones de entrada de E1 (fundido con 8 px de subida) no se trajeron: no son parte de las cajitas.

## Costo y pruebas del repo
No se estimó ni se corrió ninguna prueba del repo. Rompe lo mismo que E1, E2 y E3 (selectores `.card`, `.door`, `.row-btn`, `#hoursCard`, `#untilCard`, las filas de Deudas), y se suma el cambio de modo, que necesita su prueba.
