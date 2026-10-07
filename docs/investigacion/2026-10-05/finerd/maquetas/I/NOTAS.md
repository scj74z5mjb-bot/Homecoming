# I · Hoy, Deudas, Tu plata y Progreso con el lenguaje nuevo, sobre v7.57: notas de la maqueta

Copia de trabajo: `scratchpad/maq-I/app/` (sale de `maq-v757`, que es `git archive` de `proto/l-cambiar` @ 10ded26; el `app/` del repo no se tocó). Solo cambió `index.html`. `sw.js` sigue en `homecoming-v7.57` (es una maqueta), y los demás archivos y carpetas (`stk/`, `icons/`, manifiesto…) son idénticos a los de v7.57 (comprobado con `cmp`). Capturas: `scratchpad/maq-I/capturas/` (y `capturas-v757/` con la base, misma receta). Guiones y salidas: `scratchpad/maq-I/guiones/` (`i-todo.sh` rehace las medidas, `i-romper.sh` las corridas que tienen que fallar); no están en el repo. Parche: `index.html.patch`, de `maq-v757/index.sinwebp.html` a la maqueta, ambos sin la línea `const WEBP=` (la línea se verificó solo por su md5, igual a la de v7.57; nunca se imprimió).

## 1. Qué es
Las cuatro pestañas de v7.57 con las reglas de `LENGUAJE.md`. Se hizo en dos pasos:

**a) Pasar H2 a v7.57.** H2 estaba hecho sobre v7.55. Se fusionó por tres vías (base v7.55, v7.57, H2) y se resolvieron a mano los 5 conflictos, respetando lo de v7.57:
- `render()` conserva Ajustes como pantalla y suma `v.dataset.tab=tab` (de H2).
- La tarjeta del pago es la de H2 (arte en franja, velo y alturas iguales) con la rama «Todo lo de este mes está pagado» de v7.57 (`dueBeforePayday()`).
- Las 4 cajitas usan `th` de v7.57 (las horas cuentan las compras a cuotas si no hay deudas con intereses).
- «Hasta que te paguen» abre lo mismo que la puerta de v7.57: `data-action="until" data-tab="savings" data-scroll="payOrder" data-block="start"` (a «Cuando te pagan, en este orden» en Tu plata; el recibo ya no existe). Sin lo básico anotado la cajita muestra `until_need_ess` y abre la hoja de lo básico (`ess`).
- Tu plata: la tarjeta «Lo que te queda» lleva la franja del arte (como G2) y el contenido es el de v7.57 («Tu mes» abajo, `mnShortTip` cuando no alcanza, sin la puerta «Ver de dónde sale»).
- Carrusel y lista de Deudas con `dueThisMonth(d)` en vez de `d.due` (v7.57 lo usa en las filas de Deudas).

**b) Lo nuevo de esta ronda.**
- **Hoy:** las 4 cajitas sin `aria-label` (el lector lee rótulo, número y línea; ver §3); rótulos de las cajitas como en el diccionario (con `text-transform:none` solo para anular el mayúsculas que trae `.eyebrow`; no se transforma nada); «TU PRÓXIMO PAGO» sigue en mayúscula; «Ya pagué» es el único botón albaricoque de la app (`.e3-hero .btn`; no hay otro `--apricot` en un botón); «¿Te cayó plata extra?» como fila, sin ícono; densidad dinámica de `H2/dinamico.patch` (se decide al abrir y al girar); en columna debajo de 360 px; la fila «¿Cómo funciona esta pantalla?» al final, con el «?» de G1 (`lrow` + `lico('help')`, mismo texto `ct_help`).
- **Deudas:** carrusel al abrir, con cambio a lista; la dona grande (aro de 278 px a 390) con los % solo afuera: se quitó la variante «adentro» (CSS, marcado y el cálculo de contraste que la servía); la hoja de la dona sin el rótulo «Debés en total» arriba del título (el texto del centro del aro se queda).
- **Tu plata** y **Progreso:** la fila «¿Cómo funciona…?» al final, con el «?». El tarrito no se tocó (sin recorte).
- **Flechitas** (regla 11): las filas sueltas se meten 23 px (`.e1-row .door`, `.lrow`, `.e3-deudas .f2-tog`); la tarjeta del pago deja 23 px a la derecha (antes 22: su flechita terminaba en 348); la puerta del tarrito deja 4 px más (antes 351); las cajitas llevan la flecha a 22 px de su borde (arriba a la derecha) y un espaciador de 1 px de alto (`.mini .eyebrow:before`) le deja el lugar solo a la primera línea del rótulo.
- Dos arreglos que salieron de mover cosas: `clear:both` en el dibujo de la dona (sin el rótulo de arriba, el título de la hoja es más corto que el dibujo del tendedero y el aro se angostaba junto a él: medía 244 en vez de 364) y 16 px entre el título «Progreso» y el tarrito (sin la fila de arriba quedaban 4 px).
- **Diccionario:** 850 → 854 claves, ES = EN. Las 4 claves nuevas respecto a v7.57: `e3_pct` («{pct}% pagado»), `f2_list` («Ver todas en lista») y `f2_one` («Ver de a una»), que vienen de G2/H2 (carrusel y lista de Deudas, ya aprobados), y `r_left` («Te quedan hasta el {payday}» / «Left until the {payday}»), que v7.57 quitó y la cajita de H2 usa (ver pregunta 1). Ningún texto escrito de cero.
- Sin tokens nuevos (`:root`: 70 = 70, ninguno cambiado), sin `(?<` (0 y 0), sin tocar la matemática. `esc()` en todo texto del usuario (nombres de deuda en el carrusel, la lista y la dona; las cajitas ya no llevan texto del usuario).

