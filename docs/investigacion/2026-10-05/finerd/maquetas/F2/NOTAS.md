# F2 · «Sobres» (carrusel tipo BCR + cajitas de E1): notas de la maqueta

> **Ojo (6 oct):** esta nota se escribió **antes** de igualar las tres maquetas. La sección «Igualada el 6 oct», al final, manda donde se contradice con lo de arriba; lo que ya no vale está listado ahí.

Copia: `scratchpad/maq-F2/app/` (sale de `maq-E1/app`, que sale de la v7.55). El `app/` del repo no se tocó. Sin git, sin publicar.
Solo cambió `index.html`; `sw.js` y los demás archivos de `app/` quedaron igual (lo comprobó `verificar-maq.py`). La línea `const WEBP=` no se tocó y no se imprimió en ningún momento.
El parche (`index.html.patch`) es contra la v7.55 sin esa línea y trae **E1 más F2**, porque F2 parte de la copia de E1. Se aplica limpio (`patch --dry-run` y el resultado es byte por byte el archivo de la maqueta).

**No comprobado en iPhone ni en Safari real.** Todo se midió en Chromium (Playwright, Linux). Ahí el texto sale con una letra de repuesto más ancha que San Francisco: en el iPhone algunos renglones (la bajada de Deudas a 375, «Hasta que te paguen» en la cajita) probablemente caben en uno menos. Las medidas de abajo son, por eso, el peor caso. Tampoco probé el deslizar con el dedo (solo `scrollLeft` y las flechas del teclado), ni VoiceOver, ni WebKit.

## Qué es
- **Deudas:** «Debés en total» arriba (44 px, sin tarjeta); debajo, un carrusel de sobres al 82 % del ancho de la pantalla, con el borde del siguiente asomando (38 px a 390, 33 a 360, 26 a 320), puntitos y «1 de 3». Cada sobre: franja de 6 px del color de su pedazo del anillo, nombre, saldo a 40 px, «toca pagar el 15 · ₡140,000 al mes», barra de avance del mismo color y «Ya pagué» adentro. Debajo, la fila «Ver todas en lista», que cambia a la lista de E2 (círculo con icono, nombre, bajada, saldo, flecha, barra fina) y vuelve con «Ver de a una».
- **Hoy:** las horas grandes arriba (44 px, sin arte): «Te faltan» / **1,935** / «horas de trabajo para salir»; después la tarjeta del próximo pago de E1 y las dos cajitas de E1.
- **Tu plata:** igual que E1. Lo comprobé: las 6 capturas (390/360/320, día y noche) son idénticas píxel por píxel a las de E1.

## Qué cambió (`app/index.html` de la maqueta; las líneas son de esta copia)
- **CSS, líneas 476–539:** un bloque al final del `<style>`, con marcas para cortarlo: `F2-HOY` (477–490), `F2-TOTAL` (491–499), **`F2-SOBRE` (500–523)**, `F2-LISTA` (524–537) y la entrada con fundido (538–539). No cambia ninguna regla vieja ni `:root`; solo usa tokens que ya existen (`--card`, `--hair`, `--line`, `--muted`, `--text`, `--cta`, `--green`, `--accent`, `--accent-soft`, `--ring-1…6`, `--t-rotulo`, `--t-lectura`, `--ui`).
- **JS nuevo, líneas 1632–1657**, antes de `vToday`: `f2Rank()`, `f2Color()`, `f2Pct()`, `f2Sub()`, **`f2Sobre()`**, `f2Deudas()`, el oyente de scroll de los puntitos (marcas `F2-SOBRE`) y `f2Lrow()` con sus iconos (marcas `F2-LISTA`). Solo dibujan y leen; no tocan datos ni matemática.
- **`vToday()` (1664–1690):**
  - `f2hours`: la cabecera de horas. Conserva el id `hoursCard` y el carrete (`data-roll`), así el recorrido sigue iluminándola.
  - La tarjeta del pago lleva la clase `f2-pay` (más compacta, ver abajo).
  - La cajita «Tu deuda en horas» pasa a ser **«Horas a casa»** (`homeCard`), con la puerta «Progreso» (lleva a esa pestaña). «Hasta que te paguen» sigue y ahora dice «hasta el 24» (una línea) en vez de «Te quedan ₡X hasta el 24».
  - La fila «¿Te cayó plata extra?» baja debajo de las cajitas.
- **`vDebts()` (1694–1730):** «Debés en total» pasa a cabecera (`f2-tot`, conserva el id `totalCard`); `f2Deudas()` va justo debajo; sale la tarjeta «Tus deudas» de abajo (sus filas son ahora los sobres o la lista); «¿Cómo funciona esta pantalla?» baja al final. «Tu plan» queda como en E1.
- **Clic (línea 2863):** `case 'f2list'` cambia entre sobres y lista, vuelve a dibujar sin subir la página y devuelve el foco a la fila.
- **I18N (líneas 869 y 1269):** 6 claves, en `es` y en `en` (abajo).
- **Queda sin uso:** `debtBar()` y `.e1-bar` (de E1); Deudas ya no las dibuja. Se pueden borrar al llevarlo a la app.

