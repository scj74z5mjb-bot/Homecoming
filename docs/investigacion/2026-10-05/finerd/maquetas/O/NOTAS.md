# O · Tu plata y Progreso con lo que eligió Wilmer (maqueta, 9 oct)

Encargo: `docs/investigacion/2026-10-08/presupuesto-rediseno/maqueta-O-brief.md`. Lo que eligió Wilmer: `LENGUAJE.md`, punto 32. Alcance (Wilmer, 9 oct: «Opcion uno y el abogado puede esperar al final»): **solo Tu plata y Progreso**. El PRO (8c, 9b, 10b, 11b) queda para después del domingo 12 de octubre.

Copia de trabajo: `scratchpad/maq-O/app/` (sale de `maq-N` tal cual; la base es la v7.57 más lo de N). No se tocó `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec del repo. Sin commit y sin publicar. `sw.js` sigue en `homecoming-v7.57` (es una maqueta). La línea `const WEBP=` nunca se imprimió: se buscó y se editó en `maq-O/index.sinwebp.html` y la línea se volvió a poner con el mismo md5 (`843b34cf…`; con su salto de línea, `196524d9…`, igual a la de v7.57 y a la de N). No se abrió ningún `.xlsx`.

**No comprobado en iPhone ni en Safari de iOS.** Sí en Chromium (320, 360, 384, 390 y 414; día y noche; español e inglés) y en el WebKit de Playwright a 390. **La revisión independiente (agente `revisor-entrega`) no se pudo correr** desde esta sesión: queda pendiente (regla 12).

## 1. Qué se construyó, punto por punto

**Tu plata**
- **1b.** La tarjeta «Lo que te queda» con la franja de arte, sin la frase `mn_week`. Debajo, dos cajitas «›» (botones enteros, como las de Hoy): **«Por semana» · unos ₡9,000** (abre una hoja chica con la cuenta y el texto del informe) y **«Hasta que te paguen» · 19 días · hasta el 24** (abre la hoja del ingreso). Si no sobra plata, «Por semana» no sale y la otra va sola, ancha.
- **2c.** Cada salida con estado, en vez de la bajada: **«Tus deudas»**: «Por pagar» (ninguna pagada), «Pagadas 2 de 3» o «Pagadas este mes ✓» (la que ya existía); **ahorro**: «Apartado ✓» o «Por pagar». La fila «Apartá tu ahorro de emergencia» pasa a **«Ahorro de emergencia»** (inglés «Emergency savings»).
- **3a.** Los rótulos siguen en mayúscula. No se tocó nada.
- **4b.** ₡1,800,000 grande, «2.2 meses de lo básico», la barra de 18 px con sus marcas; **«Agregué» y «Usé» justo debajo de la barra**; debajo, dos cajitas con borde: **«Siguiente paso ›» · ₡2,400,000 · «faltan ₡600,000 · ago 2027»** (en inglés «₡600,000 to go · Aug 2027») y **«Entradas y salidas ›» · 4** (el número de entradas y salidas). Sin la fila «Siguiente paso: …», sin la frase larga y sin el botón ancho. «Siguiente paso ›» abre una hoja con el ahorro, el siguiente paso y la frase de siempre con la fecha completa («llegás en agosto 2027»). **Sin espacio de más arriba del monto** (ver §3).
- **5c.** «Pagos de este mes»: cada deuda es una fila con su estado (**«toca pagar el 5»** a la izquierda, **«Por pagar» / «Pagado ✓»** a la derecha). **Tocar la fila la elige** (resaltado con borde `--accent` y `--accent-soft`; al abrir viene elegida la que toca primero). **La flechita pegada al nombre abre la hoja de esa deuda** (es un botón aparte de 44 × 44; al cerrarla se vuelve a la lista con la misma fila elegida). **Un solo «Ya pagué»** albaricoque para la elegida; al anotar, esa fila queda «Pagado ✓» y la elegida pasa a la que toca. **El botón del calendario y el dibujo se quedan.** «Ya lo pagué» (gasto del año) y «Anotar el pago» van los dos en albaricoque (el segundo ya lo estaba en N).
- **6b.** Cuando no alcanza: el total sigue («No alcanza por ₡43,000»), el párrafo del consejo sale y dentro de la tarjeta «Tu mes» queda la fila-puerta **«Qué podés mover ›»**. Abre una hoja con tres puertas (**«Bajar el ahorro al mes»** abre «Ahorro al mes»; **«Bajar lo de más»** abre «Cuánto pago al mes»; **«Revisar lo básico»** abre lo básico; al cerrar cada una se vuelve a «Qué podés mover») y la frase «Si ni así alcanza, hablá con quien te prestó antes de atrasarte.». Si alcanza, no hay fila.
- **7c.** La tarjeta «Tu aguinaldo» ya no está en Tu plata. La hoja del ingreso («Lo que te llega al mes») trae el **monto del aguinaldo** (con su frase y la sugerencia de siempre cuando hay monto) y la fila opcional **«Salario escolar (llega en enero)»** (inglés «Salario escolar (January bonus)»). El paso «Tu aguinaldo» de Hoy ahora abre esa hoja. **La matemática no cambia en la maqueta**: el salario escolar se guarda (`S.escolar`) y no entra en ninguna cuenta; **el motor, la sincronización (`SH_KEYS`) y el spec quedan pendientes.**

**Progreso**
- **12b.** «Faltan 115 h para Un mes de trabajo.» (singular: «Falta 1 h para …»). Sale «Tu tarrito hacia…» y «Cuando se llena, se celebra…». La barra de 18 px va dentro de la fila «Cuánto del camino llevás › 3 %».
- **13b.** Bajo cada sticker que sigue: «falta 1 pago», «faltan ₡600,000», «faltan 23 h», en minúscula. Sin línea el sticker que es la misma meta del tarrito (`h173` en el ejemplo). **La tira se desliza de lado**: 26 stickers, los tres de siempre primero y un cuarto asomado (ver duda 1).
- **14b.** «Deshacer el último pago» pasa al final de la tarjeta, como fila con «›» y la misma confirmación de hoy. Sin stickers en los pagos.
- **15a.** «¿Cómo funciona esta pantalla?» ya era la última fila de Tu plata y de Progreso (con el «?»); se comprobó que siga ahí.

## 2. Textos nuevos (29 claves `px_`, español e inglés; 985 → 1014 en cada idioma, paridad 1 a 1 y mismos `{marcadores}`)

| Clave | Español | Inglés |
|---|---|---|
| `px_wk_eb` | Por semana | Per week |
| `px_wk_about` | unos {amount} | about {amount} |
| `px_days_n` / `px_days_one` | {n} días / 1 día | {n} days / 1 day |
| `px_until_day` | hasta el {payday} | until the {payday} |
| `px_wk_sheet` | Lo que te queda, repartido en las semanas hasta que te paguen. | What you have left, spread over the weeks until payday. |
| `px_o_paid_n` | Pagadas {n} de {m} | Paid {n} of {m} |
| `px_to_pay` | Por pagar | To pay |
| `px_paid_state` | Pagado ✓ | Paid ✓ |
| `px_o_fund` | Ahorro de emergencia | Emergency savings |
| `px_next_eb` | Siguiente paso | Next step |
| `px_miss` / `px_miss_when` | faltan {amount} / faltan {amount} · {when} | {amount} to go / {amount} to go · {when} |
| `px_miss_pay_one` / `px_miss_pay` | falta 1 pago / faltan {n} pagos | 1 payment to go / {n} payments to go |
| `px_miss_h_one` / `px_miss_h` | falta 1 h / faltan {n} h | 1 h to go / {n} h to go |
| `px_miss_mo_one` / `px_miss_mo` | falta 1 mes / faltan {n} meses | 1 month to go / {n} months to go |
| `px_move_h` | Qué podés mover | What you can move |
| `px_move_fund` / `px_move_budget` / `px_move_ess` | Bajar el ahorro al mes / Bajar lo de más / Revisar lo básico | Lower monthly savings / Lower what you add on top / Review your essentials |
| `px_move_talk` | Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | If it still falls short, talk to whoever lent you the money before you fall behind. |
| `px_esc_l` | Salario escolar (llega en enero) | Salario escolar (January bonus) |
| `px_jar_left` / `px_jar_left_one` | Faltan {n} h para {name}. / Falta 1 h para {name}. | {n} h to go for {name}. / 1 h to go for {name}. |
| `px_pick_row` / `px_open_debt` | Elegir {name} para anotar el pago / Abrir {name} | Choose {name} to record the payment / Open {name} |

Fuera del informe, **tres textos que hay que aprobar**: `px_miss_mo_one` y `px_miss_mo` («falta 1 mes», «faltan {n} meses»: los logros de «a tiempo» cuentan meses, y «pago» no sería cierto) y las dos de lector de pantalla `px_pick_row` y `px_open_debt` (no se ven). «ago 2027» sale de las tres primeras letras del mes (en inglés, «Aug 2027»).

## 3. Medidas (cada una falla cuando se rompe lo que mide; se vio fallar)

Guiones en `pub/guiones/` (copias; corren con la carpeta `maq-O` al lado de `maq-N` y `maq-v757`).

| Medida | Resultado | La vi fallar así |
|---|---|---|
| **Desbordes, letra de 14 px o más, botones de 44 × 44 o más, texto fuera de su cajita** (`o-desbordes.py`): Tu plata (ejemplo base y «justo»), Progreso, «Pagos de este mes» (normal, con la segunda fila elegida, con un nombre largo y en el «justo»), hoja del ingreso, «Qué podés mover», «Por semana», «Siguiente paso», hoja del ahorro («Agregué») y «Entradas y salidas», gasto del año, «Ya pagué» y álbum; a 320, 360, 384, 390 y 414; día y noche; español e inglés | **360 casos, 0 fallas, consola sin errores.** Corrida entera (y `o-func.py`, 87 de 87) antes del último ajuste de espaciado (el margen de las puertas de «Historial de pagos»); después se repitió Tu plata y Progreso (60 casos): 0 fallas, y la maqueta navegable se probó ya con ese ajuste | Con `--romper` (letra de 70 px en los números, 11 px en los textos, puertas de 30 px): **160 de 160 casos con falla** (en las ocho pantallas que se probaron así) |
| **Espacio de más arriba del monto en las 4 cajitas** (`o-gap.py`; del borde de la caja al monto, quitando el relleno y las líneas del rótulo): 64 cajitas | **12 px en las cuatro (lo de siempre; límite 14)**. Una línea de rótulo de más suma 21 | Volviendo a alinear las filas de las dos cajitas (como en N): **33 px** en «Por semana» y en «Siguiente paso» → falla |
| **Comprobaciones punto por punto** (`o-func.py`, 87): 1b, 2c, 4b, 5c, 6b, 7c, 12b, 13b, 14b, 15a, hojas, guardar y recargar, confirmación de deshacer, paridad del diccionario | **87 de 87** (en español y en inglés donde hay texto) | La primera pasada dio 7 fallas, **todas de la prueba** (coma de miles, coma final en la expresión) y se corrigieron; con la caja de un botón tapada por otro, la prueba se quedó esperando: eso destapó que tocar el centro de la fila abría la deuda en vez de elegirla (arreglado: la flechita es un botón aparte) |
| **Matemática, los mismos datos en N y en O** (7 ejemplos: base, cards, small, house, tight, split, cuotas): `monthParts`, lo que te queda, por semana, tarrito, horas, capital pagado, pagos del mes, `plan()` y logros iguales; cada monto de Tu plata y de Progreso de N sigue en O (en la pantalla o en su hoja) | **14 de 14 iguales** | Con `freeCash()` roto a propósito en O (`--romper`): **14 de 14 fallan** |
| **Paridad del diccionario y consola** | 1014 claves en cada idioma; las 29 nuevas con los mismos `{marcadores}`; sin errores de consola en ninguna corrida | — |
| **:root, colores, lookbehind** | Los 7 bloques `:root` de v757 y de O son iguales; 70 variables definidas en el CSS, las mismas; 0 colores escritos a mano en el CSS nuevo (solo `--accent`, `--accent-soft`, `--apricot`, `--card`, `--green`, `--hair`, `--ink`, `--ink-2`, `--line`, `--muted`, `--on-apricot`, `--text`, `--t-lectura`, `--t-rotulo`, `--ui`); `(?<` en el parche y en la copia: 0 | — |
| **Maqueta navegable** (`pub/probar_O.py`): Chromium a 5 anchos × día/noche, en un marco con sandbox, peso y WebKit a 390 | **87 de 87.** Peso 5,97 MiB (index.html 5,29 MiB, `stk/` 0,64, `icons/` 0,04) | Cambiando el id del botón «Ejemplo que no alcanza» en la copia armada: falla «el panel ofrece…» y la parte de datos se queda esperando el botón |

Capturas antes (N, izquierda) y después (O, derecha), a 390, día y noche, miradas una por una: `docs/investigacion/2026-10-05/finerd/imagenes/o-antes-despues-*.jpg` (plata, plata-justo, progreso, pagos), `o-hojas-O-ingreso-mover-*.jpg` y `o-recorte-ahorro-cajitas.jpg`. Las capturas sueltas y las salidas están en `scratchpad/maq-O/cap/`.

## 4. Lo que se encontró al mirar (y se arregló)
- Las cajitas de Hoy son botones y los botones centran su contenido hacia abajo: «Por semana» quedaba con espacio arriba. Con filas alineadas, el rótulo de dos renglones de «Hasta que te paguen» empujaba el monto de la otra: justo lo que dijo Wilmer. Ahora cada cajita se arma sola (rótulo y monto arriba, lo que sobra abajo).
- Dentro de Tu plata las tarjetas tienen el borde transparente (regla de N), así que las cajitas del ahorro no se veían: llevan borde `--hair` y fondo `--ink`.
- En el centro de una fila de «Pagos de este mes» había que tocar la flechita o el nombre: el nombre ya no es botón, solo la flechita.

## 5. Dudas y cosas que el revisor debería mirar
1. **El carrusel no existía.** El brief dice «se sigue deslizando», pero en v7.57 y en N la tira de logros es una grilla fija de 3. Se construyó el carrusel (26 stickers, un cuarto asomado para que se note, `scroll-snap`). El asomado achica los stickers a 87 px a 390 (63 a 320, 77 a 360, 95 a 414) y deslizar 260 px mueve la tira de 0 a 296. Si Wilmer prefiere los tres justos, es un cambio de una regla de CSS.
2. **«Por semana» y «hasta que te paguen».** La cuenta de la app es lo que te queda del período ÷ los días entre un pago y el siguiente × 7. El texto aprobado para la hoja dice «repartido en las semanas hasta que te paguen». La hoja muestra «Lo que te queda» y «Por semana» sin días, para que no se pueda dividir mal. Conviene revisar la frase.
3. **2c no cubre las cinco salidas.** «Lo básico» y «Gastos del año» conservan su bajada («Casa, comida, pasajes y recibos», «Una parte cada mes») porque la app no anota nada que dé un estado. «Por pagar» para el ahorro se lee raro («Por apartar» sería más claro, pero no es un texto aprobado).
4. **«Siguiente paso» y «faltan ₡600,000 · ago 2027» no caben en una línea** en media pantalla: a 390 el rótulo baja a dos renglones y la línea de abajo parte en «faltan ₡600,000 ·» y «ago 2027». «Entradas y salidas» también baja a dos renglones. Nada queda con espacio de más arriba del monto.
5. **Recorrido de Tu plata.** El primer consejo ilumina `#moneyCard` y habla de «cuánto es por semana»: esa cifra ahora está en una cajita debajo de la tarjeta, fuera de lo iluminado. No se tocó el recorrido.
6. **Aguinaldo.** El paso de Hoy abre la hoja del ingreso y, si ya hay monto, lo cuenta como revisado este año (igual que antes). No hay «cada año» nuevo. El salario escolar no viaja en el respaldo ni entra en las cuentas.
7. **Sin día de pago fijo (U5)** no existe en la app, así que la regla «la primera cajita va sola» solo se probó con «no alcanza».
8. **Lector de pantalla y teclado:** la fila elegida usa `aria-pressed` y un botón que ocupa la fila entera; no se probó con VoiceOver. No comprobado en iPhone.

## 6. Dónde está todo
- Maqueta navegable (sin publicar): `scratchpad/maq-O-pub/` (`index.html`, `stk/`, `icons/`; barra «Maqueta O · no es tu app»; misma llave de datos que M y N, `homecoming.v7.maqM`; panel «Ejemplos» con «Cargar datos de ejemplo» y **«Ejemplo que no alcanza»**, que es el «Pago apretado» de la app y sirve para ver 6b). Se rearma con `pub/armar_pub.py` desde `scratchpad/maq-O-pub-guiones/`.
- Copia de trabajo: `scratchpad/maq-O/app/index.html` (con WEBP) y `scratchpad/maq-O/index.sinwebp.html`.
- `index.html.patch`: de `maq-v757/index.sinwebp.html` a `maq-O/index.sinwebp.html`, 45 bloques, 248 594 bytes (después de la segunda revisión y los comentarios de Wilmer, 9 oct, §9). Comprobado con `patch --dry-run`, con `patch` + `cmp` (da la copia exacta, md5 `5dd3fea8…`) y sobre `maq-v757/app/index.html` con la línea WEBP (da exactamente `maq-O/app/index.html`); md5 de la línea WEBP igual a la de v757.
- `pub/` (armar, barra, prueba) y `pub/guiones/` (ediciones exactas en `ed_o.py`, que parte de la copia de N y se puede repetir; medidas; capturas; parche).

## 7. Arreglos de la revisión (9 oct)

Medidas en `pub/guiones/o2-medidas.py` (1 a 4), `o2-recorrido.py` (6) y `o2-capturas.py`. Todas se vieron fallar con la copia anterior y pasar con la nueva. Ediciones en `ed_o.py` (se puede repetir desde N).

| # | Arreglo | Medida | Antes | Después |
|---|---|---|---|---|
| 1 | «Pagos de este mes»: `#payList .prow{width:calc(100% + 24px)}` | `.pnw` con el título y `.pamt` con el borde de «Ya pagué» (< 1 px), 5 anchos (320, 360, 384, 390, 414) × día y noche × fila 1 elegida, fila 2 elegida y nombre largo = 30 casos | monto 24 px corrido en 30 de 30 (nombre 0) | 0 px en 30 de 30 |
| 2 | Una sola raya: `.card .doors .door{margin-top:0;border-top:0}` | distancia mínima entre dos rayas horizontales sobre «Qué podés mover» y «Ver los N pagos» (5 anchos, día y noche); y puertas de las 4 pestañas con raya arriba | 13 px (doble raya); 0 puertas sin raya | 44 px; 50 de 50 puertas vistas con su raya |
| 3 | «faltan ₡600,000 · ago 2027»: cuando no cabe, dos renglones sin punto (la misma clave `px_miss_when`, partida en « · » con `pxMW`; decide `pxFitDuo`) | el «·» queda al final o al principio de un renglón, o algo se sale; 5 anchos × día y noche × es y en × ejemplo base y que no alcanza | 12 fallos (punto colgado a 360, 384, 390 y 414) | 0 fallos; 320: una línea con «·»; 360 a 414: dos renglones sin punto |
| 4 | `pxMini` saca la clase de tamaño solo del monto; `pxFitDuo` baja un escalón lo que no cabe y deja a las dos cajitas de `#mnDuo` del mismo tamaño | tamaño de letra de «Por semana» y «Hasta que te paguen»; nada fuera de la cajita con ₡1,771,000 y ₡13,671,000 por semana; 5 anchos × día y noche × es y en | 20 fallos (18 px contra 22 px a 390; 16 contra 20 a 320) | 0 fallos. A 390 son 22 px los dos con ₡9,000; si el monto no cabe a 22 px (384, o «about» en inglés) los dos bajan juntos a 18 px |
| 5 | `barra-O.html`: «Mira» → «Mirá» | búsqueda de verbos en tú en `barra-O.html`, `armar_pub.py`, `comun.py` y las 29 claves `px_` | 1 («Mira») | 0 |
| 6 | Recorrido de Tu plata: un contenedor `<div id="mnTop">` (sin estilo) con la tarjeta y las cajitas; el paso 1 ilumina `#mnTop` (`alt: #moneyCard`) | el marco del recorrido contiene a `#moneyCard` y a `#mnDuo` (4 anchos × ejemplo base y que no alcanza); y que el diseño no se movió (posición y tamaño de las 4 piezas, 8 casos) | `#mnDuo` fuera del marco en 8 de 8 | dentro en 8 de 8; diseño idéntico en 8 de 8 |

Corridas completas después de los arreglos: `o-desbordes.py` 360 casos, 0 fallas, consola limpia; `o-func.py` 87 de 87 (14 de 14 en matemática N/O; la comprobación de «Siguiente paso» acepta ahora la línea con «·» o los dos renglones sin él); `o-gap.py` 12 px en las cuatro cajitas (pasa); `probar_O.py` sobre la navegable rearmada, 87 de 87, Chromium y WebKit. Sin errores de consola en ninguna. Claves del diccionario: 1014 en español y en inglés, sin textos nuevos.

Sin hacer o pendiente:
- Sigue la pregunta para Wilmer del punto 3: «una línea» no cabe con dos cajitas y 14 px; lo de arriba es solo un arreglo mientras tanto.
- Del punto 6 de la revisión queda sin tocar lo de la frase: «cuánto es por semana» ahora sí está dentro del marco, pero la cuenta de «Por semana» (lo que te queda ÷ 30 × 7) sigue sin mostrarse en la hoja; eso necesita texto nuevo y lo decide Wilmer.
- Capturas a 390 (`imagenes/o2-*.jpg`): se miraron las 12. No se probó en iPhone real ni en el visor de la plataforma.

## 8. Skills (regla 11)
- **Usados:** `artifact-design`, cargado por la coordinación antes de publicar (contrato del visor: título, tamaño, tokens de la app sin colores nuevos).
- **No cargados:** el constructor no cargó ninguno; `dataviz` aplicaría a medias a la barra de 18 px, que ya venía de N sin cambios de forma. Los demás (documentos, investigación, código) no aplican.
- **Publicada:** https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k (9 oct, enlace nuevo, aparte de los de Wilmer). Las descargas (calendario, CSV) no funcionan en el visor, como en N.

## 9. Segunda revisión y comentarios de Wilmer (9 oct)

Fuentes: `docs/investigacion/2026-10-08/presupuesto-rediseno/revision-O-2.md` (A y B) y `comentarios-wilmer-maqueta-O.md` (+ su captura). Ediciones en `pub/guiones/ed_o.py` (secciones 1b a 1g, repetibles desde N). Medidas nuevas en `pub/guiones/`: `o3-duplicadas.py`, `o3-subrayado.py`, `o3-barra.py`, `o3-medidas.py`; capturas con `o3-capturas.py` (`imagenes/o3-*.jpg`, 390, de día, «-antes» = N, que en estos puntos trae lo mismo que v7.57). «Antes» = la maqueta sin el arreglo; todas las medidas se vieron fallar y pasar.

### Prioridad 1 (bloqueaba)
| # | Arreglo | De dónde venía | Medida | Antes | Después |
|---|---|---|---|---|---|
| A1 | `pxMini` y `pxDuo` de O se llaman `pxMiniO` y `pxDuoO` (y sus 5 llamadas); sobra `shMonth` de N (la de O la reemplazaba en silencio y se quitó la de N) | de la maqueta: N tenía una sola de cada una (en v7.57 no existen); O agregó otra con distinta firma y ganaba | `o3-duplicadas.py`: abre ¿Y si…? (los 4 caminos con monto), la bienvenida 1, 2 y 3, la revelación y Armá tu plan (paso 3); falla con cualquier error de página o de consola, con «undefined», «NaN» o «[object», con una función definida dos veces en el HTML, o si faltan las 4 cajitas de la bienvenida 2; 320 y 390 × día y noche × es y en = 72 casos | 105 fallas (`Cannot read properties of undefined (reading 'next')` en `pxDuo`; hoja de ¿Y si…? sin abrir; bienvenida 2 sin cajitas; Armá tu plan sin cajita); duplicadas: `pxDuo`, `pxMini` (y `shMonth`) | 0 fallas en 72 casos; 0 funciones repetidas |
| A2 | La clase `two` del corte «faltan · fecha» pasa a `px-two` (JS, CSS y `o2-medidas.py`) | de la maqueta (O2) | búsqueda de `.two` en el CSS/JS de O; `o2-medidas.py` sigue pasando | choca con `.two{display:grid}` global (línea 139) | 0 usos; el corte sigue igual |

### Prioridad 2 (Wilmer)
| # | Pedido | De dónde venía | Arreglo | Medida | Antes | Después |
|---|---|---|---|---|---|---|
| 1 | Monto de «Tu plan» subrayado en el recorrido | **de v7.57** y N: `tourMark` pone `tour-mark rs-A` (una raya `::after` de 3 px, el «resalte A» del spec 6l G, por defecto) al `.big` de «Tu plan» (`mark:'.big'` en los dos pasos 1 de Deudas) | se quita `mark:'.big'` de los dos pasos; la ventana ilumina la cajita y nada más | `o3-subrayado.py`: en cada paso de las 4 pestañas (Deudas con varias deudas y con una, 320 y 390, día y noche, es y en = 96 pasos) ningún monto con `text-decoration` subrayado, borde de abajo, `::before/::after` fino ni `.tour-mark` | 16 de 96 pasos con la raya (`div.big.tour-mark.rs-A «₡520,000»`, 3 px) | 0 de 96 |
| 2 | «Agregué» sin leyenda | **de v7.57** (`shFund` solo pone leyenda a «Usé») | texto nuevo `px_fund_add_sub`: «Cualquier monto cuenta.» / “Any amount counts.” (mismo tono que «Para eso está.»; la frase ya existía dentro de `sav_hero_zero`, pero no sola) | `o3-medidas.py leyenda`: las hojas «Agregué» y «Usé» tienen leyenda (320 y 390, día y noche, es y en) | «Agregué» vacía en 8 de 16 | 0 de 24 sin leyenda |
| 3 | Meses con mayúscula en «Gastos del año» | de v7.57 (los nombres de mes van en minúscula) | `capM()` en la lista (`<small>`) y en la caja «Mes en que se paga» de su hoja. **En una frase («Se paga en marzo: faltan…») se queda en minúscula** (gramática); si Wilmer los quiere también ahí, es otro cambio | `o3-medidas.py meses`: todo mes suelto empieza con mayúscula | 4 fallas (marzo, diciembre) | 0 |
| 4 | La barra del ahorro «se reinicia» al tocar «Ya pagué» | **de v7.57** y N (no es solo de la maqueta): `render()` pone cada `.bar i` en `width:0` y la anima hasta su valor en cada redibujo | `BARW`: cada barra sale de donde estaba la última vez en la misma pestaña (sin transición) y se anima solo hasta el valor nuevo; al entrar a la pestaña arranca de 0 como siempre | `o3-barra.py`: ancho mínimo de la barra del ahorro durante 1,4 s después de `render()`, de pagar de verdad (el pago queda anotado), de cambiar el valor y de entrar a la pestaña; falla si baja de la mitad | v7.57 y N: mínimo 0 de 0,75 en `render`, `pagar` y `cambia` (6 de 6 en cada una); O sin el arreglo: 0,08 en `render` | O: 0,75 en `render` y `pagar`, 0,75 → 0,88 en `cambia` (sube sin pasar por 0); `entrar` sigue en 0 (anima) |
| 5 | «Pagos anotados» con el «1» muy largo | v7.57 tiene la misma fila; la presentación en cajitas es de N | raya fina `--hair` arriba y abajo de la fila (`.px-runway`, con aire) para que el número no quede suelto al otro extremo | `o3-medidas.py runway`: la fila tiene borde de 1 px arriba y abajo con el color de `--hair` (5 anchos × día y noche × es y en = 20 casos) | 0 px en 20 de 20 | 1 px y 1 px en 20 de 20 |
| 6 | Lista de deudas: filas y montos disparejos | **de N** (la lista es de la ronda E2/G2; v7.57 no la tiene) | la columna de montos de cada bloque mide lo del monto más ancho (`pxFitList`, dentro de `pxFitDuo`): el texto de cada fila y su barrita terminan en la misma x y el subtítulo se parte igual en todas. Los montos ya terminaban en la misma x; lo que cambiaba de fila a fila era su ancho | `o3-medidas.py lista`: por bloque, ancho de los montos y x donde termina cada barrita (< 0,5 px) y alto de las filas con las mismas líneas de texto (< 1 px); 5 ejemplos × 5 anchos × día y noche × es y en = 100 casos | N: 100 de 100 con falla (hasta 75,6 px de ancho de monto distinto y 23,6 px de barrita a 320) | 0 de 100 |
| 7 | «lo de más, al mes» | — | **No se cambió.** Pregunta O6 en la página de preguntas | — | — | — |
| 8 (nuevo) | Botones «cuál va primero» de distinto ancho | **de v7.57** y N: `.chips.order .chip{flex:1 1 auto}` los iguala solo cuando van apilados (v7.48); uno al lado del otro cada uno toma lo de su texto. No se perdió: nunca cubrió ese caso | `.chips.order` es una grilla de columnas iguales: apilados en el teléfono (como v7.48) y dos columnas iguales si hay lugar; el texto no se parte | `o3-medidas.py orden`: los dos botones con diferencia de ancho y de alto < 1 px, dentro de la pantalla y sin texto que se salga (320, 360, 384, 390, 414 × día y noche × es y en = 20 casos) | 2 de 20 con falla (414 en inglés: 134 px contra 186 px, 52,9 px de diferencia) | 0 de 20 |

No se tocó la hoja del ingreso (la rediseña Wilmer después del 12 de octubre).

### Prioridad 3 (página de preguntas, `preguntas-O/`)
- **O6** nueva (17 opciones en total): captura de hoy («Lo de más, al mes», hoja «Cuánto pago al mes»; es el único lugar donde sale) y tres opciones con captura y texto en español e inglés: O6a «Lo de más, al interés» (“Extra, toward interest”), O6b «Lo de más, al plan» (“Extra, to the plan”), O6c «Lo de más, a tus deudas» (“Extra, toward your debts”). **Recomendada: O6c**, porque ese dinero (lo que se paga por encima de los mínimos) el motor lo manda al saldo de la primera deuda del orden; los intereses los cubre el mínimo, así que «al interés» no es lo que hace. El texto de cada opción está inyectado solo en su captura.
- B1: O4b lleva la etiqueta «Deshace lo que elegiste en 2c»; O4c avisa que vuelve a usar «apartar» (es el estado de la fila, no el título que él pidió cambiar). B2: O3b «Quita el carrusel que pediste»; la captura de O3c lleva un recuadro y «asoma el cuarto». B3: «(al dólar entero si usás dólares)». B5: se quitó la frase «Quien dijo…».
- Sin hacer (de B): 4 (O2b largo), 6 (los «19 días» salen de un reloj fijo), 7 (mostrar el antes en O5a), 8 (letras cortadas detrás de la hoja en o2b).
- `probar.py`: 12 pruebas + 12 sabotajes, todo bien con las 17 opciones (la prueba `catorce` ahora es `opciones` y cuenta 17; «N de 6 respondidas»).

### Dudas y lo que no se pudo
- No comprobado en iPhone ni en Safari de iOS; la barra se midió en Chromium (el movimiento de WebKit puede diferir).
- Meses con mayúscula solo como etiqueta suelta; en frases queda en minúscula (decisión mía, para que lo confirme Wilmer).
- La lista de deudas: no se igualó el alto de todas las filas al de la más alta (con nombres largos a 320 quedaban hasta 140 px de fila con mucho aire); se igualó lo que sí se veía disparejo (montos y barritas). Las filas con distinto número de líneas de texto siguen midiendo distinto, a propósito.
- «Agregué» usa una frase nueva (`px_fund_add_sub`): 30 claves `px_` ahora (antes 29), con paridad español/inglés.
- La decisión de la revisión (A3) sigue en pie: `pxFitDuo` baja «Hasta que te paguen» al mismo tamaño que «Por semana» aunque quepa; lo hizo el constructor, no Wilmer.

### Skills (regla 11)
- Usados: ninguno cargado en esta ronda (no hubo página nueva ni gráfico). `artifact-design` aplica a la página de preguntas (ya cumplida en la ronda anterior: título, tokens de la app, sin recursos externos); en esta ronda se mantuvo el contrato y `probar.py` lo comprueba. No aplican: `dataviz`, `docx`, `pptx`, `xlsx`, `pdf`.

### Corridas completas de la ronda §9
`o-desbordes.py` 360 casos, 0 fallas, consola limpia; `o-func.py` 87 de 87; `o-gap.py` 12 px en las cuatro cajitas; `o2-medidas.py` (1 a 4) pasa; `o2-recorrido.py` diseño igual y marco con las dos piezas; `o3-duplicadas.py` 72 casos, 0 fallas; `o3-subrayado.py` 96 pasos, 0 con raya; `o3-barra.py` OK; `o3-medidas.py` 164 casos, 0 fallas; navegable rearmada con `armar_pub.py` y `probar_O.py` 87 de 87 (5,97 MiB); página de preguntas con `probar.py` 12 de 12 y 12 sabotajes vistos fallar. Parche: la línea WEBP tiene el mismo md5 que en v757 (`196524d9`), 0 `(?<`, los bloques `:root` iguales. Nota: a 320 con un monto de 8 cifras («₡38,143,526») el texto de las otras filas queda más angosto y un nombre largo («Microcrédito») se parte; ya pasaba con nombres largos como «Asociación solidarista».