**Imágenes** (`docs/investigacion/2026-10-05/finerd/imagenes/`, «v7.57 como está» al lado de «con el lenguaje nuevo»): `i-hoy-390-dia.jpg`, `i-deudas-390-dia.jpg` (la pantalla y la hoja de la dona), `i-plata-390-dia.jpg` (página entera, cortada en dos donde empieza «Ahorro de emergencia»), `i-progreso-390-dia.jpg`, `i-noche-390.jpg` (las cuatro de noche) e `i-flechas.jpg` (la columna derecha de Hoy entera, antes y después, con la línea roja de los 347 px).

## 2. Archivo y líneas tocadas
Solo `app/index.html` de la copia. Líneas del archivo **sin** la línea `const WEBP=` (las del parche; la línea `const WEBP=` está en la 504 en v7.57 y en la 594 en la maqueta, porque se agregó CSS antes).
- **CSS:** 318 (`.ring-wrap` con `clear:both`; fuera `body.dona-adentro`); 413 (`.ring-pct` 18 px); 445 y 463 (`#jarHero .door`, relleno derecho); 475 (`.e3-hero .e3-body`, 23 px a la derecha); 507 (`.lrow`, 23 px a la derecha); 547–553 (cajitas: flecha, espaciador del rótulo, variante compacta, `.f2-tog`); 554 (`.e1-row .door`); 555–556 (`.e1-endrow`, `h1+.jar-hero`). El resto del bloque 460–559 es H2/G2 sin cambios (franja del arte, carrusel, lista, cajitas).
- **Diccionario:** 863–869 y 924–930 (ES), 1261–1267 y 1322–1328 (EN): `f2_list`, `f2_one`, `e3_pct`, `r_left` (866 y 1264).
- **JS:** 1658 (`render`, `v.dataset.tab`); 1673 (`tourRow`); 1684 (densidad dinámica); 1685–1695 (`hoyCajitas`: sin `aria-label`, `UNT` de v7.57); 1713 (Hoy: la fila del final); 1755–1756 (carrusel y lista con `dueThisMonth`); 1773 (Deudas: la fila del final, ya no arriba); 1790–1811 (`shTotal`: sin la variante «adentro», sin el rótulo); 1822 (`moneyTop` con la franja); 1861 y 1875 (Tu plata y Progreso: la fila del final); el título de Deudas, Tu plata y Progreso ya no lleva la puerta arriba.
- `sw.js`, `:root`, el logo, la barra de pestañas, el arte y la matemática: sin cambios.
- Parche: 18 bloques, 80 633 bytes. `patch --dry-run` sobre `maq-v757/index.sinwebp.html` pasa limpio y aplicado da la copia exacta (`cmp` sin diferencias; md5 a75ff00a… igual al de la maqueta sin la línea `const WEBP=`).

## 3. Medidas con números
Chromium (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), reloj fijo 2026-10-05T15:00:00, `loadDemo('base')`, `S.name='Wilmer'`, recorrido y consejos vistos, `.toast` oculto. Cada medida se corrió también con `--romper` y falla (se muestra al final de cada punto).

**1. Desbordes, letra mínima de 14 px y botones de 44 px** (`i-desbordes.py`; 144 casos: 320/360/390 × día/noche × es/en × Hoy a 844 y a 640 de alto (compacta), Deudas en carrusel y en lista, Tu plata, Progreso, y la hoja de la dona; la base v7.57 se mide igual para separar lo que ya traía):