## Decisiones que tomé donde el brief no alcanzaba (decime si alguna no va)
1. **Cajitas.** Con las horas arriba, «Tu deuda en horas» en una cajita sería la misma cifra dos veces. La cambié por **«Horas a casa»** (las que ya recuperaste: 58 h), que además devuelve a Hoy una cifra que E1 había quitado. La puerta de esa cajita dice «Progreso» (existe la clave `tab_progress`) y lleva a esa pestaña, donde vive el tarrito. La otra opción que medí: «Debés en total» en colones (₡16,220,000) con la puerta «Ver deuda por deuda». A 22 px esa cifra mide 121 px (Chromium); la cajita deja 137 px a 390, ~130 a 375 y 122 a 360: cabe, pero sin margen a 360. Es cambiar una línea en `vToday()` si Wilmer prefiere ver la deuda en colones junto a las horas.
2. **Orden de Hoy.** «¿Te cayó plata extra?» va **después** de las cajitas (en E1 iba antes). Con la fila en medio, las cajitas quedaban 44 px más abajo y no cabían en 390 × 844.
3. **Cifra del pago a 40 px** (en E1, 56). Con las horas a 44, el pago a 56 le ganaba a la cifra que tiene que ser «la cara del producto» (spec 6l, D2-A).
4. **Tarjeta del pago más compacta:** 18/20 px de aire, ventanita de 76 × 57 en vez de 96 × 72. En pantallas de menos de 600 px de alto (320 × 568) la ventanita se esconde para que «Ya pagué» quede arriba de las pestañas. Es el mismo arte de siempre, solo se muestra o no.
5. **Cajitas con 14/16 px de aire** (en E1, 20) y la puerta más pegada, para que quepan en 390 × 844. A 320 de ancho siguen pasando a columna, como en E1.
6. **Sin arte en los sobres.** Las filas de deuda no tienen arte propio; el brief dice «si no, sin arte». Tampoco queda el reloj de arena en Deudas: «Debés en total» ahora es cabecera sin tarjeta.
7. **«¿Cómo funciona esta pantalla?» baja al final de Deudas**, como E1 hizo en Hoy. Ahorra 56 px arriba.
8. **A menos de 360 px se esconde «En 3 deudas.»** de la cabecera (no cabía junto a «Ver deuda por deuda»); el «1 de 3» de abajo ya cuenta las deudas.
9. **La barra del sobre es del color del sobre** (el del anillo), no azul fijo. Sin texto «28 % pagado»: es solo la barra, como pide el brief.
10. **Orden de los sobres:** primero las deudas normales y al final las compras a cuotas (como E3). Los colores siguen el puesto en el anillo de «Debés en total» (de la más grande a la más pequeña); con más de 6 deudas, las más pequeñas van en gris, igual que «Otras N».
11. **Con una sola deuda** el sobre ocupa todo el ancho, sin puntitos ni fila de lista.
12. **«Ver todas en lista» no se guarda:** al recargar vuelve a los sobres (una variable en memoria). Es de maqueta.
13. **En la lista no hay «Ya pagué».** La lista de E2 lo tenía deslizando la fila; no traje el gesto. La hoja de la deuda tampoco tiene botón de pago, así que desde la lista se paga por Hoy o por «Ver los 3 pagos del mes».
14. **No usé la palabra «sobres» en la pantalla.** Hoy «sobre» ya es otra cosa en la spec (gastos del año, 6e6). La fila para volver dice «Ver de a una».

## ¿Qué se ve sin bajar? (Chromium; un elemento cuenta si su rectángulo entero queda por encima de la barra de pestañas)
Mide `sinbajar.py` (salida completa en `sinbajar-salida.json`). Día y noche dan lo mismo. Entre paréntesis, de dónde a dónde (px) y dónde empiezan las pestañas.

**Hoy**
| | 390 × 844 | 375 × 667 | 320 × 568 |
|---|---|---|---|
| Cifra de horas (1,935) | sí (203–252) | sí (203–252) | sí (203–252) |
| Tarjeta del próximo pago, entera | sí (288–552) | sí (288–552) | **no**: en parte (288–524; pestañas en 488) |
| «Ya pagué» | sí (441–493) | sí (441–493) | sí (413–465) |
| Cajita «Horas a casa» | sí (564–756) | **no**: empieza en 564, pestañas en 587 | **no**: empieza en 536 |
| Cajita «Hasta que te paguen» | sí (564–756) | **no** (igual) | **no**: empieza en 688 (en columna) |
| «¿Te cayó plata extra?» | no (772) | no | no |
| Tarjetas y cajitas enteras (de 3) | **3** | **1** | **0** |
| Pestañas empiezan en | 764 | 587 | 488 |

**Deudas**
| | 390 × 844 | 375 × 667 | 320 × 568 |
|---|---|---|---|
| «Debés en total» (rótulo, cifra, puerta) | sí (180–296) | sí (206–321) | sí (206–315) |
| Primer sobre entero, con saldo y «Ya pagué» | sí (314–528) | sí (339–554) | **no**: el saldo sí (378–424), el sobre llega a 524 y el botón a 512 |
| Sobres enteros / sobres que asoman | 1 / 1 | 1 / 1 | 0 / 2 |
| Puntitos y «1 de 3» | sí (540–560) | sí (566–586, justo) | no (536) |
| «Ver todas en lista» | sí (564–608) | **no** (590–634) | no (560) |
| Pestañas empiezan en | 764 | 587 | 488 |