| | Maqueta | v7.57 | Piezas nuevas que fallan |
|---|---|---|---|
| Scroll horizontal | 0 | 0 | 0 |
| Borde fuera de pantalla | 0 | 0 | 0 |
| Texto de menos de 14 px | 0 | 0 | 0 |
| Botón de menos de 44 px | 0 | 0 | 0 |
| Texto de la cajita fuera de su cajita | 0 | — | 0 |
| Flecha pisando el rótulo | 0 | — | 0 |
| Hoja de la dona (dibujo o % fuera, scroll de la hoja) | 0 de 12 | — | 0 |

Errores de consola: ninguno. Aro de la dona a 390 / 360 / 320: 278 / 256 / 225 px; letra más chica de la dona con la escala del dibujo, 14,06 px. Con `--romper` (números de 70 px en las cajitas, texto de 11 px, dibujo de la dona de 520 px): 24 casos con scroll horizontal, 72 bordes fuera, 360 textos chicos, 92 textos fuera de su cajita, 40 flechas pisando el rótulo y 12 de 12 hojas de la dona con falla.

**2. Flechitas** (`i-flechas.py`: `getBoundingClientRect().right` de cada `.chev` visible de cada pestaña; el borde de adentro de las tarjetas es 347 / 317 / 277 a 390 / 360 / 320):

| Pestaña | v7.57 (390) | Maqueta (390) | v7.57 y maqueta a 320 |
|---|---|---|---|
| Hoy | 347, 370 | **347** (las 3 fuera de cajitas); las 4 cajitas, a **23 px** de su borde derecho (166 y 347) | 277, 300 → **277** |
| Deudas | 332, 347, 370 | 332, 347 (lista también) | 262, 277, 300 → 262, 277 |
| Tu plata | 347, 370 | **347** | 277, 300 → **277** |
| Progreso | 347, 351, 370 | **347** | 277, 283, 300 → **277** |

A 360 la regla da lo mismo (317). Lo que queda fuera: las 3 flechitas de «Cuánto va a cada deuda este mes» en Deudas (332 / 302 / 262), que ya estaban así en v7.57 (ver §4). Con `--romper` (9 px de relleno en «¿Te cayó plata extra?») la medida marca 338 en esa fila.

**3. Sin bajar en Hoy** (`i-sinbajar.py`; entero = el rectángulo entero queda dentro de la pantalla y por encima de `nav.tabs`; día y noche dan lo mismo):

| Pantalla | Barra de pestañas | Cajitas enteras | Pago (monto) y tarjeta | «Ya pagué» | «Ver los 3 pagos» |
|---|---|---|---|---|---|
| 390 × 844 con áreas seguras (`html{padding-top:47px} nav.tabs{padding-bottom:calc(6px + 34px)}`), densidad normal | y = 730 | **0 de 4** (la fila de arriba, 630–788, asoma 100 de 158 px; la de abajo, 800–959, no) | sí | sí (430–482) | sí |

**Corrección (revisión de I, 7 oct):** esa inyección no movía nada arriba. `html{padding-top:47px}` pierde contra `:root{padding-top:env(…)}`, que es más específico. El error estaba en el encargo, que escribió el autor. Medido de nuevo con `:root{padding-top:47px!important}` a 390 × 844:
- «Ya pagué» va de 477 a 529 y «Ver los 3 pagos» de 539 a 583;
- la barra empieza en 730;
- la primera fila de cajitas va de 677 a 835: asoma 53 px, no 100.

El pago y «Ya pagué» siguen enteros. Con las barras del iPhone a 390 × 664, «Ver los 3 pagos» (539–583) queda cortado por la barra, que empieza en 550.
| 390 × 664, compacta | y = 584 | **0 de 4** (empiezan en 630, bajo la barra) | sí | sí (430–482) | sí |
| 375 × 667, compacta | y = 587 | **0 de 4** (empiezan en 623) | sí | sí (424–475) | sí |

(La base v7.57 tiene 0 de 2 tarjetas enteras en las tres.) El pago y «Ya pagué» se ven enteros en las tres, de día y de noche. La medida puede fallar y puede contar: con `--romper` (260 px bajo «TU PRÓXIMO PAGO») «Ya pagué» pasa a «en parte» o «no» y «Ver los 3 pagos» a «no»; con `--subir` (esconde la tarjeta del pago) las cajitas enteras suben a **4 de 4** en las tres pantallas.

**4. Recorrido** (`i-recorrido.py`): `startTour()` descarta en silencio los pasos cuyo objetivo no existe, así que se compara cuántos pasos declara `TIPS` con cuántos encuentra y, en cada paso, que el hueco iluminado esté sobre el objetivo. Hoy: 4 pasos declarados y 4 encontrados (`#hoursCard`, `.focus-card`, `#untilCard`, la pestaña Deudas) a 390 × 844, 390 × 664, 375 × 667 y 320 × 568, día y noche; los consejos de Deudas, Tu plata y Progreso: 2 y 2. **Con falla en un caso:** a 320 × 568 el paso 2 ilumina la tarjeta del pago cortada (hueco 5–295, tarjeta 14–358; «Ya pagué» 234–286 queda adentro, «Ver los 3 pagos» 296–340 queda afuera); en v7.57 entraba entera (14–318). También se cortan, como en v7.57, el paso 2 de Tu plata (la lista «Tu mes») a 390 × 844 y 320 × 568 y el paso 1 de Deudas a 320 × 568 (el recorrido corta a propósito lo muy alto, spec 6l G). Con `--romper` (el primer paso apunta a un selector que no existe) la medida dice «declarados 4, encontrados 3: FALLA».

**5. Errores de consola:** ninguno en las 144 medidas, los 24 toques, las capturas y la densidad.

**Más pruebas con `assert`:**
- **Toques** (`i-toques.py`, 24 en español e inglés): cada cajita abre lo que abría su tarjeta o puerta en v7.57 (horas → «Lo que debés, deuda por deuda»; hasta que te paguen → Tu plata con «Cuando te pagan…» arriba; ahorro → «Entradas y salidas»; camino → su hoja; sin lo básico → la hoja de lo básico); «¿Te cayó plata extra?» abre su hoja; Deudas carrusel → lista → carrusel; la fila del final es lo último de cada pestaña, lleva el «?» y abre el recorrido de su pestaña.
- **Lector de pantalla** (`i-lector.py`, árbol de accesibilidad de Chromium): el nombre de cada cajita es exactamente lo que se ve (p. ej. «Hasta que te paguen ₡41,292 Te quedan hasta el 24»), con rol botón, en es y en, con y sin lo básico y con ahorro ₡0: 16 de 16 iguales; con un `aria-label` de enlace puesto a propósito (`--romper`) la medida marca 4 distintos.
- **Densidad** (`i-densidad.py`): normal a 390 × 844 y 430 × 932; compacta a 390 × 664, 375 × 667, 360 × 740 y 320 × 568; bajar (664 → 750, 844 → 664) no la cambia; girar la recalcula.
- **WebKit de Playwright** (Linux, una captura de control de Hoy y de Tu plata a 390 × 844, día, `capturas-webkit/`): sin scroll horizontal, flechitas en 347 y cajitas a 23 px; el único mensaje de consola es «Origin null is not allowed by Access-Control-Allow-Origin» al abrir por `file://`, que también sale con v7.57 y con H1. La letra es otra (ancha): el rótulo «Tu deuda, en horas de trabajo» sale en 3 líneas y todo cabe.

## 4. Lo que no cabe o no se pudo
- **Las cajitas no se ven sin bajar** (0 de 4 en las tres pantallas). Con el arte y la tarjeta del pago ocupan 630 px antes de la primera cajita. Es lo que ya decía H2; lo pedido (pago y «Ya pagué» enteros) sí se cumple.
- **«Cuánto va a cada deuda este mes» (Deudas, tarjeta «Tu plan»):** sus 3 flechitas terminan 15 px adentro (332 a 390) porque van dentro de una caja con borde y relleno propios (`.wz-rows`, 1 + 14 px). Ya estaba así en v7.57. Llevarlas a 347 pide rediseñar esa caja; no lo hice (pregunta 3).
- **Las hojas** (la de la dona, «Ya pagué», una deuda…) tienen sus filas con flechita cerca del borde de la hoja; la regla 11 habla de las cuatro pestañas y no se tocaron.
- **Recorrido a 320 × 568:** el paso 2 deja «Ver los 3 pagos del mes» fuera del hueco (ver medida 4).
- **Avisos que salieron de Hoy** (tasa supuesta, compras a cuotas, lo que vale tu hora, la fila «Ya de vuelta en casa»): como en H2, ya no están en Hoy; siguen en la hoja de cada deuda (abierto en `LENGUAJE.md`).
- **Cajita de ahorro con ₡0:** muestra el número sin línea (la frase «Todavía no tenés ahorro…» no cabe); la cajita del camino no tiene línea (igual que H2).
- **Tu plata sin lo básico anotado:** esa tarjeta sigue con el dibujo chico de la esquina (como en v7.57 y en G2); solo la de «Lo que te queda» con número lleva la franja (pregunta 4).
- **Pruebas del repo, no corridas** (esto es una maqueta y no toca `app/`): las que usan `#hoursCard`, `#untilCard` (ahora botones), la puerta `[data-action=tour]` arriba de cada pestaña (ahora al final), el anillo con los % adentro, o los textos de Deudas.
- Dos cosas que revisé y dejé como están: el texto del centro del aro («Debés en total») y el rótulo «DEBÉS EN TOTAL» de la tarjeta de Deudas (la de la pantalla, no la de la hoja) no se tocan.