**Lectura.**
- A **390 × 844 se ve todo lo que se pedía**: en Hoy, las horas, el pago con su botón y las dos cajitas; en Deudas, el total, un sobre completo con su saldo y su botón, los puntitos y la fila de la lista. Sobran 8 px en Hoy (cajitas hasta 756 contra pestañas en 764): es justo.
- A **375 × 667** Hoy da las horas y el pago con su botón; las cajitas hay que bajarlas (terminan en 756; las pestañas empiezan en 587: faltan 169 px). Deudas da un sobre completo; la fila de la lista queda por completo bajo las pestañas (empieza en 590; ellas, en 587). Aquí la letra de repuesto cuenta: la bajada de Deudas se parte en dos renglones y quita ~25 px; en el iPhone puede que la fila de la lista sí quepa. No lo comprobé.
- A **320 × 568** se ven las horas y «Ya pagué»; el resto hay que bajarlo. En Deudas se ve el total y el saldo del primer sobre; su botón queda tapado por las pestañas (faltan 24 px para el botón y 36 para el sobre entero). Para que cupiera entero habría que esconder la bajada «Todo lo que estás pagando…» (no lo hice).
- Dejé dos reglas de poca altura: la ventanita de Hoy se esconde a menos de 600 px de alto, y el sobre se hace más bajo (botón de 44 px). Se ven en `capturas/` a 320.

## Pros
- Los números grandes que le gustaron del carrusel: saldo a 40 px por deuda, cada uno con su barra y su botón; se paga sin salir de Deudas.
- El color del sobre es el de su pedazo del anillo: se reconoce de «Ver deuda por deuda» al sobre.
- A 390 × 844 Hoy cabe entero (3 tarjetas completas) y Deudas muestra un sobre completo sin bajar.
- Hoy ordenado como E1 (pago grande, botón, cajitas) con la cifra de horas arriba, como decidió la spec.
- Tu plata no cambió (idéntica a E1); la matemática y los datos no se tocaron.
- Cambio localizado: un bloque de CSS, ~26 líneas de JS (largas) y 16 ediciones exactas en total (`f2edit.py`: CSS, I18N, JS, clic, 8 en `vToday`, 3 en `vDebts`). 6 textos nuevos (los 6 con su inglés).

## Contras (honestos)
- **El carrusel esconde deudas.** Se ve una y el borde de la siguiente. Con 8 deudas hay que pasar 7 veces; comparar saldos exige abrir la lista. «Ver todas en lista» y «Ver deuda por deuda» lo compensan, pero están a un toque.
- **El borde asomando es poco a 320 (26 px).** Alcanza para saber que hay más, pero un dedo grande no lo ve como «otra tarjeta».
- **En lista se pierde «Ya pagué»** (ver decisión 13). Si Wilmer quiere la lista como pantalla normal, hay que traer el deslizar de E2 o poner el botón en la fila.
- **Las pantallas chicas pierden:** a 375 × 667 las cajitas quedan abajo; a 320 × 568 el botón del sobre y la fila de la lista. La app sigue siendo usable (se baja), pero «todo a la vista» solo se cumple a 390 × 844.
- **La jerarquía de Hoy queda corta entre las horas (44 px) y el pago (40 px).** Hay cuatro cifras en la pantalla (las horas que faltan, el pago, «Horas a casa» y «Hasta que te paguen», estas dos a 22 px). Si se quiere más claro, el pago a 36 o las horas a 48.
- **«Progreso» como puerta de la cajita** es la única puerta de Hoy que cambia de pestaña en vez de abrir una hoja.
- **Se pierde información de Hoy** que E1 ya había quitado (monto en colones de la deuda, tarifa por hora, aviso de tasa supuesta) y de Deudas (el reloj de arena, «En 3 deudas.» a 320).
- **Sobres de distinta altura:** un nombre de 4 renglones (se probó a 320) o una compra a cuotas con la bajada en dos renglones estiran a los demás; los botones quedan alineados abajo, pero queda aire vacío en los más cortos.
- **Accesibilidad a medias:** el carrusel se alcanza con Tab y se mueve con las flechas (probado), y «1 de 3» se anuncia (`aria-live`); falta probar VoiceOver y que el foco entre a un sobre y mueva el carrusel.
- **La palabra:** si Wilmer le dice «sobres» (por el BCR) en voz alta, ojo con la confusión con los sobres de los gastos del año.

## Pruebas del repo que probablemente se romperían (por nombre; no las corrí)
Salen de buscar en `pruebas/` (rama actual) los selectores que F2 cambia. Varias ya se rompen con E1 por lo mismo.
- `hoytest.py`: `ALINEA` usa `#hoursCard .runway` (la cabecera de horas ya no lo tiene); `steps_before_until` compara posiciones de `hoursCard`/`untilCard`.
- `v725test.py`: `#hoursCard .runway strong` («Horas a casa» pasó a `#homeCard .num`); `#view .card .big` (ya no hay `.big` en «Debés en total»; ahora es `.f2-tot .num`).
- `achtest.py`: `#hoursCard .big` (ahora `.num`) y el carrete de Hoy.
- `v727test.py`: `#totalCard` y `#untilCard` como tarjetas que se tocan (en F2 la acción está en la puerta de adentro; `card_keyboard_opens` pide `role=button`); `#view .row-btn[data-action=dhist]` con `.name` y `.amt small` (horas de cada deuda, filas de Deudas).
- `v729test.py`: `#view .row-btn[data-action=dhist] >> nth=0`, `#totalCard .card-art img` (el reloj de arena ya no está en Deudas) y el clic en `#totalCard`.
- `v751/r2-04.py`, `r2-09.py`, `r2-10.py`: leen `#view [data-action=dhist] .name small` o `.row-btn` de Deudas.
- `v734test.py` y `v751/r7-08.py`: `#untilCard` como tarjeta tocable.
- `botonestest.py`: los sobres 2 y 3 están fuera de pantalla a propósito (necesita una excepción para el scroll horizontal, como E3).
- `journey.py` e `invariantes.py`: leen el texto de Hoy y cuentan claves de I18N (868 en vez de 862; es = en).
- `mathcheck.py` no se afecta (el motor no se tocó).
- Pruebas nuevas que haría falta escribir (cada una tendría que fallar con v7.55): el sobre cabe en 320/360/390; el color del sobre es el del anillo; la barra es el capital pagado ÷ (pagado + saldo); «Ya pagué» del sobre abre el pago de esa deuda; puntitos y «1 de 3» siguen al `scrollLeft`; lista ⇄ sobres; movimiento reducido.