## 5. Preguntas para Wilmer
1. **`r_left`:** v7.57 quitó del diccionario «Te quedan hasta el {payday}» (lo usaba el recibo, que ya no existe) y la cajita de «Hasta que te paguen» de H2 lo usa debajo del número. Lo volví a poner (2 líneas, ES y EN; el mismo texto que viste en H2). ¿Lo dejamos así? Si no querés tocar el diccionario, la cajita queda solo con el número y sin la línea del día de pago (el día de pago solo salía en la frase de la tarjeta de v7.57, «Te quedan ₡41,292 hasta el 24»).
2. **Deudas:** moví «¿Cómo funciona esta pantalla?» al final también en Deudas, porque `LENGUAJE.md` (punto 13) dice «al final de cada pestaña» aunque el encargo solo nombra Hoy, Tu plata y Progreso. Como el punto 13 pide confirmarlo con vos, ¿lo dejamos en las cuatro o lo devolvemos arriba en Deudas?
3. **«Cuánto va a cada deuda este mes»:** ¿quitamos el borde y el relleno de esa caja para que sus flechitas terminen en 347 como las demás, o las dejamos 15 px adentro por ser una caja aparte?
4. **Tu plata sin lo básico:** ¿esa tarjeta también lleva la franja del arte (hoy conserva el dibujo chico de la esquina)?
5. **Cajitas en Tu plata y Progreso** (abierto en `LENGUAJE.md`): no las hice; sigue pendiente tu decisión.
6. **Las cajitas sin bajar:** ¿probamos bajar más el arte o quitar algo de arriba para que se vea al menos la fila de arriba? No lo hice porque no estaba pedido.
7. **16 px entre «Progreso» y el tarrito:** es lo mínimo para que no quede pegado al título al irse la fila de arriba. ¿Te sirve ese espacio o preferís otro?
8. **Avisos que salieron de Hoy** (tasa supuesta, cuotas, lo que vale tu hora): ¿dónde viven?

## 6. No comprobado en iPhone ni en Safari real
Todo se midió en Chromium, más una captura de control en el WebKit de Playwright para Linux, que no es Safari y no usa la letra del iPhone. No comprobado en iPhone ni en Safari real: la letra de San Francisco (más angosta: cambia dónde parten los rótulos de las cajitas y cuánto sobra junto a la flecha), los valores de las áreas seguras (47 y 34 px son los de Apple, no medidos en un teléfono), el espaciador `:before` flotante del rótulo y la subcuadrícula de las cajitas en iOS 16, `color-mix` del velo (Safari 16.2), el nombre accesible con VoiceOver (se midió con el árbol de accesibilidad de Chromium, no con VoiceOver), el gesto de atrás y el toque con el dedo. Las capturas no llevan barra de estado ni rayita de iPhone.


## Revisión independiente (7 oct) y lo que se hizo
Revisor: `revisor-entrega`; guiones en `scratchpad/rev-I/`.
- **Bloqueaba: el rótulo «LO QUE TE QUEDA» de Tu plata daba 4,23:1 de día** (peor píxel sobre la mesa).
  - **Hecho:** el velo de la mesa llega lleno (`var(--hero)` al 100 %), como en Hoy, también bajo 360 px.
  - **Medido otra vez** con `rev-I/contraste3b.py` a 390, 360 y 320: 5,78 de día y 7,26 de noche. La prueba fallaba antes del arreglo (4,23).
- **La medida con áreas seguras:** corregida arriba.
- **«Más abajo» no sale a 390 × 844 ni a 430 × 932.**
  - **La causa:** la lógica de v7.57 (`cueCheck`) busca un hueco sin botones en el 40 % de abajo de la pantalla. Las 4 cajitas son botones y llenan ese espacio, así que «si no hay hueco, no sale». A 390 × 664 sí sale.
  - **No se cambió:** la fila de cajitas cortada ya avisa que hay más.
  - **Pregunta para Wilmer:** ¿la queremos igual, encima de las cajitas?
- **`until_left` quedó sin uso:** solo está en el diccionario. La cajita usa `r_left`. Se queda así en la maqueta: borrar claves es cosa de la app.