## Textos nuevos (regla 7: están en `I18N.es` y en `I18N.en`; paridad 868 = 868)
| Clave | ES | EN |
|---|---|---|
| `f2_falta` | Te faltan | You have |
| `f2_salir` | horas de trabajo para salir | hours of work to get out of debt |
| `f2_due_mo` | toca pagar el {day} · {amount} al mes | due on the {day} · {amount} a month |
| `f2_list` | Ver todas en lista | See all as a list |
| `f2_one` | Ver de a una | See one at a time |
| `until_to` | hasta el {payday} | until the {payday} |

`until_to` es la misma clave y el mismo texto que usó E2. `f2_due_mo` es una frase entera (no pedazos pegados) con el 15 y el ₡140,000 como datos. Para las compras a cuotas la bajada sigue el patrón que la app ya usa en sus filas: `cuo_row` + « · » + `due_day`.
Claves que se reusan: `tour_count` («{n} de {total}»), `hours_home_l`, `tab_progress`, `eb_total`, `tot_open`, `debts_hero`, `paid_btn`, `paid_done`, `paid_on`, `cuo_row`, `cuo_done`, `dh_zero`, `due_day`, `your_debts`, `add_debt`.
«Te faltan» y «horas de trabajo para salir» son dos textos sueltos a propósito (rótulo arriba y pie abajo de la cifra); no son una oración partida. Para el inglés, «You have 1,935 hours of work to get out of debt» se lee bien de corrido; a Wilmer le toca decir si prefiere otra frase.

## Arte
No hay arte nuevo ni prompt. El arte que se muestra es el que ya existe: la ventanita en la tarjeta del pago (más chica) y nada en los sobres ni en la lista. Si Wilmer quiere un dibujo en cada sobre, serían tres dibujitos de ~240 × 180 con fondo transparente (tarjeta, préstamo, compra a cuotas), mismo estilo y paleta del arte (línea #252B3A, índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7) y sin texto; los haría ChatGPT/Astra, no el código (regla 8).

## Errores de consola y desbordes (medidos en Chromium)
- **Errores de consola:** ninguno (`shot.py`, `sinbajar.py`, `medir-carrusel.py`, `casos-extra.py`, `interacciones.py`, `recorrido.py`).
- **`verificar-maq.py F2`:** `WEBP_igual: true`, `tokens_cambiados_o_quitados: {}`, `tokens_nuevos: []`, I18N 868 = 868 sin claves sueltas, `lookbehind: false`, `sw_igual: true`, `otros_archivos_igual: true`.
- **Desborde horizontal** (`scrollWidth <= innerWidth`): 0 fallas en Hoy, Deudas y Tu plata a 320, 360 y 390, día y noche (18 casos) y en 36 casos más (`casos-extra.py`, abajo).
- **`medir-maq.py F2` (el de siempre) da 6 «fallas», todas por lo mismo:** en Deudas marca «Ya pagué» y el cuerpo de los sobres 2 y 3 porque están a la derecha de la pantalla, dentro del carrusel, a propósito (`scrollW` = ancho en los 18 casos: la página no desborda). Es lo mismo que le pasó a E3 con `botonestest`. Para no esconder eso con un parche a la herramienta compartida, hice `medir-carrusel.py`: igual, pero lo que está dentro de un contenedor que se desliza se compara con ese contenedor, y además exige que el contenedor quepa, que el primer sobre se vea entero y que nada se salga de su sobre. Da **0 fallas en los 18 casos**.
- **La medición puede fallar** (probado):
  - `python3 medir-carrusel.py --romper` (el mismo `.big` a 90 px que usa `medir-maq.py`) falla: `scrollW` 403 a 474 y números cortados.
  - `python3 medir-carrusel.py --romper-carrusel` (le quita el `overflow` al carrusel) falla: `scrollW` 831 a 320, 930 a 360, y se ve que los sobres 2 y 3 se salen de la página.
  - `python3 ../medir-maq.py F2 --romper` también falla (ya fallaba por los sobres; por eso no sirve como prueba de que puede fallar).
- **Casos extra** (`casos-extra.py`, 390 y 320, día y noche, 36 casos, 0 fallas): compras a cuotas (5 sobres), nombre de 76 letras con ₡16,220,000 (el nombre baja a 4 renglones, el saldo se achica solo), una sola deuda, ocho deudas (puntitos y colores), una deuda en cero («Esta deuda ya está en cero.», sin botón), todo en inglés (Hoy y Deudas), pagar de verdad desde un sobre (clic en «Ya pagué» y «Sí»: el sobre queda con «✓ Pagado» y «pagado el 5», y baja el saldo) y Hoy con los tres pagos hechos (aparece «Todo lo de este mes está pagado»).
- **Interacciones** (`interacciones.py`, clic real): tocar un sobre abre la hoja de esa deuda; «Ya pagué» del sobre abre el pago de Tarjeta BAC por ₡140,000; «Ver deuda por deuda» abre el anillo; la flecha derecha mueve el carrusel; la cajita «Horas a casa» lleva a Progreso; «Hasta que te paguen» abre el recibo; «Ver todas en lista» cambia a 3 filas, el foco queda en la fila, y otro clic vuelve a los 3 sobres.
- **Puntitos y «1 de 3»:** al correr `scrollLeft` pasan a «2 de 3» y «3 de 3», y el último sobre cuenta como el 3.º aunque no alcance el borde (a 320, 390, 360 y 375).
- **Movimiento:** con `reduced_motion=reduce`, la animación de entrada de Hoy y Deudas es `none`; sin eso, `e1in` de 0,16 s. El carrusel no tiene movimiento propio (solo el snap).
- **Recorrido** (`recorrido.py`, 390 × 844 y 320 × 568): los pasos de Hoy (`#hoursCard`, el botón «Ya pagué», `#untilCard`) y de Deudas (`#planHead`, `#planOrder`) siguen encontrando lo que iluminan.
- **Pendiente de medir:** WebKit y el iPhone.

## Para la maqueta F3: el sobre, aparte
F3 usa los mismos sobres. Lo que hay que copiar de `app/index.html` (se puede cortar por las marcas `F2-SOBRE`). Depende de cosas que ya existen en la copia de E1 y en la app: `bigN()` (E1, justo antes de `vToday`), `door()`, `monthPayments()`, `dueMin()`, `dueThisMonth()`, `cuoLeft()`, `principalOf()`, `ordDay()`, `money()`, `esc()`, `t()`, los tokens `--ring-1…6` y las 6 claves nuevas más las que se reusan (arriba). El carrusel espera que el contenedor de la página tenga 20 px de aire a cada lado: `margin:0 -20px` y `padding:0 20px`; el 82 % es `calc(82% + 32.8px)` por eso (el 82 % del ancho de la pantalla, no del contenedor). Para F3 hace falta decidir si quiere la lista: `f2Deudas()` llama a `f2Lrow()`; sin lista, se quita esa rama y el `f2List`.

### CSS del sobre y del carrusel (`F2-SOBRE`, dentro del `<style>`)
```css
/* --- F2-SOBRE:inicio · el sobre de una deuda y el carrusel (la maqueta F3 los reusa tal cual: CSS + f2Sobre()) --- */
.f2-deudas{margin:0 0 20px}
.f2-car{display:flex;gap:12px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin:0 -20px;padding:2px 20px 6px;scroll-padding:0 20px}
.f2-car::-webkit-scrollbar{display:none}
.f2-car:focus-visible{outline:2px solid var(--cta);outline-offset:-2px;border-radius:20px}
.f2-sobre{position:relative;overflow:hidden;flex:0 0 calc(82% + 32.8px);min-width:0;scroll-snap-align:start;display:flex;flex-direction:column;background:var(--card);border-radius:20px;box-shadow:inset 0 0 0 1px var(--hair);padding:22px 18px 16px;container-type:inline-size}
.f2-car.one .f2-sobre{flex-basis:100%}
.f2-sobre:before{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:var(--rc,var(--line))}
.f2-top{display:block;width:100%;color:var(--text);-webkit-tap-highlight-color:transparent}
.f2-n{display:block;font:650 var(--t-lectura)/1.35 var(--ui);overflow-wrap:anywhere}
.f2-amt{display:block;font-weight:700;font-family:var(--ui);font-size:min(2.5rem,calc(100cqi/(var(--n,8)*.66)));line-height:1.15;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:4px 0 2px}
.f2-sub{display:block;font-size:var(--t-rotulo);line-height:1.4;color:var(--muted)}
.f2-bar{display:block;height:4px;border-radius:99px;background:var(--hair);overflow:hidden;margin:12px 0 14px}
.f2-bar i{display:block;height:100%;background:var(--rc,var(--cta));border-radius:99px}
.f2-sobre .btn{margin-top:auto}
.f2-top+.btn,.f2-top+.f2-done{margin-top:auto}
.f2-done{display:flex;align-items:center;justify-content:center;gap:6px;min-height:50px;font-weight:650;color:var(--green);margin-top:auto}
.f2-pos{display:flex;align-items:center;justify-content:center;gap:10px;margin:6px 0 2px;min-height:20px}
.f2-dots{display:flex;gap:6px}.f2-dots i{width:7px;height:7px;border-radius:50%;background:var(--line)}.f2-dots i.on{background:var(--cta)}
.f2-count{font-size:var(--t-rotulo);line-height:1.4;color:var(--muted);font-variant-numeric:tabular-nums}
.f2-deudas .f2-tog{margin-top:4px}
@media (prefers-reduced-motion:reduce){.f2-car{scroll-behavior:auto}}
@media (max-height:600px){.f2-sobre{padding:18px 18px 12px}.f2-bar{margin:8px 0 10px}.f2-sobre .btn{min-height:44px;padding:10px 16px}.f2-done{min-height:44px}} /* 320 × 568: el sobre más bajo */
/* --- F2-SOBRE:fin --- */
```

### Funciones del sobre y del carrusel (`F2-SOBRE`, dentro del `<script>`, antes de `vToday`)
```js
/* ===== F2-SOBRE:inicio · el sobre de una deuda (el CSS está en el bloque F2-SOBRE del <style>; la maqueta F3 lo reusa) ===== */
let f2List=false; /* F2 · «Ver todas en lista»: false = sobres, true = lista; solo en memoria (recargar vuelve a los sobres) */
const f2Rank=()=>S.debts.filter(d=>d.balance>.005).sort((a,b)=>b.balance-a.balance); /* el mismo orden del anillo de «Debés en total» (shTotal) */
function f2Color(d,rk){const i=rk.indexOf(d);return i>=0&&(i<5||rk.length<=6)?'var(--ring-'+(i+1)+')':'var(--line)';} /* el color de su pedazo del anillo; con más de 6, las pequeñas son gris como «Otras» */
function f2Pct(d){const p=S.payments.filter(x=>x.debt===d.id).reduce((a,x)=>a+principalOf(x),0),tt=p+Math.max(0,d.balance);return tt>0?Math.max(0,Math.min(100,p/tt*100)):0;} /* capital pagado ÷ (capital pagado + saldo); solo lee */
function f2Sub(d,x){const live=d.balance>.005;return !live?t(d.type==='cuotas'?'cuo_done':'dh_zero'):x&&x.paid?t('paid_on',{day:ordDay(new Date(x.paid.date+'T12:00').getDate())}):d.type==='cuotas'?`${t('cuo_row',{cuota:money(d.min),n:cuoLeft(d)})} · ${t('due_day',{day:ordDay(dueThisMonth(d))})}`:t('f2_due_mo',{day:ordDay(dueThisMonth(d)),amount:money(x?x.amount:dueMin(d))});}
/* x = el pago de este mes de esa deuda (monthPayments); d = la deuda; rk = f2Rank() */
function f2Sobre(d,rk,x){const live=d.balance>.005,m=money(d.balance);
  const act=live&&x?(x.paid?`<div class="f2-done"><span aria-hidden="true">✓</span> ${t('paid_done')}</div>`:`<button class="btn wide" data-action="pay" data-id="${esc(d.id)}" data-amount="${Math.round(x.amount)}">${t('paid_btn')}</button>`):'';
  return `<article class="f2-sobre" style="--rc:${f2Color(d,rk)}"><button class="f2-top" data-action="dhist" data-id="${esc(d.id)}"><span class="f2-n">${esc(d.name)}</span><span class="f2-amt"${bigN(m)}>${m}</span><span class="f2-sub">${f2Sub(d,x)}</span><span class="f2-bar" aria-hidden="true"><i style="width:${f2Pct(d).toFixed(1)}%"></i></span></button>${act}</article>`;}
/* el carrusel entero: los sobres, los puntitos con «1 de 3», la fila para cambiar a lista y «Agregar una deuda» */
function f2Deudas(){const rk=f2Rank(),mp=monthPayments(),ord=S.debts.filter(d=>d.type!=='cuotas').concat(S.debts.filter(d=>d.type==='cuotas')),n=ord.length,add=`<button class="add" data-action="edit" data-id="">+ ${t('add_debt')}</button>`;
  if(!n)return add;
  const body=f2List?`<div class="f2-lst">${ord.map(d=>f2Lrow(d,rk,mp.find(y=>y.d===d))).join('')}</div>`
    :`<div class="f2-car${n>1?'':' one'}" id="f2Car" role="region" tabindex="0" aria-label="${t('your_debts')}">${ord.map(d=>f2Sobre(d,rk,mp.find(y=>y.d===d))).join('')}</div>${n>1?`<div class="f2-pos"><span class="f2-dots" id="f2Dots" aria-hidden="true">${ord.map((d,i)=>`<i${i?'':' class="on"'}></i>`).join('')}</span><span class="f2-count" id="f2Count" aria-live="polite">${t('tour_count',{n:1,total:n})}</span></div>`:''}`;
  return `<section class="f2-deudas" aria-label="${t('your_debts')}">${body}${n>1?door('f2list',t(f2List?'f2_one':'f2_list'),'f2-tog',' id="f2Tog"'):''}${add}</section>`;}
/* los puntitos y el «1 de 3» siguen al carrusel (un solo oyente de scroll, pasivo, en captura porque scroll no sube) */
(function(){const upd=c=>{const f=c.firstElementChild;if(!f)return;const n=c.children.length,w=f.getBoundingClientRect().width+12,mx=c.scrollWidth-c.clientWidth,i=c.scrollLeft>=mx-2?n-1:Math.min(n-1,Math.round(c.scrollLeft/w));
  document.querySelectorAll('#f2Dots i').forEach((d,k)=>d.classList.toggle('on',k===i));const ct=document.getElementById('f2Count');if(ct)ct.textContent=t('tour_count',{n:i+1,total:n});};
  document.addEventListener('scroll',e=>{const g=e.target;if(g&&g.id==='f2Car')upd(g);},{capture:true,passive:true});})();
/* ===== F2-SOBRE:fin ===== */
```

### La lista de E2 (`F2-LISTA`; solo si F3 quiere «Ver todas en lista»)
```css
/* --- F2-LISTA:inicio · «Ver todas en lista»: la lista de E2 (círculo con icono, nombre, bajada, saldo, flecha, barra fina) --- */
.f2-lst{border-top:1px solid var(--hair);margin:0 0 4px}
.f2-lrow{display:flex;align-items:center;gap:12px;width:100%;min-height:64px;padding:10px 0;border-bottom:1px solid var(--hair);color:var(--text);text-align:left;-webkit-tap-highlight-color:transparent}
.f2-lico{flex:none;width:40px;height:40px;border-radius:50%;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center}
.f2-lico svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.f2-lico svg .sym{fill:currentColor;stroke:none;font:700 8px/1 var(--ui)}
.f2-lt{flex:1;min-width:0;display:block}
.f2-ltt{display:block;font-size:var(--t-lectura);line-height:1.3;font-weight:600;overflow-wrap:anywhere}
.f2-lt small{display:block;font-size:var(--t-rotulo);line-height:1.35;color:var(--muted);margin-top:2px;font-weight:400}
.f2-lamt{flex:none;font-size:var(--t-lectura);font-weight:650;font-variant-numeric:tabular-nums;white-space:nowrap}
.f2-lrow .chev{flex:none;font-size:1.375rem;line-height:1;color:var(--muted);margin-left:-4px}
.f2-lst .f2-bar{height:2px;margin:8px 0 0}.f2-lst .f2-bar i{background:var(--cta)}
.f2-lrow.done .f2-ltt,.f2-lrow.done .f2-lamt{color:var(--muted)}
/* --- F2-LISTA:fin --- */
```
```js
/* ===== F2-LISTA:inicio · la fila de la lista (E2): círculo con icono, nombre, bajada, saldo, flecha y barra fina ===== */
const F2ICO={card:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',home:'<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',bag:()=>`<path d="M9.5 3h5l-2 3.5h-1z"/><path d="M11.5 6.5h1c3.8 3.4 6 6.5 6 9.4A4.8 4.8 0 0 1 13.7 21h-3.4A4.8 4.8 0 0 1 5.5 15.9c0-2.9 2.2-6 6-9.4z"/><text class="sym" x="12" y="17.6" text-anchor="middle">${esc(curSym())}</text>`}; /* los mismos trazos de la barra de pestañas */
function f2Lrow(d,rk,x){const live=d.balance>.005,k=d.type==='cuotas'?'bag':debtType(d)==='card'?'card':'home',ic=typeof F2ICO[k]==='function'?F2ICO[k]():F2ICO[k];
  return `<button class="f2-lrow${live?'':' done'}" data-action="dhist" data-id="${esc(d.id)}"><span class="f2-lico" aria-hidden="true"><svg viewBox="0 0 24 24">${ic}</svg></span><span class="f2-lt"><span class="f2-ltt">${esc(d.name)}</span><small>${f2Sub(d,x)}</small>${live?`<span class="f2-bar" aria-hidden="true"><i style="width:${f2Pct(d).toFixed(1)}%"></i></span>`:''}</span><span class="f2-lamt">${money(d.balance)}</span><span class="chev" aria-hidden="true">›</span></button>`;}
/* ===== F2-LISTA:fin ===== */
```

### El clic (dentro del `switch` del oyente de clic, antes de `case 'dhist'`)
```js
case 'f2list':f2List=!f2List;render(true);{const g=document.getElementById('f2Tog');if(g)g.focus({preventScroll:true});}break; /* F2 · sobres ⇄ lista */
```

### Y en `vDebts()`, la cabecera y el uso
`${f2Deudas()}` va justo debajo de `<section class="f2-tot" id="totalCard">…</section>` (ver `index.html.patch`).

## Archivos de esta carpeta
Los guiones (`.py`) leen `./app` y están pensados para correr desde `scratchpad/maq-F2/` (con `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`); aquí quedan como constancia de cómo se midió.
- `index.html.patch`: el parche contra v7.55 sin la línea `const WEBP=` (E1 + F2).
- `NOTAS.md`: este archivo.
- `f2edit.py`: las ediciones exactas (cada texto tiene que aparecer una sola vez o para). Se aplica sobre la copia de E1.
- `sinbajar.py` y `sinbajar-salida.json`: la tabla «¿Qué se ve sin bajar?».
- `medir-carrusel.py`: el medidor de desbordes que entiende el carrusel (con `--romper` y `--romper-carrusel`).
- `capturas-extra.py`, `casos-extra.py`, `interacciones.py`, `recorrido.py`: las demás comprobaciones.
- Las capturas están en `scratchpad/maq-F2/` (`capturas/`: hoy, deudas y plata a 390/360/320, día y noche, más `deudas-sobre2-…` con el carrusel corrido al 2.º sobre, `deudas-sobre3-…` y `deudas-lista-…` con «Ver todas en lista»; `capturas-se/`: Hoy y Deudas a 375 × 667; `capturas-extra/`: los casos extra). No se copiaron al repo por peso (~11 MB).

## Igualada el 6 oct
Se le aplicaron a F1, F2 y F3 los **mismos 8 cambios** (decididos por el modelo que dirige) para que la comparación sea justa. El resumen de los tres, la tabla única «qué se ve sin bajar», el contraste de F3 y las pruebas están en [`../F-comparacion.md`](../F-comparacion.md). Todo se hizo con un solo guion de ediciones exactas (`../igualar/igualar.py`; cada texto a cambiar aparece una sola vez o para) sobre la copia de antes (`scratchpad/bak-igualar/`). **No comprobado en iPhone ni en Safari real**; 375×647 y 390×664 son alturas supuestas.

### Qué cambió en F2 (`app/index.html`)
1. **Dos cajitas en Hoy:** «Hasta que te paguen» (₡41,292, «hasta el 24») y «Debés en total» (₡16,220,000, «En 3 deudas.»), las mismas de F1. **Sale «Horas a casa»** (`#homeCard`); `#untilCard` y `#owedCard` son botones. Las dos van en `f1cajas(free)`.
2. **La cajita de F1, tal cual:** CSS y funciones entre las marcas `F1-CAJITA` (copiados de F1; la prueba compara los bloques). Se quitó la regla de F2 que apretaba las cajitas de E1 (`.e1-duo>.card{padding:14px 16px}…`), que ya no se usa; el CSS base de E1 (`.e1-duo`, `.mini`) queda sin uso. Margen debajo de la tarjeta del pago: `.f2-pay+.f1-duo{margin:0 0 20px}`.
3. *(no aplica: F2 es de donde salen los sobres)*
4. **«Más abajo»:** igual que F1.
5. **Pantallas bajas:** se quitó `@media (max-height:600px){.f2-pay .card-art{display:none}…}`: la ventanita del pago ya no se esconde. Entró `@media (max-height:699.98px){.f2-date{display:none}}` (la fecha de Hoy lleva ahora la clase `f2-date`). Lo que sigue apretándose a 600 o menos es el sobre (padding, botón de 44 px), no esconde nada.
6. **La frase de las horas:** `f2hours` ahora es `<p class="hh">` con `hrsFrase(th)`: tres renglones como antes («Te faltan» / cifra de 44 px en bloque / «horas de trabajo para salir»). **Borradas** `f2_falta` y `f2_salir`; entran `hrs_left` y `hrs_left_1`.
7. «Ya pagué» ya era el botón normal; comprobado.
8. *(no aplica: es de F3)*

### Lo de arriba que ya no vale
- «Decisiones», 1 («Horas a casa» en vez de la deuda en colones): ahora la segunda cajita es **«Debés en total»** en colones, como pidió el modelo que dirige. «Con cuatro cifras en la pantalla…»: ya no hay «Horas a casa».
- «Decisiones», 4 y «Dos reglas de poca altura»: la ventanita del pago **ya no se esconde** a 600 o menos.
- «Decisiones», 5 (cajitas con 14/16 px de aire) y 2 de «Contras» sobre la puerta «Progreso»: ya no aplica; la cajita es la de F1.
- «Qué cambió», líneas de CSS y de JS y `vToday()`: son de antes; el parche nuevo (`index.html.patch`) es el que vale. El bloque `F2-HOY` cambió; `F2-TOTAL`, `F2-SOBRE` y `F2-LISTA` **no cambiaron** (por eso el código de «Para la maqueta F3: el sobre, aparte» sigue siendo el de F3).
- La tabla «¿Qué se ve sin bajar?» de arriba: la reemplaza esta (`../igualar/medir-igual.py`, mismo guion que F1 y F3):

| Entero sin bajar | 390x844 | 375x667 | 375x647 | 390x664 | 320x568 |
|---|---|---|---|---|---|
| *Pestañas empiezan en (y)* | 764 | 587 | 567 | 584 | 488 |
| **Hoy** | | | | | |
| La frase de las horas | sí | sí | sí | sí | sí |
| El próximo pago | sí | sí | sí | sí | no |
| «Ya pagué» del pago | sí | sí | sí | sí | sí |
| Caja «Hasta que te paguen» | sí | no | no | no | no |
| Caja «Debés en total» | sí | no | no | no | no |
| «¿Te cayó plata extra?» | sí | no | no | no | no |
| **Deudas** | | | | | |
| «Debés en total» (cabecera) | sí | sí | sí | sí | sí |
| Sobre 1 entero | sí | sí | sí | sí | no |
| Saldo del sobre 1 | sí | sí | sí | sí | sí |
| «Ya pagué» del sobre 1 | sí | sí | sí | sí | no |
| Puntitos y «1 de 3» | sí | sí | no | sí | no |
| «Ver todas en lista» | sí | no | no | no | no |
| «+ Agregar una deuda» | sí | no | no | no | no |

  A 375×667 la fecha de Hoy ya no se ve (se esconde a menos de 700) y aun así las cajitas no caben: terminan 52 px más abajo de las pestañas.
- «Textos nuevos»: `hrs_left` y `hrs_left_1` en lugar de `f2_falta` y `f2_salir`; siguen `f2_due_mo`, `f2_list`, `f2_one` y `until_to`. `I18N`: 868 y 868.
- «Errores de consola y desbordes»: `verificar-maq.py F2` da `WEBP` igual, 0 tokens cambiados, sin `(?<`, 868/868. `medir-carrusel.py F2` (ahora recibe `F2` o `F3`): 18 casos, 0 fallas; `--romper` falla. Los guiones de esta carpeta anteriores al 6 oct (`f2edit.py`, `sinbajar.py`, `interacciones.py`, `casos-extra.py`, `capturas-extra.py`, `recorrido.py`, `sinbajar-salida.json`) describen la versión de antes (algunos buscan `#homeCard`); los que valen son los de `../igualar/`.
- Pruebas nuevas, recorrido, `invariantes` y `journey`: pasan, igual que en F1 y F3 (ver `../F-comparacion.md`).
- Capturas nuevas (con la píldora ya ida): `capturas/`, `capturas-se/`, `capturas-568/`; las de antes en `antes-6oct/`.
